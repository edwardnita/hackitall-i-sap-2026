# Proven 2 and Fable hybrids

Plan 6 had 5,693 paired cases in the 11:30 snapshot. Fable gained 1.9% ± 1.9 percentage points in paired net worth and lost 0.20 ± 0.19 ranks. Its first-place rate led on the strongest tables, 46.7% to 17.4%, while Proven 2 led on distinct tables, 40.3% to 26.2%, and copy tables, 16.3% to 13.1%. On `three_zones_per_site`, Fable averaged rank 14.82 with zero wins. Proven 2 averaged 2.39 and won 43.8%. Plan 7 tests the two swaps separately because the baseline results leave the effects of auction, pricing and supply intertwined. [Archived plan 6 field report](field-tables-v6.md)

| Policy | Auction | Pricing | Supply |
| --- | --- | --- | --- |
| `hybrid_pricing` | Proven 2 site quantiles, twin discount, bid caps and qualification fallback | Fable's hidden-price estimates from public rating steps, then a tick-by-tick score for immediate profit and future rating share | Proven 2 order sizing, queues and supplier priority ladder, driven by Fable's target sell price |
| `hybrid_auction` | Fable's equal/dominant site valuation, value of waiting, cash reserve and late bid scaled to recent clearing prices | Proven 2 margin and rating rules, including stock-aware pricing and dump protection | Proven 2 order sizing, queues and supplier priority ladder |

Both use the relevant frozen settings from field genome `g4ba641db43` and the Proven 2 public duration-limit probe. `hybrid_pricing` scans each whole price when the valuation work fits its budget. Dense overlaps and wide ranges use a grid followed by a local search around the best stocked and target prices, with the same Fable score in both passes.

## Verification

Both no-argument policies pass `sim.field.admit.static_check`. Plan 7 preserves plan 6's three mixes and all 36 map quotas, for 11,880 paired cases. The owner promoted the staged `plan-v7.json` into the active plan. [Active plan](../../sim/field/plan.json)

The exhaustive pricing search hit the field's 45-second match limit on an 800-tick `hub_and_spokes` replay with four copies. The bounded search finished that replay in 28.9 seconds, with all four copies trading from two outposts. The auction variant finished its four-copy replay in 11.2 seconds. Both hybrids passed guarded admission with zero callback errors, and all four field unit tests passed.

The two-minute `sim.field run` with two low-priority workers used plan 7 in a temporary checkout. It recorded 14 matches, three complete paired cases, zero match failures and zero recorded callback errors. Both hybrids won the strongest-table case on `one_crowded_zone`. On the `rich_and_poor` copy table, the pricing hybrid placed first and the auction hybrid placed sixth. Both auction implementations reproduced their parent's auction timeline on four maps.

Guarded admission measured callback wall p99 and max of 7.25 and 10.3 ms for `hybrid_pricing`, and 3.47 and 6.8 ms for `hybrid_auction`.

The diagnostic benchmark covered 18 replays on eight maps with hidden rival prices and stock and 300–800 ticks. Sixteen replays kept the round length unannounced. Wall time includes simulator snapshot access and shared-server scheduling.

| Policy | Calls | Wall p99 / max | CPU p99 / max |
| --- | ---: | ---: | ---: |
| `hybrid_pricing` | 18,620 | 6.63 / 78.92 ms | 4.02 / 11.71 ms |
| `hybrid_auction` | 14,026 | 3.45 / 6.60 ms | 0.57 / 1.58 ms |

Trading alone had a wall-time p99 of 11.85 ms for `hybrid_pricing` and 3.59 ms for `hybrid_auction`. The latter took no outposts on `three_zones_per_site`, `equal_sites` or `one_shared_market` in the diagnostic field.
