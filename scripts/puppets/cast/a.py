"""beo, kuli, kepala."""
from .lib import *

# ------------------------------------------------ beo: the mynah that takes dictation
def quote(x,y,r,ang=0):
    """One carved comma of a quotation mark."""
    g=U(dot(0,0,r),S([(r*.55,0),(r*.5,r*1.05),(-r*.5,r*1.9)],[r*.9,r*.6,r*.1],n=8))
    return move(turn(g,ang,(0,0)),x,y)
def quotes(x,y,r,ang=0):
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang))
    return [quote(x-c*r*1.25,y-s*r*1.25,r,ang),quote(x+c*r*1.25,y+s*r*1.25,r,ang)]

def beo():
    out=[rod(-190)]
    # perch: carved post, crossbar with curled ends
    post=P_([(-16,-196,'c'),(16,-196,'c'),(11,-150),(22,-108),(10,-62),(34,-16,'c'),(-34,-16,'c'),(-10,-62),(-22,-108),(-11,-150)],8)
    out+=[E(post,"red",m_diamond(13),.62,("bubukan",)),ground(-92,92,22,"gold"),medal((0,-108),24,"gold",6)]
    for s in (1,-1):
        out.append(R(curl(s*142,-176,30,-math.pi/2,1.15*s,13,6,lead=[(s*20,-196),(s*90,-204),(s*128,-214)]),"gold",bands=3,bw=3))
    bar=S([(-124,-204),(0,-198),(124,-204)],[18,22,18]); out.append(R(bar,"gold",along(LineString([(-112,-201),(112,-201)]),scale_seq(SEQ["iring"],.75),bar.buffer(-3)),bands=3,bw=3))
    # tail sweeping down behind the perch
    for tip,w,rp,bd in (((-262,-78),52,"blue",.1),((-274,-152),46,"teal",.14),((-224,-34),44,"green",.04)):
        out.append(feather((-92,-270),tip,w,bd,rp))
    # legs
    for x in (-42,22):
        out.append(R(S([(x,-262),(x+6,-210)],[16,11]),"gold",bands=3,bw=2))
        for dx,dy in ((24,12),(10,18),(-20,10)): out.append(R(S([(x+6,-214),(x+6+dx*.6,-212),(x+6+dx,-204+dy*.5)],[11,8,2.5],n=8),"gold",bands=2,bw=2))
    # body
    body=P_([(2,-452),(52,-430),(78,-382),(70,-318),(30,-264),(-30,-246),(-92,-252,'c'),(-112,-286),(-84,-352),(-48,-420)],12)
    out.append(E(body,"violet",m_scales(19),.95,("tratasan",),rot=-25))
    wing=P_([(20,-374,'c'),(-30,-392),(-90,-356),(-150,-282),(-196,-228,'c'),(-118,-248),(-60,-268),(-4,-296),(26,-338)],12)
    out.append(E(wing,"blue",None,.95,("tratasan","bubukan")))
    for b,t,w in (((-6,-352),(-140,-258),30),((6,-326),(-96,-262),28),((-30,-368),(-132,-300),24)): out.append(feather(b,t,w,.1,"teal",False))
    # head
    head=P_([(-52,-448),(-38,-502),(6,-528),(56,-520),(86,-488),(90,-448),(62,-418),(14,-412),(-30,-420)],12)
    wat=P_([(62,-462,'c'),(36,-456),(10,-462),(-18,-452,'c'),(8,-438),(38,-436)],10)
    for b,t,w,rp in (((-16,-508),(-86,-556),30,"red"),((6,-520),(-44,-590),32,"gold"),((30,-522),(8,-590),26,"red")): out.append(feather(b,t,w,-.22,rp,False))
    eye=polys(dot(40,-484,17).difference(dot(43,-484,8.5)).difference(box(20,-487,38,-481)))+[dot(40+27*math.cos(a),-484+27*math.sin(a),2.9) for a in np.linspace(0,TAU,17)[:-1]]
    out.append(R(head,"violet",eye+along(LineString(curve([(-36,-446),(-24,-494),(12,-514),(56,-506)],False,10)),scale_seq(SEQ["iring"],.7),head.buffer(-4)),bands=4,bw=5))
    out.append(R(wat,"gold",slits([[(48,-454),(24,-447),(0,-451)]],3.6,wat.buffer(-3)),bands=3,bw=3))
    # beak, wide open
    up=P_([(72,-512,'c'),(114,-530),(158,-520),(190,-482,'c'),(148,-496),(104,-482),(80,-468,'c')],10)
    lo=P_([(74,-448,'c'),(104,-440),(138,-420),(156,-396,'c'),(112,-396),(84,-410),(66,-428,'c')],10)
    out+=[R(up,"gold",[dot(98,-505,4)]+slits([[(110,-506),(142,-505),(168,-496)]],3.4,up.buffer(-3)),bands=4,bw=4),R(lo,"gold",slits([[(88,-430),(114,-414),(136,-406)]],3.4,lo.buffer(-3)),bands=4,bw=4)]
    out.append(R(S([(80,-452),(108,-446),(136,-448)],[11,8,3]),"red",bands=2,bw=2))
    # the ribbon of speech
    path=[(128,-446),(182,-434),(234,-392),(240,-322),(188,-278),(150,-220),(184,-160),(254,-150),(292,-186)]
    rb=S(path,[8,44,78,86,70,66,72,52,14],n=16)
    ln=LineString(curve(path,False,16)); h=[]
    for t,r,a in ((.3,11,-20),(.475,12.5,-75),(.66,11,-35),(.83,10.5,35)):
        p=ln.interpolate(t,normalized=True); h+=quotes(p.x,p.y-r*.45,r,a*.35)
    h=[g for g in h if rb.buffer(-4).contains(g)]+[g for g in contour(rb,7,"bubukan",.72) if all(g.distance(q)>6 for q in h)]
    out.append(R(rb,"white",h,bands=4,bw=6))
    out.append(R(curl(272,-214,24,1.2,-1.3,14,6,lead=[(288,-182),(296,-196)]),"white",bands=2,bw=3))
    # two big marks flying off
    for q in quotes(218,-520,23,14): out.append(R(q,"red",[dot(q.centroid.x,q.centroid.y-6,6)],bands=4,bw=4))
    out.append(R(S([(150,-440),(196,-468),(206,-500)],[7,8,7]),"gold",bands=2,bw=2))
    out.append(R(S([(206,-500),(228,-516),(248,-508)],[6,6,6]),"gold",bands=2,bw=2))
    return out

