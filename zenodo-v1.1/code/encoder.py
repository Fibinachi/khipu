"""Census-khipu encoder: exact inverse of decoder.py.

Implements the Santa-Valley census grammar as a generative procedure:

  - color is the key   (cord color labels the entity; all cords in a
                        person/household record share the group's color)
  - knots are the value (decimal positional notation per Ascher & Ascher /
                        Urton / OKR conventions, exactly as decoder.py reads)
  - cord level is nesting depth (level-1 pendants = record fields;
                        level-2 subsidiaries = itemized detail)
  - cord groups are arrays (fixed N-cord records per entity; in the Santa
                        census grammar N = 6, positions 1..6)

Knot emission is the exact inverse of decoder.decode_cord:

  - units (place 0): digit 2-9 -> one L knot with NUM_TURNS = digit;
                     digit 1   -> one E (figure-eight) knot;
                     digit 0   -> empty cluster (no knots)
  - tens and up (place p >= 1): digit d -> d S knots (NUM_TURNS = 0);
                     digit 0   -> empty cluster
  - every decimal place 0..highest-nonzero gets a cluster (dense emission,
    so positional alignment survives); clusters ordered by START_POS
    descending = units nearest the free end, exactly as decoder.py assumes.

Everything the encoder emits decodes under decoder.py with confidence
'high' (standard knots only).

JSON schema follows encoded_khipu_demo.json (cord_id, level, color, label,
value, knots[{position, digit, knot_type, turns}], children), wrapped in
{khipu_id, label, groups[{group_id, color, recto_verso, cords}]}, with one
documented extension: knot_type "figure-eight" for the units digit 1
(the demo file never needed it; decoder.py reads it as E = 1).

materialize_to_sqlite() writes the encoding into OKR-format SQLite tables
(khipu_main, cord, knot_cluster, knot, ascher_cord_color) so decoder.py can
read it back directly. structured_from_decode() inverts a decode run back
into encoder input, enabling round-trip tests.

Requires: Python 3 (stdlib only).
"""

import json
import re
import sqlite3
import sys

# ---------------------------------------------------------------------------
# Value -> knot clusters (exact inverse of decoder.decode_cord)

def encode_value(value):
    """Encode a non-negative int into decimal-place knot clusters.

    Returns a list of cluster dicts, place 0 (units) first:
      {'place': int, 'digit': int,
       'knots': [{'knot_type': 'long'|'figure-eight'|'single', 'turns': int}]}
    Every place 0..highest nonzero digit gets a cluster (possibly empty).
    """
    if not isinstance(value, int) or value < 0:
        raise ValueError(f'encode_value needs a non-negative int, got {value!r}')
    digits = [int(d) for d in str(value)[::-1]]  # least significant first
    clusters = []
    for place, digit in enumerate(digits):
        knots = []
        if place == 0:
            if digit == 0:
                pass  # empty cluster
            elif digit == 1:
                knots.append({'knot_type': 'figure-eight', 'turns': 1})
            else:  # 2..9
                knots.append({'knot_type': 'long', 'turns': digit})
        else:
            knots = [{'knot_type': 'single', 'turns': 0} for _ in range(digit)]
        clusters.append({'place': place, 'digit': digit, 'knots': knots})
    return clusters


KNOT_TYPE_TO_CODE = {'long': 'L', 'figure-eight': 'E', 'single': 'S'}


# ---------------------------------------------------------------------------
# Structured census -> JSON encoding

def encode_cord(spec, cord_id, level):
    """spec: {'value', 'label' (opt), 'color' (opt), 'position' (opt),
              'subs': [sub-specs] (opt)}. Returns cord dict in demo schema."""
    value = spec['value']
    clusters = encode_value(value)
    knot_list = []
    for cl in clusters:
        for k in cl['knots']:
            knot_list.append({'position': cl['place'], 'digit': cl['digit'],
                              'knot_type': k['knot_type'], 'turns': k['turns']})
    cord = {'cord_id': cord_id,
            'level': level,
            'color': spec.get('color'),
            'label': spec.get('label'),
            'position': spec.get('position'),
            'value': value,
            'knots': knot_list,
            'children': []}
    if spec.get('orig_cord_id') is not None:
        cord['orig_cord_id'] = spec['orig_cord_id']
    for i, sub in enumerate(spec.get('subs', []), start=1):
        sub_spec = dict(sub)
        if sub_spec.get('color') is None:
            sub_spec['color'] = cord['color']  # subsidiaries inherit group color
        cord['children'].append(
            encode_cord(sub_spec, f'{cord_id}S{i}', level + 1))
    return cord


