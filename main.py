#!/usr/bin/env python3
"""Call the Bitcoin number.

Writes a single definite Bitcoin price call for 00:00 UTC on 8 December 2026
plus one sentence of reasoning to /output/entry.txt (or ./output/entry.txt
when /output is unavailable).

The call is grounded on the live CoinGecko BTC price fetched at build time:
  BTC $43,169 USD, -2.82% in 24h, -27.32% in 7 days,
  24h low $41,034, 24h high $45,275, fetched 2026-12-06 01:16 UTC
  (2026-12-06 09:16 +08).

Deterministic: no network, no clock, no randomness. The program writes the
same bytes on every run.
"""

import os

ENTRY_TEXT = (
    "Bitcoin trades at $41,800 at 00:00 UTC on 8 December. The 27.3% weekly "
    "flush broke $45,000 support and set off a long-liquidation cascade, and "
    "with thin weekend liquidity and no bid stepping in below $43,000, forced "
    "selling drags price back toward the $41,034 low."
)


def main() -> None:
    for base in ("/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(ENTRY_TEXT)
            print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
