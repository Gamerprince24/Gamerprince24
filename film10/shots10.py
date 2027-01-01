# ================================================================ EPISODE 5, SHOT BY SHOT. Run inside film10.py
MARKS_T={}; MA_=MARKS_T.__setitem__
IS=dict(k=(1,.84,.78),r=(1,.17,.07)); OS_=dict(k=(1,.90,.74),r=(1,.68,.26))
FL=lambda t0,c,k=.7,d=.10: (lambda t:0<=t-t0<d and d2('flash',k=k*(1-(t-t0)/d),col=c))
def sway(p0,p1,u,pw=None): e=soft(u); return V(p0).lerp(V(p1),e)
def whip_(q,d=.22,dx=700,dy=0): 0<=q<d and d2('whip',k=(1-q/d)**1.6,dx=dx,dy=dy)
def rk(t,ks):   # [(time, pose, blade direction in the fist, roll of the blade, how it gets there)] -> pose, sword
    v=track(t,[(a,p,e) for a,p,_,_,e in ks]); a=[k for k in ks if k[0]<=t] or [ks[0]]; b=[k for k in ks if k[0]>t] or [ks[-1]]; a,b=a[-1],b[0]; k=EASE[b[4]](min(1,max(0,(t-a[0])/(b[0]-a[0])))) if b[0]>a[0] else 1.; d=V(a[2]).lerp(V(b[2]),k); return v,dict(dl=tuple(d.normalized()),roll=lerp(a[3],b[3],k))
def fst(r,ks,t):   # a place that changes: [(time,(x,y[,z]),ease)]
    if t<=ks[0][0]: return V(tuple(ks[0][1])+((0,) if len(ks[0][1])<3 else ()))
    for a,b in zip(ks,ks[1:]):
        if t<b[0]: k=EASE[b[2]]((t-a[0])/(b[0]-a[0])); p,q=[V(tuple(z)+((0,) if len(z)<3 else ())) for z in(a[1],b[1])]; return p.lerp(q,k)
    return V(tuple(ks[-1][1])+((0,) if len(ks[-1][1])<3 else ()))
# how he holds himself
RID=B(t=(-.06,0,.06),h=(.10,0,-.06),l=(.18,.42,0),r=(.22,.36,0),el=.38,er=.30,a=(.12,.13),b=(-.12,.13)); DLR=(.10,-.42,-.90)
RLN=B(t=(.26,0,.12),h=(.14,0,-.10),l=(.25,.48,0),r=(.25,.42,0),el=.55,er=.35,a=(.35,.13),b=(-.25,.14),ka=.3,kb=.15,z=-.10)
RUP=B(t=(-.20,0,-.15),h=(-.08,0,.15),l=(.35,.55,0),r=(2.75,.22,0),el=.7,er=.20,a=(.28,.15),b=(-.26,.15),ka=.2,kb=.2,z=-.05); DUP=(0,.10,-1)
RCRO=B(t=(.62,0,-.45),h=(-.42,0,.40),l=(.7,.5,0),r=(-.55,.75,0),el=.7,er=.3,a=(1.05,.14),b=(-.45,.14),ka=1.25,kb=.55,z=-.55)
RRUN=B(t=(.78,0,-.55),h=(-.55,0,.45),l=(1.1,.3,0),r=(-.35,1.05,0),el=1.0,er=.15,a=(1.15,.06),b=(-.95,.06),ka=.6,kb=.9,z=-.30)
W1=B(t=(.10,.05,-1.15),h=(-.08,0,.95),l=(1.05,.30,0),r=(.10,1.42,0),el=.8,er=.20,a=(.65,.12),b=(-.55,.14),ka=.7,kb=.25,z=-.32); DH=(0,-.12,-1)
E1=B(t=(.24,-.05,1.15),h=(-.14,0,-.95),l=(-.35,.75,0),r=(1.45,-.42,0),el=.7,er=.05,a=(-.45,.14),b=(.80,.12),ka=.25,kb=.75,z=-.40)
W2=B(t=(-.30,0,-.45),h=(-.02,0,.40),l=(1.5,.35,0),r=(2.95,.35,0),el=.9,er=.75,a=(.70,.12),b=(-.45,.14),ka=.55,kb=.4,z=-.15); DB=(0,-.92,-.38)
E2=B(t=(.52,0,.45),h=(-.38,0,-.38),l=(.35,.70,0),r=(1.18,-.05,0),el=.6,er=.0,a=(.95,.12),b=(-.70,.14),ka=1.0,kb=.25,z=-.50)
PRS=B(t=(.46,0,.30),h=(-.26,0,-.24),l=(1.25,-.20,0),r=(1.42,-.05,0),el=.55,er=.10,a=(.85,.12),b=(-.62,.14),ka=.85,kb=.20,z=-.42)
W3=B(t=(.34,.10,.95),h=(-.22,0,-.80),l=(-.2,.7,0),r=(.72,-.50,0),el=.6,er=.10,a=(.35,.12),b=(.55,.14),ka=.6,kb=.7,z=-.42)
E3=B(t=(-.28,-.08,-.70),h=(-.05,0,.60),l=(.7,.5,0),r=(2.45,.95,0),el=.8,er=.05,a=(.55,.12),b=(-.40,.14),ka=.3,kb=.2,z=-.05)
SPN=B(t=(.18,0,.20),h=(-.06,0,-.10),l=(.3,1.25,0),r=(.25,1.45,0),el=.2,er=.05,a=(.55,.14),b=(-.45,.16),ka=.7,kb=.4,z=-.35)
RUP2=B(t=(-.36,0,0),h=(-.22,0,0),l=(2.85,-.12,0),r=(2.85,-.02,0),el=.55,er=.45,a=(.35,.16),b=(-.35,.16),ka=.3,kb=.45,z=-.05)
RSL=B(t=(.80,0,0),h=(-.46,0,0),l=(.95,-.20,0),r=(.90,-.05,0),el=.2,er=.15,a=(1.05,.16),b=(-.55,.16),ka=1.35,kb=.55,z=-.72)
RRO=B(t=(-.34,0,0),h=(-.42,0,0),l=(.55,1.05,0),r=(.62,1.00,0),el=1.05,er=.95,a=(.42,.22),b=(-.38,.22),ka=.55,kb=.35,z=-.18)
RBEN=B(t=(.48,0,0),h=(.42,0,0),l=(.35,.45,0),r=(.45,.40,0),el=.55,er=.5,a=(.40,.18),b=(-.35,.18),ka=.55,kb=.35,z=-.22)
RKN=B(t=(.46,0,.1),h=(.40,0,0),l=(.75,.35,0),r=(1.05,.10,0),el=.55,er=.75,a=(1.50,.10),b=(-.05,.10),ka=1.55,kb=1.60,z=-1.02)
# how he answers
LOOKB=B(t=(-.04,0,-.55),h=(.0,0,-.75),l=(.18,.22,0),r=(.10,.16,0),el=.45,er=.35,a=(.10,.08),b=(-.12,.10))
READY=B(t=(.10,0,.18),h=(-.02,0,-.12),l=(.62,.26,0),r=(.42,.28,0),el=.95,er=.8,a=(.36,.10),b=(-.34,.12),ka=.38,kb=.30,z=-.13)
SIDE=B(t=(.10,.42,.35),h=(-.05,-.30,-.25),l=(.4,1.10,0),r=(1.0,.60,0),el=.5,er=.7,a=(.25,.55),b=(.35,-.15),ka=.25,kb=1.0,z=-.42)
LEANB=B(t=(-.85,0,.15),h=(-.25,0,0),l=(-.45,.95,0),r=(-.35,.85,0),el=.4,er=.5,a=(.85,.12),b=(.55,.14),ka=1.35,kb=1.25,z=-.62)
CROSS=B(t=(.10,0,0),h=(.20,0,0),l=(1.52,-.62,0),r=(1.52,-.62,0),el=1.15,er=1.15,a=(.45,.12),b=(-.55,.14),ka=.5,kb=.3,z=-.28)
SKID=B(t=(.55,0,.25),h=(-.40,0,-.2),l=(.9,.75,0),r=(.55,.35,0),el=.3,er=.1,a=(1.20,.25),b=(-.35,.25),ka=1.5,kb=1.1,z=-.80)
HANDL=B(t=(.10,0,-.05),h=(.36,0,-.16),l=(.25,.18,0),r=(1.02,-.05,.20),el=.45,er=1.05,a=(1.50,.05),b=(-.05,.05),ka=1.55,kb=1.60,z=-1.02)
HANDS=B(t=(.04,0,-.05),h=(.26,0,-.14),l=(.20,.16,0),r=(1.05,-.05,.20),el=.4,er=.95,a=(.08,.08),b=(-.08,.10),ka=.06,kb=.05)
GIVE=B(t=(.12,0,.42),h=(-.06,0,-.36),l=(-.15,.38,0),r=(1.58,.02,0),el=.55,er=.04,a=(.62,.10),b=(-.62,.12),ka=.55,kb=.12,z=-.30)
WAITB=B(t=(.05,0,-.35),h=(-.03,0,.30),l=(.55,.25,0),r=(.95,.18,0),el=.8,er=1.05,a=(.42,.10),b=(-.40,.12),ka=.42,kb=.25,z=-.20)
AH=(0.,40.); RH=(0.,25.)   # where they stand in the hall
def he(t,v='stand',yaw=pi,**f): me(t,v,AH[0],AH[1],0,yaw,.8,**{**dict(wind=.10),**f})
def orbs(t): MR2.rise(t,(0,20,0),20,20,.05,.07,1.)
GOLD10=lambda t:max(.85*bump(t,SW2-.10,BL2,CB,CB+.6),.85*bump(t,H4-.15,H4,H4+.4,H4+.9),.7*bump(t,WVH-.1,WVH,LDK,LDK+.8),.9*bump(t,AVI-.2,AVI,QU,QU+.8),.45*ss(t,Q2,Q3),ss(t,SPE+.20,SPE+.65)*(1-.25*ss(t,ST_,K4)))   # how much of the first angel is looking out
# ================================================================ 1. before the king
O1=ap('@open',.60)
@sh(0)
def open1(t,u):   # down out of the dark, past the chains and the writing, to somebody very small
    e=soft(u); hall_10(t,lit=1.1,lr=40+80*e,near=20.,run=.7,win=1.2); he(t,'stand',wide=.2); king(t,SITK0,glow=1.2); shoot(crv(((-7.,-50,56),(-4.5,-34,40),(-1.5,-14,22),(.6,2,11.5)),e),crv(((0,0,18),(0,24,10),(0,44,8.5),(0,54,9.)),e),lerp(20,23,e),hand=.5); lights((0,40,4),1.6,1,**IS); d2('rays',(0,78,40),k=.7,col=(1,.30,.12)); d2('glow',(0,78,38),r=26,k=.35,col=(1,.20,.07)); d2('embers',n=16,col=(1,.34,.10),k=.9); d2('vignette',k=.65); d2('fade',k=1-ss(t,0,.9))
@sh(O1)
def open2(t,u):   # neither of them says anything
    e=soft(u); hall_10(t,lit=1.2,lr=120,near=52.,run=.6,win=1.4); he(t,'stand'); king(t,SITK0,glow=1.4,angry=.35); shoot(sway((4.6,31.5,1.3),(3.5,33.2,1.7),e),sway((-.6,52,8.2),(-.4,54,9.2),e),23,hand=.5); lights((0,40,4.2),.55,1,**IS); rim((0,TY+10,30),(0,TY-2,14),9000,(1,.22,.08)); d2('embers',n=16,col=(1,.34,.10),k=.9); d2('glow',(0,78,38),r=22,k=.35,col=(1,.20,.07)); d2('vignette',k=.6)
@sh(S_('v1')-.12)
def v1(t,u): hall_10(t,lit=.9,lr=90,near=60.,win=1.2); king(t,SITK1,glow=1.7); say(VK,t,'v1',angry=.25,sad=.25,lit=1); cu(VK,u,.30,.16,5.2,40,-.55,4.5); lights(head(VK),2.0,1,**IS); d2('embers',n=12,col=(1,.34,.10),k=.8)
@sh(S_('k1')-.14)
def k1(t,u): hall_10(t,lit=.9,lr=90,near=30.); he(t,'stand'); say(KA,t,'k1',angry=.45,sad=.25,wide=.2); goldeyes(.5); cu(KA,u,-.32,-.20,4.8,42,-.10,4.5); lights(head(KA),.62,-1,k=(1,.86,.78),r=(1,.30,.12),re=1.7); d2('embers',n=12,col=(1,.34,.10),k=.8)
RI=S_('@rise')
def kingrise(t,**f): q=t-RI; e=ss(q,0,2.3); v=track(q,[(0,SITK1),(.7,B(t=(.45,0,0),h=(-.10,0,0),l=(.45,.45,0),r=(.45,.45,0),el=.8,er=.8,a=(1.25,.2),b=(1.25,.2),ka=1.45,kb=1.45)),(2.1,KSTAND),(9,KSTAND)]); p=V(VS).lerp(V((0,TY-5.4,9.35)),ss(q,.45,2.2)); vk(t,v,p.x,p.y,p.z,am=.7,glow=1.7+.5*e,wind=.6*e,crown=1.+.4*e,**f); return e
@sh(RI)
def rise(t,u):   # he takes his time
    q=t-RI; e_=ss(q,0,2.3); hall_10(t,'eye10','rage9',.7*e_,lit=1.3,lr=90,near=50.,fire=1.+.7*e_,win=1.2+1.3*e_,shk=.35*bump(q,.6,1.2,2.,2.6)); e=kingrise(t,angry=.45,blink=0); he(t,'stand'); shoot(sway((2.6,33.8,1.5),(1.9,32.4,1.1),u),V((-.2,TY-6,TZ+2.5)).lerp(V((0,TY-5,TZ+7.0)),e),22,hand=.6+.8*e); p=VK.location; lights((p.x,p.y,p.z+9),2.0,1,(1,.50,.40),(1,.18,.07),1.6); rim((0,TY+11,TZ+24),(p.x,p.y,p.z+8),15000,(1,.20,.08)); tendrils(t,(0,TY+7,TZ-3),9.5,18*e,e,12,1.1,.26); floorbolts(t,(0,44),12,5,e,(1,.18,.07)); d2('embers',n=22,col=(1,.30,.08),k=1.1); d2('vignette',k=.5)
@sh(S_('v2')-.10)
def v2(t,u): hall_10(t,'rage9','eye10',.4,lit=1.3,lr=90,near=60.,win=1.8); kingrise(t); say(VK,t,'v2',angry=.4,smile=.45,lit=1); cu(VK,u,-.28,-.14,5.0,38,-1.0,4.35); lights(head(VK),2.1,-1,**IS); d2('embers',n=16,col=(1,.32,.09),k=1.); d2('glow',(0,78,38),r=22,k=.3,col=(1,.20,.07))
DO=S_('@door'); D2T=ap('@door',.55); SP=S_('@steps'); NT=S_('@enter'); DOPEN=lambda t:ss(t,DO+.30,D2T+1.25)
@sh(DO)
def door1(t,u):   # behind him, a wall lets go of itself
    q=t-DO; hall_10(t,'eye10','bers10',.3*u,lit=1.2,lr=130,near=-30.,door=DOPEN(t),back=1.6,shk=.5); he(t,'stand'); e=soft(u); shoot(sway((-2.6,-8,1.6),(-1.6,-16,2.0),e),(0,DY,19),lerp(20,18.5,e),hand=1.1+.8*bump(q,.3,.5,1.4,2.)); lights((0,DY+6,20),7.,1,**IS); BEATS_door=0; PU.set([(-12+24*((i*.37)%1),DY+2+2*sin(i),38*(1-((i*.29+q*.35)%1))) for i in range(28)],[1.2+1.3*((i*.31)%1) for i in range(28)],[.35+.6*((i*.29+q*.35)%1) for i in range(28)]); S1.burst(t,DO+.45,(0,DY+2,40),7,14,.4,60); d2('rays',(0,DY-6,16),k=1.4*DOPEN(t)+.2,col=(1,.30,.10)); d2('glow',(0,DY-6,16),r=24*DOPEN(t)+4,k=.7,col=(1,.22,.06)); d2('embers',n=20,col=(1,.34,.10),k=1.); q<.5 and d2('vignette',k=.6)
BEATS.append((DO+.40,.07)); MA_('door',DO+.40)
@sh(D2T)
def door2(t,u):   # the light of it finds his face, and he turns
    q=t-D2T; k=ss(q,.10,.85); hall_10(t,'eye10','bers10',.35,lit=1.2,lr=130,near=30.,door=DOPEN(t)); he(t,track(q,[(0,'stand'),(.45,B(t=(-.02,0,.25),h=(.02,0,.65),l=(.12,.18,0),r=(.10,.14,0),el=.35,er=.3,a=(.05,.07),b=(-.06,.08))),(1.2,'stand')]),yaw=pi+1.9*ss(q,.35,1.2),wide=.6*k,angry=.2*k); goldeyes(.6); cu(KA,u,.42-.0*k,.20,5.0,38,-.10,4.4); lights(head(KA),.35,1,k=(1,.60,.42),r=(1,.22,.08),re=1.5+2.*k); d2('rays',(0,DY,16),k=.5*k,col=(1,.34,.12)); d2('embers',n=18,col=(1,.34,.10),k=1.); dust9_(t) if 0 else None
# ================================================================ 2. somebody who has never surrendered
NS=4; FT=[SP+.42+.76*i for i in range(NS)]; [(MA_('step%d'%i,x),BEATS.append((x,.055))) for i,x in enumerate(FT)]
def march(t,ts,te,p,q,drag=1.,**k):   # heavy: the hip first, then the boot, then the sword that follows like a chained thing
    ph_,n=go(RZT,t,ts,te,p,q); s=sin(ph_); P(RZT,'torso',.16+.05*abs(s),.05*s,.14*s-.10); P(RZT,'head',-.10,-.04*s,-.10*s+.08); P(RZT,'armU.R',-.42+.10*s,.52,0); P(RZT,'armL.R',.12); P(RZT,'armU.L',-.38*s+.10,.42,0); P(RZT,'armL.L',.45); return rz(t,None,0,0,**{**dict(wind=.5,sw=dict(dl=(-.10,.93,-.36),roll=1.57,g=1.1)),**k}),ph_,n
def dragsparks(t,tip,k=1.):   # iron on stone
    p=(tip[0],tip[1],.12); u=MCR.u; q=(u[:,0]+t*2.6)%1; a=u[:,1]*2.4-1.2; MCR.set(np.stack([p[0]+np.sin(a)*q*5*(u[:,2]+.2),p[1]-np.cos(a)*q*7*(u[:,2]+.2),.1+q*(4.4*u[:,3])-5*q*q*u[:,3]*.8],1),.085*k*(1-q)*(.3+u[:,4])); d2('flare',p,r=1.7*k*(.7+.3*sin(t*41)),k=.9*k,col=(1,.50,.14)); d2('sparks',p,q=(t*2.7)%1*.8,r=3.4*k,col=(1,.56,.18),n=16,seed=int(t*2.7)); d2('glow',p,r=3.2*k,k=.5*k,col=(1,.24,.06))
