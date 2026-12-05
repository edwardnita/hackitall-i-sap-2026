# Atlas, run 1 · The Spice Rush

**Choose the refinancing portfolio as the Atlas 1 challenger, `ours_atlas`.** On 48 fresh three-map contests at the known 500-tick settings it had zero missed outposts, finished in the top seven every time and averaged rank **1.25**. Current `ours` averaged **1.40**. The portfolio earned **796,493 more credits per round** on paired maps (95% interval +553,450 to +1,039,536). The estimated 0.15-place rank improvement has a 95% half-width of 0.18 places.

The policy values the first site against alternatives, is more selective about the second, and bids less when an equally good site is still to come. It insures the smallest part of a crowded order and refinances only after a cheaper replacement activates. Those first two auction rules and the order ladder account for most of the measured advantage. In the 57 atlas pairs shared with `ours`, the complete fixed policy gained 394,063 credits per round, and the three-rule combination gained 362,768. The independent field study makes the case for keeping the current bot available against strong rivals and copies.

The frozen GeneBot uses the catch-up second-site cutoff, twin bid discount, order ladder, refinancing and visibility-gated local receipts. It matched the selected fixed benchmark on **2,880 of 2,880 team scores** in the fresh confirmation. The gauntlet adapter accepts an announced horizon and otherwise starts from 500. No additional Stage E switch passed. [Registered policy](../../sim/policies/ours_atlas.py)

**Gauntlet at cutoff.** The portfolio completed 1528 of the 1,800 holdout cells before the wall-clock cutoff. All 1800 train cells were freshly run for both challengers. The baseline holdout has 0 fresh results. Its earlier full 1,800-cell run used the same policy, schedule and attacker manifest. The official score-only command validated all 1,800 earlier baseline rows against the current schedule. The tables compare only portfolio holdout cells already saved at the cutoff. [Earlier baseline holdout](../../data/tournaments/duel_round1/ours.jsonl) The portfolio stayed fixed throughout. The original CLI raw files provide the complete train record and the cutoff file freezes the exact paired holdout sample. On those paired holdout cells the portfolio missed an outpost in [1173] and the baseline in [1173]. [Complete scoreboard breakdowns](../../data/tournaments/atlas-run1/gauntlet-scoreboards.md) Both missed cell 1173, an eight-team, 50-tick, unannounced parallel auction with a 50,000-credit wallet and a one-outpost cap. On the completed holdout pairs the mean ratio difference was +0.0597 ± 0.0142 across cells, or ±0.0171 with repeated uses of each map grouped together. Unplayed cells can change the overall result.

## The rules a player can follow

1. **If a lot opens, value the traffic it adds.** Use public zone populations, sold neighbours, shelf size, supplier prices and free supply. Outside a qualification squeeze, compare the first site with the 75th percentile of the remaining sites. Hunting early lots cost 2.46 million credits per round against the centre on 22 paired ordinary cases. A last affordable site outranks a better site that may never open.
2. **If we already own a site, wait for a better second site.** In every round, raise the cutoff to the 90th percentile and cap the second payment at 55% of estimated trading value while retaining seed-order cash. The stricter cutoff gained 209,093 credits per round over 57 fixed-policy pairs, but lost 100,844 on the 25 population pairs. A thin field with few useful lots can reward the ordinary cutoff. Restricting the bot to one site cost 2.33 million on 22 pairs.
3. **If a comparable site is still to come, discount a contested bid.** For a future site in the same zones with at least as much shelf, divide the planned counter by two for one twin or three for two or more. The twin switch gained 319,417 in blind fields and lost 194,998 in mixed fields (11 pairs each). Skip the discount when qualification is at risk.
4. **If we still lack a site as lots run short, bid for qualification.** The trigger is remaining lots ≤1.25 × teams still seeking a site. Ordinarily open around 11 credits and allow for the 150 ms deadline guard. In a squeeze act at the first affordable opportunity. On the last sequential lot the whole wallet is available. Deadline-only bids lost 589,799 credits per round on 22 pairs. The insurance toggle made no difference in those 22 rounds, but 1,504 full atlas units did end storeless.
5. **If the auction leaves cash, start trading at tick zero.** Fund the two sites in proportion to missing profitable flow. Preserve enough for a short profitable order when the full opening does not fit. Waiting to tick one lost 248,107 credits in eight blind pairs but gained 191,800 against eight weak fields. The direction of that trade-off depends on early drill competition.
6. **If a drill is busy, protect the small part of an order that can still fit.** Read capacity, active usage and our own queues. Start with the cheapest feasible source, insure the smallest chunk at list +2 or +3 when affordable and below the target price, and leave the other chunks at list. Cancel a missed queue and try alternatives. The ladder gained 130,748 ± 126,081 credits on 57 pairs. Insisting on one drill lost 829,283 on 22 pairs. On an uncrowded single chunk the premium buys no protection.
7. **If a cheaper drill opens during an expensive line, refinance only with cash to spare.** Match the old expiry, require six or more ticks remaining, at least twice the replacement cost in cash, twice the required capacity free and more than 5% savings after penalty. Keep the old line until the replacement activates. This gained 136,585 in mixed fields but lost 37,287 against blind opponents (11 pairs each). Across all 57 pairs the gain was 10,630 ± 67,355.
8. **If shelves are tight, raise price enough to serve available units.** Otherwise start from the midpoint of reference price and effective delivery cost, allowing for the prepaid activation tick. Size subsequent orders against projected sales and a 0.65-tick buffer. A forced stock-clearing price lost 4.22 million credits per round on 22 pairs. A rolling four-tick supply rule lost 1.62 million. A real shortage can still justify either a short line or a higher quote.
9. **If rating can still earn future customers, fund a discount.** With evidence of rival trading, the base discount is up to 12%, fades with time remaining and stops adding value at the rating ceiling. In a monopoly collect margin. Forced midpoint pricing and disabling adaptive rating each lost 678,815 credits on the same 22 pairs because those switches share a pricing path. The local-receipts filter moved zero credits in 57 known pairs. It ignores a neighbour’s quote after two consecutive ticks with no local receipts, and requires visible rival quotes and local financials.
10. **If the last delivery cannot pay back, stop buying.** Compare expected sales with the prepaid term and refund on a live line. A contract ending at T+1 can pay when twice the cancellation percentage is below 100%. Assume 500 ticks absent an announcement. Read a public contract-limit rejection to correct the legal term. A forced three-tick sell-down lost 393,202 ± 179,550 credits on 64 pairs. Continuing ordinary supply gained 1.21 million ± 1.87 million on 67 known pairs across round lengths. The finish tick remains a material uncertainty.

## What actually ran

The server stopped in B. Its journal has five more units than its last status line. MacBook 1 resumed that checkpoint under the same logical machine name and reached E. The leader's 20,907/20,907 is the E-stage total. Each of the 101,166 published A–E units has a result in the pooled journals.

| Physical source | Full matches added | Auctions only added | Distinct units added |
|---|---:|---:|---:|
| Server checkpoint | 17,301 | 14,069 | 31,370 |
| MacBook 1 after the checkpoint | 55,397 | 0 | 55,397 |
| MacBook 2 | 215,256 | 1,859 | 217,115 |
| **Pool** | **287,954** | **15,928** | **303,882** |

All 31,370 checkpoint units agree with MacBook 1. Its copy holds 86,767 units in total. MacBook 2’s last status was an incomplete Stage E helper, with 3,879 of 4,005 units filled on its active plan. Its journals submitted 226,224 rows, including 459 repeats within its own files. The contribution table counts actual rows across the journals. All 8,650 shared leader/helper units agreed on strategy and case indices, the entire score vector and the pressure readings. MacBook 2 supplied 14,399 additional planned units and 202,716 distinct extra full matches. No separate Windows or rented-server result was present. Stage counts below exclude extras. [Full analysis tables](atlas-tables.md)

| Stage | Planned and completed | Comparison groups with three maps |
|---|---:|---:|
| A · screen | 7,581 | 0 / 7,216 |
| B · blocks and auctions | 27,768 | 519 / 22,532 |
| C · cross blocks | 8,766 | 0 / 6,887 |
| D · opponents and populations | 36,144 | 2,767 / 22,243 |
| E · conditional switches | 20,907 | 552 / 3,864 |

The search played 1,096 of 100,000 cross-block combinations and 10,863 of 15,129 ordered invasion pairs in the report's design count. The auction valuation missed held-out worth by 2.46 million credits on average over 1,278 maps (R² 0.347). A fitted auction ceiling cannot resolve a close choice between two bids. Forty observable Stage E rules each faced both constant treatments. None cleared both paired comparisons and the varied-settings guard. [Design and rule tables](atlas-tables.md)

## How the ranking works

A missed outpost in any round puts a team below all clean teams. Then add the three net worths by stable rival seat. One is the best rank. A match ratio of 1 ties the richest rival, and the ratio stops at 2. The atlas first requires comparable fields, then minimises the worst loss of rank relative to another strategy on the same maps, then uses mean rank. A hostile majority and varied settings can veto a candidate.

Across the original known settings, the first three with six comparable field groups were the refinancing portfolio, current `ours`, and `g7c567a149231` (the Opus trading hybrid). Their worst paired losses were 0.368, 0.421 and 0.579 of the available rank range. Those differences come from one population final each. The two leaders tied the best measured three-round rank on mixed, blind and weak fields. The single-round ratio-regret rule selected `gb58851f18d2a`. It delays opening, spreads short contracts across drills and undercuts at retail. Changing the objective from three-round finishing place to single-round relative worth changes the winner.

