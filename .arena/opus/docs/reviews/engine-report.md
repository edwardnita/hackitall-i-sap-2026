# The Spice Rush offline engine

**All 142 playing ticks in the five recorded matches matched.** The replay found zero game-state mismatches and three timing ambiguities in auction responses. A fresh two-match session against the supplied Java jar passed 20,766 field comparisons with zero mismatches. On the default map with 20 teams, the median throughput was **2,821 ticks/s including policies** and **14,745 ticks/s for the engine loop alone**.

## Verification

The replay used 282 logged player requests, including reads and rejected mutations. It reconstructed the map from the logged zone membership, store capacities and supplier listings. The archived game supplied the settings and participant IDs. Auction frames supplied the externally assigned round IDs, store permutation and deadlines. The first observed contract ID supplied the database sequence offset. Ownership, winning prices, contract transitions, cash, stock and ratings were computed by the replica.

| Recording | Playing ticks | Player requests | Compared scalar fields | Game-state mismatches | Timing ambiguities |
|---|---:|---:|---:|---:|---:|
| run1 | 30 | 39 | 7,200 | 0 | 0 |
| run2 | 30 | 44 | 7,236 | 0 | 0 |
| run3 | 30 | 54 | 7,533 | 0 | 0 |
| run4 | 26 | 69 | 6,016 | 0 | 2 |
| run5 | 26 | 76 | 6,633 | 0 | 1 |

The comparison includes each leaderboard entry, each store's owner and rating, every team's private market and contract frames, terminal IDs, logged reads, mutation status and body, and archived standings, stores and suppliers. Ratings use exact equality of the decoded doubles. Market events omit units sold. The replay derives them independently from **previous observed stock + deliveries that fit − new observed stock**. Deliveries come from the previous observed active contracts, adjusted for cancellations and shelf capacity. This checks free sales as well as sales with revenue. [Replay implementation](../../sim/replay.py)

Each playing tick increments the counter, delivers contracts already active at tick start, expires overdue queued requests, activates fitting requests in offer order, releases capacity from expiring active contracts, shops, updates ratings, checks the game length and publishes results. Signing debits the entire contract cost immediately. Net worth adds cash, stock valued at the cheapest listed supplier price, and the cancellation value of live contracts. Demand uses the arithmetic **mean** wholesale price. Those two wholesale price calculations serve different purposes.

The evidence covers the supplied single-SKU catalog, the probe settings and the scripted live cases. The Python engine uses unbounded integer accumulators in parts of shopping. A pathological per-game override large enough to overflow Java's signed demand counters is outside the verified numeric domain. Transport headers, arbitrary malformed HTTP, disconnects and errors caused by another live game or an administrative reset are also outside the equivalence claim.

### What the recordings cannot time

| Recording and request | Logged server response | Replay at client completion | Evidence |
|---|---|---|---|
| run4, Team Gamma, round 1 | `400 INSUFFICIENT_FUNDS` | `409 ROUND_EXPIRED` | The request spanned approximately 9.69 ms before to 0.30 ms after the advertised deadline. |
| run4, Team Beta, round 3 | `429 BID_RATE_LIMITED`, retry after 234 ms | Same status and code, 236 ms | The server measured elapsed time between admissions on its monotonic clock. The client timestamped completed requests. The 2 ms difference falls inside their measured timing bounds. |
| run5, Team Alpha, round 32 | `400 INSUFFICIENT_FUNDS` | `409 ROUND_EXPIRED` | The request spanned approximately 7.29 ms before to 3.20 ms after the advertised deadline. |

The two funds checks establish that the requests reached the server's deadline check in time. Replaying at response completion places them just past the deadline. All three requests were rejected in both executions. The checker prints these discrepancies individually and checks the measured intervals. It uses no numerical tolerance for economic results.

Private SSE frames have no tick number. Each connection's ordinary frames are paired by sequence with the global ticks. Run3's cancellation notification arrived roughly 1 ms before its HTTP response, so the cancellation is applied before comparing that notification. Run5 opens with snapshots of the previous finished game. The replay starts at the new game's publication. Run2 has an OPEN without a recorded CLOSED for round 27 and a CLOSED without an initial OPEN for round 28. The replay reconstructs those boundaries from advertised deadlines and duration. All 30 sets of playing frames are present in that run. [Recorded matches](../../data/probe-logs)

### Fresh Java differential

