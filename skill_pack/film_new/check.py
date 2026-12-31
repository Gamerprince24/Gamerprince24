"""The checker: looks at every finished picture while the renderers work. check.py FRAMES N : flags broken, black, flat and jumping pictures (one frame that differs from both neighbours while they agree); ends when all N are seen"""
import cv2,os,sys,time,json,numpy as np
D,N=sys.argv[1],int(sys.argv[2]); g=lambda n:cv2.resize(cv2.imread(f'{D}/{n:05d}.jpg',cv2.IMREAD_REDUCED_COLOR_4),(81,144),interpolation=cv2.INTER_AREA).astype(np.float32); sh=lambda n:json.load(open(f'{D}/{n:05d}.json'))[0]; seen=np.zeros(N,bool); C={}
def pic(n):
    if n not in C: C[n]=(g(n),sh(n))
    return C[n]
def go():
    for n in np.flatnonzero(~seen):
        n=int(n); q=[m for m in(n-1,n,n+1) if 0<=m<N]
        if not all(os.path.exists(f'{D}/{m:05d}.jpg') for m in q): continue
        seen[n]=True
        try: P=[pic(m) for m in q]
        except Exception as e: print('BROKEN',n,str(e)[:80],flush=True); continue
        a,s=pic(n)
        if a.std()<4: print('FLAT',n,'%.1f'%a.mean(),flush=True)
        if len(P)==3 and P[0][1]==s==P[2][1]:
            d=min(np.abs(a-P[0][0]).mean(),np.abs(a-P[2][0]).mean()); o=np.abs(P[0][0]-P[2][0]).mean()
            if d>3 and d>1.6*o: print('JUMP',n,'%.1f %.1f'%(d,o),flush=True)
        [C.pop(k) for k in list(C) if len(C)>400 and k<n-60]
while not seen.all(): go(); print('seen',int(seen.sum()),'of',N,flush=True); seen.all() or time.sleep(25)
print('CHECKED',flush=True)
