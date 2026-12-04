# Second atlas: tables

Written by `python -m sim.atlas2 report` at 2026-12-04 21:06, from 72240 matches and 48807 auction-only runs, 0 crashed units in 3 folder(s).

## Champion

`g5e3b26394a`: the v2 house policy.

Chosen on the race (no final stage yet) from 1 candidates: fewest DNQ on known cases (0.0), then the smallest regret on its worst field type (-, 9.000), then the mean ratio. Skipped by the varied-cases guard: none.

Ranking by worst-field regret (top 8):

strategy | worst field | regret there | ratio mean (known)
---|---|---|---
g5e3b26394a (v2) | - | 9.000 | 1.320

Genomes above, as changes from the v2 house policy:

- `g5e3b26394a`: the v2 house policy

## Top strategies per field type

### mixed (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 907 | 1 | 2.13 | 97% | 99% | 0.877 | 0.533

### blind (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 587 | 0 | 1.17 | 98% | 99% | 1.831 | 1.175

### weak (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 393 | 0 | 1.12 | 98% | 100% | 1.853 | 1.337

### mirror (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 557 | 3 | 3.87 | 45% | 95% | 0.721 | 0.354

### hostile (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 414 | 0 | 1.90 | 90% | 100% | 1.086 | 0.655

### pressure (known settings)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 1196 | 0 | 1.54 | 93% | 100% | 1.583 | 0.627

### all known cases

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 4054 | 4 | 1.93 | 88% | 99% | 1.318 | 0.570

### all varied cases (guard)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 1396 | 0 | 2.74 | 83% | 93% | 1.234 | 0.314

### robustness slice (8/12 teams, other lengths)

strategy | matches | DNQ | mean rank | top 3 | top 7 | ratio mean | ratio P10
---|---|---|---|---|---|---|---
g5e3b26394a (v2) | 558 | 4 | 2.33 | 81% | 95% | 1.274 | 0.364

## Pressure map

### champion g5e3b26394a (v2)

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 1.75 (73) | 1.78 (131) | 1.88 (234) | 1.91 (155)
medium / medium | 2.00 (2) | 1.88 (17) | 1.82 (24) | 2.00 (6)
medium / high | - | 2.00 (1) | 1.99 (3) | 2.00 (1)
high / low | 1.44 (1234) | 1.05 (1243) | 1.31 (569) | 1.64 (202)
high / medium | 1.10 (42) | 0.95 (88) | 1.10 (48) | 1.28 (15)
high / high | 1.49 (9) | 0.71 (23) | 1.16 (15) | 2.00 (1)
high / extreme | 0.79 (4) | 0.62 (3) | 0.82 (2) | -
extreme / low | 1.02 (179) | 0.85 (322) | 1.08 (111) | 1.78 (48)
extreme / medium | 0.93 (19) | 0.78 (37) | 1.03 (13) | 0.74 (1)
extreme / high | 0.66 (8) | 0.60 (2) | 0.98 (3) | -
extreme / extreme | 0.50 (2) | 0.64 (2) | - | -

### v2 house policy

Mean capped ratio (matches) by the pressure met: rows auction / drills, columns outposts in our zones.

auction / drills | outposts low | outposts medium | outposts high | outposts extreme
---|---|---|---|---
medium / low | 1.75 (73) | 1.78 (131) | 1.88 (234) | 1.91 (155)
medium / medium | 2.00 (2) | 1.88 (17) | 1.82 (24) | 2.00 (6)
medium / high | - | 2.00 (1) | 1.99 (3) | 2.00 (1)
high / low | 1.44 (1234) | 1.05 (1243) | 1.31 (569) | 1.64 (202)
high / medium | 1.10 (42) | 0.95 (88) | 1.10 (48) | 1.28 (15)
high / high | 1.49 (9) | 0.71 (23) | 1.16 (15) | 2.00 (1)
high / extreme | 0.79 (4) | 0.62 (3) | 0.82 (2) | -
extreme / low | 1.02 (179) | 0.85 (322) | 1.08 (111) | 1.78 (48)
extreme / medium | 0.93 (19) | 0.78 (37) | 1.03 (13) | 0.74 (1)
extreme / high | 0.66 (8) | 0.60 (2) | 0.98 (3) | -
extreme / extreme | 0.50 (2) | 0.64 (2) | - | -

## Auction: value table and bid rule

Net worth fitted on 39142 full matches, checked on 9323 matches of unseen cases: R² 0.330 fitted, 0.324 unseen.

feature | credits of net worth per unit
---|---
1 | -630,997
no outpost | 603,535
outposts | 483,931
site customers /1000 | 6,512,870
shelf /1000 | 237,863
cash left /1000 | 1,275

**cap1** (219 auction-only cases): one cap for all, 58,000, loses 512,270 credits of predicted net worth per case against the best cap in hindsight (no cap loses 530,911). By the auction level met, the rule below loses 473,289.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 35 | 1,000 | 1,500 | 814,971
high | 155 | 58,000 | 18,000 | 416,241
extreme | 29 | 38,000 | 23,500 | 365,821

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 52 | 47,000 | 22,250 | 567,796
5 s | 56 | 58,000 | 18,000 | 578,899
10 s | 111 | 58,000 | 11,250 | 437,398

**cap2** (219 auction-only cases): one cap for all, 45,000, loses 263,457 credits of predicted net worth per case against the best cap in hindsight (no cap loses 268,219). By the auction level met, the rule below loses 210,838.

auction level (mean closing price) | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
medium | 35 | 2,000 | 500 | 433,714
high | 155 | 45,000 | 10,750 | 176,683
extreme | 29 | 39,000 | 16,000 | 124,404

lot length | cases | cap | median best cap in hindsight | loss vs hindsight
---|---|---|---|---
3 s | 52 | 45,000 | 5,500 | 275,201
5 s | 56 | 44,000 | 10,750 | 333,893
10 s | 111 | 36,000 | 9,750 | 219,500

Levels: low under 1,000, medium under 10,000, high under 30,000, extreme above (mean closing price). A bot reads the level from the first lots' closing prices.

## Coverage

dimension | covered | of | detail
---|---|---|---
field types | 6 | 6 | mixed 15891, blind 10341, weak 7325, mirror 9973, hostile 7364, pressure 21346
known settings share | 53811 | 72240 | 74% known, aim 75%
pressure cells planned | 64 | 64 | auction x drills x outposts, 4 levels each
pressure cells met | 51 | 64 | measured in the match, not set
auction pressure met | 4 | 4 | low 165, medium 9986, high 51624, extreme 10465
drills pressure met | 4 | 4 | low 66528, medium 4578, high 962, extreme 172
outposts pressure met | 4 | 4 | low 24734, medium 26183, high 14667, extreme 6656
switch options and ranges | 470 | 475 | >= 10 matches each
auction-only cap1 steps | 101 | 101 | 0..100,000 by 1,000; 180 finer steps
auction-only cap2 steps | 101 | 101 | 0..100,000 by 1,000; 126 finer steps
map families | 12 | 12 | 
robustness slice | 7402 | 72240 | 8/12 teams, other lengths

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
192-168-1-128-8zkx | 48528
m-3a05cd29 | 6006
vlads-macbook-pro-local-659g | 17706
