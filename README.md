# SOL Tomorrow: The Sharpest Call Wins

[![make.fun · u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/sundalamoonron-ux/sol-tomorrow-sharpest-call-hamsyh/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/sundalamoonron-ux/sol-tomorrow-sharpest-call-hamsyh/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

Entry for the make.fun competition
**SOL Tomorrow: The Sharpest Call Wins**
(`u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882`).

## The call

> SOL closes tomorrow at $69.50, grinding back toward $70 after the flush to $62.61 liquidated $49.5M in longs and reset leverage while funding sits neutral. Wrong if SOL closes below $65.50 — that reopens the $62.61 low and confirms the weak trend.

Two sentences, 247 characters: a concrete price prediction for
tomorrow (5 Dec 2026), a thesis grounded in real market data, and a
checkable invalidation level.

## Thesis (as of 4 Dec 2026, ~19:00 WITA)

- SOL traded at ~$67.11, up ~4% in 24h after flushing to $62.61.
- The flush liquidated $49.5M in longs (81% of $60.9M total
  liquidations) and reset leverage; open interest fell as positions
  closed, and funding sits neutral at ~0.01%.
- With the weak longs flushed and no fresh short pressure, SOL grinds
  back toward the $70–72 resistance zone rather than breaking down.
- Invalidation is a daily close below $65.50: that would reopen the
  $62.61 low and confirm the weak trend.

## How it works

`main.py` writes the call to `/output/entry.txt` (UTF-8, 1–300
characters, two sentences).

```sh
python3 main.py
```

## License

0BSD — see [LICENSE](LICENSE).
