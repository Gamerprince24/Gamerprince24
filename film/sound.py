"""Music + SFX synthesised from the voice timing, ducked under the narration -> work/mix.wav"""
from synth import *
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
put(fx,thunder(2.6),S['came']+.15,.5,-.4); put(fx,thunder(2),S['came']+.75,.4,.5); put(fx,thunder(2.2),S['dark']+.5,.2); [put(fx,zap(.25),B+.15+i*.19,.12,(-1)**i*.6) for i in range(7)]
[put(fx,norm(np.sin(2*np.pi*(3100+900*np.sin(2*np.pi*17*tt(.13)))*tt(.13)))*env(int(.13*SR),.02,.06),a,.02,p) for a,p in((.5,-.6),(.7,-.5),(1.3,.2),(1.5,.4))]
[put(fx,whoosh(.45,250,900),S['day']+i*.48,.05,(-1)**i*.3) for i in range(5)]; put(fx,whoosh(1.6,120,700),S['strong'],.2)
# music: chord pads, bass, pulse and drums by section (A minor -> C major)
Am,F_,C_,G_=(57,60,64,69),(53,57,60,65),(48,55,60,64),(55,59,62,67)
chords(0,S['nothing']-.1,[C_,G_,Am,F_,C_,G_,F_],.2,1300,1,0,.27); chords(S['nothing']-.1,S['came']-.3,[(57,60,64)],.17,800)
chords(S['came']-.3,S['dark']-.1,[(45,52,57,60),(44,51,56,59),(41,48,53,56)],.4,900,1,.17); chords(S['dark']-.1,S['stop'],[(45,52,57,60),(46,53,58,61)],.26,650)
# silence on "And stopped", then the slow build
chords(S['missing'],S['crack'],[(45,57,64),(48,55,64,67)],.18,1000); chords(S['crack'],B-.12,[(53,57,60,65),(55,59,62,67)],.4,2200,1,.13)
chords(B,S['smile'],[(48,60,64,67,72),(53,60,65,69,72)],.62,3600,1,.17,.17); chords(S['smile'],S['back']-.2,[(57,60,64,72)],.24,1500); chords(S['back']-.2,S['power']-.1,[C_,G_,Am,F_],.4,2400,1,.34,.17); chords(S['power']-.1,E,[(53,57,60,69),(48,55,60,64,72)],.3,1500,1,0,.34)
drums(S['came']+1.02,T['gone'][1]-.2,.34,.3); drums(S['crack']+.1,B-.35,.2,.24); drums(B+.34,S['smile'],.34,.36); drums(S['back'],S['power']-.2,.34,.2)
v,s=sf.read(W+'/voice.wav'); v=resample_poly(v,SR,s)[:N]; v=np.pad(v,(0,N-len(v))); v=v+.35*bp(v,2500,7000); v=np.tanh(norm(v)*1.5)/np.tanh(1.5)
for ln in('next','imp'): a,b=[int(q*SR) for q in T[ln]]; b=min(N,b+int(.05*SR)); q=v[a:b]; v[a:b]=norm(q+.5*np.roll(q,int(.012*SR))+.35*lp(q,240)*2)*.98; e=np.zeros(N); e[a:b]=v[a:b]; v=v+.16*fftconvolve(e,ir)[:N]
en=np.sqrt(lp(v**2,6).clip(0)); dk=1/(1+5.0*en); a,b=T['imp']; dk*=np.interp(np.arange(N)/SR,[a-.15,a,b,b+.25],[1,.4,.4,1]); mix=rev(mu,.35)*.62*(dk**1.25)[:,None]+rev(fx,.18)*.85*(dk**.7)[:,None]+v[:,None]*.82
mix[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]; mix=np.tanh(mix*1.05); mix*=.74/abs(mix).max(); sf.write(W+'/mix.wav',mix,SR)
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
for k in('town','mayor','came','stole','stop','crack','sun','imp','lit','see'): a,b=[int(q*SR) for q in T[k]]; print(k,'voice %.1f dB, bed %.1f dB'%(r(v[a:b]*.82),r(mix[a:b]-v[a:b,None]*.82)))
