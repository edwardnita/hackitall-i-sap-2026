# Addendum for this run (Saturday 5 Dec, morning)

Read `docs/briefs/atlas-analyse.md` below and follow it, with these facts about the data:

- The complete Atlas 1 run is MacBook 1's copy: `data/atlas-in/192-168-1-128-8zkx/` (role leader, stage E, 20907/20907 units, 86,767 matches). It resumed the server's checkpoint, so the server's own `data/atlas/` is an older partial copy (stage B) of the same plan: do not double-count it. MacBook 2's copy (`data/atlas-in/vlads-macbook-pro-local-659g/`, helper, incomplete) may add rows; check overlap before pooling.
- If `python3 -m sim.atlas report` cannot be pointed at that folder directly, copy it to a scratch folder under `data/` and report from there; never modify `data/atlas-in/`.
- The overnight field study is done: `docs/reviews/field-tables.md` (9,241 paired matches vs 20 blind-written rival bots). Use it as a cross-check: say where the atlas and the field study agree and where they disagree.
- Never refer to the second laptop by its host name in the report; call it "MacBook 2".
- Cap: 75 minutes, 8 workers, process pools run here are fine.

---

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
   - the pressure map (owner's request, 4 Dec): rivals reach us only through the auction, the drills and the outposts sharing our zones, and the atlas played fields covering every level of pressure on each. Show, as a small table per channel and for the combinations that matter, how the chosen strategy does at each level, which other strategy is better there and by how much, and the regions where nothing wins. Say for each region whether a team playing to win would ever create it. Each pressure the rules depend on must be something the bot can read during a match: name the reading;
   - the result on the known settings (the code's and the kit's values, 500 ticks) and on the varied ones separately; the choice is made on the known ones, and the varied ones only veto a strategy that collapses there;
   - what the atlas could not answer and what would change the choice (hidden settings, network delay, visibility of rivals).
4. Register the chosen genome as policy `ours_atlas` (a fixed-gene `GeneBot`, plus the condition rules), and run the train gauntlet with `ours_atlas` and with the current `ours` as challenger (`python3 -m sim.gauntlet sim/experiments/gauntlet_train.json --workers 8 --challenger ...`), then the holdout once for both. Put both scoreboards in the report and in a new notebook entry "Atlas, run 1". Do not replace `sim/policies/ours.py`: the defender cycles decide which rules move over, on the gauntlet.

## More data from other machines

The owner's Windows PC (and possibly a rented server) may have worked on the same run: their copies are under `data/atlas-in/<machine>/` (see section 6 of `docs/briefs/atlas-build.md`). `report` pools them by default. Say in the report how many matches came from each machine, check that the machines agree where they played the same units (a disagreement means a platform difference: report it and trust the server's rows), and go on without them if there are none.

## Rules for you

- Stop after about 75 minutes. All 8 cores for runs; nothing else heavy at the same time. No game servers. Do not commit. Do not edit `docs/STRATEGY.md` or `docs/API-AND-DATA.md`. No credentials in any file.
- Final message: the chosen rules in ten lines, the scoreboard of `ours_atlas` against `ours`, and the three things you trust least.
