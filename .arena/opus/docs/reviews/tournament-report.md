# Rival tournament · The Spice Rush

Sol had the best mean rank in both 2,376-match grids. It averaged **5.53 of 20** in the mixed field and **7.28** against blind rivals alone. Astra was the stronger three-round competitor on the tested boards. It won **18 of 90 house-competitions** and qualified in all 90. Sol won six and carried a DNQ into eight. On scarce-supply boards, in 60 matched first-versus-last comparisons, the first mover gained **131,988 credits** on average.

The seven retained studies contain **6,082 matches and 121,640 team results**. The mixed and blind-only grids use all twelve generated map families at 20 teams. The reference challengers use the kit's Default map. The speed and behavior studies use smaller matched grids to measure the effect of individual decisions. [Specs](../../sim/experiments) · [Results and summaries](../../data/tournaments)

## Field results

| Mixed field | Appearances | Mean rank | Relative worth | Wins | Top three | DNQ | Worst decile |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sol | 7,128 | 5.53 | 1.645× | 11.6% | 34.4% | 0.9% | 0.795× |
| Astra | 7,128 | 6.11 | 1.632× | 9.9% | 29.1% | 0.0% | 0.806× |
| Fixed retailer | 1,224 | 6.90 | 1.502× | 10.0% | 25.2% | 8.7% | 0.181× |
| Reputation buyer | 1,224 | 7.11 | 1.399× | 8.9% | 24.2% | 9.7% | 0.167× |
| Late starter | 1,296 | 7.22 | 1.485× | 10.5% | 26.2% | 8.6% | 0.204× |
| Deadline sniper | 1,296 | 8.10 | 1.328× | 2.7% | 13.8% | 0.3% | 0.569× |
| Opus | 7,128 | 12.42 | 0.632× | 1.5% | 5.6% | 0.0% | 0.002× |
| reference | 4,752 | 14.90 | 0.261× | 0.0% | 0.0% | 95.2% | 0.018× |

### Trading and acquisition by horizon

Prices are realized revenue per unit sold. Rating is averaged over houses that won at least one outpost. All other columns include DNQs.

| Ticks | Policy | Relative worth | Outposts | Auction spend | Units sold | Realized price | Final rating |
|---|---:|---:|---:|---:|---:|---:|---:|
| 50 | Astra | 1.37× | 1.97 | 28,360 | 6,198 | 49.03 | 2.96 |
| 50 | Sol | 1.43× | 1.93 | 19,992 | 7,415 | 46.33 | 3.04 |
| 50 | Opus | 1.22× | 1.89 | 65,666 | 9,069 | 44.01 | 3.07 |
| 300 | Astra | 1.67× | 1.97 | 36,909 | 52,677 | 46.16 | 3.41 |
| 300 | Sol | 1.64× | 1.92 | 23,580 | 53,877 | 45.14 | 3.64 |
| 300 | Opus | 0.57× | 1.01 | 94,423 | 19,849 | 43.68 | 2.07 |
| 1800 | Astra | 1.86× | 1.97 | 36,814 | 319,487 | 46.14 | 4.34 |
| 1800 | Sol | 1.86× | 1.92 | 23,588 | 341,361 | 44.97 | 4.51 |
| 1800 | Opus | 0.11× | 1.00 | 94,477 | 22,909 | 43.66 | 1.12 |

### Leaders by board

Each mixed-field cell gives the highest mean relative worth among all policies. The final column gives the blind-only leaders at 50, 300 and 1,800 ticks. Both auction modes receive equal weight.

| Map family | Mixed 50 | Mixed 300 | Mixed 1,800 | Blind-only by horizon |
|---|---:|---:|---:|---:|
| abundant supply | Fixed retailer 1.37× | Late starter 2.25× | Late starter 2.56× | Opus / Sol / Sol |
| cheap vs expensive suppliers | Sol 1.55× | Fixed retailer 1.73× | Sol 1.75× | Sol / Sol / Sol |
| default like | Sol 1.38× | Fixed retailer 1.85× | Late starter 2.13× | Sol / Sol / Sol |
| few big zones | Astra 1.43× | Astra 1.96× | Astra 2.14× | Astra / Astra / Astra |
| few outposts | Astra 1.90× | Astra 2.64× | Astra 2.99× | Sol / Sol / Sol |
| high overlap | Sol 1.45× | Fixed retailer 1.76× | Late starter 1.98× | Sol / Sol / Sol |
| huge shelves | Sol 1.35× | Fixed retailer 1.90× | Fixed retailer 2.19× | Sol / Astra / Astra |
| many small zones | Sol 1.38× | Late starter 1.95× | Late starter 2.35× | Sol / Sol / Sol |
| no overlap | Late starter 1.43× | Fixed retailer 2.08× | Fixed retailer 2.32× | Sol / Sol / Sol |
| one supplier | Reputation buyer 1.46× | Fixed retailer 2.15× | Late starter 2.44× | Opus / Sol / Sol |
| scarce supply | Sol 1.85× | Sol 1.94× | Sol 2.35× | Sol / Sol / Sol |
| tiny shelves | Sol 1.44× | Sol 1.99× | Sol 2.33× | Sol / Sol / Sol |

