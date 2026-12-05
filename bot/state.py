"""Durable checkpoints and flushed, credential-safe tracing."""
from collections import Counter, defaultdict
from datetime import datetime, timezone
import errno
import json
import os
from pathlib import Path
from queue import Empty, Full, Queue
import re
import sys
import threading
from tempfile import gettempdir
import time
from uuid import uuid4


class AlreadyRunning(Exception):
    pass


class InstanceLock:
    def __init__(self, scope):
        # Independent of the selected working directory and log directory.
        folder = Path(gettempdir()) / "spice-rush-locks"
        folder.mkdir(exist_ok=True)
        self.file = (folder / f"{scope}.lock").open("a+b")
        if self.file.tell() == 0:
            self.file.write(b"0")
            self.file.flush()
        self.file.seek(0)
        try:
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(self.file.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(self.file.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            self.file.close()
            raise AlreadyRunning from exc

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.file.close()


class Console:
    def __init__(self, stream):
        self.pending = Queue(1)
        try:
            fd = stream.fileno()
        except (AttributeError, OSError, ValueError):
            self.enabled = False
        else:
            self.enabled = True
            threading.Thread(target=self.write, args=(fd,), name="spice-console", daemon=True).start()

    def show(self, line):
        if self.enabled:
            try:
                self.pending.put_nowait(line)
            except Full:
                pass

    def write(self, fd):
        while (line := self.pending.get()) is not None:
            try:
                # Raw I/O keeps an unresponsive console from holding Python's
                # stdout lock. ASCII is portable across Windows code pages.
                os.write(fd, (line + "\n").encode("ascii", errors="backslashreplace"))
            except Exception:
                pass

    def close(self):
        try:
            self.pending.get_nowait()
        except Empty:
            pass
        self.show(None)


class Trace:
    def __init__(self, directory, rotate_bytes, secrets):
        self.directory = directory
        self.directory.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
        self.stem = f"live-{stamp}-{os.getpid()}"
        self.limit = rotate_bytes
        self.secrets = secrets
        self.file = None
        self.index = 0
        self.size = 0
        self.last_error = "-"
        self.console = Console(sys.stdout)
        self.pending = Queue(2048)
        self.writer = threading.Thread(target=self.write_logs, name="spice-trace", daemon=True)
        self.writer.start()

    def redact(self, value):
        if isinstance(value, str):
            for secret in self.secrets:
                value = value.replace(secret, "<redacted>")
            return value
        if isinstance(value, dict):
            return {self.redact(k): "<redacted>" if str(k).lower() in
                    {"x-api-key", "x-admin-secret", "apikey", "adminsecret", "authorization", "set-cookie"}
                    else self.redact(v) for k, v in value.items()}
        if isinstance(value, (list, tuple)):
            return [self.redact(v) for v in value]
        return value

    def log(self, kind, **data):
        try:
            self.pending.put_nowait({"timeMs": time.time_ns() // 1_000_000, "kind": kind, **data})
        except Full:
            self.last_error = "trace queue full"

    def write_logs(self):
        while (entry := self.pending.get()) is not None:
            try:
                self.write_log(self.redact(entry))
            except Exception:
                self.last_error = "trace write failed"
        if self.file is not None:
            self.file.close()

    def close(self):
        self.console.close()
        self.pending.put(None)
        self.writer.join()

    def write_log(self, entry):
        line = (json.dumps(entry, ensure_ascii=True, separators=(",", ":"), default=str) + "\n").encode()
        if self.file is None or self.size + len(line) > self.limit:
            if self.file is not None:
                self.file.close()
            self.file = (self.directory / f"{self.stem}-{self.index:03d}.jsonl").open("ab")
            self.index += 1
            self.size = 0
        self.file.write(line)
        self.file.flush()
        self.size += len(line)

    def error(self, location, error):
        self.last_error = self.redact(f"{location} {error}")
        self.log("error", location=location, error=str(error))

    def status(self, view):
        line = (f"{view['phase']} tick={view['tick']} balance={view['me']['balance']} "
                f"outposts={len(view['market']['stores'])} error={self.last_error}")
        self.console.show(re.sub(r"[\r\n\x00-\x1f]+", " ", self.redact(line)))


class Snapshots:
    """Keep only the latest pending full snapshot while disk writes catch up."""
    def __init__(self, path, memory_path, trace):
        self.path, self.memory_path, self.trace = path, memory_path, trace
        self.condition = threading.Condition()
        self.pending = None
        self.stopping = False
        self.worker = threading.Thread(target=self.run, name="spice-checkpoint", daemon=True)
        self.worker.start()

    def submit(self, state, policy, memory):
        with self.condition:
            self.pending = state, policy, memory
            self.condition.notify()

    def run(self):
        stored_memory = None
        while True:
            with self.condition:
                self.condition.wait_for(lambda: self.pending is not None or self.stopping)
                if self.pending is None:
                    return
                state, policy, memory = self.pending
                self.pending = None
            try:
                state["policy"] = encode(policy)
            except Exception as exc:
                self.trace.error("policy checkpoint", exc)
                state["policy"] = None
            if memory is not None and memory is not stored_memory:
                try:
                    atomic_json(self.memory_path, self.trace.redact(memory))
                    stored_memory = memory
                except Exception as exc:
                    self.trace.error("round memory", exc)
            try:
                atomic_json(self.path, self.trace.redact(state))
            except Exception as exc:
                self.trace.error("checkpoint", exc)

    def close(self):
        with self.condition:
            self.stopping = True
            self.condition.notify()
        self.worker.join()


def append_journal(path, entry):
    line = ("\n" + json.dumps(entry, separators=(",", ":")) + "\n").encode()
    with path.open("ab") as file:
        file.write(line)
        file.flush()
        os.fsync(file.fileno())


def read_journal(path, trace):
    entries = []
    try:
        with path.open("rb") as file:
            for line in file:
                if line.strip() and line.endswith(b"\n"):
                    try:
                        entries.append(json.loads(line))
                    except ValueError:
                        trace.error("mutation journal", "skipped an incomplete record")
    except FileNotFoundError:
        return []
    except OSError as exc:
        trace.error("mutation journal", exc)
        return []
    return entries


def atomic_json(path, data):
    temporary = path.with_name(f".{path.name}.{uuid4().hex}.tmp")
    try:
        with temporary.open("w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=True, separators=(",", ":"), allow_nan=False)
            file.flush()
            os.fsync(file.fileno())
        for attempt in range(5):
            try:
                os.replace(temporary, path)
                break
            except PermissionError:
                if attempt == 4:
                    raise
                time.sleep(.01)
        if os.name != "nt":
            fd = os.open(path.parent, os.O_RDONLY)
            try:
                os.fsync(fd)
            except OSError as exc:
                if exc.errno not in (errno.EINVAL, errno.ENOTSUP):
                    raise
            finally:
                os.close(fd)
    finally:
        temporary.unlink(missing_ok=True)


def read_json(path, default, trace):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default
    except (OSError, ValueError) as exc:
        trace.error(path.name, exc)
        return default


_FACTORIES = {factory.__name__: factory for factory in (list, dict, int, float, set)}


def encode(value):
    """Preserve the policy's numeric dictionary keys and collection types without pickle."""
    if isinstance(value, defaultdict):
        factory = value.default_factory
        if factory is not None and factory not in _FACTORIES.values():
            raise TypeError("unsupported policy defaultdict factory")
        return ["defaultdict", factory.__name__ if factory else None, [[encode(k), encode(v)] for k, v in value.items()]]
    if isinstance(value, dict):
        return ["Counter" if isinstance(value, Counter) else "dict", [[encode(k), encode(v)] for k, v in value.items()]]
    if isinstance(value, (list, tuple, set)):
        return [type(value).__name__, [encode(v) for v in value]]
    if isinstance(value, float):
        return ["float", value.hex()]
    if value is None or type(value) in (str, int, bool):
        return value
    raise TypeError(f"unsupported policy state type {type(value).__name__}")


def decode(value):
    if not isinstance(value, list):
        return value
    kind, *parts = value
    if kind == "float":
        return float.fromhex(parts[0])
    if kind == "defaultdict":
        return defaultdict(_FACTORIES.get(parts[0]), ((decode(k), decode(v)) for k, v in parts[1]))
    if kind in ("dict", "Counter"):
        items = {decode(k): decode(v) for k, v in parts[0]}
        return Counter(items) if kind == "Counter" else items
    return {"list": list, "tuple": tuple, "set": set}[kind](map(decode, parts[0]))
