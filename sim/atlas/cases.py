"""Paired case designs. Numeric map/engine axes are independently stratified."""
from functools import lru_cache
import json
from pathlib import Path

from ..engine import DEFAULTS
from ..mapgen import FAMILIES, generate, _renderer_data
from ..gauntlet import BLIND,HOSTILE,WEAK,field_for
from ..policies import REGISTRY
from ..tournament import freeze, stable_seed
from .design import draw, seed, stratum, wire
from .pressure import PROFILES,parameters
from .genome import GeneBot
from .pressure import PressureBot

ROOT = Path(__file__).resolve().parents[2]
FILE = ROOT / "sim/experiments"
def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

ATTACKERS = read(FILE/"attackers.json") if (FILE/"attackers.json").is_file() else []
MIXED = read(FILE/"baseline_field.json")
FIXED = {name: {"policy":name} for name in sorted(REGISTRY) if name not in ("gene", "pressure")}
for entry in ATTACKERS:
    if isinstance(entry, dict):
        FIXED[entry["policy"]+"@manifest"] = entry
# Keep the result of this search out of its own fixed comparison catalogue.
FIXED.pop("ours_atlas", None)
# The other atlas may load a machine-local champion. Only immutable policies
# belong in distributed plans.
FIXED.pop("ours_atlas2", None)


class Disconnected:
    compact_trade = compact_auction = event_only = True
    tick_zero = False

    def reset(self, view):
        pass

    def on_auction(self, view):
        return None

    def on_tick(self, view):
        return ()


REGISTRY.update(gene=GeneBot, pressure=PressureBot, disconnected=Disconnected)
MAP_AXES = dict(outposts_per_team=(1.1,3.8), people_per_team=(130,720), outposts_per_zone=(2,10),
                two_zone_share=(0,.88), population_spread=(0,.88), supplier_count=(1,14),
                capacity_multiplier=(.25,3), base_price=(9,48), supplier_price_spread=(0,.86),
                supplier_capacity_spread=(0,.86), shelf_remaining_demand_share=(.03,.96),
                starting_demand_spread=(0,.65))
INTEGERS = {"people_per_team","supplier_count","base_price","startingBalance","contractCancelPenaltyPercent"}
HIDDEN = dict(demandPerCustomer=(.9,2.4), demandElasticityK=(1.8,4.4),
              contractCancelPenaltyPercent=(5,45),maxContractDurationFraction=(.07,.6),
              initialRating=(2.3,3.7), minRating=(.25,1), maxRating=(4.5,6.0),
              fulfillmentTarget=(.65,.91), fulfillmentRewardScale=(.01,.04),
              stockoutPenaltyScale=(.025,.08),ratingDeltaScale=(.025,.08),startingBalance=(60000,150000))
KNOWN_SETTINGS={k:(DEFAULTS[k],) for k in HIDDEN}
KNOWN_SETTINGS.update(demandPerCustomer=(1.5,1.66),maxContractDurationFraction=(.1,.5))
FLAGS = ("publicStoreVisibility","playerStoreRevenueVisibility","playerStoreRevenueSummaryVisibility",
         "playerSupplierAssociationsVisibility","exposeQueuedDemand")
LAYOUTS = ("uniform","mixed","concentrated")

def hostile_resident(spec):
    name=spec.get("fixed","").split("@",1)[0]
    return name.startswith("anti_") or name in HOSTILE

