# Proven 2 to Fable switch

`switch_fable` keeps genome `g4ba641db43` for the auction and applies the published depth-3 rule once on the first PLAYING view with complete awarded memberships. The single-file policy embeds the frozen traders for admission. Fable starts from the settled ownership and the current private inventory, balance and contracts. Its opening horizon prior is 500 ticks when the server omits the round length. Run `./run.sh --config config/switch_fable.toml` for the live bot and `sim/field/plan-v8.json` for the three-policy field run. [Switch study](switch-study.md)

## Live inputs

| Feature | Source |
| --- | --- |
| `total_paid` | Exact clearing totals are unavailable to policy callbacks. The adapter retains CLOSE events internally and FALLBACK can hide the actual closing price. The policy takes known auction balances for teams whose outpost count is unchanged and its own cash less revenue. For remaining teams it estimates auction cash as public transition score less trading revenue, bounded by the last known auction balance. Contract penalties, delivery and stock valuation can affect this estimate. |
| `own_total_shelf`, `min_shelf`, `max_shelf` | Public `/stores/{id}` capacities, joined to final `/game/state` ownership for the own sum and taken across every lot for the extrema. |
| `own_shared_population` | Public population and zone membership from the map, lot snapshots or the first committed zone-stats frame, weighted by our share of awarded outposts per zone and rounded to six decimals. |

[Live API](../API-AND-DATA.md) · [Adapter projection](../../bot/view.py) · [Policy](../../sim/policies/switch_fable.py)

## Verification

- **Fixed-auction replays.** Recovered the 11:44 Plan 6 archive and reused the study's 180 nested-selected cases. Added 180 deterministically sampled from the other cases, then weighted the two samples by their archive proportions. Rival policies and auction winners and prices were fixed, including three Proven 2 mirrors in the copycat mix. The replay used the study's announced horizons for comparability. The projected gain was **+3.87 percentage points in first place** (95% CI +1.93 to +6.09) and **+118,624 credits in mean net worth** (95% CI +82,643 to +157,568), with zero outpost-less rounds. Both study gains fall within these intervals. The other four features matched all 360 archived vectors. The spend proxy matched 96/360 exact totals and changed 5/360 mode choices compared with using exact totals. Eight baseline standings and eight switched Fable action streams matched their reference policies.
- **Field smoke.** Isolated Plan 8 copy, two workers for two minutes. Five complete cases, 15 matches, zero failures. Static admission and rule boundaries passed. Guarded callback p99/max was 7.31/12.4 ms over 1,224 calls. A geometry-free transition fixture matched its checkpoint-resumed trader. All 74 existing unit tests passed.
- **Live adapter.** Isolated 60-tick kit servlet over local pipes, hidden rival prices and stock, unannounced horizon. The fixture used a 100-capacity lot to exercise the Fable branch. The switch fired at the first policy tick (tick 2). It won two outposts, signed 53 contracts and earned 332,808 credits in revenue. The adapter learned the six-tick duration cap from one rejection. Live callback wall time was 6.26/20.10 ms p99/max over 218 calls. Auction decisions were 0.54/0.54 ms over 19 calls and trading decisions were 20.10/20.10 ms over 52 calls.
