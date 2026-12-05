# Why team_x2 and team_x3 look strong, and what we should copy

Written 2026-12-05. All credit figures are final net worth in credits. "±" is a 95% interval. "Paired" means the same map, seed, rivals and seating, only our bot changed.

## Short answer

1. The premise is only half true. In the field study, team_x2 and team_x3 appear most often as "the rival that beat us" because they are the two strongest team bots and sit in most matches. They do not finish ahead of our bots on average.
   - Mean rank over the distinct, half-reference and strongest mixes (field data): proven_2 3.96, ours_v2 4.12, team_x3 5.86, team_x2 6.73.
   - Mean net worth in the same seats: proven_2 3.53M, ours_v2 3.18M, team_x3 2.63M, team_x2 2.63M.
   - Paired on 620 field cases, a rival is ahead of ours_v2 in 40% (x2) and 39% (x3) of matches, and ahead of proven_2 in 36% (x2) and 33% (x3).
2. team_x3 is simply behind us. In 240 fresh head-to-head matches it trails ours_v2 by 248k ± 142k and proven_2 by 537k ± 180k.
3. team_x2 is level with us on average (+270k ± 336k over ours_v2, -19k ± 347k against proven_2) but with a different shape. In the middle 80% of matches ours_v2 is ahead by about 173k. x2's average comes from a thin tail: its top 10% of matches are worth +6.0M each, when it lands a very large outpost (jewel, dominant-zone and few-outposts maps) for about 62k less than we pay.
4. Where x2 genuinely beats us is the auction, specifically being pickier. One simple rule from that is worth about +282k ± 195k (+9%). Its cheap bidding and its pricing are not worth copying.

## What the field data says about the gap

Field results (data/field and data/field-in, plan 2) split the net-worth gap into three parts: auction price saved, better outposts, and trading efficiency (profit per unit of outpost value). The head-to-head run below measures the same parts from fresh matches.

## Head-to-head: 240 matches, four focal bots plus sixteen rivals

Matches mix the distinct, half-reference and strongest rivals over all 36 map types. Focal seats: ours_v2, proven_2, team_x2, team_x3. Rivals are the other team bots and fillers.

| Phase / measure | ours_v2 | proven_2 | team_x2 | team_x3 |
| --- | --- | --- | --- | --- |
| Final rank (mean of 20) | 4.24 | 3.48 | 5.13 | 5.08 |
| Net worth | 2.86M | 3.15M | 3.13M | 2.62M |
| Auction: price paid for 2 outposts | 84k | 70k | 22k | 59k |
| Auction: outpost value (lobby score) | 2.18M | 2.39M | 2.50M | 2.08M |
| Opening (first 30 ticks): revenue | 258k | 295k | 351k | 280k |
| Opening: cash at tick 30 | 39k | 59k | 144k | 105k |
| Supply: gross contract spend | 4.75M | 5.09M | 4.02M | 3.73M |
| Supply: units sold | 172k | 184k | 160k | 135k |
| Trading efficiency (profit / outpost value) | 1.32 | 1.31 | 1.19 | 1.26 |
| Pricing: realised price per unit | 40.4 | 41.0 | 42.9 | 42.4 |
| Rating: mean over the middle of the game | 4.02 | 3.89 | 3.41 | 3.53 |
| Body of the game (tick 30 to 90%): revenue | 5.80M | 6.27M | 5.74M | 4.79M |
| End (last 10%): revenue | 657k | 705k | 674k | 562k |
| End: units wasted and left over | 635 | 418 | 151 | 40 |

### Gap per phase, rival minus ours_v2

| Phase | team_x2 | team_x3 |
| --- | --- | --- |
| Auction price (cheaper for them) | +62k ± 3k | +26k ± 2k |
| Better outposts (value times efficiency) | +506k ± 306k | -130k ± 108k |
| Trading efficiency after the auction | -298k ± 132k | -144k ± 90k |
| Total net worth | +270k ± 336k | -248k ± 142k |
| Opening revenue (first 30 ticks) | +93k ± 28k | +22k ± 11k |

Reading it:

- Auction. x2 pays a quarter of what we pay and ends up with 14% more outpost value, mainly because it waits for better lots. We pay about 85k of our 100k starting cash (median 89k in the distinct mix, 53k even against weak fields). Our price paid is negatively related to our net worth (correlation -0.24), but see the ablations: simply paying less does not fix it.
- Opening. x2 has 144k in cash at tick 30 against our 39k and earns 93k more in the first 30 ticks. proven_2 closes part of this (59k cash, 295k revenue).
- Supply and pricing. These are our strengths. We keep a higher rating (4.0 against 3.4 to 3.5) and sell more units in the body of the game (172k against 160k and 135k). x2 and x3 get a higher unit price by not paying for rating, and lose more volume than they gain. Our profit per unit of outpost value is 1.32 against 1.19 and 1.26.
- End of round. x3 and x2 waste far fewer units (40 and 151 against 635), but at 0.3 to 0.7 credits per unit left over it is worth under 1k. Not a lever.

