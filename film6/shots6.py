# every shot of Episode 2, in order. read by film6.py
def stand_se(t,v=None,yaw=0.,y=None,**f):   # Seraphiel on the top step
    s=SE['sc']; pose(SE,alive(v if v is not None else B(t=(.02,0,0),h=(.03,0,0),l=(.10,.24,0),r=(.10,.24,0),el=.25,er=.25,a=(.03,.06),b=(-.03,.06)),t,SE,.5)); put(SE,SEAT[0],(SEAT[1]-3.4) if y is None else y,7.95,yaw=yaw,sc=s); face(SE,t,**f); [w.set(SE,t,.78,.10+.05*sin(t*1.4+i),0,.10,1.4,ruffle=.6) for i,w in enumerate(WSE)]
SOH=(0.,40.5)
def kneeler(t,h=.35,**f): v=KNE.copy(); v[0]=.34; v[3]=h; pose(SO,alive(v,t,SO,.8)); put(SO,*SOH,0,yaw=pi,sc=SO['sc']); face(SO,t,**f); wings(t,.10,-.30,.0)
def opened(k): a,b=MV['doors']; a.rotation_euler=(0,0,-1.45*k); b.rotation_euler=(0,0,1.45*k)
def seven_(t,k=1.): hall_.__call__   # (kept: the signs are lit by hall_ itself)
# ================================================================ 1. heaven
he=S_('@heaven')
def isles_(t):
    [setattr(o.location,'z',z+1.6*sin(t*.5+i*1.7)) for o,z,i in MV['isles']]; [setattr(o.location,'z',z+.9*sin(t*.55+i*1.3)) for o,z,i in MV['h6']]; setm(MV['fallw'],t=t); [setattr(o,'rotation_euler',(.10*sin(t*.3+i),.08*cos(t*.27+i*2),t*(.10+.05*i)*(-1)**i)) for i,o in enumerate(MV['hring'])]
@sh(0.)
def hv1(t,u):   # islands drift, water falls into the clouds
    show('heaven'); mood(t,'heav'); isles_(t); birds(t,(-10,60,30),18); e=soft(u); [SEV[k].set(t,(-24+8*i,104,27+5*sin(i*1.1+t*.6)),3.0,t*.2*(-1)**i,1.2,.75) for i,k in enumerate(ORDER)]; d2('rays',(120,500,300),k=.8,col=(1,.90,.66)); d2('petals',n=14,col=(1,.95,.82),k=.6); d2('flare',(170,560,250),r=60,k=.5,col=(1,.88,.6)); shoot(V((-30,-66,40)).lerp(V((-10,-18,25)),e),V((10,200,34)).lerp(V((8,190,38)),e),24,hand=.5); lights((0,60,20),.1)
@sh(he+2.05)
def hv2(t,u):   # between the temples, along the falling water
    show('heaven'); mood(t,'heav'); isles_(t); e=soft(u); birds(t,(8,128,34),12,7); d2('rays',(120,500,300),k=.9,col=(1,.90,.66)); d2('petals',n=20,col=(1,.96,.86),k=.9); d2('steam',(0,83,-6),r=8,k=.3) if 0 else None; shoot(V((-17,62,3)).lerp(V((-9,84,15)),e),V((0,110,8)).lerp(V((14,240,58)),e),23,roll=.05*(1-u),hand=.5); lights((0,90,10),.1)
@sh(he+3.75)
def hv3(t,u):   # the hall, the seven signs, someone standing before them
    q=t-he-3.75; hall_(t,'hall',lit_=2.2,sh=.20); stand_se(t,yaw=pi-.0); kneeler(t,.4); e=soft(u); shoot(V((-4.5,6,3.4)).lerp(V((-2.6,21,4.8)),e),V((0,58,19)).lerp(V((0,58,16.5)),e),22,hand=.4); lights(head(SE),1.6,1,(1,.86,.60),(.8,.88,1),1.8); MG.rise(t,(0,40,0),16,26,.07,.05,1)
@sh(S_('s1')-.18)
def s1(t,u): hall_(t,'hall',lit_=2.2,sh=.14); stand_se(t,B(t=(.02,0,0),h=(-.14,0,.10),l=(.10,.24,0),r=(.10,.24,0),el=.25,er=.25,a=(.03,.06),b=(-.03,.06)),yaw=pi); say(SE,t,'s1',sad=.15,angry=.1); bpy.data.objects['Throne'].hide_render=True; cu(SE,u,-.42,-.30,4.8,42,-.15,4.60); lights(head(SE),1.35,1,(1,.84,.54),(.70,.80,1),1.8); MG.rise(t,(0,58,8),6,14,.05,.1,1)
@sh(S_('o1')-.25)
def o1(t,u): hall_(t,'hall',lit_=0,sh=.18); q=t-S_('o1'); kneeler(t,.20-.45*ss(q,0,.35)); say(SO,t,'o1',wide=.35,sad=.35); stand_se(t,yaw=pi); shoot(V((2.4-.5*u,47.2,4.1)),V((.05,40.5,4.0)),33,hand=.5); lights(head(SO),.95,1,(1,.88,.66),(.75,.84,1),1.6); MG.rise(t,(0,40,0),9,12,.05,.06,1)
tu=S_('@turn')
@sh(tu)
def turn_(t,u):   # he takes his time
    q=t-tu; hall_(t,'hall',lit_=2.2,sh=.18); k=ss(q,.10,1.55); v=B(t=(.02,0,.22*sin(pi*k)),h=(.03,0,.55*sin(pi*min(1,k*1.25))),l=(.10,.24,0),r=(.10,.24,0),el=.25,er=.25,a=(.03+.12*sin(pi*k),.06),b=(-.03-.10*sin(pi*k),.06)); stand_se(t,v,yaw=pi+pi*k,angry=.2); [w.set(SE,t,.40,-.28+.04*i,0,.10,1.4,ruffle=.6) for i,w in enumerate(WSE)]; kneeler(t,.05); FE.drift(t,(0,54,8),8,10,.5,.6,.8); shoot(V((-8.4+.5*u,31.0,2.3)),V((-.6,57,12.6)),26,hand=.4); lights(head(SE),1.7,1,(1,.86,.60),(.8,.88,1),1.8)
@sh(S_('s2')-.22)
def s2(t,u): hall_(t,'hall','hush',.4,lit_=0,sh=.12); stand_se(t); say(SE,t,'s2',angry=.35,smile=.35); cu(SE,u,.20,.10,4.4,42,-.25,4.58); lights(head(SE),1.35,-1,(1,.84,.56),(.75,.84,1),1.8); eyes(SE,(1,.78,.34),.5*ss(t,S_('s2'),S_('s2')+.3))
do=S_('@door'); OPN=do+1.42
def beyond(t,k):   # what burns on the other side
    a=RF3.r; RF3.set(t,np.stack([(a[:,0]-.5)*15,DOORY-3.2-9*a[:,1],0*a[:,0]-.4],1),(5+13*a[:,5])*k,2.3*k,al=.95*min(1,k)); d2('glow',(0,DOORY-3,9),r=26*k,k=.9*k,col=(1,.17,.04)); rim((0,DOORY-6,13),(0,DOORY+18,4),9000*k,(1,.22,.06)); MR.rise(t,(0,DOORY+2,0),9,20,.10,.35,k); MR2.rise(t,(0,DOORY+4,0),8,14,.06,.45,k)
@sh(do)
def door1(t,u):   # nobody has knocked on it for a thousand years. nobody knocks now
    q=t-do; k=ss(q,.45,1.35); o=ez(OPN,OPN+.55,t,2.2); hall_(t,'hall','redhall',.25+.75*k,sh=.10*(1-k)); opened(.018*k*(1+.5*sin(t*40))+.80*o); beyond(t,.35*k+.75*o); d2('slit',(0,DOORY+1,.5),(0,DOORY+1,35),w=.45*k+3*o*(1-o),col=(1,.22,.06),k=k); shock(RR[0],t,OPN,(0,DOORY+4,.4),36,.9); rhit(t,OPN,(0,DOORY+2,12),11,1.2); PR.blast(t,OPN,(0,DOORY+4,0),18,1.3,.5); S2.burst(t,OPN,(0,DOORY+3,10),16,16,.35,50,dirn=(0,.8,0)); d2('warp',(0,DOORY+2,12),kind='heat',r=20,k=.6*k); shoot(V((-3.6+.8*u,-34.5-4*u,1.7)),V((0,DOORY,14.5)),23,hand=.5+1.6*o); lights((0,DOORY+12,6),.8+1.6*k,1,(1,.48,.30),(1,.25,.08),1.4)
@sh(do+2.05)
def door2(t,u):   # six wings
    q=t-do-2.05; hall_(t,'redhall',sh=0); opened(.80+.20*ez(0,.6,q)); beyond(t,1.); k=ez(.15,1.0,q); az(t,B(t=(-.05,0,0),h=(.10,0,0),l=(.15,.45,0),r=(.10,.50,0),el=.2,er=.12,a=(.10,.12),b=(-.10,.12)),0,DOORY+3.5+1.2*u,0,pi,1.,.14+.86*k,-.25+.45*k,.4+.6*k,lit=1); AZ.rotation_euler.z=pi; zsword(t,.8,dl=(.12,-.35,-.94)); eyes(AZ,(1,.20,.05),1.0*bump(q,.0,.08,5,6)); shock(RR[1],t,do+2.05+.35,(0,DOORY+3,6),18,.8,(pi/2,0,0)); d2('rays',(0,DOORY-2,9),k=.9*k,col=(1,.30,.10)); d2('embers',n=26,col=(1,.30,.08),k=1.); shoot(V((1.6-.5*u,DOORY+26.5,1.05)),V((0,DOORY+3,9.4)),24,hand=.6); rim((0,DOORY-4,15),(0,DOORY+4,5),9000,(1,.24,.07))
z1a=S_('z1')
@sh(z1a-.14)
def z1(t,u):   # from under his chin, against his own fire
    q=t-z1a; hall_(t,'redhall',sh=0); opened(1.); beyond(t,.9); k=ss(q,.9,2.2); az(t,B(t=(-.06,0,.05),h=(.12-.10*k,0,.08*sin(q*.9)),l=(.15,.45,0),r=(.10,.50,0),el=.2,er=.12,a=(.10,.12),b=(-.10,.12)),0,DOORY+9,0,pi,1.,1.,.16,.9,lit=1); AZ.rotation_euler.z=pi; say(AZ,t,'z1',lit=1,angry=.75,smile=.55); zsword(t,.7,dl=(.12,-.35,-.94)); eyes(AZ,(1,.20,.05),.55); cu(AZ,u,.30,.14,4.6,36,-.80,4.55,hand=.4); lights(head(AZ),.35+1.0*k,1,(1,.62,.42),(1,.22,.06),2.6); d2('embers',n=22,col=(1,.30,.08),k=1.); d2('warp',(0,DOORY,8),kind='heat',r=16,k=.6)
ti=S_('@title')
@sh(ti)
def title(t,u):   # something red has left heaven
    q=t-ti; clouds_(t,'redsky',fall=1); [setattr(o,'location',(cos(i*2.4)*(24+9*(i%4)),30+16*sin(i*2.4),((i*.137+t*.55)%1)*120-64)) or setattr(o,'scale',(7+(i%4)*2,)*3) for i,o in enumerate(MV['tuft'])]; PRT.set(t,(0,34,22),25,t*.16,1.3*ss(q,.05,.8),.85); PRT2.set(t,(0,36,22),36,-t*.10,1.3*ss(q,.2,1.2),.35); az(t,B(t=(.25,0,0),h=(-.55,0,0),l=(-.35,.55,0),r=(1.9,.35,0),el=.3,er=.2,a=(.25,.12),b=(-.2,.12),ka=.5,kb=.7),0,0,1-5*u,0,.6,.75+.2*sin(t*7),.55,1.,pitch=.95,lit=1); zsword(t,1.2,.4); d2('speed',ang=90,k=.55,col=(1,.50,.24)); d2('rays',(0,30,20),k=.8,col=(1,.30,.10)); shoot((0,-31,-3),(0,0,5.2),27,hand=.6); lights((0,0,5),1.7,1,(1,.82,.72),(1,.22,.06),2.4); d2('embers',n=24,col=(1,.34,.10),k=1.)
# ================================================================ 2. the village, the last hour of the day
KQ=(BENCH[0]+.35,BENCH[1]); LQ=(1.55,3.2)
SITK=B(t=(.22,0,0),h=(.34,0,0),l=(.62,.02,-.05),r=(.92,-.10,.10),el=.35,er=.95,a=(1.50,.10),b=(1.50,.12),ka=1.45,kb=1.45)
def sitting(t,v=SITK,**f): pose(KA,alive(v,t,KA,.7)); put(KA,KQ[0],KQ[1],-1.02,yaw=-pi/2,sc=1.); face(KA,t,**f)
def glowhand(t,k): p=fist(KA)+V((0,0,.55)); d2('glow',p,r=1.7,k=.8*k,col=(1,.74,.28)); OG.set(t,p,.20*k,.9); MG.rise(t,p-V((0,0,.2)),.5,1.6,.014,.5,k); setm(MK,k=.12,al=.9*k,e=4.)
def leaf_(n=10,k=.7): d2('leaves',n=n,col=(1,.62,.24),k=k)
@sh(vi)
def vil1(t,u):   # smoke, bread, the sun going home
    vale_(t,'sunset'); folk_(t); kids(t); pose(LY,'stand'); go(LY,t,vi-1,vi+9,(1.2,30),(1.2,8),.95); face(LY,t,smile=.5); e=soft(u); shoot(V((5.0,-30,18.5)).lerp(V((1.6,-15,7.6)),e),V((-1,34,14)).lerp(V((0,20,6.0)),e),24,hand=.5); lights((0,4,4),.2); leaf_(16,.8); d2('flare',(-60,130,46),r=34,k=.5,col=(1,.72,.40)); d2('rays',(-60,130,46),k=.5,col=(1,.76,.46))
@sh(vi+1.95)
def vil2(t,u):   # a chase between the stalls
    vale_(t,'sunset'); folk_(t,(FRU,GRA,SHE,CAR)); kids(t,17,-7,vi+1.05,2.9); put(FRU,-4.0,8.6,vh(-4,8.6),yaw=1.3,sc=FRU['sc']); face(FRU,t,smile=1,open=.5); shoot((2.7-.5*u,-4.6,2.4),(-1.9,8.6,3.4),29); lights((-3,7,4),.5,1,(1,.82,.60)); leaf_(14)
@sh(vi+3.15)
def vil3(t,u):   # the potter and the merchant, and two who have known each other forever
    vale_(t,'sunset'); folk_(t,(POT,SHE)); kids(t,30,2,vi+2.6,3.6); put(POT,4.3,12.6,vh(4.3,12.6),yaw=-.95,sc=POT['sc']); pose(GRA,alive(B(t=(.05,0,.2),h=(.02,0,.3),l=(.6,.1,0),r=(1.5+.4*sin(t*4),.2,0),el=.9,er=.6),t,GRA,2)); put(GRA,1.3,13.0,vh(1.3,13),yaw=.95,sc=GRA['sc']); face(GRA,t,smile=.8,open=.35+.35*sin(t*11)); face(POT,t,smile=.8); shoot((1.2+.6*u,4.4,2.3),(2.8,12.8,3.5),30); lights((2,12,4),.5,1,(1,.82,.60)); leaf_(12)
lo=S_('@lonely')
@sh(lo)
def lone1(t,u):   # one of them is not part of it
    vale_(t,'sunset'); folk_(t,(FRU,SHE)); sitting(t,sad=.25); glowhand(t,.55+.2*sin(t*2)); go(LY,t,lo+.2,S_('l1')+.1,(.4,-7.0),LQ,.95); face(LY,t); shoot((-1.6,-1.4+.7*u,2.0),(5.6,4.7,2.6),30); lights(head(KA),.5,1,(1,.82,.58),(1,.70,.40),1.6); leaf_(12)
@sh(lo+1.15)
def lone2(t,u):   # his own hand, and somebody else's light
    vale_(t,'sunset'); sitting(t,sad=.35,lookL=0); glowhand(t,.75+.25*sin(t*3)); p=fist(KA); shoot(p+V((-4.3,.5+.5*u,.8)),p.lerp(head(KA),.45),36,dof=p,fst=3.,hand=.5); lights(head(KA),.45,1,(1,.82,.58),(1,.72,.34),1.8); leaf_(8,.5)
def two6(t,kv=SITK,lv=None,kf={},lf={},lx=0.): sitting(t,kv,**kf); pose(LY,alive(lv if lv is not None else HIPS,t,LY)); put(LY,LQ[0]+lx,LQ[1],vh(*LQ),yaw=yw(LQ,KQ),sc=.95); face(LY,t,**lf); folk_(t,(FRU,SHE,POT))
@sh(S_('l1')-.28)
def l1(t,u): vale_(t,'sunset'); two6(t); say(LY,t,'l1',smile=.35,sad=.35); bare(); cu(LY,u,.58,.48,4.0,38,.1,4.35); lights(head(LY),.55,1,(1,.86,.64),(1,.70,.40),1.7); leaf_(10,.6)
@sh(S_('k1')-.14)
def k1(t,u): vale_(t,'sunset'); w=SITK.copy(); w[3]=.30-.22*ss(u,.3,.7); two6(t,w); say(KA,t,'k1',sad=.45); glowhand(t,.35); cu(KA,u,.46,.36,5.0,44,-.25,4.35,-.2); lights(head(KA),.5,-1,(1,.86,.64),(1,.74,.42),1.6); leaf_(8,.5)
LEAN6=B(t=(.26,.0,.0),h=(.04,.10,0),l=(.55,.12,0),r=(.60,.12,0),el=.9,er=.9,a=(.3,.05),b=(-.25,.1),ka=.4,kb=.2,z=-.06)
@sh(S_('l2')-.12)
def l2(t,u): vale_(t,'sunset'); two6(t,lv=LEAN6,lx=.4); MV['PorchClutter'].hide_render=True; say(LY,t,'l2',sad=.45,wide=.3); shoot((3.3,-4.4+.35*u,2.6),(3.8,3.8,3.2),33); lights((4,4,4),.55,1,(1,.86,.64),(1,.70,.40),1.6); leaf_(10,.6)
@sh(S_('k2')-.30)
def k2(t,u): vale_(t,'sunset'); q=t-S_('k2'); w=SITK.copy(); w[3]=.24-.26*ss(q,.7,1.2); w[5]=.10; two6(t,w,lv=LEAN6,lx=1.0); say(KA,t,'k2',sad=.55,wide=.2); cu(KA,u,.30,.20,4.6,46,-.10,4.45,-.1); lights(head(KA),.5,-1,(1,.86,.64),(1,.74,.42),1.6); leaf_(8,.5)
@sh(S_('l3')-.12)
def l3(t,u): vale_(t,'sunset'); two6(t,lv=B(t=(.02,0,0),h=(-.05,.12,0),l=(.3,.2,0),r=(.3,.2,0),el=.6,er=.6,a=(.05,.05),b=(-.05,.05)),lx=.2); q=t-S_('l3'); say(LY,t,'l3',smile=.5*(1-ss(q,.5,.9)),wide=.5); bare(); cu(LY,u,.52,.44,3.7,38,.05,4.35); lights(head(LY),.55,1,(1,.86,.64),(1,.70,.40),1.7); leaf_(8,.5)
mk=S_('@mark')
@sh(mk)
def mark1(t,u):   # the answer is written on him
    q=t-mk; vale_(t,'sunset'); w=SITK.copy(); w[9]=1.18; w[13]=.35; w[10]=.10; k=bump(q,.25,.55,1.1,1.7); two6(t,w); setm(MK,k=.05+.16*ss(q,.2,1.2),al=.35+.65*k,e=3+3*k); p=at(KA,'armL.R',(-1.51,-.55,2.36)); n=(p-at(KA,'armL.R',(-1.51,.0,2.36))).normalized(); shoot(p+n*2.5+V((-1.4,-.6+.35*u,.35)),p,44,dof=p,fst=2.8,hand=.5); d2('glow',p,r=1.6,k=.9*k,col=(1,.74,.28)); d2('flare',p,r=1.5*k,k=.7*k,col=G_); d2('ripple',p,r=4*ez(.3,1.2,q),k=.6*(1-ez(.3,1.2,q))*(q>.3)); lights(p+V((0,0,-.6)),.28,1,(1,.88,.68)); MG.rise(t,p-V((0,0,.3)),.55,1.5,.014,.5,k); bolts(t,p+V((-.1,-.3,-.4)),p+V((-.1,.3,.5)),(1,.84,.42),2,.02,3,.35) if k>.5 else None
