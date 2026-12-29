"""FALLEN STAR, Episode 2: Heaven's Executioner. Shot by shot. film6.py render OUT START END STEP [scale%] | film6.py times OUT t,t,t [scale%] | film6.py plan
Cast, effects, moods and helpers are Episode 1's own: the first part of film5.py is run here on the new places."""
import os,sys,re; F_=os.path.dirname(os.path.abspath(__file__)); F5_=F_+'/../film5'; sys.path[:0]=[F_,F5_,F_+'/../film4']
SRC=open(F5_+'/film5.py').read(); _a,_b=SRC.split('# ================================================================ 1. the hook')
exec(compile(_a.replace('from world5 import *','from world6 import *').replace('build5()','build6()'),'film5.py','exec'),globals()); import cast6
def borrow(*names):   # helpers further down in Episode 1, taken as they are
    L=_b.split('\n')
    for n in names:
        i=next(k for k,l in enumerate(L) if l.startswith(n)); j=i+1
        while j<len(L) and L[j].startswith(' '): j+=1
        exec(compile('\n'.join(L[i:j]),'film5.py','exec'),globals())
vi=S_('@village'); fz=rz
borrow('def folk_','def kids','HIPS=','for _k in','SLASHD=','SLASHU=','SLASHS=','WINDS=','SIDESTEP=','LEANB=','def prone','ANG=','RAISE=','ROARS=','BRACE=','def first','def rising','def mandala','CASTP=','def palm','def gather','KNE=','HALFUP=','CRY=','RUBB=','SEAT=','SG_=','def star_','def upright')
# ================================================================ the angel of war
AZ=cast(cast6.azrael(),1.42,1.18); AZ['ax']=1.64
WZ=[cast6.firewings('WingsFire%d'%i,cast6.flamewing('f_fire%d'%i),30+i,z,tl,(.46,.74+.14*i,3.8-.5*i)) for i,(z,tl) in enumerate(((1.42,.46),(1.26,-.10),(1.0,-.66)))]
WG=cast6.firewings('WingsGhost',cast6.flamewing('f_ghost',((.40,.16,.01),(1,.50,.06),(1,.76,.28),(1,.97,.85))),44,1.5,.32,(.42,.74,3.7)); WG.F[WG.F[:,0]<0,3]*=np.random.default_rng(3).choice([.18,.35,1.],size=int((WG.F[:,0]<0).sum()),p=[.4,.3,.3])   # what is left of his own: light, and one of the two is torn
WB=cast6.warblade()
_seg=_a[_a.index('def _lblade'):_a.index('def _giant')]
for _x,_y in(('_lblade','_rblade'),("'lightblade'","'redblade'"),("'LightBlade'","'RedBlade'"),('(1,.50,.06)','(1,.040,.005)'),('(1,.97,.84)','(1,.60,.18)')): _seg=_seg.replace(_x,_y)
exec(_seg); RBL,RBM=_rblade()
REDF=((.20,.004,.003),(1,.045,.006),(1,.56,.13)); REDC=((.10,.012,.010),(.88,.055,.012),(1,.52,.13)); RD=(1,.13,.03); RC=(1,.72,.34); RG_=(1,.40,.08); BLK=((.022,.018,.020),(.075,.055,.055),(.26,.10,.07))
RF=Tongues('FireRed',48,REDF,2.0); RF2=Tongues('FireRedBlade',30,REDF,2.0); RF3=Tongues('FireRedGround',46,REDF,2.1); AR=Aura('AuraRed',(1,.04,.006),(1,.42,.08),1.9)
SR=[Slash('SlashRed%d'%i,(1,.035,.005),(1,.62,.20),2.7) for i in range(3)]; CR_=[Slash('Crescent%d'%i,(1,.030,.004),(1,.58,.16),2.9) for i in range(7)]
RR=[Solid('RingRed%d'%i,'ring',(1,.045,.006),(1,.60,.18),2.3) for i in range(3)]; DR=Solid('DomeRed','dome',(1,.045,.006),(1,.52,.12),1.9); OR=Solid('OrbRed','orb',(1,.06,.008),(1,.66,.22),2.6); ORC=Solid('OrbRedCore','orb',(1,.50,.12),(1,.95,.80),3.0); BR=Solid('BeamRed','tube',(1,.045,.006),(1,.58,.18),2.4)
PR=Puffs('BlastRed',32,REDC,1.7); PR2=Puffs('BlastRed2',26,REDC,1.7); PK=Puffs('SmokeBlack',30,BLK); PRT=Seal('SPortal',sg+'portal.png',(1,.035,.004),1.15); PRT2=Seal('SPortal2',sg+'portal.png',(1,.05,.006),1.0); WS=[Seal('SWar%d'%i,sg+'war.png',(1,.035,.004),1.0) for i in range(3)]
[setm(q.m,core=(1,.24,.035)) for q in(PRT,PRT2,*WS)]
MR=Motes('MRed',150,(1,.10,.015)); MR2=Motes('MRed2',90,(1,.34,.06)); RT=Ribbon('TrailRed',26,34,(1,.045,.006),2.7,1,(1,.66,.24)); RLR=Ribbon('LinesRed',40,14,(1,.07,.01),2.4,0); SRD=Shards('RedShards',90,mat('sh_red',(1,.09,.012),.3,emit=2.2),False)
FR=Feathers(46,cast6.flamewing('f_loose',((.22,.004,.003),(.95,.022,.004),(1,.09,.010),(1,.20,.02))),'FeathersFire')
MD.update(
sunset=((1,.60,.28),(.88,.56,.42),(.27,.33,.56),(1,.72,.44),.8,0.,.86,(1.12,.25,-.9),4.4,(1,.66,.36)),
omen=((.90,.24,.14),(.32,.13,.20),(.075,.055,.15),(1,.24,.12),1.,0.,.70,(1.05,.25,-.9),2.5,(1,.62,.52)),
ruin=((.92,.54,.32),(.38,.31,.33),(.11,.13,.21),(.95,.6,.42),.8,.05,.78,(.75,.40,-.55),3.7,(1,.76,.54)),
war=((.80,.25,.13),(.24,.18,.24),(.060,.070,.125),(1,.28,.12),1.,.15,.66,(.72,.42,-.45),2.9,(.88,.84,.96)),
cold=((.36,.45,.60),(.15,.20,.31),(.05,.07,.15),(.5,.6,.9),.8,.3,.66,(.72,.42,-.45),2.1,(.74,.86,1)),
wake=((1,.60,.20),(.26,.17,.12),(.05,.042,.06),(1,.6,.25),1.,.35,.58,(.72,.42,-.45),2.0,(1,.76,.40)),
redhall=((1,.36,.16),(.40,.20,.24),(.13,.09,.18),(1,.5,.3),.3,.1,.40,(.75,.75,0),1.5,(1,.62,.42)),
redsky=((1,.20,.07),(.34,.06,.05),(.06,.02,.035),(1,.20,.08),1.,.5,.8,(1.2,.1,0),3.2,(1,.42,.22)))
def wz(t,sp=1.,fl=.12,g=1.,e=1.25,lag=0.,beat=3.0,am=.09): [w.set(AZ,t,min(1.05,sp*(1-.04*i)),fl*(1-.25*i)+am*sin(t*beat-i*.7),lag,g,e) for i,w in enumerate(WZ)]
def zfire(t,k=1.,n=48):   # the wings never stop burning
    p=np.concatenate([w.sparks(m) for w,m in zip(WZ,(22,15,11))]); s=AZ.scale[0]/1.42; RF.set(t,p-np.array([0,0,.5]),(1.1+1.8*RF.r[:,5])*k*s*1.15,.50*s*k,lean=(0,0,0),al=.92*min(1,k)); q=AZ.location; MR.rise(t,(q.x,q.y,q.z+1),6,12,.075,.30,k); d2('glow',(q.x,q.y,q.z+6*s),r=11*s,k=.17*k,col=(1,.17,.045))
