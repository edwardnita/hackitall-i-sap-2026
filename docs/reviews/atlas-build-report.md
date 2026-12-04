# Strategy atlas build report

Offline build and measurements, 4 December 2026. The Sunday prior uses the mentors’ 18:02–18:14 answers. The benchmark ran **2.525 full matches/s on eight workers** across 200 Sunday matches. All five gene anchors reproduced every team’s final worth in their paired originals. Pressure calibration reached all 79 reference fields on one held-fixed map. These measurements establish the scope of the experiment. A Sunday winner still needs paired contest evidence from the long run.

## Run and output

Run from the repository root with Python 3.12. The leader resumes its existing journal and needs no helper. The report can be run during play. It pools local rows and copied machine folders by default. Each extra data directory can also be supplied with another `--data-dir`.

~~~sh
python3 -m sim.atlas run --hours 8 --workers 8
python3 -m sim.atlas report
python3 -m unittest sim.atlas.test_atlas
~~~

The leader writes plans and compact match rows in `data/atlas/`, full local records in `data/atlas-full/` and a heartbeat after every batch in both `status.json` and `logs/atlas.status`. Helpers run with `--helper`, their own `--data-dir` and the shared incoming directory. The starter handles transport. One unit is one match or one auction. Each unique (plan digest, unit index) counts once. [Trial report](atlas-tables.md) · [Starter](../../tools/pc_atlas.py)

## Quarter-hour proof and eight-hour budget

The final `--hours .25 --workers 8` proof reached A through E in 892.6 seconds. It wrote 772 full matches and 272 auction-only matches. All planned units completed. The columns on the right project the same measured mix of units onto the stage’s share of an eight-hour run on this host. Field difficulty, helpers, split decisions and planning overhead will change these figures.

| Stage | Share of time | Full proof | Auction proof | Worker-batch wall seconds | 8 h projected full | 8 h projected auctions |
| --- | --- | --- | --- | --- | --- | --- |
| A | 18% | 112 | 0 | 138.5 | 4,191 | 0 |
| B | 22% | 182 | 272 | 202.0 | 5,708 | 8,531 |
| C | 12% | 104 | 0 | 104.4 | 3,442 | 0 |
| D | 40% | 158 | 0 | 343.2 | 5,304 | 0 |
| E | 8% | 216 | 0 | 101.5 | 4,905 | 0 |

The dedicated Sunday benchmark finished at 16:37 UTC. A separate atlas2 job started on this host at 17:20 UTC and was active during later budget trials. This task ran its own tournaments serially. For a second throughput reference, the earlier quarter-hour proof finished before atlas2 started. It used the five-profile pressure generator and the earlier auction valuation.

| Stage | Earlier proof full / auction | Earlier 8 h projection full / auction |
| --- | --- | --- |
| A | 376 / 0 | 12,950 / 0 |
| B | 408 / 616 | 12,796 / 19,319 |
| C | 256 / 0 | 8,388 / 0 |
| D | 384 / 0 | 12,550 / 0 |
| E | 224 / 0 | 6,327 / 0 |

The three-round comparison needs more shared competitions before it can select a strategy. The paired ratio leader is **g986202dee95a**. This is a build proof with a small field sample.

| Unit | Count | Compact bytes per unit | Full bytes per unit |
| --- | --- | --- | --- |
| Full match | 772 | 220.9 | 14687.4 |
| Auction only | 272 | 137.3 | 12768.7 |
| All | 1044 | 199.1 | 14187.5 |

Sizes include UTF-8 JSON and the line ending. The compact full-match vector contains every team’s signed net worth (a negative code marks disqualification), comparable case and strategy ids, and integer measurements. The full journal carries effective generation settings, team-by-team results, lot prices and, for an auction-only unit, the event sequence and balances. Both append and rotate before 3.9 million bytes. An unusually long full transcript is losslessly compressed and split across numbered records when needed. The local reader `sim.atlas.storage.full_records` reassembles it. Below 5 GB free the process provides compact results and reports the full-tier pause. There is no retention quota.

## Search and choice

A permutes single options and all pairs within a block against the centre on mixed, blind, weak and pressure backgrounds. Options survive missing or noisy evidence. B walks each surviving within-block factorial without materialising it, races candidates on paired cases, explores fine auction caps and confirms candidates in full matches. C crosses up to ten measured settings per block and selects for diversity using spend, sites, and the stock and price in each half of a round. D samples invasions, self-play, population mixes, ordinary fields and the entire requested pressure lattice. Its core contains up to 40 competitors. The 67 immutable fixed controls remain available as supplementary rows and columns. E tests an observable conditional switch against both constant settings on fresh shared cases.

A plan extension can split adjacent numerical bands when the ranking changes or the difference exceeds estimated noise with sufficient shared support. The report records the distinct design visited and the matches in each step, including zeros. Completing a published plan measures execution. The design-breadth denominator shows how much of the arithmetic product the plan visited. The single/pair design contains 1,786 distinct genomes. The nominal joint space before screening contains 179,504,811,717,705,282,355,200,000 categorical genomes, before within-bin jitter.

Contest scoring adds three distinct maps by anonymous team seat. Any missed outpost puts the team below clean competitors. The tables give mean rank, top 3, top 7, missed-outpost rate and the mean and tenth percentile of the per-game ratio to the best rival, capped at two. The centre and its identical fixed-policy copies cannot provide head-to-head evidence against one another. Primary selection compares shared three-map competitions across mixed, blind and weak fields, maximises comparable field coverage, then minimises the worst observed field regret and uses the mean as a tiebreak. Storeless auction-only trials also disqualify an exact setting. Hostile-majority invasions and the gauntlet’s hostile field contribute qualification and ruin guards. The primary panels include mostly AI bots, mostly weak bots and a generated mix with one to three hostile residents among nineteen. Ruin means zero final net worth. A varied field disqualifies a strategy if a paired rival’s mean ratio lead minus its noise allowance exceeds 0.5. The allowance is infinite below three observations and otherwise the larger of 0.015 or 1.96 standard errors. A DNQ or ruin anywhere in a visibility-eligible guard field is sufficient without a significance test. Direct rival price/stock visibility is excluded from selection. Observed zero DNQs is a sample count, never a proof of zero risk. A pitch score is unavailable to the simulator.

