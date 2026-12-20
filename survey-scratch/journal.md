# Sequential Journal / Log — Verification & Extension (2026-10-15)

Workstream: verify and extend the journal-type candidacy from the Oct 11 hunt.
All numbers below are from SQL/Python checks run **in this session** against
`~/workspace/quipu-analysis/okr-khipu.db`. Oct 11 figures are cited only as
"prior finding" and were NOT re-used as evidence.

Method (per workstream rules):
- Hierarchy from `CORD_LEVEL`; sequence order from `CORD_ORDINAL` (within level).
  `PENDANT_FROM` never used. `ATTACH_POS` unusable (all 0 on L1).
- Type-aware knot decode, applied uniformly: L/LL/BL/SP → `NUM_TURNS` (units);
  S/E/EE → recorded `knot_value_type` place value, summed per cord. Spot-checked
  against `structural-spec/decoder.py:decode_cord` — identical on all standard
  cords. Two systematic cases where the uniform decode is preferred:
  (1) lone S-knot cords (decoder flags "S in units", scores 0; read here at the
  recorded place value, usually 10 — 75 cords on 1000501, 40 on 1000063);
  (2) inverted L-over-E stacks (summed: L turns + E). The lone-S=10 reading
  follows the database's own place assignment; rescaling to 1 would shrink but
  not restructure the value profiles.
- Dominant color per cord = `COLOR_CD_1` of the longest color segment in
  `ascher_cord_color` (handles wrapped/barber-pole cords).

## 1. Verified members (fresh checks)

### 1000368 — hierarchical journal (Dauelsberg, Arica; all-U-twist piece)
- L1: 252 cords (62% of 404). **12 white divider runs** with striking regularity:
  lengths 12,14,14,14,13,14 then 7,7,7,7,7,7 — i.e. six 14-white dividers, then six 7-white dividers.
- **12 entry blocks** between them, sizes 3–19 (mean 10.8), colors BS/DB.
- Full segment map (DIV = white run, BLK = entry block):
  - Regime A (×6): [14W | 3–6 BS entries] — entry values carried **on L1** (0–8)
  - Regime B (×6): [7W | 17–19 DB+BS entries] — L1 entries empty, values on **L2**
- Value locus: L1 92% zero (19 nonzero, max 11); L2 138 cords, 129 nonzero,
  values 1–4 (median 1); L3/L4 minor. L2 color palette (KB/BS/DB/W) matches the
  entry-block palette — the numeric content hangs under the entry framework.
- White-run cords: 123, median value 0 (a few ≤11). Dividers are structural, not records.
- Lag-1 autocorrelation on L1 values: r=0.14, n.s. (expected — L1 is the empty
  framework here; the sequential content is on L2, which has no global ordinal).
- Note: Oct 11 reported "13 entry blocks" from the flattened hex corpus; the
  level-aware OKR read gives 12 dividers + 12 blocks. Architecture confirmed;
  exact counts are corpus/segmentation-dependent.
- Verdict: **journal, HIGH confidence (structure)**. Two-regime single template
  (divider length 14→7, block size ~5→~18, value locus L1→L2, BS→DB+BS), not two
  documents — the DELIMITER[ENTRIES] schema is constant throughout, only
  parameters shift (scribe change or period break). Entry→value parent mapping
  not established (would need PENDANT_FROM, barred by method rule) — flagged open.

### 1000103 — flat journal, small counts (Peabody, Nazca)
- L1: 415 (77%). **53 white divider runs**, overwhelmingly length-3 triples
  (`W [LB×~5] WWW [LB×~5]…`, matching the prior description).
- **52 entry blocks**, sizes 1–6 (mean 5.0), LB-dominant (260 of 262 entry cords).
- L1 values 0–11, 36% nonzero; white cords median 0 (max 10). L2: 126 cords, minor (0–2).
- Lag-1: r=−0.03, n.s. — values too small/sparse (64% zeros) for the test to bite.
- Verdict: **journal, MEDIUM-HIGH** — textbook divider architecture; sequential-value
  signal absent but the test lacks power at this value scale.

