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

## Attacker, cycle 1

### Generalist scoreboard

`rival_best` forecasts outpost margin and the cash required to start a portfolio. It buys short opening supply, uses public reservation pressure to choose premiums, then finances longer replenishment from receipts. Retail quotes trade off immediate contribution against the value of more customers from a rating increase. Hidden-economy estimates narrow a grid of demand and elasticity settings using uncensored own sales. The attacker policies use legal bids, supplier contracts and prices on their own stores.

The full challenger run used the same original rosters and all 1,800 fixed train cells as the frozen `ours_v2` scoreboard. The two policies qualified in every Sunday round. `rival_best` had a DNQ in robustness cell 983, a 50-tick parallel auction with a one-store cap. Its overall mean ratio and lower tail improved. Its Sunday win rate was 4.8 percentage points lower, and its Sunday mean net worth was 62,397 credits lower. The strongest Sunday results for the rival were in mixed and weak fields. The scoreboard of capped ratios and the mean of unbounded credit totals can move in different directions. [Rival scoreboard](../../logs/attacker-cycle1/gauntlet-rival-best.md), [rival rows](../../logs/attacker-cycle1/gauntlet-rival-best.jsonl), [v2 rows](../../data/tournaments/gauntlet_train/sunday-exp2.jsonl).

| Slice | Rounds | DNQ v2 → rival | Mean / best v2 → rival | P10 / best v2 → rival | Wins v2 → rival | Rival net worth minus v2 |
|---|---:|---:|---:|---:|---:|---:|
| All | 1,800 | 0 → 1 | 1.4778 → 1.4988 | 0.6841 → 0.7384 | 78.4% → 77.6% | −188,755 |
| Sunday | 1,260 | 0 → 0 | 1.6263 → 1.6025 | 1.0082 → 0.9436 | 90.4% → 85.6% | −62,397 |
| Sunday blind | 252 | 0 → 0 | 1.6584 → 1.6061 | 1.0143 → 0.9080 | 91.3% → 82.5% | −270,024 |
| Sunday hostile | 252 | 0 → 0 | 1.7782 → 1.7646 | 1.2238 → 1.1360 | 96.4% → 96.0% | −84,178 |
| Sunday mirror | 252 | 0 → 0 | 1.2112 → 1.1253 | 0.8751 → 0.7390 | 73.0% → 57.9% | −176,765 |
| Sunday mixed | 252 | 0 → 0 | 1.7243 → 1.7373 | 1.1180 → 1.1205 | 95.2% → 96.4% | +20,693 |
| Sunday weak | 252 | 0 → 0 | 1.7596 → 1.7790 | 1.1841 → 1.1972 | 96.0% → 95.2% | +198,292 |
| Robustness | 540 | 0 → 1 | 1.1311 → 1.2570 | 0.1067 → 0.4308 | 50.4% → 58.7% | −483,591 |

### What the generalist choices were worth

The challenger ablations used the 60 Sunday train seeds from the attack screen, with the original gauntlet rosters and no additional rival seat. Credit deltas are changes from the first `rival_best` build. Auction and rating changes interact through purchased sites, supply and customer share.

| Challenger change | Mean net-worth change | Mean / best | Win rate |
|---|---:|---:|---:|
| Initial generalist | 0 | 1.5740 | 81.7% |
| Short eight-tick contracts and a flat list-plus-one offer | −668,800 | 1.4302 | 71.7% |
| Broader lot selection with a smaller first-site bid ceiling | −403,324 | 1.4757 | 76.7% |
| Ignore future rating when pricing | −291,103 | 1.4965 | 80.0% |
| Credit the effect of a markdown on competing ratings | +116,941 | 1.5936 | 86.7% |
| Use one-credit pulses in shared zones | +115,893 | 1.6493 | 88.3% |
| Front-load funded rating markdowns | +139,183 | 1.6106 | 88.3% |
| Bid on fewer lots, pay more for premier sites and reserve a three-tick opener | +263,808 | 1.5825 | 86.7% |
| Combine selective acquisition and front-loaded markdowns | +465,450 | 1.6231 | 88.3% |

