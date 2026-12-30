# picture exactly halfway between two rendered ones (optical flow both ways, the hidden side left out)
import cv2,numpy as np
cv2.setNumThreads(1)
D_=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); D_.setFinestScale(1)
gx=None
def rm(i,f,k): return cv2.remap(i,gx+f[...,0]*k,gy+f[...,1]*k,cv2.INTER_CUBIC if i.ndim==3 and i.shape[2]==3 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def mid(a,b):
    global gx,gy
    h,w=a.shape[:2]
    if gx is None or gx.shape!=(h,w): gx,gy=[v.astype(np.float32) for v in np.meshgrid(np.arange(w),np.arange(h))]
    p,q=[cv2.cvtColor(i,cv2.COLOR_BGR2GRAY) for i in(a,b)]
    F=D_.calc(p,q,None); B=D_.calc(q,p,None)
    f=rm(F,F,-.5); g=rm(B,B,-.5)            # flows as seen from the middle
    A,C=[x.astype(np.float32) for x in(rm(a,f,-.5),rm(b,g,-.5))]
    ea=np.linalg.norm(F+rm(B,F,1),axis=2); eb=np.linalg.norm(B+rm(F,B,1),axis=2)   # does it come back to where it left
    wa=np.exp(-rm(ea,f,-.5)/1.5)+.02; wb=np.exp(-rm(eb,g,-.5)/1.5)+.02; k=(wa/(wa+wb))[...,None]
    return np.clip(A*k+C*(1-k)+.5,0,255).astype(np.uint8)
def err(x,y):   # worst patch and the whole
    d=cv2.absdiff(x,y).max(2).astype(np.float32); d=cv2.resize(d,(d.shape[1]//24,d.shape[0]//24),interpolation=cv2.INTER_AREA); return float(np.sort(d.ravel())[-6:].mean()),float(d.mean())
def res(a,b):   # how much the two halves disagree once they are laid over each other, at half size: high = something is hidden, crossing or too quick
    a,b=[cv2.resize(i,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA) for i in(a,b)]; global gx,gy
    h,w=a.shape[:2]; o=globals().get('gx'),globals().get('gy'); gx,gy=[v.astype(np.float32) for v in np.meshgrid(np.arange(w),np.arange(h))]
    p,q=[cv2.cvtColor(i,cv2.COLOR_BGR2GRAY) for i in(a,b)]; F=D_.calc(p,q,None); B=D_.calc(q,p,None); f=rm(F,F,-.5); g=rm(B,B,-.5)
    d=cv2.absdiff(rm(a,f,-.5),rm(b,g,-.5)).max(2).astype(np.float32); d=cv2.resize(d,(w//12,h//12),interpolation=cv2.INTER_AREA); gx,gy=o; return float(np.sort(d.ravel())[-6:].mean())
def crisp(m,a,b):   # two pictures laid over each other come out softer than either: bring back just the detail that was lost
    z=lambda i:cv2.Laplacian(cv2.resize(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),None,fx=5/6,fy=5/6,interpolation=cv2.INTER_AREA),cv2.CV_32F).std()
    q=lambda k:np.clip(cv2.addWeighted(m,1+k,o,-k,0),0,255); o=cv2.GaussianBlur(m,(0,0),1.1); w=(z(a)+z(b))/2; s0=z(m); s1=z(q(.4)); return q(float(np.clip(.4*(w-s0)/max(1e-3,s1-s0),0,.6)))
