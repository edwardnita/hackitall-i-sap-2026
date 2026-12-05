# Live bot review (Claude, 5 Dec)

Read-only review of the adapter in `bot/` after `9b79c67`.

**Findings, most severe first.** I traced the code, read the kit server source and ran `python3 -m unittest bot.test_live`. I started no servers. 16 of the 17 tests pass. The one error is `test_fixed_challenger_can_be_selected_by_changing_only_the_genes_line`: it looks up the `ours_v2` challenger, which is no longer in `sim/field/plan.json`. That is a stale test, not a bot bug. `config/bot.toml` loads fine with dummy credentials.

1. **A single 401 or 403 stops the bot for good.** (`bot/client.py:97-100`, `bot/supervisor.py:25`, `bot/main.py:54`) PLAUSIBLE, high impact.
   - `auth()` sets `auth_failed` on any 401 or 403, `main` exits with 3, and the supervisor never restarts on 3.
   - The kit returns 403 in cases that are not bad credentials:
     - `NOT_PARTICIPANT` on `/auction/bid`, a contract, or pricing when the team is not in that game's roster (`AuctionBidFilter.java:62`, `GameScopeService.java:94`).
     - `TEAM_CLASSIFIED`.
     - `GET /admin/supplier-links` throws `SecurityException`, which maps to 403, when the viewer cannot see supplier links (`SupplierLinksController.java:50`).
   - The bot fetches `/admin/supplier-links` whenever `/game/state` says `supplierAssociationsVisible`. `/game/state` and the links call read the active game separately, so a game change between them is a race. One 403 there at a game boundary ends the process, and games 2 and 3 are lost.
   - Fix:
     - Treat only 401 and `X-Limit-Budget: failed_authentication` as auth failures.
     - On 401, wait 20 s and retry, which is at most 3 failures a minute against the 30 a minute limit. Stop after about 5 in a row.
     - Treat 403 as an ordinary error: log it and carry on.
     - Never let a failure on the optional supplier-links call affect auth state.

2. **A leftover `logs/live-state.json` can make the bot exit immediately.** (`bot/runner.py:67-70`, `bot/runner.py:557`, `bot/runner.py:350`) CONFIRMED.
   - `self.games` is restored from the checkpoint whenever the config signature matches. The signature is URL, key, policy and genes.
   - `run()` loops `while self.games < 3`. If the same URL and key were used for a practice run on the contest host, the games count stays at 3 (or 1 or 2).
   - The bot then exits 0 without playing, and the supervisor treats 0 as done. A stale count of 1 or 2 means it plays only the remaining games.
   - Fix: ignore the saved count when the checkpoint is older than a few hours or when the live game identity differs. At minimum, delete `logs/live-state.json` and `logs/round-memory.json` before the contest and add that to the runbook.

3. **Work done before a bid is sent is not counted in the bid lead.** (`bot/runner.py:341-350`, `bot/runner.py:313-325`) CONFIRMED mechanism; the numbers are measured on Linux.
   - `lead` is `rtt/2 + 8` ms.
   - Before the POST, the bid path writes a checkpoint: it encodes the full policy state, runs `redact`, and does `fsync` on the file and the directory. That took about 14 ms here for a 27 KB state.
   - Before that, `observe()` JSON-dumps the whole frame, map included, onto the event loop.
   - Windows fsync under antivirus is typically slower.
   - The same checkpoint runs once per action in `resume_plan`. A tick with 20 actions spends about 300 ms on fsync alone, and then `is_current` drops whatever is left when the next tick arrives.
   - Fix:
     - Measure checkpoint and logging time and add it to `lead`.
     - Write a tiny journal entry (round, amount, status) before the POST, and write the full policy snapshot after the reply.
     - Move trace and checkpoint writes off the critical path.

4. **A bid on a stale keep-alive connection is lost and never resent.** (`bot/client.py:114-118`, `bot/client.py:160`) PLAUSIBLE, high impact.
   - Each executor thread keeps its own connection. The retry logic applies only to GET (`retry and method == "GET"`).
   - If the server has closed an idle connection (for example after about 20 s), `getresponse` raises `RemoteDisconnected` and the bid returns `Reply(None)`.
   - `bids[rid]` stays at status None with the same amount, so `bid()` skips that amount from then on.
   - A bid that lands on a thread idle for more than the server's keep-alive timeout is silently lost.
   - Fix:
     - Reconnect and resend once on connection reset or `RemoteDisconnected` when the connection was reused. A bid repeated with the same amount is harmless.
     - Use a dedicated, pre-warmed connection for bids.
   - Related: the same `Reply(None)` also covers "never sent" (finding 9), so the two cases cannot be told apart.

5. **The SSE stream is a single point of failure, and reconnects are slow.** (`bot/client.py:178-184`, `bot/client.py:195`, `bot/feed.py:153-155`) CONFIRMED.
   - While `feed.live` is false, `trade()` and `auction()` do nothing. With the stream down in PLAYING, `refresh()` never builds a frame because it requires a committed tick.
   - After a clean EOF the stream waits 1 s (`delay = 1`, then `stop_stream.wait`). The kit closes streams after `streamLifetimeMs` of 30 minutes, so a reconnect during an auction costs at least 1 s and can miss slots.
   - A 500 from `/stream` waits 60 s, which is a minute of no trading.
   - Fix: reconnect immediately after a clean EOF, and back off to 1-2 s only after repeated failures. For 500, retry within about 3 s, since the limit is 12 reconnects a minute. Consider a REST-only fallback that keeps trading while SSE is down.

