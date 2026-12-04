# Brief: make our bot win the gauntlet (defender, one lab cycle)

You are one cycle of a long-running lab loop for the HackItAll SAP 2026 game **The Spice Rush**. Each cycle starts with no memory: everything you know from earlier cycles is in `docs/reviews/lab-notebook.md` and in the code. Read first, in this order:

1. `docs/reviews/lab-notebook.md` (if it exists) — what was tried, kept, reverted, and the current numbers.
2. `docs/reviews/SYNTHESIS.md` — the rules as checked in the Java source, the ranked edges and experiments.
3. `docs/reviews/RIVALS.md`, `docs/reviews/tournament-report.md`, `docs/reviews/ours-v0-report.md`, `docs/reviews/engine-report.md` (section "Writing a policy").
4. `sim/policies/ours.py` (our bot), `sim/tournament.py` (spec format), `sim/policies/` (rivals).
5. If it exists: `docs/reviews/api-dissection.md` (what a player can really see or infer about rivals, verified on the server; the bot may react to exactly those observations).
6. If they exist: `docs/reviews/atlas-report.md` (the strategy atlas: every switch of a parametrised bot played against many fields; its chosen rules and its policy `ours_atlas` are your strongest leads, and a rule moves into `ours.py` when the gauntlet confirms it) and `docs/reviews/duel-report.md` (what another model changed from the same start).

The organisers' kit (read-only, the truth about every rule): `/home/eduard/Desktop/ai_server/SpiceRush`.

## What counts

The real contest: about 20 teams, 3 rounds on an unknown map with unknown settings, each team's net worth summed over the rounds, but a team with a worse classification in any round (no outpost = DNQ) ranks below every clean team. So:

- **Never DNQ.** Zero rounds without an outpost in the whole gauntlet is a hard requirement.
- Then **maximise net worth relative to the best rival**, with a strong lower tail (bad rounds cost more than good rounds gain, because the sum over three rounds decides).
- The bot must be a generalist: nothing fitted to one map, one round length or one field. Every number in `ours.py` is either read from the game, inferred from observations, or a parameter in `DEFAULTS` that the gauntlet justified.

## Known for Sunday (from the organisers, 4 Dec)

