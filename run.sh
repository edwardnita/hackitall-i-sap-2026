#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
if command -v uv >/dev/null; then
  exec uv run --no-cache --no-project --python '>=3.11' python -m bot.supervisor "$@"
fi
exec python3 -m bot.supervisor "$@"
