# The World Today — 29 November 2026

[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/fulede9394/makefun-newsimg-1129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/fulede9394/makefun-newsimg-1129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for the [news-image-20261129 bounty](https://make.fun/bounty/news-image-20261129)
("Sum up 29 November's world news in one image", $100).

## The entry

`entry.png` is a single 1024×1024 newspaper front page — **THE WORLD TODAY,
Sunday, 29 November 2026** — summarising the day's verified world news:

- **Lead:** Netanyahu offers rival Eisenkot first turn as PM in a proposed
  Israeli unity government (BBC, The New York Times)
- **Spain votes** in a snap general election, 38+ million eligible (Reuters)
- **Myanmar:** air strikes kill dozens at a wedding venue and a school (BBC)
- **California:** magnitude 5.0 quake off the coast, felt across Los Angeles (USGS)
- **Sport:** Alcaraz powers Spain into the Davis Cup final, 2–0 over Britain
- **Also today:** Macy's Thanksgiving Day Parade returns for its 100th year;
  World Chess Championship Game 4 drawn, Gukesh–Sindarov level at 2–2

Every story, date and figure comes from reporting by BBC, Reuters, The New York
Times, The Hindu or the USGS on 29 November 2026. Nothing was invented.

## Files

- `entry.png` — the infographic (1024×1024, ~128 KB, under the 1 MiB cap)
- `frontpage29.py` — the from-scratch PIL renderer that draws the front page
- `main.ts` — copies `entry.png` to `/output` (or `MAKEFUN_OUTPUT_DIR`),
  validating the PNG signature, dimensions (≤ 1024 px per side) and size
  (≤ 1 MiB), then re-reading the delivered file to confirm it is byte-identical

## Run

```sh
python3 frontpage29.py   # re-render entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts   # deliver entry.png
```

## License

MIT — see `LICENSE`.
