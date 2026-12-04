#!/usr/bin/env python3
"""Exchange atlas data with origin over machine/<name> branches."""
import argparse
from collections import Counter
from contextlib import closing
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path, PureWindowsPath
import re
import socket
import sqlite3
import stat
import subprocess
import sys
import tempfile
import threading

ROOT = Path(__file__).resolve().parent.parent
LIMIT = 45_000_000
TIMEOUT = 120
TIPS = "refs/atlas-sync/tips/"
DENIED = "Git sign-in or write access is needed"
TOKEN = re.compile(rb"BEGIN [A-Z ]*PRIVATE KEY|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}"
                   rb"|sk-[A-Za-z0-9_-]{32,}|xox[bap]-[A-Za-z0-9-]{20,}")


class SyncError(Exception):
    pass


def machine_name(value):
    name = re.sub(r"[^a-z0-9-]+", "-", value.lower()).strip("-")
    if not name or PureWindowsPath(name).is_reserved():
        raise ValueError("choose a machine name containing letters or digits")
    return name


def git(*args, env=None, content=None, output=subprocess.PIPE):
    # Disable hooks, automatic maintenance, prompts and implicit extra refs on this
    # unattended channel. A git pull on main owns its own index and FETCH_HEAD.
    settings = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="Never",
                    GIT_ASKPASS="", SSH_ASKPASS_REQUIRE="never", LC_ALL="C")
    settings.update(env or {})
    cmd = ["git", "-c", "credential.interactive=false", "-c", "core.askPass=",
           "-c", "core.hooksPath=" + os.devnull, "-c", "pack.threads=1",
           "-c", "pack.windowMemory=32m", "-c", "core.splitIndex=false",
           "-c", "remote.origin.mirror=false", *args]
    try:
        proc = subprocess.run(cmd, cwd=ROOT, env=settings, input=content,
                              stdin=subprocess.DEVNULL if content is None else None,
                              stdout=output, stderr=subprocess.PIPE, timeout=TIMEOUT,
                              # Keep the repository's configured SSH identity. Without
                              # a controlling terminal SSH cannot ask for a password.
                              start_new_session=os.name != "nt",
                              creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    except subprocess.TimeoutExpired:
        raise SyncError(f"git {args[0]} timed out") from None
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
    try:
        from . import localkit
    except ImportError:  # standalone script
        import localkit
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


def linked(info):
    return stat.S_ISLNK(info.st_mode) or bool(getattr(info, "st_file_attributes", 0)
                                               & stat.FILE_ATTRIBUTE_REPARSE_POINT)


def check_path(path):
    """Refuse symlinks and Windows junctions, including in an existing parent."""
    for part in (*reversed(path.parents), path):
        try:
            if linked(part.lstat()):
                raise SyncError("a data or mirror path crosses a link")
        except FileNotFoundError:
            pass


def safe_name(name):
    parts = name.split("/")
    return all(p and p not in (".", "..") and p.lower() != ".git"
               and not p.endswith((".", " ")) and not PureWindowsPath(p).is_reserved()
               and not re.search(r'[\x00-\x1f<>:"\\|?*]', p) for p in parts)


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
    entries = {}
    if commit:
        for record in git("ls-tree", "-rlz", "--full-tree", commit).split(b"\0"):
            if not record:
                continue
            meta, raw = record.split(b"\t", 1)
            mode, kind, oid, size = meta.split()
            name = raw.decode("utf-8")
            if mode not in (b"100644", b"100755") or kind != b"blob" or not safe_name(name):
                raise SyncError("branch contains a link or a non-portable file name")
            entries[name] = (oid.decode("ascii"), int(size))
    return entries


def publish(data, machine, parent, private, cache):
    keys = snapshot_keys()
    policy = hashlib.sha256(TOKEN.pattern + b"\0" + b"\0".join(keys)).hexdigest()
    try:
        old = listing(parent)
    except (SyncError, UnicodeDecodeError):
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
        if not safe_name(name):
            raise SyncError("data directory contains a non-portable file name")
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
            ref = f"refs/heads/machine/{machine}"
            # Compare-and-swap also protects an initially absent or reset branch.
            git("push", "--no-follow-tags", "--recurse-submodules=no",
                f"--force-with-lease={ref}:{parent or ''}", "origin", f"{commit}:{ref}")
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


def save_manifest(path, blobs):
    raw = json.dumps(blobs, ensure_ascii=False).encode("utf-8")
    atomic_bytes(path, lambda out: out.write(raw))


def mirror(folder, manifest, commit):
    wanted = listing(commit)
    known = json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else {}
    check_path(folder)
    if commit:
        folder.mkdir(parents=True, exist_ok=True)
    changed = {}
    spelling = {}
    for name, (oid, size) in wanted.items():
        # Reject case collisions on Linux too, before they can alias on Windows.
        prefix = ""
        for part in name.split("/"):
            prefix += "/" + part
            if spelling.setdefault(prefix.casefold(), prefix) != prefix:
                raise SyncError("branch contains names that collide on Windows")
        if size > LIMIT:
            raise SyncError("branch contains a file over 45 MB")
        path = folder / name
        if known.get(name) == oid:
            check_path(path)
        if known.get(name) != oid or not path.is_file():
            changed[name] = oid
    removed = known.keys() - wanted.keys()
    if not changed and not removed:
        if commit and not manifest.exists():
            save_manifest(manifest, {})
        return 0, 0, 0
    # Record intent before touching files. If interrupted after any rename,
    # null means retry, even if the remote has since returned to an older tree.
    save_manifest(manifest, {**known, **dict.fromkeys(changed), **dict.fromkeys(removed)})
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
    save_manifest(manifest, {k: v[0] for k, v in wanted.items()})
    return len(changed), sum(wanted[k][1] for k in changed), len(removed)


def fetch_tips(machine, incoming):
    if incoming:
        git("fetch", "--no-tags", "--prune", "--no-write-fetch-head", "--no-auto-maintenance",
            "--no-recurse-submodules", "--refmap=", "origin", f"+refs/heads/machine/*:{TIPS}*")
        refs = git("for-each-ref", "--format=%(objectname) %(refname:strip=3)", TIPS)
        return {name: oid for oid, name in (line.split() for line in refs.decode("utf-8").splitlines())}
    # Publish-only still needs our own parent if this is a fresh clone.
    ref = f"refs/heads/machine/{machine}"
    tip = git("ls-remote", "--refs", "origin", ref).split()
    if not tip:
        return {}
    git("fetch", "--no-tags", "--no-write-fetch-head", "--no-auto-maintenance",
        "--no-recurse-submodules", "--refmap=", "origin", f"+{ref}:{TIPS}{machine}")
    return {machine: git("rev-parse", TIPS + machine).decode("ascii").strip()}


def attempt(args, messages):
    git_dir = Path(git("rev-parse", "--absolute-git-dir").decode("utf-8").strip())
    data, incoming = (Path(os.path.abspath(ROOT / p)) for p in (args.data_dir, args.in_dir))
    for path in (data, incoming):
        check_path(path)
        if path.is_relative_to(git_dir) or git_dir.is_relative_to(path) or ROOT.is_relative_to(path):
            raise SyncError("choose a data folder outside Git metadata and below the repository root or elsewhere")
    if data.is_relative_to(incoming) or incoming.is_relative_to(data):
        raise SyncError("data and incoming directories overlap")
    private = git_dir / "atlas-sync"
    private.mkdir(exist_ok=True)
    ok = True
    # SQLite's writer lock works on both platforms and is released on process
    # death. Independent clones coordinate at origin through the push lease.
    with closing(sqlite3.connect(private / "state.db", timeout=5)) as cache, cache:
        cache.execute("BEGIN IMMEDIATE")
        cache.execute("CREATE TABLE IF NOT EXISTS scans(path TEXT PRIMARY KEY, signature TEXT, oid TEXT)")
        tips = fetch_tips(args.machine, not args.no_fetch)
        if not args.no_publish:
            try:
                messages.append(publish(data, args.machine, tips.get(args.machine), private, cache))
            except Exception as err:
                messages.append("publish: " + error_text(err))
                ok = False
        if not args.no_fetch:
            key = hashlib.sha256(os.fsencode(incoming)).hexdigest()
            manifests = private / key
            manifests.mkdir(exist_ok=True)
            count = size = deleted = 0
            peers = set(tips) | {p.stem for p in manifests.glob("*.json")}
            for name in sorted(peers - {args.machine}):
                try:
                    if not re.fullmatch(r"[a-z0-9-]+", name) or not safe_name(name):
                        raise SyncError("unsupported machine branch name")
                    manifest = manifests / (name + ".json")
                    c, b, d = mirror(incoming / name, manifest, tips.get(name))
                    count += c
                    size += b
                    deleted += d
                    if name not in tips:
                        folder = incoming / name
                        if folder.exists():
                            folder.rmdir()
                        manifest.unlink(missing_ok=True)
                except Exception as err:
                    messages.append("mirror: " + error_text(err))
                    ok = False
            messages.append(f"fetched {len(tips.keys() - {args.machine})} peers ({count} changed files, "
                            f"{size} bytes, {deleted} removed)")
    return ok


def error_text(err):
    if isinstance(err, SyncError):
        return str(err)
    if isinstance(err, OSError):
        return err.strerror or type(err).__name__  # omit private paths and URLs
    if isinstance(err, sqlite3.OperationalError):
        return str(err)
    return f"invalid sync data ({type(err).__name__})"


def round_once(args):
    messages = []
    try:
        ok = attempt(args, messages)
    except Exception as err:
        messages.append(error_text(err))
        ok = False
    line = datetime.now(timezone.utc).isoformat(timespec="seconds") + " " + " | ".join(messages)
    print(line, flush=True)
    log = ROOT / "logs/sync.status"
    try:
        old = log.read_text(encoding="utf-8").splitlines() if log.exists() else []
        raw = ("\n".join(old[-198:] + [line]) + "\n").encode("utf-8")
        atomic_bytes(log, lambda out: out.write(raw))
    except OSError as err:
        print("could not write sync status: " + error_text(err), file=sys.stderr, flush=True)
    return ok


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["once", "loop"])
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--machine", type=machine_name, default=socket.gethostname())
    parser.add_argument("--in-dir", type=Path, default=Path("data/atlas-in"))
    parser.add_argument("--every", type=float, default=300, metavar="SECONDS")
    parser.add_argument("--no-publish", action="store_true")
    parser.add_argument("--no-fetch", action="store_true", help="skip incoming mirrors")
    parser.add_argument("--stop-on-eof", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.every <= 0 or not math.isfinite(args.every):
        parser.error("--every must be positive and finite")
    if args.no_publish and args.no_fetch:
        parser.error("choose at least one of publishing and fetching")
    if args.command == "once":
        return 0 if round_once(args) else 1
    stop = threading.Event()
    if args.stop_on_eof:
        def watch_parent():
            sys.stdin.buffer.read(1)
            stop.set()
        threading.Thread(target=watch_parent, daemon=True).start()
    while not stop.is_set():
        round_once(args)
        stop.wait(args.every)
    return 0


if __name__ == "__main__":
    sys.exit(main())
