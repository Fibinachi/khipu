# Khipu Document Types v1.1 — classification pipeline code

Python scripts that produced the v1.0 structural classification of 593 Andean
khipu (the CSVs in this deposit). Research cut 2026-10-13; scripts last
modified 2026-10-12.

## What each script does

- **decoder.py** — Type-aware knot decoder. Reads knot clusters from the
  `knot_cluster`/`knot` tables of an OKR-format SQLite database and decodes
  each cord's numeric value under Ascher & Ascher / Urton / OKR conventions:
  units from long-knot turns near the free end (L/SP/LL/BL by turn count,
  E/EE = 1, empty = 0), tens and up from single-knot counts. Returns
  (value, confidence, notes); confidence is `high` only for fully standard
  encodings, anything non-standard is flagged rather than forced.

- **classify.py** — Feature extraction and document-type classifier. For each
  non-funerary khipu it extracts structural + numerical features (cord counts
  by level, decoded-value distribution, zero/small-value fractions,
  subsidiary-parent rate, fixed-size color-group regularity) and applies the
  anchor-based rules: Santa khipu (1000270–1000275) anchor `census`, Inkawasi
  khipu (1000597–1000614) anchor `warehouse`; others get `census-like` /
  `warehouse-like` on 3+ diagnostic signals with at most one opposing signal,
  `unclassified` for mixed, weak, or absent signals. Nothing is forced into a
  category.

- **cluster_step1_features.py** — Extracts the 23-feature structural vector
  per khipu used for the unsupervised cross-check (structure, color palette
  and regularity, knot-type mix, decoded-value statistics), and pickles the
  feature rows.

- **cluster_step2_cluster.py** — Normalizes the features (log-transform of
  skewed counts, then z-scoring) and runs Ward hierarchical clustering plus
  k-means across k = 2…15, reporting silhouette scores and cluster sizes at
  each resolution.

- **cluster_step3_describe.py** — Characterizes the resulting clusters:
  per-cluster median feature values, geographic spread, overlap with the
  rule-based labels, and representative khipu.

## How to run

1. You need an OKR-format SQLite database with `khipu_main`, `cord`,
   `knot_cluster`, `knot`, and `ascher_cord_color` tables. Cord-level source
   data is **not** republished in this deposit; it lives in the Open Khipu
   Repository (OKR), the upstream database this classification was derived
   from. Point the `DB` / `sqlite3.connect(...)` paths in the scripts at
   your copy.
2. Run the scripts from inside this directory, so that `decoder.py` is
   importable (`classify.py` and `cluster_step1_features.py` do
   `from decoder import decode_cord`). With CPython, the script's own
   directory is on `sys.path` when run as `python classify.py` etc.
3. Requires: Python 3, `numpy`, `scipy`.
4. Pipeline order: `decoder.py` (library) → `classify.py` → then
   `cluster_step1_features.py` → `cluster_step2_cluster.py` →
   `cluster_step3_describe.py` for the unsupervised cross-check.

## Notes and known quirks

- `classify.py` caps decoding at the first 300 top-level cords per khipu
  for speed; feature definitions in the data dictionary reflect this.
- `classify.py` appends to `reclassification-2026-10-10.csv` in the
  author's workspace and skips already-classified IDs (resume behavior);
  adjust the output path before running.
- Absolute workspace paths (`/home/hatch/workspace/quipu-analysis/...`)
  appear in the scripts; replace with your own paths.
- The funerary-exclusion filter (Leymebamba/Condores provenance,
  funerary/mummy/burial notes) is inline in `classify.py` and
  `cluster_step1_features.py`.
