"""Ksatria: refined knight (from scene/satria.py)."""
from .common import *

def _bt(g):
    c=list(g.exterior.coords); return c[0],max(c,key=lambda p:math.hypot(p[0]-c[0][0],p[1]-c[0][1]))

def head():
    """Profile facing right; neck joint at (0,0)."""
    face=blob([(2,-128,'c'),(30,-119),(58,-103),(96,-84),(142,-66,'c'),(124,-60),(104,-60,'c'),(111,-51),(101,-47,'c'),(105,-42),(96,-37,'c'),(100,-27),(88,-13),(58,-4),(20,-5),(-12,-22),(-26,-60),(-24,-100)],12)
    # long almond eye with heavy upper lid and a held pupil
    eye=blob([(34,-80,'c'),(52,-88),(72,-86),(96,-72,'c'),(74,-74),(54,-74)],10)
    pupil=circ(70,-80,4.6)
    eyeh=polys(eye.difference(pupil).difference(LineString([(70,-80),(70,-66)]).buffer(2.4)))
    lid=stroke([(36,-90),(58,-97),(80,-91),(100,-78)],[1,3.8,3.6,1],n=8)
    brow=stroke([(24,-100),(48,-112),(76,-104),(96,-90)],[1,5,4,1],n=8)
    nose=stroke([(116,-67),(106,-71),(101,-64),(108,-63)],[1,3.6,3.2,1],n=6)
    kumis=stroke([(106,-53),(92,-55),(80,-50),(72,-52),(74,-57)],[1,3.8,3.6,3.4,1.5],n=8)
    mouth=stroke([(103,-45.5),(90,-43),(76,-37),(70,-42)],[2,4,3.6,1],n=8)
    chin=stroke([(91,-24),(78,-15),(60,-12)],[1,3.5,1],n=6)
    F=R(face,"face",eyeh+[lid,brow,nose,kumis,mouth,chin],bands=3,bw=3,line="#4a1d0a")
    cap=blob([(18,-126,'c'),(-4,-146),(-44,-146),(-76,-116),(-82,-72),(-62,-32),(-28,-12,'c'),(-14,-40),(-20,-80),(-10,-112)],12)
    # gelung: full crescent sweeping up and forward
    spine=[(-52,-46),(-116,-66),(-166,-128),(-170,-208),(-118,-268),(-40,-276),(20,-240),(38,-196)]
    bun=stroke(spine,[52,78,98,100,88,66,36,6],n=14)
    holes=[]
    def row(off,r,step,t0,t1,flip=1):
        line=np.array(curve(spine,False,30)); d=np.gradient(line,axis=0); L=np.hypot(d[:,0],d[:,1]); n=np.stack([-d[:,1]/L,d[:,0]/L],1)
        wid=np.interp(np.linspace(0,7,len(line)),range(8),[52,78,98,100,88,66,36,6])
        ln=LineString(line+n*(wid*off)[:,None]); s=ln.length*t0; out=[]
        while s<ln.length*t1:
            p=ln.interpolate(s); q=ln.interpolate(s+3); ang=math.atan2(q.y-p.y,q.x-p.x)
            out.append(curl(p.x,p.y,r,ang+math.pi*.5*flip,1.15*flip,3.8,3.6,.3))
            s+=step
        return out
    pr=bun.buffer(-4.5)
    cur=row(.2,11.5,30,.12,.85,1)+row(-.17,11.5,30,.14,.84,-1)
    keep=[]
    for c in cur:
        if pr.contains(c) and all(c.distance(k)>3.5 for k in keep): keep.append(c)
    line=np.array(curve(spine,False,30))
    mid=LineString(line)
    holes+=keep
    for h in contour(bun,7.5,"bubukan",.78):
        if h.distance(cap)>4 and all(h.distance(k)>3.2 for k in keep): holes.append(h)
    hair=R(fix(bun),"black",holes,bands=3,bw=4,line="#0c0605")
    CAP=R(cap,"black",contour(cap,9,"iring",.62),bands=3,bw=3,line="#0c0605")
    out=[hair,CAP]
    for b,t,w,bd,rp in (((-168,-150),(-260,-176),36,.2,"gold"),((-166,-188),(-256,-242),38,.22,"red"),((-144,-226),(-212,-314),38,.2,"gold"),((-166,-116),(-240,-108),28,.12,"green"),((-108,-262),(-138,-350),32,.16,"red"),((-66,-272),(-68,-354),28,.1,"gold")):
        out.append(flame_r(b,t,w,bd,rp))
    out.append(medal(-104,-264,18,"gold",n=5))
    out.append(F)
    # sinom: hair curls at the temple and nape
    g=curl(-6,-84,9,-1.7,1.2,6,3.8,.3,lead=[(-22,-104),(-13,-98)]); out.append(R(g,"black",line="#0c0605"))
    for pts in ([(20,-122),(2,-112),(-4,-98)],[(-14,-72),(-10,-52),(-18,-38)]):
        out.append(R(stroke(pts,[7,4.5,1.5],n=8),"black",line="#0c0605"))
    # headphones worn as a diadem
    band=stroke([(28,-124),(4,-149),(-36,-154),(-70,-128),(-76,-92),(-54,-62)],[11,18,20,20,18,14],n=12)
    for g in crest([(22,-138),(-4,-162),(-40,-164),(-70,-142)],36,18,5,.1,0,.6): out.append(leaf_r(*_bt(g),18,.1,"gold"))
    bl=LineString(curve([(26,-125),(4,-149),(-36,-154),(-70,-128),(-76,-92),(-56,-64)],False,12))
    out.append(R(band,"red",along(bl,scale_seq(SEQ["iring"],.72),band.buffer(-2.5)),bands=3,bw=3))
    cup=circ(-38,-58,30); out.append(R(cup,"gold",contour(cup,7,"bubukan",.78)+rosette(-38,-58,15),bands=4,bw=4))
    for b,t,w,rp in (((-52,-40),(-90,4),22,"green"),((-40,-32),(-56,24),18,"red"),((-60,-56),(-114,-34),20,"green")): out.append(leaf_r(b,t,w,-.15,rp))
    return out

