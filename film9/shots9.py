# The story of Episode 4, shot by shot. Run inside film9.py.
MARKS_T={}; MA_=MARKS_T.__setitem__
RS=dict(k=(1,.88,.82),r=(1,.20,.09)); GS=dict(k=(1,.88,.70),r=(1,.70,.30)); CS=dict(k=(1,.82,.75),r=(1,.16,.07))
TCH=B(t=(.62,0,.12),h=(.02,0,-.08),l=(.60,.18,0),r=(1.10,.05,0),el=.9,er=.05,a=(1.50,.05),b=(-.05,.05),ka=1.55,kb=1.60,z=-1.02)
LOOKU=B(t=(-.10,0,.05),h=(-.30,0,.12),l=(.15,.16,0),r=(.15,.16,0),el=.35,er=.3,a=(.05,.08),b=(-.05,.08))
WARY=B(t=(.10,0,.2),h=(.02,0,-.1),l=(.45,.30,0),r=(.35,.30,0),el=.9,er=.7,a=(.30,.1),b=(-.35,.12),ka=.3,kb=.25,z=-.10)
SHIELD=B(t=(.22,0,.35),h=(-.06,0,-.3),l=(-.25,.35,0),r=(1.62,.10,.10),el=.7,er=.05,a=(.65,.1),b=(-.75,.12),ka=.75,kb=.2,z=-.38)
HANDUP=B(t=(.06,0,-.15),h=(-.02,0,.1),l=(.2,.25,0),r=(1.45,.10,.15),el=.5,er=.55,a=(.30,.08),b=(-.28,.1),ka=.25,kb=.2,z=-.10)
ARMED=B(t=(.10,0,-.2),h=(-.02,0,.2),l=(.6,.3,0),r=(1.25,.25,0),el=.8,er=.7,a=(.35,.12),b=(-.35,.12),ka=.35,kb=.3,z=-.14)
BACKOFF=B(t=(-.18,0,.1),h=(.05,0,0),l=(1.05,.35,0),r=(.95,.30,0),el=.8,er=.9,a=(-.25,.1),b=(.35,.12),ka=.2,kb=.45,z=-.08)
BOWM=B(t=(.50,0,0),h=(.30,0,.0),l=(.75,-.15,0),r=(.75,-.15,0),el=1.3,er=1.3,a=(.12,.05),b=(-.08,.05),ka=.25,kb=.2,z=-.05)
SITK0=B(t=(.10,0,0),h=(.34,0,.05),l=(.62,.40,0),r=(.62,.40,0),el=.72,er=.72,a=(1.50,.22),b=(1.50,.22),ka=1.45,kb=1.45)
SITK1=B(t=(-.06,0,0),h=(.02,0,0),l=(.62,.40,0),r=(.62,.40,0),el=.72,er=.72,a=(1.50,.22),b=(1.50,.22),ka=1.45,kb=1.45)
KSTAND=B(t=(-.08,0,.05),h=(.10,0,-.05),l=(.18,.48,0),r=(.18,.48,0),el=.40,er=.30,a=(.10,.14),b=(-.10,.14))
KLEAN=B(t=(.14,0,0),h=(.16,0,0),l=(.45,.40,0),r=(.45,.40,0),el=.5,er=.5,a=(.12,.14),b=(-.12,.14))
KROAR=B(t=(-.26,0,0),h=(-.34,0,0),l=(.55,1.0,0),r=(.55,1.0,0),el=.9,er=.9,a=(.28,.20),b=(-.28,.20),ka=.3,kb=.3,z=-.10)
KUP=B(t=(-.28,0,.35),h=(-.05,0,-.25),l=(1.7,.3,-.2),r=(2.75,.20,0),el=.9,er=.5,a=(.55,.12),b=(-.45,.14),ka=.5,kb=.4,z=-.15)
KDOWN=B(t=(.42,0,-.35),h=(-.30,0,.25),l=(.4,.6,0),r=(1.35,.05,0),el=.6,er=.0,a=(.85,.12),b=(-.65,.12),ka=.9,kb=.2,z=-.42)
KREST=B(t=(-.05,0,.05),h=(.12,0,-.05),l=(.15,.45,0),r=(.95,.10,0),el=.4,er=.55,a=(.10,.14),b=(-.10,.14))
def crv(P,u):   # a road for the camera through given points, with no corners
    P=[V(p) for p in P]; n=len(P)-1; x=min(.99999,max(0,u))*n; i=int(x); f=x-i; g=lambda k:P[min(n,max(0,k))]; a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); return .5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
def dust9(t,k=1.,c=(0,0,0),r=9,h=7): MG.rise(t,c,r,h,.030,.10,k); MW.rise(t,(c[0],c[1],c[2]),r*1.3,h*1.4,.022,.07,.8*k)
# ================================================================ 1. the forbidden symbol
o_=S_('@open'); O2=ap('@open',.52)
@sh(0)
def open1(t,u):   # gold, under broken stone, breathing
    q=t; e=soft(u); temple_(t,sk=.35+.65*(.5+.5*sin(q*2.2-1.2))+.4*ss(q,0,1.),shaft=.14); setm(MV['symm'],k=1.); dust9(t,1.2,(0,0,0),3.4,2.6); shoot(V((.35,-1.25,.62)).lerp(V((1.9,-5.6,3.0)),e),V((.05,.25,.0)).lerp(V((0,.1,.2)),e),lerp(40,30,e),hand=.5); lights((0,0,1),.05,1,**GS); d2('glow',(0,0,.2),r=3.4,k=.30+.22*sin(q*2.2),col=(1,.66,.24)); d2('flare',(0,-.1,.1),r=1.5,k=.35*(.5+.5*sin(q*2.2)),col=G_); d2('vignette',k=.6)
@sh(O2)
def open2(t,u):   # the place it sleeps in, and somebody coming up the steps
    e=soft(u); temple_(t,sk=.9,shaft=.24); ph,_=go(KA,t,O2-3.0,S_('@approach')+3.4,(0,-31.,-.3),(0,-13.5)); face(KA,t); dust9(t,1.,(0,-4,0),16,14); birds(t,(-6,-30,26),13,10); shoot(V((7.5,13.5,3.2)).lerp(V((4.6,12.,5.4)),e),V((-1.4,-14,8.6)).lerp(V((-.6,-14,7.0)),e),19,hand=.4); lights((0,-20,5),.6,1,**GS); d2('rays',(16,-20,34),k=.55,col=(1,.90,.70)); d2('glow',(0,0,.3),r=5,k=.4,col=(1,.66,.24))
A1_=ap('@approach',.34); A2_=ap('@approach',.68); a0=S_('@approach')
def walkin(t): return go(KA,t,a0-1.6,S_('@kneel')+.05,(0,-15.0),(0,-3.4))
@sh(a0)
def app1(t,u): temple_(t,sk=.9,shaft=.20); walkin(t); face(KA,t); y=KA.location.y; dust9(t,1.,(0,-6,0),10,8); shoot((4.9-.5*u,y+3.6-.8*u,1.25),(-.15,y+.2,3.6),27,hand=.8); lights((0,y,4.4),.55,1,**GS); d2('rays',(-14,4,28),k=.4,col=(1,.90,.70))
@sh(A1_)
def app2(t,u): temple_(t,sk=.9,shaft=.16); walkin(t); face(KA,t,wide=.25*ss(u,.3,.6),lookL=0); P(KA,'head',.16*ss(u,.25,.6),0,.0); cu(KA,u,.34,.16,4.6,42,-.15,4.42,hand=.6); lights(head(KA),.6,1,**GS); dust9(t,1.,(0,-6,0),8,8)
@sh(A2_)
def app3(t,u): temple_(t,sk=1.1+.4*u,shaft=.18); walkin(t); face(KA,t); y=KA.location.y; e=soft(u); dust9(t,1.4,(0,0,0),5,4); shoot((-2.9,y-4.8,7.0-.6*e),(.25,y+3.6,.9),24,hand=.6); lights((0,y,4.4),.4,-1,**GS); d2('glow',(0,.2,.3),r=5.5,k=.45,col=(1,.66,.24)); d2('flare',(0,.1,.2),r=2.2*u,k=.5*u,col=G_)
kn=S_('@kneel'); TK=S_('@touch')+.30
def kneeling(t,**f): me(t,track(t,[(kn-.05,'stand'),(kn+.75,'kneelup'),(kn+1.1,'kneelup'),(TK,TCH)]),0,-2.9,yaw=pi,am=.6,**f)
@sh(kn)
def kneel1(t,u): temple_(t,sk=1.4,shaft=.16); kneeling(t,wide=.2); e=soft(u); shoot(V((3.6,1.2,1.0)).lerp(V((2.9,1.0,.9)),e),V((-.2,-2.5,3.1)).lerp(V((-.1,-2.1,1.9)),e),30,hand=.6); lights((0,-2.6,3),.55,1,**GS); dust9(t,1.4,(0,0,0),4,3); d2('glow',(0,-.4,.2),r=4,k=.4,col=(1,.66,.24))
def awake(t,**k):   # what runs out from under his hand
    q=t-TK; g=ss(q,0,.25); temple_(t,'day9','gold9',ss(q,.1,1.6),**{**dict(lit=1.05*g,lr=34*ei(TK,TK+1.7,t,.8),rune=ss(q,.5,1.6),sk=1.2+1.6*bump(q,-.02,.05,.3,1.2)+.5*g,shaft=.14,shake=.5*bump(q,.0,.1,.8,2.)),**k})
def ei(a,b,t,p=1.): return min(1,max(0,(t-a)/(b-a)))**p
@sh(S_('@touch'))
def touch1(t,u):   # one finger's width of stone, and then the whole floor
    q=t-TK; awake(t); kneeling(t,wide=.3); p=fist(KA); on=q>0; shoot((3.1-.3*u,1.9,1.35),(p.x+.35,p.y-.35,1.25),30,hand=.6+1.2*on); lights((0,-2,2),.5,1,**GS); hit(t,TK,(p.x,p.y+.1,.25),G_,3.2,1.1,GC); shock(R2,t,TK,(0,-.4,.2),12,.6); shock(R3,t,TK+.06,(0,-.4,.2),20,.8); SG.burst(t,TK,(0,-.6,.1),7,10,.09,70); MG.rise(t,(0,-.5,0),5,5,.05,.9,ss(q,0,.2)); d2('embers',n=18,col=(1,.72,.30),k=1.2*on); arcs(t,(p.x,p.y,.2),.5,.9,(1,.82,.38),4*on,.03)
HT['touch']=(TK,'gold',5)
TK2=ap('@touch',.42)
@sh(TK2)
def touch2(t,u):   # the light goes looking for the walls
    q=t-TK; awake(t); kneeling(t,wide=.8,open=.2); a=-1.05+1.25*soft(u); r_=10.5; shoot((sin(a)*r_,-2.9-cos(a)*r_,4.2+4.2*u),(0,-1.2,3.0),23,hand=.8); lights((0,-2.6,3),.7,1,**GS); shock(R2,t,TK2+.05,(0,0,.2),34,1.1); shock(R3,t,TK2+.45,(0,0,.2),34,1.1); BG.set(t,(0,0,0),(2.6*ss(u,.02,.2),2.6*ss(u,.02,.2),30),.55*(1-ss(u,.75,1.))); MG.rise(t,(0,0,0),9,12,.06,.5,1.4); S2.hang(t,(0,0,0),11,7,.16,ss(q,.2,1.6),70,3.8); s=np.linspace(0,1,34); RG.set([[(cos(i*1.05+x*4+t*3)*(3.4+3*x),sin(i*1.05+x*4+t*3)*(3.4+3*x),.3+x*9*ss(q,0,1.)) for x in s] for i in range(6)],.13*(np.sin(pi*s)**.6)[None],t=t); SSY[0].set(t,(0,0,7.5),8*ss(q,.1,.9),t*.2,1.2*ss(q,.1,.9),.42,flat=True); d2('rays',(0,0,4),k=.7*bump(u,0,.1,.5,1.),col=(1,.80,.42)); d2('embers',n=22,col=(1,.72,.30),k=1.1)
KS_=S_('k1')
def risen_(t,yaw=pi,v=LOOKU,**f): me(t,track(t,[(KS_-.3,TCH),(KS_+.5,v),(KS_+9,v)]),0,-2.9,yaw=yaw,am=1.,**f)
def ruin9(t,k=1.,**q_): q=t-KS_; temple_(t,'gold9',lit=1.,lr=40,rune=1.,sk=1.5+.3*sin(t*3),shaft=.10,**q_); S2.hang(t,(0,0,0),12,8,.16,k,70,4.2); MG.rise(t,(0,0,0),10,11,.05,.35,1.2)
@sh(KS_-.12)
def k1(t,u): ruin9(t); risen_(t,wide=.5); say(KA,t,'k1',wide=.75,sad=.15,amp=.9); P(KA,'head',-.18-.10*u,0,.35-.7*soft(u)); cu(KA,u,.46,.05,4.7,40,-.40,4.45,hand=.5); lights(head(KA),.75,1,**GS); d2('embers',n=16,col=(1,.72,.30),k=.9)
RED=ap('@red',.42)
@sh(S_('@red'))
def red1(t,u):   # the gold goes out. what comes instead is older
    q=t-RED; k=ss(q,-.12,.30); temple_(t,'gold9','red9',ss(q,0,.6),lit=1-.75*bump(q,-.35,-.1,.0,.25),lr=40,rune=1-.7*bump(q,-.35,-.1,0,.3),red=k,runer=k,sred=k,sk=1.5*(1-.95*bump(q,-.40,-.12,-.03,.04))+1.3*bump(q,0,.05,.3,1.),shaft=.08*(1-k),shake=.7*k); risen_(t,wide=.6); e=soft(u); shoot(V((1.3,-1.8,4.8)).lerp(V((.35,-.75,1.55)),e),(0,.25,0),29,roll=.35*e,hand=.6+2*k); lights((0,-1,2),.3,1,**(GS if k<.5 else RS)); hit(t,RED,(0,.1,.2),RD,1.9,.7,RC); shock(RR[0],t,RED,(0,0,.2),12,.7); shock(RR[1],t,RED+.12,(0,0,.2),20,.9); k>.05 and (MR.rise(t,(0,0,0),4.5,5,.05,.7,k),smoke9(t,(0,0,0),3.6,.30*k,2.)); floorbolts(t,(0,0),4,5,k,(1,.20,.08)); d2('glow',(0,0,.2),r=5,k=.55*k,col=(1,.10,.04))
