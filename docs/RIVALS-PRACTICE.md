# Rivals in the 6 Dec practice games

Replicas of the seats in the five recorded practice games (7, 12, 13, 17, 20), built from the organisers'
recordings (`docs/briefs/practice-games.md`). Each section is written by the agent that owns those seats. The
seat-to-replica map is `sim/field/practice_pool.json`, and `tools/practice_replay.py --game N` replays a game.

## Winners

Diana 1, 2 and 3 (one bot run three times; Diana seats won games 12, 13, 17 and 20), the Andrei family and
Ioan 1 and 2. The code is in `sim/policies/p_common_winners.py`, with one thin `rival_p_*.py` per variant.
R is the reservation price (3 x the mean supplier list price: 61.7 in game 12, 64.3 in game 13, 62.1 in game
17 and 58.7 in game 20). The cheapest supplier lists at 18 in every game. The one-store profit optimum
(R + cheapest) / 2 is about 40.

### Diana

Selling is the same in all four games:

- **Opening ticks.** The bot charges the clearing price for whatever is on the shelf (about 61 at tick 20,
  while the first deliveries arrive), so it sells exactly what it has (sold = demanded on 100% of ticks).
- **Floor.** Once stock arrives, the price drops to a floor of 27 (26 in game 20), which is 0.67 of the
  optimum. The floor holds until about 36% of the game (ticks 150-230).
- **Ramp.** After that the price rises by 1 every 20-32 ticks, with the gaps growing, and reaches about 40
  (the optimum) by ticks 450-490.
- **Rating.** The rating starts low (2.4-2.9 at tick 100, because of the opening prices) and climbs to
  3.8-5.0 by the end. Only game 12's Diana 1 jumped to 40 when its rating hit 5.0; later versions do not.
- **Suppliers.** Only the two cheapest suppliers (list 18 and 19). The tip is +1 in games 12 and 13 and 0 in
  games 17 and 20. Most contracts run 50 ticks, about 430-575 contracts per seat, and almost all are
  cancelled one tick before they end.
- **Average price.** 30.8-32.7, which is the same as the field (31.1-33.5).

The auction changed between game 12 and game 13. From game 13 on:

- **One bid per lot.** Each bid lands 0.12-1.3 s before the close and is never raised.
- **One big two-zone lot.** The bot wants one two-zone lot of 220+ customers (300 in game 17) and bids its
  budget minus what it has already spent. Early bids were 91,358, 88,039 and 88,088 (game 13), 93,417 (game
  17) and 84,863 (games 12 and 20). After mid-auction the budget falls to 74-84%, so late big-lot bids were
  66-76k (game 17 lots 25, 34 and 35; game 20 lots 35 and 39).
- **One cheap single.** It also takes one single-zone lot that is usually uncontested. Winning bids were 4,
  534, 1,439, 3,587, 3,752, 3,777, 5,298, 5,482, 6,562, 7,430 and 9,622. Before the big lot, a single gets
  400-950 early or 3-14% of the start cash. After the big lot, it gets 3-7.5%.
- **Staggered seats.** The three seats reach for the big lot at different times. In game 13, Diana 1 and 3
  went early (lots 9 and 10) and Diana 2 mid-auction (lot 20). In game 17 the order was Diana 3 early (lot
  8), Diana 2 mid (lot 25) and Diana 1 late (lot 35). In game 20, Diana 2 went early and Diana 1 and 3 late.
  The replicas are `rival_p_diana` (big lot from the start), `rival_p_diana_mid` (from 45% of the lots) and
  `rival_p_diana_late` (from 80%).
- **Older game-12 version** (`rival_p_diana_g12`, Diana 1 and 3 only). It made no bid before lot 22. Then it
  bid half its cash on a single lot and re-bid 1.38 x the high when outbid, paying 78,962 and 79,179 for
  117- and 93-customer singles. It finished 13th and 12th. Diana 2 in the same game already played the big-lot
  way and won.

Why Diana wins. Medians of the Diana seats against the rest of the field (seats above 200k):

