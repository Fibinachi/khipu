#!/usr/bin/env python3
"""Tree views of khipu: main cord as trunk, pendants as branches,
subsidiaries as twigs. Parentage from PENDANT_FROM (verified
level-consistent for the khipu rendered here: every L2/L3/L4 points to a
cord exactly one level above, every L1 to the single main cord).
Note: storage order in OKR is grouped by level, NOT depth-first, so a
level-stack reconstruction from storage order gives wrong parents here;
PENDANT_FROM is the only parentage key in the data for these khipu.

Stroke color = cord color (COLORS from make_strips.py, incl. the BL
override); compound cords get a barber-pole stroke. Segment length
shrinks with depth. Labels are decoded values (decoder.py); L1 labels
also carry the pendant ordinal. Tooltips carry full cord detail.
Output: tree.html (inline SVGs, dark theme).
"""
import sqlite3, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, "/home/hatch/workspace/quipu-analysis/structural-spec")
from make_strips import COLORS
from decoder import decode_cord

HERE = os.path.dirname(os.path.abspath(__file__))
OKR = "/home/hatch/workspace/quipu-analysis/okr-khipu.db"
MAIN_CORD = {}  # khipu_id -> main cord id (the PENDANT_FROM of its L1 cords)


def load_tree(khid):
    conn = sqlite3.connect(OKR)
    c = conn.cursor()
    c.execute("""SELECT c.CORD_ID, c.CORD_ORDINAL, c.CORD_LEVEL, c.PENDANT_FROM,
                        cc.COLOR_CD_1, cc.COLOR_CD_2
                 FROM cord c LEFT JOIN ascher_cord_color cc ON c.CORD_ID = cc.CORD_ID
                 WHERE c.KHIPU_ID = ? ORDER BY cc.ROWID""", (khid,))
    nodes = {}
    for cid, o, lvl, pf, c1, c2 in c.fetchall():
        # first color row wins: matches the strips/decoder convention.
        # ascher_cord_color carries duplicate rows for some cords (bulk
        # import artifacts, same creator/timestamp, no correction signal).
        if cid in nodes:
            continue
        nodes[cid] = {"id": cid, "ord": o or 0, "lvl": lvl or 1, "pf": pf,
                      "c1": (c1 or "?").strip() or "?",
                      "c2": (c2 or "").strip(), "children": []}
    c.execute("""SELECT k.CORD_ID, k.TYPE_CODE FROM knot k
                 JOIN cord co ON k.CORD_ID = co.CORD_ID WHERE co.KHIPU_ID = ?""",
              (khid,))
    knots = {}
    for cid, t in c.fetchall():
        knots.setdefault(cid, set()).add((t or "").strip())
    for cid, nd in nodes.items():
        try:
            nd["value"] = decode_cord(conn, cid).get("value") or 0
        except Exception:
            nd["value"] = 0
        nd["knots"] = ",".join(sorted(x for x in knots.get(cid, set()) if x)) or "no knots"
    conn.close()
    root_children = []
    for cid, nd in nodes.items():
        if nd["lvl"] == 1:
            root_children.append(nd)
        elif nd["pf"] in nodes:
            nodes[nd["pf"]]["children"].append(nd)
    for nd in nodes.values():
        nd["children"].sort(key=lambda d: (d["ord"], d["id"]))
    root_children.sort(key=lambda d: (d["ord"], d["id"]))
    return root_children


def layout_tree(root_children, leaf_dx):
    """Assign x to every node: leaves in order, parents at child midpoint."""
    xs = {}
    counter = [0]

    def walk(nd):
        if not nd["children"]:
            xs[nd["id"]] = counter[0] * leaf_dx
            counter[0] += 1
        else:
            for ch in nd["children"]:
                walk(ch)
            xs[nd["id"]] = (xs[nd["children"][0]["id"]] +
                            xs[nd["children"][-1]["id"]]) / 2
    for nd in root_children:
        walk(nd)
    return xs, counter[0]