### Auction mode and opponent mix

| Field | Mode | Astra rank / worth | Sol rank / worth | Opus rank / worth |
|---|---:|---:|---:|---:|
| Mixed | SEQUENTIAL | 5.77 / 1.65× | 4.82 / 1.77× | 12.37 / 0.64× |
| Mixed | ZONE_PARALLEL | 6.44 / 1.61× | 6.25 / 1.52× | 12.47 / 0.62× |
| Blind only | SEQUENTIAL | 8.71 / 1.17× | 6.80 / 1.41× | 15.37 / 0.41× |
| Blind only | ZONE_PARALLEL | 8.74 / 1.27× | 7.77 / 1.20× | 14.07 / 0.52× |

The two grids each contain 2,376 matches across 12 map families, three horizons, two modes and 33 order seeds per cell. The order seeds cycle across all five generated 20-team boards in each family. The mixed roster has three copies of each blind policy, two references and nine rotating seats from the other seventeen. The blind-only roster rotates the six-seat policy in each 7/7/6 field, giving exactly 15,840 appearances per blind policy. [Mixed-field summary](../../data/tournaments/baseline_field/summary.md) · [Blind-only summary](../../data/tournaments/blind_only/summary.md)

## Acting first

Each pair uses the same map, auction, roster, anonymous house identities and random decisions. One instance of the named policy moves from last to first for trading at tick 0 and every later tick. The other nineteen keep their relative order. These comparisons cover five seeds, both auction modes and 50 and 300 ticks.

| Pinned house | Pairs | Mean first − last, credits | Median difference | Gain over worth when last | Mean rank improvement |
|---|---:|---:|---:|---:|---:|
| Opus | 60 | +74,450 | +46,437 | 29.4% | 2.98 |
| Astra | 60 | +45,580 | +18,242 | 7.9% | 1.82 |
| Sol | 60 | +50,150 | +16,287 | 7.4% | 1.20 |

On scarce supply, the first mover gained in all 60 pairs, averaging **+131,988 credits and 4.47 ranks**. Default-like maps averaged +38,192 and 1.53 ranks. Every one-supplier pair tied exactly. Its single drill could supply 12,568 units per tick, against average field sales of 2,572. On scarce maps the first cheapest drill held only 445–518 units per tick. A common offer reaches the queue with a lower contract ID when submitted first. On later renewals, a house can also see capacity released by an earlier cancellation. These results measure ordering within the same trading tick. The model uses zero transit time and gives every participating trading policy the same tick boundary. [Paired match rows](../../data/tournaments/speed_value/results.csv)

## Which decisions paid

One named seat faced seven Astra, six Sol and six Opus houses. Each treatment repeats the same 20 parallel auctions on default-like and scarce-supply maps, with five map seeds and two horizons. Changes are mean terminal credits for the focal house, relative to the ordinary fixed-price retailer except where Astra is specified. Trading changes hold acquisitions fixed. The bidding treatments can change the stores acquired.

| Change | 50 ticks | 300 ticks | What changed |
|---|---:|---:|---|
| Offer list +1 everywhere | +22,634 | +21,651 | 1,095 additional units sold per game across both horizons. The house kept the same shelf price. |
| Halve the fixed retailer's bid ceiling | +2,053 | +19,559 | Saved 4,572 per auction on average, with the same average number of stores. |
| Start trading at tick 5 | −4,264 | −19,734 | Sold 1,606 fewer units per game. The delay also changed later supplier access. |
| Follow the price inferred from rating | +21,211 | −25,355 | The realized average sale price rose by 3.27. Unclipped rating changes can mix signals from multiple zones. |
| Quote 4% below the inferred price | −1,517 | −290,650 | The realized average price fell by 3.41. In a sole-selling zone the inferred average can be the house’s own last price, so repeated undercuts can cut its own margin. |
| Disable Astra's two-credit rating adjustment | −734 | +3,482 | The three-tick trigger had a small effect relative to supplier access or a sustained markdown. |
| Disable Astra's terminal duration and pricing rules | −779 | −75 | Buying through the finish and retaining replacement-cost pricing cost 427 on average. |
| Bid the full ordinary ceiling at the deadline | −10,221 | +334,287 | Spent 11,207 more per auction and sold 8,841 more units per game. This changes both bid timing and amount. |

