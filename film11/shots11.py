# ================================================================ EPISODE 6, SHOT BY SHOT. Run inside film11.py
MARKS_T={}; MA_=MARKS_T.__setitem__
IS=dict(k=(1,.84,.78),r=(1,.17,.07)); HV=dict(k=(1,.95,.86),r=(1,.82,.52)); LB=dict(k=(1,.90,.74),r=(.50,.68,1)); NT=dict(k=(.90,.84,1),r=(1,.66,.28)); CC=dict(k=(1,.94,.86),r=(1,.78,.44)); WR=dict(k=(1,.88,.72),r=(.55,.72,1)); WGL=dict(k=(1,.90,.70),r=(1,.66,.22))
FL=lambda t0,c,k=.7,d=.10: (lambda t:0<=t-t0<d and d2('flash',k=k*(1-(t-t0)/d),col=c))
def sway(p0,p1,u): return V(p0).lerp(V(p1),soft(u))
def whip_(q,d=.22,dx=700,dy=0): 0<=q<d and d2('whip',k=(1-q/d)**1.6,dx=dx,dy=dy)
AP=lambda m,k:ap(m,k)
WH_=(1,.96,.88)
# ---------------------------------------------------------------- where they are
AH=(0.,40.); VP=(6.6,47.4,0.); YA=yw(AH,VP); YR=pi; YV=yw(VP,AH)
def he(t,v='stand',yaw=YR,x=0.,y=40.,**f): me(t,v,x,y,0,yaw,.8,**{**dict(wind=.10),**f})
def vz(t,v=KSTAND,yaw=YV,**f): vk(t,v,*VP,yaw,**{**dict(lit=1,sc=1.9),**f})
SHOWP=B(t=(-.04,0,-.28),h=(.10,0,.20),l=(.18,.48,0),r=(1.25,.60,.0),el=.40,er=.25,a=(.10,.14),b=(-.10,.14))
def emb_(n=14): d2('embers',n=n,col=(1,.34,.10),k=.8)
# ================================================================ 1. the memory that heaven buried
op=S_('@open'); O2=op+2.9; O3=op+4.9
def fe1(t,p,sz=1.2,rt=(0,0,0),g=.6): FG1.set([p],sz,[rt]); d2('glow',p,r=3.2*sz,k=.55*g,col=(1,.64,.20)); d2('flare',p,r=1.2*sz,k=.35*g,col=G_)
@sh(0.)
def op1(t,u):   # nothing. and then one feather
    show(); mood(t,'dark9'); q=t; k=ss(q,1.2,2.6); p=V((.5*sin(q*1.5),0,3.4-1.15*q)); fe1(t,p,1.15,(.9*sin(q*1.5),.55+.5*cos(q*1.5),.5*sin(q*.9)),.15+.95*k); lights(p+V((0,0,.6)),.30*ss(q,.1,.9)+.25*k,1,(1,.80,.50),(1,.60,.22),1.2*ss(q,.1,.8)); MGO.rise(t,(0,0,-3),4,8,.022,.12,k); shoot((.5-.3*u,-9.5,.4),(.1,0,.6-.2*u),34,hand=.3); d2('vignette',k=.5)
@sh(O2)
def op2(t,u):   # the sign it fell from
    show(); mood(t,'dark9'); q=t-O2; k=ez(0,.7,q); p=V((.3*sin(q*1.3),0,1.1-.5*q)); fe1(t,p,1.25,(.5*sin(q*1.5),.7+.3*cos(q*1.5),.4*sin(q)),1.); halo_(t,(0,9,.6),7.4*k+.1,1.*k,3); FSI[3].set(t,(0,14,.6),19*k+.1,-t*.08,1.5,.5*k); d2('glow',(0,9,.6),r=16,k=.40*k,col=(1,.60,.16)); d2('rays',(0,8,.6),r=26,k=.55*k,col=(1,.74,.32)); shock(R2,t,O2,(0,8,.6),26,1.1,(pi/2,0,0)); FL(O2,(1,.80,.40),.55,.18)(t); MGO.rise(t,(0,3,-6),11,15,.045,.25,k); lights(p+V((0,0,.6)),.6,1,(1,.84,.56),(1,.60,.22),1.6); shoot((.9-.9*u,-10.5-2*soft(u),-.4),(0,2,.8),26,hand=.4)
HT['sign']=(O2,'fire',2); BEATS.append((O2,.5)); MA_('sign0',O2)
@sh(O3)
def op3(t,u):   # back, and back, and there is a hall round it, and two people who are not friends and not enemies
    q=t-O3; e=ez(0,1.7,q,2.2); hallp(t,win=1.2); he(t,'stand'); vz(t,KSTAND); p=V((0,42.4,7.6-.45*q)); fe1(t,p,.95,(.6*sin(q),.8,.3),1-.7*ss(q,1.2,2.6)); k=1-ss(q,.8,2.2); halo_(t,(0,44.5,7.6),6.8,1.*k,3) if k>.02 else None; d2('rays',(0,44,7.6),r=22,k=.5*k,col=(1,.74,.32)); q<.5 and d2('blur',p,k=.8*(1-q/.5)); shoot(V((.4,35.5,7.2)).lerp(V((-3.8,20.5+1.2*u,5.6)),e),V((0,43,7.4)).lerp(V((1.9,46,6.2)),e),26,hand=.4); lights(head(KA),.8,-1,**IS); lights(head(VK),1.5,1,**IS); emb_(18)
MA_('pull',O3)
@sh(S_('k1')-.12)
def k1(t,u): hallp(t); he(t,B(t=(.04,0,-.10),h=(-.10,0,-.10),l=(.10,.16,0),r=(.10,.16,0),el=.45,er=.45,a=(.06,.07),b=(-.06,.07)),YA); say(KA,t,'k1',angry=.55,sad=.30,wide=.15); goldeyes(.45); cu(KA,u,-.36,-.22,4.9,42,-.12,4.5,hand=.4); lights(head(KA),.62,-1,k=(1,.86,.78),r=(1,.30,.12),re=1.7); emb_()
@sh(S_('v1')-.15)
def v1(t,u): hallp(t,near=60.,win=1.3); he(t,'stand',YA); vz(t,KLEAN); say(VK,t,'v1',angry=.15,sad=.45,lit=1); cu(VK,u,.34,.18,5.2,40,-.60,4.5,hand=.3); lights(head(VK),2.0,1,**IS); emb_(12)
re_=S_('@relic')
@sh(re_-.05)
def rel1(t,u):   # he only has to lift his hand
    q=t-re_; k=ss(q,.25,1.2); hallp(t,rel=.5*k); he(t,'stand',YR,lookR=.3); vz(t,track(q,[(-.1,KSTAND),(.45,SHOWP),(9,SHOWP)]),angry=.2); shoot(sway((-3.2,35.8,5.4),(-2.5,36.6,5.5),u),(2.6,46.5,7.0),26,hand=.4); lights(head(VK),1.8,1,**IS); lights(head(KA),.5,1,**IS); k>0 and wrings(t,(RELIC.x,RELIC.y,RELIC.z-3),2.2,3.,.6*k,.05,1.5); emb_()
MA_('relicwake',re_+.25)
@sh(S_('v2')-.05)
def v2(t,u):   # it has been waiting longer than either of them
    q=t-S_('v2'); hallp(t,rel=.5+.5*u); he(t,'stand',YR); vz(t,SHOWP); say(VK,t,'v2',sad=.3,angry=.1,lit=1); p=V(RELIC); FSI[0].set(t,p+V((0,1.2,0)),3.4*ss(u,0,.5)+.01,t*.3,1.5,.8*ss(u,0,.5)); wrings(t,(p.x,p.y,p.z-3),2.3+.5*u,3.,.6+.4*u,.06,2.,n=5); MGO.rise(t,(p.x,p.y,p.z-3.5),2.6,7,.03,.4,u); shoot(sway((-3.6,40.0,5.9),(-2.5,39.0,6.1),u),(3.2,47.2,7.3),30,hand=.3); lights(head(VK),1.6,-1,k=(1,.86,.66),r=(1,.22,.08)); emb_(10)
di=S_('@dive'); DV2=AP('@dive',.58); REACH=B(t=(.08,0,-.15),h=(-.12,0,.08),l=(.15,.20,0),r=(1.62,.02,0),el=.3,er=.08,a=(.35,.06),b=(-.25,.08),ka=.2,kb=.1,z=-.06)
@sh(di)
def dive1(t,u):   # he touches it, and the hall lets go of him
    q=t-di; d=DV2-di; k=ss(q,.30,d); hallp(t,'king9','gold10',k,rel=1.,shk=.6*k); he(t,track(q,[(-.1,'stand'),(.30,REACH,'o'),(9,REACH)]),YR,y=42.9,wind=.3+1.2*k,wide=.9*k,lit=1); vz(t,SHOWP,angry=.1); goldeyes(.4+1.3*k); c=(0,42.9,0); hit(t,di+.30,RELIC,(1,.74,.30),2.6,1.,(1,1,1)); shock(R2,t,di+.30,(0,45,5.),16,.7,(pi/2,0,0)); shock(R3,t,di+.42,(0,43,.3),20,.8); wrings(t,c,2.6,3.,k+.05,.14,3.,n=10,tilt=.5); AG.set(t,c,1.15,k+.02,.7*k); MGO.rise(t,c,4,11,.05,.9,k); FSI[0].set(t,(0,42.9,.08),6*k+.01,t,1.5,k,flat=True); arcs(t,c,1.9,7,(1,.84,.42),int(5*k),.06); setm(MK,k=.2+k,al=1.,e=4); shoot(sway((-6.6,38.8,4.4),(-5.0,37.2,4.0),u),(.6,43.8,4.9),27,hand=.8+1.5*k); lights(head(KA),.8+k,1,k=(1,.88,.64),r=(1,.66,.24),re=2.2); d2('blur',(0,44,5),k=.5*k)
HT['touch']=(di+.30,'fire',3); BEATS.append((di+.30,.9)); MA_('touch',di+.30)
@sh(DV2)
def dive2(t,u):   # through the light. every ring is a year
    show(); mood(t,'wargold','white',u); q=t-DV2; c=V((0,0,0)); z=q*55
    for i in range(4): y=6+((i*16-z)%64); FSI[i].set(t,(0,y,0),5.4+.05*y,t*(1.2-.6*i),1.5,min(1,(64-y)/20))
    for i,g_ in enumerate(GRD): y=10+((i*32+8-z)%64); g_.set(t,(0,y,0),9,-t*.9,1.5,.7*min(1,(64-y)/20))
    s=np.linspace(0,1,40); RWG.set([[(cos(i*.285*1.0+x*1.6+t*2.5)*(3.2+2.6*(i%3)),60*x-4,sin(i*.285+x*1.6+t*2.5)*(3.2+2.6*(i%3))) for x in s] for i in range(22)],.14*np.ones(40)[None],t=t*3); FGO.set(np.stack([np.cos(FGO.u[:,0]*6.28+t)*(2+4*FGO.u[:,1]),(FGO.u[:,2]*60-z*1.3)%60,np.sin(FGO.u[:,0]*6.28+t)*(2+4*FGO.u[:,1])],1),.7,FGO.u[:,3:6]*6+t*3)
    d2('lines',(0,40,0),k=.7); d2('glow',(0,50,0),r=34*(.4+1.6*u),k=1.0,col=(1,.92,.70)); d2('blur',(0,40,0),k=.8); shoot((0,-4,0),(0,40,0),20,roll=.6*q); d2('flash',k=max(0,(u-.55)/.45)**1.5,col=WH_)
