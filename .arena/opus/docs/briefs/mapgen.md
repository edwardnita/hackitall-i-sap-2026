# Brief: map generator for mass testing

We compete in the HackItAll SAP 2026 hackathon (game: **The Spice Rush**). Sunday's map will differ from the kit's default one, so our bot must be tested on many maps. The organisers' map generator is not in the kit, only its settings and one result. Build our own generator.

## Sources (kit is read-only)

- `/home/eduard/Desktop/ai_server/SpiceRush/game-server/src/main/resources/config/` — the default map (`stores.yaml`, `zones.yaml`, `suppliers.yaml`, `products.yaml`, and any `generation.json` / geometry files next to them or elsewhere in the kit; search the kit for `generation`).
- Map loading and upload code: search `game-server/src/main/java/com/hackathon/retail/` for the map upload service (`/admin/map/upload`), its validation rules and the ZIP layout. `map-renderer/` may show more of the format.
- Our notes: `docs/API-AND-DATA.md` (section on maps and game settings) and `docs/STRATEGY.md`.

## What to build (Python 3.12, standard library only)

1. `sim/mapgen.py`
   - `generate(seed, teams=20, **params) -> dict` returning `{"name", "stores":[{"name","shelfCapacity"}], "zones":[{"name","population","stores":[names]}], "suppliers":[{"name","pricePerUnit","capacityPerTick"}]}`.
   - Defaults follow the organisers' generation settings (outposts per team, people per team, outposts per zone, share of two-zone outposts, number of suppliers, capacity multiplier, base price and spread, shelf sizes) so that `generate(seed, teams=N)` looks like what the organisers would produce for N teams. First check that these defaults reproduce the statistics of the kit's default map; say what you could not infer.
   - Named families that stress a bot: `default_like`, `scarce_supply` (supplier capacity well below demand), `abundant_supply`, `few_big_zones`, `many_small_zones`, `high_overlap` (many two-zone outposts), `no_overlap`, `cheap_vs_expensive_suppliers` (wide price spread), `tiny_shelves`, `huge_shelves`, `few_outposts` (fewer outposts than teams × 1, so some teams must miss out), `one_supplier`.
   - `to_zip(map, path)` writing a ZIP the server accepts, and `load_kit_default()`.
2. `sim/maps/` — a generated set: for each family, seeds 1–5, for 4, 8, 12 and 20 teams, as JSON files; plus an index file with each map's key statistics (stores, zones, total population, total supplier capacity, capacity/demand ratio, cheapest supplier price).
3. Proof that uploads work: start the real server from a fresh temp directory with
   `~/.local/opt/jdk25/bin/java -Xmx512m -jar /home/eduard/Desktop/ai_server/SpiceRush/game-server/target/retail-sim-0.0.1-SNAPSHOT.jar --spring.profiles.active=local --server.port=18100 --management.server.port=18101 --server.address=127.0.0.1` (about 15 s to start; use exactly these ports, others are in use). Upload at least one map per family through `POST /admin/map/upload` (multipart field `file`), create a game with the returned `mapId` (`POST /admin/game/init`, then publish), and check through the player endpoints (`/game/state`, `/game/map`, `/suppliers`) that stores, zones, shelf sizes, suppliers and prices arrive exactly as generated. Stop the server when done (kill the PID you started, nothing else). Leave no background processes.

## Rules for this job

- The local demo admin secret and team keys are in the kit's `README.md` and seed data. Read them at run time from the kit files or from environment variables. **Never write a key or secret into this repo**, into logs, or into your report.
- Only write inside this repo: `sim/mapgen.py`, `sim/maps/`, a small test script `sim/test_mapgen.py`, and your report `docs/reviews/mapgen-report.md` (how the defaults were derived, what the server validates, limits found, how to run). Another job is writing `sim/engine.py` at the same time: do not touch any other file in `sim/`.
- Do not commit. Do not install system packages.
