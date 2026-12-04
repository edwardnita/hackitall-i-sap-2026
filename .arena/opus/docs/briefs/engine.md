# Brief: exact offline replica of the game engine

We compete in the HackItAll SAP 2026 hackathon (game: **The Spice Rush**, ~20 teams, autonomous bots, ranked by net worth). The real game server needs at least 500 ms per tick, so we cannot play thousands of matches on it. Build an **exact, fast, offline replica of the engine in pure Python** so strategies can be compared in bulk. Exactness matters more than anything else: a strategy tuned on a wrong engine is worthless.

## Sources

- Server source (the truth): `/home/eduard/Desktop/ai_server/SpiceRush/game-server/src/main/java/com/hackathon/retail/` — start with `service/SimulationEngine.java`, `service/AuctionService.java`, the contract and pricing services, scoring/leaderboard code, `dto/GameInitRequest.java`, `resources/config/*.yaml`. The kit is read-only.
- Our verified notes: `docs/STRATEGY.md` and `docs/API-AND-DATA.md` in this repo (rules, formulas, API payloads, error codes and their check order). Where the notes and the source disagree, the source wins; report the disagreement.
- Recorded real matches: `data/probe-logs/run1.jsonl` … `run5.jsonl`. One JSON object per line: `kind:"sse"` (`team`, `ev` = `tick` | `zone-stats` | `auction` | `market` | `contracts`, `d` = payload), `kind:"action"` (`team`, `method`, `path`, `body`, `status`, `res`, `note`), `kind:"admin"` (init settings and final results), `kind:"info"`, `kind:"error"`. `tick`, `zone-stats` and `auction` events are logged only from Team Alpha's stream; `market` and `contracts` from every team.

## What to build (in `sim/`, Python 3.12, standard library only)

1. `sim/engine.py` — the engine. Same phases, same tick order, same rounding (mirror the Java number types and rounding modes exactly), same limits and error codes as the server for: bids, contracts (sign, queue, activate, deliver, expire, cancel and refunds), pricing, shopping/demand, ratings, net worth and final ranking (including the rule for a team that owns no outpost). All game settings of `GameInitRequest` are parameters with the server's defaults.
2. Maps are plain dicts mirroring the kit YAML: `{"name", "stores":[{"name","shelfCapacity"}], "zones":[{"name","population","stores":[names]}], "suppliers":[{"name","pricePerUnit","capacityPerTick"}]}`. Provide a loader for the kit's default map (`resources/config/*.yaml`; write a small parser, no PyYAML).
3. A policy interface, so the same policy code can later drive the live bot:
   - `reset(view)` once before the auction; `on_auction(view) -> amount | None` at every bid opportunity; `on_tick(view) -> list of actions` once per tick, after that tick's results. Actions: contract, cancel, set price (same fields as the API).
   - `view` holds **only what the real API gives a player** (own team, own stores, own contracts, own market results, suppliers with used capacity, every team's score/balance/revenue, every store's rating and owner, the open auction round), with the API's field names. No hidden state.
   - Order of teams inside one tick or one bid opportunity models network speed: a per-match seeded order, with an option to pin one team first or last.
   - Auction time is discretised: each round has `ceil(roundSeconds / bidCooldown)` bid opportunities per team; both auction modes (SEQUENTIAL with seeded random order, and ZONE_PARALLEL) as in the source.
4. `sim/run_match.py` — runs one match from a map, settings, a list of policies and a seed; returns per-team final net worth, rank and a compact per-tick trace on request.
5. Speed: plain lists/ints in the hot loop, no per-tick allocations that can be avoided. Report ticks per second for 20 teams on the default map; aim for several thousand per core.

## Proof of exactness (required)

1. `sim/replay.py`: for each `runN.jsonl`, rebuild the starting state from the log, apply the logged actions at the tick they happened (with the logged outcome expected), and compare every tick's ratings, balances, scores, revenue, stock, units sold and contract statuses with the log. Report every mismatch; fix the engine until there are none, or explain exactly why a remaining one is a logging artefact.
2. `sim/diff_server.py`: differential test against the real server. Start it yourself from a fresh temp directory:
   `~/.local/opt/jdk25/bin/java -Xmx512m -jar /home/eduard/Desktop/ai_server/SpiceRush/game-server/target/retail-sim-0.0.1-SNAPSHOT.jar --spring.profiles.active=local --server.port=18090 --management.server.port=18091 --server.address=127.0.0.1` (about 15 s to start; use exactly these ports, others are in use). Admin flow: `POST /admin/reset`, `POST /admin/game/init` (returns `gameId`), `POST /admin/game/{id}/publish`, each team calls `GET /teams/me`, `POST /admin/game/{id}/start-auction`, later `GET /admin/game/{id}/results`. Teams can be created with the admin team endpoints in `api/AdminController.java`. Play seeded random scripts (legal and illegal actions, several teams, short ticks, several settings, both auction modes) on the server and in the replica, and compare everything observable each tick. Run enough matches to cover: queued contracts and price priority, shelf overflow, cancels, expiry, duration 1, shared zones, two-zone stores, price 0 / very high price, rating clamps, a team with no outpost.
3. Stop the server when you finish (kill the PID you started, nothing else). Leave no background processes.

## Rules for this job

- The local demo admin secret and team keys are in the kit's `README.md` and seed data. Read them at run time from the kit files or from environment variables. **Never write a key or secret into this repo**, into logs you keep, or into your report.
- Only write inside this repo: `sim/`, `data/`, and your report `docs/reviews/engine-report.md` (what matches, what was hard, any rule our notes got wrong, measured speed, how to run each script). Do not edit `docs/STRATEGY.md`, `docs/API-AND-DATA.md`, `bot/` or `sim/mapgen.py` (another job owns map generation).
- Do not commit. Do not install system packages.
