from .curves import *

# ---------- letters
def glyphs(text, font, size, track=0):
    """Outline each letter as shapely geometry on a baseline at y=0."""
    tf = font if isinstance(font, skia.Typeface) else skia.Typeface.MakeFromFile(font); f = skia.Font(tf, size); f.setSubpixel(True)
    ids = f.textToGlyphs(text); adv = f.getWidths(ids); x = 0; out = []
    for gid, a in zip(ids, adv):
        path = f.getPath(gid); rings = []
        if path is not None and not path.isEmpty():
            m = skia.PathMeasure(path, False, 4)
            while True:
                L = m.getLength()
                if L > 0:
                    n = max(12, int(L/size*160)); pts = []
                    for i in range(n):
                        pt, _ = m.getPosTan(L*i/n); pts.append((pt.x()+x, pt.y()))
                    q = np.array(pts); sa = float(np.sum(q[:, 0]*np.roll(q[:, 1], -1)-np.roll(q[:, 0], -1)*q[:, 1]))/2
                    rings.append((sa, Polygon(pts).buffer(0)))
                if not m.nextContour(): break
        g = Polygon()
        if rings:
            big = max(rings, key=lambda r: abs(r[0])); sg = 1 if big[0] > 0 else -1
            g = unary_union([r[1] for r in rings if r[0]*sg > 0])
            inner = [r[1] for r in rings if r[0]*sg < 0]
            if inner: g = g.difference(unary_union(inner))
        out.append(fix(g)); x += a + track
    return out
