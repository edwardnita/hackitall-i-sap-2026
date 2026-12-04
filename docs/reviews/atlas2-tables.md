# Second atlas: tables

Written by `python -m sim.atlas2 report` at 2026-12-04 22:37, from 136728 matches and 71962 auction-only runs, 0 crashed units in 3 folder(s).

## Champion

`gdf4842fe51`: site_quantile=0.8097, second_quantile=0.9303, second_value_fraction=0.5572, qualify_lots_per_seeker=1.187, opening_bid=7, cap1=74898, cap2=76744, twin_discount=1.1803, bid_timing=snipe, reserve_factor=1.0215, duration_goal=64, chunk_count=4, buffer_ticks=0.7264, flow_deadband=0.0694, scarce_fraction=0.109, ladder=1, cash_reserve=0.0009, price_mult=0.9955, build_discount=0.1341, build_horizon=208.7143, harvest_ticks=33.3833, dump_ratio=0.6858, rating_value_ticks=119.2906, end_stop=4.

Chosen on the final stage from 21 candidates: fewest DNQ on known cases (0.0), then the smallest regret on its worst field type (hostile, 0.169), then the mean ratio. Skipped by the varied-cases guard: none.

Ranking by worst-field regret (top 8):

strategy | worst field | regret there | ratio mean (known)
---|---|---|---
gdf4842fe51 | hostile | 0.169 | 1.653
g134db20d2c | hostile | 0.188 | 1.634
g11adb8ebed | hostile | 0.188 | 1.634
g777d4ed727 | hostile | 0.188 | 1.634
gd9e959e441 | hostile | 0.196 | 1.633
g10c358abe6 | hostile | 0.202 | 1.630
edge_portfolio | hostile | 0.203 | 1.627
g92b1d7394f | hostile | 0.204 | 1.631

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
gdf4842fe51 | 101 | 0 | 1.03 | 100% | 100% | 1.887 | 1.358
gd9e959e441 | 101 | 0 | 1.04 | 100% | 100% | 1.883 | 1.324
g134db20d2c | 101 | 0 | 1.04 | 100% | 100% | 1.881 | 1.339
g11adb8ebed | 101 | 0 | 1.04 | 100% | 100% | 1.880 | 1.339
g777d4ed727 | 101 | 0 | 1.04 | 100% | 100% | 1.880 | 1.339
g10c358abe6 | 101 | 0 | 1.04 | 100% | 100% | 1.876 | 1.304

### weak (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gdf4842fe51 | 191 | 0 | 1.03 | 99% | 100% | 1.939 | 1.980
g92b1d7394f | 191 | 0 | 1.03 | 99% | 100% | 1.929 | 1.741
g134db20d2c | 191 | 0 | 1.03 | 99% | 100% | 1.927 | 1.841
g10c358abe6 | 191 | 0 | 1.03 | 99% | 100% | 1.926 | 1.694
g11adb8ebed | 191 | 0 | 1.03 | 99% | 100% | 1.926 | 1.841
g777d4ed727 | 191 | 0 | 1.03 | 99% | 100% | 1.926 | 1.841

### mirror (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
(no matches yet) | | | | | | |

### hostile (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gdf4842fe51 | 187 | 0 | 1.36 | 98% | 100% | 1.260 | 0.860
g11adb8ebed | 187 | 0 | 1.44 | 96% | 100% | 1.241 | 0.835
g134db20d2c | 187 | 0 | 1.44 | 96% | 100% | 1.241 | 0.835
g777d4ed727 | 187 | 0 | 1.44 | 96% | 100% | 1.241 | 0.835
gd9e959e441 | 187 | 0 | 1.43 | 97% | 100% | 1.232 | 0.837
g10c358abe6 | 187 | 0 | 1.48 | 96% | 100% | 1.227 | 0.829

