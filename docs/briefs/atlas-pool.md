# Brief: from one helper PC to a pool of teammates' machines

HackItAll SAP 2026, game **The Spice Rush**. A job before you built the transport between machines from `docs/briefs/atlas-sync.md` (read it, then `tools/atlas_sync.py`, its tests, `tools/pc_atlas.py`, `pc-atlas.bat`, `docs/PC-ATLAS.md`, and `logs/codex-atlas-sync.last.md` for what it reported). Read section 6 of `docs/briefs/atlas-build.md` too: the atlas now expects **any number of helpers**.

The owner's decision since then: the whole team lends computers for tonight's run. Teammates with Windows PCs, a Mac Mini, perhaps a rented Linux server; 2 to 8 machines that come and go. Joining must be one pasted command and nothing to configure, no AI, and the only thing a helper ever writes is its own `machine/<name>` branch in this GitHub repo.

## Build

### 1. Starters for every system

- `join.sh` (macOS and Linux, bash, executable bit set): `git pull --ff-only`; install `uv` with its documented installer if missing (`curl -LsSf https://astral.sh/uv/install.sh | sh`, then add `~/.local/bin` to PATH for this run); `uv run --quiet --no-project --python 3.12 python tools/pc_atlas.py "$@"`.
- `join.bat`: the Windows twin, same content as `pc-atlas.bat` (keep `pc-atlas.bat`, the owner already has that name).
- `tools/pc_atlas.py`: on macOS keep the machine awake while it runs (`caffeinate -i -s -w <our pid>` as a child; nothing if `caffeinate` is missing), on Linux use `systemd-inhibit` only if it exists and works without a password, otherwise just say that sleep is not blocked. The Windows part stays. Everything else it does stays.
- Default processes: all cores but one; `--workers N` overrides. Add `--gentle` (half the cores, and lowest priority: `os.nice(19)` on Unix, `BELOW_NORMAL_PRIORITY_CLASS` for the children on Windows) for someone who wants to keep using the computer.

### 2. Many machines, safely

- **Names.** Two teammates may have the same host name. A machine's name is the sanitised host name plus a 4-character id made once and kept in a small file inside `.git/` (so it survives restarts and never gets committed). `--machine NAME` still overrides. The server stays `server`.
- **What a mirror may contain.** Branches are written by other people's machines: when mirroring, accept only regular files (no symlinks, no submodules, no executable bit carried over), only paths that stay inside the machine's folder after normalising (no `..`, no absolute paths, no drive letters, no names that are reserved or illegal on Windows: skip those files and say so), at most 2 GB and 5,000 files per machine (beyond that: skip and say so). Mirrored files are never executed or imported by anything you write.
- **Many branches.** Fetch all `machine/*` branches in one `git fetch`; a branch that disappears removes nothing locally (keep the last copy, mark it stale in a small state file). Default `--every 120`. Fifteen machines must not make a round take longer than a few seconds when nothing changed.
- **Push without rights.** A teammate who was not given access to the repo cannot push. Detect that on the first publish and print, once, exactly what to tell the owner ("ask the owner to add your GitHub account to the repo"), and keep computing: the helper still follows the plans it can read.
- Tests (extend the existing test file): four clones publishing and fetching at once; two clones with the same host name get different names; a hostile branch (a symlink, `../x`, an absolute path, a 50 MB file, a file named `CON.json`) is mirrored without those entries and without touching anything outside the in-dir; a clone without push rights (make origin's hooks reject it) keeps fetching.

### 3. The progress page

- `tools/dashboard.py` and `index.html`: the "Machines" section lists every machine (server first, then by matches played), each with processes, matches a second, share of the current stage, last heard from; and one total line above them: machines alive, processes, matches a second together, and how many times faster than the server alone that is. Machines not heard from for 15 minutes go to a quiet "left" line at the end. Still hidden while no status file exists. Phone width first; check as the earlier brief says (port 18131, screenshots to `logs/sync-shots/`).

### 4. One page for teammates: `docs/JOIN.md`

Plain words, short, no AI vocabulary. What it is (your computer plays simulated matches for the team tonight; no AI, no keys, no game server; it only reads the repo and writes its results to its own branch). The one command per system, to paste in PowerShell (Windows) or Terminal (macOS, Linux): clone into the home folder if not there yet, enter the folder, start the script. What it needs: Git, a GitHub account that the owner added to the repo, a charger. What it does to the machine: installs `uv` if missing (which fetches Python 3.12 into its own folder), uses all cores but one until the hours are over (default 10) or the window is closed, blocks sleep while it runs. Laptops: a closed lid stops it unless the lid setting is changed (link to `docs/PC-ATLAS.md` for Windows; on a MacBook keep the lid open); heat: hard surface, vents free, or `--gentle`. A computer managed by an employer: ask its IT team first. How to stop (close the window) and how to remove everything afterwards (delete the folder; `uv` can stay or be removed with its own uninstall command, which you give). Fold `docs/PC-ATLAS.md` into it where they overlap, keeping that file as the Windows lid note.

## Rules for you

- About 60 minutes. Other jobs are running on all cores: keep CPU and memory use low. All git experiments happen in temporary clones, never in this repo: do not commit, push, fetch or create branches here. Do not edit anything under `sim/`, `docs/briefs/`, `docs/STRATEGY.md`, `docs/API-AND-DATA.md`, `tools/night.sh`, `tools/lab_loop.sh`, `tools/save.sh` or `tools/pc_ready_job.sh`. No credentials, real people's names, host names or e-mail addresses in any file. `python3 -m unittest tools.test_atlas_sync` must pass when you finish; if you run out of time, leave the tests passing rather than a feature half-added.
- Final message: what works and was tested, what could not be tested here (Windows, macOS), and the exact command per system.
