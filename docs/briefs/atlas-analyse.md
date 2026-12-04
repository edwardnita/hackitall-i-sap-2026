# Brief: read the strategy atlas and name the best strategy

HackItAll SAP 2026, game **The Spice Rush**. An unattended run of `python3 -m sim.atlas run` has just finished (see `logs/atlas.status`, `logs/atlas-run.log`, `data/atlas/`). Read first: `docs/briefs/atlas-build.md` (what the atlas is and what "best" means), `docs/reviews/atlas-build-report.md`, `docs/reviews/lab-notebook.md`, `docs/briefs/lab-defender.md` (sections "What counts" and "Known for Sunday").

## Do

1. Run `python3 -m sim.atlas report` and read `docs/reviews/atlas-tables.md`. Check the run before trusting it: which stages finished, how many matches per strategy, how wide the noise is on the paired differences, whether any strategy ever ended a round without an outpost. If a stage did not finish, say so and work with what exists; you may run up to 30 more minutes of matches where a decision is inside the noise.
2. Doubt the result. For the top three strategies: replay their five worst matches with the trace and say why they lost; look for an artefact of the simulator or of a rival model rather than a real edge (an edge that depends on rivals being stupid in one specific way is worth little); test each against the fields it was not selected on.
3. Write `docs/reviews/atlas-report.md`, in plain language for the owner and the strategist:
   - the chosen strategy as a list of if-rules a person can read (auction, opening, supply, price, rating, end of round), each with the number that justifies it and the condition under which another option is better;
   - the table of the top ten strategies by field type (rounds without an outpost, mean final rank over three rounds, chance of top 3 and top 7, mean and 10th percentile of ours / best rival) and the regret table;
   - where a population of optimising teams ends up, and what beats our chosen strategy there;
   - which switches matter most (credits won or lost per switch) and which do not matter;
   - what the atlas could not answer and what would change the choice (hidden settings, network delay, visibility of rivals).
4. Register the chosen genome as policy `ours_atlas` (a fixed-gene `GeneBot`, plus the condition rules), and run the train gauntlet with `ours_atlas` and with the current `ours` as challenger (`python3 -m sim.gauntlet sim/experiments/gauntlet_train.json --workers 8 --challenger ...`), then the holdout once for both. Put both scoreboards in the report and in a new notebook entry "Atlas, run 1". Do not replace `sim/policies/ours.py`: the defender cycles decide which rules move over, on the gauntlet.

## More data from a second machine

The owner's Windows PC may have computed more cases for the same strategies (other maps and game seeds). If `data/atlas-from-pc/` exists and holds results, pool it: `python3 -m sim.atlas report --data-dir data/atlas --data-dir data/atlas-from-pc`, and say in the report how many matches came from each machine and whether the two disagree on any choice. If it does not exist, go on without it; the strategist pools it later.

## Rules for you

- Stop after about 75 minutes. All 8 cores for runs; nothing else heavy at the same time. No game servers. Do not commit. Do not edit `docs/STRATEGY.md` or `docs/API-AND-DATA.md`. No credentials in any file.
- Final message: the chosen rules in ten lines, the scoreboard of `ours_atlas` against `ours`, and the three things you trust least.
