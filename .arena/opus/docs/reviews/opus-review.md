# Opus review: Part 2 (against docs/STRATEGY.md and docs/API-AND-DATA.md)

Source root used below: `SpiceRush/game-server/src/main/java/com/hackathon/retail/` (abbreviated `S/`). "Unverified" means I did not prove it in source or by a run.
Notation: T = playing ticks, D = contract duration, u = offered unit price, q = quantity/tick, s = submit tick, R = 65.57 (reservation price on Default, 3 x 21.857), c = effective unit cost.

## 1. Wrong or unproven claims

| # | Our claim | What the source says | Ref |
|---|---|---|---|
| 1 | STRATEGY:79 "a contract that ends on the last tick wastes nothing" | Suboptimal. Refund = 0.8 x q x u x (D - (now - startTick)), where startTick = s+1 and the last delivery is at s+D. After the delivery at tick t, the true remainder is s+D-t, but the formula pays s+D-t+1. So every cancel is refunded one tick too many (more if the contract waited in the queue). Best plan: let the contract run past T (end at T+1) or cancel at the penultimate tick, see §2.1. | `S/service/ContractRefundCalculator.java:14-24` |
| 2 | STRATEGY:49 refund "80% of the remaining ticks" | True only for ACTIVE contracts, and the +1 bias is missed. A **QUEUED contract that reaches endTick expires with 0 refund** (the expiry path has no balance adjustment). Cancelling a QUEUED contract before endTick returns 0.8 x the full cost, a 20% loss. | `S/service/SimulationEngine.java:300-307`, `SupplierContractRepository.java:95-104`, `ContractRefundCalculator.java:11` |
| 3 | STRATEGY:40 break-even multiplier 1.08 | Assumes 100% fulfilment and no rating loss. At 80% fulfilment the rating is neutral and the break-even falls to ~1.00, so it is a condition, not a constant. Recompute per T. | `S/service/SimulationEngine.java` rating block (~562-582) |
| 4 | STRATEGY:61 "3 outposts/house, 1/3 unowned" | Comes from `generation.json` (players 8, storesPerPlayer 3). The Default map has 24 stores. With 20 teams the ownership share depends on the store caps per team and on who bids, so "1/3 unowned" is false at our event size. Read it live from `/stores`. | `resources/config/generation.json`, `resources/config/stores.yaml` |
| 5 | STRATEGY:100 "all actions pass the lock" | Only writes and the tick take the fair lock. GET reads are unlocked (except `/teams/me`), so a read can see a half-finished tick. Use SSE `tick` as the single source of truth. | `S/service/GameLifecycle.java:22`, `GameMutationConfiguration` |
| 6 | STRATEGY:104 "same price is served in order of arrival" | Activation is per supplier, sorted by offeredPrice desc (stable). The input list is `findByStatus(QUEUED)` with **no ORDER BY**, so ties follow DB order: in practice usually id, but not guaranteed. A larger, more expensive contract that does not fit is **skipped**, and smaller cheaper ones behind it still activate. Price beats time; small q beats big q. | `S/service/SimulationEngine.java:308-323` |
| 7 | API:232 tie "by id via findScopedContracts" | `findScopedContracts` is the scoped (test) path. The live path is `findByStatus`, with no explicit order. Unverified. | same + `SupplierContractRepository.java:17` |
| 8 | API:142 "cancel triggers a tick event" | Cancel publishes a `contracts` snapshot after commit, not a `tick` event. Unverified, but no `broadcastTick` call appears in the cancel path. | `S/service/ContractService.java:~170`, `SseService.java:188-190` |
| 9 | GameProperties javadoc "contract fraction 1.0" (if we relied on it) | The code default is 0.1: D_max = max(1, min(T, floor(0.1T))). The game may override it, so probe each round. | `S/config/GameProperties.java`, `ContractService.java:84-88` |
| 10 | API:241 "no event at PLAYING" | Correct, but there is more: the tick scheduler is fixed-rate from **auction start**, so tick 1 lands 0..interval after PLAYING, on a grid we can predict. | `S/service/SimulationEngine.java:244-258` |
| 11 | API:281 "probe the deadline with an over-balance bid" | Cash is not reserved, and the bid is checked against the current balance at bid time (unverified for the exact field). An over-balance bid is rejected **after** it consumes the 500 ms cooldown, so the probe costs one slot near the deadline. Probe early, not at the end. | `S/config/AuctionBidLimiter.java`, `AuctionService.java:184,210` |

