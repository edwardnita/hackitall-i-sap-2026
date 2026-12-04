# Spice Rush lab notebook

## Current train scoreboard · Opus round 1 final (ours_v1)

Train gauntlet `sim/experiments/gauntlet_train.json`, 1,800 matches (1,260 sunday, 540 robustness), run `opus_e3`.

| Slice | Matches | DNQ | Mean / best | P10 / best | Relative worth | Wins |
|---|---:|---:|---:|---:|---:|---:|
| All | 1800 | 2 | 1.5925 | 0.9396 | 6.4898 | 86.4% |
| sunday | 1260 | 0 | 1.6538 | 1.0312 | 7.1764 | 91.5% |
| sunday blind | 252 | 0 | 1.6076 | 0.9661 | 6.2711 | 87.7% |
| sunday hostile | 252 | 0 | 1.8109 | 1.3089 | 8.7287 | 98.0% |
| sunday mirror | 252 | 0 | 1.2325 | 0.8676 | 3.3992 | 76.6% |
| sunday mixed | 252 | 0 | 1.7812 | 1.2272 | 8.2463 | 96.8% |
| sunday weak | 252 | 0 | 1.8370 | 1.3258 | 9.2371 | 98.4% |
| robustness | 540 | 2 | 1.4492 | 0.7353 | 4.8876 | 74.6% |
| robustness blind | 108 | 0 | 1.4977 | 0.8158 | 4.5506 | 75.0% |
| robustness hostile | 108 | 0 | 1.5277 | 0.7519 | 6.9905 | 77.8% |
| robustness mirror | 108 | 2 | 1.1081 | 0.4852 | 2.6893 | 59.3% |
| robustness mixed | 108 | 0 | 1.5121 | 0.8779 | 4.6179 | 79.6% |
| robustness weak | 108 | 0 | 1.6006 | 0.8701 | 5.5895 | 81.5% |
| field blind | 360 | 0 | 1.5746 | 0.9203 | 5.7549 | 83.9% |
| field hostile | 360 | 0 | 1.7259 | 1.0344 | 8.2072 | 91.9% |
| field mirror | 360 | 2 | 1.1952 | 0.7462 | 3.1862 | 71.4% |
| field mixed | 360 | 0 | 1.7005 | 1.0394 | 7.1577 | 91.7% |
| field weak | 360 | 0 | 1.7661 | 1.1295 | 8.1428 | 93.3% |
| ticks 50 | 180 | 0 | 1.1322 | 0.6552 | 1.8517 | 56.1% |
| ticks 300 | 180 | 1 | 1.5723 | 0.7801 | 4.9134 | 83.9% |
| ticks 400 | 300 | 0 | 1.6435 | 1.0350 | 6.4488 | 91.7% |
| ticks 500 | 660 | 0 | 1.6591 | 1.0243 | 7.3107 | 91.1% |
| ticks 600 | 300 | 0 | 1.6527 | 1.0432 | 7.6086 | 92.3% |
| ticks 1800 | 180 | 1 | 1.6433 | 0.9161 | 7.8976 | 83.9% |
| teams 8 | 141 | 1 | 1.4298 | 0.7169 | 3.2431 | 72.3% |
| teams 12 | 141 | 1 | 1.4662 | 0.7174 | 4.2347 | 74.5% |
| teams 20 | 1518 | 0 | 1.6193 | 0.9809 | 7.0008 | 88.9% |
| mode SEQUENTIAL | 1530 | 0 | 1.6204 | 0.9809 | 6.7912 | 88.7% |
| mode ZONE_PARALLEL | 270 | 2 | 1.4342 | 0.6955 | 4.7818 | 73.7% |
| family abundant_supply | 147 | 0 | 1.5822 | 0.9750 | 6.4033 | 87.1% |
| family cheap_vs_expensive_suppliers | 149 | 0 | 1.6428 | 1.0324 | 6.8316 | 91.9% |
| family default_like | 151 | 0 | 1.6355 | 0.9751 | 6.6479 | 87.4% |
| family few_big_zones | 148 | 0 | 1.5577 | 0.8913 | 6.6875 | 82.4% |
| family few_outposts | 149 | 2 | 1.5334 | 0.6261 | 6.6209 | 79.2% |
| family high_overlap | 155 | 0 | 1.6044 | 0.9225 | 6.9444 | 87.1% |
| family huge_shelves | 151 | 0 | 1.6611 | 0.9984 | 6.7235 | 89.4% |
| family many_small_zones | 153 | 0 | 1.6024 | 1.0119 | 5.7770 | 90.2% |
| family no_overlap | 150 | 0 | 1.6007 | 0.9709 | 6.2876 | 86.7% |
| family one_supplier | 149 | 0 | 1.5737 | 0.8957 | 6.9047 | 86.6% |
| family scarce_supply | 146 | 0 | 1.6996 | 0.9632 | 7.4042 | 89.0% |
| family tiny_shelves | 152 | 0 | 1.4190 | 0.9166 | 4.6962 | 80.3% |
| announced False | 900 | 1 | 1.7759 | 1.0599 | 9.7871 | 91.6% |
| announced True | 900 | 1 | 1.4090 | 0.8851 | 3.1924 | 81.3% |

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

## Opus round 1

One defender cycle from exact v0 on the existing train gauntlet (1,800 cells: 1,260 sunday, 540 robustness), `--workers 8`, paired seeds. Holdout not run. Results: `data/tournaments/gauntlet_train/opus_{base,e1,e2,e3}.jsonl`, logs `logs/opus_*.md`. Ratio = ours / best rival, capped at 2.

