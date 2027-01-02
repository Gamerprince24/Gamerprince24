# The light of Episode 8: two gates, three skies, two armies. Run inside film13.py.
#       horizon        middle         top             nebula       nk  star  e    sun dir          power colour
MD.update(
eld0=((.58,.56,.44),(.25,.36,.38),(.10,.19,.27),(.8,.9,.7),.2,0.,1.05,(.80,.20,.55),2.9,(1,.86,.64)),
eldw=((.46,.28,.22),(.22,.16,.19),(.085,.075,.12),(1,.4,.3),.3,0.,1.05,(.85,.25,.40),2.2,(1,.74,.50)),
fld=((.44,.25,.17),(.19,.14,.145),(.08,.07,.095),(1,.5,.25),.4,0.,1.10,(.85,.25,.50),2.7,(1,.80,.57)),
fldh=((.50,.14,.085),(.19,.065,.070),(.060,.035,.055),(1,.2,.1),.5,0.,1.05,(.85,.25,.50),2.0,(1,.62,.44)),
fldg=((.58,.43,.26),(.25,.215,.20),(.105,.12,.17),(1,.78,.42),.5,0.,1.15,(.70,.15,.35),2.5,(1,.92,.78)),
hush13=((.26,.14,.10),(.11,.075,.080),(.045,.038,.055),(1,.5,.3),.4,0.,1.0,(.90,.20,.50),1.3,(1,.78,.58)),
div13=((.64,.50,.32),(.30,.25,.22),(.12,.12,.15),(1,.8,.5),.4,0.,1.10,(.62,.10,.25),3.2,(1,.88,.66)),
road0=((.44,.34,.24),(.20,.20,.18),(.085,.095,.10),(.8,.6,.4),.3,0.,1.05,(.85,.20,.60),2.5,(1,.82,.60)),
roadg=((.62,.44,.22),(.26,.22,.15),(.10,.095,.08),(1,.7,.3),.3,0.,1.10,(.80,.15,.45),3.0,(1,.86,.58)))
show_=show
def show(*names):   # the sky, the gates and the floating land belong to three places
    show_(*names)
    for k in names:
        for o in SETS.get(k,()): o.hide_render=False
NYC=(.56,.13,1); HGL=dict(k=(1,.86,.64),r=(1,.70,.34)); HEL=dict(k=(1,.62,.46),r=(1,.16,.06)); VIL_=dict(k=(.95,.74,.92),r=(.60,.18,1)); gz=lambda x,y:float(world13.fh(x,y)); rz_=lambda x,y:float(world13.rh(x,y)); GP,DP,HG=world13.GP,world13.DP,world13.HG; EA,WE=pi/2,-pi/2   # yaw: who looks along +x, who along -x
TVI=Tongues('FireViolet',48,((.60,.14,1),(.10,.030,.24),(.018,.008,.040)),1.5); THE=Tongues('FireGate',60,REDF,2.0); TAR=Tongues('FireField',90,REDF,2.0)
MVI=Motes('MViolet',300,(.60,.18,1),5); MGT=Motes('MGateG',900,(1,.74,.34),4.); MHT=Motes('MGateR',700,(1,.22,.05),4.)
RWT=Ribbon('TrailWings13',48,18,(1,.60,.18),1.8,0,(1,.92,.72)); RBG=Ribbon('SkyBoltG',10,18,(1,.66,.24),3.0,0); RBR=Ribbon('SkyBoltR',10,18,(1,.10,.05),3.0,0,(1,.72,.55)); RVT=Ribbon('TrailViolet',16,30,(.52,.12,1),2.,0,(.92,.72,1)); RWR=Ribbon('TrailRed13',24,26,(1,.12,.03),2.2,0,(1,.66,.36))
DSC=[Seal('SDescent%d'%i,sg+'descent.png',(1,.44,.07),1.4) for i in range(4)]; RKS13=[Seal('SRanks%d'%i,sg+'ranks.png',(1,.44,.07),1.5) for i in range(4)]; HRD=[Seal('SHorde%d'%i,sg+'horde.png',(1,.060,.018),1.7) for i in range(4)]; [setm(q.m,core=(1,.86,.55)) for q in(*DSC,*RKS13)]; [setm(q.m,core=(1,.45,.16)) for q in HRD]; VSL=[Seal('SViolet%d'%i,sg+'horde.png',(.50,.10,1),1.7) for i in range(2)]; [setm(q.m,core=(.88,.66,1)) for q in VSL]
def _shaft(i):   # dust in the light: soft at the rim, streaked along its length, gone before it ends
    s=Solid('Shaft13_%d'%i,'tube',(1,.66,.28),(1,.90,.66),.8)
    def fn(): r=X.nt.nodes.new('ShaderNodeTexCoord'); q=X.nt.nodes.new('ShaderNodeSeparateXYZ'); X.nt.links.new(r.outputs['Object'],q.inputs[0]); x,y,z=[X(o) for o in q.outputs]; t=_val('t'); n=_noise(_v(x*3.2,y*3.2,z*.9-t*.3),1.5,4,.4); n2=_noise(_v(x*9,y*9,z*.5),1.3,2); return ((1-_facing(.5))**2.2)*(.35+n*.6+n2.step(.45,.7)*.5)*z.step(.0,.06)*(1-z.step(.72,.98)*.75)*_val('al',1.),_mixc(n,_rgb('a',(1,.58,.22)),_rgb('b',(1,.84,.58))),_val('e',.85)
    s.m=energy('Shaft13m_%d'%i,fn); s.o.data.materials.clear(); s.o.data.materials.append(s.m); s.o.data.polygons.foreach_set('material_index',[0]*len(s.o.data.polygons)); return s
