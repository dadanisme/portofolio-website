"""Shared helpers for the crew puppets (dalang, lamp, army, gamelan)."""
from figure import *
from shapely.geometry import box

RAMPS.update({
    "indigo": ["#6a68a8","#3d3a78","#2b285a","#1d1b42","#12112c"],
    "sogan":  ["#b98552","#86552f","#5e3719","#40230f","#2a1609"],
    "coal":   ["#6b5850","#42332e","#2b201d","#1c1413","#100b0a"],
    "brass":  ["#fff3bd","#f2cc62","#d29b2e","#a26c18","#6e450d"],
})
RIM = "#f4bd55"

def U(*g): return fix(unary_union(list(g)))
def rim(shape, w=8, light=(0,-1400), col=RIM, cover=None):
    """Warm lamp light on the edge of a solid shape that faces the lamp."""
    c = shape.centroid; dx, dy = light[0]-c.x, light[1]-c.y; L = math.hypot(dx, dy)
    g = shape.difference(move(shape, -dx/L*w, -dy/L*w))
    if cover is not None: g = g.difference(cover)
    g = U(*[p for p in polys(g) if p.area > 12]) if not g.is_empty else g
    return R(g, "brass", solid=col, line=col)
def lines(pts_list, shape, seq="iring", s=1.0):
    """Rows of holes along free curves, kept inside shape."""
    out = []; inner = shape.buffer(-4)
    for p in pts_list: out += along(LineString(curve(p, False, 10)), scale_seq(SEQ[seq], s), inner)
    return out
def rosette(x, y, r, n=8):
    return [turn(move(item("drop", r*.72, r*.34), x-r*.6, y), i*360/n, (x, y)) for i in range(n)] + [Point(x, y).buffer(r*.17)]