def body():
    regs=[]
    k1=stroke([(-30,-492),(-128,-500),(-214,-446),(-248,-352),(-232,-268),(-262,-196)],[54,82,88,74,46,4],n=12)
    k2=stroke([(-34,-470),(-104,-440),(-150,-370),(-150,-290),(-178,-232)],[44,56,50,34,4],n=12)
    regs+=[ornate(k1,"blue",m_parang(24),.95,("tratasan","bubukan"),rot=35),ornate(k2,"red",m_star(20),.85,("tratasan",))]
    for sx,knee,ank,ramp in ((-1,(-152,-256),(-176,-56),"violet"),(1,(150,-256),(152,-56),"violet")):
        th=stroke([(26*sx,-462),(96*sx,-352),knee],[104,88,58],n=10); sh=stroke([knee,((knee[0]+ank[0])/2+(6 if sx>0 else -14),-150),ank],[56,48,27],n=10)
        regs+=[flat(sh)]+foot(ank[0],0)+[ornate(th,ramp,m_star(21),.9,("tratasan",))]
        a=(knee[0]-31,knee[1]+6); b=(knee[0]+31,knee[1]+6)
        regs+=[ring(a,b,16,"gold"),ring((ank[0]-17,ank[1]-16),(ank[0]+17,ank[1]-16),13,"red",.6),leaf_r((ank[0]-12,ank[1]-18),(ank[0]-44,ank[1]-48),16,.2)]
    strip=fix(Polygon([(-206,0),(250,0),(250,17),(-206,17)])); regs.append(R(strip,"red",contour(strip,8,"iring",.8),bands=2,bw=4))
    t=blob([(34,-516,'c'),(44,-590),(58,-650),(76,-672),(70,-694),(104,-722),(152,-738),(166,-762),(146,-788),(104,-800),(92,-836,'c'),(30,-842,'c'),(22,-812),(-60,-786),(-186,-776),(-206,-758),(-188,-738),(-92,-724),(-52,-690),(-38,-610),(-34,-516,'c')],12)
    regs.append(flat(t,holes=slits([[(20,-560),(16,-590)]],3.6,t)+[Point(52,-672).buffer(4)]))
    # sumping of chest ornaments: crescent collar with hanging petals
    for q in crest([(-26,-776),(4,-742),(58,-726),(106,-762)],-34,17,7,.04): regs.append(leaf_r(*_bt(q),17,.04,"gold"))
    nk=stroke([(-38,-808),(-6,-766),(30,-750),(74,-760),(118,-794)],[5,30,44,30,5],n=14)
    regs.append(R(nk,"red",contour(nk,7,"bubukan",.72)+rosette(32,-751,13),bands=4,bw=3))
    nk2=stroke([(-22,-814),(10,-786),(52,-780),(100,-804)],[6,18,18,6],n=12); regs.append(R(nk2,"gold",contour(nk2,6,"bubukan",.7),bands=3,bw=2))
    ch=stroke([(-22,-778),(0,-690),(28,-662)],[8,10,8],n=10); regs.append(R(ch,"gold",along(LineString(curve([(-22,-778),(0,-690),(28,-662)],False,10)),scale_seq(SEQ["bubukan"],.74),ch.buffer(-1.5)),bands=2,bw=2))
    ch2=stroke([(112,-780),(66,-690),(28,-662)],[8,10,8],n=10); regs.append(R(ch2,"gold",along(LineString(curve([(112,-780),(66,-690),(28,-662)],False,10)),scale_seq(SEQ["bubukan"],.74),ch2.buffer(-1.5)),bands=2,bw=2))
    for b,t_,w in (((28,-662),(6,-622),20),((28,-662),(52,-624),20),((28,-662),(30,-606),24)): regs.append(leaf_r(b,t_,w,0,"gold"))
    regs.append(medal(28,-664,24,"green"))
    # keris sheath at the back
    regs+=[leaf_r((-30,-560),(-150,-664),30,-.1,"gold"),flat(blob([(-140,-650),(-158,-684),(-186,-700),(-194,-682),(-172,-664),(-152,-640)]),"red")]
    ap=blob([(-26,-500,'c'),(48,-500,'c'),(74,-400),(56,-286),(20,-176,'c'),(-12,-280),(-30,-394)],12); regs.append(ornate(ap,"green",m_kawung(30),1,("tratasan","bubukan")))
    for p,w,rp in (([(48,-486),(100,-420),(96,-320),(120,-250)],[24,30,24,3],"red"),([(-14,-486),(-44,-410),(-40,-320),(-62,-256)],[22,28,22,3],"gold")): g=stroke(p,w,n=12); regs.append(ornate(g,rp,None,.8,("iring",)))
    # the little USB cable and plug hanging from the sash
    cb=stroke([(44,-488),(128,-450),(150,-384),(138,-330),(150,-296)],[10,10,10,10,10],n=12)
    regs.append(R(cb,"white",along(LineString(curve([(56,-481),(128,-448),(150,-384),(138,-330),(150,-300)],False,12)),[("dash",9,3.6,7)],cb.buffer(-2.4)),bands=2,bw=2))
    neck_=poly([(134,-302),(166,-302),(166,-266),(134,-266)]).buffer(5)
    metal=poly([(138,-264),(162,-264),(162,-232),(138,-232)])
    regs.append(R(neck_,"white",slits([[(140,-290),(160,-290)],[(140,-278),(160,-278)]],3.8,neck_),bands=3,bw=3))
    regs.append(R(metal,"white",[box(142,-249,148,-240),box(152,-249,158,-240)],bands=2,bw=2))
    bl=stroke([(-48,-516),(0,-500),(54,-514)],[34,42,34],n=10); regs.append(ornate(bl,"gold",None,.85,("tratasan","bubukan")))
    bd=Polygon([(2,-540),(28,-504),(2,-462),(-24,-504)]); regs.append(R(bd,"red",rosette(2,-503,17),bands=4,bw=4))
    return regs

