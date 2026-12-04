# Spice Rush lab notebook

## Current train scoreboard · v0 baseline

| Slice | Matches | DNQ | Mean / best | P10 / best | Relative worth | Wins |
|---|---:|---:|---:|---:|---:|---:|
| All | 1440 | 2 | 1.0759 | 0.3379 | 4.2471 | 40.6% |
| field blind | 288 | 0 | 1.1217 | 0.3710 | 4.0232 | 41.7% |
| field hostile | 288 | 0 | 1.1917 | 0.3608 | 5.6054 | 49.0% |
| field mirror | 288 | 2 | 0.6788 | 0.2541 | 1.8569 | 13.9% |
| field mixed | 288 | 0 | 1.1707 | 0.3767 | 4.4976 | 46.5% |
| field weak | 288 | 0 | 1.2166 | 0.3464 | 5.2523 | 51.7% |
| ticks 50 | 480 | 0 | 0.6428 | 0.3055 | 1.1419 | 8.1% |
| ticks 300 | 480 | 1 | 1.2672 | 0.3772 | 4.2001 | 55.8% |
| ticks 1800 | 480 | 1 | 1.3177 | 0.3466 | 7.3992 | 57.7% |
| teams 8 | 192 | 1 | 1.0003 | 0.1988 | 2.3084 | 38.5% |
| teams 12 | 192 | 1 | 1.0341 | 0.2991 | 3.2288 | 39.1% |
| teams 20 | 1056 | 0 | 1.0973 | 0.3854 | 4.7847 | 41.2% |
| mode SEQUENTIAL | 720 | 0 | 1.0548 | 0.3250 | 4.1133 | 38.9% |
| mode ZONE_PARALLEL | 720 | 2 | 1.0971 | 0.3494 | 4.3809 | 42.2% |
| family abundant_supply | 60 | 0 | 0.9109 | 0.2501 | 3.4902 | 35.0% |
| family cheap_vs_expensive_suppliers | 60 | 0 | 1.0407 | 0.3463 | 2.9275 | 45.0% |
| family default_like | 60 | 0 | 1.0406 | 0.2112 | 3.6266 | 41.7% |
| family few_big_zones | 60 | 0 | 1.1212 | 0.3195 | 4.5112 | 46.7% |
| family few_outposts | 60 | 2 | 0.9747 | 0.0246 | 4.0939 | 41.7% |
| family high_overlap | 60 | 0 | 1.1804 | 0.5016 | 4.0947 | 43.3% |
| family huge_shelves | 60 | 0 | 1.1200 | 0.3018 | 3.4577 | 46.7% |
| family many_small_zones | 60 | 0 | 1.1025 | 0.4020 | 3.5657 | 45.0% |
| family no_overlap | 60 | 0 | 1.0592 | 0.3377 | 3.5007 | 38.3% |
| family one_supplier | 60 | 0 | 1.0089 | 0.2926 | 3.6979 | 35.0% |
| family scarce_supply | 60 | 0 | 1.0317 | 0.1224 | 3.6842 | 40.0% |
| family sunday | 720 | 0 | 1.1192 | 0.4336 | 4.9518 | 41.1% |
| family tiny_shelves | 60 | 0 | 0.8007 | 0.0077 | 1.8579 | 21.7% |
| announced False | 720 | 1 | 1.3112 | 0.3773 | 6.0899 | 55.4% |
| announced True | 720 | 1 | 0.8406 | 0.3084 | 2.4043 | 25.7% |