@sh(mk+1.10)
def mark2(t,u): vale_(t,'sunset'); two6(t,lv=LEAN6,lx=.4); face(LY,t,wide=.9,open=.35); face(KA,t,wide=.5,sad=.3); setm(MK,k=.2,al=.6); bare(); cu(LY,u,.46,.42,3.4,38,-.05,4.35); lights(head(LY),.55,1,(1,.86,.64),(1,.72,.34),1.9)
st_=S_('@still'); po=S_('@portal'); fl_=S_('@fall'); la=S_('@land')
def gaze(t,k=1.,who=None,s=0.):   # everyone in the street turns to the north and forgets what they were holding
    for i,(r,x,y,a) in enumerate(((FRU,-4.0,8.6,1.9),(POT,3.6,12.2,-1.8),(GRA,-2.6,-1.4,1.7),(SHE,3.0,21.5,-.4),(CAR,-2.4,15.0,2.6),(KIA,-1.0,4.6,.4),(KIB,.6,2.2,-.3))):
        if who and r not in who: continue
        w=ss(k,.06*i,.06*i+.5); pose(r,alive(B(t=(-.04*w,0,0),h=(-.42*w,0,.0),l=(.7*(1-w)+.12,.12,0),r=(.8*(1-w)+.12+(1.5*w if i in(1,5) else 0),.12,0),el=.8*(1-w)+.15,er=.8*(1-w)+.15+(.9*w if i in(1,5) else 0),a=(.03,.05),b=(-.05,.05)),t,r)); put(r,x,y,vh(x,y),yaw=lerp(a,pi if a>0 else -pi,w),sc=r['sc']); face(r,t,smile=.6*(1-w),wide=w,open=.45*w,sad=.4*w)
@sh(st_)
def still1(t,u):   # the wind stops. every bird in the valley leaves at once
    q=t-st_; vale_(st_-.3+.35*ez(0,.5,q),'sunset','omen',.35*u,brd=0); gaze(t,ss(q,.5,1.2)); M=FLK(t,st_+.12); shoot((.4,-12+.5*u,2.0),(0,30,13+4*u),23,hand=.3); lights((0,6,4),.2); d2('grade',mode='law',k=.30*ss(q,0,.4))
def FLK(t,t0,o=[None]):   # a flock breaking out of the roofs
    n=40
    if o[0] is None: M=C.Mesh(); m=mat('bird2',(.16,.13,.14),.9); [M.add([(0,0,0)]*6,[[0,1,2],[0,3,1],[4,5,0]],m,'x') for _ in range(n)]; o[0]=fxo(M,'Flock')
    if t is None: return
    q=max(0,t-t0); v=np.zeros((n,6,3)); r=random.Random(9)
    for i in range(n):
        s=1 if i%2 else -1; p0=np.array([s*r.uniform(8,14),r.uniform(0,38),7+r.uniform(0,3)]); d=np.array([s*r.uniform(-.2,.9),r.uniform(-1,.1),r.uniform(.45,1.0)]); d/=np.linalg.norm(d); e=max(0,q-r.uniform(0,.35)); p=p0+d*(16*e+5*e*e); h=np.array([d[0],d[1],0]); h/=np.linalg.norm(h)+1e-9; w=np.array([-h[1],h[0],0]); f=sin(t*26+i*1.7)*.8; b=p-h*.9; k=1. if e>0 else 0.; v[i]=[p+h*.7*k,b,p+w*1.5*k+[0,0,f*k],p-w*1.5*k+[0,0,f*k],b-h*.5*k+w*.3*k,b-h*.5*k-w*.3*k]
    o[0].data.vertices.foreach_set('co',v.ravel().astype(np.float32)); o[0].data.update(); o[0].hide_render=False
FLK(None,0)
@sh(st_+1.30)
def still2(t,u):   # nobody finishes his sentence
    q=t-st_-1.3; vale_(st_+.1,'sunset','omen',.35+.4*u,brd=0); gaze(t,.35+.65*ss(q,0,.7),(FRU,KIA,KIB,CAR,GRA)); shoot((2.6-.4*u,13.0,2.7),(-1.5,2.5,2.9),28,hand=.3); lights((-1,5,4),.75,1,mix((1,.86,.64),(1,.42,.28),u),(1,.40,.25),1.8); d2('grade',mode='law',k=.30)
PZ=V((0,42,58)); LZ=(0.,33.)
def portal_(t,k,al=1.,r=30,o=PRT,sp=.22,p=PZ): o.set(t,p,r,t*sp,1.3*k,al); o.o.rotation_euler=(RX(1.17)@RY(t*sp)).to_euler()
def omen_(t,k=1.,**w): vale_(t,'sunset','omen',k,brd=0,**w); MV['Fountain'].hide_render=t>=LD
def bare(): MV['PorchClutter'].hide_render=True; bpy.data.objects['Chalet0.001'].hide_render=True   # lanterns and baskets step aside for a face
def sky_(t,k): portal_(t,k); portal_(t,k,.55,42,PRT2,-.13,PZ+V((0,3,4))); d2('glow',PZ,r=48,k=.75*k,col=(1,.15,.04)); d2('warp',PZ,kind='swirl',r=30,k=.7*k)
@sh(po)
def port1(t,u):   # the sky is opened with a compass and a knife
    q=t-po; k=ss(q,.15,1.6); omen_(t,.4+.6*k); gaze(t,1.); sky_(t,k); two6(t,B(t=(.1,0,.2),h=(-.25,0,.45),l=(.5,.1,0),r=(.6,.1,0),el=.4,er=.5,a=(1.5,.1),b=(1.5,.12),ka=1.45,kb=1.45),HIPS*0+PO['stand']); LY.rotation_euler.z=pi-.2; e=soft(u); [bolts(t,PZ+V((cos(a)*29,sin(a)*12,sin(a)*26)),PZ+V((cos(a+.9)*34,sin(a+.9)*14,sin(a+.9)*32)),(1,.20,.06),2,.35,int(a*9),.25) for a in[(int(t*9)*1.7+i*2.1)%6.28 for i in range(3)] if k>.4]; shock(RR[0],t,po+.95,PZ,60,1.3,(1.17,0,0)); d2('ripple',PZ,r=40*ez(.9,2.1,q),k=.7*(1-ez(.9,2.1,q))*(q>.9)); d2('rays',PZ,k=.7*k,col=(1,.30,.10)); shoot(V((-1.6,-9,1.9)),V((0,30,7)).lerp(V((0,44,33)),ss(u,.05,.75)),20,hand=.6); lights((0,6,4),.5,1,(1,.82,.72),(1,.25,.10),1.6)
@sh(po+2.10)
def port2(t,u):   # he gets up. she takes his sleeve
    q=t-po-2.1; omen_(t,1.); PRT.o.hide_render=True; k=ss(q,.0,.6); pose(KA,alive(track(q,[(0,SITK),(.6,B(t=(-.08,0,0),h=(-.30,0,0),l=(.2,.25,0),r=(.3,.2,0),el=.4,er=.5,a=(.1,.06),b=(-.1,.08)))]),t,KA)); put(KA,KQ[0]-1.2*k,KQ[1]+.4*k,lerp(-1.02,0,k),yaw=-pi/2-1.35*k,sc=1.); face(KA,t,wide=.8,open=.3); setm(MK,k=.16,al=.7+.3*sin(t*12)); pose(LY,alive(B(t=(.02,0,0),h=(-.30,0,0),l=(1.1,.10,-.1),r=(.5,.1,0),el=.5,er=1.1,a=(.1,.05),b=(-.1,.05)),t,LY)); put(LY,2.6,3.4,vh(2.6,3.4),yaw=pi-.25,sc=.95); face(LY,t,wide=1,open=.5,sad=.5); bare(); shoot((-.4-.3*u,9.6,2.6),(3.5,4.2,3.9),30); lights((3.4,4.4,4.2),.9,1,(1,.52,.36),(1,.24,.10),2.0); d2('embers',n=14,col=(1,.34,.10),k=.8)
@sh(po+3.05)
def port3(t,u):   # something comes through, feet first, on fire
    q=t-po-3.05; omen_(t,1.); sky_(t,1.); z=lerp(66,50,ei(0,.95,q,2)); az(t,B(t=(-.05,0,0),h=(.35,0,0),l=(.2,1.0,0),r=(.2,1.0,0),el=.2,er=.2,a=(.1,.1),b=(-.15,.1),ka=.4,kb=.6),0,38,z-6,0,1.,.75,.35,1.2,lit=1); zsword(t,1.); OR.set(t,(0,38,z-1),7.5,.35); BR.set(t,(0,38,-2),(2.2,2.2,z+4),.55); d2('flare',(0,38,z),r=16,k=.9,col=(1,.26,.08)); d2('rays',PZ,k=.9,col=(1,.30,.10)); shoot((-3,6,3),(0,38,50),30,hand=.8); lights((0,32,z),2,1,(1,.6,.4),(1,.3,.1),1)
LD=fl_+1.90
@sh(fl_)
def fall1(t,u):   # the whole street sees it
    q=t-fl_; e=ei(0,1.90,q,1.7); omen_(t,1.); gaze(t,1.); sky_(t,1.); z=lerp(50,2,e); x=0; p=V((x,LZ[1],z)); on=t<LD; OR.set(t,p,2.6+.5*sin(t*30),on); ORC.set(t,p,1.6,on); s=np.linspace(0,1,34); on and (RT.set([[(p.x+cos(i*1.3+a*7-t*8)*(1.0+1.6*a),p.y+sin(i*1.3+a*7-t*8)*(1.0+1.6*a),p.z+a*(8+30*e)) for a in s] for i in range(7)],.55*(1-s)[None]+.05,t=t),d2('flare',p,r=13+8*e,k=1.,col=(1,.30,.09)),d2('glow',p,r=26,k=1.,col=(1,.20,.05))); rhit(t,LD,(0,LZ[1],3),14,1.5); d2('flash',k=.55*bump(t-LD,-.01,.01,.03,.22),col=(1,.36,.16)); PR.blast(t,LD,(*LZ,0),17,1.3,.7); shock(RR[1],t,LD,(*LZ,.6),40,.7); shoot((1.9,-7+.6*u,1.7),V((0,30,23)).lerp(V((0,36,9)),ss(u,.2,.85)),21,hand=.8+1.5*e); lights((0,8,4),.7,1,(1,.56,.38),(1,.25,.10),2.0)
HT['landed']=(LD,'crimson',8)
def ashes(t,k=1.): MR.rise(t,(*LZ,0),12,14,.11,.22,k); MR2.rise(t,(0,20,0),14,12,.05,.14,k)
def landed(t,k=1.,z=.5): WS[0].set(t,(*LZ,z+.10),9.5,t*.25,1.3*k,.95,flat=True); WS[1].set(t,(*LZ,z+.06),14.5,-t*.16,1.3*k,.5,flat=True); a=RF3.r; r_=4.5+6.5*np.sqrt(a[:,1]); RF3.set(t,np.stack([np.cos(a[:,0]*6.28)*r_,LZ[1]+np.sin(a[:,0]*6.28)*r_,0*r_+z-.2],1),(.8+2.0*a[:,5])*k,.55*k); d2('glow',(*LZ,2),r=20,k=.55*k,col=(1,.16,.04))
@sh(la)
def land1(t,u):   # he does not fall. he arrives
    q=t-la; omen_(t,1.); az(t,track(q,[(0,'land'),(.55,'land'),(1.5,B(t=(-.02,0,0),h=(.05,0,0),l=(.25,.45,0),r=(.25,.45,0),el=.4,er=.2,a=(.12,.12),b=(-.12,.12),ka=.1,kb=.1))]),*LZ,.5,0,1.,.25,-.2,.6*ss(q,.3,1.),lit=1); zsword(t,.8,dl=(0,-.6,-.8)); landed(t,ss(q,0,.5)); d2('crackring',(*LZ,.6),r=11,k=.9*(1-u*.6)); PK.blast(t,LD,(*LZ,0),17,3.2,.5); PR2.blast(t,LD+.1,(*LZ,0),12,1.1,.5); S2.burst(t,LD,(*LZ,1),14,17,.45,80,.3); ashes(t); eyes(AZ,(1,.20,.05),1.*ss(q,.7,1.)); d2('embers',n=22,col=(1,.32,.09),k=1.); shoot((-3.6+.9*u,LZ[1]-15.5,1.5),(0,LZ[1],4.9),26,hand=1.8*(1-u)+.4); lights((0,LZ[1],5),1.1,1,(1,.58,.40),(1,.22,.07),2.6)
@sh(la+1.75)
def land2(t,u):   # one pair, two, three
    q=t-la-1.75; omen_(t,1.); k=ez(.05,.8,q,2.6); az(t,B(t=(-.16,0,0),h=(-.05,0,0),l=(.35,.75,0),r=(.35,.75,0),el=.5,er=.35,a=(.10,.14),b=(-.10,.14)),*LZ,.5,0,1.,1.,.1,1.*k,lit=1); [w.set(AZ,t,lerp(.12,1.05,ez(.05+.16*i,.62+.16*i,q,2.4)),lerp(-.45,.30-.08*i,ez(.05+.16*i,.75+.16*i,q))+.08*sin(t*3-i),1.,1.35,0) for i,w in enumerate(WZ)]; zsword(t,1.,dl=(0,-.6,-.8)); landed(t); ashes(t); [shock(RR[i],t,la+1.75+.18+.17*i,(LZ[0],LZ[1]-1,7+i),16+5*i,.6,(pi/2,0,0)) for i in range(3)]; FR.burst(t,la+2.0,(0,LZ[1],8),20,1.); d2('rays',(0,LZ[1]+4,9),k=.9*k,col=(1,.30,.10)); d2('warp',(0,LZ[1],8),kind='ring',r=34*ez(.2,1.,q),k=(1-ez(.2,1.,q))*(q>.2)); rhit(t,la+1.75+.18,(0,LZ[1]-1,8),7,.6); d2('embers',n=30,col=(1,.32,.09),k=1.2); shoot((2.4-.7*u,LZ[1]-24.5,1.1),(0,LZ[1],8.6),23,hand=.8); lights((0,LZ[1],6),1.3,1,(1,.82,.72),(1,.22,.07),2.6)
@sh(S_('z2')-.16)
def z2(t,u): omen_(t,1.); az(t,B(t=(-.08,0,.1),h=(.10,0,-.05),l=(.2,.5,0),r=(.2,.5,0),el=.3,er=.2,a=(.08,.12),b=(-.08,.12)),*LZ,.5,0,1.,1.,.16,1.,lit=.0); say(AZ,t,'z2',angry=.8,smile=.4); zsword(t,.8,dl=(0,-.6,-.8)); landed(t); ashes(t); cu(AZ,u,.34,.22,4.9,40,-.55,4.5); lights(head(AZ),1.2,1,(1,.88,.78),(1,.22,.07),2.6); d2('embers',n=16,col=(1,.32,.09),k=1.)
KS=(.8,11.5)
def guard6(t,v=None,lv=None,**f): pose(KA,alive(v if v is not None else B(t=(.04,0,.12),h=(-.08,0,-.05),l=(.35,.45,0),r=(.5,.3,0),el=.5,er=.7,a=(.25,.1),b=(-.25,.12),ka=.25,kb=.2,z=-.06),t,KA,1.3)); put(KA,*KS,vh(*KS),yaw=pi); face(KA,t,**f); setm(MK,k=.14,al=.8+.2*sin(t*9)); pose(LY,alive(lv if lv is not None else B(t=(.05,.05,0),h=(-.08,.1,0),l=(1.0,.05,-.2),r=(.9,.05,.1),el=1.0,er=1.0,a=(.1,.05),b=(-.1,.08)),t,LY,1.4)); put(LY,KS[0]+1.6,KS[1]-1.9,vh(*KS),yaw=pi+.15,sc=.95); face(LY,t,wide=.9,sad=.6)
@sh(S_('k3')-.18)
def k3(t,u): omen_(t,1.); guard6(t); say(KA,t,'k3',angry=.45,wide=.3); shoot((-2.4+.4*u,17.6,2.9),(1.15,11.2,4.2),36); lights(head(KA),.75,1,(1,.88,.78),(1,.28,.10),2.0); gaze(t,1.,(FRU,GRA)); d2('embers',n=14,col=(1,.32,.09),k=.8)
pt=S_('@point')
POINT=B(t=(.02,0,.35),h=(.0,0,-.35),l=(-.15,.45,0),r=(1.52,.05,0),el=.3,er=.04,a=(.2,.12),b=(-.2,.12),ka=.12,kb=.1)
@sh(pt)
def point1(t,u):   # the whole length of it comes up, slowly, and stops at one man
    q=t-pt; omen_(t,1.); az(t,track(q,[(-.1,B(l=(.2,.5,0),r=(.2,.5,0),el=.3,er=.2,a=(.08,.12),b=(-.08,.12))),(.95,POINT)]),*LZ,.5,0,1.,1.,.2,1.,lit=.6); zsword(t,1.+.6*u,dl=(0,-1,.02) if 0 else (0,-lerp(.6,1,ss(q,.0,.9)),lerp(-.8,.02,ss(q,.0,.9)))); landed(t); ashes(t); guard6(t); shoot((-2.8+.4*u,4.2,3.0),(.5,LZ[1],6.4),29,hand=.5); lights((0,LZ[1],6),1.3,1,(1,.84,.74),(1,.22,.07),2.4); d2('embers',n=18,col=(1,.32,.09),k=1.)
@sh(S_('z3')-.20)
def z3(t,u): omen_(t,1.); az(t,POINT,*LZ,.5,0,.6,1.,.2,1.); q=t-S_('z3'); say(AZ,t,'z3',angry=1.,smile=.15,lit=ss(q,.6,1.)); zsword(t,1.3,dl=(0,-1,.02)); landed(t); ashes(t); cu(AZ,u,.52,.44,4.0,42,-.30,4.62,hand=.4); lights(head(AZ),1.15,-1,(1,.87,.77),(1,.22,.07),2.8); eyes(AZ,(1,.20,.05),.8*ss(q,.6,1.)); d2('vignette',k=.4*u)
gb=S_('@grab'); GR1=gb+1.30
@sh(gb)
def grab1(t,u):   # he has time for one thing, and it is not himself
    q=t-gb; omen_(t,1.); k=ss(q,.10,.45); guard6(t,track(q,[(0,'guard'),(.18,B(t=(.1,.0,.7),h=(0,0,.4),l=(1.3,.7,0),r=(1.4,.4,0),el=.5,er=.4,a=(.4,.2),b=(-.3,.2),ka=.4,kb=.3,z=-.12)),(.36,B(t=(.25,-.05,1.0),h=(0,0,.3),l=(1.5,.9,0),r=(1.6,.75,0),el=.05,er=.05,a=(.6,.2),b=(-.5,.2),ka=.6,kb=.2,z=-.28),'x'),(1.2,B(t=(.2,0,.6),h=(-.1,0,.1),l=(1.3,.7,0),r=(1.2,.6,0),el=.4,er=.4,a=(.5,.2),b=(-.4,.2),ka=.5,kb=.2,z=-.2))]),angry=.6,wide=.6,open=.7*bump(q,.1,.2,.5,.7)); LY.location.x+=3.4*ez(.30,.9,q); LY.location.z+=.7*sin(pi*min(1,max(0,(q-.30)/.6))); pose(LY,track(q,[(.28,'stand'),(.45,'hurt','x'),(.95,'crouch')])); face(LY,t,wide=1,open=.8,sad=.5); gaze(t,1.,(FRU,GRA)); shoot((-3.2,18.4,2.5),(1.9,11.0,3.4),31,hand=1.4); lights(head(KA),.8,1,(1,.88,.78),(1,.28,.10),2.0); d2('glow',(1,20,5),r=10*ss(q,.7,1.),k=.8*ss(q,.7,1.),col=(1,.2,.05))
