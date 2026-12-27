"""Gembrot, 'Memory Leak': a bloated ogre whose belly is a cracked, leaking pot."""
from .common import *
SK="green"
LN="#0b2a1c"
def skin(g,holes=(),bw=5): return R(g,SK,holes,bands=3,bw=bw,line=LN)

def head():
    """Neck joint at (0,0), faces right."""
    g=blob([(-92,0,'c'),(-118,-60),(-100,-126),(-50,-162),(14,-166),(62,-142),(78,-112,'c'),(100,-108),(124,-92),(166,-84),(182,-62),(166,-44),(132,-44,'c'),(150,-32),(152,-20,'c'),(118,-16),(92,-14,'c'),(150,-2),(156,20),(128,44),(90,42,'c'),(96,62),(60,80),(10,76),(-40,52),(-84,30)],12)
    # sleepy bulging eye: heavy lid over a low slot
    eye=circ(52,-92,31)
    low=eye.intersection(box(0,-86,120,-30)).difference(circ(62,-82,11.5)).difference(box(59.5,-72,64.5,-50))
    lid=stroke([(12,-90),(36,-86),(64,-86),(92,-94)],[2,6,6,2],n=8)
    lidtop=stroke([(22,-112),(44,-124),(70,-120),(86,-106)],[1.5,4.6,4.6,1.5],n=8)
    lash=slits([[(20,-102),(48,-108),(82,-98)]],3.6)
    brow=stroke([(6,-128),(40,-150),(76,-138),(92,-122)],[3,11,9,2],n=10)
    nos=stroke([(168,-58),(148,-66),(136,-54),(146,-48)],[2,5.5,5,1.5],n=8)
    mouth=stroke([(146,-20),(112,-11),(74,-14),(46,-30)],[3,9,8,2],n=10)
    lines=slits([[(46,-30),(40,-44),(46,-54)],[(70,14),(104,22),(140,14)],[(10,46),(48,58),(90,46)],[(92,-50),(100,-36),(116,-30)]],4.4,g.buffer(-4))
    F=skin(g,polys(low)+[lid,lidtop,brow,nos,mouth]+lines)
    out=[]
    for b,t,w,bd in (((-40,-156),(-96,-198),30,-.25),((-20,-162),(-48,-214),32,-.2),((-2,-164),(2,-216),30,.16),((-62,-142),(-132,-160),28,-.24)): out.append(flame_r(b,t,w,bd))
    out.append(F)
    for x,y,t in ((124,-17,(120,12)),(98,-13,(92,10))):
        out.append(R(leaf((x,y-4),t,19,-.14),"white",bands=2,bw=2))
    out.append(R(leaf((136,-10),(154,-44),20,-.2),"white",bands=2,bw=2))
    band=stroke([(68,-140),(14,-160),(-50,-152),(-96,-112),(-106,-66)],[14,24,26,22,14],n=12)
    for b,t in (((10,-168),(18,-206)),((-44,-164),(-58,-200)),((46,-158),(70,-190))): out.append(leaf_r(b,t,24,.1,"gold"))
    out.append(R(band,"red",along(LineString(curve([(66,-141),(14,-160),(-50,-152),(-96,-112),(-105,-68)],False,12)),scale_seq(SEQ["iring"],.85),band.buffer(-3.5)),bands=3,bw=3))
    ear=blob([(-58,-96),(-30,-84),(-34,-50),(-50,-26),(-70,-30),(-78,-66)],10)
    out.append(skin(ear,slits([[(-50,-82),(-42,-68),(-54,-52),(-52,-42)]],4.4,ear.buffer(-3)),3))
    r=circ(-52,-4,27).difference(circ(-52,-4,11)); out.append(R(r,"gold",contour(circ(-52,-4,27),7,"bubukan",.85),bands=3,bw=2.5))
    return out

def pot_foot(x):
    g=blob([(-34,-70),(30,-72),(36,-34),(70,-28),(90,-14),(92,0,'c'),(-36,0,'c'),(-44,-24)],10)
    return [skin(g,slits([[(58,-24),(56,-2)],[(74,-18),(73,-2)]],3.8,g.buffer(-2)),4)]+[ring((x_-0,-58),(x_+0,-58),10) for x_ in ()]

