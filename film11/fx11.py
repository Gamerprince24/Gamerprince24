# The light of Episode 6. Run inside film11.py.
exec(open(F_+'/moods11.py').read())
WIM=(1,.97,.88); AC=ARCH; G_E=(1,.60,.16)
# ================================================================ wings of the seven, and of the one who was first
_ft=lambda n,a,b,c,e:cast5.feather(n,a,b,c,e); _W=cast11.Wings
WFA=[_W('WFa%d'%i,_ft('wf%d'%i,(.98,.96,.92),(1,.76,.34),(1,.74,.24),.12),50+i,0,(.44,.76+.14*i,3.75-.5*i),z,tl) for i,(z,tl) in enumerate(((1.55,.50),(1.42,-.06),(1.12,-.66)))]
WVA=[cast11.Hands('WVa%d'%i,_ft('wv%d'%i,(.42,.50,.66),(.14,.30,.75),(.12,.36,1),.10),60+i,0,(.42,.74,3.7-.4*i),z,tl) for i,(z,tl) in enumerate(((1.35,.30),(1.1,-.42)))]
WEL=[cast11.Blades('WEl%d'%i,_ft('we%d'%i,(1,.97,.88),(1,.92,.70),(1,.95,.8),.9),70+i,0,(.95,1.0,3.7-.35*i),z,tl) for i,(z,tl) in enumerate(((1.15,.62),(1.05,.05),(.85,-.5)))]
WMA=[_W('WMa%d'%i,_ft('wm%d'%i,(.030,.026,.024),(.34,.20,.05),(1,.52,.08),.0),95+i,.06,(.50,.84,3.75-.45*i),z,tl) for i,(z,tl) in enumerate(((1.45,.26),(1.1,-.46)))]
WTH=[_W('WTh',_ft('wt',(.06,.09,.17),(.10,.26,.70),(.02,.20,1),.0),80,.18,(.48,.80,3.8),1.65,.22)]
WOR=[cast11.Shard('WOr%d'%i,_ft('wo%d'%i,(.012,.008,.026),(.14,.04,.36),(.30,.04,1),.0),90+i,.10,(.5,.9,3.7-.4*i),z,tl) for i,(z,tl) in enumerate(((1.35,.38),(1.1,-.35)))]
WGS=(WSE,WZ,WVA,WEL,WMA,WTH,WOR); BEAT=(1.5,2.6,1.1,1.9,1.3,2.9,.8)   # everyone beats his own time
DEFP=(  # how each of them stands when nothing is wrong
B(t=(.02,0,0),h=(.03,0,0),l=(.10,.24,0),r=(.10,.24,0),el=.25,er=.25,a=(.03,.06),b=(-.03,.06)),
B(t=(.0,0,.1),h=(.05,0,-.1),l=(.15,.34,0),r=(.20,.30,0),el=.5,er=.5,a=(.12,.14),b=(-.10,.14)),
B(t=(.0,0,-.05),h=(.10,0,.05),l=(.95,-.28,0),r=(.70,-.20,0),el=1.5,er=1.35,a=(.03,.04),b=(-.03,.04)),
B(t=(-.03,0,0),h=(.06,0,0),l=(.70,-.30,0),r=(.70,-.30,0),el=1.15,er=1.15,a=(.02,.04),b=(-.02,.04)),
B(t=(-.05,0,0),h=(.08,0,0),l=(.55,-.25,0),r=(.55,-.25,0),el=.95,er=.95,a=(.05,.12),b=(-.05,.12)),
B(t=(.06,0,.12),h=(.0,0,-.12),l=(-.15,.42,0),r=(.10,.36,0),el=.8,er=.45,a=(.18,.16),b=(-.15,.16),ka=.1),
B(t=(.03,0,-.08),h=(.16,0,.10),l=(.12,.20,0),r=(.10,.22,0),el=.15,er=.15,a=(.04,.05),b=(-.06,.05)))
CHRG=(  # and how each of them calls what he has
B(t=(-.08,0,.1),h=(-.10,0,-.1),l=(.35,.75,0),r=(2.55,.12,0),el=.4,er=.15,a=(.12,.1),b=(-.12,.1)),
B(t=(-.16,0,.08),h=(-.10,0,-.05),l=(.15,1.05,0),r=(.20,1.15,0),el=.55,er=.60,a=(.45,.2),b=(-.35,.2),ka=.4,kb=.3,z=-.15),
B(t=(.0,0,.25),h=(-.05,0,-.2),l=(1.55,.10,.2),r=(1.0,.75,0),el=.15,er=.9,a=(.08,.08),b=(-.12,.08)),
B(t=(-.20,0,0),h=(-.22,0,0),l=(1.3,1.15,0),r=(1.3,1.15,0),el=.15,er=.15,a=(.03,.05),b=(-.10,.05)),
B(t=(.05,0,0),h=(.05,0,0),l=(1.45,.25,0),r=(1.45,.25,0),el=.55,er=.55,a=(.25,.16),b=(-.22,.16),ka=.2,kb=.15,z=-.06),
B(t=(-.30,0,0),h=(-.42,0,0),l=(2.4,.65,0),r=(2.6,.50,0),el=.45,er=.35,a=(.30,.22),b=(-.28,.22),ka=.3,kb=.3,z=-.12),
B(t=(.02,0,-.3),h=(.12,0,.25),l=(.25,.55,0),r=(1.50,-.05,0),el=.5,er=.05,a=(.18,.08),b=(-.20,.08)))
CAST7=(  # the moment it leaves the hand
B(t=(.28,0,.35),h=(-.15,0,-.3),l=(-.3,.55,0),r=(1.62,.0,0),el=.5,er=.0,a=(.55,.1),b=(-.50,.1),ka=.5,kb=.15,z=-.22),
B(t=(.45,0,-.6),h=(-.20,0,.5),l=(-.4,.8,0),r=(1.25,-.25,0),el=.6,er=.05,a=(.85,.15),b=(-.65,.15),ka=.9,kb=.2,z=-.42),
B(t=(.15,0,-.3),h=(-.05,0,.25),l=(1.62,.0,0),r=(.5,.6,0),el=.0,er=1.2,a=(.35,.08),b=(-.30,.08),ka=.3,kb=.1,z=-.10),
B(t=(.18,0,0),h=(-.10,0,0),l=(1.60,.18,0),r=(1.60,.18,0),el=.0,er=.0,a=(.20,.05),b=(-.35,.05),ka=.2,kb=.1,z=-.06),
B(t=(.40,0,0),h=(-.20,0,0),l=(1.35,-.05,0),r=(1.35,-.05,0),el=.05,er=.05,a=(.70,.2),b=(-.50,.2),ka=.8,kb=.3,z=-.38),
B(t=(.50,0,.2),h=(-.25,0,-.1),l=(1.15,.15,0),r=(1.35,.05,0),el=.05,er=.05,a=(.90,.2),b=(-.55,.2),ka=1.0,kb=.4,z=-.48),
B(t=(.12,0,.5),h=(.0,0,-.45),l=(-.2,.5,0),r=(1.58,-.02,0),el=.4,er=.0,a=(.30,.08),b=(-.30,.08),ka=.25,kb=.1,z=-.08))
BRACE=B(t=(.20,0,0),h=(-.10,0,0),l=(1.45,.55,0),r=(1.45,.55,0),el=.25,er=.25,a=(.60,.15),b=(-.50,.15),ka=.6,kb=.3,z=-.28)
PRESS=B(t=(-.12,0,0),h=(-.18,0,0),l=(1.70,.80,0),r=(1.70,.80,0),el=.10,er=.10,a=(.30,.15),b=(-.35,.15),ka=.25,kb=.35,z=-.10)
SPREADP=B(t=(-.26,0,0),h=(-.34,0,0),l=(.75,1.25,0),r=(.75,1.25,0),el=.25,er=.25,a=(.05,.12),b=(-.14,.12),kb=.25)
FLOATP=B(t=(-.10,0,0),h=(.05,0,0),l=(.30,.60,0),r=(.30,.60,0),el=.35,er=.35,a=(.22,.08),b=(-.15,.08),ka=.45,kb=.55)
def _pf(r,t,v,x,y,z,yaw,am,pitch,roll,sc): pose(r,alive(v,t,r,am)); put(r,x,y,z,yaw=yaw,sc=sc) if pitch is None else body(r,x,y,z,yaw=yaw,pitch=pitch,roll=roll,sc=sc)
def ang(k,t,v=None,x=0.,y=0.,z=0.,yaw=0.,sp=.55,fl=-.10,g=.10,e=1.2,am=.8,lag=0.,pitch=None,roll=0.,sc=None,fire=.6,flapk=1.,sayl=None,amp=.9,**f):
    """one of the seven: pose, place, face, wings. sp: how far the wings are open, g: light in the feathers"""
    r=SEVEN[k]; v=DEFP[k] if v is None else v; sc=sc or (1.5 if k==0 else r['sc']); _pf(r,t,v,x,y,z,yaw,am,pitch,roll,sc); f={**(dict(angry=.8) if k==1 else {}),**f}; say(r,t,sayl,amp=amp,**f) if sayl else face(r,t,**f); bpy.context.view_layer.update(); tt=t*BEAT[k]+k*1.7
    g=g*.34   # more light than this and every wing is white
    for i,w in enumerate(WGS[k]): w.set(r,t,min(1.05,sp*(1-.05*i)),fl*(1-.2*i)+.085*flapk*(.3+sp)*sin(tt-i*.6),lag+.10*flapk*cos(tt-i*.6),g,e)
    k==1 and fire>0 and zfire(t,fire); return r
