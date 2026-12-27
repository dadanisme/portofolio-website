"""The name, cut from leather, one part per letter, plus a horn rod."""
from kit import *

NAME="Ramdan"; SIZE=420

def nama(font):
    """Returns (parts, joints, extra atlas fields). Each joint is where its letter sits on the baseline."""
    gs=glyphs(NAME,font,SIZE,track=6); parts={}; at={}
    ramps=["red","gold","red","gold","red","gold"]
    for i,(ch,g) in enumerate(zip(NAME,gs)):
        x0,y0,x1,y1=g.bounds; cx=(x0+x1)/2; g=move(g,-cx,0)
        h=contour(g,9,"tratasan",.92)+contour(g,21.5,"bubukan",.86); core=g.buffer(-29.5)
        h+=pattern(core,m_star(25),margin=1)
        parts[f"l{i}"]=[R(g,ramps[i],h,bands=4,bw=7)]; at[f"l{i}"]=(cx,0)
    rod=stroke([(0,-60),(0,300),(0,760)],[5,10,13],n=6); parts["rod"]=[R(rod,"gold",[],bands=3,bw=2)]
    return parts, at, {"adv":round(max(g.bounds[2] for g in gs),1)}
