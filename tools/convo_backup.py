#!/usr/bin/env python3
"""Encrypted backup of every hackathon AI conversation, for a Windows PC if the server is lost (hackathon only).

Collects the FLIK chats of this project (plus the owner's main hackathon chat in the flik project), their Claude and
Codex sessions, every Claude/Codex session that ran in this repository (Codex jobs included) and the repository's
agent logs. Adds a readable Markdown copy of each conversation, packs it as .tar.gz, encrypts it to the server's
backup recovery key (age), keeps the last three locally and uploads them to Google Drive, "FLIK backups/hackathon/".
The recovery key itself is never read or uploaded.

    python3 tools/convo_backup.py [--no-upload]
"""
import argparse
import io
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
import time
from datetime import datetime
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
WORKSPACE = REPO.parent
FLIK = WORKSPACE / "flik"
HOMES = [FLIK / "home", Path("/home/eduard")]
CONFIG = Path("/home/eduard/.config/ai-server-backup/config.json")
OUT = Path("/home/eduard/AI-Server-Backups/hackathon")
REMOTE_DIR = "hackathon"
KEEP = 3
MAIN_CHATS = {"flik%235cf58d.json"}  # the owner's hackathon chat lives in the flik project
LOG_SKIP = {"playground"}  # generated page data, not conversations

WINDOWS = """HACKATHON CONVERSATIONS: OPEN ON WINDOWS
=========================================
Use only if the server is lost. This file is encrypted to the server's backup recovery key.

1. Download age for Windows (age-v1.x-windows-amd64.zip) from https://github.com/FiloSottile/age/releases
   and unzip it, e.g. to C:\\age.
2. Put this backup and your recovery key file (recovery-key.txt) in one folder, e.g. C:\\FLIK-hack.
3. In PowerShell, in that folder:
     C:\\age\\age.exe -d -i recovery-key.txt -o hack.tar.gz <backup-file>.tar.gz.age
     tar -xzf hack.tar.gz
   Then delete the recovery key copy from that folder.
4. Open readable\\ for every conversation as Markdown (newest first in INDEX.md).
   raw\\ has the original files: claude\\ (Claude Code sessions), codex\\ (Codex sessions),
   flik-chats\\ (FLIK chat records), repo-logs\\ (Codex job logs, briefs and results).
   The code itself is on GitHub: edwardnita/hackitall-i-sap-2026.
"""


def chats():
    """FLIK chat records of the hackathon: (file, record)."""
    for f in sorted((FLIK / "state/chats").glob("*.json")):
        try:
            d = json.loads(f.read_text())
        except (OSError, ValueError):
            continue
        if d.get("project") == REPO.name or f.name in MAIN_CHATS:
            yield f, d


def session_files(session_ids):
    """Claude and Codex session files that belong to the hackathon."""
    found = {}
    for home in HOMES:
        projects = home / ".claude/projects"
        if projects.is_dir():
            for f in projects.glob("*/*.jsonl"):
                if f.stem in session_ids or f.parent.name == "-home-eduard-Desktop-ai-server-" + REPO.name:
                    found[f] = ("claude", f.relative_to(projects))
                    side = f.with_suffix("")  # subagent transcripts of the same session
                    if side.is_dir():
                        for g in side.rglob("*.jsonl"):
                            found[g] = ("claude", g.relative_to(projects))
        sessions = home / ".codex/sessions"
        if sessions.is_dir():
            for f in sessions.rglob("*.jsonl"):
                try:
                    with open(f) as fh:
                        meta = json.loads(fh.readline()).get("payload", {})
                except (OSError, ValueError):
                    continue
                if meta.get("id") in session_ids or str(meta.get("cwd", "")).startswith(str(REPO)):
                    found[f] = ("codex", f.relative_to(sessions))
    return found


def texts(content):
    if isinstance(content, str):
        return [content]
    out = []
    for part in content or []:
        if not isinstance(part, dict):
            continue
        kind = part.get("type")
        if kind in ("text", "input_text", "output_text"):
            out.append(part.get("text", ""))
        elif kind == "tool_use":
            out.append(f"*[tool: {part.get('name')}]*")
    return out


SKIP_TEXT = re.compile(r"^\s*<(system-reminder|environment_context|user_instructions|permissions)", re.S)
WRAPPERS = [re.compile(r"<(unzet-parallel|flik-pc|system-reminder)>.*?</\1>\s*", re.S),
            re.compile(r"F\.L\.I\.K\. shared context snapshot.*?\n\nF\.L\.I\.K\. rules the user set.*?\n(\{.*?\}\n)?\s*", re.S)]


def clean(text):
    for pattern in WRAPPERS:
        text = pattern.sub("", text)
    return text.strip()


def readable(kind, path):
    """Markdown of the user/assistant text of one session; tool output is left in the raw file."""
    lines, first, cwd = [], None, ""
    with open(path, errors="replace") as fh:
        for raw in fh:
            try:
                d = json.loads(raw)
            except ValueError:
                continue
            stamp = d.get("timestamp", "")
            first = first or stamp
            if kind == "claude":
                cwd = cwd or d.get("cwd", "")
                role = d.get("type")
                if role not in ("user", "assistant") or d.get("isMeta"):
                    continue
                parts = texts((d.get("message") or {}).get("content"))
            else:
                p = d.get("payload") or {}
                cwd = cwd or p.get("cwd", "")
                if p.get("type") != "message" or p.get("role") not in ("user", "assistant"):
                    continue
                role, parts = p["role"], texts(p.get("content"))
            parts = [clean(t) for t in parts if not SKIP_TEXT.match(t)]
            parts = [t for t in parts if t]
            if parts:
                who = "**Eduard / prompt**" if role == "user" else "**Assistant**"
                lines.append(f"### {who} · {stamp[:19].replace('T', ' ')}\n\n" + "\n\n".join(parts) + "\n")
    head = f"# {kind.title()} session {path.stem}\n\n- Started: {first}\n- Folder: {cwd}\n- Raw: raw/{kind}/...\n\n"
    return first or "", head + "\n".join(lines)


