---
name: worksheet-designer
description: >-
  Design modern, publication-grade educational worksheets, printables, and classroom activity
  sheets from either a topic or user-supplied content. Grounded in a 100-worksheet global ESL/EFL
  benchmark and editorial print engineering (A4/Letter PDF, 8 visual styles, 16 modular exercise
  components, ink-saver photocopy mode, dyslexia-friendly typography, and full English/Persian
  bilingual RTL support). Always trigger this skill whenever the user asks to create, design,
  redesign, format, or beautify a worksheet, handout, activity sheet, printable exercise, grammar
  or vocabulary sheet, reading comprehension sheet, graphic organizer, speaking board game, or
  «کاربرگ», «برگه تمرین», «کاربرگ آموزشی», or «کاربرگ زبان انگلیسی»—even if they only share raw
  questions or a lesson topic.
---

# Modern Worksheet Designer

Transform any lesson topic or raw teacher content into a crisp, modern, print-ready worksheet that looks like it was art-directed by a boutique educational publisher (Linguahouse, ESL Brains, Cambridge, Canva Studio) rather than typed in a plain word processor.

## Bundled Resources (Progressive Disclosure)

Load only what the current step needs:
- **Global Benchmark (100 Top-Downloaded English Worksheets)**: `references/top-100-benchmark.md` — Read during Phase 2–3 to choose proven exercise mechanics and scaffolded task flows (#001–#100).
- **8 Curated Graphic Styles & Selection Matrix**: `references/design-systems-and-styles.md` — Read during Phase 2 to recommend 2–3 tailored visual styles with exact palettes and font pairings.
- **6 Page Skeletons & 16 Exercise Components**: `references/layout-patterns-catalog.md` — Read during Phase 2–4 to compose structured layouts and map content to CSS components.
- **Print Engineering, Accessibility & Persian/RTL Rules**: `references/print-and-accessibility.md` — Read during Phase 4 when tuning margins, kids' handwriting lines, photocopy survival, dyslexia spacing, or bilingual RTL layouts.
- **Design System Assets**: `assets/base-worksheet.css` (all 8 themes, ink-saver modifier, age presets, 16 components) and `assets/icons.svg` (16 pedagogical micro-icons).
- **Automation & QA Scripts**:
  - `scripts/generate_puzzle.py` — Zero-dependency deterministic generator for exact **Word Search** grids, intersecting **Crossword** grids + clues, and geometrically accurate **Analog Clock SVGs** (student + answer key HTML).
  - `scripts/validate_worksheet.py` — Lints HTML/CSS for print safety, accessibility, model examples, and answer-key page breaks.
  - `scripts/render_worksheet.py` — Renders standalone HTML to vector PDF (headless Chrome/Edge) + high-DPI PNG page previews + automated ink/margin/overflow audit.

---

## The 5-Phase Worksheet Studio Workflow

### Phase 1: Intake & Mode Detection

Identify which input mode the user gave you:
1. **Topic-Only Mode** (e.g., *"Present Perfect for B1 teens"*, *"Animals vocab for 7-year-olds"*): Design original, level-calibrated pedagogical content following the 12 Universal Laws in `references/top-100-benchmark.md`.
2. **User-Content Mode** (user pastes exercises, a reading passage, vocabulary list, or rough notes): **Preserve 100% of the user's substantive content.** Upgrade visual architecture, chunking, instruction clarity, icons, word banks, model examples, and physical writing space without silently dropping questions.

Check or quickly confirm key parameters (infer sensibly when obvious; ask concisely only when missing and impactful):
- **Audience & Age/CEFR**: Early Kids (Pre-A1, ages 4–6), Primary (A1, ages 6–10), Teens (A2–B2), Adults/Business (A2–C2), or Exam Prep (IELTS/Cambridge/Konkur).
- **Language & Direction**: English (`LTR`), Persian (`RTL`), or Bilingual English + Persian helper notes/glossary.
- **Output & Print Medium**: Full-Color Print PDF (`A4` default; `US Letter` for North America), **Ink-Saver B&W Photocopy** (`data-print="ink-saver"`), or Screen/Tablet Interactive.
- **Teacher's Answer Key**: Default to **Yes** (placed on a dedicated final page via `ws-answer-key`).

---

### Phase 2: Style & Layout Recommendation Gate (MANDATORY)

Before writing a single line of worksheet HTML, consult `references/design-systems-and-styles.md` and `references/layout-patterns-catalog.md` and **proactively propose 2–3 curated Style + Layout combinations** tailored to the user's topic, age group, and print constraints.

*(Skip waiting for confirmation ONLY if the user explicitly specified a style/layout upfront or asked you to choose automatically and generate right away.)*

Present each recommendation cleanly in a concise comparison table or bulleted cards showing:
1. **Visual Style** (from the 8 styles: `nordic-minimal`, `modern-boho`, `magazine-studio`, `playful-pastel`, `gamified-quest`, `montessori-botanical`, `academic-exam`, `ink-saver-pro`) + **Color Vibe & Font Pairing**.
2. **Layout Skeleton & Benchmark Inspiration** (e.g., `grammar-speaks` inspired by Benchmark #001/#002, or `editorial-spread` inspired by #022).
3. **Proposed Page Plan & Exercise Progression** (e.g., Page 1: Formula Anchor + Controlled Cloze + Error Spotter; Page 2: Partner Interview Grid + Mini-Writing + Self-Check; Page 3: Teacher's Answer Key).
4. **Why it fits** (plus note whether **Ink-Saver mode** is recommended for school photocopying).

Ask the user which option they prefer (or if they want to mix a style with a different layout) before building.

---

### Phase 3: Pedagogical Blueprint (The 12 Laws of High-Download Worksheets)

Apply these standards to every worksheet you author:
1. **Zero-Prep Autonomy**: Every section starts with a numbered badge (`1`, `2`, `3`), a functional SVG micro-icon (`pencil`, `book`, `speech`, `headphones`, `lightbulb`), and a crisp 1-sentence instruction.
2. **Model Example First (`0.`)**: Every non-trivial exercise (cloze, matching, transformation, error correction) includes one completed **Example row** (`ws-example`) so students immediately grasp the task.
3. **Scaffolded Flow (I Do → We Do → You Do)**: Progress naturally from *Anchor/Notice → Controlled Practice → Guided Application → Creative/Communicative Production*.
4. **Visual Anchor at Top**: Lead Page 1 with a compact Grammar Formula Card, Visual Vocab Grid, Timeline SVG, or Framed Reading Passage (never dump students cold into question #1).
5. **Honest Handwriting Space**:
   - Use generous inline blanks (`min-width: 24mm`, `line-height: 1.95+`) so handwritten letters never collide with the line above.
   - Match physical writing-line height to age (`data-age="kids-early"` = `16mm` 3-line guide, `kids-primary` = `11.5mm`, `teens-adults` = `8.8mm`).
6. **Balanced Page Budget**: Design cleanly for **exact whole pages** (1 student page, 2 student pages, etc.) with **30–35% breathing whitespace**. Never produce an awkward 1.15-page sheet with 3 lines spilling onto page 2.
7. **Built-in Differentiation & Closure**: End the final student page with a compact **Self-Check Rubric** (`ws-rubric`) and an optional **Fast-Finisher Challenge** (`ws-challenge`).
8. **Separate-Page Answer Key**: Put all answers (plus 1–2 concise sample responses for open tasks) inside `.ws-answer-key` so teachers print student pages cleanly without exposing answers.

---

### Phase 4: Magazine-Grade HTML/CSS Build

Build a **self-contained, standalone HTML file** (embed the CSS from `assets/base-worksheet.css` and only the needed `<symbol>` icons from `assets/icons.svg` directly inside the HTML) so the file renders identically when opened in any browser, shared with teachers, or printed offline.

Technical non-negotiables (verify against `references/print-and-accessibility.md`):
- Set `<html lang="en" dir="ltr" data-theme="<style>" data-age="<preset>">` (add `data-print="ink-saver"` when B&W photocopy mode is requested; set `lang="fa" dir="rtl"` for pure Persian worksheets).
- Load the theme's Google Fonts (`Plus Jakarta Sans`, `Inter`, `Lexend`, `Fredoka`, `Fraunces`, `Outfit`, `Nunito`, `Atkinson Hyperlegible`, `Source Serif 4`, and `Vazirmatn` for Persian) with clean system font fallbacks.
- Keep `@page { size: A4 portrait; margin: 13mm 14mm 14mm 14mm; }` (switch to `size: letter portrait;` for US Letter or `size: A4 landscape;` for wide board games).
- Keep `print-color-adjust: exact;` and `-webkit-print-color-adjust: exact;`.
- Protect headings with `break-after: avoid;` and individual items/cards/rows with `break-inside: avoid;` (never wrap an entire long multi-item section in `break-inside: avoid`).
- Never use `text-align: justify` or ALL-CAPS body text. Keep reading measures `<= 70ch`.
- For bilingual Persian+English text, wrap inline English terms inside Persian sentences in `<bdi dir="ltr">...</bdi>` and use proper Persian half-spaces (`می‌شود`, `کتاب‌ها`).
- Include crisp **inline SVG illustrations or diagrams** (e.g., tense timelines, clock faces, schematic rooms, chart graphics, simple custom vector icons) whenever visual anchors improve comprehension—never use broken external image links or cheesy clipart.
- **Deterministic Puzzles & Clocks**: Whenever a worksheet includes a **Word Search**, **Crossword**, or **Telling-Time Analog Clocks**, ALWAYS generate the grid/SVGs with `scripts/generate_puzzle.py` (using a fixed `--seed`) instead of hand-typing letter matrices or hand-calculating clock angles. Embed its `student_html` in the worksheet body and its `answer_html` in `.ws-answer-key`.

---

### Phase 5: Automated Lint, PDF Render & Visual QA

**Never deliver an uninspected worksheet.** Always run the bundled verification pipeline:

1. **Static Lint**:
   ```bash
   python "<skill-dir>/scripts/validate_worksheet.py" "<output.html>"
   ```
   Fix every `error` (and any relevant `warning`).

2. **Vector PDF Render + PNG Page Previews + Print Audit**:
   ```bash
   python "<skill-dir>/scripts/render_worksheet.py" "<output.html>"
   ```
   Review the JSON report:
   - Confirm exact expected `page_count` (no unintended blank/orphan tail pages!).
   - Confirm `outer_8mm_ink_pct <= 0.5` (no margin clipping).
   - Confirm `ink_coverage_pct` is reasonable (`<= 14%` for ink-saver, `<= 25%` for full color).

3. **Visual Inspection**:
   Open **every generated PNG page preview** using `read_file` and inspect it like a graphic designer:
   - Check visual hierarchy, alignment, whitespace balance, and font rendering.
   - Check that no section splits awkwardly across pages, no blanks wrap clumsily, and no text overflows its container.
   - If any page feels cramped or spills by a few lines, refine spacing/item count, re-render, and re-verify until every page looks publication-ready.

4. **Final Delivery**:
   Deliver both the **standalone `.html`** (easy to edit/customize in any browser or use digitally) and the **print-ready `.pdf`**, along with clickable file links and a concise summary of the chosen style, pedagogical structure, and print settings.
