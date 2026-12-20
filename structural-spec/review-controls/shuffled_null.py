#!/usr/bin/env python3
"""Control 1: SHUFFLED NULL for the census 6-block signature.

Question: could >=50% 6-blocking arise by chance from random color
arrangements with the same per-khipu palettes?

Method: for each Form E khipu (n=110), take its L1 COLOR_CD_1 sequence and
randomly permute the color labels WITHIN the khipu (destroys color-run
structure; preserves cord count and per-khipu palette composition).
Recompute six_block_fraction on the permuted sequence and count how many of
the 110 khipu still meet the >=0.50 census threshold. Repeat N_SHUFFLE=100
times (fixed seed).

Observed statistic uses the identical code path (same definition), so the
comparison is apples-to-apples.

Run: python3 shuffled_null.py
Output: shuffled_null_results.json + printed summary.
"""
import sys, os, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from features import connect, l1_colors, six_block_fraction, form_e_khipu, THRESHOLD

N_SHUFFLE = 100
SEED = 20261018

def count_passing(color_seqs, threshold=THRESHOLD):
    return sum(1 for cols in color_seqs if six_block_fraction(cols) >= threshold)

def main():
    rng = random.Random(SEED)
    con = connect()
    kids = form_e_khipu()
    seqs = [l1_colors(con, kid) for kid in kids]
    seqs = [s for s in seqs if s]
    con.close()
    n = len(seqs)
    observed = count_passing(seqs)
    print(f"Form E khipu with L1 color data: n={n}")
    print(f"Observed >= {THRESHOLD} 6-block: {observed}")

    counts = []
    for i in range(N_SHUFFLE):
        shuffled = []
        for cols in seqs:
            perm = list(cols)
            rng.shuffle(perm)
            shuffled.append(perm)
        counts.append(count_passing(shuffled))
        if (i + 1) % 25 == 0:
            print(f"  shuffle {i+1}/{N_SHUFFLE} done")

    mean_c = sum(counts) / len(counts)
    max_c = max(counts)
    p_ge_obs = sum(1 for c_ in counts if c_ >= observed) / len(counts)
    print(f"\nNull distribution over {N_SHUFFLE} within-khipu color shuffles:")
    print(f"  mean count >= threshold : {mean_c:.2f}")
    print(f"  max count               : {max_c}")
    print(f"  P(null >= observed={observed}) : {p_ge_obs:.4f} "
          f"({sum(1 for c_ in counts if c_ >= observed)}/{N_SHUFFLE})")
    print(f"  null count histogram: {sorted(set(counts))} -> "
          f"{[counts.count(v) for v in sorted(set(counts))]}")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'shuffled_null_results.json')
    with open(out, 'w') as f:
        json.dump({'n_khipu': n, 'threshold': THRESHOLD, 'seed': SEED,
                   'n_shuffle': N_SHUFFLE, 'observed': observed,
                   'null_mean': mean_c, 'null_max': max_c,
                   'p_ge_observed': p_ge_obs, 'null_counts': counts}, f, indent=2)
    print("wrote", out)

if __name__ == '__main__':
    main()
