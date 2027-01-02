# ================================================================ EPISODE 7, SHOT BY SHOT. Run inside film12.py
MARKS_T={}; MA_=MARKS_T.__setitem__; ME_=lambda n,t,k=0.,ink=None,f=3: (MA_(n,t),k and BEATS.append((t,k)),ink and HT.__setitem__(n,(t,ink,f)))
IS=dict(k=(1,.84,.76),r=(1,.28,.10)); GL=dict(k=(1,.88,.70),r=(1,.62,.22)); HU=dict(k=(1,.80,.66),r=(1,.56,.20)); HV=dict(k=(1,.95,.86),r=(1,.82,.52)); CV=GL
emb_=lambda n=16,k=.9,c=(1,.40,.12): d2('embers',n=n,col=c,k=k)
# ---------------------------------------------------------------- where they stand
A0=V((0,-13,0)); M0=V((0,2,0)); AB=V((0,8,0)); MB=V((0,-8,0)); PT=V((0,235,165)); FL_=V((0,118,74))   # the boy, the judge; then the binding; the gate in the sky; the host
UPS=B(t=(-.14,0,0),h=(-.28,0,0),l=(.45,2.15,0),r=(.45,2.15,0),el=.30,er=.30,a=(.20,.10),b=(-.12,.10),ka=.3,kb=.35); DOWNS=B(t=(.26,0,0),h=(-.18,0,0),l=(1.15,.35,-.2),r=(1.15,.35,.2),el=.25,er=.25,a=(.45,.10),b=(-.35,.10),ka=.55,kb=.35,z=-.15)
PRD=B(t=(-.07,0,.05),h=(.05,0,-.05),l=(.10,.40,0),r=(.95,.42,0),el=.45,er=1.0,a=(.10,.12),b=(-.10,.12)); RAISM=B(t=(-.07,0,-.10),h=(.02,0,.05),l=(1.75,.25,0),r=(.95,.42,0),el=.55,er=1.0,a=(.12,.12),b=(-.12,.12)); OFFER=B(t=(.16,0,-.12),h=(.20,0,.05),l=(1.35,.15,-.1),r=(.95,.42,0),el=.35,er=1.0,a=(.14,.12),b=(-.12,.12)); BLKM=B(t=(-.02,0,.45),h=(.0,0,-.35),l=(1.85,-.15,-.35),r=(.55,.55,0),el=1.25,er=.9,a=(.32,.12),b=(-.30,.12),ka=.3,kb=.4,z=-.06)
FLYM=B(t=(.10,0,0),h=(-.16,0,0),l=(.35,.55,0),r=(1.05,.45,0),el=.5,er=.9,a=(.25,.06),b=(-.10,.06),ka=.35,kb=.55); LOOKU_=B(t=(-.12,0,0),h=(-.42,0,.05),l=(.12,.18,0),r=(.14,.18,0),el=.35,er=.35,a=(.06,.08),b=(-.06,.08))
HELD=B(t=(.12,0,0),h=(.22,0,0),l=(.50,1.28,0),r=(.50,1.28,0),el=.22,er=.22,a=(.18,.24),b=(-.16,.24),ka=.25,kb=.32,z=-.08); PULLL=B(t=(.06,.10,.30),h=(-.10,0,-.2),l=(1.0,.95,0),r=(.30,1.35,0),el=.75,er=.15,a=(.34,.22),b=(-.26,.24),ka=.4,kb=.3,z=-.12); PULLR=B(t=(.10,-.10,-.30),h=(-.16,0,.2),l=(.30,1.35,0),r=(1.0,.95,0),el=.15,er=.75,a=(-.22,.24),b=(.34,.22),ka=.3,kb=.4,z=-.12); SAG=B(t=(.20,0,.04),h=(.16,0,.06),l=(.40,1.20,0),r=(.40,1.20,0),el=.25,er=.25,a=(.10,.22),b=(-.10,.22),ka=.30,kb=.30,z=-.12)
def sky_gate(t,k=1.,r=92.,sp=1.): portal12(t,PT,r,k,sp)
def host_(t,c=None,k=1.,mv=None,g=None,sh_=False,guards=5,r=56.,**f):   # the judge in the middle, five who have names, and two hundred and sixty behind them
    c=V(c or FL_); legion(t,c+V((0,26,10)),k,260,r); mal(t,mv if mv is not None else FLYM,c.x,c.y,c.z+.6*sin(t*1.1),0.,sp=.95,fl=.05,**{**dict(spear=SPU),**f})
    for i in range(guards): s=(1,-1,1,-1,0)[i]; n=(1,1,2,2,3)[i]; soldier12(i,t,c.x+s*7.4*n,c.y+4.2*n,c.z+1.6*n-1.,0.,g,1.,.05)
# ================================================================ 1. heaven's judgment
op=S_('@open'); O1=op+.85; O2=AP('@open',.33); O3=AP('@open',.60)
@sh(0.)
def q_op1(t,u):   # the kingdom, as it is. and then a line of light where no light has ever been
    q=t-O1; k=ez(0,1.5,q,2.); court_(t,'war10','yardg',.55*k,amb=.6,glyph=0.,rune=.3,bend=.9*k,dg=.75*k,gr=150.); q>0 and sky_gate(t,k,88*k+.1,2.5-1.5*k); q>-.35 and d2('flare',PT,r=34*min(1,(q+.35)/.35)*(1-.6*k),k=1.,col=GLD); q>-.2 and d2('slit',tuple(PT-V((95*min(1,(q+.2)*3),0,0))),tuple(PT+V((95*min(1,(q+.2)*3),0,0))),w=3.*(1-k),col=GLD,k=1-k); shock(R1,t,O1+.25,PT,260,1.3); shock(R2,t,O1+.4,PT,330,1.5); floaters(t,1.); e=soft(u); shoot(V((-20,-118,30)).lerp(V((-9,-108,34)),e),V((0,70,48)).lerp(V((0,120,82)),ss(q,-.2,1.)),21,hand=.5+1.5*bump(q,0,.1,.4,1.2)); FL(O1+.05,(1,.84,.5),.5,.25)(t); emb_(20); t<.5 and d2('fade',k=1-t/.5)
ME_('portal',O1,.9,'fire',2)
@sh(O2)
def q_op2(t,u):   # underneath it: the clouds have begun to turn, and something is standing in the light
    q=t-O2; court_(t,'yardg','war10',.2,bend=1.,dg=1.,bolt=.4); sky_gate(t,1.,92,1.6); legion(t,PT+V((0,0,-4-30*ss(q,.2,2.4))),ss(q,.1,.9),260,46,0.,beat=6.); a=-.5+.55*soft(u); shoot((PT.x+sin(a)*62,PT.y-cos(a)*62,52+4*u),PT+V((0,6,-2-10*u)),19,hand=1.2,roll=.14-.16*u); skybeams(t,ss(q,0,1.),7,(0,PT.y-60),110,.50); d2('rays',PT,r=150,k=.7,col=(1,.82,.44)); emb_(22,1.,(1,.66,.24)); q<.35 and d2('blur',PT,k=.6*(1-q/.35))
MA_('host',O2+.1)
@sh(O3)
def q_op3(t,u):   # an army, and every one of them has his own way of falling
    q=t-O3; e=soft(u); court_(t,'yardg',None,0,bend=.8,dg=.8,bolt=.3); sky_gate(t,1.,92,1.); d=12*(1-e); host_(t,FL_+V((0,10-6*e,16-16*e)),lash=.15,sym=.8*ss(q,.4,1.3)); c=MAL.location; shoot(V((-13,FL_.y-44,FL_.z-14)).lerp(V((-5,FL_.y-31,FL_.z-6)),e),V((0,c.y+2,c.z+6.5)),21,hand=.9,roll=.06*(1-u)); lights(head(MAL),2.2,1,**GL); emb_(20,1.,(1,.66,.24)); d2('rays',PT,r=120,k=.5,col=(1,.80,.42))
MA_('wings0',O3+.2)
@sh(S_('m1')-.45)
def q_m1(t,u):   # all the way down to one face
    q=t-S_('m1')+.45; court_(t,'yardg',None,0,bend=.8,dg=.7,bolt=.2); sky_gate(t); host_(t,sayl='m1',sym=.6,guards=2); k=ez(0,.42,q); c=head(MAL); a=.34-.14*soft(u); d=lerp(34,8.2,k); shoot(c+V((sin(a)*d,-cos(a)*d,lerp(-5,-1.0,k))),c+V((0,0,.25)),31,hand=.6); lights(c,1.05,1,**GL); q<.42 and d2('blur',c,k=.95*(1-q/.42)); q<.4 and d2('lines',c,k=.9*(1-q/.4),col=(1,.80,.40)); eyes(MAL,(1,.62,.16),.35+.9*bump(q,.35,.42,.5,.9)); emb_(14,.8,(1,.66,.24))
MA_('rush0',S_('m1')-.45)
lk=S_('@links')
@sh(lk-.05)
def q_links(t,u):   # the chains on his arms have heard it too
    q=t-lk; k=ss(q,.0,.35); court_(t,'yardg',None,0,bend=.8,dg=.6,bolt=.2); sky_gate(t); c=FL_; v=track(q,[(0,FLYM),(.45,B(t=(.06,0,-.12),h=(.14,0,-.05),l=(1.25,.35,0),r=(1.05,.45,0),el=.9,er=.9,a=(.25,.06),b=(-.10,.06),ka=.35,kb=.55)),(9,B(t=(.06,0,-.12),h=(.14,0,-.05),l=(1.25,.35,0),r=(1.05,.45,0),el=.9,er=.9,a=(.25,.06),b=(-.10,.06),ka=.35,kb=.55))]); mal(t,v,c.x,c.y,c.z,0.,sp=.9,lash=.9*k); setm(CHM_,t=t*1.6,hot=.8*k); p=fist(MAL,'L'); [whips(t,[arc3(p,p+V((sin(j*2.1+t*3)*5,-3+2*cos(j*1.7+t*2),4+2.5*sin(j+t*4)))*k,(1.2*sin(t*5+j),0,1.5),30) for j in range(5)],.15,k,.5)] if k>.05 else None; d2('flare',p,r=3.4*k,k=.8*k,col=GLD); arcs(t,p,.8,2.2,(1,.78,.34),int(5*k),.05); shoot(p+V((2.6-.5*u,-8.4,-.3)),p+V((-.8,0,.3)),33,hand=.8+k); lights(p+V((-.5,0,.4)),1.1,1,**GL); emb_(16,1.,(1,.66,.24))
ME_('links',lk+.05,.12)
@sh(S_('m2')-.10)
def q_m2(t,u): court_(t,'yardg',None,0,bend=.8,dg=.7,bolt=.2); sky_gate(t); host_(t,sayl='m2',lash=.5,guards=2,smile=.25); cu(MAL,u,-.42,-.30,4.4,44,-.55,4.45,hand=.5); lights(head(MAL),1.,-1,**GL); eyes(MAL,(1,.62,.16),.4); emb_(14,.8,(1,.66,.24))
ar=S_('@army')
@sh(ar)
def q_army(t,u):   # the law, written under their feet as wide as a city
    q=t-ar; k=ez(.02,.55,q); court_(t,'yardg','blast',.25*bump(q,.0,.15,.3,1.2),bend=1.,dg=1.,bolt=.2,gold=.5*k); c=FL_; host_(t,lash=.4); JDG[1].set(t,c+V((0,22,-8)),60*k+.01,t*.16,1.5,1.,flat=True); JDG[2].set(t,c+V((0,22,-10)),92*k+.01,-t*.10,1.4,.6*k,flat=True); GRD[1].set(t,c+V((0,22,-13)),118*k+.01,t*.08,1.4,.5*k,flat=True); shock(R2,t,ar+.05,tuple(c+V((0,22,-8))),150,1.1); e=soft(u); shoot(c+V((-26,-40,62)).lerp(V((-12,-52,48)),e),c+V((0,18,-4)),18.5,hand=.8+1.6*max(0,1-q),roll=-.10+.12*u); d2('glow',c+V((0,20,-8)),r=70,k=.35*k,col=GLD); d2('rays',c+V((0,20,-8)),r=110,k=.55*k,col=(1,.80,.42)); [d2('trail',tuple(c+V((sin(i*.9)*70,22+cos(i*.9)*70,-8))),tuple(c+V((sin(i*.9)*72,22+cos(i*.9)*72,-8+60*k))),w=1.3,col=(1,.72,.28),k=.5*k) for i in range(7)]; FL(ar+.04,(1,.84,.5),.45,.16)(t)
ME_('seal0',ar+.04,.8,'fire',2)
# ================================================================ 2. the angel of judgment
wk=S_('@walk'); W2=AP('@walk',.40); W3=AP('@walk',.66); STW=[wk+.25+.58*i for i in range(4)]; [MA_('foot%d'%i,x) for i,x in enumerate(STW) if x<W2]
def smoke12(t,k=1.,r=24.): smoke9(t,(0,4,0),r,k,3.2)
@sh(wk)
def q_w1(t,u):   # he has been walking since he remembered. nobody has told him to stop
    court_(t,'yard'); k=t-wk; go(KA,t,wk-.6,wk+3.2,(0.,2.),(0.,-11.5)); [(P(KA,'tail.'+S,.25+.12*sin(t*6+s)),P(KA,'tip.'+S,.3+.16*sin(t*7+s))) for S,s in(('L',1),('R',-1))]; face(KA,t,angry=.25,sad=.25); arm10(t,.7,1.,2.2); goldeyes(.9); y=KA.location.y; shoot((3.4-.9*soft(u),y-12.5,.9),(0,y,4.2),25,hand=.6); lights(head(KA),.85,1,**IS); smoke12(t); emb_(20); floaters(t,1.)
@sh(W2)
def q_w2(t,u):   # something behind the sky holds its breath, and so does he
    q=t-W2; court_(t,'yard','yardg',.9*ss(t,W3-.1,W3+.1),dg=.5*ss(t,W3-.15,W3)); he(t,track(q,[(0,'stand'),(.35,B(t=(-.02,0,.18),h=(.02,0,.50),l=(.12,.18,0),r=(.10,.16,0),el=.35,er=.3,a=(.06,.08),b=(-.06,.08))),(.9,B(t=(-.02,0,.18),h=(.02,0,.50),l=(.12,.18,0),r=(.10,.16,0),el=.35,er=.3,a=(.06,.08),b=(-.06,.08)))]),*A0,pi*0,wide=.35*ss(q,.3,.5),angry=.2); cu(KA,u,.30,.12,5.0,42,-.15,4.45,hand=.35); lights(head(KA),.7,1,**IS); emb_(14)
@sh(W3)
def q_w3(t,u):   # gold, where it was always red
    q=t-W3; f=bump(q,.0,.06,.25,1.1); court_(t,'yard','blast',.9*f+.1,bend=.6*ss(q,0,.8),dg=1.); he(t,track(q,[(0,'stand'),(.30,LOOKU_,'o'),(9,LOOKU_)]),*A0,0,wide=.6,angry=.1); c=V((0,60,120)); d2('flare',c,r=46*(.4+f),k=.9,col=GLD); d2('rays',c,r=140,k=.9*f+.3,col=(1,.84,.46)); d2('glow',c,r=70,k=.5*f+.2,col=GLD); shock(R1,t,W3,c,190,1.1); shock(R2,t,W3+.1,c,260,1.3); e=soft(u); shoot(V((2.2,-20.5,.8)).lerp(V((1.4,-21.8,.7)),e),V((0,-12,7.2)),20,hand=.7); lights(head(KA),.8+1.2*f,1,**GL); FL(W3,(1,.86,.5),.55,.18)(t); dustring(t,W3+.1,(0,-13,.1),18,.5); emb_(18,1.,(1,.6,.2))
ME_('skyflash',W3,.5,'fire',2)
ld=S_('@land'); LI=ld+.42; LA_2=ld+.46; L3=ld+1.30
@sh(ld)
def q_la1(t,u):   # a star with a name on it
    q=t-ld; k=min(1,q/.42); p=V((30,150,210)).lerp(V((M0.x,M0.y,1)),k**1.3); court_(t,'yardg','blast',k,bend=.6,dg=1.,bolt=0); he(t,LOOKU_,*A0,pi,wide=.8); d2('trail',tuple(p),tuple(V((30,150,210)).lerp(V((M0.x,M0.y,1)),max(0,k-.35))),w=6.,col=(1,.78,.34),k=1.); d2('flare',p,r=13,k=1.,col=GLD); d2('glow',p,r=24,k=.9,col=GLD); OWG.set(t,p,3.2+2*k,1.); shoot((-8,-27,2.0),V((3,2,16)).lerp(V((0,2,5)),k),17,hand=1.5); d2('lines',p,k=.6,col=(1,.8,.4)); lights(head(KA),1.,1,**GL)
MA_('comet',ld)
def landed(t,**f):   # the floor remembers where he came down
    q=t-LI; a=f.pop('a','yardg'); return court_(t,a,'yardj',ss(q,.2,1.6),**{**dict(lit=.75*max(.25,1-q*.18),lr=17,cx=M0.x,cy=M0.y,gold=.9,gr=40.,dg=.55,bend=.35,bolt=.4),**f})
@sh(LI)
def q_la2(t,u):   # the ground gives first
    q=t-LI; landed(t,lr=6+20*ez(0,.35,q)); mal(t,track(q,[(0,'duck'),(.30,'duck'),(.95,PRD)]),*M0,0.,sp=.55+.55*ez(.10,.5,q)-.25*ss(q,.6,.9),fl=.45*(1-ss(q,.0,.5)),spear=None,lash=.9*max(0,1-q),angry=.7); goldblow(t,LI,(0,M0.y,1.2),1.7,8.); shock(R1,t,LI,(0,M0.y,.3),60,1.); rings10(t,LI,(0,M0.y,0),38,3,.10,1.0,1.,False); SH_=S3 if 'S3' in globals() else S2; SH_.burst(t,LI,(0,M0.y,.2),15,18,.5,90); slabs(t,LI,(0,M0.y,0),(4.,11.),2.6,54,1.,9.,1.); floorbolts(t,(0,M0.y),20,7,max(0,1-q)); e=ez(0,.8,q); shoot(V((4.5,-13,1.0)).lerp(V((3.4,-15.5,.8)),e),(0,M0.y,5.6),19.5,hand=2.4*max(.25,1-q*1.2)); lights(head(MAL),1.3,1,**GL); q<.5 and d2('blur',(0,M0.y,3),k=.9*(1-q/.5)); emb_(24,1.2,(1,.62,.2))
