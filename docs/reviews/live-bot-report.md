# The Spice Rush live bot

## Results

One supervised child completed three consecutive games. The launcher check succeeded and the team lock rejected a competing child.

| Game | Auction | Tick interval | Final tick | Outposts | Final score | Rank |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | Sequential, 1 s | 550 ms | 32 | 2 | 90,233 | 4 of 4 |
| 2 | Sequential, 2 s, public visibility | 875 ms | 36 | 2 | 119,274 | 1 of 4 |
| 3 | Zone parallel, 1 s | 650 ms | 34 | 2 | 127,282 | 1 of 4 |

- **Fault proxy.** With 50–500 ms round-trip jitter, 3% connection drops and 3% response timeouts, the bot finished 60 ticks with two outposts, 244,809 in sales revenue and 87,023 final score. The trace recorded 25 transport failures.
- **Child restarts.** SIGKILL during auction and trading produced two recoveries. Six live contract IDs survived the trading restart and no round-and-amount pair was replayed across child processes. The 50-tick game finished with two outposts and 187,560 final score.
- **Kit restart.** The JVM returned to LOBBY at tick 0. After the harness replaced the orphaned game, the same child finished with two outposts and 129,536 final score.
- **SSE outage.** The bot made 66 successful REST-only writes, including contract orders, during forced stream 500s. It recovered SSE and finished with two outposts and 87,880 final score.
- **Parity and unit tests.** 141 captured views matched simulator keys, types and Proven 2 decisions across all four phases. All 33 live-bot tests and 69 repository tests passed with `PYTHONPATH="$PWD/sim"`. Bare discovery still hits the existing `sim.test_mapgen` import error. The stale challenger tests now use fixture definitions.

Tests used kit `82f6e7e`, Java 25, Linux and Python 3.12, with isolated ports and temporary directories on two cores. The credential scan found zero matches in the run artifacts or changed code.

## Review findings

- REST and SSE share a retry gate that allows one probe every 20 seconds after a 401 or `failed_authentication` header and stops on the fifth consecutive failure. Kit roster and visibility 403s are recoverable. The optional links call leaves auth and frame processing independent.
- Checkpoints restore the count only for a matching active game and a checkpoint up to two hours old. The kit omits a public game ID and clears the game name on finish. A fresh process seeing an existing final waits for an active game.
- Bidding has a pre-warmed lane and one deadline-aware resend on a stale connection. A duplicate amount cannot be accepted twice, but a resend can consume cooldown. The bot tracks unanswered sends and releases exposure on dropped bids.
- The scheduler uses the upper bound from one-second HTTP Date timestamps, measured local work and 40 ms of additional Windows margin. A small journal precedes each bid. Trace and full post-batch writes run in background workers. Locked replacements retry and a bad frame leaves the child running.
- Clean SSE EOF reconnects immediately on a healthy stream. HTTP 500 retries in 2.5 seconds while the 12-attempt rolling minute budget permits. Independent actions dispatch concurrently, with cancellations first and ordering for the same supplier or price variant. The cache includes game identity. A kit upload creates a new map record, so normal uploads cannot replace geometry under an existing map ID.
- Console status writes run off the game and supervisor loops. `run.bat` enables UTF-8 and can use local Python 3.11+ through `py -3` or `python`.

## Remaining risk

The kit exposes new auction round IDs, deadlines and private contract IDs through SSE. During outages the bot can bid on announced lots and trade using REST, cached contracts and estimated reservations. A crash between journaling and sending can skip that action. High jitter can also still cost a bid or tick. Native Windows and the hosted competition endpoint remain unverified.

## Reproduce

```sh
PYTHONPATH="$PWD/sim" python3 -m unittest
python3 -m tools.live_bot_e2e --java /path/to/java --jar /path/to/retail-sim.jar
python3 -m tools.live_view_parity /path/to/test-run/clean
```
