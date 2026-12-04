# Strategy atlas tables

1,248 full matches and 496 auction-only matches. 0 extras. 0 duplicate submissions. 0 disagreements. Quarantined machines: none.

Three-round choice: **gc9afee9f5535**. Paired ratio leader: **gc9afee9f5535**. Coverage, paired regret and competition sample sizes below determine how much weight to give it.

The shared request bucket refused 0 focal-team operations across these units.

Auction-only trials observed 0 distinct settings that missed qualification with public store visibility off. These settings are excluded from the choice.

## Pooled contributions

| Machine | Distinct units credited |
|---|---|
| build | 1744 |

## Stage completion

| Stage | Plans | Units completed | Planned | Share with ≥1 match |
|---|---|---|---|---|
| 1 | 7 | 360 | 360 | 100.0% |
| 2 | 11 | 856 | 856 | 100.0% |
| 3 | 3 | 104 | 104 | 100.0% |
| 4 | 12 | 296 | 296 | 100.0% |
| 5 | 3 | 128 | 128 | 100.0% |

## Replication of planned comparisons

| Stage | Planned comparisons | One map | Share | Three distinct maps | Share |
|---|---|---|---|---|---|
| A | 345 | 345 | 100.0% | 0 | 0.0% |
| B | 691 | 691 | 100.0% | 39 | 5.6% |
| C | 73 | 73 | 100.0% | 0 | 0.0% |
| D | 259 | 259 | 100.0% | 14 | 5.4% |
| E | 69 | 69 | 100.0% | 0 | 0.0% |

A comparison is a strategy, background, settings mark and match mode. Pressure backgrounds distinguish target cells. Population backgrounds distinguish resident compositions.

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
| A | single and within-block pair genomes | 85 | 1786 |
| B | auction factorial | 3 | 1274019840 |
| B | opening factorial | 3 | 5760 |
| B | supply factorial | 3 | 26542080 |
| B | retail factorial | 3 | 57600 |
| B | end factorial | 3 | 16 |
| C | crossed settings | 13 | 2560 |
| D | ordered pairs incl. fixed controls | 109 | 5776 |

## Case and pressure coverage

| Dimension | Range or categories | Steps | Matches per step |
|---|---|---|---|
| family | abundant_supply, cheap_vs_expensive_suppliers, default_like, few_big_zones, few_outposts, high_overlap, huge_shelves, many_small_zones, no_overlap, one_supplier, scarce_supply, tiny_shelves, sampled | 13 | 57 / 44 / 38 / 53 / 125 / 61 / 7 / 204 / 47 / 82 / 150 / 36 / 840 |
| shape | sunday, robustness | 2 | 1655 / 89 |
| teams | 8, 12, 20 | 3 | 16 / 25 / 1703 |
| absent | 0, 1, 2 | 3 | 806 / 889 / 49 |
| mark | known, varied | 2 | 1326 / 418 |
| seat | first, seeded, last | 3 | 678 / 537 / 529 |
| field | mixed, blind, weak, hostile, invasion, population, pressure | 7 | 248 / 362 / 233 / 30 / 118 / 29 / 724 |
| layout | uniform, mixed, concentrated | 3 | 107 / 243 / 374 |
| playingTicks | 50, 300, 400, 500, 600, 700, 1800 | 7 | 46 / 226 / 240 / 869 / 180 / 166 / 17 |
| auctionStrategy | SEQUENTIAL, ZONE_PARALLEL | 2 | 1664 / 80 |
| auctionRoundDurationSeconds | 3, 5, 10 | 3 | 451 / 366 / 927 |
| publicStoreVisibility | False, True | 2 | 1742 / 2 |
| playerStoreRevenueVisibility | False, True | 2 | 1744 / 0 |
| playerStoreRevenueSummaryVisibility | False, True | 2 | 1742 / 2 |
| playerSupplierAssociationsVisibility | False, True | 2 | 1742 / 2 |
| exposeQueuedDemand | False, True | 2 | 1744 / 0 |
| demandPerCustomer (known) | 1.5, 1.66 | 2 | 1.5 × 715, 1.66 × 611 |
| demandPerCustomer (varied) | 0.9–2.4 | 4 | 131 / 60 / 62 / 165 |
| demandElasticityK (known) | 3.0 | 1 | 3.0 × 1326 |
| demandElasticityK (varied) | 1.8–4.4 | 4 | 141 / 79 / 157 / 41 |
| contractCancelPenaltyPercent (known) | 20 | 1 | 20 × 1326 |
| contractCancelPenaltyPercent (varied) | 5–45 | 4 | 45 / 167 / 143 / 63 |
| maxContractDurationFraction (known) | 0.1, 0.5 | 2 | 0.1 × 596, 0.5 × 730 |
| maxContractDurationFraction (varied) | 0.07–0.6 | 4 | 214 / 30 / 103 / 71 |
| initialRating (known) | 3.0 | 1 | 3.0 × 1326 |
| initialRating (varied) | 2.3–3.7 | 4 | 103 / 158 / 68 / 89 |
| minRating (known) | 0.5 | 1 | 0.5 × 1326 |
| minRating (varied) | 0.25–1 | 4 | 146 / 20 / 71 / 181 |
| maxRating (known) | 5.0 | 1 | 5.0 × 1326 |
| maxRating (varied) | 4.5–6.0 | 4 | 23 / 227 / 122 / 46 |
| fulfillmentTarget (known) | 0.8 | 1 | 0.8 × 1326 |
| fulfillmentTarget (varied) | 0.65–0.91 | 4 | 38 / 83 / 264 / 33 |
| fulfillmentRewardScale (known) | 0.02 | 1 | 0.02 × 1326 |
| fulfillmentRewardScale (varied) | 0.01–0.04 | 4 | 93 / 68 / 129 / 128 |
| stockoutPenaltyScale (known) | 0.05 | 1 | 0.05 × 1326 |
| stockoutPenaltyScale (varied) | 0.025–0.08 | 4 | 140 / 144 / 66 / 68 |
| ratingDeltaScale (known) | 0.05 | 1 | 0.05 × 1326 |
| ratingDeltaScale (varied) | 0.025–0.08 | 4 | 163 / 159 / 35 / 61 |
| startingBalance (known) | 100000 | 1 | 100000 × 1326 |
| startingBalance (varied) | 60000–150000 | 4 | 29 / 249 / 90 / 50 |
| map outposts_per_team | 1.1–3.8 | 4 | 49 / 1694 / 1 / 0 |
| map people_per_team | 130–720 | 4 | 112 / 239 / 191 / 298 |
| map outposts_per_zone | 2–10 | 4 | 222 / 252 / 129 / 237 |
| map two_zone_share | 0–0.88 | 4 | 218 / 235 / 252 / 135 |
| map population_spread | 0–0.88 | 4 | 207 / 251 / 141 / 241 |
| map supplier_count | 1–14 | 4 | 256 / 270 / 166 / 148 |
| map capacity_multiplier | 0.25–3 | 4 | 239 / 135 / 299 / 167 |
| map base_price | 9–48 | 4 | 147 / 276 / 245 / 172 |
| map supplier_price_spread | 0–0.86 | 4 | 228 / 173 / 243 / 196 |
| map supplier_capacity_spread | 0–0.86 | 4 | 218 / 143 / 304 / 175 |
| map shelf_remaining_demand_share | 0.03–0.96 | 4 | 153 / 247 / 209 / 231 |
| map starting_demand_spread | 0–0.65 | 4 | 213 / 247 / 153 / 227 |
| map allow_monopoly | false, true | 2 | False × 449, True × 391 |
| map allow_duopoly | false, true | 2 | False × 389, True × 451 |
| map allow_complete_shelf | false, true | 2 | False × 456, True × 384 |
| pressure cash | 0.015–1.0 linear | 4 | 224/175/164/322 |
| pressure multiple | 0.001–1.0 geometric | 4 + halves of 1,2 | 268/314/382/183 |
| pressure capacity | 0.001–1.0 geometric | 4 | 254/225/270/207 |
| pressure premium | 0.0–1.5 linear | 4 | 689/27/25/27 |
| pressure price | 0.01–1.0 linear | 4 | 34/83/404/249 |
| pressure demand | 0.05–12.0 geometric | 4 | 128/27/25/588 |
| pressure free_share | 0.025–1.0 geometric | 4 | 128/27/25/588 |
| pressure term_share | 0.04–1.0 geometric | 4 | 274/245/220/357 |
| pressure lots | early, best, late, hot, random | 5 | best × 318, early × 533, hot × 161, late × 144, random × 144 |
| pressure bid | high, steps, late | 3 | high × 550, late × 313, steps × 139 |
| pressure drills | cheap, spread, busy | 3 | busy × 416, cheap × 309, spread × 287 |
| pressure when | open, stagger, release | 3 | open × 722, release × 144, stagger × 146 |
| pressure movement | fixed, slide, undercut, average, saw, shock, dump, pulse, adaptive | 9 | adaptive × 18, average × 161, dump × 144, fixed × 533, pulse × 154, saw × 144, shock × 144, slide × 144, undercut × 146 |
| pressure shelf | full, intermittent | 2 | full × 724, intermittent × 144 |
| pressure cancel | False, True | 2 | False × 161, True × 707 |
| pressure basis | cash, value | 2 | cash × 676, value × 48 |
| pressure wanted | 0, 1, 2 | 3 | 1 × 1, 2 × 723 |
| pressure profile | independent, sustained, squeeze, merchant, service, cashflow | 6 | cashflow × 172, independent × 163, merchant × 79, service × 148, squeeze × 85, sustained × 77 |

## Genome ranges and refined intervals

| Dimension | Range | Steps | Matches per step |
|---|---|---|---|
| our first_cap | 0.05–1.0 | 3 | 248 / 227 / 347 |
| our second_cap | 0.02–0.65 | 3 | 133 / 270 / 345 |
| our prepay | 0.05–1.0 | 3 | 57 / 86 / 4 |
| our cover | 0.05–8.0 | 3 | 56 / 0 / 78 |
| our reserve | 0.01–0.5 | 3 | 20 / 4 / 36 |
| our premium | 0.02–0.2 | 4 | 14 / 16 / 8 / 15 |
| our volume | 0.25–4.0 | 3 | 56 / 4 / 49 |
| our free_share | 0.1–1.0 | 3 | 20 / 0 / 40 |
| our undercut | 0.01–0.12 | 4 | 24 / 17 / 41 / 36 |
| our price_premium | 0.02–0.3 | 4 | 15 / 19 / 24 / 21 |
| rival multiple refined | 0.00562341–0.0133352 | 3 of 8 | 2 |
| rival multiple refined | 0.0133352–0.0316228 | 4 of 8 | 2 |
| rival multiple refined | 0.0316228–0.0749894 | 5 of 8 | 1 |

Numeric case bins run from low to high. Mixed fields can count in several parameter bins. Map presets contribute their family counts. Event ordering inside each game is sampled.

## Requested pressure combinations

| Auction | Drills | Retail | Full matches |
|---|---|---|---|
| 0 | 0 | 0 | 17 |
| 0 | 0 | 1 | 0 |
| 0 | 0 | 2 | 0 |
| 0 | 0 | 3 | 8 |
| 0 | 1 | 0 | 2 |
| 0 | 1 | 1 | 1 |
| 0 | 1 | 2 | 4 |
| 0 | 1 | 3 | 0 |
| 0 | 2 | 0 | 1 |
| 0 | 2 | 1 | 0 |
| 0 | 2 | 2 | 0 |
| 0 | 2 | 3 | 2 |
| 0 | 3 | 0 | 0 |
| 0 | 3 | 1 | 4 |
| 0 | 3 | 2 | 1 |
| 0 | 3 | 3 | 8 |
| 1 | 0 | 0 | 11 |
| 1 | 0 | 1 | 27 |
| 1 | 0 | 2 | 2 |
| 1 | 0 | 3 | 21 |
| 1 | 1 | 0 | 2 |
| 1 | 1 | 1 | 12 |
| 1 | 1 | 2 | 6 |
| 1 | 1 | 3 | 0 |
| 1 | 2 | 0 | 2 |
| 1 | 2 | 1 | 4 |
| 1 | 2 | 2 | 1 |
| 1 | 2 | 3 | 0 |
| 1 | 3 | 0 | 0 |
| 1 | 3 | 1 | 3 |
| 1 | 3 | 2 | 5 |
| 1 | 3 | 3 | 3 |
| 2 | 0 | 0 | 0 |
| 2 | 0 | 1 | 0 |
| 2 | 0 | 2 | 2 |
| 2 | 0 | 3 | 4 |
| 2 | 1 | 0 | 0 |
| 2 | 1 | 1 | 0 |
| 2 | 1 | 2 | 29 |
| 2 | 1 | 3 | 4 |
| 2 | 2 | 0 | 4 |
| 2 | 2 | 1 | 17 |
| 2 | 2 | 2 | 15 |
| 2 | 2 | 3 | 0 |
| 2 | 3 | 0 | 21 |
| 2 | 3 | 1 | 7 |
| 2 | 3 | 2 | 0 |
| 2 | 3 | 3 | 5 |
| 3 | 0 | 0 | 9 |
| 3 | 0 | 1 | 8 |
| 3 | 0 | 2 | 0 |
| 3 | 0 | 3 | 0 |
| 3 | 1 | 0 | 0 |
| 3 | 1 | 1 | 0 |
| 3 | 1 | 2 | 18 |
| 3 | 1 | 3 | 9 |
| 3 | 2 | 0 | 0 |
| 3 | 2 | 1 | 0 |
| 3 | 2 | 2 | 17 |
| 3 | 2 | 3 | 4 |
| 3 | 3 | 0 | 24 |
| 3 | 3 | 1 | 7 |
| 3 | 3 | 2 | 0 |
| 3 | 3 | 3 | 1 |

## Known settings

