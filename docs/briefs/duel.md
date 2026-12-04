# Brief: score the two improvement rounds (Astra against Opus)

HackItAll SAP 2026, game **The Spice Rush**. Two models each did one defender cycle (see `docs/briefs/lab-defender.md`) from the same starting bot (`sim/policies/versions/ours_v0.py`) and the same gauntlet:

- **Astra** (Codex) worked in this repo: its result is the current `sim/policies/ours.py` (also saved under `sim/policies/versions/`), notes in `docs/reviews/lab-notebook.md`.
- **Opus** (Claude) worked in a copy: its result is `.arena/opus/sim/policies/ours.py`, notes in `.arena/opus/docs/reviews/lab-notebook.md` under "Opus round 1". If `.arena/opus/logs/round.done` does not exist, Opus did not finish: score what is there and say so.

## Do

1. Copy Opus's bot to `sim/policies/versions/ours_opus1.py` and register it as policy `ours_opus1` (if it imports helpers that differ in the copy, bring those along under new names; do not overwrite files of this repo). If Opus changed tests, ignore them.
2. Run the **holdout** gauntlet (`sim/experiments/gauntlet_holdout.json`, this repo's spec for all three) with `--workers 8` for three challengers: `ours_v0`, the current `ours` (Astra) and `ours_opus1`. Same seeds, so the comparison is paired.
3. Run a head-to-head: sunday-shape matches (20 teams, 38 outposts, 500 ticks, SEQUENTIAL) in which Astra's and Opus's bots sit in the same field with the usual mixed rivals, at least 100 matches over different maps, each of the two taking the first and the last place in the tick order equally often.
4. Write `docs/reviews/duel-report.md`: one table (rows v0, Astra, Opus; columns for the sunday slice and the robustness slice: rounds without an outpost, mean and 10th percentile of ours / best rival, win rate), the head-to-head result, the paired difference Astra − Opus with its noise, and what each model changed (two lines each, from their notes). State plainly which bot is better, or that the difference is inside the noise.
5. If Opus's bot is better by the keep rule of the defender brief (zero rounds without an outpost, higher mean on the sunday slice, 10th percentile not lower by more than 0.01, robustness slice holds), make it `sim/policies/ours.py`, keep Astra's as its saved version, and make `python3 -m unittest sim.test_ours` pass. If the two changed different rules, do not merge them now; list the Opus changes worth trying in the notebook as leads for the next defender cycle. Append a short entry "Duel, round 1" to `docs/reviews/lab-notebook.md` with the table.

## Rules for you

- About 30 minutes. All 8 cores; nothing else heavy at the same time. No game servers. Do not commit. No credentials in any file.
- Final message: the table and one sentence saying which model did better.
