# Second atlas: tables

Written by `python -m sim.atlas2 report` at 2026-12-04 20:05, from 10207 matches and 6663 auction-only runs, 0 crashed units in 2 folder(s).

## Champion

`g5e3b26394a`: the v2 house policy.

Chosen on the race (no final stage yet) from 1 candidates: fewest DNQ on known cases (0.0), then the smallest regret on its worst field type (-, 9.000), then the mean ratio. Skipped by the varied-cases guard: none.

Ranking by worst-field regret (top 8):

strategy | worst field | regret there | ratio mean (known)
---|---|---|---
g5e3b26394a (v2) | - | 9.000 | 1.278

Genomes above, as changes from the v2 house policy:

- `g5e3b26394a`: the v2 house policy

## Top strategies per field type

### mixed (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 140 | 1 | 2.11 | 97% | 99% | 0.871 | 0.488

### blind (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 84 | 0 | 1.38 | 95% | 99% | 1.794 | 0.968

### weak (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 53 | 0 | 1.08 | 98% | 100% | 1.879 | 1.455

### mirror (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 101 | 1 | 3.72 | 43% | 98% | 0.719 | 0.417

### hostile (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 48 | 0 | 1.98 | 92% | 98% | 1.040 | 0.646

### pressure (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 185 | 0 | 1.60 | 92% | 100% | 1.551 | 0.640

### all known cases

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 611 | 2 | 2.02 | 86% | 99% | 1.279 | 0.556

### all varied cases (guard)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 195 | 0 | 2.71 | 83% | 94% | 1.211 | 0.418

### robustness slice (8/12 teams, other lengths)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 89 | 2 | 2.21 | 84% | 98% | 1.308 | 0.493

## Pressure map

### champion g5e3b26394a (v2)

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 1.88 (9) | 1.82 (11) | 1.81 (34) | 1.95 (18)
medium / medium | 2.00 (1) | 2.00 (5) | 1.78 (4) | 2.00 (2)
high / low | 1.41 (168) | 0.99 (190) | 1.29 (71) | 1.72 (33)
high / medium | 1.25 (7) | 0.73 (14) | 1.31 (6) | 0.89 (4)
high / high | 2.00 (1) | 0.73 (6) | 1.36 (4) | -
extreme / low | 1.20 (24) | 0.85 (59) | 0.94 (19) | 1.68 (12)
extreme / medium | 0.98 (2) | 0.72 (7) | 0.85 (2) | -
extreme / high | 0.81 (1) | 0.48 (1) | 0.73 (1) | -
extreme / extreme | - | 0.68 (1) | - | -

### v2 house policy

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 1.88 (9) | 1.82 (11) | 1.81 (34) | 1.95 (18)
medium / medium | 2.00 (1) | 2.00 (5) | 1.78 (4) | 2.00 (2)
high / low | 1.41 (168) | 0.99 (190) | 1.29 (71) | 1.72 (33)
high / medium | 1.25 (7) | 0.73 (14) | 1.31 (6) | 0.89 (4)
high / high | 2.00 (1) | 0.73 (6) | 1.36 (4) | -
extreme / low | 1.20 (24) | 0.85 (59) | 0.94 (19) | 1.68 (12)
extreme / medium | 0.98 (2) | 0.72 (7) | 0.85 (2) | -
extreme / high | 0.81 (1) | 0.48 (1) | 0.73 (1) | -
extreme / extreme | - | 0.68 (1) | - | -

## Auction: value table and bid rule

Net worth fitted on 5487 full matches, checked on 1400 matches of unseen cases: R² 0.323 fitted, 0.379 unseen.

feature | credits of net worth per unit
---|---
1 | -10,995
no outpost | 225,103
outposts | -8,529
site customers /1000 | 7,012,465
shelf /1000 | 273,687
cash left /1000 | -1,141

**cap1** (30 auction-only cases): one cap for all, 57,000, loses 336,254 credits of predicted net worth per case against the best cap in hindsight (no cap loses 421,404). By the auction level met, the rule below loses 293,807.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 7 | 2,000 | 7,750 | 705,548
high | 21 | 57,000 | 22,000 | 184,542
extreme | 2 | 1,000 | 250 | 0

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 10 | 55,000 | 18,250 | 357,499
5 s | 4 | 1,000 | 250 | 697,797
10 s | 16 | 57,000 | 21,250 | 192,954

**cap2** (30 auction-only cases): one cap for all, 37,000, loses 351,182 credits of predicted net worth per case against the best cap in hindsight (no cap loses 352,038). By the auction level met, the rule below loses 213,965.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 7 | 6,000 | 500 | 489,093
high | 21 | 37,000 | 29,000 | 142,633
extreme | 2 | 29,000 | 29,000 | 0

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 10 | 1,000 | 11,000 | 509,221
5 s | 4 | 6,000 | 29,000 | 413,418
10 s | 16 | 37,000 | 29,000 | 54,562

Levels: low under 1,000, medium under 10,000, high under 30,000, extreme above (mean closing price). A bot reads the level from the first lots' closing prices.

## Coverage

dimension | covered | of | detail
---|---|---|---
field types | 6 | 6 | mixed 2326, blind 1232, weak 1002, mirror 1673, hostile 997, pressure 2977
known settings share | 7742 | 10207 | 76% known, aim 75%
pressure cells planned | 61 | 64 | auction x drills x outposts, 4 levels each
pressure cells met | 43 | 64 | measured in the match, not set
auction pressure met | 4 | 4 | low 36, medium 1264, high 7203, extreme 1704
drills pressure met | 4 | 4 | low 9287, medium 748, high 154, extreme 18
outposts pressure met | 4 | 4 | low 3394, medium 3958, high 1874, extreme 981
switch options and ranges | 345 | 359 | >= 10 matches each
auction-only cap1 steps | 101 | 101 | 0..100,000 by 1,000; 135 finer steps
auction-only cap2 steps | 101 | 101 | 0..100,000 by 1,000; 75 finer steps
map families | 12 | 12 | 
robustness slice | 1128 | 10207 | 8/12 teams, other lengths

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
192-168-1-128-8zkx | 7634
m-3a05cd29 | 2573
