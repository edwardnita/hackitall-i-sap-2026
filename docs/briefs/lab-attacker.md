# Brief: beat our bot (attacker, one lab cycle)

You are one cycle of a long-running lab loop for the HackItAll SAP 2026 game **The Spice Rush**. Each cycle starts with no memory: what earlier cycles did is in `docs/reviews/lab-notebook.md` and in the code. Read first:

1. `docs/reviews/lab-notebook.md` — current scoreboard, what was tried.
2. `docs/reviews/SYNTHESIS.md` (rules checked in the Java source), `docs/reviews/RIVALS.md`, `docs/reviews/engine-report.md` (section "Writing a policy").
3. If it exists: `docs/reviews/atlas-report.md` (which strategies win in which fields, and what beats our chosen one).
4. `sim/policies/ours.py` — the bot you must beat. `sim/tournament.py`, `sim/gauntlet.py`, `sim/experiments/gauntlet_train.json`.

The organisers' kit (read-only, the truth about every rule): `/home/eduard/Desktop/ai_server/SpiceRush`.

## Your role

You play the strongest rival team at the contest: about 20 teams, 3 rounds, net worth summed, a team without an outpost in a round ranks below all clean teams. You have a simulator as good as ours and you have read our bot's code. Legitimate play only: the normal player endpoints, your own money, your own outposts.

Do two things each cycle.

**1. A better generalist.** Keep and improve `sim/policies/rival_best.py`: the bot you would enter yourself to win the contest, designed your own way (do not copy `ours.py`; a different design is worth more to us than a similar one). Measure it on the same gauntlet fields as ours by running it as the challenger. If it beats `ours` on the scoreboard, say exactly which rules make the difference and how many credits each is worth.

**2. Exploits against ours.** Read `ours.py` for behaviour a rival can predict and use, then write each exploit as its own policy `sim/policies/anti_<name>.py`. Look at least at:
- the auction: predict our cap and timing and outbid by one, bait us into overpaying for a second outpost, take the outposts we need for qualification, use parallel-mode fallback against our exposure rule;
- supply: take the drill capacity we plan for one tick earlier or one credit higher, make our orders miss activation so we pay cancellation penalties, hold capacity when our lines renew;
- price and rating: prices that trigger our dump response or our shield when it is not worth it, undercutting exactly when we invest in rating, moves around our end-of-round rule;
- inference: feed our estimators (hidden price inversion, demand fit, horizon probe) observations that make them wrong;
- several rivals doing the same thing at once (three copies of one exploit in a field).

For every exploit measure, on paired seeds with and without it: what `ours` loses, what the attacker itself loses or gains against playing `rival_best`, and whether a third party benefits. An exploit that ruins the attacker still counts (a team out of the race may try it), but say so.

## Known for Sunday (from the organisers, 4 Dec)

- 20 teams, one bot per team. About 38 outposts on the map, at most 2 per team. So 40 slots for 38 outposts: nearly every outpost will be sold, and if 19 teams take two each, the last team gets none.
- **About 500 ticks per round** (a round should last about 20 minutes; a playing tick will probably stay 2 seconds). Treat 400–600 as possible. With the kit's 10% rule the longest contract is then about 50 ticks.
- **The auction is sequential: one outpost at a time, a few seconds each**, 2–3 minutes in total (so about 3–5 seconds per outpost; with the 500 ms bid cooldown that is 6–10 bid attempts per outpost at most).
- **Three independent rounds on three different maps.** Every round starts again with a lobby, 100,000 credits, a new auction and new contracts. Only the team key stays. The net worth of the three rounds is added up.
- The server is reached over the internet: one URL and one key per team. Expect real network delay (measure it on Sunday before the first round).
- Still unknown: what a player can see about rivals (read the visibility flags from the API at run time), the hidden economy settings, the maps.

Weigh your work towards this shape (the gauntlet's `sunday` family).

## Deliverables

- Policies registered in `sim/policies/__init__.py`. Add the exploits that hurt `ours` by more than 3% of its net worth in some field, and `rival_best`, to `sim/experiments/attackers.json` (a JSON list of policy names with optional params) so the defender's `hostile` field includes them. Keep the list under 12 entries: replace weaker exploits with stronger ones.
- Append to `docs/reviews/lab-notebook.md` under a heading "Attacker, cycle N": a table of exploits (rule in one sentence, loss to ours, cost to attacker), `rival_best` against `ours` on the scoreboard, and the weaknesses of `ours` ranked by credits, each with the fix you would make as the defender.

## Rules for you

- Do not edit `sim/policies/ours.py`, the engine, the gauntlet seeds or cells. If you find an engine bug, write it in the notebook with a minimal reproduction instead of fixing it silently.
- Policies see only what a player sees through the API.
- Run tournaments with all 8 cores; nothing else heavy runs at the same time. Do not start game servers. Do not commit. No credentials in any file.
- Stop after about 60 minutes of work. Final message: the three weaknesses of `ours` that cost it most, with numbers.
