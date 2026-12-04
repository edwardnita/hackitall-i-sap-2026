"""Summarise matched House 01 round or three-round final results from edge experiments."""
import argparse
from collections import defaultdict
import csv
import json
from math import ceil, floor
from pathlib import Path
import random
from statistics import mean
import sys


def percentile(values, fraction):
    ordered = sorted(values)
    at = (len(ordered) - 1) * fraction
    lo = floor(at)
    return ordered[lo] + (at - lo) * (ordered[ceil(at)] - ordered[lo])


def bootstrap(groups):
    """Resample whole finals within each field, retaining each final's three rounds."""
    rng = random.Random(813713)
    count = sum(map(len, groups))
    draws = [sum(sum(rng.choices(values, k=len(values))) for values in groups) / count for _ in range(5000)]
    return percentile(draws, .025), percentile(draws, .975)


def pairing(row):
    if 'rounds' in row:
        return (row.get('visibility', 'kit'), row.get('rival_policy'), row.get('rival_copies', 0),
                row['series'], row['field'], tuple((r['map'], r['seed']) for r in row['rounds']))
    if row.get('defender_policy', row['policy']) != row['policy'] or row.get('copies', 1) != 1:
        raise ValueError('This summary expects the challenger in House 01. Use the rival-seat analysis for other seats.')
    return (row.get('visibility', 'kit'), row['split'], row['cell'], row['field'],
            row['seed'], row['map_seed'], row['lot'], row['announced'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paths', type=Path, nargs='+', help='JSONL results with a matched control for each challenger')
    parser.add_argument('--control', default='ours_v2')
    opts = parser.parse_args()
    policies = defaultdict(dict)
    modes = set()
    for path in opts.paths:
        with path.open() as stream:
            for line in stream:
                row = json.loads(line)
                modes.add('rounds' in row)
                key = pairing(row)
                rows = policies[row['policy']]
                if key in rows:
                    raise ValueError(f'Duplicate {row["policy"]} on {key}')
                rows[key] = row
    if len(modes) != 1 or opts.control not in policies:
        parser.error('Supply a control and either single-round or final results')
    series = modes.pop()
    credits = 'overall' if series else 'worth'
    divisor = 3 if series else 1
    control = policies.pop(opts.control)
    output = csv.writer(sys.stdout)
    columns = ['policy', 'pairs', 'credits_per_round', 'mixed', 'blind', 'mirror', 'worst_control_decile',
               'paired_p10', 'worst_pair', 'different_pairs', 'without_award_or_classified']
    if series:
        columns += ['three_round_gain', '95pct_low', '95pct_high', 'first', 'top_seven']
    output.writerow(columns)
    summaries = []
    for name, rows in policies.items():
        keys = sorted(rows, key=lambda k: (control[k][credits], k))
        deltas = [(rows[k][credits] - control[k][credits]) / divisor for k in keys]
        fields = [[d for k, d in zip(keys, deltas) if rows[k]['field'] == f] for f in ('mixed', 'blind', 'mirror')]
        worst = deltas[:ceil(len(keys) / 10)]
        values = [mean(deltas), *(mean(f) for f in fields), mean(worst), percentile(deltas, .1), min(deltas)]
        classified = sum(row['classification'] is not None if series else row['stores'] == 0 for row in rows.values())
        summary = [name, len(keys), *map(round, values), sum(bool(d) for d in deltas), classified]
        if series:
            lo, hi = bootstrap(fields)
            summary.extend([round(divisor * mean(deltas)), round(lo), round(hi),
                            sum(r['rank'] == 1 for r in rows.values()), sum(r['rank'] <= 7 for r in rows.values())])
        summaries.append(summary)
    output.writerows(sorted(summaries, key=lambda row: -row[2]))


if __name__ == '__main__':
    main()