ME_('land',LI,2.2,'clash',4)
@sh(L3)
def q_la3(t,u):   # he gets up as if he had all the time there is. he has
    q=t-L3; landed(t); mal(t,track(q,[(0,B(t=(.3,0,0),h=(.25,0,0),l=(.5,.4,0),r=(.9,.42,0),el=.6,er=1.,a=(.5,.1),b=(-.2,.1),ka=.8,kb=.5)),(.8,PRD),(9,PRD)]),*M0,0.,sp=.55+.35*ss(q,.1,.8),fl=.05,spear=SPU,sym=ss(q,.3,1.),angry=.5); SLB and slabs(t,LI,(0,M0.y,0),(4.,11.),2.6,54,1.,9.,1.); he(t,B(t=(.08,0,-.1),h=(-.06,0,.1),l=(.5,.3,0),r=(.5,.3,0),el=.6,er=.6,a=(.25,.1),b=(-.25,.1),ka=.25,kb=.3),*A0,pi,angry=.4); dustring(t,LI,(0,M0.y,.2),24,.9); shoot(sway((6.2,-19.6,2.4),(5.2,-19.,2.8),u),(.5,M0.y-3,6.2),21,hand=.6); lights(head(MAL),1.5,1,**GL); lights(head(KA),.35,-1,**GL); emb_(22,1.,(1,.62,.2))
ME_('spear',L3+.5)
def talk1(t,va='stand',vm=PRD,ma={},ka={},sp=SPU,**h):   # fifteen paces of cracked stone between them
    landed(t,**h); mal(t,vm,*M0,0.,**{**dict(sp=.62,spear=sp,sym=.9),**ma}); he(t,va,*A0,pi,**ka)
TIRED=B(t=(.0,0,.06),h=(-.02,0,-.08),l=(.10,.16,0),r=(.12,.16,0),el=.35,er=.35,a=(.05,.08),b=(-.06,.08))
@sh(S_('k1')-.10)
def q_k1(t,u): talk1(t,TIRED,ka=dict(sayl='k1',angry=.35)); cu(KA,u,-.34,-.24,4.7,42,-.15,4.45,hand=.35); lights(head(KA),.75,1,**IS); emb_(14)
@sh(S_('m3')-.10)
def q_m3(t,u): talk1(t,ma=dict(sayl='m3',sym=1.)); cu(MAL,u,.30,.14,7.4,36,-1.9,4.0,hand=.4); lights(head(MAL),1.35,1,**GL); emb_(16,.9,(1,.6,.2))
@sh(S_('k2')-.10)
def q_k2(t,u): talk1(t,B(t=(.05,0,-.1),h=(.04,0,.05),l=(.16,.18,0),r=(.16,.18,0),el=.5,er=.5,a=(.08,.08),b=(-.08,.08)),ka=dict(sayl='k2',angry=.45,sad=.25)); cu(KA,u,.28,.20,3.9,46,-.05,4.55,hand=.3); lights(head(KA),.75,-1,**IS); emb_(12)
@sh(S_('m4')-.10)
def q_m4(t,u):   # over his shoulder: how much of him there is
    q=t-S_('m4'); talk1(t,TIRED,track(q,[(0,PRD),(1.5,PRD),(2.1,B(t=(-.04,0,.12),h=(.10,0,-.1),l=(.9,.35,0),r=(.95,.42,0),el=.9,er=1.0,a=(.10,.12),b=(-.10,.12))),(9,PRD)]),ma=dict(sayl='m4')); shoot(sway((3.0,-19.4,4.9),(2.4,-18.8,5.1),u),(-.35,M0.y,5.9),27,hand=.4); lights(head(MAL),1.5,-1,**GL); rim((-5,-9,9),(0,-13,4),700,(1,.5,.2)); emb_(16,.9,(1,.6,.2))
M4B=S_('m4')+(E_('m4')-S_('m4'))*.50
@sh(M4B)
def q_m4b(t,u): talk1(t,ma=dict(sayl='m4')); cu(MAL,u,-.34,-.26,4.6,42,-.5,4.5,hand=.35); lights(head(MAL),1.,-1,**GL); eyes(MAL,(1,.62,.16),.3); emb_(12,.8,(1,.6,.2))
@sh(S_('k3')-.10)
def q_k3(t,u): talk1(t,B(t=(-.02,0,0),h=(-.08,0,0),l=(.14,.18,0),r=(.16,.18,0),el=.55,er=.55,a=(.06,.09),b=(-.06,.09)),ka=dict(sayl='k3',angry=.55)); cu(KA,u,-.16,-.06,4.1,46,-.25,4.5,hand=.3); lights(head(KA),.8,1,**IS); emb_(14)
@sh(S_('m5')-.28)
def q_m5(t,u):   # one hand, and the conversation is over
    q=t-S_('m5'); landed(t); mal(t,track(q,[(-.28,PRD),(.02,RAISM,'x'),(9,RAISM)]),*M0,0.,sp=.75,spear=SPU,sayl='m5',sym=1.,lash=.7*ss(q,-.1,.2),angry=.9); p=fist(MAL,'L'); k=ss(q,-.15,.15); JSM[0].set(t,p+V((0,-.7,.2)),1.9*k+.01,t*2,1.5,k,face=0.); d2('flare',p,r=3*k,k=.8*k,col=GLD); cu(MAL,u,.24,.16,5.6,38,-.9,4.5,hand=.6); lights(head(MAL),1.3,1,**GL); emb_(16,1.,(1,.6,.2))
MA_('hand',S_('m5')-.1)
# ================================================================ 3. divine binding
er=S_('@erupt'); ER2=er+.52
G0=[V(p) for p in((-6,-16,0),(6,-15,0),(-4,-7,0),(4.5,-8,0),(-9,-10,0),(9,-10,0),(0,-20,0),(0,-5,0))]
def lash12(t,t0,G,tgt,hgt=9.,size=.26,n=12,hot=.3,sp=3.,reach=1.):   # out of the floor, up, and over, like snakes that know a name
    L=[]
    for j,p in enumerate(G[:n]):
        q=(t-t0-.045*j)*sp
        if q<=0: L.append(np.tile(np.array(p,float)+[0,0,-9],(4,1))); continue
        k=1-math.exp(-q); T_=V(tgt) if not isinstance(tgt,list) else V(tgt[j]); d=(T_-V(p)); u=np.linspace(0,1,40)*k; w=.9*np.sin(u*9-t*9+j*2)*u*(1-u)*2; sd=V((-d.y,d.x,0)).normalized() if d.xy.length>.01 else V((1,0,0)); L.append(np.stack([p[0]+d.x*reach*u**1.5+sd.x*w*1.6,p[1]+d.y*reach*u**1.5+sd.y*w*1.6,np.maximum(.05,p[2]+d.z*u+hgt*np.sin(pi*np.minimum(1,u*.96+.02))**.8)],1))
    whips(t,L,size,1.,hot); [(JSM[j%12].set(t,V(p)+V((0,0,.14)),2.1*ez(0,.12,t-t0-.045*j)+.01,t*2,1.4,1.,flat=True),d2('flare',V(p)+V((0,0,.4)),r=2.4,k=.6*max(0,1-(t-t0-.045*j)),col=GLD)) for j,p in enumerate(G[:n]) if t>t0+.045*j]; [d2('flare',tuple(l[-1]),r=1.3,k=.6,col=GLD) for l in L]; return L
@sh(er)
def q_er1(t,u):   # eight gates open round him at once
    q=t-er; landed(t,a='yardj' if 0 else 'yardg',gold=1.); he(t,track(q,[(0,'guard'),(.2,B(t=(.1,0,.4),h=(-.1,0,-.5),l=(.9,.6,0),r=(.9,.6,0),el=.8,er=.8,a=(.35,.15),b=(-.3,.15),ka=.5,kb=.5,z=-.15)),(9,'guard')]),*A0,pi,wide=.7); mal(t,RAISM,*M0,0.,sp=.8,spear=SPU,lash=.8); lash12(t,er,G0,(0,-13,4.),10.); [S2.burst(t,er+.02*i,tuple(G0[i]),7,14,.20,50) for i in(0,)]; dustring(t,er,(0,-13,.1),15,.9); shock(R2,t,er,(0,-13,.2),26,.7); shoot(sway((13,-33,15),(10.5,-31,13),u),(0,-10.5,4.6),21,hand=1.8,roll=-.08); lights(head(KA),.9,1,**GL); emb_(18,1.,(1,.6,.2)); MSP_burst(t,er,(0,-13,.4),16)
ME_('chainsup',er,1.2,'fire',2)
@sh(ER2)
def q_er2(t,u):   # seen from inside
    q=t-ER2; landed(t,gold=1.); he(t,B(t=(.1,0,.3),h=(-.34,0,-.3),l=(.9,.6,0),r=(.9,.6,0),el=.8,er=.8,a=(.35,.15),b=(-.3,.15),ka=.5,kb=.5,z=-.15),*A0,pi,wide=.8,angry=.5); lash12(t,er-.1,G0,(0,-13,2.),13.,.30,sp=2.6); shoot((1.9-.6*u,-6.8,.7),(0,-13,6.2),19,hand=2.,roll=.12*u); lights(head(KA),1.,-1,**GL); d2('lines',head(KA),k=.5*u,col=(1,.78,.36)); emb_(18,1.,(1,.6,.2))
dg=S_('@dodge'); D_=[AP('@dodge',k) for k in(0,.20,.42,.62,.82)]
def dghost(t,f,n=4,dt=.035,al=.6): gho(t,f,n,dt,al)
def leap(r,q,ks): r is not None; return track(q,ks)
@sh(D_[0])
def q_dd1(t,u):   # the first one he lets go by
    q=t-D_[0]; landed(t,gold=1.); ks=[(0,'guard'),(.14,'duck','x'),(.34,'fly','o'),(.8,'land' if 'land' in PO else 'duck')]
    def f(r,x): w=x-D_[0]; pose(r,track(w,ks)); body(r,-4.5*ez(.10,.50,w,2.),-13.,1.1*sin(pi*min(1,max(0,(w-.14)/.45)))*1.6,yaw=pi-.5,pitch=-.15,roll=-2*pi*ss(w,.16,.56),sc=1.)
    dghost(t,f); f(KA,t); face(KA,t,angry=.6,wide=.3); goldeyes(1.); L=[arc3(G0[j]+V((0,8,0)),V((0,-13-3*ez(.0,.22,q),3.4))+V((0,-26*ez(.05,.4,q),-3))+V((j*.8-1.2,0,0)),(0,0,2.5),40) for j in range(4)]; whips(t,L,.30,1.,.5); [d2('trail',tuple(l[-1]),tuple(l[-14]),w=.9,col=(1,.72,.28),k=.8) for l in L]; hit(t,D_[0]+.24,(0,-22,.4),GLD,3.4,.8); S2.burst(t,D_[0]+.24,(0,-22,.2),9,15,.22,50); dustring(t,D_[0]+.24,(0,-22,.1),9,.6); shoot((-13+1.5*u,-20,1.6),(-1.5,-13,3.4),23,hand=1.6); lights(chest(KA),1.,1,**GL); d2('speed',k=.4) if 0 else None; emb_(16)
ME_('dodge0',D_[0]+.16); ME_('stab0',D_[0]+.24,.9)
@sh(D_[1])
def q_dd2(t,u):   # the second one goes over him so slowly that he can read it
    q=(t-D_[1])*.42; tt=D_[1]+q; landed(tt,gold=1.); he(tt,B(t=(-.95+.1*u,0,.1),h=(.1,0,0),l=(-.6,.45,0),r=(.9,1.0,0),el=.3,er=.3,a=(.9,.15),b=(.5,.2),ka=1.5,kb=1.45,z=-1.0),-4.5,-13,0,pi,wide=.6,angry=.3); c=head(KA); y=c.y; L=[arc3((-5.3+.9*j,y+15,4.4+.5*j),(-5.0+.9*j,y-9-20*u,c.z+.95+.42*j),(0,0,-.25),40) for j in range(2)]; whips(tt,L,.27,1.,.6); shoot(c+V((-7.4+.8*u,5.4-.9*u,.5)),c+V((.5,.2,.35)),33,hand=.3); lights(c,.75,1,**GL); MSP.set(np.array(c)+(MSP.u[:,:3]-.5)*[7,16,4]+[0,0,.8],.035*(.3+MSP.u[:,4])); d2('warp',c+V((0,0,1)),kind='ring',r=5,k=.5); d2('grade',mode='drain',k=.15)
ME_('slow0',D_[1])
@sh(D_[2])
def q_dd3(t,u):   # then they all want him at once
    q=t-D_[2]; landed(t,gold=1.); X_=lambda x:lerp(-9,13,min(1.1,max(-.1,(x-D_[2])/(D_[3]-D_[2]))))
    def f(r,x): a=(x-D_[2])*13; run(r,a); put(r,X_(x),-16+1.2*sin(X_(x)*.3),0,yaw=pi/2,sc=1.); lift(r,.10*abs(cos(a)))
    dghost(t,f,3,.045,.32); f(KA,t); P(KA,'torso',.45); face(KA,t,angry=.6); goldeyes(1.); x=X_(t); L=[]; H_=[D_[2]+.09*j for j in range(7)]
    for j,h in enumerate(H_): xh=X_(h)-1.6; k=ez(-.10,.02,t-h,2.); s=V((xh-5,4-j,24)); L.append(arc3(s,s.lerp(V((xh,-16+(j%2)*1.5,-.3)),k),(0,0,1.5*(1-k)),40)); hit(t,h,(xh,-16,.3),GLD,2.2,.55)
    whips(t,L,.28,1.,.5); S2.burst(t,H_[2],(X_(H_[2]),-16,.2),8,14,.2,50); dustring(t,H_[3],(X_(H_[3]),-16,.1),10,.7); shoot((x+4.5,-29,1.7),(x-1.2,-15.5,3.4),22,hand=1.6); lights(chest(KA),1.,-1,**GL); d2('lines',chest(KA),k=.35,col=(1,.8,.45)); emb_(16)
[ME_('stab%d'%(i+1),D_[2]+.18*i+.02,.35) for i in range(4)]; MA_('runn',D_[2])
@sh(D_[3])
def q_dd4(t,u):   # two of them meet where his head was
    q=t-D_[3]; landed(t,gold=1.); H=D_[3]+.30
    def f(r,x): w=x-D_[3]; pose(r,track(w,[(0,'duck'),(.12,'fly','x'),(.9,'limp')])); body(r,lerp(8,1.5,ez(0,.75,w,1.6)),-14,3.4*sin(pi*min(1,w/.85))+.2,yaw=pi,pitch=2*pi*ss(w,.10,.72),sc=1.)
    dghost(t,f,3,.045,.32); f(KA,t); face(KA,t,angry=.6); goldeyes(1.); k=ez(.06,.30,q,1.5); c=V((5.0,-14,4.4)); L=[arc3((22,-4,17),V((22,-4,17)).lerp(c,k),(0,0,2),40),arc3((-15,-22,15),V((-15,-22,15)).lerp(c,k),(0,0,2),40),arc3((12,-25,0),V((12,-25,0)).lerp(c,k),(0,0,4),40),arc3((-2,-2,0),V((-2,-2,0)).lerp(c,k),(0,0,4),40)]; whips(t,L,.32,1.,.6); hit(t,H,tuple(c),GLD,5,1.2); MSP_burst(t,H,c,26); d2('sparks',c,q=min(.99,max(0,t-H)/.5),r=8,col=(1,.84,.46),n=26,seed=4) if t>H else None; shock(R3,t,H,tuple(c),14,.45,(pi/2,0,0),.5); shoot(sway((2,-29,5),(1,-27.4,4.4),u),(2.8,-14,4.6),23,hand=1.6,roll=.08-.14*u); lights(chest(KA),1.,1,**GL); emb_(16)
ME_('clink',D_[3]+.30,1.1,'clash',2)
@sh(D_[4])
def q_dd5(t,u):   # his feet find the floor, and his hand finds the light
    q=t-D_[4]; landed(t,gold=1.); he(t,track(q,[(0,'duck'),(.25,'duck'),(.6,'wind')]),-1.5+1.8*(1-ez(0,.5,q)),-14,0,pi-.25,angry=.75,am=.5); [d2('sparks',foot(KA,S),q=min(.99,q/.5),r=2.4,col=(1,.60,.2),seed=i) for i,S in enumerate('LR') if q<.5]; p=fist(KA); k=ss(q,.1,.5); origin10(t,p,.75*k,.62,2,0.) if k>.02 else None; streams(t,KA,k,4); cu(KA,u,-.5,-.36,6.0,40,-1.0,3.9,hand=.9); lights(head(KA),.9,1,**GL); emb_(16)
ME_('skid',D_[4]+.02)
st=S_('@step'); ST2=st+.62; ST3=AP('@step',.66); BH=V((0,9.5,0))   # behind him
@sh(st)
def q_st1(t,u):   # the sign under his feet, and then nobody is standing on it
    q=t-st; landed(t,gold=1.); k=1-ss(q,.46,.52); he(t,track(q,[(0,'wind'),(.4,'duck'),(.5,'duck')]),-1.5,-14,0,pi,angry=.8,sc=max(.01,1.)); k<.5 and [setattr(c,'hide_render',True) for c in KA.children]; stepmark(0,t,st+.12,(-1.5,-14),0,5.5,1.2); stepmark(1,t,st+.22,(-1.5,-14),.5,8.5,1.1); aura10(t,.7*k,.9,3) if k>.5 else None; q>.46 and (d2('slit',(-1.5,-14,-.2),(-1.5,-14,9),w=2.2*(1-(q-.46)/.16),col=GLD,k=1.),shock(R3,t,st+.46,(-1.5,-14,.3),18,.5)); shoot(sway((5.5,-25.,1.0),(4.6,-24,1.1),u),(-1.4,-13.6,3.6),23,hand=.9); lights((-1.5,-14,4.6),.9,1,**GL); MSP_burst(t,st+.46,(-1.5,-14,3),18); emb_(16,1.,(1,.7,.3))
ME_('stepoff',st+.46,.4)
RP=[V((-1.5,-14,0)),V((-12,-9,0)),V((-10,2,0)),V((-7,10,0)),V((-1,12,0)),BH]
def road(x): s=min(len(RP)-1.001,max(0,x*(len(RP)-1))); i=int(s); return RP[i].lerp(RP[i+1],s-i)
@sh(ST2)
def q_st2(t,u):   # five places at once, and all of them are him
    q=t-ST2; d=ST3-ST2; k=min(1,q/(d*.78)); landed(t,gold=1.); mal(t,RAISM,*M0,-.0,sp=.7,spear=SPU,lash=.5)
    for i in range(5):
        p=RP[i+1]; a=max(0,1-abs(k*5-(i+.8))*.42) if k*5>i else 0
        if a>.02: ghost(i,lambda g,i=i,p=p:(pose(g,PO[('wind','fly','duck','hook','wind')[i]]),put(g,p.x,p.y,(0,.8,.0,.9,0)[i],yaw=yw(RP[i],RP[i+1]),sc=1.)),.95*a)
        stepmark(i,t,ST2+d*.78*(i/5),(p.x,p.y),i,3.8,.7)
    pts=[road(k*j/20) for j in range(21)]; sharp(t,max(ST2,t-.02),pts,.55,.6); p=road(k); d2('flare',p+V((0,0,3)),r=6,k=.9,col=GLD); d2('trail',tuple(p+V((0,0,3))),tuple(road(max(0,k-.16))+V((0,0,3))),w=2.2,col=(1,.80,.40),k=1.); shoot(sway((-26,-14,11),(-24,-8,9),u),(-3.5,0,3.0),22,hand=1.2); lights(head(MAL),1.2,-1,**GL); emb_(14,1.,(1,.7,.3))
