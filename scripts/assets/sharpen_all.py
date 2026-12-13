# Sharpen the old-site photos (720x480, from the slideshow GIF) with Real-ESRGAN x4plus.
# Works in small tiles so memory stays low. Originals live in <project>/photos-original/.
# Usage: sharpen_all.py [limit]
import os, sys, shutil, time, torch, numpy as np
from PIL import Image
from spandrel import ModelLoader
S='WORK'
R='./'
P=R+'public/photos/'; B=R+'photos-original/'
limit=int(sys.argv[1]) if len(sys.argv)>1 else 10**6
dev='mps' if torch.backends.mps.is_available() else 'cpu'
model=ModelLoader().load_from_file(S+'/sr-models/RealESRGAN_x4plus.pth').eval().to(dev)
T,PAD=160,12
def upscale(im):
    a=np.asarray(im).astype(np.float32)/255
    H,W=a.shape[:2]
    ap=np.pad(a,((PAD,PAD),(PAD,PAD),(0,0)),mode='reflect')
    out=np.zeros((H*4,W*4,3),np.float32)
    for y in range(0,H,T):
        for x in range(0,W,T):
            h=min(T,H-y); w=min(T,W-x)
            t=torch.from_numpy(ap[y:y+h+2*PAD,x:x+w+2*PAD].copy()).permute(2,0,1).unsqueeze(0).to(dev)
            with torch.no_grad(): o=model(t)
            o=o.squeeze(0).permute(1,2,0).clamp(0,1).cpu().numpy()
            out[y*4:(y+h)*4,x*4:(x+w)*4]=o[PAD*4:(PAD+h)*4,PAD*4:(PAD+w)*4]
            del t,o
            if dev=='mps': torch.mps.empty_cache()
    return Image.fromarray((out*255).round().astype(np.uint8))
jobs=[('floor',n) for n in range(1,122)]+[('party',n) for n in range(1,15)]
t0=time.time(); done=0; peak=0
for kind,n in jobs:
    if done>=limit: break
    name=f'{kind}-{n:03d}.webp'; src=f'{P}{kind}/{name}'; bak=f'{B}{kind}/{name}'
    os.makedirs(f'{B}{kind}/thumb',exist_ok=True)
    if not os.path.exists(bak):
        shutil.copy2(src,bak); shutil.copy2(f'{P}{kind}/thumb/{name}',f'{B}{kind}/thumb/{name}')
    if Image.open(src).size==(1200,800): continue        # already sharpened
    im=Image.open(bak).convert('RGB')
    if im.size!=(720,480): print('skip',name,im.size,flush=True); continue
    out=upscale(im).resize((1200,800),Image.LANCZOS)
    out.save(src,quality=82,method=6)
    out.resize((420,280),Image.LANCZOS).save(f'{P}{kind}/thumb/{name}',quality=74,method=6)
    done+=1
    if dev=='mps': peak=max(peak,torch.mps.driver_allocated_memory())
    if done%10==0 or done==1: print(done,name,round(time.time()-t0),'s','gpu MB',round(peak/1e6),flush=True)
print('finished',done,round(time.time()-t0),'s','gpu MB',round(peak/1e6),flush=True)
