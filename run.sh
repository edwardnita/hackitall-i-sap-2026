#!/usr/bin/env bash
# Start the bot. First run creates the environment. Extra args pass through (e.g. --sim 1000).
set -euo pipefail
cd "$(dirname "$0")"
UV="$(command -v uv || echo "$HOME/.local/bin/uv")"
exec "$UV" run --quiet --with-requirements requirements.txt python -m bot.main "$@"
