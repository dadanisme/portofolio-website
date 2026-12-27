"""Keluarga: a family of four as one puppet, holding hands. The smallest waves (separate part `arm`)."""
from .common import *

def adult_face(kind):
    """Profile facing right, neck joint at (0,0), about 140 tall."""
    nose=134 if kind!="child" else 108
    pts=[(2,-132,'c'),(36,-124),(66,-104),(88,-86),(nose,-64,'c'),(108,-58),(97,-55,'c'),(106,-46),(99,-40),(104,-32,'c'),(92,-24),(90,-12),(72,-2),(42,2),(8,-6),(-16,-28),(-26,-70),(-22,-112)]
    face=blob(pts,12)
    eye=stroke([(34,-84),(52,-98),(70,-92),(86,-80)],[1.4,13,10,1.2],n=8)
    pupil=ellipse(62,-89,5.6,5.6)
    brow=stroke([(24,-104),(50,-117),(78,-108),(90,-96)],[1.2,5,3.4,1.2],n=8)
    holes=polys(eye.difference(pupil))+[brow,stroke([(100,-65),(92,-61),(91,-56)],[1.2,3.2,1.2],n=6)]
    if kind=="child":  # wide open grin
        holes.append(blob([(100,-37,'c'),(82,-36),(62,-42,'c'),(70,-22),(88,-20)],8))
    else:
        holes.append(stroke([(104,-39),(90,-31),(74,-31),(64,-37),(60,-44)],[1.4,4.4,4.6,3,1.2],n=8))
    holes+=cut_row([(34,-50),(42,-42),(52,-40)],"bubukan",.6,face)
    F=R(face,"face",holes,bands=3,bw=3,line="#4a1d0a")
    out=[F]
    if kind=="father":  # the great curled moustache
        m=stroke([(166,-72),(156,-50),(130,-40),(102,-44),(78,-38),(58,-46),(50,-62),(60,-74),(70,-66)],[3,11,17,21,22,17,11,8,4],n=12)
        out.append(R(m,"black",slits([[(156,-54),(132,-44),(104,-47),(78,-42),(60,-50)]],2.8,m.buffer(-2)),bands=2,line="#0c0605"))
    return out

def head_father():
    f=adult_face("father")
    # blangkon: batik headcloth with its knot at the back
    cap=blob([(40,-126,'c'),(68,-112,'c'),(58,-140),(30,-164),(-12,-170),(-52,-150),(-68,-110),(-60,-72,'c'),(-36,-62),(-20,-72,'c'),(-10,-108),(14,-124)],12)
    knot=ellipse(-72,-84,25,27)
    h=contour(cap,8,"iring",.7)+pattern(cap.buffer(-16),m_diamond(17),margin=.5,rot=-20)
    tail=stroke([(-74,-70),(-94,-44),(-118,-36)],[20,16,3],n=10)
    hair=blob([(-20,-90,'c'),(-8,-52,'c'),(-30,-30),(-50,-48),(-44,-70)],8)
    return [R(hair,"black",bands=2),R(tail,"gold",cut_row([(-76,-68),(-94,-46),(-110,-39)],"bubukan",.7,tail),bands=3)]+f+[R(cap,"blue",h,bands=4),R(knot,"blue",contour(knot,6,"bubukan",.7)+rosette((-72,-84),13,6),bands=3)]

def head_woman():
    f=adult_face("mother")
    cap=blob([(34,-126,'c'),(8,-148),(-36,-152),(-70,-122),(-76,-76),(-56,-40),(-28,-26,'c'),(-16,-60),(-18,-94),(0,-116)],12)
    bun=ellipse(-84,-78,44,50,20)
    hair=fix(cap.union(bun))
    h=cut_row([(24,-132),(-4,-142),(-34,-136),(-58,-112),(-64,-78),(-50,-48)],"iring",.7,hair)
    for r_ in (13,27):
        h+=along(LineString(bun.buffer(-r_).exterior.coords),[("dash",17,3.6,7),("dot",3.8,3.8,7)],cap.buffer(1).union(bun.buffer(-6)))
    out=[R(hair,"black",h,bands=3,bw=4,line="#0c0605")]+f
    for b,t in (((-78,-122),(-90,-162)),((-62,-118),(-52,-160)),((-100,-112),(-128,-140))): out.append(leaf_r(b,t,20,.1,"green"))
    out+=[disc((-76,-122),22,"pink",.9),disc((-6,-52),15,"gold",.9)]
    return out

