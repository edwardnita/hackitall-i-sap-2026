# Speed benchmark: is a Rust/Go/C rewrite worth it, and when to send the last bid

Measured 6 Dec 2026 on the FLIK server (8 cores, Python 3.12, gcc; no Go or Rust toolchain installed),
on real frames from the 5 Dec practice game recording (game 15: 13 seats, 26 lots, 143 bids) and on our
bots' logs from the first trial game on the venue network (56 bids, 168 state probes during auctions).

## Verdict

- **A rewrite saves about 0.3 ms per bid.** The whole Python bid path is 0.27 ms (median). The bid round trip
  on the venue network is 173 ms (median), 333 ms at p90, 772 ms worst. Compute is 0.2 % of the delay; the
  network's own spread (p90 minus median = 160 ms) is 500 times larger than everything a rewrite can remove.
- **Do not rewrite.** The same hours buy far more in bid timing.
- **Send the final bid about 250 ms before the close** (use 300 ms if bid requests keep spiking). Earlier than
  that and the bid is published while rivals can still answer; later and it starts to miss the close.

## Python hot path (this machine, real frames)

| Stage | Median ms | p99 ms | Note |
|---|---|---|---|
| Parse SSE auction frame (234 B) | 0.003 | 0.007 | the only parse on the bid path |
| Parse SSE tick frame (1.7 KB) | 0.012 | 0.033 | |
| Parse SSE zone-stats frame (4.0 KB) | 0.029 | 0.038 | |
| Parse `GET /game/state` body (8.3 KB) | 0.069 | 0.180 | |
| Parse a full recorded snapshot (26 KB) | 0.175 | 0.350 | state + suppliers + leaderboard together |
| View build, auction (`bot.view.project`) | 0.037 | 0.093 | |
| View build, trading tick | 0.091 | 0.225 | |
| Steroizi `on_auction`, calls that bid | 0.228 | 0.283 | every call: 0.004 median, 0.33 p99, 0.71 max |
| Steroizi `on_tick` | 0.095 | 0.212 | |
| Serialise the bid and build the POST | 0.003 | 0.003 | |
| **Bid path total** (parse + view + decide + POST) | **0.27** | **about 0.5** | |
| **Trading tick total** (tick + zone-stats + view + decide) | **0.23** | **about 0.5** | the tick lasts 2,000 ms |

## Python against C, same work

Parse one real frame with a hand-written parser, take a trivial decision, build the POST (gcc -O2; 20,000 rounds).

| Frame | Python median / p99 ms | C median / p99 ms | Saved per frame |
|---|---|---|---|
| Auction frame, 234 B | 0.008 / 0.035 | 0.0005 / 0.0006 | 0.008 ms |
| Full snapshot, 26 KB | 0.376 / 0.870 | 0.057 / 0.132 | 0.32 ms |

C is 7 to 16 times faster at this, and it does not matter: the most a rewrite can save is the whole Python
bid path, 0.3 to 0.5 ms. Go and Rust would land between the two columns.

The one Python cost that is not sub-millisecond is the timed send waking up late when another thread is busy
(the interpreter hands over every 5 ms): 0.13 ms late when idle (p99 0.26), 5.3 ms with one busy thread,
up to 21 ms with two. During an auction the other threads parse 234-byte frames, so the idle figure applies.
Even the worst case is a tenth of the network spread.

## Where the time really goes (venue network, trial game)

| Round trip, ms | n | Median | p75 | p90 | Max |
|---|---|---|---|---|---|
| Bid requests | 56 | 173 | 209 | 333 | 772 |
| State probe in the same auction round | 56 | 92 | 110 | 145 | 153 |
| All state probes during auctions | 168 | 108 | 123 | 203 | 403 |

- **Bids are slower than state reads at the same moment**: 43 of 56 bids were slower than the probe of the
  same round, 23 of them by more than 100 ms; the median bid took 1.9 times its probe. The extra delay is on
  the bid lane only (median +77 ms, p90 +234 ms, worst +669 ms). The game server's own handling of a bid
  takes 1 to 8 ms in its log, so the extra is queueing or network, not processing.
