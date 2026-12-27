"""Pack a puppet into <id>.mask.webp (leather, 8-bit) and <id>.paint.webp (colour), and return its atlas entry."""
from kit import *
from PIL import Image
import json
def _np(img): return img.toarray(colorType=skia.kRGBA_8888_ColorType)
def _bleed(rgba,n=10):
    """Push colour outward so mipmaps never pull in black fringes."""
    im=Image.fromarray(rgba); base=Image.new("RGB",im.size,(60,26,12)); acc=im
    from PIL import ImageFilter
    for r in (2,5,11):
        b=im.filter(ImageFilter.GaussianBlur(r)); arr=np.array(b).astype(float); al=arr[...,3:4]/255; col=np.where(al>.004,arr[...,:3]/np.maximum(al,.004),0).clip(0,255)
        lay=Image.fromarray(np.concatenate([col,(al>.02)*255.],-1).astype("uint8")); acc=Image.alpha_composite(lay,acc)
    base.paste(acc,(0,0),acc); return base
def export(out,pid,parts,joints=None,scale=1.0,pad=24,maxw=2048,extra=None,quality=84):
    """parts: {name: [R,...]} each in its own local space (joint at 0,0 for limbs)."""
    items=[]
    for n,regs in parts.items():
        P=Puppet(regs); b=P.bounds(4); items.append((n,P,b,raster(P,scale,b),raster(P,scale,b,"paint")))
    items.sort(key=lambda q:-q[3].height()); W=min(maxw,max(max(i[3].width() for i in items)+2*pad,int(math.sqrt(sum((i[3].width()+pad)*(i[3].height()+pad) for i in items))*1.12)+2*pad))
    x=y=pad; row=0; pos={}
    for n,P,b,m,p in items:
        if x+m.width()+pad>W: x=pad; y+=row+pad; row=0
        pos[n]=(x,y); x+=m.width()+pad; row=max(row,m.height())
    H=y+row+pad; M=Image.new("L",(W,H),0); C=Image.new("RGBA",(W,H),(0,0,0,0)); meta={}
    for n,P,b,m,p in items:
        px,py=pos[n]; M.paste(Image.fromarray(_np(m)[...,3]),(px,py)); C.paste(Image.fromarray(_np(p)),(px,py)); meta[n]={"r":[px,py,m.width(),m.height()],"o":[round(b[0],1),round(b[1],1)]}
    M.save(f"{out}/{pid}.mask.webp",lossless=True,quality=100,method=6); C2=_bleed(np.array(C)); C2.save(f"{out}/{pid}.paint.webp",quality=quality,method=6)
    d={"id":pid,"s":scale,"w":W,"h":H,"order":list(parts.keys()),"parts":meta,"j":{k:[round(v[0],1),round(v[1],1)] for k,v in (joints or {}).items()}}
    if extra: d.update(extra)
    return d
