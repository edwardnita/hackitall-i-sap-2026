# Brief: independent strategy review

You are an independent reviewer for a team in the HackItAll SAP 2026 hackathon. The game is **The Spice Rush**: about 20 teams each run an autonomous bot against one game server (bid for outposts in an auction, sign prepaid supplier contracts, set prices; ranked by net worth summed over 3 rounds on Sunday). Every team probably builds its bot with a strong AI model, so the strategies will be similar and well optimised. Our goal is to predict that field and beat it.

- Organisers' kit (read-only): `/home/eduard/Desktop/ai_server/SpiceRush` — `README.md`, `docs/GAME_MANUAL.md`, `docs/slides-competitors.html`, the reference bot in `playbot/`, and the full server source in `game-server/src/main/java/com/hackathon/retail/` (the truth about every rule).
- Our repo (current folder): `/home/eduard/Desktop/ai_server/hackitall-i-sap-2026`.
- Your label is given at the end of this brief as `LABEL`. You write exactly two files: `docs/reviews/LABEL-blind.md` and `docs/reviews/LABEL-review.md`. Change nothing else. Do not start servers or long processes; this is a reading and thinking task (small throwaway calculations are fine).

## Part 1 — blind (do this before opening anything in our `docs/` folder)

Act as the AI assistant of a rival team that has only the kit and one day. Read the kit, then write `docs/reviews/LABEL-blind.md`:

1. The strategy and bot you would hand that team, concrete enough to implement as a simulated rival: auction policy (which outposts, how much, when in the round, as formulas with numbers), contract policy (which supplier, quantity, offered price, duration, renewals, cancels), pricing policy (formula), the per-tick loop, timing and rate-limit handling, end-of-round behaviour.
2. Short pseudo-code for it.
3. Three unusual or hostile strategies (inside the game's rules) a creative team might try, each with how it works and what it costs them.
4. What you think the typical AI-built bot will get wrong.

## Part 2 — review of our work

Now read `docs/STRATEGY.md` and `docs/API-AND-DATA.md` in our repo, then write `docs/reviews/LABEL-review.md`:

1. **Wrong or unproven claims**: check our rules and formulas against the Java source; list each error with the file and line that contradicts it.
2. **Missed rules, edge cases and loopholes**: anything in the source that our documents do not use (rounding, ordering, limits, settings, public data, timing). Only legitimate play: nothing that attacks the server, bypasses authentication, or floods it.
3. **Being first**: the exact rate-limit rules and the earliest moment each kind of request is accepted (first contract of a round, first bid of an auction round, last accepted bid before a deadline), and how to arrive first without being throttled.
4. **Beating the field**: how our bot should play against 19 bots built like your Part 1 answer, and against the hostile strategies. Be specific: formulas, thresholds, what to observe and how to react.
5. **Beating us**: the strategy that would beat ours, and how we defend.
6. **Experiments**: a ranked list of simulations to run (maps, round lengths, team counts, rival mixes, parameters to sweep) that would settle the open choices.

Keep both files dense: numbers, formulas and decisions, no filler. Mark anything you did not verify in the source as unverified.