MA_('fall',DV2)
# ================================================================ 2. heaven before the betrayal
hv=S_('@heaven'); H1=hv+.95; H2=hv+(E_('@heaven')-hv)*.55; H3=hv+(E_('@heaven')-hv)*.77
SVD=DEFP[0].copy(); SVD[5]+=.45; FP=(-2.9,4.6); SP=(2.9,4.6); YF=.92; YS=-.92
def pair(t,fv=None,sv=None,yf=YF,ys=YS,fsay=None,ssay=None,ff={},sf={},sp=.30,**k): fa(t,fv if fv is not None else B(t=(-.02,0,0),h=(0,0,-.45),l=(.10,.20,0),r=(.12,.20,0),el=.30,er=.35,a=(.04,.07),b=(-.04,.07)),*FP,0,yf,sp,-.42,.12,sayl=fsay,**ff); ang(0,t,sv if sv is not None else SVD,*SP,0,ys,sp,-.42,.10,sayl=ssay,**sf)
def petals_(k=.7,n=16): d2('petals',n=n,col=(1,.90,.66),k=k)
def sunray(k=.5): d2('rays',(-170,560,330),k=k,col=(1,.90,.66)); d2('flare',(-170,560,330),r=46,k=.45*k,col=(1,.88,.6))
@sh(hv)
def hv0(t,u):   # he opens his eyes, and they are older than he is
    q=t-hv; heav_(t,flock=0); k=1-ss(q,.12,.42); pair(t,ff=dict(blink=k,wide=.3*(1-k))); cu(FA,u,-.56,-.44,2.9,52,.02,4.72,hand=.2); lights(head(FA),.20,-1,**HV); d2('flash',k=max(0,1-q/.35),col=WH_); k<.5 and eyes(FA,(1,.76,.26),.55)
MA_('arrive',hv)
@sh(H1)
def hv1(t,u):   # everything that was lost, all at once
    q=t-H1; heav_(t); e=soft(u); sunray(.75); petals_(.5); shoot(crv([(70,-150,96),(40,-60,60),(4,30,44),(-20,96,52)],e),V((-10,190,30)).lerp(V((10,620,74)),e),20,hand=.5,roll=.10*sin(u*3)); birds(t,(10,60,50),16)
MA_('aerial',H1)
@sh(H2)
def hv2(t,u):   # low between the temples, where the water is made of light
    q=t-H2; heav_(t); e=soft(u); sunray(.6); petals_(.8); shoot(crv([(-4,96,26),(8,120,18),(22,156,22)],e),V((40,200,16)).lerp(V((0,420,60)),e),21,hand=.6,roll=-.12+.20*u); q<.3 and d2('whip',k=(1-q/.3)*.5,dx=500,dy=0)
MA_('falls',H2)
@sh(H3)
def hv3(t,u):   # and two friends, who still have all of it
    heav_(t); pair(t,yf=pi-.15,ys=pi+.15,sp=.42); e=soft(u); sunray(.6); petals_(.9); shoot(V((15,-27,17)).lerp(V((9,-30,13.5)),e),V((0,10,6.6)).lerp(V((0,14,8.4)),e),23,hand=.4); feathers(t,(0,4,0),10,14,.42,1.,.6)
@sh(S_('s1')-.10)
def s1a(t,u): heav_(t); pair(t,ssay='s1',sv=B(t=(.0,0,-.10),h=(.02,0,.42),l=(.10,.24,0),r=(.95,.35,0),el=.25,er=.75,a=(.03,.06),b=(-.03,.06)),sf=dict(smile=.6),ff=dict(smile=.35,lookL=.2)); petals_(); sunray(.45); shoot(sway((-1.9,-9.0,6.0),(-.7,-8.6,6.2),u),(0,5,6.3),27,hand=.4); lights(head(SE),.18,-1,**HV); lights(head(FA),.16,1,**HV)
@sh(S_('s1')+1.75)
def s1b(t,u): heav_(t); pair(t,ssay='s1',sf=dict(smile=.55)); cu(SE,u,.62,.46,4.9,42,-.05,4.55,hand=.3); lights(head(SE),.22,1,**HV); petals_(.5,10)
@sh(S_('k2')-.15)
def k2a(t,u): heav_(t); pair(t,fsay='k2',ff=dict(smile=.55)); cu(FA,u,-.62,-.46,4.8,42,-.02,4.55,hand=.3); lights(head(FA),.22,-1,**HV); petals_(.5,10)
@sh(AP('k2',.52))
def k2b(t,u):   # the people he means
    heav_(t); pair(t,fsay='k2',ff=dict(smile=.5),sf=dict(smile=.3)); petals_(); sunray(.5); shoot(sway((-3.4,-7.4,3.0),(-2.2,-8.0,2.8),u),(-.9,5,8.4),24,hand=.4); lights(head(FA),.16,-1,**HV)
@sh(S_('@smile')-.10)
def smi(t,u): heav_(t); k=ss(u,.1,.6); pair(t,sf=dict(smile=.15+.75*k,blink=bump(u,.30,.38,.44,.54))); cu(SE,u,.52,.42,3.9,46,.0,4.62,hand=.25); lights(head(SE),.20,1,**HV); petals_(.5,10)
se_=S_('@seven'); SV2=AP('@seven',.42); SV3=AP('@seven',.70); ZF=66.
FORM=[(-7.4,3.,2.4),(7.4,3.,2.4),(-10.,7.,10.),(10.,7.,10.),(-5.6,11.,17.5),(5.6,11.,17.5),(0.,14.,25.)]; FPL=(0,2,3,4,5,6,1)   # who flies where
def above(t,k=1.,sp=.92,w=1.,fac=0.,faces={},y0=0.):
    fa(t,FLOATP,0,y0,ZF+.5*sin(t*1.1),0,sp,.06,.45,lag=.05,wind=0 if 0 else 0,smile=.35) if 0 else fa(t,FLOATP,0,y0,ZF+.5*sin(t*1.1),0,sp,.06,.14,lag=.05,smile=.35)
    for i,j in enumerate(FPL): x,y,z=FORM[i]; ang(j,t,DEFP[j]*.6+np.array(FLOATP)*.4,x,y0+y,ZF+z+.5*sin(t*1.0+i*1.3),-.035*x,sp,.06,.08,am=1.2,fire=.35,**({1:dict(angry=.3,smile=.3)}.get(j,dict(smile=.25))))
    wheel(t,(0,y0+18,ZF+15),17*k,k); GRD[0].set(t,(0,y0+24,ZF+15),36*k,-t*.07,1.5,.75*k); MGO.rise(t,(0,y0+6,ZF-9),22,26,.07,.16,1.); feathers(t,(0,y0+4,ZF-8),20,24,.6,1.1)
@sh(se_)
def sv1(t,u):   # eight of them, and nobody in heaven was afraid of anything
    q=t-se_; heav_(t,'eden','edeng',.7); above(t,ez(.0,1.1,q)); sunray(.5); d2('rays',(0,22,ZF+15),r=46,k=.16,col=(1,.80,.40)); shoot(crv([(-17,-20,ZF-5),(-8,-26,ZF+1),(0,-29,ZF+8)],soft(u)),(0,6,ZF+13),21,hand=.5); lights((0,-3,ZF+8),.8,1,**HV); petals_(.5)
MA_('eight',se_)
@sh(SV2)
def sv2(t,u):   # past every face
    heav_(t,'eden','edeng',.7); above(t,1.); e=soft(u); shoot(crv([(13,-7.5,ZF+17),(13.5,-8.,ZF+9.5),(1.5,-12.5,ZF+6.6)],e),crv([(7,10,ZF+18),(8.2,5,ZF+9.5),(-1.2,1,ZF+6.8)],e),26,hand=.4); lights((6-8*u,-4,ZF+8),.16,1,**HV)
@sh(SV3)
def sv3(t,u):   # from so far away that you can see what they were: one thing
    heav_(t,'eden','edeng',.8); above(t,1.); GRD[1].set(t,(0,32,ZF+15),56,t*.04,1.5,.55); d2('rays',(0,22,ZF+15),r=80,k=.20,col=(1,.80,.40)); sunray(.35); shoot(V((8,-48,ZF-10)).lerp(V((14,-84,ZF-18)),soft(u)),V((0,30,ZF+6)),21,hand=.4)
# ================================================================ 3. the discovery
lb=S_('@library'); LB2=AP('@library',.50); LB3=AP('@library',.74)
def walker(t,t0,y0,y1,d,x=0.,z=0.,sp=.16,**f):   # the First Angel on foot, feet paying for every step
    u=min(1,max(0,(t-t0)/d)); go(FA,t,t0,t0+d,(x,y0,z),(x,y1,z),sc=1.45); face(FA,t,**f); bpy.context.view_layer.update(); setm(FMK,k=.4,al=1.,e=2.); setm(FCK,k=0.,al=1.); [w.set(FA,t,sp,-.55+.03*sin(t*2+i),.10,.08,1.2) for i,w in enumerate(WFA)]
@sh(lb)
def lb1(t,u):   # every word anybody ever wrote down, and one they did not
    q=t-lb; lib_(t); walker(t,lb-.6,-6,14,4.4,sad=.1); shoot(sway((9.0,-25,8.6),(7.2,-20,9.6),u),V((-1.2,26,9.)).lerp(V((-.8,34,10)),u),21,hand=.4); MGO.rise(t,(0,5,0),14,18,.035,.06,.9); lights(head(FA),.7,1,**LB); d2('rays',(-20,30,46),k=.3,col=(.9,.92,1))
@sh(LB2)
def lb2(t,u):   # he has walked here a thousand times. tonight something is listening
    lib_(t,'libr','librd',.35); walker(t,LB2-1.0,30,45,3.4,sad=.15,wide=.35,lookL=.3*u); y=FA.location.y; shoot((-5.6,y+6.0-.6*u,6.9),(.6,y-.8,6.6),30,hand=.5); lights(head(FA),.6,-1,**LB); MVI.rise(t,(0,y+8,0),6,9,.04,.14,.8)
@sh(LB3)
def lb3(t,u):   # the door nobody opens opens by itself
    q=t-LB3; d=E_('@library')-LB3; k=ez(.10,d*1.1,q,1.6); lib_(t,'librd',None,0,night=.8+.4*u,door=.85*k); fa(t,LOOKU,0,49.5,0,pi,.20,-.50,.10); c=V((0,62,9.4)); ancient(t,SYMB,5.6,t*.2,.55+.4*u,1.,1.2); d2('glow',c+V((0,6,0)),r=17,k=.55*k,col=(.55,.24,1)); d2('rays',SYMB,r=30,k=.7*k,col=(1,.70,.34)); MVI.rise(t,(0,58,2),7,12,.05,.3,k); MGO.rise(t,(0,57,1),6,12,.045,.3,k); shoot(sway((7.6,34.5,12.6),(6.6,36.0,13.4),u),(-1.0,62,7.6),22,hand=.5+.6*k); lights(head(FA),.3,1,**NT)