# ------------------------------------------------ kuli: the porter with the whole backlog
def card(cx,cy,w,h,ang,ramp,kind):
    g=turn(box(cx-w/2,cy-h/2,cx+w/2,cy+h/2).buffer(5,6),ang,(cx,cy)); hs=[]
    def L(x0,y0,x1,y1,wd=4.5): return turn(LineString([(cx+x0,cy+y0),(cx+x1,cy+y1)]).buffer(wd/2,4),ang,(cx,cy))
    def B(x0,y0,x1,y1): return turn(box(cx+x0,cy+y0,cx+x1,cy+y1),ang,(cx,cy))
    if kind==0:   # board with three columns
        cw=(w-22)/3
        for k,n in enumerate((3,2,1)):
            x=-w/2+7+k*(cw+4)
            for j in range(n):
                y=-h/2+8+j*(h-14)/3; hs.append(B(x,y,x+cw,y+(h-14)/3-5))
    elif kind==1: # ticket: checkbox and two lines
        hs+=[turn(dot(cx-w/2+16,cy,7.5),ang,(cx,cy)),L(-w/2+32,-h*.17,w/2-12,-h*.17),L(-w/2+32,h*.18,w/2-38,h*.18)]
    else:         # document
        hs+=along(LineString(turn(box(cx-w/2+8,cy-h/2+8,cx+w/2-8,cy+h/2-8),ang,(cx,cy)).exterior.coords),scale_seq(SEQ["iring"],.75),g)+[L(-w/2+22,0,w/2-22,0,5)]
    return R(g,ramp,hs,bands=3,bw=3.5)

