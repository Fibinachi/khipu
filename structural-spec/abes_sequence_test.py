#!/usr/bin/env python3
"""AB:Es sequential-structure test (branch f) — 2026-10-16 session.

Charles's hypothesis: the mortuary sign system may show sentence-like formulaic
structure — short repeated utterances, recurring words, frame structure
([name][verb]: fixed slot + variable slot).

Method (frozen design):
  For each of the 24 funerary khipu, the L1 marker-sign sequence in cord order:
  the subsequence of marked-sign cords (figure-eight E knot with S/U twist
  direction, color set intersecting {AB,W,B}), each labeled by type
  (AB:Es, W:Es, AB:Eu, ...).
  1. Mine repeating bigrams/trigrams corpus-wide; report counts + khipu spread.
  2. Slot/frame analysis: fixed-slot n-grams with varying fillers.
  3. Null: 1000 within-khipu shuffles of each sequence; empirical p for each
     observed n-gram (fraction of shuffles with corpus count >= observed).
  4. Cap at trigrams. No long-text hunting.
Verdict: SUSTAINED only if repeating n-grams WITH frame structure survive the
shuffled null. Otherwise REJECTED plainly.

Deterministic: fixed seed, no interactive steps.
"""
import sqlite3, os, sys, random
from collections import Counter, defaultdict

DB = os.path.expanduser('~/workspace/quipu-analysis/okr-khipu.db')
OUT = '/tmp/abes_sequence_results.json'
SEED = 20261017
random.seed(SEED)

FUNERARY_22 = [1000000,1000001,1000002,1000003,1000004,1000005,1000006,1000007,
               1000008,1000009,1000010,1000011,1000012,1000018,1000019,1000020,
               1000021,1000022,1000023,1000024,1000025,1000045]
MIS18 = [1000001,1000002,1000003,1000005,1000006,1000007,1000008,1000009,
         1000010,1000011,1000012,1000018,1000021,1000023,1000024,1000045,
         1000235,1000648]
CORPUS = sorted(set(FUNERARY_22) | set(MIS18))
assert len(CORPUS) == 24
SIGN_COLORS = ('AB', 'W', 'B')

con = sqlite3.connect(DB)
con.row_factory = sqlite3.Row
c = con.cursor()

def norm_color(x):
    return x.strip() if x and x.strip() else 'BLANK'

def sign_label(cord_id):
    """Label for a marked-sign cord, or None. Marked = E knot with S/U twist
    and >=1 color row with CD_1 in {AB,W,B}. Label uses the matching color
    (most color rows wins; tiebreak fixed order AB,W,B)."""
    dirs = {r[0] for r in c.execute(
        "SELECT DISTINCT DIRECTION FROM knot WHERE CORD_ID=? AND TYPE_CODE='E'",
        (cord_id,)).fetchall()} & {'S', 'U'}
    if not dirs:
        return None
    rows = c.execute("SELECT COLOR_CD_1 FROM ascher_cord_color WHERE CORD_ID=?",
                     (cord_id,)).fetchall()
    cnt = Counter(norm_color(r[0]) for r in rows)
    match = [col for col in SIGN_COLORS if cnt.get(col)]
    if not match:
        return None
    col = max(match, key=lambda x: (cnt[x], -SIGN_COLORS.index(x)))
    d = 'S' if 'S' in dirs else 'U'
    # cord with both S and U E-knots: extremely rare; label S, count ambiguity
    return f'{col}:E{d}'

def l1_sign_sequence(kid):
    rows = c.execute("""SELECT DISTINCT CORD_ID, CORD_ORDINAL FROM cord
                        WHERE KHIPU_ID=? AND CORD_LEVEL=1
                        ORDER BY CORD_ORDINAL, CORD_ID""", (kid,)).fetchall()
    seq = []
    for r in rows:
        lab = sign_label(r['CORD_ID'])
        if lab:
            seq.append(lab)
    return seq