The combination added 538,030 credits versus v2 on these 60 seeds, across all five Sunday fields. The pulse policy had the higher ratio on this sample. The combination earned 349,557 more credits on average, which matters when three rounds' net worth is summed. [Ablation rows](../../logs/attacker-cycle1/ablations.jsonl).

### Selected generalist

The default `rival_best` now combines selective acquisition, staged replenishment and front-loaded rating investment. In a one-slot parallel auction with qualification at risk, a beaten bid no longer forces the policy to stop bidding on affordable substitutes. The revised build qualified in every train round, including cell 983, where it won one outpost and scored 238,417. Switching off insurance alone caused a DNQ and cost 38,417 credits in that replay. Across all Sunday seeds it earned 636,039 credits more than the first build and 573,643 more than v2, with a higher Sunday mean ratio in all five fields. [Selected scoreboard](../../logs/attacker-cycle1/gauntlet-rival-candidate.md), [selected rows](../../logs/attacker-cycle1/gauntlet-rival-candidate.jsonl).

| Slice | DNQ v2 → revised | Mean / best v2 → revised | P10 / best v2 → revised | Wins v2 → revised | Revised net worth minus v2 | Revised minus initial rival |
|---|---:|---:|---:|---:|---:|---:|
| All | 0 → 0 | 1.4778 → 1.5798 | 0.6841 → 0.8314 | 78.4% → 84.2% | +390,408 | +579,163 |
| Sunday | 0 → 0 | 1.6263 → 1.7119 | 1.0082 → 1.0971 | 90.4% → 94.4% | +573,643 | +636,039 |
| Sunday blind | 0 → 0 | 1.6584 → 1.7279 | 1.0143 → 1.1136 | 91.3% → 94.0% | +409,668 | +679,692 |
| Sunday hostile | 0 → 0 | 1.7782 → 1.8335 | 1.2238 → 1.3158 | 96.4% → 99.2% | +532,072 | +616,250 |
| Sunday mirror | 0 → 0 | 1.2112 → 1.3412 | 0.8751 → 0.9187 | 73.0% → 81.7% | +428,695 | +605,461 |
| Sunday mixed | 0 → 0 | 1.7243 → 1.8103 | 1.1180 → 1.2796 | 95.2% → 98.8% | +704,779 | +684,086 |
| Sunday weak | 0 → 0 | 1.7596 → 1.8468 | 1.1841 → 1.3550 | 96.0% → 98.4% | +793,001 | +594,708 |
| Robustness | 0 → 0 | 1.1311 → 1.2714 | 0.1067 → 0.3894 | 50.4% → 60.2% | −37,141 | +446,450 |

On 60 independently seeded Sunday holdout cells, the selected build averaged 763,155 more credits than v2. Both qualified throughout. The mean ratio rose from 1.6825 to 1.7495 and wins rose from 91.7% to 96.7%. All five fields gained net worth. [Holdout challenger rows](../../logs/attacker-cycle1/holdout-challenger.jsonl).

The simulator ran with eight tournament workers. A separate Opus lab run finished during the first generalist run, so that run's elapsed time includes shared host load. The selected generalist and attack comparisons ran after it finished. Tournament scoring used the simulator's auction clock and seeded action order.

### Paired attacks

Each Sunday field contributes one fixed train seed per map profile, for 60 pairs. Twenty additional robustness seeds emphasize scarce lots, parallel auctions and hidden economy settings. In each pair, the same anonymous rival seat plays the first `rival_best` build in the control and the indicated attack in the treatment. The defender, other seats, game seed and settings stay fixed. All five visibility flags use the kit defaults in this schedule. Prices and shelf stock are hidden from rivals. The strongest neutral score is the highest net worth among unchanged third parties in each run, so a change can reflect a different neutral leader. Positive defender loss means the attack hurt v2. Positive attacker and neutral changes mean those teams gained credits. The last column counts Sunday pairs where at least one unchanged third-party seat gained credits.