The measured pressure of a field depends on what the focal player buys. Comparisons therefore use a centre control exposed to the same case when assigning pressure-region regret. Regions observed in ordinary opponents contribute to choice. Other measured regions test qualification and ruin. For population response the report fits resident-share coefficients, reports held-out mixture error, and runs replicator dynamics only on a complete measured submatrix. A sparse trial may have no identifiable equilibrium or deployable choice.

The auction-state ridge fit used 530 full matches on 92 maps. It achieved MAE 3,272,556 credits and R² -0.252 on 129 matches over 25 other maps. The state includes sites, customers at settlement, aggregate shelf, accessible capacity and cheapest supply, remaining cash, and neighbours. A nonpositive held-out R² disables model-based refinement and ranking for confirmation. Full matches then test caps sampled throughout the range. Published hindsight costs compare only caps actually tried on the same case and are estimates in credits.

The fine sweep independently permutes first and second ceilings on the 0–100% starting-cash scale in 101 steps. For a known case that is 0–100,000 credits by 1,000. Pressure opponents receive the corresponding sweep. A supported boundary gets approximately 100-credit local resolution. The sampled bid rule also varies the lot-value cutoff, the discount for comparable lots and the time guard. The reference report gives lots left, teams without a site, earlier closing prices, wallet, immediate customers, observed bid and sampled cap.

## Genome catalogue and anchors

The first option is the centre in each row. Five native auction and trading models are independently selectable. With all their modifiers at centre they use the original decision code, so anchor agreement validates the adapter, seat order and observations. The comparison measures adapter fidelity. Independent discovery of the original through numerical caps remains untested. Order, pricing and auction overlays are reusable across models. Nineteen measured edge plays have binary switches. Second-site selectivity and the standings-dependent play have separate multi-option switches. The class-position setting tests a specified stance. Simulated independent matches do not carry a previous mock final’s standings into their decisions. Native models and overlays sometimes produce the same behaviour. The game starts the policy before tick one.

| Block | Switch | Options |
| --- | --- | --- |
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

| Numeric control | Range | Initial resolution |
| --- | --- | --- |
| first_cap | 0.05–1 | 3 linear bands |
| second_cap | 0.02–0.65 | 3 linear bands |
| prepay | 0.05–1 | 3 linear bands |
| cover | 0.05–8 | 3 geometric bands |
| reserve | 0.01–0.5 | 3 geometric bands |
| premium | 0.02–0.2 | 4 linear bands |
| volume | 0.25–4 | 3 geometric bands |
| free_share | 0.1–1 | 3 linear bands |
| undercut | 0.01–0.12 | 4 linear bands |
| price_premium | 0.02–0.3 | 4 linear bands |

Caps, starting prepayment and reserve scale with cash. Cover scales with ticks of demand. Order volume and free share scale with demand and available capacity. The shortest legal contract lasts one tick and can expire before its first delivery. The first-delivery option uses two ticks. Supplier premium is relative to list. Retail undercut and premium are relative price adjustments. A seeded draw chooses a value within each band. All players get a 500-tick prior. The other horizon arms use 400, 600, or the limit/error and clock observations. Several studies of the earlier 38-site game used an announced finish tick, so their recommendations do not transfer directly.

| Fixed policy | Auction/trade model | Paired Sunday maps | Fixed mean credits | Gene mean credits | All 20 seats identical |
| --- | --- | --- | --- | --- | --- |
| ours | ours | 20 | 6,261,135.55 | 6,261,135.55 | 20/20 |
| blind_astra | blind_astra | 20 | 2,826,692.50 | 2,826,692.50 | 20/20 |
| blind_sol | blind_sol | 20 | 3,250,520.30 | 3,250,520.30 | 20/20 |
| blind_opus | blind_opus | 20 | 400,963.85 | 400,963.85 | 20/20 |
| reference | reference | 20 | 100,646.05 | 100,646.05 | 20/20 |

The fields rotate mixed, blind and weak. The 20 game seeds are shared across the five pairs. Reference identity holds for all 100 comparisons and all 2,000 seat results. The fixed benchmark registry also includes every blind, hostile, anti and edge policy and the attacker manifest’s tuned parameter variants. A mutable local champion from the separate atlas cannot name a reproducible fixed rival.

## Case generation and player observations

The base sample uses 20 teams, two slots and 100,000 credits. Seven of eight Sunday draws have 40 sites and one has 38. Half have 10-second sequential lots, one quarter each have 3 or 5 seconds. Half finish at 500 ticks, one eighth each at 300, 400, 600 or 700. One or two absent rivals occur in a third of ordinary rosters. Matched invasion and composition tests retain all residents. The timing positions are first, seeded and last. About one twelfth of unconstrained draws are robustness games with 8, 12 or 20 teams, different site counts, 50/300/1,800 ticks and sequential or zone-parallel auctions.

Three quarters of base case indices have known settings. These cross demand 1.5 or 1.66 with contract fractions 0.1 or 0.5. Elasticity is 3, cancellation costs 20%, rating and cash follow the replica defaults and all five visibility flags are off. One tenth of varied indices turn on a nonempty visibility mask. Plan stages deliberately reuse cases, so match-weighted frequencies differ from generator proportions. The report counts both.

The projection test independently crossed all 32 masks of the five visibility flags. The map census generated and checked 4,096 distinct seeds. It included 2,048 parameter-drawn maps, all 12 presets, 3,285 Sunday maps with 40 sites and 470 with 38. Checks include names, positive capacities/prices/populations, exact total population, membership and monopoly/duopoly constraints. Half the maps vary the following parameters around the bundled settings. Sunday site count overrides the sampled ratio. Consequently the few-outposts preset loses its distinguishing site count on those draws. The organisers supplied generator settings and one example map. The Python generator is a compatible reconstruction.

| Sampled map dimension | Range | Initial design |
| --- | --- | --- |
| outposts_per_team | 1.1–3.8 | 4 linear bands |
| people_per_team | 130–720 | 4 linear bands |
| outposts_per_zone | 2–10 | 4 linear bands |
| two_zone_share | 0–0.88 | 4 linear bands |
| population_spread | 0–0.88 | 4 linear bands |
| supplier_count | 1–14 | 4 linear bands |
| capacity_multiplier | 0.25–3 | 4 linear bands |
| base_price | 9–48 | 4 linear bands |
| supplier_price_spread | 0–0.86 | 4 linear bands |
| supplier_capacity_spread | 0–0.86 | 4 linear bands |
| shelf_remaining_demand_share | 0.03–0.96 | 4 linear bands |
| starting_demand_spread | 0–0.65 | 4 linear bands |
| allow_monopoly | off, on | 2 categories |
| allow_duopoly | off, on | 2 categories |
| allow_complete_shelf | off, on | 2 categories |

