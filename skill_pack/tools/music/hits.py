"""hits.py TRACK.mp3 FROM TO : loudness of every second and the exact moments of the drum hits between two seconds"""
import sys,subprocess,numpy as np
f,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); SR=22050
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,'f4')
H=256; W=np.hanning(2048); n=(len(x)-2048)//H; X=np.abs(np.stack([np.fft.rfft(x[i*H:i*H+2048]*W) for i in range(n)])); fr=np.fft.rfftfreq(2048,1/SR); dt=H/SR
fl=np.r_[0,np.maximum(np.diff(np.log1p(4*X),axis=0),0).mean(1)]; lo=np.r_[0,np.maximum(np.diff(np.log1p(4*X[:,fr<160]),axis=0),0).mean(1)]
E=20*np.log10(np.sqrt((x[:len(x)//SR*SR].reshape(-1,SR)**2).mean(1))+1e-5); print('dB/s',' '.join('%.0f'%-v for v in E))
q=fl/fl.std()+lo/lo.std(); I=[]; Z=q.copy()
for _ in range(int((b-a)/2.2)): i=int(Z.argmax()); I.append(i); Z[max(0,i-int(.5/dt)):i+int(.5/dt)]=0
print('hits',' '.join('%.2f(%.0f)'%(a+i*dt+.06,q[i]) for i in sorted(I)))
