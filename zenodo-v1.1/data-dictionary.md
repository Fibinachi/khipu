# Data dictionary — Khipu Document Types v1.0 (2026-10-13)

## Files in this deposit

| File | Contents |
|---|---|
| `khipu-v1.0-2026-10-13.csv` | Main table: one row per khipu (593 rows). Document-type label, confidence, evidence notes, unsupervised cluster assignment, provenance, and the structural features the classifier used. |
| `khipu-v1.0-2026-10-13-funerary-excluded.csv` | The 26 funerary/burial-context khipu excluded from the structural analysis, with exclusion reason. |
| `khipu-v1.0-2026-10-13-sections.csv` | Supplementary: 797 schema-homogeneous sections segmented within the corpus (see NOTES on section table below). |
| `khipu-v1.0-2026-10-13-data-dictionary.md` | This file. |
| `khipu-v1.0-2026-10-13-quality-statement.md` | Classification method, known incidents, limitations. |
| `CITATION.txt` | How to cite this dataset. |

Cord-level source data (individual cords, knots, colors) is **not** republished here. It lives in the Open Khipu Repository (OKR), the upstream database this classification was derived from. `KHIPU_ID` values are OKR identifiers and join directly to OKR's `cord`, `knot`, `khipu_main`, and `primary_cord` tables.

## Main table: `khipu-v1.0-2026-10-13.csv`

| Column | Type | Description |
|---|---|---|
| KHIPU_ID | integer | OKR khipu identifier (1000000-series). Joins to OKR `khipu_main`, `cord`, `knot`. |
| DOCUMENT_TYPE | string | Whole-khipu document-type label: `census`, `census-like`, `warehouse`, `warehouse-like`, or `unclassified`. See quality statement for definitions and the deliberately-unclassified policy. |
| CONFIDENCE | string | `high` (published anchors only), `medium` (3+ diagnostic signals), `low` (weak/mixed signals). |
| EVIDENCE_NOTES | string | Human-readable summary of the signals behind the label for this khipu. |
| CLUSTER_ID | integer | Unsupervised cluster (Ward linkage, k=5, on z-scored structural feature vectors; see `document-types.md` in the research notes). |
| CLUSTER_NAME | string | Cluster label: `census_format_paired` (250), `deep_sparse_mixed` (172), `deep_hierarchical_grouped` (76), `large_value_flat` (78), `blank_empty_stubs` (17). |
| PROVENANCE | string | Provenance as recorded in OKR `khipu_main` (often empty; see quality statement). |
| REGION | string | Region as recorded in OKR `khipu_main` (often empty). |
| N_CORDS | integer | Total cords recorded for this khipu in OKR. |
| N_TOP_LEVEL | integer | Cords at CORD_LEVEL 1 (pendants hanging from the primary cord). |
| MAX_LEVEL | integer | Deepest CORD_LEVEL present. Hierarchy is read from CORD_LEVEL; PENDANT_FROM is set on every cord including level-1 and is not a reliable hierarchy indicator. |
| DECODE_RATE | float | Fraction of top-level cords (up to 300) whose knots decoded to a numeric value under the type-aware decoder. |
| HIGH_CONF_DECODE_RATE | float | Fraction decoded with high confidence (fully standard encodings only). |
| N_UNDETERMINED | integer | Top-level cords (up to 300) with no decodable value. |
| VAL_MIN | integer | Smallest decoded top-level value (blank if none decoded). |
| VAL_MEDIAN | integer | Median decoded top-level value (blank if none decoded). |
| VAL_MAX | integer | Largest decoded top-level value (blank if none decoded). |
| ZERO_PCT | float | Fraction of decoded values equal to zero. |
| SMALL_VALUE_PCT | float | Fraction of decoded values below 20 (census diagnostic). |
| HAS_LARGE_VALUE | 0/1 | 1 if any decoded value exceeds 1000 (warehouse diagnostic). |
| SUBSIDIARY_PARENT_RATE | float | Distinct level-2+ parents ÷ top-level cords. |
| COLOR_GROUP_SIZE | integer | Best-fit fixed color-group size (2–12) among top-level cords, 0 if none found. |
| COLOR_GROUP_CONSISTENCY | float | Fraction of groups matching the best-fit size with uniform color (census diagnostic at size 2). Computed on the first 300 top-level cords. |
| N_COLORS | integer | Distinct compound colors among top-level cords (first 300). |

## Funerary exclusion table: `khipu-v1.0-2026-10-13-funerary-excluded.csv`

| Column | Description |
|---|---|
| KHIPU_ID | OKR identifier of the excluded khipu. |
| EXCLUSION_REASON | `funerary/burial context (binary categorical record, not quantitative administrative document); excluded from structural analysis`. 22 of the 26 are Leymebamba (Chachapoyas) burial-context khipu; the remaining 4 are 1000235, 1000366, 1000367, 1000648. |

## Sections table: `khipu-v1.0-2026-10-13-sections.csv` (supplementary)

Schema-homogeneous sections segmented within khipu. A 2026-10-12 finding (composite khipu 1000519) showed that one main cord can carry multiple distinct documents, so whole-khipu labels are provisional where a khipu contains multiple sections; per-section typing supersedes the whole-khipu label for composites.

| Column | Description |
|---|---|
| KHIPU_ID | OKR identifier. |
| SECTION_NUM | 1-based section index within the khipu. |
| START_CORD / END_CORD | CORD_ORDINAL range of the section. |
| N_PENDANTS | Pendant count in the section. |
| FORM_TYPE | Section form code from the segmentation pass: single-letter codes (A–F) describing the section's structural form. These are segmentation labels, not document-type labels; see NOTES below. |
| BOUNDARY_TYPE | How the section boundary was detected (e.g. START, color break). |
| N_COLORS | Distinct colors in the section. |
| SIX_BLOCK_FRAC | Fraction of the section in six-cord block structure. |
| WHOLE_TYPE | The whole-khipu form code for comparison. |
| NOTES | Annotator notes (e.g. `differs-from-whole(E)` flags sections whose form differs from the khipu's overall form — the composite signal). |

NOTES on the section table: FORM_TYPE codes (A–F) come from an earlier segmentation vocabulary and are **not** the same as the v1.0 DOCUMENT_TYPE labels (census/census-like/warehouse/warehouse-like/unclassified). They are included as supplementary segmentation evidence. The `differs-from-whole` notes are the empirical basis for the composite-document caveat in the quality statement.
