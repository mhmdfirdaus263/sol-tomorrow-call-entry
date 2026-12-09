#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes a single-sentence SOL/USD price call for tomorrow (Dec 10, 2026)
to /output/entry.txt.

Grounding (checked live at build time, 2026-12-09 ~17:41 UTC):
  - SOL/USD spot: $61.81 (CoinGecko simple price API).
  - Direction: down. SOL is deep in a year-end slide, and December is
    tax-loss harvesting season: holders sitting on 2026 losses sell
    before year-end, and thin holiday liquidity amplifies every sale.
    A break of the $60 round number forces leveraged perp longs to
    cover, accelerating the move. Target $59.40 is ~4% below spot.
    One sentence, one level, one catalyst: tax-loss selling.
"""

import os

CALL = (
    "SOL closes Dec 10 at $59.40 as year-end tax-loss sellers dump into "
    "thin holiday liquidity, forcing leveraged longs to cover below $60."
)


def main() -> None:
    assert 1 <= len(CALL) <= 160, f"call is {len(CALL)} chars, must be 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()
