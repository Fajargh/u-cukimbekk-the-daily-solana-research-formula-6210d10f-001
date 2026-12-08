#!/usr/bin/env python3
"""Daily Solana Research Formula — make.fun entry.

Writes the formula to /output/entry.txt (1-600 chars, UTF-8).
"""

import os

FORMULA = (
    "DAILY SOL RESEARCH LOOP \u2014 06:00 UTC cron. "
    "1) PULL: Birdeye price+volume, Jupiter quotes, Helius RPC "
    "(tx count, new mints), LunarCrush X sentiment, DefiLlama TVL. "
    "2) SCORE: 24h change, vol >2x 30d median, whale tx >$100k, "
    "sentiment z>2. "
    "3) FILTER: alert only if >=2 signals agree AND SOL |d|>3% "
    "or token vol >3x; ignore single-source moves. "
    "4) ROUTE: Telegram urgent, Discord digest 18:00 UTC; "
    "dedup (token,signal) 6h, cap 5/day. "
    "5) SAFE: cache last good snapshot, retry 3x/60s backoff, "
    "Birdeye 100 req/min, missing data -> STALE warning not silence; "
    "log to SQLite. Re-run hourly on violent days."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"Wrote /output/entry.txt ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