| Split | Value | Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|---|---|
| family | abundant_supply | g14ca00842ea9 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | g1a6a710cf863 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | g2c7d1a956d17 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | g417c8832a688 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | g46c757c04086 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | g78d66f9f7ba7 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | g7b1a903b3936 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | g841d15a36907 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | g88891c978041 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | g88a289b27939 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | ga1802c568e3e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | gafc5a0762582 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | ged6cd36bc943 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | g7ce9b091f708 | 1 | 0.0% | 0 | — | — | — | 1.996 | 1.996 |
| family | abundant_supply | ga56510d2f0e6 | 1 | 0.0% | 0 | — | — | — | 1.996 | 1.996 |
| family | abundant_supply | gef50993a7a1e | 1 | 0.0% | 0 | — | — | — | 1.996 | 1.996 |
| family | abundant_supply | g5bf3f7344152 | 1 | 0.0% | 0 | — | — | — | 1.830 | 1.830 |
| family | abundant_supply | ge6037c9206bf | 1 | 0.0% | 0 | — | — | — | 1.830 | 1.830 |
| family | abundant_supply | ge6fc274dfd91 | 1 | 0.0% | 0 | — | — | — | 1.830 | 1.830 |
| family | abundant_supply | ga2ec36eb998f | 1 | 0.0% | 0 | — | — | — | 1.574 | 1.574 |
| family | abundant_supply | ge7fb2bb2473f | 1 | 0.0% | 0 | — | — | — | 1.532 | 1.532 |
| family | abundant_supply | gc9afee9f5535 | 4 | 0.0% | 0 | — | — | — | 1.280 | 0.093 |
| family | abundant_supply | ours | 2 | 0.0% | 0 | — | — | — | 0.953 | 0.093 |
| family | abundant_supply | gf921b666da2f | 3 | 0.0% | 0 | — | — | — | 0.761 | 0.009 |
| family | abundant_supply | blind_astra | 2 | 0.0% | 0 | — | — | — | 0.638 | 0.151 |
| family | abundant_supply | rival_best | 1 | 0.0% | 0 | — | — | — | 0.386 | 0.386 |
| family | abundant_supply | blind_sol | 1 | 0.0% | 0 | — | — | — | 0.155 | 0.155 |
| family | abundant_supply | blind_opus | 1 | 0.0% | 0 | — | — | — | 0.092 | 0.092 |
| family | abundant_supply | reference | 1 | 0.0% | 0 | — | — | — | 0.035 | 0.035 |
| family | abundant_supply | edge_refinance_portfolio | 1 | 0.0% | 0 | — | — | — | 0.031 | 0.031 |
| family | cheap_vs_expensive_suppliers | gf921b666da2f | 1 | 0.0% | 0 | — | — | — | 1.961 | 1.961 |
| family | cheap_vs_expensive_suppliers | g294f7f881edb | 1 | 0.0% | 0 | — | — | — | 1.708 | 1.708 |
| family | cheap_vs_expensive_suppliers | edge_refinance_portfolio | 1 | 0.0% | 0 | — | — | — | 1.681 | 1.681 |
| family | cheap_vs_expensive_suppliers | g813c947fd84b | 1 | 0.0% | 0 | — | — | — | 1.358 | 1.358 |
| family | cheap_vs_expensive_suppliers | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 1.308 | 0.615 |
| family | cheap_vs_expensive_suppliers | blind_opus | 1 | 0.0% | 0 | — | — | — | 0.139 | 0.139 |
| family | cheap_vs_expensive_suppliers | g7e002d7fddb0 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | default_like | ge7fb2bb2473f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | default_like | gd7a3128c7441 | 1 | 0.0% | 0 | — | — | — | 1.817 | 1.817 |
| family | default_like | g78d66f9f7ba7 | 1 | 0.0% | 0 | — | — | — | 1.732 | 1.732 |
| family | default_like | ged6cd36bc943 | 1 | 0.0% | 0 | — | — | — | 1.732 | 1.732 |
| family | default_like | edge_refinance_portfolio | 1 | 0.0% | 0 | — | — | — | 1.659 | 1.659 |
| family | default_like | g14ca00842ea9 | 1 | 0.0% | 0 | — | — | — | 1.610 | 1.610 |
| family | default_like | rival_best | 1 | 0.0% | 0 | — | — | — | 1.557 | 1.557 |
| family | default_like | gafc5a0762582 | 1 | 0.0% | 0 | — | — | — | 1.550 | 1.550 |
| family | default_like | g9e297a1a164a | 1 | 0.0% | 0 | — | — | — | 1.435 | 1.435 |
| family | default_like | gf921b666da2f | 3 | 0.0% | 0 | — | — | — | 1.352 | 0.480 |
| family | default_like | g0ac21416d5c3 | 1 | 0.0% | 0 | — | — | — | 1.017 | 1.017 |
| family | default_like | gb56104d001da | 1 | 0.0% | 0 | — | — | — | 0.982 | 0.982 |
| family | default_like | gc9afee9f5535 | 4 | 0.0% | 0 | — | — | — | 0.954 | 0.250 |
| family | default_like | ours | 2 | 0.0% | 0 | — | — | — | 0.782 | 0.250 |
| family | default_like | blind_astra | 2 | 0.0% | 0 | — | — | — | 0.459 | 0.274 |
| family | default_like | blind_sol | 2 | 0.0% | 0 | — | — | — | 0.400 | 0.331 |
| family | default_like | blind_opus | 2 | 0.0% | 0 | — | — | — | 0.065 | 0.003 |
| family | default_like | reference | 2 | 0.0% | 0 | — | — | — | 0.035 | 0.029 |
| family | default_like | price_dumper | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | default_like | g560ed03b8253 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | default_like | g5d127c1c78bb | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | default_like | ge49935c438c3 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | few_big_zones | g09771eaecfc9 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | g3c3535ab036d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | gbb6b6f3dc885 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | gef50993a7a1e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | g32895cd912eb | 1 | 0.0% | 0 | — | — | — | 1.874 | 1.874 |
| family | few_big_zones | g6f0a05a073f2 | 1 | 0.0% | 0 | — | — | — | 1.850 | 1.850 |
| family | few_big_zones | g9e297a1a164a | 1 | 0.0% | 0 | — | — | — | 1.813 | 1.813 |
| family | few_big_zones | g535e2e6237ed | 1 | 0.0% | 0 | — | — | — | 1.804 | 1.804 |
| family | few_big_zones | g0ac21416d5c3 | 1 | 0.0% | 0 | — | — | — | 1.725 | 1.725 |
| family | few_big_zones | gf921b666da2f | 4 | 0.0% | 0 | — | — | — | 1.534 | 0.273 |
| family | few_big_zones | rival_best | 1 | 0.0% | 0 | — | — | — | 1.491 | 1.491 |
| family | few_big_zones | edge_refinance_portfolio | 2 | 0.0% | 0 | — | — | — | 1.374 | 0.747 |
| family | few_big_zones | gf2823114ddfc | 1 | 0.0% | 0 | — | — | — | 1.348 | 1.348 |
| family | few_big_zones | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 1.343 | 0.891 |
| family | few_big_zones | g97a1b70a0cd7 | 1 | 0.0% | 0 | — | — | — | 1.214 | 1.214 |
| family | few_big_zones | gd7a3128c7441 | 1 | 0.0% | 0 | — | — | — | 1.169 | 1.169 |
| family | few_big_zones | g813c947fd84b | 2 | 0.0% | 0 | — | — | — | 1.128 | 0.792 |
| family | few_big_zones | gdcac4ea9858d | 1 | 0.0% | 0 | — | — | — | 1.080 | 1.080 |
| family | few_big_zones | gfd7f56c3fba2 | 1 | 0.0% | 0 | — | — | — | 1.034 | 1.034 |
| family | few_big_zones | ours | 1 | 0.0% | 0 | — | — | — | 0.891 | 0.891 |
| family | few_big_zones | gb56104d001da | 1 | 0.0% | 0 | — | — | — | 0.688 | 0.688 |
| family | few_big_zones | gde25b07693aa | 1 | 0.0% | 0 | — | — | — | 0.595 | 0.595 |
| family | few_big_zones | g7e002d7fddb0 | 2 | 0.0% | 0 | — | — | — | 0.546 | 0.479 |
| family | few_big_zones | gab53bdf37914 | 1 | 0.0% | 0 | — | — | — | 0.540 | 0.540 |
| family | few_big_zones | g294f7f881edb | 2 | 0.0% | 0 | — | — | — | 0.514 | 0.493 |
| family | few_big_zones | g66b9fe62698c | 1 | 0.0% | 0 | — | — | — | 0.508 | 0.508 |
| family | few_big_zones | blind_astra | 1 | 0.0% | 0 | — | — | — | 0.408 | 0.408 |
| family | few_big_zones | blind_sol | 1 | 0.0% | 0 | — | — | — | 0.405 | 0.405 |
| family | few_big_zones | blind_opus | 1 | 0.0% | 0 | — | — | — | 0.214 | 0.214 |
| family | few_big_zones | reference | 1 | 0.0% | 0 | — | — | — | 0.051 | 0.051 |
| family | few_outposts | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g97a1b70a0cd7 | 1 | 0.0% | 0 | — | — | — | 1.718 | 1.718 |
| family | few_outposts | gf921b666da2f | 2 | 0.0% | 0 | — | — | — | 1.545 | 1.089 |
| family | few_outposts | gde25b07693aa | 1 | 0.0% | 0 | — | — | — | 0.957 | 0.957 |
| family | few_outposts | g0ac21416d5c3 | 1 | 0.0% | 0 | — | — | — | 0.956 | 0.956 |
| family | few_outposts | gd7a3128c7441 | 1 | 0.0% | 0 | — | — | — | 0.676 | 0.676 |
| family | few_outposts | g9e297a1a164a | 1 | 0.0% | 0 | — | — | — | 0.596 | 0.596 |
| family | few_outposts | g128b5bc9bdbf | 1 | 0.0% | 0 | — | — | — | 0.577 | 0.577 |
| family | few_outposts | gef50993a7a1e | 1 | 0.0% | 0 | — | — | — | 0.556 | 0.556 |
| family | few_outposts | gb56104d001da | 1 | 0.0% | 0 | — | — | — | 0.549 | 0.549 |
| family | few_outposts | g0f9ca82cf9aa | 1 | 0.0% | 0 | — | — | — | 0.535 | 0.535 |
| family | few_outposts | g09771eaecfc9 | 1 | 0.0% | 0 | — | — | — | 0.534 | 0.534 |
| family | few_outposts | g66b9fe62698c | 1 | 0.0% | 0 | — | — | — | 0.499 | 0.499 |
| family | few_outposts | g813c947fd84b | 1 | 0.0% | 0 | — | — | — | 0.496 | 0.496 |
| family | few_outposts | g535e2e6237ed | 1 | 0.0% | 0 | — | — | — | 0.474 | 0.474 |
| family | few_outposts | g32895cd912eb | 1 | 0.0% | 0 | — | — | — | 0.471 | 0.471 |
| family | few_outposts | gf2823114ddfc | 1 | 0.0% | 0 | — | — | — | 0.413 | 0.413 |
| family | few_outposts | gfd7f56c3fba2 | 1 | 0.0% | 0 | — | — | — | 0.393 | 0.393 |
| family | few_outposts | gbb6b6f3dc885 | 1 | 0.0% | 0 | — | — | — | 0.376 | 0.376 |
| family | few_outposts | gdcac4ea9858d | 1 | 0.0% | 0 | — | — | — | 0.372 | 0.372 |
| family | few_outposts | g294f7f881edb | 1 | 0.0% | 0 | — | — | — | 0.368 | 0.368 |
| family | few_outposts | g3c2cb295fb87 | 1 | 0.0% | 0 | — | — | — | 0.345 | 0.345 |
| family | few_outposts | ge8e0bdd2ab11 | 1 | 0.0% | 0 | — | — | — | 0.287 | 0.287 |
| family | few_outposts | ge1f219cfb39e | 1 | 0.0% | 0 | — | — | — | 0.244 | 0.244 |
| family | few_outposts | g3c3535ab036d | 1 | 0.0% | 0 | — | — | — | 0.209 | 0.209 |
| family | few_outposts | g6f0a05a073f2 | 1 | 0.0% | 0 | — | — | — | 0.087 | 0.087 |
| family | few_outposts | g6ff9d738df55 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | few_outposts | g7e002d7fddb0 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | few_outposts | gab53bdf37914 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | high_overlap | gc9afee9f5535 | 32 | 0.0% | 0 | — | — | — | 1.067 | 0.258 |
| family | high_overlap | gafc5a0762582 | 1 | 0.0% | 0 | — | — | — | 0.975 | 0.975 |
| family | high_overlap | g88891c978041 | 1 | 0.0% | 0 | — | — | — | 0.845 | 0.845 |
| family | high_overlap | g5d127c1c78bb | 1 | 0.0% | 0 | — | — | — | 0.735 | 0.735 |
| family | high_overlap | g535e2e6237ed | 1 | 0.0% | 0 | — | — | — | 0.716 | 0.716 |
| family | high_overlap | g14ca00842ea9 | 1 | 0.0% | 0 | — | — | — | 0.676 | 0.676 |
| family | high_overlap | gdcac4ea9858d | 1 | 0.0% | 0 | — | — | — | 0.658 | 0.658 |
| family | high_overlap | gb3184ea7552b | 1 | 0.0% | 0 | — | — | — | 0.641 | 0.641 |
| family | high_overlap | gf3b46bc933e4 | 1 | 0.0% | 0 | — | — | — | 0.636 | 0.636 |
| family | high_overlap | gf921b666da2f | 1 | 0.0% | 0 | — | — | — | 0.589 | 0.589 |
| family | high_overlap | gf2823114ddfc | 1 | 0.0% | 0 | — | — | — | 0.537 | 0.537 |
| family | high_overlap | ge1f219cfb39e | 1 | 0.0% | 0 | — | — | — | 0.516 | 0.516 |
| family | high_overlap | g3c3535ab036d | 1 | 0.0% | 0 | — | — | — | 0.510 | 0.510 |
| family | high_overlap | gbb6b6f3dc885 | 1 | 0.0% | 0 | — | — | — | 0.499 | 0.499 |
| family | high_overlap | g128b5bc9bdbf | 1 | 0.0% | 0 | — | — | — | 0.490 | 0.490 |
| family | high_overlap | g09771eaecfc9 | 1 | 0.0% | 0 | — | — | — | 0.484 | 0.484 |
| family | high_overlap | ge8e0bdd2ab11 | 1 | 0.0% | 0 | — | — | — | 0.468 | 0.468 |
| family | high_overlap | gef50993a7a1e | 1 | 0.0% | 0 | — | — | — | 0.464 | 0.464 |
| family | high_overlap | g0f9ca82cf9aa | 1 | 0.0% | 0 | — | — | — | 0.445 | 0.445 |
| family | high_overlap | g32895cd912eb | 1 | 0.0% | 0 | — | — | — | 0.390 | 0.390 |
| family | high_overlap | g6f0a05a073f2 | 1 | 0.0% | 0 | — | — | — | 0.263 | 0.263 |
| family | high_overlap | g6ff9d738df55 | 1 | 0.0% | 0 | — | — | — | 0.023 | 0.023 |
| family | high_overlap | g1c2906cca55b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | high_overlap | g560ed03b8253 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | high_overlap | g9a4ef19d9d57 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | high_overlap | ge49935c438c3 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | huge_shelves | blind_astra | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | g66b9fe62698c | 1 | 0.0% | 0 | — | — | — | 0.852 | 0.852 |
| family | many_small_zones | rival_best | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | many_small_zones | edge_refinance_portfolio | 1 | 0.0% | 0 | — | — | — | 1.440 | 1.440 |
| family | many_small_zones | gf921b666da2f | 1 | 0.0% | 0 | — | — | — | 1.414 | 1.414 |
| family | many_small_zones | g3b44c5736d98 | 1 | 0.0% | 0 | — | — | — | 1.364 | 1.364 |
| family | many_small_zones | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 1.364 | 1.364 |
| family | many_small_zones | gee55e316dbe8 | 1 | 0.0% | 0 | — | — | — | 1.284 | 1.284 |
| family | many_small_zones | g223432eee6af | 1 | 0.0% | 0 | — | — | — | 1.243 | 1.243 |
| family | many_small_zones | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 1.243 | 1.243 |
| family | many_small_zones | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 1.239 | 1.239 |
| family | many_small_zones | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 1.225 | 1.225 |
| family | many_small_zones | g42b433aa776e | 1 | 0.0% | 0 | — | — | — | 1.225 | 1.225 |
| family | many_small_zones | g701147c87ce2 | 1 | 0.0% | 0 | — | — | — | 1.225 | 1.225 |
| family | many_small_zones | gb1a428d9a32f | 1 | 0.0% | 0 | — | — | — | 1.225 | 1.225 |
| family | many_small_zones | g273209dee1b4 | 1 | 0.0% | 0 | — | — | — | 1.146 | 1.146 |
| family | many_small_zones | g32d937445553 | 1 | 0.0% | 0 | — | — | — | 1.011 | 1.011 |
| family | many_small_zones | g7d093358898e | 1 | 0.0% | 0 | — | — | — | 0.895 | 0.895 |
| family | many_small_zones | g248b933ebac4 | 1 | 0.0% | 0 | — | — | — | 0.890 | 0.890 |
| family | many_small_zones | g8b6d70546810 | 1 | 0.0% | 0 | — | — | — | 0.867 | 0.867 |
| family | many_small_zones | g28ff0ac8eb05 | 1 | 0.0% | 0 | — | — | — | 0.853 | 0.853 |
| family | many_small_zones | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 0.851 | 0.851 |
| family | many_small_zones | g63b2c1344e3c | 1 | 0.0% | 0 | — | — | — | 0.848 | 0.848 |
| family | many_small_zones | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 0.848 | 0.848 |
| family | many_small_zones | g995ff1c6e8e3 | 1 | 0.0% | 0 | — | — | — | 0.848 | 0.848 |
| family | many_small_zones | gecb16761f302 | 1 | 0.0% | 0 | — | — | — | 0.848 | 0.848 |
| family | many_small_zones | g4e884445f747 | 1 | 0.0% | 0 | — | — | — | 0.847 | 0.847 |
| family | many_small_zones | gb2a46e25557b | 1 | 0.0% | 0 | — | — | — | 0.845 | 0.845 |
| family | many_small_zones | g8209b1aa0192 | 1 | 0.0% | 0 | — | — | — | 0.844 | 0.844 |
| family | many_small_zones | g46b1c9f55125 | 1 | 0.0% | 0 | — | — | — | 0.838 | 0.838 |
| family | many_small_zones | g5e8b6a337bef | 1 | 0.0% | 0 | — | — | — | 0.838 | 0.838 |
| family | many_small_zones | g241800c2d306 | 1 | 0.0% | 0 | — | — | — | 0.835 | 0.835 |
| family | many_small_zones | gef50993a7a1e | 1 | 0.0% | 0 | — | — | — | 0.834 | 0.834 |
| family | many_small_zones | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 0.832 | 0.832 |
| family | many_small_zones | g6d69f16fd163 | 1 | 0.0% | 0 | — | — | — | 0.828 | 0.828 |
| family | many_small_zones | g655b74d37c8f | 1 | 0.0% | 0 | — | — | — | 0.826 | 0.826 |
| family | many_small_zones | g0743f591c41a | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | g1268421dc304 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | g13925ddff1c4 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | g1dfae1397340 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | g28f4f8b0b2a0 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | g55f459033a05 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | g855fe045000f | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | g8615a2bf1353 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | gaf2ae663503b | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | gb11d613bac57 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | gc09137261211 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | ge01cb4e91d9c | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | gf481a4e5e1a8 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| family | many_small_zones | g9c0906f7264f | 1 | 0.0% | 0 | — | — | — | 0.820 | 0.820 |
| family | many_small_zones | g6c33b5a33e7f | 1 | 0.0% | 0 | — | — | — | 0.819 | 0.819 |
| family | many_small_zones | g7b1a903b3936 | 1 | 0.0% | 0 | — | — | — | 0.817 | 0.817 |
| family | many_small_zones | g8145393b4a0b | 1 | 0.0% | 0 | — | — | — | 0.817 | 0.817 |
| family | many_small_zones | gc101ef445d7b | 1 | 0.0% | 0 | — | — | — | 0.812 | 0.812 |
| family | many_small_zones | gb7d7d223046d | 1 | 0.0% | 0 | — | — | — | 0.811 | 0.811 |
| family | many_small_zones | g2b517deaf5e8 | 1 | 0.0% | 0 | — | — | — | 0.807 | 0.807 |
| family | many_small_zones | g8731cbae3c4b | 1 | 0.0% | 0 | — | — | — | 0.804 | 0.804 |
| family | many_small_zones | g756c6ba5d6df | 1 | 0.0% | 0 | — | — | — | 0.802 | 0.802 |
| family | many_small_zones | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 0.799 | 0.799 |
| family | many_small_zones | g1a40f9b7b2f8 | 1 | 0.0% | 0 | — | — | — | 0.797 | 0.797 |
| family | many_small_zones | ge2e3aa627554 | 1 | 0.0% | 0 | — | — | — | 0.795 | 0.795 |
| family | many_small_zones | g4f8532add8e4 | 1 | 0.0% | 0 | — | — | — | 0.793 | 0.793 |
| family | many_small_zones | gb7094fb07bd6 | 1 | 0.0% | 0 | — | — | — | 0.792 | 0.792 |
| family | many_small_zones | gc8c37897a99c | 1 | 0.0% | 0 | — | — | — | 0.791 | 0.791 |
| family | many_small_zones | ge59ced6d4e80 | 1 | 0.0% | 0 | — | — | — | 0.782 | 0.782 |
| family | many_small_zones | gf4f350e020d3 | 1 | 0.0% | 0 | — | — | — | 0.782 | 0.782 |
| family | many_small_zones | g6bb80bfa8395 | 1 | 0.0% | 0 | — | — | — | 0.769 | 0.769 |
| family | many_small_zones | g0f66ab93cb13 | 1 | 0.0% | 0 | — | — | — | 0.767 | 0.767 |
| family | many_small_zones | gc5f952720b08 | 1 | 0.0% | 0 | — | — | — | 0.733 | 0.733 |
| family | many_small_zones | g37f082f1abbf | 1 | 0.0% | 0 | — | — | — | 0.732 | 0.732 |
| family | many_small_zones | g3d4b9ff7b65f | 1 | 0.0% | 0 | — | — | — | 0.723 | 0.723 |
| family | many_small_zones | gfaec2491df3d | 1 | 0.0% | 0 | — | — | — | 0.723 | 0.723 |
| family | many_small_zones | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 0.686 | 0.549 |
| family | many_small_zones | gbb6b6f3dc885 | 1 | 0.0% | 0 | — | — | — | 0.655 | 0.655 |
| family | many_small_zones | g1609c0d79fa8 | 1 | 0.0% | 0 | — | — | — | 0.618 | 0.618 |
| family | many_small_zones | gb0a1e38f4aaf | 1 | 0.0% | 0 | — | — | — | 0.527 | 0.527 |
| family | many_small_zones | g5aba28f54a70 | 1 | 0.0% | 0 | — | — | — | 0.521 | 0.521 |
| family | many_small_zones | blind_sol | 1 | 0.0% | 0 | — | — | — | 0.517 | 0.517 |
| family | many_small_zones | g6f638b127245 | 1 | 0.0% | 0 | — | — | — | 0.471 | 0.471 |
| family | many_small_zones | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 0.402 | 0.402 |
| family | many_small_zones | blind_opus | 1 | 0.0% | 0 | — | — | — | 0.311 | 0.311 |
| family | many_small_zones | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 0.304 | 0.304 |
| family | many_small_zones | ge6ceae0c6d79 | 1 | 0.0% | 0 | — | — | — | 0.174 | 0.174 |
| family | many_small_zones | reference | 1 | 0.0% | 0 | — | — | — | 0.058 | 0.058 |
| family | many_small_zones | g848ea671cbba | 1 | 0.0% | 0 | — | — | — | 0.005 | 0.005 |
| family | many_small_zones | g5621b9e326d6 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | many_small_zones | g886a029ec202 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | many_small_zones | gdbbbed743d5d | 1 | 100.0% | 0 | — | — | — | 0.022 | 0.022 |
| family | no_overlap | ge8e0bdd2ab11 | 1 | 0.0% | 0 | — | — | — | 1.731 | 1.731 |
| family | no_overlap | g3c3535ab036d | 1 | 0.0% | 0 | — | — | — | 1.567 | 1.567 |
| family | no_overlap | g128b5bc9bdbf | 1 | 0.0% | 0 | — | — | — | 1.518 | 1.518 |
| family | no_overlap | gef50993a7a1e | 1 | 0.0% | 0 | — | — | — | 1.518 | 1.518 |
| family | no_overlap | ge1f219cfb39e | 1 | 0.0% | 0 | — | — | — | 1.511 | 1.511 |
| family | no_overlap | g09771eaecfc9 | 1 | 0.0% | 0 | — | — | — | 1.405 | 1.405 |
| family | no_overlap | g0f9ca82cf9aa | 1 | 0.0% | 0 | — | — | — | 1.384 | 1.384 |
| family | no_overlap | g32895cd912eb | 1 | 0.0% | 0 | — | — | — | 1.357 | 1.357 |
| family | no_overlap | g14ca00842ea9 | 1 | 0.0% | 0 | — | — | — | 1.315 | 1.315 |
| family | no_overlap | ge49935c438c3 | 1 | 0.0% | 0 | — | — | — | 1.287 | 1.287 |
| family | no_overlap | gafc5a0762582 | 1 | 0.0% | 0 | — | — | — | 1.274 | 1.274 |
| family | no_overlap | g88891c978041 | 1 | 0.0% | 0 | — | — | — | 1.195 | 1.195 |
| family | no_overlap | gfd7f56c3fba2 | 1 | 0.0% | 0 | — | — | — | 1.191 | 1.191 |
| family | no_overlap | gbb6b6f3dc885 | 1 | 0.0% | 0 | — | — | — | 1.183 | 1.183 |
| family | no_overlap | g560ed03b8253 | 1 | 0.0% | 0 | — | — | — | 1.169 | 1.169 |
| family | no_overlap | gde25b07693aa | 1 | 0.0% | 0 | — | — | — | 1.050 | 1.050 |
| family | no_overlap | g9a4ef19d9d57 | 1 | 0.0% | 0 | — | — | — | 0.996 | 0.996 |
| family | no_overlap | gf2823114ddfc | 1 | 0.0% | 0 | — | — | — | 0.951 | 0.951 |
| family | no_overlap | g535e2e6237ed | 1 | 0.0% | 0 | — | — | — | 0.947 | 0.947 |
| family | no_overlap | gab53bdf37914 | 1 | 0.0% | 0 | — | — | — | 0.841 | 0.841 |
| family | no_overlap | blind_sol | 1 | 0.0% | 0 | — | — | — | 0.832 | 0.832 |
| family | no_overlap | g97a1b70a0cd7 | 1 | 0.0% | 0 | — | — | — | 0.828 | 0.828 |
| family | no_overlap | rival_best | 1 | 0.0% | 0 | — | — | — | 0.815 | 0.815 |
| family | no_overlap | gdcac4ea9858d | 1 | 0.0% | 0 | — | — | — | 0.503 | 0.503 |
| family | no_overlap | blind_astra | 1 | 0.0% | 0 | — | — | — | 0.479 | 0.479 |
| family | no_overlap | gf921b666da2f | 1 | 0.0% | 0 | — | — | — | 0.477 | 0.477 |
| family | no_overlap | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 0.459 | 0.162 |
| family | no_overlap | edge_refinance_portfolio | 1 | 0.0% | 0 | — | — | — | 0.170 | 0.170 |
| family | no_overlap | ours | 1 | 0.0% | 0 | — | — | — | 0.162 | 0.162 |
| family | no_overlap | blind_opus | 1 | 0.0% | 0 | — | — | — | 0.146 | 0.146 |
| family | no_overlap | reference | 1 | 0.0% | 0 | — | — | — | 0.035 | 0.035 |
| family | no_overlap | g1c2906cca55b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | no_overlap | g5d127c1c78bb | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | no_overlap | gb3184ea7552b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | no_overlap | gf3b46bc933e4 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | one_supplier | blind_opus | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | blind_sol | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | deadline_sniper | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | edge_refinance_portfolio | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | g14ca00842ea9 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | g88891c978041 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | gafc5a0762582 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | rival_best | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | gc9afee9f5535 | 3 | 0.0% | 0 | — | — | — | 1.611 | 1.321 |
| family | one_supplier | g3c3535ab036d | 1 | 0.0% | 0 | — | — | — | 1.589 | 1.589 |
| family | one_supplier | g128b5bc9bdbf | 1 | 0.0% | 0 | — | — | — | 1.578 | 1.578 |
| family | one_supplier | g5bf3f7344152 | 1 | 0.0% | 0 | — | — | — | 1.509 | 1.509 |
| family | one_supplier | ge6037c9206bf | 1 | 0.0% | 0 | — | — | — | 1.509 | 1.509 |
| family | one_supplier | ge6fc274dfd91 | 1 | 0.0% | 0 | — | — | — | 1.509 | 1.509 |
| family | one_supplier | gf921b666da2f | 1 | 0.0% | 0 | — | — | — | 1.495 | 1.495 |
| family | one_supplier | g09771eaecfc9 | 1 | 0.0% | 0 | — | — | — | 1.482 | 1.482 |
| family | one_supplier | gef50993a7a1e | 2 | 0.0% | 0 | — | — | — | 1.437 | 1.296 |
| family | one_supplier | ge8e0bdd2ab11 | 1 | 0.0% | 0 | — | — | — | 1.379 | 1.379 |
| family | one_supplier | g0f9ca82cf9aa | 1 | 0.0% | 0 | — | — | — | 1.348 | 1.348 |
| family | one_supplier | g7ce9b091f708 | 1 | 0.0% | 0 | — | — | — | 1.321 | 1.321 |
| family | one_supplier | g841d15a36907 | 1 | 0.0% | 0 | — | — | — | 1.321 | 1.321 |
| family | one_supplier | ga56510d2f0e6 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| family | one_supplier | ga1802c568e3e | 1 | 0.0% | 0 | — | — | — | 1.296 | 1.296 |
| family | one_supplier | g32895cd912eb | 1 | 0.0% | 0 | — | — | — | 1.286 | 1.286 |
| family | one_supplier | g1a6a710cf863 | 1 | 0.0% | 0 | — | — | — | 1.275 | 1.275 |
| family | one_supplier | g2c7d1a956d17 | 1 | 0.0% | 0 | — | — | — | 1.275 | 1.275 |
| family | one_supplier | g7b1a903b3936 | 1 | 0.0% | 0 | — | — | — | 1.275 | 1.275 |
| family | one_supplier | gbb6b6f3dc885 | 1 | 0.0% | 0 | — | — | — | 1.269 | 1.269 |
| family | one_supplier | ge1f219cfb39e | 1 | 0.0% | 0 | — | — | — | 1.232 | 1.232 |
| family | one_supplier | g9a4ef19d9d57 | 1 | 0.0% | 0 | — | — | — | 1.217 | 1.217 |
| family | one_supplier | gf2823114ddfc | 1 | 0.0% | 0 | — | — | — | 1.134 | 1.134 |
| family | one_supplier | g535e2e6237ed | 1 | 0.0% | 0 | — | — | — | 1.033 | 1.033 |
| family | one_supplier | gdcac4ea9858d | 1 | 0.0% | 0 | — | — | — | 0.789 | 0.789 |
| family | one_supplier | g6f0a05a073f2 | 1 | 0.0% | 0 | — | — | — | 0.650 | 0.650 |
| family | one_supplier | g6ff9d738df55 | 1 | 0.0% | 0 | — | — | — | 0.026 | 0.026 |
| family | one_supplier | g1c2906cca55b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | one_supplier | g560ed03b8253 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | one_supplier | g5d127c1c78bb | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | one_supplier | gb3184ea7552b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | one_supplier | ge49935c438c3 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | one_supplier | gf3b46bc933e4 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | one_supplier | reference | 1 | 100.0% | 0 | — | — | — | 1.000 | 1.000 |
| family | sampled | g14ca00842ea9 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g1a6a710cf863 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g2c7d1a956d17 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g5bf3f7344152 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g78d66f9f7ba7 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g7ce9b091f708 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g841d15a36907 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g88891c978041 | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g88a289b27939 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ga1802c568e3e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ga2ec36eb998f | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ga56510d2f0e6 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ge6037c9206bf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ge6fc274dfd91 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ge7fb2bb2473f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ged6cd36bc943 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gafc5a0762582 | 3 | 0.0% | 0 | — | — | — | 1.962 | 1.886 |
| family | sampled | g417c8832a688 | 2 | 0.0% | 0 | — | — | — | 1.932 | 1.865 |
| family | sampled | g535e2e6237ed | 8 | 0.0% | 0 | — | — | — | 1.740 | 0.979 |
| family | sampled | g7b1a903b3936 | 3 | 0.0% | 0 | — | — | — | 1.726 | 1.178 |
| family | sampled | g6c33b5a33e7f | 2 | 0.0% | 0 | — | — | — | 1.711 | 1.423 |
| family | sampled | gf2823114ddfc | 8 | 0.0% | 0 | — | — | — | 1.683 | 1.186 |
| family | sampled | ge8e0bdd2ab11 | 5 | 0.0% | 0 | — | — | — | 1.677 | 1.345 |
| family | sampled | g3c2cb295fb87 | 2 | 0.0% | 0 | — | — | — | 1.648 | 1.295 |
| family | sampled | gc9afee9f5535 | 29 | 0.0% | 0 | — | — | — | 1.640 | 0.853 |
| family | sampled | g195c42c9be8a | 2 | 0.0% | 0 | — | — | — | 1.638 | 1.277 |
| family | sampled | g725bba589bb3 | 2 | 0.0% | 0 | — | — | — | 1.603 | 1.207 |
| family | sampled | g46c757c04086 | 2 | 0.0% | 0 | — | — | — | 1.599 | 1.197 |
| family | sampled | ours | 9 | 0.0% | 0 | — | — | — | 1.598 | 0.430 |
| family | sampled | edge_refinance_portfolio | 7 | 0.0% | 0 | — | — | — | 1.568 | 0.796 |
| family | sampled | g5ef9181c5bc0 | 2 | 0.0% | 0 | — | — | — | 1.563 | 1.125 |
| family | sampled | gef50993a7a1e | 12 | 0.0% | 0 | — | — | — | 1.561 | 1.037 |
| family | sampled | g63b2c1344e3c | 2 | 0.0% | 0 | — | — | — | 1.559 | 1.117 |
| family | sampled | g28f4f8b0b2a0 | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.114 |
| family | sampled | g0a1493e4d657 | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.113 |
| family | sampled | g1268421dc304 | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.113 |
| family | sampled | g13925ddff1c4 | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.113 |
| family | sampled | g3e7b98b2bec4 | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.113 |
| family | sampled | g46b1c9f55125 | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.113 |
| family | sampled | g55f459033a05 | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.113 |
| family | sampled | g6d69f16fd163 | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.113 |
| family | sampled | g855fe045000f | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.113 |
| family | sampled | g8615a2bf1353 | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.113 |
| family | sampled | gaf2ae663503b | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.113 |
| family | sampled | gc09137261211 | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.113 |
| family | sampled | ge01cb4e91d9c | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.113 |
| family | sampled | gb7d7d223046d | 2 | 0.0% | 0 | — | — | — | 1.557 | 1.113 |
| family | sampled | rival_best | 7 | 0.0% | 0 | — | — | — | 1.553 | 0.083 |
| family | sampled | g655b74d37c8f | 2 | 0.0% | 0 | — | — | — | 1.551 | 1.102 |
| family | sampled | g8731cbae3c4b | 2 | 0.0% | 0 | — | — | — | 1.549 | 1.098 |
| family | sampled | ge2e3aa627554 | 2 | 0.0% | 0 | — | — | — | 1.544 | 1.087 |
| family | sampled | g4f8532add8e4 | 2 | 0.0% | 0 | — | — | — | 1.541 | 1.082 |
| family | sampled | g241800c2d306 | 2 | 0.0% | 0 | — | — | — | 1.531 | 1.061 |
| family | sampled | gb2a46e25557b | 2 | 0.0% | 0 | — | — | — | 1.529 | 1.059 |
| family | sampled | g09771eaecfc9 | 8 | 0.0% | 0 | — | — | — | 1.523 | 0.946 |
| family | sampled | gf921b666da2f | 17 | 0.0% | 0 | — | — | — | 1.521 | 0.418 |
| family | sampled | g0db4229948d3 | 2 | 0.0% | 0 | — | — | — | 1.514 | 1.029 |
| family | sampled | g8b6d70546810 | 2 | 0.0% | 0 | — | — | — | 1.502 | 1.003 |
| family | sampled | g995ff1c6e8e3 | 2 | 0.0% | 0 | — | — | — | 1.502 | 1.003 |
| family | sampled | g03ab7fe2cb7b | 2 | 0.0% | 0 | — | — | — | 1.501 | 1.003 |
| family | sampled | g0f9ca82cf9aa | 5 | 0.0% | 0 | — | — | — | 1.501 | 1.008 |
| family | sampled | g4e884445f747 | 2 | 0.0% | 0 | — | — | — | 1.500 | 1.000 |
| family | sampled | gbdf8911661ac | 2 | 0.0% | 0 | — | — | — | 1.495 | 0.989 |
| family | sampled | g3c3535ab036d | 8 | 0.0% | 0 | — | — | — | 1.482 | 0.945 |
| family | sampled | g45450ebd25e1 | 2 | 0.0% | 0 | — | — | — | 1.469 | 0.939 |
| family | sampled | g128b5bc9bdbf | 5 | 0.0% | 0 | — | — | — | 1.464 | 1.037 |
| family | sampled | g3d4b9ff7b65f | 2 | 0.0% | 0 | — | — | — | 1.461 | 0.922 |
| family | sampled | g32895cd912eb | 8 | 0.0% | 0 | — | — | — | 1.460 | 0.807 |
| family | sampled | g0f66ab93cb13 | 2 | 0.0% | 0 | — | — | — | 1.451 | 0.903 |
| family | sampled | gbb6b6f3dc885 | 10 | 0.0% | 0 | — | — | — | 1.426 | 0.809 |
| family | sampled | gdcac4ea9858d | 8 | 0.0% | 0 | — | — | — | 1.419 | 0.500 |
| family | sampled | ga20732c127df | 2 | 0.0% | 0 | — | — | — | 1.412 | 0.823 |
| family | sampled | g2b517deaf5e8 | 2 | 0.0% | 0 | — | — | — | 1.391 | 0.782 |
| family | sampled | g0605fe721f1a | 2 | 0.0% | 0 | — | — | — | 1.387 | 0.775 |
| family | sampled | gb1a428d9a32f | 2 | 0.0% | 0 | — | — | — | 1.387 | 0.775 |
| family | sampled | g0743f591c41a | 2 | 0.0% | 0 | — | — | — | 1.387 | 0.775 |
| family | sampled | g273209dee1b4 | 2 | 0.0% | 0 | — | — | — | 1.384 | 0.768 |
| family | sampled | g42b433aa776e | 2 | 0.0% | 0 | — | — | — | 1.381 | 0.762 |
| family | sampled | g99a47c960b35 | 2 | 0.0% | 0 | — | — | — | 1.380 | 0.761 |
| family | sampled | g06265f428fd6 | 2 | 0.0% | 0 | — | — | — | 1.372 | 0.744 |
| family | sampled | g6f638b127245 | 2 | 0.0% | 0 | — | — | — | 1.355 | 0.709 |
| family | sampled | g6f0a05a073f2 | 7 | 0.0% | 0 | — | — | — | 1.343 | 0.336 |
| family | sampled | gde25b07693aa | 2 | 0.0% | 0 | — | — | — | 1.342 | 0.684 |
| family | sampled | blind_astra | 8 | 0.0% | 0 | — | — | — | 1.333 | 0.243 |
| family | sampled | gc8c37897a99c | 2 | 0.0% | 0 | — | — | — | 1.332 | 0.664 |
| family | sampled | ge1f219cfb39e | 5 | 0.0% | 0 | — | — | — | 1.318 | 0.757 |
| family | sampled | blind_sol | 10 | 0.0% | 0 | — | — | — | 1.309 | 0.246 |
| family | sampled | g0ac21416d5c3 | 3 | 0.0% | 0 | — | — | — | 1.305 | 0.856 |
| family | sampled | g9e297a1a164a | 3 | 0.0% | 0 | — | — | — | 1.298 | 0.580 |
| family | sampled | ge6ceae0c6d79 | 2 | 0.0% | 0 | — | — | — | 1.287 | 0.574 |
| family | sampled | g5aba28f54a70 | 2 | 0.0% | 0 | — | — | — | 1.264 | 0.527 |
| family | sampled | g8209b1aa0192 | 1 | 0.0% | 0 | — | — | — | 1.128 | 1.128 |
| family | sampled | g97a1b70a0cd7 | 2 | 0.0% | 0 | — | — | — | 1.112 | 0.224 |
| family | sampled | g9c0906f7264f | 1 | 0.0% | 0 | — | — | — | 1.103 | 1.103 |
| family | sampled | g66b9fe62698c | 2 | 0.0% | 0 | — | — | — | 1.102 | 0.204 |
| family | sampled | gb56104d001da | 3 | 0.0% | 0 | — | — | — | 1.102 | 0.254 |
| family | sampled | gc101ef445d7b | 1 | 0.0% | 0 | — | — | — | 1.096 | 1.096 |
| family | sampled | g813c947fd84b | 2 | 0.0% | 0 | — | — | — | 1.086 | 0.704 |
| family | sampled | gd7a3128c7441 | 3 | 0.0% | 0 | — | — | — | 1.077 | 0.255 |
| family | sampled | g756c6ba5d6df | 1 | 0.0% | 0 | — | — | — | 1.072 | 1.072 |
| family | sampled | gab53bdf37914 | 2 | 0.0% | 0 | — | — | — | 1.064 | 0.128 |
| family | sampled | gfaec2491df3d | 1 | 0.0% | 0 | — | — | — | 1.053 | 1.053 |
| family | sampled | g6bb80bfa8395 | 1 | 0.0% | 0 | — | — | — | 1.014 | 1.014 |
| family | sampled | gecb16761f302 | 1 | 0.0% | 0 | — | — | — | 1.003 | 1.003 |
| family | sampled | gf4f350e020d3 | 1 | 0.0% | 0 | — | — | — | 1.003 | 1.003 |
| family | sampled | g886a029ec202 | 2 | 0.0% | 0 | — | — | — | 1.000 | 0.000 |
| family | sampled | g1a40f9b7b2f8 | 1 | 0.0% | 0 | — | — | — | 0.995 | 0.995 |
| family | sampled | blind_opus | 8 | 0.0% | 0 | — | — | — | 0.982 | 0.017 |
| family | sampled | gb7094fb07bd6 | 1 | 0.0% | 0 | — | — | — | 0.972 | 0.972 |
| family | sampled | gee55e316dbe8 | 2 | 0.0% | 0 | — | — | — | 0.908 | 0.775 |
| family | sampled | g32d937445553 | 1 | 0.0% | 0 | — | — | — | 0.880 | 0.880 |
| family | sampled | g1dfae1397340 | 2 | 0.0% | 0 | — | — | — | 0.878 | 0.337 |
| family | sampled | g223432eee6af | 1 | 0.0% | 0 | — | — | — | 0.794 | 0.794 |
| family | sampled | g701147c87ce2 | 1 | 0.0% | 0 | — | — | — | 0.775 | 0.775 |
| family | sampled | g3b44c5736d98 | 2 | 0.0% | 0 | — | — | — | 0.750 | 0.293 |
| family | sampled | g8145393b4a0b | 2 | 0.0% | 0 | — | — | — | 0.720 | 0.293 |
| family | sampled | g1609c0d79fa8 | 1 | 0.0% | 0 | — | — | — | 0.707 | 0.707 |
| family | sampled | g2d86f72b5baf | 2 | 0.0% | 0 | — | — | — | 0.703 | 0.293 |
| family | sampled | g5e8b6a337bef | 2 | 0.0% | 0 | — | — | — | 0.703 | 0.293 |
| family | sampled | g7d093358898e | 2 | 0.0% | 0 | — | — | — | 0.703 | 0.293 |
| family | sampled | gb11d613bac57 | 2 | 0.0% | 0 | — | — | — | 0.703 | 0.293 |
| family | sampled | gb731838f6d70 | 2 | 0.0% | 0 | — | — | — | 0.703 | 0.293 |
| family | sampled | gf481a4e5e1a8 | 2 | 0.0% | 0 | — | — | — | 0.703 | 0.293 |
| family | sampled | g28ff0ac8eb05 | 2 | 0.0% | 0 | — | — | — | 0.703 | 0.292 |
| family | sampled | g7e002d7fddb0 | 2 | 0.0% | 0 | — | — | — | 0.693 | 0.460 |
| family | sampled | gb0a1e38f4aaf | 1 | 0.0% | 0 | — | — | — | 0.675 | 0.675 |
| family | sampled | g6ff9d738df55 | 3 | 0.0% | 0 | — | — | — | 0.648 | 0.000 |
| family | sampled | g37f082f1abbf | 2 | 0.0% | 0 | — | — | — | 0.643 | 0.282 |
| family | sampled | g248b933ebac4 | 2 | 0.0% | 0 | — | — | — | 0.643 | 0.282 |
| family | sampled | ge59ced6d4e80 | 2 | 0.0% | 0 | — | — | — | 0.643 | 0.282 |
| family | sampled | anti_auction_cap@manifest | 1 | 0.0% | 0 | — | — | — | 0.492 | 0.492 |
| family | sampled | g5621b9e326d6 | 2 | 0.0% | 0 | — | — | — | 0.459 | 0.349 |
| family | sampled | g294f7f881edb | 2 | 0.0% | 0 | — | — | — | 0.314 | 0.274 |
| family | sampled | gc5f952720b08 | 2 | 0.0% | 0 | — | — | — | 0.227 | 0.162 |
| family | sampled | idle | 1 | 0.0% | 0 | — | — | — | 0.028 | 0.028 |
| family | sampled | g848ea671cbba | 2 | 0.0% | 0 | — | — | — | 0.003 | 0.002 |
| family | sampled | g1c2906cca55b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | sampled | g560ed03b8253 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | sampled | g5d127c1c78bb | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | sampled | g9a4ef19d9d57 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | sampled | gb3184ea7552b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | sampled | ge49935c438c3 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | sampled | gf3b46bc933e4 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | sampled | gfd7f56c3fba2 | 3 | 33.3% | 0 | — | — | — | 0.950 | 0.015 |
| family | sampled | reference | 9 | 22.2% | 0 | — | — | — | 0.633 | 0.016 |
| family | sampled | gdbbbed743d5d | 1 | 100.0% | 0 | — | — | — | 0.014 | 0.014 |
| family | scarce_supply | blind_astra | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | blind_sol | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | edge_refinance_portfolio | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | g97a1b70a0cd7 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gab53bdf37914 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gde25b07693aa | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gfd7f56c3fba2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | ours | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | rival_best | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | scarce_supply | gc9afee9f5535 | 5 | 0.0% | 0 | — | — | — | 1.708 | 0.538 |
| family | scarce_supply | gf921b666da2f | 4 | 0.0% | 0 | — | — | — | 1.648 | 0.593 |
| family | scarce_supply | ga56510d2f0e6 | 1 | 0.0% | 0 | — | — | — | 0.916 | 0.916 |
| family | scarce_supply | g1a6a710cf863 | 1 | 0.0% | 0 | — | — | — | 0.895 | 0.895 |
| family | scarce_supply | g2c7d1a956d17 | 1 | 0.0% | 0 | — | — | — | 0.895 | 0.895 |
| family | scarce_supply | g7b1a903b3936 | 1 | 0.0% | 0 | — | — | — | 0.895 | 0.895 |
| family | scarce_supply | g841d15a36907 | 1 | 0.0% | 0 | — | — | — | 0.758 | 0.758 |
| family | scarce_supply | g7ce9b091f708 | 1 | 0.0% | 0 | — | — | — | 0.538 | 0.538 |
| family | scarce_supply | g5bf3f7344152 | 1 | 0.0% | 0 | — | — | — | 0.448 | 0.448 |
| family | scarce_supply | ge6037c9206bf | 1 | 0.0% | 0 | — | — | — | 0.448 | 0.448 |
| family | scarce_supply | ge6fc274dfd91 | 1 | 0.0% | 0 | — | — | — | 0.448 | 0.448 |
| family | scarce_supply | ga1802c568e3e | 1 | 0.0% | 0 | — | — | — | 0.364 | 0.364 |
| family | scarce_supply | gef50993a7a1e | 1 | 0.0% | 0 | — | — | — | 0.364 | 0.364 |
| family | scarce_supply | blind_opus | 2 | 0.0% | 0 | — | — | — | 0.334 | 0.071 |
| family | scarce_supply | reference | 2 | 50.0% | 0 | — | — | — | 0.585 | 0.170 |
| family | tiny_shelves | ge1f219cfb39e | 1 | 0.0% | 0 | — | — | — | 1.333 | 1.333 |
| family | tiny_shelves | g128b5bc9bdbf | 1 | 0.0% | 0 | — | — | — | 1.305 | 1.305 |
| family | tiny_shelves | ge8e0bdd2ab11 | 1 | 0.0% | 0 | — | — | — | 1.303 | 1.303 |
| family | tiny_shelves | gf2823114ddfc | 2 | 0.0% | 0 | — | — | — | 1.271 | 1.189 |
| family | tiny_shelves | g0f9ca82cf9aa | 1 | 0.0% | 0 | — | — | — | 1.239 | 1.239 |
| family | tiny_shelves | blind_astra | 2 | 0.0% | 0 | — | — | — | 1.229 | 0.457 |
| family | tiny_shelves | g535e2e6237ed | 2 | 0.0% | 0 | — | — | — | 1.212 | 1.071 |
| family | tiny_shelves | ours | 2 | 0.0% | 0 | — | — | — | 1.195 | 0.391 |
| family | tiny_shelves | gc9afee9f5535 | 3 | 0.0% | 0 | — | — | — | 1.109 | 0.391 |
| family | tiny_shelves | g3c3535ab036d | 2 | 0.0% | 0 | — | — | — | 1.099 | 0.901 |
| family | tiny_shelves | gef50993a7a1e | 2 | 0.0% | 0 | — | — | — | 1.012 | 0.719 |
| family | tiny_shelves | g09771eaecfc9 | 2 | 0.0% | 0 | — | — | — | 1.004 | 0.714 |
| family | tiny_shelves | gbb6b6f3dc885 | 2 | 0.0% | 0 | — | — | — | 1.003 | 0.933 |
| family | tiny_shelves | rival_best | 1 | 0.0% | 0 | — | — | — | 1.001 | 1.001 |
| family | tiny_shelves | gdcac4ea9858d | 2 | 0.0% | 0 | — | — | — | 0.962 | 0.869 |
| family | tiny_shelves | g32895cd912eb | 2 | 0.0% | 0 | — | — | — | 0.959 | 0.766 |
| family | tiny_shelves | blind_sol | 1 | 0.0% | 0 | — | — | — | 0.847 | 0.847 |
| family | tiny_shelves | g66b9fe62698c | 1 | 0.0% | 0 | — | — | — | 0.775 | 0.775 |
| family | tiny_shelves | g6f0a05a073f2 | 1 | 0.0% | 0 | — | — | — | 0.428 | 0.428 |
| family | tiny_shelves | blind_opus | 1 | 0.0% | 0 | — | — | — | 0.149 | 0.149 |
| family | tiny_shelves | reference | 1 | 0.0% | 0 | — | — | — | 0.044 | 0.044 |
| family | tiny_shelves | gf921b666da2f | 3 | 33.3% | 0 | — | — | — | 1.004 | 0.040 |
| field | blind | g14ca00842ea9 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | blind | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | blind | g1a6a710cf863 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | blind | g2c7d1a956d17 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | blind | g841d15a36907 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | blind | g88891c978041 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | blind | g88a289b27939 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | blind | ga1802c568e3e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | blind | ga2ec36eb998f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | blind | ged6cd36bc943 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | blind | g7ce9b091f708 | 1 | 0.0% | 0 | — | — | — | 1.996 | 1.996 |
| field | blind | ga56510d2f0e6 | 1 | 0.0% | 0 | — | — | — | 1.996 | 1.996 |
| field | blind | gafc5a0762582 | 2 | 0.0% | 0 | — | — | — | 1.943 | 1.886 |
| field | blind | g417c8832a688 | 1 | 0.0% | 0 | — | — | — | 1.865 | 1.865 |
| field | blind | g5bf3f7344152 | 1 | 0.0% | 0 | — | — | — | 1.830 | 1.830 |
| field | blind | ge6037c9206bf | 1 | 0.0% | 0 | — | — | — | 1.830 | 1.830 |
| field | blind | ge6fc274dfd91 | 1 | 0.0% | 0 | — | — | — | 1.830 | 1.830 |
| field | blind | g7b1a903b3936 | 2 | 0.0% | 0 | — | — | — | 1.589 | 1.178 |
| field | blind | g535e2e6237ed | 5 | 0.0% | 0 | — | — | — | 1.584 | 0.979 |
| field | blind | gf2823114ddfc | 5 | 0.0% | 0 | — | — | — | 1.492 | 1.186 |
| field | blind | gf921b666da2f | 4 | 0.0% | 1 | 1.00 | 100.0% | 100.0% | 1.474 | 0.971 |
| field | blind | ge8e0bdd2ab11 | 3 | 0.0% | 0 | — | — | — | 1.462 | 1.345 |
| field | blind | g6c33b5a33e7f | 1 | 0.0% | 0 | — | — | — | 1.423 | 1.423 |
| field | blind | g1dfae1397340 | 1 | 0.0% | 0 | — | — | — | 1.419 | 1.419 |
| field | blind | gc9afee9f5535 | 7 | 0.0% | 1 | 1.00 | 100.0% | 100.0% | 1.339 | 0.937 |
| field | blind | g9e297a1a164a | 1 | 0.0% | 0 | — | — | — | 1.314 | 1.314 |
| field | blind | g3c2cb295fb87 | 1 | 0.0% | 0 | — | — | — | 1.295 | 1.295 |
| field | blind | gef50993a7a1e | 7 | 0.0% | 0 | — | — | — | 1.248 | 1.013 |
| field | blind | g09771eaecfc9 | 5 | 0.0% | 0 | — | — | — | 1.236 | 0.946 |
| field | blind | g3b44c5736d98 | 1 | 0.0% | 0 | — | — | — | 1.207 | 1.207 |
| field | blind | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 1.207 | 1.207 |
| field | blind | g46c757c04086 | 1 | 0.0% | 0 | — | — | — | 1.197 | 1.197 |
| field | blind | g3c3535ab036d | 5 | 0.0% | 0 | — | — | — | 1.172 | 0.945 |
| field | blind | g0f9ca82cf9aa | 3 | 0.0% | 0 | — | — | — | 1.168 | 1.008 |
| field | blind | g8145393b4a0b | 1 | 0.0% | 0 | — | — | — | 1.148 | 1.148 |
| field | blind | g32895cd912eb | 5 | 0.0% | 0 | — | — | — | 1.137 | 0.807 |
| field | blind | g8209b1aa0192 | 1 | 0.0% | 0 | — | — | — | 1.128 | 1.128 |
| field | blind | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 1.125 | 1.125 |
| field | blind | g63b2c1344e3c | 1 | 0.0% | 0 | — | — | — | 1.117 | 1.117 |
| field | blind | g28f4f8b0b2a0 | 1 | 0.0% | 0 | — | — | — | 1.114 | 1.114 |
| field | blind | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | g1268421dc304 | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | g13925ddff1c4 | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | g28ff0ac8eb05 | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | g46b1c9f55125 | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | g55f459033a05 | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | g5e8b6a337bef | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | g6d69f16fd163 | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | g7d093358898e | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | g855fe045000f | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | g8615a2bf1353 | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | gaf2ae663503b | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | gb11d613bac57 | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | gc09137261211 | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | ge01cb4e91d9c | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | gf481a4e5e1a8 | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | gb7d7d223046d | 1 | 0.0% | 0 | — | — | — | 1.113 | 1.113 |
| field | blind | g128b5bc9bdbf | 3 | 0.0% | 0 | — | — | — | 1.107 | 1.037 |
| field | blind | g9c0906f7264f | 1 | 0.0% | 0 | — | — | — | 1.103 | 1.103 |
| field | blind | g655b74d37c8f | 1 | 0.0% | 0 | — | — | — | 1.102 | 1.102 |
| field | blind | g8731cbae3c4b | 1 | 0.0% | 0 | — | — | — | 1.098 | 1.098 |
| field | blind | gc101ef445d7b | 1 | 0.0% | 0 | — | — | — | 1.096 | 1.096 |
| field | blind | ge2e3aa627554 | 1 | 0.0% | 0 | — | — | — | 1.087 | 1.087 |
| field | blind | g4f8532add8e4 | 1 | 0.0% | 0 | — | — | — | 1.082 | 1.082 |
| field | blind | g756c6ba5d6df | 1 | 0.0% | 0 | — | — | — | 1.072 | 1.072 |
| field | blind | gdcac4ea9858d | 5 | 0.0% | 0 | — | — | — | 1.070 | 0.500 |
| field | blind | g241800c2d306 | 1 | 0.0% | 0 | — | — | — | 1.061 | 1.061 |
| field | blind | g0ac21416d5c3 | 1 | 0.0% | 0 | — | — | — | 1.060 | 1.060 |
| field | blind | gb2a46e25557b | 1 | 0.0% | 0 | — | — | — | 1.059 | 1.059 |
| field | blind | gfaec2491df3d | 1 | 0.0% | 0 | — | — | — | 1.053 | 1.053 |
| field | blind | gb56104d001da | 1 | 0.0% | 0 | — | — | — | 1.052 | 1.052 |
| field | blind | gbb6b6f3dc885 | 6 | 0.0% | 0 | — | — | — | 1.043 | 0.809 |
| field | blind | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 1.029 | 1.029 |
| field | blind | g6bb80bfa8395 | 1 | 0.0% | 0 | — | — | — | 1.014 | 1.014 |
| field | blind | g37f082f1abbf | 1 | 0.0% | 0 | — | — | — | 1.005 | 1.005 |
| field | blind | g248b933ebac4 | 1 | 0.0% | 0 | — | — | — | 1.003 | 1.003 |
| field | blind | g8b6d70546810 | 1 | 0.0% | 0 | — | — | — | 1.003 | 1.003 |
| field | blind | g995ff1c6e8e3 | 1 | 0.0% | 0 | — | — | — | 1.003 | 1.003 |
| field | blind | ge59ced6d4e80 | 1 | 0.0% | 0 | — | — | — | 1.003 | 1.003 |
| field | blind | gecb16761f302 | 1 | 0.0% | 0 | — | — | — | 1.003 | 1.003 |
| field | blind | gf4f350e020d3 | 1 | 0.0% | 0 | — | — | — | 1.003 | 1.003 |
| field | blind | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 1.003 | 1.003 |
| field | blind | g4e884445f747 | 1 | 0.0% | 0 | — | — | — | 1.000 | 1.000 |
| field | blind | g1a40f9b7b2f8 | 1 | 0.0% | 0 | — | — | — | 0.995 | 0.995 |
| field | blind | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 0.989 | 0.989 |
| field | blind | gd7a3128c7441 | 1 | 0.0% | 0 | — | — | — | 0.976 | 0.976 |
| field | blind | gb7094fb07bd6 | 1 | 0.0% | 0 | — | — | — | 0.972 | 0.972 |
| field | blind | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 0.939 | 0.939 |
| field | blind | g3d4b9ff7b65f | 1 | 0.0% | 0 | — | — | — | 0.922 | 0.922 |
| field | blind | g0f66ab93cb13 | 1 | 0.0% | 0 | — | — | — | 0.903 | 0.903 |
| field | blind | g32d937445553 | 1 | 0.0% | 0 | — | — | — | 0.880 | 0.880 |
| field | blind | ge1f219cfb39e | 3 | 0.0% | 0 | — | — | — | 0.863 | 0.757 |
| field | blind | g6f0a05a073f2 | 4 | 0.0% | 0 | — | — | — | 0.850 | 0.336 |
| field | blind | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | blind | g223432eee6af | 1 | 0.0% | 0 | — | — | — | 0.794 | 0.794 |
| field | blind | g2b517deaf5e8 | 1 | 0.0% | 0 | — | — | — | 0.782 | 0.782 |
| field | blind | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 0.775 | 0.775 |
| field | blind | g701147c87ce2 | 1 | 0.0% | 0 | — | — | — | 0.775 | 0.775 |
| field | blind | gb1a428d9a32f | 1 | 0.0% | 0 | — | — | — | 0.775 | 0.775 |
| field | blind | gee55e316dbe8 | 1 | 0.0% | 0 | — | — | — | 0.775 | 0.775 |
| field | blind | g0743f591c41a | 1 | 0.0% | 0 | — | — | — | 0.775 | 0.775 |
| field | blind | g273209dee1b4 | 1 | 0.0% | 0 | — | — | — | 0.768 | 0.768 |
| field | blind | g42b433aa776e | 1 | 0.0% | 0 | — | — | — | 0.762 | 0.762 |
| field | blind | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 0.761 | 0.761 |
| field | blind | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 0.744 | 0.744 |
| field | blind | g6f638b127245 | 1 | 0.0% | 0 | — | — | — | 0.709 | 0.709 |
| field | blind | g1609c0d79fa8 | 1 | 0.0% | 0 | — | — | — | 0.707 | 0.707 |
| field | blind | gb0a1e38f4aaf | 1 | 0.0% | 0 | — | — | — | 0.675 | 0.675 |
| field | blind | gc8c37897a99c | 1 | 0.0% | 0 | — | — | — | 0.664 | 0.664 |
| field | blind | ge6ceae0c6d79 | 1 | 0.0% | 0 | — | — | — | 0.574 | 0.574 |
| field | blind | g5621b9e326d6 | 1 | 0.0% | 0 | — | — | — | 0.569 | 0.569 |
| field | blind | g5aba28f54a70 | 1 | 0.0% | 0 | — | — | — | 0.527 | 0.527 |
| field | blind | gc5f952720b08 | 1 | 0.0% | 0 | — | — | — | 0.162 | 0.162 |
| field | blind | g848ea671cbba | 1 | 0.0% | 0 | — | — | — | 0.002 | 0.002 |
| field | blind | g6ff9d738df55 | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | g886a029ec202 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | g1c2906cca55b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | g560ed03b8253 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | g5d127c1c78bb | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | g9a4ef19d9d57 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | gb3184ea7552b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | ge49935c438c3 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | gf3b46bc933e4 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | gdbbbed743d5d | 1 | 100.0% | 0 | — | — | — | 0.014 | 0.014 |
| field | hostile | ga56510d2f0e6 | 1 | 0.0% | 0 | — | — | — | 0.916 | 0.916 |
| field | hostile | g1a6a710cf863 | 1 | 0.0% | 0 | — | — | — | 0.895 | 0.895 |
| field | hostile | g2c7d1a956d17 | 1 | 0.0% | 0 | — | — | — | 0.895 | 0.895 |
| field | hostile | g7b1a903b3936 | 1 | 0.0% | 0 | — | — | — | 0.895 | 0.895 |
| field | hostile | gf921b666da2f | 3 | 0.0% | 0 | — | — | — | 0.841 | 0.517 |
| field | hostile | g841d15a36907 | 1 | 0.0% | 0 | — | — | — | 0.758 | 0.758 |
| field | hostile | gc9afee9f5535 | 4 | 0.0% | 1 | 3.00 | 100.0% | 100.0% | 0.736 | 0.538 |
| field | hostile | g7ce9b091f708 | 1 | 0.0% | 0 | — | — | — | 0.538 | 0.538 |
| field | hostile | g5bf3f7344152 | 1 | 0.0% | 0 | — | — | — | 0.448 | 0.448 |
| field | hostile | ge6037c9206bf | 1 | 0.0% | 0 | — | — | — | 0.448 | 0.448 |
| field | hostile | ge6fc274dfd91 | 1 | 0.0% | 0 | — | — | — | 0.448 | 0.448 |
| field | hostile | ga1802c568e3e | 1 | 0.0% | 0 | — | — | — | 0.364 | 0.364 |
| field | hostile | gef50993a7a1e | 1 | 0.0% | 0 | — | — | — | 0.364 | 0.364 |
| field | invasion | deadline_sniper | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | invasion | gc9afee9f5535 | 36 | 0.0% | 0 | — | — | — | 1.079 | 0.174 |
| field | invasion | rival_best | 7 | 0.0% | 0 | — | — | — | 1.017 | 0.083 |
| field | invasion | edge_refinance_portfolio | 7 | 0.0% | 0 | — | — | — | 0.970 | 0.031 |
| field | invasion | ours | 7 | 0.0% | 0 | — | — | — | 0.928 | 0.093 |
| field | invasion | gf921b666da2f | 7 | 0.0% | 0 | — | — | — | 0.770 | 0.009 |
| field | invasion | blind_sol | 8 | 0.0% | 0 | — | — | — | 0.741 | 0.155 |
| field | invasion | blind_astra | 7 | 0.0% | 0 | — | — | — | 0.628 | 0.151 |
| field | invasion | anti_auction_cap@manifest | 1 | 0.0% | 0 | — | — | — | 0.492 | 0.492 |
| field | invasion | blind_opus | 7 | 0.0% | 0 | — | — | — | 0.174 | 0.003 |
| field | invasion | idle | 1 | 0.0% | 0 | — | — | — | 0.028 | 0.028 |
| field | invasion | price_dumper | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | invasion | reference | 7 | 14.3% | 0 | — | — | — | 0.174 | 0.027 |
| field | invasion | gfd7f56c3fba2 | 1 | 100.0% | 0 | — | — | — | 0.015 | 0.015 |
| field | mixed | g417c8832a688 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g46c757c04086 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g78d66f9f7ba7 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | g88a289b27939 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | ged6cd36bc943 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | mixed | gf921b666da2f | 6 | 0.0% | 1 | 1.00 | 100.0% | 100.0% | 1.821 | 1.495 |
| field | mixed | g9e297a1a164a | 2 | 0.0% | 0 | — | — | — | 1.624 | 1.435 |
| field | mixed | ga2ec36eb998f | 1 | 0.0% | 0 | — | — | — | 1.574 | 1.574 |
| field | mixed | ge7fb2bb2473f | 1 | 0.0% | 0 | — | — | — | 1.532 | 1.532 |
| field | mixed | g5bf3f7344152 | 1 | 0.0% | 0 | — | — | — | 1.509 | 1.509 |
| field | mixed | ge6037c9206bf | 1 | 0.0% | 0 | — | — | — | 1.509 | 1.509 |
| field | mixed | ge6fc274dfd91 | 1 | 0.0% | 0 | — | — | — | 1.509 | 1.509 |
| field | mixed | gd7a3128c7441 | 2 | 0.0% | 0 | — | — | — | 1.493 | 1.169 |
| field | mixed | gafc5a0762582 | 3 | 0.0% | 1 | 1.00 | 100.0% | 100.0% | 1.416 | 0.975 |
| field | mixed | g813c947fd84b | 2 | 0.0% | 0 | — | — | — | 1.411 | 1.358 |
| field | mixed | g0ac21416d5c3 | 2 | 0.0% | 0 | — | — | — | 1.371 | 1.017 |
| field | mixed | g3b44c5736d98 | 1 | 0.0% | 0 | — | — | — | 1.364 | 1.364 |
| field | mixed | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 1.364 | 1.364 |
| field | mixed | g88891c978041 | 3 | 0.0% | 1 | 1.00 | 100.0% | 100.0% | 1.347 | 0.845 |
| field | mixed | g14ca00842ea9 | 3 | 0.0% | 1 | 1.00 | 100.0% | 100.0% | 1.330 | 0.676 |
| field | mixed | g7ce9b091f708 | 1 | 0.0% | 0 | — | — | — | 1.321 | 1.321 |
| field | mixed | g841d15a36907 | 1 | 0.0% | 0 | — | — | — | 1.321 | 1.321 |
| field | mixed | ga56510d2f0e6 | 1 | 0.0% | 0 | — | — | — | 1.306 | 1.306 |
| field | mixed | ga1802c568e3e | 1 | 0.0% | 0 | — | — | — | 1.296 | 1.296 |
| field | mixed | gee55e316dbe8 | 1 | 0.0% | 0 | — | — | — | 1.284 | 1.284 |
| field | mixed | g1a6a710cf863 | 1 | 0.0% | 0 | — | — | — | 1.275 | 1.275 |
| field | mixed | g2c7d1a956d17 | 1 | 0.0% | 0 | — | — | — | 1.275 | 1.275 |
| field | mixed | gc9afee9f5535 | 8 | 0.0% | 2 | 1.00 | 100.0% | 100.0% | 1.243 | 0.492 |
| field | mixed | g223432eee6af | 1 | 0.0% | 0 | — | — | — | 1.243 | 1.243 |
| field | mixed | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 1.243 | 1.243 |
| field | mixed | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 1.239 | 1.239 |
| field | mixed | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 1.225 | 1.225 |
| field | mixed | g42b433aa776e | 1 | 0.0% | 0 | — | — | — | 1.225 | 1.225 |
| field | mixed | g701147c87ce2 | 1 | 0.0% | 0 | — | — | — | 1.225 | 1.225 |
| field | mixed | gb1a428d9a32f | 1 | 0.0% | 0 | — | — | — | 1.225 | 1.225 |
| field | mixed | g273209dee1b4 | 1 | 0.0% | 0 | — | — | — | 1.146 | 1.146 |
| field | mixed | g294f7f881edb | 2 | 0.0% | 0 | — | — | — | 1.121 | 0.534 |
| field | mixed | gfd7f56c3fba2 | 2 | 0.0% | 0 | — | — | — | 1.113 | 1.034 |
| field | mixed | gef50993a7a1e | 7 | 0.0% | 0 | — | — | — | 1.055 | 0.464 |
| field | mixed | g7b1a903b3936 | 2 | 0.0% | 0 | — | — | — | 1.046 | 0.817 |
| field | mixed | g3c3535ab036d | 5 | 0.0% | 0 | — | — | — | 1.037 | 0.209 |
| field | mixed | g09771eaecfc9 | 5 | 0.0% | 0 | — | — | — | 1.027 | 0.484 |
| field | mixed | g97a1b70a0cd7 | 2 | 0.0% | 0 | — | — | — | 1.021 | 0.828 |
| field | mixed | g32d937445553 | 1 | 0.0% | 0 | — | — | — | 1.011 | 1.011 |
| field | mixed | g535e2e6237ed | 5 | 0.0% | 0 | — | — | — | 1.003 | 0.474 |
| field | mixed | g32895cd912eb | 5 | 0.0% | 0 | — | — | — | 0.972 | 0.390 |
| field | mixed | gbb6b6f3dc885 | 6 | 0.0% | 0 | — | — | — | 0.941 | 0.376 |
| field | mixed | g7d093358898e | 1 | 0.0% | 0 | — | — | — | 0.895 | 0.895 |
| field | mixed | g248b933ebac4 | 1 | 0.0% | 0 | — | — | — | 0.890 | 0.890 |
| field | mixed | gf2823114ddfc | 5 | 0.0% | 0 | — | — | — | 0.888 | 0.413 |
| field | mixed | g8b6d70546810 | 1 | 0.0% | 0 | — | — | — | 0.867 | 0.867 |
| field | mixed | g128b5bc9bdbf | 3 | 0.0% | 0 | — | — | — | 0.862 | 0.490 |
| field | mixed | g28ff0ac8eb05 | 1 | 0.0% | 0 | — | — | — | 0.853 | 0.853 |
| field | mixed | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 0.851 | 0.851 |
| field | mixed | g63b2c1344e3c | 1 | 0.0% | 0 | — | — | — | 0.848 | 0.848 |
| field | mixed | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 0.848 | 0.848 |
| field | mixed | g995ff1c6e8e3 | 1 | 0.0% | 0 | — | — | — | 0.848 | 0.848 |
| field | mixed | gecb16761f302 | 1 | 0.0% | 0 | — | — | — | 0.848 | 0.848 |
| field | mixed | g4e884445f747 | 1 | 0.0% | 0 | — | — | — | 0.847 | 0.847 |
| field | mixed | gb2a46e25557b | 1 | 0.0% | 0 | — | — | — | 0.845 | 0.845 |
| field | mixed | g8209b1aa0192 | 1 | 0.0% | 0 | — | — | — | 0.844 | 0.844 |
| field | mixed | g46b1c9f55125 | 1 | 0.0% | 0 | — | — | — | 0.838 | 0.838 |
| field | mixed | g5e8b6a337bef | 1 | 0.0% | 0 | — | — | — | 0.838 | 0.838 |
| field | mixed | g241800c2d306 | 1 | 0.0% | 0 | — | — | — | 0.835 | 0.835 |
| field | mixed | gb56104d001da | 2 | 0.0% | 0 | — | — | — | 0.835 | 0.688 |
| field | mixed | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 0.832 | 0.832 |
| field | mixed | ge8e0bdd2ab11 | 3 | 0.0% | 0 | — | — | — | 0.829 | 0.287 |
| field | mixed | g6d69f16fd163 | 1 | 0.0% | 0 | — | — | — | 0.828 | 0.828 |
| field | mixed | g655b74d37c8f | 1 | 0.0% | 0 | — | — | — | 0.826 | 0.826 |
| field | mixed | g0743f591c41a | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | g1268421dc304 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | g13925ddff1c4 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | g1dfae1397340 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | g28f4f8b0b2a0 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | g55f459033a05 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | g855fe045000f | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | g8615a2bf1353 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | gaf2ae663503b | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | gb11d613bac57 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | gc09137261211 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | ge01cb4e91d9c | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | gf481a4e5e1a8 | 1 | 0.0% | 0 | — | — | — | 0.823 | 0.823 |
| field | mixed | gde25b07693aa | 2 | 0.0% | 0 | — | — | — | 0.822 | 0.595 |
| field | mixed | g9c0906f7264f | 1 | 0.0% | 0 | — | — | — | 0.820 | 0.820 |
| field | mixed | g6c33b5a33e7f | 1 | 0.0% | 0 | — | — | — | 0.819 | 0.819 |
| field | mixed | g8145393b4a0b | 1 | 0.0% | 0 | — | — | — | 0.817 | 0.817 |
| field | mixed | gc101ef445d7b | 1 | 0.0% | 0 | — | — | — | 0.812 | 0.812 |
| field | mixed | gb7d7d223046d | 1 | 0.0% | 0 | — | — | — | 0.811 | 0.811 |
| field | mixed | g2b517deaf5e8 | 1 | 0.0% | 0 | — | — | — | 0.807 | 0.807 |
| field | mixed | g8731cbae3c4b | 1 | 0.0% | 0 | — | — | — | 0.804 | 0.804 |
| field | mixed | g756c6ba5d6df | 1 | 0.0% | 0 | — | — | — | 0.802 | 0.802 |
| field | mixed | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 0.799 | 0.799 |
| field | mixed | g1a40f9b7b2f8 | 1 | 0.0% | 0 | — | — | — | 0.797 | 0.797 |
| field | mixed | ge2e3aa627554 | 1 | 0.0% | 0 | — | — | — | 0.795 | 0.795 |
| field | mixed | g4f8532add8e4 | 1 | 0.0% | 0 | — | — | — | 0.793 | 0.793 |
| field | mixed | gb7094fb07bd6 | 1 | 0.0% | 0 | — | — | — | 0.792 | 0.792 |
| field | mixed | gc8c37897a99c | 1 | 0.0% | 0 | — | — | — | 0.791 | 0.791 |
| field | mixed | g0f9ca82cf9aa | 3 | 0.0% | 0 | — | — | — | 0.788 | 0.445 |
| field | mixed | ge59ced6d4e80 | 1 | 0.0% | 0 | — | — | — | 0.782 | 0.782 |
| field | mixed | gf4f350e020d3 | 1 | 0.0% | 0 | — | — | — | 0.782 | 0.782 |
| field | mixed | g6bb80bfa8395 | 1 | 0.0% | 0 | — | — | — | 0.769 | 0.769 |
| field | mixed | g0f66ab93cb13 | 1 | 0.0% | 0 | — | — | — | 0.767 | 0.767 |
| field | mixed | ge1f219cfb39e | 3 | 0.0% | 0 | — | — | — | 0.757 | 0.244 |
| field | mixed | gc5f952720b08 | 1 | 0.0% | 0 | — | — | — | 0.733 | 0.733 |
| field | mixed | g37f082f1abbf | 1 | 0.0% | 0 | — | — | — | 0.732 | 0.732 |
| field | mixed | g3d4b9ff7b65f | 1 | 0.0% | 0 | — | — | — | 0.723 | 0.723 |
| field | mixed | gfaec2491df3d | 1 | 0.0% | 0 | — | — | — | 0.723 | 0.723 |
| field | mixed | gdcac4ea9858d | 5 | 0.0% | 0 | — | — | — | 0.697 | 0.372 |
| field | mixed | gab53bdf37914 | 2 | 0.0% | 0 | — | — | — | 0.691 | 0.540 |
| field | mixed | g6f0a05a073f2 | 4 | 0.0% | 0 | — | — | — | 0.657 | 0.087 |
| field | mixed | ge49935c438c3 | 2 | 0.0% | 0 | — | — | — | 0.644 | 0.000 |
| field | mixed | g66b9fe62698c | 2 | 0.0% | 0 | — | — | — | 0.641 | 0.508 |
| field | mixed | g1609c0d79fa8 | 1 | 0.0% | 0 | — | — | — | 0.618 | 0.618 |
| field | mixed | g560ed03b8253 | 2 | 0.0% | 0 | — | — | — | 0.584 | 0.000 |
| field | mixed | gb0a1e38f4aaf | 1 | 0.0% | 0 | — | — | — | 0.527 | 0.527 |
| field | mixed | g5aba28f54a70 | 1 | 0.0% | 0 | — | — | — | 0.521 | 0.521 |
| field | mixed | g9a4ef19d9d57 | 2 | 0.0% | 0 | — | — | — | 0.498 | 0.000 |
| field | mixed | g6f638b127245 | 1 | 0.0% | 0 | — | — | — | 0.471 | 0.471 |
| field | mixed | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 0.402 | 0.402 |
| field | mixed | g5d127c1c78bb | 2 | 0.0% | 0 | — | — | — | 0.367 | 0.000 |
| field | mixed | g3c2cb295fb87 | 1 | 0.0% | 0 | — | — | — | 0.345 | 0.345 |
| field | mixed | gb3184ea7552b | 2 | 0.0% | 0 | — | — | — | 0.321 | 0.000 |
| field | mixed | gf3b46bc933e4 | 2 | 0.0% | 0 | — | — | — | 0.318 | 0.000 |
| field | mixed | g7e002d7fddb0 | 2 | 0.0% | 0 | — | — | — | 0.307 | 0.000 |
| field | mixed | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 0.304 | 0.304 |
| field | mixed | ge6ceae0c6d79 | 1 | 0.0% | 0 | — | — | — | 0.174 | 0.174 |
| field | mixed | g6ff9d738df55 | 2 | 0.0% | 0 | — | — | — | 0.011 | 0.000 |
| field | mixed | g848ea671cbba | 1 | 0.0% | 0 | — | — | — | 0.005 | 0.005 |
| field | mixed | g5621b9e326d6 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | mixed | g886a029ec202 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | mixed | g1c2906cca55b | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | mixed | gdbbbed743d5d | 1 | 100.0% | 0 | — | — | — | 0.022 | 0.022 |
| field | population | rival_best | 1 | 0.0% | 0 | — | — | — | 1.001 | 1.001 |
| field | population | blind_astra | 3 | 0.0% | 1 | 7.00 | 0.0% | 100.0% | 0.502 | 0.274 |
| field | population | blind_sol | 3 | 0.0% | 1 | 8.00 | 0.0% | 0.0% | 0.475 | 0.246 |
| field | population | gc9afee9f5535 | 3 | 0.0% | 1 | 9.00 | 0.0% | 0.0% | 0.357 | 0.250 |
| field | population | ours | 3 | 0.0% | 1 | 9.00 | 0.0% | 0.0% | 0.357 | 0.250 |
| field | population | blind_opus | 3 | 0.0% | 1 | 19.00 | 0.0% | 0.0% | 0.143 | 0.126 |
| field | population | reference | 3 | 0.0% | 1 | 20.00 | 0.0% | 0.0% | 0.030 | 0.016 |
| field | population | gf921b666da2f | 3 | 33.3% | 1 | 20.00 | 0.0% | 0.0% | 0.473 | 0.040 |
| field | pressure | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0743f591c41a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g09771eaecfc9 | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0f66ab93cb13 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0f9ca82cf9aa | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g1268421dc304 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g128b5bc9bdbf | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g13925ddff1c4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g14ca00842ea9 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g1a6a710cf863 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g241800c2d306 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g273209dee1b4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g28f4f8b0b2a0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g2b517deaf5e8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g2c7d1a956d17 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g32895cd912eb | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g3c2cb295fb87 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g3c3535ab036d | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g3d4b9ff7b65f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g417c8832a688 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g42b433aa776e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g46b1c9f55125 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g46c757c04086 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g4e884445f747 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g4f8532add8e4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g535e2e6237ed | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g55f459033a05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g5aba28f54a70 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g5bf3f7344152 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g63b2c1344e3c | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g655b74d37c8f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g6c33b5a33e7f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g6d69f16fd163 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g6f0a05a073f2 | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g6f638b127245 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g78d66f9f7ba7 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g7b1a903b3936 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g7ce9b091f708 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g841d15a36907 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g855fe045000f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g8615a2bf1353 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g8731cbae3c4b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g886a029ec202 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g88891c978041 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g88a289b27939 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g8b6d70546810 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g995ff1c6e8e3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ga1802c568e3e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ga2ec36eb998f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ga56510d2f0e6 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gaf2ae663503b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gafc5a0762582 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gb1a428d9a32f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gb2a46e25557b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gb7d7d223046d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gbb6b6f3dc885 | 4 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gc09137261211 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gc8c37897a99c | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gdcac4ea9858d | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge01cb4e91d9c | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge1f219cfb39e | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge2e3aa627554 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge6037c9206bf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge6ceae0c6d79 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge6fc274dfd91 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge7fb2bb2473f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge8e0bdd2ab11 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ged6cd36bc943 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gef50993a7a1e | 6 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gf2823114ddfc | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | rival_best | 9 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ours | 9 | 0.0% | 0 | — | — | — | 1.970 | 1.813 |
| field | pressure | g6ff9d738df55 | 1 | 0.0% | 0 | — | — | — | 1.944 | 1.944 |
| field | pressure | blind_astra | 10 | 0.0% | 0 | — | — | — | 1.830 | 1.126 |
| field | pressure | gc9afee9f5535 | 27 | 0.0% | 0 | — | — | — | 1.819 | 0.615 |
| field | pressure | edge_refinance_portfolio | 9 | 0.0% | 0 | — | — | — | 1.768 | 0.796 |
| field | pressure | blind_sol | 9 | 0.0% | 0 | — | — | — | 1.699 | 0.517 |
| field | pressure | gf921b666da2f | 13 | 0.0% | 0 | — | — | — | 1.682 | 0.589 |
| field | pressure | g0ac21416d5c3 | 2 | 0.0% | 0 | — | — | — | 1.428 | 0.856 |
| field | pressure | gfd7f56c3fba2 | 2 | 0.0% | 0 | — | — | — | 1.417 | 0.835 |
| field | pressure | gde25b07693aa | 2 | 0.0% | 0 | — | — | — | 1.342 | 0.684 |
| field | pressure | g9e297a1a164a | 2 | 0.0% | 0 | — | — | — | 1.290 | 0.580 |
| field | pressure | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 1.277 | 1.277 |
| field | pressure | gd7a3128c7441 | 2 | 0.0% | 0 | — | — | — | 1.128 | 0.255 |
| field | pressure | gb56104d001da | 2 | 0.0% | 0 | — | — | — | 1.127 | 0.254 |
| field | pressure | blind_opus | 9 | 0.0% | 0 | — | — | — | 1.117 | 0.017 |
| field | pressure | g97a1b70a0cd7 | 2 | 0.0% | 0 | — | — | — | 1.112 | 0.224 |
| field | pressure | g66b9fe62698c | 2 | 0.0% | 0 | — | — | — | 1.102 | 0.204 |
| field | pressure | g813c947fd84b | 2 | 0.0% | 0 | — | — | — | 1.086 | 0.704 |
| field | pressure | gab53bdf37914 | 2 | 0.0% | 0 | — | — | — | 1.064 | 0.128 |
| field | pressure | gee55e316dbe8 | 1 | 0.0% | 0 | — | — | — | 1.040 | 1.040 |
| field | pressure | g7e002d7fddb0 | 2 | 0.0% | 0 | — | — | — | 0.693 | 0.460 |
| field | pressure | g5621b9e326d6 | 1 | 0.0% | 0 | — | — | — | 0.349 | 0.349 |
| field | pressure | g1dfae1397340 | 1 | 0.0% | 0 | — | — | — | 0.337 | 0.337 |
| field | pressure | g294f7f881edb | 2 | 0.0% | 0 | — | — | — | 0.314 | 0.274 |
| field | pressure | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| field | pressure | g3b44c5736d98 | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| field | pressure | g5e8b6a337bef | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| field | pressure | g7d093358898e | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| field | pressure | g8145393b4a0b | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| field | pressure | gb11d613bac57 | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| field | pressure | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| field | pressure | gc5f952720b08 | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| field | pressure | gf481a4e5e1a8 | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| field | pressure | g28ff0ac8eb05 | 1 | 0.0% | 0 | — | — | — | 0.292 | 0.292 |
| field | pressure | g248b933ebac4 | 1 | 0.0% | 0 | — | — | — | 0.282 | 0.282 |
| field | pressure | g37f082f1abbf | 1 | 0.0% | 0 | — | — | — | 0.282 | 0.282 |
| field | pressure | ge59ced6d4e80 | 1 | 0.0% | 0 | — | — | — | 0.282 | 0.282 |
| field | pressure | g848ea671cbba | 1 | 0.0% | 0 | — | — | — | 0.003 | 0.003 |
| field | pressure | reference | 9 | 33.3% | 0 | — | — | — | 0.761 | 0.021 |
| field | weak | g88891c978041 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | ge7fb2bb2473f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g97a1b70a0cd7 | 2 | 0.0% | 0 | — | — | — | 1.859 | 1.718 |
| field | weak | g14ca00842ea9 | 2 | 0.0% | 0 | — | — | — | 1.805 | 1.610 |
| field | weak | gf921b666da2f | 5 | 0.0% | 1 | 1.00 | 100.0% | 100.0% | 1.790 | 1.089 |
| field | weak | gafc5a0762582 | 2 | 0.0% | 0 | — | — | — | 1.775 | 1.550 |
| field | weak | g78d66f9f7ba7 | 1 | 0.0% | 0 | — | — | — | 1.732 | 1.732 |
| field | weak | ged6cd36bc943 | 1 | 0.0% | 0 | — | — | — | 1.732 | 1.732 |
| field | weak | gc9afee9f5535 | 5 | 0.0% | 1 | 1.00 | 100.0% | 100.0% | 1.527 | 0.919 |
| field | weak | gde25b07693aa | 2 | 0.0% | 0 | — | — | — | 1.479 | 0.957 |
| field | weak | g3c3535ab036d | 2 | 0.0% | 0 | — | — | — | 1.443 | 1.297 |
| field | weak | g128b5bc9bdbf | 2 | 0.0% | 0 | — | — | — | 1.442 | 1.305 |
| field | weak | gef50993a7a1e | 2 | 0.0% | 0 | — | — | — | 1.442 | 1.305 |
| field | weak | g09771eaecfc9 | 2 | 0.0% | 0 | — | — | — | 1.388 | 1.294 |
| field | weak | ge8e0bdd2ab11 | 2 | 0.0% | 0 | — | — | — | 1.341 | 1.303 |
| field | weak | g0f9ca82cf9aa | 2 | 0.0% | 0 | — | — | — | 1.293 | 1.239 |
| field | weak | ge1f219cfb39e | 2 | 0.0% | 0 | — | — | — | 1.283 | 1.232 |
| field | weak | gf2823114ddfc | 2 | 0.0% | 0 | — | — | — | 1.243 | 1.134 |
| field | weak | g32895cd912eb | 2 | 0.0% | 0 | — | — | — | 1.219 | 1.152 |
| field | weak | g9a4ef19d9d57 | 1 | 0.0% | 0 | — | — | — | 1.217 | 1.217 |
| field | weak | gfd7f56c3fba2 | 2 | 0.0% | 0 | — | — | — | 1.196 | 0.393 |
| field | weak | g535e2e6237ed | 2 | 0.0% | 0 | — | — | — | 1.194 | 1.033 |
| field | weak | gbb6b6f3dc885 | 2 | 0.0% | 0 | — | — | — | 1.171 | 1.073 |
| field | weak | gab53bdf37914 | 2 | 0.0% | 0 | — | — | — | 1.000 | 0.000 |
| field | weak | g0ac21416d5c3 | 1 | 0.0% | 0 | — | — | — | 0.956 | 0.956 |
| field | weak | gdcac4ea9858d | 2 | 0.0% | 0 | — | — | — | 0.922 | 0.789 |
| field | weak | gd7a3128c7441 | 1 | 0.0% | 0 | — | — | — | 0.676 | 0.676 |
| field | weak | g66b9fe62698c | 2 | 0.0% | 0 | — | — | — | 0.675 | 0.499 |
| field | weak | g6f0a05a073f2 | 1 | 0.0% | 0 | — | — | — | 0.650 | 0.650 |
| field | weak | g813c947fd84b | 2 | 0.0% | 0 | — | — | — | 0.644 | 0.496 |
| field | weak | g9e297a1a164a | 1 | 0.0% | 0 | — | — | — | 0.596 | 0.596 |
| field | weak | gb56104d001da | 1 | 0.0% | 0 | — | — | — | 0.549 | 0.549 |
| field | weak | g294f7f881edb | 2 | 0.0% | 0 | — | — | — | 0.430 | 0.368 |
| field | weak | g7e002d7fddb0 | 2 | 0.0% | 0 | — | — | — | 0.240 | 0.000 |
| field | weak | g6ff9d738df55 | 1 | 0.0% | 0 | — | — | — | 0.026 | 0.026 |
| field | weak | g1c2906cca55b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | weak | g560ed03b8253 | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | weak | g5d127c1c78bb | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | weak | gb3184ea7552b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | weak | ge49935c438c3 | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | weak | gf3b46bc933e4 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | robustness | blind_astra | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | gf921b666da2f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | ours | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 1.277 | 1.277 |
| shape | robustness | gc9afee9f5535 | 4 | 0.0% | 0 | — | — | — | 1.196 | 0.293 |
| shape | robustness | gee55e316dbe8 | 1 | 0.0% | 0 | — | — | — | 1.040 | 1.040 |
| shape | robustness | gafc5a0762582 | 1 | 0.0% | 0 | — | — | — | 0.975 | 0.975 |
| shape | robustness | g88891c978041 | 1 | 0.0% | 0 | — | — | — | 0.845 | 0.845 |
| shape | robustness | g535e2e6237ed | 3 | 0.0% | 0 | — | — | — | 0.754 | 0.474 |
| shape | robustness | g5d127c1c78bb | 1 | 0.0% | 0 | — | — | — | 0.735 | 0.735 |
| shape | robustness | gf2823114ddfc | 3 | 0.0% | 0 | — | — | — | 0.713 | 0.413 |
| shape | robustness | g14ca00842ea9 | 1 | 0.0% | 0 | — | — | — | 0.676 | 0.676 |
| shape | robustness | gb3184ea7552b | 1 | 0.0% | 0 | — | — | — | 0.641 | 0.641 |
| shape | robustness | gf3b46bc933e4 | 1 | 0.0% | 0 | — | — | — | 0.636 | 0.636 |
| shape | robustness | gdcac4ea9858d | 3 | 0.0% | 0 | — | — | — | 0.633 | 0.372 |
| shape | robustness | gbb6b6f3dc885 | 3 | 0.0% | 0 | — | — | — | 0.603 | 0.376 |
| shape | robustness | gef50993a7a1e | 3 | 0.0% | 0 | — | — | — | 0.580 | 0.464 |
| shape | robustness | g09771eaecfc9 | 3 | 0.0% | 0 | — | — | — | 0.577 | 0.484 |
| shape | robustness | g32895cd912eb | 3 | 0.0% | 0 | — | — | — | 0.542 | 0.390 |
| shape | robustness | g3c3535ab036d | 3 | 0.0% | 0 | — | — | — | 0.540 | 0.209 |
| shape | robustness | g128b5bc9bdbf | 2 | 0.0% | 0 | — | — | — | 0.534 | 0.490 |
| shape | robustness | g0f9ca82cf9aa | 2 | 0.0% | 0 | — | — | — | 0.490 | 0.445 |
| shape | robustness | ge1f219cfb39e | 2 | 0.0% | 0 | — | — | — | 0.380 | 0.244 |
| shape | robustness | ge8e0bdd2ab11 | 2 | 0.0% | 0 | — | — | — | 0.378 | 0.287 |
| shape | robustness | g3c2cb295fb87 | 1 | 0.0% | 0 | — | — | — | 0.345 | 0.345 |
| shape | robustness | g1dfae1397340 | 1 | 0.0% | 0 | — | — | — | 0.337 | 0.337 |
| shape | robustness | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| shape | robustness | g3b44c5736d98 | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| shape | robustness | g5e8b6a337bef | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| shape | robustness | g7d093358898e | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| shape | robustness | g8145393b4a0b | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| shape | robustness | gb11d613bac57 | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| shape | robustness | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| shape | robustness | gc5f952720b08 | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| shape | robustness | gf481a4e5e1a8 | 1 | 0.0% | 0 | — | — | — | 0.293 | 0.293 |
| shape | robustness | g28ff0ac8eb05 | 1 | 0.0% | 0 | — | — | — | 0.292 | 0.292 |
| shape | robustness | g248b933ebac4 | 1 | 0.0% | 0 | — | — | — | 0.282 | 0.282 |
| shape | robustness | g37f082f1abbf | 1 | 0.0% | 0 | — | — | — | 0.282 | 0.282 |
| shape | robustness | ge59ced6d4e80 | 1 | 0.0% | 0 | — | — | — | 0.282 | 0.282 |
| shape | robustness | g6f0a05a073f2 | 3 | 0.0% | 0 | — | — | — | 0.259 | 0.087 |
| shape | robustness | g6ff9d738df55 | 2 | 0.0% | 0 | — | — | — | 0.011 | 0.000 |
| shape | robustness | g1c2906cca55b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | robustness | g560ed03b8253 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | robustness | g9a4ef19d9d57 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | robustness | ge49935c438c3 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | sunday | deadline_sniper | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g88a289b27939 | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g417c8832a688 | 3 | 0.0% | 0 | — | — | — | 1.955 | 1.865 |
| shape | sunday | ged6cd36bc943 | 4 | 0.0% | 0 | — | — | — | 1.933 | 1.732 |
| shape | sunday | g78d66f9f7ba7 | 3 | 0.0% | 0 | — | — | — | 1.911 | 1.732 |
| shape | sunday | g88891c978041 | 6 | 0.0% | 0 | — | — | — | 1.866 | 1.195 |
| shape | sunday | ga2ec36eb998f | 3 | 0.0% | 0 | — | — | — | 1.858 | 1.574 |
| shape | sunday | ge7fb2bb2473f | 3 | 0.0% | 0 | — | — | — | 1.844 | 1.532 |
| shape | sunday | g14ca00842ea9 | 6 | 0.0% | 0 | — | — | — | 1.821 | 1.315 |
| shape | sunday | gafc5a0762582 | 7 | 0.0% | 0 | — | — | — | 1.816 | 1.274 |
| shape | sunday | g46c757c04086 | 3 | 0.0% | 0 | — | — | — | 1.732 | 1.197 |
| shape | sunday | g3c2cb295fb87 | 2 | 0.0% | 0 | — | — | — | 1.648 | 1.295 |
| shape | sunday | ga56510d2f0e6 | 5 | 0.0% | 0 | — | — | — | 1.644 | 0.916 |
| shape | sunday | g195c42c9be8a | 2 | 0.0% | 0 | — | — | — | 1.619 | 1.239 |
| shape | sunday | ge8e0bdd2ab11 | 8 | 0.0% | 0 | — | — | — | 1.600 | 1.303 |
| shape | sunday | g535e2e6237ed | 12 | 0.0% | 0 | — | — | — | 1.588 | 0.979 |
| shape | sunday | g7ce9b091f708 | 5 | 0.0% | 0 | — | — | — | 1.571 | 0.538 |
| shape | sunday | g1a6a710cf863 | 4 | 0.0% | 0 | — | — | — | 1.543 | 0.895 |
| shape | sunday | g2c7d1a956d17 | 4 | 0.0% | 0 | — | — | — | 1.543 | 0.895 |
| shape | sunday | rival_best | 17 | 0.0% | 0 | — | — | — | 1.536 | 0.386 |
| shape | sunday | g09771eaecfc9 | 12 | 0.0% | 0 | — | — | — | 1.530 | 1.073 |
| shape | sunday | g3c3535ab036d | 12 | 0.0% | 0 | — | — | — | 1.526 | 1.051 |
| shape | sunday | g725bba589bb3 | 3 | 0.0% | 0 | — | — | — | 1.524 | 1.207 |
| shape | sunday | gf2823114ddfc | 12 | 0.0% | 0 | — | — | — | 1.520 | 1.134 |
| shape | sunday | g841d15a36907 | 4 | 0.0% | 0 | — | — | — | 1.520 | 0.758 |
| shape | sunday | gef50993a7a1e | 20 | 0.0% | 0 | — | — | — | 1.481 | 0.834 |
| shape | sunday | g128b5bc9bdbf | 8 | 0.0% | 0 | — | — | — | 1.465 | 1.037 |
| shape | sunday | g7b1a903b3936 | 7 | 0.0% | 0 | — | — | — | 1.452 | 0.817 |
| shape | sunday | g5bf3f7344152 | 4 | 0.0% | 0 | — | — | — | 1.446 | 0.448 |
| shape | sunday | ge6037c9206bf | 4 | 0.0% | 0 | — | — | — | 1.446 | 0.448 |
| shape | sunday | ge6fc274dfd91 | 4 | 0.0% | 0 | — | — | — | 1.446 | 0.448 |
| shape | sunday | g32895cd912eb | 12 | 0.0% | 0 | — | — | — | 1.446 | 1.052 |
| shape | sunday | g0f9ca82cf9aa | 8 | 0.0% | 0 | — | — | — | 1.434 | 1.008 |
| shape | sunday | edge_refinance_portfolio | 16 | 0.0% | 0 | — | — | — | 1.419 | 0.170 |
| shape | sunday | ga1802c568e3e | 4 | 0.0% | 0 | — | — | — | 1.415 | 0.364 |
| shape | sunday | g6c33b5a33e7f | 3 | 0.0% | 0 | — | — | — | 1.414 | 0.819 |
| shape | sunday | gbb6b6f3dc885 | 15 | 0.0% | 0 | — | — | — | 1.362 | 0.809 |
| shape | sunday | ga20732c127df | 3 | 0.0% | 0 | — | — | — | 1.355 | 0.823 |
| shape | sunday | g0605fe721f1a | 3 | 0.0% | 0 | — | — | — | 1.333 | 0.775 |
| shape | sunday | gb1a428d9a32f | 3 | 0.0% | 0 | — | — | — | 1.333 | 0.775 |
| shape | sunday | ge1f219cfb39e | 8 | 0.0% | 0 | — | — | — | 1.333 | 0.757 |
| shape | sunday | g97a1b70a0cd7 | 6 | 0.0% | 0 | — | — | — | 1.331 | 0.224 |
| shape | sunday | g42b433aa776e | 3 | 0.0% | 0 | — | — | — | 1.329 | 0.762 |
| shape | sunday | gc9afee9f5535 | 86 | 0.0% | 5 | 3.00 | 80.0% | 80.0% | 1.327 | 0.391 |
| shape | sunday | g5ef9181c5bc0 | 3 | 0.0% | 0 | — | — | — | 1.325 | 0.851 |
| shape | sunday | g6f0a05a073f2 | 9 | 0.0% | 0 | — | — | — | 1.322 | 0.336 |
| shape | sunday | g63b2c1344e3c | 3 | 0.0% | 0 | — | — | — | 1.322 | 0.848 |
| shape | sunday | g46b1c9f55125 | 3 | 0.0% | 0 | — | — | — | 1.317 | 0.838 |
| shape | sunday | g6d69f16fd163 | 3 | 0.0% | 0 | — | — | — | 1.314 | 0.828 |
| shape | sunday | g28f4f8b0b2a0 | 3 | 0.0% | 0 | — | — | — | 1.312 | 0.823 |
| shape | sunday | g0a1493e4d657 | 3 | 0.0% | 0 | — | — | — | 1.312 | 0.823 |
| shape | sunday | g1268421dc304 | 3 | 0.0% | 0 | — | — | — | 1.312 | 0.823 |
| shape | sunday | g13925ddff1c4 | 3 | 0.0% | 0 | — | — | — | 1.312 | 0.823 |
| shape | sunday | g3e7b98b2bec4 | 3 | 0.0% | 0 | — | — | — | 1.312 | 0.823 |
| shape | sunday | g55f459033a05 | 3 | 0.0% | 0 | — | — | — | 1.312 | 0.823 |
| shape | sunday | g855fe045000f | 3 | 0.0% | 0 | — | — | — | 1.312 | 0.823 |
| shape | sunday | g8615a2bf1353 | 3 | 0.0% | 0 | — | — | — | 1.312 | 0.823 |
| shape | sunday | gaf2ae663503b | 3 | 0.0% | 0 | — | — | — | 1.312 | 0.823 |
| shape | sunday | gc09137261211 | 3 | 0.0% | 0 | — | — | — | 1.312 | 0.823 |
| shape | sunday | ge01cb4e91d9c | 3 | 0.0% | 0 | — | — | — | 1.312 | 0.823 |
| shape | sunday | g655b74d37c8f | 3 | 0.0% | 0 | — | — | — | 1.309 | 0.826 |
| shape | sunday | gb7d7d223046d | 3 | 0.0% | 0 | — | — | — | 1.308 | 0.811 |
| shape | sunday | g273209dee1b4 | 3 | 0.0% | 0 | — | — | — | 1.305 | 0.768 |
| shape | sunday | gb2a46e25557b | 3 | 0.0% | 0 | — | — | — | 1.301 | 0.845 |
| shape | sunday | g8731cbae3c4b | 3 | 0.0% | 0 | — | — | — | 1.301 | 0.804 |
| shape | sunday | g241800c2d306 | 3 | 0.0% | 0 | — | — | — | 1.299 | 0.835 |
| shape | sunday | ours | 18 | 0.0% | 1 | 9.00 | 0.0% | 0.0% | 1.294 | 0.162 |
| shape | sunday | ge2e3aa627554 | 3 | 0.0% | 0 | — | — | — | 1.294 | 0.795 |
| shape | sunday | g4f8532add8e4 | 3 | 0.0% | 0 | — | — | — | 1.292 | 0.793 |
| shape | sunday | g8b6d70546810 | 3 | 0.0% | 0 | — | — | — | 1.290 | 0.867 |
| shape | sunday | g9e297a1a164a | 6 | 0.0% | 0 | — | — | — | 1.290 | 0.580 |
| shape | sunday | g3b44c5736d98 | 2 | 0.0% | 0 | — | — | — | 1.286 | 1.207 |
| shape | sunday | g995ff1c6e8e3 | 3 | 0.0% | 0 | — | — | — | 1.284 | 0.848 |
| shape | sunday | g03ab7fe2cb7b | 3 | 0.0% | 0 | — | — | — | 1.284 | 0.848 |
| shape | sunday | g4e884445f747 | 3 | 0.0% | 0 | — | — | — | 1.282 | 0.847 |
| shape | sunday | g0db4229948d3 | 3 | 0.0% | 0 | — | — | — | 1.276 | 0.799 |
| shape | sunday | gbdf8911661ac | 3 | 0.0% | 0 | — | — | — | 1.271 | 0.823 |
| shape | sunday | g0ac21416d5c3 | 6 | 0.0% | 0 | — | — | — | 1.269 | 0.856 |
| shape | sunday | g45450ebd25e1 | 3 | 0.0% | 0 | — | — | — | 1.257 | 0.832 |
| shape | sunday | gdcac4ea9858d | 12 | 0.0% | 0 | — | — | — | 1.231 | 0.503 |
| shape | sunday | g0f66ab93cb13 | 3 | 0.0% | 0 | — | — | — | 1.223 | 0.767 |
| shape | sunday | g3d4b9ff7b65f | 3 | 0.0% | 0 | — | — | — | 1.215 | 0.723 |
| shape | sunday | gde25b07693aa | 6 | 0.0% | 0 | — | — | — | 1.214 | 0.595 |
| shape | sunday | g0743f591c41a | 3 | 0.0% | 0 | — | — | — | 1.199 | 0.775 |
| shape | sunday | g2b517deaf5e8 | 3 | 0.0% | 0 | — | — | — | 1.196 | 0.782 |
| shape | sunday | blind_astra | 19 | 0.0% | 1 | 7.00 | 0.0% | 100.0% | 1.169 | 0.243 |
| shape | sunday | gc8c37897a99c | 3 | 0.0% | 0 | — | — | — | 1.152 | 0.664 |
| shape | sunday | gd7a3128c7441 | 6 | 0.0% | 0 | — | — | — | 1.149 | 0.255 |
| shape | sunday | blind_sol | 20 | 0.0% | 1 | 8.00 | 0.0% | 0.0% | 1.132 | 0.246 |
| shape | sunday | g1dfae1397340 | 2 | 0.0% | 0 | — | — | — | 1.121 | 0.823 |
| shape | sunday | g6f638b127245 | 3 | 0.0% | 0 | — | — | — | 1.060 | 0.471 |
| shape | sunday | g06265f428fd6 | 3 | 0.0% | 0 | — | — | — | 1.049 | 0.402 |
| shape | sunday | g813c947fd84b | 6 | 0.0% | 0 | — | — | — | 1.047 | 0.496 |
| shape | sunday | gee55e316dbe8 | 2 | 0.0% | 0 | — | — | — | 1.029 | 0.775 |
| shape | sunday | g99a47c960b35 | 3 | 0.0% | 0 | — | — | — | 1.022 | 0.304 |
| shape | sunday | g223432eee6af | 2 | 0.0% | 0 | — | — | — | 1.019 | 0.794 |
| shape | sunday | g5aba28f54a70 | 3 | 0.0% | 0 | — | — | — | 1.016 | 0.521 |
| shape | sunday | g7d093358898e | 2 | 0.0% | 0 | — | — | — | 1.004 | 0.895 |
| shape | sunday | g701147c87ce2 | 2 | 0.0% | 0 | — | — | — | 1.000 | 0.775 |
| shape | sunday | g8209b1aa0192 | 2 | 0.0% | 0 | — | — | — | 0.986 | 0.844 |
| shape | sunday | g28ff0ac8eb05 | 2 | 0.0% | 0 | — | — | — | 0.983 | 0.853 |
| shape | sunday | g8145393b4a0b | 2 | 0.0% | 0 | — | — | — | 0.983 | 0.817 |
| shape | sunday | g5e8b6a337bef | 2 | 0.0% | 0 | — | — | — | 0.976 | 0.838 |
| shape | sunday | g2d86f72b5baf | 2 | 0.0% | 0 | — | — | — | 0.968 | 0.823 |
| shape | sunday | gb11d613bac57 | 2 | 0.0% | 0 | — | — | — | 0.968 | 0.823 |
| shape | sunday | gb731838f6d70 | 2 | 0.0% | 0 | — | — | — | 0.968 | 0.823 |
| shape | sunday | gf481a4e5e1a8 | 2 | 0.0% | 0 | — | — | — | 0.968 | 0.823 |
| shape | sunday | g9c0906f7264f | 2 | 0.0% | 0 | — | — | — | 0.962 | 0.820 |
| shape | sunday | gc101ef445d7b | 2 | 0.0% | 0 | — | — | — | 0.954 | 0.812 |
| shape | sunday | g248b933ebac4 | 2 | 0.0% | 0 | — | — | — | 0.947 | 0.890 |
| shape | sunday | g32d937445553 | 2 | 0.0% | 0 | — | — | — | 0.946 | 0.880 |
| shape | sunday | g756c6ba5d6df | 2 | 0.0% | 0 | — | — | — | 0.937 | 0.802 |
| shape | sunday | gecb16761f302 | 2 | 0.0% | 0 | — | — | — | 0.926 | 0.848 |
| shape | sunday | gb56104d001da | 6 | 0.0% | 0 | — | — | — | 0.921 | 0.254 |
| shape | sunday | gab53bdf37914 | 6 | 0.0% | 0 | — | — | — | 0.918 | 0.000 |
| shape | sunday | ge6ceae0c6d79 | 3 | 0.0% | 0 | — | — | — | 0.916 | 0.174 |
| shape | sunday | g1a40f9b7b2f8 | 2 | 0.0% | 0 | — | — | — | 0.896 | 0.797 |
| shape | sunday | ge59ced6d4e80 | 2 | 0.0% | 0 | — | — | — | 0.893 | 0.782 |
| shape | sunday | gf4f350e020d3 | 2 | 0.0% | 0 | — | — | — | 0.893 | 0.782 |
| shape | sunday | g6bb80bfa8395 | 2 | 0.0% | 0 | — | — | — | 0.891 | 0.769 |
| shape | sunday | gfaec2491df3d | 2 | 0.0% | 0 | — | — | — | 0.888 | 0.723 |
| shape | sunday | gb7094fb07bd6 | 2 | 0.0% | 0 | — | — | — | 0.882 | 0.792 |
| shape | sunday | g37f082f1abbf | 2 | 0.0% | 0 | — | — | — | 0.868 | 0.732 |
| shape | sunday | g66b9fe62698c | 6 | 0.0% | 0 | — | — | — | 0.806 | 0.204 |
| shape | sunday | g9a4ef19d9d57 | 3 | 0.0% | 0 | — | — | — | 0.738 | 0.000 |
| shape | sunday | g886a029ec202 | 3 | 0.0% | 0 | — | — | — | 0.667 | 0.000 |
| shape | sunday | g1609c0d79fa8 | 2 | 0.0% | 0 | — | — | — | 0.662 | 0.618 |
| shape | sunday | g294f7f881edb | 6 | 0.0% | 0 | — | — | — | 0.622 | 0.274 |
| shape | sunday | blind_opus | 19 | 0.0% | 1 | 19.00 | 0.0% | 0.0% | 0.616 | 0.017 |
| shape | sunday | gb0a1e38f4aaf | 2 | 0.0% | 0 | — | — | — | 0.601 | 0.527 |
| shape | sunday | g6ff9d738df55 | 4 | 0.0% | 0 | — | — | — | 0.493 | 0.000 |
| shape | sunday | anti_auction_cap@manifest | 1 | 0.0% | 0 | — | — | — | 0.492 | 0.492 |
| shape | sunday | gc5f952720b08 | 2 | 0.0% | 0 | — | — | — | 0.447 | 0.162 |
| shape | sunday | g7e002d7fddb0 | 6 | 0.0% | 0 | — | — | — | 0.413 | 0.000 |
| shape | sunday | ge49935c438c3 | 4 | 0.0% | 0 | — | — | — | 0.322 | 0.000 |
| shape | sunday | g5621b9e326d6 | 3 | 0.0% | 0 | — | — | — | 0.306 | 0.000 |
| shape | sunday | g560ed03b8253 | 4 | 0.0% | 0 | — | — | — | 0.292 | 0.000 |
| shape | sunday | idle | 1 | 0.0% | 0 | — | — | — | 0.028 | 0.028 |
| shape | sunday | g848ea671cbba | 3 | 0.0% | 0 | — | — | — | 0.004 | 0.002 |
| shape | sunday | price_dumper | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | sunday | g1c2906cca55b | 3 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | sunday | g5d127c1c78bb | 4 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | sunday | gb3184ea7552b | 3 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | sunday | gf3b46bc933e4 | 3 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | sunday | gf921b666da2f | 40 | 2.5% | 4 | 5.75 | 75.0% | 75.0% | 1.374 | 0.394 |
| shape | sunday | gfd7f56c3fba2 | 7 | 14.3% | 0 | — | — | — | 1.067 | 0.015 |
| shape | sunday | reference | 19 | 21.1% | 1 | 20.00 | 0.0% | 0.0% | 0.429 | 0.021 |
| shape | sunday | gdbbbed743d5d | 2 | 100.0% | 0 | — | — | — | 0.018 | 0.014 |

