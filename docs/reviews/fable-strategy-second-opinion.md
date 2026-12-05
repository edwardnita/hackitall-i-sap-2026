# Fable strategy: a second opinion

Written 5 Dec 2026. Derived from the engine formulas and the recorded match data only, without reading the current strategy first. The bot is `sim/policies/second_opinion.py`. It is a **variant to be tested**, not a baseline: nothing in the live bot, its config or the field study was changed.

## The idea in one paragraph

Customers are split between the outposts of a zone by rating alone, and nearly every zone is shared by four outposts. So the share of rating inside a zone is the asset, and price is the tool that moves it: a price below the zone average raises our rating and, because the average is weighted by units, it also lowers the rating of every dearer rival in proportion to how much we sell. The bot therefore reads each rival's price out of the public rating changes, and each tick picks the price that is best for profit now plus the value of the rating shares that price leaves behind. It sells cheap while that still moves shares, and returns to the normal price once its rating is at 5.0 or the rivals stop falling.

## What the data says

- **Rating share is worth far more than margin tuning.** House bots earn about 3.4 credits per reachable customer per tick; with rating dominance (5.0 against 0.5) the same site allows about 9.2.
- **The price term does not depend on our own volume, but our volume drags the zone average.** A cheap seller with many units punishes every dearer rival in its zones.
- **Rivals' prices are hidden but computable.** A rival's rating step minus the full-fulfilment step is its price term; solving the zone averages gives its price. Measured against the true prices: median error 0.8 credits, 90% within 7.
- **Against rivals that hold their price, a long discount pays about double.** In a model of a four-outpost zone, selling at cost + 5% for 130 ticks and then 10% under the rivals earned 2.07 times the profit of pricing like them. A constant mild undercut (what the current bots do) earned 1.08 to 1.18 times.
- **Against rivals that follow the price down, the same discount is a price war.** Everybody ends at 5.0 with equal shares and thin margins. This is the bot's main weakness (see limits).
- **The auction is two markets.** A few sites are fought over at 40,000 to 60,000; many others sell for almost nothing or stay unsold. An empty slot costs far more than any auction saving.
- **At tick 0 everyone orders from the cheapest supplier**, so those orders queue, and cancelling a queued order costs 20% of the whole prepayment.
- **Two engine loopholes, not used:** selling a few units at price 1 while out of stock raises rating faster than honest selling (+0.009 against +0.004 a tick); cancelling a contract with one delivery left refunds 1.6 deliveries of cash for one delivery of goods (coded as `trim`, off, untested).

## The rules of the bot

### Auction
1. Value a site by the profit of the customers it can reach: half at an equal share, half at a dominant share (`lam`).
2. A site is worth paying for only above the site that waiting would bring: the one at 35% from the top of the lots left, sliding to 75% as the last 20 lots run out.
3. Pay up to all cash except 7,000 per outpost; bid 1.15 × the usual price for that kind of lot, never above that ceiling.
4. When the lots left are fewer than three per free slot, bid the full ceiling on anything.
5. One bid, 150 ms before the lot's own deadline.

### Price, every tick
6. Recover every neighbour's price from its last rating step.
7. For each own outpost try every whole price from cost + 5% to the top, and score it: profit now × a weight (up to 3 while cash is short) + the profit the new rating shares would bring over 30% of the ticks left (`kappa`).
8. Never price below cost + 5%; never price so low that demand exceeds stock unless the score says the rating gain pays for it.

### Supply
9. Buy for the tick after next, up to the planned sales plus 6%.
10. One contract length for all orders of a tick, sized to cash: 4 ticks when poor, up to the limit when rich.
11. At tick 0 skip the cheapest supplier and split over two; pay 1 to 2 credits over list when a supplier is nearly full.
12. A queued order waits a quarter of its length, then is cancelled; short queued orders are cancelled at once.
13. After the last possible order a unit is priced at what the final score pays for it.

## Measured

Same 16 maps and seeds for every candidate, one candidate in seat 1 against 19 fixed rivals, 500 ticks. Three-round figures use every combination of three of the 16 matches, summing all 20 seats.

| Table | Candidate | Mean rank | First | Top 3 | Net worth | Outposts | 3 rounds: first | 3 rounds: top 3 |
|---|---|---|---|---|---|---|---|---|
| Our strongest bots | Fable (final settings) | 4.25 | 31% | 56% | 2.80M | 2.00 | 52% | 84% |
| Our strongest bots | Proven 2 | 9.62 | 0% | 19% | 1.78M | 1.06 | 0% | 9% |
| Our strongest bots | Ours v2 | 12.62 | 0% | 6% | 1.51M | 1.38 | 0% | 1% |
OUT_ROWS

"Our strongest bots" is the house table of `tools/team_match.py`: Ours v2 × 3, Proven 2 × 3, Consensus × 3, Atlas 2 × 2 and eight team bots. "Outside teams" is the 16 admitted team bots plus the reference bot.

The rating weight was the only setting swept: 0.15 → 2.77M, 0.3 → 2.80M, 0.5 → 2.64M, 1.0 → 2.02M. It is set to 0.3.

## Where it differs from the approved strategy

| | Approved (Proven 2) | Fable |
|---|---|---|
| Price | Halfway between cost and the top, about 11–12% lower while rating still wins customers | Chosen every tick from the rivals' recovered prices; 25–35% lower while shares move, normal price after |
| What it knows of rivals | Ratings | Ratings and each rival's price |
| First outpost | Best quarter of what is left, no cap under 60,000 | Any site clearly above what waiting would bring, up to cash minus the floor |
| Second outpost | Best tenth | Same bar as the first; takes a decent free lot early |
| Supply | Tick-0 short order, then long contracts in 2–4 parts | Length follows cash, from 4 ticks to the limit; avoids the crowded supplier at tick 0 |

Same in both: always two outposts, one late bid, start at tick 0, no tuning to a guessed round end.

## Limits, plainly

- **Small sample.** 16 matches per candidate, on my own runner. It is evidence to justify a proper test, not a verdict.
- **Proven 2 looks weaker here than in the field study** (1.06 outposts won, rank 9.6 against 4.5 in the league). The house table is much harder than the field's, but the runner may also not build Proven 2 exactly as the field study does. The proper test must use the field study's own Proven 2.
- **Price wars.** In a zone full of bots that follow a price cut, the bot leads everyone down and earned about 1.3M (rank 12–13 in 3 of 16 matches). It does not yet detect followers.
- **Sensitive to the rating weight.** Too aggressive (1.0) loses a quarter of the net worth.
- **Tuned on the same 16 seeds it is reported on**, so the figures flatter it somewhat.
- **Not checked for the live server:** behaviour with an unannounced round end, with the map read only from `/game/state`, and under real network delay. The slowest callback was 6.7 ms.
- **Assumes a round of about 500 ticks** when it values a site and a rating step; it only extends that guess if the round runs longer.
