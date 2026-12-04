# Second atlas: tables

Written by `python -m sim.atlas2 report` at 2026-12-04 22:52, from 147943 matches and 72197 auction-only runs, 0 crashed units in 3 folder(s).

## Champion

`gdf4842fe51`: site_quantile=0.8097, second_quantile=0.9303, second_value_fraction=0.5572, qualify_lots_per_seeker=1.187, opening_bid=7, cap1=74898, cap2=76744, twin_discount=1.1803, bid_timing=snipe, reserve_factor=1.0215, duration_goal=64, chunk_count=4, buffer_ticks=0.7264, flow_deadband=0.0694, scarce_fraction=0.109, ladder=1, cash_reserve=0.0009, price_mult=0.9955, build_discount=0.1341, build_horizon=208.7143, harvest_ticks=33.3833, dump_ratio=0.6858, rating_value_ticks=119.2906, end_stop=4.

Chosen on the final stage from 21 candidates: fewest DNQ on known cases (0.0), then the smallest regret on its worst field type (hostile, 0.178), then the mean ratio. Skipped by the varied-cases guard: none.

Ranking by worst-field regret (top 8):

strategy | worst field | regret there | ratio mean (known)
---|---|---|---
gdf4842fe51 | hostile | 0.178 | 1.648
g134db20d2c | hostile | 0.183 | 1.637
g11adb8ebed | hostile | 0.183 | 1.636
g777d4ed727 | hostile | 0.183 | 1.636
gd9e959e441 | hostile | 0.190 | 1.634
g10c358abe6 | hostile | 0.199 | 1.632
g92b1d7394f | hostile | 0.202 | 1.634
edge_portfolio | hostile | 0.207 | 1.625

Genomes above, as changes from the v2 house policy:

- `gdf4842fe51`: site_quantile=0.8097, second_quantile=0.9303, second_value_fraction=0.5572, qualify_lots_per_seeker=1.187, opening_bid=7, cap1=74898, cap2=76744, twin_discount=1.1803, bid_timing=snipe, reserve_factor=1.0215, duration_goal=64, chunk_count=4, buffer_ticks=0.7264, flow_deadband=0.0694, scarce_fraction=0.109, ladder=1, cash_reserve=0.0009, price_mult=0.9955, build_discount=0.1341, build_horizon=208.7143, harvest_ticks=33.3833, dump_ratio=0.6858, rating_value_ticks=119.2906, end_stop=4
- `g134db20d2c`: site_quantile=0.781, second_quantile=0.9265, second_value_fraction=0.5439, qualify_lots_per_seeker=1.1917, opening_bid=7, cap1=74692, cap2=75614, twin_discount=1.0744, reserve_factor=1.0116, opening_duration=3, duration_goal=64, chunk_count=4, buffer_ticks=0.7264, flow_deadband=0.0692, scarce_fraction=0.1193, ladder=1, cash_reserve=0.0035, price_mult=0.9982, build_discount=0.1351, build_horizon=204.8831, harvest_ticks=33.3833, dump_ratio=0.6858, rating_value_ticks=119.2906, end_stop=2
- `g11adb8ebed`: site_quantile=0.781, second_quantile=0.9265, second_value_fraction=0.5439, qualify_lots_per_seeker=1.1917, opening_bid=7, cap1=74692, cap2=75614, twin_discount=1.0744, bid_timing=snipe, reserve_factor=1.0116, opening_duration=3, duration_goal=64, chunk_count=4, buffer_ticks=0.7264, flow_deadband=0.0692, scarce_fraction=0.1193, ladder=1, cash_reserve=0.0035, price_mult=0.9982, build_discount=0.1351, build_horizon=204.8831, harvest_ticks=33.3833, dump_ratio=0.6858, rating_value_ticks=119.2906, end_stop=2
- `g777d4ed727`: site_quantile=0.781, second_quantile=0.9265, second_value_fraction=0.5439, qualify_lots_per_seeker=1.1917, opening_bid=7, twin_discount=1.0744, bid_timing=snipe, reserve_factor=1.0116, opening_duration=3, duration_goal=64, chunk_count=4, buffer_ticks=0.7264, flow_deadband=0.0692, scarce_fraction=0.1193, ladder=1, cash_reserve=0.0035, price_mult=0.9982, build_discount=0.1351, build_horizon=204.8831, harvest_ticks=33.3833, dump_ratio=0.6858, rating_value_ticks=119.2906, end_stop=2
- `gd9e959e441`: site_quantile=0.7744, second_quantile=0.9287, second_value_fraction=0.5398, qualify_lots_per_seeker=1.1957, opening_bid=4, cap1=73819, cap2=74729, twin_discount=1.2007, bid_timing=snipe, reserve_factor=1.0646, opening_duration=3, duration_goal=64, chunk_count=4, buffer_ticks=0.7583, flow_deadband=0.0696, scarce_fraction=0.1146, cash_reserve=0.0036, price_mult=0.9982, build_discount=0.1401, build_horizon=204.8831, harvest_ticks=33.5515, dump_ratio=0.696, rating_value_ticks=128.36, end_stop=3
- `g10c358abe6`: site_quantile=0.781, second_quantile=0.9265, second_value_fraction=0.5439, qualify_lots_per_seeker=1.1917, opening_bid=7, cap1=74692, cap2=75614, twin_discount=1.0744, bid_timing=snipe, reserve_factor=1.0116, opening_duration=3, chunk_count=4, buffer_ticks=0.7264, flow_deadband=0.0692, scarce_fraction=0.1193, ladder=1, cash_reserve=0.0035, price_mult=0.9982, build_discount=0.1351, build_horizon=204.8831, harvest_ticks=33.3833, dump_ratio=0.6858, rating_value_ticks=119.2906, end_stop=2
- `g92b1d7394f`: site_quantile=0.781, second_quantile=0.9265, second_value_fraction=0.5439, qualify_lots_per_seeker=1.1917, opening_bid=7, cap1=74692, cap2=75614, twin_discount=1.0744, bid_timing=snipe, reserve_factor=1.0116, opening_duration=3, duration_goal=64, chunk_count=4, buffer_ticks=0.7264, flow_deadband=0.0692, scarce_fraction=0.1193, cash_reserve=0.0035, price_mult=0.9982, build_discount=0.1351, build_horizon=204.8831, harvest_ticks=33.3833, dump_ratio=0.6858, rating_value_ticks=119.2906, end_stop=2

