"""Blencong: the hanging oil lamp, a brass Garuda with spread wings. Origin: bottom of the oil bowl."""
from .common import *

def feather(base, tip, w, bend, ramp="brass", beads=True):
    g = leaf(base, tip, w, bend)
    bx, by = base; tx, ty = tip; L = math.hypot(tx-bx, ty-by); nx, ny = -(ty-by)/L, (tx-bx)/L
    mid = [(bx+(tx-bx)*t+nx*bend*L*math.sin(math.pi*t)*.6, by+(ty-by)*t+ny*bend*L*math.sin(math.pi*t)*.6) for t in (.3,.45,.6,.72,.84)]
    h = along(LineString(curve(mid, False, 8)), [("dash",17,max(4,w*.11),5),("dot",4.6,4.6,5)] if beads else [("dash",40,max(4,w*.1),6)], g.buffer(-5))
    return R(g, ramp, h, bands=4, bw=max(2.5, w*.09), line="#4a2606")

def polar(c, a, r):
    return (c[0]+r*math.cos(math.radians(a)), c[1]+r*math.sin(math.radians(a)))

def wing(s):
    out = []
    # one big raised wing: an arm rising from the shoulder, long feathers hanging from it and sweeping up at the tips
    arm_ = [(44,-312),(100,-372),(162,-402),(214,-440),(236,-488)]
    ln = LineString(curve(arm_, False, 20))
    spec = [  # (position along the arm, tip)
        (1.0,(262,-576)),(.93,(300,-530)),(.84,(318,-470)),(.74,(316,-408)),(.63,(298,-348)),
        (.51,(266,-300)),(.39,(222,-262)),(.27,(174,-236)),(.15,(128,-222))]
    for t, tip in spec:
        q = ln.interpolate(t, normalized=True)
        out.append(feather((q.x*s, q.y), (tip[0]*s, tip[1]), 50, .2*s, "brass"))
    for i, (t, tip) in enumerate([(.9,(276,-482)),(.76,(272,-420)),(.62,(252,-366)),(.48,(220,-326)),(.34,(182,-296)),(.2,(132,-270))]):
        q = ln.interpolate(t, normalized=True)
        out.append(feather((q.x*s, q.y), (tip[0]*s, tip[1]), 38, .18*s, "red" if i % 2 == 0 else "green", beads=False))
    pts = [(34,-352),(98,-398),(160,-424),(214,-464),(234,-500,'c'),(252,-462),(232,-408),(180,-352),(116,-306),(50,-280)]
    cov = blob([(p_[0]*s, *p_[1:]) for p_ in pts], 12)
    out.append(ornate(cov, "brass", m_scales(23), 1.0, ("tratasan",), rot=-38*s))
    ed = stroke([(x*s,y) for x,y in arm_], [26,26,22,17,8], n=14)
    out.append(R(ed, "brass", lines([[(x*s,y) for x,y in arm_]], ed, "wajikan", .85), bands=3, bw=3))
    return out

def tail():
    out = []; c = (0, -340)
    for a in range(-112, -67, 11):
        k = 1 - abs(a+90)/36
        out.append(feather(polar(c, a, 80), polar(c, a, 236+30*k), 56, 0, "brass"))
    for i, a in enumerate(range(-117, -62, 11)):
        out.append(feather(polar(c, a, 60), polar(c, a, 186+14*(1-abs(a+90)/30)), 40, 0, "red" if i % 2 == 0 else "teal", beads=False))
    fan = blob([polar(c, a, 132) for a in range(-122, -57, 13)] + [(40,-320),(-40,-320)], 10)
    out.append(ornate(fan, "brass", m_scales(22), .9, ("tratasan",)))
    return out

def chain():
    out = []
    # hook eye on the back of the tail and links rising to the beam
    y = -606
    ring_ = Point(0, y).buffer(20).difference(Point(0, y).buffer(9)); out.append(R(ring_, "brass", bands=3, bw=3))
    for i in range(5):
        yy = y-30-i*27
        if i % 2 == 0:
            g = ellipse(0, yy, 11, 20).difference(ellipse(0, yy, 4.5, 12))
        else:
            g = stroke([(0,yy-19),(0,yy+19)], [9,9])
        out.append(R(g, "brass", bands=2, bw=2.5))
    return out

