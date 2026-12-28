"""Stage of the fourth film: sky, light, camera, anime effects in 3D, and the list of effects that finish.py draws by hand on top.
Nothing is built that no shot asks for; each place is a list of objects that is shown or hidden whole."""
import os,sys,json,math,random,time
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D]+[D+'/../'+q for q in('film','film2','film3')]
import bpy, numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True)
import chars as C
from chars import V, Matrix, mat, HC
from pose import *
from town import static
from bpy_extras.object_utils import world_to_camera_view
W=os.environ['WORK']; FPS=60; T=json.load(open(W+'/timing.json')); END=T['end']; ENVL=np.load(W+'/env.npy'); SC=bpy.context.scene
def ss(t,a,b): x=min(1,max(0,(t-a)/(b-a))) if b!=a else float(t>a); return x*x*(3-2*x)
def lerp(a,b,k): return a+(b-a)*k
def mix(a,b,k): return tuple(x+(y-x)*k for x,y in zip(a,b))
ez=lambda a,b,t,p=3: 1-(1-min(1,max(0,(t-a)/(b-a))))**p     # fast in, soft landing
ei=lambda a,b,t,p=3: min(1,max(0,(t-a)/(b-a)))**p           # slow in, sudden end
def bump(t,a,b,c,d): return ss(t,a,b)*(1-ss(t,c,d))
def talk(t,line): return min(1.1,ENVL[min(int(t*60),len(ENVL)-1)]*1.5) if T[line][0]-.05<t<T[line][1]+.05 else 0
ST=lambda k:T[k][0]; EN=lambda k:T[k][1]
RX=lambda a:Matrix.Rotation(a,4,'X'); RY=lambda a:Matrix.Rotation(a,4,'Y'); RZ=lambda a:Matrix.Rotation(a,4,'Z')
# ---- shader arithmetic written as arithmetic
class X:
    nt=None
    def __init__(s,o): s.o=o
    def op(s,k,b=None,c=None,flip=0):
        m=X.nt.nodes.new('ShaderNodeMath'); m.operation=k
        for i,q in enumerate(((s,b),(b,s))[flip]+((c,) if c is not None else ())):
            if q is not None: X.link(q,m.inputs[i])
        return X(m.outputs[0])
    @staticmethod
    def link(q,i): X.nt.links.new(q.o,i) if isinstance(q,X) else setattr(i,'default_value',q)
    def __add__(s,b): return s.op('ADD',b)
    def __radd__(s,b): return s.op('ADD',b)
    def __sub__(s,b): return s.op('SUBTRACT',b)
    def __rsub__(s,b): return s.op('SUBTRACT',b,flip=1)
    def __mul__(s,b): return s.op('MULTIPLY',b)
    def __rmul__(s,b): return s.op('MULTIPLY',b)
    def __truediv__(s,b): return s.op('DIVIDE',b)
    def __pow__(s,b): return s.op('POWER',b)
    def abs(s): return s.op('ABSOLUTE')
    def sin(s): return s.op('SINE')
    def cos(s): return s.op('COSINE')
    def step(s,a,b):   # smoothstep between a and b
        m=X.nt.nodes.new('ShaderNodeMapRange'); m.interpolation_type='SMOOTHSTEP'; X.link(s,m.inputs[0]); X.link(a,m.inputs[1]); X.link(b,m.inputs[2]); return X(m.outputs[0])
def _v(x,y,z): m=X.nt.nodes.new('ShaderNodeCombineXYZ'); [X.link(q,m.inputs[i]) for i,q in enumerate((x,y,z))]; return X(m.outputs[0])
def _noise(vec,scale,det=2,dist=0): m=X.nt.nodes.new('ShaderNodeTexNoise'); X.link(vec,m.inputs['Vector']); m.inputs['Scale'].default_value=scale; m.inputs['Detail'].default_value=det; m.inputs['Distortion'].default_value=dist; return X(m.outputs[0])
def _voro(vec,scale,f='F1'): m=X.nt.nodes.new('ShaderNodeTexVoronoi'); m.feature=f; X.link(vec,m.inputs['Vector']); m.inputs['Scale'].default_value=scale; return X(m.outputs['Distance'])
def _attr(n): m=X.nt.nodes.new('ShaderNodeAttribute'); m.attribute_name=n; q=X.nt.nodes.new('ShaderNodeSeparateXYZ'); X.nt.links.new(m.outputs['Vector'],q.inputs[0]); return [X(o) for o in q.outputs]
def _val(n,x=0.): m=X.nt.nodes.new('ShaderNodeValue'); m.name=n; m.outputs[0].default_value=x; return X(m.outputs[0])
def _rgb(n,c): m=X.nt.nodes.new('ShaderNodeRGB'); m.name=n; m.outputs[0].default_value=(*c,1); return X(m.outputs[0])
def _mixc(k,a,b): m=X.nt.nodes.new('ShaderNodeMix'); m.data_type='RGBA'; X.link(k,m.inputs[0]); X.nt.links.new(a.o,m.inputs[6]); X.nt.links.new(b.o,m.inputs[7]); return X(m.outputs[2])
def _facing(b=.5): m=X.nt.nodes.new('ShaderNodeLayerWeight'); m.inputs[0].default_value=b; return X(m.outputs['Facing'])
def energy(name,fn,back=False):   # fn() -> (alpha, colour, strength)
    m=bpy.data.materials.new(name); m.use_nodes=True; X.nt=n=m.node_tree; n.nodes.clear(); a,c,e=fn(); K=n.links.new
    o=n.nodes.new('ShaderNodeOutputMaterial'); em=n.nodes.new('ShaderNodeEmission'); tr=n.nodes.new('ShaderNodeBsdfTransparent'); mx=n.nodes.new('ShaderNodeMixShader'); X.link(c,em.inputs[0]); X.link(e,em.inputs[1]); X.link(a,mx.inputs[0]); K(tr.outputs[0],mx.inputs[1]); K(em.outputs[0],mx.inputs[2]); K(mx.outputs[0],o.inputs[0]); m.surface_render_method='BLENDED'; m.use_backface_culling=back; m.use_transparent_shadow=True; return m