## Top strategies per field type

### mixed (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
(no matches yet) | | | | | | |

### blind (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gdf4842fe51 | 137 | 0 | 1.02 | 100% | 100% | 1.913 | 1.433
gd9e959e441 | 137 | 0 | 1.03 | 100% | 100% | 1.911 | 1.608
g134db20d2c | 137 | 0 | 1.03 | 100% | 100% | 1.910 | 1.627
g11adb8ebed | 137 | 0 | 1.03 | 100% | 100% | 1.909 | 1.548
g777d4ed727 | 137 | 0 | 1.03 | 100% | 100% | 1.909 | 1.548
g10c358abe6 | 137 | 0 | 1.03 | 100% | 100% | 1.906 | 1.475

### weak (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gdf4842fe51 | 262 | 0 | 1.02 | 100% | 100% | 1.927 | 1.815
g134db20d2c | 262 | 0 | 1.02 | 100% | 100% | 1.921 | 1.633
g11adb8ebed | 262 | 0 | 1.02 | 100% | 100% | 1.920 | 1.633
g777d4ed727 | 262 | 0 | 1.02 | 100% | 100% | 1.920 | 1.633
g92b1d7394f | 262 | 0 | 1.02 | 100% | 100% | 1.918 | 1.635
g10c358abe6 | 262 | 0 | 1.02 | 100% | 100% | 1.918 | 1.652

### mirror (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
(no matches yet) | | | | | | |

### hostile (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gdf4842fe51 | 262 | 0 | 1.36 | 98% | 100% | 1.273 | 0.855
g11adb8ebed | 262 | 0 | 1.43 | 97% | 100% | 1.268 | 0.832
g134db20d2c | 262 | 0 | 1.43 | 97% | 100% | 1.268 | 0.832
g777d4ed727 | 262 | 0 | 1.43 | 97% | 100% | 1.268 | 0.832
gd9e959e441 | 262 | 0 | 1.40 | 97% | 100% | 1.261 | 0.831
g10c358abe6 | 262 | 0 | 1.47 | 96% | 100% | 1.252 | 0.823

