#!/usr/bin/env bash
# Lab loop: Codex improves our bot, then Codex attacks it, again and again, one job at a time.
#   tools/lab_loop.sh start [cycles] [wait-for-label]   start as its own systemd user unit (spice-lab)
#   tools/lab_loop.sh stop                               finish the running step, then end
#   tools/lab_loop.sh status
# Each step: logs/lab-<n>-<role>.log and .last.md. Progress: logs/lab.status. Shared memory: docs/reviews/lab-notebook.md
set -euo pipefail
repo="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repo"; mkdir -p logs
codex="${CODEX_BIN:-/home/eduard/Desktop/ai_server/flik/tools/bin/codex}"

case "${1:-}" in
  start)
    rm -f logs/lab.stop logs/lab.done
    systemd-run --user --quiet --collect --unit spice-lab -p TasksMax=4096 -p MemoryMax="${JOB_MEM:-3G}" \
      -E HOME -E PATH --working-directory="$repo" bash tools/lab_loop.sh run "${2:-6}" "${3:-}"
    echo "started spice-lab"; exit 0 ;;
  stop) touch logs/lab.stop; echo "will stop after the current step"; exit 0 ;;
  status) cat logs/lab.status 2>/dev/null || echo "no status"; systemctl --user is-active spice-lab || true; exit 0 ;;
  run) ;;
  *) echo "usage: $0 start [cycles] [wait-for-label] | stop | status"; exit 1 ;;
esac

cycles="$2"; wait_for="${3:-}"
say() { echo "$(date '+%F %T') $*" | tee -a logs/lab.status; }

if [ -n "$wait_for" ]; then
  say "waiting for codex-$wait_for"
  n=0; until [ -f "logs/codex-$wait_for.done" ] || [ $n -ge 360 ]; do sleep 10; n=$((n+1)); done
fi

step() { # n role model brief
  local tag="lab-$1-$2" prompt="logs/lab-$1-$2.prompt.md"
  { cat "$4"; printf '\n\nCYCLE = %s\n' "$1"; } > "$prompt"
  say "start $tag ($3)"
  "$codex" exec -s workspace-write -m "$3" -c 'model_reasoning_effort="high"' -o "logs/$tag.last.md" - \
    < "$prompt" > "logs/$tag.log" 2>&1 && say "done $tag" || say "FAILED $tag (exit $?)"
}

for n in $(seq 1 "$cycles"); do
  [ -f logs/lab.stop ] && break
  step "$n" defender gpt-6.2-astra docs/briefs/lab-defender.md
  [ -f logs/lab.stop ] && break
  # attackers alternate between the two Codex models, so ours meets two different minds
  if [ $((n % 2)) -eq 1 ]; then m=gpt-6.2-sol; else m=gpt-6.2-astra; fi
  step "$n" attacker "$m" docs/briefs/lab-attacker.md
done
say "lab loop finished"
echo 0 > logs/lab.done