def stepcrack(i,t,t0,p,r=5.,k=1.):   # every step leaves its mark in the floor
    q=t-t0
    if 0<=q<1.6: d2('crackring',(p[0],p[1],.08),r=r*ez(0,.10,q),k=k*(1-ss(q,.5,1.6)),col=(1,.22,.06),seed=i) if 0 else None; shock(RR[i%3],t,t0,(p[0],p[1],.12),r*1.25,.5); floorbolts(t,p,r,5,k*(1-ss(q,.1,.8)),(1,.20,.07),i); d2('glow',(p[0],p[1],.3),r=r*1.1,k=.6*k*math.exp(-q*4),col=(1,.20,.05))
SY=lambda t:lerp(-84,-70,min(1,max(0,(t-(SP-.34))/(NS*.76))))
def smokedoor(t,k=1.,y=DY-2): PW.set([((4.5+9.5*((i*.618)%1))*(1 if i%2 else -1)+1.0*sin(t*.5+i),y+4*sin(i*1.7)+1.5*sin(t*.4+i),.3+3.6*((i*.37+t*.05)%1)) for i in range(30)],[(.9+1.2*((i*.31)%1))*k for i in range(30)],[.38+.5*((i*.7+t*.07)%1) for i in range(30)])
@sh(SP)
def steps1(t,u):   # first the sound of him
    q=t-SP; e=soft(u); hall_10(t,'eye10','bers10',.5,lit=1.3,lr=150,near=-50.,door=DOPEN(t),back=2.0,shk=.25*sum(math.exp(-(t-x)*7) for x in FT if t>=x)); march(t,SP-.34,SP-.34+NS*.76,(0,-86),(0,-72),marks=.6,glow=.35); smokedoor(t,1.); shoot(sway((1.6,DY+25,1.0),(1.0,DY+22,1.2),e),sway((0,DY-6,9.0),(0,DY-3,8.4),e),21,hand=.8); lights((0,DY,8),.2,1,(1,.4,.3),(1,.18,.06),14.); d2('rays',(0,DY-14,13),k=1.5,col=(1,.26,.08)); d2('glow',(0,DY-20,13),r=26,k=.75,col=(1,.20,.05)); eyes(RZT,(1,.34,.06),1.8*ss(q,.8,1.6)); d2('embers',n=22,col=(1,.32,.09),k=1.); d2('vignette',k=.7)
SP2=FT[2]-.42
@sh(SP2)
def steps2(t,u):   # then his boot, and the floor gives
    hall_10(t,'eye10','bers10',.6,lit=1.5,lr=150,near=-50.,door=1.,back=2.,shk=0.); (g,tip),ph_,n=march(t,SP-.34,SP-.34+NS*.76,(0,-78),(0,-66),marks=1.2,glow=.8); y=RZT.location.y; f=foot(RZT,'R' if 0 else 'L'); smokedoor(t,.9,DY-5); fy=[lerp(-78,-66,(i+1)/NS) for i in range(NS)]; [stepcrack(i,t,FT[i],((-.75 if i%2 else .75),fy[i]-1.0,0),6.,1.2) for i in(2,3)]; [S1.burst(t,FT[i],((-.75 if i%2 else .75),fy[i]-1,.1),6,15,.17,50) for i in(2,3) if FT[i]<=t<FT[i]+.7]; dragsparks(t,tip,1.1); shoot(sway((8.6,y-8.4,.85),(7.6,y-7.6,.95),u),(.9,y-1.2,2.0),23,hand=1.); lights((0,y,3),1.6,-1,k=(1,.80,.68),r=(1,.24,.09),re=2.2); d2('embers',n=16,col=(1,.36,.10),k=1.)
E1T=NT; E2T=ap('@enter',.36); E3T=ap('@enter',.52); E4T=ap('@enter',.87)
FE=[NT+.40+.72*i for i in range(7)]; [(MA_('stepb%d'%i,x),BEATS.append((x,.045))) for i,x in enumerate(FE) if x<E4T-.1 and not E2T-.1<x<E3T]
@sh(E1T)
def enter1(t,u):   # low, as everybody has always had to look at him
    q=t-NT; k=ss(q,.15,1.3); hall_10(t,'bers10','eye10',.2,lit=1.5,lr=150,near=-44.,fire=1.4,door=1.,back=2.2); (g,tip),ph_,n=march(t,NT-.32,NT-.32+5*.72,(0,-66),(0,-49),marks=1.+1.5*k,glow=1.,angry=1.); y=RZT.location.y; rzaura(t,.95*k,1.,3); smokedoor(t,.8,y-8); dragsparks(t,tip); [stepcrack(i,t,FE[i],((.75 if i%2 else -.75),lerp(-66,-49,(i+1)/5)-1,0),5.,1.) for i in range(3)]; e=soft(u); shoot((1.6-1.2*e,-40.6+.6*e,.75),(0,y,6.4),20.5,hand=.9); lights((0,y,8),1.7,1,k=(1,.74,.60),r=(1,.20,.07),re=2.4); d2('rays',(0,DY,15),k=1.1,col=(1,.26,.08)); d2('embers',n=24,col=(1,.32,.09),k=1.2); hit(t,NT+.62,(0,y,4),RD,5,.6,RC)
MA_('ignite',NT+.55)
@sh(E2T)
def enter2(t,u):   # two coals in the smoke
    q=t-E2T; hall_10(t,'bers10',lit=1.,lr=150,near=-20.); rz(t,B(t=(.10,0,.05),h=(.12-.12*soft(u),0,0),l=(.2,.45,0),r=(.2,.45,0)),0,-20,0,pi,marks=2.,angry=1.,blink=1-ss(q,.10,.22),sw=dict(dl=DLR)); c=head(RZT); e=soft(u); shoot(c+V((.9-.6*e,4.3-.5*e,-.15)),c+V((0,0,.05)),46,hand=.4); lights(c,.55,1,k=(1,.55,.42),r=(1,.20,.07),re=2.4); eyes(RZT,(1,.36,.07),.75*ss(q,.2,.35)); PW.set([((2.6+1.6*((i*.618)%1))*(1 if i%2 else -1)+.3*sin(t+i),-19.6-1.2*((i*.4)%1),c.z-2.2+3.6*((i*.37+t*.10)%1)) for i in range(26)],[.30+.35*((i*.31)%1) for i in range(26)],[.55+.4*((i*.7+t*.13)%1) for i in range(26)]); d2('embers',n=18,col=(1,.34,.10),k=1.); d2('warp',tuple(c),kind='heat',r=5,k=.7); d2('vignette',k=.7)
@sh(E3T)
def enter3(t,u):   # all the way round him, and he does not stop
    hall_10(t,'eye10','bers10',.4,lit=1.5,lr=150,near=6.,fire=1.3,door=1.); (g,tip),ph_,n=march(t,E3T-.3,E3T-.3+4*.72,(0,-2),(0,11.5),marks=2.4); p=RZT.location; rzaura(t,.72,.95,3,.7); dragsparks(t,tip,.9); [stepcrack(i,t,E3T-.3+.72*(i+1),((.75 if i%2 else -.75),lerp(-2,11.5,(i+1)/4)-1,0),5.,.9) for i in range(4)]; e=u*u*(3-2*u)*.3+u*.7; a=pi+.95-2.5*e; shoot((p.x+sin(a)*13.2,p.y-cos(a)*13.2,2.1+2.2*e),(p.x,p.y,5.8),23,hand=.7); lights((p.x,p.y,7),1.7,1,k=(1,.76,.62),r=(1,.22,.08),re=2.); d2('embers',n=20,col=(1,.32,.09),k=1.1)
@sh(E4T)
def enter4(t,u):   # and then he sees him
    q=t-E4T; hall_10(t,'bers10','eye10',.4,lit=1.4,lr=150,near=24.); k=ez(0,.12,q); rz(t,track(q,[(0,B(t=(.05,0,-.2),h=(.3,0,.6),l=(.2,.45,0),r=(.2,.45,0))),(.12,RID,'o'),(9,RID)]),*RH,0,pi,marks=2.6,angry=1.,wide=.5,blink=0,sw=dict(dl=DLR)); c=head(RZT); d=lerp(9.5,4.9,k); shoot(c+V((.9,d,-.35)),c+V((0,0,.12)),lerp(30,34,k),hand=.8); lights(c,1.25,1,**IS); eyes(RZT,(1,.38,.08),1.2*bump(q,.05,.10,.2,.55)+.35); 0<=q-.10<.3 and d2('lines',tuple(c),k=.8*(1-(q-.1)/.3),col=(1,.40,.16)); d2('embers',n=18,col=(1,.34,.10),k=1.); d2('warp',tuple(c),kind='heat',r=6,k=.7)
MA_('glare',E4T+.08); BEATS.append((E4T+.10,.05))
def facing(t,va='stand',vr=RID,mk=2.6,au=.45,swd=None,fa={},fr={},**h):   # the two of them, eleven paces apart
    hall_10(t,**{**dict(a='eye10',lit=1.2,lr=150,near=34.),**h}); rz(t,vr,*RH,0,pi,marks=mk,sw=swd or dict(dl=DLR),**fr); he(t,va,yaw=0.,**fa); goldeyes(.55); au>0 and rzaura(t,au,.85,2,.55)
@sh(S_('r1')-.10)
def r1(t,u): facing(t,au=.4,fr=dict(sayl='r1',smile=.25)); cu(RZT,u,.34,.20,5.4,40,-.55,4.75); lights(head(RZT),1.35,1,**IS); d2('embers',n=16,col=(1,.34,.10),k=1.)
R1B=E_('r1')+.12 if 'E_' in globals() else stage.EN('r1')+.12
@sh(R1B)
def silent(t,u):   # he does not answer
    facing(t,B(t=(-.02,0,.04),h=(-.10,0,-.03),l=(.10,.16,0),r=(.10,.16,0),el=.35,er=.35,a=(.04,.08),b=(-.05,.08)),au=.3,fa=dict(angry=.35,wide=.1)); cu(KA,u,-.26,-.16,4.6,42,-.15,4.45); lights(head(KA),.62,1,k=(1,.86,.78),r=(1,.30,.12),re=1.8); d2('embers',n=14,col=(1,.34,.10),k=.9)
@sh(S_('r2')-.10)
def r2(t,u):   # over his shoulder: how much of him there is
    q=t-S_('r2'); facing(t,vr=track(q,[(0,RID),(1.1,RLN),(9,RLN)]),au=.55,fr=dict(sayl='r2',smile=.2),swd=dict(dl=(.1,-.30,-.95))); e=soft(u); shoot(sway((2.7,45.6,4.5),(2.2,44.9,4.7),e),(-.35,RH[1],7.0),25,hand=.5); lights(head(RZT),1.6,-1,**IS); d2('embers',n=18,col=(1,.34,.10),k=1.)
# ---------------------------------------------------------------- the story they tell about him
LG=S_('@legend'); LG2=ap('@legend',.52); r3=S_('r3')
def _horde():   # everybody who ever came for him, seen from behind
    M=C.Mesh(); r_=random.Random(17); ms=(mat('hd_steel',(.060,.046,.050),.38,metal=.85),mat('hd_cloth',(.030,.020,.024),.9),mat('hd_eye',(1,.10,.02),.5,emit=1.6),mat('hd_fire',(1,.30,.05),.5,emit=4.))
    for i in range(150): x,y=r_.uniform(-22,22),r_.uniform(0,34); world9.folk9(M,(x,y,float(bh(x,y))-.1),pi+r_.uniform(-.25,.25),r_,(*ms[:3],ms[1]),r_.uniform(.85,1.2))
    return put_(M)
import world9
def put_(M): o=static(M,'Horde'); o.location=(0,0,0); o.visible_shadow=True; o.hide_render=True; FX.append(o); return o
HRD=_horde(); _M=C.Mesh(); _r=random.Random(4); _st=bpy.data.materials['hd_steel']
for _i in range(46): _a=_r.uniform(0,6.28); _q=_r.uniform(1.5,9.5); _z=2.6*(1-_q/10); _h=_r.uniform(2.2,4.6); _d=V((_r.uniform(-.5,.5),_r.uniform(-.5,.5),1)).normalized(); _p=V((cos(_a)*_q,-24+sin(_a)*_q,_z)); _M.tube([_p-_d*.6,_p+_d*_h],.075 if _i%3 else .11,_st,'x',n=5); add(_M,horn([_p+_d*_h,_p+_d*(_h+.7),_p+_d*(_h+1.5)],.24,0,4,5,.9),_st,'x') if _i%3 else bx(_M,_p+_d*(_h*.75),(1.1,.14,.16),_st,None,.03)
for _i in range(26): _a=_r.uniform(0,6.28); _q=9.5*_r.random()**.5; world9.rock(_M,(cos(_a)*_q,-24+sin(_a)*_q,2.2*(1-_q/10)-.8),_r.uniform(1.6,2.7),_r,bpy.data.materials['b10_stone'],.7)
MND=static(_M,'Mound'); MND.hide_render=True; FX.append(MND)
@sh(LG)
def legend1(t,u):   # one man on a hill of broken swords, and nobody who dares to be first
    e=soft(u); battle_(t,'abyss10',amb=.35,glyph=.5,moon=1.); HRD.hide_render=False; MND.hide_render=False; HRD.location=(0,0,.10*abs(sin(t*3.1))); rz(t,B(t=(-.05,0,.08),h=(.16,0,-.05),l=(.2,.5,0),r=(1.05,.30,0),el=.4,er=.35,a=(.18,.16),b=(-.16,.16)),0,-24,2.7,pi,marks=3.,wind=1.4,glow=1.1); stuck((-3.4,-22.6,2.0),.3,0.,1.10); rzaura(t,.55,1.1,2,.5); shoot(sway((3.2,22,8.4),(1.0,13.5,7.8),e),sway((0,-24,12.),(0,-24,10.5),e),lerp(25,29,e),hand=.5); lights((0,-24,9),.6,1,k=(1,.60,.48),r=(1,.20,.07),re=5.); d2('rays',(0,-560,225),k=.8,col=(1,.24,.08)); ash(t,(0,-6,0),22); d2('grade',mode='law',k=.35); d2('embers',n=22,col=(1,.32,.09),k=1.1); d2('vignette',k=.7); t-LG<.12 and d2('flash',k=.5*(1-(t-LG)/.12),col=(1,.30,.10))
@sh(LG2)
def legend2(t,u):   # the slab comes up off the floor, and burns
    q=t-LG2; k=ss(q,.2,2.0); g=lambda x:rk(x,[(LG2+.15,RLN,DLR,0,'s'),(LG2+1.0,B(t=(.05,0,-.3),h=(-.05,0,.2),l=(.3,.5,0),r=(1.5,.55,0),el=.6,er=.35,a=(.2,.14),b=(-.2,.14)),(.05,-.6,-.8),.8,'s'),(LG2+2.3,RUP,DUP,1.57,'o'),(9e9,RUP,DUP,1.57,'s')]); v,s_=g(t); hall_10(t,'eye10','bers10',.7*k,lit=1.3+.5*k,lr=150,near=24.,fire=1.+.6*k,shk=.25*k); rz(t,v,*RH,0,pi,marks=2.6+1.2*k,sayl=None,wind=.3+.6*k,sw=dict(**s_,g=1.+.7*k,fl=1.3*k)); he(t,READY,yaw=0.,angry=.4); rzaura(t,.5+.5*k,1.,int(2+4*k)); e=soft(u); a=pi+.62-.5*e; shoot((RH[0]+sin(a)*15.5,RH[1]-cos(a)*15.5,1.7+.6*e),(0,RH[1],7.4+2.6*k),21.5,hand=.6+.6*k); lights((0,RH[1],8),1.8,1,**IS); streams(t,RZT,.9*k,4); floorbolts(t,RH,9,5,k,(1,.18,.06)); d2('embers',n=24,col=(1,.32,.09),k=1.2)
MA_('swordup',LG2+.4)
@sh(r3-.10)
def r3s(t,u): hall_10(t,'bers10','eye10',.2,lit=1.8,lr=150,near=24.,fire=1.6,shk=.3); rz(t,RUP,*RH,0,pi,marks=4.,sayl='r3',amp=1.25,wide=.4,wind=1.,sw=dict(dl=DUP,roll=1.57,g=1.8,fl=1.4)); rzaura(t,.95,1.,5); cu(RZT,u,-.30,-.18,6.2,34,-1.35,5.1); lights(head(RZT),1.6,-1,**IS); d2('embers',n=26,col=(1,.32,.09),k=1.3)
# ================================================================ out of the hall, onto the plain
SF=S_('@shift'); SFH=SF+.42; SF2=ap('@shift',.47); BAE=(0.,-6.); BRZ=(0.,14.)
def shiftrz(t): v,s_=rk(t,[(SF,RUP,DUP,1.57,'s'),(SF+.18,RUP2,(0,-.55,-.8),1.57,'s'),(SFH,RSL,(0,-.12,-1),1.57,'i'),(9e9,RSL,(0,-.12,-1),1.57,'s')]); return rz(t,v,*RH,0,pi,marks=4.5,wind=1.2,angry=1.,open=.6,sw=dict(**s_,g=2.,fl=1.4))
@sh(SF)
def shift1(t,u):   # he does not walk him to the battlefield. he brings it
    q=t-SFH; cut(0,t,shiftrz,SF+.16,SFH,.16); hall_10(t,'bers10',lit=2.2,lr=6+90*ei(SFH,SFH+.8,t,.6) if q>0 else 6,near=24.,fire=1.5+2.*(q>0),shk=1.4*(q>0)); shiftrz(t); he(t,track(q,[(0,READY),(.10,CROSS,'x'),(9,CROSS)]),yaw=0.,wide=.7,wind=1.8*(q>0)+.1); c=(0,33.2,.2); e=soft(u); shoot((9.6-1.*e,43.5,2.4+3.*e),(-.4,31.5,5.6),20,hand=1.+3*(0<q<.4)); lights((0,33,6),1.7,1,**IS)
    if q>0: rbang(PR,SRD,RR[0],t,SFH,c,8.,False); firewall(t,SFH,(0,33,0),3+24*ez(0,.85,q),1.3*ss(q,0,.12),9.5); shock(RR[1],t,SFH+.05,c,36,.8); shock(RR[2],t,SFH+.14,c,46,.9); SINF[0].set(t,(0,33,.2),16*ez(0,.4,q),t*.6,1.2,.9,flat=True); d2('flash',k=ss(q,.62,.93)*.96,col=(1,.42,.16)); d2('warp',(0,33,4),kind='heat',r=16,k=1.2)
