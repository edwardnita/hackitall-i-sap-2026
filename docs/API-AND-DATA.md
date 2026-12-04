# Spice Rush: player API and data inventory

Source: the organisers' kit `SpiceRush` (Spring Boot, package `com.hackathon.retail`). Every claim is "from code" unless marked "verified", which means it was also seen in a local match (see `STRATEGY.md`, Evidence); the file and method are given in brackets. Paths are relative to `game-server/src/main/java/com/hackathon/retail/` unless noted. Credentials are written as `<TEAM_API_KEY>` and `<ADMIN_SECRET>`. Items marked "live, 4 Dec" come from `docs/reviews/api-dissection.md` (five local games, flags all off and all on). Where README or manual and code disagree, the code wins (none found in the player-facing parts).

## Summary

1. The endpoint list has 12 player method/path pairs plus SSE when conditional supplier links are included, or 11 plus SSE when excluded. On the game port `/health` answers 403; health and metrics live on the management port (default 8080). The static player and renderer folders are served from a path relative to the server's working folder and answered 403 when the server was started elsewhere (live, 4 Dec). `/metrics` requires `<ADMIN_SECRET>`.
2. One fair lock covers annotated paths, including ticks, writes, team identification and stream registration. Ordinary reads bypass it. A live tick counter can lead committed rows.
3. Bid, submit, cancel and price writes return an empty 200. Submission emits no event. A private `contracts` snapshot on connect or cancel can show a queued ID before the next tick.
4. `/leaderboard` returns scoped competitors' scores, balances and revenues. A regular `tick` carries these after shopping. A connect snapshot includes a leaderboard in any phase.
5. Regular `zone-stats` frames give the selected zones, member stores, owners and ratings after shopping. Connect snapshots omit this frame. `/game/map` needs archived renderer geometry.
6. Visibility flags (default off): `publicStoreVisibility`, `playerStoreRevenueVisibility`, `playerStoreRevenueSummaryVisibility`, `playerSupplierAssociationsVisibility`, `exposeQueuedDemand`.
7. Auction is first-price with no cash reserved at bid time; an ineligible or broke top bidder falls through to the next bid.
8. Defaults are 1,000 requests/s per team, 100 mutations/s, 500 ms between admitted bids and 12 stream opens/min. Body or rule failures after bid admission spend the bid slot.
9. `endTick` is fixed at submission. Refund equals basis minus floor(basis × penaltyPercent/100), clamped to the original prepayment range. See Cancel for the queued and active bases.
10. Errors can reveal the maximum duration in ticks and the current high bid. The duration error prints only the limit.

## 1. Endpoints

Auth: header `X-Api-Key: <TEAM_API_KEY>` (regex `[A-Za-z0-9\-_]{1,64}`). A key in a URL gives 400 "Send API keys in the X-Api-Key header, never in a URL". Missing/invalid key: 401 `{"error":"Invalid or missing API key"}`. [config/ApiKeyFilter.doFilter, InputSanitizer.sanitizeApiKey]

The key filter skips `/health`, `/metrics` and its subpaths, `/admin/*` except `/admin/supplier-links`, `/player/*` and `/map-renderer/*`. Spring Security permits `/actuator/**`, but that path still passes through the key filter. Management exposes health and metrics on port 8080. `/metrics` requires admin credentials. `/generator/**` is denied, CSRF is off and frames are denied. [ApiKeyFilter, SecurityConfig, application.yml]

Phases: LOBBY, AUCTION, PLAYING, FINISHED. Every response carries `X-Request-Id` (UUID). [config/GameRequestContextFilter]

### GET /game/state  (key; any phase)
[api/GameController.state]. Fields in order:
- `phase`, `gameName` (null with no active game), `mapId`
- `auctionSettings`: `startingBalance`, `roundDurationSeconds`, `pollIntervalMs`, `bidCooldownMs`, `maxStoresPerTeam`, `minBid`, `maxBid`
- `teamDisplayNames`: `{teamName: displayName}`
- `lobbyTeams` (LOBBY only): `[{name, displayName, connected}]`, Spectator excluded once a game is published. Before publish, `teamDisplayNames` and `lobbyTeams` list every team registered on the server, Spectator included. `connected` means an open stream only; `/teams/me` does not set it (live, 4 Dec)
- `tick`, `storeRevenueVisible`, `storeRevenueSummaryVisible`, `supplierAssociationsVisible`
- `stores`: `[{id, name, rating, owner (team name or null), pricing, financials}]`
- `zones`: `[{id, name, population, storeIds}]`. **`storeIds` (kit commit `82f6e7e`, 4 Dec): the ids of all outposts in the zone, as numbers, loaded with the zone in one query.** Membership is readable from this one call in any phase. Zones are those of the selected game's map; with no game selected the server uses the map named Default, so tie what is read to `mapId`. No promised order.