For the decision, the known Sunday slice has 20 teams, 40 sites, sequential lots, 500 ticks, 100,000 starting credits, elasticity 3, cancellation penalty 20%, code rating constants, demand 1.50 or 1.66, contract fraction 0.10 or 0.50, and all visibility flags off. No original finalist had same-roster three-map comparisons in all three ordinary fields after that restriction. We retained the three finalists with the strongest comparable coverage and gave each the same fresh 500-tick maps before opening the gauntlet holdout.

The confirmation used 12 independent three-map contests in each of four fields, 10-second lots, and no disconnected seats. The fourth field uses weak and blind bots with a small hostile minority. Each contest kept the same roster for all three maps. Within each field, regret is mean rank minus the best finalist's mean rank on those exact contests. Each field gets equal weight. The varied slice, hostile fields and independent team-bot replays check failure modes. They do not train a new rule.

Across the entire pool, 1,504 full-match focal rounds ended without an outpost, affecting 98 strategies. Another 41 auction-only trials ended storeless. Full matches cover 9,672 strategies and 245,337 distinct strategy/case pairs. The counts below show why all-game averages have different precision.

| Atlas finalist | Full units | Distinct cases | Auctions only | Full DNQ | Strict 500 cases | Varied cases |
|---|---|---|---|---|---|---|
| Refinance portfolio | 619 | 426 | 0 | 0 | 125 | 107 |
| Current ours | 620 | 426 | 0 | 0 | 126 | 114 |
| Opus hybrid | 638 | 445 | 0 | 0 | 131 | 112 |
| edge_passed_lots | 436 | 242 | 0 | 0 | 71 | 59 |
| anti_dump@manifest | 426 | 232 | 0 | 0 | 67 | 53 |
| team_c12 | 416 | 224 | 0 | 0 | 72 | 56 |
| ours_opus1 | 441 | 247 | 0 | 0 | 74 | 63 |
| edge_quiet_close | 441 | 248 | 0 | 0 | 73 | 65 |
| edge_wallet_option | 433 | 240 | 0 | 0 | 71 | 59 |
| edge_twin_bid | 429 | 235 | 0 | 0 | 68 | 59 |

## The decision on 500 ticks

Each row contains 36 matches and 12 disjoint finals. Regret is in finishing places.

| Field | Finalist | DNQ | Rank | Top 3 | Top 7 | Mean / best | P10 / best | Regret |
|---|---|---|---|---|---|---|---|---|
| mixed | Refinance portfolio | 0 | 1.00 | 100% | 100% | 1.693 | 1.108 | 0.00 |
| mixed | Current ours | 0 | 1.00 | 100% | 100% | 1.465 | 0.935 | 0.00 |
| mixed | Opus hybrid | 0 | 1.75 | 92% | 92% | 1.147 | 0.710 | 0.75 |
| blind | Refinance portfolio | 0 | 1.00 | 100% | 100% | 1.596 | 1.132 | 0.00 |
| blind | Current ours | 0 | 1.00 | 100% | 100% | 1.493 | 1.155 | 0.00 |
| blind | Opus hybrid | 0 | 1.42 | 92% | 100% | 1.167 | 0.717 | 0.42 |
| weak | Refinance portfolio | 0 | 1.00 | 100% | 100% | 1.725 | 1.107 | 0.00 |
| weak | Current ours | 0 | 1.08 | 100% | 100% | 1.577 | 0.841 | 0.08 |
| weak | Opus hybrid | 0 | 1.42 | 92% | 100% | 1.194 | 0.664 | 0.42 |
| population | Refinance portfolio | 0 | 2.00 | 83% | 100% | 0.995 | 0.729 | 0.00 |
| population | Current ours | 0 | 2.50 | 75% | 100% | 0.882 | 0.574 | 0.50 |
| population | Opus hybrid | 0 | 5.17 | 25% | 75% | 0.603 | 0.325 | 3.17 |

| Finalist | Mixed regret | Blind | Weak | Population | Worst | Mean rank | Rank minus choice, 95% |
|---|---|---|---|---|---|---|---|
| Refinance portfolio | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.25 | +0.00 ± 0.00 |
| Current ours | 0.00 | 0.00 | 0.08 | 0.50 | 0.50 | 1.40 | +0.15 ± 0.18 |
| Opus hybrid | 0.75 | 0.42 | 0.42 | 3.17 | 3.17 | 2.44 | +1.19 ± 0.55 |

| Choice minus comparator | Independent finals | Ratio / round, 95% | Credits / round, 95% |
|---|---|---|---|
| Current ours | 48 | +0.148 ± 0.048 | +796,493 ± 243,043 |
| Opus hybrid | 48 | +0.474 ± 0.051 | +2,452,049 ± 346,344 |

The intervals use 1.96 standard errors of paired differences across independent finals. Each three-round average gets one vote. The original atlas uses a minimum 0.015 ratio allowance and treats fewer than three pairs as unresolved. Its overlapping rank triples do not provide independent observations.

The finishing-place comparison is mostly ties. Across the 48 contests, the portfolio finished ahead of current `ours` in 6, tied in 41 and behind in 1. It won outright or shared first in 40 contests. The credit advantage is clearer than the improvement in qualification or podium probability.

All 48 portfolio finals made the top seven. Even treating these contests as independent draws from this particular mix, the exact two-sided 95% interval runs from 92.6% to 100%. Different opponent shares on Sunday would change the target population.

## Settings and downside

Original full matches are deduplicated by case inside each strategy. The varied slice includes every visibility setting for the downside check. Rates over different opponents and map schedules are descriptive.

| Strategy | Settings | Cases | DNQ | Mean / best | P10 / best | Triples | Rank |
|---|---|---|---|---|---|---|---|
| Refinance portfolio | Known Sunday 500 | 125 | 0 | 1.539 | 0.618 | 1 | 1.00 |
| Refinance portfolio | Known, all lengths | 319 | 0 | 1.501 | 0.559 | 12 | 3.67 |
| Refinance portfolio | Varied economy | 107 | 0 | 1.440 | 0.231 | 0 | — |
| Current ours | Known Sunday 500 | 126 | 0 | 1.514 | 0.560 | 1 | 1.00 |
| Current ours | Known, all lengths | 312 | 0 | 1.457 | 0.537 | 13 | 3.38 |
| Current ours | Varied economy | 114 | 0 | 1.440 | 0.255 | 0 | — |
| Opus hybrid | Known Sunday 500 | 131 | 0 | 1.410 | 0.460 | 1 | 1.00 |
| Opus hybrid | Known, all lengths | 333 | 0 | 1.404 | 0.460 | 15 | 4.27 |
| Opus hybrid | Varied economy | 112 | 0 | 1.472 | 0.452 | 0 | — |

| Known at 500 · demand / max contract share | Choice cases | DNQ | Mean / best | P10 / best |
|---|---|---|---|---|
| 1.5 / 0.1 | 32 | 0 | 1.567 | 0.647 |
| 1.5 / 0.5 | 31 | 0 | 1.429 | 0.618 |
| 1.66 / 0.1 | 25 | 0 | 1.558 | 0.619 |
| 1.66 / 0.5 | 37 | 0 | 1.594 | 0.299 |

The code defaults are demand 1.50 and a maximum contract length of 10% of the round. The bundled map sets demand to 1.66, and the organisers’ archived runs used a 50% duration limit. Each combination above also starts with 100,000 credits and rating 3, bounded by 0.5 and 5, with a fulfilment target of 0.8. The fulfilment reward is 0.02 and the stockout penalty and price-related rating scale are both 0.05. [Known settings and their sources](../briefs/atlas-build.md)

The varied design allowed demand 0.9–2.4, elasticity 1.8–4.4, cancellation penalties 5–45%, maximum contract shares 0.07–0.60 and starting cash 60,000–150,000. It also varied rating parameters and occasionally opened public visibility. The portfolio’s P10 fell from 0.618 on known 500-tick cases to 0.231 on varied cases. The atlas veto requires a rival to gain more than 0.5 ratio points after the paired uncertainty allowance on at least three eligible varied maps. All three finalists passed that guard. The Opus hybrid’s higher varied-settings P10 is a reason to revisit the decision if the venue moves outside the known values.

## What a switch was worth

These are paired changes in our own final credits per round against the unchanged centre genome, or against fixed `ours` for named edge policies. We used known mixed, blind, weak and population cases outside hostile-majority fields. Each strategy/case counts once. The extreme estimates below require six pairs. Field cells give credits with pair counts in parentheses. The policy combinations in this table are labelled by their fixed names. Their gains cannot be added to individual switch gains.

