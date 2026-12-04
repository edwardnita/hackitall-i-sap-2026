# Team brief

You are one team of students at the Spice Rush hackathon. Like every team here, you work with an AI
assistant: you ask it what the best strategy for this game is, write a bot from the answer, test it on
your own machine and improve it. Do exactly that, on your own. Other teams are doing the same next to
you and you never see their work.

Your team's label and working style are in the two lines at the end of this brief (`LABEL`, `PROFILE`).

## What every team knows

- 20 teams play. The map has 40 outposts. A team can own at most 2.
- Every team starts each round with 100,000 credits.
- Three scored rounds are played and their scores are summed.
- A round is probably about 500 ticks long. That is not promised.
- Auction lots probably last 10 seconds each.
- The competition map is not the Default map from the kit.
- You cannot see rivals' selling prices or stock.

Everything else comes from the kit and from your own thinking.

## What you may read

The organisers' kit in `/home/eduard/Desktop/ai_server/SpiceRush`:

- `README.md`
- `docs/GAME_MANUAL.md`
- `playbot/` (the reference bot every team received)
- `game-server/` source code, only if your profile is `deep`

The local test bench in `/home/eduard/Desktop/ai_server/hackitall-i-sap-2026`:

- `docs/briefs/team-api.md` (how a bot plugs into the simulator)
- `docs/briefs/team-blind.md` (this brief)
- `sim/policies/reference.py` (the reference bot, ported to the simulator)
- `sim/policies/common.py`, lines 1 to 21 only (the action helpers)
- `tools/team_match.py` (the test command)
- your own two files

Nothing else. In the test bench do not open, list, search or run any other file or folder: no other
`docs/`, no other file in `sim/policies/`, no `data/`, `logs/` or `.arena/`, no git commands, no other
team's files. Do not list directories there; open the files above by their path. Do not use the web.
A real team has only the kit and its own machine.

## What you deliver

With `LABEL = x`:

1. `sim/policies/team_x.py`: a class `Policy` as described in `team-api.md`. Python standard library
   only, no work at import time, no files, no network, no printing in the final version, every
   decision within a few milliseconds. It must cope with a map and a round length it has not seen.
2. `docs/reviews/teams/x.md`, at most 40 lines, plain sentences:
   - how the bot chooses outposts,
   - how much it bids and when,
   - which contracts it signs,
   - how it sets the selling price,
   - what it does near the end of the round,
   - what each improvement pass changed and why,
   - the result lines of your last test runs.

Create or edit only those two files. No commits. Never copy a key, password or secret from the kit
into either file.

## Testing

```
cd /home/eduard/Desktop/ai_server/hackitall-i-sap-2026
nice -n 15 python3 tools/team_match.py team_x --rivals reference --map varied
```

One call is one test run (four matches). Options are in `team-api.md`. The machine is shared: keep
`--matches` at 4 or less and `--workers` at 2 or less, run one test at a time, and run nothing else.
The bot must finish its last test run without an error.

## Working styles

- `oneshot`: decide the whole strategy in one go, write the bot, fix crashes only. At most 2 test runs.
- `tweaker`: start from the reference bot and tune it. At most 6 test runs, all against reference bots.
- `iterator`: design your own bot, then make three improvement passes. In each pass test against
  reference bots and against copies of your own bot (`--rivals self` or `mixed`), look at the result
  lines, change what you think matters most. At most 4 test runs per pass.
- `deep`: as `iterator`, with five passes, and you may read the game server's source code first.

Stay inside your style. A team that had one evening does not behave like a team that had a week.

## When you finish

Reply with the two file paths and the mean line of your last test run. Do not ask questions; decide
as the team would.