MA_('door',LB3+.1)
sy=S_('@symbol'); vi=S_('@vision'); VI2=AP('@vision',.52)
def seal_(t,k=1.,r=7.4,sp=.16,e=1.2): ancient(t,SYMB,r,t*sp,k,1.,e); ancient(t,SYMB+V((0,3.5,0)),r*1.55,-t*sp*.6,k*.9,.55,e*.7,i=1); d2('warp',SYMB,kind='swirl',r=r*1.7,k=.35*k); d2('glow',SYMB,r=r*2.2,k=.30*k,col=(.50,.20,1)); d2('glow',SYMB,r=r*1.0,k=.30*k,col=(1,.60,.20)); MVI.rise(t,(0,84,0),12,20,.06,.12,1.); MGO.rise(t,(0,84,0),10,20,.05,.10,1.); orbs7(t,(0,84,0),9.5,.8*k,9.)
@sh(sy)
def sy1(t,u):   # it is not a letter. it is not a picture. it looks back
    lib_(t,'sealed',night=1.); q=t-sy; fa(t,track(q,[(0,LOOKU),(2.5,B(t=(-.02,0,-.12),h=(-.22,0,.08),l=(.15,.20,0),r=(1.45,.05,0),el=.35,er=.25,a=(.10,.08),b=(-.10,.08)))]),0,72.6+.5*u,.05,pi,.34,-.30,.15); seal_(t,.75+.25*u); shoot(sway((1.2,65.6,13.6),(.5,64.6,14.6),u),(0,80,8.6),20,hand=.4); lights(head(FA),.35,1,**NT)
MA_('ancient',sy)
@sh(vi)
def vi1(t,u):   # and then there is no room
    q=t-vi; void_(t,wave=.1+1.5*u); k=1-u; ancient(t,(0,120,22),60*(1+.8*u),t*.15,1.,1.-.3*u,1.1); ancient(t,(0,170,22),100,-t*.1,1.,.6,.8,i=1); d2('warp',(0,120,22),kind='swirl',r=90,k=.5*k); e=soft(u); shoot(V((0,-70,10)).lerp(V((-12,10,14)),e),(0,300,40),21,roll=.25*(1-e),hand=.4); d2('flash',k=max(0,1-q/.22),col=(1,.86,.60)); q<.5 and d2('lines',(0,200,30),k=.5*(1-q/.5),col=(.8,.66,1))
HT['vision']=(vi,'fire',3); BEATS.append((vi,.7)); MA_('vision',vi)
@sh(VI2)
def vi2(t,u):   # things that were built before there was anybody to build them
    void_(t); e=soft(u); shoot(crv([(-70,40,-12),(-40,96,6),(-6,150,30)],e),V((70,220,20)).lerp(V((10,420,120)),e),22,hand=.5,roll=-.2+.25*u); ancient(t,(90,330,40),44,t*.12,1.,.8,1.)
@sh(S_('x1')-.15)
def x1a(t,u):   # somebody is speaking. there is nobody there who could
    void_(t,gold=.05+.15*u); e=soft(u); shoot(crv([(60,20,90),(36,70,70),(8,110,46)],e),V((-30,300,0)).lerp(V((0,620,150)),e),21,hand=.4,roll=.14-.14*u); ancient(t,(0,420,150),90*ss(u,.1,1.)+.1,t*.06,1.,.35,.8); d2('grade',mode='violet',k=.2)
MA_('speak',S_('x1'))
@sh(AP('x1',.50))
def x1b(t,u):   # he is the smallest thing in it
    void_(t,gold=.25,open_=0.); fa(t,FLOATP,0,40,24+.4*sin(t),pi,.80,.05,.55,lag=.1); MGO.rise(t,(0,40,20),6,14,.05,.2,1.); firstpower(t,.45,.6,2,.5,0.); e=soft(u); shoot(V((-9,17,27)).lerp(V((-13,-4,27)),e),V((2,70,36)).lerp(V((2,200,70)),e),21,hand=.3); lights((0,38,31),1.,1,**NT)
@sh(S_('k3')-.18)
def k3(t,u): void_(t); fa(t,FLOATP,0,40,24,pi*.9,.7,.05,.5,lag=.1,sayl='k3',wide=1.,sad=.45); cu(FA,u,-.30,-.16,4.0,44,-.10,4.6,hand=.4); lights(head(FA),.65,-1,**NT); d2('glow',head(FA)+V((0,8,2)),r=12,k=.25,col=(.5,.2,1)); d2('warp',head(FA)+V((3,8,3)),kind='swirl',r=7,k=.25)
go1=S_('@gone')
@sh(go1)
def gone1(t,u):   # as if somebody had shut a book
    q=t-go1; lib_(t,'sealed',night=.7); k=1-ez(0,.25,q); ancient(t,SYMB,7.4*(.25+.75*k)+.5,t*.2,.9,1.,1.+2*k); d2('warp',SYMB,kind='pinch',r=17,k=1.1*k); d2('flash',k=.9*max(0,1-q/.18),col=(.90,.80,1)); fa(t,track(q,[(0,'hurt'),(.5,BACKOFF,'o'),(3,BACKOFF)]),0,73.2-1.2*ez(0,.5,q),.05,pi,.55-.2*u,-.2,.3-.2*u,wide=.9); shock(R3,t,go1,SYMB,26,.6,(pi/2,0,0)); MVI.rise(t,(0,84,0),12,20,.06,-.5,1.); shoot(sway((-5.6,92.5,5.0),(-6.2,93.2,5.2),u),(.8,72,6.6),24,hand=1.2); lights(head(FA),.6,1,**NT)
HT['shut']=(go1,'clash',2); BEATS.append((go1,.5)); MA_('shut',go1)
def doorman(t,v=None,sayl=None,x=0.,y=57.2,yaw=pi,**f): ang(0,t,v if v is not None else B(t=(.03,0,.05),h=(.04,0,-.05),l=(.08,.18,0),r=(.35,.22,0),el=.25,er=.55,a=(.03,.06),b=(-.03,.06)),x,y,.3,yaw,.24,-.48,.06,sayl=sayl,**f)
@sh(S_('s2')-.14)
def s2(t,u): lib_(t,'librd',night=.9,door=.85); doorman(t,sayl='s2',wide=.95,sad=.55); cu(SE,u,.26,.16,4.3,44,.0,4.6,hand=.5); lights(head(SE),.50,-1,k=(.86,.80,1),r=(1,.66,.28),re=1.8); d2('vignette',k=.5)
bu=S_('@but'); BU2=AP('@but',.33); BU3=AP('@but',.66)
@sh(bu)
def bt1(t,u):   # what fear looks like, when it is somebody you love
    lib_(t,'librd',night=.9,door=.85); k=ss(u,.35,.6); doorman(t,wide=.8*(1-k),sad=.6,angry=.55*k,blink=bump(u,.28,.34,.40,.50),lookL=.2*(1-k)); ph(SE,u,.10,.02,4.1,54,.04,hand=.3); lights(head(SE),.46,-1,k=(.86,.80,1),r=(1,.66,.28),re=2.); k>.3 and eyes(SE,(1,.74,.24),.5*k); d2('vignette',k=.7)
@sh(BU2)
def bt2(t,u):   # the same city, an hour later
    q=t-BU2; heav_(t,'edeng','omen',ss(u,.0,.8),flock=.9); skyseals(t,190,120,54,0,each=[ss(u,.05+.09*j,.35+.09*j)*.75 for j in range(7)],c=(0,330)); e=soft(u); shoot(V((-44,-60,70)).lerp(V((-20,0,54)),e),V((0,330,90)),20,hand=.5); d2('vignette',k=.4*u)
MA_('dusk',BU2)
CN=(0.,0.)
def ring7(t,who=range(7),v=DEFP,sp=.55,fl=-.10,g=.10,k=None,y0=0.,sera=None,**f):   # the seven in their places
    for j in who:
        x,y=PL7(j); z=.76
        if j==0 and sera is not None: x,y,z=sera
        ang(j,t,v[j],x,y,z,yw((x,y),(0,0)),sp,fl,g,fire=.5 if k is None else .4+k[j],**f); k is not None and k[j]>.02 and pw(j,t,k[j])
@sh(BU3)
def bt3(t,u):   # he comes as he always came: without a weapon
    conc_(t,'conc','concd',.3*u,lit=.2); walker(t,BU3-.8,-26,-9.5,4.0,sad=.1); ring7(t,(0,1,2,5,6),sp=.40,fl=-.35); y=FA.location.y; shoot((1.4-.8*u,y-15.5,12.6+.8*u),(0,7,6.6),21,hand=.4); lights(head(FA),.5,1,**CC)
MA_('doors',BU3)
# ================================================================ 4. the seven turn
co=S_('@council')
@sh(co)
def co1(t,u):   # from above it looks like a clock
    conc_(t,'concd',lit=.5+.5*u,shaft=.12); walker(t,co-1.0,-6,0,2.6,sad=.1); ring7(t,sp=.34,fl=-.30); e=soft(u); shoot((1.2,-2.0,32.5-3*e),(0,.5,0),16,roll=.35-.30*e); [lights((*PL7(j,11),9),.7,1,**CC) for j in(0,2)]
MA_('circle',co)
FC=(0.,0.); YFC=pi
def centre(t,v=None,sayl=None,yaw=YFC,sp=.24,g=.14,**f): fa(t,v if v is not None else B(t=(.0,0,0),h=(0,0,0),l=(.10,.20,0),r=(.12,.20,0),el=.30,er=.35,a=(.04,.07),b=(-.04,.07)),*FC,0,yaw,sp,-.42,g,sayl=sayl,**f)
SEF=(0.,8.0,0.)
@sh(S_('k4')-.10)
def k4(t,u): conc_(t,'concd',lit=.5); ring7(t,(3,4),sp=.5); centre(t,sayl='k4',wide=.25*u,sad=.25*u,smile=.25*(1-ss(u,.1,.5))); cu(FA,u,-.34,-.20,4.9,42,-.06,4.5,hand=.35); lights(head(FA),.55,-1,**CC)
@sh(S_('s3')-.15)
def s3a(t,u):   # one step. it costs him more than any battle
    q=t-S_('s3')+.15; d=1.7; conc_(t,'concd',lit=.6); ring7(t,(1,2,5,6),sp=.55); x=min(1,max(0,q/d)); go(SE,t,S_('s3')-.15,S_('s3')-.15+d,(0,14.0,.0),(0,8.0,0),sc=1.5); say(SE,t,'s3',sad=.5,angry=.25); bpy.context.view_layer.update(); [w.set(SE,t,.42,-.34+.04*sin(t*1.4-i),.05,.10,1.2) for i,w in enumerate(WSE)]; centre(t); shoot(sway((-5.4,.4,3.8),(-4.6,.9,3.9),u),(.5,9.4,6.6),23,hand=.35); lights(head(SE),.9,1,**CC)
