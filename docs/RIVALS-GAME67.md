# Practice game 67 (6 Dec 07:33, "practice fixed", map Sunday40, 19 seats, 40 lots, 500 ticks)

Source: the organisers' recording `20261206-073345-game67-practice-fixed` (bid trail, contracts, price changes,
per-tick store and team rows, server log). Same map as practice games 7 and 12 (`sim/field/trial_maps/practice_g12.json`)
with a new lot order. Cheapest drills list at 18 (two of them), the choke price R is 61.7, the one-outpost optimum about 40.
Our live bot (`team_petru5-steroizi-renew-rating`) did not play in this game. Scores are final net worth.

## Our three seats

| Seat | Rank | Net worth | Policy | Confidence |
| --- | ---: | ---: | --- | --- |
| ph0en1x | 14 | 1,169,795 | `team_vlad` via `./trial.sh one` (default lobby name and default single bot) | high |
| ph0en1x 2 | 18 | 117,977 | `probe:Ladder` (`config/trial/probe_ladder.toml`) | high |
| ph0en1x 3 | 19 | 98,810 | `probe:Anchor` (`config/trial/probe_anchor.toml`) | high |

How they were identified:
- **ph0en1x.** Its bids were 72,000 and 14,000. That is exactly Vlad's spendable cash, `100,000 - 2 x 14,000` reserve, and
  then `28,000 - 14,000`. Each was one sealed bid 0.25-0.28 s before the close. Contracts had 1-9 units at 20 (list 18 + 2),
  ran 30 ticks and were not cancelled before their end. The price search was 62 -> 34-36 -> 41.
- **ph0en1x 2.** It answered only lots that someone else led, with `int(high x 1.15)` every time: 50->57, 389->447,
  1,500->1,724, 2,400->2,760, 3,400->3,909. It stopped at its 3-7% cap. Selling was the decoy's: a price of 25
  (`int(18 x 1.4)`), and 2 contracts of 8 units for 15 ticks.
- **ph0en1x 3.** It placed one early bid per lot, 0.1-0.3 s after the lot opened, at 20-34% of its cash. These were mostly on
  two-zone lots: 26,037, 33,573, 26,395, 31,978, 19,042 and 15,398, plus 26,419 on one single. It never raised, and it
  sold like the decoy.

## Profiles of our seats

| | ph0en1x (Vlad) | ph0en1x 2 (Ladder) | ph0en1x 3 (Anchor) |
| --- | --- | --- | --- |
| Lots bid / bids | 2 / 2 | 18 / 21 | 7 / 7 |
| Won (customers per outpost, price) | lot 1 single 126 @ 72,000; lot 2 single 106 @ 14,000 | lot 4 single 113 @ 3,909 | lot 19 single 93 @ 26,419; lot 26 two-zone 200 @ 15,398 (uncontested) |
| Auction spend | 86,000 (232 customers) | 3,909 | 41,817 |
| Units sold, average price | 83,371 @ 35.5 | 6,640 @ 25 | 13,304 @ 25 |
| Fill (sold / demanded) | 1.00, 13 stock-out ticks (ticks 2-40) | 0.43, 496 stock-out ticks | 0.28, 984 stock-out outpost-ticks |
| Final rating | 3.98 / 4.10 | 1.01 | 0.50 / 0.83 |
| Supply cost per unit (qty x duration weighted) | 20.91, the highest in the game | 18.00 | 18.00 |
| Contracts | 612, 7 cancelled, the rest ran to the end | 68 | 138 |
| Rejections seen in the server log (sampled) | none | 1 BID_TOO_LOW, 1 cooldown 429 | none |

Net worth at selected ticks (k):

