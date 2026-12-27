"""Gamelan seen from behind the screen: one low row, 1600 wide, base at y = 0."""
from .common import *

K = "#3a1606"
def S(g, ramp, holes=(), bw=4, bands=4, line=K): return R(g, ramp, holes, bands=bands, bw=bw, line=line)
def disc(x, y, r): return Point(x, y).buffer(r, 40)
def beads(pts, g, seq="iring", s=.9): return lines([pts], g, seq, s)

def naga(x, y, s, k=1.0, ramp="gold"):
    """Carved serpent finial: a rising neck with open jaws and a flame crest, facing direction s."""
    P = lambda u, v: (x+u*s*k, y-v*k)
    out = []
    for b, t, w in (((-4,34),(-44,62),22), ((6,56),(-22,100),22), ((24,70),(20,112),18)):
        out.append(leaf_r(P(*b), P(*t), w*k, .18*s, "red"))
    neck = stroke([P(-12,0), P(6,24), P(8,52), P(28,70)], [30*k,26*k,24*k,28*k], n=10)
    out.append(S(neck, ramp, beads([P(-8,4), P(6,26), P(9,52), P(24,67)], neck, "bubukan", .8), 3, 3))
    low = stroke([P(20,54), P(46,50), P(58,62)], [16*k,12*k,4*k], n=8); out.append(S(low, ramp, [], 3, 3))
    top = blob([P(12,66), P(20,86), P(40,90), P(56,82), P(66,92), P(74,88), P(66,70), P(42,66)], 10)
    out.append(S(top, ramp, [disc(*P(34,78), 5.5*k)] + slits([[P(44,73), P(62,74)]], 3.5, top), 3, 3))
    return out

def carved_panel(g, ramp, cx, cy, w, h_, n=3):
    """A frieze: contour row plus a run of paired vine curls with flowers between."""
    holes = contour(g, 9, "tratasan", .9)
    inner = g.buffer(-17); step = w/n
    for i in range(n):
        x = cx - w/2 + step*(i+.5)
        for s in (-1, 1):
            c = curl(x+s*step*.26, cy, h_*.36, math.pi/2 if s < 0 else math.pi/2, 1.15*s, 7.5, 4.5)
            holes += polys(c.intersection(inner))
            holes += polys(leaf((x+s*step*.1, cy+h_*.2), (x+s*step*.02, cy-h_*.36), h_*.2, .12*s).intersection(inner).difference(c.buffer(4)))
        holes += rosette(x+step*.5, cy, min(h_*.24, step*.1), 6) if i < n-1 else []
    return R(g, ramp, [q for q in holes if q.area > 6], bands=4, bw=5, line=K)

def gong(cx, cy, r):
    g = disc(cx, cy, r)
    h = along(LineString(disc(cx, cy, r*.84).exterior.coords), [("dot",6.5,6.5,9)], g)
    h += along(LineString(disc(cx, cy, r*.64).exterior.coords), [("dash",20,5.5,9),("dot",5.5,5.5,9)], g)
    h += rosette(cx, cy, r*.4, 10)
    return [S(g, "brass", h, r/11, 5), S(disc(cx, cy, r*.14), "brass", [disc(cx, cy, r*.05)], 3)]

def gayor(x0, x1):
    out = []; mid = (x0+x1)/2; w = x1-x0
    for x, s in ((x0+34, 1), (x1-34, -1)):
        post = stroke([(x,-34),(x,-262)], [28,22]); out.append(S(post, "red", beads([(x,-44),(x,-252)], post, "wajikan", 1.0)))
        for y in (-60,-150,-236):
            kn = ellipse(x, y, 21, 9); out.append(S(kn, "gold", [], 2.5, 3))
        ft = blob([(x-44,0,'c'),(x+44,0,'c'),(x+38,-20),(x+14,-28),(x+12,-42),(x-12,-42),(x-14,-28),(x-38,-20)], 8)
        out.append(S(ft, "red", along(LineString([(x-34,-11),(x+34,-11)]), SEQ["iring"], ft)))
    # hanging cords and gongs
    for gx, gy, r in ((x0+w*.34, -134, 96), (x0+w*.725, -160, 70)):
        cord = U(stroke([(gx-r*.55,gy-r*.78),(gx,-266)], [6,6]), stroke([(gx+r*.55,gy-r*.78),(gx,-266)], [6,6]))
        out.append(S(cord, "sogan", [], 2)); out += gong(gx, gy, r)
    # the beam arches up to a jewel
    top = [(x0+34,-262),(x0+w*.25,-270),(mid,-276),(x1-w*.25,-270),(x1-34,-262)]
    beam = stroke(top, [30,34,42,34,30], n=12)
    out.append(S(beam, "red", beads(top, beam, "masmasan", 1.0), 5, 4))
    for s, x in ((-1, x0+34), (1, x1-34)): out += naga(x, -262, s, .66)
    for dx, ang in ((-52,-.25),(52,.25)): out.append(leaf_r((mid+dx*.3,-290),(mid+dx*1.6,-304),22,ang,"green"))
    out.append(leaf_r((mid,-292),(mid,-336),34,0,"gold"))
    j = disc(mid,-286,19); out.append(S(j, "gold", rosette(mid,-286,13,6), 3, 3))
    return out

