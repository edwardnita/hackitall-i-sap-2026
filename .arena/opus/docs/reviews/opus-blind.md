# Blind rival strategy (opus) — written from the kit only

Written before opening our `docs/`. Source paths are relative to
`SpiceRush/game-server/src/main/java/com/hackathon/retail/`. Default map numbers: 24 stores, 8 zones,
population 2,670, 7 suppliers (18,19,22,23,23,24,24; cap 593/621/724/746/757/793/793 = 5,027/tick).

## 0. Facts the plan rests on (all checked in source unless marked)

| Fact | Where |
|---|---|
| R = k × mean listed price = 3 × 21.857 = **65.57**; willing = round(round(C×1.5) × max(0,1−p/R)) per zone | `SimulationEngine.java:398,429-433` |
| Customers C = round(pop × r / Σr) over **owned** stores in zone; stock/price do not matter for the split; no spill-over when a rival is empty | `:384-396` |
| Contract submitted at tick s: endTick = s+D, activates earliest s+1, delivers s+2..s+D ⇒ **max D−1 deliveries for D paid** | `ContractService.java:139`, `SimulationEngine.java:139-141` |
| Queue: per supplier, offeredPrice desc, must fit whole; ties = list order (unverified: repo order ≈ id) ; active never displaced | `SimulationEngine.java:309-327` |
| Capacity freed by expiry (step 4) is usable only next tick; capacity freed by **cancel** is freed at once | `:140-141`, `ContractService.java:166-170` |
| Refund (ACTIVE) = 0.8 × q × u × (D − (now − startTick)) → counts **one tick more** than the deliveries left (+ any queued ticks) | `ContractRefundCalculator.java` |
| D cap = max(1, min(T, floor(T × 0.1))): T=50→5 | `ContractService.java:72-79` |
| `playingTicks` is **not** in `/game/state`; a contract with D=100000 returns 400 "limit of X ticks" ⇒ T ∈ [10X, 10X+9] at no cost | `GameController.java:62-95`, `ContractService.java:77` |
| Inventory scored at **min** listed price (18) | `ScoringService.java:149-156` |
| Sequential auction: hard close, no extension, leader can't raise, bid must exceed high, cash not reserved, cooldown 500 ms per *admitted attempt* (rejected ones too), next round opens ≤250 ms after close | `AuctionService.java`, `AuctionBidLimiter.java`, `SimulationEngine.java:187-199` |
| Round order = `HashSet<Store>` iteration with identity hash ⇒ random per game | `GameService.java:890-895`, `Store.java` has no equals/hashCode |
| Competition standings: **worst classification across rounds first** (unclassified > DNQ > DNS > DSQ), then summed score. One DNQ round puts you below every clean team | `GameService.java:1013-1025,1057-1062` |
| Public each tick: every team's score, balance, totalRevenue (`tick`), every store's rating+owner (`zone-stats`) | `SimulationEngine.java:562-582` |

Unit economics (default map): per customer per tick profit π(p) = 1.5 (1−p/R)(p−c), optimum p* = (R+c)/2,
π* = 1.5 (R−c)² / (4R). With c_eff = 20.4 (18 × 1.133, see contracts) π* = 11.7; with c_eff = 25 π* = 9.4.
Map demand at p≈44: 2,670 × 1.5 × 0.33 ≈ 1,320 units/tick; the two cheap drills (18, 19) hold 1,214/tick. Supply is
**not** scarce overall; only cheap supply is.

## 1. The bot I would hand a rival team

### Auction (SEQUENTIAL default; ZONE_PARALLEL notes at end)
- Valuation per store s: `C_s = Σ_zones pop_z / n_z` (n_z = stores in zone, assume all owned when teams ≥ 0.8 × stores);
  `V_s = π* × C_s × (T_est − 2)`, π* from the formula above with c = cheapest listed × 1.15. T_est from organisers (default 50).
  Default map, T=50: Malachite ≈ 200 cust → V ≈ 95k; Badlands ≈ 198 → 94k; Addax/Aloe Water/Creosote ≈ 152 → 72k;
  single-zone stores 87–113 cust → 41–53k; Duneshade 55 → 26k.