| game | Diana units | field units | Diana avg price | field avg price | Diana auction spend | field spend | Diana score | field score |
|---|---|---|---|---|---|---|---|---|
| 13 | 184,635 | 108,514 | 32.3 | 33.4 | 91,865 | 65,000 | 2.32M | 1.02M |
| 17 | 169,930 | 138,513 | 32.3 | 32.4 | 77,264 | 61,450 | 2.35M | 1.86M |
| 20 | 149,258 | 118,222 | 30.8 | 31.1 | 83,660 | 77,272 | 1.73M | 1.38M |
| 12 (old) | 95,796 | 110,916 | 32.7 | 33.5 | 90,161 | 62,105 | 1.27M | 1.68M |

- **Volume, not a higher price.** Diana sells 26-70% more units at the same or a slightly lower average price.
  For example, in game 17 Diana 2 sold 237,969 units at 32.3, against 185,073 at 32.4 for the runner-up α.
- **The volume comes from the outpost.** Each seat spends 15-27k more than the field on one big two-zone lot
  (296-300 customers in game 17, against a single-zone median of about 115). It then adds a near-free single
  lot, so two outposts cost the price of one. In game 12, the two seats that paid 79k for a small single
  instead lost: 1.20M and 1.27M against 2.77M for Diana 2.
- **The shelf is never empty.** Contracts are sized to demand, from the two cheapest suppliers, renewed by
  cancelling one tick early. Fill rate is 1.00, so the rating never takes a stock-out penalty.
- **Cheap first, optimum last.** The price sits at 27 while the rating builds, then climbs to 40 when the
  rating is high and the share is locked in.
- **Bids nobody else contests.** One late fixed bid never starts a bidding war. With three seats staggered
  across early, mid and late lots, at least one seat usually lands its big lot uncontested; game 17's lot 25
  went for 68,498 over a high of 283.

### Andrei

`rival_p_andrei` covers "Andrei 70%", "Andrei 30%" and "Andrei 20%" (game 12), "Andrei" (game 13) and
"Andreea (Andrei era ocupat)" (game 7). The 70/30/20/5% labels behave like one bot with different private
caps.

- **Escalator auction.** It opens on every lot within 0.2 s of the lot opening, with 1-5% of its cap (490 on
  singles in game 13). Then it answers each rival bid on the next snapshot, about every 0.5 s. On two-zone
  lots the first raise is 1.5 x the high and later raises are 1.3-1.67 x. On singles it adds the high plus one
  opening step.
- **Caps.** Two-zone caps are 72-90% of cash on most lots (82-88k in game 13; it won lot 8 at 88,029) and
  30-45% on others (39,281 and 30,642). Single-lot caps are 6-35%.
- **Bidding against itself.** In game 12 the four seats bid against each other: total spend was 48k (70%),
  87.8k (30%), 91.2k (20%) and 91.7k (5%).
- **Selling.** The price is R/2 (31-32) from tick 2, plus 1 at ticks 109, 207 and 305, then plus 1 every
  20-25 ticks from tick 350 (reaching 41-42). It buys from the two cheapest suppliers with tips of 0-2,
  mostly in 50-tick contracts, cancelled before they end.
- **Shelf cap in the replica.** The replica stops ordering more than fits on the shelf. The game-15 rule
  over-filled the shelf on the game-12 map: about 100k units were lost per seat, and the original game-15
  replicas lose them too.

`rival_p_andrei_late` covers "Andrei 5%" (game 12), which is the game-15 Andrei 2 style. It makes no bid
before 0.34 s from the close. It bid 62,513 twice (cash minus a 37.5% reserve) and won lot 8. Its second lot
was a single at 29,232 (cash minus an 8.3% reserve). It sells like the escalator.

### Ioan

`rival_p_ioan1` and `rival_p_ioan1_late` play Ioan 1, which finished 3rd in both of its games:

- **Auction.** It makes no bid before lot 9 (game 12) or lot 30 (game 7). After that it places one late bid
  per lot, 0.24-0.42 s before the close. On two-zone lots it bids 45-60% of its cash (59,936; 58,642 won;
  20,106 won; 41,326; 45,127 won). It won one single at 8,421.
