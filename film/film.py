"""THE INVISIBLE AURA. state(t) poses everything for time t; render() writes frames.
usage: film.py render OUT START END STEP [scale%] | film.py times OUT t,t,t [scale%] | film.py blend OUT.blend
"""
import bpy, sys, os, json, math, random, time
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import chars as C, town
from chars import V, Matrix, mat, HC
from bpy_extras.object_utils import world_to_camera_view
W=os.environ.get('WORK',HERE+'/work'); FPS=int(os.environ.get('FPS',60))
T=json.load(open(W+'/timing.json')); END=T['end']; ENVL=np.load(W+'/env.npy')   # voice loudness at 60 Hz
sin,cos,pi=math.sin,math.cos,math.pi
def ss(t,a,b): x=min(1,max(0,(t-a)/(b-a))) if b!=a else float(t>a); return x*x*(3-2*x)
def lerp(a,b,k): return a+(b-a)*k
POWER=[0,0]   # hero: [seam glow, silver hair]
def awaken(g,h=0): POWER[:]=[g,h]
def pop(t,a,d=.35):  # overshoot ease-out
    x=min(1,max(0,(t-a)/d)); return 1+2.2*(x-1)**3+1.2*(x-1)**2 if x>0 else 0
def talk(t,line): return min(1.1,ENVL[min(int(t*60),len(ENVL)-1)]*1.5) if T[line][0]-.05<t<T[line][1]+.05 else 0

bpy.ops.wm.read_factory_settings(use_empty=True); SC=bpy.context.scene; town.build(); E=town.ENV
# ---- sky, lights, camera
wd=bpy.data.worlds.new('sky'); SC.world=wd; wd.use_nodes=True; nt=wd.node_tree; bg=nt.nodes['Background']
tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs['Z'],rp.inputs[0]); nt.links.new(rp.outputs[0],bg.inputs[0])
rp.color_ramp.elements[1].position=.55; rp.color_ramp.elements.new(.2)
def light(n,k,**a):
    l=bpy.data.lights.new(n,k); o=bpy.data.objects.new(n,l); SC.collection.objects.link(o)
    for x,v in a.items(): setattr(l,x,v)
    return o
SUN=light('Sun','SUN',angle=.03); RIM=light('Rim','AREA',size=5); KEY=light('Key','AREA',size=4); AL=[light('Aura%d'%i,'POINT',shadow_soft_size=.8) for i in range(3)]
cam=bpy.data.objects.new('Cam',bpy.data.cameras.new('Cam')); SC.collection.objects.link(cam); SC.camera=cam; cam.data.clip_end=1200; cam.data.sensor_width=36
def aim(o,p,t): o.location=p; o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
NOW=[0]
def shoot(p,t,lens,dof=None,fst=2.0,roll=0):   # hand-operated float: breathing drift, a trace of roll
    q=NOW[0]; d=(V(t)-V(p)).length*.0032; p=V(p)+V((sin(q*1.1)*.05,0,sin(q*1.7+1)*.04)); t=V(t)+V((d*sin(q*1.3+.5)+d*.5*sin(q*2.9),0,d*sin(q*1.9)+d*.4*sin(q*3.7))); roll+=.007*sin(q*.9)
    aim(cam,p,t); cam.data.lens=lens
    if roll: cam.rotation_euler.rotate_axis('Z',roll)
    cam.data.dof.use_dof=dof is not None
    if dof is not None: cam.data.dof.focus_distance=(V(dof)-V(p)).length; cam.data.dof.aperture_fstop=fst
def key(p,t,e,col=(1,.85,.68)): aim(KEY,p,t); KEY.data.energy=e; KEY.data.color=col
def rim(p,t,e,col=(.45,.6,1)): aim(RIM,p,t); RIM.data.energy=e; RIM.data.color=col
def alight(i,p,e,c): AL[i].location=p; AL[i].data.energy=e; AL[i].data.color=c

MOOD={ # sun colour, energy, dir | sky horizon, mid, top, strength | window, lamp, moon colour, moon strength, star
'day':((1,.62,.32),4.2,(1.0,.1,-.95),(1,.48,.22),(.42,.24,.42),(.07,.09,.26),.75,4,10,(1,.82,.6),.8,1.2),
'dark':((.32,.42,1),1.5,(.75,.1,.6),(.09,.08,.24),(.035,.035,.12),(.008,.01,.045),1.15,.05,.12,(.5,.4,.62),.55,1.5),
'white':((.85,.9,1),4.0,(.72,.05,2.6),(.62,.58,.6),(.2,.22,.4),(.05,.07,.2),1.1,.6,2,(1,1,1),5,3),
'night':((1,.7,.42),2.8,(.95,.1,-.8),(.62,.3,.3),(.17,.14,.36),(.025,.035,.14),.95,6,14,(1,.97,.92),1.3,3.5)}
def emi(m,e,c=None):
    i=m.node_tree.nodes['Principled BSDF'].inputs; i['Emission Strength'].default_value=e
    if c: i['Emission Color'].default_value=(*c,1)
def mood(a,b=None,k=0):
    A=MOOD[a];B=MOOD[b or a]; f=lambda i: lerp(A[i],B[i],k) if not isinstance(A[i],tuple) else tuple(lerp(x,y,k) for x,y in zip(A[i],B[i]))
    SUN.data.color=f(0); SUN.data.energy=f(1); SUN.rotation_euler=f(2); el=rp.color_ramp.elements
    for e,c in zip(el,(f(3),f(4),f(5))): e.color=(*c,1)
    bg.inputs[1].default_value=f(6); emi(E['win'],f(7)); emi(E['lamp'],f(8)); emi(E['moon'],f(10),f(9)); emi(E['crater'],f(10)*.62,f(9)); emi(E['star'],f(11)); c=E['cloud'].node_tree.nodes['Principled BSDF'].inputs; q=tuple(min(1,x*.75+.03) for x in f(3)); c['Base Color'].default_value=(*q,1); c['Emission Color'].default_value=(*q,1)

# ---- posing. x: forward swing, out: away from body, z: yaw
def P(r,b,x=0,out=0,z=0):
    s=1 if b.endswith('.L') else -1
    if b=='torso' or b=='head': R=Matrix.Rotation(z,3,'Z')@Matrix.Rotation(out,3,'Y')@Matrix.Rotation(x,3,'X')
    else: R=Matrix.Rotation(z,3,'Z')@Matrix.Rotation(-s*out,3,'Y')@Matrix.Rotation(-x,3,'X')
    B=r.data.bones[b].matrix_local.to_3x3(); r.pose.bones[b].rotation_euler=(B.inverted()@R@B).to_euler()
def arms(r,l=(0,0,0),rr=(0,0,0),el=0,er=0): P(r,'armU.L',*l);P(r,'armU.R',*rr);P(r,'armL.L',el);P(r,'armL.R',er)
def legs(r,l=0,rr=0,kl=0,kr=0): P(r,'legU.L',l);P(r,'legU.R',rr);P(r,'legL.L',-kl);P(r,'legL.R',-kr)
def lift(r,z): b=r.pose.bones['torso']; b.location=b.bone.matrix_local.to_3x3().inverted()@V((0,0,z))
def face(r,t=None,**k):
    ks=r.children[0].data.shape_keys.key_blocks
    for b in ks[1:]: b.value=k.get(b.name,0)
    if t is not None and 'blink' not in k: ks['blink'].value=max(0,1-abs((t+r['s']*1.7)%3.1-.12)/.08)
def put(r,x,y,z=0,dir=None,yaw=None,sc=None):
    r.location=(x,y,z); r.hide_render=False; r.children[0].hide_render=False
    if dir: yaw=math.atan2(dir[0],-dir[1])
    if yaw is not None: r.rotation_euler=(0,0,yaw)
    if sc: r.scale=(sc,)*3
def idle(r,t,amp=1):
    a=t*1.9+r['s']*2; P(r,'torso',.015*sin(a)*amp,.02*sin(a*.5)*amp); P(r,'head',.03*sin(a*.7),0,.12*sin(a*.37)*amp)
    arms(r,(.06*sin(a),.06+.02*sin(a)),(-.06*sin(a),.06+.02*sin(a)),.15,.15); legs(r); lift(r,0)
def walk(r,ph,amp=.55):
    s=sin(ph); P(r,'torso',.04+.05*(amp>.7),.03*sin(ph),.07*s); P(r,'head',0,0,-.05*s)
    arms(r,(-s*amp*.9,.05),(s*amp*.9,.05),.25+.2*max(0,-s),.25+.2*max(0,s)); legs(r,s*amp,-s*amp,amp*1.1*max(0,cos(ph)),amp*1.1*max(0,-cos(ph))); lift(r,.07*abs(cos(ph))*amp-.05*amp)
def run(r,ph): walk(r,ph,1.05); P(r,'torso',.28); P(r,'armL.L',1.4); P(r,'armL.R',1.4)
def laugh(r,t):
    a=t*15+r['s']*3; P(r,'torso',-.12+.05*sin(a)); P(r,'head',-.2+.06*sin(a),0,.1*sin(t*2+r['s'])); arms(r,(.75,-.1),(.7,-.1),1.5+.08*sin(a),1.5+.08*sin(a)); legs(r); lift(r,.03*abs(sin(a))); face(r,smile=1,open=.7+.4*sin(a),blink=.75)
