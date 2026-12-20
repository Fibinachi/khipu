"""Round 4: 1000096 per-section; 1000608 values+groups+267B; 1000344 slots; 1000144 template; U-twist batch check."""
import sqlite3, json, collections, statistics
DB = '../okr-khipu.db'
conn = sqlite3.connect(DB); c = conn.cursor()
def q(sql,*a):
    c.execute(sql,a); return c.fetchall()
R = {}

# ---- 1000096 per-section profile (sections from markers: ord boundaries 459,472,512,886)
import sys; sys.path.insert(0,'../structural-spec'); from decoder import decode_cord
bounds = [(1,459),(459,473),(473,512),(513,886),(887,1650)]
for lo, hi in bounds:
    cords = q("""SELECT cd.CORD_ID, co.COLOR_CD_1 FROM cord cd
      LEFT JOIN ascher_cord_color co ON co.CORD_ID=cd.CORD_ID
      WHERE cd.KHIPU_ID=1000096 AND cd.CORD_LEVEL=1 AND cd.CORD_ORDINAL>=? AND cd.CORD_ORDINAL<=?""", lo, hi)
    vals = []
    for cid, col in cords:
        v = decode_cord(conn, cid)['value']
        if isinstance(v,(int,float)): vals.append(v)
    nz = [v for v in vals if v]
    R[f'1000096_sec_{lo}_{hi}'] = {
        'n_cords': len(cords),
        'nz': len(nz), 'val_max': max(vals) if vals else 0,
        'val_med_nz': statistics.median(nz) if nz else 0,
        'top_colors': collections.Counter(col for _, col in cords).most_common(6),
        'n_L2parents': q("""SELECT COUNT(DISTINCT sub.PENDANT_FROM) FROM cord sub JOIN cord par ON sub.PENDANT_FROM=par.CORD_ID
          WHERE sub.KHIPU_ID=1000096 AND sub.CORD_LEVEL=2 AND par.CORD_ORDINAL>=? AND par.CORD_ORDINAL<=?""", lo, hi)[0][0],
    }
# what are the FB/KB/BS bands? first 8 non-W color rows in order
R['1000096_band_seq'] = q("""SELECT cd.CORD_ORDINAL, co.COLOR_CD_1 || COALESCE('/'||co.COLOR_CD_2,'') FROM cord cd
  JOIN ascher_cord_color co ON co.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000096 AND cd.CORD_LEVEL=1 AND co.COLOR_CD_1 != 'W'
  ORDER BY cd.CORD_ORDINAL LIMIT 60""")
# 1000368 check: is it Dauelsberg too, and AS070?
R['dauelsberg'] = q("SELECT KHIPU_ID, MUSEUM_NUM, ORIG_INV_NUM, PROVENANCE FROM khipu_main WHERE MUSEUM_NAME LIKE '%Dauelsberg%'")

# ---- 1000608: W vs AB values, run-length grouping test
seq = q("""SELECT cd.CORD_ORDINAL, co.COLOR_CD_1, cd.CORD_ID FROM cord cd
  JOIN ascher_cord_color co ON co.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000608 AND cd.CORD_LEVEL=1 ORDER BY cd.CORD_ORDINAL""")
vals = {}
for o, col, cid in seq:
    v = decode_cord(conn, cid)['value']
    vals.setdefault(col, []).append(v if isinstance(v,(int,float)) else 'F')
for col, vv in vals.items():
    nums = [x for x in vv if isinstance(x,(int,float))]
    R[f'1000608_{col}'] = {'n': len(vv), 'nfail': sum(1 for x in vv if x=='F'),
        'nums': sorted(nums)[:40], 'nnums': len(nums)}
