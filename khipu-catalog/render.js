/* Khipu SVG renderer — draws a khipu from its Inca JSON at load time.
 * Schematic, not to scale: knot positions are digit slots, cord lengths
 * uniform. Color palette is approximate (Ascher codes -> fiber tones).
 */
"use strict";

const PALETTE = {
  W:"#f2ede2", B:"#26211d", AB:"#7c4f28", MB:"#8a5a30", KB:"#a38554",
  LB:"#c9a06b", DB:"#4a2b16", "DB ":"#4a2b16", YB:"#bd8f42", RB:"#8e3d2a",
  NB:"#6e5f4c", HB:"#5e4a36", BB:"#3a2c20", FB:"#9a6b42",
  R:"#a52f26", RL:"#c25a4a", RM:"#7c2f3a", FR:"#b04030",
  BL:"#3c5a86",
  G:"#8a8f7a", GG:"#7a8a6a", BG:"#5a6e5a", YG:"#9a9a5a", LG:"#b0b49a",
  MG:"#6a7a6a", GL:"#a8b09a", GY:"#8f8f8f", GB:"#5f6f7a", GA:"#7a8a7a",
  "0G":"#8a8f8a", G0:"#8a8f8a",
  PR:"#7a4a6a", PB:"#5a4a8a", PK:"#c28aa0",
  VR:"#4a7a5a", VB:"#3a6a8a",
  LK:"#d8cfb8", LC:"#e8e0cc", BS:"#2e2a26", BY:"#a08a4a", CB:"#4a3a2a",
  "0D":"#3a3a3a", "0B":"#2a4a6a", BD:"#5a3a2a",
  "?":"#9a9a9a", "":"#9a9a9a"
};
const FALLBACK = "#c2a878";
const col = code => PALETTE[code] || FALLBACK;
const NS = "http://www.w3.org/2000/svg";

function el(name, attrs, parent){
  const n = document.createElementNS(NS, name);
  for (const k in attrs) n.setAttribute(k, attrs[k]);
  if (parent) parent.appendChild(n);
  return n;
}
function txt(parent, x, y, s, size, anchor, weight, fill){
  const t = el("text", {x:x, y:y, "font-size":size || 11,
    "text-anchor":anchor || "middle", "font-family":"'Courier New',monospace",
    fill:fill || "#3a3428"}, parent);
  if (weight) t.setAttribute("font-weight", weight);
  t.textContent = s;
  return t;
}
function darken(hex, f){
  const n = parseInt(hex.slice(1), 16);
  const r = Math.max(0, Math.min(255, ((n>>16)&255)*f))|0,
        g = Math.max(0, Math.min(255, ((n>>8)&255)*f))|0,
        b = Math.max(0, Math.min(255, (n&255)*f))|0;
  return "#"+((r<<16)|(g<<8)|b).toString(16).padStart(6,"0");
}

/* Draw one cord line (single or two-tone). x1,y1 -> x2,y2 */
function cordLine(g, x1, y1, x2, y2, colors, w){
  const c1 = col(colors[0]), dark = darken(c1, 0.55);
  if (colors.length > 1 && colors[1] && colors[1] !== "?"){
    const c2 = col(colors[1]);
    const dx = x2-x1, dy = y2-y1, len = Math.hypot(dx,dy)||1;
    const nx = -dy/len*(w*0.55), ny = dx/len*(w*0.55);
    el("line",{x1:x1+nx,y1:y1+ny,x2:x2+nx,y2:y2+ny,stroke:c1,"stroke-width":w,
      "stroke-linecap":"round"}, g);
    el("line",{x1:x1-nx,y1:y1-ny,x2:x2-nx,y2:y2-ny,stroke:c2,"stroke-width":w,
      "stroke-linecap":"round"}, g);
  } else if (colors[0] === "?" || !colors[0]){
    el("line",{x1:x1,y1:y1,x2:x2,y2:y2,stroke:"#9a9a9a","stroke-width":w,
      "stroke-dasharray":"6,4","stroke-linecap":"round"}, g);
  } else {
    el("line",{x1:x1,y1:y1,x2:x2,y2:y2,stroke:c1,"stroke-width":w,
      "stroke-linecap":"round"}, g);
    el("line",{x1:x1,y1:y1,x2:x2,y2:y2,stroke:dark,"stroke-width":w*0.3,
      "stroke-linecap":"round",opacity:"0.35"}, g);
  }
  return dark;
}