Four named teams played on an uploaded map with four stores and two suppliers. One store served both zones. After each tick the harness compared the SSE feeds from all four teams, the state, leaderboard, team identity and balance, map, every store detail, suppliers, supplier-link visibility and derived sales. It checked the successful and rejected mutations, archived results and cross-game competition classification. The Java server supplied its sequential permutation, assigned IDs and deadlines. Parallel batch membership, close order, fallback winners and the economic outcomes were computed independently. Administrative timestamps and transport metadata are outside the field counts. [Differential harness](../../sim/diff_server.py)

| Fresh confirmation | Seed | Ticks | Field comparisons | Mismatches |
|---|---:|---:|---:|---:|
| SEQUENTIAL | 81024 | 12 | 9,097 | 0 |
| ZONE_PARALLEL | 81025 | 12 | 11,669 | 0 |

The scripts exercised higher-offer priority, a smaller contract fitting beside an active one, active and queued cancellations, terminal expiry, duration one, shelf overflow, shared-zone competition, a two-zone seller, free sales at the unset price, rejection of an explicit zero price, a price of 1,000,000, both rating clamps, a team with no outpost and a parallel fallback. The second game enabled public inventories, prices, supplier associations, queued quantities and revenue summaries. An earlier four-match session also passed seeds 81026 and 81027, including a 500 ms tick interval and a 100% cancellation penalty. The harness stops and waits for its own Java child. After the fresh confirmation, ports 18090 and 18091 were free and the temporary referee directory was gone.

## Differences and qualifications in the strategy and API notes