def hackathon_mix(key,panel,count):
    # Keep the economic identity of each resident fixed for all three maps.
    n_hostile=1+seed(key,panel,"hostile count")%max(1,count//5)
    n_weak=2+seed(key,panel,"weak count")%max(1,count//3)
    hostile=tuple(sorted(k for k in FIXED if hostile_resident({"fixed":k})))
    pools=[hostile]*n_hostile+[tuple(WEAK)]*n_weak+[(*BLIND,"rival_best")]*(count-n_weak-n_hostile)
    roster=[{"fixed":names[seed(key,panel,i,"resident")%len(names)]} for i,names in enumerate(pools)]
    return [roster[i] for i in sorted(range(count),key=lambda j:seed(key,panel,j,"seat"))]

def stress_field(c):
    residents=c.get("rivals",())
    return c["field"]=="hostile" or (bool(residents) and sum(map(hostile_resident,residents))*2>len(residents))

def field_label(c):
    if c["field"]=="population":
        residents=c["rivals"]
        n=sum(map(hostile_resident,residents))
        if 0<n and n*3<=len(residents):
            return "population with some hostile rivals"
    return c["field"]


def case(key, i, field="pressure", *, sunday=False):
    """The i-th map/setting/seat sample is independent of the challenger and field."""
    def pick(label, options, index=i):
        return options[stratum((key,label),index,len(options))]
    def numeric(label, bounds, index):
        return draw((key,label),index,*bounds,integer=label in INTEGERS)
    robust = not sunday and stratum((key,"shape"),i,12)==0
    teams = pick("teams",(8,12,20)) if robust else 20
    ticks = pick("robust_ticks",(50,300,1800)) if robust else pick("ticks",(300,400,600,700,500,500,500,500))
    mode = pick("mode",("SEQUENTIAL","ZONE_PARALLEL")) if robust else "SEQUENTIAL"
    varied = stratum((key,"hidden"),i,4)==0
    settings = {k:DEFAULTS[k] for k in (*HIDDEN,*FLAGS)}
    settings.update(playingTicks=ticks,auctionStrategy=mode,auctionRoundDurationSeconds=pick("lot",(3,5,10,10)),
                    demandPerCustomer=pick("demand",KNOWN_SETTINGS["demandPerCustomer"]),
                    maxContractDurationFraction=pick("fraction",KNOWN_SETTINGS["maxContractDurationFraction"]))
    if varied:
        for k,r in HIDDEN.items():
            settings[k] = numeric(k,r,i//4)
        if stratum((key,"visibility experiment"),i//4,10)==0:
            # At least one flag in a diagnostic field. Known fields stay dark.
            mask=1+stratum((key,"visibility mask"),i//40,2**len(FLAGS)-1)
            settings.update({k:bool(mask & (1<<j)) for j,k in enumerate(FLAGS)})
    if i%2:
        family = "sampled"
        params = {k:numeric(k,r,i//2) for k,r in MAP_AXES.items()}
        for k in ("allow_monopoly","allow_duopoly","allow_complete_shelf"):
            params[k] = pick(k,(False,True),i//2)
    else:
        family = pick("family",tuple(sorted(FAMILIES)),i//2)
        params = {}
    if not robust or not params:
        params["outposts_per_team"] = (1.9 if stratum((key,"short auction"),i,8)==0 else 2.) if not robust else pick("outposts",(1.25,2.,3.))
    cell = stratum((key,"pressure cell"),i,64)
    # Three consecutive maps within a twelve-case background panel share the
    # same rival roster. Map, simulation order and private decisions still vary.
    roster_seed=seed(key,field,"roster",i//12)%2**32
    pressure_seed=seed(key,"pressure design")
    funding={"profile":PROFILES[stratum((pressure_seed,"funding"),i,len(PROFILES))]} if field=="pressure" else {}
    return dict(**funding,pressure_seed=pressure_seed,roster_seed=roster_seed,seed=seed(key,i,"play")%2**32,map_seed=seed(key,i,"map")%2**32,teams=teams,
                family=family,params=params,shape="robustness" if robust else "sunday",
                settings=settings,mark="varied" if varied else "known",seat=pick("seat",("first","seeded","last")),
                absent=pick("disconnected",(0,0,0,0,1,2),i//12) if field not in ("invasion","population") else 0,
                field=field,index=i,cell=[cell//16,cell//4%4,cell%4],layout=pick("layout",LAYOUTS))


@lru_cache(maxsize=24)
def cached_map(family, map_seed, teams, params):
    m = generate(map_seed,teams,family="default_like" if family=="sampled" else family,**json.loads(params))
    outline,stores,zones = _renderer_data(m)
    return m,freeze(dict(outline=outline,stores=stores,zones=zones))


def entry(spec, game_seed, seat):
    if "fixed" in spec:
        return FIXED[spec["fixed"]]
    return dict(policy="gene",params=dict(genes=spec.get("genes",{}),fine=spec.get("fine",{}),rules=spec.get("rules",[]),
                                          seed=stable_seed("private decisions",game_seed,seat)))


def field_for_case(c, strategy):
    n, game_seed = c["teams"],c["seed"]
    x = entry(strategy,game_seed,1)
    if c["field"] in ("weak","mixed","blind","hostile","mirror"):
        field = field_for(c|{"seed":c["roster_seed"]},x,["ours","rival_best","blind_opus","ours_v2"],ATTACKERS,MIXED)
        return disconnect(c,field)
    rivals = []
    for seat in range(2,n+1):
        if c["field"]=="pressure":
            p = parameters(c.get("pressure_seed",game_seed),c["index"],c["cell"],c["layout"],seat-2,n-1,c.get("refine"),c.get("profile"),c.get("allocation"))
            if "auction_grid" in c:
                p.update(cash=c["auction_grid"]/100,basis="cash",grid_cap=True)
            rivals.append(dict(policy="pressure",params=dict(params=p,seed=stable_seed("private decisions",game_seed,seat))))
        else:
            specs = c["rivals"]
            rivals.append(entry(specs[(seat-2)%len(specs)],game_seed,seat))
    return disconnect(c,[(s,v["policy"],v.get("params",{})) for s,v in enumerate([x,*rivals],1)])


def disconnect(c,field):
    seats=sorted(range(2,c["teams"]+1),key=lambda s:seed(c["roster_seed"],s,"absent"))[:c.get("absent",0)]
    return [(s,"disconnected",{}) if s in seats else (s,name,p) for s,name,p in field]