@sh(S_('s3')+1.9)
def s3b(t,u): conc_(t,'concd',lit=.6); ring7(t,(1,6),sp=.55); ang(0,t,None,*SEF,0,.42,-.34,.10,sayl='s3',sad=.6,angry=.25,lookL=.35*(1-ss(u,.55,.8))); cu(SE,u,.34,.20,4.6,42,-.10,4.55,hand=.3); lights(head(SE),.55,1,**CC)
@sh(S_('k5')-.14)
def k5(t,u): conc_(t,'concd',lit=.6); ring7(t,(3,4),sp=.5); centre(t,track(t-S_('k5'),[(-.1,DEFP[0]),(.55,REACH,'o'),(5,REACH)]),'k5',sad=.55,wide=.2); cu(FA,u,.40,.28,5.2,40,-.10,4.4,hand=.35); lights(head(FA),.55,1,**CC)
@sh(S_('s4')-.12)
def s4(t,u): conc_(t,'concd',lit=.7+.5*u); ring7(t,(1,2,5,6),sp=.6); ang(0,t,B(t=(.06,0,.12),h=(-.03,0,-.12),l=(-.05,.30,0),r=(.20,.36,0),el=.4,er=.7,a=(.10,.08),b=(-.10,.08)),*SEF,0,.55,-.20,.25,sayl='s4',angry=.65,wide=.45,sad=.2); cu(SE,u,-.30,-.14,4.3,44,-.14,4.55,hand=.6); lights(head(SE),.55,-1,**CC)
# ---------------------------------------------------------------- one by one
po=S_('@powers'); PWS=[AP('@powers',i/6.) for i in range(6)]; PO_=(1,2,3,4,5,6); PWN=('fire','time','light','judge','storm','void')
def solo(j,t,u,t0,lens=23,a=.35,side=1,z=2.0,dist=13.,roll=0.,tz=6.2,f={}):
    q=t-t0; k=ez(.10,.55,q); conc_(t,'concd',lit=.8,shake=.5*k,each=[.9*k if i==j else .25 for i in range(7)]); x,y=PL7(j); yaw=yw((x,y),(0,0)); ang(j,t,track(q,[(0,DEFP[j]),(.10,DEFP[j]),(.38,CHRG[j],'b'),(9,CHRG[j])]),x,y,.76,yaw,.55+.45*k,-.10+.25*k,.10+.9*k,1.2+.6*k,am=1.4,fire=.4+.9*k,**f); pw(j,t,k); c=V((x,y,.76)); col=AC[j]
    shock(RI7[j],t,t0+.16,c+V((0,0,.3)),13,.6) if j!=5 else shock(R1,t,t0+.16,c+V((0,0,.3)),13,.6); hit(t,t0+.16,c+V((0,0,4.8)),col,2.4,.9,(1,1,1)); FL(t0+.16,col,.45,.12)(t); a_=yaw+a*side+(.22*u-.11)*side; shoot(c+V((sin(a_)*dist,-cos(a_)*dist,z)),c+V((0,0,tz)),lens,roll=roll,hand=.7+1.3*(1-u)); whip_(q,.20,900*side); lights(head(SEVEN[j]),.9,side,k=tuple(.45+.55*i for i in col),r=col,re=2.4)
def _mk(i):
    j=PO_[i]; t0=PWS[i]
    def f(t,u): solo(j,t,u,t0,(23,22,23,22,20,23)[i],(.35,-.30,.20,.45,.30,-.40)[i],1 if i%2 else -1,(1.0,2.4,1.2,2.8,.9,2.0)[i],(12.5,13.5,13.,13.5,14.,13.)[i],(.10,-.06,0,.08,-.12,.10)[i],(6.0,6.6,6.6,6.2,7.4,6.6)[i],({},{},dict(sad=.5),dict(angry=.4),dict(angry=.9,open=.8),{})[i])
    f.__name__='pow_'+PWN[i]; sh(t0)(f); HT['pow%d'%i]=(t0+.16,('crimson','clash','fire','fire','clash','clash')[i],2); BEATS.append((t0+.16,.55)); MA_('pow_'+PWN[i],t0+.16)
[_mk(i) for i in range(6)]
ALLP=lambda k:[k]*7
@sh(S_('k6')-.10)
def k6a(t,u):   # there is no direction left that is friendly
    conc_(t,'concd',lit=1.,signs=.8); ring7(t,(1,2,3,4,5,6),v=CHRG,sp=.9,fl=.10,g=.7); [pw_glow(j,t,1.) for j in range(1,7)]; pw(4,t,1.); pw(5,t,1.); centre(t,B(t=(.04,0,.15*sin(t*2)),h=(-.04,0,.55*sin(t*2.2)),l=(.35,.35,0),r=(.35,.35,0),el=.6,er=.6,a=(.10,.1),b=(-.10,.1)),'k6',wide=.7,sad=.6); a=-.9+1.9*soft(u); shoot(V((sin(a+pi)*8.0,-cos(a+pi)*8.0,5.6)),(0,0,6.6),22,hand=.5); lights(head(FA),.8,1,**CC); firstpower(t,.25,.5,1,.3,.5)
@sh(AP('k6',.50))
def k6b(t,u): conc_(t,'concd',lit=1.,signs=.8); ring7(t,(3,4),v=CHRG,sp=.9,fl=.1,g=.7); [pw_glow(j,t,1.) for j in(3,4)]; centre(t,sayl='k6',wide=.7,sad=.8,lookR=.4*sin(u*5)); cu(FA,u,.30,.16,4.3,44,-.06,4.55,hand=.5); lights(head(FA),.6,1,k=(1,.92,.84),r=(1,.30,.14),re=2.)
@sh(S_('s5')-.14)
def s5(t,u): conc_(t,'concd',lit=1.,signs=.8); ring7(t,(1,2,5,6),v=CHRG,sp=.9,fl=.1,g=.6); [pw_glow(j,t,.9) for j in(1,6)]; ang(0,t,None,*SEF,0,.75,.0,.5,sayl='s5',angry=.5,sad=.25); SEV[0].set(t,(0,10.6,9.5),4.6,t*.15,1.5,.8); cu(SE,u,.14,.05,4.7,42,-.75,4.5,hand=.3); lights(head(SE),.60,1,**CC)
@sh(S_('k7')-.12)
def k7(t,u): conc_(t,'concd',lit=1.,signs=.8); ring7(t,(3,4),v=CHRG,sp=.9,fl=.1,g=.6); [pw_glow(j,t,.8) for j in(3,4)]; centre(t,B(t=(.10,0,-.08),h=(-.12,0,.05),l=(.55,.45,0),r=(.55,.45,0),el=.55,er=.55,a=(.12,.08),b=(-.12,.08)),'k7',sad=1.,wide=.35); cu(FA,u,-.24,-.10,3.9,46,-.06,4.58,hand=.5); lights(head(FA),.6,-1,**CC)
@sh(S_('@lower')-.08)
def low1(t,u): conc_(t,'concd',lit=1.,signs=.8); k=ss(u,.1,.6); v=DEFP[0].copy(); v[3]=.03+.30*k; ang(0,t,v,*SEF,0,.75-.1*k,.0-.1*k,.4,sad=.5+.4*k,blink=.55*k); SEV[0].set(t,(0,10.6,9.5),4.6,t*.15,1.5,.8); cu(SE,u,.22,.16,3.9,46,-.12,4.6,hand=.25); lights(head(SE),.55,1,**CC)
@sh(S_('s6')-.10)
def s6(t,u): conc_(t,'concd',lit=1.,signs=.8); v=DEFP[0].copy(); v[3]=.30-.22*ss(u,.05,.35); ang(0,t,v,*SEF,0,.65,-.1,.4,sayl='s6',sad=1.,blink=.35*(1-ss(u,.05,.3))+bump(u,.7,.78,.84,.95)); ph(SE,u,.08,.0,4.1,54,.03,hand=.25); lights(head(SE),.55,1,**CC)
un=S_('@unleash')
@sh(un)
def un1(t,u):   # seven signs, one wheel
    q=t-un; k=ez(0,.7,q); conc_(t,'concd','wargold',.5*k,lit=1.3,shake=1.2*k,signs=1.); ring7(t,v=[a*(1-k)+b*k for a,b in zip(DEFP,CHRG)],sp=.95,fl=.15,g=1.,sera=SEF); [pw_glow(j,t,k) for j in range(7)]; [FRA[j].set(t,(*PL7(j),.90),5.0*k+.01,t*.8,1.5,k,flat=True) for j in range(7)]; GRD[0].set(t,(0,0,.10),15.4*k+.01,t*.5,1.5,k,flat=True); GRD[1].set(t,(0,0,27),15*k+.01,-t*.5,1.5,.8*k,flat=True); centre(t,WARY,sad=.6,wide=.8); BM7_=[beam(j,t,V((*PL7(j),8.5)),V((0,0,26)),.45*k,k) for j in range(7)]; d2('glow',(0,0,26),r=16*k,k=.7*k,col=(1,.84,.5)); shock(R2,t,un,(0,0,.4),30,.8); shoot(sway((3.5,-10.5,30.),(1.5,-12.,31.5),u),(0,1.5,3),15.5,hand=1.+2*k,roll=.12-.1*u); d2('blur',(0,0,14),k=.35*k)
HT['unleash']=(un,'fire',3); BEATS.append((un,1.)); MA_('unleash',un)
# ================================================================ 5. the fall of the first angel
sx=S_('@six'); SX2=AP('@six',.50)
@sh(sx)
def six1(t,u):   # he does not raise his hands against them. he only stops hiding what he is
    q=t-sx; k=ez(.05,.75,q,2.); conc_(t,'concd','wargold',.5+.3*k,lit=1.4,shake=1.5,signs=1.); ring7(t,(3,4,2,5),v=CHRG,sp=.95,fl=.15,g=.9); [pw_glow(j,t,.9) for j in(3,4,2,5)]; fa(t,track(q,[(0,'crouch'),(.10,'crouch'),(.50,SPREADP,'b'),(9,SPREADP)]),0,0,.4*k+1.2*ss(q,.3,1.4),pi,.12+.93*k,-.40+.55*k,.25+1.1*k,1.5,lag=.3*(1-k)); wheel(t,(0,-3.,9.5+1*u),11.,k); ch=firstpower(t,k+.02,1.,2); shock(R3,t,sx+.34,(0,0,.5),30,.8); SWH.burst(t,sx+.34,(0,0,.2),12,15,.34); shoot(sway((1.4,10.6,3.2),(.5,12.4,2.6),u),(0,-1,8.0),17,hand=1.2+1.5*(1-u)); lights((0,4,8),.8,1,**WGL); q>.34 and d2('blur',ch,k=.5*max(0,1-(q-.34)/.4))
HT['six']=(sx+.34,'fire',3); BEATS.append((sx+.34,1.3)); MA_('wingsopen',sx+.10); MA_('erupt',sx+.34)
@sh(SX2)
def six2(t,u):   # the roof of heaven's oldest room is not strong enough
    q=t-SX2; conc_(t,'wargold','warg',u,lit=1.4,shake=2.,signs=1.); ring7(t,(3,4),v=CHRG,sp=.9,fl=.1,g=.8); fa(t,SPREADP,0,0,1.8+.3*sin(t*2),pi,1.05,.16+.05*sin(t*6),1.3,1.6,wide=.3,angry=.35,sad=.4,lit=1); wheel(t,(0,-2.8,10.4),11.,1.); firstpower(t,1.,1.,3); BG.set(t,(0,-2.5,-.3),(3.2,3.2,80),.30); B2.set(t,(0,-2.5,-.3),(1.2,1.2,80),.45); SGL.burst(t,SX2+.12,(0,0,46),26,20,.9,80,floor=-60); SWH.burst(t,SX2+.16,(0,0,40),22,20,1.1,60,floor=-60); shock(R2,t,SX2+.12,(0,0,40),34,.8); hit(t,SX2+.12,(0,0,38),(1,.80,.40),9,1.2); shoot(sway((-3.0,10.5,1.0),(-2.0,12.0,.9),u),(0,0,11.5),17.5,hand=2.2,roll=-.10); lights(head(FA),.9,-1,**WGL); FL(SX2+.12,WH_,.6,.14)(t)
