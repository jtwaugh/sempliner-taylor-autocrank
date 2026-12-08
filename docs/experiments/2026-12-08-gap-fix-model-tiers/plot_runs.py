"""Render two SVG charts from runs.csv (no third-party deps).

1. cost_quality.svg  - per fixer: cards passed (of 5) vs total $ for the five cards.
   Hollow marker = fix-only cost, filled marker = fix + Opus referee; the segment
   between them is the referee's cost.
2. per_card.svg      - per card (rows) the fix cost on a log $ axis, one mark per
   fixer; filled = blind referee PASS, hollow = GAP.
Palette: dataviz reference categorical slots 1-3 (validated, light surface).
"""
import csv, math, sys, collections
from xml.sax.saxutils import escape

SRC, OUT = sys.argv[1], sys.argv[2]
COL = {"opus": "#257de0", "sonnet": "#f47230", "haiku": "#00b894"}
NAME = {"opus": "Opus 5.5", "sonnet": "Sonnet 5.5", "haiku": "Haiku 5.5"}
ORDER = ["opus", "sonnet", "haiku"]
CARDS = ["glob-loc-intersection", "place-lattice-coinvariants", "ext-uniqueness",
         "serre-torus-structure", "t2-t3-h1-vanishing"]
INK, INK2, GRID, FONT = "#1f1f1f", "#6b6b6b", "#e6e6e6", "system-ui, -apple-system, Helvetica, Arial, sans-serif"

rows = [r for r in csv.DictReader(open(SRC)) if r["included"] == "True"]
fix = collections.defaultdict(float); ref = collections.defaultdict(float)
passed = collections.Counter(); verdict = {}; cardfix = {}
for r in rows:
    k = r["fixer"]
    if r["role"] == "fix":
        fix[k] += float(r["usd"]); cardfix[(k, r["card"])] = float(r["usd"])
    else:
        ref[k] += float(r["usd"]); passed[k] += r["verdict"] == "PASS"; verdict[(k, r["card"])] = r["verdict"]


def text(x, y, s, size=12, fill=INK, anchor="start", weight="normal"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" font-family="{FONT}">{escape(s)}</text>'


# ---------- chart 1 ----------
W, H, L, R, T, B = 720, 400, 64, 150, 56, 52
pw, ph = W - L - R, H - T - B
xmax = 6.0
X = lambda v: L + pw * v / xmax
Y = lambda v: T + ph * (1 - v / 5)
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t1">',
     f'<title id="t1">Cards passed vs cost, three fixer models</title>', f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
     text(L, 24, "Cards passing a blind Opus referee vs cost (5 gap-fix tasks)", 15, INK, weight="600"),
     text(L, 42, "Hollow: fix cost only. Filled: fix + referee. The line between them is the referee's cost.", 12, INK2)]
for v in range(0, 6):
    s.append(f'<line x1="{L}" x2="{L+pw}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{GRID}" stroke-width="1"/>')
    s.append(text(L - 10, Y(v) + 4, str(v), 11, INK2, "end"))
for v in range(0, 7):
    s.append(text(X(v), T + ph + 18, f"${v}", 11, INK2, "middle"))
s.append(text(L + pw / 2, H - 10, "Total cost for the five cards (USD)", 12, INK2, "middle"))
s.append(f'<text transform="translate(16,{T+ph/2}) rotate(-90)" font-size="12" fill="{INK2}" text-anchor="middle" font-family="{FONT}">Cards passed (of 5)</text>')
for k in ORDER:
    y = Y(passed[k]); x0, x1 = X(fix[k]), X(fix[k] + ref[k])
    tip = f"{NAME[k]}: fix ${fix[k]:.2f}, referee ${ref[k]:.2f}, total ${fix[k]+ref[k]:.2f}, {passed[k]}/5 pass, ${(fix[k]+ref[k])/max(passed[k],1):.2f} per pass"
    s.append(f'<g><title>{escape(tip)}</title>')
    s.append(f'<line x1="{x0:.1f}" x2="{x1:.1f}" y1="{y:.1f}" y2="{y:.1f}" stroke="{COL[k]}" stroke-width="2"/>')
    s.append(f'<circle cx="{x0:.1f}" cy="{y:.1f}" r="5" fill="#ffffff" stroke="{COL[k]}" stroke-width="2"/>')
    s.append(f'<circle cx="{x1:.1f}" cy="{y:.1f}" r="6" fill="{COL[k]}" stroke="#ffffff" stroke-width="2"/>')
    s.append(text(x1 + 12, y - 2, NAME[k], 12, INK, weight="600"))
    s.append(text(x1 + 12, y + 13, f"${fix[k]+ref[k]:.2f} · ${(fix[k]+ref[k])/max(passed[k],1):.2f}/pass", 11, INK2))
    s.append('</g>')
s.append('</svg>')
open(f"{OUT}/cost_quality.svg", "w").write("\n".join(s))

# ---------- chart 2 ----------
W, H, L, R, T, B = 720, 330, 200, 24, 70, 52
pw, ph = W - L - R, H - T - B
lo, hi = 0.01, 2.0
X = lambda v: L + pw * (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
rowh = ph / len(CARDS)
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t2">',
     f'<title id="t2">Fix cost per card and referee verdict, three fixer models</title>', f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
     text(24, 24, "Fix cost per card (log scale) and blind-referee verdict", 15, INK, weight="600"),
     text(24, 42, "Filled = PASS, hollow = GAP. Referee cost (~$0.31–0.48 per card, Opus) is not included here.", 12, INK2)]
lx = 24
for k in ORDER:  # legend
    s.append(f'<circle cx="{lx+6}" cy="58" r="5" fill="{COL[k]}"/>'); s.append(text(lx + 16, 62, NAME[k], 12, INK)); lx += 110
for v in (0.01, 0.03, 0.1, 0.3, 1.0):
    s.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{T}" y2="{T+ph}" stroke="{GRID}" stroke-width="1"/>')
    s.append(text(X(v), T + ph + 18, f"${v:g}", 11, INK2, "middle"))
s.append(text(L + pw / 2, H - 10, "Fix cost (USD, log scale)", 12, INK2, "middle"))
for i, c in enumerate(CARDS):
    cy = T + rowh * (i + 0.5)
    s.append(text(L - 12, cy + 4, c, 12, INK, "end"))
    for j, k in enumerate(ORDER):
        v = cardfix[(k, c)]; ok = verdict[(k, c)] == "PASS"
        y = cy + (j - 1) * 7  # small vertical offset so marks never overlap
        tip = f"{NAME[k]} · {c}: fix ${v:.3f}, referee {verdict[(k, c)]}"
        fill = COL[k] if ok else "#ffffff"
        s.append(f'<g><title>{escape(tip)}</title><circle cx="{X(v):.1f}" cy="{y:.1f}" r="5.5" fill="{fill}" stroke="{COL[k] if not ok else "#ffffff"}" stroke-width="2"/></g>')
s.append('</svg>')
open(f"{OUT}/per_card.svg", "w").write("\n".join(s))
print("ok")