def cheer(r,t):
    a=t*6.5+r['s']*2.1; j=max(0,sin(a)); P(r,'torso',-.05); P(r,'head',-.15,0,.1*sin(a*.3)); arms(r,(2.7+.2*sin(a*2),.25),(2.7-.2*sin(a*2),.25),.2,.2); legs(r,.25*j,-.1*j,.5*j,.2*j); lift(r,0); r.location.z+=.75*j; face(r,smile=1,open=.8)
def cower(r,t):
    a=t*22+r['s']; P(r,'torso',.35+.01*sin(a)); P(r,'head',.1,0,.03*sin(a)); arms(r,(1.9,-.15),(1.9,-.15),1.5,1.5); legs(r,.5,.35,.95,.8); lift(r,-.25); face(r,wide=.8,sad=1,open=.5)
def droop(r,t):
    idle(r,t,.4); P(r,'torso',.22); P(r,'head',.35,0,.05*sin(t+r['s'])); arms(r,(.3,-.03),(.3,-.03),.1,.1); face(r,t,sad=1,frown=1)

# ---- cast
def cast(r,s): r['s']=s; r.rotation_mode='XYZ'; return r
HERO=cast(C.hero(),.4); MAYOR=cast(C.mayor(),1.3); BULLY=cast(C.bully(),2.2); BAKER=cast(C.baker(),3.7); KING=cast(C.king(),.0); NP=[cast(C.npc(i),i*.83+.31) for i in range(20)]
ALL=[HERO,MAYOR,BULLY,BAKER,KING]+NP; KS=1.4; KID=[16,17,18,19]
RED,GOLD,BLUE,WHT,VIO=(1,.09,.03),(1,.56,.08),(.1,.42,1),(1,.93,.78),(.5,.08,1)
GE=lambda c: 1.1 if min(c[:3])>.5 else .36   # keeps aura hues saturated under AgX; finish.py adds the bloom
def glow(name,col,e,fres=None,alpha=1):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); N=n.nodes.new; K=n.links.new
    o=N('ShaderNodeOutputMaterial'); em=N('ShaderNodeEmission'); em.name='em'; em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=e*GE(col); tr=N('ShaderNodeBsdfTransparent'); mx=N('ShaderNodeMixShader'); mt=N('ShaderNodeMath'); mt.operation='MULTIPLY'; mt.name='al'; mt.inputs[0].default_value=1; mt.inputs[1].default_value=alpha
    if fres: 
        lw=N('ShaderNodeLayerWeight'); pw=N('ShaderNodeMath'); pw.operation='POWER'; lw.inputs[0].default_value=.5; pw.inputs[1].default_value=fres; K(lw.outputs['Facing'],pw.inputs[0]); K(pw.outputs[0],mt.inputs[0])
    K(mt.outputs[0],mx.inputs[0]); K(tr.outputs[0],mx.inputs[1]); K(em.outputs[0],mx.inputs[2]); K(mx.outputs[0],o.inputs[0]); m.surface_render_method='BLENDED'; m.use_backface_culling=bool(fres); return m
def soft(name,col,al=.75):
    m=glow(name,col,1.2,2,al); n=m.node_tree; pw=[x for x in n.nodes if x.type=='MATH' and x.operation=='POWER'][0]; lw=[x for x in n.nodes if x.type=='LAYER_WEIGHT'][0]; iv=n.nodes.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; n.links.new(lw.outputs['Facing'],iv.inputs[1]); n.links.new(iv.outputs[0],pw.inputs[0]); return m
def galpha(m,a,e=None):
    m.node_tree.nodes['al'].inputs[1].default_value=max(0,a)
    if e is not None: m.node_tree.nodes['em'].inputs[1].default_value=e*GE(m.node_tree.nodes['em'].inputs[0].default_value)
def shell(r,m,m2):   # inverted hull: glows only outside the silhouette, follows the rig
    src=r.children[0]; out=[]
    for mt,d in((m,.1),(m2,.3)):
        o=src.copy(); o.data=src.data.copy(); o.shape_key_clear(); o.data.materials.clear(); o.data.materials.append(mt); o.data.polygons.foreach_set('material_index',[0]*len(o.data.polygons)); o.data.flip_normals(); SC.collection.objects.link(o)
        dm=o.modifiers.new('d','DISPLACE'); dm.strength=-d; dm.mid_level=0; o.visible_shadow=False; out.append(o)
    return out
SM={k:glow('shell_'+k,c,5) for k,c in(('r',RED),('g',GOLD),('b',BLUE),('w',WHT),('v',VIO))}
SH=[(BULLY,'r'),(MAYOR,'g'),(BAKER,'b'),(NP[0],'r'),(NP[6],'g'),(NP[1],'b'),(NP[2],'b'),(NP[4],'r'),(NP[7],'b'),(NP[9],'r'),(NP[11],'b'),(NP[13],'g'),(HERO,'w'),(KING,'v')]
SM2={k:glow('halo_'+k,m.node_tree.nodes['em'].inputs[0].default_value[:3],3) for k,m in SM.items()}
for m in(*SM.values(),*SM2.values()): m.use_backface_culling=True
SHO=[(r,k,shell(r,SM[k],SM2[k])) for r,k in SH]

class Cloud:   # n little gems/blobs, moved every frame
    def __init__(s,name,n,m,kind='gem'):
        M=C.Mesh()
        if kind=='gem': b=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]; f=[[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]]
        elif kind=='rock': b=[(x*1.0,y*.8,z*.7) for x in(-1,1) for y in(-1,1) for z in(-1,1)]; f=[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]]
        else:
            bm=__import__('bmesh').new(); __import__('bmesh').ops.create_icosphere(bm,subdivisions=2,radius=1); b=[tuple(v.co) if kind=='puff' else (v.co.x*(1-.8*max(0,v.co.z)),v.co.y*(1-.8*max(0,v.co.z)),v.co.z*(1.35 if v.co.z>0 else .7)) for v in bm.verts]; bm.verts.index_update(); f=[[v.index for v in q.verts] for q in bm.faces]
        for i in range(n): M.add(b,f,m,'x',kind in('puff','drop'))
        s.o=town.static(M,name); s.b=np.array(b); s.n=n; s.o.visible_shadow=kind=='rock'; s.o.hide_render=True; s.r=np.random.default_rng(len(name)*7+n); s.u=s.r.random((n,6))
    def set(s,pos,size,rot=None):   # pos (n,3), size (n,) or (n,3)
        size=np.asarray(size,float); size=size[:,None] if size.ndim==1 else size; b=s.b[None]*size[:,None,:]
        if rot is not None:
            c,q=np.cos(rot)[:,None],np.sin(rot)[:,None]; x,y,z=b[...,0].copy(),b[...,1].copy(),b[...,2].copy(); b[...,0]=x*c-z*q; b[...,2]=x*q+z*c; b[...,1]=y
        s.o.data.vertices.foreach_set('co',(b+np.asarray(pos)[:,None]).ravel()); s.o.data.update(); s.o.hide_render=False
class Ribbon:  # k camera-facing strips of m points
    def __init__(s,name,k,m,mt):
        f=[[a*m*2+2*i,a*m*2+2*i+1,a*m*2+2*i+3,a*m*2+2*i+2] for a in range(k) for i in range(m-1)]; M=C.Mesh(); M.add([(0,0,0)]*(k*m*2),f,mt,'x'); s.o=town.static(M,name); s.o.visible_shadow=False; s.o.hide_render=True; s.k,s.m=k,m
    def set(s,p,w,flat=False):   # p (k,m,3), w (k,m)
        p=np.asarray(p,float); t=np.gradient(p,axis=1); v=np.array([0,0,1.])[None,None] if flat else np.array(cam.location)[None,None]-p
        d=np.cross(t,np.broadcast_to(v,p.shape)); d/=np.linalg.norm(d,axis=2,keepdims=True)+1e-9; d*=np.asarray(w)[...,None]
        s.o.data.vertices.foreach_set('co',np.stack([p-d,p+d],2).ravel()); s.o.data.update(); s.o.hide_render=False
M_={'fr':glow('fireR',(1,.13,.02),7,None,.75),'fy':glow('fireY',(1,.5,.08),9,None,.85),'g':glow('moteG',GOLD,9),'b':glow('boltB',(.3,.65,1),14),'v':glow('moteV',VIO,7),'w':glow('moteW',WHT,9),'sm':glow('smoke',(.012,.004,.03),1,-.0 or None,.5),
 'ray':glow('ray',(1,.8,.52),2.2,None,.16),'ring':glow('ring',WHT,7,None,.8),'dome':glow('dome',WHT,5,2.2,.9),'core':glow('core',(1,.86,.55),4,1.2,.5),'crk':glow('crackglow',(1,.85,.5),8),'mist':glow('mist',(.35,.2,.7),.5,None,.10)}
FIRE=Cloud('FireRed',110,M_['fr'],'drop'); FIRE2=Cloud('FireYellow',60,M_['fy'],'drop'); GM=Cloud('GoldMotes',90,M_['g']); BM=Cloud('BlueMotes',50,M_['b']); VM=Cloud('VioletMotes',90,M_['v']); WM=Cloud('WhiteMotes',160,M_['w']); SMK=Cloud('Smoke',46,soft('smokem',(.05,.025,.1)),'puff'); ROCK=Cloud('Debris',60,mat('stone',(.42,.4,.4),.95),'rock'); DUST=Cloud('Dust',70,M_['w'])
BOLT=Ribbon('Bolts',7,8,M_['b']); STR={k:Ribbon('Stream_'+k,8,22,glow('st_'+k,c,7,None,.85)) for k,c in(('r',RED),('g',GOLD),('b',(.12,.45,1)))}; ORB={k:Cloud('Orb_'+k,8,glow('orb_'+k,c,12),'puff') for k,c in(('r',RED),('g',GOLD),('b',(.12,.45,1)))}
RAY=Ribbon('Rays',16,2,M_['ray']); RING=Ribbon('Shockrings',3,49,M_['ring'])
def sph(n,m):
    b=__import__('bmesh').new(); __import__('bmesh').ops.create_uvsphere(b,u_segments=48,v_segments=24,radius=1); M=C.Mesh(); M.bm(b,m,'x',True); o=town.static(M,n); o.visible_shadow=False; return o