## 2. Missed rules, edge cases and loopholes (legitimate play only)

1. **Cancel at the penultimate tick.** With j deliveries received, cost/unit = 0.8 + 0.2D/j, which is best at j = D-2 (j = D-1 is impossible because the contract is already EXPIRED).
   - Per unit: 0.8 + 0.2D/(D-2), versus D/(D-1) without cancelling.
   - D=3: 1.40 vs 1.50. D=4: 1.20 vs 1.33. **D=5: 1.133 vs 1.25 (-9.3%)**. D=10: 1.05 vs 1.11.
   - Cancel also frees capacity **immediately** (`ContractService.java:166-170`); natural expiry frees it only at the next tick's processing.
   - Chain: submit the successor at end-2 (it activates at end-1, first delivery at end) and cancel the old contract at end-1 after its delivery. No gap, and the cheap drill stays ours.
2. **End of round.** Contracts still live at the finish count in the score as their refund value (`ScoringService`). A contract with endTick > T is scored with the +1 bias, so value at finish ≈ 0.8 x q x u x (remaining+1). Never let a contract sit QUEUED at the finish without checking whether its refund value is above zero.
3. **A QUEUED contract that expires gives no refund at all** (§1.2). Watchdog: if a contract is still QUEUED and s+D-now ≤ 1, cancel it (20% loss beats a 100% loss).
4. **Fragmentation fill.** Activation skips contracts that do not fit and keeps going (§1.6). Split demand into 2-4 contracts per supplier (for example 60/30/10% of q) so leftover capacity still gets filled. The limit of 256 live contracts per team is far away.
5. **Active contracts cannot be displaced.** Whoever activates first on drills 18 and 19 (1,214 cap/tick, the cheapest 24%) keeps them for D ticks. Lockout at tick 0 with D = D_max, renewed by the chain above, holds them all round.
6. **Customers are split by rating even with zero stock** (C = round(pop·r/Σr)). An empty store still takes its share of customers. Those customers buy nothing, so willing > 0 and fulfilment 0 means a rating drop of -0.04/tick (`SimulationEngine.java:~562-582`). Shield price ceil(R) gives willing = 0, which means no rating change. Keep the shield until the first delivery (tick s+2).
7. **The price term needs 2+ selling stores in a zone.** In a monopoly zone the price term is 0, so price at the myopic optimum (R+c)/2 has no rating cost.
8. **Inventory is scored at the minimum listed price** (`ScoringService`). One store listed at 1 values all inventory at ~0. In the final 1-2 ticks list every store ≥ myopic price, or sell down inventory.
9. **Auction timing.**
   - A bid is accepted while `now < endTime` (`AuctionService.java:210`).
   - The round closes on the next 250 ms poll, and the next round opens immediately, so OPEN/CLOSE events lag by up to 250 ms. The last ~250 ms are invisible to everyone, including the leader.
   - The round order comes from a HashSet (`GameService.java:890-895`), so it changes every game and cannot be predicted from the map.
10. **Bid rules.**
    - A bid must be strictly above the high bid (`AuctionService.java:184`). The current leader cannot raise their own bid.
    - At close, if the top bidder cannot pay or is ineligible, the next eligible bid wins.
    - SEQUENTIAL: no benefit from overbidding against yourself.
    - ZONE_PARALLEL: rounds close highest bid first, so a team can bid on several stores and the cash check drops the later ones. Legitimate, but it lets a rich bot spray bids. See §4.
11. **Roster size** = `teamDisplayNames` length (public). Use it, not the map, to size Σr and the field.
12. **Competition standings**: classification first (null < DNQ < DNS < DSQ), then the summed score (`GameService.java:1013-1025,1057-1062`). **Owning ≥1 store every round avoids DNQ, and DNQ outranks any score.** Never risk zero stores to save cash.
13. **The penalty % is a game field** (`Game.contractCancelPenaltyPercent`, default 20, exposed in `GameStatusResponse`). Read it every round; all cancel maths scales with it.

