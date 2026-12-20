#!/usr/bin/env python3
"""Rebuild index-inline.html from index.html by inlining strips/*.svg.

Replaces each <img class="strip" src="strips/XXX.svg" alt="..."> with the
SVG file's contents, restyling the <svg> open tag the way the Oct 17
inline build did: keep xmlns + viewBox, drop width/height, add the card
style, role="img", and aria-label from the img alt. Verified Oct 30, 2026
to reproduce the old index-inline.html exactly except for the svg tags.
"""
import re, os

HERE = os.path.dirname(os.path.abspath(__file__))

def inline_svg(svg, alt):
    m = re.search(r'<svg[^>]*viewBox="([^"]+)"[^>]*>', svg)
    viewBox = m.group(1) if m else ""
    new_tag = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewBox}" '
               f'style="width:100%;height:auto;display:block;border:1px solid #333;'
               f'border-radius:6px;background:#141414;margin:8px 0;" '
               f'role="img" aria-label="{alt}">')
    return re.sub(r'<svg[^>]*>', new_tag, svg, count=1)

def main():
    html = open(os.path.join(HERE, "index.html")).read()
    def repl(m):
        src, alt = m.group(1), m.group(2)
        return inline_svg(open(os.path.join(HERE, src)).read(), alt)
    out = re.sub(r'<img class="strip" src="(strips/[^"]+\.svg)" alt="([^"]*)"[^>]*>',
                 repl, html)
    dest = os.path.join(HERE, "index-inline.html")
    with open(dest, "w") as f:
        f.write(out)
    print(f"wrote {dest} ({out.count('<svg')} inline strips)")

if __name__ == "__main__":
    main()