## How the four bots decide

| Phase | ours_v2 | proven_2 | team_x2 | team_x3 |
| --- | --- | --- | --- | --- |
| Which outposts | Estimated profit over the horizon. Bids on a lot only if it is in the best 25% of lots still to come. | Same, second outpost only in the best 11%. | Customers per outpost with neighbours counted, capped at twice the shelf, plus a fixed random taste (+/-10%). Bids if in the best 12 to 18% still to come (first and second), widening to 42 to 52% once a rival has taken a lot it tried for. | Estimated gross profit with sold and pending neighbours. Preference rises from the best 11% early to about two thirds as lots pass. Entry time varies by name. |
| How much | Opens at 11. When someone has bid, one decisive counter up to a cash-based ceiling (cash minus opening stock money, scaled by lot value; second outpost at most 55% of lot value). | Same, ceilings about 94k and 99k, not binding. | Leader plus 1 plus about 25 credits when quiet. When contested, plus 500 to 5,500 by lot rank. Ceiling 32% of cash for the first, 40% for the second. | Leader plus 2.5%. Last half second, up to 350 more on the best lots. Ceiling: cash minus 25 to 44k operating money, and a value-based limit. |
| When it stops | After two outposts, or once nothing in its top quarter is affordable. | After two. | After two. | After two. |
| Opening | Orders sized to expected sales plus a 0.65 tick buffer; 5-tick opening contracts. | 3-tick opening contracts, 4% cash reserve. | 83% of cash split across its outposts, cheapest suppliers first. | Cash split across outposts, contracts 8 ticks at first. |
| Supply contracts | Duration goal 32 ticks, up to three chunks, premium only when a supplier is at risk of being full. | Same, with a ladder of small premiums. | Up to 30 ticks, minimum term 7. Cancels queued contracts at once and pauses that supplier for 2 to 35 ticks. Pays 1 to 3 more on crowded suppliers. | 8 to 26 ticks. Cancels queued contracts at once. Pays 1 more when supply is short. |
| Pricing | Monopoly midpoint, discounted by about 12% to buy rating, fading near the end. Follows rivals' dumping. | Same, 11% discount. | Midpoint of cheapest cost and reservation, raised to the clearing price for what is on the shelf. No rating plan. | Search of +/-5 around the midpoint for best profit, including lost sales and rival pressure. |
| Rating | Deliberate investment. | Same. | None. | Valued only through rival pressure. |
| End of round | Contract length cut to the remaining ticks, one extra tick when cheap. | Same, plus horizon prior 500 when the end is unknown. | Shortens to the remaining ticks, skips orders that cannot pay the prepaid first tick. | Same, plus values stock at the cheapest cost in the last two ticks. |

## Ablations on ours_v2

One behaviour changed at a time, same cases and rivals as the baseline (120 paired cases, 40 per mix, maps drawn across all 36 types). Net worth of ours_v2 on these cases: 3.07M. Scratch code: `sim/policies/scratch_diag_variants.py`, run by `sim/policies/scratch_diag_harness.py`.

