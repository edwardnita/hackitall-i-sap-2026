"""Admission of team bots: a static check of the source, a guard around every callback, a smoke match.

The team bots are written by AI agents. Before one may play it has to pass a source check (only harmless
imports, no file, process or introspection access) and a smoke match with a time check. In matches every
callback runs inside a guard: an exception means "no action" on that call and is counted, never a crashed match.
"""
import ast
from collections import Counter
from functools import lru_cache
import hashlib
import inspect
from importlib.abc import MetaPathFinder
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import re
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
POLICIES = ROOT / "sim" / "policies"
PREFIX = "field_"  # the guarded copy of team_x lives in the registry as field_team_x

ALLOWED_IMPORTS = {
    "math", "random", "collections", "itertools", "functools", "dataclasses", "typing", "heapq", "bisect",
    "statistics", "operator", "enum", "copy", "json", "re", "time", "abc", "decimal", "fractions", "numbers",
    "string", "array", "__future__",
}
ALLOWED_PROJECT = {"common", "sim.policies.common"}  # the documented helpers (SKU, order, quote, rounded)
ALLOWED_HELPERS = {"SKU", "order", "quote", "rounded"}
DENIED_NAMES = {
    "open", "exec", "eval", "compile", "__import__", "globals", "locals", "vars", "input", "breakpoint",
    "os", "sys", "subprocess", "socket", "importlib", "__builtins__", "builtins", "memoryview", "exit", "quit",
}
DENIED_ATTRS = {
    "__subclasses__", "__globals__", "__builtins__", "__dict__", "__code__", "__mro__", "__bases__", "__base__",
    "__import__", "__loader__", "__spec__", "__file__", "__closure__", "__func__", "__self__", "__module__",
    "__getattribute__", "__reduce__", "__reduce_ex__", "__setattr__", "__delattr__", "f_globals", "f_locals",
    "f_back", "gi_frame", "cr_frame", "tb_frame", "system", "popen",
}
REFLECT = {"getattr", "setattr", "delattr", "hasattr"}

# A bot is refused after the smoke match when its decisions are this slow or this broken.
P99_MS = 150.0
MAX_MS = 2000.0
SMOKE_WALL_S = 30.0
ERROR_SHARE = .2
CACHE_VERSION = 4


