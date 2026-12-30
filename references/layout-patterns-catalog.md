# Modular Worksheet Layout Patterns & 16 Exercise Components

Every modern worksheet is composed from **1 Page Skeleton** + **3 to 5 Modular Exercise Blocks** selected to match the learning objective. All CSS classes below are built into `assets/base-worksheet.css`.

---

## Part 1: 6 Master Page Skeletons (Recommend Alongside Style)

| Skeleton ID | Name | Best For | Page Flow Architecture |
| :--- | :--- | :--- | :--- |
| `scaffold-linear` | **Classic Scaffolded Lesson** (1–2 pages) | Grammar, Vocabulary, Mixed Practice | Header → Quick Reference/Anchor Box → Part 1 (Controlled) → Part 2 (Guided) → Part 3 (Production) → Self-Check |
| `editorial-spread` | **Magazine Reading & Analysis** (2 pages) | Reading, News, Biographies, Literature | Page 1: Title Banner + 2-Col Passage + Side Glossary; Page 2: Comprehension + Vocab + Discussion/Writing |
| `grammar-speaks` | **Grammar Meets Conversation** (1–2 pages) | Communicative ESL/EFL | Top Formula Card → Quick 6-item Accuracy Check → Partner Interview Grid / Roleplay Cards → Summary Report |
| `kids-visual` | **Visual Explorer & Trace** (1 page) | Kids Pre-A1–A1, Phonics, Early Vocab | Playful Header → Picture/Icon Vocab Bank → Matching/Sorting Block → 3-Line Handwriting/Trace Practice → Star Reward |
| `game-interactive` | **Board Game / Cut-Out Pack** (1–2 pages) | Speaking Practice, Review, Group Work | Compact Top Rules Bar → Full-Page Winding Board Game (or 8 Cut-Out Cards with dashed scissor lines) |
| `exam-precision` | **Exam & Diagnostic Sheet** (2 pages) | IELTS, Cambridge, School Quizzes | Formal Exam Header (Score/Time) → Numbered Multi-Part Sections (MCQ/Cloze/Transform/Error Fix) → Separate Answer Key |

---

## Part 2: The 16 Reusable Component Blueprints

Every component uses `break-inside: avoid` (or item-level `break-inside: avoid`) so pages split cleanly without orphaned headings or sliced boxes.

### 1. Worksheet Header (`ws-header`)
- **Contains**: Subject/Level/Time pill badges (`ws-badges`), Document Title (`h1`), Subtitle/Objective, and clean Student Metadata Strip (`Name`, `Date`, `Class / Score`).
- **Rule**: Keep header height compact (`<= 28mm` on 1-page sheets) so learners dive straight into the activity.

### 2. Grammar / Concept Anchor Box (`ws-anchor-box`)
- **Contains**: Compact rule summary, visual formula pills (`Subject` + `have/has` + `V3`), affirmative/negative/question mini-table, or SVG timeline.
- **Rule**: Maximum 20% of Page 1 height; visually distinguished with a soft tint background and `3.5px` left accent border.

### 3. Section Header with Dual-Coding Icon (`ws-section-head`)
- **Contains**: Numbered step badge (`1`, `2`, `A`, `B`), Skill/Action SVG icon (`pencil`, `book`, `speech`, `headphones`, `lightbulb`), bold section title, clear 1-sentence instruction, and optional point badge (`[5 pts]`).
- **Rule**: Always apply `break-after: avoid` to section headers so a heading is never stranded at the bottom of a page.

### 4. Scaffolder Model Example Row (`ws-example`)
- **Contains**: Pre-completed item labeled `0.` or `Example:` with subtle tint pill or italic/bold target highlight.
- **Rule**: **Include a completed Model Example for every non-trivial exercise** (cloze, transformation, matching, error correction).

### 5. Word Bank / Phrase Bank (`ws-word-bank`)
- **Contains**: Dashed or soft-tinted container filled with discrete pill chips (`ws-chip`)—optionally with tiny strikethrough-friendly checkboxes so students cross off used words.
- **Rule**: Include 1–2 extra distractors for B1+ levels (note it in instructions: *"There are two extra words"*); exact match for A1–A2.

