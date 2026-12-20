# Workstream: the 1000331 "scribal school" and the punctuation-marker question

**Date:** 2026-10-15 | **Analyst:** subagent workstream | **DB:** `~/workspace/quipu-analysis/okr-khipu.db`
**Scope:** five khipu — 1000331 (ref), 1000396 (Huaura Valley), 1000507 (Pachacamac), 1000321 (Radicati), 1000659 (Armatambo)

All quantitative claims below come from queries run in this session (scripts in this directory:
`scribal_school_analysis.py`, `highcut_compare.py`; outputs `five_khipu_body.json`,
`five_khipu_sections.json`, `symbol_family_candidates.json`, `symbol_family_strict.json`,
`highcut_compare.json`). Prior-session numbers are labeled as such. Decoding uses the
established type-aware decoder (`structural-spec/decoder.py`: L-turns=units, S-counts=tens+,
E/EE=1). Hierarchy from CORD_LEVEL, order from CORD_ORDINAL (per-level positions; subsidiaries
share the parent ordinal — see §1 caveat).

---

## 1. Marker verification — confirmed with major qualifications

Critical methodological finding first: **CORD_ORDINAL is per-level, not global.**
Subsidiaries repeat their parent's ordinal (e.g., 1000396: 221 cords but ordinals 1–168).
Prior marker counts were computed over all cords in ordinal order, so subsidiary cords
interleave arbitrarily at the parent position and inflate/artifact adjacency counts.
I recomputed everything two ways (all-cord for comparability, L1-only for the body).

### 1a. AB→BG adjacent pairs (the "compound terminator")

| Khipu | Prior (all-cord) | This session, all-cord | This session, L1-only |
|---|---|---|---|
| 1000331 | 13 | 13 | **13** |
| 1000396 | 6 | 6 | **2** |
| 1000507 | 1 | 1 | **1** |
| 1000321 | 0 | 0 | **0** |
| 1000659 | 1 | 1 | **1** |

1000396's "6 sections" collapse to 2 on the body — four of the six transitions involved
subsidiary cords. 1000331's 13 cuts are all L1 and robust.

### 1b. WWW triplets (overlapping runs of 3 consecutive W cords)

| Khipu | Prior | This session, all-cord | This session, L1-only |
|---|---|---|---|
| 1000331 | 5 | 5 | 5 |
| 1000396 | 4 | 4 | 5 |
| 1000507 | 8 | 8 | 8 |
| 1000321 | 667 | 666 | **2** |
| 1000659 | 2 | 2 | 2 |

**1000321's WWW signal is entirely subsidiary-driven** (770 of its 1227 cords are W,
overwhelmingly level-2). On the L1 body: 2 triplets. The "WWW triplet" marker is
essentially absent from 1000321's body.

### 1c. BG two-type knot split (E/Z-knotted vs L/S-knotted BG cords)

Presence of both idioms confirmed in all five — but the structural realization differs
radically (dominant knot type per BG cord; first color row):

| Khipu | n BG cords | Levels | E/Z | L/S | Knotless | Other |
|---|---|---|---|---|---|---|
| 1000331 | 13 | all L1 | 5 | 7 | 1 | 0 |
| 1000396 | 22 | 9×L1, 12×L2, 1×L3 | 4 | 11 | 5 | 2 (E/S) |
| 1000507 | 6 | 1×L1, 5×L2 | 1 | 5 | 0 | 0 |
| 1000321 | 123 | 7×L1, 113×L2, 3×L3 | 10 | 13 | **100** | 0 |
| 1000659 | 7 | all L1 | 1 | 5 | 1 | 0 |

Only 1000331 deploys the split as **knotted L1 section terminators**. In 1000321 the BG
mass is 100 knotless subsidiary cords — a different phenomenon wearing the same colors.
Corpus-wide recount: **7 khipu** carry both (BG,E,Z) and (BG,L,S) idioms (prior: 5/612;
adds 1000287 Nazca and 1000654 Armatambo — within the compound-color row-order variance
the prior work flagged; the qualitative rarity stands at ~1%).

### 1d. The two-mode section flag in 1000331 — confirmed and sharpened

Per-section BG terminator knot types (L1, official decoder), sections cut at the 13
AB→BG transitions (this session):

