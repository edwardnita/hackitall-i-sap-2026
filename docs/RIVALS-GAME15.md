# Rival styles decoded from practice game 15 (5 Dec, 13 seats, 26 lots, 500 ticks)

Source: the organisers' recording of "Game 5 - Standard 26" (bid trail, contracts, price changes, per-tick store rows).
Seat labels are the names shown in that game. Replicas: `sim/policies/rival_andrei1.py`, `rival_andrei2.py`,
`rival_andrei3.py`, `rival_ra7van.py`, `rival_yolooo.py` (shared code in `sim/policies/g15_common.py`), played with
`python3 tools/game15_replay.py`. "Guessed" marks a rule that fits few data points.

## Andrei seats across games

Only games 12 and 15 have final scores for these seats. Game 12: seat 3 first (3.22M), seat 1 7th (1.71M), seat 2 10th (0.85M).
Game 15: seat 2 2nd (2.29M), seat 3 5th (2.18M), seat 1 10th (1.44M). The three seats run three different auction styles on
the same selling routine; the winner is whichever seat landed a two-zone outpost.

## Auction

Lots are sequential, 10 s each; all Andrei bids land 0.1-0.2 s after the snapshot that triggers them.

- **Andrei 1, the escalator.** Bids 50 within 0.3 s of every lot opening until it owns two. Answers each rival bid with
  `round(1.5 x high - 25)` (2,271 -> 3,382; 4,354 -> 6,506; 6,702 -> 10,028; 8,722 -> 13,058; 12 of 13 raises exact). It stops
  at a private value per lot, the same within 1% when the zone repeats: 22.5k (zone of 740, 4 outposts), 19.0k (690, 4),
  17.4k and 17.5k (650, 4), 13.5k (700, 5), 9.2k and 9.3k (540, 4), 8.1k (470, 5), 28.6k and 43.6-51.9k on two-zone lots.
  Replica formula (guessed): `158 x sum(zone population / outposts in zone) - 7,300`; it is 40% too high on the 540 zone.
  It drives prices up for everyone and wins the mid lots cheaply (9,269 and 17,426).
- **Andrei 2, late fixed bids.** No bid until under 1 s before the close. First outpost: 78,424 at -0.86 s on a two-zone lot
  where the high was 42,992; it passed the better two-zone lot where the high was 63,213 (rule "high below 60% of my bid"
  is guessed). Second outpost: a fixed 12,204 at -0.33 to -0.92 s on four lots (one- or two-zone, at least ~165 customers
  per outpost) whenever the high was still lower; won the fourth unopposed. The amounts are cash minus a reserve:
  100,000 - 21,576 and 21,576 - 9,372; it started trading with 9,372.
- **Andrei 3, the whale.** First outpost: only the two best lots on the map (both two-zone, 690 + 660). Opens at 3.9-4.6% of
  cash, re-raises 1.25-1.65x (random), went to 63,213 (lost to a snipe 0.056 s before the close) and 83,070 (won, 83% of
  cash). Second outpost with 16,930 left: opens at 1.4-2.6% of cash, re-raises 1.24-1.61x, gave up at 5,163 against 7,453,
  won the next lot for 2,767 (caps at 83% and ~40% of cash are guessed from one lot each).
- **Ra7van.** One bid 1.0-1.4 s before the close, none on the first 5-8 lots. The two outposts cost at most 65,000 together:
  second bids were exactly 65,000 minus the first price (55,816 and 27,828). First bids 9,184 (high + 1) and 37,172
  (1.48 x high); later 18,684 and 14,888 on small lots. Which lots it enters is guessed (random 45%).
- **Yolooo.** 6,000 about 1.5 s into a lot, then the next multiple of 3,000 each time it is outbid, up to 21,000.
  Won at 15,000 and 9,000.

### Are late lots uncontested?

Mostly yes, and the best prices of the game were there. Seats with a free slot / of those, seats with cash for the winning
price: lot 13: 9 / 5; lot 16: 8 / 6; lot 18: 7 / 4; lot 19: 6 / 2; lot 20: 6 / 3; lot 22: 5 / 5; lot 23: 4 / 2; lot 24: 3 / 3;
lot 25: 2 / 2; lot 26: 1 / 1. Lots 22, 24 and 25 each had a single bidder and went for 11,955, 14,888 and 12,204 (a 700,
a 540 and a 660 zone); lot 26 (540 zone) had no bid at all; lot 15 (470 zone) went for 2,767. Two-zone lots stayed
contested to the end (62,875 at lot 19, 44,469 at lot 23) because the seats that had waited still held 62-100k.
The cheap window is single-zone lots from about lot 20 of 26.

