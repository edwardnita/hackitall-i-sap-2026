# Brief: can a small classifier pick between Proven 2 and Fable per game? (5 Dec)

Field plan 6 plays frozen Fable (`sim/policies/fable_frozen.py`) and Proven 2 (`Ours` + genes from
`sim/field/plan.json` → `challengers.proven_2`) on the SAME cases (map, rivals, seat, seeds). Rows:
`data/field/rows-v6-*.jsonl` and `data/field-in/*/rows-v6-*.jsonl` (keys: mix, map, ticks, lot, rivals,
seats, zones, sites with columns in `data/field/status.json` → `site_columns`, …; read
`sim/field/study.py` and `sim/field/report.py` for the exact layout). Summary in
`docs/reviews/field-tables.md`: Fable wins far more first places against the strongest rivals, Proven 2
far more against distinct rivals, Fable collapses on `three_zones_per_site` maps.

Question: is there a rule the bot could apply LIVE, using only what it can observe by the end of the
auction (map geometry and zones, lot count, shelf sizes, supplier list, the clearing prices and buyers of
every lot, its own outposts, tick interval; NOT the mix label, rival identities or the map family name),
that picks "Fable mode" or "Proven 2 mode" for the trading phase and beats always-Proven-2?

Do:
1. Build per-case features (observable only, as above) and the paired label/gain (net worth and rank of
   Fable minus Proven 2 on the same case). Standard library only (no numpy/sklearn needed; write a tiny
   decision-tree / stump search yourself).
2. Fit depth-1 to depth-3 trees with a min leaf size of 100, choosing splits by mean paired gain in first
   place and net worth. Validate by holding out whole machines' or seeds' blocks (never random rows of the
   same case), and report held-out: first-place rate, top-3, top-7, mean net worth, rounds without an
   outpost, for always-Proven-2, always-Fable, and the switch rule.
3. Caveat honestly: the switch result is an upper bound because it assumes switching after the auction
   gives the same trading result as playing that bot whole (auction rules differ). Say how much of the
   gain would survive if only the trading part switches (use `sim/policies/hybrid_pricing.py` if it exists
   by then; otherwise state it as untested).
4. Verdict: worth building as a challenger (the gain must be clearly above zero held-out, with intervals)
   or not. If yes, write the rule as plain if/else in the report.

Report: `docs/reviews/switch-study.md`, verdict first, short. Read-only on all existing code and data;
write only your report and a script `tools/switch_study.py`. `nice`, 1 core, no servers. Commit only your
files (fetch; push when not behind), add one bullet to `docs/changes/2026-12-04-strategy_lab.md`.
Deadline 13:00. Finish with a 5-line summary.
