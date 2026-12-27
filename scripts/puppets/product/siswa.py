"""Siswa: a Deaf student on a low stool, reading and signing. Authored facing right, mirrored to face LEFT."""
from .common import *

FACE=[(2,-136,'c'),(36,-128),(68,-108),(92,-90),(128,-70,'c'),(112,-62),(99,-59,'c'),(108,-51),(100,-45),(105,-38,'c'),(94,-30),(94,-18),(80,-6),(50,0),(12,-6),(-14,-28),(-26,-68),(-22,-114)]
def head():
    face=blob(FACE,12)
    eye=stroke([(36,-88),(54,-101),(72,-95),(90,-82)],[1.4,12,9,1.2],n=8)
    pupil=ellipse(64,-92,5.4,5.4)
    brow=stroke([(26,-108),(52,-122),(80,-113),(92,-100)],[1.2,5,3.4,1.2],n=8)
    smile=stroke([(108,-43),(94,-35),(78,-34),(68,-40),(64,-47)],[1.4,4.4,4.6,3,1.2],n=8)
    nose=stroke([(104,-70),(96,-66),(95,-61)],[1.2,3.2,1.2],n=6)
    cheek=cut_row([(40,-52),(47,-44),(58,-42)],"bubukan",.6,face)
    F=R(face,"face",polys(eye.difference(pupil))+[brow,smile,nose]+cheek,bands=3,bw=3,line="#4a1d0a")
    # short hair: a neat cap with a quiff that curls up over the brow
    hair=blob([(34,-130,'c'),(62,-142),(78,-168),(62,-190,'c'),(42,-172),(6,-174),(-38,-164),(-72,-132),(-82,-86),(-68,-42),(-42,-14,'c'),(-24,-40),(-20,-70),(-4,-92),(-10,-112),(8,-124)],12)
    hl=[]
    for ln in ([(52,-146),(26,-162),(-10,-162),(-44,-146),(-66,-114),(-70,-78),(-60,-46)],[(30,-142),(0,-148),(-34,-132),(-50,-104),(-52,-70),(-46,-46)],[(10,-136),(-18,-130),(-32,-106),(-34,-84)]):
        hl+=cut_row(ln,"iring",.72,hair,3)
    hl+=slits([[(52,-152),(68,-166),(66,-178)]],3.6,hair.buffer(-3))
    out=[R(hair,"black",hl,bands=3,bw=4,line="#0c0605"),F]
    band=stroke([(46,-134),(10,-146),(-36,-138),(-68,-110),(-72,-84)],[11,20,22,18,8],n=12)
    out.append(R(band,"red",cut_row([(42,-135),(10,-146),(-35,-137),(-66,-110),(-71,-88)],"wajikan",.62,band,2),bands=3,bw=3))
    # tails of the headcloth
    for p,w,rp in (([(-68,-104),(-116,-98),(-148,-66),(-154,-30)],[14,30,24,2],"red"),([(-68,-108),(-114,-134),(-152,-134),(-178,-116)],[14,26,20,2],"gold")):
        g=stroke(p,w,n=12); out.append(R(g,rp,cut_row(p[:-1]+[((p[-2][0]+p[-1][0])/2,(p[-2][1]+p[-1][1])/2)],"bubukan",.8,g),bands=4))
    out.append(disc((-68,-106),15,"gold",.9))
    out.append(disc((-8,-56),13,"gold",.9))
    return out

