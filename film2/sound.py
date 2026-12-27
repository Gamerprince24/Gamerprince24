"""Music + SFX for HE PAID EVERYONE TO FALL, synced to timing.json, ducked under the voices -> $WORK/mix.wav"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../film')
from synth import *
Z={k:v[1] for k,v in T.items() if k!='end'}; IMP=Z['stomp']-.05; KIN=S['point']+.78; WAVE=S['fell']-.1; END=Z['raise']+.8
# ---- effects that are new here
def thud(f=70,d=.45): t=tt(d); return norm(np.sin(2*np.pi*(f*t+f*.6/18*(1-np.exp(-18*t))))*np.exp(-t*11)+lp(nz(d),500)*np.exp(-t*24)*1.5)
def honk(f=430): d=.24; t=tt(d); s=np.sign(np.sin(2*np.pi*f*(t+.012*np.sin(2*np.pi*9*t))))*.5+np.sin(2*np.pi*f*t); return norm(bp(s+nz(d)*.15,600,2600))*env(len(t),.015,.09)
def clink(f=2600): t=tt(.7); return norm(sum(np.sin(2*np.pi*f*m*t)*np.exp(-t*(7+3*m)) for m in(1,1.51,2.27,2.9)))
def pluck(m,d=.5): t=tt(d); f=note(m); return norm((np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*9)+.25*np.sin(6*np.pi*f*t)*np.exp(-t*16))*np.exp(-t*8))*env(len(t),.003,.08)
def rattle(d,g=1): t=tt(d); c=(R.random(len(t))>.9986)*R.uniform(-1,1,len(t)); return norm(bp(fftconvolve(c,np.exp(-tt(.012)*420),'same'),900,5200)*(.6+.4*np.sin(2*np.pi*6.5*t)))*env(len(t),.05,.15)
def grind(d): t=tt(d); return norm(bp(nz(d),70,420)*(.5+.5*np.sin(2*np.pi*11*t+2*np.sin(2*np.pi*2*t)))+.5*lp(nz(d),110))*env(len(t),.1,.3)
def hum(d,f=52): t=tt(d); return norm(np.sin(2*np.pi*f*t+1.5*np.sin(2*np.pi*3.3*t))+.4*np.sin(2*np.pi*f*2.01*t)+.2*lp(nz(d),200))*env(len(t),.6,.5)
def gasp(t0,n): [put(fx,norm(bp(nz(q:=R.uniform(.25,.4)),900,3400))*env(int(q*SR),.12,.1),t0+R.uniform(0,.15),R.uniform(.03,.07),R.uniform(-.8,.8)) for _ in range(n)]
# ---- town ambience: talk, birds, steps, bell, goose
babble(0,S['stomp']-.3,.06); [put(fx,norm(np.sin(2*np.pi*(3000+900*np.sin(2*np.pi*(15+i%4)*tt(.13)))*tt(.13)))*env(int(.13*SR),.02,.06),a,.022,p) for i,(a,p) in enumerate(((.25,-.6),(.45,-.5),(1.5,.4),(1.72,.5),(3.6,-.4),(3.8,-.3),(5.0,.6)))]
[step(i*.24+R.uniform(0,.08),.09) for i in range(26)]; put(fx,bell(392,3),.1,.09,.2); put(fx,honk(),.62,.07,-.4); [put(fx,clink(R.uniform(2200,3100)),S['aura']+a,.05,.4) for a in(.15,.32,.75)]
wind=norm(lp(nz(E),500)*(.6+.4*np.sin(2*np.pi*.17*tt(E)))); g=np.interp(np.arange(N)/SR,[0,WAVE,Z['pay'],S['what'],S['him'],KIN,KIN+.4,E-.4,E],[.012,.02,.05,.02,.03,.05,.13,.10,.08]); fx+=(wind[:N]*g[:len(wind)])[:,None]
# the Mayor's gold, then the stomp
put(fx,whoosh(.45),S['gold']-.3,.14); put(fx,shimmer(1.2),S['gold']+.1,.17); put(fx,bell(262,2.6),S['legend']-.05,.14); put(fx,shimmer(.6),S['legend']-.05,.16); put(fx,hum(2.8,98),S['gold'],.07)
put(fx,riser(.8),IMP-.8,.17); put(fx,boom(2.6,110),IMP,.95); put(fx,crack(.7),IMP+.02,.3); put(fx,whoosh(1.3,2600,160),IMP+.03,.32); put(fx,shimmer(1.0,0),IMP+.05,.12)
gasp(IMP+.1,10); scream(WAVE-.02,.35); [put(fx,thud(R.uniform(55,95)),WAVE+.62+i*.045+R.uniform(0,.03),R.uniform(.2,.42),R.uniform(-.8,.8)) for i in range(17)]; put(fx,honk(400),WAVE+1.35,.10,.3)
for k,n in(('guards',2),('baker',1),('bully',1)): put(fx,whoosh(.3,400,2600),S[k]-.22,.13); [put(fx,thud(62 if k!='bully' else 42,.6),S[k]+(.50 if k!='bully' else .56)+i*.07,.5 if k!='bully' else .8) for i in range(n)]
[put(fx,clink(R.uniform(900,1500)),S['guards']+a,.10,p) for a,p in((.5,-.3),(.6,.4),(.68,.1))]; put(fx,voicey(.3,240,0)*env(int(.3*SR),.02,.15),S['baker'],.10); [put(fx,thud(150,.12),S['baker']+.42+i*.06,.13,(-1)**i*.5) for i in range(6)]
put(fx,whoosh(.7,200,700),S['every']-.2,.09)
# argument: cloth, steps, coin, goose in the silence
[step(S['why']-.25+i*.18,.32) for i in range(4)]; put(fx,whoosh(.25,500,1500),S['why']+.5,.10); put(fx,bell(98,1.4),S['why']-.1,.10)
a=Z['pay']+.22; b=S['what']-.08; n=int((b-a)/.19); [put(fx,norm(lp(nz(.05),1800)*np.exp(-tt(.05)*90)),a+.1+i*.19,.09,-.7+1.4*i/n) for i in range(n)]; put(fx,honk(455),a+(b-a)*.56,.30,.1)
put(fx,norm(sum(np.sin(2*np.pi*f*tt(.09))*np.exp(-tt(.09)*60) for f in(4200,5100))),S['silence']+1.0,.02,.5); put(fx,whoosh(.2,700,2600),S['what']-.12,.14); put(fx,bell(330,.7),S['what'],.10)
put(fx,clink(3100),S['ten']-.05,.22); put(fx,clink(2500),S['ten']+.76,.18); [put(fx,clink(R.uniform(1900,2900)),S['fall']+.12+i*.05,.08,.3) for i in range(6)]; put(fx,bell(1047,.6),S['fall']+.32,.07)
put(fx,whoosh(.35,250,900),S['you']-.12,.11); put(fx,hum(Z['stand']-S['him']+.7,49),S['him']-.1,.16); put(fx,whoosh(.35,300,2400),S['point']-.02,.13); put(fx,riser(.85),KIN-.85,.24)
# the King
put(fx,boom(3.2,75),KIN,.5); put(fx,thunder(2.6),KIN+.05,.24,-.3); put(fx,thunder(2.0),S['shaking']+.55,.24,.5); put(fx,hum(S['breaks']-KIN,41),KIN,.15); put(fx,hum(E-S['back'],41),S['back']-.1,.12)
put(fx,rattle(1.5),S['shaking']-.1,.30); put(fx,rattle(1.6),S['cracks'],.2); put(fx,rattle(1.2),S['if']-.2,.14); put(fx,grind(1.7),S['cracks']-.05,.30); put(fx,crack(1.4),S['cracks']+.32,.55); put(fx,boom(1.2,60),S['cracks']+.35,.4); put(fx,crack(.8),S['cracks']+1.05,.4)
put(fx,crack(1.6),S['breaks']+.08,.4); put(fx,boom(2.4,85),S['breaks']+.1,.42); put(fx,grind(1.5),S['breaks'],.4); scream(S['breaks']+.15,.9); put(fx,thunder(1.8),S['breaks']+.5,.3,.4)
[step(S['back']+i*.2,.3) for i in range(5)]; put(fx,shimmer(.9,0),S['back']+.15,.16); put(fx,zap(.3),S['back']+.35,.07); put(fx,bell(147,1),S['back']+.45,.09); put(fx,rattle(1.0),S['keep'],.10)
put(fx,grind(.9),S['look1']+.2,.13); put(fx,whoosh(.8,120,500),S['look2'],.14); put(fx,rattle(.8),S['look2']-.1,.12); put(fx,bell(523,1.8),Z['raise']+.12,.12)
put(fx,whoosh(.45,900,200),END+.02,.16); put(fx,thud(48,.8),END+.57,.95); put(fx,clink(1500),END+.66,.18,.4); put(fx,honk(440),END+1.02,.36,-.3)
# ---- music: a cheeky plucked march, frozen by the silence, swallowed by the King, back for the punch line
def march(a,b,seq,g,st=.21):
    for i,t0 in enumerate(np.arange(a,b-.05,st)): c=seq[int(i/8)%len(seq)]; put(mu,pluck([c[0]-12,c[1]+12,c[2]+12,c[1]+12,c[0]-5,c[2]+12,c[1]+24,c[2]+12][i%8]),t0,g*(1 if i%4==0 else .7),(-1)**i*.25); i%4==2 and put(mu,norm(bp(nz(.05),3000,9000)*np.exp(-tt(.05)*80)),t0,g*.3)
Cm,G_,F_,Am,Dm=(48,52,55),(43,47,50),(41,45,48),(45,48,52),(50,53,57)
march(0,S['stomp']-.1,[Cm,F_,G_,Cm],.34); chords(0,S['stomp']-.1,[(48,55,60,64),(53,57,60,65),(55,59,62,67)],.13,1500); chords(S['gold'],S['stomp']-.1,[(48,60,64,67,72)],.22,2600,1,.21,.21)
chords(S['stomp']-.1,IMP,[(44,50,56)],.25,900,1,.105); march(S['guards']-.1,S['except']-.15,[Am,F_,G_],.32,.19); drums(S['guards']-.1,S['every'],.38,.2)
[put(mu,pluck(m,.9),S['except']+a,.30) for a,m in((.05,60),(.24,55),(.43,48))]; chords(S['why']-.3,S['because']-.2,[(45,51,57)],.22,1000,1,.14); march(S['because']-.1,Z['pay'],[Am],.16,.28)
march(S['ten']-.1,S['ha']-.1,[Am,Dm],.24,.21); march(S['ha']-.1,S['you'],[Cm,G_],.30,.17); chords(S['you'],S['point']-.2,[(45,52,57,60),(41,48,53,56),(44,50,56,59)],.24,900); chords(S['point']-.2,KIN,[(44,50,53,59)],.35,1700,1,.1)
chords(KIN,S['back']-.15,[(45,52,57,60),(41,48,53,56),(44,51,56,59),(45,52,57,63)],.42,1100,1,.16); drums(KIN,S['cracks'],.42,.32); drums(S['if'],S['back']-.2,.21,.26); chords(S['back']-.15,S['look1']-.2,[(45,51,57,60)],.30,1200,1,.12)
chords(S['look1']-.2,S['raise']-.35,[(45,52,57,64),(41,53,57,60)],.22,800); [put(mu,pluck(m,.8),Z['raise']+.12+a,.34) for a,m in((.0,60),(.18,64),(.36,67))]; march(END+1.05,E,[Cm],.36,.15)
# ---- mix
v,s=sf.read(W+'/voice.wav'); v=resample_poly(v,SR,s)[:N]; v=np.pad(v,(0,N-len(v))); v=norm(v+.22*bp(v,2500,7000)); v=np.tanh(v*1.25)/np.tanh(1.25)
g=np.ones(N); [g.__setitem__(slice(int((a-.25)*SR),int((b+.1)*SR)),np.clip((.16/np.sqrt((v[int(a*SR):int(b*SR)]**2).mean()))**.6,1,2)) for k,(a,b) in((k,q) for k,q in T.items() if k not in('end','silence'))]; v=np.tanh(v*lp(g,8))   # hushed lines stay hushed but audible
e=np.zeros(N); a,b=int((S['raise']-.6)*SR),int((Z['raise']+.05)*SR); q=v[a:b]; v[a:b]=norm(q+.35*lp(q,240)*1.6)*.95; e[a:b]=v[a:b]; v=v+.12*fftconvolve(e,ir)[:N]   # the King speaks from inside a cave
en=np.roll(np.sqrt(lp(v**2,6).clip(0)),-int(.07*SR)); en=en*np.interp(np.arange(N)/SR,[S['point']-.2,S['point'],Z['back'],Z['back']+.2],[1,2.4,2.4,1]);   # look ahead; the King's noise makes room for the words
dk=1/(1+11*en); mix=rev(mu,.3)*.62*(dk**1.2)[:,None]+rev(fx,.17)*.8*(dk**1.0)[:,None]+v[:,None]*.85
mix[-int(.3*SR):]*=np.linspace(1,0,int(.3*SR))[:,None]; mix=np.tanh(mix*1.05); mix*=.74/abs(mix).max(); sf.write(W+'/mix.wav',mix,SR)
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); lo=[(k,r(v[int(a*SR):int(b*SR)]*.85)-r(mix[int(a*SR):int(b*SR)]-v[int(a*SR):int(b*SR),None]*.85)) for k,(a,b) in((k,q) for k,q in T.items() if k!='end')]
print('voice above bed (dB):',' '.join('%s %.0f'%x for x in lo))
