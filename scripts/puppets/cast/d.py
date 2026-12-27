"""kuda, menara, burungbesi."""
from .lib import *

# ------------------------------------------------ kuda: the woven horse that leaps
def weave(shape,c=22,margin=12,rot=20):
    def make(x,y,i,j):
        if (i+j)%2: return [LineString([(k*6.8,-7.5),(k*6.8,7.5)]).buffer(2.1,3) for k in (-1,0,1)]
        return [LineString([(-7.5,k*6.8),(7.5,k*6.8)]).buffer(2.1,3) for k in (-1,0,1)]
    return fill(shape,(c,c),make,margin,0,rot)

def mane(base,ang,L,w,bend,ramp):
    a=math.radians(ang); return feather(base,(base[0]+L*math.cos(a),base[1]+L*math.sin(a)),w,bend,ramp,False)

def kuda():
    out=[rod(-245)]
    out.append(ground(-176,150,22,"green"))
    # flame tail
    for b,t,w,bd,rp in (((-170,-300),(-292,-452),60,-.3,"gold"),((-176,-290),(-306,-350),56,-.25,"red"),((-176,-270),(-292,-224),46,.2,"gold"),((-164,-250),(-264,-122),40,.25,"red"),((-168,-304),(-224,-496),36,-.24,"red")):
        out.append(feather(b,t,w,bd,rp,False))
    def leg(pts,w,hoof_ang,rp="gold"):
        g=S(pts,w,n=14); out.append(R(g,rp,contour(g,7,"bubukan",.75),bands=3,bw=3))
        x,y=pts[-1]; hf=turn(P_([(x-15,y-8,'c'),(x+15,y-8,'c'),(x+24,y+22,'c'),(x-22,y+22,'c')],6),hoof_ang,(x,y))
        out.append(R(hf,"black",slits([[(x-14,y+4),(x+16,y+4)]],3.6,hf.buffer(-2)) if hoof_ang==0 else [turn(LineString([(x-13,y+3),(x+15,y+3)]).buffer(1.9,3),hoof_ang,(x,y))],bands=2,bw=3))
    # hind legs take off from the ground, far one first
    leg([(-116,-240),(-60,-170),(-118,-96),(-98,-38)],[56,34,24,19],0,"horn")
    leg([(-146,-260),(-116,-162),(-178,-108),(-150,-40)],[76,42,28,22],0)
    # forelegs pawing the air
    leg([(84,-270),(172,-214),(158,-136),(182,-112)],[54,30,22,18],-60,"horn")
    leg([(100,-296),(202,-288),(232,-214),(268,-204)],[60,34,24,19],-70)
    # body and neck, one woven panel
    body=P_([(-184,-300),(-150,-348),(-80,-340),(-20,-322),(34,-354),(66,-430),(100,-500),(150,-528),(186,-500),(188,-430),(170,-362),(140,-280),(80,-228),(0,-222),(-70,-240),(-140,-222),(-182,-250)],12)
    # mane of flames up the neck
    for k,(bx,by,ang,L) in enumerate(((-6,-330,212,96),(18,-348,208,122),(38,-382,204,140),(54,-420,206,152),(70,-460,214,154),(90,-496,226,142),(116,-518,244,118))):
        out.append(mane((bx+14,by+4),ang,L,44,-.26,("red","gold")[k%2]))
    out.append(R(body,"white",weave(body,24,19,24)+contour(body,10,"tratasan",.95),bands=3,bw=4))
    # head, curled down and proud
    head=P_([(108,-516),(150,-552),(196,-540),(232,-482),(262,-420),(266,-380,'c'),(236,-362),(214,-376,'c'),(202,-396),(182,-426),(150,-444),(116,-464)],12)
    hh=[S([(166,-502),(184,-514),(204,-500)],[3,10,3],n=8),dot(246,-386,6),S([(236,-372),(252,-384),(264,-380)],[2,4.6,2],n=6)]
    hh=[g for g in polys(hh[0].difference(dot(188,-503,5)))]+hh[1:]+slits([[(160,-524),(186,-532),(210,-516)]],4.6,head.buffer(-3))
    out.append(R(head,"white",hh+slits([[(196,-470),(222,-430),(240,-406)],[(128,-482),(150,-470),(168,-452)]],4,head.buffer(-4),dash=14),bands=3,bw=4))
    out+=[mane((144,-540),248,66,28,.18,"red"),mane((168,-542),282,58,24,.2,"gold"),mane((124,-528),232,56,26,.15,"gold")]
    # harness: brow band, bridle, breast band, saddle cloth, tassels
    out+=[band([(146,-546),(196,-538),(224,-490)],[18,22,18],"red",.7),band([(234,-468),(210,-440),(198,-392)],[16,18,14],"red",.6),medal((192,-452),18,"gold",6),
          band([(96,-486),(128,-410),(150,-330),(128,-262)],[22,28,28,20],"red",.8),band([(148,-446),(96,-416),(46,-360),(-14,-326)],[11,11,11,11],"gold",.55)]
    sad=P_([(-112,-348,'c'),(-30,-322),(40,-340,'c'),(34,-272),(2,-204),(-36,-176,'c'),(-74,-212),(-104,-272)],10)
    out.append(E(sad,"blue",m_kawung(29),.9,("tratasan","bubukan")))
    out.append(band([(-118,-346),(-36,-316),(44,-340)],[22,28,22],"gold",.75))
    for x,y in ((-36,-168),(128,-262),(-76,-204),(6,-196)):
        out+=[medal((x,y),14,"gold",5),leaf_r((x,y+10),(x-4,y+52),20,.05,"red")]
    out+=[medal((132,-330),24,"gold",8),medal((-150,-290),27,"red",8)]
    ear=leaf((150,-542),(138,-604),30,.12); out.append(R(ear,"white",polys(leaf((148,-552),(141,-588),10,.12).intersection(ear.buffer(-4))),bands=3,bw=2.5))
    return out

