"""Kembar, 'Merge Conflict': one body, two quarrelling heads, one split crown."""
from .common import *

def _leafr(q,w,rp,bd=.05):
    c=list(q.exterior.coords); return leaf_r(c[0],max(c,key=lambda p:math.hypot(p[0]-c[0][0],p[1]-c[0][1])),w,bd,rp)

def crown(tip_ramp):
    """Half a crown: the inner (back) side is a torn zigzag."""
    zig=[(-52,-140,'c'),(-76,-172,'c'),(-48,-198,'c'),(-74,-232,'c'),(-46,-262,'c'),(-72,-296,'c'),(-48,-322,'c'),(-66,-356,'c')]
    g=blob(zig+[(-26,-330,'c'),(-8,-290),(24,-280,'c'),(22,-244),(56,-232,'c'),(54,-194),(86,-176,'c'),(84,-130,'c'),(20,-142),(-30,-130)],8)
    out=[]
    for b,t,w,bd in (((-30,-312),(-10,-372),32,.2),((0,-266),(44,-324),34,.22),((34,-222),(88,-270),34,.22),((60,-172),(122,-212),32,.24)):
        out.append(flame_r(b,t,w,bd,tip_ramp))
    holes=contour(g,9,"tratasan",.85)
    for y in (-186,-238,-286):
        ln=LineString([(-90,y+6),(100,y-6)]); holes+=along(ln,[("dot",7,7,6)],g.buffer(-20))
    holes+=rosette(-20,-164,13)+rosette(30,-168,13)+rosette(-24,-213,15)+rosette(20,-212,12)+rosette(-24,-262,13)
    holes+=[turn(move(item("drop",24,11),x,y),-90,(x,y)) for x,y in ((-28,-308),(5,-262),(34,-214))]
    out.append(R(g,"gold",holes,bands=3,bw=4))
    return out

def head(ramp,shout,tip):
    """Neck joint (0,0), faces right."""
    line={"red":"#3a0a06","blue":"#0c1c44"}[ramp]
    skull=blob([(-46,8,'c'),(-70,-50),(-64,-120),(-10,-150),(52,-140),(76,-116,'c'),(96,-108),(108,-90,'c'),(142,-88),(178,-66),(174,-40),(146,-34),(128,-42,'c'),(132,-30,'c'),(100,-20),(62,-24),(40,-8),(30,20)],10)
    if shout:
        jaw=blob([(-30,-30,'c'),(36,-30),(62,-6),(104,8),(146,12,'c'),(140,40),(100,56),(44,52),(-4,32),(-40,0)],10)
    else:
        jaw=blob([(-30,-30,'c'),(40,-28),(74,-22),(128,-28),(148,-24,'c'),(144,4),(112,22),(56,30),(4,26),(-40,0)],10)
    eye=eye_ring(60,-86,28,12,(7,1),7,150)
    brow=stroke([(18,-104),(46,-134),(86,-124),(104,-100)],[3,12,10,3],n=10)
    nos=stroke([(170,-44),(150,-52),(142,-66),(154,-72)],[2,6,6,2],n=8)
    wrinkle=slits([[(94,-104),(112,-100),(122,-86)],[(16,-72),(34,-48),(62,-44)],[(4,-92),(4,-60),(20,-30)]],4.4,skull.buffer(-4))
    out=[]
    for b,t,w,bd in (((-40,-110),(-104,-134),36,-.2),((-54,-80),(-124,-70),36,.2),((-56,-48),(-112,-10),34,.22),((-44,-16),(-80,42),28,.25)): out.append(flame_r(b,t,w,bd))
    out+=crown(tip)
    # tongue
    if shout:
        tg=stroke([(50,-6),(100,-10),(140,-22),(176,-14),(186,-34)],[20,22,20,13,4],n=10)
        out.append(R(tg,"pink",polys(stroke([(70,-7),(120,-14),(150,-20)],[1,4.4,1],n=6)),bands=3,bw=3,line="#4a0a1c"))
    J_=R(jaw,ramp,slits([[(-6,4),(30,20),(80,32 if shout else 8)]],4.4,jaw.buffer(-4))+[circ(-18,-10,5.5)],bands=4,bw=5,line=line)
    out.append(R(skull,ramp,eye+[brow,nos]+wrinkle,bands=4,bw=5,line=line))
    out.append(J_)
    teeth=[]
    if shout:
        for x,y,tx,ty in ((66,-26,76,0),(88,-22,94,-2),(120,-34,132,6)): teeth.append(leaf((x,y-4),(tx,ty),19,-.14))
        for x,y,tx,ty in ((86,6,90,-16),(128,18,148,-18)): teeth.append(leaf((x,y+4),(tx,ty),19,.18))
    else:
        teeth=[poly([(x,y),(x+10,y+17),(x+20,y)]) for x,y in ((66,-26),(88,-24),(108,-28))]
        teeth+=[leaf((128,-18),(152,-60),22,.22),leaf((64,-18),(62,-46),16,-.2)]
    out+=[R(t,"white",bands=2,bw=2) for t in teeth]
    # pointed beard
    low=30 if shout else 12
    for x,y,dx,dy in ((-6,low-12,-24,50),(22,low+6,0,52),(58,low+10,20,48),(94,low+4,40,38)):
        out.append(flame_r((x,y),(x+dx,y+dy),28,-.18,"black"))
    band=stroke([(84,-124),(46,-152),(-12,-158),(-56,-132),(-70,-92)],[14,28,30,28,16],n=12)
    out.append(R(band,"red" if ramp=="blue" else "green",along(LineString(curve([(82,-125),(46,-152),(-12,-158),(-56,-132),(-68,-94)],False,12)),scale_seq(SEQ["iring"],.9),band.buffer(-4)),bands=3,bw=3))
    ear=blob([(-44,-96),(-12,-88),(-14,-52),(-34,-30),(-56,-40),(-60,-76)],10)
    out.append(R(ear,ramp,slits([[(-36,-80),(-26,-68),(-38,-54),(-36,-44)]],4.4,ear.buffer(-3)),bands=3,bw=3,line=line))
    r=circ(-34,-10,28); out.append(R(r.difference(circ(-34,-10,10)),"gold",contour(r,7.5,"bubukan",.85),bands=3,bw=2.5))
    return out