def arm_dress(w):
    y=92; k=w*.5
    return [leaf_r((-k*.6,y),(-k*2.6,y-46),24,.25),leaf_r((-k*.5,y+4),(-k*2.9,y+4),18,.1,"red"),leaf_r((-k*.6,y-4),(-k*1.4,y-66),20,.2),
            ring((-k-3,y+8),(k+3,y+8),18,"gold"),ring((-k-1,y-10),(k+1,y-10),10,"red",.55),medal(0,y+8,13,"green",n=5)]
def hand_grip():
    return fist(1.0)
def hand_point():
    """Thumb and middle finger meet in a ring, index finger long."""
    palm=blob([(-9,-3),(9,-3),(17,18),(14,38),(-6,42),(-15,22)])
    idx=stroke([(2,32),(0,62),(-8,90),(-18,112)],[13,10,8,4],n=10)
    mid=stroke([(10,28),(18,52),(20,70),(32,66)],[12,10,9,7],n=10)
    th=stroke([(8,8),(30,24),(40,46),(32,66)],[14,11,8,6],n=10)
    ri=stroke([(-4,36),(-16,56),(-18,72),(-8,76)],[10,9,8,5],n=10)
    lil=stroke([(-12,28),(-30,44),(-40,66),(-38,88)],[9,8,6,3],n=10)
    g=U(palm,idx,mid,th,ri,lil)
    return [flat(g,"prada",slits([[(8,32),(14,50)],[(-2,38),(-9,56)]],3.5,g.buffer(-2.5)))]