def zsword(t,fl=1.,L=0.,dl=(0,-1,.12),roll=1.15,sc=.80,off=0.):   # fl: how hard the edge burns, L: a second blade made of nothing but fire
    p=fist(AZ); q=AZ.matrix_world.to_3x3()@(AZ.pose.bones['armL.R'].matrix@AZ.pose.bones['armL.R'].bone.matrix_local.inverted()).to_3x3(); d=(q@V(dl)).normalized(); s=(q@V((1,0,0))); s=(s-d*(s@d)).normalized(); u=d.cross(s); m=Matrix.Translation(p)@Matrix(((s.x,u.x,d.x),(s.y,u.y,d.y),(s.z,u.z,d.z))).to_4x4()@Matrix.Rotation(roll,4,'Z')@Matrix.Scale(sc*AZ.scale[0]/1.42,4); WB.matrix_world=m; WB.hide_render=False; g=sc*AZ.scale[0]/1.42
    if fl>.02: z=1.6+8.4*np.linspace(0,1,30)**.9*(1+.9*L); P_=np.array(p)[None]+np.array(d)[None]*(z*g)[:,None]; RF2.set(t,P_-np.array([0,0,.35]),(1.0+1.5*RF2.r[:,5])*fl*(1+.5*L),(.40+.25*RF2.r[:,4])*min(1.3,fl)*(1+.3*L),al=.92*min(1,fl))
    if L>.02: RBL.matrix_world=m@Matrix.Translation((0,0,2.0))@Matrix.Diagonal((2.2+.9*L,2.2+.9*L,9+9*L,1)); RBL.hide_render=False; setm(RBM,t=t,al=.95)
    ti=p+d*10*g; d2('glow',p+d*6*g,r=4.6+3*L,k=.42*min(1,fl)+.3*min(1,L),col=(1,.18,.045)); return p,d,ti