def bowl():
    out = []
    # two chains from the talons down to the lid
    for s in (-1, 1):
        for k in range(5):
            t = (k+.5)/5; x = (44 + (62-44)*t)*s; y = -150+(82*t)
            g = ellipse(x, y, 6.5, 12, -12*s).difference(ellipse(x, y, 2.6, 6.5, -12*s)) if k % 2 == 0 else stroke([(x-2*s,y-11),(x+2*s,y+11)], [6,6])
            out.append(R(g, "brass", bands=2, bw=2))
    spout = blob([(70,-66),(122,-70),(158,-86),(184,-104,'c'),(182,-86),(160,-56),(118,-42),(78,-36)], 10)
    out.append(R(spout, "brass", lines([[(92,-56),(130,-60),(166,-84)]], spout, "iring", .7), bands=4, bw=4))
    back_ = blob([(-70,-66),(-108,-72),(-140,-88,'c'),(-128,-58),(-100,-44),(-76,-38)], 10)
    out.append(R(back_, "brass", [Point(-112,-62).buffer(6)], bands=4, bw=4))
    body = blob([(-104,-72,'c'),(104,-72,'c'),(96,-40),(66,-16),(34,-10),(40,0,'c'),(-40,0,'c'),(-34,-10),(-66,-16),(-96,-40)], 12)
    out.append(R(body, "brass", along(LineString([(-90,-58),(90,-58)]), SEQ["iring"], body) + [q for x in range(-60,61,40) for q in rosette(x,-36,14,6)], bands=5, bw=6))
    lip = stroke([(-108,-76),(0,-72),(108,-76)], [18,18,18]); out.append(R(lip, "brass", along(LineString(curve([(-106,-76),(0,-72),(106,-76)],False,10)), scale_seq(SEQ["wajikan"],.75), lip.buffer(-2)), bands=3, bw=3))
    return out

def garuda():
    out = []
    # legs and talons
    for s in (-1, 1):
        leg = stroke([(34*s,-224),(52*s,-192),(44*s,-160)], [38,24,18]); out.append(R(leg, "brass", lines([[(36*s,-216),(50*s,-192),(45*s,-166)]], leg, "bubukan", .8), bands=4, bw=3))
        claws = [stroke([(44*s,-164),((44+dx)*s,-152),((44+dx*1.25)*s,-132+dy)], [15,10,3]) for dx,dy in ((-20,0),(2,6),(24,-2))]
        out.append(R(U(*claws), "brass", bands=3, bw=2.5))
    belly = blob([(0,-368),(48,-350),(72,-300),(62,-240),(34,-202),(0,-188),(-34,-202),(-62,-240),(-72,-300),(-48,-350)], 12)
    out.append(R(belly, "brass", contour(belly, 9, "iring", .85) + pattern(belly.buffer(-20), m_scales(22), margin=1), bands=5, bw=7))
    sash = stroke([(-60,-242),(0,-220),(60,-242)], [20,26,20]); out.append(R(sash, "red", lines([[(-58,-242),(0,-220),(58,-242)]], sash, "wajikan", .8), bands=3, bw=4))
    neck = stroke([(-4,-336),(-18,-380),(-4,-422),(42,-448)], [76,48,40,46], n=12)
    out.append(R(neck, "brass", lines([[(-6,-346),(-17,-382),(-8,-416)]], neck, "masmasan", .85), bands=4, bw=4))
    collar = stroke([(-46,-356),(-4,-328),(46,-360)], [13,30,13], n=10); out.append(R(collar, "green", lines([[(-42,-354),(-4,-329),(42,-358)]], collar, "iring", .75), bands=3, bw=4))
    for x, y, tx, ty in ((-28,-338,-44,-302),(-4,-320,-4,-276),(22,-336,40,-300)):
        out.append(feather((x,y), (tx,ty), 20, 0, "brass", beads=False))
    # head in profile with hooked beak
    n0 = len(out)
    crest_ = [((-14,-478),(-86,-520),30,-.22),((0,-494),(-44,-556),30,-.2),((22,-494),(20,-566),28,-.14)]
    for b_, t_, w, bd in crest_: out.append(feather(b_, t_, w, bd, "brass"))
    beak_low = blob([(48,-442),(90,-432),(106,-420,'c'),(78,-414),(46,-418)], 8)
    out.append(R(beak_low, "red", bands=3, bw=3))
    head = blob([(-20,-456),(-6,-488),(30,-498),(58,-484),(62,-440),(52,-418),(20,-412),(-10,-424)], 12)
    out.append(R(head, "brass", [ellipse(30,-464,13,10).difference(ellipse(33,-464,5,5))] + slits([[(10,-480),(30,-484),(52,-472)]], 4.2, head) + lines([[(-10,-450),(2,-432),(28,-424),(50,-428)]], head, "bubukan", .8), bands=4, bw=4))
    beak = blob([(50,-486,'c'),(88,-482),(114,-464),(122,-434),(112,-410,'c'),(104,-438),(84,-448),(56,-434,'c')], 12)
    out.append(R(beak, "brass", slits([[(66,-468),(78,-470)],[(58,-446),(82,-458),(104,-452)]], 3.6, beak.buffer(-2)), bands=4, bw=4))
    brow = stroke([(8,-488),(32,-502),(62,-488)], [6,15,4], n=10); out.append(R(brow, "red", bands=3, bw=2.5))
    ear = ellipse(-4,-452,14,14); out.append(R(ear, "teal", rosette(-4,-452,11,6), bands=3, bw=3))
    out[n0:] = shift(out[n0:], 30, -6)
    return out

def blencong():
    regs = chain() + tail() + wing(-1) + wing(1) + bowl() + garuda()
    return {"parts":{"body":regs}, "joints":{"flame":(183,-108)}}
