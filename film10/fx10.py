# What Episode 5 needed and nobody had: trails that follow the real blade, a storm of rock with its own clock, wings of smoke, a power made of black and gold. Run inside film10.py.
#       horizon        middle         top             nebula       nk  star  e    sun dir          power colour
MD.update(
war10=((.40,.095,.070),(.125,.052,.080),(.044,.026,.050),(.8,.1,.06),.8,0.,1.35,(.90,.30,.55),3.0,(1,.70,.54)),
abyss10=((.38,.060,.056),(.120,.034,.074),(.042,.018,.050),(.7,.06,.06),.8,0.,1.35,(.95,-.25,2.7),2.5,(1,.56,.46)),
bers10=((.62,.080,.036),(.190,.032,.044),(.056,.014,.028),(1,.1,.04),1.,0.,1.35,(.90,.30,.55),1.9,(1,.46,.30)),
hush10=((.34,.070,.050),(.13,.030,.040),(.040,.014,.024),(.5,.10,.06),.8,0.,1.15,(.95,-.25,2.7),1.7,(1,.62,.44)),
orig10=((.60,.30,.12),(.20,.090,.060),(.046,.022,.026),(1,.5,.18),1.,0.,1.10,(.95,-.25,2.7),2.1,(1,.80,.54)),
grey10=((.30,.27,.25),(.12,.105,.105),(.034,.028,.032),(.5,.4,.3),.8,0.,1.15,(.95,-.25,2.7),1.8,(1,.92,.84)),
last10=((.24,.040,.040),(.085,.024,.058),(.032,.014,.038),(.4,.03,.03),.5,0.,1.10,(.75,.15,0),1.1,(1,.40,.28)),
eye10=((.36,.052,.050),(.115,.034,.082),(.044,.019,.052),(.4,.03,.03),.6,0.,1.45,(.75,.15,0),2.0,(1,.52,.40)))
GDC=(1,.60,.17); BLKG=(.012,.008,.010)
# ================================================================ things that are always there
RKS=Shards('Orbit',84,bpy.data.materials['b10_rock'],True); RKM=Shards('Pebbles',120,bpy.data.materials['b10_stone'],True); SLB=Shards('Slabs',60,bpy.data.materials['b10_rock'],True)
CLV,CLM=cast10.cleaver('Cleaver',8.6,.98,0,1.); CLB,CLBM=cast10.cleaver('CleaverBerserk',12.6,1.42,1,1.7)
RFA=Tongues('FireGeneral',44,((.16,.003,.003),(.92,.028,.005),(1,.30,.05)),1.35); RFB=Tongues('FireGeneral2',60,((.16,.003,.003),(1,.040,.006),(1,.34,.06)),1.4); RFC=Tongues('FireBlack',34,((.020,.004,.006),(.050,.008,.010),(.70,.035,.012)),1.2); RFS=Tongues('FireSword',26,((.22,.004,.003),(1,.06,.008),(1,.42,.09)),1.5)
ARZ=Aura('AuraGeneral',(.80,.012,.008),(1,.20,.035),1.4); ARD=Aura('AuraGeneralShade',(.018,.004,.006),(.45,.012,.010),1.0,2.6,10.2)
PW=Puffs('SmokeWing',30,((.020,.008,.010),(.070,.022,.024),(.45,.045,.025))); PV2=Puffs('SmokeStorm',30,((.026,.010,.012),(.095,.032,.030),(.60,.085,.035)))
SINF=[Seal('SInf%d'%i,sg+'infernal.png',(1,.028,.004),1.35) for i in range(4)]; SOR=[Seal('SOri%d'%i,sg+'origin.png',GDC,2.3) for i in range(6)]; SRG=[Seal('SOrr%d'%i,sg+'originring.png',GDC if i%2==0 else (1,.040,.008),2.1) for i in range(6)]; SCR=Seal('SCreation',sg+'creation.png',(1,.045,.008),2.0)
[setm(q.m,core=(1,.17,.022)) for q in [*SINF,SCR]]; [setm(q.m,core=(1,.90,.66)) for q in SOR]; [setm(q.m,core=(1,.86,.58) if i%2==0 else (1,.34,.08)) for i,q in enumerate(SRG)]
RBK=Ribbon('TrailOriginBlack',14,40,(1,.54,.12),2.3,0,BLKG); RGO=Ribbon('TrailOriginGold',18,40,(1,.58,.14),2.5,1,(1,.94,.76)); RCR=Ribbon('TrailOriginRed',14,40,(1,.035,.006),1.9,1,(1,.30,.07)); RDK=Ribbon('TrailDark',16,34,(.62,.012,.010),1.5,1,(.03,.006,.008))
MST=Motes('MStar',160,(1,.84,.50),8); MCR=Motes('MCrim',110,(1,.08,.015),6); FRG=Shards('LightShards',70,mat('sh_origin',(1,.74,.30),.2,emit=2.6),False); FRB=Shards('BlackShards',60,mat('sh_night',(.010,.008,.010),.10,metal=.9),False)
WNG=cast10.DWings('WingsInfernal'); PHA,PHM=cast10.phantom()
def _origin():   # the sphere: night inside, a rim of gold, and two rivers in it that never mix and never part
    def fn():
        x,y,z=_attr('uv'); t=_val('t'); px,py=_spin10(x,y,z*3.4+t*2.4); w=_noise(_v(px*1.3,py*1.3,z*2.4),1.5,4,1.2); w2=_noise(_v(px*2.6+4,py*2.6,z*4.6-t*.7),1.4,4,.9); f=1-_facing(.5); rim=_facing(.32).step(.45,.95); a=(w-.5)*2.; g=(1-(a-.18).abs()/.10).op('MAXIMUM',0.); r=(1-(a+.20).abs()/.11).op('MAXIMUM',0.); g=g*(.5+w2); r=r*(.5+w2); mx=_val('mix',1.); c=_mixc((r*1.8*mx).op('MINIMUM',1.),_rgb('nite',(.006,.004,.006)),_mixc(r.step(.5,1.1),_rgb('cr',(1,.030,.010)),_rgb('cr2',(1,.26,.07)))); c=_mixc((g*1.8).op('MINIMUM',1.),c,_mixc(g.step(.5,1.1),_rgb('go',(1,.48,.09)),_rgb('go2',(1,.90,.62)))); c=_mixc(rim,c,_rgb('rm',(1,.66,.24))); return (z*0+1.)*_val('al',1.),c,(.35+g*2.6+r*2.4*mx+rim*2.4)*_val('e',1.25)
    m=energy('orb_origin',fn); m.surface_render_method='DITHERED'; u,v,f=grid(49,25); a=u*2*pi; b=(v-.5)*pi; P=np.stack([np.cos(a)*np.cos(b),np.sin(a)*np.cos(b),np.sin(b)],1); M=C.Mesh(); M.add(P.tolist(),f,m,'x',True); o=fxo(M,'OrbOrigin'); attr(o,'uv',P); return o,m
