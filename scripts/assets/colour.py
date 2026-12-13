# Colour versions of the poster-scan cut-out. Usage: colour.py <outdir>
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
S='WORK'
out=sys.argv[1]
src=Image.open(S+'/lady/lady-full.png').convert('RGBA')
A=np.asarray(src).astype(np.float32)/255
rgb=A[...,:3]; alpha=A[...,3]
H,W=alpha.shape
yy,xx=np.mgrid[0:H,0:W]

def to_hsv(c):
    r,g,b=c[...,0],c[...,1],c[...,2]
    mx=c.max(-1); mn=c.min(-1); d=mx-mn
    h=np.zeros_like(mx)
    m=d>1e-6
    rc=np.where(m,(mx-r)/np.where(m,d,1),0); gc=np.where(m,(mx-g)/np.where(m,d,1),0); bc=np.where(m,(mx-b)/np.where(m,d,1),0)
    h=np.where(mx==r,bc-gc,np.where(mx==g,2+rc-bc,4+gc-rc))
    h=(h/6)%1*360
    s=np.where(mx>1e-6,d/np.where(mx>1e-6,mx,1),0)
    return h,s,mx
def to_rgb(h,s,v):
    h6=(h%360)/60; i=np.floor(h6).astype(int)%6; f=h6-np.floor(h6)
    p=v*(1-s); q=v*(1-s*f); t=v*(1-s*(1-f))
    r=np.choose(i,[v,q,p,p,t,v]); g=np.choose(i,[t,v,v,q,p,p]); b=np.choose(i,[p,p,t,v,v,q])
    return np.stack([r,g,b],-1)
def ss(x,a,b):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def box(x0,y0,x1,y1,f=12):
    return ss(xx,x0-f,x0+f)*(1-ss(xx,x1-f,x1+f))*ss(yy,y0-f,y0+f)*(1-ss(yy,y1-f,y1+f))
def hwin(h,c,half,f=8):
    d=np.abs((h-c+180)%360-180); return 1-ss(d,half,half+f)

h,s,v=to_hsv(rgb)
lum=rgb@np.array([0.299,0.587,0.114],np.float32)

# --- trousers: flood from seeds over light, unsaturated pixels below the sash
warm=(hwin(h,25,30)>0.5)&(s>0.30)
ok=(alpha>0.5)&(lum>0.36)&~warm&(yy>925)
m=Image.fromarray((ok*255).astype(np.uint8)).copy()
for seed in [(300,1100),(600,1100),(700,1500),(200,1450),(900,1600),(560,1000),(250,1000)]:
    if m.getpixel(seed)==255: ImageDraw.floodfill(m,seed,128)
tr=(np.asarray(m)==128)
tr_img=Image.fromarray((tr*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.6))
trw=np.asarray(tr_img).astype(np.float32)/255*(yy>925)
Image.fromarray((trw*255).astype(np.uint8)).save(S+'/lady/trouser-mask.png')
print('trouser px',int(tr.sum()))

# --- colour classes
skinbox=np.clip(box(530,318,735,520)+box(160,140,330,315)+box(940,140,1115,315)+box(485,515,665,800)+box(235,1515,455,1700)+box(1015,1600,1135,1725),0,1)
facebox=np.clip(box(530,318,735,520)+box(485,515,665,800),0,1)
red=ss(s,0.28,0.42)*np.maximum(hwin(h,10,20),hwin(h,355,12))*(1-facebox)
sash=red*box(470,790,690,975)
skin=ss(s,0.08,0.16)*(1-ss(s,0.62,0.75))*ss(v,0.45,0.6)*hwin(h,24,20)*skinbox
hatbox=np.clip(box(355,165,825,520)-box(530,330,735,520),0,1)
hat=ss(s,0.06,0.14)*(1-ss(s,0.5,0.62))*ss(v,0.5,0.62)*hwin(h,35,18)*hatbox
blue=ss(s,0.22,0.36)*hwin(h,218,28)

def make(k,tint,glob):
    hh,sv,vv=h.copy(),s.copy(),v.copy()
    # reds: stripes, star, bows -> a little redder and richer; sash -> crimson and deeper
    w=red*k
    hh=np.where(w>0,((hh+180)%360-180)+w*(-6-((hh+180)%360-180))*0.55,hh)%360
    sv=np.clip(sv*(1+0.32*w),0,1); vv=vv*(1-0.05*w)
    w=sash*k
    hh=(((hh+180)%360-180)+w*(-7-((hh+180)%360-180))*0.8)%360
    sv=np.clip(sv*(1+0.30*w),0,1); vv=vv*(1-0.16*w)
    w=skin*k
    hh=(hh-2*w)%360; sv=np.clip(sv*(1+0.22*w)+0.04*w,0,1); vv=vv*(1-0.08*w)
    w=hat*k
    hh=(hh+2*w)%360; sv=np.clip(sv*(1+0.70*w)+0.04*w,0,1); vv=vv*(1-0.02*w)
    w=blue*k
    sv=np.clip(sv*(1+0.30*w),0,1); vv=vv*(1-0.05*w)
    sv=np.clip(sv*glob,0,1)
    c=to_rgb(hh,sv,vv)
    t=np.array(tint,np.float32)
    w=(trw*1.0)[...,None]
    c=c*(1-w)+c*t*w
    o=np.concatenate([np.clip(c,0,1),alpha[...,None]],-1)
    return Image.fromarray((o*255).round().astype(np.uint8),'RGBA')

variants={
  'rich':  (0.0,(1,1,1),1.35),
  'warm':  (0.6,(1.0,0.975,0.82),1.08),
  'club':  (1.0,(1.0,0.965,0.70),1.12),
  'bold':  (1.3,(1.0,0.95,0.58),1.25),
}
for name,(k,t,g) in variants.items():
    make(k,t,g).save(f'{out}/lady-{name}.png')
src.save(f'{out}/lady-scan.png')