def head_girl():
    f=adult_face("girl")
    cap=blob([(48,-122,'c'),(40,-146),(0,-156),(-42,-142),(-68,-104),(-66,-60),(-40,-30,'c'),(-20,-50),(-18,-86),(4,-104),(14,-124),(30,-112,'c')],12)
    h=cut_row([(30,-140),(-2,-146),(-36,-132),(-54,-104),(-54,-68),(-42,-46)],"iring",.7,cap)
    out=[]
    for pts in ([(-40,-136),(-72,-168),(-100,-152),(-104,-114)],[(-52,-52),(-66,-22),(-64,8),(-80,28)]):
        br=stroke(pts,[18,40,32,4],n=14)
        hl=[]
        ln=line_(pts,14)
        for t in (.22,.4,.57,.72):
            p=ln.interpolate(t,normalized=True); q=ln.interpolate(t+.03,normalized=True); a=math.atan2(q.y-p.y,q.x-p.x)
            hl+=[g for g in slits([[(p.x+17*math.cos(a+s),p.y+17*math.sin(a+s)),(p.x+9*math.cos(a),p.y+9*math.sin(a))] for s in (2.2,-2.2)],3.8,br.buffer(-3))]
        out.append(R(br,"black",hl,bands=3,line="#0c0605"))
    out.append(R(cap,"black",h,bands=3,bw=4,line="#0c0605")); out+=f
    out+=[disc((-44,-138),18,"red",.9),disc((-56,-58),19,"red",.9),disc((-6,-52),12,"gold",.9)]
    return out

def head_child():
    f=adult_face("child")
    # kuncung: the shaved head with one proud tuft left in front
    skull=blob([(30,-126,'c'),(6,-150),(-34,-150),(-66,-120),(-70,-70),(-44,-30),(-14,-30,'c'),(-20,-100)],12)
    f[0]=R(fix(f[0].shape.union(skull)),"face",f[0].holes,bands=3,bw=3,line="#4a1d0a")
    out=f
    for t,w in (((76,-182),30),((44,-196),28),((100,-156),22)): out.append(R(leaf((28,-124),t,w,-.22),"black",slits([[(36,-134),((28+t[0])/2+3,(-124+t[1])/2)]],3.4),bands=2,line="#0c0605"))
    out.append(disc((30,-126),12,"red",.9))
    out.append(disc((-12,-62),13,"face" if False else "gold",.9))
    return out

def cloth(shape,ramp,m,s=.85,rot=0,rows=("tratasan","bubukan")):
    h=[]; d=7.5
    for q in rows: h+=contour(shape,d,q,s*.9); d+=8.5
    if m: h+=pattern(shape.buffer(-d+2),m,margin=.5,rot=rot)
    return R(shape,ramp,h,bands=5)

def arm_(pts,ramp,w=(34,26,18),hole=True):
    a=stroke(pts,list(w),n=12,smooth=False)
    a=fix(a.union(Point(*pts[1]).buffer(w[1]/2)))
    sh=Point(*pts[0]).buffer(w[0]*.5)
    up=stroke(pts[:2],[w[0],w[1]+2],smooth=False)
    out=[R(a,"prada",[Point(*pts[1]).buffer(3.6)],bands=3,bw=3,line="#5a2a0c"),
         R(up,ramp,contour(up,6,"bubukan",.6)+[Point(*pts[0]).buffer(4.5)],bands=3)]
    x,y=pts[2]; e=pts[1]; L=math.hypot(x-e[0],y-e[1]); ux,uy=(x-e[0])/L,(y-e[1])/L
    out.append(ring((x-ux*20-uy*12,y-uy*20+ux*12),(x-ux*20+uy*12,y-uy*20-ux*12),12,"gold",.55))
    return out
def clasp(c,r=19):
    g=Point(*c).buffer(r,20)
    h=slits([[(c[0]-r*.5,c[1]+k*7),(c[0],c[1]+k*7+4),(c[0]+r*.5,c[1]+k*7)] for k in (-1,0,1)],3.4,g.buffer(-3))
    return [flat(g,holes=h)]

def legs(x,hip,spread,w,face=1,s=.8):
    out=[]
    for dx in (-spread,spread):
        lg=stroke([(x+dx*.6,hip),(x+dx,-34)],[w,w*.55],smooth=False)
        ft=foot(0,0,"prada",s); 
        if face<0: ft=flipx(ft)
        out+=[flat(lg)]+shift(ft,x+dx,-6)+[ring((x+dx-w*.34,-46),(x+dx+w*.34,-46),12,"red",.55)]
    return out

