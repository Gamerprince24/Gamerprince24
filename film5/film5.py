"""FALLEN STAR, Episode 1: The Angel Who Fell. Shot by shot. film5.py render OUT START END STEP [scale%] | film5.py times OUT t,t,t [scale%]"""
import os,sys; F_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[F_,F_+'/../film4']
from world5 import *
from moves import *
from stage import _v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing
import stage,moves,cast5
from cast5 import Wings,feather
from world4 import _pos
build5(); S_,E_=ST,EN
# ================================================================ who
def cast(r,sc,bulk=1): r['s']=len(CASTL)*.37+.2; r['sc']=sc; r['ax']=1.0+.5*bulk+.01; r.rotation_mode='XYZ'; CASTL.append(r); return r
_h,MK=cast5.hero(); KA=cast(_h,1.); LY=cast(cast5.lyra(),.95,.80); SO=cast(cast5.soldier(),1.24); SE=cast(cast5.seraphiel(),1.9,1.08); VI=[cast(cast5.folk(i),(.95,1.,.96,.86,1.05,.62,.60)[i],1.1 if i==4 else 1) for i in range(7)]; FRU,POT,SHE,GRA,CAR,KIA,KIB=VI
LIT=bpy.data.materials['eye_lit'].node_tree.nodes['Principled BSDF'].inputs
def lit(c=(1,.70,.16),e=6): LIT['Base Color'].default_value=(*c,1); LIT['Emission Color'].default_value=(*c,1); LIT['Emission Strength'].default_value=e
def _gh(i):
    m=energy('ghost%d'%i,lambda:(_facing(.35)*.80*_val('al',1.)+_val('al2',.12),_rgb('col',(1,.60,.14)),_val('e',1.8))); a=KA.copy(); o=KA.children[0].copy(); o.data=o.data.copy(); SC.collection.objects.link(a); SC.collection.objects.link(o); o.parent=a; o.name='ghost%d'%i; [setattr(q,'object',a) for q in o.modifiers if q.type=='ARMATURE']
    for j in range(len(o.data.materials)): o.data.materials[j]=m
    a.name='ghost_rig%d'%i; o.visible_shadow=False; CASTL.append(a); return a,m
