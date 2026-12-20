"""Structural profiler for the 66 KFG khipu. Run fresh in-session.
Type-aware decode: L/SP/LL/BL turns = units, S counts = tens, E/EE = 1.
Hierarchy from CORD_LEVEL, order from CORD_ORDINAL (never PENDANT_FROM)."""
import sqlite3, statistics, math, json
from collections import Counter

DB = '/home/hatch/workspace/quipu-analysis/kfg-khipu.db'
conn = sqlite3.connect(DB); conn.row_factory = sqlite3.Row
c = conn.cursor()

def type_aware(kid, cid):
    """Sum over knots: L-turns units, S-counts tens, E/EE=1. Also returns anomaly flags."""
    c.execute("SELECT TYPE_CODE, NUM_TURNS, POSITION FROM knot WHERE KHIPU_ID=? AND CORD_ID=? ORDER BY CAST(POSITION AS REAL)", (kid, cid))
    knots = [(r['TYPE_CODE'], int(r['NUM_TURNS']) if r['NUM_TURNS'] not in (None,'') else 0, float(r['POSITION']) if r['POSITION'] not in (None,'') else 0.0) for r in c.fetchall()]
    v = 0; flags = set()
    if knots:
        # units cluster = nearest free end = max position
        upos = max(p for _,_,p in knots)
        units = [k for k in knots if k[2] == upos]
        higher = [k for k in knots if k[2] != upos]
        for tc, nt, p in units:
            if tc == 'S': flags.add('S_in_units')
        nL_units = sum(1 for tc,nt,p in units if tc in ('L','SP','LL','BL'))
        if nL_units > 1: flags.add('multi_L_units')
        for tc, nt, p in knots:
            if tc in ('L','SP','LL','BL'):
                if nt > 9: flags.add('L_turns_gt9')
                v += nt
                if p != upos: flags.add('L_above_units')
            elif tc in ('E','EE'):
                v += 1
                if p != upos: flags.add('E_above_units')
            elif tc == 'S':
                v += 10*nt
                if nt > 9: flags.add('S_count_gt9')
    return v, flags, len(knots)

def best_samecolor_run(colors):
    """Best fixed-size same-color run detection (mirrors cluster_step1_features)."""
    n = len(colors); best = (0, 0.0)
    for gs in range(2, 9):
        if n < gs: continue
        hits = sum(1 for i in range(0, n-gs+1, gs) if len(set(colors[i:i+gs])) == 1)
        blocks = n // gs
        cons = hits / blocks if blocks else 0
        if cons > best[1]: best = (gs, cons)
    return best

def position_consistency(colors, N):
    """Chunk into N-blocks from start; fraction of cords matching modal color at their block position."""
    n = len(colors); tot = hit = 0
    for p in range(N):
        col = [colors[i] for i in range(p, n, N)]
        if not col: continue
        mode, cnt = Counter(col).most_common(1)[0]
        hit += cnt; tot += len(col)
    return hit/tot if tot else 0

def lag1_autocorr(vals):
    n = len(vals)
    if n < 4: return None
    m = statistics.mean(vals)
    num = sum((vals[i]-m)*(vals[i+1]-m) for i in range(n-1))
    den = sum((x-m)**2 for x in vals)
    return num/den if den else 0.0

def delimiter_score(colors):
    """Is there a color that appears as single-cord runs separating multi-cord runs of other colors?
    Returns (delim_color, coverage) where coverage = fraction of sequence in entry-runs."""
    runs = []
    for col in colors:
        if runs and runs[-1][0] == col: runs[-1][1] += 1
        else: runs.append([col, 1])
    best = (None, 0.0)
    for dcol in set(colors):
        d_runs = [r for r in runs if r[0] == dcol]
        e_runs = [r for r in runs if r[0] != dcol]
        if not d_runs or not e_runs: continue
        if max(r[1] for r in d_runs) > 1: continue  # delimiter must be single-cord runs
        entry_cov = sum(r[1] for r in e_runs) / len(colors)
        avg_entry = statistics.mean(r[1] for r in e_runs)
        if 2 <= avg_entry <= 12:
            score = entry_cov * (len(d_runs) / max(1, len(runs)))
            if score > best[1]: best = (dcol, round(score, 3))
    return best

profiles = {}
c.execute("SELECT KHIPU_ID, KH_NUM FROM khipu_main ORDER BY KHIPU_ID")
khipu_ids = [(r['KHIPU_ID'], r['KH_NUM']) for r in c.fetchall()]

