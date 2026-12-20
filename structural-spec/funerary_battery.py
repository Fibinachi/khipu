#!/usr/bin/env python3
"""Funerary grammar battery — 2026-10-15 session.

Corpus (pinned per Charles's sharpening):
  FUNERARY_22 = the 22 IDs in conformance_test_funerary.py (all Leymebamba)
  MIS18      = 18 funerary khipu the old two-bucket scheme (quipu-document-categories.csv)
               misassigned as 'inventory' (16 Leymebamba + 1000235 + 1000648)
  CORPUS     = union = 24 khipu
Admin baseline: all 619 minus the 26 burial-context (22 Leymebamba + 1000235/1000366/1000367/1000648) = 593.

Checks:
  B1. R1-R6 conformance rerun (funerary corpus + admin baseline)
  B2. Quechua syntax battery (5 tests from quechua_syntax_test_run.py) on funerary vs admin
  B3. Marker-sign positional analysis: AB:Es, W:Es, B:Eu (+ s-twist E generally)
  B4. Twist-direction genre flag corpus-wide, incl. AS-batch U-twist confound check
  B5. Journal-template structural tests (hypothesis A): flat vs hierarchical,
      divider runs, fixed color-group regularity, lag-1 value autocorrelation
"""
import sqlite3, statistics, json, os, sys, time
from collections import Counter, defaultdict
from math import sqrt, erf

DB = os.path.expanduser('~/workspace/quipu-analysis/okr-khipu.db')
OUT = '/tmp/funerary_battery_results.json'

FUNERARY_22 = [1000000,1000001,1000002,1000003,1000004,1000005,1000006,1000007,
               1000008,1000009,1000010,1000011,1000012,1000018,1000019,1000020,
               1000021,1000022,1000023,1000024,1000025,1000045]
# 18 funerary khipu quipu-document-categories.csv labeled 'inventory'
MIS18 = [1000001,1000002,1000003,1000005,1000006,1000007,1000008,1000009,
         1000010,1000011,1000012,1000018,1000021,1000023,1000024,1000045,
         1000235,1000648]
BURIAL_EXTRA = [1000366, 1000367]  # documented burial context, in neither set (sensitivity note only)
BURIAL_26 = sorted(set(FUNERARY_22) | {1000235, 1000648} | set(BURIAL_EXTRA))
CORPUS = sorted(set(FUNERARY_22) | set(MIS18))  # 24
assert len(CORPUS) == 24

con = sqlite3.connect(DB)
con.row_factory = sqlite3.Row
c = con.cursor()
ALL_K = [r[0] for r in c.execute("SELECT DISTINCT KHIPU_ID FROM cord").fetchall()]
ADMIN = [k for k in ALL_K if k not in BURIAL_26]

def norm_color(col):
    return col.strip() if col else 'BLANK'

def z_two_prop(a, na, b, nb):
    pa, pb = a/na, b/nb
    p = (a+b)/(na+nb)
    se = sqrt(p*(1-p)*(1/na+1/nb))
    return (pa-pb)/se if se else 0.0

res = {'funerary_22': FUNERARY_22, 'mis18': MIS18, 'corpus': CORPUS,
       'admin_n': len(ADMIN)}

