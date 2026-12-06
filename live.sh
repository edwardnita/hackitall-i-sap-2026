#!/usr/bin/env bash
# The contest bot with a standby on a second computer (tools/live.py), with Python 3.12 from uv on any Mac or Linux laptop.
#   ./live.sh primary | standby | remote | pause | reset | restart | status     (see tools/live.py)
#   ./live.sh install     Mac only: keep "./live.sh remote" running as a login agent (crash and reboot safe)
#   ./live.sh logs        follow its log;   ./live.sh uninstall   remove the agent
set -uo pipefail
cd "$(dirname "$0")"
DIR="$(pwd)"
LABEL=ro.hackitall.live
PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
LOG="$DIR/logs/live.log"
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"

case "${1:-}" in
  install)
    [ "$(uname)" = Darwin ] || { echo "install is for the Mac; on Linux run ./live.sh remote in a terminal."; exit 1; }
    mkdir -p "$HOME/Library/LaunchAgents" "$DIR/logs"
    cat > "$PLIST" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>/bin/bash</string><string>$DIR/live.sh</string><string>remote</string></array>
  <key>WorkingDirectory</key><string>$DIR</string>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>ThrottleInterval</key><integer>10</integer>
  <key>StandardOutPath</key><string>$LOG</string>
  <key>StandardErrorPath</key><string>$LOG</string>
</dict></plist>
PLIST
    launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null
    launchctl bootstrap "gui/$(id -u)" "$PLIST" || { echo "Could not start the agent."; exit 1; }
    echo "Installed: ./live.sh remote now runs in the background, restarts by itself and starts again after a reboot (once logged in)."
    echo "Follow it with ./live.sh logs (Ctrl+C there only stops watching). Remove it with ./live.sh uninstall."
    exit 0 ;;
  uninstall)
    launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null; rm -f "$PLIST"; echo "Removed; nothing runs in the background now."; exit 0 ;;
  logs)
    touch "$LOG" 2>/dev/null; exec tail -n 40 -f "$LOG" ;;
esac

if ! command -v uv >/dev/null 2>&1; then
  echo "Installing uv (it runs Python for this script; remove it later with: rm ~/.local/bin/uv ~/.local/bin/uvx)"
  curl -LsSf https://astral.sh/uv/install.sh | env UV_NO_MODIFY_PATH=1 sh || { echo "Installing uv did not work."; exit 1; }
fi
run() { uv run --quiet --no-project --python 3.12 python -u tools/live.py "$@"; }

if [ "${1:-}" = remote ]; then
  # Never give up: start again (with the latest code) after a crash or ./live.sh restart; stop on Ctrl+C.
  while true; do
    git pull -q --ff-only || echo "Could not update the code (offline?). Carrying on with this copy."
    run remote; code=$?
    [ "$code" = 0 ] || [ "$code" = 130 ] && exit "$code"
    echo "$(date +%T) live.py exited with $code; starting again in 5 s."
    sleep 5
  done
fi
git pull -q --ff-only || echo "Could not update the code (offline?). Carrying on with this copy."
run "$@"