def tree_svg(khid, root_children, title, subtitle, leaf_dx=34, label_values=True):
    xs, n_leaves = layout_tree(root_children, leaf_dx)
    # y geometry per level: (top, seg_len)
    geom = {1: (50, 90), 2: (165, 70), 3: (260, 55), 4: (340, 45)}
    maxlvl = max([nd["lvl"] for nd in root_children] +
                 [ch["lvl"] for nd in root_children for ch in nd["children"]] +
                 [1])
    margin = 30
    W = n_leaves * leaf_dx + margin * 2
    H = geom[maxlvl][0] + geom[maxlvl][1] + 60
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                 f'style="width:100%;height:auto;display:block;background:#141414;">')
    parts.append(f'<rect width="{W}" height="{H}" fill="#141414"/>')
    # barber-pole patterns
    pairs = set()
    def collect(nd):
        if nd["c2"]:
            pairs.add((nd["c1"], nd["c2"]))
        for ch in nd["children"]:
            collect(ch)
    for nd in root_children:
        collect(nd)
    if pairs:
        parts.append('<defs>')
        for c1, c2 in sorted(pairs):
            h1 = COLORS.get(c1, '#CCCCCC'); h2 = COLORS.get(c2, '#CCCCCC')
            parts.append(f'<pattern id="bp{khid}-{c1}-{c2}" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                         f'<rect width="10" height="10" fill="{h1}"/>'
                         f'<rect width="5" height="10" fill="{h2}"/></pattern>')
        parts.append('</defs>')
    parts.append(f'<text x="14" y="22" fill="#eee" font-family="sans-serif" font-size="15" font-weight="bold">{title}</text>')
    parts.append(f'<text x="14" y="40" fill="#999" font-family="sans-serif" font-size="11">{subtitle}</text>')
    # main cord (trunk)
    x0 = margin + xs[root_children[0]["id"]] if root_children else margin
    x1 = margin + xs[root_children[-1]["id"]] if root_children else margin
    parts.append(f'<line x1="{x0}" y1="30" x2="{x1}" y2="30" stroke="#888" stroke-width="6" stroke-linecap="round"/>')
    parts.append(f'<text x="14" y="34" fill="#888" font-family="sans-serif" font-size="10">main cord</text>')

    def stroke(nd):
        if nd["c2"]:
            return f'url(#bp{khid}-{nd["c1"]}-{nd["c2"]})'
        return COLORS.get(nd["c1"], '#CCCCCC')

    def draw(nd):
        x = margin + xs[nd["id"]]
        top, seg = geom[nd["lvl"]]
        w = {1: 7, 2: 5, 3: 4, 4: 3}.get(nd["lvl"], 3)
        tip = f"L{nd['lvl']} ord {nd['ord']}: {nd['c1']}{':'+nd['c2'] if nd['c2'] else ''} val={nd['value']} knots=[{nd['knots']}]"
        parts.append(f'<line x1="{x}" y1="{top}" x2="{x}" y2="{top+seg}" stroke="{stroke(nd)}" stroke-width="{w}" stroke-linecap="round"><title>{tip}</title></line>')
        # connector from trunk / parent junction down to this segment top
        if nd["lvl"] == 1:
            parts.append(f'<line x1="{x}" y1="30" x2="{x}" y2="{top}" stroke="#555" stroke-width="1"/>')
        if label_values:
            lbl = f"{nd['ord']} · {nd['value']}" if nd["lvl"] == 1 else str(nd["value"])
            parts.append(f'<text x="{x}" y="{top+seg+14}" fill="#bbb" font-family="sans-serif" font-size="10" text-anchor="middle">{lbl}</text>')
        if nd["children"]:
            bot = top + seg
            cx0 = margin + xs[nd["children"][0]["id"]]
            cx1 = margin + xs[nd["children"][-1]["id"]]
            parts.append(f'<line x1="{cx0}" y1="{bot}" x2="{cx1}" y2="{bot}" stroke="#555" stroke-width="1"/>')
            for ch in nd["children"]:
                chx = margin + xs[ch["id"]]
                parts.append(f'<line x1="{chx}" y1="{bot}" x2="{chx}" y2="{geom[ch["lvl"]][0]}" stroke="#555" stroke-width="1"/>')
        for ch in nd["children"]:
            draw(ch)
    for nd in root_children:
        draw(nd)
    parts.append('</svg>')
    return "".join(parts), n_leaves


def main():
    kids42 = load_tree(1000423)
    svg42, leaves42 = tree_svg(
        1000423, kids42,
        "1000423 — Pachacamac, tree view",
        "51 cords: 13 pendants, 32 subsidiaries, 5 sub-subsidiaries, 1 fourth-level cord · "
        "parentage from PENDANT_FROM, verified level-consistent · stroke = cord color, barber-pole = compound · labels = decoded values (L1: ordinal · value)")
    kids44 = load_tree(1000344)
    svg44, leaves44 = tree_svg(
        1000344, kids44,
        "1000344 — Quai Branly, tree view (flat)",
        "319 level-1 cords, zero subsidiaries: a comb, not a branching tree · same scale logic, 7px leaf spacing, labels omitted",
        leaf_dx=7, label_values=False)
    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Khipu as a tree</title>
<style>body{{background:#101012;color:#e8e8e8;font-family:"Segoe UI",system-ui,sans-serif;max-width:1400px;margin:0 auto;padding:24px 28px 80px;line-height:1.55;}}
h1{{font-size:1.8em;}} p.note{{color:#9a9aa5;max-width:1000px;}}
section{{margin:36px 0;border-top:2px solid #2c2c33;padding-top:16px;}}
.treebox{{overflow-x:auto;border:1px solid #333;border-radius:6px;}}</style></head>
<body><h1>Khipu as a tree</h1>
<p class="note">The main cord is the trunk across the top. Pendants hang from it; subsidiaries branch from their parent pendant, and so on down. A tree shows structure, not proven documenthood: a main cord holding many pendants could be one nested document or a binder of small ones (see the composite question). Parentage here comes from PENDANT_FROM, checked level-consistent for 1000423.</p>
<section><div class="treebox">{svg42}</div></section>
<section><div class="treebox">{svg44}</div></section>
</body></html>"""
    out = os.path.join(HERE, "tree.html")
    with open(out, "w") as f:
        f.write(html)
    print(f"wrote {out} (1000423: {leaves42} leaves, 1000344: {leaves44} leaves)")


if __name__ == "__main__":
    main()
