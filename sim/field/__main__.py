"""Run and report the overnight field study."""
import argparse
import multiprocessing
from pathlib import Path
import sys

from .study import DATA, INCOMING, MACHINE_RE, REPORT


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="play a resumable chunk of paired cases")
    run.add_argument("--minutes", type=float, default=15)
    run.add_argument("--workers", type=int, default=2)
    run.add_argument("--machine", default="server")
    run.add_argument("--data-dir", type=Path, default=DATA)
    run.add_argument("--in-dir", type=Path)
    report = commands.add_parser("report", help="pool local and mirrored results")
    report.add_argument("--data-dir", type=Path, default=DATA)
    report.add_argument("--in-dir", type=Path, default=INCOMING)
    report.add_argument("--output", type=Path, default=REPORT)
    args = parser.parse_args()
    if args.command == "run":
        import math
        if not math.isfinite(args.minutes) or args.minutes <= 0 or args.workers < 1:
            parser.error("--minutes and --workers must be positive")
        if not MACHINE_RE.fullmatch(args.machine):
            parser.error("--machine must be a lowercase branch label of up to 64 characters")
        from .runner import run_chunk
        return run_chunk(args)
    from .report import write_report
    return write_report(args.data_dir, args.in_dir, args.output)


if __name__ == "__main__":
    multiprocessing.freeze_support()
    sys.exit(main())