def big_foot(x,flip=False):
    g=blob([(-32,-70),(30,-70),(38,-36),(76,-30),(104,-16),(108,0,'c'),(-40,0,'c'),(-44,-24)],10)
    r=[flat(g,"skin",slits([[(70,-24),(68,-2)],[(88,-18),(88,-2)]],4,g.buffer(-2)))]
    if flip: r=flipx(r)
    return shift(r,x,0)

def body():
    regs=[]
    for sx,rp,m in ((-1,"blue",m_parang(28)),(1,"red",m_parang(28))):
        k=stroke([(60*sx,-500),(200*sx,-520),(312*sx,-440),(330*sx,-320),(300*sx,-236),(352*sx,-176)],[66,100,104,80,46,4],n=12)
        regs.append(ornate(k,rp,m,1.0,("tratasan","bubukan"),rot=40*sx))
    for sx in (-1,1):
        knee=(198*sx,-260); ank=(196*sx,-58)
        sh=stroke([knee,(212*sx,-164),ank],[84,76,44],n=10); regs.append(flat(sh,"skin")); regs+=big_foot(188*sx,sx<0)
        th=stroke([(50*sx,-480),(150*sx,-392),knee],[170,142,92],n=10)
        regs.append(ornate(th,"violet",m_diamond(34),1.0,("tratasan",)))
        regs+=[ring((knee[0]-48,knee[1]+10),(knee[0]+48,knee[1]+10),24,"gold",.9),ring((ank[0]-28,ank[1]-14),(ank[0]+28,ank[1]-14),20,"gold",.8),
               leaf_r((ank[0]+18*sx,ank[1]-20),(ank[0]+66*sx,ank[1]-66),24,.2*sx,"red")]
    strip=box(-300,-4,300,17); regs.append(R(strip,"red",contour(strip,9,"iring",.9),bands=2,bw=4))
    t=blob([(-76,-500,'c'),(-92,-600),(-160,-680),(-214,-760),(-190,-822),(-96,-846),(-30,-830),(30,-830),(96,-846),(190,-822),(214,-760),(160,-680),(92,-600),(76,-500,'c')],12)
    regs.append(flat(t,"skin",slits([[(-150,-724),(-90,-674),(-16,-690)],[(150,-724),(90,-674),(16,-690)],[(-40,-580),(-4,-566)],[(40,-580),(4,-566)]],4.6,t)))
    for sx in (-1,1):
        nk=stroke([(50*sx,-800),(112*sx,-846),(138*sx,-880)],[106,82,72],n=8); regs.append(flat(nk,"skin",slits([[(78*sx,-838),(128*sx,-852)]],4,nk)))
    ap=blob([(-70,-496,'c'),(70,-496,'c'),(88,-380),(58,-240),(0,-104,'c'),(-58,-240),(-88,-380)],12); regs.append(ornate(ap,"green",m_kawung(38),1.15,("tratasan","bubukan")))
    for sx,rp in ((-1,"gold"),(1,"gold")):
        g=stroke([(76*sx,-490),(128*sx,-412),(112*sx,-300),(146*sx,-214)],[30,42,30,3],n=12); regs.append(ornate(g,rp,None,.95,("iring",)))
    # sash chains crossing the chest
    for sx in (-1,1):
        pts=[(150*sx,-800),(40*sx,-690),(-90*sx,-548)]
        ch=stroke(pts,[18,22,18],n=10); regs.append(R(ch,"gold",along(LineString(curve(pts,False,10)),scale_seq(SEQ["bubukan"],1.15),ch.buffer(-3)),bands=3,bw=3))
    for q in crest([(-130,-800),(-60,-740),(60,-740),(130,-800)],-48,26,7,.04): regs.append(_leafr(q,26,"gold"))
    nk=stroke([(-160,-826),(-80,-776),(0,-764),(80,-776),(160,-826)],[12,44,54,44,12],n=12)
    regs.append(R(nk,"red",contour(nk,10,"bubukan",.95)+rosette(0,-765,19)+rosette(-66,-778,14)+rosette(66,-778,14),bands=4,bw=4))
    regs.append(medal(0,-636,44,"violet",n=8))
    # the conflict-marker belt: <<<<<<<  =======  >>>>>>>
    bl=blob([(-196,-546,'c'),(0,-530),(196,-546,'c'),(190,-474,'c'),(0,-456),(-190,-474,'c')],12)
    hs=[]
    def chev(x,d):
        dy=-502+ (x/196)**2*-14
        return stroke([(x+7*d,dy-18),(x-7*d,dy),(x+7*d,dy+18)],[6.6]*3,smooth=False)
    for i in range(4):
        hs.append(chev(-162+i*25,1)); hs.append(chev(162-i*25,-1))
    for x in (-38,0,38): hs+=[box(x-15,-509,x+15,-502),box(x-15,-491,x+15,-484)]
    hs+=along(LineString(curve([(-184,-535),(0,-519),(184,-535)],False,14)),[("dot",5,5,6)],bl)
    hs+=along(LineString(curve([(-180,-483),(0,-468),(180,-483)],False,14)),[("dot",5,5,6)],bl)
    regs.append(R(bl,"gold",hs,bands=4,bw=4))
    return regs

