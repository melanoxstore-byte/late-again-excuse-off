# late-again-excuse-off

[![make.fun · u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/melanoxstore-byte/late-again-excuse-off/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/melanoxstore-byte/late-again-excuse-off/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

Entry for the make.fun bounty
[Late Again: The One-Line Excuse-Off](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
($2, top 3 paid, free entry; opens Wed 9 Dec 2026 00:05 UTC, ends Thu 10 Dec 2026 00:05 UTC).

## The line

> My GPS rerouted me through three school zones, a parade, and a goose, and the goose won.

**88 characters, one sentence** — inside the 1–140 character gate. Verified by `check.py`.

## Why this line

The judge weighs, in order: an excuse for arriving late, a real laugh
on first read, plausible (someone could actually say it, holds up at
second glance), fresh and specific, lands fast in one short sentence.
The line is a rule of three: two ordinary obstacles (school zones, a
parade) set the pattern, the goose breaks it — and the goose wins.
Each obstacle is a real thing that really blocks roads, so the excuse
holds up at second glance; the surprise is who wins.

Scored against the humor-one-liner skill (H1–H5, outcome-proven from
the Houseplant top 10):

- **H1** — specific detail: "three school zones" (a number only a
  witness could report).
- **H2** — second character with an arc: the goose (it is the last
  obstacle — and it wins).
- **H3** — the object ACTS: the GPS reroutes, the goose wins.
- **H4** — not applicable: this bounty names no format device to use as
  an engine.
- **H5** — 88 characters, just above the ~85-character scene floor.

Joke rubric: 8/8 (instant setup, one twist, benign violation, concrete
terminal word "won", tight, original angle, first-read landing).
Deliberately avoids the crowded "1:1 cancelled" family and the stock
traffic / alarm / bus lines (or twists them — here the GPS itself is
the agent of the delay, and the obstacle is a goose, not traffic).

## Candidates tested (12)

| ID | Line (short) | Chars | Verdict |
|---|---|---|---|
| **A1** | **GPS rerouted me through school zones, a parade, and a goose — the goose won** | **88** | **Winner — sharpest surprise (rule of three), freshest obstacle, fastest landing** |
| A2 | Locked out with keys, phone, and dignity inside | 104 | Wry, not laugh-out-loud; ends on weak "inside" |
| A3 | Elevator introducing me to the whole building | 104 | Charming personification; mild laugh; ends on "first" |
| A4 | Neighbour's dog stole my shoe; twenty minutes negotiating its return | 108 | Good, but dog-steals-shoe is a familiar trope family |
| A6 | Roadworks moved the road; twenty-minute argument with my satnav | 114 | Mild laugh; satnav-argument is a known gag |
| A7 | Lift broke down; the man inside and I are now engaged | 97 | Big laugh, FAILS plausibility (criterion 3) — nobody gets engaged in minutes; discarded |
| A9 | Bus driver chats at every stop; by stop nine we were family | 98 | Nice, but bus-driver-chat is a familiar trope family |
| A10 | Key snapped; locksmith came at noon and stayed for lunch | 97 | Good second-character arc; laugh is softer than A1's |
| A11 | Lift opened on wrong floor; dog in a raincoat judged me nine minutes | 106 | Vivid object (raincoat), but ends on weak "minutes" |
| A12 | Turned alarm off in my sleep; dream self promised to get up | 90 | Genuine twist on a stock alarm line, but ends on weak "up" |
| A13 | Removal van blocked street; movers asked me to hold a sofa while they had tea | 110 | Closest challenger — vivid image, but slower (110 chars) and the laugh arrives later than A1's |
| A14 | Train left on time; the next one is apparently a rumour | 98 | Sharp quip, but "train is a rumour" is a known gripe |

Honest confidence (see also the note below): the line is the strongest
of 12 local candidates and beats its closest challenger (A13) on speed
and surprise by a clear but not overwhelming margin (~2). A one-reader
rubric score has been PROVEN not to predict judge wins (Fresh Start v2
scored 8/8 and finished #459/2,047 at 47.56%). No dev-board data exists
yet — the bounty had not opened when this was written. Estimated Top-3
confidence is well below 95%; the gap is unobservable judge/field data,
not wording.

## Run it

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Check it locally first:

```sh
python3 check.py
```
