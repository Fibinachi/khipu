# Review controls for the khipu census-form classification

**Date run:** 2026-10-18
**Database:** `~/workspace/quipu-analysis/okr-khipu.db` (SQLite, read-only use)
**Form labels:** `../quipu-classification.csv` (110 Form E khipu)
**Site labels:** `khipu_main.PROVENANCE`

Three statistical controls requested by a reviewer of the census-form
classification (census-search.md): a shuffled null, a decimal-only baseline,
and a leave-one-site-out. All numbers below come from the scripts in this
directory, run in-session on 2026-10-18. Nothing is fabricated; discrepancies
are reported, not smoothed over.

## Shared definition

`features.py` — shared helpers used by every control:

- **L1 color sequence:** `CORD_LEVEL = 1` cords in `CORD_ORDINAL` order,
  one color per cord (`COLOR_CD_1`, first color row per `CORD_ID`;
  cords with 2 color rows are range-split artifacts). Hierarchy from
  `CORD_LEVEL`, order from `CORD_ORDINAL`, never `PENDANT_FROM`.
- **`six_block_fraction`:** fraction of L1 pendants falling in same-color
  runs of *exactly* 6 in cord order. Same definition as census-search.md
  and six-block-check.md.
- **Decoded values:** `decode_cord` from `../decoder.py` (type-aware:
  L-turns = units, S-counts = tens+).

Run its smoke test: `python3 features.py` (compares recomputed 6-block
fractions against the published census-search.md table).

## Scripts and exact commands run

All commands run from this directory (`structural-spec/review-controls/`):

```
python3 features.py                  # smoke test: reproduce published fractions
python3 compute_forme_6block.py      # 6-block fraction for all 110 Form E -> forme_6block.csv
python3 shuffled_null.py             # Control 1 -> shuffled_null_results.json
python3 decimal_baseline.py          # Control 2, part A: decode all L1 values -> decimal_baseline.csv
python3 decimal_baseline_report.py   # Control 2, part B: fit/report values-only rules -> decimal_baseline_report.json
python3 leave_one_site_out.py        # Control 3 -> leave_one_site_out.json
```

## Control 1 — shuffled null (`shuffled_null.py`)

Within each of the 110 Form E khipu, permute the L1 color labels
(destroys color-run structure; preserves cord count and per-khipu palette),
recompute the 6-block fraction, count khipu still ≥ 0.50. 100 shuffles,
seed 20261018.

- Observed (same code path): **9** khipu ≥ 0.50.
- Null: mean **0.00**, max **0**; **0 of 100** shuffles reach ≥ 9.
- Empirical p < 0.01. The 6-block signal cannot be produced by random
  color arrangements with the observed palettes.

## Control 2 — decimal-only baseline (`decimal_baseline.py`, `decimal_baseline_report.py`)

Labels: 10 published census-like Form E positives vs 100 other Form E
negatives. Features per khipu (values only, no color/order/structure):
median, max, zero fraction of type-aware decoded L1 values.

- Fitted conjunction rule `max ≤ 184 & median ≤ 11 & zero_frac ≥ 0.10`
  (grid-searched in-sample, descriptive): **precision 0.192, recall 1.000**,
  accuracy 0.618 — tp=10, fp=42, fn=0, tn=58.
- Reference logistic on (log max, log median, zero_frac), class-weighted,
  hand-rolled numpy, in-sample: **precision 0.231, recall 0.900** —
  tp=9, fp=30, fn=1 (missed 1000271), accuracy 0.718.
- Values alone get perfect/near-perfect recall but 30–42 false positives:
  small magnitudes are common across Form E, not diagnostic of the census
  form. The structural features (color blocking, 2-level architecture) add
  the discriminating information.

## Control 3 — leave-one-site-out (`leave_one_site_out.py`)

- **Primary:** hold out all 6 Santa khipu; re-derive on the other 104 Form E.
  The upper-tail break persists without Santa: top non-Santa fractions are
  0.7091, 0.5902, 0.5455, then a gap down to 0.4545 — the 0.50 threshold
  still falls inside the clean gap (0.4545, 0.5455). Santa-free rule finds
  3 non-Santa census-like (1000121, 1000230, 1000533) and recovers
  **6 of 6** held-out Santa khipu.
- **Fallback** (fixed ≥ 0.50 rule, each site held out in turn):
  Santa 6/6, Ica 2/2, unknown-provenience 1/1, Pachacamac 0/1
  (1000315 recomputes to 0.4545 — see discrepancy note).

## Known discrepancy (reported, not hidden)

The recomputed 6-block fractions reproduce 9 of the 10 published
census-like quipu. **1000315 (Pachacamac)** computes to **0.4545** here vs
0.64 in census-search.md, so it falls just below the ≥ 0.50 threshold in
the current database. Eight candidate definitions were tested
(exact-6 runs, runs divisible by 6, floor(len/6), per-run caps, period-6
tiling, knotless exclusions); none reproduces all ten published values,
so the published per-quipu fractions appear to come from an inconsistent
or superseded computation. The *classification-relevant* facts are robust
under the documented definition used here: the two-population break holds
(gap (0.4545, 0.5455) vs published (0.41, 0.55)), the shuffled null is
empty, and the leave-one-site-out recovers 6/6 Santa. The 1000315
membership should be flagged to Charles as borderline, not asserted.

## Outputs

- `forme_6block.csv` — per-khipu 6-block fractions (110 Form E + 4 cross-form)
- `shuffled_null_results.json` — null distribution (100 shuffles)
- `decimal_baseline.csv` — per-khipu decoded-value features
- `decimal_baseline_report.json` — baseline precision/recall with counts
- `leave_one_site_out.json` — held-out recovery numbers
