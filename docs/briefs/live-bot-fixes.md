# Brief: fix the live bot review findings

The live bot (`bot/`, built from `docs/briefs/live-bot.md`, report `docs/reviews/live-bot-report.md`) was
reviewed in `docs/reviews/live-bot-review.md`. Verdict: not ready. Fix every finding, in this order,
verifying each against the code and the kit server source (`/home/eduard/Desktop/ai_server/SpiceRush`,
read-only) before changing it; if a finding is wrong, say why in the report instead of changing code.

1. A 403 (or any non-auth error, including the optional `/admin/supplier-links`) must never stop the bot.
   Only 401 / `X-Limit-Budget: failed_authentication` count as auth failures: wait ~20 s, retry, stop
   only after ~5 in a row (stay far under 30 failed auths/min/IP).
2. Stale `logs/live-state.json` / games count must never make the bot skip games: tie the games count to
   the live game identity and checkpoint age. A fresh start on contest day must always play.
4. Resend a bid once on a reused-connection failure (`RemoteDisconnected`, reset); dedicated pre-warmed
   connection + own executor/semaphore for POSTs; distinguish "never sent" from "sent, no reply";
   call `on_bid_result` for dropped bids so the policy's exposure stays right (finding 9).
5. SSE: reconnect immediately after a clean EOF, back off only after repeated failures; on 500 retry
   within ~3 s (12 reconnects/min limit); REST-only fallback that keeps trading and bidding while SSE is down.
3. Bid lead must include measured local work; write only a tiny journal entry before a bid POST and the
   full snapshot after; move trace/checkpoint writes off the critical path; checkpoint once per batch.
6. Checkpoint `os.replace` retries on Windows `PermissionError`, then log and continue; catch broad
   exceptions around `step()` (not auth) so one bad frame never restarts the process.
7. Clock offset: prefer the safe bound (never bid late), warm the clock during the lobby, extra margin on Windows.
8. Windows console: `PYTHONUTF8=1` / `errors="replace"`, status printing can never block or raise.
10. Send independent actions of one plan concurrently.
11. Include the game identity in the map/details cache key.
12. `run.bat`: if `uv` is missing, fall back to `py -3` / `python` (3.11+ check); no network needed when Python exists.
- Fix the stale unit test that looks up `ours_v2` in `sim/field/plan.json` (the plan now only has
  `proven_2` and `fable_frozen`; the test must not depend on the current plan's challenger list).

Then rerun the full test set from the live-bot report: unit tests, view parity, three kit games in one
process, the network-fault proxy (50–500 ms jitter, drops, timeouts), kill/restart mid-auction and mid-trading,
kit server restart, tick and round-length variation. Add tests for findings 1, 2, 4, 5. Update
`docs/reviews/live-bot-report.md` (short, results first) and add a bullet to `docs/changes/2026-12-04-strategy_lab.md`.

Constraints: do not change `sim/policies/ours.py`, `sim/engine.py`, `sim/field/plan.json` or the running
studies; `nice`, at most 2 cores, own ports and temp dirs, stop everything you start. Never print, log or
commit API keys, the admin secret or the kit's demo keys. Commit in small steps, `git pull --rebase`,
stage only your files, push to `main`. Deadline: 15:00. Finish with a short summary: fixed, tested, still risky.