def tick(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)
SKIP_DECODE = '--skip-decode' in sys.argv
tick('B1 start')
# ---------------- B1: R1-R6 ----------------
def r_conformance(kids):
    out = {}
    for rid in ['R1','R2','R3','R4','R5','R6']:
        p_, f_, fids = 0, 0, []
        for kid in kids:
            c.execute("SELECT COUNT(DISTINCT PCORD_ID) FROM primary_cord WHERE KHIPU_ID=?", (kid,))
            npc = c.fetchone()[0] or 0
            if rid=='R1':
                ok = (npc==1); info = (kid, npc) if not ok else None
            elif rid=='R2':
                c.execute("SELECT CORD_ID, CORD_LEVEL FROM cord WHERE KHIPU_ID=? AND PENDANT_FROM=KHIPU_ID", (kid,))
                rows = c.fetchall()
                bad = [r[0] for r in rows if not (r[1]==1 or (r[1] is not None and r[1]<0))]
                ok = (not bad); info = (kid, len(bad))
            elif rid=='R3':
                c.execute("SELECT DISTINCT PCORD_ID FROM primary_cord WHERE KHIPU_ID=?", (kid,))
                pcords = {r[0] for r in c.fetchall()}
                c.execute("SELECT CORD_ID, ATTACHED_TO FROM cord WHERE KHIPU_ID=? AND CORD_LEVEL>=2", (kid,))
                rows = c.fetchall()
                bad = [r[0] for r in rows if r[1] in pcords]
                ok = (not bad); info = (kid, len(bad))
            elif rid=='R4':
                c.execute("""SELECT COUNT(*) FROM cord c LEFT JOIN ascher_cord_color cc
                             ON c.CORD_ID=cc.CORD_ID WHERE c.KHIPU_ID=? AND cc.CORD_ID IS NULL""", (kid,))
                n = c.fetchone()[0]
                ok = (n==0); info = (kid, n)
            elif rid=='R5':
                c.execute("""SELECT COUNT(DISTINCT k.CORD_ID) FROM knot k JOIN cord c
                             ON k.CORD_ID=c.CORD_ID WHERE c.KHIPU_ID=?""", (kid,))
                n = c.fetchone()[0]
                ok = (n>0); info = kid
            else:  # R6
                c.execute("SELECT CORD_ID, PENDANT_FROM FROM cord WHERE KHIPU_ID=? AND CORD_LEVEL<0", (kid,))
                tops = c.fetchall()
                c.execute("SELECT DISTINCT PCORD_ID FROM primary_cord WHERE KHIPU_ID=?", (kid,))
                pcords = {r[0] for r in c.fetchall()}
                top_ids = {t[0] for t in tops}
                bad = []
                for coid, pfrom in tops:
                    if pfrom==kid or pfrom in top_ids: continue
                    c.execute("SELECT ATTACHED_TO FROM cord WHERE CORD_ID=?", (coid,))
                    atto = c.fetchone()[0]
                    if atto in pcords or atto in top_ids: continue
                    bad.append(coid)
                ok = (not bad); info = (kid, bad[:3])
            if ok: p_+=1
            else: f_+=1; fids.append(info)
        out[rid] = {'pass': p_, 'fail': f_, 'rate': p_/max(1,p_+f_), 'fail_ids': fids}
    return out

res['B1_funerary'] = r_conformance(CORPUS)
res['B1_admin'] = r_conformance(ADMIN)
res['B1_funerary22_only'] = r_conformance(FUNERARY_22)
res['B1_mis18_only'] = r_conformance(MIS18)
res['B1_burial_extra'] = r_conformance(BURIAL_EXTRA)

tick('B2 start')
# ---------------- B2: quechua battery ----------------
def get_cords(kid, level=None):
    q = """SELECT c.CORD_ID, c.CORD_ORDINAL, c.CORD_LEVEL, c.PENDANT_FROM,
                  acc.COLOR_CD_1 as color
           FROM cord c LEFT JOIN ascher_cord_color acc ON c.CORD_ID=acc.CORD_ID
           WHERE c.KHIPU_ID=?"""
    p=[kid]
    if level is not None: q += " AND c.CORD_LEVEL=?"; p.append(level)
    q += " ORDER BY c.CORD_ORDINAL"
    return list(c.execute(q, p))

sys_path_ok = True
try:
    import sys
    sys.path.insert(0, os.path.expanduser('~/workspace/quipu-analysis/structural-spec'))
    from decoder import decode_cord
except Exception as e:
    sys_path_ok = False
    print("decoder import failed", e)

def decode_all(kid, l1_only=True):
    vals = {}
    rows = get_cords(kid, level=1) if l1_only else get_cords(kid)
    for row in rows:
        try:
            d = decode_cord(con, row['CORD_ID'])
            if d and d.get('value') is not None and d.get('confidence')=='high':
                vals[row['CORD_ID']] = d['value']
        except Exception: pass
    return vals


