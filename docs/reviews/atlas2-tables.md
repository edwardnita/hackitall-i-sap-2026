# Second atlas: tables

Written by `python -m sim.atlas2 report` at 2026-12-04 22:07, from 113148 matches and 71739 auction-only runs, 0 crashed units in 3 folder(s).

## Champion

`gdf4842fe51`: site_quantile=0.8097, second_quantile=0.9303, second_value_fraction=0.5572, qualify_lots_per_seeker=1.187, opening_bid=7, cap1=74898, cap2=76744, twin_discount=1.1803, bid_timing=snipe, reserve_factor=1.0215, duration_goal=64, chunk_count=4, buffer_ticks=0.7264, flow_deadband=0.0694, scarce_fraction=0.109, ladder=1, cash_reserve=0.0009, price_mult=0.9955, build_discount=0.1341, build_horizon=208.7143, harvest_ticks=33.3833, dump_ratio=0.6858, rating_value_ticks=119.2906, end_stop=4.

Chosen on the final stage from 21 candidates: fewest DNQ on known cases (0.0), then the smallest regret on its worst field type (pressure, 0.143), then the mean ratio. Skipped by the varied-cases guard: none.

Ranking by worst-field regret (top 8):

strategy | worst field | regret there | ratio mean (known)
---|---|---|---
gdf4842fe51 | pressure | 0.143 | 1.652
gd9e959e441 | hostile | 0.162 | 1.635
edge_portfolio | hostile | 0.176 | 1.628
g11adb8ebed | hostile | 0.180 | 1.628
g134db20d2c | hostile | 0.180 | 1.628
g777d4ed727 | hostile | 0.180 | 1.627
g92b1d7394f | hostile | 0.180 | 1.633
g618c32aca0 | hostile | 0.193 | 1.614

Genomes above, as changes from the v2 house policy:

- `gdf4842fe51`: site_quantile=0.8097, second_quantile=0.9303, second_value_fraction=0.5572, qualify_lots_per_seeker=1.187, opening_bid=7, cap1=74898, cap2=76744, twin_discount=1.1803, bid_timing=snipe, reserve_factor=1.0215, duration_goal=64, chunk_count=4, buffer_ticks=0.7264, flow_deadband=0.0694, scarce_fraction=0.109, ladder=1, cash_reserve=0.0009, price_mult=0.9955, build_discount=0.1341, build_horizon=208.7143, harvest_ticks=33.3833, dump_ratio=0.6858, rating_value_ticks=119.2906, end_stop=4
- `gd9e959e441`: site_quantile=0.7744, second_quantile=0.9287, second_value_fraction=0.5398, qualify_lots_per_seeker=1.1957, opening_bid=4, cap1=73819, cap2=74729, twin_discount=1.2007, bid_timing=snipe, reserve_factor=1.0646, opening_duration=3, duration_goal=64, chunk_count=4, buffer_ticks=0.7583, flow_deadband=0.0696, scarce_fraction=0.1146, cash_reserve=0.0036, price_mult=0.9982, build_discount=0.1401, build_horizon=204.8831, harvest_ticks=33.5515, dump_ratio=0.696, rating_value_ticks=128.36, end_stop=3
- `g11adb8ebed`: site_quantile=0.781, second_quantile=0.9265, second_value_fraction=0.5439, qualify_lots_per_seeker=1.1917, opening_bid=7, cap1=74692, cap2=75614, twin_discount=1.0744, bid_timing=snipe, reserve_factor=1.0116, opening_duration=3, duration_goal=64, chunk_count=4, buffer_ticks=0.7264, flow_deadband=0.0692, scarce_fraction=0.1193, ladder=1, cash_reserve=0.0035, price_mult=0.9982, build_discount=0.1351, build_horizon=204.8831, harvest_ticks=33.3833, dump_ratio=0.6858, rating_value_ticks=119.2906, end_stop=2
- `g134db20d2c`: site_quantile=0.781, second_quantile=0.9265, second_value_fraction=0.5439, qualify_lots_per_seeker=1.1917, opening_bid=7, cap1=74692, cap2=75614, twin_discount=1.0744, reserve_factor=1.0116, opening_duration=3, duration_goal=64, chunk_count=4, buffer_ticks=0.7264, flow_deadband=0.0692, scarce_fraction=0.1193, ladder=1, cash_reserve=0.0035, price_mult=0.9982, build_discount=0.1351, build_horizon=204.8831, harvest_ticks=33.3833, dump_ratio=0.6858, rating_value_ticks=119.2906, end_stop=2
- `g777d4ed727`: site_quantile=0.781, second_quantile=0.9265, second_value_fraction=0.5439, qualify_lots_per_seeker=1.1917, opening_bid=7, twin_discount=1.0744, bid_timing=snipe, reserve_factor=1.0116, opening_duration=3, duration_goal=64, chunk_count=4, buffer_ticks=0.7264, flow_deadband=0.0692, scarce_fraction=0.1193, ladder=1, cash_reserve=0.0035, price_mult=0.9982, build_discount=0.1351, build_horizon=204.8831, harvest_ticks=33.3833, dump_ratio=0.6858, rating_value_ticks=119.2906, end_stop=2
- `g92b1d7394f`: site_quantile=0.781, second_quantile=0.9265, second_value_fraction=0.5439, qualify_lots_per_seeker=1.1917, opening_bid=7, cap1=74692, cap2=75614, twin_discount=1.0744, bid_timing=snipe, reserve_factor=1.0116, opening_duration=3, duration_goal=64, chunk_count=4, buffer_ticks=0.7264, flow_deadband=0.0692, scarce_fraction=0.1193, cash_reserve=0.0035, price_mult=0.9982, build_discount=0.1351, build_horizon=204.8831, harvest_ticks=33.3833, dump_ratio=0.6858, rating_value_ticks=119.2906, end_stop=2
- `g618c32aca0`: site_quantile=0.7636, second_quantile=0.8948, second_value_fraction=0.5104, qualify_lots_per_seeker=1.2155, cap1=97576, cap2=94058, twin_discount=0.9805, bid_timing=snipe, reserve_factor=0.9591, opening_duration=3, duration_goal=64, chunk_count=4, buffer_ticks=0.2423, flow_deadband=0.0553, scarce_fraction=0.1259, ladder=1, cash_reserve=0.0391, price_mult=1.0008, build_discount=0.1181, build_horizon=175.2826, harvest_ticks=38.3809, dump_ratio=0.55, rating_value_ticks=101.4369, end_stop=1, horizon_prior=300

## Top strategies per field type

### mixed (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
(no matches yet) | | | | | | |

### blind (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
ge22c124bc5 | 24 | 0 | 1.00 | 100% | 100% | 1.943 | 2.000
g4ba641db43 | 24 | 0 | 1.00 | 100% | 100% | 1.942 | 2.000
g11adb8ebed | 24 | 0 | 1.00 | 100% | 100% | 1.942 | 2.000
g134db20d2c | 24 | 0 | 1.00 | 100% | 100% | 1.942 | 2.000
g777d4ed727 | 24 | 0 | 1.00 | 100% | 100% | 1.942 | 2.000
gdf4842fe51 | 24 | 0 | 1.00 | 100% | 100% | 1.942 | 2.000

### weak (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gdf4842fe51 | 47 | 0 | 1.00 | 100% | 100% | 1.968 | 2.000
g92b1d7394f | 47 | 0 | 1.00 | 100% | 100% | 1.956 | 2.000
gd9e959e441 | 47 | 0 | 1.00 | 100% | 100% | 1.952 | 1.784
g10c358abe6 | 47 | 0 | 1.00 | 100% | 100% | 1.950 | 1.749
g11adb8ebed | 47 | 0 | 1.00 | 100% | 100% | 1.948 | 1.717
g134db20d2c | 47 | 0 | 1.00 | 100% | 100% | 1.948 | 1.717

### mirror (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
(no matches yet) | | | | | | |