### pressure (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gdf4842fe51 | 393 | 0 | 1.34 | 96% | 100% | 1.640 | 0.780
g6108f088f3 | 393 | 0 | 1.39 | 95% | 100% | 1.619 | 0.746
ge22c124bc5 | 393 | 0 | 1.42 | 95% | 100% | 1.619 | 0.721
g92b1d7394f | 393 | 0 | 1.37 | 95% | 100% | 1.618 | 0.743
gd9e959e441 | 393 | 0 | 1.41 | 95% | 100% | 1.617 | 0.745
g11adb8ebed | 393 | 0 | 1.36 | 96% | 100% | 1.616 | 0.761

### all known cases

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gdf4842fe51 | 872 | 0 | 1.24 | 98% | 100% | 1.653 | 0.909
g134db20d2c | 872 | 0 | 1.27 | 97% | 100% | 1.634 | 0.889
g11adb8ebed | 872 | 0 | 1.27 | 97% | 100% | 1.634 | 0.889
g777d4ed727 | 872 | 0 | 1.27 | 97% | 100% | 1.634 | 0.889
gd9e959e441 | 872 | 0 | 1.29 | 97% | 100% | 1.633 | 0.874
g92b1d7394f | 872 | 0 | 1.27 | 97% | 100% | 1.631 | 0.866

### all varied cases (guard)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g3805cc8384 | 296 | 0 | 2.44 | 88% | 92% | 1.558 | 0.416
g134db20d2c | 296 | 0 | 2.46 | 86% | 91% | 1.557 | 0.379
g92b1d7394f | 296 | 0 | 2.47 | 87% | 91% | 1.557 | 0.441
gd9e959e441 | 296 | 0 | 2.43 | 88% | 92% | 1.555 | 0.419
g11adb8ebed | 296 | 0 | 2.50 | 86% | 91% | 1.552 | 0.370
g777d4ed727 | 296 | 0 | 2.55 | 86% | 90% | 1.546 | 0.292

### robustness slice (8/12 teams, other lengths)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 945 | 6 | 2.27 | 82% | 95% | 1.299 | 0.371

## Invasion: one X among 19 copies of Y (capped ratio)

X \ Y | edge_portfolio | g11adb8ebed | g3805cc8384 | g4ba641db43 | g777d4ed727 | ours_v2
---|---|---|---|---|---|---|
edge_portfolio | 0.45 | 0.34 | 0.32 | 0.37 | 0.36 | 0.38
g11adb8ebed | 0.53 | 0.45 | 0.63 | 0.30 | 0.44 | 0.44
g3805cc8384 | 0.47 | 0.09 | 0.43 | 0.32 | 0.09 | 0.46
g4ba641db43 | 0.59 | 0.33 | 0.32 | 0.43 | 0.36 | 0.47
g777d4ed727 | 0.54 | 0.46 | 0.63 | 0.28 | 0.45 | 0.44
ours_v2 | 0.61 | 0.47 | 0.44 | 0.44 | 0.49 | 0.43

## Pressure map

### champion gdf4842fe51

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 1.74 (30) | 1.75 (68) | 1.85 (100) | 1.93 (72)
medium / medium | - | 2.00 (2) | 1.98 (6) | 2.00 (5)
medium / high | - | 2.00 (2) | 2.00 (1) | -
high / low | 1.64 (275) | 1.52 (258) | 1.59 (167) | 1.69 (65)
high / medium | 1.60 (9) | 1.23 (18) | 1.55 (14) | 1.03 (4)
high / high | - | 0.93 (3) | 1.12 (8) | 2.00 (1)
extreme / low | 1.15 (30) | 1.30 (32) | 1.31 (28) | 1.52 (15)
extreme / medium | 0.90 (1) | 1.18 (5) | 0.72 (5) | -
extreme / high | 1.17 (1) | 1.10 (3) | 1.32 (2) | -

