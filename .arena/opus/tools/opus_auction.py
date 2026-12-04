import json, sys
d=json.load(open(sys.argv[1]))
t=d['trace']; rows=d['rows']; names=t['names']
pol={r['team']:r['policy'] for r in rows}
byname={r['team']:r for r in rows}
zones=t['zones']
def szones(s): return [(i,pop,len(m)) for i,(pop,m) in enumerate(zones) if s in m]
us=names.index('House 01')
print('cell', d['cell']['id'], d['cell']['field'], d['cell']['family'], d['cell']['ticks'], d['cell']['settings'])
for batch in t['auctions']:
    for lot in batch:
        s=lot['store']; o=t['owners'][s]
        bids=lot['bids']
        win = names[o] if o>=0 else None
        ours=[(b[0],b[1]) for b in bids if b[2]==us]
        top=max((b[0] for b in bids), default=0)
        wp = max((b[0] for b in bids if b[2]==o), default=None) if o>=0 else None
        print(f"{lot['round']:3} st{s:3} shelf{t['shelves'][s]:5} z{szones(s)} -> {pol.get(win,'-'):14} {('US' if o==us else ''):3} paid {wp} nbids {len(bids)} ours {ours}")
print()
for r in sorted(rows,key=lambda r:-r['net_worth'])[:6]:
    print(r['team'],r['policy'],r['net_worth'],r['auction_spend'],r['units_sold'],r['mean_final_rating'])
print('us',byname['House 01']['net_worth'],byname['House 01']['units_sold'])
