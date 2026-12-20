# Khipu Card Catalog

A library-card-catalog web app for the 619 khipu specimens.

## Serve it

From `~/workspace/quipu-analysis`:

```
python3 -m http.server 8471
```

Then open http://localhost:8471/khipu-catalog/

(file:// won't work — the app fetches catalog.json and the CSVs.)

## Layout

- **Drawers** = document types (Census Register, Custodial Warehouse Ledger,
  Bulk Tally, Sparse Working Ledger, Funerary, Blank/Stub, Unclassified)
- **Cards** = specimens (call number KH-xxxxxxx, provenance, museum, cords)
- **Card detail** = full catalog card + Spreadsheet tab (live CSV) +
  Reconstruction tab (placeholder until the SVG rendering press is built)

## Rebuild

```
python3 khipu-catalog/build_catalog.py        # regenerates catalog.json
python3 khipu-catalog/build_khipu_json.py     # regenerates data/{id}.json (render input)
python3 structural-spec/build_spreadsheets.py # regenerates spreadsheets/
```

## How the Reconstruction tab works

Pure client-side JavaScript (`render.js`, no build step):

1. `build_khipu_json.py` extracts per-khipu data once: cord hierarchy,
   Ascher colors, knot clusters (digit positions) with type/turns, and the
   decoder's value + confidence per cord.
2. When a card's Reconstruction tab opens, the app fetches `data/{id}.json`
   and `renderKhipu()` draws the SVG: main cord, pendants, subsidiaries,
   knot glyphs (S single, L long with turn coils, E figure-eight, TF tuft),
   value labels, amber dots on low-confidence decodes.

The drawing is schematic, not to scale: knot slots are digit positions,
cord lengths are uniform, and the color palette maps Ascher codes to
approximate fiber tones (see PALETTE in render.js). Two-tone cords render
as parallel strands; unknown colors as dashed gray.
