<div align="center">

# Modern Worksheet Designer (`worksheet-designer`)

**An AI Agent Skill for crafting publication-grade, print-ready educational worksheets from either a lesson topic or raw teacher content.**

[![English](https://img.shields.io/badge/Docs-English-0F766E?style=for-the-badge)](./README.md)
[![Persian](https://img.shields.io/badge/راهنمای_فارسی-Persian-B45309?style=for-the-badge)](./README_FA.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-334155?style=for-the-badge)](./LICENSE)

![Benchmark](https://img.shields.io/badge/Global_Benchmark-100_Top_ESL_Worksheets-1E3A8A?style=flat-square)
![Styles](https://img.shields.io/badge/Visual_Styles-8_Curated_Themes-6D28D9?style=flat-square)
![Components](https://img.shields.io/badge/Modular_Blocks-16_Components-047857?style=flat-square)
![Print](https://img.shields.io/badge/Print_Engine-A4_%26_US_Letter_PDF-BE123C?style=flat-square)
![RTL](https://img.shields.io/badge/Languages-English_%2B_Persian_RTL-0F766E?style=flat-square)

</div>

---

## Live Preview — Generated Demo Output

Built directly by the skill's design system and verified via headless Chrome/Edge PDF rendering (`nordic-minimal` theme, A4 portrait, 5–9% eco-friendly ink coverage, 0% margin clipping):

| Page 1 — Visual Anchor, MCQ & Context Cloze | Page 2 — Error Audit, Speaking & Writing | Page 3 — Separate Teacher's Answer Key |
| :---: | :---: | :---: |
| ![Page 1 Preview](./examples/previews/page-1.png) | ![Page 2 Preview](./examples/previews/page-2.png) | ![Page 3 Preview](./examples/previews/page-3.png) |

> Open the live files: [`demo-present-simple-vs-continuous.html`](./examples/demo-present-simple-vs-continuous.html) · [`demo-present-simple-vs-continuous.pdf`](./examples/demo-present-simple-vs-continuous.pdf)

---

## What Makes This Skill Different?

Most AI-generated worksheets look like plain text dumps with cramped blanks, awkward page splits, and ink-heavy banners that fail on school photocopiers. **`worksheet-designer`** solves this by combining **ELT pedagogy**, **editorial graphic design**, and **automated print QA**:

1. **Grounded in a 100-Worksheet Global Benchmark** ([`references/top-100-benchmark.md`](./references/top-100-benchmark.md))
   - Synthesizes **100 top-downloaded English (ESL/EFL/ELA) worksheet archetypes** across 12 leading platforms (*iSLCollective, Teachers Pay Teachers, Liveworksheets, Twinkl, British Council, Linguahouse, ESL Brains, Teach-This, AllThingsGrammar, BusyTeacher, K5 Learning / Education.com, Cambridge & Oxford*) into **12 Universal Laws**.
2. **Works in Two Input Modes**
   - **Topic-Only Mode**: Give a topic, level, and age group — the skill authors pedagogically scaffolded content (*Anchor → Controlled → Guided → Production → Self-Check + Teacher Answer Key*).
   - **User-Content Mode**: Paste your own passage, vocabulary list, or rough exercises — the skill preserves **100% of your content** and upgrades it into a magazine-grade layout.
3. **Mandatory Style & Layout Recommendation Gate**
   - Before generating, the agent analyzes age, CEFR/subject, and print medium, then **proactively proposes 2–3 tailored Style + Layout combinations** with color palettes, typography pairings, and page plans for you to choose from.
4. **8 Curated Graphic Styles + Automatic Ink-Saver Mode** ([`references/design-systems-and-styles.md`](./references/design-systems-and-styles.md))
   - Every theme is coded into [`assets/base-worksheet.css`](./assets/base-worksheet.css) via `data-theme="..."`, with instant B&W photocopy adaptation via `data-print="ink-saver"`.
5. **Real Print Engineering, Dyslexia Accessibility & Persian RTL Support** ([`references/print-and-accessibility.md`](./references/print-and-accessibility.md))
   - Exact CSS `@page` A4/Letter geometry, `break-inside: avoid` / `break-after: avoid` pagination control, millimeter-calibrated handwriting lines (`16mm` kids' 3-line guides down to `8.8mm` adult rules), dyslexia-friendly fonts (`Lexend`, `Atkinson Hyperlegible`), and native Persian/English bilingual RTL (`Vazirmatn` + CSS logical properties).
6. **Automated Lint, Vector PDF Rendering & Visual Inspection**
   - Bundled scripts validate print/accessibility compliance, render vector PDFs with local Chrome/Edge, export high-DPI PNG previews, and audit page count, toner coverage %, and outer 8mm margin safety.

---

## The 8 Curated Graphic Styles

| Style ID | Display Name | Inspiration | Best For |
| :--- | :--- | :--- | :--- |
| `nordic-minimal` | **Nordic Editorial Minimal** | Linguahouse, Scandinavian print | A2–C1 Teens & Adults, Grammar + Speaking |
| `modern-boho` | **Warm Modern Boho** | Canva & TpT Bestsellers | Primary/Middle School, Homeschool, Journals |
| `magazine-studio` | **Contemporary Magazine** | ESL Brains, Editorial Spreads | B1–C2 Reading, News, TED/Video Discussions |
| `playful-pastel` | **Playful Pastel Kids** | Modernized Twinkl & Games4ESL | Pre-A1–A2 Kids (Ages 5–11), Phonics, 3-Line Tracing |
| `gamified-quest` | **Gamified Quest & Board** | iSLCollective & Teach-This Pro | Speaking Board Games, Cut-Out Roleplay Cards |
| `montessori-botanical` | **Montessori Calm Botanical** | Montessori / Waldorf Printables | Early Literacy, Dyslexia-Friendly, Low Sensory Load |
| `academic-exam` | **Cambridge / IELTS Academic** | Cambridge, Oxford, Breaking News | IELTS, TOEFL, Cambridge Exams, School Tests |
| `ink-saver-pro` | **Ultra-Crisp Ink-Saver** | Swiss Editorial Grid | High-Volume School B&W Photocopying (<10% Toner) |

---

## Installation

### Antigravity (Global Skill)
```bash
git clone https://github.com/abgh255255/worksheet-designer.git ~/.gemini/config/skills/worksheet-designer
```

On Windows PowerShell:
```powershell
git clone https://github.com/abgh255255/worksheet-designer.git "$env:USERPROFILE\.gemini\config\skills\worksheet-designer"
```

### Project-Local Skill (Antigravity / Claude Code / Codex / Cursor)
```bash
git clone https://github.com/abgh255255/worksheet-designer.git .agents/skills/worksheet-designer
```

### Use in Web AI (ChatGPT, Gemini, Claude Web — No CLI Required)

Not using an agent CLI or IDE? Teachers can still use **`worksheet-designer`** directly inside any web chat in **2 quick steps**:

1. Copy the contents of [`SKILL.md`](./SKILL.md) (and optionally [`assets/base-worksheet.css`](./assets/base-worksheet.css)) into a new ChatGPT, Gemini, or Claude conversation, and append:
   > *"Read these worksheet design instructions carefully. When you are ready, reply only: **Ready! Send your topic or worksheet content.** Do not generate any HTML yet."*
2. Once the AI confirms, send your topic or raw exercises. It will first recommend **2–3 styles and layouts**, then output a standalone HTML file you can open in Chrome/Edge and press **`Ctrl+P` → Save as PDF** (with *Background graphics* enabled).

### Optional Python Dependencies (for PNG Preview & Ink Audit)
PDF rendering uses your locally installed **Google Chrome** or **Microsoft Edge** (zero heavy browser download needed). For PNG preview generation and print ink auditing:
```bash
pip install -r requirements.txt
```

---

## Quick Usage Examples

Once installed, simply ask your AI agent naturally in **English** or **Persian**:

- **Topic-only (English)**:
  > *"Design a modern 2-page A4 worksheet on Present Perfect vs. Past Simple for B1 teens. Suggest styles and layouts first."*
- **User-content upgrade (Bilingual / Ink-Saver)**:
  > *"Turn these Grade 9 vocabulary exercises into a modern bilingual English–Persian worksheet optimized for black-and-white school photocopying."*
- **Kids Phonics (Playful)**:
  > *"Create a 1-page printable worksheet for 6-year-old Pre-A1 learners practicing short 'a' CVC words with 3-line handwriting tracing guides."*
- **Speaking Game**:
  > *"Build a 1-page A4 winding speaking board game on Travel & Holidays for A2–B1 adults."*

---

## CLI Tools: Puzzles, Validation & PDF Pipeline

Run the included scripts directly:

```bash
# 1. Deterministic Word Search, Crossword & Analog Clock SVG generator (zero dependencies!)
python scripts/generate_puzzle.py wordsearch --words "apple,banana,cherry,grape,mango,orange" --size 10 --seed 42
python scripts/generate_puzzle.py crossword --pairs "SUNNY:Bright with sunshine|RAINY:Wet weather|CLOUDY:Full of clouds|WINDY:Strong moving air|SNOWY:Winter flakes" --seed 7
python scripts/generate_puzzle.py clocks --times "07:00,08:30,09:15,11:45,03:20,06:05" --all-numbers

# 2. Static print, accessibility & pedagogical lint
python scripts/validate_worksheet.py examples/demo-present-simple-vs-continuous.html

# 3. Render vector PDF + high-DPI PNG previews + print QA JSON report
python scripts/render_worksheet.py examples/demo-present-simple-vs-continuous.html
```

---

## Repository Structure

```text
worksheet-designer/
├── SKILL.md                               # Core skill instructions & 5-phase workflow
├── README.md                              # English documentation (this file)
├── README_FA.md                           # Persian documentation (راهنمای کامل فارسی)
├── LICENSE                                # MIT License
├── requirements.txt                       # Optional Python QA dependencies (pymupdf, Pillow)
├── references/
│   ├── top-100-benchmark.md               # 100 top-downloaded English worksheet models + 12 Laws
│   ├── design-systems-and-styles.md       # 8 visual styles, palettes, typography & selection logic
│   ├── layout-patterns-catalog.md         # 6 page skeletons + 16 modular exercise components
│   └── print-and-accessibility.md         # A4/Letter @page, mm handwriting lines, dyslexia & RTL
├── assets/
│   ├── base-worksheet.css                 # Full multi-theme, ink-saver & RTL/LTR print CSS system
│   └── icons.svg                          # 16 minimalist SVG pedagogical micro-icons
├── scripts/
│   ├── generate_puzzle.py                 # Deterministic Wordsearch, Crossword & Clock SVG builder
│   ├── validate_worksheet.py              # Automated HTML/CSS print & UX linter
│   └── render_worksheet.py                # Headless Chrome/Edge vector PDF + PNG QA auditor
├── examples/
│   ├── demo-present-simple-vs-continuous.html
│   ├── demo-present-simple-vs-continuous.pdf
│   └── previews/                          # Rendered high-DPI preview images
└── evals/
    └── evals.json                         # Test prompts for skill evaluation
```

---

## License

Released under the [MIT License](./LICENSE).
