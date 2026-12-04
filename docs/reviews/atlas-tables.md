# Strategy atlas tables

2,052 full matches and 840 auction-only matches. 0 extras. 0 duplicate submissions. 0 disagreements. Quarantined machines: none.

Provisional known-case choice: **anti_dump@manifest**. Coverage, paired regret and competition sample sizes below determine how much weight to give it.

## Pooled contributions

| Machine | Distinct units credited |
|---|---|
| trial | 2892 |

## Stage completion

| Stage | Plans | Units completed | Planned | Share with ≥1 match |
|---|---|---|---|---|
| 1 | 8 | 576 | 576 | 100.0% |
| 2 | 13 | 1327 | 1327 | 100.0% |
| 3 | 4 | 368 | 368 | 100.0% |
| 4 | 11 | 440 | 440 | 100.0% |
| 5 | 6 | 181 | 181 | 100.0% |

## Surviving screen options

| Block | Switch | Options retained |
|---|---|---|
| auction | auction_model | ours, blind_astra, blind_sol, blind_opus, reference |
| auction | sites | portfolio, one, two, cheap_second |
| auction | value | margin, share, population, none |
| auction | first_cap | capital, low, medium, high |
| auction | second_cap | capital, low, medium, high |
| auction | lots | selective, early, surplus, late |
| auction | bid | counter, open_cap, steps, late, jump |
| auction | insurance | normal, off, early |
| auction | capped_leader | ignore, pass |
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
| retail | empty_step | off, harvest |
| retail | edge_headroom | off, on |
| retail | edge_coast | off, on |
| retail | edge_sister_quote | off, on |
| retail | edge_price_impact | off, on |
| retail | edge_local_receipts | off, on |
| end | tail | refund, ordinary, payback, sell_down |
| end | horizon | told, short, long, infer |

## Case and pressure coverage

| Dimension | Range or categories | Steps | Matches per step |
|---|---|---|---|
| family | abundant_supply, cheap_vs_expensive_suppliers, default_like, few_big_zones, few_outposts, high_overlap, huge_shelves, many_small_zones, no_overlap, one_supplier, sampled, scarce_supply, tiny_shelves | 13 | abundant_supply × 88, cheap_vs_expensive_suppliers × 19, default_like × 4, few_big_zones × 213, few_outposts × 27, high_overlap × 213, huge_shelves × 65, many_small_zones × 104, no_overlap × 212, one_supplier × 208, sampled × 1221, scarce_supply × 279, tiny_shelves × 239 |
| shape | robustness, sunday | 2 | robustness × 205, sunday × 2687 |
| teams | 12, 20 | 2 | 12 × 194, 20 × 2698 |
| mark | known, varied | 2 | known × 2267, varied × 625 |
| field | blind, invasion, mixed, population, pressure, weak | 6 | blind × 416, invasion × 176, mixed × 424, population × 88, pressure × 1315, weak × 473 |
| seat | first, last, seeded | 3 | first × 1011, last × 1036, seeded × 845 |
| layout | concentrated, mixed, uniform | 3 | concentrated × 376, mixed × 571, uniform × 368 |
| playingTicks | 1800, 300, 400, 50, 500, 600 | 6 | 1800 × 8, 300 × 163, 400 × 271, 50 × 34, 500 × 2251, 600 × 165 |
| auctionStrategy | SEQUENTIAL, ZONE_PARALLEL | 2 | SEQUENTIAL × 2839, ZONE_PARALLEL × 53 |
| auctionRoundDurationSeconds | 3, 4, 5 | 3 | 3 × 897, 4 × 1080, 5 × 915 |
| publicStoreVisibility | False, True | 2 | False × 2486, True × 406 |
| playerStoreRevenueVisibility | False, True | 2 | False × 2432, True × 460 |
| playerStoreRevenueSummaryVisibility | False, True | 2 | False × 2597, True × 295 |
| playerSupplierAssociationsVisibility | False, True | 2 | False × 2573, True × 319 |
| exposeQueuedDemand | False, True | 2 | False × 2491, True × 401 |
| demandPerCustomer (known) | 1.5, 1.66 | 2 | 1.5 × 1039, 1.66 × 1228 |
| demandPerCustomer (varied) | 0.9–2.4 | 4 | 263 / 138 / 154 / 70 |
| demandElasticityK (known) | 3.0 | 1 | 3.0 × 2267 |
| demandElasticityK (varied) | 1.8–4.4 | 4 | 246 / 171 / 42 / 166 |
| contractCancelPenaltyPercent (known) | 20 | 1 | 20 × 2267 |
| contractCancelPenaltyPercent (varied) | 5–45 | 4 | 119 / 176 / 138 / 192 |
| maxContractDurationFraction (known) | 0.1, 0.5 | 2 | 0.1 × 1071, 0.5 × 1196 |
| maxContractDurationFraction (varied) | 0.07–0.6 | 4 | 27 / 284 / 50 / 264 |
| initialRating (known) | 3.0 | 1 | 3.0 × 2267 |
| initialRating (varied) | 2.3–3.7 | 4 | 263 / 146 / 125 / 91 |
| minRating (known) | 0.5 | 1 | 0.5 × 2267 |
| minRating (varied) | 0.25–1 | 4 | 27 / 287 / 61 / 250 |
| maxRating (known) | 5.0 | 1 | 5.0 × 2267 |
| maxRating (varied) | 4.5–6.0 | 4 | 276 / 19 / 125 / 205 |
| fulfillmentTarget (known) | 0.8 | 1 | 0.8 × 2267 |
| fulfillmentTarget (varied) | 0.65–0.91 | 4 | 356 / 32 / 154 / 83 |
| fulfillmentRewardScale (known) | 0.02 | 1 | 0.02 × 2267 |
| fulfillmentRewardScale (varied) | 0.01–0.04 | 4 | 264 / 138 / 199 / 24 |
| stockoutPenaltyScale (known) | 0.05 | 1 | 0.05 × 2267 |
| stockoutPenaltyScale (varied) | 0.025–0.08 | 4 | 189 / 120 / 99 / 217 |
| ratingDeltaScale (known) | 0.05 | 1 | 0.05 × 2267 |
| ratingDeltaScale (varied) | 0.025–0.08 | 4 | 206 / 154 / 145 / 120 |
| startingBalance (known) | 100000 | 1 | 100000 × 2267 |
| startingBalance (varied) | 60000–150000 | 4 | 119 / 159 / 171 / 176 |
| map outposts_per_team | 1.1–3.8 | 4 | 8 / 2873 / 11 / 0 |
| map people_per_team | 130–720 | 4 | 393 / 181 / 337 / 310 |
| map outposts_per_zone | 2–10 | 4 | 412 / 211 / 425 / 173 |
| map two_zone_share | 0–0.88 | 4 | 165 / 181 / 454 / 421 |
| map population_spread | 0–0.88 | 4 | 355 / 239 / 325 / 302 |
| map supplier_count | 1–14 | 4 | 210 / 309 / 311 / 391 |
| map capacity_multiplier | 0.25–3 | 4 | 333 / 294 / 409 / 185 |
| map base_price | 9–48 | 4 | 203 / 309 / 428 / 281 |
| map supplier_price_spread | 0–0.86 | 4 | 302 / 355 / 265 / 299 |
| map supplier_capacity_spread | 0–0.86 | 4 | 336 / 165 / 311 / 409 |
| map shelf_remaining_demand_share | 0.03–0.96 | 4 | 409 / 370 / 211 / 231 |
| map starting_demand_spread | 0–0.65 | 4 | 371 / 249 / 336 / 265 |
| map allow_monopoly | false, true | 2 | False × 627, True × 594 |
| map allow_duopoly | false, true | 2 | False × 627, True × 594 |
| map allow_complete_shelf | false, true | 2 | False × 636, True × 585 |
| pressure cash | 0.015–1.0 linear | 4 | 419/444/476/468 |
| pressure multiple | 0.001–1.0 geometric | 4 | 490/664/605/478 |
| pressure capacity | 0.001–1.0 geometric | 4 | 508/896/495/448 |
| pressure premium | 0.0–1.5 linear | 4 | 508/896/495/448 |
| pressure price | 0.01–1.0 linear | 4 | 295/410/889/600 |
| pressure demand | 0.05–12.0 geometric | 4 | 508/896/495/448 |
| pressure free_share | 0.025–1.0 geometric | 4 | 508/896/495/448 |
| pressure term_share | 0.04–1.0 geometric | 4 | 508/896/495/448 |
| pressure lots | early, best, late, hot, random | 5 | best × 951, early × 1084, hot × 1149, late × 960, random × 959 |
| pressure bid | high, steps, late | 3 | high × 1114, late × 938, steps × 951 |
| pressure drills | cheap, spread, busy | 3 | busy × 1243, cheap × 990, spread × 976 |
| pressure when | open, stagger, release | 3 | open × 1060, release × 1187, stagger × 962 |
| pressure movement | fixed, slide, undercut, average, saw, shock, dump | 7 | average × 947, dump × 1093, fixed × 951, saw × 960, shock × 953, slide × 1138, undercut × 955 |
| pressure shelf | full, intermittent | 2 | full × 1075, intermittent × 1187 |
| pressure cancel | False, True | 2 | False × 1192, True × 1070 |
| pressure basis | cash, value | 2 | cash × 950, value × 365 |
| pressure wanted | 0, 1, 2 | 3 | 0 × 120, 1 × 337, 2 × 858 |

Numeric case bins run from low to high. Mixed fields can count in several parameter bins. Map presets contribute their family counts. Event ordering inside each game is sampled.

## Requested pressure combinations

| Auction | Drills | Retail | Full matches |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 |
| 0 | 0 | 2 | 2 |
| 0 | 0 | 3 | 0 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 2 |
| 0 | 1 | 2 | 0 |
| 0 | 1 | 3 | 37 |
| 0 | 2 | 0 | 0 |
| 0 | 2 | 1 | 2 |
| 0 | 2 | 2 | 2 |
| 0 | 2 | 3 | 0 |
| 0 | 3 | 0 | 13 |
| 0 | 3 | 1 | 2 |
| 0 | 3 | 2 | 2 |
| 0 | 3 | 3 | 11 |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 92 |
| 1 | 0 | 2 | 2 |
| 1 | 0 | 3 | 2 |
| 1 | 1 | 0 | 2 |
| 1 | 1 | 1 | 0 |
| 1 | 1 | 2 | 0 |
| 1 | 1 | 3 | 2 |
| 1 | 2 | 0 | 0 |
| 1 | 2 | 1 | 2 |
| 1 | 2 | 2 | 0 |
| 1 | 2 | 3 | 2 |
| 1 | 3 | 0 | 0 |
| 1 | 3 | 1 | 0 |
| 1 | 3 | 2 | 0 |
| 1 | 3 | 3 | 0 |
| 2 | 0 | 0 | 0 |
| 2 | 0 | 1 | 0 |
| 2 | 0 | 2 | 2 |
| 2 | 0 | 3 | 0 |
| 2 | 1 | 0 | 0 |
| 2 | 1 | 1 | 0 |
| 2 | 1 | 2 | 2 |
| 2 | 1 | 3 | 2 |
| 2 | 2 | 0 | 144 |
| 2 | 2 | 1 | 0 |
| 2 | 2 | 2 | 0 |
| 2 | 2 | 3 | 0 |
| 2 | 3 | 0 | 0 |
| 2 | 3 | 1 | 11 |
| 2 | 3 | 2 | 0 |
| 2 | 3 | 3 | 13 |
| 3 | 0 | 0 | 0 |
| 3 | 0 | 1 | 0 |
| 3 | 0 | 2 | 2 |
| 3 | 0 | 3 | 0 |
| 3 | 1 | 0 | 0 |
| 3 | 1 | 1 | 2 |
| 3 | 1 | 2 | 88 |
| 3 | 1 | 3 | 0 |
| 3 | 2 | 0 | 2 |
| 3 | 2 | 1 | 0 |
| 3 | 2 | 2 | 0 |
| 3 | 2 | 3 | 0 |
| 3 | 3 | 0 | 28 |
| 3 | 3 | 1 | 0 |
| 3 | 3 | 2 | 0 |
| 3 | 3 | 3 | 2 |

## Known settings

| Split | Value | Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|---|---|
| family | abundant_supply | anti_auction_cap | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | anti_auction_cap@manifest | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | anti_capacity | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | anti_demand_band | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | anti_dump | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | anti_dump@manifest | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | anti_parallel_fallback | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | anti_price_signal | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | anti_queue | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | anti_queue@manifest | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | gb7c41a547093 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g783a9f07cfdd | 1 | 0.0% | 0 | — | — | — | 1.488 | 1.488 |
| family | cheap_vs_expensive_suppliers | g9a4813f91000 | 1 | 0.0% | 0 | — | — | — | 1.460 | 1.460 |
| family | cheap_vs_expensive_suppliers | g631c68385daf | 1 | 0.0% | 0 | — | — | — | 1.410 | 1.410 |
| family | cheap_vs_expensive_suppliers | g959796c2c896 | 1 | 0.0% | 0 | — | — | — | 1.301 | 1.301 |
| family | cheap_vs_expensive_suppliers | g0bc3f2888998 | 1 | 0.0% | 0 | — | — | — | 1.204 | 1.204 |
| family | cheap_vs_expensive_suppliers | gebb7c5451916 | 1 | 0.0% | 0 | — | — | — | 1.204 | 1.204 |
| family | cheap_vs_expensive_suppliers | g15054795c300 | 1 | 0.0% | 0 | — | — | — | 1.112 | 1.112 |
| family | cheap_vs_expensive_suppliers | g25a7de29ce6b | 1 | 0.0% | 0 | — | — | — | 1.000 | 1.000 |
| family | default_like | g7a905bda9d23 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | default_like | g8045cd4bcc61 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | default_like | g79fe8d969de3 | 1 | 0.0% | 0 | — | — | — | 1.984 | 1.984 |
| family | default_like | ga1d3d61ad69b | 1 | 0.0% | 0 | — | — | — | 1.721 | 1.721 |
| family | few_big_zones | anti_capacity | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | anti_parallel_fallback | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | auction_spoiler | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | blind_astra | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | edge_class_position | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | edge_first_till | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | edge_price_impact | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | edge_quiet_close | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | edge_refund_float | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | edge_supply_frontier | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g2d1672f5d033 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g631c68385daf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gdc1887536e2b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g0bc3f2888998 | 1 | 0.0% | 0 | — | — | — | 1.870 | 1.870 |
| family | few_outposts | g15054795c300 | 1 | 0.0% | 0 | — | — | — | 1.870 | 1.870 |
| family | few_outposts | g25a7de29ce6b | 1 | 0.0% | 0 | — | — | — | 1.870 | 1.870 |
| family | few_outposts | gebb7c5451916 | 1 | 0.0% | 0 | — | — | — | 1.870 | 1.870 |
| family | few_outposts | g959796c2c896 | 1 | 0.0% | 0 | — | — | — | 1.611 | 1.611 |
| family | few_outposts | g6d3604da19a6 | 1 | 0.0% | 0 | — | — | — | 1.594 | 1.594 |
| family | high_overlap | g2d1672f5d033 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | high_overlap | g4c4351845647 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | high_overlap | g273209dee1b4 | 1 | 0.0% | 0 | — | — | — | 1.510 | 1.510 |
| family | high_overlap | gc3d5744fc8f1 | 1 | 0.0% | 0 | — | — | — | 1.510 | 1.510 |
| family | high_overlap | gc8ae04e65f60 | 1 | 0.0% | 0 | — | — | — | 1.510 | 1.510 |
| family | high_overlap | g54a05ae605f3 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| family | high_overlap | gb2a46e25557b | 1 | 0.0% | 0 | — | — | — | 1.283 | 1.283 |
| family | high_overlap | g139a56360903 | 1 | 0.0% | 0 | — | — | — | 1.282 | 1.282 |
| family | high_overlap | g8c3614cc8ba6 | 1 | 0.0% | 0 | — | — | — | 1.282 | 1.282 |
| family | high_overlap | g255e3c4fa35a | 1 | 0.0% | 0 | — | — | — | 1.282 | 1.282 |
| family | huge_shelves | g105b02648d0a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g20ae96d40045 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g2d1672f5d033 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g3063a9537f75 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g39775eecf605 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g3dbdd4fc29a8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g3dbe9b73cc5b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g4b97da6c2fde | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g50471e1a9a9a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g5d56428f9b4f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | many_small_zones | g9a4813f91000 | 1 | 0.0% | 0 | — | — | — | 1.635 | 1.635 |
| family | many_small_zones | g25a7de29ce6b | 1 | 0.0% | 0 | — | — | — | 1.556 | 1.556 |
| family | many_small_zones | gae4ebc553651 | 1 | 0.0% | 0 | — | — | — | 1.555 | 1.555 |
| family | many_small_zones | g15054795c300 | 1 | 0.0% | 0 | — | — | — | 1.300 | 1.300 |
| family | many_small_zones | g783a9f07cfdd | 1 | 0.0% | 0 | — | — | — | 1.197 | 1.197 |
| family | many_small_zones | g959796c2c896 | 1 | 0.0% | 0 | — | — | — | 1.187 | 1.187 |
| family | many_small_zones | gb7c41a547093 | 1 | 0.0% | 0 | — | — | — | 1.097 | 1.097 |
| family | many_small_zones | g631c68385daf | 1 | 0.0% | 0 | — | — | — | 1.093 | 1.093 |
| family | many_small_zones | gebb7c5451916 | 1 | 0.0% | 0 | — | — | — | 0.965 | 0.965 |
| family | many_small_zones | anti_second_bait | 1 | 0.0% | 0 | — | — | — | 0.912 | 0.912 |
| family | no_overlap | g2d1672f5d033 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | g87dda80e3994 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | g393e5dc80a4f | 1 | 0.0% | 0 | — | — | — | 1.941 | 1.941 |
| family | no_overlap | g8ed7f423a44f | 1 | 0.0% | 0 | — | — | — | 0.847 | 0.847 |
| family | no_overlap | gefad8fbcb32f | 1 | 0.0% | 0 | — | — | — | 0.847 | 0.847 |
| family | no_overlap | g15054795c300 | 1 | 0.0% | 0 | — | — | — | 0.715 | 0.715 |
| family | no_overlap | g25a7de29ce6b | 1 | 0.0% | 0 | — | — | — | 0.715 | 0.715 |
| family | no_overlap | g6c0ea742f475 | 1 | 0.0% | 0 | — | — | — | 0.715 | 0.715 |
| family | no_overlap | g76369dc9a38d | 1 | 0.0% | 0 | — | — | — | 0.715 | 0.715 |
| family | one_supplier | g091aeed7dc22 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | g0bc3f2888998 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | g15054795c300 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | g25a7de29ce6b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | g631c68385daf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | g783a9f07cfdd | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | g959796c2c896 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | g9a4813f91000 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | gae4ebc553651 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | gb7c41a547093 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g02c2067ef8ea | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g18b5563f6443 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g2247f909b562 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g26630922b126 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g435a081c7fee | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gbd72dd83424b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gca1c5ff09329 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gd19b1a569b17 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gfac5b364fa9c | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gff6afdf16dad | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g105b02648d0a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g2d1672f5d033 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g4724b0fe46f6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g5ce958227c1e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g5d56428f9b4f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g79fe8d969de3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g9fad44858ca7 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | ga1d3d61ad69b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | ga3969f7eb992 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | tiny_shelves | gf8e6b9a5794c | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | tiny_shelves | g2d1672f5d033 | 2 | 0.0% | 0 | — | — | — | 1.466 | 0.931 |
| family | tiny_shelves | ge90c4fb40264 | 1 | 0.0% | 0 | — | — | — | 1.377 | 1.377 |
| family | tiny_shelves | g6c134da1d163 | 1 | 0.0% | 0 | — | — | — | 1.353 | 1.353 |
| family | tiny_shelves | ga1d0a33be463 | 1 | 0.0% | 0 | — | — | — | 1.320 | 1.320 |
| family | tiny_shelves | g32c7f6b85341 | 1 | 0.0% | 0 | — | — | — | 1.309 | 1.309 |
| family | tiny_shelves | g4ac34b0fb1d9 | 1 | 0.0% | 0 | — | — | — | 1.303 | 1.303 |
| family | tiny_shelves | gacd5d7721a63 | 1 | 0.0% | 0 | — | — | — | 1.297 | 1.297 |
| family | tiny_shelves | g5d83cf31ff4f | 1 | 0.0% | 0 | — | — | — | 1.277 | 1.277 |
| family | tiny_shelves | ga2e25da13fa7 | 1 | 0.0% | 0 | — | — | — | 1.277 | 1.277 |
| field | blind | g2247f909b562 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | blind | g5738970dd244 | 1 | 0.0% | 0 | — | — | — | 1.915 | 1.915 |
| field | blind | g4ac34b0fb1d9 | 1 | 0.0% | 0 | — | — | — | 1.770 | 1.770 |
| field | blind | g548118087c00 | 1 | 0.0% | 0 | — | — | — | 1.680 | 1.680 |
| field | blind | gae4ebc553651 | 3 | 0.0% | 3 | 1.00 | 100.0% | 100.0% | 1.660 | 1.403 |
| field | blind | g69e7556ae27f | 1 | 0.0% | 0 | — | — | — | 1.658 | 1.658 |
| field | blind | gdbb87ea61e85 | 1 | 0.0% | 0 | — | — | — | 1.644 | 1.644 |
| field | blind | g6d3604da19a6 | 1 | 0.0% | 0 | — | — | — | 1.594 | 1.594 |
| field | blind | g15054795c300 | 4 | 0.0% | 4 | 1.00 | 100.0% | 100.0% | 1.562 | 0.933 |
| field | blind | g6b70eaab3391 | 1 | 0.0% | 0 | — | — | — | 1.557 | 1.557 |
| field | invasion | anti_capacity | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | invasion | anti_parallel_fallback | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | invasion | auction_spoiler | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | invasion | blind_astra | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | invasion | edge_class_position | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | invasion | edge_first_till | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | invasion | edge_price_impact | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | invasion | edge_quiet_close | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | invasion | edge_refund_float | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | invasion | edge_supply_frontier | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | gcb70a0da947f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | gd19b1a569b17 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g5fbb9b834d9e | 1 | 0.0% | 0 | — | — | — | 1.916 | 1.916 |
| field | mixed | gfe394d4e11d8 | 1 | 0.0% | 0 | — | — | — | 1.797 | 1.797 |
| field | mixed | g31fdc431bd73 | 1 | 0.0% | 0 | — | — | — | 1.703 | 1.703 |
| field | mixed | g1633da53e0d1 | 1 | 0.0% | 0 | — | — | — | 1.534 | 1.534 |
| field | mixed | g273209dee1b4 | 1 | 0.0% | 0 | — | — | — | 1.510 | 1.510 |
| field | mixed | gc3d5744fc8f1 | 1 | 0.0% | 0 | — | — | — | 1.510 | 1.510 |
| field | mixed | gc8ae04e65f60 | 1 | 0.0% | 0 | — | — | — | 1.510 | 1.510 |
| field | mixed | g631c68385daf | 3 | 0.0% | 3 | 1.00 | 100.0% | 100.0% | 1.501 | 1.093 |
| field | population | anti_second_bait | 1 | 0.0% | 0 | — | — | — | 0.912 | 0.912 |
| field | population | edge_quiet_close | 1 | 0.0% | 0 | — | — | — | 0.812 | 0.812 |
| field | population | anti_qualification | 1 | 0.0% | 0 | — | — | — | 0.776 | 0.776 |
| field | population | edge_passed_lots | 1 | 0.0% | 0 | — | — | — | 0.766 | 0.766 |
| field | population | g5738970dd244 | 1 | 0.0% | 0 | — | — | — | 0.713 | 0.713 |
| field | population | anti_auction_cap@manifest | 1 | 0.0% | 0 | — | — | — | 0.656 | 0.656 |
| field | population | anti_auction_cap | 1 | 0.0% | 0 | — | — | — | 0.648 | 0.648 |
| field | population | anti_parallel_fallback | 1 | 0.0% | 0 | — | — | — | 0.648 | 0.648 |
| field | population | g70d520edd699 | 1 | 0.0% | 0 | — | — | — | 0.648 | 0.648 |
| field | population | anti_demand_band | 1 | 0.0% | 0 | — | — | — | 0.647 | 0.647 |
| field | pressure | anti_auction_cap | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | anti_auction_cap@manifest | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | anti_capacity | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | anti_demand_band | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | anti_dump | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | anti_dump@manifest | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | anti_parallel_fallback | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | anti_price_signal | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | anti_queue | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | anti_queue@manifest | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g0bc3f2888998 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g105b02648d0a | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g3063a9537f75 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g39775eecf605 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g3dbdd4fc29a8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g3dbe9b73cc5b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g4b97da6c2fde | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g50471e1a9a9a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g5d56428f9b4f | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g15054795c300 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g25a7de29ce6b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g2d1672f5d033 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g393e5dc80a4f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g631c68385daf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g6c0ea742f475 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g76369dc9a38d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g8c3614cc8ba6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | gb13aa77aefbf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | gc60e29b884d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g02c2067ef8ea | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g091aeed7dc22 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g18b5563f6443 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g20ae96d40045 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g26630922b126 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g435a081c7fee | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g4724b0fe46f6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g4c4351845647 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g87dda80e3994 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gbd72dd83424b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |

## Varied settings

| Split | Value | Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|---|---|
| family | cheap_vs_expensive_suppliers | g2d1672f5d033 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g658d297fc806 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g76220a2189c8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g8c3614cc8ba6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g8ed7f423a44f | 1 | 0.0% | 0 | — | — | — | 1.987 | 1.987 |
| family | cheap_vs_expensive_suppliers | ge79bf98a63ad | 1 | 0.0% | 0 | — | — | — | 1.987 | 1.987 |
| family | cheap_vs_expensive_suppliers | g030e3b4abc2f | 1 | 0.0% | 0 | — | — | — | 1.067 | 1.067 |
| family | cheap_vs_expensive_suppliers | g8f1dc6f6ad7d | 1 | 0.0% | 0 | — | — | — | 1.067 | 1.067 |
| family | high_overlap | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | high_overlap | g631c68385daf | 2 | 0.0% | 0 | — | — | — | 1.954 | 1.954 |
| family | high_overlap | g15054795c300 | 1 | 0.0% | 0 | — | — | — | 1.934 | 1.934 |
| family | high_overlap | gb13aa77aefbf | 1 | 0.0% | 0 | — | — | — | 1.934 | 1.934 |
| family | high_overlap | gf76d9626ae01 | 1 | 0.0% | 0 | — | — | — | 1.934 | 1.934 |
| family | high_overlap | g393e5dc80a4f | 1 | 0.0% | 0 | — | — | — | 1.897 | 1.897 |
| family | high_overlap | gc60e29b884d3 | 1 | 0.0% | 0 | — | — | — | 1.607 | 1.607 |
| family | high_overlap | g6c0ea742f475 | 1 | 0.0% | 0 | — | — | — | 1.127 | 1.127 |
| family | high_overlap | g76369dc9a38d | 1 | 0.0% | 0 | — | — | — | 1.127 | 1.127 |
| family | high_overlap | gebb7c5451916 | 1 | 0.0% | 0 | — | — | — | 1.127 | 1.127 |
| family | huge_shelves | g2d1672f5d033 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g4958ce47e62b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g6c0ea742f475 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g76369dc9a38d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | gebb7c5451916 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g25a7de29ce6b | 1 | 0.0% | 0 | — | — | — | 1.964 | 1.964 |
| family | huge_shelves | gc60e29b884d3 | 1 | 0.0% | 0 | — | — | — | 1.833 | 1.833 |
| family | huge_shelves | g15054795c300 | 1 | 0.0% | 0 | — | — | — | 1.774 | 1.774 |
| family | huge_shelves | gb13aa77aefbf | 1 | 0.0% | 0 | — | — | — | 1.774 | 1.774 |
| family | huge_shelves | gf76d9626ae01 | 1 | 0.0% | 0 | — | — | — | 1.774 | 1.774 |
| family | many_small_zones | g8c3614cc8ba6 | 1 | 0.0% | 0 | — | — | — | 1.796 | 1.796 |
| family | many_small_zones | gb3e19ab602e9 | 1 | 0.0% | 0 | — | — | — | 1.515 | 1.515 |
| family | many_small_zones | gdd527e106a78 | 1 | 0.0% | 0 | — | — | — | 0.910 | 0.910 |
| family | many_small_zones | g8ed7f423a44f | 1 | 0.0% | 0 | — | — | — | 0.843 | 0.843 |
| family | many_small_zones | g030e3b4abc2f | 1 | 0.0% | 0 | — | — | — | 0.837 | 0.837 |
| family | no_overlap | g5738970dd244 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | g6b70eaab3391 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | ga1d0a33be463 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | gd2d9019fb263 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | gffbbad8aa1db | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | g6c134da1d163 | 1 | 0.0% | 0 | — | — | — | 1.995 | 1.995 |
| family | no_overlap | g1a58e7ec7a21 | 1 | 0.0% | 0 | — | — | — | 1.948 | 1.948 |
| family | no_overlap | g2247f909b562 | 1 | 0.0% | 0 | — | — | — | 1.534 | 1.534 |
| family | no_overlap | g70d520edd699 | 1 | 0.0% | 0 | — | — | — | 1.488 | 1.488 |
| family | no_overlap | g108271f98397 | 1 | 0.0% | 0 | — | — | — | 1.484 | 1.484 |
| family | sampled | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g0743f591c41a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g0ad46ca2aeac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g0bc3f2888998 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g0f1f108e1dd2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g0f5ee06ebdbe | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | tiny_shelves | ga1d3d61ad69b | 1 | 0.0% | 0 | — | — | — | 1.194 | 1.194 |
| family | tiny_shelves | g105b02648d0a | 1 | 0.0% | 0 | — | — | — | 1.190 | 1.190 |
| family | tiny_shelves | g9fad44858ca7 | 1 | 0.0% | 0 | — | — | — | 1.181 | 1.181 |
| family | tiny_shelves | g7a905bda9d23 | 1 | 0.0% | 0 | — | — | — | 1.175 | 1.175 |
| family | tiny_shelves | g39775eecf605 | 1 | 0.0% | 0 | — | — | — | 1.170 | 1.170 |
| family | tiny_shelves | g79fe8d969de3 | 1 | 0.0% | 0 | — | — | — | 1.168 | 1.168 |
| family | tiny_shelves | g3063a9537f75 | 1 | 0.0% | 0 | — | — | — | 1.164 | 1.164 |
| family | tiny_shelves | g4dba6d011e7d | 1 | 0.0% | 0 | — | — | — | 1.157 | 1.157 |
| family | tiny_shelves | g8045cd4bcc61 | 1 | 0.0% | 0 | — | — | — | 1.140 | 1.140 |
| family | tiny_shelves | g95309c50477a | 1 | 0.0% | 0 | — | — | — | 1.134 | 1.134 |
| field | blind | ge79bf98a63ad | 1 | 0.0% | 0 | — | — | — | 1.987 | 1.987 |
| field | blind | gfea7b6fcd2c4 | 1 | 0.0% | 0 | — | — | — | 1.630 | 1.630 |
| field | blind | g5f86186a431f | 1 | 0.0% | 0 | — | — | — | 1.337 | 1.337 |
| field | blind | g8ed7f423a44f | 6 | 0.0% | 6 | 1.00 | 100.0% | 100.0% | 1.232 | 0.377 |
| field | blind | g90f43a23dc8b | 2 | 0.0% | 0 | — | — | — | 0.946 | 0.295 |
| field | blind | gffd8667cba10 | 2 | 0.0% | 0 | — | — | — | 0.917 | 0.878 |
| field | blind | gdd527e106a78 | 1 | 0.0% | 0 | — | — | — | 0.910 | 0.910 |
| field | blind | ga3969f7eb992 | 2 | 0.0% | 0 | — | — | — | 0.832 | 0.798 |
| field | blind | gc317dca224a1 | 2 | 0.0% | 0 | — | — | — | 0.747 | 0.539 |
| field | blind | ga76da65419a3 | 2 | 0.0% | 0 | — | — | — | 0.722 | 0.562 |
| field | mixed | g5738970dd244 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g6b70eaab3391 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g6c0ea742f475 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g76220a2189c8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g76369dc9a38d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | ga1d0a33be463 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | gd2d9019fb263 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | gebb7c5451916 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | gffbbad8aa1db | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g6c134da1d163 | 1 | 0.0% | 0 | — | — | — | 1.995 | 1.995 |
| field | pressure | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0743f591c41a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0ad46ca2aeac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0bc3f2888998 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0f1f108e1dd2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0f5ee06ebdbe | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g631c68385daf | 2 | 0.0% | 0 | — | — | — | 1.954 | 1.954 |
| field | weak | g15054795c300 | 1 | 0.0% | 0 | — | — | — | 1.934 | 1.934 |
| field | weak | gb13aa77aefbf | 1 | 0.0% | 0 | — | — | — | 1.934 | 1.934 |
| field | weak | gf76d9626ae01 | 1 | 0.0% | 0 | — | — | — | 1.934 | 1.934 |
| field | weak | g393e5dc80a4f | 1 | 0.0% | 0 | — | — | — | 1.897 | 1.897 |
| field | weak | gc60e29b884d3 | 1 | 0.0% | 0 | — | — | — | 1.607 | 1.607 |
| field | weak | g6c0ea742f475 | 1 | 0.0% | 0 | — | — | — | 1.127 | 1.127 |
| field | weak | g76369dc9a38d | 1 | 0.0% | 0 | — | — | — | 1.127 | 1.127 |
| field | weak | gebb7c5451916 | 1 | 0.0% | 0 | — | — | — | 1.127 | 1.127 |
| shape | robustness | gffd8667cba10 | 1 | 0.0% | 0 | — | — | — | 0.955 | 0.955 |
| shape | robustness | ga3969f7eb992 | 1 | 0.0% | 0 | — | — | — | 0.867 | 0.867 |
| shape | robustness | ga76da65419a3 | 1 | 0.0% | 0 | — | — | — | 0.562 | 0.562 |
| shape | robustness | gc317dca224a1 | 1 | 0.0% | 0 | — | — | — | 0.539 | 0.539 |
| shape | robustness | g50471e1a9a9a | 1 | 0.0% | 0 | — | — | — | 0.520 | 0.520 |
| shape | robustness | g3dbdd4fc29a8 | 2 | 0.0% | 0 | — | — | — | 0.465 | 0.465 |
| shape | robustness | gc22194c39788 | 2 | 0.0% | 0 | — | — | — | 0.465 | 0.465 |
| shape | robustness | gcbb023403936 | 1 | 0.0% | 0 | — | — | — | 0.300 | 0.300 |
| shape | robustness | g90f43a23dc8b | 1 | 0.0% | 0 | — | — | — | 0.295 | 0.295 |
| shape | robustness | gac52a95efbce | 1 | 0.0% | 0 | — | — | — | 0.295 | 0.295 |
| shape | sunday | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g0743f591c41a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g0ad46ca2aeac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g0bc3f2888998 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g0f1f108e1dd2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g0f5ee06ebdbe | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |

Three-round competitions sum net worth by anonymous seat and classify any missed outpost below every clean team. Overlapping triples use distinct maps of the same team count. A dash means fewer than three maps. Ratios are capped at two.

## Worst-field regret

| Strategy | Known field types | Worst paired regret | Mean field ratio | Any DNQ or ruin |
|---|---|---|---|---|
| anti_dump@manifest | 3 | 0.479 | 0.982 | False |
| anti_rating | 3 | 0.516 | 0.997 | False |
| anti_auction_cap@manifest | 3 | 0.560 | 1.136 | False |
| g8c3614cc8ba6 | 3 | 0.660 | 0.977 | False |
| anti_price_signal | 3 | 0.707 | 1.083 | False |
| g8ed7f423a44f | 3 | 0.724 | 0.933 | False |
| anti_demand_band | 3 | 0.747 | 0.591 | False |
| g030e3b4abc2f | 3 | 0.751 | 0.884 | False |
| g2d1672f5d033 | 3 | 0.754 | 0.417 | False |
| gb5234411407f | 3 | 0.765 | 0.900 | False |
| anti_parallel_fallback | 3 | 0.798 | 1.163 | False |
| anti_second_bait | 3 | 0.798 | 0.877 | False |
| g32c7f6b85341 | 3 | 0.824 | 0.598 | False |
| anti_tail | 3 | 0.850 | 0.961 | False |
| anti_renewal | 3 | 0.850 | 0.395 | False |
| edge_growth_term | 3 | 0.860 | 0.701 | False |
| edge_priority_ladder | 3 | 0.926 | 0.769 | False |
| edge_refund_float | 3 | 0.927 | 1.107 | False |
| edge_class_position | 3 | 0.927 | 1.107 | False |
| edge_first_till | 3 | 0.927 | 1.107 | False |
| edge_sister_quote | 3 | 0.927 | 1.095 | False |
| edge_spare_drill | 3 | 0.927 | 0.942 | False |
| edge_passed_lots | 3 | 0.927 | 0.939 | False |
| edge_rating_upside | 3 | 0.927 | 0.896 | False |
| edge_headroom | 3 | 0.927 | 0.822 | False |
| edge_release_wave | 3 | 0.927 | 0.716 | False |
| edge_runway | 3 | 0.927 | 0.669 | False |
| edge_local_receipts | 3 | 0.927 | 0.662 | False |
| edge_refinance | 3 | 0.927 | 0.564 | False |
| edge_coast | 3 | 0.927 | 0.759 | False |
| g1a58e7ec7a21 | 3 | 0.945 | 0.800 | False |
| g548118087c00 | 3 | 0.960 | 0.689 | False |
| edge_selective_second | 3 | 0.970 | 1.254 | False |
| g8373cd3740b2 | 3 | 0.971 | 0.353 | False |
| edge_twin_bid | 3 | 0.985 | 0.762 | False |
| edge_twin_ladder | 3 | 0.988 | 0.966 | False |
| edge_refinance_portfolio | 3 | 0.988 | 0.883 | False |
| edge_portfolio | 3 | 0.988 | 0.735 | False |
| edge_selective_twin_ladder | 3 | 0.988 | 0.714 | False |
| gd2d9019fb263 | 3 | 1.000 | 0.553 | False |
| gcd4b7930bac0 | 3 | 1.078 | 0.471 | False |
| deadline_sniper | 3 | 1.107 | 0.466 | False |
| g573158ce2e37 | 3 | 1.207 | 1.001 | False |
| g70d520edd699 | 3 | 1.215 | 0.519 | False |
| cheap_drill_lock | 3 | 1.232 | 0.437 | False |
| g2247f909b562 | 3 | 1.288 | 0.266 | False |
| capacity_buyer | 3 | 1.304 | 0.145 | False |
| anti_queue@manifest | 3 | 1.381 | 0.570 | False |
| anti_queue | 3 | 1.487 | 0.223 | False |
| ga41b7a6ca6f2 | 3 | 1.541 | 0.100 | False |
| g887a38bdce64 | 3 | 1.547 | 0.085 | False |
| g0fd5636ff155 | 3 | 1.556 | 0.129 | False |
| g845bf5b5d49c | 3 | 1.600 | 0.016 | False |
| gc9643d1c26d7 | 3 | 1.603 | 0.052 | False |
| drill_hoarder | 3 | 1.607 | 0.033 | False |
| g44fa8dd4361d | 3 | 1.611 | 0.067 | False |
| g6caf6fabed71 | 3 | 1.619 | 0.169 | False |
| anti_capacity | 3 | 1.619 | 0.679 | False |
| g4d7230b38338 | 3 | 1.631 | 0.346 | False |
| g03c58a340761 | 3 | 1.631 | 0.003 | False |
| g5738970dd244 | 3 | 1.692 | 0.567 | False |
| monopoly_fixed | 1 | 0.000 | 2.000 | False |
| ours | 1 | 0.000 | 2.000 | False |
| rival_best | 1 | 0.000 | 1.481 | False |
| ours_v1 | 1 | 0.000 | 1.313 | False |
| ours_v2 | 1 | 0.000 | 1.125 | False |
| edge_wallet_option | 1 | 0.000 | 0.954 | False |
| ours_opus1 | 1 | 0.000 | 0.638 | False |
| ours_v0 | 1 | 0.000 | 0.523 | False |
| parallel_fallback | 1 | 0.000 | 0.305 | False |
| rating_raid | 1 | 0.149 | 1.048 | False |
| anti_dump | 2 | 0.297 | 0.991 | False |
| undercutter | 1 | 0.506 | 0.159 | False |
| random_bot | 1 | 0.526 | 0.023 | False |
| reputation_buyer | 1 | 0.564 | 1.320 | False |
| zone_follower | 1 | 0.676 | 0.019 | False |
| price_dumper | 1 | 0.689 | 0.000 | False |
| anti_auction_cap | 2 | 0.798 | 0.745 | False |
| late_starter | 1 | 0.876 | 1.017 | False |
| edge_quiet_close | 2 | 0.927 | 0.762 | False |
| edge_supply_frontier | 2 | 0.927 | 0.660 | False |
| edge_price_impact | 2 | 1.006 | 0.623 | False |
| g6b70eaab3391 | 2 | 1.085 | 0.554 | False |
| auction_spoiler | 2 | 1.237 | 0.356 | False |
| blind_astra | 2 | 1.274 | 0.418 | False |
| gb1f26448dc09 | 2 | 1.307 | 0.442 | False |
| g3c4b2a6c60d1 | 2 | 1.619 | 0.021 | False |
| g366e78bc209f | 2 | 1.633 | 0.007 | False |
| g6c134da1d163 | 4 | 0.437 | 0.954 | True |
| ga2e25da13fa7 | 4 | 0.882 | 1.222 | True |
| g940fae7ccdd9 | 4 | 0.882 | 1.020 | True |
| gf14ff729747f | 4 | 1.011 | 0.989 | True |
| anti_qualification | 4 | 1.078 | 0.956 | True |
| blind_sol | 4 | 1.162 | 0.775 | True |
| gaaf143304ff3 | 4 | 1.290 | 0.807 | True |
| gacd5d7721a63 | 4 | 1.360 | 0.781 | True |
| gbcc39d159a4a | 4 | 1.495 | 0.580 | True |
| g00c9fe83322e | 4 | 1.553 | 0.581 | True |
| ga1d0a33be463 | 4 | 1.606 | 0.766 | True |
| g71d51765a0e9 | 4 | 1.620 | 0.518 | True |
| blind_opus | 4 | 1.638 | 0.658 | True |
| g9cfc00455fe4 | 4 | 1.838 | 0.923 | True |
| g11e56d93c217 | 4 | 1.970 | 0.517 | True |
| auction_whale | 3 | 2.000 | 0.000 | True |