def father(x):
    regs=legs(x,-200,46,44,1,.95)
    sar=blob([(x-92,-312,'c'),(x+100,-312,'c'),(x+96,-200),(x+108,-92,'c'),(x+36,-108),(x+4,-80,'c'),(x-30,-106),(x-96,-94,'c'),(x-86,-200)],12)
    regs.append(cloth(sar,"gold",m_kawung(32),.9))
    fold=stroke([(x+28,-300),(x+44,-210),(x+30,-130),(x+52,-64)],[22,42,34,3],n=12); regs.append(R(fold,"red",cut_row([(x+29,-296),(x+43,-210),(x+32,-132),(x+46,-86)],"wajikan",.75,fold),bands=4))
    regs.append(flat(stroke([(x,-430),(x+8,-485),(x+14,-520)],[76,50,52],n=8)))
    top=blob([(x-28,-496,'c'),(x+38,-492),(x+68,-450),(x+114,-398),(x+132,-340),(x+92,-292,'c'),(x-86,-292,'c'),(x-80,-380),(x-78,-450),(x-60,-482)],12)
    h=contour(top,8,"tratasan",.8)
    # surjan: lurik stripes
    inner=top.buffer(-16)
    for k in range(-4,6):
        ln=LineString([(x+k*24-8,-490),(x+k*24+8,-290)])
        h+=along(ln,[("dash",18,5,6),("dot",5,5,6)] if k%2 else [("diamond",13,9,5)],inner)
    regs.append(R(top,"green",h,bands=5))
    belt=stroke([(x-88,-306),(x+10,-296),(x+100,-308)],[30,34,30],n=10); regs.append(ornate(belt,"red",None,.75,("tratasan","bubukan")))
    regs.append(disc((x+62,-302),22,"gold",.9,8))
    plk=stroke([(x+30,-484),(x+68,-428),(x+86,-364),(x+72,-312)],[10,16,16,10],n=12); regs.append(R(plk,"gold",[Point(px,py).buffer(4) for px,py in ((x+42,-467),(x+61,-440),(x+76,-406),(x+84,-372),(x+79,-340))],bands=3))
    hd=shift(spin(head_father(),3,(0,0)),x+14,-500)
    return regs,hd

def girl(x):
    regs=legs(x,-150,30,30,1,.66)
    dr=blob([(x-28,-306,'c'),(x+30,-306,'c'),(x+38,-240),(x+84,-110,'c'),(x+42,-118),(x+12,-96,'c'),(x-20,-116),(x-52,-94,'c'),(x-80,-112,'c'),(x-40,-240)],10)
    regs.append(cloth(dr,"violet",m_scales(22),.8,rows=("tratasan",)))
    hem=stroke([(x-72,-122),(x-20,-134),(x+30,-132),(x+74,-124)],[18,18,18,18],n=10); regs.append(ornate(hem,"gold",None,.6,("iring",)))
    bl=stroke([(x-36,-232),(x,-224),(x+36,-232)],[24,26,24],n=10); regs.append(ornate(bl,"gold",None,.65,("tratasan",)))
    regs.append(flat(stroke([(x,-300),(x+4,-340)],[30,28])))
    col=blob([(x-34,-308),(x,-322),(x+36,-308),(x+24,-282),(x,-270),(x-24,-282)],8); regs.append(R(col,"gold",contour(col,6,"bubukan",.65),bands=3))
    hd=shift(spin(zoom(head_girl(),.93),-6,(0,0)),x+4,-326)
    return regs,hd

def mother(x):
    """Faces left, looking back at the others."""
    regs=legs(x,-160,30,32,-1,.8)
    kain=blob([(x-52,-350,'c'),(x+52,-350,'c'),(x+80,-260),(x+56,-160),(x+68,-48,'c'),(x,-44),(x-66,-48,'c'),(x-52,-160),(x-66,-260)],12)
    regs.append(cloth(kain,"blue",m_parang(28),.9,rot=40))
    wiru=stroke([(x-30,-340),(x-40,-240),(x-30,-150),(x-46,-52)],[16,30,28,6],n=12); regs.append(R(wiru,"gold",cut_row([(x-30,-336),(x-40,-240),(x-31,-150),(x-43,-66)],"wajikan",.65,wiru),bands=4))
    regs.append(flat(stroke([(x,-440),(x-6,-482),(x-12,-510)],[50,34,36],n=8)))
    keb=blob([(x-30,-482,'c'),(x+24,-482),(x+58,-456),(x+46,-400),(x+42,-360),(x+84,-300,'c'),(x+30,-312),(x-4,-326),(x-40,-306),(x-90,-284,'c'),(x-52,-362),(x-54,-414),(x-66,-452),(x-50,-472)],12)
    regs.append(cloth(keb,"red",m_star(21),.85))
    sel=stroke([(x+36,-470),(x-4,-420),(x-40,-372),(x-54,-300),(x-66,-190),(x-92,-130)],[20,26,26,30,34,3],n=14); regs.append(R(sel,"pink",contour(sel,6.5,"bubukan",.65)+cut_row([(x+30,-462),(x-20,-398),(x-48,-340),(x-60,-240),(x-76,-164)],"wajikan",.6,sel),bands=4))
    belt=stroke([(x-48,-362),(x,-352),(x+48,-362)],[22,26,22],n=10); regs.append(ornate(belt,"gold",None,.65,("tratasan",)))
    hd=shift(spin(flipx(head_woman()),-5,(0,0)),x-12,-492)
    return regs,hd

