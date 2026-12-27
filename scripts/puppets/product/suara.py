"""Suara: five sound-wave leaves, nested crescents facing right, each centred on its own arc centre (0,0)."""
from .common import *

def arc_pts(r,half,n=13): return [(r*math.cos(math.radians(a)),r*math.sin(math.radians(a))) for a in np.linspace(-half,half,n)]
def crescent(r,thick,half):
    pts=arc_pts(r,half); w=[3 if i in (0,12) else thick*max(.3,math.sin(math.pi*(i+.6)/13.2)) for i in range(13)]
    return stroke(pts,w,n=8)
def polar(r,a): return (r*math.cos(math.radians(a)),r*math.sin(math.radians(a)))
def radial(g,r,a): return move(turn(g,a,(0,0)),*polar(r,a))
def every(r,half,pitch,f):
    n=max(1,int(math.radians(half*2)*r/pitch)); out=[]
    for i in range(n): out+=f(-half+(i+.5)*2*half/n,i)
    return out
def keep(holes,shape,m=4):
    inner=prep(shape.buffer(-m)); return [h for h in holes if inner.contains(h)]

SPEC=[(78,40,48,"gold"),(132,46,44,"red"),(194,56,42,"gold"),(262,66,40,"green"),(338,78,38,"blue")]
def leaf_wave(i):
    r,t,half,ramp=SPEC[i]; g=crescent(r,t,half); h=[]
    edge=contour(g,6.5,"bubukan",.7)
    if i==0:   # seeds
        h=every(r,half-6,13,lambda a,k:[radial(turn(item("drop",15,8),90,(0,0)),r-1,a)] if k%2==0 else [radial(item("dot",5.5,5.5),r-1,a)])+contour(g,6,"bubukan",.7)
    elif i==1: # little flowers
        h=every(r,half-4,23,lambda a,k:rosette(polar(r,a),12,6,.2))+edge
    elif i==2: # scales, two staggered rows
        s=lambda rr,off:every(rr,half+1,16,lambda a,k:[radial(turn(item("moon",19,14),-90,(0,0)),rr,a+off)])
        h=s(r-10,0)+s(r+10,2.4)+edge
    elif i==3: # parang: slanted blades and hairlines
        h=every(r,half-4,22,lambda a,k:[radial(turn(item("drop",38,11),38,(0,0)),r,a),radial(turn(item("dash",30,3.6),38,(0,0)),r,a+2.4)])+edge
    else:      # kawung with diamonds between
        def f(a,k):
            c=polar(r,a)
            return ([turn(move(_drop_(21,12),c[0]+13,c[1]),a+d,c) for d in (45,135,225,315)]+[radial(item("diamond",10,10),r,a+4.2)])
        h=every(r,half-4,50,f)+edge
    h=keep(h,g,4.2)
    regs=[R(g,ramp,h,bands=4)]
    if i>=2: # a fringe of flame tongues licking forward on the outer waves
        n={2:7,3:9,4:11}[i]
        for k in range(n):
            a=-(half-13)+k*2*(half-13)/(n-1)
            edge_r=r+t*.5*math.sin(math.pi*(6+a/half*6+.6)/13.2)-8
            regs.insert(0,leaf_r(polar(edge_r,a+2),polar(edge_r+22+i*2,a-2.5),13+i,.22,"gold"))
    # curls at both ends
    for s in (-1,1):
        e=polar(r,half*s); c=curl(*polar(r-14-i,half*s+s*2),12+i*2,math.radians(half*s),turns=1.1*s,w0=8+i,w1=4)
        regs.append(R(fix(c.union(Point(*e).buffer(6))),"gold",bands=3,bw=2))
    return regs
def _drop_(l,w): return item("drop",l,w)