6. **A checkpoint write failure on Windows crashes the whole process.** (`bot/state.py:97-111`, `bot/runner.py:557`) PLAUSIBLE.
   - `os.replace` onto `live-state.json` can raise `PermissionError` when antivirus or the indexer has the file open. Checkpoints are written many times a second.
   - `run()` catches only TypeError, KeyError, ValueError, AttributeError, IndexError and SystemExit. An OSError reaches `main`, which exits 1, and the supervisor restarts after 0.5 s plus the Python start-up time. A bid or tick is missed each time.
   - Fix: retry the replace 3-5 times with 10 ms sleeps. If it still fails, log it and carry on rather than raise. Also catch `Exception` (not `AuthRejected`) around `step()`, so a deterministic bug does not loop through restart and resume forever.

7. **The server clock is estimated only from `Date` headers, so the offset is only roughly known.** (`bot/client.py:27-58`) CONFIRMED that no better source exists.
   - The kit never sends `serverTimeMs`, so the `serverTimeMs` branch is dead code.
   - `Date` has 1 s resolution. With 32 samples the median-of-midpoints fallback is good to about ±60 ms.
   - Early on, or when the interval is wider than 300 ms, it takes the lower bound of the offset. That assumes the server is earlier than it is, so bids can go out late. During the first seconds the error can reach several hundred ms.
   - Windows adds more: `time.time_ns` has about 15.6 ms resolution before Python 3.13, and `asyncio.wait_for(..., .008)` rounds up to about 16 ms.
   - Fix: when the interval is wide, take the upper bound, or hold bids until the interval is narrower than 100 ms. Warm the clock during the lobby. Keep an extra margin of about 40 ms on Windows.

8. **Console output can freeze the bot on Windows.** (`bot/state.py:95`, `bot/main.py:20`) PLAUSIBLE.
   - `print()` runs synchronously on the event loop. Clicking in a cmd window with QuickEdit on pauses the process until a key is pressed.
   - Non-ASCII text can raise `UnicodeEncodeError` on a cp1252 console, for example a Romanian display name in `--check`, or a server error text in `last_error`. Inside `status()` that aborts a `step()`, and `AuctionClock` has already marked the slot, so the bid slot is skipped.
   - Fix: set `PYTHONUTF8=1` in `run.bat`, or call `sys.stdout.reconfigure(errors="replace")`. Redirect output to a file, or write the status line from a thread. Tell the operator not to click in the window.

9. **A bid that is never sent can leave phantom exposure in the policy, and bid sends are starved by polling.** (`bot/runner.py:342-345`, `bot/client.py:151-157`) CONFIRMED path; the starvation is PLAUSIBLE.
   - When `bid()` returns early (too late, or same amount as before), `on_bid_result` is never called. Ours has already recorded `exposure[rid]`, so later budget checks count a bid that was not placed.
   - `request()` waits only 0.15 s for one of 12 slots shared with polling GETs, and the default thread pool has about cpu+4 threads. If polling holds them, a POST becomes `Reply(None)` without being sent. Trade actions are affected too.
   - Fix: give POSTs their own semaphore and executor, and call `on_bid_result(rid, amount, 0)` for dropped bids.

10. **The bot sends one request at a time and checkpoints after each.** (`bot/runner.py:376-399`) PLAUSIBLE, affects score.
    - A plan of N independent actions takes N × (RTT + fsync) and is cut off as soon as `world.state["tick"]` moves on. With a 500-650 ms tick, RTT 100 ms and 6 or more actions, the later orders and prices are dropped.
    - Fix: send independent actions in a plan with `asyncio.gather`, and checkpoint once per batch.

11. **The map and store details are cached across games by map id and store ids only.** (`bot/feed.py:162-168`) PLAUSIBLE, low.
    - If game 2 reuses `mapId` and store ids but changes shelf capacities or geometry, the cached `details` and `geometry` are used for the whole game.
    - Fix: include `gameName` or the game signature in `map_key`.

12. **`run.bat` has no fallback if `uv` is missing.** (`run.bat:4-7`) CONFIRMED.
    - `run.bat` prints "Install uv before launching the bot." and exits 2, and `run.sh` has a `python3` fallback while the `.bat` does not. The bot imports only the standard library, so Python 3.11+ is enough.
    - If `uv` is absent from `%USERPROFILE%\.local\bin`, the bot does not start. `--no-cache` also makes `uv` re-fetch a managed Python if no suitable one is installed, which fails on an offline venue.
    - `uv` runs only at launch, not on restarts, because the supervisor re-runs `sys.executable`.
    - Fix: if `uv` is missing, fall back to `py -3 -m bot.supervisor %*` or `python -m ...` after checking the version. Verify `uv` on the contest PC today.

**Checked and fine:**
- Auth failures never hammer: the first 401 stops the bot.
- 429 handling is correct: `retryAfterMs` minus the one-way delay, with a retry, and no repeated amount after a restart.
- `.env` and `logs/` are git-ignored. The API key is redacted from logs and prints, and the config repr hides it.
- The lock file is released by the OS on a crash, so a restart cannot be blocked by a stale lock.
- The supervisor never gives up on exit 1.
- `run.bat` is CRLF in the working tree and `.gitattributes` enforces it.
- Between games, the policy and round state are rebuilt and `round-memory.json` carries only measurements. A missed final can leave the game counter behind, but it only leaves the process running.
- The view keys read by the strategy match `sim/run_match.view()` as far as I could read them. I did not run `tools/live_view_parity.py`.

**Ready for contest: no.** Fix 1 (403 must not stop the bot), 2 (clear stale state or make the games count robust) and 4 (resend a bid on a stale connection) first. Then fix 5 (SSE reconnect delays) and 3 (account for checkpoint and logging time in the bid lead) if time allows. Confirm `uv` on the contest machine regardless.
