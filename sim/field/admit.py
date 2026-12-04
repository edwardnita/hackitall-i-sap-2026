"""Admission of team bots: a static check of the source, a guard around every callback, a smoke match.

The team bots are written by AI agents. Before one may play it has to pass a source check (only harmless
imports, no file, process or introspection access) and a smoke match with a time check. In matches every
callback runs inside a guard: an exception means "no action" on that call and is counted, never a crashed match.
"""
import ast
from collections import Counter
import hashlib
import inspect
import json
from pathlib import Path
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
SMOKE_WALL_S = 240.0
ERROR_SHARE = .2
DEAD_AFTER = 50  # errors in one match after which a bot stays silent for the rest of it


def file_hash(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:10]


def static_check(source):
    """Return a list of reasons the source is refused (empty = accepted)."""
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError) as error:
        return [f"does not parse: {error}"]
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in ALLOWED_IMPORTS:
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
            elif module.split(".")[0] not in ALLOWED_IMPORTS:
                bad.append(f"from {module} import")
        elif isinstance(node, ast.Name):
            if node.id in DENIED_NAMES:
                bad.append(f"name {node.id}")
        elif isinstance(node, ast.Attribute):
            if node.attr in DENIED_ATTRS:
                bad.append(f"attribute {node.attr}")
        elif isinstance(node, ast.Call):
            f = node.func
            if isinstance(f, ast.Name) and f.id in REFLECT and len(node.args) >= 2:
                key = node.args[1]
                if not isinstance(key, ast.Constant) or not isinstance(key.value, str):
                    bad.append(f"{f.id} with a computed name")
                elif key.value.startswith("_") and key.value.endswith("__"):
                    bad.append(f"{f.id} on {key.value}")
        elif isinstance(node, (ast.Global, ast.Nonlocal)):
            continue
    if not any(isinstance(n, ast.ClassDef) and n.name == "Policy" for n in tree.body):
        bad.append("no class Policy")
    return sorted(set(bad))


# ------------------------------------------------------------------------------------ guard --
ERRORS = Counter()      # label -> exceptions in the current match
SLOW = {}               # label -> [calls, total ns, max ns] in the current match
CURRENT = [None]        # label whose callback is running (who to blame when a match times out)
LAST_ERROR = {}         # label -> text of the last exception


def begin_match():
    ERRORS.clear()
    SLOW.clear()
    LAST_ERROR.clear()
    CURRENT[0] = None


def _valid(action):
    if not isinstance(action, dict):
        return False
    if "method" in action:
        ok = isinstance(action.get("method"), str) and isinstance(action.get("path"), str)
    else:
        kind = action.get("type")
        ok = kind == "contract" or (kind == "cancel" and "contractId" in action) or (kind == "price" and "storeId" in action)
    if not ok:
        return False
    try:
        json.dumps(action)
    except (TypeError, ValueError):
        return False
    return True


