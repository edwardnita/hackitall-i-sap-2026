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

## Field

Every other seat of the five games: the Greek seats (α, αZ, β, γ, κ, λ, π, φ, ω), the game 7 house bots (Nutmeg,
Clove, Sumac, Fennel, Anise, Cardamom, Mace), the anonymous Bot 1-8 of game 13 and the teams that appear in
several games (Stefan, Erikobot, Echipa 13/14, Sniper, Byte M3 Pro, Octabot, Wildcard, Moto1). The shared code is
`sim/policies/p_common_field.py`: Diana 1's supply routine with a per-bot price path (knots of share of the
game against share of R, read from revenue / units) and a per-bot auction. Same seat names often ran different
code in different games, so a few seats have a per-game replica.

### Groups and decoded rules

Times are before the lot closes. Snapshots are published every 250 ms, so a bid inside the last 250 ms is seen by
nobody until the result.

| group | seats | replica | auction | selling |
|---|---|---|---|---|
| Fixed one-shot | π, Mace, Bot 3 | rival_p_pi | 70,000 at 0.33 s on a 165+ customer lot once the standing bid reaches 40k (or late); second outpost 21,000 | flat 0.515 R, 0.555 R late, then the optimum |
| Fixed one-shot | γ, Fennel, Bot 2 | rival_p_gamma | 35,750 at 0.97 s from 42% of the lots, then 25,700 from 65% | flat 0.53 R, 0.58 R late |
| Fixed one-shot | φ, Bot 5 | rival_p_phi | 76,000 at 1.47 s on the first two-zone lot; second outpost 2,880 | flat 0.495 R, 0.513 R from mid-game, 0.60 R at the end |
| Ladder | ω, Bot 4 (Bot 6, Bot 7) | rival_p_omega (bot6, bot7) | opens 200, answers every bid 1.5 x up to 65,000 (55,000; 38,457); second outpost up to 50% of what is left | flat 0.515-0.53 R, 0.805 R in the last 10% |
| Whale | α (κ, β) | rival_p_alpha (kappa, beta) | prime two-zone lots: opens 4.5-5% of cash, answers 1.45-1.55 x up to 85% of cash (κ 77%, β 65%); second outpost in the last 20% of lots | 0.467 R rising to the optimum; contracts cancelled one tick before the end |
| Escalator | Nutmeg, Clove (Anise) | rival_p_nutmeg (anise) | opens 50, answers 1.22-1.36 x until 2.5 s on 230+ customer two-zone lots, up to 50% of cash; Anise adds 75,422 at 0.34 s | 0.50 R rising to 0.567 R |
| Per-customer quote | Sumac, Bot 8; αZ; Byte M3 Pro | rival_p_sumac; rival_p_alphaz; rival_p_byte | one bid of 220-315 per expected customer (Byte at 0.30 s, αZ at 1.96 s, Sumac at 1-2 s) | 0.48-0.53 R rising to 0.62-0.66 R |
| Small sniper | λ, Cardamom, Bot 1 | rival_p_lambda | standing bid + 1 at 0.97 s, then 1.1-1.4 x at 0.45 and 0.23 s, up to 180 per customer | 0.45 R mid-game, after a 0.70 R start |
| Unseen sniper | Stefan 1/2/3 | rival_p_stefan | 74-82% of cash at 0.06 s on a 250+ customer two-zone lot; second outpost 60-78% of what is left | 0.47 R rising to 0.63 R |
| Unseen sniper | Erikobot-1/2 | rival_p_erikobot | 2 at 0.75 s, then 3-30% over the standing bid at 0.17 s, up to 75% of cash | 0.44 R until tick 200, then up to 0.63 R |
| Unseen sniper | Octabot, Octabot 3/4 | rival_p_octabot (octabot_g7) | 18-46% of cash at 0.72 s, then 45-48% at 0.12 s (90-93% in game 7) | flat 0.583 R, 0.65 R at the end |
| Mixed | Echipa 13 (game 17) | rival_p_echipa | opens 50 on quiet lots; 1.26 x ladder on two-zone lots up to 72% of cash, 26% over at 0.46 s | 0.45-0.50 R, 0.63 R late |
| Mixed | Echipa 14 | rival_p_echipa14 | opens 50; 10-25% over on single-zone lots at 0.2 s, up to 6% of cash | as Echipa 13 |
| Mixed | Sniper (games 17, 20) | rival_p_sniper | opens 32% of cash on a 200+ customer two-zone lot, 1.1-1.2 x until 8.8 s, 15-50% over at 0.4 s, up to 57% of cash | 0.47 R, 0.62 R late |
| Mixed | Wildcard1/2 | rival_p_wildcard | one bid on about one lot in three at 0.3-0.6 s: 36-89% of cash, then 10-50% | 0.50 R rising to 0.645 R |
| Mixed | Moto1 (game 7) | rival_p_moto | 800 over the standing bid at 2.5 s, up to 51% of cash | 0.60-0.66 R |
| Absent | Stefan 1-3 (game 17), Sniper and Echipa 14 (game 12) | rival_p_absent | never bids | never trades |