SEQS = {kid: l1_sign_sequence(kid) for kid in CORPUS}
SEQS = {k: v for k, v in SEQS.items() if v}
print(f'khipu with >=1 L1 sign: {len(SEQS)}/{len(CORPUS)}', flush=True)
alphabet = Counter(s for v in SEQS.values() for s in v)
print('L1 sign alphabet:', dict(alphabet), flush=True)
tot_tok = sum(len(v) for v in SEQS.values())
print(f'total L1 sign tokens: {tot_tok}', flush=True)

def ngrams(seq, n):
    return [tuple(seq[i:i+n]) for i in range(len(seq)-n+1)]

def corpus_counts(n):
    cnt, spread = Counter(), defaultdict(set)
    for kid, seq in SEQS.items():
        for ng in ngrams(seq, n):
            cnt[ng] += 1
            spread[ng].add(kid)
    return cnt, spread

R = {'seed': SEED, 'n_khipu': len(SEQS), 'total_tokens': tot_tok,
     'alphabet': dict(alphabet), 'ngrams': {}}

N_SHUF = 1000
for n in (2, 3):
    cnt, spread = corpus_counts(n)
    cands = {ng: co for ng, co in cnt.items() if co >= 2}
    print(f'--- {n}-grams: {len(cnt)} types, {len(cands)} with count>=2 ---', flush=True)
    # null: shuffle each khipu's sequence 1000x, corpus count per shuffle
    null_ge = Counter()
    for _ in range(N_SHUF):
        shuf_cnt = Counter()
        for kid, seq in SEQS.items():
            s = list(seq); random.shuffle(s)
            shuf_cnt.update(ngrams(s, n))
        for ng in cands:
            if shuf_cnt.get(ng, 0) >= cands[ng]:
                null_ge[ng] += 1
    rows_out = []
    for ng in sorted(cands, key=lambda x: -cands[x]):
        p = (null_ge[ng]+1)/(N_SHUF+1)
        rows_out.append({'ngram': list(ng), 'count': cands[ng],
                         'khipu': sorted(spread[ng]), 'n_khipu': len(spread[ng]),
                         'empirical_p': round(p, 4)})
    for r_ in rows_out[:12]:
        print(f"  {'-'.join(r_['ngram'])}: n={r_['count']} khipu={r_['n_khipu']} p={r_['empirical_p']}", flush=True)
    R['ngrams'][n] = rows_out

# ---- frame/slot analysis ----
print('--- frame analysis ---', flush=True)
frames = []
# bigram frames: fixed first slot F, variable second; and fixed second slot
b2, _ = corpus_counts(2)
first_fixed = defaultdict(Counter)   # F -> Counter of followers
second_fixed = defaultdict(Counter)  # F -> Counter of predecessors
for (a, b_), co in b2.items():
    first_fixed[a][b_] += co
    second_fixed[b_][a] += co
for F, foll in sorted(first_fixed.items()):
    if len(foll) >= 3 and sum(foll.values()) >= 4:
        frames.append({'frame': [F, '*'], 'fillers': dict(foll)})
        print(f"  frame {F}-*: fillers {dict(foll)}", flush=True)
for F, pred in sorted(second_fixed.items()):
    if len(pred) >= 3 and sum(pred.values()) >= 4:
        frames.append({'frame': ['*', F], 'fillers': dict(pred)})
        print(f"  frame *-{F}: fillers {dict(pred)}", flush=True)
# trigram frames: fixed outer pair, variable middle
b3, _ = corpus_counts(3)
tri_frame = defaultdict(Counter)
for (a, b_, cc), co in b3.items():
    tri_frame[(a, cc)][b_] += co
for (a, cc), mid in sorted(tri_frame.items()):
    if len(mid) >= 2 and sum(mid.values()) >= 3:
        frames.append({'frame': [a, '*', cc], 'fillers': dict(mid)})
        print(f"  frame {a}-*-{cc}: fillers {dict(mid)}", flush=True)
R['frames'] = frames
if not frames:
    print('  (no frames found)', flush=True)

import json
with open(OUT, 'w') as f:
    json.dump(R, f, indent=1)
print(f'wrote {OUT}', flush=True)