@sh(gb+.62)
def grab2(t,u):   # forty paces, one beat of the wings
    q=t-gb-.62; e=ei(.18,.68,q,2.6); omen_(t,1.); y=lerp(LZ[1],KS[1]+3.0,e); az(t,track(q,[(0,POINT),(.16,'crouch'),(.26,B(t=(.65,0,.3),h=(-.55,0,0),l=(1.7,.15,0),r=(-.6,.55,0),el=.15,er=.3,a=(.4,.1),b=(-.7,.1),ka=.5,kb=.6),'x')]),0+KS[0]*e,y,.5+1.0*e,0,.6,1.-.45*bump(q,.16,.2,.3,.6),.55*(1-e)-.35*e,1.2,pitch=.55*e,lit=1,open=.6); zsword(t,1.3); landed(t,1-e); guard6(t,'blockup',angry=.4,wide=1,open=.5); LY.children[0].hide_render=True; s=np.linspace(0,1,34); RT.set([[(KS[0]*e+cos(i*1.4)*1.8,y+a*26*e,5+sin(i*1.4)*2.4) for a in s] for i in range(9)],.42*(1-s)[None],t=t); PR.blast(t,gb+.80,(*LZ,0),14,1.,.6); shock(RR[0],t,gb+.80,(*LZ,1),24,.6); rhit(t,GR1,(KS[0],KS[1]+1.4,4.4),5,1.2); shoot((-2.7-.4*u,5.6,2.4),(.7,lerp(24,14.5,e),5.2),24,hand=1.5+1.5*e); lights((0,y,6),1.2,1,(1,.84,.74),(1,.22,.07),2.2); d2('speed',ang=270,k=.8*e,col=(1,.46,.20)); d2('lines',(.5,20,5),k=.5*e,col=(1,.6,.36))
HT['grab']=(GR1,'fire',5)
def carried(t,p,yaw,pitch=1.05):   # a man in the fist of an angel
    az(t,B(t=(.35,0,.2),h=(-.75,0,0),l=(1.75,.05,-.05),r=(-.7,.6,0),el=.05,er=.2,a=(-.1,.1),b=(-.35,.12),ka=.3,kb=.6),p[0],p[1],p[2],yaw,.6,1.,.25*sin(t*13),1.2,pitch=pitch,lit=1,open=.4); c=fist(AZ,'L'); pose(KA,B(t=(-.35,0,0),h=(.35,0,.1),l=(1.6,.1,-.2),r=(1.7,.1,.2),el=.9,er=.9,a=(.5,.1),b=(.2,.1),ka=.6,kb=.9)); f=V((sin(yaw),-cos(yaw),0)); q=c+f*.9; body(KA,q.x,q.y,q.z-3.5,yaw=yaw+pi,pitch=-.9); face(KA,t,sad=.6,open=.7,angry=.5)
@sh(GR1+.10)
def grab3(t,u):   # over the roofs
    q=t-GR1-.10; omen_(t,1.); e=ez(0,1.35,q,1.6); p=V((KS[0]-3*e,lerp(12,-26,e),2+22*e**.8)); carried(t,p,.08,1.0-.5*e); zsword(t,1.); s=np.linspace(0,1,34); RT.set([[(p.x+cos(i*1.4+t*9)*(1.3+a),p.y+a*24,p.z+3+sin(i*1.4+t*9)*(1.3+a)-9*a) for a in s] for i in range(8)],.42*(1-s)[None],t=t); gaze(t,1.,(FRU,GRA,KIA,KIB)); [r.rotation_euler.__setattr__('z',0.) for r in(FRU,GRA,KIA,KIB)]; FR.drift(t,(0,0,4),10,18,.9,5.,1.); PU.blast(t,GR1,(KS[0],KS[1],0),13,1.2,.5); shoot((3.2,-19,1.8),p.lerp(V((0,0,9)),.35)+V((0,0,2)),21,hand=1.6); lights(p+V((0,0,3)),1.5,1,(1,.85,.74),(1,.22,.07),1.8); d2('leaves',n=30,col=(1,.40,.14),k=1.4)
@sh(gb+2.85)
def grab4(t,u):   # her hand, and nothing in it
    q=t-gb-2.85; omen_(t,1.); LX=(3.4,8.6); pose(LY,alive(track(q,[(0,'kneel'),(.40,B(t=(.10,0,-.2),h=(-.25,0,.1),l=(.3,.3,0),r=(1.75,.0,0),el=.5,er=.05,a=(1.3,.06),b=(-.1,.08),ka=1.4,kb=1.2,z=-.80),'o')]),t,LY,1.3)); put(LY,*LX,vh(*LX),yaw=0.05,sc=.95); face(LY,t,wide=1,sad=1,open=.75*bump(q,.15,.3,.8,1.1)); gaze(t,1.,(SHE,POT)); FR.drift(t,(3,6,1),5,8,.7,2.,1.); d2('embers',n=20,col=(1,.36,.10),k=1.); shoot((1.7+.3*u,2.4,2.5),(3.4,8.4,3.2),33,hand=.7); lights(head(LY),.7,1,(1,.87,.77),(1,.26,.10),2.2); d2('flash',k=ei(.85,1.15,q)*.9,col=(1,.30,.12))
# ================================================================ 3. the ruins
ru=S_('@ruins'); CR0=ru+1.02
@sh(ru)
def ruin1(t,u):   # nobody has prayed here for a very long time
    q=t-ru; ruins_(t,'ruin','war',.5*ss(q,.9,1.6),wind=.5+2*(t>CR0),lean=((0,4),1.6*bump(t-CR0,0,.1,.3,1.)),brd=1); e=ei(0,1.02,q,1.4); p=V((-16*(1-e),lerp(-46,2,e),lerp(46,1.5,e))); on=t<CR0; OR.set(t,p,2.0,on); s=np.linspace(0,1,34); on and (RT.set([[tuple(p+V((-13,-38,36))*a*.8+V((cos(i*1.6+a*8)*1.2,0,sin(i*1.6+a*8)*1.2))) for a in s] for i in range(6)],.50*(1-s)[None]+.04,t=t),d2('flare',p,r=9,k=1.,col=(1,.32,.10))); dustair(t,.7); rbang(PR,S2,RR[0],t,CR0,(0,2,0),8.5); PU.o.hide_render=False; shoot(V((-6+1.2*u,-25,5.2)),V((0,14,8)).lerp(V((0,8,6)),ss(q,.7,1.2)),23,hand=.5+2*(t>CR0)); lights((0,2,5),.6,1); leaf_(14,.8)
HT['arrive']=(CR0,'crimson',5)
KR0=[(0,'fly'),(.35,'hurt'),(.62,'kneel','x'),(1.15,'kneel'),(1.6,'kneelup')]
@sh(ru+1.40)
def ruin2(t,u):   # a hundred steps from home
    q=t-ru-1.4; ruins_(t,'ruin','war',.5,wind=1.2); dustair(t,1.,(0,2,0),10); e=ez(0,.62,q,2); pose(KA,alive(track(q,KR0),t,KA)); body(KA,0,lerp(4,-3.0,e),1.5*max(0,1-q/.55)*sin(pi*min(1,q/.5+.3)),yaw=pi,pitch=0,roll=0); KA.rotation_euler=(-(1-e)*4.6,0,pi) if q<.6 else (0,0,pi); q<.6 and body(KA,0,lerp(4,-3.0,e),1.6*(1-e),yaw=pi,pitch=-4.6*(1-e)); face(KA,t,sad=.5,angry=.3,open=.5); PU.blast(t,ru+1.55,(0,-1,0),7,1.0,.4); groundfire(t,.6,(0,8),8); shoot((-5.4,-9.2,1.5),(0,-1.8,2.7),27,hand=1.2); lights((0,-3,4),.75,1,(1,.80,.60),(1,.34,.14),2.0); leaf_(12,.7); d2('embers',n=14,col=(1,.36,.10),k=.9)
rv=S_('@reveal'); A1=(0.,-3.0); Z1=(0.,14.)
WALKZ=B(t=(.06,0,0),h=(-.02,0,0),l=(.10,.45,0),r=(-.35,.50,0),el=.35,er=.05)
def stroll(t,t0,t1,y0,y1,k=1.,dl=(.25,.62,-.74),fl=.9,**f):   # he walks the way a verdict walks
    ph_,n=go(AZ,t,t0,t1,(0,y0),(0,y1),AZ['sc']); [P(AZ,b,*v) for b,v in(('armU.R',(-.35+.06*sin(ph_),.42)),('armU.L',(.12-.2*sin(ph_),.42)))]; P(AZ,'armL.R',.05); P(AZ,'armL.L',.35); P(AZ,'torso',.05,.04*sin(ph_),.07*sin(ph_)); face(AZ,t,**{**dict(angry=.8),**f}); wz(t,1.,.06+.05*abs(cos(ph_))); k>0 and zfire(t,k); w=zsword(t,fl,dl=dl); ti_=w[2]; z=max(.1,ti_.z); d2('sparks',(ti_.x,ti_.y,z),q=(t*3.1)%1,r=2.4,col=(1,.42,.12),n=16,seed=int(t*3.1)); return ph_
@sh(rv)
def rev1(t,u):   # iron on old stone. every step leaves a fire
    q=t-rv; ruins_(t,'war',wind=1.,crk=.10*u); stroll(t,rv-3,rv+4,24,10); y=AZ.location.y; n=[(.75*(-1)**i,24-14*((rv-3+i*.72)-(rv-3))/7) for i in range(12)]; P_=[(x,yy,-.1) for i,(x,yy) in enumerate(n) if yy>y-.4]; RF3.set(t,[(x+.4*sin(j*2.1),yy+.4*cos(j*1.7),z) for x,yy,z in P_ for j in range(5)][:46],1.3,.45); shoot((-3.8+.3*u,y-8.2,.8),(-.1,y+.4,3.0),25,hand=.5); lights((0,y,3),1.,1,(1,.85,.74),(1,.22,.07),2.2); d2('embers',n=14,col=(1,.32,.09),k=1.)
@sh(rv+1.30)
def rev2(t,u):   # letters nobody alive can read
    q=t-rv-1.3; ruins_(t,'war',wind=1.,crk=.15); stroll(t,rv-3,rv+4,24,10); y=AZ.location.y; e=soft(u); shoot((1.9-.5*u,y-5.4,lerp(4.2,6.2,e)),(-.3,y,lerp(3.6,6.0,e)),30,hand=.4); lights((0,y,5),1.1,-1,(1,.88,.78),(1,.22,.07),2.6); d2('embers',n=16,col=(1,.32,.09),k=1.)
@sh(rv+2.45)
def rev3(t,u):   # what an army used to follow
    q=t-rv-2.45; k=ez(.10,.75,q,2.6); ruins_(t,'war',wind=1.+2*k,crk=.35*k,rune=.8*k,lean=((0,14),1.2*bump(q,.1,.2,.5,1.3))); az(t,track(q,[(0,'stand'),(.18,'crouch'),(.55,B(t=(-.18,0,0),h=(-.10,0,0),l=(.45,.95,0),r=(.45,.95,0),el=.4,er=.25,a=(.15,.18),b=(-.15,.18),z=0),'x')]),*Z1,0,0,1.2,lerp(.35,1.05,k),lerp(-.4,.32,k),.6+.6*k,lit=1); zsword(t,1.+.5*k,dl=(0,-.5,-.86)); WS[0].set(t,(0,18,9),15*k+.01,t*.2,1.3*k,.75); groundfire(t,k,Z1,8.5); shock(RR[0],t,rv+2.6,(*Z1,.4),34,.8); shock(RR[1],t,rv+2.68,(*Z1,6),17,.7,(pi/2,0,0)); rhit(t,rv+2.60,(0,13,8),8,.7); d2('rays',(0,18,9),k=.9*k,col=(1,.30,.10)); d2('warp',(0,14,7),kind='ring',r=36*ez(.12,1.,q),k=(1-ez(.12,1.,q))*(q>.12)); FR.burst(t,rv+2.60,(0,14,7),20,1.); d2('embers',n=30,col=(1,.32,.09),k=1.2); shoot((-1.6+.5*u,-10.5,.95),(0,14,9.0),23,hand=.9); lights((0,14,6),1.4,1,(1,.85,.74),(1,.22,.07),2.8)
ZST=B(t=(-.06,0,.10),h=(.06,0,-.08),l=(.15,.50,0),r=(.15,.50,0),el=.35,er=.15,a=(.08,.13),b=(-.08,.13))
def face1(t,kv='guard',zv=ZST,wind=1.,crk=.3,**kf): ruins_(t,'war',wind=wind,crk=crk,rune=.6); az(t,zv,*Z1,0,0,1.,1.,.14,1.); zsword(t,.9,dl=(0,-.5,-.86)); kat(t,kv,*A1,pi,1.2,**kf); MR2.rise(t,(0,6,0),16,10,.06,.16,1); setm(MK,k=.14,al=.7+.3*sin(t*8))
@sh(S_('z4')-.12)
def z4(t,u): face1(t); q=t-S_('z4'); say(AZ,t,'z4',angry=.65,smile=.25); P(AZ,'head',.02,.12*ss(q,.6,1.2),-.05); cu(AZ,u,.32,.20,4.8,40,-.60,4.5); lights(head(AZ),1.15,1,(1,.89,.80),(1,.22,.07),2.6); d2('embers',n=14,col=(1,.32,.09),k=.9)
GRD=B(t=(.10,0,.15),h=(-.10,0,-.10),l=(.55,.35,0),r=(.60,.30,0),el=.8,er=.9,a=(.35,.1),b=(-.35,.12),ka=.35,kb=.3,z=-.12)
@sh(S_('k4')-.16)
def k4(t,u): face1(t,GRD); say(KA,t,'k4',angry=.35,sad=.45,wide=.25,amp=1.1); cu(KA,u,-.36,-.24,4.8,42,-.10,4.45); lights(head(KA),.7,1,(1,.80,.60),(1,.34,.14),2.0); d2('embers',n=10,col=(1,.36,.10),k=.8)
@sh(S_('z5')-.14)
def z5(t,u): face1(t,GRD); q=t-S_('z5'); say(AZ,t,'z5',angry=1.,smile=-.0,sad=.15,lit=ss(q,1.2,1.7)); eyes(AZ,(1,.20,.05),.6*ss(q,1.2,1.7)); cu(AZ,u,-.42,-.30,4.4,42,-.35,4.55); lights(head(AZ),1.1,-1,(1,.89,.80),(1,.22,.07),2.8); d2('embers',n=14,col=(1,.32,.09),k=.9)
li=S_('@lift')
@sh(li)
def lift1(t,u):   # let me remind you
    q=t-li; k=ss(q,.1,1.1); face1(t,GRD,zv=track(q,[(-.1,ZST),(.85,RAISE),(3,RAISE)]),wind=1+2*k,crk=.3+.4*k,angry=.4,wide=.5); say(AZ,t,'z6',angry=1,smile=.4,lit=1,amp=1.2); zsword(t,1.+.9*k,.55*k); shock(RR[0],t,li+.75,(*Z1,.4),30,.8); groundfire(t,k,Z1,7.5,h=1.3); s=np.linspace(0,1,34); p,d,ti_=fist(AZ),None,None; RT.set([[(p.x+cos(i*1.26+x*7+t*6)*(4.6*(1-x)+.5),p.y+sin(i*1.26+x*7+t*6)*(4.6*(1-x)+.5),x*(p.z+5)) for x in s] for i in range(6)],.11*k*(np.sin(pi*s)**.5)[None],t=t); rarcs(t,(0,14,1),3,12,int(4*k),.09); d2('rays',p+V((0,0,5)),k=.7*k,col=(1,.32,.10)); d2('embers',n=26,col=(1,.32,.09),k=1.2); shoot((-3.4,1.2-.5*u,1.6),(0,14,8.4+1.2*k),22,hand=.8+k); lights(head(AZ),1.3,1,(1,.86,.75),(1,.22,.07),2.6)
# ---- first exchange: everything he throws is different, and nothing is slow
ZSM=B(t=(.72,0,.1),h=(-.35,0,0),l=(.9,.35,0),r=(1.05,-.05,0),el=.4,er=.05,a=(.9,.14),b=(-.55,.14),ka=1.05,kb=.6,z=-.55)
ROLL=B(t=(.95,0,0),h=(.65,0,0),l=(1.1,.15,0),r=(1.1,.15,0),el=1.9,er=1.9,a=(1.75,.1),b=(1.75,.1),ka=2.1,kb=2.1)
@sh(f1)
def f1a(t,u):   # ground nobody saw him cross
    q=t-f1; e=ei(.22,1.0,q,2.2); ruins_(t,'war',wind=2,crk=.6,lean=((0,14),1.0*bump(q,.2,.3,.5,1.))); y=lerp(14,2.6,e); az(t,track(q,[(0,RAISE),(.2,'crouch'),(.34,B(t=(.45,0,-.5),h=(-.40,0,.4),l=(.8,.7,0),r=(2.5,.8,-.3),el=.5,er=.6,a=(.7,.12),b=(-.7,.12),ka=.9,kb=.9),'x')]),0,y,1.3*sin(pi*e),0,.5,1.-.35*bump(q,.2,.26,.34,.6),.6*(1-e)-.3*e,1.2,pitch=.45*e,lit=1,open=.7); zsword(t,1.5,.4); kat(t,'guard',*A1,pi,1.,wide=1,open=.4); s=np.linspace(0,1,34); RT.set([[(cos(i*1.4+x*3)*1.9,y+x*20*e,4.6+sin(i*1.4+x*3)*2.4) for x in s] for i in range(10)],.42*(1-s)[None],t=t); PR.blast(t,f1+.24,(*Z1,0),13,1.0,.6); PU.blast(t,f1+.26,(*Z1,0),16,1.5,.4); shock(RR[1],t,f1+.24,(*Z1,.5),26,.6); x=lerp(-15.5,-5.5,ez(0,.45,q)); shoot((lerp(-10.5,-7.2,e),lerp(11,-6.5,e),2.0),(0,y-1.5*e,4.8),23,hand=1.2+2*e); lights((0,y,5),1.2,1,(1,.86,.75),(1,.22,.07),2.2); d2('whip',dx=520,k=bump(q,.18,.24,.30,.52)); d2('speed',ang=200,k=.8*e,col=(1,.50,.24))
