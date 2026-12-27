"""busana, pinguin, siger."""
from .lib import *

# ------------------------------------------------ busana: the outfit with nobody in it
def sleeve(pts,w,ramp,motif,cuff_ang):
    g=S(pts,w,n=14); r=E(g,ramp,motif,.82,("tratasan",)); end=pts[-1]; prev=pts[-2]
    a=math.degrees(math.atan2(end[1]-prev[1],end[0]-prev[0])); wd=w[-1]
    cuff=move(turn(ellipse(0,0,wd*.34,wd*.78),a,(0,0)),*end)
    mouth=move(turn(ellipse(0,0,wd*.17,wd*.56),a,(0,0)),end[0]+math.cos(math.radians(a))*3,end[1]+math.sin(math.radians(a))*3)
    mouth=mouth.difference(move(turn(box(-wd,-2.6,wd,2.6),a+90,(0,0)),*end)) if False else mouth
    ring_=[mouth]+[g_ for g_ in contour(cuff,4.5,"bubukan",.6,keep=1.5) if not g_.intersects(mouth.buffer(3))]
    return [r,R(cuff,"gold",ring_,bands=3,bw=2.5)]

def busana():
    out=[rod(-240)]
    # hanger hook and shoulders
    hook=S([(0,-520),(0,-566),(26,-590),(30,-622),(4,-642),(-24,-632),(-28,-606)],[14,13,13,13,12,11,7],n=12)
    out.append(R(hook,"horn",bands=3,bw=3))
    wood=S([(-176,-462),(-108,-506),(0,-534),(108,-506),(176,-462)],[18,24,30,24,18],n=12)
    out.append(R(wood,"horn",along(LineString(curve([(-160,-469),(-100,-503),(0,-526),(100,-503),(160,-469)],False,12)),scale_seq(SEQ["iring"],.7),wood.buffer(-3)),bands=3,bw=3))
    for x in (-178,178): out.append(R(curl(x+(12 if x>0 else -12),-448,19,-math.pi/2,1.2 if x>0 else -1.2,11,6,lead=[(x*.94,-470)]),"horn",bands=2,bw=2))
    out.append(medal((0,-540),21,"red",6))
    # skirt tails of the jacket, then the two fronts around an empty neckline
    for s in (1,-1):
        tail=P_([(s*66,-240,'c'),(s*108,-168),(s*168,-118),(s*190,-66,'c'),(s*120,-92),(s*74,-78),(s*48,-44,'c'),(s*22,-130),(s*8,-240,'c')],10)
        out.append(E(tail,"blue",m_parang(22),.85,("tratasan",),rot=35*s))
    sash=[( [(8,-226),(36,-150),(18,-92),(42,-24)],[22,30,24,3],"gold"),([(-6,-226),(-44,-168),(-30,-112),(-66,-52)],[20,26,22,3],"red")]
    for p,w,rp in sash: g=S(p,w); out.append(E(g,rp,None,.75,("iring",)))
    for s in (1,-1):
        front=P_([(s*44,-514,'c'),(s*140,-482,'c'),(s*110,-430),(s*88,-350),(s*70,-280),(s*90,-226,'c'),(s*1,-214,'c'),(s*1,-372,'c'),(s*30,-430),(s*40,-470)],10)
        out.append(E(front,"red",m_kawung(29),.9,("tratasan","bubukan")))
        lap=P_([(s*42,-516,'c'),(s*72,-500,'c'),(s*44,-446),(s*16,-400),(s*1,-366,'c'),(s*14,-420),(s*32,-466)],10)
        out.append(E(lap,"gold",None,.72,("bubukan",)))
        out.append(E(S([(s*46,-520),(s*30,-548),(s*44,-570)],[24,16,3]),"gold",None,.6,("bubukan",)))
    for y in (-336,-302,-268): out.append(medal((0,y),13,"gold",6))
    bl=S([(-88,-236),(0,-222),(88,-236)],[34,44,34]); out.append(E(bl,"green",None,.8,("tratasan","bubukan")))
    out.append(medal((0,-224),27,"gold",8))
    # sleeves: one lifts a cuff to a cheek that is not there, one opens outward, asking
    out+=sleeve([(-112,-482),(-176,-424),(-198,-372),(-232,-374),(-258,-430),(-270,-494)],[62,58,48,40,38,44],"violet",m_star(18),0)
    out+=sleeve([(112,-482),(188,-424),(212,-354),(182,-294),(130,-262),(96,-256)],[62,60,52,44,40,36],"violet",m_star(18),0)
    for s,ramp in ((1,"gold"),(-1,"gold")):
        out+=[leaf_r((s*120,-486),(s*186,-524),30,.2*s,"gold"),leaf_r((s*128,-476),(s*204,-482),24,.14*s,"red"),medal((s*122,-478),21,ramp,6)]
    # a price tag that never sold, and one falling blossom
    out.append(R(S([(-262,-486),(-244,-440),(-262,-396)],[6,5,5]),"gold",bands=2,bw=2))
    tag=turn(P_([(-262,-404,'c'),(-238,-386,'c'),(-240,-326,'c'),(-284,-328,'c'),(-286,-384,'c')],4),12,(-262,-398))
    out.append(R(tag,"white",[dot(-264,-388,5)]+slits([[(-276,-366),(-250,-361)],[(-277,-351),(-256,-347)]],4.4,tag.buffer(-3)),bands=3,bw=3))
    pet=rosette((246,-188),22,5); g=U(*[dot(246,-188,9)]+[q.buffer(2) for q in pet])
    out.append(R(S([(180,-290),(230,-268),(214,-230),(246,-192)],[6,5,5,6]),"horn",bands=2,bw=2))
    out.append(R(g,"pink",[dot(246,-188,4)]+[turn(move(item("drop",12,6),234,-188),a,(246,-188)) for a in range(0,360,72)],bands=3,bw=2))
    return out