def bonang(x0, x1, n=6):
    out = []; w = x1-x0; mid = (x0+x1)/2
    for s, x in ((-1, x0+16), (1, x1-16)): out += naga(x-s*6, -78, s, .7)
    step = (w-70)/n
    for i in range(n):
        x = x0+35+step*(i+.5); r = step*.44
        pot = blob([(x-r*.8,-84,'c'),(x+r*.8,-84,'c'),(x+r,-108),(x+r*.86,-128),(x+r*.3,-138),(x+r*.22,-152),(x,-158),(x-r*.22,-152),(x-r*.3,-138),(x-r*.86,-128),(x-r,-108)], 8)
        h = along(LineString(curve([(x-r*.82,-122),(x,-132),(x+r*.82,-122)],False,10)), scale_seq(SEQ["bubukan"],1.0), pot.buffer(-3))
        h += along(LineString([(x-r*.8,-101),(x+r*.8,-101)]), [("diamond",13,9,5),("dot",4.5,4.5,5)], pot.buffer(-3))
        out.append(S(pot, "brass", h, 4, 5))
    rail = blob([(x0+6,-92,'c'),(x1-6,-92,'c'),(x1-10,-72,'c'),(x0+10,-72,'c')], 4)
    out.append(S(rail, "gold", along(LineString([(x0+18,-82),(x1-18,-82)]), SEQ["wajikan"], rail), 3, 3))
    base = blob([(x0+22,-74,'c'),(x1-22,-74,'c'),(x1-26,-44),(x1-40,-20,'c'),(x1-20,0,'c'),(x1-84,0,'c'),(x1-96,-14),(mid+40,-18),(mid,-6),(mid-40,-18),(x0+96,-14),(x0+84,0,'c'),(x0+20,0,'c'),(x0+40,-20,'c'),(x0+26,-44)], 8)
    out.append(carved_panel(base, "red", mid, -46, w-80, 52, 4))
    return out

def saron(x0, x1, n=7):
    out = []; w = x1-x0; mid = (x0+x1)/2
    # end boards rise in a scroll
    for s, x in ((1, x0), (-1, x1)):
        end = blob([(x,0,'c'),(x+s*8,-70),(x-s*4,-128),(x+s*10,-166),(x+s*40,-172),(x+s*56,-150),(x+s*40,-136),(x+s*52,-112),(x+s*64,-60),(x+s*62,0,'c')], 10)
        out.append(S(end, "red", contour(end, 10, "bubukan", 1.0) + polys(curl(x+s*26, -147, 17, 0 if s > 0 else math.pi, 1.3*s, 7, 4).intersection(end.buffer(-5))), 5, 4))
    step = (w-116)/n
    for i in range(n):
        x = x0+58+step*(i+.5); top = -158 + i*4
        bar = blob([(x-step*.44,top+10),(x-step*.2,top),(x+step*.2,top),(x+step*.44,top+10),(x+step*.44,-106,'c'),(x-step*.44,-106,'c')], 6)
        out.append(S(bar, "brass", [disc(x, top+15, 5.5)] + [disc(x, top+31, 3.6), disc(x, top+42, 3.6)], 3.4, 4))
    # a mallet left resting across the keys
    ha = stroke([(mid-78,-148),(mid+60,-170)], [9,9]); out.append(S(ha, "sogan", [], 2, 3))
    hd = turn(box(mid+48,-192,mid+76,-150).buffer(-7).buffer(7), -10, (mid+62,-171)); out.append(S(hd, "red", [disc(mid+62,-171,6)], 3, 3))
    rail = blob([(x0+40,-110,'c'),(x1-40,-110,'c'),(x1-44,-90,'c'),(x0+44,-90,'c')], 4)
    out.append(S(rail, "gold", along(LineString([(x0+54,-100),(x1-54,-100)]), SEQ["iring"], rail), 3, 3))
    box_ = blob([(x0+52,-92,'c'),(x1-52,-92,'c'),(x1-56,-26),(x1-40,0,'c'),(x1-100,0,'c'),(mid+30,-22),(mid,-10),(mid-30,-22),(x0+100,0,'c'),(x0+40,0,'c'),(x0+56,-26)], 8)
    out.append(carved_panel(box_, "green", mid, -55, w-124, 56, 3))
    return out

