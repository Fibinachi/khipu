# Quality statement — Prescott classification of khipu document types, v1.1

## What this is

The **Prescott classification** of khipu document types: structural typing of
knotted-cord records by body structure (cord depth, grouping conventions,
value scale, color-group regularity). A structural classification of 593
Andean knotted-cord records (khipu) from the Open Khipu Repository (OKR),
assigning each a document type — census, census-like, warehouse,
warehouse-like, or deliberately unclassified — based on body structure
(depth, cord-grouping conventions, value scale, color-group regularity)
rather than header features. Primary-cord color, fiber, termination, and
beginning codes overlap across all types; the file-type signal lives in the
body.

Anchors: 6 published Santa census khipu (Medrano & Urton 2018; position-1 values decode to published constants 1000270→9, 1000271→4) and 18 Inkawasi warehouse khipu (Urton & Chu 2015).

## Classification method (the Prescott classification)

1. **Corpus definition.** 593 non-funerary khipu. 26 funerary/burial-context khipu excluded (binary categorical records, a different document type from quantitative administrative khipu; mixing them would contaminate the grammar). 17 blank stubs excluded from typing.
2. **Type-aware knot decoder** (Ascher & Ascher / Urton conventions): units from long-knot turns (L/SP/LL/BL → NUM_TURNS 2–9; E/EE → 1; empty → 0); tens and up from single-knot counts. Confidence is `high` only for fully standard encodings. Validated against published Santa values.
3. **Method corrections applied during the work:** cord order from CORD_ORDINAL (not CORD_ID); hierarchy from CORD_LEVEL, because PENDANT_FROM is set on every cord including level-1 (the earlier "subsidiary" analysis was built on a broken premise and was redone).
4. **Rules:** `census` = Santa anchor (high); `census-like` = 3+ census signals (fixed color groups, >70% values <20, shallow ≤2 levels, 15–60% zeros), ≤1 warehouse signal (medium); `warehouse` = Inkawasi anchor (high); `warehouse-like` = 3+ warehouse signals (deep ≥3 levels, values >1000, >20% subsidiary rate, Inkawasi provenance), ≤1 census signal (medium); `unclassified` = mixed, weak, or no diagnostic signals.
5. **Cross-check:** unsupervised hierarchical clustering (Ward, k=5) on z-scored structural features produced convergent families (census_format_paired n=250; large_value_flat n=78; deep_hierarchical_grouped n=76; deep_sparse_mixed n=172). The old two-bucket scheme had missed the large_value_flat family entirely.

## Results

| Type | n | Confidence |
|---|---|---|
| census | 6 | high (anchors) |
| census-like | 205 | medium |
| warehouse | 18 | high (anchors) |
| warehouse-like | 14 | medium |
| unclassified | 350 | 7 high / 75 medium / 268 low |

59% unclassified is intentional. The Prescott classification does not force khipu into categories; many show mixed signals (e.g. census-like color groups with warehouse-scale values), suggesting hybrid documents or undescribed types. Census-like specimens span Puruchuco, the south and central coast, and Nazca — the format was not Santa-specific.

## Incidents and limitations (stated plainly)

1. **Voided labels (2026-10-11).** A prior automated classification (`quipu-document-categories.csv`) was voided after a flawed knot decoder mislabeled 18 funerary khipu as "inventory". The classification was rebuilt from zero with the type-aware decoder. The voided file is not included in this deposit.
2. **Inkawasi units gap.** 100% of long knots on Inkawasi khipu (1,486 knots) have NULL NUM_TURNS in OKR, so units digits are unrecoverable from the database (published Urton–Chu values were read from the physical khipu). Warehouse labels rest on structure (depth, subsidiary rate, value scale), not full numbers. Across the corpus: 391/593 khipu have full turn data, 61 partial, 92 none, 49 have no long knots.
3. **Composite documents (2026-10-12).** Khipu 1000519 showed that one main cord can carry multiple distinct documents/schemas; segmentation must be by schema first. Whole-khipu labels in this deposit are therefore provisional for khipu containing multiple schema-homogeneous sections — the supplementary sections table flags these (`differs-from-whole`), and per-section typing supersedes the whole-khipu label there. A full per-section reclassification is future work.
4. **Medium-confidence inclusiveness.** The 205 census-like labels use inclusive thresholds and will contain false positives.
5. **Color regularity is computed on the first 300 top-level cords only** (performance cap).
6. **Provenance is sparse.** Many OKR records have no provenance; geographic claims rest on the subset that does.
7. **7 khipu have no cord/knot records at all; 19 have cords but no knots.**
8. **Letter cords are formatting, not writing.** A related finding: color tokens previously hypothesized as Quechua morphemes (the "Hangman" mappings) are document-level formatting — 96–99% are level-1 pendants, P(letter as subsidiary of content)=0.0037 vs null 0.50, no stacking. They do not encode language at any structural level.

## Reproducibility

The full v1.0 pipeline code is published in this deposit as
`khipu-v1.1-code.zip` (with README): `decoder.py` (type-aware knot decoder),
`classify.py` (feature extraction + the Prescott classification rules),
`cluster_step1_features.py`, `cluster_step2_cluster.py`,
`cluster_step3_describe.py` (unsupervised Ward/k-means cross-check). Run
from the bundle directory against an OKR-format SQLite database; see the
bundle README for paths and dependencies.

Upstream data: Open Khipu Repository. This deposit contains derived
classifications, not OKR's cord-level data; KHIPU_ID joins to OKR's `cord`,
`knot`, `khipu_main`, and `primary_cord` tables.

## What changed in v1.1

- Method named: the **Prescott classification** of khipu document types.
- Added `khipu-v1.1.sqlite` (tables `khipu`, `sections`, `funerary_excluded`;
  values identical to the v1.0 CSVs).
- Added Stata exports `khipu-v1.1.dta`, `khipu-v1.1-sections.dta`,
  `khipu-v1.1-funerary-excluded.dta` with variable labels.
- Added `khipu-v1.1-code.zip`: the classification pipeline code.
- Contact line added to the record description.
- CITATION.txt now carries the v1.0 DOI.
- No changes to the classifications themselves: v1.1 data are identical to
  v1.0.