## Varied settings

| Split | Value | Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|---|---|
| family | abundant_supply | g32895cd912eb | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | g3c3535ab036d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | g535e2e6237ed | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | g6f0a05a073f2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | gbb6b6f3dc885 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | gdcac4ea9858d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | abundant_supply | gef50993a7a1e | 1 | 0.0% | 0 | — | — | — | 1.983 | 1.983 |
| family | abundant_supply | g09771eaecfc9 | 1 | 0.0% | 0 | — | — | — | 1.555 | 1.555 |
| family | abundant_supply | gf2823114ddfc | 1 | 0.0% | 0 | — | — | — | 1.087 | 1.087 |
| family | cheap_vs_expensive_suppliers | g128b5bc9bdbf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g3c3535ab036d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g535e2e6237ed | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | gbb6b6f3dc885 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | gef50993a7a1e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | cheap_vs_expensive_suppliers | g32895cd912eb | 1 | 0.0% | 0 | — | — | — | 1.843 | 1.843 |
| family | cheap_vs_expensive_suppliers | g09771eaecfc9 | 1 | 0.0% | 0 | — | — | — | 1.756 | 1.756 |
| family | cheap_vs_expensive_suppliers | g6f0a05a073f2 | 1 | 0.0% | 0 | — | — | — | 1.478 | 1.478 |
| family | cheap_vs_expensive_suppliers | ge1f219cfb39e | 1 | 0.0% | 0 | — | — | — | 1.358 | 1.358 |
| family | cheap_vs_expensive_suppliers | gdcac4ea9858d | 1 | 0.0% | 0 | — | — | — | 0.464 | 0.464 |
| family | cheap_vs_expensive_suppliers | gf2823114ddfc | 1 | 0.0% | 0 | — | — | — | 0.148 | 0.148 |
| family | default_like | blind_opus | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | default_like | rival_best | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | default_like | blind_sol | 1 | 0.0% | 0 | — | — | — | 1.183 | 1.183 |
| family | default_like | reference | 1 | 0.0% | 0 | — | — | — | 1.083 | 1.083 |
| family | few_big_zones | g128b5bc9bdbf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | g6f0a05a073f2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | ge8e0bdd2ab11 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | gef50993a7a1e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_big_zones | g09771eaecfc9 | 1 | 0.0% | 0 | — | — | — | 1.935 | 1.935 |
| family | few_big_zones | g0f9ca82cf9aa | 1 | 0.0% | 0 | — | — | — | 1.810 | 1.810 |
| family | few_big_zones | g32895cd912eb | 1 | 0.0% | 0 | — | — | — | 1.096 | 1.096 |
| family | few_big_zones | gf2823114ddfc | 1 | 0.0% | 0 | — | — | — | 1.062 | 1.062 |
| family | few_big_zones | gdcac4ea9858d | 1 | 0.0% | 0 | — | — | — | 0.746 | 0.746 |
| family | few_big_zones | g3c2cb295fb87 | 1 | 0.0% | 0 | — | — | — | 0.436 | 0.436 |
| family | few_big_zones | g6ff9d738df55 | 1 | 0.0% | 0 | — | — | — | 0.037 | 0.037 |
| family | few_big_zones | gbb6b6f3dc885 | 1 | 0.0% | 0 | — | — | — | 0.016 | 0.016 |
| family | few_big_zones | g535e2e6237ed | 1 | 0.0% | 0 | — | — | — | 0.012 | 0.012 |
| family | few_big_zones | g3c3535ab036d | 1 | 0.0% | 0 | — | — | — | 0.011 | 0.011 |
| family | few_big_zones | ge1f219cfb39e | 1 | 0.0% | 0 | — | — | — | 0.010 | 0.010 |
| family | few_outposts | blind_astra | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g0743f591c41a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g1268421dc304 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g13925ddff1c4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g1a40f9b7b2f8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g1dfae1397340 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g241800c2d306 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g248b933ebac4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g28f4f8b0b2a0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g28ff0ac8eb05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g32d937445553 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g37f082f1abbf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g46b1c9f55125 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g4e884445f747 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g4f8532add8e4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g55f459033a05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g5aba28f54a70 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g5e8b6a337bef | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g63b2c1344e3c | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g655b74d37c8f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g6bb80bfa8395 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g6c33b5a33e7f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g6d69f16fd163 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g6f638b127245 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g756c6ba5d6df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g7b1a903b3936 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g7d093358898e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g8145393b4a0b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g8209b1aa0192 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g855fe045000f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g8615a2bf1353 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g8731cbae3c4b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g8b6d70546810 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g995ff1c6e8e3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | g9c0906f7264f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gaf2ae663503b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gb0a1e38f4aaf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gb11d613bac57 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gb2a46e25557b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gb7094fb07bd6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gb7d7d223046d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gbb6b6f3dc885 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gc09137261211 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gc101ef445d7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gc5f952720b08 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | ge01cb4e91d9c | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | ge2e3aa627554 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | ge59ced6d4e80 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gecb16761f302 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gef50993a7a1e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gf481a4e5e1a8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gf4f350e020d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | gf921b666da2f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | ours | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | few_outposts | edge_refinance | 1 | 0.0% | 0 | — | — | — | 1.930 | 1.930 |
| family | few_outposts | g3d4b9ff7b65f | 1 | 0.0% | 0 | — | — | — | 1.300 | 1.300 |
| family | few_outposts | g1609c0d79fa8 | 1 | 0.0% | 0 | — | — | — | 0.173 | 0.173 |
| family | few_outposts | gfaec2491df3d | 1 | 0.0% | 0 | — | — | — | 0.082 | 0.082 |
| family | few_outposts | g0f66ab93cb13 | 1 | 0.0% | 0 | — | — | — | 0.072 | 0.072 |
| family | few_outposts | ge6ceae0c6d79 | 1 | 0.0% | 0 | — | — | — | 0.067 | 0.067 |
| family | few_outposts | g2b517deaf5e8 | 1 | 0.0% | 0 | — | — | — | 0.066 | 0.066 |
| family | few_outposts | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 0.061 | 0.061 |
| family | few_outposts | g3b44c5736d98 | 1 | 0.0% | 0 | — | — | — | 0.057 | 0.057 |
| family | few_outposts | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 0.057 | 0.057 |
| family | few_outposts | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 0.057 | 0.057 |
| family | few_outposts | gc8c37897a99c | 1 | 0.0% | 0 | — | — | — | 0.048 | 0.048 |
| family | few_outposts | g848ea671cbba | 1 | 0.0% | 0 | — | — | — | 0.043 | 0.043 |
| family | few_outposts | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 0.037 | 0.037 |
| family | few_outposts | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 0.011 | 0.011 |
| family | few_outposts | g701147c87ce2 | 1 | 0.0% | 0 | — | — | — | 0.011 | 0.011 |
| family | few_outposts | gb1a428d9a32f | 1 | 0.0% | 0 | — | — | — | 0.011 | 0.011 |
| family | few_outposts | g273209dee1b4 | 1 | 0.0% | 0 | — | — | — | 0.007 | 0.007 |
| family | few_outposts | g42b433aa776e | 1 | 0.0% | 0 | — | — | — | 0.005 | 0.005 |
| family | few_outposts | g223432eee6af | 1 | 0.0% | 0 | — | — | — | 0.004 | 0.004 |
| family | few_outposts | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 0.004 | 0.004 |
| family | few_outposts | gee55e316dbe8 | 1 | 0.0% | 0 | — | — | — | 0.003 | 0.003 |
| family | few_outposts | g886a029ec202 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | few_outposts | g5621b9e326d6 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | few_outposts | gdbbbed743d5d | 1 | 100.0% | 0 | — | — | — | 0.180 | 0.180 |
| family | high_overlap | blind_opus | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | high_overlap | blind_sol | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | high_overlap | rival_best | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | high_overlap | reference | 1 | 0.0% | 0 | — | — | — | 1.871 | 1.871 |
| family | huge_shelves | blind_astra | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | ours | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | huge_shelves | gf921b666da2f | 1 | 0.0% | 0 | — | — | — | 0.173 | 0.173 |
| family | many_small_zones | g0ac21416d5c3 | 1 | 0.0% | 0 | — | — | — | 0.077 | 0.077 |
| family | many_small_zones | gd7a3128c7441 | 1 | 0.0% | 0 | — | — | — | 0.075 | 0.075 |
| family | many_small_zones | g9e297a1a164a | 1 | 0.0% | 0 | — | — | — | 0.075 | 0.075 |
| family | many_small_zones | gb56104d001da | 1 | 0.0% | 0 | — | — | — | 0.058 | 0.058 |
| family | many_small_zones | gf921b666da2f | 1 | 0.0% | 0 | — | — | — | 0.038 | 0.038 |
| family | many_small_zones | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 0.026 | 0.026 |
| family | no_overlap | edge_refinance_portfolio | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | no_overlap | gf921b666da2f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | blind_opus | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | one_supplier | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g09771eaecfc9 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g0ac21416d5c3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g0f9ca82cf9aa | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g128b5bc9bdbf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g1609c0d79fa8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g1a40f9b7b2f8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g1a6a710cf863 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g223432eee6af | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g2c7d1a956d17 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g32895cd912eb | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g32d937445553 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g3c3535ab036d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g535e2e6237ed | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g6bb80bfa8395 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g6f0a05a073f2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g6ff9d738df55 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g701147c87ce2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g756c6ba5d6df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g7b1a903b3936 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g7ce9b091f708 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g8209b1aa0192 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | g9c0906f7264f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ga1802c568e3e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ga56510d2f0e6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gb0a1e38f4aaf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gb7094fb07bd6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gbb6b6f3dc885 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gc101ef445d7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gdbbbed743d5d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gdcac4ea9858d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ge1f219cfb39e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | ge8e0bdd2ab11 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gecb16761f302 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gef50993a7a1e | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gf2823114ddfc | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gf4f350e020d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gfaec2491df3d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| family | sampled | gde25b07693aa | 2 | 0.0% | 0 | — | — | — | 1.795 | 1.590 |
| family | sampled | g9a4ef19d9d57 | 2 | 0.0% | 0 | — | — | — | 1.712 | 1.425 |
| family | sampled | g14ca00842ea9 | 2 | 0.0% | 0 | — | — | — | 1.693 | 1.387 |
| family | sampled | gafc5a0762582 | 2 | 0.0% | 0 | — | — | — | 1.643 | 1.285 |
| family | sampled | g813c947fd84b | 2 | 0.0% | 0 | — | — | — | 1.569 | 1.139 |
| family | sampled | g88891c978041 | 2 | 0.0% | 0 | — | — | — | 1.531 | 1.063 |
| family | sampled | gc9afee9f5535 | 12 | 0.0% | 0 | — | — | — | 1.404 | 0.372 |
| family | sampled | g841d15a36907 | 1 | 0.0% | 0 | — | — | — | 1.396 | 1.396 |
| family | sampled | g97a1b70a0cd7 | 2 | 0.0% | 0 | — | — | — | 1.353 | 0.994 |
| family | sampled | g9e297a1a164a | 1 | 0.0% | 0 | — | — | — | 1.297 | 1.297 |
| family | sampled | edge_refinance_portfolio | 3 | 0.0% | 0 | — | — | — | 1.248 | 0.846 |
| family | sampled | blind_sol | 4 | 0.0% | 0 | — | — | — | 1.154 | 0.225 |
| family | sampled | rival_best | 2 | 0.0% | 0 | — | — | — | 1.146 | 0.293 |
| family | sampled | ours | 4 | 0.0% | 0 | — | — | — | 0.973 | 0.267 |
| family | sampled | gf921b666da2f | 7 | 0.0% | 0 | — | — | — | 0.958 | 0.041 |
| family | sampled | blind_astra | 3 | 0.0% | 0 | — | — | — | 0.899 | 0.309 |
| family | sampled | g294f7f881edb | 2 | 0.0% | 0 | — | — | — | 0.888 | 0.626 |
| family | sampled | gab53bdf37914 | 2 | 0.0% | 0 | — | — | — | 0.701 | 0.070 |
| family | sampled | gd7a3128c7441 | 1 | 0.0% | 0 | — | — | — | 0.641 | 0.641 |
| family | sampled | gb56104d001da | 1 | 0.0% | 0 | — | — | — | 0.601 | 0.601 |
| family | sampled | g7e002d7fddb0 | 2 | 0.0% | 0 | — | — | — | 0.489 | 0.001 |
| family | sampled | g66b9fe62698c | 2 | 0.0% | 0 | — | — | — | 0.377 | 0.132 |
| family | sampled | gfd7f56c3fba2 | 2 | 0.0% | 0 | — | — | — | 0.252 | 0.001 |
| family | sampled | anti_price_signal | 1 | 0.0% | 0 | — | — | — | 0.125 | 0.125 |
| family | sampled | ge6037c9206bf | 1 | 0.0% | 0 | — | — | — | 0.077 | 0.077 |
| family | sampled | ge6fc274dfd91 | 1 | 0.0% | 0 | — | — | — | 0.077 | 0.077 |
| family | sampled | g5bf3f7344152 | 1 | 0.0% | 0 | — | — | — | 0.077 | 0.077 |
| family | sampled | blind_opus | 3 | 0.0% | 0 | — | — | — | 0.053 | 0.002 |
| family | sampled | g1c2906cca55b | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | sampled | g560ed03b8253 | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | sampled | g5d127c1c78bb | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | sampled | gb3184ea7552b | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | sampled | ge49935c438c3 | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | sampled | gf3b46bc933e4 | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| family | sampled | reference | 4 | 50.0% | 0 | — | — | — | 0.550 | 0.018 |
| field | blind | g0ac21416d5c3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | blind | gde25b07693aa | 2 | 0.0% | 0 | — | — | — | 1.795 | 1.590 |
| field | blind | g813c947fd84b | 2 | 0.0% | 0 | — | — | — | 1.569 | 1.139 |
| field | blind | gf921b666da2f | 3 | 0.0% | 0 | — | — | — | 1.513 | 1.136 |
| field | blind | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 1.443 | 1.093 |
| field | blind | g9a4ef19d9d57 | 1 | 0.0% | 0 | — | — | — | 1.425 | 1.425 |
| field | blind | g14ca00842ea9 | 1 | 0.0% | 0 | — | — | — | 1.387 | 1.387 |
| field | blind | g97a1b70a0cd7 | 2 | 0.0% | 0 | — | — | — | 1.353 | 0.994 |
| field | blind | g9e297a1a164a | 1 | 0.0% | 0 | — | — | — | 1.297 | 1.297 |
| field | blind | gafc5a0762582 | 1 | 0.0% | 0 | — | — | — | 1.285 | 1.285 |
| field | blind | g88891c978041 | 1 | 0.0% | 0 | — | — | — | 1.063 | 1.063 |
| field | blind | g294f7f881edb | 2 | 0.0% | 0 | — | — | — | 0.888 | 0.626 |
| field | blind | gab53bdf37914 | 2 | 0.0% | 0 | — | — | — | 0.701 | 0.070 |
| field | blind | gd7a3128c7441 | 1 | 0.0% | 0 | — | — | — | 0.641 | 0.641 |
| field | blind | gb56104d001da | 1 | 0.0% | 0 | — | — | — | 0.601 | 0.601 |
| field | blind | g7e002d7fddb0 | 2 | 0.0% | 0 | — | — | — | 0.489 | 0.001 |
| field | blind | g66b9fe62698c | 2 | 0.0% | 0 | — | — | — | 0.377 | 0.132 |
| field | blind | gfd7f56c3fba2 | 2 | 0.0% | 0 | — | — | — | 0.252 | 0.001 |
| field | blind | g1c2906cca55b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | g560ed03b8253 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | g5d127c1c78bb | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | gb3184ea7552b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | ge49935c438c3 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | blind | gf3b46bc933e4 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | hostile | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 0.677 | 0.677 |
| field | invasion | edge_refinance | 1 | 0.0% | 0 | — | — | — | 1.930 | 1.930 |
| field | invasion | edge_refinance_portfolio | 2 | 0.0% | 0 | — | — | — | 1.423 | 0.846 |
| field | invasion | blind_sol | 2 | 0.0% | 0 | — | — | — | 1.194 | 0.389 |
| field | invasion | gc9afee9f5535 | 2 | 0.0% | 0 | — | — | — | 1.186 | 0.372 |
| field | invasion | ours | 2 | 0.0% | 0 | — | — | — | 1.186 | 0.372 |
| field | invasion | blind_astra | 2 | 0.0% | 0 | — | — | — | 1.155 | 0.309 |
| field | invasion | rival_best | 2 | 0.0% | 0 | — | — | — | 1.146 | 0.293 |
| field | invasion | gf921b666da2f | 2 | 0.0% | 0 | — | — | — | 1.025 | 0.050 |
| field | invasion | anti_price_signal | 1 | 0.0% | 0 | — | — | — | 0.125 | 0.125 |
| field | invasion | blind_opus | 2 | 0.0% | 0 | — | — | — | 0.079 | 0.007 |
| field | invasion | reference | 2 | 50.0% | 0 | — | — | — | 0.091 | 0.067 |
| field | mixed | gf921b666da2f | 1 | 0.0% | 0 | — | — | — | 0.038 | 0.038 |
| field | mixed | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 0.026 | 0.026 |
| field | population | blind_astra | 1 | 0.0% | 0 | — | — | — | 0.388 | 0.388 |
| field | population | gc9afee9f5535 | 1 | 0.0% | 0 | — | — | — | 0.267 | 0.267 |
| field | population | ours | 1 | 0.0% | 0 | — | — | — | 0.267 | 0.267 |
| field | population | blind_sol | 1 | 0.0% | 0 | — | — | — | 0.225 | 0.225 |
| field | population | gf921b666da2f | 1 | 0.0% | 0 | — | — | — | 0.041 | 0.041 |
| field | population | reference | 1 | 0.0% | 0 | — | — | — | 0.018 | 0.018 |
| field | population | blind_opus | 1 | 0.0% | 0 | — | — | — | 0.002 | 0.002 |
| field | pressure | blind_astra | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | blind_opus | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g09771eaecfc9 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g0f9ca82cf9aa | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g128b5bc9bdbf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g14ca00842ea9 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g1609c0d79fa8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g1a40f9b7b2f8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g223432eee6af | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g32895cd912eb | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g32d937445553 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g3c3535ab036d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g535e2e6237ed | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g6bb80bfa8395 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g6f0a05a073f2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g6ff9d738df55 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g701147c87ce2 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g756c6ba5d6df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g8209b1aa0192 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g88891c978041 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g9a4ef19d9d57 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | g9c0906f7264f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gafc5a0762582 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gb0a1e38f4aaf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gb7094fb07bd6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gbb6b6f3dc885 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gc101ef445d7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gdbbbed743d5d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gdcac4ea9858d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge1f219cfb39e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | ge8e0bdd2ab11 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gecb16761f302 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gef50993a7a1e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gf2823114ddfc | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gf4f350e020d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gfaec2491df3d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | rival_best | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | pressure | gc9afee9f5535 | 8 | 0.0% | 0 | — | — | — | 1.907 | 1.252 |
| field | pressure | ours | 3 | 0.0% | 0 | — | — | — | 1.751 | 1.252 |
| field | pressure | blind_sol | 3 | 0.0% | 0 | — | — | — | 1.728 | 1.183 |
| field | pressure | edge_refinance_portfolio | 2 | 0.0% | 0 | — | — | — | 1.449 | 0.898 |
| field | pressure | gf921b666da2f | 2 | 0.0% | 0 | — | — | — | 1.087 | 0.173 |
| field | pressure | g1c2906cca55b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | pressure | g560ed03b8253 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | pressure | g5d127c1c78bb | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | pressure | gb3184ea7552b | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | pressure | ge49935c438c3 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | pressure | gf3b46bc933e4 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | pressure | reference | 3 | 33.3% | 0 | — | — | — | 1.651 | 1.083 |
| field | weak | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g0743f591c41a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g1268421dc304 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g128b5bc9bdbf | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g13925ddff1c4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g1a40f9b7b2f8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g1a6a710cf863 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g1dfae1397340 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g241800c2d306 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g248b933ebac4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g28f4f8b0b2a0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g28ff0ac8eb05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g2c7d1a956d17 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g32d937445553 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g37f082f1abbf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g46b1c9f55125 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g4e884445f747 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g4f8532add8e4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g55f459033a05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g5aba28f54a70 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g5e8b6a337bef | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g63b2c1344e3c | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g655b74d37c8f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g6bb80bfa8395 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g6c33b5a33e7f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g6d69f16fd163 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g6f638b127245 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g756c6ba5d6df | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g7b1a903b3936 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g7ce9b091f708 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g7d093358898e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g8145393b4a0b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g8209b1aa0192 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g855fe045000f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g8615a2bf1353 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g8731cbae3c4b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g8b6d70546810 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g995ff1c6e8e3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | g9c0906f7264f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | ga1802c568e3e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | ga56510d2f0e6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gaf2ae663503b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gb0a1e38f4aaf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gb11d613bac57 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gb2a46e25557b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gb7094fb07bd6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gb7d7d223046d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gc09137261211 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gc101ef445d7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gc5f952720b08 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | ge01cb4e91d9c | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | ge2e3aa627554 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | ge59ced6d4e80 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | ge8e0bdd2ab11 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gecb16761f302 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gf481a4e5e1a8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gf4f350e020d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| field | weak | gef50993a7a1e | 5 | 0.0% | 0 | — | — | — | 1.997 | 1.983 |
| field | weak | g6f0a05a073f2 | 3 | 0.0% | 0 | — | — | — | 1.826 | 1.478 |
| field | weak | g0f9ca82cf9aa | 1 | 0.0% | 0 | — | — | — | 1.810 | 1.810 |
| field | weak | gc9afee9f5535 | 3 | 0.0% | 0 | — | — | — | 1.799 | 1.396 |
| field | weak | g09771eaecfc9 | 3 | 0.0% | 0 | — | — | — | 1.749 | 1.555 |
| field | weak | g32895cd912eb | 3 | 0.0% | 0 | — | — | — | 1.646 | 1.096 |
| field | weak | gbb6b6f3dc885 | 4 | 0.0% | 0 | — | — | — | 1.504 | 0.016 |
| field | weak | g841d15a36907 | 1 | 0.0% | 0 | — | — | — | 1.396 | 1.396 |
| field | weak | g535e2e6237ed | 3 | 0.0% | 0 | — | — | — | 1.337 | 0.012 |
| field | weak | g3c3535ab036d | 3 | 0.0% | 0 | — | — | — | 1.337 | 0.011 |
| field | weak | g3d4b9ff7b65f | 1 | 0.0% | 0 | — | — | — | 1.300 | 1.300 |
| field | weak | gdcac4ea9858d | 3 | 0.0% | 0 | — | — | — | 1.070 | 0.464 |
| field | weak | gf921b666da2f | 2 | 0.0% | 0 | — | — | — | 1.038 | 0.077 |
| field | weak | gf2823114ddfc | 3 | 0.0% | 0 | — | — | — | 0.766 | 0.148 |
| field | weak | ge1f219cfb39e | 2 | 0.0% | 0 | — | — | — | 0.684 | 0.010 |
| field | weak | g3c2cb295fb87 | 1 | 0.0% | 0 | — | — | — | 0.436 | 0.436 |
| field | weak | g1609c0d79fa8 | 1 | 0.0% | 0 | — | — | — | 0.173 | 0.173 |
| field | weak | gfaec2491df3d | 1 | 0.0% | 0 | — | — | — | 0.082 | 0.082 |
| field | weak | ge6037c9206bf | 1 | 0.0% | 0 | — | — | — | 0.077 | 0.077 |
| field | weak | ge6fc274dfd91 | 1 | 0.0% | 0 | — | — | — | 0.077 | 0.077 |
| field | weak | g0ac21416d5c3 | 1 | 0.0% | 0 | — | — | — | 0.077 | 0.077 |
| field | weak | g5bf3f7344152 | 1 | 0.0% | 0 | — | — | — | 0.077 | 0.077 |
| field | weak | gd7a3128c7441 | 1 | 0.0% | 0 | — | — | — | 0.075 | 0.075 |
| field | weak | g9e297a1a164a | 1 | 0.0% | 0 | — | — | — | 0.075 | 0.075 |
| field | weak | g0f66ab93cb13 | 1 | 0.0% | 0 | — | — | — | 0.072 | 0.072 |
| field | weak | ge6ceae0c6d79 | 1 | 0.0% | 0 | — | — | — | 0.067 | 0.067 |
| field | weak | g2b517deaf5e8 | 1 | 0.0% | 0 | — | — | — | 0.066 | 0.066 |
| field | weak | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 0.061 | 0.061 |
| field | weak | gb56104d001da | 1 | 0.0% | 0 | — | — | — | 0.058 | 0.058 |
| field | weak | g3b44c5736d98 | 1 | 0.0% | 0 | — | — | — | 0.057 | 0.057 |
| field | weak | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 0.057 | 0.057 |
| field | weak | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 0.057 | 0.057 |
| field | weak | gc8c37897a99c | 1 | 0.0% | 0 | — | — | — | 0.048 | 0.048 |
| field | weak | g848ea671cbba | 1 | 0.0% | 0 | — | — | — | 0.043 | 0.043 |
| field | weak | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 0.037 | 0.037 |
| field | weak | g6ff9d738df55 | 1 | 0.0% | 0 | — | — | — | 0.037 | 0.037 |
| field | weak | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 0.011 | 0.011 |
| field | weak | g701147c87ce2 | 1 | 0.0% | 0 | — | — | — | 0.011 | 0.011 |
| field | weak | gb1a428d9a32f | 1 | 0.0% | 0 | — | — | — | 0.011 | 0.011 |
| field | weak | g273209dee1b4 | 1 | 0.0% | 0 | — | — | — | 0.007 | 0.007 |
| field | weak | g42b433aa776e | 1 | 0.0% | 0 | — | — | — | 0.005 | 0.005 |
| field | weak | g223432eee6af | 1 | 0.0% | 0 | — | — | — | 0.004 | 0.004 |
| field | weak | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 0.004 | 0.004 |
| field | weak | gee55e316dbe8 | 1 | 0.0% | 0 | — | — | — | 0.003 | 0.003 |
| field | weak | g886a029ec202 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | weak | g5621b9e326d6 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| field | weak | gdbbbed743d5d | 1 | 100.0% | 0 | — | — | — | 0.180 | 0.180 |
| shape | robustness | blind_opus | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | blind_sol | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g0ac21416d5c3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | g813c947fd84b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | gde25b07693aa | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | gf921b666da2f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | rival_best | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | robustness | reference | 1 | 0.0% | 0 | — | — | — | 1.871 | 1.871 |
| shape | robustness | g97a1b70a0cd7 | 1 | 0.0% | 0 | — | — | — | 1.712 | 1.712 |
| shape | robustness | g9e297a1a164a | 1 | 0.0% | 0 | — | — | — | 1.297 | 1.297 |
| shape | robustness | gd7a3128c7441 | 1 | 0.0% | 0 | — | — | — | 0.641 | 0.641 |
| shape | robustness | g294f7f881edb | 1 | 0.0% | 0 | — | — | — | 0.626 | 0.626 |
| shape | robustness | gb56104d001da | 1 | 0.0% | 0 | — | — | — | 0.601 | 0.601 |
| shape | robustness | g66b9fe62698c | 2 | 0.0% | 0 | — | — | — | 0.377 | 0.132 |
| shape | robustness | gab53bdf37914 | 1 | 0.0% | 0 | — | — | — | 0.070 | 0.070 |
| shape | robustness | gfd7f56c3fba2 | 1 | 0.0% | 0 | — | — | — | 0.001 | 0.001 |
| shape | robustness | g7e002d7fddb0 | 1 | 0.0% | 0 | — | — | — | 0.001 | 0.001 |
| shape | sunday | g03ab7fe2cb7b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g0743f591c41a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g0a1493e4d657 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g0db4229948d3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g1268421dc304 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g128b5bc9bdbf | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g13925ddff1c4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g195c42c9be8a | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g1a40f9b7b2f8 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g1a6a710cf863 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g1dfae1397340 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g241800c2d306 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g248b933ebac4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g28f4f8b0b2a0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g28ff0ac8eb05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g2c7d1a956d17 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g2d86f72b5baf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g32d937445553 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g37f082f1abbf | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g3e7b98b2bec4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g45450ebd25e1 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g46b1c9f55125 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g4e884445f747 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g4f8532add8e4 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g55f459033a05 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g5aba28f54a70 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g5e8b6a337bef | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g5ef9181c5bc0 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g63b2c1344e3c | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g655b74d37c8f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g6bb80bfa8395 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g6c33b5a33e7f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g6d69f16fd163 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g6f638b127245 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g756c6ba5d6df | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g7b1a903b3936 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g7ce9b091f708 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g7d093358898e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g8145393b4a0b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g8209b1aa0192 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g855fe045000f | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g8615a2bf1353 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g8731cbae3c4b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g8b6d70546810 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g995ff1c6e8e3 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | g9c0906f7264f | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | ga1802c568e3e | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | ga56510d2f0e6 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gaf2ae663503b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gb0a1e38f4aaf | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gb11d613bac57 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gb2a46e25557b | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gb7094fb07bd6 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gb731838f6d70 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gb7d7d223046d | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gc09137261211 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gc101ef445d7b | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gc5f952720b08 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | ge01cb4e91d9c | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | ge2e3aa627554 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | ge59ced6d4e80 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | ge8e0bdd2ab11 | 3 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gecb16761f302 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gf481a4e5e1a8 | 1 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gf4f350e020d3 | 2 | 0.0% | 0 | — | — | — | 2.000 | 2.000 |
| shape | sunday | gef50993a7a1e | 6 | 0.0% | 0 | — | — | — | 1.997 | 1.983 |
| shape | sunday | edge_refinance | 1 | 0.0% | 0 | — | — | — | 1.930 | 1.930 |
| shape | sunday | g0f9ca82cf9aa | 2 | 0.0% | 0 | — | — | — | 1.905 | 1.810 |
| shape | sunday | g6f0a05a073f2 | 4 | 0.0% | 0 | — | — | — | 1.869 | 1.478 |
| shape | sunday | g09771eaecfc9 | 5 | 0.0% | 0 | — | — | — | 1.849 | 1.555 |
| shape | sunday | g32895cd912eb | 4 | 0.0% | 0 | — | — | — | 1.735 | 1.096 |
| shape | sunday | g9a4ef19d9d57 | 2 | 0.0% | 0 | — | — | — | 1.712 | 1.425 |
| shape | sunday | g14ca00842ea9 | 2 | 0.0% | 0 | — | — | — | 1.693 | 1.387 |
| shape | sunday | gafc5a0762582 | 2 | 0.0% | 0 | — | — | — | 1.643 | 1.285 |
| shape | sunday | gbb6b6f3dc885 | 5 | 0.0% | 0 | — | — | — | 1.603 | 0.016 |
| shape | sunday | g535e2e6237ed | 5 | 0.0% | 0 | — | — | — | 1.602 | 0.012 |
| shape | sunday | gde25b07693aa | 1 | 0.0% | 0 | — | — | — | 1.590 | 1.590 |
| shape | sunday | g88891c978041 | 2 | 0.0% | 0 | — | — | — | 1.531 | 1.063 |
| shape | sunday | g3c3535ab036d | 4 | 0.0% | 0 | — | — | — | 1.503 | 0.011 |
| shape | sunday | gc9afee9f5535 | 18 | 0.0% | 0 | — | — | — | 1.493 | 0.267 |
| shape | sunday | edge_refinance_portfolio | 4 | 0.0% | 0 | — | — | — | 1.436 | 0.846 |
| shape | sunday | rival_best | 3 | 0.0% | 0 | — | — | — | 1.431 | 0.293 |
| shape | sunday | g841d15a36907 | 1 | 0.0% | 0 | — | — | — | 1.396 | 1.396 |
| shape | sunday | blind_astra | 5 | 0.0% | 0 | — | — | — | 1.339 | 0.309 |
| shape | sunday | gab53bdf37914 | 1 | 0.0% | 0 | — | — | — | 1.332 | 1.332 |
| shape | sunday | ours | 6 | 0.0% | 0 | — | — | — | 1.315 | 0.267 |
| shape | sunday | gdcac4ea9858d | 4 | 0.0% | 0 | — | — | — | 1.303 | 0.464 |
| shape | sunday | g3d4b9ff7b65f | 1 | 0.0% | 0 | — | — | — | 1.300 | 1.300 |
| shape | sunday | gf2823114ddfc | 5 | 0.0% | 0 | — | — | — | 1.259 | 0.148 |
| shape | sunday | blind_sol | 5 | 0.0% | 0 | — | — | — | 1.159 | 0.225 |
| shape | sunday | g294f7f881edb | 1 | 0.0% | 0 | — | — | — | 1.150 | 1.150 |
| shape | sunday | g813c947fd84b | 1 | 0.0% | 0 | — | — | — | 1.139 | 1.139 |
| shape | sunday | ge1f219cfb39e | 3 | 0.0% | 0 | — | — | — | 1.123 | 0.010 |
| shape | sunday | g1609c0d79fa8 | 2 | 0.0% | 0 | — | — | — | 1.087 | 0.173 |
| shape | sunday | gfaec2491df3d | 2 | 0.0% | 0 | — | — | — | 1.041 | 0.082 |
| shape | sunday | g6ff9d738df55 | 2 | 0.0% | 0 | — | — | — | 1.018 | 0.037 |
| shape | sunday | g701147c87ce2 | 2 | 0.0% | 0 | — | — | — | 1.006 | 0.011 |
| shape | sunday | g223432eee6af | 2 | 0.0% | 0 | — | — | — | 1.002 | 0.004 |
| shape | sunday | g97a1b70a0cd7 | 1 | 0.0% | 0 | — | — | — | 0.994 | 0.994 |
| shape | sunday | g7e002d7fddb0 | 1 | 0.0% | 0 | — | — | — | 0.976 | 0.976 |
| shape | sunday | gf921b666da2f | 10 | 0.0% | 0 | — | — | — | 0.892 | 0.038 |
| shape | sunday | blind_opus | 5 | 0.0% | 0 | — | — | — | 0.832 | 0.002 |
| shape | sunday | gfd7f56c3fba2 | 1 | 0.0% | 0 | — | — | — | 0.502 | 0.502 |
| shape | sunday | g3c2cb295fb87 | 1 | 0.0% | 0 | — | — | — | 0.436 | 0.436 |
| shape | sunday | anti_price_signal | 1 | 0.0% | 0 | — | — | — | 0.125 | 0.125 |
| shape | sunday | ge6037c9206bf | 1 | 0.0% | 0 | — | — | — | 0.077 | 0.077 |
| shape | sunday | ge6fc274dfd91 | 1 | 0.0% | 0 | — | — | — | 0.077 | 0.077 |
| shape | sunday | g0ac21416d5c3 | 1 | 0.0% | 0 | — | — | — | 0.077 | 0.077 |
| shape | sunday | g5bf3f7344152 | 1 | 0.0% | 0 | — | — | — | 0.077 | 0.077 |
| shape | sunday | gd7a3128c7441 | 1 | 0.0% | 0 | — | — | — | 0.075 | 0.075 |
| shape | sunday | g9e297a1a164a | 1 | 0.0% | 0 | — | — | — | 0.075 | 0.075 |
| shape | sunday | g0f66ab93cb13 | 1 | 0.0% | 0 | — | — | — | 0.072 | 0.072 |
| shape | sunday | ge6ceae0c6d79 | 1 | 0.0% | 0 | — | — | — | 0.067 | 0.067 |
| shape | sunday | g2b517deaf5e8 | 1 | 0.0% | 0 | — | — | — | 0.066 | 0.066 |
| shape | sunday | g06265f428fd6 | 1 | 0.0% | 0 | — | — | — | 0.061 | 0.061 |
| shape | sunday | gb56104d001da | 1 | 0.0% | 0 | — | — | — | 0.058 | 0.058 |
| shape | sunday | g3b44c5736d98 | 1 | 0.0% | 0 | — | — | — | 0.057 | 0.057 |
| shape | sunday | g725bba589bb3 | 1 | 0.0% | 0 | — | — | — | 0.057 | 0.057 |
| shape | sunday | gbdf8911661ac | 1 | 0.0% | 0 | — | — | — | 0.057 | 0.057 |
| shape | sunday | gc8c37897a99c | 1 | 0.0% | 0 | — | — | — | 0.048 | 0.048 |
| shape | sunday | g848ea671cbba | 1 | 0.0% | 0 | — | — | — | 0.043 | 0.043 |
| shape | sunday | g99a47c960b35 | 1 | 0.0% | 0 | — | — | — | 0.037 | 0.037 |
| shape | sunday | g0605fe721f1a | 1 | 0.0% | 0 | — | — | — | 0.011 | 0.011 |
| shape | sunday | gb1a428d9a32f | 1 | 0.0% | 0 | — | — | — | 0.011 | 0.011 |
| shape | sunday | g273209dee1b4 | 1 | 0.0% | 0 | — | — | — | 0.007 | 0.007 |
| shape | sunday | g42b433aa776e | 1 | 0.0% | 0 | — | — | — | 0.005 | 0.005 |
| shape | sunday | ga20732c127df | 1 | 0.0% | 0 | — | — | — | 0.004 | 0.004 |
| shape | sunday | gee55e316dbe8 | 1 | 0.0% | 0 | — | — | — | 0.003 | 0.003 |
| shape | sunday | g886a029ec202 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | sunday | g5621b9e326d6 | 1 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | sunday | g1c2906cca55b | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | sunday | g560ed03b8253 | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | sunday | g5d127c1c78bb | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | sunday | gb3184ea7552b | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | sunday | ge49935c438c3 | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | sunday | gf3b46bc933e4 | 2 | 0.0% | 0 | — | — | — | 0.000 | 0.000 |
| shape | sunday | gdbbbed743d5d | 2 | 50.0% | 0 | — | — | — | 1.090 | 0.180 |
| shape | sunday | reference | 5 | 40.0% | 0 | — | — | — | 0.657 | 0.018 |

