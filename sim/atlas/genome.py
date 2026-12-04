"""A player policy assembled from independent auction, procurement and retail decisions."""
from collections import Counter
from functools import lru_cache
from math import ceil
from .design import draw
from .conditions import Readings,valid_rule,AUCTION_AXES
from ..policies import REGISTRY, INITIAL_EDGES, FOLLOWUP_EDGES
from ..policies.versions.ours_v2 import Ours, nearest, willing

ANCHORS = ("ours", "blind_astra", "blind_sol", "blind_opus", "reference")
BLOCKS = {
    "auction": dict(auction_model=ANCHORS, sites=("portfolio","one","two","cheap_second"),
                    value=("margin","share","population","none"), first_cap=("capital","low","medium","high"),
                    second_cap=("capital","low","medium","high"), lots=("selective","early","surplus","late"),
                    bid=("counter","open_cap","steps","late","jump","clock"), insurance=("normal","off","early"),
                    connection_read=("all","connected"),
                    capped_leader=("ignore","pass","project_parallel"), parallel=("reserve","live_only","fallback"),
                    second_cutoff=("ordinary","selective","strict")),
    "opening": dict(start=("zero","first","delayed"),prepay=("adaptive","low","medium","high"), term=("adaptive","short","first_delivery","middle","longest"),
                    offer=("risk","list","plus_one","premium"), route=("fit","single","spread")),
    "supply": dict(trade_model=ANCHORS, cover=("normal","low","medium","high"),
                   lines=("adaptive","long","overlap","rolling"), reserve=("all","low","medium","high"),
                   miss=("cancel","wait","expiry"), blocked=("alternative","wait","queue"),
                   drill_read=("usage","public_links","queue_depth"),
                   volume=("demand","low","medium","high"), free_share=("available","low","medium","high"),
                   contract_split=("off","release","likely_release"), id_gap=("off","priority")),
    "retail": dict(price=("adaptive","midpoint","clear","average","undercut","premium"),
                   plateau=("off","on"), rating=("adaptive","none","first50","first100","fulfil"),
                   movement=("steady","slide","pulse","saw","end_dump"),
                   neighbor_read=("quotes","stocked","receipts"),empty_step=("off","harvest")),
    "end": dict(tail=("refund","ordinary","payback","sell_down"), horizon=("told","short","long","infer")),
}
EDGE_BLOCK = {
    "auction": ("rating_upside","passed_lots","quiet_close","supply_frontier","wallet_option","twin_bid"),
    "opening": ("first_till","runway","growth_term"),
    "supply": ("refund_float","spare_drill","priority_ladder","refinance","release_wave"),
    "retail": ("headroom","coast","sister_quote","price_impact","local_receipts"),
}
for block, names in EDGE_BLOCK.items():
    BLOCKS[block].update({"edge_"+name: ("off","on") for name in names})
BLOCKS["auction"]["class_position"] = ("normal","catch_up","protect","already_dnq")
OPTIONS = {k:v for block in BLOCKS.values() for k,v in block.items()}
CENTER = {key: values[0] for key, values in OPTIONS.items()}
RANGES = {"first_cap": (.05,1.), "second_cap": (.02,.65), "prepay": (.05,1.),
          "cover": (.05,8.), "reserve": (.01,.5), "premium": (.02,.20),
          "volume": (.25,4.), "free_share": (.1,1.),
          "undercut": (.01,.12), "price_premium": (.02,.30)}
EDGE_NAMES = (*INITIAL_EDGES, *FOLLOWUP_EDGES, "edge_local_receipts")


def anchor(name):
    return {key:name for key in ("auction_model","trade_model")} if name != "ours" else {}

def observed_order_gap(last,previous_gap,events):
    own_ids={c["contractId"] for c in events["contracts"]}
    own_ids.update(events.get("expired",()))
    own_ids.update(events.get("cancelled",()))
    new=sorted(cid for cid in own_ids if cid>last)
    if not new:
        return last,previous_gap
    observed=([last] if last else [])+new
    return new[-1],max((b-a-1 for a,b in zip(observed,observed[1:])),default=0)