| Policy and rule | Sunday v2 loss | Sunday attacker Δ | Sunday best neutral Δ | Largest pooled field loss | Attacker Δ there | Best neutral Δ there | Any Sunday neutral gained |
|---|---:|---:|---:|---|---:|---:|---:|
| `anti_auction_cap`. Recognize the 11-credit opener or late jump and bid one above the predicted ceiling. | +53,082 (1.27%) | +13,806 | −6,999 | Sunday mirror, +125,634 (4.25%, 12 pairs) | −69,626 | −43,448 | 8/60 |
| `anti_second_bait`. Raise the ask just below a qualified defender's second-site ceiling. | +37,098 (0.89%) | −25,465 | −32,934 | Sunday blind, +188,007 (5.07%, 12 pairs) | −65,993 | +48,004 | 13/60 |
| `anti_qualification`. Save a second slot and buy late while teams still need their first award. | −92,919 (-2.22%) | −511,569 | +84,075 | Sunday hostile, +1,317 (0.03%, 12 pairs) | −457,001 | +69,920 | 60/60 |
| `anti_parallel_fallback`. Keep live fallback bids across parallel lots after being displaced. | 0 (0.00%) | 0 | 0 | Robustness mirror, +2,387,810 (24.56%, 4 pairs) | +4,033,577 | −3,639,110 | 0/60 |
| `anti_capacity`. Spend spare opening cash and later receipts on above-list capacity locks. | +119,435 (2.85%) | −3,672,402 | −36,523 | Robustness, +446,189 (8.75%, 20 pairs) | −1,606,090 | −88,564 | 60/60 |
| `anti_queue`. Bid list plus five for short cheap-drill reservations and cancel live blockers to repeat the race. | +289,229 (6.90%) | −1,353,878 | −79,321 | Parallel robustness, +387,834 (6.20%, 10 pairs) | −1,024,064 | −180,280 | 56/60 |
| `anti_renewal`. Bid above list on newly released capacity before a replacement activates. | +18,074 (0.43%) | −2,140,024 | −43,688 | Robustness, +777,075 (15.24%, 20 pairs) | −540,827 | −87,986 | 52/60 |
| `anti_dump`. Sell at one credit in short pulses while the defender is still buying rating. | +200,796 (4.79%) | +84,048 | −29,023 | Parallel robustness, +314,689 (5.03%, 10 pairs) | +57,639 | −64,913 | 55/60 |
| `anti_rating`. Fund an early markdown against a paying rival when stock covers at least 92% of demand at that price. | +55,557 (1.33%) | +132,103 | −29,551 | Robustness, +232,082 (4.55%, 20 pairs) | −36,444 | −14,803 | 59/60 |
| `anti_price_signal`. Alternate low and high prices so the inferred last-tick mean is a poor next-tick anchor. | +80,878 (1.93%) | −1,025,508 | −1,884 | Robustness, +640,567 (12.56%, 20 pairs) | −1,541,568 | +2,846 | 60/60 |
| `anti_demand_band`. Keep a steady selling price to compress the price range available for the defender's demand fit. | +21,917 (0.52%) | −115,284 | −18,446 | Robustness, +157,576 (3.09%, 20 pairs) | −47,560 | +56,870 | 58/60 |
| `anti_tail`. Markdown from roughly 88 to 30 ticks left to build rating through the defender's harvest transition. | +7,387 (0.18%) | −191,425 | −3,571 | Sunday blind, +17,866 (0.48%, 12 pairs) | −157,156 | −2,216 | 30/60 |

The single-attacker run executed 970 matches on eight workers. The other 70 comparisons cover sequential cells where the parallel fallback policy makes the same decisions as its control. Sunday controls awarded an average of 35.1 of 38 outposts. The late-lot qualification attack improved v2's Sunday mean by 92,919 credits. Parallel fallback gave v2 a DNQ in cell 660 and removed one in cell 411. In cell 660, the attacker gained 531,845 credits, the best neutral gained 2,488,127, and v2 lost 10,483,543. Across the four robustness mirror pairs, the best neutral lost credits on average. [Paired rows](../../logs/attacker-cycle1/paired-single.jsonl).

Robustness cell 798 is a 1,800-tick game with higher demand and elasticity than Sunday. It accounts for 15,074,879 of the 15,541,500 total credits lost to renewal contests across the 20 robustness pairs. Dropping that one cell leaves an average loss of 24,559. The same cell accounts for 9,303,508 credits of the price-signal loss. In that run, the attacker gained 7,862,651 and v2 sold 501,633 fewer units. Without cell 798, the price-signal attack still cost v2 an average of 184,623 across the other 19 robustness seeds.

