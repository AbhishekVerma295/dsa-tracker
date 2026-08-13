# DSA Tracker

A pattern-first DSA interview tracker — **620 questions**, **39 topics**, **123 interview patterns**,
merged from Blind 75, NeetCode 150, Grind 169 and the Striver sheets.

Built for software engineering internship and placement prep (FAANG + top product companies), in Java.

**Live site:** <https://abhishekverma295.github.io/dsa-tracker/>

---

## Why this exists

Most question lists are flat. Interviewers don't test topics, they test **patterns** — "Trees" isn't a
skill, "find the LCA by post-order aggregation" is. Every question here sits inside a named pattern,
and inside each pattern the difficulty ramps Easy → Medium → Hard, so you build one technique at a
time instead of bouncing randomly through a spreadsheet.

## Features

- **620 questions** in one searchable, filterable table — by topic, pattern, difficulty, status,
  company, curated sheet, priority track
- **One-click status cycling** — Not Started → Solved → Revised → Mastered
- **Spaced repetition** — Day 1 / 3 / 7 / 14 review dates generated from your solved date, with
  overdue and due-today flags
- **Per-question detail** — time/space complexity, confidence 1–5, mistakes made, key insight
- **Priority tracks** — P1 Core (166), P2 High Value (146), P3 Depth (308), so 620 isn't a wall
- **Shareable URLs** — every filter combination round-trips through the address bar
- **Keyboard-driven** — `/` search, `j`/`k` move, `s` solve, `o` open
- **Dark mode**, fully responsive, works on a phone
- **Your data stays yours** — everything is in your browser's localStorage, with JSON export/import

## Data accuracy

| Source | Count | Accuracy |
|---|---|---|
| Blind 75 | 75 | **Exact** — the full canonical list, asserted at build time |
| NeetCode 150 | 150 | **Exact** — the full canonical list, asserted at build time |
| Grind 169 | 158 | Indicative — Grind generates a per-user list by timeframe |
| Striver SDE / A2Z | 221 | Indicative — Striver's sheets are periodically revised |
| Premium-only | 40 | Flagged so you can skip or substitute them |

Company tags come from publicly reported interview experiences (LeetCode Discuss, Glassdoor).
They indicate what a company has historically favoured — **signals, not leaks**.

## Tech stack

Deliberately boring, because it has to be free forever and never break:

- **Vanilla JS (ES modules)** — no build step, no framework, no `npm install`
- **Python 3 (stdlib only)** — the data pipeline that generates `data/questions.json`
- **GitHub Pages + Actions** — free static hosting, redeploys on every push
- **localStorage** — no backend, no database, no signup, no cold starts

## Running locally

ES modules need HTTP, so open it through a server rather than double-clicking `index.html`:

```bash
python -m http.server 8000
```

Then visit <http://localhost:8000>.

## Regenerating the data

`tools/data_part1-3.py` is the curated question bank and the single source of truth.
Edit it, then rebuild:

```bash
python tools/build_data.py
```

The same bank also generates a full Excel workbook and a PDF user guide, so the spreadsheet
and the website can never drift apart:

```bash
pip install openpyxl reportlab
python tools/build.py && python tools/make_pdf.py && python tools/validate.py
```

Outputs land in `downloads/`. The workbook has 23 sheets and ~14,400 live formulas
(dashboard, heat maps, spaced repetition, weak-area ranking, company progress).

## Project structure

```
index.html                 # single entry point
assets/css/styles.css      # design system, light + dark
assets/js/
  app.js                   # shell, hash router, theme
  store.js                 # localStorage, spaced repetition, export/import
  views/questions.js       # the question browser
  views/settings.js        # backup, restore, housekeeping
data/questions.json        # generated - do not hand-edit
tools/
  question_bank.py         # topics, patterns, canonical lists (stdlib only)
  data_part1-3.py          # the 620-question bank
  build_data.py            # -> data/questions.json
  build*.py, make_pdf.py   # -> downloads/*.xlsx, *.pdf
```

## Roadmap

- [x] Question browser, filters, search, status tracking, spaced-repetition dates
- [x] Backup / restore
- [ ] Dashboard with topic mastery heat map
- [ ] Revision queue screen
- [ ] Analytics and charts
- [ ] Interview log
- [ ] Practice timer and streaks
- [ ] PWA / offline install

## A note on storage

Progress lives in **this browser only**. There's no account and no server — that's what keeps it
free and instant. Use **Settings → Download backup** regularly, especially before clearing browser
data or switching machines.

## Licence

MIT — see [LICENSE](LICENSE).
