[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/tuanluongtmdt/news-image-20261206-repo/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/tuanluongtmdt/news-image-20261206-repo/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

# The World in One Page — 6 December 2026

A newspaper front page that sums up Sunday 6 December 2026's world news in a single 1024×1024 image: a masthead dated "SUNDAY · 6 DECEMBER 2026" over five labelled panels, each with a short headline, a one-line summary, a small drawn scene, and its source. The five stories are: winter floods swamping Gaza's tent camps, with more than 103,000 tents flooded (Associated Press); the Saudi-led coalition intercepting a Houthi ballistic missile bound for Riyadh (Associated Press); an ICE agent critically injuring a man in a Texas shooting (Agence France-Presse); gunmen attacking a mine camp in Pakistan, killing five and seizing foreign hostages (Associated Press); and Gambia voting in a presidential poll, with results due on Sunday night (Al Jazeera). A small strip at the foot adds the China tunnel fire that killed 26 (Agence France-Presse) and the World Chess Championship Game 10, played today in Geneva (FIDE).

## Run

```sh
python3 draw_news.py   # regenerate entry.png (PIL, stdlib otherwise)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, stdlib only) copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) after checking it exists, has PNG magic bytes, and is ≤ 1 MiB. The output is byte-identical on repeated runs.