HT['roof']=(SX2+.12,'clash',2); BEATS.append((SX2+.12,1.2)); MA_('roof',SX2+.12)
k8_=S_('k8')
W7=lambda j,r=30.,z=12.:(cos(SEAT7[j])*r,sin(SEAT7[j])*r,z+3*sin(j*2.1))   # where they hang in the air now
def air7(t,who=range(7),r=27.,z=7.,v=CHRG,sp=1.,g=.8,mot=1.,**f):
    for j in who: p=W7(j,r,z); ang(j,t,v[j],p[0],p[1],p[2]+.8*sin(t*1.2+j)*mot,yw(p,(0,0)),sp,.10,g,1.5,am=1.3,fire=.9,**f); pw_glow(j,t,.8)
FZ=2.2
def first_(t,v=FLOATP,sayl=None,yaw=pi,z=FZ,sp=.95,fl=.10,g=.8,x=0.,y=0.,**f): return fa(t,v,x,y,z+.25*sin(t*1.7),yaw,sp,fl,g,1.5,sayl=sayl,**f)
@sh(k8_-.10)
def k8(t,u): war_(t,lit=1.,fl=.3+.3*sin(t*13)**8,eye=.2); first_(t,B(t=(.10,0,0),h=(-.20,0,0),l=(.9,1.0,0),r=(.9,1.0,0),el=.5,er=.5,a=(.20,.1),b=(-.12,.1),ka=.4,kb=.5),'k8',pi,wide=.8,sad=.75,angry=.1,amp=1.25); firstpower(t,.6,.8,4,0.); cu(FA,u,-.32,-.14,5.0,38,-.45,4.45,hand=1.6); lights(head(FA),.7,-1,**WGL); air7(t,(3,4),30,8)
MA_('openair',k8_-.1)
@sh(S_('s7')-.12)
def s7(t,u): war_(t,'warg','wargold',.4+.6*u,gold=.3+.7*u,eye=.5,lit=1.); ang(0,t,CHRG[0],0,26,9,0,1.,.12,1.,1.6,sayl='s7',sad=1.,angry=.15*u); halo_(t,(0,29,18),7,1.,2,0.,S_=FSI); cu(SE,u,.12,.02,3.5,48,.0,4.6,hand=.6); lights(head(SE),.6,1,**WGL)
# ---------------------------------------------------------------- the attack
atk=S_('@attack'); AT=[AP('@attack',k) for k in(0,.20,.37,.49,.61,.73,.85)]
@sh(AT[0])
def at1(t,u):   # the sky fills with names
    q=t-atk; war_(t,'wargold','warg',.2,gold=.55,eye=.8,eye2=.5,fl=.3*u,lit=1.2); skyseals(t,58,48,19,each=[ez(.05+.07*j,.42+.07*j,q) for j in range(7)]); k=ez(.5,1.0,q); GRD[0].set(t,(0,0,86),60*k+.01,-t*.25,1.5,.9*k,flat=True); d2('glow',(0,0,80),r=50*k,k=.45*k,col=(1,.80,.40)); first_(t,'up' if 0 else FLOATP,pi,sp=1.); firstpower(t,.8,1.,3); air7(t,(0,1,2,5,6),29,9); e=soft(u); shoot(V((-10,-44,20)).lerp(V((-5,-54,15)),e),(0,10,38),16,hand=.8,roll=.07*(1-u))
[MA_('seal%d'%j,atk+.05+.07*j) for j in range(7)]; BEATS.append((atk+.2,.7))
@sh(AT[1])
def at2(t,u):   # he calls the whole sky into one blade
    q=t-AT[1]; war_(t,'wargold',gold=1.,eye=.7,eye2=.35,fl=.1,e=.72); ang(0,t,CHRG[0],0,26,9,0,1.05,.15,1.,1.4,angry=.35,sad=.6); c=V((0,26,9)); halo_(t,c+V((0,3.2,8)),8.5,1.,3); swords(t,c+V((0,2.2,8)),11.5,1.,16,0.,.62); p=fist(SE); _dv=V((.05,-.10,1)).normalized(); GSW.location=p+_dv*13.5*.66; GSW.rotation_euler=(pi+.1,0,.3); GSW.scale=(.66,)*3; GSW.hide_render=False
    for i,(x,y) in enumerate(((-13,8),(13,10),(-24,22),(25,24))): BM7[i].set(t,(x,26+y,-40),(1.8,1.8,160),.42*ez(.08*i,.08*i+.25,q)); setm(BM7[i].m,col=(1,.62,.14),core=(1,.96,.80))
    MFL.set(np.array(p)+(MFL.u[:,:3]-.5)*np.array([26,26,26])*(1-((MFL.u[:,3]+t*1.1)%1))[:,None],.09*np.ones(MFL.n)); d2('glow',p,r=9,k=.26,col=(1,.70,.24)); d2('rays',p,r=40,k=.3,col=(1,.78,.36)); shock(R2,t,AT[1]+.1,c,44,.8,(pi/2,0,0)); shoot(c+sway((-4.6,-17.5,-3.5),(-3.4,-16,-4.2),u),c+V((0,0,9)),19,hand=1.,roll=-.08); lights(head(SE),.5,1,**WGL)
MA_('divine',AT[1]); HT['divine']=(AT[1]+.1,'fire',2)
for _i in range(4): pass
def duo7(t,u,t0,a,b,ca,tg,lens=20,roll=0.):   # two of them let go at once
    q=t-t0; war_(t,'warg','wargold',.4,gold=.35,fl=.5*max(0,1-q*3)); v=list(CHRG)
    for j in(a,b): v[j]=track(q,[(0,CHRG[j]),(.08,CHRG[j]),(.24,CAST7[j],'x'),(5,CAST7[j])])
    [ang(j,t,v[j],*D7(j,a,b),yw(D7(j,a,b),(0,0)),1.05,.10,1.,1.5,am=1.3,fire=.9,angry=.6) for j in(a,b)]; [pw_glow(j,t,.8) for j in(a,b)]; k=ez(.14,.34,q)
    for j in(a,b): pw(j,t,1.,.9); k>0 and beam(j,t,at(SEVEN[j],'armL.R',(-SEVEN[j]['ax'],-.1,1.2)),V((0,0,20)),.95,k); shock(RI7[j],t,t0+.16,V(D7(j,a,b))+V((0,0,5)),16,.5,(pi/2,0,SEAT7[j]-pi/2)) if j!=5 else None; hit(t,t0+.16,V(D7(j,a,b))+V((0,0,4.5)),AC[j],3.,1.,(1,1,1))
    whip_(q,.16,(1000,-1000)[a%2]); shoot(V(ca)+V((u*1.5,0,0)),tg,lens,hand=2.,roll=roll); lights(head(SEVEN[a]),1.1,1,k=tuple(.5+.5*i for i in AC[a]),r=AC[a],re=2.4); lights(head(SEVEN[b]),1.1,-1,k=tuple(.5+.5*i for i in AC[b]),r=AC[b],re=2.4); FL(t0+.16,AC[a],.4,.10)(t)
def _ma(a,b): d=(SEAT7[b]-SEAT7[a]+pi)%(2*pi)-pi; return SEAT7[a]+d/2,(1 if d>0 else -1)
def D7(j,a,b): m,g=_ma(a,b); q=m+(.23 if j==b else -.23)*g; return (cos(q)*29,sin(q)*29,(5. if j==a else 8.))   # the two of them, shoulder to shoulder
def _mid(a,b,d,z): m,g=_ma(a,b); return V((cos(m)*(29-d),sin(m)*(29-d),z)),V((cos(m)*29,sin(m)*29,11.))
for _n,(a_,b_,d_,z_,r_) in enumerate(((1,2,17,19.,.08),(3,4,17,19.,-.08),(5,6,17,19.,.08))):
    def _f(t,u,_n=_n,a_=a_,b_=b_,d_=d_,z_=z_,r_=r_): c,g=_mid(a_,b_,d_,z_); duo7(t,u,AT[2+_n],a_,b_,c,g,18,r_)
    _f.__name__='duo%d'%_n; sh(AT[2+_n])(_f); HT['duo%d'%_n]=(AT[2+_n]+.16,('crimson','fire','clash')[_n],2); BEATS.append((AT[2+_n]+.16,.9)); MA_('duo%d'%_n,AT[2+_n]+.16)
def src7(j,r=26.,z=11.5): return W7(j,r,z)
@sh(AT[5])
def at6(t,u):   # seven roads of light with one end
    q=t-AT[5]; war_(t,'wargold','warg',.3,gold=.5,fl=.4,eye=.6); skyseals(t,58,48,19,.9); air7(t,v=CAST7,sp=1.); first_(t,track(q,[(0,FLOATP),(.25,BRACE,'x'),(9,BRACE)]),wide=.8,sad=.6); seven_attack(t,(0,0,5.5),src7,ez(.0,.55,q,1.4),1.1); firstpower(t,.7,.8,4); e=soft(u); shoot(V((27,30,50)).lerp(V((14,38,46)),e),(0,-2,5),18,hand=1.,roll=.10-.1*u); d2('blur',(0,0,6),k=.3)
MA_('converge',AT[5])
@sh(AT[6])
def at7(t,u):   # his eyes. he still will not
    q=t-AT[6]; war_(t,'wargold',gold=.6,fl=.5,eye=.5); first_(t,BRACE,wide=.5,sad=.7,angry=.5); arcs(t,(0,0,FZ),2.1,8,(1,.90,.58),0,.05); [d2('glow',V(W7(j,20,8)),r=10*(1+u),k=.5,col=AC[j]) for j in range(7)]; cu(FA,u,-.16,-.02,3.1,48,.0,4.66,hand=1.6); eyes(FA,(1,.70,.22),.35+.4*u); lights(head(FA),.75,-1,**WGL); d2('lines',head(FA),k=.5)
# ---------------------------------------------------------------- the wall
wa=S_('@wall'); WA2=AP('@wall',.42); BC=(0,0,FZ-1.2)
@sh(wa)
def wl1(t,u):   # it holds
    q=t-wa; war_(t,'wargold',gold=.55,fl=.6,eye=.6,push=.15*ez(.1,1,q),host=1.); air7(t,(0,1,2,5,6),v=CAST7); first_(t,PRESS,wide=.4,angry=.6,sad=.5,sp=1.05,g=1.2); barrier(t,BC,8.6*ez(0,.16,q),1.,wa+.10,0.,True,.75); seven_attack(t,(0,0,5.5),src7,1.,1.25) ; hit(t,wa+.10,(0,-6,6.5),(1,.84,.44),8,1.4); [d2('flare',(cos(SEAT7[j])*8.4,sin(SEAT7[j])*8.4,7),r=5+1.5*sin(t*33+j),k=.9,col=AC[j]) for j in range(7)]; shock(R3,t,wa+.10,(0,0,1),60,.9); SWH.burst(t,wa+.10,(0,0,.5),22,15,.6); FSI[0].set(t,(0,0,.12),13,t*.6,1.5,1.,flat=True); a=pi-.55+.75*soft(u); shoot((sin(a)*25,-cos(a)*25,42-5*u),(0,0,5.0),19,hand=2.4,roll=.1*sin(u*4)); firstpower(t,.9,1.,5,1.,0.)
