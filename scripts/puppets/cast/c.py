"""cendekia, kembang, pengantin."""
from .lib import *

# ------------------------------------------------ cendekia: the owl who reads
def lontar(cx,cy,w,h,ang,ramp="horn",lines=2):
    g=P_([(cx-w/2,cy-h/2,'c'),(cx+w/2,cy-h/2,'c'),(cx+w/2+9,cy),(cx+w/2,cy+h/2,'c'),(cx-w/2,cy+h/2,'c'),(cx-w/2-9,cy)],6)
    hs=[dot(cx-w*.28,cy,4.4),dot(cx+w*.28,cy,4.4)]
    for k in range(lines):
        y=cy+(k-(lines-1)/2)*11
        for x0,x1 in ((-.48,-.34),(-.21,.21),(.34,.48)):
            hs+=along(LineString([(cx+x0*w,y),(cx+x1*w,y)]),[("dash",12,3.8,5),("dot",3.8,3.8,5)],g)
    f=lambda q:turn(q,ang,(cx,cy))
    return R(f(g),ramp,[f(q) for q in hs],bands=3,bw=3)

def cendekia():
    out=[rod(-190)]
    # carved reading stool the owl stands on
    out.append(ground(-168,176,20,"red"))
    for s in (1,-1):
        leg=S([(s*98,-86),(s*78,-56),(s*118,-30),(s*132,-14)],[26,22,20,24]); out.append(E(leg,"gold",None,.65,("bubukan",)))
    out.append(E(P_([(-34,-84,'c'),(34,-84,'c'),(14,-52),(30,-16,'c'),(-30,-16,'c'),(-14,-52)],8),"red",None,.7,("bubukan",)))
    seat=S([(-140,-90),(0,-94),(140,-90)],[30,34,30]); out.append(R(seat,"gold",along(LineString([(-132,-91),(132,-91)]),scale_seq(SEQ["iring"],.9),seat.buffer(-3)),bands=4,bw=4))
    # tail feathers behind
    for b,t,w,rp in (((-60,-190),(-210,-96),50,"teal"),((-70,-220),(-226,-168),46,"blue"),((-44,-170),(-150,-40),44,"green")): out.append(feather(b,t,w,.08,rp))
    for x in (-52,40):
        out.append(R(S([(x,-164),(x,-120)],[46,30]),"horn",bands=2,bw=3))
        for dx in (-22,0,24): out.append(R(S([(x,-124),(x+dx*.6,-118),(x+dx,-102)],[13,11,4],n=8),"gold",bands=2,bw=2))
    body=P_([(-70,-400),(60,-404),(108,-330),(110,-236),(72,-166),(0,-140),(-68,-162),(-108,-226),(-112,-320)],14)
    out.append(E(body,"violet",m_scales(22),.95,("tratasan",)))
    out.append(E(P_([(-30,-376),(54,-374),(80,-296),(60,-206),(16,-170),(-30,-210),(-48,-296)],12),"white",m_dots(18,.2),.85,("bubukan",)))
    # far wing
    out.append(E(P_([(70,-372),(132,-330),(158,-262),(150,-220,'c'),(110,-262),(70,-292)],10),"blue",None,.8,("tratasan",)))
    # head: two great tufts, two great lenses
    for pts,rp in (([(-70,-510),(-136,-572),(-182,-642,'c'),(-112,-622),(-40,-552)],"teal"),([(66,-510),(126,-570),(176,-640,'c'),(100,-620),(30,-550)],"teal")):
        g=P_(pts,10); tip=pts[2][:2]; mid=((pts[0][0]+pts[4][0])/2,(pts[0][1]+pts[4][1])/2)
        out.append(R(g,rp,contour(g,9,"iring",.7)+slits([[mid,((mid[0]+tip[0])/2,(mid[1]+tip[1])/2+4),(tip[0]*.9+mid[0]*.1,tip[1]*.9+mid[1]*.1)]],4.5,g.buffer(-14)),bands=4,bw=4))
    head=P_([(-116,-474),(-92,-546),(0,-570),(96,-544),(122,-470),(92,-398),(0,-372),(-90,-398)],14)
    out.append(E(head,"violet",None,.95,("tratasan",)))
    out+=fan([(-62,-536),(0,-552),(62,-536)],30,22,5,("gold","red"),.04)
    out.append(band([(-78,-520),(0,-544),(78,-520)],[18,30,18],"gold",.8))
    out.append(medal((0,-546),22,"red",6))
    for x,s in ((-54,1),(58,-1)):
        disc=dot(x,-466,60); rays=[turn(move(item("drop",17,7),x-42,-466),a,(x,-466)) for a in range(0,360,20)]
        out.append(R(disc,"face",rays,bands=3,bw=3))
        rim=dot(x,-466,44).difference(dot(x,-466,31))
        eye=dot(x,-466,23).difference(dot(x+5,-458,11)); eye=eye.difference(turn(box(x-32,-460.5,x+2,-455.5),0,(x,-458)))
        out.append(R(dot(x,-466,44),"white",polys(eye),bands=2,bw=3))
        out.append(R(rim,"gold",contour(rim,6.5,"bubukan",.62,keep=1.8),bands=2,bw=3))
    out.append(R(S([(-18,-474),(2,-490),(22,-474)],[11,11,11]),"gold",bands=2,bw=2))
    out.append(R(S([(-96,-470),(-132,-484),(-138,-456)],[9,8,6]),"gold",bands=2,bw=2))
    beak=P_([(-16,-446,'c'),(2,-454),(22,-446,'c'),(20,-412),(-2,-384,'c'),(4,-414)],8)
    out.append(R(beak,"gold",slits([[(3,-440),(8,-420),(2,-402)]],3.6,beak.buffer(-3)),bands=3,bw=3))
    # the manuscript, fanned open like a concertina on its cord
    out.append(R(S([(-100,-322),(-128,-226),(-112,-170),(-138,-128)],[6,6,6,5]),"red",bands=1))
    for k,(cx,cy,ang) in enumerate(((66,-326,-17),(82,-262,-5),(68,-200,8))):
        out.append(lontar(cx,cy,262,38,ang,("horn","white","horn")[k],2))
    out+=[medal((-140,-122),19,"red",6),R(S([(-134,-110),(-150,-78)],[10,3]),"red",bands=1)]
    # near wing holding the page
    wing=P_([(-78,-390),(-118,-344),(-130,-268),(-104,-214),(-60,-206),(-30,-226,'c'),(-64,-240),(-46,-262,'c'),(-78,-270),(-60,-300,'c'),(-76,-340)],10)
    out.append(E(wing,"blue",None,.85,("tratasan","bubukan")))
    out.append(medal((-88,-352),22,"gold",6))
    tip=P_([(166,-262),(202,-246),(198,-212,'c'),(184,-232),(174,-204,'c'),(164,-232),(150,-212,'c'),(146,-250)],8); out.append(E(tip,"blue",None,.55,("bubukan",)))
    return out

