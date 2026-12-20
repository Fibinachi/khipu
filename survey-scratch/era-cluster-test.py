"""Separate Inka from colonial khipu using postconquest signals?

Postconquest toolkit (Hyland via Clindaniel 2019): phonetic color naming
(Collata, absent from OKR), banding vs seriation color patterns (Anchucaya:
banded = individual-level, seriated = group-level labor data), letter
formats, S/Z moiety knot conventions. Measurable OKR proxies per khipu:
banding (color run lengths), seriation (color bigram repetition), compound
rate, palette size/density, knot-direction shares, cord twist shares,
attachment shares, depth, knot density, W share, uncolored share.

Validation sets (from khipu_main):
- COLONIAL strong: Santa UR087-UR092 (1000270-1000275), matched to the 1670
  revisita by Medrano & Urton 2018.
- COLONIAL weak: QU01-QU19 dated exactly 1600-01-01 (18 khipu, blank
  provenance; identical dates smell like a catalog default).
- INKA strong: provenance Incahuasi (52) + Leymebamba (22), minus the 2
  Leymebamba khipu also dated 1600 (conflict cases, reported separately).
- CONFLICT: 1000023, 1000024 (Leymebamba funerary AND dated 1600).

Method: (1) feature-wise comparison of labeled sets (medians, ranges);
(2) blind k-means k=2 on standardized features (numpy), then contingency
of clusters vs labeled sets, vs form type, vs provenance.
"""
import sqlite3, csv
from collections import Counter, defaultdict
import numpy as np

DB = '/home/hatch/workspace/quipu-analysis/okr-khipu.db'
conn = sqlite3.connect(DB)
c = conn.cursor()

c.execute("SELECT DISTINCT TWIST FROM cord")
print("TWIST values:", sorted(r[0] for r in c.fetchall() if r[0] is not None))
c.execute("SELECT DISTINCT ATTACHMENT_TYPE FROM cord")
print("ATTACHMENT values:", sorted(r[0] for r in c.fetchall() if r[0] is not None))
c.execute("SELECT DISTINCT FIBER FROM cord")
print("FIBER values:", sorted(r[0] for r in c.fetchall() if r[0] is not None))

# labeled sets
c.execute("SELECT KHIPU_ID FROM khipu_main WHERE PROVENANCE='Santa'")
COLONIAL_S = set(r[0] for r in c.fetchall())
c.execute("SELECT KHIPU_ID FROM khipu_main WHERE EARLIEST_AGE LIKE '1600%'")
dated = set(r[0] for r in c.fetchall())
c.execute("SELECT KHIPU_ID FROM khipu_main WHERE PROVENANCE='Incahuasi'")
INKA_INC = set(r[0] for r in c.fetchall())
c.execute("SELECT KHIPU_ID FROM khipu_main WHERE PROVENANCE='Leymebamba'")
INKA_LEY = set(r[0] for r in c.fetchall())
CONFLICT = dated & INKA_LEY
COLONIAL_W = dated - INKA_LEY - COLONIAL_S
INKA = (INKA_INC | INKA_LEY) - dated - COLONIAL_S
print(f"\nCOLONIAL strong (Santa): {sorted(COLONIAL_S)}")
print(f"COLONIAL weak (dated 1600, non-Leymebamba): n={len(COLONIAL_W)}")
print(f"INKA (Incahuasi+Leymebamba, dated excluded): n={len(INKA)}")
print(f"CONFLICT (Leymebamba + dated 1600): {sorted(CONFLICT)}")

# per-khipu L1 sequences
c.execute("""SELECT c.KHIPU_ID, c.CORD_ID, c.CORD_ORDINAL, cc.COLOR_CD_1, cc.COLOR_CD_2,
  c.TWIST, c.ATTACHMENT_TYPE, c.FIBER, c.CORD_LEVEL
  FROM cord c LEFT JOIN ascher_cord_color cc ON c.CORD_ID = cc.CORD_ID
  ORDER BY c.KHIPU_ID, c.CORD_LEVEL, c.CORD_ORDINAL, c.CORD_ID""")