Three-round competitions sum net worth by anonymous seat and classify any missed outpost below every clean team. Triples keep team count and rival roster fixed. Pressure triples share a target cell and layout. Overlapping triples are dependent. A dash means fewer than three comparable maps. Ratios are capped at two.

## Worst-field regret

| Strategy | Known field types | Worst paired regret | Mean field ratio | Any DNQ or ruin |
|---|---|---|---|---|
| gc9afee9f5535 | 9 | 0.610 | 1.341 | False |
| rival_best | 4 | 0.000 | 1.504 | False |
| edge_refinance_portfolio | 2 | 0.047 | 1.485 | False |
| blind_sol | 3 | 0.388 | 1.072 | False |
| blind_astra | 3 | 0.544 | 1.043 | False |
| ours | 4 | 0.610 | 1.321 | False |
| blind_opus | 4 | 0.852 | 0.614 | False |
| reference | 3 | 0.957 | 0.504 | True |
| gf921b666da2f | 7 | 0.960 | 1.287 | True |

## Three-round worst-field regret

| Strategy | Known field | Largest paired rank loss / (teams − 1) | Largest paired triple count | DNQ, ruin or varied collapse |
|---|---|---|---|---|
| blind_astra | population | 0.000 | 1 | False |
| blind_opus | population | 0.632 | 1 | False |
| blind_sol | population | 0.053 | 1 | False |
| gc9afee9f5535 | blind | 0.000 | 1 | False |
| gc9afee9f5535 | mixed | 0.000 | 1 | False |
| gc9afee9f5535 | population | 0.105 | 1 | False |
| gc9afee9f5535 | weak | 0.000 | 1 | False |
| gf921b666da2f | blind | 0.000 | 1 | True |
| gf921b666da2f | mixed | 0.000 | 1 | True |
| gf921b666da2f | population | 0.684 | 1 | True |
| gf921b666da2f | weak | 0.000 | 1 | True |
| ours | population | 0.105 | 1 | False |
| reference | population | 0.684 | 1 | True |