GH=[_gh(i) for i in range(5)]
def ghost(i,f,al): g,m=GH[i]; f(g); setm(m,al=al,al2=.12*al)   # the light he leaves standing where he was
def say(r,t,*lines,**k): o=max([talk(t,l) for l in lines] or [0]); face(r,t,open=min(1,o*k.pop('amp',.85)),**k)
WSO=Wings('WingsSoldier',feather('f_soldier',(.86,.88,.94),(.52,.62,.80),(1,.46,.05)),3,.42,(.42,.66,3.55),.92)
WSE=[Wings('WingsSera%d'%i,feather('f_sera%d'%i,(1,.95,.86),(1,.74,.30),(1,.72,.2),.10),10+i,0,(.42,.74+.14*i,3.7-.5*i),z,tl) for i,(z,tl) in enumerate(((1.35,.42),(1.2,-.12),(.95,-.72)))]
WDK=[Wings('WingsFirst%d'%i,feather('f_first%d'%i,(.012,.010,.014),(.60,.36,.08),(1,.62,.14)),20+i,0,(.42,.74+.12*i,3.7-.5*i),z,tl) for i,(z,tl) in enumerate(((1.45,.34),(1.15,-.30)))]
def wings(t,sp=1.,fl=0.,g=0.,e=2.4,ruf=1.): WSO.set(SO,t,sp,fl,0,g,e,ruffle=ruf)
# ================================================================ what they throw at each other
GOLDF=((.75,.26,.02),(1,.58,.11),(1,.95,.72)); G_=(1,.58,.12); GC=(1,.96,.82); DUST=((.20,.16,.11),(.46,.37,.25),(.80,.68,.48)); GDUST=((.42,.20,.05),(.90,.56,.18),(1,.90,.62)); SMOK=((.05,.045,.045),(.17,.15,.14),(.36,.32,.28)); WC=((.42,.50,.66),(.78,.84,.94),(1,.98,.94))
AG=Aura('AuraGold',(1,.54,.09),GC,2.0); AK=Aura('AuraCore',(1,.80,.40),(1,1,.95),2.2,1.35,7.0)
FG=Tongues('FireGold',44,GOLDF); F2=Tongues('FireGold2',36,GOLDF,1.7)
PU=Puffs('Dust',30,DUST); P2=Puffs('Dust2',26,DUST); PD=Puffs('Smoke',26,SMOK); PC=Puffs('Chimney',28,((.50,.48,.50),(.80,.78,.78),(1,.98,.94)),.75); PB=Puffs('Blast',30,GDUST,1.9)
S1=Shards('Earth1',90,mat('w_burnt',(.045,.038,.034),.95)); S2=Shards('Stone2',80,mat('sh_stone',(.34,.34,.33),.9)); SW_=Shards('Splinter',70,mat('sh_wood',(.62,.38,.17),.85)); SG=Shards('GoldShards',110,mat('sh_gold',(1,.62,.14),.3,emit=2.0),False)
RG=Ribbon('TrailGold',26,34,(1,.52,.07),2.6,1); RW=Ribbon('TrailWhite',12,30,(1,.86,.55),2.6,1); RL=Ribbon('Lines',40,14,(1,.60,.12),2.4,0)
MG=Motes('MGold',150,(1,.62,.16)); ME=Motes('Ember',80,(1,.34,.05)); MW=Motes('MWhite',70,(1,.94,.80))
BG=Solid('BeamGold','tube',(1,.56,.10),GC,2.3); B2=Solid('BeamCore','tube',(1,.86,.55),(1,1,1),3.0)
R1=Solid('RingA','ring',(.85,.70,.45),e=1.6); R2=Solid('RingB','ring',(1,.56,.10),GC,2.2); R3=Solid('RingC','ring',(1,.82,.46),(1,1,1),2.2); DG=Solid('DomeGold','dome',(1,.52,.08),GC,1.9); OG=Solid('OrbGold','orb',(1,.56,.09),(1,.98,.88),2.6); OW=Solid('OrbCore','orb',(1,.86,.52),(1,1,1),3.2)
sg=W+'/signs/'; MARKS=[Seal('SMark%d'%i,sg+'mark.png',(1,.62,.16),2.8) for i in range(3)]; FALLS=[Seal('SFall%d'%i,sg+'fall.png',(1,.56,.12),2.4) for i in range(2)]; SEV=[Seal('SSeven%d'%k,sg+'seven%d.png'%k,ARCH[k],3.0) for k in range(7)]; SEVB=[Seal('SSevenB%d'%k,sg+'seven%d.png'%k,ARCH[k],2.2) for k in range(7)]
class Slash:   # one stroke of light: a crescent, white at the edge that cuts, torn to streaks behind it
    def __init__(s,name,col=(1,.50,.06),core=(1,.97,.85),e=2.6):
        s.g=grid(44,7); u,v,f=s.g; M=C.Mesh()
        def fn():
            x,y,z=_attr('uv'); t=_val('t'); w=_noise(_v(x*2.2-t*2.2,y*7.5,3.3),1.6,3,.4); en=(x*(1-x)*4).op('MAXIMUM',0.)**.55; k=(1-y)*1.25+(w-.5)*1.15-.18; k=k*en; return k.step(.03,.09)*_val('al',1.),_mixc(k.step(.52,.60),_mixc(k.step(.22,.27),_rgb('rim',tuple(q*.62 for q in col)),_rgb('col',col)),_rgb('core',core)),(k.step(.5,.62)*1.3+.9)*_val('e',e)
        s.m=energy(name,fn); M.add([(0,0,0)]*len(u),f,s.m,'x',True); s.o=fxo(M,name); attr(s.o,'uv',np.stack([u,v,0*u],1))
    def set(s,t,c,U,Vv,R_,a0,a1,w=.35,al=1.):
        u,v,_=s.g; a=a0+(a1-a0)*u; q=R_*(1-w*v*np.sin(np.pi*np.clip(u,.02,.98))**.6); U,Vv=np.array(U,float),np.array(Vv,float); n=np.cross(U,Vv); p=np.array(c,float)+U*(np.cos(a)*q)[:,None]+Vv*(np.sin(a)*q)[:,None]+n*(.18*R_*v*w)[:,None]; s.o.data.vertices.foreach_set('co',p.ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=al<=.01; setm(s.m,t=t,al=al)
SL=[Slash('Slash%d'%i) for i in range(4)]
class Lances:   # javelins of light
    def __init__(s,name,n):
        s.n=n; k=8; a=np.linspace(0,2*pi,k+1)[:-1]; z=np.array([-1,-.72,-.2,.25,.55,1.]); r=np.array([.0,.16,.30,1.,.42,.0]); s.b=np.array([(cos(q)*b,sin(q)*b,c) for c,b in zip(z,r) for q in a]); f=[[j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i] for j in range(5) for i in range(k)]; m=energy(name,lambda:((1-_facing(.35)*.35)*_val('al',1.),_mixc((1-_facing(.45)).step(.35,.6),_rgb('col',(1,.50,.06)),_rgb('core',(1,.98,.86))),_val('e',3.2))); s.m=m; M=C.Mesh(); [M.add([(0,0,0)]*(6*k),f,m,'x',True) for _ in range(n)]; s.o=fxo(M,name)
    def set(s,p,d,L,w,al=1):
        p=np.asarray(p,float).reshape(-1,3); n=len(p); d=np.broadcast_to(np.asarray(d,float),p.shape); d=d/(np.linalg.norm(d,axis=1,keepdims=True)+1e-9); a=np.cross(d,[.12,.33,.93]); a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9; b=np.cross(d,a); L=np.broadcast_to(L,(n,)); w=np.broadcast_to(w,(n,)); o=np.zeros((s.n,len(s.b),3)); o[:]=(0,0,-500); B=s.b; o[:n]=p[:,None]+a[:,None]*(B[None,:,0]*w[:,None])[...,None]+b[:,None]*(B[None,:,1]*w[:,None])[...,None]+d[:,None]*(B[None,:,2]*L[:,None])[...,None]; s.o.data.vertices.foreach_set('co',o.ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False; setm(s.m,al=al)
LA=Lances('Lances',12); L2=Lances('Lances2',8)
def _blade(M,z0,z1,w,th,m,g,jag=0):   # faceted, with a channel of light
    n=9; vs=[]
    for i in range(n): z=lerp(z0,z1,i/(n-1)); q=w*(1.0-.22*i/(n-1))*(1 if jag or i<n-2 else (.62 if i==n-2 else .02)); vs+=[(-q,0,z+(jag*(.5 if i==n-1 else 0))),(0,-th,z+(jag*.1 if i==n-1 else 0)),(q,0,z-(jag*.8 if i==n-1 else 0)),(0,th,z)]
    M.add(vs+[tuple(sum(V(p)[j] for p in vs[-4:])/4 for j in range(3))],[[4*i+j,4*i+(j+1)%4,4*i+4+(j+1)%4,4*i+4+j] for i in range(n-1) for j in range(4)]+[[4*n-4+j,4*n-4+(j+1)%4,4*n] for j in range(4)],m,'x'); M.tube([(0,-th*1.04,z0+.2),(0,-th*.9,lerp(z0,z1,.8))],w*.13,g,'x',n=5); M.tube([(0,th*1.04,z0+.2),(0,th*.9,lerp(z0,z1,.8))],w*.13,g,'x',n=5)
def _hilt(M,s,g,g2,gm):   # wings for a guard, a small sun for a pommel
    M.tube([(0,0,-2.0*s),(0,0,.1*s)],.15*s,g2,'x',n=8); [M.tube([(0,0,(-1.7+.35*i)*s),(0,0,(-1.6+.35*i)*s)],.20*s,g,'x',n=8) for i in range(5)]; M.ball((0,0,-2.2*s),.30*s,g,'x'); M.ball((0,0,.35*s),.34*s,gm,'x',(1,.8,1))
    for k in(-1,1): [add(M,horn([(k*.15*s,0,(.15-.08*i)*s),(k*(.9+.05*i)*s,0,(.05-.02*i)*s),(k*(1.65-.28*i)*s,0,(.75-.42*i)*s)],.24*s,0,6,12,.7),g if i%2==0 else g2,'x') for i in range(4)]
GM=lambda:mat('sw_gem',(1,.72,.26),.3,emit=3.0)
def _broken(): M=C.Mesh(); st=mat('sw_steel',(.78,.80,.86),.18,metal=.9); _hilt(M,.62,mat('sw_gold',(1,.64,.18),.22,metal=.95),mat('sw_dark',(.10,.12,.22),.5),GM()); _blade(M,.4,2.7,.34,.09,st,GM(),.75); o=fxo(M,'SwordBroken',True); o.rotation_mode='XYZ'; return o
def _lblade():   # the part heaven gives back to him
    def fn(): x,y,z=_attr('uv'); w=_noise(_v(x*3,y*2.4-_val('t')*3.4,2),1.7,3); k=(1-x.abs())*1.2+(w-.5)*.9-y*.30; return k.step(.02,.10)*_val('al',1.),_mixc(k.step(.46,.56),_rgb('col',(1,.50,.06)),_rgb('core',(1,.97,.84))),(k.step(.4,.6)*1.4+1.2)*_val('e',2.6)
    M=C.Mesh(); m=energy('lightblade',fn); u,v,f=grid(7,14); P=[]; uv=[]
    for a in(0,pi/2): P+=[(cos(a)*(b*2-1)*.62*(1-c**3*.9),sin(a)*(b*2-1)*.62*(1-c**3*.9),c) for b,c in zip(u,v)]; uv.append(np.stack([u*2-1,v,0*u],1))
    n=len(u); M.add(P,f+[[i+n for i in q] for q in f],m,'x',True); o=fxo(M,'LightBlade'); attr(o,'uv',np.concatenate(uv)); return o,m
def _giant(): M=C.Mesh(); g=mat('gs_gold',(1,.60,.14),.20,metal=.9,emit=.45); w=mat('gs_blade',(1,.80,.42),.16,metal=.75,emit=.55); _hilt(M,3.6,g,mat('gs_dark',(.42,.22,.05),.3,metal=.9),GM()); _blade(M,2.0,26,2.5,.7,w,GM()); [add(M,horn([(k*1.2,0,2.6),(k*2.9,0,5.0+1.4*i),(k*2.2,0,8.6+2.0*i)],.55,0,6,12,.7),g,'x') for k in(-1,1) for i in(0,1)]; M.tube([(2.7*cos(a),0,1.2+2.7*sin(a)) for a in[i*pi/20 for i in range(41)]],.20,GM(),'x',n=6); o=fxo(M,'SwordGiant',True); o.rotation_mode='XYZ'; return o
BSW=_broken(); LBL,LBM=_lblade(); GSW=_giant(); _s=GSW.copy(); SC.collection.objects.link(_s); _s.name='SeraSword'; _s.location=(8.9,57.2,24.6); _s.rotation_euler=(pi,0,.0); _s.scale=(.68,)*3; place('throne',_s); _s.hide_render=True
def held(r,L=0.,al=1.,t=0,sc=1.):   # a sword in his right fist; L: how long the light has grown out of the broken steel
    p=fist(r); q=r.matrix_world.to_3x3()@(r.pose.bones['armL.R'].matrix@r.pose.bones['armL.R'].bone.matrix_local.inverted()).to_3x3(); d=(q@V((0,-1,.12))).normalized(); s=(q@V((1,0,0))).normalized(); u=d.cross(s); m=Matrix.Translation(p)@Matrix(((s.x,u.x,d.x),(s.y,u.y,d.y),(s.z,u.z,d.z))).to_4x4()@Matrix.Scale(1.24*sc,4); BSW.matrix_world=m@Matrix.Translation((0,0,.75)); BSW.hide_render=False
    if L>.02: LBL.matrix_world=m@Matrix.Translation((0,0,2.6))@Matrix.Diagonal((1.15,1.15,L,1)); LBL.hide_render=False; setm(LBM,t=t,al=al)
    return p,d
def laid(p,rot): BSW.location=p; BSW.rotation_euler=rot; BSW.scale=(1.24,)*3; BSW.hide_render=False
def giant(p,sc=1.,rot=(pi,0,0)): GSW.location=(p[0],p[1],p[2]+27*sc); GSW.rotation_euler=rot; GSW.scale=(sc,)*3; GSW.hide_render=False   # p: where the point is
def _crate():
    M=C.Mesh(); [bx(M,(0,s*.62,.0),(2.0,.12,1.1),oak2(),None,.03) for s in(-1,1)]; [bx(M,(s*.98,0,0),(.12,1.3,1.1),oak2(),None,.03) for s in(-1,1)]; bx(M,(0,0,-.5),(1.9,1.2,.1),oak(),None,.02); [bx(M,(s*.95,-.66,0),(.18,.08,1.2),oak(),None,.02) for s in(-1,1)]; bx(M,(0,-.70,.0),(2.0,.06,.18),oak(),RY(.42),.02); q=random.Random(3)
    [M.ball((q.uniform(-.7,.7),q.uniform(-.38,.38),.42+.14*(i%3)),.23,mat('cr_%d'%(i%3),((.74,.08,.05),(.88,.56,.12),(.32,.50,.12))[i%3],.5),'x') for i in range(16)]; M.tube([(-.45,.2,.3),(-.6,.25,.75),(-.85,.3,1.0)],.13,mat('w5_loaf',(.74,.42,.15),.75),'x',n=8); M.tube([(-.1,.3,.3),(-.25,.36,.75),(-.45,.40,1.02)],.13,mat('w5_loaf',(1,1,1)),'x',n=8); o=fxo(M,'Crate',True); o.rotation_mode='XYZ'; return o
CRA=_crate()
def carry(r=None): r=r or KA; m=r.matrix_world@(r.pose.bones['torso'].matrix@r.pose.bones['torso'].bone.matrix_local.inverted()); CRA.matrix_world=m@Matrix.Translation((0,-1.65,2.62)); CRA.hide_render=False
def birds(t,c,r=16,n=9,o=[None]):
    if o[0] is None: M=C.Mesh(); m=mat('bird',(.92,.92,.94),.9); [M.add([(0,0,0)]*6,[[0,1,2],[0,3,1],[4,5,0]],m,'x') for _ in range(12)]; o[0]=fxo(M,'Birds')
    v=np.zeros((12,6,3)); q=random.Random(4)
    for i in range(n): a=t*.45+i*.62+q.random(); R=r*(.7+.5*q.random()); p=np.array([c[0]+cos(a)*R,c[1]+sin(a)*R,c[2]+3*sin(i*2.1)+sin(t*.8+i)]); d=np.array([-sin(a),cos(a),0]); s=np.array([cos(a),sin(a),0]); f=sin(t*9+i*1.7)*.55; b=p-d*.9; v[i]=[p+d*.7,b,p+s*1.5+[0,0,f],p-s*1.5+[0,0,f],b-d*.5+s*.3,b-d*.5-s*.3]
    o[0].data.vertices.foreach_set('co',v.ravel().astype(np.float32)); o[0].data.update(); o[0].hide_render=False
def _quill(M,m): u,v,f=grid(5,8); M.add([((a*2-1)*.30*(sin(pi*min(1,b*.93+.07)**.6)**.6),.10*(a*2-1)**2+.22*b*b,b*1.9) for a,b in zip(u,v)],f,m,'x',True)
class Feathers:   # torn loose, turning over as they fall
    def __init__(s,n,m,name): M=C.Mesh(); _quill(M,m); s.b=np.array([tuple(v) for v in M.v]); f=M.f[:]; s.n=n; M=C.Mesh(); [M.add([(0,0,0)]*len(s.b),f,m,'x',True) for _ in range(n)]; s.o=fxo(M,name); s.u=np.random.default_rng(n).random((n,8))
    def set(s,p,sz,rt):
        p=np.asarray(p,float); a,b,c=np.asarray(rt).T; ca,sa,cb,sb,cc,sc=np.cos(a),np.sin(a),np.cos(b),np.sin(b),np.cos(c),np.sin(c); R=np.empty((s.n,3,3)); R[:,0]=np.stack([cb*cc,sa*sb*cc-ca*sc,ca*sb*cc+sa*sc],1); R[:,1]=np.stack([cb*sc,sa*sb*sc+ca*cc,ca*sb*sc-sa*cc],1); R[:,2]=np.stack([-sb,sa*cb,ca*cb],1); k=np.asarray(sz)*np.clip((np.linalg.norm(p-np.array(cam.location),axis=1)-1.8)/3,0,1); s.o.data.vertices.foreach_set('co',(np.einsum('nij,kj->nki',R,s.b)*k[:,None,None]+p[:,None]).ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False
    def drift(s,t,c,r,h,size=.6,sp=1.1,k=1.): u=s.u; z=(u[:,0]-t*sp/h*(.6+.6*u[:,1]))%1; a=u[:,2]*2*pi; R=r*np.sqrt(u[:,3]); s.set(np.stack([c[0]+np.cos(a)*R+.9*np.sin(t*1.4+u[:,4]*9),c[1]+np.sin(a)*R+.6*np.cos(t*1.1+u[:,5]*9),c[2]+z*h],1),size*(.5+.8*u[:,6])*k*np.minimum(1,np.minimum(z,1-z)*9),np.stack([1.2*np.sin(t*1.3+u[:,4]*9),u[:,5]*6+t*.8*(u[:,6]-.5),1.4*np.cos(t*1.1+u[:,7]*9)],1))
    def burst(s,t,t0,p,v=9,size=.6,dirn=(0,0,0)):
        q=t-t0; u=s.u
        if q<0: return
        a=u[:,0]*2*pi; e=u[:,1]*2.4-.8; d=np.stack([np.cos(a)*np.cos(e),np.sin(a)*np.cos(e),np.sin(e)],1)+np.array(dirn); w=v*(.4+u[:,2])*(1-math.exp(-q*2.6))/2.6; pp=np.array(p)+d*w[:,None]*1.0; pp[:,2]=np.maximum(.15,pp[:,2]-.9*q*(.5+u[:,3])); s.set(pp,size*(.5+.8*u[:,6])*min(1,q*20),np.stack([u[:,4]*6+q*3*(u[:,5]-.5)*4,u[:,5]*6+q*4*(u[:,3]-.5),u[:,7]*6],1))
FE=Feathers(46,mat('fe_white',(.92,.93,.96),.6,emit=.12),'FeathersWhite'); FK=Feathers(46,mat('fe_black',(.02,.016,.02),.5),'FeathersBlack')
# ================================================================ where, and in what light
def m3(a,b,k): return tuple(mix(x,y,k) if isinstance(x,tuple) else lerp(x,y,k) for x,y in zip(a,b))
#       horizon        middle         top             nebula       nk  star  e    sun dir          power colour
MD=dict(
morn=((1,.80,.56),(.46,.68,.88),(.11,.32,.66),(1,.92,.80),.55,0.,.95,(1.0,.25,-.9),4.6,(1,.80,.54)),
flash=((1,.74,.30),(1,.66,.26),(.72,.42,.12),(1,.85,.5),1.,0.,1.15,(.7,.1,-.2),5.0,(1,.72,.30)),
deep=((.86,.90,.62),(.42,.56,.48),(.16,.27,.30),(.8,.9,.7),.3,0.,.78,(.35,.30,0),4.2,(1,.88,.60)),
fire=((.95,.66,.30),(.36,.33,.30),(.10,.13,.20),(1,.7,.4),.6,0.,.62,(.40,.30,.3),3.6,(1,.76,.42)),
slow=((.42,.54,.70),(.16,.24,.38),(.04,.07,.16),(.5,.65,.9),.8,.2,.62,(.35,.30,0),2.2,(.72,.86,1)),
gold=((1,.62,.20),(.24,.15,.10),(.045,.035,.05),(1,.6,.25),1.,.35,.50,(.35,.30,0),1.7,(1,.74,.36)),
dusk=((1,.74,.42),(.40,.36,.36),(.12,.14,.22),(1,.76,.46),.7,0.,.66,(.45,.35,.2),3.4,(1,.80,.50)),
heav=((1,.84,.60),(.62,.74,.96),(.16,.36,.78),(1,.94,.86),.8,0.,1.0,(.9,.15,-.6),4.4,(1,.90,.70)),
hall=((1,.88,.68),(.62,.70,.90),(.26,.36,.62),(1,.9,.8),.3,0.,.62,(.75,.75,0),3.4,(1,.86,.62)),
hush=((.86,.66,.42),(.26,.32,.52),(.08,.12,.28),(1,.8,.6),.3,.2,.38,(.75,.75,0),1.9,(1,.78,.50)),
cloud=((1,.72,.42),(.42,.52,.78),(.08,.16,.42),(1,.80,.60),.8,.35,.85,(.95,.2,-.7),3.8,(1,.80,.54)),
past=((1,.62,.24),(.50,.20,.08),(.07,.03,.05),(1,.55,.25),1.,.6,.85,(1.2,.1,0),4.0,(1,.66,.30)))
def mood(t,a,b=None,k=0): q=MD[a] if b is None else m3(MD[a],MD[b],min(1,max(0,k))); sky(*q[:7],t); sun(*q[7:])
f1=S_('@fight1'); f2=S_('@fight2'); bu=S_('@burst'); TREE_HIT=f1+2.08; TREE_DOWN=f1+4.30; GREAT_HIT=bu+3.30
TR=[(o,*q) for o,q in zip([o for o in SETS['wood'] if o.name.startswith('OldTree')],MV['wtrees'])]; assert len(TR)==len(MV['wtrees'])>50
def split(t):   # the tree that was in the way
    q=t-TREE_HIT; a=0 if q<0 else .035*ez(0,.10,q)+1.36*ei(.55,TREE_DOWN-TREE_HIT,q,2.6); a=a-.05*math.exp(-max(0,t-TREE_DOWN)*6)*abs(sin((t-TREE_DOWN)*16))*(t>TREE_DOWN); MV['SplitL'].rotation_euler=(0,-a,0); MV['SplitR'].rotation_euler=(0,a,0); setm(MV['heartm'],hot=0. if q<0 else .85*(1-ss(q,.6,6.)),t=t)
def wood_(t,a='deep',b=None,k=0,hot=1.,burn=1.,shafts=.16,wind=.35,lean=None,rel=0.):
    """lean: (centre, strength) everything that stands is pushed away from there"""
    show('wood'); mood(t,a,b,k); split(t); setm(MV['floorm'],t=t,hot=hot,burn=burn,burn2=burn*hot); setm(MV['shaftm'],t=t,al=shafts); setm(MV['relief'],lit=min(1,rel*1.4),e=.9+5*rel); e=MD[a][6] if b is None else lerp(MD[a][6],MD[b][6],min(1,max(0,k))); setm(MV['farm'],e=.62*e)
    if t>=GREAT_HIT: MV['great'].hide_render=True; MV['greatb'].hide_render=False
    for i,(o,x,y,kd,a_,s) in enumerate(TR):
        rx,ry=.010*wind*sin(t*1.3+i*1.7),.010*wind*sin(t*1.6+i)
        if lean: c,p=lean; d=math.hypot(x-c[0],y-c[1])+1e-6; q=p*.16*math.exp(-d/38); rx-=(y-c[1])/d*q; ry+=(x-c[0])/d*q
        o.rotation_euler=(RX(rx)@RY(ry)@RZ(a_)).to_euler()
def vale_(t,a='morn',b=None,k=0,brd=1):
    show('vale'); mood(t,a,b,k); MV['wheel'].rotation_euler.x=t*.7
    for o,(x,y) in MV['vwash']: wave(o,t,(x,y,5.4),1.4,2.2,pi/2,.25,y)
    ps,sz,ag=[],[],[]
    for j,c in enumerate(MV['chims'][:7]):
        for i in range(4): f=(t*.13+i/4+j*.13)%1; ps.append((c[0]+1.6*f*f+.4*sin(t*.7+j+i),c[1]+.5*f,c[2]+4.6*f)); sz.append(.35+1.2*f); ag.append(.30+.70*f)
    PC.set(ps,sz,ag); brd and birds(t,(-2,44,27),18)
def hall_(t,a='hall',b=None,k=0,lit_=0.,sh=.16):   # lit_: how many of the seven are awake
    show('throne'); mood(t,a,b,k); setm(MV['shaft2'],t=t,al=sh)
    for i,(kd,p,R_) in enumerate(MV['sym']):
        q=min(1,max(0,lit_*1.-abs(i-3)*1.0)) if lit_<9 else 1
        if q>0: SEV[kd].set(t,p,R_*.96,.08*sin(t*.7+i),q*1.2,1.); SEVB[kd].set(t,V(p)+V((0,-.5,0)),R_*(1.25+.5*q),-t*.25*(1 if i%2 else -1),q*1.1,.22*q); d2('glow',p,r=R_*2.0,k=.32*q,col=ARCH[kd]); d2('flare',p,r=R_*1.5*bump(q,.0,.25,.35,1.),col=ARCH[kd],k=bump(q,.0,.25,.35,1.))
def clouds_(t,a='cloud',b=None,k=0,fall=0.): show('sky'); mood(t,a,b,k); [setattr(o,'location',(0,0,-400)) for o in MV['tuft']] if not fall else None
CL5={}; TG=[V((0,0,0))]; _sh0=stage.shoot
def shoot(p,t,*a,**k): TG[0]=V(t); _sh0(p,t,*a,**k)
stage.shoot=moves.shoot=shoot
def clear5(i):   # no trunk may stand between the lens and a face at any moment of a shot
    if i not in CL5:
        wide=3.2 if stage.SHOTS[i][1].__name__=='signal1' else 1   # the line of light must not end in somebody's leaves
        a,b=stage.TS[i],stage.TS[i+1]; CL5[i]=set()
        for u in(.02,.25,.5,.75,.97):
            for _ in(0,1): D2.clear(); stage.SHOTS[i][1](a+(b-a)*u,u); bpy.context.view_layer.update()
            if MV['great'].hide_render and MV['greatb'].hide_render: return CL5[i]   # not in the forest
            c=cam.matrix_world.translation; f=(cam.matrix_world.to_3x3()@V((0,0,-1))).normalized(); T_=[cam.matrix_world.translation.lerp(TG[0],.8)]+[head(r) for r in CASTL if r.location.y>-800 and not r.children[0].hide_render and 'ghost' not in r.name]
            for o,x,y,kd,a_,s in TR:
                w=V((x-c.x,y-c.y,0)); near=w.length<(4.2 if c.z<8 else 10.)*s
                for h in T_:
                    n=V((h.x-c.x,h.y-c.y,0)); L=n.length
                    if L<.1: continue
                    n/=L; g=w@n; near=near or (-1<g<L+1.5 and (w-n*g).length<(2.7*s if g>6 else 3.4*s)*wide)
                if near: CL5[i].add(o)
    return CL5[i]
def proxies():   # far trees throw their shadow from a light copy of themselves
    M={}; bpy.context.view_layer.update()
    for o,*_ in TR:
        if o.data.name not in M:
            q=bpy.data.objects.new('dec',o.data.copy()); SC.collection.objects.link(q); d=q.modifiers.new('d','DECIMATE'); d.ratio=.14; bpy.context.view_layer.update(); m=bpy.data.meshes.new_from_object(q.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(q); M[o.data.name]=m
        q=bpy.data.objects.new('Shade',M[o.data.name]); SC.collection.objects.link(q); q.parent=o; q.visible_camera=False; q.hide_render=True; PX[o]=q
PX={}; CUL={}; NEARC={}
def cull(i):
    r=cull_(i); PX or proxies()
    for o,q in PX.items(): n=o in NEARC[i]; o.visible_shadow=n; q.hide_render=n or o.hide_render or o in r
    return r
def cull_(i):   # what no moment of this shot can see, and whose shadow cannot reach the picture, is not drawn: same picture, faster frames
    if i in CUL: return CUL[i]
    a,b=stage.TS[i],stage.TS[i+1]; C_=[]; far=clear5(i)
    for u in(.01,.12,.25,.38,.5,.62,.75,.88,.99):
        for _ in(0,1): D2.clear(); stage.SHOTS[i][1](a+(b-a)*u,u); bpy.context.view_layer.update()
        m=cam.matrix_world; q=m.to_3x3(); C_.append((m.translation.copy(),q.transposed(),(q@V((0,0,-1))).normalized(),18/cam.data.lens*1.35))
        if u==.01: O={o:o.matrix_world.copy() for l in SETS.values() for o in l if o.type=='MESH' and not o.hide_render and len(o.data.polygons)>1500}
        else: O={o:w for o,w in O.items() if o.matrix_world==w}   # only what stands still
    CUL[i]=set(far); NEARC[i]={o for o,*_ in TR if o in O and min((V((o.matrix_world.translation.x-p.x,o.matrix_world.translation.y-p.y,0))).length for p,*_ in C_)<15}
    for o,w in O.items():
        B_=[w@V(c) for c in o.bound_box]; c=sum(B_,V())/8; r=max((x-c).length for x in B_); keep=False
        for p,q,f,k in C_:
            d=c-p; l=q@d; z=-l.z; g=min(30,max(0,d@f)); keep=keep or (d-f*g).length<r+16 or (z>-r and abs(l.x)<(z*k*.60+r*1.25+2) and abs(l.y)<(z*k+r*1.45+2))
        if not keep: CUL[i].add(o)
    return CUL[i]
stage.clear_lens=cull
SH=[]
def sh(t0): return lambda f:(SH.append((round(t0,3),f)),f)[1]
def ph(r,u,a0,a1,d,lens=44,dz=0.,dx=0.,d1=None,oz=0.,**k):   # a portrait of a head that may be anywhere: on the ground, in the air
    c=head(r)+V((0,0,oz)); a=lerp(a0,a1,u*u*(3-2*u)*.5+u*.5)+r.rotation_euler.z*(1 if 'abs_' not in k else 0); k.pop('abs_',0); q=lerp(d,d1 or d,u); p=c+V((sin(a)*q,-cos(a)*q,dz)); sd=V((cos(a),sin(a),0)); shoot(p,c+sd*dx,lens,**k)
def swing(i,t,t0,r,dur=.20,R_=6.2,a=(2.5,-1.0),tilt=0.,al=1.,side=1,z=3.6):   # the stroke of a blade drawn in the plane he cuts in
    q=(t-t0)/dur
    if q<0 or q>2.6: return
    y=r.rotation_euler.z; f=V((sin(y),-cos(y),0)); s=V((cos(y),sin(y),0))*side; v=(V((0,0,1))*cos(tilt)+s*sin(tilt)).normalized(); e=ez(0,1,q,2.2); SL[i].set(t,V((r.location.x,r.location.y,0))+V((0,0,r.location.z+z*r.scale[0])),f,v,R_,lerp(*a,e),a[0]-(a[0]-a[1])*max(0,ez(.55,2.4,q,2)),.42,al*(1-ss(q,1.5,2.6)))
def fire_(t,r=SO,k=1.): p=r.location; q=WSO.p; n=min(44,len(q)); s=WSO.sparks(44); FG.set(t,s-np.array([0,0,.4]),(1.2+1.5*FG.r[:,5])*k*r.scale[0]*.8,.42*r.scale[0]*k,lean=(0,0,.0),al=.9*min(1,k)); MG.rise(t,(p.x,p.y,p.z+1),4.5,9,.06,.35,k)   # wings alight
def aeron_gold(t,k=1.,b=2,aura=.62): p=KA.location; AG.set(t,(p.x,p.y,p.z),1.0,k,aura); F2.body(t,(p.x,p.y,p.z+.1),1.45,7.4,.85*k,34); MG.rise(t,(p.x,p.y,p.z),3.4,9,.05,.45,k); lit(); setm(MK,k=1.1,al=1.); b and arcs(t,(p.x,p.y,p.z+.5),1.7,5,(1,.80,.34),int(b*k+.5),.05); d2('glow',(p.x,p.y,p.z+3),r=6,k=.30*k,col=(1,.72,.28))
def embers(t,c=(0,9,0),k=1.): ME.rise(t,c,11,9,.05,.16,k)
def crater_smoke(t,k=1.): PD.set([(CR[0]+sin(i*2.4)*3.4,CR[1]+cos(i*1.7)*2.8,((t*.16+i/18)%1)*8+.2) for i in range(18)],[(.6+1.5*((t*.16+i/18)%1))*k for i in range(18)],[.20+.80*((t*.16+i/18)%1) for i in range(18)])
HD=V((0,0,0))
# ================================================================ 1. the hook
fa=S_('@fall'); CRASH=fa+2.42; HT['crash']=(CRASH,'gold',10)
@sh(0.)
def fall1(t,u):   # something the size of a tower, point first, on fire
    q=t; clouds_(t,fall=1); sp=70; giant((0,0,-9+1.2*u),1.,(pi,0,t*1.6))
    for i,o in enumerate(MV['tuft']): a=i*2.4; R_=24+30*((i*7)%11)/11; z=((i*.137+t*1.15)%1)*150-85; o.location=(cos(a)*R_,abs(sin(a))*R_+6,z); o.scale=(5+(i%4)*2.2,)*3
    n=44; k=FG.r; FG.set(t,np.stack([(1.7+.6*k[:,2])*np.where(np.arange(44)%2,1,-1),1.2+k[:,2],-4+k[:,0]*24],1),4.5+4*k[:,5],.62,al=.9); s=np.linspace(0,1,34); RG.set([[(cos(i*1.05+t*7+x*4)*(3.4+3.2*x),sin(i*1.05+t*7+x*4)*(3.4+3.2*x),-9+52*x) for x in s] for i in range(6)],.20*(np.sin(pi*s)**.6)[None],t=t); BG.set(t,(0,2.5,14),(2.2,2.2,90),.45); FALLS[0].set(t,(0,0,26),12,t*1.2,1.2,.9,flat=True); arcs(t,(0,0,-6),2.6,24,(1,.86,.50),4,.16)
    shoot((8.8-1.5*u,-17+2*u,-14+3*u),(0,0,5+2*u),24,hand=3,roll=.10); d2('speed',ang=90,k=.8,col=(1,.93,.78)); d2('glow',(0,0,-7),r=9,k=.6,col=G_); lights((0,0,0),2.6,1,(1,.80,.46),(1,.62,.25),1.6); MG.set((MG.u[:,:3]-.5)*[22,22,60]+[0,0,(t*0)],.09*np.ones(150))
@sh(1.42)
def fall2(t,u):   # the forest looks up
    wood_(t,'deep','flash',ss(t,1.5,2.4)*.8,hot=0,burn=0,wind=1+3*u,shafts=.10); z=150*(1-ei(1.0,CRASH,t,1.5)); giant((CR[0],CR[1],max(-6,z)),1.,(pi,0,t)); BG.set(t,(CR[0],CR[1]+4,z+16),(1.8,1.8,160),.6); s=np.linspace(0,1,34); RG.set([[(CR[0]+cos(i*.9+x*5+t*5)*(4+3*x),CR[1]+sin(i*.9+x*5+t*5)*(4+3*x),z-3+60*x) for x in s] for i in range(7)],.26*(np.sin(pi*s)**.6)[None],t=t); d2('glow',(CR[0],CR[1],z+8),r=16,k=.5+.6*u,col=G_); d2('rays',(CR[0],CR[1],z+20),k=.7*u,col=(1,.80,.42)); R3.set(t,(CR[0],CR[1],62),(28*ez(1.42,2.3,t),)*2+(8,),.8*(1-u*.4)); d2('leaves',n=20,col=(.40,.52,.16),k=1.); shoot((3.5,-13.5,1.3),(.2,9,17),19,hand=1.5+2*u); lights((0,9,8),1.+2*u,1,(1,.78,.42))
@sh(CRASH-.10)
def crash(t,u):   # heaven lands
    q=t-CRASH; wood_(t,'flash','fire',ss(q,.3,1.1),hot=ss(q,.0,.5)*1.4,burn=float(q>0),wind=2,shafts=.0,lean=(CR,1.5*bump(q,0,.10,.35,1.2)+.0)); c=(CR[0],CR[1],0); q<.42 and giant((CR[0],CR[1],-5.5 if q>0 else 6*(-q/.1)),1.,(pi,0,CRASH)); hit(t,CRASH,(0,8,3),(1,.80,.36),11,1.5); BG.set(t,(0,9,-2),(3.4*(1+.8*ez(0,.3,q)),)*2+(110,),.95*(1-ss(q,.55,1.05))*(q>0)); B2.set(t,(0,9,-2),(1.7,1.7,110),.9*(1-ss(q,.35,.8))*(q>0)); DG.set(t,c,24*ez(0,.7,q),.8*(1-ss(q,.35,.85))); [shock(R,t,CRASH+d,(0,9,z),r,l) for R,d,z,r,l in((R2,0,.5,58,1.0),(R3,.07,1.6,44,.8),(R1,.14,.4,70,1.2))]; PU.blast(t,CRASH,c,24,1.7,.55); PB.blast(t,CRASH+.02,c,13,1.0,1.1); S1.burst(t,CRASH,c,21,22,.55,90); SG.burst(t,CRASH+.40,(0,9,8),17,12,.32,110,up=1.4); d2('glow',(0,9,6),r=34,k=1.5*(1-ss(q,.3,1.0))*(q>0),col=(1,.76,.34)); d2('warp',(0,9,3),kind='ring',r=52*ez(0,.8,q),k=1.2*(1-ez(0,.8,q))); d2('leaves',n=40,col=(1,.72,.26),k=1.5); shoot((-15.5,-14.5,3.8),(0,9,8.5),21,hand=1.5); lights((0,9,8),4*(1-.7*u),1,(1,.76,.38),(1,.62,.25),1.4)
@sh(CRASH+1.02)
def cloudwave(t,u):   # the clouds are torn open from below
    q=t-CRASH-1.02; clouds_(t,fall=1); e=ez(0,1.0,q,2.2)
    for i,o in enumerate(MV['tuft']): a=i*2.4; R_=(5+6*(i%4))+(24+9*(i%4))*e; o.location=(cos(a)*R_,sin(a)*R_,-12+3*(i%3)-3*e); o.scale=(6.5+2*(i%3)-2*e,)*3; o.rotation_euler=(.4*e,0,i*.8+e)
    BG.set(t,(0,0,-60),(3.6*(1-.4*u),)*2+(150,),.95); B2.set(t,(0,0,-60),(1.7*(1-.5*u),)*2+(150,),.9); shock(R2,t,CRASH+1.02,(0,0,-6),64,1.3); shock(R3,t,CRASH+1.14,(0,0,-3),46,1.1); s=np.linspace(0,1,34); RG.set([[(cos(i*1.05+x*3+t*3)*(3+2*x),sin(i*1.05+x*3+t*3)*(3+2*x),-30+80*x) for x in s] for i in range(6)],.6,t=t); d2('warp',(0,0,-4),kind='ring',r=60*e,k=1-e*.8); d2('glow',(0,0,-8),r=30,k=.9*(1-.5*u),col=G_); d2('rays',(0,0,-10),k=.7,col=(1,.82,.46)); arcs(t,(0,0,-10),8,24,(1,.88,.55),5,.25); shoot((26,-52,28+5*u),(0,0,-2+4*u),23,roll=-.05); lights((0,0,4),4,1,(1,.80,.45))
cr=S_('@crawl')
def prone(r,t,x,y,yaw=0,up=0.,reach=0.,sc=None):   # on his belly. up: how far the chest is off the ground, reach: phase of the crawl
    s=sin(reach); v=B(t=(-.10-.30*up,.10*s,.10*s),h=(-.55-.45*up,0,-.12*s),l=(lerp(2.0,1.35,min(1,max(0,up)))+.5*s*(1-.8*min(1,up)),.95-.35*min(1,up),0),r=(lerp(2.0,1.35,min(1,max(0,up)))-.5*s*(1-.8*min(1,up)),.95-.35*min(1,up),0),el=.55-.35*s,er=.55+.35*s,a=(-.10+.16*s,.14),b=(-.10-.16*s,.14),ka=.25+.35*max(0,-s),kb=.25+.35*max(0,s)); pose(r,v); sc=sc or r['sc']; body(r,x,y,fz(x,y)-2.6*sc+.62*sc,yaw=yaw,pitch=1.42-.30*up,sc=sc)
def fallen_(t,x,y,up=0,reach=0.,**f): prone(SO,t,x,y,0,up,reach); face(SO,t,**f); wings(t,.42,-.42+.05*sin(t*2.2),.10+.06*sin(t*5))
@sh(cr)
def crawl(t,u):   # hand over hand, out of his own grave
    q=t-cr; wood_(t,'fire',hot=1.2,shafts=.05,wind=.8); y=5.4-2.4*u-.18*sin(q*4.4); fallen_(t,0,y,.12,q*4.4,sad=.6,angry=.3,open=.35+.2*sin(t*6),blink=.35*(sin(t*3)>.6)); crater_smoke(t); embers(t,k=1.2); FG.set(t,np.stack([CR[0]+np.cos(FG.r[:,0]*6.28)*(3.8+2.4*FG.r[:,1]),CR[1]+np.sin(FG.r[:,0]*6.28)*(3.8+2.4*FG.r[:,1]),0*FG.r[:,2]+.3],1),1.0+1.5*FG.r[:,5],.42,al=.9); laid((3.1,3.3,.22),(pi/2-.05,0,.9)); d2('glow',(0,9,3),r=14,k=.5,col=G_); d2('embers',n=16,col=(1,.60,.20),k=.8); shoot((1.7-.5*u,-4.4-.4*u,2.3),(-.05,5,2.2),27); lights(head(SO),.8,1,(1,.78,.50),(1,.55,.20),2.0)
@sh(cr+1.55)
def boots_(t,u):   # and there are feet in front of him
    wood_(t,'fire',shafts=.05,wind=.6); fallen_(t,0,2.8,.15+.75*ss(u,.25,.8),(1.55)*4.4*(1-.0*u),wide=ss(u,.3,.7),sad=.5,open=.3); pose(KA,alive('stand',t,KA)); put(KA,.4,-8.2,yaw=pi); crater_smoke(t); embers(t); laid((3.1,3.3,.22),(pi/2-.05,0,.9)); shoot((-3.4,-12.2,2.7),(-.7,1.2,1.7),27); lights(head(SO),.75,-1,(1,.80,.52),(1,.55,.20),1.8)
HK=(0,2.8)
def hook_(t,up=.9,**f): fallen_(t,*HK,up,6.8,**f); pose(KA,alive('stand',t,KA)); put(KA,.4,-8.2,yaw=pi); crater_smoke(t); embers(t)
@sh(S_('a1')-.05)
def a1(t,u): wood_(t,'fire',shafts=.05,wind=.5); hook_(t,.9); say(SO,t,'a1',wide=.9,sad=.7); ph(SO,u,.34,.20,5.4,38,.55,oz=-.25); lights(head(SO),.75,1,(1,.82,.56),(1,.55,.20),1.8)
@sh(S_('k1')-.35)
def k1(t,u): wood_(t,'fire',shafts=.10,wind=.5); hook_(t,.9); pose(KA,alive(B(t=(.08,0,.05),h=(.20,.10,.0),l=(.05,.12,0),r=(.30,.10,0),el=.25,er=.5,a=(.05,.06),b=(-.05,.06)),t,KA)); say(KA,t,'k1',sad=.35,wide=.15); shoot((-1.5-.3*u,-2.6,1.5),(.35,-8.2,4.25),33); lights(head(KA),.7,1,(1,.84,.60),(.9,.95,.75),1.2)
@sh(S_('@raise'))
def raise_(t,u): wood_(t,'fire',shafts=.0,wind=.5); hook_(t,.95+.25*u,wide=.4+.6*u,sad=.5,open=.15+.35*u); wings(t,.42+.2*u,-.4+.2*u,.12+.5*u); ph(SO,u,-.12,-.04,4.1,42,.25,oz=-.10); lights(head(SO),.7,-1,(1,.80,.50),(1,.55,.18),2.2); eyes(SO,(1,.72,.30),.35*u)
@sh(S_('a2')-.06)
def a2(t,u):
    q=t-S_('a2'); wood_(t,'fire','flash',.25,shafts=0,wind=2); hook_(t,1.2); wings(t,lerp(.6,1.,ez(0,.5,q)),lerp(-.3,.42,ez(0,.5,q)),lerp(.4,1.1,ez(0,.7,q)),3.2); say(SO,t,'a2',wide=1,angry=.8,sad=.3,amp=1.5); fire_(t,k=.7*ss(q,.1,.6)); ph(SO,u,.05,.10,4.6,30,-.55,oz=.15,hand=4); lights(head(SO),1.0,1,(1,.80,.50),(1,.55,.18),2.4); d2('speed',ang=0,k=.0); d2('lines',head(SO),k=.55,col=(1,.90,.66)); shock(R2,t,S_('a2')+.05,(HK[0],HK[1],.3),24,.8)
@sh(S_('@title'))
def title(t,u): clouds_(t,'past',fall=1); [setattr(o,'location',(0,0,-400)) for o in MV['tuft']]; giant((0,0,-12+4*u),1.,(pi,0,.35+.25*u)); FALLS[0].set(t,(0,6,8),19,t*.12,1.2,.8); MG.rise(t,(0,0,-20),22,44,.14,.12); BG.set(t,(0,0,18),(1.6,1.6,70),.5); shoot((0,-52,2),(0,0,6),30); lights((0,0,4),3,1,(1,.78,.42)); d2('rays',(0,3,8),k=.7,col=(1,.76,.36))
# ================================================================ 2. an ordinary morning
vi=S_('@village')
def folk_(t,who=None):   # everyone has something to do
    P_=((FRU,-4.0,8.6,1.9),(POT,4.3,12.2,-1.8),(GRA,-4.1,-3.4,1.7),(SHE,3.2,24.5,-.4),(CAR,-2.6,19.5,2.6)); 
    for i,(r,x,y,a) in enumerate(P_):
        if who and r not in who: continue
        if r is CAR: go(r,t,vi-1,vi+16,(-2.4,30),(-2.9,-3),r['sc'])
        else: pose(r,alive(B(t=(.05,0,.12*sin(t*.9+i)),h=(.02,0,.25*sin(t*.7+i*2)),l=(.9+.35*sin(t*2.1+i),.1,0),r=(.8+.35*sin(t*2.4+i*2),.1,0),el=.9,er=.9),t,r)); put(r,x,y,vh(x,y),yaw=a,sc=r['sc'])
        face(r,t,smile=.7)
def kids(t,y0=26,y1=-12,t0=None,d=4.6):
    t0=vi if t0 is None else t0
    for i,(r,dx) in enumerate(((KIA,-1.0),(KIB,1.1))): e=(t-t0-.28*i)/d; x=dx+.9*sin(e*7+i); go(r,t,t0+.28*i,t0+.28*i+d,(dx,y0),(dx,y1),r['sc'],True); r.location.x=x; face(r,t,smile=1,open=.7)
@sh(vi)
def vil1(t,u):   # down from the birds into the street
    vale_(t); folk_(t); kids(t); go(KA,t,vi-1,vi+9,(1.6,36),(1.6,6)); face(KA,t); e=u*u*(3-2*u)*.6+u*.4; shoot(V((-3.5,-27,17.5)).lerp(V((-.4,-14,6.4)),e),V((-1,34,15)).lerp(V((0,20,5.6)),e),24); lights((0,4,4),.2); d2('petals',n=12,col=(1,.93,.80),k=.6); d2('flare',(-30,120,64),r=26,k=.35,col=(1,.86,.60))
@sh(vi+2.25)
def vil2(t,u):   # stalls, bread, a chase
    vale_(t); folk_(t,(FRU,GRA,SHE)); t0=vi+1.35; kids(t,17,-7,t0,2.9); pose(FRU,track(t-vi,[(2.2,B(l=(1.2,.1,0),r=(1.0,.1,0),el=.9,er=.9)),(2.9,B(t=(-.05,0,.3),h=(-.08,0,.45),l=(.5,.2,0),r=(2.3,.35,0),el=.6,er=.5))])); FRU.pose.bones['armL.R']; put(FRU,-4.0,8.6,vh(-4,8.6),yaw=1.3,sc=FRU['sc']); face(FRU,t,smile=1,open=.5); shoot((2.7-.5*u,-4.6,2.4),(-1.9,8.6,3.4),29); lights((-3,7,4),.45,1,(1,.88,.68)); d2('petals',n=12,col=(1,.93,.80),k=.6)
CPOSE=B(t=(-.08,0,0),l=(1.12,.0,-.02),r=(1.12,.0,.02),el=.38,er=.38)
def carrying(t,x,y,yaw,**k): v=alive(CPOSE,t,KA); v[3:6]+=np.array(k.get('h',(0,0,0))); pose(KA,v); put(KA,x,y,vh(x,y),yaw=yaw); carry()
@sh(vi+3.70)
def vil3(t,u):   # him
    q=t-vi-3.7; vale_(t); folk_(t,(FRU,POT,SHE)); ph_,_=go(KA,t,vi+2.4,S_('l1')+.35,(1.4,20.5),(1.9,5.6)); [P(KA,b,1.12) for b in('armU.L','armU.R')]; [P(KA,b,.38) for b in('armL.L','armL.R')]; P(KA,'torso',-.06,.03*sin(ph_),.03*sin(ph_)); carry(); face(KA,t,smile=.25); y=KA.location.y; shoot((-1.3+.6*u,y-8.6,2.9),(KA.location.x-.1,y,3.8),36); lights(head(KA),.55,1,(1,.88,.68),(1,.80,.55),1.3); d2('petals',n=10,col=(1,.93,.80),k=.5)
KV=(2.1,5.4); LV=(-2.0,2.7)
def duo(t,h=(0,0,0),lp=None,lk=None,k=0,b='morn'):
    carrying(t,*KV,yw(KV,LV),h=h); pose(LY,alive(lp if lp is not None else HIPS,t,LY)); put(LY,*LV,vh(*LV),yaw=yw(LV,KV),sc=.95); folk_(t,(POT,SHE,FRU))
HIPS=B(t=(-.04,.06,0),h=(-.05,-.12,0),l=(.12,.72,0),r=(.12,.72,0),el=1.25,er=1.25,a=(.05,.05),b=(-.08,.12),ka=.05)
for _k in(8,11): HIPS[_k]=0
@sh(S_('l1')-.30)
def l1(t,u): vale_(t); duo(t,(.02,0,.0)); say(LY,t,'l1',smile=.8,angry=.12); face(KA,t); cu(LY,u,-.42,-.30,5.4,46,.1,4.35,.35); lights(head(LY),.55,1,(1,.90,.72),(1,.80,.5),1.5)
@sh(S_('k2')-.22)
def k2(t,u): vale_(t); duo(t,(-.02,0,-.12*u)); say(KA,t,'k2',smile=.35); face(LY,t,smile=.6); cu(KA,u,.40,.30,5.3,46,.1,4.5,-.3); lights(head(KA),.5,-1,(1,.90,.72),(1,.80,.5),1.5)
@sh(S_('l2')-.20)
def l2(t,u):
    q=t-S_('l2'); vale_(t); w=track(q,[(-.2,HIPS),(.4,B(t=(-.08,.05,.1),h=(-.22,.18,.25),l=(.12,.72,0),r=(.75,.75,.1),el=1.25,er=1.3)),(1.3,B(t=(.02,.03,0),h=(.02,-.08,0),l=(.12,.72,0),r=(.45,.6,.2),el=1.25,er=1.2))]); duo(t,(0,0,0),w); say(LY,t,'l2',smile=1,blink=bump(q,.1,.25,.7,.85)); cu(LY,u,-.86,-.98,5.0,33,-.1,4.1,.15); face(KA,t,smile=.4); lights(((KV[0]+LV[0])/2,4,4),.6,1,(1,.90,.72),(1,.80,.5),1.4)
mk=S_('@mark')
@sh(mk)
def mark1(t,u): vale_(t); w=HIPS.copy(); w[3]=.12+.18*ss(u,.2,.7); w[5]=.10; duo(t,(0,0,0),w); face(LY,t,smile=.6*(1-ss(u,.3,.6)),wide=.6*ss(u,.4,.7)); setm(MK,k=.10,al=1); cu(LY,u,.30,.22,4.7,46,-.1,4.35); lights(head(LY),.55,1,(1,.90,.72),(1,.72,.35),1.6)
def wrist(t,al,k,u):   # the hand that holds the crate, and what is written on it
    duo(t,(.35,0,-.1)); setm(MK,k=k,al=al,e=4.2); p=at(KA,'armL.R',(-1.51,-.55,2.36)); n=(p-at(KA,'armL.R',(-1.51,.0,2.36))).normalized(); y=KA.rotation_euler.z; f=V((sin(y),-cos(y),0)); s=V((cos(y),sin(y),0)); shoot(p+n*2.5+f*1.3-s*(.9-.3*u),p-V((0,0,.05)),46,dof=p,fst=2.6,hand=.6); d2('glow',p,r=1.5,k=.75*al,col=(1,.74,.28)); d2('flare',p,r=1.0*al*(1+.12*sin(t*21)),k=.5*al,col=G_); lights(p+V((0,0,-.6)),.28,1,(1,.90,.72)); MG.rise(t,p-V((0,0,.3)),.55,1.5,.012,.5,al)
@sh(mk+.85)
def mark2(t,u): vale_(t); wrist(t,.65+.35*sin(t*7),.04+.09*ss(u,0,.8),u)
@sh(S_('l3')-.10)
def l3(t,u): vale_(t); duo(t,(.1,0,-.05),B(t=(.16,.0,.1),h=(.10,.1,0),l=(.12,.3,0),r=(1.25,.10,.1),el=.5,er=.35,a=(.2,.05),b=(-.2,.1),ka=.2)); say(LY,t,'l3',wide=.7); setm(MK,k=.12); cu(LY,u,-.30,-.24,4.9,46,.05,4.35,.2); lights(head(LY),.55,1,(1,.90,.72),(1,.72,.35),1.6)
go_=S_('@gone')
@sh(go_)
def gone1(t,u): vale_(t); q=t-go_; wrist(t,1-ss(q,.15,.60)+.3*(int(q*30)%5==0)*(q<.6),.12,u); d2('sparks',at(KA,'armL.R',(-1.51,-.55,2.36)),q=min(.99,max(0,q-.2)/.6),r=1.3,col=G_,n=14,seed=5)
@sh(go_+.82)
def gone2(t,u): vale_(t); duo(t,(.42-.10*u,0,-.18)); face(KA,t,wide=.5,sad=.4); cu(KA,u,-.30,-.24,4.8,46,-.35,4.45); lights(head(KA),.5,1,(1,.90,.72),(1,.80,.5),1.4)
@sh(S_('k3')-.10)
def k3(t,u): vale_(t); k=ss(u,.0,.5); duo(t,(.32*(1-k),0,-.18*(1-k)+.35*ss(u,.55,.8))); say(KA,t,'k3',sad=.25,lookL=.5*ss(u,.5,.7)); cu(KA,u,.26,.20,5.0,46,.05,4.5); lights(head(KA),.5,-1,(1,.90,.72),(1,.80,.5),1.4)
th=S_('@thunder'); FL=th+.55
def skyflash(t): q=t-FL; return max(0,.95*bump(q,0,.06,.12,.55)+.55*bump(q,.62,.66,.7,1.3))
@sh(th)
def thunder1(t,u):   # behind the mountains a line of gold, and the sky answers
    q=t-FL; k=skyflash(t); vale_(t,'morn','flash',k); folk_(t); duo(t,(-.15*ss(q,.2,.6),0,.0)); [put(r,r.location.x,r.location.y,r.location.z,yaw=lerp(r.rotation_euler.z,pi*.95,ss(q,.3,.9)),sc=r['sc']) for r in(FRU,POT,GRA,SHE)]; KA.rotation_euler.z=lerp(yw(KV,LV),pi*.97,ss(q,.15,.6)); LY.rotation_euler.z=lerp(yw(LV,KV),pi*1.03,ss(q,.2,.65)); bpy.context.view_layer.update(); carry(); z=lerp(330,60,min(1,max(0,(q+.35)/.42))); BG.set(t,(-34,300,z),(1.9,1.9,300),.95*(q>-.35)*(1-ss(q,.25,.8))); d2('glow',(-34,300,95),r=120,k=1.2*k,col=(1,.78,.34)); d2('rays',(-34,300,100),k=.9*k,col=(1,.80,.40)); q>0 and q<.5 and [d2('bolt',(-34+20*s,300,230),(-34+70*s,300,150),w=1.6,col=(1,.86,.5),seed=int(t*15)*5+int(s*9),j=.25) for s in(-1,-.4,.5,1)]; shock(R3,t,FL,(-34,300,150),150,1.4,(.5,0,0)); shoot((1.4,-12.5,3.4),(-1.2,30,14.5),26); lights((0,4,4),.4+1.2*k,1,(1,.84,.5))
@sh(th+1.62)
def thunder2(t,u):   # gold on their faces
    q=t-FL; k=max(skyflash(t),.35*(1-u)); vale_(t,'morn','flash',.75*k); folk_(t,(SHE,)); w=B(t=(-.08,0,0),h=(-.25,0,0),l=(.5,.15,0),r=(1.7,-.1,.2),el=.9,er=1.3); pose(KA,alive(CPOSE,t,KA)); KA.pose.bones['head']; P(KA,'head',-.20,0,0); put(KA,1.7,5.0,0,yaw=pi*.0+.25,sc=1.); carry(); pose(LY,alive(w,t,LY)); put(LY,-2.1,4.4,0,yaw=.10,sc=.95); LY.rotation_euler.z=.05; face(LY,t,wide=1,open=.6); face(KA,t,wide=.6); setm(MK,k=.12,al=.9*k+.15); shoot((-.6+.4*u,-4.6,2.7),(-.1,5,3.8),33); lights((0,4.6,4.4),.8+1.6*k,1,(1,.78,.40),(1,.70,.35),1.2); d2('leaves',n=22,col=(.75,.80,.35),k=1.3); d2('blur',(0,5,4),k=0.)
@sh(th+2.72)
def leaves_(t,u):   # he is already walking
    q=t-th-2.72; vale_(t); folk_(t,(FRU,GRA)); CRA.location=(2.3,8.2,.62); CRA.rotation_euler=(0,0,.4); CRA.scale=(1,)*3; CRA.hide_render=False; go(KA,t,th+2.2,th+6.4,(1.2,9.0),(.2,-6.0),runs=True); face(KA,t,angry=.45); pose(LY,alive(B(t=(.18,0,.1),h=(0,0,0),l=(.2,.2,0),r=(1.5,.1,0),el=.4,er=.2,a=(.25,.05),b=(-.25,.08),ka=.25),t,LY)); put(LY,-1.9,10.2,0,yaw=.35,sc=.95); face(LY,t,wide=.6,open=.5,sad=.4); y=KA.location.y; shoot((-2.3,y-8.0,1.5),(KA.location.x-.3,y,3.9),29); lights(head(KA),.6,1,(1,.88,.66),(1,.80,.5),1.4)
# ================================================================ 3. the soldier
fo=S_('@forest'); AP=(.0,1.6)
def lying(t,up=0.,**f): prone(SO,t,*AP,0,up,.6); face(SO,t,**f); wings(t,.36,-.45+.03*sin(t*1.6),.04+.03*sin(t*3),ruf=.4); laid((3.3,2.4,.20),(pi/2-.05,0,.9)); crater_smoke(t,.8)
@sh(fo)
def forest1(t,u):   # nothing here has ever been cut
    wood_(t,shafts=.26,wind=.15); go(KA,t,fo-.4,fo+4.8,(-1.2,-27,0),(-.4,-11.5,0)); KA.location.z=fz(*KA.location[:2]); face(KA,t); lying(t,blink=1,sad=.4); e=u; shoot((2.6-.8*u,-36.5+4*u,3.1),(-.6,-6+2*u,9.0-1.0*u),20); lights((KA.location.x,KA.location.y,4),.5,1,(1,.92,.70),(1,.90,.60),1.6); d2('embers',n=8,col=(1,.93,.66),k=.5); MG.rise(t,(-1,-16,0),14,9,.03,.03)
@sh(fo+2.25)
def forest2(t,u):   # no birds
    q=t-fo-2.25; wood_(t,shafts=.24,wind=.0); go(KA,t,fo-.4,fo+4.8,(-1.2,-27,0),(-.4,-11.5,0)); x,y=KA.location[:2]; KA.location.z=fz(x,y); P(KA,'head',-.05,0,.65*sin(q*2.0)); face(KA,t,lookL=max(0,sin(q*2.0)),lookR=max(0,-sin(q*2)),sad=.2); shoot((-3.3,y+7.4,2.9),(x+.1,y,4.0),34); lights(head(KA),.5,1,(1,.92,.70),(1,.90,.60),1.6); d2('embers',n=8,col=(1,.93,.66),k=.5)
sy=S_('@symbol')
@sh(sy)
def symbol1(t,u):   # written across the whole clearing
    wood_(t,hot=1.35,shafts=.12,wind=.1); lying(t,blink=1,sad=.4); pose(KA,alive('stand',t,KA)); put(KA,-.3,-9.6,yaw=pi); embers(t); FG.set(t,np.stack([CR[0]+np.cos(FG.r[:,0]*6.28)*(8.6+1.4*FG.r[:,1]),CR[1]+np.sin(FG.r[:,0]*6.28)*(8.6+1.4*FG.r[:,1]),0*FG.r[:,2]+.02],1),.7+1.3*FG.r[:,5],.36,al=.85); e=u*u*(3-2*u); shoot(V((1.5,-13.5,14)).lerp(V((-1.5,-15.5,23.5)),e),V((0,4,1)).lerp(V((0,7.0,0)),e),24); lights((0,2,3),.6,1,(1,.80,.5)); d2('glow',(0,9,1),r=14,k=.4,col=G_)
@sh(sy+1.75)
def symbol2(t,u):   # a man with wings
    wood_(t,hot=1.3,shafts=.12,wind=.1); lying(t,.0,blink=1,sad=.5,open=.12); go(KA,t,sy+1.5,sy+3.4,(-.6,-9.8),(-1.2,-6.0)); face(KA,t,wide=.7); embers(t); shoot((4.8-.6*u,-9.6,1.8),(-.1,1.0,2.4),29); lights((0,1,3),.7,1,(1,.84,.6),(1,.6,.25),1.6)
KP=(-1.2,-5.6)
def meet(t,v='stand',**f): pose(KA,alive(v,t,KA)); put(KA,*KP,yaw=yw(KP,AP)); face(KA,t,**f)
@sh(S_('k4')-.15)
def k4(t,u): q=t-S_('k4'); wood_(t,shafts=.14,wind=.1); lying(t,0,blink=1,sad=.5); meet(t,track(q,[(-.15,'stand'),(.7,B(t=(.22,0,.1),h=(.08,.06,0),l=(.2,.2,0),r=(1.05,.10,0),el=.4,er=.25,a=(.35,.06),b=(-.2,.06),ka=.35,kb=.1,z=-.08))])); say(KA,t,'k4',sad=.6); embers(t); cu(KA,u,-.30,-.20,5.4,42,-.35,4.35); lights(head(KA),.6,1,(1,.86,.62),(1,.70,.35),1.5)
lk=S_('@look')
@sh(lk)
def look_(t,u): wood_(t,'deep','fire',.4,shafts=.1,wind=.1); k=ss(u,.15,.8); lying(t,.95*k,blink=1-ss(u,.1,.35),wide=ss(u,.5,.8),sad=.5,open=.3*k); meet(t); embers(t); ph(SO,u,.30,.20,5.0,38,-.40+.2*k,oz=-.1); lights(head(SO),.7,1,(1,.84,.60),(1,.6,.25),1.8)
@sh(S_('a3')-.08)
def a3(t,u): wood_(t,'deep','fire',.4,shafts=.1,wind=.1); lying(t,.95,wide=1,sad=.6); say(SO,t,'a3',wide=1,sad=.6); meet(t); embers(t); ph(SO,u,.10,.04,4.2,40,-.30,oz=-.05); lights(head(SO),.7,1,(1,.84,.60),(1,.6,.25),1.8)
st=S_('@stand'); AS=(.0,1.8)
RISE=[(0.,'kneel'),(.55,B(t=(.62,0,.1),h=(-.2,0,0),l=(.7,.1,0),r=(.9,.05,0),el=.4,er=.15,a=(1.5,.05),b=(-.05,.05),ka=1.55,kb=1.6,z=-1.02)),(1.25,B(t=(.45,.08,.1),h=(-.15,-.1,0),l=(.3,.25,0),r=(.95,.05,0),el=.6,er=.15,a=(.65,.1),b=(-.35,.12),ka=.8,kb=.55,z=-.32)),(1.7,B(t=(.30,.10,.1),h=(-.02,-.1,0),l=(.2,.25,0),r=(.72,.08,0),el=.6,er=.2,a=(.45,.1),b=(-.35,.12),ka=.5,kb=.4,z=-.2))]
def risen(t,q,k=1.,**f): pose(SO,alive(track(q,RISE),t,SO,1.6)); put(SO,*AS,yaw=0,sc=SO['sc']); face(SO,t,**f); held(SO,0,t=t)
@sh(st)
def stand1(t,u):   # the sword is a crutch now
    q=t-st; wood_(t,'deep','fire',.5,shafts=.1,wind=.15); risen(t,q,angry=.5,sad=.4,open=.4+.2*sin(t*7)); wings(t,.45+.1*u,-.35,.08); meet(t,'stand',wide=.5); KA.location.y-=1.2*ss(u,.3,.9); crater_smoke(t,.8); embers(t); shoot((5.6,-7.4+.5*u,1.9),(.1,1.4,3.6),30); lights((0,1,4),.8,1,(1,.84,.60),(1,.6,.25),1.8); S1.burst(t,st+.62,(1.7,.6,0),3,12,.12,16)
@sh(S_('a4')-.10)
def a4(t,u): wood_(t,'deep','fire',.6,shafts=.05,wind=.2); risen(t,2.); say(SO,t,'a4',angry=.9,wide=.3); wings(t,.55,-.3,.14+.1*u); embers(t); cu(SO,u,.34,.22,4.6,42,-.35,4.4); lights(head(SO),.8,1,(1,.82,.56),(1,.6,.25),2.0)
@sh(S_('k5')-.10)
def k5(t,u): wood_(t,'deep','fire',.5,shafts=.1,wind=.2); meet(t,B(t=(-.06,0,.1),h=(.02,.08,0),l=(.4,.25,0),r=(.4,.25,0),el=.7,er=.7)); KA.location.y-=1.2; say(KA,t,'k5',wide=.6,sad=.4); embers(t); cu(KA,u,-.24,-.18,4.8,44,-.05,4.5); lights(head(KA),.55,1,(1,.86,.62),(1,.70,.35),1.6)
ig=S_('@ignite'); IG=ig+.85; HT['ignite']=(IG,'gold',6)
ROARS=B(t=(-.22,0,.1),h=(-.42,0,0),l=(.6,.9,0),r=(.75,.8,0),el=1.2,er=.6,a=(.30,.22),b=(-.30,.22),ka=.35,kb=.3,z=-.15)
def alight_(t,k=1.,sp=1.,fl=.25,L=3.4,b=1): wings(t,sp,fl+.10*sin(t*4),1.25*k,3.0); fire_(t,k=k); held(SO,L*k,t=t); b and arcs(t,(SO.location.x,SO.location.y,SO.location.z+1),2.3,7,(1,.82,.40),int(3*k+.5),.07); d2('glow',(SO.location.x,SO.location.y,SO.location.z+5),r=10,k=.40*k,col=(1,.70,.26))
@sh(ig)
def ignite(t,u):   # the light he had left, all of it
    q=t-IG; k=ez(0,.45,q); wood_(t,'fire','gold',.6*k,hot=1.3+k,shafts=0,wind=.3+2*k,lean=(AS,.8*bump(q,0,.12,.4,1.2))); pose(SO,alive(track(t-ig,[(0,RISE[-1][1]),(.70,B(t=(.62,0,0),h=(.35,0,0),l=(.9,-.1,0),r=(.9,.0,0),el=1.5,er=1.1,a=(.7,.12),b=(-.3,.14),ka=1.0,kb=.7,z=-.5)),(.92,ROARS,'x'),(2.3,ROARS)]),t,SO,1.5)); put(SO,*AS,yaw=0,sc=SO['sc']); face(SO,t,angry=1,open=.9*k+.1); alight_(t,k,lerp(.30,1.05,ez(0,.35,q)),lerp(-.4,.35,ez(0,.4,q))) if q>0 else (wings(t,lerp(.5,.22,ss(q,-.7,0)),-.4,.15+.5*ss(q,-.6,0)),held(SO,0,t=t)); hit(t,IG,(0,1.2,5),(1,.80,.36),6,1.); shock(R2,t,IG,(0,1.8,.4),34,.9); shock(R3,t,IG+.06,(0,1.8,4.8),22,.7,(pi/2,0,0)); PU.blast(t,IG,(0,1.8,0),15,1.5); DG.set(t,(0,1.8,0),16*ez(0,.6,q),.6*(1-ss(q,.25,.7))); FE.burst(t,IG,(0,2,5),12,.55); d2('leaves',n=30,col=(1,.72,.30),k=1.2*k); shoot((-3.6+.6*u,-9.8,1.0),(0,1.8,5.8),23,hand=1.5); lights((0,1,5),.7+1.0*k,1,(1,.80,.48),(1,.6,.2),2.0)
@sh(S_('a5')-.08)
def a5(t,u): q=t-S_('a5'); wood_(t,'fire','gold',.6,hot=2,shafts=0,wind=2); pose(SO,alive(B(t=(.18,0,.25),h=(-.10,0,-.2),l=(.4,.8,0),r=(1.55,.15,0),el=1.0,er=.15,a=(.45,.15),b=(-.4,.15),ka=.5,kb=.35,z=-.2),t,SO,2)); put(SO,*AS,yaw=0,sc=SO['sc']); say(SO,t,'a5',angry=1,wide=.4,amp=1.5); alight_(t,b=0); cu(SO,u,.34,.22,5.8,34,-.7,4.6,hand=3); lights(head(SO),1.1,1,(1,.82,.50),(1,.6,.2),2.2); d2('lines',head(SO),k=.45,col=(1,.88,.60)); d2('embers',n=20,col=(1,.70,.25),k=1.)
# ================================================================ 4. the first fight
SLASHD=B(t=(.42,.05,.75),h=(-.18,0,-.6),l=(-.5,.5,0),r=(.55,-.35,.5),el=.5,er=.1,a=(.80,.1),b=(-.65,.1),ka=.75,kb=.15,z=-.42)
SLASHU=B(t=(-.15,-.1,-.75),h=(-.12,0,.6),l=(.7,.7,0),r=(2.6,.55,0),el=.6,er=.45,a=(.45,.1),b=(-.45,.12),ka=.45,kb=.35,z=-.2)
SLASHS=B(t=(.20,.1,.95),h=(-.05,0,-.75),l=(-.3,.7,0),r=(1.45,-.55,.55),el=.6,er=.05,a=(.6,.12),b=(-.6,.12),ka=.6,kb=.2,z=-.35)
WINDS=B(t=(.05,0,-1.0),h=(0,0,.85),l=(1.1,.2,0),r=(1.35,1.25,-.6),el=.8,er=.5,a=(.5,.1),b=(-.45,.1),ka=.5,kb=.5,z=-.32)
SIDESTEP=B(t=(.15,.55,.5),h=(0,-.3,-.35),l=(.8,.65,0),r=(.5,.9,0),el=.8,er=.7,a=(.3,.55),b=(.1,.1),ka=.9,kb=.2,z=-.40)
LEANB=B(t=(-.85,0,.2),h=(.30,0,-.1),l=(-.3,.95,0),r=(-.2,1.0,0),el=.5,er=.4,a=(.95,.12),b=(.25,.15),ka=1.15,kb=1.0,z=-.62)
KS=(-1.2,-6.8)
def fly_(t,r,p,q,ts,te,h=0.,pitch=.55,ease=1.6): e=ei(ts,te,t,ease); x,y=lerp(p[0],q[0],e),lerp(p[1],q[1],e); body(r,x,y,h*sin(pi*e),yaw=yw(p,q),pitch=pitch*sin(pi*min(1,e*1.1))); return e
@sh(f1)
def fight1a(t,u):   # nine paces, gone in one beat of the wings
    q=t-f1; wood_(t,'fire',hot=1.3,shafts=.05,wind=1.2); T0=.62; S0=1.12; a=(-.6,-2.6)
    pose(SO,track(q,[(0,'crouch'),(.50,'crouch'),(.66,B(t=(.4,0,-.4),h=(-.3,0,.3),l=(.6,.6,0),r=(1.9,.7,-.3),el=.6,er=.8,a=(-.3,.1),b=(-.6,.12),ka=.3,kb=.5),'x'),(1.0,SLASHU),(1.16,SLASHD,'i'),(1.6,SLASHD)])); fly_(t,SO,AS,a,f1+.55,f1+1.12,1.6) if q>.55 else put(SO,*AS,yaw=yw(AS,a),sc=SO['sc']); SO.rotation_euler.z=yw(AS,KS); face(SO,t,angry=1,open=.8); alight_(t,1.,1.,.5*cos(min(1,max(0,(q-.35)/.35))*pi)); pose(KA,track(q,[(0,B(t=(-.06,0,.1),l=(.5,.3,0),r=(.5,.3,0),el=.8,er=.8)),(.80,B(t=(-.12,0,.1),h=(-.1,0,0),l=(.9,.3,0),r=(.9,.3,0),el=.9,er=.9,a=(.2,.1),b=(-.2,.1),ka=.4,kb=.4,z=-.2)),(1.06,SIDESTEP,'x'),(1.7,SIDESTEP)])); put(KA,KS[0]-2.7*ez(.90,1.25,q),KS[1]-.6*ez(.9,1.3,q),yaw=yw(KS,AS)); face(KA,t,wide=1,open=.5); swing(0,t,f1+1.06,SO,.16,6.8,(2.2,-.7)); PU.blast(t,f1+.56,(*AS,0),10,1.0); shock(R1,t,f1+.56,(*AS,.4),15,.6); q>.6 and d2('speed',ang=0,k=.6*bump(q,.55,.7,1.0,1.2),col=(1,.90,.70)); d2('sparks',(-.8,-6.0,.4),q=min(.99,max(0,(q-1.16)/.5)),r=4,col=G_,n=26,seed=3); S1.burst(t,f1+1.16,(-1.0,-6.4,0),9,18,.25,50); shoot((-16.0,-7.0,2.4),(-.8,-3.7,4.2),27); lights((-.5,-3,5),.9,-1,(1,.82,.52),(1,.6,.2),1.6)
BL=(1.0,-10.)
@sh(f1+1.46)
def fight1b(t,u):   # what missed him keeps going
    q=t-f1; wood_(t,'fire',hot=1,shafts=.05,wind=1,lean=((1.5,-21),1.2*bump(q,2.08,2.16,2.4,3.0))); e=min(1,max(0,(q-1.46)/.62)); y=lerp(-9,-20,e); pose(SO,SLASHD); put(SO,-.6,-2.6,yaw=0,sc=SO['sc']); alight_(t); face(SO,t,angry=1); pose(KA,SIDESTEP); put(KA,-3.9,-7.4,yaw=pi); face(KA,t,wide=1); q<2.12 and SL[1].set(t,(1.0,y+3.4,4.6),(0,-1,0),(-.45,0,.9),6.6,-1.25,1.25,.52); q<2.12 and MG.set(np.array([1.0,y+4,4.4])+(MG.u[:,:3]-.5)*[3,9,8],.07*np.ones(150)); hit(t,TREE_HIT,(1.5,-19.4,5.0),(1,.80,.36),6.5,1.3); SW_.burst(t,TREE_HIT,(1.5,-20,5),13,16,.32,70); PB.blast(t,TREE_HIT,(1.5,-19.5,3.5),7,.9,1.0,20); PU.blast(t,TREE_HIT+.02,(1.5,-20,0),10,1.2); q>2.08 and SL[2].set(t,(1.5,-21,8.5),(0,0,1),(0,1,0),11*ez(2.08,2.3,q),-1.4,1.4,.8,(1-ss(q,2.25,2.7))); d2('leaves',n=34,col=(.55,.62,.20),k=1.4*(q>2.08)); shoot((-9.0,-28.5,2.4),(1.0,-17,6.6),22,hand=1.6); lights((1.5,-20,6),1.0+1.5*bump(q,2.08,2.1,2.3,2.8),1,(1,.82,.52),(1,.6,.2),1.6)
HT['tree']=(TREE_HIT,'gold',8)
@sh(f1+2.92)
def fight1c(t,u):   # it stood for a thousand years
    q=t-f1; wood_(t,'fire',hot=1,shafts=.05,wind=1); e=min(1,max(0,(q-2.9)/1.25)); go(KA,t,f1+2.85,f1+4.25,(0.5,-15.5),(-1.2,-2.6),runs=True); face(KA,t,wide=1,open=.7); D_=t-TREE_DOWN; [P_.blast(t,TREE_DOWN,(1.5+s*13,-21,0),17,1.8,.5) for P_,s in((PU,-1),(P2,1))]; S1.burst(t,TREE_DOWN,(-9,-20,0),11,18,.3,60); SW_.burst(t,TREE_HIT,(1.5,-20,5),13,16,.32,70); ME.rise(t,(1.5,-21,2),7,14,.06,.4,1); d2('leaves',n=44,col=(.55,.62,.20),k=1.6); shoot((-1.4,3.2,8.6-1.2*u),(.6,-15.5,6.6-1.6*u),20,hand=1.5); lights((KA.location.x,KA.location.y,4),.8,1,(1,.84,.6),(1,.6,.2),1.8); d2('glow',(1.5,-21,10),r=13,k=.95*(1-.6*ss(q,3.6,4.4)),col=G_); D_>0 and d2('warp',(0,-20,2),kind='ring',r=30*ez(0,.7,D_),k=.7*(1-ez(0,.7,D_)))
@sh(f1+4.62)
def fight1d(t,u):   # three cuts, and he has nothing in his hands
    q=t-f1-4.62; wood_(t,'fire',hot=1.2,shafts=.05,wind=1); C3=(.30,.78,1.28); y=-1.0-3.4*ss(q,.1,1.6); pose(SO,track(q,[(0,WINDS),(.20,WINDS),(.34,SLASHS,'i'),(.62,SLASHU),(.82,SLASHD,'i'),(1.10,WINDS),(1.32,SLASHS,'i'),(1.8,SLASHS)])); put(SO,1.6,y+4.8,yaw=0+.12,sc=SO['sc']); face(SO,t,angry=1,open=.8); alight_(t,1.,.85,.1); swing(0,t,f1+4.62+C3[0]-.05,SO,.15,6.6,(1.9,-1.9),1.45); swing(1,t,f1+4.62+C3[1]-.05,SO,.15,6.8,(2.3,-.9)); swing(2,t,f1+4.62+C3[2]-.05,SO,.15,6.8,(1.9,-1.9),1.25,side=-1); pose(KA,track(q,[(0,'guard'),(.20,'guard'),(.32,LEANB,'x'),(.58,'guard'),(.76,SIDESTEP,'x'),(1.05,'guard'),(1.26,'duck','x'),(1.8,'duck')])); put(KA,1.4-2.2*ez(.62,.85,q)+1.6*ss(q,.95,1.2),y-.6,yaw=pi); face(KA,t,wide=.8,angry=.3,open=.5); [d2('sparks',(1.4,y+2,z),q=min(.99,max(0,(q-c)/.4)),r=3.4,col=G_,n=16,seed=9+i) for i,(c,z) in enumerate(zip(C3,(5,3,5.5))) if q>c]; a=lerp(-1.9,-1.15,u); c=V((1.3,y+1.9,0)); shoot(c+V((sin(a)*14.5,-cos(a)*14.5,2.8)),c+V((0,0,4.0)),29,hand=1.4); lights(c+V((0,0,4.4)),.9,1,(1,.82,.52),(1,.6,.2),1.8); d2('embers',n=14,col=(1,.70,.25),k=.8)
@sh(f1+6.32)
def fight1e(t,u):   # back, over his own shoulder
    q=t-f1-6.32; wood_(t,'fire',hot=1.2,shafts=.05,wind=1); pose(SO,track(q,[(0,WINDS),(.18,WINDS),(.34,SLASHD,'i'),(1.2,SLASHD)])); put(SO,1.4,.2-1.2*ez(.1,.34,q),yaw=0,sc=SO['sc']); face(SO,t,angry=1,open=.9); alight_(t); swing(0,t,f1+6.32+.27,SO,.16,7.2,(2.4,-1.2)); e=min(1,max(0,(q-.26)/.62)); y=lerp(-5.6,-13.2,e); z=4.6*sin(pi*e); pose(KA,track(q,[(0,'guard'),(.18,'crouch'),(.32,'up','x'),(.55,B(t=(.4,0,0),h=(.2,0,0),l=(1.4,.2,0),r=(1.4,.2,0),el=1.2,er=1.2,a=(2.0,.1),b=(1.8,.1),ka=2.0,kb=2.0)),(.86,'land','i'),(1.25,'land')])); body(KA,1.2,y-1.5*ez(.88,1.25,q),z,yaw=pi,pitch=-2*pi*ss(q,.28,.86)); face(KA,t,angry=.5,wide=.4); S1.burst(t,f1+6.32+.36,(1.3,-4.6,0),10,18,.3,60); PU.blast(t,f1+6.32+.36,(1.3,-4.6,0),8,1.0); P2.blast(t,f1+6.32+.88,(1.2,-13.4,0),7,.9); hit(t,f1+6.32+.36,(1.3,-4.6,.6),(1,.80,.36),3.4,.7); shoot((-13.6,-8.2,1.9),(1.2,-7.0,4.2),25); lights((1.2,-7,5),.9,-1,(1,.82,.52),(1,.6,.2),1.7); d2('speed',ang=0,k=.45*bump(q,.2,.4,.7,.9),col=(1,.92,.75))
HV=(0.5,2.0,8.0)
def ring_of(t,k,n=9,r=5.2): c=V(HV)+V((0,1.2,5.2)); a=np.array([2*pi*i/n+t*.25 for i in range(n)]); return np.stack([c.x+np.cos(a)*r,0*a+c.y,c.z+np.sin(a)*r],1),np.clip(k*1.6-np.arange(n)/n*.6,0,1)
@sh(f1+7.56)
def fight1f(t,u):   # he takes the sky back, a little of it
    q=t-f1-7.56; wood_(t,'fire','gold',.4*u,hot=1.4,shafts=.0,wind=1.6); z=HV[2]*ss(q,.05,1.0); pose(SO,track(q,[(0,'crouch'),(.10,'crouch'),(.45,'hang'),(1.1,B(t=(-.15,0,0),h=(.15,0,0),l=(1.6,1.0,0),r=(2.5,.5,0),el=.3,er=.4,a=(.2,.08),b=(-.25,.08),ka=.3,kb=.8)),(1.9,B(t=(-.18,0,0),h=(.18,0,0),l=(1.7,1.1,0),r=(2.6,.45,0),el=.3,er=.35,a=(.2,.08),b=(-.25,.08),ka=.3,kb=.8))])); body(SO,HV[0],HV[1],z+.25*sin(t*3),yaw=0); face(SO,t,angry=1); alight_(t,1.,1.05,.35*sin(q*9)*(1-.6*u)); p,k=ring_of(t,ss(q,.7,1.7)); k.max()>0 and LA.set(p,V((0,-1,-.45)),2.0*k,.30*k); [d2('flare',p[i],r=1.6*bump(k[i],.05,.5,.6,1.2)+.35*k[i],col=G_,k=.6*k[i]) for i in range(9)]; FALLS[1].set(t,V(HV)+V((0,2.2,5.2)),6.6,-t*.5,1.2*ss(q,.5,1.4),.75); PU.blast(t,f1+7.62,(HV[0],HV[1],0),10,1.2); FE.drift(t,(0,0,2),9,12,.45,1.6,.8); shoot((-2.6+.5*u,-12.5,1.1),(.4,2,8.2),21); lights((0,2,z+4),1.2,1,(1,.82,.50),(1,.6,.2),1.8); d2('rays',V(HV)+V((0,3,6)),k=.55*u,col=(1,.78,.36))
RN=lambda e:(lerp(8.5,-20.,e),-16.2-1.3*sin(e*5.5))   # the way he runs, between the trunks
def runner(t,t0,t1,**f):
    e=min(1,max(0,(t-t0)/(t1-t0))); x,y=RN(e); x2,y2=RN(min(1,e+.02)); go(KA,t,t0,t1,(8.5,0),(-20,0),runs=True); KA.location=(x,y,fz(x,y)); KA.rotation_euler.z=yw((x,y),(x2,y2)) if e<.98 else -pi/2; face(KA,t,**f); return x,y
def bang(P_,S__,R_,t,t0,p,r=5.,ink=False): P_.blast(t,t0,p,r*1.5,1.1,.9,18,cols=GDUST if P_ is PB else None); S__.burst(t,t0,p,9,18,.24,40); shock(R_,t,t0,(p[0],p[1],p[2]+.3),r*2.0,.55); hit(t,t0,(p[0],p[1],p[2]+1),(1,.78,.32),r*.62,.7); d2('glow',(p[0],p[1],p[2]+1.5),r=r*1.7,k=1.0*bump(t-t0,-.01,.02,.10,.45),col=(1,.76,.34))
def lance_at(L,t,t0,p,src,k=0,fl=.34,n=1): e=(t-t0+fl)/fl; return (V(src).lerp(V(p),max(0,e)),V(p)-V(src),0<=e<1)
def volley(t,items,fl=.34):   # items: (time it lands, where, where from)
    P_=[];D_=[];s=np.linspace(0,1,30); rb=[]
    for t0,p,src in items:
        q,d,on=lance_at(None,t,t0,p,src,fl=fl)
        if on: P_.append(q); D_.append(d); rb.append([q-d*min(.55,.55)*float(x)*max(0.,min(1,(t-t0+fl)/fl*2)) for x in s])
    if P_: LA.set(P_,np.array([tuple(d) for d in D_]),1.7,.32); RW.set([[tuple(z) for z in r] for r in rb],.24*(1-s)[None],t=t)
@sh(f2)
def fight2a(t,u):   # from up there he is very small
    q=t-f2; wood_(t,'fire',hot=1.3,shafts=.04,wind=1.2); x,y=runner(t,f2-.35,f2+3.75,wide=.6); pose(SO,track(q,[(0,B(t=(-.18,0,0),h=(.18,0,0),l=(1.7,1.1,0),r=(2.6,.45,0),el=.3,er=.35,a=(.2,.08),b=(-.25,.08),ka=.3,kb=.8)),(.30,B(t=(.30,0,.6),h=(.10,0,-.4),l=(.2,.9,0),r=(1.35,.05,0),el=.4,er=.05,a=(.3,.08),b=(-.4,.08),ka=.5,kb=.9),'x'),(1.5,'cast')])); body(SO,*HV[:2],HV[2]+.25*sin(t*3),yaw=yw(HV,(x,y))); alight_(t,1.,1.,.2); src=[V(HV)+V((3*cos(i*1.3),0,4.5+2.4*sin(i*1.3))) for i in range(5)]; I_=[(f2+.62+.24*i,(RN((.35+.62+.24*i)/4.1-.06)[0],RN((.35+.62+.24*i)/4.1-.06)[1],0),src[i]) for i in range(4)]; volley(t,I_,.40); [bang(P_,S__,R_,t,I_[i][0],I_[i][1],4.4) for i,(P_,S__,R_) in enumerate(((PB,S1,R2),(PU,S2,R3),(P2,SW_,R1)))]; shoot((HV[0]+2.5,HV[1]+14.5,HV[2]+10.5),(x*.45+.4,y*.45,5.0),24,hand=1.4); lights((x,y,4),.9,1,(1,.82,.52)); d2('embers',n=12,col=(1,.70,.25),k=.7)
@sh(f2+1.55)
def fight2b(t,u):   # he runs, the forest breaks one step behind him
    q=t-f2; wood_(t,'fire',hot=1.3,shafts=.06,wind=1.5); x,y=runner(t,f2-.35,f2+3.75,wide=.5,angry=.4,open=.5); I_=[]
    for i in range(5): t0=f2+1.72+.42*i; e=(t0-f2+.35)/4.1; a,b=RN(e-.055); I_.append((t0,(a+.5,b+(1.9 if i%2 else -2.2),fz(a,b)),(a+9,b+16,17)))
    volley(t,I_,.32); j=[i for i in range(5) if t>=I_[i][0]-.001][-3:]; [bang(*((PB,S1,R2),(PU,S2,R3),(P2,SW_,R1))[i%3],t,I_[i][0],I_[i][1],4.6) for i in j]; shoot((x-3.2,y+12.4,2.6),(x+.6,y,4.0),26,hand=1.8); lights((x,y,4.2),.85,1,(1,.84,.56),(1,.6,.2),2.0); d2('speed',ang=0,k=.5,col=(1,.92,.75)); d2('leaves',n=22,col=(.6,.62,.22),k=1.2); d2('embers',n=14,col=(1,.70,.25),k=.8)
@sh(f2+3.62)
def fight2c(t,u):   # under it. the light goes over his face
    q=t-f2-3.62; wood_(t,'fire',hot=1.3,shafts=.10,wind=.4); x=-9.5-3.0*u; y=-12.5; v=B(t=(-1.05,.0,.15),h=(.55,0,.1),l=(-.4,.9,0),r=(-.7,.6,0),el=.4,er=.3,a=(1.35,.15),b=(.35,.2),ka=.25,kb=1.75,z=-1.05); pose(KA,v); body(KA,x,y,-.35,yaw=-pi/2); face(KA,t,wide=.9,open=.4); p=V((x+5.0-13*u,y+.1,3.9)); LA.set([p],[V((-1,0,-.03))],2.6,.36); s=np.linspace(0,1,34); RG.set([[p+V((1.5+12*a,.30*sin(a*9+i*2+t*6)*a,.30*cos(a*9+i*2+t*6)*a)) for a in s] for i in range(4)],.20*(1-.8*s)[None],t=t); d2('flare',p-V((2.2,0,0)),r=1.9,col=G_,k=.8); d2('warp',p,kind='pinch',r=3.4,k=.6); PU.set([(x+1.6+i*.55,y-.4+.5*sin(i*2),.25+.05*i) for i in range(16)],[.35+.05*i for i in range(16)],[.25+.045*i for i in range(16)]); shoot((x-1.6-.8*u,y+8.8,1.7),(x+.1,y,2.7),32,hand=.6); lights((x,y,3),.7,1,(1,.84,.56),(1,.66,.24),2.4); d2('leaves',n=14,col=(.6,.62,.22),k=.7); d2('grade',mode='time',k=0.)
BG_T=f2+5.62; GP=(-9.,-6.5,0); HT['ground']=(BG_T,'fire',8)
@sh(f2+4.52)
def fight2d(t,u):   # he stops throwing sparks and throws the sun
    q=t-f2; wood_(t,'fire','gold',.5,hot=1.5,shafts=0,wind=1.6); THR=B(t=(.40,0,.8),h=(.05,0,-.6),l=(-.4,.9,0),r=(1.1,-.1,0),el=.4,er=.05,a=(.4,.08),b=(-.5,.08),ka=.6,kb=1.0); pose(SO,track(q,[(4.5,'up'),(5.10,B(t=(-.45,0,-.4),h=(.2,0,.3),l=(1.5,.5,0),r=(3.0,.3,0),el=.3,er=.3,a=(-.2,.08),b=(.3,.08),ka=.9,kb=.6)),(5.30,THR,'i'),(5.7,THR)])); body(SO,*HV[:2],HV[2]+.2*sin(t*3),yaw=yw(HV,GP)); face(SO,t,angry=1,open=1); alight_(t,1.,1.1,.5-.8*ss(q,5.1,5.3)); c=V(HV)+V((-.4,-.5,12.0)); k=ss(q,4.5,5.1); L2.set([c.lerp(V(GP),max(0,(q-5.28)/.34)**1.3)],[V(GP)-c if q>5.0 else V((-.55,-.5,-.67))],5.2*k,.85*k); q<5.3 and (OG.set(t,c,2.4*k*(1+.05*sin(t*40))),d2('flare',c,r=7*k,col=G_,k=k),d2('glow',c,r=12,k=.7*k,col=G_)); [FALLS[i].set(t,c+V((0,2+i,0)),(5+4*i)*k,t*(1-2*i),1.2,.8) for i in(0,1)]; shoot((-6.6,-11.5,1.0),(-.2,1,11.0),21,hand=1.6); lights((0,2,12),1.4,1,(1,.82,.50),(1,.6,.2),1.8); arcs(t,c-V((0,0,2)),3.2,4,(1,.86,.5),4,.09)
@sh(BG_T-.10)
def fight2e(t,u):   # the ground lets go of him
    q=t-BG_T; wood_(t,'flash','fire',ss(q,.1,.7),hot=1.5,shafts=0,wind=3,lean=(GP,1.3*bump(q,0,.1,.3,1.0))); q<.02 and L2.set([V(GP).lerp(V(HV)+V((0,0,12)),-q/.34)],[V((-.4,-.4,-1))],5.2,.85); pose(KA,track(q,[(-.1,'crouch'),(.02,'hurt','x'),(.3,'limp'),(1.2,'fly')])); body(KA,-11.6-3.4*ez(0,1.,q,2),-9.5+6.4*ez(0,1.,q,2)*.6,5.6*sin(pi*min(1,max(0,q)/1.35)),yaw=yw((-14,-5),GP),pitch=-2.6*max(0,q)); face(KA,t,wide=1,open=.9,sad=.5); hit(t,BG_T,(-9,-6.5,1.5),(1,.78,.32),8,1.4); BG.set(t,(-9,-6.5,-1),(2.4,2.4,60),.9*(1-ss(q,.25,.7))*(q>0)); DG.set(t,GP,13*ez(0,.6,q),.85*(1-ss(q,.3,.7))); PB.blast(t,BG_T,GP,11,1.1,1.1); PU.blast(t,BG_T+.03,GP,17,1.5,.5); S1.burst(t,BG_T,GP,17,20,.42,90); shock(R2,t,BG_T,(*GP[:2],.4),40,.9); shock(R3,t,BG_T+.06,(*GP[:2],1.4),28,.7); d2('warp',(-9,-6.5,2),kind='ring',r=34*ez(0,.7,q),k=1.1*(1-ez(0,.7,q))); d2('glow',(-9,-6.5,3),r=20,k=1.4*(1-ss(q,.1,.7))*(q>0),col=(1,.76,.34)); d2('leaves',n=36,col=(1,.72,.30),k=1.5); shoot((-19.5,-19.0,3.6),(-11.6,-6.8,4.8),25,hand=1.6); lights((-11,-7,4),1.4,1,(1,.80,.48),(1,.6,.2),1.8)
KF=(-14.,-2.); AF=(-4.6,-2.); LANDK=BG_T+1.32
@sh(BG_T+1.06)
def fight2f(t,u):   # moss, roots, his own shoulder
    q=t-LANDK; wood_(t,'fire',hot=1.3,shafts=.06,wind=1); x=-13.0-3.2*ez(0,.9,q,2.4); w=B(t=(.15,.2,.2),h=(.25,.1,.3),l=(1.6,.5,0),r=(1.9,.3,0),el=.6,er=.4,a=(.3,.15),b=(-.1,.2),ka=.7,kb=.3); pose(KA,w); q<0 and body(KA,-11.6+(-1.4)*(1+q/.26),-2.,3.0*(-q/.26)-1.2,yaw=pi/2,pitch=1.2); q>=0 and body(KA,x+1.2,-2.,-2.6+.72+.5*abs(sin(q*9))*math.exp(-q*5),yaw=pi/2,pitch=1.42,roll=1.5*math.exp(-q*4)*sin(q*7)); face(KA,t,blink=.8,sad=.7,open=.5); PU.blast(t,LANDK,(-12.4,-.4,0),6,1.0,n=16); S1.burst(t,LANDK,(-13.2,-2,0),7,16,.18,50); hit(t,LANDK,(-13,-2,.6),(1,.88,.62),2.6,.45); q>0 and P2.set([(-12.4-2.4*(i/16)*min(1,q*2),-.4+.7*sin(i*2.1),.3+.3*q) for i in range(16)],[.4+.04*i for i in range(16)],[min(.98,.35+.6*q)]*16); shoot((-16.4,-10.4,2.3),(-14.0,-2,1.6),28); lights((-14,-2,2.6),.75,1,(1,.84,.6),(1,.6,.2),1.8); d2('leaves',n=16,col=(.6,.62,.22),k=.8)
def down(t,up=0.,**f): prone(KA,t,KF[0]+.0,KF[1],pi/2,up,.6,1.); face(KA,t,**f)
def landsun(t,q): pass
@sh(BG_T+2.25)
def fight2g(t,u):   # and the light comes down in front of him
    t0=BG_T+2.55; q=t-t0; wood_(t,'fire',hot=1.3,shafts=.05,wind=1); down(t,.35*ss(u,.3,1),blink=.4*(1-u),sad=.4,wide=.4*u); z=9*(1-ez(-.4,0.05,q,2)); pose(SO,track(q,[(-.4,'hang'),(0.02,'land','i'),(.35,'land'),(.8,'stand')])); body(SO,*AF,z,yaw=-pi/2); face(SO,t,angry=1); alight_(t,1.,1.,.4-.3*u); PU.blast(t,t0,(*AF,0),11,1.2); shock(R2,t,t0,(*AF,.3),20,.7); S1.burst(t,t0,(*AF,0),7,16,.2,40); shoot((-20.5,-4.6,1.0),(-8,-2,4.6),27); lights((-4.6,-2,5),1.1,-1,(1,.82,.52),(1,.6,.2),1.8); FE.drift(t,(-7,-2,0),8,10,.45,1.4,.8)
ANG=B(t=(.14,0,.25),h=(.04,0,-.2),l=(.25,.35,0),r=(.35,.30,0),el=.6,er=.3,a=(.35,.1),b=(-.35,.12),ka=.3,kb=.25,z=-.12)
def foe(t,v=ANG,x=AF[0],sp=.95,fl=.15,k=1.,L=3.4,y=AF[1],yaw=-pi/2): pose(SO,alive(v,t,SO,1.5)); put(SO,x,y,yaw=yaw,sc=SO['sc']); alight_(t,k,sp,fl,L)
@sh(S_('a6')-.10)
def a6(t,u): wood_(t,'fire',hot=1.2,shafts=.05,wind=1); go(SO,t,S_('a6')-.3,E_('a6')+.8,(-3.4,-2),(-6.2,-2)); say(SO,t,'a6',angry=1,sad=.2); alight_(t,.85,.85,.05,b=0); cu(SO,u,.32,.22,4.9,40,-.5,4.45); lights(head(SO),.95,1,(1,.82,.54),(1,.6,.2),2.2); d2('embers',n=14,col=(1,.70,.25),k=.8)
gu=S_('@getup'); GETUP=[(0,'kneel'),(.6,B(t=(.50,.05,.1),h=(-.35,0,0),l=(.8,.1,0),r=(.7,.15,0),el=.4,er=.5,a=(1.3,.06),b=(-.2,.08),ka=1.4,kb=1.2,z=-.80)),(1.15,B(t=(.28,.12,.1),h=(-.10,-.05,0),l=(.25,.25,0),r=(.35,.20,0),el=.5,er=.8,a=(.45,.1),b=(-.35,.12),ka=.5,kb=.4,z=-.20))]
def kup(t,q,**f): pose(KA,alive(track(q,GETUP),t,KA,2)); put(KA,*KF,yaw=pi/2); face(KA,t,**f)
@sh(gu)
def getup(t,u): wood_(t,'fire',hot=1.2,shafts=.07,wind=1); kup(t,t-gu,angry=.5,sad=.5,open=.5+.2*sin(t*8)); foe(t,x=-5.6); shoot((-18.4,-9.4+.5*u,1.3),(-12.6,-2,3.3),29); lights((-14,-2,3.5),.75,1,(1,.84,.6),(1,.6,.2),2.0)
@sh(S_('k6')-.08)
def k6(t,u): q=t-S_('k6'); wood_(t,'fire',hot=1.2,shafts=.07,wind=1); w=B(t=(.10,0,-.1),h=(-.12,0,0),l=(.55,.55,0),r=(.75,.45,0),el=.9,er=.7,a=(.4,.1),b=(-.35,.12),ka=.4,kb=.3,z=-.15); pose(KA,alive(track(q,[(-.08,GETUP[-1][1]),(.35,w,'o')]),t,KA,2.5)); put(KA,*KF,yaw=pi/2); say(KA,t,'k6',angry=.8,sad=.6,amp=1.35); cu(KA,u,-.26,-.12,4.8,38,-.35,4.45,hand=2.5); lights(head(KA),.75,1,(1,.84,.6),(1,.6,.2),2.2); d2('lines',head(KA),k=.22,col=(1,.92,.75)); setm(MK,k=.12+.05*u,al=.8)
RAISE=B(t=(-.18,0,-.2),h=(.02,0,.15),l=(.7,.7,0),r=(2.75,.25,0),el=.6,er=.25,a=(.35,.12),b=(-.35,.12),ka=.3,kb=.25,z=-.1)
@sh(S_('a7')-.10)
def a7(t,u): q=t-S_('a7'); k=ss(q,.2,1.2); wood_(t,'fire','gold',.5*k,hot=1.2+k,shafts=0,wind=1+2*k); foe(t,track(q,[(-.1,ANG),(.75,RAISE)]),-4.0,1.05,.1+.4*k,1.,3.4+2.6*k); say(SO,t,'a7',angry=1,wide=.3,amp=1.4); shoot((-13.4,-4.6,2.3),(-4.0,-1.7,5.7+.8*k),25,hand=1.8); lights(head(SO),1.2,1,(1,.82,.50),(1,.6,.2),2.0); p=fist(SO)+V((0,0,4+2*k)); d2('glow',p,r=8,k=.7*k,col=G_); d2('flare',p,r=5*k,k=.6*k,col=G_); shock(R2,t,S_('a7')+.75,(-4,-2,.3),22,.8); s=np.linspace(0,1,34); RG.set([[(p.x+cos(i*1.26+x*6+t*4)*(4.5*(1-x)+.3),p.y+sin(i*1.26+x*6+t*4)*(4.5*(1-x)+.3),x*(p.z+2)) for x in s] for i in range(5)],.075*k*(np.sin(pi*s)**.5)[None],t=t)
ch=S_('@charge')
@sh(ch)
def charge1(t,u):   # everything he has, in a straight line
    q=t-ch; wood_(t,'fire','gold',.4,hot=1.6,shafts=0,wind=2.5); e=ei(.18,1.25,q,1.7); x=lerp(6.5,-6.5,e); pose(SO,track(q,[(0,'crouch'),(.18,'crouch'),(.36,B(t=(.35,0,-.6),h=(-.25,0,.5),l=(.9,.5,0),r=(1.6,1.3,-.7),el=.6,er=.5,a=(-.2,.1),b=(-.5,.12),ka=.4,kb=.7),'x'),(1.2,B(t=(.35,0,-.7),h=(-.25,0,.55),l=(.9,.5,0),r=(1.9,1.1,-.6),el=.6,er=.6,a=(-.2,.1),b=(-.5,.12),ka=.4,kb=.7))])); body(SO,x,-2,1.0*ss(q,.2,.5),yaw=-pi/2,pitch=.5*ss(q,.2,.45)); face(SO,t,angry=1,open=1); alight_(t,1.,.8,.45*cos(q*12),5.5); PU.blast(t,ch+.2,(6.5,-2,0),12,1.2); shock(R2,t,ch+.2,(6.5,-2,2.5),12,.5,(0,pi/2,0)); s=np.linspace(0,1,34); q>.25 and RG.set([[(x+1+14*a*min(1,q),-2+1.6*sin(i*1.05+a*4)*(1+a),3.6+2.4*cos(i*1.05+a*4)*(1+.3*a)) for a in s] for i in range(6)],.42*(1-.8*s)[None],t=t); PB.set([(x+3+i*.9,-2+1.2*sin(i*2.4),.5+.12*i) for i in range(18)],[.5+.09*i for i in range(18)],[.35+.035*i for i in range(18)]); shoot((x-8.0,-12.5,2.6),(x-.6,-2,4.5),26,hand=2); lights((x,-2,5),1.2,1,(1,.82,.50),(1,.6,.2),2.0); d2('speed',ang=0,k=.8,col=(1,.92,.75)); d2('embers',n=18,col=(1,.70,.25),k=1.)
FRZ=ch+2.05
def charging(t,x,pp=0.,L=5.5,fl=.35): pose(SO,B(t=(-.05,0,-.75),h=(-.02,0,.6),l=(1.0,.6,0),r=(2.65,.65,-.3),el=.6,er=.55,a=(.55,.12),b=(-.55,.12),ka=.7,kb=.8)); body(SO,x,-2,.9,yaw=-pi/2,pitch=.22+pp); face(SO,t,angry=1,open=1); alight_(t,1.,1.,fl,L)
@sh(ch+1.12)
def charge2(t,u):   # through his own eyes
    q=t-ch-1.12; wood_(t,'fire','gold',.5,hot=1.6,shafts=0,wind=2.5); x=lerp(9,-8.6,ei(0,1.0,q,1.4)); charging(t,x,fl=.4*cos(q*13)); w=B(t=(0,0,0),l=(1.55,-.25,-.1),r=(1.75,-.25,.1),el=.7,er=.9); pose(KA,w); put(KA,KF[0],KF[1],yaw=pi/2); shoot((-12.7,-2,4.75),(-4,-2,4.9),20,hand=2.5); d2('lines',(x,-2,5),k=.35+.5*u,col=(1,.90,.66)); lights((x,-2,6),1.4,1,(1,.84,.54),(1,.6,.2),1.8); PB.set([(x+3+i*.9,-2+2.2*sin(i*2.4),.5+.15*i) for i in range(18)],[.6+.09*i for i in range(18)],[.35+.035*i for i in range(18)]); d2('blur',(x,-2,5),k=.5*u)
# ================================================================ 5. the first awakening
sl=S_('@slow'); XF=-8.7
def still(t,k=1.,**f):   # one heartbeat, stretched until it breaks
    tt=FRZ+(t-sl)*.035; charging(tt,XF-.10*(t-sl)*.3,fl=.30); FE.set(np.stack([-9+(FE.u[:,0]-.5)*17,-2+(FE.u[:,1]-.5)*13,.5+FE.u[:,2]*9],1),.5*(.4+FE.u[:,3]),FE.u[:,4:7]*6+.05*(t-sl)); S1.hang((t-sl)*.12+5,(-10,-2,0),9,7,.18,1,50,2.0)
def aer(t,v='stand',am=1.,**f): pose(KA,alive(v,t,KA,am)); put(KA,*KF,yaw=pi/2); face(KA,t,**f)
BRACE=B(t=(-.12,0,.1),h=(.05,0,0),l=(1.35,-.15,-.1),r=(1.55,-.15,.1),el=1.1,er=1.2,a=(.35,.1),b=(-.35,.12),ka=.45,kb=.4,z=-.18)
@sh(sl)
def slow1(t,u):   # the leaves have stopped
    q=t-sl; k=ez(0,.5,q); wood_(sl+q*.05,'fire','slow',k,hot=.5,shafts=.08,wind=0); still(t); aer(t,BRACE,.3,wide=.8,blink=.0); a=lerp(-.55,.35,u); c=V((-11.2,-2,0)); shoot(c+V((sin(a)*15.5,-cos(a)*15.5,2.6+1.0*u)),c+V((0,0,4.4)),27,hand=.3); lights((-12,-2,5),.8,1,(.80,.90,1),(1,.72,.34),1.6); d2('grade',mode='time',k=.75*k); d2('warp',(-11,-2,4),kind='ring',r=30*ez(0,.8,q),k=.9*(1-ez(0,.8,q))); d2('vignette',k=.5*k)
@sh(S_('u1')-.35)
def u1(t,u):   # nobody else can hear it
    q=t-S_('u1'); wood_(sl+2+q*.05,'slow',hot=.4,shafts=.05,wind=0); still(t); w=BRACE.copy(); w[6]=lerp(1.35,.5,ss(q,.1,1.4)); w[9]=lerp(1.55,.6,ss(q,.0,1.3)); aer(t,w,.3,wide=.7,sad=.3,blink=bump(q,1.3,1.4,1.5,1.62)); cu(KA,u,-.16,.10,3.5,44,-.02,4.62,hand=.3); lights(head(KA),.55,1,(.80,.90,1),(1,.74,.36),1.6); d2('grade',mode='time',k=.75); d2('vignette',k=.6); [d2('ripple',head(KA),r=9*((q*.55+i/3)%1),k=.5*(1-(q*.55+i/3)%1)*(q>-.1)) for i in range(3)]; MG.rise(t,(-14,-2,1),3,6,.022,.10,ss(q,0,1.2))
vs_=S_('@vision')
def first(t,z=0,v=None,sc=1.6,fold=1.,g=.3):   # who he was, seen only from behind and against the sun
    pose(KA,alive(v if v is not None else 'open',t,KA)); body(KA,0,0,z,yaw=pi,sc=sc); [w.set(KA,t,fold,.18*sin(t*2)*(1 if i==0 else .7),0,g,2.2) for i,w in enumerate(WDK)]
@sh(vs_)
def vision1(t,u):   # above the clouds, before there was a throne
    q=t-vs_; clouds_(t,'past',fall=1); [setattr(o,'location',(0,0,-400)) for o in MV['tuft']]; first(t,0,g=.06); P_=[(cos(pi*(.5+(i-3)*.15))*25,46,17+sin(pi*(.5+(i-3)*.15))*25) for i in range(7)]; [(SEV[k].set(t,p,5.2,t*.2*(1 if i%2 else -1),1.2*ss(q,.10*abs(i-3),.10*abs(i-3)+.4),1.),d2('flare',p,r=5,k=.7,col=ARCH[k])) for i,(k,p) in enumerate(zip(ORDER,P_))]; d2('glow',(0,60,9),r=36,k=.9,col=(1,.74,.32)); d2('rays',(0,60,10),k=1.,col=(1,.76,.38)); FK.drift(t,(0,4,-6),16,26,.8,1.6); shoot((1.6-1.2*u,-24+1.5*u,1.2),(0,0,6.6),25); d2('grade',mode='dream',k=1.); d2('flash',k=.8*(1-ez(0,.35,q)),col=(1,.90,.66)); d2('vignette',k=.6); rim((0,16,12),(0,0,5),5200,(1,.74,.36))
@sh(vs_+1.75)
def vision2(t,u):   # seven spears of light, and a long way down
    q=t-vs_-1.75; clouds_(t,'past',fall=1); [setattr(o,'location',(cos(i*2.4)*(16+8*(i%3)),32+sin(i*2.4)*13,((i*.137+t*.9)%1)*110-60)) or setattr(o,'scale',(6+(i%4)*2,)*3) for i,o in enumerate(MV['tuft'])]; first(t,2-6*u,'limp',1.6,.55+.25*sin(t*3),.9); body(KA,0,0,2-5*u,yaw=pi+.7+.8*u,pitch=-1.0,sc=1.6); [w.set(KA,t,.75,.55,0,1.0,2.6) for w in WDK]; c=V((0,0,5-5*u)); P_=[c+V((cos(i*.9-1.1)*(26*(1-ez(0,.35,q))+2.4),sin(i*.9)*3,(sin(i*.9+.3)*.5+1.0)*(30*(1-ez(0,.35,q))+3))) for i in range(7)]; LA.set(P_,np.array([tuple(c-p) for p in P_]),4.2,.34); [d2('flare',p,r=3,k=.7,col=ARCH[i]) for i,p in enumerate(P_)]; hit(t,vs_+1.75+.36,c,(1,.80,.40),9,1.); FK.burst(t,vs_+1.75+.36,c,20,1.0); shoot((-9,-23,-6),(0,0,3-3*u),25,hand=2); d2('speed',ang=90,k=.6,col=(1,.86,.60)); d2('grade',mode='dream',k=1.); d2('vignette',k=.6); lights(c+V((0,0,2)),2.4,1,(1,.78,.46),(1,.6,.25),2.0); d2('flash',k=ei(1.3,1.65,q),col=(1,.92,.70))
HT['spears']=(vs_+1.75+.36,'black',6)
sp=S_('@spread')
@sh(sp)
def spread1(t,u):   # from the wrist to the heart
    q=t-sp; wood_(sl+4,'slow','gold',.5*u,hot=.6,shafts=.05,wind=0); still(t); SO.location.x+=5; w=B(t=(-.02,0,.0),h=(.25,0,-.35),l=(.25,.25,0),r=(1.28,.28,.0),el=.3,er=.35,a=(.1,.08),b=(-.1,.1)); aer(t,w,.3,wide=.8); k=.05+1.05*(q/1.35)**1.15; setm(MK,k=k,al=1.,e=4.4); lam=lambda z,b:at(KA,b,(-1.51,-.62,z)); p=lam(2.36,'armL.R').lerp(at(KA,'torso',(-.4,-.9,3.5)),ss(q,.15,1.25)); y=KA.rotation_euler.z; f=V((sin(y),-cos(y),0)); s=V((cos(y),sin(y),0)); shoot(p+f*(1.2+.8*u)-s*3.7+V((0,0,1.1)),p,36,hand=.8); d2('glow',p,r=2.0,k=.6,col=(1,.74,.30)); lights(p,.45,1,(.85,.92,1),(1,.66,.26),2.4); bolts(t,lam(2.4,'armL.R'),lam(3.6,'armU.R'),(1,.84,.42),2,.03,3,.35); MG.rise(t,p-V((0,0,1.4)),1.6,3.4,.018,.6,1); d2('grade',mode='time',k=.5*(1-u))
@sh(sp+1.38)
def spread2(t,u):   # what opens is not a boy's eyes
    q=t-sp-1.38; wood_(sl+4.2,'slow','gold',.5+.5*u,hot=.6+u,shafts=.0,wind=0); still(t); k=ss(q,.42,.60); aer(t,B(t=(-.02,0,0),h=(.12-.16*k,0,0),l=(.2,.2,0),r=(.3,.2,0),el=.3,er=.4),.4,blink=bump(q,.05,.18,.36,.46),angry=.35*k); lit((1,.72,.18),8*k); setm(MK,k=1.1,al=1,e=3.4+2*k); k>.02 and [setattr(KA.children[0].data.shape_keys.key_blocks['lit'],'value',1)]; cu(KA,u,.16,.04,3.0,46,.0,4.68,hand=.4); lights(head(KA),.5,1,mix((.85,.92,1),(1,.84,.50),k),(1,.66,.24),1.8+k); k>.1 and eyes(KA,(1,.74,.26),.85*k+.7*bump(q,.45,.55,.7,1.1)); d2('warp',head(KA),kind='heat',r=4,k=.5*k); d2('leaves',n=14,col=(1,.80,.40),k=1.3*k); d2('ripple',head(KA),r=14*ez(.45,1.1,q),k=.7*(1-ez(.45,1.1,q))*(q>.45))
au=S_('@aura'); AU=au+.52; HT['aura']=(AU,'gold',9)
def rising(t,k,c=None): c=c or KA.location; S2.hang(t,(c[0],c[1],0),12,13,.26,k,70,2.6); FK.o.hide_render=True; FE.set(np.stack([c[0]+np.cos(FE.u[:,0]*6.28+t*.5)*(2.5+6*FE.u[:,1]),c[1]+np.sin(FE.u[:,0]*6.28+t*.5)*(2.5+6*FE.u[:,1]),.5+((FE.u[:,2]+t*.12)%1)*12*k],1),.45*k*(.4+FE.u[:,3]),FE.u[:,4:7]*6+t*.6)
def mandala(t,k=1.,c=None,r=9.): c=c or KA.location; MARKS[0].set(t,(c[0],c[1],.10),r,t*.35,1.2*k,.95,flat=True); FALLS[0].set(t,(c[0],c[1],.07),r*1.55,-t*.22,1.2*k,.5,flat=True)
@sh(au)
def aura1(t,u):   # everything that was waiting
    q=t-AU; k=ez(0,.4,q); wood_(t,'gold',hot=1+k,shafts=.0,wind=.2+3*k,lean=(KF,1.6*bump(q,0,.12,.45,1.6)),rel=ss(q,.3,1.)); aer(t,track(t-au,[(0,'crouch'),(.44,B(t=(.72,0,0),h=(.30,0,0),l=(.6,.0,0),r=(.6,.0,0),el=1.5,er=1.5,a=(1.25,.12),b=(.35,.12),ka=1.75,kb=1.45,z=-.80)),(.62,ROARS,'x'),(1.7,ROARS)]),1.,lit=1,angry=.6,open=.8*bump(q,0,.1,.7,1.1)); q>0 and aeron_gold(t,k); setm(MK,k=1.1,e=4); lit(); foe_x=-8.7+6.5*ez(0,.7,q,2.4); pose(SO,track(q,[(0,'blockup'),(.12,'hurt','x'),(1.2,'back')])); body(SO,foe_x,-2,1.4*sin(pi*min(1,max(0,q)/.7)),yaw=-pi/2); face(SO,t,wide=1,open=.8); wings(t,.8,.2,.5); held(SO,2.0*(1-k)+.2,t=t); q>0 and rising(t,ez(.05,1.2,q)); q>0 and mandala(t,ez(0,.8,q)); hit(t,AU,(-13.4,-2,4),(1,.80,.34),8,1.4); [shock(R,t,AU+d,(*KF,z),r,l) for R,d,z,r,l in((R2,0,.4,48,1.0),(R3,.08,2.,34,.8),(R1,.16,.3,60,1.2))]; DG.set(t,(*KF,0),22*ez(0,.8,q),.8*(1-ss(q,.35,.9))); BG.set(t,(*KF,-1),(1.9*k,1.9*k,80),.75*k*(1-ss(q,.6,1.2))*(q>0)); PB.blast(t,AU,(*KF,0),14,1.4,.6); d2('warp',(*KF,3),kind='ring',r=44*ez(0,.8,q),k=1.2*(1-ez(0,.8,q))); d2('leaves',n=40,col=(1,.76,.34),k=1.6*k); shoot((-9.0+.8*u,-17.5,2.2),(-11.4,-2,5.4),23,hand=1.6); lights(head(KA),.6+k,1,(1,.84,.50),(1,.62,.20),2.2)
@sh(au+1.75)
def aura2(t,u):   # the whole forest is lit by one man
    q=t-au-1.75; wood_(t,'gold',hot=2,shafts=.0,wind=1.4,rel=1.); aer(t,B(t=(-.10,0,.05*sin(q)),h=(-.14,0,0),l=(.40,.55,0),r=(.40,.55,0),el=.45,er=.45,a=(.12,.12),b=(-.12,.12),ka=.12,kb=.12),1.4,lit=1,sad=.15); KA.location.z=.9*ss(u,.0,.6)+.12*sin(t*2); aeron_gold(t,1.,3); rising(t,1.); mandala(t,1.); MARKS[1].set(t,KA.location+V((-3.2,0,5.0)),6.6,-t*.22,1.2*ss(u,.05,.4),.70,face=-pi/2 if 0 else pi/2); s=np.linspace(0,1,34); RG.set([[(KF[0]+cos(i*1.57+x*4+t*2.6)*(3.4+4.4*x),KF[1]+sin(i*1.57+x*4+t*2.6)*(3.4+4.4*x),.2+13*x) for x in s] for i in range(4)],.085*(np.sin(pi*s)**.5)[None],t=t); pose(SO,alive('back',t,SO)); put(SO,-1.6,-2,yaw=-pi/2,sc=SO['sc']); wings(t,.6,-.1,.25); held(SO,.4,t=t); face(SO,t,wide=1); a=lerp(-1.05,.55,u*u*(3-2*u)*.5+u*.5)+pi/2-1.0; c=V((*KF,0)); shoot(c+V((sin(a)*14.0,-cos(a)*14.0,2.6+1.2*u)),c+V((0,0,5.0)),25,hand=.8); lights(head(KA),1.,1,(1,.86,.54),(1,.62,.20),2.2); d2('leaves',n=30,col=(1,.80,.40),k=1.2); d2('rays',(*KF,5),k=.45,col=(1,.78,.36))
@sh(S_('k7')-.25)
def k7(t,u): q=t-S_('k7'); wood_(t,'gold',hot=1.8,shafts=0,wind=1.2,rel=1.); w=B(t=(.10,0,0),h=(.34-.30*ss(q,1.2,2.0),0,-.15*sin(q*1.5)),l=(1.05,.12,0),r=(1.10,.12,0),el=.95,er=.95,a=(.1,.1),b=(-.1,.1)); w[6]+=.03*sin(t*31); w[9]+=.03*sin(t*27); aer(t,w,1.4,lit=1); say(KA,t,'k7',sad=.7,wide=.3); face(KA,t,lit=1,sad=.7,open=min(1,.85*talk(t,'k7'))); aeron_gold(t,.7,0,.35); rising(t,1.); cu(KA,u,-.24,.08,4.9,42,-.15,4.35); lights(head(KA),.75,1,(1,.86,.56),(1,.62,.20),2.0); d2('leaves',n=16,col=(1,.80,.40),k=.9)
@sh(S_('a8')-.12)
def a8(t,u): wood_(t,'gold',hot=1.8,shafts=0,wind=1.2,rel=1.); aer(t,'open',1.,lit=1); aeron_gold(t,.9,0); go(SO,t,S_('a8')-.4,E_('a8')+.5,(-3.6,-2),(-.4,-2)); SO.rotation_euler.z=-pi/2; P(SO,'torso',-.12,.03*sin(t*21)); P(SO,'armU.R',1.1,.25); P(SO,'armU.L',1.3,.1); P(SO,'armL.L',1.0); wings(t,.45,-.25,.15); held(SO,.25,t=t); say(SO,t,'a8',wide=1,sad=.9); cu(SO,u,.10,.0,4.8,40,-.10,4.5); lights(head(SO),.95,1,(1,.84,.52),(1,.62,.22),1.4); d2('embers',n=14,col=(1,.76,.34),k=.8)
sp_=S_('@step'); SX=-2.2; T1=sp_+.62; T2=sp_+2.86
@sh(sp_)
def step1(t,u):   # he was there
    q=t-sp_; wood_(t,'gold',hot=1.8,shafts=0,wind=1.,rel=1.); on=t<T1; on and (aer(t,track(q,[(0,'open'),(.45,B(t=(.25,0,-.2),h=(-.1,0,.1),l=(.3,.4,0),r=(.3,.4,0),el=.7,er=.7,a=(.4,.1),b=(-.35,.1),ka=.5,kb=.4,z=-.22))]),.8,lit=1,angry=.6),aeron_gold(t,1.,2)); blink_(t,T1,(*KF,0),(1,.80,.36)); foe(t,track(q,[(0,'back'),(.5,RAISE),(.70,SLASHD,'i')]),SX-2.2*ss(q,.45,.7),.9,.1,.6,2.6); face(SO,t,angry=.6,wide=.8,open=.7); swing(0,t,sp_+.64,SO,.15,6.2,(2.2,-.8)); f=lambda g:(pose(g,B(t=(.25,0,-.2),h=(-.1,0,.1),l=(.3,.4,0),r=(.3,.4,0),el=.7,er=.7,a=(.4,.1),b=(-.35,.1),ka=.5,kb=.4,z=-.22)),put(g,*KF,yaw=pi/2,sc=1.)); not on and ghost(0,f,.9*(1-ss(q,.62,1.1))); PB.blast(t,T1,(*KF,0),6,.8,.6,14); S2.hang(t,(*KF,0),12,13,.26,1-.7*ss(q,.6,1.1),70,2.6); shoot((-21.0,-8.2,2.0),(-9.5,-2,4.5),25); lights((-9,-2,5),.9,1,(1,.84,.52),(1,.62,.20),1.8); d2('warp',(*KF,3),kind='pinch',r=8,k=bump(q,.45,.62,.66,.95))
PTS=[(-14,-2),(-8.5,-8.6),(1.6,-9.4),(6.2,-3.4),(2.4,4.6),(-6.4,5.2),(-9.6,-1.8),(-3.0,-8.4),(4.6,-1.8)]
def path_(s): s=min(max(s,0),len(PTS)-1.001); i=int(s); a,b=V((*PTS[i],0)),V((*PTS[i+1],0)); return a.lerp(b,s-i)
@sh(sp_+1.10)
def step2(t,u):   # a line of gold, drawn round and round a man who cannot follow it
    q=t-sp_-1.10; wood_(t,'gold',hot=1.8,shafts=0,wind=2.,rel=1.); s=8*ss(u,0,1); i=int(s); pose(SO,alive(B(t=(.12,0,.5*sin(q*7)),h=(-.05,0,.9*sin(q*6)),l=(.8,.6,0),r=(1.4,.5,0),el=.7,er=.4,a=(.4,.15),b=(-.4,.15),ka=.5,kb=.5,z=-.25),t,SO)); put(SO,SX-1.0,-2,yaw=-pi/2-2.6*s/8*1.0,sc=SO['sc']); face(SO,t,wide=1,open=.6); wings(t,.8,.15*sin(t*9),.45); held(SO,2.2,t=t); S__=np.linspace(max(0,s-3.4),s,34); RG.set([[tuple(path_(x)+V((0,0,2.6+.9*j+.5*sin(x*5+j)))) for x in S__] for j in range(4)],.34*np.linspace(.1,1,34)[None],t=t)
    for j in range(5):
        k=i-j
        if 0<=k<8: p,p2=PTS[k],PTS[k+1]; f=lambda g,p=p,k=k:(pose(g,('land','guard','sweep','back','crouch','guard','land','guard')[k]),put(g,*p,yaw=yw(p,(SX-1,-2)),sc=1.)); ghost(j,f,.95*max(0,1-(s-k)/4.2))
    for k in range(8): tk=sp_+1.10+1.62*math.acos(1-2*min(1,max(0,k/8)))/pi; blink_(t,tk,(*PTS[k],0),(1,.80,.36),3.6)
    a=lerp(.7,-.7,u); c=V((SX-1.5,-2,0)); shoot(c+V((sin(a)*17.5,-cos(a)*17.5,6.4)),c+V((0,0,3.2)),24,hand=1.6); lights((SX-1,-2,5),1.,1,(1,.84,.52),(1,.62,.20),1.8); d2('lines',(SX-1,-2,4),k=.30,col=(1,.90,.62)); d2('leaves',n=26,col=(1,.80,.40),k=1.3)
KB=(4.4,-2.)
@sh(sp_+2.72)
def step3(t,u):   # behind you
    q=t-T2; wood_(t,'gold','slow',.25*u,hot=1.6,shafts=0,wind=.4,rel=1.); pose(SO,alive(track(q,[(0,B(t=(.10,0,0),h=(-.05,0,0),l=(.8,.5,0),r=(1.3,.5,0),el=.7,er=.4,a=(.4,.1),b=(-.4,.1),ka=.4,kb=.4,z=-.2)),(.95,B(t=(0,0,.1),h=(0,0,.55),l=(.5,.5,0),r=(.8,.5,0),el=.6,er=.4,a=(.2,.1),b=(-.2,.1),ka=.2,kb=.2,z=-.08))]),t,SO)); put(SO,SX-1.0,-2,yaw=-pi/2,sc=SO['sc']); face(SO,t,wide=.6+.4*u,open=.4,lookL=ss(q,.6,.9)); wings(t,.30,-.35,.22); held(SO,1.2,t=t); q>0 and (pose(KA,alive(track(q,[(0,'land'),(.55,'stand')]),t,KA,.5)),put(KA,*KB,yaw=-pi/2+.0),face(KA,t,lit=1,angry=.6),aeron_gold(t,1.,2)); blink_(t,T2,(*KB,0),(1,.80,.36)); s=np.linspace(0,1,34); RG.set([[(lerp(-6,KB[0],x),-2+6.5*sin(pi*x)*(1+.05*j),1.4+1.0*j) for x in s] for j in range(4)],.40*s[None]*(1-ss(q,.5,1.2)),t=t); shoot((-11.0,-10.5+.5*u,2.7),(-.1,-2.,4.4),28,hand=.5); lights((SX,-2,5),.8,1,(1,.84,.54),(1,.62,.20),2.0)
CASTP=B(t=(.18,0,.50),h=(-.02,0,-.45),l=(-.3,.35,0),r=(1.55,.02,0),el=.7,er=.02,a=(.60,.1),b=(-.55,.12),ka=.55,kb=.25,z=-.30)
def turned(t,q,a=0.,b=1.): y=lerp(-pi/2,pi/2,ss(q,a,b)); pose(SO,alive(track(q,[(a,'guard'),(b,B(t=(-.10,0,.1),h=(-.05,0,0),l=(1.0,.45,0),r=(.9,.5,0),el=.8,er=.5,a=(.3,.1),b=(-.35,.1),ka=.3,kb=.4,z=-.12))]),t,SO)); put(SO,SX-1.0,-2,yaw=y,sc=SO['sc'])
def palm(): return fist(KA)+(KA.rotation_euler.to_matrix()@V((0,-1.0,.1)))
def gather(t,k,p=None,r=3.6): p=p or palm(); OG.set(t,p,.95*k*(1+.06*sin(t*50))); OW.set(t*1.4,p,.55*k); s=np.linspace(0,1,14); RL.set([[p+V((sin(i*2.4)*cos(i*1.1),cos(i*2.4)*cos(i*1.1),sin(i*1.1)*1.0))*(r*(1-(t*1.9+i*.37)%1)**.8+.3+1.1*x) for x in s] for i in range(26)],.035*k,t=t); d2('glow',p,r=4.5,k=.85*k,col=G_); d2('flare',p,r=3.4*k,k=.9*k,col=G_); d2('warp',p,kind='pinch',r=4.5,k=.8*k); return p
@sh(sp_+4.10)
def step4(t,u):   # he turns. too late. seen through his eyes
    q=t-sp_-4.10; wood_(t,'gold',hot=1.6,shafts=0,wind=.4,rel=1.); pose(KA,alive(track(q,[(0,'stand'),(.75,B(t=(.05,0,-.4),h=(0,0,.35),l=(.7,.2,0),r=(-.5,.35,0),el=.6,er=1.6,a=(.35,.1),b=(-.35,.1),ka=.35,kb=.35,z=-.18)),(1.15,CASTP,'x'),(1.6,CASTP)]),t,KA,.4)); put(KA,*KB,yaw=-pi/2); face(KA,t,lit=1,angry=.7); aeron_gold(t,1.,2); k=ss(q,.55,1.3); mandala(t,1.,(KB[0],KB[1],0),7); gather(t,k) if q>.5 else None; a=lerp(-1.3,0,ez(0,.55,q)); shoot((-4.0,-2+.4,5.0),V((-4.0,-1.6,5.0))+V((cos(a)*9,sin(a)*9,-.25)),27,hand=1.6); lights(head(KA),.9,1,(1,.86,.56),(1,.62,.20),2.0); d2('whip',dx=700,k=1-ez(0,.35,q)); eyes(KA,(1,.74,.26),.6*ss(q,.5,.8)); MG.rise(t,(*KB,0),3.4,9,.05,.45,1)
# ================================================================ starburst
BM=bu+1.18; HT['star']=(BM,'gold',14); HT['stone']=(GREAT_HIT,'white',8)
def caster(t,k=1.,rec=0.): v=CASTP.copy(); v[0]-=.25*rec; v[9]+=.35*rec; pose(KA,alive(v,t,KA,.5)); put(KA,KB[0]+.9*rec,KB[1],yaw=-pi/2); face(KA,t,lit=1,angry=.9,open=.7*rec); aeron_gold(t,k,3)
@sh(bu)
def burst1(t,u):   # no sound. a star in the palm of his hand
    q=t-bu; wood_(t,'gold','slow',.2,hot=1.2,shafts=0,wind=0,rel=1.); turned(t,2.); face(SO,t,wide=1,sad=.6,open=.6); wings(t,.4,-.2,.2); held(SO,.3,t=t); caster(t,.8); p=gather(t,.55+.65*ss(q,0,1.0)); shoot(p+V((2.1,-6.8,-.5)),p+V((-.2,.4,.45)),33,hand=.4+1.5*u); lights(p+V((-1.5,0,0)),.8,1,(1,.86,.56),(1,.62,.20),1.8); [MARKS[i].set(t,p+V((-1.2-.9*i,0,0)),(1.7+.9*i)*ss(q,.1+.15*i,.4+.15*i),t*(1.4-2.8*(i%2)),1.2,.95,face=pi/2) for i in(1,2)]; arcs(t,p-V((0,0,1.2)),1.5,2.4,(1,.86,.46),5,.045); d2('vignette',k=.6*u)
@sh(bu+1.06)
def burst2(t,u):   # starburst
    q=t-BM; k=ez(0,.35,q); wood_(t,'flash','gold',ss(q,.25,1.),hot=2,shafts=0,wind=3,rel=1.,lean=((1,-2),2.0*bump(q,0,.10,.7,1.5))); caster(t,1.,k*(1-.4*u)); x=lerp(SX-1,-13,ez(0,1.1,q,2)); pose(SO,'gut' if q<.35 else 'fly') if q>0 else turned(t,2.); body(SO,x,-2,2.2*ss(q,0,.5),yaw=pi/2,pitch=-.55*ss(q,0,.4)) if q>0 else None; face(SO,t,wide=1,open=1,sad=1); wings(t,.8,.75*ss(q,0,.3),.5); p=palm(); hit(t,BM,p+V((-1.5,0,0)),(1,.80,.34),12,1.6); BG.set(t,p,(2.9*k*(1-.6*ss(q,.6,1.2)),)*2+(46,),.95*(q>0)*(1-ss(q,.75,1.15)),(0,-pi/2,0)); B2.set(t,p,(1.5*k,1.5*k,46),.95*(q>0)*(1-ss(q,.55,.95)),(0,-pi/2,0)); [shock(R,t,BM+d,p+V((-1.5-z,0,0)),r,l,(0,pi/2,0)) for R,d,z,r,l in((R2,0,0,11,.8),(R3,.07,4,8.5,.7),(R1,.16,9,7,.7))]; OG.set(t,p+V((-1,0,0)),4.6*ez(0,.3,q)*(1-ss(q,.35,.8)),.95); PB.blast(t,BM,(-1,-2,0),15,1.3,.8); PU.blast(t,BM+.03,(-4,-2,0),20,1.6,.4); S1.burst(t,BM,(-2,-2,0),20,20,.45,90,dirn=(-.9,0,0)); SG.burst(t,BM,p,24,6,.22,110,dirn=(-.8,0,0)); FE.burst(t,BM+.03,(-4,-2,4.5),18,.6,(-.8,0,0)); s=np.linspace(0,1,34); q>0 and RG.set([[p+V((-34*a*min(1,q*3),sin(i*.7+a*9+t*9)*(1.6+2.2*a),cos(i*.7+a*9+t*9)*(1.6+2.2*a))) for a in s] for i in range(9)],.36*(1-ss(q,.6,1.1)),t=t); d2('glow',p,r=30,k=1.6*(1-ss(q,.3,1.1))*(q>0),col=(1,.78,.34)); d2('warp',p,kind='ring',r=60*ez(0,.8,q),k=1.4*(1-ez(0,.8,q))); d2('rays',p,k=1.*(1-ss(q,.4,1.0))*(q>0),col=(1,.84,.46)); d2('leaves',n=50,col=(1,.78,.36),k=1.8); arcs(t,p-V((3,0,2)),4,5,(1,.88,.50),6,.12); shoot((3.0,-18.5,3.0),(-3.4,-2,4.8),22,hand=2.2); lights((-2,-2,5),2.2*(1-.5*u),1,(1,.84,.50),(1,.62,.20),1.6)
@sh(bu+2.32)
def burst3(t,u):   # carried the whole way
    q=t-bu-2.32; e=ei(0,GREAT_HIT-bu-2.32,q,1.2); wood_(t,'gold','fire',.4,hot=1.6,shafts=0,wind=3,rel=1.,lean=((-26,-1),1.4*bump(t-GREAT_HIT,0,.1,.3,.8))); x=lerp(-9,-23.2,e); pose(SO,B(t=(.55,0,.1),h=(.3,0,0),l=(1.75,.4,0),r=(1.9,.35,0),el=.15,er=.1,a=(1.2,.1),b=(1.0,.14),ka=.2,kb=.4) if t<GREAT_HIT else 'limp'); body(SO,x,-1.6,2.4,yaw=pi/2,pitch=-.35); face(SO,t,wide=1,open=1,sad=1); wings(t,.85,.9,.55); s=np.linspace(0,1,34); RG.set([[(x+1+16*a,-1.6+sin(i*.9+a*5+t*8)*(1.2+1.6*a),5.4+cos(i*.9+a*5+t*8)*(1.2+1.6*a)) for a in s] for i in range(7)],.40*(1-.8*s)[None],t=t); PB.set([(x+3+i*1.0,-1.6+1.4*sin(i*2.4),4.6+1.4*cos(i*2.1)) for i in range(20)],[.6+.08*i for i in range(20)],[.35+.03*i for i in range(20)]); FE.set(np.stack([x+2+14*FE.u[:,0],-1.6+(FE.u[:,1]-.5)*7,2+7*FE.u[:,2]],1),.6*(.4+FE.u[:,3]),FE.u[:,4:7]*6+t*5); hit(t,GREAT_HIT,(-25,-1.4,5.2),(1,.92,.70),9,1.4); S2.burst(t,GREAT_HIT,(-25.5,-1,6),17,20,.62,80); shoot((x-2.0,-15.0,2.4),(x-.9,-1.6,5.4),25,hand=2.2); lights((x,-2,5),1.2,1,(1,.84,.54),(1,.62,.20),1.8); d2('speed',ang=0,k=.8,col=(1,.92,.72))
def rubble(t): S2.burst(t,GREAT_HIT,(-25.5,-1,6),17,20,.62,80)
@sh(GREAT_HIT+.14)
def burst4(t,u):   # nine tons of stone that nobody alive had ever seen move
    q=t-GREAT_HIT; wood_(t,'gold','fire',.5+.3*u,hot=1.4,shafts=.0,wind=2.,rel=.6,lean=((-26,-1),1.6*bump(q,0,.12,.4,1.4))); rubble(t); S1.burst(t,GREAT_HIT+.25,(-25,-1,2),9,18,.5,70); pose(SO,'limp'); body(SO,-22.6,-1.6,max(-1.9,4.2-9*q*q),yaw=pi/2,pitch=lerp(-.3,-.55,min(1,q*2))); face(SO,t,blink=1,sad=1,open=.5); wings(t,.55,-.35,.15); PU.blast(t,GREAT_HIT,(-25,-1,3),20,2.2,.75); P2.blast(t,GREAT_HIT+.55,(-24,-1.5,0),16,2.0,.5); shock(R1,t,GREAT_HIT,(-24,-1.4,5),17,.6,(0,pi/2,0)); shock(R3,t,GREAT_HIT+.05,(-24,-1.4,.3),30,.9); FE.burst(t,GREAT_HIT,(-23,-1.5,5),14,.6); d2('warp',(-25,-1.4,5),kind='ring',r=34*ez(0,.7,q),k=1.1*(1-ez(0,.7,q))); d2('leaves',n=34,col=(.85,.75,.35),k=1.4); shoot((-13.0,-15.5,1.5),(-24,-1.2,6.4),24,hand=1.8); lights((-22,-3,5),1.1,1,(1,.86,.62),(1,.66,.28),1.6); d2('glow',(-24,-1.4,5),r=16,k=.9*(1-ss(q,.1,.8)),col=G_)
@sh(bu+5.30)
def burst5(t,u):   # what is left of the morning
    q=t-bu-5.30; wood_(t,'gold','dusk',.4+.4*u,hot=1.2,shafts=.10,wind=.7,rel=1-.6*u); rubble(t); w=B(t=(.05,0,.15-.1*u),h=(.12*u,0,-.25*u),l=(-.05,.2,0),r=(1.5-.45*u,.08,0),el=.3,er=.15+.7*u,a=(.25,.08),b=(-.25,.1),ka=.2,kb=.2,z=-.08); pose(KA,alive(w,t,KA,1.6)); put(KA,*KB,yaw=-pi/2); face(KA,t,lit=1,wide=.4*u,sad=.3*u,open=.25+.1*sin(t*5)); aeron_gold(t,.75-.3*u,1,.45); PU.set([(-5-16*((i*.381)%1),-2+4*sin(i*2.4),.5+1.8*((i*.7+t*.12)%1)) for i in range(28)],[.9+.7*((i*.31)%1) for i in range(28)],[.55+.35*u]*28); ME.rise(t,(-9,-2,0),14,9,.06,.2,1); p=palm(); PD.set([p+V((.2*sin(i),0,.4+.35*i)) for i in range(8)],[.16+.05*i for i in range(8)],[.5+.05*i for i in range(8)]); shoot((11.5-.8*u,-9.0,3.6+.5*u),(.6,-1.4,3.9),25); lights(head(KA),.7,-1,(1,.86,.60),(1,.66,.28),2.0); d2('embers',n=20,col=(1,.72,.30),k=1.)
# ================================================================ 6. the recognition
sm=S_('@smoke'); GR=(-21.0,-1.8)
def dust_(t,k=1.,x=-19): PU.set([(x+8*sin(i*2.4+.1*t),-1+6*cos(i*1.7),.5+3.4*((i*.37+t*.05)%1)) for i in range(26)],[(.8+1.1*((i*.31)%1))*k for i in range(26)],[.55+.35*((i*.7+t*.10)%1) for i in range(26)]); ME.rise(t,(-18,-2,0),10,8,.05,.16,.8)
def aft(t,**k): wood_(t,'dusk',**{**dict(hot=1.,shafts=.18,wind=.5,rel=.4),**k}); rubble(t)
@sh(sm)
def smoke1(t,u):   # two lights in the dust
    q=t-sm; aft(t); go(KA,t,sm-.6,sm+3.6,(-2.5,-2),(-14.6,-2)); face(KA,t,lit=1,angry=.4); aeron_gold(t,.55,1,.30); x=KA.location.x; dust_(t,1.1,x-3.5); eyes(KA,(1,.74,.26),.8); shoot((x-9.4,-3.6,2.4),(x+.2,-2,4.2),32); lights(head(KA),.5,1,(1,.86,.60),(1,.70,.32),2.4)
RUBB=B(t=(-.32,.15,.2),h=(.05,.15,.1),l=(.35,.75,0),r=(.55,.60,0),el=.5,er=.35,a=(1.45,.20),b=(1.25,.25),ka=.55,kb=.9,z=-1.55)
@sh(sm+1.50)
def smoke2(t,u):   # he tries. his knees decide
    q=t-sm-1.5; aft(t); pose(SO,alive(track(q,[(0,RUBB),(.55,B(t=(.45,.1,.1),h=(-.1,.1,0),l=(.8,.3,0),r=(.9,.25,0),el=.4,er=.3,a=(1.3,.12),b=(.2,.15),ka=1.5,kb=1.2,z=-.9)),(1.05,B(t=(.30,.12,.1),h=(-.15,0,0),l=(.5,.35,0),r=(.6,.3,0),el=.5,er=.4,a=(.6,.12),b=(-.3,.15),ka=.8,kb=.6,z=-.35)),(1.4,B(t=(.50,.05,0),h=(-.25,0,0),l=(.4,.4,0),r=(.5,.35,0),el=.4,er=.3,a=(1.0,.1),b=(0,.1),ka=1.3,kb=1.1,z=-.62))]),t,SO,2.5)); put(SO,*GR,yaw=pi/2,sc=SO['sc']); face(SO,t,sad=.8,blink=.4*(q<.5),open=.5+.2*sin(t*7)); wings(t,.35,-.45,.05); dust_(t,.8,-24); FE.drift(t,(-20,-3,0),7,9,.42,1.0,.9); shoot((-14.2-.4*u,-9.8,1.5),(-21.4,-1.7,3.2),30); lights((-21,-2,4),.85,1,(1,.86,.62),(1,.70,.32),1.8); S1.burst(t,sm+1.6,(-22,-2,1.5),4,14,.18,30)
KNE=B(t=(.20,0,0),h=(-.18,0,0),l=(.45,.15,0),r=(.30,.15,0),el=.5,er=.4,a=(1.50,.05),b=(-.05,.05),ka=1.55,kb=1.60,z=-1.02)
def soul(t,v=KNE,up=0.,k=1.,**f): pose(SO,alive(v,t,SO,1.6)); put(SO,*GR,yaw=pi/2,sc=SO['sc']); face(SO,t,**f); wings(t,.32,-.42,.05); FE.drift(t,(-20,-3,0),7,9,.42,1.0,.9)
KR=(-13.6,-2.)
def judge_(t,v='stand',**f): pose(KA,alive(v,t,KA,.6)); put(KA,*KR,yaw=-pi/2); face(KA,t,**{**dict(lit=1,angry=.35),**f}); aeron_gold(t,.55,1,.30)
HALFUP=B(t=(.50,.05,0),h=(-.42,0,0),l=(.4,.4,0),r=(.5,.35,0),el=.4,er=.3,a=(1.0,.1),b=(0,.1),ka=1.3,kb=1.1,z=-.62)
@sh(S_('a9')-.12)
def a9(t,u): aft(t); soul(t,HALFUP,wide=1,sad=.7); say(SO,t,'a9',wide=1,sad=.7); dust_(t,.6,-26); cu(SO,u,-.28,-.16,4.6,40,-.25,3.95); lights(head(SO),.85,1,(1,.84,.54),(1,.70,.32),1.8)
kn=S_('@kneel')
@sh(kn)
def kneel_(t,u):   # nobody asked him to
    q=t-kn; aft(t); soul(t,track(q,[(0,HALFUP),(.75,KNE),(1.15,B(t=(.42,0,0),h=(.32,0,0),l=(.55,.10,0),r=(.40,.12,0),el=.5,er=.4,a=(1.50,.05),b=(-.05,.05),ka=1.55,kb=1.60,z=-1.02)),(1.5,B(t=(.42,0,0),h=(.32,0,0),l=(.55,.10,0),r=(.40,.12,0),el=.5,er=.4,a=(1.50,.05),b=(-.05,.05),ka=1.55,kb=1.60,z=-1.02))]),sad=.6,blink=.6*u); go(KA,t,kn-.4,kn+1.5,(-10.8,-2),KR); face(KA,t,lit=1,angry=.3); aeron_gold(t,.55,1,.30); dust_(t,.7,-26); PU.blast(t,kn+.72,(*GR,0),4,.7,n=12); shoot((-14.6,-14.2+.5*u,2.5),(-16.2,-1.9,3.7),21); lights((-17,-2,4.4),.9,1,(1,.86,.62),(1,.70,.32),2.0)
@sh(S_('k8')-.30)
def k8(t,u): aft(t); judge_(t,B(t=(.10,0,.05),h=(.16,0,0),l=(.08,.16,0),r=(.10,.16,0),el=.2,er=.25,a=(.05,.07),b=(-.05,.07))); face(KA,t,lit=1,angry=.55,open=min(1,.8*talk(t,'k8'))); eyes(KA,(1,.74,.26),.55); shoot((-18.8,-3.8+.3*u,2.2),(-13.6,-2.05,4.45),34); lights(head(KA),.6,1,(1,.86,.60),(1,.66,.28),2.4); d2('embers',n=12,col=(1,.76,.34),k=.7)
@sh(S_('a10')-.25)
def a10(t,u): aft(t); v=KNE.copy(); v[3]=-.30; soul(t,v,wide=.9,sad=1); say(SO,t,'a10',wide=.9,sad=1); dust_(t,.6,-26); judge_(t); shoot((-11.2,-5.0,6.0),(-20.6,-1.8,3.5),33); lights(head(SO),.85,1,(1,.84,.54),(1,.70,.32),1.8)
@sh(S_('@sky'))
def skyw(t,u): aft(t); v=KNE.copy(); v[3]=lerp(-.30,-.75,ss(u,.1,.7)); v[0]=.20-.35*ss(u,.1,.7); soul(t,v,sad=.8,wide=.4,open=.3); d2('rays',(-26,2,34),k=.5*u,col=(1,.86,.52)); cu(SO,u,-.75,-.62,5.6,34,-1.2,4.0); lights(head(SO),.85,1,(1,.86,.62),(1,.80,.45),2.0)
CRY=B(t=(-.20,0,0),h=(-.22,0,0),l=(.10,2.25,0),r=(.10,2.25,0),el=.15,er=.15,a=(1.50,.05),b=(-.05,.05),ka=1.55,kb=1.60,z=-1.02)
@sh(S_('a11')-.10)
def a11(t,u): q=t-S_('a11'); aft(t,wind=1.5); k=ss(q,.0,.6); soul(t,track(q,[(-.1,KNE),(.45,CRY,'o')])); say(SO,t,'a11',angry=.4,wide=.7,sad=.8,amp=1.5); wings(t,lerp(.32,.95,k),lerp(-.42,.55,k),.9*k,3.0); fire_(t,k=.7*k); p=(fist(SO,'R')+fist(SO,'L'))/2+V((-.3,0,3.5)); OG.set(t,p,1.5*ss(q,.3,1.2)); d2('glow',p,r=8,k=.8*k,col=G_); d2('flare',p,r=5*k,k=.8*k,col=G_); shoot((-13.2,-5.6,2.6),(-21.2,-1.9,5.6),24,hand=2.); lights(head(SO),1.,1,(1,.84,.52),(1,.66,.28),2.0); s=np.linspace(0,1,34); RG.set([[p+V((cos(i*1.05+x*6+t*6)*(1.2+3.4*(1-x)**.6)*min(1,3*(1-x)),sin(i*1.05+x*6+t*6)*(1.2+3.4*(1-x)**.6)*min(1,3*(1-x)),-7.5*(1-x))) for x in s] for i in range(4)],.10*k,t=t)
si=S_('@signal'); HT['signal']=(si+.12,'gold',6)
@sh(si)
def signal1(t,u):   # one line of light, straight up
    q=t-si-.12; k=ez(0,.25,q); wood_(t,'dusk','gold',.6*k,hot=1.4,shafts=.0,wind=2,rel=.8,lean=(GR,1.*bump(q,0,.1,.4,1.1))); rubble(t); soul(t,CRY,sad=.6,wide=.6,open=.9); wings(t,1.,.5,1.1,3.2); fire_(t,k=.9); p=V((GR[0]+.2,GR[1],7.6)); q>0 and (BG.set(t,p,(1.15,1.15,130*k),.95),B2.set(t,p,(.55,.55,130*k),.95)); hit(t,si+.12,p,(1,.80,.36),6,1.1); shock(R2,t,si+.12,(*GR,.4),30,.9); shock(R3,t,si+.18,(p.x,p.y,16),12,.7); PU.blast(t,si+.12,(*GR,0),10,1.2); go(KA,t,si-9,si-8,(-10.8,-2),(-12.4,-2)); pose(KA,alive(B(t=(-.12,0,.1),h=(-.30,0,0),l=(.5,.3,0),r=(1.3,-.05,.1),el=.6,er=1.1,a=(.1,.1),b=(-.3,.12),ka=.1,kb=.3),t,KA)); KA.rotation_euler.z=-pi/2; face(KA,t,lit=1,wide=.6,open=.4); aeron_gold(t,.4,0,.25); s=np.linspace(0,1,34); RG.set([[(p.x+cos(i*1.26+x*9-t*9)*1.9,p.y+sin(i*1.26+x*9-t*9)*1.9,p.z+34*x*k) for x in s] for i in range(5)],.26,t=t); shoot((-13.0,-15.5,1.1),(-18.4,-1.5,9.6),19,hand=1.5); lights((-17,-2,5),1.2,1,(1,.84,.52),(1,.66,.28),1.8); d2('glow',(p.x,p.y,14),r=18,k=.6*k,col=G_)
@sh(si+1.62)
def signal2(t,u):   # through the clouds
    q=t-si-1.62; clouds_(t,fall=1); z=lerp(-70,95,ei(0,1.1,q,1.3)); e=ez(.45,1.3,q)
    for i,o in enumerate(MV['tuft']): a=i*2.4; R_=(4+6*(i%4))+(7+2.5*(i%4))*e; o.location=(cos(a)*R_,sin(a)*R_,-12+4*(i%3)); o.scale=(6.5+2*(i%3)-1.5*e,)*3; o.rotation_euler=(.3*e,0,i*.8+e)
    BG.set(t,(0,0,-90),(1.2,1.2,max(1,z+90)),.95); B2.set(t,(0,0,-90),(.6,.6,max(1,z+90)),.95); OG.set(t,(0,0,z),2.4); shock(R2,t,si+1.62+.45,(0,0,-6),46,1.1); shock(R3,t,si+1.62+.60,(0,0,8),26,.9); d2('flare',(0,0,z),r=10,k=.9,col=G_); d2('rays',(0,0,-4),k=.6*e,col=(1,.82,.46)); shoot((18,-60,2+7*u),(0,0,4+16*u),26,roll=.06*(1-u)); lights((0,0,4),3,1,(1,.80,.45)); MG.rise(t,(0,0,-30),10,70,.16,.5,1)
# ================================================================ 7. heaven
he=S_('@heaven')
@sh(si+2.96)
def city(t,u):   # where the light was going
    show('heaven'); mood(t,'heav'); q=t-si-2.96; [setattr(o.location,'z',z+1.6*sin(t*.5+i*1.7)) for o,z,i in MV['isles']]; z=lerp(-60,46,ei(0,1.6,q,1.2)); BG.set(t,(6,120,-90),(1.0,1.0,max(1,z+90)),.95*(1-ss(q,3.,3.6))); B2.set(t,(6,120,-90),(.5,.5,max(1,z+90)),.9*(1-ss(q,3.,3.6))); OG.set(t,(6,120,z),2.6); d2('flare',(6,120,z),r=12,k=.9,col=G_); shock(R2,t,si+2.96+1.2,(6,120,-30),70,1.4); birds(t,(-10,70,22),18); d2('rays',(120,500,300),k=.7,col=(1,.90,.66)); d2('petals',n=12,col=(1,.95,.82),k=.5); e=u*u*(3-2*u)*.4+u*.6; shoot(V((-26,-10,14)).lerp(V((-9,16,24)),e),V((30,190,38)).lerp(V((26,190,46)),e),25); lights((0,60,20),.1)
@sh(he+1.55)
def nave(t,u):   # long enough to make a god feel small
    q=t-he-1.55; hall_(t,'hush',sh=.20); seated(t,1.); MG.rise(t,(0,20,0),20,30,.09,.03,.8); e=u*u*(3-2*u)*.4+u*.6; shoot(V((0,-52,4.0)).lerp(V((0,-14,7.0)),e),V((0,58,27)).lerp(V((0,58,24)),e),20,hand=.4); lights((0,54,13),1.8,1,(1,.84,.56),(1,.80,.5),1.6)
SEAT=MV['seat']; SITS=B(t=(-.06,0,0),h=(.16,0,0),l=(.85,.36,0),r=(.85,.36,0),el=.72,er=.72,a=(1.50,.12),b=(1.50,.12),ka=1.45,kb=1.45)
def seated(t,bl=1.,v=None,fold=.10,**f): s=SE['sc']; pose(SE,alive(v if v is not None else SITS,t,SE,.35)); put(SE,SEAT[0],SEAT[1]+.2,SEAT[2]-2*s+.35,yaw=0,sc=s); face(SE,t,blink=bl,**f); [w.set(SE,t,fold+.03*sin(t*.9+i),-.10*(i-1),0,.0,ruffle=.3) for i,w in enumerate(WSE)]
SG_=V((0,SEAT[1]-8.6,17.6))
def star_(t,k): OG.set(t,SG_,1.1*k); OW.set(t,SG_,.6*k); MARKS[0].set(t,SG_+V((0,.3,0)),3.6*k,t*.25,1.2*k,1.); MARKS[1].set(t,SG_+V((0,.6,0)),5.2*k,-t*.4,1.2*k,.35); d2('glow',SG_,r=9,k=.7*k,col=G_); d2('flare',SG_,r=5*k,k=.9*k,col=G_); MG.rise(t,SG_-V((0,0,4)),4,9,.07,.2,k)
@sh(he+3.95)
def sits(t,u):   # he does not move. he does not have to
    q=t-he-3.95; hall_(t,'hush',sh=.16); seated(t); A0=he+3.95+1.0; k=ez(A0,A0+.5,t); k>0 and star_(t,k); hit(t,A0,SG_,(1,.80,.36),4,.7); shock(R2,t,A0,SG_,18,.8,(pi/2,0,0)); shoot((-5.6+1.0*u,38.5,10.0),(0,59,15.6),27); lights(head(SE),1.2+.8*k,-1,mix((1,.86,.66),(1,.80,.42),k),(.70,.80,1),1.8)
op=S_('@open')
@sh(op)
def opens(t,u): q=t-op; hall_(t,'hush',sh=.1); k=ss(q,.55,1.0); w=SITS.copy(); w[3]=.16-.18*k; seated(t,1-k,w); face(SE,t,blink=1-k,lit=0); star_(t,1.); MARKS[0].o.hide_render=MARKS[1].o.hide_render=OG.o.hide_render=OW.o.hide_render=True; D2[:]=[d for d in D2 if d[0] not in('flare','glow')]; cu(SE,u,.10,.03,3.7,46,-.05,4.70,hand=.3); lights(head(SE),1.25,1,(1,.82,.48),(.70,.80,1),1.6); k>.3 and eyes(SE,(1,.78,.34),.55*k)
@sh(S_('s1')-.12)
def s1(t,u): hall_(t,'hush',sh=.12); w=SITS.copy(); w[3]=-.02; seated(t,0,w,wide=.35); say(SE,t,'s1',wide=.35,sad=.15); MG.rise(t,(0,54,8),6,14,.05,.1,1); cu(SE,u,-.26,-.16,4.6,42,-.15,4.62); lights(head(SE),1.25,1,(1,.82,.48),(.70,.80,1),1.6)
ri=S_('@rise')
def upright(t,q=9.,fold=1.,**f):
    s=SE['sc']; k=ss(q,.1,1.5); v=np.array(SITS)*(1-k)+B(t=(.02,0,0),h=(.05,0,0),l=(.10,.26,0),r=(.10,.26,0),el=.25,er=.25,a=(.03,.06),b=(-.03,.06))*k; v[0]+=.38*sin(pi*k); pose(SE,alive(v,t,SE,.5)); put(SE,SEAT[0],SEAT[1]+.2-3.6*k,SEAT[2]*(1-k)+7.95*k+(-2*s+.35)*(1-k),yaw=0,sc=s); face(SE,t,**f); [w.set(SE,t,lerp(.10,fold,ez(1.0+.12*i,2.1+.12*i,q)),lerp(-.1,.12,ez(1.0,2.2,q))+.05*sin(t*1.4+i),0,.12*k,1.4,ruffle=.6) for i,w in enumerate(WSE)]
@sh(ri)
def rises(t,u):   # six wings, and the light goes round him
    q=t-ri; hall_(t,'hush','hall',.5*u,sh=.16+.1*u); upright(t,q,angry=.2); MG.rise(t,(0,54,8),12,26,.08,.12,1); FE.burst(t,ri+1.05,(0,58,17),16,.8); shock(R3,t,ri+1.05,(0,56,8.2),30,1.1); d2('rays',(0,64,26),k=.8*ss(q,.9,1.8),col=(1,.88,.58)); shoot((3.4-.8*u,33.5,6.6),(0,57,16.5+4*u),21,hand=.5); lights(head(SE),1.8,1,(1,.86,.60),(1,.86,.6),1.8)
@sh(S_('s2')-.25)
def s2(t,u): hall_(t,'hush','hall',.4,sh=.16); upright(t,9.); face(SE,t,angry=.35,smile=.25,open=min(1,.75*talk(t,'s2'))); MG.rise(t,(0,54,8),10,20,.06,.1,1); cu(SE,u,.24,.12,4.9,40,-.55,4.55); lights(head(SE),1.4,-1,(1,.84,.56),(.75,.84,1),1.8); eyes(SE,(1,.78,.34),.35)
se=S_('@seven'); SV=[se+.45+.34*i for i in range(4)]
@sh(se)
def seven(t,u):   # one, three, five, all of them
    q=t-se; n=sum(ss(t,a,a+.28) for a in SV); hall_(t,'hush','slow',.45*u,lit_=n,sh=.10); upright(t,9.); face(SE,t,angry=.3); MG.rise(t,(0,50,0),20,40,.10,.05,1); [shock(R2 if i%2 else R3,t,a,(0,62,24+3*i),14+9*i,.9,(pi/2,0,0)) for i,a in enumerate(SV)]; e=u*u*(3-2*u); shoot(V((0,26,5.6)).lerp(V((0,6,4.0)),e),V((0,60,20)).lerp(V((0,62,30)),e),22,hand=.5); lights(head(SE),1.4,1,(1,.84,.56),(.7,.8,1),1.6); d2('rays',(0,72,34),k=.9*ss(q,1.4,2.2),col=(1,.90,.70)); d2('fade',k=float(t>=S_('@black')-.02))
@sh(S_('@black'))
def black(t,u): clouds_(t,'past',fall=1); [setattr(o,'location',(0,0,-400)) for o in MV['tuft']]; d2('fade',k=1.); shoot((0,-52,2),(0,0,6),30)
@sh(S_('@end'))
def end(t,u): clouds_(t,'past',fall=1); [setattr(o,'location',(0,0,-400)) for o in MV['tuft']]; MG.rise(t,(0,0,-20),22,44,.14,.10); MARKS[0].set(t,(0,0,8),15,0,1.2*ss(u,.0,.3),.5); shoot((0,-52,2),(0,0,6),30)
# ================================================================
SH.sort(key=lambda s:s[0]); SH[0]=(0.,SH[0][1])
for a,k in((CRASH,1.5),(CRASH+1.02,.3),(S_('a2'),.5),(FL,.35),(IG,.8),(f1+.56,.3),(f1+1.16,.5),(TREE_HIT,1.),(TREE_DOWN,.9),*[(f1+4.62+c,.22) for c in(.30,.78,1.28)],(f1+6.68,.5),*[(f2+.62+.24*i,.35) for i in range(3)],*[(f2+1.72+.42*i,.45) for i in range(5)],(BG_T,1.3),(LANDK,.5),(BG_T+2.55,.4),(ch+.2,.4),(vs_+2.11,.5),(AU,1.2),(T1,.25),(T2,.3),(BM,1.7),(GREAT_HIT,1.3),(GREAT_HIT+.55,.5),(si+.12,.7),(ri+1.05,.3),*[(a,.3) for a in SV]): BEATS.append((a,k))
INK={}
for t,s,n in[(h if len(h)==3 else (*h,3)) for h in HT.values()]:
    f0=int(math.ceil(t*FPS-1e-6)); INK.update({f0+j:(s,j,n) for j in range(n)})
if __name__=='__main__':
    json.dump(dict(ink=INK,hits={k:(v[0],v[2] if len(v)==3 else 3) for k,v in HT.items()},shots=[(round(a,3),f.__name__) for a,f in SH],beats=BEATS,marks=dict(CRASH=CRASH,FL=FL,IG=IG,TREE_HIT=TREE_HIT,TREE_DOWN=TREE_DOWN,BG_T=BG_T,LANDK=LANDK,AU=AU,T1=T1,T2=T2,BM=BM,GREAT_HIT=GREAT_HIT,SV=SV)),open(W+'/plan.json','w'))
    if sys.argv[1:2]!=['plan']: main([(a,f) for a,f in SH],[a for a,_ in SH]+[END],INK)
