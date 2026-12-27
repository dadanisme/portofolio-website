"""The tree of life (kayon). Importing this module grows the tree into `regs`."""
from figure import *
from .symbols import symbol
from scipy.ndimage import distance_transform_edt as edt
from kit.regions import _path,_paint
from cast.heal import heal
from .guardian import guardian as raksasa
random.seed(11)
half=[(0,-1600,'c'),(15,-1535),(48,-1440),(108,-1320),(196,-1172),(292,-1012),(374,-858),(424,-716),(440,-590),(420,-470),(372,-368),(322,-292),(292,-228),(288,-168),(304,-112),(322,-62),(312,-18),(286,0,'c')]
def sym(pts):
    a=curve(pts,False,16); return fix(Polygon(a+[(-x,y) for x,y in reversed(a)]))
OUT=sym(half); BW=44; INN=OUT.buffer(-BW); band=OUT.difference(INN)
hw=lambda y:max((x for x,yy in curve(half,False,30) if abs(yy-y)<9),default=0)
def vine(S,C,r,d,turns=1.45,bow=.0,inner=.2):
    dx,dy=S[0]-C[0],S[1]-C[1]; D=max(math.hypot(dx,dy),r*1.02); a=math.atan2(dy,dx); k=math.acos(min(.999,r/D)); t=a+d*k
    T=(C[0]+r*math.cos(t),C[1]+r*math.sin(t)); mx,my=(S[0]+T[0])/2,(S[1]+T[1])/2; nx,ny=-(T[1]-S[1]),(T[0]-S[0])
    return [S,(mx+nx*bow,my+ny*bow)]+spiral_pts(C[0],C[1],r,r*inner,t,d*turns,n=int(20*turns),power=.9)
def two(regs): return regs+flipx(regs)
def fl(c,r,n=7):
    pet=[turn(move(item("drop",r*.95,r*.62),-r*.52,0),i*360/n,(0,0)) for i in range(n)]
    g=move(fix(unary_union(pet+[Point(0,0).buffer(r*.34)])),*c); h=[move(turn(move(item("drop",r*.42,r*.17),-r*.56,0),i*360/n,(0,0)),*c) for i in range(n)]+[Point(c).buffer(r*.13)]
    return R(g,"pink",h,bands=4,bw=max(1.5,r*.09))

# ---------- gate, guardians, birds (right half unless symmetric)
def gate():
    k=.76; G=[]
    def B(x0,y0,x1,y1): g=box(x0,y0,x1,y1); return fix(unary_union([g,mirror(g)]))
    def roof(y,w,h,lift):
        c=curve([(0,y-h,'c'),(w*.3,y-h*.6),(w*.66,y-h*.2),(w,y-h*.12-lift,'c'),(w*.92,y,'c'),(0,y,'c')],False,12); return fix(Polygon(c+[(-x,yy) for x,yy in reversed(c)]))
    st=fix(unary_union([B(0,-16,214,0),B(0,-32,196,-16),B(0,-48,178,-32)]))
    G+=[ornate(st,"blue",None,.9,("bubukan",)),ornate(B(0,-76,168,-48),"red",None,.9,("tratasan",)),ornate(B(78,-246,120,-76),"teal",m_diamond(17),.9,("bubukan",))]
    G+=[ornate(B(116,-262,150,-76),"gold",None,.9,("iring",)),ornate(B(62,-250,80,-76),"gold",None,.8,("bubukan",))]
    d=box(-60,-240,-2,-76); G+=[ornate(g,"red",m_kawung(27),.85,("tratasan",)) for g in (d,mirror(d))]
    lunette=fix(Polygon([(-60,-240)]+[(60*math.cos(t),-240+26*math.sin(t)) for t in np.linspace(math.pi,TAU,24)]+[(60,-240)])); 
    for y,w,h,l,rp in ((-256,214,86,30,"gold"),(-330,158,72,26,"green"),(-392,106,66,22,"red")): G.append(ornate(roof(y,w,h,l),rp,m_scales(16),.85,("tratasan",)))
    for x,y in ((206,-292),(152,-362),(100,-420)):
        for s in (1,-1): G.append(leaf_r((x*s,y),(x*s+24*s,y-30),13,.2*s,"gold"))
    G.append(R(blob([(0,-452,'c'),(18,-470),(11,-494),(24,-518),(0,-560,'c'),(-24,-518),(-11,-494),(-18,-470)],8),"gold",[Point(0,-516).buffer(6),Point(0,-482).buffer(4)],bands=4,bw=3))
    return zoom(G,k)
