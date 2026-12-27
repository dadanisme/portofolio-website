import math, random
import numpy as np, skia
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box
from shapely.ops import unary_union
from shapely.prepared import prep
from shapely import affinity as aff

TAU = math.tau

# ---------- curves
def curve(pts, closed=False, n=14):
    """Centripetal Catmull-Rom through pts. A point (x, y, 'c') is a sharp corner."""
    P = [(p[0], p[1]) for p in pts]; C = [len(p) > 2 for p in pts]; m = len(P)
    out = []
    segs = m if closed else m - 1
    for i in range(segs):
        p1, p2 = P[i], P[(i + 1) % m]
        p0 = P[(i - 1) % m] if (closed or i > 0) else (2*p1[0]-p2[0], 2*p1[1]-p2[1])
        p3 = P[(i + 2) % m] if (closed or i + 2 < m) else (2*p2[0]-p1[0], 2*p2[1]-p1[1])
        if C[i]: p0 = (2*p1[0]-p2[0], 2*p1[1]-p2[1])
        if C[(i + 1) % m]: p3 = (2*p2[0]-p1[0], 2*p2[1]-p1[1])
        d1 = max(math.hypot(p1[0]-p0[0], p1[1]-p0[1]) ** .5, 1e-4)
        d2 = max(math.hypot(p2[0]-p1[0], p2[1]-p1[1]) ** .5, 1e-4)
        d3 = max(math.hypot(p3[0]-p2[0], p3[1]-p2[1]) ** .5, 1e-4)
        def tang(a, b, c, da, db):
            return [(b[k]-a[k])/da - (c[k]-a[k])/(da+db) + (c[k]-b[k])/db for k in (0, 1)]
        t1 = [v*d2 for v in tang(p0, p1, p2, d1, d2)]
        t2 = [v*d2 for v in tang(p1, p2, p3, d2, d3)]
        for s in range(n):
            t = s/n; a = 2*t**3-3*t*t+1; b = t**3-2*t*t+t; c = -2*t**3+3*t*t; d = t**3-t*t
            out.append((a*p1[0]+b*t1[0]+c*p2[0]+d*t2[0], a*p1[1]+b*t1[1]+c*p2[1]+d*t2[1]))
    if not closed: out.append(P[-1])
    return out

def fix(g):
    g = g if g.is_valid else g.buffer(0)
    return g

def blob(pts, n=14):
    return fix(Polygon(curve(pts, True, n)))

def stroke(pts, widths, n=14, smooth=True, cap="round"):
    """Variable-width stroke. widths are full widths at each control point."""
    line = np.array(curve(pts, False, n) if smooth else [p[:2] for p in pts], float)
    k = np.linspace(0, len(widths)-1, len(line)); w = np.interp(k, range(len(widths)), widths)/2
    d = np.gradient(line, axis=0); L = np.hypot(d[:, 0], d[:, 1]); L[L == 0] = 1
    nrm = np.stack([-d[:, 1]/L, d[:, 0]/L], 1)
    a = line + nrm*w[:, None]; b = line - nrm*w[:, None]
    parts = []
    for i in range(len(line)-1):
        q = Polygon([a[i], a[i+1], b[i+1], b[i]])
        if q.area > 1e-6: parts.append(q.buffer(0) if not q.is_valid else q)
    step = max(1, len(line)//60)
    for i in range(0, len(line), step):
        if w[i] > .15: parts.append(Point(line[i]).buffer(w[i], 12))
    if cap == "round" and w[-1] > .15: parts.append(Point(line[-1]).buffer(w[-1], 12))
    return fix(unary_union(parts))

def spiral_pts(cx, cy, r0, r1, a0, turns, n=40, power=1.0):
    """Points from radius r0 at angle a0 winding in to r1."""
    return [(cx + (r0+(r1-r0)*(t**power))*math.cos(a0+TAU*turns*t),
             cy + (r0+(r1-r0)*(t**power))*math.sin(a0+TAU*turns*t)) for t in np.linspace(0, 1, n)]

def curl(cx, cy, r, a0, turns=1.3, w0=10, w1=3, inner=.18, lead=()):
    """Vine curl (ukel) with optional lead-in points, ending in a bud."""
    pts = list(lead) + spiral_pts(cx, cy, r, r*inner, a0, turns, n=int(18*abs(turns))+6, power=.85)
    s = stroke(pts, [w0, (w0+w1)/2, w1], n=4)
    end = pts[-1]
    return fix(unary_union([s, Point(end).buffer(max(w1*1.25, r*.11), 16)]))

def leaf(base, tip, width, bend=.25, sharp=True):
    """Pointed leaf from base to tip; bend pushes the belly sideways."""
    bx, by = base; tx, ty = tip; dx, dy = tx-bx, ty-by; L = math.hypot(dx, dy) or 1
    ux, uy = dx/L, dy/L; nx, ny = -uy, ux
    def P(t, s): return (bx+dx*t+nx*(s*width/2+bend*L*math.sin(math.pi*t)*.6), by+dy*t+ny*(s*width/2+bend*L*math.sin(math.pi*t)*.6))
    pts = [(bx, by, 'c'), P(.22, .8), P(.45, 1), P(.75, .62), (tx, ty, 'c'), P(.75, -.5), P(.45, -.85), P(.2, -.7)]
    return blob(pts, 8)

def ellipse(cx, cy, rx, ry, rot=0, n=32):
    return aff.rotate(aff.scale(Point(0, 0).buffer(1, n), rx, ry), rot, origin=(0, 0)).__class__(
        aff.translate(aff.rotate(aff.scale(Point(0, 0).buffer(1, n), rx, ry), rot, origin=(0, 0)), cx, cy).exterior)

def mirror(g, x=0): return aff.scale(g, -1, 1, origin=(x, 0))
def move(g, dx, dy): return aff.translate(g, dx, dy)
def turn(g, deg, o): return aff.rotate(g, deg, origin=o)
def grow(g, s, o): return aff.scale(g, s, s, origin=o)
def polys(g):
    if g.is_empty: return []
    if isinstance(g, Polygon): return [g]
    return [p for p in g.geoms if isinstance(p, Polygon)]