def fa(t,v,x=0.,y=0.,z=0.,yaw=0.,sp=.6,fl=-.05,g=.18,e=1.25,am=.9,lag=0.,pitch=None,roll=0.,ck=0.,halo=1.,emb=1.,sc=1.45,hide=False,sayl=None,amp=.9,beat=1.6,arm=.7,pairs=3,**f):
    """the First Angel. ck: how far his armour has cracked, emb: the star on his chest, pairs: how many pairs of wings are left"""
    _pf(FA,t,v,x,y,z,yaw,am,pitch,roll,sc); say(FA,t,sayl,amp=amp,**f) if sayl else face(FA,t,**f); bpy.context.view_layer.update(); setm(FMK,k=arm,al=1.,e=2.4); setm(FCK,k=ck,al=1.,e=2.6)
    for n,k_ in(('fa_emblem',emb),('fa_halo',halo),('fa_rune',.35+.65*emb)): i_=bpy.data.materials[n].node_tree.nodes['Principled BSDF'].inputs; i_['Emission Strength'].default_value=EM0[n]*k_
    g=g*.45
    for i,w in enumerate(WFA): w.set(FA,t,min(1.05,sp*(1-.03*i)),fl*(1-.2*i)+.10*(.3+sp)*sin(t*beat-i*.65),lag+.12*cos(t*beat-i*.65),g,e)
    for w in WFA[pairs:]: w.o.hide_render=True
    if hide: [setattr(c,'hide_render',True) for c in FA.children]
    return FA
