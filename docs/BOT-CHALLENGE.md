# Bot challenge: beat the server's bot

Saturday task for the team. Build your own Spice Rush bot with your own ideas and try to finish ahead of the bot the server is building. Every bot you send plays in the server's field study against our best bots, and the scoreboard shows who finished ahead of whom. Good ideas go into the Sunday bot. Suggested deadline: **Saturday 22:00**.

## What every team knows

- 20 teams play. The map has 40 outposts. A team can own at most 2.
- Every team starts each round with 100,000 credits.
- Three scored rounds are played and their scores are summed.
- A round is probably about 500 ticks long. That is not promised.
- Auction lots probably last 10 seconds each.
- The competition map is not the Default map from the kit.
- You cannot see rivals' selling prices or stock.

Rules of the game: the organisers' kit (`docs/GAME_MANUAL.md`). For your own ideas, skip `docs/STRATEGY.md` and `docs/reviews/` until your bot is done. You're allowed to read them, but they will pull you towards our answer.

## Your bot

- One file: `sim/policies/team_m_<nickname>.py` with a class `Policy`. The nickname is lowercase letters and digits only, up to 20 characters. Any nickname works, it doesn't have to be your name.
- How it plugs in: `docs/briefs/team-api.md`. Start from `sim/policies/reference.py`. The action helpers are in `sim/policies/common.py`.
- Python standard library only (no `os`, `sys`, files, network, threads or printing). Every decision must take a few milliseconds at most. The bot must cope with maps and round lengths it hasn't seen.
- Optional: `docs/reviews/teams/m_<nickname>.md`, at most 40 lines: how it picks outposts, bids, signs contracts and prices.

## Test it on your computer

```
d=~/hackitall-i-sap-2026; [ -d "$d" ] || git clone https://github.com/OWNER/hackitall-i-sap-2026.git "$d"; cd "$d"
python3 tools/team_match.py team_m_<nickname> --rivals reference --map varied
python3 tools/team_match.py team_m_<nickname> --rivals house --map varied --matches 4
```

`--rivals house` seats you against our own bots and the three strongest bots written so far. The last lines compare your net worth with theirs. The other options are `reference`, `self` (19 copies of your bot) and `mixed`. Using the same `--seed` replays the same matches, so you can compare two versions of your bot fairly. Replace `OWNER` as in `docs/JOIN.md`.

## Send it

```
git checkout -b bot/<nickname>
git add sim/policies/team_m_<nickname>.py        # plus docs/reviews/teams/m_<nickname>.md if you wrote one
git commit -m "Bot <nickname>" && git push -u origin bot/<nickname>
```

Push again whenever you improve it. Within about 10 minutes the server checks your file (standard library only, a class `Policy`) and adds it to the field study. Only your bot file and your note are taken from the branch.

## Scoreboard

`docs/reviews/bot-challenge.md` on GitHub, refreshed every 10 minutes. It shows each bot's mean rank, how often it reaches the top 7, and how often it finished ahead of each of our bots. If your bot doesn't appear after 20 minutes, ask the owner: the server logs why a file was turned down.
