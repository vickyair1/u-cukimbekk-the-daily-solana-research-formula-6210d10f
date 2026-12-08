"""The Daily Solana Research Formula - push entry program.

Writes the champion workflow formula to /output/entry.txt (599 chars,
inside the 1-600 character gate) and prints it to stdout. Deterministic:
no network, no randomness, no environment reads.
"""

import os

ENTRY = (
    "05:30/13:00/21:00 UTC daily: 1) Jupiter top-150 verified: Pyth px+conf, "
    "Helius netflow>$100k (flow), Jupiter depth/slip@$10k (liquidity), "
    "DefiLlama TVL/fees chg (capital), Birdeye velocity; stale>10m out. "
    "2) score=clip(50+15z,0,100)/30d; comp=top3mean; alert comp>=75+2fam>=70. "
    "3) Claude Sonnet card: thesis,3 nums,invalidation,size~depth; Postgres. "
    "4) >=85 TG P1 ack15m:escalate; 75-84 digest; <75 log; hash-dedup,8h mute,re-alert +8. "
    "5) 429:backoff+jitter; $2/d cap; dead feed=degraded+DATA-BLIND; dead-man 05:50; LLM down=template. "
    "|SOL|>8% hourly bar88; Sun digest-only. Fri precision@85 retune."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