## Measured pressure map

| Auction, drills, retail | Rounds | Best observed | Mean / best rival | Choice / rival | Best shortfall |
|---|---|---|---|---|---|
| (0, 0, 0) | 4 | gc9afee9f5535 | 2.000 | 2.000 | 0.000 |
| (0, 0, 2) | 4 | gc9afee9f5535 | 1.813 | 1.813 | 0.000 |
| (0, 1, 0) | 24 | blind_sol | 2.000 | 1.236 | 0.000 |
| (0, 1, 1) | 1 | edge_refinance_portfolio | 1.681 | — | 0.000 |
| (1, 0, 0) | 2 | ours | 1.252 | 1.252 | 0.000 |
| (1, 0, 1) | 1 | rival_best | 2.000 | — | 0.000 |
| (1, 0, 2) | 28 | gc9afee9f5535 | 2.000 | 2.000 | 0.000 |
| (1, 0, 3) | 4 | gb56104d001da | 2.000 | — | 0.000 |
| (1, 1, 0) | 7 | blind_astra | 2.000 | 2.000 | 0.000 |
| (1, 1, 2) | 1 | gc9afee9f5535 | 2.000 | 2.000 | 0.000 |
| (1, 2, 0) | 5 | rival_best | 2.000 | — | 0.000 |
| (1, 2, 2) | 1 | edge_refinance_portfolio | 2.000 | — | 0.000 |
| (2, 0, 0) | 48 | rival_best | 2.000 | 1.573 | 0.000 |
| (2, 0, 2) | 10 | gc9afee9f5535 | 2.000 | 2.000 | 0.000 |
| (2, 0, 3) | 63 | edge_refinance_portfolio | 2.000 | 2.000 | 0.000 |
| (2, 1, 0) | 39 | rival_best | 2.000 | 1.846 | 0.000 |
| (2, 1, 2) | 18 | gc9afee9f5535 | 2.000 | 2.000 | 0.000 |
| (2, 2, 0) | 11 | blind_sol | 2.000 | 1.960 | 0.000 |
| (2, 3, 0) | 1 | gf921b666da2f | 1.876 | — | 0.000 |
| (3, 0, 0) | 7 | gc9afee9f5535 | 2.000 | 2.000 | 0.000 |
| (3, 0, 1) | 17 | gc9afee9f5535 | 2.000 | 2.000 | 0.000 |
| (3, 0, 2) | 18 | gf921b666da2f | 2.000 | 2.000 | 0.000 |
| (3, 0, 3) | 16 | blind_astra | 2.000 | 2.000 | 0.000 |
| (3, 1, 0) | 6 | edge_refinance_portfolio | 2.000 | 2.000 | 0.000 |
| (3, 1, 2) | 16 | edge_refinance_portfolio | 2.000 | — | 0.000 |

## Common-case pressure comparison

| Centre-measured region | Shared cases | Compared strategies | Best on shared cases | Best / rival | Choice / rival | Best shortfall |
|---|---|---|---|---|---|---|
| (0, 0, 2) | 1 | 4 | gc9afee9f5535 | 1.813 | 1.813 | 0.000 |
| (0, 1, 0) | 1 | 17 | g06265f428fd6 | 2.000 | 2.000 | 0.000 |
| (1, 1, 2) | 1 | 2 | blind_astra | 2.000 | 2.000 | 0.000 |
| (2, 0, 0) | 1 | 17 | g195c42c9be8a | 1.277 | 0.293 | 0.000 |
| (2, 0, 2) | 1 | 8 | blind_astra | 2.000 | 2.000 | 0.000 |
| (2, 0, 3) | 1 | 17 | g0605fe721f1a | 2.000 | 2.000 | 0.000 |
| (2, 1, 0) | 1 | 13 | g1a6a710cf863 | 2.000 | 2.000 | 0.000 |
| (2, 2, 0) | 1 | 8 | blind_astra | 2.000 | 2.000 | 0.000 |
| (3, 0, 0) | 1 | 5 | g0f66ab93cb13 | 2.000 | 2.000 | 0.000 |
| (3, 0, 1) | 1 | 17 | g03ab7fe2cb7b | 2.000 | 2.000 | 0.000 |
| (3, 0, 2) | 1 | 8 | blind_astra | 2.000 | 2.000 | 0.000 |
| (3, 0, 3) | 1 | 4 | blind_astra | 2.000 | 2.000 | 0.000 |
| (3, 1, 0) | 1 | 2 | gc9afee9f5535 | 2.000 | 2.000 | 0.000 |

The first map groups each player by what it experienced. Buying different sites can change that region. The common-case map assigns a region using the centre on the same case and compares a shared cohort of challengers.

Auction bins use closing prices at 3%, 15% and 40% of starting cash. Drill bins use remaining list-price capacity at 85%, 55% and 20%. Retail bins use the cheapest neighbouring quote at 90%, 65% and 35% of reservation. Empty neighbourhoods occupy the lowest retail bin.

## Invasion table

| Invader | Resident | Known rounds | Mean / best |
|---|---|---|---|
| anti_auction_cap@manifest | edge_priority_ladder | 1 | 0.492 |
| blind_astra | blind_astra | 1 | 0.473 |
| blind_astra | blind_sol | 1 | 0.644 |
| blind_astra | edge_refinance_portfolio | 1 | 0.151 |
| blind_astra | gc9afee9f5535 | 1 | 0.408 |
| blind_astra | ours | 1 | 0.479 |
| blind_astra | reference | 1 | 2.000 |
| blind_astra | rival_best | 1 | 0.243 |
| blind_opus | blind_astra | 1 | 0.350 |
| blind_opus | blind_sol | 1 | 0.003 |
| blind_opus | edge_refinance_portfolio | 1 | 0.092 |
| blind_opus | gc9afee9f5535 | 1 | 0.214 |
| blind_opus | ours | 1 | 0.146 |
| blind_opus | reference | 1 | 0.071 |
| blind_opus | rival_best | 1 | 0.343 |
| blind_sol | blind_astra | 1 | 0.281 |
| blind_sol | blind_sol | 1 | 0.468 |
| blind_sol | edge_refinance_portfolio | 1 | 0.155 |
| blind_sol | edge_wallet_option | 1 | 1.522 |
| blind_sol | gc9afee9f5535 | 1 | 0.405 |
| blind_sol | ours | 1 | 0.832 |
| blind_sol | reference | 1 | 2.000 |
| blind_sol | rival_best | 1 | 0.264 |
| deadline_sniper | price_dumper | 1 | 2.000 |
| edge_refinance_portfolio | blind_astra | 1 | 1.238 |
| edge_refinance_portfolio | blind_sol | 1 | 1.659 |
| edge_refinance_portfolio | edge_refinance_portfolio | 1 | 0.031 |
| edge_refinance_portfolio | gc9afee9f5535 | 1 | 0.747 |
| edge_refinance_portfolio | ours | 1 | 0.170 |
| edge_refinance_portfolio | reference | 1 | 2.000 |
| edge_refinance_portfolio | rival_best | 1 | 0.942 |
| gc9afee9f5535 | anti_auction_cap | 1 | 0.814 |
| gc9afee9f5535 | anti_auction_cap@manifest | 1 | 1.033 |
| gc9afee9f5535 | anti_capacity | 1 | 2.000 |
| gc9afee9f5535 | anti_demand_band | 1 | 0.911 |
| gc9afee9f5535 | anti_dump | 1 | 0.327 |
| gc9afee9f5535 | anti_dump@manifest | 1 | 0.773 |
| gc9afee9f5535 | anti_parallel_fallback | 1 | 0.856 |
| gc9afee9f5535 | anti_price_signal | 1 | 0.668 |
| gc9afee9f5535 | anti_qualification | 1 | 1.130 |
| gc9afee9f5535 | anti_queue | 1 | 1.184 |
| gc9afee9f5535 | anti_queue@manifest | 1 | 1.472 |
| gc9afee9f5535 | anti_rating | 1 | 0.863 |
| gc9afee9f5535 | blind_astra | 2 | 1.247 |
| gc9afee9f5535 | blind_opus | 1 | 2.000 |
| gc9afee9f5535 | blind_sol | 2 | 1.333 |
| gc9afee9f5535 | edge_refinance_portfolio | 2 | 0.131 |
| gc9afee9f5535 | g0ac21416d5c3 | 1 | 2.000 |
| gc9afee9f5535 | g7e002d7fddb0 | 1 | 1.995 |
| gc9afee9f5535 | g813c947fd84b | 1 | 0.678 |
| gc9afee9f5535 | g9e297a1a164a | 1 | 1.399 |
| gc9afee9f5535 | gab53bdf37914 | 1 | 2.000 |
| gc9afee9f5535 | gb56104d001da | 1 | 0.258 |
| gc9afee9f5535 | gc9afee9f5535 | 2 | 0.533 |
| gc9afee9f5535 | gd7a3128c7441 | 1 | 0.916 |
| gc9afee9f5535 | gf921b666da2f | 1 | 0.923 |
| gc9afee9f5535 | gfd7f56c3fba2 | 1 | 2.000 |
| gc9afee9f5535 | ours | 2 | 0.168 |
| gc9afee9f5535 | reference | 2 | 2.000 |
| gc9afee9f5535 | rival_best | 2 | 0.919 |
| gf921b666da2f | blind_astra | 1 | 0.418 |
| gf921b666da2f | blind_sol | 1 | 1.819 |
| gf921b666da2f | edge_refinance_portfolio | 1 | 0.009 |
| gf921b666da2f | gc9afee9f5535 | 1 | 0.273 |
| gf921b666da2f | ours | 1 | 0.477 |
| gf921b666da2f | reference | 1 | 2.000 |
| gf921b666da2f | rival_best | 1 | 0.394 |
| gfd7f56c3fba2 | edge_runway | 1 | 0.015 |
| idle | cheap_drill_lock | 1 | 0.028 |
| ours | blind_astra | 1 | 1.182 |
| ours | blind_sol | 1 | 1.315 |
| ours | edge_refinance_portfolio | 1 | 0.093 |
| ours | gc9afee9f5535 | 1 | 0.891 |
| ours | ours | 1 | 0.162 |
| ours | reference | 1 | 2.000 |
| ours | rival_best | 1 | 0.853 |
| price_dumper | edge_sister_quote | 1 | 0.000 |
| reference | blind_astra | 1 | 0.027 |
| reference | blind_sol | 1 | 0.041 |
| reference | edge_refinance_portfolio | 1 | 0.035 |
| reference | gc9afee9f5535 | 1 | 0.051 |
| reference | ours | 1 | 0.035 |
| reference | reference | 1 | 1.000 |
| reference | rival_best | 1 | 0.030 |
| rival_best | blind_astra | 1 | 0.787 |
| rival_best | blind_sol | 1 | 1.557 |
| rival_best | edge_refinance_portfolio | 1 | 0.386 |
| rival_best | gc9afee9f5535 | 1 | 1.491 |
| rival_best | ours | 1 | 0.815 |
| rival_best | reference | 1 | 2.000 |
| rival_best | rival_best | 1 | 0.083 |

## Population response

| Strategy | Measured mixtures | Held-out mixtures | Held-out mean absolute ratio error |
|---|---|---|---|
| anti_auction_cap@manifest | 0 | 0 | — |
| blind_astra | 3 | 1 | 0.277 |
| blind_opus | 3 | 1 | 0.001 |
| blind_sol | 3 | 1 | 0.419 |
| deadline_sniper | 0 | 0 | — |
| edge_refinance_portfolio | 0 | 0 | — |
| gc9afee9f5535 | 3 | 1 | 0.521 |
| gf921b666da2f | 3 | 1 | 0.384 |
| gfd7f56c3fba2 | 0 | 0 | — |
| idle | 0 | 0 | — |
| ours | 3 | 1 | 0.193 |
| price_dumper | 0 | 0 | — |
| reference | 3 | 1 | 0.089 |
| rival_best | 1 | 0 | — |

## Fitted resident shares