def kendhang(x0, x1):
    out = []; mid = (x0+x1)/2; w = x1-x0
    # crossed legs of the stand, curled at the feet
    for a, b in (((x0+40,0),(mid+58,-112)), ((x1-40,0),(mid-58,-112))):
        g = stroke([a, ((a[0]+b[0])/2, (a[1]+b[1])/2-4), b], [26,24,22]); out.append(S(g, "red", beads([a, b], g, "iring", 1.0), 4, 4))
    for s, x in ((1, x0+40), (-1, x1-40)):
        c = curl(x-s*14, -24, 18, 0 if s > 0 else math.pi, 1.15*s, 15, 7, lead=[(x+s*22,-9)])
        out.append(S(c, "gold", [], 3, 3))
    hub = disc(mid, -62, 25); out.append(S(hub, "gold", rosette(mid,-62,17,8), 3, 3))
    for x in (mid-70, mid+70): out.append(S(stroke([(x,-108),(x,-138)], [20,26]), "gold", [], 3, 3))
    # the drum: a barrel, wider towards one head, laced in zigzag
    body = blob([(x0+20,-216,'c'),(x0+80,-236),(mid-14,-240),(x1-76,-222),(x1-30,-204,'c'),(x1-30,-148,'c'),(x1-76,-128),(mid-14,-112),(x0+80,-116),(x0+20,-134,'c')], 10)
    lace = []; n = 8; xs = np.linspace(x0+36, x1-46, n)
    zz = []
    for i, x in enumerate(xs):
        zz.append((x, -221 if i % 2 == 0 else -131))
    for a, b in zip(zz, zz[1:]):
        lace += polys(stroke([a, b], [6,6], smooth=False).intersection(body.buffer(-7)))
    lace += [disc((a[0]+b[0])/2+0, -176, 0.1) for a, b in ()]
    for i in range(1, n-1, 1):
        lace += polys(move(item("diamond", 16, 24), xs[i], -200 if i % 2 else -152).intersection(body.buffer(-7)))
    for y in (-226, -126):
        lace += beads([(x0+40,y+6),(mid-16,y-4),(x1-50,y+6)], body, "bubukan", .9)
    out.append(S(body, "sogan", lace, 7, 5))
    for x, rr in ((x0+20, 46), (x1-30, 33)):
        hoop = ellipse(x, -176, 17, rr); out.append(S(hoop, "gold", along(LineString(ellipse(x,-176,8,rr-10).exterior.coords), [("dot",5,5,6)], hoop), 3, 3))
    belt = blob([(mid-28,-240,'c'),(mid+2,-239,'c'),(mid+2,-113,'c'),(mid-28,-112,'c')], 4)
    out.append(S(belt, "red", along(LineString([(mid-13,-232),(mid-13,-120)]), SEQ["wajikan"], belt), 3, 3))
    return out

def gamelan():
    regs = gayor(-800, -350) + bonang(-338, 130) + saron(150, 520) + shift(kendhang(540, 800), 0, -16)
    # a low plank floor ties the row together
    plank = box(-800, -13, 800, 1)
    regs.append(S(plank, "sogan", along(LineString([(-792,-6),(792,-6)]), scale_seq(SEQ["iring"],.8), plank), 2.5, 2))
    return {"parts":{"body":regs}, "joints":{}}
