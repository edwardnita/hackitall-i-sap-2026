# Strategy lab

- **Date:** 2026-12-04
- **Type:** Added
- **Milestone:** Strategies can be played and compared offline, thousands of matches at a time, without the game server.

## What changed
- The rules of The Spice Rush are written down as checked in the organisers' server source (`docs/STRATEGY.md`, `docs/API-AND-DATA.md`, reviews by three models in `docs/reviews/`).
- `sim/` holds an offline copy of the game engine, a map maker, predicted rival bots, our first bot and a fixed set of test matches shaped like Sunday (20 teams, 38 outposts, about 500 ticks).
- `tools/night.sh` runs the lab unattended: improvement cycles, an attacker that looks for our weaknesses, a hunt for unusual plays and a broad search over strategies. Steps resume after a failure or a restart.
- `tools/save.sh` saves the work to GitHub every 30 minutes.
- A check of the whole player API on a local server (`docs/reviews/api-dissection.md`): what a bot can read about rivals with the visibility settings off and on. Its corrections are in the two rule documents.
- `index.html` shows the lab's progress (steps, test results, latest events) from a summary rewritten every minute.

## Why
The contest is decided by rules that can be simulated exactly, so the strategy is chosen from measured matches against many kinds of rivals, not from guesses.

## Notes
The live bot is not written yet; it waits for the strategy to be approved. The kit's demo keys are read at run time and are not in this repo. `logs/` stays on the server.
- Windows PC as a second machine for the atlas: `pc-atlas.bat` waits for the go-ahead file `pc-atlas.ready`, which `tools/pc_ready_job.sh` publishes after checking the atlas in the PC's conditions; `tools/announce.py` sends the owner a phone notification through F.L.I.K. from unattended jobs.
- Several machines, one atlas run: the server leads and publishes each stage's plan, helpers take the work from the other end, results travel on `machine/<name>` branches (`tools/atlas_sync.py`, brief `docs/briefs/atlas-sync.md`), and the progress page lists the machines.
- Machine pool: any teammate's Windows, macOS or Linux computer joins the atlas with one pasted line (`join.bat`, `join.sh`, guide `docs/JOIN.md`); each machine gets its own branch and extra cases, keeps itself awake (`--gentle` to share the computer), and the progress page shows every machine, the pool total and who has left.
- Atlas, rivals by pressure: rivals reach us only through the auction, the drills and the outposts sharing our zones, so the atlas plays fields that cover every level of pressure on each (a `PressureBot`), records the pressure met in every match and reports a pressure map. Known settings (code and kit values, 500 ticks) carry three quarters of the cases and decide the choice. A network layer on the finalists follows on Saturday.
- Atlas, ranges and coverage: every number is covered as ranges with a stated step (finer where the answer changes), the report carries a coverage table, and result rows are compact so that a night of the whole pool stays under 1 GB per machine.
- Atlas, auction in depth: an auction-only mode played in very large numbers, a value table fitted on full matches, and bid caps searched from 0 to 100,000 on fine steps. Nothing is dropped for storage: compact rows travel through GitHub, the full row of every match stays on each machine (`data/atlas*-full/`) and is collected afterwards.
- Second atlas: an independent one (`sim/atlas2/`, built by Claude Opus from `docs/briefs/atlas2-build.md`) runs next to the first; in the morning the strategy each one chose (`ours_atlas`, `ours_atlas2`) is judged by the same gauntlet and head to head. It is also the fallback if the first build fails.
- Second atlas built (`sim/atlas2/`, report `docs/reviews/atlas2-build-report.md`): racing evolution on paired cases with ranges split where neighbours disagree, an auction-only lab sweeping both caps from 0 to 100,000 with a value table and a bid rule, and a final stage over every field type and pressure cell with an invasion table; `ours_atlas2` plays its `champion.json`. Runs overnight as the unit `spice-atlas2` (2 workers beside the first atlas, 8 alone) and on teammates' computers with `--second`. Proven on 4 Dec: a 12-minute trial ran through the whole search with 0 errors, `ours_atlas2` played 40 train-gauntlet matches with 0 DNQ, and the server unit started at 19:20 with 8 workers at about 2.8 matches a second.
- Mentors' answers (4 Dec evening) entered in `docs/STRATEGY.md` and the atlas brief: exactly 40 outposts, lots of probably 10 seconds, about 500 ticks but not guaranteed, rivals' prices and stock stay hidden. Both atlas builds were given them.
- Progress page: the machine section became a "Machine pool" that is always there: one total, a card per atlas (state, open to other computers or not, coverage bars, every machine with its speed and share, machines that left), a short "How the pool works" and the join lines. Steps taken out of the night (marker says `skipped`) are no longer shown as done; the page says they are on hold.
- Announced API change (`zones[].storeIds` in `/game/state`): entered in `docs/STRATEGY.md` and `docs/API-AND-DATA.md` as the first source of the map, with the old sources as fallbacks. `tools/storeids_impact.py` measured what knowing the map before the auction is worth to our bot (60 matches in four worlds): about 1.7 M of 4.65 M net worth, against about 0.5 M lost because rivals know it too. The simulator and both atlases already assumed it, so nothing is re-run.
- Scale check, 4 Dec 20:40: the pooled report of the second atlas takes 3.8 s and 167 MB for 69,000 rows (matches plus auction-only runs), about 1.8 KB a row, so it would have passed the 2 GB limit of the unit `spice-atlas2` near 1 million rows, expected in the night with three machines. The limit was raised to 4 GB on the running unit (`systemctl --user set-property --runtime`, no restart), good for about 2 million rows. Beyond that the report has to read the rows as a stream (`sim/atlas2/report.py`).
