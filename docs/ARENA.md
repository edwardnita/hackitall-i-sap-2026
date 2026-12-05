# Practice arena

The organisers' game server (kit HEAD, rebuilt 5 Dec) runs on our server as the unit `spice-arena`
(`data/arena`, git-ignored; port 4700). On the tailnet it is at `https://eduard-server.tail0465d3.ts.net:10020`.

- Watch: `/player/index.html`, connect with the kit's Spectator key (in the kit README).
- Watch with speed buttons: `/watch/` (unit `spice-watch`, tools/arena_watch.py). 1×/2×/4×/10× set the tick interval; the admin secret stays on the server. The server tops out near 2 ticks/s with 20 bots, so 4× and 10× only help on small fields.
- Our strategies sit at the table as house bots on the server (the live bot `bot/` with that policy):
  `python3 tools/arena.py house add proven_2`, or for a teammate's file
  `python3 tools/arena.py house add team_x --policy sim.policies.team_x:Policy`.
- A bot from a laptop on the tailnet joins with a free demo team key from the kit README:
  `GAME_URL=https://eduard-server.tail0465d3.ts.net:10020 TEAM_API_KEY=<DEMO_TEAM_KEY> python3 -m bot.main --config <its toml>`
  (or any other client pointed at that URL).
- Seats: `python3 tools/arena.py status`. Cup of three rounds with every connected bot, net worth summed
  by the kit's competition classification:
  `python3 tools/arena.py cup --rounds 3 --tick-ms 1000 --ticks 300 --lot-s 5`.
- The admin secret is in `data/arena/admin.env` and is never printed or committed.
