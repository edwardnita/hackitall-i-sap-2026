# Spice Rush lab notebook

## Current train scoreboard · Sunday-format v0 baseline

| Slice | Matches | DNQ | Mean / best | P10 / best | Relative worth | Wins |
|---|---:|---:|---:|---:|---:|---:|
| All | 1800 | 2 | 1.2355 | 0.4775 | 5.0259 | 50.6% |
| sunday | 1260 | 0 | 1.3198 | 0.5775 | 5.6443 | 55.4% |
| sunday blind | 252 | 0 | 1.4001 | 0.5903 | 5.0385 | 58.7% |
| sunday hostile | 252 | 0 | 1.4985 | 0.6791 | 7.1822 | 72.2% |
| sunday mirror | 252 | 0 | 0.7805 | 0.4955 | 2.3940 | 16.7% |
| sunday mixed | 252 | 0 | 1.4332 | 0.6006 | 6.4064 | 63.1% |
| sunday weak | 252 | 0 | 1.4866 | 0.7414 | 7.2003 | 66.3% |
| robustness | 540 | 2 | 1.0390 | 0.2942 | 3.5831 | 39.4% |
| robustness blind | 108 | 0 | 1.1134 | 0.3017 | 3.4344 | 40.7% |
| robustness hostile | 108 | 0 | 1.1673 | 0.3306 | 5.4227 | 50.9% |
| robustness mirror | 108 | 2 | 0.6158 | 0.1403 | 1.4964 | 12.0% |
| robustness mixed | 108 | 0 | 1.1476 | 0.3305 | 3.5365 | 46.3% |
| robustness weak | 108 | 0 | 1.1507 | 0.2465 | 4.0256 | 47.2% |
| field blind | 360 | 0 | 1.3141 | 0.4910 | 4.5573 | 53.3% |
| field hostile | 360 | 0 | 1.3992 | 0.5590 | 6.6544 | 65.8% |
| field mirror | 360 | 2 | 0.7311 | 0.4113 | 2.1247 | 15.3% |
| field mixed | 360 | 0 | 1.3475 | 0.4812 | 5.5455 | 58.1% |
| field weak | 360 | 0 | 1.3858 | 0.5245 | 6.2479 | 60.6% |
| ticks 50 | 180 | 0 | 0.6377 | 0.3031 | 1.0954 | 8.3% |
| ticks 300 | 180 | 1 | 1.1986 | 0.3195 | 3.3397 | 51.7% |
| ticks 400 | 300 | 0 | 1.2972 | 0.5936 | 4.9346 | 53.0% |
| ticks 500 | 660 | 0 | 1.3323 | 0.5853 | 5.7789 | 55.9% |
| ticks 600 | 300 | 0 | 1.3148 | 0.5517 | 6.0579 | 56.7% |
| ticks 1800 | 180 | 1 | 1.2806 | 0.2318 | 6.3143 | 58.3% |
| teams 8 | 141 | 1 | 1.0047 | 0.1996 | 2.3146 | 36.9% |
| teams 12 | 141 | 1 | 1.0611 | 0.3129 | 3.2198 | 39.0% |
| teams 20 | 1518 | 0 | 1.2732 | 0.5201 | 5.4456 | 53.0% |
| mode SEQUENTIAL | 1530 | 0 | 1.2681 | 0.5096 | 5.2848 | 52.4% |
| mode ZONE_PARALLEL | 270 | 2 | 1.0512 | 0.2877 | 3.5591 | 40.7% |
| family abundant_supply | 147 | 0 | 1.1358 | 0.3970 | 4.7064 | 43.5% |
| family cheap_vs_expensive_suppliers | 149 | 0 | 1.2610 | 0.4764 | 5.2919 | 55.0% |
| family default_like | 151 | 0 | 1.2336 | 0.4718 | 4.8855 | 49.0% |
| family few_big_zones | 148 | 0 | 1.2972 | 0.5355 | 5.5933 | 56.8% |
| family few_outposts | 149 | 2 | 1.2275 | 0.4252 | 5.2485 | 55.0% |
| family high_overlap | 155 | 0 | 1.3479 | 0.5856 | 5.7639 | 56.8% |
| family huge_shelves | 151 | 0 | 1.2859 | 0.5260 | 5.1035 | 53.0% |
| family many_small_zones | 153 | 0 | 1.1431 | 0.4266 | 4.0868 | 45.8% |
| family no_overlap | 150 | 0 | 1.2531 | 0.5197 | 5.1373 | 50.7% |
| family one_supplier | 149 | 0 | 1.2465 | 0.4390 | 5.1868 | 49.7% |
| family scarce_supply | 146 | 0 | 1.2426 | 0.5450 | 5.5823 | 52.7% |
| family tiny_shelves | 152 | 0 | 1.1504 | 0.5836 | 3.7570 | 39.5% |
| announced False | 900 | 1 | 1.6197 | 0.5797 | 8.0671 | 75.4% |
| announced True | 900 | 1 | 0.8513 | 0.4236 | 1.9848 | 25.8% |

