# Second atlas: tables

Written by `python -m sim.atlas2 report` at 2026-12-04 19:35, from 1308 matches and 862 auction-only runs, 0 crashed units in 1 folder(s).

## Champion

`g5e3b26394a`: the v2 house policy.

Chosen on the race (no final stage yet) from 3 candidates: fewest DNQ on known cases (0.0), then the smallest regret on its worst field type (mirror, 0.141), then the mean ratio. Skipped by the varied-cases guard: none.

Ranking by worst-field regret (top 8):

strategy | worst field | regret there | ratio mean (known)
---|---|---|---
g5e3b26394a (v2) | mirror | 0.141 | 1.287
gc725093d25 | mirror | 0.172 | 1.339
ga8d083ab0d | hostile | 0.484 | 1.306

Genomes above, as changes from the v2 house policy:

- `g5e3b26394a`: the v2 house policy
- `gc725093d25`: second_quantile=0.9, twin_discount=1.0, ladder=1
- `ga8d083ab0d`: site_quantile=0.6243, second_quantile=0.9445, second_value_fraction=0.8083, qualify_lots_per_seeker=1.5206, opening_bid=196, cap1=55308, cap2=96895, twin_discount=0.0477, reserve_factor=1.173, duration_goal=8, buffer_ticks=1.0665, flow_deadband=0.1299, scarce_fraction=0.1462, cash_reserve=0.011, price_mult=0.9914, build_discount=0.0245, build_horizon=125.8308, harvest_ticks=30.9158, dump_ratio=0.4397, rating_value_ticks=83.1741, end_stop=1, horizon_prior=300

## Top strategies per field type

### mixed (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
ga8d083ab0d | 14 | 0 | 1.86 | 100% | 100% | 0.912 | 0.509
gc725093d25 | 16 | 0 | 2.06 | 94% | 100% | 0.909 | 0.669
g5e3b26394a (v2) | 16 | 0 | 2.25 | 94% | 100% | 0.834 | 0.577
g7d04d533df | 8 | 0 | 2.50 | 88% | 100% | 0.582 | 0.328

### blind (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g3a0bd62313 | 8 | 0 | 1.00 | 100% | 100% | 2.000 | 2.000
g6099153d46 | 10 | 0 | 1.00 | 100% | 100% | 2.000 | 2.000
gb2ca0d4a9c | 8 | 0 | 1.00 | 100% | 100% | 2.000 | 2.000
gbc169767fd | 8 | 0 | 1.00 | 100% | 100% | 2.000 | 2.000
gc725093d25 | 14 | 0 | 1.07 | 100% | 100% | 1.921 | 2.000
g5e3b26394a (v2) | 14 | 0 | 1.07 | 100% | 100% | 1.919 | 2.000

### weak (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gc725093d25 | 8 | 0 | 1.00 | 100% | 100% | 1.937 | 1.496
g5e3b26394a (v2) | 8 | 0 | 1.00 | 100% | 100% | 1.799 | 1.018
ga8d083ab0d | 7 | 0 | 1.00 | 100% | 100% | 1.797 | 1.414

### mirror (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 17 | 1 | 3.76 | 47% | 94% | 0.680 | 0.326
ga8d083ab0d | 15 | 1 | 4.47 | 20% | 100% | 0.677 | 0.370
gc725093d25 | 17 | 1 | 4.06 | 41% | 94% | 0.648 | 0.306

### hostile (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gc725093d25 | 6 | 0 | 1.50 | 100% | 100% | 1.153 | 0.847
g5e3b26394a (v2) | 6 | 0 | 1.33 | 100% | 100% | 1.111 | 0.846
gf6089e2632 | 3 | 0 | 1.33 | 100% | 100% | 1.095 | 0.981
g68beaca547 | 3 | 0 | 1.33 | 100% | 100% | 1.089 | 0.986
g06bd2d6225 | 3 | 0 | 1.33 | 100% | 100% | 1.084 | 0.989
gb2ca0d4a9c | 4 | 0 | 1.25 | 100% | 100% | 1.071 | 0.971

### pressure (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gc725093d25 | 28 | 0 | 1.46 | 93% | 100% | 1.609 | 0.912
g5e3b26394a (v2) | 28 | 0 | 1.64 | 89% | 100% | 1.535 | 0.644
ga8d083ab0d | 26 | 0 | 1.81 | 85% | 100% | 1.510 | 0.712

### all known cases

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gc725093d25 | 89 | 1 | 1.97 | 85% | 99% | 1.347 | 0.519
ga8d083ab0d | 78 | 2 | 2.24 | 78% | 99% | 1.303 | 0.544
g5e3b26394a (v2) | 89 | 1 | 1.99 | 85% | 99% | 1.301 | 0.526

