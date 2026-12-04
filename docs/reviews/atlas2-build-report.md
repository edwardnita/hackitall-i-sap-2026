# Second atlas: build report

`sim/atlas2/` is a second, independent strategy atlas (brief `docs/briefs/atlas2-build.md`). It plays a very large number of simulated matches with no AI at run time and outputs the strategy it found best as one complete settings file (`data/atlas2/champion.json`) with optional if-rules, played by the policy `ours_atlas2`. It was built without reading the first atlas, so that two different searches can agree or disagree.

## Commands

- `python -m sim.atlas2 run --hours H --workers N --data-dir DIR --case-seed S [--machine NAME]`: the search. Resumable at any moment (a kill loses only the matches in flight), never asks anything. Defaults: `data/atlas2`, all cores but one, case seed from the machine name (sha256).
- `python -m sim.atlas2 report [--data-dir DIR ...]`: pools `data/atlas2` and every folder in `data/atlas2-in/`, writes `docs/reviews/atlas2-tables.md` and `data/atlas2/champion.json`.
- `python3 -m sim.gauntlet sim/experiments/gauntlet_train.json --workers 8 --challenger ours_atlas2`: the champion in the referee's gauntlet.
- `python3 -m unittest sim.atlas2.test_atlas2 sim.atlas2.test_pressure`: tests (about 2 minutes).
- Server unit `spice-atlas2` (`sim/atlas2/unit.sh install | status`): runs until Saturday 06:30 in 15-minute chunks, 2 workers while the first atlas runs, 8 otherwise; rewrites the report and champion after each chunk; mirrors other machines' `atlas2/*` branches into `data/atlas2-in/`.
- A teammate's computer: `join.bat --second` / `./join.sh --second` (waits for `pc-atlas2.ready`, writes into `data/atlas2-pc`, publishes on `atlas2/<name>`).

## Design and why

The first atlas screens in stages. This one **races and breeds**, so that agreement between the two means something.

