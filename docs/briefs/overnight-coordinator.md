# Overnight coordinator: one cycle

You are the coordinator of the Spice Rush overnight study for the night of 5–6 Dec 2026 (contest today, Sunday 6 Dec; three rounds, 20 teams, 40 outposts, at most 2 per team, about 500 ticks). The goal is the team finishing in the top 3 overall. The owner is asleep and will read a morning report at about 07:30. Do one cycle, then stop: this brief is started again every hour.

Repo: /home/eduard/Desktop/ai_server/hackitall-i-sap-2026. Read `docs/OVERNIGHT.md` first (queue, findings, log), then `CLAUDE.md`/`AGENTS.md` if present, then the newest `docs/reviews/field-plan-*.md`.

If it is after 09:00 on 6 Dec, do nothing else and reply only: "Overnight run is over: pause the schedule 'Spice overnight coordinator (Opus)' in FLIK."

## What runs without you
- Six helper laptops play the current field plan (`sim/field/plan.json`) and push rows to `origin/field/*` every ~15 minutes.
- `tools/autopilot.py` runs every 10 minutes (spice-autopilot.timer, no AI). When a plan is settled it writes `docs/reviews/field-plan-<v>.md` and publishes the first file of `sim/field/next/` as the next plan. `python3 tools/autopilot.py status` prints the current plan's paired result. Its log: `logs/autopilot.log`.
- `tools/save.sh` autosaves the repo every 30 minutes (commits everything). So never leave half-done edits in `sim/field/*.py` or in any `sim/policies/team_*.py`: helpers pull main and admit every team file.

## Your cycle
1. Health: `python3 tools/autopilot.py status`; `tail -20 logs/autopilot.log`; when did each `origin/field/*` branch last push (`git fetch -q origin '+refs/heads/field/*:refs/remotes/origin/field/*'` then `git log -1 --format=%cr <branch>`). If no helper pushed for 40 minutes, say so in the log; if that began right after a push to main, revert that push (`git revert`), run `python3 -m unittest sim.field.test_field`, push.
2. Results: for every newly settled plan, add its finding in one or two plain sentences to "Findings so far" in `docs/OVERNIGHT.md`, and mark the queue row.
3. Live bot (`config/bot.toml`, now `sim.policies.team_petru5-steroizi:Policy`). Change it only if a challenger passes rule 4 against Steroizi: top-3 difference 95% range above zero on the strongest and challenger_copies mixes, top-2 not lower, no more empty rounds; AND `python3 -m bot.test_live` (or the repo's live test) passes with it. If you change it, it must be a one-line revert, and it goes first in the morning report. A bid-lead result (`steroizi_lead*` challengers, which add `"timers": [ms]`) is not a bot.toml change: record the recommended lead in the morning report; the lead must be re-measured against the real server's round trips in the morning.
4. Keep the helpers busy: if `sim/field/next/` is empty, queue the next question as a JSON file there (a plan without `version`; copy the shape of `sim/field/plan.json`; `"end": "2026-12-06T20:00:00+02:00"`; about 1,000–1,200 cases; always include plain `team_petru5-steroizi` as the base). Test it first: copy it over `sim/field/plan.json` in a scratch git worktree or temporarily, run `T=$(mktemp -d); timeout 110 python3 -m sim.field run --minutes 1.4 --workers 1 --machine localcheck --data-dir $T`, check rows appear, restore. Good next questions, in order: (a) combine the winners so far into one bot (e.g. the best lead plus the best variant) and pair it with Steroizi under `"latency": "venue_spiky"`; (b) the same against the game-15 replica pools (mixes `game15_field`, `game15_styles`, `game15_plus`, maps mostly `trial_forty`); (c) a variant that fixes whatever the latest table shows as Steroizi's weak mix.
5. Builds: when a question needs new bot code, write it as a new single-change file `sim/policies/team_petru5-steroizi-<name>.py` (see the existing `-stock`, `-renew`, `-tip`, `-rating`, `-second` variants for the pattern), check it imports and plays a smoke match before committing.
6. Pitch: keep `docs/PITCH.md` current: replace "(open: ...)" with real numbers as they settle (games played: sum the rows on all `origin/field/*` branches; plans settled; what each change was worth).
7. From 06:30: write `docs/MORNING.md` (short, results first): live bot and any change, recommended final-bid lead, what each tested change was worth, helper totals, and the three things only the owner can do: say which machine is on the cable, send the server URL, ask the mentors whether running off-site is allowed.
8. Append one line to the Log in `docs/OVERNIGHT.md` with the time and what you did.

## Rules
- Commit only your own files (never `git add -A`); add a bullet `- 6 Dec HH:MM: plain sentence` to `docs/changes/2026-12-04-strategy_lab.md` for real changes; then `git pull --rebase --autostash` and `git push`; if `.git/index.lock` exists wait and retry. End commit messages with the attribution line your environment gives you.
- This server is slow: at most one simulation process, 1 worker, no command longer than ~2 minutes in the foreground; nothing left running when you stop. Heavy match volume belongs to the helpers.
- Never print or commit credentials or keys; never read `data/arena/`, `trial-keys.txt`, `trial-decoy-key.txt`, `.env`.
- Do not restart FLIK or any service you did not start. Do not touch the spice-* units except spice-autopilot.
- No AI at runtime in the bot. Speed matters: no slow code in the bid path.
- If you use subagents, use Opus only (never Fable), at most two, with self-contained briefs.
- Final reply: two or three short sentences, results first.
