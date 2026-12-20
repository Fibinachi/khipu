#!/usr/bin/env python3
"""AB:Es neighborhood-function test — 2026-10-16 session.

Charles's hypothesis: the AB:Es marker sign (S-twist figure-eight on AB cords)
is a FUNCTION of its neighboring cords (like a formula cell), not an independent sign.

Corpus: 24 funerary khipu (FUNERARY_22 ∪ MIS18, per funerary-narrative-survey.md §1).
Method rules honored: hierarchy from CORD_LEVEL, order from CORD_ORDINAL, never
PENDANT_FROM; type-aware knot decoding via decoder.decode_cord (L-turns=units,
S-counts=tens+). Deterministic: fixed random seed, no interactive steps.

Branches tested:
  (a) fires at value thresholds/totals
  (b) fires at color transitions
  (c) fires on specific knot-type contexts
  (d) neighborhoods are random (hypothesis dies)
  (e) COMPUTED-VALUE: AB:Es marks the site of a computation over its ±2
      neighborhood whose result is a linguistically meaningful number.
      Pre-registered candidates over neighbor decoded values v1..v4 (cord order),
      bounded to yupana-level math an educated Inca administrator could do
      routinely (addition, subtraction, decimal concatenation — no multi-digit
      hand multiplication, no complex crypto; a hit must be visible without a
      computer and plausible against Quechua grammar, head-final/agglutinative):
        1. decimal concatenation of neighbor values in cord order
        2. sum of neighbor values
        3. alternating sum (v1 - v2 + v3 - v4)
      (e) SUSTAINED only if >=1 candidate shows codebook-like restriction or
      digit structure clearly beyond null. No other functions tested.

Null: per token, 15 random cords from the SAME khipu and SAME level, excluding
all marked-sign cords (any S/U-twist E knot). 10x+ token count guaranteed.
"""
import sqlite3, statistics, json, os, sys, random, math
from collections import Counter, defaultdict

DB = os.path.expanduser('~/workspace/quipu-analysis/okr-khipu.db')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from decoder import decode_cord

OUT = '/tmp/abes_neighborhood_results.json'
SEED = 20261016
random.seed(SEED)

FUNERARY_22 = [1000000,1000001,1000002,1000003,1000004,1000005,1000006,1000007,
               1000008,1000009,1000010,1000011,1000012,1000018,1000019,1000020,
               1000021,1000022,1000023,1000024,1000025,1000045]
MIS18 = [1000001,1000002,1000003,1000005,1000006,1000007,1000008,1000009,
         1000010,1000011,1000012,1000018,1000021,1000023,1000024,1000045,
         1000235,1000648]
CORPUS = sorted(set(FUNERARY_22) | set(MIS18))
assert len(CORPUS) == 24

con = sqlite3.connect(DB)
con.row_factory = sqlite3.Row
c = con.cursor()

def norm_color(x):
    return x.strip() if x and x.strip() else 'BLANK'

SIGN_COLORS = ('AB', 'W', 'B')

def canonical_color(cord_id):
    """One color per cord. ascher_cord_color has duplicate/conflicting rows per
    cord (multiple transcriptions); rule: most frequent COLOR_CD_1, tiebreak
    prefers the sign-relevant set {AB,W,B} (matches §B3's filter), then max color_id."""
    rows = c.execute("""SELECT color_id, COLOR_CD_1 FROM ascher_cord_color
                        WHERE CORD_ID=?""", (cord_id,)).fetchall()
    if not rows:
        return 'BLANK'
    cnt = Counter(norm_color(r[1]) for r in rows)
    best = max(cnt.values())
    cands = [col for col, n in cnt.items() if n == best]
    if len(cands) == 1:
        return cands[0]
    sig = [col for col in cands if col in SIGN_COLORS]
    if sig:
        cands = sig
    if len(cands) == 1:
        return cands[0]
    maxid = max(r[0] for r in rows if norm_color(r[1]) in cands)
    return norm_color(next(r[1] for r in rows if r[0] == maxid))

