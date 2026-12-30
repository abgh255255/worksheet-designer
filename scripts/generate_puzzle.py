#!/usr/bin/env python3
"""
Deterministic Educational Puzzle & Visual Generator for Worksheet Designer.
Zero external dependencies (Python 3 standard library only).

Subcommands:
  wordsearch  Generate a crisp HTML/CSS Word Search grid + Word Bank + Answer Key
  crossword   Generate an intersecting Crossword grid + Across/Down Clues + Answer Key
  clocks      Generate geometrically exact SVG Analog Clocks for Telling-Time worksheets

Examples:
  python generate_puzzle.py wordsearch --words "apple,banana,cherry,grape,mango,orange,peach,pear" --size 10 --seed 42
  python generate_puzzle.py crossword --pairs "SUNNY:Bright with sunshine|RAINY:Wet weather with drops|CLOUDY:Full of clouds|WINDY:Strong moving air|SNOWY:White winter weather" --seed 7
  python generate_puzzle.py clocks --times "07:00,08:30,09:15,11:45,03:20,06:05" --all-numbers
"""

from __future__ import annotations

import argparse
import html
import json
import math
import random
import re
import sys
from pathlib import Path


# ---------------------------------------------------------------------------
# 1. WORD SEARCH GENERATOR
# ---------------------------------------------------------------------------

def _clean_word(word: str) -> str:
    return re.sub(r"[^A-Za-z]", "", word).upper()