| Worst cell | Field | Map (seed) | Teams | Ticks | Mode | Fraction | Announced | Settings | Game seed | Rival | Ratio |
|---:|---|---|---:|---:|---|---:|---|---|---:|---|---:|
| 717 | mirror | few_outposts  (1) | 8 | 300 | SEQUENTIAL | 0.1 | True | {} | 127710578 | ours_v0 | 0.0000 |
| 1512 | mirror | few_outposts  (1) | 8 | 50 | ZONE_PARALLEL | 0.5 | False | {} | 127710947 | blind_sol | 0.0000 |
| 1507 | mirror | few_outposts  (1) | 8 | 50 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":3} | 127710841 | ours_v0 | 0.0000 |
| 111 | mixed | few_outposts  (2) | 20 | 50 | ZONE_PARALLEL | 0.1 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127711111 | blind_opus | 0.0000 |
| 797 | hostile | tiny_shelves  (3) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127710968 | blind_opus | 0.0016 |
| 159 | mixed | tiny_shelves  (3) | 20 | 300 | ZONE_PARALLEL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710303 | monopoly_fixed | 0.0027 |
| 1741 | mirror | default_like  (3) | 20 | 1800 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127710519 | ours_v0 | 0.0029 |
| 782 | weak | tiny_shelves  (3) | 12 | 300 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710503 | reference | 0.0041 |
| 439 | mixed | tiny_shelves  (2) | 12 | 300 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710896 | reference | 0.0045 |
| 1659 | mixed | tiny_shelves  (3) | 20 | 1800 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710109 | reference | 0.0058 |
| 1611 | mirror | scarce_supply  (2) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127711124 | blind_opus | 0.0060 |
| 1038 | mirror | few_outposts  (2) | 12 | 1800 | ZONE_PARALLEL | 0.5 | False | {"demandPerCustomer":1,"demandElasticityK":4,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":3} | 127710894 | ours_v0 | 0.0068 |
| 1797 | mirror | few_outposts  (1) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 127711245 | ours_v0 | 0.0071 |
| 1175 | weak | tiny_shelves  (1) | 20 | 300 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 127711380 | monopoly_fixed | 0.0073 |
| 73 | weak | tiny_shelves  (2) | 12 | 1800 | ZONE_PARALLEL | 0.5 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":3} | 127710704 | reference | 0.0078 |

## Historical pre-brief gauntlet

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

## Defender cycle 1 · Sunday format, 4 December

The organiser update required a one-time rebuild. **Earlier numbers are not comparable.** The previous 1,440-match train had 10-second lots, both auction modes and horizons of 50, 300 and 1,800 even on its Sunday maps. Its v0 mean/P10 were 1.0759/0.3379, with two DNQs. The old raw files remain available.

Both fixed schedules now have 1,800 matches. In each of the five fields, 252 are Sunday and 108 are robustness. Each Sunday match has 20 teams, 38 outposts, two slots, 100,000 credits, sequential lots and duration fraction 0.1. Each of the 12 map-maker profiles contributes 21 games per field, including seven at each lot duration (3, 4 and 5 seconds). Within each profile and field, five rounds last 400 ticks, eleven last 500, and five last 600. The robustness draw retains each original field × horizon × mode × family combination, its original game and map seeds, and the previous train's robustness DNQs and sub-0.01 ratios. Both splits include 900 announced horizons. Train map seeds are 1–3 and holdout uses 4–5 with disjoint game seeds. Mirrors are frozen at four v0 seats throughout the comparisons.

The current entry and frozen v0 had identical source at the start. The new current-entry train took 644.9 seconds on eight workers. Its two DNQs, in parallel few-outpost mirror games, cost 29,406,758 and 1,217,798 credits against the best rival in cells 1038 and 1149. Both are retained on the new schedule. The challenger qualified in all 1,260 Sunday games.

### Note from the strategist, 13:27

The owner's direction: do not rely on hill-climbing alone; generate every case and every strategy a team could run, play them all, choose from the full picture. So after cycle 1 the lab pauses and `tools/queue.sh` runs, unattended: (1) `docs/briefs/duel.md` scores this cycle's bot against a bot that Claude Opus improved from the same v0 and the same gauntlet in the copy `.arena/opus/` (do not edit that copy); (2) `docs/briefs/atlas-build.md` builds the strategy atlas in `sim/atlas/`; (3) it runs for 8 hours with no AI; (4) `docs/briefs/atlas-analyse.md` writes `docs/reviews/atlas-report.md` and registers `ours_atlas`; (5) the lab loop starts again. Progress: `logs/queue.status`.

### Replayed v0 losses on the new schedule

Fifty trace replays reconciled both final scores. The systematic sample takes every 60th match of the fixed shuffled schedule. The other columns select the six lowest ratios in each slice. Values are our average advantage over the realized best rival in credits.

| Source | Systematic 30 | Sunday bottom 6 | Robustness bottom 6 |
|---|---:|---:|---:|
| Auction price | −16,519 | −13,804 | −53,844 |
| Purchased sites at equal rating | −531,253 | −2,254,633 | +178,350 |
| Rating-driven traffic | +1,023,191 | −755,530 | +34,858 |
| Empty shelf | +1,209,654 | +25,071 | −645,673 |
| Partial shelf | +127,396 | +150,904 | +105,509 |
| Executed retail price | −179,650 | −372,884 | −155,207 |
| Cancelled queue penalties | −63,965 | +2,202 | 0 |
| Queued expiry | 0 | 0 | 0 |
| Overflow at cheapest list | −17,507 | −5,534 | −11,425 |
| Remaining procurement and terminal effects | +65,899 | +304,026 | +56,762 |

On the six weakest Sunday games, our first sale came at tick 2 in every game. First-100-tick margin at cheapest list averaged 237,489 against the leader's 832,087. Missed margin over the last two ticks averaged 30 against 446. Terminal inventory and refundable contracts averaged 790 and 5,118 credits, both included in net worth. Cash at finish scores at face value. These sources overlap the table and cannot be summed a second time. In the four largest Sunday defeats the equal-rating site deficit averaged 4,030,325. These realized-owner comparisons isolate where the advantage arose and do not estimate how competitors would react to another bid.

The independent frozen-v0 registration reproduced all 1,800 train rows exactly after normalizing the challenger policy label. The rerun took 1,413.9 seconds on eight workers.

### Note from the strategist, 13:55

`tools/queue.sh` is replaced by `tools/night.sh` (service `spice-night`, state in `logs/night/`): the same order of work plus an edge hunt (`docs/briefs/edge-hunt.md`) before the atlas, and lab cycles 2–7 after it. Every step is retried after a failure, a hang, a network drop or a restart of the machine; a step may therefore start with the note "an earlier attempt was interrupted". The kit holds one map and the settings of the organisers' map generator, not the generator: the atlas draws maps by varying those settings.

## Strategist note, 4 Dec 14:10: the API dissection is in

`docs/reviews/api-dissection.md` (Opus, checked on a local server, flags all off and all on). What changes for the lab:
- With every flag off a bot can still read, each tick: every team's cash, revenue and score; every outpost's rating; each drill's used capacity. From those: a rival's contract (units, price, length, so the tick its capacity frees up), a rival's empty shelf (rating falls exactly 0.040; full supply rises exactly 0.004) and a dead bot.
- The five visibility flags are readable before the auction. With them on, rival prices and stock are exact. Policies must work in both worlds; the flags are case settings.
- A queued order that never activates is lost in full. FALLBACK and NO_WINNER lots: the named leader is not the owner.
- Not to be used as tactics: contract-id gaps, watching games we are not in.
`docs/API-AND-DATA.md` and `docs/STRATEGY.md` carry the corrections.

## Strategist note, 4 Dec 14:15: owner's answers

- All 20 teams play in one game per round, no groups. One key per team.
- Every reading a player key gives about rivals may be used as a tactic. This replaces the last line of the 14:10 note: contract-id gaps are allowed (count of all rivals' orders between two of ours, queued ones included).
- Hidden economy settings: start from the values in the code, correct them from what the bot observes in the round.
