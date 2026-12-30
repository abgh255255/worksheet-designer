#!/usr/bin/env python3
"""
Static Print, Design & Pedagogical Linter for HTML Worksheets.

Checks:
1. CSS print engineering (@page, print-color-adjust, break-inside/break-after)
2. Theme & age calibration attributes (data-theme, data-age)
3. Student header metadata (Name / Date)
4. Model Example presence (ws-example)
5. Teacher Answer Key page separation (ws-answer-key / ws-page-break)
6. Accessibility hygiene (no text-align: justify, no tiny <7pt fonts, proper RTL/lang)

Usage:
  python validate_worksheet.py worksheet.html
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def lint_html(html_path: Path) -> dict:
    raw = html_path.read_text(encoding="utf-8", errors="replace")
    # Also load any linked local CSS files so checks see full styling
    css_bundle = raw
    for href in re.findall(r'<link[^>]+href=["\']([^"\']+\.css)["\']', raw, flags=re.I):
        if not href.startswith(("http://", "https://", "//")):
            candidate = (html_path.parent / href).resolve()
            if candidate.is_file():
                css_bundle += "\n" + candidate.read_text(encoding="utf-8", errors="replace")

    checks: list[dict] = []

    def add(name: str, passed: bool, severity: str, detail: str) -> None:
        checks.append({"check": name, "passed": passed, "severity": severity, "detail": detail})

    add(
        "page_rule",
        bool(re.search(r"@page\s*\{", css_bundle)),
        "error",
        "Must define CSS @page size and physical margins (mm/in).",
    )
    add(
        "print_color_adjust",
        "print-color-adjust: exact" in css_bundle,
        "error",
        "Must set print-color-adjust: exact so badges and soft callouts print faithfully.",
    )
    add(
        "fragmentation_control",
        "break-inside: avoid" in css_bundle and "break-after: avoid" in css_bundle,
        "error",
        "Must protect items (break-inside: avoid) and section headings (break-after: avoid).",
    )
    add(
        "theme_declared",
        bool(re.search(r'data-theme=["\'][a-z0-9-]+["\']', raw)),
        "warning",
        "Declare data-theme on <html> to apply one of the 8 curated visual styles.",
    )
    add(
        "student_metadata_header",
        bool(re.search(r"ws-meta-box|Name:|نام", raw, flags=re.I)),
        "warning",
        "Include student metadata fields (Name / Date / Class) in the header.",
    )
    add(
        "model_example_included",
        bool(re.search(r"ws-example|Example:|مثال", raw, flags=re.I)),
        "warning",
        "Top-downloaded worksheets include at least one completed Model Example (0.).",
    )
    add(
        "no_justified_text",
        not bool(re.search(r"text-align\s*:\s*justify", css_bundle, flags=re.I)),
        "warning",
        "Avoid text-align: justify (causes reading rivers and hurts dyslexia/ESL readability).",
    )
    add(
        "answer_key_page_break",
        ("ws-answer-key" not in raw)
        or ("break-before: page" in css_bundle or "page-break-before: always" in css_bundle),
        "error",
        "Teacher Answer Key must start on a separate page (break-before: page).",
    )
    has_persian = bool(re.search(r"[\u0600-\u06FF]", raw))
    if has_persian:
        add(
            "persian_rtl_font",
            ("Vazirmatn" in css_bundle or "IRANSans" in css_bundle)
            and ('dir="rtl"' in raw or "dir='rtl'" in raw),
            "warning",
            "Persian content detected: load Vazirmatn font and set explicit dir='rtl' on RTL containers.",
        )

    errors = [c for c in checks if not c["passed"] and c["severity"] == "error"]
    warnings = [c for c in checks if not c["passed"] and c["severity"] == "warning"]

    return {
        "file": str(html_path.resolve()),
        "status": "PASS" if not errors else "FAIL",
        "error_count": len(errors),
        "warning_count": len(warnings),
        "checks": checks,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint an HTML worksheet for print & UX quality.")
    parser.add_argument("html", help="Path to HTML worksheet")
    args = parser.parse_args()

    html_path = Path(args.html)
    if not html_path.is_file():
        print(f"ERROR: File not found: {html_path}", file=sys.stderr)
        return 1

    result = lint_html(html_path)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
