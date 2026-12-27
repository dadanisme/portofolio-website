"""One cut-out emblem per project, drawn in a unit disc. Used as the fruit of the tree."""
from kit import *
def _s(pts,w,n=8,cap="round"): return stroke(pts,w if isinstance(w,(list,tuple)) else [w,w],n=n,cap=cap)
def _bar(x,h,w=.15,y=0): return LineString([(x,y-h/2+w/2),(x,y+h/2-w/2)]).buffer(w/2,8)
def _arc(r,a0,a1,w,cx=0,cy=0): return _s([(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))) for a in np.linspace(a0,a1,14)],w,3)
def ogmo(): return [_bar(-.45,.34),_bar(-.225,.8),_bar(0,1.12),_bar(.225,.62),_bar(.45,.28)]
def nouveau(): return [_arc(.56,a+9,a+81,.12) for a in (0,90,180,270)]+[turn(box(-.19,-.19,.19,.19),45,(0,0))]
def titik():
    d=blob([(0,-.62,'c'),(.17,-.22),(.36,.12),(.27,.45),(0,.58),(-.27,.45),(-.36,.12),(-.17,-.22)],8); return [d.difference(Point(.1,.2).buffer(.1)),Point(.5,-.36).buffer(.075),Point(-.5,-.36).buffer(.075)]
def kingdom():
    a=.6; g=.05; X=a*math.cos(math.pi/6); top=Polygon([(0,-a),(X,-a/2),(0,0),(-X,-a/2)]); L=Polygon([(-X,-a/2),(0,0),(0,a),(-X,a/2)]); Rr=mirror(L); return [p.buffer(-g) for p in (top,L,Rr)]
def captions():
    q=blob([(-.56,-.1),(-.4,-.34),(-.16,-.3),(-.1,-.02),(-.2,.26),(-.46,.42,'c'),(-.3,.12,'c'),(-.5,.08)],8); return [q,move(q,.58,0)]
def fira(): return [box(-.54,-.5,-.24,.36),box(-.15,-.5,.15,.06),box(.24,-.5,.54,.54)]
def acr():
    out=[]
    for a in range(0,360,60):
        arm=unary_union([_s([(0,-.12),(0,-.62)],.1,2),_s([(0,-.36),(.17,-.54)],.085,2),_s([(0,-.36),(-.17,-.54)],.085,2)]); out.append(turn(arm,a,(0,0)))
    return out
def agavi():
    p=blob([(.05,-.3,'c'),(.3,-.42),(.6,-.34,'c'),(.6,.3,'c'),(.3,.24),(.05,.38,'c')],8); return [p,mirror(p)]
def desti(): return [turn(move(item("drop",.46,.3),-.38,0),a,(0,0)) for a in range(0,360,60)]+[Point(0,0).buffer(.1)]
def wedding(): return [_arc(.34,0,360,.11,-.2,.06).difference(_arc(.34,150,235,.2,.2,.06)),_arc(.34,0,360,.11,.2,.06).difference(_arc(.34,-30,60,.2,-.2,.06)),turn(item("diamond",.2,.2),0,(0,0)).__class__(move(item("diamond",.2,.22),.2,-.46).exterior)]
SYMBOLS={f.__name__:f for f in (ogmo,nouveau,titik,kingdom,captions,fira,acr,agavi,desti,wedding)}
def symbol(name,c,r): return [q for g in SYMBOLS[name]() for q in polys(aff.translate(aff.scale(g,r,r,origin=(0,0)),*c))]