HT['red']=(RED,'crimson',5)
def cursed(t,k=1.,**q_): temple_(t,**{**dict(a='red9',lit=.75+.25*sin(t*2.6),lr=40,red=1.,rune=1.,runer=1.,sred=1.,sk=1.5+.6*sin(t*2.6),shaft=.0,shake=.35),**q_}); S2.hang(t,(0,0,0),13,9,.18,1.,75,4.2); MR.rise(t,(0,0,0),11,11,.05,.35,1.1*k)
@sh(S_('u1')-.12)
def u1(t,u):   # it says his name without saying it
    e=soft(u); cursed(t); risen_(t,wide=.7); RT.set([[(cos(i*1.05+x*5.2-t*1.3)*(3.6-1.6*x),-2.9+sin(i*1.05+x*5.2-t*1.3)*(3.2-1.4*x),.2+x*8.4) for x in np.linspace(0,1,34)] for i in range(6)],.20*(np.sin(pi*np.linspace(0,1,34))**.7)[None]*ss(u,0,.3),t=t); PV.set([(3.8*cos(i*2.4+t*.4),-2.9+3.6*sin(i*2.4+t*.4),.3+2.4*((i*.37+t*.12)%1)) for i in range(26)],[.55+.7*((i*.31)%1) for i in range(26)],[.45+.45*((i*.7+t*.12)%1) for i in range(26)]); shoot(V((.6,-13.4,2.2)).lerp(V((.3,-10.6,2.5)),e),(0,-1.5,4.4),27,hand=.5); lights((0,-2.6,4.4),.35,1,**RS); rim((0,5,9),(0,-2.9,4),1500,(1,.12,.05)); d2('ripple',(0,-2.9,4.4),r=9*u,k=.4*(1-u)); d2('warp',(0,-1,4),kind='swirl',r=9,k=.22*sin(pi*u)); d2('vignette',k=.75)
K2T=S_('k2')
@sh(K2T-.18)
def k2(t,u):
    cursed(t); q=t-K2T; yw_=pi+track(q,[(-.18,[0.]*21),(.10,[2.2]*21,'x'),(.62,[2.2]*21),(.85,[1.0]*21,'x'),(3,[1.0]*21)])[0]; me(t,WARY,0,-2.9,yaw=yw_,am=1.4); say(KA,t,'k2',wide=.8,angry=.35,amp=1.15); s=KA.rotation_euler.z; p=V((0,-2.9,4.5)); a=pi+2.0-.45*soft(u); shoot(p+V((sin(a)*5.9,-cos(a)*5.9,-.7)),p+V((0,0,-.15)),31,hand=1.3); lights(head(KA),.95,1,**RS); d2('whip',dx=700,k=1-ez(K2T-.10,K2T+.10,t)); d2('embers',n=22,col=(1,.30,.10),k=1.2)
ca=S_('@calling'); CB=ap('@calling',.34); CC=ap('@calling',.70)
@sh(ca-.02)
def call1(t,u): cursed(t); me(t,WARY,0,-2.9,yaw=pi,am=1.1,wide=.45,sad=.3); P(KA,'head',.28*ss(u,.15,.6),0,.1); cu(KA,u,-.55,-.34,5.0,38,-.25,4.35,hand=.4); lights(head(KA),.7,-1,**RS); alight(0,(0,-.4,1.),260+150*sin(t*2.6),(1,.10,.04)); d2('embers',n=22,col=(1,.30,.10),k=1.1)
@sh(CB)
def call2(t,u):   # from above: a sign as wide as the temple, and one small figure in the middle of it
    e=soft(u); cursed(t); me(t,WARY,0,-2.9,yaw=pi,wide=.4); shoot((3.2*sin(.5+.5*u),-3.4,29-7*e),(0,1.6,0),23,roll=.25+.35*e,hand=.5); lights((0,-2.6,5),.5,1,**RS); [shock(RR[i%3],t,CB+.05+.75*i,(0,0,.25),30,1.4) for i in range(4) if 0<=t-(CB+.05+.75*i)<1.4]; SAB[0].set(t,(0,0,.35),9.5,-t*.15,1.3*ss(u,.05,.5),.8*ss(u,.05,.5),flat=True); floorbolts(t,(0,0),16,8,1.,(1,.20,.08)); d2('glow',(0,0,.3),r=13,k=.35+.15*sin(t*2.6),col=(1,.10,.04)); d2('warp',(0,0,0),kind='swirl',r=14,k=.18*e)
@sh(CC)
def call3(t,u):   # what stands here begins to tremble
    q=t-CC; cursed(t,shake=1.2); me(t,'guard',0,-2.9,yaw=pi,wide=.6,angry=.3); shoot((-8.6+1.6*u,-10.6,1.1),(1.4,3.,6.4),20,hand=1.6); lights((0,-2.6,4.4),.8,1,**RS); [PU,P2][0].set([(26*cos(i*1.26+.3),2+26*sin(i*1.26+.3),20-19*((i*.37+q*.6)%1)) for i in range(20)],[.7+1.0*((i*.31)%1) for i in range(20)],[.35+.6*((i*.37+q*.6)%1) for i in range(20)]); S1.burst(t,CC+.3,(-12,8,18),7,12,.40,60); MR.rise(t,(0,6,0),14,14,.07,.4,1.2); floorbolts(t,(0,3),12,7,1.,(1,.20,.08)); d2('embers',n=28,col=(1,.30,.10),k=1.3)
# ================================================================ 2. the gate
sp=S_('@split'); RI=S_('@rise'); RI1=RI+.80*(S_('@seal')-RI)
def hole(t,**k):   # the temple with its floor gone
    temple_(t,**{**dict(a='gate9',lit=.8,lr=40,red=1.,rune=1.,runer=1.,sred=1.,sk=1.2,shaft=0.,slab=1.,pit=1.,rise=0.,on=0.,shake=.15),**k}); d2('glow',(0,GY,-4),r=15,k=.45*k.get('pit',1.),col=(1,.12,.04)); alight(0,(0,GY,-2),9000*k.get('pit',1.),(1,.13,.05)); alight(1,(0,GY-3,GZ),7000*k.get('open_',0.),(1,.14,.10))
ASP=(0,-2.9)
@sh(sp)
def split1(t,u):   # the floor lets go of itself
    q=t-sp; D=S_('@rise')-sp; k=min(1,q/(D+1.6)); hole(t,b=None,a='red9' if q<.3 else 'gate9',slab=.62*k,pit=ss(q,.1,.8),shake=1.5,rise=-1); me(t,track(q,[(0,'guard'),(.35,BACKOFF,'x'),(1.1,'blockup'),(9,'guard')]),0,-2.9-1.0*ez(.1,.5,q),yaw=pi,am=1.3,wide=.9,open=.35,wind=.5); shoot(V((-9.5,-9.0,1.3)).lerp(V((-7.6,-10.6,1.7)),soft(u)),(1.2,8.,4.2+1.4*u),21,hand=2.4); lights((0,-3,4.4),.9,1,**RS); PU.blast(t,sp+.05,(0,9.,.2),17,1.5,.35,18,.8); P2.blast(t,sp+.5,(0,GY+2,0),15,1.6,.9,16,.8); S1.burst(t,sp+.06,(0,8.,0),13,13,.45,80); S2.burst(t,sp+.45,(0,GY,0),16,12,.5,80); shock(RR[0],t,sp+.05,(0,GY,.3),30,.9); MR.rise(t,(0,GY,-6),11,22,.09,.7,1.3); d2('rays',(0,GY,-2),k=.8*ss(q,.1,.7),col=(1,.20,.08)); d2('embers',n=34,col=(1,.34,.10),k=1.5); d2('warp',(0,GY,2),kind='heat',r=18,k=.9)
def up9(t): x=min(1,max(0,(t-RI)/(RI1-RI))); return -1+x*x*(3-2*x)
@sh(RI)
def rise1(t,u):   # and something that was built to be forgotten comes up into the light
    q=t-RI; r_=up9(t); hole(t,slab=.62*min(1,(q+S_('@rise')-sp)/(S_('@rise')-sp+1.6)) if 0 else lerp(.40,1.,ss(u,0,.85)),rise=r_,shake=1.4*(t<RI1),on=.02); me(t,'blockup' if q<.5 else LOOKU,0,-3.9,yaw=pi,am=1.2,wide=.9,open=.4,wind=.6); shoot(V((4.6,-17.5,1.0)).lerp(V((2.2,-20.5,1.5)),soft(u)),(0,10,6.6+4.4*soft(u)),19,hand=1.8+2*(t>RI1)*(1-ss(t,RI1,RI1+.5))); lights((0,-3.5,4.4),.8,1,**RS); zt=GZ+28*r_
    P2.set([(14.5*cos(i*2.4)*(1 if abs(cos(i*2.4))>.3 else 1.4),GY+2.6*sin(i*1.7),max(.3,zt+14.5*sin(i*2.4)-1.5*((t*1.2+i*.3)%1))) for i in range(24)],[.8+1.1*((i*.31)%1) for i in range(24)],[.3+.6*((t*1.2+i*.3)%1) for i in range(24)]); S1.set(np.stack([(S1.u[:,0]-.5)*30,GY-2+(S1.u[:,1]-.5)*7,np.maximum(-3,(zt+9)*S1.u[:,2]+4-14*((t*.7+S1.u[:,3])%1))],1),.35*S1.u[:,4],S1.u[:,:3]*6+t*4); MR.rise(t,(0,GY,-6),12,26,.09,.6,1.2); hit(t,RI1,(0,GY-3,.5),RD,8,1.1,RC); shock(RR[0],t,RI1,(0,GY-2,.4),36,1.); PU.blast(t,RI1,(0,GY-4,.2),20,1.4,.4); floorbolts(t,(0,2),14,6,1.,(1,.20,.08)); d2('rays',(0,GY,0),k=.7,col=(1,.20,.08)); d2('embers',n=34,col=(1,.34,.10),k=1.4)
HT['rise']=(RI1,'crimson',5)
se9=S_('@seal'); SG0=se9+.10; SG1=se9+.93*(S_('@vortex')-se9)
def signs_on(t): return min(1.,max(0,(t-SG0)/(SG1-SG0)))
SE2=ap('@seal',.52)
@sh(se9)
def seal1(t,u):   # sixteen words, one after another
    n=signs_on(t); hole(t,on=n,shake=.25); me(t,LOOKU,0,-3.9,yaw=pi,wide=.6); a=pi/2-2*pi*n*1.0; e=soft(u); c=V((cos(a)*11,GY-1.9,GZ+sin(a)*11)); q_=V((cos(a+.35)*8.6,GY-9.5,GZ+sin(a+.35)*8.6)); shoot(q_,V((cos(a+.12)*10.8,GY,GZ+sin(a+.12)*10.8)),27,roll=.10,hand=.8); lights(tuple(c),.6,1,(1,.76,.5),(1,.20,.08)); c2=MV['gring'].matrix_world.to_quaternion()@V((0,0,1)); [d2('flare',(cos(pi/2-2*pi*i/16-.0)*11.0,GY-1.9,GZ+sin(pi/2-2*pi*i/16)*11.0),r=2.6*(1-j),k=.9*(1-j),col=G_) for i in range(16) for j in[(t-(SG0+(SG1-SG0)*i/16/1.12))/.4] if 0<=j<1]; MG.rise(t,(0,GY-3,0),12,22,.05,.3,1.2); MR.rise(t,(0,GY,-6),12,26,.08,.5,1.); d2('embers',n=18,col=(1,.60,.24),k=1.)
@sh(SE2)
def seal2(t,u):   # all of it, turning
    n=signs_on(t); e=soft(u); hole(t,on=n,shake=.4,pit=1.); me(t,LOOKU,0,-3.9,yaw=pi,wide=.6,wind=.3); shoot(V((-7.6,-13.5,2.0)).lerp(V((-5.0,-15.0,3.0)),e),(0,GY-4,10.2),18,hand=.8); lights((0,-3.5,4.4),.7,1,**RS); MG.rise(t,(0,GY-3,0),14,22,.06,.35,1.3); MR.rise(t,(0,GY,-6),12,26,.08,.5,1.); SSY[0].set(t,(0,GY-2.4,GZ),8.6*n,t*.5,1.3*n,.55*n,face=0); arcs(t,(0,GY-2,GZ-6),5,12,(1,.24,.10),int(6*n),.12); d2('glow',(0,GY,GZ),r=13,k=.5*n,col=(1,.40,.14)); d2('embers',n=26,col=(1,.50,.18),k=1.2)
vo=S_('@vortex'); VX=vo+.42; VO2=ap('@vortex',.60)
def storm9(t,k=1.,dust=True,op=None):   # everything the gate does to the air in front of it
    s=np.linspace(0,1,34); G=(0,GY,GZ); RT.set([[(cos(i*.66+x*4.4-t*3.2)*(17-9*x),GY-13*(1-x)**1.4,GZ+sin(i*.66+x*4.4-t*3.2)*(15-7*x)) for x in s] for i in range(9)],.24*k*(np.sin(pi*s)**.6)[None],t=t); RV.set([[(cos(i*.9+x*5.0-t*2.4+1)*(15-7.5*x),GY-10*(1-x)**1.3,GZ+sin(i*.9+x*5.0-t*2.4+1)*(14-6.5*x)) for x in s] for i in range(7)],.55*k*(np.sin(pi*s)**.7)[None],t=t)
    PV.set([(cos(i*2.4-t*1.4)*(8.8+3*((i*.31)%1)),GY-1.6-1.6*((i*.7)%1),GZ+sin(i*2.4-t*1.4)*(8.8+3*((i*.31)%1))) for i in range(28)],[1.0+1.1*((i*.41)%1)*k for i in range(28)],[.40+.35*((i*.7+t*.3)%1) for i in range(28)]); f=(MG.u[:,0]+t*.9*(.5+MG.u[:,1]))%1; a=MG.u[:,2]*6.28+f*3; R=4+13*f; MG.set(np.stack([np.cos(a)*R,GY-2-16*f*MG.u[:,3],GZ+np.sin(a)*R*.9],1),.10*np.sin(pi*f)*(.4+MG.u[:,5])*k)
    f=(MR.u[:,0]+t*.6*(.6+MR.u[:,1]))%1; a=MR.u[:,2]*6.28-t*1.2-f*4; R=18*(1-f)+3; MR.set(np.stack([np.cos(a)*R,GY-14*(1-f)**1.5,np.maximum(.2,GZ+np.sin(a)*R*.85)],1),.085*np.sin(pi*f)*(.4+MR.u[:,5])*k); d2('warp',G,kind='swirl',r=17,k=.42*k); d2('warp',G,kind='pinch',r=20,k=.40*k); d2('glow',G,r=14,k=.42*k,col=(1,.12,.12)); arcs(t,(0,GY-2.2,GZ-9),8.6,17,(1,.24,.10),int(4*k),.12); arcs(t,(0,GY-2.2,GZ-9),7.6,17,(.72,.30,1),int(3*k),.10,seed=5)