[MA_('dash%d'%i,ST2+.12*i) for i in range(4)]
@sh(ST3)
def q_st3(t,u):   # the judge feels the light on the back of his neck
    q=t-ST3; landed(t,gold=1.); mal(t,track(q,[(0,RAISM),(.25,RAISM),(.5,B(t=(-.07,0,-.30),h=(.02,0,-.70),l=(1.2,.25,0),r=(.95,.42,0),el=.55,er=1.0,a=(.12,.12),b=(-.12,.12)))]),*M0,0.,sp=.55,spear=SPU,wide=.3*ss(q,.3,.4)); he(t,track(q,[(0,'duck'),(.18,'wind','x'),(9,'wind')]),4.2,8.6,5.4*ez(-.1,.15,q),0.15,angry=.9); p=fist(KA); origin10(t,p,1.,.8,2,0.); aura10(t,.5,.9,3); stepmark(2,t,ST3,(4.2,9,5.2),0,4.4,.8); d2('flare',p,r=5,k=1.,col=GLD); shoot(sway((-3.0,-11.5,2.6),(-2.2,-10.8,2.9),u),(1.3,4.0,7.9),22,hand=.7); lights(head(MAL),1.,1,**GL); lights(head(KA),1.,-1,**GL); q<.14 and d2('slit',(4.2,8.6,4),(4.2,8.6,13),w=2*(1-q/.14),col=GLD,k=1.); emb_(14,1.,(1,.7,.3))
ME_('appear',ST3+.02)
sk=S_('@strike'); K1=sk+.16; K2=sk+.62; K3=AP('@strike',.66); MT=V((0,1.2,0))
def clash12(t,push=0.,**f):   # fist against forearm
    q=t-K1; landed(t,**{**dict(gold=1.,lit=.9,lr=24),**f}); s=-1.3*ez(0,.5,q) if q>0 else 0; mal(t,track(q,[(-.16,RAISM),(-.02,BLKM,'x'),(9,BLKM)]),MT.x,MT.y+s,0,pi,sp=.8,spear=((-.5,.4,.8),-1.5) if 0 else None,angry=.3,lash=.8*max(0,1-abs(q)*1.5)); he(t,track(q,[(-.16,'wind'),(0,'punch','x'),(9,'punch')]),.9,MT.y+s+4.7+2.4*(1-ez(-.14,.0,q)),2.1,0.,angry=1.,am=.4); return V(at(MAL,'armL.L',(MAL['ax'],-.5,2.6)))
@sh(sk)
def q_sk1(t,u):   # everything he remembers, in one fist
    q=t-K1; p=clash12(t,lr=6+24*ez(0,.3,q)); goldblow(t,K1,tuple(p),1.6,6.,False); rings10(t,K1,(0,MT.y+2,0),40,3,.09,.9,1.,False); arcs(t,p,1.5,3,(1,.86,.5),6 if q>0 else 2,.06); q<0 and (d2('trail',tuple(fist(KA)),tuple(fist(KA)+V((0,7,1.5))),w=2.,col=(1,.80,.4),k=1.)); shoot(sway((12.5,4.8,3.6),(13.5,4.2,3.2),u),(0,MT.y+2.0,5.5),21,hand=2.); lights(head(MAL),1.1,1,**GL); lights(head(KA),.9,-1,**GL); d2('blur',p,k=.9*max(0,1-abs(q)/.3)); emb_(20,1.2,(1,.7,.3))
ME_('block',K1,1.9,'clash',5)
@sh(K2)
def q_sk2(t,u):   # the courtyard takes it. the kings take it. he does not
    q=t-K1; p=clash12(t,a='blast' if q<.3 else 'yardg',lr=14+34*ez(0,.9,q)); [shock(R_,t,K1+.38+.08*i,(0,MT.y+2,.4+i),70-10*i,1.1) for i,R_ in enumerate((R1,R2,R3))]; DWG.set(t,(0,MT.y+2,0),(4+46*ez(.4,1.1,q),)*3,.55*(1-ss(q,.5,1.2))); S2.burst(t,K1+.4,(0,2,.3),20,18,.4,90); slabs(t,K1+.38,(0,MT.y+2,0),(7.,17.),2.4,54,1.,9.,1.); d2('glow',p,r=16,k=.6*(1-ss(q,.5,1.1)),col=GLD); floaters(t,1.); shoot(V((-26,-28,17)).lerp(V((-31,-34,21)),ez(.4,1.3,q)),(0,5,5),20,hand=2.2); lights(p,1.8,1,**GL); emb_(20,1.,(1,.7,.3))
ME_('ring1',K2,1.)
@sh(K3)
def q_sk3(t,u):   # he has moved one step. he looks at it as if it were somebody else's
    q=t-K3; p=clash12(t); d2('flare',p,r=2.6+.4*sin(t*40),k=.8,col=GLD); arcs(t,p,1.2,2.4,(1,.86,.5),4,.05); cu(MAL,u,-.30,-.20,4.3,44,-.35,4.55,hand=.5); lights(head(MAL),1.,1,**GL); eyes(MAL,(1,.62,.16),.5); emb_(14,1.,(1,.7,.3))
@sh(S_('m6')-.08)
def q_m6(t,u):   # it is the pity that is hard to forgive
    q=t-S_('m6'); landed(t,gold=.8); mal(t,track(q,[(-.1,BLKM),(.5,PRD),(9,PRD)]),0,0,0,pi,sp=.7,spear=SPU,sayl='m6',smile=.45,angry=.25); he(t,track(q,[(-.1,'punch'),(.4,'hurt'),(1.,'guard')]),.6,AB.y+1.5*ss(q,0,.5)-1.5,1.9*(1-ss(q,0,.45)),0.,angry=.7); cu(MAL,u,.32,.20,5.2,40,-.9,4.45,hand=.4); lights(head(MAL),1.2,-1,**GL); emb_(14,.9,(1,.6,.2))
M6B=S_('m6')+(E_('m6')-S_('m6'))*.55
@sh(M6B)
def q_m6b(t,u): landed(t,gold=.8); mal(t,PRD,0,0,0,pi,sp=.7,spear=SPU,sayl='m6'); he(t,'guard',*AB,0.,angry=.6,wide=.2); cu(KA,u,.30,.22,4.9,42,-.2,4.4,hand=.4); lights(head(KA),.85,1,**GL); emb_(14,.9,(1,.6,.2))
# ---------------------------------------------------------------- the sky closes its hand
sy=S_('@sky'); Y2=AP('@sky',.27); Y3=AP('@sky',.50); Y4=AP('@sky',.76); MH=V((0,-8,7.5))   # where he hangs while he does it
def judge_(t,k=1.,a='yardg',b='yardj',kk=.4,sayl=None,v=UPS,amp=1.,**h): court_(t,a,b,kk,**{**dict(gold=.8,gr=60.,dg=.9*k,bend=1.*k,bolt=.3),**h}); mal(t,v,MH.x,MH.y,MH.z*k+.4*sin(t*1.3)*k,pi,sp=1.,fl=.15,lash=.9*k,sayl=sayl,amp=amp,angry=.8)
def skywheel(t,k,z=62.,c=(0,4),r=40.): JDG[0].set(t,(c[0],c[1],z),r*k+.01,t*.24,1.5,min(1,k*1.2),flat=True); JDG[1].set(t,(c[0],c[1],z+7),r*1.55*k+.01,-t*.14,1.4,.65*k,flat=True); GRD[0].set(t,(c[0],c[1],z+14),r*2.1*k+.01,t*.09,1.4,.5*k,flat=True); d2('glow',(c[0],c[1],z),r=r*1.2,k=.35*k,col=GLD); d2('rays',(c[0],c[1],z),r=r*1.9,k=.55*k,col=(1,.80,.42))
@sh(sy)
def q_sy1(t,u):   # both hands, and the sky obeys
    q=t-sy; k=ss(q,.1,.9); judge_(t,k,v=track(q,[(0,PRD),(.7,UPS),(9,UPS)])); skywheel(t,ez(.35,1.5,q,2.)); he(t,'guard',*AB,0.); shock(R1,t,sy+.45,(0,4,60),80,1.1); e=soft(u); c=MAL.location; shoot(V((-7.0,13.5,6.0)).lerp(V((-5.8,15.0,4.6)),e),V((0,c.y,c.z+6.6)),17,hand=.9,roll=.05); lights(head(MAL),1.6,1,**GL); dustring(t,sy+.15,(0,-12,.1),12,.35,None,9); emb_(20,1.,(1,.62,.2))
ME_('wheel',sy+.45,.7,'fire',2)
@sh(Y2)
def q_sy2(t,u):   # from above the law, everybody is very small
    q=t-Y2; judge_(t,1.); skywheel(t,1.,40.,(0,4),30.); he(t,LOOKU_,*AB,0.,wide=.6); loose(t,(0,8,0),.9*ss(q,.1,.9),12,11.,38.,.6,.5); e=soft(u); shoot(V((3,-3,104)).lerp(V((1,0,92)),e),(0,5,0),19,hand=.7,roll=.5*u-.25); [d2('flare',(cos(i*.785+t*.3)*21,4+sin(i*.785+t*.3)*21,40),r=6,k=.5,col=GLD) for i in range(8)]; emb_(14,.9,(1,.62,.2)); lights((0,8,5),2.,1,**GL)
MA_('wheel2',Y2)
@sh(Y3)
def q_sy3(t,u):   # it comes down link by link
    q=t-Y3; judge_(t,1.); skywheel(t,1.,58.,(0,8),34.); he(t,LOOKU_,*AB,0.,wide=.7,angry=.3); loose(t,(0,8,0),ss(q,-.2,.9),12,8.5,44.,1.1,.42); shoot(sway((1.5,1.6,2.4),(1.0,2.0,2.2),u),(0,8.6,9.0),15,hand=.9,roll=.14*u); lights(head(KA),1.2,1,**GL); d2('rays',(0,8,58),r=70,k=.6,col=(1,.82,.44)); emb_(20,1.,(1,.62,.2))
MA_('descend',Y3)
@sh(Y4)
def q_sy4(t,u):   # and far away, on his throne, a king who knows this technique leans forward
    q=t-Y4; fort_(t,'king9','eye10',.4,gold=.55,win=2.2); vk(t,track(q,[(0,SITK0),(.9,SITK1),(9,SITK1)]),*VS,angry=.35,lit=1); cu(VK,u,.34,.22,5.6,38,-.7,4.3,hand=.4); lights(head(VK),1.7,1,(1,.80,.56),(1,.26,.09)); d2('rays',(0,78,38),r=40,k=.5,col=(1,.78,.40)); emb_(18)
cg=S_('@cage'); C2=AP('@cage',.45)
def caged(t,k,brk=0.,r=7.6,sz=1.,al=.5): c=(AB.x,AB.y,3.6); barrier(t,c,r*sz,1.,cg+.55,brk,True,al); return c
@sh(cg)
def q_ca1(t,u):   # a wall of his own light, and twelve chains that lean on it
    q=t-cg; judge_(t,1.); skywheel(t,1.,58.,(0,8),34.); he(t,'blockup',*AB,0.,angry=.6); k=ez(0,.2,q); c=caged(t,k,0.,7.6,k+.01); R_=7.6; L=[]
    for j in range(10): s=V(SRC[j])*1.35+AB; d=(s-V(c)).normalized(); d.z=max(.12,d.z); d.normalize(); e_=V(c)+d*R_*1.03; g=ez(.25+.03*j,.55+.03*j,q); tip=s.lerp(e_,g); ax=d.cross(V((0,0,1))).normalized(); wr=[tuple(V(c)+(Matrix.Rotation(a,3,ax)@d)*R_*1.04) for a in np.linspace(0,1.0*ss(q,.55+.03*j,1.2),14)] if g>=1 else []; L.append(np.concatenate([arc3(s,tip,(0,0,2*(1-g)),26),np.array(wr)]) if wr else arc3(s,tip,(0,0,2*(1-g)),30))
    whips(t,L,.34,1.,.4); [hit(t,cg+.55+.03*j,tuple(np.array(L[j][min(25,len(L[j])-1)])),GLD,3.,.5) for j in range(0,10,3)]; shock(R2,t,cg+.55,c,18,.6); MSP_burst(t,cg+.55,c,20); shoot(sway((9,-16,7.5),(7.6,-14.4,6.6),u),(0,8,5.2),20,hand=1.8); lights(head(KA),1.2,1,**GL); emb_(18,1.,(1,.66,.24)); d2('warp',c,kind='ring',r=12,k=.5)
ME_('wallup',cg+.02,.4); ME_('press',cg+.55,1.2,'clash',3)
@sh(C2)
def q_ca2(t,u):   # from inside: every cell of it is ringing
    q=t-C2; judge_(t,1.); he(t,B(t=(-.05+.22*u,0,0),h=(-.15+.1*u,0,0),l=(2.15-.25*u,.45,0),r=(2.15-.25*u,.45,0),el=.25+.5*u,er=.25+.5*u,a=(.35+.3*u,.15),b=(-.35,.15),ka=.35+.6*u,kb=.4+.3*u,z=-.15-.25*u),*AB,0.,angry=.8,open=.35,wide=.2); c=caged(t,1.,.22*u*u,7.4-1.0*u); L=[]
    for j in range(8): a=j*pi/4+.2; d=V((cos(a),sin(a)*.9,.55+.3*(j%3))).normalized(); ax=d.cross(V((0,0,1))).normalized(); R_=7.5-1.0*u; L.append([tuple(V(c)+(Matrix.Rotation(b,3,ax)@d)*R_) for b in np.linspace(-.5,1.2,24)])
    whips(t,L,.30,1.,.5+.4*u); arcs(t,(0,8,1),3.,6,(1,.88,.52),6,.05); cu(KA,u,.20,.10,4.7,34,-.7,4.5,hand=1.8+1.5*u); lights(head(KA),.95,1,**GL); d2('blur',(0,8,6),k=.10+.2*u); d2('lines',head(KA),k=.35+.4*u,col=(1,.8,.4)); emb_(16,1.,(1,.66,.24))
MA_('crush',C2)
m7_=S_('m7'); M7B=lerp(m7_,E_('m7'),.50)
@sh(m7_-.10)
def q_m7(t,u): judge_(t,1.,sayl='m7',amp=1.25); skywheel(t,1.,58.,(0,0),34.); cu(MAL,u,.26,.16,5.6,36,-1.5,4.7,hand=1.); lights(head(MAL),1.3,1,**GL); eyes(MAL,(1,.62,.16),.8); emb_(20,1.1,(1,.66,.24))
@sh(M7B)
def q_m7b(t,u):   # the hands come down
    q=t-M7B; judge_(t,1.,sayl='m7',amp=1.3,v=track(q,[(0,UPS),(.10,DOWNS,'x'),(9,DOWNS)])); he(t,'blockup',*AB,0.); caged(t,1.,min(.99,2.2*max(0,q-.10)),6.); [shock(R_,t,M7B+.10+.05*i,(0,MH.y-1,10),30-5*i,.5,(pi/2,0,0)) for i,R_ in enumerate((R1,R3))]; c=head(MAL); d2('blur',c,k=.8*max(0,1-q/.35)); shoot(c+V((3.-.6*u,12.5,-7.0)),c+V((0,0,-1.2)),20,hand=2.2); lights(c,1.5,1,**GL); d2('lines',c,k=.9*max(0,1-q/.4),col=(1,.84,.46)); emb_(22,1.2,(1,.66,.24))
ME_('divine',M7B+.10,1.6,'clash',4)
# ---------------------------------------------------------------- bound
bd=S_('@bound'); B2T=AP('@bound',.24); B3T=AP('@bound',.48); B4T=AP('@bound',.72)
def seal12(t,k=1.,crk=0.,big=1.): JDG[1].set(t,(AB.x,AB.y,.16),13.5*big*k+.01,t*.22,1.5,k*(1-.6*crk),flat=True); JDG[2].set(t,(AB.x,AB.y,.12),20*big*k+.01,-t*.12,1.4,.55*k*(1-.6*crk),flat=True); d2('glow',(AB.x,AB.y,.4),r=14*k,k=.20*k,col=GLD)
def heldk(t,v=HELD,k=1.,tight=1.,mood_=('yardj',None,0),bat={},hot=0.,shake=0.,each=None,seal=1.,x=0.,**f):
    court_(t,*mood_,**{**dict(gold=.7,gr=45.,dg=.5,bend=.6,bolt=.25),**bat}); he(t,v,AB.x+x,AB.y,0,0.,**{**dict(angry=.5),**f}); seal and seal12(t,seal); L,T_=bind12(t,k,tight,KA,AB,shake,hot,.24,each); d2('warp',chest(KA),kind='heat',r=5,k=.5*k); return L,T_
SPEAR_W=lambda t,y=-4.,v=PRD,**f: mal(t,v,0,y,0,pi,**{**dict(sp=.6,spear=SPU),**f})
@sh(bd)
def q_bd1(t,u):   # wrist. wrist. heart. and then nothing of him belongs to him
    q=t-bd; e=[ez(-.10+.055*j,.22+.055*j,q,1.6) for j in range(10)]; L,T_=heldk(t,track(q,[(0,'blockup'),(.25,PULLL,'x'),(.5,PULLR,'x'),(.9,HELD)]),1.,1.,('yardg',),each=e,hot=.8*max(0,1-q),shake=.6*max(0,1-q),seal=ez(.2,.6,q),wide=.6,open=.4); grips(t,T_,bd+.20,1.); BARB=S2.burst(t,bd-.02,(0,8,4),14,16,.2,60); JSMZ=None; shock(R2,t,bd+.5,(0,8,.3),34,.8); dustring(t,bd+.5,(0,8,.1),22,1.); shoot(sway((7.5,-9.5,11),(6.2,-8.0,9.4),u),(0,8,3.6),24,hand=2.2,roll=.08-.1*u); lights(head(KA),1.1,1,**GL); emb_(18,1.1,(1,.66,.24)); FL(bd+.2,(1,.86,.5),.4,.14)(t)
