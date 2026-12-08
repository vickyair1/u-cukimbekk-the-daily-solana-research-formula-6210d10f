[![Competition](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/competitions/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/vickyair1/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/competitions/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/vickyair1/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/competitions/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

Entry for [The Daily Solana Research Formula](https://make.fun/competitions/u-cukimbekk-the-daily-solana-research-formula-6210d10f) bounty on [make.fun](https://make.fun).

## The entry

06:00 UTC daily, recheck 14:00/22:00: 1) Pull Pyth SOL/USD+confidence (price), Helius $250k+ transfers (flow), Jupiter volume/depth (liquidity), DefiLlama TVL deltas (capital), LunarCrush velocity (attention); drop stale >15min. 2) Score families 0-100 vs 30d z-scores; need 2+ >70; one alone=noise. 3) LLM ranks survivors: 3-line evidence brief. 4) 85+ Telegram P1, 70-84 digest, <70 log; hash-dedup, 6h cooldown, re-alert on +10. 5) Fail loud: retry 3x backoff, dead feed=DATA-BLIND, dead-man 06:20, LLM only on 70+. Quiet Sunday digest-only; |SOL| >8%/day hourly, bar 90. Friday grade, retune.

## How it works

`main.py` writes exactly that formula (596 characters, inside the 1–600 character gate) to `/output/entry.txt` and prints it to stdout. It is deterministic: no network, no randomness, no environment reads.

The formula is built for a quantitative research desk: five named sources each tagged with the signal family it supplies, a two-family confirmation gate that treats single-source spikes as noise, tiered alert routing with hash dedup and escalation-only re-alerts, and a fail-loud layer (stale-drop, backoff retries, DATA-BLIND paging, a 06:20 dead-man check, LLM spend capped to 70+ survivors). Quiet Sundays stay digest-only; violent days switch to hourly rechecks at a higher bar. Friday grading closes the loop.
