# Petru5 auction timing

The spike-aware version earned **107,447 more credits per three-round series** than the first timed version and cut late bids from **339 to 101**. The first timed version had already beaten original Petru5 on average, but its lobby measurements underestimated congestion that appeared only near auction close. These gains came from separate experiments on different maps and should be interpreted separately.

## How the published bot bids

The runner takes up to 200 authenticated lobby measurements at up to five reads per second on the connection used for bids. It starts with full round-trip p99 plus 15 ms. A short lobby triggers a conservative fallback. During auctions, it also times the game-state reads it already makes. A read that is unusually slow for this connection can move the bid earlier while the read is still pending. The extra allowance decays by 4% per later deadline. The runner records the intended lead, estimated send time, and server response. [Published implementation](https://github.com/edwardnita/hackitall-i-sap-2026/commit/6c6610ce87308e4995201a7cedb1afc1316740fb)

## What the simulations showed

Both experiments used 20 teams, 40 outposts, and three independent rounds of 475, 500, and 525 unannounced ticks. Within each map pair the two bots played from the same seat against the same 19 rivals with matched network conditions. A series win means the challenger earned more total net worth than the control across those three rounds.

| Challenger and control | Series W–L–T | Mean three-round net worth, control → challenger | Late / sent, control → challenger |
|---|---:|---:|---:|
| Initial p99 timing vs. original Petru5 | 39–26–7 | 7,769,992 → 7,895,665 | 7 / 1,526 → 91 / 1,094 |
| Published spike-aware timing vs. initial p99 timing | 53–41–50 | 7,606,403 → 7,713,850 | 339 / 2,443 → 101 / 3,249 |

For the published version, the 95% interval for mean paired gain was **+7,207 to +203,642 credits**, resampling complete lineups. Accepted bids rose from 1,427 to 2,188. The local deadline check withheld 18 sends in each arm.

| Network condition | Series W–L–T | Mean three-round gain | Late bids, initial → published |
|---|---:|---:|---:|
| Stable | 0–0–24 | 0 | 0 → 0 |
| Jitter | 0–0–24 | 0 | 0 → 0 |
| Near-close spikes | 11–13–0 | +234,689 | 117 → 31 |
| Fast asymmetric link | 16–8–0 | +492,734 | 57 → 10 |
| Mid-auction change on a slower link | 16–7–1 | +80,777 | 79 → 38 |
| Intermittent congestion | 10–13–1 | −163,517 | 86 → 22 |

The last three network profiles were held out of development. Together they gained 136,665 credits per series and cut late bids from 222 to 70. **Intermittent congestion was the exception on net worth.** Accepted bids increased from 220 to 549 there, yet the published bot finished poorer on average. This makes the duration of the extra lead after an isolated spike worth testing separately.

## Official server check and launch

On the official local kit, the test delayed existing state reads by 310 ms near close. The bot took 200 lobby samples, sent zero lobby POSTs, and advanced its lead twice. Its two bids left about 430 ms and 646 ms before estimated close, and the server accepted both. This verifies the live timing path on loopback. Competition performance depends on the venue connection and opponents.

The runner suite passed 43 tests. Eight varied-map matches per field finished with mean ranks of 6.5/20 against mixed rivals and 2.2/20 against house rivals. The isolated house fixture used three archived roster presets missing from the field plan.

Run from the repository root with the usual team credentials:

```bash
python3 -m bot.main --config config/petru5-auction-timed.toml
```
