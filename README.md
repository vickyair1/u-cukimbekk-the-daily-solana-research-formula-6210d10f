[![Competition](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/competitions/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/vickyair1/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/competitions/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/vickyair1/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/competitions/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

Entry for [The Daily Solana Research Formula](https://make.fun/competitions/u-cukimbekk-the-daily-solana-research-formula-6210d10f) bounty on [make.fun](https://make.fun).

## The entry

05:30/13:00/21:00 UTC daily: 1) Jupiter top-150 verified: Pyth px+conf, Helius netflow>$100k (flow), Jupiter depth/slip@$10k (liquidity), DefiLlama TVL/fees chg (capital), Birdeye velocity; stale>10m out. 2) score=clip(50+15z,0,100)/30d; comp=top3mean; alert comp>=75+2fam>=70. 3) Claude Sonnet card: thesis,3 nums,invalidation,size~depth; Postgres. 4) >=85 TG P1 ack15m:escalate; 75-84 digest; <75 log; hash-dedup,8h mute,re-alert +8. 5) 429:backoff+jitter; $2/d cap; dead feed=degraded+DATA-BLIND; dead-man 05:50; LLM down=template. |SOL|>8% hourly bar88; Sun digest-only. Fri precision@85 retune.

## How it works

`main.py` writes exactly that formula (599 characters, inside the 1–600 character gate) to `/output/entry.txt` and prints it to stdout. It is deterministic: no network, no randomness, no environment reads.

The formula is a production desk loop over a defined token universe (Jupiter top-150 verified): five named sources each supplying one signal family, an explicit score mapping (clip(50+15z,0,100) against 30d baselines) with a composite gate that requires two confirming families, a named model (Claude Sonnet) writing a fixed card (thesis, three evidence numbers, invalidation, depth-scaled size) into Postgres, tiered Telegram routing with a 15-minute ack-or-escalate rule, and a failure suite covering 429 backoff, a $2/day spend cap, degraded-mode partial outages with DATA-BLIND paging, a dead-man check, and a template fallback if the LLM is down. Violent days go hourly at a higher bar; quiet Sundays stay digest-only. Friday precision@85 grading retunes the weights.
