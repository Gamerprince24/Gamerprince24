"""FALLEN STAR, Episode 3: The First Archangel. Shot by shot. film8.py render OUT START END STEP [scale%] | film8.py times OUT t,t,t [scale%] | film8.py plan
Cast, effects and moods are Episode 2's own: the first part of film6.py is run here on the new places; shots8.py is the story."""
import os,sys; F_=os.path.dirname(os.path.abspath(__file__)); F6_=F_+'/../film6'; sys.path[:0]=[F_,F6_]
_s6=open(F6_+'/film6.py').read().split("exec(open(F_+'/shots6.py').read())")[0]
class _Any(dict):   # Episode 2's cues, which this story does not have
    def __missing__(s,k): return (1e6,1e6)
sys.path[:0]=[F_+'/../film5',F_+'/../film4']; import stage; stage.T=_Any(stage.T)
exec(compile(_s6.replace("'from world6 import *'","'from world8 import *'").replace("'build6()'","'build8()'"),'film6.py','exec'),globals()); import cast8
_b6=open(F6_+'/shots6.py').read()
def borrow6(*names):
    L=_b6.split('\n')
    for n in names:
        i=next(k for k,l in enumerate(L) if l.startswith(n)); j=i+1
        while j<len(L) and L[j].startswith(' '): j+=1
        exec(compile('\n'.join(L[i:j]),'shots6.py','exec'),globals())
borrow('SEAT=','def upright'); borrow6('def old','def stand_se','def kneeler','def opened','ZSM=','def walkfire'); GREAT_HIT=TREE_HIT=-100.; TREE_DOWN=-90.; HT.clear(); BEATS.clear()
def ap(m,k): a,b=stage.T[m]; return a+(b-a)*k   # a moment inside a beat, whatever length the beat was given
# ================================================================ who he used to be
_r,_mk=cast8.risen(); KM=cast(_r,1.); BOY=(KA,MK,GH); KA=KM; RIS=(KM,_mk,[_gh(i+5) for i in range(5)]); KA=BOY[0]
def wear(m):   # 0: the boy as he came. 1: dressed in what he remembers
    global KA,MK,GH
    KA,MK,GH=(BOY,RIS)[m]
def ghost(i,f,al): g,m=GH[i]; f(g); setm(m,al=al,al2=.16*al)
MA=cast(cast8.malachor(),1.62,1.2); MA['ax']=1.66; CH=stage.Chains('ChainsGold',6,34,mat('chain_gold',(.95,.56,.15),.26,metal=.95,emit=.10))
def statue():   # cut from the same face
    lt=oldmarble('st_light',(.93,.90,.85),(.80,.79,.80),(.46,.43,.39),(.88,.64,.30),.16,-.05); md=oldmarble('st_mid',(.70,.68,.67),(.56,.56,.60),(.34,.32,.30),(.86,.62,.28),.16,-.02); dk=mat('st_dark',(.20,.19,.20),.6); gd=mat('st_gold',(1,.64,.22),.24,metal=.94); hl=mat('st_halo',(1,.70,.28),.3,emit=1.6); ey_=mat('st_iris',(1,.52,.08),.3,emit=1.3); ew=mat('st_eyewhite',(.60,.58,.56),.6); x,y=STATUE; s=8.3; Z=9.7; R0=Matrix.Translation((x,y,Z))@Matrix.Scale(s,4)
    pose(KM,B(t=(-.03,0,0),h=(.10,0,0),l=(.62,-.16,-.1),r=(.62,-.16,.1),el=.62,er=.62,a=(.02,.07),b=(-.02,.07))); KM.location=(0,0,0); KM.rotation_euler=(0,0,0); KM.scale=(1,1,1); [setattr(c,'hide_render',False) for c in KM.children]
    k=KM.children[0].data.shape_keys
    if k: [setattr(q,'value',0) for q in k.key_blocks[1:]]
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); [w.set(KM,0.,.80,.10+.02*i,0,0,ruffle=.3) for i,w in enumerate(WDK)]; bpy.context.view_layer.update()
    def kind(m):
        n=m.name; p=m.node_tree.nodes.get('Principled BSDF') if m.node_tree else None
        if 'halo' in n: return hl
        if n.startswith(('iris','glint')): return ey_
        if n.startswith(('ring0','ink','brow')): return dk
        if n.startswith('eyewhite'): return ew
        if p is None or n.startswith(('aeron_mark','eye_lit')): return None
        c=p.inputs['Base Color'].default_value; g=c[0]*.3+c[1]*.55+c[2]*.15; q=p.inputs['Metallic'].default_value
        return gd if (q>.55 and g>.2) or p.inputs['Emission Strength'].default_value>1 else lt if g>.42 or 'skin' in n or 'hair' in n.lower() and g>.15 else dk if 'eye' in n else md
    out=[]
    for c in [*KM.children,*[w.o for w in WDK]]:
        if c.type!='MESH': continue
        me=bpy.data.meshes.new_from_object(c.evaluated_get(dg)); o=bpy.data.objects.new('Statue',me); SC.collection.objects.link(o); o.matrix_world=R0@c.matrix_world; ms=[kind(m) if c in KM.children[:] else lt for m in me.materials]; bad=[i for i,m in enumerate(ms) if m is None]
        for i,m in enumerate(ms): me.materials[i]=m or lt
        if bad:   # light that is not stone is left out
            import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.delete(b,geom=[f for f in b.faces if f.material_index in bad],context='FACES'); b.to_mesh(me); b.free()
        place('city',o); out.append(o)
    g=GSW.copy(); g.data=GSW.data.copy(); SC.collection.objects.link(g); g.name='StatueSword'; sc=.80; g.location=(x,y-s*1.32,Z+27*sc); g.rotation_euler=(pi,0,0); g.scale=(sc,)*3; g.hide_render=False; [g.data.materials.__setitem__(i,gd if 'gold' in m.name or 'gem' in m.name else md) for i,m in enumerate(g.data.materials)]; place('city',g); return out