| Seat | 1 | 20 | 50 | 100 | 200 | 300 | 400 | 500 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ph0en1x | 11 | 31 | 88 | 211 | 442 | 665 | 900 | 1,169 |
| ph0en1x 2 | 96 | 96 | 93 | 95 | 102 | 111 | 114 | 117 |
| ph0en1x 3 | 58 | 59 | 51 | 56 | 70 | 84 | 88 | 98 |
| αζ (winner) | 3 | 66 | 167 | 352 | 786 | 1,282 | 1,902 | 2,708 |

- **Vlad overpaid by about 65k on lot 1.** It bid 72,000 on a 126-customer single. Two lots later, Durlea-1 bought a lot
  of the same size for 6,378. The cause is in `team_vlad.lot_value`: unseen lots with no known zones count as worth 1.0.
  So on lot 1 every lot is a "best lot", the quality factor hits its 2.5 cap, and the ceiling becomes all spendable cash.
  This is because `/game/map` had no geometry in this game (see the first takeaway).
- **Vlad's second outpost sat idle until tick 31-36.** It started trading with 14k. Its first contract for outpost 30 was
  signed at tick 31, and that outpost showed the placeholder price 62 with an empty shelf until about tick 40. Vlad was
  13th at tick 50 and never recovered.
- **Vlad's price of 34-36 kept its rating at 2.9 until tick 200.** The top four sold at 28-31 and were at 3.7-4.0 by
  then. Its shelf use was fine: about 3-4 ticks of demand in stock and no empty shelf after tick 40.
- **The probes did their job and cost nothing that matters.** Their decoy selling (16 units a tick against demand of
  80-355) took the rating to 0.5-1.0 by tick 100. That shows how harshly stock-outs are punished.

## Top 5

| # | Seat | Net worth | Outposts (customers, price, bid time) | Spend | Units @ avg price | Selling |
| ---: | --- | ---: | --- | ---: | --- | --- |
| 1 | αζ | 2,708,267 | two-zone 283 @ 95,013 (-0.64 s, one bid over 87,451); single 118 @ 836 | 95,849 | 241,276 @ 31.7 | 28-29 until tick 250, 31 at 300, 35 at 400, 40 at 500; both ratings 5.0 by tick 400; 616 of 640 contracts renewed at end - 1 |
| 2 | g5 | 2,385,803 | single 126 @ 5,585; two-zone 224 @ 91,103 (-0.45 s) | 96,688 | 185,030 @ 33.8 | 31-33 then 40; ratings 4.9-5.0; renews |
| 3 | Byte M3 Pro 5 | 2,128,462 | single 107 @ 18,650 (-0.50 s); two-zone 233 @ 45,210 (-0.05 s snipe) | 63,860 | 134,351 @ 35.2 | opened at 124, sold 40-49 with 54 stock-out ticks until tick 55, then 27-33 up to 40 |
| 4 | Durlea-1 | 2,090,225 | single 126 @ 6,378 (lot 3); two-zone 270 @ 26,311 (lot 39 of 40, one bid) | 32,689 | 163,299 @ 32.4 | 28-31 then 40, ratings 5.0, fill 1.00, renews |
| 5 | Byte M3 Pro | 1,889,062 | single 127 @ 27,832; two-zone 244 @ 66,175 (-0.055 s) | 94,007 | 143,276 @ 33.9 | 30 then 40; one rating stuck at 3.6 |

- **What wins is volume from a large two-zone outpost at a low early price.** αζ paid the most in the game for its big lot
  and still won by 0.32M. It did this with 241k units at 28-29 and rating 5. The same pattern as the Diana seats in
  games 12-20 (`docs/RIVALS-PRACTICE.md`), and it is what renew-rating does.
- **Value for money.** Durlea-1 (4th) spent 32.7k. It took a late two-zone lot, lot 39, with one bid while most rivals
  were full. g4 (9th, 1.60M) spent 4.8k on two singles.
- **What loses.**
  - The Byte family (five seats) bid against itself: 52,956, 52,958 and 52,965 on lot 36, and 41,049 -> 59,314 -> 66,175
    within 4 ms on lot 40. Byte M3 Pro 2 paid 92,749 for a 120-customer single and finished 17th.
  - Durlea-2's escalator lost four two-zone lots, ended with one outpost and finished 11th.