## Measured pressure map

| Auction, drills, retail | Rounds | Best observed | Mean / best rival | Choice / rival | Best shortfall |
|---|---|---|---|---|---|
| (0, 0, 0) | 19 | gbdf8911661ac | 2.000 | — | 0.000 |
| (0, 0, 3) | 5 | gbdf8911661ac | 2.000 | — | 0.000 |
| (0, 1, 2) | 2 | g2d1672f5d033 | 2.000 | — | 0.000 |
| (1, 0, 0) | 1 | g7e4605afb1b6 | 2.000 | — | 0.000 |
| (1, 0, 2) | 2 | g2d1672f5d033 | 2.000 | — | 0.000 |
| (1, 0, 3) | 61 | g90f43a23dc8b | 2.000 | — | 0.000 |
| (2, 0, 0) | 2 | gdbbbed743d5d | 0.162 | — | 0.838 |
| (2, 0, 1) | 41 | ge90c4fb40264 | 2.000 | — | 0.000 |
| (2, 0, 2) | 39 | g5c2786c5eb6b | 2.000 | — | 0.000 |
| (2, 0, 3) | 64 | gbdf8911661ac | 2.000 | — | 0.000 |
| (2, 1, 2) | 2 | g2d1672f5d033 | 2.000 | — | 0.000 |
| (3, 0, 0) | 15 | gf14ff729747f | 2.000 | — | 0.000 |
| (3, 0, 2) | 6 | g2b517deaf5e8 | 2.000 | — | 0.000 |
| (3, 0, 3) | 216 | gc9afee9f5535 | 2.000 | 2.000 | 0.000 |

Auction bins use closing prices at 3%, 15% and 40% of starting cash. Drill bins use remaining list-price capacity at 85%, 55% and 20%. Retail bins use the cheapest neighbouring quote at 90%, 65% and 35% of reservation. Empty neighbourhoods occupy the lowest retail bin.

## Invasion table

| Invader | Resident | Known rounds | Mean / best |
|---|---|---|---|
| anti_auction_cap | deadline_sniper | 1 | 0.572 |
| anti_auction_cap@manifest | anti_demand_band | 1 | 0.824 |
| anti_auction_cap@manifest | g4d7230b38338 | 1 | 2.000 |
| anti_capacity | g03c58a340761 | 1 | 2.000 |
| anti_capacity | idle | 1 | 2.000 |
| anti_demand_band | anti_price_signal | 1 | 0.131 |
| anti_demand_band | edge_passed_lots | 1 | 0.336 |
| anti_dump | g5738970dd244 | 1 | 1.522 |
| anti_dump@manifest | edge_quiet_close | 1 | 0.450 |
| anti_dump@manifest | gd2d9019fb263 | 1 | 2.000 |
| anti_parallel_fallback | auction_spoiler | 1 | 2.000 |
| anti_price_signal | g2d1672f5d033 | 1 | 1.805 |
| anti_price_signal | g8ed7f423a44f | 1 | 1.381 |
| anti_price_signal | rating_raid | 1 | 2.000 |
| anti_qualification | edge_selective_twin_ladder | 1 | 0.485 |
| anti_queue | anti_auction_cap | 1 | 0.228 |
| anti_queue@manifest | edge_twin_bid | 1 | 0.965 |
| anti_queue@manifest | ga2e25da13fa7 | 1 | 1.203 |
| anti_rating | edge_growth_term | 1 | 0.889 |
| anti_rating | gf14ff729747f | 1 | 1.658 |
| anti_renewal | anti_qualification | 1 | 0.281 |
| anti_second_bait | g940fae7ccdd9 | 1 | 1.162 |
| anti_second_bait | ours_v0 | 1 | 0.590 |
| anti_tail | anti_renewal | 1 | 2.000 |
| anti_tail | edge_rating_upside | 1 | 0.910 |
| auction_spoiler | g44fa8dd4361d | 1 | 2.000 |
| auction_whale | edge_release_wave | 1 | 0.000 |
| auction_whale | gc9643d1c26d7 | 1 | 0.000 |
| blind_astra | capacity_buyer | 1 | 2.000 |
| blind_opus | anti_auction_cap@manifest | 1 | 0.101 |
| blind_opus | gb5234411407f | 1 | 0.166 |
| blind_opus | zone_follower | 1 | 1.140 |
| blind_sol | edge_twin_ladder | 1 | 0.334 |
| capacity_buyer | anti_dump@manifest | 1 | 0.052 |
| cheap_drill_lock | g70d520edd699 | 1 | 0.451 |
| cheap_drill_lock | monopoly_fixed | 1 | 0.725 |
| deadline_sniper | edge_price_impact | 1 | 0.328 |
| deadline_sniper | g6c134da1d163 | 1 | 0.689 |
| drill_hoarder | anti_second_bait | 1 | 0.009 |
| edge_class_position | gacd5d7721a63 | 1 | 2.000 |
| edge_class_position | random_bot | 1 | 2.000 |
| edge_coast | blind_astra | 1 | 1.639 |
| edge_coast | edge_runway | 1 | 0.245 |
| edge_first_till | g71d51765a0e9 | 1 | 2.000 |
| edge_growth_term | edge_spare_drill | 1 | 0.247 |
| edge_growth_term | g573158ce2e37 | 1 | 1.205 |
| edge_headroom | edge_coast | 1 | 0.245 |
| edge_headroom | g2247f909b562 | 1 | 2.000 |
| edge_local_receipts | anti_parallel_fallback | 1 | 0.665 |
| edge_passed_lots | g11e56d93c217 | 1 | 2.000 |
| edge_passed_lots | ours | 1 | 0.676 |
| edge_portfolio | anti_queue@manifest | 1 | 1.500 |
| edge_portfolio | edge_priority_ladder | 1 | 0.369 |
| edge_price_impact | ga41b7a6ca6f2 | 1 | 2.000 |
| edge_priority_ladder | edge_refinance_portfolio | 1 | 0.677 |
| edge_priority_ladder | g6b70eaab3391 | 1 | 1.290 |
| edge_quiet_close | blind_opus | 1 | 2.000 |
| edge_rating_upside | g8c3614cc8ba6 | 1 | 1.202 |
| edge_rating_upside | gcd4b7930bac0 | 1 | 2.000 |
| edge_rating_upside | rival_best | 1 | 1.150 |
| edge_refinance | edge_supply_frontier | 1 | 0.373 |
| edge_refinance_portfolio | anti_demand_band | 1 | 1.384 |
| edge_refund_float | g8373cd3740b2 | 1 | 2.000 |
| edge_refund_float | idle | 1 | 2.000 |
| edge_release_wave | edge_passed_lots | 1 | 0.369 |
| edge_release_wave | g1a58e7ec7a21 | 1 | 1.284 |
| edge_runway | anti_rating | 1 | 0.686 |
| edge_selective_second | gd2d9019fb263 | 1 | 1.030 |
| edge_selective_second | parallel_fallback | 1 | 2.000 |
| edge_selective_twin_ladder | auction_spoiler | 1 | 1.459 |
| edge_selective_twin_ladder | edge_refund_float | 1 | 0.295 |
| edge_sister_quote | g2d1672f5d033 | 1 | 1.965 |
| edge_spare_drill | edge_selective_twin_ladder | 1 | 1.029 |
| edge_spare_drill | g00c9fe83322e | 1 | 2.000 |
| edge_supply_frontier | drill_hoarder | 1 | 2.000 |
| edge_twin_bid | anti_dump | 1 | 0.598 |
| edge_twin_bid | ga2e25da13fa7 | 1 | 1.450 |
| edge_twin_ladder | gf14ff729747f | 1 | 1.271 |
| edge_twin_ladder | late_starter | 1 | 2.000 |
| edge_wallet_option | anti_qualification | 1 | 1.077 |
| edge_wallet_option | edge_portfolio | 1 | 0.830 |
| g00c9fe83322e | edge_portfolio | 1 | 0.197 |
| g00c9fe83322e | g940fae7ccdd9 | 1 | 0.133 |
| g030e3b4abc2f | g845bf5b5d49c | 1 | 2.000 |
| g030e3b4abc2f | monopoly_fixed | 1 | 0.866 |
| g03c58a340761 | anti_tail | 1 | 0.001 |
| g0fd5636ff155 | edge_sister_quote | 1 | 0.034 |
| g0fd5636ff155 | gb5234411407f | 1 | 0.083 |
| g0fd5636ff155 | zone_follower | 1 | 0.536 |
| g11e56d93c217 | gcd4b7930bac0 | 1 | 0.030 |
| g1a58e7ec7a21 | edge_supply_frontier | 1 | 0.189 |
| g1a58e7ec7a21 | g4d7230b38338 | 1 | 2.000 |
| g2247f909b562 | edge_priority_ladder | 1 | 0.360 |
| g2247f909b562 | g32c7f6b85341 | 1 | 0.329 |
| g2d1672f5d033 | g32c7f6b85341 | 1 | 0.231 |
| g2d1672f5d033 | ours_v2 | 1 | 0.176 |
| g32c7f6b85341 | g1a58e7ec7a21 | 1 | 1.025 |
| g32c7f6b85341 | ours_opus1 | 1 | 0.198 |
| g366e78bc209f | g6caf6fabed71 | 1 | 0.101 |
| g3c4b2a6c60d1 | g9cfc00455fe4 | 1 | 0.016 |
| g44fa8dd4361d | edge_wallet_option | 1 | 0.140 |
| g44fa8dd4361d | gb1f26448dc09 | 1 | 0.138 |
| g4d7230b38338 | auction_whale | 1 | 2.000 |
| g4d7230b38338 | edge_release_wave | 1 | 0.023 |
| g548118087c00 | edge_local_receipts | 1 | 0.375 |
| g548118087c00 | g11e56d93c217 | 1 | 2.000 |
| g573158ce2e37 | g366e78bc209f | 1 | 2.000 |
| g573158ce2e37 | price_dumper | 1 | 2.000 |
| g5738970dd244 | edge_refinance | 1 | 0.544 |
| g5738970dd244 | gacd5d7721a63 | 1 | 0.308 |
| g6b70eaab3391 | blind_sol | 1 | 1.021 |
| g6c134da1d163 | anti_price_signal | 1 | 0.104 |
| g6caf6fabed71 | anti_capacity | 1 | 0.381 |
| g70d520edd699 | anti_queue | 1 | 0.260 |
| g70d520edd699 | edge_price_impact | 1 | 0.706 |
| g71d51765a0e9 | gaaf143304ff3 | 1 | 0.038 |
| g8373cd3740b2 | anti_dump@manifest | 1 | 0.191 |
| g845bf5b5d49c | edge_selective_second | 1 | 0.004 |
| g887a38bdce64 | anti_dump | 1 | 0.100 |
| g8c3614cc8ba6 | g030e3b4abc2f | 1 | 0.256 |
| g8c3614cc8ba6 | late_starter | 1 | 2.000 |
| g8ed7f423a44f | anti_auction_cap | 1 | 0.254 |
| g8ed7f423a44f | g00c9fe83322e | 1 | 2.000 |
| g8ed7f423a44f | undercutter | 1 | 2.000 |
| g940fae7ccdd9 | edge_first_till | 1 | 0.412 |
| g940fae7ccdd9 | g03c58a340761 | 1 | 2.000 |
| g9cfc00455fe4 | g71d51765a0e9 | 1 | 0.880 |
| g9cfc00455fe4 | g887a38bdce64 | 1 | 0.162 |
| g9cfc00455fe4 | reputation_buyer | 1 | 1.446 |
| ga1d0a33be463 | blind_astra | 1 | 0.033 |
| ga2e25da13fa7 | gbcc39d159a4a | 1 | 2.000 |
| ga41b7a6ca6f2 | edge_spare_drill | 1 | 0.131 |
| gaaf143304ff3 | anti_queue@manifest | 1 | 0.211 |
| gacd5d7721a63 | edge_refund_float | 1 | 0.024 |
| gacd5d7721a63 | g8ed7f423a44f | 1 | 0.021 |
| gb1f26448dc09 | edge_class_position | 1 | 0.139 |
| gb5234411407f | anti_renewal | 1 | 1.599 |
| gbcc39d159a4a | anti_tail | 1 | 0.011 |
| gbcc39d159a4a | edge_refinance_portfolio | 1 | 0.149 |
| gc9643d1c26d7 | edge_twin_bid | 1 | 0.034 |
| gcd4b7930bac0 | edge_selective_second | 1 | 0.315 |
| gcd4b7930bac0 | g8c3614cc8ba6 | 1 | 0.311 |
| gd2d9019fb263 | anti_rating | 1 | 0.351 |
| gd2d9019fb263 | edge_quiet_close | 1 | 0.535 |
| gf14ff729747f | g6b70eaab3391 | 1 | 0.278 |
| gf14ff729747f | gaaf143304ff3 | 1 | 0.245 |
| gf14ff729747f | rating_drain | 1 | 2.000 |
| idle | ga1d0a33be463 | 1 | 0.018 |
| late_starter | edge_rating_upside | 1 | 0.034 |
| late_starter | g366e78bc209f | 1 | 2.000 |
| monopoly_fixed | auction_whale | 1 | 2.000 |
| ours | gbcc39d159a4a | 1 | 2.000 |
| ours | gc9643d1c26d7 | 1 | 2.000 |
| ours | reference | 1 | 2.000 |
| ours_opus1 | edge_sister_quote | 1 | 0.638 |
| ours_v0 | anti_auction_cap@manifest | 1 | 0.523 |
| ours_v1 | edge_twin_ladder | 1 | 0.627 |
| ours_v1 | g0fd5636ff155 | 1 | 2.000 |
| ours_v2 | edge_headroom | 1 | 0.251 |
| ours_v2 | g845bf5b5d49c | 1 | 2.000 |
| parallel_fallback | anti_queue | 1 | 0.305 |
| price_dumper | g6c134da1d163 | 1 | 0.000 |
| price_dumper | ours_v1 | 1 | 0.000 |
| random_bot | anti_second_bait | 1 | 0.027 |
| random_bot | edge_refinance | 1 | 0.018 |
| rating_drain | g548118087c00 | 1 | 0.028 |
| rating_raid | edge_runway | 1 | 0.096 |
| rating_raid | g887a38bdce64 | 1 | 2.000 |
| reference | cheap_drill_lock | 1 | 0.039 |
| reputation_buyer | anti_capacity | 1 | 2.000 |
| reputation_buyer | g573158ce2e37 | 1 | 0.640 |
| rival_best | edge_wallet_option | 1 | 0.961 |
| rival_best | g2247f909b562 | 1 | 2.000 |
| undercutter | anti_parallel_fallback | 1 | 0.159 |
| zone_follower | g3c4b2a6c60d1 | 1 | 0.039 |
| zone_follower | ours | 1 | 0.000 |

## Population response

| Strategy | Measured mixtures |
|---|---|
| anti_auction_cap | 1 |
| anti_auction_cap@manifest | 1 |
| anti_capacity | 1 |
| anti_demand_band | 1 |
| anti_dump | 1 |
| anti_dump@manifest | 1 |
| anti_parallel_fallback | 1 |
| anti_price_signal | 1 |
| anti_qualification | 1 |
| anti_queue | 1 |
| anti_queue@manifest | 1 |
| anti_rating | 1 |
| anti_renewal | 1 |
| anti_second_bait | 1 |
| anti_tail | 1 |
| auction_spoiler | 1 |
| auction_whale | 1 |
| blind_astra | 1 |
| blind_opus | 1 |
| blind_sol | 1 |
| capacity_buyer | 1 |
| cheap_drill_lock | 1 |
| deadline_sniper | 1 |
| drill_hoarder | 1 |
| edge_class_position | 1 |
| edge_coast | 1 |
| edge_first_till | 1 |
| edge_growth_term | 1 |
| edge_headroom | 1 |
| edge_local_receipts | 1 |
| edge_passed_lots | 1 |
| edge_portfolio | 1 |
| edge_price_impact | 1 |
| edge_priority_ladder | 1 |
| edge_quiet_close | 1 |
| edge_rating_upside | 1 |
| edge_refinance | 1 |
| edge_refinance_portfolio | 1 |
| edge_refund_float | 1 |
| edge_release_wave | 1 |
| edge_runway | 1 |
| edge_selective_second | 1 |
| edge_selective_twin_ladder | 1 |
| edge_sister_quote | 1 |
| edge_spare_drill | 1 |
| edge_supply_frontier | 1 |
| edge_twin_bid | 1 |
| edge_twin_ladder | 1 |
| edge_wallet_option | 0 |
| g00c9fe83322e | 1 |
| g030e3b4abc2f | 1 |
| g03c58a340761 | 1 |
| g0fd5636ff155 | 1 |
| g11e56d93c217 | 1 |
| g1a58e7ec7a21 | 1 |
| g2247f909b562 | 1 |
| g2d1672f5d033 | 1 |
| g32c7f6b85341 | 1 |
| g366e78bc209f | 1 |
| g3c4b2a6c60d1 | 1 |
| g44fa8dd4361d | 1 |
| g4d7230b38338 | 1 |
| g548118087c00 | 1 |
| g573158ce2e37 | 1 |
| g5738970dd244 | 1 |
| g6b70eaab3391 | 1 |
| g6c134da1d163 | 1 |
| g6caf6fabed71 | 1 |
| g70d520edd699 | 1 |
| g71d51765a0e9 | 1 |
| g8373cd3740b2 | 1 |
| g845bf5b5d49c | 1 |
| g887a38bdce64 | 1 |
| g8c3614cc8ba6 | 1 |
| g8ed7f423a44f | 1 |
| g940fae7ccdd9 | 1 |
| g9cfc00455fe4 | 1 |
| ga1d0a33be463 | 1 |
| ga2e25da13fa7 | 1 |
| ga41b7a6ca6f2 | 1 |
| gaaf143304ff3 | 1 |
| gacd5d7721a63 | 1 |
| gb1f26448dc09 | 1 |
| gb5234411407f | 1 |
| gbcc39d159a4a | 1 |
| gc9643d1c26d7 | 1 |
| gcd4b7930bac0 | 1 |
| gd2d9019fb263 | 1 |
| gf14ff729747f | 1 |
| idle | 0 |
| late_starter | 0 |
| monopoly_fixed | 0 |
| ours | 0 |
| ours_opus1 | 0 |
| ours_v0 | 0 |
| ours_v1 | 0 |
| ours_v2 | 0 |
| parallel_fallback | 0 |
| price_dumper | 0 |
| random_bot | 0 |
| rating_drain | 0 |
| rating_raid | 0 |
| reference | 0 |
| reputation_buyer | 0 |
| rival_best | 0 |
| undercutter | 0 |
| zone_follower | 0 |

Replicator shares on the complete measured submatrix (0 strategies): insufficient pair coverage.

## Auction value model

Ridge fit on 1731 rounds. Held-out map seeds: 321 rounds, mean absolute error 3,587,030 credits, R² -0.049.

Weights in millions of credits for intercept, sites, customers/500, shelf/1000, capacity/10000, cash/100000, neighbours/10 and customers × cash: 0.254, -0.360, 2.633, 0.557, -0.253, 0.345, 1.364, -0.460.

## Auction cap trials

| Strategy | First cap/cash | Second cap/cash | Value cutoff | Deadline guard (ms) | Paired predicted hindsight loss |
|---|---|---|---|---|---|
| No observations | — | — | — | — | — |

## Bid rule on sampled open lots

| Lots left | Storeless teams | Mean paid so far | Cash | Immediate customer estimate | Sites owned | Sampled cap with smallest predicted regret | Accepted bid | Predicted credit loss |
|---|---|---|---|---|---|---|---|---|
| No observations | — | — | — | — | — | — | — | — |

Cap is the configured cash ceiling before slot, affordability and qualification adjustments. Hindsight compares the sampled settings against the same rivals on the same map. It uses out-of-sample-checked predictions.

## Map and hidden-setting sensitivity