| Change from control | Pairs | Credits / round | 95% half-width | Blind | Mixed | Weak |
|---|---|---|---|---|---|---|
| horizon → infer | 64 | +1,832,600 | ±1,970,468 | +3,348,043 (23) | +1,005,191 (17) | +966,382 (24) |
| tail → ordinary | 67 | +1,212,247 | ±1,867,009 | +2,136,772 (24) | +406,592 (19) | +925,531 (24) |
| horizon → long | 66 | +450,988 | ±297,096 | +751,658 (25) | +483,929 (17) | +114,458 (24) |
| edge_refinance_portfolio | 57 | +394,063 | ±290,329 | +933,891 (11) | +589,661 (11) | +152,955 (10) |
| edge_portfolio | 57 | +368,016 | ±299,280 | +858,704 (11) | +277,510 (11) | +249,862 (10) |
| trade_model → reference | 22 | -4,476,108 | ±1,228,731 | -5,643,121 (8) | -2,738,366 (6) | -4,612,400 (8) |
| auction_model → reference | 22 | -4,406,526 | ±1,231,257 | -5,573,975 (8) | -2,665,200 (6) | -4,545,070 (8) |
| price → clear | 22 | -4,216,288 | ±1,289,891 | -5,188,363 (8) | -2,746,535 (6) | -4,346,528 (8) |
| volume → high | 22 | -3,889,308 | ±1,160,873 | -4,477,597 (8) | -2,699,842 (6) | -4,193,118 (8) |
| trade_model → blind_opus | 22 | -3,606,191 | ±1,119,766 | -5,131,538 (8) | -2,071,107 (6) | -3,232,158 (8) |
| edge_selective_second | 57 | +209,093 | ±187,150 | +798,343 (11) | +336,183 (11) | +195,962 (10) |
| edge_twin_bid | 57 | +147,903 | ±269,578 | +319,417 (11) | -194,998 (11) | +5,840 (10) |
| edge_priority_ladder | 57 | +130,748 | ±126,081 | +275,698 (11) | +254,588 (11) | +85,161 (10) |
| edge_refinance | 57 | +10,630 | ±67,355 | -37,287 (11) | +136,585 (11) | -11,792 (10) |
| edge_local_receipts | 57 | +0 | ±0 | +0 (11) | +0 (11) | +0 (10) |
| start → first | 22 | -33,840 | ±178,596 | -248,107 (8) | -49,005 (6) | +191,800 (8) |
| start → delayed | 22 | -34,244 | ±173,742 | -170,798 (8) | -30,965 (6) | +99,851 (8) |
| price → midpoint | 22 | -678,815 | ±264,447 | -910,069 (8) | -406,397 (6) | -651,874 (8) |
| rating → none | 22 | -678,815 | ±264,447 | -910,069 (8) | -406,397 (6) | -651,874 (8) |
| tail → payback | 66 | -415,659 | ±169,792 | -752,059 (25) | -320,035 (17) | -132,976 (24) |
| reserve → high | 22 | +34,897 | ±71,832 | -23,539 (8) | -10,990 (6) | +127,748 (8) |
| id_gap → priority | 22 | -220,282 | ±291,004 | -678,095 (8) | -181,439 (6) | +208,398 (8) |
| plateau → on | 22 | +0 | ±0 | +0 (8) | +0 (6) | +0 (8) |

The clearest losses come from replacing a complete trading or auction model, forcing a stock-clearing quote, or ordering high volume on every map. Fixed local-receipt filtering and integer plateau pricing changed zero credits on their known pairs. Replacing the order rule with a fixed route or offer can also bypass the adaptive order implementation. These measurements price the implemented switch, including that interaction. An estimated zero on a sample of 22 maps cannot establish that qualification insurance has no value.

## The five worst matches for each finalist

We took the five lowest capped ratios for each finalist across its distinct original full cases, including varied settings. All 15 trace replays matched every archived seat score and all 20 measured quantities. Catchment estimates split the population at equal ratings across sold sites. A dry tick means zero new deliveries to the team. A very high mean posted price can include the deliberate no-sale quote. It can therefore exceed what customers actually paid.

### Refinance portfolio

| Case prefix | Map, field, settings and ticks | Richest rival | Ratio | Clean-first round rank | Units sold, ours / rival | What the trace shows |
|---|---|---|---|---|---|---|
| 00a0134e | tiny_shelves · invasion · varied 600 | g2e4866e15c5a | 0.00104 | 9 | 3,566 / 36,847 | One 50-unit shelf against an 80-unit shelf. The late average quote of 58 was almost the 58.2 reservation price. We ended with 48 units and sold one tenth of the leader’s volume. |
| e09de030 | huge_shelves · population · varied 500 | edge_priority_ladder | 0.00193 | 16 | 39 / 217,387 | Equal 5,860-unit shelf totals. Our first sale came at tick 103 versus tick 2. A late quote of 47 exceeded the 45.4 reservation price on average. We finished with 219 units and only 39 sold. |
| 31384089 | huge_shelves · invasion · known 300 | ours_v1 | 0.00368 | 20 | 14,738 / 165,563 | Our one site began with 170 equal-rating customers versus 700, and 8,678 credits to start trading versus 48,348. Our rating ended at 1.00 versus 4.26. |
| eef0e8f3 | sampled · population · varied 500 | rival_best | 0.00806 | 15 | 0 / 192,373 | We acquired more equal-rating traffic than the winner. All 467 units delivered remained on the shelf. Late price averaged 95 against a reservation price of 86.3. |
| c92e4971 | sampled · invasion · varied 700 | gaa0b355df30a | 0.04738 | 9 | 0 / 78,609 | Both portfolios started with over 109,000 credits. All 720 units delivered remained unsold. The late quote averaged 42 against willingness ending at 38.8. |

### Current ours

| Case prefix | Map, field, settings and ticks | Richest rival | Ratio | Clean-first round rank | Units sold, ours / rival | What the trace shows |
|---|---|---|---|---|---|---|
| 00a0134e | tiny_shelves · invasion · varied 600 | g2e4866e15c5a | 0.00103 | 9 | 3,566 / 36,847 | The same 50-unit site and near-reservation late quote as the portfolio left 48 unsold. The rival sold over ten times as many units. |
| e09de030 | huge_shelves · population · varied 500 | edge_priority_ladder | 0.00187 | 16 | 36 / 217,384 | Our 10,286 opening cash and first sale at tick 103 left only 36 units sold. The leader started with 29,120 and had already sold 14,174 in the first 50 ticks. |
| eef0e8f3 | sampled · population · varied 500 | rival_best | 0.00806 | 15 | 0 / 192,373 | All 467 units delivered remained unsold. More starting customers and 96% average spare drill capacity did not generate a single sale. |
| 2f7c9adf | few_big_zones · invasion · known 500 | gc9afee9f5535 | 0.04072 | 19 | 33,334 / 370,034 | One smaller catchment yielded 176 customers at equal ratings against 670. Final rating was 1.76 versus 5.00. The centre resident sold eleven times as much. |
| 246af092 | sampled · pressure · varied 600 | pressure | 0.05396 | 19 | 18 / 0 | We sold 18 units and finished with 333 in stock. The richest rival kept its 148,820 wallet and bought no store. It counts in the ratio denominator but ranks below us on qualification. |

### Opus hybrid

| Case prefix | Map, field, settings and ticks | Richest rival | Ratio | Clean-first round rank | Units sold, ours / rival | What the trace shows |
|---|---|---|---|---|---|---|
| 93ac1948 | sampled · invasion · known 500 | g22257bec4eaf | 0.00020 | 6 | 53,334 / 277,305 | We actually sold more units in the first 50 ticks, then had 323 ticks with no deliveries. Final rating was 1.54 versus 4.63. Cheap sites alone could not fund sustained sales. |
| c92e4971 | sampled · invasion · varied 700 | gaa0b355df30a | 0.02628 | 12 | 16,339 / 95,125 | Only 16,339 units sold, 314 ticks without deliveries, and a late quote averaging 52 against a reservation price of 38.8. The winner sold 95,125 units. |
| 2ddff94e | sampled · pressure · known 300 | pressure | 0.03208 | 11 | 11,724 / 213,911 | The leader had the larger catchment and sold 27,151 units in the first 50 ticks versus 5,325. Our rating ended at the 0.5 floor. |
| 3e8d995b | sampled · pressure · known 400 | pressure | 0.05270 | 7 | 34,000 / 467,967 | Both sides started with 740 equal-rating customers, but the rival retained 73,214 opening credits versus 17,323. It sold nearly nine times more in the first 50 ticks and finished at rating 4.87 versus 0.50. |
| 3c863b02 | sampled · invasion · known 500 | gf176a50ad65a | 0.05851 | 10 | 187,728 / 415,901 | The invader bought 766 customers and 1,190 shelf units at equal ratings. Its opponent bought 1,390 customers and 1,700 shelf units. Our terminal rating was 1.69 versus 2.88. |

Four of the five portfolio losses used varied settings. In two, drills were more than 95% free on average and the team still sold nothing. A retail quote calibrated to the wrong willingness to pay can turn a well-funded portfolio into unsold stock. Among the known losses, poor location and rating can compound for hundreds of ticks. Very weak scripted residents sometimes keep cash by doing nothing, or quote below cost with little to sell. Those cases affect ratios and pressure bins even when a team playing to win would make different choices.

## The overnight field study

Plan 2, published 5 December at 03:09 local time (repository revision `f958af4`), played 9,241 single-round matches, including 1,320 cases completed by all seven challengers across six rival mixes and 36 map types. Its challenger called `ours_atlas2` is a different search. The closest named treatment to the refinancing portfolio is `v2_three_changes`, which uses the stricter second site, twin discount and wholesale ladder. Its implementation and its other switches differ. The report lists 15 admitted team bots in the last chunk and a sixteenth, earlier revision in the league. “20 teams” is the lobby size. [Overnight field tables](field-tables.md)

| Overnight mix | Cases per challenger | Current top 7 | Three-change top 7 | Current mean rank | Three-change mean rank |
|---|---:|---:|---:|---:|---:|
| Distinct teams | 220 paired | 95.0% | 95.9% | 3.03 | 2.66 |
| Three challenger copies | 220 | 82.7% | 68.6% | 4.81 | 5.99 |
| Strongest admitted teams | 220 | 68.6% | 52.7% | 6.43 | 8.08 |
| Weak | 220 | 100.0% | 100.0% | 1.46 | 1.35 |
| All mixes | 1,320 paired | 89.4% | 83.8% | 3.63 | 4.04 |

