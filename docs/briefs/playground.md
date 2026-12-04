# Brief: the playground page (see the chosen strategy against any case, no AI)

HackItAll SAP 2026, game **The Spice Rush**. The owner follows the lab from a phone, on the static page `index.html` (repo root, served as plain files; it reads `logs/dashboard.json`). He wants a second page where he can **pick a case (map, rivals, settings) and see how our chosen strategy does in it**, watch a match tick by tick, and see the strategy as a tree of decisions. Everything on it comes from simulations that ran without AI.

Read first: `index.html` and `tools/dashboard.py` (the style and the way data reaches the page), `docs/reviews/atlas-report.md`, `docs/reviews/atlas-tables.md` and `docs/reviews/atlas-build-report.md` if they exist, `sim/atlas/` if it exists, `sim/gauntlet.py` (`--trace-cell`), `sim/tournament.py`, `sim/experiments/gauntlet_train.json`, the result files in `data/tournaments/gauntlet_*/` and `data/atlas/`.

## Limits that shape the design

- The page is served by a plain static file server. There is no backend: the page can only read files. So everything shown is computed beforehand by a script and written as JSON.
- Phone first (360 px wide), then desktop. One file per page, no build step, no libraries, no network requests except the JSON files. Charts are inline SVG or canvas written by hand.
- Same look as `index.html` (its colours, type sizes, cards). No small label lines above headings. Plain words: "outpost", "round", "rivals", never internal names such as "cell", "genome", "slice" without a plain label next to them.

## Build

### 1. `tools/playground_data.py` (no AI, stdlib only, safe to run again and again)

Writes `logs/playground/` (the folder is served but not committed):

- `index.json`: the strategies available (the chosen one first: `ours_atlas` if the atlas analysis registered it, otherwise `ours`; plus `ours_v0` and the best few alternatives from the atlas), the values of every case setting that exists in the computed data (map type, rivals' field, round length, seconds per lot, our place in the order of a tick, what is visible about rivals, team count), when it was written and how many matches it covers.
- `cases/<key>.json`: for every combination of settings that has matches, per strategy: matches, mean and worst-10% of our net worth ÷ best rival (capped at 2), mean rank, rounds without an outpost, chance of top 3 and top 7, mean credits. Small files, loaded when picked.
- `matches/<id>.json`: full traces for a sample: for each of about 40 important case groups, the worst, the median and the best match of the chosen strategy (use the simulator's `trace=True`; replay them here, it is seconds per match). A trace holds: the auction lot by lot (outpost, zones, winner, price, our bid and cap), then per tick for us and for the three best rivals: net worth, cash, stock, price, rating, units sold, contracts started or cancelled, and the rule that fired for each of our decisions if the policy can report it. Keep each file under 400 kB (thin the ticks if needed).
- `tree.json`: the chosen strategy as a tree of decisions: condition → action, from the if-rules in the atlas report or, if there is none, from the structure of the policy's code. For each branch: how often it fired in the sampled matches, and where the atlas measured it, the credits it gains over the next best option.
- Use all cores only briefly: at most 4 workers, `nice`. Skip matches already traced (resumable). Whole run under 10 minutes; a later run only adds what is new.

### 2. `playground.html` (repo root)

Three parts on one page, in this order:

1. **Pick a case.** The settings as tap-able chips (no native selects), one row per setting, with "any" as the default for each. Below: the chosen strategy's numbers for the matches that fit (how many matches, mean, worst 10%, mean rank, rounds without an outpost, top-3 chance) and a short ranked table of the alternatives for the same case, so it is visible at once whether our pick is the best there and by how much it trails if not. A combination without matches says so and offers the nearest one that has them.
2. **Watch a match.** The sampled matches that fit the picked case (worst, typical, best). Tapping one opens the replay: the auction as a list, then a chart of net worth over the ticks (us against the three best rivals), with a scrubber; under it, for the tick under the scrubber: our stock, price, rating, units sold, what we ordered or cancelled and which rule decided it.
3. **The decision tree.** `tree.json` drawn as a collapsible tree: condition, action, how often, what it earns. Collapsed to the first two levels on a phone.

Add one link to it at the top of `index.html` ("Playground") and one back.

### 3. Check it

- `python3 tools/playground_data.py` runs clean twice in a row; the JSON files parse; sizes are within the limits.
- Open both pages in a headless browser (`/usr/bin/google-chrome --headless=new --screenshot`, from a throwaway static server on port 18120 that you stop afterwards) at 390×844 and 1280×800, save the screenshots to `logs/playground/shots/`, look at them and fix what is broken or overflowing. Tap through the real interactions with a small script if you can drive the browser; otherwise test the page's functions with Node on the generated JSON.
- If the atlas data does not exist, build everything from the gauntlet results alone and say so on the page in one line.

## Rules for you

- About 90 minutes. Other jobs are running on this machine: keep CPU use modest and memory under 1 GB. No game servers. Do not commit. Do not edit `sim/policies/ours.py`, the gauntlet specs, anything in `tools/` other than the new script, `docs/STRATEGY.md` or `docs/API-AND-DATA.md`. No credentials in any file.
- Final message: what the page shows, what it was built from (how many matches, which strategies), and anything that is thin or missing.
