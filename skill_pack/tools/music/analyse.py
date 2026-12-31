"""analyse.py TRACK.mp3 ...  : key, tempo, and the seconds where the track LIFTS (jump in loudness, size of the jump, level after it). Put the best lift on your biggest hit."""
import sys,subprocess,numpy as np
SR=22050
K='C C# D Eb E F F# G Ab A Bb B'.split(); MJ=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]); MN=np.array([6.33,2.68,3.52,5.38,2.60,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,'f4')
    H=512; W=np.hanning(4096); n=(len(a)-4096)//H; X=np.abs(np.stack([np.fft.rfft(a[i*H:i*H+4096]*W) for i in range(n)])).astype('f4'); fr=np.fft.rfftfreq(4096,1/SR); dt=H/SR
    E=20*np.log10(np.sqrt((X**2).mean(1))+1e-4); fl=np.maximum(np.diff(np.log1p(X),axis=0),0).mean(1); fl=np.r_[0,fl]
    c=np.zeros(12); m=(fr>60)&(fr<2000); pc=(np.round(12*np.log2(fr[m]/261.63))%12).astype(int); s=X[:,m].mean(0); [c.__setitem__(p,c[p]+v) for p,v in zip(pc,s)]
    key=max(((np.corrcoef(np.roll(q,i),c)[0,1],K[i]+t) for i in range(12) for q,t in((MJ,''),(MN,'m'))))
    ac=fl-fl.mean(); r=np.correlate(ac,ac,'full')[len(ac)-1:]; L=np.arange(int(.33/dt),int(1.1/dt)); b=L[np.argmax(r[L]*np.exp(-.5*(np.log2(L*dt/.6)/.6)**2))]*dt
    w=int(4/dt); J=np.array([E[i:i+w].mean()-E[i-w//2:i].mean() if i>w and i<n-w else 0 for i in range(n)]); out=[]
    Z=J.copy()
    for _ in range(7):
        i=int(np.argmax(Z)); 
        k=i-15+int(np.argmax(fl[max(0,i-15):i+15])); out.append((round((k+4)*dt,2),round(float(J[i]),1),round(float(E[i:i+w].mean()),0))); Z[max(0,i-w):i+w]=0
    pk=E.max(); last=np.where(E>pk-14)[0][-1]*dt
    print(f.split('/')[-1][:-4],'key',key[1],'%.2f'%key[0],'beat %.3f (%.1f bpm)'%(b,60/b),'loud until %.1f of %.0f'%(last,len(a)/SR),'lifts',sorted(out))
