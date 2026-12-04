#!/usr/bin/env python3
"""Exchange atlas data between machines over machine/<name> branches of origin.

    python tools/atlas_sync.py once --data-dir DIR [--machine NAME] [--in-dir data/atlas-in]
    python tools/atlas_sync.py loop --data-dir DIR [--every 120] ...
    python tools/atlas_sync.py name             (this computer's machine name)

Publishes DIR as a commit on machine/<name> and mirrors every other machine/* branch into
<in-dir>/<other name>/. Other machines' branches are other people's data: only regular files with
portable names are copied, nothing is ever executed, and limits apply per machine.
"""
import argparse
from collections import Counter
from contextlib import closing
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import re
import secrets
import socket
import sqlite3
import stat
import subprocess
import sys
import tempfile
import threading
import time
import unicodedata

ROOT = Path(__file__).resolve().parent.parent
LIMIT = 45_000_000            # per file, both directions
MIRROR_FILES = 5_000          # per incoming machine
MIRROR_BYTES = 2_000_000_000  # per incoming machine
NAME_MAX = 180                # characters in a path inside a data dir (Windows paths stay short)
TIMEOUT = 120
LOCK_WAIT = 240               # seconds a round waits for another round in the same clone
DENIED_RETRY = 1800           # after a refused push, the loop publishes again only after this long
HOUSEKEEPING = 3600
TIPS = "refs/atlas-sync/tips/"
DENIED = "not allowed to push: ask the owner to add your GitHub account to the repo"
TOKEN = re.compile(rb"BEGIN [A-Z ]*PRIVATE KEY|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}"
                   rb"|sk-[A-Za-z0-9_-]{32,}|xox[bap]-[A-Za-z0-9-]{20,}")


class SyncError(Exception):
    pass


RESERVED = re.compile(r"(con|prn|aux|nul|com[0-9\u00b9\u00b2\u00b3]|lpt[0-9\u00b9\u00b2\u00b3]|conin\$|conout\$)")


def reserved(part):
    """Names Windows will not create (CON, nul.json, COM1.txt, ...), on every system."""
    return bool(RESERVED.fullmatch(part.split(".")[0].rstrip(" ").lower()))


def branch_prefix(value):
    if not re.fullmatch(r"[a-z0-9]{1,16}/", value):
        raise argparse.ArgumentTypeError("a branch prefix looks like atlas2/")
    return value


def machine_name(value):
    name = re.sub(r"[^a-z0-9-]+", "-", value.lower()).strip("-")[:40].strip("-")
    if not name or reserved(name):
        raise ValueError("choose a machine name containing letters or digits")
    return name


def default_machine():
    """Host name plus a 4-character id made once per clone and kept in .git/ (never committed).

    Two teammates' computers with the same host name still get different branches."""
    host = re.sub(r"[^a-z0-9-]+", "-", socket.gethostname().lower()).strip("-")[:24].strip("-") or "machine"
    private = git_dir() / "atlas-sync"
    private.mkdir(parents=True, exist_ok=True)
    path = private / "machine-id"
    for _ in range(50):
        try:
            ident = path.read_text(encoding="ascii").strip()
        except FileNotFoundError:
            ident = None
        if ident is not None and re.fullmatch(r"[a-z0-9]{4}", ident):
            return machine_name(f"{host}-{ident}")
        if ident is None:
            try:
                with path.open("x", encoding="ascii") as out:  # the first process to start wins
                    out.write("".join(secrets.choice("abcdefghjkmnpqrstuvwxyz23456789") for _ in range(4)))
                continue
            except FileExistsError:
                pass
        elif ident:  # damaged: start again
            path.unlink(missing_ok=True)
            continue
        time.sleep(0.1)  # another process is writing it
    raise SyncError("could not make a machine id")


