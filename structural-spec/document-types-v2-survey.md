# Khipu Document Types v2 — The Non-Spreadsheet Survey

**Date:** 2026-10-15
**Corpus:** 619 OKR khipu + 66 KFG khipu = 685 administrative-context khipu; 24 funerary-context khipu analyzed as a separate corpus (see `funerary-narrative-survey.md`).
**Parent document:** `document-types.md` (2026-10-11) defined Types 1–4, all tabular/spreadsheet-like. This survey asks Charles's question directly: **are there khipu left that are not spreadsheets?**
**Method:** seven parallel workstreams, each running fresh queries against `okr-khipu.db` / `kfg-khipu.db` in-session (no inherited numbers quoted as fact). Format-first: types defined by structural template (depth, grouping, value profile, color idiom), not imagined content. Hierarchy from `CORD_LEVEL`, order from `CORD_ORDINAL`, never `PENDANT_FROM`. Type-aware knot decoding (L-turns = units, S-counts = tens+). Composites segmented by schema before typing. Confidence per type + falsification criteria. This file appends; `document-types.md` and all other existing files are untouched.

**Numbering note:** the workstreams used different internal numbers as they worked. Final numbering below is in discovery order: Type 5 = Sequential Journal, Type 6 = Unary Tally Sheet, Type 7 = Flat Grid Register (provisional), Type 8 = Small-value rider ledger (provisional). The 1000331 symbol string stays unnumbered (n=1 singleton candidate, not a type).

---

## (a) Direct answer: yes — non-spreadsheets exist, and one replicates across two independent corpora

| # | Proposed type | Members | Corpora | Confidence |
|---|---|---|---|---|
| 5 | **Sequential Journal** — flat, delimiter-sectioned entry log; order matters | 6 OKR + 6 KFG = 12 | OKR + KFG (independent) | **HIGH** |
| 6 | **Unary Tally Sheet** — unit marks only, no decimal positions | 1000522 + 1000491 | OKR | MEDIUM-HIGH (exemplar) / MEDIUM (family) |
| 7 | **Flat Grid Register** — depth-1 fixed-slot blocks, empty slots as zeros | 1000344 (n=1) | OKR | MEDIUM-LOW (provisional) |
| 8 | **Small-value rider ledger** — Type-3 custodial structure at Type-1 value scale | 10 KFG | KFG | MEDIUM-LOW (provisional) |
| — | **Symbol string** (1000331) — near-constant values, information in color sequence | n=1 | OKR | Singleton candidate, unnumbered |

The journal is the headline: twelve members, two independent corpora (OKR south coast + KFG), identical non-trivial architecture (recurring value-free divider runs partitioning variable-length entry blocks; lag-1 autocorrelation significant — these are logs, not bags). Three of the six OKR journals were hiding inside Type 4 "Sparse Working Ledger" and three inside Type 3 — the Type 1–4 clustering axes (depth, value scale) are blind to sequential sectioning, so **section architecture must become a first-class typing axis**.

The four original types stand for the administrative bulk, with Type 4 partially dissolving: of its 172 members, ~17% resolve out (journals, symbol string, decode-failure artifacts, near-blank entry artifacts) and 82.6% remain "condition, not kind."

Separately, the funerary corpus (n=24) runs a **different grammar, not a broken one**: batch-robust s-twist figure-eight enrichment (z=+19.6) plus a cross-khipu AB:Es/W:Es marker-sign layer reads as a small register code (linguistic: MEDIUM); divider sectioning with lag-1 runs reads journal-consistent but deeper and schema-free (narrative: MEDIUM-LOW). A live third alternative — mortuary administration ("inventory of the dead") — was not distinguished by any check. Full battery in `funerary-narrative-survey.md`.

---

## (b) New types — structural definitions, members, checks, confidence, falsification

### Type 5 — Sequential Journal (confidence: HIGH)

**Structural template (all six required):**
1. Flat (≥85% of cords at L1) *or* empty-L1 framework with values at exactly one level (1000368: L1 92% zero, values on L2);
2. ≥3 recurring single-color (usually white) divider runs, stylized per khipu (triples, octuples, decuples, 14/7 alternating);
3. Dividers value-free (median 0);
4. Entry blocks of **variable** length between dividers (observed 1–112; variability kills the fixed-width-record alternative);
5. Varying entry values (nonzero >15%);
6. No fixed N-cord color grouping.

