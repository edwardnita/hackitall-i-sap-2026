# The Spice Rush live bot

The bot runs the field study's Proven 2 challenger, `g4ba641db43`, using `sim.atlas2.genome:GeneBot`. That class inherits the frozen `Ours` implementation, which matches `sim/policies/ours.py` byte for byte, and applies the challenger genes used by the field study. The optional second-outpost safety net is disabled in `config/bot.toml`.

## Live adapter

- A single authenticated SSE stream provides open lots, committed ticks and private contracts. Bounded REST reads supply map, auction settings, store details and supplier data. The adapter rebuilds the simulator view, using zone membership from `zones[].storeIds` when available. It groups OPEN messages that share a deadline before calling the policy.
- Rolling Date-header and round-trip samples estimate the server clock and one-way delay. The auction scheduler uses the published deadline, the policy's timer offsets and the server's cooldown. Trading follows committed tick numbers. The policy keeps its unannounced horizon unless the server publishes the round length in ticks.
- The checkpoint records the policy, processed tick and action plan. Mutations are marked before sending. If a response is lost, the bot waits for the live snapshot before deciding what supply is still needed. The supervisor restarts a failed process and a host lock prevents concurrent play on the same key.
- After each game, the bot creates a fresh policy. `round-memory.json` holds measured RTT, tick spacing, final tick, lot duration and observable clearing prices. Previous measurements warm the next game's opening auction and polling. When settlement falls back to another bidder, the SSE high bid is the skipped bid, so it is excluded from clearing-price memory.

## Test setup

The kit was built in a temporary working directory from commit `82f6e7e`. Tests used Java 25, Linux and Python 3.12. The harness uploaded a generated 12-outpost map and ran Proven 2 against three simple SSE rivals on isolated loopback ports. It read demo credentials at runtime and cleaned up its processes. Each test used `nice -n 15` and a two-core CPU affinity.

## Three games in one process

| Game | Auction | Configured tick | Measured tick | Final tick | Outposts | Net worth | Rank |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | Sequential, 1 s | 550 ms | 565 ms | 32 | 2 | 111,852 | 1 of 4 |
| 2 | Sequential, 2 s, public visibility | 875 ms | 879 ms | 36 | 2 | 137,841 | 1 of 4 |
| 3 | Zone parallel, 1 s | 650 ms | 650 ms | 34 | 2 | 122,068 | 1 of 4 |

One supervised child completed all three games, observed each lobby and exited successfully. The archived results report sales revenue in all three games. `--check` succeeded during the first lobby and a second playing process exited with the lock held by the first.

## View parity

Compared 180 captured views with `sim.run_match.view()`, including 3 lobby, 72 auction, 102 playing and 3 final frames. Top-level and nested keys and value types matched. Proven 2 returned the same bids and trading actions on both inputs as recorded HTTP responses were replayed.

The comparison caught three adapter issues. Public store details now include empty inventory before trade, private contract events are paired with REST reads taken after the tick commits, and parallel OPEN messages are collected before the policy initializes the batch.

## Recovery and network faults

Killing the supervised child after an accepted bid and again during trading caused two automatic restarts. The journal resumed in AUCTION and PLAYING. The bid trace had zero repeated round-and-amount pairs, and five still-live contract IDs appeared unchanged after the trading restart. The 50-tick game ended with two outposts and 259,830 net worth.

The loopback proxy added 50–500 ms of jittered round-trip latency with a 3% connection-drop probability and a separate 3% response-timeout probability. The bot recorded 24 transport failures, won two outposts and completed 60 ticks with 151,987 sales revenue and 57,471 net worth. Its final rolling median RTT was 340 ms.

Restarting the kit JVM mid-game returned the player API to LOBBY at tick 0, even with a file-backed H2 database. The kit lost the in-memory scope required to continue the interrupted game. After the harness cancelled the orphaned game and published its replacement, the same bot process reconnected and finished with two outposts and 132,317 net worth.

The bot trace scan found zero demo credentials. A tool read of the kit manual displayed its published demo examples in the development transcript.

The kit offers no mutation idempotency key. A lost response can leave the outcome of an individual request uncertain until the next snapshot. At short tick intervals or high latency, the bot can leave stale orders behind and resume from a later committed frame.

Windows launch paths and CRLF formatting were checked from Linux. Native Windows execution and the hosted competition endpoint remain unverified.


## Unit tests

All 17 live-bot tests pass. They cover view parity and decisions, policy selection, the opt-in safety genes, clock estimates, bid scheduling, SSE cooldown and authentication handling, checkpoint and lock behavior, stale or missing checkpoints, and write-ahead recovery.

Repository-wide `python3 -m unittest` ran 54 tests. Fifty-two passed and two existing tests errored. `sim.test_mapgen` imports the bare module `mapgen`, and `sim.field.test_field` expects a `consensus` challenger absent from the active plan. Both errors were reproduced with the simulator files unchanged.


## Reproduce

Run these commands from the repository root with the kit and a Java 25 executable available.

```sh
python3 -m unittest bot.test_live
python3 -m tools.live_bot_e2e --java /path/to/java --jar /path/to/retail-sim.jar
python3 -m tools.live_view_parity /path/to/test-run/clean
```

The exercise prints its temporary results directory. Pass individual scenario names (`clean`, `restarts`, `faults`, `server_restart`) to run a subset. Run `python -m bot.main --check` with `GAME_URL` and `TEAM_API_KEY` set to check configuration and team access without bidding or trading.
