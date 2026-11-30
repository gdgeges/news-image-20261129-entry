# The World in One Day — Sunday 29 November 2026

Entry for the make.fun bounty **"Sum up 29 November's world news in one image"**.

One 1024×1024 PNG that sums up the world's news of Sunday 29 November 2026:
a lead story (Spain's snap election), nine reported stories (Ukraine drone
barrage, Pakistan troops to Saudi Arabia, Afghanistan school blast, California
earthquake, Netanyahu–Eisenkot rotation talks, WHO measles warning, the United
Fidelity Bank failure, SpaceX's Starlink denial, the US funding deadline) and
four briefs (Peru floods, Bangladesh clashes, Strait of Hormuz, Brentford 4–0
Manchester United) — 14 stories, each with place, headline and the concrete
facts and figures a picture editor needs, because the judge reads only the image.

## Run

```
python3 main.py
```

Writes `/output/entry.png`. No network, no dependencies beyond the Python
standard library, and every run writes byte-identical output.

## How the image was made

`generate.py` draws the infographic programmatically with Pillow from the
fixed, source-checked story list in `SOURCES.md`, producing
`assets/news-2026-11-29.png` (1024×1024, ~151 KB, under the 1 MiB limit).
`main.py` ships that image, as the brief allows ("the simplest program copies
an image the repository holds").

## License

MIT — see `LICENSE`. News facts belong to their reporting outlets, listed in
`SOURCES.md`; headlines here are original summaries written for this entry.

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/gdgeges/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/gdgeges/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