def az(t,v,x,y,z=0.,yaw=0.,am=1.2,sp=1.,fl=.12,k=1.,pitch=None,lag=0.,beat=3.,g=1.,roll_=0.,**f):
    pose(AZ,alive(v,t,AZ,am))
    if pitch is None: put(AZ,x,y,z,yaw=yaw,sc=AZ['sc'])
    else: body(AZ,x,y,z,yaw=yaw,pitch=pitch,roll=roll_)
    face(AZ,t,**{**dict(angry=.8),**f}); wz(t,sp,fl,g,1.25,lag,beat); k>0 and zfire(t,k)
def rswing(*a,**k):
    global SL
    q=SL; SL=SR
    try: swing(*a,**k)
    finally: SL=q
def rhit(t,t0,p,r=3.,k=1.): hit(t,t0,p,RD,r,k,RC)
def cres(i,t,p,d,s,R_=3.2,al=1.,w=.55,a=1.05): d=V(d).normalized(); s=V(s).normalized(); CR_[i].set(t,V(p)-d*R_,d,s,R_,-a,a,w,al); d2('glow',p,r=R_*1.3,k=.45*al,col=(1,.15,.04))   # a blade of fire with nobody holding it
def rbang(P_,S__,R_,t,t0,p,r=5.,smk=True):
    P_.blast(t,t0,p,r*1.5,1.0,1.0,24); smk and PK.blast(t,t0+.10,p,r*1.5,2.0,1.2,14); S__.burst(t,t0,p,10,18,.26,40); shock(R_,t,t0,(p[0],p[1],p[2]+.3),r*2.0,.55); rhit(t,t0,(p[0],p[1],p[2]+1),r*.75,.9); d2('glow',(p[0],p[1],p[2]+1.5),r=r*1.9,k=1.1*bump(t-t0,-.01,.02,.10,.45),col=(1,.24,.06))
