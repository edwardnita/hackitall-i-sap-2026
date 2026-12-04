# Second atlas: tables

Written by `python -m sim.atlas2 report` at 2026-12-04 21:36, from 93793 matches and 63549 auction-only runs, 0 crashed units in 3 folder(s).

## Champion

`g5e3b26394a`: the v2 house policy.

Chosen on the race (no final stage yet) from 1 candidates: fewest DNQ on known cases (0.0), then the smallest regret on its worst field type (-, 9.000), then the mean ratio. Skipped by the varied-cases guard: none.

Ranking by worst-field regret (top 8):

strategy | worst field | regret there | ratio mean (known)
---|---|---|---
g5e3b26394a (v2) | - | 9.000 | 1.317

Genomes above, as changes from the v2 house policy:

- `g5e3b26394a`: the v2 house policy

## Top strategies per field type

### mixed (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 1190 | 1 | 2.12 | 97% | 99% | 0.881 | 0.536

### blind (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 759 | 0 | 1.15 | 98% | 99% | 1.821 | 1.146

### weak (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 505 | 0 | 1.11 | 98% | 100% | 1.847 | 1.241

### mirror (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 728 | 3 | 3.93 | 44% | 95% | 0.718 | 0.361

### hostile (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 555 | 0 | 1.89 | 91% | 99% | 1.072 | 0.655

### pressure (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 1557 | 0 | 1.53 | 93% | 100% | 1.589 | 0.638

### all known cases

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 5294 | 4 | 1.94 | 88% | 99% | 1.314 | 0.575

### all varied cases (guard)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 1778 | 1 | 2.73 | 82% | 93% | 1.239 | 0.314

### robustness slice (8/12 teams, other lengths)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 726 | 5 | 2.33 | 81% | 96% | 1.264 | 0.358

## Pressure map

### champion g5e3b26394a (v2)

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 1.77 (92) | 1.77 (171) | 1.88 (297) | 1.92 (197)
medium / medium | 2.00 (2) | 1.89 (18) | 1.87 (32) | 2.00 (7)
medium / high | - | 2.00 (3) | 1.99 (4) | 2.00 (1)
medium / extreme | - | 2.00 (1) | - | -
high / low | 1.43 (1602) | 1.05 (1638) | 1.33 (745) | 1.63 (256)
high / medium | 1.12 (55) | 0.98 (111) | 1.13 (60) | 1.29 (17)
high / high | 1.35 (11) | 0.72 (28) | 1.09 (18) | 2.00 (1)
high / extreme | 0.79 (4) | 0.69 (5) | 0.82 (2) | -
extreme / low | 1.00 (243) | 0.86 (403) | 1.12 (147) | 1.72 (70)
extreme / medium | 0.96 (23) | 0.74 (44) | 0.93 (17) | 0.74 (1)
extreme / high | 0.71 (10) | 0.58 (3) | 0.98 (3) | -
extreme / extreme | 0.50 (2) | 0.64 (2) | - | -

### v2 house policy

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 1.77 (92) | 1.77 (171) | 1.88 (297) | 1.92 (197)
medium / medium | 2.00 (2) | 1.89 (18) | 1.87 (32) | 2.00 (7)
medium / high | - | 2.00 (3) | 1.99 (4) | 2.00 (1)
medium / extreme | - | 2.00 (1) | - | -
high / low | 1.43 (1602) | 1.05 (1638) | 1.33 (745) | 1.63 (256)
high / medium | 1.12 (55) | 0.98 (111) | 1.13 (60) | 1.29 (17)
high / high | 1.35 (11) | 0.72 (28) | 1.09 (18) | 2.00 (1)
high / extreme | 0.79 (4) | 0.69 (5) | 0.82 (2) | -
extreme / low | 1.00 (243) | 0.86 (403) | 1.12 (147) | 1.72 (70)
extreme / medium | 0.96 (23) | 0.74 (44) | 0.93 (17) | 0.74 (1)
extreme / high | 0.71 (10) | 0.58 (3) | 0.98 (3) | -
extreme / extreme | 0.50 (2) | 0.64 (2) | - | -

## Auction: value table and bid rule

Net worth fitted on 51222 full matches, checked on 12067 matches of unseen cases: R² 0.331 fitted, 0.311 unseen.

feature | credits of net worth per unit
---|---
1 | -718,213
no outpost | 655,817
outposts | 532,493
site customers /1000 | 6,447,614
shelf /1000 | 225,396
cash left /1000 | 1,624

**cap1** (285 auction-only cases): one cap for all, 58,000, loses 524,611 credits of predicted net worth per case against the best cap in hindsight (no cap loses 536,853). By the auction level met, the rule below loses 463,393.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 43 | 1,000 | 750 | 794,465
high | 204 | 58,000 | 18,500 | 415,143
extreme | 38 | 79,000 | 24,250 | 347,786

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 70 | 57,000 | 25,750 | 542,610
5 s | 72 | 55,000 | 18,000 | 630,284
10 s | 143 | 79,000 | 12,000 | 453,582

**cap2** (285 auction-only cases): one cap for all, 61,000, loses 264,535 credits of predicted net worth per case against the best cap in hindsight (no cap loses 274,459). By the auction level met, the rule below loses 216,567.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 43 | 2,000 | 500 | 486,839
high | 204 | 45,000 | 10,500 | 174,479
extreme | 38 | 61,000 | 17,750 | 136,678

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 70 | 45,000 | 10,750 | 229,192
5 s | 72 | 61,000 | 3,250 | 308,406
10 s | 143 | 32,000 | 9,750 | 247,041

Levels: low under 1,000, medium under 10,000, high under 30,000, extreme above (mean closing price). A bot reads the level from the first lots' closing prices.

## Coverage

dimension | covered | of | detail
---|---|---|---
field types | 6 | 6 | mixed 20803, blind 13387, weak 9262, mirror 13065, hostile 9615, pressure 27661
known settings share | 70280 | 93793 | 75% known, aim 75%
pressure cells planned | 64 | 64 | auction x drills x outposts, 4 levels each
pressure cells met | 51 | 64 | measured in the match, not set
auction pressure met | 4 | 4 | low 211, medium 12784, high 66983, extreme 13815
drills pressure met | 4 | 4 | low 86602, medium 5729, high 1247, extreme 215
outposts pressure met | 4 | 4 | low 31997, medium 34102, high 19178, extreme 8516
switch options and ranges | 486 | 490 | >= 10 matches each
auction-only cap1 steps | 101 | 101 | 0..100,000 by 1,000; 195 finer steps
auction-only cap2 steps | 101 | 101 | 0..100,000 by 1,000; 147 finer steps
map families | 12 | 12 | 
robustness slice | 9633 | 93793 | 8/12 teams, other lengths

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
192-168-1-128-8zkx | 68801
m-3a05cd29 | 7286
vlads-macbook-pro-local-659g | 17706