def arm(front):
    def dress(): return [_q for _q in (leaf_r((-24,104),(-96,54),34,.25),leaf_r((-24,116),(-92,126),28,.1,"red"),leaf_r((-24,96),(-58,30),30,.2))]+[ring((-43,118),(43,118),28,"gold",1),ring((-40,90),(40,90),14,"red",.7),medal(0,118,19,"green")]
    w=(88,60,36)
    hand=fist(1.55,"skin") if front else claw(1.35,"skin","white")
    Up,Fo=limb(260,240,w,hand,"skin",extra_u=dress())
    Fo+=[ring((-25,214),(25,214),22,"gold",.85),ring((-24,192),(24,192),12,"red",.6),leaf_r((-18,210),(-64,168),24,.2)]
    return Up,Fo

def gada():
    """Origin at the grip, club head pointing down."""
    regs=[]
    sh=stroke([(0,-66),(0,120),(0,230)],[26,28,34],n=8); regs.append(R(sh,"red",[turn(box(-20,y,20,y+6),-22,(0,y+3)).intersection(sh.buffer(-4)) for y in range(58,210,22)],bands=3,bw=3))
    regs.append(medal(0,-74,26,"gold",n=5))
    for y,dx in ((254,1),(300,1),(350,1),(392,1)):
        r={254:46,300:80,350:82,392:52}[y]
        for s in (-1,1): regs.append(flame_r((s*r*.5,y),(s*(r+50),y-26),32,-.22*s,"white"))
    regs.append(flame_r((0,400),(0,472),44,0,"white"))
    hd=blob([(-26,212,'c'),(26,212,'c'),(52,252),(84,306),(80,362),(48,406),(0,424),(-48,406),(-80,362),(-84,306),(-52,252)],12)
    hs=contour(hd,11,"tratasan",1.0)+pattern(hd.buffer(-20),m_scales(30),margin=1)
    regs.append(R(hd,"violet",hs,bands=5,bw=6))
    for y,w in ((214,70),(408,84)): regs.append(ring((-w/2,y),(w/2,y),22,"gold",.85))
    for y in (6,-30): regs.append(ring((-18,y-14),(18,y-14),10,"gold",.5))
    return regs

def parts():
    U1,F1=arm(True); U2,F2=arm(False)
    p={"body":body(),"headR":zoom(head("red",True,"red"),1.22),"headL":flipx(zoom(head("blue",False,"blue"),1.22)),
       "armF_upper":U1,"armF_fore":F1,"armR_upper":U2,"armR_fore":F2,"gada":gada()}
    return {k:zoom(v,K) for k,v in p.items()}
J={"shoulderF":(182,-790),"shoulderR":(-182,-790),"elbow":(0,260),"hand":(0,283),"neckL":(-142,-864),"neckR":(142,-864)}
K=.89
J={k:(x*K,y*K) for k,(x,y) in J.items()}
HIT=[[round(x*K),round(y*K),round(r*K)] for x,y,r in ((225,-965,115),(-225,-965,115),(150,-1140,75),(-150,-1140,75),(0,-750,150),(0,-600,100),(0,-480,110),(-130,-340,75),(130,-340,75))]
def pose():
    p=parts()
    return Puppet(arm_chain(p,J,"R",55,45)+p["body"]+place(p["headL"],J["neckL"],-5)+place(p["headR"],J["neckR"],5)+arm_chain(p,J,"F",-42,-58,"gada",-145))
