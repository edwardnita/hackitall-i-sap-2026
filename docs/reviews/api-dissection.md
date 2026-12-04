# Spice Rush API dissection: what a player key can do and see

Date: 2026-12-04. Scope: the organisers' kit `SpiceRush` (game-server source, player-console, map-renderer, playbot, README, GAME_MANUAL). Live proof came from our own local copy of the kit server on port 18110, with management on 18111. I ran 5 short games with 4 local demo teams (Alpha = "us", Beta/Gamma/Delta = rivals, Zeta = non-participant). Credentials are read at run time and never written down: examples use `<TEAM_API_KEY>` and `<ADMIN_SECRET>`.

How to read the labels:
- **verified live**: seen in a local game.
- **source only**: read in code, not exercised.

Source paths are relative to `game-server/src/main/java/com/hackathon/retail/`.

## 1. Five things that matter most

1. **Every rival's money moves are public, every tick.** The leaderboard has every rival's score, balance and totalRevenue. It arrives in each `tick` event and from `GET /leaderboard`, in every phase.
   - `ΔtotalRevenue − Δbalance` is that rival's contract spend minus refunds, exact to the coin.
   - Together with `usedCapacity` deltas on `/suppliers`, you can decompose that spend into supplier × quantity × price × duration.
   - Verified: Beta's −57,546 at tick 2 = 148×18×6 + 155×19×6 + 181×22×6. Gamma's −67,230 decomposed the same way.
2. **Store ratings are a stockout detector.** `zone-stats` and `/game/state` carry every store's rating at full double precision every tick.
   - An owned store with no sales drops exactly **−0.040/tick**.
   - Full fulfilment gains exactly **+0.004/tick**.
   - Anything in between gives the rival's fulfilment rate, except where a price term mixes in (2+ sellers of the same SKU in a zone).
   - Verified both signatures.
3. **Contract ids are one global counter across all teams.** The gap between two of our own contract ids = the number of contracts every other team submitted in between. This includes QUEUED ones, which no other public field reveals unless `exposeQueuedDemand` is on.
   - Verified: our ids 10 and 17, with the rivals' 11–16 in between.
   - Auction `roundId`s are global too. Game 5 started at lot 97, after 4 earlier 24-lot games. So the first lot id on Sunday shows how many lots the server has already run.
4. **Flags are detectable in the first `/game/state`, before the auction.**
   - Three are booleans.
   - `publicStoreVisibility` shows as `pricing: []` instead of `null`, even on unowned stores.
   - `exposeQueuedDemand` shows as an extra `queuedQuantity` key on `/suppliers`.
   - Verified with all flags off and all flags on.
   - With flags on, rivals' live shelf stock, prices, per-store revenue and exact supplier→store links are all readable. The bot should switch on a "full information" mode automatically.
5. **Operational traps we were not handling.** All verified:
   - A second stream on our key (for example, opening the player console) silently kills the bot's stream.
   - The 13th stream open in a minute returns **HTTP 500 with an empty body** (not the documented 429) when the client sends `Accept: text/event-stream`, as our `tools/localkit.py` does.
   - A QUEUED contract that never activates is lost in full: Beta prepaid 45,068 and got nothing back.
   - On `NO_WINNER`/`FALLBACK` the `currentLeader` is not the owner.

## 2. Endpoint reference (player key)

Header: `X-Api-Key: <TEAM_API_KEY>`. Every response carries `X-Request-Id`. A key in the query string gives 400.