**Decision procedure vs LEDGER** (fixed N-cord groups, positional fields, uniform repetition): divider recurrence → divider emptiness → block-length variability (CV≈0 = tabular) → positional grouping → lag-1 permutation tie-break. Negative control: Santa census 1000270 fails journal tests 1–4 cleanly.

**Members (OKR, verified in-session):** 1000183 (557 L1, 106 single-white dividers, 107 YB-dominant blocks of mean 4.2 entries, values 0–104, lag-1 r=0.58, p<0.01); 1000501 (395 L1, 10 mostly-length-4 white dividers, 11 dense blocks of 2–112 entries, block sums 30–880 = event-burst logging, lag-1 r=0.74); 1000063 (339 L1, 4 dividers of exactly 10, 5 long blocks of 29–80 entries, values 0–703, lag-1 r=0.63 — a "few long sections" style); 1000368 (hierarchical journal: 252 L1 empty framework + 12 dividers of striking regularity — six 14-whites then six 7-whites — + 12 entry blocks of 3–19, values 1–4 on L2; two regimes, one template, typed as a single two-regime journal, not a composite); 1000103 (415 L1, 53 dividers mostly white triples, 52 LB blocks of ~5, values 0–11); 1000148 (new 6th member: 219 L1, 12 white runs of exactly 8 — 11 perfectly empty dividers + one 20-cord header block, lag-1 r=0.48 significant; the header-block reading as section totals was tested and rejected).

**Members (KFG, independent replication):** KH0698 (flagship: PB delimiter, 58 sections × ~8 W entries, 517 cords), KH0009 (cycling GG/MB/YB delimiters, 42 sections), KH0677, KH0693, KH0694, KH0702. Same architecture, different delimiter colors. Caveat: dividers are blank markers in KH0698/KH0677 but valued in the others.

**Prior homes:** 1000368/1000103/1000183 sat in cluster 5 (Type 4); 1000501/1000063/1000148 sat in cluster 4 (Type 3). The journal format is orthogonal to the Type 1–4 axes.

**Falsification:** (1) dividers prove value-bearing in core members; (2) block lengths prove constant (currently wildly variable — refuted); (3) entry order proves irrelevant under adequate power; (4) white cords prove taphonomic intrusions (needs museum visit — the one DB-untestable falsifier); (5) absorption into Type 2 (refuted: Type 2 has no color grouping by spec).

**Rejected journal candidates (collapsed):** 1000198, 1000565, 1000612, 1000623 ("hierarchical sequential" — white "dividers" are value-bearing, medians 4/1500/120/155.5; read as hierarchical ledgers, no segmentation needed); 1000586, 1000085, 1000622, 1000259 (value-bearing or inverted white); 1000342/1000375/1000304 (no dividers at all); 1000040 (ambiguous small, repeating round white values 50×4/10×4 = marker idiom — "condition not kind"); 1000170 (too small); 1000331 (constant values — symbol candidate, not a log).

### Type 6 — Unary Tally Sheet (confidence: MEDIUM-HIGH exemplar / MEDIUM family)

**Structural template:** flat; unit marks only — tuft (TF) knots, repeated figure-eights, or untyped size-class knots; value = mark count per cord (observed 0–6); **no decimal positions**; no S/L/E positional system.

**Members:** 1000522 (exemplar — unique in corpus: all 128 TF/tuft knots; 95 flat cords; final cord 95/95 carries a lone figure-eight = the first logical EOF/terminator in the corpus, bounding the "EOF is physical" rule); 1000491 (unary variant: 27/27 cords figure-eight only).

**Adjudicated non-members:** 1000486, 1000489, 1000310, 1000651 — their knots are untyped/missing axis records (data-quality), not truly unary. The curiosities stream initially joined three of them; the rule-breakers stream's knot-table evidence (1000486: 30/37 untyped; 1000489: 54/54 untyped; 1000310: 264 S/L/E knots with 0 axis records; 1000651: 30/56 axes missing) settles it: unclassifiable from the DB, not family members. Correction for the record: only 3 of the 5 are B/3453 (1000486/1000489/1000491 = B/3453C/B/D); 1000310 = G3304 Munich, 1000651 = Armatambo 35269.