def generate_wordsearch(
    raw_words: list[str],
    size: int | None = None,
    allow_diagonal: bool = False,
    allow_reverse: bool = False,
    seed: int = 42,
) -> dict:
    rng = random.Random(seed)
    entries = [(w.strip(), _clean_word(w)) for w in raw_words if _clean_word(w)]
    if not entries:
        raise ValueError("Provide at least one valid alphabetic word.")

    longest = max(len(c) for _, c in entries)
    grid_size = max(size or max(10, longest + 2), longest)

    directions = [(0, 1), (1, 0)]  # Right, Down
    if allow_diagonal:
        directions.append((1, 1))
    if allow_reverse:
        directions.extend([(0, -1), (-1, 0)])
        if allow_diagonal:
            directions.extend([(-1, -1), (1, -1), (-1, 1)])

    # Retry up to 40 seeds/expansions to guarantee 100% word placement
    for attempt in range(40):
        cur_size = grid_size + (attempt // 15)
        grid = [["" for _ in range(cur_size)] for _ in range(cur_size)]
        placed: list[dict] = []
        answer_coords: set[tuple[int, int]] = set()

        ordered = sorted(entries, key=lambda x: len(x[1]), reverse=True)
        success = True
        for display, word in ordered:
            word_placed = False
            candidates = [
                (r, c, dr, dc)
                for r in range(cur_size)
                for c in range(cur_size)
                for dr, dc in directions
            ]
            rng.shuffle(candidates)
            for r, c, dr, dc in candidates:
                end_r = r + dr * (len(word) - 1)
                end_c = c + dc * (len(word) - 1)
                if not (0 <= end_r < cur_size and 0 <= end_c < cur_size):
                    continue
                if all(
                    grid[r + dr * i][c + dc * i] in ("", ch)
                    for i, ch in enumerate(word)
                ):
                    coords = []
                    for i, ch in enumerate(word):
                        rr, cc = r + dr * i, c + dc * i
                        grid[rr][cc] = ch
                        coords.append((rr, cc))
                        answer_coords.add((rr, cc))
                    placed.append({"word": display, "clean": word, "coords": coords})
                    word_placed = True
                    break
            if not word_placed:
                success = False
                break

        if success:
            filler = "EEEEEEEEEEEEAAAAAAAARRRRRRIIIIIIOOOOOOTTTTTTNNNNNNSSSSSSLLLLCCCCUUUUDDDPPPMMMHHHGGGBBFFYYWWKVXZJQ"
            for r in range(cur_size):
                for c in range(cur_size):
                    if not grid[r][c]:
                        grid[r][c] = rng.choice(filler)

            student_rows = []
            key_rows = []
            for r in range(cur_size):
                s_cells = "".join(f'<td class="ws-ws-cell">{grid[r][c]}</td>' for c in range(cur_size))
                k_cells = "".join(
                    f'<td class="ws-ws-cell{" ws-ws-cell--ans" if (r, c) in answer_coords else ""}">{grid[r][c]}</td>'
                    for c in range(cur_size)
                )
                student_rows.append(f"<tr>{s_cells}</tr>")
                key_rows.append(f"<tr>{k_cells}</tr>")

            chips = "\n    ".join(
                f'<span class="ws-chip">{html.escape(display)}</span>'
                for display, _ in entries
            )
            student_html = (
                '<div class="ws-wordsearch-wrap">\n'
                '  <table class="ws-wordsearch-table" aria-label="Word Search Puzzle">\n'
                f'    <tbody>\n      {"".join(student_rows)}\n    </tbody>\n'
                '  </table>\n'
                '  <div class="ws-word-bank">\n'
                f'    {chips}\n'
                '  </div>\n'
                '</div>'
            )
            answer_html = (
                '<table class="ws-wordsearch-table ws-wordsearch-table--key" aria-label="Word Search Answer Key">\n'
                f'  <tbody>\n    {"".join(key_rows)}\n  </tbody>\n'
                '</table>'
            )
            return {
                "type": "wordsearch",
                "seed": seed,
                "size": cur_size,
                "placed_count": len(placed),
                "words": [d for d, _ in entries],
                "student_html": student_html,
                "answer_html": answer_html,
            }

    raise RuntimeError("Could not place all words cleanly; try increasing --size or shortening words.")


# ---------------------------------------------------------------------------
# 2. INTERSECTING CROSSWORD GENERATOR
# ---------------------------------------------------------------------------

def generate_crossword(pairs: list[tuple[str, str]], seed: int = 42) -> dict:
    rng = random.Random(seed)
    cleaned = [(_clean_word(w), clue.strip()) for w, clue in pairs if _clean_word(w)]
    if len(cleaned) < 2:
        raise ValueError("Provide at least 2 WORD:Clue pairs for a crossword.")

    # Deduplicate by word while preserving order
    seen: set[str] = set()
    items: list[tuple[str, str]] = []
    for w, c in cleaned:
        if w not in seen:
            seen.add(w)
            items.append((w, c))

    best_solution = None

    for trial in range(30):
        # Start with longest word horizontally, shuffle ties on retries
        ordered = list(items)
        if trial == 0:
            ordered.sort(key=lambda x: len(x[0]), reverse=True)
        else:
            rng.shuffle(ordered)
            ordered.sort(key=lambda x: len(x[0]) + rng.uniform(-1.5, 1.5), reverse=True)

        board: dict[tuple[int, int], str] = {}
        placements: list[dict] = []

        def can_place(word: str, r0: int, c0: int, dr: int, dc: int) -> tuple[bool, int]:
            # Cell before start and cell after end must be empty
            if (r0 - dr, c0 - dc) in board or (r0 + dr * len(word), c0 + dc * len(word)) in board:
                return False, 0
            intersections = 0
            for i, ch in enumerate(word):
                rr, cc = r0 + dr * i, c0 + dc * i
                existing = board.get((rr, cc))
                if existing is not None:
                    if existing != ch:
                        return False, 0
                    intersections += 1
                else:
                    # Perpendicular neighbors must be empty to prevent accidental letter adjacency
                    if dr == 0:  # Horizontal word -> check above & below
                        if (rr - 1, cc) in board or (rr + 1, cc) in board:
                            return False, 0
                    else:  # Vertical word -> check left & right
                        if (rr, cc - 1) in board or (rr, cc + 1) in board:
                            return False, 0
            return True, intersections

        # Place first word horizontally at (0, 0)
        w0, clue0 = ordered[0]
        for i, ch in enumerate(w0):
            board[(0, i)] = ch
        placements.append({"word": w0, "clue": clue0, "r": 0, "c": 0, "dir": "across"})

        unplaced: list[tuple[str, str]] = []
        for word, clue in ordered[1:]:
            best_spot = None
            best_score = -1
            for (br, bc), bch in list(board.items()):
                for idx, ch in enumerate(word):
                    if ch != bch:
                        continue
                    for dr, dc, dname in ((0, 1, "across"), (1, 0, "down")):
                        r0, c0 = br - dr * idx, bc - dc * idx
                        ok, inter = can_place(word, r0, c0, dr, dc)
                        if ok and inter > 0:
                            score = inter * 10 - abs(r0) - abs(c0)
                            if score > best_score:
                                best_score = score
                                best_spot = (r0, c0, dr, dc, dname)
            if best_spot:
                r0, c0, dr, dc, dname = best_spot
                for i, ch in enumerate(word):
                    board[(r0 + dr * i, c0 + dc * i)] = ch
                placements.append({"word": word, "clue": clue, "r": r0, "c": c0, "dir": dname})
            else:
                unplaced.append((word, clue))

        if best_solution is None or len(placements) > len(best_solution[1]):
            best_solution = (board, placements, unplaced)
        if not unplaced:
            break

    assert best_solution is not None
    board, placements, unplaced = best_solution

    min_r = min(r for r, _ in board)
    max_r = max(r for r, _ in board)
    min_c = min(c for _, c in board)
    max_c = max(c for _, c in board)
    rows = max_r - min_r + 1
    cols = max_c - min_c + 1

    # Normalize coordinates to 0-based
    norm_board = {(r - min_r, c - min_c): ch for (r, c), ch in board.items()}
    for p in placements:
        p["r"] -= min_r
        p["c"] -= min_c

    # Assign standard crossword numbers top-to-bottom, left-to-right
    starts: dict[tuple[int, int], list[dict]] = {}
    for p in placements:
        starts.setdefault((p["r"], p["c"]), []).append(p)

    num_map: dict[tuple[int, int], int] = {}
    across_clues: list[tuple[int, str, str]] = []
    down_clues: list[tuple[int, str, str]] = []
    cur_num = 1
    for r in range(rows):
        for c in range(cols):
            if (r, c) in starts:
                num_map[(r, c)] = cur_num
                for p in starts[(r, c)]:
                    p["num"] = cur_num
                    if p["dir"] == "across":
                        across_clues.append((cur_num, p["clue"], p["word"]))
                    else:
                        down_clues.append((cur_num, p["clue"], p["word"]))
                cur_num += 1

    def render_table(show_answers: bool) -> str:
        tr_list = []
        for r in range(rows):
            tds = []
            for c in range(cols):
                if (r, c) not in norm_board:
                    tds.append('<td class="ws-cw-cell ws-cw-cell--block"></td>')
                else:
                    num_html = f'<span class="ws-cw-num">{num_map[(r, c)]}</span>' if (r, c) in num_map else ""
                    letter = norm_board[(r, c)] if show_answers else ""
                    tds.append(f'<td class="ws-cw-cell">{num_html}<span class="ws-cw-letter">{letter}</span></td>')
            tr_list.append(f"<tr>{''.join(tds)}</tr>")
        cls = "ws-crossword-table ws-crossword-table--key" if show_answers else "ws-crossword-table"
        return f'<table class="{cls}" aria-label="Crossword Grid"><tbody>{"".join(tr_list)}</tbody></table>'

    across_li = "\n      ".join(
        f"<li><strong>{n}.</strong> {html.escape(clue)} <span class='cue'>({len(w)})</span></li>"
        for n, clue, w in across_clues
    )
    down_li = "\n      ".join(
        f"<li><strong>{n}.</strong> {html.escape(clue)} <span class='cue'>({len(w)})</span></li>"
        for n, clue, w in down_clues
    )

    student_html = (
        '<div class="ws-crossword-wrap">\n'
        f'  {render_table(False)}\n'
        '  <div class="ws-cw-clues">\n'
        '    <div class="ws-cw-clue-col">\n'
        '      <h4>Across →</h4>\n'
        f'      <ul>\n      {across_li}\n      </ul>\n'
        '    </div>\n'
        '    <div class="ws-cw-clue-col">\n'
        '      <h4>Down ↓</h4>\n'
        f'      <ul>\n      {down_li}\n      </ul>\n'
        '    </div>\n'
        '  </div>\n'
        '</div>'
    )

    answer_list = ", ".join(
        [f"<strong>{n}A:</strong> {w}" for n, _, w in across_clues]
        + [f"<strong>{n}D:</strong> {w}" for n, _, w in down_clues]
    )
    answer_html = (
        f'{render_table(True)}\n'
        f'<p style="margin:6px 0 0; font-size:8.8pt;">{answer_list}</p>'
    )

    return {
        "type": "crossword",
        "seed": seed,
        "rows": rows,
        "cols": cols,
        "placed_count": len(placements),
        "unplaced_words": [w for w, _ in unplaced],
        "student_html": student_html,
        "answer_html": answer_html,
    }


# ---------------------------------------------------------------------------
# 3. ANALOG CLOCK SVG GENERATOR (TELLING TIME WORKSHEETS)
# ---------------------------------------------------------------------------

def _clock_svg(hour: int, minute: int, blank: bool = False, all_numbers: bool = False) -> str:
    cx, cy, r = 60, 60, 52
    ticks = []
    for i in range(60):
        ang = math.radians(i * 6 - 90)
        is_major = i % 5 == 0
        r_in = r - (8 if is_major else 4)
        x1, y1 = cx + r_in * math.cos(ang), cy + r_in * math.sin(ang)
        x2, y2 = cx + (r - 1.5) * math.cos(ang), cy + (r - 1.5) * math.sin(ang)
        sw = "1.8" if is_major else "0.8"
        col = "#1E293B" if is_major else "#94A3B8"
        ticks.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"/>')

    nums = []
    hours_to_show = range(1, 13) if all_numbers else (12, 3, 6, 9)
    for h in hours_to_show:
        ang = math.radians(h * 30 - 90)
        nr = r - 15.5
        nx, ny = cx + nr * math.cos(ang), cy + nr * math.sin(ang) + 3.5
        nums.append(
            f'<text x="{nx:.1f}" y="{ny:.1f}" text-anchor="middle" font-size="9.5" '
            f'font-weight="700" fill="#1E293B" font-family="Plus Jakarta Sans, Inter, sans-serif">{h}</text>'
        )

    hands = ""
    if not blank:
        h_deg = (hour % 12) * 30.0 + minute * 0.5 - 90.0
        m_deg = minute * 6.0 - 90.0
        hx = cx + 26 * math.cos(math.radians(h_deg))
        hy = cy + 26 * math.sin(math.radians(h_deg))
        mx = cx + 38 * math.cos(math.radians(m_deg))
        my = cy + 38 * math.sin(math.radians(m_deg))
        hands = (
            f'<line x1="{cx}" y1="{cy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="var(--ws-primary, #0F766E)" stroke-width="3.6" stroke-linecap="round"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="#1E293B" stroke-width="2.2" stroke-linecap="round"/>'
        )

    return (
        f'<svg class="ws-clock-svg" viewBox="0 0 120 120" role="img" aria-label="Clock {hour:02d}:{minute:02d}">'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" stroke="var(--ws-ink, #1E293B)" stroke-width="2.2"/>'
        f'{"".join(ticks)}{"".join(nums)}{hands}'
        f'<circle cx="{cx}" cy="{cy}" r="3.2" fill="var(--ws-accent, #D97706)"/>'
        '</svg>'
    )


def _time_in_words(hour: int, minute: int) -> str:
    h12 = hour % 12 or 12
    nxt = (h12 % 12) + 1
    if minute == 0:
        return f"{h12} o'clock"
    if minute == 15:
        return f"quarter past {h12}"
    if minute == 30:
        return f"half past {h12}"
    if minute == 45:
        return f"quarter to {nxt}"
    if minute < 30:
        return f"{minute} past {h12}"
    return f"{60 - minute} to {nxt}"


def generate_clocks(
    times: list[str],
    cols: int = 3,
    blank: bool = False,
    all_numbers: bool = False,
) -> dict:
    parsed: list[tuple[int, int]] = []
    for t in times:
        m = re.match(r"^\s*(\d{1,2}):(\d{2})\s*$", t)
        if not m:
            raise ValueError(f"Invalid time format '{t}'. Expected HH:MM (e.g., 08:30).")
        hh, mm = int(m.group(1)), int(m.group(2))
        if not (0 <= hh <= 23 and 0 <= mm <= 59):
            raise ValueError(f"Time out of range: '{t}'.")
        parsed.append((hh, mm))

    cards = []
    answers = []
    for idx, (hh, mm) in enumerate(parsed, start=1):
        svg = _clock_svg(hh, mm, blank=blank, all_numbers=all_numbers)
        label = (
            f'<div class="ws-clock-prompt"><strong>{idx}.</strong> {hh:02d}:{mm:02d}</div>'
            if blank
            else f'<div class="ws-clock-prompt"><strong>{idx}.</strong> <span class="blank blank--sm"></span></div>'
        )
        cards.append(f'  <div class="ws-clock-card">{svg}{label}</div>')
        answers.append(f"<strong>{idx}.</strong> {hh:02d}:{mm:02d} ({_time_in_words(hh, mm)})")

    student_html = (
        f'<div class="ws-clock-grid" style="grid-template-columns: repeat({cols}, 1fr);">\n'
        + "\n".join(cards)
        + "\n</div>"
    )
    answer_html = "<p style='margin:0; line-height:1.7;'>" + " &nbsp;·&nbsp; ".join(answers) + "</p>"
    return {
        "type": "clocks",
        "count": len(parsed),
        "blank_faces": blank,
        "student_html": student_html,
        "answer_html": answer_html,
    }


# ---------------------------------------------------------------------------
# CLI ENTRYPOINT
# ---------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic puzzle & SVG generator for worksheet-designer.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_ws = sub.add_parser("wordsearch", help="Generate a Word Search grid + Answer Key")
    p_ws.add_argument("--words", required=True, help="Comma-separated word list")
    p_ws.add_argument("--size", type=int, default=None, help="Grid width/height (auto if omitted)")
    p_ws.add_argument("--allow-diagonal", action="store_true", help="Allow diagonal placements (B1+)")
    p_ws.add_argument("--allow-reverse", action="store_true", help="Allow reverse placements (B2+)")
    p_ws.add_argument("--seed", type=int, default=42, help="Deterministic RNG seed")
    p_ws.add_argument("--out", help="Optional JSON output file path")

    p_cw = sub.add_parser("crossword", help="Generate an intersecting Crossword + Clues + Answer Key")
    p_cw.add_argument("--pairs", required=True, help='Pipe-separated "WORD:Clue|WORD2:Clue2" list')
    p_cw.add_argument("--seed", type=int, default=42, help="Deterministic RNG seed")
    p_cw.add_argument("--out", help="Optional JSON output file path")

    p_cl = sub.add_parser("clocks", help="Generate exact SVG Analog Clocks")
    p_cl.add_argument("--times", required=True, help="Comma-separated HH:MM list (e.g., 07:00,08:30,09:15)")
    p_cl.add_argument("--cols", type=int, default=3, help="Number of grid columns (default: 3)")
    p_cl.add_argument("--blank", action="store_true", help="Draw blank clocks so students draw the hands")
    p_cl.add_argument("--all-numbers", action="store_true", help="Show all 1-12 clock numbers (recommended for kids)")
    p_cl.add_argument("--out", help="Optional JSON output file path")

    args = parser.parse_args()

    if args.cmd == "wordsearch":
        words = [w.strip() for w in args.words.split(",") if w.strip()]
        result = generate_wordsearch(
            words,
            size=args.size,
            allow_diagonal=args.allow_diagonal,
            allow_reverse=args.allow_reverse,
            seed=args.seed,
        )
    elif args.cmd == "crossword":
        pairs = []
        for chunk in args.pairs.split("|"):
            if ":" not in chunk:
                raise ValueError(f"Expected WORD:Clue format in '{chunk}'")
            w, clue = chunk.split(":", 1)
            pairs.append((w.strip(), clue.strip()))
        result = generate_crossword(pairs, seed=args.seed)
    else:
        times = [t.strip() for t in args.times.split(",") if t.strip()]
        result = generate_clocks(
            times,
            cols=args.cols,
            blank=args.blank,
            all_numbers=args.all_numbers,
        )

    payload = json.dumps(result, indent=2, ensure_ascii=False)
    if args.out:
        Path(args.out).write_text(payload, encoding="utf-8")
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
