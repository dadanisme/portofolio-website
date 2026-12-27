"""Shared helpers for the Perang Kembang battle puppets."""
from figure import *

def poly(pts): return fix(Polygon(pts))
def U(*g): return fix(unary_union(list(g)))
def circ(x,y,r,n=20): return Point(x,y).buffer(r,n)
def eye_ring(x,y,r,pr,off=(0,0),bridge=4.6,bang=150,ry=None):
    """Round bulging eye: ring slot with a pupil held by one bridge."""
    g=ellipse(x,y,r,ry or r).difference(circ(x+off[0],y+off[1],pr))
    a=math.radians(bang); br=LineString([(x+off[0],y+off[1]),(x+math.cos(a)*r*1.6,y+math.sin(a)*r*1.6)]).buffer(bridge/2,4)
    return polys(g.difference(br))
def flame_r(base,tip,w,bend,ramp="black",rib=True):
    g=leaf(base,tip,w,bend)
    h=[]
    if rib:
        v=stroke([(base[0]+(tip[0]-base[0])*.25,base[1]+(tip[1]-base[1])*.25),(base[0]+(tip[0]-base[0])*.7,base[1]+(tip[1]-base[1])*.7)],[1.4,max(3.4,w*.1),1],n=6)
        h=polys(v.intersection(g.buffer(-3)))
    return R(g,ramp,h,bands=4,bw=max(1.5,w*.07))
def rosette(x,y,r,n=6):
    return [move(turn(move(item("drop",r*.8,r*.42),-r*.62,0),i*360/n,(0,0)),x,y) for i in range(n)]+[circ(x,y,r*.16)]
def medal(x,y,r,ramp="gold",rim="bubukan",s=.7,n=6):
    g=circ(x,y,r); return R(g,ramp,contour(g,r*.22,rim,s)+rosette(x,y,r*.52,n),bands=4,bw=max(2,r*.1))

# ---- hands: hang down from the wrist at (0,0), thumb toward +x
def claw(s=1.0,ramp="prada",nail="white",spread=1.0):
    palm=blob([(-13,-4),(13,-4),(24,18),(22,40),(0,50),(-20,38),(-19,14)])
    fingers=[]; nails=[]
    for pts,w in (([(14,30),(40,52),(46,84),(34,104)],[17,14,10,8]),([(4,38),(16,70),(14,104),(-2,122)],[16,13,10,8]),([(-8,38),(-12,70),(-24,96),(-42,106)],[15,12,9,7]),([(12,8),(40,8),(60,26),(60,46)],[17,13,10,8])):
        fingers.append(stroke(pts,w,n=10))
        (ax,ay),(bx,by)=pts[-2],pts[-1]; d=math.hypot(bx-ax,by-ay); ux,uy=(bx-ax)/d,(by-ay)/d
        nails.append(leaf((bx-ux*14,by-uy*14),(bx+ux*36-uy*12,by+uy*36+ux*12),13,.14))
    g=U(palm,*fingers)
    h=slits([[(-9,28),(2,40)],[(2,24),(12,34)]],3.6,g.buffer(-3))+[circ(2,8,4)]
    regs=[flat(g,ramp,h)]+[R(n,nail,bands=3,bw=2,line='#5a2a0c') for n in nails]
    return zoom(regs,s)
def fist(s=1.0,ramp="prada"):
    """Grip: fingers curled round a shaft that passes horizontally at y≈30."""
    g=blob([(-12,-4),(12,-4),(22,12),(30,26),(27,46),(12,58),(-10,56),(-22,40),(-20,14)])
    h=slits([[(26,26),(2,24)],[(27,38),(1,36)],[(20,49),(0,47)]],3.6,g.buffer(-2.5))+slits([[(-12,14),(-4,26),(-8,44)]],3.6,g.buffer(-3))
    th=stroke([(8,6),(26,10),(36,28),(33,42)],[14,13,9,4],n=10)
    return zoom([flat(g,ramp,h),flat(th,ramp,slits([[(29,37),(34,34)]],3.5,th.buffer(-1.5)))],s)

def limb(upper,fore,w,hand_regs,ramp="prada",extra_u=(),extra_f=(),elbow_knob=True):
    u=stroke([(0,0),(3,upper*.45),(0,upper)],[w[0],w[0]*.84,w[1]],n=10); Up=[flat(u,ramp,[circ(0,0,4.6)])]+list(extra_u)
    f=stroke([(0,0),(2,fore*.45),(0,fore)],[w[1]*1.06,w[1]*.92,w[2]],n=10); Fo=[flat(f,ramp,[circ(0,0,4)])]
    Fo+=shift(hand_regs,0,fore-3)+list(extra_f)
    return Up,Fo

def place(regs,pos,deg=0): return shift(spin(regs,deg,(0,0)),*pos)
def arm_chain(parts,J,side,a1,a2,weapon=None,wa=0):
    sh=J["shoulder"+side]; e=J["elbow"][1]; h=J["hand"][1]
    rad=math.radians(a1); ex=sh[0]-e*math.sin(rad); ey=sh[1]+e*math.cos(rad)
    rad2=math.radians(a1+a2); hx=ex-h*math.sin(rad2); hy=ey+h*math.cos(rad2)
    up=place(parts["arm%s_upper"%side],sh,a1); fo=place(parts["arm%s_fore"%side],(ex,ey),a1+a2)
    w=place(parts[weapon],(hx,hy),wa) if weapon else []
    return up+w+fo
