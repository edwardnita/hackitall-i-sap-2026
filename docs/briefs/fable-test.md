# Brief: test the Fable challenger against Proven 2

Do the task below, written by the Fable author, with the owner's amendments after it. The amendments win where they differ.


Test the **Fable variant** against the approved baseline before anything about it is adopted. It is a challenger only: until this test says otherwise, Proven 2 stays the baseline and the live bot, `config/strategy.toml`, the running field study and the bot challenge stay exactly as they are.

What it is: `sim/policies/second_opinion.py`, described in `docs/reviews/fable-strategy-second-opinion.md`. It recovers every rival's price from the public rating steps and picks its own price each tick by profit now plus the value of the rating shares that price leaves behind; it has its own auction and supply rules. It passes the field's source check (`sim.field.admit.static_check`), uses the standard library and `common.order` / `common.quote` only, and its slowest callback so far was 6.7 ms. On 16 paired matches in my own runner it averaged rank 4.25 and 2.80M against Proven 2's 9.62 and 1.78M at the house table, but that sample is small, was tuned on the same seeds, and Proven 2 won only 1.06 outposts there, so treat it as a reason to test, not as a result.

Do this:

1. **Freeze both sides.** Record the commit and settings of the owner-selected Proven 2 and the hash of `sim/policies/second_opinion.py`. Do not edit the Fable file during the test; register it under a new challenger name (not a `team_*` name, so it does not join other experiments as a rival).
2. **Paired field test.** Same maps, rival line-up, seat, lot order and seeds for Proven 2 and for Fable, in separate runs, on the existing Sunday-shaped map and rival families (distinct and strongest tables, crowded supply, shared zones, copy-heavy tables). Aim for at least 100 fresh three-round sets; none of the seeds of `tools/team_match.py --seed 1` matches 1–16, which were used for tuning.
3. **Head to head.** Put Fable and Proven 2 at the same table with 18 identical rivals, and replay each set with the two seats swapped.
4. **Price-war check.** Report separately the matches where Fable shares its zones only with Proven 2, Ours v2 or copies of itself. This is its known weakness: it leads followers into a price war.
5. **Live-rule checks.** Confirm it still works with the round end unannounced, with rivals' prices and stock hidden (it needs only ratings, owners and its own data), with rounds of 300 to 500 ticks, and report callback time at the 99th percentile and the maximum.

Report, per table type and overall, with paired 95% intervals resampled by three-round set: chance of first place and of top 3 on the three-round sum, mean cumulative net worth and the paired difference, top-7 rate, outposts won, and rounds without an outpost.

Verdict rule: Fable becomes the baseline candidate only if its three-round first-place and top-3 rates are both clearly above Proven 2's (intervals excluding zero) and it has no more rounds without an outpost. If the result is mixed, keep Proven 2 and say which single part (rival-price reading and pricing, auction rule, or supply rule) is worth porting onto Proven 2 as its own paired test. If the interval includes zero, say inconclusive and keep Proven 2.

Known wrinkle: `tools/team_match.py --rivals house` expects `consensus` and `ours_atlas2` in `sim/field/plan.json`, which later plan versions dropped; it may fail with a KeyError until those two specs are restored from commit 165eddb.

## Owner's amendments (5 Dec)

- **Freeze by copy.** The author's chat may still touch its files. Copy what you test into new files under new non-`team_*` names (`sim/policies/fable_frozen.py` from `second_opinion.py`, hash starts eac977d3406f10bd), record the source hash and Proven 2's commit and genes (`sim/field/plan.json` → `challengers.proven_2`), and test only the copies. Never edit the author's files.
- **Sample size.** At least 300 fresh three-round sets per comparison, more if time allows; 100 cannot separate first-place rates. Reuse `sim/rounds` (the copy-rounds study) and `sim/field` code rather than writing a new runner.
- **Verdict.** The challenger replaces Proven 2 only if ALL hold: the author's rule above; the paired net-worth gain interval is above zero on the strongest and the copy-heavy tables; its first-place rate is not lower; it has no more rounds without an outpost. Otherwise keep Proven 2, and name the single part worth porting onto Proven 2 as its own paired test.
- **Deadline.** Interim numbers in the report by 12:00, final by 13:30. Report: `docs/reviews/fable-test.md`, short, verdict first, then tables and reproducible commands.
- **Machine.** Shared 8 GB server: `nice`, at most 2 cores, your own temp dirs; stop everything you start. Do not touch `bot/`, `run.*`, `config/` (the live bot is being built), the field plan, the running studies, or other chats' uncommitted files. Commit and push only your own files (`git pull --rebase` first). Add one bullet to `docs/changes/2026-12-04-strategy_lab.md`.
- Finish with a short summary: verdict, the key numbers, what is still uncertain.