The reputation buyer financed the stock for a 15% temporary discount and required 95% projected fill before quoting it. It gained 32,707 in the 300-tick trials. Its 50-tick branch made the same decisions as the fixed retailer. [Treatments](../../sim/experiments/behavior_pairs.json) · [Paired results](../../data/tournaments/behavior_pairs/results.csv)

### Opus and opening working capital

One Opus seat played four configurations against the same nineteen blind houses. Each configuration ran on five default-like and five scarce-supply boards in both modes, for twenty 1,800-tick games. The duration limit affected operating orders only. Each configuration qualified and acquired one store in every game.

| Opus configuration | Auction spend | Mean units sold | Mean worth | Mean rank |
|---|---:|---:|---:|---:|
| Original bids and 180-tick contracts | 97,000 | 133 | 7,705 | 15.25 |
| Half-sized bids | 48,500 | 163,689 | 3,884,179 | 10.15 |
| 12-tick contracts | 97,000 | 233,317 | 5,234,213 | 7.85 |
| Half-sized bids and 12-tick contracts | 48,500 | 252,002 | 5,528,352 | 8.20 |

On default-like board 1 in sequential mode, Opus spent 97,000 of its initial 100,000. Even one unit per tick at an offer of 19 required a 3,420 prepayment for 180 ticks. Opus signed no opening order, sold 155 units over the entire round and finished with 8,920. On the same acquisition, the 12-tick version could afford 13 units per tick, reinvested the proceeds and finished with 6,335,976. Duration alone preserved the auction and improved mean worth by **5,226,508** across the twenty pairs. Halving bids can change which store the bot buys. Combining both changes produced the highest mean worth, while duration alone gave the best mean rank. [Capital experiment](../../data/tournaments/opus_capital/results.csv)

## What hostile play cost

The neighbor column compares the same houses that shared at least one zone with the control retailer. Each match contributes the average change for those neighbors. The field column compares all nineteen opponents. A positive entry means those rivals benefited. All figures are credits per match.

| Challenger replacing the fixed retailer | Own change | Per control neighbor | Per opponent | Observed cost or mechanism |
|---|---:|---:|---:|---|
| Price 1 in shared zones | −504,879 | +29,078 | +7,041 | Average selling price down 38.96. Sold 17,375 fewer units as purchasing power disappeared. |
| Sustained price near R/3 | −435,030 | −57,295 | −4,392 | Sold 5,601 more units, at an average markdown of 19.13. Local rivals lost sales value. |
| Ten-tick half-R raid with full supply | −2,536 | −4,025 | +1,397 | The short-round loss was 19,455. The long-round gain was 14,383. |
| Twenty-tick reputation buyer | +16,354 | −4,853 | −1,156 | Long rounds supplied the entire gain. |
| Cheapest drill, list +2, retail-sized orders | −47,490 | −121 | −2,265 | Gained 35,122 at 50 ticks and lost 130,101 at 300. |
| Half of cheapest capacity, list +3 | −130,267 | +9,697 | −3,635 | An additional 1,788 units overflowed. The buyer gained 46,867 at 50 ticks and lost 307,400 at 300. |
| Both cheap drills, list +5 | −405,256 | −28,619 | −14,941 | An additional 17,402 units overflowed. This imposed the largest field-wide supply cost. |
| Ranked parallel fallback bids | −75,062 | +174,967 | +5,054 | Acquisition spend rose 4,989. The changed stores also changed the local opposition. |
| Auction spoiler | −202,620 | +106,717 | +4,718 | Spent 37,731 more at auction. |
| All-cash auction whale | −536,406 | +37,001 | +16,501 | Won one fewer store on average and had no opening supply capital. |
| Deadline sniper | +162,033 | −15,637 | −12,705 | The gains came from the 300-tick games. |

