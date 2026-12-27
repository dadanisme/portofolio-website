"""Cakil, 'Race Condition': lean quick ogre of the flower battle."""
from .common import *
SK="skin"

def head():
    """Neck joint at (0,0), faces right."""
    skull=blob([(-16,6,'c'),(-44,-26),(-56,-70),(-40,-106),(-4,-122),(30,-112),(48,-94),(56,-78,'c'),(84,-68),(122,-62),(142,-46),(128,-36,'c'),(108,-40),(90,-42,'c'),(86,-28),(60,-24,'c'),(40,-22),(30,-4)],10)
    # the long jutting lower jaw
    jaw=blob([(-10,-30,'c'),(30,-22),(70,-12),(116,-14),(150,-22),(166,-18,'c'),(160,0),(134,18),(92,24),(46,20),(10,12),(-16,-2)],10)
    eye=eye_ring(44,-72,22,9.5,(5,1),6,145)
    brow=stroke([(10,-88),(30,-104),(58,-100),(76,-82)],[2,7,6,2],n=8)
    nos=stroke([(130,-46),(118,-52),(112,-45),(118,-42)],[1.5,4,3.6,1],n=6)
    ch=slits([[(100,6),(130,-2),(146,-10)],[(2,-52),(14,-44),(20,-30)],[(40,-44),(64,-38),(82,-46)]],3.8)
    F=R(skull,"red",eye+[brow,nos]+ch[1:],bands=4,bw=4,line="#3a0a06")
    J_=R(jaw,"red",[ch[0],stroke([(30,-6),(60,4),(92,6)],[1,5,1],n=8)]+[circ(20,-2,5)],bands=4,bw=4,line="#3a0a06")
    teeth=[R(poly([(x,-18),(x+9,-38+d),(x+18,-17)]),"white",bands=2,bw=2) for x,d in ((48,8),(68,5),(88,3))]
    fang_dn=R(leaf((112,-42),(106,-14),17,.12),"white",bands=2,bw=2)
    tusk=stroke([(132,-14),(160,-32),(168,-60),(156,-86)],[24,19,12,2.5],n=12)
    T=R(tusk,"white",polys(stroke([(146,-27),(162,-48),(161,-68)],[1,3.8,1],n=8).intersection(tusk.buffer(-2.5))),bands=3,bw=2.5,line="#3a0a06")
    out=[]
    # wild short hair, raked back
    for b,t,w,bd in (((-20,-104),(-10,-182),34,-.2),((-34,-100),(-66,-176),38,-.22),((-42,-86),(-112,-146),40,-.2),((-48,-68),(-132,-100),38,-.16),((-48,-48),(-126,-50),34,.14),((-40,-32),(-100,0),30,.2),((0,-112),(30,-170),26,-.18),((14,-112),(64,-148),22,-.15),((-28,-112),(-44,-200),20,.3),((-50,-80),(-150,-140),18,.34),((-50,-60),(-156,-70),20,-.3),((-6,-116),(2,-194),18,.3)):
        out.append(flame_r(b,t,w,bd,"black"))
    out+= teeth[:]+[F,J_]+teeth+[fang_dn,T]
    band=stroke([(46,-100),(10,-116),(-26,-104),(-48,-72),(-46,-36)],[12,20,21,18,10],n=12)
    for b,t in (((-6,-118),(-22,-150)),((-32,-104),(-66,-124)),((18,-116),(18,-150))): out.append(leaf_r(b,t,18,.1,"gold"))
    out.append(R(band,"violet",along(LineString(curve([(44,-101),(10,-116),(-26,-104),(-48,-72),(-46,-38)],False,12)),scale_seq(SEQ["iring"],.75),band.buffer(-3)),bands=3,bw=3))
    out.append(medal(-30,-34,19,"gold",n=5))
    out.append(R(circ(-32,0,17).difference(circ(-32,0,7)),"gold",contour(circ(-32,0,17),5,"bubukan",.7),bands=2,bw=2))
    return out

def claw_foot(x,ang=0):
    g=blob([(-18,-46),(16,-48),(24,-22),(58,-16),(82,-14),(100,0,'c'),(66,-2),(40,0),(-6,0),(-34,-2,'c'),(-22,-16)],10)
    g=U(g,leaf((-20,-18),(-58,0),16,-.15))
    return shift([flat(g,SK,slits([[(50,-9),(76,-6)],[(30,-7),(44,-4)]],3.6,g.buffer(-2.5)))],x,0)