Left to the replay tool's fillers, because their seats are weak or their recorded behaviour was not worth a
replica: Q Jumper and Rival Leader in every game, Sniper and Echipa 13/14 in game 7, Echipa 13 in game 12, and
Echipa 13 in games 13 and 20 (mapped to `parallel_fallback`, which fits better than `rival_p_echipa` there).

### Fit

Recorded score against the simulated mean over 3 seeds, with the recorded lot order and the full pool (the
Winners replicas included). Of the 26 seats that recorded 1.5M or more, 17 land within ±15%.

| game | seat | replica | recorded | simulated | Δ |
|---|---|---|---|---|---|
| 17 | α | rival_p_alpha | 2,518,464 | 2,091,439 | -17% |
| 17 | ω | rival_p_omega | 2,176,650 | 2,239,572 | +3% |
| 17 | Echipa 13 | rival_p_echipa | 2,283,991 | 2,280,436 | -0% |
| 17 | Erikobot-2 | rival_p_erikobot | 2,125,730 | 1,953,792 | -8% |
| 17 | Sniper | rival_p_sniper | 1,999,980 | 2,044,218 | +2% |
| 17 | λ | rival_p_lambda | 1,865,354 | 1,224,329 | -34% |
| 17 | Wildcard2 | rival_p_wildcard | 1,857,962 | 1,272,773 | -31% |
| 17 | Wildcard1 | rival_p_wildcard | 1,840,022 | 1,675,718 | -9% |
| 17 | Echipa 14 | rival_p_echipa14 | 1,714,927 | 1,722,954 | +0% |
| 17 | π | rival_p_pi | 1,629,039 | 2,056,188 | +26% |
| 17 | Byte M3 Pro | rival_p_byte | 1,131,196 | 952,866 | -16% |
| 17 | γ | rival_p_gamma | 1,048,945 | 1,501,385 | +43% |
| 17 | Erikobot-1 | rival_p_erikobot | 818,543 | 1,949,889 | +138% |
| 17 | Stefan 1-3 | rival_p_absent | 100,000 | 100,000 | +0% |
| 20 | αZ | rival_p_alphaz | 1,784,134 | 1,794,973 | +1% |
| 20 | Stefan 1 | rival_p_stefan | 1,714,802 | 1,696,031 | -1% |
| 20 | β | rival_p_beta | 1,704,884 | 1,455,567 | -15% |
| 20 | π | rival_p_pi | 1,693,121 | 1,942,294 | +15% |
| 20 | Erikobot-1 | rival_p_erikobot | 1,527,236 | 1,070,984 | -30% |
| 20 | Sniper | rival_p_sniper | 1,496,924 | 1,495,031 | -0% |
| 20 | Erikobot-2 | rival_p_erikobot | 1,425,374 | 1,660,671 | +17% |
| 20 | Stefan 3 | rival_p_stefan | 1,424,105 | 1,817,265 | +28% |
| 20 | λ | rival_p_lambda | 1,330,869 | 1,142,041 | -14% |
| 20 | Echipa 14 | rival_p_echipa14 | 1,283,214 | 1,196,380 | -7% |
| 20 | Wildcard2 | rival_p_wildcard | 1,245,834 | 1,124,266 | -10% |
| 20 | Stefan 2 | rival_p_stefan | 1,228,221 | 969,963 | -21% |
| 20 | γ | rival_p_gamma | 1,076,641 | 1,123,697 | +4% |
| 20 | φ | rival_p_phi | 952,808 | 1,112,403 | +17% |
| 20 | κ | rival_p_kappa | 631,434 | 901,282 | +43% |
| 20 | Echipa 13 | parallel_fallback | 593,084 | 962,648 | +62% |
| 13 | Stefan 1 | rival_p_stefan | 1,529,364 | 1,481,144 | -3% |
| 13 | Bot 2 | rival_p_gamma | 1,401,414 | 1,356,268 | -3% |
| 13 | Stefan 2 | rival_p_stefan | 1,395,370 | 1,457,208 | +4% |
| 13 | Erikobot-2 | rival_p_erikobot | 1,358,551 | 1,793,013 | +32% |
| 13 | Bot 1 | rival_p_lambda | 1,229,364 | 1,325,709 | +8% |
| 13 | Echipa 14 | rival_p_echipa14 | 1,097,828 | 1,341,098 | +22% |
| 13 | Byte M3 Pro | rival_p_byte | 1,024,010 | 1,020,803 | -0% |
| 13 | Bot 5 | rival_p_phi | 1,006,007 | 1,467,023 | +46% |
| 13 | Byte M3 Pro 2 | rival_p_byte | 1,001,544 | 1,212,917 | +21% |
| 13 | Bot 4 | rival_p_omega | 967,758 | 1,045,183 | +8% |
| 13 | Bot 8 | rival_p_sumac | 960,007 | 1,375,888 | +43% |
| 13 | Erikobot-1 | rival_p_erikobot | 827,359 | 1,721,801 | +108% |
| 13 | Echipa 13 | parallel_fallback | 826,159 | 435,291 | -47% |
| 13 | Bot 3 | rival_p_pi | 773,512 | 1,498,118 | +94% |
| 13 | Bot 6 | rival_p_bot6 | 72,262 | 990,434 | +1271% |
| 13 | Bot 7 | rival_p_bot7 | 19,463 | 83,601 | +330% |
| 7 | Nutmeg House | rival_p_nutmeg | 2,530,504 | 2,330,436 | -8% |
| 7 | Clove House | rival_p_nutmeg | 2,201,259 | 2,002,340 | -9% |
| 7 | Stefan 1 | rival_p_stefan | 1,997,842 | 2,227,585 | +11% |
| 7 | Byte M3 Pro | rival_p_byte | 1,743,864 | 1,617,188 | -7% |
| 7 | Sumac House | rival_p_sumac | 1,707,251 | 2,034,868 | +19% |
| 7 | Fennel House | rival_p_gamma | 1,576,010 | 1,250,182 | -21% |
| 7 | Anise House | rival_p_anise | 1,408,158 | 2,094,731 | +49% |
| 7 | Octabot | rival_p_octabot_g7 | 1,374,081 | 1,787,771 | +30% |
| 7 | Moto1 | rival_p_moto | 1,299,779 | 2,223,145 | +71% |
| 7 | Cardamom House | rival_p_lambda | 1,296,789 | 1,438,683 | +11% |
| 7 | Mace House | rival_p_pi | 973,488 | 2,287,983 | +135% |
| 7 | Stefan 2 | rival_p_stefan | 743,536 | 1,781,612 | +140% |
| 12 | Stefan 1 | rival_p_stefan | 1,950,846 | 2,106,479 | +8% |
| 12 | Byte M3 Pro | rival_p_byte | 1,839,688 | 1,706,706 | -7% |
| 12 | Octabot 4 | rival_p_octabot | 1,683,295 | 2,574,124 | +53% |
| 12 | Octabot 3 | rival_p_octabot | 1,644,139 | 2,417,469 | +47% |
| 12 | Stefan 2 | rival_p_stefan | 1,429,089 | 1,664,105 | +16% |
| 12 | Byte M3 Pro 2 | rival_p_byte | 1,062,186 | 1,634,539 | +54% |
| 12 | Sniper | rival_p_absent | 115,111 | 100,000 | -13% |
| 12 | Echipa 14 | rival_p_absent | 24,280 | 100,000 | +312% |

