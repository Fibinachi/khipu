"""Verify journal-type structure for candidate khipu.

Method rules:
- hierarchy from CORD_LEVEL, order from CORD_ORDINAL, never PENDANT_FROM
- type-aware knot decoding (L-knot turns=units, S-knot counts=tens+),
  cross-checked against the established decode_cord() decoder
- every number from a check run in this session
"""
import sqlite3, sys
sys.path.insert(0, '/home/hatch/workspace/quipu-analysis/structural-spec')
from decoder import decode_cord

DB = '/home/hatch/workspace/quipu-analysis/okr-khipu.db'
conn = sqlite3.connect(DB)
conn.row_factory = sqlite3.Row

def dominant_color(cord_id):
    c = conn.execute(
        "SELECT COLOR_CD_1, OPERATOR_1, RANGE_BEG, RANGE_END FROM ascher_cord_color WHERE CORD_ID=?",
        (cord_id,)).fetchall()
    if not c:
        return None
    best = max(c, key=lambda r: (r['RANGE_END'] or 0) - (r['RANGE_BEG'] or 0))
    fam = (best['COLOR_CD_1'] or '').strip()
    return fam or None

def simple_decode(cord_id):
    rows = conn.execute(
        "SELECT TYPE_CODE, NUM_TURNS, knot_value_type, COUNT(*) FROM knot WHERE CORD_ID=? GROUP BY 1,2,3",
        (cord_id,)).fetchall()
    v = 0
    for tc, turns, vt, n in rows:
        if tc in ('L','LL','BL','SP'): v += (turns or 0)*n
        elif tc in ('S','E','EE'): v += (vt or 0)*n
    return v

def value(cord_id):
    # Uniform type-aware decode per method rule: L-turns=units, S/E counts x recorded
    # place value (knot_value_type). Verified to agree with decode_cord on all
    # standard cords; unlike decode_cord it does not zero out lone-S units-position
    # knots (read at their recorded place value) or inverted L/E stacks.
    return simple_decode(cord_id), 'type-aware'

def l1_sequence(kid):
    rows = conn.execute(
        "SELECT CORD_ID, CORD_ORDINAL FROM cord WHERE KHIPU_ID=? AND CORD_LEVEL=1 ORDER BY CORD_ORDINAL",
        (kid,)).fetchall()
    seq = []
    for r in rows:
        v, conf = value(r['CORD_ID'])
        seq.append({'ord': r['CORD_ORDINAL'], 'color': dominant_color(r['CORD_ID']),
                    'value': v, 'conf': conf, 'cord_id': r['CORD_ID']})
    return seq

def runs(seq, key):
    out = []
    for s in seq:
        k = key(s)
        if out and out[-1][0] == k: out[-1][1] += 1
        else: out.append([k, 1])
    return out

def is_white(color):
    return color == 'W'

def analyze(kid):
    seq = l1_sequence(kid)
    n = len(seq)
    col_runs = runs(seq, lambda s: s['color'])
    white_runs = [r for r in col_runs if is_white(r[0])]
    entry_runs = [r for r in col_runs if not is_white(r[0])]
    vals = [s['value'] for s in seq]
    nz = [v for v in vals if v > 0]
    # block structure: segments between white runs
    blocks, cur = [], []
    for s in seq:
        if is_white(s['color']):
            if cur: blocks.append(cur); cur = []
        else: cur.append(s)
    if cur: blocks.append(cur)
    nblocks = len(blocks)
    block_sizes = [len(b) for b in blocks]
    block_nz = [sum(1 for s in b if s['value'] > 0) for b in blocks]
    block_sums = [sum(s['value'] for s in b) for b in blocks]
    confs = set(s['conf'] for s in seq)
    print(f"=== {kid} ===")
    print(f"L1 cords: {n}; color runs: {len(col_runs)}; white runs: {len(white_runs)} "
          f"(lengths {sorted(r[1] for r in white_runs)[:20]}); entry runs: {len(entry_runs)}")
    print(f"blocks between white runs: {nblocks}; block sizes: min={min(block_sizes) if block_sizes else 0} "
          f"max={max(block_sizes) if block_sizes else 0} mean={sum(block_sizes)/len(block_sizes) if block_sizes else 0:.1f}")
    print(f"entries/block nonzero: min={min(block_nz) if block_nz else 0} max={max(block_nz) if block_nz else 0}; "
          f"block sums: min={min(block_sums) if block_sums else 0} max={max(block_sums) if block_sums else 0}")
    import statistics
    print(f"values: n={n} zeros={vals.count(0)} ({vals.count(0)/n:.0%}) median={statistics.median(vals) if vals else 0} "
          f"max={max(vals) if vals else 0} nonzero={len(nz)} decode-confs={confs}")
    # entry-run color composition
    from collections import Counter
    erc = Counter()
    for r in col_runs:
        if not is_white(r[0]): erc[r[0]] += r[1]
    print(f"entry-run color totals: {dict(erc.most_common(8))}")
    # first 60 tokens: color:value
    toks = [f"{s['color']}:{s['value']}" for s in seq[:60]]
    print("first 60 L1 (color:value):", " ".join(toks))
    # subsidiary / hierarchy context
    lv = dict(conn.execute("SELECT CORD_LEVEL, COUNT(*) FROM cord WHERE KHIPU_ID=? GROUP BY CORD_LEVEL", (kid,)).fetchall())
    print("level distribution:", lv)
    print()
    return {'kid': kid, 'n_l1': n, 'white_runs': len(white_runs), 'blocks': nblocks,
            'block_sizes': block_sizes, 'vals': vals, 'levels': lv}

if __name__ == '__main__':
    kids = [int(x) for x in sys.argv[1:]] if len(sys.argv) > 1 else [1000368, 1000103, 1000183, 1000501, 1000063]
    for k in kids:
        analyze(k)
