"""Guru: a lecturer mid-sentence. Faces right. Parts: body, jaw, two arms."""
from .common import *

# ---- head, neck joint at (0,0)
FACE=[(0,-128,'c'),(28,-118),(54,-102),(84,-85),(116,-69,'c'),(103,-62),(92,-58,'c'),(99,-51),(93,-46),(99,-40,'c'),(92,-33),(95,-24),(84,-11),(60,-3),(20,-3),(-14,-22),(-28,-60),(-24,-104)]
JAWCUT=[(56,-40),(80,-43.5),(108,-44),(110,-24),(90,2),(62,6),(46,-10),(43,-30)]
HINGE=(54,-28)

def face_parts():
    face=blob(FACE,12); cut=blob(JAWCUT,8)
    upper=fix(face.difference(cut.buffer(2.2)))
    upper=max(polys(upper),key=lambda p:p.area)
    jaw=fix(face.intersection(cut)); jaw=max(polys(jaw),key=lambda p:p.area)
    jaw=fix(jaw.union(Point(*HINGE).buffer(8,20)))
    return upper,jaw

def head():
    upper,_=face_parts()
    eye=stroke([(30,-81),(46,-89),(64,-85),(84,-74)],[1.4,11,8,1.2],n=8)
    pupil=ellipse(55,-83,4.6,4.4)
    brow=stroke([(20,-97),(44,-108),(70,-100),(82,-91)],[1.2,4.6,3,1.2],n=8)
    lid=stroke([(34,-92),(52,-97),(70,-89)],[1,2.6,1],n=8)
    nose=stroke([(96,-69),(88,-65),(87,-60)],[1.2,3,1.2],n=6)
    F=R(upper,"face",polys(eye.difference(pupil))+[brow,lid,nose],bands=3,bw=3,line="#4a1d0a")
    # hair cap + tall sanggul rising behind
    cap=blob([(8,-126,'c'),(-14,-146),(-52,-142),(-80,-112),(-82,-64),(-62,-30),(-28,-12,'c'),(-20,-48),(-22,-86),(-10,-110)],12)
    bun=blob([(-30,-132),(-48,-190),(-98,-232),(-156,-214),(-182,-150),(-170,-90),(-134,-56),(-90,-52),(-58,-80),(-40,-110)],12)
    hair=fix(cap.union(bun))
    hl=[]
    for k in (0,1,2,3):
        d=13+k*14
        g=bun.buffer(-d)
        for p in polys(g):
            if p.area>500: hl+=along(LineString(p.exterior.coords),[("dash",20,3.6,7),("dot",3.8,3.8,7)],cap.buffer(2).union(bun.buffer(-6)))
    hl+=[h for h in cut_row([(-4,-133),(-34,-137),(-62,-118),(-70,-84),(-62,-50),(-44,-30)],"iring",.75,cap)]
    H=R(hair,"black",hl,bands=3,bw=4,line="#0c0605")
    out=[H]
    # cunduk mentul: flowers on springs above the bun
    for base,mid,tip,r,rp in (((-118,-222),(-140,-250),(-166,-262),21,"red"),((-86,-226),(-82,-264),(-98,-296),24,"gold"),((-54,-192),(-32,-226),(-34,-260),20,"red")):
        st=stroke([base,mid,tip],[7,5.5,5],n=10); out.append(R(st,"gold",bands=2,bw=2))
        pet=unary_union([turn(leaf((tip[0],tip[1]),(tip[0],tip[1]-r*1.45),r*.8,0),i*60,tip) for i in range(6)]+[Point(*tip).buffer(r*.7)])
        out.append(R(pet,rp,rosette(tip,r*.72,6,.2),bands=4,bw=3))
    # gold comb crescent on the bun
    comb=stroke([(-40,-158),(-64,-206),(-108,-232),(-156,-218),(-182,-178)],[8,22,26,20,4],n=12)
    out.append(R(comb,"gold",cut_row([(-44,-163),(-66,-204),(-108,-229),(-154,-216),(-176,-182)],"wajikan",.66,comb,1.5),bands=4,bw=3))
    out.append(F)
    # diadem over the brow
    band=stroke([(12,-127),(-8,-144),(-34,-142),(-56,-124)],[10,16,15,9],n=12)
    for b,t in (((4,-134),(22,-168)),((-16,-142),(-12,-184)),((-36,-140),(-44,-174))): out.append(leaf_r(b,t,18,.08,"gold"))
    out.append(R(band,"red",cut_row([(9,-130),(-8,-143),(-34,-141),(-54,-126)],"bubukan",.7,band,1.5),bands=3,bw=3))
    # sumping leaf and earring
    out+= [leaf_r((-20,-66),(-76,-104),26,.22,"gold"),leaf_r((-20,-60),(-84,-60),20,.1,"green")]
    out.append(disc((-10,-54),23,"gold"))
    ear=stroke([(-10,-36),(-8,-20)],[7,7]); out.append(R(ear,"gold",bands=2,bw=2))
    out.append(disc((-7,-10),15,"red",.9))
    return out

