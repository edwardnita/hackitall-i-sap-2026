# Windows laptops: the lid

How to join, what it does and how to stop: [JOIN.md](JOIN.md). `pc-atlas.bat` is the same starter as `join.bat`.

While it runs, the starter stops Windows from going to sleep by itself; the screen may still turn off. That does not cover the lid: a laptop sleeps when the lid closes, unless the lid setting says "do nothing". Keeping the lid open with the screen off is the simplest way.

To run with the lid closed, plugged in (PowerShell; run it as administrator if it answers "access denied"):

```
powercfg /setacvalueindex SCHEME_CURRENT SUB_BUTTONS LIDACTION 0
powercfg /setactive SCHEME_CURRENT
```

To put it back afterwards (sleep when the lid closes):

```
powercfg /setacvalueindex SCHEME_CURRENT SUB_BUTTONS LIDACTION 1
powercfg /setactive SCHEME_CURRENT
```

Heat: ten hours at full load with the lid closed is harder on a laptop than with it open, because many models push warm air out past the keyboard and the hinge. With the lid closed: charger in, hard flat surface, vents free, and fewer processes (`join.bat --gentle`, or `join.bat --workers 8`). On a computer managed by an employer, changing power settings and running it this way needs its IT team's approval first.

## What leaves the computer

Every two minutes the starter publishes only the contents of `data/atlas-pc/` (results, plans, progress) to the GitHub branch `machine/<name>`, where the name is the computer's name plus a short id. Files over 45 MB and files that look like they contain credentials stay local. It fetches the other machines' copies into `data/atlas-in/`. If the GitHub account may not push to the repo, it keeps computing, keeps the results locally and tries again every 30 minutes.
