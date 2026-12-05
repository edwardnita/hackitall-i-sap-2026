#!/usr/bin/env bash
# Overnight guard (hackathon, 4–5 Dec 2026; safe to remove after 2026-12-06). Run every 10 minutes by spice-guard.timer.
# Keeps the field study alive without any chat session: starts spice-field once sim/field/unit.sh exists, restarts
# its Codex builder (at most twice) if the builder ended without leaving a working unit, and stops after the end time.
set -u
cd "$(dirname "$0")/.." || exit 1
export HOME=/home/eduard
END=$(date -d "2026-12-05 23:30" +%s)
STATE=logs/guard; mkdir -p "$STATE"
say() { echo "$(date '+%F %T') $*" >> logs/guard.log; }
active() { systemctl --user is-active --quiet "$1"; }
now=$(date +%s)
[ "$now" -ge "$END" ] && { say "past the end time: nothing to do"; exit 0; }

# 0. Saturday: when plan 3 (the morning rematch) is finished, keep its tables and switch to plan 4, the
#    teammate bot challenge (ours_v2 and proven_2 against every admitted bot until 23:30).
if [ -f data/field/FINISHED ] && [ -f sim/field/plan-v4.json ] && grep -q '"version": 3' sim/field/plan.json && ! active spice-field; then
  cp docs/reviews/field-tables.md docs/reviews/field-tables-v3.md
  mv data/field/FINISHED data/field/FINISHED-v3
  mv sim/field/plan-v4.json sim/field/plan.json
  python3 - <<'PY'
import json
q = json.load(open("sim/field/queue.json")); q["end"] = "2026-12-05T23:30:00+02:00"
open("sim/field/queue.json", "w").write(json.dumps(q, indent=2) + "\n")
PY
  say "plan 3 finished: switched to plan 4 (bot challenge)"
  python3 tools/announce.py "Rematch finished: docs/reviews/field-tables-v3.md. Bot challenge field running until 23:30." >/dev/null 2>&1
fi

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