def body():
    regs=[]
    # short tail cloth
    k=stroke([(-200,-230),(-300,-260),(-380,-210),(-378,-130),(-330,-88),(-352,-44)],[60,84,66,48,28,3],n=12)
    regs.append(ornate(k,"blue",m_parang(24),.95,("tratasan",),rot=40))
    for x in (-150,90):
        leg=stroke([(x+10,-190),(x-8,-110),(x,-50)],[96,70,54],n=10); regs+=[skin(leg)]+shift(pot_foot(0),x,0)
        regs.append(ring((x-32,-58),(x+32,-58),18,"gold",.8))
    # back hump
    hump=blob([(-100,-600),(-210,-570),(-270,-470),(-250,-370),(-140,-340),(-20,-450),(20,-600)],12)
    regs.append(skin(hump,slits([[(-230,-470),(-190,-530),(-130,-562)],[(-214,-430),(-196,-462),(-172,-484)]],5,hump.buffer(-4))))
    # the pot belly
    pot=blob([(-90,-570),(70,-560),(206,-500),(300,-390),(322,-270),(270,-170),(170,-108),(20,-86),(-120,-108),(-230,-180),(-270,-290),(-240,-420),(-170,-520)],14)
    lip=blob([(-236,-566,'c'),(-200,-590),(-60,-586),(110,-578),(232,-552,'c'),(214,-532),(196,-526),(60,-546),(-90,-546),(-196,-534),(-226,-542)],10)
    regs.append(R(lip,"gold",contour(lip,10,"iring",1.0),bands=3,bw=4))
    hd=stroke([(-236,-442),(-318,-420),(-330,-350),(-262,-316)],[30,34,32,28],n=12); regs.append(R(hd,"gold",contour(hd,9,"bubukan",.95),bands=3,bw=4))
    holes=contour(pot,13,"tratasan",1.15)+contour(pot,30,"bubukan",1.15)
    # crack with branches
    cracks=[[(150,-462),(196,-420),(178,-384),(232,-340),(218,-308),(286,-266)],[(178,-384),(128,-352),(140,-318)],[(232,-340),(262,-372),(258,-404)]]
    cr=[stroke(c,w,smooth=False) for c,w in zip(cracks,([3,13,17,16,14,10],[14,9,3],[14,9,3]))]
    cu=U(*cr)
    heart=pot.buffer(-46)
    pat=[h for h in pattern(heart.intersection(box(-300,-404,400,-212)),m_scales(36),margin=2) if h.distance(cu)>7]
    pat+=[h for h in pattern(heart.intersection(box(-300,-166,400,-90)),m_star(27),margin=2) if h.distance(cu)>7]
    pat+=[h for h in pattern(heart.intersection(box(-300,-520,400,-458)),m_diamond(26),margin=2) if h.distance(cu)>7]
    holes=[h for h in holes if h.distance(cu)>6]
    regs.append(R(pot,"red",holes+pat+polys(cu.intersection(pot.buffer(-7))),bands=5,bw=11))
    for y,h_ in ((-430,30),(-188,20)):
        bd_=stroke([(-290,y-10),(-100,y+14),(100,y+12),(330,y-22)],[h_]*4,n=14).intersection(pot.buffer(-42)).difference(cu.buffer(9))
        for q in polys(bd_):
            if q.area>900: regs.append(R(q,"gold",contour(q,h_*.36,"bubukan",.8),bands=3,bw=3))
    # navel plug and sash under the belly
    sash=stroke([(-262,-250),(-160,-168),(0,-134),(160,-158),(292,-238)],[30,50,56,44,22],n=14)
    regs.append(ornate(sash,"gold",None,1.0,("tratasan","bubukan")))
    ap=blob([(-60,-140,'c'),(62,-142,'c'),(54,-84),(14,-18,'c'),(-42,-82)],12); regs.append(ornate(ap,"blue",m_kawung(26),.9,("tratasan",)))
    # RAM stick worn as the belt buckle
    ram=poly([(-96,-168),(96,-176),(98,-116),(-94,-108)]).buffer(5)
    hs=[turn(box(x,-160,x+25,-134),-2.4,(0,-142)) for x in (-80,-44,-8,28,62)]
    hs+=[turn(box(x,-127,x+6,-112),-2.4,(0,-142)) for x in range(-84,86,13) if not -12<x<0]
    regs.append(R(ram,"green",hs,bands=3,bw=3))
    # necklace sinking into the flesh
    nk=stroke([(-110,-560),(-30,-488),(70,-470),(170,-520)],[10,34,36,10],n=14); regs.append(R(nk,"gold",contour(nk,8,"bubukan",.85)+rosette(36,-473,15),bands=4,bw=3))
    for q in crest([(-80,-520),(-20,-468),(80,-446),(150,-496)],-36,20,6,.05):
        c=list(q.exterior.coords); regs.append(leaf_r(c[0],max(c,key=lambda p:math.hypot(p[0]-c[0][0],p[1]-c[0][1])),20,.05,"gold"))
    return regs

