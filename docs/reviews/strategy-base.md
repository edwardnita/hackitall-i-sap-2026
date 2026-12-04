# Strategy base

What the matches already played say, before any new match. Written 2026-12-04 at 22:22 from the second atlas as it was on disk: 105,683 search matches, 71,962 auction-only runs, 16,210 final matches and 2,295 invasion matches from three machines (server, `…8zkx`, `…659g`), none crashed. No match was played for this page and no bot code was written. This is the base for the Strategy section of `docs/STRATEGY.md`, not the section itself.

The reading below is written by hand. The tables under the marker line are rewritten by `python3 tools/strategy_base.py` (about 40 seconds, no AI, no game server) and can be refreshed when more rows arrive; the reading then has to be checked against them.

How to read the numbers: every effect is "value ± two standard errors (matches)". Score = net worth over the best rival, cut at 2, minus 1 without an outpost. Net worth effects are against the v2 house policy on the same case. Tags: **sure** = four standard errors and the same on the largest machine and on the rest, or a direct test that clear; **likely** = 2.5 standard errors and no contradiction; **weak** = a signal that could still be chance; **flat** = proven to be no larger than about 0.03 of score either way.

## The short version

1. The search stopped improving early. Genomes carried into a new generation, measured on cases they were not chosen on, sit at about +12% net worth over v2 from generation 9 on: +12.4% ± 1.0 (5,312) in generations 9 to 24 and +12.5% ± 0.7 (12,143) in generation 145 and later. **Sure.** More matches of the same kind will not move this.
2. Most of that gain was already known before the search. v2 with only three changes (pickier second outpost, twin discount, ladder) earns +8.5% ± 3.0 net worth over v2 (376 matches, direct test, **sure** for net worth), and the hand-written edge policies finish level with the evolved finalists in the final stage (−0.008 ± 0.021 of score against the consensus, 772 cases). The 22 other values the search changed add about 4 points together and no single one of them is proven.
3. The gain is better sites, not more outposts and not cheaper buying. The best group ends with two outposts as often as v2 (99% against 98%), spends 3,716 credits less at auction and serves 59.8 more customers at its sites (11,220 matches). **Sure.**
4. Only four things are proven to matter, all as fixed settings: take two outposts (one instead of two: −41.3% ± 1.2 net worth, 5,386, **sure**), never bid early (−12.1% ± 1.4, 6,682, **sure**), no short contracts (duration goal 8: −7.0% ± 1.6, 6,788, **sure**), do not sell in a single chunk (−2.7% ± 1.1, 9,366, **likely**). Nothing supports an if-rule on any switch: 6 weak candidates came out of 2,882 comparisons where about 4 are expected by chance.
5. The bid cap between 60,000 and 100,000 changes almost nothing in the fields tested. Consensus without its cap against the consensus: −0.003 ± 0.006 of score on 772 final cases (**flat, sure**). On the same auction a cap at 75,000 changes nothing in 94% of 323 sweeps and saves 916 credits on average. The one place it bites is a table of 19 bidders with higher caps: no outpost in 6% of 64 matches with the cap, 0% of 64 without (**weak**).
6. Tables full of copies are the weak spot and the least measured one. Among 19 copies of a strong strategy that bids before the last moment, the newcomer usually ends with one outpost (44% to 95% of about 64 matches per pair, 15 of 18 pairs over 75%). Among 19 copies that all bid at the last moment, lots sell for the opening bid (median auction spend 5 to 14 credits) and a 2-credit difference in opening bid decides everything: opening bid 5 among opening bid 7 ends with no outpost in 94% of 64 matches, the reverse ends with two in 95% of 64. **Likely** as a mechanism, measured on six strategies only.

## Does each switch matter, by how much, and is it a fixed setting or an if-rule

Method: every genome is paired with v2 on the same case; one regression over all switches gives each value its own effect; the reference is the value the search used most. A genome with the search's value in every switch is predicted +12.3% ± 1.8 net worth and +0.067 ± 0.018 of score over v2 (97,711 matches). The table "Every switch" shares that gain out among the switches.