# ------------------------------------------------ pinguin: lord of the cold room
def snow(c,r):
    """Openwork six-armed snowflake, all leather."""
    cx,cy=c; parts=[dot(cx,cy,r*.3)]
    for k in range(6):
        a=k*60
        arm=U(S([(0,0),(0,-r)],[r*.17,r*.09],smooth=False,n=4),S([(0,-r*.5),(r*.25,-r*.74)],[r*.13,r*.07],smooth=False),S([(0,-r*.5),(-r*.25,-r*.74)],[r*.13,r*.07],smooth=False),
              Polygon([(0,-r*1.22),(r*.1,-r),(0,-r*.84),(-r*.1,-r)]))
        parts.append(move(turn(arm,a,(0,0)),cx,cy))
    g=U(*parts)
    return R(g,"white",[dot(cx,cy,r*.08)]+[turn(move(item("diamond",r*.14,r*.085),cx,cy-r*.19),a,c) for a in range(0,360,60)],bands=3,bw=2.5,line="#1c5a7a")

def pinguin():
    out=[rod(-190)]
    out.append(ground(-140,150,20,"blue"))
    # rear crest (garuda mungkur) on the back
    for b,t,w,rp in (((-96,-330),(-224,-396),44,"gold"),((-108,-292),(-236,-308),40,"red"),((-108,-254),(-216,-226),34,"blue"),((-80,-364),(-168,-462),38,"teal")):
        out.append(feather(b,t,w,.2,rp,False))
    # tail cloth
    out.append(E(P_([(-90,-190,'c'),(-156,-130),(-212,-40,'c'),(-132,-66),(-70,-84),(-40,-140,'c')],10),"blue",m_scales(17),.85,("tratasan",),rot=50))
    def paw(x):
        g=P_([(x-20,-62),(x+14,-62),(x+28,-40),(x+84,-30),(x+102,-18,'c'),(x+72,-18),(x+92,-6,'c'),(x+50,-12),(x-4,-16),(x-30,-18)],10)
        return R(g,"gold",slits([[(x+40,-28),(x+78,-24)]],3,g.buffer(-1.5)),bands=3,bw=3)
    out+=[paw(-74),paw(30)]
    # body: black back, pale belly
    body=P_([(10,-508),(74,-478),(82,-420),(70,-372),(108,-292),(118,-190),(84,-92),(20,-50),(-56,-58),(-106,-120),(-118,-230),(-96,-330),(-62,-408),(-52,-470)],14)
    hl=[]
    for c,sc_ in ((body,1),): hl=contour(body,9,"tratasan",.8)
    back=body.intersection(P_([(-20,-420,'c'),(-52,-320),(-36,-180),(-30,-60,'c'),(-200,-60,'c'),(-200,-420,'c')],8))
    hl+=pattern(back.buffer(-14),m_scales(19),margin=1,rot=15)
    out.append(R(body,"black",hl,bands=4,bw=5,line="#0c0605"))
    belly=P_([(56,-404,'c'),(94,-300),(104,-192),(72,-104),(20,-72),(-20,-100),(-30,-200),(-14,-310),(20,-380)],14)
    out.append(E(belly,"white",None,.9,("bubukan",)))
    # waist cloth and apron
    cl=P_([(-116,-196,'c'),(0,-214),(116,-200,'c'),(98,-120),(50,-70),(14,-98),(-34,-66),(-96,-100)],12)
    out.append(E(cl,"red",m_kawung(27),.85,("tratasan",)))
    ap=P_([(16,-206,'c'),(68,-204,'c'),(78,-130),(48,-40,'c'),(20,-120)],10); out.append(E(ap,"green",m_dots(17,.22),.75,("iring",)))
    for p,w,rp in (([(70,-194),(120,-150),(122,-96),(152,-60)],[20,24,18,3],"gold"),([(-92,-190),(-130,-150),(-126,-96),(-150,-70)],[20,22,16,3],"teal")): out.append(E(S(p,w),rp,None,.7,("iring",)))
    out+=[band([(-118,-204),(0,-214),(118,-206)],[30,38,30],"gold",.8,"tratasan"),medal((48,-212),27,"red",8)]
    # collar
    out+=fan([(70,-372),(24,-340),(-40,-372)],34,20,6,("gold","red"),.06)
    out.append(band([(-54,-400),(-8,-362),(44,-360),(74,-392)],[20,38,36,18],"gold",.85,"tratasan"))
    # head with a long courtly beak
    head=P_([(-52,-430),(-62,-482),(-36,-532),(14,-552),(62,-534),(86,-498,'c'),(76,-460),(40,-424),(-10,-408)],12)
    out.append(R(head,"black",along(LineString(curve([(-42,-440),(-48,-486),(-24,-522),(20,-538),(52,-526)],False,10)),scale_seq(SEQ["bubukan"],.9),head.buffer(-4)),bands=4,bw=5,line="#0c0605"))
    face=P_([(14,-512,'c'),(56,-520),(86,-498,'c'),(74,-458),(40,-432),(10,-442),(-4,-478)],10)
    out.append(R(face,"face",eye_almond(40,-488,.85)+[S([(14,-502),(38,-512),(66,-500)],[1.4,4.6,1.4],n=8),dot(30,-458,5)],bands=3,bw=3,line="#4a1d0a"))
    up=P_([(74,-506,'c'),(128,-496),(178,-468),(224,-434,'c'),(196,-440),(150,-458),(104,-464),(70,-462,'c')],10)
    lo=P_([(68,-460,'c'),(108,-452),(148,-440),(184,-422,'c'),(132,-418),(88,-430),(58,-444,'c')],10)
    out+=[R(up,"gold",slits([[(94,-488),(140,-478),(190,-452)]],3.6,up.buffer(-3))+[dot(84,-484,3.6)],bands=4,bw=3),R(lo,"red",bands=3,bw=3)]
    # snowflake crest
    out+=fan([(-48,-496),(-22,-534),(20,-548),(58,-534)],30,19,5,("blue","gold"),.1)
    out.append(R(S([(-20,-536),(-32,-570)],[22,18]),"gold",bands=2,bw=3))
    out.append(snow((-36,-592),68))
    out.append(band([(-54,-494),(-26,-534),(20,-550),(64,-532)],[15,21,22,14],"teal",.7))
    out+=[medal((-24,-478),19,"gold",6),leaf_r((-28,-462),(-48,-420),18,.14,"red")]
    # flipper arm, pointing the courtly way
    arm=P_([(-34,-372),(6,-366),(36,-322),(70,-268),(128,-264),(188,-292),(236,-330,'c'),(214,-280),(174,-240),(108,-206),(46,-212),(-6,-268),(-38,-330)],12)
    out.append(R(arm,"black",along(LineString(curve([(-8,-350),(22,-296),(58,-240),(112,-232),(166,-258),(204,-290)],False,12)),scale_seq(SEQ["iring"],.85),arm.buffer(-5)),bands=3,bw=5,line="#0c0605"))
    out+=[ring((0,-278),(44,-312),18,"gold",.8),leaf_r((8,-284),(-26,-260),20,.2,"red"),ring((146,-246),(126,-286),14,"gold",.6),dot_(-12,-344)]
    return out
