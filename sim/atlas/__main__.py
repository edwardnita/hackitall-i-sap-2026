from argparse import ArgumentParser
from pathlib import Path
import math
from .cases import ROOT

def main():
    parser=ArgumentParser(description="Paired offline strategy atlas")
    sub=parser.add_subparsers(dest="command",required=True)
    run=sub.add_parser("run")
    run.add_argument("--hours",type=float,default=8)
    run.add_argument("--workers",type=int,default=8)
    run.add_argument("--data-dir",type=Path,default=ROOT/"data/atlas")
    run.add_argument("--in-dir",type=Path,default=ROOT/"data/atlas-in")
    run.add_argument("--case-seed")
    run.add_argument("--helper",action="store_true")
    run.add_argument("--machine")
    run.add_argument("--start-method",choices=("fork","spawn"))
    report=sub.add_parser("report")
    report.add_argument("--data-dir",type=Path,action="append")
    report.add_argument("--in-dir",type=Path,default=ROOT/"data/atlas-in")
    args=parser.parse_args()
    if args.command=="report":
        from .report import write_report
        write_report(args.data_dir or [ROOT/"data/atlas"],args.in_dir)
        return 0
    if not math.isfinite(args.hours) or args.hours<=0 or args.workers<1:
        parser.error("hours and workers must be positive")
    if args.machine is not None and not (1<=len(args.machine)<=128 and args.machine.isprintable()):
        parser.error("machine name must have 1–128 printable characters")
    if args.case_seed is not None and len(args.case_seed)>128:
        parser.error("case seed is limited to 128 characters")
    from .runner import run as start
    return start(args)

if __name__=="__main__":
    raise SystemExit(main())