- 20 teams, one bot per team. About 38 outposts on the map, at most 2 per team. So 40 slots for 38 outposts: nearly every outpost will be sold, and if 19 teams take two each, the last team gets none.
- **About 500 ticks per round** (a round should last about 20 minutes; a playing tick will probably stay 2 seconds). Treat 400–600 as possible. With the kit's 10% rule the longest contract is then about 50 ticks.
- **The auction is sequential: one outpost at a time, a few seconds each**, 2–3 minutes in total (so about 3–5 seconds per outpost; with the 500 ms bid cooldown that is 6–10 bid attempts per outpost at most).
- **Three independent rounds on three different maps.** Every round starts again with a lobby, 100,000 credits, a new auction and new contracts. Only the team key stays. The net worth of the three rounds is added up.
- The server is reached over the internet: one URL and one key per team. Expect real network delay (measure it on Sunday before the first round).
- **All 20 teams play in the same game** in every round, no groups (owner, 4 Dec). Plan for one key per team: a second key is only likely if the first breaks, so no separate dashboard stream.
- **Everything a player key can read or work out about rivals may be used as a tactic** (owner's decision, 4 Dec), the gaps in contract ids included. The hidden economy settings: use the values found in the code as the starting point and correct them from what the bot observes in the round.
- Still unknown: what a player can see about rivals (read the visibility flags from the API at run time), whether the hidden economy settings differ from the kit's, the maps.

Give this shape most of the weight. The gauntlet must have a slice `sunday`: 20 teams, 38 outposts, max 2 per team, 100,000 starting cash, SEQUENTIAL auction with 3, 4 and 5 second lots, 400, 500 and 600 ticks (500 most often), maps generated with the map maker across its usual variety of zones, overlap, shelves and suppliers (the three Sunday maps are unknown and all different), map seeds split between train and holdout. This slice is about 70% of all gauntlet matches, in every field. The remaining 30% is the robustness slice: other team counts and outpost counts, 50, 300 and 1,800 ticks, ZONE_PARALLEL, other duration fractions and the "settings differ from the kit" cells. If the gauntlet exists without this shape (cycle 1 built it before the organisers answered), rebuild the specs now, re-run the baseline for the current `ours` and for `ours_v0`, and write in the notebook that earlier numbers are not comparable. A change is kept on the `sunday` slice numbers first; the robustness slice only has to hold: zero DNQ and no fall of more than 0.03 in its mean ratio.

What this shape implies (test, do not assume): at 500 ticks an outpost earns many times the 100,000 starting cash, so every serious rival is limited by cash, not by value. The questions that decide the round are how to split 100,000 between the first outpost, the second outpost and the opening stock; how fast a small opening order turns into revenue that funds bigger orders (revenue arrives every tick, prepayment is the brake); when in a 38-lot sequence prices are lowest (rivals run out of cash and slots as the auction goes on, but waiting risks ending with no outpost); and how much rating built in the first 100 ticks is worth over the remaining 400. With lots of only 3–5 seconds there is time for few bids: the bid rule must work with one or two attempts per lot.

## The gauntlet (build it in the first cycle, never weaken it later)

If `sim/experiments/gauntlet_train.json` does not exist, create the gauntlet; otherwise use it as it is.

- Register our bot as policy `ours` (it must use the tick-zero callback: we measured on the real server that our first contract arrives 5 ms after PLAYING opens) and keep every earlier kept version as `ours_v<N>` under `sim/policies/versions/` so that old versions serve as rivals.
- Fields, each with exactly one `ours` seat as the challenger:
  - `mixed`: the `baseline_field` composition;
  - `blind`: only `blind_astra`, `blind_sol`, `blind_opus` (about 7/6/6);
  - `weak`: mostly `reference`, `late_starter`, `monopoly_fixed`, `zone_follower`, `idle`, `random_bot`, plus three blind bots;
  - `mirror`: four older or current copies of ours plus blind bots;
  - `hostile`: every hostile policy in the registry plus every policy listed in `sim/experiments/attackers.json` (written by the attacker cycles; may not exist yet) plus blind bots.
- Axes: all 12 map families; 8, 12 and 20 teams; 50, 300 and 1,800 ticks; SEQUENTIAL and ZONE_PARALLEL; duration fraction 0.1 and 0.5; and a "settings differ from the kit" slice (demand per customer 1 and 2, elasticity 2 and 4, cancel penalty 10 and 40, starting balance 50k and 200k, max stores per team 1 and 3) in which our bot is **not** told the changed values unless a player could read them from the API.
- Half of the cells announce the round length to every bot that accepts it, half do not.
- `gauntlet_train.json` uses map seeds 1–3; `gauntlet_holdout.json` uses map seeds 4–5 and different game seeds. Size the train run so it finishes in about 10 minutes on 8 cores (subsample cells with a fixed seed rather than dropping an axis), the holdout run about the same.
- Scoreboard (write a small script `sim/gauntlet.py` that runs a spec and prints it): DNQ count for `ours`; mean and 10th percentile of `ours / best rival` (cap each ratio at 2); mean relative worth; win rate; the same split by field, by ticks, by teams, by mode and by family; and the 15 worst matches with their cell and seed.

Later cycles may add attackers to the `hostile` field through `attackers.json`. They may not remove cells, change seeds or edit rival policies to make them weaker. If you find a bug in a rival or in the engine, fix it, say so in the notebook and re-run the baseline.

## One cycle

1. Run the train gauntlet for the current `ours` (skip if the notebook has numbers for exactly this version).
2. Take the worst cells and worst matches. Replay a few with `trace=True` and find out **why** we lost money against the best rival there: paid too much in the auction, bought the wrong outpost, idle ticks without stock, cancellation penalties, expired queued contracts, shelf overflow, wrong price, rating lost, cash stuck at the end, bad last ticks. Count each cause in credits.
3. Pick the cause that costs most across the gauntlet. Change the rule (not just a number where the rule is wrong). Keep rules simple: clear if-rules a person can read; decision time must stay under 2 ms.
4. Re-run the train gauntlet with the same seeds (paired). Keep the change only if: DNQ stays 0, the mean ratio rises, the 10th percentile does not fall by more than 0.01, and no field's mean falls by more than 0.02. Otherwise revert. Every third kept change, run the holdout too; a change that helps train and hurts holdout is reverted.
5. Append to `docs/reviews/lab-notebook.md`: the cause with its cost, the rule change in one or two sentences, train numbers before and after, kept or reverted. Keep the current scoreboard at the top of the notebook (replace it each time).
6. Repeat from step 2. Stop after about 75 minutes of work or 5 experiments, whichever comes first. Before stopping: make sure `sim/policies/ours.py` is the best kept version, save it as the next `ours_v<N>`, run `python3 -m unittest sim.test_ours` (update the tests where a rule changed deliberately), update the notebook scoreboard.

## Leads from the strategist (test them, do not assume them)

- v0 cancelled many missed supply legs (605 cancellations in 24 short mixed matches), each costing 20% of the prepayment. Compare: paying list+1…+3 where the cheap drill is contested, smaller chunks, waiting one more activation pass when capacity is about to free up, going straight to a drill with spare capacity.
- v0 is weakest in 50-tick rounds (median 0.85 of the best rival) and has a weak tail (0.26–0.41 of the best in its worst matches). Short rounds reward a cheap outpost, stock on the shelf at tick 2 and no wasted prepayment.
- In blind-only fields `blind_astra` fails to qualify in 20% of matches: outposts run out. Check what our own qualification insurance costs and whether buying earlier is cheaper than buying late.
- Refund rule: a line ending at T+1 delivers the same as one ending at T and keeps two refundable ticks; cancelling a line at e−1 after its delivery costs 3.4 prepaid ticks for 3 deliveries (D=5) instead of 5 for 4, but only pays when the replacement is already active on spare capacity.
- One outpost against two: measure the second outpost's real incremental net worth by round length and by the number of free outposts per team.
- Price: start from (R + unit cost) / 2; measure offsets, the value of rating in long rounds (customers are split by rating, so a rating gained early pays every later tick) and when to stop investing in rating before the end.
- Rating attacks and dumpers: measure what shielding costs against simply continuing to sell.
- The bot must survive wrong assumptions about hidden settings: it should correct them from what it observes (sales against price, the duration error, a refund).

## Rules for you

- Run tournaments with all 8 cores (`--workers 8`); nothing else heavy runs at the same time. Do not start game servers. Do not commit. Do not edit `docs/STRATEGY.md` or `docs/API-AND-DATA.md`.
- Our policy sees only what a player sees through the API. No reading the map files, the engine state or rival objects.
- No credentials in any file. Legitimate play only.
- Final message: the scoreboard before and after this cycle, what was kept, and the single most valuable next experiment.