def gate_(t,op=1.,k=1.,**q_): hole(t,**{**dict(on=1.12,gred=.35,open_=op,shake=.30*k,lit=.7+.3*sin(t*3)),**q_}); storm9(t,k)
@sh(vo)
def vortex1(t,u):   # it opens
    q=t-VX; o=ez(-.02,.85,q); hole(t,on=1.12,gred=.35*ss(q,0,.6),open_=o,shake=.5+1.2*bump(q,0,.1,.7,1.8),storm=1.+2.2*bump(q,-.02,.04,.2,.7)); q>0 and storm9(t,ss(q,.0,.6)); me(t,LOOKU if q<0 else track(q,[(0,LOOKU),(.14,'blockup','x'),(1.2,'blockup'),(1.8,'guard')]),0,-3.9,yaw=pi,am=1.2,wide=.7,wind=1.*ss(q,0,.3)); e=soft(u); shoot(V((6.4,-15.5,1.3)).lerp(V((3.4,-19.8,2.2)),e),(0,GY-5,9.4),18.5,hand=.8+3.2*bump(q,-.02,.03,.3,1.)); lights((0,-3.5,4.4),.8,1,**RS); OG.set(t,(0,GY-1,GZ),max(.01,3.2*ss(q,-.38,-.05)*(1-ss(q,-.05,.05))),1.); hit(t,VX,(0,GY-2,GZ),(1,.16,.14),13,1.5,(1,.86,.80)); [shock(R_,t,VX+.05+.16*i,(0,GY-2.4,GZ),26+7*i,.9,(pi/2,0,0)) for i,R_ in enumerate((RR[0],R2,RR[1]))]; shock(RR[2],t,VX+.02,(0,GY-4,.4),40,1.2); S2.burst(t,VX,(0,GY-2,3),17,12,.45,80,dirn=(0,-.8,0)); SG.burst(t,VX,(0,GY-2,GZ),20,7,.13,110,dirn=(0,-.9,0)); PU.blast(t,VX,(0,8,.2),24,1.5,.35); [shock((R3,RR[0])[i%2],t,VX+1.1+.55*i,(0,GY-2.4,GZ),24,.9,(pi/2,0,0)) for i in range(4)]; d2('rays',(0,GY,GZ),k=.8*ss(q,0,.3),col=(1,.24,.20)); d2('embers',n=40,col=(1,.34,.14),k=1.6)
HT['open9']=(VX,'purple',8)
@sh(VO2)
def vortex2(t,u):   # a very small person, and the light of another world on their face
    gate_(t,1.,1.1); me(t,'guard',0,-3.9,yaw=pi,am=1.4,wide=.75,open=.25,wind=1.2); a=-2.75+.55*soft(u); p=V((0,-3.9,4.3)); shoot(p+V((sin(a)*6.4,-cos(a)*6.4,-1.3+.5*u)),p+V((0,.2,.05)),25,hand=1.1); lights(head(KA),.9,1,**RS); S1.set(np.stack([(S1.u[:,0]-.5)*16,-9+((S1.u[:,1]+t*(.5+.6*S1.u[:,2]))%1)*20,.4+S1.u[:,3]*9],1),.16*S1.u[:,4],S1.u[:,:3]*6+t*7); d2('embers',n=36,col=(1,.34,.14),k=1.5); [shock((R3,RR[0])[i%2],t,VO2+.1+.6*i,(0,GY-2.4,GZ),24,.9,(pi/2,0,0)) for i in range(4)]; d2('lines',(0,GY,GZ),k=.28,col=(1,.40,.30))
@sh(S_('u2')-.10)
def u2(t,u):   # a face that is not there
    e=soft(u); gate_(t,1.,1.,storm=.8+.25*sin(t*9)); KA.location=(0,-900,0); SAB[1].set(t,(0,GY-3.0,GZ),4.6+1.8*e,-t*.35,1.3*ss(u,.0,.35),.90*bump(u,.02,.3,.8,1.),face=0,e=2.4); SSY[1].set(t,(0,GY-2.4,GZ),7.6,t*.2,1.3,.35*bump(u,.05,.3,.8,1.),face=0); shoot(V((0,-9.5,8.6)).lerp(V((0,-3.6,10.6)),e),(0,GY,GZ-.4),23,roll=.18*sin(t*.9),hand=1.); lights((0,GY,GZ),.3,1,**RS); d2('ripple',(0,GY-3,GZ),r=12*u,k=.4*(1-u)); d2('warp',(0,GY-3,GZ),kind='ring',r=16*((t*.9)%1),k=.8*(1-(t*.9)%1)); d2('vignette',k=.7); d2('embers',n=20,col=(1,.34,.14),k=1.2)
@sh(S_('k3')-.12)
def k3(t,u): gate_(t,1.,1.); me(t,B(t=(.10,0,.12),h=(-.12,0,-.05),l=(.55,.55,0),r=(1.05,.35,0),el=.7,er=.6,a=(.4,.12),b=(-.45,.12),ka=.4,kb=.3,z=-.14),0,-3.9,yaw=pi,am=1.4,wind=1.2); say(KA,t,'k3',angry=.65,wide=.45,sad=.2,amp=1.25); cu(KA,u,-.34,-.18,4.5,40,-.40,4.42,hand=1.4); lights(head(KA),1.05,1,(1,.66,.60),(1,.20,.10),2.2); S1.set(np.stack([(S1.u[:,0]-.5)*12,-10+((S1.u[:,1]+t*(.5+.6*S1.u[:,2]))%1)*14,.6+S1.u[:,3]*7],1),.09*S1.u[:,4],S1.u[:,:3]*6+t*7); d2('embers',n=34,col=(1,.34,.14),k=1.5); d2('lines',tuple(head(KA)),k=.35*ss(u,.3,.5),col=(1,.40,.30))
br=S_('@breath'); BR2=ap('@breath',.55)
@sh(br)
def breath1(t,u): gate_(t,1.,.8); q=u*(BR2-br); me(t,'stand',0,-3.9,yaw=pi,am=1.6,wind=.8,blink=bump(u,.12,.35,.80,.95),sad=.25,open=.22*bump(u,.3,.5,.65,.8)); P(KA,'torso',-.07*sin(pi*u),0,0); cu(KA,u,.16,.08,3.5,48,-.05,4.52,hand=.4); lights(head(KA),.85,1,(1,.66,.60),(1,.20,.10),2.); d2('embers',n=20,col=(1,.34,.14),k=1.1)
@sh(BR2)
def breath2(t,u):   # the sign on his wrist has made up its mind
    gate_(t,1.,.9); k=ss(u,.1,.5); me(t,HANDUP,0,-3.9,yaw=pi,am=.8,wind=.8,angry=.35); p=at(KA,'armL.R',(-KA['ax'],-.66,2.66)); shoot(p+V((-1.6,2.6,.5)),p+V((0,0,.05)),40,hand=.7); lights(tuple(p),.35,1,(1,.66,.60),(1,.20,.10),1.5); wrist(t,.4+1.*k); OG.set(t,p,.07*k,.5); arcs(t,p-V((0,0,.4)),.5,.9,(1,.82,.38),int(4*k),.025); f=(MW.u[:,0]+t*1.2)%1; MW.set(np.stack([p.x+(MW.u[:,1]-.5)*1.4,p.y+3*f,p.z+(MW.u[:,2]-.5)*1.4+.6*f],1),.025*np.sin(pi*f)*k); d2('embers',n=18,col=(1,.60,.24),k=1.1)
en=S_('@enter'); ENJ=ap('@enter',.40); ENX=ap('@enter',.66)
def inpos(t):   # a walk, a run, a leap into the eye of it
    y0=-3.9; q=t-en
    if t<ENJ: e=(t-en)/(ENJ-en); return V((0,lerp(y0,6.6,e**1.5),0)),0.
    e=min(1,(t-ENJ)/(ENX-ENJ)); return V((0,lerp(6.6,GY+3,e),-.2+(GZ-3.2)*(1-(1-e)**1.8))),e
@sh(en)
def enter1(t,u):
    gate_(t,1.,1.2,storm=1.+.8*ss(t,ENJ,ENX)); p,e=inpos(t)
    if e<=0: run(KA,(p.y+3.9)*.80); put(KA,p.x,p.y,0,yaw=pi); [(P(KA,'tail.'+S,.5,.1*sin(t*9)),P(KA,'tip.'+S,.5,.1*sin(t*11))) for S in 'LR']; face(KA,t,angry=.5)
    else: me(t,'fly',p.x,p.y,p.z,pi,.4,pitch=.5*e,sc=max(.02,1-.55*ss(e,.55,1.)),wind=1.2); aeron_gold(t,.8*e*(e<.9),2,.5*e)
    s=np.linspace(0,1,34); e>0 and RG.set([[(sin(i*1.1+x*7+t*8)*(.9*x+.2),p.y-9*x*e,p.z+3.0+cos(i*1.1+x*7+t*8)*(.9*x+.2)-1.8*x*e) for x in s] for i in range(8)],.20*(1-s)[None],t=t); c=V((-1.7,p.y-8.2,2.0)).lerp(V((-.8,p.y-7.6,p.z+2.)),e); shoot(c,V((0,p.y+4,p.z+3.6)).lerp(V((0,GY+2,GZ)),.35+.5*e),20,roll=.25*e,hand=1.5); lights((p.x,p.y,p.z+4),.8,1,**RS); hit(t,ENX,(0,GY,GZ),(1,.72,.34),9,1.4,GC); d2('speed',ang=pi/2,k=.8*e,col=(1,.42,.30)); d2('blur',(0,GY,GZ),k=.5*e); d2('embers',n=36,col=(1,.34,.14),k=1.6); d2('flash',k=ss(t,ENX+.03,ENX+.12)*(1-ss(t,ENX+.12,ENX+.30)),col=(1,.75,.45))
HT['in9']=(ENX,'black',6)
ENC=ENX+.42*(S_('@tunnel')-ENX)
@sh(ENX+.14)
def enter2(t,u):   # and the door closes behind him
    q=t-ENC; o=1-ez(ENX+.18,ENC+.02,t)*.999; hole(t,on=1.12*(q<.1) if q<.1 else .0,gred=1.,open_=max(0,o) if q<.02 else 0.,shake=1.,lit=1-ss(q,0,.3),rune=1-ss(q,0,.3),sk=.3,pit=1-ss(q,.0,.3),storm=1.5); q<.05 and storm9(t,o); shoot((3.0,-15.5,2.2),(0,GY-5,9.6),18.5,hand=2.6); lights((0,-3.5,4.4),.3,1,**RS); hit(t,ENC,(0,GY-2,GZ),(1,.18,.14),11,1.4); shock(RR[0],t,ENC,(0,GY-2.4,GZ),30,.6,(pi/2,0,0)); shock(R3,t,ENC+.05,(0,GY-4,.4),36,.7); PU.blast(t,ENC,(0,9,.2),18,1.,.5); d2('fade',k=ss(t,S_('@tunnel')-.12,S_('@tunnel')))
tu=S_('@tunnel'); TU2=ap('@tunnel',.52)
def tun_(t,e=.92):
    show('tunnel'); mood(t,'tun9'); [setm(m,t=t*(1.+.4*i),e=e) for i,(_,m) in enumerate(MV['tun'])]; y=6+(t-tu)*46; return y
@sh(tu)
def tunnel1(t,u):   # between
    y=tun_(t); q=t-tu; p=tunp(y); ro=.9*sin(q*2.1)+q*1.1; me(t,'fly',p.x,p.y,p.z-2.6,pi,.6,pitch=1.25,roll=ro,wind=1.4); aeron_gold(t,.75,2,.45); s=np.linspace(0,1,34); RG.set([[tuple(tunp(y-1-11*x)+V((sin(i*1.3+x*6+t*6)*(1.1+.8*x),0,cos(i*1.3+x*6+t*6)*(1.1+.8*x)))) for x in s] for i in range(7)],.17*(1-s)[None],t=t); RV.set([[tuple(tunp(y-8+44*x)+V((cos(i*.9+x*7-t*4)*6.2,0,sin(i*.9+x*7-t*4)*6.2))) for x in s] for i in range(8)],.40*(np.sin(pi*s)**.6)[None],t=t); [SAB[j%3].set(t,tuple(tunp(y+18+22*((j/3-t*.9)%1)*3)),7.0,t*(1 if j%2 else -1),1.3,.55*sin(pi*((j/3-t*.9)%1)),face=0) for j in range(3)]; SSY[0].set(t,tuple(tunp(y+30)),5.5,-t,1.3,.45,face=0); S2.set(np.stack([(S2.u[:,0]-.5)*14,y-10+((S2.u[:,1]-t*1.4)%1)*70,(S2.u[:,2]-.5)*14],1),.40*S2.u[:,3],S2.u[:,:3]*6+t*6); f=(MG.u[:,0]-t*1.6)%1; MG.set(np.stack([(MG.u[:,1]-.5)*13,y-8+f*70,(MG.u[:,2]-.5)*13],1),.10*MG.u[:,5]); c=tunp(y-8.6)+V((.8*sin(q*1.7),0,1.1)); shoot(c,p.lerp(tunp(y+16),.35),17,roll=.7*sin(q*1.5),hand=1.5); lights(tuple(p),1.,1,(1,.70,.62),(1,.24,.14),2.); d2('speed',ang=pi/2,k=.5,col=(1,.50,.40)); d2('warp',tuple(tunp(y+30)),kind='swirl',r=16,k=.40); d2('blur',tuple(tunp(y+30)),k=.35); d2('embers',n=24,col=(1,.40,.20),k=1.4); d2('flash',k=1-ss(q,0,.18),col=(1,.30,.16))
