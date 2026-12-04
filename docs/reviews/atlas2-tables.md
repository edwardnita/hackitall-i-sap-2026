# Second atlas: tables

Written by `python -m sim.atlas2 report` at 2026-12-04 20:35, from 44003 matches and 29831 auction-only runs, 0 crashed units in 3 folder(s).

## Champion

`g5e3b26394a`: the v2 house policy.

Chosen on the race (no final stage yet) from 1 candidates: fewest DNQ on known cases (0.0), then the smallest regret on its worst field type (-, 9.000), then the mean ratio. Skipped by the varied-cases guard: none.

Ranking by worst-field regret (top 8):

strategy | worst field | regret there | ratio mean (known)
---|---|---|---
g5e3b26394a (v2) | - | 9.000 | 1.316

Genomes above, as changes from the v2 house policy:

- `g5e3b26394a`: the v2 house policy

## Top strategies per field type

### mixed (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 578 | 1 | 2.13 | 97% | 99% | 0.871 | 0.537

### blind (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 371 | 0 | 1.22 | 98% | 99% | 1.827 | 1.149

### weak (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 228 | 0 | 1.11 | 98% | 100% | 1.866 | 1.379

### mirror (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 336 | 2 | 3.84 | 44% | 96% | 0.717 | 0.369

### hostile (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 241 | 0 | 1.86 | 90% | 100% | 1.106 | 0.665

### pressure (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 752 | 0 | 1.55 | 93% | 100% | 1.573 | 0.634

### all known cases

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 2506 | 3 | 1.93 | 88% | 99% | 1.316 | 0.573

### all varied cases (guard)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 847 | 0 | 2.65 | 82% | 94% | 1.236 | 0.314

### robustness slice (8/12 teams, other lengths)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 330 | 3 | 2.36 | 82% | 95% | 1.285 | 0.432

## Pressure map

### champion g5e3b26394a (v2)

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 1.73 (47) | 1.74 (73) | 1.87 (143) | 1.91 (104)
medium / medium | 2.00 (2) | 1.89 (12) | 1.85 (14) | 2.00 (4)
medium / high | - | 2.00 (1) | 1.99 (2) | -
high / low | 1.46 (761) | 1.04 (764) | 1.27 (363) | 1.64 (123)
high / medium | 1.12 (19) | 0.88 (53) | 1.14 (25) | 1.24 (9)
high / high | 1.49 (6) | 0.72 (15) | 1.14 (11) | 2.00 (1)
high / extreme | 1.33 (1) | 1.16 (1) | 0.00 (1) | -
extreme / low | 1.06 (107) | 0.85 (206) | 1.12 (70) | 1.80 (34)
extreme / medium | 0.92 (11) | 0.71 (19) | 1.07 (9) | -
extreme / high | 0.71 (5) | 0.60 (2) | 0.55 (2) | -
extreme / extreme | 0.57 (1) | 0.64 (2) | - | -

### v2 house policy

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 1.73 (47) | 1.74 (73) | 1.87 (143) | 1.91 (104)
medium / medium | 2.00 (2) | 1.89 (12) | 1.85 (14) | 2.00 (4)
medium / high | - | 2.00 (1) | 1.99 (2) | -
high / low | 1.46 (761) | 1.04 (764) | 1.27 (363) | 1.64 (123)
high / medium | 1.12 (19) | 0.88 (53) | 1.14 (25) | 1.24 (9)
high / high | 1.49 (6) | 0.72 (15) | 1.14 (11) | 2.00 (1)
high / extreme | 1.33 (1) | 1.16 (1) | 0.00 (1) | -
extreme / low | 1.06 (107) | 0.85 (206) | 1.12 (70) | 1.80 (34)
extreme / medium | 0.92 (11) | 0.71 (19) | 1.07 (9) | -
extreme / high | 0.71 (5) | 0.60 (2) | 0.55 (2) | -
extreme / extreme | 0.57 (1) | 0.64 (2) | - | -

## Auction: value table and bid rule

Net worth fitted on 23770 full matches, checked on 5923 matches of unseen cases: R² 0.335 fitted, 0.324 unseen.

feature | credits of net worth per unit
---|---
1 | -369,694
no outpost | 524,905
outposts | 331,734
site customers /1000 | 6,680,224
shelf /1000 | 270,827
cash left /1000 | -552

**cap1** (134 auction-only cases): one cap for all, 58,000, loses 445,291 credits of predicted net worth per case against the best cap in hindsight (no cap loses 462,904). By the auction level met, the rule below loses 406,809.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 23 | 1,000 | 2,000 | 825,084
high | 96 | 58,000 | 23,000 | 342,014
extreme | 15 | 38,000 | 23,500 | 180,144

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 31 | 37,000 | 23,250 | 491,369
5 s | 36 | 97,000 | 18,000 | 573,932
10 s | 67 | 100,000 | 17,750 | 320,695

**cap2** (134 auction-only cases): one cap for all, 49,000, loses 218,024 credits of predicted net worth per case against the best cap in hindsight (no cap loses 222,566). By the auction level met, the rule below loses 184,814.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 23 | 5,000 | 1,500 | 395,515
high | 96 | 49,000 | 21,000 | 146,672
extreme | 15 | 70,000 | 29,000 | 105,846

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 31 | 53,000 | 12,250 | 321,284
5 s | 36 | 71,000 | 26,000 | 266,093
10 s | 67 | 36,000 | 19,000 | 141,782

Levels: low under 1,000, medium under 10,000, high under 30,000, extreme above (mean closing price). A bot reads the level from the first lots' closing prices.

## Coverage

dimension | covered | of | detail
---|---|---|---
field types | 6 | 6 | mixed 9915, blind 6309, weak 4372, mirror 5926, hostile 4369, pressure 13112
known settings share | 32895 | 44003 | 75% known, aim 75%
pressure cells planned | 64 | 64 | auction x drills x outposts, 4 levels each
pressure cells met | 50 | 64 | measured in the match, not set
auction pressure met | 4 | 4 | low 101, medium 6078, high 31362, extreme 6462
drills pressure met | 4 | 4 | low 40782, medium 2536, high 609, extreme 76
outposts pressure met | 4 | 4 | low 15040, medium 16128, high 8803, extreme 4032
switch options and ranges | 453 | 458 | >= 10 matches each
auction-only cap1 steps | 101 | 101 | 0..100,000 by 1,000; 177 finer steps
auction-only cap2 steps | 101 | 101 | 0..100,000 by 1,000; 114 finer steps
map families | 12 | 12 | 
robustness slice | 4291 | 44003 | 8/12 teams, other lengths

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
192-168-1-128-8zkx | 28021
m-3a05cd29 | 4344
vlads-macbook-pro-local-659g | 11638
