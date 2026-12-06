# Contest day commands

Run everything from the repository folder on the venue laptop: `cd hackitall-i-sap-2026`.

## Normal setup (home MacBook plays, venue laptop is the backup)

```
git pull && rm -f .env && ./live.sh standby
```

Enter the contest server URL and the team key when asked. Leave this terminal open: it is the backup.
If the MacBook goes silent for 60 s, the laptop starts the bot itself 15 s later (about 80 s at most without a bot).

## Check who is playing

```
./live.sh status
```

## Switch to the venue laptop now (MacBook connected but misbehaving)

1. `./live.sh pause` (stops the MacBook's bot)
2. Ctrl+C on the standby terminal
3. `./run.sh` (plays from this laptop with the URL and key saved in `.env`)

If GitHub or git does not work: only `./run.sh`, after you are sure the MacBook's bot has stopped.

## Give the game back to the MacBook

Stop the laptop's bot (Ctrl+C), then:

```
./live.sh reset
```

## Restart the MacBook's bot with the latest code

```
./live.sh restart
```

## Rule

Never two bots on the same team key at once. Stop one before starting the other.