def arm(hand_regs):
    w=(46,30,19)
    Up,Fo=limb(255,235,w,hand_regs,extra_u=arm_dress(46))
    Fo+=[ring((-14,212),(14,212),14,"gold",.6),ring((-13,199),(13,199),8,"red",.45),leaf_r((-10,208),(-38,180),15,.2),leaf_r((-10,214),(-36,222),12,-.1,"green")]
    return Up,Fo

def keris():
    """Origin at the grip, blade points down."""
    n=11; y0=44; y1=292
    L=[];Rr=[];mid=[]
    for i in range(121):
        t=i/120; y=y0+(y1-y0)*t; a=13*(1-t*.55); x=a*math.sin(t*n*math.pi)
        wd=(27 if t<.05 else 23)*(1-t**2.4)+1
        L.append((x-wd,y)); Rr.append((x+wd,y)); mid.append((x,y))
    blade=poly(L+[(0,y1+14)]+Rr[::-1])
    core=stroke(mid[6:100],[1,5.4,4.6,3.6,1],smooth=False)
    B=R(blade,"white",along(LineString(mid[8:104]),[("drop",17,5.4,7)],blade.buffer(-4)),bands=4,bw=3,line="#3a2a18")
    # ganja: flared base of the blade with the little hook
    ganja=blob([(-30,34,'c'),(-6,28),(20,28),(40,20,'c'),(34,42),(18,52,'c'),(0,46),(-22,52,'c'),(-20,42)],8)
    G=R(ganja,"gold",slits([[(-18,39),(2,37),(22,35)]],3.8,ganja.buffer(-3)),bands=3,bw=3)
    mendak=stroke([(-15,26),(15,26)],[13,13],smooth=False); M=R(mendak,"red",along(LineString([(-13,26),(13,26)]),[("dot",4.4,4.4,4)],mendak),bands=2,bw=2)
    hilt=blob([(-10,24),(11,24),(12,0),(14,-18),(8,-34),(-8,-42),(-30,-40,'c'),(-22,-28),(-10,-24),(-12,-6),(-13,12)],10)
    H=R(hilt,"red",slits([[(-5,14),(6,8)],[(-5,3),(7,-4)],[(-3,-9),(7,-16)]],3.6,hilt.buffer(-2.5))+[circ(0,-30,4)],bands=4,bw=3)
    return [B,H,M,G]

def parts():
    h=shift(spin(zoom(head(),1.0),14,(0,0)),62,-828)
    neck=flat(stroke([(40,-796),(58,-836),(78,-868)],[74,54,56],n=8))
    U1,F1=arm(hand_grip()); U2,F2=arm(hand_point())
    return {"body":[neck]+body()+h,"armF_upper":U1,"armF_fore":F1,"armR_upper":U2,"armR_fore":F2,"keris":keris()}
J={"shoulderF":(136,-762),"shoulderR":(-186,-757),"elbow":(0,255),"hand":(0,265)}
HIT=[[75,-900,80],[10,-960,75],[50,-750,85],[10,-660,65],[5,-560,60],[0,-440,85],[0,-340,80]]
def pose():
    p=parts()
    return Puppet(arm_chain(p,J,"R",28,-105)+p["body"]+arm_chain(p,J,"F",-30,-75,"keris",-112))