def setm(m,**k):
    for q,v in k.items(): n=m.node_tree.nodes[q]; n.outputs[0].default_value=(*v,1) if isinstance(v,tuple) else v
RED,GOLD,BLUE,WHT,VIO,ORG=(1,.06,.015),(1,.50,.06),(.05,.32,1),(.92,.96,1),(.42,.05,1),(1,.22,.02); AMB=(1,.72,.30)
# ---- sky: three colours, a slow river of nebula, stars, and a horizon of cloud
wd=bpy.data.worlds.new('sky'); SC.world=wd; wd.use_nodes=True; X.nt=nt=wd.node_tree; bg=nt.nodes['Background']
_tc=nt.nodes.new('ShaderNodeTexCoord'); _sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(_tc.outputs['Generated'],_sp.inputs[0]); _g=X(_tc.outputs['Generated']); _z=X(_sp.outputs[2]); _t=_val('t')
_n=_noise(_v(X(_sp.outputs[0])*1.2+_t*.01,X(_sp.outputs[1])*1.2,_z*3.2),1.6,5,.8); _c=_mixc(_z.step(0,.22),_rgb('hor',(1,.6,.3)),_rgb('mid',(.3,.5,.8))); _c=_mixc(_z.step(.18,.85),_c,_rgb('top',(.05,.2,.5)))
_c=_mixc((_n.step(.50,.78))*_val('nk'),_c,_rgb('neb',(.5,.2,.8))); _s=(1-_voro(_g,95).step(.0,.13))*_noise(_g,31,0).step(.48,.62)*_val('stars'); _c=_mixc(_s,_c,_rgb('sc',(1,.95,.85))); nt.links.new(_c.o,bg.inputs[0])
def sky(hor,mid,top,neb=(1,1,1),nk=0,stars=0,e=1,t=0): 
    for k,v in(('hor',hor),('mid',mid),('top',top),('neb',neb)): nt.nodes[k].outputs[0].default_value=(*v,1)
    for k,v in(('nk',nk),('stars',stars),('t',t)): nt.nodes[k].outputs[0].default_value=v
    bg.inputs[1].default_value=e
def light(n,k,**a):
    l=bpy.data.lights.new(n,k); o=bpy.data.objects.new(n,l); SC.collection.objects.link(o)
    for x,v in a.items(): setattr(l,x,v)
    return o
SUN=light('Sun','SUN',angle=.03); KEY=light('Key','AREA',size=4); RIM=light('Rim','AREA',size=5); AL=[light('Glow%d'%i,'POINT',shadow_soft_size=.8) for i in range(3)]; LAMPS=[KEY,RIM,*AL]
for o in LAMPS: o.data.use_shadow=False
cam=bpy.data.objects.new('Cam',bpy.data.cameras.new('Cam')); SC.collection.objects.link(cam); SC.camera=cam; cam.data.clip_end=2500; cam.data.clip_start=.1; cam.data.sensor_width=36
def aim(o,p,t): o.location=p; o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
NOW=[0]; D2=[]; BEATS=[]   # BEATS: (time, how hard the camera is shaken)
def shoot(p,t,lens,dof=None,fst=2.4,roll=0,hand=1):   # somebody holds this camera: breathing, a trace of roll, and it feels the hits
    q=NOW[0]; d=(V(t)-V(p)).length*.0030*hand; a=sum(k*math.exp(-(q-b)*5) for b,k in BEATS if b<=q<b+1.5)
    p=V(p)+V((sin(q*1.1)*.05*hand+a*sin(q*61)*.45,0,sin(q*1.7+1)*.04*hand+a*sin(q*73)*.8)); t=V(t)+V((d*sin(q*1.3+.5),0,d*sin(q*1.9)+a*.4*sin(q*67)))
    aim(cam,p,t); cam.data.lens=lens; cam.rotation_euler.rotate_axis('Z',roll+.006*sin(q*.9)*hand+a*.03*sin(q*51))
    cam.data.dof.use_dof=dof is not None
    if dof is not None: cam.data.dof.focus_distance=(V(dof)-V(p)).length; cam.data.dof.aperture_fstop=fst
def dol(u,p0,p1,t0,t1,lens,lens1=None,**k): e=u*u*(3-2*u)*.6+u*.4; shoot(V(p0).lerp(V(p1),e),V(t0).lerp(V(t1),e),lerp(lens,lens1 or lens,e),**k)
def orb(u,c,r,a0,a1,z0,z1,lens,r1=None,tz=None,**k): e=u*u*(3-2*u)*.5+u*.5; a=lerp(a0,a1,e); q=lerp(r,r1 or r,e); shoot((c[0]+sin(a)*q,c[1]-cos(a)*q,lerp(z0,z1,e)),(c[0],c[1],tz if tz is not None else c[2]),lens,**k)
def key(p,t,e,col=(1,.85,.68)): KEY.data.specular_factor=1; aim(KEY,p,t); KEY.data.energy=e; KEY.data.color=col
def rim(p,t,e,col=(.45,.6,1)): RIM.data.specular_factor=1; aim(RIM,p,t); RIM.data.energy=e; RIM.data.color=col
def alight(i,p,e,c): AL[i].location=p; AL[i].data.energy=e; AL[i].data.color=c
def sun(d,e,c): SUN.rotation_euler=d; SUN.data.energy=e; SUN.data.color=c
def lights(p,e=1,s=1,k=(1,.88,.72),r=(.55,.7,1),re=1):   # three-point light that follows a face
    x,y,z=p; q=(V(p)-cam.location); q.z=0; q.normalize(); n=V((q.y,-q.x,0)); key(V((x,y,z+3.2))-q*8+n*3.5*s,(x,y,z+.4),900*e,k); rim(V((x,y,z+4.2))+q*5.5-n*4*s,(x,y,z),1100*e*re,r)
