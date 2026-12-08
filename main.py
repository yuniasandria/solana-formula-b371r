import os

FORMULA = (
    "06:00 UTC cron: 1) Ingest Pyth SOL/USD, Birdeye 24h volume, "
    "Helius whale transfers >$500k, Dune active addresses, LunarCrush "
    "sentiment; retry 3x/60s per feed, skip and flag any still down. "
    "2) GPT-4o-mini scores 0-10: 24h move >1.5x 7d ATR, whale net flow "
    ">$1M/24h, sentiment z>2. 3) Alert only if score>=7 AND 2 of 3 "
    "signals agree; else log and stay silent. 4) Telegram #sol-alerts; "
    "score>=9 or whale>$2M pages PagerDuty; dedup key signal+asset, 6h "
    "cooldown. 5) Quiet day: 18:00 UTC heartbeat 'no signal'. 429 "
    "backoff, $5/day cost cap; any failure pages on-call."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
