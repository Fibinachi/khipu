#!/usr/bin/env python3
"""Standalone tree (flat comb) for 1000344: main cord as trunk, all 319
level-1 pendants hanging from it, full labels. No group-of-15 separators:
OKR does not record which table positions are blank (ATTACH_POS is 0
for every cord), so true group boundaries are not recoverable from the
database and are not drawn. Gold dots mark BL:W cords. Labels are
ordinal · decoded value, rotated to fit. Output: tree-344.html.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_tree import load_tree
from make_strips import COLORS

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    nodes = load_tree(1000344)
    dx = 16
    margin = 30
    W = len(nodes) * dx + margin * 2
    H = 200
    parts = []
    parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                 f'style="width:100%;height:auto;display:block;background:#141414;">')
    parts.append(f'<rect width="{W}" height="{H}" fill="#141414"/>')
    parts.append('<defs><pattern id="bp1000344-BL-W" width="10" height="10" '
                 'patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                 f'<rect width="10" height="10" fill="{COLORS["BL"]}"/>'
                 f'<rect width="5" height="10" fill="{COLORS["W"]}"/></pattern></defs>')
    x0 = margin
    x1 = margin + (len(nodes) - 1) * dx
    parts.append(f'<line x1="{x0}" y1="30" x2="{x1}" y2="30" stroke="#888" stroke-width="6" stroke-linecap="round"/>')
    parts.append(f'<text x="14" y="34" fill="#888" font-family="sans-serif" font-size="10">main cord</text>')
    for i, nd in enumerate(nodes):
        x = margin + i * dx
        if nd["c2"]:
            stroke = f'url(#bp1000344-{nd["c1"]}-{nd["c2"]})'
        else:
            stroke = COLORS.get(nd["c1"], '#CCCCCC')
        tip = f"L1 ord {nd['ord']}: {nd['c1']}{':'+nd['c2'] if nd['c2'] else ''} val={nd['value']} knots=[{nd['knots']}]"
        parts.append(f'<line x1="{x}" y1="30" x2="{x}" y2="50" stroke="#555" stroke-width="1"/>')
        parts.append(f'<line x1="{x}" y1="50" x2="{x}" y2="130" stroke="{stroke}" stroke-width="7" stroke-linecap="round"><title>{tip}</title></line>')
        if nd["c1"] == "BL" and nd["c2"] == "W":
            parts.append(f'<circle cx="{x}" cy="42" r="3" fill="#FFD700"><title>BL:W cord {nd["ord"]}</title></circle>')
        parts.append(f'<text transform="translate({x},180) rotate(-90)" fill="#bbb" font-family="sans-serif" font-size="9" text-anchor="start">{nd["ord"]} · {nd["value"]}</text>')
    parts.append('</svg>')
    svg = "".join(parts)
    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>1000344 as a tree</title>
<style>body{{background:#101012;color:#e8e8e8;font-family:"Segoe UI",system-ui,sans-serif;max-width:1400px;margin:0 auto;padding:24px 28px 80px;line-height:1.55;}}
h1{{font-size:1.8em;}} p.note{{color:#9a9aa5;max-width:1000px;}}
.treebox{{overflow-x:auto;border:1px solid #333;border-radius:6px;}}</style></head>
<body><h1>1000344 — Quai Branly, as a tree</h1>
<p class="note">A flat comb: 319 pendants off one main cord, zero subsidiaries, so there are no branches coming off anything. Stroke color is cord color, barber-pole strokes are compounds, gold dots mark the 30 BL:W cords. Labels read ordinal · decoded value, bottom to top. Group-of-15 separators are deliberately not drawn: the database does not record which table positions are blank, so true group boundaries cannot be recovered from it.</p>
<div class="treebox">{svg}</div>
</body></html>"""
    out = os.path.join(HERE, "tree-344.html")
    with open(out, "w") as f:
        f.write(html)
    print(f"wrote {out} ({len(nodes)} pendants)")


if __name__ == "__main__":
    main()
