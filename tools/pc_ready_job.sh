#!/usr/bin/env bash
# One unattended job: when Codex has built the strategy atlas, check that it can run on the owner's Windows PC
# (fresh clone, no kit folder, "spawn" processes), publish the go-ahead file pc-atlas.ready (pc-atlas.bat waits
# for it), push it, and notify the owner's phone. Also notifies when the atlas report is written.
# Separate from tools/night.sh so that it never touches the bot.
#   tools/pc_ready_job.sh install | run | status
# State: logs/night/pc-ready.{ok,failed,log}
set -u
cd "$(dirname "$0")/.." || exit 1
S=logs/night
UNIT=spice-pc-ready
REAL_HOME=/home/eduard
say() { echo "$(date '+%F %T') $*" >> "$S/status"; }
tell() { python3 tools/announce.py "$*" >> "$S/pc-ready.log" 2>&1 || say "pc-ready: the notification did not go out: $*"; }

case "${1:-}" in
  install)
    mkdir -p "$S" "$REAL_HOME/.config/systemd/user"
    cat > "$REAL_HOME/.config/systemd/user/$UNIT.service" <<EOF
[Unit]
Description=Spice Rush lab: publish the atlas for the Windows PC and notify the owner (hackathon, safe to remove after 2026-12-06)
ConditionPathExists=!$PWD/$S/pc-ready.done

[Service]
Type=simple
WorkingDirectory=$PWD
Environment=HOME=/home/eduard/Desktop/ai_server/flik/home
Environment=PATH=/home/eduard/Desktop/ai_server/flik/tools/node-v24.22.0-linux-x64/bin:/home/eduard/Desktop/ai_server/flik/tools/bin:/usr/local/bin:/usr/bin:/bin:/home/eduard/Desktop/ai_server/flik/home/.local/bin
ExecStart=/usr/bin/bash tools/pc_ready_job.sh run
Restart=on-failure
RestartSec=120
Nice=10
MemoryMax=2G

[Install]
WantedBy=default.target
EOF
    HOME=$REAL_HOME systemctl --user daemon-reload
    HOME=$REAL_HOME systemctl --user enable --now "$UNIT.service"
    exit $? ;;
  status)
    HOME=$REAL_HOME systemctl --user is-active "$UNIT.service"
    ls "$S"/pc-ready.* pc-atlas.ready 2>/dev/null
    exit 0 ;;
  run) ;;
  *) echo "usage: $0 install | run | status"; exit 1 ;;
esac

transport_ok() { # the Codex jobs that build tools/atlas_sync.py have ended (waits up to 40 min) and its tests pass
  local n=0
  while { HOME=$REAL_HOME systemctl --user is-active --quiet spice-atlas-sync || HOME=$REAL_HOME systemctl --user is-active --quiet spice-atlas-pool \
          || HOME=$REAL_HOME systemctl --user is-active --quiet spice-pool-wait; } && [ $n -lt 40 ]; do n=$((n+1)); sleep 60; done
  timeout 600 python3 -m unittest tools.test_atlas_sync >> "$S/pc-ready.log" 2>&1
}

wait_for() { # file-ok file-failed deadline-epoch : 0 = ok, 1 = failed, 2 = too late, 3 = stop asked
  until [ -f "$1" ] || [ -f "$2" ] || [ "$(date +%s)" -ge "$3" ]; do
    [ -f "$S/stop" ] && return 3
    sleep 60
  done
  [ -f "$1" ] && return 0
  [ -f "$2" ] && return 1
  return 2
}