DOME=sph('AuraDome',M_['dome']); CORE=sph('AuraCore',M_['core'])
_r=random.Random(5); CP=[]   # ground cracks, random walks out of the hero's feet
for k in range(12):
    a=k*2*pi/12+_r.uniform(-.2,.2); p=[(0,0)]
    for i in range(15): a+=_r.uniform(-.42,.42); L=_r.uniform(.7,1.5); p.append((p[-1][0]+cos(a)*L,p[-1][1]+sin(a)*L))
    CP.append(p)
CP=np.array(CP); CP=np.concatenate([CP,np.full(CP.shape[:2]+(1,),.075)],2)
CRK=Ribbon('CrackGlow',12,16,M_['crk']); CRD=Ribbon('CrackDark',12,16,mat('crackdark',(.012,.01,.012),.95))
FX=[c.o for c in(FIRE,FIRE2,GM,BM,VM,WM,SMK,ROCK,DUST,BOLT,RAY,RING,CRK,CRD)]+[x.o for x in STR.values()]+[x.o for x in ORB.values()]+[DOME,CORE]

def flames(t,x,y,z,r=1.4,h=5,n=1.0):   # licking fire column round a body
    for cl,k,sz in((FIRE,1,.36),(FIRE2,.8,.2)):
        u=cl.u; f=(u[:,0]+t*(.9+.7*u[:,1]))%1; a=u[:,2]*2*pi+t*(u[:,3]-.5)*2; R=r*k*(.75+.5*u[:,4])*(1-.45*f)
        s=sz*np.sin(np.pi*np.clip(f*1.15+.08,0,1))*(.6+.8*u[:,5])*n
        cl.set(np.stack([x+np.cos(a)*R,y+np.sin(a)*R*.85,z+f*h],1),np.stack([s*.8,s*.8,s*1.7],1),np.sin(t*7+u[:,5]*20)*.3)
def fists(t,pts):
    for cl,sz in((FIRE,.46),(FIRE2,.27)):
        u=cl.u; f=(u[:,0]+t*(1.5+u[:,1]))%1; c=np.array([pts[i%len(pts)] for i in range(cl.n)]); a=u[:,2]*2*pi; R=.62*(1-.6*f)
        s=sz*np.sin(np.pi*np.clip(f*1.1+.1,0,1))*(.6+.7*u[:,5]); cl.set(c+np.stack([np.cos(a)*R,np.sin(a)*R,f*2.3-.45],1),np.stack([s*.8,s*.8,s*1.5],1),np.sin(t*9+u[:,5]*20)*.35)
def motes(cl,t,x,y,z,r,h,sz=.07,sp=.25,k=1):
    u=cl.u; f=(u[:,0]+t*sp*(.6+u[:,1]))%1; a=u[:,2]*2*pi+t*.5*(u[:,3]-.3); R=r*np.sqrt(u[:,4]); cl.set(np.stack([x+np.cos(a)*R,y+np.sin(a)*R,z+f*h],1),.5*sz*np.sin(np.pi*f)*(.5+u[:,5])*k)
def bolts(t,x,y,z,r=1.7,h=5):
    q=np.random.default_rng(int(t*14)); pts=[]
    for i in range(7):
        a=q.random()*2*pi; b=a+q.uniform(-.9,.9); z0=z+q.random()*h; z1=z0+q.uniform(-1.5,1.5); k=np.linspace(0,1,8)[:,None]
        p=(1-k)*np.array([x+cos(a)*r,y+sin(a)*r*.8,z0])+k*np.array([x+cos(b)*r,y+sin(b)*r*.8,max(.2,z1)]); p[1:-1]+=q.normal(0,.17,(6,3)); pts.append(p)
    BOLT.set(pts,np.tile(.035*np.sin(np.linspace(.15,pi-.15,8)),(7,1))); motes(BM,t,x,y,z,r*1.2,h,.07,.5)
def rays(t,x,y,z,L=16,k=1,w=1.1):
    p=[];ww=[]
    for i in range(16): a=i*2*pi/16+t*.13+.1*sin(i*3); l=L*(.7+.3*sin(i*2.3+t*2)); p.append([(x+cos(a)*.4,y,z+sin(a)*.4),(x+cos(a)*l,y,z+sin(a)*l)]); ww.append([.12,w*(.6+.4*sin(i*1.7))])
    RAY.set(p,ww); galpha(M_['ray'],.16*k)
def rings(t,x,y,z,t0,sp=24,th=.5,gap=.28):
    p=[];w=[]
    for i in range(3): R=max(.01,(t-t0-i*gap))*sp; a=np.linspace(0,2*pi,49); p.append(np.stack([x+np.cos(a)*R,y+np.sin(a)*R,np.full(49,z+.3*i)],1)); w.append(np.full(49,th*min(1,R/4)*max(0,1-R/70)))
    RING.set(p,w)
def cracks(k,glowk):
    n=np.arange(16); g=np.clip(k*17-n,0,1)*(1-n/20); CRD.set(CP,np.tile(.26*g,(12,1)),True); q=CP.copy(); q[...,2]+=.012; CRK.set(q,np.tile(.12*g*glowk,(12,1)),True); galpha(M_['crk'],1,8*glowk)
STORM=Ribbon('Storm',7,14,glow('storm',(.72,.5,1),9)); BIRD=Ribbon('Birds',9,3,mat('birdm',(.03,.03,.04),1)); LEAF=Cloud('Leaves',46,mat('leaffall',(.75,.33,.08),.8)); FOG=Cloud('Fog',34,soft('fogm',(.3,.27,.5),.16),'puff'); FX+=[STORM.o,BIRD.o,LEAF.o,FOG.o]
SWT=Cloud('Sweat',10,mat('sweat',(.25,.75,1),.08),'drop'); FX.append(SWT.o)
def sweat(t,r,k=1):   # cartoon nerves: one fat drop slides down the temple, small ones pop off close to the head
    c=chest(r,4.5); s=r.scale.x; i=np.arange(6); a=np.where(i%2,1,-1); f=(t*np.where(i<1,.55,1.3)+i*.39)%1; big=i<1
    x=np.where(big,.7,.95+f*.3)*a; z=np.where(big,.55-.75*f,.55+f*.75-f*f*.5)
    SWT.set(np.concatenate([np.stack([c.x+x*s,np.full(6,c.y)-np.where(big,1.25,.6)*s,c.z+z*s],1),np.zeros((4,3))]),np.concatenate([s*np.where(big,.27,.13)*k*np.sin(np.pi*np.clip(f*.9+.1,0,1)),np.zeros(4)]),np.concatenate([np.where(big,0,-a*.7),np.zeros(4)]))
def storm(t,cx,cy,r=30,top=70,k=1,seed=0,n=7,w=.22):   # sky lightning, new strike every few frames
    q=np.random.default_rng(int(t*9)+seed); pts=[]; W_=[]
    for i in range(7):
        a=q.uniform(0,2*pi); e=np.array([cx+cos(a)*r*q.uniform(.3,1),cy+sin(a)*r*.5,0]); p=np.linspace([cx+q.uniform(-18,18),cy+q.uniform(0,20),top],e,14); p[1:-1]+=q.normal(0,1.6,(12,3)); pts.append(p); W_.append(np.linspace(1,.35,14)*w*(q.random()<.5*k and i<n))
    STORM.set(pts,W_)
def birds(t):
    p=[]
    for i in range(9): c=np.array([-26+t*9+i*2.3-(i%3)*3,26+(i%4)*5,31+(i*1.7)%6+sin(t+i)]); f=.75*sin(t*13+i*1.9); p.append([c+(-1.1,0,f),c,c+(1.1,0,f)])
    BIRD.set(p,np.tile([.05,.28,.05],(9,1)))
def leaves(t,x,y,r=12,wind=2.2):
    u=LEAF.u; f=(u[:,0]+t*.13*(.6+u[:,1]))%1; LEAF.set(np.stack([x+((u[:,2]*2*r+t*wind*(.6+u[:,3]))%(2*r))-r,y+(u[:,4]-.5)*2*r,9*(1-f)+.4*np.sin(t*3+u[:,5]*9)],1),np.stack([np.full(46,.13),np.full(46,.05),np.full(46,.09)],1),t*3*(u[:,5]-.5)*3)
def fog(t,x=0,y=4,r=17,k=1):
    u=FOG.u; a=u[:,2]*2*pi+t*.09; R=r*np.sqrt(.12+.88*u[:,4]); FOG.set(np.stack([x+np.cos(a)*R,y+np.sin(a)*R,.5+.5*u[:,1]],1),np.stack([2.6+2.4*u[:,3],2.6+2.4*u[:,3],.8+.5*u[:,5]],1)*k)