@sh(TU2)
def tunnel2(t,u):   # his face, with a world going by behind it
    y=tun_(t); q=t-TU2; p=tunp(y); D=S_('@dark')-TU2; me(t,'fly',p.x,p.y,p.z-2.6,pi,.6,pitch=.62,roll=.25*sin(q*2.6),wind=1.4,wide=.6,angry=.35,open=.3); P(KA,'head',-.46,0,0); aeron_gold(t,.5,2,.0); lit((1,.62,.12),4.); h=head(KA); s=np.linspace(0,1,34); RT.set([[(p.x+cos(i*.8+x*5-t*5)*(5.6-2*x),y-26+34*x,p.z+sin(i*.8+x*5-t*5)*(5.6-2*x)) for x in s] for i in range(9)],.34*(np.sin(pi*s)**.6)[None],t=t); S2.set(np.stack([(S2.u[:,0]-.5)*13,y-40+((S2.u[:,1]-t*1.2)%1)*44,(S2.u[:,2]-.5)*13],1),.30*S2.u[:,3],S2.u[:,:3]*6+t*6); shoot(h+V((1.2*sin(q*.9),6.0,-.9+.3*q)),h+V((0,0,-.25)),27,roll=.25*sin(q*2.),hand=1.6); lights(tuple(h),1.1,1,(1,.72,.62),(1,.24,.14),2.4); d2('lines',tuple(h),k=.45,col=(1,.50,.36)); d2('embers',n=24,col=(1,.40,.20),k=1.4); d2('flash',k=bump(t,S_('@dark')-.26,S_('@dark')-.12,S_('@dark')-.10,S_('@dark')-.02),col=(1,.05,.02)); d2('fade',k=ss(t,S_('@dark')-.10,S_('@dark')-.01))
# ================================================================ 3. the abyssal kingdom
dk9=S_('@dark')
@sh(dk9)
def dark9(t,u):   # nothing. then one spark
    q=t-dk9; show('none'); mood(t,'dark9'); x=lerp(-1.6,1.9,u); p=V((x+.3*sin(q*2.3),0,1.2*sin(q*1.4)-.3)); ME.set([tuple(p)]*ME.n,[.045]+[0.]*(ME.n-1)); MR2.set(np.stack([(MR2.u[:,0]-.5)*16+.6*q,6+MR2.u[:,1]*14,(MR2.u[:,2]-.5)*20+.5*q],1),.05*ss(q,.7,1.4)*MR2.u[:,5]*(MR2.u[:,3]<.3)); shoot((0,-8,0),(0,0,0),35,hand=.4); d2('glow',tuple(p),r=1.0+.2*sin(q*11),k=.8*ss(q,.15,.5),col=(1,.30,.08)); d2('flare',tuple(p),r=.7,k=.6*ss(q,.15,.5),col=(1,.36,.10)); d2('glow',(0,20,-12),r=22,k=.55*ss(u,.35,1.),col=(.9,.05,.03))
f1=S_('@fly1')
@sh(f1)
def fly1(t,u):   # low over a sea that is not water
    e=u; P_=[(-150,-70,-40),(-92,-6,-50),(-26,60,-50),(20,82,-46),(50,118,-26),(62,158,14)]; abyss_(t,'hell9'); c=crv(P_,.98*e); a=crv(P_,min(.999,e*.98+.13)); T_=V((a.x,a.y,a.z)).lerp(V((0,FY,40)),.25+.35*ss(e,.5,1.)); shoot(c,T_,17,roll=.20*sin(e*5.),hand=1.); MR2.set(np.stack([c.x+(MR2.u[:,0]-.5)*50,c.y+8+MR2.u[:,1]*60,np.maximum(SEA9+.5,c.z+(MR2.u[:,2]-.5)*40)],1),.16*MR2.u[:,5]); d2('embers',n=34,col=(1,.34,.10),k=1.4); d2('fade',k=1-ss(t,f1,f1+.7)); d2('speed',ang=pi/2,k=.25,col=(1,.45,.3)); d2('rays',(0,FY+44,190),k=.35,col=(1,.20,.10))
f2=S_('@fly2'); F2B=ap('@fly2',.36); F2C=ap('@fly2',.68)
@sh(f2)
def fly2a(t,u):   # with the things that hunt up here
    P_=[(46,-40,88),(34,24,74),(4,84,66),(-22,132,58)]; abyss_(t,'hell9',drk=False); c=crv(P_,.96*u); a=crv(P_,min(.999,.96*u+.05)); d=(a-c).normalized(); T_=V((0,FY+30,56)); f=(T_-c).normalized(); s=f.cross(V((0,0,1))).normalized(); L=flock9(t,(0,170,70),100,9)
    for i,(k,o,h,z) in enumerate(((1,-9,-6,2.6),(1,12,2,2.0),(1,3,-11,2.2))): p=c+f*(8+30*soft(u)*(1+.3*i)+7*i)+s*(o+3*sin(t*1.3+i*2))+V((0,0,h+2.2*sin(t*1.1+i))); L.append((p.x,p.y,p.z,math.atan2(f.x,-f.y),z,.35*sin(t*1.3+i*2)))
    drakes(t,L[-12:]); shoot(c,c+f*50+V((0,0,-3)),17,roll=.14*sin(u*4),hand=1.); d2('embers',n=26,col=(1,.34,.10),k=1.2); d2('speed',ang=pi/2,k=.2,col=(1,.45,.3))
@sh(F2B)
def fly2b(t,u):   # over the roofs of those who live here
    P_=[(-112,18,-26),(-104,62,-36),(-118,104,-32),(-98,150,-26),(-70,178,-8)]; abyss_(t,'hell9'); c=crv(P_,.98*u); a=crv(P_,min(.999,.98*u+.16)); shoot(c,a.lerp(V((0,FY,46)),.12+.45*ss(u,.45,1.))+V((0,0,2)),18,roll=.16*sin(u*5),hand=1.1); MR2.set(np.stack([c.x+(MR2.u[:,0]-.5)*40,c.y+6+MR2.u[:,1]*50,c.z+(MR2.u[:,2]-.5)*26],1),.12*MR2.u[:,5]); d2('embers',n=30,col=(1,.34,.10),k=1.3)
@sh(F2C)
def fly2c(t,u):   # and up, along a wall that does not end
    P_=[(22,140,9),(18,178,8),(17,203,30),(15,202,76),(4,172,112)]; abyss_(t,'hell9'); c=crv(P_,.98*u); T_=V((-6,FY,24)).lerp(V((0,FY+40,150)),soft(u)); shoot(c,T_,17,roll=-.12*sin(u*4),hand=1.); d2('embers',n=30,col=(1,.34,.10),k=1.3); d2('rays',(0,FY+44,210),k=.5*u,col=(1,.24,.12))
cl=S_('@cliff'); CL2=ap('@cliff',.52); CLP=(0,3.); CLW=(0,-7.5)
LTN+=[(f1+.9,.8),(f1+2.4,1.),(f2+1.3,.9),(F2B+.7,.9),(F2C+1.1,1.1),(CL2+.5,1.)]
def aer_cliff(t,yaw=pi,v='stand',**f): me(t,v,*CLP,0,yaw,1.,**f)
@sh(cl)
def cliff1(t,u):   # one person, and all of it
    e=soft(u); q=t-cl; abyss_(t); go(KA,t,cl-.5,cl+1.7,CLW,CLP); face(KA,t); o=1-ez(.2,1.1,q); PRT.set(t,(0,-9.5,5.2),5.2*max(.01,o),t*1.4,1.3,o,face=pi); shoot(V((1.4,-15.8,2.3)).lerp(V((4.8,-12.6,7.6)),e),V((.2,12,6.4)).lerp(V((0,70,17)),e),18.5,hand=.6); lights((0,0,5),1.0,1,**CS); aeron_gold(t,.35*(1-ss(q,.6,1.8)),1,.3); lit(); MR2.rise(t,(0,6,-8),20,18,.10,.12,1); d2('embers',n=26,col=(1,.34,.10),k=1.1)
@sh(CL2)
def cliff2(t,u): abyss_(t); aer_cliff(t,pi,LOOKU,wide=.8,open=.25,wind=.5); P(KA,'head',-.10,0,.5-1.0*soft(u)); shoot((1.9-.5*u,9.4,1.5),(-.1,3,4.75),29,hand=.6); lights(head(KA),.85,1,**CS); d2('embers',n=22,col=(1,.34,.10),k=1.)
GP=[(-8.2,2.2),(-8.8,-2.6),(-6.6,5.8),(-12.4,1.0),(-7.4,-6.0),(-12.2,-3.6)]
def gang(t,k=0.,vs=None,st=0.,**kw):   # six of them. k: how far they have backed away; st: how far they still have to come
    L=[]
    for i,(x,y) in enumerate(GP): d=V((x,y-3.,0)).normalized(); p=V((x,y,0))+d*(3.4*k+2.6*st); L.append((i,(vs or {}).get(i,'guard' if i%2 else ARMED),p.x,p.y,yw((p.x,p.y),CLP),dict(kw.get('f%d'%i,{}),**{a:b for a,b in kw.items() if a[0]!='f'})))
    crowd(t,L)
def turnA(t,t0): return lerp(-pi,yw(CLP,(-8.2,1.6)),ss(t,t0,t0+.6))
D1=S_('d1')
@sh(D1-.42)
def d1(t,u): abyss_(t); q=t-D1; aer_cliff(t,turnA(t,D1-.4),'guard',wide=.6); gang(t,0,{0:track(q,[(-.4,'guard'),(.15,ARMED,'x'),(3,ARMED)])},ss(q,.3,-.5)*0,f0=dict(say='d1',angry=1.,amp=1.2)); cu(SD[0],u,.34,.20,4.4,36,-.75,4.2,hand=.9); lights(head(SD[0]),1.1,1,**CS); d2('embers',n=20,col=(1,.34,.10),k=1.); eyes(SD[0],(1,.18,.06),.45)
@sh(S_('d2')-.10)
def d2_(t,u):
    abyss_(t); q=t-S_('d2'); aer_cliff(t,turnA(t,D1-.4),'guard',wide=.5); gang(t,0,{1:'stand'},f1=dict(say='d2',angry=.5,sad=.3*ss(u,.5,.8),wide=.5*ss(u,.55,.8),smile=.2*(1-ss(u,.3,.5)),amp=1.1)); P(SD[1],'head',0,.05*sin(q*3),.35*sin(q*1.5)*(1-ss(u,.5,.7)))
    if u<.56: put(SD[0],0,-900,0); cu(SD[1],u*1.8,-.36,-.20,4.6,38,-.5,4.3,hand=.8); lights(head(SD[1]),1.1,-1,**CS)
    else: v=(u-.56)/.44; shoot((-14.0+.7*v,-1.6,3.2),(-1.5,2.4,4.1),25,hand=.8); lights(head(KA),1.1,1,**CS); [setattr(c,'hide_render',True) for c in SD[3].children]
    d2('embers',n=20,col=(1,.34,.10),k=1.)
sn=S_('@sense')
def aura9(t,k): aeron_gold(t,.55*k,int(2*k+.5),.42); wrist(t,1.1*k); shock(R2,t,sn+.35,(*CLP,.25),17,1.2); shock(R3,t,sn+.9,(*CLP,.25),19,1.4)
@sh(sn-.04)
def sense(t,u):   # it leaks out of him. he does not know
    k=ss(u,.05,.6); abyss_(t); aer_cliff(t,turnA(t,D1-.4),WARY,wide=.4,lit=.8*k); gang(t); aura9(t,k); goldeyes(.8); cu(KA,u,.30,.14,5.2,33,-1.1,3.9,hand=.8); lights(head(KA),1.,1,(1,.80,.62),(1,.52,.20),2.); S2.hang(t,(*CLP,0),6,6,.14,k,60,2); d2('embers',n=20,col=(1,.60,.24),k=1.1); d2('warp',(*CLP,3.),kind='heat',r=8,k=.7*k)
D3=S_('d3')
@sh(D3-.10)
def d3(t,u):
    q=t-D3; k=ss(u,.35,.7); abyss_(t); aer_cliff(t,turnA(t,D1-.4),WARY,wide=.4,lit=.8); aura9(t,.9); goldeyes(.7); gang(t,0,{2:track(q,[(0,ARMED),(.7,'stand'),(1.2,BACKOFF)])},f2=dict(say='d3',angry=.4*(1-k),wide=1.*k,sad=.8*k,amp=1.1)); put(SD[0],0,-900,0); cu(SD[2],u,-.24,-.08,4.2,44,-.35,4.4,hand=.9,d1=3.2); lights(head(SD[2]),1.1,-1,(1,.72,.52),(1,.18,.08),2.); eyes(SD[2],(.72,.36,1),.5*k); d2('embers',n=20,col=(1,.60,.24),k=1.)
rt=S_('@retreat')
@sh(rt-.02)
def retreat(t,u): abyss_(t); k=ss(u,.05,.9); aer_cliff(t,turnA(t,D1-.4),WARY,wide=.3,lit=.6); aura9(t,.9); goldeyes(.6); gang(t,k,{i:BACKOFF for i in range(6)},wide=.9,sad=.6,open=.25); shoot(V((3.7,6.3,5.2)).lerp(V((4.5,7.0,5.4)),soft(u)),(-8.8,1.6,3.3),24,hand=1.1); lights((-4,2,4.5),1.3,1,(1,.76,.56),(1,.24,.10),2.); shock(R2,t,rt+.05,(*CLP,.25),20,1.); [PU.set([(p.x+.5*sin(i*2.4+j),p.y+.5*cos(i*1.9+j),.2+.4*((i*.3+t)%1)) for j,p in enumerate([SD[a].location for a in range(6)]) for i in range(5)],.45,[.4+.5*((i*.23+t*.9)%1) for i in range(30)])]; d2('embers',n=24,col=(1,.60,.24),k=1.1)
@sh(S_('k4')-.10)
def k4(t,u): abyss_(t); aer_cliff(t,turnA(t,D1-.4),WARY); say(KA,t,'k4',wide=.7,sad=.5,amp=1.05); aura9(t,.5*(1-u)); cu(KA,u,.26,.12,4.2,44,-.10,4.5,hand=.6); lights(head(KA),.95,1,(1,.78,.62),(1,.24,.10),2.); d2('embers',n=18,col=(1,.40,.14),k=1.)
ho=S_('@horn'); HO1=ho+.18; HO2=ap('@horn',.55); KEEP=(0,FY+20,92)
def hornwave(t,c=KEEP,n=4): [d2('warp',c,kind='ring',r=260*((q:=(t-HO1-.55*i)/1.7)**.8),k=1.3*(1-q)) for i in range(n) if 0<t-HO1-.55*i<1.7]
@sh(ho-.02)
def horn1(t,u):   # a sound that was made before there were ears
    e=soft(u); q=t-HO1; abyss_(t,'hell9','dread9',ss(q,.1,1.2),bolt=1.3,win=1.+1.2*ss(q,.0,.6)); aer_cliff(t,pi,LOOKU); gang(t,1.); shoot(V((-2.4,-13.5,7.8)).lerp(V((-1.2,-9.0,8.2)),e),V((0,120,26)).lerp(V((0,FY,44)),e),lerp(18,23,e),hand=.8+2.6*ss(q,0,.2)*(1-ss(q,.8,1.6))); lights((0,2,5),.9,1,**CS); hornwave(t); [shock(RR[i],t,HO1+.5*i,(0,FY+6,60),230,2.0,(pi/2,0,0),.8) for i in range(3)]; PU.blast(t,HO1+.9,(0,9,0),20,1.6,.3); d2('rays',KEEP,k=.8*ss(q,0,.4),col=(1,.20,.10)); d2('flare',(0,FY-11,43),r=30*bump(q,0,.15,.8,1.6),k=.8,col=(1,.20,.08)); d2('embers',n=30,col=(1,.34,.10),k=1.4)