| Topic | What the source does and why it matters |
|---|---|
| Single-match rank and DNQ | Saved match standings sort by final net worth descending, then team ID. Equal scores share a rank and the next rank skips places. An identified team with no outpost retains its cash and can finish first in that table. It receives DNQ. Competition classification sums the scores of games carrying the label and sorts first by worst classification, then total score. The source supports any number of labelled games. An unstarted team can receive DNS, and an administrative DSQ takes precedence. [GameService](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/service/GameService.java) |
| Contract length and activation | The limit is `max(1, min(playingTicks, floor(playingTicks * fraction)))`. The shipped fraction is 0.1 and all five probes used 0.5. A rejection reveals the cap. Even a known fraction usually gives a range of possible game lengths. “D−1 deliveries” requires activation on the first eligible tick and play through expiry. Queueing, cancellation, shelf overflow and game end can all reduce the units actually received. A duration-one request left in the queue expires before activation. It can still be cancelled before its deadline. [ContractService](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/service/ContractService.java) |
| Queue deadlines and refunds | Capacity freed by active expiry becomes available to the following tick's queue. The final delivery happens before active expiry. The refund is remaining cost **minus the floored penalty**. With the default penalty, seven remaining credits refund six. For an active contract the refund clock starts at activation while the delivery deadline stays fixed at submission. Even a contract expiring on the last game tick can have paid, undelivered units. [Refund calculator](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/service/ContractRefundCalculator.java) |
| Cancellation events | Cancelling a supplier contract sends a private `contracts` snapshot. The extra global finished `tick` described in the API notes belongs to cancellation of the **game**. A reconnect also permits a private contract snapshot between ordinary ticks. [ContractService](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/service/ContractService.java), [GameStateService](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/service/GameStateService.java) |
| Shared shelves and rounding | The per-zone shortcut `min(willing, stock)` double-counts a shelf shared across zones. The engine computes all zone demand from pre-shopping ratings, allocates stock proportionally, then gives leftover units to the largest remainders with lower zone ID breaking a tie. Customer count, demand pool and willingness each use Java `Math.round`. For example, 2.5 gives 3. The older one-zone tool uses Python's ties-to-even `round`, a truncated reservation price and continuously stocked stores. Its profit tables are scenario estimates. [SimulationEngine](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/service/SimulationEngine.java), [one-zone model](../../tools/zone_sim.py) |
| Ratings and shield prices | Fulfillment uses total sold divided by total willing demand across the store's zones. Each competing zone's price contribution is weighted by its share of that store's sales. The 1.08 break-even ratio assumes default settings, full fulfillment, a competing sale and a single effective zone average. Empty shelves with willing buyers lose rating. A shield works when willing demand rounds to zero. A legal shield price must fit the price cap. A zero zone average contributes no price delta. Selling stock for free can still leave a fulfillment penalty. [SimulationEngine](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/service/SimulationEngine.java) |
| Inferring competitors | Rounded quantities, stock limits, multiple zones, lone sellers and rating clamps can each destroy information needed to invert a rating change. Two selling ticks need not uniquely identify elasticity and demand. Team revenue divided by price gives units only with a known common positive selling price. Cash changes also include refunds and auction debits. Attributing the entire difference to new contract spending can be wrong. [SimulationEngine](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/service/SimulationEngine.java), [ScoringService](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/service/ScoringService.java) |
| Auction deadlines, bids and priority | A poll can close a round at or after its deadline. A full extra 250 ms and a particular client-side safe margin were observations. The controller checks the deadline again before saving a bid. Range, cooldown and other earlier rejections can make an unaffordable probe inconclusive. Equal bids fail, but the highest accepted bidder can still lose at close. Parallel rounds close by highest bid, then earliest leading bid time in epoch milliseconds. Shared stores enter the lowest-ID zone's batch. A singleton merges into the next batch if possible, otherwise the previous one. [AuctionService](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/service/AuctionService.java), [GameService](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/service/GameService.java) |
| Detecting the opening | `/game/state` exposes the phase and auction settings, including round duration. It omits the open round ID needed for a bid. The OPEN event or an auction stream snapshot supplies that ID. A shorter first-tick window is possible because the scheduled tick grid starts with the auction. Contracts accepted in that window still face capacity, priority and the duration-one deadline. Equal-offer arrival order can matter on every activation tick. [GameController](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/api/GameController.java), [SnapshotService](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/service/SnapshotService.java) |
| Rate limits | An attempt passing bid admission starts cooldown even when its body or game rule fails later. A retry already rejected for cooldown does not restart the timer. A depleted bucket retains its fractional refill. A later-stage 429 can still have spent tokens from earlier request buckets. The IP allowance counts authentication attempts, including failed attempts. [AuctionBidLimiter](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/config/AuctionBidLimiter.java), [ApiKeyFilter](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/config/ApiKeyFilter.java), [RequestRateLimiter](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/config/RequestRateLimiter.java) |
| Validation and check order | Body decoding and DTO validation precede contract and pricing service checks. Missing or null required IDs yield field errors. A noninteger ID gives the generic entity-ID integer error. A missing strict primitive such as `quantityPerTick` gives the integer-number error. Pricing checks the selected map before ownership. The running application normally rejects invalid credentials in the general filter before the specialized bid filter. A query-string credential on the player stream likewise reaches the general 400 rejection before the controller's 403 branch. [DTOs](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/dto), [GameScopeService](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/service/GameScopeService.java), [ApiKeyFilter](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/config/ApiKeyFilter.java) |
| Visibility and map configuration | `zone-stats` starts with playing ticks. `/game/map` needs uploaded renderer files to return membership. A four-YAML upload alone gives null renderer data. The admin configuration route extracts a top-level `gameConfiguration` from an uploaded archive. The bundled generation file uses `config`, and the default map can lack an archive. That route does not generally return the bundled generator settings. Admin store-price reads bypass the spectator price flag. After FINISHED, `/game/state` keeps the selected map and phase, sets `gameName` to null and falls back to deployment auction settings and visibility flags. [MapUploadService](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/service/MapUploadService.java), [GameController](../../../SpiceRush/game-server/src/main/java/com/hackathon/retail/api/GameController.java) |

## Writing a policy

Pass a distinct policy instance for each team. A policy implements three synchronous methods. Each receives a mapping of player-visible data. Store policy memory on the instance. Use the supplied IDs for requests.

| Callback | Timing and return value |
|---|---|
| `reset(view)` | Called once in LOBBY before the auction. Reset any state left over from an earlier match. The published starting balance is in `auctionSettings`. Cash is credited when the auction starts. Return `None`. |
| `on_auction(view)` | Called once per open round per team at offsets 0, cooldown, 2 × cooldown, up to the exclusive deadline. Return one integer amount for `view["auction"]["roundId"]`, or `None` to pass. In parallel mode the callback can inspect the entire batch in `auctions`. One team shares its cooldown across rounds. Returning amounts for several simultaneous rounds can consume the opportunity on the first attempt. The bid snapshot refreshes on the virtual auction poll. |
| `on_tick(view)` | Called after each completed tick, including the final FINISHED tick. Return an ordered list of actions, or `[]`. The runner applies one team's list before the next team acts. Later callbacks can see earlier teams' public balance or supplier changes. Return `[]` at FINISHED. |

