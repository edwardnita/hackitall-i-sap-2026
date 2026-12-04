# Spice Rush lab notebook

## Current train scoreboard · ours_v2

| Slice | Matches | DNQ | Mean / best | P10 / best | Relative worth | Wins |
|---|---:|---:|---:|---:|---:|---:|
| All | 1800 | 0 | 1.4778 | 0.6841 | 6.1661 | 78.4% |
| sunday | 1260 | 0 | 1.6263 | 1.0082 | 7.0653 | 90.4% |
| sunday blind | 252 | 0 | 1.6584 | 1.0143 | 6.5212 | 91.3% |
| sunday hostile | 252 | 0 | 1.7782 | 1.2238 | 8.5558 | 96.4% |
| sunday mirror | 252 | 0 | 1.2112 | 0.8751 | 3.4009 | 73.0% |
| sunday mixed | 252 | 0 | 1.7243 | 1.1180 | 8.0723 | 95.2% |
| sunday weak | 252 | 0 | 1.7596 | 1.1841 | 8.7764 | 96.0% |
| robustness | 540 | 0 | 1.1311 | 0.1067 | 4.0680 | 50.4% |
| robustness blind | 108 | 0 | 1.1697 | 0.1443 | 3.6736 | 54.6% |
| robustness hostile | 108 | 0 | 1.1709 | 0.0740 | 5.8251 | 53.7% |
| robustness mirror | 108 | 0 | 0.8188 | 0.1095 | 2.2285 | 31.5% |
| robustness mixed | 108 | 0 | 1.1832 | 0.0981 | 3.8082 | 51.9% |
| robustness weak | 108 | 0 | 1.3132 | 0.3223 | 4.8046 | 60.2% |
| field blind | 360 | 0 | 1.5118 | 0.7495 | 5.6669 | 80.3% |
| field hostile | 360 | 0 | 1.5960 | 0.6974 | 7.7366 | 83.6% |
| field mirror | 360 | 0 | 1.0935 | 0.6179 | 3.0492 | 60.6% |
| field mixed | 360 | 0 | 1.5620 | 0.7555 | 6.7930 | 82.2% |
| field weak | 360 | 0 | 1.6257 | 0.8272 | 7.5848 | 85.3% |
| ticks 50 | 180 | 0 | 0.5988 | 0.0687 | 1.0327 | 12.8% |
| ticks 300 | 180 | 0 | 1.3408 | 0.2468 | 4.0855 | 64.4% |
| ticks 400 | 300 | 0 | 1.6228 | 1.0150 | 6.3980 | 91.0% |
| ticks 500 | 660 | 0 | 1.6316 | 0.9908 | 7.1596 | 89.7% |
| ticks 600 | 300 | 0 | 1.6183 | 1.0226 | 7.5251 | 91.3% |
| ticks 1800 | 180 | 0 | 1.4539 | 0.3732 | 7.0857 | 73.9% |
| teams 8 | 141 | 0 | 1.1795 | 0.1148 | 2.7421 | 58.9% |
| teams 12 | 141 | 0 | 1.1442 | 0.1262 | 3.6059 | 48.2% |
| teams 20 | 1518 | 0 | 1.5365 | 0.8595 | 6.7220 | 83.0% |
| mode SEQUENTIAL | 1530 | 0 | 1.5351 | 0.8530 | 6.5218 | 83.1% |
| mode ZONE_PARALLEL | 270 | 0 | 1.1532 | 0.1067 | 4.1505 | 51.9% |
| family abundant_supply | 147 | 0 | 1.4211 | 0.7517 | 6.0404 | 74.8% |
| family cheap_vs_expensive_suppliers | 149 | 0 | 1.5357 | 0.7696 | 6.5445 | 81.9% |
| family default_like | 151 | 0 | 1.5207 | 0.7538 | 6.2689 | 79.5% |
| family few_big_zones | 148 | 0 | 1.5339 | 0.7167 | 6.6473 | 78.4% |
| family few_outposts | 149 | 0 | 1.5115 | 0.5197 | 6.4673 | 78.5% |
| family high_overlap | 155 | 0 | 1.4870 | 0.6850 | 6.7252 | 77.4% |
| family huge_shelves | 151 | 0 | 1.5314 | 0.7938 | 6.4122 | 80.8% |
| family many_small_zones | 153 | 0 | 1.4212 | 0.6803 | 5.2313 | 79.1% |
| family no_overlap | 150 | 0 | 1.4895 | 0.8131 | 5.9484 | 82.7% |
| family one_supplier | 149 | 0 | 1.4630 | 0.6450 | 6.4837 | 76.5% |
| family scarce_supply | 146 | 0 | 1.5718 | 0.8541 | 7.0360 | 86.3% |
| family tiny_shelves | 152 | 0 | 1.2522 | 0.6456 | 4.2454 | 65.1% |
| announced False | 900 | 0 | 1.6996 | 0.7665 | 9.5176 | 85.7% |
| announced True | 900 | 0 | 1.2560 | 0.6287 | 2.8147 | 71.1% |