- **Ladder probe: how rivals answer.** g4, g5, Durlea-2, αζ and Echipa 13/14 answer a raise with "high + their own
  opening bid" (1,500 -> 3,224; 2,598 -> 5,585; 389 -> 836) within 0.2-0.5 s. Diana, Stefan and Erikobot never answer
  early.
- **Anchor probe: how rivals answer.**
  - Some answered at once: Rival Leader 1.21 x within 0.02 s, and g5 1.5 x.
  - Late bidders went over it at the end: Durlea-1 1.4-1.7 x at -0.57 s, Erikobot 1.4 x at -0.44 s, Echipa 13/14 at
    -1.45 s and again at -0.28 s.
  - Fixed bidders ignored it: Diana 86,293 at -1.47 s, Stefan 63,091-90,000 at -0.47 s.

## Takeaways for today

1. **Risk 1, the biggest: the live bot probably plays this server without the map.** The recording's `/game/map` is
   `{"mapId": 1, "data": null}`, while `/game/state` zones carry `storeIds`. Vlad's 72k bid on lot 1 is the
   player-side proof.
   - `bot/view.py` `map_for_policy` uses `storeIds` only when `data` is not null, and `ZONE` drops `storeIds`. So
     renew-rating gets `map.data = None` and runs its untuned map-less valuation (`if not v["map"]["data"]` in
     `_open`/`_allocate`).
   - Every simulator and field-study run gave it the geometry. `docs/STRATEGY.md` measured the map as worth about 1.7M
     a game (4.65M against 2.9M).
   - **Fix before the contest:** when `data` is null and every zone has `storeIds`, build
     `data = {"stores": [{name, shelfCapacity, zones}], "zones": [{name, population}]}` from `/game/state`. Add a
     `bot/test_live.py` case where `/game/map` has null data, and run `bot.test_live`.
2. **Risk 2: late answers are common.** On 12 of 32 sold lots, a bid placed in the last 0.6 s was overtaken later: by
   Stefan at -0.47 s, Erikobot at -0.44 s, g5 at -0.45 s, Echipa 13/14 at -0.28 to -0.31 s, and the Byte seats down to -0.05 s (the server accepted
   them).
   - Our final bid usually lands 220-480 ms before the close, so the late bidders can still answer it.
   - Keep the one-shot bid at full value (no small steps the room can read). Prefer the 220 ms timer when the measured
     round trip allows it, which is consistent with plan 23 on the strongest mix.
3. **No pricing or supply change.** The top four sold at 28-31 until ticks 200-300, reached rating 5, ramped to 40, kept
   fill at 1.00 and renewed 89-96% of contracts at end - 1. That is the renew-rating design.
   - Vlad (34-36, no renews, +2 tips, 20.9 a unit) shows the cost of the opposite.
4. **Do not overpay for a single, and keep cash to stock both outposts.** 11 of 18 singles cleared under 6,400 in this room. The
   two 72-93k singles finished 14th and 17th. An outpost with no stock for the first 30+ ticks cost Vlad its start.
5. **Opportunity: grab free lots late.** 8 of 40 lots got no bid at all, while 9-18 seats still had a free slot. These
   include a 149-customer single at lot 15 and three singles at lots 29-33. Six seats ended with one outpost.
   - Late two-zone lots also went cheap: 15,398 (lot 26, one bidder) and 26,311 (lot 39).
   - Check that renew-rating bids on an unbid lot when it still has a slot and few lots remain. This matters most once
     item 1 is fixed, because without the map it cannot see which lots are still to come.
6. **For the next practice games:** run the probes under names that do not share our live team's brand. Also put a
   seat on renew-rating with the map fix (decoy selling is not needed for that), so a real live-bot game is on record.
