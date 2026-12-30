"""Lays the acted takes out with their silences and the action between them, each voice in the space it speaks in. -> $WORK/voice.wav, timing.json, env.npy
Takes are takes/ID.mp3. A line with no take yet gets silence of a likely length, so that pictures can be tried first."""
import numpy as np,json,os,subprocess,soundfile as sf
from script import L,N
from scipy.signal import fftconvolve
W=os.environ.get('WORK','.'); SR=44100; D=os.environ.get('TAKES',os.path.dirname(os.path.abspath(__file__))+'/takes')+'/'
# pitch, tempo, loudness, extra. narr and niko are one throat: the hero's. Their takes all come from one recording (../film/qwen_same.py) and are not bent here: bending is what makes one voice two
FX=dict(narr=(1,1,.92,''),niko=(1,1,1.0,''),mira=(1,1.0,.95,''),theo=(1,1.06,1.0,''),lio=(1,1.0,.95,''),ylio=(1,1.05,.95,''),yniko=(1,1.05,1.0,''))
def room(y,sec,wet,seed=1,lp=4000):   # a space: noise that dies away
    n=int(SR*sec*1.6); r=np.random.default_rng(seed); i=r.normal(size=n)*np.exp(-np.arange(n)/SR*6.9/sec); k=np.exp(-np.arange(200)/SR*lp*2); i=fftconvolve(i,k/k.sum())[:n]; i[:int(.012*SR)]*=.2; i/=np.sqrt((i**2).sum()); w=fftconvolve(y,i); w[:len(y)]+=0; o=w*wet; o[:len(y)]+=y; return o
def take(k,who):
    if not os.path.exists(D+k+'.mp3'): return None
    p,te,vol,x=FX[who]; af='rubberband=pitch=%.3f:tempo=%.3f'%(p,te)
    if x=='dark': af+=',asplit[a][b];[b]rubberband=pitch=.5,lowpass=700,volume=.5[c];[a][c]amix=2:normalize=0,bass=g=3:f=130'
    if x=='ghost': af+=',asplit[a][b];[b]rubberband=pitch=1.5,highpass=900,adelay=60,volume=.13[c];[a][c]amix=2:normalize=0'
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+k+'.mp3','-filter_complex',af,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    e=np.convolve(abs(y),np.ones(900)/900,'same'); q=np.nonzero(e>.022*e.max())[0]; y=y[max(0,q[0]-3000):q[-1]+3500].copy(); y[:700]*=np.linspace(0,1,700); y[-2500:]*=np.linspace(1,0,2500)
    # a pause inside a line stays, but never longer than .44 s
    e=np.convolve(abs(y),np.ones(1200)/1200,'same')<.035*e.max(); out=[]; i=0
    while i<len(y):
        j=i
        while j<len(y) and e[j]==e[i]: j+=1
        out.append(y[i:j] if not e[i] or j-i<.44*SR else np.concatenate([y[i:i+int(.22*SR)],y[j-int(.22*SR):j]])); i=j
    y=np.concatenate(out); return y*.12*vol/np.sqrt((y[abs(y)>.05*abs(y).max()]**2).mean())
KEEP=json.load(open(os.environ['KEEP'])) if os.environ.get('KEEP') else {}   # the timing of pictures that are already made: new takes begin when the old ones did
def fit(k,y):   # said a little faster or slower where the old line was, never so much that it is heard; what is left over is a pause
    if y is None or k not in KEEP: return y
    q=len(y)/((KEEP[k][1]-KEEP[k][0]+.09)*SR); q=min(max(q,.93),1.16)
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','rubberband=tempo=%.5f'%q,'-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).astype(float)
def space(id):   # close beside you, a hill under the open sky, a street between houses
    if id[0]=='n': return .30,.03
    if id in('t1','k1','t2'): return .55,.10
    return .9,.045
TAIL={'@last':.9,'@open':.55,'@empty':.8,'@mems':.3,'@pull':.45,'@lio':.7,'@whole':.6}
if __name__=='__main__':
    T={}; t=0.; Y=[]; miss=[]
    for l in L:
        if KEEP and l[0][0]=='@': t=KEEP[l[0]][0]
        if l[0][0]=='@':   # a beat lasts as long as its pictures need, or as long as the storyteller does
            c=0.
            for id,words,_,m,off in N:
                if m!=l[0]: continue
                y=fit(id,take(id,'narr'))
                if y is None: miss.append(id); y=np.zeros(int(SR*(.4+.062*len(words))))
                t0=KEEP[id][0]-.03 if KEEP else t+(c+float(off) if isinstance(off,str) else off); assert t0>=t+c-.03,id; c=t0-t+len(y)/SR; T[id]=[round(t0+.03,3),round(t+c-.06,3)]; Y.append((t0,id,y))
            if KEEP: d=KEEP[l[0]][1]-KEEP[l[0]][0]; assert c<=d+.02,(l[0],c,d); T[l[0]]=KEEP[l[0]]; t+=d; continue
            d=max(l[1],c+TAIL.get(l[0],.35)) if c else l[1]; c and print(l[0],round(d,2),'words end',round(c,2)); T[l[0]]=[round(t,3),round(t+d,3)]; t+=d; continue
        id,who,words,_,gap=l; t=KEEP[id][0]-.03 if KEEP else t; y=fit(id,take(id,who))
        if y is None: miss.append(id); y=np.zeros(int(SR*(.4+.068*len(words))))
        T[id]=[round(t+.03,3),round(t+len(y)/SR-.06,3)]; Y.append((t,id,y)); t=KEEP[id][1]+.06+gap if KEEP else t+len(y)/SR+gap
    LEN=round(t+.4,2); LEN=KEEP.get('end',LEN); T['end']=LEN; dry=np.zeros(int(SR*(LEN+6))); wet=dry.copy()
    for t0,id,y in Y: o=int(t0*SR); dry[o:o+len(y)]+=y; w=room(y,*space(id)); wet[o:o+len(w)]+=w[:len(wet)-o]
    out=np.tanh(wet[:int(LEN*SR)]*1.5)/1.5; out*=.89/max(1e-9,abs(out).max()); h=SR//60; e=np.sqrt(np.convolve(dry[:int(LEN*SR)]**2,np.ones(h*2)/(h*2),'same')[::h])
    sf.write(W+'/voice.wav',out,SR); json.dump(T,open(W+'/timing.json','w')); np.save(W+'/env.npy',(e/max(1e-9,np.percentile(e[e>0] if (e>0).any() else e+1,93))).clip(0,1).astype(np.float32))
    print('length %.1f s, speech %.1f s, missing %s'%(LEN,sum(len(y) for _,_,y in Y)/SR,miss))
