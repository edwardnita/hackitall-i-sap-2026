#!/usr/bin/env bash
# One unattended job: when the atlas analysis is finished (or Saturday 09:00 at the latest), have Codex build the
# playground page from docs/briefs/playground.md. Separate from tools/night.sh so that it never touches the bot.
#   tools/playground_job.sh install | run | status
# State: logs/night/playground.{ok,failed,log,last.md}
set -u
cd "$(dirname "$0")/.." || exit 1
S=logs/night
UNIT=spice-playground
REAL_HOME=/home/eduard
codex=/home/eduard/Desktop/ai_server/flik/tools/bin/codex
say() { echo "$(date '+%F %T') $*" >> "$S/status"; }

limit_pct() {
  python3 - <<'PY' 2>/dev/null || echo 0
import glob, os, re
home = os.environ.get("CODEX_HOME") or os.path.join(os.environ.get("HOME", ""), ".codex")
files = sorted(glob.glob(os.path.join(home, "sessions", "*", "*", "*", "*.jsonl")), key=os.path.getmtime)[-1:]
best = 0
for f in files:
    hit = [l for l in open(f, errors="replace") if '"rate_limits"' in l]
    if hit:
        m = re.findall(r'"used_percent":\s*([0-9.]+)', hit[-1])
        if m: best = int(max(float(x) for x in m))
print(best)
PY
}

case "${1:-}" in
  install)
    mkdir -p "$S" "$REAL_HOME/.config/systemd/user"
    cat > "$REAL_HOME/.config/systemd/user/$UNIT.service" <<EOF
[Unit]
Description=Spice Rush lab: build the playground page once the atlas is analysed (hackathon, safe to remove after 2026-12-06)
ConditionPathExists=!$PWD/$S/playground.ok

[Service]
Type=simple
WorkingDirectory=$PWD
Environment=HOME=/home/eduard/Desktop/ai_server/flik/home
Environment=CODEX_HOME=/home/eduard/Desktop/ai_server/flik/home/.codex
Environment=PATH=/home/eduard/Desktop/ai_server/flik/tools/node-v24.22.0-linux-x64/bin:/home/eduard/Desktop/ai_server/flik/tools/bin:/usr/local/bin:/usr/bin:/bin:/home/eduard/Desktop/ai_server/flik/home/.local/bin
ExecStart=/usr/bin/bash tools/playground_job.sh run
Restart=on-failure
RestartSec=120
TasksMax=4096
MemoryMax=2G

[Install]
WantedBy=default.target
EOF
    HOME=$REAL_HOME systemctl --user daemon-reload
    HOME=$REAL_HOME systemctl --user enable --now "$UNIT.service"
    exit $? ;;
  status)
    HOME=$REAL_HOME systemctl --user is-active "$UNIT.service"
    ls "$S"/playground.* 2>/dev/null
    exit 0 ;;
  run) ;;
  *) echo "usage: $0 install | run | status"; exit 1 ;;
esac

[ -f "$S/playground.ok" ] && exit 0
[ -f "$S/playground.failed" ] && exit 0
deadline=$(date -d '2026-12-05 09:00' +%s)
until [ -f "$S/atlas-analyse.ok" ] || [ -f "$S/atlas-analyse.failed" ] || [ "$(date +%s)" -ge "$deadline" ]; do
  [ -f "$S/stop" ] && exit 0
  sleep 300
done

tries=0
while [ $tries -lt 3 ]; do
  [ -f "$S/stop" ] && exit 0
  p=$(limit_pct)
  if [ "${p:-0}" -ge "${CODEX_CEIL:-85}" ]; then say "playground: Codex weekly limit at $p%, waiting"; sleep 1800; continue; fi
  tries=$((tries+1))
  say "start playground (gpt-6.2-astra, attempt $tries)"
  {
    cat docs/briefs/playground.md
    [ $tries -gt 1 ] && printf '\n\nNOTE: an earlier attempt at this task was interrupted. Inspect what exists (playground.html, tools/playground_data.py, logs/playground/) and continue from there.\n'
  } > "$S/playground.prompt.md"
  : > "$S/playground.last.md"
  timeout --kill-after=60 9000 "$codex" exec -s workspace-write -m gpt-6.2-astra \
    -c 'model_reasoning_effort="high"' -o "$S/playground.last.md" - < "$S/playground.prompt.md" >> "$S/playground.log" 2>&1
  rc=$?
  if [ $rc -eq 0 ] && [ -s "$S/playground.last.md" ]; then
    touch "$S/playground.ok"; say "done playground"; exit 0
  fi
  say "playground attempt $tries ended with code $rc"
  sleep 180
done
touch "$S/playground.failed"; say "playground given up after 3 attempts"
exit 0