| Focal strategy | Resident | Fitted ratio at 100% resident | Observed invasion rounds |
|---|---|---|---|
| anti_auction_cap@manifest | anti_auction_cap | 0.492 | 0 |
| anti_auction_cap@manifest | anti_auction_cap@manifest | 0.492 | 0 |
| anti_auction_cap@manifest | anti_capacity | 0.492 | 0 |
| anti_auction_cap@manifest | anti_demand_band | 0.492 | 0 |
| anti_auction_cap@manifest | anti_dump | 0.492 | 0 |
| anti_auction_cap@manifest | anti_dump@manifest | 0.492 | 0 |
| anti_auction_cap@manifest | anti_parallel_fallback | 0.492 | 0 |
| anti_auction_cap@manifest | anti_price_signal | 0.492 | 0 |
| anti_auction_cap@manifest | anti_qualification | 0.492 | 0 |
| anti_auction_cap@manifest | anti_queue | 0.492 | 0 |
| anti_auction_cap@manifest | anti_queue@manifest | 0.492 | 0 |
| anti_auction_cap@manifest | anti_rating | 0.492 | 0 |
| anti_auction_cap@manifest | blind_astra | 0.492 | 0 |
| anti_auction_cap@manifest | blind_opus | 0.492 | 0 |
| anti_auction_cap@manifest | blind_sol | 0.492 | 0 |
| anti_auction_cap@manifest | cheap_drill_lock | 0.492 | 0 |
| anti_auction_cap@manifest | deadline_sniper | 0.492 | 0 |
| anti_auction_cap@manifest | edge_headroom | 0.492 | 0 |
| anti_auction_cap@manifest | edge_priority_ladder | 0.492 | 1 |
| anti_auction_cap@manifest | edge_refinance_portfolio | 0.492 | 0 |
| anti_auction_cap@manifest | edge_runway | 0.492 | 0 |
| anti_auction_cap@manifest | edge_sister_quote | 0.492 | 0 |
| anti_auction_cap@manifest | edge_wallet_option | 0.492 | 0 |
| anti_auction_cap@manifest | g0ac21416d5c3 | 0.492 | 0 |
| anti_auction_cap@manifest | g7e002d7fddb0 | 0.492 | 0 |
| anti_auction_cap@manifest | g813c947fd84b | 0.492 | 0 |
| anti_auction_cap@manifest | g9e297a1a164a | 0.492 | 0 |
| anti_auction_cap@manifest | gab53bdf37914 | 0.492 | 0 |
| anti_auction_cap@manifest | gb56104d001da | 0.492 | 0 |
| anti_auction_cap@manifest | gc9afee9f5535 | 0.492 | 0 |
| anti_auction_cap@manifest | gd7a3128c7441 | 0.492 | 0 |
| anti_auction_cap@manifest | gf921b666da2f | 0.492 | 0 |
| anti_auction_cap@manifest | gfd7f56c3fba2 | 0.492 | 0 |
| anti_auction_cap@manifest | idle | 0.492 | 0 |
| anti_auction_cap@manifest | ours | 0.492 | 0 |
| anti_auction_cap@manifest | price_dumper | 0.492 | 0 |
| anti_auction_cap@manifest | reference | 0.492 | 0 |
| anti_auction_cap@manifest | rival_best | 0.492 | 0 |
| blind_astra | anti_auction_cap | 0.628 | 0 |
| blind_astra | anti_auction_cap@manifest | 0.628 | 0 |
| blind_astra | anti_capacity | 0.628 | 0 |
| blind_astra | anti_demand_band | 0.628 | 0 |
| blind_astra | anti_dump | 0.628 | 0 |
| blind_astra | anti_dump@manifest | 0.628 | 0 |
| blind_astra | anti_parallel_fallback | 0.628 | 0 |
| blind_astra | anti_price_signal | 0.628 | 0 |
| blind_astra | anti_qualification | 0.628 | 0 |
| blind_astra | anti_queue | 0.628 | 0 |
| blind_astra | anti_queue@manifest | 0.628 | 0 |
| blind_astra | anti_rating | 0.628 | 0 |
| blind_astra | blind_astra | 0.473 | 1 |
| blind_astra | blind_opus | 0.628 | 0 |
| blind_astra | blind_sol | 0.644 | 1 |
| blind_astra | cheap_drill_lock | 0.628 | 0 |
| blind_astra | deadline_sniper | 0.628 | 0 |
| blind_astra | edge_headroom | 0.504 | 0 |
| blind_astra | edge_priority_ladder | 0.628 | 0 |
| blind_astra | edge_refinance_portfolio | 0.151 | 1 |
| blind_astra | edge_runway | 0.628 | 0 |
| blind_astra | edge_sister_quote | 0.628 | 0 |
| blind_astra | edge_wallet_option | 0.628 | 0 |
| blind_astra | g0ac21416d5c3 | 0.628 | 0 |
| blind_astra | g7e002d7fddb0 | 0.628 | 0 |
| blind_astra | g813c947fd84b | 0.628 | 0 |
| blind_astra | g9e297a1a164a | 0.628 | 0 |
| blind_astra | gab53bdf37914 | 0.490 | 0 |
| blind_astra | gb56104d001da | 0.628 | 0 |
| blind_astra | gc9afee9f5535 | 0.408 | 1 |
| blind_astra | gd7a3128c7441 | 0.628 | 0 |
| blind_astra | gf921b666da2f | 0.628 | 0 |
| blind_astra | gfd7f56c3fba2 | 0.628 | 0 |
| blind_astra | idle | 0.628 | 0 |
| blind_astra | ours | 0.479 | 1 |
| blind_astra | price_dumper | 0.628 | 0 |
| blind_astra | reference | 2.000 | 1 |
| blind_astra | rival_best | 0.243 | 1 |
| blind_opus | anti_auction_cap | 0.174 | 0 |
| blind_opus | anti_auction_cap@manifest | 0.174 | 0 |
| blind_opus | anti_capacity | 0.174 | 0 |
| blind_opus | anti_demand_band | 0.174 | 0 |
| blind_opus | anti_dump | 0.174 | 0 |
| blind_opus | anti_dump@manifest | 0.174 | 0 |
| blind_opus | anti_parallel_fallback | 0.174 | 0 |
| blind_opus | anti_price_signal | 0.174 | 0 |
| blind_opus | anti_qualification | 0.174 | 0 |
| blind_opus | anti_queue | 0.174 | 0 |
| blind_opus | anti_queue@manifest | 0.174 | 0 |
| blind_opus | anti_rating | 0.174 | 0 |
| blind_opus | blind_astra | 0.350 | 1 |
| blind_opus | blind_opus | 0.174 | 0 |
| blind_opus | blind_sol | 0.003 | 1 |
| blind_opus | cheap_drill_lock | 0.174 | 0 |
| blind_opus | deadline_sniper | 0.174 | 0 |
| blind_opus | edge_headroom | 0.157 | 0 |
| blind_opus | edge_priority_ladder | 0.174 | 0 |
| blind_opus | edge_refinance_portfolio | 0.092 | 1 |
| blind_opus | edge_runway | 0.174 | 0 |
| blind_opus | edge_sister_quote | 0.174 | 0 |
| blind_opus | edge_wallet_option | 0.174 | 0 |
| blind_opus | g0ac21416d5c3 | 0.174 | 0 |
| blind_opus | g7e002d7fddb0 | 0.174 | 0 |
| blind_opus | g813c947fd84b | 0.174 | 0 |
| blind_opus | g9e297a1a164a | 0.174 | 0 |
| blind_opus | gab53bdf37914 | 0.155 | 0 |
| blind_opus | gb56104d001da | 0.174 | 0 |
| blind_opus | gc9afee9f5535 | 0.214 | 1 |
| blind_opus | gd7a3128c7441 | 0.174 | 0 |
| blind_opus | gf921b666da2f | 0.174 | 0 |
| blind_opus | gfd7f56c3fba2 | 0.174 | 0 |
| blind_opus | idle | 0.174 | 0 |
| blind_opus | ours | 0.146 | 1 |
| blind_opus | price_dumper | 0.174 | 0 |
| blind_opus | reference | 0.071 | 1 |
| blind_opus | rival_best | 0.343 | 1 |
| blind_sol | anti_auction_cap | 0.741 | 0 |
| blind_sol | anti_auction_cap@manifest | 0.741 | 0 |
| blind_sol | anti_capacity | 0.741 | 0 |
| blind_sol | anti_demand_band | 0.741 | 0 |
| blind_sol | anti_dump | 0.741 | 0 |
| blind_sol | anti_dump@manifest | 0.741 | 0 |
| blind_sol | anti_parallel_fallback | 0.741 | 0 |
| blind_sol | anti_price_signal | 0.741 | 0 |
| blind_sol | anti_qualification | 0.741 | 0 |
| blind_sol | anti_queue | 0.741 | 0 |
| blind_sol | anti_queue@manifest | 0.741 | 0 |
| blind_sol | anti_rating | 0.741 | 0 |
| blind_sol | blind_astra | 0.281 | 1 |
| blind_sol | blind_opus | 0.741 | 0 |
| blind_sol | blind_sol | 0.468 | 1 |
| blind_sol | cheap_drill_lock | 0.741 | 0 |
| blind_sol | deadline_sniper | 0.741 | 0 |
| blind_sol | edge_headroom | 0.669 | 0 |
| blind_sol | edge_priority_ladder | 0.741 | 0 |
| blind_sol | edge_refinance_portfolio | 0.155 | 1 |
| blind_sol | edge_runway | 0.741 | 0 |
| blind_sol | edge_sister_quote | 0.741 | 0 |
| blind_sol | edge_wallet_option | 1.522 | 1 |
| blind_sol | g0ac21416d5c3 | 0.741 | 0 |
| blind_sol | g7e002d7fddb0 | 0.741 | 0 |
| blind_sol | g813c947fd84b | 0.741 | 0 |
| blind_sol | g9e297a1a164a | 0.741 | 0 |
| blind_sol | gab53bdf37914 | 0.661 | 0 |
| blind_sol | gb56104d001da | 0.741 | 0 |
| blind_sol | gc9afee9f5535 | 0.405 | 1 |
| blind_sol | gd7a3128c7441 | 0.741 | 0 |
| blind_sol | gf921b666da2f | 0.741 | 0 |
| blind_sol | gfd7f56c3fba2 | 0.741 | 0 |
| blind_sol | idle | 0.741 | 0 |
| blind_sol | ours | 0.832 | 1 |
| blind_sol | price_dumper | 0.741 | 0 |
| blind_sol | reference | 2.000 | 1 |
| blind_sol | rival_best | 0.264 | 1 |
| deadline_sniper | anti_auction_cap | 2.000 | 0 |
| deadline_sniper | anti_auction_cap@manifest | 2.000 | 0 |
| deadline_sniper | anti_capacity | 2.000 | 0 |
| deadline_sniper | anti_demand_band | 2.000 | 0 |
| deadline_sniper | anti_dump | 2.000 | 0 |
| deadline_sniper | anti_dump@manifest | 2.000 | 0 |
| deadline_sniper | anti_parallel_fallback | 2.000 | 0 |
| deadline_sniper | anti_price_signal | 2.000 | 0 |
| deadline_sniper | anti_qualification | 2.000 | 0 |
| deadline_sniper | anti_queue | 2.000 | 0 |
| deadline_sniper | anti_queue@manifest | 2.000 | 0 |
| deadline_sniper | anti_rating | 2.000 | 0 |
| deadline_sniper | blind_astra | 2.000 | 0 |
| deadline_sniper | blind_opus | 2.000 | 0 |
| deadline_sniper | blind_sol | 2.000 | 0 |
| deadline_sniper | cheap_drill_lock | 2.000 | 0 |
| deadline_sniper | deadline_sniper | 2.000 | 0 |
| deadline_sniper | edge_headroom | 2.000 | 0 |
| deadline_sniper | edge_priority_ladder | 2.000 | 0 |
| deadline_sniper | edge_refinance_portfolio | 2.000 | 0 |
| deadline_sniper | edge_runway | 2.000 | 0 |
| deadline_sniper | edge_sister_quote | 2.000 | 0 |
| deadline_sniper | edge_wallet_option | 2.000 | 0 |
| deadline_sniper | g0ac21416d5c3 | 2.000 | 0 |
| deadline_sniper | g7e002d7fddb0 | 2.000 | 0 |
| deadline_sniper | g813c947fd84b | 2.000 | 0 |
| deadline_sniper | g9e297a1a164a | 2.000 | 0 |
| deadline_sniper | gab53bdf37914 | 2.000 | 0 |
| deadline_sniper | gb56104d001da | 2.000 | 0 |
| deadline_sniper | gc9afee9f5535 | 2.000 | 0 |
| deadline_sniper | gd7a3128c7441 | 2.000 | 0 |
| deadline_sniper | gf921b666da2f | 2.000 | 0 |
| deadline_sniper | gfd7f56c3fba2 | 2.000 | 0 |
| deadline_sniper | idle | 2.000 | 0 |
| deadline_sniper | ours | 2.000 | 0 |
| deadline_sniper | price_dumper | 2.000 | 1 |
| deadline_sniper | reference | 2.000 | 0 |
| deadline_sniper | rival_best | 2.000 | 0 |
| edge_refinance_portfolio | anti_auction_cap | 0.970 | 0 |
| edge_refinance_portfolio | anti_auction_cap@manifest | 0.970 | 0 |
| edge_refinance_portfolio | anti_capacity | 0.970 | 0 |
| edge_refinance_portfolio | anti_demand_band | 0.970 | 0 |
| edge_refinance_portfolio | anti_dump | 0.970 | 0 |
| edge_refinance_portfolio | anti_dump@manifest | 0.970 | 0 |
| edge_refinance_portfolio | anti_parallel_fallback | 0.970 | 0 |
| edge_refinance_portfolio | anti_price_signal | 0.970 | 0 |
| edge_refinance_portfolio | anti_qualification | 0.970 | 0 |
| edge_refinance_portfolio | anti_queue | 0.970 | 0 |
| edge_refinance_portfolio | anti_queue@manifest | 0.970 | 0 |
| edge_refinance_portfolio | anti_rating | 0.970 | 0 |
| edge_refinance_portfolio | blind_astra | 1.238 | 1 |
| edge_refinance_portfolio | blind_opus | 0.970 | 0 |
| edge_refinance_portfolio | blind_sol | 1.659 | 1 |
| edge_refinance_portfolio | cheap_drill_lock | 0.970 | 0 |
| edge_refinance_portfolio | deadline_sniper | 0.970 | 0 |
| edge_refinance_portfolio | edge_headroom | 0.970 | 0 |
| edge_refinance_portfolio | edge_priority_ladder | 0.970 | 0 |
| edge_refinance_portfolio | edge_refinance_portfolio | 0.031 | 1 |
| edge_refinance_portfolio | edge_runway | 0.970 | 0 |
| edge_refinance_portfolio | edge_sister_quote | 0.970 | 0 |
| edge_refinance_portfolio | edge_wallet_option | 0.970 | 0 |
| edge_refinance_portfolio | g0ac21416d5c3 | 0.970 | 0 |
| edge_refinance_portfolio | g7e002d7fddb0 | 0.970 | 0 |
| edge_refinance_portfolio | g813c947fd84b | 0.970 | 0 |
| edge_refinance_portfolio | g9e297a1a164a | 0.970 | 0 |
| edge_refinance_portfolio | gab53bdf37914 | 0.970 | 0 |
| edge_refinance_portfolio | gb56104d001da | 0.970 | 0 |
| edge_refinance_portfolio | gc9afee9f5535 | 0.747 | 1 |
| edge_refinance_portfolio | gd7a3128c7441 | 0.970 | 0 |
| edge_refinance_portfolio | gf921b666da2f | 0.970 | 0 |
| edge_refinance_portfolio | gfd7f56c3fba2 | 0.970 | 0 |
| edge_refinance_portfolio | idle | 0.970 | 0 |
| edge_refinance_portfolio | ours | 0.170 | 1 |
| edge_refinance_portfolio | price_dumper | 0.970 | 0 |
| edge_refinance_portfolio | reference | 2.000 | 1 |
| edge_refinance_portfolio | rival_best | 0.942 | 1 |
| gc9afee9f5535 | anti_auction_cap | 0.814 | 1 |
| gc9afee9f5535 | anti_auction_cap@manifest | 1.033 | 1 |
| gc9afee9f5535 | anti_capacity | 2.000 | 1 |
| gc9afee9f5535 | anti_demand_band | 0.911 | 1 |
| gc9afee9f5535 | anti_dump | 0.327 | 1 |
| gc9afee9f5535 | anti_dump@manifest | 0.773 | 1 |
| gc9afee9f5535 | anti_parallel_fallback | 0.856 | 1 |
| gc9afee9f5535 | anti_price_signal | 0.668 | 1 |
| gc9afee9f5535 | anti_qualification | 1.130 | 1 |
| gc9afee9f5535 | anti_queue | 1.184 | 1 |
| gc9afee9f5535 | anti_queue@manifest | 1.472 | 1 |
| gc9afee9f5535 | anti_rating | 0.863 | 1 |
| gc9afee9f5535 | blind_astra | 1.247 | 2 |
| gc9afee9f5535 | blind_opus | 2.000 | 1 |
| gc9afee9f5535 | blind_sol | 1.333 | 2 |
| gc9afee9f5535 | cheap_drill_lock | 1.122 | 0 |
| gc9afee9f5535 | deadline_sniper | 1.122 | 0 |
| gc9afee9f5535 | edge_headroom | 0.524 | 0 |
| gc9afee9f5535 | edge_priority_ladder | 1.122 | 0 |
| gc9afee9f5535 | edge_refinance_portfolio | 0.131 | 2 |
| gc9afee9f5535 | edge_runway | 1.122 | 0 |
| gc9afee9f5535 | edge_sister_quote | 1.122 | 0 |
| gc9afee9f5535 | edge_wallet_option | 1.122 | 0 |
| gc9afee9f5535 | g0ac21416d5c3 | 2.000 | 1 |
| gc9afee9f5535 | g7e002d7fddb0 | 1.995 | 1 |
| gc9afee9f5535 | g813c947fd84b | 0.678 | 1 |
| gc9afee9f5535 | g9e297a1a164a | 1.399 | 1 |
| gc9afee9f5535 | gab53bdf37914 | 1.336 | 1 |
| gc9afee9f5535 | gb56104d001da | 0.258 | 1 |
| gc9afee9f5535 | gc9afee9f5535 | 0.533 | 2 |
| gc9afee9f5535 | gd7a3128c7441 | 0.916 | 1 |
| gc9afee9f5535 | gf921b666da2f | 0.923 | 1 |
| gc9afee9f5535 | gfd7f56c3fba2 | 2.000 | 1 |
| gc9afee9f5535 | idle | 1.122 | 0 |
| gc9afee9f5535 | ours | 0.168 | 2 |
| gc9afee9f5535 | price_dumper | 1.122 | 0 |
| gc9afee9f5535 | reference | 2.000 | 2 |
| gc9afee9f5535 | rival_best | 0.919 | 2 |
| gf921b666da2f | anti_auction_cap | 0.770 | 0 |
| gf921b666da2f | anti_auction_cap@manifest | 0.770 | 0 |
| gf921b666da2f | anti_capacity | 0.770 | 0 |
| gf921b666da2f | anti_demand_band | 0.770 | 0 |
| gf921b666da2f | anti_dump | 0.770 | 0 |
| gf921b666da2f | anti_dump@manifest | 0.770 | 0 |
| gf921b666da2f | anti_parallel_fallback | 0.770 | 0 |
| gf921b666da2f | anti_price_signal | 0.770 | 0 |
| gf921b666da2f | anti_qualification | 0.770 | 0 |
| gf921b666da2f | anti_queue | 0.770 | 0 |
| gf921b666da2f | anti_queue@manifest | 0.770 | 0 |
| gf921b666da2f | anti_rating | 0.770 | 0 |
| gf921b666da2f | blind_astra | 0.418 | 1 |
| gf921b666da2f | blind_opus | 0.770 | 0 |
| gf921b666da2f | blind_sol | 1.819 | 1 |
| gf921b666da2f | cheap_drill_lock | 0.770 | 0 |
| gf921b666da2f | deadline_sniper | 0.770 | 0 |
| gf921b666da2f | edge_headroom | 0.529 | 0 |
| gf921b666da2f | edge_priority_ladder | 0.770 | 0 |
| gf921b666da2f | edge_refinance_portfolio | 0.009 | 1 |
| gf921b666da2f | edge_runway | 0.770 | 0 |
| gf921b666da2f | edge_sister_quote | 0.770 | 0 |
| gf921b666da2f | edge_wallet_option | 0.770 | 0 |
| gf921b666da2f | g0ac21416d5c3 | 0.770 | 0 |
| gf921b666da2f | g7e002d7fddb0 | 0.770 | 0 |
| gf921b666da2f | g813c947fd84b | 0.770 | 0 |
| gf921b666da2f | g9e297a1a164a | 0.770 | 0 |
| gf921b666da2f | gab53bdf37914 | 0.502 | 0 |
| gf921b666da2f | gb56104d001da | 0.770 | 0 |
| gf921b666da2f | gc9afee9f5535 | 0.273 | 1 |
| gf921b666da2f | gd7a3128c7441 | 0.770 | 0 |
| gf921b666da2f | gf921b666da2f | 0.770 | 0 |
| gf921b666da2f | gfd7f56c3fba2 | 0.770 | 0 |
| gf921b666da2f | idle | 0.770 | 0 |
| gf921b666da2f | ours | 0.477 | 1 |
| gf921b666da2f | price_dumper | 0.770 | 0 |
| gf921b666da2f | reference | 2.000 | 1 |
| gf921b666da2f | rival_best | 0.394 | 1 |
| gfd7f56c3fba2 | anti_auction_cap | 0.015 | 0 |
| gfd7f56c3fba2 | anti_auction_cap@manifest | 0.015 | 0 |
| gfd7f56c3fba2 | anti_capacity | 0.015 | 0 |
| gfd7f56c3fba2 | anti_demand_band | 0.015 | 0 |
| gfd7f56c3fba2 | anti_dump | 0.015 | 0 |
| gfd7f56c3fba2 | anti_dump@manifest | 0.015 | 0 |
| gfd7f56c3fba2 | anti_parallel_fallback | 0.015 | 0 |
| gfd7f56c3fba2 | anti_price_signal | 0.015 | 0 |
| gfd7f56c3fba2 | anti_qualification | 0.015 | 0 |
| gfd7f56c3fba2 | anti_queue | 0.015 | 0 |
| gfd7f56c3fba2 | anti_queue@manifest | 0.015 | 0 |
| gfd7f56c3fba2 | anti_rating | 0.015 | 0 |
| gfd7f56c3fba2 | blind_astra | 0.015 | 0 |
| gfd7f56c3fba2 | blind_opus | 0.015 | 0 |
| gfd7f56c3fba2 | blind_sol | 0.015 | 0 |
| gfd7f56c3fba2 | cheap_drill_lock | 0.015 | 0 |
| gfd7f56c3fba2 | deadline_sniper | 0.015 | 0 |
| gfd7f56c3fba2 | edge_headroom | 0.015 | 0 |
| gfd7f56c3fba2 | edge_priority_ladder | 0.015 | 0 |
| gfd7f56c3fba2 | edge_refinance_portfolio | 0.015 | 0 |
| gfd7f56c3fba2 | edge_runway | 0.015 | 1 |
| gfd7f56c3fba2 | edge_sister_quote | 0.015 | 0 |
| gfd7f56c3fba2 | edge_wallet_option | 0.015 | 0 |
| gfd7f56c3fba2 | g0ac21416d5c3 | 0.015 | 0 |
| gfd7f56c3fba2 | g7e002d7fddb0 | 0.015 | 0 |
| gfd7f56c3fba2 | g813c947fd84b | 0.015 | 0 |
| gfd7f56c3fba2 | g9e297a1a164a | 0.015 | 0 |
| gfd7f56c3fba2 | gab53bdf37914 | 0.015 | 0 |
| gfd7f56c3fba2 | gb56104d001da | 0.015 | 0 |
| gfd7f56c3fba2 | gc9afee9f5535 | 0.015 | 0 |
| gfd7f56c3fba2 | gd7a3128c7441 | 0.015 | 0 |
| gfd7f56c3fba2 | gf921b666da2f | 0.015 | 0 |
| gfd7f56c3fba2 | gfd7f56c3fba2 | 0.015 | 0 |
| gfd7f56c3fba2 | idle | 0.015 | 0 |
| gfd7f56c3fba2 | ours | 0.015 | 0 |
| gfd7f56c3fba2 | price_dumper | 0.015 | 0 |
| gfd7f56c3fba2 | reference | 0.015 | 0 |
| gfd7f56c3fba2 | rival_best | 0.015 | 0 |
| idle | anti_auction_cap | 0.028 | 0 |
| idle | anti_auction_cap@manifest | 0.028 | 0 |
| idle | anti_capacity | 0.028 | 0 |
| idle | anti_demand_band | 0.028 | 0 |
| idle | anti_dump | 0.028 | 0 |
| idle | anti_dump@manifest | 0.028 | 0 |
| idle | anti_parallel_fallback | 0.028 | 0 |
| idle | anti_price_signal | 0.028 | 0 |
| idle | anti_qualification | 0.028 | 0 |
| idle | anti_queue | 0.028 | 0 |
| idle | anti_queue@manifest | 0.028 | 0 |
| idle | anti_rating | 0.028 | 0 |
| idle | blind_astra | 0.028 | 0 |
| idle | blind_opus | 0.028 | 0 |
| idle | blind_sol | 0.028 | 0 |
| idle | cheap_drill_lock | 0.028 | 1 |
| idle | deadline_sniper | 0.028 | 0 |
| idle | edge_headroom | 0.028 | 0 |
| idle | edge_priority_ladder | 0.028 | 0 |
| idle | edge_refinance_portfolio | 0.028 | 0 |
| idle | edge_runway | 0.028 | 0 |
| idle | edge_sister_quote | 0.028 | 0 |
| idle | edge_wallet_option | 0.028 | 0 |
| idle | g0ac21416d5c3 | 0.028 | 0 |
| idle | g7e002d7fddb0 | 0.028 | 0 |
| idle | g813c947fd84b | 0.028 | 0 |
| idle | g9e297a1a164a | 0.028 | 0 |
| idle | gab53bdf37914 | 0.028 | 0 |
| idle | gb56104d001da | 0.028 | 0 |
| idle | gc9afee9f5535 | 0.028 | 0 |
| idle | gd7a3128c7441 | 0.028 | 0 |
| idle | gf921b666da2f | 0.028 | 0 |
| idle | gfd7f56c3fba2 | 0.028 | 0 |
| idle | idle | 0.028 | 0 |
| idle | ours | 0.028 | 0 |
| idle | price_dumper | 0.028 | 0 |
| idle | reference | 0.028 | 0 |
| idle | rival_best | 0.028 | 0 |
| ours | anti_auction_cap | 0.928 | 0 |
| ours | anti_auction_cap@manifest | 0.928 | 0 |
| ours | anti_capacity | 0.928 | 0 |
| ours | anti_demand_band | 0.928 | 0 |
| ours | anti_dump | 0.928 | 0 |
| ours | anti_dump@manifest | 0.928 | 0 |
| ours | anti_parallel_fallback | 0.928 | 0 |
| ours | anti_price_signal | 0.928 | 0 |
| ours | anti_qualification | 0.928 | 0 |
| ours | anti_queue | 0.928 | 0 |
| ours | anti_queue@manifest | 0.928 | 0 |
| ours | anti_rating | 0.928 | 0 |
| ours | blind_astra | 1.182 | 1 |
| ours | blind_opus | 0.928 | 0 |
| ours | blind_sol | 1.315 | 1 |
| ours | cheap_drill_lock | 0.928 | 0 |
| ours | deadline_sniper | 0.928 | 0 |
| ours | edge_headroom | 0.640 | 0 |
| ours | edge_priority_ladder | 0.928 | 0 |
| ours | edge_refinance_portfolio | 0.093 | 1 |
| ours | edge_runway | 0.928 | 0 |
| ours | edge_sister_quote | 0.928 | 0 |
| ours | edge_wallet_option | 0.928 | 0 |
| ours | g0ac21416d5c3 | 0.928 | 0 |
| ours | g7e002d7fddb0 | 0.928 | 0 |
| ours | g813c947fd84b | 0.928 | 0 |
| ours | g9e297a1a164a | 0.928 | 0 |
| ours | gab53bdf37914 | 0.609 | 0 |
| ours | gb56104d001da | 0.928 | 0 |
| ours | gc9afee9f5535 | 0.891 | 1 |
| ours | gd7a3128c7441 | 0.928 | 0 |
| ours | gf921b666da2f | 0.928 | 0 |
| ours | gfd7f56c3fba2 | 0.928 | 0 |
| ours | idle | 0.928 | 0 |
| ours | ours | 0.162 | 1 |
| ours | price_dumper | 0.928 | 0 |
| ours | reference | 2.000 | 1 |
| ours | rival_best | 0.853 | 1 |
| price_dumper | anti_auction_cap | 0.000 | 0 |
| price_dumper | anti_auction_cap@manifest | 0.000 | 0 |
| price_dumper | anti_capacity | 0.000 | 0 |
| price_dumper | anti_demand_band | 0.000 | 0 |
| price_dumper | anti_dump | 0.000 | 0 |
| price_dumper | anti_dump@manifest | 0.000 | 0 |
| price_dumper | anti_parallel_fallback | 0.000 | 0 |
| price_dumper | anti_price_signal | 0.000 | 0 |
| price_dumper | anti_qualification | 0.000 | 0 |
| price_dumper | anti_queue | 0.000 | 0 |
| price_dumper | anti_queue@manifest | 0.000 | 0 |
| price_dumper | anti_rating | 0.000 | 0 |
| price_dumper | blind_astra | 0.000 | 0 |
| price_dumper | blind_opus | 0.000 | 0 |
| price_dumper | blind_sol | 0.000 | 0 |
| price_dumper | cheap_drill_lock | 0.000 | 0 |
| price_dumper | deadline_sniper | 0.000 | 0 |
| price_dumper | edge_headroom | 0.000 | 0 |
| price_dumper | edge_priority_ladder | 0.000 | 0 |
| price_dumper | edge_refinance_portfolio | 0.000 | 0 |
| price_dumper | edge_runway | 0.000 | 0 |
| price_dumper | edge_sister_quote | 0.000 | 1 |
| price_dumper | edge_wallet_option | 0.000 | 0 |
| price_dumper | g0ac21416d5c3 | 0.000 | 0 |
| price_dumper | g7e002d7fddb0 | 0.000 | 0 |
| price_dumper | g813c947fd84b | 0.000 | 0 |
| price_dumper | g9e297a1a164a | 0.000 | 0 |
| price_dumper | gab53bdf37914 | 0.000 | 0 |
| price_dumper | gb56104d001da | 0.000 | 0 |
| price_dumper | gc9afee9f5535 | 0.000 | 0 |
| price_dumper | gd7a3128c7441 | 0.000 | 0 |
| price_dumper | gf921b666da2f | 0.000 | 0 |
| price_dumper | gfd7f56c3fba2 | 0.000 | 0 |
| price_dumper | idle | 0.000 | 0 |
| price_dumper | ours | 0.000 | 0 |
| price_dumper | price_dumper | 0.000 | 0 |
| price_dumper | reference | 0.000 | 0 |
| price_dumper | rival_best | 0.000 | 0 |
| reference | anti_auction_cap | 0.174 | 0 |
| reference | anti_auction_cap@manifest | 0.174 | 0 |
| reference | anti_capacity | 0.174 | 0 |
| reference | anti_demand_band | 0.174 | 0 |
| reference | anti_dump | 0.174 | 0 |
| reference | anti_dump@manifest | 0.174 | 0 |
| reference | anti_parallel_fallback | 0.174 | 0 |
| reference | anti_price_signal | 0.174 | 0 |
| reference | anti_qualification | 0.174 | 0 |
| reference | anti_queue | 0.174 | 0 |
| reference | anti_queue@manifest | 0.174 | 0 |
| reference | anti_rating | 0.174 | 0 |
| reference | blind_astra | 0.027 | 1 |
| reference | blind_opus | 0.174 | 0 |
| reference | blind_sol | 0.041 | 1 |
| reference | cheap_drill_lock | 0.174 | 0 |
| reference | deadline_sniper | 0.174 | 0 |
| reference | edge_headroom | 0.109 | 0 |
| reference | edge_priority_ladder | 0.174 | 0 |
| reference | edge_refinance_portfolio | 0.035 | 1 |
| reference | edge_runway | 0.174 | 0 |
| reference | edge_sister_quote | 0.174 | 0 |
| reference | edge_wallet_option | 0.174 | 0 |
| reference | g0ac21416d5c3 | 0.174 | 0 |
| reference | g7e002d7fddb0 | 0.174 | 0 |
| reference | g813c947fd84b | 0.174 | 0 |
| reference | g9e297a1a164a | 0.174 | 0 |
| reference | gab53bdf37914 | 0.102 | 0 |
| reference | gb56104d001da | 0.174 | 0 |
| reference | gc9afee9f5535 | 0.051 | 1 |
| reference | gd7a3128c7441 | 0.174 | 0 |
| reference | gf921b666da2f | 0.174 | 0 |
| reference | gfd7f56c3fba2 | 0.174 | 0 |
| reference | idle | 0.174 | 0 |
| reference | ours | 0.035 | 1 |
| reference | price_dumper | 0.174 | 0 |
| reference | reference | 1.000 | 1 |
| reference | rival_best | 0.030 | 1 |
| rival_best | anti_auction_cap | 1.017 | 0 |
| rival_best | anti_auction_cap@manifest | 1.017 | 0 |
| rival_best | anti_capacity | 1.017 | 0 |
| rival_best | anti_demand_band | 1.017 | 0 |
| rival_best | anti_dump | 1.017 | 0 |
| rival_best | anti_dump@manifest | 1.017 | 0 |
| rival_best | anti_parallel_fallback | 1.017 | 0 |
| rival_best | anti_price_signal | 1.017 | 0 |
| rival_best | anti_qualification | 1.017 | 0 |
| rival_best | anti_queue | 1.017 | 0 |
| rival_best | anti_queue@manifest | 1.017 | 0 |
| rival_best | anti_rating | 1.017 | 0 |
| rival_best | blind_astra | 0.787 | 1 |
| rival_best | blind_opus | 1.017 | 0 |
| rival_best | blind_sol | 1.557 | 1 |
| rival_best | cheap_drill_lock | 1.017 | 0 |
| rival_best | deadline_sniper | 1.017 | 0 |
| rival_best | edge_headroom | 1.012 | 0 |
| rival_best | edge_priority_ladder | 1.017 | 0 |
| rival_best | edge_refinance_portfolio | 0.386 | 1 |
| rival_best | edge_runway | 1.017 | 0 |
| rival_best | edge_sister_quote | 1.017 | 0 |
| rival_best | edge_wallet_option | 1.017 | 0 |
| rival_best | g0ac21416d5c3 | 1.017 | 0 |
| rival_best | g7e002d7fddb0 | 1.017 | 0 |
| rival_best | g813c947fd84b | 1.017 | 0 |
| rival_best | g9e297a1a164a | 1.017 | 0 |
| rival_best | gab53bdf37914 | 1.011 | 0 |
| rival_best | gb56104d001da | 1.017 | 0 |
| rival_best | gc9afee9f5535 | 1.491 | 1 |
| rival_best | gd7a3128c7441 | 1.017 | 0 |
| rival_best | gf921b666da2f | 1.017 | 0 |
| rival_best | gfd7f56c3fba2 | 1.017 | 0 |
| rival_best | idle | 1.017 | 0 |
| rival_best | ours | 0.815 | 1 |
| rival_best | price_dumper | 1.017 | 0 |
| rival_best | reference | 2.000 | 1 |
| rival_best | rival_best | 0.083 | 1 |

## Hackathon population scenarios

| Generated roster | Focal strategy | Fitted ratio | Seats with measured resident exposure |
|---|---|---|---|
| blind | anti_auction_cap@manifest | 0.492 | 0/19 |
| blind | blind_astra | 0.576 | 13/19 |
| blind | blind_opus | 0.185 | 13/19 |
| blind | blind_sol | 0.486 | 13/19 |
| blind | deadline_sniper | 2.000 | 0/19 |
| blind | edge_refinance_portfolio | 1.286 | 13/19 |
| blind | gc9afee9f5535 | 1.512 | 19/19 |
| blind | gf921b666da2f | 0.971 | 13/19 |
| blind | gfd7f56c3fba2 | 0.015 | 0/19 |
| blind | idle | 0.028 | 0/19 |
| blind | ours | 1.144 | 13/19 |
| blind | price_dumper | 0.000 | 0/19 |
| blind | reference | 0.078 | 13/19 |
| blind | rival_best | 1.103 | 13/19 |
| weak | anti_auction_cap@manifest | — | 0/19 |
| weak | blind_astra | — | 5/19 |
| weak | blind_opus | — | 5/19 |
| weak | blind_sol | — | 5/19 |
| weak | deadline_sniper | — | 0/19 |
| weak | edge_refinance_portfolio | — | 5/19 |
| weak | gc9afee9f5535 | — | 6/19 |
| weak | gf921b666da2f | — | 5/19 |
| weak | gfd7f56c3fba2 | — | 0/19 |
| weak | idle | — | 0/19 |
| weak | ours | — | 5/19 |
| weak | price_dumper | — | 0/19 |
| weak | reference | — | 5/19 |
| weak | rival_best | — | 5/19 |
| mixed | anti_auction_cap@manifest | — | 0/19 |
| mixed | blind_astra | — | 8/19 |
| mixed | blind_opus | — | 8/19 |
| mixed | blind_sol | — | 8/19 |
| mixed | deadline_sniper | — | 1/19 |
| mixed | edge_refinance_portfolio | — | 8/19 |
| mixed | gc9afee9f5535 | — | 11/19 |
| mixed | gf921b666da2f | — | 8/19 |
| mixed | gfd7f56c3fba2 | — | 0/19 |
| mixed | idle | — | 0/19 |
| mixed | ours | — | 8/19 |
| mixed | price_dumper | — | 0/19 |
| mixed | reference | — | 8/19 |
| mixed | rival_best | — | 8/19 |
| some hostile | anti_auction_cap@manifest | — | 0/19 |
| some hostile | blind_astra | — | 13/19 |
| some hostile | blind_opus | — | 13/19 |
| some hostile | blind_sol | — | 13/19 |
| some hostile | deadline_sniper | — | 0/19 |
| some hostile | edge_refinance_portfolio | — | 13/19 |
| some hostile | gc9afee9f5535 | — | 15/19 |
| some hostile | gf921b666da2f | — | 13/19 |
| some hostile | gfd7f56c3fba2 | — | 0/19 |
| some hostile | idle | — | 0/19 |
| some hostile | ours | — | 13/19 |
| some hostile | price_dumper | — | 0/19 |
| some hostile | reference | — | 13/19 |
| some hostile | rival_best | — | 13/19 |