def rarcs(t,p,r,h,n=4,w=.07,seed=0): arcs(t,p,r,h,(1,.16,.05),n,w,seed)
# ================================================================ the ruins, and everything that happens to them
KF=(0.,9.); KB=(0.,-10.); ZS=-3.2; ch=S_('@charge'); sl=S_('@slow'); AU=S_('@aura')+.52
HIT1=f1+1.62; TREE_HIT=f1+3.55; TREE_DOWN=f1+5.35; CUTC=f1+7.45; KICK=f1+8.55; BL=[f2+1.55+.46*i for i in range(6)]; SUN=f2+6.95; GREAT_HIT=bu+3.62; BM=bu+1.20
BLP=[(-8.5,-13),(-3.4,-17.5),(-1.2,-11.5),(3.4,-17.),(6.6,-12.2),(10.2,-16)]; SUNP=(2.,-22.)
SPOTS=((HIT1,(0,-1.4),4.6,1.),(BL[1],BLP[1],3.4,.9),(BL[3],BLP[3],3.4,.9),(BL[4],BLP[4],3.2,.9),(SUN,SUNP,11.,1.2),(TREE_HIT,(7.2,5.5),2.6,.6))
CRAT=((HIT1,(0,-1.4),2.3),(BL[1],BLP[1],1.5),(BL[3],BLP[3],1.6),(BL[4],BLP[4],1.3),(SUN,SUNP,5.4))
CEV=((3,TREE_DOWN-.30,(.70,-.71),1.15),(2,CUTC+.10,(-.95,.30),1.5),(0,SUN+.45,(-.8,.6),1.25),(1,SUN+.38,(.85,.5),1.2),(8,GREAT_HIT+.35,(-.8,-.6),1.3),(9,GREAT_HIT+.48,(.85,-.5),1.3))
def ruins_(t,a='ruin',b=None,k=0,wind=.5,lean=None,crk=0.,gold=0.,rune=0.,heat=1.,brd=0):
    """lean: (centre, strength) everything rooted is pushed away from there; crk: fire in every crack of the old floor; gold: whose fire it is"""
    show('ruins'); mood(t,a,b,k); mt=MV['ruinm']; d={}
    for i,(t0,(x,y),r,h) in enumerate(SPOTS): on=t>=t0; q=t-t0; d.update({'x%d'%i:x if on else 0.,'y%d'%i:y if on else -300.,'r%d'%i:r*ez(-.02,.25,q) if on else 1.,'h%d'%i:h*heat*(.25+.75*math.exp(-q*.35)) if on else 0.})
    setm(mt,crk=crk,gold=gold,**d); setm(MV['runem'],lit=rune,gold=gold); setm(MV['gatem'],lit=rune*(1-gold))
    broke=t>=GREAT_HIT; [setattr(o,'hide_render',broke if n in('Gate','GateSign') else not broke) for n in('Gate','GateSign','GateBroken') for o in[bpy.data.objects[n]]]
    for o,(t0,(x,y),s) in zip(MV['crat'],CRAT): q=t-t0; z=ez(0,.14,q); o.location=(x,y,rz(x,y)-.02-.6*(1-z)) if q>=0 else (0,0,-60); o.scale=(s*(.5+.5*z),s*(.5+.5*z),s*(.7+.3*z))
    for j,o in enumerate(MV['crat'][len(CRAT):]): o.location=(0,0,-60)
    o,zc=MV['cut']; q=t-TREE_HIT; L_=V((*CUT,rz(*CUT)-.05)); setm(MV['cutm'],hot=0. if q<0 else 1.2*math.exp(-q*.30))   # it stands, it slides, it goes
    if q>0:
        sl_=.55*ei(.05,.55,q,2); an=1.50*ei(.40,TREE_DOWN-TREE_HIT,q,2.4); an-=.05*math.exp(-max(0,t-TREE_DOWN)*5)*abs(sin((t-TREE_DOWN)*14))*(t>TREE_DOWN); ax=V((.72,.70,0)); R=Matrix.Rotation(an,3,ax); pv=V((0,0,zc)); o.rotation_quaternion=R.to_quaternion(); o.location=L_+pv-R@pv+V((-.38,0,-.16))*sl_+V((.7,-.71,0))*1.1*ss(an,.2,1.2)
    else: o.rotation_quaternion=(1,0,0,0); o.location=L_
    for j,t0,dr,T_ in CEV:
        a_,o,z,h=MV['rcol'][j]; q=(t-t0)/T_; B0=a_.location; Rz=Matrix.Rotation(j*.7,3,'Z')
        if q<=0: o.rotation_quaternion=Rz.to_quaternion(); o.location=B0; continue
        an=1.57*min(1,q)**2.2; an-=.07*math.exp(-max(0,q-1)*7)*abs(sin((q-1)*16))*(q>1); d_=V((*dr,0)); R=Matrix.Rotation(an,3,V((0,0,1)).cross(d_)); pv=V((0,0,z)).lerp(V((dr[0]*2.0,dr[1]*2.0,1.15)),ei(.35,1.,q,1.8)); o.rotation_quaternion=(R@Rz).to_quaternion(); o.location=V(B0)+pv-R@V((0,0,z))
    for i,(o,a0) in enumerate(MV['rtree']):
        rx,ry=.012*wind*sin(t*1.3+i*1.7),.012*wind*sin(t*1.6+i)
        if lean: c,p=lean; x,y=o.location.x,o.location.y; d_=math.hypot(x-c[0],y-c[1])+1e-6; q=p*.24*math.exp(-d_/44); rx-=(y-c[1])/d_*q; ry+=(x-c[0])/d_*q
        o.rotation_euler=(RX(rx)@RY(ry)@RZ(a0)).to_euler()
    brd and birds(t,(6,40,30),22)
