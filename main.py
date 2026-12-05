#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call — entry program.

Writes one short ETH forecast for the next day to /output/entry.txt.
The call is grounded in live market data checked 2026-12-05 ~22:30 UTC
(05:30 WIB, 2026-12-06):

  * ETH ~$1,340 (CoinGecko $1,340.04; Kraken $1,343), -10.5% in 24h,
    24h range $1,240-$1,427.
  * ~$600M of ETH longs liquidated in 24h (CoinGlass); market-wide
    ~$3.55B, ~89% longs. OKX ETH open interest fell $1.414B -> $1.282B
    in a single hour.
  * US spot ETH ETFs: 14 straight outflow sessions, $957M out
    Nov 16-Dec 4.
  * Daily RSI below 18; price ~33% under its 200-day average.
  * The overnight low was $1,313 on Coinbase, the lowest since Jan 2023;
    the sell-off accelerated after the NSA/CISA/White House joint
    statement urging a faster move to post-quantum cryptography.

Thesis: the flush was forced selling, and the forced sellers are spent.
What is left is a slow ETF drip, not a cliff, while the tape is at a
capitulation extreme — so the sharpest next-day call is mean reversion,
not continuation. Single clear view, one mechanism, one checkable
invalidation: a 4-hour close below the $1,313 overnight low.
"""

import os

ENTRY_TEXT = (
    "ETH closes Dec 6 at $1,410. The forced sellers are spent: $600M of ETH "
    "longs liquidated in 24 hours and OKX open interest fell $132M in one "
    "hour, so the selling behind the flush is done \u2014 the marginal seller "
    "is gone. What remains is slow ETF outflow, a daily drip, not a cliff. "
    "ETH's daily RSI is below 18 and price sits 33% under its 200-day "
    "average, a capitulation extreme that favours mean reversion over "
    "continuation. The quantum headline that sped the fall changes no cash "
    "flow. Wrong if a 4-hour candle closes below $1,313, the overnight low "
    "\u2014 that reopens the cascade toward $1,250."
)

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 600, f"entry is {len(text)} chars, must be 1-600"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")


if __name__ == "__main__":
    main()