# ------------------------------------------------ menara: the gate that carries current
def lattice(y0,y1,h0,h1,ramp,leg=19):
    """One braced bay, half width h0 at the bottom y0 and h1 at the top y1."""
    g=Polygon([(-h0,y0),(h0,y0),(h1,y1),(-h1,y1)])
    xs=lambda t:h0+(h1-h0)*t; ym=(y0+y1)/2; hm=xs(.5)
    struts=U(S([(-h0+4,y0),(h1-4,y1)],13,smooth=False),S([(h0-4,y0),(-h1+4,y1)],13,smooth=False))
    inner=Polygon([(-h0+leg,y0-11),(h0-leg,y0-11),(h1-leg,y1+11),(-h1+leg,y1+11)])
    holes=polys(inner.difference(struts).buffer(-1))
    legs=[]
    for s in (1,-1): legs+=along(LineString([(s*(h0-leg/2),y0-8),(s*(h1-leg/2),y1+8)]),[("dot",5,5,6)],g.buffer(-2))
    boss=dot(0,y0+(y1-y0)*h0/(h0+h1),17)
    return [R(g,ramp,holes+legs,bands=3,bw=3),R(boss,"gold",rosette((boss.centroid.x,boss.centroid.y),11,6),bands=2,bw=2)]

def roofarm(y,w,ramp,h=26):
    """Crossarm shaped like a temple eave: tips flicked up."""
    c=curve([(0,y-h-8,'c'),(w*.34,y-h*.72),(w*.7,y-h*.62),(w,y-h-20,'c'),(w*.9,y-2),(w*.55,y+6),(0,y+6,'c')],False,12)
    g=fix(Polygon(c+[(-x,yy) for x,yy in reversed(c)]))
    out=[R(g,ramp,contour(g,8,"bubukan",.8)+pattern(g.buffer(-13),m_scales(15),margin=1),bands=3,bw=3)]
    for s in (1,-1): out.append(leaf_r((s*(w-6),y-h-10),(s*(w+20),y-h-46),18,.25*s,"gold"))
    return out

def insulator(x,y,n=3):
    g=U(S([(x,y-6),(x,y+n*17+6)],8,smooth=False),*[ellipse(x,y+8+k*17,16-k*1.2,7.5) for k in range(n)])
    return R(g,"teal",[ellipse(x,y+8+k*17,7,2) for k in range(n)],bands=2,bw=2)