`pricing` is null when hidden. With `publicStoreVisibility` on it is `[]` on every store, unowned ones included, so the flag can be read in LOBBY or AUCTION (live, 4 Dec). The owner and admin can read prices. With `publicStoreVisibility` enabled, every viewer can read them. Spectator also sees them when `spectatorPriceVisibility` is on (default true). `financials` is null when hidden. Otherwise it includes `tick`, plus `totalRevenue` for revenue visibility and `windowTicks`, `recentRevenue`, `previousRevenue` for summary visibility. These flags apply to all stores. [GameController.canReadPrices, StoreFinancialsService.summarize]

At completed tick t, `recentRevenue` sums transaction revenue over (t−5,t] and `previousRevenue` sums (t−10,t−5]. `windowTicks` is 5. `totalRevenue` sums all rows through t. [StoreFinancialsService, TransactionRepository.summarizeRevenueByStoreIds]

### GET /game/map  (key; any phase)
[api/GameMapController]. Returns `{mapId, data}`, `Cache-Control: no-store`. Without a map, archive or any geometry files, `data` is null. When any geometry file is present the renderer requires all three: `outline.json`, `stores-geo.json`, `zones-geo.json`. [MapUploadService.getRendererData]
- `stores`: `[{name, shelfCapacity, lng, lat, zones:[zone names]}]`
- `zones`: `[{name, population, c, center[lng,lat], radiusMeters}]`
- `outline`: name, description, bbox, boundary, silhouette, region, scenery (decorative), sceneryThemeOverrides
- Not included: `generation.json`, YAML, hidden settings. The bundled map has 24 stores and 8 zones. [player-console/assets/*.json]
- `zones.yaml` defines economic membership. With the announced `zones[].storeIds` in `/game/state` this is the first source; `zoneNames` at OPEN and `zone-stats` confirm it. Without the field: this endpoint when it serves the map, otherwise lot by lot. Cross-matching the bundled Default assets by name is dropped (uploads can rename entities). [MapConfigLoader, MapUploadService, WebConfig, SimulationEngine]

### GET /stores/{id}  (key)
Always includes `id`, `name`, `rating`, `shelfCapacity`, `owner` and nullable `financials`. `inventory` contains `[{productCategory, qualityTier, quantity}]` for the owner, Spectator or public store visibility. `pricing` follows the state price permissions, including admin access. Hidden inventory and pricing keys are omitted. Errors: 404 `{"error":"Store not found: id"}` or "...in the selected game map: id". [GameController.store]

### GET /suppliers  (key)
`[{id, name, productCategory, qualityTier, pricePerUnit, capacityPerTick, usedCapacity}]`. `usedCapacity` counts ACTIVE reservations. `activeTeams` lists their sorted team names when associations are visible, otherwise null. With `exposeQueuedDemand`, `queuedQuantity` sums waiting `quantityPerTick` across offers. Neither quantity gives queue priority. [GameController.suppliers]

### GET /admin/supplier-links  (team key or admin)
`[{supplierId, storeId, teamName, status}]`. Team keys work only if `playerSupplierAssociationsVisibility` is on (or team is Spectator); else 403 `{"error":"Supplier links are not visible to this viewer"}`. Players see ACTIVE only; Spectator/admin also QUEUED. [api/SupplierLinksController]

### GET /leaderboard  (key; any phase)
`[{teamName, score, balance, totalRevenue, classificationStatus?, dsqReason?}]`, sorted by descending score for selected participants, excluding Spectator. `classificationStatus` and `dsqReason` are absent from this response and null in `tick` events during play; they are filled (DNS/DNQ) only after FINISHED or a cancel (live, 4 Dec). A key outside the game can still read `/game/state`, `/leaderboard` and the full stream of the running game; only its actions get 403 `NOT_PARTICIPANT` (live, 4 Dec). Frozen after FINISHED. Score = balance + inventory at each SKU's cheapest scoped list price + current cancellation value of QUEUED and ACTIVE contracts. [ScoringService]

### GET /teams/me  (key)
`{teamName, displayName, balance}`. Side effect under the lock: marks the team "identified/active" in LOBBY, or in AUCTION/PLAYING if on the roster. [GameController, @GameMutation]

### PUT /teams/me  (key; LOBBY only)
Body `{displayName}`. Returns `{teamName, displayName, balance}`. Outside LOBBY: 409 `{"error":"Display names can only be changed in the lobby"}`. Names are NFC-normalised, trimmed, at most 40 code points, with no control/bidi characters and at least one visible character. For uniqueness, strip comparison-ignorable code points, apply NFKC, uppercase with `Locale.ROOT`, then apply NFKC again. Fold internal runs of spaces/fillers to one space and discard leading/trailing runs. Conflicts return 409 `DISPLAY_NAME_TAKEN` ("Display name is already used or reserved by another team"). Other validation returns 400 `{"error":...}`. [TeamProfileController, DisplayNameValidator]

### POST /auction/bid  (key; AUCTION)
Body `{roundId: int>0, amount: int>=1}` (JSON integer tokens only). 200 empty. [api/AuctionController, dto/BidRequest]

### POST /contracts  (key; PLAYING)
Body `{supplierId>0, storeId>0, quantityPerTick>=1, offeredPrice 1..1,000,000, durationTicks>=1}`. 200 empty, no id returned. Total cost = offeredPrice x quantityPerTick x durationTicks, debited up front. [api/ContractController, dto/ContractRequest]

### DELETE /contracts/{id}  (key; PLAYING)
Path id must be positive. 200 empty. [ContractController]

### PUT /stores/{id}/pricing  (key; AUCTION or PLAYING)
Body `{productCategory, qualityTier, price}`; category/tier match `[A-Z][A-Z0-9_]{1,19}`; price 1..1,000,000. 200 empty. The only catalog pair in the bundled data is PRODUCE/STANDARD. [api/PricingController, dto/PricingRequest, config/products.yaml]

### GET /stream  (key header; SSE)
See section 2. A team `apiKey` query parameter gets 400 from `ApiKeyFilter` before the stream controller's 403 check. Use `X-Api-Key: <TEAM_API_KEY>`. [ApiKeyFilter, SseController]

### Unauthenticated
By the filter rules `GET /health`, static `/player/*`, `/map-renderer/*` and admin HTML/JS/CSS need no key. Live (4 Dec): `/health` on the game port gave 403 with an empty body (the health answer is on the management port), and the static folders gave 403 because they are resolved relative to the server's working folder. `/actuator/**` has a Security permit rule but still passes through the key filter. `/metrics` and admin API routes require `<ADMIN_SECRET>`, with separate viewer checks for supplier links. [SecurityConfig, ApiKeyFilter, AdminSecretFilter]

### Body and JSON rules
- Noninteger JSON ID tokens (string, decimal or exponent) get 400 `{"error":"Entity IDs must be integer JSON numbers"}`. Missing or null required IDs use field validation, e.g. `{"errors":{"roundId":"roundId is required"}}`. For other strict integer fields, invalid tokens or null get `{"error":"<field> must be an integer JSON number"}`. [StrictIdDeserializer, StrictIntegerDeserializer, BidRequest, GlobalExceptionHandler]
- Bean validation failure: 400 `{"errors":{field: message}}`. Unparseable JSON: 400 `{"error":"Request body must contain valid JSON"}`.
- Body limit 65,536 bytes for JSON; over it 413 `{"error":"JSON request body exceeds the configured size limit"}` (immediate on Content-Length, otherwise while streaming). [config/JsonBodyLimitFilter]

## 2. SSE events

One stream per team identity. A new one completes the old. `SecurityProperties` sets lifetime (30 min) and heartbeat delay (15 s, named `heartbeat` with data `{}`). `SseProperties` sets the per-identity queue (32) and send timeout (2 s). Overflow or a stalled send disconnects. Frames use `event:<name>` and `data:<json>`, without `id:`, `retry:` or Last-Event-ID resume. The auction deadline is `endsAtEpochMs`. [SseService, SseProperties, SecurityProperties]

Open refusals: 429 `STREAM_RECONNECT_LIMIT` at 12/min has `X-Limit-Budget: stream_reconnects` and `Retry-After: 1`. **Live (4 Dec): a client that sends `Accept: text/event-stream` (the Go bot and `tools/localkit.py` do) gets HTTP 500 with an empty body instead**, because the JSON error cannot be written as an event stream. Send no `Accept` header, and treat a 500 on `/stream` as this limit: wait at least 60 s. Shutdown, a closing writer or a full queue returns 503 `STREAM_BUSY`. The 64-writer-identity cap returns 503 `STREAM_CAPACITY`. Both 503s have `X-Limit-Budget: stream_admission` with no guaranteed `Retry-After`. [SseService, GlobalExceptionHandler]

An ordinary team connect snapshot sends `tick` (live or frozen scoped leaderboard), one `auction` OPEN with round ID per open lot during AUCTION, then private `market` and `contracts` frames. It omits `zone-stats`. [SnapshotService.sendSnapshot]

| Event | Fields | Sent when | To | Rival data |
|---|---|---|---|---|
| `tick` | `tick`, `phase`, `leaderboard[{teamName, score, balance, totalRevenue, classificationStatus, dsqReason}]` | after each committed shopping tick (last is FINISHED), on connect, and on game cancellation (FINISHED) | all, or connecting viewer | scoped competitors' cash, revenue, score |
| `zone-stats` | `zones[{zoneId, zoneName, population, stores[{storeId, storeName, rating, ownerTeam}]}]` | after shopping on each play tick | all | scoped stores' ratings, owners and zone membership |
| `market` | `stores[{storeId, storeName, rating, shelfCapacity, usedShelfSpace, inventory[{productCategory, qualityTier, quantity}]}]` | every tick, snapshot | owner only (own stores) | no |
| `contracts` | `contracts[{contractId, supplierId, supplierName, storeId, quantityPerTick, offeredPrice, durationTicks, startTick (null while queued), endTick, status}]`, `expired[ids]`, `cancelled[ids]` (both omitted if empty) | play tick, connect, or contract DELETE after commit. Terminal IDs once per connection | owner only | no |
| `auction` | `roundId`, `storeName`, `shelfCapacity`, `currentHighBid` (0 if none), `currentLeader` (nullable), `endsAtEpochMs`, `restricted`, `status` OPEN/CLOSED, `zoneNames`, `winOutcome` (null while OPEN) | changed OPENs on processed polls, open lots on connect, CLOSED at settlement | all, or connecting viewer | HIGH_BIDDER identifies winner and price from leader and high. On FALLBACK look up owner |

Order within a tick: `tick`, `zone-stats`, then per team `market`, `contracts`. There is no event on bid acceptance. `winOutcome` values: HIGH_BIDDER, FALLBACK, NO_BIDS, NO_WINNER. On FALLBACK `currentLeader` is the top bidder, not the winner. [SimulationEngine.broadcastEvents, AuctionService, dto events]

Not read: `playbot/internal/client/sse.go` parses `event:` and `data:` lines only and sets `Accept: text/event-stream`; the console client reconnects after 1 s doubling to 10 s, honours `Retry-After`, and treats 45 s of silence as idle. [playbot/internal/client/sse.go, player-console/js/sse.mjs]

## 3. Errors and the order checks run

Error shapes: game-rule errors `{"code","error"}`; `IllegalArgumentException` 400, `IllegalStateException` 409, `SecurityException` 403, `NoSuchElementException` 404, all `{"error"}` without a code. [config/GlobalExceptionHandler, service/GameRuleException]

The JSON limit can reject a declared oversized body before parsing, or reject a streamed body while it is read. The authenticated request limiter and bid filter share the same post-auth ordering anchor. Their relative rejection order is unspecified here. The bid filter checks credentials (401 `INVALID_API_KEY`), generation (409 `GAME_RESET`), phase (409 `WRONG_PHASE`) and roster (403 `NOT_PARTICIPANT`) before cooldown (429 `BID_RATE_LIMITED`, `retryAfterMs`, `X-Limit-Budget: auction_bid`, `Retry-After`). [SecurityConfig, JsonBodyLimitFilter, AuctionBidFilter]

### Bid [service/AuctionService.placeBid]
1. 409 `WRONG_PHASE` "Bidding is only available during AUCTION"
2. 400 `BID_OUT_OF_RANGE` "Bid must be between {min} and {max}" (public values)
3. 409 `NO_OPEN_ROUND` "No open auction round with that id"
4. 409 `WRONG_ROUND` "Round is outside the running game"
5. 409 `ROUND_CLOSED` "Auction round has closed"
6. 409 `ROUND_EXPIRED` "Auction round has expired" (server clock, endTime exclusive)
7. 403 `NOT_PARTICIPANT` "Team is not an auction participant" / "Team is not a game participant"; `TEAM_CLASSIFIED` "Team is classified as {DNS/DNQ/DSQ} and may not take game actions"
8. 409 `STORE_LIMIT_REACHED` "Team has reached the store ownership limit"
9. 400 `BID_TOO_LOW` "Bid must exceed current high bid of {n}" (leaks current high bid); 409 `ALREADY_LEADING` "Team is already leading this auction"
10. 400 `INSUFFICIENT_FUNDS` "Insufficient balance: have {b}, bid {a}". On an affordable bid the server checks the deadline a second time just before saving. Both server instants must be strictly before `endTime`.

### Contract [service/ContractService.submitContract]
1. 409 `WRONG_PHASE` "Supplier contracts are only available during PLAYING"
2. 403 `NOT_PARTICIPANT` / `TEAM_CLASSIFIED`
3. 409 `OUTSIDE_GAME_MAP` "Supplier/Store is outside the selected game map"
4. 400 `{"error":"Supplier not found: id"}` / "Store not found: id" (no code)
5. 400 "Team does not own store {id}"
6. 400 "Price, quantity and duration must be positive"
7. 400 "offeredPrice must be at least the supplier's listed price of {n}"
8. 400 "Quantity per tick must not exceed supplier capacity of {n}" (capacity is per-supplier total, not remaining)
9. 400 "Contract duration must not exceed the limit of {n} ticks". This prints only L = max(1, min(T, floor(T × f))), where T is the configured playing ticks and f is the configured fraction.
10. 400 "Contract cost exceeds the supported range"
11. 429 `CONTRACT_LIMIT` "The team contract budget is exhausted". Default caps are 5,000 stored and 256 live. Both return the same text without a numeric limit.
12. 400 "Insufficient balance: need {totalCost}" (no code)

### Cancel [ContractService.cancelContract]
409 `WRONG_PHASE`, 403 participant checks, 400 "Contract not found: id", 409 `OUTSIDE_GAME` "Contract is outside the running game", 400 "Contract does not belong to this team", or 409 `{"error":"Contract already CANCELLED"}` (or EXPIRED). Let b = quantity × offer, D = duration, a = activation tick, e = submission tick + D and h = penaltyPercent/100. Queued basis B = bD before e and zero when due. Active B = b × max(0, D − (now − a)). Refund = max(0, min(bD, B − floor(hB))). At 20%, B=32 returns 26. Natural expiry credits zero (live, 4 Dec: a QUEUED contract that never activated lost its whole 45,068 prepayment; the score fell at `endTick`). Ownership is checked before status, so the errors leak nothing about a rival's contract. DELETE releases active capacity and sends only the owner's `contracts` snapshot after commit. [ContractService, ContractRefundCalculator]

### Pricing [service/PricingService.setPrice]
1. 409 `WRONG_PHASE` "Prices can only change during AUCTION or PLAYING"
2. 403 participant checks
3. 409 `OUTSIDE_GAME_MAP` "Store is outside the selected game map" before store lookup
4. 400 "Store not found: id"
5. 400 "Team does not own store {id}"
6. 400 "Price must be at least 1"
7. 400 "Product category and quality tier must be provided"
8. 400 "Unknown product category and quality tier: {c}/{q}" (confirms the catalog)

Setting the same price again returns early without change. Price history (512 per SKU) is kept but not exposed.

## 4. Rate limits and cooldowns

Token buckets with continuous refill, start full, no boundary reset. [config/RequestRateLimiter, AuthenticatedRequestLimitFilter]

| Bucket | Rate | Burst | Budget header |
|---|---|---|---|
| per team, all requests incl. stream opens | 1000/s | 2000 | `requests` |
| per team, non-GET/HEAD/OPTIONS | 100/s | 200 | `mutations` |
| per socket IP, team credential checks including missing/invalid keys | 4000/s | 8000 | `authentication` |
| per IP, failed auth (only failures consume) | 30/min | 30 | `failed_authentication` |
| bid cooldown per team | 500 ms (`auctionBidCooldownMs`, published in `auctionSettings`) | n/a | `auction_bid` |
| stream reconnects per team | 12/min | 12 | `stream_reconnects` |

- IP and per-identity bucket denials return 429 `REQUEST_LIMIT`, `Retry-After: 1` and the refusing `X-Limit-Budget`. Each passed check spends its token. A mutation denial still spends the general request token. The shared request limiter and the separate stream-open limiter each track up to 512 bucket entries by default. A new key at capacity evicts entries idle over 120 s and can still fail if full.
- Bid cooldown returns `BID_RATE_LIMITED`. Stream-open refusals use `STREAM_RECONNECT_LIMIT` (429, or 500 with an empty body when the client sent `Accept: text/event-stream`) or `STREAM_BUSY`/`STREAM_CAPACITY` (503), as in section 2. Either contract count cap returns 429 `CONTRACT_LIMIT` and `Retry-After: 1`.
- A bid that passes the cooldown gate stamps it even if parsing or later rule checks fail. A pre-gate rejection or cooldown denial leaves the stamp alone. Bid 429 reports the remaining wait rounded up in `retryAfterMs`, with `Retry-After` rounded up to seconds, minimum 1. [AuctionBidLimiter]
- No rate-limit headers are sent on success (not found in the filters).
- Compression, HTTP/2 and keep-alive: not configured in `application.yml`, so Spring Boot defaults apply (compression off, HTTP/2 off, Tomcat keep-alive on). A reverse proxy at the event could differ; not determinable from code.
- Default play tick 2,000 ms, auction poll 250 ms, lot 10 s. Each timer advances from its own prior scheduled time. The first processed expiry poll advances the lot (parallel batch once all deadlines pass). Lock contention and SSE delay vary. Tick 1 can take the lock before a client at transition. [GameService, SimulationEngine]

## 5. What we can know about rivals

| Item | Visibility | Where |
|---|---|---|
| Team names, display names, connected (LOBBY) | public | `/game/state`. Before publish: every registered team. `connected` = open stream |
| How many contracts all rivals submitted (queued ones included) | computable | contract ids are one counter for the whole server: the gap between two of our ids. Auction round ids too: the first lot id shows how many lots the server ran before. Usable as a tactic (owner's decision, 4 Dec) |
| A rival's contract: units, supplier, price, length | computable | leaderboard Δ + `usedCapacity` Δ, section 8 |
| A rival's empty shelf and fulfilment rate | computable | rating step per tick, section 8 |
| Score, balance, total revenue | scoped competitors | `/leaderboard`, connect snapshot and regular post-shopping `tick` |
| Store owner and rating | public | `/game/state`, `zone-stats` |
| Store membership, shelf capacity, coordinates | membership public once `zones[].storeIds` is live; coordinates need archived geometry | `/game/state` `zones[].storeIds` (in the kit since commit `82f6e7e`); `/game/map` for geometry. OPEN and regular `zone-stats` confirm membership. `/stores/{id}` gives capacity |
| Auction leader and high bid | public | `auction` event |
| Supplier `usedCapacity` (ACTIVE reserved units per tick) | public | `/suppliers` |
| Rival store revenue (total, last 5, previous 5) | flag only | `playerStoreRevenueVisibility`, `...SummaryVisibility` |
| Rival prices and inventory | team needs `publicStoreVisibility` | Spectator sees inventory and has a separate price flag. Admin can always read prices |
| Which team supplies which store | flag only | `playerSupplierAssociationsVisibility` |
| Queued supplier demand | flag only | `exposeQueuedDemand` |
| Rival contracts (ids, prices, durations) | never | owner-only `contracts` event |
| Rival bids other than the high bid | never | not exposed |
| Rival price history | never | not exposed |
| Rival API keys | never | stored as SHA-256 hashes (README) |

## 6. Game settings

Game defaults come from `GameProperties` and are stored at init (`GameService.applyGameParams`). Server-wide SSE, security and storage settings in the table name their property class. `GameInitRequest` sets admin input limits (name <= 200, tickIntervalMs 500..60000, playingTicks 1..100000, auction round 1..600 s, startingBalance 1..10,000,000, auctionStrategy SEQUENTIAL or ZONE_PARALLEL).

| Setting | Default | Player can read? |
|---|---|---|
| startingBalance | 100000 | yes, `auctionSettings` |
| tickIntervalMs | 2000 | no (observe from events) |
| playingTicks | required per game (README local preset 50) | hidden. A known fraction and the duration limit constrain T |
| auctionRoundDurationSeconds | 10 | yes |
| auctionPollIntervalMs | 250 | yes |
| auctionBidCooldownMs | 500 | yes |
| auctionMaxStoresPerTeam | 2 | yes |
| auctionMinBid / auctionMaxBid | 1 / 1,000,000 | yes |
| auctionStrategy | SEQUENTIAL | no; infer from `auction` events |
| sseQueueCapacity / sseSendTimeoutMs (`SseProperties`) | 32 / 2000 | no |
| streamLifetimeMs / streamHeartbeatMs (`SecurityProperties`) | 1,800,000 / 15,000 | no |
| contractCancelPenaltyPercent | 20 | admin status only. Players need the announced penalty or can constrain it from an observed refund |
| maxContractDurationFraction | 0.1 | hidden. The error prints L alone. All five archived review runs used 0.5 |
| initialRating / minRating / maxRating | 3.0 / 0.5 / 5.0 | no; ratings observable |
| demandPerCustomer | 1.5 | no; infer |
| demandElasticityK | 3 | no; infer |
| fulfillmentTarget / fulfillmentRewardScale | 0.8 / 0.02 | no |
| stockoutPenaltyScale / ratingDeltaScale | 0.05 / 0.05 | no |
| publicStoreVisibility | false | yes, before the auction: `stores[].pricing` is `[]` (on) or `null` (off) on every store; `/stores/{id}` then has an `inventory` key |
| exposeQueuedDemand | false | indirectly (`queuedQuantity` present) |
| spectatorPriceVisibility | true | no |
| playerStoreRevenueVisibility / SummaryVisibility | false / false | yes, `storeRevenueVisible`, `storeRevenueSummaryVisible` |
| playerSupplierAssociationsVisibility | false | yes, `supplierAssociationsVisible` |
| maxContractsPerTeam / maxLiveContractsPerTeam (`SecurityProperties`) | 5000 / 256 | both return the same `CONTRACT_LIMIT` text without the cap |
| pricingHistoryPerVariant (`SecurityProperties`) | 512 | no |
| bundled map | 24 stores (shelf 220..440), 8 zones (pop 220..450), 7 suppliers (price 18..24, capacity 593..793) | names and populations in state, geometry if available, suppliers via API |

The bundled `generation.json` config (demandPerCustomer 1.66, basePrices PRODUCE/STANDARD 22) is admin-only (`/admin/map/{id}/configuration`) and not sent to players; the per-game value is what matters.

## 7. Surprising findings (all within the rules)

Timing and mechanics [service/SimulationEngine, ContractService]
- Tick order: increment, deliveries (contracts ACTIVE at tick start), supplier queue (expire due, then activate), expiry (endTick <= tick, after delivery, so a contract delivers on its final tick), shopping, finish check, broadcast.
- A contract activated at tick t delivers from t+1. `endTick = submittedTick + durationTicks` is fixed at submission, so queue time is lost. Capacity is reserved at activation.
- Queued contracts per supplier activate by `offeredPrice` descending, so a higher `offeredPrice` jumps the queue. Overpaying costs real cash (stored price is the offered price). At equal price the earliest contract (lowest id) goes first, because the query is ordered by id and the sort is stable [SupplierContractRepository.findScopedContracts]. Verified: two 400-unit contracts at the same price on a 593-unit drill, the first became ACTIVE, the second stayed QUEUED, and a later 150-unit one that still fitted was activated ahead of it. Client send order can differ from contract ID order.
- Delivery is min(quantityPerTick, shelfCapacity - stock): over-contracting beyond shelf space is paid for but not delivered.
- Annotated writes, ticks, identification and stream registration share a fair lock. A sale tick commits before its SSE frames go out. Ordinary reads can see a live tick ahead of committed rows.

Auction [AuctionService, AuctionBidLimiter]
- First-price. No cash is reserved, so a team can bid beyond its cash across rounds; at close an unaffordable top bid is skipped (FALLBACK). Bids do not carry across rounds.
- A new bid must exceed the actual high, pass the legal range, eligibility, slot and cash checks, and come from a team other than the leader. Equal bids get `BID_TOO_LOW`. The first bid at a shared hard ceiling can secure the lead. Settlement scans all saved bids anew by descending amount and ascending timestamp.
- The server checks its clock after locking the round and again before saving. Both instants must be strictly before `endTime`. The wire deadline is truncated to milliseconds. Closure waits for a processed expiry poll. Lock and SSE delays can exceed the nominal poll period.
- ZONE_PARALLEL rounds close by leading bid desc, so a high bid in one round can force a later round to a lower bid. SEQUENTIAL opens the lowest pending round ID. The set iteration that assigns those IDs has unspecified store order.
- Starting the auction opens the first lot or batch in the same transaction. Normal final settlement starts PLAYING and returns without broadcasting a transition tick.
- An invalid body or game-rule failure after bid admission consumes a bid slot. Pre-gate rejects and cooldown denials leave the stamp alone.

Demand and pricing [SimulationEngine]
- An unset price is 0. Free sales generate no revenue but count toward fulfillment and the zone's unit-weighted SKU average. Fulfillment raises rating only above target with positive reward scale.
- For a positive SKU average and k > 0, willing fraction = max(0, 1 − price/(k × mean scoped supplier list price)). At or above that threshold willingness is zero. The default k is 3. A missing or nonpositive average or nonpositive k gives fraction 1.
- Count participating owned stores even when empty. customers = round(population × rating / sum of included ratings), pool = round(customers × demandPerCustomer), willing = round(pool × willing fraction). Java rounds nonnegative halves up. For each SKU, cap zone demand by its remaining pool and split min(stock, total demand) proportionally by zone, largest remainder first, then lowest zone ID.
- Each zone/SKU price term requires at least two distinct selling stores and a positive unit-weighted average. Weight its contribution by the share of all units sold at that store.
- Price and offered price caps are 1,000,000; cost overflow is checked.

Information exposure
- The leaderboard is scoped. Regular `tick` and `zone-stats` follow shopping. Connect includes `tick` and omits `zone-stats`. `/game/map` needs archived geometry. `/suppliers.usedCapacity` gives ACTIVE reservations and optional `queuedQuantity` sums waiting units.
- Revenue flags apply to all stores, so enabling them exposes rivals.
- On CLOSED with HIGH_BIDDER, `currentLeader` won at `currentHighBid`. On FALLBACK these fields describe the skipped high bid. Look up the owner in `/game/state` or `/stores/{id}`.
- Errors leak the contract duration limit and the current high bid. `GET /teams/me` has a side effect (marks you active).
- Contract ids are not returned by POST; read them from `contracts` events.
- The Spectator identity sees inventory and QUEUED links. Its access to hidden prices depends on `spectatorPriceVisibility`.

Infrastructure
- `/health` and static player, renderer and admin UI assets are public. `/actuator/**` still passes through the key filter. `/metrics` requires `<ADMIN_SECRET>`. Admin reads (`/game/state`, `/game/map`, `/suppliers`, `/stores/{n}`, `/stream`, `/admin/supplier-links`) accept `X-Admin-Secret: <ADMIN_SECRET>`. [ApiKeyFilter, AdminSecretFilter, SecurityConfig]
- Failed auth is limited per IP (30/min); do not brute-force. Local profile admin secret is a known placeholder; other profiles require a strong one. [CredentialPolicy]
- Stream replacement: opening a second stream with the same key closes the first; use only one per team (Spectator for monitoring).

## 8. What we can compute from public data

The table uses ordinary player data. The optional queued total requires `exposeQueuedDemand`. "Verified" items matched a local match to the printed precision.

| Hidden value | How to get it | Status |
|---|---|---|
| Round length T | Oversized duration in PLAYING reveals L = max(1, min(T, floor(T × f))). If f=0.1, L=5 permits 50…59 ticks and L=1 permits 1…19. Without f the error alone gives no exact horizon | from code |
| Tick interval | Estimate from several regular `tick` arrivals. Lock waits and stream latency affect spacing | measured locally |
| Store to zone membership | `zones[].storeIds` in `/game/state` (in the kit since commit `82f6e7e`). Fallback: archived renderer geometry, then lot by lot. Confirm with `zoneNames` at OPEN and `zone-stats` on play ticks | from code, not yet called live; fallbacks from code |
| Our customers and pool | Use population and all participating owners' store ratings in the zone. Round customers, then multiply by known demandPerCustomer and round again | verified |
| demandPerCustomer, k | Two selling prices constrain intervals in (d,k). The pool is round(customers × d), with customers already rounded. A sellout gives only a lower bound on willing units | from code |
| Zone average price | With all sales at one price against one qualifying average, set u = (unclamped rating change − known fulfillment term) / γ, γ > 0. Then avg = price / (1 − u) when the denominator is nonzero | verified under these conditions |
| A rival's price in our zone | Under the same conditions for the rival and a known average, price = avg × (1 − u). One rival dumping at 1 was recovered as 1.00 | verified, one match |
| A rival's units sold | ΔtotalRevenue / price over aligned sales, only if one known positive price covers all the team's sales. Zero-price units leave no receipts | from code |
| A rival's net contract prepayment | During PLAYING, ΔtotalRevenue − Δbalance = signing debits − cancellation refunds. Auction awards debit cash separately. Δscore − Δbalance mixes inventory and live refund value | from code |
| A rival's contract, piece by piece | spend = ΔtotalRevenue − Δbalance (exact). Units per supplier = `usedCapacity` Δ at activation, one tick later. Then spend = Σ q × p × D gives price and length. Blind when two rivals activate on the same supplier in the same tick, or the offer is above list. A cash drop without a `usedCapacity` rise is a queued order | verified live, 4 Dec (57,546 = 148×18×6 + 155×19×6 + 181×22×6) |
| A rival's stockout and fulfilment | An owned store that sells nothing loses exactly 0.040 per tick; full fulfilment gains exactly 0.004. In between f = 0.8 + Δ/0.02 (Δ ≥ 0) or 0.8 + Δ/0.05 (Δ < 0). Mixed with the price term where 2+ stores sell the SKU in a zone; clamps at 0.5 and 5.0 | verified live, 4 Dec |
| A dead bot | leaderboard row frozen, ratings falling 0.04 per tick | verified live, 4 Dec |
| A rival's stock + live contract value | score − balance (stock at the cheapest list price + refund value) | from code |
| A rival's cancel | balance rises with no revenue, score falls by the penalty, `usedCapacity` falls | verified live, 4 Dec |
| A rival's bidding power | Cash, slots and maxBid bound a legal bid. The actual high and eligibility also matter. At close the server rechecks slots and funds across all saved bids | from code |
| Drill capacity and waiting demand | `usedCapacity` counts ACTIVE reservations. Optional `queuedQuantity` sums waiting quantities without prices or priority. Our QUEUED status says only that our line has yet to activate | from code |
| Auction deadline checks | The −9.9 ms over-balance trial returned 400 `INSUFFICIENT_FUNDS` and used a bid slot. It passed only the first clock check. An affordable bid faces another check just before save | verified first check only |

For a partial qualifying share, inversion also needs the known sale weights and enough information to isolate one price or average. Unknown rival fulfillment, multiple averages, a clamped rating or a shield can hide a dump and its end. Revenue alone need not resolve fulfillment.

## Undetermined

- Tournament game settings (playingTicks, auction strategy, visibility flags and cancellation penalty) are set by the organiser.
- Proxy, TLS, HTTP/2 and compression behaviour of the hosted server.
- Exact filter order (inferred from registration).
- Settled (live, 4 Dec): the SEQUENTIAL lot order changes from game to game and cannot be predicted from ids or errors (`NO_OPEN_ROUND` is the same for a pending and a non-existent lot). ZONE_PARALLEL shows as several OPEN lots with the same `endsAtEpochMs`.
- Domain entities, liquibase seeds and map-renderer were only skimmed; Go bot payload structs (`playbot/internal/client/types.go`) were not compared field by field.
