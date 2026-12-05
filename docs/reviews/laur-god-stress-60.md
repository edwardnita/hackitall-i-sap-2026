# Laur God: adaptive stock reserve evaluation

## Test setup

The 60 maps in [`data/maps/laur_god_stress_60`](../../data/maps/laur_god_stress_60/) cover 12 families with five seeds each. Every before-and-after run reused the same maps and match seeds, with 500 playing ticks, sequential auctions, and 100,000 starting balance.

Two opponent fields were evaluated:

- **Strong house:** a fixed 19-bot roster containing blind Astra, blind Sol, deadline sniper, reputation buyer, ours v2, ours Atlas2, team x3, and hybrid pricing.
- **Mixed:** nine copies of Laur God and ten reference bots.

The baseline is the pushed bot with a 4% supply buffer at good ratings and stock-aware pricing. The candidate uses an 8% buffer while rating is below 4.0, returns to 4% at rating 4.0 or above, and keeps 12% while rating is below 2.5.

## Strong-house field

| Measure | Baseline | Adaptive buffer |
|---|---:|---:|
| Mean rank | 7.20 / 20 | **5.80 / 20** |
| Mean net worth | 2,153,337 | **2,460,924** |
| Top-three finishes | 5 / 60 | **13 / 60** |
| Mean units sold | 102,494 | **135,484** |
| Mean final rating | 3.531 | **4.552** |
| Mean auction spend | 86,156 | 86,156 |

The candidate ranked higher in 43 matches, tied in 17, and ranked lower in none. Net worth rose in 53, tied in 5, and fell in 2.

## Mixed field

| Measure | Baseline | Adaptive buffer |
|---|---:|---:|
| Mean rank | 5.02 / 20 | 5.07 / 20 |
| Mean net worth | 3,127,324 | 3,032,592 |
| Top-three finishes | 18 / 60 | **19 / 60** |
| Mean units sold | 144,490 | **162,086** |
| Mean final rating | 4.089 | **4.269** |
| Mean auction spend | 77,631 | 77,631 |

In this field, the adaptive buffer sold more units and gained one podium, but net worth fell. Across both equally sized fields, the adaptive version improved mean rank from 6.11 to 5.43, mean net worth from 2,640,331 to 2,746,758, and podiums from 23 to 32.

## Tuning and final validation

The fixed 8% variant improved the strong-house results but lost net worth in the mixed field. Returning to a 4% buffer at rating 4.0 or above recovered some of that mixed-field score while retaining nearly all of the strong-house gains. A 10% buffer earned a slightly better strong-house mean rank but fewer podiums and lower net worth, so the adaptive 8%/4% rule was selected.

The final bot also completed `team_match --rivals mixed --map varied --matches 8`: mean rank 5.9 / 20, three top-three finishes, and a slowest measured decision of 1.28 ms. The wrapper's `house` option still cannot start because its field plan references a missing `consensus` entry; the two 60-match field evaluations above ran directly with fixed rosters.
