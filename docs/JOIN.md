# Lend your computer to the team tonight

Tonight the team's server works out which strategy to play on Sunday by playing many thousands of simulated matches. Your computer can play some of them, and the more computers join, the more the server can test before morning.

There is no AI, no key and no game server involved. The script only reads this repo and writes its results to its own branch here, `machine/<your computer's name>`. Nothing else leaves your computer.

## What you need

- **Git.** Windows: install it from git-scm.com. macOS: if `git` is missing, run `xcode-select --install` once. Linux: from your package manager.
- **A GitHub account that the owner added to this repo.** Ask the owner before you start.
- **The charger**, plugged in.

## Start it

Paste one line: in **PowerShell** on Windows, in **Terminal** on macOS and Linux. The first time it copies the repo into your home folder; after that the same line just starts it again. Replace `OWNER` with the account name in this repo's GitHub address, or ask the owner for the finished line.

Windows (PowerShell):

```
$d="$HOME\hackitall-i-sap-2026"; if (!(Test-Path $d)) { git clone https://github.com/OWNER/hackitall-i-sap-2026.git $d }; cd $d; .\join.bat
```

macOS and Linux (Terminal):

```
d=~/hackitall-i-sap-2026; [ -d "$d" ] || git clone https://github.com/OWNER/hackitall-i-sap-2026.git "$d"; cd "$d" && ./join.sh
```

The first time, Git asks you to sign in to GitHub (on Windows a browser window opens). On macOS and Linux, if Git asks for a user name and password: GitHub does not take your password there. Install the GitHub CLI (cli.github.com, or `brew install gh`), run `gh auth login` and answer GitHub.com, HTTPS, and yes to signing in Git, then paste the line again. If you already use SSH keys with GitHub, use `git@github.com:OWNER/hackitall-i-sap-2026.git` as the address instead.

Then leave the window open. Until the server gives the go-ahead it says it is waiting; that is normal.

## What it does to your computer

- Installs `uv` if it is missing: a small program that fetches Python 3.12 into its own folder. No administrator rights, nothing else is installed or changed.
- Uses all cores but one until the hours are over (10 by default) or you close the window. The computer gets warm and the fan gets loud.
- Keeps the computer from going to sleep while it runs (Windows, macOS, and Linux where the system allows it). The screen may still turn off; that is fine.
- Every two minutes it sends its new results to its branch and fetches the other machines' results and plans into `data/atlas-in/`. Nothing it fetches is ever run. Files over 45 MB, and anything that looks like a password or key, stay on your computer.

Options go at the end of the line, after `join.bat` or `./join.sh`:

- `--gentle`: half the cores at the lowest priority, if you want to keep using the computer.
- `--hours 6`: stop after 6 hours of computing. `--workers 4`: exactly 4 processes.
- `--second`: play the second atlas instead of the first (it waits for its own go-ahead and keeps its own hours). Results go to the branch `atlas2/<name>`.
  Windows: `.\join.bat --second`. macOS and Linux: `./join.sh --second`.

## Laptops

- **A closed lid stops it.** Keep the lid open; the screen can go dark. On Windows you can change what the lid does: [PC-ATLAS.md](PC-ATLAS.md). On a MacBook, keep the lid open.
- **Heat:** a hard, flat surface (not a bed or a sofa), vents free, charger in. If it gets too hot, close the window and start it again with `--gentle`.

## A computer from your employer

Ask its IT team first. Do not change its power settings or run this on it without their approval.

## Stop and carry on

Close the window (or press Ctrl+C). Paste the same line again to carry on: it remembers how many hours it has already done.

If it says it **may not publish its results**, your GitHub account is not on the repo yet: tell the owner. It keeps computing meanwhile and sends the results once it is allowed.
If it says **Giving up**, send the owner a photo of the window.

## Remove everything afterwards

**Keep the folder until the owner says the results are collected.** The detailed results of every match stay on your computer, in `data/` inside it, and are gathered after the night (they can take a few GB; the script stops writing them if the disk gets close to full).

After that, delete the folder `hackitall-i-sap-2026` in your home folder. That is all the script leaves, apart from `uv`.

`uv` can stay. To remove it (only if this script installed it), these are uv's own uninstall steps:

- macOS and Linux: `uv cache clean; rm -r "$(uv python dir)" "$(uv tool dir)"; rm ~/.local/bin/uv ~/.local/bin/uvx`
- Windows (PowerShell): `uv cache clean; rm -r "$(uv python dir)"; rm -r "$(uv tool dir)"; rm $HOME\.local\bin\uv*.exe`
