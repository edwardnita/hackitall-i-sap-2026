"""Command line for the paired Sunday copy study."""
import argparse
import math


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="play and checkpoint paired tournaments")
    run.add_argument("--minutes", type=float, default=90)
    run.add_argument("--workers", type=int, choices=range(1, 5), default=4)
    sub.add_parser("report", help="write docs/reviews/copy-rounds.md")
    args = parser.parse_args()
    try:
        if args.command == "run":
            if not math.isfinite(args.minutes) or args.minutes <= 0:
                parser.error("--minutes must be positive and finite")
            from .runner import run as collect
            return collect(args.minutes, args.workers)
        from .report import report
        return report()
    except (OSError, ValueError) as error:
        parser.exit(1, f"rounds: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
