"""The dalang, seen from behind: a solid person, lamp light on the upper edges."""
from .common import *

def cloth_and_mat():
    out = []
    mat = blob([(-452,-6,'c'),(-430,-52,'c'),(430,-52,'c'),(452,-6,'c'),(440,0,'c'),(-440,0,'c')], 4)
    out.append(R(mat, "sogan", along(LineString([(-430,-37),(430,-37)]), SEQ["iring"], mat) + along(LineString([(-436,-18),(436,-18)]), scale_seq(SEQ["wajikan"],1.25), mat), bands=3, bw=5))
    out.append(rim(mat, 6))
    # batik spread over the folded legs: two knees and a lap
    # batik over the folded legs: a lap with a round knee bulging out on each side
    lap = blob([(-170,-300),(-240,-226),(-250,-120),(-200,-44),(0,-38),(200,-44),(250,-120),(240,-226),(170,-300)], 12)
    knees = [blob([(118*s_,-252),(212*s_,-228),(338*s_,-214),(424*s_,-192),(462*s_,-128),(444*s_,-70),(380*s_,-44),(270*s_,-46),(180*s_,-52),(128*s_,-108)], 12) for s_ in (-1,1)]
    h = contour(lap, 15, "tratasan")
    for k, x in enumerate(range(-460, 480, 54)):
        for side in (-1, 1):
            half = lap.buffer(-30).intersection(box(-500 if side<0 else 8, -400, -8 if side<0 else 500, 0))
            ln = [(x, -36), (x+side*-190, -310)]
            h += along(LineString(ln), [("drop",30,13,7),("dot",7,7,7)] if k%2==0 else [("dash",22,4.5,7),("dot",5,5,7)], half)
    out.append(R(lap, "sogan", h)); out.append(rim(lap, 8))
    for s_, knee in zip((-1,1), knees):
        h = contour(knee, 13, "tratasan") + contour(knee, 26, "bubukan", .9)
        inner = knee.buffer(-38)
        for k, x in enumerate(range(130, 560, 44)):
            h += along(LineString([(x*s_, -40), ((x-130)*s_, -230)]), [("drop",26,12,6),("dot",6,6,6)] if k%2==0 else [("dash",20,4.5,6),("dot",5,5,6)], inner)
        out.append(R(knee, "sogan", h))
        # the hem of the cloth running round the shin, towards the middle
        g = stroke([(414*s_,-92),(330*s_,-72),(230*s_,-80),(150*s_,-112)], [6,26,30,10], n=12)
        out.append(R(g, "brass", along(LineString(curve([(410*s_,-91),(330*s_,-72),(230*s_,-80),(154*s_,-110)],False,10)), scale_seq(SEQ["wajikan"],.85), g.buffer(-3)), bands=3, bw=3))
        out.append(rim(knee, 10))
    # sole of a foot peeking from under the seat
    foot_ = blob([(118,-92),(166,-104),(214,-88),(268,-72),(292,-60),(284,-46),(232,-44),(160,-50),(116,-62)], 10)
    out.append(R(foot_, "sogan", slits([[(262,-66),(284,-60)],[(250,-56),(278,-50)]], 3.6, foot_.buffer(-2)) + slits([[(140,-78),(190,-72),(228,-60)]], 4, foot_.buffer(-3)), bands=4, bw=4))
    out.append(rim(foot_, 7))
    return out