HT['shift']=(SFH,'crimson',4); BEATS.append((SFH,.20)); MA_('shift',SFH)
def ground0(t,**k): return battle_(t,**{**dict(a='war10',lit=1.3*math.exp(-max(0,t-SF2)*.35),lr=60),**k})
@sh(SF2)
def shift2(t,u):   # the same ring, another sky
    q=t-SF2; e=ez(0,1.,u,2.2); ground0(t,b='bers10',k=.5*(1-u)); firewall(t,SF2,(0,4,0),10+34*ez(0,1.1,q),1.2*(1-ss(q,.7,1.5)),7.); rz(t,track(q,[(0,RSL),(.9,RID),(9,RID)]),*BRZ,0,0,marks=3.,wind=1.2,sw=dict(dl=DLR)); me(t,track(q,[(0,CROSS),(.7,READY),(9,READY)]),*BAE,0,pi,wind=1.); shoot(V((3.5,-24,3.2)).lerp(V((9.,-46,25)),e),V((0,6,4)).lerp(V((-1,42,14)),e),lerp(23,20,e),hand=.8); lights((0,2,5),2.6,1,**IS); shock(RR[0],t,SF2,(0,4,.4),70,1.4); shock(RR[1],t,SF2+.12,(0,4,.4),90,1.6); d2('flash',k=.95*(1-ss(q,0,.30)),col=(1,.42,.16)); d2('embers',n=22,col=(1,.32,.09),k=1.1); erupt(t,1,SF2+.55); ash(t,(0,-14,6),24)
BEATS.append((SF2+.55,.05)); MA_('erupt1',SF2+.55); MA_('arrive',SF2)
# ================================================================ 3. the first clash: he decides, the other one survives
F1=S_('@first'); LAU=F1+.62; WP=ap('@first',.165); SW1=ap('@first',.265); CR1=SW1+.16; IM1=ap('@first',.50); A3=ap('@first',.42); BB2=ap('@first',.58); SW2=ap('@first',.645); BL2=SW2+.17; C2=ap('@first',.76); r4=S_('r4'); IMP=(1.0,-31.,0.)
RP=[(F1,BRZ,'s'),(LAU,BRZ,'s'),(LAU+.55,(0,3.2),'o'),(SW2-.30,(.2,2.4),'s'),(SW2+.05,(2.2,-.2),'i'),(9e9,(2.2,-.2),'s')]; AP_=[(F1,BAE,'s'),(SW1+.02,BAE,'s'),(SW1+.30,(5.6,-7.4),'x'),(BL2,(5.6,-7.6),'s'),(BL2+.35,(6.0,-9.6),'o'),(C2,(6.05,-9.9),'l'),(r4+3,(6.3,-10.8),'l'),(9e9,(6.3,-10.8),'s')]
def rf(t):   # the general through the whole first exchange
    v,s_=rk(t,[(F1,RID,DLR,0,'s'),(LAU-.10,RCRO,(.1,.5,-.85),1.2,'s'),(LAU+.14,RRUN,(-.1,.85,-.5),1.2,'o'),(SW1-.12,W1,DH,0.,'s'),(SW1+.24,E1,DH,0.,'s'),(SW1+.75,W3,DH,0,'o'),(SW2-.16,W2,DB,1.57,'s'),(BL2,E2,(0,-.30,-.95),1.57,'i'),(BL2+.35,PRS,(0,-.42,-.90),1.57,'o'),(9e9,PRS,(0,-.42,-.90),1.57,'s')]); p=fst(0,RP,t); a=fst(0,AP_,t); y=yw(p,a) if t>SW2-.4 else 0.; return rz(t,v,p.x,p.y,0,y*ss(t,SW2-.4,SW2-.1) if t>SW2-.4 else 0,am=.8,marks=3.2,wind=.4+1.4*bump(t,LAU-.05,LAU+.1,LAU+.6,LAU+1.2),angry=1.,open=.5*bump(t,SW1-.1,SW1,SW1+.3,SW1+.5)+.7*bump(t,SW2-.1,SW2,SW2+.3,SW2+.6),sw=dict(**s_,g=1.4,fl=.9))
def af(r,t):   # and the boy
    p=fst(0,AP_,t); q=fst(0,RP,t); v=track(t,[(F1,READY),(SW1-.02,WARY),(SW1+.16,SIDE,'x'),(SW1+.62,SIDE),(SW1+.95,READY),(SW2-.05,READY),(BL2-.03,SHIELD,'x'),(9e9,SHIELD)]); y=yw(p,q); pose(r,alive(v,t,r)); put(r,p.x,p.y,.55*bump(t,SW1+.02,SW1+.12,SW1+.18,SW1+.34),yaw=y); return y
def fa(t,wind=.3,**f): y=af(KA,t); [(P(KA,'tail.'+S,.30*wind+.22*wind*sin(t*7+s),.12*wind*sin(t*5+s)),P(KA,'tip.'+S,.40*wind+.30*wind*sin(t*8.3+s))) for S,s in(('L',1),('R',-1))]; face(KA,t,**f); goldeyes(.8); return y
@sh(F1)
def launch(t,u):   # he bends the whole plain under his foot, and it throws him
    q=t-LAU; ground0(t); rf(t); fa(t,wide=.3,angry=.3); p=RZT.location; rzaura(t,.8,1.,3,.6); k=ei(LAU-.05,WP,t,1.6); shoot(V((-5.0,-10.6,2.3)).lerp(V((-3.9,-8.8,2.6)),k),V((0,p.y,5.4)),lerp(27,19,k),hand=.6+2.*k); lights((p.x,p.y,7),1.8,1,**IS)
    if q>0: hit(t,LAU,(0,14,1),RD,5,.8,RC); P2.blast(t,LAU,(0,15,0),11,1.1,.8,26); S1.burst(t,LAU,(0,14.5,.1),10,17,.30,70); shock(RR[0],t,LAU,(0,14,.3),24,.6); darktrail(t,[(p.x,p.y+x,p.z) for x in(0,3,7,11.5)],.55,ss(q,0,.1)); d2('lines',(p.x,p.y,5),k=1.1*ss(q,0,.12),col=(1,.36,.12)); d2('blur',(p.x,p.y,5),k=.8*k)
    else: floorbolts(t,(0,14),9,5,ss(t,F1+.1,LAU),(1,.20,.07)); d2('warp',(0,14,4),kind='pinch',r=9,k=.5*ss(t,F1+.2,LAU))
MA_('launch',LAU); BEATS.append((LAU,.10))
@sh(WP)
def whip1(t,u):   # his eyes have it before his feet do
    q=t-WP; ground0(t); rf(t); RZT.location.z=-90.; fa(t,wide=.9,sad=.1,blink=0); cu(KA,u,.20,.10,3.9,46,-.05,4.55); lights(head(KA),.7,1,k=(1,.80,.66),r=(1,.28,.10),re=2.2*(.5+u)); whip_(q,.16,900); d2('glow',tuple(head(KA)+V((0,3,0))),r=6*u,k=.4*u,col=(1,.16,.04))
SW1S=ap('@first',.225)
@sh(SW1S)
def swing1(t,u):   # the first stroke: a wall of it, from one side of the world to the other
    q=t-SW1; cut(0,t,rf,SW1-.10,SW1+.30,.20); ground0(t); rf(t); gho(t,lambda g,x:af(g,x),4,.035,.55*bump(q,.03,.08,.35,.6)); fa(t,.8,wide=.6,angry=.4); s=ei(0,1,u,1.); shoot(V((-11.5,-13.0,3.0)).lerp(V((-9.0,-14.8,2.0)),s),(1.4,-1.6,4.9),19.5,hand=.8+1.6*(0<q<.3)); lights((1,-1,6),1.9,1,**IS)
    if t>CR1: d=ez(0,1.,(t-CR1)/.85,1.); [cres(i,t,(0,-3.4-26*d-1.8*i,3.4+.9*i),(0,-1,0),(1,0,(.10,-.14,.22)[i]),(9.5,8.,6.5)[i],1-.25*i,.55,(.95,.8,.7)[i]) for i in range(3)]; p=(0,-3.4-26*d,3.6); d2('warp',p,kind='ring',r=9,k=.9); d2('trail',p,(0,-2,3.6),w=1.6,col=(1,.20,.06),k=.6); P2.blast(t,CR1,(0,-8,0),9,.9,.5,20); SRD.burst(t,CR1,(0,-5,3),14,9,.12,60,dirn=(0,-1.3,0)); 0<=q<.4 and d2('speed',k=.9*(1-q/.4),ang=0,col=(1,.42,.18))
MA_('swing1',SW1); MA_('arcfly',CR1); MA_('dodge1',SW1+.05)
@sh(A3)
def arc2(t,u):   # what missed him keeps going
    d=ez(0,1.,(t-CR1)/(IM1-CR1),1.) if t<IM1 else 1.; q=t-IM1; ground0(t,scar=(0,-6,0,-1,25*d,1.3,1.6)); rf(t); fa(t,wide=.7); e=soft(u); shoot((7.5-1.5*e,-43,3.2+1.6*e),(.4,lerp(-14,-22,e),4.6),20,hand=.9+4*(0<q<.4)); lights((2,-8,5),2.,1,**IS)
    if q<0: y=lerp(-3.4,IMP[1]+4,d); [cres(i,t,(0,y+1.6*i,3.6+.8*i),(0,-1,0),(1,0,(.10,-.14,.22)[i]),(9.5,8.,6.5)[i],1-.25*i,.55,(.95,.8,.7)[i]) for i in range(3)]; P2.blast(t,CR1+.1,(0,y+8,0),8,1.,.4,20); d2('lines',(0,y,4),k=.9,col=(1,.40,.14)); d2('blur',(0,y,4),k=.4)
    else: rbang(PR,SRD,RR[0],t,IM1,IMP,11.); shock(RR[1],t,IM1+.07,(IMP[0],IMP[1],.4),40,.9); RKM.burst(t,IM1,(IMP[0],IMP[1],.4),17,17,.85,110); S1.burst(t,IM1,(IMP[0],IMP[1],.3),13,15,.38,90); BR.set(t,IMP,(4.2*(1-ss(q,.1,.7)),4.2*(1-ss(q,.1,.7)),34),.9*(1-ss(q,.15,.7))); d2('rays',(IMP[0],IMP[1],3),k=1.2*(1-ss(q,.1,.7)),col=(1,.34,.10)); d2('warp',(IMP[0],IMP[1],3),kind='ring',r=26*ez(0,.6,q),k=1-ss(q,.2,.6))
HT['arc']=(IM1,'fire',4); BEATS.append((IM1,.22)); MA_('arcimp',IM1)
@sh(BB2)
def swing2(t,u):   # there is no pause between them
    q=t-BL2; cut(1,t,rf,SW2-.10,BL2+.02,.18); ground0(t,scar=(0,-6,0,-1,25,.7,1.6)); y=None; rf(t); y=fa(t,.7,wide=.4,angry=.8,open=.35*(q>0)); a=KA.location; c=V((a.x,a.y,3.4)); HX.set(t,c-V((sin(y)*-.0,0,0)),y,3.5,ss(t,SW2-.12,BL2-.04),1.,(0,.55),BL2) if 0 else HX.set(t,c,y,3.5,ss(t,SW2-.12,BL2-.04)*1.,(0,.55),BL2); e=soft(u); f=V((sin(y),-cos(y),0)); hp=c+f*3.5+V((0,0,1.6)); s=f.cross(V((0,0,1))); shoot(c+s*lerp(13.5,10.8,ez(0,.2,q))+f*1.2+V((0,0,-.6+.6*e)),c+f*2.6+V((0,0,2.0)),lerp(22,24,e),hand=.8+3.*(0<q<.35)); lights(tuple(c+f*2+V((0,0,2))),1.9,1,**OS_)
    if q>0: hit(t,BL2,tuple(hp),(1,.80,.40),8,1.4,(1,1,.95)); R2.set(q,hp,(max(.3,15*ez(0,.6,q)),)*3,.95*(1-ss(q,.2,.6)),((RZ(y)@RX(pi/2)).to_euler())); shock(R3,t,BL2+.04,(a.x,a.y,.3),26,.8); SG.burst(t,BL2,tuple(hp),13,14,.15,70); SRD.burst(t,BL2,tuple(hp),13,14,.14,60); P2.blast(t,BL2,(a.x,a.y,0),12,1.2,.6,24); S1.burst(t,BL2,(a.x,a.y,.1),9,15,.22,60); FL(BL2,(1,.95,.86),.8,.08)(t); arcs(t,tuple(hp-V((0,0,1))),1.,2.,(1,.70,.30),4,.05)
HT['block1']=(BL2,'clash',5); BEATS.append((BL2,.20)); MA_('swing2',SW2); MA_('block1',BL2)
def pressing(t): return min(1.,max(0,(t-C2)/(r4+2.8-C2)))
@sh(C2)
def press(t,u):   # the light holds. he does not
    k=pressing(t); ground0(t,scar=(0,-6,0,-1,25,.6,1.6),lit=.8,lr=26,cx=5,cy=-6); rf(t); y=fa(t,.8,angry=.9,wide=.2,sad=.2,open=.4+.1*sin(t*9)); a=KA.location; c=V((a.x+.05*sin(t*47)*k,a.y,3.4)); f=V((sin(y),-cos(y),0)); s=f.cross(V((0,0,1))); HX.set(t,c,y,3.5,1.,(0,.55),C2-.1+.55*int((t-C2+.1)/.55),.10*k); hp=c+f*3.5+V((0,0,1.6)); an=lerp(-.35,.95,soft(u)); d_=s*cos(an)-f*sin(an); shoot(c+d_*10.4+V((0,0,.2+1.2*u)),c+f*1.9+V((0,0,1.6)),24,hand=1.2+k); lights(tuple(c+f*2+V((0,0,1.6))),1.6,1,**OS_); arcs(t,tuple(hp-V((0,0,1.2))),1.2,2.6,(1,.66,.26),5,.05); rarcs(t,tuple(hp-V((0,0,1.2))),1.6,2.6,3); d2('flare',tuple(hp),r=3.2+.6*sin(t*33),k=.9,col=(1,.62,.24)); d2('glow',tuple(hp),r=6,k=.5,col=(1,.42,.14)); MCR.rise(t,tuple(hp-V((0,0,1))),2.,3.,.05,1.6,1.); d2('sparks',tuple(hp),q=(t*3.1)%1*.7,r=6,col=(1,.72,.34),n=16,seed=int(t*3.1)); d2('warp',tuple(hp),kind='heat',r=6,k=.9); floorbolts(t,(a.x,a.y),6,4,1,(1,.60,.22))
@sh(r4-.12)
def r4s(t,u):   # he has breath left to talk
    k=pressing(t); ground0(t,lit=.8,lr=26,cx=5,cy=-6); rf(t); say(RZT,t,'r4',angry=1.,smile=.35,lit=1,amp=1.2); y=fa(t,.8,angry=.9,sad=.3,open=.4); a=KA.location; c=V((a.x,a.y,3.4)); f=V((sin(y),-cos(y),0)); HX.set(t,c,y,3.5,1.,(0,.55),r4+.55*int(max(0,t-r4)/.55),.12+.10*k); h=head(RZT); hp=c+f*3.5+V((0,0,1.6)); s=f.cross(V((0,0,1))); e=soft(u); shoot(h-f*7.2+s*lerp(3.6,2.7,e)+V((0,0,-1.9)),h+V((0,0,-.35)),29,hand=1.); lights(tuple(h),1.5,1,k=(1,.86,.66),r=(1,.20,.07),re=2.); d2('flare',tuple(hp),r=2.6,k=.7,col=(1,.62,.24)); arcs(t,tuple(hp-V((0,0,1.2))),1.2,2.6,(1,.66,.26),4,.05); d2('embers',n=22,col=(1,.36,.10),k=1.2)
# ================================================================ five blows, five answers
CB=S_('@combo'); SLM=S_('@slam'); _c=lambda k:ap('@combo',k); H1,H2,H3,H4,H5=_c(.105),_c(.255),_c(.455),_c(.635),_c(.835)
RP2=[(CB,(2.2,-.2),'s'),(H1-.05,(3.2,-2.6),'i'),(H2-.05,(3.4,-5.2),'s'),(H3-.12,(2.0,-7.4),'s'),(H4-.05,(.6,-10.2),'s'),(H5-.05,(-.6,-13.0),'s'),(9e9,(-.6,-13.0),'s')]
AP2=[(CB,(6.3,-10.8),'s'),(H1+.04,(6.4,-13.4),'x'),(H2+.05,(3.0,-15.2),'x'),(H3+.02,(1.0,-17.2),'x'),(H4,(.0,-19.2),'x'),(H4+.30,(-.4,-21.4),'o'),(H5-.02,(-.8,-22.),'s'),(H5+.62,(-2.0,-28.6),'o'),(9e9,(-2.0,-28.6),'s')]
def rc(t):
    v,s_=rk(t,[(CB,PRS,(0,-.42,-.90),1.57,'s'),(H1-.16,W1,DH,0,'s'),(H1+.16,E1,DH,0,'s'),(H2-.14,W3,DH,.4,'s'),(H2+.16,E3,(0,-.2,-1),.4,'s'),(H3-.20,SPN,DH,0,'s'),(H3+.26,SPN,DH,0,'l'),(H4-.16,W2,DB,1.57,'s'),(H4,E2,(0,-.30,-.95),1.57,'i'),(H4+.22,E2,(0,-.30,-.95),1.57,'l'),(H5-.20,W1,DH,.15,'s'),(H5+.20,E1,DH,.15,'s'),(SLM+.02,RLN,DLR,1.57,'s'),(9e9,RLN,DLR,1.57,'s')]); p=fst(0,RP2,t); a=fst(0,AP2,t); y=yw(p,a); y+=2*pi*ss(t,H3-.20,H3+.26); return rz(t,v,p.x,p.y,.0,y,am=.7,marks=3.4,wind=.9,angry=1.,open=.6*bump((t-CB)%1.1,.2,.4,.6,.9),blink=0,sw=dict(**s_,g=1.5,fl=1.))
def ac(r,t):
    p=fst(0,AP2,t); q=fst(0,RP2,t); y=yw(p,q); v=track(t,[(CB,SHIELD),(H1-.02,LEANB,'x'),(H1+.20,LEANB),(H2-.10,READY),(H2+.02,SIDE,'x'),(H2+.25,SIDE),(H3-.12,READY),(H3,'duck','x'),(H3+.26,'duck'),(H4-.14,READY),(H4-.02,'blockup','x'),(H4+.25,'blockup'),(H5-.14,'crouch'),(H5+.04,'hang','o'),(H5+.52,'hang'),(H5+.66,'land','x'),(9e9,'land')]); z=5.2*sin(pi*min(1,max(0,(t-(H5-.06))/.70))); pose(r,alive(v,t,r))
    if t>H5-.06 and t<H5+.64: body(r,p.x,p.y,z,yaw=y,pitch=-2*pi*ss(t,H5-.04,H5+.60)*1.)
    else: put(r,p.x,p.y,z,yaw=y)
    return y