| Varied engine dimension | Range | Initial design |
| --- | --- | --- |
| demandPerCustomer | 0.9–2.4 | 4 linear bands |
| demandElasticityK | 1.8–4.4 | 4 linear bands |
| contractCancelPenaltyPercent | 5–45 | 4 linear bands |
| maxContractDurationFraction | 0.07–0.6 | 4 linear bands |
| initialRating | 2.3–3.7 | 4 linear bands |
| minRating | 0.25–1 | 4 linear bands |
| maxRating | 4.5–6 | 4 linear bands |
| fulfillmentTarget | 0.65–0.91 | 4 linear bands |
| fulfillmentRewardScale | 0.01–0.04 | 4 linear bands |
| stockoutPenaltyScale | 0.025–0.08 | 4 linear bands |
| ratingDeltaScale | 0.025–0.08 | 4 linear bands |
| startingBalance | 60000–150000 | 4 linear bands |
| publicStoreVisibility | off, on | 31 nonempty joint masks plus all off |
| playerStoreRevenueVisibility | off, on | 31 nonempty joint masks plus all off |
| playerStoreRevenueSummaryVisibility | off, on | 31 nonempty joint masks plus all off |
| playerSupplierAssociationsVisibility | off, on | 31 nonempty joint masks plus all off |
| exposeQueuedDemand | off, on | 31 nonempty joint masks plus all off |

Player-visible inputs follow the API dissection. The contract inference compares cash debits with supplier usage, infers plausible price and duration and treats ambiguous decompositions separately. The empty-shelf switch uses the rating step. Capped auction leaders and settlement order inform fallback eligibility. The gap between two own accepted ids counts other submissions including queued ones. The engine increments one global contract counter in submission order. Only the match observer receives actual hidden rival quotes and queues for scoring. The conditional bot uses its own prior sales/rating evidence when direct observations are unavailable. Own expirations and cancellations also identify the team’s submissions when a short-lived order disappears between observations. All policy actions pass through `sim.run_match.dispatch`, including bids and award pricing. Network loss and late delivery belong to the subsequent finalist run. [Verified player readings](api-dissection.md)

Engine settlement and shopping couple teams through bids and lot eligibility, the supplier book, and demand/ratings in shared zones. The shared-IP request bucket can also refuse an otherwise valid operation. Every row records the focal team’s refusals. Ordinary actions exercise this through the same admission function. The measurements cover economic pressure. Artificial request saturation remains outside the measured field. Rankings use every opponent’s net worth even when it has no shared zone. Public leaderboard cash can also change the behaviour of a reactive policy.

## Pressure interventions and calibration

Each channel has four target intensities. Independently stratified draws choose within bands. Uniform fields use one script, mixed fields shift per-seat intensities, and concentrated fields focus several seats on the same zone or drill. The financed profiles keep receipts available to hold capacity and protect service at the same time. They include short funded lines, price pulses, shield quotes and a cashflow forecast derived from the Generalist policy. That last component makes the calibration partly an in-family test. Profiles are written into new plans. An affine/hash permutation or SHA-256 seeded shuffle determines the order of strata. All 64 requested triples were played 18 times each in the final calibration, once per layout and funding profile.

| Pressure parameter | Range or categories | Initial step |
| --- | --- | --- |
| cash | 0.015–1 | 4 linear bands |
| multiple | 0.001–1 | 4 geometric bands |
| capacity | 0.001–1 | 4 geometric bands |
| premium | 0–1.5 | 4 linear bands |
| price | 0.01–1 | 4 linear bands |
| demand | 0.05–12 | 4 geometric bands |
| free_share | 0.025–1 | 4 geometric bands |
| term_share | 0.04–1 | 4 geometric bands |
| lots | early, best, late, hot, random | 5 categories |
| bid | high, steps, late | 3 categories |
| drills | cheap, spread, busy | 3 categories |
| when | open, stagger, release | 3 categories |
| movement | fixed, slide, undercut, average, saw, shock, dump | 7 categories |
| shelf | full, intermittent | 2 categories |
| cancel | False, True | 2 categories |
| wanted | 0, 1, 2 | 3 categories |
| basis | cash, lot value | 2 categories |
| layout | uniform, mixed, concentrated | 3 categories |
| funding | independent, sustained, squeeze, merchant, service, cashflow | 6 categories |

The ranges above describe the independently sampled script. Sparse-target extensions can also split retail and financing roles. About one third of the seats, or one third of shop ids in a uniform field, take the target quote while other shops keep a profitable quote. A below-cost seller limits its own demand target to 15%. Across four intensity steps the aggregate booking targets are 0.02–0.16, 0.30–0.66, 0.80–1.35 and 1.6–3.2 times installed capacity. Wallet shares are 0.001–0.05, 0.06–0.17, 0.20–0.52 and 0.68–0.95. Seller quote fractions are drawn from 0.91–0.99, 0.67–0.84, 0.37–0.61 or 0.04–0.29 of the modeled price interval. The case records that allocation. Other funding profiles also use exact endpoints (including zero holding, near-free bids, and all-in caps), adaptive funding, and demand-based order scaling. Capacity share targets all drills across the field and free share limits an individual request. Price interpolates from below cost toward the reference. Service protection can post a legal 1,000,000-credit shield. The report records which bands were actually visited and selected for finer testing. An unowned zone has no neighbouring quote or rating. These rows use −1 for missing measurements.

The calibration fixed the focal centre, the 40-outpost cheap-vs-expensive-suppliers map (seed 1331870487), the 400-tick horizon and the seeded order. The random genome sample uses indices 0–11 with the generation key `envelope`. It played 67 uniform fixed-policy fields, 12 uniform independently stratified genomes and 1,152 PressureBot fields. The earlier interventions missed a cheap-auction, busy-drill region and understated the strongest neighbouring rating advantage. The service and cashflow extensions filled those gaps. **40/64** distinct measured pressure cells occurred. All 79 reference fields landed in a reached three-dimensional cell and within every scalar envelope below. This checks marginal ranges and coarse joint cells on this map. Continuous joint outcomes and other maps require separate evidence.