ME_('bind',bd+.22,1.5,'fire',3); [MA_('grip%d'%i,bd+.20+.11*i) for i in range(4)]
@sh(B2T)
def q_bd2(t,u):   # the seal under him lights, and the whole field jumps
    q=t-B2T; heldk(t,PULLL if int(t*3)%2 else HELD,1.,1.,('blast','yardg',ss(q,.1,.7)),bat=dict(lit=.8,lr=12+26*ez(0,.5,q),cx=0,cy=8,gr=90.),shake=.5,hot=.5,seal=1.,am=1.); SPEAR_W(t,-9.5); shock(R1,t,B2T+.04,(0,8,.4),72,1.1); shock(R3,t,B2T+.14,(0,8,.4),50,1.); rings10(t,B2T+.04,(0,8,0),60,3,.12,1.2,1.,False); P_=orbitrocks(t,(0,8,0),ez(0,.5,q),(12,30),(1.,9.),.15,84,1.,1.,t); S2.burst(t,B2T+.04,(0,8,.3),13,18,.3,80); floorbolts(t,(0,8),22,8,max(.2,1-q)); skywheel(t,1.,66,(0,8),36.); shoot(V((-13,-7.5,6)).lerp(V((-19,-10.5,10)),ez(0,1.,q)),(0,6,6.5),18.5,hand=2.6*max(.3,1-q)); lights(head(KA),1.6,1,**GL); emb_(20,1.1,(1,.66,.24))
ME_('sealon',B2T+.04,1.8,'clash',3)
@sh(B3T)
def q_bd3(t,u):   # he pulls. it is like pulling at a mountain
    q=t-B3T; heldk(t,track(q,[(0,HELD),(.35,PULLL),(.75,PULLR),(1.2,HELD)]),1.,1.,shake=.7,hot=.3,open=.45,angry=.9,am=1.4); cu(KA,u,-.30,-.18,4.9,40,-.3,4.3,hand=1.3); lights(head(KA),.85,1,**GL); arcs(t,(0,8,1),1.6,5,(1,.84,.46),5,.045); emb_(16,1.,(1,.66,.24))
ME_('strain',B3T+.1,.25)
WKM=[B4T+.12+.62*i for i in range(3)]; [ME_('heavy%d'%i,x,.16) for i,x in enumerate(WKM) if x<S_('@look')-.1]
@sh(B4T)
def q_bd4(t,u):   # heavy steps, no hurry
    q=t-B4T; heldk(t,SAG,shake=.15,seal=1.); go(MAL,t,B4T-.5,B4T+2.2,(0,-15),(0,-6)); face(MAL,t,angry=.5,lit=1); bpy.context.view_layer.update(); [w.set(MAL,t,.6,-.1,.1*sin(t*3),.30,1.2) for w in WGS[4]]; fistchains(t,1.); p,d,tip=hold(SPR,MAL,'R',(0,-1,0),0.,.80,-2.0,(.10,-.25,1)); y=MAL.location.y; [shock(R2,t,x,(0,y,.15),9,.5) for x in WKM]; shoot(sway((-5.4,13.6,2.2),(-4.8,13.0,2.3),u),(-.6,-5,5.4),22,hand=.6); lights((0,y,6),1.1,1,**GL); rim((0,16,9),(0,8,4),900,(1,.6,.2)); emb_(16,.9,(1,.6,.2)); d2('glow',tuple(tip),r=3,k=.4,col=GLD)
# ================================================================ 4. the memories of a brother
lo=S_('@look')
def hush(t,v=SAG,k=0.,**f): return heldk(t,v,1.,1.,('hushy','night',k),bat=dict(amb=.35,glyph=.25,rune=.2,bolt=0.,bend=.35,dg=.15),**{**dict(shake=0.,hot=.0),**f})
@sh(lo)
def q_lk1(t,u):   # he looks for a sky that used to be his
    q=t-lo; hush(t,track(q,[(0,SAG),(1.1,B(t=(-.02,0,0),h=(-.34,0,.05),l=(.40,1.20,0),r=(.40,1.20,0),el=.25,er=.25,a=(.10,.22),b=(-.10,.22),ka=.2,kb=.25,z=-.06))]),angry=.0,sad=.9); cu(KA,u,-.36,-.26,4.4,42,-.45,4.45,hand=.3); lights(head(KA),.62,1,**HU); MGO.rise(t,(0,8,0),6,10,.03,.12,.6); emb_(8,.6,(1,.7,.3))
MA_('quiet',lo)
ME1=S_('s1')
@sh(ME1-.10)
def q_s1a(t,u): heav_(t); pair(t,ssay='s1',sv=B(t=(.0,0,-.10),h=(.02,0,.42),l=(.10,.24,0),r=(.95,.35,0),el=.25,er=.75,a=(.03,.06),b=(-.03,.06)),sf=dict(smile=.6),ff=dict(smile=.35,lookL=.2)); FGO.drift(t,(0,4,0),12,15,.4,.6); d2('rays',(-14,40,26),r=40,k=.45,col=(1,.92,.72)); shoot(sway((-1.9,-9.0,6.0),(-.7,-8.6,6.2),u),(0,5,6.3),27,hand=.4); lights(head(SE),.18,-1,**HV); lights(head(FA),.16,1,**HV); memory(t,t-ME1+.1,1.95)
@sh(ME1+1.85)
def q_s1b(t,u): heav_(t); pair(t,ssay='s1',sf=dict(smile=.55)); cu(SE,u,.62,.46,4.9,42,-.05,4.55,hand=.3); lights(head(SE),.22,1,**HV); FGO.drift(t,(2,2,0),9,14,.4,.6); memory(t,t-ME1-1.85,S_('k4')-.10-ME1-1.85)
MA_('mem1',ME1-.1)
@sh(S_('k4')-.10)
def q_k4(t,u): hush(t,B(t=(.10,0,.02),h=(.10,0,.10),l=(.40,1.20,0),r=(.40,1.20,0),el=.25,er=.25,a=(.10,.22),b=(-.10,.22),ka=.25,kb=.28,z=-.1),sayl='k4',sad=1.,angry=0.,amp=.8); cu(KA,u,.26,.16,3.7,48,-.10,4.5,hand=.25); lights(head(KA),.62,-1,**HU); MGO.rise(t,(0,8,0),6,10,.03,.12,.6)
S2_=S_('s2')
@sh(S2_-.35)
def q_s2a(t,u):   # the last face he saw before he fell
    q=t-S2_+.35; war_(t,'warg','wargold',.4+.6*u,gold=.3+.7*u,eye=.5,lit=1.); ang(0,t,CHRG[0],0,26,9,0,1.,.12,1.,1.6,sayl='s2',sad=1.,angry=.15*u); halo_(t,(0,29,18),7,1.,2,0.,S_=FSI); cu(SE,u,.10,.0,3.5,48,.0,4.6,hand=.5); lights(head(SE),.6,1,**GL); memory(t,q,S_('@close')-S2_+.35,.25)
MA_('mem2',S2_-.35)
cl=S_('@close'); CL=[AP('@close',k) for k in(0,.17,.36,.52,.68,.85)]
def sway_(a,b,u): return sway(a,b,u)
@sh(CL[0])
def q_cl1(t,u):   # he closes his eyes, because that is where it all still is
    q=t-cl; hush(t,SAG,sad=1.,angry=0.,blink=ss(q,.25,.95)); cu(KA,u,-.20,-.10,4.0,45,-.55,4.45,hand=.2); lights(head(KA),.55,1,**HU); d2('vignette',k=.6); MGO.rise(t,(0,8,0),5,9,.03,.1,.7)
@sh(CL[1])
def q_cl2(t,u):   # his kingdom
    q=t-CL[1]; heav_(t,'eden','omen',.5*u,flock=1.); shoot(V((-40,-110,64)).lerp(V((-28,-92,70)),soft(u)),(0,330,90),20,hand=.3); d2('rays',(0,330,150),r=160,k=.5,col=(1,.90,.66)); FGO.set(np.stack([cam.location.x+(FGO.u[:,0]-.5)*26,cam.location.y+16+26*FGO.u[:,1],cam.location.z-9+20*FGO.u[:,2]-.5*q],1),.4,FGO.u[:,3:6]*6+t*.5); memory(t,q,CL[2]-CL[1])
def first_(t,v,sp=.95,fl=.10,g=.8,**f): return fa(t,v,0,0,FZ+.25*sin(t*1.7),pi,sp,fl,g,1.5,**f)
@sh(CL[2])
def q_cl3(t,u):   # his wings
    q=(t-CL[2]); tt=CL[2]+q*.6; war_(tt,'warg','wardie',.3+.7*u,gold=.25*(1-u),lit=.5,push=1.,host=.5,eye=.3*(1-u)); first_(tt,'limp',sp=.62-.2*u,fl=-.15-.2*u,g=1.1,ck=.4+.55*u,sad=.9,emb=.3,lag=.3); FGO.burst(tt,CL[2]-.5,(0,.8,7.5),13,.7); FGO.o.hide_render=False; MGO.rise(tt,(0,0,0),11,15,.06,.4,1.); a=pi+.4-.2*u; shoot((sin(a)*17,-cos(a)*17,7.0),(0,0,7.6),22,hand=.3); lights(head(FA),.8,-1,**GL); memory(t,q,CL[3]-CL[2],.40)
@sh(CL[3])
def q_cl4(t,u):   # his brothers, and his sister
    q=t-CL[3]; sky12(t,'thr12d',None,0,sh=.3,win=1.3); ring7(t,(3,4,2,5,1),v=CHRG,sp=.95,fl=.15,g=.9); [pw_glow(j,t,.8) for j in(3,4,2,5,1)]; centre(t,WARY,sad=.9,wide=.5); shoot(sway((2.5,8.,6.5),(1.4,9.6,5.8),u),(0,-4,7),19,hand=.4); lights(head(FA),.5,1,**GL); memory(t,q,CL[4]-CL[3],.38)
@sh(CL[4])
def q_cl5(t,u):   # and what is left of all that is a little gold, and somebody is pulling it out of him
    q=t-CL[4]; hush(t,SAG,sad=1.,angry=0.,blink=1.,hot=.2); SPEAR_W(t,-3.6,OFFER); p=fist(MAL,'L'); h=head(KA); k=ss(q,0,.8); s=np.linspace(0,1,40); RNT.set([[tuple(h.lerp(p,x)+V((sin(x*7+t*3+i*1.6)*1.1*sin(pi*x),0,cos(x*6+t*2.4+i*2.1)*1.0*sin(pi*x)+.9*sin(pi*x)))) for x in s] for i in range(7)],.11*k*(np.sin(pi*np.clip(s,.03,.97))**.5)[None],t=-t); u_=MPL.u; f=(u_[:,0]+t*.45)%1; MPL.set(np.array(h)[None]*(1-f)[:,None]+np.array(p)[None]*f[:,None]+(u_[:,1:4]-.5)*[2.6,1.5,2.2]*np.sin(pi*f)[:,None],.05*k*(.4+u_[:,4])*np.sin(pi*f)); JSM[11].set(t,p+V((0,.9,.2)),1.5*k+.01,t*2,1.4,k,face=pi); d2('flare',p,r=2.4*k,k=.7*k,col=GLD); d2('glow',h,r=3.2,k=.30*k,col=GLD); shoot(sway((-15.8,2.4,6.2),(-14.6,2.3,6.0),u),(.3,2.4,5.6),24,hand=.35); lights(h,.6,-1,**HU); lights(head(MAL),.8,-1,**HU); d2('vignette',k=.5)
MA_('pullmem',CL[4])
@sh(CL[5])
def q_cl6(t,u):
    hush(t,SAG,sad=1.,angry=.15,blink=1.,hot=.2); SPEAR_W(t,-3.6,OFFER); h=head(KA); MPL.rise(t,(0,7.5,3.5),2.6,6,.035,.35,1.); d2('glow',h,r=2.6,k=.25,col=GLD); cu(KA,u,.22,.12,3.8,48,-.55,4.45,hand=.25); lights(h,.5,1,**HU); d2('vignette',k=.6)
m8_=S_('m8'); M8B=m8_+(E_('m8')-m8_)*.60
@sh(m8_-.10)
def q_m8(t,u): hush(t,SAG); SPEAR_W(t,-3.6,OFFER,sayl='m8',angry=.1,smile=.12); p=fist(MAL,'L'); JSM[11].set(t,p+V((0,.9,.2)),1.5,t*2,1.4,.8,face=pi); cu(MAL,u,-.24,-.14,4.6,42,-.35,4.5,hand=.3); lights(head(MAL),.72,1,**HU); d2('vignette',k=.4)
@sh(M8B)
def q_m8b(t,u): hush(t,SAG,sad=.6,blink=1.); SPEAR_W(t,-3.6,OFFER,sayl='m8'); shoot(sway((-6.2,13.4,6.6),(-5.6,12.8,6.7),u),(-.2,-3,6.2),27,hand=.3); lights(head(MAL),.9,-1,**HU); rim((-4,14,9),(0,8,6),500,(1,.6,.2)); d2('vignette',k=.4)
rs=S_('@raise'); k5_=S_('k5'); k6_=S_('k6')
NOP=B(t=(-.03,0,0),h=(-.06,0,0),l=(.45,1.22,0),r=(.45,1.22,0),el=.25,er=.25,a=(.12,.22),b=(-.12,.22),ka=.18,kb=.22,z=-.04)
@sh(rs-.05)
def q_rs1(t,u):   # slowly, as if somebody else were lifting it
    q=t-rs; k=ss(q,.1,1.2); hush(t,track(q,[(0,SAG),(1.15,NOP)]),sad=.5*(1-k),angry=.6*k,blink=1-ss(q,.55,.85),eye=1.+.8*k,hot=.15*k); cu(KA,u,-.22,-.14,4.0,46,-.45+.1*u,4.45,hand=.3); lights(head(KA),.6+.2*k,1,**HU); k>.4 and eyes(KA,(1,.60,.14),.5*(k-.4)/.6); MGO.rise(t,(0,8,0),6,10,.04,.3,k)
MA_('raise',rs)
@sh(k5_-.12)
def q_k5(t,u): hush(t,NOP,sayl='k5',angry=.7,eye=1.8,amp=1.1); cu(KA,u,-.05,.0,2.7,54,.0,4.62,hand=.2); lights(head(KA),.78,1,**HU); eyes(KA,(1,.60,.14),.42); MGO.rise(t,(0,8,0),5,9,.035,.25,1.); d2('vignette',k=.4)
MA_('no',k5_)
K5B=E_('k5')+.20
@sh(K5B)
def q_k5b(t,u):   # nobody has said that to him before
    hush(t,NOP,angry=.7); SPEAR_W(t,-3.6,track(t-K5B,[(0,OFFER),(.5,B(t=(.04,0,-.12),h=(.02,0,.05),l=(1.1,.25,-.1),r=(.95,.42,0),el=.8,er=1.0,a=(.14,.12),b=(-.12,.12)))]),wide=.25,angry=.3); cu(MAL,u,.20,.14,4.2,44,-.2,4.5,hand=.25); lights(head(MAL),.7,-1,**HU)
@sh(k6_-.14)
def q_k6(t,u):   # and the gold under his skin hears him
    hush(t,NOP,.5*u,sayl='k6',angry=.75,eye=1.9,hot=.25*u,shake=.06*u,seal=1.); cu(KA,u,.20,.08,4.3,44,-.5,4.45,hand=.3); lights(head(KA),.85,-1,**HU); eyes(KA,(1,.60,.14),.5+.15*u); MPL.rise(t,(0,8,0),5,9,.045,.35,u); garcs(t,(0,8,1),1.7,5,int(3*u+.3),.035)
# ================================================================ 5. the fallen angel awakens
si=S_('@silent'); pu_=S_('@pupil'); bu=S_('@burst')
@sh(si)
def q_si1(t,u):   # everything stops. one spark has somewhere to be
    q=t-si; tt=si+.12*q; heldk(tt,NOP,1.,1.,('night',),bat=dict(amb=.12,glyph=.08,rune=.06,bolt=0.,bend=.35,dg=.05,dome=.35),angry=.45,hot=0.,seal=.25,blink=0,eye=1.5,lookL=.25*ss(q,.9,1.5)*(1-ss(q,1.9,2.2))); h=head(KA); a=-1.5+1.35*soft(u); p=h+V((-.92+.10*sin(q*1.7)+.18*u,-1.0-.1*cos(q*1.2),-1.0+1.05*soft(u))); MPL.set(np.array(p)[None]+(MPL.u[:,:3]-.5)*.03,np.where(np.arange(MPL.n if hasattr(MPL,'n') else len(MPL.u))==0,.075,0.)); d2('glow',p,r=1.0,k=.65,col=GLD); d2('flare',p,r=.55+.06*sin(q*9),k=.85,col=(1,.80,.40)); cu(KA,u,-.32,-.20,3.6-.5*u,48,.0,4.5,hand=.12); key(tuple(p+V((0,-.4,.1))),tuple(h),60+20*sin(q*3),(1,.70,.30)); rim((1,13,8),tuple(h),420,(1,.55,.2)); d2('grade',mode='drain',k=.55); d2('vignette',k=.7)
MA_('silence',si); MA_('spark',si+.25)
@sh(pu_)
def q_pup(t,u):   # the night in his eye burns down to gold, and there is something written in it
    q=t-pu_; k=ss(q,.15,1.0); heldk(pu_+.1*q,NOP,1.,1.,('night',),bat=dict(amb=.1,glyph=.05,rune=.05,bolt=0.,bend=.35,dome=.35),angry=.55,seal=.2,blink=0,eye=1.,wide=.35*k); eyesign(t,k); h=at(KA,'head',(-.27,-.66,4.605)); d2('glow',h,r=.55*k,k=.35*k,col=GLD); [d2('ripple',h,r=.1) for _ in()]; d=lerp(2.35,1.35,soft(u)); shoot(h+V((-.62*d+.10*u,-.86*d,-.16*d)),h+V((.02,0,.01)),50,hand=.05); key(tuple(h+V((-.6,-1.6,.9))),tuple(h),38+50*k,(1,.78,.50)); d2('grade',mode='drain',k=.35*(1-k)); d2('vignette',k=.6)
MA_('pupil',pu_+.15)
CUR=B(t=(.42,0,0),h=(.42,0,0),l=(.55,1.05,0),r=(.55,1.05,0),el=.55,er=.55,a=(.35,.16),b=(-.10,.16),ka=.7,kb=.5,z=-.16); OPN=B(t=(-.24,0,0),h=(-.46,0,0),l=(.45,1.30,0),r=(.45,1.30,0),el=.25,er=.25,a=(.12,.20),b=(-.14,.20),ka=.25,kb=.35); RIS_=B(t=(-.20,0,0),h=(-.30,0,0),l=(.40,1.02,0),r=(.40,1.02,0),el=.35,er=.35,a=(.10,.09),b=(-.16,.09),ka=.30,kb=.60); KING=B(t=(-.08,0,0),h=(.06,0,0),l=(.28,.62,0),r=(.28,.62,0),el=.45,er=.45,a=(.06,.10),b=(-.12,.10),ka=.12,kb=.30)
def wk_(t,v=OPN,grow=0.,marks=0.,wing=0.,lev=0.,mood_=('rise',None,0),bat={},k=1.,rocks=1.,tc=None,**f):   # the whole world round him while it happens
    court_(t,*mood_,**{**dict(gold=1.,lit=.55,lr=34,cx=AB.x,cy=AB.y,gr=90.,bend=1.,dg=.7,bolt=.3),**bat}); fw(t,v,AB.x,AB.y,0,0,grow,marks,wing,lev=lev,**{**dict(wind=1.1,angry=.5),**f}); rocks and orbitrocks(t,(0,8,0),rocks,(13,44),(1.5,30.),.35,84,1.2)
