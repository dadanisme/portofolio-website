from .curves import *

# ---------- regions and puppets
class R:
    """A leather region: shape, colour ramp, list of holes."""
    def __init__(s, shape, ramp="gold", holes=(), bands=5, bw=None, line=None, solid=None):
        s.shape = fix(shape); s.ramp = ramp; s.holes = list(holes); s.bands = bands; s.bw = bw; s.line = line; s.solid = solid

RAMPS = {  # light edge -> deep heart, stepped like sungging
    "gold": ["#fff0b0", "#f7cf5e", "#e0a52f", "#b9771c", "#84500f"],
    "red": ["#ffd2c0", "#f58a6c", "#dc4a2e", "#ae2318", "#6f100d"],
    "green": ["#e4f2b4", "#a5cf72", "#4f9f55", "#1f6f47", "#0d4230"],
    "blue": ["#cfe6f5", "#86b9e0", "#3f7fc0", "#234f93", "#142a5c"],
    "pink": ["#ffe6e6", "#ffb9c0", "#f07f95", "#c9486b", "#8a2347"],
    "black": ["#5a4a44", "#3a2c28", "#251916", "#180f0d", "#0e0807"],
    "skin": ["#ffe2a6", "#f3c26a", "#e3a243", "#cf862c", "#b56d1f"],
    "face": ["#fff4e0", "#ffe9c8", "#ffe0b4", "#fbd6a2", "#f3c78c"],
    "white": ["#ffffff", "#f8efdc", "#eadcc0", "#d6c29c", "#bca377"],
    "teal": ["#d5f2ea", "#8ed6c6", "#3fa596", "#1c7168", "#0c433f"],
    "violet": ["#eadcf5", "#c0a0dc", "#8a62b5", "#5b3a86", "#341d55"],
}
def _path(g):
    b = skia.PathBuilder() if hasattr(skia, "PathBuilder") else skia.Path()
    for p in polys(g):
        for ring in [p.exterior, *p.interiors]:
            c = list(ring.coords)
            b.moveTo(*c[0][:2]); [b.lineTo(*q[:2]) for q in c[1:-1]]; b.close()
    path = b.detach() if hasattr(b, "detach") else b
    path.setFillType(skia.PathFillType.kEvenOdd); return path
def _paint(hexc, a=1.0): return skia.Paint(Color=skia.Color(int(hexc[1:3], 16), int(hexc[3:5], 16), int(hexc[5:7], 16), int(a*255)), AntiAlias=True)
def _strokep(hexc, w, a=1.0): p = _paint(hexc, a); p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join); return p

class Puppet:
    def __init__(s, regions): s.regions = regions
    @property
    def leather(s): return fix(unary_union([r.shape for r in s.regions]))
    @property
    def cut(s):
        """Holes survive only where no later region covers them."""
        out = []; above = None
        for r in reversed(s.regions):
            h = [x for x in r.holes if above is None or not above.intersects(x)]
            out += h; above = r.shape if above is None else above.union(r.shape)
        return out
    def bounds(s, pad=8):
        b = np.array([r.shape.bounds for r in s.regions]); return b[:, 0].min()-pad, b[:, 1].min()-pad, b[:, 2].max()+pad, b[:, 3].max()+pad

def raster(pup, scale, bounds=None, mode="mask"):
    """Painter's order: each region is laid down, then its own holes are cut, so later leather covers earlier cuts."""
    x0, y0, x1, y1 = bounds or pup.bounds(); W, H = math.ceil((x1-x0)*scale), math.ceil((y1-y0)*scale)
    S = skia.Surface(W, H); c = S.getCanvas(); c.clear(0); c.scale(scale, scale); c.translate(-x0, -y0)
    clear = skia.Paint(BlendMode=skia.BlendMode.kClear, AntiAlias=True)
    for r in pup.regions:
        path = _path(r.shape); holes = _path(MultiPolygon([p for h in r.holes for p in polys(h)])) if r.holes else None
        if mode == "mask": c.drawPath(path, _paint("#ffffff"))
        else:
            ramp = RAMPS[r.ramp]; c.drawPath(path, _paint(r.solid or ramp[0]))
            if not r.solid:
                b = r.shape.bounds; bw = r.bw or max(2.2, min(b[2]-b[0], b[3]-b[1])/(2.6*r.bands))
                for k in range(1, r.bands):
                    g = r.shape.buffer(-bw*k)
                    if g.is_empty: break
                    c.drawPath(_path(g), _paint(ramp[min(k, 4)]))
            c.drawPath(path, _strokep(r.line or "#2a0f06", 2.0))
            if holes is not None: c.drawPath(holes, _strokep("#fbe6a4", 1.6, .8))
        if holes is not None: c.drawPath(holes, clear)
    return S.makeImageSnapshot()
