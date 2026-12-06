# Contest day: primary and standby

One computer plays (the primary, on Ethernet). A second one waits and plays only if the primary goes silent. They never play at the same time on the team key. No Tailscale and no open ports: both only need to reach GitHub and the game server.

## Start

On the primary (start it first):

    cd hackitall-i-sap-2026 && ./live.sh primary

On the standby laptop:

    cd hackitall-i-sap-2026 && ./live.sh standby

The first start on each computer asks for the game server URL and the team key and keeps them in `.env` (not committed). It then checks both with two read requests before doing anything. Delete `.env` to enter new ones.

## What happens

- The primary pushes a heartbeat to the branch `live/primary` every 10 s and runs the live bot (`config/bot.toml`, restarted by `bot.supervisor` if it crashes). On a Mac it keeps the computer awake while it runs; keep the lid open and the charger in.
- If the primary cannot push a heartbeat for 45 s (its internet is down), it stops its own bot.
- If the standby sees no new heartbeat for 60 s, and it can reach GitHub and the game server itself, it records a takeover on `live/takeover`, waits 15 s and starts the bot. A takeover leaves at most about 80 s without a bot.
- While the takeover exists, the primary keeps its bot stopped, even after its internet comes back.
- Ctrl+C on the primary hands over at once. Ctrl+C on the standby stops its bot and clears the takeover, so the primary resumes within 10 s (`./live.sh reset` clears a leftover takeover).
- To stop everything: stop the standby first, then the primary.
- When the bot finishes its games, the primary tells the standby to stand down.

## Before the contest

- Stop the field study (`join.sh`) on both computers: it competes for CPU and network.
- Check that the contest server answers from the primary's network. If the server lives only on the venue network, the primary must be at the venue.