# Test 1: NP order within color periods (FUNERARY ONLY; admin baseline is published:
# Oct 11 run: 116 khipu w/ period, 1036 instances, pos0->1: 299 asc/301 desc/436 eq = random)
t1 = {'fun_period_n':0,'fun_periods':{},'fun_instances':0,'fun_votes':{}}
votes=Counter(); inst=0; pn=0; pd=Counter()
for kid in CORPUS:
    cords = get_cords(kid, level=1)
    if len(cords)<8: continue
    colors=[norm_color(r['color']) for r in cords]
    bp,bs=None,0
    for p in range(2,7):
        m=sum(1 for i in range(len(colors)-p) if colors[i]==colors[i+p])
        s=m/(len(colors)-p) if len(colors)>p else 0
        if s>bs: bs,bp=s,p
    if bs<0.7 or not bp: continue
    pn+=1; pd[bp]+=1
    vals=decode_all(kid)
    for st in range(0,len(cords)-bp+1,bp):
        grp=cords[st:st+bp]; v=[vals.get(r['CORD_ID']) for r in grp]
        if any(x is None for x in v): continue
        inst+=1
        for i in range(len(v)-1):
            k_='desc' if v[i]>v[i+1] else ('asc' if v[i]<v[i+1] else 'eq')
            votes[(i,k_)]+=1
t1.update({'fun_period_n':pn,'fun_periods':dict(pd),'fun_instances':inst,
           'fun_votes':{str(k):v for k,v in votes.items()},
           'admin_baseline':'116 period khipu, 1036 instances, pos0->1 299a/301d/436e (random)',
           'admin_votes':{'(0, asc)':299,'(0, desc)':301,'(0, eq)':436}})
res['B2_T1'] = t1 if not SKIP_DECODE else {'skipped': True}

# Test 2: boundary blank marking (FUNERARY ONLY; admin baseline published:
# boundary blank 44/1887=2.3%, non-boundary 51/2252=2.3%)
t2={}
bb,bt,nb,nt=0,0,0,0
for kid in CORPUS:
    cords=get_cords(kid,level=1)
    if len(cords)<8: continue
    colors=[norm_color(r['color']) for r in cords]
    bp,bs=None,0
    for p in range(2,7):
        m=sum(1 for i in range(len(colors)-p) if colors[i]==colors[i+p])
        s=m/(len(colors)-p) if len(colors)>p else 0
        if s>bs: bs,bp=s,p
    if bs<0.7 or not bp: continue
    for i,r in enumerate(cords):
        if i%bp==0: bt+=1; bb+=(norm_color(r['color'])=='BLANK')
        else: nt+=1; nb+=(norm_color(r['color'])=='BLANK')
t2['fun']={'boundary_blank':bb,'boundary_total':bt,'nonboundary_blank':nb,'nonboundary_total':nt,
           'b_rate':bb/max(1,bt),'nb_rate':nb/max(1,nt)}
t2['admin_baseline']={'b_rate':44/1887,'nb_rate':51/2252}
res['B2_T2']=t2

# Test 3: subsidiary contrast by depth
t3={}
for tag,kids in [('admin',ADMIN),('fun',CORPUS)]:
    lv={}
    for level in [2,3,4]:
        m=t=0
        for kid in kids:
            rows=c.execute("""SELECT acc1.COLOR_CD_1 as cc, acc2.COLOR_CD_1 as pc
                              FROM cord ch JOIN cord par ON ch.PENDANT_FROM=par.CORD_ID
                              LEFT JOIN ascher_cord_color acc1 ON ch.CORD_ID=acc1.CORD_ID
                              LEFT JOIN ascher_cord_color acc2 ON par.CORD_ID=acc2.CORD_ID
                              WHERE ch.KHIPU_ID=? AND ch.CORD_LEVEL=?""",(kid,level)).fetchall()
            for r in rows:
                cc,pc=norm_color(r['cc']),norm_color(r['pc'])
                if cc=='BLANK' or pc=='BLANK': continue
                t+=1; m+=(cc!=pc)
        lv[level]={'contrast':m,'total':t,'rate':m/max(1,t)}
    t3[tag]=lv
res['B2_T3']=t3

