"""Synth kit shared by the films: timing, mix buses, effects."""
import numpy as np,soundfile as sf,json,os
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
W=os.environ['WORK']; SR=48000; T=json.load(open(W+'/timing.json')); E=T['end']; N=int(E*SR); R=np.random.default_rng(1); S={k:v[0] for k,v in T.items() if k!='end'}
tt=lambda d: np.arange(int(d*SR))/SR
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2): return sosfilt(butter(o,a,'low',fs=SR,output='sos'),x)
def nz(d): return R.standard_normal(int(d*SR))
fx=np.zeros((N,2)); mu=np.zeros((N,2))
def put(b,x,t,g=1,pan=0):
    i=int(t*SR); x=x[max(0,-i):]; i=max(0,i); x=x[:N-i]
    if len(x): b[i:i+len(x),0]+=x*g*min(1,1-pan); b[i:i+len(x),1]+=x*g*min(1,1+pan)
def env(n,a,r): t=np.arange(n)/SR; d=n/SR; return np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)
def norm(x): return x/(abs(x).max()+1e-9)
def whoosh(d=.5,f0=300,f1=3000):   # swept noise
    n=nz(d); k=8; o=np.zeros_like(n); t=np.linspace(0,1,len(n))
    for i in range(k): f=f0*(f1/f0)**(i/(k-1)); o+=bp(n,f*.8,f*1.25)*np.exp(-((t-(i+.5)/k)/.14)**2)
    return norm(o)*np.sin(np.pi*t)**1.2
def boom(d=2.4,f=95): t=tt(d); return norm(np.tanh(2.2*np.sin(2*np.pi*(34*t+(f-34)/7*(1-np.exp(-7*t))))*np.exp(-t*1.9))+lp(nz(d),420)*np.exp(-t*3)*2.2)
def crack(d=.8): t=tt(d); g=np.zeros_like(t); [g.__iadd__((t>=a)*np.exp(-(t-a).clip(0)*70)*R.uniform(.4,1)) for a in np.sort(R.random(14))*d*.7]; return norm(bp(nz(d),500,5200)*g+lp(nz(d),180)*np.exp(-t*4)*3)
def fire(d): x=lp(nz(d),700)*.8; c=(R.random(int(d*SR))>.99975)*R.uniform(-1,1,int(d*SR)); return norm(x*(1+.5*np.sin(2*np.pi*7*tt(d)))+fftconvolve(c,np.exp(-tt(.02)*300),'same')*9)*env(int(d*SR),.12,.3)
def zap(d): t=tt(d); b=np.sign(np.sin(2*np.pi*98*t+3*np.sin(2*np.pi*31*t))); g=np.repeat(R.random(int(d*32)+2)>.42,SR//32)[:len(t)]; return norm(bp(b*.7+nz(d),1300,7800)*g)*env(len(t),.01,.1)
def bell(f,d=1.8): t=tt(d); return sum(np.sin(2*np.pi*f*m*t)*np.exp(-t*(2.2+m))/m for m in(1,2.01,3.02,4.2))
def shimmer(d=1.6,up=1): o=np.zeros(int((d+1.5)*SR)); fs=[523,659,784,988,1175,1319,1568,1976,2349]; fs=fs if up else fs[::-1]; [o.__setitem__(slice(int(i*d/9*SR),int(i*d/9*SR)+int(1.4*SR)),o[int(i*d/9*SR):int(i*d/9*SR)+int(1.4*SR)]+bell(f,1.4)) for i,f in enumerate(fs)]; return norm(o)
def riser(d): t=tt(d); f=90*(9**(t/d)); return norm((np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sin(2*np.pi*np.cumsum(f*1.5)/SR)+bp(nz(d),600,6000)*.8)*(t/d)**2.2)
def voicey(d,f,sy):   # wordless crowd voice: glottal buzz through vowel formants
    t=tt(d); p=f*(1+.05*np.sin(2*np.pi*5*t+sy)-.12*t/d); s=(np.cumsum(p)/SR%1)*2-1; return norm(bp(s,560,900)+.6*bp(s,1000,1500)+.2*bp(s,2300,2900))
def ha(f): return np.concatenate([voicey(.13,f*(1-.04*i),i)*env(int(.13*SR),.015,.09)*(1-.12*i) if j else np.zeros(int(.055*SR)) for i in range(5) for j in(1,0)])
def crowd_laugh(t,d): [put(fx,ha(R.uniform(140,330)),t+R.uniform(0,d),R.uniform(.05,.12),R.uniform(-.7,.7)) for _ in range(int(16*d))]
def babble(t,d,g): [put(fx,voicey(q:=R.uniform(.1,.24),R.uniform(110,280),i)*env(int(q*SR),.03,.07),t+R.uniform(0,d),g*R.uniform(.3,1),R.uniform(-.9,.9)) for i in range(int(20*d))]
def step(t,g=.2): put(fx,norm(lp(nz(.09),900)*np.exp(-tt(.09)*55)),t,g,R.uniform(-.3,.3))
def scream(t,d): [put(fx,voicey(q:=R.uniform(.35,.8),R.uniform(330,620),i)*env(int(q*SR),.04,.25),t+R.uniform(0,d),R.uniform(.05,.1),R.uniform(-.8,.8)) for i in range(int(14*d))]
thunder=lambda d: norm(lp(nz(d),260)*np.exp(-tt(d)*1.6)*(1+.8*np.sin(2*np.pi*5*tt(d)))+bp(nz(d),700,4000)*np.exp(-tt(d)*16)*1.4)
note=lambda m:440*2**((m-69)/12)
def pad(ch,d,br=1400):
    t=tt(d); o=np.zeros((len(t),2))
    for m in ch:
        for det,p in((-.07,0),(.07,1),(0,.5)): s=(note(m+det)*t+R.random())%1*2-1; o[:,0]+=s*(1-p); o[:,1]+=s*p
    return np.stack([lp(o[:,i],br) for i in(0,1)],1)*env(len(t),min(.35,d/3),min(.45,d/3))[:,None]/len(ch)
def chords(a,b,seq,g,br,bass=1,pulse=0,arp=0):
    L=(b-a)/len(seq)
    for i,c in enumerate(seq):
        s=int((a+i*L)*SR); p=pad(c,L+.3,br); e=min(N,s+len(p)); mu[s:e]+=p[:e-s]*g
        if bass: t=tt(L+.1); put(mu,(np.sin(2*np.pi*note(c[0]-12)*t)+.3*np.sin(4*np.pi*note(c[0]-12)*t))*env(len(t),.03,.2),a+i*L,g*.55)
        if pulse:
            for j in range(int(L/pulse)): t=tt(pulse*.9); put(mu,lp((note(c[0])*t%1*2-1),700)*np.exp(-t*9),a+i*L+j*pulse,g*.7)
        if arp:
            for j in range(int(L/arp)): put(mu,bell(note(c[j%len(c)]+12),.7),a+i*L+j*arp,g*.16,(-1)**j*.4)
def drums(a,b,st,g):
    for i,t0 in enumerate(np.arange(a,b,st)): put(mu,boom(.5,120) if i%2==0 else norm(bp(nz(.2),300,3500)*np.exp(-tt(.2)*22))*.6,t0,g)
ir=nz(1.8)*np.exp(-tt(1.8)*3.4); ir/=np.sqrt((ir**2).sum())
rev=lambda x,w: x+w*np.stack([fftconvolve(x[:,i],np.roll(ir,i*331))[:N] for i in(0,1)],1)
