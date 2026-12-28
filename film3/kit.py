"""Everything that makes a noise or a note: hands, feet, beasts, power, players. sound.py of each film puts them on the clock."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../film')
from synth import *
from scipy.ndimage import minimum_filter1d,uniform_filter1d
mb=np.zeros((N,2))   # mb: music box and piano, kept dry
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