def static_check(source):
    """Return a list of reasons the source is refused (empty = accepted)."""
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError, RecursionError):
        return ["invalid Python source"]
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_IMPORTS or alias.asname in DENIED_NAMES:
                    bad.append(f"import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if node.level:
                if node.level != 1 or module not in ALLOWED_PROJECT:
                    bad.append(f"relative import {'.' * node.level}{module}")
                elif any(a.name not in ALLOWED_HELPERS for a in node.names):
                    bad.append("import from .common beyond the documented helpers")
            elif module in ALLOWED_PROJECT:
                if any(a.name not in ALLOWED_HELPERS for a in node.names):
                    bad.append("import from common beyond the documented helpers")
            elif module not in ALLOWED_IMPORTS or any(a.name in DENIED_NAMES or a.name == "*" or a.name.startswith("_")
                                                           for a in node.names):
                bad.append(f"from {module} import")
        elif isinstance(node, ast.Name):
            if node.id in DENIED_NAMES:
                bad.append(f"name {node.id}")
        elif isinstance(node, ast.Attribute):
            if node.attr in DENIED_ATTRS or node.attr in DENIED_NAMES:
                bad.append(f"attribute {node.attr}")
        elif isinstance(node, ast.Call):
            f = node.func
            if isinstance(f, ast.Name) and f.id in REFLECT and len(node.args) >= 2:
                key = node.args[1]
                if not isinstance(key, ast.Constant) or not isinstance(key.value, str):
                    bad.append(f"{f.id} with a computed name")
                elif key.value.startswith("_") and key.value.endswith("__"):
                    bad.append(f"{f.id} on {key.value}")
    if not any(isinstance(n, ast.ClassDef) and n.name == "Policy" for n in tree.body):
        bad.append("no class Policy")
    return sorted(set(bad))


# ------------------------------------------------------------------------------------ guard --
ERRORS = Counter()      # label -> exceptions in the current match
SLOW = {}               # label -> [calls, total ns, max ns] in the current match
CURRENT = [None]        # label whose callback is running (who to blame when a match times out)
SAMPLES = None          # individual callback timings, smoke only
LAST_ERROR = {}         # label -> type of the last exception


def begin_match(sample=False):
    global SAMPLES
    SAMPLES = [] if sample else None
    ERRORS.clear()
    SLOW.clear()
    LAST_ERROR.clear()
    CURRENT[0] = None


def _valid(action):
    if type(action) is not dict:
        return False
    if "method" in action:
        path = action.get("path")
        ok = type(action.get("method")) is str and type(path) is str and len(path) <= 512
    else:
        kind = action.get("type")
        ok = (kind == "contract" or (kind == "cancel" and type(action.get("contractId")) is int)
              or (kind == "price" and type(action.get("storeId")) is int))
    if not ok:
        return False
    try:
        json.dumps(action, ensure_ascii=False, allow_nan=False).encode("utf-8")
    except (TypeError, ValueError, UnicodeError, RecursionError):
        return False
    return True


def guard(cls, label):
    """Treat callback exceptions as silence and count them by policy label."""
    clock = time.perf_counter_ns

    def fail(error):
        ERRORS[label] += 1
        LAST_ERROR[label] = type(error).__name__

    def invoke(method, args=(), consume=None):
        previous, CURRENT[0] = CURRENT[0], label
        started = clock() if SAMPLES is not None else None
        try:
            result = method(*args)
            return consume(result) if consume else result
        except (Exception, SystemExit, KeyboardInterrupt, GeneratorExit) as error:
            fail(error)
            return None
        finally:
            if started is not None:
                elapsed = clock() - started
                slot = SLOW.setdefault(label, [0, 0, 0])
                slot[0] += 1
                slot[1] += elapsed
                slot[2] = max(slot[2], elapsed)
                SAMPLES.append(elapsed)
            CURRENT[0] = previous

    def stream_actions(stream):
        # Generator execution is timed too, including the first yield.
        def advance(method, *args):
            def step():
                try:
                    action = method(*args)
                except StopIteration:
                    return None
                if not _valid(action):
                    raise ValueError("Malformed action")
                return action
            return invoke(step)

        action = advance(next, stream)
        while action is not None:
            status = yield action
            action = advance(stream.send, status)

    def validate_actions(out):
        if out is None:
            return None
        if inspect.isgenerator(out):
            return stream_actions(out)
        items = list(out)
        if not all(map(_valid, items)):
            raise ValueError("Malformed action")
        return items

    def validate_bid(amount):
        if amount is not None and type(amount) is not int:
            raise ValueError("Bid is not an integer")
        return amount

    class Guarded(cls):
        def __init__(self, *args, **kwargs):
            def construct():
                super(Guarded, self).__init__(*args, **kwargs)
                return True
            self._field_ready = invoke(construct)

        def _field_call(self, name, args, consume=None):
            if self._field_ready:
                def callback():
                    method = getattr(super(Guarded, self), name, None)
                    return method(*args) if method is not None else None
                return invoke(callback, consume=consume)
            return None

        def reset(self, view):
            self._field_call("reset", (view,))

        def on_auction(self, view):
            return self._field_call("on_auction", (view,), validate_bid)

        def on_tick(self, view):
            return self._field_call("on_tick", (view,), validate_actions)

        def on_award(self, view):
            return self._field_call("on_award", (view,), validate_actions)

    for optional in ("on_bid_result", "on_response"):
        if callable(getattr(cls, optional, None)):
            def hook(self, *args, _name=optional):
                return self._field_call(_name, args)
            setattr(Guarded, optional, hook)
    Guarded.__name__ = Guarded.__qualname__ = f"Guarded_{label}"
    try:
        Guarded.__signature__ = inspect.signature(cls)
    except (TypeError, ValueError):
        pass
    return Guarded


class SkipUnscreenedTeams(MetaPathFinder):
    """Keep the shared registry's eager discovery from importing team source."""
    def find_spec(self, fullname, path=None, target=None):
        if fullname.startswith("sim.policies.team_"):
            raise ModuleNotFoundError(fullname)


def registry():
    finder = SkipUnscreenedTeams()
    sys.meta_path.insert(0, finder)
    try:
        from ..policies import REGISTRY
        return REGISTRY
    finally:
        sys.meta_path.remove(finder)


@lru_cache(maxsize=64)
def compiled(source, path):
    return compile(source, str(path), "exec")


def install(label, source):
    """Load fresh module state from the admitted bytes, without using a .pyc."""
    key = f"{PREFIX}{label}"
    policies = registry()
    name = f"sim.policies.{label}"
    path = POLICIES / f"{label}.py"
    module = module_from_spec(spec_from_file_location(name, path))
    sys.modules[name] = module
    try:
        exec(compiled(source, path), module.__dict__)
        if not isinstance(module.Policy, type):
            raise TypeError("Policy must be a class")
        for callback in ("on_auction", "on_tick"):
            if not callable(getattr(module.Policy, callback, None)):
                raise TypeError(f"Missing {callback}")
        wrapped = guard(module.Policy, label)
    except (Exception, SystemExit):
        sys.modules.pop(name, None)
        raise
    policies[key] = wrapped


def smoke(label, source):
    """Play one short match and check the guarded bot's own decision times."""
    from . import play
    import random

    random.seed(4242)
    started = time.monotonic()
    begin_match(sample=True)
    play.alarm(SMOKE_WALL_S)
    try:
        install(label, source)
        rows = play.smoke_match(label)
    except play.Timeout:
        return dict(ok=False, reason=f"smoke match exceeded {SMOKE_WALL_S:.0f} seconds")
    except (Exception, SystemExit) as error:
        return dict(ok=False, reason=f"smoke match failed ({type(error).__name__})")
    finally:
        play.alarm(0)
    calls, _, worst = SLOW.get(label, [0, 0, 0])
    timings = sorted(SAMPLES)
    p99 = timings[int(.99 * (len(timings) - 1))] / 1e6 if timings else 0
    worst_ms = worst / 1e6
    errors = ERRORS[label]
    me = next(r for r in rows if r["team"] == "House 01")
    out = dict(ok=True, reason="", p99_ms=round(p99, 2), max_ms=round(worst_ms, 1),
               errors=errors, calls=calls, seconds=round(time.monotonic() - started, 2),
               rank=me["rank"], outposts=me["outposts_won"])
    if errors and errors >= ERROR_SHARE * max(1, calls):
        out.update(ok=False, reason=f"raises in {errors} of {calls} calls ({LAST_ERROR[label]})")
    elif p99 > P99_MS or worst_ms > MAX_MS:
        out.update(ok=False, reason=f"too slow per decision (p99 {p99:.0f} ms, worst {worst_ms:.0f} ms)")
    return out


def team_files():
    return {p.stem: p for p in sorted(POLICIES.glob("team_*.py"))
            if re.fullmatch(r"team_[a-z0-9_-]+", p.stem)}


def admit(cache_path, run_smokes, strikes=None):
    """Rescan the disk and cache smoke results by label and source hash."""
    from .study import load_json, save_json

    cache = load_json(cache_path, {})
    if cache.get("version") != CACHE_VERSION:
        cache = {"version": CACHE_VERSION, "checks": {}}
    checks = cache["checks"]
    admitted, rejected, pending, sources = {}, {}, {}, {}
    for label, path in team_files().items():
        try:
            source = path.read_bytes()
            decoded = source.decode("utf-8-sig")
        except (OSError, UnicodeDecodeError):
            rejected[label] = "unreadable UTF-8 source"
            continue
        digest = hashlib.sha256(source).hexdigest()
        key = f"{label}|{digest}"
        if (strikes or {}).get(key, 0) >= 3:
            rejected[label] = f"timed out in {strikes[key]} matches"
            continue
        sources[label] = (source, digest)
        if key in checks:
            continue
        reasons = static_check(decoded)
        if reasons:
            checks[key] = dict(ok=False, reason="source check (" + ", ".join(sorted(set(reasons)))[:220] + ")")
        else:
            pending[label] = (label, source)
    for label, result in run_smokes(pending):
        digest = sources[label][1]
        checks[f"{label}|{digest}"] = result
        outcome = "ok" if result["ok"] else result["reason"]
        print(f"Admission {label} {digest[:10]}: {outcome}", flush=True)
    deferred = []
    for label, (source, digest) in sources.items():
        result = checks.get(f"{label}|{digest}")
        if result is None:
            deferred.append(label)
        elif result["ok"]:
            admitted[label] = (source, digest)
        else:
            rejected[label] = result["reason"]
    save_json(cache_path, cache)
    return admitted, rejected, deferred
