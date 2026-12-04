#!/usr/bin/env bash
# The second atlas on the server, as the user unit spice-atlas2 (hackathon, safe to remove after 2026-12-06).
#   sim/atlas2/unit.sh install | run | status
# run: until Saturday 06:30 the search runs in chunks of 15 minutes (resumable, nothing lost between chunks).
# Each chunk takes 2 workers while the first atlas (python3 -m sim.atlas) still runs and has not finished
# (logs/night/atlas-run.ok absent); otherwise 8. After each chunk the report and champion.json are rewritten.
# Other machines' second-atlas rows (branches atlas2/*) are mirrored into data/atlas2-in/ (read only).
set -u
cd "$(dirname "$0")/../.." || exit 1
UNIT=spice-atlas2
REAL_HOME=/home/eduard
END="2026-12-05 06:30"
mkdir -p logs
say() { echo "$(date '+%F %T') $*" >> logs/atlas2.log; }

case "${1:-}" in
  install)
    mkdir -p "$REAL_HOME/.config/systemd/user"
    cat > "$REAL_HOME/.config/systemd/user/$UNIT.service" <<EOF
[Unit]
Description=Spice Rush lab: the second strategy atlas until Saturday 06:30 (hackathon, safe to remove after 2026-12-06)

[Service]
Type=simple
WorkingDirectory=$PWD
Environment=HOME=$HOME
Environment=PATH=$PATH
Environment=SPICE_NO_KIT=1
ExecStart=/usr/bin/bash sim/atlas2/unit.sh run
Restart=always
RestartSec=60
RestartPreventExitStatus=75
Nice=15
MemoryMax=2G
KillMode=control-group
TimeoutStopSec=30

[Install]
WantedBy=default.target
EOF
    HOME=$REAL_HOME systemctl --user daemon-reload
    HOME=$REAL_HOME systemctl --user enable --now "$UNIT.service"
    exit $? ;;
  status)
    HOME=$REAL_HOME systemctl --user is-active "$UNIT.service"
    cat data/atlas2/status.json 2>/dev/null; echo
    tail -5 logs/atlas2.log 2>/dev/null
    exit 0 ;;
  run) ;;
  *) echo "usage: $0 install | run | status"; exit 1 ;;
esac

end=$(date -d "$END" +%s)
mirror=""
python3 tools/atlas_sync.py loop --data-dir data/atlas2 --branch-prefix atlas2/ --in-dir data/atlas2-in --no-publish \
  >> logs/atlas2-mirror.log 2>&1 &
mirror=$!
trap '[ -n "$mirror" ] && kill "$mirror" 2>/dev/null' EXIT

while :; do
  now=$(date +%s)
  if [ "$now" -ge "$end" ]; then
    say "past $END: final report"
    timeout 1800 python3 -m sim.atlas2 report >> logs/atlas2.log 2>&1
    exit 75
  fi
  hours=$(python3 -c "print(round(($end - $now) / 3600, 4))")
  if [ ! -f logs/night/atlas-run.ok ] && pgrep -f -- "-m sim\.atlas( |$)" > /dev/null; then workers=2; else workers=8; fi
  say "chunk: $workers workers, $hours h left"
  timeout 2400 python3 -m sim.atlas2 run --hours "$hours" --stop-after 0.25 --workers "$workers" --quiet >> logs/atlas2.log 2>&1
  code=$?
  [ $code -ne 0 ] && { say "run ended with $code"; sleep 60; }
  timeout 1200 python3 -m sim.atlas2 report >> logs/atlas2.log 2>&1 || say "report failed"
done