# ------------------------------------------------ kembang: a vase where no two hearts match
def stem(pts,w=11): return R(S(pts,[w+4,w,w-1]),"green",bands=2,bw=3)
def petals(c,n,r,w,rot=0,kind="point"):
    out=[]
    for i in range(n):
        a=rot+TAU*i/n; t=(c[0]+r*math.cos(a),c[1]+r*math.sin(a))
        if kind=="point": out.append(leaf(c,t,w,0))
        else: out.append(U(S([c,(c[0]+(t[0]-c[0])*.68,c[1]+(t[1]-c[1])*.68)],[w*.35,w*.8],smooth=False),dot(c[0]+(t[0]-c[0])*.68,c[1]+(t[1]-c[1])*.68,w/2)))
    return U(*out,dot(c[0],c[1],r*.45))
def bloom(c,r,n,ramp,heart,hramp="gold",kind="point",rot=0,w=None):
    cx,cy=c; g=petals(c,n,r,w or r*.66,rot,kind); h=[]
    for i in range(n):
        a=rot+TAU*i/n
        h.append(turn(move(item("drop",r*.34,r*.14),cx+r*.72,cy),math.degrees(a),c))
    d=dot(cx,cy,r*.52)
    H=[]
    if heart=="kawung": H=rosette(c,r*.46,4)
    elif heart=="star": H=[Polygon([(cx+(r*.42 if k%2==0 else r*.18)*math.cos(TAU*k/10-1.57),cy+(r*.42 if k%2==0 else r*.18)*math.sin(TAU*k/10-1.57)) for k in range(10)])]
    elif heart=="scales": H=pattern(d,m_scales(r*.26),margin=2.5)
    elif heart=="spiral": H=polys(S(spiral_pts(cx,cy,r*.4,r*.05,0,2.1,60),r*.075,n=3))
    elif heart=="diamond": H=pattern(d,m_diamond(r*.27),margin=2.5)
    elif heart=="dots": H=[dot(cx,cy,r*.1)]+[dot(cx+r*.3*math.cos(TAU*k/8),cy+r*.3*math.sin(TAU*k/8),r*.07) for k in range(8)]
    elif heart=="moon": H=[dot(cx,cy,r*.34).difference(dot(cx+r*.14,cy-r*.1,r*.29)),dot(cx+r*.18,cy-r*.14,r*.07)]
    elif heart=="heart": H=[blob([(cx,cy+r*.36,'c'),(cx-r*.34,cy),(cx-r*.24,cy-r*.3),(cx,cy-r*.14,'c'),(cx+r*.24,cy-r*.3),(cx+r*.34,cy)],10)]
    return [R(g,ramp,h,bands=4,bw=max(2,r*.085)),R(d,hramp,H,bands=3,bw=max(1.6,r*.05))]