# Test 4: structural profile
t4={}
for tag,kids in [('admin',ADMIN),('fun',CORPUS)]:
    lv=[]; nc=[]; sr=[]; ncl=[]
    for kid in kids:
        cords=get_cords(kid)
        if not cords: continue
        nc.append(len(cords))
        lv.append(max((r['CORD_LEVEL'] for r in cords if r['CORD_LEVEL'] is not None),default=0))
        sub=sum(1 for r in cords if (r['CORD_LEVEL'] or 0)>1)
        sr.append(sub/len(cords))
        ncl.append(len(set(norm_color(r['color']) for r in cords)))
    t4[tag]={'n':len(kids),'cords_med':statistics.median(nc) if nc else 0,
             'maxlevel_med':statistics.median(lv) if lv else 0,
             'subrate_mean':statistics.mean(sr) if sr else 0,
             'colors_med':statistics.median(ncl) if ncl else 0}
res['B2_T4']=t4

# Test 5b: head-final digit order (independent: units START_POS vs S START_POS)
# bulk per-cord query, then count where units cluster is closer to free end
t5={}
q5b = """SELECT c.KHIPU_ID, kc.CORD_ID,
       MAX(CASE WHEN k.TYPE_CODE IN ('L','E','EE','LL','BL','SP') THEN kc.START_POS END) AS u_sp,
       MAX(CASE WHEN k.TYPE_CODE='S' THEN kc.START_POS END) AS s_sp
FROM knot_cluster kc JOIN knot k ON k.CLUSTER_ID=kc.CLUSTER_ID
JOIN cord c ON kc.CORD_ID=c.CORD_ID
GROUP BY c.KHIPU_ID, kc.CORD_ID
HAVING u_sp IS NOT NULL AND s_sp IS NOT NULL"""
for tag,kids in [('admin',ADMIN),('fun',CORPUS)]:
    kset = set(kids)
    ck=ul=0
    for kh,cid,usp,ssp in c.execute(q5b):
        if kh not in kset: continue
        ck+=1
        if usp>ssp: ul+=1
    t5[tag]={'checked':ck,'units_last':ul,'rate':ul/max(1,ck)}
res['B2_T5b']=t5

tick('B3 start')
# ---------------- B3: marker-sign positional analysis ----------------
# Sign = color code 1 in {'AB','W','B'} + figure-eight knot (TYPE_CODE='E') with DIRECTION
b3 = {'signs':{}}
sign_cords = defaultdict(list)  # (color,dir) -> list of (kid, cord_id, level, ordinal)
for kid in CORPUS:
    rows = c.execute("""SELECT DISTINCT c.CORD_ID, c.CORD_LEVEL, c.CORD_ORDINAL, acc.COLOR_CD_1
                        FROM cord c
                        JOIN knot k ON k.CORD_ID=c.CORD_ID
                        JOIN ascher_cord_color acc ON acc.CORD_ID=c.CORD_ID
                        WHERE c.KHIPU_ID=? AND k.TYPE_CODE='E'
                          AND k.DIRECTION IN ('S','U','Z')
                          AND acc.COLOR_CD_1 IN ('AB','W','B')""", (kid,)).fetchall()
    # need the direction of the E knot specifically (cord may have mixed)
    for r in rows:
        dirs = c.execute("""SELECT DISTINCT DIRECTION FROM knot
                            WHERE CORD_ID=? AND TYPE_CODE='E'""", (r['CORD_ID'],)).fetchall()
        for (d,) in dirs:
            if d in ('S','U','Z'):
                sign_cords[(r['COLOR_CD_1'], d)].append((kid, r['CORD_ID'], r['CORD_LEVEL'], r['CORD_ORDINAL']))