- Our client does not queue bids behind state reads: bids have their own worker thread and their own warmed
  connection (`bot/client.py`), one bid in flight at a time.
- Ping to the venue router: 6 ms average, 24 ms worst. The sample is from seven of our bots on one network
  at once, so a single bot may see less.

## How the server shows bids (game 15 recording)

- Auction state is published on a 250 ms grid, only when something changed. A bid became visible a median
  167 ms after it landed (p90 236 ms).
- The last publish of an open lot is 250 ms before the close. **A bid that lands in the last 250 ms cannot be
  answered.** A bid that lands between 500 and 250 ms before the close is shown at the 250 ms publish and can
  be answered only by a bot whose receive + decide + send fits in under 250 ms.
- 6 of 25 lots were won by a bid that landed in the last 250 ms (37, 47, 56, 140, 201 and 226 ms before the
  close); 4 more in the 250 to 500 ms window. Our seat's two wins landed 140 and 37 ms before the close.
- Rejections in the server log (partial, the log is throttled): 10 too-low bids, 1 bid 14 ms after the close.

| Winning bid landed | 0-250 ms | 250-500 ms | 0.5-1 s | 1-3 s | 3-10 s |
|---|---|---|---|---|---|
| Lots (of 25) | 6 | 4 | 7 | 6 | 2 |
| All bids (of 143) | 7 | 8 | 18 | 55 | 55 |

## Miss probability by lead

Lead = how long before the close the bid is sent. "Missed" = lands after the close. "Unanswerable" = lands
inside the last 250 ms. "Shown" = lands before the 250 ms publish, so rivals see it with time to answer.
Three readings of the same 56 bids, from optimistic to worst case.

| Lead | Half the round trip: missed / unanswerable / shown | Bid excess all on the way in | Whole round trip (worst case) |
|---|---|---|---|
| 50 ms | 77 % / 23 % / 0 % | 96 % / 4 % / 0 % | 93 % / 7 % / 0 % |
| 100 ms | 36 % / 64 % / 0 % | 54 % / 46 % / 0 % | 77 % / 23 % / 0 % |
| 150 ms | 11 % / 89 % / 0 % | 38 % / 63 % / 0 % | 57 % / 43 % / 0 % |
| 250 ms | **2 % / 98 % / 0 %** | 13 % / 88 % / 0 % | 21 % / 79 % / 0 % |
| 300 ms | 2 % / 75 % / 23 % | **9 % / 88 % / 4 %** | 11 % / 82 % / 7 % |
| 400 ms | 0 % / 11 % / 89 % | 2 % / 36 % / 63 % | 9 % / 48 % / 43 % |
| 500 ms | 0 % / 2 % / 98 % | 2 % / 11 % / 88 % | 2 % / 20 % / 79 % |

Stock Steroizi sends 480 ms before the close: almost never late, but shown at the 250 ms publish about nine
times in ten. The live runner's adaptive rule (bid-lane p99 + 15 ms) also aims at zero misses and, with this
tail, picks a lead that is shown. A lead of 250 to 300 ms trades 2 to 13 % misses for a bid nobody can answer.

## Network delay in the simulator (opt-in)

`sim/latency.py` is a new module; `sim/tournament.py` is unchanged and nothing uses the delays unless asked,
so field results and hashes stay as they are. With all delays at zero it reproduces the original auction
exactly (`python3 -m unittest sim.test_latency`).

- A bid decided at t lands at t + outbound and is lost if that is after the close; it is visible to others
  only in the next 250 ms publish; a seat sees each publish after its inbound delay; the answer comes back
  after a third delay. Delays are per seat, seeded, in whole ms.
- Profiles: `venue` (half the measured bid round trip each way), `venue_spiky` (state reads healthy, 41 % of
  bids take an extra 100 to 669 ms: the bid-only spikes), `zero`. A profile is three distributions plus
  `spike_chance`/`spike` and a `scale`; each seat can have its own.
