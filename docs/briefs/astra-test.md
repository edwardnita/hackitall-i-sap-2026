# Brief: test the Astra challenger against Proven 2

Do the task below, written by the Astra author, with the owner's amendments after it. The amendments win where they differ.


Build and test the **Astra Strategy** in docs/reviews/astra-strategy-second-opinion.md as a separate simulator challenger. Use a new Astra-specific policy name. Keep the existing blind Astra entry, Fable’s work, the incumbent and production configuration intact.

Freeze the owner-selected Proven 2 version and record its revision and settings. Implement two variants, Proven 2 with only Astra pricing, and full Astra with its auction and supply decisions. Use player-visible information exclusively. Verify that price selection still works with all rival prices, stocks and supplier associations hidden, and the round end unannounced. Report callback latency against the repository admission limits.

Freeze variants before evaluation. Draw at least 100 fresh three-round sets across existing Sunday-shaped map and rival families, including crowded supply, shared zones and copy-heavy tables. Pair the same maps, rival lineup, seat, order and random seeds for all three variants in separate runs. Then put full Astra and Proven 2 together with 18 identical rivals and replay each set with seats swapped. Keep holdout seeds separate from tuning and report any failure or qualification miss.

Declare the head-to-head winner by how often its three-round cumulative net worth beats the other bot, averaging the two seat orders within each set. Also report field first-place rate, paired cumulative net-worth difference, top-seven rate and qualification. Give paired 95% uncertainty intervals resampled by three-round set. Report an inconclusive verdict if the head-to-head interval includes parity, and flag disagreement between duel and field results. Show which changes earned the difference and in which conditions Astra lost. Return the verdict and reproducible commands. Leave promotion to the owner.

## Owner's amendments (5 Dec)

- **Freeze by copy.** The author's chat may still touch its files. Copy what you test into new files under new non-`team_*` names (e.g. `sim/policies/astra_frozen.py`), record the source hash and Proven 2's commit and genes (`sim/field/plan.json` → `challengers.proven_2`), and test only the copies. Never edit the author's files.
- **Sample size.** At least 300 fresh three-round sets per comparison, more if time allows; 100 cannot separate first-place rates. Reuse `sim/rounds` (the copy-rounds study) and `sim/field` code rather than writing a new runner.
- **Verdict.** The challenger replaces Proven 2 only if ALL hold: the author's rule above; the paired net-worth gain interval is above zero on the strongest and the copy-heavy tables; its first-place rate is not lower; it has no more rounds without an outpost. Otherwise keep Proven 2, and name the single part worth porting onto Proven 2 as its own paired test.
- **Deadline.** Interim numbers in the report by 12:00, final by 13:30. Report: `docs/reviews/astra-test.md`, short, verdict first, then tables and reproducible commands.
- **Machine.** Shared 8 GB server: `nice`, at most 2 cores, your own temp dirs; stop everything you start. Do not touch `bot/`, `run.*`, `config/` (the live bot is being built), the field plan, the running studies, or other chats' uncommitted files. Commit and push only your own files (`git pull --rebase` first). Add one bullet to `docs/changes/2026-12-04-strategy_lab.md`.
- Finish with a short summary: verdict, the key numbers, what is still uncertain.
