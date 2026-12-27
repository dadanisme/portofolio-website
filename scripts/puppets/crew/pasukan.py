"""The rampogan: ten small helpers, facing right, each with the tool of its trade. Frames a and b swap legs."""
from .common import *

K = "#3a1606"
def S(g, ramp, holes=(), bw=2.6, bands=3, line=K): return R(g, ramp, holes, bands=bands, bw=bw, line=line)
def cloth(g, ramp, m=None, rot=0, s=.66, row="tratasan", bands=4):
    h = contour(g, 6.5, row, s)
    if m: h += pattern(g.buffer(-12.5), m, margin=.3, rot=rot)
    return R(g, ramp, h, bands=bands, bw=3, line=K)
def band(p, q, w, ramp="gold"):
    g = stroke([p, q], [w, w], smooth=False); return S(g, ramp, along(LineString([p, q]), [("dot",4,4,3.6)], g.buffer(-1.6)) if w >= 9 else [], 1.8)
def shaft(pts, w=10, ramp="sogan"):
    ws = [w]*len(pts); g = stroke(pts, ws, smooth=len(pts) > 2)
    return S(g, ramp, along(LineString(curve(pts, False, 10) if len(pts) > 2 else pts), [("dash",13,3.6,9)], g.buffer(-2.6)), 1.8, line="#f0b650" if ramp == "sogan" else K)
def disc(x, y, r): return Point(x, y).buffer(r, 32)

# ---------- legs
def leg(hip, knee, ank, toe, skin, ramp, motif):
    """toe: angle of the foot in degrees (0 flat, positive = toe down)."""
    out = []
    sh = stroke([knee, ank], [23, 13]); out.append(S(sh, skin))
    ft = blob([(-8,-13),(6,-15),(18,-9),(38,-6),(40,1),(14,2),(-10,2),(-12,-5)], 8)
    ft = move(turn(ft, toe, (0, -6)), ank[0], ank[1]+8)
    out.append(S(ft, skin, slits([[(ank[0]+24, ank[1]+5),(ank[0]+36, ank[1]+6)]], 2, ft.buffer(-1)) if toe == 0 else []))
    out.append(band((ank[0]-9, ank[1]-6), (ank[0]+9, ank[1]-6), 9, "red"))
    th = stroke([hip, ((hip[0]+knee[0])/2, (hip[1]+knee[1])/2), knee], [48, 40, 27], n=10)
    out.append(cloth(th, ramp, motif, s=.62, row="bubukan", bands=3))
    dx, dy = knee[0]-hip[0], knee[1]-hip[1]; L = math.hypot(dx, dy); nx, ny = -dy/L*16, dx/L*16
    out.append(band((knee[0]-nx, knee[1]-ny), (knee[0]+nx, knee[1]+ny), 11, "gold"))
    return out

def legs(frame, skin, near, far, m1, m2):
    """Returns (far leg, near leg)."""
    if frame == 0:   # near knee lifted high, far leg pushing off behind
        f = leg((-10,-118), (-30,-68), (-55,-29), 34, skin, far, m2)
        n = leg((8,-116), (52,-92), (44,-38), 14, skin, near, m1)
    else:            # far leg strides forward and lands, near leg trails
        f = leg((6,-116), (32,-66), (54,-8), 0, skin, far, m2)
        n = leg((-6,-116), (-24,-62), (-42,-9), 0, skin, near, m1)
    return f, n

# ---------- body
def torso(ramp, m, skin, belly=0, sash="red"):
    out = []
    t = blob([(-10,-214),(8,-216),(30,-200),(34+belly,-166),(30+belly,-138),(26,-114),(-26,-114),(-24,-150),(-36,-190),(-30,-210)], 12)
    out.append(cloth(t, ramp, m, s=.64))
    k = stroke([(-16,-112),(-52,-108),(-72,-78),(-70,-48)], [20,26,18,3], n=10)   # sash tail flying behind
    out.append(cloth(k, sash, None, s=.55, row="bubukan", bands=3))
    b = stroke([(-28,-118),(0,-110),(28+belly*.4,-118)], [17,21,17]); out.append(S(b, "gold", lines([[(-26,-118),(0,-110),(26+belly*.4,-118)]], b, "wajikan", .6), 2.2))
    neck = stroke([(0,-208),(6,-228)], [22,20]); out.append(S(neck, skin))
    col = stroke([(-26,-210),(0,-196),(24,-208)], [7,15,7], n=10); out.append(S(col, "gold", lines([[(-22,-209),(0,-196),(20,-207)]], col, "bubukan", .65), 2.4))
    return out