def leak():
    """Water jetting from the crack, beading into drops down to a puddle."""
    regs=[]
    st=stroke([(268,-272),(330,-290),(380,-250),(402,-186),(406,-120),(406,-60),(406,-4)],[14,13,10,8,7,6,8],n=14)
    regs.append(R(st,"blue",bands=3,bw=2.5,line="#142a5c"))
    def drop(x,y,r,a=0):
        g=blob([(x,y-r*2.3,'c'),(x+r*.75,y-r*.7),(x+r,y+r*.1),(x+r*.6,y+r*.85),(x,y+r),(x-r*.6,y+r*.85),(x-r,y+r*.1),(x-r*.75,y-r*.7)],8)
        g=turn(g,a,(x,y)); h=circ(x,y,r*.66).difference(circ(x+r*.24,y-r*.16,r*.62))
        return R(g,"blue",polys(h),bands=4,bw=r*.14,line="#142a5c")
    regs+=[drop(378,-236,17,-40),drop(403,-156,23,-8),drop(406,-70,28)]
    s2=stroke([(236,-318),(300,-348),(362,-338),(392,-306)],[9,7,6,5],n=12); regs+=[R(s2,"blue",bands=2,bw=2,line="#142a5c"),drop(394,-292,13,-14)]
    pud=blob([(268,0,'c'),(300,-14),(350,-12),(406,-26),(440,-12),(470,-16),(496,0,'c')],10)
    regs.append(R(pud,"blue",slits([[(300,-6),(360,-7)],[(420,-7),(470,-6)]],3.8,pud.buffer(-2)),bands=3,bw=3,line="#142a5c"))
    regs.append(R(box(-200,-6,290,12),"blue",along(LineString([(-192,3),(282,3)]),SEQ["iring"]),bands=2,bw=3))
    return regs

def arm():
    def dress(): return [ring((-31,64),(31,64),20,"gold",.8),ring((-27,45),(27,45),9,"red",.5),leaf_r((-18,66),(-58,30),24,.25,"red")]
    u=stroke([(0,0),(2,70),(0,158)],[82,66,40],n=10); Up=[skin(u,[circ(0,0,5)])]+dress()
    f=stroke([(0,0),(4,60),(0,142)],[44,42,26],n=10); Fo=[skin(f,[circ(0,0,4.5)])]
    Fo+=shift(claw(.78,SK,"white"),0,139)+[ring((-18,128),(18,128),16,"gold",.7),ring((-19,111),(19,111),9,"red",.5)]
    return Up,Fo

def parts():
    h=place(head(),(56,-590),4)
    U1,F1=arm(); U2,F2=arm()
    return {"body":body()+h+leak(),"armF_upper":U1,"armF_fore":F1,"armR_upper":U2,"armR_fore":F2}
J={"shoulderF":(-4,-496),"shoulderR":(-204,-494),"elbow":(0,158),"hand":(0,166)}
HIT=[[90,-690,105],[20,-600,95],[20,-330,235],[-140,-440,120],[180,-280,135]]
def pose():
    p=parts()
    return Puppet(arm_chain(p,J,"R",52,35)+p["body"]+arm_chain(p,J,"F",-52,-50))