HALO=Ribbon('HaloRings',4,49,glow('halo',WHT,9)); BEAM=Ribbon('SkyBeam',3,2,glow('beam',(1,.92,.78),5,None,.5))
FX+=[HALO.o,BEAM.o]
def halos(t,x,y,z,r=2.1,k=1,col=WHT):
    a=np.linspace(0,2*pi,49); p=[]
    for i in range(4): R=r*(1+.22*i+.06*sin(t*5+i)); ti=.32*sin(t*1.7+i*1.9); tj=.3*cos(t*1.3+i); b=a+t*(2+i); p.append(np.stack([x+np.cos(b)*R,y+np.sin(b)*R,z+(i-1.5)*.95+np.cos(b)*R*ti+np.sin(b)*R*tj],1))
    HALO.set(p,np.tile((.035+.03*np.sin(a/2))*k,(4,1))); m=HALO.o.data.materials[0]; m.node_tree.nodes['em'].inputs[0].default_value=(*col,1)
def beam(x,y,w,k=1,col=(1,.92,.78)): BEAM.set([[(x,y,0),(x,y,130)]]*3,[[w*f]*2 for f in(.35,.8,1.5)]); m=BEAM.o.data.materials[0]; galpha(m,.42*k); m.node_tree.nodes['em'].inputs[0].default_value=(*col,1)
def debris(t,t0,k=1):
    u=ROCK.u; a=-pi/2+.8+u[:,0]*(2*pi-1.6); R=5+u[:,1]*9; h=np.maximum(0,t-t0-u[:,2]*.5); ROCK.set(np.stack([np.cos(a)*R,np.sin(a)*R,-.4+np.minimum(h*(1+2.5*u[:,3]),2+6*u[:,4])*k+.15*np.sin(t*3+u[:,5]*9)],1),.12+.34*u[:,3]**2,t*(u[:,5]-.5)*4)
def streams(src,dst,t,t0,t1,back=False):
    """24 auras fly between citizens and a point, staggered."""
    for c,k in enumerate('rgb'):
        ps=[];ws=[];hd=[];hs=[]
        for i in range(8):
            j=c*8+i; a=V(src[j%len(src)]); b=V(dst); d=(j*.618)%1*.42; g=min(1.18,max(0,(t-t0-d*(t1-t0))/((t1-t0)*.58))); up=5+(j*3%7); sw=(j%5-2)*1.6
            f=np.clip(g-np.linspace(.3,0,22),0,1); f=1-f if back else f
            q=[(a.x+(b.x-a.x)*x+sw*sin(pi*x),a.y+(b.y-a.y)*x,a.z+(b.z-a.z)*x+up*sin(pi*x)+.35*sin(x*14+j)) for x in f]
            ps.append(q); on=0<g<1.18; ws.append(np.linspace(0,.24,22)*on); hd.append(q[-1]); hs.append(.42*(0<g<1))
        STR[k].set(ps,ws); ORB[k].set(hd,hs)

# ---- crowd: everyone has a life
HOME=[(-7,9),(7.5,12),(-5,17),(8.5,3),(-9,-4),(9.5,20),(-11,30),(5,31),(-8,24),(9,-9),(-6,-13),(6,-18),(3,20),(-10,12),(10.3,14.2),(-10,17.6),(-3,11),(-1,13),(1,11),(3,13)]
ACT=['talk0','talk1','walk','walk','walk','walk','guard','talk2','talk2','walk','walk','walk','walk','talk0','shop','shop','kid','kid','kid','kid']
def crowd(t,mode,skip=()):
    global CROWD; CROWD=[r for i,r in enumerate(NP) if i not in skip]
    for i,r in enumerate(NP):
        if i in skip: continue
        x,y=HOME[i]; s=r['s']; sc=.66 if i in KID else .92+.05*(i%4); act=ACT[i]
        if mode=='day' or mode=='happy':
            smile=dict(smile=1) if mode=='happy' else dict(smile=.6)
            if act=='walk' or act=='guard':
                sp=1.9+.35*(i%4); L=26; q=(t*sp+s*9)%(2*L); d=1 if q<L else -1; yy=y-13+(q if q<L else 2*L-q); xx=x+1.0*sin(yy*.2+i)
                put(r,xx,yy,0,dir=(.0,d),sc=sc); walk(r,t*sp*2.3+i,.5); face(r,t,**smile)
                if act=='guard': P(r,'armU.R',.12); P(r,'armL.R',0)
            elif act=='kid':
                a=t*1.35+(i-16)*pi/2+.3*sin(t*2+i); put(r,-1+4.2*cos(a),13+3.4*sin(a),0,dir=(-sin(a),cos(a)),sc=sc); run(r,t*13+i*1.7); face(r,smile=1,open=.7)
            elif act=='shop':
                put(r,x,y,0,dir=(1,.6) if x>0 else (-1,.6),sc=sc); idle(r,t); arms(r,(.9+.35*sin(t*2.1+i),0),(.1,.05),.6+.3*sin(t*2.1+i),.2); face(r,t,**smile)
            else:
                o=[(1.6,-1.2),(-1.6,1.1)][i%2]; put(r,x,y,0,dir=o,sc=sc); idle(r,t,1.6); g=max(0,sin(t*2.6+s*3)); arms(r,(.5*g+.1,.05),(1.0*g,.1),1.2*g+.1,1.3*g+.1); face(r,t,smile=.8,open=.5*abs(sin(t*9+s))*g)
        elif mode=='ring':   # around the hero, laughing
            a=-.15+pi*1.3*(i/19)-.3; R=7+2.2*(i%2); put(r,R*cos(a),R*sin(a)+1,0,dir=(-cos(a),-sin(a)),sc=sc); laugh(r,t)
            if i%3==0: P(r,'armU.R',1.5,.05); P(r,'armL.R',.05+.05*sin(t*9))
        elif mode=='panic':
            a=math.atan2(y-7,x)+.25*sin(i); R=6+i%5*1.6+max(0,t-T['came'][0]-.35)*7.5; put(r,R*cos(a),6+R*sin(a),0,dir=(cos(a),sin(a)),sc=sc); run(r,t*13+i); face(r,wide=1,sad=1,open=.9)
        elif mode in('drain','sad','cheer','look'):
            a=pi*2*(i/20)+.2; R=9.5+2.4*(i%3); xx,yy=R*cos(a)*.95,R*sin(a)+3; put(r,xx,yy,0,dir=(-xx,3-yy),sc=sc)
            if mode=='drain':
                a=t*19+s; idle(r,t); P(r,'torso',-.22); P(r,'head',-.3,0,.04*sin(a)); arms(r,(-.3,.55+.05*sin(a)),(-.3,.55-.05*sin(a)),.5,.5); legs(r,.1,-.15,.3,.1); face(r,wide=1,sad=1,open=1)
            elif mode=='sad': droop(r,t)
            elif mode=='look': idle(r,t,.5); P(r,'head',-.25); arms(r,(1.3,-.1),(.2,.1),1.3,.2); face(r,wide=1,open=.6)
            else: cheer(r,t)
def chest(r,z=3.1): bpy.context.view_layer.update(); return r.matrix_world@V((0,0,z))
def hand(r,S):
    bpy.context.view_layer.update(); return tuple(r.matrix_world@(r.pose.bones['armL.'+S].tail))
def king(t,x,y,z=0,dir=(0,-1),line=None,**f):
    put(KING,x,y,z,dir=dir,sc=KS); a=t*1.6; P(KING,'torso',.03*sin(a)); P(KING,'head',.08,.02*sin(a*.7)); arms(KING,(.15,.28+.03*sin(a)),(.15,.28+.03*sin(a)),.35,.35); legs(KING,.1,-.12,.1,.1); lift(KING,.05*sin(a))
    f.setdefault('smile',.8); f.setdefault('angry',1); f['open']=f.get('open',0)+(talk(t,line) if line else 0); face(KING,**f); motes(VM,t,x,y,z,3.0,8,.12,.3); galpha(SM['v'],.55,5)
def smoke(t,x,y,z=0,r=5,h=2.0,k=1):
    u=SMK.u; f=(u[:,0]+t*.16*(.6+u[:,1]))%1; a=u[:,2]*2*pi+t*.5; R=r*(.25+.85*f); SMK.set(np.stack([x+np.cos(a)*R,y+np.sin(a)*R,z+.1+h*f*u[:,3]],1),k*(.45+1.1*u[:,4])*np.sin(np.pi*np.clip(f+.08,0,1)))
AUR=1.0
def town_auras(t,k=1):
    for q in 'rgb': galpha(SM[q],k*(.75+.15*sin(t*5+ord(q))),4.5)
CITY=lambda:bpy.context.view_layer.update() or [tuple(r.matrix_world@V((0,0,3.6))) for r in NP]+[(0,14,4)]

# ---- shots: (start, function(t, u)); u runs 0..1 inside the shot. Cameras truck, arc, crane or hold; none push in.
def S_town(t,u):
    mood('day'); crowd(t,'day'); town_auras(t); put(MAYOR,0,44,1.6,dir=(0,-1),sc=1); idle(MAYOR,t); put(BAKER,-10,8.2,0,dir=(1,-.3),sc=1); idle(BAKER,t); put(BULLY,4,3,0,dir=(-1,-.4),sc=1); idle(BULLY,t)
    k=ss(u,-.15,1.05); shoot((lerp(-10,-3.5,k),-31,lerp(19,9.5,k)),(0,22,lerp(9.5,11.5,k)),27); motes(DUST,t,0,-12,1,16,14,.05,.06); birds(t); leaves(t,0,-14,14)