**Falsification:** a second tuft-knot khipu with decimal structure; 1000522's tufts proving decorative; 1000491's E-knots proving positional ones.

### Type 7 — Flat Grid Register (confidence: MEDIUM-LOW, provisional, n=1)

**Structural template:** depth exactly 1 (319/319 cords L1); fixed 15-slot blocks with empty slots as zeros (the template/zero-morpheme idiom, shared with 1000144); precise non-round values (median 22, max 1575); 59% compound cords; color template drifting between parts — possibly 2–3 concatenated sub-sheets.

**Member:** 1000344 (Paris "rectangular table," Quai Branly 71.1930.19.470, no provenance). KFG scan found no second member (15 all-L1 KFG khipu tested for color cycles — all monochrome or irregular).

**Falsification:** blind re-segmentation recovering fixed-width records of a known type; a second member with a different template (kills the "grid" reading).

### Type 8 — Small-value rider ledger (confidence: MEDIUM-LOW, provisional, KFG-only)

**Structural template:** Type 3's custodial *structure* (depth 3–4, subsidiary rate 0.29–0.73, rider color contrast 0.68–0.88 — at or above OKR Type 3's 0.69) at Type 1's *value scale* (medians 2–15, max ≤139).

**Members (KFG):** KH0600, KH0665 (259 subsidiaries, 73% rate), KH0633, KH0634, KH0635, KH0682, KH0689, KH0002 (+2 leans).

**Falsification:** single-lot provenance for all ten; contrast proving transcription artifact; a re-decode restoring warehouse scale (tested — positional medians stay small). If it collapses, it collapses into Type 3 as a small-lot boundary case, not into Types 1/2.

### Unnumbered singleton candidate — 1000331 "symbol string" (NOT a type)

114/141 knotted L1 cords carry exactly one L knot, 80% with exactly 2 turns (values near-constant, median 2 in every section); information is in the 5-color sequence (112 color runs); 13 uniform sections read as one repeated form ("pad of forms"). The scribal-school stream (corpus-wide constant-value screen: 7 strict members spanning clusters 2 & 5, depths 1–4, five provenances — a value-profile condition, not a template) and the sparse stream (no second member found) agree it is n=1. **Held as a singleton candidate awaiting a second member; falsified as a type until one is found** (falsifier for candidacy: runs-test on the color order, or a same-template second khipu).

---

## (c) Collapsed candidates — where the curiosities went

