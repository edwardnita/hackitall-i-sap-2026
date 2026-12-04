# Brief: the transport between machines (results and plans travel over git)

HackItAll SAP 2026, game **The Spice Rush**. Tonight a long no-AI computation, the strategy atlas (`python3 -m sim.atlas run`, being built by another job from `docs/briefs/atlas-build.md`: read its section 6, "Several machines, one run"), runs on this Linux server and, as a helper, on the owner's Windows 11 PC. Each machine writes results, plans and a `status.json` into its own data dir (server: `data/atlas`, PC: `data/atlas-pc`) and reads the other machines' dirs as read-only copies under `data/atlas-in/<machine>/`. **You build what keeps those copies fresh**, and you show the machines on the progress page. You do not build or change the atlas.

The only channel both machines have is this repo's GitHub remote (the PC cannot be reached from the server; the PC can pull and push). So: each machine publishes its data dir on its own branch `machine/<name>`, and mirrors every other `machine/*` branch into `data/atlas-in/<name>/`.

Read first: `tools/pc_atlas.py`, `pc-atlas.bat`, `docs/PC-ATLAS.md`, `tools/pc_ready_job.sh`, `tools/save.sh` (how this repo pushes, and its check that nothing looking like a credential leaves the machine), `tools/dashboard.py`, `index.html`.

## Build

### 1. `tools/atlas_sync.py` (Python 3.12 stdlib, the same file on Linux and Windows)

    python tools/atlas_sync.py once  --data-dir DIR [--machine NAME] [--in-dir data/atlas-in] [--no-publish] [--no-fetch]
    python tools/atlas_sync.py loop  --data-dir DIR [--machine NAME] [--every 300] ...

- **Publish.** The current contents of the data dir become a commit on `machine/<name>` (parent: that branch's previous commit when known, so only new data travels), pushed to `origin`. Do it with git plumbing and a private index file (`GIT_INDEX_FILE` inside `.git/`): the working tree, the normal index, the checked-out branch and `main` must not change in any way, and it must work while another process appends to the files (publish what is there; a half-written last line is the reader's business) and while `git pull` or a commit happens on `main`. The data dir may be git-ignored: add by force. Leave out any file above 45 MB (say so in the status line). Nothing outside the data dir is ever published. Name: `--machine`, else the host name, lower case, only `a-z0-9-`.
- **Fetch.** `git fetch` of `refs/heads/machine/*`; every such branch except our own is mirrored into `<in-dir>/<name>/`: only files whose blob changed are rewritten (keep the blob ids in a small state file under `.git/` or the in-dir), each written to a temporary name in the same folder and moved into place with `os.replace`, files that left the branch are removed. A reader must never see a half-copied file.
- **Loop.** Publish and fetch every `--every` seconds, for ever. No network, a rejected push, a locked index, a branch rewritten on the remote, git asking for a password (never hang on a prompt: `GIT_TERMINAL_PROMPT=0`, timeouts on every git call): log one line, try again next round, never exit. One line per round to `logs/sync.status` (time, what was published and fetched, sizes, or the error in plain words), the file kept under 200 lines.
- Windows: `subprocess` without a shell, `git` from PATH, posix paths towards git and `pathlib` on disk, no symlinks, `encoding="utf-8"` everywhere, no Unix-only modules.
- `python3 -m unittest tools.test_atlas_sync` (or a test file next to it): builds a bare repo as "origin" and two clones in a temporary folder, and checks: both publish and fetch and end with identical mirrors; append, rotate, delete a file → the mirror follows; a second publish sends only the new data (count objects); origin unreachable for one round → the loop goes on and catches up; a file above the size limit is left out; `git status --porcelain`, `HEAD` and the normal index of each clone are byte-identical before and after; two publishes of the same machine racing do not corrupt the branch.

### 2. The PC's starter, `tools/pc_atlas.py` (edit it)

- After the go-ahead (`pc-atlas.ready`), start `atlas_sync.py loop --data-dir <its data dir>` as a child process next to the atlas run, restart it if it dies, stop it at the end, and run one last `once` after the atlas finishes so the final results leave the PC. If the first publish fails because the PC may not push (no sign-in), say so once in clear words ("the results stay on this PC; the server will collect them later") and carry on.
- Exit code 75 from the atlas means "newer code needed": pull and restart at once, not counted as a crash.
- Keep everything else it does (waiting for the go-ahead, the hours counted across restarts, the sleep block, the lid note, `extra_args` from the ready file).
- Update `docs/PC-ATLAS.md` in a few plain lines: what travels where, and that nothing but the data dir leaves the PC.

### 3. The server side

- A unit file text is not yours to install. Instead make sure this works as the server's command: `python3 tools/atlas_sync.py loop --data-dir data/atlas --machine server --every 300` (the strategist installs it as the user unit `spice-sync`, which starts once `logs/night/atlas-build.ok` exists).

### 4. The progress page: `tools/dashboard.py` and `index.html`

- `dashboard.py` (run once a minute by a timer; it must never fail: wrap your part) adds `machines` to `logs/dashboard.json`: one entry for `data/atlas/status.json` and one per `data/atlas-in/*/status.json`, with machine, role, workers, stage, matches, matches per second, share of the current stage's finished units that this machine played, and how long ago it was last heard from (alive = under 15 minutes); plus the last line of `logs/sync.status`.
- `index.html`: a small section "Machines" in the page's existing look (same cards, type sizes and colours; no small label above the heading; phone width 360 px first): one row per machine with those numbers in plain words ("Windows PC: 14 processes, 31 matches a second, played 62% of this stage, heard from 2 minutes ago"), and a clear "not heard from for 40 minutes" state. Hidden while no status file exists.
- Check: `python3 tools/dashboard.py` runs clean with no status files, with one, and with two (make sample files in a temporary data dir, not in `data/atlas`), and the page renders at 390×844 and 1280×800 (`/usr/bin/google-chrome --headless=new --screenshot`, a throwaway static server on port 18130 that you stop afterwards; screenshots to `logs/sync-shots/`).

## Rules for you

- About 75 minutes. Other jobs are running on all cores: keep CPU and memory use low (under 1 GB). All git experiments happen in temporary clones, never in this repo: do not commit, push, fetch or create branches here. Do not edit anything under `sim/`, `docs/briefs/`, `docs/STRATEGY.md`, `docs/API-AND-DATA.md`, `tools/night.sh`, `tools/lab_loop.sh`, `tools/save.sh` or `tools/pc_ready_job.sh`. No credentials, host names of real people or e-mail addresses in any file.
- Final message: what works and was tested, what could not be tested here (Windows), and the exact commands for the server and the PC.