/* Knot glyphs, centered at (x,y). Returns height consumed. */
function knotGlyph(g, x, y, t, turns, color){
  const dark = darken(color, 0.45);
  const sw = 3;
  if (t === "S"){                       /* overhand: looped bump */
    el("ellipse",{cx:x, cy:y, rx:8, ry:10, fill:"none", stroke:dark,
      "stroke-width":sw}, g);
    el("line",{x1:x-8,y1:y+6,x2:x+8,y2:y-6,stroke:dark,"stroke-width":sw,
      "stroke-linecap":"round"}, g);
    return 24;
  }
  if (t === "L" || t === "SP" || t === "LL" || t === "BL"){  /* long knot: coil */
    const h = 18 + 6*Math.min(turns||2, 9);
    el("rect",{x:x-6, y:y-h/2, width:12, height:h, rx:6, fill:color,
      stroke:dark, "stroke-width":sw}, g);
    for (let i=1;i<Math.min(turns||2,9);i++){
      const yy = y-h/2 + (h*i/Math.min(turns||2,9));
      el("line",{x1:x-6,y1:yy,x2:x+6,y2:yy,stroke:dark,"stroke-width":1.5}, g);
    }
    return h+8;
  }
  if (t === "E" || t === "EE"){         /* figure-eight */
    el("circle",{cx:x, cy:y-6, r:6.5, fill:"none", stroke:dark,
      "stroke-width":sw}, g);
    el("circle",{cx:x, cy:y+6, r:6.5, fill:"none", stroke:dark,
      "stroke-width":sw}, g);
    return 30;
  }
  if (t === "TF"){                      /* tuft: fringe */
    for (let i=-1;i<=1;i++)
      el("line",{x1:x,y1:y,x2:x+i*7,y2:y+16,stroke:dark,"stroke-width":2.5,
        "stroke-linecap":"round"}, g);
    return 24;
  }
  el("rect",{x:x-5,y:y-5,width:10,height:10,fill:"#999",
    stroke:"#555","stroke-width":2}, g);   /* unknown type */
  return 18;
}

function renderKhipu(data){
  const svg = el("svg",{});
  const tops = data.cords.filter(c => c.level === 1);
  const kids = {};
  data.cords.forEach(c => { (kids[c.parentIdx == null ? "root" : c.parentIdx] =
    kids[c.parentIdx == null ? "root" : c.parentIdx] || []).push(c); });
  Object.values(kids).forEach(a => a.sort((p,q) => (p.ord||0)-(q.ord||0)));

  const nT = Math.max(tops.length, 1);
  const dx = Math.max(9, Math.min(34, 1500/nT));
  const pad = 40, mainY = 78, plen = 430;
  const W = pad*2 + nT*dx + 260, H = mainY + plen + 120;
  svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
  svg.setAttribute("style", "width:100%; height:auto; border-radius:4px;");
  el("rect", {x:0, y:0, width:W, height:H, fill:"#faf6ea"}, svg);

  /* title */
  txt(svg, pad, 30, "KH-" + data.id + "  \u2014  reconstruction from Inca JSON (schematic)",
      13, "start", "bold", "#4a3e28");

  /* main cord */
  const mc = col(data.mainColor);
  cordLine(svg, pad, mainY, pad + nT*dx, mainY, [data.mainColor], 9);

  const pxOf = {};
  tops.forEach((c, i) => {
    const x = pad + i*dx + dx/2;
    pxOf[data.cords.indexOf(c)] = x;
    txt(svg, x, mainY-14, String(c.ord == null ? "" : c.ord), 10, "middle", null, "#8a7c5c");
    drawPendant(svg, c, x, mainY, plen, kids, data, pxOf, 0);
  });

  /* legend */
  const ly = H - 34;
  txt(svg, pad, ly, "S single  \u00B7  L long (turns=digit)  \u00B7  E figure-eight (=1)  \u00B7  amber dot = low-confidence decode  \u00B7  colors schematic",
      11, "start", null, "#8a7c5c");
  return svg;
}

function drawPendant(svg, c, x, topY, len, kids, data, pxOf, depth){
  const idx = data.cords.indexOf(c);
  const dark = cordLine(svg, x, topY, x, topY+len, c.colors, depth ? 3.5 : 5);
  const base = col(c.colors[0]);

  /* knots: clusters already top->bottom (high power first) */
  let y = topY + 64;
  const slotH = Math.max(46, (len - 120) / Math.max(c.clusters.length, 1));
  c.clusters.forEach(cl => {
    let cy = y + slotH/2 - 10;
    cl.knots.forEach(k => {
      for (let i = 0; i < Math.min(k.n, 12); i++){
        const h = knotGlyph(svg, x, cy, k.t, k.turns, base);
        cy += h;
      }
    });
    y += slotH;
  });

  /* value + confidence */
  txt(svg, x, topY + len + 24, c.value == null ? "?" : String(c.value),
      13, "middle", "bold");
  if (c.conf && c.conf !== "high")
    el("circle",{cx:x+16, cy:topY+len+20, r:5, fill:"#d8932a",
      stroke:"#7a5a10","stroke-width":1.5}, svg);

  /* subsidiaries */
  const subs = kids[idx] || [];
  subs.forEach((s, si) => {
    const ay = topY + 150 + si*52;
    const sx = x + 26;
    pxOf[data.cords.indexOf(s)] = sx;
    el("circle",{cx:x, cy:ay, r:4, fill:dark}, svg);   /* attachment knot */
    drawPendant(svg, s, sx, ay, len*0.55, kids, data, pxOf, depth+1);
  });
}