### 6. Gap-Fill / Cloze Exercise (`ws-cloze`, `.blank`)
- **Contains**: Numbered sentences or short cohesive paragraph with generous inline blanks (`min-width: 24mm` for words, `38mm` for phrases) and optional root cue in small caps/parentheses `(GO)`.
- **Rule**: Generous line-height (`1.9`–`2.2`) so handwritten words sitting on blanks never collide with the line above!

### 7. Two-Column Matching (`ws-match-grid`)
- **Contains**: Left numbered column (`1–6`) with right-side anchor dots (`○`) and Right lettered column (`a–f`) with left-side anchor dots (`○`)—plus an optional compact answer-code bar (`1:__ 2:__ 3:__`).
- **Rule**: Randomize right-column order and keep item lengths balanced to avoid awkward wrapping.

### 8. Multiple-Choice Matrix (`ws-mcq-grid`)
- **Contains**: Clean 1- or 2-column question blocks with tactile circular/square option bubbles (`A`, `B`, `C`, `D`) aligned horizontally (short options) or vertically (long options).
- **Rule**: Balance answer key distribution across A/B/C/D; keep stems clear and distraction-free.

### 9. Visual / Icon Vocabulary Grid (`ws-vocab-grid`)
- **Contains**: 3- or 4-column card grid—each card has a crisp SVG visual slot (or clean emoji/diagram box), writing line beneath, and optional phonetic/L1 cue.
- **Rule**: Equal card heights via CSS Grid (`grid-template-columns: repeat(3, 1fr)`).

### 10. Editorial Reading Passage + Margin Glossary (`ws-reading-box`)
- **Contains**: Framed article/story with optional paragraph letters (`A`, `B`, `C`) or line numbers (`5, 10, 15`), bolded target vocabulary, and an adjacent sidebar glossary or annotation margin (`ws-reading-split`).
- **Rule**: Cap reading line measure at `58–70 characters` (`max-width` or 2-column split) for effortless eye tracking.

### 11. Error Correction / Proofreading Table (`ws-error-table`)
- **Contains**: Numbered sentence column (75% width) + right-hand Correction / Tick (`✓`) writing box (25% width), plus optional Editing Marks micro-legend.

### 12. Open Writing Lines & Kids 3-Line Guides (`ws-writing-lines` / `ws-kids-lines`)
- **Contains**:
  - **Adults/Teens**: Clean ruled horizontal lines spaced at `8.5mm`–`10mm` (`75%` dark gray baseline).
  - **Kids (Grades 1–3)**: `12mm` 3-line guide (solid top, `45%` dashed midline, `75%` solid baseline).
  - **Early Kids (Pre-K–K)**: `16mm` 3-line guide with optional ghosted tracing words (`35%` gray).

### 13. Cut-Out Speaking / Roleplay / Domino Cards (`ws-cards-grid`)
- **Contains**: Uniform 2×4 or 2×3 card grid bordered by `1pt dashed #94A3B8` scissor guides with a tiny scissors icon (`✂`), bold role/prompt header, and bulleted cue points.

### 14. Winding Speaking Board Game (`ws-board-grid`)
- **Contains**: 4×5 or 5×4 S-curve numbered tile grid (`START` → `FINISH`) with subtle directional arrows, special action tiles (`Roll Again`, `Ask Partner`), and a compact 1-line rules strip at top.

### 15. Graphic Organizers (Frayer / KWL / Venn / Plot / Interview Table) (`ws-frayer`, `ws-kwl`, `ws-table`)
- **Contains**: Clean CSS-Grid visual frames with generous interior writing space (`min-height: 32mm+` per quadrant) and crisp headers.

### 16. Self-Check Rubric, Challenge Box & Separate Answer Key (`ws-rubric`, `ws-challenge`, `ws-answer-key`)
- **Self-Check**: 3 checkbox metacognitive statements (`☐ I checked my verb tenses.`) or 3-level confidence circles (`Need Practice / Getting There / Mastered`).
- **Fast-Finisher Challenge**: Compact optional bonus prompt at bottom for differentiation.
- **Teacher's Answer Key**: Placed on a dedicated new page (`page-break-before: always; break-before: page;`) with concise numbered solutions, sample production answers, and optional teacher timing notes.
