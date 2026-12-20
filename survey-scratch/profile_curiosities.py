"""Structural profiler for cabinet-of-curiosities specimens. Fresh profile from okr-khipu.db."""
import sqlite3, sys, json, statistics
sys.path.insert(0, '../structural-spec')
from decoder import decode_cord

DB = '../okr-khipu.db'
SPECIMENS = [1000514, 1000522, 1000096, 1000608, 1000344, 1000144,
             1000310, 1000486, 1000489, 1000491, 1000651,
             1000029, 1000034, 1000345, 1000361, 1000368]

# prior clusters
clusters = {}
with open('../structural-spec/khipu-clusters-2026-10-11.csv') as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        parts = line.split(',')
        if parts[0] == 'KHIPU_ID':
            continue
        clusters[int(parts[0])] = (parts[1], parts[2])

def profile(conn, khipu_id):
    c = conn.cursor()
    out = {'khipu_id': khipu_id}
    c.execute("SELECT PROVENANCE, MUSEUM_NAME, MUSEUM_NUM, REGION, NICKNAME, CONDITIONOFKHIPU, COMPLETE, ORIG_INV_NUM, NOTES FROM khipu_main WHERE KHIPU_ID=?", (khipu_id,))
    row = c.fetchone()
    out['meta'] = {'provenance': row[0], 'museum': row[1], 'museum_num': row[2],
                   'region': row[3], 'nickname': row[4], 'condition': row[5],
                   'complete': row[6], 'orig_inv_num': row[7], 'notes': (row[8] or '')[:600]}
    out['prior_cluster'] = clusters.get(khipu_id)

    c.execute("""SELECT CORD_LEVEL, COUNT(*) FROM cord WHERE KHIPU_ID=? GROUP BY 1 ORDER BY 1""", (khipu_id,))
    out['cords_by_level'] = dict(c.fetchall())
    out['n_cords'] = sum(out['cords_by_level'].values())
    out['max_level'] = max(out['cords_by_level'].keys()) if out['cords_by_level'] else None

    c.execute("""SELECT cd.CORD_LEVEL, COUNT(*), COUNT(DISTINCT co.CORD_ID)
                 FROM cord cd LEFT JOIN cord co ON co.PENDANT_FROM = cd.CORD_ID
                 WHERE cd.KHIPU_ID=? AND co.CORD_ID IS NOT NULL GROUP BY 1""", (khipu_id,))
    out['parents_by_level'] = {r[0]: r[1] for r in c.fetchall()}

    # palette: COLOR_CD_1 (+ compound flag)
    c.execute("""SELECT COLOR_CD_1, COUNT(*) FROM ascher_cord_color
                 WHERE KHIPU_ID=? GROUP BY 1 ORDER BY 2 DESC""", (khipu_id,))
    out['palette'] = { (r[0] or '(null)'): r[1] for r in c.fetchall() }
    c.execute("""SELECT COUNT(*) FROM ascher_cord_color WHERE KHIPU_ID=? AND (COLOR_CD_2 IS NOT NULL AND COLOR_CD_2 != '')""", (khipu_id,))
    out['compound_cords'] = c.fetchone()[0]

    # knot types overall
    c.execute("""SELECT k.TYPE_CODE, COUNT(*) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID
                 WHERE cd.KHIPU_ID=? GROUP BY 1 ORDER BY 2 DESC""", (khipu_id,))
    out['knot_types'] = { (r[0] or '(blank)'): r[1] for r in c.fetchall() }

    # knot axis orientation (relevant for 1000522 family)
    c.execute("""SELECT k.AXIS_ORIENTATION, COUNT(*) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID
                 WHERE cd.KHIPU_ID=? AND k.AXIS_ORIENTATION IS NOT NULL GROUP BY 1 ORDER BY 2 DESC""", (khipu_id,))
    out['knot_axis'] = { (r[0] or '(null)'): r[1] for r in c.fetchall() }
    c.execute("""SELECT k.DIRECTION, COUNT(*) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID
                 WHERE cd.KHIPU_ID=? AND k.DIRECTION IS NOT NULL GROUP BY 1 ORDER BY 2 DESC""", (khipu_id,))
    out['knot_direction'] = { (r[0] or '(null)'): r[1] for r in c.fetchall() }

    # cord twist profile
    c.execute("""SELECT TWIST, COUNT(*) FROM cord WHERE KHIPU_ID=? GROUP BY 1 ORDER BY 2 DESC""", (khipu_id,))
    out['twist'] = { (r[0] or '(null)'): r[1] for r in c.fetchall() }

    # primary cord
    c.execute("""SELECT PCORD_LENGTH, FIBER, TERMINATION, BEGINNING FROM primary_cord WHERE KHIPU_ID=?""", (khipu_id,))
    r = c.fetchone()
    out['primary'] = {'length': r[0], 'fiber': r[1], 'termination': r[2], 'beginning': r[3]} if r else None
    c.execute("""SELECT COLOR_CD_1 FROM ascher_cord_color WHERE KHIPU_ID=? AND PCORD_FLAG=1""", (khipu_id,))
    r = c.fetchone()
    out['primary_color'] = r[0] if r else None

    # decode each cord
    c.execute("SELECT CORD_ID, CORD_LEVEL, CORD_ORDINAL FROM cord WHERE KHIPU_ID=? ORDER BY CORD_ORDINAL", (khipu_id,))
    cords = c.fetchall()
    vals, confs = [], []
    for cord_id, lvl, ord_ in cords:
        d = decode_cord(conn, cord_id)
        vals.append(d['value'])
        confs.append(d['confidence'])
    nums = [v for v in vals if isinstance(v, (int, float))]
    out['n_cords_decoded'] = len(nums)
    out['n_decode_fail'] = len(vals) - len(nums)
    if nums:
        out['val_min'] = min(nums); out['val_max'] = max(nums)
        out['val_median'] = statistics.median(nums)
        out['zero_pct'] = round(100*sum(1 for v in nums if v == 0)/len(nums), 1)
        out['pct_div10'] = round(100*sum(1 for v in nums if v and v % 10 == 0)/max(1,sum(1 for v in nums if v)), 1)
    out['conf_high'] = confs.count('high'); out['conf_med'] = confs.count('medium'); out['conf_low'] = confs.count('low')

    # color grouping: L1 cord color sequence -> detect fixed group sizes
    c.execute("""SELECT cd.CORD_ORDINAL, co.COLOR_CD_1 FROM cord cd
                 JOIN ascher_cord_color co ON co.CORD_ID=cd.CORD_ID
                 WHERE cd.KHIPU_ID=? AND cd.CORD_LEVEL=1 ORDER BY cd.CORD_ORDINAL""", (khipu_id,))
    seq = [(r[0], r[1]) for r in c.fetchall()]
    out['l1_n'] = len(seq)
    out['l1_color_seq_head'] = [col for _, col in seq[:60]]
    return out

conn = sqlite3.connect(DB)
profiles = {}
for kid in SPECIMENS:
    try:
        profiles[kid] = profile(conn, kid)
    except Exception as e:
        profiles[kid] = {'error': str(e)}

with open('profiles.json', 'w') as f:
    json.dump(profiles, f, indent=1, default=str)
for kid, p in profiles.items():
    print('='*100)
    print(json.dumps(p, indent=1, default=str)[:6000])