def guardian():
    """Seated giant with a club, facing the gate (left)."""
    x=0; body=blob([(-46,-92),(-22,-118),(26,-116),(52,-84),(54,-40),(30,-8),(-26,-6),(-56,-34)],10)
    leg=stroke([(30,-26),(-34,-44),(-58,-6)],[44,40,26],n=8); foot_=blob([(-46,-14),(-92,-8),(-96,4),(-40,6)],6)
    head=blob([(-62,-150),(-78,-134,'c'),(-60,-124),(-58,-112),(-30,-102),(8,-110),(20,-140),(8,-172),(-30,-180),(-56,-168)],10)
    hair=blob([(-34,-186),(6,-196),(44,-176),(62,-134),(50,-104),(24,-112),(26,-144),(4,-172)],10)
    club=stroke([(-60,-66),(-86,-130),(-104,-196)],[12,16,38],n=8); armg=stroke([(30,-98),(-6,-60),(-58,-68)],[34,30,22],n=8)
    eye=Point(-34,-146).buffer(11); H=polys(eye.difference(Point(-37,-146).buffer(5)))+slits([[(-72,-126),(-52,-120),(-26,-122)]],4,head.buffer(-2))
    return [ornate(club,"red",None,.7,("bubukan",)),ornate(hair,"black",m_dots(13),.7,("bubukan",),line="#0c0605"),flat(body,"green",[Point(-12,-46).buffer(4)]),ornate(leg,"violet",m_star(15),.7,("bubukan",)),flat(foot_,"green"),flat(head,"red",H),flat(armg,"green"),ring((-52,-80),(-46,-56),10,"gold",.5),
            leaf_r((-22,-176),(-34,-214),17,.15),leaf_r((4,-184),(8,-222),17,.1),leaf_r((-60,-118),(-66,-138),8,0,"white"),ornate(stroke([(-46,-14),(4,-2),(52,-14)],[14,18,12],n=8),"gold",None,.6,("bubukan",))]
def bird():
    """Peacock-like bird facing left, tail sweeping right."""
    out=[]
    for i,(ex,ey) in enumerate(((150,30),(146,58),(130,84),(150,2))): 
        f=stroke([(24,-8),(80,6+i*9),(ex,ey)],[12,15,5],n=8); out.append(R(f,"teal" if i%2 else "green",along(LineString(curve([(30,-6),(80,6+i*9),(ex-8,ey-2)],False,8)),scale_seq(SEQ["bubukan"],.6),f.buffer(-1)),bands=3,bw=2)); out.append(R(Point(ex,ey).buffer(11),"gold",[Point(ex,ey).buffer(4)],bands=3,bw=2))
    b=blob([(-52,-66,'c'),(-36,-74),(-22,-66),(-16,-44),(14,-30),(40,-10),(28,10),(-8,14),(-36,-6),(-40,-38)],10); w=blob([(-12,-30),(18,-30),(56,-4),(30,2),(-2,-6)],8)
    out+=[flat(b,"blue",[Point(-33,-64).buffer(3)]),ornate(w,"red",None,.6,("bubukan",))]+[leaf_r((-28,-72),(-18+k*9,-98+k*5),8,0) for k in range(3)]
    return out+[flat(stroke([(-4,10),(-8,34)],[6,5],smooth=False),"gold")]

# ---------- tree
FRUIT=["ogmo","titik","captions","acr","wedding","nouveau","kingdom","fira","agavi","desti"]
trunk=stroke([(0,-400),(0,-700),(0,-1000),(0,-1300),(0,-1545)],[48,40,30,18,6],n=10)
G=gate(); gU=fix(unary_union([r.shape for r in G]))
gd=shift(zoom(heal(raksasa()),.92),226,-6); bd=shift(zoom(bird(),.86),96,-560)
gdU=fix(unary_union([r.shape for r in gd])); bdU=fix(unary_union([r.shape for r in bd]))
frame=OUT.buffer(80).difference(INN)
obst=[frame,gU.buffer(6),trunk,gdU.buffer(5),bdU.buffer(4)]; stems=[]; fruits=[]; buds=[]; leaves=[]
def lvl(y,r,gap=10): return (hw(y)-BW-gap-r,y)
for S,y,r,d,t,w,fr in (((12,-470),-400,78,1,1.32,19,1),((14,-640),-622,104,-1,1.4,22,1),((12,-850),-852,92,-1,1.4,20,1),((9,-1040),-1052,72,-1,1.36,17,1),((7,-1200),-1214,46,-1,1.3,13,1)):
    C=lvl(y,r); p=vine(S,C,r,d,t,bow=-.14*d,inner=.52 if fr else .2); s=stroke(p,[w,w*.82,w*.66,w*.5],n=5); stems.append((s,p,w)); fruits.append((C,r*.47)); obst+=[s,Point(C).buffer(r*.5+3)]
def clash(g,skip=None,near=None,nr=0):
    q=g if near is None else g.difference(Point(near).buffer(nr))
    return any(q.intersects(o) for o in obst if o is not skip and o.envelope.intersects(q.envelope))