HT['wall']=(wa+.10,'clash',4); BEATS.append((wa+.10,1.6)); MA_('wall',wa+.10)
@sh(WA2)
def wl2(t,u):   # inside. it is very loud, and he is alone
    q=t-WA2; war_(t,'wargold',gold=.7,fl=.8,eye=.5,push=.2); k=u; first_(t,B(t=(-.12+.22*k,0,0),h=(-.18+.1*k,0,0),l=(1.70-.25*k,.80,0),r=(1.70-.25*k,.80,0),el=.10+.5*k,er=.10+.5*k,a=(.30+.4*k,.15),b=(-.35,.15),ka=.25+.7*k,kb=.35+.3*k,z=-.10-.2*k),wide=.3,angry=.6,sad=.7,open=.6,lit=1,sp=1.05-.15*k,g=1.2,ck=.10*k); barrier(t,BC,8.6-.6*k,1.,wa+.10,.10*k,True,.40); arcs(t,(0,0,FZ),2.3,8,(1,.90,.58),3,.06); [d2('glow',(cos(SEAT7[j]+.1)*13,sin(SEAT7[j]+.1)*13,7),r=7+2*sin(t*29+j),k=.18,col=AC[j]) for j in range(7)]; seven_attack(t,(0,0,6),src7,1.,.45); a=pi+.55-.75*soft(u); shoot((sin(a)*9.5,-cos(a)*9.5,10.6),(0,.6,7.2),20,hand=2.2+2*k); lights(head(FA),.5,-1,**WGL); d2('blur',(0,0,7),k=.08+.14*k)
MA_('strain',WA2)
fl_=S_('@flash')
@sh(fl_)
def fl1(t,u):   # white
    q=t-fl_; war_(t,'white',gold=1.,eye=1.,eye2=1.,fl=1.,host=0.); first_(t,'blockup',sp=1.,g=1.4,ck=.25); OWG.set(t,(0,0,6),9+40*ez(.2,.9,q,2.),1.); OW.set(t,(0,0,6),5+30*ez(.2,.9,q,2.),1.); d2('glow',(0,0,6),r=50,k=1.,col=WH_); d2('lines',(0,0,6),k=1.,col=(1,.9,.7)); shoot((3,-30,9),(0,0,7),22,hand=3.); d2('flash',k=min(1,.35+q*2.2),col=(1,1,.98))
HT['flash']=(fl_,'clash',6); BEATS.append((fl_,2.)); MA_('boom',fl_)
# ---------------------------------------------------------------- and heaven hears it
sk=S_('@shock'); SK2=AP('@shock',.27); SK3=AP('@shock',.52); SK4=AP('@shock',.76)
def blast7(t,t0,c,r=1.,k=1.,life=2.2):   # the circle that went through everything
    q=t-t0; e=1-math.exp(-q*1.5); [S__.set(t*.7,c,(R_*r*e+1,R_*r*e+1,R_*r*.24*e+1),k*max(0,1-q/life)**.7) for S__,R_ in((R2,210),(R3,150),(R1,265))]; [RI7[j].set(t,V(c)+V((0,0,3*j)),(70*r*e+22*j*r*e+1,)*2+(18*r*e,),.55*k*max(0,1-q/life)) for j in(1,2,5,6)]; OWG.set(t,c,26*r*(.5+.5*e)*(1-.35*ss(q,.8,2.2)),.95*k); OW.set(t,c,17*r*(.5+.5*e)*(1-.5*ss(q,.6,2.)),.9*k); BG.set(t,V(c)-V((0,0,60*r)),(9*r*(1-.5*ss(q,0,2)),)*2+(520*r,),.85*k); d2('glow',c,r=110*r*(1-.3*e),k=.9*k*(1-.5*ss(q,.5,2.)),col=(1,.84,.50)); d2('rays',c,r=160*r,k=.9*k*(1-.5*u_(q,2.)),col=(1,.88,.56)); d2('warp',c,kind='ring',r=230*r*e,k=1.1*k*(1-min(1,q/life)))
u_=lambda q,d:min(1,max(0,q/d))
@sh(sk)
def sh1(t,u):   # back, as fast as anything has ever gone backwards
    q=t-sk; e=ez(0,1.5,q,2.4); war_(t,'white','warg',ss(q,.0,.7),gold=1-.6*u,eye=1.,eye2=1-.5*u,fl=1-.6*u,tow=sk+.25,push=ez(.15,1.6,q,2.)); blast7(t,sk,(0,0,5),.55); skyseals(t,58,48+30*e,19,.8*(1-u)); shoot(V((-6,-40,16)).lerp(V((-70,-235,120)),e),V((0,0,8)).lerp(V((0,40,10)),e),19,hand=2.5*(1-u)); d2('flash',k=max(0,1-q/.28),col=WH_); q<.9 and d2('blur',(0,0,8),k=.9*(1-q/.9)); SGL.burst(t,sk,(0,0,5),70,14,2.4,90,floor=-80)
MA_('pullback',sk); MA_('towers',sk+.25)
@sh(SK2)
def sh2(t,u):   # every window in the kingdom
    q=t-SK2; k=1-ss(q,.9,2.2); heav_(t,'wargold','omen',ss(u,.2,1.),flock=1.,shake=.8*ez(.1,1,q)); c=(0,330,120); blast7(t,SK2-.25,c,1.); skyseals(t,230,110,46,.7,c=(0,330)); shoot(V((-60,-130,88)).lerp(V((-52,-150,92)),soft(u)),(0,330,104),20,hand=1.6); [d2('flare',(x,y,z),r=14*k,k=.5*k,col=(1,.84,.5)) for x,y,z in((-90,250,60),(100,280,70),(-40,420,50))]
MA_('kingdom',SK2)
@sh(SK3)
def sh3(t,u):   # islands move. they are not meant to
    q=t-SK3; war_(t,'wargold','warg',u,gold=.5*(1-u),fl=.5*(1-u),tow=sk+.25-1.2,push=.55+.5*ez(.15,1.,q),lit=.8,eye=.8*(1-u)); c=(0,0,5); e=ez(0,1.,q,1.6); R2.set(t,c,(50+80*e,50+80*e,40),.9*(1-ss(u,.6,1.))); R3.set(t,c,(40+72*e,40+72*e,30),.8*(1-ss(u,.6,1.))); d2('glow',(0,0,20),r=90,k=.7*(1-.5*u),col=(1,.80,.42)); d2('rays',(0,0,20),r=120,k=.6*(1-u),col=(1,.88,.56)); PD.set([(-60+14*sin(i*2.4)*3+e*-26,150+20*cos(i*1.7),-10+4*i) for i in range(18)],[9.+4*((i*.31)%1)]*18 if 0 else [9.+5*((i*.31)%1) for i in range(18)],[.25+.5*u]*18); shoot(V((-150,-40,26)).lerp(V((-158,-52,30)),u),(-62,140,26),22,hand=3.*(1-u),roll=.08); SGL.burst(t,SK3-.2,(-70,120,30),34,9,2.2,80,floor=-90)
MA_('islands',SK3+.1)
@sh(SK4)
def sh4(t,u):   # in the middle of it there is a place without any sound
    q=(t-SK4)*.45; tt=SK4+q; war_(tt,'warg','wardie',.5+.5*u,gold=.25*(1-u),lit=.6,push=1.,tow=sk-3.,host=.8,eye=.3*(1-u)); first_(tt,track(q,[(0,'hurt'),(1.,'limp')]),sp=.80-.2*u,fl=-.05-.2*u,g=1.3,ck=.20+.30*u,wide=.5,sad=.8,emb=1-.3*u,lag=.3); HXA[0].set(tt,V(BC)+V((0,0,2.6)),.0,8.4,1.,(0,.3),-9.,.25+1.2*q,.8*(1-u)); FGO.burst(tt,SK4-.3,(0,.6,7.5),15,.62); MGO.rise(tt,(0,0,0),11,15,.06,.4,1.); SGL.hang(tt,(0,0,2),13,12,.34,1.,60,4); a=pi+.5-.25*u; shoot((sin(a)*17,-cos(a)*17,6.0),(0,0,7.4),21,hand=.5); lights(head(FA),.9,-1,**WGL); d2('grade',mode='drain',k=.35)
MA_('silence',SK4)
fe=S_('@feathers'); FE2=AP('@feathers',.52)
def wpts(pairs=(0,1,2),n=None): return np.concatenate([WFA[i].root+(WFA[i].p-WFA[i].root)*f for i in pairs for f in(.15,.35,.55,.75,.95)])
@sh(fe)
def ft1(t,u):   # the wings first
    q=(t-fe)*.55; tt=fe+q; war_(tt,'wardie',lit=.45,push=1.,tow=sk-4.,host=.7); first_(tt,'limp',sp=.66,fl=-.18,g=1.5,ck=.5+.1*u,sad=.9,emb=.7,lag=.3,pairs=3 if u<.25 else 2); P_=wpts((2,)); DUS[1].set(tt,max(0,q-.10)*2.2,P_,(0,0,1.2),.07,1.1,cen=(0,1,6)); FGO.burst(tt,fe-.25,(0,1.,7),17,.66); MWH.rise(tt,(0,1,2),9,13,.06,.4,1.); a=pi+.55-.2*u; shoot((sin(a)*15,-cos(a)*15,7.2),(0,.4,7.4),21,hand=.4); lights((0,-3,9),.9,1,**WGL); d2('grade',mode='drain',k=.3)
MA_('wingbreak',fe)
@sh(FE2)
def ft2(t,u):   # then the gold he wore for all of them
    tt=FE2+(t-FE2)*.5; war_(tt,'wardie',lit=.4,push=1.,host=.6); k=ss(u,.0,.9); first_(tt,'limp',sp=.5,fl=-.25,g=1.4,ck=.55+.35*k,sad=1.,emb=.7-.55*k,pairs=2); p=at(FA,'torso',(0,-.75,3.3)); y=FA.rotation_euler.z; n=V((sin(y),-cos(y),0)); sd=V((cos(y),sin(y),0)); shoot(p+n*(5.2-.5*u)+sd*(1.2-.6*u)+V((0,0,.2)),p+V((0,0,.55)),40,hand=.5); lights(p+V((0,0,1.4)),.7,-1,**WGL); d2('glow',p,r=3.4,k=.6*(1-k)+.15*sin(t*23)*(1-k),col=(1,.74,.30)); FGO.drift(tt,(0,0,0),7,12,.45,.8); arcs(t,p-V((0,0,1.5)),1.6,3,(1,.86,.5),3,.03)
