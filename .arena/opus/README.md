# HackItAll SAP 2026 bot

Trading bot for a Dune-themed supply-and-demand game: buy and sell spice within a budget and limited storage.

- Runs on the FLIK server: `./run.sh`. On Windows: double-click `run.bat` (pulls the latest code, installs uv on first run). `--sim 1000` tests against a fake market.
- Secrets go in `.env` (see `.env.example`), never in git.
- `config/strategy.toml` is reread every tick: change settings live without restarting.
- Every tick is logged to `logs/*.jsonl` for replay and tuning.
- `bot/client.py` holds the API calls; endpoints are placeholders until the real API is known.