- **Selling.** The same shape as Diana: 28-30 until about tick 200, then up to 39-40. Its rating reaches
  5.0.
- **Suppliers.** It contracts with the supplier that has the most free room: list 21 in game 12 and list 18
  with a +2 tip in game 7.

`rival_p_ioan2` and `rival_p_ioan2_late` play Ioan 2:

- **Auction.** It makes no bid before lot 21 (game 7) or lot 35 (game 12). In game 12 it paid 65,424 for an
  uncontested 149-customer single.
- **Selling.** A flat price of about 35 (0.88 of the optimum) all game, from the cheapest suppliers with a
  +1 or +2 tip.

### What stays constant and what changed

Constant across games:

- Diana's selling: clearing price, then a 27 floor, then a ramp to 40.
- Diana's supplier and renewal rules.
- Andrei's R/2 stepped price and escalator.
- Ioan's late-only bidding.

What changed is Diana's auction. Game 12's Diana 1 and 3 overpaid late for small single lots. From game 13
on, every seat buys one big two-zone lot with a fixed budget bid plus a near-free single, staggered across
the auction. Games 13, 17 and 20 run that latest version, and it won all three.

### Fit

Recorded score against the simulated mean, with the recorded lot order. "Default field" means the other seats
are played by the replay tool's fillers (3 seeds). "Strong field" means every other seat plays
`rival_p_ioan1` (2 seeds), because its prices (28 rising to 40) and ratings are close to the recorded field's.

| game | seat | replica | recorded | default field | Δ | strong field | Δ |
|---|---|---|---|---|---|---|---|
| 17 | Diana 2 | rival_p_diana_mid | 3,178,791 | 3,517,823 | +11% | 2,592,789 | -18% |
| 17 | Diana 1 | rival_p_diana_late | 2,345,771 | 2,655,320 | +13% | 2,548,402 | +9% |
| 17 | Diana 3 | rival_p_diana | 2,153,224 | 2,926,944 | +36% | 4,318,316 | +101% |
| 13 | Diana 1 | rival_p_diana | 2,532,588 | 3,344,545 | +32% | 2,623,075 | +4% |
| 13 | Diana 2 | rival_p_diana_mid | 2,322,022 | 3,187,929 | +37% | 3,140,320 | +35% |
| 13 | Andrei | rival_p_andrei | 1,967,968 | 2,801,861 | +42% | 1,726,164 | -12% |
| 13 | Diana 3 | rival_p_diana | 1,942,699 | 3,128,167 | +61% | 2,958,724 | +52% |
| 20 | Diana 3 | rival_p_diana_late | 1,869,035 | 3,272,281 | +75% | 2,188,164 | +17% |
| 20 | Diana 1 | rival_p_diana_late | 1,725,183 | 2,621,724 | +52% | 1,964,956 | +14% |
| 20 | Diana 2 | rival_p_diana | 1,107,218 | 2,637,266 | +138% | 1,927,081 | +74% |
| 12 | Diana 2 | rival_p_diana | 2,771,469 | 2,084,247 | -25% | 1,927,470 | -30% |
| 12 | Andrei 70% | rival_p_andrei | 2,347,888 | 3,620,630 | +54% | 1,205,476 | -49% |
| 12 | Ioan 1 | rival_p_ioan1 | 2,236,690 | 2,922,740 | +31% | 1,330,252 | -41% |
| 12 | Andrei 30% | rival_p_andrei | 2,161,774 | 2,714,897 | +26% | 1,226,128 | -43% |
| 12 | Andrei 5% | rival_p_andrei_late | 2,019,823 | 1,983,870 | -2% | 1,541,363 | -24% |
| 12 | Andrei 20% | rival_p_andrei | 1,797,938 | 3,176,181 | +77% | 1,142,711 | -36% |
| 12 | Diana 3 | rival_p_diana_g12 | 1,270,715 | 1,504,659 | +18% | 1,188,394 | -6% |
| 12 | Diana 1 | rival_p_diana_g12 | 1,202,082 | 1,707,163 | +42% | 915,500 | -24% |
| 12 | Ioan 2 | rival_p_ioan2_late | 1,119,853 | 1,477,088 | +32% | 901,711 | -22% |
| 7 | Ioan 1 | rival_p_ioan1_late | 2,169,679 | 2,497,813 | +15% | 1,400,850 | -35% |
| 7 | Andreea | rival_p_andrei | 1,652,610 | 3,101,246 | +88% | 2,389,368 | +38% |
| 7 | Ioan 2 | rival_p_ioan2 | 1,573,647 | 2,551,640 | +62% | 920,425 | -35% |

