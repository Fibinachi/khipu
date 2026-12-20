"""Scribal school workstream: verify markers, compare body templates, symbol-family hunt.
Runs bulk decode in memory. Writes results JSON for the report."""
import sqlite3, json, os
from collections import Counter, defaultdict
import statistics as stats

DB = os.path.expanduser('~/workspace/quipu-analysis/okr-khipu.db')
OUT = os.path.expanduser('~/workspace/quipu-analysis/survey-scratch')
CANDS = [1000331, 1000396, 1000507, 1000321, 1000659]

conn = sqlite3.connect(DB)
conn.execute('PRAGMA journal_mode=OFF')
c = conn.cursor()

# ---------- load cords + colors ----------
print('loading cords...', flush=True)
c.execute('''SELECT cord.CORD_ID, cord.KHIPU_ID, cord.CORD_ORDINAL, cord.CORD_LEVEL,
                    cc.COLOR_CD_1, cc.COLOR_CD_2
             FROM cord LEFT JOIN ascher_cord_color cc ON cord.CORD_ID = cc.CORD_ID''')
cords = {}  # cid -> dict
for cid, kid, o, lvl, c1, c2 in c.fetchall():
    if cid not in cords:
        cords[cid] = {'kid': kid, 'ord': o, 'lvl': lvl, 'c1': c1 or '?', 'c2': c2 or ''}
print(len(cords), 'cords', flush=True)

# ---------- load knot clusters + knots, bulk decode ----------
print('loading knots...', flush=True)
c.execute('''SELECT kc.CORD_ID, kc.CLUSTER_ID, kc.START_POS
             FROM knot_cluster kc ORDER BY kc.START_POS DESC''')
cord_clusters = defaultdict(list)  # cid -> [cluster_id in units->high order]
for cid, clid, sp in c.fetchall():
    cord_clusters[cid].append(clid)

c.execute('''SELECT CLUSTER_ID, TYPE_CODE, NUM_TURNS, COUNT(*) FROM knot
             GROUP BY CLUSTER_ID, TYPE_CODE, NUM_TURNS''')
cl_knots = defaultdict(list)
for clid, t, turns, n in c.fetchall():
    cl_knots[clid].append((t or '', turns, n))

def decode_fast(cid):
    """Type-aware decode: units cluster nearest free end (first in list = max START_POS).
    L/SP/LL/BL turns=digit 2-9; E/EE=1; tens+: S/TF count=digit.
    Returns (value, ok) where ok=False if non-standard."""
    clusters = cord_clusters.get(cid, [])
    if not clusters:
        return (0, True)
    value = 0
    for place, clid in enumerate(clusters):
        knots = cl_knots.get(clid, [])
        if place == 0:
            tot = sum(n for _, _, n in knots)
            if tot == 0:
                digit, ok = 0, True
            elif len(knots) == 1:
                t, turns, n = knots[0]
                if t in ('L','SP','LL','BL') and n == 1 and turns and 1 <= turns <= 9:
                    digit, ok = int(turns), True
                elif t in ('E','EE') and n == 1:
                    digit, ok = 1, True
                else:
                    digit, ok = 0, False
            else:
                digit, ok = 0, False
            if not ok:
                return (None, False)
            value += digit
        else:
            digit = 0
            for t, turns, n in knots:
                if t in ('S','TF'):
                    digit += n
                else:
                    return (None, False)
            value += digit * (10 ** place)
    return (value, True)

print('decoding...', flush=True)
cord_value = {}
for cid in cords:
    cord_value[cid] = decode_fast(cid)

# ---------- per-khipu ordered sequences ----------
kseq = defaultdict(list)  # kid -> list of (ord, cid) sorted
for cid, d in cords.items():
    kseq[d['kid']].append((d['ord'] if d['ord'] is not None else 0, cid))
for kid in kseq:
    kseq[kid].sort()

