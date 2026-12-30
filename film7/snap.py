# one-frame snaps: a region changes far more between two frames than just before and just after, away from cuts
import json,subprocess,sys,numpy as np
P=json.load(open('run7/W/plan.json'))['shots']; T=[a*60 for a,_ in P]
r=subprocess.Popen(['ffmpeg','-v','error','-i',sys.argv[1],'-vf','scale=108:192','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE); p=None; D=[]
while len(b:=r.stdout.read(108*192*3))==108*192*3:
    f=np.frombuffer(b,np.uint8).reshape(192,108,3).astype(np.float32)
    if p is not None: D.append(np.abs(f-p).mean(2).reshape(16,12,9,12).mean((1,3)))
    p=f
D=np.array(D); R=[]
for n in range(2,len(D)-2):
    if any(-3<n+1-t<3 for t in T): continue
    s=D[n]-1.6*np.maximum.reduce([D[n-2],D[n-1],D[n+1],D[n+2]]); R.append((s.max(),n+1,[k for (a,k) in P if a*60<=n+1.01][-1],tuple(int(v) for v in np.unravel_index(s.argmax(),s.shape))))
w={}
for q in sorted(R,reverse=True):
    if q[2][0] in "j" or q[2] in("i4","i1") or q[3][0] in(12,13,14) or q[0]<14: continue
    if all(abs(q[1]-o)>6 for o in w): w[q[1]]=1; print("%.0f %d %s %s"%q,end=" | ")
