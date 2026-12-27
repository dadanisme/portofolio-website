from figure import *

def head():
    """Profile facing right; neck joint at (0,0)."""
    face=blob([(2,-126,'c'),(30,-117),(62,-101),(96,-86),(134,-78,'c'),(120,-67),(105,-62,'c'),(114,-53),(100,-47,'c'),(106,-39),(97,-27),(80,-12),(48,-2),(14,-4),(-14,-24),(-26,-60),(-24,-100)],12)
    eye=stroke([(40,-83),(58,-88),(78,-82),(98,-73)],[1.5,8.5,7,1.2],n=8)
    pupil=ellipse(66,-83.5,4.4,4.0,10)
    brow=stroke([(30,-100),(54,-106),(84,-93)],[1.2,4.4,1.2],n=8)
    mouth=stroke([(108,-47),(92,-45),(78,-38),(72,-44)],[2.2,3.6,3.2,1.2],n=8)
    nose=stroke([(112,-71),(103,-74),(100,-68)],[1.4,3,1.2],n=6)
    kumis=stroke([(100,-55),(86,-56),(76,-51)],[1.2,2.8,1],n=6)
    F=R(face,"face",polys(eye.difference(pupil))+[brow,mouth,nose,kumis],bands=3,bw=3,line="#4a1d0a")
    # hair: skull cap plus the crab-claw bun sweeping up and forward
    cap=blob([(16,-124,'c'),(-6,-142),(-44,-140),(-74,-112),(-78,-70),(-58,-34),(-26,-14,'c'),(-16,-44),(-20,-84),(-8,-112)],12)
    bun=stroke([(-52,-46),(-112,-66),(-160,-128),(-162,-206),(-112,-262),(-40,-268),(16,-232),(30,-196)],[44,66,80,80,72,54,30,5],n=12)
    inner=curve([(-70,-52),(-120,-80),(-150,-134),(-148,-198),(-108,-240),(-46,-246),(4,-220)],False,14)
    hair=fix(cap.union(bun)); hl=[]
    for k,(off,n) in enumerate(((-24,0),(-12,0),(0,0),(12,0),(24,0))):
        ln=LineString(inner).parallel_offset(abs(off),"left" if off>0 else "right") if off else LineString(inner)
        if isinstance(ln,LineString) and not ln.is_empty: hl+=along(ln,[("dash",22,3.4,6),("dot",3.6,3.6,6)],bun.buffer(-7))
    H=R(hair,"black",hl+contour(cap,10,"iring",.7),bands=3,bw=4,line="#0c0605")
    out=[H]
    # garuda mungkur: a crest guarding the back of the bun
    for b,t,w,bd,rp in (((-150,-150),(-236,-176),34,.2,"gold"),((-146,-176),(-232,-232),36,.22,"red"),((-128,-206),(-190,-294),36,.2,"gold"),((-150,-122),(-222,-120),28,.12,"green"),((-96,-240),(-128,-330),30,.16,"red"),((-60,-250),(-66,-332),26,.1,"gold")): out.append(leaf_r(b,t,w,bd,rp))
    out.append(F)
    # headphones worn as a diadem (jamang): band over the brow, cup on the ear
    band=stroke([(26,-122),(4,-146),(-34,-150),(-66,-126),(-72,-92),(-54,-62)],[11,17,19,19,17,14],n=12)
    for g in crest([(20,-134),(-4,-156),(-38,-158),(-66,-138)],34,17,5,.1,0,.5): out.append(leaf_r(*_bt(g),17,.1,"gold"))
    out.append(R(band,"red",along(LineString(curve([(24,-123),(4,-146),(-34,-150),(-66,-126),(-72,-92),(-54,-62)],False,12)),scale_seq(SEQ["iring"],.75),band.buffer(-2)),bands=3,bw=3))
    cup=ellipse(-38,-58,27,30,-8); out.append(R(cup,"gold",contour(cup,7,"bubukan",.8)+[move(h,-38,-58) for h in _rosette(14)],bands=4,bw=4))
    for b,t,w in (((-52,-40),(-86,2),20),((-40,-32),(-54,20),18),((-58,-56),(-108,-34),20)): out.append(leaf_r(b,t,w,-.15,"green"))
    return out
def _bt(g):
    c=list(g.exterior.coords); return c[0],max(c,key=lambda p:math.hypot(p[0]-c[0][0],p[1]-c[0][1]))
def _rosette(r,n=6): return [turn(move(item("drop",r*.8,r*.42),-r*.62,0),i*360/n,(0,0)) for i in range(n)]+[Point(0,0).buffer(r*.16)]

