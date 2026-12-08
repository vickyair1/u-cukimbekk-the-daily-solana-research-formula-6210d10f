"""The Daily Solana Research Formula - push-0100 entry program.

Revision note (parent, 01:00 run): docstring clarified to name the two
halves of the formula - the risk-gated screen (step 1) and the
paper-gated retune rule (step 5) - entry text and output unchanged.

Solana research formula: a three-times-daily (05:30/13:00/21:00 UTC)
workflow that screens Jupiter's top-150 tokens with a liquidity floor,
Pyth price confidence, Helius daily netflow, Jupiter slippage at $10k,
DefiLlama TVL/fees 24h change, and Birdeye velocity, rejecting stale,
mint-live, or concentrated tokens; scores signal families on a 30-day
median/MAD z-score clipped to 0-100 and requires the composite to hold
for two consecutive runs; renders a Claude Sonnet research card from
database numbers into Postgres; routes alerts by composite tier with an
invalidation exit alert; and only promotes retuned weights to live after
a 7-day paper-trading walk-forward test beats the incumbent precision.

Output gate: the formula text must fit the 1-600 character window. This
program writes the champion workflow formula to /output/entry.txt (599
chars, inside the gate) and prints it to stdout. Deterministic: no
network, no randomness, no environment reads, so the output bytes are
stable across runs.
"""

import os

ENTRY = (
    "05:30/13/21Z:1)Jup top150 liq>50k:Pyth px conf<.5%,"
    "Helius netflow>100k/d,Jup slip@10k<1%,DefiLlama TVL/fees24h,"
    "Birdeye velocity;stale>10m|mint-live|top10>35% out."
    "2)fam=clip(50+15z,0,100)z30d med/MAD;comp=top3mean;"
    "alert>=75+2fam>=70+persist2."
    "3)Claude Sonnet card(DBnums):thesis,3nums,inval,size<=2%depth;Postgres."
    "4)85+ TG P1+card ack15m:escalate;75-84 digest;<75 log;"
    "dedup tok+sig 8h,re-alert+8;inval=P1exit."
    "5)429:backoff+jitx3;$2/d cap|LLMdown=>template;"
    "<3fam:noalert+DATA-BLIND;dead-man05:50."
    "|SOL|>8% hourly bar88>Sun digest."
    "Fri:+6%/72h bef-4% prec@85;new wts paper7d,live iff walk-fwd prec@85 wins"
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
