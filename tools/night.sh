#!/usr/bin/env bash
# Unattended pipeline of the lab: one heavy job at a time, every step resumable, nothing lost.
#   tools/night.sh install [atlas-hours] [last-lab-cycle]   write, enable and start the user service spice-night
#   tools/night.sh status
#   tools/night.sh stop      finish the running step, then end (the long atlas run stops at once; it resumes)
#   tools/night.sh kill      stop now and disable the service
#   tools/night.sh step <id> <model> <brief.md> [cycle]     run one Codex step by hand, with the same safety
#
# Rules it enforces:
# - A finished step leaves logs/night/<step>.ok and is never run twice; after a crash or a reboot the service
#   starts again by itself and continues with the first step that has no .ok.
# - Before every attempt the code and docs are saved to logs/night/snap/<step>-<attempt>.tgz.
# - A Codex step that produces nothing for 25 minutes while the machine is idle is killed and tried again.
#   Network drops and usage-limit refusals are waited out and do not count as attempts; three real failures
#   and the step is given up (logs/night/<step>.failed) and the pipeline goes on.
# - Codex's weekly limit is read from its own session files; above CODEX_CEIL percent no new AI step starts.
set -uo pipefail
repo="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repo"
S="${NIGHT_STATE:-logs/night}"; mkdir -p "$S/snap"
codex="${CODEX_BIN:-/home/eduard/Desktop/ai_server/flik/tools/bin/codex}"
unit=spice-night
real_home="$(getent passwd "$(id -un)" | cut -d: -f6)"

say() { echo "$(date '+%F %T') $*" | tee -a "$S/status"; }
stopped() { [ -f "$S/stop" ]; }
bail() { say "stopped on request"; exit 0; }
nap() { # seconds, in slices so a stop request is seen
  local left=$1; [ -n "${NIGHT_FAST:-}" ] && left=1
  while [ "$left" -gt 0 ]; do stopped && bail; sleep $(( left < 10 ? left : 10 )); left=$(( left - 10 )); done
}

cg="/sys/fs/cgroup$(awk -F: '$1=="0"{print $3}' /proc/self/cgroup 2>/dev/null)"
cpu_usec() { awk '$1=="usage_usec"{print $2; f=1} END{if(!f)print 0}' "$cg/cpu.stat" 2>/dev/null || echo 0; }

watch() { # pid progress-file [secs-file base-secs]: returns when the job ends; kills it when it hangs
  local pid=$1 f=$2 secs=${3:-} base=${4:-0} idle=0 last now age t0
  last=$(cpu_usec); t0=$(date +%s)
  while kill -0 "$pid" 2>/dev/null; do
    sleep "${WATCH_EVERY:-60}"
    now=$(cpu_usec)
    age=$(( $(date +%s) - $(stat -c %Y "$f" 2>/dev/null || date +%s) ))
    if [ $(( now - last )) -lt "${HANG_CPU:-3000000}" ] && [ "$age" -gt "${HANG_AGE:-1500}" ]; then idle=$((idle+1)); else idle=0; fi
    last=$now
    [ -n "$secs" ] && echo $(( base + $(date +%s) - t0 )) > "$secs"
    if [ "$idle" -ge "${HANG_CHECKS:-10}" ]; then
      say "no progress for 25 minutes, ending the job"
      kill -TERM -- "-$pid" 2>/dev/null; sleep 20; kill -KILL -- "-$pid" 2>/dev/null; return 0
    fi
    if [ -n "$secs" ] && stopped; then kill -TERM -- "-$pid" 2>/dev/null; sleep 10; kill -KILL -- "-$pid" 2>/dev/null; return 0; fi
  done
}