BGM=Solid('BeamGate','tube',(1,.60,.16),(1,.97,.86),1.9); BGO=Solid('BeamGateOut','tube',(1,.40,.06),(1,.78,.36),1.3); BRM=Solid('BeamHell','tube',(1,.07,.015),(1,.62,.30),1.9); BRO=Solid('BeamHellOut','tube',(.60,.01,.02),(1,.16,.05),1.3); XGB=[Solid('BeamSky%d'%i,'tube',(1,.62,.20) if i%2 else (1,.08,.02),(1,.95,.8) if i%2 else (1,.55,.3),1.8) for i in range(6)]; DSH=Solid('DomeShield','dome',(1,.60,.18),(1,.93,.72),1.3); DBL=Solid('DomeBlast','dome',(1,.34,.05),(1,.84,.48),1.7); DBR=Solid('DomeBlastR','dome',(1,.07,.015),(1,.42,.12),1.7); OBL=Solid('OrbBlast','orb',(1,.66,.24),(1,1,.94),2.2); SHF=[_shaft(i) for i in range(6)]; RGB=[Solid('Ring13_%d'%i,'ring',((1,.50,.10),(1,.10,.025),(1,.72,.30))[i%3],(1,.95,.8),1.6) for i in range(6)]; RGV=Solid('RingViolet13','ring',(.46,.09,1),(.90,.70,1),1.6)
SFR=Shards('ShardsDivine',24,mat('sh_div13',(1,.84,.52),.15,metal=.4,emit=1.3),False); NXW=cast13.Shadow('WingsShadow',5); AVN=Aura('AuraNyx',(.055,.018,.13),(.62,.20,1),1.3,2.2,9.)
WGH=[cast5.Wings('WHeav%d'%i,cast5.feather('f_heav%d'%i,(.70,.70,.73),(.80,.60,.34),(1,.72,.24),.05),330+i,.0,(.42,.68,3.6),(1.18,1.1,1.0,1.1,1.35)[i],.25) for i in range(5)]
FLH=Flock('HostHeaven13',1500,(.60,.50,.34),(.78,.66,.44)); FLD=Flock('HostHell13',700,(.022,.010,.012),(.060,.012,.012))
# ================================================================ the sky
def flash13(t,every=.95,k=1.): i=int(t//every); q=t-i*every-.15*random.Random(i).random(); return k*(0 if q<0 else math.exp(-q*9)+.55*math.exp(-((q-.16)/.035)**2))
def sky_(t,k=1.,op=1.,crk=0.,gk=1.,hk=1.,gr=1.05,hr=1.05,dark=.55,day=0.,e=1.,fl=None,tc=None):
    fl=flash13(t,k=k) if fl is None else fl; tc=t if tc is None else tc
    for m in(MV['sky13'],MV['river13']): setm(m,t=tc,op=op,crk=crk,gk=gk,hk=hk,gr=gr,hr=hr,dark=dark,day=day,e=e,fl=fl)
    setm(MV['river13'],tw=t); setm(MV['cld13'],fl=fl)
def gates_(t,kg=1.,kh=1.,rg=56.,rh=52.,e=1.,glow=1.):
    for (obs,m1,m2),k,r,p,c in((MV['gate13'][0],kg,rg,GP,(1,.74,.36)),(MV['gate13'][1],kh,rh,DP,(1,.12,.04))):
        for o in obs: o.scale=(max(.01,r*k),)*3; o.hide_render=o.hide_render or k<=.02
        setm(m1,t=t,e=e*.9,al=1.); setm(m2,t=t,e=e*.9,al=min(1,k*1.5)); k>.05 and glow and d2('glow',p,r=r*2.1*k,k=.20*glow*k,col=c)
def groundgate(t,r=21.,k=1.,e=1.):
    for o in MV['gateground']: o.scale=(max(.01,r*k),)*3; o.hide_render=o.hide_render or k<=.02
    if k>.02: a=THE.r[:,0]*6.283; THE.set(t,np.stack([HG.x-2+2*np.cos(a*3),HG.y+np.cos(a)*r*1.02*k,HG.z+14+np.sin(a)*r*1.02*k],1),(3.5+5.*THE.r[:,1])*k,1.25*k,al=.9); d2('glow',HG+V((0,0,14)),r=r*1.7*k,k=.32*k*e,col=(1,.13,.04)); d2('warp',HG+V((0,0,14)),kind='heat',r=r*1.2*k,k=.9*k)
def _jag(a,b,g,n=18,j=.16): a,b=np.array(a,float),np.array(b,float); x=np.linspace(0,1,n); L=np.linalg.norm(b-a); o=np.cumsum(np.array([[g.gauss(0,1) for _ in range(3)] for _ in range(n)]),0); o-=x[:,None]*o[-1]; return a+(b-a)*x[:,None]+o*L*j/n**.5
def skybolts(t,k=1.,n=5,gold=True,red=True,sp=1.):   # lightning that crawls over the clouds from gate to gate
    n=5
    for R_,c,r,on,s0 in((RBG,GP,56,gold,1),(RBR,DP,52,red,7)):
        if not on: continue
        P_=[];W_=[]
        for i in range(n):
            T_=.42+.1*i; j=int(t*sp/T_+i*.37); q=(t*sp/T_+i*.37)%1; g=random.Random(j*13+i*5+s0); a=g.uniform(0,6.28); R2_=r*g.uniform(1.5,3.0); p0=V(c)+V((cos(a)*r*.95,-16,sin(a)*r*.95)); p1=V(c)+V((cos(a+.5)*R2_,-10+g.uniform(-30,10),sin(a+.5)*R2_*.8)); p1.z=max(34,p1.z); A=_jag(p0,p1,g,18,.20); P_.append(A); m=g.randrange(5,11); P_.append(_jag(A[m],A[m]+np.array([g.uniform(-40,40),0,-g.uniform(16,44)]),g,18,.22)); w=k*(1-q)**1.4*(.9 if int(t*30)%3 else .45); W_+=[np.linspace(1.,.35,18)*w,np.linspace(.6,.12,18)*w]
        R_.set(P_,np.array(W_),t=t)
def shafts13(t,k=1.,c=None,tg=(-34,-3,0),w=7.,sp=42.):   # light with dust in it, leaning out of the gate
    c=V(c or GP)
    for i in range(6): b=V(tg)+V((sp*(i-2.5)*.42,sp*.35*sin(i*2.1+t*.11),0)); a=c+V((9*cos(i*1.05),0,9*sin(i*1.05))); d=(b-a); k>.01 and SHF[i].set(t*.18+i*3,a,(w*(.5+.28*(i%3)),)*2+(d.length*1.05,),.34*k*(.75+.25*sin(t*.9+i)),d.to_track_quat('Z','Y').to_euler())
def isles13(t,k=1.,tc=None):   # the ground that the gates have torn loose
    tc=t if tc is None else tc
    for o,p,i in MV['isl13']: o.location=p+V((1.6*sin(tc*.21+i),1.2*cos(tc*.17+i*2),2.4*sin(tc*.33+i*1.7)-(1-k)*(p.z+14))); o.rotation_euler=(.10*sin(tc*.19+i),.10*cos(tc*.23+i*1.3),i*1.7+tc*.03*(1 if i%2 else -1))
# ================================================================ who comes out of it
def pour(t,t0=0.,k=1.,kh=1.,nh=1500,nd=700,sp=.055,tg=(-40,10,46)):   # rivers of them, out of each gate and down over the land
    for F,c,n,g_,s in((FLH,GP,nh,tg,1.25),(FLD,DP,nd,(70,20,40),1.75)):
        kk=k if F is FLH else kh
        if kk<=0: continue
        u=F.u[:n]; f=(u[:,0]+t*sp*(.75+.5*u[:,1]))%1; on=f<(t-t0)*sp*2.2 if t0 else f<2; lane=(u[:,2]*6).astype(int); a=lane*1.047+f*2.2; c=np.array(c); g_=np.array(g_,float); R_=8+62*f**.8+6*u[:,3]; x=c+(g_-c)*(f**1.15)[:,None]; off=np.stack([np.cos(a)*R_,(u[:,4]-.5)*26,np.sin(a)*R_*.62],1); p=x+off; p[:,2]=np.maximum(p[:,2],9+12*u[:,5]); d=(g_-c)[None]+np.stack([-np.sin(a)*60,0*a,np.cos(a)*30],1); m=on&(f>.01); F.set(t,p[m],d[m],s*(.7+.6*u[m,6])*kk,8. if F is FLH else 5.,.5)
    u=MGT.u; f=(u[:,0]+t*.10*(.6+u[:,1]))%1; a=u[:,2]*6.283+f*2; k>0 and MGT.set(np.array(GP)+np.stack([np.cos(a)*(20+70*f),-170*f*(.5+u[:,3]),np.sin(a)*(20+60*f)-120*f*f],1),.55*(.3+u[:,4])*np.sin(pi*f)*k); u=MHT.u; f=(u[:,0]+t*.10*(.6+u[:,1]))%1; a=u[:,2]*6.283+f*2; kh>0 and MHT.set(np.array(DP)+np.stack([np.cos(a)*(20+70*f),-170*f*(.5+u[:,3]),np.sin(a)*(20+60*f)-60*f*f],1),.55*(.3+u[:,4])*np.sin(pi*f)*kh)
def wingtrails(t,P_,D_,L=26.,w=.30,al=1.,R_=None):   # gold left in the air behind whoever flies
    R_=R_ or RWT; x=np.linspace(0,1,R_.m_); P_=np.asarray(P_,float)[:R_.k]; D_=np.broadcast_to(np.asarray(D_,float),P_.shape); D_=D_/(np.linalg.norm(D_,axis=1,keepdims=True)+1e-9); q=P_[:,None]-D_[:,None]*(x*L)[None,:,None]; q[...,2]+=.5*np.sin(x*7-t*5+P_[:,:1]); q[...,0]+=.35*np.sin(x*5-t*4+P_[:,1:2]); R_.set(q,w*al*(1-x)[None]**.7,t=t,al=min(1,al))
_rg=lambda n,s:np.random.default_rng(s).random((n,5))
def ranksH(t,x=-34.,mode='stand',y0=-3.,air='fly',n=(26,96,96),lift=0.,gap=3.0,adv=0.,arm=None,lean=.05,kn=None):
    """Heaven's line: shields first, spears behind them, swords in the air. adv: how far everybody has run. kn: they kneel"""
    a,b,c=n; i=np.arange(a); u=_rg(a,1); q=np.stack([x+adv+.5*u[:,0],y0+(i-(a-1)/2)*gap,0*i],1); q[:,2]=world13.fh(q[:,0],q[:,1])+lift; a and CH['shield'].set(t,q,EA,1.30,'kneel' if kn else mode,lean,arm=None if mode=='run' else 1.25)
    i=np.arange(b); u=_rg(b,2); r=i//24; q=np.stack([x+adv-5-4.2*r+.9*u[:,0],y0+(i%24-11.5)*gap*1.08+(r%2)*1.5+.6*u[:,1],0*i],1); q[:,2]=world13.fh(q[:,0],q[:,1])+lift; b and CH['spear'].set(t,q,EA,1.25,'kneel' if kn else mode,lean,arm=(1.35 if mode=='run' else 1.1) if arm is None else arm)
    i=np.arange(c); u=_rg(c,3); w=i//12; j=i%12; s=np.where(j%2,1,-1)*((j+1)//2); q=np.stack([x+adv*1.05-4-np.abs(s)*2.6+4*np.sin(w*2.1)-4*(w//4),y0+(w%4-1.5)*21+s*3.0,7.5+5.5*(w//4)*1.3+2.0*(w%3)-np.abs(s)*.35+lift*1.3+.7*np.sin(t*1.7+i)+.8*u[:,1]],1)
    if kn: q[:,2]=world13.fh(q[:,0],q[:,1]); CH['sword'].set(t,q,EA,1.25,'kneel')
    elif c: CH['sword'].set(t,q,EA,1.25,air,.75 if adv else .25,rate=9.); return q
    return q
def ranksD(t,x=34.,mode='stand',y0=-3.,n=(44,96,50),adv=0.,lean=.12,bow=0.,rate=7.5):
    a,b,c=n; out=[]
    for k,nn,w,gap,x0,dx,s,sc in(('brute',a,11,7.2,0,7.,4,1.75),('spear',b,24,3.1,4,4.4,5,1.35),('shade',c,10,7.0,-3,5.5,6,1.35)):
        if not nn: continue
        i=np.arange(nn); u=_rg(nn,s); r=i//w; q=np.stack([x-adv*(1.12 if k=='shade' else .96 if k=='brute' else 1.)+x0+dx*r+1.6*u[:,0],y0+(i%w-(w-1)/2)*gap+(r%2)*gap*.5+(u[:,1]-.5)*1.6,0*i],1); q[:,2]=world13.fh(q[:,0],q[:,1])+(2.4*np.abs(np.sin(t*3+i*1.3)) if k=='shade' and mode=='run' else 0); out.append(q); CDM[k].set(t,q,WE,sc*(.9+.25*u[:,2]),'kneel' if bow>.5 else mode,lean+.5*bow,rate=rate*(.7 if k=='brute' else 1.))
    return out
def melee(t,c=(0,-3),r=(26,24),n=1.,seed=0,air=True,clr=None):   # everybody against everybody. clr: (x, y, radius) kept free
    k=0
    for D,names,mm,s0,yw_ in((CH,('shield','spear','sword'),(20,60,60),21,EA),(CDM,('brute','spear','shade'),(24,60,34),31,WE)):
        for nm,m in zip(names,mm):
            m=int(m*n); u=_rg(m,s0+k+seed); k+=1; x=c[0]+(u[:,0]-.5)*2*r[0]+(-4 if D is CH else 4); y=c[1]+(u[:,1]-.5)*2*r[1]; q=np.stack([x+.6*np.sin(t*1.3+u[:,2]*9),y+.5*np.cos(t*1.1+u[:,3]*9),0*x],1)
            if clr: d=q[:,:2]-np.array(clr[:2]); L=np.linalg.norm(d,axis=1,keepdims=True)+1e-6; q[:,:2]=np.array(clr[:2])+d/L*np.maximum(L,clr[2]+2*u[:,2:3])
            fl=air and nm=='sword'; q[:,2]=(5+13*u[:,4]+1.2*np.sin(t*2+u[:,2]*9)) if fl else world13.fh(q[:,0],q[:,1]); D[nm].set(t,q,yw_+(u[:,2]-.5)*1.7+.35*np.sin(t*1.9+u[:,3]*9),(1.28 if D is CH else 1.7 if nm=='brute' else 1.35)*(.92+.2*u[:,3]),'fly' if fl else 'fight',.35 if fl else .15)
def clashes(t,c=(0,-3),r=(26,24),n=9,k=1.,seed=0,rate=2.6,z=(3.,7.)):   # wherever two of them meet
    for i in range(n):
        T_=1/rate*(1+.35*(i%3)); j=int(t/T_+i*.29); q=(t/T_+i*.29)%1*T_; g=random.Random(j*31+i*7+seed); p=(c[0]+g.uniform(-1,1)*r[0],c[1]+g.uniform(-1,1)*r[1],g.uniform(*z)); G=g.random()<.55; col=(1,.72,.28) if G else (1,.20,.07)
        q<.30 and (d2('flare',p,r=3.4*(1-q/.30),k=.85*k*(1-q/.30),col=col),d2('sparks',p,q=min(.99,q/.30),r=2.6,seed=j%50,col=col,n=10)); q<.16 and g.random()<.5 and d2('slit',(p[0]-2.6,p[1],p[2]-1.2),(p[0]+2.6,p[1],p[2]+1.4),w=.5*(1-q/.16),col=(1,.93,.75),k=k)
def booms(t,c=(0,-3),r=(30,26),k=1.,T_=.62,seed=0,near=None):   # shells of two kinds of fire, all the time, somewhere
    for i,(P_,S__,R_,Rr) in enumerate(((PU,S1,R1,RR[0]),(P2,SG,R2,RR[1]))):
        j=int(t/(2*T_)+i*.5); t0=(j-i*.5)*2*T_; g=random.Random(j*17+i+seed); x=c[0]+g.uniform(-1,1)*r[0]; y=c[1]+g.uniform(-1,1)*r[1]; z=gz(x,y); p=(x,y,z+.2); q=t-t0; col=(1,.66,.22) if (i+j)%2 else (1,.20,.06); P_.blast(t,t0,p,8*k,1.3,1.6); S__.burst(t,t0,p,11*k,17,.34,34); shock(R_ if (i+j)%2 else Rr,t,t0,(x,y,z+.5),13*k,.6); d2('flare',(x,y,z+2.5),r=9*k*max(0,1-q/.35),k=.9*max(0,1-q/.35),col=col); d2('burst',(x,y,z+2.5),q=min(.99,q/.45),r=5*k,col=col) if q<.45 else 0
def smokes(t,P_=((52,30),(68,8),(40,50),(-58,46)),h=34.,k=1.,cols=((.028,.018,.018),(.085,.055,.050),(.15,.060,.045)),W=None,w=3.2):   # columns of smoke that lean with the wind, lit from below
    ps,sz,ag=[],[],[]; n=(W or PC).n//len(P_) if hasattr(W or PC,'n') else 9
    for j,(x,y) in enumerate(P_):
        for i in range(n): f=(t*.055+i/n+j*.21)%1; ps.append((x-9*f*f+1.2*sin(t*.5+i+j),y+2*f,gz(x,y)+h*f)); sz.append((w*.55+w*1.5*f)*k); ag.append(.20+.72*f)
    (W or PC).set(ps,sz,ag,cols)
def firefield(t,x0=26,x1=72,k=1.,y0=-3,sp=34): r=TAR.r; x=x0+(x1-x0)*r[:,0]; y=y0+(r[:,1]-.5)*2*sp; TAR.set(t,np.stack([x,y,world13.fh(x,y)-.2],1),(1.2+2.6*r[:,2])*k,.62*k,al=.9)
def _pn(t,wind,L_=None): [setattr(o,'rotation_euler',(w*.030*wind*sin(t*1.9+i*1.3)+.03*wind,w*.040*wind*sin(t*1.5+i*.9)+.05*w*wind,o.rotation_euler.z)) for o,i,w in L_ or MV['trees13']]
# ================================================================ rooms
def eldoria(t,a='eld0',b=None,k=0,op=0.,crk=0.,wind=1.,kg=None,kh=None,brd=False,e=1.,sk=None,**q):
    vale_(t,a,b,k,brd); flagset(t,wind); _pn(t,wind*1.3,MV['vtrees']); kg=op if kg is None else kg; kh=op if kh is None else kh; sky_(t,op,**{**dict(op=op,crk=crk,gk=kg,hk=kh,dark=.15+.45*op,day=.7*(1-op),fl=None if op else 0.),**(sk or {})}); gates_(t,kg,kh); isles13(t,op); op>.3 and skybolts(t,op)
    for o in MV['cloudhide']: o.hide_render=op>.05
def field_(t,a='fld',b=None,k=0,sk=None,heat=None,hell=.7,gold=0.,burn=1.,bolt=1.,gg=1.,shaft=.8,smoke=1.,fire=1.,isl=1.,tc=None,kg=1.,kh=1.,emb=1.,cl=False):
    """the Battlefield of Three Realms. heat: (x, y, radius, k) where the ground glows; gold: whose light; tc: clock of the sky"""
    show('field',*(['cloud13'] if cl else [])); mood(t,a,b,k); sky_(t,**{**dict(tc=tc),**(sk or {})}); gates_(t,kg,kh); groundgate(t,k=gg); isles13(t,isl,tc); bolt>0 and skybolts(t,bolt); hx,hy,hr,hk=heat or (0,0,1,0); setm(MV['gr13'],t=t,hell=hell,gold=gold,burn=burn,cx=hx,cy=hy,cr=max(.1,hr),heat=hk); shaft>0 and shafts13(t,shaft); smoke and smokes(t,k=smoke); fire and firefield(t,k=fire); emb and (ME.rise(t,(28,-4,0),30,16,.07,.10,emb),d2('embers',n=int(16*emb),col=(1,.40,.14),k=.9))
def road_(t,a='road0',b=None,k=0,wind=1.,heat=None,kg=1.,kh=1.,sk=None,emb=.5):
    show('road'); mood(t,a,b,k); sky_(t,**{**dict(dark=.35),**(sk or {})}); gates_(t,kg,kh); isles13(t); skybolts(t,.9); _pn(t,wind); hx,hy,hr,hk=heat or (0,0,1,0); setm(MV['rd13'],t=t,cx=hx,cy=hy,cr=max(.1,hr),heat=hk); d2('leaves',n=14,k=.7*wind); emb and ME.rise(t,(0,14,0),16,11,.05,.12,emb)
# ================================================================ people
CGU=(B(t=(.16,0,.18),h=(-.10,0,-.15),l=(.75,.35,0),r=(1.15,.45,0),el=.9,er=.9,a=(.38,.12),b=(-.32,.14),ka=.5,kb=.45,z=-.12),B(t=(.10,0,-.12),h=(-.08,0,.1),l=(.55,.40,0),r=(1.30,.35,0),el=.8,er=.8,a=(.30,.14),b=(-.30,.14),ka=.4,kb=.4,z=-.08))
def cel(i,t,v=None,x=0.,y=0.,z=None,yaw=EA,sp=.7,fl=.05,beat=None,pitch=None,roll=0.,dl=(0,-1,.12),wd=None,off=None,am=1.1,sayl=None,g=.14,arm=True,**f):
    """one of heaven's five. 0 knight, 1 spearman, 2 warden, 3 archer, 4 commander"""
    r=HS[i]; z=gz(x,y) if z is None else z; tt=t+i*1.37; pose(r,alive(CGU[i%2] if v is None else v,tt,r,am)); put(r,x,y,z,yaw=yaw,sc=r['sc']) if pitch is None else body(r,x,y,z,yaw=yaw,pitch=pitch,roll=roll,sc=r['sc']); f={**dict(angry=.5),**f}; say(r,t,sayl,**f) if sayl else face(r,t,**f); bpy.context.view_layer.update(); b=beat or (2.,7.)[pitch is not None]; WGH[i].set(r,t,sp,fl+(.10+.26*(pitch is not None))*sin(tt*b),.12*cos(tt*b),g,1.2)
    for s,S in((1,'L'),(-1,'R')): P(r,'tail.'+S,.25+.12*sin(tt*3+s),.05*s)
    if arm and AH[i]: p,d,tip=hold(AH[i],r,'L' if i==3 else 'R',dl,0.,(.86,.80,1,.90,.95)[i],(0,-1.4,0,0,0)[i] if off is None else off,wd); d2('glow',tip,r=2.2,k=.28,col=(1,.72,.30)); return p,d,tip
def dem(i,t,v=None,x=0.,y=0.,z=None,yaw=WE,pitch=None,roll=0.,dl=(0,-1,.12),wd=None,off=None,am=1.2,wind=.5,glow=.5,arm=True,**f):
    """one of hell's five. 0 brute, 1 impaler, 2 shade, 3 warlock, 4 bloodguard"""
    r=DS[i]; z=gz(x,y) if z is None else z; tt=t+i*1.7+.6; pose(r,alive(CGU[(i+1)%2] if v is None else v,tt,r,am)); put(r,x,y,z,yaw=yaw,sc=r['sc']) if pitch is None else body(r,x,y,z,yaw=yaw,pitch=pitch,roll=roll,sc=r['sc']); face(r,t,**{**dict(angry=.9,lit=1,blink=0,open=.15+.15*sin(tt*2.3)),**f}); bpy.context.view_layer.update(); glow and eyes(r,(NYC if i==2 else (1,.14,.04)),.45*glow)
    if i in(1,3,4):
        for s,S in((1,'L'),(-1,'R')): P(r,'tail.'+S,.20+.40*wind+.14*sin(tt*4+s),.05*s); P(r,'tip.'+S,.2+.45*wind+.2*sin(tt*6+s))
    if arm and AD[i]: p,d,tip=hold(AD[i],r,'R',dl,0.,(.92,.82,1,.80,.92)[i],(0,-1.3,0,-.4,0)[i] if off is None else off,wd); d2('glow',tip,r=2.,k=.26,col=(1,.16,.05)); return p,d,tip
def nyx(t,v=None,x=0.,y=0.,z=None,yaw=WE,sp=.75,k=1.,g=1.,al=1.,am=.9,sayl=None,amp=.9,lev=0.,size=1.,**f):
    z=gz(x,y) if z is None else z; w=B(t=(-.02,0,.10),h=(.02,.06,-.05),l=(.25,.42,0),r=(.55,.35,0),el=.55,er=1.25,a=(.12,.05),b=(-.14,.07),ka=.1,kb=.15) if v is None else v; pose(NX,alive(w,t,NX,am)); put(NX,x,y,z+lev+(.12*sin(t*1.4) if lev else 0),yaw=yaw,sc=NX['sc']); f={**dict(lit=1,blink=0,smile=.15),**f}; say(NX,t,sayl,amp=amp,**f) if sayl else face(NX,t,**f); bpy.context.view_layer.update(); NXW.set(NX,t,sp,1.1*g,al,size)
    for s,S in((1,'L'),(-1,'R')): P(NX,'tail.'+S,.22+.12*sin(t*2.1+s),.08*s); P(NX,'tip.'+S,.2+.2*sin(t*2.9+s))
    k>0 and (AVN.set(t,NX.location,1.08,.8*k,.42*k),behind(TVI,t,tuple(NX.location),2.4,6.4,.75*k),MVI.rise(t,tuple(NX.location),4.2,10,.05,.35,k),d2('glow',NX.location+V((0,0,5)),r=6.5,k=.26*k,col=(.46,.12,1))); return NX
def vio(t,p,r=7.5,k=1.,yaw=WE):   # a door made of shadow
    obs,m1,m2=MV['gateviolet']
    for o in obs: o.hide_render=k<=.02; o.location=p; o.scale=(max(.01,r*k*.62),max(.01,r*k),max(.01,r*.8)); o.rotation_quaternion=(RZ(yaw)@RX(pi/2)).to_quaternion()
    setm(m1,t=t,e=1.,al=1.); setm(m2,t=t,e=1.2,al=min(1.,k*1.4)); d2('glow',p,r=r*1.6*k,k=.40*k,col=NYC); d2('warp',p,kind='swirl',r=r*1.5*k,k=.7*k); bolts(t,(p[0],p[1],p[2]+r*k),(p[0]+4*sin(t*9),p[1]-2,p[2]-r*.6*k),(.66,.30,1),2 if k>.3 else 0,.09)
SPH=((.10,-.25,1),0.); SRS=B(t=(-.03,0,0),h=(.06,0,0),l=(.16,.28,0),r=(.18,.30,0),el=.30,er=.35,a=(.03,.05),b=(-.03,.05))
def ser(t,v=None,x=0.,y=0.,z=0.,yaw=0.,sp=.8,fl=-.05,sw=None,sayl=None,am=.55,g=.30,crown=1.,fl_=1.,**f):
    """Seraphiel. sw: None: the sword floats beside him; else the blade's direction in his fist, or 'off'"""
    r=ang(0,t,SRS if v is None else v,x,y,z,yaw,sp,fl,g,1.4,am=am,flapk=fl_,sayl=sayl,**{**dict(blink=0),**f}); c=V((x,y,z))
    if sw is None: a=yaw; p=c+RZ(yaw)@V((-4.6,-.6,3.1+.35*sin(t*1.1))); SBL.matrix_world=Matrix.Translation(p)@RZ(yaw+.25*sin(t*.7))@RY(.10+.05*sin(t*.9))@Matrix.Scale(1.12,4); SBL.hide_render=False; d2('glow',p+V((0,0,4)),r=5,k=.28,col=(1,.80,.42))
    elif sw!='off': p,d,tip=hold(SBL,r,'R',sw,0.,.80); d2('glow',p+d*5,r=5,k=.30,col=(1,.80,.42)); return p,d,tip
    return r
def divine(t,k=1.,r=7.,n=14,c=None):   # what circles him: pieces of the sky he came through, writing, a pressure you can see
    c=V(c if c is not None else SE.location); swk=np.arange(n)*2*pi/n+t*.5; SFR.set(np.stack([c.x+np.cos(swk)*r*(1+.12*np.sin(t+swk*3)),c.y+np.sin(swk)*r*.8,c.z+4.5+2.2*np.sin(swk*2+t*.8)],1),.42*k*(1+.4*np.sin(swk*5)),np.stack([t+swk,t*.7+swk*2,swk],1)); MG.rise(t,tuple(c),5.5,14,.05,.18,k); d2('warp',c+V((0,0,5)),kind='ring',r=3+16*((t*.45)%1),k=.34*k*(1-(t*.45)%1))
def column13(t,k=1.,c=(0,0),w=7.,al=1.,g=1.): BGM.set(t*.6,(c[0],c[1],-3),(w*.55*k+.01,)*2+(430,),.52*al*k); BGO.set(t*.45,(c[0],c[1],-3),(w*k+.01,)*2+(430,),.42*al*k); d2('glow',(c[0],c[1],30),r=w*6,k=.34*al*k*g,col=(1,.80,.44)); d2('rays',(c[0],c[1],46),r=w*12,k=.34*al*k*g,col=(1,.84,.50))
def seal13(t,k=1.,z=92.,r=78.,c=(0,20),sp=1.): DSC[0].set(t,(c[0],c[1],z),r*ez(0,1,k),t*.08*sp,1.6*min(1,k),min(1,k*1.2),flat=True); DSC[1].set(t,(c[0],c[1],z+9),r*1.55*ez(0,1,k),-t*.05*sp,1.5*min(1,k),.55*min(1,k),flat=True); RKS13[3].set(t,(c[0],c[1],z-7),r*.45*ez(0,1,k),t*.16*sp,1.5,.8*min(1,k),flat=True); d2('glow',(c[0],c[1],z),r=r*1.1,k=.22*k,col=(1,.72,.30))
def goldbolts(t,c,z=90.,r=60.,k=1.,n=4):   # heaven's lightning: straight down, and it writes where it lands
    for i in range(n):
        T_=.55+.13*i; j=int(t/T_+i*.4); q=(t/T_+i*.4)%1; g=random.Random(j*11+i); a=g.uniform(0,6.28); R_=r*g.uniform(.25,1); p=(c[0]+cos(a)*R_,c[1]+sin(a)*R_,0); q<.35 and (d2('bolt',(p[0]+g.uniform(-9,9),p[1],z),p,w=.55*k*(1-q/.35),col=(1,.82,.42),seed=j*3+i,j=.10),d2('flare',p,r=7*k*(1-q/.35),k=.8*k,col=(1,.78,.34)))
# ================================================================ the big ones
def gait(t,rate=1.9,amp=1.,run=True):   # four legs that carry twenty tons: pairs cross, the back bends
    w=t*rate*2*pi; A={}
    for S,ph in(('L',0.),('R',pi if not run else .7)): f=sin(w+ph); h=sin(w+ph+(pi if run else pi/2)); A['fu'+S]=(-.62*f*amp,0,0); A['fl'+S]=(max(0,cos(w+ph))*.85*amp,0,0); A['hu'+S]=(-.62*h*amp,0,0); A['hl'+S]=(-max(0,cos(w+ph+(pi if run else pi/2)))*.75*amp,0,0)
    b=sin(w+.9)*amp; A.update(chest=(.10*b,0,0),body=(-.07*b,0,0),neck=(-.16*b,0,.04*sin(w*.5)),head=(.10*b,0,0),jaw=(.25+.1*b,0,0),tail1=(.12*b,0,.20*sin(w*.5)),tail2=(.15*b,0,.30*sin(w*.5-.8)),tail3=(.2*b,0,.4*sin(w*.5-1.5))); return A,.55*abs(sin(w))*amp
def bst(t,x,y,z=None,yaw=0.,sc=1.05,ang=None,mode='idle',rate=1.9,amp=1.,roar=0.,hot=1.,pitch=0.,roll=0.,bow=0.):   # the creature
    up=0.
    if ang is None and mode!='idle': ang,up=gait(t,rate,amp)
    elif ang is None: b=sin(t*1.7); ang=dict(chest=(.03*b,0,0),neck=(-.06*b+.05,0,.10*sin(t*.9)),head=(.06*b,0,.08*sin(t*1.1)),jaw=(.16+.08*b,0,0),tail1=(0,0,.25*sin(t*1.3)),tail2=(0,0,.35*sin(t*1.3-.7)),tail3=(0,0,.45*sin(t*1.3-1.4)),fuL=(.06,0,0),fuR=(-.10,0,0))
    add_=lambda k,v:ang.__setitem__(k,tuple(a+b for a,b in zip(ang.get(k,(0,0,0)),v))); roar and (add_('neck',(-.55*roar,0,.05*sin(t*31)*roar)),add_('head',(-.22*roar,.03*sin(t*37)*roar,0)),add_('jaw',(.85*roar,0,0)),add_('chest',(-.16*roar,0,0))); bow and (add_('neck',(.55*bow,0,0)),add_('head',(.40*bow,0,0)),add_('chest',(.20*bow,0,0)),add_('fuL',(-.5*bow,0,0)),add_('fuR',(-.5*bow,0,0)),add_('flL',(.9*bow,0,0)),add_('flR',(.9*bow,0,0)))
    z=(gz(x,y) if z is None else z); BE.set(t,ang,(x,y,z+up*sc),yaw,sc,pitch,roll,hot*(1+.8*roar)); m=BE.at('jaw',(0,-8.2,7.)); [d2('flare',BE.at('head',(s*1.05,-7.8,8.05)),r=1.9*sc,k=.55,col=(1,.34,.08)) for s in(-1,1)]; roar>.05 and (d2('glow',m,r=6*sc*roar,k=.55*roar,col=(1,.20,.05)),[d2('warp',m,kind='ring',r=26*sc*((t*1.9+i/3)%1),k=.9*roar*(1-(t*1.9+i/3)%1)) for i in range(3)]); return m
def tit(t,x,y,z=None,yaw=WE,sc=1.2,ang=None,walk=0.,roar=0.,hot=1.,pitch=0.,bow=0.):   # the giant
    w=walk; f=sin(w); A=dict(hip=(.05*cos(2*w)*.5,0,.12*f),chest=(.10+.05*sin(t*1.2),.06*f,-.20*f),head=(-.06+.05*sin(t*1.2+1),0,.10*f),jaw=(.1,0,0),luL=(-.55*f,0,0),luR=(.55*f,0,0),llL=(max(0,cos(w))*.75,0,0),llR=(max(0,-cos(w))*.75,0,0),auL=(.45*f-.15,.10,0),auR=(-.35*f-.55,-.12,0),alL=(-.45,0,0),alR=(.35,0,0)) if walk else dict(chest=(.08+.03*sin(t*1.2),0,.05*sin(t*.7)),head=(.0+.04*sin(t*1.2+1),0,.12*sin(t*.6)),jaw=(.12,0,0),auL=(-.18,.12,0),auR=(-.55+.03*sin(t*1.1),-.14,0),alL=(-.5,0,0),alR=(.35,0,0),luL=(-.06,0,0),luR=(.08,0,0))
    ang and A.update(ang); g=lambda k,v:A.__setitem__(k,tuple(a+b for a,b in zip(A.get(k,(0,0,0)),v))); roar and (g('head',(-.50*roar,0,.04*sin(t*33)*roar)),g('jaw',(.65*roar,0,0)),g('chest',(-.20*roar,0,0)),g('auL',(.35*roar,.35*roar,0))); bow and (g('chest',(.45*bow,0,0)),g('head',(.45*bow,0,0))); TI.set(t,A,(x,y,gz(x,y) if z is None else z),yaw,sc,pitch,0.,hot,(0,0,9.5)); [d2('flare',TI.at('head',(s*.58,-2.45,19.15)),r=2.2*sc,k=.55,col=(1,.30,.07)) for s in(-1,1)]; m=TI.at('head',(0,-3.,18.)); roar>.05 and (d2('glow',m,r=7*sc*roar,k=.45*roar,col=(1,.20,.05)),[d2('warp',m,kind='ring',r=34*((t*1.6+i/3)%1),k=.9*roar*(1-(t*1.6+i/3)%1)) for i in range(3)]); return TI.at('alR',(-5.9,-12.8,7.4))
def fiends(t,n=24,c=(50,20,34),r=(46,40,18),d=(-1,-.15,-.05),sz=1.7,sp=9.,seed=0):   # they come in no order at all
    L=[]
    for i in range(n): g=random.Random(i*7+seed); p=np.array([c[0]+g.uniform(-1,1)*r[0],c[1]+g.uniform(-1,1)*r[1],c[2]+g.uniform(-1,1)*r[2]]); q=(g.random()*60+t*sp*g.uniform(.7,1.3))%60-30; yw_=math.atan2(d[0],-d[1])+.35*sin(t*.9+i); L.append((p[0]+d[0]*q+3*sin(t*1.1+i),p[1]+d[1]*q+3*cos(t*.9+i),p[2]+d[2]*q+2*sin(t*1.3+i*2),yw_,sz*g.uniform(.7,1.35),.12*sin(t*1.3+i),.3*sin(t*.9+i)))
    FI.set(t,L); return L
def formH(t,k=1.,x=-40.,r=17.): [RKS13[i].set(t,(x-5*i,-3+(i-1)*24,.45+gz(x-5*i,-3+(i-1)*24)+.5),r*ez(0,1,k)*(1.25 if i==1 else .85),t*.16*(1 if i%2 else -1),1.5,.85*min(1,k),flat=True) for i in range(3)]; d2('glow',(x,-3,3),r=26*k,k=.20*k,col=(1,.72,.28))
def formD(t,k=1.,x=42.,r=18.): [HRD[i].set(t,(x+5*i,-3+(i-1)*25,.45+gz(x+5*i,-3+(i-1)*25)+.5),r*ez(0,1,k)*(1.25 if i==1 else .85),t*.16*(1 if i%2 else -1),1.5,.9*min(1,k),flat=True) for i in range(3)]; d2('glow',(x,-3,3),r=26*k,k=.20*k,col=(1,.12,.04))
def wavesE(t,x,d=1,n=4,k=1.,red=False,r=30.):   # the air in front of an army, pushed
    for i in range(n): f=(t*.55+i/n)%1; (RGB[1+3*(i%2)] if red else RGB[3*(i%2)]).set(t,(x+d*f*16,-3,3),(r*(.35+.65*f),)*2+(10,),.35*k*sin(pi*f)) if i<2 else d2('warp',(x+d*f*18,-3+(i-2.5)*16,4),kind='ring',r=14*f,k=.35*k*(1-f))
# ================================================================ when two worlds touch
def clash13(t,t0,p,r=1.,k=1.,life=2.6,both=True):   # white, then gold and crimson shells, then rings, then the ground, then the smoke
    q=t-t0; p=V(p)
    if q<-.35 or q>life: return
    if q<0: a=1+q/.35; OBL.set(t*3,p,6*r*a*a+.01,a); d2('warp',p,kind='pinch',r=46*r,k=1.3*a); gather12(t,tuple(p),a,34*r,.16*r,1.6); return
    e=1-math.exp(-q*2.6); f=max(0,1-q/life); OBL.set(t*2,p,(5+19*(1-math.exp(-q*9)))*r*(1-.9*ss(q,.25,1.1))+.01,min(1,f*1.6)*k); DBL.set(t,(p.x-3*r,p.y,min(p.z,2)),1+74*r*e,.85*k*f**1.3); both and DBR.set(t*1.2,(p.x+5*r,p.y,min(p.z,2)),1+62*r*e,.85*k*f**1.3)
    for i in range(6): a=(1-math.exp(-max(0,q-.06*i)*(2.2-.12*i))); rt=((0,0,0),(pi/2,0,.3),(pi/2,.5,-.6),(0,.25,0),(0,0,0),(pi/2,-.4,1.2))[i]; q>.06*i and RGB[i].set(t,p if i%4 else (p.x,p.y,1.4),(4+(64+22*i)*a*r,)*2+((5+2*i)*r,),.85*k*f**.9,rt)
    d2('glow',p,r=(70+40*e)*r,k=.95*k*f**1.6,col=(1,.66,.28)); d2('rays',p,r=120*r,k=.95*k*f**1.5,col=(1,.84,.50)); d2('burst',p,q=min(.99,q/1.1),r=34*r,col=(1,.72,.26)); d2('warp',p,kind='ring',r=12+150*r*e,k=1.5*f); q<.14 and d2('flash',k=.95*(1-q/.14),col=(1,.94,.80)); d2('sparks',p,q=min(.99,q/1.4),r=30*r,n=40,col=(1,.64,.22),seed=3)
    for i,(P_,c) in enumerate(((PU,None),(PB,GDUST),(PR,None),(PK,None))): P_.blast(t,t0+.05*i,(p.x+(-9,-4,7,12)[i]*r,p.y+3*(i%2),.3),(46+8*i)*r,2.4,1.4,None,1.5*r,*((c,) if c else ()))
    S1.burst(t,t0,(p.x,p.y,1),30*r**.5,18,.9*r**.5,90); SG.burst(t,t0+.04,(p.x,p.y,1),36*r**.5,17,.55*r**.5,80); S2.burst(t,t0+.02,(p.x,p.y,1),25*r**.5,16,1.3*r**.5,50); MSP_burst(t,t0,tuple(p),52*r,10,.16*r,2.); q<1.2 and [d2('bolt',p,p+V((cos(a)*50*r,-6,sin(a)*40*r)),w=.8*r*(1-q/1.2),col=((1,.78,.34),(1,.16,.06))[i%2],seed=i+int(t*16)*5,j=.2) for i,a in enumerate([(int(t*16)*1.7+j*.9)%6.28 for j in range(7)])]
def cutline(t,t0,p,d,L=9.,col=(1,.93,.72),w=.8,dur=.20):   # the picture remembers a cut for an instant
    q=t-t0
    if 0<=q<dur: d=V(d).normalized(); p=V(p); d2('slit',p-d*L,p+d*L,w=w*(1-q/dur),col=col,k=1.)
def duelhit(t,t0,p,r=5.,k=1.,red=.5,ring=0): hit(t,t0,p,GLD,r,k,(1,1,1)); rhit(t,t0+.02,p,r*.7,k*red); shock(RGB[ring],t,t0,p,r*3.2,.5,(pi/2,0,.4)); MSP_burst(t,t0,p,16*k); q=t-t0; 0<=q<.5 and [d2('bolt',p,V(p)+V((cos(a)*r*1.6,-1,sin(a)*r*1.3)),w=.12*(1-q/.5),col=((1,.80,.36),(1,.20,.07))[i%2],seed=i+int(t*18)*3,j=.2) for i,a in enumerate([(int(t*18)*2.1+j*1.05)%6.28 for j in range(6)])]
def beastblow(t,t0,p,d,r=1.,k=1.):   # all of it in one point, and out the other side
    q=t-t0; p=V(p); d=V(d).normalized()
    if 0<=q<1.1: e=ez(0,.10,q); f=max(0,1-q/.55); ONK.set(t*2,p,(3.4*e*(1-.7*ss(q,.1,.5))+.01)*r,f); OG.set(t*2,p,(1.9*e+.01)*r*max(.05,f),f); rt=d.to_track_quat('Z','Y').to_euler(); BNK.set(t,p,(2.6*f+.01,)*2+(30*e+.1,),f,rt); BG.set(t*1.4,p,(1.2*f+.01,)*2+(32*e+.1,),.8*f,rt); [RNK[i].set(t,p+d*(3+6*i)*e,((6+5*i)*r*ez(0,.35,q)+.1,)*2+(1.6,),.9*(1-ss(q,.25,.9)),rt) for i in range(3)]; d2('burst',p,q=min(.99,q/.6),r=11*r,col=GLD); d2('warp',p,kind='ring',r=4+34*r*ez(0,.5,q),k=1.2*(1-q/1.1)); [d2('bolt',p,p+V((cos(a)*12*r,-1,sin(a)*10*r)),w=.22*f,col=((1,.72,.24),(.10,.05,.02))[i%3==2],seed=i+int(t*20)*3,j=.2) for i,a in enumerate([(int(t*20)*1.9+j*.8)%6.28 for j in range(8)])]
    hit(t,t0,p,GLD,15*r,1.7*k,(1,1,1)); SGB.burst(t,t0,p,20*k,9,.34,70); MSP_burst(t,t0,tuple(p),30*k); FNT.burst(t,t0,p,14,40) if hasattr(FNT,'burst') else None
def chargeup(t,p,k,r=1.): ONK.set(t*3,p,(.5+1.1*k)*r,min(1,k*1.5)); OG.set(t*4,p,(.28+.42*k)*r*(1+.1*sin(t*60)),min(1,k*2)); gather12(t,tuple(p),k,11*r,.06,2.2); d2('warp',p,kind='pinch',r=9*r,k=.9*k); d2('glow',p,r=7*r,k=.6*k,col=GLD); [d2('bolt',p,V(p)+V((cos(a)*4.5*r,0,sin(a)*4.5*r)),w=.10*k,col=(1,.74,.28),seed=i+int(t*22)*3,j=.24) for i,a in enumerate([(int(t*22)*2.3+j*1.25)%6.28 for j in range(5)])]
def nblade(t,k=1.,dl=(0,-1,.12),sc=.84,wd=None):   # it grows out of his fist
    if k<=.02: return None
    p,d,tip=hold(NBL,FW,'R',dl,0.,sc*min(1,k),0.,wd); d2('glow',p+d*5,r=5*k,k=.34*k,col=GLD); k<1 and d2('sparks',p+d*7*k,q=.3+.5*k,r=2.2,col=GLD,seed=int(t*20)); [d2('bolt',p,tip,w=.07,col=(1,.72,.26),seed=i+int(t*18)*3,j=.10) for i in range(2)]; return p,d,tip
def crossbeams(t,k=1.,n=6,seed=0):   # fire that crosses the whole sky
    for i in range(n):
        T_=.7+.13*i; j=int(t/T_+i*.37); q=(t/T_+i*.37)%1*T_; g=random.Random(j*19+i+seed); G=i%2; a=V((-90+g.uniform(-30,30),150+g.uniform(-30,60),100+g.uniform(-20,50))) if G else V((96+g.uniform(-30,20),150+g.uniform(-30,60),80+g.uniform(-20,40))); b=V((g.uniform(10,80) if G else g.uniform(-80,-10),g.uniform(60,190),g.uniform(20,80))); e=min(1,q/.10); f=max(0,1-max(0,q-.12)/.30)
        if f>0 and q<.5: c=a+(b-a)*e; d=c-a; XGB[i].set(t*2,a,((1.5*f+.01)*k,)*2+(d.length+.1,),f,d.to_track_quat('Z','Y').to_euler()); d2('glow',c,r=13*f*k,k=.5*f*k,col=(1,.72,.30) if G else (1,.16,.05)); e>=1 and d2('burst',b,q=min(.99,(q-.1)/.4),r=12*k,col=(1,.72,.30) if G else (1,.20,.06))
def walkp(d,s=3.2,am=.40,arms=.30,t_=.06): w=pi*d/s; f=sin(w); return B(t=(t_,.0,.10*f),h=(-.02,0,-.08*f),l=(-arms*f+.05,.22,0),r=(arms*f+.05,.22,0),el=.35,er=.35,a=(am*f,.05),b=(-am*f,.05),ka=.62*max(0,cos(w)),kb=.62*max(0,-cos(w)),z=-.04+.03*abs(cos(w)))
def stepat(x0,v,s,k,sc=1.): return [x0+s*(j+.5)/v for j in range(k)]
def _keep(F):   # whoever comes close to the lens gets out of its way: no wing and no back may cover the picture
    f=F.set
    def g(*a,**k): F.last=(NOW[0],a,k); f(*a,**k)
    F.set=g; F.raw=f
_keep(TAR); ALLC=[*CH.values(),*CDM.values()]; [_keep(F) for F in(FLH,FLD,*ALLC)]; CULL=[19.,5.4]   # metres kept free round the lens, and round the line from the lens to what it looks at
def facefree(p):   # small lightning never crosses his face
    if FW.children[0].hide_render: return
    h=np.array(head(FW))-np.array(p); hl=np.linalg.norm(h); hn=h/hl
    near=lambda A_,B_:min((lambda w:np.linalg.norm(w-(w@hn)*hn)*hl/max(1.,w@hn))(np.array(A_)+(np.array(B_)-np.array(A_))*q-np.array(p)) for q in np.linspace(0,1,9))<1.5
    D2[:]=[d for d in D2 if not(d[0]=='bolt' and d[2].get('w',1)<=.075 and len(d[1])>1 and near(d[1][0],d[1][1]))]
_sh13=shoot
def shoot(p,t,*a,**k):
    _sh13(p,t,*a,**k); facefree(p)
    c=np.array(p); v=np.array(t)-c; L=np.linalg.norm(v); v=v/L
    if not TAR.o.hide_render and TAR.last[0]==NOW[0]: a_=list(TAR.last[1]); r=np.linalg.norm(np.asarray(a_[1],float)-c,axis=1); q=np.clip((r-15)/8,0,1); q.min()<1 and (a_.__setitem__(2,np.asarray(a_[2])*q),TAR.raw(*a_,**TAR.last[2]))
    for F in(FLH,FLD,*ALLC):
        if F.o.hide_render or not getattr(F,'last',None) or F.last[0]!=NOW[0]: continue
        _,a_,k_=F.last; P_=np.asarray(a_[1],float).reshape(-1,3); n=len(P_); d=P_-c; r=np.linalg.norm(d,axis=1)
        if not n: continue
        if F in(FLH,FLD): q=np.clip((r-55)/110,0,1); i_=3
        else: d=d+[0,0,3.]; dp=d@v; off=np.linalg.norm(d-dp[:,None]*v,axis=1); q=np.minimum(np.clip((r-CULL[0])/2.5,0,1),np.where((dp>0)&(dp<min(L,60)-3),np.clip((off-CULL[1])/1.5,0,1),1)); i_=3
        if q.min()<1: a_=list(a_); k_=dict(k_); sc=np.broadcast_to(a_[i_] if len(a_)>i_ else k_.pop('sc',1.),(n,))*q; a_=a_[:i_]+[sc]+a_[i_+1:]; F.raw(*a_,**k_)

_cs=cu.__globals__['shoot']
if cu.__globals__ is not globals():
    def _cushoot(p,t,*a,**k): _cs(p,t,*a,**k); facefree(p)
    cu.__globals__['shoot']=_cushoot