| Change (copy of x2 or x3 behaviour) | Pairs | Net worth change | Outposts won | Verdict |
| --- | --- | --- | --- | --- |
| Pickier lots: only bid on a lot in the best 10% of those still to come (was 25%). Source: x2 (12 to 18%). | 120 | +282k ± 195k (+9.2%) | 5 fewer cases with less than two | Adopt |
| Spend ceiling of 32% / 40% of cash (x2's rule) | 120 | -214k ± 190k (-7.0%) | no change | Do not adopt |
| Hard ceiling of 12k per outpost (about what x2 pays) | 36 (stopped early) | -622k ± 401k (-19.7%) | 9 of 36 cases lose an outpost | Do not adopt |
| Midpoint pricing with no rating discount (x2 and x3) | 120 | -323k ± 95k (-10.5%) | no change | Do not adopt |

Detail on the pickiness change:

- Outpost value rises by 179k ± 115k, price paid falls by 7k ± 3k, revenue rises 476k ± 399k.
- By mix: distinct +377k ± 465k, half-reference +391k ± 269k, strongest +78k ± 233k.
- By map: jewel, dominant-zone and few-big-zone maps +699k ± 806k (18 cases); scarce-supply maps +303k ± 437k (14); shared and crowded maps -134k ± 242k (29); tiny-shelf maps -22k ± 88k (17).
- In 42% of matches it is better, in 58% the same or worse. The gain is in the tail. The rank change is +0.36 ± 0.51, not clearly different from zero. Treat the size of the gain as uncertain, the sign as probable (lower end of the interval is about +87k).

Detail on the failures:

- The 12k ceiling loses 617k ± 249k of outpost value. We fail to win good lots because rivals bid more.
- The 32% / 40% rule loses 217k ± 119k of outpost value (largest on jewel and dominant-zone maps, -761k ± 602k over 18 cases), and saves 25k of price. It only helps on scarce-supply maps (+332k ± 670k, 14 cases), where the interval includes zero.
- No rating discount gives up 50k units of volume (-1.44M revenue) for a higher price; it hurts on every mix (distinct -291k, half-reference -406k, strongest -271k) and on shared and crowded maps (-687k ± 261k). Only scarce-supply maps lean the other way (+127k ± 171k, 14 cases, inconclusive).

### If every team copies it

A field of twenty identical bots, 24 maps, compared with twenty copies of ours_v2 on the same maps. Mean net worth per team:

| Bot in all 20 seats | Net worth | Auction price | Change in net worth |
| --- | --- | --- | --- |
| ours_v2 | 1.48M | 70k | baseline |
| Spend ceiling 32% / 40% | 1.53M | 36k | +46k ± 20k |
| Pickier lots (10%) | 1.50M | 76k | +20k ± 39k |

- Pickiness stays neutral (not harmful) when everyone does it. The gain against a mixed field is not a trick that disappears when rivals copy.
- The cash ceiling is the opposite. It loses against rivals who do not cap (-214k) and gains when everyone caps (+46k), because the bidding war ends. That is a sign it is a coordination move, only good for us if rivals already do it. Do not adopt.

## Rules to adopt

1. Be pickier about the lot. Raise `site_quantile` from 0.75 to 0.90 for the first outpost. Keep the existing qualification guard (`urgent`) so we never end with zero outposts. Evidence: +282k ± 195k over 120 paired cases, neutral in a copies field. Hurts a little on shared and crowded maps (-134k ± 242k, not significant). Note proven_2 already uses 0.76 for the first and 0.89 for the second outpost, so the untested question is whether proven_2 gains from the 0.90 on the first lot as well.
2. Nothing else from x2 or x3 passed the test. Cheaper bidding, a cash ceiling and no-rating pricing all lose against a mixed field.

## Things that only work against weak rivals

- Capping what we pay (12k, or 32% / 40% of cash). Fine when everyone else bids low, a loss otherwise.
- Pricing without a rating plan (x2, x3). It earns more per unit but sells fewer units. On the weak mix (1-credit reference bots) x2 and x3 are ahead of us in about half of paired cases, so a field that does not compete for rating makes it look better than it is.

## Not tested, in order of likely value

- Opening cash. x2 and x3 start trading with 105k to 144k in hand against our 39k, and earn 22k to 93k more in the first 30 ticks. proven_2 already recovers part of it. A rule that spends less at the auction only when the leading bid is a 1-credit reference bot (our median spend against the weak mix is still 53k) was not run.
- Cancel queued contracts on the same tick and pause that supplier (x2, x3). Our profit per unit of outpost value is already higher than theirs, so any gain is likely small.
- x2's contested mode (bid 500 to 5,500 higher on top-ranked lots once a rival takes a lot it wanted). It may explain its jewel wins but was not isolated.

## Method and limits

- Field numbers come from the 9,241 stored matches (paired by case, mixes distinct, half-reference, strongest, no copy-heavy mixes).
- Head-to-head: 240 matches built with the field study's case builder (`make_case`, map generator, team admission) and `tournament.play` with tick traces. Two worker processes. Revenue by phase was checked to sum exactly to the engine's total.
- Phase definitions: opening is ticks 0 to 30, body is tick 30 to 90% of the game, end is the last 10%. "Outpost value" is the field study's lobby score.
- Ablations used 120 paired cases, not the 200 asked for, to stay inside the time and the two-worker limit. The pickiness result would need more cases to pin the size down. The 12k ceiling ran for 36 pairs and was stopped once its interval was clearly below zero.
- Copies test: 24 maps, one match per bot per map.
- Mean net worth is dominated by a few matches with a very large outpost. Median and rank changes are reported next to the means where they differ.