def grow_on(p,w,side,step,lmax,lmin,ang,s=None):
    line=LineString(curve(p,False,4)); L=line.length; t=w*2.0
    while t<L*.95:
        a=line.interpolate(t); b=line.interpolate(min(t+2,L)); dr=math.atan2(b.y-a.y,b.x-a.x); ok=False
        for l in np.linspace(lmax,lmin,10):
            for da in (0,-14,14,-26):
                th=dr+side*math.radians(ang+da); tip=(a.x+l*math.cos(th),a.y+l*math.sin(th))
                if tip[0]<9: continue
                g=leaf((a.x,a.y),tip,max(9,l*.52),bend=-.2*side); test=g.buffer(3.4)
                if clash(test,near=(a.x,a.y),nr=w*.7+7): continue
                leaves.append((g,(a.x,a.y),tip)); obst.append(g); ok=True; break
            if ok: break
        t+=step if ok else step*.4
for s,p,w in list(stems):
    for sd in (1,-1): grow_on(p,w,sd,30,78,20,52)
# ---------- fill what is left with smaller curls, largest hole first
sc=.5; X0,X1,Y0,Y1=0,460,-1600,0
def occupancy():
    S=skia.Surface(int((X1-X0)*sc),int((Y1-Y0)*sc)); c=S.getCanvas(); c.clear(skia.ColorWHITE); c.scale(sc,sc); c.translate(-X0,-Y0)
    for o in obst: c.drawPath(_path(o),_paint("#000000"))
    return S.toarray()[:,:,0]>128
dead=[]
for it in range(170):
    D=edt(occupancy())/sc
    for (dx,dy,dr) in dead:
        yy,xx=int((dy-Y0)*sc),int((dx-X0)*sc); k=int(dr*sc); D[max(0,yy-k):yy+k,max(0,xx-k):xx+k]=0
    iy,ix=np.unravel_index(np.argmax(D),D.shape); Rr=D[iy,ix]; C=(X0+ix/sc,Y0+iy/sc)
    if Rr<13: break
    cand=[]
    for s,p,w in stems:
        ln=LineString(curve(p,False,3)); q=ln.interpolate(ln.project(Point(C))); cand.append((q.distance(Point(C)),(q.x,q.y),w,s))
    tr=(trunk.bounds[2]*.3,min(-420,C[1]+30)); cand.append((math.hypot(C[0]-tr[0],C[1]-tr[1]),tr,16,trunk)); cand.sort(key=lambda q:q[0]); done=False
    for dist,Sp,w,src in cand[:5]:
        for f in (.74,.6,.46):
            r=Rr*f
            if dist<r*1.05 or r<8: continue
            for d in (1,-1):
                ww=max(5,min(w*.72,r*.34)); p=vine(Sp,C,r,d,1.3,bow=-.1*d,inner=.24); s=stroke(p,[ww,ww*.8,ww*.6,ww*.42],n=4)
                if clash(s.buffer(3),skip=src,near=Sp,nr=ww+w+6): continue
                stems.append((s,p,ww)); obst.append(s); buds.append((p[-1],max(6.5,r*.33))); obst.append(Point(p[-1]).buffer(max(6.5,r*.33)+2)); done=True; break
            if done: break
        if done: break
    if done:
        for sd in (1,-1): grow_on(p,ww,sd,17,min(54,Rr*.9),10,52)
    else: dead.append((*C,Rr*.7))

# ---------- assemble
regs=[R(band,"red",contour(band,9,"tratasan",1.05)+contour(band,21,"bubukan",.95),bands=4,bw=5)]
RG=[]
for g,b,t in leaves:
    L_=math.hypot(t[0]-b[0],t[1]-b[1]); h=[]
    if L_>19:
        v=stroke([(b[0]+(t[0]-b[0])*.22,b[1]+(t[1]-b[1])*.22),(b[0]+(t[0]-b[0])*.76,b[1]+(t[1]-b[1])*.76)],[2,max(3,L_*.075),1],n=6); h=polys(v.intersection(g.buffer(-2.3)))
    RG.append(R(g,"green" if L_>26 else "teal",h,bands=4,bw=max(1.2,L_*.05)))
for s,p,w in stems:
    ln=LineString(curve(p,False,4)); h=along(ln,scale_seq(SEQ["iring"],max(.45,min(.95,w/19))),s.buffer(-1.5)) if w>8 else []
    RG.append(R(s,"gold",h,bands=4,bw=max(1.2,w*.12)))
for c,r in buds: RG.append(fl(c,r*1.15,6))
regs+=two(RG+gd+bd); regs.append(R(trunk,"gold",pattern(trunk,m_scales(16),margin=3),bands=4,bw=3)); regs+=G
names=FRUIT
for i,(c,r) in enumerate(fruits):
    for sd,nm in ((1,names[i]),(-1,names[i+5])):
        cc=(c[0]*sd,c[1]); disc=Point(cc).buffer(r,32); petals=[leaf((cc[0]+r*.9*math.cos(a),cc[1]+r*.9*math.sin(a)),(cc[0]+(r+9)*math.cos(a+.12),cc[1]+(r+9)*math.sin(a+.12)),9,0) for a in np.linspace(0,TAU,int(r*.62),False)]
        regs.append(R(fix(unary_union([disc]+petals)),"red" if sd>0 else "blue",symbol(nm,cc,r*.8),bands=4,bw=r*.12))