def garland(p,q,bulge,n=3):
    """A wire swung outward between two arm tips, hung with buds."""
    mx,my=(p[0]+q[0])/2+bulge,(p[1]+q[1])/2+16; pts=[p,((p[0]+mx)/2+bulge*.18,(p[1]+my)/2+8),(mx,my),q]
    ln=LineString(curve(pts,False,14)); out=[R(S(pts,9,n=14),"green",bands=1)]
    for k in range(1,n+1):
        a=ln.interpolate(k/(n+1),normalized=True); h=40 if k==(n+1)//2 else 30; d=1 if bulge>0 else -1
        g=leaf((a.x,a.y),(a.x+d*h*.45,a.y+h*.9),21,0); out.append(R(g,"pink",slits([[(a.x+d*h*.16,a.y+h*.32),(a.x+d*h*.33,a.y+h*.66)]],3.8,g.buffer(-3)),bands=2,bw=2))
    return out

def menara():
    out=[rod(-60)]
    out.append(ground(-176,176,22,"blue"))
    out.append(ground(-154,154,0.1) if False else R(box(-150,-44,150,-20),"red",contour(box(-150,-44,150,-20),7,"iring",.75),bands=3,bw=3))
    hw=lambda y:132+(36-132)*((-y-40)/(540-40))
    # garlanded wires first, so the arms cover their knots
    arms=((-236,200),(-366,172),(-484,142))
    for y,w in arms:
        for s in (1,-1): out.append(insulator(s*(w-16),y,3))
    for s in (1,-1):
        out+=garland((s*190,-204),(s*160,-334),s*50,3)+garland((s*162,-336),(s*132,-452),s*48,3)
        out+=garland((s*188,-206),(s*146,-34),s*50,3)
    # gate bay: two posts, carved doors, a lintel
    for s in (1,-1):
        post=Polygon([(s*hw(-42),-42),(s*(hw(-42)-38),-42),(s*(hw(-212)-32),-212),(s*hw(-212),-212)])
        out.append(E(post,"gold",None,.75,("iring",)))
    door=P_([(-80,-42,'c'),(-78,-140),(-52,-180),(0,-206,'c'),(52,-180),(78,-140),(80,-42,'c')],10)
    out.append(R(door,"red",contour(door,8,"tratasan",.75)+pattern(door.buffer(-18),m_kawung(27),margin=1)+[box(-2.8,-182,2.8,-48)],bands=4,bw=4))
    out+=lattice(-236,-366,hw(-236),hw(-366),"teal")+lattice(-366,-484,hw(-366),hw(-484),"teal")+lattice(-484,-562,hw(-484),hw(-562),"teal",15)
    out+=roofarm(-214,200,"red",30)+roofarm(-344,172,"green",28)+roofarm(-462,142,"red",26)+roofarm(-556,86,"gold",24)
    for y,w in arms:
        for s in (1,-1): out.append(medal((s*(w-16),y-10),12,"gold",5))
    fin=P_([(0,-652,'c'),(10,-624),(28,-608),(16,-592),(24,-578,'c'),(-24,-578,'c'),(-16,-592),(-28,-608),(-10,-624)],8)
    out.append(R(fin,"gold",[dot(0,-600,7),dot(0,-622,3.8)],bands=3,bw=3))
    # the spark at the top
    for s in (1,-1): out.append(R(S([(s*14,-606),(s*46,-636),(s*40,-614),(s*74,-640)],[9,7,6,3],smooth=False),"gold",bands=2,bw=2))
    out.append(medal((0,-214),22,"gold",8))
    return out

# ------------------------------------------------ burungbesi: the inspector with four rotors
def rotor(cx,cy,span,ramp,tilt=0):
    out=[]
    for s in (1,-1):
        out.append(feather((cx+s*10,cy),(cx+s*span,cy-4+s*tilt),32,-.09*s,ramp))
    hub=P_([(cx-17,cy-8),(cx,cy-22),(cx+17,cy-8),(cx+13,cy+28,'c'),(cx-13,cy+28,'c')],8)
    out.append(R(hub,"horn",[dot(cx,cy-4,5.5)]+slits([[(cx-9,cy+10),(cx+9,cy+10)],[(cx-9,cy+19),(cx+9,cy+19)]],3.6,hub.buffer(-2)),bands=3,bw=3))
    return out