rows = c.fetchall()
# knot direction + counts per cord (knot table has no KHIPU_ID; join via cord)
c.execute("""SELECT c.CORD_ID, k.DIRECTION, COUNT(*)
  FROM knot k JOIN cord c ON k.CORD_ID = c.CORD_ID
  GROUP BY c.CORD_ID, k.DIRECTION""")
kdir = defaultdict(Counter)
for cid, d, n in c.fetchall():
    kdir[cid][d or 'blank'] += n
c.execute("SELECT CORD_ID, COUNT(*) FROM knot GROUP BY CORD_ID")
kcount = {r[0]: r[1] for r in c.fetchall()}

seqs = defaultdict(list)
meta = defaultdict(lambda: {'levels': Counter(), 'twist': Counter(), 'att': Counter(),
                            'fiber': Counter(), 'ncords': 0})
seen = defaultdict(set)
for kid, cid, o, c1, c2, tw, att, fib, lvl in rows:
    meta[kid]['levels'][lvl] += 1
    meta[kid]['ncords'] += 1
    if lvl != 1:
        continue
    if o in seen[kid]:
        continue
    seen[kid].add(o)
    meta[kid]['twist'][tw or 'blank'] += 1
    meta[kid]['att'][att or 'blank'] += 1
    meta[kid]['fiber'][fib or 'blank'] += 1
    seqs[kid].append(((c1 or '').strip(), bool((c2 or '').strip()), cid))

FEATS = ['n_l1', 'max_level', 'sub_ratio', 'mean_run', 'max_run', 'distinct_colors',
         'palette_density', 'bigram_repeat', 'compound_rate', 'W_share', 'uncolored_share',
         'dir_S', 'dir_Z', 'dir_U', 'dir_recorded', 'twist_S', 'twist_Z', 'twist_U',
         'att_recto', 'att_verso', 'knots_per_cord', 'fiber_cotton']
feat = {}
for kid, lst in seqs.items():
    if len(lst) < 5:
        continue
    cols = [x[0] for x in lst]
    comps = [x[1] for x in lst]
    runs, cur = [], 1
    for a, b in zip(cols, cols[1:]):
        if a == b:
            cur += 1
        else:
            runs.append(cur); cur = 1
    runs.append(cur)
    bigrams = Counter(zip(cols, cols[1:]))
    nbig = max(len(cols) - 1, 1)
    bigrep = sum(1 for i in range(len(cols) - 1) if bigrams[(cols[i], cols[i + 1])] > 1) / nbig
    dc = Counter()
    nknots = 0
    for _, _, cid in lst:
        dc.update(kdir.get(cid, {}))
        nknots += kcount.get(cid, 0)
    dtot = sum(dc.values())
    drec = sum(v for k, v in dc.items() if k in ('S', 'Z', 'U'))
    m = meta[kid]
    tw = m['twist']; twtot = sum(tw.values())
    at = m['att']; atttot = sum(at.values())
    fb = m['fiber']; fbtot = sum(fb.values())
    feat[kid] = {
        'n_l1': len(lst),
        'max_level': max(m['levels']) if m['levels'] else 1,
        'sub_ratio': m['ncords'] / max(len(lst), 1),
        'mean_run': float(np.mean(runs)),
        'max_run': max(runs),
        'distinct_colors': len(set(cols)),
        'palette_density': len(set(cols)) / len(lst),
        'bigram_repeat': bigrep,
        'compound_rate': sum(comps) / len(lst),
        'W_share': cols.count('W') / len(lst),
        'uncolored_share': cols.count('') / len(lst),
        'dir_S': dc.get('S', 0) / max(dtot, 1),
        'dir_Z': dc.get('Z', 0) / max(dtot, 1),
        'dir_U': dc.get('U', 0) / max(dtot, 1),
        'dir_recorded': drec / max(dtot, 1),
        'twist_S': tw.get('S', 0) / max(twtot, 1),
        'twist_Z': tw.get('Z', 0) / max(twtot, 1),
        'twist_U': tw.get('U', 0) / max(twtot, 1),
        'att_recto': sum(v for k, v in at.items() if k == 'R') / max(atttot, 1),
        'att_verso': sum(v for k, v in at.items() if k == 'V') / max(atttot, 1),
        'knots_per_cord': nknots / len(lst),
        'fiber_cotton': fb.get('CN', 0) / max(fbtot, 1),
    }
