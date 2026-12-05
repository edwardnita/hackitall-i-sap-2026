# Brief: Proven 2 + Fable hybrids for the MacBook pool (5 Dec, competition day)

Field plan 6 (`docs/reviews/field-tables.md`, ~5,900 paired cases) shows frozen Fable
(`sim/policies/fable_frozen.py`, design in `docs/reviews/fable-strategy-second-opinion.md`) and
Proven 2 (`sim.policies.ours.Ours` with genes `sim/field/plan.json` → `challengers.proven_2`) are
strong in different places:
- strongest-rivals tables: first place Fable 45.6% vs Proven 2 17.7%;
- distinct tables: Fable 25.6% vs Proven 2 41.1%; copies of the challenger: 13.4% vs 17.0%;
- Fable collapses on `three_zones_per_site` maps (0% first, rank 14.8).
Read the per-map and paired sections of the report and both policies before deciding anything.

Build, as NEW files (never edit `ours.py`, `fable_frozen.py`, `second_opinion.py`, `bot/`, `config/`):
1. `sim/policies/hybrid_pricing.py` — Proven 2's auction and supply, Fable's rival-price reading and
   per-tick pricing.
2. `sim/policies/hybrid_auction.py` — Proven 2's pricing and supply, Fable's auction rule.
3. Optionally one more variant if the data clearly points elsewhere (explain why in the report).
Each exposes a `Policy` class constructible with no arguments (Proven 2 genes loaded from plan.json at
construction or embedded as a frozen copy), is registered in `sim/policies/__init__.py` next to
`fable_frozen`, uses stdlib + `common` only, passes `sim.field.admit.static_check`, works with the round
end unannounced and rival prices/stock hidden, and keeps every callback fast (report p99 and max).
Smoke test each with `python3 -m sim.field run --minutes 2 --workers 2 --machine smoke --data-dir <tmp>`
using a temporary plan copy, never the live plan.

Then prepare plan 7 as `sim/field/plan-v7.json` (copy plan.json; version 7; challengers proven_2,
fable_frozen, hybrid_pricing, hybrid_auction; mixes distinct, strongest, challenger_copies; same maps
quotas). Do NOT replace `sim/field/plan.json` yourself: the owner's assistant swaps it in when plan 6 is
done. Write `docs/reviews/hybrid-build.md` (short: what each variant takes from whom, smoke results,
callback times). Commit only your files, `git pull --rebase` (if blocked by others' unstaged changes,
fetch and push when not behind), push to main, add one bullet to `docs/changes/2026-12-04-strategy_lab.md`.

Machine: shared 8 GB server with other jobs: `nice`, at most 2 cores, own temp dirs, stop what you
start. Deadline: 12:30. Finish with a 5-line summary.