for (col,d), items in sorted(sign_cords.items()):
    khips = sorted(set(i[0] for i in items))
    levels = Counter(i[2] for i in items)
    # positional fraction within each khipu's L1 ordinals (level-1 items only)
    fracs = []
    for kid, cid, lvl, ord_ in items:
        if lvl != 1: continue
        mx = c.execute("SELECT MAX(CORD_ORDINAL) FROM cord WHERE KHIPU_ID=? AND CORD_LEVEL=1",(kid,)).fetchone()[0] or 1
        fracs.append(ord_/mx)
    # block boundary proximity: is the cord adjacent (in ordinal) to a color change?
    bound = 0; tot = 0
    for kid, cid, lvl, ord_ in items:
        if lvl != 1: continue
        seq = c.execute("""SELECT c.CORD_ORDINAL, acc.COLOR_CD_1 FROM cord c
                           LEFT JOIN ascher_cord_color acc ON acc.CORD_ID=c.CORD_ID
                           WHERE c.KHIPU_ID=? AND c.CORD_LEVEL=1 ORDER BY c.CORD_ORDINAL""",(kid,)).fetchall()
        seq = [(o, norm_color(co)) for o,co in seq if o is not None]
        pos = next((i for i,(o,co) in enumerate(seq) if o==ord_), None)
        if pos is None: continue
        tot += 1
        myc = seq[pos][1]
        if pos==0 or pos==len(seq)-1: bound += 1
        elif seq[pos-1][1]!=myc or seq[pos+1][1]!=myc: bound += 1
    # red co-occurrence: khipu-level + cord-adjacent
    RED = ('0R','FR','GR','PR','R','R0','RB','RD','RG','RL','RM','SR','VR')
    red_khipu = 0; red_adj = 0; tot_adj = 0
    for kid, cid, lvl, ord_ in items:
        nred = c.execute("""SELECT COUNT(*) FROM cord c JOIN ascher_cord_color acc ON acc.CORD_ID=c.CORD_ID
                            WHERE c.KHIPU_ID=? AND (acc.COLOR_CD_1 IN ({}) OR acc.COLOR_CD_2 IN ({}))""".format(
                            ','.join('?'*len(RED)), ','.join('?'*len(RED))),
                          (kid,)+RED+RED).fetchone()[0]
        red_khipu += (nred>0)
        if lvl==1:
            seq = c.execute("""SELECT c.CORD_ORDINAL, acc.COLOR_CD_1, acc.COLOR_CD_2 FROM cord c
                               LEFT JOIN ascher_cord_color acc ON acc.CORD_ID=c.CORD_ID
                               WHERE c.KHIPU_ID=? AND c.CORD_LEVEL=1 ORDER BY c.CORD_ORDINAL""",(kid,)).fetchall()
            pos = next((i for i,(o,a,b) in enumerate(seq) if o==ord_), None)
            if pos is not None:
                tot_adj += 1
                for j in range(max(0,pos-2), min(len(seq),pos+3)):
                    if seq[j][1] in RED or seq[j][2] in RED:
                        red_adj += 1; break
    b3['signs'][f'{col}:E{d}'] = {'tokens': len(items), 'khipu': khips,
        'levels': dict(levels),
        'frac_median': statistics.median(fracs) if fracs else None,
        'fracs': sorted(round(f,3) for f in fracs),
        'boundary_adjacent': bound, 'boundary_total': tot,
        'red_khipu': red_khipu, 'red_adjacent': red_adj, 'red_adj_total': tot_adj}
res['B3'] = b3

# corpus-wide s-twist E counts for the confound analysis (also used in B4)
tick('B4 start')
# ---------------- B4: twist-direction genre flag ----------------
b4 = {}
rows = c.execute("""SELECT k.DIRECTION, k.TYPE_CODE, co.KHIPU_ID
                    FROM knot k JOIN cord co ON k.CORD_ID=co.CORD_ID""").fetchall()
fun_set = set(CORPUS)
admin_dir = Counter(); fun_dir = Counter()
fun_E_S = fun_E_U = 0; admin_E_S = admin_E_U = 0
fun_L_S = fun_L_U = 0; admin_L_S = admin_L_U = 0
fun_E_S_k = set(); admin_E_S_k = set(); fun_E_U_k=set(); admin_E_U_k=set()
for d, tc, kh in rows:
    if d not in ('S','U','Z'): continue
    (fun_dir if kh in fun_set else admin_dir)[d] += 1
    if tc=='E':
        if kh in fun_set:
            if d=='S': fun_E_S+=1; fun_E_S_k.add(kh)
            elif d=='U': fun_E_U+=1; fun_E_U_k.add(kh)
        else:
            if d=='S': admin_E_S+=1; admin_E_S_k.add(kh)
            elif d=='U': admin_E_U+=1; admin_E_U_k.add(kh)
    elif tc=='L':
        if kh in fun_set:
            if d=='S': fun_L_S+=1
            elif d=='U': fun_L_U+=1
        else:
            if d=='S': admin_L_S+=1
            elif d=='U': admin_L_U+=1