def heldf(t,v=OPN,k=1.,shake=1.,hot=1.,each=None,seal=1.,crk=0.,tight=1.,al=1.,mood_=('rise',None,0),bat={},**f):   # the same chains, and now he is what is dangerous
    wk_(t,v,0.,0.,0.,mood_=mood_,bat=bat,**f); seal and seal12(t,seal,crk); return bind12(t,k,tight,FW,AB,shake,hot,.24,each,al=al)
BU2=bu+.95; BU3=bu+1.55
@sh(bu)
def q_bu1(t,u):   # out of every seam of him at once
    q=t-bu; k=ez(.0,.35,q); L,T_=heldf(t,track(q,[(0,NOP),(.08,CUR,'x'),(.30,OPN,'x'),(9,OPN)]),shake=1.2,hot=.9,rocks=.3*k,angry=.9,open=.7,mood_=('blast','rise',ss(q,.02,.5)),bat=dict(lr=6+40*k)); goldblow(t,bu+.06,(0,8,3.6),1.6,7.); nightaura(t,k,1.,5,flames=.5); nightribbons(t,(0,9.5,0),k,5.6,13.,3,w=.30); shock(R1,t,bu+.06,(0,8,.3),60,1.); dustring(t,bu+.06,(0,10,.2),30,.6); SGB.burst(t,bu+.06,(0,8,4),17,14,.24,70); FNT.burst(t,bu+.06,(0,8,5),15,.5); shoot(V((2.2,-2.2,2.9)).lerp(V((2.8,-4.6,2.9)),ez(0,.7,q)),(0,8,5.0),21,hand=3.*max(.3,1-q)); lights(head(FW),1.,1,**GL); q<.4 and d2('blur',(0,8,4),k=.9*(1-q/.4)); emb_(24,1.2,(1,.66,.24))
ME_('burst',bu+.06,2.4,'clash',5)
@sh(BU2)
def q_bu2(t,u):   # they hold, and they scream
    q=t-BU2; L,T_=heldf(t,OPN,shake=2.0,hot=1.3,rocks=.5,angry=.9,open=.5); nightaura(t,1.,1.1,5); p=V(at(FW,'armL.L',(FW['ax'],-.3,2.6))); arcs(t,p,1.,2.,(1,.84,.46),7,.05); MSP_burst(t,BU2+.05,p,11); MSP_burst(t,BU2+.33,p,13) if q>.33 else None; coil(t,1.); _h=(p+V(head(FW)))*.5; shoot(_h+V((2.6-.4*u,-8.2,.3)),_h,30,hand=2.6); lights(p,.9,1,**GL); emb_(20,1.1,(1,.66,.24)); d2('warp',p,kind='heat',r=4,k=1.)
ME_('vibrate',BU2+.03,.35)
@sh(BU3)
def q_bu3(t,u):   # the writing in the floor begins to bleed light
    q=t-BU3; k=ez(0,.7,q); L,T_=heldf(t,OPN,shake=1.4,hot=1.,rocks=.5,crk=.4*k); nightaura(t,1.,1.2,4); floorbolts(t,(0,8),8+16*k,9,1.,(1,.72,.26)); e=soft(u); shoot(sway((10.5,-4.5,17),(9.,-2.5,15.5),e),(0,8,2.2),22,hand=1.8,roll=.25*u); lights(head(FW),1.2,1,**GL); SIG=sigil(t,(0,8,0),8.,.55*k,2); emb_(20,1.,(1,.66,.24))
ME_('crackA',BU3+.05,.5)
@sh(S_('m9')-.10)
def q_m9(t,u):   # he has never had to ask that question
    q=t-S_('m9'); court_(t,'rise',None,0,gold=1.,lit=.6,lr=34,cx=0,cy=8,bend=1.,dg=.7,bolt=.2); fl=.5+.5*sin(t*23)*sin(t*9); mal(t,track(q,[(-.1,OFFER),(.16,B(t=(-.16,0,.1),h=(.10,0,-.1),l=(1.3,.45,0),r=(.95,.42,0),el=.9,er=1.,a=(.30,.14),b=(-.25,.14),ka=.3,kb=.45,z=-.08),'x'),(9,B(t=(-.12,0,.1),h=(.10,0,-.1),l=(1.3,.45,0),r=(.95,.42,0),el=.9,er=1.,a=(.30,.14),b=(-.25,.14),ka=.3,kb=.45,z=-.08))]),0,-3.6-.8*ss(q,0,.5),0,pi,sp=.75,spear=SPU,sayl='m9',wide=.9,angry=.0,blink=0); cu(MAL,u,-.12,-.04,3.9,46,-.1,4.55,hand=1.2); lights(head(MAL),1.1+.4*fl,1,(1,.80,.44),(1,.56,.16)); d2('lines',head(MAL),k=.55*max(0,1-q/.35),col=(1,.84,.46)); emb_(22,1.1,(1,.66,.24))
ck=S_('@crack'); CK2=AP('@crack',.50)
@sh(ck)
def q_ck1(t,u):   # one chain. then another
    q=t-ck; B_=[ck+.25+.20*j for j in range(3)]; e=[1.]*10; 
    for j,i in enumerate((2,9,5)): e[i]=0. if t>B_[j] else 1.
    L,T_=heldf(t,track(q,[(0,OPN),(.22,PULLL),(.30,OPN,'x'),(.48,PULLR),(.55,OPN,'x')]),shake=2.2,hot=1.5,each=e,crk=.5+.4*u,rocks=.7,angry=.9); nightaura(t,1.,1.,5,flames=.5)
    for j,i in enumerate((2,9,5)): w=t-B_[j]; 0<=w<.9 and (SGC.burst(t,B_[j],T_[i],11,10,.30,60),MSP_burst(t,B_[j],T_[i],20),d2('flare',T_[i],r=5*max(0,1-w/.3),k=1.,col=GLD),whips(t,[arc3(V(SRC[i])+AB,V(SRC[i])+AB+(V(T_[i])-V(SRC[i])-AB)*(1-.75*ez(0,.6,w))+V((2*sin(w*9),0,3*sin(w*7))),(0,0,4*sin(w*8)),40)],.24,1-ss(w,.5,.9),1.))
    shoot(sway((-5.6,-4.4,3.4),(-4.8,-3.8,3.0),u),(0,8,4.9),23,hand=2.2,roll=-.08*u); lights(head(FW),1.1,-1,**GL); nightribbons(t,(0,9.5,0),.9,5.6,12.,3,w=.28); emb_(22,1.1,(1,.66,.24))
[ME_('snap%d'%j,ck+.25+.20*j,.9) for j in range(3)]; HT['snap0']=(ck+.25,'fire',2)
@sh(CK2)
def q_ck2(t,u):   # his circle comes up through the other one, and there is no room for two
    q=t-CK2; k=ez(.05,.7,q); e=[1,1,0,0,0,0,1,1,0,0]; L,T_=heldf(t,OPN,shake=1.8,hot=1.5,each=e,crk=.9,rocks=.85,seal=1-.8*k); sigil(t,(0,8,0),11.,k,3); shock(R1,t,CK2+.08,(0,8,.3),54,1.); BNK.set(t,(0,8,-1),(10*k+.01,10*k+.01,3.0),.55*k); floorbolts(t,(0,8),24,9,1.,(1,.72,.26)); slabs(t,CK2+.05,(0,8,0),(11.5,19.),3.0,54,1.,9.,1.); nightaura(t,1.,1.2,5); [d2('flare',(cos(i*.785+t*.4)*11,8+sin(i*.785+t*.4)*11,.3),r=3.,k=.6*k,col=GLD) for i in range(8)]; e_=soft(u); shoot(V((3,-2,33)).lerp(V((1,1,27)),e_),(0,8.5,1),19.5,hand=1.8,roll=-.3+.5*u); lights(head(FW),1.5,1,**GL); emb_(20,1.,(1,.66,.24))
ME_('ring12',CK2+.08,1.4,'fire',3)
pl=S_('@pillar'); PI2=AP('@pillar',.36); P3=AP('@pillar',.68)
def bound5(t,e=(1,1,0,0,0,0,1,1,0,0),**k): return bind12(t,1.,1.,FW,AB,1.4,.5,.22,list(e),gates=.6,**k)
@sh(pl)
def q_pl1(t,u):   # it starts in his chest
    q=t-pl; k=ss(q,.0,.45); g=ez(.42,.8,q); wk_(t,track(q,[(0,OPN),(.36,CUR),(.48,RIS_,'x'),(9,RIS_)]),0.,0.,0.,lev=1.6*g,mood_=('rise','blast',bump(q,.40,.46,.55,1.2)),angry=.8,open=.5*g); bound5(t); sigil(t,(0,8,0),11,1.,3); gather12(t,(0,8,4.4),k*(1-g*.8),15.,.06,.9); nightaura(t,.6+.4*g,1.1,5); g>.02 and pillar(t,(0,8,0),g,3.0,200.,4,.85); goldblow(t,pl+.44,(0,8,3.5),1.7,8.,True); dustring(t,pl+.44,(0,8,.2),40,1.5); shoot(V((-4.,-13.5,1.4)).lerp(V((-5.4,-19,1.8)),ez(.40,1.1,q)),V((0,8,5.0)).lerp(V((0,8,9.5)),g),20,hand=1.+2.6*max(0,g*(1.3-q))); lights(head(FW),1.1,-1,**GL); emb_(24,1.2,(1,.66,.24))
ME_('charge',pl); ME_('pillar',pl+.44,2.6,'clash',5)
@sh(PI2)
def q_pl2(t,u):   # from the other side of the kingdom: a black line with a burning edge, and the clouds coming to it
    q=t-PI2; court_(t,'rise',None,0,gold=1.,gr=170.,bend=1.,dg=1.,lit=.9,lr=70,cx=0,cy=8,bolt=.6); pillar(t,(0,8,0),1.,7.,520.,5,1.); sigil(t,(0,8,1.),40,ez(0,.8,q),3); floaters(t,1.); horizon(t,PI2+.1,(0,8,2),1.,3,360.,2.); c=(0,40,190); SRG[1].set(t,c,95*ez(0,.9,q)+.1,t*.3,1.4,.7,flat=True); FLS[3].set(t,(0,40,182),70*ez(.1,1.,q)+.1,-t*.22,1.4,.9,flat=True); d2('warp',c,kind='swirl',r=120,k=.5); e=soft(u); shoot(V((-34,-150,26)).lerp(V((-22,-140,30)),e),(0,60,86),19,hand=1.3); emb_(22,1.,(1,.66,.24)); skybeams(t,ss(q,.2,1.),5,(0,60),170,.45)
ME_('pillar2',PI2,.8)
@sh(P3)
def q_pl3(t,u):   # the king of the abyss has seen empires burn. he stands up
    q=t-P3; fort_(t,'eye10','rage9',.3,gold=.9,win=3.2,lit=1.3,fire=1.3,shk=.5); k=ss(q,.1,.7); v=track(q,[(0,SITK1),(.55,B(t=(.45,0,0),h=(-.25,0,0),l=(.45,.45,0),r=(.45,.45,0),el=.8,er=.8,a=(1.25,.2),b=(1.25,.2),ka=1.45,kb=1.45)),(9,B(t=(.35,0,0),h=(-.25,0,0),l=(.45,.45,0),r=(.45,.45,0),el=.8,er=.8,a=(1.05,.2),b=(1.05,.2),ka=1.25,kb=1.25))]); vk(t,v,*VS,angry=0.,wide=1.*k,open=.25*k,lit=1,blink=0); cu(VK,u,.26,.16,4.9,42,-.5,4.4,hand=.7); lights(head(VK),2.2,1,(1,.78,.42),(1,.50,.14)); d2('rays',(0,40,30),r=44,k=.6,col=(1,.74,.34)); MGO.rise(t,(0,48,4),12,16,.05,.2,1.); emb_(22,1.1,(1,.62,.2)); d2('lines',head(VK),k=.5*bump(q,.1,.2,.4,.7),col=(1,.8,.4))
ME_('king',P3+.15,.2)
am_=S_('@armor'); AM=[AP('@armor',k) for k in(0,.24,.45,.66)]
def grw(t): return .02+.98*ss(t,am_+.15,am_+4.6)   # how much of the armour there is
def mks(t): return sum(ss(t,a,a+.12) for a in MKT)
MKT=[am_+.55,am_+.85,AM[1]+.30,AM[1]+.62,AM[2]+.35,AM[2]+.65,AM[3]+.35]
def becoming(t,lev=2.2,wing=0.,v=RIS_,pw=.55,**f):
    wk_(t,v,grw(t),mks(t),wing,lev=lev,**{**dict(angry=.3,blink=1.),**f}); bound5(t); sigil(t,(0,8,0),11,1.,3); pw and pillar(t,(0,8,0),1.,3.4,260.,3,pw)
@sh(AM[0])
def q_ar1(t,u):   # first a star, where his heart is
    q=t-AM[0]; becoming(t,pw=0.); c=V(at(FW,'torso',(0,-1.05,3.4))); nightaura(t,.55,1.,2,flames=.5); coil(t,1.); d2('flare',c,r=3.4*bump(q,.42,.55,.8,1.5)+.8,k=.9,col=GLD); [hit(t,a,tuple(c),GLD,1.8,.35) for a in MKT[:2]]; MPL.set(np.array(c)[None]+(MPL.u[:,:3]-.5)*(6*(1-((MPL.u[:,3]+t*.9)%1)))[:,None]*np.array([1.4,.8,1.4]),.045*(.4+MPL.u[:,4])); a=-.50+.55*soft(u); d=lerp(6.2,4.9,soft(u)); shoot(c+V((sin(a)*d,-cos(a)*d,-.3)),c+V((0,0,.25)),33,hand=.6); lights(c,.95,1,**GL); emb_(16,1.,(1,.66,.24))
@sh(AM[1])
def q_ar2(t,u):   # then his arms, plate by plate, and ribbons of night that buckle them on
    q=t-AM[1]; becoming(t,v=track(q,[(0,RIS_),(.5,B(t=(-.10,0,0),h=(.10,0,0),l=(1.25,.30,0),r=(1.05,.50,0),el=1.05,er=.9,a=(.10,.09),b=(-.16,.09),ka=.30,kb=.60))]),pw=0.); p=V(at(FW,'armL.L',(FW['ax'],-.2,2.9))); coil(t,1.,.16,4); streams(t*1.1+2,FW,1.,5,RND,.05); [hit(t,a,tuple(p),GLD,2.2,.4) for a in MKT[2:4]]; d2('sparks',p,q=(t*2.2)%1*.9,r=2.4,col=(1,.74,.34),n=18,seed=int(t*2.2)); garcs(t,(0,8,2.5),1.8,5,4,.045); shoot(p+sway((6.2,-5.8,-.5),(4.4,-7.2,.3),u),p+V((-.7,0,.5)),30,hand=.7); lights(p,1.05,1,**GL); emb_(16,1.,(1,.66,.24)); nightaura(t,.7,1.,3,flames=.6)
@sh(AM[2])
def q_ar3(t,u):   # all the way round, and by the time you are back he is somebody else
    q=t-AM[2]; becoming(t,pw=0.); nightaura(t,.9,1.1,4,flames=.8); nightribbons(t,(0,8,2.),1.,3.9,10.,6,6.,.34,2.2); [hit(t,a,(0,8,5),GLD,3.,.35) for a in MKT[4:6]]; a=1.9-3.9*soft(u); shoot((sin(a)*13.5,8-cos(a)*13.5,4.2+1.4*u),(0,8,6.0),22,hand=.7,roll=.08*sin(u*3)); lights(head(FW),1.1,1,**GL); emb_(20,1.1,(1,.66,.24)); gather12(t,(0,8,5.5),.8,12.,.045,.8)
@sh(AM[3])
def q_ar4(t,u):   # the ring closes behind his head
    q=t-AM[3]; becoming(t,pw=.0); nightaura(t,1.,1.15,5,flames=.9); c=head(FW); hit(t,MKT[6],tuple(c+V((0,.9,.4))),GLD,4.,.7); k=ez(MKT[6],MKT[6]+.5,t); backring(t,(0,9.2,c.z+.4),5.2*k+.01,k); cu(FW,u,.34,.10,7.6,32,-1.5,4.0,hand=.8); lights(c,1.1,-1,**GL); coil(t,1.); emb_(20,1.1,(1,.66,.24)); MGO.rise(t,(0,8,2),8,14,.05,.4,1.)
[ME_('plate%d'%i,a,.10) for i,a in enumerate(MKT)]; BEATS.append((MKT[6],.5)); MA_('armor',am_+.1)
# ---------------------------------------------------------------- the wings
wi=S_('@wings'); WI=[AP('@wings',k) for k in(0,.17,.36,.52,.70,.86)]
def wgr(t): return ss(t,wi+.1,WI[4])   # nothing .. every feather
def wsp(t): return lerp(.30,1.02,ss(t,WI[1],WI[4]+.25))
def winged(t,lev=3.0,mood_=('rise',None,0),bat={},v=RIS_,pw=0.,chain=True,sp=None,rocks=1.,**f):
    g=wgr(t); wk_(t,v,1.,7.,max(.012,g),lev=lev,mood_=mood_,bat=bat,sp=wsp(t) if sp is None else sp,fl=.05,rocks=rocks,ruffle=1.+1.5*(1-g),beat=1.1,**{**dict(angry=.2,blink=1.,wind=1.3),**f}); chain and bound5(t); sigil(t,(0,8,0),11,1.,3); wingdust(t,1.,g); pw and pillar(t,(0,8,0),1.,3.4,260.,3,pw)
@sh(WI[0])
def q_wg1(t,u):   # it opens between his shoulders, and what comes out is night
    q=t-wi; winged(t,bat=dict(dg=.6)); b=V(at(FW,'torso',(0,.75,3.7))); d2('flare',b,r=5*bump(q,.02,.10,.3,.9)+1.,k=.9,col=GLD); hit(t,wi+.10,tuple(b),GLD,5,1.); FNT.burst(t,wi+.10,tuple(b),9,.5,(0,.5,.2)); FNG.burst(t,wi+.14,tuple(b),8,.4,(0,.5,.2)); nightaura(t,.5,1.,3,flames=.5); arcs(t,b,2.4,3,(1,.84,.46),6,.05); a=pi-.55+.35*soft(u); shoot(b+V((sin(a)*13,-cos(a)*13,.8)),b+V((0,0,.8)),23,hand=1.2); lights(b,1.,1,**GL); emb_(18,1.,(1,.66,.24))