# 2-cord group consistency: are adjacent pairs same color?
cols = [s[1] for s in seq]
pairs_same = sum(1 for i in range(0, len(cols)-1, 2) if cols[i]==cols[i+1])
R['1000608_pairsame'] = [pairs_same, len(cols)//2]
# 267B twin
R['267B'] = q("SELECT KHIPU_ID, MUSEUM_NUM, ORIG_INV_NUM, NICKNAME FROM khipu_main WHERE MUSEUM_NUM LIKE '%267B%' OR ORIG_INV_NUM LIKE '%267B%'")

# ---- 1000344: slot pattern within 15-slot groups: color per slot position 1..15 across groups
att = q("""SELECT cd.CORD_ORDINAL, co.COLOR_CD_1 FROM cord cd
  LEFT JOIN ascher_cord_color co ON co.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000344 AND cd.CORD_LEVEL=1 ORDER BY cd.CORD_ORDINAL""")
# reconstruct 15-slot groups; detect the two parts (groups 1-15 vs 16-25) via color-change double lines? use sequence
cols = [col for o, col in att]
# find repeating 15-block: compare block color strings
blocks = [tuple(cols[i*15:(i+1)*15]) for i in range(len(cols)//15)]
R['1000344_nblocks'] = len(blocks)
R['1000344_block0'] = list(blocks[0]) if blocks else []
R['1000344_block14'] = list(blocks[14]) if len(blocks)>14 else []
R['1000344_block15'] = list(blocks[15]) if len(blocks)>15 else []
R['1000344_blocklast'] = list(blocks[-1]) if blocks else []
# slot-consistency: for each slot position, how many distinct colors across blocks
slotcolors = [collections.Counter(b[s] for b in blocks) for s in range(15)]
R['1000344_slot_ndistinct'] = [len(sc) for sc in slotcolors]
R['1000344_slot_top'] = [[sc.most_common(2), ] for sc in slotcolors][:15]
R['1000344_slot_top'] = [sc.most_common(2) for sc in slotcolors]
# values by slot
vseq = []
for o, col in att:
    cid = q("SELECT CORD_ID FROM cord WHERE KHIPU_ID=1000344 AND CORD_ORDINAL=? AND CORD_LEVEL=1", o)
    v = decode_cord(conn, cid[0][0])['value'] if cid else None
    vseq.append(v if isinstance(v,(int,float)) else None)
slotvals = collections.defaultdict(list)
for i, v in enumerate(vseq):
    if v is not None: slotvals[i % 15].append(v)
R['1000344_slot_med'] = {s: statistics.median(v) for s, v in sorted(slotvals.items())}
R['1000344_slot_zero'] = {s: round(100*sum(1 for v in vv if v==0)/len(vv),1) for s, vv in sorted(slotvals.items())}

# ---- 1000144: template regularity — slot colors per group in parts 2&3
l1 = q("""SELECT cd.CORD_ORDINAL, co.COLOR_CD_1 FROM cord cd
  JOIN ascher_cord_color co ON co.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000144 AND cd.CORD_LEVEL=1 ORDER BY cd.CORD_ORDINAL""")
cols = [col for o, col in l1]
# groups of 6-7 by the template pattern; just check: does pattern of 6 repeat?
# Find the repeating unit length via autocorrelation of color sequence
best = None
for p in range(5, 9):
    match = sum(1 for i in range(len(cols)-p) if cols[i]==cols[i+p])
    if best is None or match > best[1]: best = (p, match)
R['1000144_autocorr'] = best
R['1000144_seq_head30'] = cols[:30]
# value profile by slot for 7-slot groups
vseq = []
for o, col in l1:
    cid = q("SELECT CORD_ID FROM cord WHERE KHIPU_ID=1000144 AND CORD_ORDINAL=? AND CORD_LEVEL=1", o)
    v = decode_cord(conn, cid[0][0])['value'] if cid else None
    vseq.append(v if isinstance(v,(int,float)) else None)
R['1000144_nval'] = sum(1 for v in vseq if v is not None)

# ---- U-twist batch check: CREATED_BY of cord records
R['twistU_createdby'] = q("""SELECT CREATED_BY, COUNT(*) FROM cord WHERE KHIPU_ID IN
  (SELECT KHIPU_ID FROM cord GROUP BY KHIPU_ID HAVING SUM(CASE WHEN TWIST='U' THEN 1 ELSE 0 END)=COUNT(*))
  GROUP BY 1 ORDER BY 2 DESC LIMIT 10""")
R['twistS_createdby'] = q("""SELECT CREATED_BY, COUNT(*) FROM cord WHERE KHIPU_ID IN
  (SELECT KHIPU_ID FROM cord GROUP BY KHIPU_ID HAVING SUM(CASE WHEN TWIST='S' THEN 1 ELSE 0 END)=COUNT(*) AND COUNT(*)>10)
  GROUP BY 1 ORDER BY 2 DESC LIMIT 10""")

with open('followup4.json','w') as f: json.dump(R,f,indent=1,default=str)
for k in ['1000096_sec_1_459','1000096_sec_513_886','1000096_sec_887_1650','dauelsberg',
          '1000608_W','1000608_AB','1000608_pairsame','267B',
          '1000344_nblocks','1000344_slot_ndistinct','1000344_slot_med','1000344_slot_zero',
          '1000144_autocorr','1000144_seq_head30','1000144_nval']:
    print(k, '=', json.dumps(R[k], default=str)[:900])
print('twistU_createdby =', json.dumps(R['twistU_createdby'], default=str)[:400])
print('twistS_createdby =', json.dumps(R['twistS_createdby'], default=str)[:400])