### all varied cases (guard)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
ga8d083ab0d | 26 | 0 | 3.08 | 69% | 92% | 1.084 | 0.370
gc725093d25 | 31 | 0 | 3.03 | 77% | 94% | 1.077 | 0.245
g5e3b26394a (v2) | 31 | 0 | 3.00 | 74% | 94% | 1.054 | 0.287

### robustness slice (8/12 teams, other lengths)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 12 | 1 | 1.83 | 83% | 100% | 1.465 | 0.478
gc725093d25 | 12 | 1 | 1.83 | 83% | 100% | 1.462 | 0.478
ga8d083ab0d | 11 | 2 | 2.73 | 73% | 91% | 1.420 | 0.294
gcb75dbefdb | 6 | 1 | 2.00 | 83% | 100% | 1.273 | 0.474
g1aaa651a2f | 6 | 1 | 2.00 | 83% | 100% | 1.266 | 0.474
g7d04d533df | 6 | 1 | 2.50 | 67% | 100% | 1.229 | 0.474

## Pressure map

### champion g5e3b26394a (v2)

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 2.00 (4) | 2.00 (2) | 1.63 (4) | 2.00 (3)
high / low | 1.40 (27) | 0.93 (32) | 1.25 (10) | 1.46 (3)
high / medium | - | 0.78 (3) | 2.00 (1) | -
high / high | 2.00 (1) | 0.61 (1) | - | -
extreme / low | 0.92 (4) | 0.92 (6) | 0.25 (2) | 2.00 (1)
extreme / medium | 1.10 (1) | 0.56 (2) | 1.23 (1) | -

### v2 house policy

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 2.00 (4) | 2.00 (2) | 1.63 (4) | 2.00 (3)
high / low | 1.40 (27) | 0.93 (32) | 1.25 (10) | 1.46 (3)
high / medium | - | 0.78 (3) | 2.00 (1) | -
high / high | 2.00 (1) | 0.61 (1) | - | -
extreme / low | 0.92 (4) | 0.92 (6) | 0.25 (2) | 2.00 (1)
extreme / medium | 1.10 (1) | 0.56 (2) | 1.23 (1) | -

## Auction: value table and bid rule

Net worth fitted on 647 full matches, checked on 235 matches of unseen cases: R² 0.490 fitted, 0.252 unseen.

feature | credits of net worth per unit
---|---
1 | -619,291
no outpost | 572,496
outposts | 668,776
site customers /1000 | 3,836,159
shelf /1000 | 134,800
cash left /1000 | 1,468

**cap1** (4 auction-only cases): one cap for all, 9,000, loses 180,778 credits of predicted net worth per case against the best cap in hindsight (no cap loses 269,672). By the auction level met, the rule below loses 180,044.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 2 | 9,000 | 9,000 | 355,683
high | 2 | 7,000 | 7,000 | 4,404

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 2 | 9,000 | 9,000 | 5,872
10 s | 2 | 250 | 7,000 | 206,099

**cap2** (4 auction-only cases): one cap for all, 500, loses 239,952 credits of predicted net worth per case against the best cap in hindsight (no cap loses 335,591). By the auction level met, the rule below loses 239,952.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 2 | 500 | 1,000 | 479,904
high | 2 | 250 | 250 | 0

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 2 | 500 | 500 | 0
10 s | 2 | 1,000 | 1,000 | 0

Levels: low under 1,000, medium under 10,000, high under 30,000, extreme above (mean closing price). A bot reads the level from the first lots' closing prices.

## Coverage

dimension | covered | of | detail
---|---|---|---
field types | 6 | 6 | mixed 283, blind 143, weak 117, mirror 256, hostile 118, pressure 391
known settings share | 973 | 1308 | 74% known, aim 75%
pressure cells planned | 30 | 64 | auction x drills x outposts, 4 levels each
pressure cells met | 23 | 64 | measured in the match, not set
auction pressure met | 4 | 4 | low 9, medium 190, high 894, extreme 215
drills pressure met | 3 | 4 | low 1235, medium 64, high 9, extreme 0
outposts pressure met | 4 | 4 | low 514, medium 504, high 203, extreme 87
switch options and ranges | 178 | 219 | >= 10 matches each
auction-only cap1 steps | 101 | 101 | 0..100,000 by 1,000; 27 finer steps
auction-only cap2 steps | 101 | 101 | 0..100,000 by 1,000; 6 finer steps
map families | 12 | 12 | 
robustness slice | 119 | 1308 | 8/12 teams, other lengths

