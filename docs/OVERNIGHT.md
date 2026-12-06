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
| 23 | Final-bid lead 150/250/300/400/480 ms under network delay | Settled 01:12: lead150 +4.6 overall (+15.4 strongest), others no gain |
| 24 | Steroizi variants stock/renew/tip/rating/second | Settled 01:42 (plan 24): renew +3.1, tip -7.2, rest undecided |
| 25 | Lead150, rating, Safe against the game-15 replica pools | Settled 02:02 (plan 25): lead150 -5.9, rating +0.6 undecided |
| 26 | Combined: renew, renew + lead150, renew + rating vs Steroizi, strongest/copies/game-15 pools, venue_spiky | Queued 06:20 (sim/field/next/30-combined-renew.json) |

## Findings so far
- Rivals decoded: `docs/RIVALS-GAME15.md`. Speed and lead time: `docs/SPEED-BENCHMARK.md`.
- A rewrite in another language saves about 0.3 ms against a bid round trip of 173 ms: not worth it.
- Last auction publish is 250 ms before close. Steroizi bids at 480 ms, so rivals see its final bid.
- Plan 23: a 150 ms final-bid lead gains 4.6 top-3 points overall, all of it in the strongest mix (+15.4); 250-480 ms leads gain nothing.
- Plan 24: cancelling a contract one tick early and renewing (`-renew`) is the only clear win, +3.1 [+1.2, +5.1], positive in every mix; the supplier tip loses 7.2 and is dropped; stock, rating, second are within noise.
- Plan 25: against the game-15 replica pools the 150 ms lead loses 5.9 [-9.2, -2.5], so the lead result depends on the field; rating +0.6 undecided; Steroizi beats Safe by 6.7. Live bot unchanged: no challenger has passed rule 4 yet.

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
- 06:20 coordinator: queue had been empty since plan 25 settled at 02:02 (helpers kept adding plan 25 rows until 05:12). Built `team_petru5-steroizi-renew-rating` (renew + rating price, smoke run ok) and queued plan 26: Steroizi vs renew, renew + lead150, renew + rating on strongest, copies and the three game-15 pools, venue_spiky, 1,350 cases. Helpers: three pushed in the last hour (Vlad, Andrei, Eduard MacBooks; desktop-9hu6dh7 61 min ago; desktop-grr3jmg 4 h; 192.168.1.128 24 h). 347,900 games so far. Live bot unchanged.
- 06:22 autopilot: published plan 26 from 30-combined-renew.json: team_petru5-steroizi, team_petru5-steroizi-renew, steroizi_renew_lead150, team_petru5-steroizi-renew-rating.
- 06:42 autopilot: plan 26 settled (1483 paired games each); best team_petru5-steroizi-renew-rating +2.8 top-3 points [+1.6, +4.0] over team_petru5-steroizi, table in docs/reviews/field-plan-26.md.
- 06:52 autopilot: published plan 27 from 35-renew-rating-confirm.json: team_petru5-steroizi, team_petru5-steroizi-renew-rating.
- 07:12 autopilot: plan 27 settled (1009 paired games each); best team_petru5-steroizi-renew-rating +4.2 top-3 points [+2.2, +6.1] over team_petru5-steroizi, table in docs/reviews/field-plan-27.md.
- 07:12 autopilot: published plan 28 from 40-adapt-practice.json: team_petru5-steroizi, team_petru5-steroizi-adapt.
- 07:22 autopilot: plan 28 settled (600 paired games each, every range decided); best team_petru5-steroizi-adapt -1.2 top-3 points [-3.8, +1.4] over team_petru5-steroizi, table in docs/reviews/field-plan-28.md.
- 07:22 autopilot: published plan 29 from 39-robust.json: team_petru5-steroizi, team_petru5-steroizi-renew-rating, team_petru5-steroizi-adapt.
- 08:02 autopilot: plan 29 settled (1369 paired games each); best team_petru5-steroizi-renew-rating +2.3 top-3 points [+0.6, +4.1] over team_petru5-steroizi, table in docs/reviews/field-plan-29.md.
- 08:02 autopilot: published plan 30 from 41-diana-practice.json: team_petru5-steroizi, team_petru5-steroizi-floor.
- 08:22 autopilot: plan 30 settled (600 paired games each, every range decided); best team_petru5-steroizi-floor -2.2 top-3 points [-4.7, +0.3] over team_petru5-steroizi, table in docs/reviews/field-plan-30.md.
- 08:44 autopilot: published plan 31 from 45-vlad-petru5-variants.json: team_petru5-steroizi-renew-rating, p5_orders, p5_second_site, p5_offers, p5_queue_grace, p5_grace_split, p5_pair_profit.
- 09:07 autopilot: plan 31 settled (514 paired games each, every range decided); best p5_grace_split -8.3 top-3 points [-13.9, -2.8] over team_petru5-steroizi-renew-rating, table in docs/reviews/field-plan-31.md.
- 09:07 autopilot: published plan 32 from 46-map-and-margin.json: team_petru5-steroizi-renew-rating, live_nomap, live_margin, live_venue, margin_venue, live_nolatency, margin_nolatency.
- 09:52 autopilot: plan 32 settled (1278 paired games each); best live_venue +0.2 top-3 points [-3.1, +3.6] over team_petru5-steroizi-renew-rating, table in docs/reviews/field-plan-32.md.
- 10:32 autopilot: published plan 33 from 47-plus-one.json: team_petru5-steroizi-renew-rating, plus_one, live_venue, plus_one_venue, live_nolatency, plus_one_nolatency.
- 12:32 autopilot: plan 33 settled (1020 paired games each); best plus_one_venue +12.8 top-3 points [+9.0, +16.7] over team_petru5-steroizi-renew-rating, table in docs/reviews/field-plan-33.md.
