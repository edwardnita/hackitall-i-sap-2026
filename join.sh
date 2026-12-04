#!/usr/bin/env bash
# Lend this Mac or Linux computer to the team's strategy atlas for tonight (see docs/JOIN.md).
# It waits for the go-ahead by itself, then plays simulated matches until the hours are used up (default 10).
# Close the window (or Ctrl+C) to stop; start it again to carry on. Extra options pass through:
#   ./join.sh --gentle          half the cores at the lowest priority, for a computer you keep using
#   ./join.sh --hours 6 --workers 4
cd "$(dirname "$0")" || exit 1
if ! command -v git >/dev/null 2>&1; then
  echo "Git is missing. macOS: run  xcode-select --install  then start this again. Linux: install git."
  exit 1
fi
git pull --ff-only || echo "Could not update the code (offline?). Carrying on with this copy."
# uv fetches Python 3.12 into its own folder; nothing else on the computer changes.
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
if ! command -v uv >/dev/null 2>&1; then
  if ! command -v curl >/dev/null 2>&1; then
    echo "curl is missing: install curl, then start this again."
    exit 1
  fi
  echo "Installing uv (it runs Python for this script; remove it later with: rm ~/.local/bin/uv ~/.local/bin/uvx)"
  curl -LsSf https://astral.sh/uv/install.sh | env UV_NO_MODIFY_PATH=1 sh || { echo "Installing uv did not work."; exit 1; }
fi
exec uv run --quiet --no-project --python 3.12 python tools/pc_atlas.py "$@"