b4['fun_dir'] = dict(fun_dir); b4['admin_dir'] = dict(admin_dir)
b4['E'] = {'fun_S':fun_E_S,'fun_U':fun_E_U,'admin_S':admin_E_S,'admin_U':admin_E_U,
           'fun_S_khipu':sorted(fun_E_S_k),'admin_S_khipu_n':len(admin_E_S_k),
           'fun_U_khipu':sorted(fun_E_U_k),'admin_U_khipu_n':len(admin_E_U_k)}
b4['L'] = {'fun_S':fun_L_S,'fun_U':fun_L_U,'admin_S':admin_L_S,'admin_U':admin_L_U}
# z-scores: E_S share funerary vs admin
n_fun_k = fun_E_S+fun_E_U+fun_dir.get('Z',0)  # all funerary knots approx
b4['E_S_enrichment'] = {
    'fun_rate': fun_E_S/max(1,sum(fun_dir.values())),
    'admin_rate': admin_E_S/max(1,sum(admin_dir.values())),
    'z': z_two_prop(fun_E_S, sum(fun_dir.values()), admin_E_S, sum(admin_dir.values()))}
b4['E_U_exclusivity'] = {
    'fun_rate': fun_E_U/max(1,sum(fun_dir.values())),
    'admin_rate': admin_E_U/max(1,sum(admin_dir.values())),
    'z': z_two_prop(fun_E_U, sum(fun_dir.values()), admin_E_U, sum(admin_dir.values()))}
# confound: per-khipu U-share; khipu with 100% U; orig_inv_num prefix
u100 = []; u100_prefix = Counter(); u_khipu_prefix = Counter()
tot_u_khipu = Counter()
for kh in ALL_K:
    r = c.execute("""SELECT COUNT(*) FROM knot k JOIN cord co ON k.CORD_ID=co.CORD_ID
                     WHERE co.KHIPU_ID=? AND k.DIRECTION='U'""",(kh,)).fetchone()[0]
    t = c.execute("""SELECT COUNT(*) FROM knot k JOIN cord co ON k.CORD_ID=co.CORD_ID
                     WHERE co.KHIPU_ID=? AND k.DIRECTION IN ('S','U','Z')""",(kh,)).fetchone()[0]
    if r>0:
        tot_u_khipu['all']+=1
        pre = (c.execute("SELECT orig_inv_num FROM khipu_main WHERE KHIPU_ID=?",(kh,)).fetchone() or [''])[0] or ''
        pre2 = pre[:2] if len(pre)>=2 else '?'
        u_khipu_prefix[pre2]+=1
        if t>0 and r==t:
            u100.append(kh); u100_prefix[pre2]+=1
b4['u_khipu_n'] = tot_u_khipu['all']
b4['u100_n'] = len(u100); b4['u100_prefix'] = dict(u100_prefix)
b4['u_khipu_prefix'] = dict(u_khipu_prefix)
b4['u100_fun_overlap'] = sorted(set(u100)&fun_set)
b4['u100_admin_overlap'] = sorted(set(u100) - set(BURIAL_26))[:30]
# batch × genre cross-tab: UR-batch funerary vs UR-batch admin S/U rates
def batch_rates(prefix, kids):
    s=u=z=0; ks=0
    for kh in kids:
        pre=(c.execute("SELECT orig_inv_num FROM khipu_main WHERE KHIPU_ID=?",(kh,)).fetchone() or [''])[0] or ''
        if not pre.startswith(prefix): continue
        ks+=1
        r=c.execute("""SELECT DIRECTION, COUNT(*) FROM knot k JOIN cord co ON k.CORD_ID=co.CORD_ID
                       WHERE co.KHIPU_ID=? AND DIRECTION IN ('S','U','Z') GROUP BY 1""",(kh,)).fetchall()
        for d,n in r:
            if d=='S': s+=n
            elif d=='U': u+=n
            else: z+=n
    return {'khipu':ks,'S':s,'U':u,'Z':z}