for kid, khnum in khipu_ids:
    c.execute("SELECT CORD_ID, CORD_LEVEL, CORD_ORDINAL, KNOT_VALUE FROM cord WHERE KHIPU_ID=? ORDER BY CORD_ORDINAL", (kid,))
    cords = [dict(r) for r in c.fetchall()]
    n = len(cords)
    levels = Counter(r['CORD_LEVEL'] for r in cords)
    maxlvl = max(levels) if levels else 0
    l1 = [r for r in cords if r['CORD_LEVEL'] == 1]
    sub_rate = (n - len(l1)) / n if n else 0
    # colors
    c.execute("SELECT cc.CORD_ID, cc.COLOR_CD_1 FROM cord_color cc JOIN cord co ON cc.CORD_ID=co.CORD_ID WHERE co.KHIPU_ID=?", (kid,))
    colmap = {r['CORD_ID']: r['COLOR_CD_1'] for r in c.fetchall()}
    l1colors = [colmap.get(r['CORD_ID'], '?') for r in l1]
    ncolors = len(set(l1colors))
    dom = Counter(l1colors).most_common(3)
    # values: type-aware per cord
    ta_vals, pos_vals, nknot_cords = [], [], 0
    anom = Counter(); div = 0
    for r in cords:
        v, flags, nkn = type_aware(kid, r['CORD_ID'])
        ta_vals.append(v)
        pv = r['KNOT_VALUE']
        pos_vals.append(int(pv) if pv not in (None,'') else 0)
        if nkn: nknot_cords += 1
        for f in flags: anom[f] += 1
        if nkn and v != pos_vals[-1]: div += 1
    nz = [v for v in ta_vals if v != 0]
    zero_rate = 1 - len(nz)/n if n else 1
    med_nz = statistics.median(nz) if nz else 0
    maxv = max(ta_vals) if ta_vals else 0
    div10 = sum(1 for v in nz if v % 10 == 0) / len(nz) if nz else 0
    lt20 = sum(1 for v in nz if v < 20) / len(nz) if nz else 0
    # positional for comparison
    nzp = [v for v in pos_vals if v != 0]
    # twist
    c.execute("SELECT TWIST, COUNT(*) FROM cord WHERE KHIPU_ID=? GROUP BY TWIST", (kid,))
    twist = {r['TWIST']: r[1] for r in c.fetchall()}
    # composite check: first vs second half color distribution + value median
    half = len(l1)//2
    comp = {}
    if half >= 5:
        c1 = Counter(l1colors[:half]); c2 = Counter(l1colors[half:])
        allc = set(c1) | set(c2)
        chi = sum((c1.get(k,0)/half - c2.get(k,0)/(len(l1)-half))**2 for k in allc)
        m1 = statistics.median([ta_vals[i] for i in range(half)]) if half else 0
        m2 = statistics.median([ta_vals[i] for i in range(half, len(l1))]) if len(l1)-half else 0
        comp = {'color_chi2': round(chi,3), 'med_first': m1, 'med_second': m2}
    # journal metrics on L1
    l1ta = [ta_vals[cords.index(r)] for r in l1] if l1 else []
    dcol, dscore = delimiter_score(l1colors)
    profiles[kid] = {
        'kh': khnum, 'n': n, 'maxlvl': maxlvl, 'levels': dict(levels),
        'nL1': len(l1), 'sub_rate': round(sub_rate,3),
        'ncolors': ncolors, 'dom_colors': dom,
        'run_gs': best_samecolor_run(l1colors)[0], 'run_cons': round(best_samecolor_run(l1colors)[1],3),
        'pos2': round(position_consistency(l1colors,2),3), 'pos3': round(position_consistency(l1colors,3),3), 'pos4': round(position_consistency(l1colors,4),3),
        'nknot': nknot_cords, 'zero_rate': round(zero_rate,3),
        'med_nz': med_nz, 'maxv': maxv, 'div10': round(div10,3), 'lt20': round(lt20,3),
        'pos_med_nz': statistics.median(nzp) if nzp else 0, 'pos_max': max(pos_vals) if pos_vals else 0,
        'decode_div': round(div/max(1,nknot_cords),3),
        'anom': dict(anom), 'twist': twist,
        'delim': dcol, 'delim_score': dscore,
        'lag1': round(lag1_autocorr(l1ta),3) if lag1_autocorr(l1ta) is not None else None,
        'composite': comp,
        'l1colors': l1colors, 'l1ta': l1ta,
    }

with open('/home/hatch/workspace/quipu-analysis/survey-scratch/kfg_profiles.json','w') as f:
    json.dump(profiles, f, default=str)
print("profiled", len(profiles))
# quick sanity: decode divergence overall
tot = sum(p['decode_div']*p['nknot'] for p in profiles.values())
nkn = sum(p['nknot'] for p in profiles.values())
print("overall decode-divergence (knotted cords):", round(tot/nkn,4) if nkn else 0)