def back():
    out = []
    t = blob([(-52,-668),(-112,-646),(-190,-626),(-232,-596),(-238,-548),(-212,-512),(-178,-470),(-150,-380),(-146,-306),(-166,-220),(-160,-176,'c'),(0,-160),(160,-176,'c'),(166,-220),(146,-306),(150,-380),(178,-470),(212,-512),(238,-548),(232,-596),(190,-626),(112,-646),(52,-668)], 14)
    h = contour(t, 15, "tratasan", .95)
    inner = t.buffer(-30)
    # lurik: vertical stripes following the back
    for x in range(-200, 201, 40):
        k = 1 - .2*math.exp(-((x)/130)**2)*0
        ln = [(x*.96, -662), (x*1.04, -540), (x*.74, -400), (x*.72, -300), (x*.9, -170)]
        if x == 0: continue
        big = (x//40) % 2 == 0
        h += along(LineString(curve(ln, False, 10)), [("dash",24,5.2,8)] if big else [("dot",6,6,9)], inner)
    out.append(R(t, "indigo", h, bands=6, bw=9))
    seam = [(0,-640),(2,-480),(0,-280)]
    s = stroke(seam, [9,9,9]); out.append(R(s, "coal", along(LineString(seam), scale_seq(SEQ["bubukan"],.7), s), bands=2, bw=2, line="#c88f3a"))
    # creases at the elbows and waist
    for p in ([(-190,-520),(-150,-470),(-138,-420)], [(190,-520),(150,-470),(138,-420)]):
        g = stroke(p, [3,13,2]); out.append(R(g, "coal", solid="#110f2a", line="#110f2a"))
    out.append(rim(t, 11))
    # collar
    col = blob([(-78,-662,'c'),(0,-646),(78,-662,'c'),(62,-690),(0,-682),(-62,-690)], 8)
    out.append(R(col, "coal", along(LineString(curve([(-64,-672),(0,-662),(64,-672)],False,10)), scale_seq(SEQ["bubukan"],1), col), bands=3, bw=3, line="#d79c42"))
    # sash and belt
    sash = blob([(-158,-300),(0,-286),(158,-300),(170,-232),(0,-212),(-170,-232)], 10)
    out.append(R(sash, "red", contour(sash, 11, "iring") + [q for x in range(-126,127,42) for q in rosette(x, -255+ -abs(x)*.05, 17, 6)], bands=4, bw=4))
    belt = stroke([(-158,-290),(0,-274),(158,-290)], [26,26,26])
    out.append(R(belt, "brass", along(LineString(curve([(-156,-290),(0,-274),(156,-290)],False,10)), scale_seq(SEQ["wajikan"],.9), belt.buffer(-3)), bands=3, bw=3))
    return out

def keris(): return shift(_keris(), 34, 6)
def _keris():
    """Keris pushed into the belt at the back: scabbard down-left, hilt rising to the right."""
    out = []
    sheath = stroke([(60,-292),(26,-224),(4,-166),(-8,-118)], [42,32,24,12], n=10)
    out.append(R(sheath, "sogan", lines([[(58,-286),(28,-224),(6,-166),(-6,-126)]], sheath, "wajikan", .9), bands=3, bw=4, line="#e7ad48"))
    # wrangka: the boat-shaped mouth of the scabbard
    w = blob([(2,-336,'c'),(34,-318),(74,-316),(114,-340),(142,-376,'c'),(138,-318),(108,-284),(62,-272),(20,-290)], 12)
    out.append(R(w, "brass", contour(w, 9, "bubukan", .95) + slits([[(32,-296),(70,-292),(108,-308),(128,-336)]], 5, w.buffer(-4), dash=13), bands=4, bw=4))
    hilt = stroke([(68,-318),(88,-362),(96,-402),(116,-428),(146,-428),(158,-408)], [28,38,34,34,28,14], n=12)
    out.append(R(hilt, "sogan", lines([[(78,-344),(92,-370),(100,-402),(118,-418),(144,-418)]], hilt, "iring", .7) + [Point(147,-409).buffer(4.5)], bands=3, bw=4, line="#f0b650"))
    mend = stroke([(62,-320),(92,-332)], [13,13]); out.append(R(mend, "brass", along(LineString([(62,-320),(92,-332)]), scale_seq(SEQ["bubukan"],.7), mend), bands=2, bw=2))
    out.append(rim(hilt, 6))
    return out

def head():
    out = []
    neck = blob([(-58,-724),(58,-724),(52,-680),(64,-668),(0,-656),(-64,-668),(-52,-680)], 8)
    out.append(R(neck, "sogan", [], bands=5, bw=6))
    for s in (-1, 1):
        ear = ellipse(112*s, -752, 22, 34, 8*s); out.append(R(ear, "sogan", bands=4, bw=4))
    skull = blob([(0,-900),(62,-888),(104,-848),(116,-790),(108,-736),(82,-706),(40,-698),(0,-708),(-40,-698),(-82,-706),(-108,-736),(-116,-790),(-104,-848),(-62,-888)], 14)
    # short hair at the nape
    hr = []
    for x in range(-70,71,20): hr += polys(stroke([(x,-726),(x*1.06,-708)], [5,1.5]).intersection(skull.buffer(-4)))
    out.append(R(skull, "coal", hr, bands=4, bw=6, line="#c88f3a"))
    cap = blob([(0,-902),(64,-890),(108,-848),(120,-792),(114,-744,'c'),(70,-750),(32,-736),(0,-726,'c'),(-32,-736),(-70,-750),(-114,-744,'c'),(-120,-792),(-108,-848),(-64,-890)], 14)
    h = contour(cap, 12, "iring", .85)
    # batik of the blangkon: wrapped folds sweeping into the knot
    folds = []
    for s in (-1, 1):
        for p in ([(2*s,-784),(40*s,-830),(56*s,-884)], [(18*s,-770),(72*s,-800),(108*s,-846)], [(30*s,-756),(72*s,-766),(116*s,-784)]):
            folds.append(p)
    inner = cap.buffer(-22)
    for p in folds: h += along(LineString(curve(p,False,10)), [("drop",17,9,4),("dot",4.5,4.5,4)], inner)
    for p in ([(0,-810),(0,-884)], [(34,-792),(86,-858)], [(-34,-792),(-86,-858)], [(48,-762),(108,-812)], [(-48,-762),(-108,-812)]):
        h += along(LineString(p), [("dot",4.6,4.6,6)], inner)
    out.append(R(cap, "sogan", h, bands=5, bw=7, line="#d79c42"))
    hem = stroke([(-112,-748),(-70,-754),(0,-732),(70,-754),(112,-748)], [12,14,14,14,12], n=10)
    out.append(R(hem, "indigo", lines([[(-110,-749),(-70,-755),(0,-733),(70,-755),(110,-749)]], hem, "bubukan", .8), bands=2, bw=3, line="#d79c42"))
    out.append(rim(cap, 9))
    # mondolan: the egg-shaped knot low at the back, its two tie ends flicking out from under it
    for s_ in (-1, 1):
        wing = leaf((8*s_,-728), (84*s_,-678), 26, .2*s_)
        out.append(R(wing, "sogan", lines([[(20*s_,-721),(46*s_,-702),(70*s_,-688)]], wing, "bubukan", .75), bands=3, bw=3, line="#e7ad48"))
    knot = blob([(0,-816),(30,-804),(44,-768),(36,-732),(0,-718),(-36,-732),(-44,-768),(-30,-804)], 10)
    folds = []
    for p_ in ([(-34,-790),(0,-768),(34,-742)], [(34,-790),(0,-768),(-34,-742)]):
        folds += lines([p_], knot, "iring", .75)
    out.append(R(knot, "sogan", contour(knot, 9, "bubukan", .95) + folds, bands=5, bw=5, line="#f0b650"))
    out.append(rim(knot, 8))
    # over-ear headphones: band over the crown, a big cup on each side
    bp = [(-132,-778),(-130,-860),(-78,-922),(0,-942),(78,-922),(130,-860),(132,-778)]
    band = stroke(bp, [20,24,30,32,30,24,20], n=12)
    out.append(R(band, "coal", lines([bp], band, "iring", .9), bands=3, bw=4, line="#e7ad48"))
    out.append(rim(band, 6))
    for s in (-1, 1):
        yoke = stroke([(128*s,-812),(134*s,-770)], [20,20]); out.append(R(yoke,"brass",[Point(131*s,-792).buffer(4.5)],bands=2,bw=3))
        pad_ = ellipse(118*s, -748, 22, 58, -5*s); out.append(R(pad_, "coal", bands=3, bw=4, line="#c88f3a"))
        cup = blob([(122*s,-808),(150*s,-804),(170*s,-776),(172*s,-726),(154*s,-692),(126*s,-688),(118*s,-720),(116*s,-776)], 12)
        out.append(R(cup, "indigo", contour(cup, 8, "bubukan", .8) + rosette(144*s,-748,17,6), bands=4, bw=4, line="#e7ad48"))
        out.append(rim(cup, 7))
    return out

RAMPS["rodhorn"] = ["#f3d9a4","#d3a866","#a87b42","#7a5329","#503316"]
# ---------- arms: hanging down from the joint
UP, FORE = 250, 228
def upper(s):
    g = stroke([(0,0),(4*s,110),(0,UP)], [106,86,66], n=12)
    h = contour(g, 13, "tratasan", .8)
    for x in (-18, 0, 18): h += along(LineString([(x*1.3,8),(x*.8,UP-12)]), [("dash",20,4.6,7)] if x else [("dot",5.5,5.5,8)], g.buffer(-20))
    return [R(g,"indigo",h+[Point(0,0).buffer(6)],bands=4,bw=7), rim(g, 8, (-600*s,-200))]
def fore(s):
    out = []
    g = stroke([(0,0),(3*s,90),(0,FORE-26)], [68,58,42], n=12)
    h = contour(g, 11, "tratasan", .7)
    for x in (-10, 10): h += along(LineString([(x*1.4,14),(x*.6,FORE-52)]), [("dot",5,5,8)], g.buffer(-15))
    out += [R(g,"indigo",h+[Point(0,0).buffer(5.5)],bands=3,bw=6), rim(g, 7, (-600*s,0))]
    wrist = stroke([(0,FORE-30),(0,FORE+12)], [34,32])
    out.append(R(wrist,"sogan",bands=3,bw=5,line="#c88f3a"))
    cuff = stroke([(-24,FORE-36),(24,FORE-36)], [17,17]); out.append(R(cuff,"brass",along(LineString([(-24,FORE-36),(24,FORE-36)]),scale_seq(SEQ["bubukan"],.8),cuff),bands=2,bw=3))
    y = FORE+30
    # horn rod, running through the fist: long end continues past the knuckles
    rod = stroke([(-62*s,y-38),(0,y),(66*s,y+42),(150*s,y+100),(214*s,y+160)], [17,20,17,12,6], n=10)
    out.append(R(rod,"rodhorn",lines([[(30*s,y+20),(90*s,y+58),(150*s,y+100),(202*s,y+149)]],rod,"tratasan",.55),bands=3,bw=3,line="#8a5a1c"))
    knob = ellipse(-66*s, y-41, 15, 15); out.append(R(knob,"brass",[Point(-66*s,y-41).buffer(5)],bands=3,bw=3))
    fist = blob([(-22,FORE+2),(20,FORE+2),(36,FORE+22),(38,FORE+52),(20,FORE+70),(-14,FORE+70),(-36,FORE+50),(-34,FORE+20)], 10)
    # three clean cuts part the curled fingers
    cuts = slits([[(34*s,FORE+28),(12*s,FORE+24),(-8*s,FORE+32)],[(36*s,FORE+43),(12*s,FORE+40),(-10*s,FORE+49)],[(30*s,FORE+58),(10*s,FORE+55),(-8*s,FORE+63)]], 4.2, fist.buffer(-3))
    out.append(R(fist,"sogan",cuts,bands=5,bw=5,line="#f0b650"))
    th = stroke([(-24*s,FORE+14),(-10*s,FORE+38),(14*s,FORE+16)], [24,21,11], n=8)
    out.append(R(th,"sogan",bands=3,bw=4,line="#f0b650"))
    out.append(rim(fist, 7, (-600*s,600)))
    return out

def dalang():
    body = cloth_and_mat() + back() + keris() + head()
    return {"parts":{"body":body,"armL_upper":upper(-1),"armL_fore":fore(-1),"armR_upper":upper(1),"armR_fore":fore(1)},
            "joints":{"shoulderL":(-188,-572),"shoulderR":(188,-572),"elbow":(0,UP),"hand":(0,FORE+30)}}

def pose(fig, L=(58,88), Rr=(-52,-92)):
    J = fig["joints"]; out = list(fig["parts"]["body"])
    for side, (a1,a2) in (("L",L),("R",Rr)):
        sh = J["shoulder"+side]; e = J["elbow"]; rad = math.radians(a1)
        ex, ey = sh[0]-e[1]*math.sin(rad), sh[1]+e[1]*math.cos(rad)
        out += shift(spin(fig["parts"][f"arm{side}_upper"],a1,(0,0)),*sh) + shift(spin(fig["parts"][f"arm{side}_fore"],a1+a2,(0,0)),ex,ey)
    return Puppet(out)