def S_power(t,u):   # one truck past three citizens; each aura fires on its word
    mood('day'); crowd(t,'day',(0,6,1,2,3,4,12)); X=(-6,0,6); Y=-1
    for i,(r,ln) in enumerate(((NP[0],'red'),(NP[6],'gold'),(NP[1],'blue'))):
        put(r,X[i],Y,0,dir=(0,-1),sc=1); idle(r,t); k=pop(t,T[ln][0]-.05)
        if i==0: arms(r,(.35*k,.9*k),(.35*k,.9*k),1.9*k,1.9*k); face(r,t,angry=.8,smile=1)
        if i==1: P(r,'armU.R',.12); P(r,'armL.R',0); P(r,'armU.L',.2,.5*k); P(r,'armL.L',1.6*k); P(r,'head',-.12*k); face(r,t,smile=.7)
        if i==2: arms(r,(.8*k,0),(.8*k,0),.9*k,.9*k); P(r,'head',.25*k); P(r,'torso',.08*k); face(r,t,sad=1,frown=.9)
        galpha(SM['rgb'[i]],.95*k*(.9+.1*sin(t*21)),6)
    a=T['gold'][0]; b=T['blue'][0]; x=lerp(-6,0,ss(t,a-.28,a+.24))+lerp(0,6,ss(t,b-.28,b+.24)); shoot((x-1.2,-12.8,3.0),(x,Y,3.35),44,(x,Y,3),1.6)
    if t<a+.1: flames(t,-6,Y,0,1.55,6.6,min(1,pop(t,T['red'][0]-.05))); 
    k=pop(t,a-.05); 
    if a-.1<t<b+.1: rays(t,0,Y+1.2,3.4,9,1.2*k); motes(GM,t,0,Y,0,2.3,7,.09,.3,k)
    if t>b-.1: bolts(t,6,Y,.3,1.7,5)
    alight(0,(-6,-3,4),500*(t<a+.2),RED); alight(1,(0,-3,4.5),700*k*(t<b+.2),GOLD); alight(2,(6,-3,3),450*(t>b),BLUE)
    key((x-5,-9,8),(x,Y,3.5),420); rim((x+5,6,9),(x,Y,4),900)
def hero_lights(x=0,y=0,e=1,s=1): key((x-4.5*s,y-7,8),(x,y,4),430*e); rim((x+4.5*s,y+5,8.5),(x,y,4.4),1100*e)
def S_me(t,u):
    leaves(t,0,3,11)
    mood('day'); crowd(t,'day',(4,9,10,16,17,18,19)); town_auras(t,.8); put(HERO,0,-2,0,dir=(0,-1),sc=1); idle(HERO,t); k=ss(t,T['none'][0]-.2,T['none'][0]+.35); q=T['me'][0]
    P(HERO,'head',.36*k-.05*(1-k),0,-.18*(1-k)*ss(t,q-.1,q+.25)); arms(HERO,(.75*k+.9*(1-k)*ss(t,q-.1,q+.2),.02),(.75*k,.02),1.05*k+1.4*(1-k)*ss(t,q-.1,q+.2),1.05*k); face(HERO,t,sad=1.4*k,frown=1.3*k,wide=.6*(1-k)); sweat(t,HERO,k)
    shoot((lerp(-2.6,2.0,ss(u,-.1,1.1)),-12.2,3.9),(0,-2,3.85),50,(0,-2.6,4.4),1.8); hero_lights(0,-2)
def S_laugh(t,u):
    mood('day'); crowd(t,'ring'); town_auras(t,.8); put(HERO,0,-1,0,dir=(-.25,-1),sc=1); idle(HERO,t,.3); P(HERO,'head',.3,0,-.15); P(HERO,'torso',.1); arms(HERO,(.1,-.02),(.1,-.02),.2,.2); face(HERO,t,sad=1.5,frown=1.5,wide=.3,lookL=.6); sweat(t,HERO)
    put(BULLY,3.6,3.4,0,dir=(-.8,-1),sc=1.08); laugh(BULLY,t); k=ss(t,T['kid'][0]-.3,T['kid'][0]); P(BULLY,'armU.R',lerp(.7,1.5,k),.05); P(BULLY,'armL.R',lerp(1.5,.05,k)+.06*sin(t*13))
    face(BULLY,smile=1.3,angry=.9,open=.4+1.1*talk(t,'kid') if k>.5 else 1.3); shoot((lerp(-4.6,-2.2,ss(u,0,1)),-15.5,5.2),(1.0,1,3.5),42,(1,0,4),3.2); hero_lights(0,-1); alight(0,(4,2,4),250,RED)