The scenario fields use these generated 19-seat compositions. blind – blind_astra × 7, blind_opus × 6, blind_sol × 6. weak – blind_astra × 1, blind_opus × 1, blind_sol × 1, idle × 3, late_starter × 2, monopoly_fixed × 2, random_bot × 3, reference × 3, zone_follower × 3. mixed – blind_astra × 3, blind_opus × 3, blind_sol × 3, idle × 1, late_starter × 1, monopoly_fixed × 1, price_dumper × 1, random_bot × 1, rating_drain × 1, reference × 2, undercutter × 1, zone_follower × 1. some hostile – anti_qualification × 1, auction_whale × 1, blind_astra × 6, blind_opus × 1, blind_sol × 1, idle × 1, late_starter × 1, rating_drain × 1, reference × 1, rival_best × 5.

A mixture prediction weights these coefficients by the 19 residents’ shares. Sparse coefficients shrink toward the invasion estimate or the focal mean.

Replicator shares on the complete measured submatrix (7 strategies): rival_best 37.4%, edge_refinance_portfolio 31.9%, ours 20.0%, gc9afee9f5535 10.6%.

## Auction value model

Ridge fit on 967 rounds across 102 maps. On 186 rounds across 31 held-out maps, mean absolute error 3,064,210 credits, R² 0.643.

The valuation uses public wholesale prices, a 500-tick prior and demand of 1.5 per customer.

## Auction value coefficients

| Observable term | Weight in millions of credits |
|---|---|
| intercept | 0.462 |
| sites | -0.048 |
| customers/500 | -0.611 |
| shelf/1000 | -0.420 |
| capacity/10000 | 0.127 |
| cash/100000 | -2.141 |
| neighbours/10 | 1.458 |
| customers × cash | 1.419 |
| cheapest drill share | 0.570 |
| cheapest price/25 | -2.064 |
| potential margin | 0.303 |
| margin × startup funding | 0.069 |
| margin × shelf cover | 0.745 |
| margin × cheap capacity | 0.274 |
| margin / (1 + neighbours) | -0.493 |
| mean close / starting cash | 2.235 |
| cannot fund two units | -7.737 |

## Auction cap trials

| Strategy | First cap/cash | Second cap/cash | Value cutoff | Deadline guard (ms) | Paired predicted hindsight loss |
|---|---|---|---|---|---|
| g88a289b27939 | 0.23 | 0.42 | 0.9 | 150 | 367173 |
| g417c8832a688 | 0.47 | 0.43 | 0.9 | 150 | 684367 |
| g46c757c04086 | 0.48 | 0.22 | 0.9 | 700 | 737251 |
| gdac7c37e11fa | 0.43 | 0.4185 | 0.9 | 150 | 804787 |
| g6fd72425ecb2 | 0.5 | 0.4145 | 0.4 | 450 | 1061776 |
| ga2ec36eb998f | 0.68 | 0.17 | 0.5 | 150 | 1256322 |
| g78d66f9f7ba7 | 0.86 | 0.32 | 1.0 | 250 | 1263606 |
| g88891c978041 | 0.88 | 0.91 | 1.0 | 150 | 1338189 |
| ged6cd36bc943 | 0.87 | 0.11 | 1.0 | 150 | 1338189 |
| ge7fb2bb2473f | 0.86 | 0.04 | 0.6 | 250 | 1458847 |
| gafc5a0762582 | 0.37 | 0.51 | 1.0 | 450 | 1658251 |
| g14ca00842ea9 | 0.62 | 0.31 | 1.0 | 700 | 1835704 |
| g6372a25fa4ef | 0.22 | 0.63 | 0.9 | 700 | 2027054 |
| gdd5faa855f66 | 0.34 | 0.13 | 0.8 | 100 | 2053883 |
| g446d78402e74 | 0.12 | 0.71 | 1.0 | 700 | 2062335 |
| g2e59b9e15b41 | 0.79 | 0.82 | 0.0 | 250 | 2082863 |
| g89d52b0d5a6f | 0.25 | 0.2 | 0.8 | 700 | 2133969 |
| gc6b4972af9e3 | 0.93 | 0.27 | 0.1 | 450 | 2142109 |
| g2e139b3de70a | 0.1 | 0.14 | 0.2 | 100 | 2282258 |
| g0f8452e74522 | 0.14 | 0.56 | 0.2 | 700 | 2334308 |
| g77abe4fde9b8 | 0.73 | 0.02 | 0.9 | 700 | 2406377 |
| gdfd97fc171a5 | 0.03 | 0.4175 | 0.7 | 450 | 2423263 |
| gbce7139c358b | 0.6 | 0.73 | 0.8 | 250 | 2423730 |
| gbf852e79b76f | 0.59 | 0.94 | 0.8 | 250 | 2423730 |
| g3ff5b7b01984 | 0.09 | 0.33 | 0.8 | 250 | 2545354 |
| g8f782552c3df | 0.61 | 0.95 | 1.0 | 250 | 2651003 |
| g0ba2509959a1 | 0.07 | 0.33 | 0.7 | 450 | 2691836 |
| g995bad0bca45 | 0.49 | 0.01 | 0.9 | 100 | 2750981 |
| g5ca134aec1eb | 0.21 | 0.79 | 0.8 | 700 | 2868819 |
| gec017e0c15cf | 0.36 | 0.4125 | 0.3 | 100 | 2871658 |
| g132b369b3223 | 0.82 | 0.15 | 0.6 | 150 | 2968256 |
| gccae5d5ef4a0 | 0.58 | 0.14 | 0.6 | 450 | 2969441 |
| gf2fef4ebe60e | 0.1 | 0.12 | 0.8 | 450 | 3050000 |
| gdfed2a1f828e | 0.32 | 0.43 | 0.3 | 150 | 3129752 |
| g0808f5d8563b | 0.9 | 0.4155 | 0.6 | 100 | 3169269 |
| g111ec827d93f | 0.2 | 0.04 | 0.7 | 700 | 3205901 |
| g9a4ef19d9d57 | 0.11 | 0.92 | 1.0 | 150 | 3430755 |
| g1dc70186c7b5 | 0.32 | 0.55 | 0.6 | 100 | 3431158 |
| g8d9fbd346760 | 0.21 | 0.84 | 0.7 | 450 | 3454466 |
| gf98a364bb18a | 0.75 | 0.4 | 0.0 | 700 | 3466424 |
| g4240c36ac1de | 0.69 | 0.86 | 0.5 | 100 | 3486201 |
| g7390def59a8e | 0.72 | 0.23 | 0.7 | 250 | 3582061 |
| g66a13ce1db5b | 0.15 | 0.08 | 0.3 | 100 | 3666778 |
| ga92f48fbbecf | 0.97 | 0.03 | 0.7 | 150 | 3675912 |
| gd97f1fd299ca | 0.43 | 0.26 | 0.5 | 100 | 3708979 |
| g4c1cdf743b5f | 0.33 | 0.34 | 0.6 | 150 | 3846819 |
| g60d18db7776b | 0.57 | 0.35 | 0.6 | 250 | 3901958 |
| gb42f42e9e130 | 0.19 | 0.25 | 0.5 | 250 | 3902748 |
| g5ebbf8f60eb2 | 0.08 | 0.4165 | 0.8 | 100 | 3964899 |
| gdde5b4204159 | 0.18 | 0.46 | 0.5 | 150 | 3990096 |
| gd75635ef7261 | 0.31 | 0.76 | 0.6 | 450 | 3992587 |
| gc9e1569057c9 | 0.38 | 0.3 | 0.1 | 450 | 4043389 |
| gee893a5e02fc | 0.63 | 0.1 | 0.1 | 250 | 4073625 |
| ge1db5df74f11 | 0.52 | 0.39 | 0.2 | 700 | 4140531 |
| gd15759732b48 | 0.28 | 0.38 | 0.2 | 250 | 4175792 |
| g6ba2923a7e60 | 0.85 | 0.53 | 0.8 | 450 | 4189095 |
| gb8214d330622 | 0.84 | 0.74 | 0.8 | 150 | 4199585 |
| g83310847a64a | 0.3 | 0.97 | 0.4 | 700 | 4233252 |
| gea4da515e37e | 0.17 | 0.67 | 0.3 | 100 | 4260401 |
| g752e266a0fa7 | 0.42 | 0.47 | 0.3 | 450 | 4293011 |
| g566e5491aaf7 | 0.41 | 0.68 | 0.3 | 450 | 4293011 |
| g004c3ff67fc8 | 0.13 | 0.5 | 0.1 | 100 | 4423964 |
| gaef65348e50d | 0.44 | 0.05 | 0.5 | 100 | 4432146 |
| g3b0625f857a0 | 0.53 | 0.18 | 0.2 | 250 | 4621177 |
| g7e6affbbb7b4 | 0.24 | 0.4195 | 0.0 | 450 | 4663723 |
| g58ffd3ced3e8 | 0.67 | 0.27 | 0.3 | 150 | 4833981 |
| g98ebd3095a02 | 0.05 | 0.16 | 0.4 | 250 | 4907894 |
| gb47d9d174af9 | 0.29 | 0.17 | 0.4 | 250 | 4908968 |
| g30f9ed4baf9f | 0.68 | 0.06 | 0.5 | 100 | 4911676 |
| gbb74c50bcac2 | 0.96 | 0.24 | 0.7 | 450 | 4962999 |
| g36c04d437b51 | 0.27 | 0.59 | 0.2 | 250 | 5010913 |
| g459190df54f0 | 0.18 | 0.98 | 0.2 | 150 | 5016526 |
| g1454f22f7c24 | 0.14 | 0.29 | 0.1 | 150 | 5064266 |
| gbcc9507bd8fc | 0.92 | 0.07 | 0.3 | 450 | 5074678 |
| g4897a61fad10 | 0.79 | 0.78 | 0.2 | 450 | 5174677 |
| ge875b4216dd1 | 0.5 | 0.81 | 0.0 | 450 | 5174962 |
| gcb61d682efc5 | 0.94 | 0.66 | 0.5 | 450 | 5180243 |
| gf51ef4d52380 | 0.78 | 0.99 | 0.2 | 700 | 5198822 |
| gfdb0db769048 | 0.77 | 0.4105 | 0.2 | 700 | 5198822 |
| g50ac408f59b2 | 0.07 | 0.75 | 0.6 | 150 | 5207355 |
| g1d317a976a7e | 0.95 | 0.45 | 0.5 | 700 | 5222938 |
| g641f7eba2134 | 0.39 | 0.66 | 0.9 | 100 | 5496263 |
| g6775b2f29b4c | 0.02 | 0.79 | 0.2 | 250 | 5507844 |
| g5e61f51c358d | 0.03 | 0.58 | 0.2 | 250 | 5554123 |
| g25857cf12fc7 | 0.39 | 0.09 | 0.1 | 250 | 5619449 |
| ga417c2a72b8c | 0.04 | 0.37 | 0.4 | 450 | 5725494 |
| gfe19f42cd8dd | 0.51 | 0.6 | 0.0 | 450 | 5815265 |
| gb697ad94f6b6 | 0.93 | 0.4135 | 0.5 | 250 | 6548976 |
| gc12e295e5271 | 0.66 | 0.48 | 0.3 | 100 | 6781467 |
| gb0a699e6ae62 | 0.4 | 0.89 | 0.1 | 250 | 7306668 |
| g0e265aa8e1a1 | 0.75 | 0.61 | 0.0 | 150 | 7316111 |
| g4eeadc92ae66 | 0.76 | 0.4 | 0.0 | 100 | 7332454 |
| g5d127c1c78bb | 0.61 | 0.52 | 1.0 | 100 | 7650859 |
| gbbf7c0c78cb0 | 0.25 | 0.0 | 0.0 | 700 | 8008241 |
| gd23026de64a2 | 0.57 | 0.53 | 1.0 | 150 | 8302187 |
| g4749c8538305 | 0.72 | 0.59 | 0.5 | 450 | 8862235 |
| gf739576b9b8a | 0.46 | 0.64 | 0.7 | 250 | 8910684 |
| g560ed03b8253 | 0.36 | 0.72 | 1.0 | 250 | 8981072 |
| g0b3d572303f4 | 0.45 | 0.85 | 0.7 | 150 | 9004154 |
| ge49935c438c3 | 0.74 | 0.82 | 0.9 | 150 | 9106034 |
| g4ffae8f3a16e | 0.54 | 0.72 | 0.4 | 700 | 9612544 |
| g06184270701f | 0.97 | 0.4115 | 0.1 | 100 | 9754231 |
| gb3bbd15d9ad7 | 0.83 | 0.95 | 0.6 | 700 | 9845866 |
| g31497248a42a | 0.91 | 0.28 | 0.3 | 700 | 9950512 |
| g1c2906cca55b | 0.35 | 0.93 | 0.8 | 700 | 10206583 |
| g604d1bae6124 | 0.56 | 0.56 | 0.4 | 700 | 10522330 |
| gc11baa9a9053 | 0.54 | 0.98 | 0.4 | 150 | 10693237 |
| g81e3b147a615 | 0.55 | 0.77 | 0.4 | 150 | 10694217 |
| gf3b46bc933e4 | 0.98 | 0.83 | 0.9 | 450 | 10952977 |
| gb3184ea7552b | 0.99 | 0.62 | 0.9 | 700 | 10977329 |
| ge2b88542e74b | 0.64 | 0.9 | 0.1 | 100 | 11056041 |
| g9036cb22d428 | 0.65 | 0.69 | 0.1 | 100 | 11082857 |
| g584d8fe96465 | 0.71 | 0.44 | 0.7 | 450 | 11291946 |
| g35582f92f256 | 0.7 | 0.65 | 0.7 | 700 | 11315241 |
| gf95a2d8d5ff4 | 0.16 | 0.88 | 0.3 | 100 | 12077218 |
| gbbfc5bd88ae8 | 0.26 | 0.8 | 0.0 | 700 | 12154804 |
| g5eaf70a084e9 | 0.8 | 0.57 | 0.4 | 150 | 12522434 |
| gc1a67f9f1bda | 0.81 | 0.36 | 0.4 | 100 | 12523987 |
| gb707933de490 | 0.01 | 1.0 | 0.0 | 150 | 12774910 |
| gd3551d15c7d4 | 0.06 | 0.96 | 0.6 | 450 | 12950889 |
| ge4047f00a65a | 0.89 | 0.7 | 0.1 | 700 | 13029300 |
| gaaa091045e43 | 0.9 | 0.49 | 0.1 | 100 | 13034703 |
| g0154efac84db | 0.0 | 0.2 | 0.0 | 100 | 14610178 |
| g15a584c840ee | 1.0 | 0.41 | 0.0 | 250 | 15096088 |

## Bid rule on sampled open lots

| Lots left | Storeless teams | Mean paid so far | Cash | Immediate customer estimate | Sites owned | Sampled cap with smallest predicted regret | Accepted bid | Predicted credit loss |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 61173 | 58315 | 60 | 1 | 32802 | 1 | 948281 |
| 6 | 1 | 52470 | 83998 | 366 | 2 | 11000 | 0 | 0 |
| 6 | 1 | 52470 | 91999 | 366 | 1 | 32000 | 0 | 3220868 |
| 6 | 1 | 52647 | 78000 | 366 | 2 | 12000 | 0 | 5557507 |
| 6 | 1 | 53117 | 62000 | 366 | 2 | 22000 | 0 | 1357083 |
| 6 | 1 | 53392 | 52667 | 366 | 2 | 38000 | 0 | 3628261 |
| 6 | 1 | 54941 | 7999 | 366 | 1 | 3000 | 0 | 9625829 |
| 6 | 1 | 61030 | 121490 | 60 | 0 | 12149 | 12149 | 2399956 |
| 6 | 2 | 52470 | 100000 | 366 | 0 | 4000 | 1 | 11248405 |
| 12 | 5 | 42000 | 57999 | 388 | 1 | 27000 | 0 | 410340 |
| 12 | 6 | 42000 | 100000 | 388 | 0 | 61000 | 61000 | 0 |
| 27 | 18 | 27334 | 99998 | 290 | 2 | 24000 | 0 | 2640749 |
| 27 | 18 | 41000 | 99999 | 290 | 1 | 63000 | 0 | 0 |
| 29 | 11 | 57041 | 100000 | 655 | 0 | 9000 | 0 | 535779 |
| 29 | 11 | 65713 | 100000 | 655 | 0 | 52000 | 52000 | 2152682 |
| 33 | 13 | 84380 | 100000 | 1017 | 0 | 7000 | 0 | 0 |
| 34 | 19 | 1 | 99998 | 690 | 2 | 41250 | 0 | 2754951 |
| 34 | 19 | 1 | 99999 | 690 | 1 | 33000 | 1 | 2415241 |
| 34 | 20 | 0 | 100000 | 690 | 0 | 43000 | 0 | 0 |
| 35 | 18 | 289 | 86535 | 660 | 2 | 25096 | 0 | 4477291 |
| 35 | 19 | 1 | 86535 | 660 | 2 | 5192 | 0 | 4452570 |
| 35 | 19 | 865 | 86537 | 660 | 0 | 19904 | 0 | 0 |

Cap is the configured cash ceiling before slot, affordability and qualification adjustments. Hindsight compares the sampled settings against the same rivals on the same map. It uses out-of-sample-checked predictions.

## Map and hidden-setting sensitivity

| Dimension | Range | Comparable strategies | Common known or varied cases | Leading strategy | Leader ratio |
|---|---|---|---|---|---|
| absent (known) | 0 | 9 | 7 | rival_best | 1.017 |
| absent (known) | 1 | 13 | 3 | gf921b666da2f | 1.536 |
| absent (known) | 2 | 5 | 3 | rival_best | 2.000 |
| auctionRoundDurationSeconds (known) | 10 | 2 | 5 | gc9afee9f5535 | 1.554 |
| auctionRoundDurationSeconds (known) | 3 | 9 | 3 | edge_refinance_portfolio | 0.737 |
| auctionRoundDurationSeconds (known) | 5 | 2 | 4 | gf921b666da2f | 1.420 |
| contractCancelPenaltyPercent | <25.00 | 2 | 2 | gf921b666da2f | 1.701 |
| contractCancelPenaltyPercent | ≥25.00 | 9 | 1 | blind_astra | 2.000 |
| demandElasticityK | <3.10 | 2 | 3 | gf921b666da2f | 1.147 |
| demandElasticityK | ≥3.10 | 13 | 1 | g1a6a710cf863 | 2.000 |
| demandPerCustomer (known) | 1.5 | 2 | 5 | gf921b666da2f | 1.701 |
| demandPerCustomer (known) | 1.66 | 2 | 7 | gc9afee9f5535 | 1.463 |
| demandPerCustomer | <1.65 | 2 | 2 | gf921b666da2f | 0.720 |
| demandPerCustomer | ≥1.65 | 13 | 1 | g1a6a710cf863 | 2.000 |
| exposeQueuedDemand | False | 2 | 3 | gf921b666da2f | 1.147 |
| fulfillmentRewardScale | <0.03 | 4 | 2 | blind_astra | 2.000 |
| fulfillmentRewardScale | ≥0.03 | 4 | 2 | blind_opus | 2.000 |
| fulfillmentTarget | <0.78 | 2 | 2 | gf921b666da2f | 0.720 |
| fulfillmentTarget | ≥0.78 | 13 | 1 | g1a6a710cf863 | 2.000 |
| initialRating | <3.00 | 4 | 2 | blind_astra | 2.000 |
| initialRating | ≥3.00 | 4 | 2 | blind_opus | 2.000 |
| map base_price | <28.50 | 2 | 3 | gc9afee9f5535 | 2.000 |
| map base_price | ≥28.50 | 2 | 3 | gf921b666da2f | 1.203 |
| map capacity_multiplier | <1.62 | 8 | 2 | blind_astra | 2.000 |
| map capacity_multiplier | ≥1.62 | 2 | 4 | gc9afee9f5535 | 1.560 |
| map outposts_per_team | <2.45 | 2 | 6 | gc9afee9f5535 | 1.568 |
| map outposts_per_zone | <6.00 | 2 | 4 | gf921b666da2f | 1.773 |
| map outposts_per_zone | ≥6.00 | 4 | 2 | gc9afee9f5535 | 1.960 |
| map people_per_team | <425.00 | 2 | 3 | gc9afee9f5535 | 1.679 |
| map people_per_team | ≥425.00 | 2 | 3 | gf921b666da2f | 1.697 |
| map population_spread | <0.44 | 13 | 1 | g1a6a710cf863 | 2.000 |
| map population_spread | ≥0.44 | 2 | 5 | gc9afee9f5535 | 1.481 |
| map shelf_remaining_demand_share | <0.49 | 9 | 2 | edge_refinance_portfolio | 1.090 |
| map shelf_remaining_demand_share | ≥0.49 | 2 | 4 | gf921b666da2f | 1.773 |
| map starting_demand_spread | <0.33 | 2 | 3 | gc9afee9f5535 | 1.400 |
| map starting_demand_spread | ≥0.33 | 2 | 3 | gf921b666da2f | 1.903 |
| map supplier_capacity_spread | <0.43 | 8 | 2 | blind_astra | 2.000 |
| map supplier_capacity_spread | ≥0.43 | 2 | 4 | gf921b666da2f | 1.700 |
| map supplier_count | <7.50 | 4 | 2 | gc9afee9f5535 | 1.960 |
| map supplier_count | ≥7.50 | 2 | 4 | gc9afee9f5535 | 1.550 |
| map supplier_price_spread | <0.43 | 4 | 2 | rival_best | 2.000 |
| map supplier_price_spread | ≥0.43 | 2 | 4 | gc9afee9f5535 | 1.560 |
| map two_zone_share | <0.44 | 2 | 3 | gc9afee9f5535 | 2.000 |
| map two_zone_share | ≥0.44 | 2 | 3 | gf921b666da2f | 1.203 |
| maxContractDurationFraction (known) | 0.1 | 2 | 7 | gf921b666da2f | 1.457 |
| maxContractDurationFraction (known) | 0.5 | 9 | 5 | rival_best | 1.250 |
| maxContractDurationFraction | <0.33 | 2 | 3 | gf921b666da2f | 1.147 |
| maxContractDurationFraction | ≥0.33 | 13 | 1 | g1a6a710cf863 | 2.000 |
| maxRating | <5.25 | 2 | 3 | gf921b666da2f | 1.147 |
| maxRating | ≥5.25 | 13 | 1 | g1a6a710cf863 | 2.000 |
| measured map drill capacity / demand (known) | [0, 0.5) | 13 | 2 | ga56510d2f0e6 | 1.458 |
| measured map drill capacity / demand (known) | [0.5, 1) | 0 | 0 | — | — |
| measured map drill capacity / demand (known) | [1, 2) | 2 | 9 | gf921b666da2f | 1.531 |
| measured map drill capacity / demand (known) | [2, ∞) | 9 | 2 | edge_refinance_portfolio | 0.486 |
| measured map drill capacity / demand (varied) | [0, 0.5) | 4 | 1 | gde25b07693aa | 1.590 |
| measured map drill capacity / demand (varied) | [0.5, 1) | 9 | 1 | blind_astra | 2.000 |
| measured map drill capacity / demand (varied) | [1, 2) | 4 | 2 | blind_opus | 2.000 |
| measured map drill capacity / demand (varied) | [2, ∞) | 13 | 1 | g0ac21416d5c3 | 2.000 |
| measured map highest / lowest list price (known) | [0, 1.25) | 2 | 3 | gc9afee9f5535 | 1.213 |
| measured map highest / lowest list price (known) | [1.25, 1.75) | 2 | 6 | gf921b666da2f | 1.731 |
| measured map highest / lowest list price (known) | [1.75, 3) | 2 | 3 | gf921b666da2f | 1.506 |
| measured map highest / lowest list price (known) | [3, ∞) | 5 | 1 | blind_opus | 2.000 |
| measured map highest / lowest list price (varied) | [0, 1.25) | 10 | 1 | edge_refinance_portfolio | 0.846 |
| measured map highest / lowest list price (varied) | [1.25, 1.75) | 4 | 2 | blind_opus | 2.000 |
| measured map highest / lowest list price (varied) | [1.75, 3) | 13 | 1 | g0ac21416d5c3 | 2.000 |
| measured map highest / lowest list price (varied) | [3, ∞) | 4 | 1 | g294f7f881edb | 1.150 |
| measured map outposts in multiple zones (known) | [0, 4) | 9 | 2 | edge_refinance_portfolio | 0.556 |
| measured map outposts in multiple zones (known) | [12, 24) | 2 | 4 | gf921b666da2f | 1.773 |
| measured map outposts in multiple zones (known) | [24, ∞) | 2 | 2 | gc9afee9f5535 | 0.754 |
| measured map outposts in multiple zones (known) | [4, 12) | 2 | 6 | gf921b666da2f | 1.682 |
| measured map outposts in multiple zones (varied) | [0, 4) | 2 | 1 | gc9afee9f5535 | 2.000 |
| measured map outposts in multiple zones (varied) | [12, 24) | 7 | 1 | blind_astra | 0.388 |
| measured map outposts in multiple zones (varied) | [24, ∞) | 13 | 1 | g1a6a710cf863 | 2.000 |
| measured map outposts in multiple zones (varied) | [4, 12) | 4 | 2 | blind_astra | 2.000 |
| measured map shelf per customer (known) | [0, 1) | 8 | 1 | rival_best | 1.001 |
| measured map shelf per customer (known) | [1, 2) | 7 | 1 | gf921b666da2f | 0.898 |
| measured map shelf per customer (known) | [2, 4) | 9 | 6 | edge_refinance_portfolio | 1.007 |
| measured map shelf per customer (known) | [4, ∞) | 2 | 5 | gc9afee9f5535 | 1.766 |
| measured map shelf per customer (varied) | [1, 2) | 2 | 1 | gc9afee9f5535 | 2.000 |
| measured map shelf per customer (varied) | [2, 4) | 2 | 3 | gf921b666da2f | 1.147 |
| measured map shelf per customer (varied) | [4, ∞) | 13 | 1 | g1a6a710cf863 | 2.000 |
| measured map total outposts (known) | [0, 38) | 4 | 1 | blind_astra | 2.000 |
| measured map total outposts (known) | [38, 40) | 2 | 2 | gf921b666da2f | 1.295 |
| measured map total outposts (known) | [40, 41) | 2 | 10 | gf921b666da2f | 1.570 |
| measured map total outposts (known) | [41, ∞) | 0 | 0 | — | — |
| measured map total outposts (varied) | [0, 38) | 4 | 1 | blind_opus | 2.000 |
| measured map total outposts (varied) | [38, 40) | 13 | 1 | g1a6a710cf863 | 2.000 |
| measured map total outposts (varied) | [40, 41) | 2 | 3 | gf921b666da2f | 1.147 |
| measured map total outposts (varied) | [41, ∞) | 13 | 1 | g0ac21416d5c3 | 2.000 |
| minRating | <0.62 | 4 | 2 | blind_opus | 2.000 |
| minRating | ≥0.62 | 2 | 3 | gf921b666da2f | 1.147 |
| playerStoreRevenueSummaryVisibility | False | 4 | 2 | blind_opus | 2.000 |
| playerStoreRevenueSummaryVisibility | True | 2 | 1 | gc9afee9f5535 | 2.000 |
| playerStoreRevenueVisibility | False | 2 | 3 | gf921b666da2f | 1.147 |
| playerSupplierAssociationsVisibility | False | 4 | 2 | blind_opus | 2.000 |
| playerSupplierAssociationsVisibility | True | 2 | 1 | gc9afee9f5535 | 2.000 |
| playingTicks (known) | 300 | 9 | 2 | rival_best | 0.601 |
| playingTicks (known) | 400 | 2 | 5 | gc9afee9f5535 | 1.335 |
| playingTicks (known) | 50 | 4 | 1 | blind_astra | 2.000 |
| playingTicks (known) | 500 | 13 | 4 | ga56510d2f0e6 | 1.555 |
| playingTicks (known) | 600 | 9 | 1 | edge_refinance_portfolio | 1.238 |
| playingTicks (known) | 700 | 2 | 2 | gf921b666da2f | 2.000 |
| publicStoreVisibility | False | 4 | 2 | blind_opus | 2.000 |
| publicStoreVisibility | True | 2 | 1 | gc9afee9f5535 | 2.000 |
| ratingDeltaScale | <0.05 | 2 | 2 | gf921b666da2f | 1.701 |
| ratingDeltaScale | ≥0.05 | 13 | 1 | g0ac21416d5c3 | 2.000 |
| seat (known) | first | 2 | 4 | gc9afee9f5535 | 1.791 |
| seat (known) | last | 2 | 4 | gf921b666da2f | 1.225 |
| seat (known) | seeded | 2 | 4 | gf921b666da2f | 1.647 |
| startingBalance | <105000.00 | 13 | 1 | g1a6a710cf863 | 2.000 |
| startingBalance | ≥105000.00 | 2 | 2 | gf921b666da2f | 1.701 |
| stockoutPenaltyScale | <0.05 | 2 | 2 | gf921b666da2f | 0.720 |
| stockoutPenaltyScale | ≥0.05 | 13 | 1 | g1a6a710cf863 | 2.000 |

## Changes in the leading strategy

| Dimension | First range | First winner | Paired cases | Ratio gain | Second range | Second winner | Paired cases | Ratio gain |
|---|---|---|---|---|---|---|---|---|
| No observations | — | — | — | — | — | — | — | — |

A change requires the two strategies to exchange the lead on common cases in each range, with both paired gains above the noise threshold. Several settings vary together. These associations do not isolate the effect of changing one rule.

## Calibrating the pressure fields

| Resident strategy | Centre vs uniform residents | Measured cells | Reached by pressure fields |
|---|---|---|---|
| anti_auction_cap | 1 | (2, 1, 0) | 1/1 |
| anti_auction_cap@manifest | 1 | (2, 1, 0) | 1/1 |
| anti_capacity | 1 | (2, 1, 0) | 1/1 |
| anti_demand_band | 1 | (2, 1, 0) | 1/1 |
| anti_dump | 1 | (2, 1, 0) | 1/1 |
| anti_dump@manifest | 1 | (3, 1, 0) | 1/1 |
| anti_parallel_fallback | 1 | (2, 1, 0) | 1/1 |
| anti_price_signal | 1 | (2, 1, 0) | 1/1 |
| anti_qualification | 1 | (2, 1, 0) | 1/1 |
| anti_queue | 1 | (2, 1, 0) | 1/1 |
| anti_queue@manifest | 1 | (3, 1, 0) | 1/1 |
| anti_rating | 1 | (2, 1, 0) | 1/1 |
| anti_renewal | 0 | — | 0/0 |
| anti_second_bait | 0 | — | 0/0 |
| anti_tail | 0 | — | 0/0 |
| auction_spoiler | 0 | — | 0/0 |
| auction_whale | 0 | — | 0/0 |
| blind_astra | 2 | (1, 1, 1) | 0/2 |
| blind_opus | 2 | (3, 0, 1), (3, 1, 1) | 1/2 |
| blind_sol | 2 | (1, 1, 1) | 0/2 |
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
| edge_refinance_portfolio | 2 | (2, 1, 0), (3, 1, 0) | 2/2 |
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
| g0ac21416d5c3 | 1 | (1, 1, 0) | 1/1 |
| g7e002d7fddb0 | 1 | (3, 1, 1) | 0/1 |
| g813c947fd84b | 1 | (2, 1, 0) | 1/1 |
| g9e297a1a164a | 1 | (0, 1, 0) | 1/1 |
| gab53bdf37914 | 1 | (3, 1, 1) | 0/1 |
| gb56104d001da | 1 | (3, 1, 1) | 0/1 |
| gc9afee9f5535 | 2 | (2, 1, 0), (3, 1, 0) | 2/2 |
| gd7a3128c7441 | 1 | (0, 1, 1) | 1/1 |
| gf921b666da2f | 2 | (0, 1, 0), (1, 1, 0) | 2/2 |
| gfd7f56c3fba2 | 1 | (3, 1, 0) | 1/1 |
| idle | 0 | — | 0/0 |
| late_starter | 0 | — | 0/0 |
| monopoly_fixed | 0 | — | 0/0 |
| ours | 2 | (2, 1, 0), (3, 1, 0) | 2/2 |
| ours_opus1 | 0 | — | 0/0 |
| ours_v0 | 0 | — | 0/0 |
| ours_v1 | 0 | — | 0/0 |
| ours_v2 | 0 | — | 0/0 |
| parallel_fallback | 0 | — | 0/0 |
| price_dumper | 0 | — | 0/0 |
| random_bot | 0 | — | 0/0 |
| rating_drain | 0 | — | 0/0 |
| rating_raid | 0 | — | 0/0 |
| reference | 2 | (0, 0, 3), (0, 1, 2) | 0/2 |
| reputation_buyer | 0 | — | 0/0 |
| rival_best | 2 | (3, 1, 0) | 2/2 |
| undercutter | 0 | — | 0/0 |
| zone_follower | 0 | — | 0/0 |

## Observable switch rules

| Rule strategy | If observed during play | Use option | Known triplets | Varied triplets | Gain vs base | Gain vs always on | Both gains exceed noise |
|---|---|---|---|---|---|---|---|
| g1a6a710cf863 | neighbors ≥ 7 | cover = high | 4 | 1 | 0.078 | 0.000 | False |
| g2c7d1a956d17 | closing_cash_share ≥ 0.244 | cover = high | 4 | 1 | 0.078 | 0.000 | False |
| g5bf3f7344152 | closing_cash_share ≥ 0.244 | cover = high | 4 | 1 | -0.034 | 0.000 | False |
| g7ce9b091f708 | capacity_per_customer ≥ 1.876 | tail = ordinary | 5 | 1 | -0.001 | 0.040 | False |
| g841d15a36907 | neighbor_quote_over_reference ≥ 0.67 | cover = high | 4 | 1 | 0.055 | -0.023 | False |
| ga1802c568e3e | neighbors ≥ 7 | tail = ordinary | 4 | 1 | -0.050 | 0.001 | False |
| ga56510d2f0e6 | free_capacity_share ≥ 0.787 | tail = ordinary | 5 | 1 | 0.072 | 0.112 | False |
| ge6037c9206bf | neighbors ≥ 7 | cover = high | 4 | 1 | -0.034 | 0.000 | False |

## Paired constant-option contrasts

| Condition | Switch | Option | Pairs | Mean ratio gain | 95% half-width |
|---|---|---|---|---|---|
| No observations | — | — | — | — | — |

## Strategy lookup

