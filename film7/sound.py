"""Score and every sound of ONE MORE NIGHT TOGETHER, made from nothing (no samples, no known tunes; with $MUSIC set, the licensed tracks of MUSIC.md instead of the made score), timed to timing.json and plan.json, ducked under the voices -> $WORK/mix.wav
One melody goes through the whole film: a piano hears it first, a guitar remembers it, strings run with it, and at midnight everybody plays it."""
import os,sys,json; D_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D_+'/../film3',D_+'/../film']
from kit import *
from scipy.signal import lfilter
_s=open(D_+'/../film5/sound.py').read(); TM=np.arange(N)/SR; exec(_s[_s.index('# ---- more hands'):_s.index('# ================================================================ air')])
PL=json.load(open(W+'/plan.json')); M_=PL['marks']; Q={n:a for a,n in PL['shots']}; Z={k:v[1] for k,v in T.items() if k!='end'}
MID,HIT,T27,BONK=M_['T_MID'],M_['HIT'],M_['T27'],M_['BONK']; CW=os.environ.get('CROWD',D_+'/takes/crowd'); ex=lambda d:env(int(d*SR),.02,.3)
# ---- players this film needed
def gtr(m,d=2.2,br=.5):   # a string let go
    p=int(SR/note(m)); n=int(d*SR); x=np.zeros(n); b=R.uniform(-1,1,p); b=np.convolve(np.r_[b,b],np.ones(5)/5,'same')[:p]; x[:p]=b-b.mean(); a=np.zeros(p+2); a[0]=1; a[p]=-.996*(1-br*.5); a[p+1]=-.996*br*.5; y=lfilter([1],a,x); return norm(y+.25*bp(y,90,240))*env(n,.002,.25)
def flute(m,d): t=tt(d); f=note(m)*(1+.005*np.sin(2*np.pi*5*t)*np.clip(t*3-.4,0,1)); return norm(cum(f)+.22*cum(2*f)+.08*cum(3*f)+.05*bp(nz(d),note(m)*.9,min(9000,note(m)*2.4)))*env(len(t),.05,min(.18,d/3))
def fid(m,d,br=3400): return lead(m,d,br)
def horn(m,d): t=tt(d); f=note(m)*(1+.003*np.sin(2*np.pi*4.8*t)); s=((np.cumsum(f)/SR)%1)*2-1+(((np.cumsum(f*1.003)/SR)%1)*2-1); b=np.interp(t,[0,.09,.25,d],[.2,1,.75,.6]); return norm(lp(np.tanh(s),900)*(1-b*.5)+lp(np.tanh(s*1.4),2600)*b*.7)*env(len(t),.045,min(.22,d/3))
def strs(ch,t0,d,g,br=1700,a=.5): x=pad(ch,d,br); n=len(x); x=x*(np.clip(np.arange(n)/SR/max(.02,a),0,1)**1.2)[:,None]; two(mu,x,t0,g)
def play(seq,t0,b,g,f,bus=None,pan=.08,k=1.05,oct=0):
    for m,n in seq:
        if m: put(mb if bus is None else bus,f(m+oct,max(.12,n*b*k)),t0,g*(1+.10*R.uniform(-1,1)),pan*(-1)**int(m))
        t0+=n*b
def shaker(a,b,st,g=.05): [put(mu,bp(nz(.07),5000,11000)*np.sin(np.pi*tt(.07)/.07)**2,q,g*(1 if i%2==0 else .55),.3) for i,q in enumerate(np.arange(a,b,st))]
def arpg(a,b,ch,st,g,pat=(0,2,3,4,3,2),f=gtr,oct=0):   # picked chords
    n=len(ch); L=(b-a)/n; k=0
    for q in np.arange(a,b-.02,st): c=ch[min(n-1,int((q-a)/L))]; i=int(round((q-a)/st)); put(mb,f(c[pat[i%len(pat)]%len(c)]+oct,1.8) if f is gtr else f(c[pat[i%len(pat)]%len(c)]+oct),q,g*(1.25 if i%len(pat)==0 else .8+.15*R.random()),.18*(-1)**i)