A shared zone alone did not make dumping effective. The R/3 house could keep buying for longer and imposed a much larger loss on its neighbors. The temporary, funded discount was the only pricing attack in this comparison with both a positive pooled return and a negative pooled effect on neighbors. [Paired results](../../data/tournaments/behavior_pairs/results.csv)

## Reference field and competition classification

On the kit map, one Astra, one Sol and one fixed retailer each won all ten games at each horizon against nineteen references. At 50 ticks their mean scores were 285,842, 299,646 and 265,278 respectively. At 300 they reached 1,977,843, 1,790,963 and 1,824,684. Opus won nine of ten short games and all ten long games. The price-1 dumper finished twentieth in all twenty.

The reference port bootstraps in LOBBY. Its cached balance is zero when the first OPEN arrives. The Go state updates cash from tick events, and the archive has no AUCTION tick between LOBBY and PLAYING. The opening bid therefore starts at 1, then follows a published high with high + 1. Bootstrapping with 100,000 visible cash would produce a 30,000 opening bid from the same Go flag. Only a successful HTTP response increments pending bids. The counter persists after being outbid. At 50 ticks the legal contract cap is 5, so all default duration-20 requests fail and all 3,800 reference appearances earned zero revenue. At 300 ticks the orders became legal and mean revenue reached 64,008 per appearance. The idle challenger could tie for first on score at 50 ticks and placed twentieth in every 300-tick game. [Go port](../../sim/policies/reference.py) · [API observations](../API-AND-DATA.md) · [Kit-map results](../../data/tournaments/reference_only_plus_one/results.csv)

The strongest warning comes from a field consisting entirely of the blind designs. On its 15-outpost boards, **52.3% of Sol, 42.2% of Astra and 8.0% of Opus appearances were DNQs**. Sol still averaged 1.28× match worth there. A house can keep its starting cash, outrank a rival that traded at a loss, and carry a DNQ into the competition table. [Blind-only results by family](../../data/tournaments/blind_only/summary.md)

The separate competition trial groups three independently seeded 300-tick rounds on the same board. Each named house keeps its identity and team ID through the three games. The server compares the worst status attained across the rounds, ordering clean houses first, then DNQ, DNS and DSQ. Summed worth breaks ties within each status. All simulated houses identified in the lobby.

| Policy | House-competitions | Mean competition rank | Wins | Competitions with a DNQ |
|---|---:|---:|---:|---:|
| Astra | 90 | 4.06 | 18 | 0 |
| Sol | 90 | 5.71 | 6 | 8 |
| Opus | 90 | 11.62 | 0 | 0 |
| Deadline sniper | 18 | 7.17 | 2 | 0 |
| Reference | 60 | 17.53 | 0 | 60 |

The trial covers default-like, few-outpost and scarce-supply maps, five seeds and both auction modes. The three competition columns repeat on each round's team row. Count round 1 once per house for competition-level rates. [Competition results and summary](../../data/tournaments/competition/summary.md)

## What a winning bot needs

| Round length | Mixed median winning score | Mixed median third-place score | Blind-only median winning score | Blind-only median third-place score |
|---|---:|---:|---:|---:|
| 50 | 320,292 | 252,448 | 316,028 | 262,408 |
| 300 | 2,154,738 | 1,600,559 | 2,143,482 | 1,648,752 |
| 1,800 | 13,440,462 | 9,735,000 | 12,510,375 | 9,529,101 |

These benchmarks are medians across 792 matches per cell. They give a score target for a typical game. Each map and roster still sets its own winning threshold.

- **Secure a first store on constrained boards.** Astra averaged 2.99× match worth on long mixed few-outpost games. Across the three-round sample it qualified every time. Sol led the blind-only few-outpost family on relative worth, but carried a 52.3% individual-round DNQ rate there. A fallback bid and a reserve sized to the first supply payment address separate failure modes.
- **Match the prepayment to opening cash.** The 12-tick Opus experiment recovered over five million credits per appearance with identical acquisitions. Once sales replenish cash, a longer order can secure a queue position. The trial established the benefit of a shorter opening commitment in this configuration and did not optimize the later duration.
- **Act at tick zero and buy priority when supply binds.** A one-credit premium gained 22,142 per game in the paired trials. Scarce-supply games rewarded first submission in every speed pair. The late starter led several long mixed-board cells, yet imposing the same delay on an otherwise identical retailer cost 19,734 at 300 ticks. Its field rank includes the effects of roster and store selection.
- **Protect margin while filling the shelf.** Sol sold about 22,000 more units per appearance than Astra at 1,800 ticks in the mixed field, at a realized price lower by 1.17. Both reached 1.86× match worth. Sustained undercutting lost 290,650 in the matched 300-tick games. A funded twenty-tick discount gained 32,707 at that horizon. Astra’s isolated endgame changes moved mean worth by hundreds of credits in these tests. Opening supply decisions moved it by tens of thousands or more.

