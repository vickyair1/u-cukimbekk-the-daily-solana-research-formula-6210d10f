"""The Daily Solana Research Formula - push entry program.

Solana research formula: a three-times-daily (05:30/13:00/21:00 UTC)
workflow that screens Jupiter's top-150 verified tokens with Pyth price
confidence, Helius netflow, Jupiter depth/slippage at $10k, DefiLlama
TVL/fees change, and Birdeye velocity; scores them on a 30-day clipped
z-score composite; renders a Claude Sonnet research card; and routes
alerts by composite tier with explicit fallbacks for rate limits, dead
feeds, and LLM outages.

Output gate: the formula text must fit the 1-600 character window. This
program writes the champion workflow formula to /output/entry.txt (599
chars, inside the gate) and prints it to stdout. Deterministic: no
network, no randomness, no environment reads, so the output bytes are
stable across runs.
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


OUTPUT_PATH = "/output/entry.txt"
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 600


def main():
    assert MIN_ENTRY_CHARS <= len(ENTRY) <= MAX_ENTRY_CHARS, (
        f"entry length {len(ENTRY)} outside "
        f"{MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} gate"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
