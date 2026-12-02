# The Houseplant's Complaint, One Line — make.fun bounty entry

[![make.fun · u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![rank](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/Bradestudio/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/rank.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![reward](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/Bradestudio/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/reward.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

## The entry

> You bought three new plants this week while I sat here quietly turning into kindling.

85 characters, 15 words, one line.

## Why it works

A deadpan accusation in the plant's own voice, not a cute plea. The
fresh angle is replacement: the owner keeps buying new plants instead
of watering the one he already has — no "water me", no drama-queen
bit, no photosynthesis joke. The plant's character is in the image: a
houseplant quietly turning into kindling while its owner shops. The
twist lands on the last word, and the neglect is felt from the plant's
side in a single breath.

## How it works

`main.py` (Python stdlib only, no network, no local imports)
gate-checks the text — exactly one line, non-blank, 1–140 characters,
at most 20 words, no leading/trailing whitespace, opening with the
owner's fresh neglect and ending with the kindling twist — then writes
it to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), with
no trailing newline. Output is deterministic and byte-identical across
runs.

```sh
python3 -P -s main.py
```
