# Brief: build the strategy atlas (every case × every strategy, then choose)

HackItAll SAP 2026, game **The Spice Rush**. Read first: `docs/reviews/lab-notebook.md`, `docs/reviews/SYNTHESIS.md`, `docs/reviews/RIVALS.md`, `docs/reviews/engine-report.md` (section "Writing a policy"), `docs/briefs/lab-defender.md` (sections "What counts" and "Known for Sunday"), `sim/tournament.py`, `sim/gauntlet.py`, `sim/policies/ours.py`, the other policies in `sim/policies/`. The organisers' kit is the truth about every rule (read-only): `/home/eduard/Desktop/ai_server/SpiceRush`.

If `docs/reviews/edge-hunt.md` exists, read it too: every measured play in it becomes a switch of the genome (and its `edge_*` policies become fixed strategies in the atlas).

If `docs/reviews/api-dissection.md` exists, read it too: it lists, verified on the real server, what a player can see or infer about rivals under each visibility setting. Every switch that reacts to rivals may use exactly those observations and no others, and the simulator's player view must offer them under the same settings (add what is missing to the view, with the visibility flags as case settings). The three readings that work with every flag off must be switches: a rival's contract split into units, price and length (so its drill capacity is known to free up at a given tick), a rival's empty shelf from the 0.040 rating step, and a capped leader in the auction. The owner decided on 4 Dec that every reading a player key gives may be used as a tactic, so the contract-id gap (the count of all rivals' orders between two of ours, queued ones included) is a fourth switch; the replica must hand out contract ids from one counter in submission order, as the server does. All 20 teams play in one game, so there are no other games to watch.

## Why

Until now the bot was improved by hill-climbing against a fixed set of rivals. The owner's direction: do not rely on that. The game is deterministic, so **generate every case and every strategy a team could reasonably run (ours and the rivals'), play them against each other, and choose the best one from the full picture.** It may take many hours of computing; it must run without supervision and without any AI in the loop. You build the machinery and prove it on a small run; a separate unattended job then runs it for hours; a later job analyses the output.

## 1. The strategy space: one bot with switches

Write `sim/atlas/genome.py`: a policy `GeneBot(genes)` (player-visible data only, uses the tick-zero callback) in which **every decision is a named switch with a small list of options**. Reuse helper code from `sim/policies/` where it fits, but the decisions themselves must be switches, not constants. The options of each switch must cover what `ours.py` does today, what each predicted rival in `RIVALS.md` does, what the hostile and `anti_*` policies do where it is a way of playing rather than sabotage, and the sensible alternatives nobody wrote yet. At least these switches (add what the rules make possible, 3–6 options each):

- Auction: how many outposts to aim for (1, 2, 2 only if cheap); how a lot is valued (customers we would get given owners in its zones, margin given reachable suppliers, plain population, no valuation); the cap for the first outpost and for the second as shares of cash; which lots to go for (early, best value per credit, late cheap ones); how to bid within a 3–5 second lot (one bid at the cap when the lot opens, small raises, one bid shortly before the deadline, a jump then one top-up); qualification insurance (raise the cap when the lots left are about to run out for the teams without an outpost) on or off.
- Opening: share of the cash left after the auction that is prepaid at tick 0; contract length (shortest, middle, longest allowed); offered price (list, list+1, a few percent above list); one supplier or spread.
- Supply while playing: shelf cover target in ticks of demand; one long line, staggered overlapping lines, or short rolling orders; reinvest everything or keep a reserve; what to do with an order that missed activation (wait, cancel, cancel at e−1); behaviour when the cheap supplier is full.
- Price: midpoint of reference price and unit cost; the price that just sells the stock; follow the zone average; undercut it by a few percent; premium; with integer plateaus on or off.
- Rating: no investment; a funded discount in the first 50 or 100 ticks; fulfilment first (never an empty shelf, even at a worse margin).
- End of round: nothing special; stop ordering when a line can no longer pay back; last line ending at T+1 plus selling down.
- Round length: told (500), wrong by ±100, inferred.

