"""Shared helpers for the product-scene puppets (Ogmo and Nouveau)."""
from figure import *

RAMPS["terra"]=["#ffd9b0","#eb9a5c","#c9652f","#99421b","#63250e"]

def place(regs,at,deg=0): return shift(spin(regs,deg,(0,0)),*at)
def limb(parts,up,fo,sh,elbow,a1,a2):
    r=math.radians(a1); ex=sh[0]-elbow[1]*math.sin(r); ey=sh[1]+elbow[1]*math.cos(r)
    return place(parts[up],sh,a1)+place(parts[fo],(ex,ey),a1+a2)

def line_(pts,n=12): return LineString(curve(pts,False,n))
def cut_row(pts,seq,s,inside,keep=2.5): return along(line_(pts),scale_seq(SEQ[seq],s),inside.buffer(-keep))
def rosette(c,r,n=8,core=.18):
    return [move(turn(move(item("drop",r*.72,r*(2.6/n)),-r*.6,0),i*360/n,(0,0)),*c) for i in range(n)]+[Point(*c).buffer(r*core)]
def disc(c,r,ramp="gold",s=.7,n=6):
    g=Point(*c).buffer(r,24); h=contour(g,r*.24,"bubukan",s*r/26)+rosette(c,r*.56,n)
    return R(g,ramp,h,bands=4,bw=max(2,r*.11))

def slim_hand(kind="open"):
    """Long wayang hand hanging from the wrist at (0,0), thumb toward +x."""
    palm=blob([(-10,-3),(10,-3),(17,16),(15,36),(-9,40),(-15,20)])
    if kind=="open":
        fs=[stroke([(10,30),(21,58),(34,78),(50,86)],[9.5,8,6,2.6]),
            stroke([(3,34),(8,66),(16,92),(29,106)],[9.5,8,6,2.6]),
            stroke([(-4,34),(-7,68),(-4,96),(5,114)],[9,8,5.5,2.6]),
            stroke([(-10,26),(-20,54),(-22,80),(-17,98)],[9,7.5,5,2.4]),
            stroke([(10,12),(28,20),(40,34),(52,36)],[11,8,6,2.6])]
    else:  # grip: curled round a rod
        fs=[stroke([(8,30),(20,48),(10,60),(-6,54)],[11,10,9,6]),
            stroke([(0,36),(4,58),(-10,66),(-20,56)],[10,9,7,4]),
            stroke([(10,10),(26,28),(22,44),(12,48)],[11,9,7,5])]
    g=fix(unary_union([palm]+fs))
    h=slits([[(-8,32),(1,37),(10,29)]],2.4,g.buffer(-1.5))
    return [flat(g,holes=h+([] if kind=="open" else slits([[(-2,48),(9,44)]],2.4,g.buffer(-1.5))))]

def m_scales(s):
    """Like kit.m_scales, with a wider bridge so no leather islands drop out."""
    def f(x,y,i,j): return [Point(0,0).buffer(s*.4,16).difference(Point(0,s*.2).buffer(s*.4,16))]
    return (s,s*.6),f,.5