def _spin10(x,y,a): c,s=a.cos(),a.sin(); return x*c-y*s,x*s+y*c
OOR,OOM=_origin()
def orb10(t,p,r,al=1.,mixk=1.):
    OOR.hide_render=al<=.01 or r<=.005; OOR.location=p; OOR.scale=(r,)*3; OOR.rotation_euler=(.4*sin(t*.9),.3*cos(t*.7),t*.8); setm(OOM,t=t,al=al,mix=mixk)
# ================================================================ a trail is where the blade has been
class Trail:
    NU,NV=46,8
    def __init__(s,name,col=(1,.030,.005),core=(1,.66,.26),rim=(.22,.003,.004),e=2.5):
        u,v,f=grid(s.NU,s.NV); s.u,s.v=u,v; M=C.Mesh()
        def fn(): x,y,z=_attr('uv'); t=_val('t'); w=_noise(_v(x*1.5-t*.8,y*8.5,z+t*.3),1.5,4,.5); w2=_noise(_v(x*4-t*2,y*21,z),1.3,2); q=x**.75; k=q*1.05+(w-.5)*1.0+(w2-.5)*.45-.16+(y-.5)*.25; k=k*(y*9).op('MINIMUM',1.); edge=(y.step(.86,.98)*q.step(.12,.6)); c=_mixc(k.step(.20,.26),_rgb('rim',rim),_rgb('col',col)); c=_mixc((k.step(.66,.74)+edge).op('MINIMUM',1.),c,_rgb('core',core)); return (k.step(.02,.09)+edge*.8).op('MINIMUM',1.)*_val('al',1.),c,(k.step(.5,.8)*1.2+edge*1.6+.8)*_val('e',e)
        s.m=energy(name,fn); M.add([(0,0,0)]*len(u),f,s.m,'x',True); s.o=fxo(M,name); attr(s.o,'uv',np.stack([u,v,0*u+len(name)*.7],1))
    def set(s,t,A,B,al=1.,ext=1.08):   # A,B: (NU,3), oldest first
        A=np.asarray(A); B=np.asarray(B); B=A+(B-A)*ext; P=A[None]*(1-np.linspace(0,1,s.NV)[:,None,None])+B[None]*np.linspace(0,1,s.NV)[:,None,None]; s.o.data.vertices.foreach_set('co',P.reshape(-1,3).astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=al<=.01; setm(s.m,t=t,al=al)
TRL=[Trail('TrailSword%d'%i) for i in range(3)]; TRD=Trail('TrailSwordDark',(.055,.006,.008),(.60,.022,.010),(.012,.003,.004),1.3); PTH={}
def path(fn,t0,t1,n=64):   # fn(time) puts the general and his sword where they are at that time and says (guard, point). asked once, remembered
    k=(fn.__name__,round(t0,3),round(t1,3))
    if k not in PTH:
        q=[]; 
        for x in np.linspace(t0,t1,n): keep=len(D2); a,b=fn(float(x)); del D2[keep:]; q.append((*a,*b))
        PTH[k]=np.array(q)
    return PTH[k]
def cut(i,t,fn,t0,t1,span=.20,al=1.,dark=True,w=1.):   # call it before the general is posed for this frame
    if not t0<t<t1+span*1.5: return
    P=path(fn,t0,t1); T_=np.linspace(t0,t1,len(P)); b=min(t,t1); a=max(t0,min(t-span,t1-.004)); x=np.linspace(a,b,Trail.NU); Q=np.stack([np.interp(x,T_,P[:,j]) for j in range(6)],1); k=al*(1-ss(t,t1+.03,t1+span*1.4)); A,B=Q[:,:3],Q[:,3:]; A=A+(B-A)*(1-.80*w); TRL[i].set(t,A,B,k); n=len(B)
    if dark: TRD.set(t*.8,A+(B-A)*.1+np.array([0,0,.10]),B*1.0+(B-A)*.10,.75*k,1.10)
    g=[int(n*f) for f in(.35,.6,.8,.96)]; [d2('warp',tuple(B[j]),kind='heat',r=3.2,k=.9*k) for j in g[1:]]; d2('trail',tuple(B[-1]),tuple(B[g[1]]),w=.55*k,col=(1,.72,.40),k=k); d2('trail',tuple(B[g[2]]),tuple(B[g[0]]),w=.40*k,col=(1,.20,.06),k=.7*k); u=MCR.u; j=(u[:,0]*(n-1)).astype(int); v=(B-A)*0; v[1:]=(B[1:]-B[:-1])/max(1e-3,(b-a)/n); q=(b-x[j])+(t-b); MCR.set(A[j]+(B[j]-A[j])*(.45+.6*u[:,1:2])+v[j]*(.10*u[:,2:3])*q[:,None]*3+(u[:,3:]-.5)*q[:,None]*9,.075*k*(.3+u[:,4])*np.exp(-q*3))
# ================================================================ the general
ALLM=7.
def rz(t,v,x,y,z=0.,yaw=0.,am=1.,pitch=None,roll=0.,wind=.25,marks=1.6,hot=0.,glow=1.,sc=None,sw=None,sayl=None,**f):
    """marks 0..7: how many groups of runes burn bright; hot: fire between the plates; sw: dict for sword10"""
    sc=sc or RZT['sc']
    if v is not None: pose(RZT,alive(v,t,RZT,am)); put(RZT,x,y,z,yaw=yaw,sc=sc) if pitch is None else body(RZT,x,y,z,yaw=yaw,pitch=pitch,roll=roll,sc=sc)
    for S,s in(('L',1),('R',-1)): P(RZT,'tail.'+S,.12+.10*sin(t*1.2+s)+.60*wind+.14*wind*sin(t*6.3+s),.04*s+.14*wind*sin(t*4.1)); P(RZT,'tip.'+S,.12+.14*sin(t*1.5+s*.7)+.50*wind+.22*wind*sin(t*7.7+s))
    k={**dict(angry=.85,lit=1),**f}; (say(RZT,t,sayl,**k) if sayl else face(RZT,t,**k)); REYE['Emission Strength'].default_value=1.15*glow+.25
    for i,I in enumerate(RMK): q=min(1.,max(0.,marks-i)); I['Emission Strength'].default_value=(.50+2.0*q*(.88+.12*sin(t*9+i*1.3)))*glow; I['Emission Color'].default_value=(1,.050+.10*q*max(0,marks/7-.5)*2,.008,1)
    [setm(m,hot=hot*.45*(.92+.08*sin(t*7))) for m in ROB]; setm(RCAP,e=1.1*glow+2.*hot) if RCAP.node_tree.nodes.get('e') else None; bpy.context.view_layer.update()
    if sw is not None: return sword10(t,**sw)
def sword10(t,dl=(0,-1,.12),roll=0.,sc=.78,g=1.,b=0.,fl=0.,hand='R'):   # b: 0 the slab, 1 what it becomes. fl: fire along it
    p=fist(RZT,hand); q=RZT.matrix_world.to_3x3()@(RZT.pose.bones['armL.'+hand].matrix@RZT.pose.bones['armL.'+hand].bone.matrix_local.inverted()).to_3x3(); q.normalize(); d=(q@V(dl)).normalized(); s=(q@V((1,0,0))); s=(s-d*(s@d)).normalized(); u=d.cross(s); k=sc*RZT.scale[0]; m=Matrix.Translation(p)@Matrix(((s.x,u.x,d.x),(s.y,u.y,d.y),(s.z,u.z,d.z))).to_4x4()@Matrix.Rotation(roll,4,'Z'); L=8.6
    CLV.hide_render=b>=.5; CLB.hide_render=b<.5; CLV.matrix_world=m@Matrix.Scale(k,4); CLB.matrix_world=m@Matrix.Scale(k*(.72+.28*min(1,b)),4); L=lerp(8.6,12.6*(.72+.28*b),float(b>=.5)); setm(CLM,t=t,hot=g*1.); setm(CLBM,t=t,hot=1.2+.7*g); tip=p+d*L*k; d2('glow',tuple(p+d*L*.55*k),r=L*.42*k,k=.20*min(1.6,g),col=(1,.12,.03))
    if fl>0: z=np.linspace(.18,1.0,26); n_=V(d).cross(cam.location-V(p)).normalized(); f_=abs(d[2])**2*.95; n_=n_*(1 if n_.z>=0 else -1); P_=np.array(p)[None]+np.array(d)[None]*(z*L*k)[:,None]; RFS.set(t,P_-np.array([0,0,.3]),(1.0+1.7*RFS.r[:,5])*fl*k,(.46+.25*RFS.r[:,4])*min(1.3,fl)*k,lean=tuple(n_*f_-V((0,0,.55*f_))),al=.92*min(1,fl))
    return tuple(p+d*1.4*k),tuple(tip)
def stuck(p,yaw=0.,b=0.,sc=1.17,lean=0.):   # the blade standing in the ground, point down at p
    o=CLB if b>=.5 else CLV; L=(12.6 if b>=.5 else 8.6)*sc; o.matrix_world=Matrix.Translation(V(p))@RZ(yaw)@RX(lean)@Matrix.Translation((0,0,L*.86))@RX(pi)@Matrix.Scale(sc,4); o.hide_render=False
ss2=lambda x,a,b:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def behind(T_,t,p,r,h,k=1.):   # a burning man whose front stays readable: tall flames at his back, only low ones at his feet
    q=T_.r; n=T_.n; f=(q[:,2]+t*(.55+.5*q[:,3]))%1; a=q[:,4]*2*pi+t*.3; e=np.clip(np.cos(a-math.atan2(cam.location.y-p[1],cam.location.x-p[0]))*1.8+.45,0,1); R=r*(1.12-.50*f)*(1+.18*e); f=f*(1-.93*e); y=np.sin(pi*np.clip(f*.9+.1,0,1)); T_.set(t,np.stack([p[0]+np.cos(a)*R,p[1]+np.sin(a)*R*.85,p[2]+f*h*.72-.2],1),h*(.30+.30*q[:,5])*y*k*(1-ss2(e,.25,.6)),r*.27*(.7+.6*q[:,0])*np.sin(pi*np.clip(f*.85+.15,0,1))*k)
def rzaura(t,k=1.,h=1.,b=2,smoke=1.,heat=1.):   # flames in two layers, black smoke turning, embers, lightning
    p=RZT.location; s=RZT.scale[0]; ba=math.atan2(cam.location.y-p.y,cam.location.x-p.x); ARD.set(t*.75,(p.x,p.y,p.z-.2),s*1.02,k*.8,.34*min(1,k),h); k>.35 and ARZ.set(t,(p.x,p.y,p.z),s*1.05,k*.9,.34*min(1,k),h); behind(RFA,t,(p.x,p.y,p.z+.1),2.3*s,7.4*s*h,.95*k); behind(RFC,t*.8,(p.x,p.y,p.z),2.9*s,8.6*s*h,1.05*k); MR.rise(t,(p.x,p.y,p.z),4.2*s,12*s*h,.045*s,.40,k); smoke and PK.set([(p.x+3.2*s*cos(i*2.4+t*.8),p.y+3.0*s*sin(i*2.4+t*.8),p.z+.4+8*s*h*((i*.37+t*.16)%1)) for i in range(26)],[(.55+.9*((i*.31)%1))*s*smoke*min(1,k)*(1-.92*ss(cos(i*2.4+t*.8-ba),-.35,.25)) for i in range(26)],[.45+.5*((i*.37+t*.16)%1) for i in range(26)])
    b and rarcs(t,(p.x,p.y,p.z+.6*s),2.3*s,6.*s*h,int(b*k*.7+.5),.042*s); d2('glow',(p.x,p.y,p.z+3.4*s),r=7*s*h,k=.30*k,col=(1,.11,.03)); heat and d2('warp',(p.x,p.y,p.z+3.6*s),kind='heat',r=7.5*s*h,k=.8*heat*k)
def darktrail(t,P_,w=.9,k=1.,n=12):   # what he drags through the air behind him. P_: newest first
    s=np.linspace(0,1,34); X_=np.array([tuple(p) for p in P_],float); u=np.linspace(0,1,len(X_)); C_=np.stack([np.interp(s,u,X_[:,i]) for i in range(3)],1); RDK.set([C_+np.stack([(.5+1.8*s)*np.sin(j*2.4+s*4+t*3)*.9,(.5+1.8*s)*np.cos(j*1.9+s*3+t*2)*.6,.8+(j%6)*1.5+np.sin(s*5+j+t*4)*.5],1) for j in range(n)],w*k*(np.sin(pi*np.clip(s*.92+.06,0,1))**.7)[None],t=t)
def wings10(t,k=1.,sp=1.,flap=0.,sc=1.,al=1.): c=RZT.matrix_world@(RZT.pose.bones['torso'].matrix@RZT.pose.bones['torso'].bone.matrix_local.inverted())@V((0,1.0,3.9)); s=RZT.scale[0]/1.5*sc; T_=WNG.set(t,c,RZT.rotation_euler.z,s,k,sp*.72-.16,1.5+.6*flap+.12*sin(t*2.6),al)   # a tall picture wants tall wings; d2('glow',tuple(c),r=15*s,k=.30*k,col=(1,.12,.03)); return T_
def phantom10(t,p,yaw=0.,sc=1.,k=1.,al=1.): PHA.location=p; PHA.rotation_euler=(.04*sin(t*.9),.03*sin(t*.7),yaw+.03*sin(t*.5)); PHA.scale=(sc,)*3; PHA.hide_render=k<=.02; setm(PHM,t=t,k=k,al=al)
def orbitrocks(tc,c,k=1.,r=(9,30),h=(1.,24.),sp=.5,n=84,sz=1.,shake=0.,t=0.):   # tc: the rocks' own time. returns where they are
    u=RKS.u[:n]; a=u[:,0]*2*pi+tc*sp*(1.3-u[:,2]*.8); R=r[0]+(r[1]-r[0])*u[:,2]**.8; z=h[0]+(h[1]-h[0])*u[:,3]; q=np.clip(k*1.8-u[:,4]*.8,0,1); q=q*q*(3-2*q); P_=np.stack([c[0]+np.cos(a)*R,c[1]+np.sin(a)*R,c[2]-1.6+(z+1.6+.6*np.sin(tc*1.1+u[:,5]*9))*q],1)+(shake*np.sin(t*np.array([47.,53.,61.])+u[:,5:8]*9)*.12 if shake else 0); RKS.set(P_,sz*(.35+1.35*u[:,6]**2.2)*np.minimum(1,q*3+.0)*(1-ss2(np.cos(a-math.atan2(cam.location.y-c[1],cam.location.x-c[0])),.86,.95)),tc*(u[:,5:8]-.5)*1.7+u[:,1:4]*6); return P_
def rockbolts(t,P_,n=5,col=(1,.17,.06),w=.10,k=1.):   # lightning goes from stone to stone
    g=random.Random(int(t*12)*17+5); m=len(P_)
    for _ in range(int(n*k+.5)):
        i=g.randrange(m); d=np.linalg.norm(P_-P_[i],axis=1); d[i]=1e9; j=int(np.argsort(d)[g.randrange(1,4)]); d2('bolt',tuple(P_[i]),tuple(P_[j]),w=w,col=col,seed=g.randrange(9999),j=.22)
def slabs(t,t0,c,r=(3.,12.),h=3.2,n=54,k=1.,hold=9.,sz=1.):   # the crust breaks and stands up around him
    q=t-t0
    if q<=0: return
    u=SLB.u[:n]; a=np.arange(n)*2.399; R=r[0]+(r[1]-r[0])*u[:,0]; e=np.clip(q*2.2-R/r[1]*.8,0,1); e=1-(1-e)**3; f=ss(q,hold,hold+1.2); z=h*(.15+.85*u[:,1])*e*k*(1-f)+.25*np.sin(t*1.7+u[:,3]*9)*e*k; SLB.set(np.stack([c[0]+np.cos(a)*R*(1+.06*e),c[1]+np.sin(a)*R*(1+.06*e),c[2]-1.0+z+.6*e],1),sz*(.55+1.1*u[:,2])*np.minimum(1,e*3)*(1-.72*ss2(np.cos(a-math.atan2(cam.location.y-c[1],cam.location.x-c[0])),.2,.75)),np.stack([u[:,4]*6,.7*e*np.sin(a)+u[:,5]*.6,a+.5*e],1))
def firewall(t,t0,c,rad,k=1.,h=5.,a0=0.,a1=2*pi,w=.9,T_=RFB):   # a ring of fire standing on the ground
    n=T_.n; u=T_.r; a=a0+(a1-a0)*(np.arange(n)+u[:,0]*.8)/n; T_.set(t,np.stack([c[0]+np.cos(a)*rad*(1+.05*u[:,1]),c[1]+np.sin(a)*rad*(1+.05*u[:,1]),0*a+c[2]-.2],1),h*(.45+.85*u[:,5])*k*(.85+.15*np.sin(t*11+u[:,2]*20)),w*(.7+.6*u[:,4])*min(1.4,rad*.10+.5)*k,al=.94*min(1,k*1.5))
def spiralfire(t,c,k=1.,h=16.,r=4.2,tw=2.3):   # fire that climbs him in a double screw, soot between the strands, and a hedge of flames behind him so that he stands dark in front of it
    q=np.linspace(0,1,40); w=(np.sin(pi*np.clip(q*.94+.04,0,1))**.8)
    ca=math.atan2(cam.location.y-c[1],cam.location.x-c[0]); thin=lambda j,x,ph_:1-.80*ss2(np.cos(j*pi+x*tw*2*pi-t*3.2+ph_-ca),.0,.65)*(1-ss2(x,.62,.80))   # in front of him it is only threads
    f=lambda j,n,x,dr,ph_: (lambda a,R:np.stack([c[0]+np.cos(a)*R,c[1]+np.sin(a)*R,c[2]+x*h*k+.30*np.sin(x*17+j*2+t*6)*x],1))(j*pi+dr*.10+x*tw*2*pi-t*3.2+ph_,r*(1.12-.45*x+.30*np.sin(x*pi))+.32*dr*np.sin(x*9+t*5+dr))
    RCR.set([f(j%2,2,q,j//2,0.) for j in range(8)],np.stack([w*k*(.34,.22,.13,.07)[j//2]*thin(j%2,q,0.) for j in range(8)]),t=t); s=np.linspace(0,1,34); ws=(np.sin(pi*np.clip(s*.94+.04,0,1))**.8); RDK.set([f(j%2,2,s,j//2,.42) for j in range(6)],np.stack([ws*k*(.40,.26,.14)[j//2]*thin(j%2,s,.42) for j in range(6)]),t=t)
    b=math.atan2(c[1]-cam.location.y,c[0]-cam.location.x); firewall(t,0,c,r*1.25,.95*min(1,k),6.,b-1.45,b+1.45,.62)
def streams(t,rig,k=1.,n=5,R_=RT,w=.16,seed=0):   # energy running round both his arms, shoulder to fist
    s=np.linspace(0,1,34); L=[]
    for S,sd in(('L',1),('R',-1)):
        a=V(at(rig,'armU.'+S,(sd*rig['ax'],0,4.1))); b=V(at(rig,'armL.'+S,(sd*rig['ax'],0,3.0))); c=V(fist(rig,S)); X_=np.array([tuple(a),tuple(a.lerp(b,.5)),tuple(b),tuple(b.lerp(c,.5)),tuple(c)]); C_=np.stack([np.interp(s,np.linspace(0,1,5),X_[:,i]) for i in range(3)],1); d=C_[-1]-C_[0]; d/=np.linalg.norm(d)+1e-9; e=np.cross(d,[.3,.2,.93]); e/=np.linalg.norm(e); f=np.cross(d,e); q=rig.scale[0]*.95
        for j in range(n): h=j*2*pi/n+s*7.5-t*7+seed; L.append(C_+e*(np.cos(h)*q*(1.1-.2*s))[:,None]+f*(np.sin(h)*q*(1.1-.2*s))[:,None])
    R_.set(L,w*k*(np.sin(pi*np.clip(s*.94+.03,0,1))**.5)[None],t=t)
# his eyes: the colour he was born with, and what comes up behind it
IRM=[m for m in KA.children[0].data.materials if m.name.startswith(('iris','ring'))]; IR0=[(tuple(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value)[:3],m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value) for m in IRM]; assert IRM
def iris(g):
    for m,(c,e) in zip(IRM,IR0): I=m.node_tree.nodes['Principled BSDF'].inputs; q=mix(c,(1,.36,.025) if m.name[0]=='i' else (1,.60,.11),g); I['Base Color'].default_value=(*q,1); I['Emission Color'].default_value=(*mix(c,(1,.56,.08),g),1); I['Emission Strength'].default_value=e+.9*g
# ================================================================ the plain
def battle_(t,a='war10',b=None,k=0,amb=.8,lit=0.,lr=0.,cx=0.,cy=0.,scar=None,gold=0.,gr=60.,tc=None,bend=0.,dg=0.,moon=1.,fl=None,dome=1.,glyph=1.,rune=.6,bolt=1.):
    """tc: the clock of everything that floats (it can stop); scar: (x,y,dx,dy,length,heat,width); gold: whose fire is in the cracks; bend, dg: what the sky does"""
    show('battle'); iris(GOLD10(t)); mood(t,a,b,k); tc=t if tc is None else tc; q=(stormbolts(t,k=bolt) if bolt else 0.)+flash9(t) if fl is None else fl; stage.bg.inputs[1].default_value*=1+.8*q; SU_=bpy.data.objects['Sun'].data; SU_.energy*=1+.5*q; s=scar or (0,-900,0,1,0,0,1.)
    setm(MV['bgr'],t=t,amb=amb,lit=lit,lr=lr,cx=cx,cy=cy,sx=s[0],sy=s[1],dx=s[2],dy=s[3],sl=s[4],sk=s[5],sw=s[6],gold=gold,gr=gr); setm(MV['riv10'],t=t); setm(MV['sea10'],t=t); setm(MV['plume'],t=tc); setm(MV['dome'],t=tc,bend=bend,gold=dg,moon=moon,fl=q,e=dome); setm(MV['glyph'],t=tc,al=glyph,gold=gold*.9); setm(MV['rune10'],lit=rune,red=1.)
    for o,z,i,a_ in MV['isl10']: o.location.z=z+1.6*sin(tc*.27+i*1.7); o.rotation_euler=(.03*sin(tc*.3+i),.03*cos(tc*.23+i*2),a_+tc*.025*(1 if i%2 else -1))
    if tc==t: V9=MV['volc10']; ps,sz,ag=[],[],[]; [(ps.append((x+40*f*f+5*sin(i*2+j),y-10*f,h+150*f)),sz.append(12+40*f),ag.append(.18+.75*f)) for j,(x,y,h,r_) in enumerate(V9[:3]) for i in range(8) for f in[(t*.05+i/8+j*.17)%1]]; PV2.set(ps,sz,ag)
STB=((-160,300,190),(120,360,220),(30,420,240),(-60,-420,170),(110,-380,180),(-190,-260,150),(220,120,170),(-240,120,170))
def stormbolts(t,every=1.05,k=1.):   # red lightning in the clouds, never twice in the same place
    i=int(t//every); q=t-i*every; g=random.Random(i*7+11); f=math.exp(-q*8)+.6*math.exp(-((q-.12)/.03)**2)
    if q<.24:
        for _ in range(2):
            x,y,z=STB[g.randrange(len(STB))]; x+=g.uniform(-30,30); a=(x,y,z+40); b=(x+g.uniform(-50,50),y,max(-10,z-140-g.uniform(0,40))); [d2('bolt',a,b,w=1.1,col=(1,.20,.09),seed=i*31+j+int(t*24)*7,j=.13) for j in range(2)]; d2('glow',(x,y,z),r=120,k=.45*f*k,col=(1,.12,.05))
    return f*k*(q<.5)
def erupt(t,i,t0,k=1.):   # one of the mountains answers
    x,y,h,r=MV['volc10'][i]; q=t-t0
    if 0<q<4: d2('glow',(x,y,h+20),r=130*k,k=.9*bump(q,0,.12,.4,2.6),col=(1,.26,.06)); n=26; u=RKM.u[:n]; f=np.minimum(q*(.8+.5*u[:,1]),3.); a=u[:,0]*6.28; RKM.set(np.stack([x+np.cos(a)*34*f*u[:,2],y+np.sin(a)*34*f*u[:,2],h+(95+60*u[:,3])*f*.9-42*f*f],1),5.+7*u[:,4],u[:,4:7]*9+t); [d2('flare',(x+cos(a_)*30*f_*u_,y+sin(a_)*30*f_*u_,h+(95+60*w_)*f_*.9-42*f_*f_),r=16,k=.8*(1-q/4),col=(1,.40,.10)) for a_,f_,u_,w_ in zip(a[:12],f[:12],u[:12,2],u[:12,3])]
def floaters(tc,k=1.): return orbitrocks(tc,(0,0,2),k,(24,58),(2.,30.),.03,84,1.5)   # pieces of the land that forgot to fall
def ash(t,c=(0,0,0),r=16,k=1.): ME.rise(t,c,r,12,.035,.10,k); MR2.rise(t,c,r*.9,10,.040,.13,k)
# ================================================================ the power of origin
def arm10(t,p0=.2,al=1.,e=3.2): setm(MK,k=p0,al=al,e=e)
def handp(): return at(KA,'armL.R',(-KA['ax'],-.15,1.75))
def origin10(t,p,k=1.,s=1.,seals=3,rib=.55,red=1.,face_=0.,star=1.):   # gold that has night in it: seals turning about a point, black ribbons with golden edges, stars, crimson that has been let in
    p=V(p); q=np.linspace(0,1,40)
    if rib:
        f=lambda j,n,R0,h,sp,tw:[(p.x+cos(j*2*pi/n+x*tw+t*sp)*R0*s*(.35+.9*sin(pi*min(1,x*.9+.1))),p.y+sin(j*2*pi/n+x*tw+t*sp)*R0*s*(.35+.9*sin(pi*min(1,x*.9+.1))),p.z+(x-.5)*h*s+.35*s*sin(j*1.9+t*2+x*5)) for x in q]
        env=(np.sin(pi*np.clip(q*.96+.02,0,1))**.7)[None]; RBK.set([f(j,5,2.5,7.4,1.5,5.0) for j in range(5)],.26*s*k*rib*env,t=t); RGO.set([f(j,5,2.9,8.6,-1.9,-4.4) for j in range(5)],.10*s*k*rib*env,t=t); red and RCR.set([f(j+.5,4,2.3,6.6,2.4,5.8) for j in range(4)],.13*s*k*rib*red*env,t=t)
    for i in range(min(seals,3)): SOR[i].o.rotation_mode='XYZ'; SOR[i].set(t,p,(1.5+.95*i)*s*(.3+.7*k),0,k,.85*k); SOR[i].o.rotation_euler=((RZ(face_+.5*sin(t*.6+i))@RX(.5*i*sin(t*.5+i))@RY(t*(1.1,-.7,.45)[i]))).to_euler()
    star and MST.rise(t,(p.x,p.y,p.z-2.4*s),2.9*s,5.6*s,.035*s,.22,k*star); d2('warp',tuple(p),kind='swirl',r=3.6*s,k=.16*k); d2('warp',tuple(p),kind='pinch',r=2.6*s,k=.22*k)
def garcs(t,p,r,h,n=4,w=.05,seed=3): arcs(t,p,r,h,(1,.80,.36),n,w,seed)
def aura10(t,k=1.,sc=1.,b=2):   # layered: black outside, gold inside it, a rim that is almost white
    p=KA.location; AK.set(t*.6,(p.x,p.y,p.z-.1),1.22*sc,k*.9,.42*k); AG.set(t,(p.x,p.y,p.z),1.0*sc,k,.55*k); k>.4 and AVG.set(t*.8,(p.x,p.y,p.z-.15),1.12*sc,k,.60*k); MG.rise(t,(p.x,p.y,p.z),3.6*sc,9*sc,.04,.40,k); b and garcs(t,(p.x,p.y,p.z+.5),1.7*sc,6*sc,int(b*k+.5),.05); d2('glow',(p.x,p.y,p.z+3.2),r=6*sc,k=.30*k,col=(1,.62,.20)); lit((1,.62,.14),5.*k)
AVG=Aura('AuraNight',(.014,.009,.010),(1,.50,.12),1.3,2.3,9.4)
def rings10(t,t0,c,r=60.,n=3,dt=.16,life=2.0,al=1.,both=True):   # written rings that run away over the land, gold one way, crimson the other
    for i in range(min(6,n*2 if both else n)):
        j=i//2 if both else i; q=(t-t0-dt*j-(.08 if both and i%2 else 0))/life
        if 0<q<1: S_=SRG[i if both else i*2]; S_.set(t,(c[0],c[1],c[2]+.25+.12*i+(1.4*j)),max(.4,r*(1-(1-q)**2.2)),(t*.5 if i%2==0 else -t*.5),1.2,al*(1-q)**.6,flat=True)
def me10(t,v,x,y,z=0.,yaw=0.,am=1.,wind=.2,**k): me(t,v,x,y,z,yaw,am,wind=wind,**k)
def gho(t,f,n=4,dt=.030,al=.55):   # where he was a moment ago, and the moment before. f(rig,time)
    for i in range(n): ghost(i,lambda g,i=i:f(g,t-dt*(i+1)),al*(1-i/n)**1.2)
# ================================================================ the guards of the hall, and the door
def _guards():
    D=[]
    for j,i in enumerate((0,2,3,5)):
        r=cast9.soldier9(i); r['s']=j*.7; r['ax']=1.5; pose(r,B(t=(.02,0,0),h=(.06,0,0),l=(.05,.12,0),r=(.55,.12,0),el=.15,er=.95,a=(.03,.08),b=(-.03,.08))); face(r,0.,angry=.6,lit=1); bpy.context.view_layer.update(); o=r.children[0]; dg=bpy.context.evaluated_depsgraph_get(); me_=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg); [me_.materials.append(m) for m in o.data.materials if len(me_.materials)<len(o.data.materials)]; g=bpy.data.objects.new('Guard%d'%j,me_); SC.collection.objects.link(g); D.append(g); [bpy.data.objects.remove(c,do_unlink=True) for c in list(r.children)]; bpy.data.objects.remove(r,do_unlink=True)
    MV['guard']=[]; M=C.Mesh(); sp=mat('gd_spear',(.10,.065,.060),.3,metal=.9); se=mat('h9_seam',(1,.05,.012),.4,emit=1.8); M.tube([(0,0,0),(0,0,9.2)],.10,sp,'x',n=6); add(M,horn([(0,0,9.0),(0,0,10.4),(0,0,12.2)],.34,0,4,8,.8),sp,'x'); [add(M,horn([(s*.1,0,9.2),(s*.7,0,9.6),(s*.6,0,10.6)],.14,0,5,7),sp,'x') for s in(-1,1)]; M.ball((0,0,9.1),.16,se,'x'); S_=static(M,'GuardSpear'); S_.location=(0,-900,0)
    for j in range(12):
        for s in(-1,1): y=-50+8.6*j; o=again(D[(j*2+(s>0))%4],'hall9',(s*20.2,y,0),-s*pi/2,1.45,'Gd%d_%d'%(j,s)); q=again(S_,'hall9',(s*18.0,y+s*2.4,0),0,1.25,'GdS%d_%d'%(j,s)); MV['guard'].append((o,q,j*1.7+s,-s*pi/2))
    [bpy.data.objects.remove(o,do_unlink=True) for o in [*D,S_]]
_guards()
def hall_10(t,a='eye10',b=None,k=0,door=0.,back=1.,gsm=1.,**q):   # door: 0 shut .. 1 open
    iris(0.); hall_9(t,a,b,k,**q); MR2.rise(t,(0,34,0),17,24,.05,.07,1.); planted((9.2,TY-1.2,TZ-2.2),0.,1.45); c=cam.matrix_world.translation; y=min(max(c.y+(22 if c.y<20 else -4),-62),44); gsm and PR2.set([((6.5+9*((i*.618)%1))*(1 if i%2 else -1)+sin(t*.2+i),y-16+34*((i*.37)%1)+cos(t*.17+i),.05+.55*((i*.29+t*.03)%1)) for i in range(26)],[(1.1+1.1*((i*.31)%1))*gsm for i in range(26)],[.62+.33*((i*.7+t*.05)%1) for i in range(26)],((.016,.008,.014),(.044,.018,.030),(.17,.030,.030))); setm(MV['h10riv'],t=t); setm(MV['beyond'],t=t,e=back*(.25+.75*ss(door,0,.5)))
    for o,s in MV['leaf10']: o.rotation_euler=(0,0,s*1.75*door)
    for o,q_,i,y in MV['guard']: o.rotation_euler.z=y+.03*sin(t*.7+i); o.scale.z=1.45*(1+.006*sin(t*2.1+i))
    c=cam.matrix_world.translation; [d2('glow',p,r=11,k=.22,col=(1,.30,.07)) for p in sorted(MV['molt'],key=lambda p:abs(p[1]-c.y-18*(1 if c.y<20 else -1)))[:4]]
PJ=sorted(os.path.join(W+'/proj',f) for f in os.listdir(W+'/proj')) if os.path.isdir(W+'/proj') else []
def _proj():   # a window of light onto what is happening outside. shows real pictures of the fight
    def fn():
        x,y,z=_attr('uv'); m=X.nt.nodes.new('ShaderNodeTexImage'); m.name='pic'; m.extension='EXTEND'; m.image=bpy.data.images.load(PJ[0]) if PJ else bpy.data.images.new('none',8,8); X.link(_v(x,y,0),m.inputs[0]); t=_val('t'); e=((x-.5).abs()*2).op('MAXIMUM',(y-.5).abs()*2); w=_noise(_v(x*3,y*3-t*.4,t*.3),2.,4,.8); ln=((y*170+t*3).sin()*.5+.5)*.16; r_=(e+(w-.5)*.34); a=(1-r_.step(.80,.98))*.93*(1-ln); ed=(1-(r_-.86).abs()/.07).op('MAXIMUM',0.); return ((a+ed)*_val('al',1.)).op('MINIMUM',1.),_mixc(ed.op('MINIMUM',1.),X(m.outputs[0]),_mixc(_val('gold',0.),_rgb('ec',(1,.10,.02)),_rgb('eg',(1,.66,.22)))),1.25+ed*2.2
    m=energy('projection',fn); M=C.Mesh(); M.add([(-1,0,-1.45),(1,0,-1.45),(1,0,1.45),(-1,0,1.45)],[[0,1,2,3]],m,'x'); o=fxo(M,'Projection'); attr(o,'uv',[(1,0,0),(0,0,0),(0,1,0),(1,1,0)]); return o,m
PRJ,PRM=_proj()
def project(t,p,r,yaw=0.,f=0.,al=1.,gold=0.,flip=False):   # f: seconds into the recording
    PRJ.location=p; PRJ.rotation_euler=(0,0,yaw); PRJ.scale=(-r if flip else r,r,r); PRJ.hide_render=al<=.01; setm(PRM,t=t,al=al,gold=gold); SINF[3].set(t,V(p)+V((0,.3,0)),r*1.95,t*.25,1.2,.75*al,face=yaw); d2('glow',tuple(p),r=r*2.2,k=.30*al,col=(1,.30+.3*gold,.08+.1*gold))
    if PJ:
        q=PJ[min(len(PJ)-1,max(0,int(f*20)))]; im=PRM.node_tree.nodes['pic'].image
        if im.filepath!=q: im.filepath=q; im.reload()