def fc(t,wind=.8,**f): y=ac(KA,t); [(P(KA,'tail.'+S,.30*wind+.22*wind*sin(t*7+s),.12*wind*sin(t*5+s)),P(KA,'tip.'+S,.40*wind+.30*wind*sin(t*8.3+s))) for S,s in(('L',1),('R',-1))]; face(KA,t,**f); goldeyes(.8); return y
def combo(t,al=1.,**k):
    for i,h in enumerate((H1,H2,H3,H4,H5)): w=.24 if i==2 else .16; h-w<t<h+w+.3 and cut(i%3,t,rc,h-w,h+(.28 if i==2 else .17 if i!=3 else .02),.18)
    battle_(t,'war10',lit=.9,lr=30,cx=1,cy=-10,**k); rc(t); gho(t,lambda g,x:ac(g,x),4,.032,al*.5); y=fc(t,wide=.45,angry=.6,sad=.15); rzaura(t,.55,.9,3,.4); return y
def nick(t,h,p,r=3.5): t>=h and (hit(t,h,p,RD,r,.8,RC),SRD.burst(t,h,p,9,14,.10,40),P2.blast(t,h,(p[0],p[1],0),7,.8,.5,18))
@sh(CB)
def combo1(t,u):   # side by side with them, running
    combo(t); p,a=RZT.location,KA.location; m=(V(p)+V(a))/2; e=soft(u); shoot((m.x-12.5+1.0*e,m.y-2.2,2.6+.8*sin(u*4)),(m.x+.4,m.y,4.7),20.5,hand=1.4); lights((m.x,m.y,6),2.,1,**IS); nick(t,H1,(a.x,a.y+2.5,4.2)); nick(t,H2,(a.x-2.2,a.y+2.2,3.2)); [0<=t-h<.25 and d2('speed',k=.8*(1-(t-h)/.25),ang=(.15,-.5)[i],col=(1,.42,.18)) for i,h in enumerate((H1,H2))]; scar=0; t>H2 and RKM.burst(t,H2+.03,(a.x-3,a.y,.3),10,17,.5,60)
C3=_c(.36)
@sh(C3)
def combo2(t,u):   # from above: a wheel of fire with a man in the middle of it
    combo(t,.6); p,a=RZT.location,KA.location; m=(V(p)*.6+V(a)*.4); shoot((m.x+3.5-3*u,m.y-7.0,25-3*u),(m.x,m.y+1.5,0),23,roll=.5*(u-.5),hand=1.2); lights((m.x,m.y,6),2.2,1,**IS); q=t-H3; nick(t,H3,(a.x,a.y+1,4.),4.); q>0 and (shock(RR[0],t,H3,(p.x,p.y,.4),30,.7),shock(RR[1],t,H3+.07,(p.x,p.y,.4),38,.8),firewall(t,H3,(p.x,p.y,0),6+13*ez(0,.6,q),1.1*(1-ss(q,.3,.8)),3.6),S1.burst(t,H3,(p.x,p.y,.1),12,16,.24,80)); -.2<q<.3 and d2('warp',(p.x,p.y,4),kind='swirl',r=12,k=.5)
C4=_c(.555)
@sh(C4)
def combo3(t,u):   # this one he has to take
    combo(t,.4); a=KA.location; y=KA.rotation_euler.z; f=V((sin(y),-cos(y),0)); q=t-H4; hp=V((a.x,a.y,6.7))+f*.9; s=f.cross(V((0,0,1))); shoot(V((a.x,a.y,1.3))-f*4.4*0+s*-6.6-f*2.6,V((a.x,a.y,5.6))+f*1.4,lerp(21,24,ez(0,.15,q)),hand=1.2+3.5*(0<q<.35)); lights((a.x,a.y,5),1.6,-1,**OS_)
    if q>0: hit(t,H4,tuple(hp),(1,.80,.40),6.5,1.3,(1,1,.95)); shock(R2,t,H4,(a.x,a.y,.3),22,.7); shock(RR[2],t,H4+.05,(a.x,a.y,.3),30,.8); SG.burst(t,H4,tuple(hp),11,15,.13,60); P2.blast(t,H4,(a.x,a.y,0),10,1.1,.5,24); S1.burst(t,H4,(a.x,a.y,.1),10,16,.25,70); FL(H4,(1,.9,.8),.7,.07)(t); d2('crackring',(a.x,a.y,.1),r=9,k=1-ss(q,.3,.7),col=(1,.50,.18)); arcs(t,tuple(hp),.8,1.4,(1,.76,.36),4,.05)
HT['combo4']=(H4,'gold',4); BEATS.append((H4,.16))
C5=_c(.755)
@sh(C5)
def combo4(t,u):   # over the last one, backwards
    combo(t); a=KA.location; p=RZT.location; q=t-H5; shoot((7.5,-31.5+1.5*u,1.1+.6*u),(a.x*.6+p.x*.4+.4,a.y*.62+p.y*.38,max(4.2,a.z*.7+3.4)),20,hand=1.1); lights((a.x,a.y,a.z+4),1.7,1,**OS_); nick(t,H5,(a.x,a.y+3,3.4),4.); q>0 and (cres(3,t,(-.6,-17-34*q,2.0),(0,-1,0),(1,0,.05),8.5,1-ss(q,.4,.9),.5,.9),q<.3 and d2('speed',k=.9*(1-q/.3),ang=0,col=(1,.42,.18))); L_=H5+.62; t>L_ and (P2.blast(t,L_,(a.x,a.y,0),7,.9,.4,18),shock(R1,t,L_,(a.x,a.y,.2),12,.5))
[MA_('combo%d'%(i+1),h) for i,h in enumerate((H1,H2,H3,H4,H5))]; MA_('flip',H5); MA_('landc',H5+.64); [BEATS.append((h,.06)) for h in(H1,H2,H3,H5)]
# ---------------------------------------------------------------- the wave
SLH=SLM+.92; SL2=ap('@slam',.285); SL3=ap('@slam',.50); SL4=ap('@slam',.77); WVH=SL3+.10; RS_=(-.6,-13.); AS_=(-2.,-28.6); ALD=(RUIN.x+3.0,RUIN.y+3.0)
def rs(t): v,s_=rk(t,[(SLM,RLN,DLR,1.57,'s'),(SLM+.55,RUP2,(0,-.70,-.7),1.57,'o'),(SLM+.70,RUP2,(0,-.70,-.7),1.57,'l'),(SLH,RSL,(0,-.12,-1),1.57,'i'),(9e9,RSL,(0,-.12,-1),1.57,'s')]); z=2.6*bump(t,SLM+.30,SLM+.62,SLM+.70,SLH); return rz(t,v,*RS_,z,yw(RS_,AS_),am=.6,marks=4.,wind=1.4,angry=1.,open=.8*bump(t,SLM+.5,SLM+.65,SLH+.2,SLH+.6),blink=0,sw=dict(**s_,g=1.9,fl=1.4))
WD=V((AS_[0]-RS_[0],AS_[1]-RS_[1],0)).normalized(); WF=lambda t:lerp(4.,44.,ei(SLH,SLH+1.45,t,1.15))
@sh(SLM)
def slam1(t,u):   # both hands
    q=t-SLH; cut(0,t,rs,SLM+.62,SLH+.01,.17); battle_(t,'war10','bers10',.6*ss(t,SLM,SLH),lit=1.4,lr=26*ez(0,.4,q) if q>0 else 5,cx=-1,cy=-21); rs(t); p=RZT.location; rzaura(t,1.,1.05,5,.6); shoot(V((-6.2,-26.,1.0)).lerp(V((-5.4,-27.4,1.4)),soft(u)),(p.x+.3,p.y,6.2+p.z*.7-1.6*(q>0)*ez(0,.2,q)),19.5,hand=1.+4*(0<q<.4)); lights((p.x,p.y,p.z+7),1.9,1,**IS); c=(RS_[0]+WD.x*8.4,RS_[1]+WD.y*8.4,.2)
    if q>0: rbang(PR,SRD,RR[0],t,SLH,c,10.); shock(RR[1],t,SLH+.06,c,34,.9); S1.burst(t,SLH,c,15,16,.4,90); RKM.burst(t,SLH,c,13,16,.6,90); FL(SLH,(1,.80,.6),.8,.08)(t)
    else: d2('warp',(p.x,p.y,p.z+9),kind='pinch',r=9,k=.7*ss(t,SLM+.2,SLH)); streams(t,RZT,1.,4)
HT['slam']=(SLH,'black',5); HT['slamb']=(SLH+5/FPS,'crimson',4); BEATS.append((SLH,.26)); MA_('slam',SLH); MA_('wave',SLH+.05)
def wave(t,k=1.,h=9.):   # a wall of it, moving
    f=WF(t); c=V((*RS_,0)); s=V((-WD.y,WD.x,0)); n=RFB.n; u=RFB.r; x=(np.arange(n)+.5)/n*2-1; w=9+f*.22; y=f-(x**2)*(5+f*.10); P_=np.stack([c.x+WD.x*y+s.x*x*w,c.y+WD.y*y+s.y*x*w,0*x-.2],1); RFB.set(t,P_,h*(1-.45*x**2)*(.6+.7*u[:,5])*k,1.25*(.7+.6*u[:,4])*k,lean=(WD.x*-.35,WD.y*-.35,0)); m=RKM.n; v=RKM.u; x=v[:,0]*2-1; y=f+2.0*v[:,1]-(x**2)*(5+f*.10); RKM.set(np.stack([c.x+WD.x*y+s.x*x*w,c.y+WD.y*y+s.y*x*w,(.4+6.5*v[:,2]*np.abs(np.sin(t*6+v[:,3]*9)))*k],1),.6*(.3+1.2*v[:,4]**2)*k,v[:,4:7]*6+t*6); e=c+WD*f; d2('glow',(e.x,e.y,3),r=13,k=.7*k,col=(1,.20,.05)); d2('warp',(e.x,e.y,4),kind='heat',r=13,k=1.*k); return e
@sh(SL2)
def slam2(t,u):   # from the sky it looks like something is unzipping the land
    f=WF(t); battle_(t,'war10','bers10',.5,lit=1.2,lr=22,cx=-1,cy=-13,scar=(RS_[0],RS_[1],WD.x,WD.y,f,1.6,2.6)); rs(t); me(t,CROSS if t>SL3-.3 else track(t,[(SL2,'land'),(SL2+.4,READY),(9e9,READY)]),*AS_,0,yw(AS_,RS_),wide=.8); goldeyes(.8); e=wave(t); k=soft(u); shoot((e.x+11-3*k,e.y+9,20-5*k),(e.x*.6-1,e.y-3.5,1.5),20.5,hand=1.4); lights((e.x,e.y,5),2.2,1,**IS); PR.blast(t,SLH+.1,(e.x-WD.x*6,e.y-WD.y*6,0),9,1.8,.7,26); d2('lines',(e.x,e.y,3),k=.6,col=(1,.40,.14))
@sh(SL3)
def slam3(t,u):   # he meets it with both arms, and it takes him with it
    q=t-WVH; k=ez(0,.95,q,1.6); battle_(t,'bers10','war10',.4,lit=1.2,lr=40,cx=-2,cy=-28,scar=(RS_[0],RS_[1],WD.x,WD.y,WF(t),1.5,2.6)); p=V((*AS_,0)).lerp(V((*ALD,0)),k); z=5.4*sin(pi*min(1,k*.96)); y0=yw(AS_,RS_); rs(t); pz=track(q,[(-.1,CROSS),(.05,CROSS),(.22,'hurt','o'),(.6,'fly'),(9,'fly')])
    if q>0: me(t,pz,p.x,p.y,z,y0,1.,pitch=-.55*bump(k,0,.3,.6,1.),wind=2.,wide=.7,open=.6,sad=.3)
    else: me(t,CROSS,*AS_,0,y0,wind=.8,angry=.8)
    goldeyes(.9); a=KA.location; wave(t,1-ss(q,.25,.7)); shoot((a.x-8.4,a.y+4.5+2*u,1.7),(a.x+.2,a.y+.5,a.z*.8+3.3),21,hand=1.5+3*(0<q<.4)); lights((a.x,a.y,a.z+4),1.7,1,**OS_)
    if q>0: hit(t,WVH,(AS_[0],AS_[1]+1.6,3.6),RD,7,1.4,RC); shock(RR[2],t,WVH,(*AS_,.4),26,.7); SG.burst(t,WVH,(AS_[0],AS_[1]+1,3.6),12,12,.13,60); darktrail(t,[(a.x,a.y,a.z),(a.x,a.y+3,a.z*.8+.6),(a.x-.3,a.y+7,a.z*.4+.4)],.4,1-ss(q,.5,.8),9); d2('speed',k=.9*(1-ss(q,.2,.7)),ang=.0,col=(1,.46,.2)); FL(WVH,(1,.7,.5),.7,.08)(t)
HT['wave']=(WVH,'fire',4); BEATS.append((WVH,.20)); MA_('wavehit',WVH)
LDK=SL4+.10
def landed(t,**f): q=t-LDK; me(t,track(q,[(0,'fly'),(.06,SKID,'x'),(.75,SKID),(1.3,'kneel'),(9,'kneel')]),ALD[0]-.0,ALD[1]-1.6*ez(0,.6,q),max(0,1.2*(1-q/.05)) if q<.05 else 0,yw(AS_,RS_)+.0,wind=1.*(1-ss(q,.3,1.)),**f); goldeyes(.8)
@sh(SL4)
def slam4(t,u):   # stone that was already broken
    q=t-LDK; battle_(t,'abyss10',lit=.6,lr=20,cx=ALD[0],cy=ALD[1]); landed(t,angry=.4,sad=.5,wide=.3,open=.4); a=KA.location; e=soft(u); shoot((ALD[0]+7.4,ALD[1]+9.5-1.*e,1.5),(ALD[0]-1.4,ALD[1]-1.6,4.2),21,hand=1.+3*(0<q<.3)); lights((a.x,a.y,3.4),1.3,1,**OS_); RKM.burst(t,LDK,(a.x,a.y-1,.2),8,17,.34,60); P2.blast(t,LDK,(a.x,a.y,0),9,1.4,.6,26); shock(R1,t,LDK,(a.x,a.y,.2),16,.6); S2.burst(t,LDK+.12,(RUIN.x+3.6,RUIN.y-4,12),4,14,.5,30); ash(t,(a.x,a.y,0),14)
BEATS.append((LDK,.14)); MA_('ruinland',LDK)
@sh(S_('k2')-.12)
def k2s(t,u):   # honest about it
    q=t-S_('k2'); battle_(t,'abyss10',lit=.5,lr=20,cx=ALD[0],cy=ALD[1]); me(t,track(q,[(0,'kneel'),(.5,'kneel'),(1.9,WARY),(9,WARY)]),ALD[0],ALD[1]-1.6,0,yw(AS_,RS_)); say(KA,t,'k2',sad=.45,angry=.25,wide=.2); goldeyes(.7); cu(KA,u,.36,.24,5.2,42,-.05,4.35); lights(head(KA),.72,1,k=(1,.86,.72),r=(1,.32,.12),re=1.9); ash(t,(ALD[0],ALD[1],0),12); d2('embers',n=16,col=(1,.36,.10),k=1.)
RB=(0.,6.); AB=(0.,-24.)   # where he turns into something else, and where that is watched from
def slow_(t,v=RID,**k): return rz(t,v,*RB,0,0,**{**dict(marks=3.6,wind=.5,sw=dict(dl=DLR,g=1.3,fl=.5)),**k})
@sh(S_('r5')-.10)
def r5s(t,u): q=t-S_('r5'); battle_(t,'war10',lit=.8,lr=24,cx=0,cy=6); slow_(t,track(q,[(0,B(t=(.20,0,.1),h=(.22,0,-.1),l=(.2,.45,0),r=(.25,.40,0),el=.4,er=.3,a=(.12,.13),b=(-.12,.13))),(1.5,RID),(9,RID)]),sayl='r5',smile=.8,angry=.7); rzaura(t,.6,.9,3,.5); cu(RZT,u,-.32,-.18,5.3,38,-.75,4.75); lights(head(RZT),1.4,-1,**IS); d2('embers',n=20,col=(1,.34,.10),k=1.1)
# ================================================================ 4. what he had not shown yet
BK=S_('@berserk'); _b=lambda k:ap('@berserk',k); BM=[_b(.155)+.235*i for i in range(7)]; QK=_b(.315); FM=QK+.35; SWT=_b(.565); WG0=_b(.655); PH0=_b(.80); BMK=lambda t:3.6*0+sum(ss(t,x-.02,x+.10) for x in BM)
[MA_('mark%d'%i,x) for i,x in enumerate(BM)]; MA_('quake',QK); MA_('forma',FM); MA_('swordgrow',SWT); MA_('wingsout',WG0); MA_('phantom',PH0); [BEATS.append((x,.02)) for x in BM]
BEATS+= [(QK,.09),(FM,.10),(FM+.5,.06),(SWT,.12),(WG0,.12),(PH0,.12),(PH0+.7,.08)]
bk=lambda t:ss(t,BK,_b(1.))
def bers(t,v=None,mv=1.,fig=1.,**k):   # everything that is already burning at this moment
    g=bk(t); h=ss(t,BM[3],QK+.8); fo=ss(t,FM,FM+.6); battle_(t,'war10','bers10',ss(t,BK,FM+1.),lit=1.6*ss(t,QK-.2,QK+.5),lr=6+60*ez(0,1.,(t-QK)/3.,2) if t>QK else 4,cx=RB[0],cy=RB[1],bolt=1.+g,dome=1.+.25*g); b=float(t>=SWT); s_=slow_(t,v if v is not None else track(t,[(BK,RID),(BK+.6,RBEN),(BM[0],RBEN),(QK,RID),(SWT-.3,RID),(WG0,B(t=(-.18,0,0),h=(-.10,0,0),l=(.35,.85,0),r=(.40,.85,0),el=.8,er=.55,a=(.22,.18),b=(-.22,.18),ka=.15,kb=.15,z=-.05)),(PH0,RRO),(9e9,RRO)]),**{**dict(marks=.9+6.1*BMK(t)/7 if t<BM[-1]+.2 else 7.,hot=h,wind=.4+1.1*g,glow=1.+.5*g,sw=dict(dl=tuple(V((.35,-.45,-.82)).lerp(V((-.80,.10,-.60)),ss(t,WG0-.1,WG0+.5))),g=1.2+g,b=b*(.4+.6*ez(0,.4,t-SWT)),fl=.6+1.1*g)),**k}); rzaura(t,.55+.6*g,.9+.45*g,int(3+5*g),.5,1.); fo>0 and (SINF[0].set(t,(RB[0],RB[1],.16),19*ez(0,.6,t-FM),t*.35,1.2,.95*fo,flat=True),SINF[1].set(t,(RB[0],RB[1],.30),9.5*ez(0,.45,t-FM),-t*.7,1.2,.8*fo,flat=True)); t>QK and slabs(t,QK,(RB[0],RB[1],0),(3.6,15),3.6,54,1.,99,1.25); return s_
