# Brief: three rounds, and is it worth copying the winner?

HackItAll SAP 2026, game **The Spice Rush**. On Sunday the contest is three scored rounds on three different maps; the score is the sum over the rounds (read `docs/STRATEGY.md`, sections "Known for Sunday" and "Rules for the live bot (owner, 5 Dec)"). Between rounds every team sees who owns which outpost, what each paid, bid timing and the ranking, and teams may change their bot. So after round 1 many teams will copy the winner, or the top few. The owner wants to know: **is it worth copying the winner(s)?** For us, and what it does to us when others do it.

The simulator is in `sim/` (exact engine replica, `sim/engine.py`; matches as in `sim/field/runner.py` and `sim/field/play.py`; maps in `sim/field/maps.py` and `sim/maps.py`; admitted rival bots via `sim/field/admit.py`, the field's registry names `field_team_*`; our bots `ours_v2` and the genome challengers in `sim/field/plan.json`, built as in `sim/field/`). Reuse that code; do not change how the field study works.

## Build `sim/rounds/` (a package, stdlib only)

A three-round tournament: 20 seats, three different maps drawn from the field's map families (default-like most often), round length and lot length drawn as in the field plan. Each round is one ordinary match; the scores add up. Between rounds, apply a **switching rule** to some seats, using only what a team really sees between rounds (owners, prices paid, ranking):

- `stay`: keep the same bot.
- `copy_winner`: switch to the bot of the round's winner (in the simulator we may copy its policy: that is the upper bound of what copying can achieve).
- `copy_top3`: switch to one of the top three, chosen at random.
- `copy_visible`: keep your own bot but adopt what can be seen: bid caps raised to the prices the top teams paid for comparable outposts, and their bid timing. Implement it as a wrapper over any policy if feasible; if not feasible in the time, say so and skip it.

Fields (the 19 rivals): drawn from the admitted team bots (team_x*, team_c*, and any `team_m_*` that pass admission), with a share of them switching after each round: 0%, 30% and 60% of rivals using `copy_winner` or `copy_top3`.

Our seat, the arms to compare (paired: same maps, seeds and rivals for every arm):

1. `ours_v2` stays.
2. `proven_2` stays.
3. `ours_v2`, then copies the winner if we did not win (upper bound).
4. `ours_v2`, then `copy_visible` if we did not win.
5. `ours_v2`, switching to `proven_2` in rounds 2–3 if the field turned out to copy (half or more of the seats changed bot), a simple stand-in for the hand switch between prepared settings.

## Measure and report

Run on the server with at most 4 workers at nice 10 (the field study runs at the same time), about 90 minutes of matches, enough paired three-round tournaments to separate the arms (aim for 300+ per field). For each arm and field: mean cumulative rank, chance of first and of top 7 over the three rounds, mean cumulative net worth, and the paired difference against arm 1 with a 95% interval. Also: how a team that copies the winner does compared with the winner itself in the next round (does copying catch up, or do copies crowd each other out?).

Write `docs/reviews/copy-rounds.md` in plain language for the owner: the answer to "is it worth copying the winner(s)?" for us and for rivals, the numbers behind it, when it flips, and the if-rule we should take into the live bot (or "do not copy"). Keep the CLI simple: `python3 -m sim.rounds run --minutes M --workers W` and `python3 -m sim.rounds report`; results under `data/rounds/` (rows as JSONL, safe to stop and resume).

## Rules for you

- Stop after about 2.5 hours in total. Every shell command starts with `cd` to the repo. Process pools: spawn-safe `if __name__ == "__main__"`.
- Do not edit `sim/field/`, `sim/policies/ours*.py`, team bots, `docs/STRATEGY.md`, `docs/API-AND-DATA.md` or `strategy.html`. Do not commit. No game servers, no network, no credentials.
