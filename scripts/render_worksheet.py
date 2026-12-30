#!/usr/bin/env python3
"""
Render an HTML worksheet to print-ready vector PDF using local headless Chrome/Edge,
export high-DPI PNG previews for visual QA, and audit print/ink/pagination metrics.

Usage:
  python render_worksheet.py input.html [--pdf output.pdf] [--preview-dir previews] [--dpi 150]
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


def find_browser() -> str | None:
    candidates = [
        shutil.which("chrome"),
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("msedge"),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        "/usr/bin/google-chrome",
        "/usr/bin/chromium-browser",
    ]
    for path in candidates:
        if path and os.path.isfile(path):
            return path
    return None


def render_pdf(browser: str, html_path: Path, pdf_path: Path) -> None:
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    file_url = html_path.resolve().as_uri()
    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=4000",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path.resolve()}",
        file_url,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0 or not pdf_path.exists():
        raise RuntimeError(
            f"PDF render failed (code {proc.returncode}).\nSTDOUT: {proc.stdout}\nSTDERR: {proc.stderr}"
        )


def audit_and_preview(pdf_path: Path, preview_dir: Path, dpi: int) -> dict:
    report: dict = {
        "pdf_path": str(pdf_path.resolve()),
        "pdf_size_kb": round(pdf_path.stat().st_size / 1024, 1),
        "pages": [],
        "warnings": [],
    }

    try:
        try:
            import pymupdf as fitz
        except ImportError:
            import fitz  # PyMuPDF legacy fallback
        from PIL import Image
    except ImportError as exc:
        report["warnings"].append(
            f"Optional QA packages missing ({exc}); skipping PNG preview & ink audit."
        )
        return report

    preview_dir.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(pdf_path)
    report["page_count"] = len(doc)

    zoom = dpi / 72.0
    mat = fitz.Matrix(zoom, zoom)

    for idx, page in enumerate(doc, start=1):
        pix = page.get_pixmap(matrix=mat, alpha=False)
        png_path = preview_dir / f"{pdf_path.stem}_page_{idx}.png"
        pix.save(png_path)

        # Compute non-white pixel coverage (ink/toner coverage proxy)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples).convert("L")
        hist = img.histogram()
        total_px = pix.width * pix.height
        # Pixels darker than 245/255 count as printed ink/tint
        ink_px = sum(hist[:245])
        dark_px = sum(hist[:180])
        ink_pct = round((ink_px / total_px) * 100, 2)
        dark_pct = round((dark_px / total_px) * 100, 2)

        # Edge margin check (check outer 8mm strip for clipped text/graphics)
        margin_px = max(1, int((8.0 / 25.4) * dpi))
        w, h = img.size
        edge_crops = [
            img.crop((0, 0, w, margin_px)),
            img.crop((0, h - margin_px, w, h)),
            img.crop((0, 0, margin_px, h)),
            img.crop((w - margin_px, 0, w, h)),
        ]
        edge_ink = sum(sum(c.histogram()[:220]) for c in edge_crops)
        edge_total = sum(c.size[0] * c.size[1] for c in edge_crops)
        edge_pct = round((edge_ink / max(1, edge_total)) * 100, 2)

        text_len = len(page.get_text("text").strip())

        page_info = {
            "page": idx,
            "width_mm": round(page.rect.width * 25.4 / 72.0, 1),
            "height_mm": round(page.rect.height * 25.4 / 72.0, 1),
            "text_chars": text_len,
            "ink_coverage_pct": ink_pct,
            "dark_ink_pct": dark_pct,
            "outer_8mm_ink_pct": edge_pct,
            "preview_png": str(png_path.resolve()),
        }
        report["pages"].append(page_info)

        if text_len < 60 and dark_pct < 0.8:
            report["warnings"].append(
                f"Page {idx} looks nearly empty (orphan overflow? text_chars={text_len}, dark_ink={dark_pct}%). Tighten spacing or move items."
            )
        if ink_pct > 28.0:
            report["warnings"].append(
                f"Page {idx} has high ink coverage ({ink_pct}%). Consider lighter tints or ink-saver mode for school printing."
            )
        if edge_pct > 0.5:
            report["warnings"].append(
                f"Page {idx} has ink inside outer 8mm printer safety zone ({edge_pct}%). Check @page margins."
            )

    doc.close()
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Render HTML worksheet to PDF + PNG QA previews.")
    parser.add_argument("html", help="Path to worksheet HTML file")
    parser.add_argument("--pdf", help="Output PDF path (defaults to sibling .pdf)")
    parser.add_argument("--preview-dir", help="Directory for PNG page previews")
    parser.add_argument("--dpi", type=int, default=150, help="Preview PNG DPI (default: 150)")
    args = parser.parse_args()

    html_path = Path(args.html)
    if not html_path.is_file():
        print(f"ERROR: HTML file not found: {html_path}", file=sys.stderr)
        return 1

    browser = find_browser()
    if not browser:
        print("ERROR: Neither Chrome nor Edge found for headless PDF rendering.", file=sys.stderr)
        return 2

    pdf_path = Path(args.pdf) if args.pdf else html_path.with_suffix(".pdf")
    preview_dir = Path(args.preview_dir) if args.preview_dir else pdf_path.parent / f"{pdf_path.stem}_previews"

    render_pdf(browser, html_path, pdf_path)
    report = audit_and_preview(pdf_path, preview_dir, args.dpi)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
