# Brief: build and hand over the overnight field study (Codex job, 4–5 Dec 2026)

Repo: /home/eduard/Desktop/ai_server/hackitall-i-sap-2026 (Python stdlib simulator of The Spice Rush). Read
`CLAUDE.md`, `docs/reviews/strategy-base.md` (top part), `sim/atlas2/unit.sh`, `sim/tournament.py`,
`sim/gauntlet.py`, `sim/mapgen.py`, `sim/policies/__init__.py`, `tools/pc_queue.py`, `docs/briefs/team-api.md`.
A previous builder started `sim/field/` (`__init__.py`, `admit.py`): read and continue them, do not start over.

## Hard rules
- Do NOT call systemctl / systemd-run and do not start long background processes. A guard timer on the server
  (`tools/overnight_guard.sh`, every 10 min) starts `sim/field/unit.sh run` as the unit `spice-field` with
  Restart=always as soon as the file `sim/field/unit.sh` exists and `bash -n` accepts it. So write `unit.sh`
  LAST, only when `python3 -m sim.field run --minutes 1 ...` and `python3 -m sim.field report` both work.
- Do NOT touch: `tools/pc_queue.py`, `tools/pc_atlas.py`, `join.sh`, `join.bat`, `FAMILIES` in `sim/mapgen.py`,
  `sim/atlas/`, `sim/atlas2/`, any `sim/policies/team_*.py`, `docs/reviews/teams/`, running scripts.
- Atlas 1 (`python3 -m sim.atlas`, 8 workers) runs until about 04:40: your tests use at most 2 workers, `nice -n 15`.
- Commits: you may `git add` your own files and commit (message ends with `Co-Authored-By: Codex <noreply@openai.com>`);
  the server autosave commits and pushes everything every 30 minutes anyway. If `.git/index.lock` exists, wait.
- No credentials anywhere; no people's names in docs.

## Laptop contract (fixed; read tools/pc_queue.py)
A laptop runs, each cycle: `git pull`, read `sim/field/queue.json`, run its first job as
`python -m <module> <args...> --workers N --machine NAME --data-dir <data_dir>`, then publish `<data_dir>` on branch
`<branch><NAME>`. Format: `{"end": "2026-12-05T06:30:00+02:00", "jobs": [{"module": "sim.field", "args": ["run",
"--minutes", "15"], "data_dir": "data/field-pc", "branch": "field/"}]}`. Empty `jobs` = laptops idle. YOU set the job
once `run` is tested. So `python -m sim.field run` accepts `--minutes --workers --machine --data-dir`, is resumable,
exits 0 when its time is up or every quota is met (at once when nothing is left), never duplicates another machine's
cases (case ids from plan + per-machine seed, like `case_seed_for` in tools/pc_atlas.py), Python 3.12 stdlib only,
spawn-safe pools (`if __name__ == "__main__":`), works on macOS/Windows/Linux.

