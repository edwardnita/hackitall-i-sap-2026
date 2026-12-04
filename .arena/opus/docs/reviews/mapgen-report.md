# Spice Rush map generator

The suite contains 240 deterministic maps across 12 families, with seeds 1–5 for 4, 8, 12 and 20 teams. [Map index](../../sim/maps/index.json)

## Calibration against the eight-team kit map

The kit ships a generation snapshot for seed `3487656766`, eight players and algorithm `c`. The inputs specify three outposts and 335 people per team, a target of four memberships per zone, 21% two-zone outposts, 37% population variation, seven suppliers, 1.13× capacity, 20% supplier variation, a base price of 22 and 45% of remaining demand for shelves. The kit catalog has one product, `PRODUCE/STANDARD`. [Generation snapshot](/home/eduard/Desktop/ai_server/SpiceRush/game-server/src/main/resources/config/generation.json) · [Product catalog](/home/eduard/Desktop/ai_server/SpiceRush/game-server/src/main/resources/config/products.yaml)

| Statistic | Kit map | Generated default-like maps, eight teams, seeds 1–5 |
|---|---:|---:|
| Outposts | 24 | 24 each |
| Zones | 8 | 8 each |
| Zone membership counts | Three zones of 3 and five of 4 | Same on each map |
| Two-zone outposts | 5 of 24 | 5 of 24 each |
| Total population | 2,680 | 2,680 each |
| Individual zone population | 220–450 | 210–450 across the five seeds |
| Individual shelf capacity | 220–440 | 210–480 across the five seeds |
| Suppliers | 7 | 7 each |
| Total supplier capacity per tick | 5,027 | 5,027 each |
| Individual supplier capacity per tick | 593–793 | 575–849 across the five seeds |
| Individual supplier price | 18–24 | 18–26 across the five seeds |
| Cheapest supplier price | 18 | 18 on seeds 1–4, 19 on seed 5 |

The generator rounds the two-zone outpost count to the nearest integer and takes the ceiling of memberships divided by the target outposts per zone. This explains the kit's eight zones from 29 memberships at a target of four. It uses seeded tie-breaking to keep zone sizes balanced. Zone populations vary around the mean and usually use multiples of ten, with any remainder retained to keep the total exact. Zones normally have at least two outposts. A one-outpost override produces a single zone.

The shelf formula matches all 24 bundled values. For each zone, compute demand as population × 1.66 and split it equally among its outposts. Add 45% of the demand left after that equal share and round up to a multiple of ten. A two-zone outpost takes the larger of its two results. [Kit stores](/home/eduard/Desktop/ai_server/SpiceRush/game-server/src/main/resources/config/stores.yaml) · [Kit zones](/home/eduard/Desktop/ai_server/SpiceRush/game-server/src/main/resources/config/zones.yaml)

The kit's total capacity matches `round(2680 × 1.66 × 1.13) = 5027`. All seven listed prices match `round(22 × supplier capacity / mean supplier capacity)`. The generator uses the same seeded deviation for a supplier's capacity and price, with capacity rounded to preserve the total. The wide-price family increases only the price variation. [Kit suppliers](/home/eduard/Desktop/ai_server/SpiceRush/game-server/src/main/resources/config/suppliers.yaml)

The one shipped result leaves the original random sequence, exact graph and placement search, population sampling and supplier weighting undetermined. The generator approximates those distributions. The snapshot's 35% starting-demand variation setting has no directly observable field in this map format, and the sample does not establish how the zone-completion flags affect placement. The ZIP uses schematic renderer coordinates. Explicit zone memberships determine gameplay.

The index divides total supply by population × 1.66, the generation snapshot's demand rate. The game's own demand setting is independent and defaults to 1.5 in the kit server. The bundled map's ratio is about 1.130 at 1.66 and 1.250 at 1.5. The live verifier explicitly initializes each game at 1.66. [Game settings](../API-AND-DATA.md#6-game-settings) · [Strategy test rig](../STRATEGY.md#test-rig)

## Stress families

