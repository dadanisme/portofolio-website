"""Shared helpers for the cast of project puppets (the planted rows)."""
from figure import *

RAMPS["horn"]=["#f4e3bd","#d9bd86","#b8935c","#8f6c3c","#64481f"]

def U(*g): return fix(unary_union(list(g)))
def E(shape,ramp,m=None,s=1.0,rows=("tratasan",),**k): return ornate(shape,ramp,m,s,rows,**k)
def P_(pts,n=12): return blob(pts,n)
def S(pts,w,n=12,**k): return stroke(pts,w if isinstance(w,(list,tuple)) else [w,w],n=n,**k)
def dot(x,y,r): return Point(x,y).buffer(r,20)
def rosette(c,r,n=6): return [move(turn(move(item("drop",r*.62,r*.34),-r*.72,0),i*360/n,(0,0)),*c) for i in range(n)]+[dot(c[0],c[1],r*.18)]
def medal(c,r,ramp="gold",n=8):
    g=dot(*c,r); return R(g,ramp,contour(g,r*.2,"bubukan",max(.55,r/34))+rosette(c,r*.6,n),bands=4,bw=max(2,r*.1))
def band(pts,w,ramp="gold",s=.75,seq="iring",n=10):
    g=S(pts,w,n); wm=w[len(w)//2] if isinstance(w,(list,tuple)) else w
    return R(g,ramp,contour(g,wm*.3,seq,s,keep=2.4),bands=3,bw=max(2,wm*.1))
def rib(pts,w,ramp="gold",s=.7,n=12):
    """Stroke with one centre line of cuts."""
    g=S(pts,w,n); ln=LineString(curve(pts,False,12))
    return R(g,ramp,along(ln,scale_seq(SEQ["iring"],s),g.buffer(-3)),bands=3,bw=3)
def rod(top=-200,x=0,w=13):
    g=fix(unary_union([S([(x,top),(x,0),(x,52),(x,90)],[w,w,w*.85,1.2],n=6,cap="butt"),S([(x-9,14),(x+9,14)],7,n=4),S([(x-7,27),(x+7,27)],5,n=4)]))
    return R(g,"horn",bands=3,bw=2.4)
def ground(x0,x1,h=20,ramp="red"):
    g=blob([(x0,-h,'c'),(x1,-h,'c'),(x1+12,-h/2),(x1,0,'c'),(x0,0,'c'),(x0-12,-h/2)],6)
    return R(g,ramp,along(LineString([(x0+4,-h/2),(x1-4,-h/2)]),scale_seq(SEQ["iring"],.85),g.buffer(-2.5)),bands=3,bw=3)
def fan(pts,h,w,n,ramps=("gold","red"),bend=.12,lean=0,g_=.0):
    out=[]
    for i,q in enumerate(crest(pts,h,w,n,bend,lean,g_)):
        c=list(q.exterior.coords); b=c[0]; t=max(c,key=lambda p:math.hypot(p[0]-b[0],p[1]-b[1]))
        out.append(leaf_r(b,t,w,bend,ramps[i%len(ramps)]))
    return out
def feather(base,tip,w,bend=.1,ramp="gold",barbs=True):
    """Long leaf with a midrib and slanted barb cuts."""
    g=leaf(base,tip,w,bend); bx,by=base; tx,ty=tip; L=math.hypot(tx-bx,ty-by); ux,uy=(tx-bx)/L,(ty-by)/L; nx,ny=-uy,ux
    def P(t,o): b=bend*L*math.sin(math.pi*t)*.6+o; return (bx+(tx-bx)*t+nx*b,by+(ty-by)*t+ny*b)
    h=polys(S([P(.14,0),P(.45,0),P(.86,0)],[2,3.6,1.4],n=8).intersection(g.buffer(-3)))
    if barbs and w>20:
        t=.2
        while t<.82:
            for sd in (1,-1):
                q=LineString([P(t,sd*5.5),P(t+.09,sd*w*.34)]).buffer(1.9,4)
                if g.buffer(-3.5).contains(q): h.append(q)
            t+=max(.075,13/L)
    return R(g,ramp,h,bands=4,bw=max(1.8,w*.08))

def eye_almond(x,y,s=1.0,flip=1):
    """Slit eye with pupil, pointing toward +x when flip=1. (x,y) is its middle."""
    e=S([(x-27*s*flip,y),(x-9*s*flip,y-6*s),(x+11*s*flip,y),(x+30*s*flip,y+9*s)],[1.5*s,9*s,7.5*s,1.4*s],n=8)
    return polys(e.difference(ellipse(x,y-3*s,4.6*s,4.2*s,0,10)))
def noble_head(female=False):
    """Refined profile facing +x, neck joint at (0,0). Returns (face region, face outline)."""
    face=blob([(2,-126,'c'),(30,-117),(58,-102),(84,-85),(116,-72,'c'),(104,-63),(94,-60,'c'),(102,-51),(91,-45,'c'),(96,-37),(86,-24),(66,-11),(40,-4),(14,-4),(-14,-24),(-26,-60),(-24,-100)],12)
    h=eye_almond(56,-81,.95)+[S([(24,-99),(50,-105),(80,-92)],[1.2,4.6,1.2],n=8),S([(96,-45),(82,-42),(68,-36),(62,-43)],[2.2,3.8,3.2,1.2],n=8),S([(100,-70),(91,-72),(88,-66)],[1.4,3,1.2],n=6)]
    if not female: h.append(S([(90,-53),(78,-54),(68,-49)],[1.2,3,1],n=6))
    else: h+=[S([(62,-76),(76,-69),(87,-70)],[1,2.6,1],n=6),dot(44,-52,3)]
    return R(face,"face",h,bands=3,bw=3,line="#4a1d0a"),face