| Specimen | Verdict | Detail |
|---|---|---|
| 1000514 | → **Type 3** | Depth 3, 75.5% subsidiary contrast (above custodial baseline). Weirdness is a knot-vocabulary idiom (49 SP + 5 EE + 2 BL, 8 L-knots at 10–12 turns), not a type. 133/167 cords fail standard decoding. Medium. |
| 1000096 | → **Type 4, one document** | Schema uniform across four marker-bounded sections (markers = internal divisions, not document boundaries). Subsidiary contrast 46.6% kills the Type-3 reading; 82.5% zeros. Medium. |
| 1000144 | → **Type 3** | Depth 3, color-grouped, max 11544. Phantom positions = template/zero-morpheme idiom; **extends** the zero-as-absence rule (zero is positional). Medium-high. |
| 1000029/1000034/1000345/1000361 | → **Type 4** (as clustered) | Shared U-twist is not a marker (see below). Medium. |
| 1000608 (Aji) | → **condition, not kind** (likely pedagogical) | Twin 1000609's recorder note: addition/subtraction lessons; 47/82 cords NULL-turn L knots (values never entered — do not type until recovered). Falsifiable by physical turn recovery + testing the ±15 progression. Medium. |
| 1000588 | → **Type-1 family** (dividers = school habit) | NUM_TURNS NULL on every knot (decode-failure artifact explained its Type-4 membership; true blank rate 14.3%). 24 MB divider runs delimit 24 white sections, all present as recorded — **prior seven-cord restoration retired** (it inserted cords, swapped ordinals 162/163, never closed the 195/196 contradiction). "Dividers = category labels" falsified: ten 9-cord records share one schema → dividers are record separators. Composite: main body (ords 1–135) + tail addendum (136–189). Divider idiom attested in SCH11 co-members 1000312, 1000544 — school convention, not a kind. |
| 1000331 school (5 khipu) | → **school, not type** | Bodies differ on every template axis (depth 2–3, subsidiaries 3–1004, medians 0–4, palettes 5–34). Punctuation orthogonal to type (AB+BG terminators in Types 3 & 4 equally, rarely 1–2). Corrected counts: CORD_ORDINAL is per-level, so prior all-cord adjacency was inflated (1000396 AB→BG 6→2; 1000321's "667 WWW" entirely subsidiary-driven — **1000321 dropped from the punctuation set**). Two tiers: broad color-punctuation school (≥40 khipu, central/south coast) vs the E/Z-vs-L/S two-mode section flag, crisp only in 1000331. Lead preserved: 1000654+1000659 (both Armatambo, constant-1, BG split) best same-provenance pair for tag triangulation. |
| Sparse 172 | → 82.6% **condition, not kind** | 142/172 stay genuinely sparse tabular (deep ones ≈ degraded Type 3, flat ones ≈ degraded Type 1 or working documents). Resolved out: 8 journal-candidate-list overlaps (3 confirmed journals: 1000103/1000183/1000368; 5 rejected by the journal stream — see reconciliation note), 1 symbol-string singleton (1000331), 13 decode-failure transcription artifacts (NUM_TURNS missing on ~all knots — unclassifiable from DB), 10 near-blank entry artifacts (≈ the 17 Dallas stubs). |
| 1000111 (R1 apparent breaker) | → **data-quality** | 8 khipu show 2–3 `primary_cord` rows; all are exact duplicates. R1 holds at 612/612 distinct + 66/66 KFG. |
| 2000655 (R5 breaker) | → **true empty document** | 2 cords, 0 knots. Bounds R5 to non-empty documents; not a type. |

**Reconciliation note (journal overlap):** the sparse stream's "8 journal overlaps" counts membership in the Oct-11 *candidate* list, not confirmed journals. Confirmed journals among them: 1000103, 1000183, 1000368. The other five (1000040, 1000259, 1000342, 1000331, 1000586) were rejected by the journal workstream's decision procedure — plus a decode-failure flag on 1000586 (100% of L/E knots lack NUM_TURNS; its MI candidacy stands but its value sequence is unreliable).

---

## Cross-cutting corrections (method and data findings from this survey)

1. **U-twist is an Ascher data-entry batch artifact.** 112 khipu at 100% U-twist, 111/112 with AS `orig_inv` prefix, spanning all four prior clusters. Treat `U` as missing data everywhere. Consequence: "u-twist exclusivity" as a funerary genre flag does NOT survive — but the funerary **s-twist figure-eight enrichment does** (z=+19.6 corpus-wide; 3.1× within the UR transcription batch), so the genre flag is s-twist-E enrichment, not u-twist exclusivity.
2. **NUM_TURNS gaps are a first-class confound.** 13 sparse khipu (≈7.6%) are unclassifiable from the DB on values; 1000588's Type-4 membership was entirely this artifact. Any value-profile claim on such khipu is suspended pending physical re-examination.
3. **Type-aware vs positional decode diverge on 16.3% of knotted cords** (KFG validation against transcriber ALT_VALUEs). Only one classification flipped (KH0005, T1 vs T2). Value maxima are decode-dependent — always recompute; architecture claims are the stable layer.
4. **R6 (top-cord tree) is retired** — failed as stated; footer-only, do not re-test.
5. **"EOF is physical, no terminators" is bounded, not wrong.** 1000522's file-final lone figure-eight (cord 95/95) and 1000331's 13/13 AB→BG section terminators show terminators exist at file and section level. The rule holds for the admin bulk; it is wrong as a universal.
6. **R4 is probabilistic:** 69.3% of khipu fully colored; 30.7% carry ≥1 uncolored cord (3.0% of cords). Uncolored ≠ untyped — usually local, not structural.
7. **KFG has no Type 3 at all** (0/66); its Incahuasi batch (KH0653–KH0663) is all smalls/fragments. Warehouse provenance ≠ warehouse ledgers, again.

## Revised corpus map (administrative)

| Type | n (OKR) | n (KFG) | Status |
|---|---|---|---|
| 1 Census Register | 250 | 10 | holds (KFG "wide" specimens 63–206 L1 match Santa-anchor template) |
| 2 Bulk Tally | 78 | 9 | holds |
| 3 Custodial Warehouse Ledger | 76 (+1000514, +1000144) | 0 | holds, slightly grown |
| 4 Sparse Working Ledger | 172 − ~30 resolved | 3 | partially dissolves; remainder = condition |
| 5 Sequential Journal | 6 | 6 | **new, HIGH** |
| 6 Unary Tally Sheet | 2 | 0 | **new, MEDIUM-HIGH/MEDIUM** |
| 7 Flat Grid Register | 1 | 0 | **provisional, MEDIUM-LOW** |
| 8 Small-value rider ledger | 0 | 10 | **provisional, MEDIUM-LOW** |
| Composites (multi-document) | several (1000368: no — single two-regime journal; KH0675: 5-document; KH0674, KH0667) | 3 | segment before typing |
| Unclassifiable (decode-failure) | 13+ | 1 (KH0676, encoding-chaotic — needs physical re-exam) | data condition |
| Fragments/blank | 17 stubs + 10 near-blank | 13 | entry artifacts |

## Companion deliverables (ship with this survey)

- **Rule-breakers gallery** (`../rule-breakers/index.html`): 12 strip visualizations organized by rule broken (R1–R5, decimal, long-knot roles, zero-as-absence, EOF-terminators), each card with rule, in-session conformance evidence (678 khipu), violation with numbers, and KILLS/BOUNDS/EXTENDS/DATA-QUALITY verdict. R6 retired to footer.
- **Funerary narrative/linguistic survey** (`funerary-narrative-survey.md`): corpus n=24 (22 FUNERARY_IDS + 1000235 Maranga + 1000648 Nazca burial); grammar battery — R4 asymmetry 29.2% vs 73.7% admin; s-twist-E enrichment batch-robust; AB:Es/W:Es marker layer (131/49 tokens, interior-distributed, no red adjacency); divider runs 2× admin but weaker fixed grouping; decimal intact at 99.0%; Quechua battery null (no 2× pops). Verdicts: narrative MEDIUM-LOW, linguistic MEDIUM (small register code, not vocabulary), mortuary-administration live alternative. Five specimen strips in `funerary-strips/`.
- **Workstream scratch:** `../survey-scratch/` (journal.md, curiosities.md, kfg.md, scribal-school.md, sparse-588.md + scripts/CSVs/JSONs). Nothing in `structural-spec/` was rewritten; all prior files intact.

## Dated notes / open questions (2026-10-15)

- **1000270 inconsistency (unresolved):** the cluster CSV places Santa anchor 1000270 in cluster 5, while `document-types.md` cites Santa quipu as Type 1 anchors. Narrative/CSV mismatch — needs reconciliation before the Santa-anchored Type 1 spec is quoted against cluster membership.
- **1000368 entry→value mapping** left open (would need PENDANT_FROM, barred by method rule). The two-regime typing does not depend on it.
- **Fiber is a data gap, not evidence:** OKR does not record fiber species per cord; the camelid-wool/narrative literature link is untestable here. Collata-style encodings are invisible to this entire survey.
- **1000608/1000609:** physical NUM_TURNS recovery would test the pedagogical reading (±15 progression on cords 35–79).
- **Decode caveat travels with every value claim** in this file: architecture (dividers, grouping, levels) is the stable layer; value maxima are decode-dependent.
- **Strongest non-spreadsheet candidate overall: the Sequential Journal** — 12 members, two independent corpora, taught-format signatures (stylized divider runs: 53 triples, 12 octuples, 4 decuples, 14/7 alternation), order-dependence statistically established, negative control clean.