def body():
    regs=[]
    # flowing cloth behind (kunca)
    k1=stroke([(-30,-492),(-128,-500),(-214,-446),(-248,-352),(-232,-268),(-262,-196)],[54,82,86,72,44,4],n=12)
    k2=stroke([(-34,-470),(-104,-440),(-150,-370),(-150,-290),(-178,-232)],[44,56,50,34,4],n=12)
    regs+=[ornate(k1,"blue",m_parang(24),.95,("tratasan","bubukan"),rot=35),ornate(k2,"red",m_star(20),.85,("tratasan",))]
    # legs
    for sx,knee,ank,ramp in ((-1,(-152,-256),(-176,-56),"violet"),(1,(150,-256),(152,-56),"violet")):
        th=stroke([(26*sx,-462),(96*sx,-352),knee],[104,88,58],n=10); sh=stroke([knee,((knee[0]+ank[0])/2+(6 if sx>0 else -14),-150),ank],[56,48,27],n=10)
        regs+=[flat(sh)]+foot(ank[0],0)+[ornate(th,ramp,m_star(21),.9,("tratasan",))]
        dx=(1 if sx>0 else -1); a=(knee[0]-31,knee[1]+6); b=(knee[0]+31,knee[1]+6)
        regs+=[ring(a,b,16,"gold"),ring((ank[0]-17,ank[1]-16),(ank[0]+17,ank[1]-16),13,"red",.6),leaf_r((ank[0]-12,ank[1]-18),(ank[0]-44,ank[1]-48),16,.2)]
    strip=fix(Polygon([(-206,0),(250,0),(250,17),(-206,17)])); regs.append(R(strip,"red",contour(strip,8,"iring",.8),bands=2,bw=4))
    # torso with the long rear shoulder
    t=blob([(34,-516,'c'),(44,-590),(58,-650),(76,-672),(70,-694),(104,-722),(152,-738),(166,-762),(146,-788),(104,-800),(92,-836,'c'),(30,-842,'c'),(22,-812),(-60,-786),(-186,-776),(-206,-758),(-188,-738),(-92,-724),(-52,-690),(-38,-610),(-34,-516,'c')],12)
    regs.append(flat(t,holes=slits([[(20,-560),(16,-590)]],3,t)+[Point(52,-672).buffer(4)]))
    # necklace, chest chain, belt
    nk=stroke([(-34,-800),(2,-764),(56,-752),(110,-782)],[14,30,34,16],n=10); regs.append(ornate(nk,"red",None,.75,("tratasan",)))
    for q in crest([(-20,-778),(6,-750),(56,-736),(98,-760)],-30,15,6,.05): regs.append(leaf_r(*_bt(q),15,.05,"gold"))
    ch=stroke([(-20,-770),(6,-660),(-2,-560)],[8,9,8],n=10); regs.append(R(ch,"gold",along(LineString(curve([(-20,-770),(6,-660),(-2,-560)],False,10)),scale_seq(SEQ["bubukan"],.7),ch.buffer(-1)),bands=2,bw=2))
    # keris at the back
    regs+=[leaf_r((-30,-560),(-150,-664),30,-.1,"gold"),flat(blob([(-140,-650),(-158,-684),(-186,-700),(-194,-682),(-172,-664),(-152,-640)]),"red")]
    # front apron and sash ends
    ap=blob([(-26,-500,'c'),(48,-500,'c'),(74,-400),(56,-286),(20,-176,'c'),(-12,-280),(-30,-394)],12); regs.append(ornate(ap,"green",m_kawung(30),1,("tratasan","bubukan")))
    for p,w,rp in (([(48,-486),(100,-420),(96,-320),(120,-250)],[24,30,24,3],"red"),([(-14,-486),(-44,-410),(-40,-320),(-62,-256)],[22,28,22,3],"gold")): g=stroke(p,w,n=12); regs.append(ornate(g,rp,None,.8,("iring",)))
    # cable end: a tiny plug on the sash
    pl=stroke([(120,-256),(124,-236)],[13,13],smooth=False); regs.append(R(pl,"white",[_slot(122,-246)],bands=2,bw=2))
    bl=stroke([(-48,-516),(0,-500),(54,-514)],[34,42,34],n=10); regs.append(ornate(bl,"gold",None,.85,("tratasan","bubukan")))
    bd=Polygon([(2,-540),(28,-504),(2,-462),(-24,-504)]); regs.append(R(bd,"red",[move(h,2,-503) for h in _rosette(17)],bands=4,bw=4))
    return regs
def _slot(x,y): return stroke([(x-1.5,y-5),(x+1.5,y+5)],[4,4],smooth=False)

def satria():
    h=shift(spin(zoom(head(),1.0),14,(0,0)),62,-828)
    neck=flat(stroke([(40,-796),(58,-836),(78,-868)],[74,54,56],n=8))
    B=[neck]+body()+h
    U,F=arm(kind="grip"); U2,F2=arm(kind="point")
    return {"parts":{"armR_upper":U2,"armR_fore":F2,"body":B,"armF_upper":U,"armF_fore":F},
            "joints":{"shoulderF":(136,-762),"shoulderR":(-186,-757),"elbow":(0,255),"hand":(0,235+30)}}

def pose(fig,F=(28,-70),Rr=(-60,-40)):
    """Assemble with joint angles in degrees (0 = hanging down, negative = forward)."""
    J=fig["joints"]; out=[]
    def put(up,fo,sh,a1,a2):
        e=J["elbow"]; rad=math.radians(a1); ex=sh[0]-e[1]*math.sin(rad); ey=sh[1]+e[1]*math.cos(rad)
        return shift(spin(fig["parts"][up],a1,(0,0)),*sh)+shift(spin(fig["parts"][fo],a1+a2,(0,0)),ex,ey)
    r=put("armR_upper","armR_fore",J["shoulderR"],*Rr); f=put("armF_upper","armF_fore",J["shoulderF"],*F)
    return Puppet(r+fig["parts"]["body"]+f)
