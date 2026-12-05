# The Spice Rush live bot

The bot plays up to three games on the same team key. The default configuration runs Proven 2, the policy and challenger genes used by the strategy lab.

1. Copy `.env.example` to `.env` and fill in the game origin and team API key, or set `GAME_URL` and `TEAM_API_KEY` in the environment. Keep `.env` out of git.
2. Run `python -m bot.main --check` from the repository root with Python 3.11 or newer. It checks the policy configuration and makes two read requests to identify the team and verify access.
3. Before the first auction, run `./run.sh` on macOS or Linux, or `run.bat` on Windows 11 with `uv` installed. Leave the launcher running between games.

The launcher restarts a failed process and stops after the configured game count, a deliberate exit or a team authentication failure. It does not update the checkout. The bot uses Python's standard library.

Edit `config/bot.toml` before launch to change the policy class, swap challengers on the `genes` line (for example, change `#proven_2` to `#ours_v2`) or adjust the network settings. The optional second-outpost safety net is disabled. See the [live bot test report](docs/reviews/live-bot-report.md) for reproduction commands and kit recovery behavior.

Keep `logs/live-state.json` and `logs/round-memory.json` with the run. The first is the restart checkpoint. The second holds the round measurements. Rotated `logs/live-*.jsonl` files record requests, responses and policy views.