## 3. Being first

- **Limits** (`application.yml`):
  - 1000 req/s per team (burst 2000); 100 writes/s (burst 200); 4000/s per IP; 30 failed auths/min per IP; 12 SSE reconnects/min; 1 SSE stream per key.
  - Bids: 500 ms cooldown per *admitted* attempt (`AuctionBidLimiter`/`AuctionBidFilter`).
  - We never come close to the request caps. The binding constraints are the bid cooldown and the reconnect cap (stay well under 12/min: back off 5 s+).
- **First contract.** Submit during the auction/PLAYING window before tick 1 (unverified whether contracts are accepted pre-PLAYING; test with an expected-fail call). Activation happens in the first tick's queue step, sorted by price, so arriving first does not matter inside a tick, only the price. "Being first" = **being in the queue before the tick fires, at the highest price that is still profitable**.
  - Tick time ≈ auctionStart + k·interval. Measure the offset from 2 consecutive `tick` events and submit ≥150 ms before the predicted fire.
  - Writes take the fair lock, so a submit queued behind the tick lands next tick.
- **First bid.** Bid at OPEN only when the store is must-win and we can pay the cap. Otherwise hold, so we do not reveal intent.
- **Last accepted bid.**
  - The last bid accepted is at `now < endTime` on the server clock. Local margin is ~10 ms; on the event network (unverified) allow RTT/2 + 30 ms.
  - Clock offset = server endsAt (in the OPEN event) − local receive time, smoothed over every OPEN.
  - Plan: final bid at end − (RTT/2 + 60 ms), one earlier bid at end − 600 ms. The 500 ms cooldown allows exactly that pair.
- **Not throttled.**
  - One SSE connection, reads only for reconciliation (≤2/s), all writes batched per tick (<20).
  - The bid cooldown is per team, so never fire a bid we expect to be rejected inside the final second.

## 4. Beating the field (19 bots like Part 1 plus hostile ones)

Expect most rivals to be snipers with a valuation cap and a shield, priced around (R+c)/2 ≈ 43-45.

- **Auctions.**
  - Their caps cluster at f·π*·C·(T-2) with f ≈ 0.35-0.55. Our cap: V_s = π(c_eff)·C_s·(T_rem-2)·(1-ε) with ε = 0.15 for competition, π from §0 of the blind file.
  - Against snipers, bid once at end-600 ms to the cap, then a final top-up of +1 at end-(RTT/2+60).
  - A must-win store (only if we own none) is capped at cash − W, where W = first contract cost = q·u·D.
  - Prefer the multi-zone stores (Malachite, Badlands ≈ 200 customers): they hold demand up when ratings fall, and each extra customer is worth π ≈ 9-12/tick.
  - Skip Duneshade (55 customers) unless it is free.
- **Supply.**
  - Bid listed price +1 on drills 18 and 19 for every slot. Most bots offer exactly the listed price (`naive.go`), so +1 wins every tie-break. Also split q (§2.4).
  - Detect a **drill hoarder** from remaining capacity in `/suppliers`: if drill 18/19 has <10% remaining for 2 ticks, move down the ladder (22, 23, 24) and lower price by Δp = (c_new-c_old)/2.
- **Loss-leader dumper** (prices well under avg to drain ratings):
  - Detect: our rating delta per tick < -(0.05·Δp/avg) while our fulfilment ≥ 0.8.
  - React: do **not** follow below c_eff. A zone price war costs us at most 0.05/tick of rating, and their cash burn is (c-p)·sales.
  - Once they are out of stock (their fill falls to 0 and they shield), return to p*. If the dumper sits in a monopoly-candidate zone, move bids to other stores next round.
- **Bargain sniper.** A bot bidding only in the last 250 ms at low prices: protect must-win stores with the end-600 ms bid at a credible floor (≥ 0.25·V_s).
- **Spray bidder** (ZONE_PARALLEL): their high bids may be dropped at close for lack of cash. Keep a credible second bid in place; fallback goes to the next bidder (§2.10).
- **Pricing per tick.**
  - p = clamp((R+c_marg)/2 + 1·[stock/willing > 1.2] − 1·[fill < 0.85], c_marg+1, R−1).
  - In the last 3 ticks use the myopic p = (R+c_marg)/2 with no rating term. In the final tick sell out (inventory is scored at the minimum listed price, §2.8).