The defender's duration probe reads its own validation response. The Java service computes the returned duration limit from the game's length and configured fraction before checking cash or contract counts. A rival can change when a delivery arrives, which may change the price samples the defender gets. A rival cannot change the probe's validation result by bidding, selling or reserving supply. The defender can improve its horizon estimate by treating the returned limit as a range and updating it from elapsed play. The fixed train schedule uses the default visibility flags, so these results measure hidden rival prices and inventories.

The hostile manifest lists the ten attacks whose paired mean loss cleared 3% in at least one reported field or robustness slice, plus `rival_best`. This includes the parallel fallback attack because of its robustness mirror result. The tail markdown and late-lot qualification experiments remain callable in the registry. [Hostile manifest](../../sim/experiments/attackers.json).

### Sunday holdout and three copies

The one-copy and three-copy trials used the same 60 held-out Sunday cells. In the three-copy trial, three separate teams independently ran the same attack. The control for that trial placed the first build of `rival_best` in all three measured seats. The attacker change in the table is per team. All 60 defenders qualified in both controls and every treatment. [One-copy rows](../../logs/attacker-cycle1/holdout-single.jsonl), [three-copy rows](../../logs/attacker-cycle1/holdout-triples.jsonl).

| Attack | Copies | v2 mean loss | Attacker Δ each | Best neutral Δ | Any neutral gained |
|---|---:|---:|---:|---:|---:|
| `anti_auction_cap` | 1 | 44,956 (1.01%) | −49,037 | −299 | 12/60 |
| `anti_rating` | 1 | 112,855 (2.53%) | +77,941 | −42,417 | 56/60 |
| `anti_dump` | 1 | 212,082 (4.75%) | −29,843 | −67,560 | 54/60 |
| `anti_queue` | 1 | 346,192 (7.75%) | −1,540,787 | −95,354 | 58/60 |
| `anti_dump` | 3 | 839,271 (21.63%) | −69,164 | −129,790 | 53/60 |
| `anti_queue` | 3 | 397,352 (10.24%) | −1,750,402 | −82,742 | 58/60 |

One dump attacker gained 84,048 per round on train and lost 29,843 on holdout. Both splits showed a defender loss of about 200,000 credits. Three dump attackers took 1,148,199 credits from v2 per round in the holdout mixed field, a 29.66% loss. A queue attacker paid more than a million credits per round for the damage it caused in either split.

### Additional robustness and the stronger control

On twenty robustness holdout pairs, the parallel fallback attack gained 566,915 and cost v2 1,372,515 credits per parallel match across ten seeds. The best neutral gained 62,447 and v2 incurred a DNQ in cell 387. Across the twenty-seed robustness sample, capacity locks cost v2 133,295 and oscillating prices cost it 125,881 on average. The steady price band and the renewal contest improved v2's mean in this holdout sample by 41,446 and 29,093 respectively. [Robustness holdout rows](../../logs/attacker-cycle1/holdout-robustness.jsonl).

The following comparison replays the same 80 train control seats with the selected generalist. Each tested attack retains its original auction and trading configuration. This measures the opportunity cost of using that configuration instead of playing the stronger generalist. The stronger control reduced v2's Sunday mean by 196,573 credits and improved the measured opponent's Sunday mean by 353,901. A change to the control's site allocation can affect v2 even where a specific attack is inactive. [Replayed controls](../../logs/attacker-cycle1/promoted-controls.jsonl), [matched outcomes](../../logs/attacker-cycle1/paired-promoted.jsonl).

| Original attack configuration | Sunday v2 loss vs selected control | Sunday attacker Δ | Sunday best neutral Δ | Robustness v2 loss |
|---|---:|---:|---:|---:|
| `anti_auction_cap` | −143,491 (-3.59%) | −340,095 | −73,835 | −147,231 |
| `anti_capacity` | −77,138 (-1.93%) | −4,026,303 | −103,358 | +305,687 |
| `anti_demand_band` | −174,656 (-4.37%) | −469,184 | −85,281 | +17,074 |
| `anti_dump` | +4,223 (0.11%) | −269,852 | −95,858 | −1,399,334 |
| `anti_parallel_fallback` | −196,573 (-4.92%) | −353,900 | −66,836 | −1,345,835 |
| `anti_price_signal` | −115,695 (-2.90%) | −1,379,408 | −68,720 | +500,065 |
| `anti_qualification` | −289,493 (-7.25%) | −865,469 | +17,239 | −2,278,151 |
| `anti_queue` | +92,656 (2.32%) | −1,707,779 | −146,157 | −199,258 |
| `anti_rating` | −141,016 (-3.53%) | −221,798 | −96,386 | +91,580 |
| `anti_renewal` | −178,499 (-4.47%) | −2,493,924 | −110,524 | +636,572 |
| `anti_second_bait` | −159,476 (-3.99%) | −379,366 | −99,769 | −140,502 |
| `anti_tail` | −189,186 (-4.74%) | −545,326 | −70,406 | −130,392 |

