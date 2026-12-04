# The Windows PC as a second machine for the atlas

Start `pc-atlas.bat` (double-click, or from PowerShell). It waits until the server has published the atlas, then computes for 10 hours on all cores but one into `data/atlas-pc/`. No AI, no keys, no game server. Close the window to stop; start it again to carry on.

## Sleep and the lid

While it runs, the script stops Windows from going to sleep by itself; the screen may still turn off. That does not cover the lid: a laptop sleeps when the lid closes, unless the lid setting says "do nothing".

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

Heat: ten hours at full load with the lid closed is harder on a laptop than with it open, because many models push warm air out past the keyboard and the hinge. Open lid with the screen off is the safer way. With the lid closed: charger in, hard flat surface, vents free, and fewer processes (`pc-atlas.bat --workers 8`, for example). On a PC managed by a company, changing power settings and running it this way needs the tech team's approval first.

## Options

`pc-atlas.bat --hours 6 --workers 12`: hours of computing in total, and how many processes.

## Results

Every five minutes the PC publishes only the contents of `data/atlas-pc/` to the GitHub branch `machine/pc`. This includes results, plans and progress. Files over 45 MB and files that look like they contain credentials stay local.

The server reads the PC’s copy in `data/atlas-in/pc/`. The PC receives the server’s plans and results in `data/atlas-in/server/`. The starter tries one final sync when the run ends. If Git needs sign-in, the PC keeps computing and saves its results locally.