The runner fixes one seeded team order for the match. `pin_first` and `pin_last` accept a name or zero-based team index. Sequential store order is a seeded permutation of eligible stores. The Java server takes its permutation from set iteration. Replaying a particular server game therefore needs its observed order.

### View fields

The outer mapping combines the fields of `/game/state` with named REST and SSE payloads. Missing keys, nulls and empty lists have distinct meanings.

| Key | Shape and visibility |
|---|---|
| `phase`, `tick`, `gameName`, `mapId` | Phase string, completed tick number, active game name or null, selected map ID. Tick is zero before the first playing tick. |
| `auctionSettings` | `startingBalance, roundDurationSeconds, pollIntervalMs, bidCooldownMs, maxStoresPerTeam, minBid, maxBid`. |
| `teamDisplayNames`, `lobbyTeams` | Mapping of team name to display name. LOBBY also has a list of `{name, displayName, connected}`. The runner models every supplied policy as identified and connected and uses its team name as its display name. |
| `me` | `{teamName, displayName, balance}` for this player. |
| `leaderboard` | List of `{teamName, score, balance, totalRevenue, classificationStatus, dsqReason}` in descending score order. Classification fields can be null. |
| `zones`, `zone-stats` | `zones` lists `{id, name, population}`. Starting at tick 1, `view["zone-stats"]["zones"]` lists `{zoneId, zoneName, population, stores}`. Its store rows contain `storeId, storeName, rating, ownerTeam`. An unowned store has a null owner. |
| `map` | `{mapId, data}`. Plain map dictionaries model YAML-only maps, so `data` is null. Auction `zoneNames` and subsequent `zone-stats` give the membership a player can observe. |
| `stores` | All in-scope stores, each with `id, name, rating, owner, pricing, financials`. Hidden pricing is null. Visible pricing is a list of `{productCategory, qualityTier, price}`, empty until set. |
| `storeDetails` | All `/stores/{id}` detail rows. Each has `id, name, rating, shelfCapacity, owner, financials`. The `pricing` and `inventory` keys are present for one's own stores and publicly visible stores. Inventory rows have `productCategory, qualityTier, quantity`. A previously stocked item can have a zero-quantity row. |
| `storeRevenueVisible`, `storeRevenueSummaryVisible`, `supplierAssociationsVisible` | Player visibility booleans. Visible `financials` carries `tick`, plus `totalRevenue` for the total-revenue flag, and `windowTicks, recentRevenue, previousRevenue` for the summary flag. The windows are the last five completed ticks and the preceding five ticks. Otherwise `financials` is null. |
| `suppliers`, `supplierLinks` | Supplier rows have `id, name, productCategory, qualityTier, pricePerUnit, capacityPerTick, usedCapacity, activeTeams`. Hidden `activeTeams` is null. Visible values are sorted lists. `queuedQuantity` appears when enabled. The association flag also adds `supplierLinks` rows with `supplierId, storeId, teamName, status` for distinct active links. |
| `market` | `{"stores": [...]}` for owned stores only. Rows have `storeId, storeName, rating, shelfCapacity, usedShelfSpace, inventory`. Team revenue is on the leaderboard. Store units sold appear in the optional analysis trace. |
| `contracts` | `{"contracts": [...]}` for this team's live contracts. Rows have `contractId, supplierId, supplierName, storeId, quantityPerTick, offeredPrice, durationTicks, startTick, endTick, status`. Status is QUEUED or ACTIVE. A queued contract's start tick is null. Nonempty `expired` and `cancelled` lists contain newly observed terminal IDs. |
| `auction`, `auctions` | Current callback's OPEN round or null, and all open rounds or an empty list. Round fields are `roundId, storeName, shelfCapacity, currentHighBid, currentLeader, endsAtEpochMs, restricted, status, zoneNames, winOutcome`. Before a bid the high is zero and leader null. OPEN carries null outcome. Offline deadlines use the virtual clock starting at zero. |

### Actions and results

These are the three shorthand action shapes. A policy may instead return `{"method": ..., "path": ..., "body": ...}` using the equivalent player endpoint. Cancellation needs no body.

```python
{"type": "contract", "supplierId": 2, "storeId": 8,
 "quantityPerTick": 12, "offeredPrice": 18, "durationTicks": 5}
{"type": "cancel", "contractId": 41}
{"type": "price", "storeId": 8, "productCategory": "PRODUCE",
 "qualityTier": "STANDARD", "price": 32}
```

