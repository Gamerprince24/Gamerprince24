"""Lays the acted takes out with their silences and the action between them, each voice in the space it speaks in. -> $WORK/voice.wav, timing.json, env.npy
Takes are takes/ID.mp3. A line with no take yet gets silence of a likely length, so that pictures can be tried first."""
import numpy as np,json,os,subprocess,soundfile as sf
from script import L
from scipy.signal import fftconvolve
W=os.environ.get('WORK','.'); SR=44100; D=os.path.dirname(os.path.abspath(__file__))+'/takes/'
# pitch, tempo, loudness, extra
FX=dict(aeron=(1,1.04,1.0,''),lyra=(1.02,1.05,.95,''),angel=(.97,1.08,1.05,''),voice=(.90,.92,.95,'ghost'),sera=(.92,1.04,1.05,'dark'))
def room(y,sec,wet,seed=1,lp=4000):   # a space: noise that dies away
    n=int(SR*sec*1.6); r=np.random.default_rng(seed); i=r.normal(size=n)*np.exp(-np.arange(n)/SR*6.9/sec); k=np.exp(-np.arange(200)/SR*lp*2); i=fftconvolve(i,k/k.sum())[:n]; i[:int(.012*SR)]*=.2; i/=np.sqrt((i**2).sum()); w=fftconvolve(y,i); w[:len(y)]+=0; o=w*wet; o[:len(y)]+=y; return o
def take(k,who):
    if not os.path.exists(D+k+'.mp3'): return None
    p,te,vol,x=FX[who]; af='rubberband=pitch=%.3f:tempo=%.3f'%(p,te)
    if x=='dark': af+=',asplit[a][b];[b]rubberband=pitch=.5,lowpass=700,volume=.5[c];[a][c]amix=2:normalize=0,bass=g=3:f=130'
    if x=='ghost': af+=',asplit[a][b];[b]rubberband=pitch=1.5,highpass=900,adelay=60,volume=.13[c];[a][c]amix=2:normalize=0'
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+k+'.mp3','-filter_complex',af,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    e=np.convolve(abs(y),np.ones(900)/900,'same'); q=np.nonzero(e>.022*e.max())[0]; y=y[max(0,q[0]-3000):q[-1]+3500].copy(); y[:700]*=np.linspace(0,1,700); y[-2500:]*=np.linspace(1,0,2500)
    # a pause inside a line stays, but never longer than .55 s
    e=np.convolve(abs(y),np.ones(1200)/1200,'same')<.035*e.max(); out=[]; i=0
    while i<len(y):
        j=i
        while j<len(y) and e[j]==e[i]: j+=1
        out.append(y[i:j] if not e[i] or j-i<.55*SR else np.concatenate([y[i:i+int(.28*SR)],y[j-int(.27*SR):j]])); i=j
    y=np.concatenate(out); return y*.12*vol/np.sqrt((y[abs(y)>.05*abs(y).max()]**2).mean())
def space(id):   # where are we? village street, deep forest, inside his own head, a hall as tall as a mountain
    if id[0]=='s': return 4.2,.34
    if id=='u1': return 4.5,.85
    if id in('a2','a5','a7','k6','a11'): return 2.2,.20
    if id[0]=='l' or id in('k2','k3'): return .5,.05
    return 1.5,.11
if __name__=='__main__':
    T={}; t=0.; Y=[]; miss=[]
    for l in L:
        if l[0][0]=='@': T[l[0]]=[round(t,3),round(t+l[1],3)]; t+=l[1]; continue
        id,who,words,_,gap=l; y=take(id,who)
        if y is None: miss.append(id); y=np.zeros(int(SR*(.4+.068*len(words))))
        T[id]=[round(t+.03,3),round(t+len(y)/SR-.06,3)]; Y.append((t,id,y)); t+=len(y)/SR+gap
    LEN=round(t+.4,2); T['end']=LEN; dry=np.zeros(int(SR*(LEN+6))); wet=dry.copy()
    for t0,id,y in Y: o=int(t0*SR); dry[o:o+len(y)]+=y; w=room(y,*space(id)); wet[o:o+len(w)]+=w
    out=np.tanh(wet[:int(LEN*SR)]*1.5)/1.5; out*=.89/max(1e-9,abs(out).max()); h=SR//60; e=np.sqrt(np.convolve(dry[:int(LEN*SR)]**2,np.ones(h*2)/(h*2),'same')[::h])
    sf.write(W+'/voice.wav',out,SR); json.dump(T,open(W+'/timing.json','w')); np.save(W+'/env.npy',(e/max(1e-9,np.percentile(e[e>0] if (e>0).any() else e+1,93))).clip(0,1).astype(np.float32))
    print('length %.1f s, speech %.1f s, missing %s'%(LEN,sum(len(y) for _,_,y in Y)/SR,miss))