@sh(HO2)
def horn2(t,u):   # every head turns
    q=t-HO2; abyss_(t,'dread9',bolt=1.2); k=[ss(q,.12+.09*i,.42+.09*i) for i in range(6)]; aer_cliff(t,lerp(yw(CLP,(-8.2,1.6)),0,0)+lerp(0,-(pi+yw(CLP,(-8.2,1.6)))*1.,ss(q,.2,.7)),WARY,wide=.6)
    L=[]
    for i,(x,y) in enumerate(GP): d=V((x,y-3.,0)).normalized(); p=V((x,y,0))+d*3.0; a=yw((p.x,p.y),CLP); b=pi*(1 if a>0 else -1); L.append((i,'stand',p.x,p.y,lerp(a,b,k[i]),dict(wide=.7,sad=.5)))
    crowd(t,L); shoot(V((-7.2,14.8,2.6)).lerp(V((-8.6,13.4,2.9)),soft(u)),(-11.0,.5,4.0),18.5,hand=1.2); lights((-6,2,4.5),1.4,1,**CS); hornwave(t); d2('embers',n=30,col=(1,.34,.10),k=1.4); [PU.set([(-16+32*((i*.37+q*.9)%1),6-14*((i*.61)%1),.4+3*((i*.29)%1)) for i in range(26)],.55,[.55+.35*((i*.7)%1) for i in range(26)])]
fe=S_('@felt'); FE2=ap('@felt',.42)
@sh(fe)
def felt1(t,u):   # he looks at the fortress. the fortress looks back
    e=soft(u); q=t-fe; k=ss(u,.35,.8); abyss_(t,'dread9',win=.35+2.6*k); aer_cliff(t,pi,WARY,wide=.5,wind=.6); shoot(V((-2.4,-3.6,3.9)).lerp(V((-1.7,-2.0,4.3)),e),V((.6,60,13)).lerp(V((.4,FY,48)),.4+.2*e),lerp(24,27,e),hand=.6); lights((0,3,5),.8,1,**CS); [d2('flare',(s*8.6,FY-11,43.4),r=26*k,k=.95*k,col=(1,.16,.06)) for s in(-1,1)]; d2('glow',(0,FY,50),r=70,k=.35*k,col=(1,.10,.05)); d2('embers',n=24,col=(1,.34,.10),k=1.1)
LTN+=[(ho+1.1,1.2),(fe+1.3,1.),(FE2+.9,1.1)]
@sh(FE2)
def felt2(t,u):   # through the eye of it, inside
    P_=[(0,22,16),(10,92,40),(-5,170,56),(0,FY-32,57.5),(0,FY-3.5,57.0)]; e=u**1.45; abyss_(t,'dread9',win=1.8); c=crv(P_,e*.999); a=crv(P_,min(.9999,e+.12)); shoot(c,a.lerp(V((0,FY+4,57)),.35+.65*ss(u,.55,.85)),lerp(18,21,u),roll=.28*sin(u*5.)*(1-u),hand=1.); d2('speed',ang=pi/2,k=.9*u,col=(1,.40,.24)); d2('blur',(0,FY,57),k=.35*u); d2('embers',n=36,col=(1,.34,.10),k=1.6); d2('fade',k=ss(u,.93,1.))
# ================================================================ 4. the king awakens
VS=V((0,TY-1.4,TZ-1.45)); CPP=(-2.9,TY-26.5); MSP=(2.6,TY-25.0)
def king(t,v=SITK0,**k): vk(t,v,*VS,**k)
def court(t,a='king9',b=None,k=0,sm=1.,**q_): hall_9(t,a,b,k,**q_); smoke9(t,(0,30,0),19,1.2*sm,2.6); MR2.rise(t,(0,34,0),17,24,.06,.07,1.2); planted((9.2,TY-1.2,TZ-2.2),0.,1.45)
def servants(t,hc=0.,hm=0.,cap={},mes={}):
    pose(CP,alive(KNE,t,CP,.6)); P(CP,'head',.30-.45*hc,0,0); put(CP,*CPP,yaw=pi,sc=CP['sc']); (say(CP,t,'c1',lit=1,**cap) if cap else face(CP,t,lit=1,angry=.3)); v=np.array(BOWM); v[0]*=1-.6*hm; v[3]-=.35*hm; pose(MS,alive(v,t,MS,1.8)); put(MS,*MSP,yaw=pi,sc=MS['sc']); (say(MS,t,'m1',lit=1,**mes) if mes else face(MS,t,lit=1,sad=.8,wide=.5))
th9=S_('@throne'); TH1=S_('c1')
@sh(th9)
def throne1(t,u):   # behind two who would rather be anywhere else
    e=soft(u); q=t-th9; court(t,near=0.); king(t,glow=.45,crown=1.,am=.4,blink=0,lit=1); D=TH1-th9; [ (go(r,t,th9-1.5,TH1+.5,(x,y-22),(x,y)),face(r,t,lit=1,**f)) for r,(x,y),f in((CP,CPP,dict(angry=.3)),(MS,MSP,dict(sad=.8,wide=.5)))]; y=CP.location.y; shoot((.2-.5*e,y-17.-1.*e,6.6+1.*e),(0,TY-4,TZ+1.5),24,hand=.5); lights((0,y,4.5),.9,1,(1,.55,.45),(1,.20,.08)); rim((0,TY+9,TZ+26),(0,TY,TZ+7),9000,(1,.18,.08)); d2('embers',n=26,col=(1,.34,.10),k=1.); d2('fade',k=1-ss(q,0,.3)); d2('vignette',k=.65); d2('warp',(0,TY,TZ+8),kind='heat',r=15,k=.5)
@sh(TH1-.12)
def c1(t,u): court(t,near=30.); king(t,glow=.4); servants(t,hc=1.*ss(u,.02,.2),cap=dict(angry=.45,amp=1.15)); cu(CP,u,.42,.24,5.0,38,.10,3.55,hand=.5); lights(head(CP),1.,1,(1,.62,.50),(1,.20,.08),2.2); d2('embers',n=20,col=(1,.34,.10),k=1.)
@sh(S_('v1')-.40)
def v1(t,u):   # nothing moves but the voice
    court(t,near=50.); king(t,B(t=(.10,0,0),h=(.26,0,.05),l=(.62,.40,0),r=(.62,.40,0),el=.72,er=.72,a=(1.50,.22),b=(1.50,.22),ka=1.45,kb=1.45),glow=.5,am=.5); say(VK,t,'v1',lit=1,angry=.2,smile=.25,amp=.9,blink=0); p=head(VK); shoot(p+V((-2.4+.8*u,-11.0,-1.6)),p+V((0,0,-.4)),31,hand=.4); lights(p,.28,1,(1,.45,.35),(1,.18,.07),2.6); eyes(VK,(1,.10,.03),.35); d2('embers',n=22,col=(1,.34,.10),k=1.); d2('vignette',k=.8); d2('warp',tuple(p),kind='heat',r=13,k=.5)
@sh(S_('m1')-.14)
def m1(t,u): court(t,near=30.); king(t,glow=.5); servants(t,hc=0,hm=ss(u,.0,.2)*(1-ss(u,.82,.97)),mes=dict(wide=.9,sad=.9,amp=1.2)); MS.location.x+=.02*sin(t*41); cu(MS,u,-.34,-.20,5.2,40,.15,4.1,hand=.7); lights(head(MS),1.,-1,(1,.66,.56),(1,.20,.08),2.2); d2('embers',n=20,col=(1,.34,.10),k=1.)
pu=S_('@pulse'); PUL=pu+.22
@sh(pu)
def pulse(t,u):   # one heartbeat
    q=t-PUL; r_=62*ei(PUL,PUL+1.5,t,.8); court(t,lit=1.*ss(q,-.02,.1),lr=max(0,r_),near=30.,fire=1+.8*bump(q,.2,.4,.7,1.3),shk=.8*bump(q,0,.1,.4,1.)); king(t,SITK0,glow=.5+2.2*bump(q,-.05,.06,.3,1.),am=.4); servants(t); shoot((-6.4+.5*u,TY-41,1.15),(.4,TY-14,7.6),20,hand=.6+2.2*bump(q,0,.05,.3,.9)); lights((0,TY-26,3.5),1.,1,(1,.55,.45),(1,.20,.08)); [shock(RR[i],t,PUL+.10*i,(0,TY-10+0*i,.3),64,1.5,al=.9) for i in range(2)]; d2('warp',(0,TY-2,TZ+6),kind='ring',r=70*ss(q,0,1.2),k=1.4*(1-ss(q,.0,1.2))*(q>0)); d2('glow',(0,TY-2,TZ+6),r=22*bump(q,-.05,.08,.4,1.1),k=.8,col=(1,.12,.05)); d2('embers',n=30,col=(1,.34,.10),k=1.3)
de=S_('@deep'); DE2=ap('@deep',.40); DE3=ap('@deep',.70)
@sh(de-.02)
def deep1(t,u):   # the head comes up slowly, as if it weighed a thousand years
    e=soft(u); k=ss(u,.25,.85); court(t,near=50.,lit=.5,lr=70); king(t,np.array(SITK0)*(1-k)+np.array(SITK1)*k,glow=.5+.9*k,am=.5,lit=1,angry=.4,blink=0); p=V((0,VS.y-.8,VS.z+9.0)); shoot(V((3.6,-24,-3.8)).lerp(V((1.2,-17.5,-2.8)),e)+p,p+V((0,0,.6)),23,hand=.4); lights(p,.40+.25*k,1,(1,.45,.35),(1,.18,.07),2.6); eyes(VK,(1,.10,.03),.35+.55*k); tendrils(t,(0,TY-2,TZ-2),9.,13*k,.8*k,10,.6,.26); d2('embers',n=24,col=(1,.34,.10),k=1.1); d2('vignette',k=.7); d2('warp',tuple(p),kind='heat',r=16,k=.6)
GRP=DE2+.45*(DE3-DE2)
@sh(DE2)
def deep2(t,u):   # stone does not usually make that sound
    q=t-GRP; court(t,near=50.,lit=.6,lr=70,shk=.4*bump(q,0,.1,.5,1.)); v=np.array(SITK1); v[13]+=.05*sin(t*40)*(q>0); v[9]-=.05*ss(q,0,.1); king(t,v,glow=1.4+.8*ss(q,0,.2),am=.2); p=fist(VK); shoot(p+V((-4.4+.5*u,-6.4,1.9)),p+V((.2,-.2,-.5)),29,hand=.6+2.*(0<q<.3)); lights(tuple(p),.55,1,(1,.55,.45),(1,.20,.08),2.); hit(t,GRP,tuple(p+V((0,-.3,-.7))),RD,3.0,.8,RC); S1.burst(t,GRP,tuple(p+V((0,-.4,-.8))),6,13,.20,60,floor=TZ-6); arcs(t,p-V((0,0,1.6)),1.3,2.6,(1,.20,.08),int(6*ss(q,-.1,.2)),.06); PK.blast(t,GRP,tuple(p-V((0,0,1.))),4,1.,.6,14); d2('crackring',tuple(p+V((0,-1.1,-1.))),r=2.6,k=1.*ss(q,0,.12),col=(1,.18,.05)) if q>0 else 0; d2('embers',n=24,col=(1,.34,.10),k=1.2)
@sh(DE3)
def deep3(t,u):   # what sleeps in the armour wakes, from the heart outwards
    k=ss(u,.05,.7); court(t,near=50.,lit=.7,lr=70); king(t,SITK1,glow=.7+2.4*k*(.8+.2*sin(t*13)),am=.6,angry=.7,lit=1); p=at(VK,'torso',(0,-.6,3.2)); shoot(p+V((-1.6+3.2*soft(u),-10.5+1.6*u,-1.7+.7*u)),p+V((0,0,1.6*soft(u))),27,hand=.6); lights(tuple(p),.6,1,(1,.50,.40),(1,.18,.07),2.4); tendrils(t,(0,TY-2,TZ-2),8.,14,1.,12,1.,.28); AV.set(t,tuple(VK.location+V((0,0,3.))),1.75,.8*k,.40*k); rarcs(t,tuple(VK.location+V((0,0,4.))),3.4,7,int(5*k),.09); d2('glow',tuple(p),r=9,k=.5*k,col=(1,.12,.04)); d2('embers',n=32,col=(1,.34,.10),k=1.4); d2('warp',tuple(p),kind='heat',r=14,k=.8*k)
fl=S_('@flare'); FLA=fl+.10
@sh(fl)
def flare1(t,u):   # every fire in the room stands up
    q=t-FLA; k=ss(q,0,.18); court(t,'king9','rage9',k,lit=.8+.6*k,lr=80,near=12.,fire=1+3.2*bump(q,.0,.16,.9,2.),shk=1.4*k,win=1+1.6*k); king(t,SITK1,glow=2.4,am=.6); servants(t); shoot(V((-3.0,-2,2.0)).lerp(V((-1.6,3.5,3.0)),soft(u)),(0,TY-6,13.),19,hand=1.+2.4*k*(1-u)); lights((0,TY-26,3.5),.9,1,(1,.55,.45),(1,.20,.08)); [shock(RR[i],t,FLA+.14*i,(0,TY-12,.4),70,1.4) for i in range(3)]; PK.set([(x_+.8*sin(i),y_+.8*cos(i),12+9*((i*.37+q*.8)%1)) for i in range(5) for x_,y_,_ in MV['h9fire'][2:8]],1.4,[.35+.6*((i*.37+q*.8)%1) for i in range(5) for _ in range(6)]); MR.rise(t,(0,20,0),20,34,.13,.6,1.3*k); d2('rays',(0,TY,TZ+12),k=.9*k,col=(1,.24,.10)); d2('embers',n=44,col=(1,.40,.12),k=1.7); d2('blur',(0,TY,TZ+8),k=.4*bump(q,0,.05,.2,.5))