CH=(360,-196)   # child's waving shoulder
def child(x):
    regs=legs(x,-96,26,34,1,.6)
    pant=blob([(x-46,-134,'c'),(x+50,-134,'c'),(x+62,-70),(x+26,-58,'c'),(x+4,-88),(x-16,-58,'c'),(x-54,-72)],10)
    regs.append(cloth(pant,"green",m_dots(16),.7,rows=("tratasan",)))
    regs.append(flat(stroke([(x,-200),(x+4,-238)],[38,34])))
    belly=blob([(x-28,-214,'c'),(x+22,-214),(x+52,-176),(x+58,-140),(x+40,-124,'c'),(x-42,-124,'c'),(x-44,-170)],10)
    regs.append(flat(belly,holes=[Point(x+40,-146).buffer(4)]))
    oto=blob([(x-22,-216,'c'),(x+22,-212,'c'),(x+30,-170),(x+4,-132,'c'),(x-30,-166)],10); regs.append(R(oto,"gold",contour(oto,7,"bubukan",.7)+rosette((x,-174),17,6),bands=4))
    br=stroke([(x-48,-132),(x,-126),(x+52,-132)],[18,20,18],n=10); regs.append(ornate(br,"red",None,.6,("iring",)))
    hd=shift(spin(zoom(head_child(),.86),-10,(0,0)),x+4,-228)
    return regs,hd

def wave_arm():
    """Child's arm, hanging from the shoulder (0,0); raised by the runtime."""
    a=stroke([(0,0),(8,70),(0,136)],[30,23,17],n=10)
    r=[flat(a,holes=[Point(0,0).buffer(4.5)])]+shift(zoom(slim_hand("open"),.78),0,134)
    r+=[ring((-11,100),(11,100),12,"gold",.55)]
    return r

FX,GX,MX,CX=-312,-76,124,344
def keluarga():
    fb,fh=father(FX); gb,gh=girl(GX); mb,mh=mother(MX); cb,ch=child(CX)
    strip=box(-420,-8,430,16)
    regs=[R(strip,"red",contour(strip,8,"iring",.8),bands=2,bw=4)]
    # far arms (behind the bodies)
    regs+=arm_([(FX-52,-456),(FX-124,-376),(FX-84,-300)],"green",(40,29,18))
    regs+=fb+gb+mb+cb+fh+gh+mh+ch
    # linked hands
    c1=(-186,-288); c2=(16,-286); c3=(240,-204)
    regs+=arm_([(FX+44,-448),(FX+86,-350),c1],"green",(42,30,19))
    regs+=arm_([(GX-22,-288),(GX-58,-236),c1],"violet",(28,22,15))
    regs+=arm_([(GX+22,-288),(GX+52,-238),c2],"violet",(28,22,15))
    regs+=arm_([(MX-30,-450),(MX-82,-372),c2],"red",(34,25,16))
    regs+=arm_([(MX+34,-452),(MX+90,-340),c3],"red",(34,25,16))
    regs+=arm_([(CX-24,-200),(CX-66,-166),c3],"gold",(28,22,15))
    regs+=clasp(c1)+clasp(c2,17)+clasp(c3,17)
    regs.append(R(Point(*CH).buffer(16),"gold",[Point(*CH).buffer(4.5)]))
    return {"parts":{"body":regs,"arm":wave_arm()},"joints":{"shoulderF":CH}}
def pose(fig,a=-102):
    return fig["parts"]["body"]+place(fig["parts"]["arm"],fig["joints"]["shoulderF"],a)