- Turn it on: `from sim import latency` then
  `latency.play(field, None, settings, seed, "seeded", map_data=..., latency=latency.Latency(latency.VENUE_SPIKY, seed=1))`
  (same arguments as `tournament.play`), or wrap any existing call in `with latency.enabled(model):`.
  `model.bids`, `model.lots` and `model.stats` hold every bid, lot and per-seat counts afterwards.

## First experiment: Steroizi with one bid timer

`python3 tools/bid_lead_experiment.py` : game-15 map, 13 seats, 26 lots, auction only, 12 matches per lead,
same 12-bot pool, every seat on the same profile. A seat can own 2 outposts, so 24 is the most it can win.
Lots are counted per lot the seat bid on: late = its bid landed after the close; answered = its bid stood and
the winner had seen it before bidding; unseen = a higher bid that had not seen ours; too low = a higher bid
was already there on arrival.

| Profile | Lead | Lots bid on | Won (of 24) | Late | Answered | Outbid unseen | Too low | Mean price paid |
|---|---|---|---|---|---|---|---|---|
| venue | stock 480 | 91 | 24 | 1 | 32 | 7 | 27 | 46,730 |
| venue | 50 | 161 | 16 | 132 | 0 | 1 | 12 | 44,215 |
| venue | 100 | 79 | 24 | 30 | 0 | 4 | 21 | 45,563 |
| venue | 150 | 61 | 24 | 10 | 0 | 3 | 24 | 47,466 |
| venue | 250 | 80 | 24 | 3 | 0 | 6 | 47 | 45,644 |
| venue | 400 | 83 | 24 | 0 | 13 | 6 | 40 | 45,155 |
| venue_spiky | stock 480 | 83 | 24 | 3 | 21 | 10 | 25 | 46,020 |
| venue_spiky | 50 | 135 | 17 | 108 | 0 | 0 | 10 | 42,962 |
| venue_spiky | 100 | 74 | 22 | 36 | 0 | 0 | 16 | 46,889 |
| venue_spiky | 150 | 61 | 24 | 20 | 0 | 3 | 14 | 47,180 |
| venue_spiky | 250 | 82 | 24 | 16 | 0 | 4 | 38 | 46,177 |
| venue_spiky | 400 | 81 | 24 | 2 | 14 | 7 | 34 | 44,659 |

- A 50 ms lead loses a third of the outposts (16-17 of 24) with 80 % of its bids late. 100 ms starts to lose
  lots when bids spike. From 150 ms up the seat always fills both slots in this pool.
- Being answered happens only at 400 ms and with the stock 480 ms timer (13 to 32 lots); never at 250 ms or
  less. Late lots at 250 ms: 3 of 80 on `venue`, 16 of 82 on `venue_spiky`.
- This small run is auction only: it counts lots, not which lots or the final net worth. Twelve matches per
  row; differences of a few lots are noise.

## Running it at volume on the helpers

The field runner takes two opt-in plan keys (sim/field/study.py `make_case`, sim/field/play.py `delay_model`/`variant`):

- `"latency": "venue" | "venue_spiky"` at the top of the plan: every match of the plan is played through
  `latency.play`, the delay model seeded from the case seed (the same delays for every challenger of a case, so
  pairs stay paired). A challenger may carry its own `"latency"` to make a second arm. Rows then carry `"latency"`.
  Without the key cases, rows and hashes are byte-identical to before (golden test in sim/field/test_field.py).
- `"timers": [250]` on a team challenger (`{"team": "team_petru5-steroizi", "timers": [250]}`): the admitted, hashed
  Steroizi with those auction call times, so its final bid goes that many ms before the close. The team file is
  unchanged; no extra policy files are needed (admission forbids a team file importing another).

Stock Steroizi is not the same as `"timers": [480]` in the simulator: it adapts its lead to the measured bid round
trip, which in the simulator is wall-clock time, so its mean final-bid lead drifts (about 580 ms in a local check).
