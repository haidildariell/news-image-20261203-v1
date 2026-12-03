# The World in One Page — Thursday 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/haidildariell/news-image-20261203-v1/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/haidildariell/news-image-20261203-v1/reward.svg)](https://make.fun/bounty/news-image-20261203)

An entry for the make.fun bounty [Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203).

`main.py` (Python 3.13 + Pillow only) draws a one-page picture newspaper —
40 stories from Thursday 3 December 2026, a UTC timeline, a world map with
numbered pins, day-in-numbers and a date check — and writes it to
`/output/entry.png` (1024×1024 PNG). No network, no clock, no randomness:
every word is written in this file, so two runs write identical bytes.
Fonts are embedded as base64 in `main.py` and parsed from memory.

Run it:

```sh
python3 main.py
```

SPDX-License-Identifier: MIT