Where the fit is loose:

- The weak seats that won only one outpost or bought late (Erikobot-1 in games 13 and 17, Bot 3, Bot 6, Mace,
  Stefan 2 in game 7) win a second outpost in the simulator. This is because the simulator's fillers bid less
  than the recorded field. Those replicas are stronger than the real seats, which errs on the safe side for our bot.
- Octabot and Byte M3 Pro 2 in game 12 are about 50% too strong. Their outposts are cheap and their flat price
  earns a high rating against the fillers. Lowering the snipe did not change the score.
- λ and Wildcard2 in game 17 are about 30% too weak. Their recorded cheap lots (147 and 519)
  are not repeated in the simulator.

### What threatens our bot

1. **Unseen last-moment snipes.** Stefan bids 74-82% of its cash at 0.06 s and Erikobot bids 3-30% over at 0.17 s.
   Octabot bids at 0.12 s. A standing bid that looks safe at the last snapshot is not safe, so our big-lot bid
   has to be the price we are willing to pay, not "high + a little".
2. **Fixed big bids and whale caps on the prime lot.** Several seats hold fixed bids: 70,000 at 0.33 s, 75,422
   at 0.34 s and 76,000 at 1.47 s. The whales answer every bid up to 77-85% of their cash. Two or three of these
   in one game put the best two-zone lot at 70-90k.