| Worst cell | Field | Map (seed) | Teams | Ticks | Mode | Fraction | Announced | Settings | Game seed | Rival | Ratio |
|---:|---|---|---:|---:|---|---:|---|---|---:|---|---:|
| 717 | mirror | few_outposts  (1) | 8 | 300 | SEQUENTIAL | 0.1 | True | {} | 127710578 | blind_opus | 0.0000 |
| 1797 | mirror | few_outposts  (1) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 127711245 | ours_v0 | 0.0000 |
| 884 | mirror | high_overlap  (3) | 8 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 127710927 | ours_v0 | 0.0007 |
| 374 | hostile | few_big_zones  (3) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":3} | 127710940 | blind_opus | 0.0018 |
| 797 | hostile | tiny_shelves  (3) | 20 | 1800 | SEQUENTIAL | 0.1 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127710968 | blind_opus | 0.0020 |
| 159 | mixed | tiny_shelves  (3) | 20 | 300 | ZONE_PARALLEL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710303 | monopoly_fixed | 0.0027 |
| 326 | mixed | tiny_shelves  (2) | 8 | 50 | ZONE_PARALLEL | 0.5 | True | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127711272 | late_starter | 0.0033 |
| 907 | mixed | tiny_shelves  (1) | 20 | 50 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127711239 | monopoly_fixed | 0.0042 |
| 539 | hostile | tiny_shelves  (1) | 20 | 50 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127711140 | parallel_fallback | 0.0043 |
| 439 | mixed | tiny_shelves  (2) | 12 | 300 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710896 | reference | 0.0046 |
| 782 | weak | tiny_shelves  (3) | 12 | 300 | ZONE_PARALLEL | 0.1 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710503 | reference | 0.0049 |
| 917 | mirror | no_overlap  (3) | 8 | 1800 | SEQUENTIAL | 0.5 | True | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":50000,"auctionMaxStoresPerTeam":1} | 127710061 | ours_v0 | 0.0052 |
| 1659 | mixed | tiny_shelves  (3) | 20 | 1800 | SEQUENTIAL | 0.5 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":1} | 127710109 | reference | 0.0058 |
| 73 | weak | tiny_shelves  (2) | 12 | 1800 | ZONE_PARALLEL | 0.5 | False | {"demandPerCustomer":1,"demandElasticityK":2,"contractCancelPenaltyPercent":10,"startingBalance":200000,"auctionMaxStoresPerTeam":3} | 127710704 | reference | 0.0071 |
| 1032 | hostile | tiny_shelves  (2) | 20 | 300 | ZONE_PARALLEL | 0.5 | False | {"demandPerCustomer":2,"demandElasticityK":2,"contractCancelPenaltyPercent":40,"startingBalance":200000,"auctionMaxStoresPerTeam":3} | 127710617 | capacity_buyer | 0.0087 |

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

### Experiment 1 · reserve auction slots for productive sites · kept as ours_v1

With qualification still comfortable, pass on a site below the upper quartile of the projected earnings of the remaining visible sites. Split acquisition funds by the earning power of this site and a plausible second purchase, open cheaply and counter at the funded ceiling. When a storeless team faces scarce parallel lots and its bid has been beaten, pursue the best value per asking credit among affordable substitutes.

| Slice | DNQ | Mean / best | P10 / best | Relative worth | Wins |
|---|---:|---:|---:|---:|---:|
| all | 2 → 0 | 1.2355 → 1.4643 | 0.4775 → 0.6736 | 5.0259 → 6.0866 | 50.6% → 77.1% |
| sunday | 0 → 0 | 1.3198 → 1.6031 | 0.5775 → 0.9764 | 5.6443 → 6.9358 | 55.4% → 88.4% |
| robustness | 2 → 0 | 1.0390 → 1.1405 | 0.2942 → 0.1703 | 3.5831 → 4.1052 | 39.4% → 50.6% |

All five Sunday field means rose, by 0.2385–0.4092. The largest gain was against frozen mirrors. Mean Sunday challenger net worth increased by 1,490,625 credits per paired round. The robustness P10 fell 0.1239 even as its mean rose 0.1015 and both DNQs disappeared. The revised Sunday-first acceptance rule permits this robustness tail loss. Two scarce robustness purchases left no trading cash. The full train took 1,392.4 seconds on eight workers. Files sunday-base, sunday-frozen-v0 and sunday-exp1 in the train results directory contain the paired score rows.

### Remaining losses after v1

Forty-eight full trace replays matched the saved challenger and best rival scores. In the six losing Sunday games in the systematic sample, the equal-rating site deficit averaged 1,048,483 credits, versus 360,360 from executed prices. Across the six worst Sunday ratios, site quality cost 1,514,500, rating-driven traffic 403,187, and executed price 244,310. Across the whole systematic sample, site selection was now a net advantage of 360,752. Procurement beyond the cheapest-list benchmark cost 227,758 more than the best rival, queue penalties 65,718 more and overflow 17,535 more. Queued expiries cost zero.