| Family | Change from default-like |
|---|---|
| `default_like` | Kit-calibrated settings |
| `scarce_supply` | 0.35× nominal demand |
| `abundant_supply` | 2.5× nominal demand |
| `few_big_zones` | Target 10 memberships per zone |
| `many_small_zones` | Target 2 memberships per zone |
| `high_overlap` | 80% two-zone outposts before integer rounding |
| `no_overlap` | One zone per outpost |
| `cheap_vs_expensive_suppliers` | Price variation up to 85% of the base price |
| `tiny_shelves` | 0.1× inferred shelf sizes before rounding |
| `huge_shelves` | 4× inferred shelf sizes before rounding |
| `few_outposts` | 0.75 outposts per team before integer rounding |
| `one_supplier` | One supplier carries all capacity |

## Upload format and limits

- Upload as multipart field `file` to `POST /admin/map/upload`. The ZIP requires `map.yaml`, `stores.yaml`, `zones.yaml` and `suppliers.yaml` at its root. The kit parser accepts JSON object syntax in those YAML documents. The global product catalog supplies the variant, and each supplier names its category and quality.
- The upload requires a unique nonblank map name, nonempty store, zone and supplier lists, a valid supplier product variant, and valid store references with no duplicate membership within a zone. Map and entity names have 100-character database columns. Duplicate store names within an archive are rejected. Names already present on other maps can be renumbered, including their archive references. The suite uses map-specific names so multiple uploads preserve the generated names. Game scope is built from zone-linked outposts, so every generated outpost belongs to a zone.
- Numeric validation requires positive shelves, supplier capacities and prices, plus nonnegative populations. Per-zone rounded demand, the zone bound across product variants, and each outpost's combined demand across its zones must fit a signed 32-bit integer. The checks use the server's upload-time demand configuration and also enforce finite rating and demand computations. The generated suite stays well within those bounds.
- ZIP members must be unique, allowed filenames at the root. The shipped defaults cap the request and uploaded file at 64 MB and the uncompressed ZIP at eight entries, 16 MiB per entry and 64 MiB total. The whitelist has eight filenames, including optional `generation.json` and three renderer assets. The exporter includes all three renderer assets because `GET /game/map` returns null data without them and expects all three when any is present. It writes seven members. [Upload service](/home/eduard/Desktop/ai_server/SpiceRush/game-server/src/main/java/com/hackathon/retail/service/MapUploadService.java) · [Numeric validator](/home/eduard/Desktop/ai_server/SpiceRush/game-server/src/main/java/com/hackathon/retail/config/MapNumericValidator.java) · [Security defaults](/home/eduard/Desktop/ai_server/SpiceRush/game-server/src/main/java/com/hackathon/retail/config/SecurityProperties.java) · [Renderer format](/home/eduard/Desktop/ai_server/SpiceRush/map-renderer/README.md)

## Run

```bash
python3.12 -B sim/mapgen.py --suite
python3.12 -B sim/mapgen.py --family high_overlap --teams 12 --seed 3
python3.12 -B sim/mapgen.py --family scarce_supply --teams 20 --seed 1 --zip /tmp/scarce-supply.zip
python3.12 -B sim/test_mapgen.py
python3.12 -B sim/test_mapgen.py --live
```

In Python, call `from sim.mapgen import generate, load_kit_default, to_zip`. For example, `generate(3, teams=12, family="high_overlap", two_zone_share=0.9)` overrides a preset. `load_kit_default()` reads the kit's bundled gameplay YAML and returns the same dictionary shape. The local server already owns the name `Default`, so give an exported copy a distinct name before uploading to that server.

The verifier reads credentials in memory from the kit README or the `ADMIN_SECRET` and `TEAM_API_KEY` environment variables. Live mode starts the kit JAR in a fresh temporary directory with the local profile, a 512 MiB heap and ports 18100 and 18101. It uploads seed 1 for four and twenty teams in each family, uses the returned map ID to initialize and publish a game, checks player responses, then cancels the game. It terminates and waits for its own Java child during cleanup.

## Verification result

The fixture check passed all 240 JSON files and their index entries. The live check passed 24 uploads and published lobbies across all 12 families, with map IDs 2–25 and game IDs 1–24 in the fresh database. With a normal team key, `/game/state` matched the map ID, outpost names, zone names, populations and roster size. `/game/map` matched zone populations, outpost shelves and memberships. `/stores/{id}` confirmed shelf sizes from the live store records, and `/suppliers` matched all supplier names, capacities and prices. The verifier cancelled each game and stopped the Java process.
