"""Live bot configuration and policy loading."""
from dataclasses import dataclass, field
import hashlib
import importlib
import inspect
import json
import os
from pathlib import Path
import re
import tomllib
from urllib.parse import urlsplit


@dataclass
class Config:
    url: str = field(repr=False)
    key: str = field(repr=False)
    secrets: tuple = field(repr=False)
    factory: type
    genes: dict | None
    signature: str
    log_dir: Path
    rotate_bytes: int
    timeout: float
    poll_interval: float
    games: int
    safety_net: bool

    def policy(self, announced_ticks=None, second_outpost=False):
        parameters = inspect.signature(self.factory).parameters
        kwargs = {}
        if self.genes is not None:
            genes = self.genes.copy()
            if second_outpost:
                genes["second_quantile"] = min(genes["second_quantile"], genes["site_quantile"])
                genes["second_value_fraction"] = max(.70, genes["second_value_fraction"])
                genes["cap2"] = max(100_000, genes["cap2"])
            if "genes" in parameters:
                kwargs["genes"] = genes
            elif "params" in parameters:
                kwargs["params"] = genes
            else:
                raise ValueError("configured policy must accept genes or params")
        if announced_ticks is not None:
            if "ticks" in parameters:
                kwargs["ticks"] = announced_ticks
            elif "playing_ticks" in parameters:
                kwargs["playing_ticks"] = announced_ticks
            elif "params" in parameters:
                kwargs.setdefault("params", {})["playing_ticks"] = announced_ticks
        return self.factory(**kwargs)


def environment():
    values = {}
    if Path(".env").is_file():
        for line in Path(".env").read_text(encoding="utf-8-sig").splitlines():
            name, sep, value = line.partition("=")
            if sep and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name.strip()):
                values[name.strip()] = value.strip().strip("\"'")
    return values | os.environ


def load(path):
    env = environment()
    url = env.get("GAME_URL", "").rstrip("/")
    key = env.get("TEAM_API_KEY") or env.get("TEAM_TOKEN", "")
    target = urlsplit(url)
    if (target.scheme not in ("http", "https") or not target.hostname or target.username
            or target.password or target.query or target.fragment or target.path):
        raise ValueError("GAME_URL must be an HTTP(S) origin without credentials or a path")
    _ = target.port
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", key):
        raise ValueError("set a valid TEAM_API_KEY in the environment or .env")

    raw = tomllib.loads(path.read_text(encoding="utf-8"))
    strategy = raw["policy"]
    spec = strategy["class"]
    genes, factory = None, None
    if strategy.get("genes"):
        source, label = strategy["genes"].rsplit("#", 1)
        plan = json.loads(Path(source).read_text(encoding="utf-8"))
        challenger = plan["challengers"][label]
        if "fixed" in challenger:
            from sim.policies import REGISTRY
            factory = REGISTRY[challenger["fixed"]]
            spec = f"{factory.__module__}:{factory.__qualname__}"
        else:
            genes = challenger["genes"]
            if not isinstance(genes, dict):
                raise ValueError("the challenger must provide a genes object")
    if factory is None:
        module, name = spec.split(":", 1)
        factory = getattr(importlib.import_module(module), name)
    play = raw.get("play", {})
    network = raw.get("network", {})
    logging = raw.get("logging", {})
    timeout = float(network.get("timeout", .85))
    poll = float(network.get("poll_interval", .15))
    games = play.get("games", 3)
    rotate = logging.get("rotate_bytes", 32 * 1024 * 1024)
    safety = play.get("safety_net", False)
    if not (.1 <= timeout <= 3 and .05 <= poll <= 2):
        raise ValueError("network timeout must be .1–3 s and polling .05–2 s")
    if type(games) is not int or games < 1 or type(rotate) is not int or rotate < 1024 or type(safety) is not bool:
        raise ValueError("invalid games, rotate_bytes or safety_net setting")
    if safety and (not genes or not {"site_quantile", "second_quantile", "second_value_fraction", "cap2"} <= genes.keys()
                   or "genes" not in inspect.signature(factory).parameters):
        raise ValueError("the safety net requires a policy accepting the second-outpost genes")
    log_dir = Path(env.get("BOT_LOG_DIR") or logging.get("directory", "logs"))
    scope = hashlib.sha256(f"{url}\0{key}".encode()).hexdigest()
    signature = hashlib.sha256(json.dumps([scope, spec, genes, safety], sort_keys=True).encode()).hexdigest()
    secrets = tuple(sorted({value for name, value in env.items()
                            if name in {"TEAM_API_KEY", "TEAM_TOKEN", "ADMIN_SECRET", "SPICE_ADMIN_SECRET"}
                            and value} | {key}, key=len, reverse=True))
    config = Config(url, key, secrets, factory, genes, signature, log_dir, rotate, timeout, poll, games, safety)
    policy = config.policy()
    for callback in ("reset", "on_auction", "on_tick"):
        if not callable(getattr(policy, callback, None)):
            raise ValueError(f"policy needs {callback}()")
    return config, hashlib.sha256(key.encode()).hexdigest()