def seeing(t,v=WARY,**f): me(t,v,*AB,0,pi,wind=.4+1.*bk(t),**{**dict(wide=.5,sad=.2),**f}); goldeyes(.8)
@sh(BK)
def bk1(t,u):   # very slowly
    q=t-BK; k=ss(q,.45,1.5); battle_(t,'war10','bers10',.35*u,lit=.6,lr=12,cx=0,cy=6); slow_(t,track(q,[(0,RBEN),(.4,RBEN),(1.6,B(t=(.16,0,0),h=(-.06,0,0),l=(.3,.45,0),r=(.35,.40,0),el=.5,er=.45,a=(.3,.15),b=(-.28,.15),ka=.3,kb=.2,z=-.10)),(9,RID)]),marks=.9,glow=.6+.6*k,angry=1.,smile=.3*k,blink=1-ss(q,.75,1.0)); c=head(RZT); e=soft(u); shoot(c+V((1.6-.9*e,-6.4+.9*e,-1.3)),c+V((0,0,.05)),34,hand=.5); lights(c,1.1,1,k=(1,.62,.48),r=(1,.18,.06),re=2.4); eyes(RZT,(1,.40,.08),1.5*bump(q,.8,1.05,1.3,2.2)+.4*k); PW.set([(5*cos(i*2.4+t*.5)*(.7+.2*(i%3)),7.6+1.5*sin(i*1.9),1+9*((i*.37+t*.10)%1)) for i in range(28)],[.7+.8*((i*.31)%1) for i in range(28)],[.5+.42*((i*.7+t*.11)%1) for i in range(28)]); d2('embers',n=18,col=(1,.34,.10),k=1.); d2('warp',tuple(c),kind='heat',r=6,k=.9*k); d2('vignette',k=.6)
@sh(BM[0]-.16)
def bk2(t,u):   # one after the other, from the heart outwards
    bers(t); e=soft(u); a=lerp(.55,-.35,e); z=lerp(4.6,8.0,e); r_=lerp(8.6,10.6,e); shoot((sin(a)*r_,RB[1]-cos(a)*r_,lerp(3.0,3.8,e)),(0,RB[1],lerp(5.2,7.0,e)),24,hand=.7); lights((0,RB[1],6),1.1,1,k=(1,.66,.52),r=(1,.18,.06),re=2.); PT=[(0,-1.3,3.5),(0,-1.2,2.6),(1.7,-1.4,4.0),(-1.7,-1.3,2.6),(0,-1.4,1.2),(.5,-.9,.6),(0,-.8,4.9)]; [(lambda q,p:0<=q<.35 and (d2('flare',at(RZT,'torso' if i!=6 else 'head',p),r=3.2*(1-q/.35),k=1.1*(1-q/.35),col=(1,.30,.08)),d2('sparks',at(RZT,'torso',p),q=q/.35,r=4.5,col=(1,.34,.10),n=14,seed=i),d2('warp',at(RZT,'torso',p),kind='ring',r=5*q/.35,k=.6*(1-q/.35))))(t-x,PT[i]) for i,x in enumerate(BM)]; streams(t,RZT,ss(t,BM[3],BM[6]),5); d2('embers',n=22,col=(1,.32,.09),k=1.2)
@sh(QK-.10)
def bk3(t,u):   # the ground cannot carry it
    bers(t); q=t-FM; e=soft(u); shoot((9-5*e,RB[1]-15+2*e,21+5*e),(0,RB[1]-1.2,2.0),21,roll=.25*(e-.5),hand=1.2); lights((0,RB[1],6),1.6,1,k=(1,.66,.52),r=(1,.18,.06),re=2.); t>QK and (S1.burst(t,QK,(0,RB[1],.2),10,13,.4,90),shock(RR[0],t,QK,(0,RB[1],.4),30,.8)); q>0 and (hit(t,FM,(0,RB[1],1),RD,8,1.,RC),shock(RR[1],t,FM,(0,RB[1],.5),40,.9),firewall(t,FM,(0,RB[1],0),19*ez(0,.6,q),1.1*ss(q,0,.2),6.)); floorbolts(t,RB,20,9,1,(1,.22,.08)); d2('embers',n=22,col=(1,.32,.09),k=1.2)
BK4=_b(.47)
@sh(BK4)
def bk4(t,u):   # the slab remembers what it was forged for
    bers(t); q=t-SWT; e=soft(u); g=fist(RZT); m=(V(g)+V((0,RB[1],5.6)))/2; spiralfire(t,(RB[0],RB[1],0),.95,17.,4.8,2.3); streams(t,RZT,1.1,5); shoot((-8.4+1.6*e,RB[1]-13.4,2.2+.8*e),(-.9,RB[1],6.4),21.5,hand=1.+2.5*(0<q<.3)); lights((0,RB[1],6),1.5,1,k=(1,.66,.52),r=(1,.18,.06),re=2.2)
    if q>0: p=tuple(V(g)+V((.6,-2.4,-2.))); hit(t,SWT,p,RD,7,1.3,RC); SRD.burst(t,SWT,p,13,8,.14,70); shock(RR[2],t,SWT,(p[0],p[1],p[2]),17,.6,(RX(pi/2)).to_euler()); FL(SWT,(1,.6,.35),.6,.08)(t)
    d2('embers',n=24,col=(1,.32,.09),k=1.3)
HT['swordgrow']=(SWT,'crimson',3)
def storm(t,seen=True,ph=1.,ro=1.):   # the whole of it
    q=t-WG0; k=ss(q,-.05,.55); s_=bers(t); spiralfire(t,(RB[0],RB[1],0),1.05,20.,5.6,2.0); wings10(t,k,.25+.75*ez(0,.6,q,2.2),.35*(1-ez(0,.7,q)),1.15); P_=orbitrocks(t,(RB[0],RB[1],0),ro*ss(t,FM,FM+2.2),(11,27),(2.,22.),.55,84,1.25); t>WG0 and rockbolts(t,P_,6,(1,.18,.06),.13); g=ss(t,PH0,PH0+1.1); ph and phantom10(t,(0,RB[1]+15,-6+8*g),0.,1.05,g*ph); r=ss(t,PH0-.5,PH0+.3); r>0 and SINF[2].set(t,(0,RB[1]+9,13.5),17*r*(1+.05*sin(t*3)),t*.4,1.2,.62*r,face=0.); d2('rays',(0,RB[1]+9,13),k=.9*r,col=(1,.24,.07)); return P_
@sh(WG0-.12)
def bk5(t,u):   # smoke that has been told to be wings
    q=t-WG0; storm(t); e=soft(u); shoot((4.5-6.5*e,RB[1]-25-3*e,3.2+1.*e),(0,RB[1],10.6),18.5,hand=1.+3*(0<q<.3)); lights((0,RB[1],7),1.9,1,k=(1,.66,.52),r=(1,.18,.06),re=2.2); q>0 and (hit(t,WG0,(0,RB[1]+1,8),RD,9,1.,RC),shock(RR[0],t,WG0,(0,RB[1],.4),44,.9)); skyb(t,WG0+.15); d2('embers',n=26,col=(1,.32,.09),k=1.3)
def skyb(t,t0,n=5):   # the sky joins in: lightning from the clouds to the stones that circle him
    for i in range(n):
        q=t-t0-.24*i
        if 0<=q<.16: a=i*2.1+t0; x,y=RB[0]+cos(a)*17,RB[1]+6+sin(a)*12; [d2('bolt',(x+14*sin(i*3),y+30,95),(x,y,10+4*(i%3)),w=.5,col=(1,.22,.09),seed=i*17+j+int(t*30),j=.16) for j in(0,1)]; d2('glow',(x,y,14),r=16,k=.8*(1-q/.16),col=(1,.18,.06))
@sh(PH0-.12)
def bk6(t,u):   # and behind him stands what he comes from
    storm(t); seeing(t,track(t,[(PH0,WARY),(PH0+1.2,BACKOFF),(9e9,BACKOFF)]),wide=.8); e=soft(u); shoot((3.0-1.2*e,AB[1]-12.5-2*e,2.0+.8*e),(0,RB[1]+4,14.+3*e),18,hand=1.+.8*e); lights((*AB,4),1.2,1,k=(1,.70,.55),r=(1,.22,.08),re=2.2); skyb(t,PH0+.3,6); d2('embers',n=28,col=(1,.32,.09),k=1.4); d2('warp',(0,RB[1],12),kind='heat',r=26,k=1.)
RO=S_('@roar'); ROA=RO+.30; RO2=ap('@roar',.52)
@sh(RO)
def roar1(t,u):   # everything that was building goes off at once
    q=t-ROA; storm(t); face(RZT,t,open=1.1*ss(q,-.05,.08),angry=1.,wide=.6,lit=1,blink=0); c=head(RZT); k=ez(0,.25,q); shoot(V((2.2,RB[1]-10.5,9.2)).lerp(V((1.2,RB[1]-14.5,8.2)),k),(0,RB[1],lerp(7.8,9.0,k)),lerp(27,19,k),hand=1.+5*(0<q<.9)); lights((0,RB[1],7.6),1.6,1,k=(1,.76,.62),r=(1,.18,.06),re=2.2)
    if q>0: c2=(0,RB[1],1.); hit(t,ROA,(0,RB[1],6),RD,12,1.5,RC); [shock(R_,t,ROA+.09*i,(0,RB[1],.5+.4*i),52+10*i,.9+.1*i) for i,R_ in enumerate(RR)]; DR.set(t,c2,3+34*ez(0,.7,q),.75*(1-ss(q,.2,.7))); PR.blast(t,ROA,(0,RB[1],0),24,1.4,.5,32); RKM.burst(t,ROA,(0,RB[1]-4,.4),22,13,.8,110); [d2('warp',(0,RB[1],7),kind='ring',r=(8+40*((q*1.6+i/3)%1)),k=(1-((q*1.6+i/3)%1))) for i in range(3)]; FL(ROA,(1,.55,.3),.8,.10)(t); d2('blur',(0,RB[1],8),k=.22*(1-ss(q,.15,.5)))
HT['roar']=(ROA,'fire',5); HT['roarb']=(ROA+5/FPS,'black',3); BEATS+=[(ROA,.30),(ROA+.25,.16)]; MA_('roar',ROA)
AR_=(0.,-24.)
def braced(t,q,**f): y=AR_[1]-3.4*ez(0,.9,q,1.8); me(t,B(t=(.30,0,-.15),h=(.12,0,.1),l=(.55,.60,0),r=(1.65,-.35,0),el=.9,er=1.25,a=(.65,.12),b=(-.70,.14),ka=.65,kb=.15,z=-.34),AR_[0],y,0,pi,wind=2.2*(1-ss(q,.7,1.6))+.2,**f); goldeyes(.8)
@sh(RO2)
def roar2(t,u):   # an arm in front of his face is all he has
    q=t-RO2; storm(t,ph=.8); braced(t,q,angry=.7,sad=.3,open=.3); a=KA.location; shoot((-4.6,a.y-7.6,2.0+.4*u),(.35,a.y+2.5,5.0),23,hand=1.6+2*(1-u)); lights((a.x,a.y,4),.75,1,k=(1,.80,.62),r=(1,.24,.08),re=3.4); [shock(R_,t,RO2+.05+.10*i,(0,RB[1],.5),70,.9) for i,R_ in enumerate(RR)]; P2.blast(t,RO2,(0,a.y+4,0),14,1.3,.4,26); RKM.burst(t,RO2-.1,(0,a.y+8,.6),15,14,.5,90,dirn=(0,-1.1,.0)); d2('speed',k=1.1*(1-.5*u),ang=1.2,col=(1,.46,.20)); [d2('warp',(a.x,a.y+3,4),kind='ring',r=16*((q*1.7+i/2)%1),k=.9*(1-((q*1.7+i/2)%1))) for i in(0,1)]
# ---------------------------------------------------------------- gone, and above
VN=S_('@vanish'); VNT=VN+.38; VN2=VN+.72; AV0=S_('@above'); AVI=AV0+1.32; AV2=AVI-.10; AV3=ap('@above',.80); AC=(0.,-27.4)
@sh(VN)
def vanish1(t,u):   # a hole in the air the size of a general
    q=t-VNT; battle_(t,'bers10',lit=1.2,lr=60,cx=0,cy=6); SINF[0].set(t,(RB[0],RB[1],.16),19,t*.35,1.2,.9*(1-ss(q,.1,.5)),flat=True); orbitrocks(t,(RB[0],RB[1],0),1,(11,27),(2.,22.),.55,84,1.25)
    if q<0: slow_(t,track(t,[(VN,RRO),(VN+.25,RCRO,'o'),(9e9,RCRO)]),marks=7.,hot=1.,wind=1.4,glow=1.5,sw=dict(dl=(-.1,.6,-.8),b=1.,g=2.,fl=1.6)); wings10(t,1.,1-.6*ss(t,VN,VNT),.5*ss(t,VN,VNT),1.1); rzaura(t,1.1,1.3,6,.5)
    else: blink_(t,VNT,(RB[0],RB[1],0),(1,.26,.08),13); PR.blast(t,VNT,(RB[0],RB[1],3),11,1.,.9,32); PK.blast(t,VNT+.04,(RB[0],RB[1],3),12,1.3,1.,30); SRD.burst(t,VNT,(RB[0],RB[1],6),15,8,.15,90); hit(t,VNT,(RB[0],RB[1],6),RD,8,1.2,RC); shock(RR[0],t,VNT,(RB[0],RB[1],.4),40,.8); s=np.linspace(0,1,34); RT.set([[(RB[0]+cos(j*.8+x*7)*(5*(1-x)+.3),RB[1]+sin(j*.8+x*7)*(5*(1-x)+.3),1+x*18*ez(0,.4,q)) for x in s] for j in range(8)],.16*(1-ss(q,.1,.5))*(np.sin(pi*s)**.5)[None],t=t)
    shoot((1.5,-16.5,2.6),(0,RB[1],7.4),21,hand=1.+3*(0<q<.25)); lights((0,RB[1],7),1.8,1,**IS)
MA_('vanish',VNT); BEATS.append((VNT,.12))
@sh(VN2)
def vanish2(t,u):   # left. right. no
    q=t-VN2; battle_(t,'bers10','abyss10',.4,lit=.8,lr=60); me(t,track(q,[(0,WARY),(.16,B(t=(.10,0,.55),h=(.0,0,.55),l=(.6,.3,0),r=(.5,.3,0),el=.9,er=.8,a=(.3,.1),b=(-.35,.12),ka=.3,kb=.25,z=-.10),'x'),(.36,B(t=(.10,0,-.45),h=(.0,0,-.55),l=(.6,.3,0),r=(.5,.3,0),el=.9,er=.8,a=(.3,.1),b=(-.35,.12),ka=.3,kb=.25,z=-.10),'x'),(.55,B(t=(-.12,0,0),h=(-.55,0,0),l=(.8,.3,0),r=(.8,.3,0),el=1.,er=1.,a=(.3,.1),b=(-.35,.12),ka=.4,kb=.3,z=-.14),'x'),(9,LOOKU)]),*AC,0,pi,wide=1.,sad=.2,blink=0); goldeyes(.9); cu(KA,u,.16,-.10,4.8,38,-.45,4.5); k=ss(q,.34,.70); lights(head(KA),.55,1,k=mix((1,.80,.66),(1,.34,.18),k),r=(1,.24,.08),re=1.6+3*k); d2('glow',tuple(head(KA)+V((0,0,4))),r=6*k,k=.7*k,col=(1,.18,.05)); ash(t,(0,-27,0),10)
MA_('above',VN2+.42)
def ra(t):   # down on him
    q=t-AVI; e=ei(AV0-.1,AVI,t,2.0); p=V((0,-19.5,19)).lerp(V((0,-20.2,5.4)),e); v,s_=rk(t,[(AV0-.1,RUP2,DB,1.57,'s'),(AVI-.42,RUP2,DB,1.57,'s'),(AVI,E2,(0,-.35,-.94),1.57,'i'),(9e9,E2,(0,-.35,-.94),1.57,'s')]); pt=.35*(1-e)+.42*e; return rz(t,v,p.x,p.y,p.z,0.,am=.4,pitch=pt,marks=7.,hot=1.,glow=1.5,wind=2.,angry=1.,open=.9,wide=.5,blink=0,sw=dict(**s_,g=2.1,b=1.,fl=1.6))
def ab(t,**f): q=t-AVI; me(t,track(t,[(AV0-.1,LOOKU),(AVI-.35,LOOKU),(AVI-.06,'blockup','x'),(9e9,'blockup')]),AC[0],AC[1],-.12*(q>0),pi,.6,wind=.4+2.2*(q>0),**{**dict(wide=.9,angry=.5,open=.5*(q>0)),**f}); goldeyes(1.); setm(MK,k=.55*ss(q,-.2,0),al=1.)
@sh(AV0)
def above1(t,u):   # it comes down slowly, the way the worst things do
    cut(0,t,ra,AVI-.40,AVI,.22); battle_(t,'bers10',lit=.9,lr=40,cx=0,cy=-27,tc=AV0+(t-AV0)*.35); ra(t); ab(t); wings10(t,1.,.8,.75-.5*u,1.05); p=RZT.location; rzaura(t,1.1,1.,6,.5); k=ei(0,1,u,2.); shoot(V((-3.6,-39.0,1.0)).lerp(V((-2.6,-36.6,1.5)),k),V((0,-22,14)).lerp(V((0,-24,8.5)),k),lerp(18.5,20,k),hand=.6+k); lights(tuple(p+V((0,0,7))),2.2,1,**IS); darktrail(t,[(p.x,p.y,p.z+3),(p.x,p.y+3,p.z+9),(p.x,p.y+6,p.z+17)],.8,1.,10); d2('lines',(p.x,p.y,p.z+6),k=.9*k,col=(1,.36,.12)); d2('glow',tuple(p+V((0,0,8))),r=14,k=.5,col=(1,.18,.05)); d2('embers',n=22,col=(1,.32,.09),k=1.2)
