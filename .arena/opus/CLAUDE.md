# HackItAll SAP 2026 — The Spice Rush bot

## Event
- Fri 2026-12-04: one local match start to finish. Weekend: measure ideas, improve. Sun 2026-12-06: production, 3 scored rounds, cumulative score.
- Final = 0.70 x contest placement points + 0.30 x pitch points; top 7 houses pitch on stage (100, 90 … 40).
- Metrics to measure every change by: supply, sales, reputation, net worth.
- Levers: outpost auctions, prepaid contracts, shared capacity (pay for priority), price + reputation, limited storage. Rivals change the value of every decision.

## Approach (owner's call)
- Map every possibility first: exact formulas, edge cases, loopholes in the rules/engine.
- Then a fast, explicit rule-based policy (decision tables / if-chains), not heavy AI. Thresholds tuned by many local matches.
- Every change is measured against the previous best on the same seeds; keep only clear wins. Results feed the pitch.

## Runtime
- Bot runs on the FLIK server (`./run.sh`); Windows fallback `run.bat`. Secrets only in `.env`.
- `config/strategy.toml` is reread every tick: tune live between rounds.