def load_sequences():
    """Per (khipu, level): cords ordered by (CORD_ORDINAL, CORD_ID), one entry
    per cord (color deduped via canonical_color)."""
    seqs = {}
    for kid in CORPUS:
        rows = c.execute("""
            SELECT DISTINCT c.CORD_ID, c.CORD_LEVEL, c.CORD_ORDINAL
            FROM cord c WHERE c.KHIPU_ID = ?
        """, (kid,)).fetchall()
        by_level = defaultdict(list)
        for r in rows:
            cid = r['CORD_ID']
            by_level[r['CORD_LEVEL']].append({
                'cord_id': cid, 'ordinal': r['CORD_ORDINAL'],
                'color1': canonical_color(cid),
                'level': r['CORD_LEVEL'], 'khipu': kid})
        for lvl, items in by_level.items():
            items.sort(key=lambda x: ((x['ordinal'] if x['ordinal'] is not None else 1e9), x['cord_id']))
            seqs[(kid, lvl)] = items
    return seqs

def e_knot_dirs(cord_id):
    rows = c.execute("SELECT DISTINCT DIRECTION FROM knot WHERE CORD_ID=? AND TYPE_CODE='E'",
                     (cord_id,)).fetchall()
    return {r[0] for r in rows if r[0]}

def knot_types(cord_id):
    rows = c.execute("SELECT DISTINCT TYPE_CODE FROM knot WHERE CORD_ID=?", (cord_id,)).fetchall()
    return {r[0] for r in rows if r[0]}

print('loading sequences...', flush=True)
SEQS = load_sequences()

def color_set(cord_id):
    rows = c.execute("SELECT DISTINCT COLOR_CD_1 FROM ascher_cord_color WHERE CORD_ID=?",
                     (cord_id,)).fetchall()
    s = {norm_color(r[0]) for r in rows}
    return s or {'BLANK'}

# ---- token identification (any-match on color rows = §B3's rule exactly) ----
abes_tokens, wes_tokens, marked = [], [], set()
for (kid, lvl), items in SEQS.items():
    for it in items:
        dirs = e_knot_dirs(it['cord_id'])
        if dirs & {'S', 'U'}:
            marked.add(it['cord_id'])
        cset = color_set(it['cord_id'])
        if cset & {'AB'} and 'S' in dirs:
            abes_tokens.append(it)
        if cset & {'W'} and 'S' in dirs:
            wes_tokens.append(it)
print(f"AB:Es tokens={len(abes_tokens)}  W:Es tokens={len(wes_tokens)}  marked cords={len(marked)}", flush=True)

# ---- decode cache ----
_decode_cache = {}
def decoded(cord_id):
    if cord_id not in _decode_cache:
        d = decode_cord(con, cord_id)
        _decode_cache[cord_id] = d['value']  # None if undecodable
    return _decode_cache[cord_id]

_ktype_cache = {}
def ktypes(cord_id):
    if cord_id not in _ktype_cache:
        _ktype_cache[cord_id] = knot_types(cord_id)
    return _ktype_cache[cord_id]

def neighborhood(item):
    """±2 neighbors by (ordinal, cord_id) within same (khipu, level). Returns
    (before2, before1, after1, after2) in cord order; None for missing slots."""
    seq = SEQS[(item['khipu'], item['level'])]
    idx = next(i for i, x in enumerate(seq) if x['cord_id'] == item['cord_id'])
    out = []
    for j in (idx-2, idx-1, idx+1, idx+2):
        out.append(seq[j] if 0 <= j < len(seq) else None)
    return tuple(out)  # (b2, b1, a1, a2)

def features(item):
    nb = neighborhood(item)
    present = [x for x in nb if x]
    vals = [decoded(x['cord_id']) for x in present]
    vvals = [v for v in vals if v is not None]
    colors = [x['color1'] for x in present]
    myc = item['color1']
    kts = [ktypes(x['cord_id']) for x in present]
    return {
        'n_present': len(present),
        'vals': vals,                       # aligned with present, None if undecodable
        'vvals': vvals,
        'sum': sum(vvals) if vvals else None,
        'maxv': max(vvals) if vvals else None,
        'any_zero': any(v == 0 for v in vvals),
        'colors': colors,
        'color_transition': any(col != myc for col in colors) or len(set(colors)) > 1,
        'n_colors': len(set(colors)),
        'has_S': any('S' in t for t in kts),
        'has_L': any(bool({'L', 'SP', 'LL', 'BL'} & t) for t in kts),
        'has_E': any('E' in t for t in kts),
        'complete4': len(present) == 4 and len(vvals) == 4,
    }

def sample_nulls(tokens, per=15):
    nulls = []
    for t in tokens:
        pool = [x for x in SEQS[(t['khipu'], t['level'])] if x['cord_id'] not in marked]
        pool = [x for x in pool if x['cord_id'] != t['cord_id']]
        if not pool:
            continue
        for _ in range(per):
            nulls.append(random.choice(pool))
    return nulls

