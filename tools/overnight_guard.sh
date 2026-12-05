#!/usr/bin/env bash
# Overnight guard (hackathon, 4–5 Dec 2026; safe to remove after 2026-12-06). Run every 10 minutes by spice-guard.timer.
# Keeps the field study alive without any chat session: starts spice-field once sim/field/unit.sh exists, restarts
# its Codex builder (at most twice) if the builder ended without leaving a working unit, and stops after the end time.
set -u
cd "$(dirname "$0")/.." || exit 1
export HOME=/home/eduard
END=$(date -d "2026-12-05 12:30" +%s)
STATE=logs/guard; mkdir -p "$STATE"
say() { echo "$(date '+%F %T') $*" >> logs/guard.log; }
active() { systemctl --user is-active --quiet "$1"; }
now=$(date +%s)
[ "$now" -ge "$END" ] && { say "past the end time: nothing to do"; exit 0; }

# 1. The study itself: start it when its unit script is ready and it is not running or finished.
if [ -f logs/codex-atlas-analyse.done ] && [ -f sim/field/unit.sh ] && bash -n sim/field/unit.sh 2>/dev/null && [ ! -f data/field/FINISHED ] && ! active spice-field; then
  systemd-run --user --quiet --collect --unit spice-field -p Restart=on-failure -p RestartSec=60 -p MemoryMax=3G \
    -p TasksMax=1024 -p Nice=10 -E HOME -E PATH --working-directory="$PWD" bash sim/field/unit.sh run \
    && say "started spice-field" \
    && { [ -f "$STATE/announced" ] || { python3 tools/announce.py "Field study started on the server." >/dev/null 2>&1; touch "$STATE/announced"; }; }
fi

# 2. The builder: if it ended and there is still no unit script, try again with the same brief (twice at most).
if [ -f logs/codex-field-build.done ] && ! active spice-field-build && [ ! -f sim/field/unit.sh ]; then
  tries=$(cat "$STATE/builder-tries" 2>/dev/null || echo 0)
  if [ "$tries" -lt 2 ]; then
    echo $((tries + 1)) > "$STATE/builder-tries"
    mv -f logs/codex-field-build.log "logs/codex-field-build.$tries.log" 2>/dev/null
    { cat docs/briefs/field-study.md; printf '\nA previous attempt ended without sim/field/unit.sh. Continue from the files on disk.\n'; } > logs/field-brief-retry.md
    JOB_MEM=2G tools/codex_bg.sh field-build gpt-6.2-sol logs/field-brief-retry.md >/dev/null 2>&1 && say "builder restarted (try $((tries + 1)))"
    rm -f logs/codex-field-build.done
  elif [ ! -f "$STATE/gave-up" ]; then
    touch "$STATE/gave-up"; say "builder failed twice"
    python3 tools/announce.py "Field study builder failed twice; it waits for the morning." >/dev/null 2>&1
  fi
fi
exit 0
