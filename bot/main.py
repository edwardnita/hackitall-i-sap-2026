"""Main loop: read state, decide, send orders, log every tick as JSON lines."""
import argparse
import json
import time
from datetime import datetime, timezone

from .config import ROOT, LiveConfig, load_env
from .strategy import Strategy


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sim", type=int, metavar="TICKS", help="run offline against the fake market")
    args = ap.parse_args()

    cfg, strat = LiveConfig(), Strategy()
    if args.sim:
        from .sim import SimClient
        client = SimClient()
    else:
        load_env()
        from .client import GameClient
        client = GameClient()

    (ROOT / "logs").mkdir(exist_ok=True)
    log = open(ROOT / "logs" / f"{datetime.now():%Y%m%d-%H%M%S}.jsonl", "a", buffering=1)
    tick = 0
    while not args.sim or tick < args.sim:
        t0 = time.perf_counter()
        if cfg.reload():
            print(f"[config] loaded {cfg.values}")
        try:
            s = client.state()
            orders = strat.decide(s, cfg)
            dry = cfg["dry_run"] and not args.sim
            results = [] if dry else [client.order(**o) for o in orders]
            ms = (time.perf_counter() - t0) * 1000
            log.write(json.dumps({"t": datetime.now(timezone.utc).isoformat(), "tick": tick,
                                  "state": s, "orders": orders, "results": results,
                                  "dry": dry, "ms": round(ms, 1)}) + "\n")
        except Exception as e:  # never die mid-game; log and keep going
            print(f"[tick {tick}] error: {e!r}")
        tick += 1
        if not args.sim:
            time.sleep(max(0.0, cfg["tick_seconds"] - (time.perf_counter() - t0)))

    if args.sim:
        print(f"sim done: {tick} ticks, worth {client.worth():.0f} (start 10000)")


if __name__ == "__main__":
    main()
