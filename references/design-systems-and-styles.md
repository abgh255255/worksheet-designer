# Worksheet Graphic Design Systems & The 8 Signature Styles

This reference encodes the complete visual architecture derived from analyzing top-performing worksheets on **Linguahouse, ESL Brains, Canva Education, Twinkl, Teachers Pay Teachers, Cambridge, and Oxford**.

Every style below is **first-class implemented** in `assets/base-worksheet.css` via `data-theme="<style-id>"` and supports automatic Ink-Saver adaptation via `data-print="ink-saver"`.

---

## Visual Design Principles (Why Modern Worksheets Feel Effortless)

1. **Restrained 3-Color Rule**: Every worksheet uses at most **1 Primary Accent**, **1 Soft Surface Tint** (4–8% opacity/lightness), and **1 Warm Charcoal Ink** (`#1E293B` or `#262626`, never harsh `#000000` on screen).
2. **2-Font Maximum**: One expressive display font for headings/badges + one ultra-legible reading font for body/exercises. Never mix 3+ font families.
3. **Strict Typographic Scale** (Print Units in `pt`):
   - **Document Title**: `20–24pt` Bold (tight tracking `-0.02em`)
   - **Section Heading**: `12.5–14pt` SemiBold/Bold
   - **Instruction Line**: `10–10.5pt` Medium (paired with a `14–16px` micro-icon)
   - **Body / Exercise Items**: `10.5–11.5pt` Regular (Kids K–3: `12.5–14pt`)
   - **Metadata / Badges / Footer**: `8–9pt` Medium
4. **30–35% Whitespace Budget**: Negative space is not wasted space—it reduces cognitive load, lets learners annotate, and makes a worksheet look designed by a publisher rather than squeezed into Word.
5. **Visual Anchoring & Hierarchy (F/Z Scan)**:
   - Top-Left: Level/Topic Pill Badges + Bold Title
   - Top-Right: Clean Student Metadata Strip (`Name`, `Date`, `Class/Score`)
   - Upper-Third: Visual Anchor (Grammar Formula Box, Word Bank, Picture Grid, or Reading Lead)
   - Middle-to-Bottom: Progressive Numbered Exercises (`Part 1` → `Part 2` → `Part 3`)
   - Bottom Strip: Self-Check Rubric / Challenge Box + Discreet Footer (`Page X of Y`)
6. **Zero Clipart Clutter**: Replace pixelated 90s clipart with crisp monochrome or duotone **SVG line icons** (`assets/icons.svg`) and geometric accent pills.

---

## The 8 Curated Visual Styles (Recommendation Matrix)

When proposing styles to the user, recommend **2–3 best-fit options** from this table based on their **age group, CEFR/subject, tone, and print medium**.

| # | Style ID (`data-theme`) | Display Name | Aesthetic Inspiration | Color Palette (Primary / Accent / Tint / Ink) | Font Pairing (EN / FA) | Ideal Audience & Use Case |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `nordic-minimal` | **Nordic Editorial Minimal** | Linguahouse, Scandinavian stationery | Deep Teal `#0F766E` / Amber `#D97706` / Mist `#F0FDFA` / Slate `#1E293B` | `Plus Jakarta Sans` + `Inter` / `Vazirmatn` | General English A2–C1, Grammar + Speaking, Teens & Adults, Clean Modern Look |
| 2 | `modern-boho` | **Warm Modern Boho** | Canva & TpT Bestsellers | Terracotta `#C2593F` / Sage `#5B7A68` / Sand `#FAF5F0` / Espresso `#2C2420` | `Outfit` + `Nunito` / `Vazirmatn` | Primary/Middle School, Homeschool, Vocabulary, Morning Work, Calm Organic Vibe |
| 3 | `magazine-studio` | **Contemporary Magazine** | ESL Brains, Kinfolk/Monocle | Indigo `#312E81` / Coral `#E11D48` / Alabaster `#F8FAFC` / Charcoal `#18181B` | `Fraunces` (or `Playfair Display`) + `Inter` / `Vazirmatn` | B1–C2 Reading, Current Events, Video/TED Lessons, Literature, Teens & Adults |
| 4 | `playful-pastel` | **Playful Pastel Kids** | Modernized Twinkl & Games4ESL | Sky `#2563EB` / Sunny `#F59E0B` / Cloud `#EFF6FF` / Navy `#1E3A5F` | `Fredoka` + `Lexend` / `Vazirmatn` | Pre-A1–A2 Kids (Ages 5–11), Phonics, Picture Vocab, Early Literacy, High Joy |
| 5 | `gamified-quest` | **Gamified Quest & Board** | iSLCollective & Teach-This Pro | Violet `#6D28D9` / Emerald `#059669` / Lavender `#F5F3FF` / Ink `#1E1B4B` | `Space Grotesk` + `Plus Jakarta Sans` / `Vazirmatn` | Board Games, Speaking Challenges, Escape-Room Puzzles, Task Cards, Review Days |
| 6 | `montessori-botanical` | **Montessori Calm Botanical** | Montessori / Waldorf printables | Forest `#2F5D50` / Ochre `#B47B38` / Oat `#F7F5EE` / Bark `#2A2E2A` | `DM Sans` + `Atkinson Hyperlegible` / `Vazirmatn` | Early Learners, Neurodivergent/Dyslexia-Friendly, Sorting, Mindful Self-Study |
| 7 | `academic-exam` | **Cambridge / IELTS Academic** | Cambridge, OUP, Breaking News | Oxford Navy `#1E3A8A` / Slate `#475569` / Ice `#F1F5F9` / Ink `#0F172A` | `Source Serif 4` + `Inter` / `Vazirmatn` | IELTS, TOEFL, Cambridge B1–C2, Academic Writing, Konkur/School Exams, Formal Tests |
| 8 | `ink-saver-pro` | **Ultra-Crisp Ink-Saver** | Swiss Editorial Print Grid | Charcoal `#1F2937` / Mid-Gray `#6B7280` / White `#FFFFFF` / Ink `#111827` | `Plus Jakarta Sans` + `Atkinson Hyperlegible` / `Vazirmatn` | Mass School Photocopying, B&W Laser Printers, Eco-Friendly (<10% Toner Coverage) |