### Attacks on the selected auction and trading plan

Four attacks also ran on the selected generalist's auction, qualification and trading settings. The defender, other seats and 60 Sunday train seeds match the selected control above. The hostile manifest uses these settings for the queue, dump and bid-ceiling attacks. It retains the original second-site bait tested in the blind field. [Treatment rows](../../logs/attacker-cycle1/attacks-on-selected.jsonl).

| Attack added to the selected plan | Sunday v2 loss | Attacker Δ | Best neutral Δ | Largest Sunday field loss |
|---|---:|---:|---:|---|
| `anti_queue` | +223,469 (5.60%) | −1,355,626 | −84,153 | Hostile, +259,282 (6.02%) |
| `anti_dump` | +180,682 (4.52%) | −259,564 | −33,682 | Hostile, +275,499 (6.40%) |
| `anti_auction_cap` | −33,244 (−0.83%) | +70,107 | −45,351 | Blind, +113,490 (3.20%) |
| `anti_second_bait` | −70,402 (−1.76%) | +4,033 | +2,977 | Mirror, +73,776 (2.56%) |

### What changed inside paired replays

- The replay of cell 47 reproduced a 938,567-credit loss to one-credit pulses. The defender spent 83 stocked store-ticks at the shield price, up from zero. It also sold 46,367 fewer units. Cell 153 showed 77 stocked shield ticks, again up from zero.
- In cell 27, short reservations raised the defender's queued cancellation penalty from 52,172 to 679,294. That 627,122 increase explains most of the 863,864-credit loss. In cell 93, the cancellation penalty rose only 8,089, while the defender sold 50,450 fewer units and lost 815,499 credits.
- Second-site bait redirected v2 from lot 9 to lot 11 in cell 98. It paid 3,679 more at auction and lost 1,083,364 credits of net worth. In cell 42, its second purchase moved from lot 15 to lot 20. It paid 502 more and lost 1,020,373. A change to the allocation of stores can be much more expensive than the bid increase.
- The true reservation price in robustness cell 798 was 88 with demand of 2 per customer. v2 used its reservation prior of 66 for 763 ticks in the control, 1,072 under a steady price band and 1,502 under oscillating prices. Renewal contests kept the 66 prior throughout all 1,800 ticks and increased its queued cancellation penalties by 754,250 credits. The horizon estimate stayed at 1,800 in all four replays. These are selected examples of slow or missing calibration.

All 22 diagnostic replays matched the corresponding paired defender and attacker net worths. [Diagnostic rows](../../logs/attacker-cycle1/diagnostics.jsonl).

### Defender weaknesses ranked for Sunday

1. **One cheap quote can drive the retail response for several ticks.** One-credit pulses cost v2 212,082 credits per holdout round. Three attackers raised the loss to 839,271. Make each stocked tick choose between a profitable selling quote and a temporary shield using the current shelf and contribution margin. Give inferred weighted prices an uncertainty range and require sustained evidence for a multi-tick response.
2. **The supplier plan exposes its activation and renewal timing.** A single queue attacker cost v2 346,192 per holdout round, and three cost it 397,352. Sustained capacity locks cost 253,595 in the weak Sunday train field. Stagger long reservations and carry enough stock across expiry to tolerate a missed activation. Reprice the next offer after a loss and compare waiting with cancellation, including its penalty and the expected margin from an alternate drill.
3. **Fixed auction thresholds expose the value of the next award.** A second-site bait cost v2 188,007 per round in the blind Sunday train field. Forecasting the ceiling and bidding above it cost 162,206 in the blind Sunday holdout field. Make the second-site limit depend on credible alternate lots and an opening budget through the next renewal. Use an earlier competitive bid on a priority site and retain a cheaper fallback whenever qualification hinges on a parallel batch.

