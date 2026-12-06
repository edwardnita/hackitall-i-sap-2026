# Overnight run, 6 Dec 2026

The coordinator's working state for the night before the contest. Read this first to pick the work up.

## Goal
Finish in the top 3. Live bot at the start of the night: Steroizi (`config/bot.toml`).

## How a question is settled
- One question per field plan, each change as its own variant so the gain can be attributed.
- Stop at about 1,000 paired games, or as soon as the 95% range of the top-3 difference excludes zero or is tighter than ±3 points. The two fast MacBooks need 20 to 30 minutes for that.
- A variant replaces the live bot only by rule 4: top-3 range above zero on the strongest and copies mixes, top-2 rate not lower, no more empty rounds, and `bot.test_live` passes. Revert is one line in `config/bot.toml`.
- If helpers stop sending rows within 20 minutes of a push to main, suspect that push first and revert it.

## Queue
| # | Question | State |
|---|---|---|
| 22 | Steroizi vs Safe, Petru5 stock variants | Settled 00:25: Steroizi +20.7 over Safe (1,024 pairs); stock rule +4.3 over plain Petru5 |
| 23 | Final-bid lead 150/250/300/400/480 ms under network delay | Running on the helpers since 00:35 (plan 23, delay model on) |
| 24 | Steroizi against the tuned game-15 rival replicas, Sunday format | Replicas being tuned |
| 25 | Steroizi + stock reserve, + cancel-and-replace, + supplier tip | To build |
| 26 | Second-outpost bid from rivals' free slots and cash; rating value at hubs | To build if time allows |

## Findings so far
- Rivals decoded: `docs/RIVALS-GAME15.md`. Speed and lead time: `docs/SPEED-BENCHMARK.md`.
- A rewrite in another language saves about 0.3 ms against a bid round trip of 173 ms: not worth it.
- Last auction publish is 250 ms before close. Steroizi bids at 480 ms, so rivals see its final bid.

## Log
- 00:25 Plan 22 settled. Lead-time and replica work started.
- 00:35 plan 23 published: Steroizi with its own timing against fixed final-bid leads 480/400/300/250/150 ms, bid-spike delay model. Replicas tuned (10 of 12 seats within 15%); Steroizi variants stock/renew/tip built (599d6cf), waiting for plan 25.
- 00:40 demand check (docs/DEMAND-FIDELITY.md): the simulator's demand rule matches the recorded server game (97.2% of 16,395 sales exact). The price column in `stores_by_tick.csv` is read after shopping, so fit rivals from revenue / units in `db/sales.csv`. No simulator change.
- 00:45 Steroizi variants `-rating` (lower price while rating climbs) and `-second` (second-outpost bid from rivals' free slots and cash) built. Four seeds on the 40-outpost map: rating +61k mean, second no effect. Next plan 25 pairs all five variants (stock, renew, tip, rating, second) against Steroizi: /tmp/plan25-combined.json, publish when plan 23 is settled.
- 01:00 Claude limit near: rotation set up. Autopilot (no AI) publishes queued plans from sim/field/next/ every 10 min. Codex builds until 02:50; from 02:55 a scheduled Opus coordinator runs every hour (brief: docs/briefs/overnight-coordinator.md). Plan 23 at 700 pairs: lead150 +7.4 ±4.6, net +174k; others within ±4.
- 01:12 autopilot: plan 23 settled (1522 paired games each); best steroizi_lead150 +4.6 top-3 points [+1.5, +7.7] over team_petru5-steroizi, table in docs/reviews/field-plan-23.md.
- 01:12 autopilot: published plan 24 from 10-steroizi-variants.json: team_petru5-steroizi, team_petru5-steroizi-stock, team_petru5-steroizi-renew, team_petru5-steroizi-tip, team_petru5-steroizi-rating, team_petru5-steroizi-second.
- 01:42 autopilot: plan 24 settled (825 paired games each, every range decided); best team_petru5-steroizi-renew +3.1 top-3 points [+1.2, +5.1] over team_petru5-steroizi, table in docs/reviews/field-plan-24.md.
- 01:42 autopilot: published plan 25 from 20-replica-pool.json: team_petru5-steroizi, steroizi_lead150, team_petru5-steroizi-rating, petru5_safe.
- 02:02 autopilot: plan 25 settled (526 paired games each, every range decided); best team_petru5-steroizi-rating +0.6 top-3 points [-0.9, +2.0] over team_petru5-steroizi, table in docs/reviews/field-plan-25.md.