def burungbesi():
    out=[rod(-190)]
    # booms out to the four rotors
    def boom(pts,w):
        g=S(pts,w,n=14); out.append(R(g,"horn",along(LineString(curve(pts,False,14)),[("dot",6.5,6.5,9)],g.buffer(-3.5)),bands=3,bw=3))
    boom([(-50,-336),(-136,-448),(-174,-532)],[34,24,18]); boom([(40,-348),(128,-470),(166,-548)],[34,24,18])
    boom([(-70,-280),(-164,-270),(-206,-346)],[32,22,16]); boom([(70,-286),(180,-272),(222,-340)],[32,22,16])
    out+=rotor(-174,-556,132,"blue",10)+rotor(166,-572,132,"blue",-10)+rotor(-206,-370,112,"teal",-8)+rotor(222,-364,112,"teal",8)
    # tail fan
    for k,(tx,ty,rp) in enumerate(((-190,-104,"teal"),(-148,-62,"gold"),(-96,-40,"red"),(-44,-48,"gold"))):
        out.append(feather((-40+k*4,-236),(tx,ty),48,.04,rp))
    # talons clutching a power line with its insulator
    line=S([(-190,-34),(0,-52),(196,-34)],[12,14,12]); out.append(R(line,"horn",bands=2,bw=3))
    for x in (-112,128):
        out.append(insulator(x,-44,2))
    out.append(R(S([(0,-52),(0,-8)],[34,26],smooth=False),"horn",bands=2,bw=3))
    for x in (-26,42):
        out.append(R(S([(x*.6,-214),(x+14,-142),(x,-70)],[36,24,17]),"gold",contour(S([(x*.6,-214),(x+14,-142),(x,-70)],[36,24,17]),6,"bubukan",.6),bands=3,bw=3))
        for dx,dy in ((30,4),(-28,4),(12,12)):
            out.append(R(S([(x,-74),(x+dx*.8,-72),(x+dx,-44+dy)],[14,11,2.5],n=8),"gold",bands=2,bw=2))
    # body plated like armour
    body=P_([(-92,-330),(-30,-382),(50,-384),(100,-340),(98,-276),(52,-220),(-10,-192),(-70,-214),(-104,-268)],14)
    out.append(R(body,"violet",contour(body,9,"tratasan",.85)+pattern(body.buffer(-20),m_scales(22),margin=1),bands=4,bw=5))
    wing=P_([(-78,-326,'c'),(20,-322),(60,-300),(20,-268),(-50,-248),(-124,-214,'c'),(-96,-270)],10)
    out.append(E(wing,"gold",None,.8,("tratasan","bubukan")))
    out+=[medal((x,y),13,"horn",6) for x,y in ((-54,-302),(-8,-300),(34,-298))]
    for b,t in (((20,-280),(-110,-224)),((-6,-272),(-96,-206))): out.append(feather(b,t,22,.1,"red",False))
    # neck of riveted rings
    for x,y,r in ((44,-384,44),(56,-412,40),(70,-438,37)):
        g=ellipse(x,y,r,21,-30); out.append(R(g,"horn",contour(g,7,"bubukan",.7),bands=2,bw=3))
    # head: hooked steel beak and one great lens
    beak=P_([(128,-520,'c'),(182,-512),(224,-478),(226,-420,'c'),(204,-448),(176,-458),(128,-448,'c')],10)
    low=P_([(128,-440,'c'),(172,-436),(196,-420,'c'),(164,-404),(122,-412,'c')],8)
    out+=[R(low,"gold",slits([[(136,-428),(176,-422)]],3.6,low.buffer(-3)),bands=3,bw=3),R(beak,"gold",[dot(148,-498,5)]+slits([[(150,-480),(188,-480),(212,-458)]],4,beak.buffer(-3)),bands=4,bw=4)]
    head=dot(86,-486,64); out.append(R(head,"violet",contour(head,8,"iring",.8),bands=4,bw=5))
    for b,t,w,rp in (((48,-532),(-28,-566),32,"red"),((34,-508),(-52,-506),28,"gold"),((70,-546),(34,-604),28,"gold")): out.append(feather(b,t,w,-.16,rp,False))
    c=(96,-486)
    lens=dot(*c,46); out.append(R(lens,"gold",[turn(move(item("dash",11,5),c[0]+38,c[1]),a,c) for a in range(0,360,20)],bands=3,bw=3))
    iris=dot(*c,29); ring_=dot(*c,21).difference(dot(*c,12)).difference(box(c[0]-30,c[1]-2.6,c[0],c[1]+2.6))
    out.append(R(iris,"blue",polys(ring_)+[dot(c[0]+4,c[1]-4,4)],bands=3,bw=3))
    ant=S([(92,-548),(108,-590),(140,-606)],[8,7,6]); out+=[R(ant,"horn",bands=1),medal((144,-608),13,"red",5)]
    return out
