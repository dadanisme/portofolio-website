from .curves import *

# ---------- holes (tatah)
def _dash(l, w): return LineString([(-l/2+w/2, 0), (l/2-w/2, 0)]).buffer(w/2, 6) if l > w else Point(0, 0).buffer(w/2, 10)
def _drop(l, w): return blob([(-l/2, 0, 'c'), (-.1*l, w*.42), (l*.28, w*.5), (l/2, 0), (l*.28, -w*.5), (-.1*l, -w*.42)], 6)
def _moon(l, w): return Point(0, 0).buffer(l/2, 14).difference(Point(0, w*.62).buffer(l*.52, 14))
def _diamond(l, w): return Polygon([(-l/2, 0), (0, w/2), (l/2, 0), (0, -w/2)])
def _tooth(l, w): return Polygon([(-l/2, -w/2), (l/2, -w/2), (0, w/2)])
def item(kind, l, w):
    return {"dash": _dash, "dot": lambda l, w: Point(0, 0).buffer(w/2, 10), "drop": _drop,
            "moon": _moon, "diamond": _diamond, "tooth": _tooth}[kind](l, w)

def along(line, seq, margin_in=None, start=0.0, closed=None):
    """Place a repeating sequence [(kind, length, width, gap)] along a line, fitted to close evenly."""
    L = line.length; unit = sum(s[1]+s[3] for s in seq)
    if L < unit*.6: return []
    reps = max(1, round(L/unit)); k = L/(reps*unit); out = []; pos = start
    pr = prep(margin_in) if margin_in is not None else None
    for _ in range(reps):
        for kind, l, w, gap in seq:
            c = (pos + l*k/2) % L; pos += (l+gap)*k
            p = line.interpolate(c); q = line.interpolate(min(c+.8, L)); r = line.interpolate(max(c-.8, 0))
            ang = math.degrees(math.atan2(q.y-r.y, q.x-r.x))
            g = aff.translate(aff.rotate(item(kind, l*min(k, 1.15), w), ang, origin=(0, 0)), p.x, p.y)
            if pr is None or pr.contains(g): out.append(g)
    return out

SEQ = {
    "bubukan": [("dot", 5, 5, 5)],
    "tratasan": [("dash", 15, 4.6, 5), ("dash", 15, 4.6, 5), ("dot", 5, 5, 5)],
    "iring": [("dash", 13, 4.6, 4.6), ("dot", 4.8, 4.8, 4.6)],
    "untu": [("tooth", 8, 8, 1.5)],
    "masmasan": [("moon", 15, 11, 3), ("dot", 5, 5, 3)],
    "wajikan": [("diamond", 14, 9, 3.5), ("dot", 4, 4, 3.5)],
    "patran": [("drop", 17, 9, 3.5)],
}
def scale_seq(seq, s): return [(k, l*s, w*s, g*s) for k, l, w, g in seq]

def contour(shape, d, seq="tratasan", s=1.0, keep=3.0):
    """Row of holes following the outline at depth d."""
    q = scale_seq(SEQ[seq] if isinstance(seq, str) else seq, s); inner = shape.buffer(-keep); holes = []
    if inner.is_empty: return holes
    for p in polys(shape.buffer(-d)):
        if p.area < 40*s*s: continue
        for ring in [p.exterior, *p.interiors]:
            holes += along(LineString(ring.coords), q, inner)
    return holes

def fill(shape, cell, make, margin=6, skew=0.0, rot=0):
    """Tile a motif generator make(cx, cy, i, j) -> [polygons] inside the shape."""
    a = shape.buffer(-margin)
    if a.is_empty: return []
    pr = prep(a); x0, y0, x1, y1 = a.bounds; cw, ch = cell; out = []
    cx, cy = (x0+x1)/2, (y0+y1)/2; R = math.hypot(x1-x0, y1-y0)/2 + max(cell)
    ni, nj = int(R/cw)+2, int(R/ch)+2; cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for j in range(-nj, nj+1):
        for i in range(-ni, ni+1):
            lx, ly = (i + (j % 2)*skew)*cw, j*ch
            for g in make(0, 0, i, j):
                h = aff.translate(aff.rotate(aff.translate(g, lx, ly), rot, origin=(0, 0)), cx, cy)
                if pr.contains(h): out.append(h)
    return out

def m_kawung(s):
    def f(x, y, i, j):
        return [turn(move(_drop(s*.62, s*.34), -s*.36, 0), a, (0, 0)) for a in (45, 135, 225, 315)] + [Point(0, 0).buffer(s*.06)]
    return (s, s), f, .0
def m_scales(s):
    def f(x, y, i, j): return [Point(0, 0).buffer(s*.46, 16).difference(Point(0, s*.24).buffer(s*.46, 16))]
    return (s, s*.55), f, .5
def m_star(s):
    def f(x, y, i, j): return [turn(move(_drop(s*.36, s*.17), -s*.24, 0), a, (0, 0)) for a in range(0, 360, 60)]
    return (s, s*.86), f, .5
def m_dots(s, r=.2):
    def f(x, y, i, j): return [Point(0, 0).buffer(s*r)]
    return (s, s*.86), f, .5
def m_diamond(s):
    def f(x, y, i, j): return [_diamond(s*.72, s*.72)]
    return (s, s*.5), f, .5
def m_parang(s):
    def f(x, y, i, j): return [_drop(s*.9, s*.42)] if j % 2 == 0 else [_dash(s*.62, s*.1)]
    return (s, s*.42), f, .5
def pattern(shape, m, margin=6, rot=0): c, f, sk = m; return fill(shape, c, f, margin, sk, rot)

def slits(lines, w=4, margin_in=None, dash=None):
    """Thin cut lines (seritan, face lines). lines are point lists."""
    out = []
    for ln in lines:
        g = LineString(curve(ln, False, 8)).buffer(w/2, 6)
        if dash:
            g = unary_union(along(LineString(curve(ln, False, 8)), [("dash", dash, w, dash*.35)]))
        if margin_in is not None: g = g.intersection(margin_in)
        out += polys(g)
    return out
