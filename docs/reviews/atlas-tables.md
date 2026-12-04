# Strategy atlas tables

1,648 full matches and 616 auction-only matches. 0 extras. 0 duplicate submissions. 0 disagreements. Quarantined machines: none.

Three-round choice: **insufficient comparable competitions**. Paired ratio leader: **gc9afee9f5535**. Coverage, paired regret and competition sample sizes below determine how much weight to give it.

The shared request bucket refused 0 focal-team operations across these units.

## Pooled contributions

| Machine | Distinct units credited |
|---|---|
| build | 2264 |

## Stage completion

| Stage | Plans | Units completed | Planned | Share with ≥1 match |
|---|---|---|---|---|
| 1 | 6 | 376 | 376 | 100.0% |
| 2 | 17 | 1024 | 1024 | 100.0% |
| 3 | 5 | 256 | 256 | 100.0% |
| 4 | 9 | 384 | 384 | 100.0% |
| 5 | 4 | 224 | 224 | 100.0% |

## Surviving screen options

| Block | Switch | Options retained |
|---|---|---|
| auction | auction_model | ours, blind_astra, blind_sol, blind_opus, reference |
| auction | sites | portfolio, one, two, cheap_second |
| auction | value | margin, share, population, none |
| auction | first_cap | capital, low, medium, high |
| auction | second_cap | capital, low, medium, high |
| auction | lots | selective, early, surplus, late |
| auction | bid | counter, open_cap, steps, late, jump, clock |
| auction | insurance | normal, off, early |
| auction | connection_read | all, connected |
| auction | capped_leader | ignore, pass, project_parallel |
| auction | parallel | reserve, live_only, fallback |
| auction | second_cutoff | ordinary, selective, strict |
| auction | edge_rating_upside | off, on |
| auction | edge_passed_lots | off, on |
| auction | edge_quiet_close | off, on |
| auction | edge_supply_frontier | off, on |
| auction | edge_wallet_option | off, on |
| auction | edge_twin_bid | off, on |
| auction | class_position | normal, catch_up, protect, already_dnq |
| opening | start | zero, first, delayed |
| opening | prepay | adaptive, low, medium, high |
| opening | term | adaptive, short, first_delivery, middle, longest |
| opening | offer | risk, list, plus_one, premium |
| opening | route | fit, single, spread |
| opening | edge_first_till | off, on |
| opening | edge_runway | off, on |
| opening | edge_growth_term | off, on |
| supply | trade_model | ours, blind_astra, blind_sol, blind_opus, reference |
| supply | cover | normal, low, medium, high |
| supply | lines | adaptive, long, overlap, rolling |
| supply | reserve | all, low, medium, high |
| supply | miss | cancel, wait, expiry |
| supply | blocked | alternative, wait, queue |
| supply | drill_read | usage, public_links, queue_depth |
| supply | volume | demand, low, medium, high |
| supply | free_share | available, low, medium, high |
| supply | contract_split | off, release, likely_release |
| supply | id_gap | off, priority |
| supply | edge_refund_float | off, on |
| supply | edge_spare_drill | off, on |
| supply | edge_priority_ladder | off, on |
| supply | edge_refinance | off, on |
| supply | edge_release_wave | off, on |
| retail | price | adaptive, midpoint, clear, average, undercut, premium |
| retail | plateau | off, on |
| retail | rating | adaptive, none, first50, first100, fulfil |
| retail | movement | steady, slide, pulse, saw, end_dump |
| retail | neighbor_read | quotes, stocked, receipts |
| retail | empty_step | off, harvest |
| retail | edge_headroom | off, on |
| retail | edge_coast | off, on |
| retail | edge_sister_quote | off, on |
| retail | edge_price_impact | off, on |
| retail | edge_local_receipts | off, on |
| end | tail | refund, ordinary, payback, sell_down |
| end | horizon | told, short, long, infer |

## Design breadth

| Stage | Design | Distinct observed | Full design size |
|---|---|---|---|
| A | single and within-block pair genomes | 89 | 1786 |
| B | auction factorial | 3 | 1274019840 |
| B | opening factorial | 3 | 5760 |
| B | supply factorial | 2 | 26542080 |
| B | retail factorial | 3 | 57600 |
| B | end factorial | 3 | 16 |
| C | crossed settings | 32 | 2400 |
| D | ordered pairs incl. fixed controls | 144 | 6561 |

## Case and pressure coverage

| Dimension | Range or categories | Steps | Matches per step |
|---|---|---|---|
| family | abundant_supply, cheap_vs_expensive_suppliers, default_like, few_big_zones, few_outposts, high_overlap, huge_shelves, many_small_zones, no_overlap, one_supplier, scarce_supply, tiny_shelves, sampled | 13 | 19 / 78 / 33 / 61 / 41 / 154 / 31 / 50 / 155 / 109 / 226 / 210 / 1097 |
| shape | sunday, robustness | 2 | 2230 / 34 |
| teams | 8, 12, 20 | 3 | 0 / 19 / 2245 |
| absent | 0, 1, 2 | 3 | 1088 / 539 / 637 |
| mark | known, varied | 2 | 1805 / 459 |
| seat | first, seeded, last | 3 | 816 / 786 / 662 |
| field | mixed, blind, weak, hostile, invasion, population, pressure | 7 | 332 / 466 / 292 / 33 / 153 / 38 / 950 |
| layout | uniform, mixed, concentrated | 3 | 204 / 376 / 370 |
| playingTicks | 50, 300, 400, 500, 600, 700, 1800 | 7 | 15 / 208 / 174 / 1203 / 320 / 340 / 4 |
| auctionStrategy | SEQUENTIAL, ZONE_PARALLEL | 2 | 2238 / 26 |
| auctionRoundDurationSeconds | 3, 5, 10 | 3 | 513 / 537 / 1214 |
| publicStoreVisibility | False, True | 2 | 2262 / 2 |
| playerStoreRevenueVisibility | False, True | 2 | 2250 / 14 |
| playerStoreRevenueSummaryVisibility | False, True | 2 | 2262 / 2 |
| playerSupplierAssociationsVisibility | False, True | 2 | 2250 / 14 |
| exposeQueuedDemand | False, True | 2 | 2248 / 16 |
| demandPerCustomer (known) | 1.5, 1.66 | 2 | 1.5 × 906, 1.66 × 899 |
| demandPerCustomer (varied) | 0.9–2.4 | 4 | 85 / 122 / 187 / 65 |
| demandElasticityK (known) | 3.0 | 1 | 3.0 × 1805 |
| demandElasticityK (varied) | 1.8–4.4 | 4 | 220 / 53 / 31 / 155 |
| contractCancelPenaltyPercent (known) | 20 | 1 | 20 × 1805 |
| contractCancelPenaltyPercent (varied) | 5–45 | 4 | 115 / 55 / 136 / 153 |
| maxContractDurationFraction (known) | 0.1, 0.5 | 2 | 0.1 × 872, 0.5 × 933 |
| maxContractDurationFraction (varied) | 0.07–0.6 | 4 | 69 / 178 / 90 / 122 |
| initialRating (known) | 3.0 | 1 | 3.0 × 1805 |
| initialRating (varied) | 2.3–3.7 | 4 | 111 / 164 / 116 / 68 |
| minRating (known) | 0.5 | 1 | 0.5 × 1805 |
| minRating (varied) | 0.25–1 | 4 | 25 / 170 / 74 / 190 |
| maxRating (known) | 5.0 | 1 | 5.0 × 1805 |
| maxRating (varied) | 4.5–6.0 | 4 | 222 / 62 / 94 / 81 |
| fulfillmentTarget (known) | 0.8 | 1 | 0.8 × 1805 |
| fulfillmentTarget (varied) | 0.65–0.91 | 4 | 153 / 50 / 152 / 104 |
| fulfillmentRewardScale (known) | 0.02 | 1 | 0.02 × 1805 |
| fulfillmentRewardScale (varied) | 0.01–0.04 | 4 | 124 / 156 / 97 / 82 |
| stockoutPenaltyScale (known) | 0.05 | 1 | 0.05 × 1805 |
| stockoutPenaltyScale (varied) | 0.025–0.08 | 4 | 73 / 117 / 88 / 181 |
| ratingDeltaScale (known) | 0.05 | 1 | 0.05 × 1805 |
| ratingDeltaScale (varied) | 0.025–0.08 | 4 | 110 / 107 / 66 / 176 |
| startingBalance (known) | 100000 | 1 | 100000 × 1805 |
| startingBalance (varied) | 60000–150000 | 4 | 85 / 175 / 66 / 133 |
| map outposts_per_team | 1.1–3.8 | 4 | 8 / 2237 / 15 / 4 |
| map people_per_team | 130–720 | 4 | 332 / 202 / 277 / 286 |
| map outposts_per_zone | 2–10 | 4 | 330 / 204 / 325 / 238 |
| map two_zone_share | 0–0.88 | 4 | 170 / 210 / 445 / 272 |
| map population_spread | 0–0.88 | 4 | 362 / 221 / 255 / 259 |
| map supplier_count | 1–14 | 4 | 263 / 275 / 272 / 287 |
| map capacity_multiplier | 0.25–3 | 4 | 207 / 271 / 347 / 272 |
| map base_price | 9–48 | 4 | 190 / 261 / 373 / 273 |
| map supplier_price_spread | 0–0.86 | 4 | 273 / 187 / 308 / 329 |
| map supplier_capacity_spread | 0–0.86 | 4 | 252 / 186 / 331 / 328 |
| map shelf_remaining_demand_share | 0.03–0.96 | 4 | 253 / 356 / 275 / 213 |
| map starting_demand_spread | 0–0.65 | 4 | 238 / 293 / 310 / 256 |
| map allow_monopoly | false, true | 2 | False × 499, True × 598 |
| map allow_duopoly | false, true | 2 | False × 511, True × 586 |
| map allow_complete_shelf | false, true | 2 | False × 591, True × 506 |
| pressure cash | 0.015–1.0 linear | 4 | 233/244/476/98 |
| pressure multiple | 0.001–1.0 geometric | 4 | 471/425/485/157 |
| pressure capacity | 0.001–1.0 geometric | 4 | 236/436/627/104 |
| pressure premium | 0.0–1.5 linear | 4 | 833/166/121/52 |
| pressure price | 0.01–1.0 linear | 4 + halves of 1,2 | 25/203/501/338 |
| pressure demand | 0.05–12.0 geometric | 4 | 107/166/121/778 |
| pressure free_share | 0.025–1.0 geometric | 4 | 107/166/121/778 |
| pressure term_share | 0.04–1.0 geometric | 4 | 309/510/414/392 |
| pressure lots | early, best, late, hot, random | 5 | best × 163, early × 891, hot × 161, late × 161, random × 218 |
| pressure bid | high, steps, late | 3 | high × 891, late × 212, steps × 161 |
| pressure drills | cheap, spread, busy | 3 | busy × 534, cheap × 213, spread × 525 |
| pressure when | open, stagger, release | 3 | open × 891, release × 220, stagger × 161 |
| pressure movement | fixed, slide, undercut, average, saw, shock, dump | 7 | average × 165, dump × 163, fixed × 891, saw × 214, shock × 161, slide × 161, undercut × 161 |
| pressure shelf | full, intermittent | 2 | full × 942, intermittent × 169 |
| pressure cancel | False, True | 2 | False × 167, True × 944 |
| pressure basis | cash, value | 2 | cash × 892, value × 58 |
| pressure wanted | 0, 1, 2 | 3 | 0 × 2, 1 × 153, 2 × 795 |
| pressure profile | independent, sustained, squeeze, merchant, service, cashflow | 6 | independent × 224, merchant × 163, service × 231, squeeze × 118, sustained × 214 |

Numeric case bins run from low to high. Mixed fields can count in several parameter bins. Map presets contribute their family counts. Event ordering inside each game is sampled.

## Requested pressure combinations

| Auction | Drills | Retail | Full matches |
|---|---|---|---|
| 0 | 0 | 0 | 4 |
| 0 | 0 | 1 | 0 |
| 0 | 0 | 2 | 4 |
| 0 | 0 | 3 | 8 |
| 0 | 1 | 0 | 2 |
| 0 | 1 | 1 | 26 |
| 0 | 1 | 2 | 8 |
| 0 | 1 | 3 | 14 |
| 0 | 2 | 0 | 2 |
| 0 | 2 | 1 | 2 |
| 0 | 2 | 2 | 24 |
| 0 | 2 | 3 | 0 |
| 0 | 3 | 0 | 4 |
| 0 | 3 | 1 | 19 |
| 0 | 3 | 2 | 34 |
| 0 | 3 | 3 | 13 |
| 1 | 0 | 0 | 2 |
| 1 | 0 | 1 | 35 |
| 1 | 0 | 2 | 5 |
| 1 | 0 | 3 | 6 |
| 1 | 1 | 0 | 2 |
| 1 | 1 | 1 | 6 |
| 1 | 1 | 2 | 15 |
| 1 | 1 | 3 | 8 |
| 1 | 2 | 0 | 0 |
| 1 | 2 | 1 | 30 |
| 1 | 2 | 2 | 2 |
| 1 | 2 | 3 | 8 |
| 1 | 3 | 0 | 4 |
| 1 | 3 | 1 | 0 |
| 1 | 3 | 2 | 2 |
| 1 | 3 | 3 | 17 |
| 2 | 0 | 0 | 0 |
| 2 | 0 | 1 | 0 |
| 2 | 0 | 2 | 4 |
| 2 | 0 | 3 | 0 |
| 2 | 1 | 0 | 2 |
| 2 | 1 | 1 | 23 |
| 2 | 1 | 2 | 0 |
| 2 | 1 | 3 | 0 |
| 2 | 2 | 0 | 2 |
| 2 | 2 | 1 | 4 |
| 2 | 2 | 2 | 0 |
| 2 | 2 | 3 | 4 |
| 2 | 3 | 0 | 4 |
| 2 | 3 | 1 | 11 |
| 2 | 3 | 2 | 2 |
| 2 | 3 | 3 | 28 |
| 3 | 0 | 0 | 0 |
| 3 | 0 | 1 | 4 |
| 3 | 0 | 2 | 2 |
| 3 | 0 | 3 | 2 |
| 3 | 1 | 0 | 6 |
| 3 | 1 | 1 | 6 |
| 3 | 1 | 2 | 17 |
| 3 | 1 | 3 | 13 |
| 3 | 2 | 0 | 0 |
| 3 | 2 | 1 | 0 |
| 3 | 2 | 2 | 14 |
| 3 | 2 | 3 | 0 |
| 3 | 3 | 0 | 7 |
| 3 | 3 | 1 | 6 |
| 3 | 3 | 2 | 0 |
| 3 | 3 | 3 | 21 |

## Known settings

| Split | Value | Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|---|---|
| family | abundant_supply | blind_astra | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | g1f0d5b3c1a33 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | ours | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | rival_best | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | gb5caf77f5822 | 2 | 0.0% | 0 | — | — | — | 1.564 | 1.128 |
| family | abundant_supply | blind_sol | 2 | 0.0% | 0 | — | — | — | 1.322 | 0.644 |
| family | abundant_supply | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 1.262 | 0.524 |
| family | abundant_supply | blind_opus | 2 | 0.0% | 0 | — | — | — | 1.181 | 0.363 |
| family | abundant_supply | gd4e31fabe5a9 | 2 | 0.0% | 0 | — | — | — | 1.119 | 0.238 |
| family | abundant_supply | g0c7ffd0f6ea2 | 1 | 0.0% | 0 | — | — | — | 0.382 | 0.382 |
| family | abundant_supply | g4d158a2dfebc | 1 | 0.0% | 0 | — | — | — | 0.006 | 0.006 |
| family | abundant_supply | reference | 2 | 50.0% | 0 | — | — | — | 0.512 | 0.023 |
| family | cheap_vs_expensive_suppliers | blind_astra | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | blind_opus | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | blind_sol | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g0c7ffd0f6ea2 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g101e81a9ead3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g1f0d5b3c1a33 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g2df5d38129d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g5ac3532bb208 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g8ea8f5be35c8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | gb5caf77f5822 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | gc9afee9f5535 | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | rival_best | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | gcaf0a2345cce | 1 | 0.0% | 0 | — | — | — | 1.936 | 1.936 |
| family | cheap_vs_expensive_suppliers | gea2a0c0e9834 | 1 | 0.0% | 0 | — | — | — | 1.922 | 1.922 |
| family | cheap_vs_expensive_suppliers | gfdb81324e3b0 | 1 | 0.0% | 0 | — | — | — | 1.809 | 1.809 |
| family | cheap_vs_expensive_suppliers | ged912156dd11 | 1 | 0.0% | 0 | — | — | — | 1.692 | 1.692 |
| family | cheap_vs_expensive_suppliers | geadad39d73bd | 1 | 0.0% | 0 | — | — | — | 1.632 | 1.632 |
| family | cheap_vs_expensive_suppliers | gba3dfe336c72 | 1 | 0.0% | 0 | — | — | — | 1.559 | 1.559 |
| family | cheap_vs_expensive_suppliers | g57837596eab6 | 1 | 0.0% | 0 | — | — | — | 1.529 | 1.529 |
| family | cheap_vs_expensive_suppliers | g6d4c97268581 | 1 | 0.0% | 0 | — | — | — | 1.529 | 1.529 |
| family | cheap_vs_expensive_suppliers | g583422b42d64 | 1 | 0.0% | 0 | — | — | — | 1.524 | 1.524 |
| family | cheap_vs_expensive_suppliers | g78f5a25f48c4 | 1 | 0.0% | 0 | — | — | — | 1.379 | 1.379 |
| family | cheap_vs_expensive_suppliers | g94cba422b90d | 1 | 0.0% | 0 | — | — | — | 1.339 | 1.339 |
| family | cheap_vs_expensive_suppliers | g74e63f85a972 | 1 | 0.0% | 0 | — | — | — | 1.326 | 1.326 |
| family | cheap_vs_expensive_suppliers | g140e147dfa8c | 1 | 0.0% | 0 | — | — | — | 1.284 | 1.284 |
| family | cheap_vs_expensive_suppliers | gba09dd7e3eda | 1 | 0.0% | 0 | — | — | — | 1.267 | 1.267 |
| family | cheap_vs_expensive_suppliers | gce50290fc8e0 | 1 | 0.0% | 0 | — | — | — | 1.162 | 1.162 |
| family | cheap_vs_expensive_suppliers | gb850b4f3aa40 | 1 | 0.0% | 0 | — | — | — | 0.496 | 0.496 |
| family | cheap_vs_expensive_suppliers | gb9d68555c5ce | 1 | 0.0% | 0 | — | — | — | 0.486 | 0.486 |
| family | cheap_vs_expensive_suppliers | g8f50dc4be999 | 1 | 0.0% | 0 | — | — | — | 0.449 | 0.449 |
| family | cheap_vs_expensive_suppliers | g7dc45ecc8ded | 1 | 0.0% | 0 | — | — | — | 0.355 | 0.355 |
| family | cheap_vs_expensive_suppliers | g10f8a0c1f067 | 1 | 0.0% | 0 | — | — | — | 0.245 | 0.245 |
| family | cheap_vs_expensive_suppliers | g9f149ba4c296 | 1 | 0.0% | 0 | — | — | — | 0.241 | 0.241 |
| family | cheap_vs_expensive_suppliers | g21cd805732ec | 1 | 0.0% | 0 | — | — | — | 0.238 | 0.238 |
| family | cheap_vs_expensive_suppliers | g6a1b15ab06a9 | 1 | 0.0% | 0 | — | — | — | 0.226 | 0.226 |
| family | cheap_vs_expensive_suppliers | g4d158a2dfebc | 2 | 0.0% | 0 | — | — | — | 0.005 | 0.000 |
| family | cheap_vs_expensive_suppliers | gb7fc744f8a8b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | default_like | g1f0d5b3c1a33 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | default_like | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | default_like | gce50290fc8e0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | default_like | g74e63f85a972 | 1 | 0.0% | 0 | — | — | — | 1.755 | 1.755 |
| family | default_like | ge560b12768e7 | 1 | 0.0% | 0 | — | — | — | 1.575 | 1.575 |
| family | default_like | g03232d275af5 | 1 | 0.0% | 0 | — | — | — | 1.567 | 1.567 |
| family | default_like | gcaf0a2345cce | 1 | 0.0% | 0 | — | — | — | 1.251 | 1.251 |
| family | default_like | g57837596eab6 | 1 | 0.0% | 0 | — | — | — | 1.157 | 1.157 |
| family | default_like | g94cba422b90d | 1 | 0.0% | 0 | — | — | — | 1.155 | 1.155 |
| family | default_like | g583422b42d64 | 1 | 0.0% | 0 | — | — | — | 0.982 | 0.982 |
| family | default_like | g21cd805732ec | 1 | 0.0% | 0 | — | — | — | 0.560 | 0.560 |
| family | default_like | g91d57514ac7e | 1 | 0.0% | 0 | — | — | — | 0.404 | 0.404 |
| family | default_like | g4d158a2dfebc | 1 | 0.0% | 0 | — | — | — | 0.003 | 0.003 |
| family | few_big_zones | blind_sol | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | g101e81a9ead3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | g2df5d38129d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | g439b151c80f6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | g57837596eab6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | g583422b42d64 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | g74e63f85a972 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | g8ea8f5be35c8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | g94cba422b90d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | gd6ca682f491f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | ge4704b4f828a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | g21cd805732ec | 1 | 0.0% | 0 | — | — | — | 1.793 | 1.793 |
| family | few_big_zones | g059d06ba24ff | 1 | 0.0% | 0 | — | — | — | 1.707 | 1.707 |
| family | few_big_zones | gebc524248d82 | 1 | 0.0% | 0 | — | — | — | 1.707 | 1.707 |
| family | few_big_zones | gce50290fc8e0 | 1 | 0.0% | 0 | — | — | — | 1.649 | 1.649 |
| family | few_big_zones | g3b36a454b385 | 1 | 0.0% | 0 | — | — | — | 1.612 | 1.612 |
| family | few_big_zones | gf588eb311996 | 1 | 0.0% | 0 | — | — | — | 1.612 | 1.612 |
| family | few_big_zones | g259a54fec7a3 | 1 | 0.0% | 0 | — | — | — | 1.534 | 1.534 |
| family | few_big_zones | g7bdb83750ef9 | 1 | 0.0% | 0 | — | — | — | 1.534 | 1.534 |
| family | few_big_zones | gf88cd5903707 | 1 | 0.0% | 0 | — | — | — | 1.531 | 1.531 |
| family | few_big_zones | g18bafbd7611b | 1 | 0.0% | 0 | — | — | — | 1.391 | 1.391 |
| family | few_big_zones | g9172f832cb1f | 1 | 0.0% | 0 | — | — | — | 1.391 | 1.391 |
| family | few_big_zones | rival_best | 1 | 0.0% | 0 | — | — | — | 1.348 | 1.348 |
| family | few_big_zones | blind_astra | 2 | 0.0% | 0 | — | — | — | 1.173 | 0.346 |
| family | few_big_zones | geadad39d73bd | 1 | 0.0% | 0 | — | — | — | 1.147 | 1.147 |
| family | few_big_zones | gea2a0c0e9834 | 1 | 0.0% | 0 | — | — | — | 1.137 | 1.137 |
| family | few_big_zones | gcaf0a2345cce | 1 | 0.0% | 0 | — | — | — | 1.124 | 1.124 |
| family | few_big_zones | blind_opus | 2 | 0.0% | 0 | — | — | — | 1.074 | 0.149 |
| family | few_big_zones | ged912156dd11 | 1 | 0.0% | 0 | — | — | — | 1.054 | 1.054 |
| family | few_big_zones | g082ae461c1fd | 1 | 0.0% | 0 | — | — | — | 0.985 | 0.985 |
| family | few_big_zones | g0c7ffd0f6ea2 | 2 | 0.0% | 0 | — | — | — | 0.898 | 0.184 |
| family | few_big_zones | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 0.815 | 0.041 |
| family | few_big_zones | reference | 1 | 0.0% | 0 | — | — | — | 0.526 | 0.526 |
| family | few_big_zones | g1f0d5b3c1a33 | 1 | 0.0% | 0 | — | — | — | 0.219 | 0.219 |
| family | few_big_zones | gb5caf77f5822 | 1 | 0.0% | 0 | — | — | — | 0.142 | 0.142 |
| family | few_big_zones | g5ac3532bb208 | 2 | 0.0% | 0 | — | — | — | 0.107 | 0.053 |
| family | few_big_zones | g15b4953cce47 | 1 | 0.0% | 0 | — | — | — | 0.105 | 0.105 |
| family | few_big_zones | ge7ae55db23aa | 1 | 0.0% | 0 | — | — | — | 0.105 | 0.105 |
| family | few_big_zones | gd4e31fabe5a9 | 1 | 0.0% | 0 | — | — | — | 0.058 | 0.058 |
| family | few_big_zones | ours | 1 | 0.0% | 0 | — | — | — | 0.041 | 0.041 |
| family | few_big_zones | g4d158a2dfebc | 2 | 0.0% | 0 | — | — | — | 0.004 | 0.000 |
| family | few_big_zones | g3be3603d1c1f | 1 | 0.0% | 0 | — | — | — | 0.001 | 0.001 |
| family | few_big_zones | gb6bb47ccedc0 | 1 | 0.0% | 0 | — | — | — | 0.001 | 0.001 |
| family | few_big_zones | g200099594a54 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | few_big_zones | g51b6e790575f | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | few_big_zones | g94fce85cca67 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | few_big_zones | gb26de4b2df62 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | few_outposts | edge_refinance_portfolio | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g16e358f05ba1 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g2df5d38129d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g439b151c80f6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g8ea8f5be35c8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | geadad39d73bd | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | rival_best | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gd6ca682f491f | 1 | 0.0% | 0 | — | — | — | 1.777 | 1.777 |
| family | few_outposts | gf88cd5903707 | 1 | 0.0% | 0 | — | — | — | 1.530 | 1.530 |
| family | few_outposts | g082ae461c1fd | 1 | 0.0% | 0 | — | — | — | 1.343 | 1.343 |
| family | few_outposts | g101e81a9ead3 | 1 | 0.0% | 0 | — | — | — | 1.307 | 1.307 |
| family | few_outposts | g051b6bca488d | 1 | 0.0% | 0 | — | — | — | 0.965 | 0.965 |
| family | few_outposts | ge4704b4f828a | 1 | 0.0% | 0 | — | — | — | 0.965 | 0.965 |
| family | few_outposts | ga77430b539b8 | 1 | 0.0% | 0 | — | — | — | 0.839 | 0.839 |
| family | few_outposts | g0c7ffd0f6ea2 | 1 | 0.0% | 0 | — | — | — | 0.827 | 0.827 |
| family | few_outposts | gbb6f1757075c | 1 | 0.0% | 0 | — | — | — | 0.212 | 0.212 |
| family | few_outposts | gc925fe60422b | 1 | 0.0% | 0 | — | — | — | 0.095 | 0.095 |
| family | high_overlap | g18bafbd7611b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | high_overlap | g2b517deaf5e8 | 1 | 0.0% | 0 | — | — | — | 1.658 | 1.658 |
| family | high_overlap | g9172f832cb1f | 2 | 0.0% | 0 | — | — | — | 1.489 | 0.977 |
| family | high_overlap | g63b2c1344e3c | 1 | 0.0% | 0 | — | — | — | 1.442 | 1.442 |
| family | high_overlap | g5934c37c8c3b | 1 | 0.0% | 0 | — | — | — | 1.439 | 1.439 |
| family | high_overlap | g7d093358898e | 1 | 0.0% | 0 | — | — | — | 1.439 | 1.439 |
| family | high_overlap | g756c6ba5d6df | 1 | 0.0% | 0 | — | — | — | 1.423 | 1.423 |
| family | high_overlap | g28ff0ac8eb05 | 1 | 0.0% | 0 | — | — | — | 1.414 | 1.414 |
| family | high_overlap | g46b1c9f55125 | 1 | 0.0% | 0 | — | — | — | 1.369 | 1.369 |
| family | high_overlap | g4f8532add8e4 | 1 | 0.0% | 0 | — | — | — | 1.366 | 1.366 |
| family | high_overlap | gd3e425a504c3 | 1 | 0.0% | 0 | — | — | — | 1.366 | 1.366 |
| family | high_overlap | gc9afee9f5535 | 4 | 0.0% | 0 | — | — | — | 1.366 | 0.953 |
| family | high_overlap | g21cd805732ec | 1 | 0.0% | 0 | — | — | — | 1.363 | 1.363 |
| family | high_overlap | geadad39d73bd | 1 | 0.0% | 0 | — | — | — | 1.337 | 1.337 |
| family | high_overlap | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 1.328 | 1.328 |
| family | high_overlap | gb0a1e38f4aaf | 1 | 0.0% | 0 | — | — | — | 1.316 | 1.316 |
| family | high_overlap | g4f64ef39cc0e | 1 | 0.0% | 0 | — | — | — | 1.307 | 1.307 |
| family | high_overlap | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 1.305 | 1.305 |
| family | high_overlap | g655b74d37c8f | 1 | 0.0% | 0 | — | — | — | 1.303 | 1.303 |
| family | high_overlap | g4974134c0609 | 1 | 0.0% | 0 | — | — | — | 1.296 | 1.296 |
| family | high_overlap | gd499947de686 | 1 | 0.0% | 0 | — | — | — | 1.293 | 1.293 |
| family | high_overlap | g241800c2d306 | 1 | 0.0% | 0 | — | — | — | 1.290 | 1.290 |
| family | high_overlap | g273209dee1b4 | 1 | 0.0% | 0 | — | — | — | 1.284 | 1.284 |
| family | high_overlap | gc101ef445d7b | 1 | 0.0% | 0 | — | — | — | 1.281 | 1.281 |
| family | high_overlap | gc5f952720b08 | 1 | 0.0% | 0 | — | — | — | 1.277 | 1.277 |
| family | high_overlap | g1a40f9b7b2f8 | 1 | 0.0% | 0 | — | — | — | 1.273 | 1.273 |
| family | high_overlap | gb7d7d223046d | 1 | 0.0% | 0 | — | — | — | 1.261 | 1.261 |
| family | high_overlap | g74e63f85a972 | 1 | 0.0% | 0 | — | — | — | 1.259 | 1.259 |
| family | high_overlap | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g1135948b3515 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g1268421dc304 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g13925ddff1c4 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g28f4f8b0b2a0 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g3b44c5736d98 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g55f459033a05 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g5e8b6a337bef | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g8615a2bf1353 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g880cefaca19a | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g927fa6d620c0 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | gb11d613bac57 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | gc0f267a93020 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | gee71ba80d9b2 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | gf481a4e5e1a8 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g8209b1aa0192 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| family | high_overlap | g0ad46ca2aeac | 1 | 0.0% | 0 | — | — | — | 1.255 | 1.255 |
| family | high_overlap | gebc524248d82 | 2 | 0.0% | 0 | — | — | — | 1.255 | 1.253 |
| family | high_overlap | g059d06ba24ff | 1 | 0.0% | 0 | — | — | — | 1.253 | 1.253 |
| family | high_overlap | g1d305d336a55 | 1 | 0.0% | 0 | — | — | — | 1.249 | 1.249 |
| family | high_overlap | gf32c57ce98b0 | 1 | 0.0% | 0 | — | — | — | 1.249 | 1.249 |
| family | high_overlap | g6c33b5a33e7f | 1 | 0.0% | 0 | — | — | — | 1.249 | 1.249 |
| family | high_overlap | g8731cbae3c4b | 1 | 0.0% | 0 | — | — | — | 1.246 | 1.246 |
| family | high_overlap | g6fd547d550a3 | 1 | 0.0% | 0 | — | — | — | 1.245 | 1.245 |
| family | high_overlap | g995ff1c6e8e3 | 1 | 0.0% | 0 | — | — | — | 1.245 | 1.245 |
| family | high_overlap | gecb16761f302 | 1 | 0.0% | 0 | — | — | — | 1.245 | 1.245 |
| family | high_overlap | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 1.245 | 1.245 |
| family | high_overlap | g4e884445f747 | 1 | 0.0% | 0 | — | — | — | 1.244 | 1.244 |
| family | high_overlap | g0f1f108e1dd2 | 1 | 0.0% | 0 | — | — | — | 1.233 | 1.233 |
| family | high_overlap | g168106f405c4 | 1 | 0.0% | 0 | — | — | — | 1.226 | 1.226 |
| family | high_overlap | g248b933ebac4 | 1 | 0.0% | 0 | — | — | — | 1.221 | 1.221 |
| family | high_overlap | g255e3c4fa35a | 1 | 0.0% | 0 | — | — | — | 1.216 | 1.216 |
| family | high_overlap | gfaec2491df3d | 1 | 0.0% | 0 | — | — | — | 1.214 | 1.214 |
| family | high_overlap | g7b1a903b3936 | 1 | 0.0% | 0 | — | — | — | 1.199 | 1.199 |
| family | high_overlap | g94cba422b90d | 1 | 0.0% | 0 | — | — | — | 1.196 | 1.196 |
| family | high_overlap | ge2e3aa627554 | 1 | 0.0% | 0 | — | — | — | 1.189 | 1.189 |
| family | high_overlap | ge59ced6d4e80 | 1 | 0.0% | 0 | — | — | — | 1.189 | 1.189 |
| family | high_overlap | gf4f350e020d3 | 1 | 0.0% | 0 | — | — | — | 1.189 | 1.189 |
| family | high_overlap | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 1.177 | 1.177 |
| family | high_overlap | g6bb80bfa8395 | 1 | 0.0% | 0 | — | — | — | 1.163 | 1.163 |
| family | high_overlap | g583422b42d64 | 1 | 0.0% | 0 | — | — | — | 1.148 | 1.148 |
| family | high_overlap | g57837596eab6 | 1 | 0.0% | 0 | — | — | — | 1.145 | 1.145 |
| family | high_overlap | g8b6d70546810 | 1 | 0.0% | 0 | — | — | — | 1.123 | 1.123 |
| family | high_overlap | gd4e31fabe5a9 | 1 | 0.0% | 0 | — | — | — | 1.117 | 1.117 |
| family | high_overlap | g0f5ee06ebdbe | 1 | 0.0% | 0 | — | — | — | 1.112 | 1.112 |
| family | high_overlap | g0c7ffd0f6ea2 | 3 | 0.0% | 0 | — | — | — | 1.111 | 0.599 |
| family | high_overlap | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 1.067 | 1.067 |
| family | high_overlap | g1609c0d79fa8 | 1 | 0.0% | 0 | — | — | — | 0.982 | 0.982 |
| family | high_overlap | gcaf0a2345cce | 1 | 0.0% | 0 | — | — | — | 0.971 | 0.971 |
| family | high_overlap | ours | 1 | 0.0% | 0 | — | — | — | 0.953 | 0.953 |
| family | high_overlap | gee55e316dbe8 | 1 | 0.0% | 0 | — | — | — | 0.871 | 0.871 |
| family | high_overlap | g572fa7596b28 | 1 | 0.0% | 0 | — | — | — | 0.867 | 0.867 |
| family | high_overlap | g223432eee6af | 1 | 0.0% | 0 | — | — | — | 0.837 | 0.837 |
| family | high_overlap | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 0.837 | 0.837 |
| family | high_overlap | g2b9ab587d370 | 1 | 0.0% | 0 | — | — | — | 0.836 | 0.836 |
| family | high_overlap | g5ac3532bb208 | 3 | 0.0% | 0 | — | — | — | 0.818 | 0.210 |
| family | high_overlap | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 0.778 | 0.778 |
| family | high_overlap | g701147c87ce2 | 1 | 0.0% | 0 | — | — | — | 0.778 | 0.778 |
| family | high_overlap | gb1a428d9a32f | 1 | 0.0% | 0 | — | — | — | 0.778 | 0.778 |
| family | high_overlap | g259a54fec7a3 | 1 | 0.0% | 0 | — | — | — | 0.744 | 0.744 |
| family | high_overlap | g7bdb83750ef9 | 1 | 0.0% | 0 | — | — | — | 0.744 | 0.744 |
| family | high_overlap | blind_sol | 1 | 0.0% | 0 | — | — | — | 0.686 | 0.686 |
| family | high_overlap | g1f0d5b3c1a33 | 1 | 0.0% | 0 | — | — | — | 0.623 | 0.623 |
| family | high_overlap | gef16bf0785eb | 1 | 0.0% | 0 | — | — | — | 0.618 | 0.618 |
| family | high_overlap | gb5caf77f5822 | 2 | 0.0% | 0 | — | — | — | 0.612 | 0.376 |
| family | high_overlap | g3b36a454b385 | 1 | 0.0% | 0 | — | — | — | 0.599 | 0.599 |
| family | high_overlap | gf588eb311996 | 1 | 0.0% | 0 | — | — | — | 0.599 | 0.599 |
| family | high_overlap | blind_astra | 1 | 0.0% | 0 | — | — | — | 0.595 | 0.595 |
| family | high_overlap | g886a029ec202 | 1 | 0.0% | 0 | — | — | — | 0.581 | 0.581 |
| family | high_overlap | g95d662c298bf | 1 | 0.0% | 0 | — | — | — | 0.544 | 0.544 |
| family | high_overlap | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 0.528 | 0.528 |
| family | high_overlap | g93474726b931 | 1 | 0.0% | 0 | — | — | — | 0.426 | 0.426 |
| family | high_overlap | ge6ceae0c6d79 | 1 | 0.0% | 0 | — | — | — | 0.356 | 0.356 |
| family | high_overlap | ga8365ca4e4c3 | 1 | 0.0% | 0 | — | — | — | 0.297 | 0.297 |
| family | high_overlap | g15b4953cce47 | 1 | 0.0% | 0 | — | — | — | 0.243 | 0.243 |
| family | high_overlap | ge7ae55db23aa | 1 | 0.0% | 0 | — | — | — | 0.243 | 0.243 |
| family | high_overlap | g4d158a2dfebc | 3 | 0.0% | 0 | — | — | — | 0.098 | 0.011 |
| family | high_overlap | g94fce85cca67 | 1 | 0.0% | 0 | — | — | — | 0.017 | 0.017 |
| family | high_overlap | gb26de4b2df62 | 1 | 0.0% | 0 | — | — | — | 0.017 | 0.017 |
| family | high_overlap | g200099594a54 | 1 | 0.0% | 0 | — | — | — | 0.012 | 0.012 |
| family | high_overlap | g51b6e790575f | 1 | 0.0% | 0 | — | — | — | 0.012 | 0.012 |
| family | high_overlap | g749b777b6545 | 1 | 0.0% | 0 | — | — | — | 0.010 | 0.010 |
| family | high_overlap | g848ea671cbba | 1 | 0.0% | 0 | — | — | — | 0.007 | 0.007 |
| family | high_overlap | g3be3603d1c1f | 1 | 0.0% | 0 | — | — | — | 0.002 | 0.002 |
| family | high_overlap | gb6bb47ccedc0 | 1 | 0.0% | 0 | — | — | — | 0.002 | 0.002 |
| family | high_overlap | gce50290fc8e0 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | high_overlap | g5621b9e326d6 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | high_overlap | gdbbbed743d5d | 1 | 100.0% | 0 | — | — | — | 0.027 | 0.027 |
| family | huge_shelves | g57837596eab6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g6d4c97268581 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g583422b42d64 | 1 | 0.0% | 0 | — | — | — | 1.999 | 1.999 |
| family | huge_shelves | gba09dd7e3eda | 1 | 0.0% | 0 | — | — | — | 1.914 | 1.914 |
| family | huge_shelves | g94cba422b90d | 1 | 0.0% | 0 | — | — | — | 1.857 | 1.857 |
| family | huge_shelves | g74e63f85a972 | 1 | 0.0% | 0 | — | — | — | 1.801 | 1.801 |
| family | huge_shelves | gb850b4f3aa40 | 1 | 0.0% | 0 | — | — | — | 1.723 | 1.723 |
| family | huge_shelves | gcaf0a2345cce | 1 | 0.0% | 0 | — | — | — | 1.464 | 1.464 |
| family | huge_shelves | g21cd805732ec | 1 | 0.0% | 0 | — | — | — | 1.410 | 1.410 |
| family | huge_shelves | g8f50dc4be999 | 1 | 0.0% | 0 | — | — | — | 1.391 | 1.391 |
| family | huge_shelves | ge560b12768e7 | 1 | 0.0% | 0 | — | — | — | 1.312 | 1.312 |
| family | huge_shelves | gce50290fc8e0 | 1 | 0.0% | 0 | — | — | — | 1.312 | 1.312 |
| family | huge_shelves | g03232d275af5 | 1 | 0.0% | 0 | — | — | — | 1.242 | 1.242 |
| family | huge_shelves | g1f0d5b3c1a33 | 1 | 0.0% | 0 | — | — | — | 1.151 | 1.151 |
| family | huge_shelves | g3d905bfb41e2 | 1 | 0.0% | 0 | — | — | — | 1.094 | 1.094 |
| family | huge_shelves | g10f8a0c1f067 | 1 | 0.0% | 0 | — | — | — | 0.714 | 0.714 |
| family | huge_shelves | g7e0623967523 | 1 | 0.0% | 0 | — | — | — | 0.694 | 0.694 |
| family | huge_shelves | g9cb83a10289b | 1 | 0.0% | 0 | — | — | — | 0.636 | 0.636 |
| family | huge_shelves | g5ac3532bb208 | 1 | 0.0% | 0 | — | — | — | 0.401 | 0.401 |
| family | huge_shelves | g91d57514ac7e | 1 | 0.0% | 0 | — | — | — | 0.266 | 0.266 |
| family | huge_shelves | g4d158a2dfebc | 1 | 0.0% | 0 | — | — | — | 0.006 | 0.006 |
| family | huge_shelves | gd35e696b8e75 | 1 | 0.0% | 0 | — | — | — | 0.003 | 0.003 |
| family | many_small_zones | edge_refinance_portfolio | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | many_small_zones | g3d905bfb41e2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | many_small_zones | g57837596eab6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | many_small_zones | g583422b42d64 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | many_small_zones | g6d4c97268581 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | many_small_zones | g74e63f85a972 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | many_small_zones | rival_best | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | many_small_zones | gba09dd7e3eda | 1 | 0.0% | 0 | — | — | — | 1.996 | 1.996 |
| family | many_small_zones | g8f50dc4be999 | 1 | 0.0% | 0 | — | — | — | 1.733 | 1.733 |
| family | many_small_zones | g94cba422b90d | 1 | 0.0% | 0 | — | — | — | 1.728 | 1.728 |
| family | many_small_zones | gfdb81324e3b0 | 1 | 0.0% | 0 | — | — | — | 1.698 | 1.698 |
| family | many_small_zones | geadad39d73bd | 1 | 0.0% | 0 | — | — | — | 1.680 | 1.680 |
| family | many_small_zones | gea2a0c0e9834 | 1 | 0.0% | 0 | — | — | — | 1.595 | 1.595 |
| family | many_small_zones | blind_sol | 2 | 0.0% | 0 | — | — | — | 1.449 | 0.898 |
| family | many_small_zones | gb5caf77f5822 | 2 | 0.0% | 0 | — | — | — | 1.341 | 0.682 |
| family | many_small_zones | g101e81a9ead3 | 1 | 0.0% | 0 | — | — | — | 1.307 | 1.307 |
| family | many_small_zones | ged912156dd11 | 1 | 0.0% | 0 | — | — | — | 1.248 | 1.248 |
| family | many_small_zones | g8ea8f5be35c8 | 1 | 0.0% | 0 | — | — | — | 1.216 | 1.216 |
| family | many_small_zones | gba3dfe336c72 | 1 | 0.0% | 0 | — | — | — | 1.216 | 1.216 |
| family | many_small_zones | gd4e31fabe5a9 | 2 | 0.0% | 0 | — | — | — | 1.209 | 0.418 |
| family | many_small_zones | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 1.146 | 0.292 |
| family | many_small_zones | ours | 2 | 0.0% | 0 | — | — | — | 1.146 | 0.292 |
| family | many_small_zones | g9cb83a10289b | 1 | 0.0% | 0 | — | — | — | 1.141 | 1.141 |
| family | many_small_zones | gce50290fc8e0 | 1 | 0.0% | 0 | — | — | — | 1.131 | 1.131 |
| family | many_small_zones | g2df5d38129d3 | 1 | 0.0% | 0 | — | — | — | 1.090 | 1.090 |
| family | many_small_zones | g10f8a0c1f067 | 1 | 0.0% | 0 | — | — | — | 1.060 | 1.060 |
| family | many_small_zones | gadd5b16268c0 | 1 | 0.0% | 0 | — | — | — | 1.030 | 1.030 |
| family | many_small_zones | g1f0d5b3c1a33 | 3 | 0.0% | 0 | — | — | — | 0.998 | 0.455 |
| family | many_small_zones | g21cd805732ec | 1 | 0.0% | 0 | — | — | — | 0.987 | 0.987 |
| family | many_small_zones | gcaf0a2345cce | 1 | 0.0% | 0 | — | — | — | 0.892 | 0.892 |
| family | many_small_zones | gb850b4f3aa40 | 1 | 0.0% | 0 | — | — | — | 0.734 | 0.734 |
| family | many_small_zones | blind_astra | 1 | 0.0% | 0 | — | — | — | 0.725 | 0.725 |
| family | many_small_zones | g78f5a25f48c4 | 1 | 0.0% | 0 | — | — | — | 0.721 | 0.721 |
| family | many_small_zones | g140e147dfa8c | 1 | 0.0% | 0 | — | — | — | 0.671 | 0.671 |
| family | many_small_zones | g5ac3532bb208 | 2 | 0.0% | 0 | — | — | — | 0.594 | 0.187 |
| family | many_small_zones | g0c7ffd0f6ea2 | 1 | 0.0% | 0 | — | — | — | 0.549 | 0.549 |
| family | many_small_zones | g3ddefb906578 | 1 | 0.0% | 0 | — | — | — | 0.523 | 0.523 |
| family | many_small_zones | g4f10f2ea7b1c | 1 | 0.0% | 0 | — | — | — | 0.334 | 0.334 |
| family | many_small_zones | g1c92e5b32601 | 1 | 0.0% | 0 | — | — | — | 0.285 | 0.285 |
| family | many_small_zones | g4d158a2dfebc | 1 | 0.0% | 0 | — | — | — | 0.018 | 0.018 |
| family | many_small_zones | gd35e696b8e75 | 1 | 0.0% | 0 | — | — | — | 0.002 | 0.002 |
| family | many_small_zones | gb7fc744f8a8b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | no_overlap | blind_astra | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | blind_opus | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | blind_sol | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | gc9afee9f5535 | 39 | 0.0% | 0 | — | — | — | 1.483 | 0.840 |
| family | no_overlap | g9f149ba4c296 | 1 | 0.0% | 0 | — | — | — | 0.992 | 0.992 |
| family | no_overlap | g059d06ba24ff | 1 | 0.0% | 0 | — | — | — | 0.962 | 0.962 |
| family | no_overlap | gebc524248d82 | 1 | 0.0% | 0 | — | — | — | 0.962 | 0.962 |
| family | no_overlap | g18bafbd7611b | 1 | 0.0% | 0 | — | — | — | 0.908 | 0.908 |
| family | no_overlap | g9172f832cb1f | 1 | 0.0% | 0 | — | — | — | 0.908 | 0.908 |
| family | no_overlap | gb9d68555c5ce | 1 | 0.0% | 0 | — | — | — | 0.842 | 0.842 |
| family | no_overlap | g7dc45ecc8ded | 1 | 0.0% | 0 | — | — | — | 0.735 | 0.735 |
| family | no_overlap | g0c7ffd0f6ea2 | 1 | 0.0% | 0 | — | — | — | 0.422 | 0.422 |
| family | no_overlap | g3b36a454b385 | 1 | 0.0% | 0 | — | — | — | 0.422 | 0.422 |
| family | no_overlap | gf588eb311996 | 1 | 0.0% | 0 | — | — | — | 0.422 | 0.422 |
| family | no_overlap | g6a1b15ab06a9 | 1 | 0.0% | 0 | — | — | — | 0.344 | 0.344 |
| family | no_overlap | g5ac3532bb208 | 1 | 0.0% | 0 | — | — | — | 0.281 | 0.281 |
| family | no_overlap | g259a54fec7a3 | 1 | 0.0% | 0 | — | — | — | 0.276 | 0.276 |
| family | no_overlap | g7bdb83750ef9 | 1 | 0.0% | 0 | — | — | — | 0.276 | 0.276 |
| family | no_overlap | g15b4953cce47 | 1 | 0.0% | 0 | — | — | — | 0.273 | 0.273 |
| family | no_overlap | ge7ae55db23aa | 1 | 0.0% | 0 | — | — | — | 0.273 | 0.273 |
| family | no_overlap | g4d158a2dfebc | 1 | 0.0% | 0 | — | — | — | 0.004 | 0.004 |
| family | no_overlap | g200099594a54 | 1 | 0.0% | 0 | — | — | — | 0.003 | 0.003 |
| family | no_overlap | g51b6e790575f | 1 | 0.0% | 0 | — | — | — | 0.003 | 0.003 |
| family | no_overlap | g3be3603d1c1f | 1 | 0.0% | 0 | — | — | — | 0.001 | 0.001 |
| family | no_overlap | gb6bb47ccedc0 | 1 | 0.0% | 0 | — | — | — | 0.001 | 0.001 |
| family | no_overlap | g94fce85cca67 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | no_overlap | gb26de4b2df62 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | no_overlap | reference | 1 | 100.0% | 0 | — | — | — | 1.000 | 1.000 |
| family | one_supplier | edge_refinance_portfolio | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | rival_best | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 1.841 | 1.735 |
| family | one_supplier | ours | 2 | 0.0% | 0 | — | — | — | 1.841 | 1.735 |
| family | one_supplier | gce50290fc8e0 | 1 | 0.0% | 0 | — | — | — | 1.637 | 1.637 |
| family | one_supplier | g569c344fd250 | 1 | 0.0% | 0 | — | — | — | 1.461 | 1.461 |
| family | one_supplier | gd4e31fabe5a9 | 2 | 0.0% | 0 | — | — | — | 1.211 | 1.161 |
| family | one_supplier | ged912156dd11 | 1 | 0.0% | 0 | — | — | — | 1.202 | 1.202 |
| family | one_supplier | g101e81a9ead3 | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| family | one_supplier | g0c7ffd0f6ea2 | 2 | 0.0% | 0 | — | — | — | 1.090 | 0.939 |
| family | one_supplier | g78f5a25f48c4 | 1 | 0.0% | 0 | — | — | — | 1.060 | 1.060 |
| family | one_supplier | g2df5d38129d3 | 1 | 0.0% | 0 | — | — | — | 1.052 | 1.052 |
| family | one_supplier | g8ea8f5be35c8 | 1 | 0.0% | 0 | — | — | — | 1.052 | 1.052 |
| family | one_supplier | gfdb81324e3b0 | 1 | 0.0% | 0 | — | — | — | 1.038 | 1.038 |
| family | one_supplier | gcaf0a2345cce | 1 | 0.0% | 0 | — | — | — | 1.017 | 1.017 |
| family | one_supplier | gea2a0c0e9834 | 1 | 0.0% | 0 | — | — | — | 0.954 | 0.954 |
| family | one_supplier | gba3dfe336c72 | 1 | 0.0% | 0 | — | — | — | 0.930 | 0.930 |
| family | one_supplier | blind_sol | 1 | 0.0% | 0 | — | — | — | 0.930 | 0.930 |
| family | one_supplier | g140e147dfa8c | 1 | 0.0% | 0 | — | — | — | 0.896 | 0.896 |
| family | one_supplier | gef16bf0785eb | 1 | 0.0% | 0 | — | — | — | 0.874 | 0.874 |
| family | one_supplier | gb850b4f3aa40 | 1 | 0.0% | 0 | — | — | — | 0.794 | 0.794 |
| family | one_supplier | gba09dd7e3eda | 1 | 0.0% | 0 | — | — | — | 0.767 | 0.767 |
| family | one_supplier | g74e63f85a972 | 1 | 0.0% | 0 | — | — | — | 0.761 | 0.761 |
| family | one_supplier | g16e340027f28 | 1 | 0.0% | 0 | — | — | — | 0.681 | 0.681 |
| family | one_supplier | g1f0d5b3c1a33 | 2 | 0.0% | 0 | — | — | — | 0.661 | 0.175 |
| family | one_supplier | geadad39d73bd | 1 | 0.0% | 0 | — | — | — | 0.493 | 0.493 |
| family | one_supplier | g57837596eab6 | 1 | 0.0% | 0 | — | — | — | 0.493 | 0.493 |
| family | one_supplier | g94cba422b90d | 1 | 0.0% | 0 | — | — | — | 0.489 | 0.489 |
| family | one_supplier | gb5caf77f5822 | 2 | 0.0% | 0 | — | — | — | 0.487 | 0.200 |
| family | one_supplier | blind_astra | 1 | 0.0% | 0 | — | — | — | 0.483 | 0.483 |
| family | one_supplier | g6d4c97268581 | 1 | 0.0% | 0 | — | — | — | 0.478 | 0.478 |
| family | one_supplier | g583422b42d64 | 1 | 0.0% | 0 | — | — | — | 0.452 | 0.452 |
| family | one_supplier | g5ac3532bb208 | 2 | 0.0% | 0 | — | — | — | 0.335 | 0.314 |
| family | one_supplier | g2b9ab587d370 | 1 | 0.0% | 0 | — | — | — | 0.267 | 0.267 |
| family | one_supplier | g10f8a0c1f067 | 1 | 0.0% | 0 | — | — | — | 0.266 | 0.266 |
| family | one_supplier | g8f50dc4be999 | 1 | 0.0% | 0 | — | — | — | 0.264 | 0.264 |
| family | one_supplier | g21cd805732ec | 1 | 0.0% | 0 | — | — | — | 0.242 | 0.242 |
| family | one_supplier | g95d662c298bf | 1 | 0.0% | 0 | — | — | — | 0.216 | 0.216 |
| family | one_supplier | gc59ec49d21f7 | 1 | 0.0% | 0 | — | — | — | 0.030 | 0.030 |
| family | one_supplier | g78c2c4170c06 | 1 | 0.0% | 0 | — | — | — | 0.014 | 0.014 |
| family | one_supplier | gd35e696b8e75 | 1 | 0.0% | 0 | — | — | — | 0.011 | 0.011 |
| family | one_supplier | g4d158a2dfebc | 2 | 0.0% | 0 | — | — | — | 0.005 | 0.001 |
| family | one_supplier | gb7fc744f8a8b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | sampled | g059d06ba24ff | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g08a48f842098 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g18bafbd7611b | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g1cf4b3db9f24 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g36a0fea3d7b9 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g37336acaac04 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g6acca60b2dd6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g76c6ccdd8d94 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g77e24f66469d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g7bdb83750ef9 | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g7e27f8d7c7a2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g90918ff5630a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gb630814dadcb | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gb7d96ee08129 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gbe1d526da220 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gc21fde58df05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gce5189311803 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gd0487dcc2fdc | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gd1f22e8cd165 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ge78a6c531211 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gee2c7f10fbb4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gfabedec4e7bb | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gfbcf2c38d7df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gebc524248d82 | 6 | 0.0% | 0 | — | — | — | 1.958 | 1.750 |
| family | sampled | g9172f832cb1f | 5 | 0.0% | 0 | — | — | — | 1.906 | 1.528 |
| family | sampled | g3ddefb906578 | 3 | 0.0% | 0 | — | — | — | 1.876 | 1.627 |
| family | sampled | g3b44c5736d98 | 2 | 0.0% | 0 | — | — | — | 1.875 | 1.750 |
| family | sampled | rival_best | 9 | 0.0% | 0 | — | — | — | 1.815 | 1.245 |
| family | sampled | g273209dee1b4 | 2 | 0.0% | 0 | — | — | — | 1.760 | 1.521 |
| family | sampled | gf32c57ce98b0 | 2 | 0.0% | 0 | — | — | — | 1.760 | 1.521 |
| family | sampled | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 1.750 | 1.750 |
| family | sampled | g101e81a9ead3 | 4 | 0.0% | 3 | 1.00 | 100.0% | 100.0% | 1.747 | 1.128 |
| family | sampled | g439b151c80f6 | 2 | 0.0% | 0 | — | — | — | 1.728 | 1.456 |
| family | sampled | g28ff0ac8eb05 | 2 | 0.0% | 0 | — | — | — | 1.727 | 1.454 |
| family | sampled | g8b6d70546810 | 2 | 0.0% | 0 | — | — | — | 1.714 | 1.428 |
| family | sampled | gcaf0a2345cce | 6 | 0.0% | 0 | — | — | — | 1.700 | 1.003 |
| family | sampled | g7d093358898e | 2 | 0.0% | 0 | — | — | — | 1.700 | 1.400 |
| family | sampled | g756c6ba5d6df | 2 | 0.0% | 0 | — | — | — | 1.679 | 1.359 |
| family | sampled | g248b933ebac4 | 2 | 0.0% | 0 | — | — | — | 1.679 | 1.358 |
| family | sampled | ge2e3aa627554 | 2 | 0.0% | 0 | — | — | — | 1.676 | 1.352 |
| family | sampled | g259a54fec7a3 | 3 | 0.0% | 0 | — | — | — | 1.672 | 1.017 |
| family | sampled | g3b36a454b385 | 3 | 0.0% | 0 | — | — | — | 1.672 | 1.017 |
| family | sampled | gf588eb311996 | 3 | 0.0% | 0 | — | — | — | 1.672 | 1.017 |
| family | sampled | gb7d7d223046d | 2 | 0.0% | 0 | — | — | — | 1.670 | 1.341 |
| family | sampled | g051b6bca488d | 2 | 0.0% | 0 | — | — | — | 1.670 | 1.340 |
| family | sampled | g16e358f05ba1 | 2 | 0.0% | 0 | — | — | — | 1.670 | 1.340 |
| family | sampled | g8209b1aa0192 | 2 | 0.0% | 0 | — | — | — | 1.656 | 1.313 |
| family | sampled | g1268421dc304 | 2 | 0.0% | 0 | — | — | — | 1.653 | 1.306 |
| family | sampled | g46b1c9f55125 | 2 | 0.0% | 0 | — | — | — | 1.653 | 1.306 |
| family | sampled | g55f459033a05 | 2 | 0.0% | 0 | — | — | — | 1.653 | 1.306 |
| family | sampled | g5e8b6a337bef | 2 | 0.0% | 0 | — | — | — | 1.653 | 1.306 |
| family | sampled | g8615a2bf1353 | 2 | 0.0% | 0 | — | — | — | 1.653 | 1.306 |
| family | sampled | g880cefaca19a | 2 | 0.0% | 0 | — | — | — | 1.653 | 1.306 |
| family | sampled | gb11d613bac57 | 2 | 0.0% | 0 | — | — | — | 1.653 | 1.306 |
| family | sampled | gc0f267a93020 | 2 | 0.0% | 0 | — | — | — | 1.653 | 1.306 |
| family | sampled | gee71ba80d9b2 | 2 | 0.0% | 0 | — | — | — | 1.653 | 1.306 |
| family | sampled | gf481a4e5e1a8 | 2 | 0.0% | 0 | — | — | — | 1.653 | 1.306 |
| family | sampled | g655b74d37c8f | 2 | 0.0% | 0 | — | — | — | 1.652 | 1.304 |
| family | sampled | g7b1a903b3936 | 2 | 0.0% | 0 | — | — | — | 1.650 | 1.299 |
| family | sampled | g2b517deaf5e8 | 2 | 0.0% | 0 | — | — | — | 1.649 | 1.299 |
| family | sampled | gd499947de686 | 2 | 0.0% | 0 | — | — | — | 1.646 | 1.291 |
| family | sampled | g03232d275af5 | 3 | 0.0% | 0 | — | — | — | 1.646 | 1.340 |
| family | sampled | gfaec2491df3d | 2 | 0.0% | 0 | — | — | — | 1.645 | 1.290 |
| family | sampled | g57837596eab6 | 7 | 0.0% | 0 | — | — | — | 1.643 | 1.100 |
| family | sampled | g583422b42d64 | 7 | 0.0% | 0 | — | — | — | 1.642 | 1.082 |
| family | sampled | g74e63f85a972 | 7 | 0.0% | 0 | — | — | — | 1.636 | 0.921 |
| family | sampled | gd3e425a504c3 | 2 | 0.0% | 0 | — | — | — | 1.636 | 1.272 |
| family | sampled | g13925ddff1c4 | 2 | 0.0% | 0 | — | — | — | 1.634 | 1.268 |
| family | sampled | g28f4f8b0b2a0 | 2 | 0.0% | 0 | — | — | — | 1.634 | 1.268 |
| family | sampled | g0f1f108e1dd2 | 2 | 0.0% | 0 | — | — | — | 1.632 | 1.264 |
| family | sampled | gc9afee9f5535 | 28 | 0.0% | 0 | — | — | — | 1.631 | 0.342 |
| family | sampled | g8731cbae3c4b | 2 | 0.0% | 0 | — | — | — | 1.631 | 1.262 |
| family | sampled | g1135948b3515 | 2 | 0.0% | 0 | — | — | — | 1.624 | 1.247 |
| family | sampled | g63b2c1344e3c | 2 | 0.0% | 0 | — | — | — | 1.622 | 1.245 |
| family | sampled | gbdf8911661ac | 2 | 0.0% | 0 | — | — | — | 1.621 | 1.242 |
| family | sampled | gc101ef445d7b | 2 | 0.0% | 0 | — | — | — | 1.619 | 1.238 |
| family | sampled | g6c33b5a33e7f | 2 | 0.0% | 0 | — | — | — | 1.618 | 1.236 |
| family | sampled | g1a40f9b7b2f8 | 2 | 0.0% | 0 | — | — | — | 1.617 | 1.234 |
| family | sampled | g082ae461c1fd | 2 | 0.0% | 0 | — | — | — | 1.616 | 1.232 |
| family | sampled | g6bb80bfa8395 | 2 | 0.0% | 0 | — | — | — | 1.616 | 1.231 |
| family | sampled | g6fd547d550a3 | 2 | 0.0% | 0 | — | — | — | 1.609 | 1.219 |
| family | sampled | g995ff1c6e8e3 | 2 | 0.0% | 0 | — | — | — | 1.609 | 1.219 |
| family | sampled | gecb16761f302 | 2 | 0.0% | 0 | — | — | — | 1.609 | 1.219 |
| family | sampled | g03ab7fe2cb7b | 2 | 0.0% | 0 | — | — | — | 1.609 | 1.219 |
| family | sampled | g4e884445f747 | 2 | 0.0% | 0 | — | — | — | 1.609 | 1.219 |
| family | sampled | gadd5b16268c0 | 3 | 0.0% | 0 | — | — | — | 1.598 | 0.794 |
| family | sampled | g4974134c0609 | 2 | 0.0% | 0 | — | — | — | 1.597 | 1.194 |
| family | sampled | g0605fe721f1a | 2 | 0.0% | 0 | — | — | — | 1.597 | 1.194 |
| family | sampled | g701147c87ce2 | 2 | 0.0% | 0 | — | — | — | 1.597 | 1.194 |
| family | sampled | gb1a428d9a32f | 2 | 0.0% | 0 | — | — | — | 1.597 | 1.194 |
| family | sampled | g4f8532add8e4 | 2 | 0.0% | 0 | — | — | — | 1.594 | 1.188 |
| family | sampled | g2df5d38129d3 | 4 | 0.0% | 3 | 1.00 | 100.0% | 100.0% | 1.589 | 1.116 |
| family | sampled | gee55e316dbe8 | 2 | 0.0% | 0 | — | — | — | 1.588 | 1.177 |
| family | sampled | g3be3603d1c1f | 3 | 0.0% | 0 | — | — | — | 1.580 | 0.741 |
| family | sampled | gb6bb47ccedc0 | 3 | 0.0% | 0 | — | — | — | 1.580 | 0.741 |
| family | sampled | g241800c2d306 | 2 | 0.0% | 0 | — | — | — | 1.580 | 1.160 |
| family | sampled | gb0a1e38f4aaf | 2 | 0.0% | 0 | — | — | — | 1.570 | 1.140 |
| family | sampled | gba09dd7e3eda | 3 | 0.0% | 0 | — | — | — | 1.559 | 1.248 |
| family | sampled | gd6ca682f491f | 2 | 0.0% | 0 | — | — | — | 1.551 | 1.102 |
| family | sampled | g223432eee6af | 2 | 0.0% | 0 | — | — | — | 1.549 | 1.098 |
| family | sampled | g572fa7596b28 | 2 | 0.0% | 0 | — | — | — | 1.549 | 1.098 |
| family | sampled | geadad39d73bd | 6 | 0.0% | 3 | 1.00 | 100.0% | 100.0% | 1.548 | 0.994 |
| family | sampled | ge59ced6d4e80 | 2 | 0.0% | 0 | — | — | — | 1.537 | 1.075 |
| family | sampled | gf4f350e020d3 | 2 | 0.0% | 0 | — | — | — | 1.537 | 1.075 |
| family | sampled | g7dc45ecc8ded | 3 | 0.0% | 0 | — | — | — | 1.535 | 0.694 |
| family | sampled | gce50290fc8e0 | 6 | 0.0% | 0 | — | — | — | 1.534 | 0.893 |
| family | sampled | gef16bf0785eb | 3 | 0.0% | 0 | — | — | — | 1.526 | 0.577 |
| family | sampled | g94cba422b90d | 6 | 0.0% | 0 | — | — | — | 1.516 | 0.933 |
| family | sampled | ge4704b4f828a | 2 | 0.0% | 0 | — | — | — | 1.506 | 1.013 |
| family | sampled | g8ea8f5be35c8 | 4 | 0.0% | 3 | 1.00 | 100.0% | 100.0% | 1.490 | 0.904 |
| family | sampled | g1609c0d79fa8 | 2 | 0.0% | 0 | — | — | — | 1.473 | 0.946 |
| family | sampled | g4f10f2ea7b1c | 3 | 0.0% | 0 | — | — | — | 1.471 | 0.412 |
| family | sampled | ga77430b539b8 | 3 | 0.0% | 0 | — | — | — | 1.455 | 0.364 |
| family | sampled | edge_refinance_portfolio | 7 | 0.0% | 0 | — | — | — | 1.438 | 0.132 |
| family | sampled | g21cd805732ec | 6 | 0.0% | 0 | — | — | — | 1.434 | 0.658 |
| family | sampled | g7e0623967523 | 2 | 0.0% | 0 | — | — | — | 1.430 | 0.860 |
| family | sampled | g1d305d336a55 | 2 | 0.0% | 0 | — | — | — | 1.420 | 0.841 |
| family | sampled | gc5f952720b08 | 2 | 0.0% | 0 | — | — | — | 1.415 | 0.831 |
| family | sampled | g2b9ab587d370 | 3 | 0.0% | 0 | — | — | — | 1.413 | 0.240 |
| family | sampled | gb9d68555c5ce | 3 | 0.0% | 0 | — | — | — | 1.396 | 1.038 |
| family | sampled | gbb6f1757075c | 3 | 0.0% | 0 | — | — | — | 1.395 | 0.186 |
| family | sampled | gf88cd5903707 | 2 | 0.0% | 0 | — | — | — | 1.395 | 0.790 |
| family | sampled | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 1.389 | 1.389 |
| family | sampled | g06265f428fd6 | 2 | 0.0% | 0 | — | — | — | 1.380 | 0.759 |
| family | sampled | g6d4c97268581 | 4 | 0.0% | 0 | — | — | — | 1.373 | 1.088 |
| family | sampled | g1c92e5b32601 | 3 | 0.0% | 0 | — | — | — | 1.365 | 0.094 |
| family | sampled | g0c7ffd0f6ea2 | 17 | 0.0% | 0 | — | — | — | 1.360 | 0.226 |
| family | sampled | g95d662c298bf | 3 | 0.0% | 0 | — | — | — | 1.353 | 0.058 |
| family | sampled | g4f64ef39cc0e | 1 | 0.0% | 0 | — | — | — | 1.351 | 1.351 |
| family | sampled | g9cb83a10289b | 3 | 0.0% | 0 | — | — | — | 1.319 | 0.775 |
| family | sampled | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| family | sampled | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| family | sampled | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| family | sampled | g927fa6d620c0 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| family | sampled | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| family | sampled | g168106f405c4 | 1 | 0.0% | 0 | — | — | — | 1.305 | 1.305 |
| family | sampled | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 1.301 | 1.301 |
| family | sampled | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 1.293 | 1.293 |
| family | sampled | g8f50dc4be999 | 4 | 0.0% | 0 | — | — | — | 1.278 | 0.947 |
| family | sampled | gea2a0c0e9834 | 2 | 0.0% | 0 | — | — | — | 1.272 | 0.934 |
| family | sampled | ge7ae55db23aa | 4 | 0.0% | 0 | — | — | — | 1.267 | 0.327 |
| family | sampled | g8e1304176320 | 3 | 0.0% | 0 | — | — | — | 1.266 | 0.495 |
| family | sampled | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 1.264 | 1.264 |
| family | sampled | g5934c37c8c3b | 1 | 0.0% | 0 | — | — | — | 1.263 | 1.263 |
| family | sampled | g5f5156c4a76d | 3 | 0.0% | 0 | — | — | — | 1.243 | 0.631 |
| family | sampled | blind_astra | 11 | 0.0% | 0 | — | — | — | 1.243 | 0.113 |
| family | sampled | g0f5ee06ebdbe | 1 | 0.0% | 0 | — | — | — | 1.229 | 1.229 |
| family | sampled | g255e3c4fa35a | 2 | 0.0% | 0 | — | — | — | 1.224 | 0.447 |
| family | sampled | g0ad46ca2aeac | 1 | 0.0% | 0 | — | — | — | 1.214 | 1.214 |
| family | sampled | g3d905bfb41e2 | 3 | 0.0% | 0 | — | — | — | 1.204 | 0.762 |
| family | sampled | gfdb81324e3b0 | 2 | 0.0% | 0 | — | — | — | 1.184 | 0.835 |
| family | sampled | blind_sol | 8 | 0.0% | 0 | — | — | — | 1.168 | 0.206 |
| family | sampled | gba3dfe336c72 | 2 | 0.0% | 0 | — | — | — | 1.163 | 0.904 |
| family | sampled | g140e147dfa8c | 2 | 0.0% | 0 | — | — | — | 1.122 | 0.620 |
| family | sampled | g16e340027f28 | 4 | 0.0% | 0 | — | — | — | 1.113 | 0.009 |
| family | sampled | ga10d9c375e54 | 3 | 0.0% | 0 | — | — | — | 1.096 | 0.448 |
| family | sampled | g93474726b931 | 2 | 0.0% | 0 | — | — | — | 1.090 | 0.179 |
| family | sampled | ge6ceae0c6d79 | 2 | 0.0% | 0 | — | — | — | 1.089 | 0.177 |
| family | sampled | g15b4953cce47 | 4 | 0.0% | 0 | — | — | — | 1.083 | 0.004 |
| family | sampled | g78f5a25f48c4 | 2 | 0.0% | 0 | — | — | — | 1.073 | 0.940 |
| family | sampled | g5621b9e326d6 | 2 | 0.0% | 0 | — | — | — | 1.061 | 0.122 |
| family | sampled | gb5caf77f5822 | 11 | 0.0% | 0 | — | — | — | 1.058 | 0.022 |
| family | sampled | gd4e31fabe5a9 | 13 | 0.0% | 0 | — | — | — | 1.050 | 0.039 |
| family | sampled | g0db4229948d3 | 2 | 0.0% | 0 | — | — | — | 1.018 | 0.035 |
| family | sampled | ga8365ca4e4c3 | 2 | 0.0% | 0 | — | — | — | 1.018 | 0.035 |
| family | sampled | gc59ec49d21f7 | 4 | 0.0% | 0 | — | — | — | 1.014 | 0.004 |
| family | sampled | g848ea671cbba | 2 | 0.0% | 0 | — | — | — | 1.001 | 0.002 |
| family | sampled | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 0.968 | 0.968 |
| family | sampled | g5ac3532bb208 | 18 | 0.0% | 0 | — | — | — | 0.944 | 0.047 |
| family | sampled | g1f0d5b3c1a33 | 10 | 0.0% | 0 | — | — | — | 0.929 | 0.057 |
| family | sampled | g6a1b15ab06a9 | 3 | 0.0% | 0 | — | — | — | 0.882 | 0.310 |
| family | sampled | g569c344fd250 | 4 | 0.0% | 0 | — | — | — | 0.875 | 0.008 |
| family | sampled | ours | 7 | 0.0% | 0 | — | — | — | 0.866 | 0.218 |
| family | sampled | gb850b4f3aa40 | 4 | 0.0% | 0 | — | — | — | 0.846 | 0.394 |
| family | sampled | g91d57514ac7e | 3 | 0.0% | 0 | — | — | — | 0.814 | 0.195 |
| family | sampled | blind_opus | 7 | 0.0% | 0 | — | — | — | 0.796 | 0.080 |
| family | sampled | ged912156dd11 | 2 | 0.0% | 0 | — | — | — | 0.792 | 0.000 |
| family | sampled | g9f149ba4c296 | 3 | 0.0% | 0 | — | — | — | 0.789 | 0.001 |
| family | sampled | g10f8a0c1f067 | 4 | 0.0% | 0 | — | — | — | 0.777 | 0.059 |
| family | sampled | gd35e696b8e75 | 3 | 0.0% | 0 | — | — | — | 0.667 | 0.000 |
| family | sampled | gc925fe60422b | 3 | 0.0% | 0 | — | — | — | 0.667 | 0.000 |
| family | sampled | ge560b12768e7 | 3 | 0.0% | 0 | — | — | — | 0.483 | 0.015 |
| family | sampled | g94fce85cca67 | 3 | 0.0% | 0 | — | — | — | 0.469 | 0.003 |
| family | sampled | gb26de4b2df62 | 3 | 0.0% | 0 | — | — | — | 0.469 | 0.003 |
| family | sampled | g78c2c4170c06 | 4 | 0.0% | 0 | — | — | — | 0.468 | 0.000 |
| family | sampled | g51b6e790575f | 4 | 0.0% | 0 | — | — | — | 0.403 | 0.000 |
| family | sampled | g4d158a2dfebc | 20 | 0.0% | 0 | — | — | — | 0.402 | 0.000 |
| family | sampled | g886a029ec202 | 2 | 0.0% | 0 | — | — | — | 0.317 | 0.000 |
| family | sampled | g200099594a54 | 4 | 0.0% | 0 | — | — | — | 0.132 | 0.000 |
| family | sampled | g749b777b6545 | 2 | 0.0% | 0 | — | — | — | 0.009 | 0.003 |
| family | sampled | gb7fc744f8a8b | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | sampled | gdbbbed743d5d | 2 | 50.0% | 0 | — | — | — | 1.009 | 0.017 |
| family | sampled | reference | 8 | 37.5% | 0 | — | — | — | 0.431 | 0.013 |
| family | scarce_supply | blind_sol | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | edge_refinance_portfolio | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g0ad46ca2aeac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g0f5ee06ebdbe | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g1135948b3515 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g1268421dc304 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g13925ddff1c4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g168106f405c4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g1a40f9b7b2f8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g1f0d5b3c1a33 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g223432eee6af | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g241800c2d306 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g248b933ebac4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g273209dee1b4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g28f4f8b0b2a0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g28ff0ac8eb05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g2b517deaf5e8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g3b44c5736d98 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g46b1c9f55125 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g4e884445f747 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g4f64ef39cc0e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g4f8532add8e4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g55f459033a05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g572fa7596b28 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g57837596eab6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g583422b42d64 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g5934c37c8c3b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g5ac3532bb208 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g5e8b6a337bef | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g63b2c1344e3c | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g655b74d37c8f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g6bb80bfa8395 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g6c33b5a33e7f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g6fd547d550a3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g701147c87ce2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g74e63f85a972 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g756c6ba5d6df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g7b1a903b3936 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g7d093358898e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g8209b1aa0192 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g8615a2bf1353 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g8731cbae3c4b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g880cefaca19a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g8b6d70546810 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g9172f832cb1f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g927fa6d620c0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g94cba422b90d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g995ff1c6e8e3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gb11d613bac57 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gb1a428d9a32f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gb7d7d223046d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gc0f267a93020 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gc101ef445d7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gc9afee9f5535 | 4 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gcaf0a2345cce | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gd3e425a504c3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gd499947de686 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | ge2e3aa627554 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | geadad39d73bd | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gebc524248d82 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gecb16761f302 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gee55e316dbe8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gee71ba80d9b2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gf32c57ce98b0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gf481a4e5e1a8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gfaec2491df3d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | rival_best | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g0f1f108e1dd2 | 1 | 0.0% | 0 | — | — | — | 1.910 | 1.910 |
| family | scarce_supply | gce50290fc8e0 | 1 | 0.0% | 0 | — | — | — | 1.851 | 1.851 |
| family | scarce_supply | gb0a1e38f4aaf | 1 | 0.0% | 0 | — | — | — | 1.820 | 1.820 |
| family | scarce_supply | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 1.777 | 1.777 |
| family | scarce_supply | g0c7ffd0f6ea2 | 2 | 0.0% | 0 | — | — | — | 1.602 | 1.203 |
| family | scarce_supply | g255e3c4fa35a | 1 | 0.0% | 0 | — | — | — | 1.498 | 1.498 |
| family | scarce_supply | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 1.401 | 1.401 |
| family | scarce_supply | gb5caf77f5822 | 1 | 0.0% | 0 | — | — | — | 1.321 | 1.321 |
| family | scarce_supply | ge59ced6d4e80 | 1 | 0.0% | 0 | — | — | — | 1.320 | 1.320 |
| family | scarce_supply | gf4f350e020d3 | 1 | 0.0% | 0 | — | — | — | 1.320 | 1.320 |
| family | scarce_supply | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| family | scarce_supply | g1609c0d79fa8 | 1 | 0.0% | 0 | — | — | — | 1.183 | 1.183 |
| family | scarce_supply | g1d305d336a55 | 1 | 0.0% | 0 | — | — | — | 1.114 | 1.114 |
| family | scarce_supply | g3ddefb906578 | 1 | 0.0% | 0 | — | — | — | 1.029 | 1.029 |
| family | scarce_supply | g4974134c0609 | 1 | 0.0% | 0 | — | — | — | 1.027 | 1.027 |
| family | scarce_supply | gadd5b16268c0 | 1 | 0.0% | 0 | — | — | — | 0.886 | 0.886 |
| family | scarce_supply | gd4e31fabe5a9 | 2 | 0.0% | 0 | — | — | — | 0.819 | 0.209 |
| family | scarce_supply | g93474726b931 | 1 | 0.0% | 0 | — | — | — | 0.696 | 0.696 |
| family | scarce_supply | gc5f952720b08 | 1 | 0.0% | 0 | — | — | — | 0.595 | 0.595 |
| family | scarce_supply | ga10d9c375e54 | 1 | 0.0% | 0 | — | — | — | 0.570 | 0.570 |
| family | scarce_supply | ge6ceae0c6d79 | 1 | 0.0% | 0 | — | — | — | 0.563 | 0.563 |
| family | scarce_supply | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 0.476 | 0.476 |
| family | scarce_supply | g8e1304176320 | 1 | 0.0% | 0 | — | — | — | 0.401 | 0.401 |
| family | scarce_supply | g5f5156c4a76d | 1 | 0.0% | 0 | — | — | — | 0.309 | 0.309 |
| family | scarce_supply | g4f10f2ea7b1c | 1 | 0.0% | 0 | — | — | — | 0.259 | 0.259 |
| family | scarce_supply | g1c92e5b32601 | 1 | 0.0% | 0 | — | — | — | 0.237 | 0.237 |
| family | scarce_supply | g4d158a2dfebc | 2 | 0.0% | 0 | — | — | — | 0.128 | 0.077 |
| family | scarce_supply | ga8365ca4e4c3 | 1 | 0.0% | 0 | — | — | — | 0.036 | 0.036 |
| family | scarce_supply | g749b777b6545 | 1 | 0.0% | 0 | — | — | — | 0.013 | 0.013 |
| family | scarce_supply | g848ea671cbba | 1 | 0.0% | 0 | — | — | — | 0.011 | 0.011 |
| family | scarce_supply | g21cd805732ec | 1 | 0.0% | 0 | — | — | — | 0.004 | 0.004 |
| family | scarce_supply | g5621b9e326d6 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | scarce_supply | g886a029ec202 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | scarce_supply | reference | 1 | 100.0% | 0 | — | — | — | 0.122 | 0.122 |
| family | scarce_supply | gdbbbed743d5d | 1 | 100.0% | 0 | — | — | — | 0.032 | 0.032 |
| family | tiny_shelves | ours | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | tiny_shelves | ga77430b539b8 | 2 | 0.0% | 0 | — | — | — | 1.715 | 1.430 |
| family | tiny_shelves | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 1.514 | 1.028 |
| family | tiny_shelves | gb5caf77f5822 | 2 | 0.0% | 0 | — | — | — | 1.436 | 0.871 |
| family | tiny_shelves | g7dc45ecc8ded | 1 | 0.0% | 0 | — | — | — | 1.427 | 1.427 |
| family | tiny_shelves | g0c7ffd0f6ea2 | 3 | 0.0% | 0 | — | — | — | 1.418 | 0.823 |
| family | tiny_shelves | g03232d275af5 | 1 | 0.0% | 0 | — | — | — | 1.416 | 1.416 |
| family | tiny_shelves | g1f0d5b3c1a33 | 2 | 0.0% | 0 | — | — | — | 1.413 | 0.826 |
| family | tiny_shelves | gb9d68555c5ce | 1 | 0.0% | 0 | — | — | — | 1.379 | 1.379 |
| family | tiny_shelves | g3d905bfb41e2 | 1 | 0.0% | 0 | — | — | — | 1.377 | 1.377 |
| family | tiny_shelves | g569c344fd250 | 1 | 0.0% | 0 | — | — | — | 1.374 | 1.374 |
| family | tiny_shelves | ge560b12768e7 | 1 | 0.0% | 0 | — | — | — | 1.352 | 1.352 |
| family | tiny_shelves | gd4e31fabe5a9 | 4 | 0.0% | 0 | — | — | — | 1.341 | 0.678 |
| family | tiny_shelves | gadd5b16268c0 | 1 | 0.0% | 0 | — | — | — | 1.326 | 1.326 |
| family | tiny_shelves | gce50290fc8e0 | 1 | 0.0% | 0 | — | — | — | 1.283 | 1.283 |
| family | tiny_shelves | gd978de76fa6a | 1 | 0.0% | 0 | — | — | — | 1.283 | 1.283 |
| family | tiny_shelves | g583422b42d64 | 1 | 0.0% | 0 | — | — | — | 1.197 | 1.197 |
| family | tiny_shelves | gca7047b23b37 | 1 | 0.0% | 0 | — | — | — | 1.197 | 1.197 |
| family | tiny_shelves | g57837596eab6 | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| family | tiny_shelves | ga8761adbf3ed | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| family | tiny_shelves | gbbbc71f6a891 | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| family | tiny_shelves | g73079dcdfbbe | 1 | 0.0% | 0 | — | — | — | 1.192 | 1.192 |
| family | tiny_shelves | gcaf0a2345cce | 1 | 0.0% | 0 | — | — | — | 1.192 | 1.192 |
| family | tiny_shelves | g74e63f85a972 | 1 | 0.0% | 0 | — | — | — | 1.099 | 1.099 |
| family | tiny_shelves | g2b9ab587d370 | 1 | 0.0% | 0 | — | — | — | 1.091 | 1.091 |
| family | tiny_shelves | g8e1304176320 | 2 | 0.0% | 0 | — | — | — | 1.050 | 1.030 |
| family | tiny_shelves | g059d06ba24ff | 1 | 0.0% | 0 | — | — | — | 1.028 | 1.028 |
| family | tiny_shelves | gebc524248d82 | 1 | 0.0% | 0 | — | — | — | 1.028 | 1.028 |
| family | tiny_shelves | g21cd805732ec | 1 | 0.0% | 0 | — | — | — | 1.008 | 1.008 |
| family | tiny_shelves | g3192232c58b1 | 1 | 0.0% | 0 | — | — | — | 1.008 | 1.008 |
| family | tiny_shelves | g18bafbd7611b | 1 | 0.0% | 0 | — | — | — | 0.996 | 0.996 |
| family | tiny_shelves | g9172f832cb1f | 1 | 0.0% | 0 | — | — | — | 0.996 | 0.996 |
| family | tiny_shelves | gc8da04de08b6 | 1 | 0.0% | 0 | — | — | — | 0.992 | 0.992 |
| family | tiny_shelves | g4d55404ad6da | 1 | 0.0% | 0 | — | — | — | 0.989 | 0.989 |
| family | tiny_shelves | g94cba422b90d | 1 | 0.0% | 0 | — | — | — | 0.989 | 0.989 |
| family | tiny_shelves | g24fd1ca961d2 | 1 | 0.0% | 0 | — | — | — | 0.981 | 0.981 |
| family | tiny_shelves | g4b3dd6907461 | 1 | 0.0% | 0 | — | — | — | 0.978 | 0.978 |
| family | tiny_shelves | g9cb83a10289b | 1 | 0.0% | 0 | — | — | — | 0.940 | 0.940 |
| family | tiny_shelves | ga10d9c375e54 | 2 | 0.0% | 0 | — | — | — | 0.938 | 0.759 |
| family | tiny_shelves | g16e340027f28 | 1 | 0.0% | 0 | — | — | — | 0.927 | 0.927 |
| family | tiny_shelves | g3ddefb906578 | 1 | 0.0% | 0 | — | — | — | 0.922 | 0.922 |
| family | tiny_shelves | g3b36a454b385 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | tiny_shelves | gf588eb311996 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | tiny_shelves | g6a1b15ab06a9 | 1 | 0.0% | 0 | — | — | — | 0.776 | 0.776 |
| family | tiny_shelves | g5ac3532bb208 | 2 | 0.0% | 0 | — | — | — | 0.767 | 0.587 |
| family | tiny_shelves | g91d57514ac7e | 1 | 0.0% | 0 | — | — | — | 0.763 | 0.763 |
| family | tiny_shelves | g259a54fec7a3 | 1 | 0.0% | 0 | — | — | — | 0.722 | 0.722 |
| family | tiny_shelves | g7bdb83750ef9 | 1 | 0.0% | 0 | — | — | — | 0.722 | 0.722 |
| family | tiny_shelves | g1c92e5b32601 | 1 | 0.0% | 0 | — | — | — | 0.692 | 0.692 |
| family | tiny_shelves | gef16bf0785eb | 1 | 0.0% | 0 | — | — | — | 0.650 | 0.650 |
| family | tiny_shelves | g9f149ba4c296 | 1 | 0.0% | 0 | — | — | — | 0.621 | 0.621 |
| family | tiny_shelves | g15b4953cce47 | 1 | 0.0% | 0 | — | — | — | 0.587 | 0.587 |
| family | tiny_shelves | ge7ae55db23aa | 1 | 0.0% | 0 | — | — | — | 0.587 | 0.587 |
| family | tiny_shelves | g4f10f2ea7b1c | 1 | 0.0% | 0 | — | — | — | 0.560 | 0.560 |
| family | tiny_shelves | g5f5156c4a76d | 2 | 0.0% | 0 | — | — | — | 0.546 | 0.425 |
| family | tiny_shelves | gbb6f1757075c | 2 | 0.0% | 0 | — | — | — | 0.527 | 0.484 |
| family | tiny_shelves | g95d662c298bf | 1 | 0.0% | 0 | — | — | — | 0.512 | 0.512 |
| family | tiny_shelves | g103ae30630b1 | 1 | 0.0% | 0 | — | — | — | 0.461 | 0.461 |
| family | tiny_shelves | gc925fe60422b | 2 | 0.0% | 0 | — | — | — | 0.090 | 0.056 |
| family | tiny_shelves | gc59ec49d21f7 | 1 | 0.0% | 0 | — | — | — | 0.063 | 0.063 |
| family | tiny_shelves | g4d158a2dfebc | 2 | 0.0% | 0 | — | — | — | 0.031 | 0.005 |
| family | tiny_shelves | g78c2c4170c06 | 1 | 0.0% | 0 | — | — | — | 0.006 | 0.006 |
| family | tiny_shelves | g200099594a54 | 1 | 0.0% | 0 | — | — | — | 0.005 | 0.005 |
| family | tiny_shelves | g51b6e790575f | 1 | 0.0% | 0 | — | — | — | 0.005 | 0.005 |
| family | tiny_shelves | g3be3603d1c1f | 1 | 0.0% | 0 | — | — | — | 0.003 | 0.003 |
| family | tiny_shelves | gb6bb47ccedc0 | 1 | 0.0% | 0 | — | — | — | 0.003 | 0.003 |
| family | tiny_shelves | g94fce85cca67 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | tiny_shelves | gb26de4b2df62 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | g3b44c5736d98 | 1 | 0.0% | 0 | — | — | — | 1.750 | 1.750 |
| field | blind | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 1.750 | 1.750 |
| field | blind | g101e81a9ead3 | 3 | 0.0% | 3 | 1.00 | 100.0% | 100.0% | 1.663 | 1.128 |
| field | blind | g3ddefb906578 | 1 | 0.0% | 0 | — | — | — | 1.627 | 1.627 |
| field | blind | g273209dee1b4 | 1 | 0.0% | 0 | — | — | — | 1.521 | 1.521 |
| field | blind | gf32c57ce98b0 | 1 | 0.0% | 0 | — | — | — | 1.521 | 1.521 |
| field | blind | g9172f832cb1f | 3 | 0.0% | 0 | — | — | — | 1.479 | 0.908 |
| field | blind | g03232d275af5 | 2 | 0.0% | 0 | — | — | — | 1.468 | 1.340 |
| field | blind | g439b151c80f6 | 1 | 0.0% | 0 | — | — | — | 1.456 | 1.456 |
| field | blind | g18bafbd7611b | 2 | 0.0% | 0 | — | — | — | 1.454 | 0.908 |
| field | blind | g28ff0ac8eb05 | 1 | 0.0% | 0 | — | — | — | 1.454 | 1.454 |
| field | blind | g2df5d38129d3 | 3 | 0.0% | 3 | 1.00 | 100.0% | 100.0% | 1.451 | 1.116 |
| field | blind | g8b6d70546810 | 1 | 0.0% | 0 | — | — | — | 1.428 | 1.428 |
| field | blind | gcaf0a2345cce | 3 | 0.0% | 0 | — | — | — | 1.400 | 1.003 |
| field | blind | g7d093358898e | 1 | 0.0% | 0 | — | — | — | 1.400 | 1.400 |
| field | blind | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 1.389 | 1.389 |
| field | blind | g756c6ba5d6df | 1 | 0.0% | 0 | — | — | — | 1.359 | 1.359 |
| field | blind | g248b933ebac4 | 1 | 0.0% | 0 | — | — | — | 1.358 | 1.358 |
| field | blind | ge2e3aa627554 | 1 | 0.0% | 0 | — | — | — | 1.352 | 1.352 |
| field | blind | g4f64ef39cc0e | 1 | 0.0% | 0 | — | — | — | 1.351 | 1.351 |
| field | blind | gb7d7d223046d | 1 | 0.0% | 0 | — | — | — | 1.341 | 1.341 |
| field | blind | g051b6bca488d | 1 | 0.0% | 0 | — | — | — | 1.340 | 1.340 |
| field | blind | g16e358f05ba1 | 1 | 0.0% | 0 | — | — | — | 1.340 | 1.340 |
| field | blind | gba09dd7e3eda | 2 | 0.0% | 0 | — | — | — | 1.338 | 1.248 |
| field | blind | geadad39d73bd | 4 | 0.0% | 3 | 1.00 | 100.0% | 100.0% | 1.322 | 0.994 |
| field | blind | gebc524248d82 | 3 | 0.0% | 0 | — | — | — | 1.322 | 0.962 |
| field | blind | g8ea8f5be35c8 | 3 | 0.0% | 3 | 1.00 | 100.0% | 100.0% | 1.320 | 0.904 |
| field | blind | g8209b1aa0192 | 1 | 0.0% | 0 | — | — | — | 1.313 | 1.313 |
| field | blind | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | blind | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | blind | g1268421dc304 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | blind | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | blind | g46b1c9f55125 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | blind | g55f459033a05 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | blind | g5e8b6a337bef | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | blind | g8615a2bf1353 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | blind | g880cefaca19a | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | blind | g927fa6d620c0 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | blind | gb11d613bac57 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | blind | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | blind | gc0f267a93020 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | blind | gee71ba80d9b2 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | blind | gf481a4e5e1a8 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | blind | g168106f405c4 | 1 | 0.0% | 0 | — | — | — | 1.305 | 1.305 |
| field | blind | g655b74d37c8f | 1 | 0.0% | 0 | — | — | — | 1.304 | 1.304 |
| field | blind | g7dc45ecc8ded | 2 | 0.0% | 0 | — | — | — | 1.303 | 0.694 |
| field | blind | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 1.301 | 1.301 |
| field | blind | g7b1a903b3936 | 1 | 0.0% | 0 | — | — | — | 1.299 | 1.299 |
| field | blind | g2b517deaf5e8 | 1 | 0.0% | 0 | — | — | — | 1.299 | 1.299 |
| field | blind | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 1.293 | 1.293 |
| field | blind | gd499947de686 | 1 | 0.0% | 0 | — | — | — | 1.291 | 1.291 |
| field | blind | gfaec2491df3d | 1 | 0.0% | 0 | — | — | — | 1.290 | 1.290 |
| field | blind | gea2a0c0e9834 | 2 | 0.0% | 0 | — | — | — | 1.272 | 0.934 |
| field | blind | gd3e425a504c3 | 1 | 0.0% | 0 | — | — | — | 1.272 | 1.272 |
| field | blind | g13925ddff1c4 | 1 | 0.0% | 0 | — | — | — | 1.268 | 1.268 |
| field | blind | g28f4f8b0b2a0 | 1 | 0.0% | 0 | — | — | — | 1.268 | 1.268 |
| field | blind | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 1.264 | 1.264 |
| field | blind | g0f1f108e1dd2 | 1 | 0.0% | 0 | — | — | — | 1.264 | 1.264 |
| field | blind | g5934c37c8c3b | 1 | 0.0% | 0 | — | — | — | 1.263 | 1.263 |
| field | blind | g8731cbae3c4b | 1 | 0.0% | 0 | — | — | — | 1.262 | 1.262 |
| field | blind | g1135948b3515 | 1 | 0.0% | 0 | — | — | — | 1.247 | 1.247 |
| field | blind | g63b2c1344e3c | 1 | 0.0% | 0 | — | — | — | 1.245 | 1.245 |
| field | blind | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 1.242 | 1.242 |
| field | blind | gc101ef445d7b | 1 | 0.0% | 0 | — | — | — | 1.238 | 1.238 |
| field | blind | g6c33b5a33e7f | 1 | 0.0% | 0 | — | — | — | 1.236 | 1.236 |
| field | blind | g1a40f9b7b2f8 | 1 | 0.0% | 0 | — | — | — | 1.234 | 1.234 |
| field | blind | g082ae461c1fd | 1 | 0.0% | 0 | — | — | — | 1.232 | 1.232 |
| field | blind | g6bb80bfa8395 | 1 | 0.0% | 0 | — | — | — | 1.231 | 1.231 |
| field | blind | g0f5ee06ebdbe | 1 | 0.0% | 0 | — | — | — | 1.229 | 1.229 |
| field | blind | g16e340027f28 | 2 | 0.0% | 0 | — | — | — | 1.221 | 0.694 |
| field | blind | g6fd547d550a3 | 1 | 0.0% | 0 | — | — | — | 1.219 | 1.219 |
| field | blind | g995ff1c6e8e3 | 1 | 0.0% | 0 | — | — | — | 1.219 | 1.219 |
| field | blind | gecb16761f302 | 1 | 0.0% | 0 | — | — | — | 1.219 | 1.219 |
| field | blind | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 1.219 | 1.219 |
| field | blind | g4e884445f747 | 1 | 0.0% | 0 | — | — | — | 1.219 | 1.219 |
| field | blind | g0ad46ca2aeac | 1 | 0.0% | 0 | — | — | — | 1.214 | 1.214 |
| field | blind | g4974134c0609 | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| field | blind | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| field | blind | g701147c87ce2 | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| field | blind | gb1a428d9a32f | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| field | blind | g4f8532add8e4 | 1 | 0.0% | 0 | — | — | — | 1.188 | 1.188 |
| field | blind | gfdb81324e3b0 | 2 | 0.0% | 0 | — | — | — | 1.184 | 0.835 |
| field | blind | gee55e316dbe8 | 1 | 0.0% | 0 | — | — | — | 1.177 | 1.177 |
| field | blind | g57837596eab6 | 3 | 0.0% | 0 | — | — | — | 1.168 | 1.100 |
| field | blind | g583422b42d64 | 3 | 0.0% | 0 | — | — | — | 1.165 | 1.082 |
| field | blind | g6d4c97268581 | 3 | 0.0% | 0 | — | — | — | 1.164 | 1.088 |
| field | blind | gba3dfe336c72 | 2 | 0.0% | 0 | — | — | — | 1.163 | 0.904 |
| field | blind | g241800c2d306 | 1 | 0.0% | 0 | — | — | — | 1.160 | 1.160 |
| field | blind | g74e63f85a972 | 3 | 0.0% | 0 | — | — | — | 1.151 | 0.921 |
| field | blind | gb0a1e38f4aaf | 1 | 0.0% | 0 | — | — | — | 1.140 | 1.140 |
| field | blind | gc9afee9f5535 | 4 | 0.0% | 0 | — | — | — | 1.126 | 0.953 |
| field | blind | g140e147dfa8c | 2 | 0.0% | 0 | — | — | — | 1.122 | 0.620 |
| field | blind | g059d06ba24ff | 2 | 0.0% | 0 | — | — | — | 1.107 | 0.962 |
| field | blind | gd6ca682f491f | 1 | 0.0% | 0 | — | — | — | 1.102 | 1.102 |
| field | blind | g223432eee6af | 1 | 0.0% | 0 | — | — | — | 1.098 | 1.098 |
| field | blind | g572fa7596b28 | 1 | 0.0% | 0 | — | — | — | 1.098 | 1.098 |
| field | blind | gb9d68555c5ce | 2 | 0.0% | 0 | — | — | — | 1.094 | 1.038 |
| field | blind | ge59ced6d4e80 | 1 | 0.0% | 0 | — | — | — | 1.075 | 1.075 |
| field | blind | gf4f350e020d3 | 1 | 0.0% | 0 | — | — | — | 1.075 | 1.075 |
| field | blind | g78f5a25f48c4 | 2 | 0.0% | 0 | — | — | — | 1.073 | 0.940 |
| field | blind | gce50290fc8e0 | 3 | 0.0% | 0 | — | — | — | 1.067 | 0.893 |
| field | blind | g8f50dc4be999 | 3 | 0.0% | 0 | — | — | — | 1.037 | 0.947 |
| field | blind | g94cba422b90d | 3 | 0.0% | 0 | — | — | — | 1.033 | 0.933 |
| field | blind | ge4704b4f828a | 1 | 0.0% | 0 | — | — | — | 1.013 | 1.013 |
| field | blind | g9cb83a10289b | 2 | 0.0% | 0 | — | — | — | 0.979 | 0.775 |
| field | blind | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 0.968 | 0.968 |
| field | blind | ours | 1 | 0.0% | 0 | — | — | — | 0.953 | 0.953 |
| field | blind | g1609c0d79fa8 | 1 | 0.0% | 0 | — | — | — | 0.946 | 0.946 |
| field | blind | g8e1304176320 | 2 | 0.0% | 0 | — | — | — | 0.898 | 0.495 |
| field | blind | g21cd805732ec | 3 | 0.0% | 0 | — | — | — | 0.868 | 0.658 |
| field | blind | g5f5156c4a76d | 2 | 0.0% | 0 | — | — | — | 0.865 | 0.631 |
| field | blind | g7e0623967523 | 1 | 0.0% | 0 | — | — | — | 0.860 | 0.860 |
| field | blind | g0c7ffd0f6ea2 | 4 | 0.0% | 0 | — | — | — | 0.853 | 0.422 |
| field | blind | g1d305d336a55 | 1 | 0.0% | 0 | — | — | — | 0.841 | 0.841 |
| field | blind | gc5f952720b08 | 1 | 0.0% | 0 | — | — | — | 0.831 | 0.831 |
| field | blind | g3d905bfb41e2 | 2 | 0.0% | 0 | — | — | — | 0.807 | 0.762 |
| field | blind | gadd5b16268c0 | 1 | 0.0% | 0 | — | — | — | 0.794 | 0.794 |
| field | blind | ged912156dd11 | 2 | 0.0% | 0 | — | — | — | 0.792 | 0.000 |
| field | blind | gf88cd5903707 | 1 | 0.0% | 0 | — | — | — | 0.790 | 0.790 |
| field | blind | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 0.759 | 0.759 |
| field | blind | g569c344fd250 | 2 | 0.0% | 0 | — | — | — | 0.745 | 0.740 |
| field | blind | ge560b12768e7 | 2 | 0.0% | 0 | — | — | — | 0.716 | 0.692 |
| field | blind | gd4e31fabe5a9 | 3 | 0.0% | 0 | — | — | — | 0.703 | 0.151 |
| field | blind | blind_sol | 1 | 0.0% | 0 | — | — | — | 0.686 | 0.686 |
| field | blind | ga10d9c375e54 | 2 | 0.0% | 0 | — | — | — | 0.643 | 0.448 |
| field | blind | g886a029ec202 | 1 | 0.0% | 0 | — | — | — | 0.634 | 0.634 |
| field | blind | blind_astra | 1 | 0.0% | 0 | — | — | — | 0.595 | 0.595 |
| field | blind | gef16bf0785eb | 1 | 0.0% | 0 | — | — | — | 0.577 | 0.577 |
| field | blind | g3b36a454b385 | 2 | 0.0% | 0 | — | — | — | 0.510 | 0.422 |
| field | blind | gf588eb311996 | 2 | 0.0% | 0 | — | — | — | 0.510 | 0.422 |
| field | blind | g259a54fec7a3 | 2 | 0.0% | 0 | — | — | — | 0.510 | 0.276 |
| field | blind | g7bdb83750ef9 | 2 | 0.0% | 0 | — | — | — | 0.510 | 0.276 |
| field | blind | gb850b4f3aa40 | 3 | 0.0% | 0 | — | — | — | 0.461 | 0.394 |
| field | blind | g255e3c4fa35a | 1 | 0.0% | 0 | — | — | — | 0.447 | 0.447 |
| field | blind | g4f10f2ea7b1c | 1 | 0.0% | 0 | — | — | — | 0.412 | 0.412 |
| field | blind | gb5caf77f5822 | 2 | 0.0% | 0 | — | — | — | 0.396 | 0.376 |
| field | blind | g10f8a0c1f067 | 3 | 0.0% | 0 | — | — | — | 0.369 | 0.059 |
| field | blind | ga77430b539b8 | 1 | 0.0% | 0 | — | — | — | 0.364 | 0.364 |
| field | blind | g6a1b15ab06a9 | 2 | 0.0% | 0 | — | — | — | 0.323 | 0.310 |
| field | blind | g1f0d5b3c1a33 | 3 | 0.0% | 0 | — | — | — | 0.262 | 0.057 |
| field | blind | g15b4953cce47 | 2 | 0.0% | 0 | — | — | — | 0.258 | 0.243 |
| field | blind | ge7ae55db23aa | 2 | 0.0% | 0 | — | — | — | 0.258 | 0.243 |
| field | blind | g2b9ab587d370 | 1 | 0.0% | 0 | — | — | — | 0.240 | 0.240 |
| field | blind | g91d57514ac7e | 2 | 0.0% | 0 | — | — | — | 0.221 | 0.195 |
| field | blind | gbb6f1757075c | 1 | 0.0% | 0 | — | — | — | 0.186 | 0.186 |
| field | blind | g9f149ba4c296 | 2 | 0.0% | 0 | — | — | — | 0.184 | 0.001 |
| field | blind | g93474726b931 | 1 | 0.0% | 0 | — | — | — | 0.179 | 0.179 |
| field | blind | ge6ceae0c6d79 | 1 | 0.0% | 0 | — | — | — | 0.177 | 0.177 |
| field | blind | g5ac3532bb208 | 5 | 0.0% | 0 | — | — | — | 0.174 | 0.002 |
| field | blind | g5621b9e326d6 | 1 | 0.0% | 0 | — | — | — | 0.122 | 0.122 |
| field | blind | g1c92e5b32601 | 1 | 0.0% | 0 | — | — | — | 0.094 | 0.094 |
| field | blind | g95d662c298bf | 1 | 0.0% | 0 | — | — | — | 0.058 | 0.058 |
| field | blind | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 0.035 | 0.035 |
| field | blind | ga8365ca4e4c3 | 1 | 0.0% | 0 | — | — | — | 0.035 | 0.035 |
| field | blind | gc59ec49d21f7 | 2 | 0.0% | 0 | — | — | — | 0.028 | 0.004 |
| field | blind | g94fce85cca67 | 2 | 0.0% | 0 | — | — | — | 0.009 | 0.000 |
| field | blind | gb26de4b2df62 | 2 | 0.0% | 0 | — | — | — | 0.009 | 0.000 |
| field | blind | g200099594a54 | 2 | 0.0% | 0 | — | — | — | 0.008 | 0.003 |
| field | blind | g51b6e790575f | 2 | 0.0% | 0 | — | — | — | 0.008 | 0.003 |
| field | blind | g4d158a2dfebc | 5 | 0.0% | 0 | — | — | — | 0.006 | 0.000 |
| field | blind | g749b777b6545 | 1 | 0.0% | 0 | — | — | — | 0.003 | 0.003 |
| field | blind | g848ea671cbba | 1 | 0.0% | 0 | — | — | — | 0.002 | 0.002 |
| field | blind | g3be3603d1c1f | 2 | 0.0% | 0 | — | — | — | 0.001 | 0.001 |
| field | blind | gb6bb47ccedc0 | 2 | 0.0% | 0 | — | — | — | 0.001 | 0.001 |
| field | blind | gd35e696b8e75 | 2 | 0.0% | 0 | — | — | — | 0.001 | 0.000 |
| field | blind | g78c2c4170c06 | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | gc925fe60422b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | gb7fc744f8a8b | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | gdbbbed743d5d | 1 | 100.0% | 0 | — | — | — | 0.017 | 0.017 |
| field | hostile | g059d06ba24ff | 1 | 0.0% | 0 | — | — | — | 1.028 | 1.028 |
| field | hostile | gebc524248d82 | 1 | 0.0% | 0 | — | — | — | 1.028 | 1.028 |
| field | hostile | g18bafbd7611b | 1 | 0.0% | 0 | — | — | — | 0.996 | 0.996 |
| field | hostile | g9172f832cb1f | 1 | 0.0% | 0 | — | — | — | 0.996 | 0.996 |
| field | hostile | g3b36a454b385 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | hostile | gf588eb311996 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | hostile | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 0.778 | 0.529 |
| field | hostile | g259a54fec7a3 | 1 | 0.0% | 0 | — | — | — | 0.722 | 0.722 |
| field | hostile | g7bdb83750ef9 | 1 | 0.0% | 0 | — | — | — | 0.722 | 0.722 |
| field | hostile | g1f0d5b3c1a33 | 1 | 0.0% | 0 | — | — | — | 0.700 | 0.700 |
| field | hostile | g0c7ffd0f6ea2 | 2 | 0.0% | 0 | — | — | — | 0.642 | 0.461 |
| field | hostile | g15b4953cce47 | 1 | 0.0% | 0 | — | — | — | 0.587 | 0.587 |
| field | hostile | ge7ae55db23aa | 1 | 0.0% | 0 | — | — | — | 0.587 | 0.587 |
| field | hostile | ours | 1 | 0.0% | 0 | — | — | — | 0.529 | 0.529 |
| field | hostile | g5ac3532bb208 | 2 | 0.0% | 0 | — | — | — | 0.374 | 0.161 |
| field | hostile | gb5caf77f5822 | 1 | 0.0% | 0 | — | — | — | 0.298 | 0.298 |
| field | hostile | blind_astra | 1 | 0.0% | 0 | — | — | — | 0.217 | 0.217 |
| field | hostile | gd4e31fabe5a9 | 1 | 0.0% | 0 | — | — | — | 0.207 | 0.207 |
| field | hostile | g4d158a2dfebc | 2 | 0.0% | 0 | — | — | — | 0.005 | 0.005 |
| field | hostile | g200099594a54 | 1 | 0.0% | 0 | — | — | — | 0.005 | 0.005 |
| field | hostile | g51b6e790575f | 1 | 0.0% | 0 | — | — | — | 0.005 | 0.005 |
| field | hostile | g3be3603d1c1f | 1 | 0.0% | 0 | — | — | — | 0.003 | 0.003 |
| field | hostile | gb6bb47ccedc0 | 1 | 0.0% | 0 | — | — | — | 0.003 | 0.003 |
| field | hostile | g94fce85cca67 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | hostile | gb26de4b2df62 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | invasion | rival_best | 9 | 0.0% | 0 | — | — | — | 1.742 | 1.245 |
| field | invasion | gc9afee9f5535 | 46 | 0.0% | 0 | — | — | — | 1.422 | 0.607 |
| field | invasion | blind_astra | 5 | 0.0% | 0 | — | — | — | 1.393 | 0.346 |
| field | invasion | gb5caf77f5822 | 7 | 0.0% | 0 | — | — | — | 1.330 | 0.142 |
| field | invasion | edge_refinance_portfolio | 5 | 0.0% | 0 | — | — | — | 1.213 | 0.132 |
| field | invasion | blind_sol | 6 | 0.0% | 0 | — | — | — | 1.130 | 0.242 |
| field | invasion | g1f0d5b3c1a33 | 4 | 0.0% | 0 | — | — | — | 1.107 | 0.208 |
| field | invasion | g0c7ffd0f6ea2 | 8 | 0.0% | 0 | — | — | — | 1.010 | 0.184 |
| field | invasion | gd4e31fabe5a9 | 7 | 0.0% | 0 | — | — | — | 0.875 | 0.058 |
| field | invasion | g5ac3532bb208 | 6 | 0.0% | 0 | — | — | — | 0.800 | 0.047 |
| field | invasion | blind_opus | 5 | 0.0% | 0 | — | — | — | 0.647 | 0.134 |
| field | invasion | ours | 3 | 0.0% | 0 | — | — | — | 0.328 | 0.041 |
| field | invasion | g4d158a2dfebc | 9 | 0.0% | 0 | — | — | — | 0.130 | 0.000 |
| field | invasion | reference | 6 | 16.7% | 0 | — | — | — | 0.045 | 0.013 |
| field | mixed | g16e358f05ba1 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g439b151c80f6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | gd6ca682f491f | 1 | 0.0% | 0 | — | — | — | 1.777 | 1.777 |
| field | mixed | g6d4c97268581 | 2 | 0.0% | 0 | — | — | — | 1.765 | 1.529 |
| field | mixed | gea2a0c0e9834 | 2 | 0.0% | 0 | — | — | — | 1.758 | 1.595 |
| field | mixed | gfdb81324e3b0 | 2 | 0.0% | 0 | — | — | — | 1.754 | 1.698 |
| field | mixed | g8ea8f5be35c8 | 3 | 0.0% | 3 | 1.00 | 100.0% | 100.0% | 1.739 | 1.216 |
| field | mixed | ours | 1 | 0.0% | 0 | — | — | — | 1.735 | 1.735 |
| field | mixed | g059d06ba24ff | 1 | 0.0% | 0 | — | — | — | 1.707 | 1.707 |
| field | mixed | g2df5d38129d3 | 3 | 0.0% | 3 | 1.00 | 100.0% | 100.0% | 1.697 | 1.090 |
| field | mixed | g57837596eab6 | 4 | 0.0% | 0 | — | — | — | 1.669 | 1.145 |
| field | mixed | g583422b42d64 | 4 | 0.0% | 0 | — | — | — | 1.668 | 1.148 |
| field | mixed | geadad39d73bd | 4 | 0.0% | 3 | 1.00 | 100.0% | 100.0% | 1.662 | 1.337 |
| field | mixed | g2b517deaf5e8 | 1 | 0.0% | 0 | — | — | — | 1.658 | 1.658 |
| field | mixed | g74e63f85a972 | 4 | 0.0% | 0 | — | — | — | 1.646 | 1.259 |
| field | mixed | gba09dd7e3eda | 2 | 0.0% | 0 | — | — | — | 1.631 | 1.267 |
| field | mixed | g3b36a454b385 | 1 | 0.0% | 0 | — | — | — | 1.612 | 1.612 |
| field | mixed | gf588eb311996 | 1 | 0.0% | 0 | — | — | — | 1.612 | 1.612 |
| field | mixed | ge560b12768e7 | 1 | 0.0% | 0 | — | — | — | 1.575 | 1.575 |
| field | mixed | g03232d275af5 | 1 | 0.0% | 0 | — | — | — | 1.567 | 1.567 |
| field | mixed | g94cba422b90d | 4 | 0.0% | 0 | — | — | — | 1.566 | 1.196 |
| field | mixed | g101e81a9ead3 | 3 | 0.0% | 3 | 1.00 | 100.0% | 100.0% | 1.538 | 1.307 |
| field | mixed | g259a54fec7a3 | 1 | 0.0% | 0 | — | — | — | 1.534 | 1.534 |
| field | mixed | g7bdb83750ef9 | 1 | 0.0% | 0 | — | — | — | 1.534 | 1.534 |
| field | mixed | gf88cd5903707 | 1 | 0.0% | 0 | — | — | — | 1.530 | 1.530 |
| field | mixed | gc9afee9f5535 | 3 | 0.0% | 0 | — | — | — | 1.527 | 1.256 |
| field | mixed | gebc524248d82 | 2 | 0.0% | 0 | — | — | — | 1.481 | 1.256 |
| field | mixed | ged912156dd11 | 2 | 0.0% | 0 | — | — | — | 1.470 | 1.248 |
| field | mixed | g63b2c1344e3c | 1 | 0.0% | 0 | — | — | — | 1.442 | 1.442 |
| field | mixed | g5934c37c8c3b | 1 | 0.0% | 0 | — | — | — | 1.439 | 1.439 |
| field | mixed | g7d093358898e | 1 | 0.0% | 0 | — | — | — | 1.439 | 1.439 |
| field | mixed | g756c6ba5d6df | 1 | 0.0% | 0 | — | — | — | 1.423 | 1.423 |
| field | mixed | g28ff0ac8eb05 | 1 | 0.0% | 0 | — | — | — | 1.414 | 1.414 |
| field | mixed | g18bafbd7611b | 1 | 0.0% | 0 | — | — | — | 1.391 | 1.391 |
| field | mixed | gba3dfe336c72 | 2 | 0.0% | 0 | — | — | — | 1.388 | 1.216 |
| field | mixed | g46b1c9f55125 | 1 | 0.0% | 0 | — | — | — | 1.369 | 1.369 |
| field | mixed | g4f8532add8e4 | 1 | 0.0% | 0 | — | — | — | 1.366 | 1.366 |
| field | mixed | gd3e425a504c3 | 1 | 0.0% | 0 | — | — | — | 1.366 | 1.366 |
| field | mixed | g082ae461c1fd | 1 | 0.0% | 0 | — | — | — | 1.343 | 1.343 |
| field | mixed | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 1.328 | 1.328 |
| field | mixed | gb0a1e38f4aaf | 1 | 0.0% | 0 | — | — | — | 1.316 | 1.316 |
| field | mixed | g4f64ef39cc0e | 1 | 0.0% | 0 | — | — | — | 1.307 | 1.307 |
| field | mixed | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 1.305 | 1.305 |
| field | mixed | g655b74d37c8f | 1 | 0.0% | 0 | — | — | — | 1.303 | 1.303 |
| field | mixed | g4974134c0609 | 1 | 0.0% | 0 | — | — | — | 1.296 | 1.296 |
| field | mixed | gd499947de686 | 1 | 0.0% | 0 | — | — | — | 1.293 | 1.293 |
| field | mixed | g241800c2d306 | 1 | 0.0% | 0 | — | — | — | 1.290 | 1.290 |
| field | mixed | g273209dee1b4 | 1 | 0.0% | 0 | — | — | — | 1.284 | 1.284 |
| field | mixed | gc101ef445d7b | 1 | 0.0% | 0 | — | — | — | 1.281 | 1.281 |
| field | mixed | gc5f952720b08 | 1 | 0.0% | 0 | — | — | — | 1.277 | 1.277 |
| field | mixed | g1a40f9b7b2f8 | 1 | 0.0% | 0 | — | — | — | 1.273 | 1.273 |
| field | mixed | gb7d7d223046d | 1 | 0.0% | 0 | — | — | — | 1.261 | 1.261 |
| field | mixed | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g1135948b3515 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g1268421dc304 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g13925ddff1c4 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g28f4f8b0b2a0 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g3b44c5736d98 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g55f459033a05 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g5e8b6a337bef | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g8615a2bf1353 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g880cefaca19a | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g927fa6d620c0 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | gb11d613bac57 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | gc0f267a93020 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | gee71ba80d9b2 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | gf481a4e5e1a8 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g8209b1aa0192 | 1 | 0.0% | 0 | — | — | — | 1.256 | 1.256 |
| field | mixed | g0ad46ca2aeac | 1 | 0.0% | 0 | — | — | — | 1.255 | 1.255 |
| field | mixed | g1d305d336a55 | 1 | 0.0% | 0 | — | — | — | 1.249 | 1.249 |
| field | mixed | gf32c57ce98b0 | 1 | 0.0% | 0 | — | — | — | 1.249 | 1.249 |
| field | mixed | g6c33b5a33e7f | 1 | 0.0% | 0 | — | — | — | 1.249 | 1.249 |
| field | mixed | g8731cbae3c4b | 1 | 0.0% | 0 | — | — | — | 1.246 | 1.246 |
| field | mixed | g6fd547d550a3 | 1 | 0.0% | 0 | — | — | — | 1.245 | 1.245 |
| field | mixed | g995ff1c6e8e3 | 1 | 0.0% | 0 | — | — | — | 1.245 | 1.245 |
| field | mixed | gecb16761f302 | 1 | 0.0% | 0 | — | — | — | 1.245 | 1.245 |
| field | mixed | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 1.245 | 1.245 |
| field | mixed | g4e884445f747 | 1 | 0.0% | 0 | — | — | — | 1.244 | 1.244 |
| field | mixed | g0f1f108e1dd2 | 1 | 0.0% | 0 | — | — | — | 1.233 | 1.233 |
| field | mixed | gcaf0a2345cce | 4 | 0.0% | 0 | — | — | — | 1.231 | 0.892 |
| field | mixed | g168106f405c4 | 1 | 0.0% | 0 | — | — | — | 1.226 | 1.226 |
| field | mixed | g248b933ebac4 | 1 | 0.0% | 0 | — | — | — | 1.221 | 1.221 |
| field | mixed | g255e3c4fa35a | 1 | 0.0% | 0 | — | — | — | 1.216 | 1.216 |
| field | mixed | gfaec2491df3d | 1 | 0.0% | 0 | — | — | — | 1.214 | 1.214 |
| field | mixed | g7b1a903b3936 | 1 | 0.0% | 0 | — | — | — | 1.199 | 1.199 |
| field | mixed | ge2e3aa627554 | 1 | 0.0% | 0 | — | — | — | 1.189 | 1.189 |
| field | mixed | ge59ced6d4e80 | 1 | 0.0% | 0 | — | — | — | 1.189 | 1.189 |
| field | mixed | gf4f350e020d3 | 1 | 0.0% | 0 | — | — | — | 1.189 | 1.189 |
| field | mixed | g9172f832cb1f | 2 | 0.0% | 0 | — | — | — | 1.184 | 0.977 |
| field | mixed | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 1.177 | 1.177 |
| field | mixed | g6bb80bfa8395 | 1 | 0.0% | 0 | — | — | — | 1.163 | 1.163 |
| field | mixed | g0c7ffd0f6ea2 | 3 | 0.0% | 0 | — | — | — | 1.126 | 0.827 |
| field | mixed | g8b6d70546810 | 1 | 0.0% | 0 | — | — | — | 1.123 | 1.123 |
| field | mixed | g0f5ee06ebdbe | 1 | 0.0% | 0 | — | — | — | 1.112 | 1.112 |
| field | mixed | g21cd805732ec | 4 | 0.0% | 0 | — | — | — | 1.095 | 0.238 |
| field | mixed | g3d905bfb41e2 | 1 | 0.0% | 0 | — | — | — | 1.094 | 1.094 |
| field | mixed | g8f50dc4be999 | 2 | 0.0% | 0 | — | — | — | 1.091 | 0.449 |
| field | mixed | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 1.067 | 1.067 |
| field | mixed | g78f5a25f48c4 | 2 | 0.0% | 0 | — | — | — | 1.050 | 0.721 |
| field | mixed | g3ddefb906578 | 1 | 0.0% | 0 | — | — | — | 1.029 | 1.029 |
| field | mixed | gce50290fc8e0 | 4 | 0.0% | 0 | — | — | — | 0.986 | 0.000 |
| field | mixed | g1609c0d79fa8 | 1 | 0.0% | 0 | — | — | — | 0.982 | 0.982 |
| field | mixed | g140e147dfa8c | 2 | 0.0% | 0 | — | — | — | 0.977 | 0.671 |
| field | mixed | g051b6bca488d | 1 | 0.0% | 0 | — | — | — | 0.965 | 0.965 |
| field | mixed | ge4704b4f828a | 1 | 0.0% | 0 | — | — | — | 0.965 | 0.965 |
| field | mixed | blind_sol | 1 | 0.0% | 0 | — | — | — | 0.930 | 0.930 |
| field | mixed | gadd5b16268c0 | 1 | 0.0% | 0 | — | — | — | 0.886 | 0.886 |
| field | mixed | gef16bf0785eb | 1 | 0.0% | 0 | — | — | — | 0.874 | 0.874 |
| field | mixed | gee55e316dbe8 | 1 | 0.0% | 0 | — | — | — | 0.871 | 0.871 |
| field | mixed | g572fa7596b28 | 1 | 0.0% | 0 | — | — | — | 0.867 | 0.867 |
| field | mixed | ga77430b539b8 | 1 | 0.0% | 0 | — | — | — | 0.839 | 0.839 |
| field | mixed | g223432eee6af | 1 | 0.0% | 0 | — | — | — | 0.837 | 0.837 |
| field | mixed | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 0.837 | 0.837 |
| field | mixed | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 0.778 | 0.778 |
| field | mixed | g701147c87ce2 | 1 | 0.0% | 0 | — | — | — | 0.778 | 0.778 |
| field | mixed | gb1a428d9a32f | 1 | 0.0% | 0 | — | — | — | 0.778 | 0.778 |
| field | mixed | gd4e31fabe5a9 | 2 | 0.0% | 0 | — | — | — | 0.685 | 0.209 |
| field | mixed | g1f0d5b3c1a33 | 2 | 0.0% | 0 | — | — | — | 0.663 | 0.175 |
| field | mixed | g10f8a0c1f067 | 2 | 0.0% | 0 | — | — | — | 0.653 | 0.245 |
| field | mixed | g9cb83a10289b | 1 | 0.0% | 0 | — | — | — | 0.636 | 0.636 |
| field | mixed | gb850b4f3aa40 | 2 | 0.0% | 0 | — | — | — | 0.615 | 0.496 |
| field | mixed | g886a029ec202 | 1 | 0.0% | 0 | — | — | — | 0.581 | 0.581 |
| field | mixed | ga10d9c375e54 | 1 | 0.0% | 0 | — | — | — | 0.570 | 0.570 |
| field | mixed | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 0.528 | 0.528 |
| field | mixed | gb9d68555c5ce | 1 | 0.0% | 0 | — | — | — | 0.486 | 0.486 |
| field | mixed | blind_astra | 1 | 0.0% | 0 | — | — | — | 0.483 | 0.483 |
| field | mixed | g93474726b931 | 1 | 0.0% | 0 | — | — | — | 0.426 | 0.426 |
| field | mixed | g91d57514ac7e | 1 | 0.0% | 0 | — | — | — | 0.404 | 0.404 |
| field | mixed | g8e1304176320 | 1 | 0.0% | 0 | — | — | — | 0.401 | 0.401 |
| field | mixed | ge6ceae0c6d79 | 1 | 0.0% | 0 | — | — | — | 0.356 | 0.356 |
| field | mixed | g7dc45ecc8ded | 1 | 0.0% | 0 | — | — | — | 0.355 | 0.355 |
| field | mixed | g5f5156c4a76d | 1 | 0.0% | 0 | — | — | — | 0.309 | 0.309 |
| field | mixed | ga8365ca4e4c3 | 1 | 0.0% | 0 | — | — | — | 0.297 | 0.297 |
| field | mixed | g5ac3532bb208 | 3 | 0.0% | 0 | — | — | — | 0.292 | 0.160 |
| field | mixed | g2b9ab587d370 | 1 | 0.0% | 0 | — | — | — | 0.267 | 0.267 |
| field | mixed | g4f10f2ea7b1c | 1 | 0.0% | 0 | — | — | — | 0.259 | 0.259 |
| field | mixed | g9f149ba4c296 | 1 | 0.0% | 0 | — | — | — | 0.241 | 0.241 |
| field | mixed | g1c92e5b32601 | 1 | 0.0% | 0 | — | — | — | 0.237 | 0.237 |
| field | mixed | g6a1b15ab06a9 | 1 | 0.0% | 0 | — | — | — | 0.226 | 0.226 |
| field | mixed | g95d662c298bf | 1 | 0.0% | 0 | — | — | — | 0.216 | 0.216 |
| field | mixed | gbb6f1757075c | 1 | 0.0% | 0 | — | — | — | 0.212 | 0.212 |
| field | mixed | gb5caf77f5822 | 1 | 0.0% | 0 | — | — | — | 0.200 | 0.200 |
| field | mixed | g15b4953cce47 | 1 | 0.0% | 0 | — | — | — | 0.105 | 0.105 |
| field | mixed | ge7ae55db23aa | 1 | 0.0% | 0 | — | — | — | 0.105 | 0.105 |
| field | mixed | gc925fe60422b | 1 | 0.0% | 0 | — | — | — | 0.095 | 0.095 |
| field | mixed | g749b777b6545 | 1 | 0.0% | 0 | — | — | — | 0.010 | 0.010 |
| field | mixed | g848ea671cbba | 1 | 0.0% | 0 | — | — | — | 0.007 | 0.007 |
| field | mixed | g4d158a2dfebc | 3 | 0.0% | 0 | — | — | — | 0.004 | 0.000 |
| field | mixed | gd35e696b8e75 | 1 | 0.0% | 0 | — | — | — | 0.002 | 0.002 |
| field | mixed | g3be3603d1c1f | 1 | 0.0% | 0 | — | — | — | 0.001 | 0.001 |
| field | mixed | gb6bb47ccedc0 | 1 | 0.0% | 0 | — | — | — | 0.001 | 0.001 |
| field | mixed | g200099594a54 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | mixed | g51b6e790575f | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | mixed | g94fce85cca67 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | mixed | gb26de4b2df62 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | mixed | g5621b9e326d6 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | mixed | gb7fc744f8a8b | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | mixed | gdbbbed743d5d | 1 | 100.0% | 0 | — | — | — | 0.027 | 0.027 |
| field | population | blind_sol | 2 | 0.0% | 0 | — | — | — | 0.552 | 0.206 |
| field | population | g0c7ffd0f6ea2 | 3 | 0.0% | 0 | — | — | — | 0.344 | 0.158 |
| field | population | blind_astra | 3 | 0.0% | 0 | — | — | — | 0.316 | 0.112 |
| field | population | gc9afee9f5535 | 3 | 0.0% | 0 | — | — | — | 0.294 | 0.247 |
| field | population | ours | 3 | 0.0% | 0 | — | — | — | 0.294 | 0.247 |
| field | population | gb5caf77f5822 | 3 | 0.0% | 0 | — | — | — | 0.286 | 0.002 |
| field | population | g1f0d5b3c1a33 | 3 | 0.0% | 0 | — | — | — | 0.226 | 0.095 |
| field | population | gd4e31fabe5a9 | 3 | 0.0% | 0 | — | — | — | 0.157 | 0.012 |
| field | population | g5ac3532bb208 | 3 | 0.0% | 0 | — | — | — | 0.104 | 0.055 |
| field | population | g4d158a2dfebc | 3 | 0.0% | 0 | — | — | — | 0.016 | 0.000 |
| field | pressure | edge_refinance_portfolio | 7 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g03232d275af5 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g051b6bca488d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g059d06ba24ff | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g082ae461c1fd | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g08a48f842098 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0f1f108e1dd2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g101e81a9ead3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g10f8a0c1f067 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g1135948b3515 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g1268421dc304 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g13925ddff1c4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g1609c0d79fa8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g16e358f05ba1 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g18bafbd7611b | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g1a40f9b7b2f8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g1c92e5b32601 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g1cf4b3db9f24 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g1d305d336a55 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g21cd805732ec | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g223432eee6af | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g241800c2d306 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g248b933ebac4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g255e3c4fa35a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g273209dee1b4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g28f4f8b0b2a0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g28ff0ac8eb05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g2b517deaf5e8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g2b9ab587d370 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g2df5d38129d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g36a0fea3d7b9 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g37336acaac04 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g3b44c5736d98 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g3d905bfb41e2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g3ddefb906578 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g439b151c80f6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g46b1c9f55125 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g4974134c0609 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g4e884445f747 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g4f10f2ea7b1c | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g4f8532add8e4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g55f459033a05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g5621b9e326d6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g572fa7596b28 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g57837596eab6 | 4 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g583422b42d64 | 4 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g5e8b6a337bef | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g5f5156c4a76d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g63b2c1344e3c | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g655b74d37c8f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g6a1b15ab06a9 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g6acca60b2dd6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g6bb80bfa8395 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g6c33b5a33e7f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g6d4c97268581 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g6fd547d550a3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g701147c87ce2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g74e63f85a972 | 4 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g756c6ba5d6df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g76c6ccdd8d94 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g77e24f66469d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g7b1a903b3936 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g7bdb83750ef9 | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g7d093358898e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g7dc45ecc8ded | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g7e0623967523 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g7e27f8d7c7a2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g8209b1aa0192 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g848ea671cbba | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g8615a2bf1353 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g8731cbae3c4b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g880cefaca19a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g8b6d70546810 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g8e1304176320 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g8ea8f5be35c8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g8f50dc4be999 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g90918ff5630a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g9172f832cb1f | 4 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g91d57514ac7e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g93474726b931 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g94cba422b90d | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g95d662c298bf | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g995ff1c6e8e3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g9cb83a10289b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g9f149ba4c296 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ga10d9c375e54 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ga77430b539b8 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ga8365ca4e4c3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gadd5b16268c0 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gb0a1e38f4aaf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gb11d613bac57 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gb1a428d9a32f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gb630814dadcb | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gb7d7d223046d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gb7d96ee08129 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gb850b4f3aa40 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gb9d68555c5ce | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gba09dd7e3eda | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gbb6f1757075c | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gbe1d526da220 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gc0f267a93020 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gc101ef445d7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gc21fde58df05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gc59ec49d21f7 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gc5f952720b08 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gcaf0a2345cce | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gce50290fc8e0 | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gce5189311803 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gd0487dcc2fdc | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gd1f22e8cd165 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gd35e696b8e75 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gd3e425a504c3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gd499947de686 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gd6ca682f491f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gdbbbed743d5d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge2e3aa627554 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge4704b4f828a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge59ced6d4e80 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge6ceae0c6d79 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge78a6c531211 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | geadad39d73bd | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gebc524248d82 | 4 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gecb16761f302 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gee2c7f10fbb4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gee55e316dbe8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gee71ba80d9b2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gef16bf0785eb | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gf32c57ce98b0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gf481a4e5e1a8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gf4f350e020d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gf88cd5903707 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gfabedec4e7bb | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gfaec2491df3d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gfbcf2c38d7df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | rival_best | 7 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ours | 7 | 0.0% | 0 | — | — | — | 1.993 | 1.948 |
| field | pressure | gc9afee9f5535 | 29 | 0.0% | 0 | — | — | — | 1.972 | 2.000 |
| field | pressure | gd4e31fabe5a9 | 9 | 0.0% | 0 | — | — | — | 1.918 | 1.260 |
| field | pressure | g1f0d5b3c1a33 | 9 | 0.0% | 0 | — | — | — | 1.905 | 1.146 |
| field | pressure | blind_sol | 8 | 0.0% | 0 | — | — | — | 1.875 | 1.021 |
| field | pressure | blind_astra | 8 | 0.0% | 0 | — | — | — | 1.827 | 0.935 |
| field | pressure | g0c7ffd0f6ea2 | 13 | 0.0% | 0 | — | — | — | 1.805 | 1.203 |
| field | pressure | g259a54fec7a3 | 3 | 0.0% | 0 | — | — | — | 1.672 | 1.017 |
| field | pressure | g3b36a454b385 | 3 | 0.0% | 0 | — | — | — | 1.672 | 1.017 |
| field | pressure | gf588eb311996 | 3 | 0.0% | 0 | — | — | — | 1.672 | 1.017 |
| field | pressure | g5ac3532bb208 | 12 | 0.0% | 0 | — | — | — | 1.658 | 0.741 |
| field | pressure | gb5caf77f5822 | 8 | 0.0% | 0 | — | — | — | 1.599 | 0.022 |
| field | pressure | g3be3603d1c1f | 3 | 0.0% | 0 | — | — | — | 1.580 | 0.741 |
| field | pressure | gb6bb47ccedc0 | 3 | 0.0% | 0 | — | — | — | 1.580 | 0.741 |
| field | pressure | ge7ae55db23aa | 3 | 0.0% | 0 | — | — | — | 1.580 | 0.741 |
| field | pressure | blind_opus | 8 | 0.0% | 0 | — | — | — | 1.356 | 0.080 |
| field | pressure | g15b4953cce47 | 3 | 0.0% | 0 | — | — | — | 1.335 | 0.004 |
| field | pressure | g16e340027f28 | 2 | 0.0% | 0 | — | — | — | 1.004 | 0.009 |
| field | pressure | g569c344fd250 | 2 | 0.0% | 0 | — | — | — | 1.004 | 0.008 |
| field | pressure | gc925fe60422b | 2 | 0.0% | 0 | — | — | — | 1.000 | 0.000 |
| field | pressure | g78c2c4170c06 | 2 | 0.0% | 0 | — | — | — | 0.935 | 0.554 |
| field | pressure | g4d158a2dfebc | 13 | 0.0% | 0 | — | — | — | 0.568 | 0.001 |
| field | pressure | g51b6e790575f | 3 | 0.0% | 0 | — | — | — | 0.537 | 0.207 |
| field | pressure | g94fce85cca67 | 3 | 0.0% | 0 | — | — | — | 0.469 | 0.003 |
| field | pressure | gb26de4b2df62 | 3 | 0.0% | 0 | — | — | — | 0.469 | 0.003 |
| field | pressure | g200099594a54 | 3 | 0.0% | 0 | — | — | — | 0.176 | 0.046 |
| field | pressure | g749b777b6545 | 1 | 0.0% | 0 | — | — | — | 0.016 | 0.016 |
| field | pressure | ge560b12768e7 | 1 | 0.0% | 0 | — | — | — | 0.015 | 0.015 |
| field | pressure | g886a029ec202 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | pressure | reference | 7 | 71.4% | 0 | — | — | — | 0.836 | 0.015 |
| field | weak | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g0ad46ca2aeac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g0f5ee06ebdbe | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g1135948b3515 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g1268421dc304 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g13925ddff1c4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g168106f405c4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g1a40f9b7b2f8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g223432eee6af | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g241800c2d306 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g248b933ebac4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g273209dee1b4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g28f4f8b0b2a0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g28ff0ac8eb05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g2b517deaf5e8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g3b44c5736d98 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g439b151c80f6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g46b1c9f55125 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g4e884445f747 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g4f64ef39cc0e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g4f8532add8e4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g55f459033a05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g572fa7596b28 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g5934c37c8c3b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g5e8b6a337bef | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g63b2c1344e3c | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g655b74d37c8f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g6bb80bfa8395 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g6c33b5a33e7f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g6fd547d550a3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g701147c87ce2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g756c6ba5d6df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g7b1a903b3936 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g7d093358898e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g8209b1aa0192 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g8615a2bf1353 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g8731cbae3c4b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g880cefaca19a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g8b6d70546810 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g9172f832cb1f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g927fa6d620c0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g995ff1c6e8e3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gb11d613bac57 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gb1a428d9a32f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gb7d7d223046d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gc0f267a93020 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gc101ef445d7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gd3e425a504c3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gd499947de686 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gd6ca682f491f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | ge2e3aa627554 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | ge4704b4f828a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gebc524248d82 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gecb16761f302 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gee55e316dbe8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gee71ba80d9b2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gf32c57ce98b0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gf481a4e5e1a8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gfaec2491df3d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g0f1f108e1dd2 | 1 | 0.0% | 0 | — | — | — | 1.910 | 1.910 |
| field | weak | gb0a1e38f4aaf | 1 | 0.0% | 0 | — | — | — | 1.820 | 1.820 |
| field | weak | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 1.777 | 1.777 |
| field | weak | g0c7ffd0f6ea2 | 2 | 0.0% | 0 | — | — | — | 1.715 | 1.430 |
| field | weak | ga77430b539b8 | 2 | 0.0% | 0 | — | — | — | 1.715 | 1.430 |
| field | weak | g3d905bfb41e2 | 2 | 0.0% | 0 | — | — | — | 1.688 | 1.377 |
| field | weak | gce50290fc8e0 | 5 | 0.0% | 0 | — | — | — | 1.616 | 1.283 |
| field | weak | g101e81a9ead3 | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.113 |
| field | weak | gf88cd5903707 | 1 | 0.0% | 0 | — | — | — | 1.531 | 1.531 |
| field | weak | g2df5d38129d3 | 2 | 0.0% | 0 | — | — | — | 1.526 | 1.052 |
| field | weak | g8ea8f5be35c8 | 2 | 0.0% | 0 | — | — | — | 1.526 | 1.052 |
| field | weak | g255e3c4fa35a | 1 | 0.0% | 0 | — | — | — | 1.498 | 1.498 |
| field | weak | g74e63f85a972 | 5 | 0.0% | 0 | — | — | — | 1.483 | 0.761 |
| field | weak | g569c344fd250 | 2 | 0.0% | 0 | — | — | — | 1.417 | 1.374 |
| field | weak | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 1.401 | 1.401 |
| field | weak | gcaf0a2345cce | 5 | 0.0% | 0 | — | — | — | 1.385 | 1.017 |
| field | weak | g57837596eab6 | 5 | 0.0% | 0 | — | — | — | 1.369 | 0.493 |
| field | weak | gba09dd7e3eda | 2 | 0.0% | 0 | — | — | — | 1.340 | 0.767 |
| field | weak | ge560b12768e7 | 2 | 0.0% | 0 | — | — | — | 1.332 | 1.312 |
| field | weak | g03232d275af5 | 2 | 0.0% | 0 | — | — | — | 1.329 | 1.242 |
| field | weak | g583422b42d64 | 5 | 0.0% | 0 | — | — | — | 1.326 | 0.452 |
| field | weak | ge59ced6d4e80 | 1 | 0.0% | 0 | — | — | — | 1.320 | 1.320 |
| field | weak | gf4f350e020d3 | 1 | 0.0% | 0 | — | — | — | 1.320 | 1.320 |
| field | weak | g94cba422b90d | 5 | 0.0% | 0 | — | — | — | 1.298 | 0.489 |
| field | weak | gd978de76fa6a | 1 | 0.0% | 0 | — | — | — | 1.283 | 1.283 |
| field | weak | gb850b4f3aa40 | 2 | 0.0% | 0 | — | — | — | 1.259 | 0.794 |
| field | weak | g6d4c97268581 | 2 | 0.0% | 0 | — | — | — | 1.239 | 0.478 |
| field | weak | geadad39d73bd | 3 | 0.0% | 0 | — | — | — | 1.213 | 0.493 |
| field | weak | gca7047b23b37 | 1 | 0.0% | 0 | — | — | — | 1.197 | 1.197 |
| field | weak | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| field | weak | ga8761adbf3ed | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| field | weak | gbbbc71f6a891 | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| field | weak | g73079dcdfbbe | 1 | 0.0% | 0 | — | — | — | 1.192 | 1.192 |
| field | weak | g1609c0d79fa8 | 1 | 0.0% | 0 | — | — | — | 1.183 | 1.183 |
| field | weak | gadd5b16268c0 | 2 | 0.0% | 0 | — | — | — | 1.178 | 1.030 |
| field | weak | ged912156dd11 | 2 | 0.0% | 0 | — | — | — | 1.128 | 1.054 |
| field | weak | g1d305d336a55 | 1 | 0.0% | 0 | — | — | — | 1.114 | 1.114 |
| field | weak | gb9d68555c5ce | 2 | 0.0% | 0 | — | — | — | 1.111 | 0.842 |
| field | weak | g7dc45ecc8ded | 2 | 0.0% | 0 | — | — | — | 1.081 | 0.735 |
| field | weak | g78f5a25f48c4 | 1 | 0.0% | 0 | — | — | — | 1.060 | 1.060 |
| field | weak | g8e1304176320 | 2 | 0.0% | 0 | — | — | — | 1.050 | 1.030 |
| field | weak | gea2a0c0e9834 | 2 | 0.0% | 0 | — | — | — | 1.046 | 0.954 |
| field | weak | g9cb83a10289b | 2 | 0.0% | 0 | — | — | — | 1.041 | 0.940 |
| field | weak | gfdb81324e3b0 | 1 | 0.0% | 0 | — | — | — | 1.038 | 1.038 |
| field | weak | g4974134c0609 | 1 | 0.0% | 0 | — | — | — | 1.027 | 1.027 |
| field | weak | g3192232c58b1 | 1 | 0.0% | 0 | — | — | — | 1.008 | 1.008 |
| field | weak | gc8da04de08b6 | 1 | 0.0% | 0 | — | — | — | 0.992 | 0.992 |
| field | weak | g4d55404ad6da | 1 | 0.0% | 0 | — | — | — | 0.989 | 0.989 |
| field | weak | g082ae461c1fd | 1 | 0.0% | 0 | — | — | — | 0.985 | 0.985 |
| field | weak | g24fd1ca961d2 | 1 | 0.0% | 0 | — | — | — | 0.981 | 0.981 |
| field | weak | g4b3dd6907461 | 1 | 0.0% | 0 | — | — | — | 0.978 | 0.978 |
| field | weak | g2b9ab587d370 | 2 | 0.0% | 0 | — | — | — | 0.964 | 0.836 |
| field | weak | ga10d9c375e54 | 2 | 0.0% | 0 | — | — | — | 0.938 | 0.759 |
| field | weak | gba3dfe336c72 | 1 | 0.0% | 0 | — | — | — | 0.930 | 0.930 |
| field | weak | g140e147dfa8c | 1 | 0.0% | 0 | — | — | — | 0.896 | 0.896 |
| field | weak | gb5caf77f5822 | 2 | 0.0% | 0 | — | — | — | 0.859 | 0.847 |
| field | weak | g8f50dc4be999 | 2 | 0.0% | 0 | — | — | — | 0.827 | 0.264 |
| field | weak | g9f149ba4c296 | 2 | 0.0% | 0 | — | — | — | 0.806 | 0.621 |
| field | weak | g16e340027f28 | 2 | 0.0% | 0 | — | — | — | 0.804 | 0.681 |
| field | weak | g5ac3532bb208 | 3 | 0.0% | 0 | — | — | — | 0.746 | 0.288 |
| field | weak | g3ddefb906578 | 2 | 0.0% | 0 | — | — | — | 0.723 | 0.523 |
| field | weak | g93474726b931 | 1 | 0.0% | 0 | — | — | — | 0.696 | 0.696 |
| field | weak | g7e0623967523 | 1 | 0.0% | 0 | — | — | — | 0.694 | 0.694 |
| field | weak | g1f0d5b3c1a33 | 2 | 0.0% | 0 | — | — | — | 0.682 | 0.539 |
| field | weak | gd4e31fabe5a9 | 2 | 0.0% | 0 | — | — | — | 0.681 | 0.678 |
| field | weak | g21cd805732ec | 5 | 0.0% | 0 | — | — | — | 0.645 | 0.004 |
| field | weak | gef16bf0785eb | 2 | 0.0% | 0 | — | — | — | 0.634 | 0.618 |
| field | weak | gc5f952720b08 | 1 | 0.0% | 0 | — | — | — | 0.595 | 0.595 |
| field | weak | ge6ceae0c6d79 | 1 | 0.0% | 0 | — | — | — | 0.563 | 0.563 |
| field | weak | g6a1b15ab06a9 | 2 | 0.0% | 0 | — | — | — | 0.560 | 0.344 |
| field | weak | g5f5156c4a76d | 2 | 0.0% | 0 | — | — | — | 0.546 | 0.425 |
| field | weak | g95d662c298bf | 2 | 0.0% | 0 | — | — | — | 0.528 | 0.512 |
| field | weak | gbb6f1757075c | 2 | 0.0% | 0 | — | — | — | 0.527 | 0.484 |
| field | weak | g91d57514ac7e | 2 | 0.0% | 0 | — | — | — | 0.514 | 0.266 |
| field | weak | g10f8a0c1f067 | 2 | 0.0% | 0 | — | — | — | 0.490 | 0.266 |
| field | weak | g1c92e5b32601 | 2 | 0.0% | 0 | — | — | — | 0.489 | 0.285 |
| field | weak | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 0.476 | 0.476 |
| field | weak | g103ae30630b1 | 1 | 0.0% | 0 | — | — | — | 0.461 | 0.461 |
| field | weak | g4f10f2ea7b1c | 2 | 0.0% | 0 | — | — | — | 0.447 | 0.334 |
| field | weak | g15b4953cce47 | 1 | 0.0% | 0 | — | — | — | 0.327 | 0.327 |
| field | weak | ge7ae55db23aa | 1 | 0.0% | 0 | — | — | — | 0.327 | 0.327 |
| field | weak | gc925fe60422b | 2 | 0.0% | 0 | — | — | — | 0.090 | 0.056 |
| field | weak | gc59ec49d21f7 | 2 | 0.0% | 0 | — | — | — | 0.047 | 0.030 |
| field | weak | ga8365ca4e4c3 | 1 | 0.0% | 0 | — | — | — | 0.036 | 0.036 |
| field | weak | g4d158a2dfebc | 3 | 0.0% | 0 | — | — | — | 0.021 | 0.000 |
| field | weak | g749b777b6545 | 1 | 0.0% | 0 | — | — | — | 0.013 | 0.013 |
| field | weak | g848ea671cbba | 1 | 0.0% | 0 | — | — | — | 0.011 | 0.011 |
| field | weak | g78c2c4170c06 | 2 | 0.0% | 0 | — | — | — | 0.010 | 0.006 |
| field | weak | gd35e696b8e75 | 2 | 0.0% | 0 | — | — | — | 0.007 | 0.003 |
| field | weak | g200099594a54 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | weak | g51b6e790575f | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | weak | g5621b9e326d6 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | weak | g886a029ec202 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | weak | gb7fc744f8a8b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | weak | gdbbbed743d5d | 1 | 100.0% | 0 | — | — | — | 0.032 | 0.032 |
| shape | robustness | g051b6bca488d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g082ae461c1fd | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g0c7ffd0f6ea2 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g101e81a9ead3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g16e358f05ba1 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g2df5d38129d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g439b151c80f6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g5ac3532bb208 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g8ea8f5be35c8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | ga77430b539b8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | gd6ca682f491f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | ge4704b4f828a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | geadad39d73bd | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | gf88cd5903707 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | blind_sol | 1 | 0.0% | 0 | — | — | — | 1.981 | 1.981 |
| shape | robustness | blind_astra | 1 | 0.0% | 0 | — | — | — | 1.677 | 1.677 |
| shape | robustness | g9f149ba4c296 | 1 | 0.0% | 0 | — | — | — | 0.992 | 0.992 |
| shape | robustness | gb9d68555c5ce | 1 | 0.0% | 0 | — | — | — | 0.842 | 0.842 |
| shape | robustness | g7dc45ecc8ded | 1 | 0.0% | 0 | — | — | — | 0.735 | 0.735 |
| shape | robustness | gbb6f1757075c | 1 | 0.0% | 0 | — | — | — | 0.484 | 0.484 |
| shape | robustness | g6a1b15ab06a9 | 1 | 0.0% | 0 | — | — | — | 0.344 | 0.344 |
| shape | robustness | blind_opus | 1 | 0.0% | 0 | — | — | — | 0.259 | 0.259 |
| shape | robustness | g4d158a2dfebc | 1 | 0.0% | 0 | — | — | — | 0.159 | 0.159 |
| shape | robustness | gc925fe60422b | 1 | 0.0% | 0 | — | — | — | 0.056 | 0.056 |
| shape | robustness | reference | 1 | 100.0% | 0 | — | — | — | 1.000 | 1.000 |
| shape | sunday | g08a48f842098 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g1cf4b3db9f24 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g36a0fea3d7b9 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g37336acaac04 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g6acca60b2dd6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g76c6ccdd8d94 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g77e24f66469d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g7e27f8d7c7a2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g90918ff5630a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gb630814dadcb | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gb7d96ee08129 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gbe1d526da220 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gc21fde58df05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gce5189311803 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gd0487dcc2fdc | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gd1f22e8cd165 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | ge78a6c531211 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gee2c7f10fbb4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gfabedec4e7bb | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gfbcf2c38d7df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | rival_best | 16 | 0.0% | 0 | — | — | — | 1.855 | 1.348 |
| shape | sunday | g439b151c80f6 | 3 | 0.0% | 0 | — | — | — | 1.819 | 1.456 |
| shape | sunday | g3b44c5736d98 | 4 | 0.0% | 0 | — | — | — | 1.751 | 1.256 |
| shape | sunday | g2b517deaf5e8 | 4 | 0.0% | 0 | — | — | — | 1.739 | 1.299 |
| shape | sunday | g28ff0ac8eb05 | 4 | 0.0% | 0 | — | — | — | 1.717 | 1.414 |
| shape | sunday | g7d093358898e | 4 | 0.0% | 0 | — | — | — | 1.710 | 1.400 |
| shape | sunday | g273209dee1b4 | 4 | 0.0% | 0 | — | — | — | 1.701 | 1.284 |
| shape | sunday | g756c6ba5d6df | 4 | 0.0% | 0 | — | — | — | 1.695 | 1.359 |
| shape | sunday | gf32c57ce98b0 | 4 | 0.0% | 0 | — | — | — | 1.693 | 1.249 |
| shape | sunday | edge_refinance_portfolio | 12 | 0.0% | 0 | — | — | — | 1.672 | 0.713 |
| shape | sunday | g63b2c1344e3c | 4 | 0.0% | 0 | — | — | — | 1.672 | 1.245 |
| shape | sunday | g16e358f05ba1 | 2 | 0.0% | 0 | — | — | — | 1.670 | 1.340 |
| shape | sunday | g46b1c9f55125 | 4 | 0.0% | 0 | — | — | — | 1.669 | 1.306 |
| shape | sunday | g725bba589bb3 | 3 | 0.0% | 0 | — | — | — | 1.669 | 1.256 |
| shape | sunday | gebc524248d82 | 12 | 0.0% | 0 | — | — | — | 1.663 | 1.028 |
| shape | sunday | gd3e425a504c3 | 4 | 0.0% | 0 | — | — | — | 1.659 | 1.272 |
| shape | sunday | g655b74d37c8f | 4 | 0.0% | 0 | — | — | — | 1.652 | 1.303 |
| shape | sunday | gb7d7d223046d | 4 | 0.0% | 0 | — | — | — | 1.650 | 1.261 |
| shape | sunday | gd499947de686 | 4 | 0.0% | 0 | — | — | — | 1.646 | 1.291 |
| shape | sunday | g248b933ebac4 | 4 | 0.0% | 0 | — | — | — | 1.645 | 1.221 |
| shape | sunday | g8209b1aa0192 | 4 | 0.0% | 0 | — | — | — | 1.642 | 1.256 |
| shape | sunday | g1268421dc304 | 4 | 0.0% | 0 | — | — | — | 1.641 | 1.256 |
| shape | sunday | g55f459033a05 | 4 | 0.0% | 0 | — | — | — | 1.641 | 1.256 |
| shape | sunday | g5e8b6a337bef | 4 | 0.0% | 0 | — | — | — | 1.641 | 1.256 |
| shape | sunday | g8615a2bf1353 | 4 | 0.0% | 0 | — | — | — | 1.641 | 1.256 |
| shape | sunday | g880cefaca19a | 4 | 0.0% | 0 | — | — | — | 1.641 | 1.256 |
| shape | sunday | gb11d613bac57 | 4 | 0.0% | 0 | — | — | — | 1.641 | 1.256 |
| shape | sunday | gc0f267a93020 | 4 | 0.0% | 0 | — | — | — | 1.641 | 1.256 |
| shape | sunday | gee71ba80d9b2 | 4 | 0.0% | 0 | — | — | — | 1.641 | 1.256 |
| shape | sunday | gf481a4e5e1a8 | 4 | 0.0% | 0 | — | — | — | 1.641 | 1.256 |
| shape | sunday | g4f8532add8e4 | 4 | 0.0% | 0 | — | — | — | 1.639 | 1.188 |
| shape | sunday | g8b6d70546810 | 4 | 0.0% | 0 | — | — | — | 1.638 | 1.123 |
| shape | sunday | ge2e3aa627554 | 4 | 0.0% | 0 | — | — | — | 1.635 | 1.189 |
| shape | sunday | g13925ddff1c4 | 4 | 0.0% | 0 | — | — | — | 1.631 | 1.256 |
| shape | sunday | g28f4f8b0b2a0 | 4 | 0.0% | 0 | — | — | — | 1.631 | 1.256 |
| shape | sunday | gc101ef445d7b | 4 | 0.0% | 0 | — | — | — | 1.630 | 1.238 |
| shape | sunday | g8731cbae3c4b | 4 | 0.0% | 0 | — | — | — | 1.627 | 1.246 |
| shape | sunday | g1a40f9b7b2f8 | 4 | 0.0% | 0 | — | — | — | 1.627 | 1.234 |
| shape | sunday | gd6ca682f491f | 3 | 0.0% | 0 | — | — | — | 1.626 | 1.102 |
| shape | sunday | gfaec2491df3d | 4 | 0.0% | 0 | — | — | — | 1.626 | 1.214 |
| shape | sunday | g1135948b3515 | 4 | 0.0% | 0 | — | — | — | 1.626 | 1.247 |
| shape | sunday | g7b1a903b3936 | 4 | 0.0% | 0 | — | — | — | 1.624 | 1.199 |
| shape | sunday | gbdf8911661ac | 4 | 0.0% | 0 | — | — | — | 1.624 | 1.242 |
| shape | sunday | g6c33b5a33e7f | 4 | 0.0% | 0 | — | — | — | 1.621 | 1.236 |
| shape | sunday | g9172f832cb1f | 11 | 0.0% | 0 | — | — | — | 1.618 | 0.977 |
| shape | sunday | g6fd547d550a3 | 4 | 0.0% | 0 | — | — | — | 1.616 | 1.219 |
| shape | sunday | g995ff1c6e8e3 | 4 | 0.0% | 0 | — | — | — | 1.616 | 1.219 |
| shape | sunday | gecb16761f302 | 4 | 0.0% | 0 | — | — | — | 1.616 | 1.219 |
| shape | sunday | g03ab7fe2cb7b | 4 | 0.0% | 0 | — | — | — | 1.616 | 1.219 |
| shape | sunday | g4e884445f747 | 4 | 0.0% | 0 | — | — | — | 1.616 | 1.219 |
| shape | sunday | g18bafbd7611b | 7 | 0.0% | 0 | — | — | — | 1.614 | 0.908 |
| shape | sunday | g241800c2d306 | 4 | 0.0% | 0 | — | — | — | 1.612 | 1.160 |
| shape | sunday | g0f1f108e1dd2 | 4 | 0.0% | 0 | — | — | — | 1.602 | 1.233 |
| shape | sunday | g6bb80bfa8395 | 4 | 0.0% | 0 | — | — | — | 1.599 | 1.163 |
| shape | sunday | g74e63f85a972 | 16 | 0.0% | 0 | — | — | — | 1.591 | 0.921 |
| shape | sunday | g101e81a9ead3 | 8 | 0.0% | 6 | 1.00 | 100.0% | 100.0% | 1.589 | 1.113 |
| shape | sunday | gb0a1e38f4aaf | 4 | 0.0% | 0 | — | — | — | 1.569 | 1.140 |
| shape | sunday | g5934c37c8c3b | 3 | 0.0% | 0 | — | — | — | 1.567 | 1.263 |
| shape | sunday | g059d06ba24ff | 7 | 0.0% | 0 | — | — | — | 1.564 | 0.962 |
| shape | sunday | g57837596eab6 | 16 | 0.0% | 0 | — | — | — | 1.564 | 1.100 |
| shape | sunday | g2df5d38129d3 | 8 | 0.0% | 6 | 1.00 | 100.0% | 100.0% | 1.562 | 1.052 |
| shape | sunday | g4f64ef39cc0e | 3 | 0.0% | 0 | — | — | — | 1.553 | 1.307 |
| shape | sunday | g583422b42d64 | 16 | 0.0% | 0 | — | — | — | 1.550 | 0.982 |
| shape | sunday | gc9afee9f5535 | 88 | 0.0% | 0 | — | — | — | 1.547 | 0.607 |
| shape | sunday | g5ef9181c5bc0 | 3 | 0.0% | 0 | — | — | — | 1.543 | 1.301 |
| shape | sunday | g8ea8f5be35c8 | 8 | 0.0% | 6 | 1.00 | 100.0% | 100.0% | 1.529 | 0.904 |
| shape | sunday | g03232d275af5 | 6 | 0.0% | 0 | — | — | — | 1.527 | 1.242 |
| shape | sunday | g3e7b98b2bec4 | 3 | 0.0% | 0 | — | — | — | 1.521 | 1.256 |
| shape | sunday | g0a1493e4d657 | 3 | 0.0% | 0 | — | — | — | 1.521 | 1.256 |
| shape | sunday | g2d86f72b5baf | 3 | 0.0% | 0 | — | — | — | 1.521 | 1.256 |
| shape | sunday | g927fa6d620c0 | 3 | 0.0% | 0 | — | — | — | 1.521 | 1.256 |
| shape | sunday | gb731838f6d70 | 3 | 0.0% | 0 | — | — | — | 1.521 | 1.256 |
| shape | sunday | gba09dd7e3eda | 7 | 0.0% | 0 | — | — | — | 1.517 | 0.767 |
| shape | sunday | gee55e316dbe8 | 4 | 0.0% | 0 | — | — | — | 1.512 | 0.871 |
| shape | sunday | g168106f405c4 | 3 | 0.0% | 0 | — | — | — | 1.511 | 1.226 |
| shape | sunday | g0605fe721f1a | 4 | 0.0% | 0 | — | — | — | 1.493 | 0.778 |
| shape | sunday | g701147c87ce2 | 4 | 0.0% | 0 | — | — | — | 1.493 | 0.778 |
| shape | sunday | gb1a428d9a32f | 4 | 0.0% | 0 | — | — | — | 1.493 | 0.778 |
| shape | sunday | g572fa7596b28 | 4 | 0.0% | 0 | — | — | — | 1.491 | 0.867 |
| shape | sunday | g0ad46ca2aeac | 3 | 0.0% | 0 | — | — | — | 1.489 | 1.214 |
| shape | sunday | g45450ebd25e1 | 3 | 0.0% | 0 | — | — | — | 1.485 | 1.067 |
| shape | sunday | g223432eee6af | 4 | 0.0% | 0 | — | — | — | 1.484 | 0.837 |
| shape | sunday | gcaf0a2345cce | 15 | 0.0% | 0 | — | — | — | 1.470 | 0.971 |
| shape | sunday | geadad39d73bd | 12 | 0.0% | 6 | 1.00 | 100.0% | 100.0% | 1.465 | 0.994 |
| shape | sunday | g94cba422b90d | 15 | 0.0% | 0 | — | — | — | 1.457 | 0.933 |
| shape | sunday | g0f5ee06ebdbe | 3 | 0.0% | 0 | — | — | — | 1.447 | 1.112 |
| shape | sunday | g6d4c97268581 | 8 | 0.0% | 0 | — | — | — | 1.437 | 0.478 |
| shape | sunday | g195c42c9be8a | 3 | 0.0% | 0 | — | — | — | 1.432 | 1.256 |
| shape | sunday | gce50290fc8e0 | 15 | 0.0% | 0 | — | — | — | 1.415 | 0.893 |
| shape | sunday | ge59ced6d4e80 | 4 | 0.0% | 0 | — | — | — | 1.396 | 1.075 |
| shape | sunday | gf4f350e020d3 | 4 | 0.0% | 0 | — | — | — | 1.396 | 1.075 |
| shape | sunday | gfdb81324e3b0 | 5 | 0.0% | 0 | — | — | — | 1.383 | 0.835 |
| shape | sunday | g4974134c0609 | 4 | 0.0% | 0 | — | — | — | 1.379 | 1.027 |
| shape | sunday | ga20732c127df | 3 | 0.0% | 0 | — | — | — | 1.377 | 0.837 |
| shape | sunday | gea2a0c0e9834 | 6 | 0.0% | 0 | — | — | — | 1.359 | 0.934 |
| shape | sunday | g3ddefb906578 | 6 | 0.0% | 0 | — | — | — | 1.350 | 0.523 |
| shape | sunday | g3d905bfb41e2 | 6 | 0.0% | 0 | — | — | — | 1.347 | 0.762 |
| shape | sunday | gadd5b16268c0 | 6 | 0.0% | 0 | — | — | — | 1.339 | 0.794 |
| shape | sunday | ga77430b539b8 | 5 | 0.0% | 0 | — | — | — | 1.327 | 0.364 |
| shape | sunday | ge4704b4f828a | 3 | 0.0% | 0 | — | — | — | 1.326 | 0.965 |
| shape | sunday | g7bdb83750ef9 | 7 | 0.0% | 0 | — | — | — | 1.325 | 0.276 |
| shape | sunday | blind_sol | 17 | 0.0% | 0 | — | — | — | 1.325 | 0.242 |
| shape | sunday | g06265f428fd6 | 4 | 0.0% | 0 | — | — | — | 1.314 | 0.759 |
| shape | sunday | g1d305d336a55 | 4 | 0.0% | 0 | — | — | — | 1.301 | 0.841 |
| shape | sunday | g255e3c4fa35a | 4 | 0.0% | 0 | — | — | — | 1.290 | 0.447 |
| shape | sunday | gf88cd5903707 | 3 | 0.0% | 0 | — | — | — | 1.284 | 0.790 |
| shape | sunday | gd978de76fa6a | 1 | 0.0% | 0 | — | — | — | 1.283 | 1.283 |
| shape | sunday | g1609c0d79fa8 | 4 | 0.0% | 0 | — | — | — | 1.278 | 0.946 |
| shape | sunday | g7dc45ecc8ded | 5 | 0.0% | 0 | — | — | — | 1.278 | 0.355 |
| shape | sunday | blind_astra | 18 | 0.0% | 0 | — | — | — | 1.230 | 0.113 |
| shape | sunday | g0c7ffd0f6ea2 | 33 | 0.0% | 0 | — | — | — | 1.214 | 0.287 |
| shape | sunday | gb9d68555c5ce | 5 | 0.0% | 0 | — | — | — | 1.211 | 0.486 |
| shape | sunday | g3b36a454b385 | 7 | 0.0% | 0 | — | — | — | 1.210 | 0.422 |
| shape | sunday | gf588eb311996 | 7 | 0.0% | 0 | — | — | — | 1.210 | 0.422 |
| shape | sunday | gba3dfe336c72 | 5 | 0.0% | 0 | — | — | — | 1.206 | 0.904 |
| shape | sunday | gca7047b23b37 | 1 | 0.0% | 0 | — | — | — | 1.197 | 1.197 |
| shape | sunday | ga8761adbf3ed | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| shape | sunday | gbbbc71f6a891 | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| shape | sunday | g73079dcdfbbe | 1 | 0.0% | 0 | — | — | — | 1.192 | 1.192 |
| shape | sunday | ours | 16 | 0.0% | 0 | — | — | — | 1.189 | 0.218 |
| shape | sunday | g082ae461c1fd | 3 | 0.0% | 0 | — | — | — | 1.187 | 0.985 |
| shape | sunday | g259a54fec7a3 | 7 | 0.0% | 0 | — | — | — | 1.185 | 0.276 |
| shape | sunday | g7e0623967523 | 3 | 0.0% | 0 | — | — | — | 1.185 | 0.694 |
| shape | sunday | gc5f952720b08 | 4 | 0.0% | 0 | — | — | — | 1.176 | 0.595 |
| shape | sunday | g051b6bca488d | 2 | 0.0% | 0 | — | — | — | 1.152 | 0.965 |
| shape | sunday | blind_opus | 12 | 0.0% | 0 | — | — | — | 1.152 | 0.134 |
| shape | sunday | ged912156dd11 | 6 | 0.0% | 0 | — | — | — | 1.130 | 0.000 |
| shape | sunday | gef16bf0785eb | 6 | 0.0% | 0 | — | — | — | 1.120 | 0.577 |
| shape | sunday | g8f50dc4be999 | 8 | 0.0% | 0 | — | — | — | 1.118 | 0.264 |
| shape | sunday | g9cb83a10289b | 6 | 0.0% | 0 | — | — | — | 1.112 | 0.636 |
| shape | sunday | g1f0d5b3c1a33 | 24 | 0.0% | 0 | — | — | — | 1.101 | 0.104 |
| shape | sunday | gb5caf77f5822 | 24 | 0.0% | 0 | — | — | — | 1.082 | 0.142 |
| shape | sunday | g21cd805732ec | 15 | 0.0% | 0 | — | — | — | 1.081 | 0.238 |
| shape | sunday | g2b9ab587d370 | 6 | 0.0% | 0 | — | — | — | 1.072 | 0.240 |
| shape | sunday | gd4e31fabe5a9 | 27 | 0.0% | 0 | — | — | — | 1.071 | 0.058 |
| shape | sunday | g78f5a25f48c4 | 5 | 0.0% | 0 | — | — | — | 1.061 | 0.721 |
| shape | sunday | g569c344fd250 | 6 | 0.0% | 0 | — | — | — | 1.056 | 0.008 |
| shape | sunday | g8e1304176320 | 6 | 0.0% | 0 | — | — | — | 1.050 | 0.401 |
| shape | sunday | g140e147dfa8c | 5 | 0.0% | 0 | — | — | — | 1.019 | 0.620 |
| shape | sunday | g16e340027f28 | 6 | 0.0% | 0 | — | — | — | 1.010 | 0.009 |
| shape | sunday | g3192232c58b1 | 1 | 0.0% | 0 | — | — | — | 1.008 | 1.008 |
| shape | sunday | gbb6f1757075c | 5 | 0.0% | 0 | — | — | — | 0.994 | 0.186 |
| shape | sunday | gc8da04de08b6 | 1 | 0.0% | 0 | — | — | — | 0.992 | 0.992 |
| shape | sunday | g4d55404ad6da | 1 | 0.0% | 0 | — | — | — | 0.989 | 0.989 |
| shape | sunday | g24fd1ca961d2 | 1 | 0.0% | 0 | — | — | — | 0.981 | 0.981 |
| shape | sunday | g4b3dd6907461 | 1 | 0.0% | 0 | — | — | — | 0.978 | 0.978 |
| shape | sunday | g99a47c960b35 | 3 | 0.0% | 0 | — | — | — | 0.966 | 0.528 |
| shape | sunday | ga10d9c375e54 | 6 | 0.0% | 0 | — | — | — | 0.955 | 0.448 |
| shape | sunday | ge560b12768e7 | 6 | 0.0% | 0 | — | — | — | 0.948 | 0.015 |
| shape | sunday | g4f10f2ea7b1c | 6 | 0.0% | 0 | — | — | — | 0.928 | 0.259 |
| shape | sunday | g0db4229948d3 | 4 | 0.0% | 0 | — | — | — | 0.922 | 0.035 |
| shape | sunday | gb850b4f3aa40 | 8 | 0.0% | 0 | — | — | — | 0.892 | 0.394 |
| shape | sunday | g95d662c298bf | 6 | 0.0% | 0 | — | — | — | 0.888 | 0.058 |
| shape | sunday | g1c92e5b32601 | 6 | 0.0% | 0 | — | — | — | 0.885 | 0.094 |
| shape | sunday | g5f5156c4a76d | 6 | 0.0% | 0 | — | — | — | 0.855 | 0.309 |
| shape | sunday | g5ac3532bb208 | 33 | 0.0% | 0 | — | — | — | 0.840 | 0.055 |
| shape | sunday | g93474726b931 | 4 | 0.0% | 0 | — | — | — | 0.825 | 0.179 |
| shape | sunday | ge7ae55db23aa | 8 | 0.0% | 0 | — | — | — | 0.784 | 0.105 |
| shape | sunday | ge6ceae0c6d79 | 4 | 0.0% | 0 | — | — | — | 0.774 | 0.177 |
| shape | sunday | g6a1b15ab06a9 | 5 | 0.0% | 0 | — | — | — | 0.730 | 0.226 |
| shape | sunday | g15b4953cce47 | 8 | 0.0% | 0 | — | — | — | 0.692 | 0.004 |
| shape | sunday | gc59ec49d21f7 | 6 | 0.0% | 0 | — | — | — | 0.692 | 0.004 |
| shape | sunday | g3be3603d1c1f | 7 | 0.0% | 0 | — | — | — | 0.678 | 0.001 |
| shape | sunday | gb6bb47ccedc0 | 7 | 0.0% | 0 | — | — | — | 0.678 | 0.001 |
| shape | sunday | g10f8a0c1f067 | 8 | 0.0% | 0 | — | — | — | 0.674 | 0.059 |
| shape | sunday | g9f149ba4c296 | 5 | 0.0% | 0 | — | — | — | 0.646 | 0.001 |
| shape | sunday | g91d57514ac7e | 6 | 0.0% | 0 | — | — | — | 0.646 | 0.195 |
| shape | sunday | ga8365ca4e4c3 | 4 | 0.0% | 0 | — | — | — | 0.592 | 0.035 |
| shape | sunday | g5621b9e326d6 | 4 | 0.0% | 0 | — | — | — | 0.531 | 0.000 |
| shape | sunday | g848ea671cbba | 4 | 0.0% | 0 | — | — | — | 0.505 | 0.002 |
| shape | sunday | g103ae30630b1 | 1 | 0.0% | 0 | — | — | — | 0.461 | 0.461 |
| shape | sunday | gc925fe60422b | 5 | 0.0% | 0 | — | — | — | 0.444 | 0.000 |
| shape | sunday | gd35e696b8e75 | 6 | 0.0% | 0 | — | — | — | 0.336 | 0.000 |
| shape | sunday | g78c2c4170c06 | 6 | 0.0% | 0 | — | — | — | 0.315 | 0.000 |
| shape | sunday | g886a029ec202 | 4 | 0.0% | 0 | — | — | — | 0.304 | 0.000 |
| shape | sunday | g4d158a2dfebc | 37 | 0.0% | 0 | — | — | — | 0.231 | 0.000 |
| shape | sunday | g51b6e790575f | 8 | 0.0% | 0 | — | — | — | 0.204 | 0.000 |
| shape | sunday | g94fce85cca67 | 7 | 0.0% | 0 | — | — | — | 0.203 | 0.000 |
| shape | sunday | gb26de4b2df62 | 7 | 0.0% | 0 | — | — | — | 0.203 | 0.000 |
| shape | sunday | g200099594a54 | 8 | 0.0% | 0 | — | — | — | 0.069 | 0.000 |
| shape | sunday | g749b777b6545 | 4 | 0.0% | 0 | — | — | — | 0.010 | 0.003 |
| shape | sunday | gb7fc744f8a8b | 5 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | sunday | gdbbbed743d5d | 4 | 75.0% | 0 | — | — | — | 0.519 | 0.017 |
| shape | sunday | reference | 12 | 41.7% | 0 | — | — | — | 0.427 | 0.015 |

## Varied settings

| Split | Value | Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|---|---|
| family | cheap_vs_expensive_suppliers | g059d06ba24ff | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g18bafbd7611b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g9172f832cb1f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | gebc524248d82 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g0c7ffd0f6ea2 | 1 | 0.0% | 0 | — | — | — | 0.628 | 0.628 |
| family | cheap_vs_expensive_suppliers | g3b36a454b385 | 1 | 0.0% | 0 | — | — | — | 0.628 | 0.628 |
| family | cheap_vs_expensive_suppliers | gf588eb311996 | 1 | 0.0% | 0 | — | — | — | 0.628 | 0.628 |
| family | cheap_vs_expensive_suppliers | g259a54fec7a3 | 1 | 0.0% | 0 | — | — | — | 0.584 | 0.584 |
| family | cheap_vs_expensive_suppliers | g7bdb83750ef9 | 1 | 0.0% | 0 | — | — | — | 0.584 | 0.584 |
| family | cheap_vs_expensive_suppliers | g5ac3532bb208 | 1 | 0.0% | 0 | — | — | — | 0.255 | 0.255 |
| family | cheap_vs_expensive_suppliers | g15b4953cce47 | 1 | 0.0% | 0 | — | — | — | 0.222 | 0.222 |
| family | cheap_vs_expensive_suppliers | ge7ae55db23aa | 1 | 0.0% | 0 | — | — | — | 0.222 | 0.222 |
| family | cheap_vs_expensive_suppliers | g3be3603d1c1f | 1 | 0.0% | 0 | — | — | — | 0.002 | 0.002 |
| family | cheap_vs_expensive_suppliers | gb6bb47ccedc0 | 1 | 0.0% | 0 | — | — | — | 0.002 | 0.002 |
| family | cheap_vs_expensive_suppliers | g200099594a54 | 1 | 0.0% | 0 | — | — | — | 0.001 | 0.001 |
| family | cheap_vs_expensive_suppliers | g51b6e790575f | 1 | 0.0% | 0 | — | — | — | 0.001 | 0.001 |
| family | cheap_vs_expensive_suppliers | g4d158a2dfebc | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | cheap_vs_expensive_suppliers | g94fce85cca67 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | cheap_vs_expensive_suppliers | gb26de4b2df62 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | default_like | gb5caf77f5822 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | default_like | g0c7ffd0f6ea2 | 1 | 0.0% | 0 | — | — | — | 1.879 | 1.879 |
| family | default_like | blind_astra | 2 | 0.0% | 0 | — | — | — | 1.502 | 1.005 |
| family | default_like | blind_opus | 2 | 0.0% | 0 | — | — | — | 1.221 | 0.441 |
| family | default_like | reference | 1 | 0.0% | 0 | — | — | — | 1.115 | 1.115 |
| family | default_like | blind_sol | 2 | 0.0% | 0 | — | — | — | 1.019 | 0.039 |
| family | default_like | g5ac3532bb208 | 2 | 0.0% | 0 | — | — | — | 0.899 | 0.715 |
| family | default_like | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 0.706 | 0.706 |
| family | default_like | ours | 2 | 0.0% | 0 | — | — | — | 0.542 | 0.377 |
| family | default_like | rival_best | 1 | 0.0% | 0 | — | — | — | 0.419 | 0.419 |
| family | default_like | gd4e31fabe5a9 | 2 | 0.0% | 0 | — | — | — | 0.366 | 0.317 |
| family | default_like | g1f0d5b3c1a33 | 1 | 0.0% | 0 | — | — | — | 0.319 | 0.319 |
| family | default_like | edge_refinance_portfolio | 1 | 0.0% | 0 | — | — | — | 0.294 | 0.294 |
| family | default_like | g4d158a2dfebc | 1 | 0.0% | 0 | — | — | — | 0.125 | 0.125 |
| family | few_big_zones | g569c344fd250 | 1 | 0.0% | 0 | — | — | — | 1.353 | 1.353 |
| family | few_big_zones | g16e340027f28 | 1 | 0.0% | 0 | — | — | — | 0.645 | 0.645 |
| family | few_big_zones | gc59ec49d21f7 | 1 | 0.0% | 0 | — | — | — | 0.018 | 0.018 |
| family | few_big_zones | g78c2c4170c06 | 1 | 0.0% | 0 | — | — | — | 0.007 | 0.007 |
| family | few_outposts | g5ac3532bb208 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g74e63f85a972 | 1 | 0.0% | 0 | — | — | — | 1.320 | 1.320 |
| family | few_outposts | ga3488549c115 | 1 | 0.0% | 0 | — | — | — | 1.176 | 1.176 |
| family | few_outposts | gce50290fc8e0 | 1 | 0.0% | 0 | — | — | — | 1.176 | 1.176 |
| family | few_outposts | g3156d50734a1 | 1 | 0.0% | 0 | — | — | — | 1.148 | 1.148 |
| family | few_outposts | g859d73026894 | 1 | 0.0% | 0 | — | — | — | 0.980 | 0.980 |
| family | few_outposts | g94cba422b90d | 1 | 0.0% | 0 | — | — | — | 0.980 | 0.980 |
| family | few_outposts | gc2f397356507 | 1 | 0.0% | 0 | — | — | — | 0.940 | 0.940 |
| family | few_outposts | g891d8220e5ac | 1 | 0.0% | 0 | — | — | — | 0.898 | 0.898 |
| family | few_outposts | g19826772df59 | 1 | 0.0% | 0 | — | — | — | 0.870 | 0.870 |
| family | few_outposts | gcaf0a2345cce | 1 | 0.0% | 0 | — | — | — | 0.870 | 0.870 |
| family | few_outposts | g21cd805732ec | 1 | 0.0% | 0 | — | — | — | 0.815 | 0.815 |
| family | few_outposts | gbb8eb6a9443d | 1 | 0.0% | 0 | — | — | — | 0.815 | 0.815 |
| family | few_outposts | g0c7ffd0f6ea2 | 1 | 0.0% | 0 | — | — | — | 0.629 | 0.629 |
| family | few_outposts | g583422b42d64 | 1 | 0.0% | 0 | — | — | — | 0.579 | 0.579 |
| family | few_outposts | g592ac35cd40d | 1 | 0.0% | 0 | — | — | — | 0.579 | 0.579 |
| family | few_outposts | g4c7f4e9f55d9 | 1 | 0.0% | 0 | — | — | — | 0.349 | 0.349 |
| family | few_outposts | g4d158a2dfebc | 1 | 0.0% | 0 | — | — | — | 0.275 | 0.275 |
| family | few_outposts | g57837596eab6 | 1 | 0.0% | 0 | — | — | — | 0.216 | 0.216 |
| family | few_outposts | g617aca18b63a | 1 | 0.0% | 0 | — | — | — | 0.216 | 0.216 |
| family | few_outposts | gf35117478c47 | 1 | 0.0% | 0 | — | — | — | 0.216 | 0.216 |
| family | few_outposts | reference | 1 | 100.0% | 0 | — | — | — | 0.111 | 0.111 |
| family | high_overlap | gf88cd5903707 | 1 | 0.0% | 0 | — | — | — | 1.562 | 1.562 |
| family | high_overlap | g2df5d38129d3 | 1 | 0.0% | 0 | — | — | — | 1.439 | 1.439 |
| family | high_overlap | g8ea8f5be35c8 | 1 | 0.0% | 0 | — | — | — | 1.397 | 1.397 |
| family | high_overlap | g439b151c80f6 | 1 | 0.0% | 0 | — | — | — | 1.329 | 1.329 |
| family | high_overlap | g101e81a9ead3 | 1 | 0.0% | 0 | — | — | — | 1.280 | 1.280 |
| family | high_overlap | g16e358f05ba1 | 1 | 0.0% | 0 | — | — | — | 1.261 | 1.261 |
| family | high_overlap | gd6ca682f491f | 1 | 0.0% | 0 | — | — | — | 1.217 | 1.217 |
| family | high_overlap | g051b6bca488d | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| family | high_overlap | geadad39d73bd | 1 | 0.0% | 0 | — | — | — | 1.090 | 1.090 |
| family | high_overlap | ge4704b4f828a | 1 | 0.0% | 0 | — | — | — | 0.883 | 0.883 |
| family | high_overlap | g082ae461c1fd | 1 | 0.0% | 0 | — | — | — | 0.875 | 0.875 |
| family | huge_shelves | edge_refinance_portfolio | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | rival_best | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 1.957 | 1.957 |
| family | huge_shelves | blind_astra | 1 | 0.0% | 0 | — | — | — | 0.572 | 0.572 |
| family | huge_shelves | g1f0d5b3c1a33 | 1 | 0.0% | 0 | — | — | — | 0.173 | 0.173 |
| family | huge_shelves | reference | 1 | 0.0% | 0 | — | — | — | 0.063 | 0.063 |
| family | huge_shelves | g4d158a2dfebc | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | no_overlap | g03232d275af5 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | g0c7ffd0f6ea2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | g16e340027f28 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | g2b9ab587d370 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | g3ddefb906578 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | g569c344fd250 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | g5ac3532bb208 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | ga77430b539b8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | gadd5b16268c0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | ge560b12768e7 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | g8e1304176320 | 1 | 0.0% | 0 | — | — | — | 1.799 | 1.799 |
| family | no_overlap | g91d57514ac7e | 1 | 0.0% | 0 | — | — | — | 1.767 | 1.767 |
| family | no_overlap | ga10d9c375e54 | 1 | 0.0% | 0 | — | — | — | 1.656 | 1.656 |
| family | no_overlap | g1f0d5b3c1a33 | 1 | 0.0% | 0 | — | — | — | 1.524 | 1.524 |
| family | no_overlap | gef16bf0785eb | 1 | 0.0% | 0 | — | — | — | 1.418 | 1.418 |
| family | no_overlap | gd4e31fabe5a9 | 1 | 0.0% | 0 | — | — | — | 1.376 | 1.376 |
| family | no_overlap | gb5caf77f5822 | 1 | 0.0% | 0 | — | — | — | 1.195 | 1.195 |
| family | no_overlap | g9f149ba4c296 | 1 | 0.0% | 0 | — | — | — | 1.154 | 1.154 |
| family | no_overlap | g5f5156c4a76d | 1 | 0.0% | 0 | — | — | — | 1.114 | 1.114 |
| family | no_overlap | g95d662c298bf | 1 | 0.0% | 0 | — | — | — | 1.087 | 1.087 |
| family | no_overlap | g6a1b15ab06a9 | 1 | 0.0% | 0 | — | — | — | 0.923 | 0.923 |
| family | no_overlap | gc925fe60422b | 1 | 0.0% | 0 | — | — | — | 0.288 | 0.288 |
| family | no_overlap | gc59ec49d21f7 | 1 | 0.0% | 0 | — | — | — | 0.111 | 0.111 |
| family | no_overlap | g78c2c4170c06 | 1 | 0.0% | 0 | — | — | — | 0.097 | 0.097 |
| family | no_overlap | g4d158a2dfebc | 1 | 0.0% | 0 | — | — | — | 0.070 | 0.070 |
| family | no_overlap | g4f10f2ea7b1c | 1 | 0.0% | 0 | — | — | — | 0.065 | 0.065 |
| family | no_overlap | g7dc45ecc8ded | 1 | 0.0% | 0 | — | — | — | 0.063 | 0.063 |
| family | no_overlap | gbb6f1757075c | 1 | 0.0% | 0 | — | — | — | 0.061 | 0.061 |
| family | no_overlap | g9cb83a10289b | 1 | 0.0% | 0 | — | — | — | 0.054 | 0.054 |
| family | no_overlap | g1c92e5b32601 | 1 | 0.0% | 0 | — | — | — | 0.051 | 0.051 |
| family | no_overlap | gb9d68555c5ce | 1 | 0.0% | 0 | — | — | — | 0.045 | 0.045 |
| family | no_overlap | g3d905bfb41e2 | 1 | 0.0% | 0 | — | — | — | 0.044 | 0.044 |
| family | one_supplier | g5ac3532bb208 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 1.871 | 1.743 |
| family | one_supplier | gb5caf77f5822 | 1 | 0.0% | 0 | — | — | — | 0.819 | 0.819 |
| family | sampled | edge_refinance_portfolio | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g03232d275af5 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g051b6bca488d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g059d06ba24ff | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g082ae461c1fd | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g0ad46ca2aeac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g0f5ee06ebdbe | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g101e81a9ead3 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g10f8a0c1f067 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g15b4953cce47 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g168106f405c4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g16e358f05ba1 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g259a54fec7a3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g2df5d38129d3 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g3b36a454b385 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g3d905bfb41e2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g3ddefb906578 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g439b151c80f6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g4f64ef39cc0e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g5934c37c8c3b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g5f5156c4a76d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g6a1b15ab06a9 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g78f5a25f48c4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g7bdb83750ef9 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g8e1304176320 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g8ea8f5be35c8 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g927fa6d620c0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g9cb83a10289b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g9f149ba4c296 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ga10d9c375e54 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gadd5b16268c0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gb850b4f3aa40 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gba3dfe336c72 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gc9afee9f5535 | 6 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gd6ca682f491f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ge4704b4f828a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ge560b12768e7 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ge7ae55db23aa | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gebc524248d82 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gf588eb311996 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gf88cd5903707 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | rival_best | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g91d57514ac7e | 1 | 0.0% | 0 | — | — | — | 1.939 | 1.939 |
| family | sampled | gdc481796de90 | 1 | 0.0% | 0 | — | — | — | 1.789 | 1.789 |
| family | sampled | gae089f552ace | 1 | 0.0% | 0 | — | — | — | 1.771 | 1.771 |
| family | sampled | g0c26086e5156 | 1 | 0.0% | 0 | — | — | — | 1.770 | 1.770 |
| family | sampled | ge1147d9551dc | 1 | 0.0% | 0 | — | — | — | 1.759 | 1.759 |
| family | sampled | gcaf0a2345cce | 3 | 0.0% | 0 | — | — | — | 1.588 | 0.816 |
| family | sampled | gd4e31fabe5a9 | 4 | 0.0% | 0 | — | — | — | 1.545 | 0.693 |
| family | sampled | g21cd805732ec | 3 | 0.0% | 0 | — | — | — | 1.512 | 1.154 |
| family | sampled | ours | 4 | 0.0% | 0 | — | — | — | 1.479 | 0.880 |
| family | sampled | ga77430b539b8 | 1 | 0.0% | 0 | — | — | — | 1.455 | 1.455 |
| family | sampled | gce50290fc8e0 | 3 | 0.0% | 0 | — | — | — | 1.452 | 0.641 |
| family | sampled | g0c7ffd0f6ea2 | 6 | 0.0% | 0 | — | — | — | 1.411 | 0.460 |
| family | sampled | gb6bb47ccedc0 | 1 | 0.0% | 0 | — | — | — | 1.405 | 1.405 |
| family | sampled | g5ac3532bb208 | 5 | 0.0% | 0 | — | — | — | 1.316 | 0.276 |
| family | sampled | blind_sol | 1 | 0.0% | 0 | — | — | — | 1.268 | 1.268 |
| family | sampled | gb5caf77f5822 | 5 | 0.0% | 0 | — | — | — | 1.116 | 0.379 |
| family | sampled | geadad39d73bd | 2 | 0.0% | 0 | — | — | — | 1.038 | 0.075 |
| family | sampled | g1f0d5b3c1a33 | 5 | 0.0% | 0 | — | — | — | 0.955 | 0.193 |
| family | sampled | g94cba422b90d | 3 | 0.0% | 0 | — | — | — | 0.951 | 0.075 |
| family | sampled | g583422b42d64 | 3 | 0.0% | 0 | — | — | — | 0.915 | 0.075 |
| family | sampled | blind_astra | 2 | 0.0% | 0 | — | — | — | 0.755 | 0.250 |
| family | sampled | g57837596eab6 | 3 | 0.0% | 0 | — | — | — | 0.736 | 0.075 |
| family | sampled | g74e63f85a972 | 3 | 0.0% | 0 | — | — | — | 0.677 | 0.037 |
| family | sampled | g4f10f2ea7b1c | 1 | 0.0% | 0 | — | — | — | 0.591 | 0.591 |
| family | sampled | g8f50dc4be999 | 1 | 0.0% | 0 | — | — | — | 0.568 | 0.568 |
| family | sampled | gb9d68555c5ce | 1 | 0.0% | 0 | — | — | — | 0.548 | 0.548 |
| family | sampled | g7dc45ecc8ded | 1 | 0.0% | 0 | — | — | — | 0.510 | 0.510 |
| family | sampled | gef16bf0785eb | 1 | 0.0% | 0 | — | — | — | 0.471 | 0.471 |
| family | sampled | gbb6f1757075c | 1 | 0.0% | 0 | — | — | — | 0.327 | 0.327 |
| family | sampled | g2b9ab587d370 | 1 | 0.0% | 0 | — | — | — | 0.296 | 0.296 |
| family | sampled | g95d662c298bf | 1 | 0.0% | 0 | — | — | — | 0.245 | 0.245 |
| family | sampled | g1c92e5b32601 | 1 | 0.0% | 0 | — | — | — | 0.161 | 0.161 |
| family | sampled | gc925fe60422b | 1 | 0.0% | 0 | — | — | — | 0.115 | 0.115 |
| family | sampled | g200099594a54 | 1 | 0.0% | 0 | — | — | — | 0.088 | 0.088 |
| family | sampled | g51b6e790575f | 1 | 0.0% | 0 | — | — | — | 0.088 | 0.088 |
| family | sampled | g6d4c97268581 | 1 | 0.0% | 0 | — | — | — | 0.075 | 0.075 |
| family | sampled | gd35e696b8e75 | 1 | 0.0% | 0 | — | — | — | 0.072 | 0.072 |
| family | sampled | g4d158a2dfebc | 4 | 0.0% | 0 | — | — | — | 0.067 | 0.001 |
| family | sampled | gba09dd7e3eda | 1 | 0.0% | 0 | — | — | — | 0.060 | 0.060 |
| family | sampled | g140e147dfa8c | 1 | 0.0% | 0 | — | — | — | 0.042 | 0.042 |
| family | sampled | gb7fc744f8a8b | 1 | 0.0% | 0 | — | — | — | 0.042 | 0.042 |
| family | sampled | gea2a0c0e9834 | 1 | 0.0% | 0 | — | — | — | 0.042 | 0.042 |
| family | sampled | gfdb81324e3b0 | 1 | 0.0% | 0 | — | — | — | 0.042 | 0.042 |
| family | sampled | ged912156dd11 | 1 | 0.0% | 0 | — | — | — | 0.019 | 0.019 |
| family | sampled | reference | 1 | 0.0% | 0 | — | — | — | 0.013 | 0.013 |
| family | sampled | g3be3603d1c1f | 1 | 0.0% | 0 | — | — | — | 0.012 | 0.012 |
| family | sampled | g94fce85cca67 | 1 | 0.0% | 0 | — | — | — | 0.009 | 0.009 |
| family | sampled | g18bafbd7611b | 1 | 0.0% | 0 | — | — | — | 0.007 | 0.007 |
| family | sampled | gb26de4b2df62 | 1 | 0.0% | 0 | — | — | — | 0.007 | 0.007 |
| family | sampled | g9172f832cb1f | 1 | 0.0% | 0 | — | — | — | 0.006 | 0.006 |
| family | tiny_shelves | edge_refinance_portfolio | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | tiny_shelves | gcaf0a2345cce | 1 | 0.0% | 0 | — | — | — | 1.055 | 1.055 |
| family | tiny_shelves | gba09dd7e3eda | 1 | 0.0% | 0 | — | — | — | 1.037 | 1.037 |
| family | tiny_shelves | g74e63f85a972 | 1 | 0.0% | 0 | — | — | — | 1.023 | 1.023 |
| family | tiny_shelves | gce50290fc8e0 | 1 | 0.0% | 0 | — | — | — | 1.005 | 1.005 |
| family | tiny_shelves | g8f50dc4be999 | 1 | 0.0% | 0 | — | — | — | 1.001 | 1.001 |
| family | tiny_shelves | g57837596eab6 | 1 | 0.0% | 0 | — | — | — | 0.997 | 0.997 |
| family | tiny_shelves | g583422b42d64 | 1 | 0.0% | 0 | — | — | — | 0.997 | 0.997 |
| family | tiny_shelves | g6d4c97268581 | 1 | 0.0% | 0 | — | — | — | 0.997 | 0.997 |
| family | tiny_shelves | g94cba422b90d | 1 | 0.0% | 0 | — | — | — | 0.988 | 0.988 |
| family | tiny_shelves | g7e0623967523 | 1 | 0.0% | 0 | — | — | — | 0.980 | 0.980 |
| family | tiny_shelves | gb850b4f3aa40 | 1 | 0.0% | 0 | — | — | — | 0.879 | 0.879 |
| family | tiny_shelves | g21cd805732ec | 1 | 0.0% | 0 | — | — | — | 0.821 | 0.821 |
| family | tiny_shelves | blind_sol | 1 | 0.0% | 0 | — | — | — | 0.777 | 0.777 |
| family | tiny_shelves | rival_best | 1 | 0.0% | 0 | — | — | — | 0.560 | 0.560 |
| family | tiny_shelves | g10f8a0c1f067 | 1 | 0.0% | 0 | — | — | — | 0.472 | 0.472 |
| family | tiny_shelves | gd4e31fabe5a9 | 1 | 0.0% | 0 | — | — | — | 0.444 | 0.444 |
| family | tiny_shelves | g0c7ffd0f6ea2 | 1 | 0.0% | 0 | — | — | — | 0.195 | 0.195 |
| family | tiny_shelves | reference | 1 | 0.0% | 0 | — | — | — | 0.126 | 0.126 |
| family | tiny_shelves | g4d158a2dfebc | 1 | 0.0% | 0 | — | — | — | 0.090 | 0.090 |
| family | tiny_shelves | gd35e696b8e75 | 1 | 0.0% | 0 | — | — | — | 0.013 | 0.013 |
| field | blind | g3ddefb906578 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | blind | gadd5b16268c0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | blind | gdc481796de90 | 1 | 0.0% | 0 | — | — | — | 1.789 | 1.789 |
| field | blind | gae089f552ace | 1 | 0.0% | 0 | — | — | — | 1.771 | 1.771 |
| field | blind | g0c26086e5156 | 1 | 0.0% | 0 | — | — | — | 1.770 | 1.770 |
| field | blind | ge1147d9551dc | 1 | 0.0% | 0 | — | — | — | 1.759 | 1.759 |
| field | blind | ga77430b539b8 | 1 | 0.0% | 0 | — | — | — | 1.455 | 1.455 |
| field | blind | g94cba422b90d | 2 | 0.0% | 0 | — | — | — | 1.389 | 1.192 |
| field | blind | gcaf0a2345cce | 2 | 0.0% | 0 | — | — | — | 1.382 | 0.816 |
| field | blind | g583422b42d64 | 2 | 0.0% | 0 | — | — | — | 1.335 | 1.134 |
| field | blind | g21cd805732ec | 2 | 0.0% | 0 | — | — | — | 1.268 | 1.154 |
| field | blind | gce50290fc8e0 | 2 | 0.0% | 0 | — | — | — | 1.179 | 0.641 |
| field | blind | g57837596eab6 | 2 | 0.0% | 0 | — | — | — | 1.066 | 0.624 |
| field | blind | g74e63f85a972 | 2 | 0.0% | 0 | — | — | — | 0.977 | 0.037 |
| field | blind | g0c7ffd0f6ea2 | 1 | 0.0% | 0 | — | — | — | 0.846 | 0.846 |
| field | blind | gb5caf77f5822 | 1 | 0.0% | 0 | — | — | — | 0.611 | 0.611 |
| field | blind | g4f10f2ea7b1c | 1 | 0.0% | 0 | — | — | — | 0.591 | 0.591 |
| field | blind | gef16bf0785eb | 1 | 0.0% | 0 | — | — | — | 0.471 | 0.471 |
| field | blind | gbb6f1757075c | 1 | 0.0% | 0 | — | — | — | 0.327 | 0.327 |
| field | blind | g2b9ab587d370 | 1 | 0.0% | 0 | — | — | — | 0.296 | 0.296 |
| field | blind | g95d662c298bf | 1 | 0.0% | 0 | — | — | — | 0.245 | 0.245 |
| field | blind | g1c92e5b32601 | 1 | 0.0% | 0 | — | — | — | 0.161 | 0.161 |
| field | blind | gc925fe60422b | 1 | 0.0% | 0 | — | — | — | 0.115 | 0.115 |
| field | invasion | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 1.957 | 1.957 |
| field | invasion | edge_refinance_portfolio | 3 | 0.0% | 0 | — | — | — | 1.431 | 0.294 |
| field | invasion | rival_best | 3 | 0.0% | 0 | — | — | — | 0.993 | 0.419 |
| field | invasion | ours | 2 | 0.0% | 0 | — | — | — | 0.707 | 0.377 |
| field | invasion | g5ac3532bb208 | 2 | 0.0% | 0 | — | — | — | 0.694 | 0.304 |
| field | invasion | blind_opus | 1 | 0.0% | 0 | — | — | — | 0.441 | 0.441 |
| field | invasion | gd4e31fabe5a9 | 2 | 0.0% | 0 | — | — | — | 0.430 | 0.416 |
| field | invasion | blind_astra | 2 | 0.0% | 0 | — | — | — | 0.411 | 0.250 |
| field | invasion | blind_sol | 2 | 0.0% | 0 | — | — | — | 0.408 | 0.039 |
| field | invasion | g0c7ffd0f6ea2 | 2 | 0.0% | 0 | — | — | — | 0.328 | 0.195 |
| field | invasion | g1f0d5b3c1a33 | 2 | 0.0% | 0 | — | — | — | 0.183 | 0.173 |
| field | invasion | reference | 3 | 0.0% | 0 | — | — | — | 0.067 | 0.013 |
| field | invasion | g4d158a2dfebc | 2 | 0.0% | 0 | — | — | — | 0.045 | 0.000 |
| field | mixed | g03232d275af5 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g059d06ba24ff | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g18bafbd7611b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g2b9ab587d370 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g3ddefb906578 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g9172f832cb1f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | ga77430b539b8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | gadd5b16268c0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | ge560b12768e7 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | gebc524248d82 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g8e1304176320 | 1 | 0.0% | 0 | — | — | — | 1.799 | 1.799 |
| field | mixed | g91d57514ac7e | 1 | 0.0% | 0 | — | — | — | 1.767 | 1.767 |
| field | mixed | g569c344fd250 | 2 | 0.0% | 0 | — | — | — | 1.677 | 1.353 |
| field | mixed | ga10d9c375e54 | 1 | 0.0% | 0 | — | — | — | 1.656 | 1.656 |
| field | mixed | g1f0d5b3c1a33 | 1 | 0.0% | 0 | — | — | — | 1.524 | 1.524 |
| field | mixed | gef16bf0785eb | 1 | 0.0% | 0 | — | — | — | 1.418 | 1.418 |
| field | mixed | gd4e31fabe5a9 | 1 | 0.0% | 0 | — | — | — | 1.376 | 1.376 |
| field | mixed | g16e340027f28 | 2 | 0.0% | 0 | — | — | — | 1.322 | 0.645 |
| field | mixed | g0c7ffd0f6ea2 | 2 | 0.0% | 0 | — | — | — | 1.314 | 0.628 |
| field | mixed | gb5caf77f5822 | 1 | 0.0% | 0 | — | — | — | 1.195 | 1.195 |
| field | mixed | ga3488549c115 | 1 | 0.0% | 0 | — | — | — | 1.176 | 1.176 |
| field | mixed | g74e63f85a972 | 2 | 0.0% | 0 | — | — | — | 1.171 | 1.023 |
| field | mixed | g9f149ba4c296 | 1 | 0.0% | 0 | — | — | — | 1.154 | 1.154 |
| field | mixed | g3156d50734a1 | 1 | 0.0% | 0 | — | — | — | 1.148 | 1.148 |
| field | mixed | g5ac3532bb208 | 2 | 0.0% | 0 | — | — | — | 1.128 | 0.255 |
| field | mixed | g5f5156c4a76d | 1 | 0.0% | 0 | — | — | — | 1.114 | 1.114 |
| field | mixed | gce50290fc8e0 | 2 | 0.0% | 0 | — | — | — | 1.091 | 1.005 |
| field | mixed | g95d662c298bf | 1 | 0.0% | 0 | — | — | — | 1.087 | 1.087 |
| field | mixed | gba09dd7e3eda | 1 | 0.0% | 0 | — | — | — | 1.037 | 1.037 |
| field | mixed | g8f50dc4be999 | 1 | 0.0% | 0 | — | — | — | 1.001 | 1.001 |
| field | mixed | g6d4c97268581 | 1 | 0.0% | 0 | — | — | — | 0.997 | 0.997 |
| field | mixed | g94cba422b90d | 2 | 0.0% | 0 | — | — | — | 0.984 | 0.980 |
| field | mixed | g7e0623967523 | 1 | 0.0% | 0 | — | — | — | 0.980 | 0.980 |
| field | mixed | g859d73026894 | 1 | 0.0% | 0 | — | — | — | 0.980 | 0.980 |
| field | mixed | gcaf0a2345cce | 2 | 0.0% | 0 | — | — | — | 0.962 | 0.870 |
| field | mixed | gc2f397356507 | 1 | 0.0% | 0 | — | — | — | 0.940 | 0.940 |
| field | mixed | g6a1b15ab06a9 | 1 | 0.0% | 0 | — | — | — | 0.923 | 0.923 |
| field | mixed | g891d8220e5ac | 1 | 0.0% | 0 | — | — | — | 0.898 | 0.898 |
| field | mixed | gb850b4f3aa40 | 1 | 0.0% | 0 | — | — | — | 0.879 | 0.879 |
| field | mixed | g19826772df59 | 1 | 0.0% | 0 | — | — | — | 0.870 | 0.870 |
| field | mixed | g21cd805732ec | 2 | 0.0% | 0 | — | — | — | 0.818 | 0.815 |
| field | mixed | gbb8eb6a9443d | 1 | 0.0% | 0 | — | — | — | 0.815 | 0.815 |
| field | mixed | g583422b42d64 | 2 | 0.0% | 0 | — | — | — | 0.788 | 0.579 |
| field | mixed | g3b36a454b385 | 1 | 0.0% | 0 | — | — | — | 0.628 | 0.628 |
| field | mixed | gf588eb311996 | 1 | 0.0% | 0 | — | — | — | 0.628 | 0.628 |
| field | mixed | g57837596eab6 | 2 | 0.0% | 0 | — | — | — | 0.606 | 0.216 |
| field | mixed | g259a54fec7a3 | 1 | 0.0% | 0 | — | — | — | 0.584 | 0.584 |
| field | mixed | g7bdb83750ef9 | 1 | 0.0% | 0 | — | — | — | 0.584 | 0.584 |
| field | mixed | g592ac35cd40d | 1 | 0.0% | 0 | — | — | — | 0.579 | 0.579 |
| field | mixed | g10f8a0c1f067 | 1 | 0.0% | 0 | — | — | — | 0.472 | 0.472 |
| field | mixed | g4c7f4e9f55d9 | 1 | 0.0% | 0 | — | — | — | 0.349 | 0.349 |
| field | mixed | gc925fe60422b | 1 | 0.0% | 0 | — | — | — | 0.288 | 0.288 |
| field | mixed | g15b4953cce47 | 1 | 0.0% | 0 | — | — | — | 0.222 | 0.222 |
| field | mixed | ge7ae55db23aa | 1 | 0.0% | 0 | — | — | — | 0.222 | 0.222 |
| field | mixed | g617aca18b63a | 1 | 0.0% | 0 | — | — | — | 0.216 | 0.216 |
| field | mixed | gf35117478c47 | 1 | 0.0% | 0 | — | — | — | 0.216 | 0.216 |
| field | mixed | gc59ec49d21f7 | 2 | 0.0% | 0 | — | — | — | 0.065 | 0.018 |
| field | mixed | g4f10f2ea7b1c | 1 | 0.0% | 0 | — | — | — | 0.065 | 0.065 |
| field | mixed | g7dc45ecc8ded | 1 | 0.0% | 0 | — | — | — | 0.063 | 0.063 |
| field | mixed | gbb6f1757075c | 1 | 0.0% | 0 | — | — | — | 0.061 | 0.061 |
| field | mixed | g9cb83a10289b | 1 | 0.0% | 0 | — | — | — | 0.054 | 0.054 |
| field | mixed | g78c2c4170c06 | 2 | 0.0% | 0 | — | — | — | 0.052 | 0.007 |
| field | mixed | g1c92e5b32601 | 1 | 0.0% | 0 | — | — | — | 0.051 | 0.051 |
| field | mixed | gb9d68555c5ce | 1 | 0.0% | 0 | — | — | — | 0.045 | 0.045 |
| field | mixed | g3d905bfb41e2 | 1 | 0.0% | 0 | — | — | — | 0.044 | 0.044 |
| field | mixed | g4d158a2dfebc | 2 | 0.0% | 0 | — | — | — | 0.035 | 0.000 |
| field | mixed | gd35e696b8e75 | 1 | 0.0% | 0 | — | — | — | 0.013 | 0.013 |
| field | mixed | g3be3603d1c1f | 1 | 0.0% | 0 | — | — | — | 0.002 | 0.002 |
| field | mixed | gb6bb47ccedc0 | 1 | 0.0% | 0 | — | — | — | 0.002 | 0.002 |
| field | mixed | g200099594a54 | 1 | 0.0% | 0 | — | — | — | 0.001 | 0.001 |
| field | mixed | g51b6e790575f | 1 | 0.0% | 0 | — | — | — | 0.001 | 0.001 |
| field | mixed | g94fce85cca67 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | mixed | gb26de4b2df62 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | population | gb5caf77f5822 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | population | g0c7ffd0f6ea2 | 1 | 0.0% | 0 | — | — | — | 1.879 | 1.879 |
| field | population | blind_astra | 1 | 0.0% | 0 | — | — | — | 1.005 | 1.005 |
| field | population | g5ac3532bb208 | 1 | 0.0% | 0 | — | — | — | 0.715 | 0.715 |
| field | population | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 0.706 | 0.706 |
| field | population | ours | 1 | 0.0% | 0 | — | — | — | 0.706 | 0.706 |
| field | population | g1f0d5b3c1a33 | 1 | 0.0% | 0 | — | — | — | 0.319 | 0.319 |
| field | population | gd4e31fabe5a9 | 1 | 0.0% | 0 | — | — | — | 0.317 | 0.317 |
| field | population | g4d158a2dfebc | 1 | 0.0% | 0 | — | — | — | 0.125 | 0.125 |
| field | pressure | blind_astra | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | blind_opus | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | blind_sol | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | edge_refinance_portfolio | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g03232d275af5 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g051b6bca488d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g082ae461c1fd | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0ad46ca2aeac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0f5ee06ebdbe | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g101e81a9ead3 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g10f8a0c1f067 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g168106f405c4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g16e358f05ba1 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g21cd805732ec | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g2df5d38129d3 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g3d905bfb41e2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g439b151c80f6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g4f64ef39cc0e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g5934c37c8c3b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g5ac3532bb208 | 4 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g5f5156c4a76d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g6a1b15ab06a9 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g78f5a25f48c4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g8e1304176320 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g8ea8f5be35c8 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g927fa6d620c0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g9cb83a10289b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g9f149ba4c296 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ga10d9c375e54 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gb850b4f3aa40 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gba3dfe336c72 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gcaf0a2345cce | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gce50290fc8e0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gd6ca682f491f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge4704b4f828a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge560b12768e7 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gf88cd5903707 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | rival_best | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gc9afee9f5535 | 8 | 0.0% | 0 | — | — | — | 1.968 | 1.743 |
| field | pressure | g91d57514ac7e | 1 | 0.0% | 0 | — | — | — | 1.939 | 1.939 |
| field | pressure | gd4e31fabe5a9 | 3 | 0.0% | 0 | — | — | — | 1.564 | 0.693 |
| field | pressure | g0c7ffd0f6ea2 | 3 | 0.0% | 0 | — | — | — | 1.543 | 0.629 |
| field | pressure | ours | 2 | 0.0% | 0 | — | — | — | 1.440 | 0.880 |
| field | pressure | g1f0d5b3c1a33 | 3 | 0.0% | 0 | — | — | — | 1.436 | 0.308 |
| field | pressure | gb5caf77f5822 | 4 | 0.0% | 0 | — | — | — | 1.300 | 0.379 |
| field | pressure | geadad39d73bd | 2 | 0.0% | 0 | — | — | — | 1.038 | 0.075 |
| field | pressure | g8f50dc4be999 | 1 | 0.0% | 0 | — | — | — | 0.568 | 0.568 |
| field | pressure | gb9d68555c5ce | 1 | 0.0% | 0 | — | — | — | 0.548 | 0.548 |
| field | pressure | g7dc45ecc8ded | 1 | 0.0% | 0 | — | — | — | 0.510 | 0.510 |
| field | pressure | g4d158a2dfebc | 3 | 0.0% | 0 | — | — | — | 0.149 | 0.007 |
| field | pressure | g74e63f85a972 | 1 | 0.0% | 0 | — | — | — | 0.076 | 0.076 |
| field | pressure | g57837596eab6 | 1 | 0.0% | 0 | — | — | — | 0.075 | 0.075 |
| field | pressure | g583422b42d64 | 1 | 0.0% | 0 | — | — | — | 0.075 | 0.075 |
| field | pressure | g6d4c97268581 | 1 | 0.0% | 0 | — | — | — | 0.075 | 0.075 |
| field | pressure | g94cba422b90d | 1 | 0.0% | 0 | — | — | — | 0.075 | 0.075 |
| field | pressure | gd35e696b8e75 | 1 | 0.0% | 0 | — | — | — | 0.072 | 0.072 |
| field | pressure | gba09dd7e3eda | 1 | 0.0% | 0 | — | — | — | 0.060 | 0.060 |
| field | pressure | g140e147dfa8c | 1 | 0.0% | 0 | — | — | — | 0.042 | 0.042 |
| field | pressure | gb7fc744f8a8b | 1 | 0.0% | 0 | — | — | — | 0.042 | 0.042 |
| field | pressure | gea2a0c0e9834 | 1 | 0.0% | 0 | — | — | — | 0.042 | 0.042 |
| field | pressure | gfdb81324e3b0 | 1 | 0.0% | 0 | — | — | — | 0.042 | 0.042 |
| field | pressure | ged912156dd11 | 1 | 0.0% | 0 | — | — | — | 0.019 | 0.019 |
| field | pressure | reference | 2 | 50.0% | 0 | — | — | — | 0.613 | 0.111 |
| field | weak | g059d06ba24ff | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g15b4953cce47 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g259a54fec7a3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g3b36a454b385 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g7bdb83750ef9 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | ge7ae55db23aa | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gebc524248d82 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gf588eb311996 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | ours | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g0c7ffd0f6ea2 | 2 | 0.0% | 0 | — | — | — | 1.580 | 1.160 |
| field | weak | gf88cd5903707 | 1 | 0.0% | 0 | — | — | — | 1.562 | 1.562 |
| field | weak | gd4e31fabe5a9 | 1 | 0.0% | 0 | — | — | — | 1.487 | 1.487 |
| field | weak | g2df5d38129d3 | 1 | 0.0% | 0 | — | — | — | 1.439 | 1.439 |
| field | weak | gb6bb47ccedc0 | 1 | 0.0% | 0 | — | — | — | 1.405 | 1.405 |
| field | weak | g8ea8f5be35c8 | 1 | 0.0% | 0 | — | — | — | 1.397 | 1.397 |
| field | weak | g439b151c80f6 | 1 | 0.0% | 0 | — | — | — | 1.329 | 1.329 |
| field | weak | g101e81a9ead3 | 1 | 0.0% | 0 | — | — | — | 1.280 | 1.280 |
| field | weak | blind_sol | 1 | 0.0% | 0 | — | — | — | 1.268 | 1.268 |
| field | weak | g16e358f05ba1 | 1 | 0.0% | 0 | — | — | — | 1.261 | 1.261 |
| field | weak | blind_astra | 1 | 0.0% | 0 | — | — | — | 1.260 | 1.260 |
| field | weak | gd6ca682f491f | 1 | 0.0% | 0 | — | — | — | 1.217 | 1.217 |
| field | weak | g051b6bca488d | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| field | weak | g5ac3532bb208 | 2 | 0.0% | 0 | — | — | — | 1.138 | 0.276 |
| field | weak | geadad39d73bd | 1 | 0.0% | 0 | — | — | — | 1.090 | 1.090 |
| field | weak | ge4704b4f828a | 1 | 0.0% | 0 | — | — | — | 0.883 | 0.883 |
| field | weak | g082ae461c1fd | 1 | 0.0% | 0 | — | — | — | 0.875 | 0.875 |
| field | weak | gb5caf77f5822 | 1 | 0.0% | 0 | — | — | — | 0.591 | 0.591 |
| field | weak | g1f0d5b3c1a33 | 1 | 0.0% | 0 | — | — | — | 0.275 | 0.275 |
| field | weak | g200099594a54 | 1 | 0.0% | 0 | — | — | — | 0.088 | 0.088 |
| field | weak | g51b6e790575f | 1 | 0.0% | 0 | — | — | — | 0.088 | 0.088 |
| field | weak | g4d158a2dfebc | 2 | 0.0% | 0 | — | — | — | 0.049 | 0.001 |
| field | weak | g3be3603d1c1f | 1 | 0.0% | 0 | — | — | — | 0.012 | 0.012 |
| field | weak | g94fce85cca67 | 1 | 0.0% | 0 | — | — | — | 0.009 | 0.009 |
| field | weak | g18bafbd7611b | 1 | 0.0% | 0 | — | — | — | 0.007 | 0.007 |
| field | weak | gb26de4b2df62 | 1 | 0.0% | 0 | — | — | — | 0.007 | 0.007 |
| field | weak | g9172f832cb1f | 1 | 0.0% | 0 | — | — | — | 0.006 | 0.006 |
| shape | robustness | gcaf0a2345cce | 1 | 0.0% | 0 | — | — | — | 1.948 | 1.948 |
| shape | robustness | g21cd805732ec | 1 | 0.0% | 0 | — | — | — | 1.382 | 1.382 |
| shape | robustness | g94cba422b90d | 1 | 0.0% | 0 | — | — | — | 1.192 | 1.192 |
| shape | robustness | g583422b42d64 | 1 | 0.0% | 0 | — | — | — | 1.134 | 1.134 |
| shape | robustness | gce50290fc8e0 | 1 | 0.0% | 0 | — | — | — | 0.641 | 0.641 |
| shape | robustness | g57837596eab6 | 1 | 0.0% | 0 | — | — | — | 0.624 | 0.624 |
| shape | robustness | g74e63f85a972 | 1 | 0.0% | 0 | — | — | — | 0.037 | 0.037 |
| shape | sunday | g03232d275af5 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g059d06ba24ff | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g0ad46ca2aeac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g0f5ee06ebdbe | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g168106f405c4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g3ddefb906578 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g4f64ef39cc0e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g5934c37c8c3b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g78f5a25f48c4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g927fa6d620c0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gadd5b16268c0 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gba3dfe336c72 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | ge560b12768e7 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gebc524248d82 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g8e1304176320 | 2 | 0.0% | 0 | — | — | — | 1.899 | 1.799 |
| shape | sunday | gc9afee9f5535 | 13 | 0.0% | 0 | — | — | — | 1.877 | 1.743 |
| shape | sunday | g91d57514ac7e | 2 | 0.0% | 0 | — | — | — | 1.853 | 1.767 |
| shape | sunday | ga10d9c375e54 | 2 | 0.0% | 0 | — | — | — | 1.828 | 1.656 |
| shape | sunday | g2df5d38129d3 | 3 | 0.0% | 0 | — | — | — | 1.813 | 1.439 |
| shape | sunday | g8ea8f5be35c8 | 3 | 0.0% | 0 | — | — | — | 1.799 | 1.397 |
| shape | sunday | gdc481796de90 | 1 | 0.0% | 0 | — | — | — | 1.789 | 1.789 |
| shape | sunday | gf88cd5903707 | 2 | 0.0% | 0 | — | — | — | 1.781 | 1.562 |
| shape | sunday | gae089f552ace | 1 | 0.0% | 0 | — | — | — | 1.771 | 1.771 |
| shape | sunday | g0c26086e5156 | 1 | 0.0% | 0 | — | — | — | 1.770 | 1.770 |
| shape | sunday | g101e81a9ead3 | 3 | 0.0% | 0 | — | — | — | 1.760 | 1.280 |
| shape | sunday | ge1147d9551dc | 1 | 0.0% | 0 | — | — | — | 1.759 | 1.759 |
| shape | sunday | ga77430b539b8 | 2 | 0.0% | 0 | — | — | — | 1.728 | 1.455 |
| shape | sunday | g569c344fd250 | 2 | 0.0% | 0 | — | — | — | 1.677 | 1.353 |
| shape | sunday | g439b151c80f6 | 2 | 0.0% | 0 | — | — | — | 1.665 | 1.329 |
| shape | sunday | edge_refinance_portfolio | 5 | 0.0% | 0 | — | — | — | 1.659 | 0.294 |
| shape | sunday | g16e358f05ba1 | 2 | 0.0% | 0 | — | — | — | 1.630 | 1.261 |
| shape | sunday | gd6ca682f491f | 2 | 0.0% | 0 | — | — | — | 1.608 | 1.217 |
| shape | sunday | g051b6bca488d | 2 | 0.0% | 0 | — | — | — | 1.597 | 1.194 |
| shape | sunday | g9f149ba4c296 | 2 | 0.0% | 0 | — | — | — | 1.577 | 1.154 |
| shape | sunday | g5f5156c4a76d | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.114 |
| shape | sunday | gce50290fc8e0 | 4 | 0.0% | 0 | — | — | — | 1.474 | 1.005 |
| shape | sunday | g6a1b15ab06a9 | 2 | 0.0% | 0 | — | — | — | 1.461 | 0.923 |
| shape | sunday | ge4704b4f828a | 2 | 0.0% | 0 | — | — | — | 1.441 | 0.883 |
| shape | sunday | gb850b4f3aa40 | 2 | 0.0% | 0 | — | — | — | 1.439 | 0.879 |
| shape | sunday | g082ae461c1fd | 2 | 0.0% | 0 | — | — | — | 1.437 | 0.875 |
| shape | sunday | rival_best | 5 | 0.0% | 0 | — | — | — | 1.396 | 0.419 |
| shape | sunday | g5ac3532bb208 | 11 | 0.0% | 0 | — | — | — | 1.330 | 0.276 |
| shape | sunday | g16e340027f28 | 2 | 0.0% | 0 | — | — | — | 1.322 | 0.645 |
| shape | sunday | g3b36a454b385 | 2 | 0.0% | 0 | — | — | — | 1.314 | 0.628 |
| shape | sunday | gf588eb311996 | 2 | 0.0% | 0 | — | — | — | 1.314 | 0.628 |
| shape | sunday | g259a54fec7a3 | 2 | 0.0% | 0 | — | — | — | 1.292 | 0.584 |
| shape | sunday | g7bdb83750ef9 | 2 | 0.0% | 0 | — | — | — | 1.292 | 0.584 |
| shape | sunday | g0c7ffd0f6ea2 | 11 | 0.0% | 0 | — | — | — | 1.254 | 0.460 |
| shape | sunday | g10f8a0c1f067 | 2 | 0.0% | 0 | — | — | — | 1.236 | 0.472 |
| shape | sunday | blind_opus | 2 | 0.0% | 0 | — | — | — | 1.221 | 0.441 |
| shape | sunday | gb5caf77f5822 | 8 | 0.0% | 0 | — | — | — | 1.199 | 0.379 |
| shape | sunday | g21cd805732ec | 4 | 0.0% | 0 | — | — | — | 1.197 | 0.815 |
| shape | sunday | gcaf0a2345cce | 4 | 0.0% | 0 | — | — | — | 1.185 | 0.816 |
| shape | sunday | ga3488549c115 | 1 | 0.0% | 0 | — | — | — | 1.176 | 1.176 |
| shape | sunday | ours | 6 | 0.0% | 0 | — | — | — | 1.166 | 0.377 |
| shape | sunday | g2b9ab587d370 | 2 | 0.0% | 0 | — | — | — | 1.148 | 0.296 |
| shape | sunday | g3156d50734a1 | 1 | 0.0% | 0 | — | — | — | 1.148 | 1.148 |
| shape | sunday | g15b4953cce47 | 2 | 0.0% | 0 | — | — | — | 1.111 | 0.222 |
| shape | sunday | ge7ae55db23aa | 2 | 0.0% | 0 | — | — | — | 1.111 | 0.222 |
| shape | sunday | gd4e31fabe5a9 | 8 | 0.0% | 0 | — | — | — | 1.092 | 0.317 |
| shape | sunday | g74e63f85a972 | 4 | 0.0% | 0 | — | — | — | 1.084 | 0.076 |
| shape | sunday | geadad39d73bd | 3 | 0.0% | 0 | — | — | — | 1.055 | 0.075 |
| shape | sunday | g9cb83a10289b | 2 | 0.0% | 0 | — | — | — | 1.027 | 0.054 |
| shape | sunday | g3d905bfb41e2 | 2 | 0.0% | 0 | — | — | — | 1.022 | 0.044 |
| shape | sunday | blind_sol | 4 | 0.0% | 0 | — | — | — | 1.021 | 0.039 |
| shape | sunday | blind_astra | 5 | 0.0% | 0 | — | — | — | 1.017 | 0.250 |
| shape | sunday | g18bafbd7611b | 2 | 0.0% | 0 | — | — | — | 1.004 | 0.007 |
| shape | sunday | g9172f832cb1f | 2 | 0.0% | 0 | — | — | — | 1.003 | 0.006 |
| shape | sunday | g7e0623967523 | 1 | 0.0% | 0 | — | — | — | 0.980 | 0.980 |
| shape | sunday | g859d73026894 | 1 | 0.0% | 0 | — | — | — | 0.980 | 0.980 |
| shape | sunday | gef16bf0785eb | 2 | 0.0% | 0 | — | — | — | 0.945 | 0.471 |
| shape | sunday | gc2f397356507 | 1 | 0.0% | 0 | — | — | — | 0.940 | 0.940 |
| shape | sunday | g94cba422b90d | 4 | 0.0% | 0 | — | — | — | 0.907 | 0.075 |
| shape | sunday | g891d8220e5ac | 1 | 0.0% | 0 | — | — | — | 0.898 | 0.898 |
| shape | sunday | g19826772df59 | 1 | 0.0% | 0 | — | — | — | 0.870 | 0.870 |
| shape | sunday | g1f0d5b3c1a33 | 8 | 0.0% | 0 | — | — | — | 0.849 | 0.173 |
| shape | sunday | gbb8eb6a9443d | 1 | 0.0% | 0 | — | — | — | 0.815 | 0.815 |
| shape | sunday | g583422b42d64 | 4 | 0.0% | 0 | — | — | — | 0.797 | 0.075 |
| shape | sunday | g8f50dc4be999 | 2 | 0.0% | 0 | — | — | — | 0.784 | 0.568 |
| shape | sunday | gb6bb47ccedc0 | 2 | 0.0% | 0 | — | — | — | 0.704 | 0.002 |
| shape | sunday | g57837596eab6 | 4 | 0.0% | 0 | — | — | — | 0.699 | 0.075 |
| shape | sunday | g95d662c298bf | 2 | 0.0% | 0 | — | — | — | 0.666 | 0.245 |
| shape | sunday | g592ac35cd40d | 1 | 0.0% | 0 | — | — | — | 0.579 | 0.579 |
| shape | sunday | gba09dd7e3eda | 2 | 0.0% | 0 | — | — | — | 0.549 | 0.060 |
| shape | sunday | g6d4c97268581 | 2 | 0.0% | 0 | — | — | — | 0.536 | 0.075 |
| shape | sunday | g4c7f4e9f55d9 | 1 | 0.0% | 0 | — | — | — | 0.349 | 0.349 |
| shape | sunday | g4f10f2ea7b1c | 2 | 0.0% | 0 | — | — | — | 0.328 | 0.065 |
| shape | sunday | gb9d68555c5ce | 2 | 0.0% | 0 | — | — | — | 0.297 | 0.045 |
| shape | sunday | g7dc45ecc8ded | 2 | 0.0% | 0 | — | — | — | 0.286 | 0.063 |
| shape | sunday | g617aca18b63a | 1 | 0.0% | 0 | — | — | — | 0.216 | 0.216 |
| shape | sunday | gf35117478c47 | 1 | 0.0% | 0 | — | — | — | 0.216 | 0.216 |
| shape | sunday | gc925fe60422b | 2 | 0.0% | 0 | — | — | — | 0.201 | 0.115 |
| shape | sunday | gbb6f1757075c | 2 | 0.0% | 0 | — | — | — | 0.194 | 0.061 |
| shape | sunday | g1c92e5b32601 | 2 | 0.0% | 0 | — | — | — | 0.106 | 0.051 |
| shape | sunday | g4d158a2dfebc | 10 | 0.0% | 0 | — | — | — | 0.083 | 0.000 |
| shape | sunday | gc59ec49d21f7 | 2 | 0.0% | 0 | — | — | — | 0.065 | 0.018 |
| shape | sunday | g78c2c4170c06 | 2 | 0.0% | 0 | — | — | — | 0.052 | 0.007 |
| shape | sunday | g200099594a54 | 2 | 0.0% | 0 | — | — | — | 0.045 | 0.001 |
| shape | sunday | g51b6e790575f | 2 | 0.0% | 0 | — | — | — | 0.045 | 0.001 |
| shape | sunday | gd35e696b8e75 | 2 | 0.0% | 0 | — | — | — | 0.043 | 0.013 |
| shape | sunday | g140e147dfa8c | 1 | 0.0% | 0 | — | — | — | 0.042 | 0.042 |
| shape | sunday | gb7fc744f8a8b | 1 | 0.0% | 0 | — | — | — | 0.042 | 0.042 |
| shape | sunday | gea2a0c0e9834 | 1 | 0.0% | 0 | — | — | — | 0.042 | 0.042 |
| shape | sunday | gfdb81324e3b0 | 1 | 0.0% | 0 | — | — | — | 0.042 | 0.042 |
| shape | sunday | ged912156dd11 | 1 | 0.0% | 0 | — | — | — | 0.019 | 0.019 |
| shape | sunday | g3be3603d1c1f | 2 | 0.0% | 0 | — | — | — | 0.007 | 0.002 |
| shape | sunday | g94fce85cca67 | 2 | 0.0% | 0 | — | — | — | 0.004 | 0.000 |
| shape | sunday | gb26de4b2df62 | 2 | 0.0% | 0 | — | — | — | 0.003 | 0.000 |
| shape | sunday | reference | 5 | 20.0% | 0 | — | — | — | 0.285 | 0.013 |

Three-round competitions sum net worth by anonymous seat and classify any missed outpost below every clean team. Triples keep team count and rival roster fixed. Pressure triples share a target cell and layout. Overlapping triples are dependent. A dash means fewer than three comparable maps. Ratios are capped at two.

## Worst-field regret

| Strategy | Known field types | Worst paired regret | Mean field ratio | Any DNQ or ruin |
|---|---|---|---|---|
| gc9afee9f5535 | 15 | 0.539 | 1.609 | False |
| rival_best | 2 | 0.000 | 1.871 | False |
| edge_refinance_portfolio | 2 | 0.453 | 1.607 | False |
| g0c7ffd0f6ea2 | 11 | 0.797 | 1.267 | False |
| blind_sol | 4 | 0.805 | 0.824 | False |
| gd4e31fabe5a9 | 8 | 0.860 | 1.097 | False |
| ours | 7 | 1.068 | 1.112 | False |
| blind_astra | 6 | 1.252 | 0.834 | False |
| blind_opus | 2 | 1.493 | 0.577 | False |
| gb5caf77f5822 | 7 | 1.535 | 0.752 | False |
| g1f0d5b3c1a33 | 8 | 1.560 | 0.997 | False |
| g5ac3532bb208 | 11 | 1.592 | 0.976 | False |
| g4d158a2dfebc | 12 | 2.000 | 0.326 | False |
| reference | 1 | 1.955 | 0.045 | True |

## Three-round worst-field regret

| Strategy | Known field | Largest paired rank loss / (teams − 1) | Largest paired triple count | DNQ, ruin or varied collapse |
|---|---|---|---|---|
| No observations | — | — | — | — |

## Measured pressure map

| Auction, drills, retail | Rounds | Best observed | Mean / best rival | Choice / rival | Best shortfall |
|---|---|---|---|---|---|
| (0, 0, 0) | 10 | blind_opus | 2.000 | — | 0.000 |
| (0, 0, 2) | 2 | rival_best | 2.000 | — | 0.000 |
| (0, 0, 3) | 10 | g051b6bca488d | 2.000 | — | 0.000 |
| (1, 0, 0) | 13 | g3d905bfb41e2 | 2.000 | — | 0.000 |
| (1, 0, 1) | 1 | gc9afee9f5535 | 2.000 | — | 0.000 |
| (1, 0, 2) | 32 | g5ac3532bb208 | 2.000 | — | 0.000 |
| (1, 0, 3) | 36 | g6c33b5a33e7f | 2.000 | — | 0.000 |
| (1, 1, 0) | 38 | g082ae461c1fd | 2.000 | — | 0.000 |
| (1, 1, 2) | 34 | g03232d275af5 | 2.000 | — | 0.000 |
| (2, 0, 0) | 48 | gc9afee9f5535 | 2.000 | — | 0.000 |
| (2, 0, 1) | 25 | g0f1f108e1dd2 | 2.000 | — | 0.000 |
| (2, 0, 2) | 61 | g4f8532add8e4 | 2.000 | — | 0.000 |
| (2, 0, 3) | 50 | gc9afee9f5535 | 2.000 | — | 0.000 |
| (2, 1, 0) | 16 | g0c7ffd0f6ea2 | 2.000 | — | 0.000 |
| (2, 1, 1) | 6 | g3b44c5736d98 | 2.000 | — | 0.000 |
| (2, 1, 2) | 16 | g93474726b931 | 2.000 | — | 0.000 |
| (3, 0, 0) | 16 | g2b9ab587d370 | 2.000 | — | 0.000 |
| (3, 0, 2) | 24 | blind_astra | 2.000 | — | 0.000 |
| (3, 0, 3) | 35 | g1268421dc304 | 2.000 | — | 0.000 |
| (3, 1, 0) | 10 | gc9afee9f5535 | 2.000 | — | 0.000 |
| (3, 1, 2) | 5 | g4f10f2ea7b1c | 2.000 | — | 0.000 |

Auction bins use closing prices at 3%, 15% and 40% of starting cash. Drill bins use remaining list-price capacity at 85%, 55% and 20%. Retail bins use the cheapest neighbouring quote at 90%, 65% and 35% of reservation. Empty neighbourhoods occupy the lowest retail bin.

## Invasion table

| Invader | Resident | Known rounds | Mean / best |
|---|---|---|---|
| blind_astra | blind_sol | 1 | 0.619 |
| blind_astra | g1f0d5b3c1a33 | 1 | 2.000 |
| blind_astra | g4d158a2dfebc | 1 | 2.000 |
| blind_astra | gc9afee9f5535 | 1 | 0.346 |
| blind_astra | reference | 1 | 2.000 |
| blind_opus | blind_sol | 1 | 0.589 |
| blind_opus | g4d158a2dfebc | 1 | 2.000 |
| blind_opus | gc9afee9f5535 | 1 | 0.149 |
| blind_opus | gd4e31fabe5a9 | 1 | 0.363 |
| blind_opus | ours | 1 | 0.134 |
| blind_sol | blind_opus | 1 | 2.000 |
| blind_sol | edge_refinance_portfolio | 1 | 0.797 |
| blind_sol | g4d158a2dfebc | 1 | 2.000 |
| blind_sol | g5ac3532bb208 | 1 | 1.094 |
| blind_sol | gd4e31fabe5a9 | 1 | 0.644 |
| blind_sol | ours | 1 | 0.242 |
| edge_refinance_portfolio | blind_opus | 1 | 2.000 |
| edge_refinance_portfolio | blind_sol | 1 | 1.222 |
| edge_refinance_portfolio | edge_refinance_portfolio | 1 | 0.132 |
| edge_refinance_portfolio | g1f0d5b3c1a33 | 1 | 2.000 |
| edge_refinance_portfolio | g5ac3532bb208 | 1 | 0.713 |
| g0c7ffd0f6ea2 | edge_refinance_portfolio | 1 | 0.226 |
| g0c7ffd0f6ea2 | g1f0d5b3c1a33 | 1 | 1.929 |
| g0c7ffd0f6ea2 | g4d158a2dfebc | 1 | 2.000 |
| g0c7ffd0f6ea2 | g5ac3532bb208 | 1 | 1.071 |
| g0c7ffd0f6ea2 | gc9afee9f5535 | 1 | 0.184 |
| g0c7ffd0f6ea2 | gd4e31fabe5a9 | 1 | 0.382 |
| g0c7ffd0f6ea2 | ours | 1 | 0.287 |
| g0c7ffd0f6ea2 | reference | 1 | 2.000 |
| g1f0d5b3c1a33 | blind_opus | 1 | 2.000 |
| g1f0d5b3c1a33 | g1f0d5b3c1a33 | 1 | 0.208 |
| g1f0d5b3c1a33 | g4d158a2dfebc | 1 | 2.000 |
| g1f0d5b3c1a33 | gc9afee9f5535 | 1 | 0.219 |
| g4d158a2dfebc | blind_opus | 1 | 0.077 |
| g4d158a2dfebc | blind_sol | 1 | 0.037 |
| g4d158a2dfebc | edge_refinance_portfolio | 1 | 0.002 |
| g4d158a2dfebc | g1f0d5b3c1a33 | 1 | 0.001 |
| g4d158a2dfebc | g5ac3532bb208 | 1 | 0.009 |
| g4d158a2dfebc | gc9afee9f5535 | 1 | 0.007 |
| g4d158a2dfebc | gd4e31fabe5a9 | 1 | 0.006 |
| g4d158a2dfebc | ours | 1 | 0.000 |
| g4d158a2dfebc | reference | 1 | 1.028 |
| g5ac3532bb208 | edge_refinance_portfolio | 1 | 0.402 |
| g5ac3532bb208 | g4d158a2dfebc | 1 | 2.000 |
| g5ac3532bb208 | g5ac3532bb208 | 1 | 0.299 |
| g5ac3532bb208 | gc9afee9f5535 | 1 | 0.053 |
| g5ac3532bb208 | ours | 1 | 0.047 |
| g5ac3532bb208 | reference | 1 | 2.000 |
| gb5caf77f5822 | blind_opus | 1 | 1.321 |
| gb5caf77f5822 | g1f0d5b3c1a33 | 1 | 1.954 |
| gb5caf77f5822 | g4d158a2dfebc | 1 | 2.000 |
| gb5caf77f5822 | g5ac3532bb208 | 1 | 0.768 |
| gb5caf77f5822 | gc9afee9f5535 | 1 | 0.142 |
| gb5caf77f5822 | gd4e31fabe5a9 | 1 | 1.128 |
| gb5caf77f5822 | reference | 1 | 2.000 |
| gc9afee9f5535 | anti_auction_cap | 1 | 0.880 |
| gc9afee9f5535 | anti_auction_cap@manifest | 1 | 0.890 |
| gc9afee9f5535 | anti_capacity | 1 | 2.000 |
| gc9afee9f5535 | anti_demand_band | 1 | 1.365 |
| gc9afee9f5535 | anti_dump | 1 | 0.840 |
| gc9afee9f5535 | anti_dump@manifest | 1 | 0.719 |
| gc9afee9f5535 | anti_parallel_fallback | 1 | 1.328 |
| gc9afee9f5535 | anti_price_signal | 1 | 1.434 |
| gc9afee9f5535 | anti_qualification | 1 | 1.332 |
| gc9afee9f5535 | anti_queue | 1 | 1.983 |
| gc9afee9f5535 | anti_queue@manifest | 1 | 1.610 |
| gc9afee9f5535 | anti_rating | 1 | 1.317 |
| gc9afee9f5535 | anti_renewal | 1 | 2.000 |
| gc9afee9f5535 | anti_second_bait | 1 | 1.328 |
| gc9afee9f5535 | anti_tail | 1 | 1.408 |
| gc9afee9f5535 | auction_spoiler | 1 | 2.000 |
| gc9afee9f5535 | blind_astra | 1 | 1.540 |
| gc9afee9f5535 | blind_opus | 1 | 2.000 |
| gc9afee9f5535 | blind_sol | 2 | 1.428 |
| gc9afee9f5535 | edge_refinance_portfolio | 2 | 0.530 |
| gc9afee9f5535 | g0c7ffd0f6ea2 | 1 | 2.000 |
| gc9afee9f5535 | g1c92e5b32601 | 1 | 1.084 |
| gc9afee9f5535 | g1f0d5b3c1a33 | 2 | 2.000 |
| gc9afee9f5535 | g3d905bfb41e2 | 1 | 1.059 |
| gc9afee9f5535 | g4d158a2dfebc | 2 | 2.000 |
| gc9afee9f5535 | g4f10f2ea7b1c | 1 | 2.000 |
| gc9afee9f5535 | g5ac3532bb208 | 1 | 2.000 |
| gc9afee9f5535 | g91d57514ac7e | 1 | 2.000 |
| gc9afee9f5535 | gb5caf77f5822 | 1 | 1.909 |
| gc9afee9f5535 | gbb6f1757075c | 1 | 2.000 |
| gc9afee9f5535 | gc925fe60422b | 1 | 2.000 |
| gc9afee9f5535 | gc9afee9f5535 | 2 | 0.475 |
| gc9afee9f5535 | gd4e31fabe5a9 | 2 | 0.997 |
| gc9afee9f5535 | ge560b12768e7 | 1 | 0.649 |
| gc9afee9f5535 | gef16bf0785eb | 1 | 1.424 |
| gc9afee9f5535 | ours | 2 | 0.563 |
| gc9afee9f5535 | reference | 2 | 2.000 |
| gc9afee9f5535 | rival_best | 1 | 1.315 |
| gd4e31fabe5a9 | blind_opus | 1 | 1.428 |
| gd4e31fabe5a9 | blind_sol | 1 | 0.817 |
| gd4e31fabe5a9 | g1f0d5b3c1a33 | 1 | 1.198 |
| gd4e31fabe5a9 | g5ac3532bb208 | 1 | 0.387 |
| gd4e31fabe5a9 | gc9afee9f5535 | 1 | 0.058 |
| gd4e31fabe5a9 | gd4e31fabe5a9 | 1 | 0.238 |
| gd4e31fabe5a9 | reference | 1 | 2.000 |
| ours | g5ac3532bb208 | 1 | 0.725 |
| ours | gc9afee9f5535 | 1 | 0.041 |
| ours | ours | 1 | 0.218 |
| reference | blind_opus | 1 | 0.122 |
| reference | edge_refinance_portfolio | 1 | 0.017 |
| reference | g1f0d5b3c1a33 | 1 | 0.045 |
| reference | g5ac3532bb208 | 1 | 0.013 |
| reference | gd4e31fabe5a9 | 1 | 0.023 |
| reference | ours | 1 | 0.048 |
| rival_best | blind_opus | 1 | 2.000 |
| rival_best | blind_sol | 1 | 1.245 |
| rival_best | edge_refinance_portfolio | 1 | 1.533 |
| rival_best | g1f0d5b3c1a33 | 1 | 2.000 |
| rival_best | g4d158a2dfebc | 1 | 2.000 |
| rival_best | g5ac3532bb208 | 1 | 1.554 |
| rival_best | gc9afee9f5535 | 1 | 1.348 |
| rival_best | gd4e31fabe5a9 | 1 | 2.000 |
| rival_best | reference | 1 | 2.000 |

## Population response

| Strategy | Measured mixtures | Held-out mixtures | Held-out mean absolute ratio error |
|---|---|---|---|
| blind_astra | 3 | 1 | 1.281 |
| blind_opus | 0 | 0 | — |
| blind_sol | 2 | 0 | — |
| edge_refinance_portfolio | 0 | 0 | — |
| g0c7ffd0f6ea2 | 3 | 1 | 0.686 |
| g1f0d5b3c1a33 | 3 | 1 | 0.978 |
| g4d158a2dfebc | 3 | 1 | 0.100 |
| g5ac3532bb208 | 3 | 1 | 0.730 |
| gb5caf77f5822 | 3 | 1 | 1.155 |
| gc9afee9f5535 | 3 | 1 | 1.141 |
| gd4e31fabe5a9 | 3 | 1 | 0.836 |
| ours | 3 | 1 | 0.014 |
| reference | 0 | 0 | — |
| rival_best | 0 | 0 | — |

## Fitted resident shares

| Focal strategy | Resident | Fitted ratio at 100% resident | Observed invasion rounds |
|---|---|---|---|
| blind_astra | blind_astra | 1.393 | 0 |
| blind_astra | blind_opus | 1.393 | 0 |
| blind_astra | blind_sol | 0.619 | 1 |
| blind_astra | edge_refinance_portfolio | 1.393 | 0 |
| blind_astra | g0c7ffd0f6ea2 | 1.393 | 0 |
| blind_astra | g1f0d5b3c1a33 | 2.000 | 1 |
| blind_astra | g4d158a2dfebc | 2.000 | 1 |
| blind_astra | g5ac3532bb208 | 1.393 | 0 |
| blind_astra | gb5caf77f5822 | 1.393 | 0 |
| blind_astra | gc9afee9f5535 | 0.346 | 1 |
| blind_astra | gd4e31fabe5a9 | 1.393 | 0 |
| blind_astra | ours | 1.393 | 0 |
| blind_astra | reference | 2.000 | 1 |
| blind_astra | rival_best | 1.393 | 0 |
| blind_opus | blind_astra | 0.647 | 0 |
| blind_opus | blind_opus | 0.647 | 0 |
| blind_opus | blind_sol | 0.589 | 1 |
| blind_opus | edge_refinance_portfolio | 0.647 | 0 |
| blind_opus | g0c7ffd0f6ea2 | 0.647 | 0 |
| blind_opus | g1f0d5b3c1a33 | 0.647 | 0 |
| blind_opus | g4d158a2dfebc | 2.000 | 1 |
| blind_opus | g5ac3532bb208 | 0.647 | 0 |
| blind_opus | gb5caf77f5822 | 0.647 | 0 |
| blind_opus | gc9afee9f5535 | 0.149 | 1 |
| blind_opus | gd4e31fabe5a9 | 0.363 | 1 |
| blind_opus | ours | 0.134 | 1 |
| blind_opus | reference | 0.647 | 0 |
| blind_opus | rival_best | 0.647 | 0 |
| blind_sol | blind_astra | 1.130 | 0 |
| blind_sol | blind_opus | 2.000 | 1 |
| blind_sol | blind_sol | 1.130 | 0 |
| blind_sol | edge_refinance_portfolio | 0.797 | 1 |
| blind_sol | g0c7ffd0f6ea2 | 1.130 | 0 |
| blind_sol | g1f0d5b3c1a33 | 1.130 | 0 |
| blind_sol | g4d158a2dfebc | 2.000 | 1 |
| blind_sol | g5ac3532bb208 | 1.094 | 1 |
| blind_sol | gb5caf77f5822 | 1.130 | 0 |
| blind_sol | gc9afee9f5535 | 1.130 | 0 |
| blind_sol | gd4e31fabe5a9 | 0.644 | 1 |
| blind_sol | ours | 0.242 | 1 |
| blind_sol | reference | 1.130 | 0 |
| blind_sol | rival_best | 1.130 | 0 |
| edge_refinance_portfolio | blind_astra | 1.213 | 0 |
| edge_refinance_portfolio | blind_opus | 2.000 | 1 |
| edge_refinance_portfolio | blind_sol | 1.222 | 1 |
| edge_refinance_portfolio | edge_refinance_portfolio | 0.132 | 1 |
| edge_refinance_portfolio | g0c7ffd0f6ea2 | 1.213 | 0 |
| edge_refinance_portfolio | g1f0d5b3c1a33 | 2.000 | 1 |
| edge_refinance_portfolio | g4d158a2dfebc | 1.213 | 0 |
| edge_refinance_portfolio | g5ac3532bb208 | 0.713 | 1 |
| edge_refinance_portfolio | gb5caf77f5822 | 1.213 | 0 |
| edge_refinance_portfolio | gc9afee9f5535 | 1.213 | 0 |
| edge_refinance_portfolio | gd4e31fabe5a9 | 1.213 | 0 |
| edge_refinance_portfolio | ours | 1.213 | 0 |
| edge_refinance_portfolio | reference | 1.213 | 0 |
| edge_refinance_portfolio | rival_best | 1.213 | 0 |
| g0c7ffd0f6ea2 | blind_astra | 1.010 | 0 |
| g0c7ffd0f6ea2 | blind_opus | 1.010 | 0 |
| g0c7ffd0f6ea2 | blind_sol | 1.010 | 0 |
| g0c7ffd0f6ea2 | edge_refinance_portfolio | 0.226 | 1 |
| g0c7ffd0f6ea2 | g0c7ffd0f6ea2 | 1.010 | 0 |
| g0c7ffd0f6ea2 | g1f0d5b3c1a33 | 1.929 | 1 |
| g0c7ffd0f6ea2 | g4d158a2dfebc | 2.000 | 1 |
| g0c7ffd0f6ea2 | g5ac3532bb208 | 1.071 | 1 |
| g0c7ffd0f6ea2 | gb5caf77f5822 | 1.010 | 0 |
| g0c7ffd0f6ea2 | gc9afee9f5535 | 0.184 | 1 |
| g0c7ffd0f6ea2 | gd4e31fabe5a9 | 0.382 | 1 |
| g0c7ffd0f6ea2 | ours | 0.287 | 1 |
| g0c7ffd0f6ea2 | reference | 2.000 | 1 |
| g0c7ffd0f6ea2 | rival_best | 1.010 | 0 |
| g1f0d5b3c1a33 | blind_astra | 1.107 | 0 |
| g1f0d5b3c1a33 | blind_opus | 2.000 | 1 |
| g1f0d5b3c1a33 | blind_sol | 1.107 | 0 |
| g1f0d5b3c1a33 | edge_refinance_portfolio | 1.107 | 0 |
| g1f0d5b3c1a33 | g0c7ffd0f6ea2 | 1.107 | 0 |
| g1f0d5b3c1a33 | g1f0d5b3c1a33 | 0.208 | 1 |
| g1f0d5b3c1a33 | g4d158a2dfebc | 2.000 | 1 |
| g1f0d5b3c1a33 | g5ac3532bb208 | 1.107 | 0 |
| g1f0d5b3c1a33 | gb5caf77f5822 | 1.107 | 0 |
| g1f0d5b3c1a33 | gc9afee9f5535 | 0.219 | 1 |
| g1f0d5b3c1a33 | gd4e31fabe5a9 | 1.107 | 0 |
| g1f0d5b3c1a33 | ours | 1.107 | 0 |
| g1f0d5b3c1a33 | reference | 1.107 | 0 |
| g1f0d5b3c1a33 | rival_best | 1.107 | 0 |
| g4d158a2dfebc | blind_astra | 0.130 | 0 |
| g4d158a2dfebc | blind_opus | 0.077 | 1 |
| g4d158a2dfebc | blind_sol | 0.037 | 1 |
| g4d158a2dfebc | edge_refinance_portfolio | 0.002 | 1 |
| g4d158a2dfebc | g0c7ffd0f6ea2 | 0.130 | 0 |
| g4d158a2dfebc | g1f0d5b3c1a33 | 0.001 | 1 |
| g4d158a2dfebc | g4d158a2dfebc | 0.130 | 0 |
| g4d158a2dfebc | g5ac3532bb208 | 0.009 | 1 |
| g4d158a2dfebc | gb5caf77f5822 | 0.130 | 0 |
| g4d158a2dfebc | gc9afee9f5535 | 0.007 | 1 |
| g4d158a2dfebc | gd4e31fabe5a9 | 0.006 | 1 |
| g4d158a2dfebc | ours | 0.000 | 1 |
| g4d158a2dfebc | reference | 1.028 | 1 |
| g4d158a2dfebc | rival_best | 0.130 | 0 |
| g5ac3532bb208 | blind_astra | 0.800 | 0 |
| g5ac3532bb208 | blind_opus | 0.800 | 0 |
| g5ac3532bb208 | blind_sol | 0.800 | 0 |
| g5ac3532bb208 | edge_refinance_portfolio | 0.402 | 1 |
| g5ac3532bb208 | g0c7ffd0f6ea2 | 0.800 | 0 |
| g5ac3532bb208 | g1f0d5b3c1a33 | 0.800 | 0 |
| g5ac3532bb208 | g4d158a2dfebc | 2.000 | 1 |
| g5ac3532bb208 | g5ac3532bb208 | 0.299 | 1 |
| g5ac3532bb208 | gb5caf77f5822 | 0.800 | 0 |
| g5ac3532bb208 | gc9afee9f5535 | 0.053 | 1 |
| g5ac3532bb208 | gd4e31fabe5a9 | 0.800 | 0 |
| g5ac3532bb208 | ours | 0.047 | 1 |
| g5ac3532bb208 | reference | 2.000 | 1 |
| g5ac3532bb208 | rival_best | 0.800 | 0 |
| gb5caf77f5822 | blind_astra | 1.330 | 0 |
| gb5caf77f5822 | blind_opus | 1.321 | 1 |
| gb5caf77f5822 | blind_sol | 1.330 | 0 |
| gb5caf77f5822 | edge_refinance_portfolio | 1.330 | 0 |
| gb5caf77f5822 | g0c7ffd0f6ea2 | 1.330 | 0 |
| gb5caf77f5822 | g1f0d5b3c1a33 | 1.954 | 1 |
| gb5caf77f5822 | g4d158a2dfebc | 2.000 | 1 |
| gb5caf77f5822 | g5ac3532bb208 | 0.768 | 1 |
| gb5caf77f5822 | gb5caf77f5822 | 1.330 | 0 |
| gb5caf77f5822 | gc9afee9f5535 | 0.142 | 1 |
| gb5caf77f5822 | gd4e31fabe5a9 | 1.128 | 1 |
| gb5caf77f5822 | ours | 1.330 | 0 |
| gb5caf77f5822 | reference | 2.000 | 1 |
| gb5caf77f5822 | rival_best | 1.330 | 0 |
| gc9afee9f5535 | blind_astra | 1.540 | 1 |
| gc9afee9f5535 | blind_opus | 2.000 | 1 |
| gc9afee9f5535 | blind_sol | 1.428 | 2 |
| gc9afee9f5535 | edge_refinance_portfolio | 0.530 | 2 |
| gc9afee9f5535 | g0c7ffd0f6ea2 | 2.000 | 1 |
| gc9afee9f5535 | g1f0d5b3c1a33 | 2.000 | 2 |
| gc9afee9f5535 | g4d158a2dfebc | 2.000 | 2 |
| gc9afee9f5535 | g5ac3532bb208 | 2.000 | 1 |
| gc9afee9f5535 | gb5caf77f5822 | 1.909 | 1 |
| gc9afee9f5535 | gc9afee9f5535 | 0.475 | 2 |
| gc9afee9f5535 | gd4e31fabe5a9 | 0.997 | 2 |
| gc9afee9f5535 | ours | 0.563 | 2 |
| gc9afee9f5535 | reference | 2.000 | 2 |
| gc9afee9f5535 | rival_best | 1.315 | 1 |
| gd4e31fabe5a9 | blind_astra | 0.875 | 0 |
| gd4e31fabe5a9 | blind_opus | 1.428 | 1 |
| gd4e31fabe5a9 | blind_sol | 0.817 | 1 |
| gd4e31fabe5a9 | edge_refinance_portfolio | 0.875 | 0 |
| gd4e31fabe5a9 | g0c7ffd0f6ea2 | 0.875 | 0 |
| gd4e31fabe5a9 | g1f0d5b3c1a33 | 1.198 | 1 |
| gd4e31fabe5a9 | g4d158a2dfebc | 0.875 | 0 |
| gd4e31fabe5a9 | g5ac3532bb208 | 0.387 | 1 |
| gd4e31fabe5a9 | gb5caf77f5822 | 0.875 | 0 |
| gd4e31fabe5a9 | gc9afee9f5535 | 0.058 | 1 |
| gd4e31fabe5a9 | gd4e31fabe5a9 | 0.238 | 1 |
| gd4e31fabe5a9 | ours | 0.875 | 0 |
| gd4e31fabe5a9 | reference | 2.000 | 1 |
| gd4e31fabe5a9 | rival_best | 0.875 | 0 |
| ours | blind_astra | 0.328 | 0 |
| ours | blind_opus | 0.328 | 0 |
| ours | blind_sol | 0.328 | 0 |
| ours | edge_refinance_portfolio | 0.328 | 0 |
| ours | g0c7ffd0f6ea2 | 0.328 | 0 |
| ours | g1f0d5b3c1a33 | 0.328 | 0 |
| ours | g4d158a2dfebc | 0.328 | 0 |
| ours | g5ac3532bb208 | 0.725 | 1 |
| ours | gb5caf77f5822 | 0.328 | 0 |
| ours | gc9afee9f5535 | 0.041 | 1 |
| ours | gd4e31fabe5a9 | 0.328 | 0 |
| ours | ours | 0.218 | 1 |
| ours | reference | 0.328 | 0 |
| ours | rival_best | 0.328 | 0 |
| reference | blind_astra | 0.045 | 0 |
| reference | blind_opus | 0.122 | 1 |
| reference | blind_sol | 0.045 | 0 |
| reference | edge_refinance_portfolio | 0.017 | 1 |
| reference | g0c7ffd0f6ea2 | 0.045 | 0 |
| reference | g1f0d5b3c1a33 | 0.045 | 1 |
| reference | g4d158a2dfebc | 0.045 | 0 |
| reference | g5ac3532bb208 | 0.013 | 1 |
| reference | gb5caf77f5822 | 0.045 | 0 |
| reference | gc9afee9f5535 | 0.045 | 0 |
| reference | gd4e31fabe5a9 | 0.023 | 1 |
| reference | ours | 0.048 | 1 |
| reference | reference | 0.045 | 0 |
| reference | rival_best | 0.045 | 0 |
| rival_best | blind_astra | 1.742 | 0 |
| rival_best | blind_opus | 2.000 | 1 |
| rival_best | blind_sol | 1.245 | 1 |
| rival_best | edge_refinance_portfolio | 1.533 | 1 |
| rival_best | g0c7ffd0f6ea2 | 1.742 | 0 |
| rival_best | g1f0d5b3c1a33 | 2.000 | 1 |
| rival_best | g4d158a2dfebc | 2.000 | 1 |
| rival_best | g5ac3532bb208 | 1.554 | 1 |
| rival_best | gb5caf77f5822 | 1.742 | 0 |
| rival_best | gc9afee9f5535 | 1.348 | 1 |
| rival_best | gd4e31fabe5a9 | 2.000 | 1 |
| rival_best | ours | 1.742 | 0 |
| rival_best | reference | 2.000 | 1 |
| rival_best | rival_best | 1.742 | 0 |

A mixture prediction weights these coefficients by the 19 residents’ shares. Sparse coefficients shrink toward the invasion estimate or the focal mean.

Replicator shares on the complete measured submatrix (3 strategies): gc9afee9f5535 100.0%.

## Auction value model

Ridge fit on 1251 rounds across 122 maps. On 319 rounds across 30 held-out maps, mean absolute error 4,885,367 credits, R² -0.333.

Weights in millions of credits for intercept, sites, customers/500, shelf/1000, capacity/10000, cash/100000, neighbours/10, customers × cash, cheapest-drill capacity share and cheapest list/25: -3.071, 0.230, 3.521, -0.501, 0.624, -1.127, 0.523, 0.963, -4.469, 4.041.

## Auction cap trials

| Strategy | First cap/cash | Second cap/cash | Value cutoff | Deadline guard (ms) | Paired predicted hindsight loss |
|---|---|---|---|---|---|
| g8ea8f5be35c8 | 0.65 | 0.47 | 0.9 | 700 | 802324 |
| g2df5d38129d3 | 0.14 | 0.89 | 0.9 | 250 | 1001052 |
| g101e81a9ead3 | 0.27 | 0.07 | 0.9 | 100 | 1064218 |
| ga955c96a6e2f | 0.77 | 0.49 | 0.9 | 150 | 1071163 |
| ged912156dd11 | 0.78 | 0.66 | 0.9 | 450 | 1095439 |
| gea2a0c0e9834 | 0.4 | 0.26 | 0.9 | 250 | 1253276 |
| gb7fc744f8a8b | 0.9 | 0.68 | 0.9 | 150 | 1350246 |
| gfdb81324e3b0 | 0.52 | 0.28 | 0.9 | 250 | 1437825 |
| g140e147dfa8c | 0.02 | 0.87 | 0.9 | 450 | 1497193 |
| g051b6bca488d | 0.35 | 0.0185 | 0.6 | 150 | 1619917 |
| g0fabd419f707 | 0.94 | 0.16 | 1.0 | 700 | 1829147 |
| ge4704b4f828a | 0.42 | 0.0165 | 0.5 | 700 | 1937278 |
| g98299d7ee047 | 0.17 | 0.25 | 0.8 | 450 | 2023777 |
| gf88cd5903707 | 0.31 | 0.05 | 0.6 | 450 | 2031230 |
| g025d80728f43 | 0.98 | 0.68 | 1.0 | 700 | 2084599 |
| g16e358f05ba1 | 0.2 | 0.64 | 0.7 | 150 | 2087829 |
| g8d026e908682 | 0.11 | 0.48 | 0.8 | 450 | 2158444 |
| g082ae461c1fd | 0.56 | 0.0125 | 0.3 | 250 | 2159291 |
| gb6facfa66646 | 0.26 | 0.41 | 0.7 | 250 | 2221818 |
| g2551e7e30dfc | 0.47 | 0.11 | 0.4 | 100 | 2243024 |
| g21afd4a5c796 | 0.19 | 0.51 | 0.8 | 450 | 2245585 |
| g83c0d6691187 | 0.46 | 0.99 | 0.5 | 100 | 2267020 |
| g8f97f00d96d7 | 0.38 | 0.96 | 0.5 | 150 | 2267020 |
| gacc63c95f8b3 | 1.0 | 0.94 | 1.0 | 150 | 2330834 |
| g747c8dd400ea | 0.37 | 0.83 | 0.6 | 250 | 2490358 |
| g59afb1dedeec | 0.53 | 0.89 | 0.4 | 450 | 2558186 |
| gd6ca682f491f | 0.71 | 0.2 | 0.2 | 150 | 2598171 |
| g6c82fa813cab | 0.7955 | 0.04 | 0.3 | 700 | 2652286 |
| gda3f26938c5f | 0.28 | 0.3405 | 0.7 | 700 | 2670550 |
| g439b151c80f6 | 0.13 | 0.74 | 0.8 | 700 | 2670550 |
| g76e8792d34f2 | 0.44 | 0.73 | 0.5 | 100 | 2694423 |
| ga02a7191cac2 | 0.1 | 0.35 | 0.9 | 250 | 2709987 |
| g80c7192819b8 | 0.51 | 0.63 | 0.4 | 450 | 2756260 |
| g5ea8d43b4ce1 | 0.26 | 0.91 | 0.7 | 250 | 2759925 |
| ga2a172f54a7c | 0.25 | 0.74 | 0.5 | 450 | 2762021 |
| g8fa2c3a584fa | 0.58 | 0.29 | 0.8 | 150 | 2769603 |
| g8fcfa3ee1baf | 0.64 | 0.3 | 0.7 | 150 | 2771236 |
| g5f142ea04560 | 0.97 | 0.86 | 1.0 | 700 | 2772864 |
| gf63af036b217 | 0.4 | 0.21 | 0.5 | 150 | 2791589 |
| gac7295075a29 | 0.91 | 0.78 | 0.0 | 700 | 2803003 |
| g232b1170f435 | 0.06 | 0.84 | 0.9 | 100 | 2847235 |
| gea17e1294ad1 | 0.08 | 0.7315 | 0.9 | 250 | 2894205 |
| g4ce837a7a06e | 0.6 | 0.79 | 0.3 | 450 | 2909505 |
| ga9a62f251112 | 0.83 | 0.5 | 0.8 | 100 | 2913599 |
| g38566630791c | 0.49 | 0.0145 | 0.4 | 100 | 2936013 |
| gef528fda1b80 | 0.64 | 0.3 | 0.3 | 450 | 2962559 |
| gfdc2e19118a9 | 0.39 | 0.09 | 0.7 | 150 | 2964535 |
| gb846dd150b69 | 0.19 | 0.73 | 0.6 | 250 | 2966245 |
| g4f1fbdd480dc | 0.38 | 0.93 | 0.7 | 250 | 2975259 |
| gba3dfe336c72 | 0.51 | 0.11 | 0.7 | 700 | 2989768 |
| g2693b6d44a83 | 0.24 | 0.15 | 0.7 | 150 | 2992815 |
| g23c7bb25da6a | 0.7915 | 0.85 | 0.1 | 450 | 2997525 |
| g7d7cb38c57c1 | 0.96 | 0.69 | 0.8 | 450 | 3001371 |
| g36e50a12d70a | 0.13 | 0.72 | 0.7 | 250 | 3004930 |
| g7bbd18077bb9 | 0.71 | 0.48 | 0.8 | 250 | 3020545 |
| g85d7974534be | 0.76 | 0.32 | 0.7 | 700 | 3020545 |
| g9a0587c613c4 | 0.32 | 0.92 | 0.6 | 150 | 3046684 |
| gf43644d27cd7 | 0.54 | 0.62 | 0.0 | 250 | 3074203 |
| gd17ed9d83b13 | 0.15 | 0.7395 | 0.8 | 250 | 3078885 |
| g204aa9c0812d | 0.33 | 0.31 | 0.6 | 100 | 3083692 |
| g3da6c2f601cd | 0.0 | 0.53 | 0.5 | 250 | 3085936 |
| g95be80780fbf | 0.33 | 0.08 | 0.8 | 150 | 3112327 |
| g8774a87d9ad6 | 0.55 | 0.5075 | 0.4 | 150 | 3112491 |
| g4f394a091822 | 0.89 | 0.51 | 0.7 | 450 | 3113324 |
| gea1969fc4168 | 0.45 | 0.1 | 0.8 | 700 | 3129757 |
| g88770280faf2 | 0.5 | 0.95 | 0.5 | 450 | 3131868 |
| g3e2269316d4f | 0.63 | 0.13 | 0.5 | 100 | 3172031 |
| g78f5a25f48c4 | 0.01 | 0.7 | 0.7 | 700 | 3197406 |
| gbf1fdd4f7b33 | 0.1965 | 0.71 | 0.8 | 450 | 3198522 |
| g4eb955e199ae | 0.08 | 0.88 | 0.8 | 700 | 3203610 |
| gd454dd13c729 | 0.2 | 0.9 | 0.8 | 250 | 3207414 |
| g150dcdf8a5e4 | 0.43 | 0.77 | 0.4 | 150 | 3218214 |
| g9a0e41c8f10c | 0.67 | 0.69 | 0.2 | 150 | 3224406 |
| g2f8dd98048b7 | 0.69 | 0.14 | 0.6 | 150 | 3227456 |
| g934922d7c586 | 0.58 | 0.53 | 0.3 | 700 | 3241692 |
| ge6054f2f296c | 0.7935 | 0.95 | 0.2 | 700 | 3241729 |
| g6067fdb8b6d5 | 0.06 | 0.54 | 0.6 | 100 | 3267140 |
| gb28ded83af7a | 0.1905 | 0.42 | 1.0 | 100 | 3310157 |
| g3e5ac0147c38 | 0.04 | 0.58 | 0.9 | 100 | 3314378 |
| gc6e93af34cc9 | 0.01 | 0.1835 | 1.0 | 100 | 3328203 |
| g6623ca93881b | 0.65 | 0.43 | 0.2 | 700 | 3340408 |
| ga31545ec957a | 0.31 | 0.75 | 0.4 | 100 | 3381789 |
| g22a89b026c89 | 0.95 | 0.52 | 0.6 | 700 | 3384571 |
| g5868f723e544 | 0.22 | 0.7375 | 0.7 | 250 | 3387122 |
| ga3a35087cbf3 | 0.1985 | 0.32 | 0.9 | 250 | 3397332 |
| g7d0f67f4ef6d | 0.29 | 0.7355 | 0.6 | 100 | 3405184 |
| ga5d2bf7e7b18 | 0.44 | 0.94 | 0.6 | 450 | 3407221 |
| g08df705fb93e | 0.82 | 0.33 | 0.6 | 100 | 3425823 |
| g5bad40b9d227 | 0.67 | 0.81 | 0.2 | 150 | 3446936 |
| g49415e054e50 | 0.7 | 0.31 | 0.6 | 100 | 3461950 |
| g8a4c3f94974d | 0.88 | 0.34 | 0.5 | 100 | 3461950 |
| g42a5744d9f03 | 0.49 | 0.78 | 0.3 | 150 | 3490278 |
| gd87a07eefe20 | 0.3 | 0.58 | 0.4 | 700 | 3492440 |
| g2ae455089296 | 0.17 | 0.39 | 0.2 | 150 | 3504366 |
| g3250fd2385ab | 0.35 | 0.42 | 0.1 | 100 | 3507090 |
| g581295fa8529 | 0.37 | 0.76 | 0.5 | 150 | 3513603 |
| ge88357d7ac2e | 0.12 | 0.55 | 0.5 | 450 | 3542100 |
| gc5e65531444d | 0.81 | 0.16 | 0.4 | 150 | 3580903 |
| g62747c8d087e | 0.22 | 0.23 | 0.1 | 150 | 3600949 |
| ge0aa4772909d | 0.41 | 0.43 | 0.0 | 100 | 3625950 |
| g41cd24a2cb55 | 0.75 | 0.15 | 0.5 | 150 | 3657990 |
| g18aaf1c1f81a | 0.57 | 0.12 | 0.6 | 250 | 3660650 |
| g18f54eb60676 | 0.82 | 0.3445 | 0.1 | 100 | 3690374 |
| g494d227c9566 | 0.53 | 0.45 | 0.0 | 100 | 3742054 |
| g3c0e3332a647 | 0.55 | 0.79 | 0.2 | 100 | 3761365 |
| gb8cfc5ee44f3 | 0.21 | 0.06 | 1.0 | 100 | 3770636 |
| g0f4a07828e03 | 0.68 | 0.98 | 0.4 | 250 | 3777247 |
| gff7a436916d1 | 0.36 | 0.59 | 0.3 | 450 | 3798384 |
| gdb8047fe5e1b | 0.91 | 0.85 | 0.0 | 450 | 3799874 |
| gac0252d0e4f4 | 0.34 | 0.25 | 1.0 | 150 | 3817723 |
| gdc9a3f9d101e | 0.8 | 0.36 | 0.1 | 450 | 3829919 |
| g32ced2026c21 | 0.72 | 0.65 | 1.0 | 250 | 3853662 |
| gfb1f371cc079 | 0.84 | 0.67 | 1.0 | 450 | 3853662 |
| g77e2a7f76149 | 0.62 | 0.97 | 0.3 | 150 | 3859183 |
| g0b4ce4946fc9 | 0.61 | 0.8 | 0.3 | 450 | 3859183 |
| gd7d6ef299ca7 | 0.18 | 0.56 | 0.4 | 450 | 3861978 |
| g5210748b659c | 0.73 | 0.46 | 0.2 | 700 | 3864931 |
| gbd07692ccae1 | 0.09 | 0.04 | 1.0 | 100 | 3877631 |
| ga2447e52dc93 | 0.78 | 0.1 | 0.1 | 150 | 3879416 |
| g286bd34106f5 | 0.56 | 0.96 | 0.4 | 100 | 3891434 |
| g65cf68ae52c9 | 0.92 | 0.01 | 0.2 | 100 | 3905280 |
| g62dbfe2cb88c | 0.87 | 0.17 | 0.3 | 250 | 3923228 |
| g6db721ef334d | 0.59 | 0.46 | 1.0 | 250 | 3923694 |
| g2e12b5e3964a | 0.85 | 0.84 | 0.1 | 450 | 3938513 |
| g3c40e5d1e897 | 0.46 | 0.27 | 1.0 | 700 | 3941429 |
| g259bdcf2b438 | 0.47 | 0.44 | 1.0 | 700 | 3941429 |
| gfda31b7d7ae9 | 0.05 | 0.37 | 0.4 | 700 | 3971370 |
| gde9f07f7c223 | 0.87 | 0.26 | 0.0 | 250 | 4008289 |
| g222e8d71363c | 0.16 | 0.22 | 0.0 | 450 | 4022525 |
| gbd5fb5b24f8a | 0.94 | 0.35 | 0.4 | 450 | 4054941 |
| g00db2586163f | 0.29 | 0.41 | 0.2 | 150 | 4061848 |
| g37f7ce16bf18 | 0.73 | 0.82 | 0.1 | 700 | 4116746 |
| gbaacfd5a759a | 0.93 | 0.18 | 0.2 | 450 | 4163314 |
| g77c94ccd7502 | 0.79 | 0.83 | 0.0 | 450 | 4163314 |
| ge5dc4bef7cfa | 0.74 | 0.99 | 0.3 | 450 | 4163314 |
| g1762e875dee6 | 0.6 | 0.63 | 0.1 | 700 | 4163314 |
| gd208632a8307 | 0.7995 | 0.05 | 0.0 | 100 | 4198666 |
| g32caa22b5b6d | 0.48 | 0.61 | 0.1 | 700 | 4209862 |
| g8c7e25dc72a0 | 0.1925 | 0.52 | 0.0 | 250 | 4255903 |
| g709336b87295 | 0.11 | 0.38 | 0.3 | 250 | 4260811 |
| g45cce1bfc7b2 | 0.1 | 0.21 | 0.1 | 700 | 4334111 |
| ga1b2676a876f | 0.28 | 0.24 | 0.0 | 700 | 4334111 |
| gd42b5468ea15 | 0.42 | 0.6 | 0.2 | 100 | 4417209 |
| gb793c14c6bf8 | 0.23 | 0.4 | 0.1 | 700 | 4448654 |
| gdf2f4214ceb6 | 0.99 | 0.19 | 0.3 | 450 | 4448727 |
| g634742b70818 | 0.8 | 1.0 | 0.2 | 700 | 4472920 |
| g957b6ab2fcf7 | 0.04 | 0.2 | 0.2 | 250 | 4478102 |
| g04a94016da17 | 0.03 | 0.03 | 0.0 | 100 | 4485290 |
| g996486081cc8 | 0.24 | 0.57 | 0.3 | 150 | 4495737 |
| g849d2d4e3aed | 0.66 | 0.64 | 0.0 | 700 | 4537274 |
| g6f6608ff9b17 | 0.98 | 0.02 | 0.1 | 100 | 4614586 |
| g5ebb26e7b070 | 1.0 | 0.36 | 0.5 | 250 | 4728417 |
| g07896dfae167 | 0.85 | 0.0 | 0.0 | 250 | 5175219 |
| gc7d028788f83 | 0.86 | 0.0 | 0.1 | 250 | 5921172 |

## Bid rule on sampled open lots

| Lots left | Storeless teams | Mean paid so far | Cash | Immediate customer estimate | Sites owned | Sampled cap with smallest predicted regret | Accepted bid | Predicted credit loss |
|---|---|---|---|---|---|---|---|---|
| 15 | 16 | 34799 | 99998 | 855 | 2 | 8000 | 0 | 8445100 |
| 15 | 16 | 34799 | 99998 | 960 | 2 | 47000 | 0 | 0 |
| 15 | 16 | 34799 | 99998 | 1210 | 2 | 1000 | 0 | 10276169 |
| 15 | 16 | 43499 | 99999 | 1210 | 1 | 27000 | 0 | 13652027 |
| 15 | 16 | 51415 | 68334 | 1210 | 1 | 4000 | 0 | 13371347 |
| 17 | 0 | 60434 | 65999 | 215 | 1 | 1250 | 0 | 2742767 |
| 17 | 0 | 61826 | 33999 | 215 | 1 | 20000 | 0 | 1319236 |
| 17 | 1 | 60434 | 100000 | 215 | 0 | 100000 | 0 | 0 |
| 18 | 4 | 37250 | 100000 | 230 | 0 | 71000 | 0 | 5118623 |
| 18 | 4 | 37561 | 100000 | 230 | 0 | 20000 | 0 | 0 |
| 18 | 5 | 37431 | 100000 | 230 | 0 | 6000 | 0 | 0 |
| 19 | 9 | 50000 | 49999 | 203 | 1 | 11000 | 0 | 0 |
| 19 | 9 | 50000 | 100000 | 203 | 0 | 20000 | 0 | 687828 |
| 19 | 9 | 50666 | 36000 | 203 | 1 | 30000 | 0 | 12908 |
| 19 | 9 | 50761 | 34000 | 203 | 1 | 34000 | 34000 | 2125497 |
| 30 | 12 | 54000 | 45999 | 260 | 1 | 14000 | 0 | 2468128 |
| 30 | 12 | 54000 | 100000 | 260 | 0 | 46000 | 0 | 541968 |
| 31 | 11 | 70000 | 100000 | 745 | 0 | 98000 | 0 | 0 |
| 32 | 19 | 1 | 144310 | 720 | 2 | 1804 | 0 | 0 |
| 32 | 19 | 25975 | 92361 | 720 | 2 | 7216 | 0 | 415274 |
| 32 | 19 | 28140 | 88032 | 720 | 2 | 21647 | 0 | 449879 |
| 39 | 19 | 80541 | 83541 | 1655 | 0 | 48454 | 0 | 0 |

Cap is the configured cash ceiling before slot, affordability and qualification adjustments. Hindsight compares the sampled settings against the same rivals on the same map. It uses out-of-sample-checked predictions.

## Map and hidden-setting sensitivity

| Dimension | Range | Comparable strategies | Common known or varied cases | Leading strategy | Leader ratio |
|---|---|---|---|---|---|
| contractCancelPenaltyPercent | <25.00 | 4 | 2 | ours | 1.440 |
| contractCancelPenaltyPercent | ≥25.00 | 4 | 2 | g5ac3532bb208 | 2.000 |
| demandElasticityK | <3.10 | 4 | 2 | g5ac3532bb208 | 2.000 |
| demandElasticityK | ≥3.10 | 4 | 2 | ours | 1.440 |
| demandPerCustomer | <1.65 | 2 | 2 | gc9afee9f5535 | 1.871 |
| demandPerCustomer | ≥1.65 | 2 | 2 | edge_refinance_portfolio | 2.000 |
| exposeQueuedDemand | False | 20 | 2 | g059d06ba24ff | 2.000 |
| exposeQueuedDemand | True | 10 | 1 | gc9afee9f5535 | 2.000 |
| fulfillmentRewardScale | <0.03 | 20 | 1 | g059d06ba24ff | 2.000 |
| fulfillmentRewardScale | ≥0.03 | 32 | 1 | g03232d275af5 | 2.000 |
| fulfillmentTarget | <0.78 | 32 | 1 | g03232d275af5 | 2.000 |
| fulfillmentTarget | ≥0.78 | 20 | 1 | g059d06ba24ff | 2.000 |
| initialRating | <3.00 | 32 | 1 | g03232d275af5 | 2.000 |
| initialRating | ≥3.00 | 20 | 1 | g059d06ba24ff | 2.000 |
| map base_price | <28.50 | 4 | 2 | g0c7ffd0f6ea2 | 2.000 |
| map base_price | ≥28.50 | 32 | 2 | g7dc45ecc8ded | 1.956 |
| map capacity_multiplier | <1.62 | 4 | 2 | g0c7ffd0f6ea2 | 2.000 |
| map capacity_multiplier | ≥1.62 | 20 | 2 | g059d06ba24ff | 2.000 |
| map outposts_per_team | <2.45 | 20 | 3 | g059d06ba24ff | 2.000 |
| map outposts_per_team | ≥2.45 | 4 | 1 | blind_sol | 1.981 |
| map outposts_per_zone | <6.00 | 4 | 2 | g0c7ffd0f6ea2 | 2.000 |
| map outposts_per_zone | ≥6.00 | 20 | 2 | g059d06ba24ff | 2.000 |
| map people_per_team | <425.00 | 20 | 2 | g059d06ba24ff | 2.000 |
| map people_per_team | ≥425.00 | 32 | 1 | g03232d275af5 | 2.000 |
| map population_spread | <0.44 | 32 | 1 | g03232d275af5 | 2.000 |
| map population_spread | ≥0.44 | 20 | 2 | g059d06ba24ff | 2.000 |
| map shelf_remaining_demand_share | <0.49 | 4 | 2 | g569c344fd250 | 1.370 |
| map shelf_remaining_demand_share | ≥0.49 | 20 | 2 | g059d06ba24ff | 2.000 |
| map starting_demand_spread | <0.33 | 20 | 2 | g059d06ba24ff | 2.000 |
| map starting_demand_spread | ≥0.33 | 9 | 2 | gc9afee9f5535 | 0.435 |
| map supplier_capacity_spread | <0.43 | 20 | 2 | g059d06ba24ff | 2.000 |
| map supplier_capacity_spread | ≥0.43 | 32 | 2 | g7dc45ecc8ded | 1.956 |
| map supplier_count | <7.50 | 4 | 3 | blind_sol | 1.994 |
| map supplier_count | ≥7.50 | 32 | 2 | g7dc45ecc8ded | 1.956 |
| map supplier_price_spread | <0.43 | 20 | 2 | g059d06ba24ff | 2.000 |
| map supplier_price_spread | ≥0.43 | 4 | 2 | g0c7ffd0f6ea2 | 2.000 |
| map two_zone_share | <0.44 | 20 | 2 | g059d06ba24ff | 2.000 |
| map two_zone_share | ≥0.44 | 32 | 2 | g7dc45ecc8ded | 1.956 |
| maxContractDurationFraction | <0.33 | 32 | 1 | g03232d275af5 | 2.000 |
| maxContractDurationFraction | ≥0.33 | 20 | 1 | g059d06ba24ff | 2.000 |
| maxRating | <5.25 | 4 | 2 | ours | 1.440 |
| maxRating | ≥5.25 | 4 | 2 | g5ac3532bb208 | 2.000 |
| measured map drill capacity / demand (known) | [0, 0.5) | 4 | 2 | g0c7ffd0f6ea2 | 2.000 |
| measured map drill capacity / demand (known) | [0.5, 1) | 20 | 1 | g059d06ba24ff | 2.000 |
| measured map drill capacity / demand (known) | [1, 2) | 20 | 4 | g18bafbd7611b | 1.324 |
| measured map drill capacity / demand (known) | [2, ∞) | 20 | 2 | g059d06ba24ff | 2.000 |
| measured map drill capacity / demand (varied) | [0.5, 1) | 9 | 1 | gb5caf77f5822 | 2.000 |
| measured map drill capacity / demand (varied) | [1, 2) | 20 | 2 | g059d06ba24ff | 2.000 |
| measured map drill capacity / demand (varied) | [2, ∞) | 4 | 1 | g1f0d5b3c1a33 | 2.000 |
| measured map highest / lowest list price (known) | [0, 1.25) | 8 | 2 | gc9afee9f5535 | 1.974 |
| measured map highest / lowest list price (known) | [1.25, 1.75) | 20 | 4 | g18bafbd7611b | 1.324 |
| measured map highest / lowest list price (known) | [1.75, 3) | 32 | 1 | g7dc45ecc8ded | 1.912 |
| measured map highest / lowest list price (known) | [3, ∞) | 4 | 2 | g0c7ffd0f6ea2 | 2.000 |
| measured map highest / lowest list price (varied) | [0, 1.25) | 2 | 2 | gc9afee9f5535 | 1.871 |
| measured map highest / lowest list price (varied) | [1.25, 1.75) | 4 | 2 | g5ac3532bb208 | 2.000 |
| measured map highest / lowest list price (varied) | [1.75, 3) | 20 | 1 | g059d06ba24ff | 2.000 |
| measured map highest / lowest list price (varied) | [3, ∞) | 10 | 1 | gc9afee9f5535 | 2.000 |
| measured map outposts in multiple zones (known) | [0, 4) | 20 | 1 | gc9afee9f5535 | 0.993 |
| measured map outposts in multiple zones (known) | [12, 24) | 9 | 2 | gc9afee9f5535 | 0.435 |
| measured map outposts in multiple zones (known) | [24, ∞) | 20 | 2 | g18bafbd7611b | 2.000 |
| measured map outposts in multiple zones (known) | [4, 12) | 2 | 4 | edge_refinance_portfolio | 2.000 |
| measured map outposts in multiple zones (varied) | [0, 4) | 32 | 1 | g03232d275af5 | 2.000 |
| measured map outposts in multiple zones (varied) | [12, 24) | 20 | 1 | g059d06ba24ff | 2.000 |
| measured map outposts in multiple zones (varied) | [24, ∞) | 2 | 1 | gb5caf77f5822 | 2.000 |
| measured map outposts in multiple zones (varied) | [4, 12) | 20 | 1 | g059d06ba24ff | 2.000 |
| measured map shelf per customer (known) | [0, 1) | 32 | 1 | g0c7ffd0f6ea2 | 1.430 |
| measured map shelf per customer (known) | [1, 2) | 10 | 1 | blind_astra | 2.000 |
| measured map shelf per customer (known) | [2, 4) | 20 | 4 | g18bafbd7611b | 1.727 |
| measured map shelf per customer (known) | [4, ∞) | 20 | 2 | g059d06ba24ff | 1.853 |
| measured map shelf per customer (varied) | [0, 1) | 7 | 1 | edge_refinance_portfolio | 2.000 |
| measured map shelf per customer (varied) | [2, 4) | 20 | 2 | g059d06ba24ff | 2.000 |
| measured map shelf per customer (varied) | [4, ∞) | 7 | 1 | edge_refinance_portfolio | 2.000 |
| measured map total outposts (known) | [0, 38) | 4 | 1 | g9f149ba4c296 | 0.992 |
| measured map total outposts (known) | [38, 40) | 20 | 1 | gc9afee9f5535 | 0.993 |
| measured map total outposts (known) | [40, 41) | 20 | 6 | g18bafbd7611b | 1.731 |
| measured map total outposts (known) | [41, ∞) | 4 | 1 | blind_sol | 1.981 |
| measured map total outposts (varied) | [38, 40) | 9 | 1 | gb5caf77f5822 | 2.000 |
| measured map total outposts (varied) | [40, 41) | 20 | 2 | g059d06ba24ff | 2.000 |
| minRating | <0.62 | 9 | 1 | gb5caf77f5822 | 2.000 |
| minRating | ≥0.62 | 20 | 2 | g059d06ba24ff | 2.000 |
| playerStoreRevenueSummaryVisibility | False | 20 | 2 | g059d06ba24ff | 2.000 |
| playerStoreRevenueSummaryVisibility | True | 2 | 1 | g0c7ffd0f6ea2 | 2.000 |
| playerStoreRevenueVisibility | False | 20 | 2 | g059d06ba24ff | 2.000 |
| playerStoreRevenueVisibility | True | 10 | 1 | gc9afee9f5535 | 2.000 |
| playerSupplierAssociationsVisibility | False | 20 | 2 | g059d06ba24ff | 2.000 |
| playerSupplierAssociationsVisibility | True | 10 | 1 | gc9afee9f5535 | 2.000 |
| publicStoreVisibility | False | 20 | 2 | g059d06ba24ff | 2.000 |
| publicStoreVisibility | True | 2 | 1 | g0c7ffd0f6ea2 | 2.000 |
| ratingDeltaScale | <0.05 | 20 | 1 | g059d06ba24ff | 2.000 |
| ratingDeltaScale | ≥0.05 | 32 | 1 | g03232d275af5 | 2.000 |
| startingBalance | <105000.00 | 2 | 2 | edge_refinance_portfolio | 2.000 |
| startingBalance | ≥105000.00 | 20 | 1 | g059d06ba24ff | 2.000 |
| stockoutPenaltyScale | <0.05 | 2 | 2 | gc9afee9f5535 | 1.871 |
| stockoutPenaltyScale | ≥0.05 | 32 | 1 | g03232d275af5 | 2.000 |

## Calibrating the pressure fields

| Resident strategy | Uniform-resident matches | Measured cells | Reached by pressure fields |
|---|---|---|---|
| anti_auction_cap | 1 | (2, 1, 0) | 1/1 |
| anti_auction_cap@manifest | 1 | (2, 1, 0) | 1/1 |
| anti_capacity | 1 | (3, 1, 0) | 1/1 |
| anti_demand_band | 1 | (3, 1, 0) | 1/1 |
| anti_dump | 1 | (3, 1, 0) | 1/1 |
| anti_dump@manifest | 1 | (3, 1, 0) | 1/1 |
| anti_parallel_fallback | 1 | (3, 1, 0) | 1/1 |
| anti_price_signal | 1 | (3, 1, 0) | 1/1 |
| anti_qualification | 1 | (3, 1, 0) | 1/1 |
| anti_queue | 1 | (3, 1, 0) | 1/1 |
| anti_queue@manifest | 1 | (3, 1, 0) | 1/1 |
| anti_rating | 1 | (3, 1, 0) | 1/1 |
| anti_renewal | 1 | (3, 2, 0) | 0/1 |
| anti_second_bait | 1 | (3, 1, 0) | 1/1 |
| anti_tail | 1 | (3, 1, 0) | 1/1 |
| auction_spoiler | 1 | (2, 1, 2) | 1/1 |
| auction_whale | 0 | — | 0/0 |
| blind_astra | 8 | (1, 1, 1), (1, 1, 2) | 7/8 |
| blind_opus | 9 | (3, 0, 0), (3, 1, 1), (3, 2, 0), (3, 2, 1) | 1/9 |
| blind_sol | 8 | (0, 1, 2), (1, 1, 1), (1, 1, 2) | 1/8 |
| capacity_buyer | 0 | — | 0/0 |
| cheap_drill_lock | 0 | — | 0/0 |
| deadline_sniper | 0 | — | 0/0 |
| drill_hoarder | 0 | — | 0/0 |
| edge_class_position | 0 | — | 0/0 |
| edge_coast | 0 | — | 0/0 |
| edge_first_till | 0 | — | 0/0 |
| edge_growth_term | 0 | — | 0/0 |
| edge_headroom | 0 | — | 0/0 |
| edge_local_receipts | 0 | — | 0/0 |
| edge_passed_lots | 0 | — | 0/0 |
| edge_portfolio | 0 | — | 0/0 |
| edge_price_impact | 0 | — | 0/0 |
| edge_priority_ladder | 0 | — | 0/0 |
| edge_quiet_close | 0 | — | 0/0 |
| edge_rating_upside | 0 | — | 0/0 |
| edge_refinance | 0 | — | 0/0 |
| edge_refinance_portfolio | 9 | (2, 1, 0), (2, 2, 0), (3, 2, 0) | 1/9 |
| edge_refund_float | 0 | — | 0/0 |
| edge_release_wave | 0 | — | 0/0 |
| edge_runway | 0 | — | 0/0 |
| edge_selective_second | 0 | — | 0/0 |
| edge_selective_twin_ladder | 0 | — | 0/0 |
| edge_sister_quote | 0 | — | 0/0 |
| edge_spare_drill | 0 | — | 0/0 |
| edge_supply_frontier | 0 | — | 0/0 |
| edge_twin_bid | 0 | — | 0/0 |
| edge_twin_ladder | 0 | — | 0/0 |
| edge_wallet_option | 0 | — | 0/0 |
| g0c7ffd0f6ea2 | 7 | (0, 0, 0), (0, 1, 0) | 1/7 |
| g1c92e5b32601 | 1 | (2, 0, 0) | 1/1 |
| g1f0d5b3c1a33 | 11 | (0, 0, 0) | 11/11 |
| g3d905bfb41e2 | 1 | (0, 1, 0) | 0/1 |
| g4d158a2dfebc | 10 | (2, 0, 0), (2, 0, 3) | 10/10 |
| g4f10f2ea7b1c | 1 | (0, 1, 0) | 0/1 |
| g5ac3532bb208 | 11 | (2, 0, 0) | 11/11 |
| g91d57514ac7e | 1 | (2, 0, 0) | 1/1 |
| gb5caf77f5822 | 8 | (2, 0, 0), (2, 1, 0) | 8/8 |
| gbb6f1757075c | 1 | (2, 1, 0) | 1/1 |
| gc925fe60422b | 1 | (0, 0, 3) | 1/1 |
| gc9afee9f5535 | 12 | (2, 1, 0) | 12/12 |
| gd4e31fabe5a9 | 10 | (0, 0, 1), (0, 1, 1), (1, 0, 1) | 2/10 |
| ge560b12768e7 | 1 | (0, 1, 0) | 0/1 |
| gef16bf0785eb | 1 | (0, 1, 1) | 0/1 |
| idle | 0 | — | 0/0 |
| late_starter | 0 | — | 0/0 |
| monopoly_fixed | 0 | — | 0/0 |
| ours | 9 | (2, 1, 0) | 9/9 |
| ours_opus1 | 0 | — | 0/0 |
| ours_v0 | 0 | — | 0/0 |
| ours_v1 | 0 | — | 0/0 |
| ours_v2 | 0 | — | 0/0 |
| parallel_fallback | 0 | — | 0/0 |
| price_dumper | 0 | — | 0/0 |
| random_bot | 0 | — | 0/0 |
| rating_drain | 0 | — | 0/0 |
| rating_raid | 0 | — | 0/0 |
| reference | 9 | (0, 0, 2), (0, 0, 3) | 9/9 |
| reputation_buyer | 0 | — | 0/0 |
| rival_best | 8 | (2, 0, 0), (3, 0, 0), (3, 1, 0) | 8/8 |
| undercutter | 0 | — | 0/0 |
| zone_follower | 0 | — | 0/0 |

## Observable switch rules

| Rule strategy | If observed during play | Use option | Known triplets | Varied triplets | Gain vs base | Gain vs always on | Both gains exceed noise |
|---|---|---|---|---|---|---|---|
| g059d06ba24ff | closing_cash_share ≥ 0.223 | second_cutoff = strict | 7 | 2 | 0.012 | 0.000 | False |
| g18bafbd7611b | closing_cash_share ≥ 0.223 | second_cap = high | 7 | 2 | 0.061 | 0.000 | False |
| g259a54fec7a3 | closing_cash_share ≥ 0.223 | second_cutoff = strict | 7 | 2 | -0.026 | -0.140 | False |
| g51b6e790575f | closing_cash_share ≥ 0.223 | second_cutoff = strict | 8 | 2 | 0.003 | 0.135 | False |
| g94fce85cca67 | closing_cash_share ≥ 0.223 | second_cap = high | 7 | 2 | -0.026 | 0.000 | False |
| gb6bb47ccedc0 | closing_cash_share ≥ 0.223 | second_cap = high | 7 | 2 | -0.181 | 0.000 | False |
| ge7ae55db23aa | closing_cash_share ≥ 0.223 | second_cutoff = strict | 8 | 2 | -0.003 | 0.092 | False |
| gf588eb311996 | closing_cash_share ≥ 0.223 | second_cap = high | 7 | 2 | 0.000 | 0.000 | False |

## Paired constant-option contrasts

| Condition | Switch | Option | Pairs | Mean ratio gain | 95% half-width |
|---|---|---|---|---|---|
| No observations | — | — | — | — | — |

## Strategy lookup

| ID | Fixed policy or non-default genes |
|---|---|
| blind_astra | {"fixed":"blind_astra"} |
| blind_opus | {"fixed":"blind_opus"} |
| blind_sol | {"fixed":"blind_sol"} |
| edge_refinance_portfolio | {"fixed":"edge_refinance_portfolio"} |
| g00db2586163f | {"fine":{"bid_guard_ms":150,"first_cap":0.29,"second_cap":0.41,"site_quantile":0.2,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g025d80728f43 | {"fine":{"bid_guard_ms":700,"first_cap":0.98,"second_cap":0.68,"site_quantile":1.0,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g03232d275af5 | {"fine":{"bid_guard_ms":250,"first_cap":0.14,"second_cap":0.89,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"steps","edge_price_impact":"on","edge_sister_quote":"on","edge_twin_bid":"on","movement":"saw","price":"undercut","rating":"none"}} |
| g03ab7fe2cb7b | {"genes":{"tail":"sell_down"}} |
| g04a94016da17 | {"fine":{"bid_guard_ms":100,"first_cap":0.03,"second_cap":0.03,"site_quantile":0.0,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g051b6bca488d | {"fine":{"bid_guard_ms":150,"first_cap":0.35,"second_cap":0.0185,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g059d06ba24ff | {"genes":{},"rules":[{"key":"second_cutoff","option":"strict","threshold":0.223,"when":"closing_cash_share"}]} |
| g0605fe721f1a | {"genes":{"sites":"two"}} |
| g06265f428fd6 | {"genes":{"auction_model":"blind_sol"}} |
| g07896dfae167 | {"fine":{"bid_guard_ms":250,"first_cap":0.85,"second_cap":0.0,"site_quantile":0.0,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g082ae461c1fd | {"fine":{"bid_guard_ms":250,"first_cap":0.56,"second_cap":0.0125,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g08a48f842098 | {"fine":{"band_premium":[7,8]},"genes":{"edge_first_till":"on","edge_growth_term":"on","offer":"premium","prepay":"medium","start":"first","term":"first_delivery"}} |
| g08df705fb93e | {"fine":{"bid_guard_ms":100,"first_cap":0.82,"second_cap":0.33,"site_quantile":0.6,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g0a1493e4d657 | {"genes":{"edge_sister_quote":"on"}} |
| g0ad46ca2aeac | {"genes":{"edge_refund_float":"on"}} |
| g0b4ce4946fc9 | {"fine":{"bid_guard_ms":450,"first_cap":0.61,"second_cap":0.8,"site_quantile":0.3,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g0c26086e5156 | {"fine":{"band_premium":[0,8]},"genes":{"offer":"premium","prepay":"medium","start":"delayed"}} |
| g0c7ffd0f6ea2 | {"fine":{"bid_guard_ms":150,"first_cap":0.71,"second_cap":0.2,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"steps","edge_coast":"on","edge_price_impact":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"short","movement":"saw","neighbor_read":"receipts","plateau":"on","price":"clear","rating":"first50","tail":"ordinary"}} |
| g0db4229948d3 | {"genes":{"price":"undercut"}} |
| g0f1f108e1dd2 | {"genes":{"price":"midpoint"}} |
| g0f4a07828e03 | {"fine":{"bid_guard_ms":250,"first_cap":0.68,"second_cap":0.98,"site_quantile":0.4,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g0f5ee06ebdbe | {"genes":{"rating":"fulfil"}} |
| g0fabd419f707 | {"fine":{"bid_guard_ms":700,"first_cap":0.94,"second_cap":0.16,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g101e81a9ead3 | {"fine":{"bid_guard_ms":100,"first_cap":0.27,"second_cap":0.07,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g103ae30630b1 | {"fine":{"band_premium":[6,8]},"genes":{"blocked":"wait","contract_split":"likely_release","edge_refund_float":"on","edge_spare_drill":"on","free_share":"medium","id_gap":"priority","lines":"rolling","miss":"wait","offer":"premium","trade_model":"blind_opus","volume":"low"}} |
| g10f8a0c1f067 | {"genes":{"blocked":"wait","contract_split":"likely_release","edge_refund_float":"on","edge_spare_drill":"on","free_share":"medium","id_gap":"priority","lines":"rolling","miss":"wait","offer":"premium","trade_model":"blind_opus","volume":"low"}} |
| g1135948b3515 | {"genes":{"edge_refinance":"on"}} |
| g1268421dc304 | {"genes":{"edge_passed_lots":"on"}} |
| g13925ddff1c4 | {"genes":{"edge_supply_frontier":"on"}} |
| g140e147dfa8c | {"fine":{"bid_guard_ms":450,"first_cap":0.02,"second_cap":0.87,"site_quantile":0.9,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g150dcdf8a5e4 | {"fine":{"bid_guard_ms":150,"first_cap":0.43,"second_cap":0.77,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g15b4953cce47 | {"genes":{"blocked":"queue","drill_read":"public_links","edge_coast":"on","edge_price_impact":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","empty_step":"harvest","id_gap":"priority","lines":"overlap","miss":"wait","movement":"saw","neighbor_read":"receipts","plateau":"on","price":"clear","rating":"first50","reserve":"low","second_cutoff":"strict","trade_model":"reference","volume":"low"}} |
| g1609c0d79fa8 | {"genes":{"trade_model":"blind_sol"}} |
| g168106f405c4 | {"genes":{"free_share":"medium"}} |
| g16e340027f28 | {"fine":{"bid_guard_ms":250,"first_cap":0.56,"second_cap":0.0125,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"steps","edge_price_impact":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"infer","movement":"saw","offer":"premium","prepay":"medium","price":"undercut","rating":"none","start":"delayed","tail":"sell_down"}} |
| g16e358f05ba1 | {"fine":{"bid_guard_ms":150,"first_cap":0.2,"second_cap":0.64,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g1762e875dee6 | {"fine":{"bid_guard_ms":700,"first_cap":0.6,"second_cap":0.63,"site_quantile":0.1,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g18aaf1c1f81a | {"fine":{"bid_guard_ms":250,"first_cap":0.57,"second_cap":0.12,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g18bafbd7611b | {"genes":{},"rules":[{"key":"second_cap","option":"high","threshold":0.223,"when":"closing_cash_share"}]} |
| g18f54eb60676 | {"fine":{"bid_guard_ms":100,"first_cap":0.82,"second_cap":0.3445,"site_quantile":0.1,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g195c42c9be8a | {"genes":{"class_position":"protect"}} |
| g19826772df59 | {"fine":{"band_premium":[5,8]},"genes":{"bid":"steps","capped_leader":"pass","class_position":"catch_up","connection_read":"connected","edge_passed_lots":"on","edge_quiet_close":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"medium","offer":"premium","parallel":"live_only","second_cap":"low","second_cutoff":"strict","sites":"one"}} |
| g1a40f9b7b2f8 | {"genes":{"route":"spread"}} |
| g1c92e5b32601 | {"genes":{"blocked":"wait","contract_split":"likely_release","edge_coast":"on","edge_first_till":"on","edge_growth_term":"on","edge_headroom":"on","edge_local_receipts":"on","edge_refund_float":"on","edge_sister_quote":"on","edge_spare_drill":"on","empty_step":"harvest","free_share":"medium","horizon":"infer","id_gap":"priority","lines":"rolling","miss":"wait","movement":"pulse","neighbor_read":"stocked","offer":"list","prepay":"medium","price":"premium","start":"first","tail":"sell_down","term":"first_delivery","trade_model":"blind_opus","volume":"low"}} |
| g1cf4b3db9f24 | {"fine":{"band_premium":[4,8]},"genes":{"auction_model":"blind_opus","class_position":"already_dnq","edge_passed_lots":"on","edge_quiet_close":"on","edge_supply_frontier":"on","edge_wallet_option":"on","first_cap":"low","insurance":"off","lots":"early","offer":"premium","parallel":"fallback","second_cap":"high","second_cutoff":"selective","sites":"two","value":"none"}} |
| g1d305d336a55 | {"genes":{"first_cap":"high"}} |
| g1f0d5b3c1a33 | {"genes":{"bid":"steps","blocked":"queue","capped_leader":"pass","class_position":"catch_up","connection_read":"connected","drill_read":"public_links","edge_coast":"on","edge_first_till":"on","edge_growth_term":"on","edge_passed_lots":"on","edge_price_impact":"on","edge_quiet_close":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_twin_bid":"on","edge_wallet_option":"on","empty_step":"harvest","first_cap":"medium","id_gap":"priority","lines":"overlap","miss":"wait","movement":"saw","neighbor_read":"receipts","offer":"list","parallel":"live_only","plateau":"on","prepay":"medium","price":"clear","rating":"first50","reserve":"low","second_cap":"low","second_cutoff":"strict","sites":"one","start":"first","term":"first_delivery","trade_model":"reference","volume":"low"}} |
| g200099594a54 | {"genes":{"blocked":"queue","drill_read":"public_links","edge_first_till":"on","edge_growth_term":"on","edge_refund_float":"on","edge_release_wave":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","prepay":"medium","reserve":"low","second_cutoff":"strict","start":"first","tail":"ordinary","term":"first_delivery","trade_model":"reference","volume":"low"}} |
| g204aa9c0812d | {"fine":{"bid_guard_ms":100,"first_cap":0.33,"second_cap":0.31,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g21afd4a5c796 | {"fine":{"bid_guard_ms":450,"first_cap":0.19,"second_cap":0.51,"site_quantile":0.8,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g21cd805732ec | {"genes":{"edge_coast":"on","edge_price_impact":"on","edge_sister_quote":"on","empty_step":"harvest","movement":"saw","neighbor_read":"receipts","offer":"premium","plateau":"on","price":"clear","rating":"first50"}} |
| g222e8d71363c | {"fine":{"bid_guard_ms":450,"first_cap":0.16,"second_cap":0.22,"site_quantile":0.0,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g223432eee6af | {"genes":{"bid":"clock"}} |
| g22a89b026c89 | {"fine":{"bid_guard_ms":700,"first_cap":0.95,"second_cap":0.52,"site_quantile":0.6,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g232b1170f435 | {"fine":{"bid_guard_ms":100,"first_cap":0.06,"second_cap":0.84,"site_quantile":0.9,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g23c7bb25da6a | {"fine":{"bid_guard_ms":450,"first_cap":0.7915,"second_cap":0.85,"site_quantile":0.1,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g241800c2d306 | {"genes":{"start":"first"}} |
| g248b933ebac4 | {"genes":{"free_share":"low"}} |
| g24fd1ca961d2 | {"fine":{"band_premium":[6,8]},"genes":{"edge_first_till":"on","edge_runway":"on","offer":"premium","prepay":"high","term":"longest"}} |
| g2551e7e30dfc | {"fine":{"bid_guard_ms":100,"first_cap":0.47,"second_cap":0.11,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g255e3c4fa35a | {"genes":{"auction_model":"blind_astra"}} |
| g259a54fec7a3 | {"fine":{"bid_guard_ms":150,"first_cap":0.71,"second_cap":0.2,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"steps","edge_coast":"on","edge_price_impact":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"short","movement":"saw","neighbor_read":"receipts","plateau":"on","price":"clear","rating":"first50","tail":"ordinary"},"rules":[{"key":"second_cutoff","option":"strict","threshold":0.223,"when":"closing_cash_share"}]} |
| g259bdcf2b438 | {"fine":{"bid_guard_ms":700,"first_cap":0.47,"second_cap":0.44,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g2693b6d44a83 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g273209dee1b4 | {"genes":{"first_cap":"low"}} |
| g286bd34106f5 | {"fine":{"bid_guard_ms":100,"first_cap":0.56,"second_cap":0.96,"site_quantile":0.4,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g28f4f8b0b2a0 | {"genes":{"edge_rating_upside":"on"}} |
| g28ff0ac8eb05 | {"genes":{"edge_priority_ladder":"on"}} |
| g2ae455089296 | {"fine":{"bid_guard_ms":150,"first_cap":0.17,"second_cap":0.39,"site_quantile":0.2,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g2b517deaf5e8 | {"genes":{"bid":"steps"}} |
| g2b9ab587d370 | {"genes":{"bid":"steps","blocked":"queue","capped_leader":"pass","class_position":"catch_up","connection_read":"connected","drill_read":"public_links","edge_passed_lots":"on","edge_price_impact":"on","edge_quiet_close":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"medium","horizon":"long","id_gap":"priority","lines":"overlap","miss":"wait","movement":"saw","parallel":"live_only","price":"undercut","rating":"none","reserve":"low","second_cap":"low","second_cutoff":"strict","sites":"one","trade_model":"reference","volume":"low"}} |
| g2d86f72b5baf | {"genes":{"capped_leader":"pass"}} |
| g2df5d38129d3 | {"fine":{"bid_guard_ms":250,"first_cap":0.14,"second_cap":0.89,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g2e12b5e3964a | {"fine":{"bid_guard_ms":450,"first_cap":0.85,"second_cap":0.84,"site_quantile":0.1,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g2f8dd98048b7 | {"fine":{"bid_guard_ms":150,"first_cap":0.69,"second_cap":0.14,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g3156d50734a1 | {"fine":{"band_premium":[5,8]},"genes":{"blocked":"wait","contract_split":"likely_release","edge_refund_float":"on","edge_spare_drill":"on","free_share":"medium","id_gap":"priority","lines":"rolling","miss":"wait","offer":"premium","trade_model":"blind_opus","volume":"low"}} |
| g3192232c58b1 | {"fine":{"band_premium":[6,8]},"genes":{"edge_coast":"on","edge_price_impact":"on","edge_sister_quote":"on","empty_step":"harvest","movement":"saw","neighbor_read":"receipts","offer":"premium","plateau":"on","price":"clear","rating":"first50"}} |
| g3250fd2385ab | {"fine":{"bid_guard_ms":100,"first_cap":0.35,"second_cap":0.42,"site_quantile":0.1,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g32caa22b5b6d | {"fine":{"bid_guard_ms":700,"first_cap":0.48,"second_cap":0.61,"site_quantile":0.1,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g32ced2026c21 | {"fine":{"bid_guard_ms":250,"first_cap":0.72,"second_cap":0.65,"site_quantile":1.0,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g36a0fea3d7b9 | {"fine":{"band_premium":[4,8]},"genes":{"blocked":"wait","contract_split":"likely_release","edge_refund_float":"on","edge_spare_drill":"on","free_share":"medium","id_gap":"priority","lines":"rolling","miss":"wait","offer":"premium","trade_model":"blind_opus","volume":"low"}} |
| g36e50a12d70a | {"fine":{"bid_guard_ms":250,"first_cap":0.13,"second_cap":0.72,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g37336acaac04 | {"fine":{"band_premium":[7,8]},"genes":{"auction_model":"blind_opus","class_position":"already_dnq","edge_passed_lots":"on","edge_quiet_close":"on","edge_supply_frontier":"on","edge_wallet_option":"on","first_cap":"low","insurance":"off","lots":"early","offer":"premium","parallel":"fallback","second_cap":"high","second_cutoff":"selective","sites":"two","value":"none"}} |
| g37f7ce16bf18 | {"fine":{"bid_guard_ms":700,"first_cap":0.73,"second_cap":0.82,"site_quantile":0.1,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g38566630791c | {"fine":{"bid_guard_ms":100,"first_cap":0.49,"second_cap":0.0145,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g3b36a454b385 | {"fine":{"bid_guard_ms":150,"first_cap":0.71,"second_cap":0.2,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"steps","edge_coast":"on","edge_price_impact":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"short","movement":"saw","neighbor_read":"receipts","plateau":"on","price":"clear","rating":"first50","second_cap":"high","tail":"ordinary"}} |
| g3b44c5736d98 | {"genes":{"second_cutoff":"selective"}} |
| g3be3603d1c1f | {"genes":{"blocked":"queue","drill_read":"public_links","edge_coast":"on","edge_price_impact":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","empty_step":"harvest","id_gap":"priority","lines":"overlap","miss":"wait","movement":"saw","neighbor_read":"receipts","plateau":"on","price":"clear","rating":"first50","reserve":"low","second_cap":"high","trade_model":"reference","volume":"low"}} |
| g3c0e3332a647 | {"fine":{"bid_guard_ms":100,"first_cap":0.55,"second_cap":0.79,"site_quantile":0.2,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g3c40e5d1e897 | {"fine":{"bid_guard_ms":700,"first_cap":0.46,"second_cap":0.27,"site_quantile":1.0,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g3d905bfb41e2 | {"fine":{"bid_guard_ms":700,"first_cap":0.13,"second_cap":0.74,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","edge_coast":"on","edge_headroom":"on","edge_local_receipts":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","movement":"pulse","neighbor_read":"stocked","price":"premium","tail":"sell_down"}} |
| g3da6c2f601cd | {"fine":{"bid_guard_ms":250,"first_cap":0.0,"second_cap":0.53,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g3ddefb906578 | {"fine":{"bid_guard_ms":250,"first_cap":0.56,"second_cap":0.0125,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"steps","edge_coast":"on","edge_price_impact":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"long","movement":"saw","neighbor_read":"receipts","offer":"premium","plateau":"on","price":"clear","rating":"first50"}} |
| g3e2269316d4f | {"fine":{"bid_guard_ms":100,"first_cap":0.63,"second_cap":0.13,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g3e5ac0147c38 | {"fine":{"bid_guard_ms":100,"first_cap":0.04,"second_cap":0.58,"site_quantile":0.9,"twin_discount":0.5},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g3e7b98b2bec4 | {"genes":{"edge_runway":"on"}} |
| g41cd24a2cb55 | {"fine":{"bid_guard_ms":150,"first_cap":0.75,"second_cap":0.15,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g42a5744d9f03 | {"fine":{"bid_guard_ms":150,"first_cap":0.49,"second_cap":0.78,"site_quantile":0.3,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g439b151c80f6 | {"fine":{"bid_guard_ms":700,"first_cap":0.13,"second_cap":0.74,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g45450ebd25e1 | {"genes":{"offer":"plus_one"}} |
| g45cce1bfc7b2 | {"fine":{"bid_guard_ms":700,"first_cap":0.1,"second_cap":0.21,"site_quantile":0.1,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g46b1c9f55125 | {"genes":{"edge_spare_drill":"on"}} |
| g49415e054e50 | {"fine":{"bid_guard_ms":100,"first_cap":0.7,"second_cap":0.31,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g494d227c9566 | {"fine":{"bid_guard_ms":100,"first_cap":0.53,"second_cap":0.45,"site_quantile":0.0,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g4974134c0609 | {"genes":{"lines":"overlap"}} |
| g4b3dd6907461 | {"fine":{"band_premium":[6,8]},"genes":{"auction_model":"blind_opus","class_position":"already_dnq","edge_passed_lots":"on","edge_quiet_close":"on","edge_supply_frontier":"on","edge_wallet_option":"on","first_cap":"low","insurance":"off","lots":"early","offer":"premium","parallel":"fallback","second_cap":"high","second_cutoff":"selective","sites":"two","value":"none"}} |
| g4c7f4e9f55d9 | {"fine":{"band_premium":[5,8]},"genes":{"auction_model":"blind_opus","class_position":"already_dnq","edge_passed_lots":"on","edge_quiet_close":"on","edge_supply_frontier":"on","edge_wallet_option":"on","first_cap":"low","insurance":"off","lots":"early","offer":"premium","parallel":"fallback","second_cap":"high","second_cutoff":"selective","sites":"two","value":"none"}} |
| g4ce837a7a06e | {"fine":{"bid_guard_ms":450,"first_cap":0.6,"second_cap":0.79,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g4d158a2dfebc | {"genes":{"blocked":"queue","drill_read":"public_links","edge_first_till":"on","edge_growth_term":"on","edge_refund_float":"on","edge_release_wave":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","prepay":"medium","reserve":"low","start":"first","tail":"ordinary","term":"first_delivery","trade_model":"reference","volume":"low"}} |
| g4d55404ad6da | {"fine":{"band_premium":[6,8]},"genes":{"offer":"premium","prepay":"medium","start":"delayed"}} |
| g4e884445f747 | {"genes":{"tail":"payback"}} |
| g4eb955e199ae | {"fine":{"bid_guard_ms":700,"first_cap":0.08,"second_cap":0.88,"site_quantile":0.8,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g4f10f2ea7b1c | {"genes":{"bid":"steps","blocked":"wait","capped_leader":"pass","class_position":"catch_up","connection_read":"connected","contract_split":"likely_release","edge_coast":"on","edge_headroom":"on","edge_local_receipts":"on","edge_passed_lots":"on","edge_quiet_close":"on","edge_refund_float":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","edge_wallet_option":"on","empty_step":"harvest","first_cap":"medium","free_share":"medium","horizon":"infer","id_gap":"priority","lines":"rolling","miss":"wait","movement":"pulse","neighbor_read":"stocked","offer":"premium","parallel":"live_only","prepay":"medium","price":"premium","second_cap":"low","second_cutoff":"strict","sites":"one","start":"delayed","tail":"sell_down","trade_model":"blind_opus","volume":"low"}} |
| g4f1fbdd480dc | {"fine":{"bid_guard_ms":250,"first_cap":0.38,"second_cap":0.93,"site_quantile":0.7,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g4f394a091822 | {"fine":{"bid_guard_ms":450,"first_cap":0.89,"second_cap":0.51,"site_quantile":0.7,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g4f64ef39cc0e | {"genes":{"start":"delayed"}} |
| g4f8532add8e4 | {"genes":{"volume":"low"}} |
| g51b6e790575f | {"genes":{"blocked":"queue","drill_read":"public_links","edge_first_till":"on","edge_growth_term":"on","edge_refund_float":"on","edge_release_wave":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","prepay":"medium","reserve":"low","start":"first","tail":"ordinary","term":"first_delivery","trade_model":"reference","volume":"low"},"rules":[{"key":"second_cutoff","option":"strict","threshold":0.223,"when":"closing_cash_share"}]} |
| g5210748b659c | {"fine":{"bid_guard_ms":700,"first_cap":0.73,"second_cap":0.46,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g55f459033a05 | {"genes":{"insurance":"early"}} |
| g5621b9e326d6 | {"genes":{"movement":"slide"}} |
| g569c344fd250 | {"fine":{"bid_guard_ms":700,"first_cap":0.65,"second_cap":0.47,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"steps","edge_price_impact":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"infer","movement":"saw","offer":"premium","price":"undercut","rating":"none","tail":"sell_down"}} |
| g572fa7596b28 | {"genes":{"bid":"open_cap"}} |
| g57837596eab6 | {"genes":{"horizon":"infer","offer":"premium","tail":"sell_down"}} |
| g581295fa8529 | {"fine":{"bid_guard_ms":150,"first_cap":0.37,"second_cap":0.76,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g583422b42d64 | {"genes":{"horizon":"long","offer":"premium"}} |
| g5868f723e544 | {"fine":{"bid_guard_ms":250,"first_cap":0.22,"second_cap":0.7375,"site_quantile":0.7,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g592ac35cd40d | {"fine":{"band_premium":[5,8]},"genes":{"horizon":"long","offer":"premium"}} |
| g5934c37c8c3b | {"genes":{"miss":"wait"}} |
| g59afb1dedeec | {"fine":{"bid_guard_ms":450,"first_cap":0.53,"second_cap":0.89,"site_quantile":0.4,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g5ac3532bb208 | {"genes":{"blocked":"queue","drill_read":"public_links","edge_coast":"on","edge_price_impact":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","empty_step":"harvest","id_gap":"priority","lines":"overlap","miss":"wait","movement":"saw","neighbor_read":"receipts","plateau":"on","price":"clear","rating":"first50","reserve":"low","trade_model":"reference","volume":"low"}} |
| g5bad40b9d227 | {"fine":{"bid_guard_ms":150,"first_cap":0.67,"second_cap":0.81,"site_quantile":0.2,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g5e8b6a337bef | {"genes":{"edge_first_till":"on"}} |
| g5ea8d43b4ce1 | {"fine":{"bid_guard_ms":250,"first_cap":0.26,"second_cap":0.91,"site_quantile":0.7,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g5ebb26e7b070 | {"fine":{"bid_guard_ms":250,"first_cap":1.0,"second_cap":0.36,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g5ef9181c5bc0 | {"genes":{"edge_headroom":"on"}} |
| g5f142ea04560 | {"fine":{"bid_guard_ms":700,"first_cap":0.97,"second_cap":0.86,"site_quantile":1.0,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g5f5156c4a76d | {"fine":{"bid_guard_ms":150,"first_cap":0.71,"second_cap":0.2,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"steps","blocked":"wait","contract_split":"likely_release","edge_refund_float":"on","edge_spare_drill":"on","edge_twin_bid":"on","free_share":"medium","horizon":"long","id_gap":"priority","lines":"rolling","miss":"wait","offer":"premium","trade_model":"blind_opus","volume":"low"}} |
| g6067fdb8b6d5 | {"fine":{"bid_guard_ms":100,"first_cap":0.06,"second_cap":0.54,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g617aca18b63a | {"fine":{"band_premium":[5,8]},"genes":{"horizon":"infer","offer":"premium","tail":"sell_down"}} |
| g62747c8d087e | {"fine":{"bid_guard_ms":150,"first_cap":0.22,"second_cap":0.23,"site_quantile":0.1,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g62dbfe2cb88c | {"fine":{"bid_guard_ms":250,"first_cap":0.87,"second_cap":0.17,"site_quantile":0.3,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g634742b70818 | {"fine":{"bid_guard_ms":700,"first_cap":0.8,"second_cap":1.0,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g63b2c1344e3c | {"genes":{"edge_growth_term":"on"}} |
| g655b74d37c8f | {"genes":{"term":"middle"}} |
| g65cf68ae52c9 | {"fine":{"bid_guard_ms":100,"first_cap":0.92,"second_cap":0.01,"site_quantile":0.2,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g6623ca93881b | {"fine":{"bid_guard_ms":700,"first_cap":0.65,"second_cap":0.43,"site_quantile":0.2,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g6a1b15ab06a9 | {"fine":{"bid_guard_ms":700,"first_cap":0.42,"second_cap":0.0165,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","blocked":"queue","drill_read":"public_links","edge_coast":"on","edge_price_impact":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","lines":"overlap","miss":"wait","movement":"saw","neighbor_read":"receipts","offer":"premium","plateau":"on","price":"clear","rating":"first50","reserve":"low","tail":"sell_down","trade_model":"reference","volume":"low"}} |
| g6acca60b2dd6 | {"fine":{"band_premium":[7,8]},"genes":{"auction_model":"blind_sol","bid":"late","capped_leader":"project_parallel","class_position":"already_dnq","connection_read":"connected","edge_passed_lots":"on","edge_quiet_close":"on","edge_supply_frontier":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"high","insurance":"early","lots":"surplus","offer":"premium","parallel":"fallback","second_cap":"medium","second_cutoff":"strict","value":"share"}} |
| g6bb80bfa8395 | {"genes":{"movement":"end_dump"}} |
| g6c33b5a33e7f | {"genes":{"horizon":"long"}} |
| g6c82fa813cab | {"fine":{"bid_guard_ms":700,"first_cap":0.7955,"second_cap":0.04,"site_quantile":0.3,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g6d4c97268581 | {"genes":{"horizon":"short","offer":"premium","tail":"ordinary"}} |
| g6db721ef334d | {"fine":{"bid_guard_ms":250,"first_cap":0.59,"second_cap":0.46,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g6f6608ff9b17 | {"fine":{"bid_guard_ms":100,"first_cap":0.98,"second_cap":0.02,"site_quantile":0.1,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g6fd547d550a3 | {"genes":{"contract_split":"release"}} |
| g701147c87ce2 | {"genes":{"sites":"cheap_second"}} |
| g709336b87295 | {"fine":{"bid_guard_ms":250,"first_cap":0.11,"second_cap":0.38,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g725bba589bb3 | {"genes":{"class_position":"catch_up"}} |
| g73079dcdfbbe | {"fine":{"band_premium":[6,8]},"genes":{"bid":"steps","capped_leader":"pass","class_position":"catch_up","connection_read":"connected","edge_passed_lots":"on","edge_quiet_close":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"medium","offer":"premium","parallel":"live_only","second_cap":"low","second_cutoff":"strict","sites":"one"}} |
| g747c8dd400ea | {"fine":{"bid_guard_ms":250,"first_cap":0.37,"second_cap":0.83,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g749b777b6545 | {"genes":{"trade_model":"reference"}} |
| g74e63f85a972 | {"genes":{"edge_first_till":"on","edge_runway":"on","prepay":"high","term":"longest"}} |
| g756c6ba5d6df | {"genes":{"edge_wallet_option":"on"}} |
| g76c6ccdd8d94 | {"fine":{"band_premium":[7,8]},"genes":{"offer":"premium","prepay":"medium","start":"delayed"}} |
| g76e8792d34f2 | {"fine":{"bid_guard_ms":100,"first_cap":0.44,"second_cap":0.73,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g77c94ccd7502 | {"fine":{"bid_guard_ms":450,"first_cap":0.79,"second_cap":0.83,"site_quantile":0.0,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g77e24f66469d | {"fine":{"band_premium":[7,8]},"genes":{"horizon":"short","offer":"premium","tail":"ordinary"}} |
| g77e2a7f76149 | {"fine":{"bid_guard_ms":150,"first_cap":0.62,"second_cap":0.97,"site_quantile":0.3,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g78c2c4170c06 | {"genes":{"auction_model":"blind_sol","bid":"late","blocked":"queue","capped_leader":"project_parallel","class_position":"already_dnq","connection_read":"connected","drill_read":"public_links","edge_passed_lots":"on","edge_quiet_close":"on","edge_refund_float":"on","edge_release_wave":"on","edge_supply_frontier":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"high","id_gap":"priority","insurance":"early","lines":"overlap","lots":"surplus","miss":"wait","offer":"premium","parallel":"fallback","reserve":"low","second_cap":"medium","second_cutoff":"strict","trade_model":"reference","value":"share","volume":"low"}} |
| g78f5a25f48c4 | {"fine":{"bid_guard_ms":700,"first_cap":0.01,"second_cap":0.7,"site_quantile":0.7,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g7b1a903b3936 | {"genes":{"cover":"high"}} |
| g7bbd18077bb9 | {"fine":{"bid_guard_ms":250,"first_cap":0.71,"second_cap":0.48,"site_quantile":0.8,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g7bdb83750ef9 | {"fine":{"bid_guard_ms":150,"first_cap":0.71,"second_cap":0.2,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"steps","edge_coast":"on","edge_price_impact":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"short","movement":"saw","neighbor_read":"receipts","plateau":"on","price":"clear","rating":"first50","second_cutoff":"strict","tail":"ordinary"}} |
| g7d093358898e | {"genes":{"miss":"expiry"}} |
| g7d0f67f4ef6d | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.7355,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g7d7cb38c57c1 | {"fine":{"bid_guard_ms":450,"first_cap":0.96,"second_cap":0.69,"site_quantile":0.8,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g7dc45ecc8ded | {"fine":{"bid_guard_ms":150,"first_cap":0.71,"second_cap":0.2,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"steps","edge_coast":"on","edge_first_till":"on","edge_headroom":"on","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","movement":"pulse","neighbor_read":"stocked","prepay":"high","price":"premium","term":"longest"}} |
| g7e0623967523 | {"genes":{"edge_coast":"on","edge_headroom":"on","edge_local_receipts":"on","edge_sister_quote":"on","empty_step":"harvest","movement":"pulse","neighbor_read":"stocked","offer":"premium","price":"premium"}} |
| g7e27f8d7c7a2 | {"fine":{"band_premium":[7,8]},"genes":{"edge_price_impact":"on","edge_sister_quote":"on","movement":"saw","offer":"premium","price":"undercut","rating":"none"}} |
| g80c7192819b8 | {"fine":{"bid_guard_ms":450,"first_cap":0.51,"second_cap":0.63,"site_quantile":0.4,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g8209b1aa0192 | {"genes":{"reserve":"medium"}} |
| g83c0d6691187 | {"fine":{"bid_guard_ms":100,"first_cap":0.46,"second_cap":0.99,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g848ea671cbba | {"genes":{"price":"clear"}} |
| g849d2d4e3aed | {"fine":{"bid_guard_ms":700,"first_cap":0.66,"second_cap":0.64,"site_quantile":0.0,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g859d73026894 | {"fine":{"band_premium":[5,8]},"genes":{"offer":"premium","prepay":"medium","start":"delayed"}} |
| g85d7974534be | {"fine":{"bid_guard_ms":700,"first_cap":0.76,"second_cap":0.32,"site_quantile":0.7,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g8615a2bf1353 | {"genes":{"neighbor_read":"stocked"}} |
| g8731cbae3c4b | {"genes":{"prepay":"medium"}} |
| g8774a87d9ad6 | {"fine":{"bid_guard_ms":150,"first_cap":0.55,"second_cap":0.5075,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g880cefaca19a | {"genes":{"parallel":"fallback"}} |
| g886a029ec202 | {"genes":{"movement":"pulse"}} |
| g88770280faf2 | {"fine":{"bid_guard_ms":450,"first_cap":0.5,"second_cap":0.95,"site_quantile":0.5,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g891d8220e5ac | {"fine":{"band_premium":[5,8]},"genes":{"edge_first_till":"on","edge_runway":"on","offer":"premium","prepay":"high","term":"longest"}} |
| g8a4c3f94974d | {"fine":{"bid_guard_ms":100,"first_cap":0.88,"second_cap":0.34,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g8b6d70546810 | {"genes":{"free_share":"high"}} |
| g8c7e25dc72a0 | {"fine":{"bid_guard_ms":250,"first_cap":0.1925,"second_cap":0.52,"site_quantile":0.0,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g8d026e908682 | {"fine":{"bid_guard_ms":450,"first_cap":0.11,"second_cap":0.48,"site_quantile":0.8,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| g8e1304176320 | {"fine":{"bid_guard_ms":100,"first_cap":0.27,"second_cap":0.07,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"jump","blocked":"queue","drill_read":"public_links","edge_first_till":"on","edge_price_impact":"on","edge_refund_float":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","movement":"saw","prepay":"high","price":"undercut","rating":"none","reserve":"low","tail":"ordinary","term":"longest","trade_model":"reference","volume":"low"}} |
| g8ea8f5be35c8 | {"fine":{"bid_guard_ms":700,"first_cap":0.65,"second_cap":0.47,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g8f50dc4be999 | {"genes":{"edge_price_impact":"on","edge_sister_quote":"on","movement":"saw","offer":"premium","price":"undercut","rating":"none"}} |
| g8f97f00d96d7 | {"fine":{"bid_guard_ms":150,"first_cap":0.38,"second_cap":0.96,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g8fa2c3a584fa | {"fine":{"bid_guard_ms":150,"first_cap":0.58,"second_cap":0.29,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g8fcfa3ee1baf | {"fine":{"bid_guard_ms":150,"first_cap":0.64,"second_cap":0.3,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g90918ff5630a | {"fine":{"band_premium":[7,8]},"genes":{"edge_coast":"on","edge_price_impact":"on","edge_sister_quote":"on","empty_step":"harvest","movement":"saw","neighbor_read":"receipts","offer":"premium","plateau":"on","price":"clear","rating":"first50"}} |
| g9172f832cb1f | {"genes":{"second_cap":"high"}} |
| g91d57514ac7e | {"fine":{"bid_guard_ms":100,"first_cap":0.27,"second_cap":0.07,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"jump","blocked":"queue","drill_read":"public_links","edge_coast":"on","edge_first_till":"on","edge_price_impact":"on","edge_refund_float":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","lines":"overlap","miss":"wait","movement":"saw","neighbor_read":"receipts","plateau":"on","prepay":"high","price":"clear","rating":"first50","reserve":"low","tail":"sell_down","term":"longest","trade_model":"reference","volume":"low"}} |
| g927fa6d620c0 | {"genes":{"insurance":"off"}} |
| g93474726b931 | {"genes":{"lots":"early"}} |
| g934922d7c586 | {"fine":{"bid_guard_ms":700,"first_cap":0.58,"second_cap":0.53,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g94cba422b90d | {"genes":{"offer":"premium","prepay":"medium","start":"delayed"}} |
| g94fce85cca67 | {"genes":{"blocked":"queue","drill_read":"public_links","edge_first_till":"on","edge_growth_term":"on","edge_refund_float":"on","edge_release_wave":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","prepay":"medium","reserve":"low","start":"first","tail":"ordinary","term":"first_delivery","trade_model":"reference","volume":"low"},"rules":[{"key":"second_cap","option":"high","threshold":0.223,"when":"closing_cash_share"}]} |
| g957b6ab2fcf7 | {"fine":{"bid_guard_ms":250,"first_cap":0.04,"second_cap":0.2,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g95be80780fbf | {"fine":{"bid_guard_ms":150,"first_cap":0.33,"second_cap":0.08,"site_quantile":0.8,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g95d662c298bf | {"fine":{"bid_guard_ms":250,"first_cap":0.56,"second_cap":0.0125,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"steps","blocked":"wait","contract_split":"likely_release","edge_first_till":"on","edge_growth_term":"on","edge_refund_float":"on","edge_spare_drill":"on","edge_twin_bid":"on","free_share":"medium","id_gap":"priority","lines":"rolling","miss":"wait","offer":"list","prepay":"medium","start":"first","term":"first_delivery","trade_model":"blind_opus","volume":"low"}} |
| g98299d7ee047 | {"fine":{"bid_guard_ms":450,"first_cap":0.17,"second_cap":0.25,"site_quantile":0.8,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g995ff1c6e8e3 | {"genes":{"drill_read":"queue_depth"}} |
| g996486081cc8 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.57,"site_quantile":0.3,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| g99a47c960b35 | {"genes":{"price":"premium"}} |
| g9a0587c613c4 | {"fine":{"bid_guard_ms":150,"first_cap":0.32,"second_cap":0.92,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| g9a0e41c8f10c | {"fine":{"bid_guard_ms":150,"first_cap":0.67,"second_cap":0.69,"site_quantile":0.2,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| g9cb83a10289b | {"fine":{"bid_guard_ms":250,"first_cap":0.56,"second_cap":0.0125,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"steps","edge_coast":"on","edge_headroom":"on","edge_local_receipts":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"short","movement":"pulse","neighbor_read":"stocked","offer":"premium","prepay":"medium","price":"premium","start":"delayed","tail":"ordinary"}} |
| g9f149ba4c296 | {"genes":{"auction_model":"blind_sol","bid":"late","blocked":"queue","capped_leader":"project_parallel","class_position":"already_dnq","connection_read":"connected","drill_read":"public_links","edge_coast":"on","edge_passed_lots":"on","edge_price_impact":"on","edge_quiet_close":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_supply_frontier":"on","edge_twin_bid":"on","edge_wallet_option":"on","empty_step":"harvest","first_cap":"high","horizon":"long","id_gap":"priority","insurance":"early","lines":"overlap","lots":"surplus","miss":"wait","movement":"saw","neighbor_read":"receipts","offer":"premium","parallel":"fallback","plateau":"on","prepay":"medium","price":"clear","rating":"first50","reserve":"low","second_cap":"medium","second_cutoff":"strict","start":"delayed","trade_model":"reference","value":"share","volume":"low"}} |
| ga02a7191cac2 | {"fine":{"bid_guard_ms":250,"first_cap":0.1,"second_cap":0.35,"site_quantile":0.9,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| ga10d9c375e54 | {"fine":{"bid_guard_ms":700,"first_cap":0.42,"second_cap":0.0165,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","blocked":"queue","drill_read":"public_links","edge_price_impact":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","movement":"saw","offer":"premium","price":"undercut","rating":"none","reserve":"low","tail":"ordinary","trade_model":"reference","volume":"low"}} |
| ga1b2676a876f | {"fine":{"bid_guard_ms":700,"first_cap":0.28,"second_cap":0.24,"site_quantile":0.0,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| ga20732c127df | {"genes":{"bid":"jump"}} |
| ga2447e52dc93 | {"fine":{"bid_guard_ms":150,"first_cap":0.78,"second_cap":0.1,"site_quantile":0.1,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| ga2a172f54a7c | {"fine":{"bid_guard_ms":450,"first_cap":0.25,"second_cap":0.74,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| ga31545ec957a | {"fine":{"bid_guard_ms":100,"first_cap":0.31,"second_cap":0.75,"site_quantile":0.4,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| ga3488549c115 | {"fine":{"band_premium":[5,8]},"genes":{"auction_model":"blind_sol","bid":"late","capped_leader":"project_parallel","class_position":"already_dnq","connection_read":"connected","edge_passed_lots":"on","edge_quiet_close":"on","edge_supply_frontier":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"high","insurance":"early","lots":"surplus","offer":"premium","parallel":"fallback","second_cap":"medium","second_cutoff":"strict","value":"share"}} |
| ga3a35087cbf3 | {"fine":{"bid_guard_ms":250,"first_cap":0.1985,"second_cap":0.32,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| ga5d2bf7e7b18 | {"fine":{"bid_guard_ms":450,"first_cap":0.44,"second_cap":0.94,"site_quantile":0.6,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| ga77430b539b8 | {"fine":{"bid_guard_ms":250,"first_cap":0.14,"second_cap":0.89,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"steps","edge_coast":"on","edge_first_till":"on","edge_growth_term":"on","edge_price_impact":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"short","movement":"saw","neighbor_read":"receipts","offer":"list","plateau":"on","prepay":"medium","price":"clear","rating":"first50","start":"first","tail":"ordinary","term":"first_delivery"}} |
| ga8365ca4e4c3 | {"genes":{"blocked":"queue"}} |
| ga8761adbf3ed | {"fine":{"band_premium":[6,8]},"genes":{"horizon":"short","offer":"premium","tail":"ordinary"}} |
| ga955c96a6e2f | {"fine":{"bid_guard_ms":150,"first_cap":0.77,"second_cap":0.49,"site_quantile":0.9,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| ga9a62f251112 | {"fine":{"bid_guard_ms":100,"first_cap":0.83,"second_cap":0.5,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| gac0252d0e4f4 | {"fine":{"bid_guard_ms":150,"first_cap":0.34,"second_cap":0.25,"site_quantile":1.0,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| gac7295075a29 | {"fine":{"bid_guard_ms":700,"first_cap":0.91,"second_cap":0.78,"site_quantile":0.0,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| gacc63c95f8b3 | {"fine":{"bid_guard_ms":150,"first_cap":1.0,"second_cap":0.94,"site_quantile":1.0,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| gadd5b16268c0 | {"fine":{"bid_guard_ms":700,"first_cap":0.13,"second_cap":0.74,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","edge_coast":"on","edge_price_impact":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","movement":"saw","neighbor_read":"receipts","offer":"premium","plateau":"on","prepay":"medium","price":"clear","rating":"first50","start":"delayed"}} |
| gae089f552ace | {"fine":{"band_premium":[0,8]},"genes":{"horizon":"long","offer":"premium"}} |
| gb0a1e38f4aaf | {"genes":{"volume":"medium"}} |
| gb11d613bac57 | {"genes":{"empty_step":"harvest"}} |
| gb1a428d9a32f | {"genes":{"lots":"surplus"}} |
| gb26de4b2df62 | {"genes":{"blocked":"queue","drill_read":"public_links","edge_first_till":"on","edge_growth_term":"on","edge_refund_float":"on","edge_release_wave":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","prepay":"medium","reserve":"low","second_cap":"high","start":"first","tail":"ordinary","term":"first_delivery","trade_model":"reference","volume":"low"}} |
| gb28ded83af7a | {"fine":{"bid_guard_ms":100,"first_cap":0.1905,"second_cap":0.42,"site_quantile":1.0,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| gb5caf77f5822 | {"genes":{"auction_model":"blind_sol","bid":"late","blocked":"queue","capped_leader":"project_parallel","class_position":"already_dnq","connection_read":"connected","drill_read":"public_links","edge_first_till":"on","edge_growth_term":"on","edge_passed_lots":"on","edge_price_impact":"on","edge_quiet_close":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_supply_frontier":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"high","horizon":"infer","id_gap":"priority","insurance":"early","lines":"overlap","lots":"surplus","miss":"wait","movement":"saw","offer":"list","parallel":"fallback","prepay":"medium","price":"undercut","rating":"none","reserve":"low","second_cap":"medium","second_cutoff":"strict","start":"first","tail":"sell_down","term":"first_delivery","trade_model":"reference","value":"share","volume":"low"}} |
| gb630814dadcb | {"fine":{"band_premium":[7,8]},"genes":{"edge_first_till":"on","edge_runway":"on","offer":"premium","prepay":"high","term":"longest"}} |
| gb6bb47ccedc0 | {"genes":{"blocked":"queue","drill_read":"public_links","edge_coast":"on","edge_price_impact":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","empty_step":"harvest","id_gap":"priority","lines":"overlap","miss":"wait","movement":"saw","neighbor_read":"receipts","plateau":"on","price":"clear","rating":"first50","reserve":"low","trade_model":"reference","volume":"low"},"rules":[{"key":"second_cap","option":"high","threshold":0.223,"when":"closing_cash_share"}]} |
| gb6facfa66646 | {"fine":{"bid_guard_ms":250,"first_cap":0.26,"second_cap":0.41,"site_quantile":0.7,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| gb731838f6d70 | {"genes":{"neighbor_read":"receipts"}} |
| gb793c14c6bf8 | {"fine":{"bid_guard_ms":700,"first_cap":0.23,"second_cap":0.4,"site_quantile":0.1,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| gb7d7d223046d | {"genes":{"reserve":"low"}} |
| gb7d96ee08129 | {"fine":{"band_premium":[4,8]},"genes":{"auction_model":"blind_sol","bid":"late","capped_leader":"project_parallel","class_position":"already_dnq","connection_read":"connected","edge_passed_lots":"on","edge_quiet_close":"on","edge_supply_frontier":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"high","insurance":"early","lots":"surplus","offer":"premium","parallel":"fallback","second_cap":"medium","second_cutoff":"strict","value":"share"}} |
| gb7fc744f8a8b | {"fine":{"bid_guard_ms":150,"first_cap":0.9,"second_cap":0.68,"site_quantile":0.9,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| gb846dd150b69 | {"fine":{"bid_guard_ms":250,"first_cap":0.19,"second_cap":0.73,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| gb850b4f3aa40 | {"genes":{"auction_model":"blind_opus","class_position":"already_dnq","edge_passed_lots":"on","edge_quiet_close":"on","edge_supply_frontier":"on","edge_wallet_option":"on","first_cap":"low","insurance":"off","lots":"early","offer":"premium","parallel":"fallback","second_cap":"high","second_cutoff":"selective","sites":"two","value":"none"}} |
| gb8cfc5ee44f3 | {"fine":{"bid_guard_ms":100,"first_cap":0.21,"second_cap":0.06,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| gb9d68555c5ce | {"fine":{"bid_guard_ms":700,"first_cap":0.65,"second_cap":0.47,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"steps","edge_coast":"on","edge_headroom":"on","edge_local_receipts":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"short","movement":"pulse","neighbor_read":"stocked","offer":"premium","price":"premium","tail":"ordinary"}} |
| gba09dd7e3eda | {"genes":{"edge_first_till":"on","edge_growth_term":"on","offer":"list","prepay":"medium","start":"first","term":"first_delivery"}} |
| gba3dfe336c72 | {"fine":{"bid_guard_ms":700,"first_cap":0.51,"second_cap":0.11,"site_quantile":0.7,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| gbaacfd5a759a | {"fine":{"bid_guard_ms":450,"first_cap":0.93,"second_cap":0.18,"site_quantile":0.2,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| gbb6f1757075c | {"fine":{"bid_guard_ms":100,"first_cap":0.27,"second_cap":0.07,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"jump","blocked":"wait","contract_split":"likely_release","edge_coast":"on","edge_headroom":"on","edge_local_receipts":"on","edge_refund_float":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","free_share":"medium","horizon":"long","id_gap":"priority","lines":"rolling","miss":"wait","movement":"pulse","neighbor_read":"stocked","price":"premium","trade_model":"blind_opus","volume":"low"}} |
| gbb8eb6a9443d | {"fine":{"band_premium":[5,8]},"genes":{"edge_coast":"on","edge_price_impact":"on","edge_sister_quote":"on","empty_step":"harvest","movement":"saw","neighbor_read":"receipts","offer":"premium","plateau":"on","price":"clear","rating":"first50"}} |
| gbbbc71f6a891 | {"fine":{"band_premium":[6,8]},"genes":{"horizon":"infer","offer":"premium","tail":"sell_down"}} |
| gbd07692ccae1 | {"fine":{"bid_guard_ms":100,"first_cap":0.09,"second_cap":0.04,"site_quantile":1.0,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| gbd5fb5b24f8a | {"fine":{"bid_guard_ms":450,"first_cap":0.94,"second_cap":0.35,"site_quantile":0.4,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| gbdf8911661ac | {"genes":{"value":"population"}} |
| gbe1d526da220 | {"fine":{"band_premium":[7,8]},"genes":{"bid":"steps","capped_leader":"pass","class_position":"catch_up","connection_read":"connected","edge_passed_lots":"on","edge_quiet_close":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"medium","offer":"premium","parallel":"live_only","second_cap":"low","second_cutoff":"strict","sites":"one"}} |
| gbf1fdd4f7b33 | {"fine":{"bid_guard_ms":450,"first_cap":0.1965,"second_cap":0.71,"site_quantile":0.8,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| gc0f267a93020 | {"genes":{"edge_local_receipts":"on"}} |
| gc101ef445d7b | {"genes":{"term":"short"}} |
| gc21fde58df05 | {"fine":{"band_premium":[4,8]},"genes":{"horizon":"short","offer":"premium","tail":"ordinary"}} |
| gc2f397356507 | {"fine":{"band_premium":[5,8]},"genes":{"edge_price_impact":"on","edge_sister_quote":"on","movement":"saw","offer":"premium","price":"undercut","rating":"none"}} |
| gc59ec49d21f7 | {"genes":{"bid":"steps","blocked":"queue","capped_leader":"pass","class_position":"catch_up","connection_read":"connected","drill_read":"public_links","edge_passed_lots":"on","edge_quiet_close":"on","edge_refund_float":"on","edge_release_wave":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"medium","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"premium","parallel":"live_only","prepay":"medium","reserve":"low","second_cap":"low","second_cutoff":"strict","sites":"one","start":"delayed","tail":"ordinary","trade_model":"reference","volume":"low"}} |
| gc5e65531444d | {"fine":{"bid_guard_ms":150,"first_cap":0.81,"second_cap":0.16,"site_quantile":0.4,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| gc5f952720b08 | {"genes":{"lines":"long"}} |
| gc6e93af34cc9 | {"fine":{"bid_guard_ms":100,"first_cap":0.01,"second_cap":0.1835,"site_quantile":1.0,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| gc7d028788f83 | {"fine":{"bid_guard_ms":250,"first_cap":0.86,"second_cap":0.0,"site_quantile":0.1,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| gc8da04de08b6 | {"fine":{"band_premium":[6,8]},"genes":{"edge_price_impact":"on","edge_sister_quote":"on","movement":"saw","offer":"premium","price":"undercut","rating":"none"}} |
| gc925fe60422b | {"fine":{"bid_guard_ms":700,"first_cap":0.42,"second_cap":0.0165,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","blocked":"queue","drill_read":"public_links","edge_first_till":"on","edge_refund_float":"on","edge_release_wave":"on","edge_runway":"on","edge_twin_bid":"on","horizon":"long","id_gap":"priority","lines":"overlap","miss":"wait","prepay":"high","reserve":"low","term":"longest","trade_model":"reference","volume":"low"}} |
| gc9afee9f5535 | {"genes":{}} |
| gca7047b23b37 | {"fine":{"band_premium":[6,8]},"genes":{"horizon":"long","offer":"premium"}} |
| gcaf0a2345cce | {"genes":{"bid":"steps","capped_leader":"pass","class_position":"catch_up","connection_read":"connected","edge_passed_lots":"on","edge_quiet_close":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"medium","offer":"premium","parallel":"live_only","second_cap":"low","second_cutoff":"strict","sites":"one"}} |
| gce50290fc8e0 | {"genes":{"auction_model":"blind_sol","bid":"late","capped_leader":"project_parallel","class_position":"already_dnq","connection_read":"connected","edge_passed_lots":"on","edge_quiet_close":"on","edge_supply_frontier":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"high","insurance":"early","lots":"surplus","offer":"premium","parallel":"fallback","second_cap":"medium","second_cutoff":"strict","value":"share"}} |
| gce5189311803 | {"fine":{"band_premium":[7,8]},"genes":{"horizon":"infer","offer":"premium","tail":"sell_down"}} |
| gd0487dcc2fdc | {"fine":{"band_premium":[4,8]},"genes":{"edge_coast":"on","edge_price_impact":"on","edge_sister_quote":"on","empty_step":"harvest","movement":"saw","neighbor_read":"receipts","offer":"premium","plateau":"on","price":"clear","rating":"first50"}} |
| gd17ed9d83b13 | {"fine":{"bid_guard_ms":250,"first_cap":0.15,"second_cap":0.7395,"site_quantile":0.8,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| gd1f22e8cd165 | {"fine":{"band_premium":[4,8]},"genes":{"offer":"premium","prepay":"medium","start":"delayed"}} |
| gd208632a8307 | {"fine":{"bid_guard_ms":100,"first_cap":0.7995,"second_cap":0.05,"site_quantile":0.0,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| gd35e696b8e75 | {"genes":{"blocked":"queue","drill_read":"public_links","edge_refund_float":"on","edge_release_wave":"on","id_gap":"priority","lines":"overlap","miss":"wait","offer":"premium","reserve":"low","trade_model":"reference","volume":"low"}} |
| gd3e425a504c3 | {"genes":{"term":"first_delivery"}} |
| gd42b5468ea15 | {"fine":{"bid_guard_ms":100,"first_cap":0.42,"second_cap":0.6,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| gd454dd13c729 | {"fine":{"bid_guard_ms":250,"first_cap":0.2,"second_cap":0.9,"site_quantile":0.8,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| gd499947de686 | {"genes":{"cover":"medium"}} |
| gd4e31fabe5a9 | {"fine":{"bid_guard_ms":250,"first_cap":0.14,"second_cap":0.89,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"steps","blocked":"wait","contract_split":"likely_release","edge_first_till":"on","edge_refund_float":"on","edge_runway":"on","edge_spare_drill":"on","edge_twin_bid":"on","free_share":"medium","horizon":"long","id_gap":"priority","lines":"rolling","miss":"wait","prepay":"high","term":"longest","trade_model":"blind_opus","volume":"low"}} |
| gd6ca682f491f | {"fine":{"bid_guard_ms":150,"first_cap":0.71,"second_cap":0.2,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| gd7d6ef299ca7 | {"fine":{"bid_guard_ms":450,"first_cap":0.18,"second_cap":0.56,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| gd87a07eefe20 | {"fine":{"bid_guard_ms":700,"first_cap":0.3,"second_cap":0.58,"site_quantile":0.4,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| gd978de76fa6a | {"fine":{"band_premium":[6,8]},"genes":{"auction_model":"blind_sol","bid":"late","capped_leader":"project_parallel","class_position":"already_dnq","connection_read":"connected","edge_passed_lots":"on","edge_quiet_close":"on","edge_supply_frontier":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"high","insurance":"early","lots":"surplus","offer":"premium","parallel":"fallback","second_cap":"medium","second_cutoff":"strict","value":"share"}} |
| gda3f26938c5f | {"fine":{"bid_guard_ms":700,"first_cap":0.28,"second_cap":0.3405,"site_quantile":0.7,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| gdb8047fe5e1b | {"fine":{"bid_guard_ms":450,"first_cap":0.91,"second_cap":0.85,"site_quantile":0.0,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| gdbbbed743d5d | {"genes":{"auction_model":"reference"}} |
| gdc481796de90 | {"fine":{"band_premium":[0,8]},"genes":{"edge_first_till":"on","edge_runway":"on","offer":"premium","prepay":"high","term":"longest"}} |
| gdc9a3f9d101e | {"fine":{"bid_guard_ms":450,"first_cap":0.8,"second_cap":0.36,"site_quantile":0.1,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| gde9f07f7c223 | {"fine":{"bid_guard_ms":250,"first_cap":0.87,"second_cap":0.26,"site_quantile":0.0,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| gdf2f4214ceb6 | {"fine":{"bid_guard_ms":450,"first_cap":0.99,"second_cap":0.19,"site_quantile":0.3,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| ge0aa4772909d | {"fine":{"bid_guard_ms":100,"first_cap":0.41,"second_cap":0.43,"site_quantile":0.0,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| ge1147d9551dc | {"fine":{"band_premium":[0,8]},"genes":{"horizon":"infer","offer":"premium","tail":"sell_down"}} |
| ge2e3aa627554 | {"genes":{"term":"longest"}} |
| ge4704b4f828a | {"fine":{"bid_guard_ms":700,"first_cap":0.42,"second_cap":0.0165,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| ge560b12768e7 | {"fine":{"bid_guard_ms":700,"first_cap":0.13,"second_cap":0.74,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","edge_first_till":"on","edge_growth_term":"on","edge_price_impact":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","movement":"saw","offer":"list","prepay":"medium","price":"undercut","rating":"none","start":"first","term":"first_delivery"}} |
| ge59ced6d4e80 | {"genes":{"blocked":"wait"}} |
| ge5dc4bef7cfa | {"fine":{"bid_guard_ms":450,"first_cap":0.74,"second_cap":0.99,"site_quantile":0.3,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| ge6054f2f296c | {"fine":{"bid_guard_ms":700,"first_cap":0.7935,"second_cap":0.95,"site_quantile":0.2,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| ge6ceae0c6d79 | {"genes":{"auction_model":"blind_opus"}} |
| ge78a6c531211 | {"fine":{"band_premium":[4,8]},"genes":{"bid":"steps","capped_leader":"pass","class_position":"catch_up","connection_read":"connected","edge_passed_lots":"on","edge_quiet_close":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"medium","offer":"premium","parallel":"live_only","second_cap":"low","second_cutoff":"strict","sites":"one"}} |
| ge7ae55db23aa | {"genes":{"blocked":"queue","drill_read":"public_links","edge_coast":"on","edge_price_impact":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","empty_step":"harvest","id_gap":"priority","lines":"overlap","miss":"wait","movement":"saw","neighbor_read":"receipts","plateau":"on","price":"clear","rating":"first50","reserve":"low","trade_model":"reference","volume":"low"},"rules":[{"key":"second_cutoff","option":"strict","threshold":0.223,"when":"closing_cash_share"}]} |
| ge88357d7ac2e | {"fine":{"bid_guard_ms":450,"first_cap":0.12,"second_cap":0.55,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| gea17e1294ad1 | {"fine":{"bid_guard_ms":250,"first_cap":0.08,"second_cap":0.7315,"site_quantile":0.9,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| gea1969fc4168 | {"fine":{"bid_guard_ms":700,"first_cap":0.45,"second_cap":0.1,"site_quantile":0.8,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| gea2a0c0e9834 | {"fine":{"bid_guard_ms":250,"first_cap":0.4,"second_cap":0.26,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| geadad39d73bd | {"genes":{"offer":"premium"}} |
| gebc524248d82 | {"genes":{"second_cutoff":"strict"}} |
| gecb16761f302 | {"genes":{"drill_read":"public_links"}} |
| ged912156dd11 | {"fine":{"bid_guard_ms":450,"first_cap":0.78,"second_cap":0.66,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| gee2c7f10fbb4 | {"fine":{"band_premium":[7,8]},"genes":{"horizon":"long","offer":"premium"}} |
| gee55e316dbe8 | {"genes":{"bid":"late"}} |
| gee71ba80d9b2 | {"genes":{"capped_leader":"project_parallel"}} |
| gef16bf0785eb | {"fine":{"bid_guard_ms":700,"first_cap":0.65,"second_cap":0.47,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"steps","blocked":"wait","contract_split":"likely_release","edge_refund_float":"on","edge_spare_drill":"on","edge_twin_bid":"on","free_share":"medium","id_gap":"priority","lines":"rolling","miss":"wait","offer":"premium","prepay":"medium","start":"delayed","trade_model":"blind_opus","volume":"low"}} |
| gef528fda1b80 | {"fine":{"bid_guard_ms":450,"first_cap":0.64,"second_cap":0.3,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| gf32c57ce98b0 | {"genes":{"first_cap":"medium"}} |
| gf35117478c47 | {"fine":{"band_premium":[5,8]},"genes":{"horizon":"short","offer":"premium","tail":"ordinary"}} |
| gf43644d27cd7 | {"fine":{"bid_guard_ms":250,"first_cap":0.54,"second_cap":0.62,"site_quantile":0.0,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| gf481a4e5e1a8 | {"genes":{"plateau":"on"}} |
| gf4f350e020d3 | {"genes":{"route":"single"}} |
| gf588eb311996 | {"fine":{"bid_guard_ms":150,"first_cap":0.71,"second_cap":0.2,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"steps","edge_coast":"on","edge_price_impact":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"short","movement":"saw","neighbor_read":"receipts","plateau":"on","price":"clear","rating":"first50","tail":"ordinary"},"rules":[{"key":"second_cap","option":"high","threshold":0.223,"when":"closing_cash_share"}]} |
| gf63af036b217 | {"fine":{"bid_guard_ms":150,"first_cap":0.4,"second_cap":0.21,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| gf88cd5903707 | {"fine":{"bid_guard_ms":450,"first_cap":0.31,"second_cap":0.05,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","offer":"premium"}} |
| gfabedec4e7bb | {"fine":{"band_premium":[4,8]},"genes":{"edge_price_impact":"on","edge_sister_quote":"on","movement":"saw","offer":"premium","price":"undercut","rating":"none"}} |
| gfaec2491df3d | {"genes":{"rating":"first50"}} |
| gfb1f371cc079 | {"fine":{"bid_guard_ms":450,"first_cap":0.84,"second_cap":0.67,"site_quantile":1.0,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| gfbcf2c38d7df | {"fine":{"band_premium":[7,8]},"genes":{"blocked":"wait","contract_split":"likely_release","edge_refund_float":"on","edge_spare_drill":"on","free_share":"medium","id_gap":"priority","lines":"rolling","miss":"wait","offer":"premium","trade_model":"blind_opus","volume":"low"}} |
| gfda31b7d7ae9 | {"fine":{"bid_guard_ms":700,"first_cap":0.05,"second_cap":0.37,"site_quantile":0.4,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","offer":"premium"}} |
| gfdb81324e3b0 | {"fine":{"bid_guard_ms":250,"first_cap":0.52,"second_cap":0.28,"site_quantile":0.9,"twin_discount":0.5},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| gfdc2e19118a9 | {"fine":{"bid_guard_ms":150,"first_cap":0.39,"second_cap":0.09,"site_quantile":0.7,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","offer":"premium"}} |
| gff7a436916d1 | {"fine":{"bid_guard_ms":450,"first_cap":0.36,"second_cap":0.59,"site_quantile":0.3,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","offer":"premium"}} |
| ours | {"fixed":"ours"} |
| reference | {"fixed":"reference"} |
| rival_best | {"fixed":"rival_best"} |
