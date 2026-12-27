"""Kutu, 'Off by One': a flying imp, half ogre head, half beetle. It has seven legs."""
from .common import *

def leg(pts,w=(18,12,7)):
    g=stroke(pts,list(w),n=6,smooth=False)
    (ax,ay),(bx,by)=pts[-2],pts[-1]; d=math.hypot(bx-ax,by-ay); ux,uy=(bx-ax)/d,(by-ay)/d
    g=U(g,leaf((bx-ux*4,by-uy*4),(bx+ux*14+uy*12,by+uy*14-ux*12),10,.2))
    return [R(g,"gold",[circ(*pts[1],3.6)],bands=2,bw=2,line="#3a1a06")]

def body():
    """Origin at the middle of the imp (it floats)."""
    regs=[]
    # seven legs: one too many (four behind the shell, three in front)
    for pts in ([(-132,34),(-184,66),(-194,120)],[(-90,52),(-122,100),(-118,146)],[(-44,56),(-60,108),(-42,148)],[(20,40),(62,78),(108,88)]):
        regs+=leg(pts)
    ab=blob([(-200,18,'c'),(-178,-34),(-130,-70),(-62,-80),(-2,-54),(16,-6),(0,46),(-54,70),(-124,62),(-176,44)],12)
    seam=stroke([(-192,12),(-120,-4),(-60,-6),(6,-12)],[2,6,6,3],n=10)
    hs=contour(ab,9,"tratasan",.85)+polys(seam)
    heart=ab.buffer(-20)
    hs+=[h for h in pattern(heart,m_scales(23),margin=1) if h.distance(seam)>4]
    regs.append(R(ab,"teal",hs,bands=5,bw=5))
    for x,y,a in ((-150,-48,(-190,-84)),(-108,-72,(-132,-116))): regs.append(flame_r((x,y+8),a,18,-.3,"gold",False))
    regs.append(flame_r((-192,22),(-244,40),28,.25,"gold"))
    # the big ogre head
    for x,y,tx,ty,w,b in ((12,-70,-26,-124,30,-.2),(36,-88,18,-148,30,-.18),(64,-90,68,-146,26,.12),(0,-44,-56,-72,28,-.16)):
        regs.append(flame_r((x,y),(tx,ty),w,b))
    for pts,c in (([(78,-80),(104,-134),(150,-150)],(156,-146)),([(52,-86),(60,-146),(96,-176)],(102,-176))):
        a=stroke(pts,[13,9,6],n=12); k=curl(c[0],c[1]+10,17,-1.9,1.15,7,5,.25)
        regs.append(R(U(a,k),"black",bands=2,bw=2,line="#0c0605"))
    sk=blob([(-10,-20),(2,-68),(44,-94),(92,-86),(116,-60,'c'),(146,-52),(172,-32),(166,-12),(140,-12,'c'),(118,0,'c'),(80,8),(56,30),(16,36),(-8,16)],10)
    jaw=blob([(10,20,'c'),(60,22),(98,30),(140,24),(160,14,'c'),(154,42),(124,62),(76,68),(34,56)],10)
    eye=eye_ring(68,-42,31,13,(8,1),7,148)
    brow=stroke([(30,-66),(56,-92),(96,-80),(112,-56)],[3,10,9,2],n=10)
    nos=stroke([(162,-20),(146,-28),(138,-38),(148,-40)],[2,5,5,1.5],n=8)
    lines=slits([[(108,-36),(108,-18),(118,-12)],[(4,-22),(18,0),(40,8)]],4.2,sk.buffer(-3.5))
    regs.append(R(jaw,"red",slits([[(36,38),(74,50),(120,42)]],4.2,jaw.buffer(-3)),bands=4,bw=4,line="#3a0a06"))
    regs.append(R(sk,"red",eye+[brow,nos]+lines,bands=4,bw=4.5,line="#3a0a06"))
    for x,y,tx,ty,w,b in ((74,8,84,32,15,-.14),(98,1,106,23,14,-.14),(122,-4,128,36,18,-.14)): regs.append(R(leaf((x,y-5),(tx,ty),w,b),"white",bands=2,bw=2))
    regs.append(R(leaf((136,32),(166,-6),22,.22),"white",bands=2,bw=2))
    r=circ(10,-4,19); regs.append(R(r.difference(circ(10,-4,7.5)),"gold",contour(r,5.5,"bubukan",.7),bands=2,bw=2))
    # collar between head and shell
    col=stroke([(6,-76),(-22,-36),(-20,8),(16,46)],[10,26,26,10],n=12); regs.append(R(col,"gold",contour(col,7,"bubukan",.75),bands=3,bw=3))
    ear=leaf((24,-32),(-42,-56),32,.2); regs.append(R(ear,"red",polys(stroke([(12,-32),(-18,-42)],[1,6,1][:2],smooth=False).intersection(ear.buffer(-5))),bands=3,bw=3,line="#3a0a06"))
    regs+=leg([(-112,48),(-150,96),(-150,136)])+leg([(-62,62),(-82,110),(-72,150)])+leg([(8,46),(30,100),(62,132)])
    return regs

def wing(long,wid,ramp,ang):
    """Leaf wing, joint at (0,0), pointing up and back."""
    a=math.radians(ang); tip=(long*math.cos(a),long*math.sin(a))
    g=leaf((0,0),tip,wid,.12)
    def P(t,s=0): 
        nx,ny=-math.sin(a),math.cos(a); o=.12*long*math.sin(math.pi*t)*.6+s*wid/2
        return (tip[0]*t+nx*o,tip[1]*t+ny*o)
    mid=stroke([P(.08),P(.35),P(.62),P(.9)],[4,7,5.5,1.5],n=10)
    veins=[stroke([P(t,0),P(t+.09,s*.45),P(t+.2,s*.66)],[4.6,4.4,1],n=8) for t in (.2,.36,.52,.66) for s in (-1,1)]
    v=U(mid,*veins)
    hs=polys(v.intersection(g.buffer(-10)))+[h for h in contour(g,8,"tratasan",.78) if h.distance(v)>3.5]
    stem=circ(0,0,13)
    return [R(U(g,stem),ramp,hs+[circ(0,0,4)],bands=5,bw=5)]

def parts():
    p={"body":body(),"wingF":wing(238,106,"white",-112),"wingR":wing(214,92,"teal",-143)}
    return {k:zoom(v,K) for k,v in p.items()}
K=.8
J={"wingF":(-48*K,-62*K),"wingR":(-92*K,-60*K)}
HIT=[[56,-24,68],[96,16,36],[-56,0,60],[-116,4,44]]
def pose():
    p=parts(); return Puppet(place(p["wingR"],J["wingR"])+p["body"]+place(p["wingF"],J["wingF"]))