@sh(S_('v2')-.12)
def v2(t,u): court(t,'king9','rage9',.5,near=50.,lit=1.,lr=80,fire=1.4); king(t,SITK1,glow=2.,am=.6); say(VK,t,'v2',lit=1,wide=.8,angry=.1,sad=.2,amp=1.,blink=0); p=head(VK); shoot(p+V((1.3-.8*u,-9.0+1.2*u,-1.0)),p+V((0,0,-.25)),34,hand=.5); lights(p,.55,1,(1,.55,.42),(1,.18,.07),2.6); eyes(VK,(1,.12,.03),.55+.3*u); d2('embers',n=26,col=(1,.34,.10),k=1.2); d2('warp',tuple(p),kind='heat',r=13,k=.7)
vi=S_('@vision'); VI1=ap('@vision',.26); VI2=ap('@vision',.90)
@sh(vi)
def vision1(t,u):   # into the eye
    court(t,'rage9',near=50.); king(t,SITK1,glow=2.,am=.2,lit=1,wide=.7,blink=0); p=at(VK,'head',(.27,-.72,4.73)); e=u*u; shoot(p+V((.15,-3.2+2.2*e,0)),p,lerp(40,46,e),roll=.5*e,hand=.3); lights(p,.35,1,(1,.55,.42),(1,.18,.07),1.5); d2('flare',tuple(p),r=1.1+2.6*e,k=.5+.5*e,col=(1,.40,.10)); d2('flash',k=ss(u,.78,1.),col=(1,.80,.40))
@sh(VI1)
def vision2(t,u):   # someone made of the first light there ever was
    q=t-VI1; show('none'); mood(t,'dark9'); k=ss(u,.0,.35); r=KA; pose(r,alive(B(t=(-.10,0,0),h=(.12,0,0),l=(.15,.42,0),r=(.15,.42,0),el=.2,er=.2,a=(.04,.08),b=(-.06,.08)),t,r,.6)); put(r,0,0,.6*sin(q*1.2),yaw=pi,sc=1.); [w.set(r,t,.55+.50*k,.10*sin(q*1.8-i*.5)+.12,.05,2.2*k,3.2) for i,w in enumerate(WSE)]; e=soft(u); OG.set(t,(0,7,5.2),2.5+.7*k,.85); OW.set(t,(0,7.4,5.2),1.9+.5*k,.95); SSY[0].set(t,(0,8.,5.2),11*k,t*.12,1.3*k,.75,face=0); SSY[1].set(t,(0,8.6,5.2),17*k,-t*.08,1.3*k,.40,face=0); BG.set(t,(0,9,-20),(1.2,1.2,70),.5*k); MG.rise(t,(0,2,-8),13,26,.08,.14,1.4); f=(MW.u[:,0]-t*.10)%1; MW.set(np.stack([(MW.u[:,1]-.5)*24,-4+MW.u[:,2]*12,-9+f*30],1),.06*MW.u[:,5]); shoot((1.2-1.*u,-25+3.*e,1.6),(0,0,5.4),26,hand=.4); rim((0,12,12),(0,0,4),5200*k,(1,.70,.28)); d2('rays',(0,7,5.2),k=1.*k,col=(1,.74,.34)); d2('glow',(0,7,5.2),r=11,k=.45*k,col=(1,.70,.30)); d2('vignette',k=.8); d2('flash',k=1-ss(q,0,.22),col=(1,.80,.40)); d2('embers',n=26,col=(1,.76,.36),k=1.1); u>.9 and d2('flash',k=ss(u,.93,1.),col=(1,.20,.08))
st=S_('@stand'); ST1=st+.35
def rising9(t,**f):   # out of a chair he has not left in an age
    q=t-ST1; e=ss(q,0,1.9); v=track(q,[(0,SITK1),(.55,B(t=(.45,0,0),h=(-.15,0,0),l=(.45,.45,0),r=(.45,.45,0),el=.8,er=.8,a=(1.25,.2),b=(1.25,.2),ka=1.45,kb=1.45)),(1.7,KSTAND),(9,KSTAND)]); p=V(VS).lerp(V((0,TY-5.4,9.35)),ss(q,.35,1.8)); p.z+=0*e; vk(t,v,p.x,p.y,p.z,am=.7,glow=2.2+.5*sin(t*9),wind=.8*e,crown=1.+.5*e,**f); return e
@sh(st-.02)
def stand1(t,u):   # and goes on standing up
    q=t-ST1; e_=ss(q,0,1.9); court(t,'king9','rage9',.4+.6*e_,lit=1.2,lr=80,near=50.,fire=1.2+.8*e_,shk=.7*e_,win=1+2.*e_,sm=1.4); e=rising9(t,angry=.6,wide=.4,blink=0); shoot(V((-3.2,TY-20.5,6.2)).lerp(V((-1.2,TY-22.5,4.4)),soft(u)),V((0,TY-3,TZ+4.5)).lerp(V((0,TY-4,TZ+8.8)),e),lerp(22,19,e),hand=.6+1.*e); p=VK.location; lights((p.x,p.y,p.z+9),.35,1,(1,.45,.35),(1,.18,.07),2.); rim((0,TY+11,TZ+24),(p.x,p.y,p.z+8),16000,(1,.20,.08)); abyssal(t,.9*e_,4); tendrils(t,(0,TY-4,TZ-3),12,20*e_,1.*e_,14,1.3,.34); PK.set([(p.x+7*cos(i*2.4+t*.7),p.y+2+6*sin(i*2.4+t*.7),p.z+.4+13*((i*.37+t*.22)%1)) for i in range(28)],[1.4+1.6*((i*.31)%1)*e_ for i in range(28)],[.42+.5*((i*.37+t*.22)%1) for i in range(28)]); MR.rise(t,tuple(p),11,22,.12,.5,1.3*e_); d2('rays',(0,TY+10,TZ+14),k=.9*e_,col=(1,.22,.09)); d2('embers',n=40,col=(1,.36,.11),k=1.6)
V3=S_('v3'); RO=V3+.12
@sh(V3-.10)
def v3(t,u):   # the calm breaks
    q=t-RO; k=ss(q,-.05,.12); court(t,'flash' if 0 and q<.08 else 'rage9',lit=1.5,lr=80,near=50.,fire=1.6+2.*k,shk=2.*k,win=3.); rising9(t,**{}); pose(VK,track(q,[(-.2,KSTAND),(.05,KROAR,'x'),(2,KROAR)])); say(VK,t,'v3',lit=1,angry=1.,wide=.9,amp=1.5,blink=0); p=head(VK); shoot(p+V((1.6-1.*u,-10.5+1.*u,-3.4)),p+V((0,0,.1)),27,roll=.10,hand=3.4*k); lights(p,.8,1,(1,.52,.40),(1,.18,.07),2.8); eyes(VK,(1,.14,.03),1.15); hit(t,RO,tuple(p+V((0,-2,-.6))),RD,7,1.1,RC); d2('warp',tuple(p),kind='ring',r=46*ss(q,0,.7),k=1.6*(1-ss(q,0,.7))*(q>0)); d2('lines',tuple(p),k=.9*k,col=(1,.30,.14)); rarcs(t,tuple(VK.location+V((0,0,3))),4.4,11,int(7*k),.13); d2('screencrack',k=ss(q,.10,.5),col=(1,.34,.16)); d2('embers',n=44,col=(1,.36,.11),k=1.8); MR.rise(t,tuple(VK.location),11,22,.12,.9,1.4)
HT['roar']=(RO,'crimson',10)
qu=S_('@quake'); QU2=ap('@quake',.42)
@sh(qu)
def quake1(t,u):   # the room
    q=t-qu; court(t,'rage9',lit=2.,lr=8+90*ei(qu,qu+.8,t,.7),near=12.,fire=3.4,shk=2.6,win=3.2); rising9(t); pose(VK,alive(KROAR,t,VK,1.5)); face(VK,t,lit=1,angry=1.,open=1.,blink=0); v=np.array(PO['blockup']); pose(CP,v); put(CP,CPP[0]-1.,CPP[1]-3-5*ez(0,.6,q),0,yaw=pi,sc=CP['sc']); face(CP,t,lit=1,wide=1); pose(MS,PO['blockup']); put(MS,MSP[0]+1.,MSP[1]-3-8*ez(0,.6,q),yaw=pi,sc=MS['sc']); face(MS,t,lit=1,wide=1,open=.8); abyssal(t,1.1,5); shoot((5.4,TY-46-4*u,2.2),(-.4,TY-6,12.6),18.5,hand=3.4); lights((0,TY-30,4),.8,1,(1,.55,.45),(1,.20,.08)); [shock(RR[i],t,qu+.02+.16*i,(0,TY-12,.4),86,1.1) for i in range(3)]; DV.set(t,(0,TY-6,8),1+58*ei(qu,qu+.8,t,.7),.55*(1-ss(q,.4,1.))); S1.burst(t,qu+.05,(0,TY-20,30),15,16,.7,90); S2.set(np.stack([(S2.u[:,0]-.5)*30,TY-50+S2.u[:,1]*46,46-46*((S2.u[:,2]+q*.9)%1)],1),.5*S2.u[:,3],S2.u[:,:3]*6+t*4); PU.set([((i%2*2-1)*15,TY-50+i*2.2,40-34*((i*.37+q)%1)) for i in range(26)],1.6,[.35+.5*((i*.37+q)%1) for i in range(26)]); floorbolts(t,(0,TY-22),26,10,1.,(1,.20,.08)); d2('rays',(0,TY,TZ+10),k=1.1,col=(1,.24,.10)); d2('embers',n=48,col=(1,.40,.12),k=1.8); d2('blur',(0,TY,TZ+6),k=.5*(1-ss(q,0,.5)))
@sh(QU2)
def quake2(t,u):   # and everyone outside it, for a hundred leagues
    q=t-QU2; k=ez(.02,.35,q); abyss_(t,'dread9','rage9',k,bolt=2.,win=1.5+2*k); y=FY+44; BR9(t,(0,y,120),k); shoot(V((-52,60,30)).lerp(V((-46,52,34)),soft(u)),(6,FY+10,104),17,hand=1.+3.*bump(q,0,.1,.4,1.)); [shock(RR[i],t,QU2+.05+.22*i,(0,y,150+30*i),210+40*i,1.4,al=1.) for i in range(3)]; d2('glow',(0,y,150),r=120,k=.9*k,col=(1,.12,.05)); d2('rays',(0,y,190),k=1.2*k,col=(1,.24,.10)); d2('warp',(0,y,150),kind='ring',r=260*ss(q,.02,1.2),k=1.6*(1-ss(q,.02,1.2))); [d2('bolt',(0,y,300),(cos(a)*170,y-60,200+60*sin(a*2)),w=2.4,col=(1,.20,.10),seed=int(t*16)*7+i,j=.2) for i,a in enumerate([(int(t*8)*1.7+j*1.3)%6.28 for j in range(5)])]; d2('embers',n=40,col=(1,.36,.11),k=1.6)
def BR9(t,p,k): B9.set(t,(p[0],p[1],p[2]),(9*k+.01,9*k+.01,420),.95*(k>.01)); B9c.set(t,(p[0],p[1],p[2]),(4*k+.01,4*k+.01,420),.95*(k>.01))
B9=Solid('BeamAbyss','tube',(1,.045,.010),(1,.40,.12),2.4); B9c=Solid('BeamAbyssCore','tube',(1,.30,.08),(1,.92,.80),3.0)
# ================================================================ 5. the first angel
AP=(0.,FY-56.); wa=S_('@walk'); bo=S_('@bow'); K5=S_('k5'); shd=S_('@shadow'); ti=S_('@tilt'); BAL=V((0,FY-22.6,49.05))
def square(t,a='dread9',b=None,k=0,**q_): abyss_(t,a,b,k,**{**dict(walk=True),**q_}); firepots(t,MV['braz9'],10,3.6,.95,1.)
def road(t): return go(KA,t,wa-2.2,bo+1.5,(0,AP[1]-15.),AP)
@sh(wa)
def walk1(t,u):
    e=soft(u); square(t); road(t); face(KA,t,wide=.3); y=KA.location.y; shoot((3.4-1.2*e,y-9.2,1.7),(-.2,y+14,13.5-2*e),18.5,hand=.8); lights((0,y,4.6),.9,1,**CS); crowd(t,[(i,'guard',s*(6.6+1.2*(i%2)),AP[1]+dy,yw((s*6.6,AP[1]+dy),(0,y)),dict(wide=.5)) for i,(s,dy) in enumerate(BWP)]); smoke9(t,(0,AP[1],0),16,.7,1.6); d2('embers',n=26,col=(1,.34,.10),k=1.1); d2('fade',k=1-ss(t,wa,wa+.22))
BWP=[(-1,1.5),(1,3.0),(-1,7.0),(1,9.5),(1,-3.0),(-1,-4.0)]; BWT=[bo+.30+.26*i for i in range(6)]
def bowed(t,k=1.):
    y=KA.location.y; crowd(t,[(i,track(t,[(BWT[i],'stand'),(BWT[i]+.38,KNE,'o'),(BWT[i]+.7,'kneel'),(99999,'kneel')]),s*(6.6+1.2*(i%2)),AP[1]+dy,yw((s*6.6,AP[1]+dy),(0,AP[1])),dict(sad=.5,wide=.4*(1-ss(t,BWT[i],BWT[i]+.5)),blink=ss(t,BWT[i]+.4,BWT[i]+.7),angry=0.)) for i,(s,dy) in enumerate(BWP)]); MV['walk9'][2].location.z-=1.5*ss(t,bo+.8,bo+2.2)
@sh(bo)
def bow1(t,u):   # one after another, without a word
    e=soft(u); square(t); road(t); face(KA,t,wide=.6); bowed(t); shoot(V((-10.5,AP[1]-9.6,2.3)).lerp(V((-7.6,AP[1]-11.0,3.0)),e),(1.0,AP[1]+4.0,3.4),20,hand=.7); lights((0,AP[1],4.6),1.2,1,**CS); [(PU if i%2 else P2).set([(p[0]*7+1.2*sin(j*2.4),AP[1]+p[1]+1.2*cos(j*2.4),.2+.3*(j%3)) for j in range(9)],.5,[min(1,.3+(t-BWT[i]-.3)*.9)]*9) for i,p in enumerate(BWP) if 0<t-BWT[i]-.3<.75]; smoke9(t,(0,AP[1],0),16,.7,1.6); d2('embers',n=26,col=(1,.34,.10),k=1.1); [d2('ripple',(p[0]*7,AP[1]+p[1],.1),r=5*(q:=(t-BWT[i]-.3)/.6),k=.5*(1-q)) for i,p in enumerate(BWP) if 0<t-BWT[i]-.3<.6]
