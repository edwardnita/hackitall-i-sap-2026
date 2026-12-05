#!/usr/bin/env bash
# Bot challenge pickup (timer spice-challenge, every 10 minutes). For every branch bot/<nick> on GitHub, copy only
#   sim/policies/team_m_<nick>.py  and  docs/reviews/teams/m_<nick>.md
# into this working tree when they changed. Branches are never checked out or merged, and nothing else from them
# is run or copied. A bot file that fails the field study's source check is not copied. The field study admits
# the new bots on its next chunk; autosave commits them. Then the scoreboard is refreshed.
set -u
cd "$(dirname "$0")/.." || exit 1
log=logs/challenge.log
mkdir -p logs
say() { echo "$(date '+%F %T') $*" >> "$log"; }

timeout 120 git fetch -q --prune origin '+refs/heads/bot/*:refs/remotes/origin/bot/*' 2>> "$log" || say "fetch failed"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
for ref in $(git for-each-ref --format='%(refname:strip=3)' 'refs/remotes/origin/bot/'); do
  nick=${ref#bot/}
  if ! [[ "$nick" =~ ^[a-z0-9]{1,20}$ ]]; then say "skipped branch bot/$nick: nickname must be a-z0-9, at most 20"; continue; fi
  bot="sim/policies/team_m_$nick.py"
  note="docs/reviews/teams/m_$nick.md"
  if git show "origin/bot/$nick:$bot" > "$tmp/bot.py" 2>/dev/null; then
    if [ "$(stat -c %s "$tmp/bot.py")" -gt 300000 ]; then
      say "rejected $bot: larger than 300 KB"
    elif ! cmp -s "$tmp/bot.py" "$bot"; then
      reasons=$(python3 -I -c 'import sys; sys.path.insert(0, sys.argv[2]); from sim.field.admit import static_check; print("; ".join(static_check(open(sys.argv[1], encoding="utf-8-sig").read())))' "$tmp/bot.py" "$PWD" 2>&1)
      if [ -z "$reasons" ]; then
        cp "$tmp/bot.py" "$bot.tmp" && mv "$bot.tmp" "$bot" && say "updated $bot from bot/$nick ($(git rev-parse --short "origin/bot/$nick"))"
      else
        say "rejected $bot from bot/$nick: $reasons"
      fi
    fi
  else
    say "branch bot/$nick has no $bot"
  fi
  if git show "origin/bot/$nick:$note" > "$tmp/note.md" 2>/dev/null && ! cmp -s "$tmp/note.md" "$note"; then
    mkdir -p docs/reviews/teams && head -c 20000 "$tmp/note.md" > "$note"
  fi
done
timeout 120 nice -n 5 python3 tools/bot_scoreboard.py >> "$log" 2>&1 || say "scoreboard failed"
# Seat new or changed teammate bots in the arena between games (keys stay in data/arena).
timeout 300 python3 tools/arena.py house sync >> "$log" 2>&1 || say "arena seating failed"