# ---- effect-size helpers ----
def cohens_h(p1, p2):
    import math
    p1 = min(max(p1, 1e-9), 1-1e-9); p2 = min(max(p2, 1e-9), 1-1e-9)
    return 2*math.asin(math.sqrt(p1)) - 2*math.asin(math.sqrt(p2))

def cohens_d(xs, ys):
    mx, my = statistics.mean(xs), statistics.mean(ys)
    sx = statistics.pstdev(xs) if len(xs) > 1 else 0
    sy = statistics.pstdev(ys) if len(ys) > 1 else 0
    sp = math.sqrt((sx*sx + sy*sy)/2)
    return (mx-my)/sp if sp else 0.0

def z_two_prop(a, na, b, nb):
    pa, pb = a/na, b/nb
    p = (a+b)/(na+nb)
    se = math.sqrt(p*(1-p)*(1/na+1/nb))
    return (pa-pb)/se if se else 0.0

# ---- (e) candidate functions (pre-registered; no others) ----
def cand_concat(v):
    return int(''.join(str(int(x)) for x in v))

def cand_sum(v):
    return int(sum(v))

def cand_altsum(v):
    return int(v[0]-v[1]+v[2]-v[3])

CANDIDATES = {'concat': cand_concat, 'sum': cand_sum, 'altsum': cand_altsum}

def leading_digit(n):
    n = abs(int(n))
    if n == 0: return 0
    while n >= 10: n //= 10
    return n

BENFORD = {d: math.log10(1+1/d) for d in range(1, 10)}

def chi_square_uniform(counts):
    tot = sum(counts.values())
    k = len(counts)
    if tot == 0 or k < 2: return None
    exp = tot/k
    return sum((o-exp)**2/exp for o in counts.values())

def analyze(name, tokens):
    print(f'--- {name}: {len(tokens)} tokens ---', flush=True)
    tf = [features(t) for t in tokens]
    nulls = sample_nulls(tokens, per=15)
    nf = [features(n) for n in nulls]
    print(f'  nulls drawn: {len(nulls)}', flush=True)
    R = {'n_tokens': len(tokens), 'n_nulls': len(nulls)}

    # (a) value thresholds / totals
    tsum = [f['sum'] for f in tf if f['sum'] is not None]
    nsum = [f['sum'] for f in nf if f['sum'] is not None]
    R['a'] = {
        'tok_mean_sum': statistics.mean(tsum) if tsum else None,
        'null_mean_sum': statistics.mean(nsum) if nsum else None,
        'cohens_d_sum': cohens_d(tsum, nsum) if tsum and nsum else None,
        'tok_p_any_zero': sum(f['any_zero'] for f in tf)/len(tf),
        'null_p_any_zero': sum(f['any_zero'] for f in nf)/len(nf),
    }
    R['a']['h_any_zero'] = cohens_h(R['a']['tok_p_any_zero'], R['a']['null_p_any_zero'])
    R['a']['z_any_zero'] = z_two_prop(sum(f['any_zero'] for f in tf), len(tf),
                                      sum(f['any_zero'] for f in nf), len(nf))

    # (b) color transitions
    tp = sum(f['color_transition'] for f in tf)/len(tf)
    np_ = sum(f['color_transition'] for f in nf)/len(nf)
    R['b'] = {'tok_p_trans': tp, 'null_p_trans': np_,
              'h': cohens_h(tp, np_),
              'z': z_two_prop(sum(f['color_transition'] for f in tf), len(tf),
                              sum(f['color_transition'] for f in nf), len(nf))}

    # (c) knot-type contexts
    R['c'] = {}
    for key in ('has_S', 'has_L', 'has_E'):
        tp = sum(f[key] for f in tf)/len(tf)
        np_ = sum(f[key] for f in nf)/len(nf)
        R['c'][key] = {'tok': tp, 'null': np_, 'h': cohens_h(tp, np_),
                       'z': z_two_prop(sum(f[key] for f in tf), len(tf),
                                       sum(f[key] for f in nf), len(nf))}

    # (e) computed-value hypothesis — complete neighborhoods only
    tcomp = [f for f in tf if f['complete4']]
    ncomp = [f for f in nf if f['complete4']]
    R['e'] = {'n_tok_complete': len(tcomp), 'n_null_complete': len(ncomp), 'candidates': {}}
    for cname, fn in CANDIDATES.items():
        tv = [fn(f['vvals']) for f in tcomp]
        nv = [fn(f['vvals']) for f in ncomp]
        t_distinct = len(set(tv)); n_distinct = len(set(nv))
        t_ld = Counter(leading_digit(x) for x in tv)
        n_ld = Counter(leading_digit(x) for x in nv)
        # token-vs-null homogeneity chi-square on leading digits (1-9 + 0)
        cats = sorted(set(t_ld) | set(n_ld))
        tot_t, tot_n = len(tv), len(nv)
        chi_hom = None
        if tot_t and tot_n and len(cats) > 1:
            tot = tot_t + tot_n
            chi = 0.0
            for cat_ in cats:
                o_t, o_n = t_ld.get(cat_, 0), n_ld.get(cat_, 0)
                e_t = (o_t+o_n)*tot_t/tot; e_n = (o_t+o_n)*tot_n/tot
                if e_t > 0: chi += (o_t-e_t)**2/e_t
                if e_n > 0: chi += (o_n-e_n)**2/e_n
            chi_hom = chi
        def pct_range(v):
            if not v: return None
            s = sorted(v); n = len(s)
            q = lambda p: s[min(n-1, int(p*n))]
            return q(0.95)-q(0.05)
        # equal-footing vocab: exactly 1 null per token (first drawn), removing
        # window-overlap autocorrelation that inflates repetition in the 15x null set
        nv1 = [fn(f['vvals']) for f in ncomp[0::15] if f['complete4']]
        R['e']['candidates'][cname] = {
            'tok_distinct': t_distinct, 'null_distinct': n_distinct,
            'tok_vocab_ratio': t_distinct/len(tv) if tv else None,
            'null_vocab_ratio': n_distinct/len(nv) if nv else None,
            'null1_vocab_ratio': len(set(nv1))/len(nv1) if nv1 else None,
            'n_null1': len(nv1),
            'tok_range95': pct_range(tv), 'null_range95': pct_range(nv),
            'tok_top5': Counter(tv).most_common(5),
            'null_top5': Counter(nv).most_common(5),
            'tok_leading': dict(sorted(t_ld.items())),
            'null_leading': dict(sorted(n_ld.items())),
            'chi_homogeneity': chi_hom,
            'tok_chi_uniform19': chi_square_uniform({d: t_ld.get(d, 0) for d in range(1, 10)}),
            'null_chi_uniform19': chi_square_uniform({d: n_ld.get(d, 0) for d in range(1, 10)}),
        }
    return R