Ranges split where neighbours disagreed:

- gen 1: second_quantile [0.5, 0.7] -> [[0.5, 0.6], [0.6, 0.7]]
- gen 1: second_quantile [0.7, 0.82] -> [[0.7, 0.76], [0.76, 0.82]]
- gen 1: twin_discount [0, 0.25] -> [[0, 0.125], [0.125, 0.25]]
- gen 1: twin_discount [0.25, 0.75] -> [[0.25, 0.5], [0.5, 0.75]]
- gen 1: reserve_factor [0.6, 0.9] -> [[0.6, 0.75], [0.75, 0.9]]
- gen 1: reserve_factor [0.9, 1.2] -> [[0.9, 1.05], [1.05, 1.2]]
- gen 1: reserve_factor [1.2, 1.6] -> [[1.2, 1.4], [1.4, 1.6]]
- gen 1: scarce_fraction [0.05, 0.1] -> [[0.05, 0.075], [0.075, 0.1]]
- gen 1: scarce_fraction [0.1, 0.16] -> [[0.1, 0.13], [0.13, 0.16]]
- gen 1: cash_reserve [0, 0.02] -> [[0, 0.01], [0.01, 0.02]]
- gen 1: cash_reserve [0.02, 0.1] -> [[0.02, 0.06], [0.06, 0.1]]
- gen 1: price_mult [0.9, 0.96] -> [[0.9, 0.93], [0.93, 0.96]]
- gen 1: price_mult [0.96, 1.0] -> [[0.96, 0.98], [0.98, 1.0]]
- gen 1: price_mult [1.0, 1.04] -> [[1.0, 1.02], [1.02, 1.04]]
- gen 1: build_horizon [60, 120] -> [[60, 84.8528], [84.8528, 120]]
- gen 1: build_horizon [120, 240] -> [[120, 169.7056], [169.7056, 240]]
- gen 1: build_horizon [240, 400] -> [[240, 309.8387], [309.8387, 400]]
- gen 1: harvest_ticks [10, 25] -> [[10, 15.8114], [15.8114, 25]]
- gen 1: harvest_ticks [25, 50] -> [[25, 35.3553], [35.3553, 50]]
- gen 1: harvest_ticks [50, 100] -> [[50, 70.7107], [70.7107, 100]]
- gen 1: rating_value_ticks [30, 70] -> [[30, 45.8258], [45.8258, 70]]
- gen 1: rating_value_ticks [70, 130] -> [[70, 95.3939], [95.3939, 130]]
- gen 1: end_stop [0, 2] -> [[0, 1], [1, 2]]
- gen 1: end_stop [2, 8] -> [[2, 5], [5, 8]]
- gen 2: site_quantile [0.5, 0.7] -> [[0.5, 0.6], [0.6, 0.7]]
- gen 2: site_quantile [0.7, 0.85] -> [[0.7, 0.775], [0.775, 0.85]]
- gen 2: site_quantile [0.85, 0.95] -> [[0.85, 0.9], [0.9, 0.95]]
- gen 2: second_quantile [0.6, 0.7] -> [[0.6, 0.65], [0.65, 0.7]]
- gen 2: second_quantile [0.7, 0.76] -> [[0.7, 0.73], [0.73, 0.76]]
- gen 2: second_quantile [0.76, 0.82] -> [[0.76, 0.79], [0.79, 0.82]]
- gen 2: second_quantile [0.82, 0.9] -> [[0.82, 0.86], [0.86, 0.9]]
- gen 2: second_value_fraction [0.2, 0.4] -> [[0.2, 0.3], [0.3, 0.4]]
- gen 2: second_value_fraction [0.4, 0.55] -> [[0.4, 0.475], [0.475, 0.55]]
- gen 2: second_value_fraction [0.55, 0.7] -> [[0.55, 0.625], [0.625, 0.7]]
- gen 2: second_value_fraction [0.7, 0.9] -> [[0.7, 0.8], [0.8, 0.9]]
- gen 2: qualify_lots_per_seeker [0.6, 0.9] -> [[0.6, 0.75], [0.75, 0.9]]
- gen 2: qualify_lots_per_seeker [0.9, 1.25] -> [[0.9, 1.075], [1.075, 1.25]]
- gen 2: qualify_lots_per_seeker [1.25, 1.65] -> [[1.25, 1.45], [1.45, 1.65]]
- gen 2: qualify_lots_per_seeker [1.65, 2.5] -> [[1.65, 2.075], [2.075, 2.5]]
- gen 2: opening_bid [1, 10] -> [[1, 3], [3, 10]]

## Matches per machine

machine | matches
---|---
m-3a05cd29 | 1308