def encode_census(census):
    """census: {'khipu_id', 'label' (opt),
                'groups': [{'group_id', 'color', 'recto_verso' (opt),
                            'cords': [cord-spec, ...]}]}
    Returns the full JSON encoding dict."""
    out = {'khipu_id': census['khipu_id'],
           'label': census.get('label'),
           'groups': []}
    for g in census['groups']:
        gcords = []
        for i, cspec in enumerate(g['cords'], start=1):
            cspec = dict(cspec)
            if cspec.get('color') is None:
                cspec['color'] = g['color']  # color is the key: group shares it
            if cspec.get('position') is None:
                cspec['position'] = i
            gcords.append(encode_cord(cspec, f"{g['group_id']}P{i}", 1))
        out['groups'].append({'group_id': g['group_id'],
                              'color': g['color'],
                              'recto_verso': g.get('recto_verso'),
                              'cords': gcords})
    return out


# ---------------------------------------------------------------------------
# JSON encoding -> OKR-format SQLite (what decoder.py reads)

def materialize_to_sqlite(encoding, db_path, khipu_int_id=9000001):
    """Write encoding into a fresh SQLite file with OKR-format tables."""
    import os
    if os.path.exists(db_path):
        os.remove(db_path)
    conn = sqlite3.connect(db_path)
    c = conn.cursor()
    c.execute('''CREATE TABLE khipu_main (KHIPU_ID INTEGER PRIMARY KEY,
                 NICKNAME TEXT, NOTES TEXT)''')
    c.execute('''CREATE TABLE cord (KHIPU_ID INTEGER, CORD_ID INTEGER PRIMARY KEY,
                 CORD_ORDINAL INTEGER, CORD_LEVEL INTEGER, PENDANT_FROM INTEGER,
                 CORD_NOTES TEXT)''')
    c.execute('''CREATE TABLE knot_cluster (CORD_ID INTEGER, CLUSTER_ID INTEGER PRIMARY KEY,
                 START_POS REAL, END_POS REAL, ORDINAL INTEGER, NUM_KNOTS INTEGER)''')
    c.execute('''CREATE TABLE knot (CORD_ID INTEGER, TYPE_CODE TEXT, CLUSTER_ID INTEGER,
                 NUM_TURNS REAL)''')
    c.execute('''CREATE TABLE ascher_cord_color (KHIPU_ID INTEGER, CORD_ID INTEGER,
                 COLOR_CD_1 TEXT)''')
    c.execute('INSERT INTO khipu_main VALUES (?, ?, ?)',
              (khipu_int_id, encoding.get('label'), 'encoder.py output'))

    cord_seq = [0]
    cluster_seq = [0]

    def new_cord_id():
        cord_seq[0] += 1
        return khipu_int_id * 1000 + cord_seq[0]

    def write_cord(cord, ordinal, pendant_from):
        cid = new_cord_id()
        notes = cord.get('label')
        if cord.get('orig_cord_id') is not None:
            notes = f"{notes} [orig:{cord['orig_cord_id']}]"
        c.execute('INSERT INTO cord VALUES (?, ?, ?, ?, ?, ?)',
                  (khipu_int_id, cid, ordinal, cord['level'], pendant_from,
                   notes))
        if cord.get('color'):
            c.execute('INSERT INTO ascher_cord_color VALUES (?, ?, ?)',
                      (khipu_int_id, cid, cord['color']))
        # group knots back into per-place clusters
        by_place = {}
        for k in cord['knots']:
            by_place.setdefault(k['position'], []).append(k)
        # dense places 0..max, like encode_value emitted
        max_place = max(by_place) if by_place else 0
        for place in range(max_place + 1):
            cluster_seq[0] += 1
            clid = khipu_int_id * 100000 + cluster_seq[0]
            kk = by_place.get(place, [])
            start_pos = 100.0 - 10.0 * place  # units nearest free end
            c.execute('INSERT INTO knot_cluster VALUES (?, ?, ?, ?, ?, ?)',
                      (cid, clid, start_pos, start_pos - 5.0, place + 1, len(kk)))
            for k in kk:
                c.execute('INSERT INTO knot VALUES (?, ?, ?, ?)',
                          (cid, KNOT_TYPE_TO_CODE[k['knot_type']], clid,
                           float(k['turns'])))
        for j, child in enumerate(cord['children'], start=1):
            write_cord(child, j, cid)

    for gi, g in enumerate(encoding['groups']):
        for i, cord in enumerate(g['cords'], start=1):
            # ordinal runs continuously across groups (physical order)
            write_cord(cord, gi * 100 + i, khipu_int_id)
    conn.commit()
    conn.close()
    return db_path