- Reserve for supply: `W = Σ_owned 0.6·C × 24 × D_max + 3,000` (≈ 10–15k for two stores).
- Cap: `bid_max_s = min(cash − W, f × V_s)`, f = 0.55 for the first store, 0.35 for the second.
  **Must-win rule** (DNQ is catastrophic): if no store yet and `rounds_left ≤ teams_without_store − 1` or
  `rounds_left ≤ 4`, f → 0.9 and `bid_max = cash − W`.
- Timing (sniping; deadline from `endsAtEpochMs`, clock offset estimated from the OPEN event:
  `offset = recv_ms − (endsAt − duration·1000) − rtt/2`):
  bid 1 at `deadline − 1,300 ms` = `min(bid_max, high+max(50, 3%))`; bid 2 at `deadline − 750 ms` if outbid;
  bid 3 at `deadline − max(150, 1.5·rtt) ms` = `bid_max` if `high < bid_max`. Never bid before the last 1.5 s.
- Skip a round if `high ≥ bid_max` or if we already hold 2 stores (server rejects anyway, `STORE_LIMIT_REACHED`).
- Before every bid: GET-free; rely on SSE + local state. On 429 read `retryAfterMs`.

### Prices
- Set price in AUCTION immediately after winning: **p = ceil(R)** (66) so the empty store has zero willing demand ⇒
  no stockout penalty on tick 1 (fulfilment delta is 0 when demand is 0, `SimulationEngine.java:509`).
- From the first tick with stock: `p = round((R + c_eff)/2)` ≈ 43–45, then each tick:
  - stock-limited (sold == stock and stock < willing): p += 1 (sell the same units dearer, demand drops);
  - shelf growing (> 2 ticks of sales): p −= 1;
  - clamp p ∈ [c_eff + 8, R − 8].
- Last 3 ticks: myopic price `argmax p·min(stock, willing(p)) + 18·(stock − sold)`.

