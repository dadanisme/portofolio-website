"""Uang: the small things of family money. Each part is centred on its own (0,0)."""
from .common import *

def rect(x0,y0,x1,y1,r=6): return box(x0+r,y0+r,x1-r,y1-r).buffer(r,8)

def koin():
    g=Point(0,0).buffer(74,32)
    sq=box(-22,-22,22,22)
    teeth=along(LineString(g.buffer(-8).exterior.coords),[("tooth",9,9,3)])
    dots=along(LineString(Point(0,0).buffer(56,32).exterior.coords),[("dot",5,5,4.5)])
    pet=[turn(move(item("drop",17,11),0,-41),a,(0,0)) for a in range(0,360,30)]
    r=[R(g,"gold",teeth+dots+[h for h in pet]+[sq],bands=5)]
    fr=box(-32,-32,32,32).difference(sq.buffer(1))
    r.append(R(fr,"red",cut_row([(-27,-27),(27,-27),(27,27),(-27,27),(-27,-27)],"bubukan",.6,box(-33,-33,33,33),1) if False else [Point(x,y).buffer(2.8) for x in (-27,-13,0,13,27) for y in (-27,27)]+[Point(x,y).buffer(2.8) for y in (-13,0,13) for x in (-27,27)],bands=2,bw=3))
    return r

def struk():
    zig=[(-52,-76,'c')]
    top=[(-52+i*13,-76-(11 if i%2 else 0)) for i in range(9)]
    side=curve([(52,-76),(58,-30),(46,20),(50,52)],False,10)
    left=curve([(-40,58),(-46,20),(-34,-30),(-52,-76)],False,10)
    g=fix(Polygon(top+side+[(14,62),(-40,58)]+left))
    h=contour(g,7,"bubukan",.6)
    for i,(y,w) in enumerate(((-56,60),(-40,44),(-24,56),(-8,36),(8,52),(24,40))):
        dx=4*math.sin(i*1.1)
        h+=slits([[(-28+dx,y),(-28+dx+w*.58,y)]],5.5)+[box(16+dx,y-3,30+dx,y+3)]
    h+=slits([[(-28,40),(32,40)]],4,dash=8)
    r=[R(g,"white",h,bands=4)]
    roll=stroke([(50,50),(40,68),(6,74),(-38,66),(-46,52),(-36,46),(-28,54)],[18,22,22,20,14,10,6],n=12)
    r.append(R(roll,"white",cut_row([(46,56),(36,68),(6,73),(-36,66),(-42,56)],"bubukan",.7,roll,3),bands=4))
    return r

def surat():
    g=rect(-80,-52,80,56,7)
    h=contour(g,7,"iring",.62)
    r=[R(g,"white",h+slits([[(-68,44),(-18,4)],[(68,44),(18,4)]],4.5),bands=3,bw=4)]
    flap=blob([(-80,-52,'c'),(80,-52,'c'),(34,-10),(0,18,'c'),(-34,-10)],10)
    r.append(R(flap,"gold",contour(flap,7,"bubukan",.7)+pattern(flap.buffer(-14),m_dots(12),margin=.5),bands=4,bw=4))
    r.append(disc((0,14),22,"red",.9,8))
    for s in (-1,1): r.insert(0,leaf_r((s*70,-44),(s*96,-78),24,.2*s,"gold"))
    return r

def ponsel():
    g=rect(-50,-88,50,88,18)
    r=[R(g,"blue",contour(g,6.5,"bubukan",.6),bands=3,bw=4)]
    sc=rect(-38,-68,38,66,8)
    h=[]
    # share arrow: a box open at the top, the arrow rising out of it
    h+=slits([[(-9,-4),(-22,-4)]],6)+[stroke([(-22,-4),(-22,42),(22,42),(22,-4)],[7]*4,smooth=False)]
    h+=slits([[(9,-4),(22,-4)]],6)+[stroke([(0,20),(0,-26)],[8,8],smooth=False),Polygon([(-17,-22),(0,-48),(17,-22)])]
    h+=[Point(x,56).buffer(3) for x in (-20,-10,0,10,20)]
    r.append(R(sc,"white",h,bands=3,bw=4))
    for y in (-58,):
        h2=[Point(x,y).buffer(3.4) for x in (-22,-11,0,11,22)]
        r[-1].holes+=h2
    r.append(R(stroke([(-12,-78),(12,-78)],[6,6],smooth=False),"gold",bands=1))
    r.append(R(Point(0,77).buffer(6.5),"gold",[Point(0,77).buffer(2.6)],bands=2,bw=2))
    r.insert(0,R(rect(46,-50,58,-14,4),"gold",bands=2,bw=2))
    for s_ in (-1,1):  # a small vine curl at each lower corner
        c_=curl(s_*58,78,15,math.pi if s_>0 else 0,turns=1.2*s_,w0=8,w1=4)
        r.insert(0,R(fix(c_.union(stroke([(s_*34,74),(s_*46,80)],[10,9],smooth=False))),"gold",bands=2,bw=2))
    return r

def padi():
    r=[]
    # bundled stalks: fan of drooping ears
    ears=[((-4,20),(-36,-46),(-74,-56),(-84,-10)),((-2,20),(-20,-66),(-44,-92),(-72,-78)),((0,20),(-2,-70),(8,-98),(40,-96)),((2,20),(20,-56),(48,-68),(70,-44)),((4,20),(32,-30),(66,-28),(82,8))]
    for k,(a,b,c,d) in enumerate(ears):
        st=stroke([a,b,c,d],[8,6,4.5,3],n=14); r.append(R(st,"green",bands=2,bw=2))
        ln=line_([a,b,c,d],14); L=ln.length
        t=.42
        while t<=1.0:
            p=ln.interpolate(t,normalized=True); q=ln.interpolate(min(1,t+.03),normalized=True) if t<.97 else p
            o=ln.interpolate(t-.03,normalized=True); q=p if t>=.97 else q
            th=math.atan2(q.y-o.y,q.x-o.x)
            for s in (-1,1):
                ang=th+s*.62
                tip=(p.x+28*math.cos(ang),p.y+28*math.sin(ang)+4)
                g=leaf((p.x,p.y),tip,17,0)
                r.append(R(g,"gold",slits([[(p.x+7*math.cos(ang),p.y+7*math.sin(ang)),(p.x+19*math.cos(ang),p.y+19*math.sin(ang))]],3.4),bands=3,bw=2))
            t+=.15
    for x,tx in ((-10,-30),(0,0),(10,30)):
        st=stroke([(x*.6,18),(x,52),(tx,90)],[10,10,9],n=10); r.append(R(st,"gold",bands=3,bw=2))
    for b,t,w,bd in (((-6,46),(-64,54),22,-.2),((6,46),(64,58),22,.2)): r.append(leaf_r(b,t,w,bd,"green"))
    tie=stroke([(-22,24),(0,30),(22,24)],[20,22,20],n=10); r.append(R(tie,"red",cut_row([(-20,25),(0,30),(20,25)],"wajikan",.6,tie,2),bands=3,bw=3))
    return r

ITEMS={"koin":koin,"struk":struk,"surat":surat,"ponsel":ponsel,"padi":padi}