results = {'seed': SEED, 'corpus': CORPUS}
results['ABEs'] = analyze('AB:Es', abes_tokens)
results['WEs'] = analyze('W:Es', wes_tokens)

with open(OUT, 'w') as f:
    json.dump(results, f, indent=1, default=str)
print(f'wrote {OUT}', flush=True)

# ---- human summary ----
for key, label in (('ABEs', 'AB:Es'), ('WEs', 'W:Es')):
    R = results[key]
    print(f"\n===== {label} (n={R['n_tokens']}, null n={R['n_nulls']}) =====")
    a = R['a']
    print(f"(a) neighbor-sum: tok mean={a['tok_mean_sum']:.1f} null mean={a['null_mean_sum']:.1f} d={a['cohens_d_sum']:.2f}")
    print(f"    P(any neighbor=0): tok={a['tok_p_any_zero']:.3f} null={a['null_p_any_zero']:.3f} h={a['h_any_zero']:.2f} z={a['z_any_zero']:.2f}")
    b = R['b']
    print(f"(b) P(color transition in ±2): tok={b['tok_p_trans']:.3f} null={b['null_p_trans']:.3f} h={b['h']:.2f} z={b['z']:.2f}")
    for kk, v in R['c'].items():
        print(f"(c) P(neighbor {kk}): tok={v['tok']:.3f} null={v['null']:.3f} h={v['h']:.2f} z={v['z']:.2f}")
    e = R['e']
    print(f"(e) complete neighborhoods: tok={e['n_tok_complete']} null={e['n_null_complete']}")
    for cn, cv in e['candidates'].items():
        print(f"    [{cn}] vocab tok={cv['tok_distinct']}/{e['n_tok_complete']} "
              f"({cv['tok_vocab_ratio']:.2f}) null={cv['null_distinct']}/{e['n_null_complete']} "
              f"({cv['null_vocab_ratio']:.2f}) range95 tok={cv['tok_range95']} null={cv['null_range95']} "
              f"chi_hom={cv['chi_homogeneity']:.1f}" if cv['chi_homogeneity'] else f"    [{cn}] n/a")
        print(f"         top5 tok: {cv['tok_top5']}")