def arm_(sh, el, hd, skin, fist=True):
    """A thin arm with an armlet and bracelet; the fist closes on whatever is at hd."""
    out = [S(U(stroke([sh, el], [20, 14]), stroke([el, hd], [14, 9])), skin, [disc(sh[0], sh[1], 2.8), disc(el[0], el[1], 2.4)])]
    mx, my = sh[0]+(el[0]-sh[0])*.45, sh[1]+(el[1]-sh[1])*.45
    dx, dy = el[0]-sh[0], el[1]-sh[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy/L*11, dx/L*11
    out.append(band((mx-nx, my-ny), (mx+nx, my+ny), 9, "gold"))
    dx, dy = hd[0]-el[0], hd[1]-el[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy/L*7, dx/L*7
    wx, wy = hd[0]-dx/L*13, hd[1]-dy/L*13
    out.append(band((wx-nx, wy-ny), (wx+nx, wy+ny), 7, "red"))
    if fist:
        g = disc(hd[0], hd[1], 10.5); out.append(S(g, skin, slits([[(hd[0]-1, hd[1]-4),(hd[0]+9, hd[1]-4)],[(hd[0]-1, hd[1]+3),(hd[0]+9, hd[1]+3)]], 2.2, g.buffer(-1.3))))
    return out

# ---------- heads: profile facing right, in coordinates with the neck at (0,0)
NECK = (6, -222)
FACES = {
 "noble": [(-4,-72,'c'),(16,-66),(30,-52),(62,-36,'c'),(46,-30),(36,-26,'c'),(40,-18),(34,-12),(32,-2),(16,6),(-4,2),(-22,-16),(-30,-44),(-22,-66)],
 "square":[(-8,-70),(18,-68),(30,-52,'c'),(32,-42),(48,-32),(48,-24),(36,-22,'c'),(40,-14),(36,-10),(38,6,'c'),(10,10),(-16,2),(-30,-24),(-28,-54)],
 "egg":   [(-6,-84),(18,-78),(30,-56),(36,-44),(54,-22),(56,-12),(44,-14),(34,-20,'c'),(34,-12),(28,-6),(26,4),(10,8),(-14,0),(-30,-24),(-32,-56),(-24,-76)],
 "chubby":[(-4,-68),(20,-64),(32,-46),(34,-38),(46,-32),(46,-24),(34,-24,'c'),(44,-16),(42,-4),(30,8),(8,12),(-18,6),(-32,-18),(-32,-46),(-22,-62)],
 "sharp": [(-6,-70),(14,-66),(26,-50,'c'),(34,-38),(58,-36,'c'),(42,-26),(32,-24,'c'),(36,-18),(30,-12),(34,4,'c'),(14,0),(-6,0),(-22,-18),(-28,-48),(-20,-64)],
 "chin":  [(-10,-66),(20,-66,'c'),(30,-56),(28,-46),(46,-30),(36,-24),(26,-24,'c'),(30,-18),(30,-12),(50,4,'c'),(24,10),(-4,4),(-24,-14),(-32,-42),(-26,-62)],
 "shout": [(-6,-68),(18,-66),(32,-48),(50,-40),(48,-32),(34,-30,'c'),(42,-28,'c'),(20,-20,'c'),(42,-8,'c'),(34,4),(14,8),(-12,2),(-30,-22),(-30,-50),(-20,-64)],
}
def face(kind, skin, eye="slit", mouth=True, mustache=False):
    g = blob(FACES[kind], 12); h = []
    if eye == "round":
        h += [disc(19,-44,8.5).difference(disc(22,-44,3.8))]
    elif eye == "happy":
        h += slits([[(10,-42),(19,-49),(29,-43)]], 4.4, g.buffer(-2))
    else:
        h += polys(stroke([(8,-47),(18,-48),(31,-40)], [2,8,1.6], n=8).difference(disc(21,-45,2.6)).intersection(g.buffer(-2)))
    h += polys(stroke([(5,-55),(18,-60),(31,-51)], [1.6,4,1.4], n=8).intersection(g.buffer(-2)))
    if mouth and kind != "shout": h += slits([[(38,-16),(30,-13),(20,-17)]], 3.8, g.buffer(-1.6))
    if mustache: h += polys(stroke([(40,-23),(28,-22),(18,-12)], [2,5.5,1.5], n=8).intersection(g.buffer(-1.6)))
    ear = disc(-13,-36,9)
    return [S(g, skin, h, 3.2), S(ear, "gold", [disc(-13,-36,3.6)], 2)]
def hair(pts, row=True):
    g = blob(pts, 12); return S(g, "coal", contour(g, 6, "bubukan", .65) if row else [], 3, line="#c88f3a")

# ---------- hats and tools. Heads are drawn with the neck at (0,0).
def h_lead():
    out = face("noble", "face")
    out.append(hair([(10,-76),(-18,-80),(-36,-56),(-44,-20),(-30,-8),(-24,-30),(-20,-56),(-2,-66)]))
    for b,t,w,r in (((-24,-74),(-62,-80),18,"red"),((-18,-82),(-46,-106),20,"gold"),((-6,-86),(-18,-114),18,"red"),((8,-84),(12,-106),16,"gold")): out.append(leaf_r(b,t,w,.14,r))
    cr = stroke([(-32,-56),(-14,-76),(10,-78),(30,-62)], [13,19,19,8], n=12); out.append(S(cr, "gold", lines([[(-30,-58),(-13,-76),(10,-78),(27,-64)]], cr, "iring", .65), 3))
    return out
def h_builder():
    out = face("square", "prada", mustache=True)
    d = blob([(-38,-52,'c'),(-34,-82),(-12,-102),(14,-102),(34,-84),(38,-56,'c')], 12)
    out.append(cloth(d, "gold", None, s=.6, row="bubukan"))
    r = stroke([(-10,-99),(2,-108),(14,-99)], [8,9,8]); out.append(S(r, "red"))
    out[-2].holes += polys(stroke([(-4,-96),(-8,-60)], [5,5]).intersection(d.buffer(-6))) + polys(stroke([(14,-94),(22,-60)], [5,5]).intersection(d.buffer(-6)))
    br = stroke([(-44,-52),(0,-58),(52,-54)], [10,13,7], n=10); out.append(S(br, "red", lines([[(-40,-52),(0,-58),(46,-55)]], br, "bubukan", .6), 2.4))
    return out
def h_reviewer():
    out = face("egg", "face", eye="none-slit", mouth=True)
    top = stroke([(-8,-82),(-20,-98),(-6,-108),(4,-98)], [16,18,10,3], n=10); out.append(S(top, "coal", bw=3, line="#c88f3a"))
    out.append(band((-22,-84),(8,-86),9,"red"))
    out.append(hair([(-24,-50),(-36,-36),(-38,-10),(-24,2),(-20,-24)], False))
    ring_ = disc(20,-44,19).difference(disc(20,-44,12)); out.append(S(U(ring_, stroke([(3,-44),(-14,-38)], [5,5])), "teal", [], 2))
    return out
def h_tester():
    out = face("chubby", "prada", eye="happy")
    tb = blob([(-36,-40),(-42,-70),(-22,-92),(10,-98),(34,-82),(36,-60,'c'),(8,-62),(-14,-52)], 12)
    h = []
    for p in ([(-34,-54),(-10,-76),(30,-72)], [(-32,-72),(-4,-90),(26,-86)], [(-28,-44),(-4,-64),(30,-64)]): h += lines([p], tb, "iring", .66)
    out.append(S(tb, "teal", h, 3))
    for t_, w in (((-66,-98),20), ((-72,-70),18)): out.append(leaf_r((-32,-76), t_, w, -.18, "teal"))
    return out
def h_designer():
    out = face("sharp", "face")
    out.append(hair([(4,-72),(-24,-70),(-40,-46),(-44,-14),(-56,4),(-30,4),(-22,-16),(-20,-44),(-8,-62)]))
    be = blob([(-44,-62),(-40,-84),(-12,-98),(24,-94),(46,-76),(30,-66),(-8,-68),(-34,-56)], 12)
    out.append(cloth(be, "red", None, s=.62, row="tratasan"))
    out[-1].holes += rosette(-4,-81,11,6)
    out.append(S(stroke([(-6,-94),(-12,-112)], [8,6]), "red"))
    return out
def h_editor():
    out = face("chin", "prada")
    out.append(hair([(16,-68),(-20,-70),(-36,-44),(-32,-16),(-20,-20),(-18,-46),(-2,-60)]))
    d = blob([(-34,-58,'c'),(-28,-86),(-4,-98),(22,-90),(34,-66,'c'),(0,-64)], 12)
    out.append(cloth(d, "blue", None, s=.62, row="bubukan")); out[-1].holes += rosette(2,-80,10,6)
    pk = stroke([(-28,-62),(-52,-58),(-70,-44)], [15,12,5], n=10); out.append(S(pk, "blue", lines([[(-32,-62),(-52,-57),(-64,-48)]], pk, "bubukan", .55), 2.4))
    out.append(disc(-4,-98,6).__class__ and S(disc(-4,-99,6), "gold"))
    return out
def h_sound():
    out = face("chubby", "face", eye="happy")
    out.append(hair([(24,-66),(10,-80),(-16,-78),(-36,-58),(-42,-28),(-30,-8),(-24,-36),(-18,-56),(4,-62)]))
    for t_ in ((-18,-106),(4,-108),(24,-96)): out.append(leaf_r((t_[0]*.5-4,-72), t_, 17, .2, "coal"))
    bp = [(-16,-42),(-24,-78),(-2,-96),(26,-88),(38,-66)]
    b = stroke(bp, [13,14,14,13,9], n=12); out.append(S(b, "violet", lines([bp], b, "bubukan", .65), 2.4))
    cup = ellipse(-13,-36,17,20); out.append(S(cup, "violet", contour(cup,5,"bubukan",.6)+rosette(-13,-36,9,6), 3))
    return out
def h_researcher():
    out = face("egg", "prada", eye="slit")
    cp = stroke([(2,-66),(-8,-98),(-30,-122),(-58,-124),(-70,-104)], [70,46,24,12,4], n=12)
    cp = cp.difference(blob([(-10,-20),(-12,-58),(42,-70),(60,-20)]))
    out.append(cloth(cp, "violet", m_dots(11,.2), s=.6, row="bubukan"))
    out.append(S(disc(-70,-100,9), "gold", [disc(-70,-100,3.4)]))
    hb = stroke([(-32,-62),(0,-70),(32,-64)], [9,12,9], n=10); out.append(S(hb, "gold", lines([[(-30,-62),(0,-70),(30,-64)]], hb, "bubukan", .6), 2))
    bd = blob([(26,-10,'c'),(8,-4),(-10,-22),(-6,6),(2,30),(8,54,'c'),(20,30),(36,10),(36,-6)], 10)
    h = []
    for x in (6,18,28): h += slits([[(x-6,-2),(x-2,18),(x-6,36)]], 3.6, bd.buffer(-3))
    out.append(S(bd, "white", h))
    return out
def h_growth():
    out = face("shout", "red", eye="round", mouth=False)
    bun = U(disc(-24,-84,22), blob([(14,-70),(-6,-84),(-34,-72),(-44,-38),(-34,-10),(-24,-34),(-20,-58),(0,-62)]))
    out.append(S(bun, "coal", contour(disc(-24,-84,22), 6, "bubukan", .7) + rosette(-24,-84,10,6), 3, line="#c88f3a"))
    out.append(band((-38,-66),(-8,-76),10,"red"))
    for t_ in ((-70,-100),(-52,-122),(-20,-126)): out.append(leaf_r((-28,-90), t_, 17, .2, "gold"))
    out[0].holes += polys(Polygon([(24,-20),(46,-29),(46,-9)]).intersection(out[0].shape.buffer(-2)))
    return out
def h_keeper():
    out = face("noble", "prada", mustache=True)
    out.append(hair([(10,-70),(-20,-70),(-36,-44),(-34,-8),(-18,-6),(-18,-36),(-10,-58)]))
    cp = blob([(-34,-54,'c'),(-30,-96,'c'),(-4,-104),(22,-98,'c'),(30,-64,'c'),(0,-66)], 10)
    out.append(cloth(cp, "green", m_diamond(11), s=.6, row="bubukan"))
    out.append(band((-34,-58),(30,-68),10,"gold"))
    return out

# tools come in (behind, front): behind the body or in front of it, in soldier coordinates
def t_lead():
    out = [shaft([(40,-108),(70,-374)], 10)]
    fl = blob([(70,-386,'c'),(30,-388),(-20,-372),(-62,-386),(-112,-376,'c'),(-78,-352),(-108,-322,'c'),(-52,-336),(-10,-322),(34,-336),(64,-326,'c')], 10)
    fl = move(aff.scale(fl, 1, .8, origin=(64,-388)), -2, 14)
    out.append(cloth(fl, "red", None, s=.66, row="tratasan")); out[-1].holes += rosette(14,-348,16) + rosette(-36,-350,10,6) + rosette(44,-348,8,6)
    out.append(leaf_r((69,-366),(75,-402),18,0,"gold"))
    return out
def t_builder():
    out = [shaft([(34,-104),(62,-338)], 12)]
    # claw hammer: square striking face forward, two-pronged claw hooking back
    hd = blob([(-22,-320,'c'),(-10,-356),(14,-376),(44,-384),(84,-382,'c'),(92,-374),(104,-376,'c'),(108,-386,'c'),(122,-384,'c'),(116,-334,'c'),(102,-336,'c'),(100,-348,'c'),(90,-350),(80,-340,'c'),(46,-340,'c'),(20,-346),(-2,-336)], 10)
    hd = hd.difference(stroke([(-26,-316),(-6,-340),(22,-362)], [12,8,1.5]))
    out.append(cloth(hd, "blue", None, s=.8, row="tratasan")); out[-1].holes += rosette(62,-362,15,6)
    col = stroke([(56,-340),(70,-339)], [14,14]); out.append(S(col, "gold"))
    return out
def t_reviewer():
    out = [shaft([(38,-110),(58,-276)], 13)]
    c = (70,-336)
    r_ = disc(*c,58).difference(disc(*c,40))
    gl = stroke([(c[0]-36,c[1]+4),(c[0]-25,c[1]-27),(c[0]+4,c[1]-38)], [5,13,5], n=10)
    out.append(S(gl, "white", bw=1.8))
    out.append(S(r_, "gold", along(LineString(disc(*c,49).exterior.coords), [("dash",11,5,5),("dot",5,5,5)], r_), 3.4))
    col = stroke([(56,-270),(61,-292)], [22,19]); out.append(S(col, "red", slits([[(50,-280),(66,-278)]], 3.4, col)))
    return out
def t_tester():
    out = [shaft([(34,-108),(58,-280),(66,-366),(90,-390),(112,-372)], 9)]
    out.append(band((112,-376),(112,-358),6,"gold"))
    cap_ = blob([(80,-336,'c'),(96,-350),(112,-362),(128,-350),(144,-336,'c')], 8)
    bod = blob([(86,-336,'c'),(138,-336,'c'),(144,-310),(134,-284,'c'),(90,-284,'c'),(80,-310)], 8)
    h = []
    for x in (96,112,128): h += polys(leaf((x,-289),(x+(x-112)*.14,-331), 11, 0).intersection(bod.buffer(-4)))
    out.append(S(bod, "red", h, 3))
    out.append(S(cap_, "gold", along(LineString([(90,-340),(134,-340)]), [("dot",4,4,4)], cap_.buffer(-2)), 2.4))
    base = stroke([(92,-283),(132,-283)], [10,10]); out.append(S(base, "gold"))
    for x in (98,112,126): out.append(leaf_r((x,-282),(x+(x-112)*.4,-258), 10, 0, "gold"))
    return out
def t_designer():
    a, b = (28,-86), (88,-396)
    P = lambda t, o=0: (a[0]+(b[0]-a[0])*t - (b[1]-a[1])/316*o, a[1]+(b[1]-a[1])*t + (b[0]-a[0])/316*o)
    body = Polygon([P(.08,-17), P(.78,-17), P(.78,17), P(.08,17)])
    h = slits([[P(.11,-5.5), P(.76,-5.5)], [P(.11,6), P(.76,6)]], 3.6, body.buffer(-3))
    out = [S(body, "gold", h, 3.4)]
    wood = Polygon([P(.775,-17), P(1.0,0), P(.775,17), P(.81,8), P(.775,0), P(.81,-9)])
    out.append(S(wood, "white", [], 3))
    out.append(S(Polygon([P(.925,-6), P(1.0,0), P(.925,6)]), "coal", [], 2, line="#c88f3a"))
    fer = Polygon([P(.04,-18), P(.1,-18), P(.1,18), P(.04,18)]); out.append(S(fer, "teal", slits([[P(.07,-13), P(.07,13)]], 4, fer.buffer(-2)), 2.4))
    out.append(S(stroke([P(.0,0), P(.035,0)], [34,34]), "pink"))
    return out
def t_editor():
    out = [shaft([(34,-106),(60,-300)], 11)]
    bd = turn(box(26,-352,128,-286), 5, (70,-320))
    h = contour(bd, 8, "bubukan", .8) + slits([[(38,-326),(118,-319)],[(36,-306),(116,-299)]], 3.6, bd.buffer(-6), dash=18) + rosette(58,-340,0.1,0)[-0:][:0]
    out.append(S(bd, "blue", h, 3.6))
    def stick(a, b, ramp="white"):
        g = stroke([a, b], [22,22], smooth=False, cap="butt")
        dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy); u = (dx/L, dy/L); n = (-u[1], u[0]); hs = []
        for t in range(14, int(L)-12, 24):
            q = lambda t_, o: (a[0]+u[0]*t_+n[0]*o, a[1]+u[1]*t_+n[1]*o)
            hs += polys(Polygon([q(t-5,-8), q(t+6,-8), q(t+14,8), q(t+3,8)]).intersection(g.buffer(-3)))
        return S(g, ramp, hs, 3)
    out.append(stick((24,-356), (126,-347)))
    out.append(stick((24,-362), (112,-412)))
    out.append(S(disc(27,-359,12), "gold", [disc(27,-359,4)]))
    return out
def t_sound():
    out = [shaft([(-52,-190),(42,-214),(108,-372)], 10)]
    for x, y in ((100,-362),):
        out.append(S(U(stroke([(106,-368),(92,-328)],[5,5]), stroke([(108,-368),(134,-330)],[5,5])), "white", bw=1.4))
    c = (114,-296)
    g = disc(*c,47)
    h = along(LineString(disc(*c,39).exterior.coords), [("dot",5,5,5.6)], g) + along(LineString(disc(*c,28).exterior.coords), [("dash",12,4.4,6)], g)
    h += rosette(c[0],c[1],14,8)
    out.append(S(g, "gold", h, 4.4, 4))
    return out
def t_researcher():
    a, b = (20,-166), (156,-372)
    dx, dy = b[0]-a[0], b[1]-a[1]; L = math.hypot(dx, dy); u = (dx/L, dy/L); n = (-u[1], u[0])
    P = lambda t, o: (a[0]+u[0]*t+n[0]*o, a[1]+u[1]*t+n[1]*o)
    out = []
    for t0, t1, w, r, m in ((0,80,9,"sogan","bubukan"), (76,160,13,"teal","iring"), (156,232,18,"sogan","wajikan")):
        g = Polygon([P(t0,-w), P(t1,-w-1), P(t1,w+1), P(t0,w)])
        out.append(S(g, r, along(LineString([P(t0+7,0), P(t1-6,0)]), scale_seq(SEQ[m],.8), g.buffer(-2.5)), 3, line="#e7ad48" if r == "sogan" else K))
        rg = Polygon([P(t1-5,-w-4), P(t1+5,-w-4), P(t1+5,w+4), P(t1-5,w+4)]); out.append(S(rg, "gold", [], 2.2))
    lens = Polygon([P(236,-20), P(246,-12), P(248,0), P(246,12), P(236,20)]); out.append(S(lens, "white", bw=2.4))
    for c, r in (((100,-404),9), ((146,-414),6), ((76,-378),5)):
        pass
    return out
def t_growth():
    pts = [(38,-240),(72,-246),(100,-272),(112,-314),(128,-352)]
    horn = stroke(pts, [9,11,15,21,34], n=12, cap="flat")
    out = [S(horn, "gold", lines([pts[1:]], horn, "bubukan", .7), 3.4)]
    bell = blob([(100,-340,'c'),(110,-352),(110,-374),(102,-392,'c'),(134,-384),(166,-366),(184,-340,'c'),(160,-348),(142,-346),(128,-330,'c')], 10)
    out.append(S(bell, "gold", slits([[(108,-378),(138,-372),(170,-352)]], 4.4, bell.buffer(-3)) + lines([[(112,-348),(130,-356),(150,-354)]], bell, "iring", .65), 3.4))
    for p, q in (((94,-266),(112,-250)), ((100,-300),(120,-294))): pass
    for t_, w in (((96,-222),16), ((124,-250),15)): out.append(leaf_r((88,-262), t_, w, .1, "red"))
    out.append(band((82,-248),(94,-266),9,"red"))
    return out
def t_keeper():
    out = [shaft([(32,-108),(62,-352)], 9)]
    cv = blob([(-30,-340,'c'),(-12,-372),(24,-396),(64,-406),(104,-394),(140,-370),(158,-336,'c'),(126,-348),(96,-336),(64,-348),(32,-336),(2,-348)], 10)
    h = []
    for x in (-10,22,64,106,138):
        h += along(LineString(curve([(64,-402),((64+x)/2+(x-64)*.12,-384),(x,-348)],False,10)), [("dash",12,4.6,6),("dot",4.6,4.6,6)], cv.buffer(-7))
    out.append(R(cv, "green", h, bands=4, bw=4, line=K))
    rimg = stroke([(-28,-342),(2,-350),(32,-338),(64,-350),(96,-338),(126,-350),(156,-338)], [6]*7, n=8); out.append(S(rimg, "gold"))
    for x in (-28,32,96,156): out.append(leaf_r((x,-342),(x,-318), 11, 0, "gold"))
    out.append(leaf_r((64,-402),(66,-428), 16, 0, "gold"))
    return out
def keys():
    out = []
    c = (-76,-140)
    r_ = disc(*c,23).difference(disc(*c,15)); out.append(S(r_, "gold", along(LineString(disc(*c,19).exterior.coords), [("dot",3.6,3.6,6)], r_), 2.2))
    for ang, L, rp in ((118,62,"gold"), (90,72,"white"), (62,56,"gold")):
        a = math.radians(ang); u = (math.cos(a), math.sin(a)); n = (-u[1], u[0])
        P = lambda t, o: (c[0]+u[0]*t+n[0]*o, c[1]+u[1]*t+n[1]*o)
        g = U(Polygon([P(18,-4.5), P(L,-4.5), P(L,4.5), P(18,4.5)]), Polygon([P(L-16,2), P(L,2), P(L,16), P(L-6,16), P(L-6,9), P(L-10,9), P(L-10,16), P(L-16,16)]), disc(*P(25,0),9))
        out.append(S(g, rp, [disc(*P(25,0),3.6)], 2))
    return out

# name: (head, tool, skin, vest ramp, vest motif, near pants, far pants, near motif, far motif, sash, belly,
#        near arm (shoulder, elbow, hand), far arm (elbow, hand), far fist)
CREW = {
 "lead":       (h_lead, t_lead, "face", "blue", m_star(13), "violet", "green", m_star(12), m_dots(10), "red", 0, ((2,-200),(14,-156),(48,-176)), ((-48,-168),(-58,-132))),
 "builder":    (h_builder, t_builder, "prada", "red", m_diamond(12), "blue", "teal", m_diamond(11), m_dots(10), "gold", 4, ((2,-200),(10,-154),(44,-176)), ((-50,-166),(-48,-126))),
 "reviewer":   (h_reviewer, t_reviewer, "face", "violet", m_scales(13), "green", "blue", m_kawung(14), m_dots(10), "red", 0, ((2,-198),(12,-152),(46,-176)), ((-46,-164),(-24,-132))),
 "tester":     (h_tester, t_tester, "prada", "green", m_kawung(15), "red", "violet", m_dots(10), m_star(12), "gold", 22, ((0,-200),(8,-154),(44,-176)), ((-50,-164),(-60,-128))),
 "designer":   (h_designer, t_designer, "face", "teal", m_parang(13), "pink", "violet", m_star(12), m_dots(10), "red", 0, ((2,-200),(12,-154),(47,-184)), ((-48,-170),(-66,-142))),
 "editor":     (h_editor, t_editor, "prada", "white", m_star(12), "red", "blue", m_parang(12), m_dots(10), "green", 0, ((2,-200),(12,-154),(46,-184)), ((-46,-166),(-52,-126))),
 "sound":      (h_sound, t_sound, "face", "red", m_kawung(15), "teal", "green", m_kawung(13), m_dots(10), "gold", 22, ((2,-198),(14,-164),(42,-213)), ((-44,-160),(-12,-146))),
 "researcher": (h_researcher, t_researcher, "prada", "violet", m_star(13), "violet", "blue", m_dots(10), m_star(12), "gold", 0, ((2,-198),(26,-162),(60,-226)), ((-40,-162),(10,-170))),
 "growth":     (h_growth, t_growth, "red", "gold", m_scales(13), "green", "teal", m_star(12), m_dots(10), "violet", 8, ((2,-198),(32,-176),(68,-243)), ((-48,-166),(-62,-134))),
 "keeper":     (h_keeper, t_keeper, "prada", "blue", m_parang(13), "red", "violet", m_diamond(11), m_dots(10), "gold", 6, ((2,-200),(14,-154),(45,-214)), ((-52,-164),(-72,-156))),
}

FWD = {"lead":28, "builder":30, "reviewer":26, "tester":26, "designer":32, "editor":26, "keeper":26}
DROP = {"keeper":8, "editor":6}

def soldier(name, frame=0):
    head, tool, skin, vr, vm, n_r, f_r, n_m, f_m, sash, belly, (sh, el, hd), (fel, fhd) = CREW[name]
    fl, nl = legs(frame, skin, n_r, f_r, n_m, f_m)
    out = arm_((-18,-198), fel, fhd, skin)
    if name == "sound":   # the gong beater in the far hand
        out += [shaft([(-10,-144),(-46,-112)], 7), S(disc(-49,-108,12), "red", [disc(-49,-108,3.6)])]
    out += fl + nl + torso(vr, vm, skin, belly, sash) + (keys() if name == "keeper" else []) + shift(head(), *NECK)
    dx = FWD.get(name, 0)
    out += shift(tool(), dx, DROP.get(name, 0)) + arm_(sh, (el[0]+dx*.5, el[1]), (hd[0]+dx, hd[1]+DROP.get(name, 0)), skin)
    return out

SIZE = {"lead":.98, "builder":1.03, "tester":.95, "designer":1.01, "editor":.95, "sound":1.04, "growth":.97, "keeper":.95}
def sized(name, frame=0): return zoom(soldier(name, frame), SIZE.get(name, 1))
def crew(): return {n+s: sized(n, f) for n in CREW for f, s in ((0, ""), (1, "_b"))}
