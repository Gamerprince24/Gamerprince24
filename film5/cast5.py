"""The people of FALLEN STAR. Aeron is the permanent hero (cast4.hero), given marks that can light up along his arms; Lyra, the soldier of heaven, Seraphiel and the village are new.
People are blocks; armour, hair, cloth and wings are not."""
from cast4 import *
import cast4, cast2
from cast2 import _limb,_shell
from stage import energy,_attr,_val,_rgb,_mixc,_noise,_v,_facing,setm,grid,attr,SC,FX,static,V,Matrix
import stage, numpy as np
from world4 import nodesmat
# ---- the mark: lines of light along both arms and the throat, asleep until 'k' passes their place on the way from the wrist (0) to the heart (1)
def markm():
    def fn(): x,y,z=_attr('mk'); k=_val('k',0.); a=(k-x).step(0,.05); hot=1-((k-x)*7).op('MINIMUM',1.); return a*_val('al',1.),_mixc(hot,_rgb('col',(1,.60,.12)),_rgb('core',(1,.97,.82))),_val('e',3.2)+hot*5
    return energy('aeron_mark',fn)
MARK=[]
def markings(M):
    m=mat('mark_tmp',(1,1,1)); r=random.Random(3)
    def add_(pts,w,b,u0,u1): i=len(M.v); M.tube([V(p) for p in pts],[w]*(len(pts)-1)+[w*.25],m,b,n=5); n=len(M.v)-i; k=n//len(pts); MARK.extend((i+j,u0+(u1-u0)*(j//k)/max(1,len(pts)-1)) for j in range(n))
    for s,S,d in((-1,'R',0.),(1,'L',.25)):
        x=s*1.51; f=lambda a,z,q=.60:(x+max(-1,min(1,sin(a)*1.35))*q,max(-1,min(1,-cos(a)*1.35))*q,z)
        # the star on the back of the hand / wrist
        for q in range(8): a=q*pi/4; L=.26 if q%2==0 else .12; add_([(x+cos(a)*.05,-.545,2.36+sin(a)*.05),(x+cos(a)*L,-.548,2.36+sin(a)*L*1.15)],.026 if q%2==0 else .016,'armL.'+S,d,d+.04)
        add_([(x+cos(a)*.19,-.548,2.36+sin(a)*.20) for a in[1.9+i*5.6/18 for i in range(19)]],.013,'armL.'+S,d+.02,d+.09)
        for k in range(4):   # vines that climb, winding round the sleeve
            a0=k*pi/2+.35; b='armL.'+S; add_([f(a0+.55*sin(i*.9+k),2.44+.52*i/7+.0,.615) for i in range(8)],.024,b,d+.08,d+.30)
            b='armU.'+S; add_([f(a0+.55*sin(i*.8+k*2+1),3.02+.92*i/9,.625) for i in range(10)],.024,b,d+.30,d+.58)
            for i in range(3): z=3.10+.27*i; a=a0+.55*sin(i*2.4+k*2+1); add_([f(a,z,.625),f(a+.28*(-1)**i,z+.12,.628),f(a+.34*(-1)**i,z+.25,.628)],.016,b,d+.34+.08*i,d+.42+.08*i)
        add_([(s*1.0,-.72,3.86),(s*.70,-.735,3.44),(s*.42,-.70,3.30),(s*.18,-.66,3.02)],.028,'torso',d+.56,d+.74)
        add_([H(s*.50,-.612,-.42),H(s*.44,-.614,-.28),H(s*.50,-.614,-.16),H(s*.43,-.612,-.09)],.017,'head',d+.62,d+.75)
    for q in range(4): a=q*pi/2; L=(.42,.20,.34,.20)[q]; add_([(cos(a+pi/2)*.04,-.69,3.02+sin(a+pi/2)*.04),(cos(a+pi/2)*L,-.70,3.02+sin(a+pi/2)*L)],.040,'torso',.80,.92)
    add_([(.30*cos(a),-.695,3.02+.30*sin(a)) for a in[1.95+i*5.5/22 for i in range(23)]],.020,'torso',.84,.98)
def hero():
    mk=cast2.make; MARK.clear()
    cast2.make=lambda *a,extra=None,**k: mk(*a,extra=lambda M:(extra(M),markings(M)),**k)
    try: r=cast4.hero()
    finally: cast2.make=mk
    o=r.children[0]; m=markm(); [o.data.materials.__setitem__(i,m) for i,q in enumerate(o.data.materials) if q.name.startswith('mark_tmp')]
    a=np.zeros((len(o.data.vertices),3),np.float32); [a.__setitem__((i,0),u) for i,u in MARK]; attr(o,'mk',a); return r,m
# ---- wings: every feather is its own blade, laid along a wrist that opens and folds
def feather(name,base,tipc,glowc,e=0.):
    def fn():
        x,y,z=_attr('uv'); q=x.abs(); rib=(q*9).op('MINIMUM',1.); barb=((y*46+q*7).sin()*.5+.5)*.12; c=_mixc((y*1.15+z*.35-.25).step(.25,1.),_rgb('b',base),_rgb('tp',tipc)); c=_mixc(1-rib,c,_rgb('sh',tuple(v*.72 for v in base)))
        g=_val('g',0.); w=_noise(_v(x*2+z*9,y*4-_val('t')*2.2,z*13),1.6,2); k=(g*1.7-y*.55+(w-.5)*.9).step(.10,.55); c=_mixc(k,c,_mixc((g*1.5-q*.9+(w-.5)).step(.35,.8),_rgb('gc',glowc),_rgb('gh',(1,.97,.84)))); return c,barb+(1-rib)*.4,k*_val('e',2.4)+e
    return nodesmat(name,fn,.55)
