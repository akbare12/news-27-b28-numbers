# Friday 27 November 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akbare12/news-27-b28-numbers/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akbare12/news-27-b28-numbers/reward.svg)](https://make.fun/bounty/news-image-20261127)

Entry for the make.fun bounty **news-image-20261127**: sum up 27 November
2026's world news in one image (1024×1024, under 1 MiB).

## The page

A newspaper front page in cream, navy, red and gold. A giant serif date
leads — **Friday 27 November 2026** — over a strip of six numbers
(155 drones · 83 jet Shaheds · 110 downed · 27 locations hit · 65-65 ·
$97.71 Brent), a region bar (Europe 21 · Middle East 5 · Asia-Pacific 8 ·
Americas 3 · Africa 1) and one verified UTC timestamp (01:00, the NZ
official count).

Three heroes, side by side: Russia's 155-drone night over Ukraine, the EU
summit ending with no deal on the €45bn Ukraine loan, and Zelenskyy telling
the BBC that calling Putin a friend is like befriending Hitler. Twelve
drawn cards follow in a 4×3 grid — New Zealand hung at 65-65, Brent near
$97.71, China stocks +4.2%, a drone over Latvia, the Yefremov plant hit,
the Sevastopol blackout, 2,000 migrants reaching the Canary Islands, ~1M
without power in the US Thanksgiving storm, Nvidia chips found in China,
Ebola passing 12,000 cases in Congo, the Mecca defence pact, and Russian
sabotage in Europe up 16% — then 23 more dated briefs, a dotted world map
with numbered pins, a red-border DATE CHECK (stories from earlier days
left out on purpose, plus what has not happened yet) and a HOW SURE
legend. 38 stories in total, every one sourced per story.

The DATE CHECK leaves out COP31 (22 Nov), the Macy's parade, Trump
tariffs, the Houthi Ras Tanura strike, SpaceX Starmind and Shenzhou-24
(all 25 Nov) — and notes what is not yet decided: the COP31 final vote
and the EU summit of 17–18 December.

## How it is built

- `gen.py` renders `entry.png` with Pillow at build time (drawn scenes,
  not photographs).
- `main.py` is standard-library only: it copies `entry.png` to
  `MAKEFUN_OUTPUT_DIR/entry.png` (mode 0644, readable by the scorer).

## Run it

```sh
python3 gen.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Verification

Before this entry was reported, `main.py` was run inside a clean venv
with no Pillow installed, from a different working directory, against a
read-only copy of the repository and an empty output folder: exit 0,
byte-identical output, mode 0644. The image is 1024×1024 and under
1 MiB.

## License

MIT — see `LICENSE`.
