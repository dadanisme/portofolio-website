"""Reusable human parts in wayang proportion. Figures face right, feet at y=0, up is negative."""
from kit import *

RAMPS["prada"]=["#f6d47a","#eab94a","#e6b142","#e0a838","#d99f30"]
def flat(shape,ramp="prada",holes=(),line="#5a2a0c"): return R(shape,ramp,holes,bands=3,bw=3.2,line=line)

def tf(regs,f): 
    out=[]
    for r in regs:
        q=R(f(r.shape),r.ramp,[f(h) for h in r.holes],r.bands,r.bw,r.line,r.solid); out.append(q)
    return out
def shift(regs,dx,dy): return tf(regs,lambda g:move(g,dx,dy))
def spin(regs,deg,o): return tf(regs,lambda g:turn(g,deg,o))
def zoom(regs,s,o=(0,0)): return tf(regs,lambda g:grow(g,s,o))
def flipx(regs): return tf(regs,lambda g:mirror(g))

def ornate(shape,ramp,m=None,s=1.0,rows=("tratasan",),line=None,margin=None,rot=0,bands=5):
    """Region with contour rows and an optional tiled heart."""
    h=[]; d=7*s
    for q in rows: h+=contour(shape,d,q,.82*s); d+=9*s
    if m: h+=pattern(shape.buffer(-(margin if margin is not None else d-2*s)),m,margin=.5,rot=rot)
    return R(shape,ramp,h,line=line,bands=bands)

def flame(base,tip,w,bend=.2): return leaf(base,tip,w,bend)
def crest(pts,h,w,n,bend=.12,lean=0,grow_=.0):
    """Row of flame leaves standing on a curve; returns shapes."""
    ln=LineString(curve(pts,False,10)); out=[]
    for i in range(n):
        t=(i+.5)/n; a=ln.interpolate(t,normalized=True); b=ln.interpolate(min(1,t+.01),normalized=True); c=ln.interpolate(max(0,t-.01),normalized=True)
        th=math.atan2(b.y-c.y,b.x-c.x)-math.pi/2+math.radians(lean); k=h*(1+grow_*(math.sin(math.pi*t)))
        out.append(leaf((a.x,a.y),(a.x+k*math.cos(th),a.y+k*math.sin(th)),w,bend))
    return out
def leaf_r(base,tip,w,bend,ramp="gold"):
    g=leaf(base,tip,w,bend); v=stroke([(base[0]+(tip[0]-base[0])*.2,base[1]+(tip[1]-base[1])*.2),(base[0]+(tip[0]-base[0])*.72,base[1]+(tip[1]-base[1])*.72)],[1.6,max(2.4,w*.13),1],n=6)
    return R(g,ramp,polys(v.intersection(g.buffer(-2.4))),bands=4,bw=max(1.5,w*.08))
def ring(p,q,w,ramp="gold",s=.7):
    """Band (gelang) across a limb from p to q."""
    g=stroke([p,q],[w,w],smooth=False,cap="round"); return R(g,ramp,contour(g,w*.32,"bubukan",s),bands=3,bw=2)

def hand(kind="grip"):
    """Hand hanging down from the wrist at (0,0); thumb faces +x."""
    if kind=="grip":
        g=blob([(-9,-2),(9,-2),(17,14),(24,30),(20,46),(6,56),(-12,52),(-18,34),(-14,14)])
        h=slits([[(20,27),(4,27)],[(21,36),(3,36)],[(16,45),(2,45)]],2.6,g.buffer(-1.5)); return [flat(g,holes=h)]
    if kind=="point":
        parts=[blob([(-9,-2),(9,-2),(15,18),(12,40),(-10,44),(-15,22)]),stroke([(9,32),(13,62),(10,98)],[10,8,3.4]),stroke([(12,14),(26,30),(30,48)],[9,7,3]),stroke([(0,38),(12,56),(2,64)],[10,8,5]),stroke([(-8,38),(2,56),(-8,62)],[9,7,5])]
        g=fix(unary_union(parts)); return [flat(g,holes=slits([[(4,40),(8,60)],[(-3,42),(0,58)]],2.2,g.buffer(-1.2)))]
    if kind=="open":
        parts=[blob([(-9,-2),(9,-2),(16,18),(14,40),(-10,42),(-15,22)])]
        for dx,bend,L in ((11,16,58),(4,8,66),(-3,1,64),(-10,-6,54)): parts.append(stroke([(dx*.8,34),(dx+bend*.4,34+L*.5),(dx+bend+6,34+L)],[8.5,7,2.6]))
        parts.append(stroke([(12,12),(30,26),(42,24)],[9,7,3])); return [flat(fix(unary_union(parts)))]
    raise ValueError(kind)

def arm(upper=255,fore=235,w=(44,30,20),kind="grip",armlet=True,ramp="prada",bracelet="red"):
    """Returns (upper regions, fore regions); both hang down from (0,0)."""
    u=stroke([(0,0),(3,upper*.45),(0,upper)],[w[0],w[0]*.86,w[1]],n=10); U=[flat(u,ramp)]
    U[0].holes=[Point(0,0).buffer(4.2)]
    if armlet:
        y=upper*.36; k=w[0]*.5
        U+= [leaf_r((-k*.6,y),(-k*2.6,y-46),24,.25),leaf_r((-k*.5,y+4),(-k*2.9,y+4),18,.1,"red"),leaf_r((-k*.6,y-4),(-k*1.4,y-66),20,.2)]
        U+=[ring((-k-2,y+6),(k+2,y+6),15,"gold"),ring((-k,y-9),(k,y-9),8,"red",.5)]
    f=stroke([(0,0),(2,fore*.5),(0,fore)],[w[1]*1.05,w[1]*.86,w[2]],n=10); F=[flat(f,ramp)]
    F[0].holes=[Point(0,0).buffer(3.6)]
    F+=shift(hand(kind),0,fore-3)
    F+=[ring((-w[2]*.72,fore-20),(w[2]*.72,fore-20),13,"gold",.6),ring((-w[2]*.66,fore-32),(w[2]*.66,fore-32),7,bracelet,.45),leaf_r((-w[2]*.5,fore-24),(-w[2]*2,fore-52),15,.2)]
    return U,F

def foot(x,y,ramp="prada",s=1.0):
    g=blob([(-13,-60),(13,-60),(26,-40),(58,-27),(94,-16),(98,-3),(60,0),(0,0),(-24,-2),(-24,-18)])
    h=slits([[(66,-14),(94,-12)],[(68,-7),(95,-5)]],2.4,g.buffer(-1.2)); return shift(zoom([flat(g,ramp,h)],s),x,y)