MA_('swing3',AVI-.34)
@sh(AV2)
def above2(t,u):   # red and gold, and nobody can tell which of them is holding the other up
    q=t-AVI; battle_(t,'bers10','orig10',.35*bump(q,0,.1,.6,2.),lit=2.2,lr=50*ez(0,.6,q),cx=0,cy=-27,gold=.35*(q>0),tc=AV0+(AVI-AV0)*.35+(max(0,q)*.25)); ra(t); ab(t); wings10(t,1.,.9,.10,1.05); a=V((*AC,0)); hp=V((0,-26.0,7.0)); e=ez(0,1,u,1.7); an=-.5+4.4*e; r_=18.5-1.5*e; shoot((sin(an)*r_,-25-cos(an)*r_,2.6+3.6*e),(0,-25,6.6),21,hand=1.2+3.5*math.exp(-max(0,q)*3)); lights(tuple(hp),2.0,1,k=(1,.84,.62),r=(1,.26,.09),re=2.)
    if q>0: hit(t,AVI,tuple(hp),(1,.74,.32),12,1.6,(1,1,.95)); DG.set(t,(0,-27,0),2+13*ez(0,.5,q)+1.2*q,.55*(1-ss(q,1.0,2.4))); DR.set(t,(0,-26,0),3+19*ez(0,.6,q)+1.5*q,.55*(1-ss(q,.7,2.))); [shock(R_,t,AVI+.10*i,(0,-27,.4+.3*i),48+9*i,1.1) for i,R_ in enumerate((RR[0],R2,RR[1],R3))]; SG.burst(t,AVI,tuple(hp),16,8,.16,100); SRD.burst(t,AVI,tuple(hp),16,8,.15,90); RKM.hang(t,(0,-27,.5),9.5,9,.34,ez(0,.8,q),80,4.0); PR.blast(t,AVI,(0,-27,0),22,1.6,.4,32); firewall(t,AVI,(0,-27,0),6+16*ez(0,.9,q),1.1*(1-ss(q,1.2,2.3)),6.); arcs(t,tuple(hp-V((0,0,2))),1.6,4,(1,.80,.40),7,.07); rarcs(t,tuple(hp-V((0,0,2))),2.6,5,7,.09); d2('rays',tuple(hp),k=1.3*(1-ss(q,.5,2.2)),col=(1,.52,.20)); d2('warp',tuple(hp),kind='heat',r=16,k=1.2); d2('flare',tuple(hp),r=5+sin(t*37),k=1.,col=(1,.66,.30)); FL(AVI,(1,.95,.85),.95,.10)(t); d2('crackring',(0,-27,.1),r=15,k=1-ss(q,.6,1.4),col=(1,.44,.16))
HT['above']=(AVI,'black',5); HT['aboveb']=(AVI+5/FPS,'gold',4); BEATS+=[(AVI,.32),(AVI+.30,.12)]; MA_('aboveimp',AVI)
AV4=AV3+.42
@sh(AV3)
def above3(t,u):   # from far away it is a small sun
    q=t-AV3; g=t-AV4; battle_(t,'bers10','orig10',.3,lit=2.,lr=55+30*u,cx=0,cy=-27,gold=.4); ab(t); ra(t); r_=16+22*ez(0,.5,g) if g>0 else 16-5*ss(q,.0,.4); DG.set(t,(0,-27,0),r_*.72,.75*(1-ss(g,.2,.75))); DR.set(t,(0,-27,0),r_,.75*(1-ss(g,.25,.8))); g>0 and ([shock(R_,t,AV4+.08*i,(0,-27,.5),80+12*i,1.2) for i,R_ in enumerate((RR[0],R2,RR[1]))],BR.set(t,(0,-27,0),(5*(1-ss(g,.1,.6)),5*(1-ss(g,.1,.6)),90),.9*(1-ss(g,.1,.6))),PR.blast(t,AV4,(0,-27,0),34,1.4,.4,32),RKM.burst(t,AV4,(0,-27,1),24,13,1.1,110)); shoot((22-2*u,24,17),(0,-28,9),20,hand=1.+3*(g>0)*math.exp(-max(0,g)*4)); lights((0,-27,6),3.,1,**OS_); d2('glow',(0,-27,5),r=30,k=.9*(1-ss(g,.3,.8)),col=(1,.44,.14)); d2('rays',(0,-27,5),k=1.2,col=(1,.46,.16)); d2('flash',k=.98*ss(g,.18,.50),col=(1,.86,.66))
MA_('nova',AV4); BEATS.append((AV4,.16))
# ================================================================ 5. it does not push back. it listens
QU=S_('@quiet'); _q=lambda k:ap('@quiet',k); AQ=(0.,-27.4); Q2,Q3,Q4=_q(.265),_q(.50),_q(.765); SPR=lambda t:lerp(.10,1.06,ss(t,Q2+.15,Q3+1.6))
RQ=(3.2,1.0)   # he is down on one knee over there, and does not know it yet
def rq(t): return rz(t,RKN,*RQ,0,yw(RQ,AQ),marks=4.,hot=.45,glow=.8,wind=.2,blink=0,sw=dict(dl=(0,-.2,-1),b=1.,g=.9))
def quiet_(t,g=0.,fires=1.,**k):   # g: how much of the red has changed its mind
    battle_(t,**{**dict(a='hush10',b='orig10',k=.8*g,lit=.45+.5*g,lr=22,cx=0,cy=-27,gold=g,gr=30,bolt=0.,dg=.5*g,glyph=.6),**k}); ash(t,(0,-27,0),15,1.2); fires and firewall(t,0,(AQ[0],AQ[1],0),6.6,.42*fires*(1-g),2.4)
def redin(t,g,k=1.):   # the general's fire, left lying around him: first it circles, then it bends, then it belongs
    s=np.linspace(0,1,34); L=[]
    for j in range(13): R=lerp(6.2-1.2*(j%3),2.9+.5*(j%3),g); w=lerp(2.2,6.4,g); h=lerp(1.2,7.2,g)*(.5+.5*((j*.37)%1)); L.append([(AQ[0]+cos(j*2.4+x*w+t*(.5+1.4*g))*R*(1-.35*g*x),AQ[1]+sin(j*2.4+x*w+t*(.5+1.4*g))*R*(1-.35*g*x),.3+h*x+.35*sin(x*8+j+t*2)) for x in s])
    RT.set(L,.13*k*(np.sin(pi*s)**.6)[None],t=t); q=np.linspace(0,1,40); G=[[(AQ[0]+cos(j*2.1-x*5.2-t*1.2)*(2.6-.6*x),AQ[1]+sin(j*2.1-x*5.2-t*1.2)*(2.6-.6*x),.2+x*7.4) for x in q] for j in range(9)]; RGO.set(G,.11*g*k*(np.sin(pi*q)**.6)[None],t=t); RBK.set([[(AQ[0]+cos(j*2.1+.5-x*4.4-t*.9)*(3.1-.7*x),AQ[1]+sin(j*2.1+.5-x*4.4-t*.9)*(3.1-.7*x),.2+x*7.8) for x in q] for j in range(7)],.24*g*k*(np.sin(pi*q)**.6)[None],t=t)
@sh(QU)
def quiet1(t,u):   # ash. his own breath
    q=t-QU; quiet_(t); me(t,track(q,[(0,'kneel'),(.8,'kneel'),(2.0,HANDL),(9e9,HANDL)]),*AQ,0,pi,1.4,sad=.4,wide=.2*ss(q,1.2,2.)); goldeyes(.7); setm(MK,k=.10,al=.7+.3*sin(t*5)); redin(t,0.,.45); e=soft(u); shoot(sway((7.8,-37.5,3.4),(5.6,-35.6,2.6),e),(-.2,-27.2,2.6),24,hand=.35); lights((0,-27.4,3.4),.9,1,k=(1,.82,.66),r=(1,.34,.13),re=1.7); d2('flash',k=.98*(1-ss(q,0,.7)),col=(1,.86,.66)); d2('vignette',k=.5)
MA_('hush',QU)
@sh(Q2)
def quiet2(t,u):   # something is being written on him
    quiet_(t,.25*u); me(t,HANDL,*AQ,0,pi,.6,sad=.3,wide=.5); goldeyes(.8); k=SPR(t); setm(MK,k=k,al=1.,e=3.4); redin(t,.35*u,.28); f=V(fist(KA)); el=V(at(KA,'armL.R',(-KA['ax'],0,3.0))); m=f.lerp(el,.35+.45*soft(u)); e=soft(u); shoot(m+V((3.6-1.4*e,-1.1+3.4*e,1.7)),m,34,hand=.35); lights(tuple(m),.40,1,k=(1,.88,.70),r=(1,.60,.24),re=1.6); q=f.lerp(el,min(1,k*1.9)); d2('flare',tuple(q),r=1.0,k=.7*(1-ss(k,.6,.9)),col=G_); garcs(t,tuple(m-V((0,0,.6))),.55,1.3,2,.03); MST.rise(t,tuple(m-V((0,0,1.4))),1.3,3.,.022,.30,1.); d2('glow',tuple(m),r=2.4,k=.4,col=(1,.66,.26))
MA_('markarm',Q2+.2)
@sh(Q3)
def quiet3(t,u):   # the red does not go out. it turns, and falls in step
    q=t-Q3; g=ss(q,.1,2.0); quiet_(t,.25+.6*g,1.-g); me(t,track(q,[(0,HANDL),(.4,HANDL),(1.9,HANDS),(9,HANDS)]),*AQ,0,pi,1.,wide=.5,wind=.6*g); setm(MK,k=1.06,al=1.); redin(t,g,1.); aura10(t,.55*g,1.,2); e=soft(u); a=lerp(1.0,-.15,e); shoot((sin(a)*13.8,AQ[1]-cos(a)*13.8,3.2+1.6*e),(0,AQ[1],3.7+.4*g),22.5,hand=.4); lights((0,AQ[1],4.2),.95,1,**OS_); SOR[0].set(t,(0,AQ[1],.16),6.4*g,t*.3,1.2*g,.85*g,flat=True); d2('warp',(0,AQ[1],3.6),kind='swirl',r=9,k=.16*g)
MA_('turn',Q3+.5)
@sh(Q4)
def quiet4(t,u):   # he is not afraid of it. that is what frightens him
    quiet_(t,.85,0.); me(t,HANDS,*AQ,0,pi,1.,wide=.45,sad=.25); setm(MK,k=1.06,al=1.); redin(t,1.,.22); aura10(t,.6,1.,2); c=head(KA); e=soft(u); shoot(c+V((-1.9+.7*e,5.2,-.55)),c+V((0,0,-.12)),33,hand=.35); lights(tuple(c),.62,-1,**OS_); f=fist(KA); d2('glow',tuple(f),r=2.4,k=.5,col=(1,.62,.22))
@sh(S_('u1')-.15)
def u1(t,u):   # behind him there is suddenly a great deal of room
    q=t-S_('u1'); g=ss(q,0,1.6); quiet_(t,.9,0.,dg=.5+.5*g,moon=1-g,bend=.25*g); me(t,B(t=(-.06,0,0),h=(-.12*g,0,0),l=(.2,.22,0),r=(.35,.20,0),el=.35,er=.5,a=(.06,.08),b=(-.06,.08)),*AQ,.35*g,pi,1.2,wide=.2,blink=ss(q,.2,.7)*(1-ss(q,2.6,3.)),wind=.7); setm(MK,k=1.06,al=1.); redin(t,1.,.45); aura10(t,.6,1.,2); e=soft(u); shoot(sway((1.0,AQ[1]+18,3.0),(.4,AQ[1]+14.5,3.4),e),(0,AQ[1]-6,8.2),22,hand=.35); lights((0,AQ[1],4.4),1.,1,**OS_); [SOR[i].set(t,(0,AQ[1]-9-5*i,11+1.5*i),(9,14.5,21)[i]*(.6+.4*g),t*(.10,-.07,.05)[i],1.2*g,(.8,.55,.35)[i]*g,face=pi) for i in range(3)]; MST.rise(t,(0,AQ[1]-6,0),15,20,.055,.10,1.4); FRG.hang(t,(0,AQ[1]-4,1),11,13,.10,g,60,4.); d2('rays',(0,AQ[1]-9,11),k=.7*g,col=(1,.72,.36)); d2('ripple',(0,AQ[1],3),r=5+7*u,k=.4*(1-u)); d2('vignette',k=.55)
MA_('whisper',S_('u1'))
SP0=S_('@sphere'); SPB=SP0+.35; SPE=ap('@sphere',.60)
OB=lambda:V(fist(KA))+V((0,.25,1.05))
def sphere_(t,k=1.,**f): battle_(t,'orig10',lit=.9,lr=24,cx=0,cy=-27,gold=.9,gr=30,bolt=0.,dg=.6,glyph=.6,tc=SP0+(t-SP0)*.5); me(t,HANDS,*AQ,0,pi,.8,**f); setm(MK,k=1.06,al=1.); goldeyes(1.); p=OB(); orb10(t,p,.62*k,1.,1.); return p
@sh(SP0)
def sphere1(t,u):   # night, with two rivers in it
    q=t-SPB; k=ez(0,.9,q,2.); p=sphere_(t,k,wide=.6,sad=.1); ash(t,(0,-27,0),10); origin10(t,p,k,.60,3,.42,1.,pi/2); e=soft(u); shoot(p+V((3.7-1.*e,2.6,.6+.5*e)),p+V((-.1,-.35,.25)),29,hand=.4); lights(tuple(head(KA)),.62,1,**OS_); garcs(t,tuple(p-V((0,0,.8))),.9,1.6,4,.035); rarcs(t,tuple(p-V((0,0,.8))),1.,1.6,2,.03); FRG.hang(t,tuple(p-V((0,0,1.3))),2.4,2.8,.05,k,60,.9); 0<=q<.6 and (d2('warp',tuple(p),kind='pinch',r=4,k=1.*(1-q/.6)),d2('burst',tuple(p),r=2.4*(1+q),col=(1,.72,.30),k=.7*(1-q/.6),seed=3) if q<.12 else None); d2('glow',tuple(p),r=3.4,k=.5*k,col=(1,.62,.22))
MA_('orb',SPB)
@sh(SPE)
def eye(t,u):   # and it is looking back through him
    q=t-SPE; sphere_(t,1.,wide=.75,blink=0); k=ss(q,.25,.75); goldeyes(.25+1.5*k); c=at(KA,'head',(.27,-.70,4.73)); e=soft(u); y=KA.rotation_euler.z; f=V((sin(y),-cos(y),0)); s=V((cos(y),sin(y),0)); shoot(c+f*lerp(1.75,1.15,e)-s*.35,c+V((0,0,.02)),44,hand=.12); lights(tuple(c),.10,1,k=(1,.86,.66),r=(1,.62,.24),re=1.2); d2('flare',tuple(c),r=.55*k,k=.65*k,col=(1,.72,.28)); d2('rays',tuple(c),k=.45*k,col=(1,.74,.34)); d2('warp',tuple(c),kind='ring',r=1.4*((q*1.1)%1),k=.4*k*(1-((q*1.1)%1))); d2('vignette',k=.6)
MA_('eye',SPE+.25)
@sh(S_('k3')-.12)
def k3s(t,u): p=sphere_(t,1.); say(KA,t,'k3',wide=.6,sad=.3); goldeyes(1.1); origin10(t,p,.9,.42,2,.30,1.,pi/2); c=head(KA); e=soft(u); shoot(c+V((2.2-.6*e,4.7,-.45)),c+V((-.25,.4,-.55)),32,hand=.35); lights(tuple(c),.66,1,**OS_); d2('glow',tuple(p),r=2.8,k=.5,col=(1,.62,.22))
# ---------------------------------------------------------------- once more, with everything
CH=S_('@charge'); CHG=CH+.30; ME_=S_('@meet'); MT=ME_+.30; RC0=(0.,16.); RC1=(0.,-16.4)
PRD=(0,-.85,-.50)   # the blade stops above the hand that stops it, never in him
def rch(t):   # low, both hands, the whole plain behind him
    e=ei(CHG,MT,t,1.5); p=V((*RC0,0)).lerp(V((*RC1,0)),e); v,s_=rk(t,[(CH,RCRO,(.1,.5,-.85),1.2,'s'),(CHG,RCRO,(.1,.5,-.85),1.2,'s'),(CHG+.3,RRUN,(-.1,.80,-.55),1.2,'o'),(MT-.42,W1,DH,0.,'s'),(MT-.24,W1,DH,.0,'l'),(MT,PRS,PRD,0.,'i'),(9e9,PRS,PRD,0.,'s')]); return rz(t,v,p.x,p.y,.5*abs(sin(e*14))*(t<MT-.4),0.,am=.6,marks=7.,hot=1.,glow=1.5,wind=2.,angry=1.,open=.8,blink=0,sw=dict(**s_,g=2.1,b=1.,fl=1.6))
@sh(CH)
def charge1(t,u):   # one more time the plain throws him
    battle_(t,'bers10',lit=1.2,lr=50,cx=0,cy=10,gold=0); rch(t); p=RZT.location; wings10(t,1.,.6,-.1,1.05); rzaura(t,1.1,1.,6,.4); darktrail(t,[(p.x,p.y+x,p.z) for x in(0,4,9,15)],.8,ss(t,CHG,CHG+.2)); shoot((-10.5,p.y-7.5,1.9),(.4,p.y+.5,5.6),19.5,hand=1.6); lights((p.x,p.y,7),2.,1,**IS); t>CHG and (P2.blast(t,CHG,(0,16,0),13,1.1,.6,26),S1.burst(t,CHG,(0,16,.1),12,16,.3,80),shock(RR[0],t,CHG,(0,16,.3),30,.7),d2('speed',k=1.1,ang=.05,col=(1,.40,.16)),d2('blur',(p.x,p.y,5),k=.35))
MA_('charge',CHG); BEATS.append((CHG,.12))
CH2=ap('@charge',.60)
@sh(CH2)
def charge2(t,u):   # he does not run. he holds out his hand
    battle_(t,'orig10','bers10',.4,lit=1.,lr=30,cx=0,cy=-27,gold=.8,gr=26,bolt=0.); rch(t); wings10(t,1.,.8,.1,1.05); q=t-CH2; me(t,track(q,[(0,WAITB),(.35,GIVE,'o'),(9,GIVE)]),*AQ,0,pi,.6,wind=1.4,angry=.35,wide=.3); goldeyes(1.2); setm(MK,k=1.06,al=1.); aura10(t,.8,1.,3); p=V(fist(KA))+V((0,.9,0)); orb10(t,p,.55); origin10(t,p,.8,.5,2,1.,1.,0.); e=soft(u); shoot((3.9-.8*e,AQ[1]-7.4,3.0),(-.4,AQ[1]+6,5.2),23,hand=1.); lights((0,AQ[1],4.4),1.1,1,**OS_); d2('embers',n=20,col=(1,.40,.12),k=1.)