## Implementation choices

| Source | Choice where the text needed an executable rule |
|---|---|
| Common information | Supply the announced horizon to the factory. Economic priors default to the practice settings and can be overridden as policy parameters. Use the practice duration fraction before bidding. Opus probes the public rejection of a 100,001-tick contract on its first trading decision and reads the actual cap before signing. Other traders update a duration prior if a real request receives that error. Resolve simultaneous HTTP submissions in a seeded order and use zero transit time. The client clock can schedule between auction polls. Use the generated renderer geometry on uploaded maps. On the built-in Default map learn membership from OPEN events. |
| Opus | Size the reserve from stores already held. On a must-win lot use cash less that reserve. With fewer than 0.8 houses per store, initially count all known candidates and remove passed vacant lots. Take the nearest integer for retail and round bid increments upward. Use the written 1,300/750/150 ms deadlines, 1.1 demand buffer, premium on the first two cheapest drills, and D-max chaining. Reduce quantity to available cash and stop a successor at T+1. Use the active weighted offer for the chain-adjusted unit cost. |
| Astra | Break supplier ties by ID. Count outstanding fallback exposure until batch settlement. Use a 150 ms deadline guard and one queue activation check before switching when another drill has room. Plan each chunk at the observed ratings and carry stock through the overlap. For an expiring active order compare projected receipts, residual stock and any terminal refund with cancellation cash. Hold ratings fixed in that projection. Shade the integer optimum by two only when the documented three-tick drop, remaining time and fill conditions all hold. |
| Sol | Use capacity-weighted P35 as the first listed price crossing 35% of total capacity. Use the lower integer percentile index for the 35th-percentile store filter and the last batch as the last assured bidding opportunity. Reserve accepted bids, including overtaken bids. Assume zero clock error and RTT, giving a serious bid at max(180 ms, 10% of duration). Try a 24-tick extension after three ticks above 85% use only when cash covers the projected flow. Treat visible own expiries as evidence of a possible queue release and clear a supplier's premium escalation after activation. |
| Sol pricing and tail | Estimate near-term margin from the current pool and replacement cost. Score positive, partially filled and zero demand with the configured fulfillment slopes. Hold rival ratings and observed stock fixed for the next-price forecast when public shelves are enabled. Forecast both keep/cancel and sign/skip near the finish, valuing terminal stock at the cheapest list. The study grids use private shelves. |
| Reference transport | Use the five unmodified Go flag defaults. Preserve first-store routing, active/queued SKU coverage, price-once behavior, failed-request fall-through and the original tick snapshot during a sequence of writes. Use seeded iteration for Go's unspecified parallel-round map order. Coalesce auction updates at the poll. All trials start in the lobby. |
| Archetypes | The common fixed retailer caps bids at 22% of cash and 25% of forecast store value, and normally opens at 12% of cash. Fix its unit-cost input at the cheapest listed supplier. A follower holds its last estimate when there is no sale or rating is clamped. Invert the aggregate rating residual for a multi-zone store, which gives one effective local price. The undercutter uses 4%, and the late starter trades from tick 5 after participating normally in auctions. |
| Hostile variants | Use +5 on two cheap drills for Opus, up to 250 units and half the cheapest drill across the whole house at +3 for Sol, and +2 on retail-sized flow for Astra. Split a household capacity target by the buyer pools of stores needing a renewal. Discount successive parallel fallback offers by 15% to preserve bid priority at settlement. Use ten ticks for Sol's 5–15 tick raid. Target shared zones, since public store ownership is available before sales. Use 65% of lots closed as the spoiler's transition to bargains. The whale bids all cash on the first eligible above-median projected lot. The standalone sniper uses the ordinary valuation and one bid at 150 ms. |

The three blind designs are forecasts of rival behavior. The result tables measure those implementations under the specified maps, public information, settings and timing assumptions. [Opus strategy](opus-blind.md) · [Astra strategy](astra-blind.md) · [Sol strategy](sol-blind.md)

## Reproducing a field

```sh
python3 -m sim.tournament --workers 8 sim/experiments/baseline_field.json
```

