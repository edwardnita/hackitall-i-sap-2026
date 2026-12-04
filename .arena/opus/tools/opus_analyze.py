import json, sys
from statistics import mean, median
from collections import defaultdict
path = sys.argv[1]
rows = [json.loads(l) for l in open(path)]
keys = ["net_worth","auction_spend","contract_spend","contract_refunds","revenue","units_sold","units_wasted","terminal_units","mean_final_rating","outposts_won","live_refund"]
def show(label, g):
    if not g: return
    print(f"\n## {label} n={len(g)} ratio mean {mean(r['ratio'] for r in g):.3f} dnq {sum(r['dnq'] for r in g)}")
    for k in keys:
        o=[float(r['ours'][k] or 0) for r in g]; b=[float(r['best'][k] or 0) for r in g]
        print(f"  {k:18} ours {mean(o):12.1f}  best {mean(b):12.1f}")
    pol=defaultdict(int)
    for r in g: pol[r['best']['policy']]+=1
    print("  best policies:", dict(sorted(pol.items(), key=lambda x:-x[1])[:8]))
show("all", rows)
for sl in ("sunday","robustness"):
    g=[r for r in rows if r.get("slice")==sl]; show(sl,g)
    for f in sorted({r['field'] for r in g}):
        show(f"{sl} {f}", [r for r in g if r['field']==f])