def jawpart():
    _,jaw=face_parts()
    lip=stroke([(64,-32),(78,-37),(91,-38)],[1,3,1.4],n=8)
    g=[R(jaw,"face",[lip,Point(*HINGE).buffer(2.8)],bands=3,bw=3,line="#4a1d0a")]
    return g

# ---- body; world coords, feet at y=0
NECK=(22,-818); TILT=5
def body():
    regs=[]
    # selendang end flying behind: the energy of the speech
    sel=stroke([(-38,-742),(-104,-690),(-176,-640),(-222,-556),(-214,-462),(-236,-392),(-268,-352)],[20,34,52,66,54,34,3],n=14)
    sel2=stroke([(-48,-734),(-92,-640),(-110,-540),(-140,-470),(-134,-410)],[16,30,36,24,3],n=14)
    regs.append(ornate(sel2,"blue",None,.8,("iring",)))
    regs.append(ornate(sel,"green",m_star(17),.8,("tratasan",),margin=14))
    # feet
    strip=box(-150,-7,190,18); 
    regs+=foot(-8,-4,"prada",.78)+foot(70,-4,"prada",.86)
    # kain: hips then tapering to the ankles
    kain=blob([(-42,-556,'c'),(52,-556,'c'),(78,-490),(88,-420),(74,-320),(58,-220),(66,-120),(100,-46,'c'),(40,-40),(-40,-44,'c'),(-42,-130),(-64,-230),(-96,-340),(-108,-440),(-82,-516)],12)
    h=[]
    for q,d in (("tratasan",8),("bubukan",17)): h+=contour(kain,d,q,.8)
    h+=pattern(kain.buffer(-23),m_parang(30),margin=1,rot=-42)
    regs.append(R(kain,"gold",h,bands=5))
    hem=stroke([(-42,-58),(0,-52),(40,-54),(96,-58)],[30,30,30,26],n=10); regs.append(ornate(hem,"red",None,.75,("iring",)))
    # wiru: the fan of pleats in front
    for p,w,rp in (([(38,-548),(66,-400),(60,-250),(84,-120),(122,-34)],[14,28,26,30,3],"blue"),
                   ([(22,-550),(40,-400),(30,-260),(44,-140),(74,-22)],[16,30,28,30,3],"green")):
        g=stroke(p,w,n=14); regs.append(R(g,rp,cut_row(p[:-1]+[((p[-2][0]+p[-1][0])/2,(p[-2][1]+p[-1][1])/2)],"wajikan",.66,g),bands=4))
    regs.append(R(strip,"red",contour(strip,8,"iring",.8),bands=2,bw=4))
    # neck
    neck=flat(stroke([(10,-748),(16,-794),(30,-840)],[58,36,40],n=8)); regs.append(neck)
    # kebaya: fitted, flaring into two points over the hips
    keb=blob([(-6,-784,'c'),(34,-780),(66,-756),(84,-712),(90,-672),(66,-632),(40,-590),(52,-548),(88,-500,'c'),(96,-440,'c'),(46,-492),(4,-506),(-60,-492),(-112,-456,'c'),(-78,-520),(-40,-566),(-34,-620),(-56,-690),(-66,-742),(-42,-770)],12)
    h=[]
    for q,d in (("tratasan",8),("bubukan",17)): h+=contour(keb,d,q,.8)
    h+=pattern(keb.buffer(-22),m_kawung(27),margin=.5)
    regs.append(R(keb,"red",h,bands=5))
    # lapel edge and buttons
    lp=stroke([(-2,-778),(34,-744),(54,-690),(34,-620),(30,-560)],[14,22,22,18,14],n=14)
    regs.append(R(lp,"gold",cut_row([(0,-774),(34,-742),(52,-690),(34,-622),(30,-562)],"wajikan",.6,lp,1.5),bands=3,bw=3))
    # sash and buckle
    bl=stroke([(-42,-560),(4,-546),(50,-560)],[30,36,30],n=10); regs.append(ornate(bl,"green",None,.75,("tratasan","bubukan")))
    regs.append(disc((26,-551),27,"gold",.9,8))
    # clip-on microphone at the collar, lead running to a pack at the sash
    cable=stroke([(52,-716),(74,-676),(70,-640),(52,-616),(46,-584),(52,-562)],[5.5]*6,n=14); regs.append(R(cable,"black",solid="#1b100c"))
    stem=stroke([(46,-734),(76,-744)],[9,9]); regs.append(R(stem,"black",bands=2))
    mic=ellipse(84,-747,17,12,-18); regs.append(R(mic,"white",[turn(move(_bar(0,0),84+dx,-747),-18,(84,-747)) for dx in (-6,1,8)],bands=3,bw=3))
    clip=box(40,-742,58,-708); regs.append(R(clip,"white",[Point(49,-725).buffer(4)],bands=2,bw=2))
    # shoulder rivet
    regs.append(R(Point(-4,-736).buffer(17),"red",[Point(-4,-736).buffer(5)]))
    return regs
