# Brief: hunt for the unusual (mechanics and strategies nobody else will run)

HackItAll SAP 2026, game **The Spice Rush**. About 20 teams, most of them building their bot with an AI model, so most bots will look alike: value the outposts, bid, fill the shelf from the cheapest supplier, price near the middle. We want what they will not find. Read first: `docs/reviews/SYNTHESIS.md` (rules checked in the source, twelve known edges: do not repeat them, go beyond them), `docs/reviews/RIVALS.md`, `docs/reviews/lab-notebook.md`, `docs/briefs/lab-defender.md` (section "Known for Sunday"), and, if they exist, `docs/reviews/api-dissection.md` (what a player can see or infer about rivals) and `docs/reviews/duel-report.md`. The organisers' kit is the truth (read-only): `/home/eduard/Desktop/ai_server/SpiceRush` — the server source in `game-server/src/main/java/com/hackathon/retail/`, its tests, its `docs/` (the rulebook says in several different places what is public and what is private: collect all of them), the Go reference bot, the web clients.

## Do

1. **Read the server like an adversary reads a contract.** Go through the simulation engine, the auction, contracts, pricing, rating, scoring and the scheduler line by line and write down every place where the outcome depends on something a normal bot ignores: rounding and remainders, order of processing (teams, stores, contracts, zones), what happens at exactly zero or exactly the limit, the first and the last tick, phase changes, what is checked when (at request time or at tick time), integer steps, caps, ties, empty or unowned outposts, a team with no cash, a supplier with no capacity, a zone with one seller, values that are computed from last tick's state, things that persist longer than expected, and anything a player can change at no cost.
2. **Turn each into a play.** For every finding: the idea in one sentence, what exactly the bot does, what it needs to observe, why a typical AI-built bot will not do it, and what it could cost if a rival does it to us. Look in particular for:
   - ways to earn that do not depend on winning the contested outposts and suppliers (the leftovers of a 38-outpost auction, unowned outposts, zones the others undervalue, timing of cash);
   - ways in which the three-round sum and the classification rule (a round without an outpost ranks below everyone clean) change what is worth doing;
   - plays on the 3–5 second auction lots with a 500 ms bid cooldown and real network delay;
   - plays that use information the others will not read (the stream, visibility flags, supplier capacity changes, ratings, the leaderboard) to act one tick before them;
   - combinations of two outposts that are worth more together than apart (shared zones, shared suppliers, one feeding the rating or the cash of the other);
   - plays for the first 20 ticks and the last 20 ticks of a 500-tick round;
   - plays that only work when several rivals follow the same logic (crowded targets, synchronised renewals, identical prices).
3. **Measure the ten most promising in the simulator** (`sim/`, sunday shape: 20 teams, 38 outposts, 500 ticks, SEQUENTIAL lots of 3–5 seconds; fields `mixed`, `blind` and `mirror` from the gauntlet; paired seeds, with and without the play). First check in the engine replica that the mechanic behaves as in the Java source; where the replica does not model it, say so and add it to the replica only if you can show the same result as the Java code for a concrete example. Report credits gained per round and the effect on the worst matches.
4. Write each measured play that gains as its own small policy or as an option of an existing one (`sim/policies/edge_<name>.py`, registered), so later jobs can use it as a switch and as a rival.

## Limits

Only what the rules allow a team to do with its own key, money and outposts, on the normal player endpoints. Not for use: anything that needs another identity or an admin or spectator role, flooding, attacking availability, or reading what the server did not mean a player to read. If you find such a weakness, put it in a short section "To tell the organisers" and do not build on it. No credentials in any file.

## Deliverable

`docs/reviews/edge-hunt.md`: the full list of findings (source file and line for each), the plays ranked by measured credits per round, the ones that could not be measured and why, the plays rivals could use against us with a counter for each, and the five you would put into our bot first. Append a ten-line entry "Edge hunt" to `docs/reviews/lab-notebook.md`.

## Rules for you

- About 90 minutes. All 8 cores for runs; nothing else heavy at the same time. No game servers. Do not commit. Do not edit `sim/policies/ours.py`, the gauntlet specs, `docs/STRATEGY.md` or `docs/API-AND-DATA.md`.
- Final message: the five plays, with numbers.
