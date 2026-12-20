"""Build v1.1 artifacts from the exact v1.0 published CSVs.
- khipu-v1.1.sqlite: tables khipu, sections, funerary_excluded (values identical to CSVs)
- khipu-v1.1.dta, khipu-v1.1-sections.dta, khipu-v1.1-funerary-excluded.dta (Stata exports)
Run from ~/workspace/quipu-analysis/zenodo-v1.1/
"""
import csv
import sqlite3
import pandas as pd

BASE = '/home/hatch/workspace/quipu-analysis/zenodo-v1.1/'

SPECS = [
    ('khipu-v1.0-2026-10-13.csv', 'khipu', 'khipu-v1.1.dta'),
    ('khipu-v1.0-2026-10-13-sections.csv', 'sections', 'khipu-v1.1-sections.dta'),
    ('khipu-v1.0-2026-10-13-funerary-excluded.csv', 'funerary_excluded',
     'khipu-v1.1-funerary-excluded.dta'),
]

# Variable labels from the v1.0 data dictionary (Stata labels cap at 80 chars)
VAR_LABELS = {
    'KHIPU_ID': 'OKR khipu identifier (1000000-series); joins to OKR tables',
    'DOCUMENT_TYPE': 'Document-type label: census, census-like, warehouse, warehouse-like, unclassified',
    'CONFIDENCE': 'high (anchors), medium (3+ signals), low (weak/mixed signals)',
    'EVIDENCE_NOTES': 'Human-readable summary of signals behind the label',
    'CLUSTER_ID': 'Unsupervised cluster id (Ward linkage, k=5, z-scored features)',
    'CLUSTER_NAME': 'Cluster label',
    'PROVENANCE': 'Provenance as recorded in OKR khipu_main (often empty)',
    'REGION': 'Region as recorded in OKR khipu_main (often empty)',
    'N_CORDS': 'Total cords recorded for this khipu in OKR',
    'N_TOP_LEVEL': 'Cords at CORD_LEVEL 1 (pendants from primary cord)',
    'MAX_LEVEL': 'Deepest CORD_LEVEL present',
    'DECODE_RATE': 'Fraction of top-level cords (up to 300) decoded to numeric value',
    'HIGH_CONF_DECODE_RATE': 'Fraction decoded with high confidence (standard encodings only)',
    'N_UNDETERMINED': 'Top-level cords (up to 300) with no decodable value',
    'VAL_MIN': 'Smallest decoded top-level value (blank if none decoded)',
    'VAL_MEDIAN': 'Median decoded top-level value (blank if none decoded)',
    'VAL_MAX': 'Largest decoded top-level value (blank if none decoded)',
    'ZERO_PCT': 'Fraction of decoded values equal to zero',
    'SMALL_VALUE_PCT': 'Fraction of decoded values below 20 (census diagnostic)',
    'HAS_LARGE_VALUE': '1 if any decoded value exceeds 1000 (warehouse diagnostic)',
    'SUBSIDIARY_PARENT_RATE': 'Distinct level-2+ parents / top-level cords',
    'COLOR_GROUP_SIZE': 'Best-fit fixed color-group size (2-12), 0 if none found',
    'COLOR_GROUP_CONSISTENCY': 'Fraction of groups matching best-fit size with uniform color',
    'N_COLORS': 'Distinct compound colors among top-level cords (first 300)',
    'EXCLUSION_REASON': 'Reason for exclusion from structural analysis',
    'SECTION_NUM': '1-based section index within the khipu',
    'START_CORD': 'CORD_ORDINAL range start of the section',
    'END_CORD': 'CORD_ORDINAL range end of the section',
    'N_PENDANTS': 'Number of pendant cords in the section',
    'FORM_TYPE': 'Structural form type of the section',
    'BOUNDARY_TYPE': 'Boundary type of the section',
    'SIX_BLOCK_FRAC': 'Fraction in six-block pattern',
    'WHOLE_TYPE': 'Whole-khipu document type of the parent khipu',
    'NOTES': 'Notes on the section',
}

con = sqlite3.connect(BASE + 'khipu-v1.1.sqlite')
cur = con.cursor()

for csv_name, table, dta_name in SPECS:
    path = BASE + csv_name
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = list(reader)
    csv_n = len(rows)

    # SQLite: store everything as TEXT to keep values byte-identical to the CSVs
    cols = ', '.join(f'"{c}" TEXT' for c in header)
    cur.execute(f'DROP TABLE IF EXISTS "{table}"')
    cur.execute(f'CREATE TABLE "{table}" ({cols})')
    placeholders = ', '.join('?' * len(header))
    cur.executemany(f'INSERT INTO "{table}" VALUES ({placeholders})', rows)
    cur.execute(f'SELECT COUNT(*) FROM "{table}"')
    db_n = cur.fetchone()[0]
    assert db_n == csv_n, f'ROW MISMATCH {table}: csv={csv_n} db={db_n}'
    print(f'{table}: {db_n} rows OK (matches CSV)')

    # Stata export
    df = pd.read_csv(path, dtype=str, keep_default_na=False)
    labels = {c: VAR_LABELS.get(c, '')[:80] for c in df.columns}
    df.to_stata(BASE + dta_name, write_index=False, variable_labels=labels,
                version=118)
    print(f'{dta_name} written ({len(df)} rows, {len(df.columns)} cols)')

con.commit()

# Final verification: round-trip a sample value through sqlite
cur.execute('SELECT KHIPU_ID, DOCUMENT_TYPE, CONFIDENCE FROM khipu LIMIT 3')
print('sample:', cur.fetchall())
con.close()
print('DONE')