def dot_(x,y): return medal((x,y),14,"gold",5)

# ------------------------------------------------ siger: the bride's crown
def jasmine(pts,r=8,end=True):
    ln=LineString(curve(pts,False,12)); n=int(ln.length/(r*1.5))
    beads=[ln.interpolate(i/n,normalized=True) for i in range(n+1)]
    g=U(S(pts,5),*[dot(p.x,p.y,r) for p in beads]); h=[dot(p.x,p.y,r*.34) for p in beads[1:-1]]
    out=[R(g,"white",h,bands=2,bw=2.5)]
    if end:
        e=pts[-1]; out.append(leaf_r((e[0],e[1]),(e[0]+2,e[1]+40),22,0,"white"))
    return out
def bloom(x,y,r,stem,ramp="pink"):
    out=[R(S([stem,((stem[0]+x)/2+8,(stem[1]+y)/2),(x,y)],[10,7,6]),"gold",bands=2,bw=2)]
    pet=[turn(move(item("drop",r*1.05,r*.7),-r*.55,0),i*72,(0,0)) for i in range(5)]
    g=move(U(*pet+[dot(0,0,r*.4)]),x,y)
    h=[move(turn(move(item("drop",r*.44,r*.2),-r*.62,0),i*72,(0,0)),x,y) for i in range(5)]+[dot(x,y,r*.17)]
    return out+[R(g,ramp,h,bands=3,bw=max(2,r*.1))]

