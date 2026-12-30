# Print Engineering, Accessibility, Cognitive Load & Bilingual RTL Guide

A worksheet is a **physical + digital learning interface**. If it overflows by 2 lines onto an empty page, vanishes on a school photocopier, cramps a child's handwriting, or causes visual crowding, great pedagogy fails. Follow every specification below.

---

## 1. Print Page Geometry (A4 & US Letter)

| Spec | A4 Standard (International / Iran / Europe) | US Letter (North America) |
| :--- | :--- | :--- |
| Physical Dimensions | `210mm × 297mm` | `8.5in × 11in` (`215.9mm × 279.4mm`) |
| Safe Print Margins | `12mm–15mm` all sides (`15mm` recommended) | `0.5in–0.6in` (`13mm–15mm`) |
| Usable Content Width | `180mm` (at `15mm` margins) | `186mm` (at `15mm` margins) |
| Usable Content Height | `267mm` (at `15mm` margins) | `249mm` (at `15mm` margins) |
| Hole-Punch Safe Margin | Add `18mm` on binding side (`left` LTR / `right` RTL) if binder-ready | `0.75in` left margin |

### Mandatory CSS Paged Media Rules
```css
@page {
  size: A4 portrait; /* or: letter portrait | A4 landscape (for wide board games) */
  margin: 13mm 14mm 14mm 14mm;
}

* {
  box-sizing: border-box;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}
```
- **Never** rely on `px` for physical dimensions—use `mm` for margins, writing-line heights, blank widths, and card grids; use `pt` for typography.
- **Prevent Awkward Splits**:
  - Put `break-after: avoid; page-break-after: avoid;` on every section heading (`.ws-section-head`).
  - Put `break-inside: avoid; page-break-inside: avoid;` on individual question items, callout boxes, cards, table rows, and rubrics.
  - Do **not** wrap an entire 15-item long section in `break-inside: avoid`—that forces the whole section onto page 2, leaving half of page 1 blank! Put `break-inside: avoid` on the *heading* (with `break-after: avoid`) and on *each item/group*.
- **Separate Teacher's Answer Key**: Always place `.ws-answer-key` with `break-before: page; page-break-before: always;` so teachers can print pages `1–2` for students and page `3` only for themselves.

---

## 2. Physical Handwriting Ergonomics (Measured in Millimeters)

| Learner Group | Font Size (Body) | Line Height (Reading) | Blank / Writing Line Spacing | Rule Style |
| :--- | :---: | :---: | :---: | :--- |
| **Pre-K / Kindergarten (Ages 4–6)** | `14–16pt` | `1.55` | `16mm–20mm` | 3-line guide (solid top, dashed midline, solid base) |
| **Primary Kids (Grades 1–3, Ages 6–9)** | `12.5–13.5pt` | `1.5` | `11mm–13mm` | 3-line guide or wide solid lines |
| **Upper Elementary (Grades 4–6)** | `11–12pt` | `1.45` | `9.5mm–10.5mm` | Clean single ruled lines |
| **Teens & Adults (Middle/High/Uni)** | `10.5–11pt` | `1.4–1.45` | `8.5mm–9.5mm` | Clean single ruled lines (`0.6pt`, 75% gray) |
| **Inline Cloze Blanks** | Same as body | `1.9–2.1` | `min-width: 22mm` (short) / `36mm` (phrase) | Solid bottom border `1pt` (`#475569`) |

---

## 3. Photocopy & Grayscale Survival Engineering

Schools frequently print in **B&W grayscale** or photocopy worksheets 2–3 generations deep.
- **Baselines**: `0.6pt–0.75pt` solid at `70%–80%` dark gray (`#374151` / `#475569`). Crisp under copying without overpowering student pencil marks.
- **Dashed Midlines (Kids)**: `0.4pt–0.5pt` dashed at `45%` gray (`#9CA3AF`). Visible guide that fades visually behind pencil strokes.
- **Ghost Tracing Letters**: `30%–38%` light gray (`#B0B7C3`).
- **Tinted Callouts**: Keep background fills light (`<= 8%` saturation, e.g. `#F1F5F9`, `#F0FDFA`, `#FAF5F0`) AND always pair with a subtle border (`1pt solid`) so the container boundary never disappears when copied in B&W!
- **Toner Budget**: Aim for **< 12% average ink coverage** in `ink-saver-pro` mode and **< 22%** in full-color print mode. Never print giant solid dark rectangles.

---

## 4. Dyslexia-Friendly & Low-Cognitive-Load Design

Grounded in **British Dyslexia Association** guidelines and **Cognitive Load Theory**:
1. **Legible Fonts**: Prefer **Lexend** (reduces visual crowding), **Atkinson Hyperlegible** (distinct `I/l/1`, `b/d`, `p/q`), **Inter**, **Nunito**, or **Plus Jakarta Sans**.
2. **Bold Over Italics/Underlines**: Avoid long italicized blocks and underlined text (underlines slice through descenders `g, p, q, y`). Use **bold** or tinted highlight pills for emphasis.
3. **Never ALL CAPS Paragraphs**: Restrict uppercase strictly to tiny `7.5–8.5pt` pill badges (`LEVEL B1`, `PART 2`) with wide letter-spacing (`0.06em`).
4. **Left-Align Everything (LTR) / Right-Align Everything (RTL)**: Never use `text-align: justify` on worksheets—uneven word rivers severely disrupt struggling readers and language learners.
5. **Short Line Measure**: Keep reading columns at `55–72 characters per line` (use a 2-column layout or a sidebar glossary on wide A4 sheets).
6. **Consistent Spatial Zones**: Keep question numbers, icons, and input boxes aligned on predictable vertical axes across the entire sheet.

---

## 5. Persian (RTL) & Bilingual (Persian + English) Worksheets

Many educators in Iran and bilingual classrooms need either **pure Persian worksheets** or **bilingual English worksheets with Persian instructions/glossaries** (e.g., Prospect / Vision school books, Konkur, kids' institutes).

### Golden Rules for Bilingual & RTL Layouts
1. **Typography Pairing**:
   - Persian UI/body: `'Vazirmatn', 'IRANSansX', 'Segoe UI', Tahoma, sans-serif` (Load Google Fonts `Vazirmatn` with crisp weights `400, 500, 600, 700, 800`).
   - English text: `'Plus Jakarta Sans', 'Inter', 'Lexend', sans-serif`.
2. **Explicit Directionality**:
   - Pure Persian worksheet: `<html lang="fa" dir="rtl">` (flips flex rows, left accent bars become `border-inline-start`, badges and metadata mirror automatically via CSS logical properties!).
   - English worksheet with Persian helper instructions/glossary: `<html lang="en" dir="ltr">`, and wrap every Persian instruction or glossary block in `<span dir="rtl" lang="fa" class="fa-text">...</span>` or `<div dir="rtl" lang="fa" class="ws-bilingual-note">...</div>`.
3. **CSS Logical Properties**: `assets/base-worksheet.css` uses `border-inline-start`, `padding-inline-start`, `margin-inline-end`, and `text-align: start` so **every component automatically mirrors cleanly in RTL without broken padding or backwards borders**!
4. **Numerals & Punctuation Isolation**: Always wrap inline English phrases inside Persian prose with `<bdi dir="ltr">Present Simple</bdi>` so brackets, punctuation, and question marks never flip visually!
5. **Zero-Width Non-Joiner (Half-Space / نیم‌فاصله)**: Use proper Persian half-spaces (`می‌رود`, `کتاب‌ها`, `دانش‌آموزان`) in all Persian text.