# ---------------------------------------------------------------------------
# Decode results -> encoder input (for decode->encode round trip)

def structured_from_decode(conn, khipu_id, levels=(1, 2)):
    """Rebuild encoder input from decoder.decode_khipu runs.

    Returns (census_dict, skipped), where skipped = [(cord_id, reason)]
    for cords the decoder could not assign a value (value None)."""
    from decoder import decode_khipu
    cur = conn.cursor()
    decoded = {}
    for lv in levels:
        decoded[lv] = decode_khipu(conn, khipu_id, level=lv)
    # colors
    cur.execute('''SELECT CORD_ID, COLOR_CD_1 FROM ascher_cord_color
                   WHERE KHIPU_ID = ?''', (khipu_id,))
    colors = dict(cur.fetchall())
    # ordinals + parents
    cur.execute('''SELECT CORD_ID, CORD_ORDINAL, PENDANT_FROM FROM cord
                   WHERE KHIPU_ID = ? AND CORD_LEVEL IN (1, 2)
                   ORDER BY CORD_LEVEL, CORD_ORDINAL''', (khipu_id,))
    meta = {r[0]: (r[1], r[2]) for r in cur.fetchall()}

    skipped = []
    l1 = sorted(decoded[1], key=lambda cid: meta[cid][0])
    groups = []
    for i, cid in enumerate(l1):
        r = decoded[1][cid]
        if r['value'] is None:
            skipped.append((cid, r['notes']))
            continue
        subs = []
        for scid, sr in decoded[2].items():
            if meta[scid][1] == cid:
                if sr['value'] is None:
                    skipped.append((scid, sr['notes']))
                    continue
                subs.append({'value': sr['value'],
                             'color': colors.get(scid),
                             'label': f"sub of {meta[cid][0]}",
                             'orig_cord_id': scid})
        groups.append({'group_id': f'D{i + 1}',
                       'color': colors.get(cid),
                       'cords': [{'position': meta[cid][0],
                                  'label': f'cord {meta[cid][0]}',
                                  'value': r['value'],
                                  'orig_cord_id': cid,
                                  'subs': subs}]})
    return ({'khipu_id': f'decode-{khipu_id}',
             'label': f're-encoding of decoded khipu {khipu_id}',
             'groups': groups}, skipped)


# ---------------------------------------------------------------------------
# Round-trip tests

