# Brief: merge the independent reviews

Three models reviewed our strategy for the HackItAll SAP 2026 game **The Spice Rush** independently. Each wrote two files in `docs/reviews/`: `opus-blind.md`, `opus-review.md`, `astra-blind.md`, `astra-review.md`, `sol-blind.md`, `sol-review.md`. The `*-blind.md` files are the strategy each model would give a rival team that has only the organisers' kit; the `*-review.md` files criticise our `docs/STRATEGY.md` and `docs/API-AND-DATA.md`.

The organisers' kit (read-only, the truth about every rule) is at `/home/eduard/Desktop/ai_server/SpiceRush`, server source in `game-server/src/main/java/com/hackathon/retail/`.

Write exactly two files and change nothing else. Do not start servers. Do not commit.

## 1. `docs/reviews/SYNTHESIS.md` (for the strategist: short, ranked, decisive)

1. **Corrections to our documents**: every claim a reviewer called wrong. Check each one yourself in the Java source and mark it `confirmed wrong`, `reviewer is wrong` or `depends on settings`, with file and line. One line each, the correct rule stated exactly.
2. **New edges**: every rule, loophole or trick the reviewers found that our documents do not use. Merge duplicates, note which reviewers found it, check it in the source, and rank by expected value in net worth per round (give your rough estimate and the assumption behind it). Legitimate play only.
3. **Being first**: one merged, exact description of every timing and rate-limit rule, and the recommended way to be first for contracts and bids.
4. **Disagreements** between reviewers, and which side the source supports.
5. **Experiments**: one merged, ranked list of simulations to run, each with the parameter to sweep and the decision it settles.

## 2. `docs/reviews/RIVALS.md` (the predicted field)

From the three `*-blind.md` files, write implementable specifications of the bots we expect to meet:

1. One section per blind strategy (`blind_opus`, `blind_astra`, `blind_sol`): auction rule, contract rule, pricing rule, end-of-round rule, each as formulas with the numbers the author gave. Where an author left a number open, pick the most natural default and say so.
2. A table of where the three agree (this is what most AI-built bots will do) and where they differ.
3. Every hostile or unusual strategy the three listed, merged, each as an implementable rule with its cost to the attacker.
4. The typical mistakes the three expect from AI-built bots, merged, each turned into a concrete weak bot we can test against.
