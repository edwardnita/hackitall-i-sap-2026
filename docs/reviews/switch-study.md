# Switch study

**Verdict. Build the challenger.** Keep the Proven 2 auction and use full Fable trading when the rule below fires. With the auction fixed, the switch gained **4.41 percentage points in first place** (95% CI +2.46 to +6.55) and **128,341 credits in mean net worth** (95% CI +93,699 to +169,026) over always-Proven 2.

## Machine holdout

The 11:44 Plan 6 archive contains 10,200 complete pairs and nine unpaired rows. I matched case IDs and checked map, rivals and seeds, with the focal bot at seat 1 in every row. Each feature vector comes from the Proven 2 auction. It uses public zone membership and population, lot counts and shelf sizes, supplier capacity and prices, anonymous buyer aggregates, clearing prices, own holdings and the fixed 2-second tick interval. The map family and seed regenerate the public supplier list for archived rows. The paired outcomes supply Fable-minus-Proven 2 gains in wins, net worth and rank. [Plan 6 archive](field-tables-v6.md) · [Study script](../../tools/switch_study.py)

I fit greedy trees capped at depths 1–3 with at least 100 training cases per leaf. Splits maximize the paired gain from choosing the better policy in each leaf, with either wins or net worth first and the other metric breaking ties. For each of four machine holdouts, inner machine holdouts chose the depth and objective by first-place gain, then net worth. The inner selection picked the wins objective at depth 3 on three folds and depth 2 on one. The 95% intervals resample paired seed blocks within machines and are conditional on these field machines.

| Whole-policy estimate | First | Top 3 | Top 7 | Mean net worth | Rounds without an outpost |
| --- | ---: | ---: | ---: | ---: | ---: |
| Always Proven 2 | 24.23% | 52.16% | 77.15% | 2,670,032 | 0 (0.00%) |
| Always Fable | 28.62% | 51.66% | 74.45% | 3,040,619 | 349 (3.42%) |
| Switch, nested selection | 38.19% | 68.47% | 88.76% | 3,342,119 | 45 (0.44%) |

The switch chose Fable in 5,065 cases. Its paired gain over Proven 2 was **+13.96 pp** in first place (95% CI +13.21 to +14.77) and **+672,087 credits** (95% CI +630,789 to +716,500). Mean rank improved by 1.62 places. The first-place gain ranged from +13.36 to +15.05 pp across machines.

| Split objective | Depth 1 | Depth 2 | Depth 3 |
| --- | ---: | ---: | ---: |
| Wins first | +10.38 pp / +471k | +13.54 pp / +660k | +14.06 pp / +682k |
| Net worth first | +8.99 pp / +596k | +13.32 pp / +694k | +13.38 pp / +707k |

Cells show held-out first-place and mean net-worth gains over Proven 2.

## Fixed-auction replay

The whole-policy result is an optimistic upper-bound estimate for transfer. It carries Fable’s auction purchases and spend into the result, and in `challenger_copies` it swaps three rival copies too. A trading-phase switch keeps those auction outcomes and rival policies fixed.

I sampled 180 held-out switch cases by hashing their case IDs and replayed both trading modes on each. Every lot buyer and price matched the recorded Proven 2 auction, and eight baseline spot checks reproduced all standings. Applying the sampled gains to the 49.66% of games selected for switching gives these projections over all held-out cases. The traders had the announced horizon used in Plan 6. [Hybrid pricing implementation](../../sim/policies/hybrid_pricing.py)

| Trading mode when the rule fires | First (gain, 95% CI) | Top 3 | Top 7 | Mean net worth (gain, 95% CI) | Rounds without an outpost |
| --- | ---: | ---: | ---: | ---: | ---: |
| Full Fable trading | 28.64% (+4.41 pp, +2.46 to +6.55) | 56.57% | 81.56% | 2,798,372 (+128,341, +93,699 to +169,026) | 0 |
| Fable pricing with Proven 2 supply | 25.88% (+1.66 pp, +0.28 to +3.22) | 54.36% | 79.91% | 2,741,979 (+71,948, +44,805 to +102,543) | 0 |

Full Fable trading retained about **32% of the projected first-place gain and 19% of the net-worth gain**. Pricing alone retained 12% and 11%, respectively.

## Rule for the challenger

These thresholds come from refitting the depth-3 wins tree on all pairs. `total_paid` sums the clearing prices, `own_total_shelf` sums capacity at our outposts, and `min_shelf` and `max_shelf` use every lot. For `own_shared_population`, sum each zone’s population times our fraction of its awarded outposts, then round to six decimals.

```python
if total_paid <= 777442:
    if own_shared_population <= 521.291666 or min_shelf <= 115:
        mode = "Fable trading"
    else:
        mode = "Proven 2"
elif own_total_shelf <= 767:
    if max_shelf > 412:
        mode = "Fable trading"
    else:
        mode = "Proven 2"
else:
    if own_shared_population <= 332.305555:
        mode = "Fable trading"
    else:
        mode = "Proven 2"
```

Reproduce with `nice -n 10 python3 -B tools/switch_study.py --replays 180`. The hybrid source tested is in `f6acb7f`.
