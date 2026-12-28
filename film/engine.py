"""Shared stage: sky, lights, camera, posing, cast, effects and the frame loop. A film defines SHOTS and calls main(SHOTS).
usage: film.py render OUT START END STEP [scale%] | film.py times OUT t,t,t [scale%] | film.py blend OUT.blend
"""
import bpy, sys, os, json, math, random, time
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import chars as C, importlib
town=importlib.import_module(os.environ.get('TOWN','town'))   # each film brings its own places
K_=importlib.import_module(os.environ.get('CAST','chars'))   # ... and its own people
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
NOW=[0]; WARP=[None]   # WARP: point the air bends around, told to finish.py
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
HERO=cast(K_.hero(),.4); MAYOR=cast(K_.mayor(),1.3); BULLY=cast(K_.bully(),2.2); BAKER=cast(K_.baker(),3.7); KING=cast(K_.king(),.0); NP=[cast(K_.npc(i),i*.83+.31) for i in range(20)]
HAIR=[n for n in C._m['Hero_hair'].node_tree.nodes if n.type=='MIX'][0].inputs; HAIR0=[tuple(HAIR[i].default_value)[:3] for i in(6,7)]; IRIS=[m for m in HERO.children[0].data.materials if m.name.startswith('iris')][0]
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
    src=r.children[0]; out=[]; g=bpy.data.node_groups.new('back','GeometryNodeTree')   # slid away from the lens, scaled about it: same outline on screen, never in front of the body
    for io in('INPUT','OUTPUT'): g.interface.new_socket('Geometry',in_out=io,socket_type='NodeSocketGeometry')
    a,b,c=[g.nodes.new(n) for n in('NodeGroupInput','GeometryNodeTransform','NodeGroupOutput')]; b.name='t'; g.links.new(a.outputs[0],b.inputs['Geometry']); g.links.new(b.outputs[0],c.inputs[0]); r['back']=g.name
    for mt,d in((m,.1),(m2,.3)):
        o=src.copy(); o.data=src.data.copy(); o.shape_key_clear(); o.data.materials.clear(); o.data.materials.append(mt); o.data.polygons.foreach_set('material_index',[0]*len(o.data.polygons)); o.data.flip_normals(); SC.collection.objects.link(o)
        dm=o.modifiers.new('d','DISPLACE'); dm.strength=-d; dm.mid_level=0; o.modifiers.new('back','NODES').node_group=g; o.visible_shadow=False; out.append(o)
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
def leaves(t,x,y,r=12,wind=2.2,clear=0):   # clear: none this close to the lens, call after the camera is set
    u=LEAF.u; f=(u[:,0]+t*.13*(.6+u[:,1]))%1; p=np.stack([x+((u[:,2]*2*r+t*wind*(.6+u[:,3]))%(2*r))-r,y+(u[:,4]-.5)*2*r,9*(1-f)+.4*np.sin(t*3+u[:,5]*9)],1); LEAF.set(p,np.tile([.13,.05,.09],(46,1))*(np.linalg.norm(p-np.array(cam.location),axis=1)>clear)[:,None],t*3*(u[:,5]-.5)*3)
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
    NOW[0]=t; WARP[0]=None; awaken(0)
    for r in ALL: r.location=(0,-200,0); r.children[0].hide_render=True
    for o in(*AL,KEY,RIM): o.data.energy=0
    for m in SM.values(): galpha(m,0)
    for _ in 0,1: SHOTS[i][1](t,(t-TS[i])/(TS[i+1]-TS[i])); bpy.context.view_layer.update()   # twice: ribbons and streams read the camera and rigs this same call moves
    clear_view(); g,h=POWER
    v=C._m['hero_vein'].node_tree.nodes['Principled BSDF'].inputs; v['Base Color'].default_value=(lerp(.03,1,g),lerp(.03,.85,g),lerp(.036,.6,g),1); v['Emission Color'].default_value=(1,.82,.5,1); v['Emission Strength'].default_value=g*(3.2+.8*sin(t*9))
    for i_,a,b in zip((6,7),HAIR0,((.42,.42,.5),(.95,.95,1))): HAIR[i_].default_value=(*[lerp(x,y,h) for x,y in zip(a,b)],1)
    i_=IRIS.node_tree.nodes['Principled BSDF'].inputs; i_['Emission Color'].default_value=(1,.8,.4,1); i_['Emission Strength'].default_value=g*2.5
    for r,wind in((HERO,.12+.75*g),(KING,.3)):   # cloth follow-through
        for S,o in(('L',0),('R',1.3)):
            sw=sin(t*(3.2+4*wind)+o)*(.06+.13*wind); mv=.55*max(0,r.pose.bones['legU.'+S].rotation_euler.x if 0 else abs(sin(t*6.6+o)))*(SHOTS[i][0]=='day')
            P(r,'tail.'+S,-(.05+.55*wind*(r is HERO)+sw+.35*mv),.10*wind+.05*sin(t*2.3+o)); P(r,'tip.'+S,-(.05+.4*wind*(r is HERO)+1.3*sin(t*(3.2+4*wind)+o-1.1)*(.07+.15*wind)))
    bpy.context.view_layer.update()
    for k in SM: galpha(SM2[k],.3*SM[k].node_tree.nodes['al'].inputs[1].default_value)
    for r,k,o in SHO:
        off=r.children[0].hide_render or SM[k].node_tree.nodes['al'].inputs[1].default_value<.02
        for x in o: x.hide_render=off
        if not off: c=r.matrix_world.inverted()@cam.matrix_world.translation; q=1+2.4/max(1,(c-V((0,0,3))).length); n=bpy.data.node_groups[r['back']].nodes['t']; n.inputs['Scale'].default_value=(q,)*3; n.inputs['Translation'].default_value=c*(1-q)
    p=world_to_camera_view(SC,cam,WARP[0] or HERO.matrix_world@V((0,0,3.6))); return i,(round(p.x,4),round(p.y,4),round(p.z,2))