def kembang():
    out=[rod(-150)]
    # foliage and stems
    S_=[[(-8,-250),(-70,-380),(-170,-420)],[(-4,-250),(-46,-420),(-100,-516)],[(0,-250),(-14,-420),(8,-560)],[(6,-250),(50,-420),(112,-524)],[(10,-250),(76,-370),(180,-412)],
        [(-20,-250),(-110,-300),(-196,-286)],[(20,-250),(110,-290),(198,-274)]]
    for p in S_: out.append(stem(p))
    for b,t,w,bd in (((-60,-360),(-150,-528),52,-.18),((-30,-430),(-60,-606),40,.2),((46,-410),(52,-616),44,-.16),((60,-360),(180,-518),52,.18),((-80,-300),(-236,-352),44,.2),((86,-300),(238,-352),44,-.2),((-60,-270),(-176,-196),40,-.25),((60,-270),(176,-188),40,.25)):
        out.append(feather(b,t,w,bd,"green" if t[0]<0 else "teal"))
    for x,y,a in ((-200,-470,-1),(204,-466,1)):
        out.append(R(curl(x,y,26,1.4 if a<0 else 1.7,1.3*a,11,5,lead=[(x*.4,-400),(x*.72,-448)]),"green",bands=2,bw=3))
    for p in ((-228,-262),(230,-244),(-46,-640),(80,-612)):
        base=(p[0]*.7,p[1]+46 if p[1]<-500 else p[1]-20)
        out.append(R(S([(base[0]*.8,base[1]+16),base,p],[7,6,5]),"green",bands=1)); g=leaf((p[0],p[1]+10),(p[0]*1.04,p[1]-30),24,0); out.append(R(g,"pink",slits([[(p[0],p[1]+2),(p[0]*1.03,p[1]-18)]],3.6,g.buffer(-3)),bands=3,bw=2))
    out+=bloom((8,-552),76,8,"red","kawung","gold")
    out+=bloom((-106,-502),62,6,"gold","star","red","round",-.3)
    out+=bloom((116,-508),64,12,"white","dots","gold",w=30)
    out+=bloom((-172,-414),66,5,"pink","spiral","white","round",-1.57)
    out+=bloom((176,-406),64,7,"violet","moon","gold","round",.2)
    out+=bloom((-188,-284),48,10,"blue","heart","white",w=28)
    out+=bloom((194,-272),50,6,"gold","diamond","red")
    out+=bloom((-58,-378),58,9,"pink","scales","gold","round",.1)
    out+=bloom((66,-372),60,6,"red","heart","white",rot=.52)
    # the vase
    for s in (1,-1):
        h=S([(s*44,-258),(s*112,-262),(s*148,-214),(s*124,-164),(s*80,-144),(s*88,-182),(s*112,-190)],[20,18,17,17,18,10,6],n=14); out.append(R(h,"gold",along(LineString(curve([(s*52,-259),(s*112,-262),(s*148,-214),(s*124,-164),(s*90,-148)],False,10)),scale_seq(SEQ["bubukan"],.8),h.buffer(-3.5)),bands=3,bw=3))
    vase=P_([(-64,-290,'c'),(64,-290,'c'),(40,-252),(48,-222),(100,-178),(92,-112),(50,-68),(24,-54,'c'),(-24,-54,'c'),(-50,-68),(-92,-112),(-100,-178),(-48,-222),(-40,-252)],12)
    out.append(E(vase,"blue",m_kawung(34),.95,("tratasan","bubukan")))
    out.append(band([(-64,-288),(0,-292),(64,-288)],[22,26,22],"gold",.8))
    out.append(band([(-48,-232),(0,-222),(48,-232)],[20,26,20],"gold",.8))
    foot_=P_([(-24,-60,'c'),(24,-60,'c'),(36,-40),(78,-22,'c'),(-78,-22,'c'),(-36,-40)],8); out.append(E(foot_,"gold",None,.7,("bubukan",)))
    out.append(medal((0,-166),38,"red",8))
    out.append(ground(-104,104,24,"red"))
    return [rod(-145)]+zoom(out[1:],.955)

