"""Build one of the cast and reconnect any leather that the carving cut loose."""
import importlib
from scipy.ndimage import label,find_objects
from shapely.geometry import MultiPoint
from .lib import *

MOD={"a":["beo","kuli","kepala"],"b":["busana","pinguin","siger"],"c":["cendekia","kembang","pengantin"],"d":["kuda","menara","burungbesi"]}
def raw(i):
    m=next(k for k,v in MOD.items() if i in v); random.seed(7); return getattr(importlib.import_module("cast."+m),i)()
def islands(regs):
    """Leather pieces cut off from the main body, as pixel hulls in puppet units."""
    P=Puppet(regs); b=P.bounds(); a=raster(P,1.0).toarray(colorType=skia.kRGBA_8888_ColorType)[...,3]>110
    lab,n=label(a,structure=np.ones((3,3))); sz=np.bincount(lab.ravel()); sz[0]=0; big=sz.argmax(); out=[]
    for k,sl in enumerate(find_objects(lab),1):
        if k==big or sz[k]<=12: continue
        yy,xx=np.nonzero(lab[sl]==k)
        out.append(MultiPoint(np.c_[xx+sl[1].start+b[0]+.5,yy+sl[0].start+b[1]+.5]).convex_hull)
    return out
def heal(regs,rounds=4):
    """Bridge islands by leaving out the smallest hole that borders each one."""
    for _ in range(rounds):
        isl=islands(regs)
        if not isl: break
        for g in isl:
            near=g.buffer(3); c=[(h.area,n,k) for n,r in enumerate(regs) for k,h in enumerate(r.holes) if h.intersects(near)]
            if c: _,n,k=min(c); del regs[n].holes[k]
    return regs
def build(i): return heal(raw(i))
