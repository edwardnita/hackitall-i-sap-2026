# Brief: predicted rival bots and the tournament runner

We compete in the HackItAll SAP 2026 hackathon (game: **The Spice Rush**, about 20 teams, autonomous bots, ranked by net worth summed over 3 rounds). We have an exact offline copy of the game engine in `sim/` (`sim/engine.py`, `sim/run_match.py` with the `Policy` interface and `ExamplePolicy`; read them, and `docs/reviews/engine-report.md` if it exists) and 240 generated maps in `sim/maps/` (`sim/mapgen.py`, `sim/maps/index.json`). Now we need the opponents and a way to play thousands of matches on all cores.

Sources: organisers' kit (read-only) `/home/eduard/Desktop/ai_server/SpiceRush` (reference bot in `playbot/`, rules in `game-server/src/main/java/com/hackathon/retail/`); our notes `docs/STRATEGY.md`, `docs/API-AND-DATA.md`; three independent "what would an AI give a rival team" strategies in `docs/reviews/opus-blind.md`, `astra-blind.md`, `sol-blind.md`.

## 1. Rival policies — `sim/policies/` (one file per bot, plus `__init__.py` with a registry `name -> factory(**params)`)

Every policy uses only its `view` (what the real API gives a player). No access to the engine or to other policies.

- `reference`: an exact port of the organisers' Go bot (`playbot/internal/strategy/naive.go` and whatever it calls).
- `blind_opus`, `blind_astra`, `blind_sol`: faithful implementations of the three blind strategies, with the numbers their authors gave. Where a number is missing choose the most natural value and list the choice in your report. These three matter most: they are our forecast of the field.
- Every hostile or unusual strategy listed in the three blind files, one policy each (for example a price dumper that sells at 1 in a rival's zone, a supplier-capacity hoarder that offers above list price, an auction whale, a deadline sniper).
- Simple archetypes: `monopoly_fixed` (price = (R + unit cost)/2 with R = 3 × average listed supplier price, never changes), `zone_follower` (tracks the zone's average price inferred from its own rating change), `undercutter` (always a few percent under the inferred zone average), `random_bot` (legal random actions), `idle` (wins an outpost with the minimum bid, never sets a price), `late_starter` (acts only from tick 5, like a bot that waits for events).
- Give each policy a short docstring: what it does and its parameters.

## 2. `sim/tournament.py` — mass matches on all cores

- Input: a field (list of policy names with counts and parameters; teams are shuffled per seed), map filter (family, team count, seeds from `sim/maps/index.json`, or the kit's default map), round lengths, auction mode (SEQUENTIAL / ZONE_PARALLEL), tick-order option (seeded, or one named policy pinned first / last to measure the value of speed), any `GameInitRequest` setting, number of seeds, number of worker processes (default: all cores minus one). Fields and sweeps come from a small JSON/TOML spec file so experiments are reproducible; keep the specs in `sim/experiments/`.
- A "competition" option: 3 rounds on the same settings, ranked like the server ranks a competition (worst classification first, then summed net worth).
- Output per experiment in `data/tournaments/<name>/`: `results.csv` (one row per team per match: policy, parameters id, map, family, teams, ticks, mode, seed, net worth, rank, classification, outposts won, auction spend, contract spend, revenue, mean final rating, units sold, units wasted) and `summary.md` (per policy: mean rank, mean net worth relative to the match average, win rate, top-3 rate, DNQ rate, worst-decile result; then the same split by map family, by round length and by team count).
- Deterministic for a given spec. Fast: no per-tick object churn in the runner; profile it and report matches per minute.

## 3. First experiments (run them, keep the outputs)

1. `baseline_field`: 20 teams drawn from all rival policies (the three blind bots most common, then `reference`, then the rest), every map family, round lengths 50, 300 and 1,800 ticks, both auction modes, at least 5 seeds each. Scale seeds up as far as an hour of all cores allows.
2. `blind_only`: 20 teams, only the three blind bots in equal shares, same grid.
3. `reference_only_plus_one`: 19 `reference` bots plus one of each other policy in turn.
4. `speed_value`: the blind bots with one of them pinned first vs pinned last.

Then write `docs/reviews/tournament-report.md`: which bot wins where and **why** (which single behaviours pay or cost the most: auction spend level, offer above list price, price level, reaction to rating, end-of-round handling, waiting vs acting at tick 0), how large the effect of acting first is, which hostile strategies actually hurt others and what they cost, what a bot would need to beat the whole field. Numbers and tables, no filler. Also list the judgement calls you made when implementing the blind strategies.

## Rules for this job

- Standard library only. Heavy runs: use all cores but keep memory under 3 GB.
- Only write inside this repo: `sim/policies/` (not `sim/policies/ours.py`, another job owns it), `sim/tournament.py`, `sim/experiments/`, `data/tournaments/`, and your report. If you find a bug in `sim/engine.py` or `sim/run_match.py`, fix it minimally, re-run `sim/replay.py` to prove zero mismatches, and describe the fix in your report.
- Do not start the game server. Do not commit. Never write keys or secrets anywhere.