| Dimension | Range | Comparable strategies | Common known or varied cases | Leading strategy | Leader ratio |
|---|---|---|---|---|---|
| contractCancelPenaltyPercent | <25.00 | 92 | 1 | g5738970dd244 | 2.000 |
| contractCancelPenaltyPercent | ≥25.00 | 2 | 1 | g76220a2189c8 | 2.000 |
| demandElasticityK | <3.10 | 92 | 1 | g5738970dd244 | 2.000 |
| demandElasticityK | ≥3.10 | 2 | 1 | g76220a2189c8 | 2.000 |
| demandPerCustomer | <1.65 | 92 | 1 | g5738970dd244 | 2.000 |
| demandPerCustomer | ≥1.65 | 2 | 1 | g0105f7649705 | 1.074 |
| exposeQueuedDemand | False | 2 | 1 | g0105f7649705 | 1.074 |
| exposeQueuedDemand | True | 92 | 1 | g5738970dd244 | 2.000 |
| fulfillmentRewardScale | <0.03 | 2 | 1 | g0105f7649705 | 1.074 |
| fulfillmentRewardScale | ≥0.03 | 92 | 1 | g5738970dd244 | 2.000 |
| fulfillmentTarget | <0.78 | 92 | 1 | g5738970dd244 | 2.000 |
| fulfillmentTarget | ≥0.78 | 2 | 1 | g76220a2189c8 | 2.000 |
| initialRating | <3.00 | 92 | 1 | g5738970dd244 | 2.000 |
| initialRating | ≥3.00 | 2 | 1 | g0105f7649705 | 1.074 |
| map base_price | <28.50 | 2 | 1 | g8c3614cc8ba6 | 1.428 |
| map base_price | ≥28.50 | 92 | 2 | g2247f909b562 | 2.000 |
| map capacity_multiplier | <1.62 | 92 | 1 | g030e3b4abc2f | 2.000 |
| map capacity_multiplier | ≥1.62 | 92 | 1 | g2247f909b562 | 2.000 |
| map outposts_per_team | <2.45 | 92 | 2 | g2247f909b562 | 2.000 |
| map outposts_per_zone | <6.00 | 92 | 1 | g030e3b4abc2f | 2.000 |
| map outposts_per_zone | ≥6.00 | 92 | 1 | g2247f909b562 | 2.000 |
| map people_per_team | <425.00 | 92 | 1 | g2247f909b562 | 2.000 |
| map people_per_team | ≥425.00 | 92 | 1 | g030e3b4abc2f | 2.000 |
| map population_spread | <0.44 | 92 | 1 | g030e3b4abc2f | 2.000 |
| map population_spread | ≥0.44 | 92 | 1 | g2247f909b562 | 2.000 |
| map shelf_remaining_demand_share | <0.49 | 92 | 1 | g2247f909b562 | 2.000 |
| map shelf_remaining_demand_share | ≥0.49 | 92 | 1 | g030e3b4abc2f | 2.000 |
| map starting_demand_spread | <0.33 | 92 | 1 | g030e3b4abc2f | 2.000 |
| map starting_demand_spread | ≥0.33 | 92 | 1 | g2247f909b562 | 2.000 |
| map supplier_capacity_spread | <0.43 | 2 | 1 | g8c3614cc8ba6 | 1.097 |
| map supplier_capacity_spread | ≥0.43 | 92 | 2 | g2247f909b562 | 2.000 |
| map supplier_count | <7.50 | 2 | 1 | g8c3614cc8ba6 | 1.097 |
| map supplier_count | ≥7.50 | 92 | 2 | g2247f909b562 | 2.000 |
| map supplier_price_spread | <0.43 | 92 | 1 | g030e3b4abc2f | 2.000 |
| map supplier_price_spread | ≥0.43 | 92 | 1 | g2247f909b562 | 2.000 |
| map two_zone_share | <0.44 | 2 | 1 | g8c3614cc8ba6 | 1.097 |
| map two_zone_share | ≥0.44 | 92 | 2 | g2247f909b562 | 2.000 |
| maxContractDurationFraction | <0.33 | 92 | 1 | g5738970dd244 | 2.000 |
| maxContractDurationFraction | ≥0.33 | 2 | 1 | g0105f7649705 | 1.074 |
| maxRating | <5.25 | 92 | 1 | g5738970dd244 | 2.000 |
| maxRating | ≥5.25 | 2 | 1 | g0105f7649705 | 1.074 |
| minRating | <0.62 | 2 | 1 | g09616623a0d9 | 0.787 |
| minRating | ≥0.62 | 92 | 1 | g5738970dd244 | 2.000 |
| playerStoreRevenueSummaryVisibility | False | 2 | 1 | g76220a2189c8 | 2.000 |
| playerStoreRevenueSummaryVisibility | True | 92 | 1 | g5738970dd244 | 2.000 |
| playerStoreRevenueVisibility | False | 2 | 1 | g76220a2189c8 | 2.000 |
| playerStoreRevenueVisibility | True | 92 | 1 | g5738970dd244 | 2.000 |
| playerSupplierAssociationsVisibility | False | 2 | 1 | g76220a2189c8 | 2.000 |
| playerSupplierAssociationsVisibility | True | 92 | 1 | g5738970dd244 | 2.000 |
| publicStoreVisibility | False | 2 | 1 | g0105f7649705 | 1.074 |
| publicStoreVisibility | True | 92 | 1 | g5738970dd244 | 2.000 |
| ratingDeltaScale | <0.05 | 2 | 1 | g76220a2189c8 | 2.000 |
| ratingDeltaScale | ≥0.05 | 92 | 1 | g5738970dd244 | 2.000 |
| startingBalance | <105000.00 | 92 | 1 | g5738970dd244 | 2.000 |
| startingBalance | ≥105000.00 | 2 | 1 | g76220a2189c8 | 2.000 |
| stockoutPenaltyScale | <0.05 | 2 | 1 | g76220a2189c8 | 2.000 |
| stockoutPenaltyScale | ≥0.05 | 92 | 1 | g5738970dd244 | 2.000 |

## Calibrating the pressure fields

| Resident strategy | Uniform-resident matches | Measured cells | Reached by pressure fields |
|---|---|---|---|
| anti_auction_cap | 2 | (3, 1, 0) | 0/2 |
| anti_auction_cap@manifest | 2 | (2, 1, 0) | 0/2 |
| anti_capacity | 2 | (2, 1, 0), (3, 1, 0) | 0/2 |
| anti_demand_band | 2 | (3, 1, 0) | 0/2 |
| anti_dump | 2 | (2, 1, 0), (3, 1, 0) | 0/2 |
| anti_dump@manifest | 2 | (2, 1, 0) | 0/2 |
| anti_parallel_fallback | 2 | (2, 1, 0), (3, 1, 0) | 0/2 |
| anti_price_signal | 2 | (3, 1, 0) | 0/2 |
| anti_qualification | 2 | (3, 1, 0) | 0/2 |
| anti_queue | 2 | (2, 1, 0), (3, 1, 0) | 0/2 |
| anti_queue@manifest | 2 | (2, 1, 0), (3, 2, 0) | 0/2 |
| anti_rating | 2 | (3, 1, 0) | 0/2 |
| anti_renewal | 2 | (2, 2, 0), (3, 2, 0) | 0/2 |
| anti_second_bait | 2 | (2, 1, 0) | 0/2 |
| anti_tail | 2 | (2, 1, 0), (3, 1, 0) | 0/2 |
| auction_spoiler | 2 | (2, 1, 2), (3, 1, 2) | 1/2 |
| auction_whale | 2 | (3, 0, 2) | 2/2 |
| blind_astra | 2 | (1, 1, 0), (1, 1, 1) | 0/2 |
| blind_opus | 1 | (3, 0, 1) | 0/1 |
| blind_sol | 1 | (1, 1, 1) | 0/1 |
| capacity_buyer | 1 | (1, 1, 2) | 0/1 |
| cheap_drill_lock | 1 | (1, 0, 0) | 1/1 |
| deadline_sniper | 1 | (2, 1, 2) | 1/1 |
| drill_hoarder | 1 | (1, 1, 2) | 0/1 |
| edge_class_position | 1 | (2, 1, 0) | 0/1 |
| edge_coast | 1 | (2, 1, 0) | 0/1 |
| edge_first_till | 1 | (2, 1, 0) | 0/1 |
| edge_growth_term | 1 | (2, 1, 0) | 0/1 |
| edge_headroom | 1 | (2, 1, 0) | 0/1 |
| edge_local_receipts | 1 | (2, 1, 0) | 0/1 |
| edge_passed_lots | 2 | (2, 1, 0), (3, 1, 0) | 0/2 |
| edge_portfolio | 2 | (2, 1, 0) | 0/2 |
| edge_price_impact | 2 | (2, 1, 0) | 0/2 |
| edge_priority_ladder | 2 | (2, 1, 0) | 0/2 |
| edge_quiet_close | 2 | (2, 1, 0) | 0/2 |
| edge_rating_upside | 2 | (2, 1, 0) | 0/2 |
| edge_refinance | 2 | (2, 1, 0) | 0/2 |
| edge_refinance_portfolio | 2 | (2, 1, 0) | 0/2 |
| edge_refund_float | 2 | (2, 1, 0) | 0/2 |
| edge_release_wave | 2 | (2, 1, 0) | 0/2 |
| edge_runway | 2 | (2, 1, 0) | 0/2 |
| edge_selective_second | 2 | (2, 1, 0) | 0/2 |
| edge_selective_twin_ladder | 2 | (2, 1, 0) | 0/2 |
| edge_sister_quote | 2 | (2, 1, 0) | 0/2 |
| edge_spare_drill | 2 | (2, 1, 0) | 0/2 |
| edge_supply_frontier | 2 | (2, 1, 0) | 0/2 |
| edge_twin_bid | 2 | (2, 1, 0) | 0/2 |
| edge_twin_ladder | 2 | (2, 1, 0) | 0/2 |
| edge_wallet_option | 2 | (2, 1, 0), (3, 1, 0) | 0/2 |
| g00c9fe83322e | 2 | (0, 0, 1) | 0/2 |
| g030e3b4abc2f | 1 | (2, 1, 0) | 0/1 |
| g03c58a340761 | 2 | (3, 0, 0), (3, 0, 2) | 2/2 |
| g0fd5636ff155 | 1 | (2, 0, 1) | 1/1 |
| g11e56d93c217 | 2 | (0, 0, 2), (0, 1, 2) | 1/2 |
| g1a58e7ec7a21 | 2 | (3, 0, 0), (3, 1, 0) | 1/2 |
| g2247f909b562 | 2 | (2, 1, 0) | 0/2 |
| g2d1672f5d033 | 2 | (2, 1, 1) | 0/2 |
| g32c7f6b85341 | 2 | (2, 1, 1), (3, 1, 1) | 0/2 |
| g366e78bc209f | 2 | (2, 0, 2), (3, 0, 2) | 2/2 |
| g3c4b2a6c60d1 | 1 | (2, 0, 2) | 1/1 |
| g44fa8dd4361d | 1 | (3, 0, 1) | 0/1 |
| g4d7230b38338 | 2 | (2, 0, 2) | 2/2 |
| g548118087c00 | 1 | (2, 1, 1) | 0/1 |
| g573158ce2e37 | 2 | (3, 1, 1) | 0/2 |
| g5738970dd244 | 1 | (3, 1, 0) | 0/1 |
| g6b70eaab3391 | 2 | (2, 0, 0), (2, 1, 0) | 1/2 |
| g6c134da1d163 | 2 | (0, 0, 0), (0, 1, 0) | 1/2 |
| g6caf6fabed71 | 1 | (2, 0, 1) | 1/1 |
| g70d520edd699 | 1 | (2, 1, 1) | 0/1 |
| g71d51765a0e9 | 2 | (0, 0, 0), (0, 0, 2) | 1/2 |
| g8373cd3740b2 | 1 | (2, 1, 1) | 0/1 |
| g845bf5b5d49c | 2 | (3, 0, 1) | 0/2 |
| g887a38bdce64 | 2 | (2, 0, 0), (2, 0, 1) | 2/2 |
| g8c3614cc8ba6 | 2 | (2, 1, 0) | 0/2 |
| g8ed7f423a44f | 2 | (2, 0, 0), (2, 1, 0) | 1/2 |
| g940fae7ccdd9 | 2 | (0, 1, 0) | 0/2 |
| g9cfc00455fe4 | 1 | (0, 1, 1) | 0/1 |
| ga1d0a33be463 | 1 | (0, 0, 0) | 1/1 |
| ga2e25da13fa7 | 2 | (0, 1, 1) | 0/2 |
| ga41b7a6ca6f2 | 1 | (2, 0, 1) | 1/1 |
| gaaf143304ff3 | 2 | (0, 1, 1) | 0/2 |
| gacd5d7721a63 | 2 | (0, 0, 0), (0, 1, 0) | 1/2 |
| gb1f26448dc09 | 1 | (3, 1, 1) | 0/1 |
| gb5234411407f | 2 | (2, 0, 0), (3, 0, 0) | 2/2 |
| gbcc39d159a4a | 2 | (0, 0, 1), (0, 1, 1) | 0/2 |
| gc9643d1c26d7 | 2 | (2, 0, 1) | 2/2 |
| gcd4b7930bac0 | 2 | (2, 1, 1) | 0/2 |
| gd2d9019fb263 | 2 | (2, 1, 0) | 0/2 |
| gf14ff729747f | 2 | (0, 1, 1) | 0/2 |
| idle | 2 | (0, 0, 0), (0, 1, 0) | 1/2 |
| late_starter | 2 | (1, 1, 2) | 0/2 |
| monopoly_fixed | 2 | (1, 1, 2) | 0/2 |
| ours | 2 | (2, 1, 0) | 0/2 |
| ours_opus1 | 1 | (2, 1, 0) | 0/1 |
| ours_v0 | 1 | (2, 1, 0) | 0/1 |
| ours_v1 | 1 | (2, 1, 0) | 0/1 |
| ours_v2 | 1 | (2, 1, 0) | 0/1 |
| parallel_fallback | 1 | (2, 1, 2) | 1/1 |
| price_dumper | 1 | (1, 0, 3) | 1/1 |
| random_bot | 1 | (2, 1, 3) | 0/1 |
| rating_drain | 1 | (1, 1, 3) | 0/1 |
| rating_raid | 1 | (1, 1, 2) | 0/1 |
| reference | 1 | (0, 1, 2) | 1/1 |
| reputation_buyer | 1 | (1, 1, 2) | 0/1 |
| rival_best | 1 | (3, 1, 0) | 0/1 |
| undercutter | 1 | (1, 1, 3) | 0/1 |
| zone_follower | 2 | (1, 0, 3) | 2/2 |

## Observable switch rules

| Condition | Switch | Option | Pairs | Mean ratio gain | 95% half-width |
|---|---|---|---|---|---|
| list capacity/population ≥ 1 | auction_model | ours | 4 | 0.305 | 0.245 |
| outposts/team < 2 | auction_model | ours | 4 | 0.305 | 0.245 |
| public rival prices hidden | auction_model | ours | 4 | 0.305 | 0.245 |
| list capacity/population ≥ 1 | sites | portfolio | 4 | 0.290 | 0.200 |
| outposts/team < 2 | sites | portfolio | 4 | 0.290 | 0.200 |
| public rival prices hidden | sites | portfolio | 4 | 0.290 | 0.200 |

## Strategy lookup