def _bar(x,y): return LineString([(0,-6),(0,6)]).buffer(1.9,6)

def arms():
    def upper():
        u=stroke([(0,0),(4,95),(1,205)],[52,38,28],n=10)
        h=contour(u,8,"iring",.62)+pattern(u.buffer(-13),m_kawung(20),margin=.3)+[Point(0,0).buffer(5)]
        r=[R(u,"red",h,bands=4)]
        r.append(ring((-19,150),(21,150),11,"gold",.55))
        return r
    def fore(kind,rod):
        f=stroke([(0,0),(3,90),(0,178)],[30,25,18],n=10)
        h=contour(f,6.5,"bubukan",.6)+[Point(0,0).buffer(4.2)]+cut_row([(1,22),(3,90),(0,150)],"wajikan",.55,f)
        r=[R(f,"red",h,bands=4)]
        r.append(leaf_r((-6,166),(-44,132),18,.2,"gold"))
        if rod:  # a lontar manuscript: a slim stack of palm leaves between two boards, tied with a cord
            lv=box(-70,208,96,246)
            r.append(R(lv,"white",[h for y in (219,227,235) for h in slits([[(-58,y),(84,y)]],3.4,dash=19)],bands=3,bw=3))
            for y in (206,248):
                bd=stroke([(-78,y),(104,y)],[13,13],smooth=False); r.append(R(bd,"gold",cut_row([(-72,y),(98,y)],"bubukan",.7,bd),bands=3,bw=2))
            r.append(R(stroke([(66,202),(66,252)],[9,9],smooth=False),"green",bands=2))
            r.append(leaf_r((68,250),(92,296),18,.2,"green"))
        r+=shift(slim_hand(kind),0,178-3)
        r.append(ring((-12,166),(12,166),13,"gold",.6)); r.append(ring((-11,153),(11,153),7,"red",.45))
        return r
    return upper(),fore("open",False),upper(),fore("grip",True)

def guru():
    U,F,U2,F2=arms()
    hd=place(head(),NECK,TILT)
    hx,hy=HINGE; t=math.radians(TILT); J=(NECK[0]+hx*math.cos(t)-hy*math.sin(t), NECK[1]+hx*math.sin(t)+hy*math.cos(t))
    jaw=spin(shift(jawpart(),-hx,-hy),TILT,(0,0))
    parts={"armR_upper":U2,"armR_fore":F2,"body":body()+hd,"jaw":jaw,"armF_upper":U,"armF_fore":F}
    joints={"shoulderF":(-4,-736),"shoulderR":(-34,-732),"elbow":(0,205),"hand":(0,178+45),"jaw":J}
    return {"parts":parts,"joints":joints}

def pose(fig,F=(-34,-72),Rr=(48,-22),jaw=7):
    p=fig["parts"]; J=fig["joints"]
    return (limb(p,"armR_upper","armR_fore",J["shoulderR"],J["elbow"],*Rr)+p["body"]+place(p["jaw"],J["jaw"],jaw)
            +limb(p,"armF_upper","armF_fore",J["shoulderF"],J["elbow"],*F))