### hostile (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gdf4842fe51 | 45 | 0 | 1.36 | 100% | 100% | 1.233 | 0.797
gd9e959e441 | 45 | 0 | 1.38 | 98% | 100% | 1.199 | 0.790
edge_portfolio | 45 | 0 | 1.49 | 98% | 100% | 1.186 | 0.807
g11adb8ebed | 45 | 0 | 1.44 | 96% | 100% | 1.182 | 0.800
g134db20d2c | 45 | 0 | 1.44 | 96% | 100% | 1.182 | 0.800
g777d4ed727 | 45 | 0 | 1.44 | 96% | 100% | 1.182 | 0.800

### pressure (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
rival_best | 94 | 0 | 1.46 | 96% | 100% | 1.621 | 0.679
gdf4842fe51 | 94 | 0 | 1.31 | 99% | 100% | 1.621 | 0.791
ge22c124bc5 | 94 | 0 | 1.37 | 98% | 100% | 1.617 | 0.699
g92b1d7394f | 94 | 0 | 1.35 | 98% | 100% | 1.609 | 0.761
gd9e959e441 | 94 | 0 | 1.40 | 98% | 100% | 1.607 | 0.705
edge_portfolio | 94 | 0 | 1.44 | 95% | 100% | 1.607 | 0.803

### all known cases

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
gdf4842fe51 | 210 | 0 | 1.21 | 100% | 100% | 1.652 | 0.894
gd9e959e441 | 210 | 0 | 1.26 | 99% | 100% | 1.635 | 0.856
g92b1d7394f | 210 | 0 | 1.24 | 99% | 100% | 1.633 | 0.880
g11adb8ebed | 210 | 0 | 1.26 | 99% | 100% | 1.628 | 0.878
g134db20d2c | 210 | 0 | 1.26 | 99% | 100% | 1.628 | 0.878
edge_portfolio | 210 | 0 | 1.30 | 97% | 100% | 1.628 | 0.892

### all varied cases (guard)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g3805cc8384 | 69 | 0 | 2.58 | 84% | 91% | 1.533 | 0.214
g134db20d2c | 69 | 0 | 2.62 | 84% | 90% | 1.522 | 0.210
g92b1d7394f | 69 | 0 | 2.67 | 86% | 88% | 1.518 | 0.157
edge_refinance_portfolio | 69 | 0 | 2.39 | 87% | 90% | 1.504 | 0.175
gd9e959e441 | 69 | 0 | 2.62 | 86% | 90% | 1.504 | 0.194
g777d4ed727 | 69 | 0 | 2.96 | 81% | 87% | 1.500 | 0.115

### robustness slice (8/12 teams, other lengths)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 851 | 6 | 2.33 | 81% | 95% | 1.272 | 0.356

## Invasion: one X among 19 copies of Y (capped ratio)

X \ Y | edge_portfolio | g11adb8ebed | g3805cc8384 | g4ba641db43 | g777d4ed727 | ours_v2
---|---|---|---|---|---|---|
edge_portfolio | 0.39 | 0.33 | 0.30 | 0.37 | 0.35 | 0.37
g11adb8ebed | 0.49 | 0.42 | 0.65 | 0.42 | 0.41 | 0.50
g3805cc8384 | 0.46 | 0.14 | 0.41 | 0.41 | 0.14 | 0.52
g4ba641db43 | 0.59 | 0.34 | 0.33 | 0.43 | 0.40 | 0.57
g777d4ed727 | 0.49 | 0.43 | 0.65 | 0.33 | 0.41 | 0.53
ours_v2 | 0.51 | 0.44 | 0.42 | 0.46 | 0.50 | 0.39

## Pressure map

### champion gdf4842fe51

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 1.70 (6) | 1.51 (15) | 1.86 (31) | 1.95 (23)
medium / medium | - | 2.00 (1) | 1.85 (1) | 2.00 (2)
high / low | 1.67 (74) | 1.50 (79) | 1.59 (40) | 1.75 (11)
high / medium | 1.55 (2) | 1.17 (5) | 1.58 (4) | 2.00 (1)
high / high | - | 0.87 (2) | 1.11 (5) | 2.00 (1)
extreme / low | 0.95 (11) | 0.94 (6) | 1.16 (8) | 1.51 (7)
extreme / medium | 0.90 (1) | 0.65 (2) | 0.71 (2) | -
extreme / high | - | 0.95 (1) | - | -

