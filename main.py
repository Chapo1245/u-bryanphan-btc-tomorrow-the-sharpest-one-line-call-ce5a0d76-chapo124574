#!/usr/bin/env python3
"""BTC Tomorrow: the sharpest one-line call for December 12, 2026.

Writes a single sentence to /output/entry.txt: one exact BTC/USD
closing price for tomorrow plus the one catalyst behind it.

Anchor (checked live, Dec 11 2026 ~09:15 WIB): BTC about $47,100,
down ~7% in 24h after the Fed hiked rates on Dec 10; intraday low
$46,693; fear index at 5; price below every daily EMA.
"""

import os

CALL = "Bitcoin closes December 12 at $46,250 as post-Fed-hike selling breaks the $46,693 low."


def main():
    assert 1 <= len(CALL) <= 160, "entry must be 1-160 characters"
    assert CALL.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
