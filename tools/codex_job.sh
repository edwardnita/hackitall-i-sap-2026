#!/usr/bin/env bash
# Run one Codex job on a brief: tools/codex_job.sh <label> <model> <brief.md> [net]
# Output: logs/codex-<label>.log (full run) and logs/codex-<label>.last.md (final message).
# Runs in its own systemd scope: chats inside flik.service are capped at 256 tasks.
set -euo pipefail
label="$1"; model="$2"; brief="$3"; net="${4:-}"
repo="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repo"; mkdir -p logs
codex="${CODEX_BIN:-/home/eduard/Desktop/ai_server/flik/tools/bin/codex}"
args=(exec -m "$model" -s workspace-write -c 'model_reasoning_effort="high"' -o "logs/codex-$label.last.md")
[ "$net" = "net" ] && args+=(-c 'sandbox_workspace_write.network_access=true')
{ cat "$brief"; printf '\n\nLABEL = %s\n' "$label"; } | systemd-run --user --scope --quiet -p TasksMax=4096 -p MemoryMax="${JOB_MEM:-2G}" "$codex" "${args[@]}" - > "logs/codex-$label.log" 2>&1
echo "codex job $label finished: exit $?"