| Metric | Pressure fields min–max | Fixed/genome fields min–max |
| --- | --- | --- |
| mean_close | 1 to 49,216 | 1 to 46,076 |
| cheapest_before_award | 1 to 61,308 | 1 to 51,994 |
| free_open | 261 to 1,000 | 768 to 1,000 |
| free_mean | 473 to 965 | 519 to 933 |
| neighbors | 0 to 12 | 2 to 12 |
| cheap_mean | -1 to 15,151,515 | 0 to 9,091,086 |
| cheap_min | -1 to 15,151,515 | 0 to 697 |
| relative_rating | -1 to 4,569 | 186 to 2,816 |

Auction bands cut mean close at 3%, 15% and 40% of starting cash. Drill bands cut mean free list-price capacity at 85%, 55% and 20%. Retail bands cut mean cheapest adjacent price at 90%, 65% and 35% of reference, with an empty neighbourhood at level 0. The columns below are counts of observed calibration matches. A zero is an unobserved cell.

| Auction level | Drill level | Retail 0 | Retail 1 | Retail 2 | Retail 3 |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 26 | 2 | 5 | 6 |
| 0 | 1 | 22 | 3 | 5 | 5 |
| 0 | 2 | 2 | 0 | 2 | 0 |
| 0 | 3 | 0 | 0 | 0 | 0 |
| 1 | 0 | 43 | 5 | 22 | 31 |
| 1 | 1 | 96 | 5 | 38 | 25 |
| 1 | 2 | 5 | 0 | 7 | 0 |
| 1 | 3 | 0 | 0 | 0 | 0 |
| 2 | 0 | 78 | 10 | 43 | 97 |
| 2 | 1 | 169 | 17 | 56 | 36 |
| 2 | 2 | 4 | 0 | 15 | 0 |
| 2 | 3 | 0 | 0 | 0 | 0 |
| 3 | 0 | 34 | 6 | 23 | 54 |
| 3 | 1 | 85 | 7 | 26 | 14 |
| 3 | 2 | 3 | 0 | 20 | 0 |
| 3 | 3 | 0 | 0 | 0 | 0 |

Each row below is one uniform reference field. Prices are credits. Free capacity, quote/reference and rival/own rating are in parts per thousand. A very high relative quote can be a shield. An unset price sells at zero if the store has stock. The cheapest quote also counts empty stores, so interpret it alongside the relative rating and the field’s ability to sustain inventory. The two capacity columns are opening/mean and the two quote columns are mean/min. The last column counts measured PressureBot matches in the same three-dimensional region.

