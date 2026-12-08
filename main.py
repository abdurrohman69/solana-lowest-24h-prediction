"""One-line call: Solana's lowest price in the next 24 hours.

Basis (Binance SOLUSDT, 2026-12-08 ~14:20Z): SOL bounced from the Dec 4
crash low of $52.00 and was rejected at $62.97 (Dec 7) and $62.23, with
lower highs since. ATR14 is $5.03 (8.4% of the $59.79 spot), and the
rolling-24h low over ~41 days of hourly windows has a median dip of
-2.8% and a 25th-percentile dip of -5.3%. A fading bounce in this
volatility regime sweeps the Dec 6 swing low at $56.49, where stops
cluster, before any reclaim of $63.
Scenarios: base 45% fade sweeps $56.49 (low ~$56.4); bull 35% holds
$58.68; bear 20% breakdown toward $53.02. Invalidation: hourly close
above $62.97.
"""

import os

ENTRY = (
    "$56.42 \u2014 SOL's bounce from $52.00 was rejected at $62.97 and "
    "$62.23; with a $5.03 ATR, the fade sweeps the $56.49 low first."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
