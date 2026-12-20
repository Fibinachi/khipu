"""Round 3: 1000096 sections; 1000608 groups+fail reasons; 1000344 groups; 1000144 template; U-twist corpus check."""
import sqlite3, json, collections, re, statistics
DB = '../okr-khipu.db'
conn = sqlite3.connect(DB); c = conn.cursor()
def q(sql,*a):
    c.execute(sql,a); return c.fetchall()
R = {}

# ---- 1000096: extract marker positions from cord notes
notes = q("SELECT CORD_ORDINAL, CORD_NOTES FROM cord WHERE KHIPU_ID=1000096 AND CORD_NOTES LIKE '%Marker%' OR (KHIPU_ID=1000096 AND CORD_NOTES LIKE '%between pendant%')")
pat = re.compile(r'(?:Marker\s+)?M(\d+).*?pendants?\s+(\d+)\s+and\s+(\d+)', re.I)
markers = []
for o, n in notes:
    m = pat.search(n)
    if m:
        markers.append((int(m.group(1)), int(m.group(3))))
markers = sorted(set(markers))
R['1000096_markers'] = markers
# distinct L1 parents of L2
R['1000096_L2parents'] = q("SELECT COUNT(DISTINCT PENDANT_FROM) FROM cord WHERE KHIPU_ID=1000096 AND CORD_LEVEL=2")[0][0]
# per-marker-section: count of L1 pendants + colors of first few
secs = [0] + [m[1] for m in markers] + [1650]
R['1000096_sections'] = [[secs[i], secs[i+1]] for i in range(len(secs)-1)]

# ---- 1000608: color grouping runs; decode failures; W vs AB values
import sys; sys.path.insert(0,'../structural-spec'); from decoder import decode_cord
seq = q("""SELECT cd.CORD_ORDINAL, co.COLOR_CD_1, cd.CORD_ID FROM cord cd
  JOIN ascher_cord_color co ON co.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000608 AND cd.CORD_LEVEL=1 ORDER BY cd.CORD_ORDINAL""")
R['1000608_seq'] = [s[1] for s in seq]
valsW, valsAB = [], []
fails = collections.Counter()
for o, col, cid in seq:
    d = decode_cord(conn, cid)
    v = d['value']
    if isinstance(v,(int,float)):
        (valsW if col=='W' else valsAB).append(v)
    else:
        fails[d['notes'][:80]] += 1
R['1000608_W_vals'] = sorted(valsW)
R['1000608_AB_vals'] = sorted(valsAB)
R['1000608_fail_notes'] = dict(fails)
# L2 parents and colors
R['1000608_L2'] = q("""SELECT cd.CORD_ORDINAL, co.COLOR_CD_1, par.CORD_ORDINAL, co2.COLOR_CD_1
  FROM cord cd JOIN cord par ON cd.PENDANT_FROM=par.CORD_ID
  LEFT JOIN ascher_cord_color co ON co.CORD_ID=cd.CORD_ID
  LEFT JOIN ascher_cord_color co2 ON co2.CORD_ID=par.CORD_ID
  WHERE cd.KHIPU_ID=1000608 AND cd.CORD_LEVEL=2""")

# ---- 1000344: ATTACH_POS-based groups + color pattern per group
att = q("""SELECT cd.CORD_ORDINAL, cd.ATTACH_POS, co.COLOR_CD_1 FROM cord cd
  LEFT JOIN ascher_cord_color co ON co.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000344 AND cd.CORD_LEVEL=1 ORDER BY cd.CORD_ORDINAL""")
R['1000344_attach_sample'] = [(o, p) for o, p, col in att[:40]]
# gaps in attach pos
gaps = []
prev = None
for o, p, col in att:
    if p is not None and prev is not None and p - prev > 2.0:
        gaps.append((o, round(p-prev,2)))
    if p is not None: prev = p
R['1000344_gaps'] = gaps[:40]
R['1000344_ngaps'] = len(gaps)
# color pattern: group by runs of same-attachment neighborhood? use marker notes
R['1000344_notes'] = q("SELECT NOTES FROM khipu_main WHERE KHIPU_ID=1000344")[0][0]

# ---- 1000144: group structure — check fixed slot pattern in parts 2&3
R['1000144_l1'] = q("""SELECT cd.CORD_ORDINAL, co.COLOR_CD_1 FROM cord cd
  JOIN ascher_cord_color co ON co.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000144 AND cd.CORD_LEVEL=1 ORDER BY cd.CORD_ORDINAL""")
R['1000144_notes_full'] = q("SELECT NOTES FROM khipu_main WHERE KHIPU_ID=1000144")[0][0]
R['1000144_L2'] = q("""SELECT COUNT(DISTINCT PENDANT_FROM) FROM cord WHERE KHIPU_ID=1000144 AND CORD_LEVEL=2""")[0][0]

# ---- U-twist corpus check
R['U_twist_khipu'] = q("""SELECT KHIPU_ID, COUNT(*) FROM cord WHERE TWIST='U'
  GROUP BY KHIPU_ID HAVING COUNT(*) = (SELECT COUNT(*) FROM cord c2 WHERE c2.KHIPU_ID=cord.KHIPU_ID)""")
R['U_knotdir_khipu'] = q("""SELECT cd.KHIPU_ID, COUNT(*) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID
  WHERE k.DIRECTION='U' GROUP BY cd.KHIPU_ID""")
R['U_twist_corr'] = q("""SELECT cd.TWIST, k.DIRECTION, COUNT(*) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID
  GROUP BY 1,2 ORDER BY 3 DESC""")
# how many khipu are all-U knot direction (>95%)?
R['allU_knotdir'] = q("""SELECT KHIPU_ID FROM (
  SELECT cd.KHIPU_ID AS KHIPU_ID, AVG(CASE WHEN k.DIRECTION='U' THEN 1.0 ELSE 0.0 END) AS ufrac
  FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID GROUP BY cd.KHIPU_ID)
  WHERE ufrac > 0.95""")

with open('followup3.json','w') as f: json.dump(R,f,indent=1,default=str)
for k in ['1000096_markers','1000096_L2parents','1000096_sections','1000608_L2','1000608_fail_notes',
          '1000344_ngaps','1000344_notes','1000144_L2','U_twist_corr']:
    v = R[k]
    print(k, '=', json.dumps(v, default=str)[:1500])
print('allU_knotdir n =', len(R['allU_knotdir']), R['allU_knotdir'][:30])
print('U_twist_khipu n =', len(R['U_twist_khipu']), [r[0] for r in R['U_twist_khipu']])