@sh(K5-.14)
def k5(t,u): q=t-K5; square(t); a=pi+.55*sin(q*1.7+.4); me(t,WARY,*AP,0,a,1.4); bowed(t); say(KA,t,'k5',wide=.8,sad=.35,amp=1.1); p=V((*AP,4.4)); shoot(p+V((1.5-.8*u,5.4,-.4)),p+V((0,0,.05)),29,hand=.8); lights(head(KA),1.,1,**CS); d2('embers',n=22,col=(1,.34,.10),k=1.)
def _shadow():   # the outline of a king, laid along the ground
    R_=[(0,0),(3.6,0),(3.1,2.6),(2.1,5.0),(3.0,5.4),(3.5,6.3),(2.6,6.9),(1.0,6.7),(.75,7.2),(.85,7.9),(1.7,8.1),(2.6,8.9),(2.9,10.2),(2.3,11.8),(2.1,10.3),(1.5,9.2),(.7,8.8),(.62,9.4),(.55,10.4),(.35,9.5),(.18,10.7),(0,9.5)]; p=R_+[(-x,y) for x,y in R_[::-1] if x>0]; M=C.Mesh(); m=energy('kingshadow',lambda:(_val('al',.8),_rgb('col',(.004,.0,.002)),_val('e',.05))); M.add([(x,y,0) for x,y in p],[list(range(len(p)))],m,'x'); return fxo(M,'KingShadow'),m
KSH,KSM=_shadow()
def kshadow(t,k,y=None): KSH.location=(0,(y or FY-18),.09); KSH.rotation_euler=(0,0,pi); KSH.scale=(4.4,5.6*max(.01,k),1); KSH.hide_render=k<=.01; setm(KSM,al=.80*min(1,k*2))
SHW=shd+.35
def underking(t,a='dread9',b=None,k=0,**q_): square(t,a,b,k,**q_)
@sh(shd-.02)
def shadow1(t,u):   # the ground goes dark ahead of its owner
    q=t-SHW; e=ez(0,1.3,q); underking(t,bolt=.5); me(t,track(q,[(0,WARY),(.8,'stand'),(1.3,LOOKU),(9,LOOKU)]),*AP,0,pi,1.,wide=.4+.5*e,wind=1.*e); bowed(t); kshadow(t,1.05*e); shoot(V((2.2,AP[1]-7.5,19.5)).lerp(V((1.0,AP[1]-9.5,16.0)),soft(u)),(0,AP[1]+9.5-3*u,0),20,hand=.9); lights((0,AP[1],4.6),.9*(1-.5*e),1,**CS); [PU.set([(-22+44*((i*.37+q*.8)%1),AP[1]-6+26*((i*.61)%1),.3+1.6*((i*.29)%1)) for i in range(28)],.75,[.5+.35*((i*.7)%1) for i in range(28)])] if q>0 else 0; MR.rise(t,(0,AP[1]+6,0),17,12,.09,.5,1.2*e); d2('embers',n=34,col=(1,.34,.10),k=1.4); d2('vignette',k=.5+.3*e)
@sh(ti)
def tilt(t,u):   # up. and up
    e=ss(u,.06,.62); q=t-ti; underking(t,bolt=1.4); me(t,LOOKU,*AP,0,pi,1.,wind=1.3); bowed(t); kshadow(t,1.05); BR9(t,(0,FY+44,150),.8*ss(u,.5,.75)); vk(t,KSTAND,*BAL,0,.6,sc=2.5,wind=1.2,glow=2.,angry=.7,crown=1.4,blink=0); planted(BAL+V((-7.4,0,-1.)),0,1.7); c=V((.9,AP[1]-7.8,1.2)); a=V((0,AP[1]+6,3.2)); b=BAL+V((0,0,8.5)); shoot(c,c+((a-c).normalized().lerp((b-c).normalized(),e)).normalized()*40,lerp(20,25,ss(u,.3,1.)),hand=.8+.8*e); lights((0,AP[1],4.6),.8,1,**CS); rim((0,FY+14,82),(0,FY-22,57),60000,(1,.20,.08)); key((-12,FY-52,40),tuple(BAL+V((0,0,8))),26000,(1,.42,.30)); eyes(VK,(1,.12,.03),1.8*ss(u,.6,.8)); d2('rays',tuple(BAL+V((0,8,10))),k=1.1*ss(u,.45,.8),col=(1,.20,.08)); d2('embers',n=36,col=(1,.34,.10),k=1.5); MR.rise(t,(0,AP[1]+4,0),14,14,.09,.6,1.2)
@sh(S_('v4')-.12)
def v4(t,u): underking(t,bolt=1.2,drk=False); vk(t,B(t=(.10,0,0),h=(.26,0,0),l=(.2,.45,0),r=(.2,.45,0),el=.4,er=.4,a=(.10,.14),b=(-.10,.14)),*BAL,0,.8,sc=2.5,wind=1.,glow=1.7,crown=1.2); say(VK,t,'v4',lit=1,smile=.55,angry=.45,amp=1.,blink=0); planted(BAL+V((-7.4,0,-1.)),0,1.7); p=head(VK); shoot(p+V((3.2-1.2*u,-14.5,-4.2)),p+V((0,0,-.2)),28,hand=.6); lights(p,.70,1,(1,.55,.42),(1,.20,.08),2.6); eyes(VK,(1,.12,.03),.55); d2('embers',n=30,col=(1,.34,.10),k=1.3); d2('warp',tuple(p),kind='heat',r=17,k=.6)
le=S_('@leap'); LJ=le+.45; la=S_('@land'); LDT=la+.02; LDP=V((0,AP[1]+12.5,0))
def fallk(t): e=min(1,max(0,(t-LJ)/(LDT-LJ))); p=BAL.lerp(LDP,e**1.25); p.z=lerp(BAL.z,0,e*e)+26*sin(pi*min(1,e*1.0))*(1-e)**.8; return p,e
@sh(le)
def leap(t,u):   # a king does not use the stairs
    p,e=fallk(t); q=t-le; underking(t,bolt=1.4); me(t,track(q,[(0,LOOKU),(.7,'guard'),(9,'guard')]),*AP,0,pi,1.3,wind=1.2,wide=.8); bowed(t); vk(t,track(t,[(le,KSTAND),(LJ,'crouch'),(LJ+.25,'fly','x'),(LDT-.25,'land'),(99999,'land')]),p.x,p.y,p.z,0,.5,pitch=.35*sin(pi*e),sc=lerp(2.5,VK['sc'],e),wind=2.,glow=2.6,angry=1.,crown=1.6*(1-e*.6),blink=0); s=np.linspace(0,1,34); e>0 and RT.set([[tuple(fallk(t-.55*x)[0]+V((cos(i*.8+x*6+t*7)*(2.4+3*x),sin(i*.8+x*6+t*7)*(2.4+3*x),7+3*x))) for x in s] for i in range(9)],.62*(1-s)[None],t=t); e>0 and PK.set([tuple(fallk(t-.05*i)[0]+V((1.6*sin(i*2.4),1.6*cos(i*2.1),6+.5*i))) for i in range(16)],[1.6+.18*i for i in range(16)],[.35+.035*i for i in range(16)]); c=V((-3.6,AP[1]-9.4,1.2)); shoot(c,V((p.x*.7,lerp(p.y,AP[1]+9,.35*ss(e,.6,1.)),max(5.5,p.z+6.))),lerp(22,19,e),hand=1.2+1.6*e); lights((0,AP[1],4.6),.8,1,**CS); rim((0,FY-6,p.z+22),(p.x,p.y,p.z+7),30000,(1,.20,.08)); d2('glow',(p.x,p.y,p.z+6),r=15,k=.6*(e>0),col=(1,.12,.04)); d2('speed',ang=pi/2,k=.7*ss(e,.3,.6),col=(1,.36,.20)); d2('lines',(p.x,p.y,p.z+6),k=.5*ss(e,.5,.8),col=(1,.34,.18)); d2('embers',n=36,col=(1,.34,.10),k=1.5); e<=0 and planted(BAL+V((-7.4,0,-1.)),0,1.7)
LA2=ap('@land',.44)
def cracked(t): return dict(h0=1.,x0=LDP.x,y0=LDP.y,r0=1+22*ei(LDT,LDT+.35,t,.6))
def kingup(t,t0): return track(t,[(t0,'land'),(t0+.35,'land'),(t0+1.4,KSTAND),(99999,KSTAND)])
@sh(la)
def land1(t,u):   # the kingdom gets a new crater
    q=t-LDT; underking(t,'dread9','rage9',bump(q,0,.02,.2,.9),bolt=1.,**cracked(t)); me(t,track(q,[(0,'guard'),(.08,'blockup','x'),(9,'blockup')]),AP[0],AP[1]-1.6*ez(.03,.5,q),0,pi,.6,wind=1.6,wide=.6,sad=.3); KW=[(i,'blockup',s*(6.6+1.2*(i%2))+s*3.*ez(.05,.5,q),AP[1]+dy-2.*ez(.05,.5,q),yw((s*6.6,AP[1]+dy),(0,LDP.y)),dict(wide=1.,open=.5)) for i,(s,dy) in enumerate(BWP)]; crowd(t,KW); vk(t,kingup(t,LDT),*LDP,0,.4,wind=1.6*(1-ss(q,.3,1.2))+.3,glow=2.8,angry=1.,crown=1.3,blink=0); shoot((-12.6+1.2*u,AP[1]-2.5,1.5),(.6,LDP.y-2.6,5.2),19,hand=1.+4.*(1-ss(q,.1,.8))); lights((0,AP[1]+6,6),1.2,1,(1,.60,.48),(1,.20,.08)); hit(t,LDT,(0,LDP.y-2,1.),RD,12,1.6,RC); [shock(R_,t,LDT+.07*i,(0,LDP.y,.4),38+8*i,.8+.1*i) for i,R_ in enumerate((RR[0],R1,RR[1],RR[2]))]; DV.set(t,(0,LDP.y,0),1+24*ei(LDT,LDT+.5,t,.6),.9*(1-ss(q,.15,.6))); PR.blast(t,LDT,(0,LDP.y,.3),20,1.4,1.1); PU.blast(t,LDT+.05,(0,LDP.y,.3),28,2.,.5); PK.blast(t,LDT+.15,(0,LDP.y,.3),18,2.4,1.5); S1.burst(t,LDT,(0,LDP.y,0),22,20,.75,90); S2.burst(t,LDT+.03,(0,LDP.y,0),16,17,.55,80); SRD.burst(t,LDT,(0,LDP.y,.5),26,11,.20,90); s=np.linspace(0,1,34); RT.set([[(cos(i*.7)*(2+11*x),LDP.y+sin(i*.7)*(2+11*x),.2+(9+5*(i%3))*x*(1.9-1.4*x)) for x in s] for i in range(9)],.55*(1-ss(q,.2,.7))*(np.sin(pi*s)**.5)[None]*ss(q,0,.12),t=t); floorbolts(t,(0,LDP.y),18,9,1.,(1,.20,.08)); d2('rays',(0,LDP.y,2),k=1.*bump(q,0,.05,.3,.9),col=(1,.26,.10)); d2('embers',n=48,col=(1,.38,.12),k=1.9); d2('blur',(0,LDP.y,3),k=.6*(1-ss(q,0,.3)))
HT['land9']=(LDT,'black',5)
HT['land9b']=(LDT+5/FPS,'crimson',6)
@sh(LA2)
def land2(t,u):   # out of the smoke, a head and a half taller than anything alive
    q=t-LA2; underking(t,bolt=1.,**cracked(t)); me(t,'guard',AP[0],AP[1]-1.6,0,pi,1.2,wind=.8); vk(t,kingup(t,LDT),*LDP,0,.7,wind=.7,glow=2.2,angry=.8,crown=1.2,blink=0); e=soft(u); shoot(V((3.6,AP[1]-6.6,1.6)).lerp(V((2.6,AP[1]-7.6,2.2)),e),(0,LDP.y-2,8.4+1.6*e),20,hand=1.); lights((0,LDP.y-2,9.5),.8,1,(1,.52,.40),(1,.18,.07),2.6); rim((0,LDP.y+12,22),(0,LDP.y,8),16000,(1,.20,.08)); abyssal(t,1.,4,.55); PK.set([(9*cos(i*2.4+t*.5),LDP.y+5*sin(i*2.4+t*.5)+2,.4+9*((i*.37+t*.25)%1)) for i in range(28)],[1.5+1.4*((i*.31)%1) for i in range(28)],[.45+.5*((i*.37+t*.25)%1) for i in range(28)]); MR.rise(t,tuple(LDP),11,20,.11,.5,1.3); vsword(t,dl=(-.35,-.30,-.88)); d2('embers',n=36,col=(1,.36,.11),k=1.5)
# ---- gold against crimson
CS0=S_('@clash'); CH1=CS0+.98; C2_=CS0+1.42; CH2=CS0+2.48; C3_=CH2-.04; APC=V((0,AP[1]-1.6,0)); HP=V((0,APC.y+3.3,5.0)); C4_=CH2+.62
@sh(CS0-.02)
def clash1(t,u):   # the slab goes up. there is time to see that there is no time
    q=t-CS0; underking(t,bolt=1.2,**cracked(t)); me(t,track(t,[(CS0,'guard'),(CH1-.42,'guard'),(CH1-.12,SHIELD,'x'),(99999,SHIELD)]),*APC,pi,1.2,wind=1.2,angry=.7,wide=.4); y=lerp(LDP.y,LDP.y-1.6,ss(t,CH1-.35,CH1)); vk(t,track(t,[(CS0,KSTAND),(CS0+.55,KUP),(CH1-.16,KUP),(CH1+.03,KDOWN,'x'),(99999,KDOWN)]),0,y,0,0,.4,wind=1.3,glow=2.8,angry=1.,crown=1.3,blink=0); f=t>CH1-.16; p,d,tp=vsword(t,dl=(0,-.35,-.94) if q<.2 else (0,-1,.12)); f and (SR[0].set(t,(0,y,8.5),(0,-1,0),(0,0,1),16.5,1.9,-.45,.40,1.),SR[1].set(t,(.5,y,8.5),(0,-1,0),(0,0,1),14.5,1.75,-.35,.32,.9)); HX.set(t,tuple(APC+V((0,0,3.1))),pi,3.5,ss(t,CH1-.25,CH1-.06),(0,.75),CH1,.02,1.); aeron_gold(t,.6*ss(t,CH1-.4,CH1),2,.4); abyssal(t,1.,3,.5); shoot(V((-13.5,APC.y+1.0,2.0)).lerp(V((-12.4,APC.y+2.0,2.4)),soft(u)),(.3,APC.y+6.6,7.0),19,hand=1.4+3*(t>CH1)); lights((0,APC.y+6,7),1.1,1,(1,.66,.52),(1,.20,.08),2.4); hit(t,CH1,tuple(HP),(1,.44,.14),11,1.6); shock(RR[0],t,CH1,(0,APC.y+2,.4),34,.7); shock(R2,t,CH1+.03,tuple(HP),22,.5,(pi/2,0,0)); S1.burst(t,CH1,(0,APC.y+3,0),17,18,.5,80); d2('speed',ang=pi/2,k=.9*f,col=(1,.40,.24)); d2('lines',tuple(HP),k=.7*ss(t,CH1-.3,CH1),col=(1,.50,.26)); d2('embers',n=40,col=(1,.36,.11),k=1.6)