# ---- drawn on top by finish.py: every entry is placed in the world here and projected by state()
def d2(kind,/,*pts,**k): D2.append((kind,[tuple(map(float,p)) for p in pts],k))
# ================================================================ effects that live in the world
SETS={}; FX=[]
def place(name,o): SETS.setdefault(name,[]).append(o); return o
def fxo(M,name,shadow=False): o=static(M,name); o.visible_shadow=shadow; o.hide_render=True; FX.append(o); return o
def attr(o,name,v): a=o.data.attributes.get(name) or o.data.attributes.new(name,'FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.asarray(v,np.float32).ravel()); return a
def grid(nu,nv): u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv)); return u.ravel(),v.ravel(),[[j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i] for j in range(nv-1) for i in range(nu-1)]
def toon(col,core,k,lo=.10,hi=.34,e=1.7):   # k: how far inside the shape we are. rim colour, then body, then a hot heart, with hard steps like paint
    c=_mixc(k.step(lo,lo+.05),_rgb('rim',tuple(x*.55 for x in col)),_rgb('col',col)); c=_mixc(k.step(hi,hi+.07),c,_rgb('core',core)); return c,(k.step(hi,hi+.1)*1.1+.9)*_val('e',e)
class Aura:   # flames of light round a body: one surface, eaten away by noise that climbs
    def __init__(s,name,col,core=(1,1,1),e=1.7,r=1.9,h=8.6):
        u,v,f=grid(49,30); a=u*2*pi; q=(np.interp(v,[0,.06,.22,.5,.8,1],[1.25,1.32,1.06,.92,.55,.10]))*r; M=C.Mesh()
        def fn():
            x,y,z=_attr('uv'); t=_val('t'); w=_noise(_v(x*1.5,y*1.5,z*2.2-t*1.9),1.25,3,.5)+(_noise(_v(x*3.1,y*3.1,z*3.4-t*3.4),1.6,1)-.5)*.35; k=(w-.5)*1.5+.36-z*.72+(_val('k',1.)-1)*.8-(1-(z*7)).op('MAXIMUM',0)*.55; fc=_facing(.35); al=k.step(.0,.035)*(.03+.97*fc.step(.35,.9)); c,e_=toon(col,core,k); return al*_val('al',.85),c,e_
        s.m=energy(name,fn); M.add(np.stack([np.cos(a)*q,np.sin(a)*q*.85,v*h],1).tolist(),f,s.m,'x',True); s.o=fxo(M,name); attr(s.o,'uv',np.stack([np.cos(a),np.sin(a),v],1))
    def set(s,t,p,sc=1,k=1,al=.85,h=1): s.o.location=p; s.o.scale=(sc,sc,sc*h); s.o.hide_render=k<=.02; setm(s.m,t=t,k=k,al=al)