snap() { # label
  tar czf "$S/snap/$1.tgz" --exclude='sim/maps' --exclude='__pycache__' sim docs tools 2>/dev/null
  ls -t "$S"/snap/*.tgz 2>/dev/null | tail -n +41 | xargs -r rm -f
}

ours_from_snap() { # label -> writes $S/ours.before.py, true when ours.py differs from it
  tar xzf "$S/snap/$1.tgz" -O sim/policies/ours.py > "$S/ours.before.py" 2>/dev/null || return 1
  ! cmp -s "$S/ours.before.py" sim/policies/ours.py
}

limit_pct() { # Codex weekly limit used, percent, from its newest session files; 0 when unknown
  python3 - <<'PY' 2>/dev/null || echo 0
import glob, json, os
home = os.environ.get("CODEX_HOME") or os.path.join(os.environ.get("HOME", ""), ".codex")
files = sorted(glob.glob(os.path.join(home, "sessions", "*", "*", "*", "*.jsonl")), key=os.path.getmtime)[-3:]
best = 0
def find(o):
    if isinstance(o, dict):
        if "rate_limits" in o and isinstance(o["rate_limits"], dict): return o["rate_limits"]
        for v in o.values():
            r = find(v)
            if r: return r
    elif isinstance(o, list):
        for v in o:
            r = find(v)
            if r: return r
for f in files[-1:]:
    last = None
    with open(f, errors="ignore") as fh:
        for line in fh:
            if "rate_limits" in line: last = line
    if last:
        try:
            r = find(json.loads(last)) or {}
            for k in ("primary", "secondary"):
                w = r.get(k) or {}
                best = max(best, int(float(w.get("used_percent") or 0)))
        except Exception:
            pass
print(best)
PY
}

limit_guard() {
  local p told=0
  while :; do
    p=$(limit_pct); echo "$p" > "$S/codex-limit"
    [ "${p:-0}" -lt "${CODEX_CEIL:-85}" ] && return 0
    [ $told = 0 ] && say "Codex weekly limit at $p%: no new AI step above ${CODEX_CEIL:-85}%. Waiting."
    told=1; nap 1800
  done
}

codex_step() { # id model brief [cycle]
  local id=$1 model=$2 brief=$3 cycle=${4:-} tries=0 soft=0 rc pid tail_txt
  [ -f "$S/$id.ok" ] && return 0
  [ -f "$S/$id.failed" ] && return 1
  while :; do
    stopped && bail
    limit_guard
    tries=$((tries+1))
    snap "$id-$tries"
    {
      cat "$brief"
      [ -n "$cycle" ] && printf '\n\nCYCLE = %s\n' "$cycle"
      if [ -f "$S/$id.started" ]; then
        printf '\n\nNOTE: an earlier attempt at this task was interrupted before it finished. Its partial work may be in the repo and in the notebook. Inspect what exists and continue from there instead of starting over. Do not trust an edit that the notebook does not record as measured and kept'
        [ -f "$S/$id.unfinished.patch" ] && printf ': `sim/policies/ours.py` differs from its state before that attempt; the difference is in `%s` and the earlier file in `%s`' "$S/$id.unfinished.patch" "$S/$id.ours.before.py"
        printf '.\n'
      fi
    } > "$S/$id.prompt.md"
    touch "$S/$id.started"
    say "start $id ($model, attempt $tries)"
    : > "$S/$id.last.md"
    setsid timeout --kill-after=60 "${STEP_MAX:-12600}" "$codex" exec -s workspace-write -m "$model" \
      -c 'model_reasoning_effort="high"' -o "$S/$id.last.md" - < "$S/$id.prompt.md" >> "$S/$id.log" 2>&1 &
    pid=$!
    watch "$pid" "$S/$id.log"
    wait "$pid"; rc=$?
    if [ $rc -eq 0 ] && [ -s "$S/$id.last.md" ]; then touch "$S/$id.ok"; say "done $id"; return 0; fi

    if ours_from_snap "$id-$tries"; then
      diff -u "$S/ours.before.py" sim/policies/ours.py > "$S/$id.unfinished.patch"
      cp "$S/ours.before.py" "$S/$id.ours.before.py"
    fi
    tail_txt=$(tail -c 6000 "$S/$id.log" 2>/dev/null)
    if echo "$tail_txt" | grep -qiE 'usage limit|usage_limit|limit reached|quota exceeded'; then
      say "$id: Codex refused for its usage limit, trying again in 30 minutes"; tries=$((tries-1)); nap 1800
    elif echo "$tail_txt" | grep -qiE 'stream disconnected|error sending request|dns error|connection (reset|refused|closed)|timed out|network'; then
      soft=$((soft+1)); say "$id: network problem, trying again in 3 minutes"
      [ $soft -le 12 ] && tries=$((tries-1)); nap 180
    else
      say "FAILED $id (exit $rc, attempt $tries)"; nap 60
    fi
    if [ $tries -ge 3 ]; then
      # give up: leave a sane bot behind for the next steps
      if ours_from_snap "$id-1"; then cp "$S/ours.before.py" sim/policies/ours.py; say "ours.py put back to its state before $id"; fi
      touch "$S/$id.failed"; say "gave up on $id, going on"; return 1
    fi
  done
}

atlas_run() { # hours: the long computation, no AI; restarts itself, counts only time really spent
  local budget=$(( $1 * 3600 )) used crashes=0 left pid rc
  [ -f "$S/atlas-run.ok" ] && return 0
  python3 -m sim.atlas --help > /dev/null 2>&1 || { say "atlas is not runnable, skipping its run"; return 1; }
  used=$(cat "$S/atlas-run.secs" 2>/dev/null || echo 0)
  while [ $(( budget - used )) -gt 300 ]; do
    stopped && bail
    left=$(python3 -c "print(round(($budget-$used)/3600,2))")
    say "atlas run: $left h of computing left (no AI)"
    touch logs/atlas.status
    setsid nice -n 5 python3 -m sim.atlas run --hours "$left" --workers 8 >> logs/atlas-run.log 2>&1 &
    pid=$!
    watch "$pid" logs/atlas.status "$S/atlas-run.secs" "$used"
    wait "$pid"; rc=$?
    used=$(cat "$S/atlas-run.secs" 2>/dev/null || echo "$used")
    stopped && bail
    [ $rc -eq 0 ] && break
    crashes=$((crashes+1)); say "atlas run ended with exit $rc (restart $crashes)"
    [ $crashes -ge 8 ] && { say "atlas run keeps failing, analysing what exists"; break; }
    nap 30
  done
  touch "$S/atlas-run.ok"; say "done atlas run"
}

case "${1:-}" in
  install)
    rm -f "$S/stop"
    printf '%s %s\n' "${2:-8}" "${3:-7}" > "$S/params"
    mkdir -p "$real_home/.config/systemd/user"
    cat > "$real_home/.config/systemd/user/$unit.service" <<EOF
[Unit]
Description=Spice Rush lab: unattended pipeline (hackathon, safe to remove after 2026-12-06)

[Service]
Type=simple
WorkingDirectory=$repo
Environment=HOME=$HOME
Environment=CODEX_HOME=${CODEX_HOME:-$HOME/.codex}
Environment=PATH=$PATH
ExecStart=/usr/bin/bash tools/night.sh run
Restart=on-failure
RestartSec=60
TasksMax=4096
MemoryMax=5G

[Install]
WantedBy=default.target
EOF
    HOME="$real_home" systemctl --user daemon-reload
    HOME="$real_home" systemctl --user enable --now "$unit" 2>&1 | tail -1
    echo "installed and started $unit"; exit 0 ;;
  stop) touch "$S/stop"; echo "will stop after the current step"; exit 0 ;;
  kill)
    touch "$S/stop"
    HOME="$real_home" systemctl --user disable --now "$unit" 2>&1 | tail -1
    echo "stopped and disabled $unit"; exit 0 ;;
  status)
    tail -n "${2:-12}" "$S/status" 2>/dev/null || echo "no status"
    echo "service: $(systemctl --user is-active $unit 2>/dev/null)   Codex weekly limit used: $(limit_pct)%"
    ls "$S"/*.failed 2>/dev/null | sed 's/^/given up: /'
    exit 0 ;;
  step) shift; codex_step "$@"; exit $? ;;
  run) ;;
  *) echo "usage: $0 install [atlas-hours] [last-lab-cycle] | status | stop | kill | step <id> <model> <brief> [cycle]"; exit 1 ;;
esac

read -r hours last < "$S/params"
say "pipeline (re)started: atlas $hours h, lab cycles up to $last"

# 0. The lab loop started earlier today is still inside cycle 1: let it finish defender and attacker, then hold it.
if [ ! -f "$S/lab1.ok" ]; then
  while systemctl --user is-active --quiet spice-lab; do
    stopped && bail
    grep -q 'start lab-1-attacker' logs/lab.status 2>/dev/null && touch logs/lab.stop
    sleep 20
  done
  touch "$S/lab1.ok"; say "the earlier lab loop is idle"
fi
grep -q 'done lab-1-defender' logs/lab.status 2>/dev/null || codex_step lab-1-defender gpt-6.2-astra docs/briefs/lab-defender.md 1
grep -q 'done lab-1-attacker' logs/lab.status 2>/dev/null || codex_step lab-1-attacker gpt-6.2-sol docs/briefs/lab-attacker.md 1

# 1. Give the Opus round (a FLIK conversation, in .arena/opus) up to 40 more minutes, then score both bots.
if [ ! -f "$S/opus-wait.ok" ]; then
  [ -f "$S/opus-wait.t0" ] || date +%s > "$S/opus-wait.t0"
  until [ -f .arena/opus/logs/round.done ] || [ $(( $(date +%s) - $(cat "$S/opus-wait.t0") )) -gt 2400 ]; do stopped && bail; sleep 20; done
  touch "$S/opus-wait.ok"
  [ -f .arena/opus/logs/round.done ] && say "Opus round finished" || say "Opus round not finished, scoring what exists"
fi
codex_step duel gpt-6.2-sol docs/briefs/duel.md

# 2. Unusual mechanics and strategies, so that the atlas contains them.
codex_step edge-hunt gpt-6.2-astra docs/briefs/edge-hunt.md

# 3. The atlas: build, compute for hours without AI, analyse.
if codex_step atlas-build gpt-6.2-astra docs/briefs/atlas-build.md; then
  atlas_run "$hours" && codex_step atlas-analyse gpt-6.2-astra docs/briefs/atlas-analyse.md
fi

# 4. Lab cycles: defender, then attacker (the two Codex models alternate as attacker).
for n in $(seq 2 "$last"); do
  codex_step "lab-$n-defender" gpt-6.2-astra docs/briefs/lab-defender.md "$n"
  if [ $((n % 2)) -eq 1 ]; then m=gpt-6.2-sol; else m=gpt-6.2-astra; fi
  codex_step "lab-$n-attacker" "$m" docs/briefs/lab-attacker.md "$n"
done
say "all steps finished"
exit 0