---

## Style Selection Heuristics (Auto-Recommendation Engine)

Use this decision logic when presenting style suggestions to the user:

- **Kids (Ages 5–10 / Pre-A1–A1)**:
  1. Primary pick: **`playful-pastel`** (rounded geometry, large 14pt Lexend/Fredoka type, 12–16mm handwriting lines)
  2. Calm alternative: **`montessori-botanical`** (lower sensory load, high clarity, dyslexia-friendly)
  3. Activity/Game alternative: **`gamified-quest`** (for board games, cut-out dominoes, or treasure hunts)

- **Middle School & Teens (Ages 11–17 / A2–B2)**:
  1. Primary pick: **`nordic-minimal`** (fresh, non-childish, crisp structure)
  2. Visual/Reading pick: **`magazine-studio`** (editorial flair for stories, pop culture, debates)
  3. Warm/Creative pick: **`modern-boho`** (friendly, engaging for writing/journaling/bell ringers)

- **Adults & Business English (A2–C2)**:
  1. Primary pick: **`nordic-minimal`** (Linguahouse-level clarity)
  2. Discussion/Media pick: **`magazine-studio`** (ESL Brains-level sophistication)
  3. Formal/Executive pick: **`academic-exam`** (corporate briefings, reports, structured analysis)

- **Exam Prep (IELTS / Cambridge / School Tests / Iranian Konkur)**:
  1. Primary pick: **`academic-exam`** (authentic exam structure, numbered passages, clean MCQ bubbles)
  2. High-Volume Classroom Copy pick: **`ink-saver-pro`** (zero heavy fills, photocopy-proof hairline grids)

- **B&W Photocopying Constraint (Any Age)**:
  - Either pick **`ink-saver-pro`** directly OR add `data-print="ink-saver"` to ANY of the other 7 styles—this preserves the style's personality (typography, corner radii, borders, icons) while automatically converting fills to ultra-light tints/hairlines that photocopy cleanly!

---

## Color Contrast & Print Calibration Rules

- **Text on Background**: Minimum **WCAG AAA (7:1+)** for body text (`#1E293B` on `#FFFFFF` = 14.7:1).
- **Accent Text on Tint Surface**: Minimum **4.5:1** contrast (e.g., `#0F766E` on `#F0FDFA` = 5.3:1).
- **Never Print Solid Dark Header Banners on Ink-Saver**: Solid `#1E3A8A` full-width banners waste 40% toner and smudge on school copiers. Instead, use a crisp **left accent bar (4pt)** or **top accent stripe (3pt)** paired with a light tint box (`#F1F5F9`) and bold dark text!
- **B&W Grayscale Verification**: Mentally (or via `scripts/render_worksheet.py`) check whether every distinction (e.g., Correct vs. Incorrect, Column A vs. Column B, Grammar Rule vs. Practice) remains obvious in pure grayscale using **shape, border style (solid vs. dashed), icons, and typography weight**, never color alone.