### pressure (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gdf4842fe51 | 536 | 0 | 1.40 | 95% | 100% | 1.627 | 0.737
g92b1d7394f | 536 | 0 | 1.40 | 95% | 100% | 1.615 | 0.743
ge22c124bc5 | 536 | 0 | 1.44 | 95% | 100% | 1.615 | 0.725
gd9e959e441 | 536 | 0 | 1.45 | 94% | 100% | 1.610 | 0.731
g11adb8ebed | 536 | 0 | 1.43 | 96% | 100% | 1.608 | 0.743
g134db20d2c | 536 | 0 | 1.43 | 96% | 100% | 1.608 | 0.743

### all known cases

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gdf4842fe51 | 1197 | 0 | 1.27 | 97% | 100% | 1.648 | 0.897
g134db20d2c | 1197 | 0 | 1.29 | 97% | 100% | 1.637 | 0.878
g11adb8ebed | 1197 | 0 | 1.29 | 97% | 100% | 1.636 | 0.878
g777d4ed727 | 1197 | 0 | 1.29 | 97% | 100% | 1.636 | 0.878
gd9e959e441 | 1197 | 0 | 1.30 | 97% | 100% | 1.634 | 0.862
g92b1d7394f | 1197 | 0 | 1.28 | 97% | 100% | 1.634 | 0.874

### all varied cases (guard)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g3805cc8384 | 401 | 0 | 2.41 | 88% | 93% | 1.542 | 0.413
g92b1d7394f | 401 | 0 | 2.48 | 87% | 92% | 1.537 | 0.426
g134db20d2c | 401 | 0 | 2.47 | 87% | 92% | 1.536 | 0.370
gd9e959e441 | 401 | 0 | 2.45 | 88% | 92% | 1.536 | 0.418
g10c358abe6 | 401 | 0 | 2.48 | 87% | 92% | 1.532 | 0.390
g11adb8ebed | 401 | 0 | 2.50 | 87% | 92% | 1.532 | 0.330

### robustness slice (8/12 teams, other lengths)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 983 | 6 | 2.23 | 83% | 95% | 1.314 | 0.401

## Invasion: one X among 19 copies of Y (capped ratio)

X \ Y | edge_portfolio | g11adb8ebed | g3805cc8384 | g4ba641db43 | g777d4ed727 | ours_v2
---|---|---|---|---|---|---|
edge_portfolio | 0.42 | 0.35 | 0.33 | 0.38 | 0.36 | 0.35
g11adb8ebed | 0.57 | 0.41 | 0.64 | 0.30 | 0.40 | 0.47
g3805cc8384 | 0.50 | 0.08 | 0.39 | 0.31 | 0.08 | 0.48
g4ba641db43 | 0.62 | 0.36 | 0.33 | 0.40 | 0.37 | 0.48
g777d4ed727 | 0.56 | 0.43 | 0.64 | 0.28 | 0.41 | 0.46
ours_v2 | 0.60 | 0.48 | 0.44 | 0.46 | 0.50 | 0.40

## Pressure map

### champion gdf4842fe51

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 1.62 (39) | 1.77 (80) | 1.84 (142) | 1.94 (93)
medium / medium | - | 2.00 (4) | 1.98 (8) | 2.00 (5)
medium / high | 2.00 (1) | 2.00 (2) | 2.00 (2) | -
high / low | 1.65 (355) | 1.54 (360) | 1.59 (229) | 1.70 (101)
high / medium | 1.53 (15) | 1.24 (20) | 1.53 (18) | 1.25 (7)
high / high | - | 0.93 (3) | 1.05 (10) | 2.00 (1)
high / extreme | - | 0.00 (1) | - | -
extreme / low | 1.14 (35) | 1.32 (50) | 1.26 (36) | 1.52 (21)
extreme / medium | 0.90 (1) | 1.08 (6) | 0.72 (5) | -
extreme / high | 1.59 (2) | 1.15 (4) | 1.04 (3) | -
extreme / extreme | - | - | 0.31 (1) | -