| Rival field | Measured A/D/R | Mean close | Cheapest before award | Free open/mean | Neighbours | Quote mean/min | Relative rating | Pressure matches in cell |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| anti_auction_cap | 2/1/0 | 39572 | 1 | 885/611 | 5 | 38367/455 | 855 | 169 |
| anti_capacity | 2/1/0 | 39572 | 1 | 885/625 | 5 | 38383/470 | 832 | 169 |
| anti_demand_band | 2/1/0 | 39572 | 1 | 885/674 | 5 | 38483/606 | 749 | 169 |
| anti_dump | 2/1/0 | 39572 | 1 | 885/632 | 5 | 38328/15 | 2816 | 169 |
| anti_parallel_fallback | 2/1/0 | 39572 | 1 | 885/611 | 5 | 38367/455 | 855 | 169 |
| anti_price_signal | 2/1/0 | 39572 | 1 | 885/616 | 5 | 38389/258 | 842 | 169 |
| anti_qualification | 3/1/0 | 41865 | 1 | 885/616 | 3 | 152015/470 | 776 | 85 |
| anti_queue | 2/1/0 | 39572 | 1 | 768/615 | 5 | 38371/470 | 800 | 169 |
| anti_rating | 2/1/0 | 39572 | 1 | 885/612 | 5 | 38367/470 | 948 | 169 |
| anti_renewal | 2/1/0 | 39572 | 1 | 885/612 | 5 | 38379/470 | 1062 | 169 |
| anti_second_bait | 2/1/0 | 39572 | 1 | 885/611 | 5 | 38367/455 | 855 | 169 |
| anti_tail | 2/1/0 | 39572 | 1 | 885/611 | 5 | 38367/455 | 855 | 169 |
| auction_spoiler | 2/1/2 | 37376 | 21000 | 885/686 | 6 | 530/530 | 395 | 56 |
| auction_whale | 3/0/2 | 45001 | 1 | 1000/933 | 6 | 530/530 | 203 | 23 |
| blind_astra | 1/1/2 | 10595 | 8663 | 888/692 | 12 | 582/515 | 630 | 38 |
| blind_opus | 3/1/2 | 43653 | 1 | 955/707 | 4 | 575/485 | 186 | 26 |
| blind_sol | 1/1/2 | 5398 | 1560 | 885/681 | 12 | 563/530 | 720 | 38 |
| capacity_buyer | 1/1/2 | 13027 | 12000 | 1000/820 | 12 | 530/530 | 345 | 38 |
| cheap_drill_lock | 1/1/2 | 13027 | 12000 | 1000/818 | 12 | 530/530 | 297 | 38 |
| deadline_sniper | 2/1/2 | 18601 | 1 | 884/687 | 6 | 530/530 | 430 | 56 |
| drill_hoarder | 1/1/2 | 13027 | 12000 | 1000/701 | 12 | 530/530 | 309 | 38 |
| edge_class_position | 2/2/0 | 32029 | 1 | 884/544 | 3 | 38312/318 | 991 | 4 |
| edge_coast | 2/2/0 | 32029 | 1 | 884/546 | 3 | 38305/333 | 964 | 4 |
| edge_first_till | 2/2/0 | 32029 | 1 | 885/541 | 3 | 38313/333 | 937 | 4 |
| edge_growth_term | 2/2/0 | 32029 | 1 | 885/541 | 3 | 76176/288 | 975 | 4 |
| edge_headroom | 2/2/0 | 32029 | 1 | 884/543 | 3 | 38314/348 | 995 | 4 |
| edge_local_receipts | 2/2/0 | 32029 | 1 | 884/544 | 3 | 38312/318 | 991 | 4 |
| edge_passed_lots | 2/2/0 | 39501 | 1 | 884/535 | 5 | 76191/333 | 944 | 4 |
| edge_portfolio | 3/2/0 | 42033 | 1 | 883/542 | 5 | 38292/303 | 893 | 3 |
| edge_price_impact | 2/1/0 | 32029 | 1 | 884/679 | 3 | 38413/379 | 672 | 169 |
| edge_priority_ladder | 2/2/0 | 32029 | 1 | 885/543 | 3 | 38298/333 | 926 | 4 |
| edge_quiet_close | 2/2/0 | 32021 | 1 | 883/536 | 3 | 38310/303 | 1044 | 4 |
| edge_rating_upside | 2/2/0 | 31891 | 1 | 884/536 | 3 | 38320/333 | 891 | 4 |
| edge_refinance | 2/1/0 | 32029 | 1 | 884/552 | 3 | 38330/348 | 980 | 169 |
| edge_refinance_portfolio | 3/1/0 | 42033 | 1 | 883/563 | 5 | 38312/348 | 990 | 85 |
| edge_refund_float | 2/2/0 | 32029 | 1 | 884/540 | 3 | 38309/303 | 932 | 4 |
| edge_release_wave | 2/2/0 | 32029 | 1 | 884/546 | 3 | 38310/303 | 993 | 4 |
| edge_runway | 2/2/0 | 32029 | 1 | 884/544 | 3 | 38312/318 | 991 | 4 |
| edge_selective_second | 2/2/0 | 32028 | 1 | 885/541 | 3 | 38288/273 | 1006 | 4 |
| edge_selective_twin_ladder | 3/2/0 | 42033 | 1 | 883/549 | 5 | 38306/318 | 918 | 3 |
| edge_sister_quote | 2/2/0 | 32029 | 1 | 884/544 | 3 | 38312/318 | 991 | 4 |
| edge_spare_drill | 2/2/0 | 32029 | 1 | 884/544 | 3 | 38312/318 | 991 | 4 |
| edge_supply_frontier | 2/2/0 | 31856 | 1 | 885/546 | 4 | 38298/303 | 908 | 4 |
| edge_twin_bid | 3/1/0 | 42034 | 1 | 884/551 | 5 | 38313/303 | 1019 | 85 |
| edge_twin_ladder | 3/2/0 | 42034 | 1 | 884/539 | 5 | 38286/288 | 980 | 3 |
| edge_wallet_option | 3/2/0 | 42095 | 1 | 885/547 | 4 | 38290/303 | 965 | 3 |
| idle | 0/0/3 | 1 | 1 | 1000/926 | 7 | 0/0 | 208 | 6 |
| late_starter | 1/1/2 | 13027 | 12000 | 1000/673 | 12 | 523/0 | 488 | 38 |
| monopoly_fixed | 1/1/2 | 13027 | 12000 | 884/687 | 12 | 530/530 | 420 | 38 |
| ours | 2/2/0 | 32029 | 1 | 884/544 | 3 | 38312/318 | 991 | 4 |
| ours_opus1 | 2/1/0 | 26110 | 1 | 883/595 | 4 | 38377/470 | 892 | 169 |
| ours_v0 | 0/2/0 | 2344 | 12 | 885/519 | 12 | 38261/258 | 1119 | 2 |
| ours_v1 | 2/2/0 | 32029 | 1 | 884/544 | 3 | 38312/318 | 991 | 4 |
| ours_v2 | 2/2/0 | 32029 | 1 | 884/544 | 3 | 38312/318 | 991 | 4 |
| parallel_fallback | 2/1/2 | 20912 | 22000 | 884/686 | 12 | 530/530 | 426 | 56 |
| price_dumper | 1/0/3 | 13027 | 12000 | 885/914 | 12 | 15/15 | 360 | 31 |
| random_bot | 2/1/3 | 22479 | 17835 | 932/771 | 11 | 93/15 | 249 | 36 |
| rating_drain | 1/1/3 | 13027 | 12000 | 891/633 | 12 | 333/333 | 515 | 25 |
| rating_raid | 1/1/2 | 13027 | 12000 | 885/667 | 12 | 528/424 | 486 | 38 |
| reference | 0/0/1 | 1 | 1 | 1000/913 | 6 | 679/0 | 193 | 2 |
| reputation_buyer | 1/1/2 | 13027 | 12000 | 885/668 | 12 | 524/288 | 474 | 38 |
| rival_best | 3/1/0 | 43656 | 1 | 885/603 | 5 | 38362/470 | 748 | 85 |
| undercutter | 1/1/3 | 13027 | 12000 | 885/772 | 12 | 77/61 | 468 | 25 |
| zone_follower | 1/1/3 | 13027 | 12000 | 884/695 | 12 | 174/121 | 464 | 25 |
| anti_queue@manifest | 3/1/0 | 43656 | 1 | 840/607 | 5 | 38365/470 | 721 | 85 |
| anti_dump@manifest | 3/1/0 | 43656 | 1 | 885/621 | 5 | 38312/15 | 458 | 85 |
| anti_auction_cap@manifest | 2/1/0 | 36952 | 1 | 885/606 | 3 | 38368/470 | 832 | 169 |
| gcab9704ce13e | 3/1/0 | 43331 | 1 | 1000/826 | 7 | 227780/379 | 432 | 85 |
| g0565df37a507 | 0/0/0 | 2 | 1 | 1000/855 | 5 | 76286/15 | 558 | 26 |
| ge87fd406761d | 3/1/0 | 42598 | 1 | 977/807 | 3 | 38510/333 | 323 | 85 |
| g2b99727ac938 | 2/1/0 | 26081 | 51994 | 1000/798 | 4 | 606718/394 | 385 | 169 |
| g25819ecaf057 | 2/1/0 | 32234 | 29507 | 1000/845 | 5 | 76322/15 | 585 | 169 |
| ga2ee64247cb9 | 2/1/0 | 39155 | 1 | 961/835 | 4 | 38397/227 | 398 | 169 |
| gbb0f6ad1abde | 3/1/0 | 46076 | 1 | 1000/819 | 7 | 152077/379 | 347 | 85 |
| gb483d7ca97a7 | 2/0/0 | 20145 | 1 | 1000/908 | 5 | 76346/455 | 652 | 78 |
| g81c2f690226f | 2/1/0 | 31126 | 1 | 1000/845 | 2 | 9091086/15 | 953 | 169 |
| g078144047b2c | 0/1/0 | 2 | 1 | 1000/822 | 7 | 265899/697 | 385 | 22 |
| ge656de1c3173 | 2/1/0 | 15382 | 32699 | 886/840 | 12 | 38489/15 | 527 | 169 |
| g814368ffd8cc | 3/1/0 | 43149 | 1 | 1000/846 | 5 | 76391/318 | 384 | 85 |