# ---- 1. the atlas is built: check it for the PC, publish, notify ----
if [ ! -f "$S/pc-ready.ok" ] && [ ! -f "$S/pc-ready.failed" ]; then
  wait_for "$S/atlas-build.ok" "$S/atlas-build.failed" "$(date -d '2026-12-05 06:00' +%s)"
  case $? in
    3) exit 0 ;;
    1) touch "$S/pc-ready.failed"; say "pc-ready: the atlas build failed, nothing for the PC"
       tell "The atlas build failed, so there is nothing to start on the Windows PC yet. Open the chat." ;;
    2) touch "$S/pc-ready.failed"; say "pc-ready: no atlas by Saturday 06:00"
       tell "No atlas was built by Saturday 06:00. Nothing to start on the Windows PC. Open the chat." ;;
    0)
      why=""
      help=$(python3 -m sim.atlas run --help 2>&1)
      for flag in --hours --workers --data-dir --case-seed; do
        case "$help" in *"$flag"*) ;; *) why="$why no $flag option;" ;; esac
      done
      if [ -z "$why" ]; then
        # the PC's conditions, as closely as this machine can imitate them: no kit folder, spawned processes
        extra=""; case "$help" in *--start-method*) extra="--start-method spawn" ;; esac
        rm -rf logs/pc-check; mkdir -p logs/pc-check/in
        case "$help" in *--in-dir*) extra="$extra --in-dir logs/pc-check/in" ;; esac
        # shellcheck disable=SC2086
        if ! SPICE_NO_KIT=1 timeout --kill-after=30 900 python3 -m sim.atlas run --hours 0.03 --workers 2 \
             --data-dir logs/pc-check/data --case-seed 99 $extra > logs/pc-check/run.log 2>&1; then
          why="the trial run in the PC's conditions failed: $(tail -n 1 logs/pc-check/run.log | cut -c1-80)"
        elif [ -z "$(find logs/pc-check/data -type f 2>/dev/null | head -1)" ]; then
          why="the trial run in the PC's conditions wrote no results"
        fi
      fi
      if [ -n "$why" ]; then
        touch "$S/pc-ready.failed"; say "pc-ready: not ready for the PC: $why"
        tell "The atlas is built and running on the server, but not ready for the Windows PC yet. Open the chat so I fix it."
      else
        # Helper mode (the PC follows the server's plan and the work rebalances) needs both the atlas's --helper
        # and a transport that really reaches GitHub. Without them the PC computes its own cases, as before.
        args='[]'; mode="its own cases"
        if case "$help" in *--helper*) true ;; *) false ;; esac && [ -f tools/atlas_sync.py ] \
           && transport_ok \
           && timeout 300 python3 tools/atlas_sync.py once --data-dir data/atlas --machine server >> "$S/pc-ready.log" 2>&1 \
           && [ -n "$(timeout 60 git ls-remote origin refs/heads/machine/server 2>/dev/null)" ]; then
          args='["--helper"]'; mode="helper of the server's run"
        fi
        say "pc-ready: the PC will run as: $mode"
        printf '{"ready": "%s", "extra_args": %s}\n' "$(date '+%F %T')" "$args" > pc-atlas.ready
        n=0; until bash tools/save.sh "Atlas ready for the Windows PC" >> "$S/pc-ready.log" 2>&1 || [ $n -ge 5 ]; do n=$((n+1)); sleep 60; done
        if git diff --quiet origin/main -- pc-atlas.ready 2>/dev/null && git cat-file -e origin/main:pc-atlas.ready 2>/dev/null; then
          touch "$S/pc-ready.ok"; say "pc-ready: atlas published for the PC"
          tell "The atlas is ready. Start the join script on every machine now (docs/JOIN.md); they run by themselves until morning."
        else
          say "pc-ready: the go-ahead file could not be pushed, the next save will carry it"
          touch "$S/pc-ready.ok"
          tell "The atlas is ready. Start the join script on every machine (docs/JOIN.md); they may wait up to 30 minutes to begin."
        fi
      fi ;;
  esac
fi

# ---- 2. the atlas report is written: notify ----
wait_for "$S/atlas-analyse.ok" "$S/atlas-analyse.failed" "$(date -d '2026-12-05 12:00' +%s)"
case $? in
  3) exit 0 ;;
  0) tell "The atlas report is written (docs/reviews/atlas-report.md). Open the chat when you are up: strategy next." ;;
  1) tell "The atlas analysis failed. The data is kept. Open the chat when you are up." ;;
esac
touch "$S/pc-ready.done"
exit 0