def khipu_report(kid):
    seq = kseq[kid]
    items = [cords[cid] for _, cid in seq]
    n = len(items)
    l1 = [x for x in items if x['lvl'] == 1]
    maxlvl = max((x['lvl'] or 0) for x in items)
    subs = n - len(l1)
    # markers
    cols = [x['c1'] for x in items]
    abbg = [(i) for i in range(n-1) if cols[i]=='AB' and cols[i+1]=='BG']
    www = [i for i in range(n-2) if cols[i]=='W' and cols[i+1]=='W' and cols[i+2]=='W']
    # dominant knot type+direction per cord
    # BG split
    c2 = conn.cursor()
    bg_types = set()
    for _, cid in seq:
        c2.execute('''SELECT TYPE_CODE, DIRECTION, COUNT(*) FROM knot WHERE CORD_ID=?
                      GROUP BY TYPE_CODE, DIRECTION ORDER BY COUNT(*) DESC LIMIT 1''', (cid,))
        r = c2.fetchone()
        if r and cords[cid]['c1'] == 'BG':
            bg_types.add(((r[0] or '?'), (r[1] or '?')))
    # values for L1 cords
    l1cids = [cid for _, cid in seq if cords[cid]['lvl'] == 1]
    l1vals, l1ok = [], []
    for cid in l1cids:
        v, ok = cord_value[cid]
        if ok:
            l1vals.append(v); l1ok.append(cid)
    n_ok = len(l1vals)
    nz = [v for v in l1vals if v > 0]
    pal = Counter(x['c1'] for x in items)
    # pair-group consistency: fraction of cords in color runs of exactly length 2
    runs = []
    i = 0
    while i < n:
        j = i
        while j < n and cols[j] == cols[i]:
            j += 1
        runs.append(j - i)
        i = j
    pair_frac = sum(1 for r in runs if r == 2) * 2 / n if n else 0
    return {
        'khipu_id': kid, 'n_cords': n, 'n_l1': len(l1), 'n_subs': subs,
        'max_level': maxlvl,
        'n_abbg': len(abbg), 'abbg_pos': abbg,
        'n_www_triplets': len(www), 'www_pos': www,
        'bg_knot_types': sorted(bg_types),
        'bg_split': ('L','S') in bg_types and ('E','Z') in bg_types,
        'l1_decodable_frac': round(n_ok/len(l1), 3) if l1 else 0,
        'l1_median': stats.median(l1vals) if l1vals else None,
        'l1_max': max(l1vals) if l1vals else None,
        'l1_zero_frac': round(sum(1 for v in l1vals if v==0)/n_ok, 3) if n_ok else None,
        'l1_div10_frac': round(sum(1 for v in nz if v % 10 == 0)/len(nz), 3) if nz else 0,
        'l1_n_distinct': len(set(l1vals)),
        'palette_size': len(pal), 'top_colors': pal.most_common(6),
        'pair_group_frac': round(pair_frac, 3),
        'run_lengths': Counter(runs).most_common(8),
    }

report = {}
for kid in CANDS:
    print('khipu', kid, flush=True)
    report[kid] = khipu_report(kid)

with open(f'{OUT}/five_khipu_body.json', 'w') as f:
    json.dump(report, f, indent=1, default=str)
print('wrote five_khipu_body.json', flush=True)

# ---------- sections: split by AB->BG; per-section profiles ----------
def section_profile(kid):
    seq = kseq[kid]
    items = [(cid, cords[cid]) for _, cid in seq]
    n = len(items)
    cuts = [i for i in range(n-1)
            if items[i][1]['c1'] == 'AB' and items[i+1][1]['c1'] == 'BG']
    bounds = [0] + [i+1 for i in cuts] + [n]
    secs = []
    for a, b in zip(bounds[:-1], bounds[1:]):
        seg = items[a:b]
        cols = [x[1]['c1'] for x in seg]
        vals = []
        for cid, x in seg:
            v, ok = cord_value[cid]
            if ok and x['lvl'] == 1:
                vals.append(v)
        # terminator knot types of the BG run that ended the section (look at b..)
        secs.append({
            'start': a, 'end': b, 'len': b-a,
            'colors': Counter(cols).most_common(4),
            'n_l1': sum(1 for _, x in seg if x['lvl'] == 1),
            'val_sum': sum(vals), 'val_median': stats.median(vals) if vals else None,
            'val_max': max(vals) if vals else None,
        })
    return {'n_cuts': len(cuts), 'sections': secs}

sec_rep = {kid: section_profile(kid) for kid in CANDS}
with open(f'{OUT}/five_khipu_sections.json', 'w') as f:
    json.dump(sec_rep, f, indent=1, default=str)
print('wrote five_khipu_sections.json', flush=True)

# ---------- corpus-wide: constant-value / symbol-string family hunt ----------
print('corpus-wide value-variance scan...', flush=True)
fam = []
for kid, seq in kseq.items():
    l1cids = [cid for _, cid in seq if cords[cid]['lvl'] == 1]
    if len(l1cids) < 10:
        continue
    vals, okc = [], []
    for cid in l1cids:
        v, ok = cord_value[cid]
        if ok:
            vals.append(v); okc.append(cid)
    if len(vals) < 8:
        continue
    nz = [v for v in vals if v > 0]
    if not nz:
        continue  # all-zero = blank-ish, different question
    ndist = len(set(nz))
    top, topn = Counter(nz).most_common(1)[0]
    dom_frac = topn / len(nz)
    pal = len(set(cords[cid]['c1'] for cid in l1cids))
    n_knots = sum(1 for cid in okc)  # decodable cords count
    fam.append({'kid': kid, 'n_l1': len(l1cids), 'n_dec': len(vals),
                'n_nonzero': len(nz), 'n_distinct_nz': ndist,
                'dom_val': top, 'dom_frac': round(dom_frac, 3),
                'palette': pal})
fam.sort(key=lambda r: (-r['dom_frac'], r['n_distinct_nz']))
with open(f'{OUT}/symbol_family_candidates.json', 'w') as f:
    json.dump(fam[:60], f, indent=1)
# strictest: dom_frac >= 0.9 and palette >= 4
strict = [r for r in fam if r['dom_frac'] >= 0.9 and r['palette'] >= 4 and r['n_nonzero'] >= 8]
with open(f'{OUT}/symbol_family_strict.json', 'w') as f:
    json.dump(strict, f, indent=1)
print('strict symbol candidates:', len(strict), flush=True)
print('done', flush=True)