# ------------------------------------------------ pengantin: two crowns, one point
def veil(pts,r=7):
    ln=LineString(curve(pts,False,12)); n=int(ln.length/(r*1.55))
    b=[ln.interpolate(i/n,normalized=True) for i in range(n+1)]
    g=U(S(pts,4.6),*[dot(p.x,p.y,r) for p in b]); return [R(g,"white",[dot(p.x,p.y,r*.34) for p in b[1:-1]],bands=2,bw=2),leaf_r((pts[-1][0],pts[-1][1]),(pts[-1][0],pts[-1][1]+32),18,0,"white")]

def half(female):
    """One partner facing +x, standing with feet around x=0."""
    out=[]
    # train of the cloth
    if female:
        out.append(E(P_([(-52,-190,'c'),(-88,-120),(-146,-18,'c'),(-60,-20),(-20,-90,'c')],10),"red",None,.8,("tratasan",)))
    else:
        for p,w,rp in (([(-44,-278),(-106,-250),(-124,-172),(-106,-112),(-134,-58)],[30,44,38,24,3],"blue"),([(-40,-262),(-80,-200),(-70,-130),(-96,-84)],[24,30,20,3],"red")):
            out.append(E(S(p,w),rp,None,.75,("tratasan",)))
    out.extend(foot(-30,-16,s=.72)); out.extend(foot(34,-16,s=.72))
    if female:
        wrap=P_([(-50,-274,'c'),(44,-276,'c'),(60,-200),(46,-110),(66,-38,'c'),(-52,-36,'c'),(-56,-120),(-64,-206)],10)
        out.append(E(wrap,"violet",m_kawung(27),.85,("tratasan","bubukan")))
    else:
        wrap=P_([(-52,-274,'c'),(46,-276,'c'),(72,-190),(84,-48,'c'),(34,-40,'c'),(6,-150,'c'),(-22,-42,'c'),(-70,-48,'c'),(-64,-190)],10)
        out.append(E(wrap,"violet",m_parang(21),.85,("tratasan",),rot=38))
    ap=P_([(6,-270,'c'),(42,-272,'c'),(60,-180),(34,-70,'c'),(8,-170)],10); out.append(E(ap,"green" if female else "red",None,.7,("iring","bubukan")))
    torso=P_([(-40,-268,'c'),(-52,-340),(-68,-398),(-40,-428,'c'),(34,-430,'c'),(60,-392),(46,-340),(42,-270,'c')],10)
    out.append(E(torso,"green" if female else "red",m_star(19) if female else m_dots(17,.2),.8,("tratasan",)))
    out.append(flat(S([(-2,-424),(6,-446),(16,-466)],[40,30,36])))
    out+=[band([(-46,-278),(0,-270),(46,-280)],[24,28,24],"gold",.7),medal((24,-274),17,"red" if female else "green",6)]
    out+=fan([(34,-414),(4,-394),(-30,-414)],22,15,5,("gold",),.04)+[band([(-36,-428),(-10,-406),(18,-404),(38,-428)],[14,24,22,12],"gold",.7)]
    F,face=noble_head(female); head=shift(zoom([F],.98),6,-444)
    bun=P_([(-20,-556),(-72,-550),(-98,-510),(-90,-466),(-58,-452),(-24,-476)],10) if female else P_([(-20,-556),(-62,-548),(-80,-510),(-60,-468),(-30,-462)],10)
    hair=U(bun,P_([(22,-572,'c'),(-30,-578),(-50,-530),(-30,-478,'c'),(-16,-520),(-6,-550)],10))
    out+=head+[R(hair,"black",contour(bun,9,"iring",.65),bands=2,bw=4,line="#0c0605")]
    out+=[medal((-24,-490),17,"gold",6)]
    # crown leaning to the middle
    out+=fan([(-52,-544),(-24,-586),(8,-598),(32,-572)],34,19,5,("gold","red") if female else ("gold","green"),.12,8)
    cr=P_([(-46,-552,'c'),(-40,-590),(-10,-606),(22,-640,'c'),(20,-606),(36,-586),(38,-562,'c'),(0,-570)],10)
    out.append(E(cr,"gold",m_diamond(14),.75,("bubukan",)))
    out.append(band([(-54,-530),(-24,-564),(10,-576),(42,-560)],[18,24,23,13],"red",.7))
    if female:
        out+=[medal((-6,-594),13,"red",6)]+veil([(-44,-484),(-66,-416),(-56,-346),(-70,-290)],7)
    else:
        out+=[feather((-48,-548),(-122,-590),30,.22,"blue",False),feather((-56,-522),(-116,-512),24,-.2,"teal",False)]
    return out

