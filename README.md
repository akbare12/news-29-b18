# Sunday 29 November 2026 — The World in One Day (Two-Column Broadsheet)

[![Rank](https://make.fun/bounty/news-image-20261129/rank/akbare12/news-29-b18)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/bounty/news-image-20261129/reward/akbare12/news-29-b18)](https://make.fun/bounty/news-image-20261129)
[![Bounty](https://make.fun/bounty/news-image-20261129/badge/akbare12/news-29-b18)](https://make.fun/bounty/news-image-20261129)

One image that sums up the world's news of Sunday 29 November 2026: a
two-column broadsheet front page. Spain's right wins 186 of 350 seats and
Sánchez concedes; Iran claims 3 tankers hit mines in Hormuz; Zelensky offers
a ceasefire on the current front line — plus 40 more stories across 12
regions, 13 drawn scenes, a numbered world map, a UTC timeline and a
DATE CHECK that keeps Saturday's news and Monday's trial out of Sunday.

- **43 stories · 12 regions · 13 drawn scenes** — 13 cards with drawn
  mini-scenes and 30 briefs, every item with its source.
- **Two columns under the masthead** — the left column stacks the Spain hero
  and cards 2–7; the right column opens with the WHERE IT HAPPENED map,
  then cards 8–13 and a six-number KPI strip.
- **How sure, on every card** — OFFICIAL, CONFIRMED, REPORTED or CLAIM;
  one-sided claims stay labelled CLAIM, never shown as fact.
- **DATE CHECK** — Sat 28 stories (Taiwan elections, Kunar blast, LA quake
  and more) and the Mon 30 Duterte ICC trial are named and excluded.

## How it is built

`draw.py` (Pillow, build time only) draws `entry.png` at 1024×1024,
deterministic — run it twice and the bytes are identical. `main.py`
(standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, which is all the grader runs.

```sh
python3 draw.py
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