| Worst cell | Field | Map (seed) | Teams | Ticks | Mode | Fraction | Announced | Settings | Game seed | Rival | Ratio |
|---:|---|---|---:|---:|---|---:|---|---|---:|---|---:|
| 578 | mirror | few_outposts  (1) | 8 | 300 | SEQUENTIAL | 0.1 | True | {} | 127710578 | ours_v0 | 0.0000 |
| 947 | mirror | few_outposts  (1) | 8 | 50 | ZONE_PARALLEL | 0.5 | False | {} | 127710947 | blind_sol | 0.0000 |
| 841 | mirror | few_outposts  (1) | 8 | 50 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":3} | 127710841 | ours_v0 | 0.0000 |
| 1111 | mixed | few_outposts  (2) | 20 | 50 | ZONE_PARALLEL | 0.1 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127711111 | blind_opus | 0.0000 |
| 968 | hostile | tiny_shelves  (3) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127710968 | blind_opus | 0.0016 |
| 303 | mixed | tiny_shelves  (3) | 20 | 300 | ZONE_PARALLEL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710303 | monopoly_fixed | 0.0027 |
| 519 | mirror | default_like  (3) | 20 | 1800 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127710519 | ours_v0 | 0.0029 |
| 1366 | blind | sunday tiny_shelves (2) | 20 | 1800 | SEQUENTIAL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000} | 127711366 | blind_opus | 0.0032 |
| 503 | weak | tiny_shelves  (3) | 12 | 300 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710503 | reference | 0.0041 |
| 896 | mixed | tiny_shelves  (2) | 12 | 300 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710896 | reference | 0.0045 |
| 109 | mixed | tiny_shelves  (3) | 20 | 1800 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710109 | reference | 0.0058 |
| 1124 | mirror | scarce_supply  (2) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127711124 | blind_opus | 0.0060 |
| 894 | mirror | few_outposts  (2) | 12 | 1800 | ZONE_PARALLEL | 0.5 | False | {"demandPerCustomer":1,"demandElasticityK":4,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":3} | 127710894 | ours_v0 | 0.0068 |
| 1245 | mirror | few_outposts  (1) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 127711245 | ours_v0 | 0.0071 |
| 1380 | weak | tiny_shelves  (1) | 20 | 300 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 127711380 | monopoly_fixed | 0.0073 |

## Defender, cycle 1

### Gauntlet and baseline

The fixed train and holdout schedules each contain 1,440 matches. Each of the 30 field × horizon × auction-mode combinations contains 24 Sunday games and 24 other games. Sunday always has 38 outposts, 20 teams and two slots per team. The map maker applies each of its 12 profiles twice per combination, overriding only the outpost count. Non-Sunday profiles retain their original sizes. Train uses map seeds 1–3, holdout 4–5, and the game seed ranges are disjoint. Both specs take a fixed-seed stratified sample of settings, team counts and map seeds. Each split has 720 horizon announcements. Each field has one challenger. Mixed replaces one rotating pool seat and scales the baseline composition at smaller sizes. Hostile uses 20 seats to fit all 12 hostile policies together with blind rivals. Mirror keeps four frozen v0 seats throughout this cycle.

Only announced horizons reach the players. Models with a length prior retain that prior in hidden-length games. Some older rivals stop ordering after their 50-tick prior expires. The announced and hidden rows measure substantially different competition. Public starting cash and store caps are available to everyone. Demand, elasticity, cancellation penalty and duration fraction stay hidden. The adapter forwards the actual private response to the oversized contract request. The runner now checks the callback's tick-zero opt-in. The v0 mirror file is an exact copy of the starting policy. No server was started. Simulated actions use the game's 2-second ticks, 10-second lots, polling and cooldown. Internet transit time is unmeasured.

Mean and P10 are calculated from each match's challenger worth divided by the highest other team's worth, capped at 2. P10 linearly interpolates between adjacent order statistics. Relative worth uses the mean worth of all teams, including DNQs. A qualified challenger tied for best worth receives a win. DNQs are counted separately for the hard acceptance gate. Earlier tournament numbers used other maps, opponents and metrics and cannot be compared to this baseline. Train took 576.9 seconds on eight workers.

### Baseline trace accounting

Replayed the eight lowest ratios, the six largest absolute deficits, both DNQs and every 60th row of the fixed shuffled schedule (24 matches). Replays used the tournament auction, identical seats and actions, with `trace=True`; final worth matched the saved challenger and best rival. The table gives **our advantage in credits per match** for each source. A negative entry is a deficit. The systematic sample estimates gauntlet-wide effects. The tail columns are deliberately selected losses.

| Source | Systematic 24 | Lowest 8 ratios | Largest 6 deficits |
|---|---:|---:|---:|
| Auction cash | −16,943 | −40,560 | +13,679 |
| Purchased sites at equal rating | −2,935,321 | +299,138 | −13,842,300 |
| Change in traffic from realized ratings | +1,208,715 | −18,708 | −7,464,234 |
| Empty shelf | +650,973 | −484,347 | +2,818 |
| Partial shelf | +1,136,079 | +233,659 | +277,753 |
| Executed retail price | +367,293 | −775,885 | +647,387 |
| Queued cancellation penalties | −165,353 | 0 | −20,338 |
| Queued expiry | 0 | 0 | 0 |
| Overflow at cheapest list | −10,410 | −23,073 | −40,715 |
| Remaining procurement and terminal effects | +31,181 | +43,512 | +2,416,296 |

The attribution starts from the best integer-price margin at the cheapest list cost with each owned shelf full and equal ratings among the actual owners. At each tick it substitutes actual ratings, available stock, then the executed price. Queued penalties, expired prepayments and discarded goods are debited separately. The residual reconciles the final score, including procurement premiums, activation gaps, terminal inventory and live refunds. These are accounting comparisons with the realized best rival. They do not predict how rivals would react to a different acquisition. The policy never receives this trace.

Two parallel mirror DNQs cost 1,217,798 and 29,406,758 credits against the best rival. In cell 683 our only bid on the opening batch was 1 on a lot that cleared at 197,000. A substitute cleared at 7. In cell 894 we pursued a 197,000 first-batch lot while two others cleared below 30,000. Four further matches ended with a qualifying store and just one credit of net worth after the last-chance bid consumed the working capital.


### Note from the strategist, 13:15

The first cycle-1 run was stopped after the baseline, because the organisers answered: about 500 ticks, sequential auction with lots of a few seconds, three independent rounds on different maps (see the brief). `sim/policies/ours.py` was put back to exactly v0. An unfinished, unmeasured edit from that run (qualification insurance in the auction: outside value of a slot, fallback bids when qualification is at risk) is kept as `logs/wip-cycle1-insurance.patch` for whoever wants to test it. The scoreboard above is for the old gauntlet shape and is not comparable with the rebuilt one.