A separate survey on 26 fresh known maps covered each of the 64 requested interventions 26 times across the twelve presets and the parameter-drawn family. The fresh maps reached 47/64 measured cells, including 16 games with under 20% mean free supplier capacity. Combining both surveys reached 47/64 measured cells. The minimum mean free share in the fresh survey was 6.9%. Each family contributes two maps. This is still a small sample per family.

| Auction | Drills | Fresh retail 0 | Fresh retail 1 | Fresh retail 2 | Fresh retail 3 |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 54 | 5 | 15 | 8 |
| 0 | 1 | 60 | 9 | 20 | 2 |
| 0 | 2 | 8 | 0 | 1 | 0 |
| 0 | 3 | 4 | 0 | 1 | 0 |
| 1 | 0 | 86 | 11 | 37 | 55 |
| 1 | 1 | 96 | 5 | 27 | 14 |
| 1 | 2 | 7 | 0 | 4 | 0 |
| 1 | 3 | 5 | 0 | 1 | 0 |
| 2 | 0 | 140 | 19 | 77 | 155 |
| 2 | 1 | 208 | 17 | 87 | 21 |
| 2 | 2 | 22 | 1 | 10 | 0 |
| 2 | 3 | 4 | 0 | 0 | 0 |
| 3 | 0 | 78 | 13 | 52 | 86 |
| 3 | 1 | 72 | 4 | 42 | 10 |
| 3 | 2 | 4 | 0 | 6 | 0 |
| 3 | 3 | 1 | 0 | 0 | 0 |

The measured-pressure extension used the 1,664 cross-map outcomes to identify sparse regions and choose nearby observed interventions. It then played 768 additional known Sunday maps. Of these, 163 landed in their requested physical cell. Updating the funding profile, requested intensity and installed capacity on fresh maps reached 56 physical cells. Across the three pressure surveys, 64/64 physical cells were observed. Frequency within each cell and the payoff of a particular strategy still need independent maps. The long-run planner can repeat this procedure as new evidence arrives.

| Auction | Drills | Targeted retail 0 | Targeted retail 1 | Targeted retail 2 | Targeted retail 3 |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 7 | 4 | 3 | 17 |
| 0 | 1 | 19 | 5 | 1 | 19 |
| 0 | 2 | 17 | 6 | 1 | 11 |
| 0 | 3 | 6 | 5 | 0 | 2 |
| 1 | 0 | 0 | 0 | 1 | 17 |
| 1 | 1 | 6 | 15 | 1 | 35 |
| 1 | 2 | 10 | 39 | 8 | 39 |
| 1 | 3 | 13 | 25 | 1 | 22 |
| 2 | 0 | 0 | 0 | 0 | 17 |
| 2 | 1 | 5 | 13 | 12 | 33 |
| 2 | 2 | 4 | 14 | 26 | 41 |
| 2 | 3 | 3 | 9 | 15 | 8 |
| 3 | 0 | 0 | 2 | 2 | 19 |
| 3 | 1 | 0 | 4 | 9 | 18 |
| 3 | 2 | 24 | 30 | 37 | 35 |
| 3 | 3 | 4 | 16 | 8 | 5 |

Across all 3,584 PressureBot games cell counts ranged from 1 to 382. The three experiments use different sampling designs, so these frequencies describe coverage and cannot estimate the probability of a Sunday field.

| Auction | Drills | Pooled retail 0 | Pooled retail 1 | Pooled retail 2 | Pooled retail 3 |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 87 | 11 | 23 | 31 |
| 0 | 1 | 101 | 17 | 26 | 26 |
| 0 | 2 | 27 | 6 | 4 | 11 |
| 0 | 3 | 10 | 5 | 1 | 2 |
| 1 | 0 | 129 | 16 | 60 | 103 |
| 1 | 1 | 198 | 25 | 66 | 74 |
| 1 | 2 | 22 | 39 | 19 | 39 |
| 1 | 3 | 18 | 25 | 2 | 22 |
| 2 | 0 | 218 | 29 | 120 | 269 |
| 2 | 1 | 382 | 47 | 155 | 90 |
| 2 | 2 | 30 | 15 | 51 | 41 |
| 2 | 3 | 7 | 9 | 15 | 8 |
| 3 | 0 | 112 | 21 | 77 | 159 |
| 3 | 1 | 157 | 15 | 77 | 42 |
| 3 | 2 | 31 | 30 | 63 | 35 |
| 3 | 3 | 5 | 16 | 8 | 5 |

## Distributed proof, performance and reproducibility

The process tests published a 640-unit stage and ran the real leader/helper scheduling loops in independent processes with at most eight workers in total. Incoming directories were direct shared copies in this fixture. A following stage was generated from pooled data. Extras can appear in the following stage’s input totals.

| Experiment | Units credited by machine | Duplicate submissions | Distinct completed | Spawn/no-kit replays agreeing |
| --- | --- | --- | --- | --- |
| 1 helper | leader 376, helper 264 | 4 (0.63%) | 640 | 8/8 |
| helper killed after 320 pooled units | leader 480, helper 160 | 4 (0.63%) | 640 | 8/8 |
| 3 simultaneous helpers | leader 237, helpers 131 / 139 / 133 | 7 (1.09%) | 640 | 24/24 |

The same three process fixtures were repeated against the release. All 1,920 planned units completed and the next plans used contributions from every participating machine.

| Release check | Credited units | Duplicate submissions | Checked no-kit replays |
| --- | --- | --- | --- |
| 1 helper(s) | helper-0 283, leader 357 | 13 (2.03%) | 8 |
| helper loss | helper-0 162, leader 478 | 6 (0.94%) | 8 |
| 3 helper(s) | helper-0 150, helper-1 138, helper-2 151, leader 201 | 13 (2.03%) | 24 |

