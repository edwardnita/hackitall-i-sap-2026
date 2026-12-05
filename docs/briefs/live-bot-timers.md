# Brief: two live-bot bugs found in the practice arena (5 Dec, deadline 14:30)

The practice arena (`tools/arena.py`, the kit server as unit `spice-arena` on port 4700) ran our live bot
(`bot/`) with four strategies. Two adapter bugs showed up. Fix both in `bot/` only; the policy files,
`sim/` and the field study must not change.

## 1. Policy timers fire a few ms too early, so late-bidding policies never bid

`fable_frozen` (and `hybrid_auction`, same auction) declares `timers = (150,)` and returns None unless
`auction.endsAtEpochMs - view.nowMs <= 150`. Live, `AuctionClock.due()` (bot/runner.py ~33 and ~381)
calls the policy `lead` ms before the timer point, but the view carries the current server time, so the
policy sees 155–160 ms left. Result in two arena rounds: 255 on_auction calls, 0 bids, 0 outposts.
In the simulator the timer call happens with exactly `timer` ms left and the bid lands at that instant.
Make the live view match: for a timer-triggered call, `nowMs` must be the projected server time at which
the bid lands (server now + lead), so `endsAt - nowMs` equals what the simulator would show. Check every
other on_auction path (event-driven, polling) keeps the simulator's meaning of nowMs too, and that
Proven 2's bids still land where the simulator's offsets put them. Evidence: the traces in
`data/arena/house/fable_frozen/logs/` and `data/arena/house/proven_2/logs/` (read only).

## 2. Contract duration over the server limit fails every tick for the whole game

In a 60-tick game, Proven 2 got `POST /contracts HTTP 400 "Contract duration must not exceed the limit
of 6 ticks"` on every tick from about tick 10 to the end, so it never signed again. The round length is
not announced, so the policy keeps its default. The adapter must learn the limit (from the 400 message,
and from any field the server exposes) and clamp later contract durations to it (or present it to the
policy the way the simulator does), so one rejected shape is never repeated. Find how the kit computes the
limit (`/home/eduard/Desktop/ai_server/SpiceRush/game-server`, read only) and handle it generically.

## Tests

Use your own kit instance on your own ports (`tools/live_bot_e2e.py` / `tools/localkit.py`); do not use
or restart the arena on port 4700, the house bots `spice-house-*` or anything else running. Add unit
tests to `bot/test_live.py`; run the full suite; run one short end-to-end game with `fable_frozen` and
one with Proven 2 and show both win outposts and sign contracts in a 60-tick game. Use `nice`, at most
2 cores. Commit only your files, push to main (`git pull --rebase` first), add a bullet to
`docs/changes/2026-12-04-strategy_lab.md`. Finish with a short summary: what changed, test results.