### 1000183 — flat journal, reference specimen (Museo de Ica)
- L1: 557 (95%). **106 single-white dividers**; **107 entry blocks**, sizes 1–12
  (mean 4.2), YB-dominant (339) with BB/0G/FB accents.
- L1 values 0–104, 29% nonzero; white cords median 0 (max 38). L2: 29 cords, minor.
- Lag-1: **r=0.58, p<0.01 by permutation** — consecutive entries strongly dependent
  (runs/bursts of similar values). Order matters: this is a log, not a bag.
- Verdict: **journal, HIGH**.

### 1000501 — flat journal, dense event-driven log (Quai Branly, Huaca Perez Lima)
- L1: 395 (95%). **10 white dividers** (lengths 1,3,4×8); **11 entry blocks**,
  sizes 2–112 (mean 32.6), AB/MB/KB/GG.
- L1 values 0–47, **86% nonzero, median 5** — the densest journal; block sums
  30–880 with clustered high values = episodic/event-driven logging, not steady counts.
- White cords: median 1, max 30 — near-empty dividers.
- Lag-1: **r=0.74, p<0.01** — strongest sequential structure of the set.
- Verdict: **journal, HIGH**.

### 1000063 — flat journal, long entries, large values (Völkerkunde Berlin, Ica/Pisco)
- L1: 339 (95%). Only **31 color runs** in the whole khipu — extremely long runs.
  **4 white dividers of exactly 10**; **5 entry blocks**, sizes 29–80 (mean 59.8),
  B/HB/YB/CB.
- L1 values 0–703, 46% nonzero; white cords median 0 (max 51).
- Lag-1: **r=0.63, p<0.01**.
- Verdict: **journal, HIGH** — a "few long sections" style vs 1000183's "many short sections".

### 1000148 — probable journal with header block (Völkerkunde Berlin, Nazca) [NEW]
- L1: 219. **12 white runs of exactly 8**; 11 are perfectly empty dividers;
  the first (head of khipu) carries 7 large values (554, 320, 291, 262, 184, 170, 153).
- Reading: 20-cord header (12 B-valued + 8 W-valued) followed by 11 clean
  [8W divider | 8–12-entry] cycles. The 7 marked white cords do NOT match adjacent
  block sums (1934 vs 1092/712) — not section totals; header contents.
- Entry values 0–435 (median 12); lag-1 **r=0.48, p<0.01**.
- Verdict: **journal, MEDIUM** — 11/12 dividers textbook; the header anomaly is
  flagged, not fatal.

## 2. Cluster homes — journals hide in TWO types, not one

Cluster → type map (from khipu-clusters-2026-10-11.csv): 2=census_format_paired
(Type 1), 3=large_value_flat (Type 2), 4=deep_hierarchical_grouped (Type 3),
5=deep_sparse_mixed (Type 4).

| Khipu | Cluster | Type occupied |
|---|---|---|
| 1000368 | 5 deep_sparse_mixed | **Type 4** |
| 1000103 | 5 deep_sparse_mixed | **Type 4** |
| 1000183 | 5 deep_sparse_mixed | **Type 4** |
| 1000501 | 4 deep_hierarchical_grouped | **Type 3** |
| 1000063 | 4 deep_hierarchical_grouped | **Type 3** |
| 1000148 | 4 deep_hierarchical_grouped | **Type 3** |

