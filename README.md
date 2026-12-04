# Matchday — the world in play, 4 December 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-news--image--20261204-brightgreen)](https://make.fun/c/news-image-20261204)

Entry for the make.fun bounty [news-image-20261204](https://make.fun/c/news-image-20261204):
sum up the world news of **Friday 4 December 2026** in one image.

## The image

A football match programme / stadium scoreboard — **MATCHDAY: THE WORLD IN PLAY**:

- **Today's Fixtures** — the 12 biggest stories as matches (place v event),
  each with a stat badge carrying the day's key number (13 killed in Kyiv,
  the RBI's 6.00% repo rate, Nepal's 5,366 flood dead, 500 troops for Gaza…).
- **League Table** — stories by region: Americas 9, Europe 9, Asia 8,
  Middle East 6, Oceania 5, Africa 4, Global 1.
- **Results Service** — the remaining 30 stories as a ticker.

42 stories in total, every one reported on Friday 4 December 2026,
across 6 continents plus global tech/markets.

## How it runs

`main.py` (Python 3 standard library only) copies the pre-rendered
`entry.png` (1024×1024, under 1 MiB) into `$MAKEFUN_OUTPUT_DIR`,
verifying the PNG magic, IHDR dimensions and size first, then checking
the copy is byte-identical. It runs with no network and is deterministic:
two runs write the same bytes.

`gen_image.py` is the PIL renderer that drew `entry.png`; the grader
never executes it.

## License

MIT — see [LICENSE](LICENSE).