The leader starts at the front. Each helper permutes the published list using the plan and machine name, reimports finished units, leaves the short tail to the leader, and plays independently seeded extra cases between plans. Heartbeats from the previous ten minutes size stage extensions. Planned work is bounded against the leader’s measured speed to leave a path through E if helpers vanish. Incoming JSON has bounded files, incremental offsets, record validation and an import time budget. Unknown unit ids are ignored and a partial last line waits for completion. Disagreeing duplicates prefer a local leader replay and quarantine incompatible helper rows. An unrecognised format gives exit code 75. A stopped leader picks up unfinished units. There are no leases to recover.

The calibrated Sunday test took 79.21 seconds for 200 full matches with eight workers. A 500-tick mixed profile recorded 4.13 million calls in 1.785 s under cProfile. Trading decisions used 0.156 s self time, price options 0.087 s and engine shopping 0.051 s. Maps and projected immutable geometry are cached by complete map settings. Shared player snapshots are used only for the read-only registered atlas policies. Fifty saved pairs compared the default detached-view simulation to the atlas fast path with the same prior and registry. All 1,000 final net worths matched. The replay establishes equality on those sampled games.

Plan ids hash canonical JSON using SHA-256. Random streams use integer SHA-derived seeds, signed score packing is explicitly little-endian, and case and parameter draws round on a fixed decimal grid. The engine uses Java-style rounding and ordered floating-point aggregation where the game does. Python policy heuristics still contain binary floating-point operations. Linux fork versus Linux spawn without the external kit and with different hash seeds agreed in the 40 helper replays above. Native Windows, macOS, Apple silicon and real Git copy delays were not exercised in this build. A pool disagreement is visible in both outputs. Fresh clones carry the kit map and generation settings under `sim/kit`.

An additional 128 stratified random hybrid genomes played paired 50-tick robustness matches with 3–10 second lots, both auction modes and visibility variations. Fork with the kit and spawn without the kit used different Python hash seeds. Packed all-seat scores and every pressure metric agreed in 128/128 cases.

An independent quarter-hour case seed ran A–E under spawn with the kit disabled. Its measurements below incorporate the subsequent contract-id correction, replayed on the 71 affected units. Ten compact results changed. The release proof used the correction from the start. It completed 1,744 units. Its refitted auction valuation scored R² 0.643 and MAE 3,065,175 credits on 31 held-out maps. The earlier preliminary trial’s original asset-only model scored R² −0.333. Adding the margin and funding terms raised it to 0.075 on that preliminary split. The independent-seed result is the separate check.

A separate no-kit spawn replay reproduced the ten corrected contract-gap outcomes and eight role-split pressure outcomes under another process hash seed. Reinstating the old observation reproduced the ten earlier rows.

## Coverage in the quarter-hour run

The following counts are weighted by matches in the completed release proof. The pressure calibration above has its own balanced design. Sampled case settings can be reused by many strategies, so the two experiments answer different questions. Three maps is the reporting threshold for a replicated comparison. The trial report also shows the denominator for each stage.