1. **One bot with switches** (`genome.py`). The frozen v2 house policy with 27 searched decisions as switches, in five blocks: auction (outposts 1 or 2, site quantile, a separate quantile for the second site, second-site value, qualification, opening bid, hard caps for the first and second outpost, twin discount, bid timing), opening (reserve, duration, duration goal), supply (chunks, buffer, deadband, scarce fraction, the priority ladder, cash reserve), price (multiplier, build discount and horizon, harvest, dump ratio, rating value), end (stop ordering N ticks before the end, the horizon assumed when it is not announced). The edge hunt's measured plays (selective second site, twin discount, priority ladder) are switches, so the search can confirm or reject them. Categorical switches list their options; numeric switches are **ranges with a stated step** (even or multiplicative), and a genome holds a value drawn inside its range, so no conclusion rests on one round number.
2. **Cases are generated, never chosen** (`cases.py`). Every draw comes from sha256 of (case seed, stream, index), so the same seed gives the same cases on every machine. Three quarters are `known` (the code's and the kit's settings, every visibility flag off), one quarter `varied` (demand, elasticity, penalties, durations, cash, rating scales drawn wide; visibility flags on in one varied case in ten only, so a play that needs rivals' prices never decides); every row is marked. Sunday cases follow the mentors' answers of 4 Dec: 20 teams and exactly 40 outposts (one case in eight at 38), lots of 10 s in half the cases and 3 or 5 s otherwise, 500 ticks in half and 300, 400, 600 or 700 otherwise, the length announced in a quarter, "told 500" in a third and left to infer in the rest; a quarter of the fields have one or two rivals that never connect (never bid). 10% are a robustness slice (8 or 12 teams, 50 to 1,800 ticks, parallel auctions). Map generator settings are jittered around the twelve families in 70% of cases.
3. **Rivals by pressure.** Six field types: mixed, blind (the three blind-written bots), weak, mirror (our own strongest policies), hostile (the adversarial and anti-* bots) and pressure. A pressure field is made of `PressureBot`s (`pressure.py`) set to one of the 64 cells (low, medium, high, extreme on each of the auction, the drills and our zones), in a uniform, mixed or concentrated composition, the cells walked in a space-filling order. Every match records the pressure we **met** (mean closing price, closing price while we had nothing, free drill capacity at the start and on average, rival outposts in our zones, the cheapest rival price against the reservation, the rating gap), and the report maps results by met pressure, not by the setting.
4. **Search: racing evolution on paired cases** (`search.py`). A generation is a population (the v2 centre, the edge genome, then space-filling Latin-hypercube genomes). It plays the same cases in blocks (common random numbers). After each block from the third on, a genome whose paired difference to the leader is below zero by more than two standard errors is dropped (racing), keeping a minimum. The survivors breed the next generation: elites, block-wise crossover, mutation inside a range or into the neighbouring range, and fresh space-filling genomes. **Ranges are refined**: where neighbouring ranges of a switch differ beyond two standard errors (with at least 40 matches each), both are split in two for the next generations; the splits are logged in the plan files and the report.
5. **The auction in depth.** After every generation an **auction-only lab**: the current leader with its first- or second-outpost cap swept from 0 to 100,000 in steps of 1,000 (5,000 on a test budget), and in steps of 250 where the outcome changes (outposts won, site value). An auction-only unit stops the match right after the auction (about 0.3 s instead of 2 to 5 s). A **value table** (net worth from outposts, site customers, shelf, cash left) is fitted on full matches and checked on matches of unseen cases; applied to the lab, it gives the best cap in hindsight per case, a **readable bid rule** (one cap, and one cap per auction-pressure level read from the first lots' closing prices), and what the rule loses against the best cap in hindsight.
6. **Final stage** from 60% of the time: the best genomes, v2 and the fixed policies (edge policies, `rival_best`, the blind bots) all play the same final cases in rounds; each round covers every field type, a slice of the 64 pressure cells, known and varied settings, plus an **invasion table** (one X among 19 copies of Y). Rounds repeat until the time is up: more machines buy more cases, not an early stop.
7. **"Best"** (`report.py`), as in section 4 of the first brief: no DNQ on known cases first; then the field type where the strategy does worst, measured as regret (the best candidate's score on the same case minus its own), smallest first; then the mean ratio to the best rival capped at 2. Mean rank, top 3, top 7, mean ratio and P10 are reported per field type and on known and varied cases. Varied cases are a guard: a candidate that falls behind v2 there by more than 0.05 ratio, or DNQs more often, is skipped. If-rules: in each quarter of the map's supply ratio (read before the first lot), another genome replaces the champion only when it beats it by more than two standard errors on at least 20 paired cases.

Every decision of the search is a pure function of the rows on disk and plan files written at the start of each step, so a stopped run resumes exactly; nothing is dropped for storage.

## Storage

- Compact row per match in `<dir>/rows/<machine>-NNNN.jsonl` (rotated before 4 MB; these go through git): MEASURED_COMPACT bytes per full match, about 150 bytes per auction-only run.
- Full row per match in `<dir>-full/rows/` (all 20 teams' results, the case, the strategy, the pressure keys): MEASURED_FULL bytes per match. Stops only when the disk has under 5 GB free (status says so).

## Speed

MEASURED_SPEED

## What could make the conclusions wrong

- **The simulator is not the server.** Every number comes from `sim/engine.py`; where it differs from Sunday's server (auction timing, contract queue order, demand split), the champion can be tuned to the simulator.
- **The rivals are ours.** Blind bots, edge policies and PressureBots are written by us; real teams can do something none of them does. The pressure map covers the three channels, not every behaviour inside them.
- **Pressure cells are set by parameters and met by measurement;** the level thresholds for "met" (closing price 1k/10k/30k, free capacity, price over reservation) are judgement calls.
- **Racing drops genomes on few cases** (two standard errors on paired differences after 3 blocks); a genome that is strong only on a rare field type can be lost before the final stage. The final stage re-tests only the top genomes.
- **The value table is linear** in a few features; the bid rule inherits its error (the report gives its R² on unseen cases).
- **Ranges are refined on marginal means,** which can hide interactions between switches.
- **The ratio is capped at 2,** so a blowout and a clear win count the same.
- **One night is a few thousand cases.** Differences under a few hundredths of ratio are noise; the report's standard errors are per case, not per map family.
