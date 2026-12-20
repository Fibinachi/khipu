# RULE BREAKERS gallery — build log (prep session 2026-10-15)

## What was built
- `rule-breakers/index.html` — the gallery, organized **by rule broken**. Dark theme,
  card grid; each breaker card carries: the rule, conformance evidence (n, rate,
  re-run this session), the violation with numbers, a verdict badge
  (KILLS / BOUNDS / EXTENDS / DATA-QUALITY), the strip SVG, khipu ID, provenance/museum,
  and a clearly-marked `SURVEY CROSS-LINK (pending)` placeholder for final assembly.
- `rule-breakers/strips/*.svg` — 12 strip visualizations (11 OKR + 1 KFG), following
  `structural-spec/make_*_strip.py` conventions: CORD_ORDINAL order left→right,
  bar height = type-aware decoded value, fill = COLOR_CD_1, deeper CORD_LEVEL offset
  right + narrower, hover tooltips, color-count legend. Special marks:
  1000522 (bar = tuft count; gold ▼ = file-final figure-eight), 1000514 (orange =
  cords with L-knots >9 turns), 1000144 (red dashed = zero/phantom slots),
  1000331 (gold = BG terminator cords), 1000344 (gray dashed = uncolored cords).
- `rule-breakers/checks.py` + `checks_results.json` — the in-session conformance
  re-runs (R1/R2R3/R4/R5 on 612 OKR + 66 KFG = 678 khipu). Method: hierarchy from
  CORD_LEVEL only, order from CORD_ORDINAL; PENDANT_FROM never used.
- `rule-breakers/make_strips.py` + `strip_meta.json` — strip generator (re-runnable).
- `rule-breakers/specimens.json` — per-specimen {rule, verdict, provenance, museum,
  museum_num, n_cords, strip, survey_link: PENDING}.
- Deleted `cabinet-of-curiosities/` per the reframed task (nothing had been built there
  yet — only the empty directory).

## Strip generation: 12/12 succeeded, 0 failures
1000111, 1000344, 1000522, 1000514, 1000144, 1000331, 1000310, 1000486, 1000489,
1000491, 1000651 (OKR), 2000655 (KFG). All SVGs XML-validated; mark counts verified
against DB queries (13 BG terminators, 53 zero slots, 6 hot cords, 23 uncolored, 1
file-final E). One speed note: per-cord `decode_cord` is ~17ms; fine at this scale.

## Per-rule conformance results (all re-run 2026-10-15)
| Rule | OKR | KFG | Verdict |
|---|---|---|---|
| R1 one primary cord | 604/612 raw rows (98.7%); **612/612 distinct PCORD_ID (100%)** | 66/66 (100%) | 8 khipu have 2–3 `primary_cord` rows — all **exact duplicates** (1 distinct PCORD_ID each): 1000010, 1000110 (×2); 1000111–1000115, 1000555 (×3). DATA-QUALITY artifact; rule holds. Headlines the gallery. |
| R2/R3 pendant-L1 / no subsidiary on primary (level-chain integrity) | 612/612 (100%) | 66/66 (100%) | No breakers. 25 OKR khipu have negative-level top cords; 0 KFG; none have level-0. |
| R4 every cord has a color | 424/612 fully colored (69.3%) | 66/66 (100%) | **Probabilistic.** 188/612 OKR khipu (30.7%) have ≥1 uncolored/unknown cord; 1,628/54,403 cords (3.0%); median 2/khipu; 48 khipu ≥5; 27 ≥10; max 195 (1000088). Specimen 1000344: 23/319 (7.2%). BOUNDS. |
| R5 ≥1 knotted cord | 593/612 (96.9%) | 65/66 (98.5%) | 19 OKR khipu have zero knot-table rows, but spot checks (1000196, 1000065) show notes describing knots → transcription gaps. One TRUE breaker: KH0655/2000655 — 2 cords, 0 knots, both KNOT_VALUE=0 (white, one red-banded). BOUNDS to non-empty documents. |
| Decimal positional (S=tens+, L=units 2–9, E=ones) | exceptions below | — | 1000522: **128 tuft knots** on 82/95 cords + 1 lone E — unary tally, non-decimal. **KILLS universality.** 1000491: 27/27 knots figure-eight only (unary variant; BOUNDS, data-quality caveat). 1000486 (30/37 untyped) + 1000489 (54/54 untyped): DATA-QUALITY. 1000310: 264 S/L/E knots, **0 axis records**; 1000651: 30/56 axes missing: DATA-QUALITY. **Correction:** only 1000486/1000489/1000491 are B/3453 (B/3453C/B/D); 1000310 = G3304 Munich, 1000651 = 35269 Armatambo — the work-order label was wrong for 2 of 5. |
| Long-knot digit roles (2–9 turns) | 1 exception | — | 1000514: **8 L-knots >9 turns** (10×5, 11×1, 12×2, on 6 cords) + SP×49, BL×2, EE×5 mix. BOUNDS (maker/school variant). |
| Zero as absence | holds | — | 1000144: fixed **6-slot color template** (LC→BS-W→B-W→G0→MB→0D/W cycle verified across groups 3–9); 53/101 L1 positions decode to zero — empty slots = zero morphemes. **EXTENDS** the rule (zero is positional), does not break it. |
| "EOF is physical, no terminators" (document-types.md) | 2 cases | — | 1000522: sole E knot on cord **95 of 95** (direction Z) — file-final terminator candidate. 1000331: **13/13 BG cords preceded by AB** (9/13 by AB–AB), carrying terminal E/L knots — section terminators of a scribal school. Rule **BOUNDED**: file EOF is physical in general; section terminators exist; one doc type uses a file-final figure-eight. |
| R6 top-cord tree | — | — | **RETIRED** — failed as stated; listed in the gallery footer so nobody re-tests it. |

## What's left for final assembly
1. **Survey cross-links**: every breaker card has a `SURVEY CROSS-LINK (pending)` placeholder
   (also `<!-- SURVEY-LINK: ... -->` HTML comments). Fill when the 5-workstream type survey
   delivers verdicts — prime candidates: 1000522 tufted unary tally (DEC+EOF), 1000491
   unary figure-eight, 1000331 scribal school, 1000514 mixed-knot hand, 1000144 template
   slots, 2000655 empty/fragment class.
2. **No re-verification needed** for the numbers above — all from this session's queries
   (`checks.py`, `checks_results.json`); keep that file with the build.
3. **Optional**: 1000522 appears in two sections (DEC + EOF) reusing one strip — deliberate;
   at assembly decide whether to keep the duplicate or cross-reference.
4. R6 stays retired; do not gallery it as a live rule.