ME_('tear',wi+.10,1.5,'fire',3)
@sh(WI[1])
def q_wg2(t,u):   # slow. one at a time, each of them made out of a thousand sparks
    q=t-WI[1]; tt=WI[1]+q*.8; winged(t,bat=dict(dg=.6),chain=False); w=V(WNT.p[np.argsort(np.abs(WNT.F[:,1]-.55) if hasattr(WNT,'F') else np.arange(len(WNT.p)))[0]]); S_i=1 if w.x>0 else -1; c=V(at(FW,'torso',(S_i*(1.6+3.4*ss(u,0,1)),.9,4.9+1.3*u))); shoot(c+V((S_i*1.2,-9.5,-1.0)),c,31,hand=.5,roll=-.10*S_i); lights(c,1.1,S_i,**GL); MSP.set(np.array(c)+(MSP.u[:,:3]-.5)*[9,6,8]+[0,0,0],.05*(.3+MSP.u[:,4])*(.5+.5*np.sin(t*6+MSP.u[:,5]*40))); FNG.drift(t,(c.x,c.y,c.z-5),7,11,.35,-.5); d2('glow',c,r=4.5,k=.20,col=GLD); emb_(14,1.,(1,.66,.24))
MA_('feathers',WI[1])
@sh(WI[2])
def q_wg3(t,u):   # from below they go on for ever
    q=t-WI[2]; winged(t,lev=3.6); nightaura(t,.8,1.,4,flames=.3); FNT.drift(t,(0,8,0),12,20,.6,-1.2); FNG.drift(t,(0,8,0),11,18,.5,-.9); shoot(sway((2.0,-3.0,1.4),(1.0,-5.0,1.2),u),(0,8.4,8.8),17.5,hand=.8,roll=.06-.08*u); lights(head(FW),1.3,1,**GL); d2('rays',(0,10,11),r=24,k=.5,col=(1,.72,.32)); emb_(20,1.1,(1,.66,.24))
ME_('unfold',WI[2],.3)
@sh(WI[3])
def q_wg4(t,u):   # the ones who came with him have stopped singing
    q=t-WI[3]; court_(t,'rise','yardg',.4,gold=1.,lit=.8,lr=40,cx=0,cy=8,bend=1.,dg=1.,bolt=.2); d=V((0,1,0)); pos=((-7.5,-34,9),(-1.8,-31,7.6),(5.2,-33,9.6),(11.5,-36,8.4),(-13,-37,12)); [soldier12(i,t,pos[i][0],pos[i][1]-2.4*ez(.25+.08*i,.8+.08*i,q),pos[i][2],pi,track(q,[(0,GPO[i%3]),(.15+.10*i,GPO[i%3]),(.34+.10*i,GSH,'x'),(9,GSH)]),.9,.05,wide=ss(q,.1+.1*i,.3+.1*i),angry=0.,sad=.5) for i in range(5)]; legion(t,(0,-52,16),1.,120,46,0.,pi); shoot(sway((1.5,-17,6.6),(.6,-15.6,6.9),u),(0,-34,11.2),21,hand=.9); lights(head(GU[1]),1.9+.3*sin(t*11),1,(1,.82,.50),(1,.60,.2)); FNT.drift(t,(0,-26,0),12,18,.6,.8); MGO.rise(t,(0,-24,0),12,16,.05,.3,1.); emb_(18,1.,(1,.66,.24)); d2('rays',(0,8,30),r=60,k=.3,col=(1,.74,.34))
MA_('soldiers',WI[3]+.15)
@sh(WI[4])
def q_wg5(t,u):   # open
    q=t-WI[4]; winged(t,lev=3.8,mood_=('rise','blast',.5*bump(q,.18,.24,.35,1.))); hit(t,WI[4]+.22,(0,8.6,9.6),GLD,10,1.2); shock(R1,t,WI[4]+.22,(0,9.5,9.6),46,.9,(pi/2,0,0)); shock(R2,t,WI[4]+.30,(0,9.5,9.6),60,1.1,(pi/2,0,0)); k=ez(.18,.7,q); backring(t,(0,9.2,10.4),15*k+.01,k); FNT.burst(t,WI[4]+.22,(0,9,9),22,.75); FNG.burst(t,WI[4]+.22,(0,9,9),20,.6); nightaura(t,1.,1.,5,flames=.3); c=V((0,8,10.2)); shoot(V((-.8,-8.5,8.6)).lerp(V((-1.5,-16,6.8)),ez(.2,.9,q)),c,19,hand=1.+2.2*max(0,1-abs(q-.3)*2)); lights(head(FW),1.3,1,**GL); emb_(24,1.2,(1,.66,.24)); .22<q<.7 and d2('blur',c,k=.7*(1-(q-.22)/.48))
ME_('wingsopen',WI[4]+.22,2.2,'fire',4)
@sh(WI[5])
def q_wg6(t,u):   # back, and back, until the wings are the only thing in the sky
    q=t-WI[5]; e=ez(0,1.1,q,2.2); winged(t,lev=4.+3*e,bat=dict(gr=150.,lr=34+40*e),pw=0.,chain=False); pillar(t,(0,30,0),1.,5.5,400.,4,.9); backring(t,(0,9.4,11+3*e),17+9*e,1.); nightaura(t,1.,1.,4,flames=.3); FNT.drift(t,(0,0,0),30,40,1.2,-1.); FNG.drift(t,(0,0,0),28,40,1.,-1.); skybeams(t,1.,7,(0,60),170,.5); d2('blur',(0,8,11),k=.7*max(0,1-q/.6)); shoot(V((-1.5,-9,7.6)).lerp(V((-9,-46,13)),e),V((0,8,11)).lerp(V((0,12,19)),e),20.5,hand=1.2); lights(head(FW),1.6,1,**GL); emb_(20,1.,(1,.66,.24)); horizon(t,WI[5]+.15,(0,8,2),.8,3,300.,1.8)
ME_('pullback',WI[5],.8)
ob=S_('@orbit'); OB2=AP('@orbit',.68)
@sh(ob)
def q_ob1(t,u):   # once round him, slowly, because this has not been seen for a very long time
    q=t-ob; wk_(t,KING if 0 else RIS_,1.,7.,1.,lev=4.2,sp=1.,beat=1.0,blink=1.,wind=1.2,bat=dict(gr=120.,dg=.9)); sigil(t,(0,8,0),11,1.,3); wingdust(t,.8,1.); pillar(t,(0,16,0),1.,4.5,300.,3,.55) if cos(2*pi*u)>.2 else None; nightaura(t,.9,1.,4,flames=.3); FNT.drift(t,(0,8,0),17,24,.7,-.8); FNG.drift(t,(0,8,0),16,22,.55,-.6); a=-.35-2*pi*(u*u*(3-2*u)*.4+u*.6)*.96; R_=16.5; shoot((sin(a)*R_,8-cos(a)*R_,7.0+3.0*sin(u*pi)),(0,8,9.6),19.5,hand=.5,roll=.06*sin(u*6)); lights(head(FW),1.2,1,**GL); emb_(20,1.,(1,.66,.24))
MA_('orbit',ob)
@sh(OB2)
def q_ob2(t,u):   # the lashes, and under them the light
    q=t-OB2; o=ss(q,.55,.95); wk_(t,KING,1.,7.,1.,lev=4.2,sp=.95,beat=1.0,blink=1-o,angry=.45*o,wind=.9,bat=dict(dg=.6),eye=1.) if 0 else wk_(t,KING,1.,7.,1.,lev=4.2,sp=.95,beat=1.0,blink=1-o,angry=.45*o,wind=.9,bat=dict(dg=.6)); eyesign(t,o,FW); o>.05 and eyes(FW,(1,.62,.16),.6*o+.8*bump(q,.6,.72,.8,1.05)); cu(FW,u,-.16,-.05,3.5,48,.05,4.55,hand=.2); lights(head(FW),.75,1,**GL); FNG.drift(t,(0,6,3),4,8,.14,-.4); emb_(16,1.,(1,.66,.24)); d2('glow',head(FW),r=3,k=.12*o,col=GLD)
MA_('lids',OB2+.60)
k7_=S_('k7')
@sh(k7_-.10)
def q_k7(t,u):
    wk_(t,KING,1.,7.,1.,lev=4.2,sp=.98,beat=1.0,sayl='k7',angry=.55,wind=.9,bat=dict(dg=.7)); bound5(t,(1,1,0,0,0,0,0,0,1,0)); eyesign(t,1.,FW); nightaura(t,.45,1.,3,flames=.45); backring(t,(0,10.5,12),13,.7); cu(FW,u,.24,.12,5.2,38,-.65,4.35,hand=.35); eyes(FW,(1,.62,.16),.28); lights(head(FW),.85,-1,**GL); emb_(18,1.,(1,.66,.24))
sh_=S_('@shatter'); SH2=AP('@shatter',.27); SH3=AP('@shatter',.58)
@sh(sh_)
def q_sa1(t,u):   # and the chains find out what they were holding
    q=t-sh_; k=ez(.0,.3,q); off=q>.10; wk_(t,track(q,[(0,KING),(.06,CUR,'x'),(.14,OPN,'x'),(9,OPN)]),1.,7.,1.,lev=4.2,sp=track(q,[(0,.8),(.08,.45),(.20,1.05,'x'),(9,1.05)]) if 0 else lerp(.95,.55,bump(q,0,.06,.08,.14))+.08*ss(q,.1,.2),angry=.9,mood_=('blast','rise',ss(q,.1,.8)),bat=dict(lr=20+50*k,gr=150.)); eyesign(t,1.,FW); L,T_=bind12(t,1.,1.,FW,AB,2.,1.8,.24,[0]*10 if off else [1,1,0,0,0,0,1,1,0,0],gates=1.-k); off and (SGC.burst(t,sh_+.10,(0,8,8),24,16,.42,110),MSP_burst(t,sh_+.10,(0,8,8),34),whips(t,[arc3(V(SRC[i])+AB,V(SRC[i])*(1+.2*q)+AB+V((0,0,(3 if SRC[i][2]<2 else -3)))+(V((0,8,8))-V(SRC[i])-AB)*(.8-.8*ez(0,.6,q)),(3*sin(i+q*9),0,5*sin(q*7+i)),40) for i in(0,2,4,5,8,9)],.24,max(0,1-q/.75),1.2)); hit(t,sh_+.10,(0,8,8),GLD,13,1.6); [shock(R_,t,sh_+.10+.06*i,(0,8,8),60+14*i,.8,(pi/2*(i%2),0,0)) for i,R_ in enumerate((R1,R2,R3))]; backring(t,(0,10.,11),20*k+.01,1.); nightaura(t,1.,1.1,6,flames=.35); FNT.burst(t,sh_+.1,(0,8,8),26,.7); shoot(V((1.8,-6.5,6.5)).lerp(V((3.2,-13.5,5.2)),ez(.08,.6,q)),(0,8,9.6),19.5,hand=3.*max(.25,1-q*1.1)); lights(head(FW),1.3,1,**GL); d2('blur',(0,8,8),k=.9*max(0,1-abs(q-.1)/.4)); emb_(26,1.3,(1,.66,.24))
ME_('shatter',sh_+.10,3.,'clash',6)
def skid(t,q,y0=-3.6,y1=-16.,**f):   # he leans into it with all his weight, and the floor still goes past
    y=lerp(y0,y1,ez(.05,1.5,q,2.)); return mal(t,track(q,[(0,'hurt'),(.25,BLKM,'x'),(9,BLKM)]),0,y,0,pi,sp=.55+.25*sin(t*17)*max(0,1-q*.6),fl=-.15+.12*sin(t*13),lash=1.,wide=.8,angry=.3,open=.4,spear=None,**f),y
@sh(SH2)
def q_sa2(t,u):   # the judge goes backwards
    q=t-SH2; court_(t,'blast','rise',ss(q,.1,.9),gold=1.,lit=.9,lr=60,cx=0,cy=8,gr=150.,bend=1.,dg=1.); _,y=skid(t,q); [shock(R_,t,SH2-.15+.16*i,(0,8,3),64,1.1) for i,R_ in enumerate((R1,R2,R3))]; DNK.set(t,(0,8,0),(5+34*ez(0,1.2,q),)*3,.55*(1-ss(q,.4,1.))); PU.set([(s*(.9+.5*((i*.31)%1)),y+1.+(i*.62),.3+.7*((i*.37+t)%1)) for i in range(13) for s in(-1,1)],[.6+.7*((i*.31)%1) for i in range(26)],[.3+.6*((i*.29+q*.5)%1) for i in range(26)]); [d2('sparks',foot(MAL,S),q=(t*3)%1*.8,r=3.,col=(1,.66,.24),seed=int(t*3)+i) for i,S in enumerate('LR')]; S2.burst(t,SH2-.1,(0,2,.3),20,10,.35,90); FNT.drift(t,(0,-6,0),14,10,.6,-3.); shoot(sway((-7.5,y+11.5,1.5),(-6.6,y+12.5,1.7),u),(0,y+.5,5.8),21,hand=2.4); lights(head(MAL),1.5,-1,(1,.84,.50),(1,.60,.2)); d2('speed',k=.5) if 0 else d2('lines',(0,8,7),k=.5*(1-u),col=(1,.84,.46)); emb_(24,1.2,(1,.66,.24))
ME_('pushed',SH2+.04,1.6)
@sh(SH3)
def q_sa3(t,u):   # it goes over the kings, and over the mountains, and it does not stop there
    q=t-SH3; court_(t,'blast','rise',ss(q,.3,1.1),gold=1.,lit=.9,lr=90,cx=0,cy=8,gr=220.,bend=1.-.6*u,dg=1.); wk_=None; pillar(t,(0,8,0),1.,9*(1-.5*u),520.,5,1.-.5*u); horizon(t,SH3-.1,(0,8,3),1.,4,440.,1.7); [RGD[i].set(t,(0,8,6+12*i),(70+330*ez(-.1+.1*i,1.3+.1*i,q,2.),)*2+(22,),.8*(1-u)) for i in(0,1,2)] if 0 else None; d2('glow',(0,8,20),r=130*(1-.3*u),k=.6,col=(1,.70,.28)); d2('rays',(0,8,30),r=200,k=.7*(1-.5*u),col=(1,.80,.42)); skybeams(t,ss(q,.1,.7),7,(0,80),190,.6); floaters(t,1.); dustring(t,SH3-.1,(0,8,2),120,2.); shoot(V((40,-140,52)).lerp(V((46,-158,60)),soft(u)),(0,70,52),19,hand=2.2*max(.3,1-q)); d2('warp',(0,8,10),kind='ring',r=30+170*u,k=.7*(1-u)); emb_(20,1.,(1,.66,.24)); FL(SH3,(1,.90,.66),.6,.16)(t); erupt(t,0,SH3+.3); 
ME_('horizon',SH3,1.3)
# ================================================================ 6. the fallen angel's power
sq=S_('@spears'); SP_2=AP('@spears',.58); MF=V((0,-17,0)); FA0=V((0,8,0))
def field(t,a='after',b=None,k=0,**q): return court_(t,a,b,k,**{**dict(gold=1.,lit=.5,lr=44,cx=0,cy=8,gr=150.,dg=.7,bend=.5,bolt=.25),**q})
def fanpos(t,k=1.,n=12,c=None): a=np.linspace(-1.35,1.35,n); c=c or MF; return np.stack([c.x+np.sin(a)*12.5*k,np.full(n,c.y-2.6)+.5*np.sin(t*2+a*3),c.z+5.5+np.cos(a)*12.5*k],1)
def aimed(P_,to): d=np.array(to,float)-P_; return d/np.linalg.norm(d,axis=1,keepdims=True)
@sh(sq)
def q_sp1(t,u):   # twelve sentences, all of them the same
    q=t-sq; field(t); n=np.array([ez(.15+.05*abs(i-5.5),.55+.05*abs(i-5.5),q) for i in range(12)]); mal(t,track(q,[(0,BLKM),(.4,UPS,'x'),(9,UPS)]),MF.x,MF.y,MF.z,pi,sp=1.,fl=.15,angry=1.,lash=.8,sym=0.); P_=fanpos(t); volley(t,P_,aimed(P_,(0,4,5)),1.15*n if 0 else 1.15,1.,False); JSP.set(P_,aimed(P_,(0,4,5)),1.15*n,t*4); JDG[1].set(t,(0,MF.y-4.,9),12*ez(0,.5,q)+.01,t*.5,1.5,1.,face=pi); [d2('flare',tuple(p),r=2.6*(1-k)+.5,k=.8*(k>.02),col=GLD) for p,k in zip(P_,n)]; c=head(MAL); shoot(sway((6.4,-1.5,1.4),(5.,-2.6,1.2),u),(0,MF.y,8.8),18.5,hand=.9); lights(c,1.5,1,**GL); emb_(20,1.,(1,.66,.24))
ME_('spears',sq+.15,.3)
@sh(SP_2)
def q_sp2(t,u):   # he lets them go
    q=t-SP_2; field(t); mal(t,track(q,[(0,UPS),(.14,DOWNS,'x'),(9,DOWNS)]),MF.x,MF.y,MF.z,pi,sp=1.,angry=1.,open=.6); P0=fanpos(t); D=aimed(P0,(0,10,4)); g=np.array([max(0,q-.14-.035*i) for i in range(12)]); P_=P0+D*(g*78)[:,None]; fw(t,'guard',*FA0,0,1.,7.,1.,sp=.6,angry=.8); nightaura(t,.5,1.,2,flames=.6); volley(t,P_,D,1.2); shock(R2,t,SP_2+.14,(0,MF.y+2,7),26,.5,(pi/2,0,0)); shoot(sway((5.6,-3.6,1.5),(5.0,-4.4,1.4),u),(.2,MF.y,8.0),18,hand=2.2); lights(head(MAL),1.1,-1,**GL); d2('blur',(0,MF.y,7),k=.6*max(0,1-abs(q-.15)/.3)); emb_(20,1.,(1,.66,.24))
ME_('launch',SP_2+.14,1.1)
ru=S_('@rush'); RU=[AP('@rush',k) for k in(0,.24,.46,.70)]; WVP=V((0,-1.,0))
DSH=B(t=(.95,0,.1),h=(-.75,0,0),l=(-.85,.45,0),r=(-.75,.45,0),el=.25,er=.25,a=(.95,.06),b=(-.55,.06),ka=.9,kb=.7,z=-.42); DSL=B(t=(.9,.25,-.5),h=(-.7,0,.4),l=(-.6,.9,0),r=(.9,.6,0),el=.3,er=.9,a=(.3,.1),b=(.95,.1),ka=.6,kb=1.0,z=-.4); SPN=B(t=(.3,0,.9),h=(.1,0,-.3),l=(.3,1.3,0),r=(.3,1.3,0),el=.5,er=.5,a=(.5,.1),b=(.2,.1),ka=.7,kb=.9); COCK=B(t=(-.10,0,-.95),h=(0,0,.85),l=(1.2,.35,0),r=(-.75,1.05,0),el=.5,er=.9,a=(.55,.08),b=(-.5,.10),ka=.55,kb=.45,z=-.25); CUTT=B(t=(.35,0,.95),h=(-.15,0,-.85),l=(-.5,.5,0),r=(1.45,.35,-.5),el=.9,er=.05,a=(.75,.08),b=(-.65,.08),ka=.6,kb=.2,z=-.38)
def strafe(t,tq,n,cx,y0=60,vy=-90.,seed=0,z=(1.,8.),w=14.,sc=1.25):   # the spears he is not hit by
    g=np.random.default_rng(seed).random((n,4)); T0=tq+g[:,0]*.9-.1; P_=np.stack([cx+(g[:,1]-.5)*w+np.sign(g[:,1]-.5)*2.,y0+vy*(t-T0),z[0]+(z[1]-z[0])*g[:,2]],1); P_[:,2]=np.where((t-T0)<-.5,-50,P_[:,2]); return P_,np.tile([[0,np.sign(vy),0.]],(n,1))