- Head section 0 (cords 0–21): no BG terminator
- Sections 1–4: BG = **E/Z** (figure-8, Z-twist)
- Sections 5–9, 11, 12: BG = **L/S** (long knot, S-twist)
- Section 10: BG cord **knotless**
- Final section 13 (single BG cord): E/Z

This replicates and sharpens triangulation.md Result 3 ("E/Z marks sections 1–4, L/S
marks 5–13"): the flag is binary and section-aligned, with one knotless terminator at
section 10. The knot type + twist of the terminator is a genuine binary section-mode flag.

**Corrections to the prior description:**
1. "Five khipu share three structural markers" → **downgraded**: they share the BG
   two-mode *vocabulary*; only 1000331 exhibits all three markers as *body punctuation*.
   1000321 exhibits effectively none on L1 (0 cuts, 2 WWW, knotless subsidiary BG mass).
2. 1000396's sectionalization is weak (2 L1 cuts, not 6).
3. Triangulation's "13 sections in 1000331, 4 in 1000396" → **14 segments/13 cuts** and
   **3 segments/2 cuts** on L1 (prior likely excluded edge fragments).
4. The BG-split rarity "5/612" → 7 in this run (adds 1000287, 1000654).

---

## 2. Type vs. school — VERDICT: SCHOOL (formatting convention orthogonal to type)

### 2a. The five bodies do not share a template

Body profiles (L1 cords, official decoder):

| Aspect | 1000331 | 1000396 | 1000507 | 1000321 | 1000659 |
|---|---|---|---|---|---|
| L1 cords / subsidiaries | 167 / 4 | 168 / 53 | 78 / 54 | 223 / 1004 | 53 / 3 |
| Max CORD_LEVEL | 2 | 3 | 2 | 3 | 2 |
| L1 value median / max | 2 / 201 | 4 / 72 | 0 / 61 | 1 / 73 | 0 / 1 |
| Zero fraction (L1) | 0.13 | 0.30 | 0.53 | 0.28 | 0.65 |
| Distinct L1 values | 14 | 30 | 12 | 15 | 2 |
| Palette size | 5 | 11 | 9 | 34 | 13 |
| Fixed-pair color-group frac | 0.30 | 0.17 | 0.11 | 0.09 | 0.21 |
| L1 AB→BG sectionalization | 13 crisp cuts | 2 cuts | 1 cut | 0 | 1 cut |
| Primary cord length (cm) | 163.5 | 81.5 | 85.0 | 72.0 | 57.0 |

Depth, subsidiary load, value scale, palette, grouping idiom, and sectionalization all
vary independently. 1000331 is flat and constant-valued; 1000396/1000507 are
subsidiary-heavy working ledgers; 1000321 is a 1227-cord filing cabinet; 1000659 is a
near-constant {0,1} string. **No shared body template → no new document type.**
All five sit in cluster 5 (deep_sparse_mixed = Type 4 "sparse working ledger"), but that
assignment is itself suspect for 1000321 (driven by subsidiary mass) and 1000331
(census-like values at 8× census cord count, 13-section template).

### 2b. The punctuation crosses body templates corpus-wide

AB→BG adjacent-pair presence by cluster (586 clustered khipu, this session):
- deep_hierarchical_grouped (Type 3): **10/76 = 13.2%**
- deep_sparse_mixed (Type 4): **22/172 = 12.8%**
- census_format_paired (Type 1): 7/250 = 2.8%
- large_value_flat (Type 2): 1/78 = 1.3%

The AB+BG terminator convention lives in Types 3 and 4 at equal rate and is rare in
Types 1–2. It is orthogonal to the type-defining axes (depth, value scale, grouping).
**It is a house-style/formatting marker, not a type marker.**

### 2c. Two tiers of convention

- **Broad tier (school):** AB+BG color terminator + WWW runs + the BG knot vocabulary
  (E/Z and L/S idioms). Shared across ≥40 khipu, spanning Types 3–4, sites from Huaura
  Valley to Pachacamac to Nazca to Armatambo. A central/south-coast scribal formatting
  school.
- **Narrow tier (office or single document):** the E/Z-vs-L/S *two-mode section flag*,
  deployed as knotted L1 terminators. Crisp only in 1000331. The other multi-cut khipu
  checked (1000538 Pisco: 12 cuts, S/Z+knotless terminators, 98.7% zeros; 1000648 Nazca:
  12 cuts, S/S terminators, regular 7-cord sections; 1000519 Pachacamac: 6 cuts, S/Z
  only) use the AB+BG color convention with *different, single-mode* knot idioms.
  The two-mode flag is currently a sample of one.

**Decision:** the shared punctuation defines a **scribal school**, not a document type.
Proposing a "punctuated/signed documents" type is rejected: the five members' bodies
span the existing type space, and the punctuation recurs across Types 3 and 4.

---

## 3. 1000331 and the constant-value / "symbol string" question

### 3a. 1000331's near-constant values — confirmed

Official decoder, 167 L1 cords, 0 undecodable:
**2→117, 0→21, 1→9, 4→6, 24→3, 101→2, 201→2, plus 7 singletons (42, 27, 14, 29, 3, 6, 8).**
70% of L1 cords read exactly 2; 80% of nonzero cords. Every section's median is 2
(§1d sections table: medians all 2 or 2.0 except the 1-cord tail). The "symbol candidate"
label is quantitatively sound.

### 3b. Corpus-wide constant-value family — exists, but is not a type

Scan of all khipu (≥10 L1, ≥8 decodable): 60 candidates with a dominant value; **7 strict**
(dom_frac ≥ 0.9 among nonzeros, palette ≥ 4, ≥8 nonzero):

| Khipu | L1 | Nonzero | Dom value (frac) | Palette | Cluster | Provenance |
|---|---|---|---|---|---|---|
| 1000452 | 12 | 12 | 1 (1.00) | 4 | census_format_paired | Chancay |
| 1000590 | 62 | 16 | 1 (1.00) | 6 | census_format_paired | Leipzig (unknown) |
| 1000635 | 87 | 17 | 1 (1.00) | 11 | deep_sparse_mixed | Incahuasi |
| 1000654 | 55 | 11 | 1 (1.00) | 9 | deep_sparse_mixed | Armatambo |
| 1000659 | 53 | 12 | 1 (1.00) | 13 | deep_sparse_mixed | Armatambo |
| 1000604 | 236 | 42 | 1 (0.95) | 6 | deep_sparse_mixed | Incahuasi |
| 1000637 | 59 | 13 | 1 (0.92) | 7 | deep_sparse_mixed | Incahuasi |

The family spans **two clusters, depths 1–4, five provenances, dominant values 1 (and
1000331's 2 at dom_frac 0.80, just below the strict bar)**. By the format-first rule —
type identity lives in the body template — "constant value + rich color" is a
*value-profile condition*, not a structural template. **No "Symbol String" type proposed.**

Notes on the family:
- The constant is overwhelmingly **1**, realized as single E (figure-8) knots — the
  standard Inca "1" (1000452: all 12 cords single-E). These read as presence/count-of-one
  registers, but that is a functional hypothesis, not a structural type.
- Degradation confound: a khipu that lost knots could fake a ones-profile. Physical
  examination (are surviving knots intact E-knots vs stubs?) is the decider; the DB
  cannot distinguish.
- Best same-site pair for future tag triangulation: **1000654 + 1000659 (both Armatambo,
  both constant-1, both carry the BG E/Z+L/S split)** — though 1000654 has 0 AB→BG cuts.
- 1000331 is **alone** in combining near-constant values + crisp repeated sectional
  punctuation + the two-mode terminator flag (n=1: a specimen, not a type).

---

## 4. Cluster assignments and composites

All five: cluster 5, `deep_sparse_mixed` (Type 4 "sparse working ledger"); old labels:
1000321/1000331/1000396 `unclassified`, 1000507/1000659 `census-like`.

- **1000321 — needs segmentation before typing.** No clean ordinal seam (first/second
  half palettes match: W/AB/MB both; subsidiary density 3.3→5.3, continuous), so it is
  one deep document, not two concatenated khipu — but the correct typing unit is the
  **L1-parent group** (223 groups, mean 4.3 subsidiaries, max 10), not the 1227-cord
  aggregate. Its cluster-5 assignment is an artifact of subsidiary mass. Remove from the
  punctuation set for body-level analysis.
- **1000396 — single document, no seam** (halves match in palette and sub-density).
  Weak 2-cut sectionalization (49/15/104-cord segments). Keep cluster 5.
- **1000331 — single repeated form, not a composite of different documents.** The 13
  sections are near-identical in color makeup (AB-majority + W + MB + 1 BG) and value
  profile (median 2 throughout) — reads as one template instantiated 13 times (a "pad
  of forms"), or one 13-section document. No segmentation needed; but note its Type-4
  assignment is uneasy (census-like values, 5-color palette, 30% pair grouping).
- **1000507, 1000659 — single documents**, no internal seams; cluster 5 stands.

---

## 5. Falsification — what would kill each proposal

**P1 (verdict): Punctuation = school, not type.**
Kill: an L1-only recount showing AB→BG terminators concentrated in a *single* cluster
(≥80% in one type) with near-absence elsewhere → the convention would be type-linked
after all. (Current: 13.2% T3 / 12.8% T4 — kills this kill.)

**P2: Two-tier convention (broad color school; narrow two-mode knot flag unique to 1000331).**
Kill (narrow tier): a second khipu with ≥3 L1 AB→BG cuts whose BG terminators split
E/Z vs L/S *by section* → the flag becomes an office/school trait, and the "unique to
1000331" claim falls (this would be evidence *for* the school at the knot level).

**P3: No "Symbol String" type (constant value = value profile, not template).**
Kill: ≥3 khipu sharing a full structural template — flat L1 body + repeated uniform
color sections + knotted BG terminators + near-constant nonzero values — across ≥2
provenances → propose the type ("Sectioned constant-value register").

**P4: 1000321 excluded from the punctuation set.**
Kill: L1-level AB→BG or WWW structure found under an alternative color-row or ordering
rule (e.g., ATTACH_POS instead of CORD_ORDINAL) → reinstate and re-examine.

**P5: The BG mode flag is semantic (section-mode), not decorative.**
Kill: in 1000331, show E/Z-terminated sections (1–4) vs L/S-terminated sections (5–12)
do *not* differ on any independent axis (color-role distribution, the 101/201 outlier
values' placement, subsidiary presence) → the flag may be scribal-idiosyncratic rather
than meaningful. Testable now: the outlier values (24, 27, 29, 42, 101, 201) — do they
respect the mode boundary?

**P6: Constant-1 family = presence registers (not degradation).**
Kill: physical re-examination finding the "1" knots are broken/stub knots, or finding
these khipu are funerary-associated → the family dissolves into taphonomy.

---

## 6. Bottom line for the survey

- **Type-vs-school: SCHOOL.** Shared punctuation (AB+BG terminator color convention,
  WWW runs, BG knot vocabulary) recurs across Type 3 and Type 4 bodies and does not
  predict any body template. Do not propose a new document type for the five.
- **1000331 stands alone** as the only khipu realizing the full system: 13 crisp
  L1 sections, near-constant value 2 (117/167 cords), and the E/Z-vs-L/S two-mode
  terminator flag (sections 1–4 E/Z; 5–9, 11, 12 L/S; §10 knotless). n=1 → specimen,
  not type.
- **Corrections banked:** 1000396 → 2 L1 cuts (not 6); 1000321 → effectively no body
  punctuation (0 L1 cuts, 2 L1 WWW; BG mass = 100 knotless L2 subsidiaries) — drop it
  from the punctuation set; BG-split rarity 7 khipu not 5 (adds 1000287 Nazca, 1000654
  Armatambo); triangulation section counts revised to 14 segments / 3 segments.
- **New lead:** 1000654 + 1000659 (Armatambo, same site, both constant-1, both BG-split)
  is the best same-provenance pair for the tag-triangulation the prior work called for.
- **Segmentation needed:** 1000321 must be typed at the L1-parent-group level, not as
  a 1227-cord whole.

## Files produced (this directory)

- `scribal_school_analysis.py` — bulk in-memory decode + body/section profiles + symbol-family scan
- `highcut_compare.py` — official-decoder comparison of all ≥3-cut khipu vs 1000331's template
- `five_khipu_body.json`, `five_khipu_sections.json` — per-khipu body + section profiles
- `symbol_family_candidates.json` (60), `symbol_family_strict.json` (7) — constant-value scan
- `highcut_compare.json` — 9 high-cut khipu vs 1000331 template comparison
- `scribal-school.md` — this report