### Baseline (v0, run `opus_base`)

| Slice | DNQ | Mean | P10 | Wins |
|---|---:|---:|---:|---:|
| All | 2 | 1.2355 | 0.4775 | 50.6% |
| sunday | 0 | 1.3198 | 0.5775 | 55.4% |
| sunday mirror | 0 | 0.7805 | 0.4955 | 16.7% |
| robustness | 2 | 1.0390 | 0.2942 | 39.4% |

DNQ cells 1038 and 1149 (robustness, mirror): 6 lots for 8 teams and 9 lots for 12 teams, whales bid ~200k. Sunday: ours net worth 3.20M vs best rival 2.12M; 353 of 1,260 sunday rows below 0.8.

### Experiment 1 · lot selection on a known map (kept)

- Cause: outpost choice. In traces (e.g. cell 81) v0 bid on the first lots offered and spent its two slots on low-value stores before the large-zone stores came up; rivals then took the best stores cheaply. Cost: about 2.0M credits per sunday match (sunday mean ours − best +1.07M in v0, +3.10M after the fix; units sold 156k → 252k).
- Rule: when the full map is known, compute the value of every lot still to come. Bid on a lot only if its value ≥ 0.9 × the value ranked `need × 3` among remaining lots (`select_rank` 3, `select_ratio` .9); while selective, an opening bid uses at most 50% of cash. Exempt last chance and urgent-unqualified. A store with no zones is worth 0 once the map is complete.
- Sunday: mean 1.3198 → 1.6540, P10 0.5775 → 1.0188, wins 55.4% → 91.1%, 0 DNQ; every field rose (mirror 0.78 → 1.23).
- Robustness: mean 1.0390 → 1.2611 but P10 0.2942 → 0.1661 and DNQ 2 → 3 (new: cell 1071, parallel auction: an open bid on one lot made the others "not first", so the gate skipped them). Fixed in experiment 3.

### Experiment 2 · refit R from unsold stock (kept, with caveat)

- Cause: under hidden k = 2 the model's reservation R = 3 × mean list price is too high; our price sat above the true R and the shop sold nothing all round. 25 qualified robustness rounds with zero sales in e1; k = 2 rows lost about 0.3M average.
- Rule: stock left on the shelf means sales = willing(price). If the model predicts more than sold + 1 per zone, refit R: from B·(1 − p/R) = sold when sold > 0, else step R 15% below min(R, price). Never below cost + 1.
- Sunday: identical to e1 (never triggers under default economics).
- Robustness: mean 1.2611 → 1.4473, P10 0.1661 → 0.7304, wins 63.9% → 73.7%; zero-sale qualified rounds 25 → 4; rounds below 0.3: 73 → 11. By (k, d): (2,1) +0.82 ratio, +193k; (2,2) +0.72, +413k; (4,2) 0; (4,1) −0.053, −767k.
- Caveat (found after): in (k=4, d=1) the model's d = 1.5 overestimates demand; the refit blames R instead of d and lowers price (cell 266, 1,800 ticks: revenue per unit 52.7 → 35.9, net worth 28.9M → 18.9M). The monopoly price is R/2 whatever d is, so lowering R is wrong there.

### Experiment 3 · DNQ exemption + build-price floor (kept)

- Causes: (a) cell 1071 DNQ from experiment 1, cost = whole round. (b) Price spiral: two followers building rating undercut each other toward cost; 41 of 695 sunday rows had revenue per unit < 35 (ratio 1.39 vs 1.66 for the rest).
- Rules: (a) the selection gate is off whenever we own no outpost and are urgent (was: only on the first lot). (b) rating-building price never goes more than 15% below the monopoly price (`build_floor` .15).
- Sunday vs e2: mean 1.6540 → 1.6538, P10 1.0188 → 1.0312, wins 91.1% → 91.5%, rows below 0.8 27 → 24; paired 189 better / 237 worse / 834 same; field moves ≤ 0.011 (hostile −0.011, mirror +0.005). Spiral cells: 382 0.73 → 1.09, 492 0.68 → 0.92, 500 0.73 → 1.13.
- Robustness vs e2: DNQ 3 → 2 (1071 qualifies again), mean 1.4473 → 1.4492, P10 0.7304 → 0.7353, wins 73.7% → 74.6%.
- Kept: the DNQ fix is a clear win; the floor is mean-neutral but lifts the sunday tail.

### Result (ours_v1 = e3)

| Slice | DNQ | Mean | P10 | Wins |
|---|---:|---:|---:|---:|
| sunday v0 → v1 | 0 → 0 | 1.3198 → 1.6538 | 0.5775 → 1.0312 | 55.4% → 91.5% |
| robustness v0 → v1 | 2 → 2 | 1.0390 → 1.4492 | 0.2942 → 0.7353 | 39.4% → 74.6% |

Saved as `sim/policies/versions/ours_v1.py`. Tests pass (`python3 -m unittest sim.test_ours`; `sim/maps.py` now also looks for `SpiceRush` in parent folders, which the nested copy needs).

### Next

1. Refit only R on zero sales; when sold > 0 fit d first (hold R, since price ≈ R/2 is independent of d) and lower R only when the fitted d falls below a plausible floor. Target: recover the −767k in (k=4, d=1) without losing k = 2.
2. On lots that pass the selection gate, bid at least the recent clearing price + 1 instead of high + 8% (cell 81: lost a monopoly store bidding 13 against 1,446).
3. Extreme scarcity DNQ (1038, 1149): still open.