def kuli():
    out=[rod(-215)]
    # the load
    out.append(E(P_([(-196,-190,'c'),(-30,-236,'c'),(-20,-214),(-60,-180),(-180,-160,'c')],8),"red",None,.8,("iring",)))
    stack=[(-122,-216,184,50,-7,"teal",1),(-140,-266,150,46,3,"white",2),(-116,-318,196,52,-4,"red",0),(-136,-367,160,40,5,"gold",1),(-114,-412,178,46,-6,"blue",2),
           (-134,-465,140,54,4,"green",0),(-108,-512,160,36,-8,"white",1),(-126,-554,116,42,6,"pink",2),(-100,-594,128,34,-10,"teal",1)]
    for c in stack: out.append(card(*c))
    out.append(card(-44,-624,70,36,16,"white",2))
    # rope
    for pts in ([(-200,-226),(-118,-330),(-48,-456),(-92,-612)],[(-40,-236),(-140,-330),(-204,-452),(-122,-612)]):
        out.append(rib(pts,13,"horn",.55))
    out+=[medal((-124,-350),17,"gold",6),R(curl(-148,-622,24,0,-1.2,12,6,lead=[(-108,-608),(-124,-640)]),"horn",bands=2,bw=3),leaf_r((-108,-606),(-160,-578),20,.2,"horn")]
    # rear leg, stepping
    def leg(pts,foot_x,fl=1):
        out.append(flat(S(pts,[44,34,24])))
        out.extend(foot(foot_x,-14,s=.92)); 
    leg([(-44,-150),(-92,-96),(-106,-58),(-118,-34)],-116)
    leg([(34,-150),(92,-118),(82,-66),(84,-34)],82)
    out.append(ground(-150,180,18))
    for x in (-118,84): out.append(ring((x-17,-44),(x+17,-44),11,"gold",.55))
    # shorts
    sh=P_([(-64,-206,'c'),(34,-212,'c'),(66,-170),(112,-138),(86,-92,'c'),(46,-112),(8,-130),(-30,-104),(-74,-82,'c'),(-112,-118),(-86,-164)],10)
    out.append(E(sh,"violet",m_kawung(25),.85,("tratasan",)))
    # torso bent under the load
    t=P_([(-60,-196,'c'),(-66,-258),(-40,-320),(14,-352),(54,-336),(58,-290),(40,-240),(36,-200,'c')],12)
    out.append(flat(t,holes=[dot(4,-240,3.5)]+slits([[(36,-300),(18,-286),(-2,-292)]],3,t)))
    out+=[band([(-56,-204),(-10,-196),(40,-208)],[30,32,28],"gold",.7),band([(-48,-330),(-8,-290),(36,-262),(46,-214)],[20,20,18,14],"horn",.55)]
    ap=P_([(6,-196,'c'),(46,-200,'c'),(58,-150),(36,-92,'c'),(14,-140)],8); out.append(E(ap,"red",None,.7,("iring",)))
    # big cheerful head, chin up
    neck=flat(S([(20,-330),(52,-352),(68,-368)],[52,40,40])); out.append(neck)
    face=P_([(58,-440,'c'),(96,-432),(118,-414,'c'),(140,-418),(162,-404),(166,-384),(150,-372),(122,-376,'c'),(128,-362),(146,-356,'c'),(134,-336),(108,-322),(76,-326),(50,-348),(40,-394)],12)
    h=[S([(84,-398),(98,-412),(116,-404)],[3,8,3],n=8),dot(101,-398,4.6),S([(78,-420),(98,-430),(122,-420)],[1.5,5.5,1.5],n=8)]
    h+=[P_([(88,-368,'c'),(108,-358),(136,-360,'c'),(124,-343),(104,-343)],8),S([(140,-386),(150,-386),(152,-394)],[1.5,3.5,1.5],n=6)]
    out.append(R(face,"face",h,bands=3,bw=3,line="#4a1d0a"))
    out.append(R(P_([(108,-360),(114,-362),(118,-348),(110,-350)],6),"white",bands=1))
    cloth=P_([(120,-428,'c'),(98,-462),(58,-476),(20,-456),(12,-420),(28,-372,'c'),(52,-386),(60,-430),(86,-430)],12)
    out.append(E(cloth,"blue",None,.8,("iring",)))
    out+=[feather((28,-452),(-12,-498),26,.25,"blue",False),feather((24,-430),(-32,-442),24,-.2,"red",False),medal((50,-392),17,"gold",6),R(dot(48,-364,9),"gold",[dot(48,-364,3.5)],bands=2,bw=2)]
    # arm holding the rope
    out.append(flat(S([(14,-318),(72,-268),(96,-232)],[40,30,24]),holes=[dot(16,-316,4)]))
    out.append(flat(S([(94,-234),(64,-262),(30,-300)],[25,21,17]),holes=[dot(92,-236,3.6)]))
    fist=P_([(20,-322),(42,-312),(40,-288),(18,-282),(6,-300)],8); out.append(flat(fist,holes=slits([[(14,-306),(30,-300)],[(16,-295),(30,-290)]],2.6,fist.buffer(-1.5))))
    out+=[ring((34,-276),(54,-294),11,"gold",.55),ring((66,-252),(88,-274),13,"red",.6)]
    return out

