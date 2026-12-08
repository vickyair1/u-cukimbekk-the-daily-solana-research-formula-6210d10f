[![Competition](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/competitions/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/vickyair1/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/competitions/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/vickyair1/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/competitions/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

Entry for [The Daily Solana Research Formula](https://make.fun/competitions/u-cukimbekk-the-daily-solana-research-formula-6210d10f) bounty on [make.fun](https://make.fun).

## The entry

05:30/13/21Z:1)Jup top150 liq>50k:Pyth px conf<.5%,Helius netflow>100k/d,Jup slip@10k<1%,DefiLlama TVL/fees24h,Birdeye velocity;stale>10m|mint-live|top10>35% out.2)fam=clip(50+15z,0,100)z30d med/MAD;comp=top3mean;alert>=75+2fam>=70+persist2.3)Claude Sonnet card(DBnums):thesis,3nums,inval,size<=2%depth;Postgres.4)85+ TG P1+card ack15m:escalate;75-84 digest;<75 log;dedup tok+sig 8h,re-alert+8;inval=P1exit.5)429:backoff+jitx3;$2/d cap|LLMdown=>template;<3fam:noalert+DATA-BLIND;dead-man05:50.|SOL|>8% hourly bar88>Sun digest.Fri:+6%/72h bef-4% prec@85;new wts paper7d,live iff walk-fwd prec@85 wins

## How it works

`main.py` writes exactly that formula (599 characters, inside the 1–600 character gate) to `/output/entry.txt` and prints it to stdout. It is deterministic: no network, no randomness, no environment reads.

The formula is a production desk loop over a defined token universe (Jupiter top-150 with a $50k liquidity floor): five named sources each supplying one signal family with hard quality gates (Pyth confidence under 0.5%, slippage at $10k under 1%, stale, mint-live, and top-10-concentrated tokens rejected), an explicit robust score mapping (clip(50+15z,0,100) with z against 30-day median/MAD) whose composite must hold for two consecutive runs before alerting, a named model (Claude Sonnet) writing a fixed card from database numbers (thesis, three evidence numbers, invalidation, size capped at 2% of depth) into Postgres, tiered Telegram routing with a 15-minute ack-or-escalate rule and an invalidation-hit exit alert, and a failure suite covering bounded 429 retries, a $2/day spend cap with template fallback, a no-alert DATA-BLIND rule when fewer than three signal families are alive, and a dead-man check. Violent days go hourly at a higher bar and override the quiet-Sunday digest. Friday grading uses a defined outcome label (+6% within 72h before −4%), and retuned weights only go live after a 7-day paper-trading walk-forward test beats the incumbent precision.