Check that the genome is expressive: for `ours` and for each of `blind_astra`, `blind_sol`, `blind_opus`, `reference`, pick the nearest genes and show on 20 paired sunday matches that the gene version scores within about 10% of the original. Where it does not, add the missing switch or option. The original policies stay in the atlas as fixed strategies anyway, together with everything in `sim/experiments/attackers.json` if that file exists.

## 2. The cases

A case is a map plus settings plus a field of rivals plus our seat. Generate them, never hand-pick:

- Sunday shape (most of the weight): 20 teams, 38 outposts, at most 2 per team, 100,000 credits, SEQUENTIAL auction with 3, 4 and 5 second lots, 400, 500 and 600 ticks, all 12 map families at 38 outposts, many map seeds.
- Maps the way the organisers make them: the kit contains one map and the settings of the generator that made it (`game-server/src/main/resources/config/generation.json`: outposts and population per player, target outposts per zone, share of outposts in two or more zones, population and supplier variation, supplier count, supplier capacity multiplier, shelf share, the zone monopoly and duopoly switches, base price), but not the generator. Sunday's three maps will most likely come from that generator with other seeds and other settings. So do not stop at the 12 fixed families: draw every one of those settings at random from a wide range around the kit's values (thousands of maps, each valid by `sim/mapgen.py`'s own checks), keep the settings of each map with its results, and report which map properties change the best strategy.
- Hidden settings the organisers may change: demand per customer, elasticity, cancel penalty, contract length share, the rating constants, starting cash, what a player can see about rivals (each visibility flag on and off).
- Our place in the order of a tick: first, seeded, last (we play over the internet and may not be the fastest).
- A small robustness share: other team and outpost counts, 50, 300 and 1,800 ticks, ZONE_PARALLEL.

Use common random numbers: every strategy meets exactly the same cases, so comparisons are paired.

## 3. The search (too large to enumerate naively, so do it in stages; all automatic)

The full product of the switches is millions of bots in a 20-player game. Stage it, and at every stage write results to disk so that a stopped run resumes where it was:

- **A. Screens.** From a centre genome, every option of every switch one at a time, and every pair of switches inside the same block (auction, opening, supply, price and rating, end), in three backgrounds (the `mixed`, `blind` and `weak` fields of the gauntlet). Drop an option only if it is never within noise of the best in any background or case family.
- **B. Blocks.** Full factorial of the surviving options inside each block, the other blocks held at the best known setting. Use racing (successive halving): few cases for everyone, more cases for those that are not clearly worse on paired cases.
- **C. Cross.** The best 10 or so settings of each block combined; reduce to at most 40 strategies that really play differently (cluster by behaviour: spend in the auction, outposts, stock curve, price curve), always keeping the fixed rival policies.
- **D. The population game.** The field on Sunday is not ours to choose, so measure every strategy in many fields: (i) one copy of X among 19 of Y, for every ordered pair, and X against itself (the invasion table); (ii) random mixes of the 40 over the 20 seats, enough to fit how each strategy's result depends on the shares of the others; (iii) from that, where a population of teams that all optimise would end up (replicator dynamics or iterated best response) and the mixes a real hackathon may have instead: mostly AI-default bots, mostly weak bots, some hostile ones.
- **E. Conditions.** For the best few, find where the best option of a switch depends on something a player can observe (outposts per team, lots left, closing prices of earlier lots, rivals in the zone, supplier capacity against demand, rival prices, tick against T). Output those as if-rules: observable condition → option.

## 4. What "best" means

The contest: three independent rounds on different maps, net worth added up, a team without an outpost in any round ranks below every clean team; the final score is 70% contest rank and 30% a pitch that only the top 7 give. So score a strategy by simulated three-round competitions drawn from its matches: probability of a round without an outpost (must be zero), mean final rank, chance of top 3 and of top 7; plus per match the ratio to the best rival (capped at 2), mean and 10th percentile. Report every number per field type and per case family, and choose by the worst field type first (smallest regret against the best strategy for that field), then by the mean. A strategy that wins one field and collapses in another is not the answer.

## 5. Speed

Coverage is matches per hour. Measure matches per second for the sunday shape on 8 workers and write it in the report. Profile the engine and the policies; speed up hot paths only if the results stay bit-identical on 50 saved matches (final net worth of every team, before and after). Cache what is identical between strategies (maps, settings).

## Deliverables

- `sim/atlas/` with `python3 -m sim.atlas run --hours H --workers 8` (runs stages A→E in order within the time given, resumable, never needs input, writes `data/atlas/` and a one-line progress file `logs/atlas.status` after every batch), `python3 -m sim.atlas report` (writes `docs/reviews/atlas-tables.md` from whatever has been computed so far: surviving options per switch, top strategies per field type, the invasion table, the regret table, the condition rules, matches played), and `python3 -m unittest sim.atlas.test_atlas` (fast).
- A second, larger machine may join (a rented server with 32 or more cores, plain Python 3.12, no AI, a copy of this repo without `data/` and `logs/`). Make that easy: `run` takes `--workers N` for any N, `--data-dir DIR` (default `data/atlas/`) and `--case-seed S` (other maps and other game seeds, same strategy space), and writes nothing outside its data dir and its status file. `report` and the analysis take several data dirs (`--data-dir` repeated) and pool them: more cases for the same strategies, and where two runs kept different survivors, say so. Nothing in `sim/atlas/` may depend on this machine's paths. Test: two short runs with different case seeds into two dirs, one pooled report.
- The owner's Windows 11 PC will join tonight as that second machine (decided 4 Dec), started by `pc-atlas.bat` → `tools/pc_atlas.py`, which runs `python -m sim.atlas run --hours H --workers N --data-dir data/atlas-pc --case-seed 2` with Python 3.12 from `uv`. So `sim.atlas run` and `report` must work unchanged on Windows, on a fresh clone of this repo **without the organisers' kit folder**:
  - processes start with "spawn" there: `if __name__ == "__main__"` guards, picklable worker arguments, no state inherited from the parent, no seeds from `hash()` of strings (it differs per process);
  - no Unix-only module or call on the import path of `sim.atlas` (`sim/tournament.py` imports `resource` at the top: guard it, as with `os.nice`, signals, `/tmp`);
  - nothing read from outside the repo: `sim/mapgen.py` points at the kit (`KIT_DIR`); whatever the atlas needs from there (map settings, the kit map) must come from files committed in this repo (no keys or secrets among them), with the kit used only if present;
  - `pathlib` paths, files opened with `encoding="utf-8"`, no symlinks, no shell commands.
  Test on this machine: a short run with the start method forced to spawn (give `run` a `--start-method` option) and the environment variable `SPICE_NO_KIT=1` making the kit folder count as absent; the same case seed must give the same results as the normal run. Keep the three flag names exactly as written here (`--workers`, `--data-dir`, `--case-seed`) and `--hours`: the PC script depends on them.
- Prove it: a `--hours 0.25` run that reaches every stage on a tiny budget and a report generated from it. Fix what breaks. Then delete that trial data so the long run starts clean.
- `docs/reviews/atlas-build-report.md`: the switches and options, how each rival maps to genes and how close the gene version scores, measured speed, how many matches each stage gets in 8 hours, known limits.

## Rules for you

- Stop after about 100 minutes of work. Tournaments on all 8 cores; nothing else heavy runs at the same time. No game servers. Do not commit. Do not edit `sim/policies/ours.py`, the gauntlet specs, `docs/STRATEGY.md` or `docs/API-AND-DATA.md`. No credentials in any file.
- Final message: what the long run will compute, the measured speed, and anything that could make its conclusions wrong.
