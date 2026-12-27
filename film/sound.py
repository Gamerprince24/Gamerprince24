"""Music + SFX synthesised from the voice timing, ducked under the narration -> work/mix.wav"""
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
B=S['sun']+.62   # blast
# ambience
babble(0,S['none']-.2,.05); babble(S['mayor'],S['nothing']-S['mayor'],.045); babble(S['lit'],S['power']-S['lit'],.06)
wind=lp(nz(E),500)*(.6+.4*np.sin(2*np.pi*.17*tt(E))); g=np.interp(np.arange(N)/SR,[0,S['came']-.3,S['came']+.5,S['invis'],S['imp'],S['lit'],E],[.012,.02,.11,.09,.07,.015,.012]); fx+=(norm(wind)[:N]*g)[:,None]
for i in range(9): put(fx,bell(R.choice([1900,2300,2800]),.25),i*.21+R.uniform(0,.1),.012,R.uniform(-.8,.8))
put(fx,whoosh(.5),S['red']-.3,.16); put(fx,fire(1.5),S['red']-.05,.3,-.2); put(fx,shimmer(.7),S['gold']-.05,.17); put(fx,zap(1.0),S['blue']-.02,.13,.2)
put(fx,whoosh(.3,900,300),S['me']-.25,.1); crowd_laugh(S['laugh']-.05,T['kid'][1]-S['laugh']+.15)
put(fx,whoosh(.4),S['mayor']-.3,.15); put(fx,shimmer(1.3),S['mayor']+.5,.2); put(fx,bell(196,2.4),S['mayor']+.55,.14)
put(fx,whoosh(.35),S['bully']-.25,.16); put(fx,boom(.7,150),S['bully']+.35,.28); put(fx,fire(1.4),S['bully']+.2,.4); put(fx,whoosh(.35),S['baker']-.25,.13); put(fx,zap(1.3),S['baker']+.05,.15)
put(fx,boom(3,80),S['came']+1.02,.75); put(fx,whoosh(1.1,1800,120),S['came']-.05,.32); scream(S['came']-.1,1.2); [step(S['came']+i*.07,.16) for i in range(16)]
put(fx,riser(2.0),S['stole']-.1,.16); [put(fx,whoosh(.5,500,3500),S['stole']+i*.17,.09,(-1)**i*.6) for i in range(13)]; put(fx,boom(1.4,70),T['gone'][1]-.1,.4)
for i in range(5): put(fx,norm(np.sin(2*np.pi*(900*tt(.12)-3000*tt(.12)**2))*np.exp(-tt(.12)*30)),S['dark']+.05+i*.13,.12,(-1)**i*.5)
put(fx,boom(1.6,60),S['next']-.1,.35); put(fx,whoosh(.9,150,900),S['reach']-.05,.22)
t=tt(3); hb=lambda a:[put(fx,boom(.35,75),a+d,g) for d,g in((0,.4),(.22,.28))]
[hb(S['stop']+.05+i*.95) for i in range(5)]; put(fx,norm(bp(nz(1.2),2500,6000)*(np.sin(2*np.pi*23*tt(1.2))>0))*env(int(1.2*SR),.1,.3),S['shake'],.05)
x=tt(3.2); put(fx,norm(np.sin(2*np.pi*(58*x+2*np.sin(2*np.pi*3.4*x)))+.35*np.sin(2*np.pi*174*x))*env(len(x),1,.5),S['invis']-.2,.24)
put(fx,crack(1.1),S['crack']+.02,.55); put(fx,boom(1.6,70),S['crack']+.05,.5); put(fx,crack(.6),S['crack']+.6,.3); put(fx,shimmer(.8),S['moon']+.1,.16); put(fx,bell(130.8,3),S['moon']+.1,.15)
put(fx,riser(B-S['moon']-.08),S['moon'],.34); put(fx,boom(4,120),B,1.0); put(fx,crack(1.5),B+.03,.5); put(fx,whoosh(1.8,3500,150),B,.4); put(fx,shimmer(1.8),B+.25,.22)
put(fx,whoosh(.7,200,900),S['imp']-.1,.2); put(fx,bell(784,1.6),S['smile']+.1,.1)
[put(fx,whoosh(.55,3000,500),S['back']-.2+i*.13,.09,(-1)**i*.6) for i in range(14)]; put(fx,shimmer(1.6,0),S['back'],.17); [put(fx,bell(f,1.2),S['lit']+i*.09,.07) for i,f in enumerate((523,659,784,1047,1319,1568))]
for i in range(26): put(fx,voicey(q:=R.uniform(.4,.9),R.uniform(200,420),i)*env(int(q*SR),.08,.4),S['lit']+R.uniform(-.1,1.2),.06,R.uniform(-.8,.8))
[put(fx,norm(bp(nz(.03),900,3800)*np.exp(-tt(.03)*160)),S['day']+R.uniform(0,2.2),R.uniform(.03,.09),R.uniform(-.8,.8)) for _ in range(150)]; [step(S['day']+i*np.pi/6.6,.2) for i in range(5)]; put(fx,bell(1047,2.4),S['see']+.45,.1)
thunder=lambda d: norm(lp(nz(d),260)*np.exp(-tt(d)*1.6)*(1+.8*np.sin(2*np.pi*5*tt(d)))+bp(nz(d),700,4000)*np.exp(-tt(d)*16)*1.4)
put(fx,thunder(2.6),S['came']+.15,.5,-.4); put(fx,thunder(2),S['came']+.75,.4,.5); put(fx,thunder(2.2),S['dark']+.5,.2); [put(fx,zap(.25),B+.15+i*.19,.12,(-1)**i*.6) for i in range(7)]
[put(fx,norm(np.sin(2*np.pi*(3100+900*np.sin(2*np.pi*17*tt(.13)))*tt(.13)))*env(int(.13*SR),.02,.06),a,.02,p) for a,p in((.5,-.6),(.7,-.5),(1.3,.2),(1.5,.4))]
[put(fx,whoosh(.45,250,900),S['day']+i*.48,.05,(-1)**i*.3) for i in range(5)]; put(fx,whoosh(1.6,120,700),S['strong'],.2)
# music: chord pads, bass, pulse and drums by section (A minor -> C major)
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
Am,F_,C_,G_=(57,60,64,69),(53,57,60,65),(48,55,60,64),(55,59,62,67)
chords(0,S['nothing']-.1,[C_,G_,Am,F_,C_,G_,F_],.2,1300,1,0,.27); chords(S['nothing']-.1,S['came']-.3,[(57,60,64)],.17,800)
chords(S['came']-.3,S['dark']-.1,[(45,52,57,60),(44,51,56,59),(41,48,53,56)],.4,900,1,.17); chords(S['dark']-.1,S['stop'],[(45,52,57,60),(46,53,58,61)],.26,650)
# silence on "And stopped", then the slow build
chords(S['missing'],S['crack'],[(45,57,64),(48,55,64,67)],.18,1000); chords(S['crack'],B-.12,[(53,57,60,65),(55,59,62,67)],.4,2200,1,.13)
chords(B,S['smile'],[(48,60,64,67,72),(53,60,65,69,72)],.62,3600,1,.17,.17); chords(S['smile'],S['back']-.2,[(57,60,64,72)],.24,1500); chords(S['back']-.2,S['power']-.1,[C_,G_,Am,F_],.4,2400,1,.34,.17); chords(S['power']-.1,E,[(53,57,60,69),(48,55,60,64,72)],.3,1500,1,0,.34)
def drums(a,b,st,g):
    for i,t0 in enumerate(np.arange(a,b,st)): put(mu,boom(.5,120) if i%2==0 else norm(bp(nz(.2),300,3500)*np.exp(-tt(.2)*22))*.6,t0,g)
