"""Score and every sound of THE SHADOW KING CHOSE ME, made from nothing here (no samples), timed to timing.json, ducked under the voices -> $WORK/mix.wav"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../film')
from synth import *
from scipy.ndimage import minimum_filter1d,uniform_filter1d
Z={k:v[1] for k,v in T.items() if k!='end'}; mb=np.zeros((N,2))   # mb: music box and piano, kept dry
LAND=S['landed']+.10; ROAR=LAND+1.55; GRAB=S['caught']-.16; HIT=S['blocked']-.10; CRACK=S['cracked']+.62; SHATTER=S['fell']+.34; BOOM=S['destroy']+.72; WHITE=S['exploded']+.06; STOPT=S['clock']+.10; PORT=S['king']-.15; LAST=S['again']+.52
sn=lambda f,t: np.sin(2*np.pi*f*t)
cum=lambda f: np.sin(2*np.pi*np.cumsum(f)/SR)
def P(x,t,g=1,pan=0): put(fx,x,t,g,pan)
def far(x,a=1400): return norm(lp(x,a))
# ---- things you can touch
def thud(f=70,d=.45): t=tt(d); return norm(np.sin(2*np.pi*(f*t+f*.6/18*(1-np.exp(-18*t))))*np.exp(-t*11)+lp(nz(d),500)*np.exp(-t*24)*1.5)
def clink(f=2600,d=.7): t=tt(d); return norm(sum(sn(f*m,t)*np.exp(-t*(7+3*m)) for m in(1,1.51,2.27,2.9)))
def cloth(d=.35): t=tt(d); return norm(bp(nz(d),700,4200)*np.sin(np.pi*t/d)**2*(.6+.4*sn(17,t)))
def stonestep(t,g=.2,p=0,heel=1): P(norm(lp(nz(.10),1500)*np.exp(-tt(.10)*60)+.5*bp(nz(.10),2500,6000)*np.exp(-tt(.10)*120)),t,g,p); heel and P(thud(95,.14),t,g*.5,p)
def plate(t,g=.3,p=0): P(thud(52,.40),t,g,p); [P(clink(f*R.uniform(.95,1.05),.35),t+.02+i*.03,g*.16,p) for i,f in enumerate((900,1370,2100))]   # an armoured foot
def splash(d=.5): t=tt(d); return norm(bp(nz(d),500,5000)*np.exp(-t*9)*(.5+.5*R.random(len(t))))
def water(d): t=tt(d); c=(R.random(len(t))>.9975)*R.uniform(.3,1,len(t)); b=sum(fftconvolve(np.roll(c,i*997)*(i%3==j%3 if 0 else 1),(sn(f+900*tt(.05),tt(.05))*np.exp(-tt(.05)*75)),'same') for i,(j,f) in enumerate(((0,520),(1,760),(2,1100)))); return norm(b*.7+bp(nz(d),900,5200)*3*.35)*env(len(t),.2,.3)
def tick(hi=1): t=tt(.12); return norm(sn(2300 if hi else 1700,t)*np.exp(-t*90)+bp(nz(.12),1800,6000)*np.exp(-t*160)*.8+sn(310,t)*np.exp(-t*50)*.6)
def tock(): t=tt(1.6); return norm(sum(sn(f,t)*np.exp(-t*(3+f/300)) for f in(68,143,221,390))+lp(nz(1.6),900)*np.exp(-t*30)*2)   # the great works locking
def creak(d,f=160): t=tt(d); p=f*(1+.5*t/d+.15*np.sin(2*np.pi*3*t)); g=(np.cumsum(p)/SR%1); return norm(bp(np.exp(-g*9)*R.uniform(.6,1,len(t)),300,2600))*env(len(t),.05,.12)
def shards(d=1.6,n=40,lo=1500,hi=6500): o=np.zeros(int((d+.5)*SR)); [o.__setitem__(slice(i:=int(d*SR*R.random()**2),i+int(.45*SR)),o[i:i+int(.45*SR)]+clink(R.uniform(lo,hi),.45)*R.uniform(.2,1)) for _ in range(n)]; return norm(o)
def rocks(d=1.6,n=26): o=np.zeros(int((d+.4)*SR)); [o.__setitem__(slice(i:=int(d*SR*R.random()**1.5),i+int(.3*SR)),o[i:i+int(.3*SR)]+thud(R.uniform(90,320),.3)*R.uniform(.15,1)) for _ in range(n)]; return norm(o)
def wing(d=.55): t=tt(d); return norm(lp(nz(d),420)*np.sin(np.pi*(t/d)**.6)**2*(1+.5*sn(23,t))+.35*bp(nz(d),700,2600)*np.sin(np.pi*t/d)**4)
def flock(d,n=60): o=np.zeros(int((d+.2)*SR)); [o.__setitem__(slice(i:=int(d*SR*R.random()**1.4),i+int(.07*SR)),o[i:i+int(.07*SR)]+bp(nz(.07),500,3200)*np.sin(np.pi*tt(.07)/.07)**2*R.uniform(.3,1)) for _ in range(n*3)]; return norm(o)
coo=lambda f=430: norm(cum(f*(1+.10*np.sin(np.pi*tt(.5)/.5)))*(1+.5*sn(26,tt(.5))))*env(int(.5*SR),.06,.18)
def whalesong(d=3.2,f=150): t=tt(d); g=f*(1+.55*np.sin(np.pi*t/d)**2-.2*t/d)*(1+.012*sn(5,t)); return norm(cum(g)+.35*cum(g*2)+.15*cum(g*3.01))*env(len(t),.5,.9)
def heart(t,g=.5): P(thud(48,.25),t,g); P(thud(42,.25),t+.17,g*.7)
def breath(d=.5,f=1100): t=tt(d); return norm(bp(nz(d),f*.6,f*1.9)*np.sin(np.pi*t/d)**1.5)
# ---- things you cannot
def sub(d=1.6,f0=90,f1=26): t=tt(d); return norm(cum(f1+(f0-f1)*np.exp(-t*4)))*env(len(t),.005,d*.6)
def rev_(x): return x[::-1].copy()
def suck(d=.9): return rev_(norm(bp(nz(d),200,6500)*np.exp(-tt(d)*5)+.6*sn(70,tt(d))*np.exp(-tt(d)*4)))   # air pulled in before a hit
def drone(d,f=41,g=1): t=tt(d); return norm(sum(sn(f*m*(1+.002*i),t+.3*i)*(1+.4*sn(.23+.11*i,t))/(1+i*.6) for i,m in enumerate((1,1.5,2.01,2.99,4.02)))+.35*lp(nz(d),170))*env(len(t),min(.8,d/3),min(.8,d/3))
def rumble(d): t=tt(d); return norm(lp(nz(d),90)*(1+.6*sn(2.7,t)+.3*sn(6.1,t)))*env(len(t),.4,.6)
def warp(d,f=180): t=tt(d); return norm(cum(f*(1+.35*sn(3.1,t)*np.exp(sn(.7,t))))*(.6+.4*sn(11,t))+.4*bp(nz(d),300,1500)*(1+sn(6,t)))*env(len(t),.15,.3)
def crackle(d,k=.9993,lo=1500,hi=8000): t=tt(d); c=(R.random(len(t))>k)*R.uniform(-1,1,len(t)); return norm(bp(fftconvolve(c,np.exp(-tt(.03)*170),'same')*R.uniform(.5,1,len(t)),lo,hi))*env(len(t),.05,.15)
def aurahum(d,m): t=tt(d); return norm(sum(sn(note(m+q)*(1+.003*sn(5+i,t)),t)/(1+i*.7) for i,q in enumerate((0,7,12,19,24)))*(1+.25*sn(6.5,t)))*env(len(t),.2,.4)
def growl(d,f=46,j=1): t=tt(d); p=f*(1+.10*sn(3.1,t)+.05*np.interp(t,np.linspace(0,d,int(d*30)+2),R.uniform(-1,1,int(d*30)+2))*j); s=np.tanh(4*((np.cumsum(p)/SR%1)*2-1+.8*((np.cumsum(p*1.507)/SR%1)*2-1))); s=s*(.6+.4*sn(27,t)); return norm(bp(s,90,420)+.7*bp(s,480,900)+.35*bp(s+nz(d)*.6,1100,2600))*env(len(t),.12,.3)
def roar(d=2.0): t=tt(d); q=np.interp(t,[0,.12,.6,d],[.55,1.35,1.1,.5]); a=growl(d,50)*1.0; s=np.tanh(5*(cum(92*q*(1+.08*sn(31,t)))+.8*cum(137*q)+.6*cum(211*q*(1+.1*sn(19,t))))); n=bp(nz(d),350,3800)*(.55+.45*sn(38,t)); x=bp(s,180,1300)+.6*a+.9*norm(n)*.8+.8*cum(38*q); return norm(np.tanh(1.6*norm(x)))*env(len(t),.05,.7)
def gale(d,lo=250,hi=1100): t=tt(d); a=bp(nz(d),lo,hi); return norm(a*(.55+.45*sn(.31,t))*(.7+.3*sn(1.1,t)))*env(len(t),.4,.5)
def choir(ch,d,g=1,v='a'):   # voices with no words
    t=tt(d); F={'a':((650,1),(1080,.6),(2650,.2)),'o':((400,1),(760,.6),(2400,.12)),'u':((310,1),(640,.25),(2300,.05))}[v]; o=np.zeros((len(t),2))
    for m in ch:
        for q in range(3): f=note(m)*(1+R.uniform(-.004,.004))*(1+.006*np.sin(2*np.pi*(4.6+.5*q)*t+q)); s=(np.cumsum(f)/SR+R.random())%1*2-1; s=sum(bp(s,c*.86,c*1.16)*k for c,k in F); o[:,q%2]+=s; o[:,1-q%2]+=.35*s
    return o/abs(o).max()*env(len(t),min(.5,d/3),min(.7,d/3))[:,None]*g
def two(b,x,t,g=1): i=int(t*SR); x=x[:N-i]; b[i:i+len(x)]+=x*g
# ---- players
def mbox(m,d=1.6): t=tt(d); f=note(m); return norm(sn(f,t)*np.exp(-t*3.2)+.45*sn(f*2.76,t)*np.exp(-t*9)+.2*sn(f*5.4,t)*np.exp(-t*20))
def piano(m,d=2.2): t=tt(d); f=note(m); return norm(sum(sn(f*k*(1+.0003*k*k),t)*np.exp(-t*(1.3+.6*k))/k**1.25 for k in range(1,8))+.02*lp(nz(d),2500)*np.exp(-t*60))*env(len(t),.003,.15)
def pluck(m,d=.5): t=tt(d); f=note(m); return norm((sn(f,t)+.5*sn(2*f,t)*np.exp(-t*9)+.25*sn(3*f,t)*np.exp(-t*16))*np.exp(-t*8))*env(len(t),.003,.08)
def stab(ch,d=.5,br=1700): t=tt(d); s=sum(((note(m)*(1+q*.004)*t)%1*2-1) for m in ch for q in(-1,0,1)); return norm(lp(np.tanh(s/len(ch)),br)*np.exp(-t*3.2))*env(len(t),.012,.12)   # brass and low strings together
def taiko(f=62,d=.9): t=tt(d); return norm(np.tanh(2*sn(1,f*t+f*.5/16*(1-np.exp(-16*t)))*np.exp(-t*6))+bp(nz(d),200,1500)*np.exp(-t*38)*.7)
def ost(a,b,ms,g,st=.15,br=1300):   # driving low strings
    for i,t0 in enumerate(np.arange(a,b-.05,st)): x=stab((ms[i%len(ms)],ms[i%len(ms)]+12),st*1.5,br); put(mu,x,t0,g*(1 if i%4==0 else .62),(-1)**i*.2)
def hits(ts,g=.8,f=62): [put(mu,taiko(f*(1 if i%2==0 else .84)),t0,g) for i,t0 in enumerate(ts)]
def tune(seq,t0,st,g,fn=mbox,pan=.15): [put(mb,fn(m),t0+i*st,g,(-1)**i*pan) for i,m in enumerate(seq) if m]
# ================================================================ the sounds, in story order
g=np.interp(np.arange(N)/SR,[0,S['red']-.2,S['red']+.6,STOPT,STOPT+.05,PORT-.05,PORT+.3,LAND,S['ignored'],HIT,S['light'],SHATTER,S['face'],S['future'],S['save'],BOOM,S['kill'],S['stood'],WHITE,WHITE+1.5,S['faded'],S['mirror'],LAST,E],[.03,.03,.16,.10,.008,.01,.16,.20,.10,.14,.05,.02,.02,.03,.08,.16,.06,.04,.18,.06,.04,.03,.0,.0]); w=gale(E); fx+=(w[:N]*g)[:,None]*np.array([1,.86]); w=gale(E,120,420); fx+=(np.roll(w,9000)[:N]*g)[:,None]*np.array([.8,1])
# the town, evening
babble(0,S['me']-.4,.05); P(far(water(S['red'])),0,.035,.1); [P(coo(f),a,.05,p) for a,f,p in((.7,430,.5),(4.9,400,.4),(6.6,440,-.4),(17.6,420,.5))]; [P(norm(cum(3000+900*np.sin(2*np.pi*(15+i%4)*tt(.13))))*env(int(.13*SR),.02,.06),a,.020,p) for i,(a,p) in enumerate(((.25,-.6),(.45,-.5),(1.5,.4),(1.72,.5),(7.3,-.4),(11.4,.5),(17.9,-.5)))]
P(flock(1.6),S['town']+.65,.16,.2); P(whalesong(3.4),1.0,.09,-.5); P(whalesong(3.0,170),12.6,.05,.5); P(whoosh(1.4,160,700),.05,.10); [P(tick(i%2),1.35+i*.5,.09,.1) for i in range(4)]; P(bell(131,3.4),1.42,.16); P(bell(196,3),2.0,.08); P(creak(1.0,120),1.6,.05,-.2); [stonestep(.2+i*.31,.06,R.uniform(-.7,.7)) for i in range(20)]
# the story told by candlelight
P(whoosh(.5,2200,180),S['chooses']-.25,.22); P(drone(S['mayor']-S['chooses']-.3,37),S['chooses']-.2,.17); P(growl(1.8,40),S['chooses']+.55,.20,.1); P(fire(6.5),S['chooses'],.03); P(wing(1.2),S['chooses']+.2,.16,-.4); P(boom(1.8,60),S['chooses']+1.15,.28); P(suck(.8),S['strong']-.78,.14); P(thud(60,.6),S['strong']+.05,.35); P(aurahum(1.7,57),S['strong']+.15,.08); P(crackle(1.4),S['takes']-.1,.10); P(warp(1.6,150),S['takes']+.1,.16); P(rev_(shimmer(.9,0)),S['takes']+.1,.13); P(growl(1.2,44),S['takes']+.7,.16); P(shimmer(1.3),S['takes']+(Z['takes']-S['takes'])*.52,.13); P(bell(262,2.4),S['takes']+1.9,.10)
# gold, red, blue
a=S['mayor']; P(suck(.45),a-.45,.12); P(shimmer(1.3),a+.05,.20); P(aurahum(1.7,60),a,.10); P(bell(523,2.2),a+.02,.13); P(whoosh(.9,300,1800),a+.05,.12); P(cloth(.4),a-.1,.08); P(flock(1.0,50),a+.42,.13,.3); [P(clink(R.uniform(2200,3400)),a+.4+i*.09,.05,(-1)**i*.5) for i in range(7)]
a=S['jake']; P(thud(120,.2),a+.10,.5); P(boom(1.4,120),a+.12,.55); P(fire(1.9),a+.10,.42); P(whoosh(.7,180,2600),a+.02,.30); P(crackle(1.3,.9990,900,5000),a+.2,.14,.2); P(crackle(.5,.996,2500,9000),a+.31,.12,-.3); babble(a+.9,.9,.10)
a=S['baker']; [P(zap(q),a+t0,.14,p) for t0,q,p in((-.1,.18,-.4),(.25,.30,.4),(.75,.20,-.2),(1.1,.34,.3))]; P(aurahum(1.7,64),a,.06); [P(thud(170,.12),a+.35+i*.22,.10,(-1)**i*.4) for i in range(5)]; P(bell(784,1.0),a+1.55,.08)
# nothing at all, then the laughing
P(cloth(.5),S['me']-.15,.07); P(breath(.7,900),S['me']+.35,.06); P(cloth(.35),S['nothing']-.15,.09); P(norm(cum(700*np.exp(-tt(.45)*4)+90))*env(int(.45*SR),.01,.2),S['nothing']+.42,.09); crowd_laugh(S['laughed']-.05,3.0); crowd_laugh(S['kid']-.2,1.6); P(cloth(.3),S['kid']+.2,.10); [stonestep(S['kid']+.2+i*.22,.14,-.3) for i in range(3)]; P(drone(1.3,55),Z['kid']-.2,.05)
# the sky turns
P(drone(STOPT-S['then'],36.7),S['then']-.1,.20); P(rumble(4.0),S['then'],.30); P(suck(1.1),S['red']-1.0,.26); P(boom(2.6,70),S['red']+.1,.50); P(warp(2.2,95),S['red']+.1,.17); P(thunder(2.6),S['red']+.75,.38,-.5); P(flock(1.5,90),S['red']+.1,.20,.3); scream(S['red']+.5,.8); P(whoosh(1.6,200,1400),S['red'],.24)
a=S['clock']-.3; [P(tick(i%2),a-.55+i*.31,.26,.1) for i in range(3)]; P(tock(),STOPT,.75); P(creak(.35,300),STOPT-.02,.25); P(sub(1.7),STOPT,.55); [heart(STOPT+.75+i*.62,.24+.05*i) for i in range(2)]   # and then nothing: two heartbeats
# the ring opens
P(suck(.8),PORT-.8,.40); P(boom(3.0,85),PORT,.72); P(rumble(LAND-PORT+.3),PORT,.42); P(warp(LAND-PORT,72),PORT,.24); P(drone(LAND-PORT,34),PORT,.32); P(creak(1.7,60),PORT+.2,.13,-.4); P(creak(1.4,48),PORT+1.0,.12,.4); [P(thunder(2.0),PORT+q,.40,p) for q,p in((.45,.6),(1.35,-.6),(2.0,.2))]; [P(zap(.22),PORT+q,.12,p) for q,p in((.45,.6),(1.35,-.6),(2.0,.2),(2.35,-.4))]; [P(far(wing(.9)),PORT+.6+.5*i,.10,(-1)**i*.6) for i in range(4)]; two(fx,choir((38,45,50,51),LAND-PORT+.1,1,'o'),PORT,.20)
P(rev_(whoosh(1.0,140,3600)),LAND-.98,.50); P(far(roar(1.0),1800),LAND-.95,.22); P(riser(.9),LAND-.9,.28)
P(sub(2.6,110,22),LAND,1.0); P(boom(3.4,120),LAND,1.0); P(crack(1.3),LAND+.01,.60); P(rocks(2.2,40),LAND+.18,.42); P(whoosh(1.7,3000,110),LAND+.03,.50); P(thunder(3.0),LAND+.1,.45); P(shards(1.4,24,900,3000),LAND+.25,.10); scream(LAND+.15,1.0)
P(growl(1.0,38),LAND+.55,.34); P(wing(.55),ROAR-.52,.55,-.4); P(wing(.55),ROAR-.44,.55,.4); [P(norm(cum(f*np.exp(-tt(.5)*1.4))*np.exp(-tt(.5)*7)),LAND+.72+i*.03,.10,(-1)**i*.4) for i,f in enumerate((820,1100,960,1260))]
P(suck(.4),ROAR-.38,.30); P(roar(1.9),ROAR,.62); P(roar(1.6),ROAR+.06,.24,.7); P(growl(2.4,31),ROAR,.28,-.5); P(boom(2.4,80),ROAR,.55); P(whoosh(1.7,240,2400),ROAR+.05,.35); P(shards(1.3,22),ROAR+.35,.10,.5); scream(ROAR+.5,1.7); [stonestep(ROAR+1.3+i*.07+R.uniform(0,.03),.16,R.uniform(-.8,.8)) for i in range(26)]
a=ROAR+1.45; P(rev_(flock(1.0,120)),a-.1,.24); P(warp(1.3,130),a,.20); P(growl(1.1,44),a+.1,.26); P(suck(.7),a+.05,.25); P(boom(1.4,70),S['ignored']-.65,.32)
# iron feet
for k,ts in(('ignored',(-.1,.42,.94,1.46)),('ignored2',(-.05,.45,.95,1.42)),('walked',(0,.52,1.04,1.56))): [plate(S[k]+q,.46+.10*(k=='walked'),(-1)**i*.15) for i,q in enumerate(ts)]
P(breath(1.0,420),S['ignored']+1.35,.12); P(aurahum(.8,59),S['ignored'],.04); P(fire(.7),S['ignored2'],.06); P(growl(1.0,36),S['ignored2']+1.1,.12); P(rumble(S['ran']-S['ignored']),S['ignored'],.16); [heart(S['walked']+.9+i*.55,.28+.05*i) for i in range(4)]; P(thud(44,.8),Z['walked']+.10,.5); P(cloth(.6),Z['walked']+.2,.10); P(breath(1.2,380),S['finally']-.65,.18); P(drone(S['ran']-S['finally']+.2,33),S['finally']-.3,.26); P(growl(.9,34),Z['finally'],.12); P(zap(.2),S['found'],.06); P(breath(.4,1500),Z['found']+.1,.12)
# run
a=S['ran']; [stonestep(a-.1+i*.165,.32,(-1)**i*.15) for i in range(int((GRAB-a+.1)/.165))]; [P(breath(.2,1400),a+.05+i*.33,.09) for i in range(5)]; P(cloth(1.7),a,.13); P(growl(1.6,42),a+.35,.26,.3); P(rocks(1.4,16),a+.4,.16,-.3); P(creak(1.2,75),a+.6,.14); P(suck(.6),GRAB-.58,.34)
P(boom(1.8,95),GRAB,.72); P(rocks(1.2,26),GRAB,.38); P(crack(.7),GRAB+.02,.36); P(whoosh(.7,300,1500),GRAB+.2,.22); P(cloth(.7),GRAB+.1,.20); P(growl(1.2,36),GRAB+.35,.26); P(creak(1.6,52),S['why']-.2,.12); P(growl(1.5,33),S['why']+.4,.12); P(crackle(1.6),S['why'],.05)
# the clash
a=S['punched']-.15; P(thud(80,.3),a+.35,.40); P(cloth(.4),a+.1,.14); P(crackle(1.0,.998,600,6000),a+.05,.24); P(warp(1.1,110),a,.22); P(growl(.9,48),a+.1,.35,.3); P(riser(1.0),HIT-1.02,.34); plate(a+.75,.5,.3); plate(a+.98,.6,.2); P(rev_(whoosh(.5,160,4200)),HIT-.50,.60)
P(sub(2.0,130,28),HIT,1.0); P(boom(2.8,150),HIT,.95); P(crack(.9),HIT,.70); P(clink(420,1.6),HIT,.45); P(clink(690,1.4),HIT+.01,.30); P(shards(1.4,36,2500,8000),HIT+.03,.20); P(whoosh(1.4,3800,130),HIT+.03,.45); P(rocks(1.6,34),HIT+.12,.34); P(creak(1.0,140),HIT+.1,.20); P(crackle(1.2,.998),HIT+.05,.16); P(aurahum(1.1,69),HIT+.05,.10)
a=S['cracked']-.62; P(whoosh(.3,400,3200),a-.02,.26); P(clink(520,1.0),a+.22,.40); P(thud(90,.4),a+.22,.60); P(growl(.6,60),a+.3,.24)
P(crack(.35),CRACK,.55); P(clink(3300),CRACK,.26); [P(crack(.22),CRACK+q,.30) for q in(.22,.40,.66,.95,1.25)]; P(crackle(3.0,.9992),CRACK,.08); P(aurahum(2.2,74),S['light']-.1,.12); P(rev_(shimmer(1.6)),S['light']+.1,.14); P(riser(1.1),SHATTER-1.12,.26); P(suck(.7),SHATTER-.7,.34)
P(sub(2.4,100,24),SHATTER,.80); P(boom(2.4,110),SHATTER,.55); P(shards(2.8,90),SHATTER,.50); P(shards(2.4,50,900,3500),SHATTER+.05,.30,.5); P(crack(.8),SHATTER,.42); P(shimmer(1.8,0),SHATTER+.1,.14); [P(clink(f,.9),SHATTER+q,.20,p) for q,f,p in((1.0,820,-.4),(1.22,1180,.4),(1.5,640,.1),(1.62,1500,-.2))]
# my own face
heart(S['face']-.45,.35); [heart(S['face']+.75+i*.72,.30) for i in range(5)]; P(breath(.8,800),Z['face']+.1,.10); P(clink(1250,1.8),S['cross']+.02,.13); P(clink(1250,1.8),S['cross']+.76,.13); P(cloth(.3),S['cross']-.1,.06); P(breath(.7,520),S['imyou']-.6,.12)
P(rev_(whoosh(1.0,200,2600)),S['future']-.95,.24); P(whoosh(.6,2400,200),S['future']-.12,.26); P(aurahum(1.7,62),S['future'],.13); P(shimmer(1.2),S['future']+.2,.12)
a=S['save']; [P(whoosh(.5,2600,200),a+q,.20,p) for q,p in((.0,-.6),(.38,.5),(.8,-.2))]; [P(boom(1.0,80),a+q,.30,p) for q,p in((.42,-.6),(.80,.5),(1.2,-.2))]; P(fire(1.9),a,.16); scream(a+.2,1.0); P(suck(.8),BOOM-.80,.44); P(riser(1.0),BOOM-1.0,.28); P(warp(.9,85),BOOM-.85,.2)
P(sub(3.0,120,20),BOOM,1.0); P(boom(3.6,130),BOOM,1.0); P(thunder(3.2),BOOM+.02,.60); P(crack(1.6),BOOM+.05,.60); P(whoosh(2.2,3400,90),BOOM+.03,.55); P(rocks(2.6,60),BOOM+.3,.42); P(bell(82,4),BOOM+.55,.26); P(shards(2.0,40),BOOM+.35,.16)
P(fire(3.2),S['dies']-.2,.16); P(gale(3.6,180,700),S['dies']-.5,.16); P(creak(1.2,70),S['dies']+.3,.10,-.5); P(rocks(1.0,8),S['dies']+1.3,.14,.5); P(breath(.9,600),S['dies']+1.1,.08)
# the blade, the question
a=S['kill']; P(warp(1.6,140),a,.14); P(crackle(3.2,.9992),a,.10); P(rev_(clink(740,1.5)),a+.1,.20); P(clink(2050,1.6),a+1.5,.18); P(drone(4.2,39),a-.2,.20); plate(a+2.0,.34); [heart(a+.4+i*.60,.26) for i in range(6)]; P(suck(.6),Z['kill']-.45,.14); [P(breath(.28,1500),S['shook']-.1+i*.36,.07) for i in range(3)]; P(cloth(.7),S['shook'],.08)
P(norm(cum(1500*np.exp(-tt(.35)*3)+500))*np.exp(-tt(.35)*16),Z['crying']+.62,.12); P(breath(1.0,480),Z['crying']+.15,.09); P(clink(1900,1.0),S['stopped']+.8,.07); P(crackle(2.4,.9994),S['stopped'],.05); P(breath(.8,520),Z['stopped']+.02,.09); P(aurahum(2.4,58),S['lives'],.05); P(warp(2.2,120),S['loop'],.09); [P(tick(i%2),S['loop']+.2+i*.42,.11,(-1)**i*.5) for i in range(6)]; P(rev_(tock()),Z['loop']-1.2,.10)
# given away
stonestep(S['stood']-.05,.30); P(cloth(.4),S['stood']-.1,.12); P(aurahum(4.2,57),S['stood'],.10); P(crackle(3.2,.9992),S['keep'],.05); [P(wing(.4),S['keep']+q,.10) for q in(.2,.9)]; P(aurahum(2.0,69),S['give']-.1,.13); P(riser(1.9),WHITE-1.92,.42); P(suck(1.0),WHITE-1.0,.50)
P(sub(3.4,140,24),WHITE,1.0); P(boom(3.6,140),WHITE,.92); P(crack(.7),WHITE,.35); P(whoosh(2.6,4200,130),WHITE+.03,.60); P(shimmer(2.4),WHITE+.1,.34); P(shimmer(2.0),WHITE+.6,.20,.5); P(aurahum(3.6,62),WHITE+.05,.26); P(crackle(2.6,.999),WHITE+.1,.10)
for k,f in(('flew',523),('fjake',659),('fbaker',784)): P(whoosh(.55,300,3400),S[k]-.12,.30,(-.4,.4,0)[('flew','fjake','fbaker').index(k)]); P(bell(f,2.0),S[k]+.22,.17); P(shimmer(.8),S[k]+.2,.13)
P(fire(.5),S['fjake']+.15,.10); P(zap(.3),S['fbaker']+.2,.09); [P(whoosh(.6,400,3000),S['whole']+i*.12,.13,(-1)**i*.7) for i in range(6)]; [P(bell(f,1.8),S['whole']+.2+i*.09,.07,(-1)**i*.6) for i,f in enumerate((523,587,659,784,880,1047,1175,1319))]; babble(S['whole']+.3,1.2,.10)
P(rev_(shimmer(2.2,0)),S['faded']-.3,.16); P(gale(2.8,600,2600),S['faded'],.09); P(shards(2.6,46,3500,8500),S['faded']+.3,.09); P(clink(1250,2.2),S['changed']+.3,.12); P(breath(1.2,700),S['changed']-.3,.05)
a=S['lit']; [P(thud(240+20*i,.10),a+i*.10,.10,(-1)**i*.6) for i in range(8)]; [P(bell(f,1.5),a+.08+i*.10,.07,(-1)**i*.5) for i,f in enumerate((392,494,587,784,988))]; babble(a,2.4,.08); P(flock(1.2),a+.2,.09,-.4); a=S['moved']; P(creak(.5,140),a-.15,.14); P(tock(),a+.10,.42); [P(tick(i%2),a+.10+i*.42,.24) for i in range(3)]; [P(bell(f,3.2),a+.45+i*.32,.13) for i,f in enumerate((196,262))]
# the fountain
P(water(LAST-S['mirror']+.3),S['mirror']-.3,.10); [stonestep(S['mirror']-.1+i*.42,.18) for i in range(3)]; P(cloth(.5),S['mirror']+1.0,.08); [P(tick(i%2),S['mirror']+i*.5,.10+.013*i) for i in range(int((LAST-S['mirror'])/.5)+1)]
a=S['appeared']; P(rev_(clink(900,1.4)),a-.9,.22); P(crackle(1.7,.9985,800,5000),a-.05,.13); P(warp(1.8,66),a,.14); P(sub(1.8,70,30),a+.05,.40); P(breath(.5,1500),Z['appeared']+.02,.13); [heart(S['same']-.1+i*.58,.32+.05*i) for i in range(4)]; P(cloth(.4),S['same'],.07); P(drone(LAST-S['appeared'],36),S['appeared'],.18); P(growl(1.5,30),S['same']+.6,.13); P(suck(.9),LAST-.9,.42); P(riser(.8),LAST-.8,.18)
# ================================================================ the score. D minor, one tune: the music box in the tower
D_=(62,65,69,74); A0=(74,0,77,81,79,0,77,0,76,0,74,77,76,0,69,0); chords(0,S['chooses']-.2,[(50,57,62,65),(46,53,58,62)],.20,1300); tune(A0,.25,.19,.17); tune((74,77,81,86,84,81,79,81),S['mayor']-1.0,.19,.15)
chords(S['chooses']-.2,S['mayor']-1.0,[(38,45,50,53),(34,41,46,50),(36,43,46,52),(38,45,50,57)],.30,800); two(mu,choir((50,57,62),2.4,1,'u'),S['chooses'],.12); two(mu,choir((46,53,58,62),3.0,1,'o'),S['takes'],.15); hits((S['strong']+.05,S['takes']+.1,S['takes']+1.0),.40)
for i,(k,c) in enumerate((('mayor',(50,57,62,66,69)),('jake',(55,59,62,67,71)),('baker',(57,61,64,69,73)))): e=(S['jake'],S['baker'],S['me'])[i]-.25; chords(S[k]-.1,e,[c],.30+.03*i,2200,1,.19,.19); [put(mu,pluck(m+12,.6),S[k]+j*.095,.20,(-1)**j*.3) for j,m in enumerate(c*3)]; hits((S[k]+.1,S[k]+.86),.42,80)
put(mb,piano(62),S['me']+.05,.22); put(mb,piano(57),S['nothing']+.55,.20); [put(mu,pluck(m,.35),S['laughed']+i*.17,.17,(-1)**i*.3) for i,m in enumerate((62,65,62,68,62,65,62,61)*2)]; put(mb,piano(50,2.4),Z['kid']+.18,.30); put(mb,piano(53,2.2),Z['kid']+.62,.20)
chords(S['then'],STOPT-.03,[(38,44,50,53),(37,44,49,53)],.34,900,1,.31); two(mu,choir((50,56,62),STOPT-S['red'],1,'o'),S['red'],.18)
chords(PORT,LAND-.95,[(38,45,51),(38,44,50)],.42,1000,1,.24); hits(np.arange(PORT,LAND-.95,.48),.55,54); [put(mu,stab((26,38,45),.8,1300),t0,.60) for t0 in(PORT,PORT+.96,PORT+1.92)]
put(mu,stab((26,38,44,50),1.9,1900),LAND,.95); hits((LAND,LAND+.18),1.0,48); chords(LAND+.6,ROAR-.4,[(38,44,51)],.26,700); [put(mu,stab(c,.9,2100),t0,.70) for c,t0 in(((26,38,45,50),ROAR),((25,37,44,49),ROAR+.95),((24,36,43,48),ROAR+1.55))]; hits(np.arange(ROAR+.2,S['ignored']-.5,.24),.50,58)
for i,k in enumerate(('ignored','ignored2','walked')): b=(S['ignored2'],S['walked'],S['finally'])[i]-.15; chords(S[k]-.15,b,[((38,45,50,53),(37,44,49,53),(36,43,48,51))[i]],.30+.04*i,820,1,.52); hits((S[k]-.1,S[k]+.94),.46,46)
two(mu,choir((38,45,50,56),2.4,1,'o'),S['walked']+.6,.17); chords(S['finally']-.15,S['ran']-.1,[(33,45,51,56)],.26,600); put(mb,piano(38,3),S['found']+.05,.30)
ost(S['ran']-.1,GRAB-.08,(38,38,41,38,44,38,43,41),.52); hits(np.arange(S['ran']-.1,GRAB-.1,.30),.66); put(mu,stab((26,38,45,51),1.6,1700),GRAB,.85); chords(GRAB+.3,S['punched']-.2,[(38,44,50,53),(37,43,49,52)],.28,900,1,.31)
ost(S['punched']-.15,HIT-.08,(38,41,44,45,38,41,46,50),.55,.125,1700); hits(np.arange(S['punched']-.15,HIT-.1,.25),.75); put(mu,stab((26,38,45,50,57),2.0,2300),HIT,1.0); hits((HIT,HIT+.12),1.0,50); two(mu,choir((50,57,62,69),1.5,1,'a'),HIT+.05,.26); ost(HIT+.75,CRACK-.1,(38,38,45,38,44,38),.36,.15)
put(mu,stab((38,45,52),.8),CRACK,.45); chords(CRACK+.1,SHATTER-.05,[(50,57,62,64),(48,55,60,64),(46,53,58,62)],.26,1500,1,0,.21); two(mu,choir((62,69,74),SHATTER-S['light']+.2,1,'u'),S['light'],.17); put(mu,stab((26,38,50,57),2.2,2300),SHATTER,.80); two(mu,choir((50,57,62,65,69),2.2,1,'a'),SHATTER+.03,.28)
# piano for the two of them
for t0,m,g_ in((S['face']-.1,62,.30),(S['face']+.95,65,.26),(S['older'],69,.26),(S['scar'],68,.26),(S['cross'],65,.24),(S['cross']+.72,62,.28),(S['imyou']-.05,50,.32),(S['twenty'],57,.24),(S['twenty']+.5,58,.22),(S['twenty']+.95,62,.22)): put(mb,piano(m,3),t0,g_); put(mb,piano(m-12,3),t0+.02,g_*.5)
chords(S['face'],S['future']-.2,[(38,50,57,62),(34,46,53,62),(41,48,53,57),(37,49,52,57)],.17,700); chords(S['future']-.12,S['save']-.1,[(43,50,59,62,67)],.30,2000,1,.2,.2); ost(S['save']-.1,BOOM-.1,(43,43,46,43,48,46,45,44),.42,.15); hits(np.arange(S['save']-.1,BOOM-.1,.30),.60); put(mu,stab((26,38,44,50,53),2.6,2000),BOOM,1.0); hits((BOOM,BOOM+.2,BOOM+.44),1.0,46)
two(mu,choir((38,45,50,53,57),4.0,1,'a'),BOOM+.3,.26); chords(BOOM+.9,S['kill']-.3,[(38,45,50,53),(34,41,46,53)],.26,700); chords(S['kill']-.2,Z['kill']+.3,[(33,45,51,56),(38,44,50,56)],.26,800,1,.60); [put(mb,piano(m,2.6),t0,.20) for m,t0 in((69,S['shook']),(68,S['shook']+.55))]
tune((74,77,76,74,69,0,70,69,65,62),Z['crying']+.1,.36,.23,piano); chords(S['stopped']-.3,S['stood']-.4,[(38,50,57,65),(34,46,53,62),(41,53,57,60),(36,48,55,64),(38,50,53,57),(33,45,52,57)],.24,900); tune((77,76,74,0,72,70,69,0,67,65,64,0,65,62),S['lives'],.38,.15,piano)
# the turn: minor climbs into major
chords(S['stood']-.2,WHITE-.95,[(34,46,53,58,62),(36,48,55,60,64),(41,53,57,60,65),(43,55,59,62,67)],.38,1900,1,.24,.24); hits(np.arange(S['keep'],WHITE-1.0,.48),.42,70); two(mu,choir((58,62,65,70),WHITE-S['keep']-.5,1,'a'),S['keep'],.20)
put(mu,stab((38,50,57,62,66),2.2,2800),WHITE,.80); hits((WHITE,WHITE+.24,WHITE+.48),.95,56); chords(WHITE,S['faded']-.2,[(38,50,57,62,66,69),(43,50,59,62,67,71),(47,54,59,62,66),(45,52,57,61,64,69)],.52,3000,1,.24,.12); two(mu,choir((62,66,69,74,78),S['faded']-WHITE,1,'a'),WHITE,.34); hits(np.arange(WHITE+.96,S['faded']-.3,.48),.50,72); tune((86,90,93,90,88,86,85,88,86,83,81,83,86,90,88,85),WHITE+.6,.30,.13)
chords(S['faded']-.2,S['lit']-.15,[(43,50,59,62),(42,50,57,62),(40,47,55,59)],.24,1300); tune((78,0,76,74,0,71,69,0,66,69,74,0),S['faded'],.32,.20,piano); two(mu,choir((55,62,67),3.4,1,'u'),S['faded'],.12)
chords(S['lit']-.15,S['mirror']-.2,[(50,57,62,66),(43,55,59,62)],.26,1900,1,0,.21); A1=(74,0,78,81,79,0,78,0,76,0,74,78); tune(A1,S['lit'],.20,.22)
# the same tune again, slower, wrong, and it never reaches its last note
x=S['mirror']-.1
for i,m in enumerate((74,77,81,79,77,76,74,77,76,69,74,77,81,80,77)):
    if x<LAST-.05: put(mb,mbox(m-(.35 if i>8 else 0)),x,.20,(-1)**i*.15)
    x+=.30+.022*i
chords(S['appeared']-.1,LAST-.04,[(38,45,50,53),(37,44,50,56)],.24,650); two(mu,choir((50,56,62),LAST-S['same'],1,'u'),S['same'],.13)
# ================================================================ mix
v,s=sf.read(W+'/voice.wav'); v=resample_poly(v,160,147)[:N] if s==44100 else resample_poly(v,SR,s)[:N]; v=np.pad(v,(0,N-len(v))); v=norm(v+.20*bp(v,2500,7000)); v=np.tanh(v*1.25)/np.tanh(1.25)
g=np.ones(N); [g.__setitem__(slice(int((a-.2)*SR),int((b+.1)*SR)),np.clip((.16/np.sqrt((v[int(a*SR):int(b*SR)]**2).mean()))**.6,.8,2)) for k,(a,b) in((k,q) for k,q in T.items() if k!='end')]; v=np.tanh(v*lp(g,8))
e=np.zeros(N)
for ks,k in((('finally','found'),1.0),(('imyou','twenty','future','save','destroy','dies','kill','lives','loop','changed'),.35)):   # the mask is a cave; without it only the square answers
    for q in ks: a,b=int((S[q]-.05)*SR),int((Z[q]+.12)*SR); e[a:b]+=v[a:b]*k
v=v+.16*fftconvolve(e,ir)[:N]
cut=np.ones(N); i=int(LAST*SR); cut[i:]=np.exp(-np.arange(N-i)/SR*60)   # when the hand stops, everything stops
for b in(fx,mu,mb): b*=cut[:,None]
en=np.roll(np.sqrt(lp(v**2,6).clip(0)),-int(.07*SR)); loud=np.interp(np.arange(N)/SR,[LAND-1,LAND,S['ignored'],S['ran'],SHATTER,S['face'],BOOM,S['kill'],WHITE,S['faded']],[1.4,2.4,1.4,1.8,2.0,1,2.0,1.1,2.4,1]); en=en*loud; dk=1/(1+11*en)
punch=np.zeros(N); [punch.__setitem__(slice(int(h*SR),int((h+.20)*SR)),1) for h in(LAND,HIT,SHATTER,WHITE,GRAB)]; punch[int(BOOM*SR):int((BOOM+.14)*SR)]=.6; punch=uniform_filter1d(punch,int(.03*SR)); dk=np.maximum(dk,.55*punch)   # the first fifth of a second of a hit is not held back
bed=(rev(mu,.32)*.60+rev(mb,.45)*.62)*(dk**1.2)[:,None]+rev(fx,.18)*.80*dk[:,None]
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); room=np.ones(N)
for k,(a,b) in((k,q) for k,q in T.items() if k!='end'):   # every line stands at least 6 dB clear; a hit just before it keeps its first punch
    i,j=int(a*SR),int(b*SR); d=6-(r(v[i:j]*.85)-r(bed[i:j])); d>0 and room.__setitem__(slice(i,j),10**(-d/20))
k_=int(.07*SR); room=np.maximum(uniform_filter1d(room,k_),.85*punch); bed*=room[:,None]; mix=bed+v[:,None]*.85
P2=np.zeros(N); a=int(LAST*SR); x=tock()*.62+.5*np.pad(tick(1),(0,int(1.6*SR)-int(.12*SR)))[:int(1.6*SR)]; P2[a:a+len(x)]=x[:N-a]; mix+=P2[:,None]*.8   # one last lock of the works, dry
mix[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))[:,None]; q=abs(mix).max(1); lim=np.minimum(1,.95/np.maximum(q,1e-6)); from_=int(.004*SR)
lim=uniform_filter1d(minimum_filter1d(lim,from_*2),from_*2); mix*=lim[:,None]; mix=np.tanh(mix*1.05); mix*=.80/abs(mix).max(); sf.write(W+'/mix.wav',mix,SR)
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
lo=[(k,r(v[int(a*SR):int(b*SR)]*.85)-r(bed[int(a*SR):int(b*SR)])) for k,(a,b) in((k,q) for k,q in T.items() if k!='end')]
print('voice above bed (dB):',' '.join('%s %.0f'%x for x in lo)); print('loudness by 5 s:',' '.join('%.0f'%r(mix[i*5*SR:(i+1)*5*SR]) for i in range(int(E/5))))
