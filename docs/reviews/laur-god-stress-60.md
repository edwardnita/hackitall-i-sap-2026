# Laur God: 60-map stress evaluation

## Test setup

The 60 maps are in [`data/maps/laur_god_stress_60`](../../data/maps/laur_god_stress_60/). They cover 12 map families with five seeds each: `default_like`, `scarce_supply`, `abundant_supply`, `few_big_zones`, `many_small_zones`, `high_overlap`, `no_overlap`, `cheap_vs_expensive_suppliers`, `tiny_shelves`, `huge_shelves`, `few_outposts`, and `one_supplier`.

Each match had 500 playing ticks, sequential auctions, two outposts per team where the map family allowed it, and 100,000 starting balance. Laur God played against the same 19-bot house field on both runs. Every updated match reused its baseline map and match seed.

## Overall results

| Measure | Before stock-aware pricing | Updated |
|---|---:|---:|
| Mean rank | 7.42 / 20 | **7.20 / 20** |
| Mean net worth | 2,092,384 | **2,153,337** |
| Top-three finishes | 5 / 60 | 5 / 60 |
| Mean units sold | 101,597 | **102,494** |
| Mean final rating | 3.469 | **3.531** |
| Mean auction spend | 86,156 | 86,156 |

The updated bot ranked higher in 14 matches, tied in 44, and ranked lower in 2. Net worth increased in 52 matches and decreased in 8. Average net worth rose 2.9%; the number of podium finishes stayed the same.

## Results by map family

| Map family | Mean rank before → after | Mean net worth before → after | Top-three finishes before → after |
|---|---:|---:|---:|
| Abundant supply | 9.20 → **9.00** | 1,792,770 → **1,818,673** | 0 → 0 |
| Cheap vs. expensive suppliers | 5.60 → **5.00** | 3,462,645 → **3,597,800** | 1 → 1 |
| Default-like | 8.20 → **8.00** | 1,685,729 → **1,725,119** | 0 → 0 |
| Few big zones | 8.00 → **7.80** | 1,881,136 → **1,933,060** | 0 → 0 |
| Few outposts | 2.40 → 2.40 | 3,445,456 → **3,585,847** | 4 → 4 |
| High overlap | 6.40 → 6.40 | 2,141,013 → **2,184,728** | 0 → 0 |
| Huge shelves | 7.60 → **7.40** | 1,881,452 → **1,929,244** | 0 → 0 |
| Many small zones | 5.40 → **5.20** | 2,194,192 → **2,266,287** | 0 → 0 |
| No overlap | 10.20 → **10.00** | 1,623,602 → **1,654,891** | 0 → 0 |
| One supplier | 8.20 → **8.00** | 1,841,082 → **1,869,935** | 0 → 0 |
| Scarce supply | 6.40 → 6.40 | 1,773,977 → **1,827,781** | 0 → 0 |
| Tiny shelves | 11.40 → **10.80** | 1,385,553 → **1,446,682** | 0 → 0 |

## Strategy update

When a store's rating drops, the bot now raises its quote only if forecast demand exceeds available stock. It chooses the smallest price that brings demand to roughly 98% of available stock, which reduces overselling and supports rating recovery. Auction selection and bidding stayed the same.

The fill target was compared with 95% on the same 60 map and match seeds. The 98% variant had a better mean rank (7.20 vs. 7.27) and mean net worth (2,153,337 vs. 2,131,819), with the same five top-three results, so 98% is kept.

## Supplemental run

The repository's `team_match --rivals mixed --map varied --matches 8` run also completed: mean rank 5.8 / 20, three top-three finishes, and a slowest measured decision of 1.24 ms. The `house` option in that wrapper could not start because its field plan references a missing `consensus` entry; the 60-map comparison above ran directly with a fixed 19-bot house field instead.
