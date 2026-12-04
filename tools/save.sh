#!/usr/bin/env bash
# Save everything to the private GitHub repo.
#   tools/save.sh ["message"]   commit all changes and push (also run every 30 minutes by the timer spice-save)
#   tools/save.sh install       enable that timer
#   tools/save.sh uninstall
# Left out of a save: files above 45 MB and any file containing the kit's demo keys or something that looks
# like a credential (listed in logs/save.status). logs/ stays local.
set -uo pipefail
repo="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repo"; mkdir -p logs
real_home="$(getent passwd "$(id -un)" | cut -d: -f6)"
ud="$real_home/.config/systemd/user"
say() { echo "$(date '+%F %T') $*" | tee -a logs/save.status; }

case "${1:-}" in
  install)
    mkdir -p "$ud"
    cat > "$ud/spice-save.service" <<UNIT
[Unit]
Description=Spice Rush lab: save the work to GitHub (hackathon, safe to remove after 2026-12-06)

[Service]
Type=oneshot
WorkingDirectory=$repo
Environment=HOME=$HOME
Environment=PATH=$PATH
ExecStart=/usr/bin/bash tools/save.sh
UNIT
    cat > "$ud/spice-save.timer" <<UNIT
[Unit]
Description=Spice Rush lab: save every 30 minutes

[Timer]
OnCalendar=*:10,40
Persistent=true

[Install]
WantedBy=timers.target
UNIT
    HOME="$real_home" systemctl --user daemon-reload
    HOME="$real_home" systemctl --user enable --now spice-save.timer 2>&1 | tail -1
    echo "timer on"; exit 0 ;;
  uninstall)
    HOME="$real_home" systemctl --user disable --now spice-save.timer 2>&1 | tail -1
    rm -f "$ud/spice-save.service" "$ud/spice-save.timer"; HOME="$real_home" systemctl --user daemon-reload
    echo "timer off"; exit 0 ;;
esac

msg="${1:-Autosave: lab results $(date '+%F %H:%M')}"
n=0; while [ -f .git/index.lock ] && [ $n -lt 30 ]; do sleep 2; n=$((n+1)); done
git add -A 2>/dev/null

# files too large for GitHub
git diff --cached --name-only --diff-filter=AM -z | while IFS= read -r -d '' f; do
  if [ -f "$f" ] && [ "$(stat -c %s "$f")" -gt 47000000 ]; then git reset -q -- "$f"; say "left out (too large): $f"; fi
done

# nothing that looks like a credential leaves the machine
pat="$(mktemp)"; trap 'rm -f "$pat"' EXIT; chmod 600 "$pat"
python3 - > "$pat" 2>/dev/null <<'PY'
import sys
sys.path.insert(0, "tools")
try:
    import localkit
    vals = [localkit.admin_secret(), *localkit.team_keys().values()]
except Exception:
    vals = []
print("\n".join(v for v in vals if v and len(v) >= 6))
PY
{
  [ -s "$pat" ] && git grep --cached -l -F -f "$pat" 2>/dev/null
  git grep --cached -l -E 'BEGIN [A-Z ]*PRIVATE KEY|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|sk-[A-Za-z0-9_-]{32,}|xox[bap]-[A-Za-z0-9-]{20,}' 2>/dev/null
} | sort -u | while IFS= read -r f; do
  git reset -q -- "$f" 2>/dev/null; git rm -q --cached --ignore-unmatch -- "$f" > /dev/null 2>&1
  say "left out (looks like a credential inside): $f"
done

if git diff --cached --quiet; then echo "nothing new to save"; exit 0; fi
git commit -q -m "$msg" || { say "commit failed"; exit 1; }
if git push -q origin HEAD 2>/dev/null || { git pull -q --rebase origin "$(git branch --show-current)" && git push -q origin HEAD; }; then
  say "saved $(git rev-parse --short HEAD): $(git show --stat --format= HEAD | tail -1 | sed 's/^ *//')"
else
  say "committed $(git rev-parse --short HEAD) but the push failed (will go with the next save)"; exit 1
fi
