#!/usr/bin/env bash
# The overnight guard runs this command in the foreground as spice-field.
set -u
cd "$(dirname "$0")/../.." || exit 1
if [ "${1:-}" != run ]; then
  echo "usage: $0 run"
  exit 2
fi

data=data/field
log=logs/field.log
mkdir -p "$data" logs || exit 1
[ ! -f "$data/FINISHED" ] || exit 0
end=$(python3 -c 'from sim.field.study import read_plan, end_time; print(int(end_time(read_plan())))') || exit 1
say() { echo "$(date '+%F %T') $*" >> "$log"; }
announce() { timeout 30 python3 tools/announce.py "$1" >> "$log" 2>&1 || say "phone notification failed"; }
report() { timeout 240 nice -n 5 python3 -m sim.field report >> "$log" 2>&1; }

finish() {
  local detail=$1
  printf '%s %s\n' "$(date -Is)" "$detail" > "$data/.field-write-finished.tmp" &&
    mv "$data/.field-write-finished.tmp" "$data/FINISHED" || return 1
  say "finished ($detail)"
  announce "Field study finished: $detail"
}

mirror=""
cleanup() {
  if [ -n "$mirror" ]; then
    kill "$mirror" 2>/dev/null || true
    wait "$mirror" 2>/dev/null || true
  fi
}
trap cleanup EXIT
trap 'exit 143' TERM
trap 'exit 130' INT

start_mirror() {
  python3 tools/atlas_sync.py loop --data-dir data/field --branch-prefix field/ --in-dir data/field-in --no-publish \
    >> logs/field-mirror.log 2>&1 &
  mirror=$!
}
if [ "$(date +%s)" -lt "$end" ]; then start_mirror; fi

failures=0
while :; do
  if [ "$(date +%s)" -ge "$end" ]; then
    report || say "final report failed"
    finish "06:30 cutoff"
    exit $?
  fi
  if ! kill -0 "$mirror" 2>/dev/null; then
    wait "$mirror" 2>/dev/null || true
    say "restarting branch mirror"
    start_mirror
  fi
  run_code=0
  report_code=0
  if [ -f logs/field-mac-only ]; then
    sleep 60
  else
    if [ ! -f logs/night/atlas-run.ok ] && pgrep -f -- '-m sim\.atlas( |$)' > /dev/null; then
      workers=2
    else
      workers=7
    fi
    say "chunk ($workers workers)"
    timeout 1020 nice -n 5 python3 -m sim.field run --minutes 15 --workers "$workers" --machine server \
      --data-dir "$data" >> "$log" 2>&1 || run_code=$?
  fi
  report || report_code=$?
  if [ "$run_code" -eq 0 ] && [ "$report_code" -eq 0 ]; then
    failures=0
    read -r state count rate < <(python3 -c '
import json
from pathlib import Path
doc = json.loads(Path("data/field/status.json").read_text(encoding="utf-8"))
print(doc["state"], doc["last_chunk_matches"], "{:.2f}".format(doc["matches_per_second"]))
') || { say "could not read report status"; sleep 15; continue; }
    if [ "$count" -gt 0 ] && [ ! -f logs/field-first-chunk ]; then
      announce "Field study running: $rate matches/s"
      touch logs/field-first-chunk
    fi
    if [ "$state" = quota_met ]; then
      finish "all quotas met"
      exit $?
    fi
    if [ "$state" = ended ]; then
      finish "06:30 cutoff"
      exit $?
    fi
  else
    failures=$((failures + 1))
    say "chunk failed (run $run_code, report $report_code, consecutive $failures)"
    if [ "$failures" -eq 3 ]; then
      announce "Field study: three failed chunks in a row"
    fi
    if [ "$(date +%s)" -lt "$end" ]; then sleep 30; fi
  fi
done