def pengantin():
    g=shift(half(False),-132,0); b=shift(flipx(half(True)),132,0)
    out=[rod(-325)]+g+b
    out.append(ground(-236,236,22,"red"))
    # hands meet in the middle
    for s,rp in ((-1,"red"),(1,"green")):
        out.append(E(S([(s*108,-398),(s*78,-330),(s*46,-318)],[36,28,24]),rp,None,.55,("bubukan",)))
        out.append(flat(S([(s*60,-320),(s*30,-322),(s*6,-330)],[18,15,13])))
        out.append(ring((s*46,-308),(s*40,-334),10,"gold",.5))
    out.append(medal((0,-332),21,"gold",6))
    out+=veil([(0,-312),(-4,-240),(0,-180)],7.5)
    for d,rp in ((-1,"red"),(1,"green")):
        horn=S([(d*118,-604),(d*78,-658),(d*36,-662),(d*3,-636)],[30,24,19,11],n=14)
        out+=fan([(d*102,-634),(d*70,-664),(d*30,-664)][::d],20,13,4,("gold",),0.05) if False else []
        for bx,by in ((80,-658),(50,-668)): out.append(leaf_r((d*bx,by+6),(d*(bx+10),by-24),17,.2*d,"gold"))
        out.append(R(horn,"gold",along(LineString(curve([(d*114,-610),(d*78,-658),(d*36,-662),(d*9,-642)],False,12)),scale_seq(SEQ["iring"],.6),horn.buffer(-3.5)),bands=3,bw=3))
    out.append(medal((0,-634),17,"red",6))
    return zoom(out[1:],.945) and [rod(-305)]+zoom(out[1:],.945)