EM0={n:bpy.data.materials[n].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value for n in('fa_emblem','fa_halo','fa_rune')}
# ================================================================ signs, beams, swords, angels by the thousand
_sl=lambda n,f,c,e=2.2:Seal(n,sg+f,c,e)
FRA=[_sl('SFormA%d'%k,'form%d.png'%k,AC[k]) for k in range(7)]; FRB_=[_sl('SFormB%d'%k,'form%d.png'%k,AC[k],2.0) for k in range(7)]; GRD=[_sl('SGrand%d'%i,'grand.png',(1,.56,.14),1.9) for i in(0,1)]; FSI=[_sl('SFirst%d'%i,'first.png',(1,.66,.22),2.3) for i in range(4)]
[setm(q.m,col=(1,.40,.04),core=(1,.66,.20),e=1.25) for q in(*FSI,*GRD,FRA[0],FRB_[0],FRA[4],FRB_[4])]; [setm(q.m,core=tuple(.62*c+.38 for c in AC[k]),e=2.8) for S__ in(FRA,FRB_) for k,q in enumerate(S__) if k not in(0,4)]   # gold all the way through: a white heart would only look white
BM7=[Solid('Beam7_%d'%k,'tube',AC[k],tuple(min(1,.45+.6*q) for q in AC[k]),2.5) for k in range(7)]; OB7=[Solid('Orb7_%d'%k,'orb',AC[k],(1,1,1),2.5) for k in range(7)]; RI7=[Solid('Ring7_%d'%k,'ring',AC[k],(1,1,1),2.1) for k in range(7)]
DBL=Solid('OrbNight','orb',(.20,.03,.55),(.002,.0,.006),1.1); NGT=[Solid('OrbNight%d'%i,'orb',(.34,.06,.9),(.004,.0,.012),1.2) for i in range(5)]
RBV=Ribbon('TrailBlue',12,34,(.10,.45,1),2.5,1,(.85,.95,1)); RVI=Ribbon('TrailViolet',12,34,(.50,.12,1),2.3,1,(.88,.72,1)); RWG=Ribbon('TrailWhiteGold',22,40,(1,.72,.30),2.6,1,(1,.97,.86)); RSV=Ribbon('TrailSilver',12,34,(.50,.72,1),2.2,1,(.95,.98,1))
MGO=Motes('MGold11',420,(1,.62,.16),5); MWH=Motes('MWhite11',300,(1,.90,.66),5); MBL=Motes('MBlue11',160,(.20,.55,1),6); MVI=Motes('MViolet11',160,(.55,.18,1),5); MFL=Motes('MFlow',260,(1,.72,.30),5)
FGO=Feathers(90,mat('fe_gold11',(1,.80,.42),.5,emit=.85),'FeathersGold'); FG1=Feathers(1,mat('fe_one',(1,.72,.28),.45,emit=.9),'FeatherOne')
CHG=Chains('ChainsGold11',8,40,mat('chain_gold11',(1,.58,.14),.24,metal=.95,emit=.28)); SGL=Shards('ShardsGold11',90,mat('sh_gold11',(1,.66,.22),.22,emit=1.5),False); SWH=Shards('ShardsMarble',80,mat('sh_marb11',(.90,.86,.80),.5),True); SVI=Shards('ShardsViolet',60,mat('sh_vio11',(.45,.14,1),.2,emit=1.6),False)
HXA=[Hex('HexA%d'%i) for i in range(3)]; DWG=Solid('DomeFirst','dome',(1,.70,.26),(1,.97,.86),1.7); OWG=Solid('OrbFirst','orb',(1,.66,.20),(1,.98,.90),2.2)
class Copies:   # one thing many times, each with its own place, direction, roll and size
    def __init__(s,name,M,n,shadow=False): s.b=np.array([tuple(v) for v in M.v],float); s.n=n; N=C.Mesh(); f=M.f[:]; mi=list(M.mi); mats=M.mats; k=len(s.b); N.v=[(0,0,0)]*(k*n); N.f=[[q+i*k for q in g] for i in range(n) for g in f]; s.o=_raw(name,N.v,N.f,mats,mi*n); s.o.visible_shadow=shadow; s.o.hide_render=True; FX.append(s.o)
    def set(s,p,d,sc=1.,roll=0.,up=(.12,.33,.93)):   # +z of the thing looks along d
        p=np.asarray(p,float).reshape(-1,3); n=len(p); d=np.broadcast_to(np.asarray(d,float),p.shape); d=d/(np.linalg.norm(d,axis=1,keepdims=True)+1e-9); a=np.cross(np.broadcast_to(np.asarray(up,float),p.shape),d); a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9; b=np.cross(d,a); r=np.broadcast_to(roll,(n,)); c_,s_=np.cos(r)[:,None],np.sin(r)[:,None]; a,b=a*c_+b*s_,b*c_-a*s_; k=np.broadcast_to(sc,(n,)); B=s.b; o=np.zeros((s.n,len(B),3)); o[:,:,2]=-500; o[:n]=p[:,None]+(a[:,None]*B[None,:,0:1]+b[:,None]*B[None,:,1:2]+d[:,None]*B[None,:,2:3])*k[:,None,None]; s.o.data.vertices.foreach_set('co',o.ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False
def _raw(name,v,f,mats,mi):
    me_=bpy.data.meshes.new(name); me_.from_pydata(v,[],f); [me_.materials.append(m) for m in mats]; me_.polygons.foreach_set('material_index',np.asarray(mi,np.int32)); me_.update(); o=bpy.data.objects.new(name,me_); SC.collection.objects.link(o); return o
def _sw(): M=C.Mesh(); _hilt(M,.62,mat('sw_gold',(1,.64,.18),.22,metal=.95),mat('sw_dark',(.10,.12,.22),.5),GM()); _blade(M,.4,6.4,.40,.09,mat('sw11',(1,.84,.50),.16,metal=.6,emit=.9),GM(),0); return M
def _lb(col,n): M=C.Mesh(); m=mat(n,col,.2,emit=1.9); m2=mat(n+'c',(1,1,1),.2,emit=2.6); M.add([(0,0,4.),(.42,0,0),(0,.10,0),(-.42,0,0),(0,-.10,0),(0,0,-1.5)],[[0,1,2],[0,2,3],[0,3,4],[0,4,1],[5,2,1],[5,3,2],[5,4,3],[5,1,4]],m,'x'); M.add([(0,0,3.3),(.16,0,0),(0,.13,0),(-.16,0,0),(0,-.13,0),(0,0,-1.)],[[0,1,2],[0,2,3],[0,3,4],[0,4,1],[5,2,1],[5,3,2],[5,4,3],[5,1,4]],m2,'x'); return M
SWS=Copies('SwordsOfHeaven',_sw(),16); LBS=Copies('BladesOfLight',_lb((1,.88,.55),'lbl11'),20)
class Flock:   # angels, by the thousand. a body, two wings that beat, and a speck of light where the head is
    def __init__(s,name,n,a,b):
        q=np.random.default_rng(n); s.n=n; s.u=q.random((n,8)); s.b=np.array([(0,0,.9),(.22,0,.2),(0,.16,.2),(-.22,0,.2),(0,-.16,.2),(0,0,-1.1),(.1,.05,.45),(2.3,.35,.9),(2.0,.35,-.35),(.1,.05,-.2),(-.1,.05,.45),(-2.3,.35,.9),(-2.0,.35,-.35),(-.1,.05,-.2)]); f=[[0,1,2],[0,2,3],[0,3,4],[0,4,1],[5,2,1],[5,3,2],[5,4,3],[5,1,4],[6,7,8,9],[10,13,12,11]]
        s.o=_raw(name,[(0,0,0)]*(14*n),[[i*14+k for k in g] for i in range(n) for g in f],[mat(name+'_b',a,.5,emit=.30),mat(name+'_w',b,.6,emit=.38)],([0]*8+[1]*2)*n); s.o.visible_shadow=False; s.o.hide_render=True; FX.append(s.o)
    def set(s,t,p,d,sc=1.,beat=7.,lay=.55):   # p places, d where they fly to, lay: how far they lean into it
        p=np.asarray(p,float); n=len(p); d=np.broadcast_to(np.asarray(d,float),p.shape); h=np.arctan2(d[:,0],-d[:,1]); w=np.sin(t*beat*(.8+.4*s.u[:n,0])+s.u[:n,1]*6.28)*.75; B=np.repeat(s.b[None],n,0); tip=np.abs(B[:,:,0])>1.; r=np.abs(B[:,:,0]); B[:,:,2]=np.where(tip,B[:,:,2]+r*np.sin(w)[:,None]*.8,B[:,:,2]); B[:,:,0]=np.where(tip,B[:,:,0]*np.cos(w*.8)[:,None],B[:,:,0]); c_,s_=cos(lay),sin(lay); y,z=B[:,:,1]*c_-B[:,:,2]*s_,B[:,:,1]*s_+B[:,:,2]*c_; x=B[:,:,0]; ch,sh_=np.cos(h)[:,None],np.sin(h)[:,None]
        k=np.broadcast_to(sc,(n,))[:,None]; o=np.zeros((s.n,14,3)); o[:,:,2]=-900; o[:n]=np.stack([x*ch-y*sh_,x*sh_+y*ch,z],2)*k[...,None]+p[:,None]; s.o.data.vertices.foreach_set('co',o.ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False
    def city(s,t,k=1.,n=None,near=0.):   # roads in the air between the towers, circles round the spires, and some who just enjoy it
        n=n or s.n; u=s.u[:n]; i=np.arange(n); a=i%3; z=np.zeros((n,3)); d=np.zeros((n,3)); q=(u[:,2]+t*(.010+.012*u[:,3]))%1; ln=(i//3)%6; x0=np.array([-150,-70,-20,40,95,170])[ln]; z0=np.array([40,70,24,55,90,30])[ln]; yy=-60+760*q; sg_=np.where(ln%2,1,-1); yy=np.where(sg_>0,yy,640-yy); ph_=yy*.010+ln; z[:]=np.stack([x0+36*np.sin(ph_)+(u[:,4]-.5)*18,yy,z0+12*np.sin(ph_*1.7)+(u[:,5]-.5)*12],1); d[:]=np.stack([.36*np.cos(ph_)*sg_,sg_*1.,0*q],1)
        c=np.array([(0,620,110),(-110,170,30),(120,210,50),(-60,330,40),(70,110,26)])[(i//5)%5]; R_=18+70*u[:,4]; w=u[:,2]*6.28+t*(.12+.25*u[:,3])*np.where(i%2,1,-1); cz=np.stack([c[:,0]+np.cos(w)*R_,c[:,1]+np.sin(w)*R_,c[:,2]+(u[:,5]-.3)*60],1); cd=np.stack([-np.sin(w),np.cos(w),0*w],1)*np.where(i%2,1,-1)[:,None]; m=(a==1)[:,None]; z=np.where(m,cz,z); d=np.where(m,cd,d); g=np.stack([(u[:,2]-.5)*560+14*np.sin(t*.6+u[:,3]*9),40+600*u[:,4]+14*np.cos(t*.5+u[:,5]*9),6+150*u[:,6]**1.6+5*np.sin(t*.8+u[:,7]*9)],1); gd=np.stack([np.cos(t*.6+u[:,3]*9),-np.sin(t*.5+u[:,5]*9),0*w],1); m=(a==2)[:,None]; z=np.where(m,g,z); d=np.where(m,gd,d)
        s.set(t,z,d,1.05*(.8+.5*u[:,7])*k)
    def host(s,t,k=1.,c=(0,0,0),r0=70.,r1=330.,push=0.):   # an army in the air: ranks on circles round the place where it happens
        n=s.n; u=s.u; i=np.arange(n); ring=i%9; w=2*pi*(i//9)/(n/9)+ring*.3+t*.02*np.where(ring%2,1,-1); R_=r0+(r1-r0)*ring/8+(u[:,2]-.5)*10+push*(30+40*u[:,3]); z=10+ring*13+(u[:,4]-.5)*10+6*np.sin(w*5+ring)+push*12*u[:,5]; p=np.stack([c[0]+np.cos(w)*R_,c[1]+np.sin(w)*R_,c[2]+z],1); s.set(t,p,np.stack([-np.cos(w),-np.sin(w),0*w],1),1.5*(.8+.4*u[:,6])*k,6.,.1+.9*push)
FLK=Flock('Angels',1500,(1,.92,.74),(1,.96,.90))
class Snap:   # a body turned to light: takes the shape somebody has right now
    def __init__(s,name,rig,col,e=1.6): s.r=rig; o=rig.children[0]; me_=o.data.copy(); me_.shape_keys and None; q=bpy.data.objects.new(name,bpy.data.meshes.new(name)); m=energy(name,lambda:((_facing(.35)*.85+.10)*_val('al',1.),_rgb('col',col),_val('e',e))); n=len(o.data.vertices); q.data.from_pydata([tuple(v.co) for v in o.data.vertices],[],[list(p.vertices) for p in o.data.polygons]); q.data.materials.append(m); bpy.data.meshes.remove(me_); SC.collection.objects.link(q); q.visible_shadow=False; q.hide_render=True; FX.append(q); s.o=q; s.m=m; s.n=n
    def verts(s): o=s.r.children[0]; e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me_=e.to_mesh(); k=len(me_.vertices); v=np.empty(k*3,np.float32); me_.vertices.foreach_get('co',v); e.to_mesh_clear(); M=np.array(o.matrix_world); return v.reshape(-1,3)@M[:3,:3].T+M[:3,3]
    def take(s,al=.6,off=(0,0,0)): v=s.verts()+np.array(off); s.o.data.vertices.foreach_set('co',v[:s.n].ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=al<=.01; setm(s.m,al=al)
SNV=[Snap('GhostVal%d'%i,VA,AC[2],1.3) for i in range(3)]; SNF=Snap('GhostFirst',FA,(1,.66,.22),2.0)
class Dust:   # somebody, as the light he was made of. every mote starts on his skin
    def __init__(s,name,n,col,e=5): s.M=Motes(name,n,col,e); s.n=n
    def set(s,t,q,P_,wind=(0,0,1.),size=.05,spread=1.,keep=0.,cen=None):   # q: seconds since he let go; P_: where his skin is
        u=s.M.u; i=(u[:,0]*len(P_)).astype(int)%len(P_); p=P_[i]; c=p.mean(0) if cen is None else np.array(cen); lz=(p[:,2]-p[:,2].min())/(np.ptp(p[:,2])+1e-6); w=np.clip(q-(1-lz)*.9*(1-keep)-u[:,1]*.5,0,None); d=p-c; d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-6; r=(1-np.exp(-w*.9))*(2.2+5.*u[:,2])*spread; sw=np.stack([np.sin(w*1.7+p[:,2]*.6+u[:,3]*6.3),np.cos(w*1.5+p[:,2]*.7+u[:,4]*6.3),.6*np.sin(w*1.3+u[:,5]*6.3)],1)*np.minimum(1,w*1.2)[:,None]*(.5+w*.45)[:,None]
        s.M.set(p+d*r[:,None]+np.array(wind)[None]*(w**1.25)[:,None]*(.6+.9*u[:,3])[:,None]+sw,size*(.45+u[:,5])*np.clip(1.25-w*.10,.35,1)*(1+.5*np.sin(t*9+u[:,4]*40)))
DUS=[Dust('DustA',3200,(1,.60,.14),4.2),Dust('DustB',2200,(1,.90,.62),4.6)]
# the sign that is in no book: gold, violet, and a black that is darker than the room
def _anc():
    def fn(): x,y,_=_attr('uv'); t=_val('t'); k=_val('k',1.); r_=((x-.5)*(x-.5)+(y-.5)*(y-.5))**.5*2; n=_noise(_v(x*5,y*5,t*.25),1.6,5,1.2); n2=_noise(_v(x*13,y*13-t*.5,t*.2),1.3,3); g,d,v=_img('ancient.png',_v(x+(n-.5)*.018,y+(n-.5)*.018,0)); g=g.step(.25,.6); v=v.step(.25,.6); on=(k*1.5-r_+(n-.5)*.5).step(0,.15); hot=(n2*1.1).step(.45,.75); a=(d.step(.3,.7)*.96).op('MAXIMUM',(g).op('MAXIMUM',v)); return (a*on*_val('al',1.)).op('MINIMUM',1.),_mixc(v,_mixc(g,_rgb('b',(.002,.0,.004)),_mixc(hot,_rgb('g1',(1,.42,.05)),_rgb('g2',(1,.90,.58)))),_mixc(hot,_rgb('v1',(.26,.03,.95)),_rgb('v2',(.80,.60,1)))),(g.op('MAXIMUM',v)*(.9+hot*1.3)+.02)*_val('e',1.2)
    return energy('anc11',fn)
from world4 import _noise as _n_; from world11 import _img
ANCM=_anc(); M=C.Mesh(); M.add([(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[[0,1,2,3]],ANCM,'x'); ANC=fxo(M,'AncientSign'); attr(ANC,'uv',[(0,0,0),(1,0,0),(1,1,0),(0,1,0)]); ANC.rotation_mode='XYZ'; ANCM2=ANCM.copy(); ANC2=ANC.copy(); ANC2.data=ANC.data.copy(); ANC2.data.materials[0]=ANCM2; SC.collection.objects.link(ANC2); FX.append(ANC2)
def ancient(t,p,r,spin=0.,k=1.,al=1.,e=1.2,yaw=0.,i=0,tilt=0.): o,m=((ANC,ANCM),(ANC2,ANCM2))[i]; o.hide_render=al<=.01; o.location=p; o.scale=(r,)*3; o.rotation_euler=(RZ(yaw)@RX(tilt)@RY(spin)).to_euler(); setm(m,t=t,k=k,al=al,e=e)
# ================================================================ places
def heav_(t,a='eden',b=None,k=0,wind=1.,flock=1.,n=None,rise=0.,shake=0.):
    show('heaven'); mood(t,a,b,k); setm(MV['fallw'],t=t); [setm(MV['fallw'],**{q:c for q,c in(('a',(1,.60,.18)),('b',(1,.92,.70))) if q in MV['fallw'].node_tree.nodes})]
    for l,am in((MV['isles'],.5),(MV['h6'],.5),(MV['h11'],.35)):
        for o,z,i in l: o.location.z=z+am*sin(t*.35*wind+i*1.9)+shake*2.2*sin(t*3.1+i*2.); o.rotation_euler.x=shake*.05*sin(t*2.3+i)
    [setattr(o,'rotation_euler',(.10*sin(t*.3+i),.08*cos(t*.27+i*2),t*(.10+.05*i)*(-1)**i)) for i,o in enumerate(MV['hring'])]; flock and FLK.city(t,flock,n)
def lib_(t,a='libr',b=None,k=0,night=.6,door=0.,shaft=1.):
    show('library'); mood(t,a,b,k); setm(MV['lshaft'],t=t,al=shaft); setm(MV['night'],k=night); [setattr(o,'rotation_euler',(0,0,s*-1.45*door)) for o,s in MV['ldoor']]
    for q in MV['lbook']: _book(t,q)
def _book(t,q): o,i=q; p=V(((3.5+6.*((i*.618)%1))*(1 if i%2 else -1),-36+3.3*i,5.5+15*((i*.37)%1))); o.location=p+V((1.6*sin(t*.35+i*1.3),2.2*cos(t*.27+i),.7*sin(t*.6+i*2.1))); o.rotation_euler=(.25*sin(t*.5+i),.25*cos(t*.43+i*1.7),i*1.1+t*.16)
def conc_(t,a='conc',b=None,k=0,lit=.25,shake=0.,shaft=1.,signs=0.,each=None):
    show('council'); mood(t,a,b,k); setm(MV['cin'],lit=lit,t=t); setm(MV['cshaft'],t=t,al=shaft)
    for k_ in range(7):   # the signs on their stones wake
        s=(each[k_] if each else signs)
        if s>.02: a_=SEAT7[k_]; FRB_[k_].set(t,(cos(a_)*20.1,sin(a_)*20.1,14.5),2.5,t*.3*(1 if k_%2 else -1),1.3,s,face=a_-pi/2+pi if 0 else a_-pi/2)
    if shake: [setattr(o,'location',V(o.location)+V((shake*.12*sin(t*51+i*2),shake*.10*sin(t*46+i),0))) for i,o in enumerate(MV['ccol'])]
def war_(t,a='warg',b=None,k=0,sw=.6,bend=0.,gold=0.,eye=.0,eye2=.0,fl=0.,lit=.3,cl=.45,tow=0.,push=0.,host=1.,e=1.,riv=1.):
    """tow: seconds since the towers began to fall; push: how hard the wave has hit the islands, the clouds and the armies"""
    show('war'); mood(t,a,b,k); setm(MV['wsky'],t=t,sw=sw,bend=bend,gold=gold,eye=eye,eye2=eye2,fl=fl,e=e); setm(MV['win'],lit=lit,t=t); setm(MV['wriv'],t=t,al=.9*riv); setm(MV['wcloud'],k=cl); stage.bg.inputs[1].default_value*=1+1.1*fl
    for o,p,i,a0 in MV['wisl']: p=V(p); d=V((p.x,p.y,0)).normalized(); o.location=p+d*push*(14+6*(i%3))+V((0,0,1.5*sin(t*.3+i)+push*5*sin(i*2.1))); o.rotation_euler=(push*.16*sin(i*1.7+1),push*.16*cos(i*2.3),a0+.01*t)
    for o,i,ax,p in MV['wtow']: q=max(0,t-tow-i*.5) if tow else 0; w=min(1.5,.030*q*q*3); o.location=V(p)-V((0,0,2.2*q*q*.6)); o.rotation_euler=(.25*w*ax,w*ax,i)
    host and FLK.host(t,host,push=push)
def void_(t,a='void',b=None,k=0,wave=-9.,wd=(0,1,0),open_=0.,gold=.1,body=1.,riv=1.,spin=1.,e=1.):
    show('first'); mood(t,a,b,k); setm(MV['fsky'],t=t,wave=wave,wx=wd[0],wy=wd[1],wz=wd[2],e=e); setm(MV['friv'],t=t,al=riv); setm(MV['fstone'],k=1.); setm(MV['gbody'],gold=gold,e=body,t=t); setm(MV['fhalo'],t=t,al=.9*body,gold=gold); setm(MV['eyem'],open=open_,t=t,e=1.25); MV['eyeo'].hide_render=open_<=.012; [setm(m,t=t*spin) for o,m,i in MV['gal']]
    for o,p,i in MV['fstr']: o.location=V(p)+V((0,0,3*sin(t*.22+i*1.7))); o.rotation_euler=(.10*sin(t*.11+i),.25*sin(t*.07+i*2)+.04*t*(1 if i%2 else -1),i*1.3+.03*t)
def relic(t,k=0.):   # k: how awake it is
    c,*r=MV['relic']; c.location=RELIC+V((0,0,.12*sin(t*1.3))); c.rotation_euler=(0,0,t*(.5+5*k)); c.scale=(1+.25*k,)*3
    for i,o in enumerate(r): o.location=c.location; o.rotation_euler=(.9*sin(i*2+t*.3)+t*k*(1+i),.6*cos(i+t*.27)+t*(.4+2.5*k)*(1 if i%2 else -1),t*.3*i); o.scale=(1+.7*k,)*3
    d2('glow',c.location,r=3.2+5*k,k=.5+.5*k,col=(1,.62,.18)); d2('flare',c.location,r=1.4+3*k,k=.35+.5*k,col=G_)
def hallp(t,a='king9',b=None,k=0,rel=0.,**q): hall_10(t,a,b,k,**{**dict(lit=.9,lr=90,near=44.),**q}); relic(t,rel)
# ================================================================ powers
def halo_(t,p,r,k=1.,n=3,yaw=0.,col=None,S_=None):   # rings of writing, one behind the other, each turning its own way
    for i in range(n): (S_ or FSI)[i].set(t,V(p)+V((sin(yaw)*-.6*i,cos(yaw)*.6*i,0)),r*(1+.42*i),t*(.25-.11*i)*(1 if i%2 else -1),1.5*k,k*(1-.18*i),face=yaw)
def wrings(t,c,r=4.2,h=3.,k=1.,w=.09,sp=1.,R_=None,n=3,tilt=.5):   # bands of light that go round him like planets
    R_=R_ or RWG; s=np.linspace(0,1.55*pi,R_.m_); R_.set([[(c[0]+cos(a+t*(1.3+.3*i)*sp+i*2)*r*(1+.14*i),c[1]+sin(a+t*(1.3+.3*i)*sp+i*2)*r*(1+.14*i)*cos(tilt*(i-1)),c[2]+h+sin(a+t*(1.3+.3*i)*sp+i*2)*r*sin(tilt*(i-1)*1.3)) for a in s] for i in range(n)],w*k*(np.sin(np.linspace(.02,pi-.02,R_.m_))**.7)[None],t=t)
def gbolts(t,a,b,n=2,w=.10,seed=0): bolts(t,a,b,(1,.78,.30),n,w,seed)
def swords(t,p,r,k=1.,n=12,yaw=0.,sc=.42,aim=None,spin=.22):   # swords of light hanging behind him like the hours of a clock
    q=np.arange(n)*2*pi/n+t*spin; a=np.cos(q)*r*k; b=np.sin(q)*r*k; c=V(p); P_=np.stack([c.x+a*cos(yaw),c.y+a*sin(yaw)+.3*np.sin(t*2+q*3),c.z+b],1); D=np.stack([np.cos(q)*cos(yaw),np.cos(q)*sin(yaw),np.sin(q)],1) if aim is None else np.array(aim)-P_; SWS.set(P_,D,sc*min(1,k*1.2),q); d2('glow',c,r=r*1.5,k=.22*k,col=(1,.74,.28))
def storm7(t,c,k=1.,h=9.,r=4.,n=6):   # wind you can see, and what runs through it
    s=np.linspace(0,1,34); RBV.set([[(c[0]+cos(i*1.05+x*5+t*4.2)*(r*(.7+.8*x)),c[1]+sin(i*1.05+x*5+t*4.2)*(r*(.7+.8*x)),c[2]+.2+h*x) for x in s] for i in range(8)],.16*k*(np.sin(pi*np.clip(s,.02,.98))**.6)[None],t=t); arcs(t,c,r*.9,h*.8,(.35,.68,1),int(n*k+.5),.07,7); RI7[5].set(t,(c[0],c[1],c[2]+.3),r*(1.5+.2*sin(t*7)),.8*k)
def portal7(t,p,r,k=1.,yaw=0.):   # a hole with a violet rim. things near it bend
    FRA[6].set(t,V(p),r*1.5*k,t*.6,1.5,k,face=yaw); DBL.set(t*1.4,p,r*.72*k,min(1,k*1.4)); d2('warp',p,kind='swirl',r=r*2.0*k,k=.9*k); d2('glow',p,r=r*2.2,k=.45*k,col=(.45,.12,1))
    s=np.linspace(0,1,34); RVI.set([[(p[0]+(cos(i*.9+x*5-t*3.)*(r*(2.6-1.9*x)))*cos(yaw),p[1]+(cos(i*.9+x*5-t*3.)*(r*(2.6-1.9*x)))*sin(yaw)-.1*i+.3,p[2]+sin(i*.9+x*5-t*3.)*(r*(2.6-1.9*x))) for x in s] for i in range(7)],.11*k*(np.sin(pi*np.clip(s,.02,.98))**.6)[None],t=t)
def rifts(t,p,r,k=1.,n=5,seed=0):   # the air, broken like a window
    d2('crackring',p,r=r*k,k=k,col=(.62,.28,1)); g=random.Random(seed+5); [d2('bolt',p,(p[0]+cos(a)*r*1.1*k,p[1],p[2]+sin(a)*r*1.1*k),w=.16*k,col=(.66,.30,1),seed=seed*7+i,j=.10) for i,a in enumerate(g.uniform(0,6.28) for _ in range(n))]
def orbs7(t,c,r=4.,k=1.,h=4.): [o.set(t*1.3+i,(c[0]+cos(t*.8+i*1.257)*r,c[1]+sin(t*.8+i*1.257)*r,c[2]+h+.8*sin(t*1.3+i*2)),(.42+.12*(i%3))*k,min(1,k*1.5)) for i,o in enumerate(NGT)]
def chains7(t,c,k=1.,r=5.,h=11.,tgt=None,show_=1.,sway_=1.,size=.30):   # out of seals in the floor and the air, towards whoever has been judged
    L=[]; n=CHG.n
    for i in range(CHG.k):
        a=i*2*pi/CHG.k+.2; p0=V((c[0]+cos(a)*r,c[1]+sin(a)*r,c[2]+(.1 if i%2 else h))); p1=V(tgt) if tgt is not None else V((c[0]+cos(a+1.6)*r*1.05,c[1]+sin(a+1.6)*r*1.05,c[2]+h*(.9 if i%2 else .2))); m=(p0+p1)/2+V((sin(t*1.1+i)*1.3*sway_,cos(t*.9+i)*1.3*sway_,1.2*sin(i*2+t*.7)*sway_-(0 if tgt is not None else 0))); L.append([tuple((1-x)**2*p0+2*x*(1-x)*m+x*x*p1) for x in np.linspace(0,1,n)])
    CHG.set(L,size*min(1,k*1.5),show_)
def clock7(t,p,r,k=1.,yaw=0.,spin=1.,flat=False): FRA[2].set(t,p,r,(-(t*2.)//1)*.1047*spin-.1047*spin*ez(0,.16,(t*2.)%1),1.5,k,face=yaw,flat=flat); d2('warp',p,kind='ring',r=r*(.5+.9*((t*.7)%1)),k=.35*k*(1-(t*.7)%1))
def pw(j,t,k=1.,big=1.,sky=False):   # what rises round each of them when he calls it. j: who, k: how much
    r=SEVEN[j]; p=r.location; c=(p.x,p.y,p.z); s=r.scale[0]; y=r.rotation_euler.z; bk=V((-sin(y),cos(y),0)); ch=V(c)+V((0,0,3.3*s)); FRA[j].set(t,V(c)+V((0,0,.10)),4.6*big*ez(0,1,k),t*.5*(1 if j%2 else -1),1.5,min(1,k*1.2),flat=True) if j not in(2,6) else None; col=AC[j]; d2('glow',ch,r=7.*big,k=.30*k,col=col)
    if j==0: SEV[0].set(t,ch+bk*2.4+V((0,0,1.5)),5.0*big*k,t*.18,1.5,.9*k,face=y); swords(t,ch+bk*1.7+V((0,0,1.2)),5.4*big,k,12,y); BG.set(t,(c[0],c[1],c[2]-.5),(1.5*big,1.5*big,46),.42*k); MGO.rise(t,c,5.*big,11,.045,.42,k)
    elif j==1: RF3.body(t,(c[0],c[1],c[2]+.1),3.4*big,4.6*big,k,46); RR[0].set(t,(c[0],c[1],c[2]+.25),5.2*big*(.8+.2*sin(t*6)),.9*k); RR[1].set(t*1.3,(c[0],c[1],c[2]+3.4),3.6*big,.55*k,(.45*sin(t*1.4),.4,t)); rarcs(t,c,2.6*big,7,int(5*k),.08); d2('warp',ch,kind='heat',r=6*big,k=.5*k)
    elif j==2: clock7(t,ch+bk*2.2+V((0,0,1.)),5.2*big*k,k,y); FRB_[2].set(t,V(c)+V((0,0,.10)),4.9*big*k,-t*.4,1.5,k,flat=True); s_=np.linspace(0,1,34); RSV.set([[(c[0]+cos(i*1.57+x*4-t*1.4)*(3.*big),c[1]+sin(i*1.57+x*4-t*1.4)*(3.*big),c[2]+1+5.5*x+i*.3) for x in s_] for i in range(4)],.08*k*(np.sin(pi*np.clip(s_,.02,.98))**.6)[None],t=t); MBL.rise(t,c,4,9,.04,-.18,.8*k)
    elif j==3: n=LBS.n; i=np.arange(n); a=i*2*pi/n*2+t*.55; R_=np.where(i<n//2,3.6,5.2)*big*k; P_=np.stack([c[0]+np.cos(a)*R_,c[1]+np.sin(a)*R_*.9,c[2]+np.where(i<n//2,5.6,3.2)*1.+.35*np.sin(t*2+i)],1); LBS.set(P_,np.stack([.25*np.cos(a),.25*np.sin(a),0*a+1],1),.50*big*min(1,k*1.2),a); d2('rays',ch+V((0,0,1)),r=15*big,k=.30*k,col=(1,.94,.74)); MWH.rise(t,c,5*big,10,.05,.35,k); DWG.set(t*.6,c,(5.6*big,5.6*big,8.0*big),.16*k)
    elif j==4: chains7(t,c,k,4.6*big,10.5,show_=ez(0,1,k)); FRB_[4].set(t,V(c)+V((0,0,10.6)),4.2*big*k,-t*.4,1.5,.9*k,flat=True); [d2('flare',(c[0]+cos(a)*4.6,c[1]+sin(a)*4.6,c[2]+.3),r=.8,k=.5*k,col=(1,.62,.12)) for a in np.arange(4)*pi/2+.2]
    elif j==5: storm7(t,c,k,10,3.8*big,7); f=math.exp(-((t*1.7)%1)*5); [d2('bolt',(c[0]+5*sin(i*2.1+int(t*9)),c[1]+3,c[2]+34),tuple(fist(r,'RL'[i%2])),w=.24*k*(.5+f),col=(.34,.68,1),seed=i+int(t*18)*5,j=.12) for i in range(2)]; d2('glow',V(c)+V((0,0,16)),r=16,k=.35*f*k,col=(.25,.55,1)); MBL.rise(t,c,5,9,.045,.8,k)
    elif j==6: portal7(t,ch+bk*2.6+V((0,0,1.2)),3.6*big,k,y); orbs7(t,c,4.2*big,k,3.4); rifts(t,ch+bk*2.3+V((3.5,0,3.)),3.,.6*k,4,int(t*3)); MVI.rise(t,c,5,8,.05,.25,k)
def pw_glow(j,t,k=1.): r=SEVEN[j]; p=r.location; d2('glow',(p.x,p.y,p.z+4.5),r=8.5,k=.42*k,col=AC[j]); d2('flare',(p.x,p.y,p.z+5),r=3*k,k=.4*k,col=AC[j])   # from far away
def firstpower(t,k=1.,big=1.,arcs_=4,mot=1.,seal=1.):   # his own. nobody else's looks like it: white before it is gold, feathers instead of sparks, and everything turns round him
    p=FA.location; c=(p.x,p.y,p.z); s=FA.scale[0]; y=FA.rotation_euler.z; bk=V((-sin(y),cos(y),0)); ch=V(c)+V((0,0,3.3*s)); seal and FSI[0].set(t,V(c)+V((0,0,.09)),6.4*big*k*seal,t*.35,1.5,min(1,k),flat=True); seal and FSI[1].set(t,V(c)+V((0,0,.07)),10.5*big*k*seal,-t*.2,1.5,.6*min(1,k),flat=True)
    wrings(t,c,4.6*big,3.6*s/1.45,k,.10,1.4,n=6,tilt=.42); arcs(t,c,2.2,8.,(1,.90,.58),int(arcs_*k+.5),.06); MWH.rise(t,c,6*big,12,.05,.5,k*mot); MGO.rise(t,c,9*big,14,.045,.35,k*mot); FGO.drift(t,c,8*big,13,.42,-1.7,min(1,k)); d2('glow',ch,r=10*big,k=.20*k,col=(1,.78,.40)); return ch
def wheel(t,p,r,k=1.,yaw=0.,big=True):   # the circle behind him
    FSI[2].set(t,p,r*ez(0,1,k),t*.16,1.5,min(1,k),face=yaw); FSI[3].set(t,V(p)+V((-sin(yaw)*-1.,cos(yaw)*1.,0)),r*1.5*ez(0,1,k),-t*.10,1.5,.6*min(1,k),face=yaw); d2('glow',p,r=r*1.3,k=.22*k,col=(1,.72,.30))
def skyseals(t,z=64.,R_=60.,r=24.,k=1.,each=None,c=(0,0),S_=None,tilt=True):   # seven signs in the sky, each as wide as a street is long
    for j in range(7):
        q=each[j] if each else k
        if q>.01: a=SEAT7[j]+.0; (S_ or FRB_)[j].set(t,(c[0]+cos(a)*R_,c[1]+sin(a)*R_,z),r*(.3+.7*ez(0,1,q)),t*.22*(1 if j%2 else -1),1.5*q,min(1,q*1.3),flat=True); d2('glow',(c[0]+cos(a)*R_,c[1]+sin(a)*R_,z),r=r*1.25,k=.20*q,col=AC[j])
def beam(j,t,a,b,w=.9,al=1.,S_=None):   # from a to b
    a,b=V(a),V(b); d=b-a; L=d.length; e=d.to_track_quat('Z','Y').to_euler(); (S_ or BM7)[j].set(t,a,(w*(1+.10*sin(t*41+j)),w*(1+.10*sin(t*41+j)),L),al,e); d2('glow',a,r=w*4.2,k=.36*al,col=AC[j]); d2('flare',b,r=w*3.,k=.30*al,col=AC[j])
def seven_attack(t,tgt,src,k=1.,w=.9,each=None):   # every one of them with what is his. src(j): where it leaves the hand
    T_=V(tgt)
    for j in range(7):
        q=each[j] if each else k
        if q<=.01: continue
        p=V(src(j)); d=T_-p; e_=p+d*ez(0,1,q); beam(j,t,p,e_,w*(1. if j in(0,3) else .62),min(1,q*2)*.95); OB7[j].set(t,p,w*1.5*(1+.15*sin(t*23+j)),min(1,q*2)); s=d.cross(V((0,0,1))).normalized(); up=s.cross(d.normalized()); x=np.linspace(0,1,34)*ez(0,1,q)
        if j==1: RT.set([[tuple(p+d*a+(s*cos(a*16-t*11+i*1.26)+up*sin(a*16-t*11+i*1.26))*w*1.5) for a in x] for i in range(5)],.20*w*np.ones(34)[None],t=t)
        if j==5: [d2('bolt',p,e_,w=.20*w,col=(.35,.68,1),seed=i+int(t*20)*9,j=.10) for i in range(3)]
        if j==6: [NGT[i].set(t*2,p+d*(((t*1.1+i*.2)%1)*ez(0,1,q))+up*sin(t*5+i)*w,w*.9,1.) for i in range(5)]
        if j==2: RSV.set([[tuple(p+d*a+(s*cos(a*9+t*7+i*2.1)+up*sin(a*9+t*7+i*2.1))*w*1.8) for a in x] for i in range(3)],.14*w*np.ones(34)[None],t=t)
        if j==3: n=LBS.n; u=(np.arange(n)/n+t*1.3)%1*ez(0,1,q); LBS.set([tuple(p+d*a+(s*sin(i*2.4)+up*cos(i*2.4))*w*1.3) for i,a in enumerate(u)],tuple(d),.34*w)
def barrier(t,c,R_=5.6,k=1.,th=-9.,brk=0.,hex_=True,al=1.):   # what he puts between himself and everybody he loves
    DWG.set(t,(c[0],c[1],c[2]),(R_,R_,R_*1.1),.62*k*al); DG.set(t*1.2,(c[0],c[1],c[2]),(R_*1.05,R_*1.05,R_*1.16),.40*k*al)
    if hex_: [h.set(t,(c[0],c[1],c[2]+R_*.30),i*2.094,R_*.985,k,(.4*sin(i*3),.5),th,brk,.85*al) for i,h in enumerate(HXA)]
    R2.set(t,(c[0],c[1],c[2]+.2),R_*1.25*(1+.03*sin(t*19)),.7*k*al); d2('warp',(c[0],c[1],c[2]+R_*.5),kind='ring',r=R_*1.5,k=.35*k*al); d2('glow',(c[0],c[1],c[2]+R_*.5),r=R_*2.2,k=.30*k*al,col=(1,.80,.42))
def feathers(t,c,r=9,h=12,size=.55,sp=1.,k=1.): FGO.drift(t,c,r,h,size,sp,k)
BKT=V((0,0,0))