MV['statue']=statue(); STH=V((STATUE[0],STATUE[1]-5,9.7+4.7*8.3))
# ================================================================ new things to throw
class Hex:   # his guard: a wall of light made of cells, each of which can ring, crack and fly off
    def __init__(s,name='HexGuard',R_=1.):
        P=[]; d=.235; 
        for j in range(-5,8):
            for i in range(-6,7):
                a=(i+.5*(j%2))*d*1.0; e=j*d*.866
                if abs(a)<1.25 and -.62<e<1.25 and (a/1.28)**2+((e-.25)/1.05)**2<1: P.append((a,e))
        s.c=np.array(P); n=len(P); s.n=n; q=np.linspace(0,2*pi,7)[:-1]+pi/6; s.q=q; M=C.Mesh(); [M.add([(cos(j)*(j>0)+j*0+9*c_,sin(j)*(j>0),0) for j in range(13)],[[0,1+i,1+(i+1)%6] for i in range(6)]+[[1+i,7+i,7+(i+1)%6,1+(i+1)%6] for i in range(6)],bpy.data.materials.get('hexm') or s.mat(),'x') for c_ in range(n)]; s.o=fxo(M,name); s.m=s.o.data.materials[0]; s.r=np.random.default_rng(3).random((n,4))
    def mat(s):
        def fn(): x,y,z=_attr('uv'); w=_noise(_v(x*4,y*4,_val('t')*1.6),2.,2); return ((x.step(.80,.92)*.9+.10+y*.55+w*.10)*_val('al',1.)*z).op('MINIMUM',.96),_mixc((x*.55+y*.8).step(.55,1.05),_rgb('col',(1,.50,.07)),_rgb('core',(1,.95,.76))),(1.+y*2.4)*_val('e',1.9)
        m=energy('hexm',fn); return m
    def set(s,t,c,yaw,R_,op=1.,h=(0,.2),th=-9,brk=0.,al=1.):   # op: grown from the middle, h: where it is struck, th: when, brk: 0..1 flying apart
        a,e=s.c.T; g=np.hypot(a,(e-.2)*1.0); on=np.clip((op*1.9-g)*4,0,1); dh=np.hypot(a-h[0],e-h[1]); q=t-th; rip=np.exp(-((dh-q*3.4)/.16)**2)*math.exp(-q*2.2)*1.2+np.exp(-(dh/.28)**2)*math.exp(-q*5) if q>=0 else 0*a; rip=np.clip(rip+.12*np.sin(t*7+a*9+e*5),0,1.3)
        d=np.stack([np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)],1); u=np.stack([np.cos(a),np.sin(a),0*a],1); v=np.cross(u,d)*-1; fl=(brk*(1.2+2*s.r[:,0]))[:,None]*R_*np.maximum(.2,1.1-dh)[:,None]; C_=d*R_*(1+.05*rip[:,None])+d*fl+np.stack([s.r[:,1]-.5,s.r[:,2]-.5,s.r[:,3]-.2],1)*fl*1.2; sz=.128*R_*on*(1-.75*brk); tw=brk*(s.r[:,1]-.5)*9
        p=np.zeros((s.n,13,3)); p[:,0]=C_
        for k,rr in((0,.80),(1,1.)):
            for i,q_ in enumerate(s.q): x=np.cos(q_+tw)*sz*rr; y=np.sin(q_+tw)*sz*rr; p[:,1+6*k+i]=C_+u*x[:,None]+v*y[:,None]
        cy,sy=cos(yaw),sin(yaw); P=np.stack([p[...,0]*cy-p[...,1]*sy+c[0],p[...,0]*sy+p[...,1]*cy+c[1],p[...,2]+c[2]],-1); s.o.data.vertices.foreach_set('co',P.astype(np.float32).ravel()); s.o.data.update(); uv=np.zeros((s.n,13,3)); uv[:,1:7,0]=.55; uv[:,7:,0]=1; uv[...,1]=rip[:,None]; uv[...,2]=(on*(1-brk**2))[:,None]; attr(s.o,'uv',uv.reshape(-1,3)); s.o.hide_render=op<=.01 or brk>=1; setm(s.m,t=t,al=al)