@sh(f1+.98)
def f1b(t,u):   # the first one would have ended it
    q=t-HIT1; ruins_(t,'war',wind=2,crk=.6+.4*bump(q,0,.05,.5,1.2),lean=((0,-1),1.4*bump(q,0,.08,.3,.9))); az(t,track(q,[(-.7,B(t=(-.25,0,0),h=(-.1,0,0),l=(2.4,.3,-.2),r=(2.9,.1,.2),el=.6,er=.5,a=(.5,.12),b=(-.6,.12),ka=.6,kb=.8)),(-.14,B(t=(-.30,0,0),h=(-.1,0,0),l=(2.5,.3,-.2),r=(3.0,.1,.2),el=.7,er=.6,a=(.5,.12),b=(-.6,.12),ka=.6,kb=.8)),(.0,ZSM,'i'),(.55,ZSM)]),0,lerp(4.2,3.4,ss(q,-.6,0)),1.6*max(0,-q/.64)**.7,0,.6,1.,.45-.6*ss(q,-.14,0),1.2,lit=1,open=.8); zsword(t,1.6,.5*(1-ss(q,.1,.5))); rswing(0,t,HIT1-.14,AZ,.15,9.6,(2.4,-.55),z=3.9)
    e=ez(-.24,.46,q,2); x=5.4*e; pose(KA,track(q,[(-.6,'guard'),(-.24,'duck'),(-.10,ROLL,'o'),(.32,ROLL),(.52,'land')])); body(KA,x,-3+1.6*e,.75*sin(pi*min(1,e))-1.1*bump(q,-.12,0,.3,.5),yaw=pi+.5*pi*ss(q,.2,.5)-.0,roll=6.28*e if q<.42 else 0); face(KA,t,wide=1,open=.6,sad=.3)
    c=(0,-1.4,0); PR.blast(t,HIT1,c,11,1.1,1.0); PK.blast(t,HIT1+.1,c,13,2.,.7); S2.burst(t,HIT1,c,17,20,.45,80); S1.burst(t,HIT1,c,12,18,.3,60); shock(RR[0],t,HIT1,(0,-1.4,.4),26,.55); shock(R1,t,HIT1+.05,(0,-1.4,.5),32,.8); rhit(t,HIT1,(0,-1.4,1.6),8,1.4)
    if q>0: j=np.arange(46)/46; RF3.set(t,np.stack([.8*np.sin(j*40),-3-24*j*ez(0,.55,q),0*j-.2],1),(3.4+2.6*RF3.r[:,5])*np.clip(1-abs(j-ez(0,.55,q))*1.1,0,1)*(1-ss(q,.5,.95)),.9,al=.95)   # and the ground goes on burning, all the way to the trees
    d2('glow',(0,-2,3),r=16,k=1.0*bump(q,-.01,.02,.1,.6),col=(1,.24,.06)); shoot((8.8,-14.0,1.5),(1.0,.4,4.2),24,hand=1.5+2.5*bump(q,0,.02,.1,.5)); lights((1,0,5),1.2,-1,(1,.87,.77),(1,.22,.07),2.2)
HT['cleave']=(HIT1,'crimson',9)
KD=(4.7,2.2)
@sh(f1+2.35)
def f1c(t,u):   # and the second one is the width of the field
    q=t-TREE_HIT; ruins_(t,'war',wind=1.5,crk=.6); y=1.6; az(t,track(q,[(-1.3,ZSM),(-.55,WINDS),(-.30,WINDS),(.05,SLASHS,'i'),(.6,SLASHS)]),lerp(-.4,.3,ss(q,-.5,0)),1.8,0,pi/2-.15,.6,1.,.05,1.2,lit=1,open=.7); zsword(t,1.5,.35); rswing(1,t,TREE_HIT-.26,AZ,.26,9.4,(2.2,-1.1),tilt=1.35,z=3.3); k=ss(q,-.42,-.20); kat(t,track(q,[(-1.2,'land'),(-.5,'guard'),(-.22,LEANB,'o'),(.12,LEANB),(.45,'guard')]),KD[0]+.6*k,KD[1],-pi/2,.8,wide=1,open=.5); e=max(0,(q+.10)/.30); q>-.12 and cres(0,t,(3+lerp(0,6,e),2.4+2.4*e,3.35),(.9,.42,0),(-.42,.9,0),4.6,1-ss(q,.15,.4)); shoot((-1.8,-10.5+.6*u,2.3),(4.4,2.4,4.6),24,hand=1.2); lights((3,2,5),1.1,1,(1,.88,.78),(1,.22,.07),2.2); d2('speed',ang=0,k=.6*bump(q,-.3,-.15,0,.2),col=(1,.5,.24)); rhit(t,TREE_HIT,(CUT[0]-.8,CUT[1]-.4,3.0),4.5,1.); SW_.burst(t,TREE_HIT,(CUT[0],CUT[1],3),14,15,.30,70,dirn=(.5,.2,0))
@sh(f1+3.28)
def f1d(t,u):   # it goes over his face
    t2=TREE_HIT-.17+(t-f1-3.28)*.20; q=t2-TREE_HIT; ruins_(t2,'war','cold',.35,wind=.3,crk=.6); az(t2,track(q,[(-.30,WINDS),(.05,SLASHS,'i')]),.3,1.8,0,pi/2-.15,.2,1.,.05,1.,lit=1); zsword(t,1.5); kat(t2,LEANB,KD[0]+.6,KD[1],-pi/2,.2,wide=1,open=.35); h=head(KA); w=(t-f1-3.28)/.46; c=h+V((-.2,-.1,1.02)); CR_[1].set(t,c+V((0,-6+10*w,0)),(0,1,0),(1,0,0),4.2,-1.1,1.1,.40,1.); shoot(h+V((-2.7,-2.9,2.7)),h+V((-.1,.1,.25)),32,hand=.3); lights(h,.7,1,(1,.60,.40),(1,.22,.07),2.8); d2('grade',mode='time',k=.35); FR.set(np.stack([h.x+(FR.u[:,0]-.5)*9,h.y+(FR.u[:,1]-.5)*8,h.z-2+FR.u[:,2]*5],1),.3*(.4+FR.u[:,3]),FR.u[:,4:7]*6+.4*(t-f1)); d2('glow',c,r=4,k=.7,col=(1,.22,.05))
HT['tree']=(f1+3.74,'crimson',4)
@sh(f1+3.74)
def f1e(t,u):   # ninety years of tree
    q=t-TREE_HIT; ruins_(t,'war',wind=1.5,crk=.5,lean=((14,-2),1.2*bump(t-TREE_DOWN,0,.1,.3,.9))); az(t,SLASHS,.3,1.8,0,pi/2-.15,.6,1.,.1,1.,lit=1); zsword(t,1.); e=ss(q,.55,1.75); kat(t,'guard',KD[0],KD[1],-pi/2,1.); r_=go(KA,t,TREE_HIT+.62,TREE_HIT+2.1,(5.0,2.2),(-6.2,-7.5),1.,True); face(KA,t,wide=1,open=.6); SW_.burst(t,TREE_HIT,(CUT[0],CUT[1],3),12,15,.30,70,dirn=(.5,.2,0)); [shock(R1,t,TREE_DOWN,(14,-2,.4),22,.7)]; PU.blast(t,TREE_DOWN,(15,-3,0),17,1.8,.4); P2.blast(t,TREE_DOWN+.1,(11,1,0),12,1.6,.4); S2.burst(t,TREE_DOWN-.1,(14,-1.5,5),11,16,.4,60); d2('leaves',n=46,col=(1,.56,.16),k=1.6*ss(q,.5,1.2)); hit(t,TREE_DOWN,(14,-2.5,1.5),(1,.72,.40),6,.7); shoot((-7.5,-15.5,2.4),(4.6,1.2,5.8),22,hand=1.+2.5*bump(t-TREE_DOWN,0,.04,.15,.6)); lights((4,1,5),1.,1,(1,.76,.56),(1,.26,.09),2.0); d2('glow',(CUT[0],CUT[1],3),r=5,k=.8*math.exp(-q*1.2),col=(1,.24,.06))
def dodge(q,a,b,p,p1): e=ez(a,b,q,2.4); return lerp(p[0],p1[0],e),lerp(p[1],p1[1],e),e
@sh(f1+5.62)
def f1f(t,u):   # he turns the whole blade round himself, twice
    q=t-f1-5.62; ruins_(t,'war',wind=1.5,crk=.5); e=ss(q,.05,.95); X_=lerp(-1.5,-7.2,ss(q,0,1.)); az(t,B(t=(.18,.12,.4),h=(0,0,-.2),l=(.5,1.1,0),r=(1.35,.95,0),el=.3,er=.05,a=(.5,.2),b=(-.4,.2),ka=.6,kb=.3,z=-.25),X_,-4.2,.0,-pi/2-12.57*e,.4,.85,.05,1.2,lit=1,open=.7); p,d,ti_=zsword(t,1.7,.3); a=np.linspace(0,1,34); RR[0].set(t,(X_,-4.2,3.4),10.5*bump(q,.05,.2,.95,1.15),.9); an=AZ.rotation_euler.z; [SR[i].set(t,(X_,-4.2,3.2+.7*i),(1,0,0),(0,1,0),9.6-1.2*i,an+2.2+i*.5,an-1.0+i*.5,.40,.95*bump(q,.04,.15,.9,1.1)) for i in range(3)]
    b=[(-6.2,-7.5),(-9.6,-8.6),(-10.2,-2.4)]; k1_,k2_=ez(.18,.44,q,2),ez(.60,.90,q,2); x=lerp(lerp(b[0][0],b[1][0],k1_),b[2][0],k2_); y=lerp(lerp(b[0][1],b[1][1],k1_),b[2][1],k2_); pose(KA,alive(track(q,[(0,'guard'),(.24,LEANB,'o'),(.50,'crouch'),(.72,'duck','o'),(1.1,'guard')]),t,KA)); put(KA,x,y,1.4*sin(pi*k2_)*(k2_<1),yaw=yw((x,y),(X_,-4.2))); face(KA,t,wide=1,angry=.3,open=.5); PU.blast(t,f1+5.70,(X_,-4,0),13,1.4,.3); d2('embers',n=30,col=(1,.34,.10),k=1.3); d2('warp',(X_,-4.2,3),kind='swirl',r=12,k=.6*bump(q,.1,.3,.9,1.1)); shoot((-4.0+1.2*u,-20.0,4.4),(-7.0,-4.4,3.9),24,hand=1.4); lights((X_,-4,5),1.2,1,(1,.87,.77),(1,.22,.07),2.2)
KE=(-10.6,-1.6)
@sh(f1+6.82)
def f1g(t,u):   # what was behind him
    q=t-CUTC; ruins_(t,'war',wind=1.5,crk=.5); az(t,track(q,[(-.6,'guard'),(-.28,B(t=(-.2,.1,-.8),h=(0,0,.6),l=(1.0,.4,0),r=(2.6,.9,-.4),el=.7,er=.5,a=(.5,.12),b=(-.5,.12),ka=.6,kb=.5,z=-.2)),(.0,SLASHD,'i'),(.45,SLASHD)]),lerp(-5.0,-6.4,ss(q,-.4,0)),-2.6,0,-pi/2-.12,.6,1.,.15,1.2,lit=1,open=.8); zsword(t,1.6,.35); rswing(0,t,CUTC-.16,AZ,.18,9.8,(2.3,-.9),tilt=.75,z=4.0); e=ez(-.20,.14,q,2.4); kat(t,track(q,[(-.6,'guard'),(-.2,'duck','o'),(.2,'land'),(.5,'guard')]),lerp(KE[0],-9.6,e),lerp(KE[1],-6.8,e),pi/2+.5*e,1.,wide=1,open=.5); c0=(-13.4,-1,4.4); rhit(t,CUTC,c0,5,1.1); S2.burst(t,CUTC,c0,13,17,.42,80,dirn=(-.5,.2,0)); PU.blast(t,CUTC+1.35,(-17,1,0),12,1.4,.4); cres(1,t,(-8-22*max(0,q),-1.6,4.4-1*max(0,q)),(-1,0,-.05),(0,.75,.66),4.4,(q>0)*(1-ss(q,.12,.3))); shoot((-10.4,-17.2,1.9),(-8.4,-2.4,5.0),23,hand=1.4+2*bump(q,0,.03,.1,.4)); lights((-8,-2,5),1.2,1,(1,.87,.77),(1,.22,.07),2.2)
KN6=(-1.0,-13.0)
@sh(f1+8.12)
def f1h(t,u):   # and a boot, for the one who only watches the sword
    q=t-KICK; ruins_(t,'war',wind=1.5,crk=.5); az(t,track(q,[(-.4,'chamber'),(-.12,'chamber'),(.0,'kick','i'),(.30,'kick'),(.8,ANG)]),-6.6,-4.6,0,-pi/2+1.0,.6,.9,.25,1.2,lit=1,open=.7); zsword(t,1.2); d_=V((sin(-pi/2+1.0),-cos(-pi/2+1.0),0)); K0=V((-6.6,-4.6,0))+d_*3.4; e=ez(0,.8,q,2); p=K0.lerp(V((*KN6,0)),e) if 0 else K0.lerp(K0+d_*8.5,e); pose(KA,track(q,[(-.3,'block'),(0,'block'),(.04,'gut','x'),(.4,'fly'),(.8,'kneel')])); body(KA,p.x,p.y,2.2*sin(pi*min(1,e*1.02))*(q>0),yaw=yw(p,(-6.6,-4.6)),pitch=-.5*bump(q,0,.1,.5,.8)); face(KA,t,wide=.6,sad=.8,open=.9,angry=.2); hp=(K0.x,K0.y,3.4); rhit(t,KICK,hp,6,1.4); shock(RR[1],t,KICK,hp,5.5,.45,(pi/2,0,yw((0,0),(d_.x,d_.y)))); PU.blast(t,KICK+.55,tuple(p),8,1.2,.4); d2('speed',ang=0,k=.7*bump(q,0,.03,.3,.6),col=(1,.6,.36)); shoot((K0.x+8.2,K0.y-6.2,1.7),(K0.x-.9,K0.y+.2,3.6),25,hand=1.+3*bump(q,0,.02,.12,.5)); lights((K0.x,K0.y,5),1.1,1,(1,.88,.78),(1,.22,.07),2.2)
HT['boot']=(KICK,'fire',8)
# ---- second exchange: from the air
ZA=(0.,8.,13.)
AIRP=B(t=(-.15,0,.2),h=(.30,0,-.1),l=(.35,1.05,0),r=(.9,1.05,0),el=.5,er=.3,a=(.15,.12),b=(-.15,.12),ka=.35,kb=.65)
def airz(t,v=AIRP,p=ZA,k=1.,fl=None,**f): az(t,v,p[0],p[1],p[2]+.4*sin(t*2.2),0,1.,1.,(.12 if fl is None else fl)+.16*sin(t*5.),k,beat=5.,pitch=.12,**{**dict(lit=1),**f})
@sh(f2)
def f2a(t,u):   # he goes where nobody else can go
    q=t-f2; e=ez(.12,1.1,q,2.2); ruins_(t,'war',wind=3,crk=.5,lean=((0,4),1.0*bump(q,.1,.2,.5,1.2))); airz(t,track(q,[(0,'crouch'),(.14,'crouch'),(.3,'castup','x'),(1.0,AIRP)]),(0,lerp(-1,ZA[1],e),lerp(0,ZA[2],e)),1.2); zsword(t,1.3); k=ss(q,.55,1.3); P_=[WZ[i%3].p[[8,27,40,-9][i%4]] for i in range(8)]; [(d2('flare',tuple(p),r=3.4*k,k=.9*k,col=(1,.24,.07))) for p in P_]; RLR.set([[V(P_[i%8])+V((sin(i*2.4)*cos(i*1.1),cos(i*2.4)*cos(i*1.1),sin(i*1.1)))*(4*(1-(t*1.9+i*.37)%1)**.8+.3+1.0*x) for x in np.linspace(0,1,14)] for i in range(32)],.05*k,t=t); PU.blast(t,f2+.14,(0,-1,0),17,1.5,.35); shock(RR[0],t,f2+.14,(0,-1,.4),28,.6); kat(t,track(q,[(0,'kneel'),(.8,'kneel'),(1.2,'guard')]),*KN6,pi,1.,wide=.8,sad=.3); shoot((-4.4,-18.5+.5*u,1.6),(-.2,3,lerp(5,11,e)),21,hand=1.2); lights((0,5,ZA[2]*e+4),1.5,1,(1,.85,.74),(1,.22,.07),2.2); d2('rays',(0,9,ZA[2]*e+5),k=.7*k,col=(1,.32,.10)); d2('embers',n=26,col=(1,.32,.09),k=1.2)