The runner accepts one or more JSON or TOML specs. Omit `--workers` to use the available CPU affinity count minus one, with a minimum of one worker. The recorded heavy runs used eight workers. Each factory in the registry accepts keyword parameters and creates a fresh instance per team per round. [Runner](../../sim/tournament.py) · [Registry](../../sim/policies/__init__.py) · [Experiment specs](../../sim/experiments)

| Spec key | Meaning |
|---|---|
| `field`, `fields` | A list of names or `{"policy": "reference", "count": 19, "params": {...}}` entries. Use `fields` for several complete rosters. A `$challenger` seat iterates over `challengers`, including labeled parameter variants. |
| `pools` | Fill a fixed number of seats from a cyclic policy list, rotating the remainder with the seed. Seating, Go's unordered auction iteration, local policy randomness and engine order use separate reproducible random streams. |
| `maps` | Use `"default"` for the kit. Otherwise filter the index with `family`, `teams` and `seed`, each a scalar or list. Map team count matches the roster. By default run the full selected map × seed product. With `cycle: true`, choose one selected board per family per experiment seed. |
| `seeds`, `round_lengths`, `auction_modes` | An integer seed count begins at 1. An explicit integer list selects exact seeds. Lengths and modes form a Cartesian product. |
| `tick_order` | List of `seeded`, `first:policy` or `last:policy` strings. With several copies, pin the lowest stable house number for that policy. Auctions use the seeded order in every treatment. |
| `settings`, `sweep` | Server field names in `settings` pass to the engine. A `sweep` maps setting names to value lists. Each product cell records its settings in the CSV. Use factory `params` to change a player's knowledge or priors independently. |
| `competition` | Set to `true` for three rounds per cell with stable entrants, summed scores and worst-status ranking. |
| `name`, `workers` | Output directory basename and optional process count. The CLI worker override takes precedence. |

`contract_spend` counts all accepted prepayments. `contract_refunds` counts cash returned on cancellations and `live_refund` counts residual value at scoring. `units_wasted` counts active deliveries discarded at a full shelf. Terminal inventory has its own column. Mean final rating is blank for a house with zero outposts. `params_id` is canonical JSON. Each summary reports the mean relative worth among the lowest 10% of appearances, including DNQs.

The ordinary match driver needed the public generated map, the local clock, admission receipts and an opt-in tick-zero callback to represent these bots. It also honors deadline timers and lets a winner post its shield after settlement. Policies that wait for tick events keep their first ordinary trading decision after tick 1. The tournament runner reuses public zone and supplier rows, private shelves and live contract records on the default visibility settings. Public shelf and queue settings update the corresponding feed rows. Additional registered policy types receive detached full API snapshots. Streaming metrics avoid a per-tick trace. The five recorded Java games replayed with **zero state mismatches over 142 ticks and 34,618 scalar comparisons**. Three auction-response timestamps have the previously documented timing ambiguity. A TOML sweep over modes and visibility yielded byte-identical CSV and Markdown with one and two workers. [Match driver](../../sim/run_match.py) · [Replay evidence](engine-report.md)

## Throughput and validation

The two complete 33-seed grids used eight worker processes on an Intel i7-1065G7 with four physical cores and eight logical CPUs, running CPython 3.12.3. The mixed grid took 888.24 seconds for 2,376 matches (**160.50 matches/min**). The blind-only grid took 1,109.75 seconds for 2,376 (**128.46 matches/min**). These are end-to-end timings of the original full grids. After correcting household capacity limits and fallback bid priorities, 1,507 affected mixed matches were recomputed. The conservative peak memory estimate for the two full grids was at most **735 MiB**, using parent peak RSS plus eight times the highest child peak RSS.

A cold 300-tick blind-only game on default-like board 1 in sequential mode made 6,000 trading decisions. The integer price optimizer missed its cache 4,691 times and accounted for 9.56% of instrumented self CPU time, the largest individual routine. Its chosen prices matched exhaustive enumeration in 3,000 randomized comparisons. The runner retains match totals and streams finished jobs to CSV. It allocates full history only when requested by the ordinary match driver.

All **121,640 saved team rows** passed checks for net-worth accounting, rank, qualification, roster and map identity. Every competition agreed with an independent calculation of worst status, summed worth and rank. Every first/last speed pair had identical auction acquisitions and spend. Fourteen sampled jobs across the seven specs reproduced their saved rows with the final code. Repeating the entire 360-match speed study produced an identical CSV at **307.90 matches/min**.