| Method, path | Phase | Returns | Rival content | Status |
|---|---|---|---|---|
| GET `/game/state` | any | phase, gameName, mapId, auctionSettings, teamDisplayNames, lobbyTeams (LOBBY), tick, 3 flag booleans, stores[{id, name, rating, owner, pricing, financials}], zones[{id, name, population, storeIds}] (`storeIds` since kit commit `82f6e7e`: the ids of the zone's stores; read from code, not yet called live) | owners, ratings, display names, connected (LOBBY); pricing/financials only with flags | verified live |
| GET `/leaderboard` | any | [{teamName, score, balance, totalRevenue}], sorted by score. classificationStatus/dsqReason appear only once FINISHED | every rival's score, cash, revenue | verified live |
| GET `/suppliers` | any | [{id, name, productCategory, qualityTier, pricePerUnit, capacityPerTick, usedCapacity, activeTeams}] + `queuedQuantity` key if flag | global ACTIVE usage; team names per supplier if flag | verified live |
| GET `/stores/{id}` | any | id, name, rating, shelfCapacity, owner, financials. Plus inventory and pricing only if own, public flag or Spectator; the keys are absent otherwise | stock and prices with public flag | verified live |
| GET `/game/map` | any | {mapId, data}; data null without archived geometry | none | verified live (null) |
| GET `/teams/me` | any | {teamName, displayName, balance}; marks us "identified" (DNS protection) | none | verified live |
| PUT `/teams/me` | LOBBY | {displayName} → 200; 409 DISPLAY_NAME_TAKEN; 409 outside LOBBY | a 409 reveals that a display name is taken | verified live |
| GET `/admin/supplier-links` | any | 403 unless the associations flag is on; then [{supplierId, storeId, teamName, status: ACTIVE}] | exact store↔supplier per rival | verified live |
| POST `/auction/bid` | AUCTION | 200 empty. Errors in section 4 | BID_TOO_LOW shows the high bid (already public) | verified live |
| POST `/contracts` | PLAYING | 200 empty; the id comes only via the `contracts` event | the id gap (finding 3) | verified live |
| DELETE `/contracts/{id}` | PLAYING | 200 empty | errors distinguish "not found" / "does not belong to this team" / OUTSIDE_GAME; ownership is checked before status, so no rival status leaks | source only |
| PUT `/stores/{id}/pricing` | AUCTION, PLAYING | 200 empty | none | verified live |
| GET `/stream` | any | SSE (section 3) | see section 3 | verified live |

Exact responses a team key got from non-player paths on our local server (verified live):

| Path | Team key | No key |
|---|---|---|
| `/admin/status`, `/admin/games`, `/admin/teams`, `/admin/lobby`, `/admin/maps`, `/metrics` | 401 `{"error":"Invalid or missing admin secret"}` | same |
| `/actuator`, `/actuator/health`, `/h2-console` | 404 Spring error JSON | 401 key error |
| `/generator` | 403 Spring error JSON | 401 |
| `/health` on the main port | 403, empty body | 403 |
| `/health` on the management port (default 8080, separate) | `{"groups":["liveness","readiness"],"status":"UP"}`, no details | same |
| `/player/`, `/map-renderer/` | 403 here: static files are served from a path relative to the server's working folder, so they are only reachable when run from the kit folder | same |

Response headers on success: X-Request-Id, nosniff, no-store cache headers, X-Frame-Options DENY. There are no rate-limit headers and no server or version header. The request id is a random UUID, so it leaks nothing.

## 3. Stream events

One stream per team key. A new stream completes the old one; verified: our first reader closed as soon as the second opened. The heartbeat event `heartbeat {}` arrives every 15 s.

| Event | Payload | When | To | Rival content | Status |
|---|---|---|---|---|---|
| `tick` | tick, phase, leaderboard[{teamName, score, balance, totalRevenue, classificationStatus, dsqReason}] | after each play tick; on connect; FINISHED at the end or on cancel | all | everyone's score, cash, revenue; classification after the end | verified live |
| `zone-stats` | zones[{zoneId, zoneName, population, stores[{storeId, storeName, rating, ownerTeam}]}] | after each play tick; not sent on connect | all | ratings, owners, zone membership | verified live |
| `auction` | roundId, storeName, shelfCapacity, currentHighBid, currentLeader, endsAtEpochMs, restricted, status, zoneNames, winOutcome | on a change (polled every 250 ms); open lots on connect; CLOSED at settlement | all, including non-participants | leader team and high bid live | verified live; about 120 ms from a bid to its event |
| `market` | our stores: rating, shelfCapacity, usedShelfSpace, inventory | each tick, connect | owner | none | verified live |
| `contracts` | our contracts [{contractId, supplierId, supplierName, storeId, quantityPerTick, offeredPrice, durationTicks, startTick, endTick, status}] (+ expired/cancelled ids once) | each tick, connect, after our DELETE | owner | the id gaps | verified live |
| `heartbeat` | {} | every 15 s | each stream | none | verified live |

On connect during AUCTION we received, in order: `tick` (with leaderboard), the current OPEN `auction` frame (with the current leader and high bid), `market`, `contracts`. Verified live.

## 4. Errors that carry information

| Error | Information | Status |
|---|---|---|
| `Contract duration must not exceed the limit of N ticks` | N = floor(playingTicks × fraction), so the round length lies in a range | verified live (N=6 for 24 ticks × 0.25) |
| `BID_TOO_LOW … current high bid of X` | the high bid (already in the event) | verified live |
| `INSUFFICIENT_FUNDS have B, bid A` / `Insufficient balance: need X` | only our own balance and cost | verified live |
| `NO_OPEN_ROUND` | the same for a pending or a non-existent lot, so the future lot order cannot be read | verified live |
| `NOT_PARTICIPANT` | for a key outside the game | verified live |
| `DISPLAY_NAME_TAKEN` | that a display name exists or is reserved | verified live |
| `STREAM_RECONNECT_LIMIT` | the 13th open/min. **500 with an empty body if `Accept: text/event-stream`**, 429 JSON without it | verified live |
| `BID_RATE_LIMITED` | retryAfterMs | verified live |

## 5. Rival-intelligence map

Visibility is given with all flags off (the kit default) unless a flag is named.

| Rival action | Visible? | Where, delay, precision | Inference recipe if hidden, with blind spots | Status |
|---|---|---|---|---|
| Is registered, display name | yes, before publish and in LOBBY | `/game/state.teamDisplayNames`. Before a game is published it lists **every team on the server**, including Spectator | none | verified live |
| Connected (stream open) | LOBBY only | `lobbyTeams[].connected`; it flips only on an open SSE stream, not on `/teams/me` | after LOBBY: none | verified live |
| Identified (`/teams/me`) | no | none | `classificationStatus` DNS/DNQ shows after FINISHED | verified live |
| Places a bid | leader only | `auction` events: currentLeader + currentHighBid, sampled every 250 ms | lower bids and bid counts are invisible. A leader change gives "team X bid ≥ new high" | verified live |
| Wins an outpost | yes | CLOSED event + `owner` in `/game/state` / `zone-stats`; payment shows at once as a leaderboard balance drop (Beta 100,000 → 99,500) | on FALLBACK/NO_WINNER read owner, not currentLeader | verified live (NO_WINNER); FALLBACK source only |
| Auction spend | yes | leaderboard balance during AUCTION | exact | verified live |
| Sets/changes price | no (yes with `publicStoreVisibility`) | flag: `pricing` on `/game/state` and `/stores/{id}`, live | off: rating price term (needs 2+ sellers of the SKU in the zone), revenue per unit | flag verified live; inference source only (our `ours.py` already does it) |
| Signs a contract | partly | the leaderboard Δ gives the exact cash; `/suppliers.usedCapacity` Δ at activation (next tick) gives the units per supplier; our contract-id gap gives the global count | decompose: spend = Σ q·p·D with q from the usedCapacity Δ, p ≥ list. Blind: two rivals activating on the same supplier in the same tick, and offeredPrice above list | verified live (exact match for Beta and Gamma) |
| Which supplier → which store | flag only | `playerSupplierAssociationsVisibility`: `activeTeams` per supplier, `/admin/supplier-links` rows with storeId | off: the stores whose rating stops falling after activation | verified live |
| Queues a contract | flag only (`exposeQueuedDemand`) | `queuedQuantity` per supplier (sum, no team, no price) | off: the cash drops but usedCapacity does not rise; the contract-id gap counts it | verified live |
| Queued contract expires | partly | the score drops by the lost refund value at endTick; balance unchanged | exact team, approximate amount | verified live |
| Cancels a contract | yes, indirectly | balance rises with no revenue; score falls by the 20% penalty; usedCapacity falls | refund = remaining value × 0.8 | verified live |
| Contract delivery / stock | no (yes with the public flag: `/stores/{id}.inventory`) | flag: exact units per SKU, live | off: score − balance = inventory at the cheapest list price + refund value of live contracts | flag verified live; inference source only |
| Sales | team total yes; per store only with the revenue flags | `totalRevenue` per tick (all flags off); flag: per-store total, last-5 and previous-5 windows | units ≈ ΔtotalRevenue / price when the price is known | verified live |
| Stockout | yes | rating −0.040/tick exactly with f=0; +0.004 at full fulfilment; f = 0.8 + Δ/0.02 (Δ≥0) or 0.8 + Δ/0.05 (Δ<0) | the price term mixes in when 2+ stores sell the same SKU in a zone; clamps at 0.5/5.0 | verified live (both signatures) |
| Rating change | yes | `zone-stats` and `/game/state`, full double precision, per tick | none | verified live |
| Customer share | computable | customers = round(pop × rating / Σ owned ratings in the zone) | exact from public data | source only |
| Revenue, balance, score | yes | leaderboard per tick | none | verified live |
| Disconnects mid-game | no | none | a frozen leaderboard row (no revenue change, ratings falling −0.04) suggests a dead bot | verified live (Delta idle) |
| Classification DNS/DNQ | after FINISHED only | the leaderboard `classificationStatus` | none | verified live |
| Activity volume | yes, aggregate | the gap in our own contract ids; the first `roundId` of the auction | needs us to sign contracts; aggregate across all rivals | verified live |

### Flag combinations and how the bot detects them at run time

All of these can be read from the first `/game/state` + `/suppliers` after publish, before the auction. Verified live for all-off and all-on. Single flags are independent in code (`GameController`): source only.

| Flag | Detector | What turns on |
|---|---|---|
| `publicStoreVisibility` | `stores[].pricing` is `[]` (on) vs `null` (off), even on unowned stores; `/stores/{id}` has an `inventory` key | rival prices + live shelf stock |
| `playerStoreRevenueVisibility` | `storeRevenueVisible: true`; `financials.totalRevenue` | per-store cumulative revenue |
| `playerStoreRevenueSummaryVisibility` | `storeRevenueSummaryVisible: true`; `financials.recentRevenue` | 5-tick windows (sales trend per store) |
| `playerSupplierAssociationsVisibility` | `supplierAssociationsVisible: true`; `/admin/supplier-links` 200 instead of 403 | who is supplied by whom, to which store |
| `exposeQueuedDemand` | the `queuedQuantity` key exists in `/suppliers` | queue depth per supplier |
| `spectatorPriceVisibility` | not visible to players | Spectator only |
| auctionStrategy | SEQUENTIAL: one OPEN lot at a time. ZONE_PARALLEL: several OPEN lots with the same `endsAtEpochMs`, batched by zone, closing in descending high-bid order (lot 81 at 50 closed before lot 80 at 10) | verified live |
| Contract duration limit | the error on an oversized durationTicks | verified live |
| Tick interval | the spacing of `tick` events | verified live |

## 6. What the bot should record every tick

| Source | Rate | Fields | Lets us conclude |
|---|---|---|---|
| `tick` event | push, each tick | leaderboard (all teams) | Δrevenue (sales), Δbalance − Δrevenue (contract spend/refund), score − balance (stock + contract value), rank |
| `zone-stats` event | push, each tick | rating and owner per store | stockouts, fulfilment rate, price-war signs, customer share, dead bots |
| `/suppliers` | once, just after each tick event | usedCapacity, activeTeams, queuedQuantity | units activated or released per supplier; attribution with the leaderboard Δ |
| `/game/state` | once per tick (plus at each auction close) | ratings, owners, flags, pricing/financials if on | FALLBACK winners; the flag-driven extras |
| `/stores/{id}` for rival stores in our zones | each tick, only if the public flag is on | inventory, pricing | the exact rival shelf and price |
| `/admin/supplier-links` | each tick, only if the flag is on | rows | the rival supply graph |
| our `contracts` event | push | contractId | the gap = rival contract count |
| `auction` events | push | leader, high, endsAt, winOutcome | rival budgets and preferences; who is at the store cap |
| first `roundId`, contract ids | once | ids | how much the server ran before |

Budget: about 4 GETs per tick, far below 1,000/s. Log raw frames with arrival time to a JSONL file; it doubles as pitch material.

## 7. Unused capabilities, ranked by value

`ours.py` already uses leaderboard balance/revenue and rating-based rival price inference.

1. **Flag auto-detection plus a "full information" mode.** With the public or revenue flags on, rival stock and prices are exact: undercut or avoid in real time. This costs nothing to add.
2. **Rival spend decomposition.** Leaderboard Δ together with usedCapacity Δ tells us who locked which supplier capacity and for how long. That predicts when capacity frees up (endTick), so we can queue just behind it.
3. **Rival stockout detection from the −0.04 signature.** It marks zones where a rival is empty, so demand shifts to us next tick. Price up there.
4. **Contract-id gap as a cheap activity meter.** It counts rival submissions, including queued ones. Treat it as passive use only (section 10).
5. **Store-cap tracking in the auction.** A rival that already owns 2 stores cannot win more. Its bids get skipped (FALLBACK/NO_WINNER), so stop raising against a capped leader.
6. **Stream hygiene.** One reader per key. Never open the console on the bot's key. Treat a 500 on `/stream` as the reconnect limit and back off for at least 60 s. Send no `Accept` header so the 429 is readable.
7. **The lobby roster.** Before publish, the full team list (and later `connected`) tells us how many bots are live, which feeds bid sizing.

## 8. Corrections to `docs/API-AND-DATA.md` (listed, not edited)

1. Summary 1, sections 1 and 7 ("`/health` … public"): on the game port `/health` returns 403. Health and metrics live on the management port (default 8080, separate). The static `/player/` and `/map-renderer/` folders are relative to the working folder and gave 403 when the server was started elsewhere. Verified live.
2. Section 2 and the rate-limit table: the stream reconnect refusal is 429 only without `Accept: text/event-stream`. With that header (what `localkit.sse` and the playbot send) it is **500 with an empty body**. Verified live.
3. `/leaderboard` "classificationStatus?": it is absent from REST and null in events during play. It is filled (DNS/DNQ) only after FINISHED or cancel. Verified live.
4. Section 5 table, "Team names, display names, connected (LOBBY)": before a game is published, `teamDisplayNames`/`lobbyTeams` list every registered team, including Spectator. `connected` means an open SSE stream only; `/teams/me` does not set it. Verified live.
5. Section 5 table: add "contract ids and auction round ids are global sequences". Rival contract volume is visible as gaps; the first round id shows prior lots. Verified live.
6. Section 5 table: non-participant keys get `/game/state`, `/leaderboard` and the full stream (auction events included) of the running game. Only actions are refused (403 NOT_PARTICIPANT). Verified live.
7. Undetermined, "SEQUENTIAL round order": settled. The order changes between games (HashSet of entities without `hashCode`). Verified in two games with different first lots and orders. It cannot be predicted from ids or errors.
8. Section 6, `publicStoreVisibility` "indirectly (null fields)": more precisely, `pricing` is `[]` vs `null` on every store, unowned included, so it is detectable in LOBBY/AUCTION. Verified live.
9. Section 8: add the stockout signature (−0.040/tick at zero fulfilment, +0.004 at full) and the exact spend decomposition (leaderboard Δ = Σ q·p·D). Both verified live.
10. Section 7 "Natural expiry credits zero": now verified live for a QUEUED contract (45,068 prepaid, nothing returned; the score fell at endTick).

## 9. Questions only the organisers can answer

1. Sunday's flags: `publicStoreVisibility`, the two revenue flags, associations, `exposeQueuedDemand`, and the auction strategy.
2. `playingTicks`, `tickIntervalMs`, `maxContractDurationFraction` and the cancel penalty per round. Are hidden economy settings (demandPerCustomer, k, rating scales) left at their defaults?
3. Do all 20 houses play in one game per round, or in groups? (With groups, non-participants can watch other games.)
4. Is it fine to use our own contract-id gaps as a rival-activity signal?
5. Will a Spectator view be shown publicly (projector), and with which delay?
6. Is there a proxy in front (TLS, HTTP/2, timeouts on long SSE streams, a different 429/500 behaviour)?
7. Is the bundled map used, or an uploaded one (`/game/map` data)?
8. Can a team get a second key for a read-only dashboard, since a second stream kills the bot's?

## 10. To tell the organisers

These are small, and every team can see them through normal use. We report them rather than build tactics on them:
- **Global id sequences leak cross-team activity.** Contract ids show how many contracts all other teams submitted between two of ours; round ids show how many lots ran before. A per-game or random id would close this.
- **Non-participant keys can watch any running game** (state, leaderboard, stream). If houses are split into groups, one group can watch another's live auction.
- **The stream reconnect limit returns 500 with an empty body** to clients that send `Accept: text/event-stream` (the JSON error cannot be written as an event stream). Bots may read it as a server crash and retry harder.
- **Before a game is published, every key sees the full registered team list**, including the Spectator account name.

Nothing found lets a team act for another team, read another team's key, reach admin endpoints without the secret (doubly checked: filter + controller), or exceed the rate limits.

## Method notes

- The server was started as its own user unit with `-Xmx384m`, one at a time, and stopped after the probes. Probe scripts lived in a temp folder outside the repo and read keys through `tools/localkit.py` at run time.
- Each game: 600 ms ticks, 24 play ticks, 1–3 s lots, max duration fraction 0.25 (limit 6). Rivals were scripted (Beta aggressive bidder and contractor, Gamma moderate plus one cancel, Delta idle after the auction).
- Not exercised live: a FALLBACK outcome, the price term with 2+ sellers, single-flag games, Spectator and admin views.
