"""One reproducible match, its auction state, and realized pressure measurements."""
import base64
import struct
from dataclasses import asdict,replace
from ..mapgen import Settings,FAMILIES,statistics
from statistics import mean
from .cases import cached_map, field_for_case
from .design import wire
from ..tournament import play
from ..engine import jround,java_sum

# m: mean closing price, cheapest qualified opportunity, free capacity at list at open
# and mean (% per mille), adjacent outlets, mean/min cheapest quote and relative rating
# (per mille), paid, sites, customers at equal ratings, shelf, total capacity,
# mean own inventory and price in the two halves. -1 denotes no observed quote.
METRICS = ("mean_close","cheapest_before_award","free_open","free_mean","neighbors","cheap_mean",
           "cheap_min","relative_rating","spend","sites","customers","shelf","capacity",
           "stock_early","stock_late","price_early","price_late","shared_limit_refusals","cheap_capacity","cheapest_cost")


class Meter:
    def start(self,e,t,events):
        self.team = t
        self.shared_refusals = e.shared_limit_refusals
        self.arrival_id = e.next_contract
        self.events = events
        self.names = e.names.copy()
        self.lots = []
        self.bid_states = []
        self.free = []
        self.price_sum = self.price_n = self.relative = 0
        self.min_quote = None
        self.curves = [[0,0,0],[0,0,0]]
        self.own = e.owned[t]
        self.near = sorted({s for _,group,_,_ in e.markets if any(i in self.own for i in group)
                            for s in group if e.owner[s]!=t})
        cash = [e.cfg["startingBalance"]]*len(e.names)
        counts = [0]*len(cash)
        cheap = []
        n_lots=sum(map(len,events))
        sold_total=sold_count=0
        settled_owners=set()
        for batch in events:
            # Decision-time state before this batch opens. Include earlier closing prices only.
            left=n_lots-len(self.lots)
            seekers=counts.count(0)
            for lot in batch:
                store=lot["store"]
                customers=0
                for z,group in enumerate(e.members):
                    if store in group:
                        occupied=sum(i in settled_owners for i in group)
                        customers+=e.zones[z]["population"]/(1+occupied)
                bids=[bid[0] for bid in lot["bids"] if bid[2]==t]
                self.bid_states.append([left,seekers,sold_total//max(1,sold_count),cash[t],
                                        round(customers),max(bids,default=0),counts[t]])
            # Actual server settlement order, including capped-leader fallback.
            for lot in sorted(batch,key=lambda l:(-l["bids"][-1][0],l["bids"][-1][1]) if l["bids"] else (0,0)):
                price = 0
                winner = -1
                for amount,_,seat in reversed(lot["bids"]):
                    if counts[seat]<e.cfg["auctionMaxStoresPerTeam"] and amount<=cash[seat]:
                        price,winner = amount,seat
                        break
                if not counts[t]:
                    cheap.append(price or e.cfg["auctionMinBid"])
                self.lots.append([lot["store"],winner,price])
                if winner>=0:
                    settled_owners.add(lot["store"])
                    cash[winner] -= price
                    counts[winner] += 1
                    sold_count += 1
                    sold_total += price
        assert cash==e.balance and counts==list(map(len,e.owned))
        self.cash = cash
        customers=0
        for pop,group,_,_ in e.markets:
            total=java_sum(e.rating[s] for s in group)
            customers+=sum(jround(pop*e.rating[s]/total) for s in group if s in self.own)
        self.base = [round(mean(l[2] for l in self.lots)),min(cheap,default=-1)]
        self.cheap_capacity=sum(q for q,cost in zip(e.capacity,e.cost) if cost==e.minimum)
        self.cheapest_cost=e.minimum
        self.assets = [e.cfg["startingBalance"]-cash[t],len(self.own),round(customers),
                      sum(e.shelves[s] for s in self.own),sum(e.capacity)]

    def capacity(self,e):
        # Max additional list-price quantity at our arrival position. Simulate only
        # queues ahead of the hypothetical new order; expiring ACTIVE still blocks.
        spare = [cap-used for cap,used in zip(e.capacity,e.used)]
        ahead = [c for c in e.live.values() if c.start is None and c.end>e.tick+1 and
                 (c.offer>e.cost[c.supplier] or c.id<self.arrival_id)
                 and not (c.team==self.team and c.id>=self.arrival_id)]
        for c in sorted(ahead,key=lambda c:-c.offer):
            if spare[c.supplier]>=c.qty:
                spare[c.supplier] -= c.qty
        self.free.append(sum(spare)*1000//sum(e.capacity))

    def shop(self,e):
        prices = [e.price[s] for s in self.near]
        if prices:
            quote = round(1000*min(prices)/e.reservation)
            self.price_sum += quote
            self.price_n += 1
            self.min_quote = quote if self.min_quote is None else min(quote,self.min_quote)
        if self.near:
            self.relative += round(1000*sum(e.rating[s] for s in self.near)*len(self.own)/
                                   (len(self.near)*sum(e.rating[s] for s in self.own)))
        cur = self.curves[int(e.tick>e.cfg["playingTicks"]//2)]
        cur[0] += sum(e.stock[s] for s in self.own)
        cur[1] += sum(e.price[s] for s in self.own)
        cur[2] += len(self.own)

    def measures(self):
        curves = [round(c[k]/max(1,c[2])) for k in range(2) for c in self.curves]
        return self.base+[self.free[0] if self.free else -1,round(mean(self.free)) if self.free else -1,len(self.near),
                          round(self.price_sum/self.price_n) if self.price_n else -1,
                          self.min_quote if self.price_n else -1,
                          round(self.relative/len(self.free)) if self.near and self.free else -1]+self.assets+curves+[self.shared_refusals[self.team],self.cheap_capacity,self.cheapest_cost]


def encode_scores(scores):
    """Signed score identifies DNQ as -(worth+1); retain every stable rival seat."""
    width = "i" if all(-2**31 <= v < 2**31 for v in scores) else "q"
    return width+base64.b85encode(struct.pack("<"+width*len(scores),*scores)).decode("ascii")


def decode_scores(value):
    if not value:
        raise ValueError("empty score payload")
    width = value[0]
    if width not in ("i","q"):
        raise ValueError("invalid score width")
    raw = base64.b85decode(value[1:])
    size = struct.calcsize("<"+width)
    if len(raw)%size:
        raise ValueError("truncated score vector")
    return struct.unpack("<"+width*(len(raw)//size),raw)


def simulate(spec,c,auction_only=False):
    meter = Meter()
    field = field_for_case(c,spec)
    pin = c["seat"]
    if pin!="seeded":
        pin += ":"+field[0][1]
    game_map=cached_map(c["family"],c["map_seed"],c["teams"],wire(c["params"]))
    rows = play(field,"atlas",c["settings"],c["seed"],pin,map_data=game_map,
                horizon_prior=500,meter=meter,auction_only=auction_only,shared_snapshots=True)
    rows.sort(key=lambda r:r["team"])
    scores = [r["net_worth"] if r["outposts_won"] else -1-r["net_worth"] for r in rows]
    metrics = meter.measures()
    full = dict(case=c,strategy=spec,teams=rows,pressure=dict(zip(METRICS,metrics)),auction=meter.lots,
                cash=meter.cash,seat_names=meter.names)
    map_params=FAMILIES.get(c["family"],{})|c["params"]
    full["generation"]=asdict(replace(Settings(),**{k:v for k,v in map_params.items() if k in Settings.__dataclass_fields__}))
    full["generation"].update({k:map_params.get(k,v) for k,v in
             dict(allow_monopoly=False,allow_duopoly=True,allow_complete_shelf=True,starting_demand_spread=0).items()})
    full["map_statistics"]=statistics(game_map[0],c["settings"]["demandPerCustomer"])
    if auction_only:
        full["timeline"]=meter.timeline
        full["teams"]=[dict(team=name,policy=field[int(name.split()[1])-1][1],
                            lots=[(s,price) for s,w,price in meter.lots if w==t],
                            balance=meter.cash[t]) for t,name in enumerate(meter.names)]
        full["events"] = meter.events
        full["bid_states"] = meter.bid_states
    if auction_only:
        # Keep a sample of the same (pre-determined) open lot for the pooled cap
        # table. Every lot and every accepted bid remains in the full journal.
        metrics += meter.bid_states[c["seed"]%len(meter.bid_states)]
    return [encode_scores(scores),metrics],full
