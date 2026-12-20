"""Compare the high-cut khipu (>=3 AB->BG) against 1000331's template: L1-only sections,
two-mode BG terminators, value profiles. Uses official decoder."""
import sqlite3, sys, csv, json, os
from collections import Counter, defaultdict
sys.path.insert(0, os.path.expanduser('~/workspace/quipu-analysis/structural-spec'))
from decoder import decode_cord

DB = os.path.expanduser('~/workspace/quipu-analysis/okr-khipu.db')
OUT = os.path.expanduser('~/workspace/quipu-analysis/survey-scratch')
conn = sqlite3.connect(DB)
conn.execute('PRAGMA journal_mode=OFF')
c = conn.cursor()

CANDS = [1000331, 1000538, 1000648, 1000519, 1000396, 1000500, 1000524, 1000552, 1000658]

c.execute('''SELECT cord.CORD_ID, cord.KHIPU_ID, cord.CORD_ORDINAL, cord.CORD_LEVEL,
                    cc.COLOR_CD_1 FROM cord
             LEFT JOIN ascher_cord_color cc ON cord.CORD_ID = cc.CORD_ID''')
first = {}
for cid, kid, o, lvl, c1 in c.fetchall():
    if cid not in first:
        first[cid] = (kid, o if o is not None else 0, lvl, c1 or '?')

cl = {}
lines = [l for l in open(os.path.expanduser(
    '~/workspace/quipu-analysis/structural-spec/khipu-clusters-2026-10-11.csv'))
    if not l.startswith('#')]
for row in csv.DictReader(lines):
    cl[int(row['KHIPU_ID'])] = row['CLUSTER_NAME']

prov = {}
c.execute('SELECT KHIPU_ID, PROVENANCE, REGION, MUSEUM_NAME FROM khipu_main')
for kid, p, r, m in c.fetchall():
    prov[kid] = (p or '', r or '', m or '')

out = {}
for kid in CANDS:
    l1 = sorted([(o, cid, c1) for cid, (k2, o, lvl, c1) in first.items()
                 if k2 == kid and lvl == 1])
    n = len(l1)
    cs = [x[2] for x in l1]
    cuts = [i for i in range(n - 1) if cs[i] == 'AB' and cs[i + 1] == 'BG']
    www = sum(1 for i in range(n - 2)
              if cs[i] == 'W' and cs[i + 1] == 'W' and cs[i + 2] == 'W')
    bounds = [0] + [i + 1 for i in cuts] + [n]
    secs = []
    bg_modes = Counter()
    for a, b in zip(bounds[:-1], bounds[1:]):
        seg = l1[a:b]
        segbg = [(o, cid) for o, cid, col in seg if col == 'BG']
        modes = []
        for o, cid in segbg:
            c2 = conn.cursor()
            c2.execute('''SELECT TYPE_CODE, DIRECTION, COUNT(*) FROM knot WHERE CORD_ID=?
                          GROUP BY TYPE_CODE, DIRECTION ORDER BY COUNT(*) DESC LIMIT 1''', (cid,))
            r = c2.fetchone()
            m = (r[0], r[1]) if r else ('none',)
            modes.append(m); bg_modes[m] += 1
        vals = []
        for o, cid, col in seg:
            d = decode_cord(conn, cid)
            if d['value'] is not None:
                vals.append(d['value'])
        secs.append({'len': b - a, 'colors': Counter(x[2] for x in seg).most_common(4),
                     'bg_modes': modes,
                     'val_median': (sorted(vals)[len(vals)//2] if vals else None),
                     'val_max': max(vals) if vals else None,
                     'val_sum': sum(vals)})
    # overall value profile
    allvals = []
    for o, cid, col in l1:
        d = decode_cord(conn, cid)
        if d['value'] is not None:
            allvals.append(d['value'])
    nz = [v for v in allvals if v > 0]
    dom = Counter(nz).most_common(3)
    out[kid] = {
        'n_l1': n, 'n_cuts_L1': len(cuts), 'n_www_L1': www,
        'cluster': cl.get(kid), 'provenance': prov.get(kid),
        'bg_modes': {str(k): v for k, v in bg_modes.items()},
        'n_sections': len(secs),
        'sec_lens': [s['len'] for s in secs],
        'sec_color_tops': [s['colors'][0] if s['colors'] else None for s in secs],
        'val_median': sorted(allvals)[len(allvals)//2] if allvals else None,
        'val_max': max(allvals) if allvals else None,
        'zero_frac': round(sum(1 for v in allvals if v == 0)/len(allvals), 3) if allvals else None,
        'dom_vals': dom,
        'dom_frac': round(dom[0][1]/len(nz), 3) if dom and nz else 0,
        'palette': len(set(cs)),
    }

with open(f'{OUT}/highcut_compare.json', 'w') as f:
    json.dump(out, f, indent=1, default=str)
for kid, d in out.items():
    print(kid, '| cl:', d['cluster'], '| prov:', d['provenance'][0][:40],
          '| L1:', d['n_l1'], '| cuts:', d['n_cuts_L1'], '| www:', d['n_www_L1'],
          '| pal:', d['palette'], '| med:', d['val_median'], '| max:', d['val_max'],
          '| zero:', d['zero_frac'], '| dom:', d['dom_vals'][:2], d['dom_frac'])
    print('   bg_modes:', d['bg_modes'], '| sec lens:', d['sec_lens'][:14])
print('done')
