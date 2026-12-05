# Prompt for a teammate's bot (paste into your AI)

Build a bot for "The Spice Rush" in our repo github.com/edwardnita/hackitall-i-sap-2026.

Deliver ONE file: `sim/policies/team_<yourname>.py`. Start it with a 3–5 line docstring saying the strategy.

Interface (read `docs/briefs/team-api.md` and copy the shape of `sim/policies/reference.py`):
- `class Policy` with `__init__(self, ticks=500)`, `reset(view)`, `on_auction(view)` → int bid or None,
  `on_tick(view)` → list of actions (or a generator).
- Optional: `on_bid_result`, `on_response`, `timers`, `shield_at_award` + `on_award`, `tick_zero`.
- It must play BOTH the outpost auction and the trading phase.

Hard rules (the file is rejected automatically otherwise):
- Imports only: math, random, collections, itertools, functools, dataclasses, typing, heapq, bisect,
  statistics, operator, enum, copy, json, re, time, abc, decimal, fractions, numbers, string, array,
  __future__. From `.common` only SKU, order, quote, rounded.
- Never use: os, sys, open, eval, exec, compile, __import__, globals, locals, vars, input, subprocess,
  socket, importlib, builtins, exit, quit. No files, network, threads or AI calls.
- No work at import time. Each callback a few milliseconds.
- Don't assume the round length (it is not announced) or that rival prices/stock are visible.

Self-test before sending (both must finish with no errors):
    python3 tools/team_match.py team_<yourname> --rivals mixed --map varied --matches 8
    python3 tools/team_match.py team_<yourname> --rivals house --map varied --matches 8

Send: push only that file to `main` (or send the file to Eduard), with the two self-test summaries.
It then enters the shared test pool automatically against Proven 2.