| ID | Fixed policy or non-default genes |
|---|---|
| anti_auction_cap@manifest | {"fixed":"anti_auction_cap@manifest"} |
| anti_price_signal | {"fixed":"anti_price_signal"} |
| blind_astra | {"fixed":"blind_astra"} |
| blind_opus | {"fixed":"blind_opus"} |
| blind_sol | {"fixed":"blind_sol"} |
| deadline_sniper | {"fixed":"deadline_sniper"} |
| edge_refinance | {"fixed":"edge_refinance"} |
| edge_refinance_portfolio | {"fixed":"edge_refinance_portfolio"} |
| g004c3ff67fc8 | {"fine":{"bid_guard_ms":100,"first_cap":0.13,"second_cap":0.5,"site_quantile":0.1,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g0154efac84db | {"fine":{"bid_guard_ms":100,"first_cap":0.0,"second_cap":0.2,"site_quantile":0.0,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| g03ab7fe2cb7b | {"genes":{"tail":"sell_down"}} |
| g0605fe721f1a | {"genes":{"sites":"two"}} |
| g06184270701f | {"fine":{"bid_guard_ms":100,"first_cap":0.97,"second_cap":0.4115,"site_quantile":0.1,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g06265f428fd6 | {"genes":{"auction_model":"blind_sol"}} |
| g0743f591c41a | {"genes":{"value":"share"}} |
| g0808f5d8563b | {"fine":{"bid_guard_ms":100,"first_cap":0.9,"second_cap":0.4155,"site_quantile":0.6,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g09771eaecfc9 | {"genes":{"edge_first_till":"on","edge_runway":"on","prepay":"medium","route":"spread","start":"first","term":"short"}} |
| g0a1493e4d657 | {"genes":{"edge_sister_quote":"on"}} |
| g0ac21416d5c3 | {"fine":{"bid_guard_ms":250,"first_cap":0.86,"second_cap":0.32,"site_quantile":1.0,"twin_discount":0.5},"genes":{"bid":"steps","blocked":"wait","contract_split":"release","cover":"high","drill_read":"public_links","edge_coast":"on","edge_first_till":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_release_wave":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","lines":"overlap","miss":"wait","movement":"pulse","plateau":"on","prepay":"medium","price":"premium","route":"spread","start":"first","tail":"ordinary","term":"short","trade_model":"blind_opus","volume":"high"}} |
| g0b3d572303f4 | {"fine":{"bid_guard_ms":150,"first_cap":0.45,"second_cap":0.85,"site_quantile":0.7,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| g0ba2509959a1 | {"fine":{"bid_guard_ms":450,"first_cap":0.07,"second_cap":0.33,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g0db4229948d3 | {"genes":{"price":"undercut"}} |
| g0e265aa8e1a1 | {"fine":{"bid_guard_ms":150,"first_cap":0.75,"second_cap":0.61,"site_quantile":0.0,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g0f66ab93cb13 | {"genes":{"rating":"none"}} |
| g0f8452e74522 | {"fine":{"bid_guard_ms":700,"first_cap":0.14,"second_cap":0.56,"site_quantile":0.2,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| g0f9ca82cf9aa | {"genes":{"offer":"plus_one","prepay":"medium","route":"spread","term":"longest"}} |
| g111ec827d93f | {"fine":{"bid_guard_ms":700,"first_cap":0.2,"second_cap":0.04,"site_quantile":0.7,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g1268421dc304 | {"genes":{"edge_passed_lots":"on"}} |
| g128b5bc9bdbf | {"genes":{"horizon":"infer","tail":"ordinary"}} |
| g132b369b3223 | {"fine":{"bid_guard_ms":150,"first_cap":0.82,"second_cap":0.15,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| g13925ddff1c4 | {"genes":{"edge_supply_frontier":"on"}} |
| g1454f22f7c24 | {"fine":{"bid_guard_ms":150,"first_cap":0.14,"second_cap":0.29,"site_quantile":0.1,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g14ca00842ea9 | {"fine":{"bid_guard_ms":700,"first_cap":0.62,"second_cap":0.31,"site_quantile":1.0,"twin_discount":0.5},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g15a584c840ee | {"fine":{"bid_guard_ms":250,"first_cap":1.0,"second_cap":0.41,"site_quantile":0.0,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| g1609c0d79fa8 | {"genes":{"trade_model":"blind_sol"}} |
| g195c42c9be8a | {"genes":{"class_position":"protect"}} |
| g1a40f9b7b2f8 | {"genes":{"route":"spread"}} |
| g1a6a710cf863 | {"genes":{},"rules":[{"key":"cover","option":"high","threshold":7,"when":"neighbors"}]} |
| g1c2906cca55b | {"fine":{"bid_guard_ms":700,"first_cap":0.35,"second_cap":0.93,"site_quantile":0.8,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g1d317a976a7e | {"fine":{"bid_guard_ms":700,"first_cap":0.95,"second_cap":0.45,"site_quantile":0.5,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g1dc70186c7b5 | {"fine":{"bid_guard_ms":100,"first_cap":0.32,"second_cap":0.55,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g1dfae1397340 | {"genes":{"horizon":"infer"}} |
| g223432eee6af | {"genes":{"bid":"clock"}} |
| g241800c2d306 | {"genes":{"start":"first"}} |
| g248b933ebac4 | {"genes":{"free_share":"low"}} |
| g25857cf12fc7 | {"fine":{"bid_guard_ms":250,"first_cap":0.39,"second_cap":0.09,"site_quantile":0.1,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g273209dee1b4 | {"genes":{"first_cap":"low"}} |
| g28f4f8b0b2a0 | {"genes":{"edge_rating_upside":"on"}} |
| g28ff0ac8eb05 | {"genes":{"edge_priority_ladder":"on"}} |
| g294f7f881edb | {"genes":{"blocked":"wait","contract_split":"release","cover":"high","drill_read":"public_links","edge_price_impact":"on","edge_priority_ladder":"on","edge_release_wave":"on","id_gap":"priority","lines":"overlap","miss":"wait","movement":"pulse","offer":"plus_one","prepay":"medium","price":"premium","rating":"fulfil","route":"spread","tail":"ordinary","term":"longest","trade_model":"blind_opus","volume":"high"}} |
| g2b517deaf5e8 | {"genes":{"bid":"steps"}} |
| g2c7d1a956d17 | {"genes":{},"rules":[{"key":"cover","option":"high","threshold":0.244,"when":"closing_cash_share"}]} |
| g2d86f72b5baf | {"genes":{"capped_leader":"pass"}} |
| g2e139b3de70a | {"fine":{"bid_guard_ms":100,"first_cap":0.1,"second_cap":0.14,"site_quantile":0.2,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g2e59b9e15b41 | {"fine":{"bid_guard_ms":250,"first_cap":0.79,"second_cap":0.82,"site_quantile":0.0,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g30f9ed4baf9f | {"fine":{"bid_guard_ms":100,"first_cap":0.68,"second_cap":0.06,"site_quantile":0.5,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g31497248a42a | {"fine":{"bid_guard_ms":700,"first_cap":0.91,"second_cap":0.28,"site_quantile":0.3,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| g32895cd912eb | {"genes":{"edge_growth_term":"on","offer":"premium","prepay":"low","route":"spread","start":"delayed","term":"middle"}} |
| g32d937445553 | {"genes":{"edge_twin_bid":"on"}} |
| g35582f92f256 | {"fine":{"bid_guard_ms":700,"first_cap":0.7,"second_cap":0.65,"site_quantile":0.7,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g36c04d437b51 | {"fine":{"bid_guard_ms":250,"first_cap":0.27,"second_cap":0.59,"site_quantile":0.2,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| g37f082f1abbf | {"genes":{"offer":"list"}} |
| g3b0625f857a0 | {"fine":{"bid_guard_ms":250,"first_cap":0.53,"second_cap":0.18,"site_quantile":0.2,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g3b44c5736d98 | {"genes":{"second_cutoff":"selective"}} |
| g3c2cb295fb87 | {"genes":{"contract_split":"release","cover":"low","edge_priority_ladder":"on","edge_refund_float":"on","free_share":"high","lines":"overlap","miss":"expiry","reserve":"high","trade_model":"blind_astra","volume":"low"}} |
| g3c3535ab036d | {"genes":{"edge_price_impact":"on","movement":"pulse","price":"premium","rating":"fulfil"}} |
| g3d4b9ff7b65f | {"genes":{"price":"average"}} |
| g3e7b98b2bec4 | {"genes":{"edge_runway":"on"}} |
| g3ff5b7b01984 | {"fine":{"bid_guard_ms":250,"first_cap":0.09,"second_cap":0.33,"site_quantile":0.8,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| g417c8832a688 | {"fine":{"bid_guard_ms":150,"first_cap":0.47,"second_cap":0.43,"site_quantile":0.9,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g4240c36ac1de | {"fine":{"bid_guard_ms":100,"first_cap":0.69,"second_cap":0.86,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g42b433aa776e | {"genes":{"second_cap":"low"}} |
| g446d78402e74 | {"fine":{"bid_guard_ms":700,"first_cap":0.12,"second_cap":0.71,"site_quantile":1.0,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g45450ebd25e1 | {"genes":{"offer":"plus_one"}} |
| g459190df54f0 | {"fine":{"bid_guard_ms":150,"first_cap":0.18,"second_cap":0.98,"site_quantile":0.2,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g46b1c9f55125 | {"genes":{"edge_spare_drill":"on"}} |
| g46c757c04086 | {"fine":{"bid_guard_ms":700,"first_cap":0.48,"second_cap":0.22,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g4749c8538305 | {"fine":{"bid_guard_ms":450,"first_cap":0.72,"second_cap":0.59,"site_quantile":0.5,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| g4897a61fad10 | {"fine":{"bid_guard_ms":450,"first_cap":0.79,"second_cap":0.78,"site_quantile":0.2,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g4c1cdf743b5f | {"fine":{"bid_guard_ms":150,"first_cap":0.33,"second_cap":0.34,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g4e884445f747 | {"genes":{"tail":"payback"}} |
| g4eeadc92ae66 | {"fine":{"bid_guard_ms":100,"first_cap":0.76,"second_cap":0.4,"site_quantile":0.0,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g4f8532add8e4 | {"genes":{"volume":"low"}} |
| g4ffae8f3a16e | {"fine":{"bid_guard_ms":700,"first_cap":0.54,"second_cap":0.72,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g50ac408f59b2 | {"fine":{"bid_guard_ms":150,"first_cap":0.07,"second_cap":0.75,"site_quantile":0.6,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g535e2e6237ed | {"genes":{"auction_model":"blind_astra","capped_leader":"pass","class_position":"already_dnq","edge_quiet_close":"on","edge_supply_frontier":"on","first_cap":"high","parallel":"fallback","second_cutoff":"strict","sites":"two","value":"share"}} |
| g55f459033a05 | {"genes":{"insurance":"early"}} |
| g560ed03b8253 | {"fine":{"bid_guard_ms":250,"first_cap":0.36,"second_cap":0.72,"site_quantile":1.0,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| g5621b9e326d6 | {"genes":{"movement":"slide"}} |
| g566e5491aaf7 | {"fine":{"bid_guard_ms":450,"first_cap":0.41,"second_cap":0.68,"site_quantile":0.3,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g584d8fe96465 | {"fine":{"bid_guard_ms":450,"first_cap":0.71,"second_cap":0.44,"site_quantile":0.7,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g58ffd3ced3e8 | {"fine":{"bid_guard_ms":150,"first_cap":0.67,"second_cap":0.27,"site_quantile":0.3,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g5aba28f54a70 | {"genes":{"sites":"one"}} |
| g5bf3f7344152 | {"fine":{"bid_guard_ms":250,"first_cap":0.86,"second_cap":0.32,"site_quantile":1.0,"twin_discount":0.5},"genes":{"bid":"steps","edge_coast":"on","edge_headroom":"on","edge_local_receipts":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"infer","movement":"slide","plateau":"on","price":"undercut","rating":"first100","tail":"ordinary"},"rules":[{"key":"cover","option":"high","threshold":0.244,"when":"closing_cash_share"}]} |
| g5ca134aec1eb | {"fine":{"bid_guard_ms":700,"first_cap":0.21,"second_cap":0.79,"site_quantile":0.8,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g5d127c1c78bb | {"fine":{"bid_guard_ms":100,"first_cap":0.61,"second_cap":0.52,"site_quantile":1.0,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g5e61f51c358d | {"fine":{"bid_guard_ms":250,"first_cap":0.03,"second_cap":0.58,"site_quantile":0.2,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g5e8b6a337bef | {"genes":{"edge_first_till":"on"}} |
| g5eaf70a084e9 | {"fine":{"bid_guard_ms":150,"first_cap":0.8,"second_cap":0.57,"site_quantile":0.4,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g5ebbf8f60eb2 | {"fine":{"bid_guard_ms":100,"first_cap":0.08,"second_cap":0.4165,"site_quantile":0.8,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| g5ef9181c5bc0 | {"genes":{"edge_headroom":"on"}} |
| g604d1bae6124 | {"fine":{"bid_guard_ms":700,"first_cap":0.56,"second_cap":0.56,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| g60d18db7776b | {"fine":{"bid_guard_ms":250,"first_cap":0.57,"second_cap":0.35,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g6372a25fa4ef | {"fine":{"bid_guard_ms":700,"first_cap":0.22,"second_cap":0.63,"site_quantile":0.9,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g63b2c1344e3c | {"genes":{"edge_growth_term":"on"}} |
| g641f7eba2134 | {"fine":{"bid_guard_ms":100,"first_cap":0.39,"second_cap":0.66,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g655b74d37c8f | {"genes":{"term":"middle"}} |
| g66a13ce1db5b | {"fine":{"bid_guard_ms":100,"first_cap":0.15,"second_cap":0.08,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g66b9fe62698c | {"fine":{"bid_guard_ms":150,"first_cap":0.88,"second_cap":0.91,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"steps","blocked":"queue","contract_split":"release","cover":"low","edge_coast":"on","edge_growth_term":"on","edge_price_impact":"on","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","free_share":"low","id_gap":"priority","lines":"overlap","movement":"pulse","offer":"premium","plateau":"on","prepay":"low","price":"premium","reserve":"low","route":"spread","start":"delayed","term":"middle","trade_model":"reference","volume":"low"}} |
| g6775b2f29b4c | {"fine":{"bid_guard_ms":250,"first_cap":0.02,"second_cap":0.79,"site_quantile":0.2,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g6ba2923a7e60 | {"fine":{"bid_guard_ms":450,"first_cap":0.85,"second_cap":0.53,"site_quantile":0.8,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g6bb80bfa8395 | {"genes":{"movement":"end_dump"}} |
| g6c33b5a33e7f | {"genes":{"horizon":"long"}} |
| g6d69f16fd163 | {"genes":{"edge_coast":"on"}} |
| g6f0a05a073f2 | {"genes":{"blocked":"wait","contract_split":"release","cover":"high","drill_read":"public_links","edge_priority_ladder":"on","edge_release_wave":"on","id_gap":"priority","lines":"overlap","miss":"wait","trade_model":"blind_opus","volume":"high"}} |
| g6f638b127245 | {"genes":{"lines":"rolling"}} |
| g6fd72425ecb2 | {"fine":{"bid_guard_ms":450,"first_cap":0.5,"second_cap":0.4145,"site_quantile":0.4,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g6ff9d738df55 | {"genes":{"blocked":"queue","contract_split":"release","cover":"low","edge_refinance":"on","edge_refund_float":"on","edge_release_wave":"on","free_share":"low","id_gap":"priority","lines":"overlap","reserve":"low","trade_model":"reference","volume":"low"}} |
| g701147c87ce2 | {"genes":{"sites":"cheap_second"}} |
| g725bba589bb3 | {"genes":{"class_position":"catch_up"}} |
| g7390def59a8e | {"fine":{"bid_guard_ms":250,"first_cap":0.72,"second_cap":0.23,"site_quantile":0.7,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g752e266a0fa7 | {"fine":{"bid_guard_ms":450,"first_cap":0.42,"second_cap":0.47,"site_quantile":0.3,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g756c6ba5d6df | {"genes":{"edge_wallet_option":"on"}} |
| g77abe4fde9b8 | {"fine":{"bid_guard_ms":700,"first_cap":0.73,"second_cap":0.02,"site_quantile":0.9,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| g78d66f9f7ba7 | {"fine":{"bid_guard_ms":250,"first_cap":0.86,"second_cap":0.32,"site_quantile":1.0,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g7b1a903b3936 | {"genes":{"cover":"high"}} |
| g7ce9b091f708 | {"genes":{},"rules":[{"key":"tail","option":"ordinary","threshold":1.876,"when":"capacity_per_customer"}]} |
| g7d093358898e | {"genes":{"miss":"expiry"}} |
| g7e002d7fddb0 | {"fine":{"bid_guard_ms":700,"first_cap":0.62,"second_cap":0.31,"site_quantile":1.0,"twin_discount":0.5},"genes":{"bid":"open_cap","contract_split":"release","cover":"low","edge_priority_ladder":"on","edge_refund_float":"on","edge_twin_bid":"on","free_share":"high","lines":"overlap","miss":"expiry","reserve":"high","trade_model":"blind_astra","volume":"low"}} |
| g7e6affbbb7b4 | {"fine":{"bid_guard_ms":450,"first_cap":0.24,"second_cap":0.4195,"site_quantile":0.0,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g813c947fd84b | {"fine":{"bid_guard_ms":150,"first_cap":0.68,"second_cap":0.17,"site_quantile":0.5,"twin_discount":1},"genes":{"bid":"open_cap","edge_coast":"on","edge_first_till":"on","edge_headroom":"on","edge_local_receipts":"on","edge_runway":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"infer","movement":"slide","plateau":"on","prepay":"medium","price":"undercut","rating":"first100","route":"spread","start":"first","tail":"ordinary","term":"short"}} |
| g8145393b4a0b | {"genes":{"prepay":"high"}} |
| g81e3b147a615 | {"fine":{"bid_guard_ms":150,"first_cap":0.55,"second_cap":0.77,"site_quantile":0.4,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| g8209b1aa0192 | {"genes":{"reserve":"medium"}} |
| g83310847a64a | {"fine":{"bid_guard_ms":700,"first_cap":0.3,"second_cap":0.97,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g841d15a36907 | {"genes":{},"rules":[{"key":"cover","option":"high","threshold":0.67,"when":"neighbor_quote_over_reference"}]} |
| g848ea671cbba | {"genes":{"price":"clear"}} |
| g855fe045000f | {"genes":{"edge_release_wave":"on"}} |
| g8615a2bf1353 | {"genes":{"neighbor_read":"stocked"}} |
| g8731cbae3c4b | {"genes":{"prepay":"medium"}} |
| g886a029ec202 | {"genes":{"movement":"pulse"}} |
| g88891c978041 | {"fine":{"bid_guard_ms":150,"first_cap":0.88,"second_cap":0.91,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g88a289b27939 | {"fine":{"bid_guard_ms":150,"first_cap":0.23,"second_cap":0.42,"site_quantile":0.9,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g89d52b0d5a6f | {"fine":{"bid_guard_ms":700,"first_cap":0.25,"second_cap":0.2,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| g8b6d70546810 | {"genes":{"free_share":"high"}} |
| g8d9fbd346760 | {"fine":{"bid_guard_ms":450,"first_cap":0.21,"second_cap":0.84,"site_quantile":0.7,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g8f782552c3df | {"fine":{"bid_guard_ms":250,"first_cap":0.61,"second_cap":0.95,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g9036cb22d428 | {"fine":{"bid_guard_ms":100,"first_cap":0.65,"second_cap":0.69,"site_quantile":0.1,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| g97a1b70a0cd7 | {"fine":{"bid_guard_ms":150,"first_cap":0.23,"second_cap":0.42,"site_quantile":0.9,"twin_discount":0},"genes":{"bid":"steps","blocked":"wait","contract_split":"release","cover":"high","drill_read":"public_links","edge_growth_term":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_release_wave":"on","edge_twin_bid":"on","id_gap":"priority","lines":"overlap","miss":"wait","movement":"pulse","offer":"premium","prepay":"low","price":"premium","rating":"fulfil","route":"spread","start":"delayed","tail":"ordinary","term":"middle","trade_model":"blind_opus","volume":"high"}} |
| g98ebd3095a02 | {"fine":{"bid_guard_ms":250,"first_cap":0.05,"second_cap":0.16,"site_quantile":0.4,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| g995bad0bca45 | {"fine":{"bid_guard_ms":100,"first_cap":0.49,"second_cap":0.01,"site_quantile":0.9,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g995ff1c6e8e3 | {"genes":{"drill_read":"queue_depth"}} |
| g99a47c960b35 | {"genes":{"price":"premium"}} |
| g9a4ef19d9d57 | {"fine":{"bid_guard_ms":150,"first_cap":0.11,"second_cap":0.92,"site_quantile":1.0,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| g9c0906f7264f | {"genes":{"cover":"low"}} |
| g9e297a1a164a | {"fine":{"bid_guard_ms":150,"first_cap":0.88,"second_cap":0.91,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"steps","edge_coast":"on","edge_growth_term":"on","edge_headroom":"on","edge_local_receipts":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"short","movement":"slide","offer":"premium","plateau":"on","prepay":"low","price":"undercut","rating":"first100","route":"spread","start":"delayed","term":"middle"}} |
| ga1802c568e3e | {"genes":{},"rules":[{"key":"tail","option":"ordinary","threshold":7,"when":"neighbors"}]} |
| ga20732c127df | {"genes":{"bid":"jump"}} |
| ga2ec36eb998f | {"fine":{"bid_guard_ms":150,"first_cap":0.68,"second_cap":0.17,"site_quantile":0.5,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| ga417c2a72b8c | {"fine":{"bid_guard_ms":450,"first_cap":0.04,"second_cap":0.37,"site_quantile":0.4,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| ga56510d2f0e6 | {"genes":{},"rules":[{"key":"tail","option":"ordinary","threshold":0.787,"when":"free_capacity_share"}]} |
| ga92f48fbbecf | {"fine":{"bid_guard_ms":150,"first_cap":0.97,"second_cap":0.03,"site_quantile":0.7,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| gaaa091045e43 | {"fine":{"bid_guard_ms":100,"first_cap":0.9,"second_cap":0.49,"site_quantile":0.1,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| gab53bdf37914 | {"fine":{"bid_guard_ms":450,"first_cap":0.37,"second_cap":0.51,"site_quantile":1.0,"twin_discount":1},"genes":{"bid":"late","contract_split":"release","cover":"low","edge_first_till":"on","edge_priority_ladder":"on","edge_refund_float":"on","edge_runway":"on","edge_twin_bid":"on","free_share":"high","lines":"overlap","miss":"expiry","prepay":"medium","reserve":"high","route":"spread","start":"first","term":"short","trade_model":"blind_astra","volume":"low"}} |
| gaef65348e50d | {"fine":{"bid_guard_ms":100,"first_cap":0.44,"second_cap":0.05,"site_quantile":0.5,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| gaf2ae663503b | {"genes":{"class_position":"already_dnq"}} |
| gafc5a0762582 | {"fine":{"bid_guard_ms":450,"first_cap":0.37,"second_cap":0.51,"site_quantile":1.0,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| gb0a1e38f4aaf | {"genes":{"volume":"medium"}} |
| gb0a699e6ae62 | {"fine":{"bid_guard_ms":250,"first_cap":0.4,"second_cap":0.89,"site_quantile":0.1,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| gb11d613bac57 | {"genes":{"empty_step":"harvest"}} |
| gb1a428d9a32f | {"genes":{"lots":"surplus"}} |
| gb2a46e25557b | {"genes":{"prepay":"low"}} |
| gb3184ea7552b | {"fine":{"bid_guard_ms":700,"first_cap":0.99,"second_cap":0.62,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| gb3bbd15d9ad7 | {"fine":{"bid_guard_ms":700,"first_cap":0.83,"second_cap":0.95,"site_quantile":0.6,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| gb42f42e9e130 | {"fine":{"bid_guard_ms":250,"first_cap":0.19,"second_cap":0.25,"site_quantile":0.5,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| gb47d9d174af9 | {"fine":{"bid_guard_ms":250,"first_cap":0.29,"second_cap":0.17,"site_quantile":0.4,"twin_discount":0.25},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| gb56104d001da | {"genes":{"contract_split":"release","cover":"low","edge_growth_term":"on","edge_priority_ladder":"on","edge_refund_float":"on","free_share":"high","lines":"overlap","miss":"expiry","offer":"premium","prepay":"low","reserve":"high","route":"spread","start":"delayed","term":"middle","trade_model":"blind_astra","volume":"low"}} |
| gb697ad94f6b6 | {"fine":{"bid_guard_ms":250,"first_cap":0.93,"second_cap":0.4135,"site_quantile":0.5,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| gb707933de490 | {"fine":{"bid_guard_ms":150,"first_cap":0.01,"second_cap":1.0,"site_quantile":0.0,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| gb7094fb07bd6 | {"genes":{"id_gap":"priority"}} |
| gb731838f6d70 | {"genes":{"neighbor_read":"receipts"}} |
| gb7d7d223046d | {"genes":{"reserve":"low"}} |
| gb8214d330622 | {"fine":{"bid_guard_ms":150,"first_cap":0.84,"second_cap":0.74,"site_quantile":0.8,"twin_discount":0},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| gbb6b6f3dc885 | {"genes":{"horizon":"short"}} |
| gbb74c50bcac2 | {"fine":{"bid_guard_ms":450,"first_cap":0.96,"second_cap":0.24,"site_quantile":0.7,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| gbbf7c0c78cb0 | {"fine":{"bid_guard_ms":700,"first_cap":0.25,"second_cap":0.0,"site_quantile":0.0,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| gbbfc5bd88ae8 | {"fine":{"bid_guard_ms":700,"first_cap":0.26,"second_cap":0.8,"site_quantile":0.0,"twin_discount":1},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| gbcc9507bd8fc | {"fine":{"bid_guard_ms":450,"first_cap":0.92,"second_cap":0.07,"site_quantile":0.3,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| gbce7139c358b | {"fine":{"bid_guard_ms":250,"first_cap":0.6,"second_cap":0.73,"site_quantile":0.8,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| gbdf8911661ac | {"genes":{"value":"population"}} |
| gbf852e79b76f | {"fine":{"bid_guard_ms":250,"first_cap":0.59,"second_cap":0.94,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| gc09137261211 | {"genes":{"connection_read":"connected"}} |
| gc101ef445d7b | {"genes":{"term":"short"}} |
| gc11baa9a9053 | {"fine":{"bid_guard_ms":150,"first_cap":0.54,"second_cap":0.98,"site_quantile":0.4,"twin_discount":0.25},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| gc12e295e5271 | {"fine":{"bid_guard_ms":100,"first_cap":0.66,"second_cap":0.48,"site_quantile":0.3,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| gc1a67f9f1bda | {"fine":{"bid_guard_ms":100,"first_cap":0.81,"second_cap":0.36,"site_quantile":0.4,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| gc5f952720b08 | {"genes":{"lines":"long"}} |
| gc6b4972af9e3 | {"fine":{"bid_guard_ms":450,"first_cap":0.93,"second_cap":0.27,"site_quantile":0.1,"twin_discount":0.25},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| gc8c37897a99c | {"genes":{"edge_price_impact":"on"}} |
| gc9afee9f5535 | {"genes":{}} |
| gc9e1569057c9 | {"fine":{"bid_guard_ms":450,"first_cap":0.38,"second_cap":0.3,"site_quantile":0.1,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| gcb61d682efc5 | {"fine":{"bid_guard_ms":450,"first_cap":0.94,"second_cap":0.66,"site_quantile":0.5,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| gccae5d5ef4a0 | {"fine":{"bid_guard_ms":450,"first_cap":0.58,"second_cap":0.14,"site_quantile":0.6,"twin_discount":1},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| gd15759732b48 | {"fine":{"bid_guard_ms":250,"first_cap":0.28,"second_cap":0.38,"site_quantile":0.2,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| gd23026de64a2 | {"fine":{"bid_guard_ms":150,"first_cap":0.57,"second_cap":0.53,"site_quantile":1.0,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| gd3551d15c7d4 | {"fine":{"bid_guard_ms":450,"first_cap":0.06,"second_cap":0.96,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| gd75635ef7261 | {"fine":{"bid_guard_ms":450,"first_cap":0.31,"second_cap":0.76,"site_quantile":0.6,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| gd7a3128c7441 | {"fine":{"bid_guard_ms":150,"first_cap":0.87,"second_cap":0.11,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"steps","contract_split":"release","cover":"low","edge_priority_ladder":"on","edge_refund_float":"on","edge_twin_bid":"on","free_share":"high","lines":"overlap","miss":"expiry","offer":"plus_one","prepay":"medium","reserve":"high","route":"spread","term":"longest","trade_model":"blind_astra","volume":"low"}} |
| gd97f1fd299ca | {"fine":{"bid_guard_ms":100,"first_cap":0.43,"second_cap":0.26,"site_quantile":0.5,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| gdac7c37e11fa | {"fine":{"bid_guard_ms":150,"first_cap":0.43,"second_cap":0.4185,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| gdbbbed743d5d | {"genes":{"auction_model":"reference"}} |
| gdcac4ea9858d | {"genes":{"bid":"late","capped_leader":"project_parallel","connection_read":"connected","edge_passed_lots":"on","edge_supply_frontier":"on","edge_twin_bid":"on","edge_wallet_option":"on","first_cap":"high","lots":"early","parallel":"live_only","sites":"two"}} |
| gdd5faa855f66 | {"fine":{"bid_guard_ms":100,"first_cap":0.34,"second_cap":0.13,"site_quantile":0.8,"twin_discount":0.25},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| gdde5b4204159 | {"fine":{"bid_guard_ms":150,"first_cap":0.18,"second_cap":0.46,"site_quantile":0.5,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| gde25b07693aa | {"genes":{"auction_model":"blind_opus","bid":"open_cap","edge_coast":"on","edge_headroom":"on","edge_local_receipts":"on","edge_quiet_close":"on","edge_sister_quote":"on","edge_wallet_option":"on","first_cap":"low","horizon":"infer","insurance":"early","lots":"surplus","movement":"slide","offer":"plus_one","parallel":"live_only","plateau":"on","prepay":"medium","price":"undercut","rating":"first100","route":"spread","second_cutoff":"selective","tail":"ordinary","term":"longest","value":"share"}} |
| gdfd97fc171a5 | {"fine":{"bid_guard_ms":450,"first_cap":0.03,"second_cap":0.4175,"site_quantile":0.7,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| gdfed2a1f828e | {"fine":{"bid_guard_ms":150,"first_cap":0.32,"second_cap":0.43,"site_quantile":0.3,"twin_discount":2},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| ge01cb4e91d9c | {"genes":{"edge_quiet_close":"on"}} |
| ge1db5df74f11 | {"fine":{"bid_guard_ms":700,"first_cap":0.52,"second_cap":0.39,"site_quantile":0.2,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| ge1f219cfb39e | {"genes":{"edge_coast":"on","edge_price_impact":"on","edge_sister_quote":"on","empty_step":"harvest","movement":"pulse","plateau":"on","price":"premium"}} |
| ge2b88542e74b | {"fine":{"bid_guard_ms":100,"first_cap":0.64,"second_cap":0.9,"site_quantile":0.1,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| ge2e3aa627554 | {"genes":{"term":"longest"}} |
| ge4047f00a65a | {"fine":{"bid_guard_ms":700,"first_cap":0.89,"second_cap":0.7,"site_quantile":0.1,"twin_discount":0},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| ge49935c438c3 | {"fine":{"bid_guard_ms":150,"first_cap":0.74,"second_cap":0.82,"site_quantile":0.9,"twin_discount":0.5},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| ge59ced6d4e80 | {"genes":{"blocked":"wait"}} |
| ge6037c9206bf | {"fine":{"bid_guard_ms":250,"first_cap":0.86,"second_cap":0.32,"site_quantile":1.0,"twin_discount":0.5},"genes":{"bid":"steps","edge_coast":"on","edge_headroom":"on","edge_local_receipts":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"infer","movement":"slide","plateau":"on","price":"undercut","rating":"first100","tail":"ordinary"},"rules":[{"key":"cover","option":"high","threshold":7,"when":"neighbors"}]} |
| ge6ceae0c6d79 | {"genes":{"auction_model":"blind_opus"}} |
| ge6fc274dfd91 | {"fine":{"bid_guard_ms":250,"first_cap":0.86,"second_cap":0.32,"site_quantile":1.0,"twin_discount":0.5},"genes":{"bid":"steps","cover":"high","edge_coast":"on","edge_headroom":"on","edge_local_receipts":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"infer","movement":"slide","plateau":"on","price":"undercut","rating":"first100","tail":"ordinary"}} |
| ge7fb2bb2473f | {"fine":{"bid_guard_ms":250,"first_cap":0.86,"second_cap":0.04,"site_quantile":0.6,"twin_discount":0},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| ge875b4216dd1 | {"fine":{"bid_guard_ms":450,"first_cap":0.5,"second_cap":0.81,"site_quantile":0.0,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| ge8e0bdd2ab11 | {"genes":{"edge_coast":"on","edge_headroom":"on","edge_local_receipts":"on","edge_sister_quote":"on","movement":"slide","plateau":"on","price":"undercut","rating":"first100"}} |
| gea4da515e37e | {"fine":{"bid_guard_ms":100,"first_cap":0.17,"second_cap":0.67,"site_quantile":0.3,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| gec017e0c15cf | {"fine":{"bid_guard_ms":100,"first_cap":0.36,"second_cap":0.4125,"site_quantile":0.3,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| gecb16761f302 | {"genes":{"drill_read":"public_links"}} |
| ged6cd36bc943 | {"fine":{"bid_guard_ms":150,"first_cap":0.87,"second_cap":0.11,"site_quantile":1.0,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| gee55e316dbe8 | {"genes":{"bid":"late"}} |
| gee893a5e02fc | {"fine":{"bid_guard_ms":250,"first_cap":0.63,"second_cap":0.1,"site_quantile":0.1,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| gef50993a7a1e | {"genes":{"tail":"ordinary"}} |
| gf2823114ddfc | {"genes":{"auction_model":"blind_opus","bid":"open_cap","edge_quiet_close":"on","edge_wallet_option":"on","first_cap":"low","insurance":"early","lots":"surplus","parallel":"live_only","second_cutoff":"selective","value":"share"}} |
| gf2fef4ebe60e | {"fine":{"bid_guard_ms":450,"first_cap":0.1,"second_cap":0.12,"site_quantile":0.8,"twin_discount":1},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| gf3b46bc933e4 | {"fine":{"bid_guard_ms":450,"first_cap":0.98,"second_cap":0.83,"site_quantile":0.9,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| gf481a4e5e1a8 | {"genes":{"plateau":"on"}} |
| gf4f350e020d3 | {"genes":{"route":"single"}} |
| gf51ef4d52380 | {"fine":{"bid_guard_ms":700,"first_cap":0.78,"second_cap":0.99,"site_quantile":0.2,"twin_discount":0.5},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| gf739576b9b8a | {"fine":{"bid_guard_ms":250,"first_cap":0.46,"second_cap":0.64,"site_quantile":0.7,"twin_discount":2},"genes":{"bid":"late","edge_twin_bid":"on"}} |
| gf921b666da2f | {"fine":{"bid_guard_ms":250,"first_cap":0.86,"second_cap":0.32,"site_quantile":1.0,"twin_discount":0.5},"genes":{"bid":"steps","edge_coast":"on","edge_headroom":"on","edge_local_receipts":"on","edge_sister_quote":"on","edge_twin_bid":"on","horizon":"infer","movement":"slide","plateau":"on","price":"undercut","rating":"first100","tail":"ordinary"}} |
| gf95a2d8d5ff4 | {"fine":{"bid_guard_ms":100,"first_cap":0.16,"second_cap":0.88,"site_quantile":0.3,"twin_discount":2},"genes":{"bid":"open_cap","edge_twin_bid":"on"}} |
| gf98a364bb18a | {"fine":{"bid_guard_ms":700,"first_cap":0.75,"second_cap":0.4,"site_quantile":0.0,"twin_discount":0.5},"genes":{"bid":"jump","edge_twin_bid":"on"}} |
| gfaec2491df3d | {"genes":{"rating":"first50"}} |
| gfd7f56c3fba2 | {"fine":{"bid_guard_ms":150,"first_cap":0.47,"second_cap":0.43,"site_quantile":0.9,"twin_discount":1},"genes":{"bid":"jump","blocked":"wait","contract_split":"release","cover":"high","drill_read":"public_links","edge_coast":"on","edge_price_impact":"on","edge_priority_ladder":"on","edge_release_wave":"on","edge_sister_quote":"on","edge_twin_bid":"on","empty_step":"harvest","id_gap":"priority","lines":"overlap","miss":"wait","movement":"pulse","plateau":"on","price":"premium","tail":"ordinary","trade_model":"blind_opus","volume":"high"}} |
| gfdb0db769048 | {"fine":{"bid_guard_ms":700,"first_cap":0.77,"second_cap":0.4105,"site_quantile":0.2,"twin_discount":2},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| gfe19f42cd8dd | {"fine":{"bid_guard_ms":450,"first_cap":0.51,"second_cap":0.6,"site_quantile":0.0,"twin_discount":0},"genes":{"bid":"steps","edge_twin_bid":"on"}} |
| idle | {"fixed":"idle"} |
| ours | {"fixed":"ours"} |
| price_dumper | {"fixed":"price_dumper"} |
| reference | {"fixed":"reference"} |
| rival_best | {"fixed":"rival_best"} |
