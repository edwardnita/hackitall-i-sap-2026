# Brief: correct our two rule documents

`docs/reviews/SYNTHESIS.md` section 1 lists every claim in `docs/STRATEGY.md` (S + line number) and `docs/API-AND-DATA.md` (A + line number) that three reviewers challenged, each checked against the Java source of the organisers' kit (`/home/eduard/Desktop/ai_server/SpiceRush`, read-only).

Apply those corrections. Edit only `docs/STRATEGY.md` and `docs/API-AND-DATA.md`. Do not start servers, do not commit, do not touch `sim/`, `tools/` or `data/`.

## Rules

1. For every row marked `confirmed wrong` or `depends on settings`: replace the wrong statement with the exact rule from the row. Re-check the cited Java lines yourself before writing; if the source disagrees with the row, follow the source and list the case in your final message.
2. Rows marked `reviewer is wrong`: leave our text, unless the row adds a useful precision.
3. Line numbers in SYNTHESIS refer to the files as they were about an hour ago; `docs/STRATEGY.md` has since gained two measured subsections under "Speed" ("The clock of the server" and "Request limits"). Find each claim by its content, not by its number.
4. Keep the measured numbers in those two subsections (they come from live runs with `tools/probe_timing.py`), but reconcile wording with SYNTHESIS section 3 where the source is more exact (for example: a refused write still spends a token of the general 1,000/s request budget; the first round id comes from the OPEN event or a stream-connect snapshot, not from `/game/state`; a contract POST during AUCTION is rejected and counts against the write budget; no client can guarantee tick 0, we measured that sending in the window works).
5. Keep each document's structure, headings and plain style: short sentences, exact numbers, formulas as written in the engine. No new top-level sections except one in STRATEGY.md, placed right after the rules map and before the strategy part: **"Rules the reviews added"**, holding the items of SYNTHESIS section 2 that are facts about the engine (refund formula with its +1 tick, value of contracts alive at the end, stock valued at the cheapest supplier list price, queued contract reaching its end tick loses everything, largest-remainder split across zones, Java half-up rounding, DNS below DNQ, used capacity vs queued quantity, limits of 256 live and 5,000 stored contracts). One line each, with the Java file and lines.
6. Do not rewrite the strategy decisions themselves (auction caps, price rule, opening, renewal). Where a decision rests on a claim that is now wrong, keep the decision text and append `(to revisit: <the corrected fact>)`. The strategist decides after the tournaments.
7. `tools/zone_sim.py` results quoted in STRATEGY.md: mark the table as directional only, superseded by `sim/` (exact engine replica).
8. Never put small labels above headings. Never write keys, secrets or tokens into the documents; use `<TEAM_API_KEY>` and `<ADMIN_SECRET>`.

## Final message

A list: each SYNTHESIS row → what you changed (file and heading), plus any row where the source disagreed with SYNTHESIS.
