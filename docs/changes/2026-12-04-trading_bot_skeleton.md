# Trading bot skeleton

- **Date:** 2026-12-04
- **Type:** Added
- **Milestone:** The bot runs end to end against a fake market on the FLIK server.

## What changed
- A Python bot loop: read market state, decide buy/sell within budget and storage, send orders, log every tick.
- Strategy settings in `config/strategy.toml` apply live, without restarting the bot.
- `./run.sh --sim N` tests the loop offline; network calls retry through short connection drops.

## Why
The game API arrives later; this lets us plug it in and start tuning immediately.

## Notes
API endpoints in `bot/client.py` and the fake market in `bot/sim.py` are placeholders until the real rules and API are known.
