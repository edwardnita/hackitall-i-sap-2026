"""Build the static Spice Rush playground from local simulation journals (Python 3.12)."""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import datetime, timezone
import hashlib
import inspect
import json
from pathlib import Path
import os
import re
import sys
import tempfile
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from sim import gauntlet, tournament
from sim.engine import DEFAULTS, Engine

OUT = ROOT / "logs/playground"
DATA = ROOT / "data"
AXES = ("map", "rivals", "ticks", "lot", "seat", "visibility", "teams")
FLAGS = ("publicStoreVisibility", "playerStoreRevenueVisibility", "playerStoreRevenueSummaryVisibility",
         "playerSupplierAssociationsVisibility", "exposeQueuedDemand")
PORTFOLIO = "edge_refinance_portfolio"
HYBRID = "g7c567a149231"
LABELS = {"ours_atlas": "Refinancing portfolio", "ours": "Current strategy", "ours_v0": "Original strategy",
          HYBRID: "Opus trading hybrid", "edge_passed_lots": "Passed-lot strategy", "ours_opus1": "Opus first round"}
TRACE_VERSION = 2


def wire(value):
    return json.dumps(value, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()


def identity(value):
    return hashlib.sha256(wire(value)).hexdigest()[:20]


def save(path, data):
    """Atomic replacement. Leave identical files, including their mtimes, alone."""
    payload = wire(data)
    if path.exists() and path.read_bytes() == payload:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        try:
            f.write(payload)
            f.close()
            os.chmod(f.name, 0o644)
            os.replace(f.name, path)
        finally:
            Path(f.name).unlink(missing_ok=True)


def lines(path):
    with path.open('rb') as f:
        for line in f:
            if not line.endswith(b'\n') and (path.suffix == '.partial' or path.name.startswith('rows-')):
                break
            yield json.loads(line)


def settings(c):
    cfg = DEFAULTS | c['settings']
    mask = sum(1 << i for i, flag in enumerate(FLAGS) if cfg[flag])
    family = c['family'] if 'seat' in c else c.get('profile', c['family'])
    return (family, c['field'], c.get('ticks', cfg['playingTicks']),
            cfg['auctionRoundDurationSeconds'], c.get('seat', 'seeded'), mask, c['teams'])


@dataclass
class Case:
    source: str
    spec: dict
    axes: tuple
    # policy -> (capped worth ratio, rank by net worth, missed outpost, final net worth)
    results: dict = field(default_factory=dict)
    chosen_scores: tuple = ()


def gauntlet_cases(cases, chosen):
    tour = DATA / 'tournaments'
    for name in ('train', 'holdout'):
        folder = tour / ('gauntlet_' + name)
        spec = json.loads((gauntlet.EXPERIMENTS / (folder.name + '.json')).read_bytes())
        cells = {c['id']: c for c in spec['cells']}
        # Earlier files named "ours" include development variants. Only admit
        # the frozen final baseline, its validated holdout, and named challengers.
        files = list(folder.glob('atlas-run1-*.jsonl')) + list(folder.glob('atlas-run1-*.partial'))
        files += [folder / (p + '.jsonl') for p in (chosen, 'ours', 'ours_v0')]
        if name == 'train':
            files += [folder / 'sunday-exp2.jsonl', folder / 'sunday-frozen-v0.jsonl']
        else:
            files += [tour / 'atlas-run1/holdout-atlas-at-cutoff.jsonl']
            files += [tour / 'duel_round1' / (p + '.jsonl') for p in ('ours', 'ours_v0', 'ours_opus1')]
        for path in dict.fromkeys(files):
            if not path.exists():
                continue
            for row in lines(path):
                c = cells.get(row.get('id'))
                if not c or any(row.get(k) != v for k, v in c.items()):
                    continue
                player = row['ours']
                policy = player['policy']
                if policy not in LABELS or policy == 'ours_atlas' and chosen != policy:
                    continue
                key = f'{name}-{c["id"]}'
                if key not in cases:
                    cases[key] = Case(name, c | {'mirrors': spec['mirrors']}, settings(c))
                cases[key].results.setdefault(policy, (min(2, row['ratio']), player['rank'],
                                                       int(row['dnq']), player['net_worth']))


def atlas_directories():
    return [DATA / 'atlas', *sorted((DATA / 'atlas-in').glob('*'))]


def atlas_cases(cases, chosen):
    from sim.atlas.analysis import ratio, sid, worth
    from sim.atlas.design import digest
    from sim.atlas.match import decode_scores
    from sim.atlas.storage import extra_case

    aliases = {k: k for k in ('ours', 'ours_v0', HYBRID, 'edge_passed_lots', 'ours_opus1')}
    if chosen == 'ours_atlas':
        aliases[PORTFOLIO] = chosen
    dirs = atlas_directories()
    plans = {}
    for folder in dirs:
        for path in sorted((folder / 'plan').glob('stage-*.json')):
            plan = json.loads(path.read_bytes())
            if plan['id'] not in plans:
                admitted = {i: aliases[sid(s)] for i, s in enumerate(plan['specs']) if sid(s) in aliases}
                if admitted:
                    plans[plan['id']] = plan, admitted

    def add(c, policy, scores):
        key = 'atlas-' + digest(c)[:16]
        if key not in cases:
            cases[key] = Case('atlas', c, settings(c))
        case = cases[key]
        if policy not in case.results:
            credit = worth(scores[0])
            rank = 1 + sum(worth(v) > credit for v in scores[1:])
            case.results[policy] = (ratio(scores), rank, int(scores[0] < 0), credit)
            if chosen == policy:
                case.chosen_scores = tuple(scores)

    for folder in dirs:
        for path in sorted(folder.glob('rows-*.jsonl')):
            for pid, unit, machine, si, ci, packed, measures in lines(path):
                if not packed or pid not in plans:
                    continue
                plan, admitted = plans[pid]
                if si not in admitted:
                    continue
                if ci < 0:
                    token, index = unit[1:].split('-')
                    c = extra_case(token, int(index), plan)
                else:
                    c = plan['cases'][ci]
                add(c, admitted[si], decode_scores(packed))
    confirmation = DATA / 'tournaments/atlas-run1/confirmation.json'
    if confirmation.exists():
        data = json.loads(confirmation.read_bytes())
        for series in ('Sunday 500', 'optimizing population'):
            for result in data.get(series, {}).values():
                for policy, scores in result['scores'].items():
                    if policy in aliases:
                        add(result['case'], aliases[policy], scores)


# Conditions and counterfactuals are from "The rules a player can follow" and
# "What a switch was worth". The named comparator matters: these are paired
# round-level effects, never credits earned on each invocation of the branch.
RULES = {
    'first': ('Choosing an outpost', 'A first outpost is available', 'Value its traffic and shelf space against the 75th percentile of the remaining lots.', None),
    'second': ('Choosing an outpost', 'We already own an outpost', 'Keep cash for opening orders. Compare the next outpost with the 90th percentile and cap its price at 55% of trading value.', ('edge_selective_second', 1, 'the ordinary cutoff')),
    'urgent': ('Choosing an outpost', 'Few lots remain and we still need an outpost', 'Bid when remaining lots fall to 1.25 per team still seeking an outpost. On the last sequential lot, use the whole wallet if needed.', None),
    'twin': ('Choosing an outpost', 'A comparable outpost is still to come', 'Halve the counterbid for one future twin, or divide by three for two or more. Pass if the reduced bid is too low.', ('edge_twin_bid', 1, 'an undiscounted counterbid')),
    'opening': ('Buying supply', 'Trading opens and there is profitable demand', 'Place the opening orders at tick zero.', ('start → first', -1, 'waiting until tick one')),
    'probe': ('Buying supply', 'The legal contract term is unknown', 'Read the duration limit from a rejected test order.', None),
    'order': ('Buying supply', 'Expected sales exceed available supply', 'Order enough profitable supply to fill the gap.', None),
    'ladder': ('Buying supply', 'A split order can afford a small premium', 'Insure the smallest part and offer list price for the rest.', ('edge_priority_ladder', 1, 'ordinary split orders')),
    'retry': ('Buying supply', 'A queued order missed activation', 'Cancel the queue and look for another source.', None),
    'swap': ('Buying supply', 'A cheaper replacement clears the savings and cash checks', 'With at least six ticks left, require double the cash and free capacity needed, and over 5% savings after penalty. Release the old line once the replacement activates.', ('edge_refinance', 1, 'keeping the original supply plan')),
    'tail': ('Buying supply', 'Too little time or margin remains to repay a delivery', 'Skip the unprofitable order.', None),
    'quote': ('Setting prices', 'An outpost is trading', 'Start from the midpoint of the reference price and delivery cost.', None),
    'rating': ('Setting prices', 'A discount can build rating before the round ends', 'Lower the target price to attract future customers.', ('rating → none', -1, 'turning off adaptive rating')),
    'shelf': ('Setting prices', 'The target price would empty the shelf', 'Raise the quote to fit the stock available.', ('price → clear', -1, 'forcing a stock-clearing price')),
    'receipts': ('Setting prices', 'A visible neighbour has stopped taking receipts', 'Ignore its stale quote when setting our price.', ('edge_local_receipts', 1, 'keeping the visible quote')),
}
ATLAS_ONLY = {'twin', 'ladder', 'swap', 'receipts'}


class Recorder:
    """Observe the normal tournament runner. Decisions and HTTP responses pass through intact."""
    def __init__(self):
        self.engine = self.bot = None
        self.lots = []
        self.scores = []
        self.events = defaultdict(list)
        self.rules = defaultdict(set)
        self.lot_rules = defaultdict(set)
        self.caps = {}
        self.pricing = defaultdict(set)
        self.insured = set()
        self.refinance = False

    def decision(self, name, local):
        e = self.engine
        if name == 'cap':
            self.caps[local['rid']] = max(0, local['legal'])
        elif name == 'lot':
            bot = local['self']
            rule = 'urgent' if bot.urgent else 'second' if bot.owned_count else 'first'
            self.lot_rules[local['rid']].add(rule)
        elif name == 'twin':
            rid = local['rid']
            self.lot_rules[rid].add('twin')
            self.caps[rid] = max(0, local['limit'])
        elif name == 'price':
            sid = local['sid']
            reasons = self.pricing[sid]
            if local['actual'] > local['desired'] and not local['shield']:
                reasons.add('shelf')
            reasons.add('quote')
            self.rules[e.tick].update(reasons)
        elif name == 'rating':
            if local['discount'] and local['target'] < local['monopoly']:
                self.pricing[local['sid']].add('rating')
        elif name == 'receipts':
            self.pricing[local['sid']].add('receipts')
        elif name == 'ladder':
            self.insured.update(id(a) for a in local['chunks'])
            self.rules[e.tick].add(name)
        elif name == 'swap':
            self.refinance = True
            self.rules[e.tick].add(name)
        elif name == 'tail':
            self.rules[e.tick].add(name)

    @contextmanager
    def observe_policy(self, chosen):
        # Observe executed lines in the chosen instance only. Map source anchors
        # to code positions once. Other lines disable their monitoring events.
        from sim.policies.ours import Ours
        if chosen == 'ours_atlas':
            from sim.policies.versions.ours_v2 import Ours
        markers = [(Ours._auction_choice, 'if legal < ask:', 'cap'),
                   (Ours._auction_choice, 'if not self.urgent and value < self.alternative:', 'lot'),
                   (Ours._retail, 'return actual, desired, shield', 'price'),
                   (Ours._retail, 'price += build *', 'rating'),
                   (Ours._order, 'return 0', 'tail'),
                   (Ours._order, 'if net >= q * target * deliveries:', 'payback')]
        if chosen == 'ours_atlas':
            from sim.policies import edge_twin_bid, edge_priority_ladder, edge_refinance, edge_local_receipts
            markers += [(edge_twin_bid.Policy._auction_choice, 'return (rid, limit)', 'twin'),
                        (edge_priority_ladder.Policy._order, 'spent += (units', 'ladder'),
                        (edge_refinance.Policy.on_tick, 'status = yield dict(', 'swap'),
                        (edge_local_receipts.Policy._retail, 'prices = {i: p', 'receipts')]
        positions = defaultdict(dict)
        for func, prefix, name in markers:
            source, start = inspect.getsourcelines(func)
            found = False
            for i, line in enumerate(source):
                if line.strip().startswith(prefix):
                    positions[func.__code__][start + i] = name
                    found = True
            if not found:
                raise ValueError(f'Update replay observer for {func.__qualname__}: {prefix}')

        mon = sys.monitoring
        tool = mon.PROFILER_ID
        def observe(code, line):
            marker = positions[code].get(line)
            if not marker:
                return mon.DISABLE
            values = sys._getframe(1).f_locals
            if self.bot is None or values['self'] is not getattr(self.bot, 'custom', self.bot):
                return
            if marker == 'payback':
                if values['net'] < values['q'] * values['target'] * values['deliveries']:
                    return
                marker = 'tail'
            elif marker == 'tail' and values['remaining'] >= 2:
                return
            self.decision(marker, values)

        mon.use_tool_id(tool, 'playground')
        try:
            mon.register_callback(tool, mon.events.LINE, observe)
            for code in positions:
                mon.set_local_events(tool, code, mon.events.LINE)
            yield
        finally:
            for code in positions:
                mon.set_local_events(tool, code, 0)
            mon.register_callback(tool, mon.events.LINE, None)
            mon.free_tool_id(tool)

    def engine_factory(self, *args):
        engine = self.engine = Engine(*args)
        self.ours = engine.names.index('House 01')
        close_round = engine.close_round
        def close(rid):
            s = engine.rounds[rid][0]
            bids = engine.bids[rid]
            event = close_round(rid)
            owner = engine.owner[s]
            price = None
            # In a parallel auction an unaffordable high bid may fall back to
            # an earlier bid by the same team. Settlement's actual debit wins.
            if owner >= 0:
                price = balances[owner] - engine.balance[owner]
                balances[owner] = engine.balance[owner]
            self.lots.append(dict(lot=rid, outpost=engine.stores[s]['name'], zones=engine.zone_names[s],
                                  winner=engine.names[owner] if owner >= 0 else None, price=price,
                                  bid=max((b[0] for b in bids if b[2] == self.ours), default=None),
                                  cap=self.caps.get(rid), rules=sorted(self.lot_rules[rid])))
            return event
        balances = [engine.cfg['startingBalance']] * len(engine.names)
        engine.close_round = close
        original_start = engine.start_play
        def start():
            original_start()
            self.initial_prices = engine.price.copy()
        engine.start_play = start
        original_step = engine.step
        def step():
            queued = [c for c in engine.live.values() if c.start is None]
            original_step()
            for contract in queued:
                if contract.start == engine.tick:
                    self.events[engine.tick].append((contract.team, [
                        'start', contract.id, engine.stores[contract.store]['id'],
                        engine.suppliers[contract.supplier]['id'], contract.qty, contract.offer, 200, None]))
            self.scores.append(engine._values()[2])
            self.pricing.clear()
            self.insured.clear()
            self.refinance = False
        engine.step = step
        return engine

    def dispatch(self, send, e, team, method, path, body=None):
        status, response = send(e, team, method, path, body)
        if e.phase != 'PLAYING':
            return status, response
        own = team == self.ours
        rule = None
        if path == '/contracts' and method == 'POST':
            if own:
                probe = status == 400 and 'duration must not exceed' in (response or {}).get('error', '')
                if e.tick == 0 and status == 200:
                    self.rules[0].add('opening')
                if probe and body['durationTicks'] == getattr(self.bot, 'custom', self.bot).p['max_game_ticks'] + 1:
                    rule = 'probe'
                elif self.refinance:
                    rule = 'swap'
                elif id(self.current_action) in self.insured:
                    rule = 'ladder'
                elif e.tick == 0:
                    rule = 'opening'
                elif body['durationTicks'] <= e.cfg['playingTicks'] or status == 200:
                    rule = 'order'
            event = ['order', e.next_contract-1 if status == 200 else None, body['storeId'],
                     body['supplierId'], body['quantityPerTick'], body['offeredPrice'], body['durationTicks']]
        elif method == 'DELETE':
            event = ['cancel', int(path.split('/')[-1])]
            if own:
                rule = 'swap' if self.refinance else 'retry'
        elif own and method == 'PUT':
            sid = int(path.split('/')[2])
            event = ['price', sid, body['price']]
            rule = '+'.join(sorted(self.pricing.get(sid, ()))) or None
        else:
            return status, response
        if own:
            self.refinance = False
            if rule:
                self.rules[e.tick].update(rule.split('+'))
        if own or status == 200:
            self.events[e.tick].append((team, event + [status, rule]))
        return status, response

    def play(self, args, kwargs, chosen):
        original_auction = tournament.auction
        def auction(e, bots, *args, **kwargs):
            self.bot = bots[self.ours]
            return original_auction(e, bots, *args, **kwargs)
        rm = tournament.run_match
        send, translate = rm.dispatch, rm.policy_action
        def action(a):
            self.current_action = a
            return translate(a)
        with (self.observe_policy(chosen), patch.object(tournament, 'Engine', self.engine_factory),
              patch.object(tournament, 'auction', auction), patch.object(rm, 'policy_action', action),
              patch.object(rm, 'dispatch', lambda *args: self.dispatch(send, *args))):
            return tournament.play(*args, **kwargs, trace=True)


def pack_trace(case, chosen, match_id):
    c = case.spec
    if case.source == 'atlas':
        from sim.atlas.cases import cached_map, field_for_case
        from sim.atlas.design import wire as atlas_wire
        field = field_for_case(c, {'fixed': PORTFOLIO if chosen == 'ours_atlas' else chosen})
        field[0] = (1, chosen, {})
        pin = c['seat'] + ':' + chosen if c['seat'] != 'seeded' else 'seeded'
        args = (field, 'atlas', c['settings'], c['seed'], pin)
        kwargs = dict(map_data=cached_map(c['family'], c['map_seed'], c['teams'], atlas_wire(c['params'])),
                      shared_snapshots=True, horizon_prior=500)
    else:
        args = gauntlet.arguments(c, c, chosen)
        kwargs = dict(announced=c['announced'])
    rec = Recorder()
    rows, trace = rec.play(args, kwargs, chosen)
    e = rec.engine
    ours = rows[rec.ours]
    rivals = sorted((i for i in range(len(rows)) if i != rec.ours),
                    key=lambda i: (-rows[i]['net_worth'], rows[i]['team_id']))
    best = rows[rivals[0]]['net_worth']
    ratio = min(2, ours['net_worth']/best) if best else (2 if ours['net_worth'] else 1)
    actual = (ratio, ours['rank'], int(not ours['outposts_won']), ours['net_worth'])
    if actual != case.results[chosen]:
        raise ValueError(f'{match_id}: replay {actual} differs from archive {case.results[chosen]}')
    if case.chosen_scores:
        scores = tuple(r['net_worth'] if r['outposts_won'] else -1-r['net_worth']
                       for r in sorted(rows, key=lambda x: x['team']))
        if scores != case.chosen_scores:
            raise ValueError(f'{match_id}: rival scores differ from Atlas archive')
    seats = [rec.ours, *rivals[:3]]
    # Tick zero is the settled auction, before opening actions. Later states
    # are immediately after shopping. Actions at t occur AFTER the state at t.
    balances = [e.cfg['startingBalance'] - r['auction_spend'] for r in rows]
    initial_prices = rec.initial_prices
    initial = dict(tick=0, balance=balances, stock=[0]*len(e.stores), prices=initial_prices,
                   rating=[e.cfg['initialRating']]*len(e.stores), sold=[0]*len(e.stores))
    ticks = []
    for h, scores in zip([initial, *trace['history']], [balances, *rec.scores], strict=True):
        point = [h['tick']]
        for seat in seats:
            sites = e.owned[seat]
            def avg(key):
                return round(sum(h[key][s] for s in sites)/len(sites), 3) if sites else None
            point.append([scores[seat], h['balance'][seat], sum(h['stock'][s] for s in sites),
                          avg('prices'), avg('rating'), sum(h['sold'][s] for s in sites)])
        ticks.append(point)
    events = {t: [[seats.index(s), *event] for s, event in actions if s in seats]
              for t, actions in rec.events.items()}
    counts = Counter(rule for lot in rec.lots for rule in lot['rules'])
    counts.update(rule for rules in rec.rules.values() for rule in rules)
    result = dict(id=match_id, strategy=chosen, settings=case.axes, seed=c['seed'], mapSeed=c['map_seed'],
                  position=e.order.index(rec.ours)+1, ticks=e.tick, rank=ours['rank'], ratio=ratio,
                  teams=[dict(name=rows[i]['team'], policy=rows[i]['policy']) for i in seats],
                  auction=sorted(rec.lots, key=lambda l:l['lot']), counts=counts,
                  outposts={s['id']:s['name'] for s in e.stores}, drills={s['id']:s['name'] for s in e.suppliers},
                  columns=['worth', 'cash', 'stock', 'price', 'rating', 'sold'])
    stride = 1
    while True:
        kept = ticks[::stride]
        if kept[-1] != ticks[-1]:
            kept = [*kept, ticks[-1]]
        keep = {t[0] for t in kept}
        result.update(stride=stride, states=kept,
                      actions={t: a for t, a in events.items() if a and t in keep},
                      decisions={t: sorted(r) for t, r in rec.rules.items() if r and t in keep})
        if len(wire(result)) < 400_000:
            return result
        stride *= 2
        if stride > 2*len(ticks):
            raise ValueError('Replay too large even after thinning')


def trace_job(task):
    key, case, chosen, match_id = task
    path = OUT / 'matches' / (match_id + '.json')
    if not path.exists():
        save(path, pack_trace(case, chosen, match_id))
    return key, match_id


def pick_groups(cases, chosen):
    """Cover distinct axis values first, then well-supported, dissimilar cases."""
    groups = defaultdict(list)
    for key, case in cases.items():
        if chosen in case.results:
            groups[case.axes].append(key)
    eligible = set(groups)
    missed = {case.axes for case in cases.values() if chosen in case.results and case.results[chosen][2]}
    used = Counter()
    reps = []
    for _ in range(min(40, len(eligible))):
        def priority(axes):
            hits = [used[i, v] for i, v in enumerate(axes)]
            return (axes in missed, len(groups[axes]) >= 3, hits.count(0), sum(1/(1+n) for n in hits), len(groups[axes]), axes)
        axes = max(eligible, key=priority)
        eligible.remove(axes)
        used.update(enumerate(axes))
        keys = sorted(groups[axes], key=lambda k: (cases[k].results[chosen][0], cases[k].results[chosen][3], k))
        if len(keys) == 1:
            selected = [('Only match', keys[0])]
        elif len(keys) == 2:
            selected = [('Worst', keys[0]), ('Best', keys[1])]
        else:
            selected = [('Worst', keys[0]), ('Typical', keys[(len(keys)-1)//2]), ('Best', keys[-1])]
        missed_key = next((k for k in keys if cases[k].results[chosen][2]), None)
        if missed_key and missed_key not in {k for _, k in selected}:
            selected.append(('No outpost', missed_key))
        reps.extend((axes, kind, k, len(keys)) for kind, k in selected)
    # Visible-rival experiments are often singletons. Give every observed
    # visibility setting a replay, even when it cannot supply a three-match group.
    represented = {axes[5] for axes, _, _, _ in reps}
    uncovered = defaultdict(list)
    for axes, keys in groups.items():
        if axes[5] not in represented:
            uncovered[axes[5]].extend(keys)
    for mask, keys in sorted(uncovered.items()):
        keys.sort(key=lambda k: (cases[k].results[chosen][0], k))
        k = keys[(len(keys)-1)//2]
        axes = cases[k].axes
        reps.append((axes, 'Visibility example', k, len(groups[axes])))
    return reps


def summary(matches, chosen):
    by_strategy = defaultdict(list)
    paired = defaultdict(list)
    for case in matches:
        for policy, values in case.results.items():
            by_strategy[policy].append(values)
            if chosen in case.results:
                paired[policy].append(values[0] - case.results[chosen][0])
    result = {}
    for policy, values in by_strategy.items():
        n = len(values)
        ratios = sorted(v[0] for v in values)
        # Match the gauntlet's linearly interpolated 10th percentile.
        lower, rem = divmod(n-1, 10)
        p10 = ratios[lower] + rem/10*(ratios[min(lower+1, n-1)] - ratios[lower])
        diffs = paired[policy]
        result[policy] = dict(matches=n, mean=round(sum(ratios)/n, 6), p10=round(p10, 6),
                              rank=round(sum(v[1] for v in values)/n, 4), noOutpost=sum(v[2] for v in values),
                              top3=round(sum(v[1]<=3 and not v[2] for v in values)/n, 6),
                              top7=round(sum(v[1]<=7 and not v[2] for v in values)/n, 6),
                              credits=round(sum(v[3] for v in values)/n, 2), paired=len(diffs),
                              lead=round(sum(diffs)/len(diffs), 6) if diffs else None)
    return result


def make_tree(chosen, samples, report):
    counts, matches = Counter(), Counter()
    for sample in samples:
        trace = json.loads((OUT / 'matches' / (sample['id'] + '.json')).read_bytes())
        counts.update(trace['counts'])
        matches.update(trace['counts'].keys())
    groups = defaultdict(list)
    measured = {}
    if report:
        for switch, pairs, effect in re.findall(r'^\| ([^|]+?) \| (\d+) \| ([+-][\d,]+) \|', report, re.M):
            measured[switch] = int(pairs), int(effect.replace(',', ''))
    # Several published comparisons appear only in the report's player rules.
    prose = {}
    for key, pattern, alternative, multiplier in (
        ('first', r'Hunting early lots cost ([\d.]+) million credits per round against the centre on (\d+) paired', 'hunting early lots', 1_000_000),
        ('order', r'Insisting on one drill lost ([\d,]+) on (\d+) pairs', 'ordering from only one drill', 1),
        ('tail', r'A forced three-tick sell-down lost ([\d,]+) ± [\d,]+ credits on (\d+) pairs', 'a forced three-tick sell-down', 1),
    ):
        if match := re.search(pattern, report):
            amount = round(float(match[1].replace(',', '')) * multiplier)
            prose[key] = dict(credits=amount, pairs=int(match[2]), alternative=alternative, approximate=multiplier!=1)
    if match := re.search(r'The insurance toggle made no difference in those (\d+) rounds', report):
        prose['urgent'] = dict(credits=0, pairs=int(match[1]), alternative='turning off qualification insurance')
    for key, (group, condition, action, contrast) in RULES.items():
        if chosen != 'ours_atlas' and key in ATLAS_ONLY:
            continue
        if key == 'second' and chosen == 'ours':
            action = 'Compare the site with the ordinary cutoff. Keep opening-order cash and cap the price at 55% of trading value.'
            contrast = None
        evidence = prose.get(key)
        if contrast and contrast[0] in measured:
            pairs, effect = measured[contrast[0]]
            evidence = dict(credits=effect*contrast[1], pairs=pairs, alternative=contrast[2])
        groups[group].append(dict(id=key, condition=condition, action=action, times=counts[key],
                                  matches=matches[key], unit='lots' if group == 'Choosing an outpost' else 'ticks',
                                  comparison=evidence))
    return dict(strategy=chosen, matches=len(samples),
                branches=[dict(condition=k, children=v) for k,v in groups.items()])


def case_key(values):
    return '~'.join('any' if v is None else str(v) for v in values)


def build(workers):
    report = ROOT / 'docs/reviews/atlas-report.md'
    has_atlas = (any(any(d.glob('rows-*.jsonl')) for d in atlas_directories())
                 or (DATA / 'tournaments/atlas-run1/confirmation.json').exists())
    chosen = 'ours_atlas' if has_atlas and 'ours_atlas' in tournament.REGISTRY else 'ours'
    cases = {}
    gauntlet_cases(cases, chosen)
    if has_atlas:
        atlas_cases(cases, chosen)
    if not any(chosen in c.results for c in cases.values()):
        raise SystemExit(f'No saved results for {chosen}.')
    groups = pick_groups(cases, chosen)
    samples, jobs = [], []
    for axes, role, key, size in groups:
        case = cases[key]
        match_id = identity([TRACE_VERSION, key, chosen, case.results[chosen], case.chosen_scores])
        samples.append(dict(id=match_id, settings=axes, role=role, groupMatches=size,
                            ratio=case.results[chosen][0], credits=case.results[chosen][3], source=case.source))
        if not (OUT / 'matches' / (match_id + '.json')).is_file():
            jobs.append((key, case, chosen, match_id))
    print(f'{len(cases)} distinct rounds. Replaying {len(jobs)} of {len(samples)} samples.', flush=True)
    if jobs:
        with ProcessPoolExecutor(workers) as pool:
            for i, _ in enumerate(pool.map(trace_job, jobs), 1):
                if i % 12 == 0:
                    print(f'{i}/{len(jobs)} verified replays', flush=True)
    axes_values = [sorted({case.axes[i] for case in cases.values()}) for i in range(len(AXES))]
    for value in (x for values in axes_values for x in values):
        if not re.fullmatch(r'[a-zA-Z0-9_-]+', str(value)) or value == 'any':
            raise ValueError(f'Unsupported case filename component: {value!r}')
    exact = sorted({case.axes for case in cases.values()})
    played = {case.axes for case in cases.values() if chosen in case.results}
    for mask in range(1 << len(AXES)):
        buckets = defaultdict(list)
        for case in cases.values():
            values = tuple(v if mask & (1 << i) else None for i, v in enumerate(case.axes))
            buckets[values].append(case)
        for values, bucket in buckets.items():
            save(OUT / 'cases' / (case_key(values)+'.json'), summary(bucket, chosen))
    totals = Counter(p for c in cases.values() for p in c.results)
    sources = Counter()
    for c in cases.values():
        sources[c.source] += len(c.results)
    policies = [p for p in dict.fromkeys([chosen, 'ours_v0', *LABELS]) if p in totals]
    data = dict(chosen=chosen, matches=sum(totals.values()), sources=sources,
                strategies=[dict(id=p, name=LABELS[p], matches=totals[p]) for p in policies],
                axes=list(AXES), values=dict(zip(AXES, axes_values)), cases=exact,
                chosenCases=[i for i, axes in enumerate(exact) if axes in played], samples=samples,
                atlas=any(c.source=='atlas' for c in cases.values()))
    save(OUT / 'tree.json', make_tree(chosen, samples, report.read_text() if data['atlas'] and report.exists() else ''))
    save(OUT / 'index.json', data | {'written':datetime.now(timezone.utc).isoformat(timespec='seconds')})
    print(f"{data['matches']:,} strategy matches, {len(exact):,} cases, {len(samples)} replays.")


def screenshots():
    """Capture both served pages with Chrome and release the local port on exit."""
    from functools import partial
    from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
    import struct
    import subprocess
    from threading import Thread

    dest = OUT / 'shots'
    dest.mkdir(parents=True, exist_ok=True)
    handler = partial(SimpleHTTPRequestHandler, directory=ROOT)
    with ThreadingHTTPServer(('127.0.0.1', 18120), handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with tempfile.TemporaryDirectory(prefix='spice-playground-chrome-') as profile:
                for page in ('index', 'playground'):
                    for width, height in ((390, 844), (1280, 800)):
                        path = dest / f'{page}-{width}x{height}.png'
                        subprocess.run(['/usr/bin/google-chrome', '--headless=new', '--disable-gpu',
                                        '--disable-dev-shm-usage', '--no-first-run', '--hide-scrollbars',
                                        f'--user-data-dir={profile}', f'--window-size={width},{height}',
                                        '--virtual-time-budget=3000', f'--screenshot={path}',
                                        f'http://127.0.0.1:18120/{page}.html'], check=True, timeout=40)
                        if struct.unpack('>II', path.read_bytes()[16:24]) != (width, height):
                            raise ValueError(f'Unexpected screenshot size in {path}')
        finally:
            server.shutdown()
            thread.join()


def main():
    import fcntl
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers', type=int, choices=range(1, 5), default=3)
    parser.add_argument('--screenshots', action='store_true', help='capture the already-built playground and dashboard')
    args = parser.parse_args()
    os.nice(10)
    if args.screenshots:
        try:
            screenshots()
        except OSError as exc:
            raise SystemExit(f'Could not capture the local pages on port 18120: {exc}') from exc
        return
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / '.build.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        build(args.workers)


if __name__ == '__main__':
    main()