The Oct 11 hypothesis ("journals hide inside Type 4") is **half right**: three
journals sit in Type 4 ("Sparse Working Ledger"), three in Type 3 ("Custodial
Warehouse Ledger"). The journal format is **orthogonal to the Type 1–4 axes**:
the clustering features (cord counts, depth, value scale) are blind to sequential
sectioning, so flat-but-large-value journals (1000501, 1000063, 1000148) were
swept into the "deep hierarchical" cluster on value profile, and the hierarchical
journal (1000368) into the "sparse" cluster on zero-rate. Typing by body
template recovers them; typing by cluster features buries them. This is direct
evidence that section-level architecture needs to be a first-class typing axis.

## 3. Structural definition — JOURNAL vs LEDGER

### The journal template (minimal)
A khipu is a **sequential journal** iff ALL of:
1. **Flat-or-framework hierarchy.** ≥85% of cords at L1 (flat journals), OR values
   concentrated at exactly one level under an empty L1 framework (1000368:
   L1 = dividers + entry slots, L2 = tallies). No L2+ branching records.
2. **Divider rhythm.** ≥3 runs of a single divider color (white in all 6 members),
   each run length ≥1, recurring along the L1 ordinal sequence. Divider lengths
   are stylized per khipu (1s: 1000183; 3s: 1000103; 7/14: 1000368; 8s: 1000148;
   10s: 1000063; 4s: 1000501).
3. **Value-free dividers.** Divider-cord values median 0 and max small relative
   to entry values (all members: divider med 0–1; cf. rejected candidates below
   where dividers carry the largest values).
4. **Entry blocks.** Maximal non-divider runs between dividers (≥2 blocks), each
   dominated by one entry color; **block lengths VARIABLE** (observed ranges:
   3–19, 1–6, 1–12, 2–112, 29–80, 8–12) — this kills the fixed-width-record
   alternative: a tabular format would show constant block length.
5. **Varying entry values.** Nonzero rate >15% on entry cords (or on the
   value-bearing level), value range spanning at least an order of magnitude
   within the khipu.
6. **No fixed N-cord color grouping.** The census/warehouse idiom (fixed 2-cord
   color groups, 62–66% consistency in Types 1/3) is absent; grouping is by
   *run*, not by *position*.

Supporting (not required): significant lag-1 autocorrelation of the entry-value
sequence vs. permutation null (1000183/1000501/1000063/1000148 positive;
1000103/1000368 underpowered / wrong level).

### Decision procedure: JOURNAL vs LEDGER (tabular)
For a khipu (segment composites by schema FIRST — whole-khipu labels on
multi-schema khipu are invalid):
1. Segment the L1 color sequence into maximal runs. Is there a recurring
   single-color divider (≥3 runs)? **No → not a journal** (consider Types 1–3).
2. Do divider cords carry values (median > 0 or max comparable to entries)?
   **Yes → not a journal** — the "dividers" are records (cf. 1000198, 1000565).
3. Are entry blocks fixed-length (CV of block sizes ≈ 0)? **Yes → tabular**
   (fixed-width records, Type 1/3 idiom). **No (variable) → journal**.
4. Is there fixed N-cord color grouping (positional fields)? **Yes → ledger**;
   **no → journal**.
5. Tie-break: lag-1 permutation test on entry values. Significant → journal;
   n.s. → inconclusive (small-value journals like 1000103 live here).

LEDGER (tabular) template for contrast: fixed N-cord color groups per entity
(N=2 in Types 1 & 3), positional fields within the group (position → field,
value scale stable by position), groups repeat uniformly along the cord;
no divider rhythm; hierarchy (Type 3) nests parties/commodities, not time.

### Negative control
1000270 (Santa census anchor): L1=54, only 2 white runs (lengths 3, 6 — and the
white cords carry values 176/15/17, i.e. records not dividers), color runs of
4–6 same-color cords = the grouped idiom. Fails journal tests 1–4 cleanly.
(Note: the cluster CSV places 1000270 in cluster 5 despite document-types.md
citing Santa quipu as Type 1 anchors — possible narrative/CSV inconsistency,
flagged, not resolved here.)

## 4. Hierarchical-sequential candidates — verdicts

Per the composite rule, these were examined for journal candidacy AND for
whether they need segmentation before any typing:

- **1000198** (UPenn; 105 L1 / 139 L2 / 16 L3): REJECTED as journal. White "dividers"
  carry values (median 4, max 406 — equal to entries); section values include
  repeating constants (24×6, 12×2, 9×6). Reads as a hierarchical ledger with
  alternating color sections, not a log. Sits in cluster 2 (census_format_paired).
  Typing it would require section-level segmentation first — not done here.
- **1000565** (MNA, Costa Sur; 108 L1 / 259 L2): REJECTED as journal. White cords
  median 1500, max 27470 — the largest values in the khipu. Large-value
  hierarchical document (Type 3 territory, where it clusters). No journal test passed.
- **1000612, 1000623** (Incahuasi): REJECTED — white medians 120 / 155.5, value-bearing
  dividers. Type 3 cluster; warehouse-candidate material, not logs.
- **1000586, 1000085, 1000622**: REJECTED — white dividers value-bearing
  (medians 5.5 / 4.0 / 10, maxima 231 / 226 / 40 with entry maxima to 2968).
- **1000259**: REJECTED — inverted (24/29 white cords nonzero, up to 367; entries max 13).
- **1000342, 1000375, 1000304**: REJECTED — no white dividers at all (different format family).
- **1000040**: REJECTED as clean journal — white cords show repeating round values
  (50×4, 10×4: a marker/totem idiom, not empty dividers); 80 L1, mostly size-1 blocks.
  Small/ambiguous; "condition not kind" (possible fragment).
- **1000170**: too small (20 L1) to type as a journal; clusters Type 1.
- **1000331**: excluded by design (constant values — the symbol candidate).

None of the rejected hierarchical candidates showed a within-khipu schema break
that would demand segmentation *for journal purposes* — they fail the journal
criteria at the whole-khipu level. (Whether 1000198/1000565 are themselves
composites is a separate typing question, out of scope.)

## 5. Confidence & falsification

**Type-level confidence: MEDIUM-HIGH.** Six members share an identical,
non-trivial architecture (stylized white divider runs + variable entry blocks +
value-free dividers + dominant entry color) across 4 museums / 3 provenances
(Nazca, Ica/Pisco, Lima, Arica, Costa Sur). Three show significant sequential
dependence; the architecture alone (divider regularity: 12×8-whites, 4×10-whites,
53×triples) is not a chance arrangement. This is a taught format — a fifth
document type (non-tabular: a log, not a table).

**What would kill the journal type** (falsification criteria):
1. **Divider-value collapse.** If re-examination shows the white "dividers" in
   the core members are value-bearing records (the test in §3.2), the sectioning
   reading dies. Currently passes 6/6 (1000148's head anomaly has a coherent
   header-block reading).
2. **Fixed-width redescription.** If entry-block lengths prove constant within
   each khipu (they are wildly variable: CV ≫ 0 everywhere), the "log" is really
   a fixed-record table with white field separators. Currently refuted by the
   observed block-length ranges.
3. **Order irrelevance.** If block/entry permutation leaves all statistics
   unchanged AND lag-1 is null in adequately-powered members, it's a bag of
   groups, not a time-ordered log. Currently 4/6 show significant sequentiality;
   1000103 is underpowered and 1000368's content level lacks a global ordinal —
   both are gaps, not refutations.
4. **Taphonomic artifact.** If the white cords prove to be later intrusive
   repairs/additions (physical examination), the rhythm is post-depositional.
   Not testable from the database — the one falsifier that needs a museum visit.
5. **Type 2 absorption.** If journals prove to be just Type 2 (bulk tally) with
   incidental color banding — refuted: Type 2 has *no* color grouping and no
   divider rhythm by spec; journals have both.

## 6. Deliverables & provenance notes
- Scripts: `survey-scratch/verify_journal.py` (member verification),
  `survey-scratch/screen_candidates.py` (12-candidate screen).
- Value maxima here differ from the Oct 11 report (e.g. 1000063: 703 vs 234;
  1000183: 104 vs 145; 1000103: 11 vs 6) — different corpus (OKR here, hex there)
  and level-aware vs flattened decoding. **Architecture claims are re-verified;
  value profiles are decode-dependent** and should always be recomputed, never quoted.
- South-coast weighting of journals (Nazca/Ica/Lima/Arica/Costa Sur) replicates
  the Oct 11 provenance observation and was not re-tested here.