# ------------------------------------------------ kepala: thoughts out, ruled lines down
def star(x,y,r,rot=0,n=6):
    pts=[(x+(r if k%2==0 else r*.45)*math.cos(TAU*k/(2*n)+rot),y+(r if k%2==0 else r*.45)*math.sin(TAU*k/(2*n)+rot)) for k in range(2*n)]
    return Polygon(pts)
def kepala():
    out=[rod(-120)]
    # fountain of thoughts: one stem arching over, curls on the left
    arch=[(-40,-330),(-96,-420),(-104,-506),(-50,-560),(40,-582),(130,-566),(184,-528)]
    out.append(rib(arch,[30,26,22,22,24,30,40],"gold",.7))
    def cu(cx,cy,r,a0,t,lead,w,rp): out.append(R(curl(cx,cy,r,a0,t,w,6,lead=lead),rp,bands=3,bw=max(2,w*.14)))
    cu(-170,-420,42,0,1.3,[(-70,-372),(-96,-396),(-122,-412)],20,"red")
    cu(-190,-526,36,math.pi/2,1.3,[(-104,-478),(-142,-470),(-176,-488)],18,"teal")
    cu(-112,-590,32,.6,-1.35,[(-90,-540),(-88,-570)],16,"pink")
    cu(-20,-516,28,-1.4,1.25,[(-44,-562),(-40,-540)],15,"blue")
    cu(-58,-436,24,-.4,1.2,[(-98,-462),(-78,-470)],13,"green")
    for x,y,r,rp,a in ((-222,-474,27,"gold",0),(-40,-618,26,"gold",.3),(-176,-362,21,"white",.5),(40,-624,19,"red",.1)):
        out.append(R(star(x,y,r,a),rp,[dot(x,y,r*.22)],bands=3,bw=2.5))
    for a,b in (((-210,-468),(-176,-488)),((-40,-600),(-44,-566)),((-170,-368),(-134,-390)),((38,-610),(30,-584))): out.append(rib([a,b],9,"gold",.4))
    for base,tip,w,rp in (((-112,-500),(-164,-592),30,"white"),((-92,-396),(-166,-328),30,"blue"),((-4,-580),(36,-520),22,"white"),((-124,-428),(-236,-384),24,"green")):
        out.append(feather(base,tip,w,.18,rp,False))
    # the tidy page coming down in front
    page=P_([(150,-558,'c'),(196,-548),(250,-520),(266,-470,'c'),(266,-190,'c'),(150,-190,'c'),(150,-470),(140,-520)],8)
    lines=[]
    for k,y in enumerate(range(-488,-214,30)):
        x1=(246,238,250,214,246,246,232,250,198)[k%9]
        lines+=[dot(166,y,5),LineString([(182,y),(x1,y)]).buffer(4.2,4)]
    out.append(R(page,"white",lines+along(LineString([(156,-530),(196,-532),(252,-506)]),scale_seq(SEQ["bubukan"],.8),page.buffer(-4)),bands=3,bw=4))
    roll=S([(140,-182),(276,-182)],[30,30],smooth=False); out.append(R(roll,"gold",contour(roll,9,"bubukan",.8),bands=4,bw=4))
    for x in (134,282): out.append(medal((x,-182),19,"red",6))
    # shoulders
    sh=P_([(-176,-16,'c'),(-166,-76),(-104,-108),(-52,-124,'c'),(30,-128,'c'),(70,-104),(122,-88),(138,-16,'c')],10)
    out.append(E(sh,"green",m_star(23),.95,("tratasan","bubukan")))
    out.append(ground(-180,142,18))
    out.append(flat(S([(-22,-102),(-8,-150),(0,-190)],[88,72,82])))
    out+=[band([(-72,-122),(-20,-92),(48,-122)],[20,30,20],"gold",.75)]+fan([(-66,-106),(-18,-82),(40,-108)][::-1],28,15,5,("gold","red"))+[medal((-18,-82),18,"red",6)]
    # face
    face=P_([(-86,-330,'c'),(76,-330,'c'),(84,-294),(106,-264),(138,-238,'c'),(112,-226),(100,-222,'c'),(108,-210),(92,-202,'c'),(78,-190,'c'),(96,-180),(86,-164),(66,-148),(30,-148),(-10,-168),(-70,-190),(-100,-250)],12)
    h=eye_almond(52,-268,1.3)+[S([(16,-292),(48,-304),(86,-286)],[1.5,6,1.5],n=8),S([(120,-233),(106,-236),(102,-228)],[1.6,3.6,1.4],n=6),
       P_([(106,-206,'c'),(86,-196),(68,-192,'c'),(84,-184),(102,-190,'c')],8),S([(64,-192),(58,-200),(64,-204)],[1.4,3,1],n=6)]
    out.append(R(face,"face",h,bands=3,bw=3.5,line="#4a1d0a"))
    hair=P_([(-86,-330,'c'),(-8,-330,'c'),(-16,-300),(-30,-270),(-26,-232),(-44,-196),(-76,-180),(-112,-206),(-128,-262),(-116,-310)],12)
    hl=[]
    for off in (0,19,38):
        hl+=along(LineString(curve([(-34-off*.2,-314+off*.2),(-58-off,-294),(-60-off*1.3,-248),(-52-off*.8,-206)],False,10)),[("dash",20,3.8,6),("dot",4,4,6)],hair.buffer(-7))
    out.append(R(hair,"black",hl,bands=3,bw=4,line="#0c0605"))
    out+=[medal((-28,-236),24,"gold",8),leaf_r((-28,-214),(-34,-174),18,.1,"red")]
    # the open rim and the lid thrown back on its hinge
    rim=S([(-96,-328),(0,-336),(84,-328)],[22,24,20]); out.append(R(rim,"gold",along(LineString(curve([(-90,-328),(0,-336),(78,-328)],False,10)),scale_seq(SEQ["iring"],.75),rim.buffer(-3)),bands=3,bw=3))
    lid=P_([(-88,-336,'c'),(-82,-396),(-40,-436),(20,-444),(66,-416),(84,-336,'c')],12)
    lidr=E(lid,"black",m_scales(17),.85,("tratasan",),line="#0c0605")
    edge=band([(-92,-336),(0,-334),(88,-336)],[17,20,17],"gold",.7)
    out+=spin([lidr,edge]+fan([(-56,-418),(-10,-442),(46,-430)],24,14,3,("gold","red")),-62,(-92,-336))
    out.append(medal((-94,-332),13,"red",5))
    return out