drums(S['came']+1.02,T['gone'][1]-.2,.34,.3); drums(S['crack']+.1,B-.35,.2,.24); drums(B+.34,S['smile'],.34,.36); drums(S['back'],S['power']-.2,.34,.2)
ir=nz(1.8)*np.exp(-tt(1.8)*3.4); ir/=np.sqrt((ir**2).sum())
rev=lambda x,w: x+w*np.stack([fftconvolve(x[:,i],np.roll(ir,i*331))[:N] for i in(0,1)],1)
v,s=sf.read(W+'/voice.wav'); v=resample_poly(v,SR,s)[:N]; v=np.pad(v,(0,N-len(v))); v=v+.35*bp(v,2500,7000); v=np.tanh(norm(v)*1.5)/np.tanh(1.5)
for ln in('next','imp'): a,b=[int(q*SR) for q in T[ln]]; b=min(N,b+int(.05*SR)); q=v[a:b]; v[a:b]=norm(q+.5*np.roll(q,int(.012*SR))+.35*lp(q,240)*2)*.98; e=np.zeros(N); e[a:b]=v[a:b]; v=v+.16*fftconvolve(e,ir)[:N]
en=np.sqrt(lp(v**2,6).clip(0)); dk=1/(1+5.0*en); a,b=T['imp']; dk*=np.interp(np.arange(N)/SR,[a-.15,a,b,b+.25],[1,.4,.4,1]); mix=rev(mu,.35)*.62*(dk**1.25)[:,None]+rev(fx,.18)*.85*(dk**.7)[:,None]+v[:,None]*.82
mix[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]; mix=np.tanh(mix*1.05); mix*=.74/abs(mix).max(); sf.write(W+'/mix.wav',mix,SR)
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for k in('town','mayor','came','stole','stop','crack','sun','imp','lit','see'): a,b=[int(q*SR) for q in T[k]]; print(k,'voice %.1f dB, bed %.1f dB'%(r(v[a:b]*.82),r(mix[a:b]-v[a:b,None]*.82)))