NECK=(8,-468)
SHF=(20,-398); SHR=(-34,-396)
def body():
    regs=[]
    # satchel strap and bag behind the hip
    # low stool (dingklik)
    for x0,x1 in ((-118,-138),(14,34)):
        leg=stroke([(x0,-104),(x1,-10)],[24,30],smooth=False); regs.append(ornate(leg,"gold",None,.7,("bubukan",)))
    seat=stroke([(-148,-112),(48,-112)],[32,32],smooth=False); regs.append(R(seat,"red",contour(seat,9,"iring",.8),bands=3,bw=4))
    apr=Polygon([(-112,-97),(12,-97),(-4,-80),(-30,-68),(-50,-84),(-70,-68),(-96,-80)]); regs.append(R(apr,"gold",contour(apr,6,"bubukan",.7),bands=3,bw=3))
    strip=box(-190,-6,300,16)
    # far leg
    far=stroke([(-50,-160),(60,-216),(150,-248),(176,-236)],[80,78,58,46],n=10)
    shin=stroke([(166,-236),(146,-140),(118,-40)],[46,36,24],n=10)
    regs+=[flat(shin)]+foot(116,-4,"prada",.82)+[ornate(far,"violet" if False else "blue",m_diamond(19),.8,("tratasan",))]
    # hips and sarong
    hip=blob([(-86,-214,'c'),(10,-232),(96,-214),(130,-180),(70,-132),(-20,-120),(-84,-132),(-112,-168)],12)
    regs.append(ornate(hip,"green",m_kawung(27),.85,("tratasan",)))
    # near leg: knee drawn up, shin down to the stool's front
    sh2=stroke([(234,-226),(236,-130),(214,-40)],[52,40,24],n=10); regs.append(flat(sh2)); regs+=foot(212,-4,"prada",.9)
    th=stroke([(-46,-170),(70,-176),(160,-210),(234,-246)],[92,84,70,60],n=10)
    regs.append(ornate(th,"green",m_kawung(27),.85,("tratasan","bubukan")))
    regs+=[ring((204,-224),(250,-204),15,"gold"),ring((198,-58),(232,-52),13,"red",.6)]
    fold=stroke([(-20,-160),(30,-132),(66,-96),(70,-50),(96,-22)],[34,48,38,26,3],n=12); regs.append(ornate(fold,"gold",None,.8,("iring","bubukan")))
    regs.append(R(strip,"red",contour(strip,8,"iring",.8),bands=2,bw=4))
    # torso, leaning in attentively
    regs.append(flat(stroke([(0,-400),(6,-450),(14,-490)],[60,38,42],n=8)))
    t=blob([(-12,-434,'c'),(20,-430),(52,-404),(62,-356),(48,-300),(30,-250),(46,-190,'c'),(-20,-170),(-84,-186,'c'),(-66,-250),(-76,-320),(-72,-380),(-48,-420)],12)
    h=[]
    for q,d in (("tratasan",8),("bubukan",17)): h+=contour(t,d,q,.8)
    h+=pattern(t.buffer(-22),m_star(21),margin=.5)
    regs.append(R(t,"violet",h,bands=5))
    col=stroke([(-30,-430),(4,-398),(44,-414)],[16,24,14],n=10); regs.append(R(col,"gold",cut_row([(-27,-428),(4,-398),(40,-412)],"wajikan",.6,col,1.5),bands=3,bw=3))
    belt=stroke([(-78,-208),(-20,-198),(42,-214)],[26,32,24],n=10); regs.append(ornate(belt,"gold",None,.7,("tratasan",)))
    # rear arm: holds an open lontar book out above the knee
    ua=stroke([(-30,-392),(-48,-330),(-30,-268)],[46,36,30],n=10); regs.append(ornate(ua,"violet",m_dots(12),.6,("bubukan",),margin=10))
    fa=stroke([(-30,-268),(60,-270),(168,-296)],[32,25,18],n=10); regs.append(flat(fa,holes=[Point(-30,-268).buffer(4)]))
    regs+=[ring((140,-304),(146,-278),12,"gold",.6)]
    for p in ([(196,-308),(172,-344),(132,-376),(128,-388)],[(196,-308),(232,-350),(280,-366),(290,-376)]):
        pass
    L=blob([(206,-300,'c'),(170,-322),(120,-330,'c'),(106,-412,'c'),(160,-408),(204,-378,'c')],8)
    Rg=blob([(206,-300,'c'),(236,-330),(290,-346,'c'),(286,-430,'c'),(240,-416),(206,-380,'c')],8)
    for pg,d in ((L,1),(Rg,-1)):
        h=contour(pg,7,"bubukan",.6)
        for i in range(4):
            if d>0: h+=slits([[(120,-390+i*16),(158,-386+i*16),(192,-364+i*16)]],3.6,pg.buffer(-13),dash=17)
            else: h+=slits([[(220,-362+i*16),(248,-388+i*16),(276,-398+i*16)]],3.6,pg.buffer(-13),dash=17)
        regs.append(R(pg,"white",h,bands=3,bw=4))
    cov=stroke([(104,-326),(172,-316),(206,-296),(240,-322),(292,-340)],[10,12,14,12,10],n=8,smooth=False); regs.append(R(cov,"red",bands=2,bw=3))
    regs+=shift(spin(slim_hand("grip"),-112,(0,0)),166,-295)
    # satchel: strap across the chest, bag resting by the hip
    st=stroke([(-42,-418),(-6,-330),(-52,-250),(-110,-206)],[15,17,17,16],n=12); regs.append(R(st,"red",cut_row([(-40,-412),(-6,-330),(-52,-250),(-108,-207)],"bubukan",.75,st),bands=3,bw=3))
    bag=blob([(-172,-226,'c'),(-86,-236,'c'),(-70,-168),(-86,-128),(-128,-116),(-170,-130),(-186,-176)],10)
    h=contour(bag,8,"iring",.75)+pattern(bag.buffer(-19),m_scales(19),margin=.5)
    regs.append(R(bag,"gold",h,bands=5))
    flap=blob([(-176,-232,'c'),(-82,-242,'c'),(-88,-204),(-130,-176),(-168,-198)],10); regs.append(ornate(flap,"red",None,.75,("tratasan",)))
    regs.append(disc((-129,-192),16,"gold",.9))
    regs.append(R(Point(*SHF).buffer(17),"violet",[Point(*SHF).buffer(5)]))
    return regs

def arms():
    u=stroke([(0,0),(3,70),(0,142)],[48,36,29],n=10)
    U=[R(u,"violet",contour(u,7.5,"iring",.6)+pattern(u.buffer(-12),m_dots(11),margin=.3)+[Point(0,0).buffer(5)],bands=4),ring((-18,112),(19,112),11,"gold",.55)]
    f=stroke([(0,0),(2,66),(0,134)],[29,23,17],n=10)
    F=[flat(f,holes=[Point(0,0).buffer(4)])]+shift(zoom(slim_hand("open"),1.08),0,131)+[ring((-12,118),(12,118),13,"gold",.6),ring((-11,105),(11,105),7,"red",.45)]
    return U,F

def siswa():
    U,F=arms(); HD=place(zoom(head(),1.04),NECK,9)
    parts={"body":flipx(body()+HD),"armF_upper":flipx(U),"armF_fore":flipx(F)}
    joints={"shoulderF":(-SHF[0],SHF[1]),"elbow":(0,142),"hand":(0,131+48)}
    return {"parts":parts,"joints":joints}
def pose(fig,F=(78,74)):
    p=fig["parts"]; J=fig["joints"]
    return p["body"]+limb(p,"armF_upper","armF_fore",J["shoulderF"],J["elbow"],*F)