def guard(cls, label):
    """A subclass of a team's Policy whose callbacks cannot raise into the match."""
    perf = time.perf_counter_ns

    def fail(error):
        ERRORS[label] += 1
        LAST_ERROR[label] = f"{type(error).__name__}: {error}"[:200]

    def call(self, name, args, default=None):
        if self._field_dead:
            return default
        method = getattr(super(Guarded, self), name, None)
        if method is None:
            return default
        previous, CURRENT[0] = CURRENT[0], label
        t0 = perf()
        try:
            return method(*args)
        except Exception as error:  # noqa: BLE001 - a team bot's bug is "no action", not a crashed match
            fail(error)
            if ERRORS[label] >= DEAD_AFTER:
                self._field_dead = True
            return default
        finally:
            dt = perf() - t0
            slot = SLOW.get(label)
            if slot is None:
                slot = SLOW[label] = [0, 0, 0]
            slot[0] += 1
            slot[1] += dt
            if dt > slot[2]:
                slot[2] = dt
            CURRENT[0] = previous

    def safe_stream(stream):
        # A bot that yields dependent requests gets each status back; a bug inside ends its turn.
        try:
            action = next(stream)
            while True:
                if not _valid(action):
                    raise ValueError("malformed action")
                status = yield action
                previous, CURRENT[0] = CURRENT[0], label
                try:
                    action = stream.send(status)
                finally:
                    CURRENT[0] = previous
        except StopIteration:
            return
        except Exception as error:  # noqa: BLE001
            fail(error)
            return

    def actions(self, name, view):
        out = call(self, name, (view,))
        if not out:
            return None
        if hasattr(out, "send"):
            return safe_stream(out)
        try:
            items = list(out)
        except Exception as error:  # noqa: BLE001
            fail(error)
            return None
        clean = [a for a in items if _valid(a)]
        if len(clean) != len(items):
            ERRORS[label] += 1
            LAST_ERROR[label] = "malformed action"
        return clean

    class Guarded(cls):
        field_label = label

        def __init__(self, *args, **kwargs):
            self._field_dead = False
            try:
                super().__init__(*args, **kwargs)
            except Exception as error:  # noqa: BLE001
                fail(error)
                self._field_dead = True

        def reset(self, view):
            return call(self, "reset", (view,))

        def on_auction(self, view):
            amount = call(self, "on_auction", (view,))
            if amount is None or isinstance(amount, (int, float, str)):
                return amount
            ERRORS[label] += 1
            LAST_ERROR[label] = "bid is not a number"
            return None

        def on_tick(self, view):
            return actions(self, "on_tick", view)

        def on_award(self, view):
            return actions(self, "on_award", view)

    for optional in ("on_bid_result", "on_response"):
        if callable(getattr(cls, optional, None)):
            def hook(self, *args, _name=optional):
                return call(self, _name, args)
            setattr(Guarded, optional, hook)
    Guarded.__name__ = Guarded.__qualname__ = f"Guarded_{label}"
    try:
        Guarded.__signature__ = inspect.signature(cls)
    except (TypeError, ValueError):
        pass
    return Guarded


def install(labels):
    """Put the guarded copies of these team bots in the registry (worker side)."""
    from ..policies import REGISTRY
    for label in labels:
        if label in REGISTRY and PREFIX + label not in REGISTRY:
            REGISTRY[PREFIX + label] = guard(REGISTRY[label], label)


# ------------------------------------------------------------------------------- smoke match --
def smoke(label):
    """One short match with the bot in seat 1. Returns dict(ok, reason, p99_ms, max_ms, errors, seconds)."""
    from .. import mapgen, tournament
    from ..policies import REGISTRY, TEAM_ERRORS
    from . import play
    if label in TEAM_ERRORS or label not in REGISTRY:
        return dict(ok=False, reason="does not import: " + TEAM_ERRORS.get(label, "no Policy").strip().splitlines()[-1][:160])
    install([label])
    begin_match()
    play.alarm(SMOKE_WALL_S)
    t0 = time.time()
    try:
        data = mapgen.generate(4242, 20, family="default_like", outposts_per_team=2)
        outline, stores, zones = mapgen._renderer_data(data)
        map_data = data, tournament.freeze(dict(outline=outline, stores=stores, zones=zones))
        rivals = ["reference"] * 9 + ["ours_v2"] * 5 + ["blind_opus", "blind_astra", "blind_sol", "zone_follower", "late_starter"]
        field = [(1, PREFIX + label, {})] + [(i + 2, name, {}) for i, name in enumerate(rivals)]
        settings = dict(playingTicks=300, auctionStrategy="SEQUENTIAL", auctionRoundDurationSeconds=10,
                        auctionMaxStoresPerTeam=2, startingBalance=100000)
        rows, extra = tournament.play(field, None, settings, 4242, "seeded", announced=True, trace=True, map_data=map_data)
    except play.Timeout:
        return dict(ok=False, reason=f"the smoke match did not finish in {SMOKE_WALL_S:.0f} s", seconds=round(time.time() - t0, 1))
    except Exception as error:  # noqa: BLE001
        return dict(ok=False, reason=f"the smoke match crashed: {type(error).__name__}: {error}"[:200])
    finally:
        play.alarm(0)
    seconds = time.time() - t0
    calls, total, worst = SLOW.get(label, [0, 0, 0])
    ns = extra["callback_ns"]
    p99 = max(ns[k]["p99"] for k in ("auction", "tick")) / 1e6
    worst_ms = max(worst, max(ns[k]["max"] for k in ("auction", "tick"))) / 1e6
    errors = ERRORS[label]
    me = next(r for r in rows if r["team"] == "House 01")
    out = dict(ok=True, reason="", p99_ms=round(p99, 2), max_ms=round(worst_ms, 1), errors=errors, calls=calls,
               seconds=round(seconds, 1), rank=me["rank"], outposts=me["outposts_won"])
    if errors and errors >= ERROR_SHARE * max(1, calls):
        out.update(ok=False, reason=f"raises in {errors} of {calls} calls ({LAST_ERROR.get(label, '')})")
    elif p99 > P99_MS or worst_ms > MAX_MS:
        out.update(ok=False, reason=f"too slow per decision: p99 {p99:.0f} ms, worst {worst_ms:.0f} ms")
    return out