def numeric_decisions(genes, fine, decision_seed):
    g = CENTER | genes
    numbers = {k:draw((decision_seed,k),0,*RANGES[k],steps=3,band=("low","medium","high").index(g[k]),
                      log=k in ("cover","reserve","volume")) for k in RANGES if g.get(k) in ("low","medium","high")}
    numbers.update({k:draw((decision_seed,k),0,*RANGES[k]) for k in ("premium","undercut","price_premium")})
    numbers.update({k:v for k,v in fine.items() if k in ("first_cap","second_cap")})
    for k,bounds in RANGES.items():
        if "band_"+k in fine:
            j,n = fine["band_"+k]
            numbers[k] = draw((decision_seed,k),0,*bounds,steps=n,band=j,log=k in ("cover","reserve","volume"))
    return numbers


class Decisions:
    """Overrides operate on public Ours forecast inputs. Edge policies extend these same hooks."""
    def _horizon(self,view,tick):
        super()._horizon(view,tick)
        if self.g["tail"]=="ordinary" and view["phase"]=="PLAYING":
            self.horizon=max(self.horizon,tick+2*self.limit+1)

    def _auction_batch(self,view,rounds):
        old=self.p["site_quantile"]
        if self.g["second_cutoff"]!="ordinary" and any(s["owner"]==self.name for s in view["stores"]):
            self.p["site_quantile"]={"selective":.90,"strict":.98}[self.g["second_cutoff"]]
        try:
            super()._auction_batch(view,rounds)
            if self.g["connection_read"]=="connected" and not self.owned_count:
                owners=set(self.owners.values())
                seekers=1+sum(name!=self.name and name not in owners for name in self.connected_at_open)
                self.urgent=self.remaining_lots<=self.p["qualify_lots_per_seeker"]*seekers
        finally:
            self.p["site_quantile"]=old

    def _lot(self, lot, occupied, slots, owners):
        value, q = super()._lot(lot, occupied, slots, owners)
        method = self.g["value"]
        if method == "margin":
            if getattr(self,"forecast",None) and hasattr(self.forecast,"value"):
                native_value,flow,_=self.forecast.value(lot["storeName"])
                return native_value,flow or q
            return value, q
        zones = self.members[lot["storeName"]]
        people = sum(self.population.get(z, 0) / (1 + occupied[z] if method == "share" else 1) for z in zones)
        return (self.cash if method == "none" else people * self.minimum * self.horizon), q

    def _auction_choice(self, rounds, now, deadline):
        g = self.g
        if g["parallel"]!="reserve" and len(rounds)>1:
            leaders={a["roundId"] for a in rounds if a["currentLeader"]==self.name}
            if leaders or g["parallel"]=="live_only":
                self.exposure={k:v for k,v in self.exposure.items() if k in leaders}
            elif not self.owned_count:
                self.exposure.clear()
        if g["capped_leader"] != "ignore":
            counts=Counter(self.owners.values())
            def still_eligible(lot):
                leader=lot["currentLeader"]
                if not leader:
                    return True
                committed=0
                if g["capped_leader"]=="project_parallel":
                    # Higher public highs settle first. Equal highs have an unknown time tie.
                    committed=sum(a["currentLeader"]==leader and a["currentHighBid"]>lot["currentHighBid"]
                                  for a in rounds)
                return counts[leader]+committed < self.settings["maxStoresPerTeam"]
            rounds=[a for a in rounds if still_eligible(a)]
        if not rounds or (self.owned_count and g["sites"] == "one"):
            return None
        if not any(k in self.number for k in ("first_cap","second_cap")) and all(g[k] == CENTER[k] for k in ("first_cap","second_cap","lots","bid","sites")):
            return super()._auction_choice(rounds, now, deadline)
        if self.owned_count >= self.settings["maxStoresPerTeam"] or now - self.last_bid_ms < self.settings["bidCooldownMs"]:
            return None
        opening = deadline - now == self.settings["roundDurationSeconds"] * 1000
        late = deadline - now <= self.p["bid_guard_ms"]
        best = None
        for a in rounds:
            rid = a["roundId"]
            if a["currentLeader"] == self.name:
                continue
            owned = self.owned_count + len(self.exposure) - (rid in self.exposure)
            if owned >= min(self.settings["maxStoresPerTeam"],1 if g["sites"]=="one" else 2):
                continue
            value,q = self.lot_values[rid]
            ask = max(a["currentHighBid"]+1, self.settings["minBid"])
            cash = self.cash - sum(self.exposure.values()) + self.exposure.get(rid,0)
            key = "second_cap" if owned else "first_cap"
            cap = (int((self.settings["startingBalance"] if key in self.fine else self.cash)*self.number[key]) if key in self.number else cash - ceil(self.minimum*q*3))
            if key not in self.number and getattr(self,"forecast",None) and hasattr(self.forecast,"ceiling"):
                cap=min(cash,self.forecast.ceiling(a["storeName"],rid))
            if owned:
                cap = min(cap, int(value*(.08 if g["sites"] == "cheap_second" else .55)))
            urgent = self.urgent and not owned
            if urgent:
                cap = max(cap, int(.95*cash))
            cap = min(cash,cap,self.settings["maxBid"])
            if ask > cap or (not urgent and ((g["lots"] == "late" and self.remaining_lots > len(self.names)/2)
                    or (g["lots"] in ("selective","surplus") and value < self.alternative))):
                continue
            mode = g["bid"]
            if mode=="clock":
                mode="open_cap" if self.settings["roundDurationSeconds"]<=5 else "jump"
            if (mode == "open_cap" and not opening) or (mode == "late" and not late):
                continue
            if mode in ("jump","counter") and not opening and not late and not urgent:
                continue
            amount = (ask if mode == "steps" else min(cap,max(ask,cap//3 if mode=="jump" else 11))
                      if opening and mode in ("jump","counter") else cap)
            candidate = (value/ask if g["lots"]=="surplus" else value-amount, -rid, amount, q)
            if best is None or candidate > best:
                best = candidate
        if best:
            _, rid, amount, q = best
            self.pending_units[-rid] = q
            return -rid,amount

    def _retail(self, sid, pools, zones, available, cost, remaining, tick, prices):
        actual, target, shield = super()._retail(sid,pools,zones,available,cost,remaining,tick,prices)
        g,r = self.g,self.reservation
        rivals = [i for z in zones for i in self.peers[z] if self.owners[i] != self.name]
        if g["neighbor_read"]=="stocked" and self.visible_stock is not None:
            rivals=[i for i in rivals if self.visible_stock.get(i,0)>0]
        if g["neighbor_read"]=="receipts" and self.paying is not None:
            rivals=[i for i in rivals if i in self.paying]
        visible = [prices[i] for i in rivals if 0 < prices.get(i,0) < r]
        average = sum(visible)/len(visible) if visible else self.effective.get(sid,(r+cost)/2)
        method = g["price"]
        if method != "adaptive" or g["rating"] != "adaptive" or (g["neighbor_read"]!="quotes" and visible):
            target = {"adaptive":average if g["neighbor_read"]!="quotes" and visible else (r+cost)/2,"midpoint":(r+cost)/2,"clear":r*(1-available/max(1,sum(pools))),
                      "average":average,"undercut":average*(1-self.number["undercut"]),
                      "premium":(r+cost)/2*(1+self.number["price_premium"])}[method]
            if ((g["rating"]=="first50" and tick<50) or (g["rating"]=="first100" and tick<100)) and self.wallet > cost*sum(pools):
                target = max(cost,target*.88)
            target = max(1,nearest(target))
            actual = self._shelf_price(pools,available,target) if g["rating"]=="fulfil" or not available else target
            shield = False
        if rivals and available and g["movement"]!="steady":
            mode=g["movement"]
            if mode=="slide":
                actual=max(1,nearest(target*(1-.35*tick/max(1,tick+remaining))))
            elif mode=="pulse" and tick%13<3:
                actual=1
            elif mode=="saw":
                actual=max(1,nearest(target*(.65+.65*(tick%9)/8)))
            elif mode=="end_dump" and remaining<=20:
                actual=max(1,nearest(cost*.5))
        if g["empty_step"]=="harvest" and rivals and all(i in self.empty for i in rivals):
            target = max(target,nearest((r+cost)/2))
            actual = self._shelf_price(pools,available,target)
        if g["tail"]=="sell_down" and remaining<=3 and available:
            target = max(1,nearest(r*(1-available/max(1,sum(pools)))))
            actual = target
        if g["plateau"]=="on" and available and willing(pools,actual,r)>0:
            units = willing(pools,actual,r)
            while actual < ceil(r) and willing(pools,actual+1,r)==units:
                actual += 1
        return actual,target,shield

    def _order(self,sid,quantity,target,tick,remaining,budget,free,contracts,actions):
        g = self.g
        if not tick and g["start"]!="zero" or tick<5 and g["start"]=="delayed":
            return 0
        quantity=ceil(quantity*self.number.get("volume",1))
        budget = int(budget * (self.number.get("prepay",1.) if tick==0 else 1-self.number.get("reserve",0.)))
        if g["rating"]=="fulfil":
            quantity = ceil(quantity*1.1)
        if g["tail"]=="ordinary":
            remaining = max(remaining,self.limit+1)
        manual = (g["term"]!="adaptive" if tick==0 else g["lines"]!="adaptive")
        if tick and g["miss"]!="cancel":
            quantity=max(0,quantity-sum(c["quantityPerTick"] for c in contracts
                                        if c["storeId"]==sid and c["status"]=="QUEUED"
                                        and (g["miss"]=="wait" or tick<c["endTick"]-1)))
        if not manual and all(g[k]==CENTER[k] for k in ("route","offer","blocked","tail","contract_split","id_gap","free_share","drill_read")):
            return super()._order(sid,quantity,target,tick,remaining,budget,free,contracts,actions)
        if remaining<2 or self.limit<2:
            return 0
        term = {"short":1,"first_delivery":2,"middle":max(3,self.limit//2),"longest":self.limit,"adaptive":self.p["duration_goal"]}[g["term"]]
        if tick:
            term = {"adaptive":self.p["duration_goal"],"long":self.limit,"overlap":max(3,self.limit//2),
                    "rolling":4}[g["lines"]]
        duration = min(term,self.limit,remaining + int(g["tail"] in ("refund","sell_down") and remaining<term))
        spent = 0
        drills = self.drills[:1] if g["route"]=="single" or g["blocked"] in ("queue","wait") else self.drills
        if g["drill_read"]=="public_links" and self.link_pressure:
            drills=sorted(drills,key=lambda d:(self.link_pressure[d["id"]],d["pricePerUnit"],d["id"]))
        elif g["drill_read"]=="queue_depth" and any("queuedQuantity" in d for d in drills):
            drills=sorted(drills,key=lambda d:(d.get("queuedQuantity",0)>free[d["id"]],d["pricePerUnit"],d["id"]))
        for drill in drills:
            key,c = drill["id"],drill["pricePerUnit"]
            room = ceil(free[key]*self.number.get("free_share",1))
            if g["blocked"]=="queue" or (g["contract_split"]!="off" and self.releases.get(key)==tick):
                room = drill["capacityPerTick"]
            extra = {"risk":int(room<quantity or tick==0),"list":0,"plus_one":1,
                     "premium":max(1,nearest(c*self.number["premium"]))}[g["offer"]]
            price = c+extra+int(g["id_gap"]=="priority" and self.gap>=3)
            q = min(room,quantity,(budget-spent)//(duration*price))
            if g["route"]=="spread" and len(drills)>1:
                q = min(q,ceil(quantity/2))
            if g["lines"]=="overlap" and not contracts:
                q = (q+1)//2
            if q<=0 or (g["tail"]=="payback" and price*duration >= target*(min(remaining,duration)-1)):
                continue
            actions.append(dict(type="contract",storeId=sid,supplierId=key,quantityPerTick=q,offeredPrice=price,durationTicks=duration))
            spent += q*price*duration
            free[key] = max(0,free[key]-q)
            quantity -= q
            if quantity<=0:
                break
        return spent

    def on_tick(self,v):
        self.wallet = v["me"]["balance"]
        g,t = self.g,v["tick"]
        live = v["contracts"]["contracts"]
        self.visible_stock=self.paying=None
        if g["neighbor_read"]=="stocked":
            details=[r for r in v["storeDetails"] if r["owner"]!=self.name and "inventory" in r]
            if details:
                self.visible_stock={r["id"]:sum(i["quantity"] for i in r["inventory"]) for r in details}
        elif g["neighbor_read"]=="receipts" and (v.get("storeRevenueVisible") or v.get("storeRevenueSummaryVisible")):
            self.paying=set()
            for r in v["stores"]:
                data=r.get("financials") or {}
                revenue=data.get("totalRevenue")
                if data.get("recentRevenue",0)>0 or (revenue is not None and revenue>self.last_revenue.get(r["id"],revenue)):
                    self.paying.add(r["id"])
                if revenue is not None:
                    self.last_revenue[r["id"]]=revenue
        self.link_pressure=Counter()
        if g["drill_read"]=="public_links" and v.get("supplierAssociationsVisible"):
            self.link_pressure.update(link["supplierId"] for link in v.get("supplierLinks",()) if link["teamName"]!=self.name)
        if g["id_gap"]=="priority":
            self.last_id,self.gap=observed_order_gap(self.last_id,self.gap,v["contracts"])
        if g["empty_step"]=="harvest":
            self.empty = {r["id"] for r in v["stores"] if abs(self.ratings.get(r["id"],0)-r["rating"]-.040)<1e-8}
        if g["contract_split"]!="off":
            self.read_contracts(v,live)
        response = super().on_tick(v)
        if g["miss"]=="cancel":
            return response
        # Preserve status-dependent edge actions when a queue decision suppresses a cancellation.
        ends = {c["contractId"]:c["endTick"] for c in live if c["status"]=="QUEUED"}
        def filter_actions():
            it = iter(response)
            action = next(it,None)
            while action is not None:
                end = ends.get(action.get("contractId"))
                status = 409 if action.get("type")=="cancel" and end and (g["miss"]=="wait" or t<end-1) else (yield action)
                try:
                    action = it.send(status) if hasattr(it,"send") else next(it)
                except StopIteration:
                    break
        return filter_actions()

    def read_contracts(self,v,live):
        own = Counter()
        for c in live:
            if c["status"]=="ACTIVE":
                own[c["supplierId"]] += c["quantityPerTick"]
        used = {p["id"]:p["usedCapacity"]-own[p["id"]] for p in v["suppliers"]}
        wallet = {r["teamName"]:r["totalRevenue"]-r["balance"] for r in v["leaderboard"] if r["teamName"]!=self.name}
        increases = [(k,q-self.used_before.get(k,q)) for k,q in used.items() if q>self.used_before.get(k,q)]
        debits = [n-self.wallet_before.get(k,n) for k,n in wallet.items() if n>self.wallet_before.get(k,n)]
        # Read samples at one seat each tick. Depending on seating, prepayment can precede
        # the capacity increase by one observation. Abstain on ambiguous factorizations.
        limit=self.duration_limit or self.limit
        listed={p["id"]:p["pricePerUnit"] for p in v["suppliers"]}
        if len(increases)==1:
            key,q=increases[0]
            candidates=set()
            for debit in debits+self.last_debits:
                if debit%q:
                    continue
                product=debit//q
                for d in range(2,min(limit,product//listed[key])+1):
                    price,rest=divmod(product,d)
                    if rest==0 and listed[key]<=price<=1000000:
                        candidates.add((price,d))
            if len(candidates)==1 or (candidates and self.g["contract_split"]=="likely_release"):
                price,d=min(candidates)
                self.inferred_orders[key]=(q,price,d)
                self.releases[key]=v["tick"]-1+d
        elif 1<len(increases)<=4 and self.g["contract_split"]=="likely_release":
            # Multiple list or list-plus-one lines from a single wallet frequently
            # start together. Keep only a unique small-premium common-term solution.
            from itertools import product
            solutions=set()
            for extras in product((0,1,2),repeat=len(increases)):
                prices=tuple(listed[k]+extra for (k,q),extra in zip(increases,extras))
                daily=sum(q*price for (_,q),price in zip(increases,prices))
                for debit in debits+self.last_debits:
                    duration,rem=divmod(debit,daily)
                    if rem==0 and 2<=duration<=limit:
                        solutions.add((prices,duration))
            if len(solutions)==1:
                prices,d=solutions.pop()
                for (key,q),price in zip(increases,prices):
                    self.inferred_orders[key]=(q,price,d)
                    self.releases[key]=v["tick"]-1+d
        self.wallet_before,self.used_before,self.last_debits = wallet,used,debits


@lru_cache(maxsize=256)
def variant(edges):
    # Status-dependent cancellation generators must wrap list-producing hooks.
    ordered = sorted(edges,key=lambda n:0 if n in ("edge_refinance","edge_refund_float") else 1)
    bases = tuple(REGISTRY[name] for name in ordered)
    return type("AtlasDecisions",(*bases,Decisions,Ours),{})


class GeneBot:
    tick_zero = True

    def __init__(self,genes=None,ticks=500,seed=0,fine=None,rules=None):
        self.rules=rules or []
        if len(self.rules)>1 or not all(valid_rule(r,OPTIONS) for r in self.rules):
            raise ValueError("unknown conditional treatment")
        self.fine = fine or {}
        self.g = CENTER | (genes or {})
        if any(k not in OPTIONS or val not in OPTIONS[k] for k,val in self.g.items()):
            raise ValueError("unknown gene option")
        self.seed = seed
        self.ticks = ticks

    def reset(self,v):
        g = self.g
        horizon = {"told":self.ticks,"short":max(2,self.ticks-100),"long":self.ticks+100,"infer":None}[g["horizon"]]
        numbers = numeric_decisions(g,self.fine,self.seed)
        p = dict(playing_ticks=horizon,horizon_prior=500,series_mode=g["class_position"],
                 qualify_lots_per_seeker={"normal":1.25,"off":0,"early":1.8}[g["insurance"]])
        p.update({k:v for k,v in self.fine.items() if k in ("site_quantile","bid_guard_ms","twin_discount")})
        p["require_public_quotes"] = True
        if "cover" in numbers:
            p["buffer_ticks"] = numbers["cover"]
        edges = [n for n in EDGE_NAMES if g.get(n)=="on"]
        if g["class_position"]!="normal":
            edges.append("edge_class_position")
        ours = variant(tuple(edges))(p)
        ours.g,ours.number,ours.fine = g,numbers,self.fine
        ours.empty,ours.releases,ours.wallet_before,ours.used_before,ours.last_debits = set(),{},{},{},[]
        ours.last_id = ours.gap = 0
        ours.inferred_orders = {}
        ours.last_revenue = {}
        def component(model):
            if model=="ours":
                return ours
            if model=="reference":
                return REGISTRY[model]()
            return REGISTRY[model](ticks=horizon or 500,seed=self.seed)
        rule_key=self.rules[0]["key"] if self.rules else None
        self.custom = ours
        self.native_auction = component(g["auction_model"])
        self.trade = self.native_auction if g["trade_model"]==g["auction_model"] else component(g["trade_model"])
        modified = lambda block,ignore: any(g[k]!=CENTER[k] for k in BLOCKS[block] if k!=ignore)
        self.auction_override = g["auction_model"]!="ours" and (modified("auction","auction_model") or self.fine or rule_key in AUCTION_AXES)
        self.auction = ours if self.auction_override else self.native_auction
        self.open_override = modified("opening",None)
        self.order_override = modified("supply","trade_model") or g["tail"]!=CENTER["tail"]
        self.price_override = modified("retail",None) or g["tail"]=="sell_down"
        self.hybrid = self.trade is not ours and (self.open_override or self.order_override or self.price_override or bool(self.rules))
        for bot in dict.fromkeys((self.native_auction,self.auction,self.trade,ours)):
            bot.reset(v)
        ours.connected_at_open={r["name"] for r in v.get("lobbyTeams",()) if r["connected"]} or set(v["teamDisplayNames"])
        ours._horizon(v,0)
        ours.zone_counts = Counter(z for zones in ours.members.values() for z in zones)
        ours.forecast = self.native_auction if self.auction_override else None
        if self.rules:
            r=self.rules[0]
            self.readings=Readings(v,ours)
            alternate=g|{r["key"]:r["option"]}
            self.treatments=[(g,numbers),(alternate,numeric_decisions(alternate,self.fine,self.seed))]
        self.timers = getattr(self.auction,"timers",())
        self.event_only = getattr(self.auction,"event_only",False)
        self.shield_at_award = getattr(self.trade,"shield_at_award",False)

    @property
    def compact_auction(self):
        # The tournament asks before reset.
        g=self.g
        return g["auction_model"]!="ours" and not self.fine and not self.rules and all(
            g[k]==CENTER[k] for k in BLOCKS["auction"] if k!="auction_model")

    @property
    def compact_trade(self):
        return self.g["trade_model"]!="ours" and not self.hybrid and not self.rules

    def select_rule(self,v,auction):
        r=self.rules[0]
        if (r["key"] in AUCTION_AXES)!=auction:
            return False
        readings=self.readings.auction(v) if auction else self.readings.trading(v,self.custom)
        active=readings.get(r["when"],float("-inf"))>=r["threshold"]
        g,nums=self.treatments[active]
        self.custom.g,self.custom.number=g,nums
        if r["key"]=="cover":
            self.custom.p["buffer_ticks"]=nums.get("cover",.65)
        return active

    def on_auction(self,v):
        if self.rules:
            # Collect closing-price history even for rules used only after the auction.
            self.readings.auction(v)
            self.select_rule(v,True)
        if self.auction_override and hasattr(self.native_auction,"prepare"):
            self.native_auction.prepare(v,v.get("auctions") or [v["auction"]])
        return self.auction.on_auction(v)

    def on_bid_result(self,*args):
        self.auction.on_bid_result(*args)
        if self.auction_override:
            self.native_auction.on_bid_result(*args)

    @staticmethod
    def selected_actions(actions, select):
        # Only real responses are forwarded for actions that went to the engine.
        it=iter(actions or ())
        action=next(it,None)
        while action is not None:
            status=(yield action) if select(action) else 409
            try:
                action=it.send(status) if hasattr(it,"send") else next(it)
            except StopIteration:
                break

    def on_tick(self,v):
        if getattr(self,"receipt",None):
            from collections import ChainMap
            v = ChainMap({"contractError":self.receipt},v)
            self.receipt = None
        active=self.select_rule(v,False) if self.rules else False
        native=self.trade.on_tick(v) if v["tick"] or getattr(self.trade,"tick_zero",False) else ()
        if not self.hybrid:
            return native
        ordering=self.order_override or (self.open_override and not v["tick"])
        key=self.rules[0]["key"] if active else None
        ordering |= key in BLOCKS["supply"] or key in BLOCKS["end"] or (not v["tick"] and key in BLOCKS["opening"])
        pricing=self.price_override or key in BLOCKS["retail"] or key=="tail"
        def custom_action(a):
            return pricing if a["type"]=="price" else ordering
        def combined():
            yield from self.selected_actions(native,lambda a:not custom_action(a))
            yield from self.selected_actions(self.custom.on_tick(v),custom_action)
        return combined()

    def on_response(self,a,status,body):
        cb = getattr(self.trade,"on_response",None)
        if cb:
            cb(a,status,body)
        if status==400 and body and "duration must not exceed" in body.get("error",""):
            self.receipt = body

    def on_award(self,v):
        return self.trade.on_award(v)
