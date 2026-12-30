"""Every sound of FALLEN STAR 3, made from nothing (no samples), plus the licensed orchestra of MUSIC.md ($MUSIC = folder with the mp3 files), timed to timing.json and plan.json, ducked under the voices -> $WORK/mix.wav
The hands are Episode 1's and 2's (film5/sound.py, film6/sound.py). His fire growls low and tears; the hero's gold rings high and snaps shut. The Celestial Step has two notes of its own, always the same two."""
import os,sys,json,subprocess; D_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D_+'/../film3',D_+'/../film']
from kit import *
Z={k:v[1] for k,v in T.items() if k!='end'}; TM=np.arange(N)/SR; M_=json.load(open(W+'/plan.json'))['marks']; globals().update(M_); ld,qu,mm,aw,gn,rg_,du,lk,mi,do,bk,en_=[S['@'+k] for k in 'land quiet memory awake gone ring dust look mirror door black end'.split()]; fi,ci,st,sk,cg=[S['@'+k] for k in 'fallin city statue shock charge'.split()]; ZL_=S['@blade']; FI2=(S['@fallin']+Z['@fallin'])/2
_s=open(D_+'/../film5/sound.py').read(); exec(_s[_s.index('# ---- more hands'):_s.index('# ================================================================ air')])
_6=open(D_+'/../film6/sound.py').read(); _i=_6.index('# ---- the voice of his fire'); exec(_6[_i:_6.index('# ================================================================ air',_i)])
globals().update(M_)
def cstep(t,g=.8,pan=0): tele(t,g*.62,pan); P(bell(587,1.6),t,g*.20,pan); P(bell(880,2.2),t+.07,g*.22,-pan); P(crackle(.5,.995),t,g*.16,pan); P(rev_(shimmer(.35)),t-.33,g*.14,pan)   # the two notes of the Celestial Step
def hexon(t,g=.5): [P(clink(q,1.2),t+.018*i,g*.20,(-1)**i*.5) for i,q in enumerate((784,988,1175,1568,1976,2349))]; P(beamx(.4,220),t,g*.22); P(rev_(shimmer(.25)),t-.22,g*.3)
def hexhit(t,g=1.,f=110): imp(t,g,f,.8,.3); [P(clink(q,2.),t+.006*i,g*.17,(-1)**i*.4) for i,q in enumerate((523,784,1319,2093))]; P(shards(.9,16,2400,7000),t+.01,g*.10); P(zap(.2),t,g*.25)
def glassair(t,g=.3): P(shards(1.2,44,2600,8200),t,g); P(rev_(shimmer(.5)),t-.45,g*.6); P(sub(1.0,100,30),t,g*1.6)
def birdcry(t,d,g=.4): n=int(d*SR); q=np.linspace(0,1,n); f=700+900*np.sin(pi*q)**.7+60*np.sin(2*pi*13*q*d); P(norm(np.tanh(2.5*(sn(1,tt(d))*0+np.sin(2*pi*np.cumsum(f)/SR)+.6*np.sin(2*pi*np.cumsum(f*1.503)/SR)))+.8*bp(nz(d),900,3800))*env(n,.06,.35),t,g*.34); P(burn(d+.5,70),t,g*.8)
def skylance(t,f=88,pan=0,g=.6): lance(t,.30,g*.55,pan); P(whoosh(.35,2400,180),t-.33,g*.5,pan); rblast(t,g*.62,pan,f,.6)
pi=np.pi
# ================================================================ air
def air(k): w=gale(E)[:N]; return w*k
g=np.interp(TM,[0,1.2,HITA,WH,WH+.8,fi,SL0+1.2,ci,ci+1,st,sk,cg,WV,ld,S['z7'],STM,STK,qu+.6,mm-.02,mm,S['u1']-.1,ey,aw,G1,HC,THIT,RGT,RGT+2,du,mi-.02,mi,do,bk-.02,bk,E],[.12,.16,.22,.20,.12,.10,.10,.06,.11,.09,.08,.14,.22,.12,.10,.22,.20,.020,.018,.07,.012,.012,.05,.16,.20,.16,.26,.12,.08,.07,.03,.02,.02,0,0]); fx+=air(g)[:,None]*(1+.25*np.sin(2*pi*.07*TM))[:,None]
far_=lambda a,b,g,f=300: P(fire(b-a),a,g)
# ---------------- 1. the archangel's power
heart(.15,.40); heart(.95,.45); P(burn(o2,60),0,.16); P(riser(o2-.05),.1,.20); P(sub(1.2,70,34),.45*o2,.6); flick(.45*o2,.10); P(suck(.35),o2-.25,.5)
wingbeat(o2+.10,1.1); rblast(o2+.12,1.15,0,62,1.6); P(rocks(1.8,40),o2+.2,.4); P(crack(.9),o2+.15,.5); P(thunder(2.4),o2+.2,.4); [rzap(o2+q,.36,p) for q,p in((.4,-.5),(.95,.5),(1.5,0),(2.0,.4))]; far_(o2,VN,.17); P(roar(1.1),o2+.2,.12)
plate(S['z1']-.05,.24); wingbeat(S['z1']+1.2,.32); P(creak(.4,240),S['k1']-.25,.06); P(cloth(.35),S['k1']-.05,.16); P(aurahum(VN-S['k1'],69),S['k1']+.05,.12); [flick(S['k1']+.1+i*.11,.05) for i in range(6)]; P(crackle(VN-S['k1'],.9985),S['k1'],.07); P(sub(1.,80,40),S['k1']+.1,.3)
vn_=S['@vanish']; P(riser(VN-vn_),vn_,.24); P(suck(.25),VN-.22,.5); P(norm(cum(np.linspace(1500,170,int(.35*SR))))*ex(.35),VN,.20); rblast(VN,.62,0,110,.5); P(whoosh(.45,160,6400),VN,.80,-.4); P(burn(.5,140),VN,.4,.2); P(whoosh(.18,400,5200),VN2-.06,.6,.5); rblast(VN2+.03,.5,.3,120,.4); plate(VN2+.05,.4,.3); P(breath(.22,1500),VN2+.08,.2)
rsw(HITA-.02,.9,.34,.2,78); rblast(HITA,1.45,0,56,1.8); P(crack(1.1),HITA,.9); P(clink(190,2.),HITA,.22); P(thunder(1.8),HITA+.02,.45); P(rocks(1.4,50),HITA+.1,.45); P(whoosh(WH-HITA,700,5200),HITA+.05,.6); P(cloth(.6),HITA+.2,.3); P(breath(.3,600),HITA+.05,.3)
P(suck(.2),WH-.18,.4); imp(WH,1.45,68,1.,1.6); P(crack(1.3),WH,1.); P(rocks(3.0,170),WH+.08,.75); [(P(thud(R.uniform(50,86),.5),WH+q,.55,p),P(rocks(.7,14),WH+q,.25,p)) for q,p in((.35,-.4),(.6,.3),(.95,.1),(1.3,-.2))]; P(norm(bp(nz(2.0),200,1700))*np.exp(-tt(2.)*1.7),WH+.1,.35); P(divine(2.6,57),WH+.10,.16); P(shimmer(1.6),WH+.15,.12)
armour(S['z2']-.7,S['z2']+1.1,.62,.34); far_(WH,fi,.12); wingbeat(S['z2']+.35,.3)
# ---------------- 2. the forgotten city
P(whoosh(.5,300,5200),SL0-.35,.45); imp(SL0,.85,84,.5,.8); P(drag(1.2),SL0+.1,.10); P(norm(bp(nz(1.3),300,3200))*env(int(1.3*SR),.02,.8),SL0+.05,.28); P(rocks(1.4,26),SL0+.1,.3); P(cloth(.5),SL0+.2,.25); P(breath(.7,520),FI2-.05,.22); P(breath(.6,470),FI2+.8,.16); [stonestep(FI2+q,.30) for q in(.45,1.35)]; P(rocks(.6,8),FI2+.4,.12)
E4=st+1.36; P(water(sk-ci),ci,.028,-.5); P(water(sk-ci),ci,.024,.5); P(bell(147,7),ci+.05,.24); P(bell(220,6),ci+1.0,.12,.5); P(divine(4.6,62),ci,.13); P(flock(2.4,46),ci+.4,.12,-.5); P(whalesong(3.0,120),ci+1.4,.05,.6); P(whoosh(2.2,140,1500),ci,.22); [P(bell(f,5),q,.07,p) for f,q,p in((294,S['k2']+1.2,-.6),(196,S['z3']+1.6,.6),(294,st+1.7,-.4),(220,S['k3']+1.8,.6))]
armour(S['z3']-.9,S['z3']+1.7,.70,.30); steps(st-.05,Z['@statue']-.05,.55,.26); P(sub(2.2,44,66),st+.2,.5); P(divine(2.6,57),st+.5,.16); P(boom(2.6,52),E4,.6); P(shimmer(1.8),E4,.10); P(flock(1.6,30),st+.7,.10,.4); heart(S['k3']+.3,.28); heart(S['k3']+1.4,.32)
P(cloth(.4),ZL_-.05,.2); plate(ZL_+.05,.4); P(drag(.5),ZL_+.05,.08); P(clink(262,2.4),ZL_+.35,.26); P(whoosh(.6,140,1800),ZL_+.05,.34); P(burn(1.6,90),ZL_+.2,.16); far_(ZL_,cg,.07)
P(burn(sk-S['z5']+.4,64),S['z5']+.1,.26); P(rumble(sk-S['z5']+.3),S['z5'],.22); P(sub(1.6,76,26),sk,.85); P(boom(2.,54),sk,.6); [heart(sk+.08+i*.42,.55) for i in range(3)]; P(sn(2637,tt(1.1))*env(int(1.1*SR),.3,.5),sk,.014)
# ---------------- 3. the second round
P(riser(CG-cg),cg,.34); P(burn(CG-cg+.2,80),cg,.42); wingbeat(cg+.32,.7); P(crack(.4),cg+.42,.5); rzap(cg+.3,.4,-.3); P(suck(.24),CG-.2,.5); rblast(CG,.9,-.2,74,.7); P(whoosh(H1-CG,140,6800),CG,.85,-.4); P(burn(H1-CG,110),CG,.45); [P(boom(.35,90),q,.35) for q in np.arange(CG+.05,H1-.3,.13)]; P(roar(.8),CG+.1,.16)
hexon(H1-.20,.6); rsw(H1-.03,.8,.36,.1,84); hexhit(H1,1.4,72); rblast(H1,.7,.2,60,1.0); P(sword(1.0,69),H1+.03,.16); P(rocks(1.3,34),H1+.1,.35)
P(whoosh(.5,140,1500),H2-.62,.4); P(roar(.5),H2-.4,.12); rsw(H2-.02,.95,.42,-.1,66); hexhit(H2,1.5,58); rblast(H2,1.0,0,50,1.5); P(crack(1.2),H2,1.); P(thunder(2.),H2+.02,.5); P(shards(1.4,30,1800,6500),H2+.05,.18); P(rocks(1.8,70),H2+.1,.5)
P(drag(1.6),C2B,.14); P(norm(bp(nz(1.7),260,2600)*(1+.5*sn(31,tt(1.7))))*env(int(1.7*SR),.03,1.),C2B,.40); [P(crackle(.3,.996),C2B+q,.16) for q in(.2,.7,1.1)]; armour(C2B+.35,wv,.34,.26); P(breath(.4,900),C2B+.5,.2)
P(whoosh(WV-wv,180,2600),wv,.7,.4); P(whoosh(WV-wv-.2,260,4200),wv+.2,.6,-.4); P(burn(WV-wv+.1,70),wv,.55); P(riser(WV-wv),wv,.36); P(drag(.5),wv+.25,.12)
rblast(WV,1.5,0,52,2.0); birdcry(WV+.04,.95,.62); P(fire(2.4),WV,.5); P(whoosh(1.5,120,5200),WV,.85,-.3); [P(wing(.6),WV+.1+.34*i,.45,(-1)**i*.4) for i in range(3)]; P(whoosh(.4,300,2600),WV+.16,.4); P(breath(.22,1500),WV+.12,.2)
P(sub(1.2,110,34),WVB,.6); P(whoosh(OBT-WVB,3200,180),WVB,.45,.3); P(sn(1760,tt(.9))*env(int(.9*SR),.3,.4),WVB,.02); heart(WVB+.2,.5); P(cloth(.5),WVB+.1,.25)
imp(OBT+.05,1.3,62,.9,1.5,-.35); rblast(OBT+.05,.8,-.35,70,1.2); P(crack(1.),OBT+.08,.9,-.3); P(creak(1.2,54),OBT+.25,.5,-.3); imp(OBT+1.35,1.0,50,.5,1.6,-.3); P(rocks(2.,90),OBT+1.4,.5,-.3)
rblast(RUP,.95,0,76,.7); rsw(RUP+.12,.95,.40,.2,96); P(norm(saw(110,420,.55,2400))*ex(.55),RUP,.20); P(whoosh(.7,160,6400),RUP,.8,.2); wingbeat(RUP+.05,.9)
P(sub(1.4,130,24),RS1+.12,.9); P(warp(.6,60),RS1+.12,.16); P(norm(bp(nz(.7),500,4200))*env(int(.7*SR),.3,.3),RS1+.12,.34,.4); P(sn(2350,tt(.6))*np.exp(-tt(.6)*3),RS1+.30,.03); P(breath(.35,1400),RS1+.3,.22); P(cloth(.4),RS1+.2,.22)
cresc(SKY8,.40,.6,0,86); rblast(SKY8+.10,.55,0,46,1.4); P(thunder(2.8),SKY8+.2,.6); P(whoosh(1.2,300,4200),SKY8,.4)
imp(LD8,1.0,96,.6,.7,.3); P(thud(70,.4),LD8,.7,.3); rblast(LD8+.03,1.05,-.3,60,.9); plate(LD8+.05,.45,-.3); P(rocks(1.4,40),LD8+.1,.4); P(drag(.4),LD8+.15,.07,-.3); P(breath(.5,700),LD8+.55,.2)
wingbeat(S['z6']+.2,.4); [P(breath(.35,850),q,.13) for q in(S['k4']-.35,Z['k4']+.15)]; P(crackle(Z['k4']-S['k4'],.9988),S['k4'],.05); far_(ld,sto,.09); P(sub(1.4,66,30),S['z7']-.4,.4); plate(S['z7']-.3,.2)
P(burn(STM-sto,48),sto,.5); P(riser(STM-sto),sto,.40); wingbeat(sto+.2,.9); [rzap(sto+q,.42,p) for q,p in((.15,-.4),(.4,.4),(.62,0))]; [P(boom(1.4,60-6*i),sto+.12+.2*i,.6) for i in range(3)]; P(chains_(.5,20,900),sto+.1,.03); P(thunder(2.4),sto+.35,.5)
[skylance(tk,(92,74,104,66,84,98,70,88,62,96,78,58)[i%12],(-1)**i*.45,.80) for i,tk in enumerate(RAIN)]; [P(cloth(.2),STM+q,.22) for q in(.18,.42,.66)]; [P(thud(105,.2),STM+q,.35) for q in(.2,.44,.68)]; hexon(STM+.52,.5); [hexhit(tk,.35,130) for tk in RAIN[7:10]]
rsw(STK-.03,1.,.40,0,54); rblast(STK,1.6,0,44,2.6); hexhit(STK,1.2,60); P(shards(2.2,70,1500,7500),STK+.02,.30); P(crack(1.4),STK,1.); P(thunder(3.2),STK+.02,.7); P(rocks(2.2,90),STK+.1,.5); P(boom(3.,44),STK+.12,.9)
# ---------------- 4. Celestial Step
QH=(qu+mm)/2; P(sub(2.6,96,20),qu,.8); P(sn(3136,tt(2.4))*env(int(2.4*SR),.2,1.8),qu,.022); P(whoosh(1.2,3600,90),qu,.35); P(rocks(1.6,7),qu+.5,.10); P(breath(.8,420),qu+.7,.20); P(breath(.8,400),QH,.18)
beat_=lambda a,b,s,g0,g1:[(P(thud(46,.45),q,g0+(g1-g0)*(q-a)/(b-a)),P(thud(39,.45),q+.24,.7*(g0+(g1-g0)*(q-a)/(b-a)))) for q in np.arange(a,b-.2,s)]
beat_(QH+.1,mm-.2,1.05,.5,.6); P(rev_(bell(147,2.0)),mm-1.9,.22); P(rev_(whoosh(.7,200,5200)),mm-.66,.4)
P(boom(2.6,56),mm,.7); P(divine(S['u1']-mm+.4,50),mm,.24); [P(bell(f,3.4),mm+.05+.07*i,.10,(-1)**i*.6) for i,f in enumerate((147,220,294,370,440,587,740))]; wings_(mm+.4,3,.28,.62); P(gale(S['u1']-mm,260,1400),mm,.12); P(chains_(1.5,14,1500),mm+.6,.012); P(rev_(shimmer(1.2)),S['u1']-1.25,.2)
P(bell(73.4,5),S['u1']+.05,.20); [P(bell(f,3),S['u1']+q,.06,p) for f,q,p in((587,.5,-.5),(880,1.5,.5))]; beat_(S['u1']+.4,ey-.1,1.0,.40,.55); P(rocks(1.8,6),S['u1']+.6,.07)
P(sub(1.8,120,28),ey+.25,.85); P(bell(98,5),ey+.25,.42); P(shimmer(1.6),ey+.27,.22); flick(ey+.24,.16); P(beamx(.6,110),ey+.25,.14); P(whoosh(.9,240,5200),ey+.24,.32); beat_(ey+1.0,aw,.85,.55,.75); P(aurahum(aw-ey,57),ey+.3,.10)
P(bell(147,3),aw+.02,.30); [P(clink(f,1.8),aw+.05+.10*i,.15,(-1)**i*.5) for i,f in enumerate((294,370,440,587,740,880))]; P(beamx(.7,82),aw+.02,.16); P(drag(.6),aw+.05,.05); P(aurahum(AW-aw,57),aw,.20); P(crackle(AW-aw,.9975),aw,.20); P(rocks(AW-aw+.6,24),aw+.3,.22); [P(zap(.16),AW1+q,.24,p) for q,p in((.05,-.5),(.2,.5),(.36,-.3),(.5,.4),(.62,0))]; P(riser(AW-aw-.05),aw,.46); P(rumble(AW-aw),aw,.4); beat_(aw+.05,AW-.15,.45,.7,.95); P(suck(.5),AW-.5,.8)
imp(AW,1.5,86,.8,.8); P(thunder(3.2),AW+.01,.6); P(divine(4.2,50),AW,.30); P(beamx(1.8,73),AW,.36); P(boom(3.4,50),AW+.16,.9); P(whoosh(2.,180,5200),AW,.6); plate(AW+.10,.5); P(cloth(.9),AW+.05,.4); [P(clink(f,2.4),AW+.12+.05*i,.10,(-1)**i*.5) for i,f in enumerate((587,740,880,1175))]; wings_(AW+.2,1,.4)
P(aurahum(G1-AW+.4,50),AW+.3,.14); P(crackle(G1-AW,.9990),AW+.2,.09); P(rocks(G1-AW,14),AW+.8,.10); P(rev_(whoosh(1.1,120,6800)),G1-1.12,.55); P(riser(.9),G1-.92,.30); heart(G1-.75,.7); heart(G1-.38,.8); P(suck(.4),G1-.40,.8)
cstep(G1,1.3); imp(G1,1.25,104,.9,.7); glassair(G1+.01,.42); P(thunder(1.6),G1+.02,.4); P(whoosh(.5,900,9000),G1,.8,.4); P(crackle(.9,.994),G1,.28)
_n=8
for k in range(1,_n): q=GB+(GC-GB)*(k-1)/(_n-1); cstep(q,.72,(.5,.6,.1,-.5,-.6,-.2,.4,.1)[k%8]); P(whoosh(.14,900,7600),q+.03,.5,(-1)**k*.5); P(clink(587*2**(k/12),.9),q,.12)
[rsw(GB+.18+.24*i,.34,.22,(-1)**i*.4,110) for i in range(3)]; P(sub(1.4,90,30),GC+.04,.7); cstep(GC+.05,.95,-.4); P(sword(HB-GC,69),GC+.1,.14); heart(GC+.12,.6)
P(whoosh(.22,300,5600),HB-.20,.6); P(suck(.25),HB-.24,.5); hexhit(HB,.0001,99); imp(HB,1.45,118,1.,.6); P(bell(196,2.4),HB,.40); P(beamx(.7,147),HB,.44); P(clink(330,2.2),HB,.28); plate(HB+.02,.6); P(crack(.8),HB,.9); glassair(HB+.02,.30); P(drag(1.1),HB+.1,.15,.3); P(norm(bp(nz(1.1),260,2800))*env(int(1.1*SR),.02,.7),HB+.08,.42,.3); P(whoosh(.7,3600,240),HB+.05,.5)
cstep(h2+.05,1.1,.2); P(riser(HC-h2-.06),h2+.06,.42); P(beamx(HC-h2,196),h2+.05,.16); P(breath(.25,1500),h2+.12,.2); P(suck(.34),HC-.33,.9)
imp(HC,1.7,54,1.1,1.2); P(beamx(1.1,49),HC,.60); P(bell(98,4),HC,.40); P(divine(2.6,62),HC,.30); P(thunder(3.4),HC+.01,.85); P(sub(3.4,140,18),HC,1.1); P(crack(1.4),HC,1.); P(whoosh(.8,240,7000),HC+.02,.75,.3); P(shards(1.4,40,1800,7500),HC+.03,.24)
imp(THIT,1.5,46,1.,1.8,.35); P(crack(1.5),THIT,1.,.3); P(rocks(4.4,220),THIT+.08,.75,.3); P(creak(2.2,40),THIT+.2,.5,.3); P(boom(3.,40),THIT+.2,1.,.3); [(P(thud(R.uniform(40,72),.6),THIT+q,.62,p),P(rocks(.9,18),THIT+q,.3,p)) for q,p in((.5,.4),(.8,-.2),(1.2,.3),(1.6,.1),(2.1,.4),(2.7,-.1),(3.3,.3))]
imp(RGT,1.2,52,.4,.3); P(whoosh(2.6,160,5600),RGT,.85); P(sub(3.2,64,20),RGT+.02,1.); P(divine(3.0,50),RGT,.24); P(bell(73.4,7),RGT,.45); [P(bell(f,4),RGT+.25+.16*i,.12,(-1)**i*.7) for i,f in enumerate((147,220,294,220,147))]; P(flock(2.4,120),RGT+.5,.30,-.4); P(rumble(2.6),RGT,.5)
q=(rg_+du)/2+.1; P(thud(60,.45),q,.8); P(beamx(.5,110),q,.14); P(cloth(.4),q,.3); P(aurahum(du-q+1.,57),q,.12); P(breath(.6,520),q+.4,.2)
# ---------------- 5. the truth
P(water(mi-du),du,.022,-.5); P(rocks(2.2,14),du+.1,.22,.2); plate(du+.35,.36); P(breath(.7,440),du+.3,.28); plate(du+.95,.30); P(fire(S['k6']-du+3),du,.07); [P(norm(bp(nz(.5),300,1600))*np.exp(-tt(.5)*6),q,.10) for q in(du+.8,S['z8']+.7,S['k6']-.2)]; steps(S['k6']-.95,S['k6']+1.4,.55,.36); [P(bell(587,2),q,.03) for q in np.arange(S['k6']-.95,S['k6']+1.4,.55)]; P(aurahum(S['z9']-S['k6']+.8,57),S['k6']-.6,.09)
lerp_=lambda a,b,k:a+(b-a)*k; P(cloth(.5),lk,.14); P(bell(147,7),lerp_(S['z9'],Z['z9'],.62),.30); P(divine(3.6,62),lerp_(S['z9'],Z['z9'],.55),.13); P(whalesong(3.,110),Z['z9']-.2,.05,-.5); P(flock(1.6,24),Z['z9']-.4,.08,.5); P(sub(2.0,70,24),Z['z10']+.05,.75); P(bell(73.4,7),Z['z10']+.05,.34); [heart(q,.42) for q in np.arange(S['@stun']+.35,mi-.9,.95)]; P(breath(.6,600),S['@stun']+.25,.18); P(rev_(shimmer(1.2)),mi-1.2,.22)
# ---------------- 6. Seraphiel's order
P(divine(S['@stand']-mi,50),mi,.12); P(bell(294,4),mi+.05,.16); P(aurahum(S['@stand']-mi,74),mi,.05); P(water(2.),mi,.018,.5); [flick(mi+.15+i*.15,.035) for i in range(6)]; plate(S['o1']-.12,.18); P(cloth(.4),S['o1']-.15,.12); P(breath(.35,800),S['o1']-.32,.10)
q=S['@stand']; P(cloth(.8),q-.05,.22); plate(q+.75,.44); P(boom(1.9,56),q+.76,.7); wings_(q+.80,3,.62,.34); P(whoosh(1.3,140,3400),q+.75,.5); stonestep(q+.4,.3); P(cloth(.5),S['s2']-.1,.18); P(sub(1.6,66,28),S['s2']+.1,.55); [stonestep(S['s2']+q_,.18) for q_ in(-.1,.35)]
P(drone(EY8-do+.1,36),do,.30); P(rumble(EY8-do),do,.30); P(chains_(EY8-do,30,420),do+.05,.09); P(breath(1.,240),do+.2,.30); P(riser(EY8-do-.1),do+.1,.26); P(creak(1.,34),do,.22)
P(clink(98,4),EY8,.62); P(clink(147,3.4),EY8+.01,.40); P(clink(207,3),EY8+.02,.30); P(boom(2.4,42),EY8,1.); P(sub(1.6,80,20),EY8,1.); P(bell(49,4),EY8,.5); P(chains_(.4,24,700),EY8,.10); P(suck(.35),bk-.36,.5)
P(bell(98,5),en_+.10,.22); P(boom(2.2,48),en_+.08,.5); P(shimmer(1.4),en_+.12,.06); P(bell(147,4),en_+1.12,.12)
# ================================================================ the score: what the orchestra on disk does not play
chords(0,o2,[(26,33,38,44)],.24,420,1,0,.3); two(mu,choir((50,51,57),o2+.3,1,'u'),.1,.20)
[hits((a,a+.16),1.05,40) for a in(o2+.12,HITA,WH,H1,H2,WV,STK)]; hits((VN,VN2+.03,CG,OBT+.05,RUP,SKY8,LD8,LD8+.5),.85,46)
K2=S['k2']; [p_(m,t0,.15) for m,t0 in((74,ci+.3),(81,ci+.9),(78,ci+1.6),(69,K2-.1),(74,K2+.7),(66,S['z3']+.3),(69,S['z3']+1.2),(74,st+.3))]; two(mu,choir((62,66,69,74),S['k3']-ci,1,'u'),ci,.10); two(mu,choir((50,57,62,66,69,74),1.6,1,'a'),E4-.3,.26)
two(mu,pad((38,45),mm-qu-.6,300),qu+.7,.07); [p_(m,t0,.13) for m,t0 in((74,qu+1.25),(73,qu+1.95))]
two(mu,choir((50,57,62,66,69,74),S['u1']-mm,1,'a'),mm,.42); chords(mm,S['u1']-.1,[(38,50,57,62,66),(43,50,59,62,67)],.30,1900); FA_=((62,3),(69,2),(74,3),(73,1),(70,2),(69,3)); mel(FA_,mm+.2,.22,.34,lead,mu,br=2600)
two(mu,pad((38,45,50),ey-S['u1']+.4,420),S['u1'],.10); two(mu,choir((62,69,74),ey-S['u1'],1,'u'),S['u1']-.1,.15); [put(mb,mbox(m),t0,.17) for m,t0 in((74,S['u1']+.4),(81,S['u1']+1.0),(86,S['u1']+1.6),(81,S['u2']+.2),(86,S['u2']+.8),(90,S['u2']+1.4))]
put(mu,stab((38,50,57,62),1.6,1600),ey+.25,.50); chords(ey+.3,aw,[(38,45,50,57),(34,46,53,58)],.20,800); two(mu,choir((57,62,69),aw-ey-.3,1,'o'),ey+.3,.18)
chords(aw,AW-.05,[(38,45,50,57),(36,48,55,60),(34,46,53,58)],.34,1500); ost(aw,AW-.05,(38,50,45,50,41,53,45,57),.38,.10,1900); two(mu,choir((62,65,69,74),AW-aw,1,'a'),aw,.40); hits(np.arange(aw+.1,AW-.1,.3),.6,50)
put(mu,stab((26,38,50,57,62,66,69,74),3.0,3400),AW,1.15); hits((AW,AW+.16,AW+.34),1.15,40); two(mu,choir((50,57,62,66,69,74),G1-AW-.2,1,'a'),AW,.55); chords(AW,G1-.45,[(38,50,57,62,66),(34,46,53,58,65)],.26,1500); mel(FA_,AW+.25,.20,.40,lead,mu,br=3000)
hits((G1,HB,HB+.14,HC,HC+.14,HC+.3,THIT,RGT),1.15,38)
chords(mi,S['@stand'],[(38,45,50,57,62),(43,50,55,59,62)],.22,1300); two(mu,choir((62,66,69,74),S['@stand']-mi,1,'u'),mi,.14); chords(S['@stand'],do,[(34,46,53,58),(33,45,52,56)],.26,900); two(mu,choir((50,57,61,64),do-S['s1'],1,'o'),S['s1'],.20); ost(S['s2'],do,(38,39,38,41),.24,.14,1200); hits(np.arange(S['s2'],do,.56),.45,48)
two(mu,pad((26,27,33),EY8-do,320),do,.36); two(mu,choir((38,39,45),EY8-do,1,'u'),do,.26); put(mu,stab((14,26,32,38),1.0,600),EY8,1.1); hits((EY8,),1.2,36); [p_(m,t0,.16) for m,t0 in((62,en_+.4),(69,en_+.9),(74,en_+1.4))]; two(mu,choir((50,57,62),1.6,1,'u'),en_+.3,.10)
# ================================================================ mix (the desk of Episode 1, with this episode's silences)
HUSH=[((mu,mb,fx),HITA-.05,HITA-.004,.0),((mu,mb),WH-.08,WH-.004,.1),((mu,mb,fx),STK-.05,STK-.004,.0),((mu,mb),STK+.55,qu+.7,.0),((mu,mb,fx),AW-.07,AW-.004,.0),((mu,mb),G1-.42,G1-.004,.0),((mu,mb,fx),G1-.05,G1-.004,.0),((mu,mb),HC-.12,HC-.004,.15),((mu,mb,fx),HC-.05,HC-.004,.0),((mu,mb,fx),bk-.02,en_+.06,.0)]
BIG=[o2+.12,VN,HITA,WH,SL0,H1,H2,WV,OBT+.05,RUP,LD8,sto+.35,*RAIN[::3],STK,AW,G1,HB,HC,THIT,RGT,EY8]
LOUD=([0,o2,HITA,fi,ci,st,S['k3'],S['@blade'],cg,CG,ld,S['z7'],sto,STK,qu+.6,mm,S['u1'],ey,aw,AW,S['k5'],G1,RGT,du,S['z10'],mi,do,en_],[1.2,1.7,1.9,1.2,1.4,1.5,1.2,1.2,1.5,1.9,1.4,1.3,1.8,1.9,.9,1.5,.9,1.1,1.6,1.9,1.2,2.,1.9,1.2,1.4,1.2,1.6,1.1])
m_=_s[_s.index("v,s=sf.read(W+'/voice.wav')"):]
i=m_.index('[hush(b,CRASH'); j=m_.index('BIG=['); m_=m_[:i]+'[hush(b,x,y,l) for bs,x,y,l in HUSH for b in bs]\n'+m_[j:]
i=m_.index('BIG=['); m_=m_[:i]+m_[m_.index('\n',i)+1:]
i=m_.index('loud=np.interp('); m_=m_[:i]+'loud=np.interp(TM,*LOUD); '+m_[m_.index('dk=1/',i):]
i=m_.index('dk=np.maximum(dk,.55*punch)'); m_=m_[:i]+'spk_=np.zeros(N); [spk_.__setitem__(slice(int((a-.05)*SR),int((b+.05)*SR)),1) for k,(a,b) in SPK]; punch*=1-.78*spk_; '+m_[i:]; assert 'd=7-' in m_; m_=m_.replace('d=7-','d=8.5-')   # a hit under a voice is felt, not in its way
MS=os.environ['MUSIC']+'/'; REF=np.sqrt((mu[int(AW*SR):int((AW+2)*SR)]**2).mean())   # the made score at its loudest is the measure
def song(name,a,t0,t1,g=1.,fi_=.05,fo=.8):   # second a of the track sounds at t0; it plays until t1, g times as loud as the measure
    x=subprocess.run(['ffmpeg','-v','error','-ss','%.3f'%a,'-t','%.3f'%(t1-t0+fo+.1),'-i',MS+name+'.mp3','-f','f32le','-ar',str(SR),'-ac','2','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(x,'f4').reshape(-1,2).astype(float)[:int((t1-t0+fo)*SR)]; i=int(t0*SR); x=x[:N-i]; n=len(x); assert n>.98*min((t1-t0+fo)*SR,N-i),(name,n/SR); q=np.arange(n)/SR; x=x*(np.clip(q/fi_,0,1)*np.clip((n/SR-q)/fo,0,1)**1.3)[:,None]; x*=g*REF/np.sqrt((x**2).mean()); mu[i:i+n]+=x; print('%-14s %6.1f-%6.1f'%(name,t0,t0+n/SR))
song('juggernaut',28.79-(HITA-.5),.5,fi-.1,.75,.8,.9); song('passageoftime',77.95-(E4-fi),fi,S['z5']+.2,.62,.8,2.2); song('terminus',80.46-(H1-cg),cg,STK+.02,.95,.25,.45); song('uprising',126.94,G1,du-.3,1.15,.004,2.6); song('celestial',78.58-(S['z10']-du)-.3,du-.2,mi-.6,.62,2.2,1.0)
exec(m_)