RUNX=lambda e:(lerp(-9.5,10.5,e),-14.2-1.5*sin(e*7.5))
BT0,BT1=f2+1.20,f2+4.35
@sh(f2+1.22)
def f2b(t,u):   # six blades, and one man who refuses to be where they are
    e=min(1,max(0,(t-BT0)/(BT1-BT0))); ruins_(t,'war',wind=2,crk=.5); airz(t,track(((t-BL[0]+.46)%.46)/.46,[(0,SLASHD),(.35,WINDS),(.72,WINDS),(1.,SLASHD,'i')]),k=1.); zsword(t,1.2)
    x,y=RUNX(e); ph_=e*8.6*pi; run(KA,ph_); j=[k for k,b in enumerate(BL) if -.10<t-b<.34]; hop=0
    for k in j: hop=max(hop,sin(pi*min(1,max(0,(t-BL[k]+.10)/.44))))
    put(KA,x,y,1.5*hop,yaw=pi/2+.25*cos(e*7.5)); lift(KA,.07*abs(cos(ph_))); hop>.3 and P(KA,'torso',.35,.4*(-1)**len(j),.3); face(KA,t,wide=.7,angry=.4,open=.6)
    for i,(b,(px,py)) in enumerate(zip(BL,BLP)):
        w=(t-b+.44)/.44
        if 0<=w<1: s0=V((ZA[0]+(-1)**i*3,ZA[1]-1,ZA[2]+4)); g=V((px,py,.7)); d=(g-s0); cres(i+1,t,s0.lerp(g,w),d,d.cross(V((sin(i*2.1),0,cos(i*2.1)))),3.4)
        if i in(0,2,4): rbang(PR if i%4==0 else PR2,S1 if i%4==0 else S2,RR[i//2],t,b,(px,py,0),4.8,i==2) if abs(t-b-.5)<.95 else None
        else: rhit(t,b,(px,py,1),4,.9); PU.blast(t,b,(px,py,0),8,1.,.8,16) if i==1 else P2.blast(t,b,(px,py,0),8,1.,.8,16) if i==3 else None; d2('glow',(px,py,2),r=8,k=1.*bump(t-b,-.01,.02,.10,.5),col=(1,.24,.06))
    cx=x*.86; shoot((cx-1.2+2.0*u,-29.5,2.3),(cx+.6,-8.0,6.4),23,hand=1.5+1.5*max([bump(t-b,0,.03,.1,.4) for b in BL])); lights((x,y,4.5),.9,1,(1,.76,.56),(1,.26,.09),2.2); d2('embers',n=26,col=(1,.34,.10),k=1.2); d2('speed',ang=0,k=.25,col=(1,.6,.36))
HT['blade3']=(BL[2],'crimson',3); HT['blade6']=(BL[5],'fire',4)
@sh(f2+4.35)
def f2c(t,u):   # under the last of them, on his knees
    q=t-f2-4.35; ruins_(t,'war','cold',.30,wind=.6,crk=.5); e=ez(0,1.2,q,1.6); x=lerp(5.5,11.0,e)-3; y=-15.; pose(KA,alive(track(q,[(0,LEANB),(.1,B(t=(-1.05,0,.1),h=(.40,0,-.1),l=(-.7,.95,0),r=(-.6,1.0,0),el=.4,er=.4,a=(.55,.15),b=(.45,.18),ka=1.9,kb=1.9,z=-1.12)),(1.2,B(t=(-1.05,0,.1),h=(.40,0,-.1),l=(-.7,.95,0),r=(-.6,1.0,0),el=.4,er=.4,a=(.55,.15),b=(.45,.18),ka=1.9,kb=1.9,z=-1.12))]),t,KA,.3)); put(KA,x,y,0,yaw=pi/2); face(KA,t,wide=1,open=.4); h=head(KA); w=min(1,q/.95); c=h+V((lerp(9,-8,w),0,1.25)); cres(2,t,c,(-1,0,0),(0,1,.06),4.6,1.,.42,1.15); airz(t,p=(4,14,13)); zsword(t,1.); PU.set([(x-1-.5*i,y+.7*sin(i*2.4),.25+.12*(i%3)) for i in range(14)],[.35+.05*i for i in range(14)],[.45+.03*i for i in range(14)]); d2('sparks',foot(KA),q=(q*3)%1,r=1.8,col=(1,.7,.4),n=12,seed=int(q*3)); shoot(h+V((3.9-.8*u,-4.6,-.2)),h+V((.1,0,.40)),29,hand=.6); lights(h,.8,1,(1,.62,.42),(1,.22,.07),2.8); d2('grade',mode='time',k=.30); d2('glow',c,r=6,k=.8,col=(1,.20,.05)); d2('embers',n=22,col=(1,.34,.10),k=1.)
@sh(f2+5.25)
def f2d(t,u):   # solar flame
    q=t-f2-5.25; k=ez(0,1.0,q,1.8); th=ss(q,1.05,1.40); ruins_(t,'war','redsky',.35*k,wind=2.5,crk=.5+.4*k,rune=k); airz(t,track(q,[(0,AIRP),(.35,B(t=(-.35,0,0),h=(-.30,0,0),l=(2.7,.40,0),r=(2.7,.40,0),el=.25,er=.25,a=(.1,.12),b=(-.2,.12),ka=.3,kb=.5)),(1.05,B(t=(-.45,0,0),h=(-.35,0,0),l=(2.9,.35,0),r=(2.9,.35,0),el=.3,er=.3,a=(.1,.12),b=(-.2,.12),ka=.3,kb=.5)),(1.35,B(t=(.45,0,0),h=(-.2,0,0),l=(1.3,.30,0),r=(1.3,.30,0),el=.1,er=.1,a=(.3,.12),b=(-.3,.12),ka=.3,kb=.5),'i')]),k=1.1,open=.8*k); zsword(t,1.); c=V((0,ZA[1]-1,ZA[2]+16)).lerp(V((1.0,-6,16)),ei(1.1,1.7,q,2)); R_=6.6*k; OR.set(t,c,R_*(1+.03*sin(t*31)),.95); ORC.set(t*1.3,c,R_*.80,.9); RR[1].set(t,c,R_*2.0,.8,(1.1,.3,t)); RR[2].set(t,c,R_*2.5,.6,(1.5,-.5,-t*.7)); s=np.linspace(0,1,34); RT.set([[tuple(c+V((cos(i*.7+x*2.2+t*1.8)*(R_*(3.4-2.4*x)),sin(i*.7+x*2.2+t*1.8)*(R_*(3.4-2.4*x))*.55,sin(i*1.9+x*3)*(R_*(1.6-1.5*x))))) for x in s] for i in range(18)],.20*k*np.sin(pi*s)[None]**.6,t=t); d2('glow',c,r=R_*4,k=1.1*k,col=(1,.22,.05)); d2('flare',c,r=R_*1.7,k=.8*k,col=(1,.36,.12)); d2('rays',c,k=1.1*k,col=(1,.34,.10)); d2('warp',c,kind='pinch',r=R_*3,k=.7*k*(1-th)); shoot((-7.0+.8*u,-19.0,1.4),V((0,6,17)),20,hand=1.+1.5*k); lights((0,ZA[1],ZA[2]+4),1.6,1,(1,.70,.48),(1,.24,.07),2.0); d2('embers',n=34,col=(1,.34,.09),k=1.3)
FW=(1.4,-21.); JP=SUN+.52
def firewall(t,q,r):   # a wall of flame that runs outward along the ground
    a=RF3.r; th=(np.arange(46)+.5)/46*2*pi; R_=r; RF3.set(t,np.stack([SUNP[0]+np.cos(th)*R_,SUNP[1]+np.sin(th)*R_,0*th-.3],1),(4.5+4.0*a[:,5])*min(1,q*6),1.4+.05*R_,al=.95)
@sh(f2+6.62)
def f2e(t,u):   # he runs at the only place it is not: away, and then up
    q=t-SUN; ruins_(t,'war','redsky',.5,wind=3,crk=.9,rune=1.,lean=((*SUNP,),2.2*bump(q,0,.12,.6,1.6))); w=(t-f2-6.62)/.33; c=V((1.0,-6,16)).lerp(V((SUNP[0],SUNP[1],2)),min(1,w)); on=q<0; OR.set(t,c,6.6,on); ORC.set(t*1.3,c,5.2,on); q>=0 and firewall(t,q,2+19*ez(0,1.1,q,1.6)); DR.set(t,(*SUNP,0),17*ez(0,.6,q),.9*(1-ss(q,.4,.95))*(q>0)); PR.blast(t,SUN,(*SUNP,0),20,1.5,.9); PR2.blast(t,SUN+.08,(*SUNP,0),14,1.4,1.4); PK.blast(t,SUN+.25,(*SUNP,0),24,2.6,.9); S1.burst(t,SUN,(*SUNP,0),24,18,.5,90); S2.burst(t,SUN,(*SUNP,0),18,18,.7,80); [shock(R,t,SUN+d_,(*SUNP,.5),r,l) for R,d_,r,l in((RR[0],0,44,.8),(RR[1],.10,30,.7),(R1,.05,54,1.))]; rhit(t,SUN,(*SUNP,4),14,1.6); d2('warp',(*SUNP,3),kind='ring',r=50*ez(0,.9,q),k=1.3*(1-ez(0,.9,q))*(q>0)); d2('glow',(*SUNP,5),r=36,k=1.2*bump(q,-.02,.03,.3,1.2),col=(1,.24,.06))
    a,b=(9.0,-14.),(1.6,3.6); e=min(1,max(0,(t-f2-6.5)/2.0)); x,y=lerp(a[0],b[0],e),lerp(a[1],b[1],e); run(KA,e*7*pi); j=ss(t,JP,JP+.08); jz=5.2*sin(pi*min(1,max(0,(t-JP)/1.05))); j>0 and pose(KA,track(t-JP,[(0,'crouch'),(.12,B(t=(.25,0,.1),h=(-.35,0,0),l=(2.2,.5,0),r=(1.6,.8,0),el=.4,er=.3,a=(1.2,.1),b=(-.5,.1),ka=1.4,kb=.9),'x'),(.8,'fly')])); put(KA,x,y,jz,yaw=yw(a,b)); face(KA,t,wide=1,open=.8); airz(t,p=(0,12,16)); AZ.children[0].hide_render=True; [setattr(w_.o,'hide_render',True) for w_ in WZ]; WB.hide_render=RF.o.hide_render=RF2.o.hide_render=True; D2[:]=[d for d in D2 if not(d[0]=='glow' and d[1][0][1]>8)]; shoot((-5.5+1.2*u,lerp(6.5,14.5,soft(u)),1.6),(x*.7+.4,y-3.5,3.4+jz*.55),21,hand=1.2+3*bump(q,0,.05,.4,1.2)); lights((x,y,jz+5),.9,1,(1,.88,.78),(1,.24,.07),2.8); d2('embers',n=34,col=(1,.34,.09),k=1.4)
HT['sun']=(SUN,'crimson',12)
BLW=f2+8.42
@sh(BLW)
def f2f(t,u):   # it catches him anyway
    q=t-BLW; ruins_(t,'war',wind=2,crk=.8,rune=.5,lean=((*SUNP,),.9*(1-u))); e=ez(0,.85,q,2); p=V((lerp(1.6,KF[0],e),lerp(1.5,KF[1],e),0)); pose(KA,track(q,[(0,'fly'),(.45,ROLL),(.80,'kneel','o'),(1.6,'kneel')])); body(KA,p.x,p.y,3.6*(1-ez(0,.55,q,1.5)) if q<.55 else 0,yaw=pi*(1-ss(q,.55,.8)),pitch=(5.6*ss(q,.05,.72) if q<.72 else 0.)); face(KA,t,sad=.8,open=.8,angry=.3,blink=bump(q,.3,.4,.8,1.)); PU.blast(t,BLW+.5,(0,6,0),9,1.2,.4); P2.set([(p.x+.6*sin(i*2.4),p.y-1.2-.5*i,.3+.1*(i%3)) for i in range(12)],[.35+.05*i for i in range(12)],[.4+.04*i for i in range(12)]) if q>.5 else None; groundfire(t,1.,(0,-11),12,h=1.5); hit(t,BLW+.50,(0,6.5,.8),(1,.62,.32),3.4,.8); shoot((6.6-.4*u,15.5,1.5),(.2,6.6,2.5),26,hand=1.2+2*bump(q,.5,.54,.7,1.)); lights((0,8,4),.9,-1,(1,.76,.56),(1,.24,.07),2.6); d2('embers',n=26,col=(1,.34,.10),k=1.2)
# ---- why are you still breathing
Z7=(0.,-8.)
def walkfire(t,k=1.,c=(0,-14)): groundfire(t,k,c,13,h=1.8); PK.set([(-16+32*((i*.381)%1),-20+6*sin(i*2.4),1+7*((i*.7+t*.10)%1)) for i in range(28)],[1.2+1.4*((i*.31)%1) for i in range(28)],[.45+.4*((i*.7+t*.10)%1) for i in range(28)])
def hurt6(t,q=0.,**f): pose(KA,alive(track(q,[(0,'kneel'),(.7,B(t=(.50,.05,.1),h=(-.35,0,0),l=(.8,.1,0),r=(.7,.15,0),el=.4,er=.5,a=(1.3,.06),b=(-.2,.08),ka=1.4,kb=1.2,z=-.80)),(1.25,B(t=(.24,.10,.1),h=(-.12,-.05,0),l=(.25,.25,0),r=(.40,.22,0),el=.5,er=.8,a=(.45,.1),b=(-.35,.12),ka=.5,kb=.4,z=-.18))]),t,KA,2.)); put(KA,*KF,yaw=0.); face(KA,t,**f); setm(MK,k=.15,al=.6+.4*sin(t*10))
@sh(S_('z7')-.35)
def z7(t,u): ruins_(t,'war',wind=1.5,crk=.7,rune=.4); walkfire(t); s=S_('z7'); go(AZ,t,s-1.0,s+3.0,(0,-13.5),(0,-6.8),AZ['sc']); [P(AZ,b,*v) for b,v in(('armU.R',(-.35,.45)),('armU.L',(.2,.45)))]; P(AZ,'armL.R',.05); AZ.rotation_euler.z=pi; say(AZ,t,'z7',angry=1.,wide=.25,amp=1.15); wz(t,1.,.12); zfire(t,1.); zsword(t,1.,dl=(.25,.62,-.74)); hurt6(t); cu(AZ,u,.30,.18,5.0,38,-.55,4.45); lights(head(AZ),1.2,1,(1,.89,.80),(1,.22,.07),2.8); d2('embers',n=18,col=(1,.32,.09),k=1.)
gu=S_('@getup')
@sh(gu-.06)
def getup(t,u): ruins_(t,'war',wind=1.5,crk=.7,rune=.4); walkfire(t); hurt6(t,t-gu,sad=.5,angry=.4,open=.5+.2*sin(t*8)); az(t,ANG,0,-8.,0,pi,1.,1.,.12,1.); zsword(t,1.); shoot((-5.0+.4*u,14.0,1.35),(.3,7.0,3.1),26); lights(head(KA),.85,1,(1,.80,.60),(1,.28,.10),2.4); d2('embers',n=16,col=(1,.34,.10),k=1.)
@sh(S_('k5')-.10)
def k5(t,u): ruins_(t,'war',wind=1.5,crk=.7,rune=.4); hurt6(t,1.25+.0*u); q=t-S_('k5'); P(KA,'torso',.14-.10*ss(q,0,.4),0,-.05); P(KA,'armU.R',.65,.45); P(KA,'armU.L',.55,.45); say(KA,t,'k5',angry=.75,sad=.6,amp=1.35); cu(KA,u,-.26,-.12,4.8,38,-.30,4.45,hand=2.2); lights(head(KA),.8,1,(1,.80,.60),(1,.28,.10),2.4); d2('lines',head(KA),k=.22,col=(1,.80,.62)); d2('embers',n=14,col=(1,.34,.10),k=1.)
@sh(S_('z8')-.12)
def z8(t,u): q=t-S_('z8'); k=ss(q,.1,1.2); ruins_(t,'war','redsky',.4*k,wind=1.5+2*k,crk=.7+.3*k,rune=.4+.6*k); walkfire(t); az(t,track(q,[(-.1,ANG),(.6,ROARS),(3,ROARS)]),*Z7,0,pi,1.3,1.,.1+.35*k,1.+.3*k,lit=k); say(AZ,t,'z8',angry=1,wide=.35,amp=1.5,lit=k); zsword(t,1.+.6*k); rarcs(t,(*Z7,1),3,9,int(4*k+.5),.09); cu(AZ,u,.26,.12,5.4,32,-.85,4.7,hand=2.6); lights(head(AZ),1.3,1,(1,.87,.77),(1,.22,.07),2.8); d2('lines',head(AZ),k=.45,col=(1,.46,.24)); d2('embers',n=26,col=(1,.32,.09),k=1.3)
# ================================================================ 4. the last blow, and what stops it
LF=ch+2.55
@sh(ch)
def charge1(t,u):   # everything he ever burned, on one edge
    q=t-ch; k=ez(0,1.3,q,2); ruins_(t,'war','redsky',.4+.4*k,wind=3+2*k,crk=1.,rune=1.); az(t,track(q,[(0,ROARS),(.55,RAISE),(3,RAISE)]),0,-9.,0,pi,1.2,1.05,.25+.25*k,1.3,lit=1,open=.7); p,d,ti_=zsword(t,1.8+k,1.0*k+.05); hurt6(t,1.25,wide=1,sad=.6); WS[0].set(t,(0,-19,14),17*k+.01,t*.3,1.3*k,.85); WS[1].set(t,(0,-20,14),25*k+.01,-t*.18,1.3*k,.4); groundfire(t,1.,(0,-13),11,h=1.7); s=np.linspace(0,1,34); RT.set([[(p.x+cos(i*1.26+x*3.4+t*7)*(7.5*(1-x)+.7),p.y+sin(i*1.26+x*3.4+t*7)*(7.5*(1-x)+.7),x*24*k) for x in s] for i in range(5)],.26*k*(np.sin(pi*s)**.5)[None],t=t); S2.hang(t,(0,-9,0),12,10,.35,k,60,3); [bolts(t,ti_+V((0,0,4)),(cos(a)*13,-9+sin(a)*13,.2),(1,.18,.05),2,.12,int(a*7),.22) for a in[(int(t*10)*1.9+i*2.1)%6.28 for i in range(3)] if k>.3]; d2('rays',(0,-18,14),k=1.*k,col=(1,.32,.10)); d2('glow',tuple(ti_),r=15,k=1.*k,col=(1,.22,.05)); shock(RR[0],t,ch+.55,(0,-9,.4),34,.8); shock(RR[2],t,ch+1.1,(0,-9,.4),44,.9); shoot((4.2-.6*u,12.8,1.5),(-.2,-9,9.6),20,hand=1.2+2*k); lights((0,-9,7),1.5,1,(1,.85,.74),(1,.22,.07),2.6); d2('embers',n=40,col=(1,.34,.09),k=1.4); d2('warp',(0,-9,10),kind='heat',r=18,k=.8*k)
def dive(t,y,z=1.2,w=1.,pp=.28,am=.6): az(t,B(t=(-.10,0,-.6),h=(-.12,0,.5),l=(1.1,.7,0),r=(2.75,.55,-.2),el=.5,er=.45,a=(.6,.12),b=(-.6,.12),ka=.8,kb=.9),0,y,z,pi,am,1.,.35,1.2*w,pitch=pp,lit=1,open=1); return zsword(t,2.2*w,.9)
@sh(ch+1.62)
def charge2(t,u):   # nothing in front of it stays standing
    q=t-ch-1.62; e=ei(.05,1.1,q,1.7); y=lerp(-9,-1.5,e); ruins_(t,'war','redsky',.8,wind=5,crk=1.,rune=1.,lean=((0,y),1.2)); dive(t,y,1.0+.8*sin(pi*e)); aer(t,BRACE,1.,wide=1,open=.4,sad=.5); s=np.linspace(0,1,34); RT.set([[(cos(i*1.0+x*3+t*5)*(2.2+3*x),y-x*22,5+sin(i*1.0+x*3+t*5)*(2.2+3*x)) for x in s] for i in range(14)],.55*(1-s)[None],t=t); a=RF3.r; RF3.set(t,np.stack([(np.where(a[:,0]>.5,1,-1))*(2.0+6*a[:,1]**2),y-1-16*a[:,2],0*a[:,0]-.2],1),2.5+4*a[:,5],.9); S1.burst(t,ch+1.7,(0,-8,0),18,16,.4,80,dirn=(0,.6,0)); shoot((-10.5+1.5*u,lerp(-3,6.5,e),2.3),(0,y+2.6,5.4),22,hand=2.6); lights((0,y,6),1.4,1,(1,.85,.74),(1,.22,.07),2.2); d2('speed',ang=0,k=.9,col=(1,.48,.22)); d2('embers',n=40,col=(1,.34,.09),k=1.5)
@sh(LF)
def charge3(t,u):   # what he sees
    q=t-LF; e=ei(0,1.25,q,1.5); y=lerp(-4.5,1.0,e); ruins_(t,'war','redsky',.8,wind=5,crk=1.,rune=1.,lean=((0,y),1.)); dive(t,y,1.6,pp=.20); aer(t,BRACE,1.); KA.children[0].hide_render=True; s=np.linspace(0,1,34); RT.set([[(cos(i*.9+x*2+t*5)*(2.4+4*x),y-x*16,6+sin(i*.9+x*2+t*5)*(2.4+4*x)) for x in s] for i in range(14)],.45*(1-s)[None],t=t); shoot((.35,KF[1]+1.6,3.6),(0,y,7.0),19,hand=2.4); lights((0,y,8),1.5,1,(1,.85,.74),(1,.22,.07),2.2); d2('lines',(0,y,7),k=.8,col=(1,.46,.22)); d2('embers',n=40,col=(1,.34,.09),k=1.6); d2('vignette',k=.3); d2('warp',(0,y,7),kind='heat',r=14,k=.8)
FRZ=ch+3.4; YF=1.2
def frozen(t,t0=None,k=1.):   # one heartbeat, pulled out like glass
    q=t-S_('k6'); tt_=FRZ+max(0,q)*.030; dive(tt_,YF+.10*max(0,q)*.12,1.5,1.,.20,.2); a=FR.u; FR.set(np.stack([(a[:,0]-.5)*18,4+(a[:,1]-.5)*16,.6+a[:,2]*9],1),.55*(.4+a[:,3]),a[:,4:7]*6+.05*q); S2.hang(q*.10+5,(0,4,0),11,8,.20,1,60,2.4); s=np.linspace(0,1,34); RT.set([[(cos(i*1.0+x*3+1.2)*(2.2+3*x),YF-x*20,5.6+sin(i*1.0+x*3+1.2)*(2.2+3*x)) for x in s] for i in range(12)],.40*(1-s)[None]*k,t=tt_)
@sh(S_('k6')-.12)
def k6(t,u):   # behind him the blade is already on its way
    q=t-S_('k6'); k=ss(q,.0,1.0); ruins_(FRZ+q*.05,'redsky','cold',.35+.5*k,wind=.5,crk=1-.4*k,rune=1.); frozen(t); w=BRACE.copy(); w[6]=lerp(1.35,1.0,k); w[9]=lerp(1.55,1.15,k); aer(t,w,.9,wide=.8,sad=.9); w=t; say(KA,t,'k6',wide=.75,sad=1.); P(KA,'head',.02,.03*sin(t*17),.02*sin(t*23)); cu(KA,u,-.34,-.20,4.3,42,-.10,4.5,hand=.5); lights(head(KA),.65,1,(1,.74,.58),(1,.24,.08),2.6); d2('embers',n=14,col=(1,.34,.10),k=.8); d2('grade',mode='time',k=.35*k); d2('vignette',k=.4*k)
@sh(sl)
def slow1(t,u):   # the fire itself forgets to move
    q=t-sl; ruins_(FRZ+q*.05,'cold',wind=0,crk=.45,rune=.6,heat=.4); frozen(t,k=.8); aer(t,BRACE,.3,wide=.8); a=lerp(1.95,1.30,soft(u)); c=V((0,5.0,0)); shoot(c+V((sin(a)*16.5,-cos(a)*16.5,5.4+1.0*u)),c+V((0,0,5.0)),23,hand=.3); [setattr(bpy.data.objects[n],'hide_render',True) for n in('CutStump','CutTop')]; lights((0,6,5),.8,1,(.80,.90,1),(1,.34,.14),2.0); d2('grade',mode='time',k=.72); d2('warp',(0,5,4),kind='ring',r=30*ez(0,.8,q),k=.9*(1-ez(0,.8,q))); d2('vignette',k=.5)
@sh(S_('u1')-.40)
def u1(t,u):   # nobody else can hear it
    q=t-S_('u1'); ruins_(FRZ+.2+q*.05,'cold',wind=0,crk=.4,rune=.5,heat=.4); frozen(t,k=.6); w=BRACE.copy(); w[6]=lerp(1.35,.5,ss(q,.1,1.4)); w[9]=lerp(1.55,.6,ss(q,.0,1.3)); aer(t,w,.3,wide=.7,sad=.3,blink=bump(q,1.0,1.1,1.25,1.4)); cu(KA,u,.16,-.08,3.4,44,-.02,4.62,hand=.3); lights(head(KA),.55,1,(.80,.90,1),(1,.74,.36),1.8); d2('grade',mode='time',k=.72); d2('vignette',k=.6); [d2('ripple',head(KA),r=9*((q*.55+i/3)%1),k=.6*(1-(q*.55+i/3)%1)*(q>-.1)) for i in range(3)]; MG.rise(t,(0,9,1),3,6,.024,.10,ss(q,0,1.2))
vs_=S_('@vision')
def old(t,r='past'): clouds_(t,r,fall=1); [setattr(o,'location',(0,0,-400)) for o in MV['tuft']]
@sh(vs_)
def vision1(t,u):   # two of them, once, on the same side
    q=t-vs_; old(t); first(t,0,g=.10); body(KA,-3.6,0,0,yaw=.10,sc=1.6); [w.set(KA,t,1.,.18*sin(t*2)*(1 if i==0 else .7),0,.12,2.2) for i,w in enumerate(WDK)]; az(t,B(t=(-.05,0,0),h=(-.08,0,.25),l=(.2,.5,0),r=(.2,.45,0),el=.3,er=.2,a=(.05,.12),b=(-.05,.12)),4.4,.6,0,-.10,.8,.9,.12,.5,g=.9,angry=.1,smile=.5); zsword(t,.5,dl=(0,-.5,-.86)); P_=[(cos(pi*(.5+(i-3)*.15))*25,46,17+sin(pi*(.5+(i-3)*.15))*25) for i in range(7)]; [(SEV[k].set(t,p,5.2,t*.2*(1 if i%2 else -1),1.2*ss(q,.08*abs(i-3),.08*abs(i-3)+.35),1.),d2('flare',p,r=5,k=.6,col=ARCH[k])) for i,(k,p) in enumerate(zip(ORDER,P_))]; d2('glow',(0,60,9),r=36,k=.35,col=(1,.74,.32)); d2('rays',(0,60,10),k=.45,col=(1,.76,.38)); FE.drift(t,(0,4,-6),16,26,.7,1.6); shoot((1.4-1.0*u,-22+1.0*u,2.4),(.3,0,7.4),24); lights((0,0,8),1.0,1,(1,.88,.66),(1,.76,.42),1.8); d2('grade',mode='dream',k=1.); d2('flash',k=.8*(1-ez(0,.35,q)),col=(1,.90,.66)); d2('vignette',k=.6); rim((0,16,12),(0,0,5),5200,(1,.74,.36))
@sh(vs_+1.25)
def vision2(t,u):   # the same fist, before it was raised against him
    q=t-vs_-1.25; old(t); k=ez(.10,.34,q); FB=B(t=(.05,0,.35),h=(0,0,-.35),l=(-.1,.35,0),r=(1.55,-.05,0),el=.4,er=.5,a=(.2,.1),b=(-.2,.1)); v=FB.copy(); v[13]=lerp(1.1,.25,k); pose(KA,alive(v,t,KA,.5)); body(KA,-4.25,0,0,yaw=pi/2,sc=1.6); face(KA,t,smile=.7,lit=1); [w.set(KA,t,.7,.1*sin(t*2),0,.1,2.2) for w in WDK]; az(t,v,4.35,.2,.55,-pi/2,.5,.8,.1,.4,smile=.8,angry=.1); p=(fist(KA)+fist(AZ))/2; hit(t,vs_+1.25+.26,p,(1,.62,.26),2.6,.7); d2('rays',(0,40,8),k=.9,col=(1,.76,.38)); d2('glow',(0,40,8),r=26,k=.8,col=(1,.70,.30)); shoot((.6-.5*u,-20.0,6.0),(.3,0,7.2),27,hand=.5); lights((0,0,7),1.6,1,(1,.82,.52),(1,.6,.25),1.8); d2('grade',mode='dream',k=1.); d2('vignette',k=.6); FE.drift(t,(0,4,-2),12,18,.6,1.2)
SPE=vs_+2.05+.34
@sh(vs_+2.05)
def vision3(t,u):   # and a long way down
    q=t-vs_-2.05; old(t); [setattr(o,'location',(cos(i*2.4)*(16+8*(i%3)),32+sin(i*2.4)*13,((i*.137+t*.9)%1)*110-60)) or setattr(o,'scale',(6+(i%4)*2,)*3) for i,o in enumerate(MV['tuft'])]; first(t,2-6*u,'limp',1.6,.55+.25*sin(t*3),.9); body(KA,0,0,2-5*u,yaw=pi+.7+.8*u,pitch=-1.0,sc=1.6); [w.set(KA,t,.75,.55,0,1.0,2.6) for w in WDK]; c=V((0,0,5-5*u)); P_=[c+V((cos(i*.9-1.1)*(26*(1-ez(0,.33,q))+2.4),sin(i*.9)*3,(sin(i*.9+.3)*.5+1.0)*(30*(1-ez(0,.33,q))+3))) for i in range(7)]; LA.set(P_,np.array([tuple(c-p) for p in P_]),4.2,.34); [d2('flare',p,r=3,k=.7,col=ARCH[i]) for i,p in enumerate(P_)]; hit(t,SPE,c,(1,.80,.40),9,1.); FK.burst(t,SPE,c,20,1.0); shoot((-9,-23,-6),(0,0,3-3*u),25,hand=2); d2('speed',ang=90,k=.6,col=(1,.86,.60)); d2('grade',mode='dream',k=1.); d2('vignette',k=.6); lights(c+V((0,0,2)),2.4,1,(1,.78,.46),(1,.6,.25),2.0); d2('flash',k=ei(.62,.95,q),col=(1,.92,.70))
HT['spears']=(SPE,'black',6)
sp=S_('@spread')
@sh(sp)
def spread1(t,u):   # from the wrist to the heart
    q=t-sp; ruins_(FRZ+.4,'cold','wake',.5*u,wind=0,crk=.4,rune=.5,gold=u); frozen(t,k=.4); w=B(t=(-.02,0,.0),h=(.25,0,-.35),l=(.25,.25,0),r=(1.28,.28,.0),el=.3,er=.35,a=(.1,.08),b=(-.1,.1)); aer(t,w,.3,wide=.8); k=.05+1.05*(q/1.30)**1.15; setm(MK,k=k,al=1.,e=4.4); lam=lambda z,b:at(KA,b,(-1.51,-.62,z)); p=lam(2.36,'armL.R').lerp(at(KA,'torso',(-.4,-.9,3.5)),ss(q,.15,1.2)); f=V((0,-1,0)); s=V((1,0,0)); shoot(p+f*(1.5+.8*u)-s*3.7+V((0,0,1.1)),p,36,hand=.8); [setattr(o_,'hide_render',True) for o_ in(FR.o,)]; d2('glow',p,r=2.0,k=.7,col=(1,.74,.30)); d2('flare',p,r=1.6,k=.6,col=G_); lights(p,.45,1,(.85,.92,1),(1,.66,.26),2.4); bolts(t,lam(2.4,'armL.R'),lam(3.6,'armU.R'),(1,.80,.34),2,.022,3,.35); bolts(t,p,p+V((.8,-.2,-.9)),(1,.80,.34),1,.018,5,.4); MG.rise(t,p-V((0,0,1.4)),1.6,3.4,.02,.6,1); d2('grade',mode='time',k=.5*(1-u))
@sh(sp+1.32)
def spread2(t,u):   # what opens is not a boy's eyes
    q=t-sp-1.32; ruins_(FRZ+.4,'cold','wake',.5+.5*u,wind=0,crk=.4,rune=.5+.5*u,gold=1.); k=ss(q,.45,.62); aer(t,B(t=(-.02,0,0),h=(.12-.16*k,0,0),l=(.2,.2,0),r=(.3,.2,0),el=.3,er=.4),.4,blink=bump(q,.05,.18,.38,.48),angry=.35*k); lit((1,.60,.10),4.5*k); setm(MK,k=1.1,al=1,e=3.4+2*k); k>.02 and [setattr(KA.children[0].data.shape_keys.key_blocks['lit'],'value',1)]; cu(KA,u,.14,.02,2.9,46,.0,4.68,hand=.4); lights(head(KA),.5,1,mix((.85,.92,1),(1,.84,.50),k),(1,.66,.24),1.8+k); k>.1 and eyes(KA,(1,.66,.18),.7*k+.8*bump(q,.47,.57,.75,1.2)); d2('warp',head(KA),kind='heat',r=4,k=.5*k); d2('leaves',n=14,col=(1,.80,.40),k=1.3*k); d2('ripple',head(KA),r=14*ez(.47,1.15,q),k=.8*(1-ez(.47,1.15,q))*(q>.47)); [bolts(t,head(KA)+V((s_*.3,-.8,.05)),head(KA)+V((s_*(1.3+.4*sin(t*40)),-.6,.7+.4*cos(t*33))),(1,.86,.46),2,.025,int(s_+3),.35) for s_ in(-1,1) if k>.5]
au=S_('@aura'); HT['aura']=(AU,'gold',14)
def wake_(t,k=1.,**w): ruins_(t,'cold','wake',min(1,.6+k),**{**dict(wind=1.2,crk=.9*k,gold=1.,rune=1.,heat=.3),**w})
def ghostw(t,k,sp=1.,fl=.2): WG.set(KA,t,sp,fl+.10*sin(t*6),k,1.8*min(1,k))   # not wings yet: the memory of wings, and it does not hold
@sh(au)
def aura1(t,u):   # everything that was waiting
    q=t-AU; k=ez(0,.4,q); wake_(t if q>0 else FRZ+.5,k,wind=.2+4*k*(q>0),lean=(KF,2.4*bump(q,0,.12,.55,1.8))); aer(t,track(t-au,[(0,'crouch'),(.44,B(t=(.72,0,0),h=(.30,0,0),l=(.6,.0,0),r=(.6,.0,0),el=1.5,er=1.5,a=(1.25,.12),b=(.35,.12),ka=1.75,kb=1.45,z=-.80)),(.60,ROARS,'x'),(1.9,ROARS)]),1.,lit=1,angry=.6,open=.9*bump(q,0,.1,.9,1.3)); setm(MK,k=1.1,al=1.,e=4); lit()
    y=YF-9.5*ez(0,.85,q,2.4); az(t,track(q,[(0,'blockup'),(.12,'hurt','x'),(1.2,'back')]) if q>0 else 'up',0,y,2.6*sin(pi*min(1,max(0,q)/.85)) if q>0 else 1.5,pi,.8,.9,.5*(q>0),max(.05,1-.7*k),pitch=-.45*bump(q,0,.1,.5,.9),wide=1,open=.8,angry=.2); zsword(t,1.-.8*k)
    if q>0: aeron_gold(t,k,4); rising(t,ez(.05,1.2,q)); mandala(t,ez(0,.8,q),r=11); ghostw(t,1.5*bump(q,.10,.35,.8,1.5),1.,.35)
    hit(t,AU,(*KF,4),(1,.80,.34),10,1.6); [shock(R,t,AU+d,(*KF,z),r,l) for R,d,z,r,l in((R2,0,.4,52,1.0),(R3,.08,2.,38,.8),(R1,.16,.3,64,1.2))]; DG.set(t,(*KF,0),24*ez(0,.8,q),.8*(1-ss(q,.35,1.))*(q>0)); BG.set(t,(*KF,-1),(2.3*k,2.3*k,90),.8*k*(1-ss(q,.8,1.6))*(q>0)); B2.set(t,(*KF,-1),(1.1*k,1.1*k,90),.8*k*(1-ss(q,.6,1.3))*(q>0)); PB.blast(t,AU,(*KF,0),16,1.5,.7); SG.burst(t,AU,(*KF,2),22,9,.24,110); d2('warp',(*KF,3),kind='ring',r=48*ez(0,.8,q),k=1.3*(1-ez(0,.8,q))*(q>0)); d2('rays',(*KF,5),k=1.*bump(q,0,.1,.9,1.6),col=(1,.80,.38)); d2('leaves',n=44,col=(1,.76,.34),k=1.6*k); shoot((-12.4+.8*u,2.8,2.0),(.2,6.0,6.2),19,hand=.6+2*k); lights(head(KA),.6+k,1,(1,.84,.50),(1,.62,.20),2.4)
@sh(au+2.25)
def aura2(t,u):   # the old stones remember him before he does
    q=t-au-2.25; wake_(t,1.); aer(t,B(t=(-.10,0,.05*sin(q)),h=(-.14,0,0),l=(.40,.55,0),r=(.40,.55,0),el=.45,er=.45,a=(.12,.12),b=(-.12,.12),ka=.12,kb=.12),1.4,lit=1,sad=.15); KA.location.z=1.1*ss(u,.0,.6)+.12*sin(t*2); aeron_gold(t,1.,4); rising(t,1.); mandala(t,1.,r=11); MARKS[1].set(t,KA.location+V((0,3.2,5.0)),7.0,-t*.22,1.2*ss(u,.05,.4),.75); fk=1.0*bump(q,.3,.7,1.7,2.4)*(1 if int(t*24)%7 else .35); ghostw(t,fk,.95,.25) if fk>.03 else None; s=np.linspace(0,1,34); RG.set([[(KF[0]+cos(i*1.05+x*4+t*2.6)*(3.4+4.8*x),KF[1]+sin(i*1.05+x*4+t*2.6)*(3.4+4.8*x),.2+15*x) for x in s] for i in range(6)],.095*(np.sin(pi*s)**.5)[None],t=t); S1.hang(t,(0,9,0),16,15,.45,1.,60,5); [setattr(bpy.data.objects[n],'hide_render',True) for n in('CutStump','CutTop')]; az(t,'back',0,-17,0,pi,1.,.7,-.1,.4,wide=1,angry=.0); zsword(t,.3); a=lerp(-1.15,.85,soft(u)); c=V((*KF,0)); shoot(c+V((sin(a)*14.5,-cos(a)*14.5,2.2+1.4*u)),c+V((0,0,5.6)),22,hand=.7); lights(head(KA),1.1,1,(1,.86,.54),(1,.62,.20),2.4); d2('leaves',n=30,col=(1,.80,.40),k=1.2); d2('rays',(*KF,5),k=.6,col=(1,.78,.36)); [bolts(t,(cos(a_)*12,9+sin(a_)*12,.2),(cos(a_)*11.5,9+sin(a_)*11.5,7+3*sin(a_*5)),(1,.84,.42),2,.09,int(a_*9),.2) for a_ in[(int(t*9)*1.9+i*2.1)%6.28 for i in range(3)]]
@sh(S_('k7')-.22)
def k7(t,u): q=t-S_('k7'); wake_(t); w=B(t=(.10,0,0),h=(.34-.30*ss(q,1.2,2.0),0,-.15*sin(q*1.5)),l=(1.05,.12,0),r=(1.10,.12,0),el=.95,er=.95,a=(.1,.1),b=(-.1,.1)); w[6]+=.03*sin(t*31); w[9]+=.03*sin(t*27); aer(t,w,1.4); face(KA,t,lit=1,sad=.7,wide=.3,open=min(1,.85*talk(t,'k7'))); aeron_gold(t,.7,1,.35); rising(t,1.); cu(KA,u,-.22,.06,4.8,42,-.15,4.35); lights(head(KA),.75,1,(1,.86,.56),(1,.62,.20),2.2); d2('leaves',n=16,col=(1,.80,.40),k=.9)
BKZ=B(t=(-.14,0,0),h=(-.05,0,0),l=(1.1,.25,0),r=(.7,.45,0),el=.9,er=.3,a=(.1,.1),b=(-.2,.12),ka=.2,kb=.2)
@sh(S_('z9')-.16)
def z9(t,u): wake_(t); aer(t,'open',1.,lit=1); aeron_gold(t,.9,0); q=t-S_('z9'); az(t,BKZ,0,-6.4-.6*ss(q,.2,1.),0,pi,.7,.55,-.22,.35,angry=0.); say(AZ,t,'z9',wide=1,sad=.6,angry=.0); zsword(t,.25,dl=(0,-.5,-.86)); cu(AZ,u,.16,.10,4.4,42,-.15,4.5,hand=.5); lights(head(AZ),1.1,1,(1,.84,.54),(1,.62,.22),2.0); d2('embers',n=14,col=(1,.76,.34),k=.8)
@sh(S_('z10')-.20)
def z10(t,u):   # he has never walked backwards before
    wake_(t); aer(t,'open',1.,lit=1); aeron_gold(t,.9,0); s=S_('z10'); go(AZ,t,s-.2,s+3.4,(0,-10.2),(0,-7.0),AZ['sc']); AZ.location.y=-17.2-AZ.location.y+0.; AZ.rotation_euler.z=pi; P(AZ,'torso',-.14,.03*sin(t*21)); P(AZ,'armU.L',1.2,.15); P(AZ,'armL.L',1.0); P(AZ,'armU.R',.5,.45); wz(t,.42,-.28); zfire(t,.30); say(AZ,t,'z10',wide=1,sad=1.,angry=0.); P(AZ,'head',0,.02*sin(t*19),.10*sin(t*3.1)); zsword(t,.2,dl=(0,-.5,-.86)); cu(AZ,u,-.24,-.14,4.7,38,-.30,4.45,hand=1.6); lights(head(AZ),1.1,-1,(1,.84,.54),(1,.62,.22),2.0); d2('embers',n=16,col=(1,.76,.34),k=.9)
sp_=S_('@step'); T1=sp_+.70; T2=sp_+3.62
RDY=B(t=(.25,0,-.2),h=(-.1,0,.1),l=(.3,.4,0),r=(.3,.4,0),el=.7,er=.7,a=(.4,.1),b=(-.35,.1),ka=.5,kb=.4,z=-.22)
@sh(sp_)
def step1(t,u):   # he was there
    q=t-sp_; wake_(t); on=t<T1; on and (aer(t,track(q,[(0,'open'),(.5,RDY)]),.8,lit=1,angry=.6),aeron_gold(t,1.,3)); blink_(t,T1,(*KF,0),(1,.80,.36)); az(t,track(q,[(0,BKZ),(.45,RAISE),(.72,ZSM,'i')]),0,lerp(-8.6,1.6,ei(.30,.72,q,2)),0,pi,1.,.9,.1,.8,wide=.6,open=.8); zsword(t,1.); rswing(0,t,sp_+.62,AZ,.15,9.4,(2.3,-.7),z=3.9); f=lambda g:(pose(g,RDY),put(g,*KF,yaw=0.,sc=1.)); not on and ghost(0,f,.95*(1-ss(q,.75,1.35))); PB.blast(t,T1,(*KF,0),7,.9,.6,16); SG.burst(t,T1,(*KF,3),12,8,.16,60); S1.hang(t,(*KF,0),13,13,.30,1-.7*ss(q,.7,1.2),70,2.6); shoot((-9.4,13.2,2.0),(0,5.2,4.9),23,hand=1.); lights((0,6,5),1.,1,(1,.84,.52),(1,.62,.20),2.0); d2('warp',(*KF,3),kind='pinch',r=8,k=1.2*bump(q,.5,.70,.74,1.05)); d2('speed',ang=0,k=.5*bump(q,.5,.66,.8,1.1),col=(1,.88,.6))
ZC=(0.,-1.4)
PTS=[(0,9),(-8.6,4.4),(-9.0,-5.2),(-1.5,-10.2),(7.6,-7.6),(8.8,1.6),(2.6,7.4),(-6.2,3.4),(-7.4,-6.4),(0,-10)]; NP=len(PTS)-1
def path_(s): s=min(max(s,0),NP-.001); i=int(s); a,b=V((*PTS[i],0)),V((*PTS[i+1],0)); return a.lerp(b,s-i)
S2A,S2B=sp_+1.22,sp_+3.40
@sh(S2A)
def step2(t,u):   # a line of gold, drawn round and round a man who cannot follow it
    q=t-S2A; wake_(t,wind=2.); s=NP*ss(u,0,1); i=int(s); az(t,B(t=(.12,0,.5*sin(q*7)),h=(-.05,0,.9*sin(q*6)),l=(.8,.6,0),r=(1.5,.8,0),el=.7,er=.3,a=(.4,.15),b=(-.4,.15),ka=.5,kb=.5,z=-.25),*ZC,0,pi-9.2*ss(u,.05,.95),1.,.85,.1+.12*sin(t*9),.8,wide=1,open=.7,angry=.5); zsword(t,1.3,.2); S__=np.linspace(max(0,s-3.6),s,34); RG.set([[tuple(path_(x)+V((0,0,2.4+.8*j+.5*sin(x*5+j)))) for x in S__] for j in range(6)],.34*np.linspace(.1,1,34)[None],t=t); an=AZ.rotation_euler.z; [SR[m].set(t,(*ZC,3.4+.5*m),(1,0,0),(0,1,0),8.8-m,an+1.8+m*.4,an-1.0+m*.4,.40,.85*bump(u,.08,.16,.85,.95)) for m in(0,1)]
    for j in range(5):
        k=i-j
        if 0<=k<NP: p,p2=PTS[k],PTS[k+1]; f=lambda g,p=p,k=k:(pose(g,('land','guard','sweep','back','crouch','guard','land','guard','sweep')[k]),put(g,*p,yaw=yw(p,ZC),sc=1.)); ghost(j,f,.95*max(0,1-(s-k)/4.6))
    for k in range(NP): tk=S2A+(S2B-S2A)*math.acos(1-2*min(1,max(0,k/NP)))/pi; blink_(t,tk,(*PTS[k],0),(1,.80,.36),3.6); 0<=t-tk<.30 and (d2('flare',(PTS[k][0],PTS[k][1],3),r=4,k=1-(t-tk)/.3,col=G_),bolts(t,(PTS[k][0],PTS[k][1],3),(PTS[k][0]*.35,PTS[k][1]*.35-1,4.5),(1,.86,.46),2,.07,k,.2))
    a=lerp(.75,-.9,soft(u)); c=V((*ZC,0)); shoot(c+V((sin(a)*19.0,-cos(a)*19.0,6.6)),c+V((0,.6,3.8)),21,hand=1.8); lights((*ZC,5),1.1,1,(1,.84,.52),(1,.62,.20),2.0); d2('lines',(*ZC,4),k=.32,col=(1,.90,.62)); d2('leaves',n=30,col=(1,.80,.40),k=1.4); S1.hang(t,(0,0,0),17,12,.35,.8,60,9)
@sh(S2B)
def step3(t,u):   # behind you
    q=t-T2; wake_(t,.8,wind=.4); az(t,track(q,[(-.2,'guard'),(0,B(t=(.10,0,0),h=(-.05,0,0),l=(.8,.5,0),r=(1.3,.5,0),el=.7,er=.4,a=(.4,.1),b=(-.4,.1),ka=.4,kb=.4,z=-.2)),(.95,B(t=(0,0,.1),h=(0,0,.55),l=(.5,.5,0),r=(.8,.5,0),el=.6,er=.4,a=(.2,.1),b=(-.2,.1),ka=.2,kb=.2,z=-.08))]),0,ZS+.6,0,pi,.6,.14,-.55,.4,angry=.2,wide=.6+.4*max(0,min(1,u)),open=.4,lookL=ss(q,.5,.8)); zsword(t,.6); q>0 and (pose(KA,alive(track(q,[(0,'land'),(.5,'stand')]),t,KA,.5)),put(KA,*KB,yaw=pi),face(KA,t,lit=1,angry=.6),aeron_gold(t,1.,3)); blink_(t,T2,(*KB,0),(1,.80,.36)); s=np.linspace(0,1,34); RG.set([[(7.0*sin(pi*x)*(1+.05*j),lerp(8,KB[1],x),1.4+.9*j) for x in s] for j in range(6)],.42*s[None]*(1-ss(q,.4,1.1)),t=t); PB.blast(t,T2,(*KB,0),6,.8,.4,14); shoot((-13.0+.5*u,-6.0,2.4),(0,-6.1,4.9),18,hand=.5); lights((0,-4,5),.9,1,(1,.84,.54),(1,.62,.20),2.2)
def turned(t,q,a=0.,b=1.,k=.5): az(t,track(q,[(a,'guard'),(b,B(t=(-.10,0,.1),h=(-.05,0,0),l=(1.0,.45,0),r=(.9,.5,0),el=.8,er=.5,a=(.3,.1),b=(-.35,.1),ka=.3,kb=.4,z=-.12))]),0,ZS+.6,0,lerp(pi,0,ss(q,a,b)),.8,.45,-.25,k,angry=.1,wide=1,open=.5); zsword(t,.4)
S4=sp_+4.62
@sh(S4)
def step4(t,u):   # he turns. too late. seen through his eyes
    q=t-S4; wake_(t,1.,wind=.4); pose(KA,alive(track(q,[(0,'stand'),(.65,B(t=(.05,0,-.4),h=(0,0,.35),l=(.7,.2,0),r=(-.5,.35,0),el=.6,er=1.6,a=(.35,.1),b=(-.35,.1),ka=.35,kb=.35,z=-.18)),(1.05,CASTP,'x'),(1.6,CASTP)]),t,KA,.4)); put(KA,*KB,yaw=pi); face(KA,t,lit=1,angry=.7); aeron_gold(t,1.,3); k=ss(q,.5,1.2); mandala(t,1.,(KB[0],KB[1],0),8); gather(t,k) if q>.45 else None; MARKS[1].set(t,(KB[0],KB[1]-3.4,5.2),6.4*k+.01,t*.4,1.2*k,.8); a=lerp(-1.3,0,ez(0,.55,q)); c=V((.4,ZS-.4,5.4)); shoot(c,c+V((sin(a)*9,-cos(a)*9,-.45)),25,hand=1.6); lights(head(KA),.95,1,(1,.86,.56),(1,.62,.20),2.2); d2('whip',dx=700,k=1-ez(0,.35,q)); eyes(KA,(1,.74,.26),.7*ss(q,.4,.7)); MG.rise(t,(*KB,0),3.4,9,.05,.45,1)
# ---- the star
HT['star']=(BM,'gold',16); HT['stone']=(GREAT_HIT,'white',9)
def caster(t,k=1.,rec=0.): v=CASTP.copy(); v[0]-=.25*rec; v[9]+=.35*rec; pose(KA,alive(v,t,KA,.5)); put(KA,KB[0],KB[1]-.9*rec,yaw=pi); face(KA,t,lit=1,angry=.9,open=.7*rec); aeron_gold(t,k,4)
@sh(bu)
def burst1(t,u):   # no sound. a star in the palm of his hand
    q=t-bu; ruins_(t,'wake','cold',.45,wind=0,crk=.6,gold=1.,rune=.6,heat=.2); turned(t,2.); caster(t,.8); p=gather(t,.55+.75*ss(q,0,1.0)); shoot(p+V((6.8,-2.4,-.5)),p+V((-.3,.35,.45)),32,hand=.4+1.6*u); lights(p+V((0,1.5,0)),.8,1,(1,.86,.56),(1,.62,.20),1.8); [MARKS[i].set(t,p+V((0,1.2+.9*i,0)),(1.7+.9*i)*ss(q,.1+.15*i,.4+.15*i),t*(1.4-2.8*(i%2)),1.2,.95) for i in(1,2)]; arcs(t,p-V((0,0,1.2)),1.5,2.4,(1,.86,.46),6,.045); d2('vignette',k=.6*u); S1.hang(t,(KB[0],KB[1],0),9,8,.18,1.,50,2.4)
def ribbonwake(t,y,L,q,w=.36,n=9): s=np.linspace(0,1,34); RG.set([[(cos(i*.7+a*9+t*9)*(1.6+2.2*a),y+L*a,5.2+sin(i*.7+a*9+t*9)*(1.6+2.2*a)) for a in s] for i in range(n)],w,t=t)
@sh(bu+1.08)
def burst2(t,u):   # starburst
    q=t-BM; k=ez(0,.35,q); ruins_(t,'flash','wake',ss(q,.25,1.),wind=3,crk=1.,gold=1.,rune=1.,heat=.2,lean=((0,-6),2.4*bump(q,0,.10,.7,1.5))); caster(t,1.,k*(1-.4*u)); y=lerp(ZS+.6,14,ez(0,1.2,q,2))
    if q>0: az(t,'gut' if q<.35 else 'fly',0,y,2.4*ss(q,0,.5),0,.5,.8,.75*ss(q,0,.3),.25,pitch=-.55*ss(q,0,.4),wide=1,open=1,sad=1,angry=0); zsword(t,.2)
    else: turned(t,2.)
    p=palm(); hit(t,BM,p+V((0,1.5,0)),(1,.80,.34),13,1.8); BG.set(t,p,(3.2*k*(1-.6*ss(q,.6,1.2)),)*2+(52,),.95*(q>0)*(1-ss(q,.75,1.2)),(-pi/2,0,0)); B2.set(t,p,(1.7*k,1.7*k,52),.95*(q>0)*(1-ss(q,.55,1.0)),(-pi/2,0,0)); [shock(R,t,BM+d,p+V((0,1.5+z,0)),r,l,(pi/2,0,0)) for R,d,z,r,l in((R2,0,0,12,.8),(R3,.07,4,9.5,.7),(R1,.16,9,8,.7))]; OG.set(t,p+V((0,1,0)),5.0*ez(0,.3,q)*(1-ss(q,.35,.8)),.95*(q>0)); PB.blast(t,BM,(0,-7,0),16,1.4,.8); PU.blast(t,BM+.03,(0,-4,0),20,1.6,.4); S1.burst(t,BM,(0,-6,0),20,20,.45,90,dirn=(0,.9,0)); SG.burst(t,BM,p,26,6,.24,110,dirn=(0,.8,0)); s=np.linspace(0,1,34); q>0 and RG.set([[p+V((sin(i*.7+a*9+t*9)*(1.6+2.2*a),36*a*min(1,q*3),cos(i*.7+a*9+t*9)*(1.6+2.2*a))) for a in s] for i in range(12)],.36*(1-ss(q,.6,1.1)),t=t); ghostw(t,1.4*bump(q,0,.06,.35,.9),1.,.4) if q>0 else None; d2('glow',p,r=32,k=1.6*(1-ss(q,.3,1.1))*(q>0),col=(1,.78,.34)); d2('warp',p,kind='ring',r=64*ez(0,.8,q),k=1.5*(1-ez(0,.8,q))*(q>0)); d2('rays',p,k=1.1*(1-ss(q,.4,1.0))*(q>0),col=(1,.84,.46)); d2('leaves',n=50,col=(1,.78,.36),k=1.8); arcs(t,p+V((0,3,-2)),4,5,(1,.88,.50),7,.12); shoot((9.2,-16.0,3.0),(0,-4.6,5.2),19,hand=2.4); lights((0,-4,5),2.2*(1-.5*u),1,(1,.84,.50),(1,.62,.20),1.6)
@sh(bu+2.36)
def burst3(t,u):   # carried the whole way
    q=t-bu-2.36; G0=GREAT_HIT-bu-2.36; e=ei(0,G0,q,1.2); y=lerp(9,33.0,e); ruins_(t,'wake','dusk',.3,wind=3,crk=.8,gold=1.,rune=.8,heat=.2,lean=((0,36),1.4*bump(t-GREAT_HIT,0,.1,.3,.8))); az(t,B(t=(.55,0,.1),h=(.3,0,0),l=(1.75,.4,0),r=(1.9,.35,0),el=.15,er=.1,a=(1.2,.1),b=(1.0,.14),ka=.2,kb=.4) if t<GREAT_HIT else 'limp',.2*sin(t*20),y,2.6,0,.5,.85,.9,.25,pitch=-.35,wide=1,open=1,sad=1,angry=0); zsword(t,.2); s=np.linspace(0,1,34); RG.set([[(sin(i*.9+a*5+t*8)*(1.2+1.8*a),y-1-18*a,5.8+cos(i*.9+a*5+t*8)*(1.2+1.8*a)) for a in s] for i in range(9)],.42*(1-.8*s)[None],t=t); PB.set([(1.4*sin(i*2.4),y-3-i*1.0,5+1.4*cos(i*2.1)) for i in range(20)],[.6+.08*i for i in range(20)],[.35+.03*i for i in range(20)]); FR.set(np.stack([(FR.u[:,1]-.5)*8,y-2-15*FR.u[:,0],2+8*FR.u[:,2]],1),.7*(.4+FR.u[:,3]),FR.u[:,4:7]*6+t*5); [setattr(bpy.data.objects[n],'hide_render',True) for n in('CutStump','CutTop')]; hit(t,GREAT_HIT,(0,34.6,6.4),(1,.78,.38),7.5,1.1); S2.burst(t,GREAT_HIT,(0,35,8),18,20,.75,80,dirn=(0,-.5,0)); shock(R3,t,GREAT_HIT,(0,34.4,6.4),19,.6,(pi/2,0,0)); shoot((9.6,y-9.5,2.2),(.3,y+1.2,6.0),22,hand=2.4); lights((0,y,5),1.2,1,(1,.84,.54),(1,.62,.20),2.0); d2('speed',ang=0,k=.9*(t<GREAT_HIT),col=(1,.92,.72))
HT['stone']=(GREAT_HIT,'white',9)
def rubble(t): S2.burst(t,GREAT_HIT,(0,35,8),18,20,.75,80,dirn=(0,-.5,0))
@sh(GREAT_HIT+.18)
def burst4(t,u):   # stones that nobody alive had ever seen move
    q=t-GREAT_HIT; ruins_(t,'wake','dusk',.35+.3*u,wind=2.5,crk=.6,gold=1.,rune=.6*(1-u),heat=.2,lean=((0,36),2.2*bump(q,0,.12,.45,1.6))); rubble(t); S1.burst(t,GREAT_HIT+.25,(0,35,3),11,18,.6,80); az(t,'limp',0,30.8,max(-1.6,4.6-9*q*q),0,.4,.55,-.35,.10,pitch=lerp(-.3,-.6,min(1,q*2)),blink=1,sad=1,open=.5,angry=0); PU.blast(t,GREAT_HIT,(0,35,4),24,2.3,.8); P2.blast(t,GREAT_HIT+.5,(0,31,0),20,2.2,.5); PK.blast(t,GREAT_HIT+.2,(0,40,2),16,2.6,1.2,12); shock(R1,t,GREAT_HIT,(0,33.6,6),26,.7,(pi/2,0,0)); shock(R3,t,GREAT_HIT+.05,(0,32,.3),44,1.); shock(R2,t,GREAT_HIT+.18,(0,32,.4),60,1.3); FR.burst(t,GREAT_HIT,(0,32,6),17,.8); d2('warp',(0,35,6),kind='ring',r=44*ez(0,.8,q),k=1.2*(1-ez(0,.8,q))); d2('leaves',n=44,col=(1,.66,.28),k=1.6); shoot((-5.0+.6*u,9.0,4.4),(0,35,7.6),22,hand=1.+2.6*(1-ss(q,.2,1.2))); lights((0,30,5),1.2,1,(1,.86,.62),(1,.66,.28),1.6); d2('glow',(0,34,6),r=20,k=1.*(1-ss(q,.1,.9)),col=G_)
@sh(bu+5.60)
def burst5(t,u):   # what is left of the evening
    q=t-bu-5.6; ruins_(t,'wake','dusk',.4+.4*u,wind=.7,crk=.5*(1-.6*u),gold=1.,rune=.4*(1-u),heat=.2); w=B(t=(.05,0,.15-.1*u),h=(.12*u,0,-.25*u),l=(-.05,.2,0),r=(1.5-.45*u,.08,0),el=.3,er=.15+.7*u,a=(.25,.08),b=(-.25,.1),ka=.2,kb=.2,z=-.08); pose(KA,alive(w,t,KA,1.6)); put(KA,*KB,yaw=pi); face(KA,t,lit=1,wide=.4*u,sad=.4*u,open=.25+.1*sin(t*5)); aeron_gold(t,.75-.3*u,1,.45); PU.set([(4*sin(i*2.4),-5+30*((i*.381)%1),.5+1.8*((i*.7+t*.12)%1)) for i in range(26)],[.9+.7*((i*.31)%1) for i in range(26)],[.55+.35*u]*26); ME.rise(t,(0,2,0),14,9,.06,.2,1); p=palm(); PD.set([p+V((.2*sin(i),0,.4+.35*i)) for i in range(8)],[.16+.05*i for i in range(8)],[.5+.05*i for i in range(8)]); shoot((-5.8+.5*u,-3.0,3.2+.3*u),(.3,-10.0,4.1),30); lights(head(KA),.75,1,(1,.86,.60),(1,.66,.28),2.0); d2('embers',n=20,col=(1,.72,.30),k=1.)
# ================================================================ 5. recognition
sm=S_('@smoke'); GRZ=(0.,28.8); KR=(0.,20.6)
def aft(t,**k): ruins_(t,'dusk',**{**dict(wind=.5,crk=.10,gold=1.,rune=.15,heat=.1),**k}); rubble(t)
def dust_(t,k=1.,y=30):   # never between the lens and a face
    P_=[(6*cos(i*1.7),y+7*sin(i*2.4+.1*t),.5+3.4*((i*.37+t*.05)%1)) for i in range(26)]; PU.set(P_,[(.8+1.1*((i*.31)%1))*k*(0. if y==33 and -5<p[0]<3 and p[1]<30 else 1.) for i,p in enumerate(P_)],[.55+.35*((i*.7+t*.10)%1) for i in range(26)]); ME.rise(t,(0,27,0),10,8,.05,.16,.8)
def soul(t,v=KNE,fl=-.42,k=.12,sp=.34,am=1.6,**f): az(t,v,*GRZ,0,0,am,sp,fl,k,g=.55,**{**dict(angry=0.),**f}); FR.drift(t,(0,28,0),7,9,.4,1.0,.8)
def judge_(t,v='stand',**f): pose(KA,alive(v,t,KA,.6)); put(KA,*KR,yaw=pi); face(KA,t,**{**dict(lit=1,angry=.35),**f}); aeron_gold(t,.5,1,.28)
@sh(sm)
def smoke1(t,u):   # two lights in the dust
    q=t-sm; aft(t); go(KA,t,sm-.6,sm+3.4,(0,6),(0,KR[1]-1.6)); face(KA,t,lit=1,angry=.4); aeron_gold(t,.5,1,.28); y=KA.location.y; dust_(t,1.1,y+3.5); eyes(KA,(1,.74,.26),.8); shoot((-1.6,y+9.4,2.4),(0,y-.2,4.2),32); lights(head(KA),.55,1,(1,.86,.60),(1,.70,.32),2.4)
@sh(sm+1.35)
def smoke2(t,u):   # he tries. his knees decide
    q=t-sm-1.35; aft(t); soul(t,track(q,[(0,RUBB),(.45,RUBB),(1.1,HALFUP),(1.6,HALFUP)]),wide=.4,sad=.7,open=.5+.2*sin(t*7)); zsword(t,.1,dl=(.25,.93,-.25)); dust_(t,.8,33); S1.burst(t,sm+1.5,(0,30,2),4,14,.4,30); shoot((-3.6+.4*u,21.2,1.7),(0,29,3.3),29,hand=.8); lights(head(AZ),1.,1,(1,.84,.58),(1,.50,.24),2.2)
@sh(S_('z11')-.14)
def z11(t,u): aft(t); soul(t,HALFUP); say(AZ,t,'z11',wide=1,sad=.7,angry=0); zsword(t,.1,dl=(0,-.5,-.86)); dust_(t,.6,35); cu(AZ,u,-.28,-.16,4.4,40,-.25,3.95); lights(head(AZ),1.1,1,(1,.84,.56),(1,.60,.28),2.2)
@sh(S_('k8')-.24)
def k8(t,u): aft(t); judge_(t,B(t=(.10,0,.05),h=(.16,0,0),l=(.08,.16,0),r=(.10,.16,0),el=.2,er=.25,a=(.05,.07),b=(-.05,.07))); face(KA,t,lit=1,angry=.55,open=min(1,.8*talk(t,'k8'))); eyes(KA,(1,.74,.26),.55); shoot((-1.8+.3*u,25.8,2.2),(.05,20.6,4.45),34); lights(head(KA),.6,1,(1,.86,.60),(1,.66,.28),2.4); d2('embers',n=12,col=(1,.76,.34),k=.7)
kn=S_('@kneel')
@sh(kn)
def kneel_(t,u):   # nobody asked him to
    q=t-kn; aft(t); dn=B(t=(.42,0,0),h=(.32,0,0),l=(.55,.10,0),r=(.40,.12,0),el=.5,er=.4,a=(1.50,.05),b=(-.05,.05),ka=1.55,kb=1.60,z=-1.02); soul(t,track(q,[(0,HALFUP),(.75,KNE),(1.2,dn),(1.6,dn)]),sad=.6,blink=.6*u); judge_(t); zsword(t,.12,dl=(0,lerp(-.5,-.2,ss(q,.2,.9)),-.86)); hit(t,kn+.80,(-2.2,27.4,.4),(1,.60,.3),2.2,.5); PU.blast(t,kn+.72,(*GRZ,0),5,.8,n=12); shoot((10.4,17.2+.4*u,5.6),(.2,25.2,3.0),23); lights((0,26,4.6),1.,1,(1,.86,.62),(1,.70,.32),2.2)
@sh(S_('z12')-.10)
def z12(t,u): aft(t); v=KNE.copy(); v[3]=-.28; soul(t,v); say(AZ,t,'z12',wide=.8,sad=1,angry=0); dust_(t,.6,35); judge_(t); shoot((2.3,17.2,5.9),(.0,28.6,4.0),31); lights(head(AZ),1.1,1,(1,.84,.56),(1,.66,.32),2.0)
sk_=S_('@sky')
@sh(sk_)
def skyw(t,u): aft(t); v=KNE.copy(); v[3]=lerp(-.28,-.75,ss(u,.1,.7)); v[0]=.20-.35*ss(u,.1,.7); soul(t,v,sad=.8,wide=.4,open=.3); d2('rays',(0,40,34),k=.5*u,col=(1,.80,.48)); cu(AZ,u,-.72,-.60,5.4,34,-1.1,4.0); lights(head(AZ),1.1,1,(1,.86,.62),(1,.70,.38),2.2)
CRY1=B(t=(-.20,0,-.1),h=(-.30,0,0),l=(.10,.9,0),r=(2.95,.12,0),el=.5,er=.10,a=(1.50,.05),b=(-.05,.05),ka=1.55,kb=1.60,z=-1.02)
SGC=(1,.40,.12)
@sh(S_('z13')-.10)
def z13(t,u): q=t-S_('z13'); aft(t,wind=1.5+u); k=ss(q,.0,.6); az(t,track(q,[(-.1,KNE),(.40,CRY1,'o')]),*GRZ,0,0,1.6,lerp(.34,1.,k),lerp(-.42,.45,k),.15+.95*k,g=.55+.5*k,lit=k); say(AZ,t,'z13',angry=.3,wide=.7,sad=.7,amp=1.5,lit=k); p=fist(AZ)+V((0,0,1.6)); OR.set(t,p,1.7*ss(q,.2,.9)); ORC.set(t,p,1.1*ss(q,.2,.9)); OG.set(t,p,2.3*ss(q,.4,1.1),.5); d2('glow',p,r=9,k=.9*k,col=SGC); d2('flare',p,r=6*k,k=.9*k,col=SGC); shoot((-3.4,20.0,1.7),(0,28.7,6.2),24,hand=2.); lights(head(AZ),1.2,1,(1,.76,.50),(1,.36,.14),2.4); s=np.linspace(0,1,34); RT.set([[p+V((cos(i*1.05+x*6+t*6)*(1.2+3.4*(1-x)**.6)*min(1,3*(1-x)),sin(i*1.05+x*6+t*6)*(1.2+3.4*(1-x)**.6)*min(1,3*(1-x)),-8*(1-x))) for x in s] for i in range(5)],.11*k,t=t); d2('embers',n=22,col=(1,.44,.14),k=1.1)
si=S_('@signal'); SIG=si+.12
@sh(si)
def signal1(t,u):   # one line of fire and gold, straight up
    q=t-SIG; k=ez(0,.25,q); aft(t,wind=2.5,crk=.5*k,rune=k,gold=.35,lean=(GRZ,1.6*bump(q,0,.1,.4,1.2))); az(t,CRY1,*GRZ,0,0,1.6,1.05,.45,1.1,lit=1,open=.9,angry=.3); p=fist(AZ)+V((0,0,1.4)); q>0 and (BR.set(t,p,(1.5,1.5,130*k),.95),B2.set(t,p,(.65,.65,130*k),.95)); hit(t,SIG,p,(1,.46,.14),7,1.3); shock(RR[0],t,SIG,(*GRZ,.4),34,.9); shock(RR[2],t,SIG+.08,(p.x,p.y,18),13,.7); shock(RR[1],t,SIG+.30,(p.x,p.y,28),20,.9); PRT.set(t,(p.x,p.y,36),14*k+.01,t*.5,1.3*k,.8,flat=True); PU.blast(t,SIG,(*GRZ,0),12,1.3); pose(KA,alive(B(t=(-.12,0,.1),h=(-.35,0,0),l=(.5,.3,0),r=(1.3,-.05,.1),el=.6,er=1.1,a=(.1,.1),b=(-.3,.12),ka=.1,kb=.3),t,KA)); put(KA,*KR,yaw=pi); face(KA,t,lit=1,wide=.6,open=.4); aeron_gold(t,.35,0,.22); s=np.linspace(0,1,34); RT.set([[(p.x+cos(i*1.26+x*9-t*9)*2.3,p.y+sin(i*1.26+x*9-t*9)*2.3,p.z+36*x*k) for x in s] for i in range(5)],.28,t=t); shoot((8.8,12.0,1.1),(.4,27.2,11.6),18,hand=1.5); lights((0,26,5),1.3,1,(1,.78,.50),(1,.36,.14),2.0); d2('glow',(p.x,p.y,16),r=20,k=.7*k,col=SGC)
@sh(si+1.42)
def signal2(t,u):   # nobody has told him anything
    q=t-si-1.42; aft(t,wind=2.,crk=.4,rune=.8,gold=.35); az(t,CRY1,*GRZ,0,0,1.6,1.05,.45,1.,lit=1,open=.6); BR.set(t,fist(AZ)+V((0,0,1.4)),(1.5,1.5,130),.95); pose(KA,alive(B(t=(-.10,0,.05),h=(-.38*ss(u,.0,.6),0,.0),l=(.3,.3,0),r=(.5,.3,0),el=.5,er=.6,a=(.1,.1),b=(-.2,.12),ka=.1,kb=.2),t,KA)); put(KA,*KR,yaw=pi); face(KA,t,lit=1-ss(u,.4,.8),wide=.6,sad=.8,open=.35); setm(MK,k=.6-.4*u,al=.8); cu(KA,u,-.24,-.16,4.6,42,-.45,4.4); lights(head(KA),.75,1,(1,.70,.46),(1,.40,.16),2.6); d2('embers',n=16,col=(1,.46,.16),k=1.)
SG2=si+2.55
@sh(SG2)
def signal3(t,u):   # through the clouds
    q=t-SG2; clouds_(t,'redsky','cloud',.55,fall=1); z=lerp(-70,95,ei(0,1.0,q,1.3)); e=ez(.42,1.3,q)
    for i,o in enumerate(MV['tuft']): a=i*2.4; R_=(4+6*(i%4))+(7+2.5*(i%4))*e; o.location=(cos(a)*R_,sin(a)*R_,-12+4*(i%3)); o.scale=(6.5+2*(i%3)-1.5*e,)*3; o.rotation_euler=(.3*e,0,i*.8+e)
    BR.set(t,(0,0,-90),(1.5,1.5,max(1,z+90)),.95); B2.set(t,(0,0,-90),(.65,.65,max(1,z+90)),.95); OR.set(t,(0,0,z),2.8); OG.set(t,(0,0,z),3.6,.4); shock(RR[0],t,SG2+.42,(0,0,-6),46,1.1); shock(R3,t,SG2+.56,(0,0,8),26,.9); d2('flare',(0,0,z),r=11,k=.9,col=SGC); d2('rays',(0,0,-4),k=.7*e,col=(1,.50,.20)); shoot((18,-60,2+7*u),(0,0,4+16*u),26,roll=.06*(1-u)); lights((0,0,4),3,1,(1,.66,.40)); MR.rise(t,(0,0,-30),10,70,.18,.5,1)
# ================================================================ 6. the throne
th_=S_('@throne'); SGA=th_+2.15
def star6(t,k): OR.set(t,SG_,1.2*k); ORC.set(t,SG_,.8*k); OG.set(t,SG_,1.7*k,.45); WS[0].set(t,SG_+V((0,.3,0)),3.8*k+.01,t*.25,1.2*k,1.); MARKS[1].set(t,SG_+V((0,.6,0)),5.6*k+.01,-t*.4,1.2*k,.55); d2('glow',SG_,r=10,k=.8*k,col=SGC); d2('flare',SG_,r=5.5*k,k=.9*k,col=SGC); MR.rise(t,SG_-V((0,0,4)),4,9,.08,.2,k); MG.rise(t,SG_-V((0,0,4)),4,9,.06,.2,k)
def seated(t,bl=1.,v=None,fold=.10,**f): s=SE['sc']; pose(SE,alive(v if v is not None else SITS,t,SE,.35)); put(SE,SEAT[0],SEAT[1]+.2,SEAT[2]-2*s+.35,yaw=0,sc=s); face(SE,t,blink=bl,**f); [w.set(SE,t,fold+.03*sin(t*.9+i),-.10*(i-1),0,.0,ruffle=.3) for i,w in enumerate(WSE)]
@sh(th_)
def city2(t,u):   # where the light was going
    show('heaven'); mood(t,'heav','hush',.5); isles_(t); q=t-th_; z=lerp(-60,60,ei(0,.5,q,1.2)); c=(10,150); BR.set(t,(*c,-90),(1.7,1.7,max(1,z+90)),.95); B2.set(t,(*c,-90),(.75,.75,max(1,z+90)),.9); OR.set(t,(*c,z),3.6); d2('flare',(*c,z),r=16,k=.9,col=SGC); shock(RR[0],t,th_+.38,(*c,-20),80,1.4); shock(R2,t,th_+.70,(*c,20),44,1.2); d2('rays',(*c,40),k=.8*ss(q,.5,.9),col=(1,.56,.24)); birds(t,(-10,70,22),18); shoot((-22+3*u,2+6*u,17),(12,170,34),24,hand=.6); lights((0,60,20),.1)
@sh(th_+1.18)
def sits2(t,u):   # he does not move. he does not have to
    q=t-th_-1.18; hall_(t,'hush',sh=.16); op=ss(t,SGA+.35,SGA+.75); w=SITS.copy(); w[3]=.16-.18*op; seated(t,1-op,w,wide=.0); k=ez(SGA,SGA+.45,t); k>0 and star6(t,k); hit(t,SGA,SG_,(1,.50,.18),5,.9); shock(RR[0],t,SGA,SG_,20,.8,(pi/2,0,0)); MG.rise(t,(0,40,0),16,26,.07,.05,.8); shoot(V((-6.2,33.0+3.2*soft(u),9.2)),V((0,59,16.4)),25,hand=.4); lights(head(SE),1.2+.8*k,-1,mix((1,.86,.66),(1,.66,.40),k),(.70,.80,1),1.8); op>.05 and eyes(SE,(1,.78,.34),.8*op)
@sh(S_('s3')-.14)
def s3(t,u): hall_(t,'hush',sh=.12); w=SITS.copy(); w[3]=-.02; seated(t,0,w); say(SE,t,'s3',wide=.45,sad=.25); MR.rise(t,(0,54,8),6,14,.05,.1,1); cu(SE,u,-.24,-.16,4.4,42,-.12,4.62,hand=.4); lights(head(SE),1.25,1,(1,.72,.46),(.70,.80,1),1.8)
ri=S_('@rise')
@sh(ri)
def rises(t,u):   # six wings, and the light goes round him
    q=t-ri; hall_(t,'hush','hall',.3*u,sh=.16); star6(t,1.); upright(t,q,angry=.2,wide=.2); MG.rise(t,(0,54,8),12,26,.08,.12,1); FE.burst(t,ri+1.05,(0,58,17),16,.8); shock(R3,t,ri+1.05,(0,56,8.2),30,1.1); d2('rays',(0,64,26),k=.8*ss(q,.9,1.8),col=(1,.88,.58)); D2[:]=[d for d in D2 if d[0]!='flare']; shoot((4.6-.8*u,31.0,4.2),(0,57,16.0+2.5*u),21,hand=.5); lights(head(SE),1.8,1,(1,.82,.56),(1,.86,.6),1.8)
@sh(S_('s4')-.30)
def s4(t,u): hall_(t,'hush','hall',.3,sh=.14); upright(t,9.); face(SE,t,angry=.35,smile=.12,open=min(1,.75*talk(t,'s4'))); MG.rise(t,(0,54,8),10,20,.06,.1,1); cu(SE,u,.18,.08,4.6,42,-.35,4.56,d1=3.9,hand=.4); lights(head(SE),1.4,-1,(1,.80,.52),(.75,.84,1),1.8); eyes(SE,(1,.78,.34),.45)
se=S_('@seven'); SV=[se+.40+.40*i for i in range(4)]
@sh(se)
def seven(t,u):   # one, three, five, all of them, and one small man under them
    q=t-se; n=sum(ss(t,a,a+.28) for a in SV); hall_(t,'hush','redhall',.40*ss(u,.3,1.),lit_=n,sh=.10); upright(t,9.); face(SE,t,angry=.3); MG.rise(t,(0,50,0),20,40,.10,.05,1); [shock((R1,R3,R2,R3)[i],t,a,(0,62,24+3*i),14+6*i,.9,(pi/2,0,0)) for i,a in enumerate(SV)]; e=u*u*(3-2*u); shoot(V((0,32,5.6)).lerp(V((0,-26,4.6)),e),V((0,60,20)).lerp(V((0,62,29)),e),21,hand=.5); lights(head(SE),1.5,1,(1,.84,.56),(.7,.8,1),1.6); d2('rays',(0,72,34),k=.9*ss(q,1.6,2.4),col=(1,.80,.56)); d2('fade',k=float(t>=S_('@black')-.02))
@sh(S_('@black'))
def black(t,u): old(t,'redsky'); d2('fade',k=1.); shoot((0,-52,2),(0,0,6),30)
@sh(S_('@end'))
def end(t,u): old(t,'redsky'); MR.rise(t,(0,0,-20),22,44,.16,.10); MARKS[0].set(t,(0,0,8),14,0,1.2*ss(u,.0,.3),.45); WS[0].set(t,(0,2,8),21,t*.06,1.2*ss(u,.05,.4),.22); shoot((0,-52,2),(0,0,6),30)
# ================================================================
SH.sort(key=lambda s:s[0]); SH[0]=(0.,SH[0][1])
for a,k in((OPN,.9),(do+2.4,.3),(po+.95,.3),(LD,1.4),(la+1.93,.5),(gb+.80,.4),(GR1,.9),(CR0,1.2),(rv+2.60,.5),(li+.75,.4),(f1+.24,.4),(HIT1,1.4),(TREE_HIT,.5),(TREE_DOWN,.9),(f1+5.9,.3),(CUTC,.7),(CUTC+1.45,.5),(KICK,1.1),(f2+.14,.6),*[(b,.6) for b in BL],(SUN,1.7),(SUN+1.7,.5),(BLW+.5,.6),(ch+.55,.6),(ch+1.7,.8),(vs_+1.51,.3),(SPE,.5),(AU,1.6),(T1,.35),*[(S2A+(S2B-S2A)*math.acos(1-2*k/NP)/pi,.18) for k in range(1,NP)],(T2,.3),(BM,1.9),(GREAT_HIT,1.7),(GREAT_HIT+.55,.7),(GREAT_HIT+1.5,.5),(SIG,.8),(SG2+.42,.4),(SGA,.3),(ri+1.05,.3),*[(a,.35) for a in SV]): BEATS.append((a,k))
INK={}
for t,s,n in[(h if len(h)==3 else (*h,3)) for h in HT.values()]:
    f0=int(math.ceil(t*FPS-1e-6)); INK.update({f0+j:(s,j,n) for j in range(n)})
if __name__=='__main__':
    json.dump(dict(ink=INK,hits={k:(v[0],v[2] if len(v)==3 else 3) for k,v in HT.items()},shots=[(round(a,3),f.__name__) for a,f in SH],beats=BEATS,marks=dict(OPN=OPN,LD=LD,GR1=GR1,CR0=CR0,HIT1=HIT1,TREE_HIT=TREE_HIT,TREE_DOWN=TREE_DOWN,CUTC=CUTC,KICK=KICK,BL=BL,SUN=SUN,JP=JP,BLW=BLW,LF=LF,SPE=SPE,AU=AU,T1=T1,S2A=S2A,S2B=S2B,NP=NP,T2=T2,S4=S4,BM=BM,GREAT_HIT=GREAT_HIT,SIG=SIG,SG2=SG2,SGA=SGA,SV=SV)),open(W+'/plan.json','w'))
    if sys.argv[1:2]!=['plan']: main([(a,f) for a,f in SH],[a for a,_ in SH]+[END],INK)