### Reproduction and checks

The comparison uses frozen v2 and the original gauntlet fields for matched controls. To reproduce the first-build attack sample and rescore the selected challenger, use the commands below. The simulation tests verified all 240 map fixtures and passed the eight v2 policy tests. Eight extra smoke matches covered both auction modes with the visibility and queue settings toggled. [Attack runner](../../sim/attacker_eval.py), [smoke and insurance replays](../../logs/attacker-cycle1/final-checks.jsonl).

~~~sh
python3 -m sim.attacker_eval --early-control --output logs/attacker-cycle1/replay-single.jsonl
python3 -m sim.gauntlet sim/experiments/gauntlet_train.json --score-only --output logs/attacker-cycle1/gauntlet-rival-candidate.jsonl
~~~

## Duel, round 1

Matched holdout over 1,800 cells per bot. Mean and P10 are the ratio of challenger worth to the best rival’s worth, capped at 2.

| Bot | Sunday no outpost | Sunday mean | Sunday P10 | Sunday win rate | Robustness no outpost | Robustness mean | Robustness P10 | Robustness win rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v0 | 0/1,260 | 1.1326 | 0.4372 | 43.1% | 2/540 | 0.9304 | 0.2327 | 33.5% |
| Astra | 0/1,260 | 1.4262 | 0.7084 | 73.7% | 1/540 | 1.0080 | 0.1152 | 42.0% |
| Opus | 0/1,260 | 1.4255 | 0.5907 | 73.2% | 2/540 | 1.3218 | 0.6202 | 65.7% |

Astra v2 stays as `ours` on the strength of its Sunday P10. The Sunday mean gap was inside the noise, as was Astra’s 64–56 head-to-head lead on 120 maps. Opus led on robustness scoring and missed two outposts, against one for Astra. Cell 1173 is the shared DNQ to replay. [Duel report](duel-report.md)

- Test Opus’s reservation-price correction first on stocked ticks with zero sales. With positive sales, fit demand separately to avoid mistaking low demand for a lower reservation price.
- Test Opus’s rating-building price floor separately on the mirror and hostile fields, where the pricing rules face sustained competition.

## Edge hunt

- 9,036 scored offline rounds across the Sunday fields, including matched three-round finals on 216 fresh maps. [Full report and reproduction](edge-hunt.md)
- After securing a first outpost, raising the second-site threshold from the 75th to the 90th percentile gained 216,863 credits per fresh round.
- Discounting counters on future economic twins gained 202,927 per round. Insuring a small wholesale block above list gained 60,644.
- With both store prices and totals public, ignoring a neighbour’s quote after two unchanged receipts gained 221,793 per round, concentrated in mixed fields.
- Replacing expensive ACTIVE supply through the same expiry gained 8,574 per fresh round. The individual interval includes zero. A matched-delivery fixture kept 336 extra credits.
- The five together gained 430,011 per round at kit defaults and 629,281 with public prices and receipts. [Registered combination](../../sim/policies/edge_refinance_portfolio.py)
- Against seven twin-and-ladder rivals the five returned -79,158 per round relative to v2 and made 28/36 pitch cutoffs. Frozen v2 made 33/36.
- Archived Java replay matched 34,618 fields over 142 ticks. The venue bid latency remains unmeasured. [Source checks and timing fixture](../../sim/edge_hunt.py)

## Strategy atlas build · 4 December 2026

- The Sunday benchmark ran 200 full matches in 79.21 seconds with eight workers (2.525 matches/s). On 20 paired maps apiece, the gene settings for `ours`, `blind_astra`, `blind_sol`, `blind_opus` and `reference` reproduced the original final worth of every seat. Players received a 500-tick prior while the actual horizon varied.
- On one common calibration map, the PressureBot fields reached the measured region and scalar pressure ranges of all 67 fixed policies and 12 sampled genomes. Across calibration, fresh-map surveys and targeted trials, all 64 coarse combinations of closing price, available drill capacity and neighbouring retail price occurred. Reaching a cell establishes feasibility. Estimating payoffs there requires paired repeats. [Build measurements and coverage](atlas-build-report.md)
- The release proof ran all five stages in 892.6 seconds with 772 full matches and 272 auction-only trials. Only four population-stage comparisons had three distinct maps. Held-out auction-value R² was −0.252 on 25 maps and 0.643 on a separate 31-map split. The run did not establish a contest winner. [Paired results and field regret](atlas-tables.md)