# ================================================================ the meeting of two things that were never supposed to meet
_m=lambda k:ap('@meet',k); M2,M3,M4,M5,M6=_m(.105),_m(.265),_m(.425),_m(.645),_m(.85); FZ=M3+.45; MC=V((0,-23.6,4.6)); DRN=lambda t:ss(t,FZ-.25,FZ+.10)*(1-ss(t,M5-.15,M5+.7)); TCL=lambda t:(MT+(t-MT)*.55 if t<FZ else MT+(FZ-MT)*.55)   # the rocks' own time stops
BN=lambda t:.15*ss(t,MT,M2)+1.5*ss(t,M2+.3,M4+1.)-.35*ss(t,M5,M6)
def meeting(t,k=1.,**f):   # the two of them, and what is between their hands
    q=t-MT; g=ss(q,0,1.); dr=DRN(t); battle_(t,'bers10','grey10',dr*.9,lit=2.*(1-.5*dr),lr=70*ez(0,1.5,q),cx=0,cy=-23.6,gold=.55,gr=70,tc=TCL(t),bend=BN(t),dg=.9*g,bolt=0.,moon=1-.6*g,glyph=1.,fl=.2*g); P_=orbitrocks(TCL(t),(0,-23.6,0),ss(t,MT-.2,M2+.6),(19,38),(2.,26.),.5,84,1.35); rz(t,PRS,RC1[0],RC1[1]+.3*sin(t*31)*.1,0,0.,am=.5,marks=7.,hot=1.,glow=1.4,wind=1.8*(1-.9*dr),angry=.9,wide=.6*ss(t,M2,M3),open=.45,blink=0,sw=dict(dl=PRD,roll=0.,g=2.,b=1.,fl=1.3)); me(t,GIVE,AQ[0],AQ[1],0,pi,.5,wind=1.6*(1-.9*dr),**{**dict(wide=.45,angry=.3),**f}); goldeyes(1.2); setm(MK,k=1.06,al=1.); return P_
def helix(t,p,k=1.,r=4.4,L=11.,sp=1.):   # gold round crimson round gold
    q=np.linspace(0,1,40); s=np.linspace(0,1,34); f=lambda j,n,ph_,x,R:(p.x+cos(j*2*pi/n+ph_+x*8+t*3.4*sp)*R,p.y+(x-.5)*L,p.z+sin(j*2*pi/n+ph_+x*8+t*3.4*sp)*R); R_=lambda x:r*(.22+.9*abs(x-.5)**.8*1.6); w=(np.sin(pi*np.clip(q,.01,.99))**.5)[None]; RGO.set([[f(j,3,0,x,R_(x)*(1+.1*(j%3))) for x in q] for j in range(9)],.17*k*w,t=t); RCR.set([[f(j,3,pi/3,x,R_(x)*(1+.1*(j%3))) for x in q] for j in range(9)],.19*k*w,t=t); RBK.set([[f(j,3,pi/1.5,x,R_(x)*.86) for x in q] for j in range(6)],.34*k*w,t=t)
@sh(ME_)
def meet1(t,u):   # his hand. his sword
    q=t-MT; cut(0,t,rch,MT-.30,MT,.18)
    if q<0: battle_(t,'bers10',lit=1.4,lr=40,cx=0,cy=-23,gold=.4,gr=30); rch(t); wings10(t,1.,.9,.1,1.05); me(t,GIVE,*AQ,0,pi,.5,wind=1.8,angry=.5,wide=.3); goldeyes(1.2); setm(MK,k=1.06); orb10(t,V(fist(KA))+V((0,.9,0)),.55)
    else: meeting(t); wings10(t,1.,1.,.1,1.05); helix(t,MC,ez(0,.2,q),3.6,9.); hit(t,MT,tuple(MC),(1,.70,.30),13,1.7,(1,1,.95)); orb10(t,MC,1.3*ez(0,.3,q)); [shock(R_,t,MT+.06*i,(0,-23.6,.4),52+10*i,.9) for i,R_ in enumerate((R2,RR[0],R3,RR[1]))]; SG.burst(t,MT,tuple(MC),16,6,.15,100); SRD.burst(t,MT,tuple(MC),16,6,.14,90); FL(MT,(1,.97,.9),.95,.10)(t)
    k=ez(0,.18,q); shoot(V((-13.5,-24.5,3.2)).lerp(V((-10.8,-25.0,2.6)),k),(0,-23.6,4.8),lerp(20,21.5,k),hand=1.+5*(0<q<.4)); lights(tuple(MC),2.,1,**OS_)
HT['meet']=(MT,'black',6); HT['meetb']=(MT+6/FPS,'gold',4); HT['meetc']=(MT+10/FPS,'crimson',4); BEATS+=[(MT,.30),(MT+.3,.12)]; MA_('meet',MT)
@sh(M2)
def meet2(t,u):   # round each other, like two animals of the same kind
    q=t-M2; meeting(t); wings10(TCL(t),1.,1.,.1,1.05); helix(t,MC,1.,4.6,12.); orb10(t,MC,1.5); garcs(t,tuple(MC-V((0,0,2))),2.6,4.5,7,.06); rarcs(t,tuple(MC-V((0,0,2))),3.0,5,6,.07); e=soft(u); r_=12.4+2.1*e; a=lerp(-1.25,.95,e); shoot((sin(a)*r_,-23.6-cos(a)*r_,2.6+2.8*e),(0,-23.6,5.0),21,hand=1.2); lights(tuple(MC),1.9,1,**OS_); d2('warp',tuple(MC),kind='swirl',r=13+3*u,k=.55); d2('warp',tuple(MC),kind='pinch',r=8,k=.6+.2*sin(t*9)); [d2('warp',tuple(MC),kind='ring',r=20*((t*.9+i/3)%1),k=.8*(1-((t*.9+i/3)%1))) for i in range(3)]; MST.rise(t,(0,-23.6,0),9,13,.05,.35,1.3); d2('flare',tuple(MC),r=4+sin(t*29),k=.8,col=(1,.72,.36))
MA_('distort',M2)
@sh(M3)
def meet3(t,u):   # the colour goes first. then the sound. then the stones forget to fall
    q=t-FZ; dr=DRN(t); P_=meeting(t); wings10(TCL(t),1.,1.,.1,1.05); helix(t,MC,1.-.35*dr,4.6,12.,1-.6*dr); orb10(t,MC,1.6); RKM.hang(TCL(t),(0,-23.6,.5),19,15,.42,1.,110,6.); e=soft(u); shoot(sway((13.,-29.5,1.9),(11.,-33.,2.3),e),sway((.3,-23.,6.2),(.3,-22.5,8.2),e),19,hand=.9*(1-dr)+.15); lights(tuple(MC),2.2,1,**OS_); d2('grade',mode='drain',k=dr); 0<=q<.5 and d2('warp',tuple(MC),kind='ring',r=40*q/.5,k=1.2*(1-q/.5)); d2('warp',(0,-60,34),kind='swirl',r=60,k=.5*ss(t,M3,M4)); FL(FZ,(1,1,1),.55,.12)(t)
MA_('freeze',FZ); HT['freeze']=(FZ,'white',3); MA_('bend',M3+.1)
@sh(M4)
def meet4(t,u):   # written rings, one way gold, the other way red, over everything there is
    q=t-M4; dr=DRN(t); meeting(t); helix(t,MC,.8,5.,13.,.5); orb10(t,MC,1.5); e=soft(u); shoot(crv(((14,-60,26),(10,-52,38),(2,-46,50)),e),(0,-20+4*e,2),19.5,roll=.3*(e-.5),hand=.35); lights(tuple(MC),2.6,1,**OS_); d2('grade',mode='drain',k=dr*.9)
    for i in range(6):
        x=(t-M4+.35-.28*i)/2.6
        if 0<x<1: SRG[i].set(t,(0,-23.6,.5+.5*i+5.*x*(1 if i%2 else 0)),max(1.,92*x**1.15),(t*.5 if i%2==0 else -t*.5),1.2,.95*(1-x)**.7*ss(x,0,.08),flat=True)
    [shock(R_,t,M4+.05+.45*i,(0,-23.6,.5),95,1.5) for i,R_ in enumerate((R2,RR[0],R3,RR[1]))]; d2('warp',tuple(MC),kind='swirl',r=46,k=.45); [d2('warp',tuple(MC),kind='ring',r=70*((q*.55+i/2)%1),k=.8*(1-((q*.55+i/2)%1))) for i in(0,1)]; MST.rise(TCL(t),(0,-23.6,0),30,20,.10,.10,1.3); d2('rays',tuple(MC),k=.9,col=(1,.72,.40))
MA_('rings',M4); BEATS.append((M4,.05))
@sh(M5)
def meet5(t,u):   # what comes out of it belongs to neither
    q=t-M5; dr=DRN(t); meeting(t,wide=.9); r_=1.0+2.3*ez(0,1.3,q,2.); orb10(t,MC,r_); helix(t,MC,1.-.4*ss(q,.6,1.4),4.2,10.,1.4); [ (SOR[i].set(t,MC,(3.6,5.2,7.)[i]*ez(.2,1.2,q),0,1.2,(.9,.7,.5)[i]*ss(q,.2,.8)),setattr(SOR[i].o,'rotation_euler',(RZ(t*(.7,-.5,.35)[i])@RX(.9*(i-1)+.4*sin(t*.8+i))).to_euler())) for i in range(3)]; e=soft(u); a=lerp(2.05,.9,e); shoot((sin(a)*12.6,-23.6-cos(a)*12.6,2.6+1.2*e),(0,-23.6,5.0),21.5,hand=.6); lights(tuple(MC),1.7,1,**OS_); garcs(t,tuple(MC-V((0,0,3))),r_*1.1,6,8,.06); rarcs(t,tuple(MC-V((0,0,3))),r_*1.25,6,6,.06); d2('grade',mode='drain',k=dr*.8); d2('warp',tuple(MC),kind='pinch',r=r_*3.4,k=.9); d2('glow',tuple(MC),r=r_*3.,k=.5,col=(1,.60,.22)); FRB.hang(t,tuple(MC-V((0,0,4))),8,9,.16,ss(q,.1,.9),60,3.4); FRG.hang(t*1.1,tuple(MC-V((0,0,4))),7.5,9,.11,ss(q,.1,.9),70,3.2); MST.rise(t,(0,-23.6,0),9,13,.05,.30,1.4)
MA_('formsphere',M5+.1)
@sh(M6)
def meet6(t,u):   # for one breath it is very small
    q=t-M6; k=ei(0,1,u,2.); meeting(t,wide=.2,angry=.7); r_=3.3*(1-.80*ss(u,.05,.9)); orb10(t,MC,r_); origin10(t,MC,1.,1.5*(1-.6*k),3,1.,1.,pi/2); a=V(fist(KA)); e=soft(u); shoot(V((9.6,-18.6,3.4)).lerp(V((6.6,-20.0,4.0)),e),V((-.2,-24.9,4.9)),24,hand=.5+1.5*k); lights(tuple(head(KA)),.8,1,**OS_); d2('warp',tuple(MC),kind='pinch',r=9,k=1.3*k); d2('lines',tuple(MC),k=.9*k,col=(1,.80,.44)); FRG.hang(t,tuple(MC-V((0,0,3))),7*(1-.8*k)+.8,7,.10,1.,70,1.); d2('flash',k=.5*ss(u,.92,1.),col=(.02,.01,.01)); d2('glow',tuple(MC),r=5,k=.6+.4*k,col=(1,.66,.28))
MA_('implode',M6)
# ---------------------------------------------------------------- and he lets it go
BU=S_('@burst'); BUR=BU+.12; BU2=ap('@burst',.32); CSH=ap('@burst',.60); BU3=CSH-.18; CRP=V((3.0,41.5,5.2))
def flung(t,**k): e=ei(BUR,CSH,t,.82); p=V((*RC1,0)).lerp(V((CRP.x,CRP.y-1.6,4.4)),e); z=p.z+3.4*sin(pi*e); return rz(t,track(t,[(BUR,PRS),(BUR+.12,'gut','x'),(BUR+.6,'fly'),(9e9,'fly')]),p.x,p.y,z,0.,am=.6,pitch=-.35*bump(e,0,.2,.7,1.)-.10,marks=6*(1-e)+1.6,hot=1-.6*e,glow=1.2-.4*e,wind=-1.2,wide=1.,open=.8,angry=.3,blink=0,sw=dict(dl=tuple(V(PRD).lerp(V((.4,-.5,-.75)),ss(t,BUR,BUR+.25))),b=1.,g=1.2*(1-.5*e)))
def after(t,**k): q=t-BUR; return battle_(t,**{**dict(a='orig10',b='war10',k=.8*ss(q,.6,3.),lit=1.6*math.exp(-q*.5),lr=80*ez(0,.8,q),cx=0,cy=-23.6,gold=.95*(1-.5*ss(q,1.,3.5)),gr=90,scar=(0,-22,.045,1,64*ei(BUR,CSH,t,.8),2.*math.exp(-q*.35),3.0),bend=.9*(1-ss(q,0,1.2)),dg=.8*(1-ss(q,.4,2.4)),tc=TCL(FZ)+max(0,q)*.6,bolt=0.,moon=ss(q,.5,2.)),**k})
def pushing(t,**f): q=t-BUR; me(t,track(q,[(-.1,GIVE),(.0,GIVE),(.06,B(t=(.24,0,.62),h=(-.12,0,-.52),l=(-.45,.45,0),r=(1.60,.0,0),el=.55,er=.0,a=(.80,.10),b=(-.80,.12),ka=.75,kb=.08,z=-.38),'x'),(9,B(t=(.18,0,.5),h=(-.08,0,-.42),l=(-.35,.42,0),r=(1.55,.02,0),el=.5,er=.03,a=(.70,.10),b=(-.70,.12),ka=.6,kb=.10,z=-.32))]),AQ[0],AQ[1]-.7*ez(0,.3,q),0,pi,.6,wind=2.*math.exp(-max(0,q)*1.2)+.2,**{**dict(angry=.75,open=.6),**f}); goldeyes(1.2); setm(MK,k=1.06,al=1.)
@sh(BU)
def burst1(t,u):   # not an explosion. a decision
    q=t-BUR; after(t); flung(t); pushing(t); aura10(t,.9,1.,3); k=max(0,q); p=V((0,-23.6,4.6)); e=RZT.location; L=max(2.,e.y+23.6)
    if q>0: rx_=(pi/2,0,pi); BG.set(t,(0,-24.4,4.6),(1.9*(1-ss(q,.35,.9)),1.9*(1-ss(q,.35,.9)),L+3),.95,(-pi/2,0,0)); B2.set(t,(0,-24.4,4.6),(.8*(1-ss(q,.3,.8)),.8*(1-ss(q,.3,.8)),L+3),1.,(-pi/2,0,0)); s=np.linspace(0,1,40); RBK.set([[(cos(j*2.1+x*16-t*14)*(2.0+.8*x),-24+x*L,4.6+sin(j*2.1+x*16-t*14)*(2.0+.8*x)) for x in s] for j in range(6)],.42*(1-ss(q,.4,.9)),t=t); RCR.set([[(cos(j*2.1+1+x*16-t*14)*(2.4+.9*x),-24+x*L,4.6+sin(j*2.1+1+x*16-t*14)*(2.4+.9*x)) for x in s] for j in range(6)],.22*(1-ss(q,.4,.9)),t=t); hit(t,BUR,tuple(p),(1,.76,.36),13,1.7,(1,1,.95)); [SOR[i].set(t,(0,-22.5+3.4*i,4.6),(3.2+2.2*i)*ez(0,.25,q),t*(3,-2.4,2,-1.6)[i],1.2,.95*(1-ss(q,.35,.8)),face=0) for i in range(4)]; rings10(t,BUR,(0,-23.6,0),80,3,.14,1.8); SG.burst(t,BUR,tuple(p),17,7,.16,110,dirn=(0,1.2,0)); P2.blast(t,BUR,(0,-24,0),18,1.4,.4,26,cols=GDUST); FL(BUR,(1,.97,.88),.95,.10)(t); d2('rays',tuple(p),k=1.3*(1-ss(q,.4,1.)),col=(1,.78,.40)); d2('blur',tuple(p),k=.6*(1-ss(q,.1,.6)))
    shoot(V((-4.6,-34.6,3.0)).lerp(V((-5.6,-37.,3.6)),soft(u)),(0,-14,5.2),21,hand=1.+6*(0<q<.5)); lights((0,-26,4.4),1.4,-1,**OS_)
HT['burst']=(BUR,'gold',4); HT['burstb']=(BUR+4/FPS,'black',4); BEATS+=[(BUR,.34),(BUR+.3,.14)]; MA_('burst',BUR)
@sh(BU2)
def burst2(t,u):   # the whole length of the plain
    after(t); flung(t); p=RZT.location; pushing(t); shoot((-13.5,p.y-3.0,2.0),(.4,p.y+1.,p.z*.75+4.),19.5,hand=1.8); lights((p.x,p.y,p.z+5),2.,1,**OS_); s=np.linspace(0,1,40); RGO.set([[(cos(j*1.7+x*9-t*12)*(2.6*(1-x*.5)),p.y-x*18,p.z+4.4+sin(j*1.7+x*9-t*12)*(2.6*(1-x*.5))) for x in s] for j in range(9)],.24*(1-s)[None],t=t); RBK.set([[(cos(j*1.7+.8+x*9-t*12)*(3.*(1-x*.5)),p.y-x*18,p.z+4.4+sin(j*1.7+.8+x*9-t*12)*(3.*(1-x*.5))) for x in s] for j in range(6)],.42*(1-s)[None],t=t); P2.blast(t,BU2-.2,(0,p.y-8,0),12,1.2,.6,26); RKM.burst(t,BU2-.15,(0,p.y-7,.3),11,17,.5,90); d2('speed',k=1.2,ang=.05,col=(1,.76,.40)); d2('blur',(p.x,p.y,p.z+4),k=.35)
@sh(BU3)
def crash(t,u):   # a mountain stops him
    q=t-CSH; after(t); (flung(t) if q<0 else fallen10(t)); pushing(t); c=CRP; e=soft(u); shoot((-11.5+1.*e,19.5,3.4+1.*e),(2.4,42,8.6),19.5,hand=1.+6*(0<q<.5)); lights((3,36,8),2.4,1,**OS_)
    if q>0: hit(t,CSH,tuple(c),(1,.72,.34),13,1.5,(1,1,.95)); RKM.burst(t,CSH,tuple(c),16,15,1.1,120,dirn=(0,-.5,.2)); S1.burst(t,CSH,tuple(c),13,14,.5,90,dirn=(0,-.5,.2)); S2.burst(t,CSH+.08,(c.x,c.y+2,14),8,14,.9,70); P2.blast(t,CSH,(c.x,c.y-3,0),20,1.8,.9,26); PD.blast(t,CSH+.05,tuple(c),16,2.,1.,26); shock(R2,t,CSH,(c.x,c.y-1,c.z),20,.6,(RX(pi/2)).to_euler()); shock(R1,t,CSH+.05,(c.x,c.y-4,.4),44,1.); FL(CSH,(1,.92,.8),.7,.09)(t); d2('crackring',tuple(c),r=12,k=1-ss(q,.5,1.),col=(1,.62,.24))
