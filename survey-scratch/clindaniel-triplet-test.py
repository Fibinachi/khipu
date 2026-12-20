"""Corpus-wide test of Clindaniel's arithmetic-sequence reading.

Clindaniel (2019, Ch4/Ch6) on Inkawasi UR267A/UR255: cords in a sequence
signify arithmetic actions by color (e.g. W = add, AB = subtract), and a
compound-color cord terminates the sequence as the "result" cord whose value
is the net of the preceding actions. Fig 6.2 example: 90 added, 15
subtracted, 75 result.

Testable proxy, corpus-wide: sliding windows of 3 consecutive level-1 cords
[A, B, C] where C is compound-colored and A, B are solid-colored. Closure =
C == A - B (difference) or C == A + B (sum). Null = values shuffled within
each khipu (colors and positions fixed), 50 reps. Splits: Inkawasi
(provenance Incahuasi) vs rest; by FORM_TYPE from quipu-classification.csv.

Only high-confidence decodes from structural-spec/decoder.py. First cord per
ordinal (CORD_ORDINAL is not unique). Zero-value result cords excluded from
the main rate (degenerate) and counted separately.
"""
import sqlite3, csv, random, sys
from collections import defaultdict, Counter
sys.path.insert(0, '/home/hatch/workspace/quipu-analysis/structural-spec')
from decoder import decode_cord

DB = '/home/hatch/workspace/quipu-analysis/okr-khipu.db'
conn = sqlite3.connect(DB)
c = conn.cursor()

# provenance + form type
c.execute("SELECT KHIPU_ID, PROVENANCE FROM khipu_main")
prov = {k: (p or '') for k, p in c.fetchall()}
types = {}
with open('/home/hatch/workspace/quipu-analysis/structural-spec/quipu-classification.csv') as f:
    for row in csv.DictReader(f):
        types[int(row['KHIPU_ID'])] = row['FORM_TYPE']

# level-1 cords, first per ordinal, with colors
c.execute("""SELECT c.KHIPU_ID, c.CORD_ID, c.CORD_ORDINAL, cc.COLOR_CD_1, cc.COLOR_CD_2
  FROM cord c LEFT JOIN ascher_cord_color cc ON c.CORD_ID = cc.CORD_ID
  WHERE c.CORD_LEVEL = 1 ORDER BY c.KHIPU_ID, c.CORD_ORDINAL, c.CORD_ID""")
seqs = defaultdict(list)   # khipu -> [(ordinal, color1, compound_bool, cord_id)]
seen_ord = defaultdict(set)
for kid, cid, o, c1, c2 in c.fetchall():
    if o in seen_ord[kid]:
        continue
    seen_ord[kid].add(o)
    seqs[kid].append((o, (c1 or '').strip(), bool((c2 or '').strip()), cid))

print(f"khipu with L1 cords: {len(seqs)}", flush=True)
# decode
decoded = {}  # (kid, idx) -> value or None
n_high = n_tot = 0
for kid, lst in seqs.items():
    for i, (o, col, comp, cid) in enumerate(lst):
        r = decode_cord(conn, cid)
        n_tot += 1
        if r['confidence'] == 'high' and r['value'] is not None:
            decoded[(kid, i)] = r['value']
            n_high += 1
print(f"decoded cords: {n_tot}, high-confidence: {n_high} ({n_high / max(n_tot,1):.1%})", flush=True)

# build triplet list
trips = []  # (kid, A, B, C, Acol, Bcol)
n_zero_result = 0
for kid, lst in seqs.items():
    for i in range(len(lst) - 2):
        oA, colA, compA, _ = lst[i]
        oB, colB, compB, _ = lst[i + 1]
        oC, colC, compC, _ = lst[i + 2]
        if compA or compB or not compC:
            continue
        if colA == '' or colB == '' or colC == '':
            continue
        va, vb, vc = decoded.get((kid, i)), decoded.get((kid, i + 1)), decoded.get((kid, i + 2))
        if va is None or vb is None or vc is None:
            continue
        if vc == 0:
            n_zero_result += 1
            continue
        trips.append((kid, va, vb, vc, colA, colB))
print(f"triplets (solid, solid, compound; high-conf; nonzero result): {len(trips)}; zero-result excluded: {n_zero_result}", flush=True)

def rates(trip_list):
    n = len(trip_list)
    if n == 0:
        return (0, 0.0, 0.0, 0.0)
    d = sum(1 for _, a, b, cc, _, _ in trip_list if a > b and cc == a - b)
    s = sum(1 for _, a, b, cc, _, _ in trip_list if cc == a + b)
    e = sum(1 for _, a, b, cc, _, _ in trip_list if (a > b and cc == a - b) or cc == a + b)
    return (n, d / n, s / n, e / n)

def null_rates(trip_list, reps=50, seed=7):
    rng = random.Random(seed)
    by_kid = defaultdict(list)
    for t in trip_list:
        by_kid[t[0]].append(t)
    # shuffle values within khipu: rebuild triplets from shuffled value lists
    null_e, null_d, null_s = [], [], []
    for _ in range(reps):
        fake = []
        for kid, tl in by_kid.items():
            vals = [t[1] for t in tl]  # not positional; simpler: shuffle A/B/C values jointly
            # shuffle the C values against (A,B) pairs: breaks alignment only
            cs = [t[3] for t in tl]
            rng.shuffle(cs)
            for (k, a, b, _, ca, cb), cn in zip(tl, cs):
                fake.append((k, a, b, cn, ca, cb))
        _, dd, ss, ee = rates(fake)
        null_d.append(dd); null_s.append(ss); null_e.append(ee)
    null_d.sort(); null_s.sort(); null_e.sort()
    return (sum(null_d)/reps, null_d[int(0.95*reps)],
            sum(null_s)/reps, null_s[int(0.95*reps)],
            sum(null_e)/reps, null_e[int(0.95*reps)])

def report(name, trip_list):
    n, d, s, e = rates(trip_list)
    md, p95d, ms, p95s, me, p95e = null_rates(trip_list)
    print(f"\n{name}: n={n}")
    print(f"  diff  C=A-B: {d:.3%}  (null mean {md:.3%}, p95 {p95d:.3%})")
    print(f"  sum   C=A+B: {s:.3%}  (null mean {ms:.3%}, p95 {p95s:.3%})")
    print(f"  either:      {e:.3%}  (null mean {me:.3%}, p95 {p95e:.3%})")

report("ALL", trips)
ink = [t for t in trips if prov.get(t[0]) == 'Incahuasi']
report("INKAWASI (provenance Incahuasi)", ink)
rest = [t for t in trips if prov.get(t[0]) != 'Incahuasi']
report("REST", rest)
# A and B different colors subset
diffcol = [t for t in trips if t[4] != t[5]]
report("ALL, A color != B color", diffcol)
# by form type
bytype = defaultdict(list)
for t in trips:
    bytype[types.get(t[0], 'unclassified')].append(t)
for tname, tl in sorted(bytype.items(), key=lambda kv: -len(kv[1])):
    if len(tl) >= 100:
        report(f"TYPE {tname}", tl)
print(f"\nkhipu contributing triplets: {len(set(t[0] for t in trips))}")
