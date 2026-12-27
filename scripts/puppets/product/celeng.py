"""Celeng: the celengan boar, a terracotta money box as a grand puppet. Authored facing right, mirrored to face LEFT."""
from .common import *

BODY=[(150,-396),(60,-432),(-70,-440),(-180,-412),(-262,-340),(-288,-252),(-262,-168),(-190,-120),(-80,-104),(40,-108),(140,-130),(206,-180),(232,-260),(214,-340)]
SLOT=(-70,-458)
def legs():
    out=[]
    for x,far in ((-138,True),(92,True),(-204,False),(150,False)):
        lg=blob([(x-44,-190),(x+44,-190),(x+28,-106),(x+22,-70,'c'),(x+34,-42,'c'),(x-26,-42,'c'),(x-20,-72,'c'),(x-30,-112)],10)
        ramp="red" if far else "terra"
        out.append(R(lg,ramp,contour(lg,8,"bubukan",.8),bands=4))
        hoof=Polygon([(x-30,-44),(x+38,-44),(x+44,-30),(x-34,-30)]).buffer(3)
        out.append(R(hoof,"black",[Polygon([(x+5,-25),(x+12,-42),(x+19,-25)])],bands=2,bw=3))
        out.append(ring((x-25,-74),(x+27,-74),15,"gold",.65))
    return out

def stand():
    out=[]
    top=box(-300,-32,262,-14); out.append(R(top,"gold",contour(top,7,"iring",.75),bands=2,bw=4))
    low=box(-276,-18,238,8)
    h=[Polygon([(x-10,2),(x,-10),(x+10,2)]) for x in range(-254,230,32)]+[Point(x+16,-6).buffer(3.4) for x in range(-254,214,32)]
    out.append(R(low,"red",h,bands=2,bw=4))
    return out

def tail():
    pts=[(-266,-276),(-310,-272),(-332,-300),(-316,-326),(-292,-316),(-296,-348),(-316,-376),(-344,-386)]
    t=stroke(pts,[30,26,21,18,16,16,14,11],n=12)
    out=[R(t,"terra",cut_row(pts[:4],"bubukan",.75,t),bands=3)]
    for b_,tp,w,rp in (((-336,-384),(-366,-446),28,"gold"),((-338,-382),(-404,-412),24,"red"),((-340,-378),(-396,-358),20,"green")): out.append(leaf_r(b_,tp,w,.2,rp))
    return out

def mane():
    out=[]
    ln=[(180,-400),(110,-420),(40,-440),(-20,-442)]
    for i,g in enumerate(crest(ln,-58,34,7,.2,32)):
        c=list(g.exterior.coords); base=c[0]; tip=max(c,key=lambda p:math.hypot(p[0]-base[0],p[1]-base[1]))
    pts=[(170,-396),(130,-424),(84,-436),(36,-444)]
    for i,(x,y) in enumerate(pts):
        out.append(leaf_r((x,y+18),(x-52-i*2,y-58+i*3),36,-.22,"red" if i%2 else "gold"))
    for i,(x,y) in enumerate([(-128,-434),(-176,-418),(-216,-388)]):
        out.append(leaf_r((x+10,y+20),(x-44,y-34+i*4),30,-.22,"gold" if i%2 else "red"))
    return out

