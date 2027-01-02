# The light of Episode 7: the binding, and what broke it. Run inside film12.py.
#       horizon        middle         top             nebula       nk  star  e    sun dir          power colour
MD.update(
eye10=((.36,.052,.050),(.115,.034,.082),(.044,.019,.052),(.4,.03,.03),.6,0.,1.45,(.75,.15,0),2.0,(1,.52,.40)),
war10=((.40,.095,.070),(.125,.052,.080),(.044,.026,.050),(.8,.1,.06),.8,0.,1.35,(.90,.30,.55),3.0,(1,.70,.54)),
yard=((.34,.088,.052),(.110,.050,.056),(.040,.024,.038),(.7,.11,.05),.8,0.,1.10,(.90,.30,.55),2.2,(1,.74,.56)),
yardg=((.78,.44,.16),(.30,.15,.095),(.082,.045,.040),(1,.6,.2),.9,0.,1.20,(.62,.15,.25),3.6,(1,.80,.50)),
yardj=((.52,.25,.085),(.19,.085,.060),(.052,.030,.030),(1,.5,.16),.9,0.,1.15,(.45,.10,.15),2.7,(1,.78,.46)),
hushy=((.15,.050,.045),(.058,.028,.040),(.020,.013,.024),(.5,.10,.06),.6,0.,.95,(.95,-.25,2.7),1.1,(1,.74,.56)),
night=((.10,.060,.030),(.034,.021,.019),(.010,.007,.010),(1,.5,.18),.8,0.,.80,(.90,.30,.55),.75,(1,.80,.56)),
rise=((.50,.28,.10),(.155,.080,.050),(.036,.021,.021),(1,.55,.18),1.,0.,1.05,(.85,.25,.5),2.0,(1,.80,.52)),
after=((.56,.24,.10),(.170,.075,.058),(.048,.026,.032),(1,.45,.14),.9,0.,1.25,(.90,.30,.55),2.6,(1,.76,.52)),
blast=((1,.78,.44),(.74,.42,.18),(.30,.15,.07),(1,.8,.5),.6,0.,1.35,(.62,.15,.25),4.6,(1,.86,.60)),
thr12=((1,.86,.62),(.66,.66,.78),(.30,.36,.56),(1,.9,.8),.3,0.,.62,(.95,.10,.45),3.0,(1,.88,.66)),
thr12d=((.74,.50,.26),(.26,.26,.38),(.09,.11,.22),(1,.7,.4),.3,0.,.44,(.95,.10,.45),1.7,(1,.78,.50)))
GLD=(1,.62,.16); goldeyes=lambda k=1.: lit((1,.43,.030),2.0*k); NKF=((.012,.008,.008),(.055,.026,.010),(1,.50,.085))
# ================================================================ the First Angel's own fire: black, and only its edge is light
TNA=Tongues('FireNight',48,((1,.44,.060),(.045,.022,.010),(.010,.007,.008)),1.5); TNB=Tongues('FireNight2',46,NKF,1.6); TNC=Tongues('FireNightGround',56,((1,.40,.055),(.050,.024,.010),(.010,.007,.008)),1.6)
BNK=Solid('BeamNight','tube',(1,.46,.07),(.012,.008,.008),1.5); DNK=Solid('DomeNight','dome',(.9,.40,.06),(.020,.012,.010),1.4); ONK=Solid('OrbNight12','orb',(1,.48,.08),(.008,.005,.006),1.5); RNK=[Solid('RingNight%d'%i,'ring',(1,.48,.08),(.014,.009,.008),1.6) for i in range(3)]; RGD=[Solid('RingGold12_%d'%i,'ring',(1,.40,.045),(1,.70,.26),1.3) for i in range(5)]
BSK=[Solid('SkyBeam%d'%i,'tube',(1,.58,.16),(1,.90,.62),1.5) for i in range(7)]
FLS=[Seal('SFallen%d'%i,sg+'fallen.png',(1,.30,.022),1.15) for i in range(5)]; JDG=[Seal('SJudgment%d'%i,sg+'judgment.png',(1,.36,.035),1.25) for i in range(4)]; JSM=[Seal('SJudgeSmall%d'%i,sg+'form4.png',(1,.38,.040),1.4) for i in range(12)]; SYM=[Seal('SSymbol%d'%i,sg+'seven4.png',(1,.38,.040),1.3) for i in range(7)]; PUP=[Seal('SPupil%d'%i,sg+'pupil.png',(1,.56,.10),2.4) for i in (0,1)]
[setm(q.m,core=(1,.52,.11)) for q in(*FLS,*JDG,*JSM,*SYM)]; [setm(q.m,core=(1,.90,.62)) for q in PUP]
FNT=Feathers(90,mat('fe_night12',(.014,.012,.016),.26,metal=.85),'FeathersNight'); FNG=Feathers(60,mat('fe_edge12',(1,.50,.09),.35,emit=1.1),'FeathersEdge')
MPL=Motes('MPull',420,(1,.66,.22),5); MWG=Motes('MWing',700,(1,.56,.13),4.6); MNT=Motes('MNight',260,(.02,.014,.012),0.); MSP=Motes('MSpark12',260,(1,.74,.34),7)
SGB=Shards('ShardsNight',80,mat('sh_night12',(.012,.010,.012),.12,metal=.9),False); SGC=Shards('ShardsChain',120,mat('sh_chain12',(1,.58,.15),.22,metal=.95,emit=.55),False)
RNG_=Ribbon('TrailNight',20,40,(1,.50,.10),2.0,0,BLKG); RNH=Ribbon('TrailNightB',20,40,(1,.50,.10),2.0,0,BLKG); RNC=Ribbon('TrailCoil',16,34,(1,.50,.10),2.0,0,BLKG); RND=Ribbon('TrailCoilB',12,34,(1,.56,.13),2.4,0,(1,.92,.70)); RNT=Ribbon('TrailGoldThin',24,40,(1,.56,.13),2.4,1,(1,.92,.70))
CRN=[Slash('WaveNight%d'%i,(1,.44,.06) if i%2 else (.045,.022,.010),(1,.93,.72) if i%2 else (.006,.004,.005),2.4 if i%2 else 1.4) for i in range(6)]
WNT=cast12.Night('WingsNight',cast12.nightfeather('f_night'),701,0.,(.44,.80,3.85),1.72,.42)
# ================================================================ the chains of judgment: every link is engraved, and something runs through them
def chainmat():
    def fn():
        x,y,z=_attr('uv'); t=_val('t'); al=_val('k',1.); g=_voro(_v(y*7,z*3.2+x*40,x*13),1.,'DISTANCE_TO_EDGE'); n=_noise(_v(y*9,z*5,x*31),1.6,2); gl=(1-g.step(.02,.10))*n.step(.40,.55); p=((x*22-t*7.5+y*.3).sin()*.5+.5)**5; h=_val('hot',0.); c=_mixc((gl*(.35+p)+p*.35+h*.7).op('MINIMUM',1.),_rgb('g',(.78,.42,.10)),_mixc((p+h*.8).op('MINIMUM',1.),_rgb('r1',(1,.46,.06)),_rgb('r2',(1,.80,.40)))); return c,gl*-.9,(.10+gl*(.55+2.6*p)+p*.55+h*1.5)*al
    return nodesmat('chain12',fn,.24,.9)
