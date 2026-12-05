# Demand fidelity: simulator vs the real server

Checked on 6 Dec 2026 against the recording of game 15 (13 seats, 26 outposts, 8 zones, 500 ticks).
Verdict: **the simulator's demand rule matches the server.** No code change was made.

## The rule

Kit (`SpiceRush/docs/GAME_MANUAL.md`, "How Customers Shop"):

1. Per zone, customers are split across owned stores by rating: `customers = round(pop × rating / Σ ratings)`.
2. `maxDemand = round(customers × 1.5)`.
3. `willing = round(maxDemand × max(0, 1 − price / R))`, with `R = 3 × mean listed supplier price of the map`.
4. A store's stock is split across its zones in proportion to willing demand (largest remainder, ties to the lower zone id); `sold = min(willing, allocated stock)`.
5. Ratings used for shopping are the ones from the end of the previous tick.

Simulator (`sim/engine.py`): `reservation` at line 128, `fraction` at line 321, customers and willing demand at lines 436–440, stock cap and zone split at lines 441–467.
These steps are the same as the kit's, including Java rounding (`jround`) and Java's compensated summation (`java_sum`).
For game 15, `R = 3 × 158/7 = 67.71` in both the recording and `sim/field/trial_maps/game15.json`. No differences were found in price response, rating split, zone sharing, two-zone outposts, stock/shelf caps or rounding. There is no randomness in shopping, on either side.

## Test against the recording

Source: `db/sales.csv`, which has one row per (tick, outpost, zone) with units sold, units demanded and revenue.
Each row was predicted from the zone population, the owned stores' ratings at the end of the previous tick (`stores_by_tick.csv`) and the **price actually charged**, which is revenue / units sold.
16,395 of the 16,500 rows have an exact charged price. Every zone in game 15 has at least two owned outposts, so the "alone" group is empty.

| Group | n | median actual/pred | mean actual/pred | total actual / total pred |
|---|---|---|---|---|
| all | 16,395 | 1.000 | 1.000 | 1.0000 |
| price ≤ 35 | 7,093 | 1.000 | 1.000 | 1.0001 |
| price 36–45 | 9,016 | 1.000 | 1.000 | 1.0000 |
| price 46–55 | 175 | 1.000 | 1.000 | 1.0001 |
| price 56+ | 111 | 1.000 | 0.996 | 0.9973 |
| rating < 3.0 | 2,473 | 1.000 | 1.000 | 0.9999 |
| rating 3.0–3.99 | 7,612 | 1.000 | 1.000 | 1.0001 |
| rating 4.0–4.89 | 4,501 | 1.000 | 1.000 | 1.0001 |
| rating ≥ 4.9 | 1,809 | 1.000 | 1.000 | 0.9997 |
| shared zone | 16,395 | 1.000 | 1.000 | 1.0000 |
| 1-zone outpost | 8,439 | 1.000 | 1.000 | 1.0000 |
| 2-zone outpost | 7,956 | 1.000 | 1.000 | 1.0001 |

- 97.2% of rows match exactly and 99.9% are within one unit. The leftover differences are symmetric ±1, which fits a customer count that rounded differently because a rating snapshot was slightly off.
- Units demanded: 1,700,246 in the recording against 1,700,167 predicted (+0.005%).
- Sold never exceeds demanded. All 56 stock-limited ticks at two-zone outposts split stock exactly as the largest-remainder rule says.

## Where the "3–4× more demand above 55" came from

That came from the `price` column of `stores_by_tick.csv`, not from the demand rule.
The recorder reads the price after the tick, so a bot that reprices between shopping and the snapshot is logged with its *next* price. This happened in 152 of 16,395 rows, mostly in the first 50 ticks and mostly for Moto 1, Wildcard 1 and Andrei 2.

Two Sunbleach Market Hall (Wildcard 1) examples:

| Tick | Logged price | Price charged | Units sold | Rule at the charged price | Rule at the logged price |
|---|---|---|---|---|---|
| 10 | 66 | 62 | 23 | 23 | 7 |
| 25 | 57 | 40 | 99 | 99 | 38 |

When fitting rivals from a recording, take the price from `db/sales.csv` (`REVENUE / ITEMS_SOLD`), not from `stores_by_tick.csv`.

## What it means for pricing

The simulator does not undersell at high prices. At every price band it predicts the server's volume to within 0.3%, and within 0.01% overall.
Its pricing advice is not biased toward selling too cheap, and fixing this would gain a two-outpost seat roughly nothing per 500-tick game.
Wildcard 1's remaining replica miss must come from its policy, for example opening prices fitted from the logged column, not from the engine.