def body():
    regs=[]
    # flying tail cloth
    k=stroke([(-90,-420),(-190,-448),(-268,-410),(-296,-330),(-270,-262),(-300,-220)],[50,76,70,52,32,3],n=12)
    k2=stroke([(-80,-400),(-160,-372),(-190,-300),(-168,-240),(-196,-200)],[36,44,34,20,3],n=12)
    regs+=[ornate(k,"violet",m_parang(22),.85,("tratasan",),rot=40),ornate(k2,"green",m_dots(14,.22),.8,("iring",))]
    # back leg stretched, front leg deeply bent
    hipb=(-62,-396); kneeb=(-196,-236); ankb=(-200,-42)
    hipf=(-20,-396); kneef=(126,-280); ankf=(92,-42)
    for hip,knee,ank,fx in ((hipb,kneeb,ankb,-204),(hipf,kneef,ankf,94)):
        sh=stroke([knee,((knee[0]+ank[0])/2-22,(knee[1]+ank[1])/2),ank],[46,34,22],n=10)
        regs+=[flat(sh,SK)]+claw_foot(fx)
        th=stroke([hip,((hip[0]+knee[0])/2+(6 if knee[0]>0 else -8),(hip[1]+knee[1])/2-14),knee],[92,76,50],n=10)
        regs.append(ornate(th,"green",m_scales(22),.82,("tratasan",)))
        d=(knee[0]-hip[0],knee[1]-hip[1]); L=math.hypot(*d); n=(-d[1]/L*30,d[0]/L*30)
        regs+=[ring((knee[0]-n[0],knee[1]-n[1]),(knee[0]+n[0],knee[1]+n[1]),15,"gold"),ring((ank[0]-15,ank[1]-4),(ank[0]+13,ank[1]-4),13,"red",.6),leaf_r((ank[0]-10,ank[1]-8),(ank[0]-44,ank[1]-42),15,.2)]
    # lean hunched torso
    t=blob([(-76,-396,'c'),(-78,-460),(-98,-530),(-96,-606),(-56,-668),(14,-690),(52,-704),(92,-726,'c'),(124,-690),(122,-662),(96,-640),(92,-600),(58,-566),(12,-530),(-4,-470),(10,-396,'c')],12)
    ribs=slits([[(74,-590),(46,-574),(26,-578)],[(56,-562),(30,-548),(10,-552)],[(32,-532),(14,-522),(-4,-528)]],4,t.buffer(-3))
    regs.append(flat(t,SK,ribs+slits([[(-70,-560),(-56,-500),(-58,-440)]],4,t)))
    for i,(x,y) in enumerate(((-90,-596),(-92,-556),(-84,-520),(-74,-488))): regs.append(flame_r((x+8,y),(x-30,y-16),18,.2,"black",False))
    # apron and belt
    ap=blob([(-60,-412,'c'),(4,-412,'c'),(18,-330),(8,-258),(-20,-180,'c'),(-48,-268),(-64,-340)],12); regs.append(ornate(ap,"red",m_star(19),.85,("tratasan",)))
    bl=stroke([(-86,-418),(-34,-396),(22,-418)],[32,42,30],n=10); regs.append(ornate(bl,"gold",None,.8,("tratasan","bubukan")))
    # two cables racing for the same socket
    for pts,rp,end in (([(-12,-402),(52,-376),(76,-312),(52,-258),(68,-222)],"blue",(68,-222)),([(-40,-398),(30,-330),(28,-272),(96,-262),(116,-226)],"white",(116,-226))):
        c=stroke(pts,[10]*5,n=14); regs.append(R(c,rp,along(LineString(curve(pts,False,14)),[("dash",9,3.6,8)],c.buffer(-2.6)),bands=2,bw=2))
        x,y=end; g=poly([(x-14,y-8),(x+14,y-8),(x+14,y+22),(x-14,y+22)]).buffer(4); m=box(x-9,y+24,x+9,y+46)
        regs+=[R(m,"white",[box(x-6,y+33,x-1,y+40),box(x+1,y+33,x+6,y+40)],bands=2,bw=2),R(g,rp,slits([[(x-9,y+2),(x+9,y+2)],[(x-9,y+12),(x+9,y+12)]],3.8),bands=3,bw=2.5)]
    # stopwatch on the belt
    regs+=[R(box(-44,-452,-24,-430),"red",bands=2,bw=2)]
    sw=circ(-34,-398,34); hs=[h for h in contour(sw,7,"bubukan",.75)]
    hs+=slits([[(-34,-398),(-34,-418)],[(-34,-398),(-19,-388)]],5)+[circ(-34,-398,5.5)]
    regs.append(R(sw,"white",hs,bands=3,bw=3))
    nk=stroke([(-40,-664),(6,-622),(62,-636),(104,-690)],[6,26,28,6],n=12); regs.append(R(nk,"red",contour(nk,6.5,"bubukan",.7),bands=3,bw=3))
    for q in crest([(-22,-628),(10,-606),(62,-616),(88,-650)],-30,14,5,.1): regs.append(leaf_r(q.exterior.coords[0],max(q.exterior.coords,key=lambda p:math.hypot(p[0]-q.exterior.coords[0][0],p[1]-q.exterior.coords[0][1])),14,.05,"gold"))
    return regs

def nails_extra():
    return []
def arm():
    def dress(): 
        return [leaf_r((-10,96),(-54,60),20,.25,"gold"),leaf_r((-12,104),(-50,108),16,.1,"red"),ring((-22,104),(22,104),17,"gold"),ring((-19,86),(19,86),9,"violet",.5)]
    hand=claw(1.02,SK,"white")
    Up,Fo=limb(240,232,(40,27,17),hand,SK,extra_u=dress())
    Fo+=[ring((-14,210),(14,210),15,"gold",.6),ring((-12,195),(12,195),8,"red",.45)]
    return Up,Fo

def parts():
    neck=flat(stroke([(50,-676),(92,-692),(108,-716)],[58,46,42],n=8),SK,slits([[(70,-690),(96,-708)]],3.6))
    h=place(zoom(head(),1.2),(104,-712),12)
    U1,F1=arm(); U2,F2=arm()
    return {"body":body()+[neck]+h,"armF_upper":U1,"armF_fore":F1,"armR_upper":U2,"armR_fore":F2}
J={"shoulderF":(62,-658),"shoulderR":(-74,-628),"elbow":(0,240),"hand":(0,262)}
HIT=[[138,-780,88],[240,-735,62],[50,-650,65],[-20,-590,70],[-40,-500,55],[-35,-420,60]]
def pose():
    p=parts()
    return Puppet(arm_chain(p,J,"R",62,48)+p["body"]+arm_chain(p,J,"F",-20,-108))