R=SC.render; R.engine='BLENDER_EEVEE'; SC.eevee.taa_render_samples=int(os.environ.get('SAMPLES',8)); SC.eevee.shadow_resolution_scale=.5; SC.eevee.shadow_step_count=2; SC.eevee.shadow_ray_count=1; wd.probe_resolution='256'
for o in AL+[RIM]: o.data.use_shadow=False
SC.view_settings.view_transform='AgX'; SC.view_settings.look='AgX - Punchy'; SC.view_settings.exposure=.25; R.fps=FPS; R.resolution_x,R.resolution_y=1080,1920; R.image_settings.file_format='JPEG'; R.image_settings.quality=95
def main(shots,ts):
    global SHOTS,TS
    SHOTS,TS=shots,ts; a=sys.argv[1:]
    if a[0] in('render','times'):
        os.makedirs(a[1],exist_ok=True); n=int(END*FPS)
        fr=[int(float(x)*FPS) for x in a[2].split(',')] if a[0]=='times' else range(int(a[2]),min(int(a[3]),n),int(a[4])); R.resolution_percentage=int((a[3:] if a[0]=='times' else a[5:])[0]) if (a[3:] if a[0]=='times' else a[5:]) else 100
        for f in fr:
            p=f'{a[1]}/{f:05d}.jpg'
            if os.path.exists(p): continue
            i,h=state(f/FPS); json.dump([i,h],open(p[:-3]+'json','w')); R.filepath=p[:-4]+'_tmp.jpg'; q=time.time(); bpy.ops.render.render(write_still=True); os.replace(R.filepath,p); print('frame',f,SHOTS[i][1].__name__,round(time.time()-q,2),flush=True)
    if a[0]=='blend': import bake; bake.bake(a[1],state,FX,END,FPS,[(t,f.__name__[2:]) for t,(_,f) in zip(TS,SHOTS)],W+'/mix.wav')