class Tongues:   # licking fire: strips that face the lens, each a flame painted in three flat colours
    def __init__(s,name,n,cols,e=1.9):
        s.n=n; nu,nv=5,9; u,v,f=grid(nu,nv); s.uv=(u,v); M=C.Mesh(); q=np.random.default_rng(len(name)+n); s.r=q.random((n,6))
        def fn():
            x,y,z=_attr('uv'); t=_val('t'); w=_noise(_v(x*.9+z*7.3,y*1.25-t*2.3+z*3.1,z*11),2.1,2,.4); b=1-(x*(1.02+.0*y)).abs()**1.7; sh=(b*(1-y**1.5)+.10)*(y*7).op('MINIMUM',1); k=sh+(w-.5)*(.55+1.5*y)-.24; c=_mixc(k.step(.20,.25),_rgb('rim',cols[0]),_rgb('col',cols[1])); c=_mixc(k.step(.46,.52),c,_rgb('core',cols[2])); return k.step(.0,.03)*_val('al',.95),c,(k.step(.3,.6)*.9+.8)*_val('e',e)
        s.m=energy(name,fn)
        for i in range(n): M.add([(0,0,0)]*len(u),f,s.m,'x',True)
        s.o=fxo(M,name); attr(s.o,'uv',np.stack([np.tile(u*2-1,n),np.tile(v,n),np.repeat(s.r[:,0],len(u))],1))
    def set(s,t,p,h,w,lean=(0,0,0),al=.95):   # p (n,3), h,w (n,)
        p=np.asarray(p,float); n=len(p); h=np.broadcast_to(h,(n,)); w=np.broadcast_to(w,(n,)); u,v=s.uv; up=np.array([0,0,1.])+np.asarray(lean); q=np.array(cam.location)-p; sd=np.cross(np.broadcast_to(up,p.shape),q); sd/=np.linalg.norm(sd,axis=1,keepdims=True)+1e-9
        sway=np.sin(t*7+s.r[:n,1]*20)[:,None]*v[None]**2*.35; b=p[:,None]+sd[:,None]*((u*2-1)[None]*w[:,None]*1.5+sway*w[:,None])[...,None]+np.asarray(up)[None,None]*(v[None]*h[:,None])[...,None]*np.ones(3); 
        o=np.zeros((s.n,len(u),3)); o[:n]=b; s.o.data.vertices.foreach_set('co',o.ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False; setm(s.m,t=t,al=al)
    def body(s,t,p,r,h,k=1,n=None):   # a man on fire
        n=n or s.n; q=s.r[:n]; f=(q[:,2]+t*(.55+.5*q[:,3]))%1; a=q[:,4]*2*pi+t*.3; R=r*(1.05-.55*f); e=np.array(cam.location)-np.array(p); e=np.clip(np.cos(a-math.atan2(e[1],e[0]))*1.6,0,1); k=k*(1-.62*e*(f>.12)); f=f*(1-.55*e); s.set(t,np.stack([p[0]+np.cos(a)*R,p[1]+np.sin(a)*R*.8,p[2]+f*h*.72-.2],1),h*(.26+.26*q[:,5])*np.sin(np.pi*np.clip(f*.9+.1,0,1))*k,r*.42*np.sin(np.pi*np.clip(f*.85+.15,0,1))*k)
class Puffs:   # painted smoke: three flat greys, holes open in it as it dies
    def __init__(s,name,n,cols=((.16,.14,.20),(.42,.38,.46),(.86,.82,.86)),e=1.0):
        import bmesh; b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=4,radius=1); r=np.random.default_rng(n); s.n=n; s.cols=cols; s.r=r.random((n,8)); v=np.array([q.co for q in b.verts]); f=[[q.index for q in g.verts] for g in b.faces]; b.free(); M=C.Mesh(); B=[]
        for i in range(n): d=r.normal(size=(24,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); c=d*r.uniform(.45,.80,(24,1)); R=r.uniform(.30,.52,24); b=v@c.T; w=np.max(np.where((h:=b*b-(c*c).sum(1)+R*R)>0,b+np.sqrt(np.maximum(h,0)),.55),1); B.append(v*w[:,None])   # a heap of balls, seen from outside: every ball its own billow
        s.b=np.array(B)
        def fn():
            x,y,z=_attr('age'); g=X.nt.nodes.new('ShaderNodeNewGeometry'); q=X.nt.nodes.new('ShaderNodeVectorMath'); q.operation='DOT_PRODUCT'; X.nt.links.new(g.outputs['Normal'],q.inputs[0]); q.inputs[1].default_value=(-.45,-.45,.77); d=X(q.outputs['Value']); p=X.nt.nodes.new('ShaderNodeAttribute'); p.attribute_name='rest'; w=_noise(X(p.outputs['Vector']),1.7,3,.6); d=d+(w-.5)*.35; fc=_facing(.35)
            c=_mixc(d.step(-.02,.04),_rgb('rim',cols[0]),_rgb('col',cols[1])); c=_mixc(d.step(.52,.58),c,_rgb('core',cols[2])); return (w+(1-x)*1.05-.62).step(.0,.03)*(1-fc+(w-.5)*.55).step(.13,.17),c,_val('e',e)
        s.m=energy(name,fn,True); s.m.surface_render_method='DITHERED'
        for i in range(n): M.add(B[i],f,s.m,'x',True)
        s.o=fxo(M,name); k=len(v); s.k=k; attr(s.o,'rest',(s.b+s.r[:,None,:3]*9).reshape(-1,3)); s.a=attr(s.o,'age',np.zeros((n*k,3)))
    def set(s,p,size,age,cols=None):
        p=np.asarray(p,float); n=len(p); L=np.linalg.norm(p-np.array(cam.location),axis=1); size=np.minimum(np.asarray(size,float),.095*L)*np.clip((L-2)/2,0,1); o=np.zeros((s.n,s.k,3)); o[:n]=s.b[:n]*size[:,None,None]+p[:,None]; s.o.data.vertices.foreach_set('co',o.ravel().astype(np.float32)); g=np.zeros((s.n,s.k,3),np.float32); g[:n,:,0]=np.clip(np.asarray(age),0,1)[:,None]; s.o.data.attributes['age'].data.foreach_set('vector',g.ravel()); s.o.data.update(); s.o.hide_render=False
        cols=cols or s.cols; setm(s.m,rim=cols[0],col=cols[1],core=cols[2])
    def blast(s,t,t0,p,r=6,life=1.4,up=.5,n=None,k=1,cols=None):   # thrown out from a point along the ground
        q=t-t0; n=n or s.n
        if not 0<=q<life*1.3: return
        z=s.r[:n]; a=z[:,0]*2*pi; l=life*(.6+.6*z[:,1]); f=np.clip(q/l,0,1); R=r*(.25+.75*z[:,2])*(1-(1-f)**3.2); h=(z[:,3]**2)*r*up*(1-(1-f)**2.2); s.set(np.stack([p[0]+np.cos(a)*R,p[1]+np.sin(a)*R,p[2]+h+.25],1),k*r*.17*(.5+z[:,4])*(1-np.exp(-f*9))*(1+.5*f),f**1.3,cols)
class Shards:   # broken stone or glass, every piece its own shape
    def __init__(s,name,n,m,shadow=True):
        q=np.random.default_rng(n); M=C.Mesh(); B=[]
        for _ in range(n):
            a=np.linspace(0,2*pi,7)[:6]+q.uniform(-.3,.3,6); w=q.uniform(.55,1.05,6); x=q.uniform(-.45,.45,6); v=[(1.35+q.random()*.5,*q.uniform(-.2,.2,2)),(-1.1-q.random()*.4,*q.uniform(-.2,.2,2))]+[(x[i],cos(a[i])*w[i],sin(a[i])*w[i]) for i in range(6)]; B.append(v); M.add(v,[[0,2+i,2+(i+1)%6] for i in range(6)]+[[1,2+(i+1)%6,2+i] for i in range(6)],m,'x')
        s.o=fxo(M,name,shadow); s.b=np.array(B); s.n=n; s.u=q.random((n,8))
    def set(s,p,h,rt):   # rt (n,3) angles
        p=np.asarray(p,float); n=len(p); h=np.asarray(h,float)*np.clip((np.linalg.norm(p-np.array(cam.location),axis=1)-2.5)/3,0,1); a,b,c=np.asarray(rt).T; ca,sa,cb,sb,cc,sc=np.cos(a),np.sin(a),np.cos(b),np.sin(b),np.cos(c),np.sin(c); R=np.empty((n,3,3)); R[:,0]=np.stack([cb*cc,sa*sb*cc-ca*sc,ca*sb*cc+sa*sc],1); R[:,1]=np.stack([cb*sc,sa*sb*sc+ca*cc,ca*sb*sc-sa*cc],1); R[:,2]=np.stack([-sb,sa*cb,ca*cb],1)
        o=np.zeros((s.n,8,3)); o[:n]=np.einsum('nij,nkj->nki',R,s.b[:n]*h[:,None,None])+p[:,None]; s.o.data.vertices.foreach_set('co',o.ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False
    def burst(s,t,t0,p,v=9,g=16,size=.3,n=None,floor=0,up=1.0,dirn=None):   # flies, falls, stays where it lands
        q=t-t0; n=n or s.n
        if q<0: return
        u=s.u[:n]; a=u[:,0]*2*pi; e=u[:,1]*.9+.15; sp=v*(.35+.9*u[:,2]); vel=np.stack([np.cos(a)*np.cos(e)*sp,np.sin(a)*np.cos(e)*sp,np.sin(e)*sp*up],1); vel=vel+(np.asarray(dirn)*sp[:,None] if dirn is not None else 0); z0=p[2]+.2-floor; tl=(vel[:,2]+np.sqrt(vel[:,2]**2+2*g*z0))/g; w=np.minimum(q,tl); s.set(np.stack([p[0]+vel[:,0]*w,p[1]+vel[:,1]*w,floor+.1+np.maximum(0,z0+vel[:,2]*w-.5*g*w*w)],1),size*(.3+1.3*u[:,3]**2),(u[:,4:7]-.5)*w[:,None]*22)
    def hang(s,t,p,r,h,size=.3,k=1,n=None,r0=0):   # weightless, turning slowly; k: how far they have risen
        n=n or s.n; u=s.u[:n]; a=u[:,0]*2*pi+t*.12*(u[:,1]-.3); R=r0+(r-r0)*np.sqrt(u[:,2]); s.set(np.stack([p[0]+np.cos(a)*R,p[1]+np.sin(a)*R,p[2]+(u[:,3]*h+.25*np.sin(t*1.3+u[:,4]*9))*k],1),size*(.3+1.3*u[:,5]**2)*min(1,k*4),t*(u[:,5:8]-.5)*1.6+u[:,1:4]*6)
class Ribbon:   # strips of light, soft at the edges, facing the lens (or lying on the ground)
    def __init__(s,name,k,m,col,e=2.2,streak=0,core=(1,1,1)):
        f=[[a*m*2+2*i,a*m*2+2*i+1,a*m*2+2*i+3,a*m*2+2*i+2] for a in range(k) for i in range(m-1)]; M=C.Mesh(); s.k,s.m_=k,m
        def fn():
            x,y,z=_attr('uv'); q=1-x.abs()**1.6; t=_val('t'); q=q*(_noise(_v(x*2.5+z*5,y*3.2-t*2.5,z*7),2.2,2)*1.6+.05).op('MINIMUM',1) if streak else q; return q.step(.12,.5)*_val('al',1.),_mixc(q.step(.55,.8),_rgb('col',col),_rgb('core',core)),_val('e',e)
        s.m=energy(name,fn); M.add([(0,0,0)]*(k*m*2),f,s.m,'x'); s.o=fxo(M,name); attr(s.o,'uv',np.stack([np.tile([-1.,1.],k*m),np.tile(np.repeat(np.linspace(0,1,m),2),k),np.repeat(np.arange(k),m*2)],1))
    def set(s,p,w,flat=False,t=0,al=1):
        p=np.asarray(p,float); n=len(p); g=np.gradient(p,axis=1); v=np.array([0,0,1.])[None,None] if flat else np.array(cam.location)[None,None]-p; d=np.cross(g,np.broadcast_to(v,p.shape)); d/=np.linalg.norm(d,axis=2,keepdims=True)+1e-9; d*=np.broadcast_to(w,p.shape[:2])[...,None]; o=np.zeros((s.k,s.m_,2,3)); o[:n]=np.stack([p-d,p+d],2); s.o.data.vertices.foreach_set('co',o.ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False; setm(s.m,al=al); s.m.node_tree.nodes.get('t') and setm(s.m,t=t)
class Motes:   # sparks of light
    def __init__(s,name,n,col,e=6): b=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]; M=C.Mesh(); m=mat(name,col,.5,emit=e); [M.add(b,[[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]],m,'x') for _ in range(n)]; s.o=fxo(M,name); s.b=np.array(b,float); s.n=n; s.u=np.random.default_rng(n+len(name)).random((n,6))
    def set(s,p,h): p=np.asarray(p,float); h=np.asarray(h,float)*np.clip((np.linalg.norm(p-np.array(cam.location),axis=1)-1.5)/2,0,1); s.o.data.vertices.foreach_set('co',(s.b[None]*h[:,None,None]+p[:,None]).ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False
    def rise(s,t,p,r,h,size=.06,sp=.25,k=1,down=False): u=s.u; f=(u[:,0]+t*sp*(.6+u[:,1]))%1; f=1-f if down else f; a=u[:,2]*2*pi+t*.4*(u[:,3]-.3); R=r*np.sqrt(u[:,4]); s.set(np.stack([p[0]+np.cos(a)*R,p[1]+np.sin(a)*R,p[2]+f*h],1),size*np.sin(np.pi*f)*(.4+u[:,5])*k)
def solid(name,geo,col,fn=None,e=1.7,core=(1,1,1)):   # beam / orb / dome / shock ring: a surface with a painted energy texture
    M=C.Mesh(); u,v,f=grid(*((65,3) if geo=='tube' else (65,8) if geo=='ring' else (49,25)));  a=u*2*pi
    if geo=='tube': P=np.stack([np.cos(a),np.sin(a),v],1)
    elif geo=='ring': q=.30+.70*v; P=np.stack([np.cos(a)*q,np.sin(a)*q,.16*np.exp(-((v-.82)/.12)**2)],1)
    else: b=(v-.5)*pi if geo=='orb' else v*pi/2; P=np.stack([np.cos(a)*np.cos(b),np.sin(a)*np.cos(b),np.sin(b)],1)
    def g():
        x,y,z=_attr('uv'); t=_val('t'); al,k=fn(x,y,z,t); c,e_=toon(col,core,k,e=e); return al*_val('al',1.),c,e_
    m=energy(name,g); M.add(P.tolist(),f,m,'x',True); o=fxo(M,name); attr(o,'uv',np.stack([np.cos(a),np.sin(a),v],1)); return o,m
def _beam(x,y,z,t): w=_noise(_v(x*2.4,y*2.4,z*5-t*5),1.6,3,.3); k=w-.30+(1-_facing(.5))*.25; return k.step(0,.05)*(1-_facing(.4)*.6),k
def _ring(x,y,z,t): w=_noise(_v(x*5,y*5,z*1.1-t),2.0,3); k=(1-((z-.80)/.20).abs()).op('MAXIMUM',-1.)*.55+(w-.5)*1.1-.02; return k.step(0,.05)*(z.step(0,.35)),k
def _dome(x,y,z,t): w=_noise(_v(x*2,y*2,z*2.6-t*.8),2.2,3,.8); f=_facing(.4); k=f*.9+(w-.62)*.8-.16; return k.step(0,.06)*.95,k
def _orb(x,y,z,t): a=_noise(_v(x*1.6+t*.7,y*1.6-t*.5,z*4+t*1.6),1.7,3,1.6); k=(1-_facing(.5))*.62+(a-.5)*.95-.05; return k.step(0,.05),k
class Solid:
    def __init__(s,name,geo,col,core=(1,1,1),e=1.7): s.geo=geo; s.o,s.m=solid(name,geo,col,dict(tube=_beam,ring=_ring,dome=_dome,orb=_orb)[geo],e,core)
    def set(s,t,p,sc,al=1,rot=None):
        if s.geo in('dome','ring') and rot is None: L=(V(p)-cam.location).length; al=al*float(1-ss((sc if not hasattr(sc,'__len__') else sc[0]),.62*L,.92*L))   # fades before it washes over the lens
        s.o.hide_render=al<=.01; s.o.location=p; s.o.scale=sc if hasattr(sc,'__len__') else (sc,)*3; s.o.rotation_euler=rot or (0,0,0); setm(s.m,t=t,al=al)
def shock(R_,t,t0,p,r=18,life=.7,rot=None,al=1):   # one ring of pressure
    q=(t-t0)/life
    if 0<=q<1: z=max(.3,r*(1-(1-q)**2.6)); R_.set(t-t0,p,(z,z,z*.6),al*(1-q)**.8,rot)
class Seal:   # a circle of signs, drawn once, turned in the world. signs.py paints them
    def __init__(s,name,img,col,e=2.0,mask=None):
        M=C.Mesh(); M.add([(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[[0,1,2,3]],None,'x')
        def fn():
            x,y,z=_attr('uv'); m=X.nt.nodes.new('ShaderNodeTexImage'); m.image=bpy.data.images.load(img,check_existing=True); m.image.colorspace_settings.name='Non-Color'; X.link(_v(x,z,0),m.inputs[0]); a=X(m.outputs[0]); r=((x-.5)*(x-.5)+(z-.5)*(z-.5))**.5*2; n=_noise(_v(x*4,z*4,_val('t')),2.5,2); g=a*(_val('open',1.)*1.25-r+(n-.5)*.25).step(0,.12); return g.step(.18,.55)*_val('al',1.),_mixc(a.step(.72,.95),_rgb('col',col),_rgb('core',(1,1,1))),_val('e',e)
        s.m=energy(name,fn); M.mats=[s.m]; M.mi=[0]; s.o=fxo(M,name); attr(s.o,'uv',[(0,0,0),(1,0,0),(1,0,1),(0,0,1)]); s.o.rotation_mode='XYZ'
    def set(s,t,p,r,spin=0,open=1,al=1,face=None,flat=False,e=None):   # face: yaw it looks along; flat: lies on the ground
        s.o.hide_render=al<=.01; s.o.location=p; s.o.scale=(r,)*3; s.o.rotation_euler=((RX(pi/2) if flat else RZ(face or 0))@RY(spin)).to_euler(); setm(s.m,t=t,open=open,al=al); e is not None and setm(s.m,e=e)
class Chains:   # links forged one by one, laid along any curve
    def __init__(s,name,k,n,m):
        s.k,s.n=k,n; a=np.linspace(0,2*pi,17)[:-1]; c=np.stack([np.cos(a)*(1+.55*(np.abs(np.cos(a)))),np.sin(a)*.72],1); q=np.linspace(0,2*pi,7)[:-1]; d=np.gradient(c,axis=0); d=np.stack([d[:,1],-d[:,0]],1); d/=np.linalg.norm(d,axis=1,keepdims=True); b=np.array([(c[i,0]+d[i,0]*.21*cos(w),c[i,1]+d[i,1]*.21*cos(w),.21*sin(w)) for i in range(16) for w in q]); f=[[i*6+j,((i+1)%16)*6+j,((i+1)%16)*6+(j+1)%6,i*6+(j+1)%6] for i in range(16) for j in range(6)]; s.b=b; M=C.Mesh(); [M.add([(0,0,0)]*96,f,m,'x',True) for _ in range(k*n)]; s.o=fxo(M,name,True)
    def set(s,curves,size=.5,show=1.0,hide=None):   # curves (k,n,3) already spaced by link; hide: mask (k,n) 0..1 scale
        p=np.asarray(curves,float); k,n=p.shape[:2]; t=np.gradient(p,axis=1); t/=np.linalg.norm(t,axis=2,keepdims=True)+1e-9; up=np.where(np.abs(t[...,2:])>.9,np.array([1.,0,0]),np.array([0,0,1.])); a=np.cross(t,up); a/=np.linalg.norm(a,axis=2,keepdims=True)+1e-9; b=np.cross(t,a); od=(np.arange(n)%2==1)[None,:,None]; a,b=np.where(od,b,a),np.where(od,-a,b)
        z=size*np.ones((k,n)) if hide is None else size*np.asarray(hide); z=z*(np.arange(n)[None]/n<=show); o=np.zeros((s.k,s.n,96,3)); B=s.b; o[:k,:n]=p[:,:,None]+(t[:,:,None]*B[None,None,:,0:1]+a[:,:,None]*B[None,None,:,1:2]+b[:,:,None]*B[None,None,:,2:3])*z[...,None,None]; s.o.data.vertices.foreach_set('co',o.ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False
def cloth(name,m,nu=7,nv=12): u,v,f=grid(nu,nv); M=C.Mesh(); M.add([(0,0,0)]*(nu*nv),f,m,'x',True); o=static(M,name); o['g']=(nu,nv); return o
def wave(o,t,p,w,h,yaw=0,amp=.35,ph=0):   # banner: hangs from its top edge
    nu,nv=o['g']; u,v,_=grid(nu,nv); s=np.sin(t*2.1+v*4.2+ph)*v*amp+np.sin(t*3.7+u*3+v*6+ph)*v*amp*.3; x=(u-.5)*w; c,k=cos(yaw),sin(yaw); o.data.vertices.foreach_set('co',np.stack([p[0]+x*c-s*k,p[1]+x*k+s*c,p[2]-v*h+.05*np.abs(s)],1).ravel().astype(np.float32)); o.data.update()
# ================================================================ the loop
CASTL=[]; HOOK=[None]
def show(*names):
    for k,l in SETS.items():
        for o in l: o.hide_render=k not in names
BASE=[]
def fresh():   # every frame starts from the scene as it was built, so it looks the same whatever was rendered before it
    if not BASE:
        T=[m.node_tree for m in bpy.data.materials if m.use_nodes]+[w.node_tree for w in bpy.data.worlds if w.use_nodes]
        A=[(o,k) for o in SC.objects for k in('location','rotation_euler','scale','hide_render')]+[(b,k) for o in SC.objects if o.type=='ARMATURE' for b in o.pose.bones for k in('location','rotation_euler','rotation_quaternion','scale')]
        A+=[(l,k) for l in bpy.data.lights for k in('energy','color','angle','size','size_y','shadow_soft_size','spot_size','spot_blend','use_shadow') if hasattr(l,k)]+[(c,k) for c in bpy.data.cameras for k in('lens','shift_x','shift_y','clip_start','clip_end')]+[(c.dof,k) for c in bpy.data.cameras for k in('use_dof','focus_distance','aperture_fstop')]
        A+=[(n.outputs[0],'default_value') for q in T for n in q.nodes if n.type in('VALUE','RGB')]+[(i,'default_value') for q in T for n in q.nodes for i in n.inputs if not i.is_linked and hasattr(i,'default_value') and i.type in('VALUE','RGBA','VECTOR')]+[(k,'value') for m in bpy.data.shape_keys for k in m.key_blocks]
        BASE.extend((o,k,v if isinstance(v:=getattr(o,k),(float,int,bool)) else v.copy() if hasattr(v,'copy') else tuple(v)) for o,k in A)
    for o,k,v in BASE:
        w=getattr(o,k)
        if (tuple(w)!=v if isinstance(v,tuple) else w!=v): setattr(o,k,v)
def state(t):
    BASE or fresh(); i=max(k for k in range(len(SHOTS)) if TS[k]<=t+1e-6); NOW[0]=t; clr=clear_lens(i); fresh(); bpy.context.view_layer.update()
    for o in FX: o.hide_render=True
    for r in CASTL: r.location=(0,-900,0); r.scale=(1,1,1); r.rotation_euler=(0,0,0); [setattr(c,'hide_render',True) for c in r.children]
    for o in LAMPS: o.data.energy=0
    SC.view_settings.exposure=.25
    for _ in 0,1: D2.clear(); SHOTS[i][1](t,(t-TS[i])/(TS[i+1]-TS[i])); bpy.context.view_layer.update()   # twice: strips read the camera and the bodies this same call moves
    for o in clr: o.hide_render=True
    HOOK[0] and HOOK[0](t); bpy.context.view_layer.update(); out=[]
    for k,pts,a in D2:
        q=[world_to_camera_view(SC,cam,V(p)) for p in pts]
        if all(p.z>.2 for p in q): f=cam.data.lens/36*1920/max(.5,q[0].z) if q else 1; out.append([k,[(round(p.x*1080,1),round((1-p.y)*1920,1)) for p in q],round(f,2),a])   # f: pixels per unit at that depth
    return i,out
CLR={}
def clear_lens(i):   # rubble that would sit on the lens at any moment of this shot stays out of the whole shot
    if i not in CLR:
        a,b=TS[i],TS[i+1]; CLR[i]=set(); P_=[(o,o.matrix_world.inverted(),[V(c) for c in(o.bound_box[0],o.bound_box[6])]) for o in SC.objects if o.name.startswith(('PillarFallen','PillarStump'))]
        for u in(.02,.35,.7,.98):
            SHOTS[i][1](a+(b-a)*u,u); bpy.context.view_layer.update(); m=cam.matrix_world; f=(m.to_3x3()@V((0,0,-1))).normalized()
            for o,q,(lo,hi) in P_:
                if o not in CLR[i]:
                    for s,r in((0,3.5),(4,3.8),(8,4.2),(12,4.6)):
                        p=q@(m.translation+f*s); e=V([max(l-x,0,x-h) for l,x,h in zip(lo,p,hi)]); e.length<r and CLR[i].add(o)
    return CLR[i]
R=SC.render; R.engine='BLENDER_EEVEE'; SC.eevee.taa_render_samples=int(os.environ.get('SAMPLES',3)); SC.eevee.shadow_resolution_scale=.5; SC.eevee.shadow_step_count=2; SC.eevee.shadow_ray_count=1; SC.world.use_sun_shadow=False; wd.probe_resolution='128'
SC.view_settings.view_transform='AgX'; SC.view_settings.look='AgX - Punchy'; R.fps=FPS; R.resolution_x,R.resolution_y=1080,1920; R.image_settings.file_format='JPEG'; R.image_settings.quality=92
INKM=None
def ink(path):   # the same instant with only the bodies in it, lit from one side: raw material for the drawn impact frames
    global INKM
    if INKM is None:
        INKM=bpy.data.materials.new('ink_pass'); INKM.use_nodes=True; X.nt=n=INKM.node_tree; n.nodes.clear(); g=n.nodes.new('ShaderNodeNewGeometry'); q=n.nodes.new('ShaderNodeVectorTransform'); q.vector_type='NORMAL'; q.convert_from='WORLD'; q.convert_to='CAMERA'; n.links.new(g.outputs['Normal'],q.inputs[0]); m=n.nodes.new('ShaderNodeVectorMath'); m.inputs[1].default_value=(.5,.5,.5); m.operation='MULTIPLY_ADD'; m.inputs[2].default_value=(.5,.5,.5); n.links.new(q.outputs[0],m.inputs[0]); e=n.nodes.new('ShaderNodeEmission'); n.links.new(m.outputs[0],e.inputs[0]); o=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0],o.inputs[0])
    keep={c for r in CASTL for c in r.children if not c.name.startswith('ghost')}|{o for o in FX if o.name.startswith('Blade')}; hid=[(o,o.hide_render) for o in SC.objects if o.type=='MESH' and o not in keep]
    for o,_ in hid: o.hide_render=True
    vl=bpy.context.view_layer; vl.material_override=INKM; R.film_transparent=True; R.image_settings.file_format='PNG'; R.image_settings.color_mode='RGBA'; w=SC.view_settings; v,lk,ex=w.view_transform,w.look,w.exposure; w.view_transform='Raw'; w.look='None'; w.exposure=0; dof=cam.data.dof.use_dof; cam.data.dof.use_dof=False
    R.filepath=path[:-4]+'_tmp.png'; bpy.ops.render.render(write_still=True); os.replace(R.filepath,path)
    vl.material_override=None; R.film_transparent=False; R.image_settings.color_mode='RGB'; R.image_settings.file_format='JPEG'; SC.view_settings.view_transform=v; SC.view_settings.look=lk; SC.view_settings.exposure=ex; cam.data.dof.use_dof=dof
    for o,h in hid: o.hide_render=h
def main(shots,ts,inkf):   # film4.py render OUT START END STEP [scale%] | film4.py times OUT t,t,t [scale%]
    global SHOTS,TS
    SHOTS,TS=shots,ts; a=sys.argv[1:]; os.makedirs(a[1],exist_ok=True); n=int(END*FPS)
    fr=[int(round(float(x)*FPS)) for x in a[2].split(',')] if a[0]=='times' else range(int(a[2]),min(int(a[3]),n),int(a[4])); z=a[3:] if a[0]=='times' else a[5:]; R.resolution_percentage=int(z[0]) if z else 100
    for f in fr:
        p=f'{a[1]}/{f:05d}.jpg'
        if os.path.exists(p): continue
        q=time.time(); i,h=state(f/FPS)
        if f in inkf: ink(p[:-3]+'png')
        json.dump([i,h],open(p[:-3]+'json','w')); R.filepath=p[:-4]+'_tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(R.filepath,p); print('frame',f,SHOTS[i][1].__name__,round(time.time()-q,2),flush=True)