def build(stage):
    chat_records = list(chats())
    ids = {d.get("sessionId") for _, d in chat_records if d.get("sessionId")}
    ids |= {d.get("thread") for _, d in chat_records if d.get("thread")}
    files = session_files(ids)
    titles = {d.get("sessionId"): (d.get("title") or "").strip() for _, d in chat_records}
    raw = stage / "raw"
    for f, d in chat_records:
        dest = raw / "flik-chats" / f.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(f.read_bytes())
    index = []
    for f, (kind, rel) in sorted(files.items()):
        dest = raw / kind / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(f.read_bytes())
        if f.parent.name == "subagents" or "subagents" in rel.parts:
            continue
        started, text = readable(kind, f)
        if text.count("### ") == 0:
            continue
        name = f"{started[:10] or 'undated'}-{kind}-{(f.stem[:8] if kind == 'claude' else f.stem[-8:])}.md"
        (stage / "readable").mkdir(exist_ok=True)
        (stage / "readable" / name).write_text(text)
        title = titles.get(f.stem) or next((l[:90] for l in text.split("\n\n")[3:4]), "")
        index.append((started, name, kind, title.replace("\n", " ")[:90]))
    logs = REPO / "logs"
    for f in logs.rglob("*") if logs.is_dir() else []:
        rel = f.relative_to(logs)
        if f.is_file() and rel.parts[0] not in LOG_SKIP and f.suffix in (".log", ".md", ".txt", ".json", ".jsonl", ""):
            dest = raw / "repo-logs" / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(f.read_bytes())
    index.sort(reverse=True)
    (stage / "readable").mkdir(exist_ok=True)
    (stage / "readable/INDEX.md").write_text(
        "# Hackathon conversations (newest first)\n\n"
        + "\n".join(f"- {s[:16].replace('T', ' ')} · {k} · [{t or n}]({n})" for s, n, k, t in index) + "\n")
    (stage / "OPEN-ON-WINDOWS.txt").write_text(WINDOWS)
    return len(chat_records), len(files), len(index)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-upload", action="store_true")
    args = ap.parse_args()
    cfg = json.loads(CONFIG.read_text())
    OUT.mkdir(parents=True, exist_ok=True, mode=0o700)
    name = f"hackathon-convos-{datetime.now().strftime('%Y%m%dT%H%M')}.tar.gz.age"
    with tempfile.TemporaryDirectory(prefix=".convos-", dir=OUT) as tmp:
        stage = Path(tmp) / "hackathon-conversations"
        stage.mkdir()
        n_chats, n_files, n_readable = build(stage)
        buf = io.BytesIO()
        with tarfile.open(fileobj=buf, mode="w:gz", compresslevel=6) as tar:
            tar.add(stage, arcname=stage.name)
        partial = OUT / (name + ".partial")
        with open(partial, "wb") as fh:
            os.chmod(partial, 0o600)
            subprocess.run([cfg["age"], "-r", cfg["recipient"]], input=buf.getvalue(), stdout=fh, check=True)
    os.replace(partial, OUT / name)
    (OUT / "OPEN-ON-WINDOWS.txt").write_text(WINDOWS)
    size = (OUT / name).stat().st_size
    kept = sorted(OUT.glob("hackathon-convos-*.tar.gz.age"))
    print(f"{name}: {n_chats} FLIK chats, {n_files} session files, {n_readable} readable, {size / 1e6:.1f} MB")
    if args.no_upload:
        return 0
    dest = cfg.get("cloud_destination") or {}
    env = dict(os.environ, HOME="/home/eduard", RCLONE_CONFIG=dest["config"])
    remote = f"{dest['remote']}/{REMOTE_DIR}"
    rc = [dest["rclone"], "--retries", "5", "--low-level-retries", "20", "-q"]
    for f in (OUT / name, OUT / "OPEN-ON-WINDOWS.txt"):
        subprocess.run([*rc, "copyto", str(f), f"{remote}/{f.name}"], env=env, check=True, timeout=3600)
    listed = subprocess.run([*rc, "lsf", remote], env=env, check=True, capture_output=True, text=True).stdout.split()
    if name not in listed:
        print("upload not visible on Drive; keeping older copies", file=sys.stderr)
        return 1
    old = sorted(f for f in listed if f.startswith("hackathon-convos-"))[:-KEEP]
    for f in old:  # only after the new copy is confirmed on Drive
        subprocess.run([*rc, "deletefile", "--drive-use-trash=false", f"{remote}/{f}"], env=env, check=False)
    for f in kept[:-KEEP]:
        f.unlink()
    print(f"uploaded to Drive: FLIK backups/{REMOTE_DIR}/{name}; removed {len(old)} older")
    return 0


if __name__ == "__main__":
    sys.exit(main())
