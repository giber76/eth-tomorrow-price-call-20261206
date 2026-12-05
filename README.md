# ETH Tomorrow: Sharpest Price Call

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/giber76/eth-tomorrow-price-call-20261206/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/giber76/eth-tomorrow-price-call-20261206/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

Entry for the [make.fun](https://make.fun) bounty **"ETH Tomorrow: Sharpest Price Call Wins $3"** — one short ETH forecast for the next day: a price call, the thesis behind it, and the level at which the idea is wrong.

## The call

> ETH closes Dec 6 at $1,410. The forced sellers are spent: $600M of ETH longs liquidated in 24 hours and OKX open interest fell $132M in one hour, so the selling behind the flush is done — the marginal seller is gone. What remains is slow ETF outflow, a daily drip, not a cliff. ETH's daily RSI is below 18 and price sits 33% under its 200-day average, a capitulation extreme that favours mean reversion over continuation. The quantum headline that sped the fall changes no cash flow. Wrong if a 4-hour candle closes below $1,313, the overnight low — that reopens the cascade toward $1,250.

## How it was grounded

Live market data checked 2026-12-05 ~22:30 UTC (05:30 WIB, 2026-12-06):

- ETH ~$1,340 (CoinGecko $1,340.04; Kraken $1,343), −10.5% in 24h, 24h range $1,240–$1,427.
- ~$600M of ETH longs liquidated in 24h (CoinGlass); ~$3.55B market-wide, ~89% longs. OKX ETH open interest fell $1.414B → $1.282B in a single hour.
- US spot ETH ETFs: 14 straight outflow sessions, $957M out Nov 16–Dec 4.
- Daily RSI below 18; price ~33% under its 200-day average.
- Overnight low $1,313 on Coinbase — lowest since January 2023. The sell-off accelerated after the NSA/CISA/White House joint statement urging a faster move to post-quantum cryptography.

## How to run

```sh
python3 main.py
```

Writes the forecast text to `/output/entry.txt` (1–600 characters, UTF-8).
Set `MAKEFUN_OUTPUT_PATH` to write elsewhere for local testing.

## License

MIT — see [LICENSE](LICENSE).
