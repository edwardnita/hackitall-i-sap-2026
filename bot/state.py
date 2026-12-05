"""Durable checkpoints and flushed, credential-safe tracing."""
from collections import Counter, defaultdict
from datetime import datetime, timezone
import errno
import json
import os
from pathlib import Path
import re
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


class Trace:
    def __init__(self, directory, rotate_bytes, secrets):
        self.directory = directory
        self.directory.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
        self.stem = f"live-{stamp}-{os.getpid()}"
        self.limit = rotate_bytes
        self.secrets = secrets
        self.lock = threading.Lock()
        self.file = None
        self.index = 0
        self.size = 0
        self.last_error = "-"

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
        entry = self.redact({"timeMs": time.time_ns() // 1_000_000, "kind": kind, **data})
        line = (json.dumps(entry, ensure_ascii=True, separators=(",", ":"), default=str) + "\n").encode()
        with self.lock:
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
        print(re.sub(r"[\r\n\x00-\x1f]+", " ", self.redact(line)), flush=True)


def atomic_json(path, data):
    temporary = path.with_name(f".{path.name}.{uuid4().hex}.tmp")
    try:
        with temporary.open("w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=True, separators=(",", ":"), allow_nan=False)
            file.flush()
            os.fsync(file.fileno())
        os.replace(temporary, path)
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
