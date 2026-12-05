# Brief: the live bot (Sunday 6 Dec, The Spice Rush)

You build the bot that plays the real contest on Sunday. The owner approved the strategy
(`docs/reviews/strategy-draft.md`): **Proven 2**, i.e. the unchanged `Ours` policy in
`sim/policies/ours.py` with the genes in `sim/field/plan.json` → `challengers.proven_2`.
Your job is the part between that policy and the real server: fast, robust, no data loss.
Deadline: working and tested by 13:00 today; the code is frozen at 22:00; nobody edits code on Sunday.

Read first: `docs/API-AND-DATA.md` (every endpoint, error, rate limit and surprise),
`docs/briefs/team-api.md` (the bot interface), `sim/run_match.py`
(`view()`, `policy_action()`, `apply_actions()`, how auctions are polled, award pricing via
`shield_at_award`/`on_award`, how `on_bid_result`/`on_response` are called), `sim/engine.py` (payload
shapes the server sends), `tools/localkit.py` and `tools/probe_timing.py` (how to run and talk to the
organisers' kit server locally), `docs/reviews/strategy-draft.md` rules 14–15, and the kit's
`/home/eduard/Desktop/ai_server/SpiceRush` (read-only; its docs/GAME_MANUAL.md and the server source
are the truth when our docs disagree).

## What to build (replace the placeholder `bot/` package)

1. **Adapter.** Poll the real API and build a view with exactly the keys and shapes `view()` in
   `sim/run_match.py` gives the policy (`me`, `stores`, `storeDetails`, `market`, `contracts`,
   `auction`, `auctions`, `leaderboard`, `suppliers`, `zone-stats`, `map`, `phase`, `tick`, `nowMs`,
   …). Call the policy exactly as the simulator does (`reset`, `on_auction`, `on_bid_result`,
   `on_tick`, `on_award`, `on_response`, generator actions that receive the real HTTP status). Map
   actions with the same `policy_action()` and send them over HTTP. The policy file must not change.
2. **Pluggable strategy.** `config/bot.toml` (or similar, stdlib `tomllib`) names the policy
   (`module:Class`) and its genes source (default: `sim/field/plan.json` challenger `proven_2`), so
   another challenger can be swapped in by editing one line. Remove the old placeholder settings.
3. **Timing.** Estimate the server clock offset and round-trip delay continuously (Date header or
   response timestamps, median of recent samples). `nowMs` = server time. Bids land where the
   simulator's bid offsets put them, corrected by the measured one-way delay and the cooldown /
   429 `retryAfterMs`. Measure the tick interval and auction round length live; never assume the
   engine defaults. The round length in ticks is not announced: use the policy's default as the
   simulator's `--unannounced` mode does, unless the server exposes it.
4. **Robustness (the owner's rule: runs never block, restart if they break, lose no data).**
   - All HTTP with short timeouts and bounded retries; one slow call never stalls the loop.
   - An exception in a callback or a bad payload is logged and the tick continues; the process
     never dies from a single frame.
   - Persist policy state and our own state atomically (write temp + rename) every tick; on
     restart, resume mid-round from the saved state and the live server state (it must also
     work if the saved state is missing or stale).
   - Supervisor: `run.bat` / `run.sh` restart the bot when it exits, with a short back-off.
     Single-instance lock so two copies never play the same key.
   - SSE `/stream` only if it clearly helps; never send `Accept: text/event-stream`; a 500 on
     `/stream` means the reconnect limit (wait ≥60 s). Respect the failed-auth limit (30/min/IP):
     stop and log loudly on 401/403 instead of hammering.
5. **Three rounds in one process.** The bot must play lobby → auction → playing → end, then the
   next game, three times without a restart or a human. Between rounds it carries over
   measurements only (`logs/round-memory.json`: network delay, tick interval, round length,
   outpost clearing prices) and uses them to calibrate the next first auction. Add the safety net
   from rule 15 behind a config flag, **off by default**: after a round with fewer than 2
   outposts, bid harder for the second outpost (the policy already has the genes for it; prefer
   adjusting gene inputs over editing the policy).
6. **Logging.** Every request/response and every view frame to `logs/live-<timestamp>.jsonl`
   (rotating, flushed), with the API key and admin secret redacted. A one-line console status per
   tick: phase, tick, balance, outposts, last error. Credentials come from the environment or
   `.env` (git-ignored); never print, log or commit them. Use placeholders such as
   `<TEAM_API_KEY>` in docs.
7. **Windows.** Python stdlib only, works on Windows 11 with `uv` (as `run.bat` does today) and
   on macOS/Linux. `python -m bot.main --check` validates config and connectivity without playing.

## Tests (all must pass; write `docs/reviews/live-bot-report.md` with the results)

- **View parity:** for frames captured from the kit server, the adapter's view and the
  simulator's view for the same state have the same keys and types; the policy makes the same
  decisions on both (record any difference and fix it in the adapter).
- **End to end on the kit server** (`tools/localkit.py`; demo keys come from the kit README at run
  time and are never written into our repo): our bot plus several kit/simple bots, full lobby →
  auction → playing → end, three games in a row. It must win outposts and finish with a sane
  net worth.
- **Network faults:** a small proxy `tools/netem_proxy.py` between bot and server adding
  50–500 ms latency with jitter, dropped connections and timeouts. The bot keeps playing and
  still gets outposts.
- **Kill and restart:** kill the bot mid-auction and mid-playing; the supervisor restarts it and it
  resumes without double bids or lost contracts. Also restart the kit server mid-game.
- **Tick and round variation:** different `tickIntervalMs` and auction round lengths.
- Unit tests next to the existing ones, runnable with `python3 -m unittest`.

## Constraints

- Do not change `sim/policies/ours.py`, `sim/engine.py` or the field study; the studies
  `spice-field`, `spice-copy-rounds` and the helpers are running: use `nice`, at most 2 cores, and
  only your own ports and temp dirs. Stop every server/proxy you start.
- No AI at run time, no hardcoded map/team data, no third-party packages.
- Don't read or touch Fable's or Astra's files (`sim/policies/second_opinion.py`,
  `docs/reviews/astra-*`, anything not yours that is uncommitted).
- Commit in small steps and push to `main` (`git pull --rebase` first; stage only your files).
  Add a bullet to `docs/changes/2026-12-04-strategy_lab.md` when done.
- Finish with a short summary in your last message: what works, what was tested, what is still risky.