### v2 house policy

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 1.81 (111) | 1.75 (212) | 1.86 (360) | 1.92 (243)
medium / medium | 2.00 (2) | 1.89 (19) | 1.88 (38) | 2.00 (9)
medium / high | - | 2.00 (3) | 2.00 (5) | 2.00 (1)
medium / extreme | - | 2.00 (1) | 2.00 (1) | -
high / low | 1.44 (1859) | 1.07 (1895) | 1.34 (899) | 1.63 (294)
high / medium | 1.11 (63) | 0.97 (124) | 1.16 (76) | 1.20 (19)
high / high | 1.41 (14) | 0.71 (34) | 1.06 (21) | 2.00 (1)
high / extreme | 0.79 (4) | 0.68 (7) | 0.82 (2) | -
extreme / low | 1.00 (272) | 0.87 (464) | 1.13 (168) | 1.67 (87)
extreme / medium | 0.92 (26) | 0.79 (50) | 0.92 (21) | 1.03 (2)
extreme / high | 0.71 (10) | 0.61 (6) | 0.91 (4) | -
extreme / extreme | 0.59 (3) | 0.56 (3) | - | -

## Auction: value table and bid rule

Net worth fitted on 61812 full matches, checked on 14158 matches of unseen cases: R² 0.340 fitted, 0.303 unseen.

feature | credits of net worth per unit
---|---
1 | -684,398
no outpost | 680,024
outposts | 480,816
site customers /1000 | 6,583,142
shelf /1000 | 239,710
cash left /1000 | 1,044

**cap1** (322 auction-only cases): one cap for all, 58,000, loses 541,075 credits of predicted net worth per case against the best cap in hindsight (no cap loses 547,919). By the auction level met, the rule below loses 493,482.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 50 | 1,000 | 1,000 | 884,769
high | 230 | 58,000 | 18,500 | 436,958
extreme | 42 | 83,000 | 25,250 | 337,200

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 81 | 47,000 | 25,500 | 509,402
5 s | 79 | 48,000 | 17,750 | 598,194
10 s | 162 | 85,000 | 12,250 | 491,120

**cap2** (322 auction-only cases): one cap for all, 66,000, loses 260,434 credits of predicted net worth per case against the best cap in hindsight (no cap loses 269,027). By the auction level met, the rule below loses 219,490.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 50 | 2,000 | 500 | 496,943
high | 230 | 76,000 | 10,750 | 175,486
extreme | 42 | 61,000 | 17,250 | 130,165

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 81 | 45,000 | 5,500 | 227,167
5 s | 79 | 66,000 | 4,500 | 294,952
10 s | 162 | 55,000 | 9,750 | 256,581

Levels: low under 1,000, medium under 10,000, high under 30,000, extreme above (mean closing price). A bot reads the level from the first lots' closing prices.

## Coverage

dimension | covered | of | detail
---|---|---|---
field types | 6 | 6 | mixed 23230, blind 16357, weak 11768, mirror 14696, hostile 11925, pressure 35172
known settings share | 85096 | 113148 | 75% known, aim 75%
pressure cells planned | 64 | 64 | auction x drills x outposts, 4 levels each
pressure cells met | 52 | 64 | measured in the match, not set
auction pressure met | 4 | 4 | low 293, medium 16323, high 79780, extreme 16752
drills pressure met | 4 | 4 | low 104077, medium 7080, high 1687, extreme 304
outposts pressure met | 4 | 4 | low 38180, medium 40686, high 23599, extreme 10683
switch options and ranges | 489 | 492 | >= 10 matches each
auction-only cap1 steps | 101 | 101 | 0..100,000 by 1,000; 204 finer steps
auction-only cap2 steps | 101 | 101 | 0..100,000 by 1,000; 165 finer steps
map families | 12 | 12 | 
robustness slice | 11618 | 113148 | 8/12 teams, other lengths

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
192-168-1-128-8zkx | 87029
m-3a05cd29 | 8413
vlads-macbook-pro-local-659g | 17706