class Wings:
    """origin in body space, one mirrored pair. spread 0 folded .. 1 open; flap in radians, up is positive; scale; lost: share of feathers torn from the right one"""
    ROWS=((19,0.,1.0,.40),(15,-.10,.60,.36),(12,-.18,.36,.32),(9,-.24,.22,.30))
    def __init__(s,name,m,seed=1,lost=0.,at=(.42,.62,3.62),size=1.,tilt=0.,shadow=True):
        s.at,s.size,s.tilt=at,size,tilt; r=np.random.default_rng(seed); s.F=[]; nu,nv=5,8; u,v,f=grid(nu,nv); s.u,s.v=u*2-1,v
        for side in(1,-1):
            for k,(n,off,L,w) in enumerate(s.ROWS):
                for i in range(n): d=lost if side<0 else lost*.25; s.F.append((side,(i+.5*(k%2))/(n-.5),off,L*r.uniform(.93,1.05)*(1 if r.random()>d else r.uniform(.10,.45)),w,r.random(),r.uniform(-.05,.05)))
        s.F=np.array(s.F); n=len(s.F); M=stage.C.Mesh(); [M.add([(0,0,0)]*len(u),f,m,'x',True) for _ in range(n)]; s.arm=len(M.v); a=np.linspace(0,2*pi,9)[:-1]
        [M.add([(0,0,0)]*(8*10),[[j*8+i,j*8+(i+1)%8,(j+1)*8+(i+1)%8,(j+1)*8+i] for j in range(9) for i in range(8)],m,'x',True) for _ in(0,1)]
        s.o=stage.fxo(M,name,shadow); s.m=m; attr(s.o,'uv',np.concatenate([np.stack([np.tile(s.u,n),np.tile(v,n),np.repeat(s.F[:,5],len(u))],1),np.tile([.5,.1,.5],(160,1))])); s.p=None
    def bones(s,f,side):   # shoulder, elbow, wrist, fingertip
        o=np.array([[0,0,0],[1.55,.55,1.25],[3.7,.55,2.15],[5.0,.80,1.75]]); c=np.array([[0,0,0],[.55,.55,-.55],[.95,.62,1.55],[1.05,.80,1.05]]); return o*f+c*(1-f)+np.array([[0,0,0],[0,.3,0],[0,.2,0],[0,.1,0]])*4*f*(1-f)
    def set(s,r,t,spread=1.,flap=0.,lag=0.,g=0.,e=2.4,mat4=None,ruffle=1.):
        Mw=np.array(mat4 if mat4 is not None else r.matrix_world@(r.pose.bones['torso'].matrix@r.pose.bones['torso'].bone.matrix_local.inverted())); F=s.F; sd=F[:,0]; q=F[:,1]; B=s.bones(spread,1); u=np.array([0,.30,.72,1.]); b=np.stack([np.interp(q,u,B[:,i]) for i in range(3)],1)
        an=(-1.42+1.75*q**1.35)*spread+(-1.50+.10*q)*(1-spread)+F[:,6]*(.4+.6*ruffle); an=an+.05*np.sin(t*5+q*7+F[:,5]*6)*ruffle; d=np.stack([np.cos(an),.16+.10*np.sin(t*2.3+q*5)*ruffle+.55*lag*q,np.sin(an)],1); d/=np.linalg.norm(d,axis=1,keepdims=True); L=(2.1+2.9*q**1.2)*F[:,3]
        nrm=np.array([0,1.,0])-d*d[:,1:2]; nrm/=np.linalg.norm(nrm,axis=1,keepdims=True); w=np.cross(d,nrm); U,Vv=s.u,s.v; wd=(F[:,4]*(.75+.55*L/4))[:,None]*(np.sin(np.pi*np.clip(Vv*.93+.07,0,1)**.62)**.6)[None]*(1-.0*Vv)
        p=b[:,None]+np.array([0,1,0])*(F[:,2]*.9)[:,None,None]+d[:,None]*(L[:,None]*Vv[None])[...,None]+w[:,None]*(wd*U[None])[...,None]+nrm[:,None]*(.16*L[:,None]*Vv[None]**2-.10*np.abs(U)[None]*F[:,4][:,None]-.02*(F[:,1]*19)[:,None]*.35)[...,None]
        ar=[]
        for side in(1,-1):
            c=np.stack([np.interp(np.linspace(0,1,10),u,B[:,i]) for i in range(3)],1); [c.__setitem__(slice(1,-1),(c[:-2]+2*c[1:-1]+c[2:])/4) for _ in range(2)]; rr=np.interp(np.linspace(0,1,10),[0,.3,.72,1],[.34,.27,.22,.05]); a=np.linspace(0,2*pi,9)[:-1]; tn=np.gradient(c,axis=0); tn/=np.linalg.norm(tn,axis=1,keepdims=True); n1=np.cross(tn,[0,1.,0]); n1/=np.linalg.norm(n1,axis=1,keepdims=True)+1e-9; k=(c[:,None]+n1[:,None]*np.cos(a)[None,:,None]*rr[:,None,None]+np.array([0,1.,0])*np.sin(a)[None,:,None]*rr[:,None,None]*.8).reshape(-1,3); ar.append((side,k))
        def world(x,side):   # flap about the spine, tilt of this pair, mirror
            a=(flap+s.tilt); c_,s_=np.cos(a),np.sin(a); X=x[...,0]*c_-x[...,2]*s_; Z=x[...,0]*s_+x[...,2]*c_; y=x[...,1]; o=np.stack([(X*s.size+s.at[0])*side,y*s.size+s.at[1],Z*s.size+s.at[2]],-1); return o@Mw[:3,:3].T+Mw[:3,3]
        P=np.where(sd[:,None,None]>0,world(p,1),world(p,-1)); s.p=P[:,-3]; s.root=P[:,2]; A=np.concatenate([world(k,sd_) for sd_,k in ar]); s.o.data.vertices.foreach_set('co',np.concatenate([P.reshape(-1,3),A]).ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False
        if 'g' in s.m.node_tree.nodes: setm(s.m,g=g,e=e,t=t)
        elif 't' in s.m.node_tree.nodes: setm(s.m,t=t)
    def sparks(s,n): return s.p[np.linspace(0,len(s.p)-1,n).astype(int)]
# ---- Lyra
def lyra():
    def x(M):
        bo=mat('l_bodice_top',(.045,.25,.24),.85,sheen=.3); bl=mat('l_blouse_top',(.90,.84,.72),.9); sk_=mat('l_skirt_top',(.72,.42,.12),.9); hem=mat('l_hem',(.93,.76,.42),.85); lg=mat('l_leg',(.12,.08,.07),.85); hm=mat('Lyra_hair',(.52,.155,.040),.5); hl=mat('l_hair_light',(.62,.21,.055),.5); sk=mat('Lyra_skin',(.92,.68,.56),.5); lt=mat('l_leather',(.30,.14,.06),.6); br=mat('l_brass',(.88,.58,.22),.3,metal=.9); rib=mat('l_ribbon',(.10,.46,.44),.6)
        M.box((0,-.01,2.72),(1.90,1.08,1.35),bo,'torso',.10); [M.box((s*.62,-.55,3.45),(.30,.06,.95),bo,'torso',.03,rot=RY(-s*.10)) for s in(-1,1)]; [M.tube([(-.26*q,-.575,2.35+.24*i),(.26*q,-.585,2.47+.24*i)],.022,hem,'torso',n=5) for i in range(4) for q in(-1,1)]; [M.ball((s*.28,-.58,2.35+.24*i),.035,br,'torso') for i in range(5) for s in(-1,1)]
        skirt(M,sk_,1.05,1.42,hem,20); M.tube([(sin(a)*1.32,cos(a)*1.32*.72,1.42) for a in[2*pi*i/36 for i in range(37)]],.035,rib,'torso',n=5); belt(M,2.18,lt,br,1.98); sheet(M,((-1.02,.05,.56,2.2),(-1.25,.0,.88,.95)),.05,bo,'torso',6)
        [M.tube([(sin(q)*.70,-cos(q)*.54+.02,4.0-.10*cos(q)) for q in[i*2*pi/28 for i in range(29)]],.11,bl,'torso',n=9)]; [M.box((s*.30,-.56,3.86),(.42,.05,.22),bl,'torso',.03,rot=RY(s*.45)) for s in(-1,1)]; M.ball((0,-.62,3.80),.085,mat('l_stone',(.15,.75,.55),.2,emit=.5),'torso'); M.tube([(.085*1.5*cos(a),-.62,3.80+.085*1.5*sin(a)) for a in[i*pi/8 for i in range(17)]],.018,br,'torso',n=5)
        for S,s in sides:   # puffed sleeves tied at the elbow, a bracer of leather
            X_=s*1.41; M.ball((X_,0,3.52),.60,bl,'armU.'+S,(.98,.98,.86)); M.tube([(X_+sin(a)*.47,-cos(a)*.47,3.14) for a in[i*pi/10 for i in range(21)]],.05,rib,'armU.'+S,n=6); M.box((X_,0,2.62),(.90,.90,.46),lt,'armL.'+S,.08); [M.tube([(X_-.22,-.47,2.48+.14*i),(X_+.22,-.47,2.55+.14*i)],.02,hem,'armL.'+S,n=4) for i in range(3)]; M.box((X_,0,2.87),(.94,.94,.06),br,'armL.'+S,.02)
        boots(M,lt,.62,mat('l_fold',(.46,.24,.11),.7)); M.box((1.12,-.12,1.75),(.42,.80,.66),lt,'torso',.10); M.box((1.34,-.12,1.88),(.05,.72,.36),mat('l_fold',(1,1,1)),'torso',.05); M.ball((1.38,-.12,1.76),.06,br,'torso'); M.tube([(.98,-.10,2.0),(.5,-.62,2.95),(-.72,-.60,3.92),(-.80,.0,4.05),(-.60,.60,3.8),(.6,.62,2.7),(.98,.1,2.0)],.05,lt,'torso',n=6,flat=.5); [M.tube([(1.10+.07*i,-.45,2.05),(1.06+.10*i,-.52,2.42)],[.03,.05],mat('herb%d'%i,((.24,.44,.14),(.70,.24,.16),(.86,.72,.24))[i],.8),'torso',n=5) for i in range(3)]
        # copper hair: a high tail that swings, long locks that frame her, a braid across the brow
        cap=[_shell(2*pi*i/36,pi/2+((.52-1.0*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,.06) for j in range(9) for i in range(36)]; add(M,(cap,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),hm,'head'); r=random.Random(8)
        for i in range(26): a=2*pi*i/26; e0=1.30; e1=(.62 if abs((a+pi)%(2*pi)-pi)<.9 else .05-.30*(1-cos(a))/2); M.tube([_shell(a+.10*sin(i*2),e1+(e0-e1)*t,.09+.03*(i%2)) for t in(0,.35,.7,1)],[.05,.11,.11,.06],(hm,hl,hm)[i%3],'head',n=6,flat=.5)
        for i in range(7): X_=-.46+.155*i; add(M,horn([H(X_*.6+.10,-.40,.76),H(X_*1.05+.02,-.80,.52),H(X_*1.22-.05,-.76,.20+.06*abs(i-2)),H(X_*1.30-.10,-.69,.02+.09*abs(i-2))],.125,0,7,14,.6),(hm,hl)[i%2],'head')
        [add(M,horn([H(s*.50,-.42,.62),H(s*.74,-.62,.20),H(s*.76,-.58,-.35),H(s*.70,-.56,-.85-.12*q),H(s*.80,-.60,-1.15-.2*q)],.13-.03*q,0,7,18,.6),(hm,hl)[q],'head') for s in(-1,1) for q in(0,1)]
        for i in range(11): a=i*2.4; q=.13*math.sqrt(i); L=1.0+.2*sin(i*3); add(M,horn([H(q*cos(a)*.5,.42+q*.3,.86),H(q*cos(a),.95+q*sin(a)*.4,1.20),H(q*cos(a)*1.4+.05,1.35+q*sin(a)*.4,.75),H(q*cos(a)*1.7+.10,1.38+q*sin(a)*.3,-.10*L),H(q*cos(a)*1.2+.20,1.55,-1.15*L)],.20,0,8,20,.5),(hm,hl,hm)[i%3],lambda p:(lambda k:{'head':1-k*.35,'torso':k*.35})(min(1,max(0,(5.0-p.z)/1.6))))
        M.tube([H(.15*cos(a),.62+.10*sin(a)*0+.0,.95+.15*sin(a)) for a in[i*pi/8 for i in range(17)]],.07,rib,'head',n=7); [add(M,horn([H(s*.05,.62,1.0),H(s*.42,.70,1.28),H(s*.62,.74,.98)],.13,0,6,9,.4),rib,'head') for s in(-1,1)]; [M.tube([H(s*.05,.70,.95),H(s*.22,.92,.55),H(s*.30,.98,.05)],[.05,.08,.02],rib,'head',n=5,flat=.4) for s in(-1,1)]
        [M.ball(H(-.64+.08*cos(q*1.257),-.44,.42+.08*sin(q*1.257)),.055,mat('l_petal',(.98,.95,.90),.7),'head') for q in range(5)]; M.ball(H(-.64,-.48,.42),.045,mat('l_pollen',(1,.75,.15),.6),'head')   # a daisy she forgot is there
        ears(M,sk); nose(M,sk,.06); blush(M,(.95,.42,.34)); fk=mat('freckle',(.62,.30,.18),.8); [M.ball(H(s*q,-.603,z),.017,fk,'head') for s in(-1,1) for q,z in((.32,-.20),(.42,-.24),(.50,-.17),(.38,-.29))]
        [M.tube([H(s*(.12+.10*j),-.614,.135+.05*sin(j*.8)-.012*j) for j in range(5)],[.010,.016,.018,.020,.004],mat('l_lash',(.10,.035,.02),.7),'head',n=5) for s in(-1,1)]
    return make('Lyra',skin=(.92,.68,.56),top=(.90,.84,.72),pants=(.12,.08,.07),shoe=(.20,.10,.05),hair=None,haircol=(.52,.155,.040),eye=(.10,.46,.20),brow=(.34,.10,.03),extra=x,bulk=.80)
# ---- the soldier of heaven who fell
def soldier():
    def x(M):
        a=mat('s_silver',(.62,.68,.78),.26,metal=.92); b=mat('s_white',(.86,.88,.92),.38,metal=.25); g=mat('s_gold',(.92,.64,.24),.28,metal=.95); cl=mat('s_cloth_top',(.070,.16,.42),.85,sheen=.3); cl2=mat('s_cloth2_top',(.82,.84,.90),.85); un=mat('s_mail',(.16,.18,.24),.5,metal=.6); cr=vein('s_ichor',(1,.62,.14),2.6); hm=mat('Soldier_hair',(.80,.66,.38),.5); hd=mat('s_hair_dark',(.56,.42,.20),.5); sk=mat('Soldier_skin',(.86,.70,.62),.5); st=mat('s_soot',(.05,.05,.06),.9); r=random.Random(6)
        M.box((0,0,2.98),(2.03,1.05,2.0),un,'torso',.06); cuirass(M,a,b,g,cr); [M.tube([(-.55+.10*i,-.90-.02*(i%2),3.55-.16*i+.10*(i%2)) for i in range(6)],[.030,.024,.03,.02,.018,.004],cr,'torso',n=5),M.tube([(-.30,-.94,3.18),(-.02,-.97,3.30),(.18,-.95,3.16)],[.024,.018,.003],cr,'torso',n=5),M.tube([(.62,-.83,2.80),(.45,-.90,2.62),(.52,-.88,2.42)],[.024,.018,.003],cr,'torso',n=5)]   # his own light leaks through the cracks
        M.ball((0,-1.02,3.50),.13,mat('s_gem',(.30,.66,1),.15,emit=1.3),'torso',(1,.6,1.2)); belt(M,2.10,un,g,2.16)
        for i in range(7): q=-1.35+.45*i; plate(M,(sin(q)*.34,-cos(q)*.12,1.72),(.90,.68,.86+.05*(i%2)),(q-.21,q+.21),(-1.15,.5),b if i%2 else a,'torso',g,6,8)
        for k,(x0,x1,L) in enumerate(((-.42,-.05,.42),(-.02,.40,.80))): sheet(M,((x0,x1,-.86,2.0),(x0-.06,x1+.04,-1.06,L)),.05,cl,'torso',10)   # a torn tabard
        for S,s in sides:
            X_=s*1.55; tw=tailw(S); sheet(M,((s*.0,s*1.05,.60,3.9),(s*.10,s*1.45,1.25,.95 if s>0 else 1.65)),.06,cl2,tw,13); [sheet(M,((s*(.12+.42*i),s*(.40+.42*i),1.12+.03*i,1.45),(s*(.18+.46*i),s*(.34+.46*i),1.38,.95-.45*r.random())),.05,cl2,tw,6) for i in range(3)]
            if s>0:   # this shoulder kept its armour: three lames and a small wing of steel
                for i in range(3): plate(M,(X_+s*(.10-.02*i),0,3.98-.25*i),(1.02-.05*i,.98-.04*i,.60),(-pi,pi),(.05,1.45) if i==0 else (.08,.60),(b,a)[i%2],'armU.'+S,g)
                [add(M,horn([(X_+s*(.25+.10*i),.22,4.20-.12*i),(X_+s*(.62+.22*i),.34,4.72-.20*i),(X_+s*(.85+.34*i),.50,5.22-.42*i)],.13,0,7,12,.7),a if i%2 else g,'armU.'+S) for i in range(4)]
            else: plate(M,(X_,0,3.90),(.72,.74,.44),(-pi,pi),(.05,1.45),a,'armU.'+S,g); M.tube([(X_-.25,-.62,3.95),(X_-.05,-.66,3.72),(X_-.16,-.62,3.55)],[.03,.025,.004],cr,'armU.'+S,n=5); M.box((X_,0,3.30),(1.09,1.09,.30),mat('s_bandage',(.80,.74,.62),.95),'armU.'+S,.05); M.ball((X_-.10,-.53,3.32),.15,cr,'armU.'+S,(1.2,.25,.8))
            sleeve(M,(X_,0),(.63,.63),(3.02,2.08),b,'armL.'+S,.13,g); plate(M,(X_,-.05,2.62),(.72,.74,.50),(-1.1,1.1),(-.7,.8),a,'armL.'+S,g); M.box((X_,0,2.12),(1.02,1.02,.30),mat('s_glove',(.10,.11,.16),.6),'armL.'+S,.06)
            sleeve(M,(s*.505,0),(.585,.585),(1.05,.12),b,'legL.'+S,.08,g); plate(M,(s*.505,-.26,1.12),(.43,.38,.38),(-1.4,1.4),(-1.2,1.3),a,'legL.'+S,g); add(M,horn([(s*.60,.10,1.0),(s*.98,.28,1.16),(s*1.20,.50,1.48)],.13,0,7,9),g,'legL.'+S); [plate(M,(s*.505,-.20-.18*i,.02),(.58-.07*i,.62-.02*i,.38-.06*i),(-1.6,1.6),(.05,1.4),a if i%2 else b,'legL.'+S) for i in range(3)]; plate(M,(s*.52,0,1.80),(.66,.66,.44),(-1.5,1.5),(-.9,.25),a,'legU.'+S,g)
        M.tube([(sin(q)*.80,-cos(q)*.62+.02,3.98-.06*cos(q)) for q in[i*pi/14 for i in range(29)]],.15,b,'torso',n=9); M.tube([(sin(q)*.86,-cos(q)*.68+.02,3.88-.06*cos(q)) for q in[i*pi/14 for i in range(29)]],.05,g,'torso',n=6)
        # hair like straw after a storm, a circlet with one wing left
        cap=[_shell(2*pi*i/36,pi/2+((.50-1.1*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,.06) for j in range(9) for i in range(36)]; add(M,(cap,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),hd,'head')
        for i in range(34):
            q=-2.5+5.0*i/33; X_=sin(q); Y_=-cos(q); L=.55+.5*(abs(q)>1.1)+.25*r.random(); add(M,horn([H(X_*.25,Y_*.22+.10,.80),H(X_*.66,Y_*.62,.66),H(X_*.80,Y_*.78,.30-.10*L),H(X_*(.84+.1*r.random()),Y_*(.76+.12*r.random()),.42-L*1.05)],.135,0,7,14,.55),(hm,hd,hm)[i%3],'head') if abs(q)>.62 else None
        [add(M,horn([H(-.05+.15*i,-.42,.80),H(.05+.18*i,-.84,.60),H(.09+.21*i,-.82,.42),H(.04+.25*i,-.76,.24+.02*i*i-.05*abs(i))],.12,0,7,14,.6),(hm,hd)[i%2],'head') for i in range(-3,4) if i!=0]
        M.tube([H(sin(q)*.73,-cos(q)*.71,.38+.05*cos(q)) for q in[i*pi/14 for i in range(24)]],.055,g,'head',n=7); M.ball(H(0,-.76,.44),.09,mat('s_gem',(1,1,1)),'head',(.8,.6,1.4)); [add(M,horn([H(.72,-.10+.10*i,.40),H(1.00+.05*i,.05+.12*i,.78-.10*i),H(1.10+.10*i,.30+.15*i,1.25-.25*i)],.10,0,6,10,.6),b if i%2 else g,'head') for i in range(4)]; add(M,horn([H(-.72,-.05,.40),H(-.86,.02,.52),H(-.88,.05,.60)],.10,0,6,5,.4),g,'head')   # the other wing snapped off
        ears(M,sk); nose(M,sk,.085); [M.tube([H(x0,-.614,z0),H(x1,-.616,z1),H(x2,-.614,z2)],[.022,.020,.004],cr,'head',n=5) for x0,z0,x1,z1,x2,z2 in((-.46,.18,-.42,-.02,-.47,-.22),(.10,-.33,.13,-.42,.11,-.52))]; M.box(H(.42,-.606,-.18),(.20,.008,.09),st,'head',0,rot=RY(.4)); M.box(H(-.22,-.606,-.36),(.14,.008,.05),st,'head',0,rot=RY(-.3))
        [M.tube([H(s*(.10+.11*j),-.612,.13+.03*sin(j*1.0)) for j in range(4)],[.012,.016,.014,.004],hd,'head',n=5) for s in(-1,1)]
    return make('Soldier',skin=(.86,.70,.62),top=(.16,.18,.24),pants=(.16,.18,.24),shoe=(.30,.33,.40),hair=None,haircol=(.80,.66,.38),eye=(.16,.52,.95),brow=(.48,.36,.16),extra=x,bulk=1.0,tails=True)
# ---- Seraphiel
def seraphiel():
    def x(M):
        w=mat('p_white',(.94,.92,.88),.30,metal=.10); g=mat('p_gold',(1,.68,.22),.20,metal=.98); g2=mat('p_gold2',(.70,.42,.12),.30,metal=.95); cl=mat('p_robe_top',(.90,.88,.86),.85,sheen=.4); cb=mat('p_blue_top',(.42,.56,.80),.8,sheen=.4); ru=vein('p_rune',(1,.74,.28),2.4); hm=mat('Sera_hair',(.95,.90,.78),.42); hd=mat('p_hair2',(.80,.70,.50),.45); sk=mat('Sera_skin',(.95,.80,.71),.45); un=mat('p_under',(.24,.26,.36),.6); r=random.Random(5)
        cuirass(M,g,w,g,ru); [add(M,plume((s*(.08+.17*i),-.86+.05*i,3.60-.06*i),(s*.85,0,.55-.12*i),(0,-1,0),.60+.06*i,.10,.2),g if i%2 else w,'torso') for s in(-1,1) for i in range(5)]; M.ball((0,-1.03,3.42),.16,ru,'torso'); [M.tube([(.24*cos(q),-1.02,3.42+.24*sin(q)) for q in[i*pi/12 for i in range(25)]],.025,g,'torso',n=5)]
        skirt(M,cl,2.14,1.85,g,22); skirt(M,cb,1.30,1.50,g,20)
        for i in range(9): q=-1.5+.375*i; plate(M,(sin(q)*.40,-cos(q)*.14,1.62),(1.00,.76,1.05+.08*(i%2==0)),(q-.18,q+.18),(-1.2,.55),w if i%2 else g,'torso',g2,6,9)
        sheet(M,((-.36,.36,-.92,2.05),(-.52,.52,-1.52,.12)),.05,w,'torso',13); [M.box((0,-1.02-.052*i,1.75-.26*i),(.30-.02*i,.05,.05),ru,'torso',0,rot=RX(-.25)) for i in range(6)]; belt(M,2.12,g2,g,2.18)
        for S,s in sides:
            X_=s*1.56; tw=tailw(S); sheet(M,((s*.0,s*1.28,.66,4.05),(s*.0,s*2.7,3.0,.02)),.08,cl,tw,17); sheet(M,((s*.0,s*1.24,.64,4.0),(s*.0,s*2.6,2.9,.06)),.03,cb,tw,17); M.tube([(s*1.28,.70,4.05),(s*1.75,1.55,2.2),(s*2.7,3.04,.06)],.07,g,tw,n=6); [M.box((s*(.30+.33*i),1.55+.10*i,2.05-.30*i),(.18,.05,.18),g,tw,.01,rot=RY(.785)) for i in range(4)]
            for i in range(4): plate(M,(X_+s*(.12-.02*i),0,4.06-.25*i),(1.14-.05*i,1.04-.04*i,.64),(-pi,pi),(.05,1.45) if i==0 else (.08,.60),(w,g)[i%2],'armU.'+S,g2)
            [add(M,horn([(X_+s*(.05+.20*i),.05,4.55-.12*i),(X_+s*(.35+.30*i),.06,5.25-.26*i),(X_+s*(.45+.52*i),.10,6.00-.55*i)],.14,0,7,13,.8),g if i%2 else w,'armU.'+S) for i in range(4)]; M.ball((X_+s*.1,-1.0,4.18),.13,ru,'armU.'+S)
            sleeve(M,(X_,0),(.66,.66),(3.05,2.05),w,'armL.'+S,.16,g); plate(M,(X_,-.06,2.64),(.78,.80,.58),(-1.15,1.15),(-.7,.85),g,'armL.'+S,g2); M.tube([(X_,-.87,2.95),(X_+.10,-.88,2.72),(X_-.08,-.88,2.56),(X_,-.86,2.30)],.026,ru,'armL.'+S,n=5); sheet(M,((X_-.5,X_+.5,.42,2.6),(X_-.55,X_+.55,1.1,1.0)),.05,cl,'armL.'+S,7)
            sleeve(M,(s*.505,0),(.585,.585),(1.05,.12),w,'legL.'+S,.08,g); [plate(M,(s*.505,-.20-.18*i,.02),(.58-.07*i,.62-.02*i,.38-.06*i),(-1.6,1.6),(.05,1.4),g if i%2 else w,'legL.'+S) for i in range(3)]
        M.tube([(sin(q)*.80,-cos(q)*.62+.02,4.02-.06*cos(q)) for q in[i*pi/14 for i in range(29)]],.17,w,'torso',n=10); M.tube([(sin(q)*.86,-cos(q)*.68+.02,3.90-.06*cos(q)) for q in[i*pi/14 for i in range(29)]],.06,g,'torso',n=7); [add(M,horn([(s*.62,.30,4.0),(s*.92,.45,4.55),(s*.96,.60,5.10)],.24,0,7,12,.6),w,'torso') for s in(-1,1)]
        cap=[_shell(2*pi*i/36,pi/2+((.56-1.15*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,.055) for j in range(9) for i in range(36)]; add(M,(cap,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),hm,'head')
        for i in range(38):   # straight, heavy, to the waist
            q=.85+(2*pi-1.7)*i/37; X_=sin(q); Y_=-cos(q); L=3.0+.35*sin(i*2.1); add(M,horn([H(X_*.22,Y_*.2+.10,.82),H(X_*.70,Y_*.68,.60),H(X_*.80,Y_*.78,-.10),H(X_*.92,Y_*.90+.12,-1.2),H(X_*1.02,Y_*.98+.30,-2.1),H(X_*1.02+.05*sin(i*3),Y_*.98+.40,-L)],.135,0,7,20,.45),(hm,hm,hd)[i%3],lambda p:(lambda k:{'head':1-k,'torso':k})(min(1,max(0,(4.3-p.z)/1.1))))
        [add(M,horn([H(s*(.06+.05*k),-.40,.84),H(s*(.30+.08*k),-.78,.62),H(s*(.58+.05*k),-.76,.20),H(s*(.68+.03*k),-.68,-.45),H(s*(.64+.05*k),-.66,-1.15-.3*k)],.125,0,7,18,.55),(hm,hd)[k],'head') for s in(-1,1) for k in(0,1)]   # parted in the middle
        M.tube([H(sin(q)*.74,-cos(q)*.72,.44-.10*max(0,cos(q))**3) for q in[i*pi/18 for i in range(37)]],.050,g,'head',n=7); M.ball(H(0,-.78,.34),.085,ru,'head',(.7,.6,1.5)); [add(M,horn([H(sin(q)*.75,-cos(q)*.73,.46),H(sin(q)*.86,-cos(q)*.84,.72),H(sin(q)*.80,-cos(q)*.78,1.02+.30*cos(q))],.07,0,6,8,.8),g,'head') for q in[-1.2+.3*i for i in range(9)]]
        M.tube([H(1.18*cos(q),.72,.45+1.18*sin(q)) for q in[i*pi/24 for i in range(49)]],.045,ru,'head',n=7); M.tube([H(.98*cos(q),.72,.45+.98*sin(q)) for q in[i*pi/24 for i in range(49)]],.018,ru,'head',n=5)   # the crown of light stands behind him
        for i in range(12): q=i*pi/6; L=(.95,.42,.62)[i%3] if i%3 else 1.05; c_=H(cos(q)*1.32,.72,.45+sin(q)*1.32); d=V((cos(q),0,sin(q))); add(M,horn([c_,c_+d*L*.6,c_+d*L],.10,0,5,8,1),ru if i%3 else g,'head')
        ears(M,sk); nose(M,sk,.070); [M.tube([H(s*(.11+.11*j),-.612,.125+.035*sin(j*1.0)) for j in range(4)],[.010,.016,.016,.004],hd,'head',n=5) for s in(-1,1)]; [M.tube([H(s*.20,-.612,-.13),H(s*.27,-.613,-.24),H(s*.24,-.612,-.32)],[.012,.012,.002],ru,'head',n=4) for s in(-1,1)]
    r_=(cast4.make('Seraphiel',skin=(.95,.80,.71),top=(.90,.88,.86),pants=(.80,.78,.80),shoe=(.8,.6,.3),hair=None,haircol=(.95,.90,.78),eye=(.95,.66,.10),brow=(.62,.50,.30),extra=lambda M:(x(M),eyelit(M)),bulk=1.08,tails=True)); return r_
# ---- the village between the mountains
def _vest(M,c,n='v'): m=mat('w5v%.2f%.2f'%c[:2],c,.85); [M.box((s*.68,-.02,3.0),(.72,1.12,2.06),m,'torso',.06) for s in(-1,1)]; return m
def fruiter(M,h,sk): d=mat('w5_plum_top',(.36,.12,.30),.9); skirt(M,d,1.95,1.5,linen()); M.box((0,-.56,2.7),(1.2,.08,1.3),linen(),'torso',.04); hairdo(M,h,'under'); k=mat('w5_kerch',(.86,.52,.16),.85); M.ball(H(0,.05,.34),.80,k,'head',(1,1,.72)); [M.ball(_shell(a,.75+.3*(i%2),.17),.06,linen(),'head') for i,a in enumerate([j*.62 for j in range(10)])]; add(M,horn([H(0,.72,.30),H(.16,1.05,.10),H(.10,1.10,-.40)],.20,0,7,9,.4),k,'head'); blush(M); belt(M,2.2,k,gold())
def potter(M,h,sk): mouthfwd(M,.10); _vest(M,(.44,.24,.12)); M.box((0,-.60,2.35),(1.5,.08,2.0),mat('w5_clay',(.62,.50,.40),.95),'torso',.04); hairdo(M,h,'short'); stache(M,h,1,.34); cuffs(M,mat('w5_clay',(1,1,1)),2.6,1,.4); lathe_=[(.0,0),(.34,.02),(.50,.36),(.40,.72),(.24,.84),(.32,.98)]; m=mat('w5_glaze',(.10,.34,.44),.25); n=18; M.add([(cos(2*pi*i/n)*q,-1.02+sin(2*pi*i/n)*q,2.55+z) for q,z in lathe_ for i in range(n)],[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(5) for i in range(n)],m,'torso',True)
def shepherd(M,h,sk): mouthfwd(M,.18); wl=mat('w5_wool',(.80,.75,.66),.95); [M.ball((sin(q)*(.95+.1*k),-cos(q)*(.62+.08*k),3.95-.34*k),.30,wl,'torso') for k in range(4) for q in[i*pi/7+.2*k for i in range(14)]]; beard(M,h,.55,.44,7); hairdo(M,h,'swept'); brim(M,mat('w5_felt',(.24,.28,.20),.9),1.05,.52,h=.42,top=.42,band=leather()); M.tube([(-1.51,-.62,.0),(-1.51,-.62,5.6),(-1.60,-.62,6.3),(-1.95,-.62,6.5),(-2.15,-.62,6.15),(-2.0,-.62,5.9)],.07,wood(),'armL.R',n=7)
def granny(M,h,sk): d=mat('w5_grey_top',(.30,.34,.42),.9); skirt(M,d,2.0,1.6,mat('w5_hem',(.70,.74,.80),.9)); sh=mat('w5_shawl',(.66,.20,.18),.95); sheet(M,((-1.15,1.15,.58,4.04),(-.45,.45,.74,2.2)),.1,sh,'torso',8); [M.tube([(s*1.0,.1,4.02),(s*.92,-.42,3.9),(s*.50,-.72,3.3),(s*.10,-.76,2.8)],[.24,.27,.25,.09],sh,'torso',n=8,flat=.5) for s in(-1,1)]; hairdo(M,h,'bun'); glasses(M); [M.box(H(s*.34,-.603,-.22),(.2,.01,.013),mat('m_line',(.64,.40,.32),.8),'head',0) for s in(-1,1)]
def carpenter(M,h,sk): M.box((0,-.54,2.7),(1.5,.08,1.8),mat('w5_denim',(.16,.24,.38),.9),'torso',.04); [M.box((s*.5,-.54,3.75),(.18,.07,.6),mat('w5_denim',(1,1,1)),'torso',.02) for s in(-1,1)]; hairdo(M,h,'curly'); belt(M); M.box((1.42,1.0,4.18),(.9,5.6,.22),mat('w5_plank',(.62,.42,.22),.9),'torso',.03); [M.box((1.40,1.05*i,4.40),(.8,5.2,.2),mat('w5_plank2',(.52,.33,.16),.9),'torso',.03) for i in(1,)]; ears(M,sk)
def kidsword(M,h,sk): _vest(M,(.20,.36,.20)); hairdo(M,h,'mohawk'); belt(M,2.1,leather()); M.box((-1.51,-1.6,2.02),(.16,2.0,.10),mat('w5_plank',(1,1,1)),'armL.R',.02); M.box((-1.51,-.75,2.02),(.62,.12,.14),mat('w5_plank2',(1,1,1)),'armL.R',.02); M.tube([(sin(a)*.70,-cos(a)*.54+.02,4.02-.08*cos(a)) for a in[i*2*pi/20 for i in range(21)]],.12,mat('w5_yel',(.90,.70,.18),.85),'torso',n=8); blush(M)
def kidwheel(M,h,sk): d=mat('w5_sky_top',(.32,.58,.76),.9); skirt(M,d,1.35,1.5,linen()); hairdo(M,h,'braids'); blush(M); M.tube([(-1.51,-.6,2.0),(-1.51,-.62,4.6)],.03,wood(),'armL.R',n=5); [M.add([(-1.51,-.70,4.6),(-1.51+cos(a)*.62,-.70,4.6+sin(a)*.62),(-1.51+cos(a+.8)*.62,-.62,4.6+sin(a+.8)*.62)],[[0,1,2],[2,1,0]],mat('w5_pin%d'%(i%2),((.95,.30,.22),(1,.85,.30))[i%2],.7),'armL.R') for i,a in enumerate([j*pi/2 for j in range(4)])]
FOLK5=[('Fruiter',fruiter,(.72,.46,.32),(.36,.12,.30),(.2,.15,.2),(.10,.05,.03)),('Potter',potter,(.86,.62,.48),(.80,.72,.58),(.24,.20,.18),(.44,.22,.08)),('Shepherd',shepherd,(.66,.44,.32),(.40,.36,.28),(.24,.18,.12),(.52,.50,.48)),('Granny',granny,(.88,.70,.60),(.30,.34,.42),(.2,.2,.24),(.84,.84,.86)),('Carpenter',carpenter,(.38,.21,.13),(.78,.70,.56),(.16,.24,.38),(.02,.018,.018)),('KidA',kidsword,(.84,.60,.46),(.78,.70,.52),(.30,.22,.14),(.24,.11,.04)),('KidB',kidwheel,(.50,.29,.19),(.32,.58,.76),(.4,.3,.3),(.04,.025,.02))]
def folk(i):
    n,fn,sk,top,pt,hc=FOLK5[i]; s=mat(n+'_skin',sk,.5)
    return make(n,skin=sk,top=top,pants=pt,shoe=(.14,.08,.05),hair=None,haircol=hc,eye=((.14,.09,.05),(.12,.18,.28),(.10,.24,.12))[i%3],brow=tuple(q*.8 for q in hc),extra=lambda M:(fn(M,mat(n+'_hair',hc,.55),s),ears(M,s),nose(M,s)),sleeve=1,bulk=1.1 if n=='Carpenter' else 1)