### v2 house policy

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 1.78 (137) | 1.77 (268) | 1.84 (424) | 1.92 (288)
medium / medium | 2.00 (2) | 1.90 (21) | 1.85 (43) | 2.00 (12)
medium / high | - | 2.00 (4) | 2.00 (7) | 2.00 (1)
medium / extreme | - | 2.00 (1) | 2.00 (1) | -
high / low | 1.44 (2080) | 1.09 (2044) | 1.37 (1027) | 1.63 (353)
high / medium | 1.14 (68) | 1.01 (139) | 1.19 (85) | 1.15 (20)
high / high | 1.41 (14) | 0.74 (36) | 1.09 (23) | 2.00 (1)
high / extreme | 0.79 (4) | 0.68 (7) | 0.82 (2) | -
extreme / low | 1.01 (295) | 0.89 (498) | 1.15 (183) | 1.68 (97)
extreme / medium | 0.93 (27) | 0.81 (53) | 0.84 (25) | 1.03 (2)
extreme / high | 0.71 (10) | 0.74 (8) | 1.06 (6) | -
extreme / extreme | 0.59 (3) | 0.56 (3) | - | -

## Auction: value table and bid rule

Net worth fitted on 73193 full matches, checked on 16678 matches of unseen cases: R² 0.338 fitted, 0.29 unseen.

feature | credits of net worth per unit
---|---
1 | -442,468
no outpost | 730,292
outposts | 315,289
site customers /1000 | 6,840,732
shelf /1000 | 244,728
cash left /1000 | -1,878

**cap1** (323 auction-only cases): one cap for all, 93,000, loses 529,157 credits of predicted net worth per case against the best cap in hindsight (no cap loses 531,651). By the auction level met, the rule below loses 491,214.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 51 | 1,000 | 1,750 | 971,126
high | 230 | 58,000 | 26,000 | 419,804
extreme | 42 | 93,000 | 42,750 | 299,513

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 81 | 47,000 | 28,500 | 512,739
5 s | 79 | 48,000 | 18,000 | 584,507
10 s | 163 | 97,000 | 18,000 | 480,690

**cap2** (323 auction-only cases): one cap for all, 66,000, loses 235,804 credits of predicted net worth per case against the best cap in hindsight (no cap loses 241,585). By the auction level met, the rule below loses 206,023.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 51 | 2,000 | 4,500 | 543,335
high | 230 | 84,000 | 21,750 | 148,831
extreme | 42 | 66,000 | 29,000 | 109,627

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 81 | 61,000 | 20,000 | 210,108
5 s | 79 | 66,000 | 23,000 | 265,680
10 s | 163 | 84,000 | 21,000 | 229,867

Levels: low under 1,000, medium under 10,000, high under 30,000, extreme above (mean closing price). A bot reads the level from the first lots' closing prices.

## Coverage

dimension | covered | of | detail
---|---|---|---
field types | 6 | 6 | mixed 23230, blind 20272, weak 15716, mirror 14696, hostile 15872, pressure 46942
known settings share | 102791 | 136728 | 75% known, aim 75%
pressure cells planned | 64 | 64 | auction x drills x outposts, 4 levels each
pressure cells met | 57 | 64 | measured in the match, not set
auction pressure met | 4 | 4 | low 482, medium 21730, high 93941, extreme 20575
drills pressure met | 4 | 4 | low 125315, medium 8928, high 2098, extreme 387
outposts pressure met | 4 | 4 | low 45771, medium 48345, high 29104, extreme 13508
switch options and ranges | 489 | 492 | >= 10 matches each
auction-only cap1 steps | 101 | 101 | 0..100,000 by 1,000; 204 finer steps
auction-only cap2 steps | 101 | 101 | 0..100,000 by 1,000; 165 finer steps
map families | 12 | 12 | 
robustness slice | 13987 | 136728 | 8/12 teams, other lengths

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
192-168-1-128-8zkx | 109617
m-3a05cd29 | 9405
vlads-macbook-pro-local-659g | 17706