def siger():
    out=[rod(-150)]
    # flower-pins quivering on stems above the crown
    for x,y,r,st in ((-166,-540,25,(-80,-452)),(-124,-600,27,(-66,-486)),(-72,-632,22,(-42,-530)),(42,-622,27,(0,-540)),(96,-570,23,(36,-500))):
        out+=bloom(x,y,r,st,"pink" if x%4==0 else "white")
    # chignon
    bun=P_([(-70,-372),(-140,-366),(-190,-314),(-188,-240),(-140,-200),(-84,-216),(-56,-270)],12)
    out.append(R(bun,"black",contour(bun,10,"iring",.75)+pattern(bun.buffer(-24),m_dots(15,.22),margin=1),bands=3,bw=5,line="#0c0605"))
    # shoulders and kebaya
    sh=P_([(-206,-16,'c'),(-188,-86),(-124,-128),(-64,-152,'c'),(34,-158,'c'),(74,-118),(128,-92),(160,-16,'c')],10)
    out.append(E(sh,"green",m_star(23),.95,("tratasan","bubukan")))
    out.append(ground(-208,164,18))
    out.append(flat(S([(-30,-138),(-22,-196),(-14,-244)],[86,66,76])))
    out.append(flat(P_([(-70,-154,'c'),(34,-160,'c'),(20,-112),(-12,-66,'c'),(-48,-110)],8)))
    out+=[band([(-78,-156),(-48,-96),(-12,-60),(24,-102),(46,-160)],[16,26,30,26,16],"gold",.8),medal((-12,-62),23,"red",8)]
    out+=fan([(14,-84),(-12,-44),(-44,-82)],26,16,5,("gold",),.04)
    # face, carried on the neck
    face=P_([(-30,-432,'c'),(10,-424),(36,-398),(48,-372),(74,-346,'c'),(62,-337),(52,-336,'c'),(61,-326),(50,-320),(58,-311),(46,-303),(52,-286),(34,-264),(0,-254),(-40,-270),(-66,-320),(-62,-400)],12)
    e=S([(-6,-362),(14,-371),(34,-365),(50,-354)],[1.6,11,9,1.6],n=8)
    fh=polys(e.difference(ellipse(26,-374,7,6.5)))+[S([(-20,-386),(8,-398),(42,-382)],[1.4,5,1.4],n=8),S([(2,-348),(22,-350),(40,-346)],[1,3.4,1],n=6),
        P_([(56,-321,'c'),(44,-318),(34,-308,'c'),(44,-312),(54,-314,'c')],8),S([(62,-344),(55,-346),(52,-340)],[1.4,3,1.2],n=6),dot(0,-318,4.5)]
    head=[R(face,"face",fh,bands=3,bw=3,line="#4a1d0a")]
    hair=P_([(-6,-432,'c'),(-52,-456),(-112,-430),(-132,-364),(-112,-288),(-70,-250,'c'),(-52,-300),(-56,-366),(-32,-412)],12)
    hl=[]
    for k,off in enumerate((0,22,44)):
        hl+=along(LineString(curve([(-20-off*.6,-428+off*.3),(-62-off*.8,-420),(-82-off,-366),(-78-off*.6,-300)],False,10)),[("dash",20,3.8,6),("dot",4,4,6)],hair.buffer(-7))
    out+=head+[R(hair,"black",hl,bands=3,bw=4,line="#0c0605")]
    out.append(R(S([(-2,-436),(20,-418),(16,-406),(34,-398)],[18,13,8,3]),"black",bands=1,line="#0c0605"))
    # the siger: tiered crown
    out.append(R(S([(-124,-418),(-134,-432),(-112,-500),(-44,-542),(24,-516),(54,-452),(40,-428)],22),"gold",bands=2,bw=3))
    out+=fan([(-140,-424),(-112,-500),(-44,-542),(24,-516),(54,-452)],62,34,11,("gold","red","gold","green"),.14,0,.45)
    crown=P_([(-124,-414,'c'),(-116,-480),(-82,-500,'c'),(-76,-540),(-48,-538,'c'),(-38,-590),(-20,-632,'c'),(-4,-586),(8,-538,'c'),(34,-540),(38,-496,'c'),(52,-470),(46,-434,'c'),(-30,-452)],10)
    out.append(E(crown,"gold",m_diamond(19),.85,("tratasan",)))
    for x,y,r in ((-30,-490,24),(-80,-464,16),(14,-478,15),(-24,-550,15)): out.append(medal((x,y),r,"red",6))
    out.append(band([(-130,-398),(-82,-444),(-20,-458),(46,-434)],[30,34,32,20],"red",.8,"tratasan"))
    out+=fan([(48,-430),(40,-418),(18,-428),(-10,-436),(-44,-428)],17,11,5,("gold",),0)
    # ear ornament and jasmine falls
    out+=jasmine([(-76,-352),(-98,-290),(-92,-216),(-62,-168),(-54,-128)],8.5)
    out+=jasmine([(-108,-378),(-156,-330),(-176,-256),(-160,-180),(-178,-122)],8.5)
    out+=[medal((-70,-338),25,"gold",8),leaf_r((-70,-316),(-66,-272),22,.1,"red")]
    # the make-up brush, held like a sceptre
    out.append(flat(S([(70,-84),(146,-108),(170,-176)],[42,30,22])))
    handle=S([(176,-92),(178,-220),(180,-316)],[9,20,17]); out.append(R(handle,"red",along(LineString([(177,-120),(180,-300)]),scale_seq(SEQ["iring"],.6),handle.buffer(-3.5)),bands=3,bw=3))
    fer=P_([(166,-316,'c'),(194,-316,'c'),(198,-352,'c'),(162,-352,'c')],4); out.append(R(fer,"white",slits([[(166,-328),(194,-328)],[(165,-340),(195,-340)]],3.6,fer.buffer(-2)),bands=2,bw=2))
    tuft=P_([(163,-350,'c'),(197,-350,'c'),(216,-384),(234,-430),(228,-466),(206,-482),(180,-488),(154,-482),(132,-466),(126,-430),(144,-384)],10)
    rays=[]
    for k in range(7):
        x1=138+k*14; y1=-470+abs(k-3)*3
        rays+=slits([[(180+(k-3)*4,-364),(180+(x1-180)*.72,-412),(x1,y1)]],4,tuft.buffer(-5))
    out.append(R(tuft,"black",rays,bands=3,bw=5,line="#0c0605"))
    fist=P_([(160,-190),(186,-196),(196,-170),(188,-146),(162,-146),(152,-168)],8); out.append(flat(fist,holes=slits([[(170,-180),(194,-178)],[(168,-169),(194,-166)],[(168,-158),(190,-155)]],2.8,fist.buffer(-1.5))))
    out.append(flat(S([(186,-190),(204,-214),(196,-236)],[12,8,4])))
    out+=[ring((150,-134),(184,-126),13,"gold",.6),ring((124,-122),(134,-82),13,"red",.6)]
    return out
