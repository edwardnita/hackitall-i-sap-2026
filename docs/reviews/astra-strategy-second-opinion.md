# Astra Strategy — independent second opinion, 5 December

**My challenger would buy the portfolio with the highest incremental trading profit after financing, then price against the next several deliveries.** The same store can justify a discount when supply is plentiful and a price increase when its stock would sell out anyway. The objective is first place on the sum of three rounds’ net worth.

## How Astra would play

1. **Value both locations together.** For each remaining lot, allocate each zone’s population across its expected occupied stores by rating. Start with equal ratings. Apply the demand curve and cap sales by shelf room and affordable supplier capacity. Compare projected margin with and without the lot, recomputing sales at our first store too. Rank pairs on combined profit. This captures the cost of competing with ourselves and the benefit of taking demand from another team.
2. **Value waiting in credits.** Replay the remaining auction in a small fixed sample of possible lot orders using the observed clearing prices for similar lots and remaining rival slots. Compare buying now with the best affordable portfolio obtainable after passing. Bid up to the price at which buying stops improving expected terminal wealth, leaving enough cash for both stores’ first profitable deliveries. Include zero-store outcomes when valuing a pass. In the last feasible qualification opportunity, buy an affordable store and preserve opening supply cash. Use the lot deadline and observed latency to time the bid.
3. **Buy deliveries, not nominal capacity.** At play open, choose the most profitable affordable first contract across the two stores. A duration of one never delivers. Even with immediate admission a duration of five buys at most four deliveries, so an 18-credit offer costs at least 22.5 per delivered unit. Rank subsequent orders by incremental expected sales and inventory value less prepayment, including missed deliveries, shelf overflow and the alternative use of that cash at the other store. Use observed free capacity and our admission history to estimate queue delays. Divide large orders into pieces that can activate individually. Reconsider queued orders when a cancellation and replacement has higher expected value after the penalty.
4. **Price over the delivery cycle.** Start with the kit reservation price of three times the mean supplier price. For each store and candidate integer price, project rounded zone demand, available stock, sales and rating for ten ticks. Include both owned stores in shared zones. Compare holding the price against a small set of alternatives around the profit midpoint and the highest price that still clears forecast supply. Pick the price with the best projected net worth, then review every five ticks or immediately on a supply change. Near a possible finish, value stock at the cheapest listed supplier price and live contracts at their refundable value. Ten ticks is a planning window, independent of the round clock.
5. **Account for hidden opponents.** Start projections with low, middle and high rival-price scenarios. Weight each by how closely its predicted rating changes and our inventory changes match recent observations. Refit demand using ticks when stock remained after shopping. A sellout gives only a lower bound on demand. When multiple scenarios still fit, choose the price with the best average projected score across them. Cache zone shares and evaluate one store’s price at a time to keep callbacks fast. Between rounds carry forward measured bidding and supply behavior, and rebuild geometry and prices for the new map.

## What the available data supports

I derived the policy from the local trading engine and kit map before comparing it with the owner’s selection. I tested the pricing decision separately in six controlled 60-tick cases using the engine’s shopping and rating updates. Every location was occupied. Other stores replenished to shelf capacity each tick and held one price. Our store received a fixed quantity costing 18 per unit each tick. Both dynamic policies reviewed prices every five ticks and searched the same integer price grid. Their forecasts used the actual fixed rival price and supply. The numbers are trading gain after purchases, including remaining stock valued at 18.

| Kit store | Units/tick | Rival price | One-tick forecast | Ten-tick forecast |
| --- | ---: | ---: | ---: | ---: |
| Malachite Salt Shop | 60 | 35 | 113,369 | 113,395 |
| Malachite Salt Shop | 120 | 35 | 143,135 | 147,138 |
| Malachite Salt Shop | 120 | 50 | 163,146 | 166,200 |
| Goldsand Trading Post | 40 | 35 | 65,536 | 65,746 |
| Goldsand Trading Post | 80 | 50 | 72,838 | 75,059 |
| Ginger Salt Shop | 60 | 42 | 83,540 | 86,500 |

The gain ranges from 26 to 4,003 credits. The smallest gain was at Malachite with tight supply. Doubling supply there at the same rival price produced the largest gain. Part of the difference may come from terminal inventory valuation entering the longer forecast earlier. These six designed cases establish a reason to run the challenger. They do not measure auction quality, hidden-price inference, supply contention or three-round victory. Inputs are in `sim/kit/map.json` and `sim/engine.py`.

## Comparison after the independent decision

The owner selected **Proven 2** in `docs/reviews/strategy-draft.md`. Its documented price rule discounts the cost/reservation midpoint while rating gains are valuable. Astra makes the size and direction of that adjustment depend on forecast deliveries, remaining stock and zone competition. Its auction bids also depend on the expected value of passing a specific lot. The cleanest first comparison changes pricing alone. A full-policy comparison then tests whether the auction and contract decisions add value. Proven 2 remains the measured incumbent. Astra has no full-match result yet.