Score is not identifiable from these seats alone. The two fields bracket the recorded score for 11 of the 22
seats, and 8 seats land within ±15% in at least one field. The behaviour the replicas control matches the
recordings:

- average price: Diana 29.8-32.2 simulated against 30.8-33.4 recorded; Andrei 33.8-34.0 against 33.1-35.1;
  Ioan 1 32.2 against 33.3; Ioan 2 35.1 against 35.1;
- auction spend: Diana 80-98k against 74-93k;
- price path: clearing about 60 at tick 10, 28 by tick 40-60, 35 at tick 350, 39-41 at the end;
- fill rate: 1.00.

What separates the scores is the field:

- **Default field.** The fillers price about 38 and end with ratings of 0.5-2.9, while the recorded field
  priced 31-34 with ratings of 4-5. So the replicas take 1.5-2x the recorded units.
- **Strong field.** Eleven Ioan-style seats undercut harder than the real field did.

Re-run this table once the other practice seats have replicas in `sim/field/practice_pool.json`.

### What Steroizi could copy

Steroizi already beats the Diana replica in Diana's own seat. In game 17, seat Diana 2 scores 3.84M against
3.52M for `rival_p_diana_mid` in the default field, and 3.42M against 2.59M in the strong field (2 seeds
each). In the simulator, Steroizi starts its price rise earlier: 29-31 at ticks 60-150 and 41 by tick 250,
where Diana holds 27 until tick 180. So the items below are worth testing, not proven gains. Each expected
effect is an estimate from the recordings.

1. **Second outpost for almost nothing.** After the big lot is won, bid only 3-7.5% of the start cash, once,
   0.3-1.2 s before the close, on single lots of 85+ customers. Diana's 11 winning single-lot bids had a
   median of 3,777, and most single lots got one bidder. Expected effect: 20-60k more cash at tick 0 when
   Steroizi currently pays more for its second lot (check `auction_spend` in a replay), which is +20-60k of
   final score directly, plus earlier full-size contracts.
2. **One fixed late bid for the big lot: budget minus spent, never an escalation.** A single bid of 85-93% of
   the start cash minus what is already spent, landed in the last 0.5 s, on the first two-zone lot of 220+
   customers. This lot carried 70% of Diana 2's units in game 17. Expected effect: it avoids feeding
   escalators. In game 12, four Andrei seats lifted each other to 88-92k, while lot 25 in game 17 went for
   68,498 over a 283 high. When the big lot is contested, a late fixed bid either wins at its own price or
   loses without pushing the price up.
3. **A cheap phase, then a straight ramp for markets where rivals price 31-34** (the recorded practice field,
   not the simulator's fillers at 38). A floor of 0.67 x the optimum (27) until 36% of the game, then +1 per
   about 20 ticks up to the optimum. Because the price delta in the rating is relative to the zone average,
   pricing 4-6 below a 31-33 field adds +0.006-0.009 rating a tick (0.05 x the relative gap), twice the
   full-fill reward of +0.004 (0.02 x (1.0 - 0.8)). That is how
   Diana took 26-70% more units than the field at the same average price. Expected effect: none in a field
   that already prices at 38. In a field at 31-34, more share, by the same mechanism that makes Diana sell
   more units than the field. Test it as a floor on Steroizi's `price_goal` that applies only when the
   observed zone average is at or below 34.

Already in Steroizi or measured: the two cheapest suppliers with renewal one tick before the end (the "renew"
variant, +3.1 in plan 25), and sizing contracts to demand so the shelf never empties.
