# Brief: first version of our bot as a simulator policy

We compete in the HackItAll SAP 2026 hackathon (game: **The Spice Rush**, about 20 teams, autonomous bots, ranked by net worth summed over 3 rounds; a team that wins no outpost in a round ranks below every team that did). We have an exact offline copy of the game engine in `sim/` (`sim/engine.py`, `sim/run_match.py` with the `Policy` interface; read them, and `docs/reviews/engine-report.md` if it exists).

Write our bot's decision logic as a policy: `sim/policies/ours.py` (class `Ours`, constructor takes a `params` dict; every threshold is a named parameter with a default in one `DEFAULTS` dict at the top). The same file will later drive the live bot, so it must be a pure function of what the API gives a player (the `view`) plus its own memory, fast (well under 1 ms per decision), and written as plain explicit rules (if-chains and closed formulas, no search, no learning).

## What it must implement

Read `docs/STRATEGY.md` (the rules map and the strategy, including the sections on speed, the server clock and hostile rivals), `docs/API-AND-DATA.md`, and the three reviews `docs/reviews/opus-review.md`, `astra-review.md`, `sol-review.md` (they correct some of our claims and add edges; where they contradict STRATEGY.md, check the Java source in `/home/eduard/Desktop/ai_server/SpiceRush/game-server/src/main/java/com/hackathon/retail/` and follow the source). Then implement, with nothing hardcoded to one map:

1. **Model of the world from public data**: zones, which outposts share a zone, populations when known, each outpost's rating and owner, every team's cash and revenue, supplier prices and free capacity, the reservation price R, round length and maximum contract duration, own stock/sales/contracts. Infer what is hidden (zone average price, rival prices, demand parameters) with the formulas in our notes, with safe fallbacks when an inference is not possible.
2. **Auction**: value each outpost by expected profit over the round (population share it can win, shelf size, competition already in its zones, drill capacity left per outpost), bid to win at least one outpost with certainty (never end a round without one), a second only when its value beats its price; never bid round numbers; keep the working capital the first contracts need; handle both SEQUENTIAL and ZONE_PARALLEL; respect the bid cooldown; react to rivals' remaining cash (public) to know what they can still bid.
3. **Opening**: shield price until stock is on the shelf; first contracts sized to expected sales, split into chunks so partial capacity is still taken; offer above list price exactly when that buys priority worth more than it costs; never get stuck in a queue (cancel or avoid).
4. **Every tick**: price from the round-length-dependent rule (rating building early, profit harvest late, break-even vs the zone average, fulfilment kept at the level the rating formula rewards), stock kept in line with expected sales and shelf space, renewals placed so deliveries never have a gap (the capacity of an expiring contract frees one tick late), detection of and reaction to a price dumper (shield or follow, whichever loses less) and to a capacity hoarder.
5. **End of round**: the final-tick rules (contracts that outlive the end keep refund value, leftover stock is valued at the cheapest list price, the harvest price for the last ticks).

Every rule gets a one-line comment giving the formula it comes from. Parameters that you cannot settle by reasoning stay as parameters with your best default; list them, with the range worth sweeping, in your report.

## Check it

Write `sim/test_ours.py`: play `Ours` against `ExamplePolicy` copies and against any policies that exist in `sim/policies/` at that time (another job is writing rival bots and `sim/tournament.py` in parallel; do not wait for it and do not edit its files) on the kit's default map and on a few maps from `sim/maps/` for 4, 8 and 20 teams, round lengths 50, 300 and 1,800, both auction modes. The bot must never crash, never end without an outpost when one was affordable, never give stock away at price 0, never leave a contract stuck in a queue, and must beat `ExamplePolicy` clearly. Report results as a small table.

Write `docs/reviews/ours-v0-report.md`: the rule list as implemented, the parameters and sweep ranges, the test table, known weaknesses, and every place where you had to choose between STRATEGY.md and a reviewer.

## Rules for this job

- Standard library only. Only write `sim/policies/ours.py`, `sim/test_ours.py` and your report (create `sim/policies/` if missing, but do not create or edit `sim/policies/__init__.py`).
- Do not start the game server. Do not commit. Never write keys or secrets anywhere.