HX=Hex()
STP=[Seal('SStep%d'%i,sg+'step.png',(1,.60,.14),2.8) for i in range(6)]
def stepmark(i,t,t0,p,yaw=0.,r=3.6,life=1.0):   # the sign every Celestial Step leaves on the ground
    q=t-t0
    if -.02<q<life: STP[i].set(t,(p[0],p[1],p[2]+.06+.012*i if len(p)>2 else .06+.012*i),r*(.35+.65*ez(0,.10,q))*(1+.25*ss(q,.3,life)),yaw,1.2*ez(0,.10,q),1-ss(q,life*.45,life),flat=True); d2('flare',(p[0],p[1],(p[2] if len(p)>2 else 0)+.3),r=4.2*(1-q/life),k=.8*(1-ss(q,0,.35)),col=G_)
def sharp(t,t0,P_,w=.5,life=.55,z=(1.0,2.2,3.4,4.6)):   # the trail of a step: blades of gold laid along the road he took
    q=t-t0
    if q<0 or q>life: return
    s=np.linspace(0,1,34); X_=np.array([tuple(p) for p in P_],float); u=np.linspace(0,1,len(X_)); C_=np.stack([np.interp(s,u,X_[:,i]) for i in range(3)],1); n=C_[-1]-C_[0]; n/=np.linalg.norm(n)+1e-9; sd=np.cross(n,[0,0,1.]); k=1-ss(q,.08,life); RG.set([C_+np.array([0,0,z[j%len(z)]])+sd*(.5*sin(j*2.4))+0*s[:,None] for j in range(8)],w*k*(s**.7)[None]*(1-.0*s),t=t); d2('trail',tuple(C_[-1]+[0,0,2.8]),tuple(C_[0]+[0,0,2.8]),w=.9*k,col=(1,.86,.5),k=k)
def floorbolts(t,c,r,n=5,k=1.,col=(1,.80,.34),seed=0):   # lightning that runs along the paving
    g=random.Random(int(t*14)*7+seed)
    for i in range(int(n*k+.5)): a=g.uniform(0,6.28); r0=g.uniform(.05,.35)*r; r1=r0+g.uniform(.3,.6)*r; b=a+g.uniform(-.3,.3); d2('bolt',(c[0]+cos(a)*r0,c[1]+sin(a)*r0,.12),(c[0]+cos(b)*r1,c[1]+sin(b)*r1,.12),w=.10,col=col,seed=g.randrange(9999),j=.24)
PHX=cast6.firewings('Phoenix',cast6.flamewing('f_phx',((.24,.004,.003),(1,.030,.004),(1,.20,.018),(1,.72,.28))),77,3.6,.15,(.15,.0,0))
def _phx():   # head, beak and crest of the thing his fire turns into
    M=C.Mesh(); m=mat('phx_core',(1,.16,.03),.5,emit=2.6); m2=mat('phx_hot',(1,.62,.22),.5,emit=3.2); M.ball((0,-1.2,.3),1.0,m,'x',(.85,1.5,.95)); add(M,horn([(0,-2.4,.45),(0,-3.6,.35),(0,-4.4,-.25)],.55,0,8,12,.8),m2,'x'); [add(M,horn([(s*.35,-.9,1.0),(s*(.5+.2*i),.6+.4*i,2.0+.5*i),(s*(.4+.3*i),2.6+.8*i,2.6+.9*i)],.30,0,7,14,.7),m if i%2 else m2,'x') for s in(-1,1) for i in range(3)]; add(M,horn([(0,-.8,1.1),(0,.8,2.8),(0,3.2,3.9)],.34,0,7,14,.7),m2,'x'); M.tube([(0,-1,.2),(0,2,0),(0,6,-.4),(0,11,0)],[1.0,1.3,.7,.05],m,'x',n=10); [M.ball((s*.62,-1.9,.75),.17,m2,'x') for s in(-1,1)]; o=fxo(M,'PhoenixBody'); o.rotation_mode='XYZ'; return o