## Selling (Andrei 2 and 3; seat 1 is the same without the price search)

- **Price.** 75 for ticks 0-1 (above the 65.4 nobody pays over: a placeholder while stock arrives). Seat 1 then quotes 34.
  Seats 2 and 3, which had 9k-14k cash, quote the price that clears the little stock they can afford: 61, 59, 55, 57, 52,
  50, 44, 48, 36 ... reaching 34 by tick 15-25, with noisy probes of 40-64 until tick ~40. Then +1 every 100 ticks:
  35 from tick 50, 36 from 150, 37 from 250, 38 from 350, 39 from 450. 34 is the revenue-maximising price (half of 65.4,
  plus a little), not the profit-maximising one (~44 at cost 20). They sold exactly the demand on every tick.
- **Why the rating sits at ~3.0 until tick 200.** Full shelves give +0.004 a tick, but pricing 34 against neighbours at 30
  costs about -0.007 x their sales share; the two cancel. When neighbours rise to 44 late in the game the price term
  flips and the rating climbs to 4.1-5.0.
- **Contracts.** Only the two cheapest suppliers (list 20), at list price (seat 1: list + 1). 3-6 contracts per outpost per
  tick of 15-22 units while building up, then top-ups of 3-17 units. Duration is what cash covers: 5 ticks at the start,
  9-14 at tick 25-50, 23 at 50-75, 36 at 75-100, the maximum 50 from tick 100 (duration = cash / cost of one tick of full
  supply fits all five windows). Stock near zero until tick ~35, then 1-1.5 ticks of demand (150-350 units).
- **Cancel one tick before the end.** Every running contract is cancelled at `endTick - 1` and replaced. A D-tick contract
  is prepaid for D ticks but delivers D - 1 times; one tick before the end the server counts 2 ticks as remaining and
  refunds 80% of them, while only 1 delivery is lost. Net gain 0.6 of a tick's cost per contract: supply is 1.2% cheaper on
  50-tick contracts and 9% cheaper on 5-tick ones (which is what makes their 5-tick cash-poor start affordable).
  **Verdict: a real saving that we should copy**, if a live test confirms the refund (our engine `sim/engine.py` already
  reproduces it). Steroizi cancels only stalled queued orders today, so this is new for us. Worth roughly 20-30k a game.
  Cancelling an order that never started costs 20% of its prepayment; seat 2 did that 35 times in the first ticks.

## Supplier behaviour: order sizes and tips

- The two list-20 suppliers (capacity 1,378 and 1,163) were at 97% or more on 69 and 60 ticks, almost all before tick 150;
  the three list-23 suppliers never filled (peak 93%, 33%, 46%) and never refused an order.
- **All-or-nothing is confirmed**: all 58 orders that never started were larger than the free capacity at their activation
  tick, and 28 times a later, smaller order at the same or a lower offer started while an earlier, larger one did not.
- On near-full ticks, started on time / delayed / never: units 1-5: 136 / 3 / 1; 6-15: 180 / 8 / 8; 16-30: 246 / 58 / 34;
  31-60: 91 / 20 / 4; 61 and up: 43 / 5 / 9. By tip: list: 283 / 61 / 42; +1: 153 / 31 / 9; +2: 84 / 2 / 4; +3: 176 / 0 / 1.
- **Rule to use**: read the supplier's free capacity and never order more than it; when a cheap supplier is within ~15% of
  full, split into blocks of 15 or less and tip +2 (or +3, which only the Moto 2 seat and we paid: it was never refused);
  at list price expect one order in four to wait or fail on those ticks. After tick ~150 tips buy nothing.

## Fit of the replicas (tuned 6 Dec, recorded lot order, seeds 1-5, our seat played by team_vlad)

| Seat | Replica mean | Recorded | Units sold vs recorded | Outposts (5 seeds) |
| --- | ---: | ---: | ---: | --- |
| Diana 1 | 2.60M | 2.54M | +9% | 2 in 5 |
| Andrei 2 | 2.11M | 2.29M | -12% | 2 in 5 |
| Diana 2 | 1.77M | 2.28M | -32% | 2 in 5 (small second lot in 4) |
| Wildcard 2 | 2.51M | 2.24M | +18% | 2 in 5 |
| Andrei 3 | 2.04M | 2.18M | -12% | 2 in 5 |
| Moto 2 | 2.02M | 1.91M | +8% | 2 in 3 |
| Ra7van 2 / 1 | 1.66M / 1.60M | 1.71M / 1.54M | -9% / -4% | 2 in 5 |
| Wildcard 1 | 1.02M (1.55-1.59M with Steroizi or Safe in our seat) | 1.61M | -27% | 2 in 5 |
| Andrei 1 | 1.59M | 1.44M | -6% | 2 in 5 |
| Yolooo 1 | 1.22M | 1.14M | +1% | 2 in 5 |
| Moto 1 | 0.29M | 0.51M | +12% | 1 in 5 |