b4['batch_UR_fun'] = batch_rates('UR', CORPUS)
b4['batch_UR_admin'] = batch_rates('UR', ADMIN)
b4['batch_AS_fun'] = batch_rates('AS', CORPUS)
b4['batch_AS_admin'] = batch_rates('AS', ADMIN)
# does the admin U-twist vanish when removing 100%-U khipu?
r = c.execute("""SELECT k.DIRECTION, COUNT(*) FROM knot k JOIN cord co ON k.CORD_ID=co.CORD_ID
                 WHERE co.KHIPU_ID NOT IN ({}) AND k.DIRECTION IN ('S','U','Z')
                 GROUP BY 1""".format(','.join('?'*len(u100))), tuple(u100)).fetchall()
b4['admin_dir_no_u100'] = dict(r)
res['B4'] = b4

tick('B5 start')
# ---------------- B5: journal-template structural tests (hypothesis A) ----------------
# flat vs hierarchical; divider runs; fixed color-group regularity; lag-1 autocorr
def color_runs(kid, level=1):
    seq = c.execute("""SELECT c.CORD_ORDINAL, acc.COLOR_CD_1 FROM cord c
                       LEFT JOIN ascher_cord_color acc ON acc.CORD_ID=c.CORD_ID
                       WHERE c.KHIPU_ID=? AND c.CORD_LEVEL=? ORDER BY c.CORD_ORDINAL""",
                    (kid,level)).fetchall()
    return [norm_color(co) for o,co in seq]

def runs_of(colors):
    if not colors: return []
    out=[]; cur=colors[0]; n=1
    for x in colors[1:]:
        if x==cur: n+=1
        else: out.append((cur,n)); cur=x; n=1
    out.append((cur,n)); return out

b5 = {'specimens':{}}
for kid in CORPUS:
    cords = get_cords(kid)
    n = len(cords)
    mx = max((r['CORD_LEVEL'] for r in cords if r['CORD_LEVEL'] is not None), default=0)
    l1 = sum(1 for r in cords if r['CORD_LEVEL']==1)
    lvdist = Counter(r['CORD_LEVEL'] for r in cords)
    cols = color_runs(kid, 1)
    runs = runs_of(cols)
    dom = Counter(cols).most_common(1)[0] if cols else ('-',0)
    # divider runs: runs of a minority color (>=2 long) flanked by the dominant color
    div_runs = 0; div_k = 0
    for i,(cc,ln) in enumerate(runs):
        if cc!=dom[0] and ln>=2 and i>0 and i<len(runs)-1:
            if runs[i-1][0]==dom[0] and runs[i+1][0]==dom[0]:
                div_runs+=1; div_k+=ln
    # fixed color-group regularity: best period 2..6
    bp,bs=None,0
    if len(cols)>=8:
        for p in range(2,7):
            m=sum(1 for i in range(len(cols)-p) if cols[i]==cols[i+p])
            s=m/(len(cols)-p)
            if s>bs: bs,bp=s,p
    # lag-1 autocorrelation of decoded L1 values
    vals={} if SKIP_DECODE else decode_all(kid)
    l1cords = [r for r in cords if r['CORD_LEVEL']==1]
    vv=[vals.get(r['CORD_ID']) for r in l1cords] if not SKIP_DECODE else []
    vv=[v for v in vv if v is not None]
    ac=None
    if len(vv)>=8:
        m=statistics.mean(vv); den=sum((x-m)**2 for x in vv)
        ac=sum((vv[i]-m)*(vv[i+1]-m) for i in range(len(vv)-1))/den if den else 0.0
    # knotted fraction
    kn = c.execute("""SELECT COUNT(DISTINCT c.CORD_ID) FROM cord c JOIN knot k ON k.CORD_ID=c.CORD_ID
                      WHERE c.KHIPU_ID=?""",(kid,)).fetchone()[0]
    b5['specimens'][kid]={'n_cords':n,'max_level':mx,'l1_frac':l1/max(1,n),
        'level_dist':{str(k):v for k,v in lvdist.items()},
        'n_colors':len(set(cols)),'dominant':(dom[0],round(dom[1]/max(1,len(cols)),3)),
        'n_runs':len(runs),'runs_per_cord':round(len(runs)/max(1,len(cols)),3),
        'divider_runs':div_runs,'divider_cords':div_k,
        'best_period':bp,'best_period_score':round(bs,3) if bs else 0,
        'lag1_ac':round(ac,3) if ac is not None else None,
        'knotted_frac':round(kn/max(1,n),3)}