MA_('crack',FE2)
k9_=S_('k9')
@sh(k9_-.15)
def k9(t,u): war_(t,'wardie',lit=.35,push=1.,host=.5); first_(t,'limp',sayl='k9',sp=.45,fl=-.30,g=1.,ck=.9,sad=1.,wide=.55,emb=.15,pairs=2); cu(FA,u,-.14,-.05,3.0,50,.0,4.64,hand=.3); lights(head(FA),.55,-1,k=(.90,.92,1),r=(1,.70,.30),re=2.); FGO.drift(t,(0,0,0),9,14,.40,.6); d2('grade',mode='drain',k=.35)
SS8=(0.,13.,2.6)
def judge(t,v=None,sayl=None,**f): return ang(0,t,v if v is not None else B(t=(.06,0,0),h=(.10,0,0),l=(.12,.28,0),r=(.55,.25,0),el=.3,er=.35,a=(.12,.08),b=(-.10,.08),ka=.2,kb=.3),*SS8,0,.85,.0,.6,1.4,sayl=sayl,**f)
@sh(S_('s8')-.20)
def s8a(t,u): war_(t,'wardie','wargold',.15*u,lit=.35,push=1.,host=.5); judge(t,sayl='s8',sad=1.,wide=.15); cu(SE,u,.26,.12,4.2,44,-.04,4.55,hand=.3); lights(head(SE),.55,1,k=(1,.94,.86),r=(1,.72,.34),re=1.9); FGO.drift(t,(0,10,0),8,14,.36,.6); d2('grade',mode='drain',k=.25)
@sh(AP('s8',.52))
def s8b(t,u):   # two friends. one of them is raising a sword
    q=t-AP('s8',.52); war_(t,'wardie','wargold',.2+.6*u,gold=.7*u,lit=.4,push=1.,host=.5,eye=.9*u,eye2=.6*u); judge(t,track(q,[(0,DEFP[0]),(1.9,CHRG[0]),(9,CHRG[0])]),'s8',sad=1.,angry=.2*u); first_(t,'limp',sp=.42,fl=-.32,g=.9,ck=.95,sad=1.,emb=.1,pairs=2); p=fist(SE); LA.set([tuple(p+V((0,0,2.8)))],(0,-.12,1),3.6,.30,ss(u,.3,.7)); halo_(t,V(SS8)+V((0,3,9)),7.5*ss(u,.15,.8)+.01,ss(u,.15,.8),3); FGO.drift(t,(0,4,0),11,15,.45,.6); d2('glow',p,r=8*u,k=.6*u,col=(1,.84,.46)); shoot(sway((7.0,1.2,4.4),(6.0,2.2,4.0),u),(-.3,13.0,10.4),17,hand=.4); lights(head(SE),.9,1,**WGL); lights(head(FA),.5,-1,**WGL)
la=S_('@last'); LA2=la+1.15; LA3=AP('@last',.60)
@sh(la)
def la1(t,u):   # the last wave has no colour
    q=t-la; war_(t,'wargold','white',ss(q,.3,.9),gold=1.,eye=1.,eye2=1.,fl=.5+.5*u,host=0.); judge(t,track(q,[(0,CHRG[0]),(.18,CHRG[0]),(.36,CAST7[0],'x'),(9,CAST7[0])]),sad=1.,angry=.4,open=.7); halo_(t,V(SS8)+V((0,3,9)),8.5,1.,3); k=ez(.32,1.1,q,1.3); c=V(SS8)+V((0,0,6)); [beam(j,t,V((cos(SEAT7[j])*26,22+sin(SEAT7[j])*8,22)),c+V((0,-4,0)),.8,min(1,q*4)*.9) for j in range(1,7)]; OWG.set(t,c+V((0,-3-9*k,0)),(2+14*k,2+10*k,2+13*k),1.); OW.set(t,c+V((0,-3-9*k,0)),(1.2+9*k,1+7*k,1.2+8.5*k),1.); shock(R2,t,la+.34,c,50,.7,(pi/2,0,0)); hit(t,la+.34,c+V((0,-3,0)),(1,.84,.44),6,1.3); shoot(sway((-4,-16,5.4),(-3,-17.5,5.0),u),c+V((0,0,1)),19,hand=1.8); lights(head(SE),.9,1,**WGL); d2('lines',c,k=.7*k); d2('flash',k=max(0,(u-.62)/.38)**1.2,col=WH_)
HT['last']=(la+.34,'fire',4); BEATS.append((la+.34,1.8)); MA_('lastwave',la+.34)
def gone_(t,q,v='limp',z=FZ,**k):   # he becomes what he gave them
    first_(t,v,sp=.5,fl=-.2,g=1.6,ck=1.,sad=.6,blink=1.,emb=0.,pairs=1 if q<.5 else 0,**k); P_=SNF.verts(); f=1-ss(q,.25,1.05); SNF.take(.55*(1-ss(q,.5,1.7))); [setattr(c,'hide_render',True) for c in FA.children] if f<.35 else None; W_=wpts((0,1)); DUS[0].set(t,q*1.15,P_,(.25,.1,1.1),.055,1.); DUS[1].set(t,q*1.4,W_,(.2,.1,1.3),.065,1.3,cen=(0,1,6)); return P_
@sh(LA2)
def la2(t,u):   # he does not fall. he lets go
    q=(t-LA2); tt=LA2+q*.6; war_(tt,'white','wardie',ss(q,.1,1.2),gold=.6*(1-u),lit=.5,push=1.,host=.5,eye=.5*(1-u)); gone_(tt,q*.85); FGO.drift(tt,(0,0,0),11,16,.5,-.7); d2('glow',(0,0,7),r=12,k=.55*(1-.6*u),col=(1,.76,.34)); d2('rays',(0,0,7),r=24,k=.5*(1-u),col=(1,.86,.52)); a=pi-.35+.3*soft(u); shoot((sin(a)*(13+3*u),-cos(a)*(13+3*u),6.2+1.0*u),(0,0,7.6+1.6*u),22,hand=.3); lights(head(FA),.6,-1,**WGL); d2('flash',k=max(0,1-q/.5),col=WH_); d2('grade',mode='drain',k=.25)
MA_('dissolve',LA2)
_gu=np.random.default_rng(66).random((3200,7))
@sh(LA3)
def la3(t,u):   # seven thousand years of falling
    q=t-LA3; void_(t,'void',None,0,body=0.,riv=.5); MV['gbody'].node_tree; MV['being'].hide_render=True; MV['fhalo'] and [setattr(o,'hide_render',True) for o in SETS['first'] if o.name.startswith('FHalo')]; g=_gu; e=1-math.exp(-q*.8); a=g[:,0]*6.283+q*.10*(g[:,1]-.2); R_=(6+120*g[:,2]**.8)*(.25+e); P_=np.stack([np.cos(a)*R_,60+np.sin(a)*R_*1.1+40*g[:,3],14+(g[:,4]-.5)*70*(.3+e)+6*np.sin(a*3+g[:,5]*6)],1); DUS[0].M.set(P_,(.16+.40*g[:,6]**6)*(1+.5*np.sin(t*7+g[:,5]*40))); n=DUS[1].n; DUS[1].M.set(P_[:n]*np.array([1.3,1.2,1.1])+np.array([3,-10,4]),.10+.16*g[:n,6]**4)
    s=np.linspace(0,1,40); RWG.set([[(cos(i*.9)*(4+(70+12*i%50)*max(0,e-.12*(1-x))*1.)+2*sin(x*5+i),50+sin(i*.9)*(4+70*max(0,e-.12*(1-x)))+20*x,16+sin(i*2.3)*36*max(0,e-.12*(1-x))) for x in s] for i in range(14)],(.10+.42*s)[None]*(1-.3*u),t=t); d2('glow',(0,60,14),r=44*(1-.4*u),k=.85*(1-.55*u),col=(1,.66,.22)); d2('rays',(0,60,14),r=70,k=.6*(1-u),col=(1,.76,.34)); [d2('flare',tuple(P_[i*31]),r=1.6+2.*g[i,6],k=.5,col=G_) for i in range(22)]; FGO.set(np.stack([(FGO.u[:,0]-.5)*26,16+30*FGO.u[:,1],2+22*FGO.u[:,2]-.5*q],1),.5,FGO.u[:,3:6]*6+t*.5); shoot(sway((0,-8,15),(3,-26,18),u),(0,70,16),20,hand=.3,roll=.15*u); d2('fade',k=ss(u,.90,1.))
MA_('scatter',LA3)
# ================================================================ 6. the memory ends
wk=S_('@wake')
KNU=np.array(PO['kneelup']); KNU[3]-=.35
def after(t,k=0.,**q): hallp(t,win=1.1,rel=.0,**q)
KY=38.5   # where he kneels: clear of the pedestal
@sh(wk)
def wk1(t,u):   # the floor is cold, and it is now
    q=t-wk; after(t); k=1-ss(q,.3,1.9); he(t,track(q,[(0,'hurt'),(.25,'hurt'),(.62,'land','i'),(1.1,'kneel'),(9,'kneel')]),YR,y=KY,wind=.4*k,sad=.8,wide=.6*k,open=.5*k+.2); goldeyes(.3+1.3*k); vz(t,KSTAND,sad=.3); P_=(0,KY,0); MGO.rise(t,P_,3.4,8,.05,-.2+.5*k,k); MWH.rise(t,P_,3.0,9,.04,.3,k); AG.set(t,P_,1.,k*.8+.01,.5*k); setm(MK,k=.2+.9*k,al=1.,e=3.5); shock(R1,t,wk+.62,(0,KY,.2),9,.6); PD.blast(t,wk+.62,(0,KY,.1),3.2,1.0,.4,12); hit(t,wk+.04,(0,KY,5),(1,.78,.36),2.4,.8); shoot(sway((-5.4,32.4,2.2),(-4.8,33.0,2.1),u),(1.4,40.8,4.4),25,hand=.8*(1-u)+.3); lights(head(KA),.8,-1,**IS); lights(head(VK),1.5,1,**IS); emb_(); d2('flash',k=max(0,1-q/.20),col=(1,.86,.6))
BEATS.append((wk+.62,.6)); MA_('knee',wk+.62); MA_('wake',wk)
def kn(t,sayl=None,v='kneel',h=None,**f):
    v=np.array(PO[v] if isinstance(v,str) else v,float)
    if h is not None: v[3]=h
    he(t,v,YR,y=KY,**f); sayl and say(KA,t,sayl,**f); setm(MK,k=.12+.05*sin(t*3),al=1.,e=2.6)
