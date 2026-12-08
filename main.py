"""The Daily Solana Research Formula - entry program.

Writes the champion workflow formula to /output/entry.txt (596 chars,
inside the 1-600 character gate) and prints it to stdout. Deterministic:
no network, no randomness, no environment reads.
"""

import os

ENTRY = (
    "06:00 UTC daily, recheck 14:00/22:00: 1) Pull Pyth SOL/USD+confidence "
    "(price), Helius $250k+ transfers (flow), Jupiter volume/depth "
    "(liquidity), DefiLlama TVL deltas (capital), LunarCrush velocity "
    "(attention); drop stale >15min. 2) Score families 0-100 vs 30d "
    "z-scores; need 2+ >70; one alone=noise. 3) LLM ranks "
    "survivors: 3-line evidence brief. 4) 85+ Telegram P1, 70-84 digest, "
    "<70 log; hash-dedup, 6h cooldown, re-alert on +10. 5) Fail loud: "
    "retry 3x backoff, dead feed=DATA-BLIND, dead-man 06:20, LLM only on "
    "70+. Quiet Sunday digest-only; |SOL| >8%/day hourly, bar 90. Friday "
    "grade, retune."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