Sixty-five Sunday games ended with one outpost. The six weakest of those had a 1,204,167-credit site deficit on average. In cell 240, v1 paid 51,829 for lot 16, retained 48,171, and prepaid just 14,630 at the opening. The next 22 lots all sold below its cash balance. The reserve for an owned shop still used four assumed zone members even on a public map with ten or more. Three other one-site replays spent nearly the entire opening balance, so the cost of giving up working capital must be tested in the paired run.

Across the 21 systematic Sunday replays, sold lots averaged 43,151 credits at positions 1–13, 17,701 at positions 14–26 and 7,823 at positions 27–38. The corresponding medians were 31,104, 13,020 and 10,560. All 546 lots in the first two groups sold. Only 165 of the final 252 did. These simulated fields can leave substantially more late sites unsold than the organisers expect on Sunday.

The maximum observed v1 decision CPU was 1.498 ms for auctions and 0.710 ms for trading, excluding cyclic collection by the Python trace process. With collection included, maxima were 1.631 and 35.571 ms. Venue end-to-end latency and a hard wall-clock bound remain unverified.

### Experiment 2 · fund a second site from early receipts · kept as ours_v2

When the normal cash reserve would rule out a bid for a second outpost, recalculate the first shop's volume from its observed zone membership and occupancy. Reserve the shortest profitable opening term for both shops and use subsequent revenue for renewals. The first-store qualification rule and ordinary affordable bids use the v1 decision.

| Slice | DNQ | Mean / best | P10 / best | Relative worth | Wins |
|---|---:|---:|---:|---:|---:|
| all | 0 → 0 | 1.4643 → 1.4778 | 0.6736 → 0.6841 | 6.0866 → 6.1661 | 77.1% → 78.4% |
| sunday | 0 → 0 | 1.6031 → 1.6263 | 0.9764 → 1.0082 | 6.9358 → 7.0653 | 88.4% → 90.4% |
| robustness | 0 → 0 | 1.1405 → 1.1311 | 0.1703 → 0.1067 | 4.1052 → 4.0680 | 50.6% → 50.4% |

All five Sunday field means rose. The robustness mean fell 0.0093 from v1, within the 0.03 limit. Its P10 fell further to 0.1067. Of the 65 one-outpost Sunday rounds in v1, 64 became two-outpost rounds. Those 64 pairs added an average of 2,490,295 credits of challenger worth for 37,077 additional auction credits. The second site's causal effect includes rivals' reactions to the changed auction.

Every train auction ran again on eight workers. The evaluator checked that the only source difference was in the auction-choice method and ran v1 alongside v2 on the same player snapshots. It simulated trading in all 617 games with a different bid transcript or player state at PLAYING. Of the other 1,183 games it independently simulated 109 to completion and verified every output field. For the other 1,074 it reused the previous deterministic trading result after comparing every bid and the entire challenger instance dictionary at PLAYING. This paired run took 695 seconds. The ordinary full simulator reproduces the scoreboard with the frozen policy and fixed spec.

Two changes were kept this cycle. Holdout seeds remain unused for performance selection. Compare the next qualifying change with frozen v2 on holdout as the third kept change.

### Final trace check and next experiment

Forty-seven v2 replays independently reproduced both saved net worths. Across its six lowest Sunday ratios, the mean deficits were 668,157 credits from rating-driven traffic, 545,050 from site selection and 395,238 from executed prices. Queue penalties gave a 1,969-credit advantage there. In the six lowest robustness ratios, pricing cost 1,052,122 and empty shelves cost 803,493. The systematic 30 gave a different picture, with a 2,165,671-credit rating advantage and 100,063 more spent on queue penalties. These are differences from the strongest realized rival.

**Next experiment.** Replace the fixed rating-building discount with a choice between the margin price and a markdown. Charge the immediate lost margin against the extra future sales predicted from one rating step, using actual paying rivals in the zone, available supply, rating headroom and the remaining horizon. In Sunday cell 305 the two teams sold 206,326 and 210,961 units, yet our average price was 33.1 against 44.0. The executed-price deficit was 1,060,758 credits in that round alone.

The final policy is byte-identical to frozen ours_v2. Eight policy unit tests passed, including a regression for moving to a parallel substitute after being outbid on the last batch. The independent worst-case trace CPU measurements excluding simulator GC were 1.542 ms for bidding and 0.710 ms for trading. Maximum gross trading callback time during trace collection was 38.586 ms.

To rescore the saved final train, run the following from the repository root.

~~~sh
python3 -m sim.gauntlet sim/experiments/gauntlet_train.json --score-only --output data/tournaments/gauntlet_train/sunday-exp2.jsonl
~~~

To independently simulate every tick with the frozen final policy, use the standard runner.

~~~sh
python3 -m sim.gauntlet sim/experiments/gauntlet_train.json --workers 8 --challenger ours_v2
~~~

A second timing check replayed decoded public/private player snapshots in fresh policy-only processes, with normal garbage collection. All 8,483 decisions exactly matched the recorded actions across seven of the slowest traced cells. Maximum decision CPU was 1.515 ms, and the slowest cell's P99 CPU was 0.648 ms. Maximum wall time was 10.641 ms. The CPU measurements met the 2 ms target on these samples; scheduler latency can exceed it. Network delay was outside both measurements.