| ID | Fixed policy or non-default genes |
|---|---|
| anti_auction_cap | {"fixed":"anti_auction_cap"} |
| anti_auction_cap@manifest | {"fixed":"anti_auction_cap@manifest"} |
| anti_capacity | {"fixed":"anti_capacity"} |
| anti_demand_band | {"fixed":"anti_demand_band"} |
| anti_dump | {"fixed":"anti_dump"} |
| anti_dump@manifest | {"fixed":"anti_dump@manifest"} |
| anti_parallel_fallback | {"fixed":"anti_parallel_fallback"} |
| anti_price_signal | {"fixed":"anti_price_signal"} |
| anti_qualification | {"fixed":"anti_qualification"} |
| anti_queue | {"fixed":"anti_queue"} |
| anti_queue@manifest | {"fixed":"anti_queue@manifest"} |
| anti_rating | {"fixed":"anti_rating"} |
| anti_renewal | {"fixed":"anti_renewal"} |
| anti_second_bait | {"fixed":"anti_second_bait"} |
| anti_tail | {"fixed":"anti_tail"} |
| auction_spoiler | {"fixed":"auction_spoiler"} |
| auction_whale | {"fixed":"auction_whale"} |
| blind_astra | {"fixed":"blind_astra"} |
| blind_opus | {"fixed":"blind_opus"} |
| blind_sol | {"fixed":"blind_sol"} |
| capacity_buyer | {"fixed":"capacity_buyer"} |
| cheap_drill_lock | {"fixed":"cheap_drill_lock"} |
| deadline_sniper | {"fixed":"deadline_sniper"} |
| drill_hoarder | {"fixed":"drill_hoarder"} |
| edge_class_position | {"fixed":"edge_class_position"} |
| edge_coast | {"fixed":"edge_coast"} |
| edge_first_till | {"fixed":"edge_first_till"} |
| edge_growth_term | {"fixed":"edge_growth_term"} |
| edge_headroom | {"fixed":"edge_headroom"} |
| edge_local_receipts | {"fixed":"edge_local_receipts"} |
| edge_passed_lots | {"fixed":"edge_passed_lots"} |
| edge_portfolio | {"fixed":"edge_portfolio"} |
| edge_price_impact | {"fixed":"edge_price_impact"} |
| edge_priority_ladder | {"fixed":"edge_priority_ladder"} |
| edge_quiet_close | {"fixed":"edge_quiet_close"} |
| edge_rating_upside | {"fixed":"edge_rating_upside"} |
| edge_refinance | {"fixed":"edge_refinance"} |
| edge_refinance_portfolio | {"fixed":"edge_refinance_portfolio"} |
| edge_refund_float | {"fixed":"edge_refund_float"} |
| edge_release_wave | {"fixed":"edge_release_wave"} |
| edge_runway | {"fixed":"edge_runway"} |
| edge_selective_second | {"fixed":"edge_selective_second"} |
| edge_selective_twin_ladder | {"fixed":"edge_selective_twin_ladder"} |
| edge_sister_quote | {"fixed":"edge_sister_quote"} |
| edge_spare_drill | {"fixed":"edge_spare_drill"} |
| edge_supply_frontier | {"fixed":"edge_supply_frontier"} |
| edge_twin_bid | {"fixed":"edge_twin_bid"} |
| edge_twin_ladder | {"fixed":"edge_twin_ladder"} |
| edge_wallet_option | {"fixed":"edge_wallet_option"} |
| g0048d68f9e7c | {"fine":{"bid_guard_ms":150,"first_cap":0.4,"second_cap":0.21,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"open_cap","contract_split":"release","cover":"high","edge_growth_term":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_twin_bid":"on","horizon":"short","lines":"long","miss":"expiry","offer":"list","prepay":"high","reserve":"low","tail":"ordinary","term":"short","trade_model":"blind_opus","value":"population"}} |
| g00c9fe83322e | {"fine":{"bid_guard_ms":150,"first_cap":0.35,"second_cap":0.57,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"steps","blocked":"queue","edge_local_receipts":"on","edge_price_impact":"on","edge_refinance":"on","edge_release_wave":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"long","id_gap":"priority","lines":"overlap","offer":"list","plateau":"on","price":"average","rating":"fulfil","reserve":"low","route":"single","tail":"sell_down","term":"middle","trade_model":"blind_opus","value":"population"}} |
| g0105f7649705 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","first_cap":"low","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| g0171a479b545 | {"fine":{"bid_guard_ms":250,"first_cap":0.34,"second_cap":0.44,"site_quantile":0.7,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g02c2067ef8ea | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| g02e4f442ffab | {"fine":{"bid_guard_ms":150,"first_cap":0.33,"second_cap":0.08,"site_quantile":0.8,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g030e3b4abc2f | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| g030efc8a7a2d | {"fine":{"bid_guard_ms":100,"first_cap":0.31,"second_cap":0.75,"site_quantile":0.4,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g03ab7fe2cb7b | {"genes":{"tail":"sell_down"}} |
| g03c58a340761 | {"fine":{"bid_guard_ms":150,"first_cap":0.38,"second_cap":0.96,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"late","contract_split":"release","cover":"low","edge_local_receipts":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"infer","id_gap":"priority","lines":"long","miss":"expiry","offer":"plus_one","plateau":"on","price":"premium","rating":"none","reserve":"medium","tail":"payback","term":"short","trade_model":"reference","value":"population"}} |
| g042f4faf7cd4 | {"fine":{"bid_guard_ms":700,"first_cap":0.65,"second_cap":0.98,"site_quantile":0.9,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g04bc4f148a6b | {"fine":{"bid_guard_ms":450,"first_cap":0.8,"second_cap":0.36,"site_quantile":0.1,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g05924094541e | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","sites":"one","tail":"payback","term":"middle","value":"population"}} |
| g0605fe721f1a | {"genes":{"sites":"two"}} |
| g06265f428fd6 | {"genes":{"auction_model":"blind_sol"}} |
| g063166d72a3f | {"fine":{"bid_guard_ms":100,"first_cap":0.98,"second_cap":0.02,"site_quantile":0.1,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g06ffe78bc83d | {"fine":{"bid_guard_ms":450,"first_cap":0.12,"second_cap":0.55,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g07196ef188c7 | {"fine":{"bid_guard_ms":250,"first_cap":0.08,"second_cap":0.09,"site_quantile":0.9,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g071cac3bd3f1 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","insurance":"off","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| g0720df65592d | {"fine":{"bid_guard_ms":700,"first_cap":0.75,"second_cap":0.72,"site_quantile":0.2,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g0743f591c41a | {"genes":{"value":"share"}} |
| g07e03b52382f | {"fine":{"bid_guard_ms":150,"first_cap":0.77,"second_cap":0.49,"site_quantile":0.9,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g086a29e4a1a1 | {"fine":{"bid_guard_ms":700,"first_cap":0.95,"second_cap":0.52,"site_quantile":0.6,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g08aff9fc2b87 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| g091aeed7dc22 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_passed_lots":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| g09616623a0d9 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_quiet_close":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| g0964645c2ae8 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_passed_lots":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| g09ad7466855a | {"fine":{"bid_guard_ms":250,"first_cap":0.02,"second_cap":0.32,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g0a1493e4d657 | {"genes":{"edge_sister_quote":"on"}} |
| g0ad46ca2aeac | {"genes":{"edge_refund_float":"on"}} |
| g0ba4244c3210 | {"fine":{"bid_guard_ms":450,"first_cap":0.32,"second_cap":0.18,"site_quantile":0.7,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g0bc3f2888998 | {"fine":{"bid_guard_ms":100,"first_cap":0.49,"second_cap":0.37,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g0cb9a3856697 | {"fine":{"bid_guard_ms":150,"first_cap":0.75,"second_cap":0.15,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g0db4229948d3 | {"genes":{"price":"undercut"}} |
| g0e607eab7b6f | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| g0f1f108e1dd2 | {"genes":{"price":"midpoint"}} |
| g0f5ee06ebdbe | {"genes":{"rating":"fulfil"}} |
| g0f66ab93cb13 | {"genes":{"rating":"none"}} |
| g0fd5636ff155 | {"fine":{"bid_guard_ms":150,"first_cap":0.4,"second_cap":0.21,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"open_cap","contract_split":"release","cover":"high","edge_headroom":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","lines":"long","miss":"expiry","offer":"premium","plateau":"on","prepay":"low","price":"midpoint","rating":"first50","reserve":"low","tail":"sell_down","trade_model":"blind_opus","value":"population"}} |
| g104ccc989b8f | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"auction_model":"blind_astra","bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| g105b02648d0a | {"genes":{"edge_coast":"on","edge_sister_quote":"on","empty_step":"harvest","plateau":"on","price":"undercut","value":"population"}} |
| g108271f98397 | {"genes":{"blocked":"queue","cover":"high","edge_growth_term":"on","edge_local_receipts":"on","edge_refinance":"on","edge_refund_float":"on","edge_sister_quote":"on","edge_spare_drill":"on","horizon":"long","id_gap":"priority","lines":"rolling","miss":"expiry","offer":"list","plateau":"on","prepay":"high","price":"premium","rating":"none","reserve":"high","tail":"sell_down","term":"short","trade_model":"blind_astra","value":"population"}} |
| g1135948b3515 | {"genes":{"edge_refinance":"on"}} |
| g11e56d93c217 | {"fine":{"bid_guard_ms":150,"first_cap":0.2,"second_cap":0.64,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"steps","contract_split":"release","cover":"low","edge_headroom":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_release_wave":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","lines":"long","miss":"expiry","offer":"premium","prepay":"low","rating":"first100","reserve":"medium","trade_model":"reference","value":"population"}} |
| g11ed910eebb3 | {"fine":{"bid_guard_ms":250,"first_cap":0.11,"second_cap":0.38,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g122e0e95652c | {"fine":{"bid_guard_ms":450,"first_cap":0.02,"second_cap":0.32,"site_quantile":0.4,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g1268421dc304 | {"genes":{"edge_passed_lots":"on"}} |
| g131ad1331ea2 | {"fine":{"bid_guard_ms":100,"first_cap":0.14,"second_cap":0.87,"site_quantile":0.9,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g13683634c690 | {"fine":{"bid_guard_ms":100,"first_cap":0.7,"second_cap":0.31,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g13925ddff1c4 | {"genes":{"edge_supply_frontier":"on"}} |
| g139a56360903 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","capped_leader":"pass","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| g13a7561cfd44 | {"fine":{"bid_guard_ms":100,"first_cap":0.46,"second_cap":0.99,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g14878a8029cd | {"genes":{"edge_supply_frontier":"on","lots":"surplus"}} |
| g15054795c300 | {"fine":{"bid_guard_ms":700,"first_cap":0.42,"second_cap":0.47,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g15471340a24d | {"fine":{"bid_guard_ms":150,"first_cap":0.84,"second_cap":0.88,"site_quantile":0.1,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g1609c0d79fa8 | {"genes":{"trade_model":"blind_sol"}} |
| g1633da53e0d1 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","edge_wallet_option":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| g1643bfc293c6 | {"fine":{"bid_guard_ms":150,"first_cap":0.45,"second_cap":0.86,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g169da9afaefb | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_rating_upside":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| g17c2874d8598 | {"fine":{"bid_guard_ms":150,"first_cap":0.2,"second_cap":0.64,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"steps","blocked":"queue","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_refinance":"on","edge_release_wave":"on","edge_twin_bid":"on","horizon":"long","id_gap":"priority","lines":"overlap","offer":"plus_one","plateau":"on","prepay":"low","price":"clear","rating":"first100","reserve":"low","route":"single","term":"short","trade_model":"blind_opus","value":"population"}} |
| g18b5563f6443 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_rating_upside":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| g195c42c9be8a | {"genes":{"class_position":"protect"}} |
| g19ae4651ce56 | {"fine":{"bid_guard_ms":700,"first_cap":0.62,"second_cap":0.04,"site_quantile":0.3,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g1a40f9b7b2f8 | {"genes":{"route":"spread"}} |
| g1a58e7ec7a21 | {"fine":{"bid_guard_ms":150,"first_cap":0.38,"second_cap":0.96,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"late","edge_local_receipts":"on","edge_price_impact":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"long","offer":"plus_one","plateau":"on","prepay":"low","price":"average","rating":"fulfil","route":"single","tail":"sell_down","term":"short","value":"population"}} |
| g1b0cab3d177f | {"fine":{"bid_guard_ms":250,"first_cap":0.87,"second_cap":0.26,"site_quantile":0.0,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g1ba96cc5925a | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"queue","cover":"high","edge_growth_term":"on","edge_refinance":"on","edge_refund_float":"on","edge_runway":"on","edge_spare_drill":"on","edge_twin_bid":"on","id_gap":"priority","lines":"rolling","miss":"expiry","offer":"premium","prepay":"medium","reserve":"high","tail":"payback","term":"longest","trade_model":"blind_astra","value":"population"}} |
| g1d0952a03059 | {"fine":{"bid_guard_ms":700,"first_cap":0.42,"second_cap":0.47,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","cover":"high","edge_coast":"on","edge_growth_term":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"long","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","prepay":"high","price":"midpoint","rating":"fulfil","tail":"sell_down","term":"short","trade_model":"blind_sol","value":"population"}} |
| g1d0aacc4e798 | {"genes":{"class_position":"already_dnq","edge_supply_frontier":"on"}} |
| g1d305d336a55 | {"genes":{"first_cap":"high"}} |
| g1dfae1397340 | {"genes":{"horizon":"infer"}} |
| g1e86d261a240 | {"fine":{"bid_guard_ms":150,"first_cap":0.4,"second_cap":0.21,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"open_cap","contract_split":"release","cover":"low","edge_local_receipts":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"long","id_gap":"priority","lines":"long","miss":"expiry","plateau":"on","price":"premium","rating":"none","reserve":"medium","trade_model":"reference","value":"population"}} |
| g1e8df7ce0b66 | {"fine":{"bid_guard_ms":100,"first_cap":0.47,"second_cap":0.11,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g1fb1b0055e46 | {"fine":{"bid_guard_ms":450,"first_cap":0.79,"second_cap":0.83,"site_quantile":0.0,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g20256208266c | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","first_cap":"low","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| g203dd5201bd5 | {"fine":{"bid_guard_ms":700,"first_cap":0.42,"second_cap":0.47,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","blocked":"queue","contract_split":"release","edge_growth_term":"on","edge_headroom":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_runway":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","lines":"long","miss":"wait","offer":"premium","prepay":"medium","rating":"first100","reserve":"medium","tail":"sell_down","term":"longest","trade_model":"reference","value":"population"}} |
| g20ae96d40045 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_first_till":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| g20e000be490e | {"fine":{"bid_guard_ms":450,"first_cap":0.17,"second_cap":0.25,"site_quantile":0.8,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g21888b23ea30 | {"fine":{"bid_guard_ms":150,"first_cap":0.69,"second_cap":0.14,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g2247f909b562 | {"fine":{"bid_guard_ms":450,"first_cap":0.31,"second_cap":0.05,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_coast":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"premium","plateau":"on","prepay":"low","price":"undercut","reserve":"high","tail":"sell_down","value":"population"}} |
| g22efe93d296c | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","class_position":"catch_up","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| g234bf6078de9 | {"fine":{"bid_guard_ms":100,"first_cap":0.06,"second_cap":0.54,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g24e04d2e1893 | {"genes":{"contract_split":"release","cover":"low","edge_priority_ladder":"on","edge_refinance":"on","edge_release_wave":"on","edge_spare_drill":"on","id_gap":"priority","lines":"long","miss":"expiry","reserve":"medium","trade_model":"reference","value":"population"}} |
| g255e3c4fa35a | {"genes":{"auction_model":"blind_astra"}} |
| g25a7de29ce6b | {"fine":{"bid_guard_ms":150,"first_cap":0.2,"second_cap":0.64,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g26630922b126 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| g268356c782ba | {"fine":{"bid_guard_ms":150,"first_cap":0.29,"second_cap":0.41,"site_quantile":0.2,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g273209dee1b4 | {"genes":{"first_cap":"low"}} |
| g2748f1f4e4a8 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","blocked":"wait","contract_split":"release","cover":"medium","edge_growth_term":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_twin_bid":"on","empty_step":"harvest","lines":"rolling","miss":"wait","offer":"list","plateau":"on","prepay":"high","price":"average","rating":"fulfil","reserve":"high","tail":"ordinary","term":"short","trade_model":"blind_astra","value":"population"}} |
| g275a48312a89 | {"genes":{"edge_refinance":"on","id_gap":"priority"}} |
| g27697c529bd7 | {"fine":{"bid_guard_ms":250,"first_cap":0.26,"second_cap":0.91,"site_quantile":0.7,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g2781288766b7 | {"genes":{"blocked":"queue","cover":"high","edge_refinance":"on","edge_refund_float":"on","edge_spare_drill":"on","id_gap":"priority","lines":"rolling","miss":"expiry","reserve":"high","trade_model":"blind_astra","value":"population"}} |
| g27c7d0afda06 | {"fine":{"bid_guard_ms":150,"first_cap":0.71,"second_cap":0.2,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g27ed56468b4d | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_passed_lots":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| g28bc7fb25d62 | {"fine":{"bid_guard_ms":250,"first_cap":0.26,"second_cap":0.41,"site_quantile":0.7,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g28f4f8b0b2a0 | {"genes":{"edge_rating_upside":"on"}} |
| g28ff0ac8eb05 | {"genes":{"edge_priority_ladder":"on"}} |
| g2b517deaf5e8 | {"genes":{"bid":"steps"}} |
| g2b8067024bb7 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","term":"middle"}} |
| g2b8d4bbefa8a | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"auction_model":"blind_astra","bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| g2c4be32b89c9 | {"fine":{"bid_guard_ms":100,"first_cap":0.27,"second_cap":0.07,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g2c60d302408f | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","offer":"list","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| g2c930462ed8a | {"fine":{"bid_guard_ms":450,"first_cap":0.89,"second_cap":0.51,"site_quantile":0.7,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g2d1672f5d033 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| g2d86f72b5baf | {"genes":{"capped_leader":"pass"}} |
| g2ddfb2ed1170 | {"genes":{"offer":"list","route":"single"}} |
| g2e6d4794aa35 | {"fine":{"bid_guard_ms":100,"first_cap":0.82,"second_cap":0.33,"site_quantile":0.6,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g2f0305a7275c | {"fine":{"bid_guard_ms":700,"first_cap":0.42,"second_cap":0.47,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","blocked":"queue","cover":"high","edge_headroom":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_refinance":"on","edge_refund_float":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","lines":"rolling","miss":"expiry","plateau":"on","price":"midpoint","rating":"first50","reserve":"high","tail":"sell_down","trade_model":"blind_astra","value":"population"}} |
| g3063a9537f75 | {"genes":{"edge_headroom":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_sister_quote":"on","empty_step":"harvest","plateau":"on","price":"midpoint","rating":"first50","value":"population"}} |
| g30f92f3c45d6 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","contract_split":"release","cover":"high","edge_coast":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","lines":"long","miss":"expiry","offer":"premium","plateau":"on","prepay":"low","price":"undercut","reserve":"low","tail":"ordinary","trade_model":"blind_opus","value":"population"}} |
| g311a946e5de3 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","class_position":"catch_up","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| g31bbf9074173 | {"fine":{"bid_guard_ms":150,"first_cap":0.4,"second_cap":0.21,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"open_cap","blocked":"queue","contract_split":"release","edge_coast":"on","edge_growth_term":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","lines":"long","miss":"wait","plateau":"on","prepay":"high","price":"undercut","reserve":"medium","route":"single","tail":"payback","term":"middle","trade_model":"reference","value":"population"}} |
| g31fdc431bd73 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","insurance":"off","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| g32c7f6b85341 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","cover":"high","edge_coast":"on","edge_growth_term":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","lines":"overlap","miss":"wait","offer":"premium","plateau":"on","prepay":"medium","price":"undercut","term":"longest","trade_model":"blind_sol","value":"population"}} |
| g32d937445553 | {"genes":{"edge_twin_bid":"on"}} |
| g362def8757a2 | {"genes":{"second_cap":"medium"}} |
| g366e78bc209f | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","contract_split":"release","cover":"low","edge_growth_term":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_release_wave":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"long","miss":"expiry","prepay":"high","reserve":"medium","route":"single","tail":"ordinary","term":"middle","trade_model":"reference","value":"population"}} |
| g37f082f1abbf | {"genes":{"offer":"list"}} |
| g3813daf2c8e9 | {"fine":{"bid_guard_ms":150,"first_cap":0.12,"second_cap":0.61,"site_quantile":0.9,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g3841bc62f185 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","prepay":"low","price":"premium","rating":"none","term":"short","value":"population"}} |
| g3865f1d3f6fb | {"fine":{"bid_guard_ms":150,"first_cap":0.68,"second_cap":0.82,"site_quantile":0.3,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g3878fafe0a89 | {"genes":{"edge_local_receipts":"on","rating":"none"}} |
| g38bfb78e3d6f | {"fine":{"bid_guard_ms":150,"first_cap":0.35,"second_cap":0.57,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"steps","blocked":"wait","contract_split":"release","cover":"medium","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_runway":"on","edge_twin_bid":"on","horizon":"long","lines":"rolling","miss":"wait","offer":"plus_one","plateau":"on","price":"clear","rating":"first100","reserve":"high","term":"short","trade_model":"blind_astra","value":"population"}} |
| g393e5dc80a4f | {"fine":{"bid_guard_ms":700,"first_cap":0.13,"second_cap":0.74,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g39775eecf605 | {"genes":{"edge_growth_term":"on","edge_runway":"on","prepay":"medium","term":"middle","value":"population"}} |
| g39b33388c040 | {"genes":{"auction_model":"reference","insurance":"early"}} |
| g39e7781cf5e4 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_supply_frontier":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| g3b947e8431c1 | {"fine":{"bid_guard_ms":150,"first_cap":0.2,"second_cap":0.64,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"steps","contract_split":"release","cover":"low","edge_growth_term":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_release_wave":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"long","id_gap":"priority","lines":"long","miss":"expiry","offer":"list","plateau":"on","prepay":"high","price":"average","rating":"fulfil","reserve":"medium","tail":"sell_down","term":"short","trade_model":"reference","value":"population"}} |
| g3bcbb1b23b48 | {"fine":{"bid_guard_ms":250,"first_cap":0.0,"second_cap":0.53,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g3c4b2a6c60d1 | {"fine":{"bid_guard_ms":450,"first_cap":0.31,"second_cap":0.05,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"late","contract_split":"release","cover":"low","edge_growth_term":"on","edge_headroom":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","lines":"long","miss":"expiry","offer":"premium","plateau":"on","prepay":"medium","price":"midpoint","rating":"first50","reserve":"medium","term":"longest","trade_model":"reference","value":"population"}} |
| g3cb4fe6de89c | {"fine":{"bid_guard_ms":150,"first_cap":0.49,"second_cap":0.78,"site_quantile":0.3,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g3d4b9ff7b65f | {"genes":{"price":"average"}} |
| g3d8f4cc3efa5 | {"fine":{"bid_guard_ms":250,"first_cap":0.57,"second_cap":0.12,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g3db5614346d0 | {"fine":{"bid_guard_ms":700,"first_cap":0.41,"second_cap":0.34,"site_quantile":0.6,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g3dbdd4fc29a8 | {"genes":{"horizon":"infer","tail":"payback","value":"population"}} |
| g3dbe9b73cc5b | {"genes":{"edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","plateau":"on","price":"clear","rating":"first100","value":"population"}} |
| g3e7b98b2bec4 | {"genes":{"edge_runway":"on"}} |
| g3eb814158970 | {"genes":{"trade_model":"blind_opus"}} |
| g3f2abe19ce11 | {"fine":{"bid_guard_ms":250,"first_cap":0.59,"second_cap":0.66,"site_quantile":0.4,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g3f9614bf37e7 | {"fine":{"bid_guard_ms":250,"first_cap":0.54,"second_cap":0.62,"site_quantile":0.0,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g40c22d1ec1b2 | {"genes":{"edge_refund_float":"on","miss":"expiry"}} |
| g41a652322aa4 | {"fine":{"bid_guard_ms":100,"first_cap":0.16,"second_cap":0.12,"site_quantile":0.9,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g42b433aa776e | {"genes":{"second_cap":"low"}} |
| g42cad711992d | {"fine":{"bid_guard_ms":150,"first_cap":0.4,"second_cap":0.21,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"open_cap","blocked":"wait","contract_split":"release","cover":"medium","edge_growth_term":"on","edge_headroom":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","lines":"rolling","miss":"wait","offer":"premium","prepay":"medium","rating":"first100","reserve":"high","tail":"sell_down","term":"longest","trade_model":"blind_astra","value":"population"}} |
| g42ddb7ccfccf | {"genes":{"edge_growth_term":"on","term":"longest"}} |
| g435a081c7fee | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","lots":"early","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| g43ff3f48d6c1 | {"fine":{"bid_guard_ms":150,"first_cap":0.22,"second_cap":0.23,"site_quantile":0.1,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g44e80d001273 | {"fine":{"bid_guard_ms":700,"first_cap":0.42,"second_cap":0.47,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","contract_split":"release","cover":"low","edge_local_receipts":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_release_wave":"on","edge_runway":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"short","id_gap":"priority","lines":"long","miss":"expiry","offer":"list","plateau":"on","price":"average","rating":"fulfil","reserve":"medium","route":"single","tail":"ordinary","term":"middle","trade_model":"reference","value":"population"}} |
| g44fa8dd4361d | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","blocked":"queue","edge_headroom":"on","edge_refinance":"on","edge_release_wave":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","lines":"overlap","offer":"premium","prepay":"low","rating":"first100","reserve":"low","tail":"sell_down","trade_model":"blind_opus","value":"population"}} |
| g44fb064a0cd9 | {"fine":{"bid_guard_ms":450,"first_cap":0.74,"second_cap":0.99,"site_quantile":0.3,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g45450ebd25e1 | {"genes":{"offer":"plus_one"}} |
| g464e2939ca78 | {"fine":{"bid_guard_ms":100,"first_cap":0.03,"second_cap":0.03,"site_quantile":0.0,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g46b1c9f55125 | {"genes":{"edge_spare_drill":"on"}} |
| g46b21539295f | {"genes":{"blocked":"queue","edge_refinance":"on","edge_release_wave":"on","id_gap":"priority","lines":"overlap","reserve":"low","trade_model":"blind_opus","value":"population"}} |
| g4724b0fe46f6 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","prepay":"low","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| g4810688d38cc | {"fine":{"bid_guard_ms":450,"first_cap":0.94,"second_cap":0.35,"site_quantile":0.4,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g4958ce47e62b | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| g4974134c0609 | {"genes":{"lines":"overlap"}} |
| g4987a73bbaa2 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_first_till":"on","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| g4ac34b0fb1d9 | {"fine":{"bid_guard_ms":150,"first_cap":0.35,"second_cap":0.57,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"steps","edge_headroom":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","offer":"premium","plateau":"on","prepay":"low","price":"midpoint","rating":"first50","tail":"payback","value":"population"}} |
| g4b308b1798c2 | {"genes":{"first_cap":"medium","insurance":"off"}} |
| g4b97da6c2fde | {"genes":{"tail":"ordinary","value":"population"}} |
| g4c4351845647 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","capped_leader":"pass","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| g4d7230b38338 | {"genes":{"blocked":"queue","contract_split":"release","edge_priority_ladder":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_runway":"on","edge_spare_drill":"on","horizon":"short","lines":"long","miss":"wait","offer":"list","reserve":"medium","route":"single","tail":"ordinary","term":"middle","trade_model":"reference","value":"population"}} |
| g4d8933c2663a | {"fine":{"bid_guard_ms":700,"first_cap":0.58,"second_cap":0.53,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g4dba6d011e7d | {"genes":{"edge_local_receipts":"on","edge_sister_quote":"on","plateau":"on","price":"premium","rating":"none","value":"population"}} |
| g4e70f5fcfb1b | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","second_cap":"low","tail":"payback","term":"middle","value":"population"}} |
| g4e884445f747 | {"genes":{"tail":"payback"}} |
| g4ee9e818e2a5 | {"fine":{"bid_guard_ms":100,"first_cap":0.3,"second_cap":0.93,"site_quantile":0.7,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g4f0f365499c9 | {"fine":{"bid_guard_ms":250,"first_cap":0.66,"second_cap":0.56,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g50471e1a9a9a | {"genes":{"horizon":"long","tail":"sell_down","value":"population"}} |
| g50ea8e30ddc3 | {"genes":{"class_position":"protect","value":"none"}} |
| g51a3c80c1912 | {"fine":{"bid_guard_ms":700,"first_cap":0.01,"second_cap":0.7,"site_quantile":0.7,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g53c326c07fbc | {"fine":{"bid_guard_ms":450,"first_cap":0.6,"second_cap":0.79,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g53de7a20a190 | {"fine":{"bid_guard_ms":100,"first_cap":0.82,"second_cap":0.62,"site_quantile":0.1,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g54239ac1bc34 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| g548118087c00 | {"fine":{"bid_guard_ms":450,"first_cap":0.31,"second_cap":0.05,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"long","id_gap":"priority","lines":"overlap","miss":"wait","plateau":"on","price":"clear","rating":"first100","trade_model":"blind_sol","value":"population"}} |
| g54a05ae605f3 | {"genes":{"class_position":"protect","first_cap":"medium"}} |
| g5570c56dc85d | {"fine":{"bid_guard_ms":150,"first_cap":0.17,"second_cap":0.39,"site_quantile":0.2,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g55f459033a05 | {"genes":{"insurance":"early"}} |
| g55fb6d317b6f | {"fine":{"bid_guard_ms":450,"first_cap":0.78,"second_cap":0.66,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g569e9feda0e8 | {"fine":{"bid_guard_ms":450,"first_cap":0.0,"second_cap":0.06,"site_quantile":0.0,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g56d730774ba6 | {"genes":{"bid":"late","class_position":"protect"}} |
| g572fa7596b28 | {"genes":{"bid":"open_cap"}} |
| g573158ce2e37 | {"fine":{"bid_guard_ms":150,"first_cap":0.38,"second_cap":0.96,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"late","cover":"high","edge_growth_term":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_release_wave":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","plateau":"on","prepay":"high","price":"average","rating":"fulfil","tail":"payback","term":"short","trade_model":"blind_sol","value":"population"}} |
| g5738970dd244 | {"fine":{"bid_guard_ms":150,"first_cap":0.38,"second_cap":0.96,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"late","edge_coast":"on","edge_growth_term":"on","edge_headroom":"on","edge_price_impact":"on","edge_runway":"on","edge_twin_bid":"on","horizon":"infer","offer":"premium","plateau":"on","prepay":"medium","price":"clear","rating":"first100","tail":"sell_down","term":"longest","value":"population"}} |
| g57cc32fbd113 | {"fine":{"bid_guard_ms":700,"first_cap":0.13,"second_cap":0.74,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","blocked":"queue","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_refinance":"on","edge_refund_float":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"long","id_gap":"priority","lines":"rolling","miss":"expiry","offer":"plus_one","price":"midpoint","rating":"fulfil","reserve":"high","tail":"sell_down","term":"short","trade_model":"blind_astra","value":"population"}} |
| g592d737dcc83 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_rating_upside":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| g5934c37c8c3b | {"genes":{"miss":"wait"}} |
| g59ec96e0d66f | {"fine":{"bid_guard_ms":700,"first_cap":0.6,"second_cap":0.63,"site_quantile":0.1,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g59eeb2e059f7 | {"fine":{"bid_guard_ms":700,"first_cap":0.69,"second_cap":0.95,"site_quantile":0.2,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g5a9328aed044 | {"fine":{"bid_guard_ms":700,"first_cap":0.05,"second_cap":0.37,"site_quantile":0.4,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g5aba28f54a70 | {"genes":{"sites":"one"}} |
| g5b39c343639c | {"fine":{"bid_guard_ms":700,"first_cap":0.8,"second_cap":1.0,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g5c2786c5eb6b | {"fine":{"bid_guard_ms":150,"first_cap":0.38,"second_cap":0.96,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"late","cover":"high","edge_headroom":"on","edge_release_wave":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","lines":"overlap","miss":"wait","offer":"premium","prepay":"low","rating":"first100","tail":"payback","trade_model":"blind_sol","value":"population"}} |
| g5ce958227c1e | {"genes":{"edge_headroom":"on","empty_step":"harvest","rating":"first100","value":"population"}} |
| g5d2bbb82ee7a | {"fine":{"bid_guard_ms":700,"first_cap":0.13,"second_cap":0.74,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","blocked":"queue","contract_split":"release","edge_local_receipts":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"short","lines":"long","miss":"wait","plateau":"on","price":"average","rating":"fulfil","reserve":"medium","tail":"ordinary","trade_model":"reference","value":"population"}} |
| g5d56428f9b4f | {"genes":{"horizon":"short","tail":"ordinary","value":"population"}} |
| g5d83cf31ff4f | {"fine":{"bid_guard_ms":150,"first_cap":0.35,"second_cap":0.57,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"steps","cover":"high","edge_coast":"on","edge_growth_term":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","lines":"overlap","miss":"wait","plateau":"on","prepay":"medium","price":"undercut","tail":"sell_down","term":"middle","trade_model":"blind_sol","value":"population"}} |
| g5e28befb30c6 | {"fine":{"bid_guard_ms":100,"first_cap":0.41,"second_cap":0.43,"site_quantile":0.0,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g5e8b6a337bef | {"genes":{"edge_first_till":"on"}} |
| g5ef2ae487000 | {"fine":{"bid_guard_ms":150,"first_cap":0.67,"second_cap":0.69,"site_quantile":0.2,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g5ef9181c5bc0 | {"genes":{"edge_headroom":"on"}} |
| g5f6f0bd78e0f | {"fine":{"bid_guard_ms":150,"first_cap":0.07,"second_cap":0.97,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g5f86186a431f | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","value":"population"}} |
| g5fbb9b834d9e | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| g6019d07752ba | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.57,"site_quantile":0.3,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g6085087025de | {"genes":{"offer":"list","route":"spread"}} |
| g622573bec584 | {"genes":{"blocked":"queue","contract_split":"release","edge_priority_ladder":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_spare_drill":"on","lines":"long","miss":"wait","reserve":"medium","trade_model":"reference","value":"population"}} |
| g62b4399ecf96 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| g631c68385daf | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g63b2c1344e3c | {"genes":{"edge_growth_term":"on"}} |
| g64d6f784f5d7 | {"fine":{"bid_guard_ms":100,"first_cap":0.09,"second_cap":0.04,"site_quantile":1.0,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g6502b6128526 | {"fine":{"bid_guard_ms":250,"first_cap":0.68,"second_cap":0.98,"site_quantile":0.4,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g655b74d37c8f | {"genes":{"term":"middle"}} |
| g6563ae4228c7 | {"fine":{"bid_guard_ms":150,"first_cap":0.61,"second_cap":0.92,"site_quantile":0.4,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g658d297fc806 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| g65f56af0f95c | {"fine":{"bid_guard_ms":250,"first_cap":0.87,"second_cap":0.17,"site_quantile":0.3,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g672a284f75c5 | {"fine":{"bid_guard_ms":450,"first_cap":0.31,"second_cap":0.05,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_growth_term":"on","edge_local_receipts":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","offer":"list","plateau":"on","prepay":"high","price":"premium","rating":"none","reserve":"high","tail":"ordinary","term":"short","value":"population"}} |
| g6788c068f0c6 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","prepay":"low","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| g6798233a8360 | {"fine":{"bid_guard_ms":450,"first_cap":0.31,"second_cap":0.05,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"late","blocked":"queue","contract_split":"release","edge_local_receipts":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"infer","lines":"long","miss":"wait","offer":"plus_one","plateau":"on","prepay":"low","price":"premium","rating":"none","reserve":"medium","route":"single","tail":"payback","term":"short","trade_model":"reference","value":"population"}} |
| g679b39d7e12f | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","edge_wallet_option":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| g68b37a914601 | {"fine":{"bid_guard_ms":700,"first_cap":0.76,"second_cap":0.32,"site_quantile":0.7,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g69d875993d0b | {"fine":{"bid_guard_ms":450,"first_cap":0.02,"second_cap":0.87,"site_quantile":0.9,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g69e7556ae27f | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","route":"single","tail":"payback","term":"short","value":"population"}} |
| g6a477acf8cc6 | {"genes":{"auction_model":"blind_opus","bid":"late","class_position":"protect","edge_passed_lots":"on","edge_supply_frontier":"on","edge_twin_bid":"on","first_cap":"medium","second_cap":"low","sites":"two","value":"share"}} |
| g6a5d110cafc5 | {"fine":{"bid_guard_ms":700,"first_cap":0.73,"second_cap":0.46,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g6b70eaab3391 | {"genes":{"blocked":"wait","cover":"medium","edge_growth_term":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","id_gap":"priority","offer":"premium","prepay":"medium","reserve":"high","tail":"ordinary","term":"longest","value":"population"}} |
| g6bbd235d18b1 | {"genes":{"second_cap":"medium","sites":"cheap_second"}} |
| g6be3b789f623 | {"fine":{"bid_guard_ms":700,"first_cap":0.08,"second_cap":0.88,"site_quantile":0.8,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g6c0ea742f475 | {"fine":{"bid_guard_ms":100,"first_cap":0.43,"second_cap":0.6,"site_quantile":0.6,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g6c134da1d163 | {"fine":{"bid_guard_ms":150,"first_cap":0.2,"second_cap":0.64,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"steps","blocked":"wait","cover":"medium","edge_growth_term":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","id_gap":"priority","prepay":"medium","reserve":"high","tail":"payback","term":"middle","value":"population"}} |
| g6c19aae173b3 | {"genes":{"blocked":"wait","edge_spare_drill":"on"}} |
| g6c33b5a33e7f | {"genes":{"horizon":"long"}} |
| g6c6efa74dcc4 | {"genes":{"bid":"steps","sites":"cheap_second"}} |
| g6caf6fabed71 | {"genes":{"contract_split":"release","cover":"high","edge_growth_term":"on","edge_headroom":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_runway":"on","empty_step":"harvest","horizon":"infer","lines":"long","miss":"expiry","prepay":"medium","rating":"first100","reserve":"low","tail":"sell_down","term":"middle","trade_model":"blind_opus","value":"population"}} |
| g6d04ef4f4b79 | {"fine":{"bid_guard_ms":450,"first_cap":0.52,"second_cap":0.76,"site_quantile":0.5,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g6d3604da19a6 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| g6d69f16fd163 | {"genes":{"edge_coast":"on"}} |
| g6dcf522df1cf | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","first_cap":"low","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| g6f211ffc4e6e | {"fine":{"bid_guard_ms":150,"first_cap":0.43,"second_cap":0.77,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g6f638b127245 | {"genes":{"lines":"rolling"}} |
| g6f6c5babc21a | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","lots":"early","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| g6fd547d550a3 | {"genes":{"contract_split":"release"}} |
| g701147c87ce2 | {"genes":{"sites":"cheap_second"}} |
| g70bc01c6e8ad | {"fine":{"bid_guard_ms":450,"first_cap":0.57,"second_cap":0.4,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g70d520edd699 | {"genes":{"blocked":"wait","contract_split":"release","cover":"medium","edge_coast":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_sister_quote":"on","empty_step":"harvest","lines":"rolling","miss":"wait","offer":"premium","plateau":"on","prepay":"low","price":"undercut","reserve":"high","tail":"payback","trade_model":"blind_astra","value":"population"}} |
| g71d51765a0e9 | {"fine":{"bid_guard_ms":150,"first_cap":0.35,"second_cap":0.57,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"steps","contract_split":"release","cover":"low","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"infer","id_gap":"priority","lines":"long","miss":"expiry","offer":"plus_one","prepay":"low","price":"midpoint","rating":"fulfil","reserve":"medium","route":"single","tail":"payback","term":"short","trade_model":"reference","value":"population"}} |
| g725bba589bb3 | {"genes":{"class_position":"catch_up"}} |
| g734665209348 | {"fine":{"bid_guard_ms":150,"first_cap":0.38,"second_cap":0.96,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"late","contract_split":"release","cover":"low","edge_coast":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","lines":"long","miss":"expiry","offer":"list","plateau":"on","price":"undercut","reserve":"medium","route":"single","tail":"ordinary","term":"middle","trade_model":"reference","value":"population"}} |
| g74012aecad0d | {"genes":{"contract_split":"release","cover":"high","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","lines":"long","miss":"expiry","reserve":"low","trade_model":"blind_opus","value":"population"}} |
| g746b92b5dc10 | {"genes":{"bid":"late","class_position":"catch_up"}} |
| g749b777b6545 | {"genes":{"trade_model":"reference"}} |
| g756c6ba5d6df | {"genes":{"edge_wallet_option":"on"}} |
| g75908c290e84 | {"fine":{"bid_guard_ms":100,"first_cap":0.63,"second_cap":0.13,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g76220a2189c8 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| g762a24b0083a | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","second_cap":"low","term":"short","value":"population"}} |
| g76369dc9a38d | {"fine":{"bid_guard_ms":150,"first_cap":0.5,"second_cap":0.5,"site_quantile":0.5,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g76ecc2d00fc2 | {"fine":{"bid_guard_ms":250,"first_cap":0.13,"second_cap":0.72,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g7742e5673613 | {"fine":{"bid_guard_ms":250,"first_cap":0.89,"second_cap":0.52,"site_quantile":0.0,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g783a9f07cfdd | {"fine":{"bid_guard_ms":150,"first_cap":0.38,"second_cap":0.96,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g78b736412538 | {"fine":{"bid_guard_ms":700,"first_cap":0.13,"second_cap":0.74,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","contract_split":"release","cover":"low","edge_coast":"on","edge_growth_term":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","lines":"long","miss":"expiry","offer":"list","plateau":"on","prepay":"high","price":"undercut","reserve":"medium","tail":"payback","term":"short","trade_model":"reference","value":"population"}} |
| g79fe8d969de3 | {"genes":{"edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_sister_quote":"on","price":"midpoint","rating":"fulfil","value":"population"}} |
| g7a905bda9d23 | {"genes":{"edge_growth_term":"on","prepay":"high","route":"single","term":"middle","value":"population"}} |
| g7b1a903b3936 | {"genes":{"cover":"high"}} |
| g7bfd85ce6796 | {"fine":{"bid_guard_ms":150,"first_cap":0.55,"second_cap":0.14,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g7c25e0d7f581 | {"fine":{"bid_guard_ms":700,"first_cap":0.63,"second_cap":0.17,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g7c6a21eb63fa | {"fine":{"bid_guard_ms":450,"first_cap":0.85,"second_cap":0.84,"site_quantile":0.1,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g7cb22afe3519 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"auction_model":"blind_astra","bid":"jump","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| g7d093358898e | {"genes":{"miss":"expiry"}} |
| g7d339ce7fdf4 | {"fine":{"bid_guard_ms":450,"first_cap":0.51,"second_cap":0.63,"site_quantile":0.4,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g7e4605afb1b6 | {"genes":{"auction_model":"reference","bid":"open_cap","class_position":"protect","edge_passed_lots":"on","edge_quiet_close":"on","edge_wallet_option":"on","insurance":"off","lots":"late","sites":"cheap_second","value":"none"}} |
| g7ee094334306 | {"fine":{"bid_guard_ms":700,"first_cap":0.3,"second_cap":0.58,"site_quantile":0.4,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g8045cd4bcc61 | {"genes":{"edge_growth_term":"on","offer":"list","prepay":"high","term":"short","value":"population"}} |
| g806e41821c52 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","blocked":"queue","contract_split":"release","edge_growth_term":"on","edge_headroom":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","lines":"long","miss":"wait","plateau":"on","prepay":"medium","price":"midpoint","rating":"first50","reserve":"medium","tail":"ordinary","term":"middle","trade_model":"reference","value":"population"}} |
| g80a3be84b082 | {"genes":{"bid":"steps","first_cap":"medium"}} |
| g80c4c917b36f | {"fine":{"bid_guard_ms":250,"first_cap":0.19,"second_cap":0.73,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g811b47635ae6 | {"fine":{"bid_guard_ms":150,"first_cap":0.62,"second_cap":0.97,"site_quantile":0.3,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g8145393b4a0b | {"genes":{"prepay":"high"}} |
| g8209b1aa0192 | {"genes":{"reserve":"medium"}} |
| g82752b807c1c | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","class_position":"catch_up","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| g8373cd3740b2 | {"fine":{"bid_guard_ms":450,"first_cap":0.31,"second_cap":0.05,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"late","blocked":"queue","cover":"high","edge_growth_term":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_refinance":"on","edge_refund_float":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","lines":"rolling","miss":"expiry","plateau":"on","prepay":"high","price":"average","rating":"fulfil","reserve":"high","route":"single","tail":"payback","term":"middle","trade_model":"blind_astra","value":"population"}} |
| g8420277caf89 | {"fine":{"bid_guard_ms":700,"first_cap":0.42,"second_cap":0.47,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","blocked":"wait","contract_split":"release","cover":"medium","edge_growth_term":"on","edge_local_receipts":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","lines":"rolling","miss":"wait","plateau":"on","prepay":"high","price":"premium","rating":"none","reserve":"high","route":"single","tail":"sell_down","term":"middle","trade_model":"blind_astra","value":"population"}} |
| g844b4a5ca972 | {"fine":{"bid_guard_ms":150,"first_cap":0.58,"second_cap":0.29,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g845bf5b5d49c | {"fine":{"bid_guard_ms":150,"first_cap":0.38,"second_cap":0.96,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"late","blocked":"queue","edge_growth_term":"on","edge_headroom":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_refinance":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","lines":"overlap","plateau":"on","prepay":"medium","price":"midpoint","rating":"first50","reserve":"low","term":"middle","trade_model":"blind_opus","value":"population"}} |
| g847c9708777c | {"fine":{"bid_guard_ms":100,"first_cap":0.04,"second_cap":0.58,"site_quantile":0.9,"twin_discount":0.5},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g848ea671cbba | {"genes":{"price":"clear"}} |
| g8501ec0e03bb | {"fine":{"bid_guard_ms":450,"first_cap":0.84,"second_cap":0.67,"site_quantile":1.0,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g855fe045000f | {"genes":{"edge_release_wave":"on"}} |
| g866cabd92a62 | {"genes":{"auction_model":"blind_sol","second_cap":"high"}} |
| g868e8d21ebfe | {"fine":{"bid_guard_ms":150,"first_cap":0.38,"second_cap":0.96,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"late","blocked":"queue","cover":"high","edge_headroom":"on","edge_refinance":"on","edge_refund_float":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","lines":"rolling","miss":"expiry","offer":"premium","prepay":"low","rating":"first100","reserve":"high","trade_model":"blind_astra","value":"population"}} |
| g8699d5ddc1a2 | {"genes":{"reserve":"high"}} |
| g8731cbae3c4b | {"genes":{"prepay":"medium"}} |
| g87459fafefbd | {"fine":{"bid_guard_ms":700,"first_cap":0.13,"second_cap":0.74,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","blocked":"queue","contract_split":"release","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_spare_drill":"on","edge_twin_bid":"on","lines":"long","miss":"wait","offer":"premium","plateau":"on","prepay":"low","price":"clear","rating":"first100","reserve":"medium","trade_model":"reference","value":"population"}} |
| g874b822f731c | {"fine":{"bid_guard_ms":250,"first_cap":0.71,"second_cap":0.48,"site_quantile":0.8,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g876406a0ab8b | {"genes":{"auction_model":"blind_astra","bid":"jump","edge_twin_bid":"on","first_cap":"high","lots":"late","second_cap":"medium","sites":"cheap_second","value":"population"}} |
| g87dda80e3994 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol"}} |
| g887a38bdce64 | {"fine":{"bid_guard_ms":450,"first_cap":0.31,"second_cap":0.05,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"late","blocked":"queue","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_refinance":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","offer":"plus_one","price":"midpoint","rating":"fulfil","reserve":"low","tail":"ordinary","term":"short","trade_model":"blind_opus","value":"population"}} |
| g88869a8fc20e | {"fine":{"bid_guard_ms":100,"first_cap":0.88,"second_cap":0.34,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g8926d1ef432c | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_first_till":"on","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| g895ea14914a3 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| g89820fa96dfd | {"genes":{"class_position":"protect","edge_passed_lots":"on","first_cap":"high","insurance":"early","lots":"early","second_cap":"medium","sites":"one","value":"population"}} |
| g89dee916b7b2 | {"fine":{"bid_guard_ms":700,"first_cap":0.55,"second_cap":0.25,"site_quantile":0.5,"twin_discount":0.5},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g8bbcd4142f24 | {"genes":{"blocked":"queue","contract_split":"release","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","horizon":"long","lines":"long","miss":"wait","offer":"plus_one","price":"midpoint","rating":"fulfil","reserve":"medium","term":"short","trade_model":"reference","value":"population"}} |
| g8beb431ac097 | {"fine":{"bid_guard_ms":450,"first_cap":0.19,"second_cap":0.51,"site_quantile":0.8,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g8c3614cc8ba6 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| g8cebf89a2504 | {"fine":{"bid_guard_ms":450,"first_cap":0.07,"second_cap":0.71,"site_quantile":0.8,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g8e264cd5b8d9 | {"genes":{"edge_runway":"on","offer":"plus_one","term":"short","value":"population"}} |
| g8e795bcfc03a | {"fine":{"bid_guard_ms":150,"first_cap":0.37,"second_cap":0.76,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g8ed7f423a44f | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| g8f1dc6f6ad7d | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| g90f43a23dc8b | {"genes":{"auction_model":"blind_sol","bid":"jump","capped_leader":"pass","class_position":"protect","edge_quiet_close":"on","edge_rating_upside":"on","edge_supply_frontier":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"high","insurance":"early","lots":"early","second_cap":"medium","sites":"one","value":"none"}} |
| g9132b62ab6fd | {"fine":{"bid_guard_ms":700,"first_cap":0.86,"second_cap":0.13,"site_quantile":0.1,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g9172f832cb1f | {"genes":{"second_cap":"high"}} |
| g9195366d874e | {"genes":{"trade_model":"blind_astra"}} |
| g926405267449 | {"fine":{"bid_guard_ms":250,"first_cap":0.4,"second_cap":0.26,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g927fa6d620c0 | {"genes":{"insurance":"off"}} |
| g92ac1c560f81 | {"fine":{"bid_guard_ms":250,"first_cap":0.1,"second_cap":0.35,"site_quantile":0.9,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g93474726b931 | {"genes":{"lots":"early"}} |
| g936ad4ff168c | {"genes":{"blocked":"wait","contract_split":"release","cover":"medium","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","horizon":"infer","lines":"rolling","miss":"wait","plateau":"on","price":"clear","rating":"first100","reserve":"high","tail":"payback","trade_model":"blind_astra","value":"population"}} |
| g940fae7ccdd9 | {"fine":{"bid_guard_ms":700,"first_cap":0.42,"second_cap":0.47,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","offer":"premium","prepay":"medium","rating":"first100","tail":"ordinary","term":"longest","value":"population"}} |
| g9410b9d41df8 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_quiet_close":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| g94d203c4d918 | {"fine":{"bid_guard_ms":700,"first_cap":0.28,"second_cap":0.24,"site_quantile":0.0,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g95309c50477a | {"genes":{"edge_runway":"on","offer":"list","route":"single","term":"middle","value":"population"}} |
| g9584e2448c50 | {"genes":{"class_position":"already_dnq","value":"none"}} |
| g959796c2c896 | {"fine":{"bid_guard_ms":150,"first_cap":0.4,"second_cap":0.21,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g96c463376705 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","sites":"one","term":"short","value":"population"}} |
| g96cc9a7e225b | {"fine":{"bid_guard_ms":250,"first_cap":0.56,"second_cap":0.27,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g975d1dbf0c47 | {"fine":{"bid_guard_ms":250,"first_cap":0.14,"second_cap":0.89,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g97916d2da3ac | {"fine":{"bid_guard_ms":100,"first_cap":0.42,"second_cap":0.6,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g98904ae210e2 | {"fine":{"bid_guard_ms":150,"first_cap":0.88,"second_cap":0.39,"site_quantile":0.1,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g98c24e6f171b | {"fine":{"bid_guard_ms":700,"first_cap":0.98,"second_cap":0.68,"site_quantile":1.0,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| g98cc7985ebf4 | {"fine":{"bid_guard_ms":150,"first_cap":0.64,"second_cap":0.3,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g98eac980a7db | {"fine":{"bid_guard_ms":100,"first_cap":0.44,"second_cap":0.73,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g995b96ba23d9 | {"fine":{"bid_guard_ms":700,"first_cap":0.13,"second_cap":0.74,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","contract_split":"release","cover":"high","edge_local_receipts":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","lines":"long","miss":"expiry","offer":"plus_one","plateau":"on","prepay":"low","price":"premium","rating":"none","reserve":"low","route":"single","term":"short","trade_model":"blind_opus","value":"population"}} |
| g99a47c960b35 | {"genes":{"price":"premium"}} |
| g99a7717d5b98 | {"fine":{"bid_guard_ms":150,"first_cap":0.9,"second_cap":0.68,"site_quantile":0.9,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g99db7d2823c9 | {"fine":{"bid_guard_ms":150,"first_cap":0.2,"second_cap":0.64,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"steps","blocked":"queue","cover":"high","edge_headroom":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_refinance":"on","edge_refund_float":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","lines":"rolling","miss":"expiry","offer":"plus_one","plateau":"on","price":"midpoint","rating":"first50","reserve":"high","term":"short","trade_model":"blind_astra","value":"population"}} |
| g9a4813f91000 | {"fine":{"bid_guard_ms":450,"first_cap":0.31,"second_cap":0.05,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g9bd7515799cc | {"fine":{"bid_guard_ms":150,"first_cap":1.0,"second_cap":0.94,"site_quantile":1.0,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g9c0906f7264f | {"genes":{"cover":"low"}} |
| g9cfc00455fe4 | {"fine":{"bid_guard_ms":700,"first_cap":0.13,"second_cap":0.74,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","blocked":"queue","cover":"high","edge_refinance":"on","edge_refund_float":"on","edge_runway":"on","edge_spare_drill":"on","edge_twin_bid":"on","id_gap":"priority","lines":"rolling","miss":"expiry","offer":"list","reserve":"high","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_astra","value":"population"}} |
| g9d84cedc16a3 | {"fine":{"bid_guard_ms":450,"first_cap":0.12,"second_cap":0.04,"site_quantile":0.8,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g9ebf0ef231f1 | {"fine":{"bid_guard_ms":250,"first_cap":0.9,"second_cap":0.65,"site_quantile":0.1,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| g9f60226416ff | {"fine":{"bid_guard_ms":250,"first_cap":0.85,"second_cap":0.0,"site_quantile":0.0,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| g9f666898dd25 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"queue","edge_growth_term":"on","edge_local_receipts":"on","edge_refinance":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","offer":"list","plateau":"on","prepay":"high","price":"premium","rating":"none","reserve":"low","tail":"ordinary","term":"short","trade_model":"blind_opus","value":"population"}} |
| g9f8a2adc4c19 | {"fine":{"bid_guard_ms":700,"first_cap":0.09,"second_cap":0.22,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| g9fad44858ca7 | {"genes":{"horizon":"long","value":"population"}} |
| ga15461320e86 | {"fine":{"bid_guard_ms":700,"first_cap":0.13,"second_cap":0.74,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","blocked":"queue","edge_growth_term":"on","edge_headroom":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_refinance":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","lines":"overlap","offer":"premium","plateau":"on","prepay":"medium","price":"midpoint","rating":"first50","reserve":"low","tail":"sell_down","term":"longest","trade_model":"blind_opus","value":"population"}} |
| ga1d0a33be463 | {"fine":{"bid_guard_ms":700,"first_cap":0.42,"second_cap":0.47,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","prepay":"low","price":"midpoint","rating":"fulfil","route":"single","term":"short","value":"population"}} |
| ga1d3d61ad69b | {"genes":{"edge_local_receipts":"on","edge_price_impact":"on","empty_step":"harvest","plateau":"on","price":"average","rating":"fulfil","value":"population"}} |
| ga20732c127df | {"genes":{"bid":"jump"}} |
| ga23dd6f71470 | {"fine":{"bid_guard_ms":450,"first_cap":0.5,"second_cap":0.95,"site_quantile":0.5,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| ga2e25da13fa7 | {"fine":{"bid_guard_ms":700,"first_cap":0.42,"second_cap":0.47,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","cover":"high","edge_release_wave":"on","edge_spare_drill":"on","edge_twin_bid":"on","id_gap":"priority","lines":"overlap","miss":"wait","offer":"premium","prepay":"low","tail":"ordinary","trade_model":"blind_sol","value":"population"}} |
| ga3969f7eb992 | {"genes":{"offer":"premium","prepay":"low","value":"population"}} |
| ga3b6a247ecaa | {"fine":{"bid_guard_ms":450,"first_cap":0.81,"second_cap":0.49,"site_quantile":0.2,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| ga41b7a6ca6f2 | {"fine":{"bid_guard_ms":450,"first_cap":0.31,"second_cap":0.05,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"late","contract_split":"release","cover":"high","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_runway":"on","edge_twin_bid":"on","horizon":"long","lines":"long","miss":"expiry","offer":"list","reserve":"low","route":"single","tail":"sell_down","term":"middle","trade_model":"blind_opus","value":"population"}} |
| ga45482a0aa60 | {"genes":{"lines":"overlap","reserve":"high"}} |
| ga4c5f6f0e7ac | {"fine":{"bid_guard_ms":700,"first_cap":0.23,"second_cap":0.4,"site_quantile":0.1,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| ga4edd378c12d | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short"}} |
| ga507401606c5 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","edge_wallet_option":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| ga61a701251c5 | {"fine":{"bid_guard_ms":450,"first_cap":0.36,"second_cap":0.59,"site_quantile":0.3,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| ga6792d08b669 | {"genes":{"bid":"open_cap","edge_quiet_close":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"low","lots":"early","sites":"two"}} |
| ga76da65419a3 | {"genes":{"offer":"plus_one","prepay":"low","route":"single","term":"short","value":"population"}} |
| ga8365ca4e4c3 | {"genes":{"blocked":"queue"}} |
| ga847ee381cce | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| ga89ddf8c2b57 | {"genes":{"edge_twin_bid":"on","lots":"surplus"}} |
| gaa4e1d4dee3a | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","route":"single","term":"short","value":"population"}} |
| gaa712b2d7683 | {"genes":{"miss":"wait","reserve":"high"}} |
| gaaf143304ff3 | {"fine":{"bid_guard_ms":150,"first_cap":0.35,"second_cap":0.57,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"steps","cover":"high","edge_growth_term":"on","edge_local_receipts":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","plateau":"on","prepay":"high","price":"premium","rating":"none","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| gab0826d2135f | {"fine":{"bid_guard_ms":150,"first_cap":0.81,"second_cap":0.16,"site_quantile":0.4,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gac52a95efbce | {"genes":{"auction_model":"blind_sol","bid":"late","edge_quiet_close":"on","edge_supply_frontier":"on","first_cap":"medium","insurance":"off","lots":"surplus","second_cap":"low","value":"share"}} |
| gac624dbfa4a1 | {"fine":{"bid_guard_ms":250,"first_cap":0.2,"second_cap":0.9,"site_quantile":0.8,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gacd5d7721a63 | {"fine":{"bid_guard_ms":700,"first_cap":0.13,"second_cap":0.74,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","blocked":"wait","cover":"medium","edge_growth_term":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","plateau":"on","prepay":"high","price":"average","rating":"fulfil","reserve":"high","route":"single","tail":"ordinary","term":"middle","value":"population"}} |
| gacf8f72bcb61 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","blocked":"queue","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_refinance":"on","edge_refund_float":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"infer","id_gap":"priority","lines":"rolling","miss":"expiry","offer":"plus_one","plateau":"on","prepay":"low","price":"clear","rating":"first100","reserve":"high","route":"single","tail":"payback","term":"short","trade_model":"blind_astra","value":"population"}} |
| gad0fd82a9655 | {"fine":{"bid_guard_ms":700,"first_cap":0.73,"second_cap":0.82,"site_quantile":0.1,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gad58829af6f2 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_first_till":"on","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| gadc650239077 | {"fine":{"bid_guard_ms":450,"first_cap":0.18,"second_cap":0.56,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gae009b57417e | {"fine":{"bid_guard_ms":100,"first_cap":0.97,"second_cap":0.55,"site_quantile":0.0,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gae4ebc553651 | {"fine":{"bid_guard_ms":250,"first_cap":0.22,"second_cap":0.9,"site_quantile":0.7,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gaf2ae663503b | {"genes":{"class_position":"already_dnq"}} |
| gafa7e7c39177 | {"fine":{"bid_guard_ms":100,"first_cap":0.92,"second_cap":0.01,"site_quantile":0.2,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gb0498ecf2c48 | {"fine":{"bid_guard_ms":150,"first_cap":0.18,"second_cap":0.38,"site_quantile":0.9,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gb0ae73f1b21a | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","blocked":"queue","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_refinance":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","id_gap":"priority","lines":"overlap","price":"midpoint","rating":"fulfil","reserve":"low","tail":"sell_down","trade_model":"blind_opus","value":"population"}} |
| gb11d613bac57 | {"genes":{"empty_step":"harvest"}} |
| gb13aa77aefbf | {"fine":{"bid_guard_ms":450,"first_cap":0.36,"second_cap":0.7,"site_quantile":0.7,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gb1a428d9a32f | {"genes":{"lots":"surplus"}} |
| gb1f26448dc09 | {"fine":{"bid_guard_ms":150,"first_cap":0.38,"second_cap":0.96,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"late","blocked":"queue","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_refinance":"on","edge_refund_float":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"rolling","miss":"expiry","price":"midpoint","rating":"fulfil","reserve":"high","tail":"ordinary","trade_model":"blind_astra","value":"population"}} |
| gb2a46e25557b | {"genes":{"prepay":"low"}} |
| gb2c57bfa6099 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","trade_model":"blind_sol","value":"population"}} |
| gb3e19ab602e9 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| gb5234411407f | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","blocked":"wait","cover":"medium","edge_local_receipts":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","id_gap":"priority","offer":"list","plateau":"on","price":"premium","rating":"none","reserve":"high","route":"single","tail":"sell_down","term":"middle","value":"population"}} |
| gb66c75be9aec | {"fine":{"bid_guard_ms":100,"first_cap":0.74,"second_cap":0.59,"site_quantile":0.3,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gb6fd379e1359 | {"fine":{"bid_guard_ms":100,"first_cap":0.56,"second_cap":0.96,"site_quantile":0.4,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gb7094fb07bd6 | {"genes":{"id_gap":"priority"}} |
| gb78d19cce38a | {"fine":{"bid_guard_ms":450,"first_cap":0.31,"second_cap":0.05,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"late","blocked":"wait","contract_split":"release","cover":"medium","edge_growth_term":"on","edge_headroom":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","lines":"rolling","miss":"wait","prepay":"medium","rating":"first100","reserve":"high","term":"middle","trade_model":"blind_astra","value":"population"}} |
| gb7c41a547093 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gb7d7d223046d | {"genes":{"reserve":"low"}} |
| gb86a2f27582e | {"genes":{"contract_split":"release","lines":"overlap"}} |
| gb877254fa888 | {"fine":{"bid_guard_ms":700,"first_cap":0.47,"second_cap":0.44,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gb87cfc5c0f37 | {"fine":{"bid_guard_ms":450,"first_cap":0.53,"second_cap":0.89,"site_quantile":0.4,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gb952bb0ae772 | {"fine":{"bid_guard_ms":250,"first_cap":0.07,"second_cap":0.18,"site_quantile":0.6,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gb9fe06a6474e | {"fine":{"bid_guard_ms":150,"first_cap":0.39,"second_cap":0.09,"site_quantile":0.7,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gba305475a8c8 | {"genes":{"edge_passed_lots":"on","sites":"one"}} |
| gba36130fc8fb | {"fine":{"bid_guard_ms":250,"first_cap":0.37,"second_cap":0.83,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gba59de96c923 | {"fine":{"bid_guard_ms":250,"first_cap":0.7,"second_cap":0.07,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gba927c6e3ee7 | {"fine":{"bid_guard_ms":250,"first_cap":0.52,"second_cap":0.28,"site_quantile":0.9,"twin_discount":0.5},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gbb0036059611 | {"fine":{"bid_guard_ms":150,"first_cap":0.93,"second_cap":0.03,"site_quantile":0.0,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gbb1c2d336373 | {"fine":{"bid_guard_ms":100,"first_cap":0.48,"second_cap":0.24,"site_quantile":0.5,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gbb6b6f3dc885 | {"genes":{"horizon":"short"}} |
| gbbb252e24b36 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_rating_upside":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| gbbd320acb358 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","insurance":"off","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| gbcc39d159a4a | {"fine":{"bid_guard_ms":150,"first_cap":0.2,"second_cap":0.64,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"steps","blocked":"queue","edge_coast":"on","edge_growth_term":"on","edge_refinance":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","lines":"overlap","offer":"premium","plateau":"on","prepay":"medium","price":"undercut","reserve":"low","tail":"ordinary","term":"longest","trade_model":"blind_opus","value":"population"}} |
| gbd38e5f49f82 | {"fine":{"bid_guard_ms":450,"first_cap":0.96,"second_cap":0.69,"site_quantile":0.8,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gbd72dd83424b | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","edge_wallet_option":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| gbdf8911661ac | {"genes":{"value":"population"}} |
| gbe2e5111650f | {"fine":{"bid_guard_ms":150,"first_cap":0.34,"second_cap":0.25,"site_quantile":1.0,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gbe61de73be8c | {"fine":{"bid_guard_ms":450,"first_cap":0.05,"second_cap":0.71,"site_quantile":1.0,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gbeecd067c1be | {"fine":{"bid_guard_ms":150,"first_cap":0.32,"second_cap":0.92,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gbf417688f144 | {"fine":{"bid_guard_ms":700,"first_cap":0.51,"second_cap":0.11,"site_quantile":0.7,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gc00caa18fc93 | {"genes":{"lots":"late","value":"population"}} |
| gc0a3f284c464 | {"fine":{"bid_guard_ms":700,"first_cap":0.48,"second_cap":0.61,"site_quantile":0.1,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gc0f267a93020 | {"genes":{"edge_local_receipts":"on"}} |
| gc101ef445d7b | {"genes":{"term":"short"}} |
| gc17d2b4363a1 | {"genes":{"blocked":"wait","contract_split":"release","cover":"medium","edge_priority_ladder":"on","edge_refinance":"on","lines":"rolling","miss":"wait","reserve":"high","trade_model":"blind_astra","value":"population"}} |
| gc1ad53c6f431 | {"fine":{"bid_guard_ms":100,"first_cap":0.95,"second_cap":0.29,"site_quantile":0.0,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gc22194c39788 | {"genes":{"horizon":"infer","tail":"sell_down","value":"population"}} |
| gc24b3bf7e4b2 | {"fine":{"bid_guard_ms":450,"first_cap":0.77,"second_cap":0.98,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gc317dca224a1 | {"genes":{"blocked":"wait","cover":"medium","edge_priority_ladder":"on","edge_refund_float":"on","id_gap":"priority","reserve":"high","value":"population"}} |
| gc3b97ace88a7 | {"genes":{"lines":"long","miss":"wait"}} |
| gc3d5744fc8f1 | {"genes":{"first_cap":"low","sites":"two"}} |
| gc593d707ff24 | {"genes":{"bid":"jump","second_cap":"high"}} |
| gc5c0d7e68c2d | {"fine":{"bid_guard_ms":100,"first_cap":0.01,"second_cap":0.19,"site_quantile":1.0,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gc5f1d96bf51b | {"fine":{"bid_guard_ms":100,"first_cap":0.72,"second_cap":0.33,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gc5f952720b08 | {"genes":{"lines":"long"}} |
| gc60a63a0d8ff | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_supply_frontier":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| gc60e29b884d3 | {"fine":{"bid_guard_ms":250,"first_cap":0.39,"second_cap":0.08,"site_quantile":0.6,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gc7cba8f26e7f | {"fine":{"bid_guard_ms":700,"first_cap":0.25,"second_cap":0.28,"site_quantile":0.8,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gc7d6651634f3 | {"fine":{"bid_guard_ms":700,"first_cap":0.46,"second_cap":0.27,"site_quantile":1.0,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gc8206acd2c7c | {"fine":{"bid_guard_ms":450,"first_cap":0.44,"second_cap":0.94,"site_quantile":0.6,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gc852cdad1905 | {"fine":{"bid_guard_ms":450,"first_cap":0.64,"second_cap":0.3,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gc8ae04e65f60 | {"genes":{"first_cap":"low","second_cap":"low"}} |
| gc8c37897a99c | {"genes":{"edge_price_impact":"on"}} |
| gc8c625b7b5d3 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","sites":"one","tail":"payback","term":"short","value":"population"}} |
| gc92ee07e82e5 | {"genes":{"edge_passed_lots":"on","value":"none"}} |
| gc9643d1c26d7 | {"genes":{"contract_split":"release","cover":"high","edge_growth_term":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","empty_step":"harvest","horizon":"short","lines":"long","miss":"expiry","plateau":"on","prepay":"high","price":"average","rating":"fulfil","reserve":"low","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_opus","value":"population"}} |
| gc9894be7be81 | {"fine":{"bid_guard_ms":450,"first_cap":0.11,"second_cap":0.48,"site_quantile":0.8,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gc9a91ee4a9c2 | {"fine":{"bid_guard_ms":700,"first_cap":0.65,"second_cap":0.43,"site_quantile":0.2,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gc9afee9f5535 | {"genes":{}} |
| gca1c5ff09329 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","sites":"one","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| gcad743897b1e | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","first_cap":"low","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| gcb5c868650a0 | {"fine":{"bid_guard_ms":250,"first_cap":0.86,"second_cap":0.0,"site_quantile":0.1,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gcb70a0da947f | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_supply_frontier":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| gcbad4a633708 | {"fine":{"bid_guard_ms":450,"first_cap":0.25,"second_cap":0.74,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gcbadfea0f7ee | {"genes":{"reserve":"high","trade_model":"blind_opus"}} |
| gcbb023403936 | {"genes":{"cover":"high","edge_release_wave":"on","edge_spare_drill":"on","id_gap":"priority","lines":"overlap","miss":"wait","trade_model":"blind_sol","value":"population"}} |
| gcd4b7930bac0 | {"fine":{"bid_guard_ms":150,"first_cap":0.4,"second_cap":0.21,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"open_cap","cover":"high","edge_local_receipts":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","plateau":"on","price":"average","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| gcd7d0dceaedd | {"fine":{"bid_guard_ms":450,"first_cap":0.03,"second_cap":0.45,"site_quantile":1.0,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gce39c82bac26 | {"fine":{"bid_guard_ms":700,"first_cap":0.97,"second_cap":0.86,"site_quantile":1.0,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gce54a240e986 | {"genes":{"sites":"cheap_second","value":"population"}} |
| gd00728bdeccd | {"fine":{"bid_guard_ms":700,"first_cap":0.13,"second_cap":0.74,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","blocked":"wait","cover":"medium","edge_growth_term":"on","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"long","id_gap":"priority","prepay":"medium","rating":"first100","reserve":"high","term":"middle","value":"population"}} |
| gd19b1a569b17 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","route":"single","tail":"payback","term":"middle","value":"population"}} |
| gd1e65b4351da | {"genes":{"tail":"payback","value":"population"}} |
| gd2d01f1524da | {"fine":{"bid_guard_ms":450,"first_cap":0.76,"second_cap":0.85,"site_quantile":0.1,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gd2d9019fb263 | {"genes":{"blocked":"wait","cover":"medium","edge_headroom":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_sister_quote":"on","empty_step":"harvest","horizon":"long","id_gap":"priority","offer":"plus_one","plateau":"on","prepay":"low","price":"midpoint","rating":"first50","reserve":"high","route":"single","term":"short","value":"population"}} |
| gd2e3258ca231 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","value":"population"}} |
| gd36afb6e2a47 | {"fine":{"bid_guard_ms":250,"first_cap":0.72,"second_cap":0.65,"site_quantile":1.0,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gd37da6c45ab3 | {"genes":{"first_cap":"high","lots":"surplus"}} |
| gd499947de686 | {"genes":{"cover":"medium"}} |
| gd5278adfea65 | {"fine":{"bid_guard_ms":700,"first_cap":0.79,"second_cap":0.23,"site_quantile":0.2,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gd574214dd1b1 | {"fine":{"bid_guard_ms":250,"first_cap":0.54,"second_cap":0.01,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gd650ea76feb5 | {"fine":{"bid_guard_ms":700,"first_cap":0.45,"second_cap":0.1,"site_quantile":0.8,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gd6f836b9e05f | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","second_cap":"low","tail":"payback","term":"short","value":"population"}} |
| gd806f869fe1b | {"fine":{"bid_guard_ms":100,"first_cap":0.83,"second_cap":0.5,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gd853728701fe | {"fine":{"bid_guard_ms":250,"first_cap":1.0,"second_cap":0.36,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gd8584ef5baef | {"genes":{"value":"none"}} |
| gd892ccee7e53 | {"fine":{"bid_guard_ms":450,"first_cap":0.91,"second_cap":0.85,"site_quantile":0.0,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gd958559f4144 | {"fine":{"bid_guard_ms":450,"first_cap":0.99,"second_cap":0.19,"site_quantile":0.3,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gd98c8ce295d1 | {"fine":{"bid_guard_ms":100,"first_cap":0.21,"second_cap":0.06,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gd9972af65f21 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"auction_model":"blind_astra","bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| gd99a8cb5824f | {"fine":{"bid_guard_ms":250,"first_cap":0.38,"second_cap":0.93,"site_quantile":0.7,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gdb094809320f | {"fine":{"bid_guard_ms":700,"first_cap":0.21,"second_cap":0.77,"site_quantile":0.8,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gdb0c7cdd80f4 | {"genes":{"rating":"first100"}} |
| gdba0c75f4c17 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_quiet_close":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| gdbb87ea61e85 | {"genes":{"edge_quiet_close":"on","value":"population"}} |
| gdbbbed743d5d | {"genes":{"auction_model":"reference"}} |
| gdc1887536e2b | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| gdc3490014bbe | {"genes":{"auction_model":"blind_opus","bid":"steps","class_position":"already_dnq","edge_supply_frontier":"on","edge_twin_bid":"on","edge_wallet_option":"on","insurance":"early","lots":"early","sites":"one","value":"none"}} |
| gdcf0d536b018 | {"fine":{"bid_guard_ms":250,"first_cap":0.23,"second_cap":0.02,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gdd527e106a78 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_growth_term":"on","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| gdd52b4e2398d | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","contract_split":"release","cover":"low","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_release_wave":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"infer","id_gap":"priority","lines":"long","miss":"expiry","plateau":"on","price":"clear","rating":"first100","reserve":"medium","tail":"sell_down","trade_model":"reference","value":"population"}} |
| gdd8716bb3702 | {"genes":{"bid":"jump","insurance":"off"}} |
| gdddba14be9f8 | {"fine":{"bid_guard_ms":150,"first_cap":0.38,"second_cap":0.96,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"late","blocked":"queue","edge_growth_term":"on","edge_refinance":"on","edge_release_wave":"on","edge_twin_bid":"on","horizon":"long","id_gap":"priority","lines":"overlap","prepay":"high","reserve":"low","route":"single","tail":"sell_down","term":"middle","trade_model":"blind_opus","value":"population"}} |
| gdee4a54948d4 | {"genes":{"lots":"late"}} |
| ge01cb4e91d9c | {"genes":{"edge_quiet_close":"on"}} |
| ge1f77c47acee | {"fine":{"bid_guard_ms":700,"first_cap":0.94,"second_cap":0.16,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| ge1f8e2a49b56 | {"fine":{"bid_guard_ms":100,"first_cap":0.53,"second_cap":0.45,"site_quantile":0.0,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| ge2b499ea7825 | {"fine":{"bid_guard_ms":150,"first_cap":0.7,"second_cap":0.84,"site_quantile":0.0,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| ge2e3aa627554 | {"genes":{"term":"longest"}} |
| ge2fe1b41d498 | {"fine":{"bid_guard_ms":700,"first_cap":0.1,"second_cap":0.21,"site_quantile":0.1,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| ge3004b5e57c0 | {"fine":{"bid_guard_ms":100,"first_cap":0.15,"second_cap":0.05,"site_quantile":0.0,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| ge3aca04b64ee | {"fine":{"bid_guard_ms":150,"first_cap":0.35,"second_cap":0.57,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"steps","edge_local_receipts":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"infer","plateau":"on","price":"premium","rating":"none","tail":"payback","value":"population"}} |
| ge3b8440ba5b0 | {"fine":{"bid_guard_ms":250,"first_cap":0.15,"second_cap":1.0,"site_quantile":0.8,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| ge436895b054e | {"fine":{"bid_guard_ms":100,"first_cap":0.55,"second_cap":0.79,"site_quantile":0.2,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| ge46840ad4ef0 | {"fine":{"bid_guard_ms":450,"first_cap":0.61,"second_cap":0.8,"site_quantile":0.3,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| ge4a391276e03 | {"genes":{"edge_refinance":"on","lines":"rolling"}} |
| ge59ced6d4e80 | {"genes":{"blocked":"wait"}} |
| ge5a4dcb96566 | {"fine":{"bid_guard_ms":700,"first_cap":0.66,"second_cap":0.64,"site_quantile":0.0,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| ge6ceae0c6d79 | {"genes":{"auction_model":"blind_opus"}} |
| ge6fb77cf49a2 | {"fine":{"bid_guard_ms":250,"first_cap":0.59,"second_cap":0.46,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| ge79bf98a63ad | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| ge860ac17234e | {"fine":{"bid_guard_ms":150,"first_cap":0.35,"second_cap":0.57,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"steps","contract_split":"release","cover":"high","edge_growth_term":"on","edge_headroom":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","lines":"long","miss":"expiry","offer":"premium","prepay":"medium","rating":"first100","reserve":"low","term":"longest","trade_model":"blind_opus","value":"population"}} |
| ge8963181b720 | {"fine":{"bid_guard_ms":100,"first_cap":0.06,"second_cap":0.84,"site_quantile":0.9,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| ge90c4fb40264 | {"fine":{"bid_guard_ms":150,"first_cap":0.2,"second_cap":0.64,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"steps","edge_growth_term":"on","edge_twin_bid":"on","horizon":"long","prepay":"high","route":"single","tail":"sell_down","term":"middle","value":"population"}} |
| ge99468327cf0 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","lots":"early","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| ge99bcb4c1620 | {"fine":{"bid_guard_ms":250,"first_cap":0.04,"second_cap":0.2,"site_quantile":0.2,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| ge9e866a8b5a3 | {"fine":{"bid_guard_ms":150,"first_cap":0.4,"second_cap":0.21,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"open_cap","blocked":"wait","contract_split":"release","cover":"medium","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","lines":"rolling","miss":"wait","offer":"plus_one","prepay":"low","price":"midpoint","rating":"fulfil","reserve":"high","route":"single","tail":"sell_down","term":"short","trade_model":"blind_astra","value":"population"}} |
| gea0f13b2499d | {"fine":{"bid_guard_ms":100,"first_cap":0.33,"second_cap":0.31,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gea53bd643d41 | {"fine":{"bid_guard_ms":700,"first_cap":0.42,"second_cap":0.47,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","contract_split":"release","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_runway":"on","edge_twin_bid":"on","horizon":"infer","lines":"long","miss":"expiry","offer":"plus_one","plateau":"on","price":"clear","rating":"first100","reserve":"low","tail":"payback","term":"short","trade_model":"blind_opus","value":"population"}} |
| geadad39d73bd | {"genes":{"offer":"premium"}} |
| gebb7c5451916 | {"fine":{"bid_guard_ms":150,"first_cap":0.35,"second_cap":0.57,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| ged7f14212c3c | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_supply_frontier":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| gedfe18aab0c4 | {"fine":{"bid_guard_ms":700,"first_cap":0.99,"second_cap":0.81,"site_quantile":0.0,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gee461969af2c | {"genes":{"plateau":"on","rating":"fulfil"}} |
| gee55e316dbe8 | {"genes":{"bid":"late"}} |
| gef50993a7a1e | {"genes":{"tail":"ordinary"}} |
| gef5eff1cca43 | {"fine":{"bid_guard_ms":150,"first_cap":0.78,"second_cap":0.1,"site_quantile":0.1,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gefad8fbcb32f | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short"}} |
| gf0a22693881d | {"fine":{"bid_guard_ms":150,"first_cap":0.83,"second_cap":0.75,"site_quantile":0.2,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gf0c4bb28f6b6 | {"fine":{"bid_guard_ms":150,"first_cap":0.35,"second_cap":0.57,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"steps","blocked":"queue","contract_split":"release","edge_growth_term":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"long","lines":"long","miss":"wait","offer":"list","prepay":"high","reserve":"medium","tail":"sell_down","term":"short","trade_model":"reference","value":"population"}} |
| gf14ff729747f | {"fine":{"bid_guard_ms":150,"first_cap":0.2,"second_cap":0.64,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"steps","blocked":"queue","cover":"high","edge_local_receipts":"on","edge_refinance":"on","edge_refund_float":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"rolling","miss":"expiry","offer":"list","plateau":"on","price":"premium","rating":"none","reserve":"high","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_astra","value":"population"}} |
| gf163d527c02b | {"genes":{"first_cap":"high","value":"none"}} |
| gf206c74a78d2 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_local_receipts":"on","edge_passed_lots":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| gf2654d8b1ed2 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","capped_leader":"pass","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| gf27b5fbf2ac4 | {"fine":{"bid_guard_ms":150,"first_cap":0.67,"second_cap":0.81,"site_quantile":0.2,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gf2f927ebf8ee | {"fine":{"bid_guard_ms":250,"first_cap":0.17,"second_cap":0.91,"site_quantile":1.0,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gf32c57ce98b0 | {"genes":{"first_cap":"medium"}} |
| gf35e6a4256f9 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","lots":"early","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| gf458d41321ef | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"queue","contract_split":"release","edge_growth_term":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_spare_drill":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"long","lines":"long","miss":"wait","plateau":"on","prepay":"high","price":"average","rating":"fulfil","reserve":"medium","route":"single","tail":"sell_down","term":"middle","trade_model":"reference","value":"population"}} |
| gf481a4e5e1a8 | {"genes":{"plateau":"on"}} |
| gf4f350e020d3 | {"genes":{"route":"single"}} |
| gf5844172d99a | {"fine":{"bid_guard_ms":700,"first_cap":0.65,"second_cap":0.47,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gf5d58919fa95 | {"fine":{"bid_guard_ms":450,"first_cap":0.93,"second_cap":0.18,"site_quantile":0.2,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gf611d76baf3f | {"fine":{"bid_guard_ms":100,"first_cap":0.92,"second_cap":0.91,"site_quantile":0.1,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gf65845b97cd6 | {"fine":{"bid_guard_ms":700,"first_cap":0.91,"second_cap":0.78,"site_quantile":0.0,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gf6742fbadfb4 | {"fine":{"bid_guard_ms":100,"first_cap":0.29,"second_cap":0.8,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","capped_leader":"pass","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"long","offer":"plus_one","plateau":"on","price":"premium","rating":"none","term":"short","value":"population"}} |
| gf744f3370c18 | {"fine":{"bid_guard_ms":100,"first_cap":0.96,"second_cap":0.42,"site_quantile":1.0,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gf75d62264bb3 | {"fine":{"bid_guard_ms":450,"first_cap":0.16,"second_cap":0.22,"site_quantile":0.0,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gf76d9626ae01 | {"fine":{"bid_guard_ms":700,"first_cap":0.28,"second_cap":0.67,"site_quantile":0.7,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on","value":"population"}} |
| gf8e6b9a5794c | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","second_cap":"low","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| gfa9222797bdd | {"fine":{"bid_guard_ms":100,"first_cap":0.35,"second_cap":0.42,"site_quantile":0.1,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on","value":"population"}} |
| gfabd52db9410 | {"fine":{"bid_guard_ms":100,"first_cap":0.6,"second_cap":0.11,"site_quantile":0.7,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on","value":"population"}} |
| gfac5b364fa9c | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","class_position":"catch_up","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| gfaec2491df3d | {"genes":{"rating":"first50"}} |
| gfb937a83e7b8 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","value":"population"}} |
| gfd53fe3f2e64 | {"fine":{"bid_guard_ms":700,"first_cap":0.42,"second_cap":0.47,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","blocked":"queue","edge_coast":"on","edge_growth_term":"on","edge_refinance":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","lines":"overlap","plateau":"on","prepay":"medium","price":"undercut","reserve":"low","tail":"payback","term":"middle","trade_model":"blind_opus","value":"population"}} |
| gfdbfd3ff4d3b | {"fine":{"bid_guard_ms":150,"first_cap":0.4,"second_cap":0.21,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"open_cap","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"infer","id_gap":"priority","lines":"overlap","miss":"wait","offer":"plus_one","plateau":"on","price":"clear","rating":"first100","tail":"payback","term":"short","trade_model":"blind_sol","value":"population"}} |
| gfe16f65ca548 | {"fine":{"bid_guard_ms":250,"first_cap":0.27,"second_cap":0.54,"site_quantile":0.8,"twin_discount":0.5},"genes":{"bid":"open_cap","edge_twin_bid":"on","value":"population"}} |
| gfe394d4e11d8 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","edge_growth_term":"on","edge_headroom":"on","edge_twin_bid":"on","empty_step":"harvest","prepay":"medium","rating":"first100","tail":"payback","term":"middle","value":"population"}} |
| gfe56cb664ad9 | {"fine":{"bid_guard_ms":150,"first_cap":0.2,"second_cap":0.64,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"steps","blocked":"queue","contract_split":"release","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"infer","lines":"long","miss":"wait","price":"midpoint","rating":"fulfil","reserve":"medium","tail":"payback","trade_model":"reference","value":"population"}} |
| gfea7b6fcd2c4 | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","cover":"medium","edge_headroom":"on","edge_priority_ladder":"on","edge_quiet_close":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","empty_step":"harvest","horizon":"infer","id_gap":"priority","offer":"plus_one","rating":"first100","reserve":"high","tail":"payback","term":"short","value":"population"}} |
| gff362865058e | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","blocked":"wait","contract_split":"release","cover":"medium","edge_headroom":"on","edge_local_receipts":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_refinance":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","lines":"rolling","miss":"wait","offer":"plus_one","plateau":"on","prepay":"low","price":"midpoint","rating":"first50","reserve":"high","route":"single","term":"short","trade_model":"blind_astra","value":"population"}} |
| gff6afdf16dad | {"fine":{"bid_guard_ms":150,"first_cap":0.24,"second_cap":0.15,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"late","cover":"high","edge_coast":"on","edge_headroom":"on","edge_price_impact":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_spare_drill":"on","edge_twin_bid":"on","horizon":"short","id_gap":"priority","insurance":"off","lines":"overlap","miss":"wait","offer":"list","price":"midpoint","rating":"fulfil","route":"single","tail":"ordinary","term":"middle","trade_model":"blind_sol","value":"population"}} |
| gffbbad8aa1db | {"fine":{"bid_guard_ms":150,"first_cap":0.4,"second_cap":0.21,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_coast":"on","edge_growth_term":"on","edge_headroom":"on","edge_price_impact":"on","edge_runway":"on","edge_twin_bid":"on","plateau":"on","prepay":"medium","price":"clear","rating":"first100","term":"middle","value":"population"}} |
| gffd8667cba10 | {"genes":{"edge_growth_term":"on","edge_runway":"on","offer":"premium","prepay":"medium","term":"longest","value":"population"}} |
| idle | {"fixed":"idle"} |
| late_starter | {"fixed":"late_starter"} |
| monopoly_fixed | {"fixed":"monopoly_fixed"} |
| ours | {"fixed":"ours"} |
| ours_opus1 | {"fixed":"ours_opus1"} |
| ours_v0 | {"fixed":"ours_v0"} |
| ours_v1 | {"fixed":"ours_v1"} |
| ours_v2 | {"fixed":"ours_v2"} |
| parallel_fallback | {"fixed":"parallel_fallback"} |
| price_dumper | {"fixed":"price_dumper"} |
| random_bot | {"fixed":"random_bot"} |
| rating_drain | {"fixed":"rating_drain"} |
| rating_raid | {"fixed":"rating_raid"} |
| reference | {"fixed":"reference"} |
| reputation_buyer | {"fixed":"reputation_buyer"} |
| rival_best | {"fixed":"rival_best"} |
| undercutter | {"fixed":"undercutter"} |
| zone_follower | {"fixed":"zone_follower"} |