CHM_=chainmat()
def chains_(name,k,n):
    q=Chains(name,k,n,CHM_); i=np.repeat(np.arange(k*n),96); w=np.tile(np.arange(96),k*n); attr(q.o,'uv',np.stack([(i%n)/n+(i//n)*.37,(w//6)/16,(w%6)/6],1)); return q
CHB=chains_('ChainsBind',10,64); CHF=chains_('ChainsFist',4,15); CHA=chains_('ChainsAir',12,40)
def even(P,n):   # links sit on a curve at equal distances
    P=np.asarray(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; x=np.linspace(0,s[-1],n); return np.stack([np.interp(x,s,P[:,i]) for i in range(3)],1),s[-1]/n
def arc3(a,b,sag=(0,0,0),n=40): a,b=np.array(a,float),np.array(b,float); x=np.linspace(0,1,n)[:,None]; return a*(1-x)+b*x+np.array(sag,float)*(4*x*(1-x))
def fistchains(t,k=1.,lash=0.,r=None):   # they hang from his wrists, and they are never quite still
    r=r or MAL; L=[]
    for j in range(4):
        S='LR'[j%2]; s=1 if S=='L' else -1; p=at(r,'armL.'+S,(s*r['ax'],-.1 if j<2 else .5,2.35)); u=np.linspace(0,1,24); w=t*2.1+j*1.9; ln=(3.4,2.6)[j//2]; P_=np.stack([p.x+u*s*.25+.34*np.sin(w+u*3.2)*u*(1+2.2*lash),p.y+.30*np.cos(w*.8+u*2.6)*u*(1+2*lash),p.z-ln*u+lash*(2.8*u*u+.5*np.sin(t*7+j+u*5)*u)],1); P_[:,2]=np.maximum(P_[:,2],.08); L.append(even(P_,15)[0])
    CHF.set(L,.135*r.scale[0]/1.62*k)
HOLDS=('wl','wr','chest','al','ar','chest2','ul','ur','waist','chest')
def grip(r,w):   # where a chain takes hold, the direction of what it holds, and how thick that is
    a=r['ax']; d={'wl':('armL.L',(a,0,2.45),(0,0,1),.80),'wr':('armL.R',(-a,0,2.45),(0,0,1),.80),'al':('legL.L',(.5,0,.75),(0,0,1),.72),'ar':('legL.R',(-.5,0,.75),(0,0,1),.72),'ul':('armU.L',(a,0,3.45),(0,0,1),.84),'ur':('armU.R',(-a,0,3.45),(0,0,1),.84),'chest':('torso',(0,.05,3.25),(.12,0,1),1.35),'chest2':('torso',(0,.05,2.85),(-.2,0,1),1.30),'waist':('torso',(0,0,2.35),(.1,0,1),1.25)}[w]; b,p,x,rad=d; q=V(at(r,b,p)); return q,(V(at(r,b,(p[0]+x[0],p[1]+x[1],p[2]+x[2])))-q).normalized(),rad*r.scale[0]
SRC=[(-11.5,4.5,0),(11.5,3.5,0),(-7,9,26),(-7.5,-6.5,0),(7.5,-7.0,0),(7,9.5,25),(-13,-1,23),(13,-2,24),(0,13,0),(0,-3,30)]   # five gates in the floor, five in the sky
def bind12(t,k,tight=1.,r=None,c=None,shake=0.,hot=0.,size=.26,each=None,wrap=1.,gates=1.,al=1.):
    """the binding. k: how far the chains have come (0 gate .. 1 they hold), tight: slack or not, each: k for every chain"""
    r=r or KA; c=c if c is not None else r.location; L=[]; H=[]; T_=[]
    for j in range(10):
        q=each[j] if each else k; s=V(SRC[j])+V((c[0],c[1],0)); p,ax,rad=grip(r,HOLDS[j]); out=(s-p); out=(out-ax*(out@ax)).normalized(); sd=ax.cross(out); T_.append(p); e=p+out*rad; sg_=np.array([1.6*sin(j*2.1+t*.9),1.2*cos(j*1.7+t*.8),(-3.2 if s.z<2 else -1.5)])*(1-tight)+np.array([sin(t*47+j*2),cos(t*53+j),sin(t*59+j*3)])*.22*shake; M_=arc3(s,e,sg_,40); W_=[tuple(p+(out*cos(a)+sd*sin(a))*rad+ax*(.16*a-.35)) for a in np.linspace(0,2*pi*1.15*wrap,26)][1:] if wrap else []; P_=np.concatenate([M_,np.array(W_)]) if W_ else M_; E_,_=even(P_,64); L.append(E_); H.append((np.arange(64)/64<=min(1.,q*1.0001)).astype(float)*(q>.002))
    setm(CHM_,t=t,hot=hot,k=al); CHB.set(L,size,2.,np.array(H))
    if gates>0:
        for j in range(10): q=(each[j] if each else k); g=gates*ez(0,.12,q); s=V(SRC[j])+V((c[0],c[1],0)); g>.01 and JSM[j].set(t,s+V((0,0,.14 if s.z<2 else 0)),(2.5 if s.z<2 else 3.1)*g,t*(1.2 if j%2 else -1.2),1.3,g,flat=True); g>.01 and d2('flare',s,r=1.5*g,k=.30*g,col=GLD)
        for j in range(10):   # the head of every chain on its way
            q=(each[j] if each else k)
            if .01<q<.97: i=int(q*63); d2('flare',tuple(L[j][i]),r=1.5,k=.7,col=GLD); d2('trail',tuple(L[j][i]),tuple(L[j][max(0,i-9)]),w=.55,col=(1,.70,.26),k=.8)
    return L,T_
def grips(t,T_,t0,k=1.):   # what it looks like when one of them closes
    for j,p in enumerate(T_):
        q=t-(t0+j*.055)
        if 0<=q<.45: d2('flare',p,r=2.6*k*(1-q/.45),k=.9*(1-q/.45),col=GLD); d2('sparks',p,q=min(.99,q/.45),r=1.7*k,seed=j)
def loose(t,c,k=1.,n=12,r0=9.,h=18.,sp=.5,size=.34):   # chains that hang in the air over everything and turn
    L=[]
    for j in range(12): a=j*2*pi/12+t*sp*.25*(1 if j%2 else -1); u=np.linspace(0,1,40); R_=r0*(1+.25*sin(j*2.))*(1-.30*u); z=h*(1-u)+(.5+.4*j%3); L.append(even(np.stack([c[0]+np.cos(a+u*1.9*(1 if j%2 else -1))*R_,c[1]+np.sin(a+u*1.9*(1 if j%2 else -1))*R_,c[2]+z+.5*np.sin(t*1.5+j+u*6)],1),40)[0])
    setm(CHM_,t=t,k=1.); CHA.set(L[:n],size*min(1,k*1.4),k)
def whips(t,L,size=.26,k=1.,hot=0.,show_=1.): setm(CHM_,t=t,hot=hot,k=1.); CHA.set([even(p,40)[0] for p in L],size*k,show_)
def chainbreak(t,t0,T_,v=10,k=1.): SGC.burst(t,t0,T_,v,11,.30*k,120); MSP_burst(t,t0,T_,v*1.3)
def MSP_burst(t,t0,p,v=14,g=9.,size=.055,life=1.1,floor=0.05):
    q=t-t0
    if 0<=q<life: u=MSP.u; a=u[:,0]*6.283; e=np.arccos(1-1.6*u[:,1]); d=np.stack([np.cos(a)*np.sin(e),np.sin(a)*np.sin(e),np.cos(e)],1); w=v*(.3+.9*u[:,2])*(1-math.exp(-q*3))/3; P_=np.array(p,float)+d*w[:,None]; P_[:,2]=np.maximum(floor,P_[:,2]-.5*g*q*q*(.3+u[:,3])); MSP.set(P_,size*(1-q/life)*(.4+u[:,4]))
def signs_(t,p,k=1.,r=3.6,n=7,size=.62): [SYM[i].set(t,(p[0]+cos(t*.55+i*2*pi/n)*r,p[1]+sin(t*.55+i*2*pi/n)*r,p[2]+.9*sin(t*1.1+i*1.9)),size*k,t*.8*(1 if i%2 else -1),1.2,.85*k,face=math.atan2(cam.location.x-p[0],-(cam.location.y-p[1]))) for i in range(n)]   # words of the law that follow him about
SPR=cast12.spear()
def hold(o,r,S='R',dl=(0,-1,.12),roll=0.,sc=1.,off=0.,wd=None):   # a thing in a fist. off: how far along it the hand is
    p=fist(r,S); q=r.matrix_world.to_3x3()@(r.pose.bones['armL.'+S].matrix@r.pose.bones['armL.'+S].bone.matrix_local.inverted()).to_3x3(); q.normalize(); d=(q@V(dl)).normalized() if wd is None else (RZ(r.rotation_euler.z).to_3x3()@V(wd)).normalized(); s=(q@V((1,0,0))); s=(s-d*(s@d)).normalized(); u=d.cross(s); k=sc*r.scale[0]; o.matrix_world=Matrix.Translation(p-d*off*k)@Matrix(((s.x,u.x,d.x),(s.y,u.y,d.y),(s.z,u.z,d.z))).to_4x4()@Matrix.Rotation(roll,4,'Z')@Matrix.Scale(k,4); o.hide_render=False; return p,d,p+d*(10.4-off)*k
def upright12(o,p,sc=1.,lean=(0,0),yaw=0.): o.matrix_world=Matrix.Translation(V(p))@RZ(yaw)@RX(lean[0])@RY(lean[1])@Matrix.Scale(sc,4); o.hide_render=False
def mal(t,v=None,x=0.,y=0.,z=0.,yaw=0.,sp=.50,fl=-.05,g=.9,lash=0.,spear=None,sym=0.,chains=1.,sayl=None,**f):
    """Malachor. spear: None, or how it is held: (dl, off)"""
    f={**dict(angry=.55,lit=1),**f}; r=ang(4,t,v,x,y,z,yaw,sp,fl,g,1.5,sayl=sayl,**f); goldeyes(1.); chains and fistchains(t,1.,lash)
    if spear: p,d,tip=hold(SPR,MAL,'R',(0,-1,0),0.,.80,spear[1],spear[0]); d2('glow',tip-d*2.6,r=3.4,k=.30,col=(1,.60,.18))
    sym and signs_(t,(x,y,z+5.2),sym,4.4); return r
SPU=((.05,-.05,1),-2.2); SPF=((.12,-1,.10),-.5); SPD=((.35,-.55,-.75),.5)   # upright beside him, pointed at somebody, lowered. in his own frame: -y is where he looks
# ================================================================ the Fallen Angel
GSN=[Snap('GhostFallen%d'%i,FW,(1,.56,.14) if i%2==0 else (.10,.05,.02),1.8 if i%2==0 else .9) for i in range(4)]
def fw(t,v='stand',x=0.,y=0.,z=0.,yaw=0.,grow=1.,marks=7.,wing=1.,sp=.9,fl=.05,g=1.,am=.9,lag=0.,pitch=None,roll=0.,wind=.3,sayl=None,amp=.9,beat=1.5,arm=.6,lev=0.,glow=1.,ruffle=1.,**f):
    """the boy with the night over him. grow: how much of the armour has come, marks 0..7: groups of runes that burn, wing: how much of the wings is there"""
    pose(FW,alive(v,t,FW,am)); z=z+lev+(.18*sin(t*1.6) if lev else 0); put(FW,x,y,z,yaw=yaw) if pitch is None else body(FW,x,y,z,yaw=yaw,pitch=pitch,roll=roll,sc=1.)
    for S,s in(('L',1),('R',-1)): P(FW,'tail.'+S,.10+.30*wind+.16*wind*sin(t*6.1+s),.04*s+.12*wind*sin(t*4.3+s)); P(FW,'tip.'+S,.12+.36*wind+.24*wind*sin(t*7.7+s))
    f={**dict(angry=.35),**f}; say(FW,t,sayl,amp=amp,**f) if sayl else face(FW,t,**f); setm(FWK,k=arm,al=1.,e=3.); [setm(m,grow=grow) for m in FWG]
    for i,I in enumerate(FWR): q=min(1.,max(0.,marks-i)); fl_=math.exp(-max(0,marks-i-.3)*2.2)*(1 if marks>i else 0)*(1 if marks<7 else 0); I.default_value=(.06+(1.0+.16*sin(t*3+i))*q+2.2*fl_)*glow
    bpy.context.view_layer.update(); goldeyes(glow)
    if wing>.01: WNT.set(FW,t,min(1.05,sp),fl+.085*(.35+sp)*sin(t*beat),lag+.12*cos(t*beat),g,1.1,ruffle,wing)
    return FW
def wingdust(t,k=1.,grow=1.,size=.050,flow=1.):   # gold that runs between the feathers and off their ends; while they grow, it is what they are made of
    u=MWG.u; n=len(WNT.p); i=(u[:,0]*n).astype(int)%n; G=WNT.G[i]; f=(u[:,1]+t*(.35+.5*u[:,2])*flow)%1; a,b=WNT.root[i],WNT.p[i]; o=np.array(FW.matrix_world@V((0,.6,3.6))); th=u[:,3]*6.28+t*2.6+f*5; R_=(1-f)*(5.5+5*u[:,4]); src=np.stack([o[0]+np.cos(th)*R_,o[1]+.8+np.sin(th*1.0)*R_*.35,o[2]-1.5+R_*.35+np.sin(th)*R_*.75],1); on=(a+(b-a)*(f*1.15)[:,None])+(u[:,[4,5,3]]-.5)*.9; gs=G*G*(3-2*G); p=src+(on-src)*np.clip(gs*1.0+f*(1-gs),0,1)[:,None]; MWG.set(p,size*k*(.35+u[:,5])*np.clip(np.sin(np.pi*f),.0,1)**.5*(1+.9*(1-gs)*(grow>.02)))
def nightaura(t,k=1.,sc=1.,b=3,r=None,flames=1.,back=True):   # layered: black outside, a rim of gold, and lightning that has nowhere to go
    p=(r or FW).location; c=(p.x,p.y,p.z); AVG.set(t*.8,(p.x,p.y,p.z-.15),1.14*sc,k,.50*k); k>.3 and AG.set(t,(p.x,p.y,p.z),.98*sc,.9*k,.26*k); flames and behind(TNA,t,(p.x,p.y,p.z),2.6*sc,7.6*sc,1.0*k*flames); flames and behind(TNB,t*.8,(p.x,p.y,p.z-.1),3.4*sc,9.5*sc,.95*k*flames); b and garcs(t,(p.x,p.y,p.z+.5),1.8*sc,6.2*sc,int(b*k+.5),.055); MGO.rise(t,c,5.*sc,11*sc,.045,.42,k); MNT.rise(t,c,5.5*sc,12*sc,.10,.35,k); d2('glow',(p.x,p.y,p.z+3.2),r=6.5*sc,k=.22*k,col=(1,.56,.16)); d2('warp',(p.x,p.y,p.z+3.4),kind='heat',r=8*sc,k=.6*k)
def nightribbons(t,c,k=1.,r=4.,h=13.,n=6,tw=5.5,w=.42,sp=1.6,up=0.):   # dark ribbons with a burning hem, a double screw round whatever stands in it
    q=np.linspace(0,1,40); ca=math.atan2(cam.location.y-c[1],cam.location.x-c[0]); f=lambda j,ph_,rr:np.stack([c[0]+np.cos(j*2*pi/n+q*tw-t*sp+ph_)*rr*(1.15-.45*q+.25*np.sin(q*9+t*2+j)),c[1]+np.sin(j*2*pi/n+q*tw-t*sp+ph_)*rr*(1.15-.45*q+.25*np.sin(q*9+t*2+j)),c[2]+up+q*h*k+.3*np.sin(q*13+j+t*4)*q],1)
    th=lambda j,ph_:1-.72*ss2(np.cos(j*2*pi/n+q*tw-t*sp+ph_-ca),.25,.85); env=np.sin(pi*np.clip(q*.94+.04,0,1))**.7; RNG_.set([f(j,0,r) for j in range(n)],np.stack([w*k*env*th(j,0) for j in range(n)]),t=t); RNT.set([f(j,.5,r*1.18) for j in range(n)],np.stack([.10*k*env*th(j,.5) for j in range(n)]),t=t)
def coil(t,k=1.,w=.17,n=4,r=None): streams(t,r or FW,k,n,RNC,w)
def gather12(t,c,k=1.,r=13.,size=.05,sp=.55):   # light that comes from everywhere to one place
    u=MPL.u; f=(u[:,0]+t*sp*(.6+.7*u[:,1]))%1; e=f**1.6; a=u[:,2]*6.283+f*3.2; z=(u[:,3]-.35)*1.5; R_=r*(1-e)*(.35+.65*u[:,4]); MPL.set(np.stack([c[0]+np.cos(a)*R_,c[1]+np.sin(a)*R_,np.maximum(.05,c[2]+z*R_*.75)],1),size*k*(.4+u[:,5])*np.minimum(1,np.minimum(f,1-f)*8))
def blacksmoke(t,c,k=1.,r=3.4,h=10.,al=1.):   # it climbs in a spiral and its edges glow
    ba=math.atan2(cam.location.y-c[1],cam.location.x-c[0]); i=np.arange(26); z=(i*.37+t*.20)%1; a=i*2.4+t*1.5+z*3; PK.set([(c[0]+r*(1+.5*z_)*cos(a_),c[1]+r*(1+.5*z_)*sin(a_),c[2]+.3+h*z_*k) for z_,a_ in zip(z,a)],[(.7+1.1*((j*.31)%1))*al*min(1,k)*(1-.90*ss(cos(a_-ba),-.3,.3)) for j,a_ in zip(i,a)],[.42+.5*z_ for z_ in z],((.006,.005,.006),(.030,.020,.016),(.62,.27,.055)))
def sigil(t,c,r,k=1.,n=3): [FLS[i].set(t,V(c)+V((0,0,.10+.05*i)),r*(1+.55*i)*ez(0,1,k),t*(.30-.17*i)*(1 if i%2==0 else -1),1.4,.62*min(1,k*1.3)*(1-.22*i),flat=True) for i in range(n)]   # his circle on the ground
def backring(t,p,r,k=1.,yaw=0.,i0=3,S_=None): # the formation behind the wings
    y=V((-sin(yaw),cos(yaw),0)); FLS[i0].set(t,V(p)+y*1.5,r*ez(0,1,k),t*.14,1.4,.95*min(1,k),face=yaw); SOR[0].set(t,V(p)+y*2.4,r*1.36*ez(0,1,k),-t*.10,1.2,.45*min(1,k),face=yaw); SRG[0].set(t,V(p)+y*3.2,r*1.75*ez(0,1,k),t*.07,1.2,.5*min(1,k),face=yaw); d2('glow',p,r=r*1.25,k=.16*k,col=(1,.56,.16)); d2('warp',p,kind='ring',r=r*1.5,k=.22*k)
def pillar(t,c,k=1.,w=3.,h=420.,rings_=5,al=1.):   # night with a skin of gold, straight up through the roof of the world
    c=V(c); BNK.set(t,(c.x,c.y,c.z-.5),(w*1.25,w*1.25,h*k),.95*al); BG.set(t*1.2,(c.x,c.y,c.z-.5),(w*.62,w*.62,h*k),.50*al); [RGD[i].set(t,(c.x,c.y,c.z+((t*26+i*17)%85)),w*(2.1+.5*sin(t*3+i)),.75*al*k) for i in range(rings_)]; d2('glow',(c.x,c.y,c.z+6),r=w*6.5,k=.42*al*k,col=(1,.60,.18)); d2('rays',(c.x,c.y,c.z+4),r=w*9,k=.42*al*k,col=(1,.72,.30)); nightribbons(t,(c.x,c.y,c.z),k,w*1.55,34.,6,9.,.60,2.6); TNC.set(t,np.stack([c.x+np.cos(TNC.r[:,0]*6.283)*w*(1.15+.35*TNC.r[:,1]),c.y+np.sin(TNC.r[:,0]*6.283)*w*(1.15+.35*TNC.r[:,1]),0*TNC.r[:,0]+c.z-.2],1),(2.4+4.4*TNC.r[:,5])*k,w*.36*(.7+.6*TNC.r[:,4]),al=.92*al)
def skybeams(t,k=1.,n=7,c=(0,0),r=150.,al=.55):   # where the clouds have let go, light comes down
    for i in range(n): a=pi/2+(i-(n-1)/2)*.42; R_=r*(1+.35*sin(i*2.3)); q=min(1,max(0,k*1.6-.1*i)); p=(c[0]+cos(a)*R_,c[1]+sin(a)*R_,-30); q>.01 and BSK[i].set(t*.25+i,p,(7+3.5*sin(i*1.7),)*2+(460,),al*q*(.8+.2*sin(t*1.3+i)),(.10*sin(i*2.),.12*cos(i*1.3),0)); q>.01 and d2('glow',(p[0],p[1],6),r=30,k=.20*q,col=(1,.60,.20))
def horizon(t,t0,c=(0,0,0),k=1.,n=3,r=420.,life=2.6):   # rings that go over the edge of the world
    for i in range(n): q=(t-t0-.22*i)/life; 0<q<1 and RGD[i].set(t,(c[0],c[1],c[2]+6*i),(r*(1-(1-q)**2)+2,)*2+(14*(1+2*q),),.9*k*(1-q)**.7)
    rings10(t,t0,(c[0],c[1],c[2]),150*k,3,.18,life*.8,.9*k,False)
def court_(t,a='yard',b=None,k=0,**q):   # the round floor, and everything that looks down on it
    battle_(t,a,b,k,**{**dict(amb=.75,glyph=.55,rune=.5,bolt=.7),**q}); ash(t,(cam.location.x*.4,cam.location.y*.4,0),18,.7)
def dustring(t,t0,c,r=16.,k=1.,P_=None,n=26): (P_ or PU).blast(t,t0,c,r,1.5,.9,n,k,((.055,.036,.034),(.15,.10,.088),(.42,.26,.17)))
def goldblow(t,t0,p,k=1.,r=5.,floor=True):   # where two of them touch: white, gold, ring, dust, stones
    hit(t,t0,p,GLD,r,k,(1,1,1)); shock(R2,t,t0,(p[0],p[1],.25),r*4.2,.75); shock(R3,t,t0+.05,tuple(p),r*2.4,.5,(pi/2,0,0)); floor and dustring(t,t0,(p[0],p[1],.2),r*3.,k); S2.burst(t,t0,(p[0],p[1],.3),9*k,16,.24,60); MSP_burst(t,t0,p,17*k)
def eyes(r,col,k=1,streak=1): [d2('flare',at(r,'head',(s*.27,-.70,4.61)),r=.62*r.scale[0]*k,col=col,k=.75*k,streak=streak) for s in(-1,1)]
def eyesign(t,k=1.,r=None,big=.093):   # what is written in his pupils
    r=r or KA; m=r.matrix_world@(r.pose.bones['head'].matrix@r.pose.bones['head'].bone.matrix_local.inverted())
    for i,s in enumerate((-1,1)): o=PUP[i].o; PUP[i].set(t,(0,0,0),big,0,1.4,k); o.rotation_mode='QUATERNION'; o.matrix_world=m@Matrix.Translation((s*.27,-.665,4.605))@RY(t*.5*s)@Matrix.Scale(big,4)
JSP=Copies('SpearsOfJudgment',_lb((1,.58,.13),'jsp12'),16)
def volley(t,P_,D_,sc=1.4,k=1.,trail=True):   # spears of light: where they are, where they point
    JSP.set(P_,D_,sc*k,t*4)
    for p,d in zip(P_,np.broadcast_to(np.asarray(D_,float),np.asarray(P_).shape)):
        d=V(d).normalized(); p=V(p); d2('glow',p,r=1.7*sc*k,k=.34*k,col=GLD); trail and d2('trail',tuple(p+d*3*sc),tuple(p-d*7*sc),w=.55*sc*k,col=(1,.66,.22),k=.8*k)
def wave12(t,p,d,R_=7.,al=1.,h=.9):   # a blade of his fire, as wide as the courtyard: gold in front, night behind it
    p=V(p); d=V(d).normalized(); s=d.cross(V((0,0,1))).normalized(); up=V((0,0,1))
    for i,(dz,off,rr,w) in enumerate(((0,.5,1.06,.62),(0,0,1.,.46),(.9*h,.35,.94,.5),(.9*h,-.15,.88,.34),(-.9*h,.7,.9,.5),(-.9*h,.2,.84,.34))): q=p-d*(R_*.9+off*R_*.25)+up*dz*R_*.18; CRN[i].set(t,q,d,(s+up*(.16*(i//2-1)*-1)).normalized(),R_*rr,-1.12,1.12,w,al)
    d2('glow',p,r=R_*1.1,k=.5*al,col=(1,.58,.16)); d2('warp',p,kind='ring',r=R_*1.3,k=.6*al); [d2('trail',tuple(p+s*R_*a*.8-d*R_*.5*a*a),tuple(p+s*R_*a*.9-d*R_*(1.4+.5*a*a)),w=.5*al,col=(1,.66,.22),k=.7*al) for a in(-.8,-.4,0,.4,.8)]; q=np.linspace(0,1,40); RNH.set([[tuple(p+s*R_*(a+.10*sin(x*6+t*9+i))-d*R_*(.3+1.9*x)+up*(.5*sin(x*7+t*11+i*2)+.9)) for x in q] for i,a in enumerate(np.linspace(-.75,.75,8))],.42*al*(1-q)[None],t=t)
def wall12(t,c,yaw,r=8.,k=1.,brk=0.,th=-9.):   # Malachor's answer: a gate of the law, shut
    c=V(c); n=V((sin(yaw),-cos(yaw),0)); JDG[1].set(t,c,r*ez(0,1,k),t*.5,1.5,min(1,k)*(1-brk),face=yaw); JDG[2].set(t,c-n*1.1,r*1.45*ez(0,1,k),-t*.3,1.4,.7*min(1,k)*(1-brk),face=yaw); DWG.set(t,c-n*r*.9-V((0,0,c.z)),(r*1.15,r*1.15,r*1.7),.34*k*(1-brk)); [h.set(t,(c.x-n.x*r*.75,c.y-n.y*r*.75,c.z*.55),0. if i==0 else i*2.094,r*.98,k,(.4*sin(i*3),.5),th,brk,.8) for i,h in enumerate(HXA)]; d2('glow',c,r=r*1.5,k=.28*k*(1-brk),col=(1,.72,.30)); d2('warp',c,kind='ring',r=r*1.3,k=.35*k)
def portal12(t,c,r,k=1.,sp=1.):   # the sky, opened like a lid: a wheel of writing with morning behind it
    c=V(c); JDG[0].set(t,c,r*1.0*ez(0,1,k),t*.22*sp,1.5,min(1,k*1.2),flat=True); GRD[0].set(t,c+V((0,0,r*.10)),r*1.5*ez(0,1,k),-t*.13*sp,1.4,.75*min(1,k),flat=True); FRA[4].set(t,c-V((0,0,r*.08)),r*.58*ez(0,1,k),-t*.5*sp,1.5,min(1,k),flat=True); OWG.set(t*.5,c+V((0,0,r*.1)),(r*.40*k,r*.40*k,r*.10*k),.55*k); [RGD[3+i].set(t,c-V((0,0,r*(.06+.10*i))),(r*(1.08+.30*i)*k,)*2+(r*.12,),.40*k) for i in(0,1)]; d2('glow',c,r=r*1.7,k=.42*k,col=(1,.74,.32)); d2('rays',c,r=r*2.6,k=.55*k,col=(1,.80,.42)); d2('warp',c,kind='swirl',r=r*1.9,k=.35*k)
HOSTU=np.random.default_rng(12).random((400,6))
def legion(t,c,k=1.,n=260,r=40.,fall=0.,yaw=0.,rows=True,sc=1.5,beat=7.):   # a wedge of them, every one with his own wings
    u=HOSTU[:n]; i=np.arange(n); row=np.floor(np.sqrt(i)); pos=(i-row*row)-row; x=pos*3.2+(u[:,0]-.5)*1.1; y=row*4.2+(u[:,1]-.5)*1.4; z=row*1.5*.8+(u[:,2]-.5)*2.4+.8*np.sin(t*(1.1+u[:,3])+u[:,4]*9); cs,sn=cos(yaw),sin(yaw); k_=r/40; P_=np.stack([c[0]+(x*cs-y*sn)*k_,c[1]+(x*sn+y*cs)*k_,c[2]+z*k_-fall],1); m=row>=1; FLK.set(t,P_[m],np.broadcast_to(np.array([sn,-cs,0.]),P_.shape)[m],sc*k_*(.85+.3*u[m,5])*k,beat,.35)
WGU=[cast12.cast5.Wings('WGu%d'%i,cast5.feather('f_gu%d'%i,(.96,.95,.92),(1,.84,.50),(1,.74,.24),.16),300+i,.0,(.42,.68,3.6),1.12,.25) for i in range(5)]
LNC=[]
for _i in range(5): _o=cast12.static_(cast12.lance(),'Lance%d'%_i); LNC.append(_o)
GPO=(B(t=(.10,0,0),h=(-.10,0,0),l=(.30,.35,0),r=(1.25,.35,0),el=.5,er=1.0,a=(.25,.08),b=(-.15,.08),ka=.35,kb=.5),B(t=(.16,0,.12),h=(-.14,0,-.1),l=(.8,.2,0),r=(1.0,.5,0),el=1.,er=1.2,a=(.35,.10),b=(-.10,.10),ka=.5,kb=.4),B(t=(.05,0,-.1),h=(-.02,0,.1),l=(.45,.5,0),r=(1.35,.2,0),el=.7,er=.9,a=(.10,.08),b=(-.30,.08),ka=.3,kb=.7))
GSH=B(t=(-.14,0,0),h=(-.20,0,0),l=(1.35,.35,0),r=(1.55,.60,0),el=1.2,er=1.1,a=(.35,.12),b=(-.30,.12),ka=.5,kb=.5,z=-.1)   # the light comes, and his arm is up before he knows it
def soldier12(i,t,x,y,z=0.,yaw=0.,v=None,sp=.85,fl=.05,lanc=True,dl=(0,-.35,1),pitch=None,**f):
    r=GU[i]; v=GPO[i%3] if v is None else v; tt=t+i*1.37; pose(r,alive(v,tt,r,1.2)); z=z+(.35*sin(tt*1.5) if z>1 else 0); put(r,x,y,z,yaw=yaw,sc=r['sc']) if pitch is None else body(r,x,y,z,yaw=yaw,pitch=pitch,sc=r['sc']); face(r,t,**{**dict(angry=.5),**f}); bpy.context.view_layer.update(); WGU[i].set(r,t,sp,fl+.20*sin(tt*(4.2+.5*(i%3))) if z>1 else fl,.12*cos(tt*4.2),.10,1.2); lanc and hold(LNC[i],r,'R',(0,-1,0),0.,.86,0.,dl); return r
# ================================================================ rooms
def fort_(t,a='king9',b=None,k=0,door=0.,gold=0.,**q):   # the throne hall of the abyss; gold: what comes in from outside
    hall_10(t,a,b,k,door=door,**{**dict(lit=.9,lr=90),**q}); m=MV['beyond']; N_=m.node_tree.nodes; setm(m,a=mix((.12,.004,.006),(.55,.22,.03),gold),b=mix((1,.115,.022),(1,.78,.36),gold))
def sky12(t,a='thr12',b=None,k=0,lit_=0.,sh=.16,win=1.):
    show('throne'); mood(t,a,b,k); setm(MV['shaft2'],t=t,al=sh); setm(MV['glass12'],t=t,e=win)
def seven12(t,k,each=None,big=1.):   # over the throne, and then off the wall
    for i,(k_,p,R_) in enumerate(MV['sym']):
        q=each[i] if each else k
        if q>.01: SEV[k_].set(t,V(p)-V((0,1.2+1.5*q,0)),R_*(1.0+.35*q)*big,t*.25*(1 if i%2 else -1),1.5,q,.0); d2('glow',p,r=R_*2.2,k=.34*q,col=(1,.74,.32)); d2('flare',p,r=R_*.8*q,k=.35*q,col=G_)
# ================================================================ what he remembers (the same two evenings as in Episode 6)
FP=(-2.9,4.6); SP=(2.9,4.6); YF=.92; YS=-.92; SVD=DEFP[0].copy(); SVD[5]+=.45; FZ=2.2; SS8=(0.,9.,0.)
def pair(t,fv=None,sv=None,yf=YF,ys=YS,ssay=None,ff={},sf={},sp=.30): fa(t,fv if fv is not None else B(t=(-.02,0,0),h=(0,0,-.45),l=(.10,.20,0),r=(.12,.20,0),el=.30,er=.35,a=(.04,.07),b=(-.04,.07)),*FP,0,yf,sp,-.42,.12,**ff); ang(0,t,sv if sv is not None else SVD,*SP,0,ys,sp,-.42,.10,sayl=ssay,**sf)
def memory(t,q,d,k=.30):   # a memory has soft edges and comes in with a breath of light
    d2('vignette',k=.75); d2('grade',mode='drain',k=k); d2('flash',k=max(0,1-q/.30)*.9,col=(1,.95,.84)); q>d-.22 and d2('flash',k=min(1,(q-d+.22)/.22)*.8,col=(1,.95,.84)); d2('warp',(cam.location+cam.matrix_world.to_3x3()@V((0,0,-12))),kind='ring',r=3.+9*min(1,q/d),k=.28*(1-q/d))

def fwghost(t,f,n=3,dt=.045,al=.6):   # where he was a moment ago. f(time) puts the Fallen there
    for i in range(n): f(t-dt*(i+1)); bpy.context.view_layer.update(); GSN[i].take(al*(1-i/n))
def he(t,v='stand',x=0.,y=0.,z=0.,yaw=0.,am=.8,arm=.7,sayl=None,amp=.9,eye=1.,**f):   # the boy, his eyes gold since he remembered
    w=f.pop('wind',.15); me(t,v,x,y,z,yaw,am,wind=w,**f); sayl and say(KA,t,sayl,amp=amp,**{k:q for k,q in f.items() if k not in('pitch','roll','sc')}); arm10(t,arm,1.,1.1); goldeyes(eye); return KA