def team_files():
    return {p.stem: p for p in sorted(POLICIES.glob("team_*.py"))}


def admit(cache_path, pool=None, strikes=None, log=print):
    """Check every team bot on disk. Returns (admitted {label: hash}, rejected {label: reason}).

    Results are remembered per file hash in cache_path, so an unchanged bot is not played again.
    `pool` is a multiprocessing pool to run the smoke matches in (None: in this process).
    `strikes` is {label|hash: matches that timed out inside this bot} from earlier rows.
    """
    try:
        cache = json.loads(Path(cache_path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        cache = {}
    admitted, rejected, todo = {}, {}, []
    for label, path in team_files().items():
        try:
            source = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as error:
            rejected[label] = f"unreadable: {error}"
            continue
        digest = hashlib.sha256(source.encode("utf-8")).hexdigest()[:10]
        key = f"{label}|{digest}"
        if (strikes or {}).get(key, 0) >= 3:
            rejected[label] = f"timed out in {strikes[key]} matches"
            continue
        known = cache.get(key)
        if known is None:
            reasons = static_check(source)
            if reasons:
                known = cache[key] = dict(ok=False, reason="source check: " + "; ".join(reasons)[:300])
            else:
                todo.append((label, digest, key))
                continue
        if known["ok"]:
            admitted[label] = digest
        else:
            rejected[label] = known["reason"]
    if todo:
        if pool is None:
            results = [smoke(label) for label, _, _ in todo]
        else:
            pending = [pool.apply_async(smoke, (label,)) for label, _, _ in todo]
            results = []
            for (label, _, _), job in zip(todo, pending):
                try:
                    results.append(job.get(timeout=SMOKE_WALL_S * 3 + 120))
                except Exception as error:  # noqa: BLE001 - includes the pool's TimeoutError
                    results.append(dict(ok=False, reason=f"the smoke match did not return: {type(error).__name__}"))
        for (label, digest, key), result in zip(todo, results):
            cache[key] = result
            if result["ok"]:
                admitted[label] = digest
            else:
                rejected[label] = result["reason"]
            log(f"admission {label} {digest}: " + ("ok" if result["ok"] else "REFUSED, " + result["reason"])
                + (f" (p99 {result.get('p99_ms')} ms, {result.get('errors')} errors)" if "p99_ms" in result else ""))
        tmp = Path(str(cache_path) + ".tmp")
        tmp.parent.mkdir(parents=True, exist_ok=True)
        tmp.write_text(json.dumps(cache, indent=1, sort_keys=True), encoding="utf-8")
        tmp.replace(cache_path)
    return admitted, rejected