def fallen10(t,up=0.,**f): q=t-CSH; rz(t,track(t,[(CSH,'limp'),(CSH+.35,'limp'),(CSH+.75,RKN,'i'),(9e9,RKN)]),CRP.x,CRP.y-1.8-1.6*ss(q,.3,.8),4.4*(1-ei(.25,.72,q,2.)),0.,am=.6,marks=1.2,hot=.25*math.exp(-q),glow=.6,wind=.3,**{**dict(sad=.3,blink=1),**f}); stuck((CRP.x-5.2,CRP.y-5.4,0),.5,0.,1.1,.18)
HT['crash']=(CSH,'fire',4); BEATS+=[(CSH,.30),(CSH+.35,.10)]; MA_('crash',CSH)
SI=S_('@silence')
@sh(SI)
def silence(t,u):   # the stones remember, one by one, how to fall
    q=t-SI; after(t,a='hush10',b='war10',k=.35,lit=.5,tc=TCL(FZ)+1.6+q*.7); fallen10(t); pushing(t,open=.2,angry=.3,wide=.5); c=TCL(FZ)+1.; u_=RKS.u; f=np.clip(q*1.1-u_[:,5]*.9,0,2.); a=u_[:,0]*2*pi+c*.5*(1.3-u_[:,2]*.8); R=12+22*u_[:,2]**.8; z=np.maximum(.2,(2.+24*u_[:,3])-14*f*f); RKS.set(np.stack([np.cos(a)*R,-23.6+np.sin(a)*R,z],1),1.35*(.35+1.35*u_[:,6]**2.2)*(np.abs((a+1.19+pi)%(2*pi)-pi)>.5),c*(u_[:,5:8]-.5)*1.7+u_[:,1:4]*6+f[:,None]*2); e=soft(u); shoot(sway((9.5,-46,12.5),(8.,-43.5,10.),e),(0,-8,5.4),21,hand=.3); lights((0,-27,4.4),1.4,1,**OS_); ash(t,(0,-24,0),24,1.4); PD.set([(3+7*sin(i*2.4),38+4*cos(i*1.7),1+13*((i*.37+t*.10)%1)) for i in range(24)],[1.3+1.6*((i*.31)%1) for i in range(24)],[.45+.5*((i*.37+t*.10)%1) for i in range(24)]); d2('vignette',k=.5)
MA_('still',SI)
# ================================================================ 6. the king has been watching
WA=S_('@watch'); PJP=(0.,TY-20.,17.5)
def watching(t,k=1.,gold=1.,f0=0.,near=50.,v=KLEAN,**h):   # a window of light in front of the throne
    hall_10(t,'last10','eye10',.35,lit=.6,lr=60,near=near,win=.9,fire=.8,**h); project(t,PJP,7.2,0.,(t-WA)*.75+f0,k,gold)
@sh(WA)
def watch(t,u):   # he saw all of it
    q=t-WA; watching(t,min(1.,.4+q*3)); king(t,SITK1,glow=1.3,wide=.3); e=soft(u); shoot(sway((7.2,TY-41,7.8),(5.4,TY-37.5,9.0),e),sway((0,TY-14,15.),(0,TY-10,15.6),e),21.5,hand=.4); lights((0,TY-2,TZ+7),2.2,1,k=(1,.70,.42),r=(1,.20,.08),re=2.); d2('embers',n=14,col=(1,.40,.13),k=.9); d2('vignette',k=.6)
MA_('project',WA)
@sh(S_('v3')-.12)
def v3s(t,u):   # and for the first time in this story his face does something he did not decide
    q=t-S_('v3'); watching(t,.9); k=ss(q,.0,.9); king(t,track(q,[(0,SITK1),(1.6,B(t=(.18,0,0),h=(.02,0,0),l=(.62,.40,0),r=(.62,.40,0),el=.85,er=.85,a=(1.50,.22),b=(1.50,.22),ka=1.45,kb=1.45)),(9,B(t=(.18,0,0),h=(.02,0,0),l=(.62,.40,0),r=(.62,.40,0),el=.85,er=.85,a=(1.50,.22),b=(1.50,.22),ka=1.45,kb=1.45))]),glow=1.4); PRJ.hide_render=True; SINF[3].o.hide_render=True; say(VK,t,'v3',angry=.35*(1-k),wide=.75*k,sad=.25*k,lit=1); cu(VK,u,-.24,-.12,5.2,40,-.35,4.55); lights(head(VK),2.0,-1,k=(1,.80,.48),r=(1,.20,.08),re=1.5); d2('glow',tuple(head(VK)+V((0,-5,1))),r=12,k=.18+.05*sin(t*7),col=(1,.66,.26)); d2('embers',n=12,col=(1,.42,.14),k=.8)
ST_=S_('@stand')
def ended(t,**k): return battle_(t,**{**dict(a='hush10',b='war10',k=.4,lit=.5,lr=60,cx=0,cy=-23.6,gold=.45,gr=90,scar=(0,-22,.045,1,64,.55,3.0),bolt=.4,tc=TCL(FZ)+3+(t-ST_)*.8),**k})
STD=B(t=(.14,0,.06),h=(.20,0,-.04),l=(.14,.36,0),r=(.24,.34,0),el=.30,er=.22,a=(.14,.13),b=(-.12,.13),ka=.1)
def rend(t,**k): q=t-ST_; return rz(t,track(q,[(0,RKN),(.35,RKN),(1.35,B(t=(.40,0,.1),h=(.15,0,0),l=(.4,.4,0),r=(1.3,.2,0),el=.6,er=.5,a=(.6,.14),b=(-.25,.14),ka=.7,kb=.3,z=-.35)),(2.3,STD),(9e9,STD)]),CRP.x,CRP.y-5.6,0,0.,am=1.2,marks=1.3,hot=.12,glow=.75,wind=.25,**{**dict(angry=.3,sad=.4,wide=.3),**k})
@sh(ST_)
def stand(t,u):   # he gets up, because he always has. the point of his sword does not
    q=t-ST_; ended(t); rend(t,sw=dict(dl=tuple(V((.05,-.80,-.55)).lerp(V((.12,-.30,-.95)),ss(q,1.2,2.2))),b=0.,g=.7)); RKM.burst(t,ST_-.8,(CRP.x,CRP.y-3,3),6,14,.6,70); PD.set([(CRP.x+8*sin(i*2.4),CRP.y-1+3*cos(i*1.7),.5+11*((i*.37+t*.08)%1)) for i in range(24)],[1.2+1.4*((i*.31)%1) for i in range(24)],[.5+.46*((i*.37+t*.08)%1) for i in range(24)]); ash(t,(3,34,0),13); e=soft(u); shoot(sway((CRP.x+4.6,CRP.y-21,4.6),(CRP.x+3.2,CRP.y-19.4,4.8),e),(CRP.x-.2,CRP.y-5,5.4),22,hand=.45); lights((CRP.x,CRP.y-6,7),1.6,1,**IS); d2('embers',n=14,col=(1,.40,.13),k=.9)
MA_('rise2',ST_+.5)
@sh(S_('r6')-.12)
def r6s(t,u): ended(t); rend(t,sw=dict(dl=(.12,-.30,-.95),g=.7)); say(RZT,t,'r6',sad=.65,wide=.65,angry=.05,lit=1); cu(RZT,u,.30,.18,5.4,40,-.45,4.7); lights(head(RZT),1.25,1,k=(1,.84,.68),r=(1,.36,.14),re=1.7); ash(t,(3,34,0),12); d2('embers',n=12,col=(1,.44,.15),k=.8)
K4=S_('k4'); K4B=K4+1.35
def alone(t,v='stand',yaw=0.,g=.5,**f): me(t,v,AQ[0],AQ[1]-3,0,yaw,1.,**f); goldeyes(1.); setm(MK,k=1.06,al=.55+.15*sin(t*2.3)); aura10(t,.30*g,1.,1)
@sh(K4-.14)
def k4a(t,u):   # toward the one who can still hear him
    ended(t,a='abyss10',b='hush10',k=.5); alone(t,track(t,[(K4-.3,HANDS),(K4+.5,LOOKB*0+PO['stand']),(9e9,'stand')]),0.,angry=.35,sad=.25); say(KA,t,'k4',angry=.4,sad=.3,wide=.15); cu(KA,u,.34,.22,5.0,40,-.12,4.45); lights(head(KA),.66,1,**OS_); ash(t,(0,-30,0),12)
@sh(K4B)
def k4b(t,u):   # the fortress on the horizon, and something in it that listens
    ended(t,a='abyss10',b='hush10',k=.25,glyph=1.); q=t-K4B; alone(t,track(q,[(0,'stand'),(.8,B(t=(.06,0,0),h=(-.12,0,0),l=(.45,.50,0),r=(.45,.50,0),el=.55,er=.55,a=(.10,.10),b=(-.10,.10))),(9,B(t=(.06,0,0),h=(-.12,0,0),l=(.45,.50,0),r=(.45,.50,0),el=.55,er=.55,a=(.10,.10),b=(-.10,.10)))]),0.,wind=.7); say(KA,t,'k4',angry=.6); e=soft(u); shoot(sway((2.0,AQ[1]+7.5,2.8),(1.6,AQ[1]+9.4,3.3),e),(-.4,AQ[1]-30,10.4),21,hand=.4); lights((0,AQ[1]-3,4.4),1.,1,**OS_); d2('rays',(0,-560,225),k=.7,col=(1,.22,.08)); [d2('flare',(s*26,-560,158),r=16*ss(q,.6,1.4),k=.9*ss(q,.6,1.4),col=(1,.16,.05)) for s in(-1,1)]; d2('embers',n=14,col=(1,.36,.11),k=.9)
SAD=B(t=(.10,0,0),h=(.10,0,.03),l=(.62,.40,0),r=(.62,.40,0),el=.72,er=.72,a=(1.50,.22),b=(1.50,.22),ka=1.45,kb=1.45)
@sh(S_('v4')-.12)
def v4(t,u): hall_10(t,'last10',lit=.6,lr=60,near=60.,win=.7,fire=.75); king(t,SAD,glow=1.25,crown=.9); say(VK,t,'v4',angry=.10,sad=.40,lit=1); c=head(VK); e=soft(u); shoot(sway((2.6,TY-24,TZ+4.5),(1.9,TY-17.5,TZ+6.6),e),(0,c.y,c.z-.6),lerp(25,27,e),hand=.35); lights(c,2.0,1,**IS); d2('embers',n=12,col=(1,.34,.10),k=.8); d2('vignette',k=.55)
@sh(S_('v5')-.50)
def v5(t,u):   # closer, because he lowers his voice
    hall_10(t,'last10',lit=.6,lr=60,near=60.,win=.7,fire=.75); king(t,SAD,glow=1.35,crown=.9); say(VK,t,'v5',angry=.45*ss(u,.1,.4),sad=.30,lit=1); cu(VK,u,.20,.04,6.3,40,-.25,4.5,d1=4.0); lights(head(VK),2.0,1,**IS); d2('embers',n=12,col=(1,.34,.10),k=.8); d2('vignette',k=.6)
@sh(S_('k5')-.14)
def k5(t,u): ended(t,a='abyss10',b='hush10',k=.5); alone(t,track(t,[(S_('k5')-.2,'stand'),(S_('k5')+1.8,WARY),(9e9,WARY)]),0.,g=.8); say(KA,t,'k5',wide=.5,sad=.45); cu(KA,u,-.30,-.20,4.6,42,-.05,4.5); lights(head(KA),.64,-1,**OS_); ash(t,(0,-30,0),10)
@sh(S_('v6')-.42)
def v6(t,u):   # he does not look at anybody when he says it
    q=t-S_('v6'); hall_10(t,'last10',lit=.45,lr=60,near=60.,win=.55,fire=.6); king(t,track(q,[(-.4,SAD),(.7,B(t=(-.06,0,0),h=(-.42,0,.06),l=(.62,.40,0),r=(.62,.40,0),el=.72,er=.72,a=(1.50,.22),b=(1.50,.22),ka=1.45,kb=1.45)),(9,B(t=(-.06,0,0),h=(-.42,0,.06),l=(.62,.40,0),r=(.62,.40,0),el=.72,er=.72,a=(1.50,.22),b=(1.50,.22),ka=1.45,kb=1.45))]),glow=1.3,crown=.9); say(VK,t,'v6',sad=.45,wide=.5,lit=1); cu(VK,u,-.42,-.30,5.4,38,1.0,4.5); lights(head(VK)+V((0,0,.5)),2.0,-1,k=(1,.80,.66),r=(1,.22,.08),re=1.6); d2('embers',n=12,col=(1,.42,.14),k=.8); d2('vignette',k=.6)
QS=S_('@question'); QS2=ap('@question',.50)
@sh(QS)
def quest1(t,u):   # everything he was told, and one hand
    q=t-QS; ended(t,a='abyss10',b='orig10',k=.35,gold=.6); alone(t,track(q,[(0,'stand'),(1.2,HANDS),(9,HANDS)]),0.,g=1.,sad=.4,wide=.3); p=OB(); orb10(t,p,.24*ss(q,.9,1.8)*(.9+.1*sin(t*5))); q>.9 and origin10(t,p,ss(q,.9,2.),.19,2,.35,1.,0.); e=soft(u); shoot(sway((5.2,AQ[1]-12.7,2.8),(3.8,AQ[1]-11.6,3.1),e),(.3,AQ[1]-2.6,4.0),24,hand=.35); lights((0,AQ[1]-3,4.4),1.1,1,**OS_); ash(t,(0,-30,0),13); d2('vignette',k=.5)
SVN=[(sin(a)*15.5,-78+3*cos(a*2),17+cos(a)*15.5) for a in[(i-3)*.56 for i in range(7)]]
@sh(QS2)
def quest2(t,u):   # seven lights over the abyss, and one after the other they turn out to be something else
    q=t-QS2; L_=(S_('n5')-S_('n5')+ap('@question',1.)-QS2); ended(t,a='abyss10',glyph=.35,moon=.6,gold=.4); alone(t,LOOKU,0.,g=.8,wind=.5); e=soft(u); shoot(sway((1.4,AQ[1]+9.5,2.2),(.6,AQ[1]+12.,3.),e),(0,AQ[1]-30,14.5),20,hand=.3); lights((0,AQ[1]-3,4.4),1.,1,**OS_)
    for i,p in enumerate(SVN): off=ss(q,.7+.26*i,.95+.26*i); SEV[i].set(t,p,4.6*(1+.03*sin(t*2+i)),t*.1*(1 if i%2 else -1),1.2-1.2*off*0,.9*(1-.88*off),face=pi); d2('glow',p,r=8,k=.34*(1-off),col=(1,.80,.46)); 0<q-(.95+.26*i)<.3 and d2('flare',p,r=6,k=.8*(1-(q-.95-.26*i)/.3),col=(1,.20,.08))
    d2('embers',n=12,col=(1,.40,.14),k=.8); d2('vignette',k=.55)
[MA_('seven%d'%i,QS2+.82+.26*i) for i in range(7)]
SB=S_('@symbol'); BKO=S_('@black'); SBT=SB+1.15
@sh(SB)
def symbol(t,u):   # older than his throne. older than the one who gave it to him
    q=t-SB; g=ss(q,1.15,2.5); k=ez(.15,.9,q,2.); hall_10(t,'last10','orig10',.30*g,lit=.9,lr=60,near=58.,win=.45*(1-g),fire=.7); king(t,SAD,glow=1.1,crown=.8); face(VK,t,angry=.2,lit=1); [setm(SCR.m,col=mix((1,.045,.008),(1,.56,.14),g),core=mix((1,.30,.06),(1,.92,.70),g))]; SCR.set(t,(0,TY+3.0,TZ+19.5),17.*(.86+.14*k),t*.05,1.25*k,.95,face=0.); e=soft(u); shoot(sway((0,TY-34,8.5),(0,TY-29.5,10.),e),(0,TY,TZ+12.5),21,hand=.3); lights((0,TY-2,TZ+7),1.2,1,k=mix((1,.62,.50),(1,.84,.54),g),r=mix((1,.18,.07),(1,.70,.28),g),re=2.4); rim((0,TY+11,TZ+22),(0,TY-2,TZ+8),14000,mix((1,.16,.06),(1,.66,.24),g)); FRB.hang(t,(0,TY-1,TZ+2),19,32,.34,g,60,8.); MST.rise(t,(0,TY-2,TZ-6),17,34,.09*g+.001,.09,1.4); q_=np.linspace(0,1,40); RBK.set([[(cos(j*pi/6+x*2.2+t*.4)*(9+9*x),TY+1.5,TZ+19.5+sin(j*pi/6+x*2.2+t*.4)*(9+9*x)) for x in q_] for j in range(12)],.55*g*(np.sin(pi*q_)**.6)[None],t=t); d2('rays',(0,TY+2,TZ+19.5),k=.5*k+.5*g,col=mix((1,.20,.06),(1,.70,.30),g)); d2('glow',(0,TY+2,TZ+19.5),r=24,k=.30*k,col=mix((1,.14,.04),(1,.62,.22),g)); 0<=t-SBT<.6 and d2('warp',(0,TY+2,TZ+19.5),kind='ring',r=34*(t-SBT)/.6,k=.8*(1-(t-SBT)/.6)); d2('vignette',k=.55); d2('fade',k=ss(t,BKO-.10,BKO))
MA_('symbol',SB+.2); MA_('symgold',SBT)
@sh(BKO)
def black(t,u): hall_10(t,'dark9',fire=0.,run=0.,win=0.); shoot((0,0,30),(0,0,60),30); d2('fade',k=1.)
EDT=S_('@end')
@sh(EDT)
def endcard(t,u):   # the plain, and what is left hanging over it
    e=soft(u); battle_(t,'abyss10','orig10',.35,lit=.5,lr=60,cy=-24,gold=.7,gr=90,dg=.5,glyph=.7); shoot(sway((0,-26,8),(0,-31,10),e),(0,-120,28),21,hand=.25); lights((0,-30,4),.5,1,**OS_); ash(t,(0,-44,0),20); MST.rise(t,(0,-50,0),20,20,.05,.10,1.)
END=T['end'][1] if hasattr(T['end'],'__len__') else T['end']