@sh(S_('k10')-.15)
def k10(t,u): after(t); kn(t,'k10',h=-.10,sad=1.,wide=.45); iris(.8*(1-.6*u)); cu(KA,u,-.30,-.20,4.6,44,-.95,4.15,hand=.5); lights(head(KA),.60,-1,k=(1,.86,.76),r=(1,.28,.10),re=1.8); MGO.rise(t,(0,KY,0),2.6,7,.035,.2,.7*(1-u)); emb_(10)
@sh(S_('k11')-.30)
def k11(t,u): after(t); kn(t,'k11',h=.10-.24*ss(u,.2,.7),sad=1.,blink=.30+.7*bump(u,.05,.12,.18,.28)); cu(KA,u,.30,.18,4.6,46,-1.15,4.15,hand=.3); lights(head(KA),.55,1,k=(1,.86,.76),r=(1,.28,.10),re=1.7); emb_(8)
@sh(S_('v3')-.28)
def v3(t,u): after(t,near=60.); kn(t); v=np.array(KSTAND); v[3]+=.10; vz(t,v); say(VK,t,'v3',sad=.55,lit=1); cu(VK,u,-.28,-.20,5.0,42,-.75,4.45,hand=.25); lights(head(VK),1.9,-1,**IS); emb_(8)
ha=S_('@hand'); HA2=AP('@hand',.50)
LOOKH=B(t=(.26,0,.08),h=(.08,0,-.14),l=(.55,.10,0),r=(1.05,-.05,0),el=.55,er=1.25,a=(1.50,.05),b=(-.05,.05),ka=1.55,kb=1.60,z=-1.02)
def hand_(t,u,k=1.): kn(t,None,LOOKH,sad=.8,blink=.15); return at(KA,'armL.R',(-KA['ax'],-.45,1.75))
@sh(ha)
def hd1(t,u):   # the same hand
    after(t); p=hand_(t,u); setm(MK,k=.12+.5*bump(u,.1,.5,.7,1.),al=1.,e=3.4); y=KA.rotation_euler.z; f=V((sin(y),-cos(y),0)); s=V((cos(y),sin(y),0)); hd=V(head(KA)); shoot(p+f*(5.0-.4*u)-s*1.9+V((0,0,.1)),(p+hd)/2+V((0,0,.1)),36,hand=.3); d2('glow',p,r=1.6,k=.5*bump(u,.1,.5,.7,1.)+.12,col=(1,.72,.28)); lights(hd,.6,-1,k=(1,.86,.76),r=(1,.28,.10),re=1.7); FG1.set([p+V((.1,-.2,.55-.10*u))],.34,[(.9,.3+.2*sin(t),.5)]); emb_(8)
@sh(HA2)
def hd2(t,u):   # from up here he is as small as he feels
    after(t); hand_(t,u); vz(t,KSTAND,sad=.35); shoot(sway((-8.0,27.0,15.0),(-6.5,26.0,15.6),u),(1.6,44.5,4.2),24,hand=.3); lights(head(KA),1.1,-1,**IS); lights(head(VK),1.5,1,**IS); emb_(16)
@sh(S_('k12')-.14)
def k12(t,u): after(t); hand_(t,u); say(KA,t,'k12',sad=.95,angry=.1); cu(KA,u,-.38,-.28,4.4,44,-1.0,4.25,hand=.3); lights(head(KA),.58,-1,k=(1,.86,.76),r=(1,.28,.10),re=1.7); emb_(8)
@sh(S_('v4')-.18)
def v4(t,u): after(t,near=60.); hand_(t,u); vz(t,KLEAN); say(VK,t,'v4',sad=.35,angry=.25,lit=1,lookL=.3*(1-ss(u,.3,.5))); cu(VK,u,.30,.14,4.7,42,-.60,4.5,hand=.25); lights(head(VK),2.0,1,**IS); emb_(10)
ey=S_('@eye'); X3=S_('x3')
@sh(ey)
def ey1(t,u):   # slowly, towards the one thing in the hall that is not red
    q=t-ey; after(t); k=ss(u,.25,.75); kn(t,h=.05-.20*u,sad=.6*(1-k),angry=.15*k,blink=.25*(1-k)+bump(u,.44,.50,.53,.60)); iris(.25+.75*k); p=at(KA,'head',(-.27,-.70,4.73)); y=KA.rotation_euler.z; f=V((sin(y),-cos(y),0)); s=V((cos(y),sin(y),0)); d=lerp(3.5,1.15,soft(u)); shoot(p+f*d-s*.45*d+V((0,0,-.10*d)),p+s*.06*d,44,hand=.2); lights(p,.42,-1,k=(1,.84,.66),r=(1,.40,.14),re=1.6); d2('glow',p,r=1.0,k=.16*k,col=(1,.66,.16)); d2('flare',p,r=.30*(1+.1*sin(t*9)),k=.22*k,col=G_); d2('vignette',k=.6*u); k>.1 and [d2('ripple',p,r=2.6*((q*.5+i/3)%1),k=.25*k*(1-(q*.5+i/3)%1)) for i in range(3)]
MA_('eye',ey)
@sh(X3-.22)
def x3a(t,u):   # he raises his head
    q=t-X3+.22; after(t); kn(t,v=track(q,[(0,'kneel'),(1.1,'kneelup'),(9,'kneelup')]),angry=.35,sad=.4,wide=.35*u); iris(1.); cu(KA,u,.22,.08,4.0,44,-.75,4.35,hand=.3); lights(head(KA),.55,1,k=(1,.86,.72),r=(1,.40,.14),re=1.9); eyes(KA,(1,.70,.20),.22); emb_(8)
@sh(AP('x3',.52))
def x3b(t,u):   # the voice does not come from behind him. it comes from above everything
    after(t); kn(t,v=KNU,angry=.3,sad=.3); iris(1.); k=ss(u,.1,.9); ancient(t,(0,48,26),11*k+.01,t*.1,1.,.55*k,.8,yaw=0.,tilt=.5); d2('glow',(0,48,26),r=15,k=.35*k,col=(.5,.2,1)); d2('rays',(0,48,26),r=30,k=.35*k,col=(.72,.5,1)); MVI.rise(t,(0,43,0),8,20,.05,-.12,k); shoot(sway((-2.6,31.4,2.0),(-2.2,30.6,1.8),u),(0,45,11.5),20,hand=.35); lights(head(KA),.7,1,**IS); vz(t,KSTAND); d2('fade',k=ss(u,.88,1.))
MA_('above',AP('x3',.55))
# ================================================================ 7. older than heaven and hell
cr=S_('@create')
@sh(cr)
def cr1(t,u):   # there is somewhere that was never made, because making had not been thought of
    void_(t,wave=-9.,gold=.05); d2('fade',k=1-ss(u,0,.18)); ancient(t,(0,250,10),70,t*.08,1.,.75,1.); ancient(t,(0,300,10),118,-t*.05,1.,.45,.7,i=1); e=soft(u); shoot(crv([(-46,-70,4),(-20,-10,10),(4,60,22)],e),V((0,240,16)).lerp(V((0,620,90)),e),20,hand=.3,roll=.12*(1-u))
MA_('cosmos',cr)
@sh(S_('e1')-.20)
def e1(t,u):   # what you took for the sky has shoulders
    void_(t,gold=.10+.15*u); e=soft(u); shoot(V((-70,120,-50)).lerp(V((-54,150,-30)),e),V((0,620,150)),22,hand=.25); d2('glow',(0,640,180),r=150,k=.25*u,col=(.5,.3,1)); d2('warp',(0,600,170),kind='ring',r=140*((t*.4)%1),k=.35*(1-(t*.4)%1)); MVI.rise(t,(-50,170,-60),50,90,.35,.05,1.)
MA_('e1',S_('e1'))
li_=S_('@lid')
EP=MV['eyep']
@sh(li_-.15)
def lid(t,u):   # one eye
    q=t-li_; o=.04*ss(q,.0,.15)+.96*ez(.30,1.35,q,1.5); void_(t,gold=.15+.55*u,open_=o); k=ss(q,.25,1.); d2('glow',EP,r=95*k,k=.45*k,col=(1,.62,.22)); d2('glow',EP,r=150*k,k=.25*k,col=(.5,.2,1)); d2('rays',EP,r=200,k=.6*k,col=(1,.74,.36)); shoot(V(EP)+sway((26,-250,-26),(14,-215,-18),u),V(EP)+V((0,0,4)),23,hand=.4+1.2*k); hit(t,li_+.30,EP,(1,.66,.26),30,.8); MA_ and None
MA_('lid',li_+.30); HT['eye']=(li_+.30,'fire',3); BEATS.append((li_+.30,1.))
@sh(S_('e2')-.15)
def e2(t,u):   # and it knows his name
    o=1.-.10*bump(u,.42,.47,.50,.58); void_(t,gold=.7,open_=o); e=soft(u); d=lerp(205,96,e); shoot(V(EP)+V((10*(1-e),-d,-10+8*e)),V(EP),25,hand=.35); d2('glow',EP,r=95,k=.38,col=(1,.62,.22)); d2('rays',EP,r=210,k=.45,col=(1,.74,.36)); d2('warp',EP,kind='swirl',r=70,k=.25+.1*sin(t*2)); s=np.linspace(0,1,40); RWG.set([[(EP.x+cos(i*.285+x*2.2-t*.5)*(60+80*x),EP.y-20-60*x,EP.z+sin(i*.285+x*2.2-t*.5)*(50+66*x)) for x in s] for i in range(22)],.8*(np.sin(pi*np.clip(s,.02,.98))**.6)[None],t=t,al=.7); [o_.set(t,(EP.x+cos(t*.35+i*1.257)*72,EP.y-46,EP.z+sin(t*.35+i*1.257)*64),6.,1.) for i,o_ in enumerate(NGT)]; MVI.rise(t,(EP.x,EP.y-90,EP.z-60),60,120,.35,.06,1.)
wv=S_('@wave')
@sh(wv)
def wv1(t,u):   # the dark itself moves
    q=t-wv; void_(t,gold=1.-.3*u,open_=1.,wave=1.95*ez(0,1.3,q,1.2),wd=(0,1,.18)); [S__.set(t*.6,V(EP)+V((0,-60-300*ez(.06*i,1.3+.06*i,q,1.3),0)),(20+(260-40*i)*ez(.06*i,1.3+.06*i,q,1.3),)*2+(40,),.9*(1-ss(u,.75,1.)),(pi/2,0,0)) for i,S__ in enumerate((R2,RI7[6],R3))]; d2('glow',EP,r=130,k=.55,col=(1,.66,.28)); d2('rays',EP,r=260,k=.8,col=(.85,.6,1)); d2('warp',EP,kind='ring',r=30+260*ez(0,1.2,q,1.3),k=1.2*(1-u)); q>.5 and d2('blur',EP,k=.7*u); shoot(V(EP)+V((0,-205-24*u,-14)),V(EP),22,hand=.6+3*ss(u,.5,.9)); d2('fade',k=ss(u,.86,1.))
MA_('wave',wv); BEATS.append((wv+.7,1.4))
@sh(S_('@black'))
def blk(t,u): show(); mood(t,'dark9'); shoot((0,-10,2),(0,0,2),30); d2('fade',k=1.)
@sh(S_('@end'))
def end1(t,u):   # the one feather is still falling
    show(); mood(t,'dark9'); q=t-S_('@end'); p=V((.5*sin(q*1.3),0,2.9-.7*q)); fe1(t,p,1.,(.7*sin(q*1.3),.6,.4),.7*(1-ss(u,.75,1.))); lights(p,.4,1,(1,.80,.50),(1,.60,.22),1.2); FSI[0].set(t,(0,16,1.2),15,t*.05,1.5,.20*ss(u,.0,.3)); MGO.rise(t,(0,3,-5),8,12,.03,.12,.6); shoot((.2,-11,.6),(0,0,.9),28,hand=.2); d2('fade',k=ss(u,.90,1.))
MA_('title',S_('@end')+.05)