- **Observe every tick**: willing vs sold per store, Σr share, each rival's rating delta (to infer their price), drill remaining capacity, and rival balance deltas (cash for the next auction).

## 5. Beating us

Ways a rival beats STRATEGY.md, and our defence:

1. **Drill lockout at tick 0.** A rival offers 19-20 on drills 18 and 19 at D_max and chains renewals.
   - Our "listed+0" or late submission loses all 1,214 cheap units, so c_eff rises from 20.4 to ~23.5 and π per customer falls from 11.7 to 10.1 (-13%).
   - **Defence:** be in the queue before tick 1 at listed+2 on both cheap drills, split into 2-3 contracts, and chain with cancel-at-penultimate so the capacity never goes back to the pool.
2. **Cap inflation.** If we bid "richest rival cash + 1", a rival can make that number large on purpose and drain us, or let us win a store priced above its value.
   - **Defence:** cap = min(V_s·(1-ε), cash − W), never above the rival's cash. Rival cash is only a lower bound on their bid.
3. **Shield exploitation.** While we shield (price ceil(R)) we earn customers but sell nothing for 2 ticks. A rival that prices at p* takes the zone's fulfilment-weighted price lead.
   - **Defence:** submit before tick 1 so deliveries start at tick 2. With ≥10 units of carry-over inventory, unshield at once.
4. **Price-term attack.** A rival undercuts by 2-3 in every shared zone. The price term is only 0.05·(avg-p)/avg ≈ -0.003/tick at a 2-3 gap, which is noise.
   - **Defence:** ignore gaps under 5. Act only if the cumulative rating drift exceeds 0.1, then cut price by 1.
5. **Late sniping against our early bids.**
   - **Defence:** never place the decisive bid before end-600 ms. A leader cannot raise, so an early lead tells rivals our minimum.
6. **End-of-round refund bias.** A rival that books its last contracts to end after T and cancels at the penultimate tick gets ~9% cheaper supply plus refund value scored at finish.
   - **Defence:** do the same (§2.1-2.2).

## 6. Experiments (ranked by expected value per hour)

1. **Cancel-at-penultimate vs natural expiry** on the Default map, T ∈ {30, 50, 100}, D = D_max, 3 seeds. Metric: net worth and cost/unit. Expect -9% cost/unit at D=5.
2. **Drill race.** We bid listed+{0,1,2,3} against 5 naive bots at listed+0 and one hoarder at listed+2. Metric: share of 18/19 capacity and c_eff.
3. **Round length sweep**, T ∈ {20, 30, 50, 100, 200}. Measure the auction cap fraction f that maximises net worth against Part-1 snipers. Fit f(T).
4. **Team count** ∈ {8, 12, 20} on Default. Measure stores won, DNQ rate, and the must-win cash needed. Confirms §1.4.
5. **Price rule sweep.** Offset from (R+c)/2 ∈ {-4..+4} and shield duration ∈ {0, 1, 2}. Metric: rating at the finish plus cash. Against 1 dumper and 0-2 dumpers.
6. **Fragmentation.** 1 vs 2 vs 3 contracts per supplier when capacity is ~95% booked. Metric: activated units/tick.
7. **Deadline margin.** Final bid at end − {20, 40, 60, 100, 200} ms over a simulated RTT of 20-80 ms. Metric: acceptance rate.
8. **Queued watchdog.** Inject a hoarder so our contracts stay queued; count prepayments lost with and without the cancel rule (§2.3).
9. **Rival mix**: {19 naive}, {15 naive + 4 hostile (lockout, dumper, sniper, sprayer)}, {19 clones of us}. Metric: our placement and score spread. The clone mix tests whether our edge survives symmetry.
10. **Penalty percent** ∈ {10, 20, 40} (game field). Re-optimise the cancel rule. Only if the organisers might change it (unverified).