PHB=_phx()
def phoenix(t,p,yaw,sc=1.,k=1.,fl=0.):   # p: its heart; flies the way a body with this yaw would look
    m=Matrix.Translation(V(p))@RZ(yaw)@Matrix.Scale(sc,4); PHX.set(None,t,1.0,.18+.30*sin(t*9)+fl,.6,k,1.5,mat4=m); PHB.matrix_world=m; PHB.hide_render=False; f=(m.to_3x3()@V((0,1,0))).normalized(); s=(m.to_3x3()@V((1,0,0))).normalized(); q=np.linspace(0,1,34)
    RT.set([[tuple(V(p)+f*sc*(1+15*x)+s*sc*(sin(i*2.1+x*4+t*8)*(.8+2.6*x))+V((0,0,sc*(cos(i*1.7+x*5+t*7)*(.5+1.6*x))))) for x in q] for i in range(11)],.55*sc*(1-q)[None]*k,t=t); a=PHX.sparks(48); RF.set(t,a-np.array([0,0,.6*sc]),(1.6+2.4*RF.r[:,5])*sc*.8*k,.6*sc*k); d2('glow',tuple(p),r=13*sc,k=.7*k,col=(1,.20,.05)); d2('flare',tuple(V(p)-f*sc*3),r=4*sc,k=.7*k,col=(1,.42,.14)); d2('warp',tuple(p),kind='heat',r=12*sc,k=.9*k)
LR=Lances('LancesRed',14); LRM=LR.o.data.materials[0]; setm(LRM,col=(1,.045,.006),core=(1,.62,.26))
# ================================================================ where
MD.update(
day8=((1,.90,.72),(.60,.72,.92),(.17,.33,.64),(1,.95,.88),.7,0.,.84,(.92,.22,-.55),3.5,(1,.88,.70)),
clash8=((1,.68,.44),(.46,.48,.64),(.13,.17,.36),(1,.74,.50),.8,0.,.70,(.92,.22,-.55),3.1,(1,.80,.60)),
dark8=((.26,.25,.34),(.07,.085,.16),(.020,.026,.065),(.5,.55,.8),.8,.7,.42,(.92,.22,-.55),.95,(.70,.80,1)),
gold8=((1,.72,.34),(.30,.23,.24),(.055,.055,.12),(1,.72,.38),1.,.5,.62,(.92,.22,-.55),1.9,(1,.80,.48)),
after8=((1,.82,.56),(.50,.54,.70),(.14,.20,.42),(1,.86,.66),.8,.1,.76,(.92,.22,-.55),2.8,(1,.85,.64)),
judge=((.10,.07,.05),(.02,.016,.02),(.004,.004,.008),(.3,.2,.1),.3,0.,.25,(.75,.75,0),.12,(1,.75,.45)))
WH=ap('@launch',.62)
def field_(t,a='war',b=None,k=0,way=None,**w):
    ruins_(t,a,b,k,**{**dict(wind=1.5,crk=.6,rune=.35),**w}); on=t>=WH; MV['wall80'].hide_render=on; MV['wall81'].hide_render=not on; MV['walls'].hide_render=on; MV['way6o'].hide_render=not on; setm(MV['way6'],t=t,e=2.0 if way is None else way); setm(MV['wallm'],lit=.7+.2*sin(t*3))