def test_encode_decode_roundtrip():
    """encode -> materialize -> decode: values must match exactly, high conf."""
    census = {
        'khipu_id': 'TEST-001',
        'label': 'round-trip test census (Santa grammar)',
        'groups': [
            {'group_id': 'G1', 'color': 'AB', 'recto_verso': 'V',
             'cords': [
                 {'position': 1, 'label': 'G1 tribute assessed', 'value': 9},
                 {'position': 2, 'label': 'G1 maize', 'value': 47,
                  'subs': [{'label': 'G1 maize a', 'value': 20},
                           {'label': 'G1 maize b', 'value': 27}]},
                 {'position': 3, 'label': 'G1 labor days', 'value': 9,
                  'subs': [{'label': 'G1 labor a', 'value': 4},
                           {'label': 'G1 labor b', 'value': 5}]},
                 {'position': 4, 'label': 'G1 cloth pieces', 'value': 157,
                  'subs': [{'label': 'G1 cloth a', 'value': 100}]},
                 {'position': 5, 'label': 'G1 chili bundles', 'value': 12},
                 {'position': 6, 'label': 'G1 status', 'value': 1},
             ]},
            {'group_id': 'G2', 'color': 'LG', 'recto_verso': 'R',
             'cords': [
                 {'position': 1, 'label': 'G2 tribute assessed', 'value': 4},
                 {'position': 2, 'label': 'G2 maize', 'value': 0},
                 {'position': 3, 'label': 'G2 labor days', 'value': 1000},
                 {'position': 4, 'label': 'G2 cloth pieces', 'value': 208},
                 {'position': 5, 'label': 'G2 chili bundles', 'value': 305},
                 {'position': 6, 'label': 'G2 status', 'value': 0},
             ]},
        ],
    }
    enc = encode_census(census)
    db = '/tmp/enc_roundtrip1.db'
    materialize_to_sqlite(enc, db, khipu_int_id=9100001)
    sys.path.insert(0, '/home/hatch/workspace/quipu-analysis/zenodo-v1.1/code')
    from decoder import decode_khipu
    conn = sqlite3.connect(db)
    failures = []
    checked = 0

    def check(cord, expected_value, where):
        nonlocal checked
        # find materialized cord by label via notes
        cur = conn.cursor()
        cur.execute('SELECT CORD_ID FROM cord WHERE CORD_NOTES = ?',
                    (cord['label'],))
        row = cur.fetchone()
        assert row, f'cord not materialized: {where}'
        from decoder import decode_cord
        r = decode_cord(conn, row[0])
        checked += 1
        if r['value'] != expected_value or r['confidence'] != 'high':
            failures.append((where, expected_value, r['value'], r['confidence'],
                             r['notes']))

    for g, gc in zip(census['groups'], enc['groups']):
        for s, ec in zip(g['cords'], gc['cords']):
            check(ec, s['value'], f"{g['group_id']} pos {s['position']}")
            for ss, esc in zip(s.get('subs', []), ec['children']):
                check(esc, ss['value'],
                      f"{g['group_id']} pos {s['position']} sub {ss['label']}")
    conn.close()
    return checked, failures


def test_decode_encode_roundtrip(src_db, khipu_id):
    """decode real khipu -> encode -> materialize -> decode again.
    Re-decoded values must equal first decode exactly."""
    sys.path.insert(0, '/home/hatch/workspace/quipu-analysis/zenodo-v1.1/code')
    from decoder import decode_khipu, decode_cord
    conn = sqlite3.connect(src_db)
    first = {}
    for lv in (1, 2):
        for cid, r in decode_khipu(conn, khipu_id, level=lv).items():
            first[cid] = r['value']
    census, skipped = structured_from_decode(conn, khipu_id)
    conn.close()

    enc = encode_census(census)
    db = '/tmp/enc_roundtrip2.db'
    materialize_to_sqlite(enc, db, khipu_int_id=9200001)
    conn2 = sqlite3.connect(db)
    cur = conn2.cursor()
    failures = []
    checked = 0
    # map back: materialized cords carry original ordinal in label
    for lv in (1, 2):
        for cid, r in decode_khipu(conn2, khipu_id=9200001, level=lv).items():
            cur.execute('SELECT CORD_NOTES FROM cord WHERE CORD_ID = ?', (cid,))
            notes = cur.fetchone()[0] or ''
            checked += 1
            m = re.search(r'\[orig:(\d+)\]', notes)
            if not m:
                failures.append((notes, 'no-orig-id', r['value']))
                continue
            ocid = int(m.group(1))
            if first.get(ocid) is None:
                failures.append((notes, 'original-value-None', r['value']))
            elif r['value'] != first[ocid]:
                failures.append((notes, first[ocid], r['value']))
            elif r['confidence'] != 'high':
                failures.append((notes, 'confidence', r['confidence']))
    conn2.close()
    n_none = sum(1 for v in first.values() if v is None)
    return checked, failures, len(skipped), n_none


if __name__ == '__main__':
    print('TEST 1: encode -> decode round trip')
    checked, failures = test_encode_decode_roundtrip()
    print(f'  cords checked: {checked}, failures: {len(failures)}')
    for f in failures:
        print('   FAIL:', f)
    print('TEST 2: decode -> encode -> decode round trip (real khipu 1000270)')
    checked2, failures2, nskip, nnone = test_decode_encode_roundtrip(
        '/home/hatch/workspace/quipu-analysis/okr-khipu.db', 1000270)
    print(f'  cords checked: {checked2}, failures: {len(failures2)}')
    print(f'  skipped (decoder value None): {nskip}, original None-values: {nnone}')
    for f in failures2[:10]:
        print('   FAIL:', f)
    ok = not failures and not failures2
    print('RESULT:', 'PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)