- **Proven and large.** `outposts` 2 against 1 (see above, sure). `bid_timing` early against last-moment: −0.084 ± 0.014 of score (6,682, sure); worst against hostile fields (−0.170) and copies (−0.162). `duration_goal` 8 against 64: −0.044 ± 0.015 (6,788, sure).
- **Likely, small.** `chunk_count` 1 against 4: −0.021 ± 0.015 (9,366). `duration_goal` 32 against 64: −0.009 ± 0.006 on 772 final cases, flat in the search (−0.001 ± 0.011, 37,181). `opening_duration` 8 or 12 against 3: about −2.2% ± 1.1 net worth (7,916, weak).
- **Carries the gain, but not provable switch by switch.** `second_quantile` back to v2's 0.75: −5.6% ± 5.0 net worth (592 matches only, because the search left that value at once; weak). `twin_discount` back to 0: −2.5% ± 5.0 (13,180, weak). `cash_reserve` back to exactly 0: −2.2% ± 2.4 (3,456, weak). `qualify_lots_per_seeker` back to 1.25: −1.8% ± 2.4 (8,768, weak). Together with the direct test of the three changes (+8.5% ± 3.0, 376) the reading is: being pickier about the second outpost and waiting for a twin site is the real gain (**likely**), the rest is noise-sized.
- **Flat: either value will do.** `bid_timing` last-moment against v2's timing (−0.005 ± 0.010, 34,643; final +0.003 ± 0.006, 772). `ladder` (−0.001 ± 0.009, 45,287; final −0.001 ± 0.010, 772). `opening_bid` 1 to 10 against 10 to 100 (−0.007 ± 0.017, 12,316). `opening_duration` 3 against 5. `chunk_count` 3 against 4. `end_stop` 0 to 8. `horizon_prior` 50, 300 or 500. `price_mult` between 0.96 and 1.04. `cap2` 60,000 and up.
- **No proven difference from v2 inside the tested range** (keep v2's value): `site_quantile`, `second_value_fraction`, `reserve_factor`, `buffer_ticks`, `flow_deadband`, `scarce_fraction`, `build_discount`, `build_horizon`, `harvest_ticks`, `dump_ratio`, `rating_value_ticks`.
- **Cannot be read one by one.** The lowest range of eleven switches was only ever tried together, by 679 throw-in genomes: as a whole −35.5% ± 1.0 net worth (7,024). That says "everything low at once is bad" and nothing about any one of them; their lines are tagged "tied". A second block of 185 genomes (first-outpost cap 30,000 to 60,000, opening bid 100 to 1,000, and two more) earns +9.4% ± 1.0 net worth over v2 but only +0.014 ± 0.010 of score (6,184): a third family that is good but not better.

Fixed setting or if-rule: fixed, for every switch. The situations tested were field type, map settings known or varied, map type, the pressure set and the pressure actually met, round length, what we were told about the length, lot seconds, longest contract, starting cash and supply. The six weak candidates are listed in the table "Where another value wins"; the two worth a targeted look are `twin_discount` off when rivals undercut hard (+0.173 ± 0.114, 975) and against copies (v2's value +0.054 in mirror fields; the three-change genome is −4.4% ± 7.5 against v2 there, 57 matches). **Weak.**

## The auction

- **How many outposts we end with** (Sunday shape, best group, 10,193 matches): none 0%, one 1%, two 99%. In mirror fields (3 to 7 strong copies): 0% / 20% / 80% (255), v2 on the same kind of case 0% / 18% / 82% (165). With starting cash 50,000: best group 0% / 0% / 100% (616), v2 0% / 5% / 95% (105). **Sure** outside mirror; mirror is thin.
- **The second outpost** roughly doubles net worth: same case, two against one, ×2.05 at the median and ×1.50 in the lower quarter (561 cases), for 41,664 more credits at auction; in mirror ×1.88 (352). **Likely** as a size (who got two is not random), **sure** as a direction (switch `outposts`).
- **Where the outposts are matters more than what they cost.** Best group against v2: +59.8 customers at its sites, −3,716 credits spent (11,220). When v2 gets one and the best group two: +52.7% ± 16.1 (33 matches); the reverse: −22.7% ± 10.9 (32). **Sure** for the first sentence, weak for the two small groups.
- **Bid cap.** Under 60,000 it costs: on the same auction a first-outpost cap at 30,000 keeps the same sites in only 71% of 323 sweeps (41% of 44 in mirror). Between 60,000 and 100,000 it is inert: 75,000 changes nothing in 94% (first outpost) and 96% (second) of 323 sweeps, never loses an outpost in the 44 mirror sweeps, and saves 916 and 422 credits on average. In hot auctions (lots over 30,000 on average, 42 sweeps) a 60,000 cap keeps the sites in 93% and saves 10,045 credits; at 75,000 it keeps 98% and saves 4,089. In the search, mirror fields show more one-outpost endings for the 70,000 to 80,000 cap (30% of 7,750) than without a cap (18% of 1,245), but those genomes differ in other switches too, their score against v2 is not worse (+0.010 ± 0.009), and the auction-only runs do not reproduce it. **Likely**: the cap is not what costs outposts in mirror fields. **Weak**: against 19 higher bidders it costs the outpost in 6% of 64.
- **What the bot pays.** With open caps the leader pays its own valuation at the last moment. In hindsight a cap just high enough would have saved 7,478 credits at the median on the first outpost and 18,014 on the second (323 sweeps each) with the same sites. That is money left on the table by bidding the full valuation instead of just over the standing bid; it is about 1% of a typical net worth. **Likely**; hindsight, so an upper bound.
- **Opening bid and timing.** Flat in ordinary fields (see above). In sniper-only tables the opening bid is the price and the tie-break (short version, point 6).
- **What the auction-only runs add:** the cap tables above. They cannot say anything about net worth, and all 646 sweeps use the search leader's bot.

## Contracts and selling

- **Duration.** Long contracts, in every round length and whatever we know about the length: goal 8 costs −0.049 (300 or 400 ticks), −0.040 (500), −0.038 (600 or 700), −0.036 when the length is not told and −0.038 when we were told 500 and it was false (6,788 matches in all, **sure**). 64 against 32: likely slightly better, at most 0.01.
- **Chunking.** One chunk is worse (**likely**); 2, 3 and 4 are within 0.01 of each other.
- **Horizon settings against an unknown round length.** The assumed length (50, 300, 500) makes no measurable difference: −0.004 ± 0.010 (35,762) and −0.008 ± 0.011 (23,552), and no column of the table by round length or by what we were told stands out. **Flat, sure.** Being told 500 falsely is over-represented among the worst matches (×1.5, 154 of 2,095), so a wrong announcement hurts, but no tested switch repairs it. **Weak.**
- **Stopping at the end.** Stopping orders in the last 0 to 8 ticks: flat. Stopping 20 to 40 ticks early: −7.5% ± 6.3 (428, **weak**).
- **Selling price.** Between 0.96 and 1.04 of v2's price: flat. Undercutting by 4 to 10% sits in the tied block and cannot be judged alone.

## Where the best group still loses

The worst 5% of the best group's matches (561 of 11,220, score 0.49 or lower, mean rank 9.1). In 93% of them it had two outposts, so these are not auction failures. In 75% v2 is also in its own bottom range (the case is hard for everyone); in 28% v2 is clearly better. Over-represented: longest contract capped at 20 to 30% of the round ×3.4 (167 of 993), starting cash 200,000 ×2.9 (89 of 608) and 50,000 ×2.6 (86 of 650), mirror fields ×2.9 (40 of 279), varied map settings ×2.8 (397 of 2,787), tiny shelves ×2.5 (110 of 885), hot auctions ×2.0 (127 of 1,262). Never: weak fields (0 of 1,738). **Likely**: the losses are unusual settings and copies, not ordinary Sunday cases.

## The final stage and the invasion rows, early

Marked early: 772 cases per strategy at 22:22, the stage runs until Saturday morning. The final plays pressure, blind, weak and hostile fields only (386 / 129 / 129 / 128 cases); it has no mirror and no mixed field, so it cannot settle anything about copies.

- All twelve evolved genomes are +0.053 to +0.091 over v2 (each ± 0.020 to 0.024). Paired with the consensus on the same cases: proven 5 +0.011 ± 0.020, proven 7 +0.003 ± 0.012, proven 1 −0.002 ± 0.013 (not separable); the four genomes with caps near 95,000 are −0.019 to −0.027, each ± 0.016 to 0.020 (**likely** a little worse, together). The fixed edge policies are −0.008 to −0.009 ± 0.022 (level). `rival_best` −0.041 ± 0.029. The three blind bots are −0.90 to −1.23 (**sure**).
- One-switch tests on the consensus (772 cases each): no cap −0.003 ± 0.006, ladder off −0.001 ± 0.010, v2 bid timing +0.003 ± 0.006, duration goal 32 −0.009 ± 0.006.
- Invasion, 64 matches per pair (**weak** as sizes): see the short version, point 6. One more line: the consensus among 19 copies of the high-cap genome pays exactly its cap (74,692) for one outpost in 91% and gets none in 6%; without the cap it pays 96,369 and always gets one. Net worth ratio to the best of the 19 is the same (0.30 against 0.28).

## What these matches cannot say

- **Copies and near-copies of us.** The best group has 279 mirror matches, the final has none, the invasion has 64 per pair on six strategies. This is the largest gap, and it is where the cap, the opening bid and the twin discount could turn into real rules.
- **Rivals that are not in the pool.** Every rival is one of our own bots, a blind-written bot or a scripted pressure bot. Nothing here covers teams that change behaviour during a round, bid by hand, coordinate, or all hold the full map.
- **Pressure never met.** Of 64 combinations of auction, drill and price pressure, 12 were never met by anyone and only 21 were met 30 times or more by the best group. Free drill capacity under 30% was met in 158 of 11,220 of its matches, lots under 1,000 on average in 2.
- **The real server.** Timing of the last-moment bid under network delay, the order of equal bids and the tick clock are simulated, not measured. The last-moment bid is flat against v2's timing here; on a slow link it can only be worse.
- **Any single switch among the tied values**, and any value outside the ranges the search tried.
- **The first atlas** was not cross-checked: its rows are in another format and its tables date from the build.
- **Net worth from the auction-only runs**, and anything about a bot other than the search leader in them.

## Draft rules: situation → action

Each line points at its evidence in the tables below. "Fixed" means the same in every situation tested.

1. Always → aim for two outposts. *What the second outpost is worth; switch `outposts`.* Sure.
2. Always → never bid early in a lot; bid late. Last moment or v2's timing: no difference found. *Bid timing; Direct tests.* Sure.
3. After the first outpost → raise the bar for the second (top tenth of sites instead of top quarter) and bid less for a contested site when an equal one comes later. *Direct tests (three changes, 376); `second_quantile`, `twin_discount`.* Likely.
4. First outpost → no cap under 60,000, ever. *Auction-only runs, cap at 30,000.* Likely (one bot, 323 sweeps).
5. First outpost, cap between 60,000 and 100,000 → no effect in ordinary fields; leave it open unless the open decision below says otherwise. *Direct tests (no cap, 772); auction-only runs; invasion rows.* Flat, sure in the fields tested; weak against high bidders.
6. Contracts → long by default (goal 64, first contract short), in every round length, told or not. *Contracts table, `duration_goal`, `opening_duration`.* Sure for "not short", likely for 64 over 32.
7. Selling → split into 2 to 4 chunks, never one. *`chunk_count`.* Likely.
8. Round length unknown or announced → do not tune to a guessed length; no horizon setting helps. *`horizon_prior` by what we know of the length.* Flat, sure.
9. End of round → keep ordering until the last few ticks; do not stop 20 or more ticks early. *`end_stop`.* Weak.
10. Selling price → v2's price, no undercut tested as useful. *`price_mult`.* Flat between 0.96 and 1.04.
11. Ladder → off (simpler, same result). *`ladder`; Direct tests.* Flat, sure.
12. Everything else → v2's values. *Every switch, "no proven difference".*
13. Table full of copies → no rule yet. *Invasion rows; mirror rows.* Open.

## Open decisions for the owner

1. **Stop the search and spend the remaining machine time on targeted tests?** The search has been flat since about generation 9. What the data lacks is listed above: copies (mirror and invasion tables with cap, opening-bid and twin-discount variants), mixed fields for the finalists, and the six if-rule candidates.
2. **Which base for the bot:** v2 plus the three known changes (simple, +8.5% ± 3.0 proven directly) or the consensus genome (+14.4% ± 0.6 for the best group, 25 changed values of which most are unproven one by one).
3. **First-outpost cap:** open (never lose the outpost to a higher bidder, pay about 21,700 more in that case) or about 75,000 (saves about 900 credits on average, 6% risk of nothing against 19 high bidders, weak).
4. **Last-moment bid on a lot nobody has touched:** the token opening bid (cheap, but any rival sniping one credit higher takes the lot) or a real amount. Needs a targeted test before a rule.
5. **Bid the full valuation or just over the standing bid** at the last moment: 7,000 to 18,000 credits per outpost in hindsight, against the risk of being outbid in the same instant. Needs a targeted test.

<!-- Everything below this line is rewritten by tools/strategy_base.py. Write above it. -->

Tables written 2026-12-04 22:22 by `python3 tools/strategy_base.py`.

## What was read

machine | search matches | auction-only runs | final matches | invasion matches | crashed
---|---|---|---|---|---
server | 7,840 | 3,772 | 838 | 108 | 0
…8zkx | 80,137 | 55,967 | 15,372 | 2,187 | 0
…659g | 17,706 | 12,223 | 0 | 0 | 0
all | 105,683 | 71,962 | 16,210 | 2,295 | 0

Genomes with known switches: 3,359. Search matches paired with v2 on the same case: 97,711. Regression columns: 79 values of 27 switches. Score = net worth over the best rival (cut at 2), minus 1 without an outpost; "net worth" columns are the difference to v2's net worth on the same case, cut at ±100%.

## Has the search stopped improving?

Genomes kept from the generation before, measured on the new generation's cases (cases they were not chosen on), against v2 on the same case.

machine | generations | matches | score against v2 | net worth against v2
---|---|---|---|---
server | 1 to 8 | 832 | +0.003 ± 0.021 | +6.3% ± 2.5
server | 9 to 24 | 1,780 | +0.028 ± 0.018 | +12.6% ± 1.9
…8zkx | 1 to 8 | 856 | +0.056 ± 0.021 | +8.1% ± 2.3
…8zkx | 9 to 24 | 1,728 | +0.072 ± 0.016 | +14.9% ± 1.7
…8zkx | 25 to 72 | 5,400 | +0.064 ± 0.010 | +12.5% ± 1.0
…8zkx | 73 to 144 | 8,096 | +0.049 ± 0.008 | +11.9% ± 0.8
…8zkx | 145 and later | 12,143 | +0.073 ± 0.007 | +12.5% ± 0.7
…659g | 1 to 8 | 840 | +0.016 ± 0.018 | +4.8% ± 2.1
…659g | 9 to 24 | 1,804 | +0.047 ± 0.016 | +9.7% ± 1.5
…659g | 25 to 72 | 3,577 | +0.064 ± 0.011 | +11.9% ± 1.1
all | 1 to 8 | 2,528 | +0.025 ± 0.011 | +6.4% ± 1.3
all | 9 to 24 | 5,312 | +0.049 ± 0.010 | +12.4% ± 1.0
all | 25 to 72 | 8,977 | +0.064 ± 0.008 | +12.3% ± 0.7
all | 73 to 144 | 8,096 | +0.049 ± 0.008 | +11.9% ± 0.8
all | 145 and later | 12,143 | +0.073 ± 0.007 | +12.5% ± 0.7

## Every switch: the search's value against v2's

One regression over 97,711 paired search matches, plus v2's own 7,972 matches as exact zeros. The reference of each switch is the value the search used most ("search's value"). A genome with the search's value in every switch is predicted +0.067 ± 0.018 in score and +12.3% ± 1.8 in net worth above v2. "Going back to v2's value" is that switch's part of the gain: negative = v2's value is worse. Tags: sure = 4 standard errors and the same sign on the largest machine and on the rest; likely = 2.5 and no contradiction; weak = 1.5; flat = no effect larger than 0.03 either way; unclear = too wide to say; tied = the value was only tried together with other unusual values (see the blocks under the last table). Matches count genomes other than v2 itself.

switch | v2 value | search's value | going back to v2's value: score (matches; tag) | net worth | value to use | fixed or if-rule
---|---|---|---|---|---|---
outposts | 2 | 2 | same value | - | v2's value | fixed setting
site_quantile | 0.75 | 0.7 to 0.85 | same value | - | v2's value | fixed setting
second_quantile | 0.75 | 0.9 to 0.97 | -0.026 ± 0.049 (592; unclear) | -5.6% ± 5.0 | not proven either way | fixed setting
second_value_fraction | 0.55 | 0.55 to 0.7 | same value | - | v2's value | fixed setting
qualify_lots_per_seeker | 1.25 | 0.9 to 1.25 | -0.014 ± 0.021 (8,768; unclear) | -1.8% ± 2.4 | not proven either way | fixed setting
opening_bid | 11 | 1 to 10 | -0.007 ± 0.017 (12,316; flat) | +0.9% ± 2.0 | either (flat) | fixed setting
cap1 | 100000 | 70000 to 80000 | -0.010 ± 0.025 (3,460; unclear) | -1.3% ± 3.5 | not proven either way | fixed setting
cap2 | 100000 | 70000 to 80000 | +0.005 ± 0.031 (3,056; unclear) | -0.4% ± 3.4 | not proven either way | if-rule candidate (0 likely, 1 weak)
twin_discount | 0 | 0.75 to 1.5 | -0.016 ± 0.046 (13,180; unclear) | -2.5% ± 5.0 | not proven either way | if-rule candidate (0 likely, 1 weak)
bid_timing | v2 | snipe | -0.005 ± 0.010 (34,643; flat) | -1.0% ± 1.0 | either (flat) | fixed setting
reserve_factor | 1.1 | 0.9 to 1.2 | same value | - | v2's value | if-rule candidate (0 likely, 1 weak)
opening_duration | 5 | 3 | +0.003 ± 0.011 (31,216; flat) | +0.1% ± 1.1 | either (flat) | fixed setting
duration_goal | 32 | 64 | -0.001 ± 0.011 (37,181; flat) | -0.0% ± 1.0 | either (flat) | fixed setting
chunk_count | 3 | 4 | +0.000 ± 0.011 (28,349; flat) | +0.1% ± 1.2 | either (flat) | fixed setting
buffer_ticks | 0.65 | 0.45 to 0.8 | same value | - | v2's value | fixed setting
flow_deadband | 0.08 | 0.05 to 0.1 | same value | - | v2's value | fixed setting
scarce_fraction | 0.12 | 0.1 to 0.16 | same value | - | v2's value | fixed setting
ladder | 0 | 0 | same value | - | v2's value | fixed setting
cash_reserve | 0 | 0 to 0.02 | -0.016 ± 0.022 (3,456; unclear) | -2.2% ± 2.4 | not proven either way | fixed setting
price_mult | 1 | 0.96 to 1 | +0.006 ± 0.024 (3,936; flat) | +0.8% ± 2.8 | either (flat) | if-rule candidate (0 likely, 1 weak)
build_discount | 0.12 | 0.12 to 0.2 | same value | - | v2's value | fixed setting
build_horizon | 180 | 120 to 240 | same value | - | v2's value | fixed setting
harvest_ticks | 40 | 25 to 50 | same value | - | v2's value | fixed setting
dump_ratio | 0.65 | 0.55 to 0.7 | same value | - | v2's value | fixed setting
rating_value_ticks | 100 | 130 to 250 | +0.016 ± 0.024 (43,245; unclear) | +1.0% ± 2.3 | not proven either way | if-rule candidate (0 likely, 2 weak)
end_stop | 0 | 2 to 8 | +0.001 ± 0.013 (20,563; flat) | -0.2% ± 1.2 | either (flat) | fixed setting
horizon_prior | 50 | 50 | same value | - | v2's value | fixed setting

### Where another value wins: if-rule candidates

Each line: in this situation, this value beats the value to use overall, by 3 standard errors and 0.04 or more, with 150 matches or more on each side. 2,882 such comparisons were made, so about 4 lines are expected by chance alone: weak = 3 to 4 standard errors, likely = 4 or more. None is "sure" before a targeted run.

switch | value overall | situation | better value there | gain there | matches (that value / overall value) | tag
---|---|---|---|---|---|---
cap2 | 70000 to 80000 | map type: cheap_vs_expensive_suppliers | 90000 to 100000 | +0.095 ± 0.060 | 1,589 / 4,990 | weak
price_mult | 0.96 to 1 | what we know of the length: told 500, true | exactly 1 | +0.089 ± 0.054 | 586 / 10,830 | weak
rating_value_ticks | 130 to 250 | map type: no_overlap | 70 to 130 | +0.132 ± 0.080 | 3,703 / 3,677 | weak
rating_value_ticks | 130 to 250 | field: pressure | 70 to 130 | +0.055 ± 0.035 | 12,694 / 14,135 | weak
reserve_factor | 0.9 to 1.2 | map type: no_overlap | 1.2 to 1.6 | +0.304 ± 0.159 | 312 / 6,533 | weak
twin_discount | 0.75 to 1.5 | rivals' price pressure (set): high | 0 to 0.25 | +0.173 ± 0.114 | 975 / 6,356 | weak

### All values of all switches

Effect against the search's value, whole data. Values with fewer than 100 matches are left out.

switch | value | matches | score | net worth | no-outpost points | tag
---|---|---|---|---|---|---
outposts | 1 | 5,386 | -0.298 ± 0.014 | -41.3% ± 1.2 | +0.3 ± 0.3 | sure
outposts | 2 (search) (v2) | 92,325 | reference | reference | reference | -
site_quantile | 0.3 to 0.5 | 6,908 | -0.018 ± 0.055 | -2.6% ± 5.5 | -1.0 ± 1.5 | tied
site_quantile | 0.5 to 0.7 | 7,152 | -0.011 ± 0.034 | -0.4% ± 3.3 | -0.5 ± 0.5 | unclear
site_quantile | 0.7 to 0.85 (search) (v2) | 83,311 | reference | reference | reference | -
site_quantile | 0.85 to 0.95 | 340 | +0.014 ± 0.076 | -2.3% ± 8.6 | -0.1 ± 1.5 | unclear
second_quantile | 0.5 to 0.7 | 7,032 | -0.054 ± 0.066 | -15.1% ± 7.9 | -0.2 ± 2.0 | tied
second_quantile | 0.7 to 0.82 (v2) | 592 | -0.026 ± 0.049 | -5.6% ± 5.0 | +0.1 ± 1.3 | unclear
second_quantile | 0.82 to 0.9 | 15,393 | +0.006 ± 0.016 | +0.2% ± 2.0 | -0.0 ± 0.3 | flat
second_quantile | 0.9 to 0.97 (search) | 74,694 | reference | reference | reference | -
second_value_fraction | 0.2 to 0.4 | 7,152 | +0.109 ± 0.058 | +9.1% ± 7.7 | -0.9 ± 1.2 | tied
second_value_fraction | 0.4 to 0.55 | 38,073 | -0.017 ± 0.016 | -1.0% ± 1.5 | -0.1 ± 0.2 | weak
second_value_fraction | 0.55 to 0.7 (search) (v2) | 46,254 | reference | reference | reference | -
second_value_fraction | 0.7 to 0.9 | 6,232 | +0.023 ± 0.089 | -0.3% ± 6.1 | -0.7 ± 2.9 | tied
qualify_lots_per_seeker | 0.6 to 0.9 | 7,188 | -0.006 ± 0.056 | +0.5% ± 5.4 | -0.2 ± 1.4 | tied
qualify_lots_per_seeker | 0.9 to 1.25 (search) | 81,207 | reference | reference | reference | -
qualify_lots_per_seeker | 1.25 to 1.65 (v2) | 8,768 | -0.014 ± 0.021 | -1.8% ± 2.4 | -0.1 ± 0.2 | unclear
qualify_lots_per_seeker | 1.65 to 2.5 | 548 | +0.009 ± 0.044 | -0.8% ± 3.7 | -1.5 ± 1.5 | unclear
opening_bid | 1 to 10 (search) | 79,163 | reference | reference | reference | -
opening_bid | 10 to 100 (v2) | 12,316 | -0.007 ± 0.017 | +0.9% ± 2.0 | +0.2 ± 0.2 | flat
opening_bid | 100 to 1000 | 6,112 | -0.034 ± 0.053 | +0.5% ± 5.1 | +0.7 ± 1.5 | tied
opening_bid | 1000 to 10000 | 120 | +0.043 ± 0.071 | +15.4% ± 8.4 | -1.0 ± 1.2 | unclear
cap1 | 0 to 15000 | 7,252 | -0.093 ± 0.103 | -2.7% ± 10.9 | +3.7 ± 2.2 | tied
cap1 | 15000 to 30000 | 216 | -0.063 ± 0.056 | -4.3% ± 7.9 | +2.3 ± 3.3 | weak
cap1 | 30000 to 60000 | 6,216 | -0.047 ± 0.040 | -2.3% ± 4.4 | +0.5 ± 1.4 | tied
cap1 | 70000 to 80000 (search) | 68,098 | reference | reference | reference | -
cap1 | 80000 to 90000 | 808 | -0.038 ± 0.032 | -3.8% ± 4.0 | +0.0 ± 0.4 | weak
cap1 | 90000 to 100000 | 11,573 | -0.017 ± 0.029 | +0.2% ± 3.9 | +0.1 ± 0.4 | unclear
cap1 | exactly 100000 (v2) | 3,460 | -0.010 ± 0.025 | -1.3% ± 3.5 | +0.1 ± 0.3 | unclear
cap2 | 0 to 15000 | 7,224 | -0.098 ± 0.054 | -5.0% ± 5.8 | +0.8 ± 2.0 | tied
cap2 | 15000 to 30000 | 272 | -0.042 ± 0.076 | -6.0% ± 7.0 | -0.8 ± 3.4 | unclear
cap2 | 30000 to 60000 | 460 | -0.034 ± 0.060 | -2.6% ± 6.6 | -1.7 ± 2.1 | unclear
cap2 | 60000 to 70000 | 3,996 | +0.006 ± 0.016 | +1.0% ± 1.8 | -0.2 ± 0.2 | flat
cap2 | 70000 to 80000 (search) | 59,026 | reference | reference | reference | -
cap2 | 80000 to 90000 | 4,956 | -0.003 ± 0.024 | -1.5% ± 2.3 | +0.0 ± 0.1 | flat
cap2 | 90000 to 100000 | 18,721 | +0.021 ± 0.018 | +0.7% ± 1.8 | -0.0 ± 0.1 | weak
cap2 | exactly 100000 (v2) | 3,056 | +0.005 ± 0.031 | -0.4% ± 3.4 | -0.2 ± 0.2 | unclear
twin_discount | 0 to 0.25 (v2) | 13,180 | -0.016 ± 0.046 | -2.5% ± 5.0 | -0.1 ± 1.2 | unclear
twin_discount | 0.25 to 0.75 | 240 | -0.044 ± 0.048 | -5.4% ± 4.3 | -0.7 ± 1.3 | weak
twin_discount | 0.75 to 1.5 (search) | 84,007 | reference | reference | reference | -
twin_discount | 1.5 to 2.5 | 284 | -0.009 ± 0.085 | -1.8% ± 10.1 | +0.3 ± 1.7 | unclear
bid_timing | v2 (v2) | 34,643 | -0.005 ± 0.010 | -1.0% ± 1.0 | +0.1 ± 0.2 | flat
bid_timing | early | 6,682 | -0.084 ± 0.014 | -12.1% ± 1.4 | +0.3 ± 0.3 | sure
bid_timing | snipe (search) | 56,386 | reference | reference | reference | -
reserve_factor | 0.6 to 0.9 | 14,364 | +0.014 ± 0.016 | +1.2% ± 2.2 | +0.0 ± 0.2 | weak
reserve_factor | 0.9 to 1.2 (search) (v2) | 79,579 | reference | reference | reference | -
reserve_factor | 1.2 to 1.6 | 3,636 | -0.003 ± 0.058 | +1.0% ± 6.5 | -0.0 ± 0.4 | unclear
reserve_factor | 1.6 to 2.2 | 132 | -0.040 ± 0.065 | +1.0% ± 11.4 | +0.5 ± 1.1 | unclear
opening_duration | 3 (search) | 49,691 | reference | reference | reference | -
opening_duration | 5 (v2) | 31,216 | +0.003 ± 0.011 | +0.1% ± 1.1 | +0.0 ± 0.2 | flat
opening_duration | 8 | 7,916 | -0.009 ± 0.011 | -2.2% ± 1.1 | -0.0 ± 0.1 | weak
opening_duration | 12 | 8,888 | -0.007 ± 0.016 | -2.3% ± 1.6 | -0.0 ± 0.1 | flat
duration_goal | 8 | 6,788 | -0.044 ± 0.015 | -7.0% ± 1.6 | -0.1 ± 0.2 | sure
duration_goal | 16 | 12,000 | -0.013 ± 0.018 | -1.7% ± 1.6 | +0.1 ± 0.1 | weak
duration_goal | 32 (v2) | 37,181 | -0.001 ± 0.011 | -0.0% ± 1.0 | +0.1 ± 0.1 | flat
duration_goal | 64 (search) | 41,742 | reference | reference | reference | -
chunk_count | 1 | 9,366 | -0.021 ± 0.015 | -2.7% ± 1.1 | -0.1 ± 0.2 | likely
chunk_count | 2 | 13,218 | -0.010 ± 0.012 | -0.8% ± 1.3 | +0.1 ± 0.2 | weak
chunk_count | 3 (v2) | 28,349 | +0.000 ± 0.011 | +0.1% ± 1.2 | +0.1 ± 0.2 | flat
chunk_count | 4 (search) | 46,778 | reference | reference | reference | -
buffer_ticks | 0.2 to 0.45 | 20,669 | -0.014 ± 0.019 | -2.6% ± 2.4 | -0.2 ± 0.4 | weak
buffer_ticks | 0.45 to 0.8 (search) (v2) | 70,146 | reference | reference | reference | -
buffer_ticks | 0.8 to 1.2 | 6,676 | +0.013 ± 0.025 | -1.3% ± 2.4 | +0.1 ± 0.5 | tied
buffer_ticks | 1.2 to 2 | 220 | +0.000 ± 0.065 | -0.2% ± 8.5 | +0.7 ± 2.3 | unclear
flow_deadband | 0.02 to 0.05 | 7,480 | +0.011 ± 0.028 | +0.8% ± 3.4 | +0.1 ± 0.8 | tied
flow_deadband | 0.05 to 0.1 (search) (v2) | 89,183 | reference | reference | reference | -
flow_deadband | 0.1 to 0.2 | 1,048 | -0.016 ± 0.022 | -2.7% ± 2.8 | +0.3 ± 0.5 | unclear
scarce_fraction | 0.05 to 0.1 | 7,228 | +0.017 ± 0.033 | +3.8% ± 4.3 | -0.0 ± 0.9 | tied
scarce_fraction | 0.1 to 0.16 (search) (v2) | 89,867 | reference | reference | reference | -
scarce_fraction | 0.16 to 0.3 | 616 | +0.001 ± 0.039 | -0.7% ± 4.9 | +0.2 ± 0.6 | unclear
ladder | 0 (search) (v2) | 52,424 | reference | reference | reference | -
ladder | 1 | 45,287 | -0.001 ± 0.009 | +0.8% ± 0.9 | -0.0 ± 0.1 | flat
cash_reserve | 0 to 0.02 (search) | 84,986 | reference | reference | reference | -
cash_reserve | 0.02 to 0.1 | 8,921 | -0.000 ± 0.030 | -1.2% ± 3.1 | +0.3 ± 0.5 | unclear
cash_reserve | 0.1 to 0.3 | 348 | -0.038 ± 0.055 | -2.2% ± 6.7 | +0.2 ± 1.6 | unclear
cash_reserve | exactly 0 (v2) | 3,456 | -0.016 ± 0.022 | -2.2% ± 2.4 | +0.0 ± 0.3 | unclear
price_mult | 0.9 to 0.96 | 7,036 | -0.075 ± 0.044 | -7.9% ± 4.4 | +1.0 ± 0.9 | tied
price_mult | 0.96 to 1 (search) | 66,443 | reference | reference | reference | -
price_mult | 1 to 1.04 | 20,144 | +0.009 ± 0.015 | +1.3% ± 1.7 | -0.0 ± 0.1 | flat
price_mult | 1.04 to 1.1 | 152 | -0.050 ± 0.089 | +5.2% ± 9.8 | +2.7 ± 2.9 | unclear
price_mult | exactly 1 (v2) | 3,936 | +0.006 ± 0.024 | +0.8% ± 2.8 | -0.2 ± 0.2 | flat
build_discount | 0 to 0.06 | 12,584 | +0.039 ± 0.035 | +9.8% ± 4.2 | +0.1 ± 0.6 | weak
build_discount | 0.06 to 0.12 | 21,037 | -0.000 ± 0.019 | +1.4% ± 2.2 | -0.2 ± 0.1 | flat
build_discount | 0.12 to 0.2 (search) (v2) | 63,542 | reference | reference | reference | -
build_discount | 0.2 to 0.3 | 548 | -0.014 ± 0.045 | -5.1% ± 6.2 | -0.2 ± 1.0 | unclear
build_horizon | 60 to 120 | 11,224 | -0.004 ± 0.025 | -1.5% ± 4.6 | -0.1 ± 0.4 | flat
build_horizon | 120 to 240 (search) (v2) | 85,763 | reference | reference | reference | -
build_horizon | 240 to 400 | 724 | +0.012 ± 0.043 | +8.0% ± 6.0 | +1.4 ± 1.1 | unclear
harvest_ticks | 10 to 25 | 7,460 | -0.003 ± 0.059 | +0.1% ± 6.8 | -1.3 ± 1.0 | tied
harvest_ticks | 25 to 50 (search) (v2) | 89,459 | reference | reference | reference | -
harvest_ticks | 50 to 100 | 792 | -0.018 ± 0.032 | -2.1% ± 4.8 | -0.3 ± 0.8 | unclear
dump_ratio | 0.4 to 0.55 | 19,197 | +0.008 ± 0.025 | -0.0% ± 2.3 | -0.1 ± 0.5 | unclear
dump_ratio | 0.55 to 0.7 (search) (v2) | 73,746 | reference | reference | reference | -
dump_ratio | 0.7 to 0.85 | 4,768 | -0.010 ± 0.015 | -0.8% ± 1.6 | +0.1 ± 0.3 | flat
rating_value_ticks | 30 to 70 | 7,488 | +0.024 ± 0.063 | -4.6% ± 7.6 | +0.1 ± 1.2 | tied
rating_value_ticks | 70 to 130 (v2) | 43,245 | +0.016 ± 0.024 | +1.0% ± 2.3 | +0.0 ± 0.3 | unclear
rating_value_ticks | 130 to 250 (search) | 46,978 | reference | reference | reference | -
end_stop | 0 to 2 | 31,057 | +0.004 ± 0.011 | +0.2% ± 1.1 | +0.0 ± 0.2 | flat
end_stop | 2 to 8 (search) | 45,359 | reference | reference | reference | -
end_stop | 8 to 20 | 304 | -0.021 ± 0.033 | -5.4% ± 5.6 | +1.3 ± 1.4 | unclear
end_stop | 20 to 40 | 428 | -0.059 ± 0.061 | -7.5% ± 6.3 | +1.3 ± 1.6 | weak
end_stop | exactly 0 (v2) | 20,563 | +0.001 ± 0.013 | -0.2% ± 1.2 | -0.1 ± 0.2 | flat
horizon_prior | 50 (search) (v2) | 38,397 | reference | reference | reference | -
horizon_prior | 300 | 35,762 | -0.004 ± 0.010 | -0.5% ± 1.0 | -0.0 ± 0.1 | flat
horizon_prior | 500 | 23,552 | -0.008 ± 0.011 | -0.4% ± 1.1 | +0.0 ± 0.2 | flat

Tied block of 11 values, carried together by 679 genomes (7,024 matches): as a whole score -0.296 ± 0.012, net worth -35.5% ± 1.0 against v2. Their separate lines above only split this one number and must not be read one by one. Values: site_quantile 0.3 to 0.5; second_quantile 0.5 to 0.7; second_value_fraction 0.2 to 0.4; qualify_lots_per_seeker 0.6 to 0.9; cap1 0 to 15000; cap2 0 to 15000; flow_deadband 0.02 to 0.05; scarce_fraction 0.05 to 0.1; price_mult 0.9 to 0.96; harvest_ticks 10 to 25; rating_value_ticks 30 to 70.

Tied block of 4 values, carried together by 185 genomes (6,184 matches): as a whole score +0.014 ± 0.010, net worth +9.4% ± 1.0 against v2. Their separate lines above only split this one number and must not be read one by one. Values: second_value_fraction 0.7 to 0.9; opening_bid 100 to 1000; cap1 30000 to 60000; buffer_ticks 0.8 to 1.2.

## Direct tests

Two genomes on the same cases, nothing else changed: the cleanest evidence on this page.

v2 with three changes (`gc725093d25`: second_quantile 0.9, twin_discount 1.0, ladder 1) against v2:

field | matches | score | net worth
---|---|---|---
all | 376 | +0.050 ± 0.029 | +8.5% ± 3.0
mixed | 82 | +0.055 ± 0.079 | +9.4% ± 6.8
blind | 50 | +0.046 ± 0.049 | +10.4% ± 6.6
weak | 38 | +0.047 ± 0.060 | +9.9% ± 9.3
mirror | 57 | -0.037 ± 0.061 | -4.4% ± 7.5
hostile | 33 | +0.112 ± 0.136 | +12.5% ± 10.4
pressure | 116 | +0.076 ± 0.051 | +11.9% ± 5.4

The consensus genome with one switch changed, against the consensus itself (final-stage cases; a field type that is missing is not played by the final stage):

changed switch | field | cases | score | net worth | changed: 0 / 1 / 2 outposts | consensus: 0 / 1 / 2
---|---|---|---|---|---|---
bid_timing v2 | all | 772 | +0.003 ± 0.006 | +0.4% ± 0.5 | 0% / 4% / 96% | 0% / 4% / 96%
bid_timing v2 | blind | 129 | +0.021 ± 0.033 | +2.1% ± 2.2 | 0% / 2% / 98% | 0% / 2% / 98%
bid_timing v2 | hostile | 128 | -0.002 ± 0.007 | -0.2% ± 0.4 | 0% / 4% / 96% | 0% / 4% / 96%
bid_timing v2 | pressure | 386 | -0.000 ± 0.001 | -0.1% ± 0.1 | 0% / 4% / 96% | 0% / 4% / 96%
bid_timing v2 | weak | 129 | -0.001 ± 0.001 | +0.9% ± 1.6 | 0% / 4% / 96% | 0% / 4% / 96%
duration_goal 32 | all | 772 | -0.009 ± 0.006 | -0.3% ± 0.8 | 0% / 4% / 96% | 0% / 4% / 96%
duration_goal 32 | blind | 129 | -0.011 ± 0.010 | -0.3% ± 2.8 | 0% / 2% / 98% | 0% / 2% / 98%
duration_goal 32 | hostile | 128 | -0.016 ± 0.012 | -1.4% ± 1.1 | 0% / 4% / 96% | 0% / 4% / 96%
duration_goal 32 | pressure | 386 | -0.008 ± 0.011 | +0.0% ± 1.2 | 0% / 4% / 96% | 0% / 4% / 96%
duration_goal 32 | weak | 129 | -0.000 ± 0.003 | -0.3% ± 1.2 | 0% / 4% / 96% | 0% / 4% / 96%
ladder 0 | all | 772 | -0.001 ± 0.010 | -0.2% ± 0.9 | 0% / 4% / 96% | 0% / 4% / 96%
ladder 0 | blind | 129 | +0.007 ± 0.020 | +0.2% ± 2.5 | 0% / 2% / 98% | 0% / 2% / 98%
ladder 0 | hostile | 128 | -0.021 ± 0.014 | -2.1% ± 1.3 | 0% / 4% / 96% | 0% / 4% / 96%
ladder 0 | pressure | 386 | +0.003 ± 0.019 | +0.4% ± 1.5 | 0% / 4% / 96% | 0% / 4% / 96%
ladder 0 | weak | 129 | +0.002 ± 0.007 | -0.1% ± 0.5 | 0% / 4% / 96% | 0% / 4% / 96%
no cap | all | 772 | -0.003 ± 0.006 | -0.2% ± 0.5 | 0% / 4% / 96% | 0% / 4% / 96%
no cap | blind | 129 | -0.002 ± 0.002 | -0.3% ± 0.6 | 0% / 2% / 98% | 0% / 2% / 98%
no cap | hostile | 128 | -0.003 ± 0.004 | -0.1% ± 0.4 | 0% / 4% / 96% | 0% / 4% / 96%
no cap | pressure | 386 | -0.004 ± 0.011 | -0.2% ± 1.0 | 0% / 4% / 96% | 0% / 4% / 96%
no cap | weak | 129 | -0.000 ± 0.001 | -0.4% ± 0.7 | 0% / 5% / 95% | 0% / 4% / 96%

## The auction

"Best group" = the 24 genomes with the best cautious score in the search plus the published finalists (29 genomes, 11,220 matches paired with v2). Outpost counts are for Sunday-shaped cases (20 teams, 2 outposts at most).

### How often we end with 0, 1 or 2 outposts

situation | level | best group: matches | 0 / 1 / 2 outposts | v2: cases | 0 / 1 / 2 outposts
---|---|---|---|---|---
all | all | 10,193 | 0% / 1% / 99% | 1,872 | 0% / 2% / 98%
field | blind | 1,677 | 0% / 0% / 100% | 281 | 0% / 0% / 100%
field | hostile | 1,555 | 0% / 0% / 100% | 217 | 0% / 0% / 100%
field | mirror | 255 | 0% / 20% / 80% | 165 | 0% / 18% / 82%
field | mixed | 413 | 0% / 0% / 100% | 269 | 0% / 0% / 100%
field | pressure | 4,768 | 0% / 0% / 100% | 710 | 0% / 0% / 100%
field | weak | 1,525 | 0% / 0% / 100% | 230 | 0% / 0% / 100%
map settings | known | 7,642 | 0% / 1% / 99% | 1,414 | 0% / 2% / 98%
map settings | varied | 2,551 | 0% / 0% / 100% | 458 | 0% / 2% / 98%
lot seconds | 10 | 5,084 | 0% / 1% / 99% | 954 | 0% / 2% / 98%
lot seconds | 3 | 2,614 | 0% / 1% / 99% | 471 | 0% / 2% / 98%
lot seconds | 5 | 2,495 | 0% / 0% / 100% | 447 | 0% / 1% / 99%
auction heat met | 1,000 to 10,000 | 2,205 | 0% / 0% / 100% | 325 | 0% / 0% / 100%
auction heat met | 10,000 to 30,000 | 6,879 | 0% / 1% / 99% | 1,315 | 0% / 2% / 98%
auction heat met | lots under 1,000 | 1 | 0% / 0% / 100% | 1 | 0% / 0% / 100%
auction heat met | over 30,000 | 1,108 | 0% / 2% / 98% | 254 | 0% / 4% / 96%
rivals' auction pressure (set) | low | 1,235 | 0% / 0% / 100% | 183 | 0% / 0% / 100%
rivals' auction pressure (set) | medium | 1,329 | 0% / 0% / 100% | 190 | 0% / 0% / 100%
rivals' auction pressure (set) | high | 1,045 | 0% / 0% / 100% | 167 | 0% / 0% / 100%
rivals' auction pressure (set) | extreme | 1,159 | 0% / 0% / 100% | 170 | 0% / 1% / 99%
supply on the map | ample (over 1.5) | 3,108 | 0% / 1% / 99% | 554 | 0% / 1% / 99%
supply on the map | balanced | 5,120 | 0% / 1% / 99% | 952 | 0% / 2% / 98%
supply on the map | scarce (under 0.8) | 1,965 | 0% / 0% / 100% | 366 | 0% / 1% / 99%
starting cash | 100,000 | 9,030 | 0% / 1% / 99% | 1,642 | 0% / 2% / 98%
starting cash | 200,000 | 547 | 0% / 0% / 100% | 125 | 0% / 0% / 100%
starting cash | 50,000 | 616 | 0% / 0% / 100% | 105 | 0% / 5% / 95%

### Where the best group's gain over v2 comes from

field | matches | score | net worth | outposts | auction spend | customers at our sites | no-outpost points
---|---|---|---|---|---|---|---
all | 11,220 | +0.084 ± 0.006 | +14.4% ± 0.6 | -0.000 | -3,716 | +59.8 | +0.01
mixed | 454 | +0.239 ± 0.033 | +22.1% ± 3.3 | +0.004 | -4,357 | +98.0 | +0.00
blind | 1,813 | +0.049 ± 0.013 | +14.1% ± 1.6 | +0.000 | -2,430 | +37.1 | +0.00
weak | 1,738 | +0.035 ± 0.007 | +13.2% ± 1.2 | -0.002 | -5,452 | +65.5 | +0.00
mirror | 279 | +0.144 ± 0.053 | +17.0% ± 5.1 | -0.011 | -2,884 | +51.9 | +0.36
hostile | 1,716 | +0.133 ± 0.012 | +13.8% ± 1.1 | +0.000 | -2,142 | +46.5 | +0.00
pressure | 5,220 | +0.081 ± 0.010 | +14.4% ± 1.0 | +0.001 | -4,090 | +67.3 | +0.00

Outposts of v2 → outposts of the best group, same case:

v2 → best group | matches | share | score | net worth | auction spend
---|---|---|---|---|---
1 → 1 | 27 | 0.3% | +0.074 ± 0.090 | +11.2% ± 17.3 | -5,848
1 → 2 | 33 | 0.3% | +0.523 ± 0.227 | +52.7% ± 16.1 | +28,125
2 → 0 | 1 | 0.0% | -1.315 ± 0.000 | -71.8% ± 0.0 | -174,525
2 → 1 | 32 | 0.3% | -0.238 ± 0.098 | -22.7% ± 10.9 | -16,345
2 → 2 | 10,100 | 99.1% | +0.085 ± 0.006 | +14.7% ± 0.6 | -3,183

### What the second outpost is worth

Asking for one outpost instead of two (switch `outposts` = 1): score -0.298 ± 0.014, net worth -41.3% ± 1.2 (5,386 matches; sure).

Same case, genomes that wanted two and could pay (cap of 60,000 or more): those that ended with two against those that ended with one. Likely, not sure: which genome got two is not random.

field | cases with both | net worth, median | lower quarter | net worth, mean difference | extra auction spend
---|---|---|---|---|---
all | 561 | ×2.05 | ×1.50 | +1,678,044 | +41,664
mixed | 24 | ×2.15 | ×1.84 | +2,067,896 | +62,776
blind | 58 | ×2.41 | ×1.84 | +1,967,344 | +63,222
mirror | 352 | ×1.88 | ×1.37 | +1,347,524 | +32,645
hostile | 37 | ×2.44 | ×1.89 | +2,340,125 | +69,754
pressure | 90 | ×2.30 | ×1.65 | +2,408,156 | +45,867

### The bid caps

`cap1` (first outpost): score effect against the search's value. Bold = 3 standard errors; · = under 150 matches.

cap1 | all | blind | hostile | mirror | mixed | pressure | weak | 1,000 to 10,000 | 10,000 to 30,000 | over 30,000
---|---|---|---|---|---|---|---|---|---|---
0 to 15000 | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied
15000 to 30000 | -0.063 | · | · | · | · | · | · | · | -0.067 | ·
30000 to 60000 | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied
70000 to 80000 (search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
80000 to 90000 | -0.038 | · | · | · | · | -0.048 | · | · | -0.042 | ·
90000 to 100000 | -0.017 | -0.040 | -0.119 | -0.040 | +0.030 | -0.024 | +0.062 | -0.035 | -0.007 | -0.064
exactly 100000 (v2) | -0.010 | -0.040 | -0.066 | +0.002 | +0.011 | +0.002 | +0.005 | -0.042 | -0.010 | +0.012
matches | 97,711 | 13,950 | 9,880 | 13,589 | 21,478 | 29,074 | 9,740 | 13,497 | 69,670 | 14,283

`cap2` (second outpost): score effect against the search's value. Bold = 3 standard errors; · = under 150 matches.

cap2 | all | blind | hostile | mirror | mixed | pressure | weak | 1,000 to 10,000 | 10,000 to 30,000 | over 30,000
---|---|---|---|---|---|---|---|---|---|---
0 to 15000 | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied
15000 to 30000 | -0.042 | · | · | · | · | · | · | · | -0.012 | ·
30000 to 60000 | -0.034 | · | · | · | · | · | · | · | +0.019 | ·
60000 to 70000 | +0.006 | +0.030 | +0.034 | -0.005 | -0.004 | +0.003 | +0.001 | -0.011 | -0.005 | +0.064
70000 to 80000 (search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
80000 to 90000 | -0.003 | -0.019 | -0.039 | +0.039 | +0.016 | -0.007 | -0.045 | -0.008 | -0.010 | +0.040
90000 to 100000 | +0.021 | +0.023 | +0.019 | +0.022 | +0.029 | +0.028 | -0.005 | +0.008 | +0.014 | +0.062
exactly 100000 (v2) | +0.005 | -0.014 | +0.051 | +0.023 | +0.010 | -0.015 | +0.006 | -0.023 | +0.010 | +0.009
matches | 97,711 | 13,950 | 9,880 | 13,589 | 21,478 | 29,074 | 9,740 | 13,497 | 69,670 | 14,283

Mirror fields only (3 to 7 strong copies of our own family), plain counts by the lower of the two caps, v2 itself included as "no cap". Not a regression: the genomes differ in other switches too.

lower cap | matches | 0 / 1 / 2 outposts | score against v2
---|---|---|---
0 to 60,000 | 1,481 | 3% / 16% / 81% | -0.137 ± 0.026
60,000 to 70,000 | 556 | 0% / 21% / 79% | +0.024 ± 0.030
70,000 to 80,000 | 7,750 | 0% / 30% / 69% | +0.010 ± 0.009
80,000 to 90,000 | 131 | 0% / 26% / 74% | +0.053 ± 0.068
90,000 to 100,000 | 1,474 | 0% / 21% / 79% | +0.010 ± 0.020
no cap | 1,245 | 0% / 18% / 82% | -0.000 ± 0.008

### What the auction-only runs add

71,962 auction-only runs in 646 sweeps: the search leader's bot with one cap moved from 0 to 100,000 (the other cap open), on its own Sunday-shaped cases. They show outposts, price paid and customers at the sites won, not the net worth. With every cap open the leader ended with:

situation | level | sweeps | 0 / 1 / 2 outposts
---|---|---|---
all | all | 323 | 0% / 4% / 96%
auction heat met | 1,000 to 10,000 | 51 | 0% / 0% / 100%
auction heat met | 10,000 to 30,000 | 230 | 0% / 5% / 95%
auction heat met | over 30,000 | 42 | 0% / 7% / 93%
field | blind | 51 | 0% / 0% / 100%
field | hostile | 29 | 0% / 0% / 100%
field | mirror | 44 | 0% / 27% / 73%
field | mixed | 66 | 0% / 0% / 100%
field | pressure | 99 | 0% / 2% / 98%
field | weak | 34 | 0% / 0% / 100%

What a cap would have cost on the same auction, against the open cap. "Kept" = the same number of outposts and at least 95% of the customers at our sites. A cheap leftover lot can replace a lost site, so "fewer outposts" alone understates the cost: read the customers.

cap | situation | cap at | sweeps | changed nothing | fewer outposts | kept | customers kept, worst 1 in 10 | credits saved, mean
---|---|---|---|---|---|---|---|---
cap1 | all | 30,000 | 323 | 30% | 3% | 71% | 76% | +12,061
cap1 | all | 60,000 | 323 | 93% | 0% | 99% | 100% | +2,062
cap1 | all | 75,000 | 323 | 94% | 0% | 99% | 100% | +916
cap1 | all | 95,000 | 323 | 97% | 0% | 100% | 100% | +86
cap1 | auction heat met: 1,000 to 10,000 | 30,000 | 51 | 75% | 0% | 98% | 100% | +3,995
cap1 | auction heat met: 1,000 to 10,000 | 60,000 | 51 | 98% | 0% | 100% | 100% | +763
cap1 | auction heat met: 1,000 to 10,000 | 75,000 | 51 | 98% | 0% | 100% | 100% | +468
cap1 | auction heat met: 1,000 to 10,000 | 95,000 | 51 | 98% | 0% | 100% | 100% | +76
cap1 | auction heat met: 10,000 to 30,000 | 30,000 | 230 | 23% | 3% | 65% | 76% | +9,810
cap1 | auction heat met: 10,000 to 30,000 | 60,000 | 230 | 97% | 0% | 100% | 100% | +892
cap1 | auction heat met: 10,000 to 30,000 | 75,000 | 230 | 97% | 0% | 100% | 100% | +436
cap1 | auction heat met: 10,000 to 30,000 | 95,000 | 230 | 99% | 0% | 100% | 100% | +28
cap1 | auction heat met: over 30,000 | 30,000 | 42 | 14% | 7% | 71% | 68% | +34,183
cap1 | auction heat met: over 30,000 | 60,000 | 42 | 71% | 0% | 93% | 100% | +10,045
cap1 | auction heat met: over 30,000 | 75,000 | 42 | 74% | 0% | 98% | 100% | +4,089
cap1 | auction heat met: over 30,000 | 95,000 | 42 | 86% | 0% | 100% | 100% | +417
cap1 | field: blind | 30,000 | 51 | 24% | 0% | 73% | 80% | +6,156
cap1 | field: blind | 60,000 | 51 | 96% | 0% | 100% | 100% | +758
cap1 | field: blind | 75,000 | 51 | 98% | 0% | 100% | 100% | +269
cap1 | field: blind | 95,000 | 51 | 100% | 0% | 100% | 100% | +0
cap1 | field: hostile | 30,000 | 29 | 24% | 0% | 79% | 87% | +17,193
cap1 | field: hostile | 60,000 | 29 | 93% | 0% | 100% | 100% | +5,929
cap1 | field: hostile | 75,000 | 29 | 93% | 0% | 100% | 100% | +1,446
cap1 | field: hostile | 95,000 | 29 | 97% | 0% | 100% | 100% | +93
cap1 | field: mirror | 30,000 | 44 | 9% | 23% | 41% | 0% | +27,102
cap1 | field: mirror | 60,000 | 44 | 91% | 0% | 98% | 100% | +2,193
cap1 | field: mirror | 75,000 | 44 | 91% | 0% | 98% | 100% | +830
cap1 | field: mirror | 95,000 | 44 | 98% | 0% | 100% | 100% | +83
cap1 | field: mixed | 30,000 | 66 | 23% | 0% | 64% | 78% | +11,748
cap1 | field: mixed | 60,000 | 66 | 95% | 0% | 98% | 100% | +1,415
cap1 | field: mixed | 75,000 | 66 | 95% | 0% | 100% | 100% | +1,109
cap1 | field: mixed | 95,000 | 66 | 95% | 0% | 100% | 100% | +169
cap1 | field: pressure | 30,000 | 99 | 40% | 0% | 79% | 80% | +8,396
cap1 | field: pressure | 60,000 | 99 | 92% | 0% | 98% | 100% | +2,049
cap1 | field: pressure | 75,000 | 99 | 93% | 0% | 99% | 100% | +988
cap1 | field: pressure | 95,000 | 99 | 97% | 0% | 100% | 100% | +55
cap1 | field: weak | 30,000 | 34 | 56% | 0% | 94% | 100% | +8,354
cap1 | field: weak | 60,000 | 34 | 94% | 0% | 100% | 100% | +1,843
cap1 | field: weak | 75,000 | 34 | 94% | 0% | 100% | 100% | +960
cap1 | field: weak | 95,000 | 34 | 97% | 0% | 100% | 100% | +147
cap2 | all | 30,000 | 323 | 53% | 1% | 93% | 100% | +7,617
cap2 | all | 60,000 | 323 | 92% | 0% | 99% | 100% | +1,688
cap2 | all | 75,000 | 323 | 96% | 0% | 100% | 100% | +422
cap2 | all | 95,000 | 323 | 100% | 0% | 100% | 100% | +8
cap2 | auction heat met: 1,000 to 10,000 | 30,000 | 51 | 59% | 0% | 100% | 100% | +4,570
cap2 | auction heat met: 1,000 to 10,000 | 60,000 | 51 | 94% | 0% | 100% | 100% | +419
cap2 | auction heat met: 1,000 to 10,000 | 75,000 | 51 | 100% | 0% | 100% | 100% | +0
cap2 | auction heat met: 1,000 to 10,000 | 95,000 | 51 | 100% | 0% | 100% | 100% | +0
cap2 | auction heat met: 10,000 to 30,000 | 30,000 | 230 | 54% | 1% | 93% | 100% | +6,423
cap2 | auction heat met: 10,000 to 30,000 | 60,000 | 230 | 95% | 0% | 100% | 100% | +853
cap2 | auction heat met: 10,000 to 30,000 | 75,000 | 230 | 97% | 0% | 100% | 100% | +245
cap2 | auction heat met: 10,000 to 30,000 | 95,000 | 230 | 100% | 0% | 100% | 100% | +0
cap2 | auction heat met: over 30,000 | 30,000 | 42 | 40% | 2% | 86% | 90% | +17,859
cap2 | auction heat met: over 30,000 | 60,000 | 42 | 74% | 2% | 98% | 100% | +7,805
cap2 | auction heat met: over 30,000 | 75,000 | 42 | 83% | 0% | 100% | 100% | +1,903
cap2 | auction heat met: over 30,000 | 95,000 | 42 | 98% | 0% | 100% | 100% | +64
cap2 | field: blind | 30,000 | 51 | 61% | 0% | 100% | 100% | +5,063
cap2 | field: blind | 60,000 | 51 | 96% | 0% | 100% | 100% | +758
cap2 | field: blind | 75,000 | 51 | 98% | 0% | 100% | 100% | +269
cap2 | field: blind | 95,000 | 51 | 100% | 0% | 100% | 100% | +0
cap2 | field: hostile | 30,000 | 29 | 41% | 0% | 100% | 100% | +11,073
cap2 | field: hostile | 60,000 | 29 | 90% | 0% | 100% | 100% | +3,804
cap2 | field: hostile | 75,000 | 29 | 97% | 0% | 100% | 100% | +783
cap2 | field: hostile | 95,000 | 29 | 97% | 0% | 100% | 100% | +93
cap2 | field: mirror | 30,000 | 44 | 59% | 9% | 77% | 76% | +12,601
cap2 | field: mirror | 60,000 | 44 | 91% | 2% | 95% | 100% | +3,937
cap2 | field: mirror | 75,000 | 44 | 91% | 0% | 100% | 100% | +830
cap2 | field: mirror | 95,000 | 44 | 100% | 0% | 100% | 100% | +0
cap2 | field: mixed | 30,000 | 66 | 53% | 0% | 92% | 100% | +5,225
cap2 | field: mixed | 60,000 | 66 | 94% | 0% | 100% | 100% | +366
cap2 | field: mixed | 75,000 | 66 | 100% | 0% | 100% | 100% | +0
cap2 | field: mixed | 95,000 | 66 | 100% | 0% | 100% | 100% | +0
cap2 | field: pressure | 30,000 | 99 | 54% | 0% | 94% | 100% | +7,166
cap2 | field: pressure | 60,000 | 99 | 91% | 0% | 100% | 100% | +1,567
cap2 | field: pressure | 75,000 | 99 | 95% | 0% | 100% | 100% | +542
cap2 | field: pressure | 95,000 | 99 | 100% | 0% | 100% | 100% | +0
cap2 | field: weak | 30,000 | 34 | 41% | 0% | 100% | 100% | +8,009
cap2 | field: weak | 60,000 | 34 | 88% | 0% | 100% | 100% | +1,290
cap2 | field: weak | 75,000 | 34 | 94% | 0% | 100% | 100% | +284
cap2 | field: weak | 95,000 | 34 | 100% | 0% | 100% | 100% | +0

Credits saved by the best cap of the sweep that keeps the same number of outposts and at least 95% of the customers (the bot bids its own valuation, so a cap can lower the price paid). This is hindsight: it shows how much there is to save, not a cap known in advance.

cap | sweeps | median saving | mean saving | sweeps saving 5,000 or more
---|---|---|---|---
cap1 | 323 | 7,478 | 26,493 | 54%
cap2 | 323 | 18,014 | 20,937 | 78%

### Opening bid

opening_bid | all | blind | hostile | mirror | mixed | pressure | weak | 10 | 3 | 5
---|---|---|---|---|---|---|---|---|---|---
1 to 10 (search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
10 to 100 (v2) | -0.007 | +0.011 | -0.031 | +0.017 | -0.022 | -0.004 | -0.000 | -0.010 | -0.010 | +0.006
100 to 1000 | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied
matches | 97,711 | 13,950 | 9,880 | 13,589 | 21,478 | 29,074 | 9,740 | 50,332 | 24,005 | 23,374

### Bid timing

bid_timing | all | blind | hostile | mirror | mixed | pressure | weak | 10 | 3 | 5
---|---|---|---|---|---|---|---|---|---|---
v2 (v2) | -0.005 | -0.001 | -0.029 | +0.006 | -0.004 | -0.009 | -0.001 | -0.007 | -0.002 | -0.004
early | **-0.084** | -0.037 | **-0.170** | **-0.162** | **-0.095** | **-0.048** | -0.021 | **-0.086** | **-0.075** | **-0.083**
snipe (search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
matches | 97,711 | 13,950 | 9,880 | 13,589 | 21,478 | 29,074 | 9,740 | 50,332 | 24,005 | 23,374

### Twin discount (bid less when an equal site comes later)

twin_discount | all | blind | hostile | mirror | mixed | pressure | weak | 10 | 3 | 5
---|---|---|---|---|---|---|---|---|---|---
0 to 0.25 (v2) | -0.016 | -0.010 | -0.010 | +0.054 | -0.080 | -0.080 | -0.009 | -0.011 | -0.036 | -0.025
0.25 to 0.75 | -0.044 | · | · | · | · | · | · | · | · | ·
0.75 to 1.5 (search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
1.5 to 2.5 | -0.009 | · | · | · | · | · | · | · | · | ·
matches | 97,711 | 13,950 | 9,880 | 13,589 | 21,478 | 29,074 | 9,740 | 50,332 | 24,005 | 23,374

### How picky for the second outpost (`second_quantile`)

second_quantile | all | blind | hostile | mirror | mixed | pressure | weak | 10 | 3 | 5
---|---|---|---|---|---|---|---|---|---|---
0.5 to 0.7 | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied
0.7 to 0.82 (v2) | -0.026 | · | · | · | · | +0.021 | · | -0.049 | · | ·
0.82 to 0.9 | +0.006 | +0.018 | +0.035 | +0.001 | -0.021 | +0.016 | -0.036 | +0.013 | +0.020 | -0.018
0.9 to 0.97 (search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
matches | 97,711 | 13,950 | 9,880 | 13,589 | 21,478 | 29,074 | 9,740 | 50,332 | 24,005 | 23,374

### How picky for the first outpost (`site_quantile`)

site_quantile | all | blind | hostile | mirror | mixed | pressure | weak | 10 | 3 | 5
---|---|---|---|---|---|---|---|---|---|---
0.3 to 0.5 | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied
0.5 to 0.7 | -0.011 | -0.007 | +0.052 | +0.018 | -0.067 | -0.004 | -0.023 | +0.002 | -0.021 | -0.027
0.7 to 0.85 (search) (v2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
0.85 to 0.95 | +0.014 | · | · | · | · | · | · | -0.028 | · | ·
matches | 97,711 | 13,950 | 9,880 | 13,589 | 21,478 | 29,074 | 9,740 | 50,332 | 24,005 | 23,374

### When to stop being picky (`qualify_lots_per_seeker`)

qualify_lots_per_seeker | all | blind | hostile | mirror | mixed | pressure | weak | 10 | 3 | 5
---|---|---|---|---|---|---|---|---|---|---
0.6 to 0.9 | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied
0.9 to 1.25 (search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
1.25 to 1.65 (v2) | -0.014 | +0.046 | +0.001 | -0.026 | -0.051 | -0.012 | +0.001 | -0.011 | -0.013 | -0.024
1.65 to 2.5 | +0.009 | · | · | · | · | +0.054 | · | +0.030 | · | ·
matches | 97,711 | 13,950 | 9,880 | 13,589 | 21,478 | 29,074 | 9,740 | 50,332 | 24,005 | 23,374

## Contracts, stock and selling

Score effect of each value against the search's value, by what the round length was and what we knew of it. Bold = 3 standard errors; · = under 150 matches. "told 500, false" = we were told 500 and the round had another length.

duration_goal | all | 300 or 400 | 500 | 600 or 700 | other shapes (50, 300, 1800) | announced | not told | told 500, false | told 500, true | 20 to 30% | 50% or more | up to 10% of the round
---|---|---|---|---|---|---|---|---|---|---|---|---
8 | **-0.044** | **-0.049** | **-0.040** | -0.038 | -0.066 | **-0.066** | -0.036 | -0.038 | -0.040 | -0.031 | **-0.033** | **-0.057**
16 | -0.013 | -0.021 | -0.012 | -0.001 | -0.025 | -0.015 | -0.011 | -0.022 | -0.011 | +0.022 | -0.016 | -0.018
32 (v2) | -0.001 | -0.007 | -0.001 | -0.000 | +0.008 | -0.009 | +0.000 | -0.005 | +0.009 | +0.018 | +0.004 | -0.011
64 (search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
matches | 97,711 | 22,327 | 43,686 | 21,663 | 10,035 | 23,647 | 38,831 | 19,516 | 15,717 | 8,455 | 44,403 | 44,853

opening_duration | all | 300 or 400 | 500 | 600 or 700 | other shapes (50, 300, 1800) | announced | not told | told 500, false | told 500, true | 20 to 30% | 50% or more | up to 10% of the round
---|---|---|---|---|---|---|---|---|---|---|---|---
3 (search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
5 (v2) | +0.003 | +0.019 | -0.001 | -0.002 | +0.004 | +0.008 | -0.000 | +0.010 | -0.008 | +0.020 | +0.008 | -0.004
8 | -0.009 | +0.010 | -0.024 | -0.001 | -0.005 | +0.002 | -0.002 | -0.004 | -0.050 | +0.036 | -0.021 | -0.006
12 | -0.007 | +0.005 | -0.026 | -0.003 | +0.036 | +0.008 | +0.003 | -0.013 | -0.047 | +0.018 | -0.014 | -0.006
matches | 97,711 | 22,327 | 43,686 | 21,663 | 10,035 | 23,647 | 38,831 | 19,516 | 15,717 | 8,455 | 44,403 | 44,853

chunk_count | all | 300 or 400 | 500 | 600 or 700 | other shapes (50, 300, 1800) | announced | not told | told 500, false | told 500, true | 20 to 30% | 50% or more | up to 10% of the round
---|---|---|---|---|---|---|---|---|---|---|---|---
1 | -0.021 | -0.032 | -0.022 | +0.006 | -0.051 | -0.038 | -0.021 | -0.013 | -0.013 | -0.027 | -0.026 | -0.015
2 | -0.010 | -0.006 | -0.011 | -0.006 | -0.028 | -0.010 | -0.020 | +0.000 | +0.006 | -0.014 | -0.011 | -0.008
3 (v2) | +0.000 | -0.016 | +0.013 | -0.000 | -0.026 | +0.012 | -0.010 | -0.020 | +0.031 | +0.063 | -0.004 | -0.006
4 (search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
matches | 97,711 | 22,327 | 43,686 | 21,663 | 10,035 | 23,647 | 38,831 | 19,516 | 15,717 | 8,455 | 44,403 | 44,853

horizon_prior | all | 300 or 400 | 500 | 600 or 700 | other shapes (50, 300, 1800) | announced | not told | told 500, false | told 500, true | 20 to 30% | 50% or more | up to 10% of the round
---|---|---|---|---|---|---|---|---|---|---|---|---
50 (search) (v2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
300 | -0.004 | +0.007 | -0.011 | -0.001 | -0.003 | -0.016 | -0.004 | +0.009 | -0.001 | +0.023 | +0.004 | -0.015
500 | -0.008 | -0.015 | -0.004 | +0.000 | -0.030 | -0.003 | -0.004 | -0.021 | -0.020 | +0.011 | -0.010 | -0.010
matches | 97,711 | 22,327 | 43,686 | 21,663 | 10,035 | 23,647 | 38,831 | 19,516 | 15,717 | 8,455 | 44,403 | 44,853

end_stop | all | 300 or 400 | 500 | 600 or 700 | other shapes (50, 300, 1800) | announced | not told | told 500, false | told 500, true | 20 to 30% | 50% or more | up to 10% of the round
---|---|---|---|---|---|---|---|---|---|---|---|---
0 to 2 | +0.004 | +0.023 | -0.001 | -0.001 | -0.003 | +0.003 | +0.004 | +0.006 | +0.002 | -0.008 | -0.000 | +0.013
2 to 8 (search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
8 to 20 | -0.021 | · | · | · | · | · | · | · | · | · | · | -0.029
20 to 40 | -0.059 | · | -0.022 | · | · | · | · | · | · | · | -0.107 | -0.042
exactly 0 (v2) | +0.001 | +0.020 | -0.001 | +0.001 | -0.040 | -0.003 | -0.004 | +0.001 | +0.017 | +0.013 | -0.005 | +0.007
matches | 97,711 | 22,327 | 43,686 | 21,663 | 10,035 | 23,647 | 38,831 | 19,516 | 15,717 | 8,455 | 44,403 | 44,853

buffer_ticks | all | 300 or 400 | 500 | 600 or 700 | other shapes (50, 300, 1800) | announced | not told | told 500, false | told 500, true | 20 to 30% | 50% or more | up to 10% of the round
---|---|---|---|---|---|---|---|---|---|---|---|---
0.2 to 0.45 | -0.014 | +0.003 | -0.035 | +0.020 | -0.032 | -0.006 | -0.006 | +0.006 | -0.067 | +0.049 | -0.039 | +0.000
0.45 to 0.8 (search) (v2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
0.8 to 1.2 | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied
1.2 to 2 | +0.000 | · | · | · | · | · | · | · | · | · | · | ·
matches | 97,711 | 22,327 | 43,686 | 21,663 | 10,035 | 23,647 | 38,831 | 19,516 | 15,717 | 8,455 | 44,403 | 44,853

ladder | all | 300 or 400 | 500 | 600 or 700 | other shapes (50, 300, 1800) | announced | not told | told 500, false | told 500, true | 20 to 30% | 50% or more | up to 10% of the round
---|---|---|---|---|---|---|---|---|---|---|---|---
0 (search) (v2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
1 | -0.001 | +0.005 | +0.005 | -0.008 | -0.031 | +0.016 | -0.005 | -0.010 | -0.006 | +0.018 | -0.005 | -0.000
matches | 97,711 | 22,327 | 43,686 | 21,663 | 10,035 | 23,647 | 38,831 | 19,516 | 15,717 | 8,455 | 44,403 | 44,853

reserve_factor | all | 300 or 400 | 500 | 600 or 700 | other shapes (50, 300, 1800) | announced | not told | told 500, false | told 500, true | 20 to 30% | 50% or more | up to 10% of the round
---|---|---|---|---|---|---|---|---|---|---|---|---
0.6 to 0.9 | +0.014 | +0.029 | -0.002 | +0.019 | +0.041 | +0.049 | -0.000 | +0.002 | -0.007 | +0.071 | +0.011 | +0.007
0.9 to 1.2 (search) (v2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
1.2 to 1.6 | -0.003 | +0.092 | -0.054 | +0.019 | +0.001 | +0.037 | -0.010 | +0.026 | -0.133 | +0.069 | +0.032 | -0.046
matches | 97,711 | 22,327 | 43,686 | 21,663 | 10,035 | 23,647 | 38,831 | 19,516 | 15,717 | 8,455 | 44,403 | 44,853

cash_reserve | all | 300 or 400 | 500 | 600 or 700 | other shapes (50, 300, 1800) | announced | not told | told 500, false | told 500, true | 20 to 30% | 50% or more | up to 10% of the round
---|---|---|---|---|---|---|---|---|---|---|---|---
0 to 0.02 (search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
0.02 to 0.1 | -0.000 | -0.000 | -0.001 | -0.002 | +0.017 | -0.036 | -0.008 | +0.029 | +0.019 | -0.145 | +0.018 | +0.003
0.1 to 0.3 | -0.038 | · | · | · | · | · | · | · | · | · | · | -0.072
exactly 0 (v2) | -0.016 | -0.007 | -0.021 | -0.030 | +0.047 | +0.003 | -0.035 | -0.001 | -0.006 | -0.022 | -0.003 | -0.028
matches | 97,711 | 22,327 | 43,686 | 21,663 | 10,035 | 23,647 | 38,831 | 19,516 | 15,717 | 8,455 | 44,403 | 44,853

scarce_fraction | all | 300 or 400 | 500 | 600 or 700 | other shapes (50, 300, 1800) | announced | not told | told 500, false | told 500, true | 20 to 30% | 50% or more | up to 10% of the round
---|---|---|---|---|---|---|---|---|---|---|---|---
0.05 to 0.1 | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied
0.1 to 0.16 (search) (v2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
0.16 to 0.3 | +0.001 | · | +0.000 | +0.024 | · | -0.027 | +0.002 | -0.012 | · | · | -0.011 | -0.015
matches | 97,711 | 22,327 | 43,686 | 21,663 | 10,035 | 23,647 | 38,831 | 19,516 | 15,717 | 8,455 | 44,403 | 44,853

flow_deadband | all | 300 or 400 | 500 | 600 or 700 | other shapes (50, 300, 1800) | announced | not told | told 500, false | told 500, true | 20 to 30% | 50% or more | up to 10% of the round
---|---|---|---|---|---|---|---|---|---|---|---|---
0.02 to 0.05 | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied
0.05 to 0.1 (search) (v2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
0.1 to 0.2 | -0.016 | -0.023 | -0.001 | -0.032 | · | +0.011 | -0.021 | -0.046 | · | · | +0.006 | -0.030
matches | 97,711 | 22,327 | 43,686 | 21,663 | 10,035 | 23,647 | 38,831 | 19,516 | 15,717 | 8,455 | 44,403 | 44,853

Selling price and rating switches, by field and supply:

price_mult | all | blind | hostile | mirror | mixed | pressure | weak | ample (over 1.5) | balanced | scarce (under 0.8)
---|---|---|---|---|---|---|---|---|---|---
0.9 to 0.96 | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied
0.96 to 1 (search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
1 to 1.04 | +0.009 | +0.045 | +0.024 | +0.038 | -0.005 | +0.006 | -0.034 | -0.005 | +0.017 | +0.006
1.04 to 1.1 | -0.050 | · | · | · | · | · | · | · | · | ·
exactly 1 (v2) | +0.006 | -0.029 | +0.046 | +0.025 | +0.010 | +0.013 | -0.060 | +0.010 | +0.020 | -0.056
matches | 97,711 | 13,950 | 9,880 | 13,589 | 21,478 | 29,074 | 9,740 | 28,490 | 51,241 | 17,980

build_discount | all | blind | hostile | mirror | mixed | pressure | weak | ample (over 1.5) | balanced | scarce (under 0.8)
---|---|---|---|---|---|---|---|---|---|---
0 to 0.06 | +0.039 | -0.063 | +0.012 | +0.008 | +0.098 | +0.044 | +0.045 | +0.031 | +0.030 | +0.047
0.06 to 0.12 | -0.000 | -0.009 | +0.052 | +0.027 | +0.002 | -0.019 | -0.012 | +0.026 | +0.001 | -0.048
0.12 to 0.2 (search) (v2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
0.2 to 0.3 | -0.014 | · | · | · | · | +0.058 | · | -0.077 | -0.001 | ·
matches | 97,711 | 13,950 | 9,880 | 13,589 | 21,478 | 29,074 | 9,740 | 28,490 | 51,241 | 17,980

build_horizon | all | blind | hostile | mirror | mixed | pressure | weak | ample (over 1.5) | balanced | scarce (under 0.8)
---|---|---|---|---|---|---|---|---|---|---
60 to 120 | -0.004 | -0.060 | -0.047 | -0.070 | +0.024 | +0.038 | +0.023 | +0.029 | -0.017 | -0.037
120 to 240 (search) (v2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
240 to 400 | +0.012 | · | · | · | +0.052 | +0.088 | · | +0.009 | -0.001 | ·
matches | 97,711 | 13,950 | 9,880 | 13,589 | 21,478 | 29,074 | 9,740 | 28,490 | 51,241 | 17,980

harvest_ticks | all | blind | hostile | mirror | mixed | pressure | weak | ample (over 1.5) | balanced | scarce (under 0.8)
---|---|---|---|---|---|---|---|---|---|---
10 to 25 | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied
25 to 50 (search) (v2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
50 to 100 | -0.018 | · | · | · | -0.046 | -0.065 | · | -0.017 | +0.019 | ·
matches | 97,711 | 13,950 | 9,880 | 13,589 | 21,478 | 29,074 | 9,740 | 28,490 | 51,241 | 17,980

dump_ratio | all | blind | hostile | mirror | mixed | pressure | weak | ample (over 1.5) | balanced | scarce (under 0.8)
---|---|---|---|---|---|---|---|---|---|---
0.4 to 0.55 | +0.008 | +0.022 | +0.058 | -0.001 | -0.013 | +0.019 | +0.036 | -0.002 | +0.001 | +0.041
0.55 to 0.7 (search) (v2) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
0.7 to 0.85 | -0.010 | +0.006 | -0.013 | -0.023 | -0.004 | -0.013 | +0.003 | -0.004 | -0.020 | +0.008
matches | 97,711 | 13,950 | 9,880 | 13,589 | 21,478 | 29,074 | 9,740 | 28,490 | 51,241 | 17,980

rating_value_ticks | all | blind | hostile | mirror | mixed | pressure | weak | ample (over 1.5) | balanced | scarce (under 0.8)
---|---|---|---|---|---|---|---|---|---|---
30 to 70 | tied | tied | tied | tied | tied | tied | tied | tied | tied | tied
70 to 130 (v2) | +0.016 | -0.010 | -0.052 | -0.002 | +0.020 | **+0.055** | -0.015 | +0.010 | -0.005 | +0.083
130 to 250 (search) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0
matches | 97,711 | 13,950 | 9,880 | 13,589 | 21,478 | 29,074 | 9,740 | 28,490 | 51,241 | 17,980

## Where the best group still loses

The worst 5% of the best group's matches by score: 561 of 11,220. Their score is 0.49 or lower (1.0 = level with the best rival).

- outposts in these matches (0 / 1 / 2): 0% / 7% / 93%
- v2 on the same cases: mean score 0.34; v2 clearly better (by 0.1 or more) in 28%; v2 also in its own bottom range in 75% (the case is hard for everyone)
- mean rank 9.1; mean auction spend 78,669 against 76,394 overall

Situations that are over-represented (first) or nearly absent (last) among the worst 5%:

situation | level | share of the worst 5% | share of all | how much more often | matches (worst / all)
---|---|---|---|---|---
longest contract | 20 to 30% | 30% | 9% | ×3.4 | 167 / 993
starting cash | 200,000 | 16% | 5% | ×2.9 | 89 / 608
field | mirror | 7% | 2% | ×2.9 | 40 / 279
map settings | varied | 71% | 25% | ×2.8 | 397 / 2,787
starting cash | 50,000 | 15% | 6% | ×2.6 | 86 / 650
map type | tiny_shelves | 20% | 8% | ×2.5 | 110 / 885
rivals' auction pressure (set) | low | 24% | 12% | ×2.0 | 134 / 1,315
auction heat met | over 30,000 | 23% | 11% | ×2.0 | 127 / 1,262
slice | other shapes | 18% | 9% | ×1.9 | 99 / 1,027
round length | other shapes (50, 300, 1800) | 18% | 9% | ×1.9 | 99 / 1,027
rivals' price pressure (set) | medium | 20% | 11% | ×1.9 | 115 / 1,231
rivals' drill pressure (set) | high | 20% | 11% | ×1.8 | 114 / 1,272
map type | no_overlap | 14% | 8% | ×1.7 | 78 / 918
rivals' drill pressure (set) | medium | 18% | 12% | ×1.5 | 100 / 1,299
map type | one_supplier | 12% | 8% | ×1.5 | 67 / 891
supply on the map | scarce (under 0.8) | 29% | 19% | ×1.5 | 162 / 2,164
what we know of the length | told 500, false | 27% | 19% | ×1.5 | 154 / 2,095
map type | few_outposts | 3% | 8% | ×0.4 | 18 / 855
map type | abundant_supply | 4% | 11% | ×0.4 | 25 / 1,213
what we know of the length | told 500, true | 6% | 15% | ×0.4 | 34 / 1,688
map settings | known | 29% | 75% | ×0.4 | 164 / 8,433
field | weak | 0% | 15% | ×0.0 | 0 / 1,738

## The final stage so far

Early numbers: 16,210 final matches when this was written; the stage runs until Saturday morning and the order below can still change. Every strategy plays the same cases; both differences are on the same case, to the v2 genome and to the consensus genome.

Final cases by field: pressure 386, blind 129, weak 129, hostile 128. A field type missing here is not tested by the final stage at all.

strategy | id | matches | mean score | against v2 | against the consensus | 0 / 1 / 2 outposts | mean rank
---|---|---|---|---|---|---|---
proven 5 | `gdf4842fe51` | 772 | 1.608 | +0.091 ± 0.024 | +0.011 ± 0.020 | 0% / 4% / 96% | 1.7
proven 7 | `gd9e959e441` | 772 | 1.600 | +0.083 ± 0.021 | +0.003 ± 0.012 | 0% / 4% / 96% | 1.6
consensus, bid_timing v2 | `g134db20d2c` | 772 | 1.599 | +0.082 ± 0.022 | +0.003 ± 0.006 | 0% / 4% / 96% | 1.6
consensus | `g11adb8ebed` | 772 | 1.597 | +0.080 ± 0.021 | reference | 0% / 4% / 96% | 1.6
consensus, ladder 0 | `g92b1d7394f` | 772 | 1.596 | +0.079 ± 0.020 | -0.001 ± 0.010 | 0% / 4% / 96% | 1.6
proven 1 | `g3805cc8384` | 772 | 1.594 | +0.077 ± 0.022 | -0.002 ± 0.013 | 0% / 4% / 96% | 1.6
consensus, no cap | `g777d4ed727` | 772 | 1.594 | +0.077 ± 0.022 | -0.003 ± 0.006 | 0% / 4% / 96% | 1.7
edge_refinance_portfolio (fixed policy) | `f:edge_refinance_portfolio` | 772 | 1.589 | +0.072 ± 0.021 | -0.008 ± 0.022 | 0% / 4% / 96% | 1.6
edge_portfolio (fixed policy) | `f:edge_portfolio` | 772 | 1.589 | +0.072 ± 0.021 | -0.008 ± 0.021 | 0% / 4% / 96% | 1.6
consensus, duration_goal 32 | `g10c358abe6` | 772 | 1.588 | +0.071 ± 0.020 | -0.009 ± 0.006 | 0% / 4% / 96% | 1.6
edge_selective_twin_ladder (fixed policy) | `f:edge_selective_twin_ladder` | 772 | 1.588 | +0.071 ± 0.021 | -0.009 ± 0.022 | 0% / 4% / 96% | 1.6
proven 6 | `g6108f088f3` | 772 | 1.578 | +0.061 ± 0.021 | -0.019 ± 0.016 | 0% / 4% / 96% | 1.7
proven 4 | `g618c32aca0` | 772 | 1.576 | +0.059 ± 0.021 | -0.021 ± 0.017 | 0% / 4% / 96% | 1.8
proven 2 | `g4ba641db43` | 772 | 1.575 | +0.058 ± 0.020 | -0.022 ± 0.018 | 0% / 4% / 96% | 1.7
proven 3 | `ge22c124bc5` | 772 | 1.570 | +0.053 ± 0.022 | -0.027 ± 0.020 | 0% / 4% / 96% | 1.8
rival_best (fixed policy) | `f:rival_best` | 771 | 1.555 | +0.039 ± 0.028 | -0.041 ± 0.029 | 0% / 4% / 96% | 1.7
ours_v2 (fixed policy) | `f:ours_v2` | 772 | 1.527 | +0.010 ± 0.009 | -0.069 ± 0.023 | 0% / 4% / 96% | 1.9
v2 house policy | `g5e3b26394a` | 772 | 1.517 | reference | -0.080 ± 0.021 | 0% / 4% / 96% | 1.9
blind_sol (fixed policy) | `f:blind_sol` | 771 | 0.696 | -0.821 ± 0.045 | -0.900 ± 0.045 | 0% / 4% / 96% | 5.0
blind_astra (fixed policy) | `f:blind_astra` | 772 | 0.650 | -0.867 ± 0.046 | -0.946 ± 0.045 | 0% / 3% / 97% | 5.8
blind_opus (fixed policy) | `f:blind_opus` | 772 | 0.363 | -1.154 ± 0.052 | -1.234 ± 0.050 | 0% / 34% / 66% | 10.7

Invasion: one copy of a strategy among 19 copies of another (2,295 matches so far, a handful per pair: weak). Ratio = its net worth over the best of the 19.

the one | the 19 | matches | ratio | 0 / 1 / 2 outposts | mean rank | auction spend, median
---|---|---|---|---|---|---
consensus | consensus | 64 | 0.43 | 11% / 44% / 45% | 8.0 | 7
consensus, no cap | consensus | 64 | 0.43 | 0% / 55% / 45% | 8.3 | 14
edge_portfolio | consensus | 63 | 0.32 | 0% / 95% / 5% | 10.0 | 11
ours_v2 | consensus | 64 | 0.44 | 0% / 67% / 33% | 8.1 | 11
proven 1 | consensus | 64 | 0.09 | 94% / 5% / 2% | 14.5 | 0
proven 2 | consensus | 64 | 0.32 | 0% / 95% / 5% | 10.6 | 8
consensus | consensus, no cap | 64 | 0.42 | 14% / 41% / 45% | 8.0 | 7
consensus, no cap | consensus, no cap | 64 | 0.42 | 11% / 44% / 45% | 7.9 | 7
edge_portfolio | consensus, no cap | 63 | 0.34 | 0% / 95% / 5% | 10.3 | 11
ours_v2 | consensus, no cap | 64 | 0.47 | 0% / 67% / 33% | 8.3 | 11
proven 1 | consensus, no cap | 64 | 0.09 | 94% / 5% / 2% | 14.5 | 0
proven 2 | consensus, no cap | 64 | 0.36 | 0% / 95% / 5% | 10.1 | 8
consensus | edge_portfolio | 64 | 0.52 | 0% / 77% / 23% | 7.6 | 53,047
consensus, no cap | edge_portfolio | 64 | 0.52 | 0% / 77% / 23% | 7.6 | 53,742
edge_portfolio | edge_portfolio | 63 | 0.43 | 2% / 86% / 13% | 9.1 | 76,513
ours_v2 | edge_portfolio | 63 | 0.57 | 2% / 44% / 54% | 6.6 | 50,148
proven 1 | edge_portfolio | 64 | 0.48 | 0% / 91% / 9% | 7.8 | 53,192
proven 2 | edge_portfolio | 64 | 0.58 | 0% / 58% / 42% | 6.8 | 54,104
consensus | ours_v2 | 64 | 0.46 | 0% / 84% / 16% | 8.0 | 54,748
consensus, no cap | ours_v2 | 64 | 0.47 | 0% / 84% / 16% | 7.6 | 54,908
edge_portfolio | ours_v2 | 63 | 0.38 | 0% / 92% / 8% | 9.1 | 58,854
ours_v2 | ours_v2 | 63 | 0.42 | 0% / 83% / 17% | 8.7 | 65,229
proven 1 | ours_v2 | 64 | 0.47 | 0% / 84% / 16% | 8.0 | 54,407
proven 2 | ours_v2 | 64 | 0.52 | 0% / 83% / 17% | 7.1 | 55,282
consensus | proven 1 | 64 | 0.64 | 0% / 5% / 95% | 4.6 | 14
consensus, no cap | proven 1 | 64 | 0.64 | 0% / 5% / 95% | 4.6 | 14
edge_portfolio | proven 1 | 63 | 0.30 | 0% / 95% / 5% | 9.8 | 11
ours_v2 | proven 1 | 64 | 0.41 | 0% / 66% / 34% | 8.8 | 11
proven 1 | proven 1 | 64 | 0.41 | 11% / 45% / 44% | 7.7 | 5
proven 2 | proven 1 | 64 | 0.30 | 0% / 95% / 5% | 9.8 | 8
consensus | proven 2 | 64 | 0.30 | 6% / 91% / 3% | 12.1 | 74,692
consensus, no cap | proven 2 | 64 | 0.28 | 0% / 95% / 5% | 13.1 | 96,369
edge_portfolio | proven 2 | 63 | 0.32 | 0% / 95% / 5% | 11.3 | 11
ours_v2 | proven 2 | 63 | 0.42 | 0% / 78% / 22% | 9.4 | 11
proven 1 | proven 2 | 64 | 0.31 | 6% / 91% / 3% | 11.7 | 73,840
proven 2 | proven 2 | 64 | 0.43 | 2% / 86% / 12% | 9.4 | 93,221

## What these matches cannot say

Counted from the rows (the rest of this question is in the reading at the top):

- Pressure actually met, 64 combinations of auction, drill and price pressure: 52 met by some strategy, 21 met 30 times or more by the best group.
- Never met by anyone (12): auction low, drills high, prices low; auction low, drills high, prices medium; auction low, drills high, prices high; auction low, drills high, prices extreme; auction low, drills extreme, prices low; auction low, drills extreme, prices medium; auction low, drills extreme, prices high; auction low, drills extreme, prices extreme; auction medium, drills extreme, prices extreme; auction extreme, drills high, prices extreme; auction extreme, drills extreme, prices high; auction extreme, drills extreme, prices extreme.
- Met fewer than 30 times by the best group: 43 combinations; how many of them hold each level (16 = every combination with that level is thin): auction low 16, drills extreme 16, drills high 14, prices extreme 13, prices low 11, auction medium 11, prices medium 10, prices high 9, drills medium 9, auction extreme 9, auction high 7, drills low 4.
- Best group's matches by field: pressure 5,220, blind 1,813, weak 1,738, hostile 1,716, mixed 454, mirror 279.
- Best group's matches by map settings: known 8,433, varied 2,787.
- Best group's matches by slice: Sunday shape 10,193, other shapes 1,027.
- Best group's matches by round length: 500 4,873, 300 or 400 2,747, 600 or 700 2,573, other shapes (50, 300, 1800) 1,027.
- Best group's matches by what we know of the length: not told 4,580, announced 2,857, told 500, false 2,095, told 500, true 1,688.
- Best group's matches by lot seconds: 10 5,660, 3 2,835, 5 2,725.
- Best group's matches by longest contract: up to 10% of the round 5,227, 50% or more 5,000, 20 to 30% 993.
- Best group's matches by starting cash: 100,000 9,962, 50,000 650, 200,000 608.
- Best group's matches by map type: many_small_zones 1,224, abundant_supply 1,213, scarce_supply 934, no_overlap 918, one_supplier 891, tiny_shelves 885, high_overlap 876, default_like 876, huge_shelves 874, few_outposts 855, cheap_vs_expensive_suppliers 842, few_big_zones 832.
- Best group's matches by auction heat met: 10,000 to 30,000 7,560, 1,000 to 10,000 2,396, over 30,000 1,262, lots under 1,000 2.
- Best group's matches by free drill capacity met: over 60% 10,504, 30 to 60% 558, 10 to 30% 155, under 10% 3.
- Best group's matches by cheapest rival next door: 40 to 60% of top price 3,719, none or dear 3,192, 25 to 40% 2,805, under 25% 1,504.