def S_mayor(t,u):
    mood('day'); Z=2.85; Y=48.6; put(MAYOR,0,Y,Z,dir=(0,-1),sc=1.15); idle(MAYOR,t); k=pop(t,T['mayor'][0]+.55,.5); P(MAYOR,'head',-.12); arms(MAYOR,(.1,1.15*k),(.1,1.15*k),.35*k,.35*k); face(MAYOR,t,smile=1,open=.15); galpha(SM['g'],.95*max(.35,k),8)
    rays(t,0,Y+1.4,Z+4,19,1.7*k,1.6); halos(t,0,Y,Z+3.4,2.6,1.6*k,GOLD); motes(GM,t,0,Y-1,Z-1,4.5,11,.13,.3); alight(0,(0,Y-4,Z+6),2600*k,GOLD); alight(1,(0,Y+2,Z+5),1500*k,GOLD)
    for n,i in enumerate((2,3,5,7,9,11,12,14)):
        r=NP[i]; x=(-1 if n%2 else 1)*(3.0+(n//2)*1.6); y=41-(n//2)*1.1; CROWD.clear(); put(r,x,y,0,dir=(-x*.05,1),sc=.95); idle(r,t,.5); h=ss(t,T['mayor'][0]+1.2+.09*n,T['mayor'][0]+1.6+.09*n); P(r,'torso',-.12*h); P(r,'head',.1*h,0,.5*h*(1 if n%2 else -1)); arms(r,(2.0*h,-.25*h),(.3*h,.1),1.25*h,.4*h); face(r,blink=1)
    shoot((lerp(1.3,-1.3,ss(u,-.1,1.1)),31.6,3.8),(0,46,6.7),31); key((-6,38,10),(0,Y,6),500)
def S_bully(t,u):
    mood('day'); crowd(t,'day',(3,9,16,17,18,19)); put(BULLY,0,0,0,dir=(0,-1),sc=1.12); idle(BULLY,t); k=pop(t,T['bully'][0]+.35,.3); b=sin(t*8)*.04; a=max(0,sin((t-T['bully'][0]-1.0)*9))*(t>T['bully'][0]+1.0)
    arms(BULLY,(.95*k+b,.18),(.95*k-b+.35*a,.18-.2*a),1.55*k-.9*a,1.55*k); P(BULLY,'torso',.1); P(BULLY,'head',.05,0,.1*sin(t*3)); legs(BULLY,.2,-.2,.1,.1); face(BULLY,t,angry=1.2,smile=.9,open=.35*k)
    fists(t,[hand(BULLY,'L'),hand(BULLY,'R')]); galpha(SM['r'],.6*k,5); alight(0,(0,-3.2,4),900*k*(1+.2*sin(t*23)),(1,.3,.08)); shoot((lerp(3.4,1.2,ss(u,0,1)),-10.8,1.3),(0,0,4.3),37,(0,-1,4),3,.07); hero_lights(0,0,.8,-1)
def S_baker(t,u):
    mood('day'); crowd(t,'day',(0,4,13,15)); x,y=-10.6,7.6; put(BAKER,x,y,0,dir=(1,-.55),sc=1); idle(BAKER,t,1.3); a=t*6; arms(BAKER,(1.1+.25*sin(a),.1),(1.1-.25*sin(a),.1),.8,.8); P(BAKER,'head',-.1,0,.12*sin(t*3)); face(BAKER,t,smile=1,open=.35+.2*sin(a))
    put(NP[0],x+5.4,y-1.6,0,dir=(-1,.3),sc=.95); idle(NP[0],t); arms(NP[0],(.9,.0),(.9,0),.9,.9); face(NP[0],t,smile=1)
    halos(t,x,y,2.4,2.3,.35,BLUE); bolts(t,x,y,.4,1.9,5.2); galpha(SM['b'],.75,6); alight(0,(x+2,y-3,4),420*(1+.4*sin(t*31)),BLUE); shoot((x+8.6,lerp(-7.2,-4.6,ss(u,0,1)),3.6),(x+.9,y,3.6),42,(x,y,4),2.6); key((x+7,y-8,8),(x,y,4),450); rim((x+3,y+6,8),(x,y,4.5),500)
def S_nothing(t,u):   # small and alone, high angle
    leaves(t,0,3,11)
    mood('day'); crowd(t,'day',(4,9,10,11,16,17,18,19,0)); town_auras(t,.8); put(HERO,0,-1,0,dir=(0,-1),sc=1); idle(HERO,t,.4); P(HERO,'torso',.13); P(HERO,'head',.33); arms(HERO,(.25,-.02),(.25,-.02),.1,.1); face(HERO,t,sad=1,frown=1)
    shoot((lerp(5,3,ss(u,0,1)),-13.5,lerp(10,12,ss(u,0,1))),(0,2.2,2.2),36); hero_lights(0,-1,.7)
def S_came(t,u):
    k=ss(t,T['came'][0]-.25,T['came'][0]+.75); mood('day','dark',k); crowd(t,'panic'); town_auras(t,.7); a=ss(t,T['came'][0]+.1,T['came'][0]+1.05); z=lerp(30,0,a*a*(1.0)); king(t,0,14,z); P(KING,'armU.L',-.2,lerp(1.2,.35,a)); P(KING,'armU.R',-.2,lerp(1.2,.35,a)); smoke(t,0,14,max(0,z-3),lerp(4,8,a),3,1.5)
    beam(0,14,3.5,.8*k*(1-.5*a),VIO); alight(0,(0,10,z+6),3500*k,VIO); rim((6,24,16),(0,14,z+5),5000*k,(.5,.4,1)); storm(t,0,34,34,75,k); HIT=T['came'][0]+1.05; fl=(.5+.5*sin(int(t*9)*7.3))*k; bg.inputs[1].default_value+=.9*fl*(fl>.75); STORM.o.data.materials[0].node_tree.nodes["em"].inputs[0].default_value=(.72,.5,1,1)
    if t>HIT: STORM.o.data.materials[0].node_tree.nodes['em'].inputs[0].default_value=(.72,.5,1,1); rings(t,0,14,.4,HIT,22,.35); galpha(M_['ring'],.6,4); ROCK.set(np.stack([np.cos(ROCK.u[:,0]*2*pi)*(3+(t-HIT)*(4+9*ROCK.u[:,1])),14+np.sin(ROCK.u[:,0]*2*pi)*(3+(t-HIT)*(4+9*ROCK.u[:,1])),np.maximum(.1,(t-HIT)*(9+9*ROCK.u[:,2])-14*(t-HIT)**2)],1),.12+.3*ROCK.u[:,3]**2,t*8*(ROCK.u[:,5]-.5));
    shoot((lerp(-4.5,1.5,u),-11,1.4),(0,14,lerp(11,7.2,ss(t,T['came'][0]+.3,T['came'][0]+1.1))),30)
def S_stole(t,u):
    fog(t)
    mood('dark'); crowd(t,'drain',(13,14,15,16)); a,b=T['stole'][0]-.1,T['gone'][1]-.1; town_auras(t,1-ss(t,a+.5,b-.2)); k=pop(t,a,.6); king(t,0,4,1.2*ss(t,a,a+1),open=.6); arms(KING,(.3,1.9*k),(.3,1.9*k),.25,.25); P(KING,'head',-.25); smoke(t,0,4,0,8,2,1.3)
    halos(t,0,4,6,3.4,1.5,VIO); streams(CITY(),(0,3.4,7.4),t,a,b); g=ss(t,a+.4,b); alight(0,(0,-1,8),3800*g,VIO); alight(1,(0,4,12),1500*g,(1,.4,.3)); shoot((lerp(-7,7,ss(u,-.1,1.1)),-21,6.5),(0,4,6.2),32); rim((0,20,16),(0,4,6),4000,(.45,.4,1)); key((-9,-12,12),(0,4,5),1500,(.55,.6,1))
def S_dark(t,u):
    fog(t)
    MOOD['pre']=MOOD['dark'][:7]+(4,10)+MOOD['dark'][9:]; k=ss(t,T['dark'][0]+.05,T['dark'][0]+.7); mood('pre','dark',k+.22*(k<1)*(sin(t*61)>.2)*(1-k)); crowd(t,'sad'); king(t,0,30); smoke(t,0,24,0,9,2,1.5); alight(0,(0,24,9),1800,VIO)
    shoot((lerp(5,3,u),-27,lerp(12,15,ss(u,0,1))),(0,20,9),27); key((-14,-20,24),(0,8,0),5000,(.4,.5,1))
def duo_light(e=1): key((-6,-7,9),(0,0,4),1000*e,(.6,.68,1)); rim((5,8,10),(0,0,5),1800*e,(.55,.35,1))
def S_point(t,u):
    fog(t)
    mood('dark'); crowd(t,'sad'); put(HERO,.95,-4.5,0,dir=(-.1,1),sc=1); idle(HERO,t,.4); face(HERO,t); p=ss(t,T['point'][0]-.1,T['point'][0]+.3); n=ss(t,T['next'][0]-.15,T['next'][0]+.1); king(t,-.4,7,0,dir=(.05,-1),line='next',open=.5*abs(sin(t*11))*(1-n)); arms(KING,(.2,.3),(1.42*p,.05),.4,.12); P(KING,'head',.1-.22*(1-n)*p,0,.0); P(KING,'torso',.08*n+.03*sin(t*13)*(1-n))
    smoke(t,1.2,8,0,6,2,1.2); alight(0,(0,3,8),1500,VIO); shoot((lerp(-3.0,-2.2,u),-13.2,5.2),(.1,6,5.4),36,(-.4,6,6),4); key((-7,-4,11),(1,7,6),2200,(.6,.62,1)); rim((5,-1,8),(0,-4.5,4),700,(.5,.5,1))
def reach(t,stop=1.0,sh=0):   # king looms at -X facing +X, hero at +X facing him
    a=ss(t,T['reach'][0]-.05,T['reach'][1]+.05); q=sh*(.035*sin(t*47)+.025*sin(t*71)); put(HERO,2.25,0,0,dir=(-1,0),sc=1); idle(HERO,t,.3); king(t,lerp(-4.1,-2.0,a),0,0,dir=(1,0)); P(KING,'torso',.24*a); arms(KING,(lerp(.3,1.3,a)+q,-.06+q),(-.25*a,.3),lerp(1.2,.1,a)+q*1.5,.35); P(KING,'head',.12); legs(KING,.45*a,-.4*a,.3*a,.2)
def S_reach(t,u):
    fog(t)
    mood('dark'); crowd(t,'sad',(4,5,6,7,8,14,15,16)); reach(t); k=ss(t,T['stop'][0],T['stop'][0]+.12); P(HERO,'head',-.22,0,0); P(HERO,'torso',-.08*(1-k)); face(HERO,wide=.7*(1-k),sad=.6*(1-k)); face(KING,angry=1,smile=1-k,open=.4*(1-k),wide=k); smoke(t,-4,2,0,5,1.6,1); alight(0,(-1,-3,5),700,VIO)
    shoot((lerp(4.5,7.5,ss(u,0,1)),-18,4.6),(-.5,0,4.3),33,(0,0,4),4); duo_light(1.5); 
    if k: motes(WM,t,2.4,0,0,2.4,6,.045*k,.1)
def S_shake(t,u):
    awaken(.12+.1*sin(t*30))
    mood('dark'); reach(t,1,1); P(HERO,'head',-.18); face(HERO,t); face(KING,wide=1.1,open=.5,sad=1); smoke(t,-5,3,0,4,1.6,1); motes(WM,t,2,0,0,2.2,6,.06,.12); alight(0,(.6,-1.6,4),260,WHT); shoot((lerp(4.2,5.4,ss(u,0,1)),-13,4.9),(-.2,0,4.6),38,(.2,-.3,4),2.6); duo_light(1.2); key((-4,-7,8),(0,0,4.5),700,(.7,.74,1))
def S_reveal(t,u):   # face; the air itself starts to bend (warp added in finish.py)
    fog(t,0,4,14)
    awaken(.75*ss(t,T['invis'][0]-.1,T['invis'][0]+.5))
    mood('dark'); crowd(t,'sad',(9,10,11,3,4)); put(HERO,0,-2,0,dir=(0,-1),sc=1); idle(HERO,t,.3); k=ss(t,T['invis'][0]-.1,T['invis'][0]+.3); P(HERO,'head',lerp(.3,-.06,k)); P(HERO,'torso',.05*(1-k)-.03*k); arms(HERO,(.12,.05+.13*k),(.12,.05+.13*k),.1+.3*k,.1+.3*k); face(HERO,blink=1-k if t<T['invis'][0]+.3 else max(0,1-abs(t-T['invis'][1]+.1)/.07)*.9,angry=.55*k,wide=.15*k)
    motes(WM,t,0,-2,-.2,3.2,8,.06*(.3+k),.13+.1*k); shoot((lerp(1.9,-1.5,ss(u,-.1,1.1)),-9.6,4.35),(0,-2,4.15),56,(0,-2.6,4.6),2); key((-4,-8,7.5),(0,-2,4.4),lerp(330,600,k),(.78,.82,1)); rim((4,3,8.5),(0,-2,4.6),lerp(900,1700,k),(.7,.75,1))
def S_strong(t,u):
    fog(t)
    awaken(.8)
    mood('dark','white',.18*u); crowd(t,'look'); put(HERO,0,0,0,dir=(0,-1),sc=1); idle(HERO,t,.5); arms(HERO,(-.05,.3),(-.05,.3),.35,.35); P(HERO,'head',-.08); face(HERO,t,angry=.6); king(t,0,11,0,wide=1,smile=0,sad=1,angry=0,open=.6); P(KING,'torso',-.15); arms(KING,(1.2,.3),(1.2,.3),1.2,1.2)
    motes(WM,t,0,0,0,7,12,.1,.3); RING.set([[(cos(a)*R,sin(a)*R,.12) for a in np.linspace(0,2*pi,49)] for R in [((t*.75+i/3)%1)*13+.1 for i in range(3)]],[np.full(49,.07*(1-((t*.75+i/3)%1))) for i in range(3)],True); galpha(M_['ring'],.6,4); shoot((17*sin(lerp(-.5,.5,ss(u,-.1,1.1))),-17*cos(lerp(-.5,.5,ss(u,-.1,1.1))),2.6),(0,0,4.9),33); duo_light(1.3); alight(0,(0,-2,1),400*u,WHT)
def S_crack(t,u):
    awaken(.95)
    k=ss(t,T['crack'][0]-.02,T['crack'][0]+.75); mood('dark','white',.2+.15*u); crowd(t,'look'); put(HERO,0,0,0,dir=(0,-1),sc=1); idle(HERO,t,.4); arms(HERO,(-.1,.42),(-.1,.42),.4,.4); legs(HERO,.12,-.12,0,0); P(HERO,'head',.02); face(HERO,angry=1); cracks(k,.6+.4*sin(t*20)*.3+.4*u); debris(t,T['crack'][0]+.05,.55)
    motes(WM,t,0,0,0,6,9,.09,.5); alight(0,(0,-3.5,.8),700*k,WHT); shoot((lerp(4.5,-1.0,u),-15,1.5),(0,0,3.1),36); duo_light(1.2)
def S_moon(t,u):
    awaken(1)
    k=ss(t,T['moon'][0]+.1,T['moon'][0]+.8); mood('dark','white',.35+.5*k); emi(E['moon'],lerp(.7,6,k),tuple(lerp(a,1,k) for a in(.6,.3,.75))); emi(E['crater'],lerp(.4,3.8,k),(1,1,1)); put(HERO,0,4,0,dir=(0,1),sc=1); idle(HERO,t,.4); P(HERO,'head',-.3); arms(HERO,(0,.35),(0,.35),.3,.3); face(HERO); crowd(t,'sad',(0,1,4,5,6,14,15,16,17,18,19)); motes(WM,t,0,4,0,8,15,.12,.35)
    shoot((lerp(-1.6,-2.4,u),-10,2.5),(6.4*ss(u,-.2,.8),40,lerp(10,24,ss(u,-.2,.8))),30); rim((-4,-4,9),(0,4,4),900,(.7,.8,1))
def blast(t): return T['sun'][0]+.62
def S_sun(t,u):
    awaken(1,ss(t,blast(t)-.05,blast(t)+.35))
    b=blast(t); c=ss(t,T['sun'][0]-.1,b); k=ss(t,b,b+.18); f=ss(t,b,b+1.9); mood('dark','white',min(1,.55+.45*k)); crowd(t,'look',tuple(range(10,20))); put(HERO,0,0,1.6*c+1.0*k,dir=(0,-1),sc=1); idle(HERO,t,.4)
    arms(HERO,(lerp(.9*c,-.35,k),lerp(-.1,1.25,k)),(lerp(.9*c,-.35,k),lerp(-.1,1.25,k)),lerp(1.5*c,.15,k),lerp(1.5*c,.15,k)); P(HERO,'head',lerp(.4*c,-.28,k)); P(HERO,'torso',lerp(.25*c,-.2,k)); legs(HERO,.25,-.1,.55,.25); face(HERO,angry=1,blink=.8*(1-k),open=.9*k,wide=.3*k)
    g=max(0,t-b); king(t,2.5,9+20*(1-math.exp(-1.6*g))*(g>0),2.4*sin(min(pi,g*1.7)),wide=1,smile=0,angry=0,sad=1,open=1); P(KING,'torso',-.55*k); arms(KING,(1.6*k,.9),(1.6*k,.9),.9,.9); legs(KING,.7*k,.4*k,.3,.3)
    cracks(1,1+.6*k); debris(t,T['sun'][0]-.8,1.3); R=.1+1*c*3.2*(1-k)+k*(3+36*(1-math.exp(-1.5*g)))
    for o,q in((DOME,1),(CORE,.55)): o.hide_render=False; o.location=(0,0,4.6); o.scale=(R*q,)*3
    galpha(M_['dome'],.42*(1-.8*f),lerp(2,6,k)); galpha(M_['core'],.10*(1-.7*f),1.6); galpha(SM['w'],.0); 
    if k: storm(t,0,0,26,46,1.4,5,7,.11); STORM.o.data.materials[0].node_tree.nodes['em'].inputs[0].default_value=(1,.9,.62,1)
    if k: rings(t,0,0,.5,b,27,.55); galpha(M_['ring'],.8*(1-.5*f),7); az=lerp(.4,-.5,ss(u,-.05,1.1)); beam(-6*sin(az),6*cos(az),3.4*(1-.55*f),.5); halos(t,0,0,4.0,3.4,.5*k); rays(t,-3*sin(az),3*cos(az),6,34*k,1.5*(1-.45*f),2.6)
    u_=WM.u; q=(u_[:,0]+(t-b)*.5*k)%1; a=u_[:,1]*2*pi; e=(u_[:,2]-.35)*1.7; D=np.where(True,(1-q)*8*(1-k)+q*30*k,0)+.8; WM.set(np.stack([np.cos(a)*np.cos(e)*D,np.sin(a)*np.cos(e)*D,np.abs(4.5+np.sin(e)*D)],1),.08*(.4+u_[:,3])*(c+k)*np.where((np.sin(a)<-.5)&(D>5),0,1))   # none between lens and hero
    alight(0,(0,-6,7),500*c+1500*k*(1-.45*f),WHT); alight(1,(0,3,9),12000*k*(1-.4*f),(1,.82,.5)); shoot((21*sin(lerp(.4,-.5,ss(u,-.05,1.1))),-21*cos(lerp(.4,-.5,ss(u,-.05,1.1))),lerp(3.4,2.4,k)),(0,2,lerp(5.2,7.0,k)),32); duo_light(.9)
def S_imp(t,u):
    mood('white'); put(KING,0,0,0); king(t,0,14,0,dir=(0,-1),line='imp',wide=1.5,smile=0,sad=1.4,angry=.2); sweat(t,KING); s=.03*sin(t*37); P(KING,'torso',-.12+s); P(KING,'head',-.05+s,0,.12*sin(t*5)); arms(KING,(1.5+s,.35),(1.9-s,.1),1.1,1.55); legs(KING,.6,-.3,.8,.6); lift(KING,-.35); smoke(t,0,15,0,5,2,1.0); u_=VM.u; f=(u_[:,0]+t*.9)%1; VM.set(np.stack([(u_[:,1]-.5)*5,14+f*11,1+u_[:,2]*8],1),.2*np.sin(np.pi*f))   # his shadow blows off him
    motes(WM,t,0,8,0,7,9,.09,.4); alight(0,(0,5,5),2600,(1,.86,.6)); shoot((lerp(2.4,1.0,u),-1.2,2.4),(0,14,5.9),45,None,2,-.08); rim((-6,22,12),(0,14,6),2500,(.6,.4,1)); key((3,3,7),(0,14,6),2200,(1,.88,.65)); crowd(t,'sad',(3,4,9,10,11,12,16,17,18,19,1,2,13,14,0,15))
def S_smile(t,u):
    awaken(1,1)
    mood('white'); crowd(t,'look',(9,10,11,3,4,14,15)); put(HERO,0,-2,0,dir=(0,-1),sc=1); idle(HERO,t,.6); k=ss(t,T['smile'][0]-.05,T['smile'][0]+.45); h=T['hiding'][0]; P(HERO,'head',-.04,.09*ss(t,h-.1,h+.25),.12*sin(max(0,t-h)*9)*max(0,1-(t-h)*2.2)*(t>h)); arms(HERO,(.05,.12),(.05,.12),.25,.25)
    face(HERO,t,smile=1.1*k,open=.75*talk(t,'hiding'),angry=.35); motes(WM,t,0,-1,0,3.6,8,.08,.3); motes(GM,t,0,1,0,5,9,.09,.25); rays(t,0,1.5,4.5,12,.9,1.4); shoot((lerp(-1.8,1.5,ss(u,-.1,1.1)),-10,4.2),(0,-2,4.1),54,(0,-2.6,4.6),2.2); key((-4,-8,7.5),(0,-2,4.4),560,(1,.9,.74)); rim((4,3,8.5),(0,-2,4.6),2000,(1,.86,.6))
def S_back(t,u):
    awaken(1,1)
    a,b=T['back'][0]-.25,T['back'][1]-.05; mood('white','night',ss(u,.2,1)); crowd(t,'look'); k=ss(t,a+.8,b); [r.location.__setitem__(1,-200) for r in NP[13:17]]; town_auras(t,k); put(HERO,0,4,0,dir=(0,-1),sc=1); idle(HERO,t,.5); q=pop(t,a,.6); arms(HERO,(.3,2.2*q),(.3,2.2*q),.15,.15); P(HERO,'head',-.3); face(HERO,smile=1,open=.3); streams(CITY(),(0,4,13),t,a,b,True); CORE.hide_render=False; CORE.location=(0,4,13); CORE.scale=(2.4*(1-.6*k),)*3; galpha(M_['core'],.7,9); alight(0,(0,0,13),4500,WHT); motes(GM,t,0,4,0,13,15,.12,.2)
    if k>.6: 
        for i,r in enumerate(NP): cheer(r,t) if (i*.37)%1<(k-.6)*2.5 else None
    shoot((lerp(6,-6,ss(u,-.1,1.1)),-24,7.5),(0,4,7.2),30); key((-9,-14,12),(0,4,4),1800)
def S_lit(t,u):
    awaken(.6,1)
    k=ss(t,T['lit'][0]-.05,T['lit'][0]+.75); MOOD['pre2']=MOOD['night'][:7]+(.1,.2)+MOOD['night'][9:]; mood('pre2','night',k); crowd(t,'cheer'); town_auras(t); put(HERO,0,4,0,dir=(0,-1),sc=1); idle(HERO,t); face(HERO,t,smile=1); put(BAKER,-6,1,0,dir=(.6,-1),sc=1); cheer(BAKER,t); put(MAYOR,5.5,9,0,dir=(-.3,-1),sc=1); cheer(MAYOR,t); motes(GM,t,0,10,2,20,22,.16,.12); alight(0,(0,0,9),2200*k,(1,.75,.4)); shoot((lerp(-4,-8,ss(u,0,1)),-29,lerp(8,17,ss(u,0,1))),(0,20,10),27)
def S_day(t,u):   # walking tall, tracked from the front; the town greets him
    awaken(.25,0)
    mood('night'); a=T['day'][0]; y=10-(t-a)*3.1; crowd(t,'happy',tuple(range(16))); town_auras(t,.8); put(HERO,0,y,0,dir=(0,-1),sc=1); walk(HERO,t*6.6,.5); P(HERO,'head',-.05,0,.22*sin(t*1.7)); face(HERO,t,smile=1)
    for n in range(12):
        r=NP[n]; s=1 if n%2 else -1; x=s*(4.6+(n%3)*1.1); yy=13-n*2.1; put(r,x,yy,0,dir=(-s,(y-yy)*.12-.35),sc=.95); idle(r,t); w=ss(t,a+.05*n-.3,a+.05*n+.1); q=sin(t*9+n*2)*.3
        if n%3==2: arms(r,(1.3*w,-.15),(1.3*w,-.15),1.0+.3*abs(q)*2,1.0+.3*abs(q)*2)     # clapping
        else: arms(r,(.1,.05),(.4*w,2.35*w+q),.1,.3)                                        # waving
        face(r,t,smile=1,open=.45)
    put(BULLY,-4.7,4.6,0,dir=(1,.5),sc=1.05); idle(BULLY,t); z=ss(t,a+.9,a+1.4); P(BULLY,'torso',.55*z); P(BULLY,'head',.3*z); arms(BULLY,(.2*z,0),(1.0*z,-.2*z),.1,1.4*z); face(BULLY,t,smile=.4,sad=.7)
    shoot((lerp(1.6,-1.2,ss(u,0,1)),y-13.5,4.3),(0,y,3.9),42,(0,y,4),3.5); key((-5,y-8,9),(0,y,4),700); rim((5,y+6,9),(0,y,4.5),1500,(.5,.65,1)); motes(GM,t,0,y,0,8,11,.08,.15)
def S_end(t,u):   # alone under the white moon, then he looks back at us
    awaken(.9*ss(t,T['see'][0]+.2,T['see'][0]+.8),0)
    mood('night'); a=T['see'][0]; k=ss(t,a-.25,a+.45); put(HERO,0,8,0,yaw=lerp(pi,.32,k)); idle(HERO,t,.7); P(HERO,'head',lerp(-.25,0,k),0,-.18*k); arms(HERO,(.05,.08),(lerp(.05,.62,ss(t,a+.3,a+.8)),.02),.15,lerp(.15,1.75,ss(t,a+.3,a+.8))); face(HERO,t,smile=.95*k,wide=.15*k); kk=ss(t,a+.35,a+1.0); motes(WM,t,0,8,0,3.6,8,.04+.03*kk,.16); motes(GM,t,0,14,0,16,16,.12,.1)
    shoot((lerp(2.2,-1.6,ss(u,-.1,1.05)),-6.5,2.3),(.9,8,6.3),33,(0,8,4),4); key((-4,0,8),(0,8,4.2),650,(1,.85,.65)); rim((4.5,13,9),(0,8,4.6),1900,(.75,.84,1)); emi(E['moon'],2.6,(1,1,1))
SHOTS=[(0,S_town),('red',S_power),('me',S_me),('laugh',S_laugh),('mayor',S_mayor),('bully',S_bully),('baker',S_baker),('nothing',S_nothing),('came',S_came),('stole',S_stole),('dark',S_dark),('point',S_point),('reach',S_reach),('shake',S_shake),('missing',S_reveal),('strong',S_strong),('crack',S_crack),('moon',S_moon),('sun',S_sun),('imp',S_imp),('smile',S_smile),('back',S_back),('lit',S_lit),('day',S_day),('power',S_end)]
TS=[0 if a==0 else T[a][0]-(.3 if a=='came' else .1) for a,_ in SHOTS]+[END]
def clear_view():   # ease passers-by sideways out of the camera's line to its subject
    c=V(cam.location); d=cam.matrix_world.to_quaternion()@V((0,0,-1)); d.z=0; L=min(17,(cam.data.dof.focus_distance if cam.data.dof.use_dof else 10))+3.5; d.normalize(); n=V((d.y,-d.x,0))
    for r in CROWD:
        if r.children[0].hide_render: continue
        q=r.location-c; f=q.dot(d); s=q.dot(n)
        if -2<f<L:
            need=2.6+max(0,f)*.42; k=min(1,(L-f)/3)
            if abs(s)<need: r.location+=n*((need if s>=0 else -need)-s)*k
CROWD=[]
def state(t):
    CROWD.clear()
    i=max(k for k in range(len(SHOTS)) if TS[k]<=t+1e-6)
    for o in FX: o.hide_render=True
    NOW[0]=t; awaken(0)
    for r in ALL: r.location=(0,-200,0); r.children[0].hide_render=True
    for o in(*AL,KEY,RIM): o.data.energy=0
    for m in SM.values(): galpha(m,0)
    for _ in 0,1: SHOTS[i][1](t,(t-TS[i])/(TS[i+1]-TS[i])); bpy.context.view_layer.update()   # twice: ribbons and streams read the camera and rigs this same call moves
    clear_view(); g,h=POWER
    v=C._m['hero_vein'].node_tree.nodes['Principled BSDF'].inputs; v['Base Color'].default_value=(lerp(.03,1,g),lerp(.03,.85,g),lerp(.036,.6,g),1); v['Emission Color'].default_value=(1,.82,.5,1); v['Emission Strength'].default_value=g*(3.2+.8*sin(t*9))
    m=[n for n in C._m['Hero_hair'].node_tree.nodes if n.type=='MIX'][0]; m.inputs[6].default_value=(*[lerp(a,b,h) for a,b in zip((.0055,.005,.007),(.42,.42,.5))],1); m.inputs[7].default_value=(*[lerp(a,b,h) for a,b in zip((.018,.017,.023),(.95,.95,1))],1)
    i_=C._m['iris0.160.150.24'].node_tree.nodes['Principled BSDF'].inputs; i_['Emission Color'].default_value=(1,.8,.4,1); i_['Emission Strength'].default_value=g*2.5
    for r,wind in((HERO,.12+.75*g),(KING,.3)):   # cloth follow-through
        for S,o in(('L',0),('R',1.3)):
            sw=sin(t*(3.2+4*wind)+o)*(.06+.13*wind); mv=.55*max(0,r.pose.bones['legU.'+S].rotation_euler.x if 0 else abs(sin(t*6.6+o)))*(SHOTS[i][0]=='day')
            P(r,'tail.'+S,-(.05+.55*wind*(r is HERO)+sw+.35*mv),.10*wind+.05*sin(t*2.3+o)); P(r,'tip.'+S,-(.05+.4*wind*(r is HERO)+1.3*sin(t*(3.2+4*wind)+o-1.1)*(.07+.15*wind)))
    bpy.context.view_layer.update()
    for k in SM: galpha(SM2[k],.3*SM[k].node_tree.nodes['al'].inputs[1].default_value)
    for r,k,o in SHO:
        for x in o: x.hide_render=r.children[0].hide_render or SM[k].node_tree.nodes['al'].inputs[1].default_value<.02
    p=world_to_camera_view(SC,cam,HERO.matrix_world@V((0,0,3.6))); return i,(round(p.x,4),round(p.y,4),round(p.z,2))
R=SC.render; R.engine='BLENDER_EEVEE'; SC.eevee.taa_render_samples=int(os.environ.get('SAMPLES',8)); SC.eevee.shadow_resolution_scale=.5; SC.eevee.shadow_step_count=2; SC.eevee.shadow_ray_count=1; wd.probe_resolution='256'
for o in AL+[RIM]: o.data.use_shadow=False
SC.view_settings.view_transform='AgX'; SC.view_settings.look='AgX - Punchy'; SC.view_settings.exposure=.25; R.fps=FPS; R.resolution_x,R.resolution_y=1080,1920; R.image_settings.file_format='JPEG'; R.image_settings.quality=95
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0] in('render','times'):
        os.makedirs(a[1],exist_ok=True); n=int(END*FPS)
        fr=[int(float(x)*FPS) for x in a[2].split(',')] if a[0]=='times' else range(int(a[2]),min(int(a[3]),n),int(a[4])); R.resolution_percentage=int((a[3:] if a[0]=='times' else a[5:])[0]) if (a[3:] if a[0]=='times' else a[5:]) else 100
        for f in fr:
            p=f'{a[1]}/{f:05d}.jpg'
            if os.path.exists(p): continue
            i,h=state(f/FPS); json.dump([i,h],open(p[:-3]+'json','w')); R.filepath=p[:-4]+'_tmp.jpg'; q=time.time(); bpy.ops.render.render(write_still=True); os.replace(R.filepath,p); print('frame',f,SHOTS[i][1].__name__,round(time.time()-q,2),flush=True)
    if a[0]=='blend': import bake; bake.bake(a[1],state,FX,END,FPS,[(t,f.__name__[2:]) for t,(_,f) in zip(TS,SHOTS)],W+'/mix.wav')