What the tuning changed (Diana 1 style base, used by Diana 2, Wildcard 1/2 and Moto 1/2): suppliers are read fresh
each tick (the base kept the reset-time copy, so it never saw full suppliers and lost 0.2-0.3M a game to orders
that never started); a list-20 supplier is used only while 12% of its capacity stays free, else the list-23 one with
most room, which is where the recorded Diana and Wildcard seats bought half their stock; every contract is cancelled
one tick before its end (all 1,300 recorded cancels of this style are of that kind, none mid-contract); Moto 1 signs
one 3-tick contract a tick for half the demand, as recorded. Auction values refitted: Diana 1 and Wildcard 2 182 per
customer on two-zone lots, Diana 1 228 on single-zone ones, Wildcard 2 at its 63% cap on the third two-zone lot,
Moto 2 always tops by 800 (0.05 s on two-zone lots), Diana 2 skips lots under 155 customers before its first win.

Not matched, and why:
- Wildcard 1 started trading with 384 and recovered by selling at 57-66 in the first 40 ticks: the server sold it
  23 units at 66 and 99 at 57 on its 740 zone, three to four times what the simulator's linear demand gives at
  those prices (about 6 and 31 from its rating share). In the simulator the same start starves it until tick 350.
- Diana 2 and the late lots: its replica bids as recorded, but on the day every small second lot it tried went to
  a rival (Andrei 1, Ra7van 1, our seat, Andrei 3); in the replay those lots are often uncontested, so it takes a
  9-13k single lot and misses the 58,773 snipe on the 308-customer lot 17. With a big second lot it scores 2.8M.
  Ra7van bid only on every third lot (6, 9, 12, 18, 21, 24) in the recording; making the replica do that, with or
  without a coin flip, cost both Ra7van seats an outpost in most seeds, so the random entry stays.
- Moto 1 sells the recorded volume at the recorded prices, but its rating stays near 3.0 until tick 300 where the
  recorded one climbed to 4.3, so the last 150 ticks earn 0.18M instead of 0.45M.

## Improved rival variants (6 Dec)

Diana 1, Wildcard 2 and Moto 2 keep their original bids and add a fallback near the end of the auction when
there is a free outpost slot. They raise the standing bid by 800 on the last contested lots and bid on empty
lots one round earlier. Diana 1 and Wildcard 2 leave supplier headroom even on partial fallback orders.
Moto 2 keeps its tipped cheap orders when they cover at least a quarter of the shortfall and can use a
profitable backup supplier when they fall short. Moto 2 also raises its empty-shelf price, keeps more stock
and cancels active contracts one tick before they end. All three skip one-tick orders, which cannot activate.

Paired `tools/game15_replay.py` runs used seeds 1–3, recorded lot order, and Steroizi in `EduardNita 1`.
Each plus policy replaced only the original policy in its own seat. Scores are final net worth.

| Seat | Seed 1 original → plus | Seed 2 original → plus | Seed 3 original → plus | Mean original → plus |
| --- | ---: | ---: | ---: | ---: |
| Diana 1 | 1,970,588 → 2,033,287 | 2,314,536 → 2,417,295 | 2,445,192 → 2,541,713 | 2,243,439 → 2,330,765 |
| Wildcard 2 | 2,079,842 → 2,120,244 | 2,232,499 → 2,317,892 | 1,744,421 → 1,804,252 | 2,018,921 → 2,080,796 |
| Moto 2 | 1,832,053 → 1,959,918 | 2,654,685 → 2,744,162 | 2,800,921 → 2,913,596 | 2,429,220 → 2,539,225 |

Both versions won two outposts in every paired replay and paid the same auction spend. These replays measure
the trading changes. The auction fallbacks will see more varied competition in the 40-outpost field study.
No orders expired before activation in these runs. Diana 1 and Wildcard 2 still cancelled some stalled orders
when rival bids for the same supplier filled its capacity before activation.