SCO=[]   # (time, (x,y), radius, heat): what the fight has burned into the square
THIT=1e6
def city_(t,a='day8',b=None,k=0,lit=0.,lr=0.,red=0.,rune=.55,way=.9,still=1.,col=None):
    """lit, lr: how strongly and how far out the inlay glows; way: the door back; still: 0 when even the stones hold their breath"""
    show('city'); mood(t,a,b,k); d={}
    for i in range(5): q_=SCO[i] if i<len(SCO) else (1e6,(0,-300),1.,0.); q=t-q_[0]; on=q>=0; d.update({'x%d'%i:q_[1][0] if on else 0.,'y%d'%i:q_[1][1] if on else -300.,'r%d'%i:max(.05,q_[2]*ez(-.02,.3,q)) if on else 1.,'h%d'%i:q_[3]*(.05+.95*math.exp(-q*.34)) if on else 0.})
    setm(MV['pavem'],lit=lit,lr=lr,red=red,t=t,**d); setm(MV['fallw'],t=t); setm(MV['runeg'],lit=rune+lit*.6); setm(MV['rune8'],lit=rune); setm(MV['way8'],t=t,al=way); MV['way8o'].hide_render=way<=.01
    tt=t*still
    for l,am,w in((MV['float8'],.45,.8),(MV['bits8'],.9,.35)): [(setattr(o.location,'z',z+am*sin(tt*w+i*1.9)),setattr(o,'rotation_euler',(.10*sin(tt*.4+i),.08*cos(tt*.33+i*2),o.rotation_euler.z+0*tt+.0))) for o,z,i in l]
    for o,z,i in MV['h8']: o.location.z=z+1.2*sin(tt*.22+(i%4)*1.7)
    q=t-THIT; T8=MV['tower8']; H8=MV['hole8']
    if q>=0: dx,dy=.80,.60; s=.055*ez(0,.10,q)+.020*math.exp(-q*1.5)*sin(q*26)+.02*ss(q,.3,2.5); T8.rotation_euler=(-dy*s*.9,dx*s*.9,0.); H8.location=(TOWER[0]-5.5*dx*.98,TOWER[1]-5.5*dy*.98,HOLEZ); H8.rotation_euler=(0,0,math.atan2(dy,dx))
    else: T8.rotation_euler=(0,0,0); H8.location=(0,0,-400)
HOLEZ=8.5
CLC={}; _cl6=clear5
def clear5(i):   # no column, stone or statue of the city between the lens and a face
    if i in CLC: return CLC[i]
    a,b=stage.TS[i],stage.TS[i+1]; CLC[i]=set()
    for u in(.02,.3,.6,.97):
        for _ in(0,1): D2.clear(); stage.SHOTS[i][1](a+(b-a)*u,u); bpy.context.view_layer.update()
        if MV['statue'][0].hide_render: CLC[i]=_cl6(i); return CLC[i]
        c=cam.matrix_world.translation; T_=[c.lerp(TG[0],.8)]+[head(r) for r in CASTL if r.location.y>-800 and not r.children[0].hide_render and 'ghost' not in r.name]
        for o,rad,top in[(o,2.2,h+2) for o,x,y,h in MV['c8col']]+[(o,2.4,h+3) for o,x,y,h in MV['obel']]+[(o,3.4,99) for o,*_ in MV['float8']+MV['bits8']]+[(o,7.,38) for o,*_ in MV['guard8']]:
            p=o.matrix_world.translation; w=V((p.x-c.x,p.y-c.y,0)); near=w.length<rad*2.0 and c.z<p.z+top
            for h in T_:
                n=V((h.x-c.x,h.y-c.y,0)); L=n.length
                if L<.1: continue
                n/=L; g=w@n; near=near or (-1<g<L+.5 and (w-n*g).length<rad*(.55+.45*g/L) and min(c.z,h.z)<p.z+top)
            if near: CLC[i].add(o); CLC[i].update(o.children)
    return CLC[i]
def soft(u): return u*u*(3-2*u)*.5+u*.5
MIR=sorted(os.path.join(W+'/mir',f) for f in os.listdir(W+'/mir')) if os.path.isdir(W+'/mir') else []
exec(open(F_+'/shots8.py').read())
INK={}
for t,s,n in[(h if len(h)==3 else (*h,3)) for h in HT.values()]:
    f0=int(math.ceil(t*FPS-1e-6)); INK.update({f0+j:(s,j,n) for j in range(n)})
if __name__=='__main__':
    json.dump(dict(ink=INK,hits={k:(v[0],v[2] if len(v)==3 else 3) for k,v in HT.items()},shots=[(round(a,3),f.__name__) for a,f in SH],beats=BEATS,marks=MARKS_T),open(W+'/plan.json','w'))
    # a third off every picture's drawing time: solid things need no see-through test in the shadow pass, flames throw no shadow, nothing needs a shadow finer than a centimetre
    R.use_persistent_data=True; bpy.data.objects['Sun'].data.shadow_maximum_resolution=.01; clear_=lambda m:not m.node_tree or any(n.type in('BSDF_TRANSPARENT','GROUP','BSDF_GLASS') or n.type=='BSDF_PRINCIPLED' and (n.inputs['Alpha'].is_linked or n.inputs['Alpha'].default_value<1) for n in m.node_tree.nodes)
    for m in bpy.data.materials: m.use_transparent_shadow=m.use_transparent_shadow and clear_(m)
    for o in SC.objects:
        if o.type=='MESH' and any(q.material and q.material.name.startswith('f_fire') for q in o.material_slots): o.visible_shadow=False
    if sys.argv[1:2]!=['plan']: main([(a,f) for a,f in SH],[a for a,_ in SH]+[END],INK)