## What to build (in this order; get step 1 running before polishing)
1. Runner + plan + `sim/field/unit.sh`.
   - `sim/field/plan.json` with a `version`; every result row records plan version and a hash of each team bot file
     used (team bots may still be rewritten tonight; new `team_*.py` files appear until about 01:00 — re-scan at each
     chunk start).
   - Challengers (ours): `ours_v2` (baseline), `ours_atlas2` (champion), "v2 + three changes" and the consensus genome
     described in docs/reviews/strategy-base.md (find how they are expressed in sim/atlas2), plus the 2–3 best proven
     finalists (`sim/atlas2/finalists.json`). Paired design: every challenger plays the SAME case (map, rivals,
     seeds, seat), so differences are paired.
   - Rival pool: every admitted `team_*` bot; plus `reference`, `blind_opus`, `blind_astra`, `blind_sol`, a few
     archetypes as filler.
   - Field mixes (19 rivals): all different team bots; half team bots + half reference; many copies of ONE team bot
     (teams that got the same AI answer); team bots + 3 copies of the challenger (teams copying us after round 1);
     strongest team bots only (top of the league so far); weak field (reference/idle heavy).
   - Maps: always 20 teams and exactly 40 outposts for the main weight; round length varied 300–800 around 500;
     lots about 10 s. The 12 existing families at that size, plus step 2's types.
   - League of team bots (mean net-worth rank of each) as a by-product.
   - Stop rule: per-cell quota (challenger × mix × map type) sized from measured speed so a 2% paired difference is
     visible per challenger comparison (paired spread about 0.365 per match → about 1,300 pairs), then idle; hard
     end 2026-12-05 06:30 local. The study only measures; it never changes a bot.
   - Admission (admit.py): static AST allow-list check, then a smoke match with a per-decision time check; rejected
     bots listed in status, never played; in matches an exception in a team bot = no action that call (counted).
   - `sim/field/unit.sh run` (foreground loop, modelled on sim/atlas2/unit.sh `run`): 15-minute chunks of
     `python3 -m sim.field run` into `data/field/`, 2 workers while `logs/night/atlas-run.ok` is absent and a
     `sim.atlas` process runs, else 7; mirror `field/*` branches into `data/field-in/` with tools/atlas_sync.py
     (`loop --data-dir data/field --branch-prefix field/ --in-dir data/field-in --no-publish`, as atlas2 does);
     `python3 -m sim.field report` after every chunk; exit 0 after END or when every quota is met (write
     `data/field/FINISHED`). Phone notification with `python3 tools/announce.py "<text>"` at: first chunk done
     ("Field study running: N matches/s"), three failed chunks in a row, finished.
   - Rows compact (one JSON line per match per seat or per match), shards rotate, so autosave stays small.
   - Then set the job in `sim/field/queue.json` (data_dir `data/field-pc`, branch `field/`).
2. New map types in `sim/field/maps.py` (never in FAMILIES): 20+ types for 20 teams/40 outposts, built as `map_data`
   or post-processed `mapgen.generate` output, one sentence each, validated by the engine and one match. Ideas: one
   dominant zone; few rich zones and many poor; every outpost serves several zones; pure monopolies; twin outposts;
   crowded centre/empty rim; uneven shelves; best sites with smallest shelves; equal sites everywhere; one or two
   jewel outposts; many single-outpost zones plus one zone with 15; scarce vs abundant suppliers; cheap far vs
   expensive near supplier; one supplier; 5 zones vs 30 zones. Bump the plan version when added.
3. Site study (the key question: if we read the map and pick the best outposts, does that decide who wins?). Per
   match, per outpost: features (zones, reachable population, outposts sharing each zone, shelf, lot position), the
   house bot's lobby score (`_lot` value of ours_v2 for a neutral seat before the auction), simple alternative
   scores (population ÷ outposts in zone; shelf-capped demand), price paid, buyer, what it earned (per-outpost
   units/revenue/profit if the engine exposes it, else owner's final net worth). Report: rank correlation of each
   score with real earnings per map type; share of final rank explained by holdings vs trading; return on price
   paid vs multiple of lobby score; map types where site choice matters most/least; whether lot order matters.
4. `python -m sim.field report` → `docs/reviews/field-tables.md` (plain sentences on top, no small labels above
   headings): our candidates' mean rank and first/top-3/top-7 rates by mix and map type with error bars; paired
   differences; team-bot league (labels only); where we lose and to which bot; site study; what is thin; limits (no
   network delay, 250 ms snapshots, one call per tick, no memory between rounds, the reference bot bids 1 credit).
   Plus `data/field/status.json` (matches, per-machine counts, quota %, rejected bots, plan version, state).

## When you finish
Write a short note at the end of `docs/changes/2026-12-04-strategy_lab.md` (one bullet) and reply with: what runs,
matches per second, plan size and expected finish, map types, bots admitted/rejected, anything left out.