HT['clash9']=(CH1,'clash',8)
def lock9(t,sh_=1.): # neither of them moves, so the world does
    me(t,SHIELD,APC.x+.03*sin(t*47)*sh_,APC.y-.5*ss(t,CH1,CH2),0,pi,.5,wind=1.8); vk(t,KDOWN,.04*sin(t*39)*sh_,LDP.y-1.6,0,0,.4,wind=1.8,glow=3.,angry=1.,crown=1.4,blink=0); vsword(t); HX.set(t,(APC.x,APC.y-.5*ss(t,CH1,CH2),3.1),pi,3.5,1.,(0,.75),CH1+.35*int((t-CH1)/.35),.04+.22*ss(t,CH1+.3,CH2),1.); aeron_gold(t,1.1,3,.5); abyssal(t,1.1,3,.5); GCL.set(t,tuple(HP),.7+.8*ss(t,CH1,CH2)+.12*sin(t*31),.95)
def sparks9(t): s=np.linspace(0,1,34); H=np.array(HP); RG.set([[tuple(H+np.array([cos(i*.8+x*2+int(t*12))*8*x,-7*x*abs(sin(i*1.3)),sin(i*.8+x*2+int(t*12))*8*x])) for x in s] for i in range(9)],.24*(1-s)[None],t=t); RT.set([[tuple(H+np.array([cos(i*.9+x*2-int(t*12))*9*x,8*x*abs(cos(i*1.3)),sin(i*.9+x*2-int(t*12))*9*x])) for x in s] for i in range(9)],.26*(1-s)[None],t=t); [bolts(t,tuple(H),tuple(H+np.array([cos(a)*7,(4 if i%2 else -4),sin(a)*6])),((1,.80,.34),(1,.18,.07))[i%2],1,.13,i) for i,a in enumerate([(int(t*18)*2.1+j*1.05)%6.28 for j in range(6)])]
@sh(C2_)
def clash2(t,u):   # between them
    underking(t,'rage9',bolt=1.5,**cracked(t)); lock9(t); face(KA,t,angry=1.,open=.6,lit=1.); goldeyes(1.); sparks9(t); face(VK,t,angry=1.,smile=.4,lit=1,blink=0); a=-1.25+.55*soft(u); shoot(V((sin(a)*9.5,HP.y-cos(a)*7.0-1.,4.2)),(0,HP.y+.4,5.6),21,roll=.10*sin(t*3),hand=2.4); lights(tuple(HP),1.1,1,(1,.76,.50),(1,.20,.08),2.4); d2('flare',tuple(HP),r=5+1.2*sin(t*43),k=.9,col=(1,.56,.22)); d2('warp',tuple(HP),kind='ring',r=20*((t*2.4)%1),k=1.*(1-(t*2.4)%1)); d2('lines',tuple(HP),k=.6,col=(1,.56,.30)); floorbolts(t,(0,HP.y),14,8,1.,(1,.50,.20)); S2.hang(t,(0,HP.y,0),13,10,.35,1.,70,4); MG.rise(t,(0,APC.y,0),6,10,.07,1.,1.2); d2('embers',n=44,col=(1,.46,.16),k=1.8)
@sh(C3_)
def clash3(t,u):   # what happens to the square
    q=t-CH2; k=ei(CH2,CH2+.55,t,.6); underking(t,'flash' if 0 else 'rage9',bolt=1.5,lit=1.6*(1-ss(q,.3,1.)),lr=30*k,cx=0,cy=HP.y-(FY-38)+(FY-38),**cracked(t)); e=ez(CH2,CH2+.7,t); me(t,track(q,[(0,SHIELD),(.1,'hurt','x'),(.7,'land'),(9,'land')]),APC.x,APC.y-.5-9.*e,0,pi,.5,wind=2.); vk(t,KDOWN if q<.1 else 'guard',0,LDP.y-1.6+7.*e,0,0,.5,wind=2.,glow=3.,angry=1.,crown=1.2,blink=0); DG.set(t,tuple((0,HP.y-4,0)),1+22*k,.8*(1-ss(q,.25,.6))); DV.set(t,(0,HP.y+4,0),1+23*k,.8*(1-ss(q,.25,.6))); BG.set(t,(0,HP.y-1,0),(3.2*(1-ss(q,.3,.6))+.01,)*2+(90,),.9*(q>0)); B9.set(t,(0,HP.y+1.6,0),(4.*(1-ss(q,.3,.6))+.01,)*2+(90,),.9*(q>0)); hit(t,CH2,tuple(HP),(1,.60,.24),16,1.8); shock(R2,t,CH2,(0,HP.y,.4),44,.7); shock(RR[0],t,CH2+.05,(0,HP.y,.4),52,.8); PB.blast(t,CH2,(0,HP.y-4,.3),20,1.1,.9); PR.blast(t,CH2,(0,HP.y+4,.3),20,1.1,.9); S1.burst(t,CH2,(0,HP.y,0),24,18,.7,90); SG.burst(t,CH2,(0,HP.y,1),26,8,.18,110); shoot((17,HP.y-15,13.5),(0,HP.y+1,5.5),19,hand=1.4+4*(1-ss(q,.1,.6))); lights((0,HP.y,6),1.2,1,(1,.76,.50),(1,.20,.08)); d2('rays',tuple(HP),k=1.2*(1-ss(q,.2,.6)),col=(1,.62,.30)); d2('flash',k=.55*bump(q,-.02,.02,.06,.22),col=(1,.80,.50)); d2('embers',n=50,col=(1,.50,.18),k=2.)
HT['clash9b']=(CH2,'gold',9)
AE=V((0,APC.y-9.5,0)); VE=V((0,LDP.y+5.4,0))
def after(t,**k): underking(t,**{**cracked(t),**k}); PD.set([(9*sin(i*2.4),HP.y+7*cos(i*1.7),((t*.10+i/18)%1)*9+.2) for i in range(18)],[1.0+1.6*((t*.10+i/18)%1) for i in range(18)],[.35+.60*((t*.10+i/18)%1) for i in range(18)])
@sh(C4_)
def clash4(t,u):   # smoke, and two who are still there
    q=t-C4_; e=soft(u); after(t); me(t,track(q,[(0,'land'),(.7,'crouch'),(1.2,'guard')]),*AE,pi,1.6,wind=.5,angry=.6,wide=.3); aeron_gold(t,.4*(1-u),2,.3); vk(t,track(q,[(0,'guard'),(.9,KREST),(9,KREST)]),*VE,0,.7,wind=.7,glow=2.,angry=.4,crown=1.,blink=0); vsword(t,dl=(-.1,-.25,-.95)); shoot(V((-4.4,AE.y-7.2,1.5)).lerp(V((-3.2,AE.y-8.2,2.0)),e),(0,VE.y-8,6.4),20,hand=1.); lights((0,AE.y,4.6),1.,1,(1,.72,.55),(1,.20,.08)); rim((0,VE.y+12,22),tuple(VE+V((0,0,8))),16000,(1,.20,.08)); d2('embers',n=36,col=(1,.40,.14),k=1.4)
@sh(S_('k6')-.12)
def k6(t,u): after(t); v=B(t=(.20,0,.08),h=(-.12,0,-.05),l=(.35,.35,0),r=(.55,.30,0),el=.7,er=.8,a=(.35,.12),b=(-.40,.12),ka=.4,kb=.3,z=-.14); v[0]+=.05*sin(t*6.5); me(t,v,*AE,pi,1.6,wind=.4); say(KA,t,'k6',angry=.45,sad=.65,wide=.45,amp=1.15); aeron_gold(t,.22,1,.15); cu(KA,u,-.28,-.12,4.1,43,-.25,4.45,hand=.7); lights(head(KA),1.,-1,(1,.78,.60),(1,.22,.09),2.2); d2('embers',n=22,col=(1,.40,.14),k=1.1)
@sh(S_('v5')-.30)
def v5(t,u): after(t); vk(t,B(t=(-.02,0,.05),h=(.20,0,-.05),l=(.15,.45,0),r=(.15,.45,0),el=.4,er=.4,a=(.10,.14),b=(-.10,.14)),*VE,0,.7,wind=.5,glow=1.4,crown=1.); say(VK,t,'v5',lit=1,sad=.55,angry=.1,amp=.95,blink=0); planted(VE+V((-6.4,-.6,-.6)),0,1.7); p=head(VK); shoot(p+V((-3.0+1.*u,-13.2,-3.6)),p+V((0,0,-.3)),28,hand=.5); lights(p,.72,-1,(1,.60,.46),(1,.20,.08),2.6); eyes(VK,(1,.14,.04),.4); d2('embers',n=22,col=(1,.40,.14),k=1.)
V6=S_('v6')
@sh(V6-.42)
def v6(t,u):   # he says it quietly
    after(t); vk(t,B(t=(.10,0,.0),h=(.24,0,.0),l=(.15,.45,0),r=(.15,.45,0),el=.4,er=.4,a=(.10,.14),b=(-.10,.14)),*VE,0,.5,wind=.4,glow=1.5,crown=1.); say(VK,t,'v6',lit=1,angry=.75,amp=.95,blink=0); p=head(VK); e=soft(u); shoot(p+V((1.5-.7*e,-8.6+2.4*e,-1.2+.4*e)),p+V((0,0,-.22+.1*e)),34,hand=.4); lights(p,.62,1,(1,.55,.42),(1,.20,.08),2.4); eyes(VK,(1,.12,.03),.45+.6*ss(u,.6,1.)); d2('embers',n=20,col=(1,.36,.12),k=1.); d2('vignette',k=.5+.35*u)
ls=S_('@last'); LS1=ap('@last',.55)
@sh(ls)
def last(t,u):   # something behind his eyes remembers the name
    q=t-LS1; k=ss(q,-.05,.3); after(t,bolt=.6*(1-k)); me(t,'guard',*AE,pi,.8,wind=.4+1.2*k,wide=.85*(1-.4*k),sad=.6*(1-k),angry=.55*k,open=.22,lit=k,blink=0); setm(MK,k=.2+.9*k,al=1.,e=4); lit((1,.62,.12),5.5*k); p=V((AE.x,AE.y,4.72)); shoot(p+V((.55-.4*u,5.2-2.3*soft(u),-.05)),p+V((0,0,-.05)),34,roll=.05*u,hand=.4+1.6*k); lights(head(KA),.95,1,(1,.78,.58),(1,.40,.16) if k<.5 else (1,.70,.26),2.2); k>0 and (aeron_gold(t,.9*k,3,.0),lit((1,.62,.12),5.5*k)); eyes(KA,(1,.72,.24),.95*k); hit(t,LS1,tuple(p+V((0,.7,0))),G_,3.6,.7,GC); S2.hang(t,(AE.x,AE.y,0),7,7,.14,k,60,2.2); MG.rise(t,tuple(AE),4,9,.05,.8,1.3*k); d2('rays',tuple(p),k=.8*k,col=(1,.76,.36)); d2('embers',n=26,col=(1,.60,.24),k=1.2)
HT['last9']=(LS1,'gold',6)
@sh(S_('@black'))
def black(t,u): show('none'); mood(t,'dark9'); d2('fade',k=1.); shoot((0,-52,2),(0,0,6),30)
@sh(S_('@end'))
def end(t,u): show('none'); mood(t,'dark9'); MR.rise(t,(0,0,-20),22,44,.16,.10); SAB[0].set(t,(0,2,8),17,t*.05,1.2*ss(u,.0,.3),.55,face=0); SSY[0].set(t,(0,1,8),8.6,-t*.05,1.2*ss(u,.05,.4),.40,face=0); shoot((0,-52,2),(0,0,6),30)
# ================================================================
SH.sort(key=lambda s:s[0]); SH[0]=(0.,SH[0][1])
for a,k in((TK,.9),(RED,.9),(CC,.5),(sp+.05,1.),(sp+.5,.8),(RI1,1.5),*[(SG0+(SG1-SG0)*i/16/1.12,.10) for i in range(16)],(VX,1.9),(ENX,1.4),(ENC,1.3),(rt+.05,.25),(HO1,1.2),(HO1+.6,.7),(PUL,.7),(GRP,.6),(FLA,1.3),(RO,2.),(qu+.05,1.6),(QU2+.05,1.5),*[(b+.30,.14) for b in BWT],(SHW,.4),(LJ,.8),(LDT,2.2),(CH1,2.),(CH2,2.2),(LS1,.5)): BEATS.append((a,k))
for k,v_ in dict(O2=O2,A1=A1_,A2=A2_,TK=TK,TK2=TK2,RED=RED,CB=CB,CC=CC,RI1=RI1,SG0=SG0,SG1=SG1,SE2=SE2,VX=VX,VO2=VO2,BR2=BR2,ENJ=ENJ,ENX=ENX,ENC=ENC,TU2=TU2,F2B=F2B,F2C=F2C,CL2=CL2,HO1=HO1,HO2=HO2,FE2=FE2,PUL=PUL,DE2=DE2,GRP=GRP,DE3=DE3,FLA=FLA,VI1=VI1,ST1=ST1,RO=RO,QU2=QU2,BWT=BWT,SHW=SHW,LJ=LJ,LDT=LDT,LA2=LA2,CS0=CS0,CH1=CH1,CH2=CH2,C4=C4_,LS1=LS1).items(): MA_(k,v_)