print(f"\nkhipu with features: {len(feat)}")

def summ(name, kids):
    kids = [k for k in kids if k in feat]
    print(f"\n{name} (n={len(kids)}): median [min, max]")
    for f in FEATS:
        vals = sorted(feat[k][f] for k in kids)
        if not vals:
            continue
        med = vals[len(vals) // 2]
        print(f"  {f:16s} {med:8.3f}  [{vals[0]:.3f}, {vals[-1]:.3f}]")

summ("COLONIAL strong (Santa)", COLONIAL_S)
summ("COLONIAL weak (dated 1600)", COLONIAL_W)
summ("INKA (Incahuasi+Leymebamba)", INKA)
summ("CONFLICT", CONFLICT)

# blind k-means k=2 (numpy, deterministic init: farthest points)
kids = sorted(feat)
X = np.array([[feat[k][f] for f in FEATS] for k in kids], dtype=float)
mu, sd = X.mean(0), X.std(0)
sd[sd == 0] = 1.0
Z = (X - mu) / sd
rng = np.random.RandomState(0)
# k-means++ style init, 20 restarts, keep best inertia
best = None
for _ in range(20):
    idx = [rng.randint(len(kids))]
    d2 = ((Z - Z[idx[0]]) ** 2).sum(1)
    for _ in range(1):
        idx.append(int(np.argmax(d2)))
    C = Z[idx].copy()
    for _ in range(100):
        dist = ((Z[:, None, :] - C[None, :, :]) ** 2).sum(2)
        lab = dist.argmin(1)
        newC = np.array([Z[lab == j].mean(0) if (lab == j).any() else C[j] for j in range(2)])
        if np.allclose(newC, C):
            break
        C = newC
    inertia = float(((Z - C[lab]) ** 2).sum())
    if best is None or inertia < best[0]:
        best = (inertia, lab.copy(), C.copy())
_, lab, _ = best
cl = {kids[i]: int(lab[i]) for i in range(len(kids))}
print("\ncluster sizes:", Counter(lab))
for name, s in [("COLONIAL strong", COLONIAL_S), ("COLONIAL weak", COLONIAL_W),
                ("INKA", INKA), ("CONFLICT", CONFLICT)]:
    cc = Counter(cl[k] for k in s if k in cl)
    print(f"  {name}: clusters {dict(cc)}")
# what do clusters track? form type + provenance
types = {}
with open('/home/hatch/workspace/quipu-analysis/structural-spec/quipu-classification.csv') as f:
    for row in csv.DictReader(f):
        types[int(row['KHIPU_ID'])] = row['FORM_TYPE']
print("\ncluster x form type:")
ct = defaultdict(Counter)
for k in kids:
    ct[types.get(k, 'unclassified')][cl[k]] += 1
for t, cc in sorted(ct.items(), key=lambda kv: -sum(kv[1].values())):
    print(f"  {t:28s} {dict(cc)}")
print("\ncluster x top provenances:")
c.execute("SELECT KHIPU_ID, PROVENANCE FROM khipu_main")
prov = {r[0]: r[1] for r in c.fetchall()}
cp = defaultdict(Counter)
for k in kids:
    cp[prov.get(k, '')][cl[k]] += 1
for p, cc in sorted(cp.items(), key=lambda kv: -sum(kv[1].values()))[:12]:
    print(f"  {p or '(blank)':28s} {dict(cc)}")
# cluster feature means
print("\ncluster feature means:")
for j in range(2):
    members = [kids[i] for i in range(len(kids)) if lab[i] == j]
    print(f"  cluster {j} (n={len(members)}):")
    for f in FEATS:
        print(f"    {f:16s} {np.mean([feat[k][f] for k in members]):8.3f}")
import json
json.dump({'features': {str(k): feat[k] for k in kids}, 'cluster': cl,
           'sets': {'colonial_strong': sorted(COLONIAL_S), 'colonial_weak': sorted(COLONIAL_W),
                    'inka': sorted(INKA), 'conflict': sorted(CONFLICT)}},
          open('/home/hatch/workspace/quipu-analysis/survey-scratch/era-cluster.json', 'w'), indent=1)
print("\nsaved survey-scratch/era-cluster.json")