The endpoints are `POST /contracts`, `DELETE /contracts/{contractId}` and `PUT /stores/{storeId}/pricing`. An accepted sign returns an empty 200. Obtain the ID from the contract feed. The callback runner consumes the mutation responses internally. A scripted harness can call `Engine.action(team_index, method, path, body, now_ms=...)` to inspect `(http_status, body)` directly. It can also set a price on a won store while another auction is open, or sign at PLAYING tick zero. The specified three-callback policy interface has its first trading decision after tick 1. Sub-tick network latency, reconnections, authentication, admin interventions and server scheduling jitter are outside that policy model.

```python
from sim.maps import load_map
from sim.run_match import ExamplePolicy, competition_standings, run_match

match = run_match(
    load_map(), {"playingTicks": 200, "auctionStrategy": "ZONE_PARALLEL"},
    [ExamplePolicy(), ExamplePolicy()], seed=41,
    names=["Amber", "Blue"], pin_last="Blue", trace=True,
)
standings = match["standings"]
competition = competition_standings([match])
```

Each standings row contains `rank, teamId, teamName, active, finalScore, balance, totalRevenue, inventoryValue, contractRefundValue, ownedStores, classificationStatus`. Final net worth is `finalScore`. With `trace=True`, each post-shopping, pre-action trace row carries `tick, balance, totalRevenue, score, unitsSold`. The first three arrays after `tick` follow the input team order. `unitsSold` follows ascending in-scope store ID. Pass completed matches in game-ID order to `competition_standings` for per-round scores, overall score and worst classification.

Settings use the camel-case `GameInitRequest` names. The Java init DTO requires a name, tick interval, playing tick count, round duration, balance and participant IDs. For convenient offline calls the runner uses “Offline match”, 2,000 ms, **50 ticks**, 10 seconds, 100,000 credits and IDs starting at 1. The 50-tick length is an offline preset. Other shipped defaults include a 250 ms poll, 500 ms cooldown, two stores per team, bids 1 through 1,000,000, a 20% cancellation penalty, a 0.1 duration fraction, ratings 3.0 within 0.5–5.0, demand 1.5, elasticity 3, fulfillment target 0.8, reward 0.02, and stockout and price scales of 0.05. Player visibility flags default off and spectator price visibility defaults on. The kit catalog has one product and tier, PRODUCE/STANDARD. The map loader accepts the kit's three block-list YAML files. [Engine and defaults](../../sim/engine.py), [map loader](../../sim/maps.py), [policy runner](../../sim/run_match.py)

## Running and measuring

Run from the repository root with Python 3.12. All simulator dependencies are in the standard library. The default kit location is the sibling `SpiceRush` directory. Set `SPICERUSH_KIT` to use another copy.

```bash
python3.12 -m sim.run_match --teams 20 --seed 41 --settings '{"playingTicks":200}'
python3.12 -m sim.run_match --map sim/maps/few_big_zones-t12-s3.json --teams 12 --trace
python3.12 -m sim.run_match --policy sim.run_match:ExamplePolicy --policy sim.run_match:ExamplePolicy
python3.12 sim/replay.py
python3.12 sim/replay.py data/probe-logs/run5.jsonl
python3.12 sim/diff_server.py --matches 2 --seed 81024
python3.12 -m sim.run_match --benchmark --teams 20
```

Repeat `--policy module:factory` once per participant. Each zero-argument factory returns a fresh policy. Match output is JSON. The replay and differential commands print mismatches and return a nonzero exit status on a failed check. The differential run needs the built jar and `~/.local/opt/jdk25/bin/java`. It checks both ports, starts Java in a fresh temporary directory, reads the local admin credential at runtime from the environment or kit README, and obtains new team credentials in memory. It runs both auction modes and removes its temporary state after Java exits.

The benchmark used CPython 3.12.3 on an Intel Core i7-1065G7, one process pinned to CPU 0, five repetitions of 2,000 playing ticks, 20 teams and the default 24-store map. Engine-only timing covers `step()` with all 24 stores owned, long-lived contracts and competing prices. End-to-end timing includes the auction, 20 callback views per tick, policy decisions, 25-tick renewals and final scoring, with trace disabled. The observed ranges were **12,381–14,968 engine ticks/s** and **2,477–2,871 end-to-end ticks/s**. Policies that inspect more fields, send more actions or request traces will have different throughput.
