"""Targeted follow-up checks for the curiosities workstream."""
import sqlite3, json, statistics, collections
DB = '../okr-khipu.db'
conn = sqlite3.connect(DB)
c = conn.cursor()

def q(sql, *a):
    c.execute(sql, a)
    return c.fetchall()

R = {}

# ---- 1. 1000514: long-knot turns distribution; stacked SP+BL+EE cords
R['1000514_Lturns'] = q("""SELECT k.NUM_TURNS, COUNT(*) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000514 AND k.TYPE_CODE='L' GROUP BY 1 ORDER BY 1""")
R['1000514_SPturns'] = q("""SELECT k.NUM_TURNS, COUNT(*) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000514 AND k.TYPE_CODE IN ('SP','BL','EE','LL') GROUP BY k.TYPE_CODE, 1 ORDER BY k.TYPE_CODE, 1""")[:40]
R['1000514_axisSP'] = q("""SELECT k.AXIS_ORIENTATION, k.TYPE_CODE, COUNT(*) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000514 AND k.TYPE_CODE IN ('SP','BL','EE') GROUP BY 1,2""")
# cords with >=2 of {SP,BL,EE}
R['1000514_mixed_cords'] = q("""SELECT cd.CORD_ID, cd.CORD_LEVEL, cd.CORD_ORDINAL,
  GROUP_CONCAT(DISTINCT k.TYPE_CODE) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000514 AND k.TYPE_CODE IN ('SP','BL','EE')
  GROUP BY cd.CORD_ID HAVING COUNT(DISTINCT k.TYPE_CODE)>=2 LIMIT 25""")
# L with >9 turns detail
R['1000514_L9plus'] = q("""SELECT cd.CORD_ID, cd.CORD_LEVEL, cd.CORD_ORDINAL, k.NUM_TURNS, k.DIRECTION, k.AXIS_ORIENTATION
  FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000514 AND k.TYPE_CODE='L' AND k.NUM_TURNS>9""")
# subsidiary color contrast vs parent
R['1000514_sub_contrast'] = q("""SELECT COUNT(*), SUM(CASE WHEN pc1.COLOR_CD_1 != pc2.COLOR_CD_1 THEN 1 ELSE 0 END)
  FROM cord sub JOIN cord par ON sub.PENDANT_FROM=par.CORD_ID
  LEFT JOIN ascher_cord_color pc1 ON pc1.CORD_ID=sub.CORD_ID
  LEFT JOIN ascher_cord_color pc2 ON pc2.CORD_ID=par.CORD_ID
  WHERE sub.KHIPU_ID=1000514 AND sub.CORD_LEVEL=2""")

# ---- 2. 1000522: TF cluster structure per cord; final cord
R['1000522_TF_percord'] = q("""SELECT cd.CORD_ORDINAL, COUNT(k.KNOT_ID) AS nTF, COUNT(DISTINCT k.CLUSTER_ID) AS nclus
  FROM cord cd JOIN knot k ON k.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000522 AND k.TYPE_CODE='TF'
  GROUP BY cd.CORD_ID ORDER BY cd.CORD_ORDINAL""")
R['1000522_lastcord'] = q("""SELECT cd.CORD_ORDINAL, k.TYPE_CODE, k.NUM_TURNS, k.DIRECTION, k.AXIS_ORIENTATION
  FROM cord cd JOIN knot k ON k.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000522 AND cd.CORD_ORDINAL=(SELECT MAX(CORD_ORDINAL) FROM cord WHERE KHIPU_ID=1000522)""")
R['1000522_TF_clusterpos'] = q("""SELECT kc.START_POS, COUNT(k.KNOT_ID) FROM knot_cluster kc
  JOIN knot k ON k.CLUSTER_ID=kc.CLUSTER_ID JOIN cord cd ON k.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000522 AND k.TYPE_CODE='TF' GROUP BY kc.CLUSTER_ID ORDER BY kc.START_POS DESC LIMIT 30""")
# non-decimal family: knot axis/direction/twist summary for the 5
for kid in [1000522,1000310,1000486,1000489,1000491,1000651]:
    R[f'axes_{kid}'] = {
      'axis': q("""SELECT k.AXIS_ORIENTATION, COUNT(*) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID WHERE cd.KHIPU_ID=? GROUP BY 1""", kid),
      'dir': q("""SELECT k.DIRECTION, COUNT(*) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID WHERE cd.KHIPU_ID=? GROUP BY 1""", kid),
      'twist': q("""SELECT TWIST, COUNT(*) FROM cord WHERE KHIPU_ID=? GROUP BY 1""", kid),
      'knotcords': q("""SELECT COUNT(DISTINCT k.CORD_ID) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID WHERE cd.KHIPU_ID=?""", kid)[0][0],
      'ntypes': q("""SELECT TYPE_CODE, COUNT(*) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID WHERE cd.KHIPU_ID=? GROUP BY 1""", kid),
    }
# 1000310: what makes it non-decimal? L turn values > 9?
R['1000310_turns'] = q("""SELECT k.TYPE_CODE, k.NUM_TURNS, COUNT(*) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000310 GROUP BY 1,2 ORDER BY 1,2""")
# 1000489: blank-type knots detail (TYPE_CODE blank but 54 knots?) - check TYPE_CODE values
R['1000489_knots'] = q("""SELECT k.TYPE_CODE, k.DIRECTION, k.AXIS_ORIENTATION, COUNT(*) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000489 GROUP BY 1,2,3""")
R['1000486_knots'] = q("""SELECT k.TYPE_CODE, k.DIRECTION, k.AXIS_ORIENTATION, COUNT(*) FROM knot k JOIN cord cd ON k.CORD_ID=cd.CORD_ID
  WHERE cd.KHIPU_ID=1000486 GROUP BY 1,2,3""")

with open('followup1.json','w') as f:
    json.dump(R, f, indent=1, default=str)
print(json.dumps(R, indent=1, default=str)[:12000])
