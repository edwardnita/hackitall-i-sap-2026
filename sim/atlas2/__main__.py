"""python -m sim.atlas2 run|report  (see docs/reviews/atlas2-build-report.md)."""
import argparse
import os
from pathlib import Path
import sys


def main(argv=None):
    from .search import ROOT, Runner, default_machine, default_seed
    parser = argparse.ArgumentParser(prog="python -m sim.atlas2")
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="search; resumable; never asks anything")
    run.add_argument("--hours", type=float, default=None)
    run.add_argument("--matches", type=int, default=None, help="a match budget instead of hours (tests)")
    run.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    run.add_argument("--data-dir", default=str(ROOT / "data" / "atlas2"))
    run.add_argument("--case-seed", type=int, default=None)
    run.add_argument("--machine", default=None)
    run.add_argument("--start-method", default="spawn", help=argparse.SUPPRESS)
    run.add_argument("--quiet", action="store_true")
    run.add_argument("--stop-after", type=float, default=None,
                     help="end this invocation after so many hours; the plan still spans --hours (the server unit)")
    rep = sub.add_parser("report", help="pool every folder, write the tables and champion.json")
    rep.add_argument("--data-dir", action="append", default=None,
                     help="folders to pool (default data/atlas2 and every folder in data/atlas2-in/)")
    rep.add_argument("--out", default=str(ROOT / "docs" / "reviews" / "atlas2-tables.md"))
    rep.add_argument("--champion", default=None, help="default <first data dir>/champion.json")
    args = parser.parse_args(argv)
    if args.command == "run":
        if args.hours is None and args.matches is None:
            args.hours = 8.
        machine = args.machine or default_machine()
        seed = args.case_seed if args.case_seed is not None else default_seed(machine)
        data_dir = Path(args.data_dir).resolve()
        status_log = None
        if data_dir == (ROOT / "data" / "atlas2").resolve() and (ROOT / "logs").is_dir():
            status_log = ROOT / "logs" / "atlas2.status"
        runner = Runner(data_dir, max(1, args.workers), seed, machine, hours=args.hours, matches=args.matches,
                        start_method=args.start_method, status_log=status_log, quiet=args.quiet,
                        stop_after=args.stop_after)
        runner.run()
        return 0
    from .report import report
    folders = args.data_dir
    if not folders:
        folders = [ROOT / "data" / "atlas2"]
        inbox = ROOT / "data" / "atlas2-in"
        if inbox.is_dir():
            folders += sorted(p for p in inbox.iterdir() if p.is_dir())
    folders = [Path(f) for f in folders]
    champion = Path(args.champion) if args.champion else folders[0] / "champion.json"
    print(report(folders, Path(args.out), champion))
    return 0


if __name__ == "__main__":
    sys.exit(main())
