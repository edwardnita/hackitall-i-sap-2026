#!/usr/bin/env bash
# The contest bot with a standby on a second computer (tools/live.py), with Python 3.12 from uv on any Mac or Linux laptop.
set -euo pipefail
cd "$(dirname "$0")"
git pull --ff-only || echo "Could not update the code (offline?). Carrying on with this copy."
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
if ! command -v uv >/dev/null 2>&1; then
  echo "Installing uv (it runs Python for this script; remove it later with: rm ~/.local/bin/uv ~/.local/bin/uvx)"
  curl -LsSf https://astral.sh/uv/install.sh | env UV_NO_MODIFY_PATH=1 sh || { echo "Installing uv did not work."; exit 1; }
fi
exec uv run --quiet --no-project --python 3.12 python -u tools/live.py "$@"