def trunk():
    b=blob(BODY,14)
    h=[]
    for q,d in (("tratasan",10),("bubukan",22)): h+=contour(b,d,q,1.0)
    # rows of kawung over the whole belly, leaving room for the great flower
    c=(-76,-264); clear=Point(*c).buffer(122)
    bg=pattern(b.buffer(-30),m_kawung(29),margin=.5)
    h+=[x for x in bg if not clear.intersects(x) and x.centroid.x<92]
    regs=[R(b,"terra",h,bands=5)]
    # the great flower on the flank
    pet=unary_union([turn(leaf(c,(c[0],c[1]-122),72,0),a,c) for a in range(0,360,45)]+[Point(*c).buffer(52)])
    ph=contour(pet,7,"bubukan",.8)
    for a in range(0,360,45):
        ph+=polys(turn(move(item("drop",40,18),c[0],c[1]-86).__class__(turn(move(item("drop",40,18),c[0]+84,c[1]),0,c).exterior),a,c))
    regs.append(R(pet,"gold",ph,bands=5))
    regs.append(disc(c,48,"red",.9,8))
    for a,rp in ((22,"green"),(112,"green"),(202,"green"),(292,"green")):
        base=(c[0]+78*math.cos(math.radians(a)),c[1]+78*math.sin(math.radians(a)))
        tip=(c[0]+136*math.cos(math.radians(a)),c[1]+136*math.sin(math.radians(a)))
        regs.append(leaf_r(base,tip,32,.1,rp))
    for cx,cy,r,a0,tn in ((-232,-232,30,0,1.3),(40,-160,28,2.6,-1.3),(46,-372,26,3.4,1.3),(-214,-348,24,.6,-1.3)):
        v=curl(cx,cy,r,a0,turns=tn,w0=12,w1=5); regs.append(R(v,"gold",bands=3,bw=2.4))
    # coin slot: a raised lip on the back, with a coin half in
    lip=stroke([(-132,-440),(-70,-456),(-8,-443)],[30,52,30],n=10)
    regs.append(R(lip,"gold",[stroke([(-112,-450),(-70,-459),(-28,-452)],[11,13,11],n=8)]+cut_row([(-116,-431),(-70,-439),(-22,-433)],"bubukan",.8,lip),bands=3,bw=4))
    # collar
    col=stroke([(86,-424),(116,-346),(106,-250),(66,-132)],[34,44,44,28],n=14)
    regs.append(R(col,"green",contour(col,8,"iring",.75)+cut_row([(94,-398),(116,-336),(108,-252),(78,-158)],"wajikan",1,col,3),bands=4))
    for x,y in ((84,-416),(114,-342),(102,-236),(72,-142)): regs.append(disc((x,y),17,"gold",.9))
    # bell medallion
    regs.append(disc((126,-146),32,"red",.9,7))
    return regs

def head():
    regs=[]
    h=blob([(120,-396),(190,-420),(246,-396),(292,-348),(350,-324),(382,-308,'c'),(392,-240,'c'),(346,-226),(300,-214,'c'),(342,-196,'c'),(310,-160),(246,-150),(178,-170),(132,-220),(110,-310)],14)
    mouth=stroke([(346,-222),(300,-207),(262,-210),(238,-232),(236,-248)],[9,11,8,5,3],n=10)
    eye=blob([(214,-336,'c'),(248,-358),(280,-336,'c'),(248,-322)],8)
    pupil=ellipse(256,-346,9,11)
    brow=stroke([(198,-352),(236,-382),(280,-366),(296,-350)],[3,11,7,2],n=10)
    holes=polys(eye.difference(pupil))+[brow,mouth]
    holes+=cut_row([(130,-300),(140,-240),(186,-188),(250,-170),(304,-176)],"tratasan",.85,h,4)
    holes+=cut_row([(146,-298),(158,-246),(198,-208),(232,-196)],"bubukan",.9,h,4)
    holes+=[_c for _c in rosette((196,-268),26,6,.2)]
    holes+=slits([[(322,-312),(340,-286),(336,-250)],[(302,-318),(318,-292),(316,-262)]],5,h.buffer(-4))
    regs.append(R(h,"terra",holes,bands=5))
    nose=ellipse(385,-274,20,45,-6); regs.append(R(nose,"red",[ellipse(388,-292,6,9),ellipse(388,-258,6,9)],bands=3,bw=4))
    # curved tusk
    tk=stroke([(284,-204),(318,-202),(346,-220),(354,-252),(346,-274)],[26,22,17,10,3],n=12)
    regs.append(R(tk,"white",cut_row([(290,-204),(318,-204),(340,-218)],"bubukan",.6,tk),bands=3,bw=3))
    return regs

def ear():
    """Hinged at (0,0) near its root; points up and back."""
    g=leaf((8,16),(-62,-112),74,-.14)
    inner=leaf((-2,-6),(-48,-90),30,-.14)
    h=contour(g,8,"bubukan",.75)+polys(inner.difference(stroke([(-4,-6),(-28,-50),(-46,-86)],[6,5,2])))
    return [R(g,"terra",h,bands=4),disc((0,0),17,"gold",.9)]
EAR=(176,-386)

def celeng():
    regs=stand()[:0]+tail()+legs()+mane()+trunk()+head()+stand()
    parts={"body":flipx(regs),"ear":flipx(ear())}
    joints={"ear":(-EAR[0],EAR[1]),"slot":(-SLOT[0],SLOT[1])}
    return {"parts":parts,"joints":joints}
def pose(fig,e=0):
    p=fig["parts"]; return p["body"]+place(p["ear"],fig["joints"]["ear"],e)