### v2 house policy

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 1.75 (143) | 1.78 (288) | 1.84 (453) | 1.92 (311)
medium / medium | 2.00 (2) | 1.91 (24) | 1.86 (44) | 2.00 (12)
medium / high | 2.00 (1) | 2.00 (4) | 2.00 (7) | 2.00 (2)
medium / extreme | - | 2.00 (1) | 2.00 (1) | -
high / low | 1.45 (2168) | 1.11 (2137) | 1.37 (1087) | 1.63 (391)
high / medium | 1.16 (74) | 1.02 (141) | 1.18 (93) | 1.13 (21)
high / high | 1.36 (15) | 0.74 (36) | 1.06 (24) | 2.00 (1)
high / extreme | 0.79 (4) | 0.68 (7) | 0.77 (3) | -
extreme / low | 1.01 (301) | 0.90 (519) | 1.14 (189) | 1.66 (104)
extreme / medium | 0.94 (28) | 0.81 (54) | 0.89 (26) | 1.03 (2)
extreme / high | 0.83 (11) | 0.75 (9) | 1.10 (7) | -
extreme / extreme | 0.59 (3) | 0.56 (3) | 0.47 (1) | -

## Auction: value table and bid rule

Net worth fitted on 78612 full matches, checked on 18085 matches of unseen cases: R² 0.341 fitted, 0.288 unseen.

feature | credits of net worth per unit
---|---
1 | -389,288
no outpost | 757,110
outposts | 261,551
site customers /1000 | 6,947,494
shelf /1000 | 249,648
cash left /1000 | -2,678

**cap1** (324 auction-only cases): one cap for all, 93,000, loses 527,914 credits of predicted net worth per case against the best cap in hindsight (no cap loses 530,293). By the auction level met, the rule below loses 492,831.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 51 | 1,000 | 1,750 | 993,988
high | 230 | 58,000 | 27,250 | 419,843
extreme | 43 | 93,000 | 42,500 | 288,840

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 81 | 47,000 | 28,500 | 518,631
5 s | 80 | 48,000 | 21,000 | 578,936
10 s | 163 | 97,000 | 18,000 | 481,973

**cap2** (324 auction-only cases): one cap for all, 66,000, loses 233,272 credits of predicted net worth per case against the best cap in hindsight (no cap loses 238,316). By the auction level met, the rule below loses 205,709.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 51 | 2,000 | 6,000 | 560,471
high | 230 | 84,000 | 22,000 | 145,770
extreme | 43 | 66,000 | 29,000 | 105,554

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 81 | 61,000 | 20,000 | 208,735
5 s | 80 | 66,000 | 26,000 | 260,301
10 s | 163 | 84,000 | 22,000 | 227,233

Levels: low under 1,000, medium under 10,000, high under 30,000, extreme above (mean closing price). A bot reads the level from the first lots' closing prices.

## Coverage

dimension | covered | of | detail
---|---|---|---
field types | 6 | 6 | mixed 23230, blind 22126, weak 17570, mirror 14696, hostile 17727, pressure 52594
known settings share | 111225 | 147943 | 75% known, aim 75%
pressure cells planned | 64 | 64 | auction x drills x outposts, 4 levels each
pressure cells met | 57 | 64 | measured in the match, not set
auction pressure met | 4 | 4 | low 560, medium 24195, high 100813, extreme 22375
drills pressure met | 4 | 4 | low 135323, medium 9812, high 2334, extreme 474
outposts pressure met | 4 | 4 | low 48854, medium 52225, high 31872, extreme 14992
switch options and ranges | 489 | 492 | >= 10 matches each
auction-only cap1 steps | 101 | 101 | 0..100,000 by 1,000; 204 finer steps
auction-only cap2 steps | 101 | 101 | 0..100,000 by 1,000; 165 finer steps
map families | 12 | 12 | 
robustness slice | 14966 | 147943 | 8/12 teams, other lengths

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
192-168-1-128-8zkx | 120400
m-3a05cd29 | 9837
vlads-macbook-pro-local-659g | 17706