# aggregate compare vs admin summary
def agg(kids):
    out={'maxlevel_med':None,'l1_frac_mean':None,'colors_med':None,'runs_per_cord_mean':None,
         'divider_frac':None,'period_gt07':0,'n':0}
    ml=[];l1=[];nc=[];rpc=[];dv=0;pg=0;n=0
    for kid in kids:
        n+=1; sp=b5['specimens'].get(kid) or agg_one(kid)
        ml.append(sp['max_level']); l1.append(sp['l1_frac']); nc.append(sp['n_colors'])
        rpc.append(sp['runs_per_cord'])
        dv+=(sp['divider_runs']>0); pg+=(sp['best_period_score']>=0.7)
    out.update({'n':n,'maxlevel_med':statistics.median(ml) if ml else 0,
        'l1_frac_mean':round(statistics.mean(l1),3) if l1 else 0,
        'colors_med':statistics.median(nc) if nc else 0,
        'runs_per_cord_mean':round(statistics.mean(rpc),3) if rpc else 0,
        'divider_frac':round(dv/n,3) if n else 0,'period_gt07_frac':round(pg/n,3) if n else 0})
    return out
def agg_one(kid):
    cords=get_cords(kid); n=len(cords)
    mx=max((r['CORD_LEVEL'] for r in cords if r['CORD_LEVEL'] is not None),default=0)
    l1=sum(1 for r in cords if r['CORD_LEVEL']==1)
    cols=color_runs(kid,1); runs=runs_of(cols)
    dom=Counter(cols).most_common(1)[0] if cols else ('-',0)
    div=0
    for i,(cc,ln) in enumerate(runs):
        if cc!=dom[0] and ln>=2 and 0<i<len(runs)-1 and runs[i-1][0]==dom[0]==runs[i+1][0]: div+=1
    bp,bs=None,0
    if len(cols)>=8:
        for p in range(2,7):
            m=sum(1 for i in range(len(cols)-p) if cols[i]==cols[i+p]); s=m/(len(cols)-p)
            if s>bs: bs,bp=s,p
    return {'max_level':mx,'l1_frac':l1/max(1,n),'n_colors':len(set(cols)),
            'runs_per_cord':len(runs)/max(1,len(cols)),'divider_runs':div,
            'best_period_score':bs}
b5['fun_agg']=agg(CORPUS)
b5['admin_agg']=agg(ADMIN)
res['B5']=b5

tick('red start')
# ---------------- red-cord check ----------------
RED = ('0R','FR','GR','PR','R','R0','RB','RD','RG','RL','RM','SR','VR')
rc={'fun':{},'admin_khipu_red_frac':0}
for kid in CORPUS:
    nred=c.execute("""SELECT COUNT(*) FROM cord c JOIN ascher_cord_color acc ON acc.CORD_ID=c.CORD_ID
                      WHERE c.KHIPU_ID=? AND (acc.COLOR_CD_1 IN ({}) OR acc.COLOR_CD_2 IN ({}))""".format(
                      ','.join('?'*len(RED)),','.join('?'*len(RED))),(kid,)+RED+RED).fetchone()[0]
    nt=c.execute("SELECT COUNT(*) FROM cord WHERE KHIPU_ID=?",(kid,)).fetchone()[0]
    rc['fun'][kid]=(nred,nt)
n=0; na=0
for kid in ADMIN:
    na+=1
    nred=c.execute("""SELECT COUNT(*) FROM cord c JOIN ascher_cord_color acc ON acc.CORD_ID=c.CORD_ID
                      WHERE c.KHIPU_ID=? AND (acc.COLOR_CD_1 IN ({}) OR acc.COLOR_CD_2 IN ({}))""".format(
                      ','.join('?'*len(RED)),','.join('?'*len(RED))),(kid,)+RED+RED).fetchone()[0]
    n+=(nred>0)
rc['admin_khipu_red_frac']=round(n/na,3); rc['admin_n']=na
res['red']=rc

with open(OUT,'w') as f:
    json.dump(res, f, indent=1, default=str)
print("wrote", OUT)