### Contracts
- At PLAYING (detect: the last round's CLOSED event, then POST with retry on 409 every 20 ms) per store:
  `q = ceil(1.1 × willing(p))` with willing from own customer estimate (C from ratings, `zone-stats`).
- Supplier: cheapest with `capacity − used ≥ q`; offer = listed + 1 on the two cheapest, listed elsewhere; if a contract
  is still QUEUED after 1 tick, cancel (80% back) and resubmit at the next supplier.
- D = D_max (probe with D=100000 → 400 → X).
- Chain: submit the successor at tick `end − 2` (so it activates at `end − 1` while the old one still holds capacity),
  then **cancel the old one at tick `end − 1`** (refund 0.8 × 2 ticks, loses one delivery). Net cost per delivered unit
  u(D−1.6)/(D−2) = 1.133u at D=5 vs 1.25u without (−9%).
- Shelf: never let `stock + q > shelf`.

### Per-tick loop and timing
```
on tick(t):            # SSE tick, then market + contracts for t
  update ratings/owners (zone-stats), own stock, contracts
  C_s = round(pop·r_s/Σr) per zone; willing(p) known exactly
  infer zone avg price from own rating change (see §4 of review if wanted)
  reprice (≤1 PUT per store per tick)
  renew/cancel contracts by the chain rule
  if t ≥ T−D_max: stop renewing; last contract endTick = T+1
```
Rate limits are generous (1,000 req/s, 100 writes/s, burst 200); one SSE per key (second stream kicks the first).
Spectator key for dashboards.

### End of round
- No contract whose first delivery would be after T. Last contracts end at T or T+1 (T+1 is worth 0.8×2 ticks in the score,
  same as the cancel trick).
- Target stock after tick T ≈ 0 (valued at 18 only).

## 2. Pseudo-code
```
LOBBY: GET /teams/me; open /stream; GET /game/state (zones, stores, auctionSettings); GET /suppliers
AUCTION on auction(OPEN r):
    s = store(r); V = pi* * C_s * (T_est-2); cap = bidcap(s)
    schedule at deadline-1300, -750, -150ms: if leader!=me and high<cap: POST bid min(cap, step(high))
  on auction(CLOSED, I won): PUT price ceil(R)
PLAYING first moment: GET D_max via probe; for each store: POST contract(cheapest fit, q, listed+1, D_max)
on tick t:
    for store: estimate C, willing; price rule; if stock>0 and price==ceil(R): price=(R+c)/2
    for contract: if QUEUED age>=1: cancel, resubmit next supplier
                  if ACTIVE and t == end-2 and t+D <= T+1: submit successor
                  if ACTIVE and t == end-1 and successor ACTIVE: cancel
    if t >= T-3: myopic price
FINISHED: exit
```

## 3. Three hostile strategies (legal)
1. **Cheap-drill lockout.** At tick 0 offer listed+4…+6 for the full capacity of the 18 and 19 drills
   (593+621/tick, D=5) split over own stores. Active contracts can't be displaced, so rivals pay 22–24 for 5 ticks,
   then the hoarder renews. Cost: ~1,214 × 23 × 5 ≈ 140k prepaid (unaffordable alone; feasible for ~40% of it); overflow
   beyond shelf is discarded; cancel recovers 80% of the unused part. Net harm to rivals ≈ 4–5 per unit; net cost to the
   hoarder ≈ its wasted units. Weak unless the map has few, cheap, small drills.
2. **Rating drain by loss-leader pricing.** In zones shared with a strong rival, price at ~R/3 (22) with large stock.
   The zone's sales-weighted average falls, every rival priced ~44 gets ≈ −(44−30)/30×0.05 ≈ −0.023/tick, attacker
   +0.013 to +0.03/tick. Over 50 ticks rival rating 3.0 → ~2.0, attacker → 4.5+: customer share swings ~2×.
   Cost: margin ≈ 0 per unit for the attacker for the whole round; only pays in long rounds (T ≥ 300).
3. **Auction spoiler / bargain sniper.** Bid nothing until rich teams hit the 2-store cap or spent their cash, then take
   late stores cheap; meanwhile drive up rivals by early high bids on stores it does not want (it stops below its own
   value, so a rival's snipe wins at an inflated price). In ZONE_PARALLEL: lead many rounds of one batch with bids it
   cannot pay for all; rounds close highest-first, it pays for one or two, the rest fall back to lower bids or stay
   unowned (fewer rivals in its zones). Cost: risk of DNQ and of winning an overpriced store.

## 4. What a typical AI-built bot will get wrong
1. Treats delivery as immediate: expects D deliveries, misses that the activation tick delivers nothing and that
   expiry capacity frees one tick late ⇒ 1-tick stockout at every renewal (−0.04 rating each).
2. Prices from cost (×1.2–1.5 ⇒ 22–33, the reference bot does `listed × margin`) or at R/2 = 33 ignoring cost; the profit
   optimum is (R+c)/2 ≈ 43–45. Low prices also create stockouts (willing demand ~2× higher).
3. Bids early and in small steps (English-auction habit) or a fixed % of balance; loses to last-second bids, or
   overpays because valuation ignores T and the zone split.
4. Ignores the DNQ ordering: one round without a store ranks below every clean team regardless of money.
5. Leaves price unset before the first delivery (sells free) or sets it at the target price on tick 1 with no stock
   (stockout penalty).
6. Orders q > willing demand ⇒ shelf overflow discarded; or one large contract that doesn't fit a part-used drill and
   stays QUEUED (no refund at expiry).
7. Doesn't know T (not published) and keeps contracting into the final ticks (20% penalty on unused part).
8. Uses local clock for sniping without offset; runs two processes on one key (SSE replaced).