## Atlas, run 1

MacBook 1 completed A–E after resuming the server checkpoint. MacBook 2 added 217,115 distinct units. All 8,650 shared leader/helper units agreed. Across the merged journals, 287,954 full matches and 15,928 auction trials remained after deduplication.

The refinancing portfolio became `ours_atlas`. The registered genes reproduced all 2,880 team scores on the fresh confirmation maps. At the known settings it qualified in 144/144 rounds and finished in the top seven in 48/48 independent three-map contests. Mean rank was 1.25 versus 1.40 for current `ours`. The estimated rank gain was 0.15 ± 0.18 places, and the paired credit gain was 796,493 ± 243,043 per round. No tested extra pressure rule cleared both fixed controls. [Selection, rules, traces and pressure map](atlas-report.md)

On independent team-bot maps the portfolio reached the pitch on 8/12 copy cases against 10/12 for current `ours`. Neither won against the inferred 19-seat optimising mix on 12 fresh maps. The portfolio is registered for defender cycles. Its fixed timing prior and independent three-map scoring leave venue delay and between-round adaptation untested. [Independent field study](field-tables.md)

### Train and holdout scoreboards

Each pair is `ours_atlas` / current `ours`.

| Split | Slice | Paired cells | DNQ | Mean / best | P10 / best | Relative worth | Win rate |
|---|---|---|---|---|---|---|---|
| Train | all | 1800 | 0 / 0 | 1.3586 / 1.3007 | 0.5383 / 0.5049 | 5.123 / 5.054 | 68.6% / 64.6% |
| Train | sunday | 1260 | 0 / 0 | 1.5049 / 1.4208 | 0.8134 / 0.7134 | 6.049 / 5.810 | 79.4% / 74.0% |
| Train | robustness | 540 | 0 / 0 | 1.0171 / 1.0203 | 0.1169 / 0.0898 | 2.963 / 3.290 | 43.5% / 42.6% |
| Holdout at cutoff | all | 1528 | 1 / 1 | 1.3624 / 1.3026 | 0.5294 / 0.5329 | 5.162 / 5.072 | 69.7% / 64.6% |
| Holdout at cutoff | sunday | 1072 | 0 / 0 | 1.5040 / 1.4251 | 0.8098 / 0.7117 | 6.105 / 5.878 | 80.2% / 74.0% |
| Holdout at cutoff | robustness | 456 | 1 / 1 | 1.0294 / 1.0147 | 0.1268 / 0.1086 | 2.946 / 3.179 | 45.0% / 42.5% |
| Earlier full holdout | current only | 1800 | — / 1 | — / 1.3007 | — / 0.5221 | — / 5.078 | — / 64.2% |

The portfolio completed 1528 of the 1,800 holdout cells before the wall-clock cutoff. All 1800 train cells were freshly run for both challengers. The baseline holdout has 0 fresh results. Its earlier full 1,800-cell run used the same policy, schedule and attacker manifest. The official score-only command validated all 1,800 earlier baseline rows against the current schedule. The tables compare only portfolio holdout cells already saved at the cutoff. [Earlier baseline holdout](../../data/tournaments/duel_round1/ours.jsonl) The portfolio stayed fixed throughout. The original CLI raw files provide the complete train record and the cutoff file freezes the exact paired holdout sample. On those paired holdout cells the portfolio missed an outpost in [1173] and the baseline in [1173]. [Complete scoreboard breakdowns](../../data/tournaments/atlas-run1/gauntlet-scoreboards.md) Both missed cell 1173, an eight-team, 50-tick, unannounced parallel auction with a 50,000-credit wallet and a one-outpost cap. On the completed holdout pairs the mean ratio difference was +0.0597 ± 0.0142 across cells, or ±0.0171 with repeated uses of each map grouped together. Unplayed cells can change the overall result.