3. **Escalators.** Nutmeg and Clove lift two-zone lots to about 50k by 2.5 s before close. Bidding early on
   those lots only feeds them.
4. **Cheap early single-zone lots.** The small snipers (λ, Cardamom, Bot 1) take them for a few hundred. λ won
   lots for 147 and 519 and still scored 1.87M.
5. **Opportunity.** Many late lots go uncontested and are won for 50, 740, 785 or 2,880. A cheap second outpost
   late in the auction is often free.

## Steroizi replayed in the practice games (6 Dec 07:50)

Steroizi took the 10th-placed seat of each game (`tools/practice_replay.py --replace "<seat>=team_petru5-steroizi" --seeds 10`, recorded lot order, full replica pool). 50 matches:

| Game | Seat taken | Seat's real rank | Steroizi first | Steroizi top 3 | Worst rank | Auction spend |
|---|---|---|---|---|---|---|
| 7 | Anise House | 10 | 10/10 | 10/10 | 1 | 94k |
| 12 | Octabot 3 | 10 | 9/10 | 10/10 | 2 | 93k |
| 13 | Echipa 14 | 10 | 6/10 | 10/10 | 2 | 98k |
| 17 | Wildcard2 | 10 | 4/10 | 9/10 | 4 | 98k |
| 20 | Stefan 3 | 10 | 10/10 | 10/10 | 1 | 87k |

Top 3 in 49 of 50, first in 39. Read with care: many replicas score below their real result (Diana 2 in game 17 by 0.8M, Diana 2 in game 12 by 0.8M), so this is the plain field. Game 17, the strongest recorded field, is where Steroizi is weakest. The decision field is `practice_hard` (stronger variants of every family).