def dustair(t,k=1.,c=(0,2,0),r=15): PU.set([(c[0]+r*sin(i*2.4+.05*t),c[1]+r*.8*cos(i*1.7),.4+2.6*((i*.37+t*.04)%1)) for i in range(26)],[(.8+1.2*((i*.31)%1))*k for i in range(26)],[.62+.32*((i*.7+t*.08)%1) for i in range(26)])
def groundfire(t,k=1.,c=(0,-8),r=12,n=46,h=1.): a=RF3.r[:,0]*6.28; q=np.sqrt(RF3.r[:,1])*r; RF3.set(t,np.stack([c[0]+np.cos(a)*q,c[1]+np.sin(a)*q,0*q-.1],1),(.9+2.0*RF3.r[:,5])*k*h,.55*k,al=.92*min(1,k))
def aer(t,v='stand',am=1.,**f): pose(KA,alive(v,t,KA,am)); put(KA,*KF,yaw=0.); face(KA,t,**f)
def kat(t,v,x,y,yaw,am=1.,**f): pose(KA,alive(v,t,KA,am)); put(KA,x,y,yaw=yaw); face(KA,t,**f)
CL6={}; _cl5=clear5
def clear5(i):   # no trunk of the ruins between the lens and a face
    if i in CL6: return CL6[i]
    a,b=stage.TS[i],stage.TS[i+1]; CL6[i]=set()
    for u in(.02,.25,.5,.75,.97):
        for _ in(0,1): D2.clear(); stage.SHOTS[i][1](a+(b-a)*u,u); bpy.context.view_layer.update()
        if MV['rtree'][0][0].hide_render: return CL6[i]
        c=cam.matrix_world.translation; T_=[c.lerp(TG[0],.8)]+[head(r) for r in CASTL if r.location.y>-800 and not r.children[0].hide_render and 'ghost' not in r.name]
        for o,_a0 in MV['rtree']:
            s=o.scale[0]*.75; w=V((o.location.x-c.x,o.location.y-c.y,0)); near=w.length<(6.8 if c.z<8 else 9.)*s
            for h in T_:
                n=V((h.x-c.x,h.y-c.y,0)); L=n.length
                if L<.1: continue
                n/=L; g=w@n; near=near or (-1<g<L+1.5 and (w-n*g).length<(2.7*s if g>6 else 3.4*s))
            if near: CL6[i].add(o)
    return CL6[i]
_S0=[None]
def soft(u): return u*u*(3-2*u)*.5+u*.5   # a camera that eases but never stands still
exec(open(F_+'/shots6.py').read())
