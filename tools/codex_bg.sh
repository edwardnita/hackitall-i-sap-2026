#!/usr/bin/env bash
# Start one Codex job as its own systemd user unit, so it survives the chat that started it.
#   tools/codex_bg.sh <label> <model> <brief.md> [net] [resume-session-id]
# Unit: spice-<label>. Output: logs/codex-<label>.log and logs/codex-<label>.last.md; logs/codex-<label>.done when finished.
# Watch: systemctl --user status spice-<label>   Stop: systemctl --user stop spice-<label>
set -euo pipefail
label="$1"; model="$2"; brief="$3"; net="${4:-}"; resume="${5:-}"
repo="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repo"; mkdir -p logs
codex="${CODEX_BIN:-/home/eduard/Desktop/ai_server/flik/tools/bin/codex}"
prompt="logs/codex-$label.prompt.md"
{ cat "$brief"; printf '\n\nLABEL = %s\n' "$label"; } > "$prompt"
rm -f "logs/codex-$label.done"
opts="-m $model -c model_reasoning_effort=\"high\" -o logs/codex-$label.last.md"
[ "$net" = "net" ] && opts="$opts -c sandbox_workspace_write.network_access=true"
if [ -n "$resume" ]; then cmd="$codex exec resume $opts $resume -"; else cmd="$codex exec -s workspace-write $opts -"; fi
systemd-run --user --quiet --collect --unit "spice-$label" -p TasksMax=4096 -p MemoryMax="${JOB_MEM:-2G}" \
  -p CPUWeight=50 -E HOME -E PATH --working-directory="$repo" \
  bash -c "$cmd < $prompt > logs/codex-$label.log 2>&1; echo \$? > logs/codex-$label.done"
echo "started spice-$label"
