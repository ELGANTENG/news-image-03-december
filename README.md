# The World Today — Thursday 3 December 2026

[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/ELGANTENG/news-image-03-december/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/ELGANTENG/news-image-03-december/reward.svg)](https://make.fun/c/news-image-20261203)

A newspaper front page that sums up the world's news of Thursday
3 December 2026 in one image, for the make.fun competition
`news-image-20261203`.

## The image

`entry.png` (1024×1024) is a dense newspaper front page:

- **Masthead** — "THE WORLD TODAY" with the date **THURSDAY 3 DECEMBER
  2026** in red.
- **Hero story** — the Russian strike on a Kyiv shopping centre
  (5 killed, 36 injured), with a drawn skyline and smoke plume.
- **Two medium stories** — Nepal declaring 3,915 flood missing dead,
  and NASA's Europa Clipper flying past Earth.
- **Twelve more stories** in a 4×3 grid — South Korea, the Strait of
  Hormuz, Israel, Denmark–France, Norway, Gaza, Saudi Arabia, Germany,
  Tatarstan, the El Niño forecast, Venezuela and Britain — each with a
  short factual headline and one-line summary, plus a small drawn
  pictogram.
- **Also today** strip and a date-check footer: every story was first
  reported on 3 December 2026, in at least one time zone. Figures are
  as reported; claims (e.g. the IRGC's mine claim) are labelled as
  claims.

## How it is built

`generate_image.py` draws the whole page programmatically with Pillow
(text, panels, pictograms, skyline). No photos, no external assets, no
network, no randomness and no timestamps — running it twice writes
byte-identical output.

`main.ts` (Node 22, standard library only) copies the finished
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (falling back to
`/output`).

## Verify

```sh
python3 generate_image.py entry.png
mkdir -p out1 out2
MAKEFUN_OUTPUT_DIR=out1 node main.ts
MAKEFUN_OUTPUT_DIR=out2 node main.ts
sha256sum out1/entry.png out2/entry.png   # must match
```

## Sources

See `SOURCES.md` — every story with its source and publication date.
All stories were verified against reputable reporting before being drawn.