@sh(RU[0])
def q_ru1(t,u):   # he does not go round them. he goes through
    q=t-RU[0]; field(t); Y=lambda x:lerp(20,2,(x-RU[0])/(RU[1]-RU[0])); f=lambda x:fw(x,DSH,1.6*sin((x-RU[0])*7),Y(x),0,0,1.,7.,1.,sp=.30,fl=.1,lag=.9,angry=1.,wind=2.,pitch=0.,roll=.25*cos((x-RU[0])*7),g=1.1); fwghost(t,f,3,.045,.6); f(t); y=Y(t); P_,D=strafe(t,RU[0]-.15,12,0.,-24,95.,3,(1.2,7.5),15.); volley(t,P_,D,1.2); coil(t,1.,.26,5); streams_=None; q_=np.linspace(0,1,40); RNG_.set([[(1.6*sin((t-RU[0])*7)+(i-2.5)*.9+.4*sin(x*8+t*9+i),y+1+x*15,2.2+1.2*(i%3)+.5*sin(x*6+t*7+i*2)) for x in q_] for i in range(6)],.42*(1-q_)[None],t=t); d2('lines',(0,y,4),k=.75,col=(1,.82,.46)); shoot((2.2,y-13.5,1.3),(.3,y,4.4),20,hand=2.); lights((0,y,5),1.1,1,**GL); d2('glow',(0,y+2,4),r=7,k=.3,col=GLD); emb_(20,1.,(1,.66,.24)); BN=dustring(t,RU[0],(0,18,.2),18,1.)
ME_('rush',RU[0],1.); [MA_('whizz%d'%i,RU[0]+.16*i) for i in range(5)]
@sh(RU[1])
def q_ru2(t,u):   # left, right, and a wing's width to spare
    q=t-RU[1]; d=RU[2]-RU[1]; field(t); X_=lambda x:lerp(-9,9,(x-RU[1])/d); f=lambda x:fw(x,DSL if sin((x-RU[1])*9)>0 else DSH,X_(x)*0+2.4*sin((x-RU[1])*9),lerp(9,-3,(x-RU[1])/d),.5*abs(cos((x-RU[1])*9)),0,1.,7.,1.,sp=.28+.2*abs(sin((x-RU[1])*9)),fl=.1,lag=.8,angry=1.,wind=2.,pitch=.15,roll=.7*cos((x-RU[1])*9)); fwghost(t,f,4,.05,.7); f(t); p=FW.location; P_,D=strafe(t,RU[1]-.3,13,p.x,-40,100.,8,(1.,7.),11.); volley(t,P_,D,1.25); S_h=[RU[1]+.15+.17*i for i in range(4)]; [(hit(t,a,(6*(-1)**i,10+3*i,.3),GLD,3.,.6),dustring(t,a,(6*(-1)**i,10+3*i,.2),9,.5)) for i,a in enumerate(S_h)]; S2.burst(t,S_h[1],(-6,13,.2),10,15,.22,50); coil(t,1.); y=p.y; shoot((-14.5,y-4.5,2.0),(0,y+.8,4.0),22,hand=1.8,roll=.06*sin(q*9)); lights((p.x,p.y,5),1.1,-1,**GL); d2('lines',(0,y-20,5),k=.4,col=(1,.82,.46)); emb_(18,1.,(1,.66,.24))
[ME_('near%d'%i,RU[1]+.15+.17*i,.35) for i in range(4)]
@sh(RU[2])
def q_ru3(t,u):   # the last three come together. he goes over them, and for a moment there is all the time in the world
    q=(t-RU[2]); tt=RU[2]+q*.55; d=(RU[3]-RU[2])*.55; w=(tt-RU[2])/d; field(t); z=lambda x:5.2*sin(pi*min(1,max(0,(x-RU[2])/d*.62+.22))); f=lambda x:fw(x,SPN,0,lerp(-1,-5,(x-RU[2])/d),z(x),0,1.,7.,1.,sp=.75,fl=.3,lag=.4,angry=.9,wind=1.6,pitch=.35-1.2*(x-RU[2])/d*.3,roll=-2*pi*ss((x-RU[2])/d,-.1,1.)); fwghost(tt,f,3,.05,.6); f(tt); P_=np.array([[-.9,-24+46*w,2.6],[.9,-25+46*w,2.2],[0,-26+46*w,3.4]]); volley(tt,P_,np.tile([[0,1.,0]],(3,1)),1.35); coil(tt,1.); c=V((0,lerp(-1,-5,w),z(tt)+3.2)); FNT.burst(tt,RU[2]-.2,tuple(c),8,.5); shoot(sway((4.6,-15.5,2.4),(3.6,-17,2.2),u),c+V((0,0,.4)),22,hand=.6,roll=.10); lights(c,1.1,1,**GL); d2('warp',c,kind='ring',r=9,k=.4); emb_(18,1.,(1,.66,.24))
ME_('leap',RU[2]); MA_('slow1',RU[2]+.02)
@sh(RU[3])
def q_ru4(t,u):   # all of it into one hand
    q=t-RU[3]; k=ss(q,0,.55); field(t,'after','night',.45*k); f=fw(t,track(q,[(0,'duck'),(.35,COCK,'x'),(9,COCK)]),WVP.x,WVP.y,0,0,1.,7.,1.,sp=.95,fl=.25,lag=-.2,angry=1.,open=.3*k,wind=1.5); p=fist(FW); ONK.set(t*2,p,1.9*k+.05,.95*k); origin10(t,p,.9*k,1.1,2,.4); gather12(t,p,1.,13.,.06,1.3); nightaura(t,.9,1.,5); sigil(t,(0,-1,0),8,k,2); arcs(t,p,1.6,2.4,(1,.84,.46),6,.06); cu(FW,u,.10,-.04,7.4,35,1.7,4.4,hand=1.+1.2*k); eyes(FW,(1,.62,.16),.4); lights(head(FW),.95,1,**GL); emb_(22,1.1,(1,.66,.24))
ME_('gather',RU[3])
wv=S_('@wave'); W_2=AP('@wave',.46)
def wy(t): return lerp(-3.5,-15.0,min(1,max(0,(t-wv-.14)/(CLT-wv-.14)))**.8)   # how far the wave has come
cz=S_('@clash'); CLT=cz+.28; CZ2=AP('@clash',.36); CZ3=AP('@clash',.68); WALL=V((0,-17.5,6.5)); MC=V((0,-22,0))
def waver(t,al=1.): wave12(t,(0,wy(t),4.2),(0,-1,0),10.5,al,.9)
@sh(wv)
def q_wv1(t,u):   # he draws one line in the air
    q=t-wv; field(t,'night','after',ss(q,.12,.5),scar=(0,-1,0,-1,max(.1,-1-wy(t)),1.,2.4)); fw(t,track(q,[(0,COCK),(.14,CUTT,'x'),(9,CUTT)]),*WVP,0,1.,7.,1.,sp=.9,fl=.1,lag=.7*ss(q,.05,.2),angry=1.,open=.8,wind=2.); nightaura(t,.8,1.1,4); q>.10 and waver(t); hit(t,wv+.14,(0,-3.5,4.4),GLD,8,1.3); shock(R2,t,wv+.14,(0,-2,4),40,.7,(pi/2,0,0)); dustring(t,wv+.14,(0,3,.2),26,.5); q<.12 and ONK.set(t*2,fist(FW),1.9,.95); shoot(sway((-5.5,-11.5,1.5),(-7.5,-14.5,1.4),u),(-.4,-1.5,5.2),21,hand=2.4); lights(head(FW),1.1,-1,**GL); d2('blur',(0,-2,5),k=.7*max(0,1-abs(q-.14)/.3)); emb_(22,1.1,(1,.66,.24))
