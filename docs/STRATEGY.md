# The Spice Rush: rules map and strategy

Status: analysis on 2026-12-04. No bot code written against it yet.
Source: the organisers' kit (`SpiceRush`), read from the engine code and checked with five scripted matches on the local server.
Every endpoint, field, error and limit is listed in `API-AND-DATA.md`.
"Verified" below means seen in a real local match, to the exact number.

## Known for Sunday (from the organisers, 4 Dec)

**Mentors' answers, 4 Dec 18:02–18:14 (newer; where the points below differ, these win):**
- The final maps have **exactly 40 outposts**, at most 2 per team. With 20 teams that is 40 slots for 40 outposts: nobody has to end without one, and near the end only the teams with a free slot can still bid.
- Round length: "probably around 500 ticks, do not rely on it". The bot must work with a length it is not told.
- Auction lot: "probably 10 seconds, do not rely on it" (the code's default; the bot reads it from `auctionSettings` before the auction). 40 lots of 10 seconds is almost 7 minutes of auction.
- Players will **not** see rivals' prices or stock, only the rating; the setting that would allow it stays off. Only the readings that work with every flag off count (below, "Readable with every flag off").

**Announced API change, 4 Dec evening:** `/game/state` will list, for every zone, the ids of its outposts: `zones[].storeIds`, a list of numbers that match `stores[].id`. Published in the kit on 4 Dec (commit `82f6e7e`, one file changed) and read from the code: every zone of the current map carries `storeIds`, the ids of all outposts standing in it, sold or not, in any phase; an outpost that stands in several zones is listed in each. Three things to respect when reading it: the list has no promised order; the answer follows the map of the selected game, and with no game selected the server answers with its Default map, so the map is stored under `mapId` and read again when `mapId` or the round changes; a zone list that is empty or names an id missing from `stores[].id` counts as "not there" and the fallbacks apply.
- What it gives: the whole map (which outposts share which zone) from the first call, already in the lobby and on any map. Until now that was only certain lot by lot, from `zoneNames` when a lot opened, unless `/game/map` happened to serve the map.
- Every team gets it. Expect rivals to value outposts better and the best outposts (alone in a zone, large population) to cost more.
- Measured the same evening (`tools/storeids_impact.py`, 60 Sunday-shaped train matches played in four worlds, our current bot): when every bot knows the map we end at 4.65 M net worth on average and win 75% of the matches; when we do not know it, 2.9 M and 43%, whether the rivals know it or not; when only we know it, 5.14 M and 82%. So knowing the map is worth about 1.7 M to our bot, and rivals knowing it too costs us about 0.5 M. The change removes the larger risk. Limits: the rivals are our own models, and our bot's play without a map was never tuned.
- The simulator and both atlases always gave every bot the map before the auction, so their results describe the game as it will now be played. Nothing has to be re-run.

- 20 teams, one bot per team. About 38 outposts on the map, at most 2 per team. So 40 slots for 38 outposts: nearly every outpost will be sold, and if 19 teams take two each, the last team gets none.
- **About 500 ticks per round** (a round should last about 20 minutes; a playing tick will probably stay 2 seconds). Treat 400–600 as possible. With the kit's 10% rule the longest contract is then about 50 ticks.
- **The auction is sequential: one outpost at a time, a few seconds each**, 2–3 minutes in total (so about 3–5 seconds per outpost; with the 500 ms bid cooldown that is 6–10 bid attempts per outpost at most).
- **Three independent rounds on three different maps.** Every round starts again with a lobby, 100,000 credits, a new auction and new contracts. Only the team key stays. The net worth of the three rounds is added up.
- The server is reached over the internet: one URL and one key per team. Expect real network delay (measure it on Sunday before the first round).
- **All 20 teams play in the same game** in every round, no groups (owner, 4 Dec). Plan for one key per team: a second key is only likely if the first breaks, so no separate dashboard stream.
- **Everything a player key can read or work out about rivals may be used as a tactic** (owner's decision, 4 Dec), the gaps in contract ids included. The hidden economy settings: use the values found in the code as the starting point and correct them from what the bot observes in the round.
- Still unknown: what a player can see about rivals (read the visibility flags from the API at run time), whether the hidden economy settings differ from the kit's, the maps.

## Rules for the live bot (owner, 5 Dec)

1. **No map known in advance.** Everything comes from `/game/state` in the lobby (zones, `storeIds`, populations, suppliers, `auctionSettings`), stored under `mapId` and read again when `mapId` or the round changes. No outpost, zone, id or count is written into the code; missing or odd fields fall back to the per-lot `zoneNames`. Tested so far on 36 kinds of map.
2. **No timing known in advance.** Round length, tick interval and lot length are measured, never assumed: the bid deadline is each lot's `endsAtEpochMs` minus the measured network delay; the tick interval is the spacing of tick events; the round can end at any tick, so contracts and stock never depend on a guessed end. Tested on rounds of 300 to 800 ticks and lots of 9 to 11 seconds; still to test: ticks faster or slower than 2 s, and network delay.
3. **Adapt between rounds.** Two layers. Automatic: after each round the bot writes what it saw (price paid for every outpost and when in the auction, who bid late, our rank and net worth, which teams look like copies of us) and the next round starts from that memory with simple if-rules (for example, raise the bid cap for the best outposts when round 1 sold them above it). By hand: `config/strategy.toml` is reread every tick, and two or three ready-made, tested settings (base, against copies, more aggressive) can be switched with one line between rounds, without a restart. Waiting on the organisers: how much time there is between rounds and whether a bot may be changed then.
4. **Goal: top 3 overall (owner, 5 Dec).** The pitch can lift us one place, so 2nd is as good as a win and 3rd is good. A challenger replaces the live bot only if, paired on the same games against it: its top-3 gain has a 95% interval above 0 on the strongest and copies fields; its top-2 rate is not lower; and it never ends a round with no outpost more often. That last check is absolute: one round without an outpost is a DNQ, and the competition ranks every DNQ house below all clean ones, so it rules out the top 3 for the whole day.

## What decides the standings

- Round score is cash + inventory value + refund value of live contracts. The game leaderboard sorts by score.
- The competition sums available round scores under the same competition label.
- A house starts by identifying, placing an accepted bid or winning an award. No start gives DNS. A starter with no award gets DNQ. An existing DSQ persists. The competition ranks each house by its worst classification (clean, DNQ, DNS, DSQ), then by descending total within that tier.
- The outpost purchase price is gone for good (no resale value).

## The engine, exactly

Tick order: deliveries from contracts already active → queue (expire, then activate) → expire active contracts → shopping → ratings → broadcast.

Demand per zone and participating owned outpost, including empty outposts. For one SKU with positive reservation price R:

    customers = round(population × rating / sum of ratings of participating owned outposts in the zone)
    pool      = round(customers × demandPerCustomer)            default 1.5
    willing   = round(pool × max(0, 1 − price / R))             R = k × mean scoped supplier list price for the SKU, k default 3
    sold      = min(stock, sum of willing across the outpost's zones)

- Customers are split by rating only. Price never moves buyers to a rival in the same tick; it only changes how many of *our* customers buy, and our rating.
- Unowned outposts get no customers, so fewer owned outposts in a zone means more customers each.
- No price set means price 0: the stock is given away. Verified.
- An outpost shares its shelf and rating across zones. Split each SKU's sales across zones in proportion to demand. With several SKUs, cap each zone's demand for the next SKU by the pool left after earlier sales.

Rating per tick (defaults: start 3.0, range 0.5 to 5.0). Local changes matched to 4 decimals:

    fulfilled = all outpost sales / sum over zones of min(pool, sum of willing across SKUs)
    F = (fulfilled − target) × rewardScale    if fulfilled ≥ target
    F = −(target − fulfilled) × penaltyScale otherwise
    delta = F + Σ (units sold in zone/SKU / all outpost sales) × γ × (1 − price / zoneAvg)
    rating = min(maxRating, max(minRating, rating + delta))

- Sum only sales where at least two distinct outposts sold that SKU in the zone and zoneAvg > 0. The average is weighted by units and includes our sales. Two outposts under the same owner count.
- Zero total demand freezes rating. With positive demand and zero sales only F applies. Defaults are target 0.8, rewardScale 0.02, penaltyScale 0.05 and γ = 0.05.
- If all sales face one qualifying average at one price and γ > 0, the neutral price/zoneAvg before clamping is 1 + F/γ. With defaults it is 1.08 at full fill, 1 at 80% fill and 0.70 at 50% fill.

Contracts:

- Only in PLAYING. Cost = offer × quantity × duration, paid at signing. Offer ≥ listed price.
- A contract signed at tick s for D ticks expires at e = s+D. Earliest activation is s+1. If it activates at a < e, deliveries run from a+1 through min(e,T), where T is the last playing tick. Each delivery needs shelf space.
- D=1 never delivers. It can be cancelled during s or retain queued refund value if play ends during s.
- A drill tries queued offers highest first, then lowest contract ID. Client send order can differ from ID order. It skips any request that cannot fit in full and tries the next. Waiting uses up delivery time.
- A contract still QUEUED at its endTick expires with no refund. Verified: 100% lost.
- Cancellation returns the remaining basis minus the floored penalty. At the default 20%, a basis of 32 returns 26. Natural expiry credits zero.
- Deliveries above free shelf space are discarded, still paid.
- Maximum duration L = max(1, min(T, floor(T × f))). Here T is the configured game length. The game sets f, default 0.1. All five archived review runs used 0.5.

Auction:

- Each outpost is offered once. First price. The round has a hard deadline with no extension; a bid 250 ms before the end was accepted. Verified.
- Admission requires an open round, eligibility, a free slot, a legal bid above the current high and enough cash. Equal bids are rejected. At close the server scans all saved bids by amount descending, then time ascending, until an eligible bidder can pay.
- The leader cannot raise. The default 500 ms cooldown starts at bid admission. Later body or game-rule failures spend that slot. Default ownership cap is 2.
- Bid, contract POST, contract DELETE and price writes return an empty 200. Submission sends no event. A private `contracts` snapshot on stream connect or cancellation can show a queued ID before the next tick.
- Ownership changes only when the round closes.
- `/leaderboard` gives cash for the selected game's participants. `/game/state` gives the selected stores' owners.
- At least max(0, stores − teams × cap) outposts stay vacant. At 20 teams with two slots each, all 24 Default outposts can sell. With 60 outposts at least 20 stay vacant. Late bids and clearing prices depend on earlier awards.
- Membership (which outposts stand in which zone): read `zones[].storeIds` from `/game/state` (announced 4 Dec, see the top). `zoneNames` at OPEN and `zone-stats` on play ticks confirm it. Only when the field is missing: `/game/map` if it serves the map, otherwise learn it lot by lot. Matching the bundled Default assets by name is dropped: uploads can rename entities.

What the API does not tell us: round length, tick interval, demandPerCustomer, k. Rivals' prices and stock are hidden by default.

## Rules the reviews added

- Write b = quantity × offer and h = penaltyPercent/100. Queued basis B is bD before e and zero when due. Active B = b × max(0, D − (now − a)). With prompt activation a=s+1 this counts e−now+1 ticks. Refund = max(0, min(bD, B − floor(hB))). (ContractRefundCalculator.java:9–24)
- At T, add the cancellation value of each live QUEUED or ACTIVE contract. With prompt activation, e=T expires after delivery, while e=T+1 retains two ticks of basis at T. (SimulationEngine.java:138–148,331–344, ScoringService.java:66–76, ContractRefundCalculator.java:14–24)
- Each leftover unit is worth the cheapest scoped supplier list price for its SKU, or zero without a matching supplier. (ScoringService.java:58–65,156–162)
- A queued contract reaching e expires before activation. Its entire prepayment is lost. (SimulationEngine.java:299–311, ContractRefundCalculator.java:9–13)
- Split a SKU's available units across zones in proportion to demand, floor each share, then assign leftover units by largest remainder and lowest zone ID on ties. (SimulationEngine.java:411–415,429–439,483–505)
- Java rounds nonnegative customers, pool and willing counts at each step with `Math.round`. Half rounds up, so 202.5 becomes 203. (SimulationEngine.java:393–398,429–435)
- DNS ranks below DNQ. The competition uses the worst classification across its rounds. (GameService.java:1013–1035,1045–1062)
- `usedCapacity` counts ACTIVE reservations. Optional `queuedQuantity` sums waiting quantities and reveals no offer priority. (GameController.java:186–205, SimulationEngine.java:316–323)
- Default limits per team are 256 live (QUEUED + ACTIVE) and 5,000 stored including terminal contracts since reset. (SecurityProperties.java:27–28, ContractService.java:98–107, GameStateService.java:198–205)

## Findings that give an edge

1. Normal final settlement starts PLAYING without a transition tick. The local tick-0 window measured 0.27 s to 1.5 s. A tick-0 order that fits and survives to tick 1 can deliver at tick 2. Waiting for the tick-1 event moves the earliest delivery to tick 3. Tick 1 can take the lock before any client order.
2. Prices can be set during AUCTION once the outpost is ours. A legal price that makes rounded willingness zero in every supplied SKU and zone freezes rating. In our run we stayed at 3.00 while empty rivals with demand fell from 3.00 to 2.96, then by 0.04 per tick.
3. Given settings and stock, demand can be computed at each legal integer price from 1 to 1,000,000. Check each supplied SKU. A legal price may still leave positive demand on an empty shelf.
4. The duration error prints L alone. With known f=0.1, L=5 permits T=50…59 and L=1 permits T=1…19.
5. Two price observations constrain intervals for demandPerCustomer and k. Demand per customer enters the rounded pool. A sellout gives only a lower bound on willingness.
6. An unclamped rating change can reveal one qualifying average if fulfillment, positive γ and the qualifying sale weights are known and the price signal determines that average.
7. Public cash, slots and maxBid bound a rival's bid. The last OPEN high can lag. At settlement earlier awards can change who can pay or still has a slot.
8. In one match a rival's price of 1 was recovered as 1.00. Unknown rival fulfillment, multiple qualifying averages or a clamped rating can prevent recovery.
9. For aligned sales at one known positive price, units = Δrevenue / price. Free units leave no receipts. During PLAYING, Δrevenue − Δcash equals prepayments less cancellation refunds.
10. The local over-balance trial sent 9.9 ms before the deadline returned 400 `INSUFFICIENT_FUNDS` and used a bid slot. It passed the first clock check. An affordable bid also needs a second check strictly before the deadline, just before save.
11. Working capital depends on the orders. At quantity 96, offer 19 and D=5, one line prepays 9,120 and two prepay 18,240 before replacements.
12. Stock is valued at the cheapest listed supplier for the SKU. Activation delay and discarded overflow raise cost per delivered unit. Only contracts still live at T carry refund value.

## What we can read about rivals (API dissection, 4 Dec)

Checked on a local server with all visibility flags off and all on; details and proofs in `docs/reviews/api-dissection.md`. Whether each reading earns credits is measured by the atlas; this section fixes what the live bot must record and must never do.

Readable with every flag off:
- Every team's cash, revenue and score each tick. Revenue change minus cash change is its contract spend, exact. With the change in each drill's used capacity one tick later, the spend splits into units, price and length, so we know when that capacity frees up.
- Every outpost's rating each tick. A fall of exactly 0.040 means an empty shelf; a rise of exactly 0.004 means full supply. An empty rival in our zone sends its customers to us next tick.
- In the auction: the leader, the high bid, each team's cash and how many outposts it holds. A leader that already holds 2 cannot win; do not raise against it.
- A frozen row with falling ratings is a dead bot.

Readable only when the organisers switch a flag on (the bot reads the flags from the first `/game/state` and `/suppliers`, before the auction, and changes mode by itself): rival prices and shelf stock, revenue per outpost, which drill feeds which outpost, queued units per drill.

Rules for the live bot:
- One stream per key. A second stream on our key (the player console, a second copy of the bot) silently closes the first. Never open the console with our key on Sunday.
- A 500 with an empty body on `/stream` is the reconnect limit (12 per minute): wait 60 s. Send no `Accept` header.
- A queued order that never activates is lost in full (45,068 in the test). Check the private `contracts` frame every tick.
- On a lot that closes as FALLBACK or NO_WINNER the named leader is not the owner; read the owner.
- Record every frame with its arrival time to a file (about 4 reads per tick on top of the stream). It is also pitch material.
- The gaps in contract ids count every order the other teams placed between two of ours, queued ones included. Owner's decision (4 Dec): use it, like every other reading. Limits stay as before: our own key only, normal player endpoints, no flooding.

## Round length changes everything

Directional only. `sim/`, the exact engine replica, supersedes this `tools/zone_sim.py` table. The one-zone script rounds ties to even, truncates R, fixes unit cost at 19.8 and assumes full supply from tick 1, fixed rivals and a harvest chosen in hindsight.

| Rivals price at | 50 ticks | 300 ticks | 1,800 ticks |
|---|---|---|---|
| 26 (fixed-price rival), we hold monopoly price 43 | 67k | 159k | 507k |
| 26, we follow the zone average and harvest at the end | 67k | 273k | 1,567k |
| 43, we hold 43 | 80k | 480k | 2,881k |
| 43, we undercut at 35 | 74k | 542k | 5,148k |

- Short round (about 50 ticks): rating hardly moves. Monopoly price from the first tick. (to revisit: the directional table assumes full supply from tick 1 and does not establish a crossover)
- Long round (300+ ticks): rating share is the game. A floor rating of 0.5 and a cap rating of 5 give simultaneous stores a 10:1 weight ratio. Raising our own rating also increases the zone denominator.
- The model suggests roughly 1,300 to 2,000 per tick for one outpost in these scenarios. Earnings and the 50/300-tick crossover need tournament measurements.

The Go reference bot defaults to quantity 10 for 20 ticks at list. It truncates 1.2 × the selected list price for its shelf price. D=20 fails at the practice limit L=5. The README's example game is 1,800 ticks at 500 ms (15 minutes). Sunday's length is not announced.

## Speed

A fair lock serialises annotated operations, including ticks, writes, team identification and stream registration. Ordinary reads bypass it. A live tick counter can lead committed rows. Local times were 5 to 7 ms per contract, price or bid, 2 to 4 ms for a small read and 7 to 10 ms for `/game/state`.

- The client's share of a local call measured well under 1 ms. Venue latency still needs measurement. Run the bot as close to the server as possible (on Sunday: the laptop on the venue network, by cable if offered), keep connections open, send the most important request first, send few requests.
- Order within a tick interval matters. A cancellation can fund a later order. The last price set for each SKU applies at shopping. Timing also matters in the following cases:
  1. The start of PLAYING. Equal offers use contract ID order. The Default cheapest drill has 593 units per tick. Its share of actual sales depends on awards and demand. The opening policy sends the first contracts repeatedly from just before the last auction round closes. (to revisit: AUCTION rejections consume request and write tokens, each successful POST prepays a separate line, and a timeout can hide success)
  2. The auction deadline. A late bid is lost. An early high bid can become visible to rivals at the next processed poll.
  3. Equal bids. Admission requires beating the high. The first bid at a shared hard ceiling can secure the lead. Never bid a round number. (to revisit: a shared hard ceiling can make a round number worth bidding first)
- With 20 houses reacting to the same tick event, requests queue on the lock. With 500 ms ticks a slow or chatty bot can miss a tick. Decisions for the next tick are computed ahead and sent at once; unchanged prices are not re-sent.
- Team credential checks from one socket IP share a 4,000/s budget, including missing or invalid keys. If all houses sit behind the venue's address, one spamming bot can cause 429 answers for everyone. The bot must stay correct when a request is refused: re-send what matters, never assume it went through. (to revisit: reconcile an uncertain contract POST before retrying)

### The clock of the server (measured 4 Dec, `tools/probe_timing.py`)

Auction start schedules the auction check (250 ms here) and the play tick. Each timer advances from its own previous scheduled time. The tick returns early until PLAYING. Lock waits and SSE delivery affect observed times.

- The first processed expiry check closes the lot and opens the next in the same transaction. The 250 ms gap seen with round lengths divisible by 250 ms is not fixed. Later OPEN events arrived 3 to 15 ms after opening locally. The first lot opens in the admin start transaction. Its first OPEN broadcast arrived about 260 to 280 ms later in our runs. Get the first round ID from OPEN or an ordinary stream-connect snapshot. `/game/state` gives phase and auction settings.
- The first processed check at or after the last deadline started PLAYING. Our prediction was 250 ms after the deadline. We measured 244 and 247 ms.
- We estimated the scheduler phase from round 2 and the 250 ms poll period. The predicted PLAYING-to-tick-1 gap was 161 ms. We measured 167 ms. Even a nominal gap of 0 to one tick interval gives no client a guaranteed turn before tick 1.
- A contract evaluated in PLAYING at tick 0 can activate at tick 1 if e>1 and the whole quantity fits on its turn. First possible delivery is tick 2. List price + 1 precedes list-price orders on the same queue pass. Equal offers use ascending contract ID.
- In our run three connections sent first contracts 2 ms apart starting 30 ms before predicted opening. The first was accepted 5 ms after PLAYING opened. Polling `/game/state` every 10 ms got in 23 ms after opening. Waiting for the tick-1 event missed that pass. Evaluation in AUCTION returns `WRONG_PHASE` and spends admitted request and write tokens. Each successful POST in PLAYING prepays a distinct contract, so each connection must carry a different contract we want. After a timeout, check the private snapshot before repeating the order.
- At tick 1 the opening shelves were empty. At default settings an empty store with positive demand loses 0.04 before clamping. The measured shield worked because rounded demand was zero across its supplied SKUs.

### Request limits (measured)

- The write bucket starts at 200 and refills continuously at 100/s. The first 429 came after 290 writes in 0.92 s. In 4 s, 599 passed. One write per 100 ms right after the burst always passed in this run. A write refused by the mutation bucket has already spent one token from the general 1,000/s request budget. Reads continued while general tokens were available.
- An admitted contract POST evaluated during AUCTION counts against both budgets and is rejected before any cash debit. The measured opening burst cost about 40 writes.
- An admitted bid starts the default 500 ms cooldown even if its body or game-rule checks fail. Rejections before the bid gate and cooldown denials leave the previous stamp alone. No repeated sending for bids.

## Hostile rivals

The upward price component is at most γ. At own share w>0 of units sold in a qualifying zone/SKU, its local lower bound is γ × (1−1/w) before weighting by the share of our store's sales. The final rating is clamped. Against a rival selling at 1 while we sold at 40, we measured −0.11 per tick for us and +0.05 for them. From 3.0, twenty ticks at −0.11 reach 0.8. The 0.5 floor is reached on tick 23 at that drift. The rival gave up about 3,300 revenue per tick.

- Defence, verified in that match: the shield price froze our rating by reducing total willing demand to zero. An empty store with positive demand still takes F(0). The alternatives are to go down with the zone average, or to keep selling only while the loss per tick is worth the profit.
- One tick exposed the dump in that match. Unknown fulfillment, sale weights, mixed averages or a clamp can hide it for longer.
- While shielded we get no price signal from our own sales. Rival revenue and rating alone can also hide the end of a dump.
- The same move is available to us against bots that never change their price (the reference bot never does). Whether it pays depends on the round length; it is one of the things to measure.

Rival types the bot must be measured against, on several maps and round lengths: the reference bot, a fixed monopoly pricer, a follower of the zone average, a dumper, a drill hoarder that pays above list, an auction whale that spends everything on the first good outpost, a late sniper, a random one, and a copy of our own bot. A rule only goes into the bot when it does not lose badly to any of them.

## Test rig

- Own maps: a map is a ZIP with four YAML files (`map.yaml`, `stores.yaml`, `zones.yaml`, `suppliers.yaml`), uploaded through the admin API. The kit does not include the generator, only its settings (3 outposts and 335 people per house, about 4 outposts per zone, 21% of outposts in two zones, 7 drills with total capacity 1.13 × demand, price 22 ± 20%). A small map maker with those settings gives as many different maps as needed, for any number of houses.
- At the minimum 500 ms interval, 1,800 ticks take 15 minutes on schedule. `sim/` is the exact engine replica. Its throughput, venue latency and the tournament crossover need measurements.
- The organisers' reference bot (Go) runs as one of the rivals. Go is not installed on the FLIK server yet.

## Strategy

Before the auction
- Read map, drills, auction settings. Build the map from `zones[].storeIds` in `/game/state` in the lobby; check it against `zoneNames` at every OPEN. Without the field, fall back to `/game/map`, then to lot by lot.
- Before every round: read `/game/state` again once the round's game is selected; keep the map only if `mapId` is the round's and every id in `storeIds` is in `stores[].id`. A map read earlier in the lobby can be the server's Default map.
- Value each outpost: population of its zones × expected share × profit per customer × expected ticks.

Auction
- Bid once, late: the leader cannot raise, so an early low bid only blocks our own better bid. The margin before the deadline is measured with risk-free probe bids in rounds we do not want. Exception: when our bid is the highest anyone can afford, bid first, because nobody can go above it. (to revisit: an over-balance trial spends a bid slot and reaches only the first of two deadline checks)
- No round numbers. (to revisit: a shared hard ceiling can make a round number worth bidding first)
- Prefer zones with few owned outposts; re-value every round from actual owners.
- Later rounds are cheaper and better informed. Spend most of the cash on two outposts and keep only the working capital needed for the first contracts. (to revisit: later prices depend on bidders and awards. Two lines at 96 × 19 × 5 need 18,240 before replacements)
- Never bid more than needed: the cap is the richest eligible rival's cash + 1. (to revisit: a legal bid must exceed the actual high within our own cash and bid limits. Settlement rechecks saved bids for eligibility, slots and funds)
- DNQ guard: with no outpost and few rounds left, bid to win at any price up to the cash limit.
- The moment an outpost is ours, set the shield price (at or above R) and keep it until the first delivery is on the shelf. (to revisit: verify zero rounded demand at a legal price for every supplied SKU. Price confirmed incoming stock before its delivery tick, since delivery and shopping share the lock)

Tick 0
- Send the first contracts from just before the last round closes until they are accepted; read the max duration (round length); split the order over the cheapest drills in small chunks. (to revisit: the error gives only L. Tick 1 can win the lock. AUCTION attempts spend tokens, each PLAYING success prepays another order, and a timeout needs reconciliation)
- Decide on contracts from the `contracts` event, not the `tick` event: a contract still QUEUED after its first tick is cancelled (80% back) and placed elsewhere. In a test match a house that left it queued lost 86,400 of its 100,000. (to revisit: before e the queued refund is bD − floor(h × bD). The order may still fit before e. Compare waiting with refund and alternative margin. After the pass at e−1 no chance remains)

Every tick
- Supply: keep deliveries equal to planned sales. Cheapest drill with free capacity first; pay 1 above list only when it wins a cheaper drill than the next alternative. Long durations once cash allows. Small chunks. A contract still queued after one tick is cancelled and re-placed. (to revisit: a waiting line may fit before e. Compare waiting with refund and alternative margin. Natural expiry releases active capacity after the queue pass)
- Price: best of [profit this tick + value of the rating change × ticks left], bounded so willing ≤ stock. With one seller in the zone, or near the end, this collapses to the monopoly price. (to revisit: a sole seller skips only that zone/SKU comparison. Stock, rounded demand and salvage can change the best price)
- Never an unset price, never duration 1, never a delivery that overflows the shelf.

End of round
- Last stretch: monopoly price, rating no longer matters. (to revisit: stock, integer demand and cheapest-list salvage still affect the final price)
- Contracts end exactly on the final tick. Leftover stock only from the cheapest drill. (to revisit: stock is valued at the cheapest scoped list for its SKU regardless of origin. With prompt activation a legal e=T+1 can retain two ticks of refund basis for the same deliveries by T)

## Open questions

- Sunday's settings: ticks per round, tick interval, auction mode (sequential or zone batches), visibility flags. Ask the organisers; rounds 2 and 3 can reuse what round 1 revealed.
- Is the production server reachable from the internet, or only on the venue network? (answered 4 Dec: over the internet)
- From the API dissection: do all 20 teams play in one game per round; is there a proxy in front of the server (stream timeouts); can a team get a second read-only key for a dashboard; are the hidden economy settings left at their defaults.
- How rivals really bid and price. Friday's and the weekend's local matches against several rival types tune the two numbers that matter: how much to bid, and how much margin to trade for rating.

## Evidence

- Probe runs 1 to 3: 3 houses, Default map, 30 ticks at 1.5 s, logged every event and response. The quoted observations apply to those settings.
- Probe runs 4 and 5: request timing, equal bids, deadline probes, equal-price contracts on a full drill, a dump at price 1 with and without the shield, and the rival price calculation.
- Not yet measured: timing over a real network, a round with 20 houses, the ZONE_PARALLEL auction, and how the hostile strategies pay off over a full long round.
- `tools/zone_sim.py` supplied the directional table. `sim/` supersedes it.