The current bot also has one extra observation in the published overall and distinct summaries. The three changes win more often overall (36.0% versus 31.1%) while current `ours` reaches the pitch more often. Against distinct opponents the three changes gain 7.0% ± 5.5% paired worth. With copies they lose 9.5% ± 6.0%. The same shifts can improve the chance of winning a round while costing pitch places.

The two studies agree that a valuable second site and working cash matter, particularly against weak fields. The independent study associates site quality with another 22.8% of rank variation after site count, yet the highest-valued portfolio wins only 40.9% of cases. It also gives much less reason to expect easy wins against competitive teams than the original blind and weak atlas fields. On tiny or equal shelves, scarce drills or shared zones, the identity of the eventual top seller can change after the auction. The field table measures single rounds, while the atlas sums three. [Field study design and outpost results](field-tables.md#how-much-outpost-choice-matters)

### Field-study replays with the exact three finalists

We replayed original 500-tick cases for which each team bot still matched its archived source hash. The fixed sample took the first 12 cases in each mix in a deterministic hash ordering. The original guarded team-bot callbacks, maps, auction clocks and rival compositions were reused. In the copies mix three seats copy the focal strategy. These cases played no part in finalist selection.

| Independent field | Strategy | Matches | DNQ | Round rank | Top 7 | Mean / best | Rival callback errors |
|---|---|---|---|---|---|---|---|
| challenger_copies | Refinance portfolio | 12 | 0 | 5.17 | 67% | 0.739 | 0 |
| challenger_copies | Current ours | 12 | 0 | 4.58 | 83% | 0.751 | 0 |
| challenger_copies | Opus hybrid | 12 | 0 | 9.92 | 33% | 0.368 | 0 |
| distinct | Refinance portfolio | 12 | 0 | 3.08 | 100% | 0.922 | 0 |
| distinct | Current ours | 12 | 0 | 3.00 | 83% | 0.885 | 0 |
| distinct | Opus hybrid | 12 | 0 | 7.50 | 58% | 0.521 | 0 |
| strongest | Refinance portfolio | 12 | 0 | 4.67 | 75% | 0.745 | 0 |
| strongest | Current ours | 12 | 0 | 6.25 | 75% | 0.651 | 0 |
| strongest | Opus hybrid | 12 | 0 | 11.25 | 42% | 0.484 | 0 |
| weak | Refinance portfolio | 12 | 0 | 1.33 | 100% | 1.368 | 0 |
| weak | Current ours | 12 | 0 | 1.42 | 100% | 1.234 | 0 |
| weak | Opus hybrid | 12 | 0 | 1.50 | 100% | 1.087 | 0 |

The exact portfolio reached the pitch on 8/12 copy cases versus 10/12 for current ours, consistent with the earlier copy warning. Against the strongest field the exact portfolio and current bot each reached it 9/12 times, unlike the large overnight gap for the three-change variant. The portfolio's 0.745 mean ratio against those teams also shows how much the easy blind field flatters all three finalists. On weak fields every finalist reached the pitch. The head-to-head samples contain only 12 maps per mix.

## Where optimising teams settle

The atlas updated population shares 200 times on the largest complete measured subgame it found, containing 30 strategies. Four retained more than 0.1% each. The model favours **41.7% rival_best, 25.7% g64a4cf9981c0, 22.1% centre and 10.5% g4b8746f87c5e**. The second player seeks two sites and delays its small opening. The fourth seeks one site, keeps a reserve and queues at its preferred drill. The centre plays the default auction and trade rules. The estimated gain from switching inside this restricted subgame rounded to 0.0000.

The fitted response to those shares is about **0.645** for the selected policy. The tuned anti-dump benchmark is the highest fitted outside response at 1.102, followed by the tuned anti-auction-cap benchmark at 1.101. Each coefficient leans heavily on one or zero observed pure-resident games. On 11 held-out mixtures the mean absolute errors were 0.444 for the portfolio, 0.453 for current ours and 0.497 for the Opus hybrid.

We also played the nearest integer 19-seat mix (8, 5, 4 and 2 seats respectively) on 12 fresh, common, known 500-tick maps. This tests how a counter does against the mixture itself.

| Focal strategy | Maps | DNQ | Model / best | Played / best | Played minus choice, 95% | Beat/tied best resident |
|---|---|---|---|---|---|---|
| Refinance portfolio | 12 | 0 | 0.645 | 0.475 | +0.000 ± 0.000 | 0% |
| Current ours | 12 | 0 | 0.467 | 0.453 | -0.022 ± 0.053 | 0% |
| Opus hybrid | 12 | 0 | 0.264 | 0.343 | -0.132 ± 0.110 | 0% |
| anti_dump@manifest | 12 | 0 | 1.102 | 0.512 | +0.037 ± 0.244 | 17% |

In the 12 games with the selected portfolio, a `rival_best` resident finished richest six times, the default centre five times and the delayed two-site genome once. The outside anti-dump strategy beat the best resident twice. Its +0.037 ± 0.244 ratio lead over the portfolio is too uncertain to justify changing the choice. The model substantially overpredicted the counter's absolute result.

## Pressure the bot actually met

The actual columns group the chosen bot by the pressure it experienced. The paired columns assign levels using the centre control. Every comparison uses the same case for the choice and its alternative. This prevents a different outpost purchase from moving the challenger into an easier bin. The alternative column requires coverage of every case in that row. The last column also allows a matched subset of at least three cases, or all cases when fewer exist. Parentheses give the pair count. Differences are ratio points and exploratory.

### Auction closing price / starting cash

| Level | Actually met | Actual / best | Paired cases | Paired / best | Whole-set alternative | Subset alternative | Would a team playing to win create it? |
|---|---|---|---|---|---|---|---|
| 0 · <3% | 21 | 1.893 | 18 | 1.875 | None higher | g2e4866e15c5a +0.056 (11) | Seen with uniform residents |
| 1 · 3–<15% | 44 | 1.809 | 46 | 1.817 | None higher | g2e4866e15c5a +0.002 (39) | Seen in a competitive mix |
| 2 · 15–<40% | 84 | 1.778 | 86 | 1.761 | None higher | team_c12 +0.017 (20) | Seen in a competitive mix |
| 3 · ≥40% | 37 | 1.759 | 35 | 1.799 | Centre +0.028 (35) | team_x2 +0.465 (5) | Seen in a competitive mix |

### Drill capacity free at list, averaged over play

| Level | Actually met | Actual / best | Paired cases | Paired / best | Whole-set alternative | Subset alternative | Would a team playing to win create it? |
|---|---|---|---|---|---|---|---|
| 0 · ≥85% | 89 | 1.852 | 94 | 1.860 | None higher | anti_auction_cap@manifest +0.031 (20) | Seen in a competitive mix |
| 1 · 55–<85% | 80 | 1.717 | 72 | 1.686 | None higher | team_x2 +0.054 (19) | Seen in a competitive mix |
| 2 · 20–<55% | 14 | 1.947 | 16 | 1.954 | None higher | None higher | Seen in a competitive mix |
| 3 · <20% | 3 | 1.417 | 3 | 1.417 | Centre +0.583 (3) | Centre +0.583 (3) | Seen in a competitive mix |

### Cheapest neighbouring price / reference, averaged over play

| Level | Actually met | Actual / best | Paired cases | Paired / best | Whole-set alternative | Subset alternative | Would a team playing to win create it? |
|---|---|---|---|---|---|---|---|
| 0 · ≥90% or no neighbour | 100 | 1.678 | 97 | 1.668 | None higher | edge_price_impact +0.007 (30) | Seen in a competitive mix |
| 1 · 65–<90% | 10 | 1.674 | 14 | 1.677 | Centre +0.114 (14) | g54140334f627 +0.251 (5) | Seen in a competitive mix |
| 2 · 35–<65% | 42 | 1.934 | 40 | 1.962 | None higher | None higher | Seen in a competitive mix |
| 3 · <35% | 34 | 2.000 | 34 | 2.000 | None higher | None higher | Seen in a competitive mix |

A player can read earlier closing prices, open-lot highs, current leaders, settled owners, remaining lots and cash. It can read each drill’s capacity and active usage, its own queue status and the tick when its own lines end. Future queue priority is uncertain. Zone membership, owners and ratings reveal who competes for our customers. Own sales, stock and rating changes can suggest trading pressure. Sunday hides the neighbour’s exact quote and stock. The retrospective drill average and cheapest neighbouring price are diagnostics. They cannot trigger a live bid or a markdown. An unset price can be zero in the meter even at a dry shop.

The pool reached all 64 requested coarse combinations and all 64 measured combinations. The portfolio itself occupied 40 measured cells in known pressure fields. There were 40 cells with paired, centre-anchored evidence for the portfolio. Empty cells below are genuine holes for this comparison.

The portfolio reached the capped ratio of 2.000 on all 34 known cases with extreme retail pressure. These neighbours showed a cheapest quote averaging 17.6% of reference, while their mean rating was only 21.9% of ours and 90.9% of drill capacity remained free. Cheap displayed prices can coexist with poorly funded shelves. An opponent that sells profitably at that price and keeps its rating is a different test. On the three centre-matched cases with less than 20% of drill capacity free, the centre gained 0.583 ± 1.092 ratio points. On 35 expensive-auction cases its lead was 0.028 ± 0.117. Neither estimates a reliable switch threshold.

In the published common-case table, cell 2/3/1 had a best cohort mean of 0.806 (two candidates, two cases). A different shared case in the same bin gave the centre 2.000 and the portfolio 1.948. Every one of the 64 measured cells had at least one observed strategy averaging 1 or higher on its own sample. Some particular maps defeated every tested challenger. Pooling fields masks those maps, while tiny matched cohorts can overstate how hopeless a region is.

Seven shared cases defeated every tested challenger. All seven had a neighbour at 90% of the reference price or above, or no neighbour. Their auction/drill/retail cells were 1/0/0 (two maps), 1/1/0 (one), 2/0/0 (one) and 2/1/0 (three). Three of those four regions also occurred in ordinary competitive mixes. A team can lose to a rival trading elsewhere even when nothing appears to be undercutting its own shops.

Two genome IDs recur in the pressure comparisons. `g2e4866e15c5a` targets two stores, starts trading at tick one, raises bids in steps and undercuts neighbours. `g54140334f627` values lots by population, takes qualification insurance early and uses a low-volume Opus trading model. Their estimated leads in some rows are based on subsets of three to 39 common cases. [Full strategy definitions](atlas-tables.md#strategy-lookup)

### Pressure on the fresh known 500-tick maps

These 144 paired rounds used ordinary fields and the minority-hostile mix. This table assigns each map the pressure observed by current `ours`, which faced exactly the same opponents on that map. The readings use the same level definitions as the three tables above. The results describe map groups. A late-game average cannot be observed when the auction opens.

| Channel | Level | Maps | Portfolio / best | Current / best | Opus hybrid / best | Higher finalist and margin |
|---|---|---|---|---|---|---|
| Auction | 0 | 0 | — | — | — | — |
| Auction | 1 | 36 | 1.725 | 1.577 | 1.194 | None higher |
| Auction | 2 | 108 | 1.428 | 1.280 | 0.972 | None higher |
| Auction | 3 | 0 | — | — | — | — |
| Drills | 0 | 22 | 1.379 | 1.294 | 0.967 | None higher |
| Drills | 1 | 108 | 1.493 | 1.327 | 1.003 | None higher |
| Drills | 2 | 12 | 1.863 | 1.766 | 1.441 | None higher |
| Drills | 3 | 2 | 1.173 | 1.018 | 0.549 | None higher |
| Neighbour prices | 0 | 3 | 0.980 | 0.791 | 0.575 | None higher |
| Neighbour prices | 1 | 28 | 1.598 | 1.411 | 1.045 | None higher |
| Neighbour prices | 2 | 57 | 1.371 | 1.237 | 0.968 | None higher |
| Neighbour prices | 3 | 56 | 1.616 | 1.476 | 1.104 | None higher |

### Joint pressure

Each row uses auction/drill/retail levels in that order. “No win” counts cases where every tested challenger on that same case fell below the best resident. “Stress only” means that no ordinary centre control in this sample reached the cell. A competitive mix is direct evidence that a team trying to win can encounter that region. A uniform field makes the region plausible if several teams copy one strategy. A weak field can produce it while stronger teams pursue other zones. Stress-only cells require a scripted opponent in this evidence. An extreme discount with an empty shelf costs much less than sustaining that discount with paid inventory, so the two behaviours deserve different weight.

| Levels | Actually met | Actual / best | Paired cases | Paired / best | Better on all shared cases | No win | Competitive plausibility |
|---|---|---|---|---|---|---|---|
| 0/0/0 | 3 | 1.830 | 4 | 1.873 | g2e4866e15c5a +0.127 (4) | 0 | Seen with uniform residents |
| 0/0/1 | 0 | — | 0 | — | — | — | Seen with uniform residents |
| 0/0/2 | 2 | 1.855 | 2 | 1.855 | None higher | 0 | Seen with uniform residents |
| 0/0/3 | 2 | 2.000 | 2 | 2.000 | None higher | 0 | Seen with uniform residents |
| 0/1/0 | 9 | 1.839 | 6 | 1.758 | None higher | 0 | Seen with uniform residents |
| 0/1/1 | 1 | 2.000 | 1 | 2.000 | None higher | 0 | Seen with uniform residents |
| 0/1/2 | 2 | 2.000 | 1 | 2.000 | None higher | 0 | Seen with uniform residents |
| 0/1/3 | 1 | 2.000 | 1 | 2.000 | None higher | 0 | Seen with uniform residents |
| 0/2/0 | 0 | — | 0 | — | — | — | Seen with uniform residents |
| 0/2/1 | 0 | — | 0 | — | — | — | Seen with uniform residents |
| 0/2/2 | 1 | 2.000 | 1 | 2.000 | None higher | 0 | Seen with uniform residents |
| 0/2/3 | 0 | — | 0 | — | — | — | Stress only in this sample |
| 0/3/0 | 0 | — | 0 | — | — | — | Seen with uniform residents |
| 0/3/1 | 0 | — | 0 | — | — | — | Seen with uniform residents |
| 0/3/2 | 0 | — | 0 | — | — | — | Seen with uniform residents |
| 0/3/3 | 0 | — | 0 | — | — | — | Stress only in this sample |
| 1/0/0 | 9 | 1.705 | 9 | 1.705 | None higher | 2 | Seen in a competitive mix |
| 1/0/1 | 2 | 2.000 | 3 | 2.000 | None higher | 0 | Seen in a competitive mix |
| 1/0/2 | 7 | 2.000 | 7 | 2.000 | None higher | 0 | Seen in a competitive mix |
| 1/0/3 | 7 | 2.000 | 7 | 2.000 | None higher | 0 | Seen in a competitive mix |
| 1/1/0 | 9 | 1.500 | 9 | 1.500 | Centre +0.019 (9) | 1 | Seen with uniform residents |
| 1/1/1 | 0 | — | 2 | 1.372 | Centre +0.050 (2) | 0 | Seen in a competitive mix |
| 1/1/2 | 6 | 1.791 | 4 | 2.000 | None higher | 0 | Seen in a competitive mix |
| 1/1/3 | 0 | — | 0 | — | — | — | Seen in a competitive mix |
| 1/2/0 | 3 | 2.000 | 3 | 2.000 | None higher | 0 | Seen with uniform residents |
| 1/2/1 | 0 | — | 0 | — | — | — | Seen with uniform residents |
| 1/2/2 | 1 | 2.000 | 2 | 2.000 | None higher | 0 | Seen with uniform residents |
| 1/2/3 | 0 | — | 0 | — | — | — | Seen in a competitive mix |
| 1/3/0 | 0 | — | 0 | — | — | — | Stress only in this sample |
| 1/3/1 | 0 | — | 0 | — | — | — | Seen with uniform residents |
| 1/3/2 | 0 | — | 0 | — | — | — | Seen with uniform residents |
| 1/3/3 | 0 | — | 0 | — | — | — | Seen only in a weak mix |
| 2/0/0 | 18 | 1.643 | 19 | 1.661 | None higher | 1 | Seen in a competitive mix |
| 2/0/1 | 1 | 2.000 | 2 | 2.000 | None higher | 0 | Seen in a competitive mix |
| 2/0/2 | 5 | 2.000 | 5 | 2.000 | None higher | 0 | Seen in a competitive mix |
| 2/0/3 | 15 | 2.000 | 15 | 2.000 | None higher | 0 | Seen in a competitive mix |
| 2/1/0 | 29 | 1.639 | 28 | 1.558 | None higher | 3 | Seen in a competitive mix |
| 2/1/1 | 1 | 2.000 | 1 | 2.000 | None higher | 0 | Seen in a competitive mix |
| 2/1/2 | 5 | 1.808 | 5 | 1.808 | Centre +0.064 (5) | 0 | Seen in a competitive mix |
| 2/1/3 | 1 | 2.000 | 1 | 2.000 | None higher | 0 | Seen in a competitive mix |
| 2/2/0 | 3 | 2.000 | 4 | 2.000 | None higher | 0 | Seen in a competitive mix |
| 2/2/1 | 2 | 1.628 | 2 | 1.628 | None higher | 0 | Seen in a competitive mix |
| 2/2/2 | 1 | 2.000 | 1 | 2.000 | None higher | 0 | Seen in a competitive mix |
| 2/2/3 | 1 | 2.000 | 1 | 2.000 | None higher | 0 | Seen in a competitive mix |
| 2/3/0 | 0 | — | 0 | — | — | — | Seen with uniform residents |
| 2/3/1 | 1 | 1.948 | 1 | 1.948 | Centre +0.052 (1) | 0 | Seen in a competitive mix |
| 2/3/2 | 1 | 2.000 | 1 | 2.000 | None higher | 0 | Seen in a competitive mix |
| 2/3/3 | 0 | — | 0 | — | — | — | Seen in a competitive mix |
| 3/0/0 | 7 | 1.574 | 7 | 1.574 | None higher | 0 | Seen with uniform residents |
| 3/0/1 | 0 | — | 0 | — | — | — | Seen with uniform residents |
| 3/0/2 | 5 | 1.947 | 5 | 1.947 | None higher | 0 | Seen in a competitive mix |
| 3/0/3 | 6 | 2.000 | 7 | 2.000 | None higher | 0 | Stress only in this sample |
| 3/1/0 | 9 | 1.643 | 7 | 1.812 | Current ours +0.063 (7) | 0 | Seen in a competitive mix |
| 3/1/1 | 1 | 1.232 | 1 | 1.232 | Centre +0.005 (1) | 0 | Seen with uniform residents |
| 3/1/2 | 5 | 2.000 | 5 | 2.000 | None higher | 0 | Seen with uniform residents |
| 3/1/3 | 1 | 2.000 | 0 | — | — | — | Stress only in this sample |
| 3/2/0 | 1 | 2.000 | 1 | 2.000 | None higher | 0 | Seen with uniform residents |
| 3/2/1 | 0 | — | 0 | — | — | — | Seen with uniform residents |
| 3/2/2 | 1 | 2.000 | 1 | 2.000 | None higher | 0 | Stress only in this sample |
| 3/2/3 | 0 | — | 0 | — | — | — | Stress only in this sample |
| 3/3/0 | 0 | — | 0 | — | — | — | Seen with uniform residents |
| 3/3/1 | 1 | 0.304 | 1 | 0.304 | Centre +1.696 (1) | 0 | Stress only in this sample |
| 3/3/2 | 0 | — | 0 | — | — | — | Stress only in this sample |
| 3/3/3 | 0 | — | 0 | — | — | — | Stress only in this sample |

## Original three-round regrets and top ten by field

The original order rewards the number of comparable field groups before worst regret. These are losses as a fraction of the available rank range. Multiply by 19 for places in a twenty-team final. A dash means insufficient comparable triples.

| Strategy | Groups | Mixed | Blind | Weak | Population | Population + minority | Pressure 0/1/0 | Worst |
|---|---|---|---|---|---|---|---|---|
| Refinance portfolio | 6 | 0.000 | 0.000 | 0.000 | 0.368 | 0.276 | 0.000 | 0.368 |
| Current ours | 6 | 0.000 | 0.000 | 0.000 | 0.421 | 0.250 | 0.000 | 0.421 |
| Opus hybrid | 6 | 0.000 | 0.158 | 0.000 | 0.579 | 0.368 | 0.000 | 0.579 |
| edge_passed_lots | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.066 | — | 0.066 |
| anti_dump@manifest | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.079 | — | 0.079 |
| team_c12 | 5 | 0.105 | 0.053 | 0.053 | 0.000 | 0.070 | — | 0.105 |
| ours_opus1 | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.158 | — | 0.158 |
| edge_quiet_close | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.250 | — | 0.250 |
| edge_wallet_option | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.263 | — | 0.263 |
| edge_twin_bid | 5 | 0.000 | 0.000 | 0.000 | 0.263 | 0.250 | — | 0.263 |

The field rows below use all original known settings to retain triples. Within each field, different schedules can change raw means. The paired regret and confirmation tables above control the schedule. Rank and pitch chances require three distinct maps with stable rival seats. DNQ is a count.

### Mixed

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| Refinance portfolio | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.643 | 1.256 |
| Current ours | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.627 | 1.290 |
| Opus hybrid | 13 | 0 | 3 | 1.00 | 100% | 100% | 1.356 | 0.727 |
| edge_passed_lots | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.627 | 1.290 |
| anti_dump@manifest | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.508 | 0.961 |
| team_c12 | 8 | 0 | 1 | 3.00 | 100% | 100% | 1.433 | 0.497 |
| ours_opus1 | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.431 | 0.975 |
| edge_quiet_close | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.627 | 1.290 |
| edge_wallet_option | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.515 | 1.225 |
| edge_twin_bid | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.474 | 1.119 |

### Blind

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| Refinance portfolio | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.608 | 1.200 |
| Current ours | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.411 | 0.796 |
| Opus hybrid | 14 | 0 | 3 | 2.00 | 67% | 100% | 1.183 | 0.674 |
| edge_passed_lots | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.411 | 0.796 |
| anti_dump@manifest | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.434 | 0.737 |
| team_c12 | 8 | 0 | 1 | 2.00 | 100% | 100% | 0.752 | 0.266 |
| ours_opus1 | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.358 | 0.652 |
| edge_quiet_close | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.411 | 0.796 |
| edge_wallet_option | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.419 | 0.764 |
| edge_twin_bid | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.499 | 0.985 |

### Weak

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| Refinance portfolio | 10 | 0 | 2 | 1.00 | 100% | 100% | 1.674 | 0.857 |
| Current ours | 10 | 0 | 2 | 1.00 | 100% | 100% | 1.569 | 0.933 |
| Opus hybrid | 11 | 0 | 2 | 1.00 | 100% | 100% | 1.525 | 0.942 |
| edge_passed_lots | 10 | 0 | 2 | 1.00 | 100% | 100% | 1.569 | 0.933 |
| anti_dump@manifest | 10 | 0 | 2 | 1.00 | 100% | 100% | 1.653 | 1.004 |
| team_c12 | 7 | 0 | 1 | 2.00 | 100% | 100% | 0.961 | 0.413 |
| ours_opus1 | 10 | 0 | 2 | 1.00 | 100% | 100% | 1.567 | 0.992 |
| edge_quiet_close | 10 | 0 | 2 | 1.00 | 100% | 100% | 1.569 | 0.933 |
| edge_wallet_option | 10 | 0 | 2 | 1.00 | 100% | 100% | 1.633 | 0.789 |
| edge_twin_bid | 10 | 0 | 2 | 1.00 | 100% | 100% | 1.594 | 0.933 |

### Hostile

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| Refinance portfolio | 5 | 0 | 0 | — | — | — | 0.761 | 0.513 |
| Current ours | 5 | 0 | 0 | — | — | — | 0.755 | 0.395 |
| Opus hybrid | 5 | 0 | 0 | — | — | — | 0.587 | 0.371 |
| edge_passed_lots | 5 | 0 | 0 | — | — | — | 0.838 | 0.395 |
| anti_dump@manifest | 5 | 0 | 0 | — | — | — | 0.484 | 0.249 |
| team_c12 | 5 | 0 | 0 | — | — | — | 0.662 | 0.462 |
| ours_opus1 | 5 | 0 | 0 | — | — | — | 0.498 | 0.390 |
| edge_quiet_close | 5 | 0 | 0 | — | — | — | 0.716 | 0.395 |
| edge_wallet_option | 5 | 0 | 0 | — | — | — | 0.755 | 0.402 |
| edge_twin_bid | 5 | 0 | 0 | — | — | — | 0.775 | 0.559 |

### Invasion

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| Refinance portfolio | 69 | 0 | 0 | — | — | — | 1.021 | 0.176 |
| Current ours | 67 | 0 | 0 | — | — | — | 1.018 | 0.216 |
| Opus hybrid | 74 | 0 | 0 | — | — | — | 0.970 | 0.234 |
| edge_passed_lots | 67 | 0 | 0 | — | — | — | 1.265 | 0.481 |
| anti_dump@manifest | 62 | 0 | 0 | — | — | — | 1.237 | 0.444 |
| team_c12 | 63 | 0 | 0 | — | — | — | 1.133 | 0.513 |
| ours_opus1 | 67 | 0 | 0 | — | — | — | 1.076 | 0.270 |
| edge_quiet_close | 66 | 0 | 0 | — | — | — | 1.087 | 0.289 |
| edge_wallet_option | 64 | 0 | 0 | — | — | — | 1.096 | 0.468 |
| edge_twin_bid | 59 | 0 | 0 | — | — | — | 1.102 | 0.216 |

### Population

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| Refinance portfolio | 11 | 0 | 1 | 8.00 | 0% | 0% | 0.617 | 0.351 |
| Current ours | 12 | 0 | 1 | 9.00 | 0% | 0% | 0.620 | 0.358 |
| Opus hybrid | 12 | 0 | 1 | 12.00 | 0% | 0% | 0.552 | 0.302 |
| edge_passed_lots | 11 | 0 | 1 | 1.00 | 100% | 100% | 0.887 | 0.637 |
| anti_dump@manifest | 11 | 0 | 1 | 1.00 | 100% | 100% | 0.972 | 0.645 |
| team_c12 | 11 | 0 | 1 | 1.00 | 100% | 100% | 0.897 | 0.638 |
| ours_opus1 | 11 | 0 | 1 | 1.00 | 100% | 100% | 0.756 | 0.407 |
| edge_quiet_close | 11 | 0 | 1 | 1.00 | 100% | 100% | 0.841 | 0.553 |
| edge_wallet_option | 11 | 0 | 1 | 1.00 | 100% | 100% | 0.991 | 0.570 |
| edge_twin_bid | 11 | 0 | 1 | 6.00 | 0% | 100% | 0.690 | 0.358 |

### Population + hostile minority

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| Refinance portfolio | 16 | 0 | 4 | 7.25 | 25% | 50% | 0.724 | 0.254 |
| Current ours | 18 | 0 | 5 | 5.60 | 40% | 60% | 0.714 | 0.160 |
| Opus hybrid | 18 | 0 | 5 | 8.00 | 0% | 60% | 0.555 | 0.149 |
| edge_passed_lots | 16 | 0 | 4 | 3.25 | 50% | 100% | 0.775 | 0.291 |
| anti_dump@manifest | 16 | 0 | 4 | 3.50 | 25% | 100% | 0.740 | 0.362 |
| team_c12 | 13 | 0 | 3 | 3.33 | 67% | 100% | 0.705 | 0.492 |
| ours_opus1 | 16 | 0 | 4 | 5.00 | 25% | 75% | 0.642 | 0.222 |
| edge_quiet_close | 16 | 0 | 4 | 6.75 | 25% | 75% | 0.705 | 0.246 |
| edge_wallet_option | 16 | 0 | 4 | 7.00 | 50% | 50% | 0.660 | 0.165 |
| edge_twin_bid | 16 | 0 | 4 | 6.75 | 25% | 50% | 0.732 | 0.246 |

### Pressure

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| Refinance portfolio | 186 | 0 | 1 | 1.00 | 100% | 100% | 1.794 | 0.946 |
| Current ours | 178 | 0 | 1 | 1.00 | 100% | 100% | 1.760 | 0.829 |
| Opus hybrid | 186 | 0 | 1 | 1.00 | 100% | 100% | 1.748 | 0.695 |
| edge_passed_lots | 52 | 0 | 0 | — | — | — | 1.741 | 0.697 |
| anti_dump@manifest | 53 | 0 | 0 | — | — | — | 1.732 | 0.566 |
| team_c12 | 53 | 0 | 0 | — | — | — | 1.749 | 0.883 |
| ours_opus1 | 53 | 0 | 0 | — | — | — | 1.733 | 0.841 |
| edge_quiet_close | 53 | 0 | 0 | — | — | — | 1.770 | 0.824 |
| edge_wallet_option | 53 | 0 | 0 | — | — | — | 1.762 | 0.765 |
| edge_twin_bid | 53 | 0 | 0 | — | — | — | 1.768 | 0.765 |

### Which strategies rose to the top within each field?

The preceding tables follow the ten overall finalists across every field. The tables here re-rank the entire catalogue within one field at a time using the published known-setting summaries. They require zero observed missed outposts in that field. Lower three-round rank comes first, with more rank triples, a higher tenth-percentile ratio and a higher mean ratio breaking ties at the reported precision. No strategy with zero observed missed outposts in the published hostile or invasion summaries had a qualifying triple there. Their rows are ordered by mean ratio among strategies with at least three rounds. Different strategies often faced different maps, and repeated triples can share maps. Only the paired regret and independent finals above controlled both problems.


<details>
<summary>Mixed · ten field leaders</summary>

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| Centre | 520 | 0 | 85 | 1.00 | 100.0% | 100.0% | 1.447 | 0.924 |
| g65318a4ef353 | 486 | 0 | 79 | 1.00 | 100.0% | 100.0% | 1.598 | 1.075 |
| g280be8ca9538 | 359 | 0 | 55 | 1.00 | 100.0% | 100.0% | 1.599 | 1.111 |
| g853aea760938 | 359 | 0 | 55 | 1.00 | 100.0% | 100.0% | 1.578 | 1.095 |
| g886bd84490c6 | 359 | 0 | 55 | 1.00 | 100.0% | 100.0% | 1.561 | 1.067 |
| g36519bd94b39 | 359 | 0 | 55 | 1.00 | 100.0% | 100.0% | 1.566 | 1.020 |
| ga9fe7a744c2d | 359 | 0 | 55 | 1.00 | 100.0% | 100.0% | 1.485 | 1.010 |
| g7f4c4b20e537 | 359 | 0 | 55 | 1.00 | 100.0% | 100.0% | 1.434 | 0.926 |
| g876b400de5ca | 359 | 0 | 55 | 1.00 | 100.0% | 100.0% | 1.436 | 0.924 |
| g82404755bb0f | 359 | 0 | 55 | 1.00 | 100.0% | 100.0% | 1.432 | 0.901 |

</details>

<details>
<summary>Blind · ten field leaders</summary>

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| gb58851f18d2a | 46 | 0 | 12 | 1.00 | 100.0% | 100.0% | 1.196 | 0.723 |
| g64a4cf9981c0 | 13 | 0 | 3 | 1.00 | 100.0% | 100.0% | 1.418 | 1.080 |
| g6c33b5a33e7f | 25 | 0 | 3 | 1.00 | 100.0% | 100.0% | 1.486 | 1.034 |
| gcc3176047c59 | 21 | 0 | 3 | 1.00 | 100.0% | 100.0% | 1.335 | 1.024 |
| g128b5bc9bdbf | 21 | 0 | 3 | 1.00 | 100.0% | 100.0% | 1.366 | 1.023 |
| g1dfae1397340 | 23 | 0 | 3 | 1.00 | 100.0% | 100.0% | 1.475 | 0.994 |
| ge3a156df001a | 14 | 0 | 3 | 1.00 | 100.0% | 100.0% | 1.502 | 0.987 |
| g0375a69e4a28 | 25 | 0 | 3 | 1.00 | 100.0% | 100.0% | 1.338 | 0.986 |
| g4ae905f348d9 | 23 | 0 | 3 | 1.00 | 100.0% | 100.0% | 1.331 | 0.986 |
| g651a2c543a1d | 25 | 0 | 3 | 1.00 | 100.0% | 100.0% | 1.328 | 0.986 |

</details>

<details>
<summary>Weak · ten field leaders</summary>

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| Centre | 525 | 0 | 84 | 1.00 | 100.0% | 100.0% | 1.492 | 0.907 |
| g65318a4ef353 | 494 | 0 | 80 | 1.00 | 100.0% | 100.0% | 1.677 | 1.135 |
| g280be8ca9538 | 357 | 0 | 56 | 1.00 | 100.0% | 100.0% | 1.703 | 1.189 |
| g36519bd94b39 | 357 | 0 | 56 | 1.00 | 100.0% | 100.0% | 1.693 | 1.131 |
| g886bd84490c6 | 357 | 0 | 56 | 1.00 | 100.0% | 100.0% | 1.679 | 1.120 |
| g853aea760938 | 357 | 0 | 56 | 1.00 | 100.0% | 100.0% | 1.685 | 1.105 |
| ga9fe7a744c2d | 357 | 0 | 56 | 1.00 | 100.0% | 100.0% | 1.593 | 1.023 |
| g7f4c4b20e537 | 357 | 0 | 56 | 1.00 | 100.0% | 100.0% | 1.560 | 0.988 |
| g876b400de5ca | 357 | 0 | 56 | 1.00 | 100.0% | 100.0% | 1.550 | 0.988 |
| g82404755bb0f | 357 | 0 | 56 | 1.00 | 100.0% | 100.0% | 1.551 | 0.979 |

</details>

<details>
<summary>Population · ten field leaders</summary>

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| rival_best | 11 | 0 | 1 | 1.00 | 100.0% | 100.0% | 1.085 | 0.821 |
| anti_auction_cap@manifest | 11 | 0 | 1 | 1.00 | 100.0% | 100.0% | 1.072 | 0.805 |
| anti_rating | 11 | 0 | 1 | 1.00 | 100.0% | 100.0% | 1.151 | 0.791 |
| anti_auction_cap | 11 | 0 | 1 | 1.00 | 100.0% | 100.0% | 1.170 | 0.721 |
| anti_qualification | 11 | 0 | 1 | 1.00 | 100.0% | 100.0% | 1.101 | 0.709 |
| anti_parallel_fallback | 11 | 0 | 1 | 1.00 | 100.0% | 100.0% | 1.083 | 0.692 |
| anti_second_bait | 11 | 0 | 1 | 1.00 | 100.0% | 100.0% | 1.048 | 0.692 |
| anti_dump | 11 | 0 | 1 | 1.00 | 100.0% | 100.0% | 1.066 | 0.690 |
| anti_tail | 11 | 0 | 1 | 1.00 | 100.0% | 100.0% | 1.057 | 0.653 |
| anti_dump@manifest | 11 | 0 | 1 | 1.00 | 100.0% | 100.0% | 0.972 | 0.645 |

</details>

<details>
<summary>Population with some hostile rivals · ten field leaders</summary>

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| anti_auction_cap@manifest | 16 | 0 | 4 | 2.00 | 75.0% | 100.0% | 0.837 | 0.504 |
| rival_best | 16 | 0 | 4 | 2.00 | 75.0% | 100.0% | 0.817 | 0.489 |
| edge_rating_upside | 16 | 0 | 4 | 3.00 | 75.0% | 100.0% | 0.761 | 0.333 |
| anti_dump | 16 | 0 | 4 | 3.25 | 50.0% | 100.0% | 0.749 | 0.378 |
| anti_rating | 16 | 0 | 4 | 3.25 | 50.0% | 100.0% | 0.769 | 0.340 |
| edge_passed_lots | 16 | 0 | 4 | 3.25 | 50.0% | 100.0% | 0.775 | 0.291 |
| team_c12 | 13 | 0 | 3 | 3.33 | 66.7% | 100.0% | 0.705 | 0.492 |
| anti_dump@manifest | 16 | 0 | 4 | 3.50 | 25.0% | 100.0% | 0.740 | 0.362 |
| anti_second_bait | 16 | 0 | 4 | 3.75 | 25.0% | 100.0% | 0.738 | 0.305 |
| anti_auction_cap | 16 | 0 | 4 | 4.00 | 25.0% | 100.0% | 0.748 | 0.448 |

</details>

<details>
<summary>Hostile · ten field leaders</summary>

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| g3f79fc709a5b | 21 | 0 | 0 | — | — | — | 0.869 | 0.621 |
| ga89c42dd58aa | 21 | 0 | 0 | — | — | — | 0.869 | 0.621 |
| gec41a31863b7 | 21 | 0 | 0 | — | — | — | 0.852 | 0.525 |
| ga420f42bf692 | 21 | 0 | 0 | — | — | — | 0.843 | 0.494 |
| g829b86bc0de3 | 21 | 0 | 0 | — | — | — | 0.841 | 0.525 |
| edge_passed_lots | 5 | 0 | 0 | — | — | — | 0.838 | 0.395 |
| gdfc87e0b463b | 21 | 0 | 0 | — | — | — | 0.831 | 0.525 |
| g4b1e29f9e45e | 21 | 0 | 0 | — | — | — | 0.829 | 0.525 |
| g6455b2e0af64 | 21 | 0 | 0 | — | — | — | 0.829 | 0.525 |
| g6a2f82b92404 | 21 | 0 | 0 | — | — | — | 0.829 | 0.525 |

</details>

<details>
<summary>Invasion · ten field leaders</summary>

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| anti_auction_cap@manifest | 59 | 0 | 0 | — | — | — | 1.312 | 0.592 |
| rival_best | 76 | 0 | 0 | — | — | — | 1.287 | 0.546 |
| edge_passed_lots | 67 | 0 | 0 | — | — | — | 1.265 | 0.481 |
| anti_dump@manifest | 62 | 0 | 0 | — | — | — | 1.237 | 0.444 |
| anti_parallel_fallback | 69 | 0 | 0 | — | — | — | 1.198 | 0.482 |
| anti_rating | 67 | 0 | 0 | — | — | — | 1.192 | 0.440 |
| anti_dump | 50 | 0 | 0 | — | — | — | 1.176 | 0.464 |
| anti_auction_cap | 64 | 0 | 0 | — | — | — | 1.169 | 0.488 |
| anti_second_bait | 61 | 0 | 0 | — | — | — | 1.168 | 0.488 |
| team_x2 | 55 | 0 | 0 | — | — | — | 1.160 | 0.367 |

</details>

<details>
<summary>Pressure · ten field leaders</summary>

| Strategy | Rounds | DNQ | Triples | Rank | Top 3 | Top 7 | Mean / best | P10 / best |
|---|---|---|---|---|---|---|---|---|
| g0787ad6718c8 | 189 | 0 | 5 | 1.00 | 100.0% | 100.0% | 1.651 | 0.430 |
| g65318a4ef353 | 470 | 0 | 4 | 1.00 | 100.0% | 100.0% | 1.905 | 1.751 |
| g69f3bc095394 | 470 | 0 | 4 | 1.00 | 100.0% | 100.0% | 1.801 | 0.928 |
| g47b0118b669c | 470 | 0 | 4 | 1.00 | 100.0% | 100.0% | 1.788 | 0.873 |
| g0d8770d99f5e | 470 | 0 | 4 | 1.00 | 100.0% | 100.0% | 1.699 | 0.630 |
| gd720064d8e8a | 244 | 0 | 4 | 1.00 | 100.0% | 100.0% | 1.709 | 0.565 |
| g7963b142aa1c | 470 | 0 | 4 | 1.00 | 100.0% | 100.0% | 1.599 | 0.000 |
| gdec1e736d3e1 | 470 | 0 | 4 | 1.00 | 100.0% | 100.0% | 1.526 | 0.000 |
| gd3838ff0fd20 | 470 | 0 | 4 | 1.00 | 100.0% | 100.0% | 1.107 | 0.000 |
| g3fbc503990db | 188 | 0 | 3 | 1.00 | 100.0% | 100.0% | 1.689 | 0.555 |

</details>

## What could change the choice

- **Auction arrival time.** Bids settle on a deterministic clock with changed snapshots every 250 ms and a local timer 150 ms before close. Request order is seeded. The simulator does not drop a packet or add a late round trip. A measured one-way delay near the guard, or an observed late rejection, makes an earlier counter worth testing. A later fast bid can also leave the opening of the next lot inside cooldown.
- **Economy and finish tick.** A maximum contract duration can come from the public rejection message. Converting that limit into a finish tick requires the organiser's fraction, which can be 0.10 or 0.50 even among known cases. Demand per customer and elasticity affect the viable clearing price. A longer game with cheap capacity favours investment, while a short, cash-starved game can finish before a second store repays its opening. The atlas finds strategies that exchange the lead between 300, 500, 700 and 1,800 ticks. The organiser's actual three maps and their settings remain unknown. [Setting changes](atlas-tables.md#changes-in-the-leading-strategy)
- **Rival information and incentives.** Zone ratings, owned shelves and team-wide cumulative revenue are observable. Team revenue can come from a different zone. Exact rival prices, shelf contents and queued bids are unavailable under Sunday's settings. A cheap posted quote can belong to a shop that never delivers. Public store prices and local receipts would make more selective responses possible only if both flags were enabled. The empirical pressure map and fitted population include such distinctions that a player cannot always recover in time. Shared-IP admission is a further possible coupling. The run recorded zero focal refusals. The best rival can also earn its money in a distant zone without affecting our customers.

- **The shortlist.** The five-field candidates `edge_passed_lots` and `anti_dump@manifest` had smaller measured worst regrets (0.066 and 0.079) than the portfolio (0.368 across six fields). They lacked its sixth comparable pressure field. A clean six-field result and a better rank on independent 500-tick finals could change the winner. The original atlas top ten includes `team_c12`, which the overnight field study excluded from its final chunk during its source check.

The owner’s 5 December live rules add three checks before transferring an Atlas rule. Build the map from the current lobby’s zone `storeIds`, with per-lot `zoneNames` as fallback. Measure tick spacing and network delay against each lot’s published deadline. Carry observed closing prices, rival behaviour and standings into the next round. The Atlas simulator supplied public map topology, used a fixed timing model and reset each finalist between maps. Its 500-tick prior and 150 ms guard are benchmark settings. The registered genome currently gets complete membership from the simulator’s public map projection. Without that projection it learns membership lot by lot. A live adapter needs to translate lobby `storeIds` to recognise future twins before the contested lot closes. The kit source exposes those IDs, but the cited API review had not yet verified them on a live response. The experiment did not measure the value of between-round memory. [Owner’s live rules](../STRATEGY.md#rules-for-the-live-bot-owner-5-dec) · [Player-visible map and auction fields](api-dissection.md)

## Gauntlet scoreboards

Each pair is `ours_atlas` / current `ours`.

| Split | Slice | Paired cells | DNQ | Mean / best | P10 / best | Relative worth | Win rate |
|---|---|---|---|---|---|---|---|
| Train | all | 1800 | 0 / 0 | 1.3586 / 1.3007 | 0.5383 / 0.5049 | 5.123 / 5.054 | 68.6% / 64.6% |
| Train | sunday | 1260 | 0 / 0 | 1.5049 / 1.4208 | 0.8134 / 0.7134 | 6.049 / 5.810 | 79.4% / 74.0% |
| Train | robustness | 540 | 0 / 0 | 1.0171 / 1.0203 | 0.1169 / 0.0898 | 2.963 / 3.290 | 43.5% / 42.6% |
| Holdout at cutoff | all | 1528 | 1 / 1 | 1.3624 / 1.3026 | 0.5294 / 0.5329 | 5.162 / 5.072 | 69.7% / 64.6% |
| Holdout at cutoff | sunday | 1072 | 0 / 0 | 1.5040 / 1.4251 | 0.8098 / 0.7117 | 6.105 / 5.878 | 80.2% / 74.0% |
| Holdout at cutoff | robustness | 456 | 1 / 1 | 1.0294 / 1.0147 | 0.1268 / 0.1086 | 2.946 / 3.179 | 45.0% / 42.5% |
| Earlier full holdout | current only | 1800 | — / 1 | — / 1.3007 | — / 0.5221 | — / 5.078 | — / 64.2% |

The portfolio completed 1528 of the 1,800 holdout cells before the wall-clock cutoff. All 1800 train cells were freshly run for both challengers. The baseline holdout has 0 fresh results. Its earlier full 1,800-cell run used the same policy, schedule and attacker manifest. The official score-only command validated all 1,800 earlier baseline rows against the current schedule. The tables compare only portfolio holdout cells already saved at the cutoff. [Earlier baseline holdout](../../data/tournaments/duel_round1/ours.jsonl) The portfolio stayed fixed throughout. The original CLI raw files provide the complete train record and the cutoff file freezes the exact paired holdout sample. On those paired holdout cells the portfolio missed an outpost in [1173] and the baseline in [1173]. [Complete scoreboard breakdowns](../../data/tournaments/atlas-run1/gauntlet-scoreboards.md) Both missed cell 1173, an eight-team, 50-tick, unannounced parallel auction with a 50,000-credit wallet and a one-outpost cap. On the completed holdout pairs the mean ratio difference was +0.0597 ± 0.0142 across cells, or ±0.0171 with repeated uses of each map grouped together. Unplayed cells can change the overall result.

## Evidence and reproduction

The generated atlas tables include every field and map family, the full invasion matrix, the fitted model and the switches behind each genome ID. Physical machine names in the contribution table have been replaced with the owner’s labels. Per-strategy counts include repeated planned measurements. Analytical tables collapse repeated strategy/case pairs. [Atlas tables](atlas-tables.md) · [Supplementary cases, scores and replay measurements](../../data/tournaments/atlas-run1/confirmation.json)

From the repository root, `python3 -m sim.atlas report --data-dir data/atlas --data-dir data/atlas-in/192-168-1-128-8zkx` reads the journals and writes the generated tables. The importer also discovers the helper by default. To reproduce a gauntlet scoreboard from saved rows, run the matching `python3 -m sim.gauntlet sim/experiments/gauntlet_train.json --score-only --output data/tournaments/gauntlet_train/atlas-run1-ours_atlas.jsonl`, changing the split and challenger filename as needed.

The confirmation file retains the map inputs, pressure readings and every seat score for the 500-tick finals and the optimising population. The independent team-bot test includes its 48 replay inputs, source hashes and each focal score summary. The follow-up work comprised 576 matches for the 500-tick finals and gene-equivalence check, 144 independent team-field replays, 48 population matches and 15 worst-case trace replays. Scheduled groups of three have the same roster. A negative stored seat value encodes a missed outpost as minus one minus worth. The fifteen original worst cases carry their plan and unit identifiers for deterministic trace replay. [Train · Atlas](../../data/tournaments/gauntlet_train/atlas-run1-ours_atlas.jsonl) · [Train · current](../../data/tournaments/gauntlet_train/atlas-run1-ours.jsonl) · [Holdout · Atlas](../../data/tournaments/atlas-run1/holdout-atlas-at-cutoff.jsonl) · [Earlier holdout · current](../../data/tournaments/duel_round1/ours.jsonl)
