# Brief: build the Proven 2 → Fable trading switch (5 Dec, competition day)

The switch study (`docs/reviews/switch-study.md`, read it fully, and `tools/switch_study.py`) found:
keep Proven 2's auction, then, when the depth-3 rule in the report fires, trade with full frozen Fable
(`sim/policies/fable_frozen.py`) instead of Proven 2. Fixed-auction replays: +4.41 pp first place
(95% CI +2.46 to +6.55), +128k mean net worth, no rounds without an outpost.

Build, as NEW files (never edit `ours.py`, `fable_frozen.py`, the hybrids, `bot/` code or existing
`config/` files):
1. `sim/policies/switch_fable.py` — a `Policy` class constructible with no arguments: Proven 2 genes
   (plan.json `challengers.proven_2`, or a frozen embedded copy) for the auction; when the auction phase
   ends, compute the report's features once and pick the trading mode with exactly the report's rule;
   hand trading over to a Fable instance whose state is consistent (it must know our outposts, stock,
   cash). Register it in `sim/policies/__init__.py` next to `fable_frozen`. Stdlib + `common` only, passes
   `sim.field.admit.static_check`, round end unannounced, rival prices/stock hidden.
2. Check every feature (`total_paid`, `own_total_shelf`, `min_shelf`, `max_shelf`,
   `own_shared_population`) is computable from what the LIVE game exposes (`docs/API-AND-DATA.md`, the
   live adapter in `bot/`). If one is not, say so plainly and use the closest live-observable equivalent,
   and re-measure the replay gain for that version with `tools/switch_study.py`'s replay method.
3. Test: replay at least the study's 180 held-out cases (or the method in `tools/switch_study.py`) with the
   built policy and confirm the gain matches the report within noise; field smoke
   `python3 -m sim.field run --minutes 2 --workers 2 --machine smoke --data-dir <tmp>` with a temporary
   plan copy; one isolated live-adapter game the same way the live-bot-timers job did (kit servlet over
   local pipes is fine). Report callback p99/max.
4. Add `config/switch_fable.toml` (new file, same shape as the existing configs) so the live bot can run it.
5. Prepare `sim/field/plan-v8.json` (copy plan.json; version 8; challengers proven_2, switch_fable,
   hybrid_pricing; same mixes and map quotas). Do NOT replace `sim/field/plan.json`.

Write `docs/reviews/switch-build.md` (short: what was built, feature availability live, replay gain,
smoke, callback times). Commit only your files, `git pull --rebase` (if blocked by others' unstaged
changes, fetch and push when not behind), push to main, add one bullet to
`docs/changes/2026-12-04-strategy_lab.md`. If the push fails, leave the commit on a local branch named
`switch-build` and say so.

Machine: shared 8 GB server with other jobs: `nice`, at most 2 cores, own temp dirs, stop what you
start. Deadline: 14:30. Finish with a 5-line summary.
