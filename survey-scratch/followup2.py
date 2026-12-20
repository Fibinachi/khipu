"""Round 2: segmentation & schema checks."""
import sqlite3, json, collections, statistics
DB = '../okr-khipu.db'
conn = sqlite3.connect(DB); c = conn.cursor()
def q(sql,*a):
    c.execute(sql,a); return c.fetchall()
R = {}

# ---- 3. 1000096: segment by schema. L1 color + attach pos + subsidiary density along primary
R['1000096_l1'] = q("""SELECT cd.CORD_ORDINAL, co.COLOR_CD_1, cd.ATTACH_POS,
  (SELECT COUNT(*) FROM cord s WHERE s.PENDANT_FROM=cd.CORD_ID) AS nsub
  FROM cord cd JOIN ascher_cord_color co ON co.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000096 AND cd.CORD_LEVEL=1 ORDER BY cd.CORD_ORDINAL""")
# knots on L1: which L1 cords carry LL?
R['1000096_LL'] = q("""SELECT cd.CORD_ORDINAL, k.TYPE_CODE, k.NUM_TURNS, k.DIRECTION FROM knot k
  JOIN cord cd ON k.CORD_ID=cd.CORD_ID WHERE cd.KHIPU_ID=1000096 AND k.TYPE_CODE='LL'""")
# markers on primary cord: CORD_NOTES mentioning marker; also long gaps in ATTACH_POS
R['1000096_notes'] = q("SELECT NOTES FROM khipu_main WHERE KHIPU_ID=1000096")
R['1000096_cordnotes'] = q("""SELECT CORD_ORDINAL, CORD_LEVEL, CORD_NOTES FROM cord
  WHERE KHIPU_ID=1000096 AND CORD_NOTES IS NOT NULL AND CORD_NOTES != '' LIMIT 15""")
# distinct full-color compounds: count compound combos
R['1000096_color_combos'] = q("""SELECT COLOR_CD_1 || COALESCE('/'||COLOR_CD_2,'') || COALESCE('/'||COLOR_CD_3,''),
  COUNT(*) FROM ascher_cord_color WHERE KHIPU_ID=1000096 GROUP BY 1 ORDER BY 2 DESC""")
# L2 parents' color; L3 structure
R['1000096_L2'] = q("""SELECT cd.CORD_ORDINAL, co.COLOR_CD_1, par.CORD_ORDINAL, co2.COLOR_CD_1
  FROM cord cd JOIN cord par ON cd.PENDANT_FROM=par.CORD_ID
  LEFT JOIN ascher_cord_color co ON co.CORD_ID=cd.CORD_ID
  LEFT JOIN ascher_cord_color co2 ON co2.CORD_ID=par.CORD_ID
  WHERE cd.KHIPU_ID=1000096 AND cd.CORD_LEVEL=2 ORDER BY cd.CORD_ORDINAL LIMIT 40""")
# value distribution for L1 vs L2
import sys; sys.path.insert(0,'../structural-spec'); from decoder import decode_cord
valsL1=[]; valsL2=[]
for (cid,lvl) in q("SELECT CORD_ID, CORD_LEVEL FROM cord WHERE KHIPU_ID=1000096"):
    d=decode_cord(conn,cid); v=d['value']
    if isinstance(v,(int,float)):
        (valsL1 if lvl==1 else valsL2 if lvl==2 else None) if False else None
        if lvl==1: valsL1.append(v)
        elif lvl==2: valsL2.append(v)
R['1000096_L1_nz']=[v for v in valsL1 if v][:20]
R['1000096_L1_nzcount']=sum(1 for v in valsL1 if v)
R['1000096_L2_nz']=[v for v in valsL2 if v][:20]
R['1000096_L2_nzcount']=sum(1 for v in valsL2 if v)
R['1000096_L1_hist']=collections.Counter(v for v in valsL1 if v).most_common(15)

with open('followup2.json','w') as f: json.dump(R,f,indent=1,default=str)
print(json.dumps({k:(v if not isinstance(v,list) or len(v)<60 else f'list len={len(v)} head={v[:8]}') for k,v in R.items()}, indent=1, default=str)[:6000])