ME_('wave',wv+.14,2.,'clash',4)
@sh(W_2)
def q_wv2(t,u):   # the floor opens under it like cloth
    field(t,scar=(0,-1,0,-1,max(.1,-1-wy(t)),1.,2.8)); y=wy(t); waver(t); mal(t,'guard',*MC,pi,sp=.9,wide=.9,angry=.5); S2.burst(t,W_2,(0,y+1,.3),13,20,.34,70); PU.set([((i%9-4)*1.9,y+2.5+(i//9)*3.2,.6+.9*((i*.37+t)%1)) for i in range(27)][:26],[1.1+.9*((i*.31)%1) for i in range(26)],[.3+.2*(i//9)+.2*((i*.3)%1) for i in range(26)]); e=soft(u); shoot(V((15,y+13,9.5)).lerp(V((13,y+11,7.5)),e),(0,y-3.,3.6),20,hand=2.); lights(head(MAL),1.4,1,**GL); d2('speed',k=.0) if 0 else d2('lines',(0,y-20,5),k=.45,col=(1,.82,.46)); emb_(20,1.,(1,.66,.24))
MA_('roar',W_2)
def press(t,brk=0.,k=1.,push=0.,**h):   # the law on one side, and on the other side somebody it was never written for
    field(t,**{**dict(a='blast',b='after',k=.55,lit=.95,lr=40,cx=0,cy=-16,scar=(0,-1,0,-1,14,1.,2.8)),**h}); mal(t,B(t=(.05+.15*push,0,0),h=(-.10,0,0),l=(1.6-.2*push,.30,0),r=(1.6-.2*push,.30,0),el=.15+.5*push,er=.15+.5*push,a=(.5,.12),b=(-.45,.12),ka=.55,kb=.35,z=-.18),MC.x,MC.y-1.6*push,0,pi,sp=.9+.06*sin(t*31),fl=.2,wide=.5,angry=.7,open=.5,lash=1.); wall12(t,WALL-V((0,.8*push,0)),pi,7.2,k,brk,CLT); t>CLT-.1 and wave12(t,(0,-15.0-.8*push,4.4),(0,-1,0),10.5,1.,.9)
@sh(cz)
def q_cz1(t,u):   # everything he has, in front of him, just in time
    q=t-cz; press(t,0.,ez(.0,.2,q)); q<.30 and wave12(t,(0,wy(t),4.4),(0,-1,0),10.5,1.,.9); c=V((0,-15.8,6)); goldblow(t,CLT,tuple(c),2.,10.,True); shock(R1,t,CLT,(0,-16,1),80,1.); MSP_burst(t,CLT,c,40); arcs(t,c,5,5,(1,.88,.52),8,.07); shoot(sway((-17.5,-13,3.4),(-18.5,-12.,3.0),u),(0,-16,6.2),20.5,hand=3.); lights(head(MAL),1.3,-1,**GL); fw(t,CUTT,*WVP,0,1.,7.,1.,sp=.9,angry=1.); d2('blur',c,k=.95*max(0,1-abs(t-CLT)/.35)); emb_(24,1.3,(1,.70,.3))
ME_('wallup2',cz+.02); ME_('clash',CLT,2.8,'clash',6)
@sh(CZ2)
def q_cz2(t,u):   # slow. gold on one side, night on the other, and a line between them too bright to look at
    q=t-CZ2; tt=CZ2+q*.35; press(tt,.10*u,1.,.5*u); c=V((0,-16.4,6)); OWG.set(tt,c,(7.5+u,1.2,7.5+u),.9); ONK.set(tt,c+V((0,1.6,0)),(6.8,1.6,6.8),.6); d2('glow',c,r=18,k=.6,col=(1,.78,.36)); d2('rays',c,r=32,k=.8,col=(1,.84,.50)); [d2('bolt',c,c+V((9*cos(a),1.5*sin(a*3),9*sin(a))),w=.12,col=(1,.86,.5),seed=int(t*16)+i,j=.3) for i,a in enumerate(np.arange(8)*.785+int(t*16)*.7)]; MSP.set(np.array(c)+(MSP.u[:,:3]-.5)*[20,9,16]*(.5+.6*u),.06*(.3+MSP.u[:,4])); S2.hang(tt,(0,-16,1),12,11,.3,1.,60,4); shoot(sway((-23.,-17.2,6.2),(-21,-15.6,5.6),u),c,22,hand=.8,roll=.05-.1*u); lights(head(MAL),1.,-1,**GL); d2('warp',c,kind='ring',r=14,k=.7); emb_(20,1.,(1,.72,.32))
MA_('slow2',CZ2)
@sh(CZ3)
def q_cz3(t,u):   # he sees the first crack before he hears it
    q=t-CZ3; press(t,.14+.30*u*u,1.,.6+.4*u); c=V((0,-16.6,6)); d2('glow',c,r=13,k=.35+.5*u,col=(1,.80,.40)); cu(MAL,u,-.42,-.28,5.0,41,-.3,4.4,hand=2.+2.5*u); lights(head(MAL),1.3+.8*u,1,(1,.86,.54),(1,.62,.2)); d2('screencrack',c,k=.0) if 0 else None; hit(t,CZ3+.18,tuple(at(MAL,'head',(.9,-3,4.6))),GLD,2.5,.7); hit(t,CZ3+.50,tuple(at(MAL,'head',(-1.1,-3,4.2))),GLD,3,.8); d2('flash',k=max(0,(u-.72)/.28)**1.4,col=(1,.95,.82)); emb_(22,1.1,(1,.70,.3))
ME_('crackW0',CZ3+.18,.6); ME_('crackW1',CZ3+.50,.8)
bo=S_('@boom'); BO=[AP('@boom',k) for k in(0,.13,.44,.72)]
def blast12(t,t0,c=(0,-14,5),r=1.,life=2.6):   # the whole kingdom sees this
    q=t-t0; e=1-math.exp(-q*1.5); f=max(0,1-q/life); OWG.set(t,c,(34*r*(.4+.6*e),)*3 if 0 else 34*r*(.4+.6*e),.95*f**.5); ONK.set(t*.8,c,44*r*(.35+.65*e),.55*f); DWG.set(t,(c[0],c[1],0),(75*r*e+1,)*3,.6*f); [RGD[i].set(t,(c[0],c[1],4+20*i*r),((110+40*i)*r*e+1,)*2+(18*r,),.9*f) for i in range(4)]; horizon(t,t0+.1,c,1.,2,420*r,life) if 0 else None; d2('glow',c,r=100*r,k=.9*f,col=(1,.74,.32)); d2('rays',c,r=170*r,k=.9*f,col=(1,.84,.48)); d2('warp',c,kind='ring',r=210*r*e,k=.9*f); BG.set(t,(c[0],c[1],-5),(9*r*f+.1,)*2+(480*r,),.8*f); shock(R1,t,t0,c,240*r,1.6); shock(R2,t,t0+.15,c,300*r,1.9)
@sh(BO[0])
def q_bo1(t,u):   # black, for the length of a heartbeat, and then it is day
    q=t-bo; field(t,'blast',lit=1.,lr=80); c=(0,-16,6); ONK.set(t,c,3+30*ez(0,.4,q),1.); OWG.set(t,c,1.5+20*ez(.08,.5,q),1.); fw(t,'guard',*WVP,0,1.,7.,1.,sp=.4); d2('lines',c,k=1.,col=(1,.88,.6)); d2('glow',c,r=40,k=.9,col=(1,.80,.4)); shoot((-16,4,4),c,20,hand=3.5); d2('blur',c,k=.9); d2('flash',k=ss(q,.22,.55),col=(1,.97,.88))
ME_('boom',bo,3.5,'clash',8)
@sh(BO[1])
def q_bo2(t,u):   # from the edge of the kingdom it is the size of a sunrise
    q=t-BO[1]; court_(t,'blast','after',ss(q,.5,2.),gold=1.,lit=1.,lr=120,cx=0,cy=-14,gr=260.,bend=.9-.5*u,dg=1.,bolt=0.); blast12(t,BO[1]-.12); floaters(t,1.); skybeams(t,ss(q,.3,1.1),7,(0,90),200,.6); dustring(t,BO[1],(0,-10,2),130,2.5); shoot(V((26,-132,66)).lerp(V((31,-150,76)),soft(u)),(0,55,44),19.5,hand=2.6*max(.25,1-q)); d2('flash',k=max(0,1-q/.45),col=(1,.97,.88)); emb_(24,1.2,(1,.70,.3)); erupt(t,1,BO[1]+.5); SGL.burst(t,BO[1],(0,-14,6),70,20,2.2,90,floor=-60)
ME_('dawn',BO[1]+.05,1.5)
@sh(BO[2])
def q_bo3(t,u):   # and a long way above, a row of windows turns gold
    q=t-BO[2]; f=bump(q,.1,.3,.55,1.3); sky12(t,'thr12d','thr12',.5*f,sh=.1+.3*f,win=.55+1.1*f); pose(SE,alive(B(t=(-.03,0,0),h=(.05,0,.0),l=(.2,.25,0),r=(.2,.25,0),el=.9,er=.9,a=(.04,.07),b=(-.04,.07)),t,SE)); put(SE,0,-24,0,yaw=0,sc=1.5); bpy.context.view_layer.update(); [w.set(SE,t,.25,-.3,0,.08,1.2) for w in WSE]; d2('glow',(0,-66,20),r=26*(.4+f),k=.45*f+.1,col=(1,.80,.42)); d2('rays',(0,-60,20),r=46,k=.8*f,col=(1,.86,.54)); shoot(sway((3.4,8.5,4.6),(2.6,5.5,4.8),u),(0,-40,15.5),20,hand=.5+1.2*f); rim((0,-40,16),(0,-24,8),9000*(.3+f),(1,.80,.45)); MG.rise(t,(0,-20,0),14,20,.05,.1,1.); d2('vignette',k=.5)
ME_('window',BO[2]+.12,.35)
@sh(BO[3])
def q_bo4(t,u):   # what comes out of the smoke first is a wing, and it is shaking
    q=t-BO[3]; field(t,'after','yard',.4,scar=(0,-1,0,-1,20,.8,2.8)); K_=B(t=(.50,0,.1),h=(.25+.0*q,0,-.1),l=(1.3,.2,0),r=(.5,.5,0),el=.3,er=.9,a=(1.35,.15),b=(-.15,.15),ka=1.6,kb=1.55,z=-.95); mal(t,track(q,[(0,K_),(.5,K_),(1.2,'hurt' if 0 else B(t=(.25,0,.1),h=(-.05,0,0),l=(.9,.35,0),r=(.5,.5,0),el=.6,er=.9,a=(.6,.15),b=(-.25,.15),ka=.8,kb=.7,z=-.25))]),0,-27,0,pi,sp=.50+.16*sin(t*11)*max(0,1-u*.7),fl=-.35+.16*sin(t*8.3),spear=None,sad=.4,wide=.3,open=.4,lash=.3); P2.set([((-9+18*((i*.618)%1)),-25.5-4*((i*.37)%1)+.6*sin(t+i),.3+2.6*((i*.37+t*.12)%1)) for i in range(26)],[1.+1.3*((i*.31)%1) for i in range(26)],[.35+.6*ss(q,0,1.4)*.6+.3*((i*.7)%1) for i in range(26)],((.055,.036,.034),(.15,.10,.088),(.42,.26,.17))); FNG.drift(t,(0,-24,0),10,10,.35,.6); shoot(sway((4.6,-13.5,1.3),(3.6,-14.4,1.6),u),(0,-27,5.4),21.5,hand=.7); lights(head(MAL),1.1,1,**GL); emb_(24,1.1,(1,.60,.22))
ME_('kneel',BO[3]+.1,.25); ME_('getup',BO[3]+.9)
MK_=V((0,-27,0)); WKA=S_('@near')-1.4; WKE=S_('m11')+.1; FWE=V((0,-15.5,0))
def nearer(t): return lerp(1.,FWE.y,min(1,max(0,(t-WKA)/(WKE-WKA))))
DAZ=B(t=(.10,0,.06),h=(-.10,0,0),l=(.35,.35,0),r=(.45,.45,0),el=.75,er=.8,a=(.22,.14),b=(-.20,.14),ka=.25,kb=.35,z=-.06)
@sh(S_('m10')-.12)
def q_m10(t,u): field(t,'after','yard',.4); mal(t,DAZ,*MK_,pi,sp=.45+.07*sin(t*9),fl=-.30,sayl='m10',wide=.75,sad=.3,angry=0.,blink=0); cu(MAL,u,-.20,-.10,4.2,45,-.1,4.5,hand=.5); lights(head(MAL),1.05,1,(1,.84,.56),(1,.56,.18)); emb_(18,1.,(1,.60,.22))
ne=S_('@near'); STN=[ne+.06+.60*i for i in range(3)]
@sh(ne-.05)
def q_ne1(t,u):   # he is in no hurry either, now
    field(t,'after','yard',.4,scar=(0,-1,0,-1,20,.7,2.8)); k=t-ne; go(FW,t,WKA,WKA+6.,(0,1.),(0,-18.)); w=KING.copy(); y=FW.location.y; x_=FW.location.copy(); [setm(m,grow=1.) for m in FWG]; [I.__setattr__('default_value',1.1) for I in FWR]; setm(FWK,k=.6,al=1.,e=3.); [(P(FW,'tail.'+S,.35+.14*sin(t*6+s)),P(FW,'tip.'+S,.4+.2*sin(t*7+s))) for S,s in(('L',1),('R',-1))]; face(FW,t,angry=.5); goldeyes(1.); bpy.context.view_layer.update(); WNT.set(FW,t,.72,-.02+.05*sin(t*1.5),.15,1.,1.1,1.,1.); wingdust(t,.7,1.); nightaura(t,.75,1.1,3,flames=.9); [floorbolts(t,(0,y),9,4,1.,(1,.72,.26))]; P2.set([((-13+26*((i*.618)%1)),y+4+5*((i*.37)%1),.3+3.*((i*.37+t*.10)%1)) for i in range(26)],[1.2+1.4*((i*.31)%1) for i in range(26)],[.4+.5*((i*.7+t*.1)%1) for i in range(26)],((.035,.024,.026),(.10,.068,.064),(.32,.19,.12))); shoot(sway((2.6,y-10.2,1.0),(1.8,y-9.4,1.1),u),(0,y,6.4),20,hand=.5); lights(head(FW),1.1,1,**GL); d2('rays',(0,y+14,9),r=30,k=.4,col=(1,.66,.28)); emb_(22,1.1,(1,.60,.22)); FNT.drift(t,(0,y,0),11,14,.45,.8)
[ME_('fstep%d'%i,x,.10) for i,x in enumerate(STN) if x<S_('m11')]
@sh(S_('m11')-.12)
def q_m11(t,u):   # he knows that name. everybody in heaven does. nobody says it
    field(t,'after','yard',.4); mal(t,DAZ,*MK_,pi,sp=.38+.05*sin(t*9),fl=-.34,sayl='m11',wide=.9,sad=.5,angry=0.,blink=0,amp=.7); cu(MAL,u,.16,.06,3.5,49,.0,4.55,hand=.35); lights(head(MAL),.95,-1,(1,.80,.50),(1,.54,.16)); d2('glow',head(MAL)+V((0,3,0)),r=3,k=.10,col=GLD); emb_(16,.9,(1,.60,.22))
@sh(S_('k8')-.14)
def q_k8(t,u): field(t,'after','yard',.4); fw(t,KING,*FWE,0,1.,7.,1.,sp=.85,sayl='k8',angry=.55,wind=.7); nightaura(t,.5,1.05,3,flames=.55); eyesign(t,1.,FW); cu(FW,u,-.22,-.12,4.4,42,-.35,4.45,hand=.3); eyes(FW,(1,.62,.16),.30); lights(head(FW),.85,1,**GL); emb_(18,1.,(1,.60,.22))
K8B=S_('k8')+(E_('k8')-S_('k8'))*.55
@sh(K8B)
def q_k8b(t,u): field(t,'after','yard',.4); fw(t,KING,*FWE,0,1.,7.,1.,sp=.95,sayl='k8',angry=.6,wind=.7); nightaura(t,.6,1.1,4,flames=.7); mal(t,DAZ,*MK_,pi,sp=.35,fl=-.34,wide=.6); cu(FW,u,-.44,-.30,7.4,31,-1.5,4.7,hand=.3); lights(head(FW),1.3,-1,**GL); rim((-5,-22,11),(0,-27,7),800,(1,.5,.16)); emb_(20,1.,(1,.60,.22)); backring(t,(0,-13,11),11,.45)
# ================================================================ 7. heaven declares war
th=S_('@throne'); tu=S_('@turn'); se_=S_('@seven'); HS=(0.,26.,0.); HM=(1.6,9.5,0.)
KNM,KNU=[B(t=(.32,0,0),h=(h_,0,0),l=(.55,.25,0),r=(1.15,-.15,.2),el=.5,er=1.5,a=(1.45,.10),b=(-.12,.10),ka=1.55,kb=1.60,z=-1.02) for h_ in(.38,-.12)]   # head bowed; or lifted, to speak
def TURN(t): return ss(t,tu+.05,S_('g2')+.75)
def court7(t,sev=0.,each=None,sv=None,sayl=None,say2=None,a='thr12',b=None,k=0,sp=.35,ms=True,yaw=None,wn=1.,up=0,**f):
    sky12(t,a,b,k,sh=.16,win=wn); y=pi*(1-TURN(t)) if yaw is None else yaw; w=sv if sv is not None else B(t=(-.03,0,0),h=(.02,0,0),l=(.18,.25,0),r=(.18,.25,0),el=.85,er=.85,a=(.04,.07),b=(-.04,.07)); pose(SE,alive(w,t,SE,.7)); put(SE,*HS,yaw=y,sc=1.5); say(SE,t,sayl,**f) if sayl else face(SE,t,**f); bpy.context.view_layer.update(); [q.set(SE,t,sp,-.3+.03*sin(t*1.4-i*.5),.05,.10,1.2) for i,q in enumerate(WSE)]
    if ms: pose(SO,alive(KNU if up else KNM,t,SO,1.3)); put(SO,*HM,yaw=pi,sc=SO['sc']); g=dict(sad=.5,wide=.2); say(SO,t,say2,**g) if say2 else face(SO,t,**g); bpy.context.view_layer.update(); WSO.set(SO,t,.25,-.45,0,.10,1.)
    seven12(t,sev,each); MG.rise(t,(0,20,0),20,26,.05,.06,1.)
@sh(th)
def q_th1(t,u):   # it is very quiet up here
    court7(t,say2='g1'); e=soft(u); shoot(V((-5.5,-26,15.5)).lerp(V((-3.0,-13,8.0)),e),V((0,40,19)).lerp(V((.2,26,9.5)),e),20,hand=.35); lights((0,26,8),.9,1,**HV); d2('rays',(0,58,32),r=50,k=.35,col=(1,.92,.70)); d2('flash',k=max(0,1-(t-th)/.35)*.7,col=(1,.97,.90)); FE.drift(t,(0,18,0),12,20,.4,.6)
MA_('heaven',th)
@sh(S_('g1')-.10)
def q_g1(t,u): court7(t,say2='g1',up=1); cu(SO,u,.30,.18,5.4,40,-.9,3.7,hand=.35); lights(head(SO),.42,1,**HV)
G1B=S_('g1')+(E_('g1')-S_('g1'))*.55
@sh(G1B)
def q_g1b(t,u): court7(t,say2='g1',angry=.2); cu(SE,u,2.5,2.62,5.4,40,-.1,4.55,hand=.3) if 0 else cu(SE,u,.62,.52,4.6,42,-.2,4.5,hand=.3); lights(head(SE),.42,1,**HV)
@sh(tu)
def q_tu1(t,u):   # he turns his back to the throne, and the window takes all of his face
    court7(t,angry=.3); e=soft(u); shoot(sway((-10.5,15.5,4.4),(-8.5,12.5,4.8),u),(0,26,6.6),24,hand=.4); lights(head(SE),.62,-1,**HV); FE.drift(t,(0,22,0),9,16,.4,.6); d2('rays',(0,-40,30),r=40,k=.3,col=(1,.92,.70))
MA_('turn',tu+.05)
@sh(S_('g2')-.05)
def q_g2(t,u):   # there is a window as tall as a tower, and he looks through it at something he buried
    court7(t,say2='g2',angry=.25); shoot(sway((4.2,40.5,7.4),(3.0,38.5,7.8),u),(-.4,-20,12.0),22,hand=.35); rim((0,10,16),(0,26,8),2200,(1,.90,.66)); d2('rays',(0,-66,22),r=48,k=.45,col=(1,.90,.62)); d2('glow',(0,-68,24),r=30,k=.22,col=(1,.86,.56))
G2B=S_('g2')+(E_('g2')-S_('g2'))*.50
@sh(G2B)
def q_g2b(t,u): court7(t,say2='g2',up=1); cu(SO,u,.34,.24,4.6,44,-1.0,3.6,hand=.3); lights(head(SO),.45,-1,**HV)
li=S_('@lids')
@sh(li)
def q_li1(t,u): q=t-li; court7(t,ms=False,sad=.55*(1-ss(q,.6,1.1)),blink=ss(q,.30,.75)); cu(SE,u,-.12,-.05,3.4,48,.0,4.55,hand=.2); lights(head(SE),.55,1,**HV); FE.drift(t,(0,22,2),7,12,.3,.5)
MA_('eyeshut',li+.35)
@sh(S_('s3')-.08)
def q_s3(t,u): q=t-S_('s3'); court7(t,ms=False,sayl='s3',sad=.35,angry=.25,blink=1-ss(q,.15,.5)); cu(SE,u,.20,.10,4.0,45,-.2,4.5,hand=.25); lights(head(SE),.55,-1,**HV)
@sh(se_)
def q_se1(t,u):   # one after another, until there is no corner of the hall that they do not reach
    q=t-se_; e=[ez(.02+.13*abs(i),.30+.13*abs(i),q) for i in range(7)]; court7(t,0,e,b='thr12d',k=.55*ss(q,0,.8),angry=.5,sp=.35+.5*ss(q,.2,1.4)); [shock(R2 if i%2 else R3,t,se_+.05+.13*i,tuple(MV['sym'][i][1]),14,.8,(pi/2,0,0)) for i in range(7)]; e_=soft(u); shoot(V((1.5,5.5,2.6)).lerp(V((.6,-1.5,2.0)),e_),V((0,40,16)).lerp(V((0,48,21)),e_),20,hand=.5); lights(head(SE),1.,1,(1,.86,.58),(1,.80,.46)); d2('rays',(0,60,28),r=50,k=.7*u,col=(1,.84,.50))
[ME_('sym%d'%i,se_+.05+.13*i,.12) for i in range(7)]
@sh(S_('s4')-.10)
def q_s4(t,u):   # and it is said
    court7(t,1.,sayl='s4',a='thr12d',angry=.65,sp=.9,ms=False,amp=1.); cu(SE,u,-.14,-.06,6.4,36,-2.0,4.3,hand=.3); lights(head(SE),.75,1,(1,.90,.70),(1,.80,.46)); eyes(SE,(1,.82,.42),.25)
S4B=S_('s4')+(E_('s4')-S_('s4'))*.45
@sh(S4B)
def q_s4b(t,u): court7(t,1.,sayl='s4',a='thr12d',angry=.8,sp=.9,ms=False); cu(SE,u,.10,.02,3.3,50,-.05,4.6,hand=.2); lights(head(SE),.62,-1,(1,.90,.70),(1,.80,.46)); eyes(SE,(1,.82,.42),.35); d2('vignette',k=.4)
ab=S_('@above'); AB_2=AP('@above',.27); AB3=AP('@above',.58); FAP=V((0,0,74))
def high(t,v=RIS_,sp=1.,yaw=0.,a='after',b='war10',k=.35,p=None,**f): p=p or FAP; court_(t,a,b,k,**{**dict(gold=.6,gr=170.,dg=.45,bend=.35,bolt=.9,lit=.15,lr=60),**f.pop('bat',{})}); fw(t,v,p.x,p.y,p.z,yaw,1.,7.,1.,sp=sp,lev=.3,beat=1.9,wind=1.,**f); wingdust(t,.9,1.)
@sh(ab)
def q_ab1(t,u):   # over the kingdom there is a new shape in the sky
    q=t-ab; high(t,angry=.4); e=soft(u); shoot(V((-30,-66,50)).lerp(V((-20,-52,58)),e),V((0,10,70)).lerp(V((0,4,77)),e),20,hand=.5); d2('flash',k=max(0,1-q/.4)*.8,col=(1,.95,.84)); FNT.drift(t,(0,-6,62),18,26,.8,.9); nightaura(t,.55,1.,3,flames=.5); lights(head(FW),1.8,1,**GL); [RKS.set(np.zeros((84,3))-900,.01,np.zeros((84,3)))] if 0 else None; floaters(t,1.); emb_(20,1.,(1,.5,.18))
ME_('return',ab,.3)
@sh(AB_2)
def q_ab2(t,u):   # he looks down at what is his, and then up at what was
    q=t-AB_2; high(t,track(q,[(0,B(t=(.0,0,0),h=(.35,0,.25),l=(.28,.62,0),r=(.28,.62,0),el=.45,er=.45,a=(.10,.08),b=(-.16,.08),ka=.3,kb=.6)),(.9,B(t=(.0,0,0),h=(.35,0,.25),l=(.28,.62,0),r=(.28,.62,0),el=.45,er=.45,a=(.10,.08),b=(-.16,.08),ka=.3,kb=.6)),(2.,B(t=(-.06,0,0),h=(-.30,0,-.05),l=(.28,.62,0),r=(.28,.62,0),el=.45,er=.45,a=(.10,.08),b=(-.16,.08),ka=.3,kb=.6))]),sp=.9,angry=.5,lookL=0.); eyesign(t,1.,FW); a=.9-.75*soft(u); c=head(FW); shoot(c+V((sin(a)*7.4,-cos(a)*7.4,-.7)),c+V((0,0,-.35)),34,hand=.35); lights(c,.85,1,k=(1,.86,.74),r=(1,.36,.12)); eyes(FW,(1,.62,.16),.22); nightaura(t,.35,1.,2,flames=.35); FNG.drift(t,(0,-2,70),6,10,.2,.6); emb_(18,1.,(1,.5,.18))
@sh(AB3)
def q_ab3(t,u):   # from the ground, this is what it looks like when heaven's oldest mistake comes back
    q=t-AB3; d=E_('@above')-AB3; k=ez(d-1.25,d-.45,q); high(t,track(q,[(0,RIS_),(d-1.35,RIS_),(d-1.0,CUR if 0 else B(t=(.10,0,0),h=(.10,0,0),l=(.45,.75,0),r=(.45,.75,0),el=.6,er=.6,a=(.15,.08),b=(-.10,.08),ka=.4,kb=.6)),(d-.72,OPN,'x'),(99,OPN)]),sp=lerp(.95,1.05,k)-.25*bump(q,d-1.35,d-1.05,d-.85,d-.72),angry=.7,b='night',k=.35*u,bat=dict(dg=.45+.4*k)); c=V((0,0,FAP.z)); backring(t,c+V((0,2.,7.)),15*(.55+.45*k),.55+.45*k); hit(t,AB3+d-.72,tuple(c+V((0,0,7))),GLD,12,1.2); shock(R1,t,AB3+d-.72,tuple(c+V((0,2,7))),90,1.,(pi/2,0,0)); nightaura(t,.7+.3*k,1.1,5,flames=.7); FNT.drift(t,(0,0,60),20,34,.9,1.); skybeams(t,k,5,(0,80),150,.4); e=soft(u); shoot(V((-5.5,-20,FAP.z-13)).lerp(V((-1.2,-24.5,FAP.z-11)),e),V((0,0,FAP.z+7.6)),17.5,hand=.35+1.5*k); lights(head(FW),1.5+.5*k,1,**GL); eyes(FW,(1,.62,.16),.3+.9*k); emb_(22,1.1,(1,.5,.18)); d2('fade',k=ss(u,.965,1.))
ME_('final',AP('@above',1.)-.72,1.4,'fire',3)
@sh(S_('@black'))
def q_blk(t,u): show(); mood(t,'dark9'); shoot((0,-10,2),(0,0,2),30); d2('fade',k=1.)
@sh(S_('@end'))
def q_end1(t,u):   # one black feather, and its edge is still burning
    show(); mood(t,'dark9'); q=t-S_('@end'); p=V((.5*sin(q*1.3),0,2.9-.7*q)); FNT.set(np.tile([p],(90,1))*np.where(np.arange(90)[:,None]==0,1,0)+np.where(np.arange(90)[:,None]==0,0,-900),1.05,np.tile([[.7*sin(q*1.3),.6,.4]],(90,1))); d2('glow',p,r=3.,k=.45*(1-ss(u,.75,1.)),col=(1,.56,.16)); lights(p,.55*(1-ss(u,.8,1.)),1,(1,.80,.50),(1,.56,.18),1.8); FLS[0].set(t,(0,16,1.2),14,(q-2.5)*.05,1.4,.22*ss(u,.0,.3)*(1-ss(u,.85,1.)),face=0.); MGO.rise(t,(0,3,-5),8,12,.03,.12,.6); shoot((.2,-11,.6),(0,0,.9),28,hand=.2); d2('fade',k=ss(u,.90,1.))
ME_('title',S_('@end')+.05)