def git(*args, env=None, content=None, output=subprocess.PIPE, timeout=TIMEOUT):
    # Disable hooks, automatic maintenance, prompts and implicit extra refs on this
    # unattended channel. A git pull on main owns its own index and FETCH_HEAD.
    settings = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="Never",
                    GIT_ASKPASS="", SSH_ASKPASS_REQUIRE="never", GIT_NO_REPLACE_OBJECTS="1", LC_ALL="C")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE"):
        settings.pop(key, None)
    settings.update(env or {})
    cmd = ["git", "-c", "credential.interactive=false", "-c", "core.askPass=",
           "-c", "core.hooksPath=" + os.devnull, "-c", "pack.threads=1",
           "-c", "pack.windowMemory=32m", "-c", "core.splitIndex=false",
           "-c", "remote.origin.mirror=false", "-c", "commit.gpgSign=false", "-c", "push.gpgSign=false", *args]
    try:
        proc = subprocess.run(cmd, cwd=ROOT, env=settings, input=content,
                              stdin=subprocess.DEVNULL if content is None else None,
                              stdout=output, stderr=subprocess.PIPE, timeout=timeout,
                              # Keep the repository's configured SSH identity. Without
                              # a controlling terminal SSH cannot ask for a password.
                              start_new_session=os.name != "nt",
                              creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    except subprocess.TimeoutExpired:
        raise SyncError(f"git {args[0]} timed out") from None
    except FileNotFoundError:
        raise SyncError("Git is not installed or not on PATH") from None
    if proc.returncode:
        # Git diagnostics may contain a private origin URL or credential.
        err = proc.stderr.lower()
        if any(s in err for s in (b"authentication", b"permission denied", b"access denied", b"403",
                                  b"write access", b"could not read username", b"terminal prompts disabled",
                                  b"denied to", b"protected branch", b"could not read password")):
            reason = DENIED
        elif b"lock" in err:
            reason = "a Git lock is busy"
        elif args[0] == "push" and any(s in err for s in (b"rejected", b"stale", b"fetch first")):
            reason = "push rejected, will refresh the branch on the next round"
        elif args[0] in ("push", "fetch", "ls-remote"):
            reason = "could not exchange data with origin"
        else:
            reason = f"Git returned exit code {proc.returncode}"
        raise SyncError(f"git {args[0]} failed ({reason})")
    return proc.stdout


def snapshot_keys():
    """The same kit and environment values checked by tools/save.sh, when available."""
    if __package__:
        from . import localkit
    else:
        try:
            import localkit
        except ModuleNotFoundError as err:
            if err.name != "localkit":
                raise
            value = os.environ.get("SPICE_ADMIN_SECRET", "")
            return [value.encode("utf-8")] if len(value) >= 6 else []
    keys = set()
    for read in (localkit.admin_secret, lambda: localkit.team_keys().values()):
        try:
            values = read()
        except (OSError, AttributeError):  # fresh PC, no kit
            continue
        if isinstance(values, str):
            values = [values]
        keys.update(v.encode("utf-8") for v in values if v and len(v) >= 6)
    return sorted(keys)


def git_dir():
    return Path(git("rev-parse", "--absolute-git-dir").decode("utf-8").strip())


def linked(info):
    # Symlinks and Windows junctions only. OneDrive keeps ordinary files as cloud
    # reparse points; lstat follows those, so they are read like any other file.
    return stat.S_ISLNK(info.st_mode) or getattr(info, "st_reparse_tag", 0) in (
        0xA000000C, 0xA0000003)  # IO_REPARSE_TAG_SYMLINK, IO_REPARSE_TAG_MOUNT_POINT (junction)


def check_path(path):
    """Refuse symlinks and Windows junctions, including in an existing parent."""
    for part in (*reversed(path.parents), path):
        try:
            if linked(part.lstat()):
                raise SyncError("a data or mirror path crosses a link")
        except FileNotFoundError:
            pass


def safe_name(name):
    """A relative path that stays inside its folder and can be created on Windows, macOS and Linux."""
    parts = name.split("/")
    return 0 < len(name) <= NAME_MAX and all(
        p and p not in (".", "..") and p.lower() != ".git" and not p.endswith((".", " "))
        and not reserved(p) and not re.search(r'[\x00-\x1f\x7f<>:"\\|?*]', p) for p in parts)


def files(folder):
    """Walk regular files only. Rotations between scandir and open are normal."""
    with os.scandir(folder) as entries:
        for entry in entries:
            try:
                path = Path(entry.path)
                # Windows DirEntry.stat() can return zero for inode and
                # device. lstat supplies the identifiers used by samestat.
                info = path.lstat()
                if linked(info) or entry.name.lower() == ".git":
                    continue
                if stat.S_ISDIR(info.st_mode):
                    yield from files(path)
                elif stat.S_ISREG(info.st_mode):
                    yield path, info
            except FileNotFoundError:
                continue


def listing(commit):
    """Regular files with safe names in a commit, and a count of the entries left out by reason."""
    entries, skipped = {}, Counter()
    if commit:
        for record in git("ls-tree", "-rlz", "--full-tree", commit).split(b"\0"):
            if not record:
                continue
            meta, raw = record.split(b"\t", 1)
            mode, kind, oid, size = meta.split()
            try:
                name = raw.decode("utf-8")
            except UnicodeDecodeError:
                name = ""
            if mode not in (b"100644", b"100755") or kind != b"blob":
                skipped["links or submodules"] += 1  # executable bit is never carried over
            elif not safe_name(name):
                skipped["unsafe or non-portable names"] += 1
            else:
                entries[name] = (oid.decode("ascii"), int(size))
    return entries, skipped


def publish(data, machine, parent, private, cache, prefix="machine/"):
    keys = snapshot_keys()
    policy = hashlib.sha256(TOKEN.pattern + b"\0" + b"\0".join(keys)).hexdigest()
    old, odd = listing(parent)
    if odd:
        # A rewritten parent may have an incompatible tree. Replace its
        # contents with our snapshot but preserve the remote ancestry.
        old = None
    if data.is_dir():
        sources = files(data)
    elif not data.exists() and old == {}:
        sources = ()  # the ready-file probe can precede the leader's first batch
    else:
        raise SyncError("data directory is missing or is not a directory")
    omitted = Counter()
    entries = {}
    signatures = []
    for path, info in sources:
        name = path.relative_to(data).as_posix()
        if not safe_name(name) or path.name.startswith(".atlas-sync-"):
            omitted["non-portable name"] += 1
            continue
        if info.st_size > LIMIT:
            omitted["over 45 MB"] += 1
            continue
        # A rotated, closed shard need not be reread each round. Only reuse
        # a scanned blob still present in the published parent and same policy.
        signature = str((policy, info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns))
        cached = cache.execute("SELECT oid FROM scans WHERE path=? AND signature=?",
                               (str(path), signature)).fetchone()
        if cached and old and old.get(name) == (cached[0], info.st_size):
            entries[name] = old[name]
            continue
        try:
            with path.open("rb") as stream:
                opened = os.fstat(stream.fileno())
                if not os.path.samestat(info, opened) or not stat.S_ISREG(opened.st_mode):
                    continue
                check_path(path)
                payload = stream.read(info.st_size + 1)
        except FileNotFoundError:
            continue
        if len(payload) > LIMIT:
            omitted["over 45 MB"] += 1
            continue
        raw_name = name.encode("utf-8")
        if TOKEN.search(payload) or TOKEN.search(raw_name) or any(k in payload or k in raw_name for k in keys):
            omitted["credential check"] += 1
            continue
        oid = git("hash-object", "-w", "--stdin", content=payload).decode("ascii").strip()
        entries[name] = (oid, len(payload))
        signatures.append((str(path), signature, oid))
        del payload
    note = "".join(f", left out {n} ({reason})" for reason, n in omitted.items())
    size = sum(size for _, size in entries.values())
    if parent and entries == old:
        message = f"published snapshot unchanged ({len(entries)} files, {size} bytes)"
    else:
        with tempfile.TemporaryDirectory(dir=private) as scratch:
            env = {"GIT_INDEX_FILE": (Path(scratch) / "index").as_posix(),
                   "GIT_AUTHOR_NAME": "Atlas", "GIT_COMMITTER_NAME": "Atlas",
                   "GIT_AUTHOR_EMAIL": "atlas", "GIT_COMMITTER_EMAIL": "atlas"}
            # --index-info force-includes these raw blobs even for ignored files.
            records = b"".join(f"100644 {oid}\t{name}\0".encode("utf-8")
                               for name, (oid, _) in entries.items())
            git("read-tree", "--empty", env=env)
            git("update-index", "-z", "--index-info", env=env, content=records)
            tree = git("write-tree", env=env).decode("ascii").strip()
            parents = ["-p", parent] if parent else []
            commit = git("commit-tree", tree, *parents, "-m", "Atlas snapshot", env=env).decode("ascii").strip()
            ref = f"refs/heads/{prefix}{machine}"
            # Compare-and-swap also protects an initially absent or reset branch.
            try:
                git("push", "--no-follow-tags", "--recurse-submodules=no",
                    f"--force-with-lease={ref}:{parent or ''}", "origin", f"{commit}:{ref}")
            except SyncError as err:
                raise SyncError(str(err) + note) from err
        old = old or {}
        changed = [v for k, v in entries.items() if old.get(k) != v]
        message = (f"published {machine} {commit[:10]} ({len(changed)} changed files, "
                   f"{sum(size for _, size in changed)} bytes, {len(old.keys() - entries.keys())} removed)")
    cache.executemany("INSERT OR REPLACE INTO scans VALUES (?, ?, ?)", signatures)
    return message + note


def atomic_bytes(path, writer):
    path.parent.mkdir(parents=True, exist_ok=True)
    out = tempfile.NamedTemporaryFile(dir=path.parent, prefix=".atlas-sync-", delete=False)
    tmp = Path(out.name)
    try:
        with out:
            writer(out)
        os.replace(tmp, path)  # close the handle first on Windows
    finally:
        tmp.unlink(missing_ok=True)


def load_manifest(path):
    """What was last mirrored for one machine: {"commit", "files": {name: blob id or None}, "gone"}."""
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return {"commit": None, "files": {}}
    if not isinstance(state.get("files"), dict):  # the first format was {name: blob id}
        state = {"commit": None, "files": state}
    return state


def save_manifest(path, state):
    raw = json.dumps(state, ensure_ascii=False, sort_keys=True).encode("utf-8")
    atomic_bytes(path, lambda out: out.write(raw))


def portable(wanted, skipped):
    """Drop names that collide on Windows or macOS, files over 45 MB, and anything past the
    per-machine limits of 5,000 files and 2 GB. Every drop is counted in skipped."""
    kept, spelling, total = {}, {}, 0
    for name in sorted(wanted):
        oid, size = wanted[name]
        keys, prefix = [], ""
        for part in name.split("/"):
            prefix += "/" + part
            keys.append((unicodedata.normalize("NFC", prefix).casefold(), prefix))
        if any(spelling.get(key, prefix) != prefix for key, prefix in keys):
            skipped["names that collide on Windows or macOS"] += 1
        elif size > LIMIT:
            skipped["over 45 MB"] += 1
        elif len(kept) >= MIRROR_FILES or total + size > MIRROR_BYTES:
            skipped["past 5,000 files or 2 GB"] += 1
        else:
            spelling.update(keys)
            total += size
            kept[name] = (oid, size)
    return kept


def mirror(folder, manifest, commit):
    """Make folder hold exactly the accepted files of commit. Returns (changed, bytes, removed, skipped)."""
    state = load_manifest(manifest)
    known = state["files"]
    if commit and state.get("commit") == commit and None not in known.values() and folder.is_dir():
        return 0, 0, 0, Counter()  # the usual case: nothing new from this machine
    wanted, skipped = listing(commit)
    wanted = portable(wanted, skipped)
    check_path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    if None in known.values():
        # A killed writer can leave a named temporary alongside the old blob.
        for path, _ in files(folder):
            name = path.relative_to(folder).as_posix()
            if path.name.startswith(".atlas-sync-") and name not in wanted and name not in known:
                path.unlink()
    changed = {}
    for name, (oid, size) in wanted.items():
        path = folder / name
        if known.get(name) == oid:
            check_path(path)
        if known.get(name) != oid or not path.is_file():
            changed[name] = oid
    removed = known.keys() - wanted.keys()
    final = {"commit": commit, "files": {k: v[0] for k, v in wanted.items()}}
    if not changed and not removed:
        save_manifest(manifest, final)
        return 0, 0, 0, skipped
    # Record intent before touching files. If interrupted after any rename,
    # null means retry, even if the remote has since returned to an older tree.
    save_manifest(manifest, {"commit": None, "files": {**known, **dict.fromkeys(changed), **dict.fromkeys(removed)}})
    for name in sorted(removed, reverse=True):
        if not safe_name(name):
            raise SyncError("invalid name in mirror state")
        path = folder / name
        try:
            check_path(path)
            if path.is_file():
                path.unlink()
        except NotADirectoryError:  # file-to-directory transition already retried
            continue
        for parent in path.parents:
            if parent == folder:
                break
            try:
                parent.rmdir()
            except OSError:
                break
    for name, oid in changed.items():
        path = folder / name
        check_path(path)
        atomic_bytes(path, lambda out: git("cat-file", "blob", oid, output=out))
    save_manifest(manifest, final)
    return len(changed), sum(wanted[k][1] for k in changed), len(removed), skipped


def fetch_tips(machine, incoming, prefix="machine/"):
    # Another prefix keeps its own tip refs: a pruning fetch must never delete the other family's.
    tips = TIPS if prefix == "machine/" else f"refs/atlas-sync/tips-{prefix}"
    fetch = ["fetch", "--no-tags", "--no-write-fetch-head", "--no-auto-maintenance", "--no-recurse-submodules",
             "--refmap="]
    if incoming:
        # One fetch for every machine's branch, however many there are.
        git(*fetch, "--prune", "origin", f"+refs/heads/{prefix}*:{tips}*")
        refs = git("for-each-ref", "--format=%(objectname) %(refname)", tips)
        return {ref[len(tips):]: oid for oid, ref in (line.split(" ", 1) for line in refs.decode("utf-8").splitlines())}
    # Publish-only still needs our own parent if this is a fresh clone.
    ref = f"refs/heads/{prefix}{machine}"
    tip = git("ls-remote", "--refs", "origin", ref).split()
    if not tip:
        return {}
    git(*fetch, "origin", f"+{ref}:{tips}{machine}")
    return {machine: git("rev-parse", tips + machine).decode("ascii").strip()}


def attempt(args, messages):
    if args.no_publish and args.no_fetch:
        messages.append("publishing and fetching disabled")
        return True
    prefix = getattr(args, "branch_prefix", "machine/")
    gdir = git_dir()
    data, incoming = (Path(os.path.abspath(ROOT / p)) for p in (args.data_dir, args.in_dir))
    for path in (data, incoming):
        check_path(path)
        if path.is_relative_to(gdir) or gdir.is_relative_to(path) or ROOT.is_relative_to(path):
            raise SyncError("choose a data folder outside Git metadata and below the repository root or elsewhere")
    if data.is_relative_to(incoming) or incoming.is_relative_to(data):
        raise SyncError("data and incoming directories overlap")
    private = gdir / "atlas-sync"
    private.mkdir(exist_ok=True)
    ok = True
    # SQLite's writer lock works on both platforms and is released on process
    # death. Independent clones coordinate at origin through the push lease.
    with closing(sqlite3.connect(private / "state.db", timeout=LOCK_WAIT)) as cache, cache:
        cache.execute("BEGIN IMMEDIATE")
        cache.execute("CREATE TABLE IF NOT EXISTS scans(path TEXT PRIMARY KEY, signature TEXT, oid TEXT)")
        tips = fetch_tips(args.machine, not args.no_fetch, prefix)
        if args.no_publish:
            pass
        elif time.monotonic() < getattr(args, "denied_until", 0):
            messages.append("publish: not tried, " + DENIED + " (results stay on this computer; "
                            "tries again every 30 minutes)")
            ok = False
        else:
            try:
                messages.append(publish(data, args.machine, tips.get(args.machine), private, cache, prefix))
            except Exception as err:
                text = error_text(err)
                if DENIED in text:
                    args.denied_until = time.monotonic() + DENIED_RETRY
                messages.append("publish: " + text)
                ok = False
        if not args.no_fetch:
            key = hashlib.sha256(os.fsencode(incoming)).hexdigest()
            manifests = private / key
            manifests.mkdir(exist_ok=True)
            count = size = deleted = gone = odd = 0
            skipped = Counter()
            peers = set(tips) | {p.stem for p in manifests.glob("*.json")}
            for name in sorted(peers - {args.machine}):
                if not re.fullmatch(r"[a-z0-9-]{1,64}", name) or reserved(name):
                    odd += 1  # machine/a/b, upper case, ...: not a machine this tool made
                    continue
                manifest = manifests / (name + ".json")
                try:
                    if name not in tips:
                        # The branch left origin: keep the last copy, only mark it.
                        state = load_manifest(manifest)
                        if not state.get("gone"):
                            state["gone"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
                            save_manifest(manifest, state)
                        gone += 1
                        continue
                    c, b, d, s = mirror(incoming / name, manifest, tips[name])
                    count += c
                    size += b
                    deleted += d
                    skipped.update({f"{reason} from {name}": n for reason, n in s.items()})
                except Exception as err:
                    messages.append(f"mirror {name}: " + error_text(err))
                    ok = False
            line = (f"fetched {len(tips.keys() - {args.machine}) - odd} peers ({count} changed files, "
                    f"{size} bytes, {deleted} removed)")
            if gone:
                line += f", {gone} gone from origin (last copy kept)"
            if odd:
                line += f", ignored {odd} branches with unusual names"
            line += "".join(f", left out {n} ({reason})" for reason, n in sorted(skipped.items()))
            messages.append(line)
    return ok


def housekeeping():
    """Pack the loose objects each round adds (snapshots of growing files), so that Git's own automatic
    clean-up never starts a large repack in the middle of the night. Does nothing while there is little."""
    counts = {}
    for line in git("count-objects", "-v").decode("utf-8").splitlines():
        key, _, value = line.partition(": ")
        counts[key] = int(value) if value.isdigit() else 0
    if counts.get("count", 0) < 1000 and counts.get("size", 0) < 300_000:
        return None
    git("repack", "-d", "-q", timeout=1800)
    return f"packed {counts.get('count', 0)} loose objects"


def error_text(err):
    if isinstance(err, SyncError):
        return str(err)
    if isinstance(err, OSError):
        return err.strerror or type(err).__name__  # omit private paths and URLs
    if isinstance(err, sqlite3.OperationalError):
        return "another sync round is still running" if "locked" in str(err) else str(err)
    return f"invalid sync data ({type(err).__name__})"


def round_once(args, notes=()):
    messages = []
    try:
        ok = attempt(args, messages)
    except Exception as err:
        messages.append(error_text(err))
        ok = False
    messages.extend(notes)
    line = datetime.now(timezone.utc).isoformat(timespec="seconds") + " " + " | ".join(messages)
    print(line, flush=True)
    log = ROOT / "logs/sync.status"
    try:
        log.parent.mkdir(parents=True, exist_ok=True)
        # Independent of the long-running round lock: even a busy round can
        # log its failure. Serialize just the short read/trim/replace here.
        with closing(sqlite3.connect(log.parent / ".sync-log.db", timeout=30)) as lock:
            lock.execute("BEGIN IMMEDIATE")
            old = log.read_text(encoding="utf-8", errors="replace").splitlines() if log.exists() else []
            raw = ("\n".join(old[-198:] + [line]) + "\n").encode("utf-8")
            atomic_bytes(log, lambda out: out.write(raw))
    except (OSError, sqlite3.Error) as err:
        print("could not write sync status: " + error_text(err), file=sys.stderr, flush=True)
    return ok


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["once", "loop", "name"])
    parser.add_argument("--data-dir", type=Path)
    parser.add_argument("--machine", type=machine_name, help="default: host name plus an id kept in .git/")
    parser.add_argument("--in-dir", type=Path, default=Path("data/atlas-in"))
    parser.add_argument("--branch-prefix", default="machine/", type=branch_prefix,
                        help="branches to publish to and mirror from (default machine/; the second atlas uses atlas2/)")
    parser.add_argument("--every", type=float, default=120, metavar="SECONDS")
    parser.add_argument("--no-publish", action="store_true")
    parser.add_argument("--no-fetch", action="store_true", help="skip incoming mirrors")
    parser.add_argument("--stop-on-eof", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.every <= 0 or not math.isfinite(args.every):
        parser.error("--every must be positive and finite")
    if args.command != "name" and args.data_dir is None:
        parser.error("--data-dir is required")
    if args.machine is None:
        try:
            args.machine = default_machine()
        except (SyncError, OSError) as err:
            print("could not choose a machine name: " + error_text(err), file=sys.stderr, flush=True)
            return 1
    if args.command == "name":
        print(args.machine, flush=True)
        return 0
    if args.command == "once":
        return 0 if round_once(args) else 1
    stop = threading.Event()
    if args.stop_on_eof:
        def watch_parent():
            sys.stdin.buffer.read(1)
            stop.set()
        threading.Thread(target=watch_parent, daemon=True).start()
    tidy_at = time.monotonic() + 600
    while not stop.is_set():
        notes = []
        if time.monotonic() >= tidy_at:
            tidy_at = time.monotonic() + HOUSEKEEPING
            try:
                note = housekeeping()
                if note:
                    notes.append(note)
            except Exception as err:
                notes.append("housekeeping: " + error_text(err))
        round_once(args, notes)
        stop.wait(args.every)
    return 0


if __name__ == "__main__":
    sys.exit(main())
