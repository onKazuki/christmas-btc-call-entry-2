#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — entry 2: the ETF outflow drain.

Writes a short, checkable BTC forecast for Christmas Day 2026 to
/output/entry.txt. Stdlib only, no network, deterministic.
"""

import os

ENTRY = (
    "Bitcoin's bounce is running on fumes, not flows. US spot ETFs shed $1.4B "
    "in December — $715.6M on 3 Dec alone, the biggest day since May — with "
    "BlackRock's IBIT down $1.1B, extending a 10-day outflow streak after a "
    "record $6.2B November. Dip traders, not institutions, bought the weekend "
    "crash to $40,953, the lowest since January 2024: BTC sits near "
    "$47,000 with thin holiday liquidity ahead and no fresh catalyst before "
    "Christmas. ETF redemptions are the marginal seller now, and each "
    "redemption forces selling into a thin book. Christmas Day call: $44,000, "
    "range $42,000–$46,000, 55% confidence. Wrong if ETF flows flip to three "
    "straight inflow days, or a dovish Fed surprise revives risk appetite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