| Case or pressure dimension | Range or categories | Steps | Units in each step |
| --- | --- | --- | --- |
| family | abundant_supply, cheap_vs_expensive_suppliers, default_like, few_big_zones, few_outposts, high_overlap, huge_shelves, many_small_zones, no_overlap, one_supplier, scarce_supply, tiny_shelves, sampled | 13 | 11 / 55 / 12 / 32 / 6 / 65 / 21 / 33 / 55 / 26 / 110 / 121 / 497 |
| shape | sunday, robustness | 2 | 1031 / 13 |
| teams | 8, 12, 20 | 3 | 6 / 7 / 1031 |
| absent | 0, 1, 2 | 3 | 430 / 191 / 423 |
| mark | known, varied | 2 | 806 / 238 |
| seat | first, seeded, last | 3 | 364 / 380 / 300 |
| field | mixed, blind, weak, hostile, invasion, population, pressure | 7 | 157 / 218 / 125 / 24 / 63 / 19 / 438 |
| layout | uniform, mixed, concentrated | 3 | 60 / 204 / 174 |
| playingTicks | 50, 300, 400, 500, 600, 700, 1800 | 7 | 3 / 76 / 76 / 591 / 165 / 127 / 6 |
| auctionStrategy | SEQUENTIAL, ZONE_PARALLEL | 2 | 1032 / 12 |
| auctionRoundDurationSeconds | 3, 5, 10 | 3 | 236 / 256 / 552 |
| publicStoreVisibility | False, True | 2 | 1044 / 0 |
| playerStoreRevenueVisibility | False, True | 2 | 1039 / 5 |
| playerStoreRevenueSummaryVisibility | False, True | 2 | 1044 / 0 |
| playerSupplierAssociationsVisibility | False, True | 2 | 1039 / 5 |
| exposeQueuedDemand | False, True | 2 | 1039 / 5 |
| Sunday outposts | 38, 40 | 2 | 138 / 893 |
| demandPerCustomer (known) | 1.5, 1.66 | 2 | 392 / 414 |
| demandPerCustomer (varied) | 0.9–2.4 | 4 | 49 / 40 / 131 / 18 |
| demandElasticityK (known) | 3.0 | 1 | 806 |
| demandElasticityK (varied) | 1.8–4.4 | 4 | 141 / 34 / 19 / 44 |
| contractCancelPenaltyPercent (known) | 20 | 1 | 806 |
| contractCancelPenaltyPercent (varied) | 5–45 | 4 | 64 / 30 / 87 / 57 |
| maxContractDurationFraction (known) | 0.1, 0.5 | 2 | 412 / 394 |
| maxContractDurationFraction (varied) | 0.07–0.6 | 4 | 44 / 101 / 63 / 30 |
| initialRating (known) | 3.0 | 1 | 806 |
| initialRating (varied) | 2.3–3.7 | 4 | 71 / 98 / 25 / 44 |
| minRating (known) | 0.5 | 1 | 806 |
| minRating (varied) | 0.25–1 | 4 | 14 / 109 / 43 / 72 |
| maxRating (known) | 5.0 | 1 | 806 |
| maxRating (varied) | 4.5–6.0 | 4 | 127 / 33 / 18 / 60 |
| fulfillmentTarget (known) | 0.8 | 1 | 806 |
| fulfillmentTarget (varied) | 0.65–0.91 | 4 | 75 / 17 / 89 / 57 |
| fulfillmentRewardScale (known) | 0.02 | 1 | 806 |
| fulfillmentRewardScale (varied) | 0.01–0.04 | 4 | 39 / 105 / 37 / 57 |
| stockoutPenaltyScale (known) | 0.05 | 1 | 806 |
| stockoutPenaltyScale (varied) | 0.025–0.08 | 4 | 50 / 44 / 49 / 95 |
| ratingDeltaScale (known) | 0.05 | 1 | 806 |
| ratingDeltaScale (varied) | 0.025–0.08 | 4 | 73 / 29 / 26 / 110 |
| startingBalance (known) | 100000 | 1 | 806 |
| startingBalance (varied) | 60000–150000 | 4 | 29 / 104 / 59 / 46 |
| map outposts_per_team | 1.1–3.8 | 4 | 1 / 1039 / 4 / 0 |
| map people_per_team | 130–720 | 4 | 164 / 77 / 173 / 83 |
| map outposts_per_zone | 2–10 | 4 | 94 / 137 / 173 / 93 |
| map two_zone_share | 0–0.88 | 4 | 67 / 80 / 195 / 155 |
| map population_spread | 0–0.88 | 4 | 165 / 85 / 140 / 107 |
| map supplier_count | 1–14 | 4 | 147 / 89 / 157 / 104 |
| map capacity_multiplier | 0.25–3 | 4 | 84 / 85 / 165 / 165 |
| map base_price | 9–48 | 4 | 74 / 149 / 172 / 102 |
| map supplier_price_spread | 0–0.86 | 4 | 101 / 92 / 157 / 147 |
| map supplier_capacity_spread | 0–0.86 | 4 | 140 / 77 / 169 / 111 |
| map shelf_remaining_demand_share | 0.03–0.96 | 4 | 95 / 168 / 147 / 87 |
| map starting_demand_spread | 0–0.65 | 4 | 89 / 146 / 98 / 164 |
| map allow_monopoly | false, true | 2 | 246 / 251 |
| map allow_duopoly | false, true | 2 | 240 / 257 |
| map allow_complete_shelf | false, true | 2 | 248 / 249 |
| pressure cash | 0.015–1.0 linear | 4 | 148/113/189/42 |
| pressure multiple | 0.001–1.0 geometric | 4 | 257/215/223/42 |
| pressure capacity | 0.001–1.0 geometric | 4 | 27/188/282/133 |
| pressure premium | 0.0–1.5 linear | 4 | 436/3/1/0 |
| pressure price | 0.01–1.0 linear | 4 | 11/62/185/181 |
| pressure demand | 0.05–12.0 geometric | 4 | 5/3/1/431 |
| pressure free_share | 0.025–1.0 geometric | 4 | 5/3/1/431 |
| pressure term_share | 0.04–1.0 geometric | 4 | 103/199/246/244 |
| pressure lots | early, best, late, hot, random | 5 | 330 / 103 / 5 / 1 / 3 |
| pressure bid | high, steps, late | 3 | 334 / 1 / 105 |
| pressure drills | cheap, spread, busy | 3 | 130 / 131 / 179 |
| pressure when | open, stagger, release | 3 | 432 / 1 / 7 |
| pressure movement | fixed, slide, undercut, average, saw, shock, dump, pulse, adaptive | 9 | 330 / 5 / 3 / 1 / 1 / 1 / 1 / 96 / 6 |
| pressure shelf | full, intermittent | 2 | 432 / 7 |
| pressure cancel | False, True | 2 | 3 / 436 |
| pressure basis | cash, value | 2 | 436 / 2 |
| pressure wanted | 0, 1, 2 | 3 | 0 / 7 / 431 |
| pressure profile | independent, sustained, squeeze, merchant, service, cashflow, separate_roles | 7 | 7 / 65 / 108 / 17 / 139 / 102 / 0 |

| Genome dimension | Range | Steps | Units in each step |
| --- | --- | --- | --- |
| our first_cap | 0.05–1.0 | 3 | 152 / 270 / 187 |
| our second_cap | 0.02–0.65 | 3 | 114 / 258 / 237 |
| our prepay | 0.05–1.0 | 3 | 0 / 0 / 208 |
| our cover | 0.05–8.0 | 3 | 0 / 0 / 0 |
| our reserve | 0.01–0.5 | 3 | 75 / 0 / 0 |
| our premium | 0.02–0.2 | 4 | 0 / 0 / 0 / 0 |
| our volume | 0.25–4.0 | 3 | 75 / 0 / 0 |
| our free_share | 0.1–1.0 | 3 | 0 / 4 / 4 |
| our undercut | 0.01–0.12 | 4 | 0 / 0 / 0 / 0 |
| our price_premium | 0.02–0.3 | 4 | 0 / 0 / 2 / 2 |

## Interpreting the long run

The long run measures the sampled options, maps, fixed policies and pressures. Event order inside a match, every real opponent program, every possible organiser map and every deployment delay remain outside that sample. Deterministic matches do not remove uncertainty about which maps, fields or finish tick Sunday brings. The three-map competitions reuse rounds, thresholds are explored repeatedly, and intervals are screening heuristics. Require several comparable fields and a useful guard sample before treating a conditional rule or cap table as contest evidence. The latest report gives every case dimension, the number of matches per step, refinements, stage breadth, held-out errors and empty cells. [Measured tables](atlas-tables.md)

Offline reproduction of the larger controls uses `python3 -m sim.atlas.verify anchors DIR`, `parity DIR`, `envelope DIR`, `maps FILE`, or `profile FILE`. Each proof directory must be fresh. The envelope command plays all six funding profiles in one run and checks every reference against the resulting envelope. The separate `crossmap` proof checks the interventions on more maps. Use `frontier DIR --evidence-dir CROSSMAP_DIR` to validate targeting of sparse measured cells. The `hybrids` proof accepts `--start-method fork|spawn`. The no-kit map check verified all 240 repository fixtures. The bundled fixture and generator settings matched the external kit. The separate `python3 -m sim.atlas.poolcheck` exercises scheduling, loss of a helper, duplicate checks and spawn replays. The build left the default leader data directory available for the long run.