def tdrum(ts,g): [put(mu,norm(sn(120*(1-.2*tt(.3)),tt(.3))*np.exp(-tt(.3)*14)+.5*bp(nz(.3),900,5000)*np.exp(-tt(.3)*30)),q,g,-.1) for q in ts]   # a hand drum
def cymb(t,g=.3,d=3.): x=bp(nz(d),3500,14000)*np.exp(-tt(d)*1.7); put(mu,x/abs(x).max(),t,g,.15); put(mu,np.roll(x,771)/abs(x).max(),t,g,-.15)
def swell(t,d,g=.25): x=bp(nz(d),2500,12000)*(tt(d)/d)**2.6; put(mu,norm(x),t-d,g)
D1,Dm,G_,Bm_,A_,Em,Fs,GD=(38,50,57,62,66),(42,54,57,62,69),(43,50,59,62,67),(35,47,54,59,62),(33,45,57,61,64),(40,52,55,59,64),(42,54,57,61,66),(38,50,55,59,67)
A1=((69,1),(74,1.5),(76,.5),(78,1),(76,1),(74,1),(71,2),(71,1),(74,1.5),(76,.5),(78,1),(81,1.5),(78,.5),(76,2)); A2=((69,1),(74,1.5),(76,.5),(78,1),(79,1),(78,1),(74,2),(71,1),(74,1),(78,1),(76,1),(74,4)); CA=[D1,G_,Bm_,A_]; CB=[D1,G_,A_,D1]
pno=lambda m,d: piano(m,max(1.6,d+1.2)); box=lambda m,d: mbox(m,1.8)
# ================================================================ voices of the town
def load(k):
    try: x,s=sf.read(f'{CW}/{k}.mp3')
    except Exception: print('no crowd voice',k); return np.zeros(100)
    x=x if x.ndim==1 else x.mean(1); x=resample_poly(x,SR//1000,s//1000); e=np.nonzero(abs(x)>.04*abs(x).max())[0]; return norm(x[e[0]:e[-1]+1500])
VC={(v,n):load(f'c{v}_{n}') for v in range(5) for n in range(11)}
def shift(x,k): i=np.arange(0,len(x)-1,k); return np.interp(i,np.arange(len(x)),x)
def shout(n,t,g=.5):   # five voices make a town: each is heard near, and again from other mouths further off
    for v in range(5):
        x=VC[v,n]; put(fx,x,t+.012*v,g*.42,(-.5,.45,-.1,.7,-.75)[v])
        for j in range(6): k=R.uniform(.88,1.14); put(fx,far(shift(x,k),2600),t+R.uniform(.02,.13),g*.24,R.uniform(-.95,.95))
def crowdroar(t,d,g,a=.4): x=nz(d); q=tt(d); x=(bp(x,420,1100)+.7*bp(x,1200,2600))*(1+.25*sn(.9,q)+.2*sn(2.3,q)); [put(fx,norm(np.roll(x,i*7919))*env(len(q),a,min(1.2,d/2)),t,g,p) for i,p in enumerate((-.8,.8))]
def whee(t,g=.10): f=R.uniform(700,1300); d=R.uniform(.35,.7); P(norm(cum(f*(1+.6*np.sin(np.pi*tt(d)/d)))*(1+.3*sn(7,tt(d))))*env(int(d*SR),.05,.2),t,g*.35,R.uniform(-.8,.8))
def cheer(t,d,g=1.): crowdroar(t,d,.10*g); scream(t,d*.7); [whee(t+R.uniform(0,d*.8),.10*g) for _ in range(int(3*d))]; [P(norm(bp(nz(.05),900,4200))*np.exp(-tt(.05)*70),t+R.uniform(0,d),R.uniform(.02,.06)*g,R.uniform(-.9,.9)) for _ in range(int(45*d))]
def kids(a,b,n): [P(ha(R.uniform(420,600)),R.uniform(a,b),R.uniform(.05,.10),R.uniform(-.6,.6)) for _ in range(n)]
def crickets(a,b,g=.012): t=tt(b-a); [P(norm(sn(f,t)*np.clip(sn(17+i,t),0,1)*np.clip(sn(.9+.13*i,t)*3,0,1))*env(len(t),.4,.4),a,g,p) for i,(f,p) in enumerate(((4300,-.6),(4750,.5)))]
def wind_(a,b,g=.05): w=gale(b-a,160,620); two(fx,np.stack([w,np.roll(w,9001)],1),a,g)
def town(a,b,g=1.): babble(a,b-a,.030*g); crowdroar(a,b-a,.030*g,.3); [P(clink(R.uniform(900,2600),.5),q,.022*g,R.uniform(-.8,.8)) for q in np.arange(a+.2,b,.55)+R.uniform(0,.3,len(np.arange(a+.2,b,.55)))]; kids(a,b,int((b-a)*.7*g+.5))
def jig(a,b,g,lo=1500):   # the three on the bandstand, heard over the crowd
    s=(74,78,81,78,83,81,78,76,74,76,78,74,71,69,71,73); [put(fx,far(fid(m,.24),lo),q,g,.15) for q,m in zip(np.arange(a,b-.2,.25),s*30)]; [put(fx,far(taiko(95,.3),lo),q,g*1.5,-.1) for q in np.arange(a,b-.1,.5)]
def feet(a,b,st,g=.2,soft=0,p=0): [stonestep(q,g*R.uniform(.8,1.1),p+(-1)**i*.1) if not soft else P(norm(lp(nz(.12),900)*np.exp(-tt(.12)*32)+.35*bp(nz(.12),1800,5200)*np.exp(-tt(.12)*40)),q,g,p+(-1)**i*.1) for i,q in enumerate(np.arange(a,b,st))]
def paper(t,g=.12,d=.4): P(norm(bp(nz(d),2200,9000)*(R.random(int(d*SR))>.55)*np.sin(np.pi*tt(d)/d)*(.5+.5*sn(13,tt(d)))),t,g)
def shutter(t,g=.4): P(norm(bp(nz(.03),1500,8000)*np.exp(-tt(.03)*150)),t,g); P(norm(bp(nz(.05),900,6000)*np.exp(-tt(.05)*90)),t+.055,g*.8); P(clink(3100,.2),t+.01,g*.12); P(norm(cum(np.linspace(2500,9000,int(.5*SR))))*env(int(.5*SR),.1,.2),t+.18,.012)
def boing(t,g=.3): d=.55; q=tt(d); P(norm(cum(330*(1+.5*np.exp(-q*5)*np.sin(2*np.pi*17*q)))*np.exp(-q*6)),t,g); P(thud(180,.15),t,g*1.4)
def tbell(t,g=.5,f=110): P(sum(sn(f*m,tt(5.5))*np.exp(-tt(5.5)*k)*a for m,k,a in((.5,.5,.5),(1,.6,1),(1.19,.9,.7),(1.5,1.1,.5),(2,1.2,.7),(2.52,2.,.35),(3.01,2.6,.3),(4.1,4,.2)))/3.5,t,g); P(clink(f*8,.6),t,g*.12)
# ================================================================ fireworks: how big, how far, which side
BM_=[norm(boom(2.6,f)+.6*norm(lp(nz(2.6),900)*np.exp(-tt(2.6)*5))) for f in(58,70,84,100)]; CK=[norm(bp(nz(.35),700,6500)*np.exp(-tt(.35)*22)) for _ in range(4)]
FZ=[norm(fftconvolve((R.random(int(2.2*SR))>.9988)*R.uniform(.2,1,int(2.2*SR))*np.exp(-tt(2.2)*1.1)*np.clip(tt(2.2)*4,0,1),bp(nz(.03),2000,9000)*np.exp(-tt(.03)*190),'same')) for _ in range(4)]
def whist(d): q=tt(d); return norm(cum(np.interp(q,[0,d*.7,d],[900,2100,1500])*(1+.01*sn(31,q)))*.8+.6*bp(nz(d),1200,5200))*env(len(q),.05,.1)*np.linspace(.3,1,len(q))
for i,(t0,c,kind,R_,ln) in enumerate(PL['shells']):
    if t0>E-.1: continue
    p=float(np.clip(c[0]/85,-.85,.85)); near=t0>=MID-.01; k=(R_/40)*(1. if near else .32); talk_=any(v[0]-.1<t0<v[1]+.05 for n,v in T.items() if n!='end' and n[0]!='@'); k*=.6 if talk_ else 1
    if kind in('chrys','peony') and near and t0<MID+.09 and i%50: pass
    x=BM_[i%4]; P(x if near else far(x,700),t0+(.02 if near else .28),.62*k,p); near and P(CK[i%4],t0+.01,.30*k,p); kind in('willow','crackle','chrys','star','text','palm') and P(FZ[i%4],t0+(.35 if kind!='crackle' else .15),(.20 if kind!='crackle' else .34)*k,p*.7); ln>.3 and i%2==0 and P(whist(min(1.2,ln)),t0-min(1.2,ln),.050*k,p)
# ================================================================ 1. the empty place
o=Q['a1']; a2,a3,a4,a5,a6,a7=[Q[k] for k in('a2','a3','a4','a5','a6','a7')]
wind_(0,a4+.5,.05); town(0,a4+.6,.8); town(a2,a4,1.); jig(a2-.6,a4+.8,.05); jig(.2,a2-.6,.022,900); feet(a2,a2+2.9,.17,.10); kids(a2,a2+2.9,6); P(crackle(3.0,.997,3000,11000),a2,.07,.2); [P(clink(500,.3),a3+q,.05,-.3) for q in(.3,.9,1.6)]; P(creak(.4,200),a3+.5,.04); P(cloth(.4),a3+.2,.06)
wind_(a4,Q['b1'],.11); crickets(a4+1,Q['b1']-.2); crowdroar(a4,a7-a4,.010); [paper(a5+q,.07,.35) for q in(.3,1.2,2.4,3.5)]; P(cloth(.4),a6+.6,.08); P(creak(.4,170),a6+.7,.03); paper(a7+.2,.12,.5)
B_=.90; play(A1,.75,B_,.20,pno); play(tuple((m-12,n) for m,n in A1),.75,B_,.05,pno); [strs(c,.75+i*4*B_,4*B_+.5,.10,900,1.2) for i,c in enumerate(CA)]; [put(mb,piano(m,3.),.75+i*4*B_+j*2*B_,.10,-.2) for i,c in enumerate(CA) for j,m in enumerate((c[0],c[2]))]
strs((35,47,54,59),a6-.1,2.6,.10,700,.8); strs((31,43,50,58),a6+2.5,2.4,.09,650,.8); [put(mb,piano(m,3.4),a6+q,.17) for m,q in((71,.1),(69,1.2),(66,2.5),(67,3.6))]
P(shimmer(1.5),a7+.1,.10); P(aurahum(1.7,74),a7,.05); P(rev_(clink(2100,1.4)),a7+.2,.08); swell(Q['b1'],1.3,.16); P(whoosh(1.2,300,5200),Q['b1']-.7,.22)
# ================================================================ 2. the memories
b1,b2,b3,b4,b5,b6,b9,c1=[Q[k] for k in('b1','b2','b3','b4','b5','b6','b9','c1')]; yl,yn=S['yl'],S['yn']
g_=gale(c1-b1,300,1400); fx[int(b1*SR):int(b1*SR)+len(g_)]+=(g_*.035)[:,None]; [P(chirp(R.uniform(2600,4300),int(R.integers(2,5))),q,.030,R.uniform(-.8,.8)) for q in np.arange(b1+.2,c1-.3,.7)+R.uniform(0,.5,len(np.arange(b1+.2,c1-.3,.7)))]
feet(b1,b2-.1,.15,.10,1); feet(b1+.05,b2-.1,.17,.08,1,.3); kids(b1,b2,5); P(cloth(.3),b2+.3,.12); P(norm(cum(np.linspace(1500,500,int(.30*SR))))*ex(.30),b2+.32,.05); P(whoosh(.3,500,2600),b2+.3,.16); P(thud(95,.3),b2+.60,.45); P(norm(bp(nz(.4),900,5000))*np.exp(-tt(.4)*9),b2+.6,.16); [P(ha(R.uniform(430,600)),b2+q,.13,p) for q,p in((.95,-.4),(1.05,.4),(1.2,0),(1.55,.3),(1.8,-.3))]; P(cloth(.4),b2+1.2,.10)
P(cloth(.25),b3+.3,.12); P(pluck(86),b3+.60,.14); feet(b3+.72,b4,.14,.12,1); feet(b3+1.05,b4,.14,.12,1,-.3); P(voicey(.35,380,1)*env(int(.35*SR),.03,.1),b3+.95,.12); kids(b3+1.2,b4,3)
kids(b4,b4+1.1,3); shutter(b4+1.16,.42); [P(norm(bp(nz(.14),2500,8500))*np.sin(np.pi*tt(.14)/.14),b5+.05+i*.15,.055) for i in range(11)]; P(cloth(.3),b5+1.3,.05); P(norm(bp(nz(.4),2000,9500)*np.linspace(1,.2,int(.4*SR)))*ex(.4),b6+.10,.22); paper(b6+.5,.12,.5); P(cloth(.3),b6+.5,.07); [P(ha(R.uniform(420,600)),Z['yn']-.1+q,.15,p) for q,p in((.0,-.4),(.1,.4),(.3,0),(.6,.3),(.8,-.2))]
[P(norm(bp(nz(.07),500,3000))*np.exp(-tt(.07)*50),b9+q,.20) for q in(.45,.60,.75,.90)]; P(whoosh(.4,400,3000),b9+1.35,.18); kids(b9+1.5,c1,4)
BT=.46; L_=16*BT; CC=[D1,G_,Bm_,A_]; n_=max(1,int(round((b6-b1)/(4*BT)))); arpg(b1,b6,[CC[i%4] for i in range(n_)],BT/2,.115); play(A1,b1+.1,BT,.085,box,oct=12); play(A2,b1+.1+L_,BT,.060,flute,mu,oct=12); shaker(b1,b6-.2,BT/2,.030); tdrum(np.arange(b1+BT,b6-.1,BT*2),.08); [put(mu,pluck(m-12,.4),q,.07) for m,q in zip((62,66,69,74)*20,np.arange(b1+4*L_/8,b6-.1,BT))]; [strs(CC[i%4],b1+i*4*BT,4*BT+.3,.050,1100,.4) for i in range(n_)]
arpg(b6,yn-.1,[G_,A_,Bm_],.40,.075); strs(G_,b6,yn-b6,.055,900,.8); arpg(yn-.05,c1,[D1,G_,D1],BT/2,.12); play(((78,1),(79,1),(81,2),(86,3)),b9,.42,.10,box); strs((38,50,57,62,66,74),b9,c1-b9+.4,.11,1700,.8); two(mu,choir((62,66,69,74),c1-b9+.3,1,'u'),b9,.10); P(bell(1174,2.5),b9+1.4,.05); P(rev_(whoosh(.8,400,5200)),c1-.75,.16)
wind_(c1-.2,Q['d1']+.2,.09); crickets(c1,Q['d1']); paper(c1+.6,.07,.4); P(cloth(.3),c1+1.6,.06); [put(mb,piano(m,3.6),c1+q,.20) for m,q in((69,.25),(74,.80),(76,1.5),(78,1.85),(74,2.7))]; strs((38,45,57,62),c1,3.4,.08,800,1.); swell(Q['d1'],.9,.13)
# ================================================================ 3. one more celebration
d1,d2,d3,d4,d5,cel,d7,d8,d9,d10,d11=[Q[k] for k in('d1','d2_','d3','d4','d5','d6','d7','d8','d9','d10','d11')]; t1,k1,t2=S['t1'],S['k1'],S['t2']
town(d1,d10,1.5); feet(d1,d2,.37,.16); feet(d1+.1,d2,.36,.13,0,.3); jig(d1,d5,.03); jig(cel,d9,.045,2600)
b_=.40; FT=((74,.5),(76,.5),(78,1),(81,1),(78,.5),(81,.5),(83,1),(81,1),(78,.5),(76,.5),(74,1),(76,1),(78,1),(76,2)); FT2=((79,.5),(78,.5),(76,1),(74,1),(76,.5),(78,.5),(81,1),(86,1),(83,.5),(81,.5),(78,1),(76,1),(74,3))
def feast(a,b,g=1.):   # everybody who owns an instrument
    n=max(1,int(np.ceil((b-a)/(4*b_)))); [chords(a+i*4*b_,min(b,a+(i+1)*4*b_),[(D1,G_,Bm_,A_)[i%4]],.13*g,1500,pulse=b_) for i in range(n)]; hits(np.arange(a,b-.05,2*b_),.42*g,66); tdrum(np.arange(a+b_,b-.05,2*b_),.26*g); shaker(a,b,b_/2,.05*g); ost(a,b,(62,66,69,66),.10*g,b_/2,2200); [put(mu,stab(c,.4,2400),a+i*4*b_+q*b_,.22*g) for i,c in enumerate([(50,57,62,66),(55,59,62,67),(47,54,59,62),(57,61,64,69)]*4) for q in(1.5,2.5) if a+i*4*b_+q*b_<b-.2]
    q=a; k=0
    while q<b-.4: play([x for x in (FT if k%2==0 else FT2)],q,b_,.24*g,fid,mu) if q+16*b_*.75<b+.8 else play([(m,n) for m,n in FT[:8]],q,b_,.24*g,fid,mu); q+=12*b_ if 0 else sum(n for _,n in(FT if k%2==0 else FT2))*b_; k+=1
feast(d1,d5+.55,1.); cymb(d1,.16)
[P(clink(600+90*i,.25),d2+.4+.35*i,.05,-.3) for i in range(4)]; paper(d2+.3,.08); P(norm(cum(np.array([1,1.2,.9])[(tt(.45)*9).astype(int)%3]*420))*ex(.45),d2+1.0,.05); P(cloth(.3),d2+1.0,.14); feet(d2+1.,d2+1.45,.13,.2)
for a,th,go in((d3,M_['THROW1'],1.02),(d5,M_['THROW2'],0)): P(whoosh(.35,400,4200),th-.10,.34); P(cloth(.25),th-.12,.16); P(breath(.3,1200),th-.45,.08)
P(thud(210,.12),d3+1.02,.42,.4); P(clink(420,.3),d3+1.03,.10,.4); [P(thud(160,.08),d3+q,.14,.4) for q in(1.55,1.75,1.88)]; put(mu,horn(55,.3),d3+1.15,.18); put(mu,horn(54,.3),d3+1.45,.18); put(mu,horn(53,.7),d3+1.75,.18); [P(ha(q),d3+w_,.17,p) for q,w_,p in((240,1.25,-.3),(255,1.7,-.25))]; [P(ha(q),d4+w_,.15,p) for q,w_,p in((240,.02,-.3),(330,.3,-.4))]
P(rev_(norm(cum(np.linspace(500,1500,int(.45*SR))))*ex(.45)),d5+.15,.03); P(norm(cum(np.interp(tt(BONK-d5-.68),[0,.4*(BONK-d5-.68),BONK-d5-.68],[700,1700,600])))*ex(BONK-d5-.68),d5+.68,.05); boing(BONK,.46); P(shimmer(.7),BONK+.05,.05); [P(chirp(3000+300*i,2),BONK+.15+.16*i,.05,(-1)**i*.4) for i in range(4)]; P(ha(300),BONK+.45,.14,-.3)
[put(mb,pluck(m,.4),q,.16) for m,q in((50,t1+.05),(50,t1+.65),(57,Z['t1']+.02),(54,k1+.1),(57,k1+.5),(62,k1+.9),(66,k1+1.3),(69,t2-.10),(62,t2+.25),(66,t2+.6),(69,t2+.95))]; [P(ha(q),Z['t2']-.35+w_,.16,p) for q,w_,p in((250,0,-.3),(350,.1,.4),(260,.45,-.2),(345,.5,.3))]
feast(cel,d8+.2,.72); feast(d8+.2,d9+.2,.55); cymb(cel,.12); [P(norm(bp(nz(.05),900,4200))*np.exp(-tt(.05)*70),q,.09,(-1)**i*.5) for i,q in enumerate(np.arange(cel,d7,b_))]; feet(cel,d7,.238,.12)
P(water(1.7),d7,.05,.2); P(norm(bp(nz(1.7),1800,6500))*env(int(1.7*SR),.2,.4),d7,.035); [P(clink(q,.3),d7+w_,.06,.3) for q,w_ in((1500,.3),(1900,.8),(1650,1.3))]; kids(d7,d8,2); shutter(M_['SNAP'][1],.46)
strs(Bm_,d9-.2,1.6,.09,1000,.6); strs(G_,d9+1.2,1.8,.09,900,.6); play(((78,1),(76,1),(74,1),(71,2)),d9+.2,.55,.12,pno)
town(d10,Q['e1'],.45); paper(d10+.15,.13,.5); paper(d10+.65,.10,.4); P(shimmer(1.2),d10+1.1,.05); wind_(d11-.3,Q['e1']+.2,.07); P(cloth(.3),d11+.2,.06); [put(mb,piano(m,3.4),d10+q,.19) for m,q in((71,.1),(74,.7),(78,1.3),(76,2.3),(73,3.0))]; strs((43,50,59,62),d10,1.9,.09,900,.6); strs((45,52,57,61),d11-.1,2.0,.09,850,.6)
# ================================================================ 4. the unexpected visitor
e1,e2,e3,e4,e5,e6,e7,e8,e9,f1,f2,f3,f4,f5,f7,f8,f9=[Q[k] for k in('e1','e2','e3','e4','e5','e6','e7','e8','e9','f1','f2','f3','f4','f5','f7','f8','f9')]; k2=S['k2']; HS=k2-.45
town(e1,e7,.9); town(e7,e7+1,.2); jig(e1,e4,.018,900); jig(e5,e6,.015,800); feet(e1+.2,e3,.56,.17); feet(e6,e7,.54,.42); feet(e7,e8,.53,.26); wind_(e7-.3,f5+1,.10); crickets(e7,f5); feet(e8+.1,e8+.5,.4,.12,1); P(creak(.4,150),e8+.4,.03); P(cloth(.4),e8+1.2,.12); P(clink(2300,.2),e8+1.35,.04); paper(e9+.05,.18,.6)
P(rev_(shimmer(.7)),e4-.6,.07); kids(e4,e5,9); [P(chirp(R.uniform(2800,4000),3),e4+q,.04,.4) for q in(.2,.9,1.4)]; feet(e4,e5,.15,.10); P(whoosh(.6,3000,500),e5-.3,.10)
LB=.98; LC=[G_,A_,Bm_,Fs,G_,A_]; n_=(HS-e1)/len(LC); [strs(c,e1+i*n_,n_+.5,.07+.030*i,800+190*i,1.0) for i,c in enumerate(LC)]; [put(mb,piano(m,2.8),e1+i*n_+j*n_/4,.075+.008*i,(-1)**j*.15) for i,c in enumerate(LC) for j,m in enumerate((c[1],c[2],c[3],c[4]))]; play(A1,e1+.35,LB,.21,pno); play(tuple((m,n) for m,n in A1[7:]),e1+.35+8*LB,LB,.09,lead,mu,k=1.1,br=1500) if 0 else [put(mu,lead(m,n*LB*1.1,1500),e1+.35+LB*(8+w_),.085) for (m,n),w_ in zip(A1[7:],np.cumsum([0]+[n for _,n in A1[7:-1]]))]; play(((81,1),(86,1),(90,1)),e4+.1,.45,.08,box)
feet(HS-.25,HS+.05,.3,.20,1,.5); feet(k2-.42,k2-.2,.3,.22,1,.6)   # two steps in the grass
heart(f2+.25,.30); heart(f2+1.0,.34); P(sn(2637,tt(1.4))*env(int(1.4*SR),.6,.5),f2,.006); P(cloth(.3),f3+.1,.12); P(creak(.4,180),f3+.05,.06); P(breath(.4,1200),f3-.05,.07); [put(mb,piano(m,3.8),f4+q,.19) for m,q in((69,.05),(74,.9),(78,1.75))]; strs((38,50,57,62),f4+.4,f5-f4,.07,900,1.2)
feet(f5+.24,HIT-.05,.165,.26,1); P(cloth(.4),f5+.1,.16); P(breath(.4,1000),f5+.05,.10); P(thud(75,.35),HIT,.50); P(cloth(.6),HIT,.30); P(ha(235),HIT+.35,.12,-.2); feet(f7-.6,f7+.62,.16,.20,1,.5); P(thud(80,.3),M_['JOIN'],.42); P(cloth(.5),M_['JOIN'],.26); [P(ha(q),HIT+w_,.13,p) for q,w_,p in((250,2.5,.3),(240,3.0,-.2),(345,3.4,-.5),(215,3.9,.2),(255,5.6,.4),(238,6.1,-.3),(340,7.0,.2))]
strs((38,45,57,62,69),f5,HIT-f5+.1,.22,1900,HIT-f5); ost(f5+.15,HIT-.05,(50,54,57,62),.16,.13,1800); swell(HIT,1.5,.22); hits((HIT-.36,HIT-.18),.40,60)
H_=.60; hits((HIT,),.95,46); cymb(HIT,.26,3.5); P(bell(587,3),HIT,.06)
[strs(tuple(c)+(c[-1]+12,),HIT+i*4*H_,4*H_+.4,.25,2500,.10 if i==0 else .3) for i,c in enumerate([D1,G_,Bm_,A_])]; [put(mu,lead(m+0,n*H_*1.08,3000),HIT+H_*w_,.30,.1) for (m,n),w_ in zip(A1,np.cumsum([0]+[n for _,n in A1[:-1]]))]; [put(mu,lead(m-12,n*H_*1.08,1800),HIT+H_*w_,.16,-.2) for (m,n),w_ in zip(A1,np.cumsum([0]+[n for _,n in A1[:-1]]))]; two(mu,choir((57,62,66,69),4*H_*2,1,'o'),HIT,.24); two(mu,choir((59,62,66,71),4*H_*2,1,'o'),HIT+8*H_,.20); hits(HIT+np.arange(4,16,4)*H_,.36,50); arpg(HIT,HIT+16*H_,[D1,G_,Bm_,A_],H_/2,.10,f=lambda m,d=0:piano(m,1.6),oct=12)
# ================================================================ 5. the countdown
g1,g2,g3,p0,g4,ct,hn=Q['g1'],Q['g2'],Q['g3'],Q['p0'],Q['g4'],S['@count'],S['@hny']
wind_(f8,ct,.05); crickets(g1,g4,.008); crowdroar(g3-.5,g4-g3+.5,.018); paper(g1+1.0,.12,.4); P(thud(230,.1),g1+1.12,.10); [P(ha(q),g2+w_,.07,p) for q,w_,p in((240,.8,-.3),(340,1.4,.3),(255,2.4,-.5))]
g0_=HIT+16*H_; n_=(g4-g0_)/8; [strs(c,g0_+i*n_,n_+.5,.085+.012*i,1000+150*i,.8) for i,c in enumerate([D1,G_,Bm_,A_,G_,Dm,Em,A_])]; arpg(g0_,g4,[D1,G_,Bm_,A_,G_,Dm,Em,A_],.36,.085); play(A2,g0_+.2,n_/4,.15,pno); play(A1,g0_+.2+4*n_,n_/4,.13,pno); [put(mu,lead(m,n*n_/4*1.1,1800),g0_+.2+n_*4+n_/4*w_,.10) for (m,n),w_ in zip(A1,np.cumsum([0]+[n for _,n in A1[:-1]]))]
[tbell(g4+q,.55,f) for q,f in((.05,130.8),(.70,98),(1.35,110),(2.0,73.4))]; town(g4,ct,1.6); crowdroar(g4,ct-g4,.06); feet(g4,ct,.21,.10); strs((45,52,57,64),g4,ct-g4+.2,.14,1500,1.); swell(ct,1.6,.16)
for i in range(10):
    t=ct+i; shout(10-i,t+.02,.62+.035*i); hits((t,),.42+.05*i,56-1.5*i); i>=4 and hits((t+.5,),.25+.05*i,72); i>=7 and hits((t+.25,t+.75),.30+.05*i,86)
crowdroar(ct,10,.045); town(ct,hn,.6); P(thud(120,.2),M_['SNAP'][2]-.7,.15); shutter(M_['SNAP'][2],.40); P(boom(2.,60),ct+6.15,.45); P(aurahum(3.8,57),ct+6.15,.10); P(whoosh(.7,200,3800),ct+6.1,.30); [P(FZ[j%4],ct+5+j*.9,.10,(-1)**j*.5) for j in range(6)]
[strs(c,ct+i*2,2.3,.12+.035*i,1300+320*i,.4) for i,c in enumerate([(33,45,52,57,61),(33,47,54,57,62),(33,45,54,57,64),(33,47,55,59,66),(33,45,57,61,64,69)])]; ost(ct+2,hn-.06,(57,57,61,57,64,57,61,57),.10,.125,2100); ost(ct+6,hn-.06,(69,73,76,73),.13,.125,2900); P(riser(4.2),hn-4.2,.22); swell(MID,2.4,.30)
P(whist(MID-hn+.45),hn-.45,.18); shout(0,hn+.02,.95); [put(fx,x,hn+.05+.02*i,.46,p) for i,(x,p) in enumerate(((load('fniko'),-.25),(load('fmira'),.4),(load('ftheo'),-.5),(load('flio'),.2)))]; cheer(MID,S['o2']-MID+.4,1.5); [tbell(q,.42,f) for q,f in zip(np.arange(MID+.05,E-4.5,1.1),(146.8,110,130.8,98)*12)]
P(sub(3.4,95,22),MID,1.); P(thunder(3.),MID+.02,.40); P(boom(3.2,48),MID,1.0); P(shimmer(2.2),MID+.5,.16); P(shimmer(2.2),MID+1.3,.10)
F_=.50; FS=16*F_; f0=MID
def grand(t0,mel_,ch,b,g,dr=1.,top=1.):   # everybody
    w=np.cumsum([0]+[n for _,n in mel_[:-1]])
    for (m,n),q in zip(mel_,w): d=n*b*1.08; put(mu,horn(m-12,d),t0+q*b,.34*g,-.15); put(mu,lead(m,d,3800),t0+q*b,.30*g*top,.15); put(mu,horn(m,d),t0+q*b,.20*g,.1); put(mb,mbox(m+12,1.6),t0+q*b,.055*g)
    for i,c in enumerate(ch): q=t0+i*4*b; strs(tuple(c)+(c[-1]+12,),q,4*b+.4,.27*g,3000,.12); two(mu,choir(tuple(x for x in c[2:])+(c[-1]+12 if c[-1]<66 else c[-1]+3 if 0 else c[-1],),4*b+.3,1,'a'),q,.27*g); put(mu,stab(tuple(c),2*b,2600),q,.42*g)
    if dr: hits(np.arange(t0,t0+len(ch)*4*b-.05,2*b),.62*g*dr,50); hits(np.arange(t0+b,t0+len(ch)*4*b-.05,2*b),.38*g*dr,74); tdrum(np.arange(t0+b,t0+len(ch)*4*b-.05,2*b),.30*g*dr); shaker(t0,t0+len(ch)*4*b,b/2,.05*g*dr)
cymb(MID,.40,4.); grand(MID,A1,CA,F_,1.12); ost(MID,MID+FS,(62,66,69,74),.12,F_/2,2800); [cymb(MID+q*4*F_,.18,2.5) for q in(2,4)]
j1,j2,j3,j4=[Q[k] for k in('j1','j2','j3','j4')]; m0=MID+FS; fl=lambda c:c
strs(G_,m0,max(.3,j2-m0)/2+.3,.14,1500,.2); strs(A_,m0+(j2-m0)/2,(j2-m0)/2+.3,.16,1700,.3); [P(ha(q),Z['k3']-.1+w_,.17,p) for q,w_,p in((245,.0,-.3),(345,.08,.4),(255,.2,-.5),(225,.3,.2),(250,.6,-.2))]; cheer(j2-.5,3.5,.6); crowdroar(j2,j4-j2+2,.05); swell(j2,.8,.18)
PB=(T27-j2)/16; grand(j2,A2,CB,PB,.92,.8); two(mu,choir((62,66,69,74),4*PB,1,'a'),T27-4*PB,.20); cymb(j2,.24,3.); swell(T27,1.6,.24); cymb(T27,.34,4.); hits((T27,T27+.18),1.,42); P(sub(2.6,85,24),T27,.7); P(shimmer(2.),T27+.2,.14)
LB_=(j4-T27)/16; grand(T27,A1,CA,LB_,1.0,.9); cheer(T27,2.5,.6)
put(mu,stab((26,38,50,57,62,66,69,74),4.,3600),j4,.9); cymb(j4,.34,4.); hits((j4,j4+.2),1.,42); P(boom(2.6,50),j4,.55); two(mu,choir((50,57,62,66,69,74),E-j4,1,'a'),j4,.42); strs((38,50,57,62,66,74),j4,E-j4-.2,.24,2400,.1); [put(mb,piano(m,3.6),j4+q,.24) for m,q in((69,.9),(74,1.45),(76,2.2),(78,2.5),(86,3.5))]; [put(mb,mbox(m+12,2.),j4+q,.08) for m,q in((69,.9),(74,1.45),(76,2.2),(78,2.5),(86,3.5))]; P(shimmer(1.6),j4+.5,.10); cheer(j4,3.,.45)
# ================================================================ mix (the desk of Episode 1, with this film's silences)
HUSH=[((mu,mb),BONK-.02,S['t1']-.02,.10),((mu,mb),HS,f4+.02,.0),((fx,),HS+.05,S['m1']-.1,.62),((mu,mb,fx),MID-.10,MID-.004,.12)]
BIG=[HIT,M_['JOIN'],MID,MID+1.05,MID+2.35,MID+4.0,T27,j4,*[ct+i for i in range(10)]]
LOUD=([0,a4,b1,yl-.2,c1,d1,d5+.6,cel,d10,e1,k2-.4,f5,HIT+3.5,g1,p0,g4,S['o2']-.2,j2,j3],[1.1,1.3,1.2,1.5,1.4,1.4,1.0,1.7,1.4,1.4,1.0,1.2,1.7,1.5,1.5,1.4,1.7,1.9,2.])
m_=_s[_s.index("v,s=sf.read(W+'/voice.wav')"):]
i=m_.index('[hush(b,CRASH'); j=m_.index('BIG=['); m_=m_[:i]+'[hush(b,x,y,l) for bs,x,y,l in HUSH for b in bs]\n'+m_[j:]
i=m_.index('BIG=['); m_=m_[:i]+m_[m_.index('\n',i)+1:]
i=m_.index('loud=np.interp('); m_=m_[:i]+'loud=np.interp(TM,*LOUD); '+m_[m_.index('dk=1/',i):]
i=m_.index('dk=np.maximum(dk,.55*punch)'); m_=m_[:i]+'spk_=np.zeros(N); [spk_.__setitem__(slice(int((a-.05)*SR),int((b+.05)*SR)),1) for k,(a,b) in SPK]; punch*=1-.78*spk_; '+m_[i:]; assert 'd=7-' in m_; m_=m_.replace('d=7-','d=8.5-')   # a hit under a voice is felt, not in its way
# ---- the real orchestra: with $MUSIC set, the licensed tracks of MUSIC.md take over from the made score, except in the count to midnight
if os.environ.get('MUSIC'):
    import subprocess
    MS=os.environ['MUSIC']+'/'; CTM=S['@count']; HIT_=102.69-.05
    def song(name,a,t0,t1,fi=.05,fo=.8,k=1.,g=1.):   # second a of the track sounds at t0; it plays until t1, k times as fast, as loud as the score was there
        x=subprocess.run(['ffmpeg','-v','error','-ss','%.3f'%a,'-t','%.3f'%((t1-t0+fo)*k+.1),'-i',MS+name+'.mp3','-af','aresample=%d,asetrate=%d,aresample=%d'%(SR,round(SR*k),SR),'-f','f32le','-ac','2','-'],capture_output=True,check=True).stdout
        x=np.frombuffer(x,'f4').reshape(-1,2).astype(float)[:int((t1-t0+fo)*SR)]; n=len(x); i=int(t0*SR); x=x[:N-i]; n=len(x); assert n>.98*min((t1-t0+fo)*SR,N-i),(name,n/SR)
        q=tt(n/SR+.01)[:n]; x=x*(np.clip(q/fi,0,1)*np.clip((n/SR-q)/fo,0,1)**1.3)[:,None]; o=OLD[i:i+n]; x*=g*np.sqrt((o**2).mean()/(x**2).mean()); SONG[i:i+n]+=x; print('%-18s %6.1f-%6.1f  %.1f dB'%(name,t0,t0+n/SR,20*np.log10(np.sqrt((x**2).mean()))))
    PLACE='''
OLD=mu+mb*.66/.58; SONG=np.zeros_like(mu); own=((TM>CTM-1.5)&(TM<MID-.004)).astype(float); own=np.where(TM<CTM+.2,np.clip((TM-CTM+1.5)/1.7,0,1),own); mu*=own[:,None]; mb*=own[:,None]
song('amberlight',0,0,b1,.6,.9); song('glow',0,b1-.25,c1+.4,.3,2.4); song('wanderlust',0,cel-15.69,d10,.05,1.6,g=1.1); song('resolutions',0,d10-.1,HS,.8,.05,g=1.15)
song('resolutions',HIT_-(HIT-f4-.1),f4+.1,g4+1.0,1.8,1.6); song('where-stars-fall',220.57,MID,E,.004,.05,1.0071,g=1.1); mu+=SONG
'''
    i=m_.index("[hush(b,x,y,l)"); m_=m_[:i]+PLACE.lstrip()+m_[i:]
exec(m_)
