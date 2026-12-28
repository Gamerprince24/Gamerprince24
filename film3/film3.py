"""IN THIS TOWN, THE SHADOW KING CHOSE ME. usage: see ../film/engine.py"""
import os,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+'/../film',D+'/../film2']; os.environ.update(TOWN='town3',CAST='cast3')
import engine
from engine import *
import beast3 as NB
from beast3 import night,claw,horn,plume,doves
TW=engine.town; FX+=NB.ALLB; ST=lambda k:T[k][0]; EN=lambda k:T[k][1]; JAKE=BULLY; JAKE.name='Jake_rig2'; MV=TW.MOVE
def lighten():   # what is too small to throw a shadow does not; walls and roofs throw it for the whole house. same picture, two thirds of the time
    import bmesh
    def cut(me,sel,name,shrink=0):
        b=bmesh.new(); b.from_mesh(me); b.faces.ensure_lookup_table(); bmesh.ops.delete(b,geom=[f for f in b.faces if not sel(f)],context='FACES')
        if shrink: b.normal_update(); bmesh.ops.split_edges(b,edges=b.edges[:]); b.normal_update(); [setattr(v,'co',v.co-v.normal*shrink) for v in b.verts]
        n=me.copy(); n.name=name; b.to_mesh(n); b.free(); return n
    L=TW.SET['plaza']; sh={}
    for o in L[:]:
        if o.name.startswith('House.'):
            m=o.data; sh.setdefault(m.name,None) or sh.__setitem__(m.name,cut(m,lambda f:f.calc_area()>.30,m.name+'_shade',.07)); q=bpy.data.objects.new('Shade'+o.name[5:],sh[m.name]); SC.collection.objects.link(q); q.parent=o; q.visible_camera=False; o.visible_shadow=False; L.append(q)
        elif o.name.startswith(('Isle','Cloud','Strings')) and o.name!='Island': o.visible_shadow=False
    o=next(x for x in L if x.name=='Dressing'); m=o.data; fine={i for i,x in enumerate(m.materials) if x.name.startswith(('blade','petal','bloom','ivy','leafg'))}; L.remove(o)
    for w in range(8):
        for small in(0,1): me=cut(m,lambda f:(f.material_index in fine)==bool(small) and int((math.atan2(f.verts[0].co.y,f.verts[0].co.x)/(2*pi)%1)*8)==w,'Dressing%d%s'%(w,'ab'[small])); q=bpy.data.objects.new(me.name,me); SC.collection.objects.link(q); q.visible_shadow=not small; L.append(q)
    bpy.data.objects.remove(o)
lighten()
CRIM=(1,.05,.04); SIL=(.80,.90,1)
#        sun colour, energy, dir | horizon, mid, top, strength | window, lamp, moon colour, moon, star
MOOD['gold']=((1,.70,.40),4.8,(.92,.12,-.72),(1,.62,.36),(.30,.55,.78),(.05,.20,.50),.85,2.2,5,(1,.95,.85),.4,.0)
MOOD['blood']=((1,.22,.14),2.6,(.80,.1,.5),(.62,.03,.03),(.26,.008,.02),(.05,.0,.012),1.0,.05,.3,(1,.3,.2),.6,.5)
MOOD['doom']=((.95,.20,.22),2.0,(.75,.1,.6),(.42,.02,.05),(.16,.008,.05),(.03,.0,.03),1.05,.05,.3,(1,.3,.3),.6,.8)
MOOD['past']=((.55,.35,1),.5,(.7,.1,.5),(.030,.014,.055),(.018,.010,.04),(.006,.004,.016),1.0,1,5,(1,1,1),0,0)
MOOD['end']=((1,.42,.12),3.2,(1.05,.1,-.5),(1,.30,.06),(.42,.05,.03),(.08,.01,.02),1.1,.0,.2,(1,.4,.2),1,.0)
MOOD['white3']=((.92,.96,1),5.0,(.62,.05,.4),(.80,.88,1),(.40,.58,.90),(.12,.26,.62),1.15,2.2,5,(1,1,1),1,1)
MOOD['dawn']=((1,.80,.58),4.8,(.88,.1,-.9),(1,.78,.62),(.42,.70,.95),(.10,.34,.78),.95,2.6,6,(1,1,1),.3,.0)
MOOD['cold']=((.45,.60,1),1.9,(.8,.1,-.6),(.16,.24,.42),(.05,.09,.22),(.012,.02,.08),1.0,.4,1,(.8,.9,1),1,1)
# ---- jolts: (time, strength). finish.py reads the same list for its impact frames
LAND=ST('landed')+.10; ROAR=LAND+1.55; GRAB=ST('caught')-.16; HIT=ST('blocked')-.10; CRACK=ST('cracked')+.62; SHATTER=ST('fell')+.34; BOOM=ST('destroy')+.72; WHITE=ST('exploded')+.06; STOPT=ST('clock')+.10; PORT=ST('king')-.15; LAST=ST('again')+.52
BEATS=[(LAND,.55),(LAND+.42,.2),(ROAR,.30),(GRAB,.35),(HIT,.50),(CRACK,.12),(SHATTER,.22),(BOOM,.55),(WHITE,.55),(PORT,.22),(STOPT,.10),(LAST,.08),(ST('jake')+.12,.10)]
def cam3(p,t,lens,dof=None,fst=2.4,roll=0):
    q=NOW[0]; a=sum(k*math.exp(-(q-b)*4.6)*(q>=b) for b,k in BEATS); shoot(V(p)+V((a*sin(q*61)*.5,0,a*sin(q*73))),V(t)+V((0,0,a*.4*sin(q*67))),lens,dof,fst,roll+a*.03*sin(q*51))
def tint(m,c,e=None): n=m.node_tree.nodes['em'].inputs; n[0].default_value=(*c,1); e is not None and setattr(n[1],'default_value',e)
def lights(x,y,e=1,s=1,col=(1,.88,.70),rc=(1,.72,.42),z=0): key((x-3.2*s,y-8.5,z+6.4),(x,y,z+4.2),800*e,col); rim((x+4.5*s,y+5,z+8.5),(x,y,z+4.4),950*e,rc)
ez=lambda a,b,t,p=2: (lambda k:1-(1-k)**p)(min(1,max(0,(t-a)/(b-a))))   # fast in, soft landing
RM=lambda ax,a: np.array(Matrix.Rotation(a,3,ax))
# ---- voxels: every block has its own place and turn
near=lambda p,a,b: np.clip((np.linalg.norm(np.asarray(p)-np.array(cam.location),axis=1)-a)/b,0,1)   # nothing small flies into the lens
def rays(t,x,y,z,L=16,k=1,w=1.1):   # a burst of spikes, wide at the heart, gone at the tip
    p=[];ww=[]
    for i in range(16): a=i*2*pi/16+t*.13+.1*sin(i*3); l=L*(.55+.45*sin(i*2.3+t*2)**2); p.append([(x+cos(a)*.3,y,z+sin(a)*.3),(x+cos(a)*l,y,z+sin(a)*l)]); ww.append([w*(.34+.2*sin(i*1.7)),0])
    RAY.set(p,np.array(ww)*np.array([1.9,1.9])+np.array([0,.9*w])); galpha(M_['ray'],.55*k)
def silk(o,streak=0,fade=0):   # light has no edges: strips fade to their sides (and to the tip), with threads of brighter dust
    R_=o; n=R_.k*R_.m*2; a=R_.o.data.attributes.new('side','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',np.stack([np.tile([-1.,1.],R_.k*R_.m),np.tile(np.repeat(np.linspace(0,1,R_.m),2),R_.k),np.repeat(np.arange(R_.k),R_.m*2)],1).ravel()); nt=R_.o.data.materials[0].node_tree; N=nt.nodes.new; K=nt.links.new
    def mt(op,x,y=None): m=N('ShaderNodeMath'); m.operation=op; [K(v,m.inputs[i]) if hasattr(v,'node') else setattr(m.inputs[i],'default_value',v) for i,v in enumerate((x,y)) if v is not None]; return m.outputs[0]
    at=N('ShaderNodeAttribute'); at.attribute_name='side'; sx=N('ShaderNodeSeparateXYZ'); K(at.outputs['Vector'],sx.inputs[0]); s=mt('POWER',mt('SUBTRACT',1,mt('POWER',mt('ABSOLUTE',sx.outputs[0]),2)),1.6)
    if fade: s=mt('MULTIPLY',s,mt('POWER',mt('SUBTRACT',1,sx.outputs[1]),fade))
    if streak: no=N('ShaderNodeTexNoise'); no.name='dust'; no.noise_dimensions='4D'; no.inputs['Scale'].default_value=streak; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,.12,1); K(at.outputs['Vector'],mp.inputs[0]); K(mp.outputs[0],no.inputs['Vector']); s=mt('MULTIPLY',s,mt('ADD',.25,mt('MULTIPLY',mt('POWER',no.outputs[0],2.2),5)))
    K(s,nt.nodes['al'].inputs[0])
silk(engine.BEAM,3.2); silk(engine.RAY,0,1.3)
def beam(x,y,w,k=1,col=(1,.92,.78)): engine.beam(x,y,w*.95,k*.75,col); BEAM.o.data.materials[0].node_tree.nodes['dust'].inputs['W'].default_value=NOW[0]*.5
class Vox:   # a swarm of splinters, no two alike, each with its own place and turn. long axis x
    def __init__(s,name,n,m,shadow=True):
        q=np.random.default_rng(n); M=C.Mesh(); B=[]
        for _ in range(n):
            a=np.sort(q.random(6))*2*pi+np.arange(6)*.35; a=np.linspace(0,2*pi,7)[:6]+q.uniform(-.3,.3,6); w=q.uniform(.55,1.05,6); x=q.uniform(-.45,.45,6); v=[(1.75+q.random()*.6,q.uniform(-.2,.2),q.uniform(-.2,.2)),(-1.3-q.random()*.4,q.uniform(-.2,.2),q.uniform(-.2,.2))]+[(x[i],cos(a[i])*w[i],sin(a[i])*w[i]) for i in range(6)]; B.append(v); M.add(v,[[0,2+i,2+(i+1)%6] for i in range(6)]+[[1,2+(i+1)%6,2+i] for i in range(6)],m,'x')
        s.o=TW.static(M,name); s.b=np.array(B); s.n=n; s.o.visible_shadow=shadow; s.o.hide_render=True; s.u=q.random((n,8)); FX.append(s.o)
    def set(s,p,h,R=None):   # p (n,3) centre, h (n,) or (n,3) half size, R (n,3,3)
        h=np.asarray(h,float); h=h[:,None] if h.ndim==1 else h; b=s.b*h[:,None,:]
        if R is not None: b=np.einsum('nij,nkj->nki',R,b)
        b=b*near(p,4,5)[:,None,None]; s.o.data.vertices.foreach_set('co',(b+np.asarray(p)[:,None]).ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False
def rots(a,b,c):   # arrays of turns about x, y, z
    n=len(a); ca,sa,cb,sb,cc,sc=np.cos(a),np.sin(a),np.cos(b),np.sin(b),np.cos(c),np.sin(c); R=np.empty((n,3,3)); R[:,0]=np.stack([cb*cc,sa*sb*cc-ca*sc,ca*sb*cc+sa*sc],1); R[:,1]=np.stack([cb*sc,sa*sb*sc+ca*cc,ca*sb*sc-sa*cc],1); R[:,2]=np.stack([-sb,sa*cb,ca*cb],1); return R
mb=mat('night_glass',(.050,.018,.090),.12,metal=.25); _b=mb.node_tree.nodes['Principled BSDF'].inputs; _b['Emission Color'].default_value=(.35,.03,.8,1); _b['Emission Strength'].default_value=.22
fist=lambda t,pos,R0,curl,sc=1,k=1,src=None: claw(t,pos,R0,curl,sc,k)
ROCK=Vox('Rubble',90,TW.stone())
CUBES=Vox('LooseBlocks',150,mb); WCUBE=Vox('LightBlocks',420,glow('lightblock',(.86,.94,1),2.2),False)

# ---- the helmet: fourteen plates over a light that is waiting to get out. head space: centre = HC
PLATE=mat('mask_plate',(.060,.048,.085),.30,metal=.8); BONE=mat('mask_bone',(.62,.58,.66),.42); SEAM=glow('mask_light',(.93,.97,1),6); VEYE=glow('mask_eye',(.62,.10,1),6); HEL=[]
def _plate(name,fn,c,v,w):
    M=C.Mesh(); fn(M)
    for i in range(len(M.v)): M.v[i]=M.v[i]-V(c)
    o=TW.static(M,name); o.rotation_mode='XYZ'; HEL.append((o,V(c),V(v),V(w))); FX.append(o)
def _skull(x,z): a=abs(x); return .36*(a/1.06)**2.6-.13*math.exp(-(x/.13)**2)*(z<.45)*min(1,(1.0-abs(z+.1))*1.6)-.15*math.exp(-((z-.44+.30*a)/.11)**2)*(a<.95)+.13*math.exp(-((a-.60)/.20)**2-((z+.42)/.24)**2)+.10*math.exp(-((a-.44)/.24)**2-((z-.02)/.15)**2)+.16*max(0,-z-.55)*a-.10*math.exp(-(x/.30)**2-((z+.86)/.16)**2)
def _brow(p):   # above the brow the plate rolls back over the crown
    x,y,z=p; a=max(0,z-.45)*1.6/.65; return (x*(1-.30*(1-cos(a))),y+.65*(1-cos(a)),z if a==0 else .45+.65*sin(a))
def poly(M,pts,y0,y1,m):   # plate cut to an outline, hammered over the skull, front at y0
    import bmesh
    b=bmesh.new(); f=b.faces.new([b.verts.new((x,0,z)) for x,z in pts])
    for i in range(-10,11):
        for co,no in(((i*.105,0,0),(1,0,0)),((0,0,i*.105),(0,0,1))): bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=co,plane_no=no)
    b.verts.index_update(); b.normal_update(); up=sum(f.normal.y*f.calc_area() for f in b.faces)>0; F=[[v.index for v in (f.verts if not up else f.verts[:][::-1])] for f in b.faces]; bd=[(e.verts[0].index,e.verts[1].index) for e in b.edges if e.is_boundary]; P=[(v.co.x,v.co.z,any(e.is_boundary for e in v.link_edges)) for v in b.verts]; b.free()
    M.add([_brow((x,y0+_skull(x,z)+.045*e,z)) for x,z,e in P],F,m,'x',True); n=len(P); M.add([_brow((x,y0+_skull(x,z)+.045,z)) for x,z,_ in P]+[_brow((x,y0+_skull(x,z)+.045+(y1-y0),z)) for x,z,_ in P],[[a_,b_,n+b_,n+a_] for a_,b_ in bd]+[[n+i for i in f[::-1]] for f in F],m,'x')
_F=[[(-1.06,1.0),(-.10,1.0),(-.16,.52),(-.62,.36),(-1.06,.62)],[(-.10,1.0),(1.06,1.0),(1.06,.52),(.55,.40),(.12,.56),(-.16,.52)],[(-1.06,.62),(-.62,.36),(-.66,.10),(-1.06,.02)],[(-.62,.36),(-.16,.52),(.12,.56),(.10,.02),(-.10,-.16),(-.14,.14),(-.66,.10)],[(.12,.56),(.55,.40),(1.06,.52),(1.06,.08),(.62,.12),(.12,.14),(.10,.02)],
    [(-1.06,.02),(-.66,.10),(-.60,-.12),(-.22,-.30),(-.40,-.66),(-1.06,-.44)],[(-.14,.14),(-.10,-.16),(-.22,-.30),(-.60,-.12),(-.66,.10)],[(.12,.14),(.62,.12),(1.06,.08),(1.06,-.36),(.46,-.42),(.10,-.20),(.10,.02)],[(-.22,-.30),(-.10,-.16),(.10,.02),(.10,-.20),(.46,-.42),(.34,-1.0),(-.30,-1.0),(-.40,-.66)],[(-1.06,-.44),(-.40,-.66),(-.30,-1.0),(-.86,-1.0),(-1.06,-.80)],[(.46,-.42),(1.06,-.36),(1.06,-.80),(.86,-1.0),(.34,-1.0)]]
for i,p in enumerate(_F): cx,cz=sum(q[0] for q in p)/len(p),sum(q[1] for q in p)/len(p); _plate('Mask%d'%i,lambda M,p=p:poly(M,p,-1.12,-.94,PLATE if i not in(1,3,6) else BONE),(cx,-1.03,cz),(cx*3.2,-2.6-abs(cz),1.2+cz*2.2),(3*sin(i*2),4*cos(i*3),3*sin(i*5)))
K3=engine.K_; TRIM=mat('king_trim',(.34,.30,.42),.25,metal=.9)
def _horn(s):
    def f(M):
        K3.plate(M,(0,.06,0),(1.16,1.10,1.13),(s*.98,s*3.12),(-.95,.72),PLATE,'x',TRIM,26,12); K3.plate(M,(0,.06,0),(1.20,1.14,1.16),(s*1.02,s*2.3),(-.20,.12),BONE,'x',None,16,4)
        K3.add(M,horn([(s*1.02,-.05,.42),(s*1.75,.10,.80),(s*2.35,.10,1.65),(s*2.35,-.25,2.65),(s*1.95,-.55,3.35)],.36,.09,14,40,.62),BONE,'x'); K3.add(M,horn([(s*1.05,-.10,-.30),(s*1.55,.0,-.55),(s*1.70,-.35,-.95)],.20,.05,10,14),BONE,'x'); K3.add(M,horn([(s*.98,.35,.70),(s*1.35,.75,1.25),(s*1.45,1.05,1.95)],.20,.06,10,16),BONE,'x')
    return f
_plate('MaskSideL',_horn(1),(1.1,0,0),(4.2,1.2,2.6),(1,-3,2)); _plate('MaskSideR',_horn(-1),(-1.1,0,0),(-4.2,1.0,2.4),(1,3,-2))
def _topp(M): K3.plate(M,(0,.06,0),(1.14,1.08,1.14),(-pi,pi),(.70,1.57),PLATE,'x',TRIM,40,8); [K3.add(M,horn([(0,-.72+.36*i,1.00+.05*(i in(1,2,3))),(0,-.52+.44*i,1.42+.06*(i in(1,2))),(0,-.10+.52*i,1.72-.05*i)],.17,.04,9,12),BONE,'x') for i in range(5)]
_plate('MaskTop',_topp,(0,.3,.8),(0,3.4,3.6),(-3,.4,.5))
def _ey(M): [poly(M,[(s*.17,-.06),(s*.76,.22),(s*.70,.03),(s*.32,-.16)],-1.165,-1.10,VEYE) for s in(-1,1)]
_plate('MaskEyes',_ey,(0,-1.1,0),(0,0,0),(0,0,0))
def _in(M): M.ball((0,.02,0),1,SEAM,'x',(1.02,.90,1.02))
_plate('MaskLight',_in,(0,0,0),(0,0,0),(0,0,0))
MASKED=[True]
def mask(t,r=None,gap=0,light=0,fall=None,eye=1,slow=.35,floor=0):   # call after the king is posed. gap: cracks open, fall: moment it comes apart
    r=r or KING; bpy.context.view_layer.update(); b=r.pose.bones['head']; H4=r.matrix_world@b.matrix@b.bone.matrix_local.inverted()@Matrix.Translation(HC); s=r.scale.x; q=max(0,(t-fall))*slow if fall else 0
    for i,(o,c,v,w) in enumerate(HEL):
        sp=o.name in('MaskEyes','MaskLight'); o.hide_render=False
        if sp and (fall and q>0): o.hide_render=True; continue
        if o.name=='MaskLight': o.hide_render=light<=0
        if o.name=='MaskEyes' and eye<=0: o.hide_render=True
        off=c+(V((c.x,-.6 if c.y<-.5 else c.y*.5,c.z)).normalized()*gap*(0 if sp else 1))+V((0,-gap*(o.name=='MaskEyes'),0)); L=Matrix.Translation(off)
        if q>0: d=v*q; L=Matrix.Translation(off+d)@(Matrix.Rotation(w.x*q*1.6,4,'X')@Matrix.Rotation(w.y*q*1.6,4,'Y')@Matrix.Rotation(w.z*q*1.6,4,'Z'))
        X=H4@L; X.translation.z=max(floor+.12,X.translation.z-(9.8*.5*q*q*2.2 if q>0 else 0)); o.matrix_world=X
    SEAM.node_tree.nodes['em'].inputs[1].default_value=light*6; VEYE.node_tree.nodes['em'].inputs[1].default_value=eye*2.2*(.9+.1*sin(t*11))

# ---- the portal: three machined rings, a whirlpool of night, torn cloud
PRING=[]; PMET=mat('portal_iron',(.05,.04,.075),.30,metal=.85); _r3=random.Random(6)
for k,(R0,n,w,m2) in enumerate(((17,30,1.0,VIO),(21.8,36,.8,CRIM),(13,24,.7,VIO))):
    M=C.Mesh(); ge=glow('portal_edge%d'%k,m2,3.0); pt=lambda a,q,z:(cos(a)*q,sin(a)*q,z)
    for q,z,rr in((R0-w,-.25,.34),(R0+w,-.25,.34),(R0,.35,.62)): M.tube([pt(i*2*pi/120,q,z) for i in range(121)],rr,PMET,'x',n=9)
    for i in range(n):
        a=2*pi*i/n; big=i%3==0; K3.add(M,horn([pt(a,R0+w*.8,0),pt(a+.03,R0+w*(2.2+big),-.3),pt(a+.10,R0+w*(3.2+2.2*big),-1.2-big)],.42+.25*big,.05,9,14),PMET,'x'); K3.add(M,horn([pt(a+.05,R0-w*.8,0),pt(a+.02,R0-w*(1.8+big),-.5),pt(a-.05,R0-w*(2.3+1.2*big),-1.4)],.30,.05,8,10),PMET,'x')
        g=[(0,-.5),(0,.5),(_r3.choice((-.4,.4)),_r3.uniform(.1,.5)),(_r3.choice((-.4,.4)),_r3.uniform(-.4,.1)),(0,-.5)]; M.tube([pt(a+(.5*2*pi/n)+x*1.5*w/R0,R0+y*1.7*w,-.55) for x,y in g],.10,ge,'x',n=5)   # runes on the underside
    M.tube([pt(i*2*pi/120,R0-w*1.35,-.2) for i in range(121)],.12,ge,'x',n=6); o=TW.static(M,'PortalRing%d'%k); o.visible_shadow=False; PRING.append(o); FX.append(o)
def _swirl():
    m=bpy.data.materials.new('swirl'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; K=nt.links.new; tc=N('ShaderNodeTexCoord'); sx=N('ShaderNodeSeparateXYZ'); K(tc.outputs['Object'],sx.inputs[0])
    def ma(op,a,b=None):
        x=N('ShaderNodeMath'); x.operation=op
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: K(v,x.inputs[i])
        return x.outputs[0]
    r=ma('SQRT',ma('ADD',ma('MULTIPLY',sx.outputs[0],sx.outputs[0]),ma('MULTIPLY',sx.outputs[1],sx.outputs[1]))); an=ma('ARCTAN2',sx.outputs[1],sx.outputs[0]); sp=ma('ADD',ma('MULTIPLY',an,3.0),ma('MULTIPLY',ma('LOGARITHM',ma('ADD',r,.6),2.718),5.2)); ph=N('ShaderNodeValue'); ph.name='phase'; arm=ma('ADD',ma('MULTIPLY',ma('SINE',ma('ADD',sp,ph.outputs[0])),.5),.5)
    no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.42; no.inputs['Detail'].default_value=3; K(tc.outputs['Object'],no.inputs['Vector']); v=ma('MULTIPLY',ma('POWER',arm,1.6),ma('MULTIPLY',no.outputs[0],1.7)); v=ma('ADD',v,ma('MULTIPLY',ma('POWER',ma('DIVIDE',r,16.5),6.0),.8)); cr=N('ShaderNodeValToRGB'); K(v,cr.inputs[0]); e=cr.color_ramp.elements; e[0].color=(.004,.0,.012,1); e[1].color=(1,.55,.95,1); e[1].position=1; x=e.new(.32); x.color=(.10,.0,.24,1); x=e.new(.62); x.color=(.62,.03,.60,1)
    em=N('ShaderNodeEmission'); em.name='em'; em.inputs[1].default_value=1.5; K(cr.outputs[0],em.inputs[0]); o=N('ShaderNodeOutputMaterial'); K(em.outputs[0],o.inputs[0]); return m
SWM=_swirl(); M=C.Mesh(); M.cyl((0,0,0),16.6,.05,SWM,'x',n=72); SWIRL=TW.static(M,'PortalSwirl'); SWIRL.visible_shadow=False; FX.append(SWIRL)
TORN=Cloud('TornClouds',64,mat('torncloud',(.20,.03,.05),1),'puff'); FX.append(TORN.o); TORN.o.visible_shadow=False; PC=V((0,6,62))
def portal(t,k=1,beamk=1,z=62):   # k: how wide it stands open
    c=V((0,6,z)); SWM.node_tree.nodes['phase'].outputs[0].default_value=-t*5.5; k=max(.001,k); u=TORN.u
    SWIRL.location=c; SWIRL.scale=(k,k,1); SWIRL.hide_render=False
    for i,o in enumerate(PRING): o.location=c+V((0,0,-1.2-1.6*i)); o.rotation_euler=(.10*sin(t*1.1+i*2),.10*cos(t*.9+i),t*(.55,-.8,1.3)[i]); o.scale=(k,k,k); o.hide_render=False
    a=u[:,0]*2*pi+t*(.35+.25*u[:,1]); R=(20+20*u[:,2])*(.35+.65*k); TORN.set(np.stack([c.x+np.cos(a)*R,c.y+np.sin(a)*R,c.z+2+9*u[:,3]-3*np.sin(a*2+t)],1),np.stack([3.2+4*u[:,4],3.2+4*u[:,4],1.6+1.6*u[:,5]],1)*min(1,k*1.3))
    if beamk: vb=[[(c.x+cos(q)*w*k,c.y+6+sin(q)*w*.8*k,c.z-1),(c.x+cos(q)*w*1.5*k,c.y+7+sin(q)*w*k,-.5)] for q,w in[(i*2*pi/3+t*.4,6) for i in range(3)]]; BEAM.o.data.materials[0].node_tree.nodes['dust'].inputs['W'].default_value=t*.35; BEAM.set(vb,[[7.5*k,11*k]]*3); tint(BEAM.o.data.materials[0],VIO); galpha(BEAM.o.data.materials[0],.10*beamk*k)
    alight(2,(c.x,c.y-6,c.z-22),60000*k*(.8+.2*sin(t*23)),VIO)
TEND,_=NB.body('Tendrils',[(np.random.rand(26*8,3),NB._tf(26,8),NB.SKIN,0) for _ in range(9)]); TEND.visible_shadow=False; FX.append(TEND)
def tendrils(t,k,reach=46,z=61):   # k: how far they are down
    out=[]; s_=np.linspace(0,1,26)
    for i in range(9): a=i*2*pi/9+.5; R_=11+3*sin(i*2.1); L=reach*(.6+.4*sin(i*1.7)**2)*max(.02,k); q=np.stack([cos(a)*R_*(1+.5*s_)+3.2*np.sin(s_*7-t*1.9+i*2)*s_,6+sin(a)*R_*(1+.4*s_)+3.2*np.cos(s_*6-t*1.6+i)*s_,z-L*s_+3*np.sin(s_*9+t*1.3+i)*s_**2],1); out.append(NB._tube(q,(1.5+.3*sin(i))*(1-s_)**.8+.05,8))
    NB.move(TEND,np.concatenate(out)); TEND.hide_render=k<=0
# ---- fire that has a shape: tongues of three colours, one inside the other
TONG=[Ribbon('Tongue%d'%i,26,12,glow('tongue%d'%i,c,e,None,al)) for i,(c,e,al) in enumerate((((.95,.025,.006),4.2,.80),((1,.10,.010),4.6,.85),((1,.34,.04),4.8,.9)))]; FX+=[x.o for x in TONG]; _u=np.random.default_rng(12).random((26,7))
def tongues(t,x,y,z,r=1.5,h=6,k=1,pal=None):
    s_=np.linspace(0,1,12)[None]; to=V(cam.location)-V((x,y,z)); to.z=0; to.normalize()
    for L,(m_,sc) in enumerate(((1,1),(.72,.62),(.46,.34))):
        u=_u; a=u[:,0]*2*pi+t*.5*(u[:,1]-.5); f=(t*(1.5+u[:,2])+u[:,3])%1; H=h*m_*(.38+.62*u[:,4])*(.55+.45*np.sin(pi*f))*(1-.25*u[:,5]); R_=r*(.55+.55*u[:,5]); bx_,by_=x+np.cos(a)*R_-to.x*.0,y+np.sin(a)*R_*.8; w=(.62+.35*u[:,6])*sc*r*.62*k
        P_=np.stack([bx_[:,None]*(1-s_*.38)+x*s_*.38+(.10+.42*s_)*s_*r*np.sin(s_*5.5-t*11-u[:,3:4]*9),by_[:,None]*(1-s_*.38)+y*s_*.38-.10*L*0+0*s_,z+.05+H[:,None]*s_],2); P_[...,0]+=to.x*.16*L; P_[...,1]+=to.y*.16*L
        TONG[L].set(P_,w[:,None]*np.sin(pi*np.minimum(1,s_*.92+.10))**.8*(1-s_)**.42*(1+.18*np.sin(s_*9-t*15+u[:,1:2]*9)))
        if pal: tint(TONG[L].o.data.materials[0],pal[L])
FIRP=((.95,.025,.006),(1,.10,.010),(1,.34,.04))
# ---- sparks: struck off, thrown, pulled down
SPK=Ribbon('Sparks',90,5,glow('spark',(1,.62,.25),13)); FX.append(SPK.o); _v=np.random.default_rng(21).random((90,6))
def sparks(t,ev,col=(1,.62,.25),g=16,w=.055):   # ev: (time,x,y,z,speed,upward bias)
    e=np.array(ev,float)[np.arange(90)%len(ev)]; u=_v; q=np.maximum(0,(t-e[:,0]))[:,None]-np.linspace(.055,0,5)[None]*(1+u[:,5:6]); q=np.maximum(0,q); a=u[:,0]*2*pi; el=(u[:,1]*1.5-.45)+e[:,5]; sp=e[:,4]*(.35+.9*u[:,2]); d=np.stack([np.cos(a)*np.cos(el),np.sin(a)*np.cos(el),np.sin(el)],1)*sp[:,None]; k=(1-np.exp(-q*2.2))/2.2
    p=e[:,None,1:4]+d[:,None]*k[...,None]; p[...,2]=np.maximum(.06,p[...,2]-.5*g*q*q); life=.35+.75*u[:,3]; o=np.clip(1-(t-e[:,0])/life,0,1)*(t>=e[:,0]); SPK.set(p,(w*o)[:,None]*np.array([.1,.5,.8,1,.6])[None]); tint(SPK.o.data.materials[0],col)
# ---- a wall of force that runs outwards
def _wall():
    m=glow('wallm',VIO,4,None,1); nt=m.node_tree; N=nt.nodes.new; K=nt.links.new; at=N('ShaderNodeTexCoord'); sx=N('ShaderNodeSeparateXYZ'); K(at.outputs['Object'],sx.inputs[0]); no=N('ShaderNodeTexNoise'); no.name='n'; no.noise_dimensions='4D'; no.inputs['Scale'].default_value=9; no.inputs['Detail'].default_value=3; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,.35); K(at.outputs['Object'],mp.inputs[0]); K(mp.outputs[0],no.inputs['Vector']); p=N('ShaderNodeMath'); p.operation='SUBTRACT'; p.inputs[0].default_value=1; K(sx.outputs[2],p.inputs[1]); q=N('ShaderNodeMath'); q.operation='POWER'; q.inputs[1].default_value=2.2; K(p.outputs[0],q.inputs[0]); mr=N('ShaderNodeMapRange'); mr.inputs[1].default_value=.42; mr.inputs[2].default_value=.62; K(no.outputs[0],mr.inputs[0]); x=N('ShaderNodeMath'); x.operation='MULTIPLY'; K(mr.outputs[0],x.inputs[0]); K(q.outputs[0],x.inputs[1]); K(x.outputs[0],nt.nodes['al'].inputs[0]); return m
WALLM=_wall(); M=C.Mesh(); M.add([(cos(i*2*pi/72)*(1+.12*j),sin(i*2*pi/72)*(1+.12*j),j) for j in(0,1) for i in range(72)],[[i,(i+1)%72,72+(i+1)%72,72+i] for i in range(72)],WALLM,'x',True); WALL=TW.static(M,'ForceWall'); WALL.visible_shadow=False; FX.append(WALL)
def wall(t,t0,x=0,y=0,h=9,sp=34,col=VIO,k=1):
    q=t-t0; WALL.hide_render=not 0<q<2.2
    if q>0: R_=.6+sp*1.5*(1-math.exp(-q*1.1)); c=cam.location; d=abs(math.hypot(c.x-x,c.y-y)-R_*1.06); WALL.location=(x,y,0); WALL.scale=(R_,R_,h*(1-math.exp(-q*7))*math.exp(-q*.8)+.02); WALLM.node_tree.nodes['n'].inputs['W'].default_value=q*2.2; tint(WALLM,col); galpha(WALLM,k*math.exp(-q*1.2)*min(1,d/6))
def crater(t,t0,x=0,y=0,k=1,col=(.62,.10,1),sc=1.0):   # the square is torn open, light underneath
    q=max(0,t-t0); g=1-math.exp(-q*9); cracks(g*(t>=t0),k*(.35+.9*math.exp(-q*1.4)+.12*sin(t*7))*(t>=t0)); CRD.o.location=CRK.o.location=(x,y,.05); CRD.o.scale=CRK.o.scale=(sc,sc,1); M_['crk'].node_tree.nodes['em'].inputs[0].default_value=(*col,1)
# ---- the living things of the town
CATS=[NB.cat('Cat%d'%i,a_,b_) for i,(a_,b_) in enumerate((((.85,.40,.12),(.95,.90,.82)),((.05,.05,.06),(.16,.15,.17)),((.62,.60,.62),(.92,.92,.92))))]
for o,p_,y_,s_ in zip(CATS,((17.2,10.6,2.9),(-3.6,13.0,1.70),(24.0,2.0,1.45)),(-.9,-.5,-1.4),(1.0,1.0,1.05)): o.location=p_; o.rotation_euler=(0,0,y_); o.scale=(s_,)*3
def life(t,wild=False):   # whales over the cloud sea, doves on the stones, cats where it is warm
    for i in(0,1): a=t*.045+(1.9 if i else 1.15); R_=(104,84)[i]; NB.whale(i,t,(cos(a)*R_,sin(a)*R_,(30,52)[i]+2.5*sin(t*.4+i*2)),a+pi,(1.7,1.15)[i])
# ---- places
def at(place,m,b=None,k=0,run=None,clock=None,ruin=0):
    for p,os_ in TW.SET.items():
        for o in os_: o.hide_render=p!=place
    CRD.o.scale=CRK.o.scale=(1,1,1); q=(b or m) if k>.5 else m; place=='plaza' and q in('gold','dawn','white3') and life(NOW[0])
    for o in CATS: o.hide_render=place!='plaza'
    E['strings'].hide_render=place!='plaza' or q in('doom','end')
    for o in TW.HOUSES: h=o['home']; q=ruin*(.5+.5*sin(h[0]*3.1+h[1])); o.location=(h[0],h[1],h[2]-5.5*q); o.rotation_euler=(.42*q*sin(h[1]),.36*q*cos(h[0]*2),h[5])
    mood(m,b,k); q=lerp(m in('blood','doom','end'),(b or m) in('blood','doom','end'),k); CROWD.clear(); dissolve(0); t=NOW[0]; TW.spin(t if run is None else run,clock=clock); TW.BG[0].hide_render=TW.BG[2].hide_render=place!='plaza'; TW.BG[1].hide_render=place!='plaza'
    MV['heart'].rotation_euler=(0,0,t*1.1); MV['heart'].location.z=6.5+.2*sin(t*1.7); E['fallmap'].inputs['Location'].default_value=(0,0,t*2.6*(run is None)); E['wave'].inputs['W'].default_value=t*.8; E['glassn'].inputs['W'].default_value=t*.5; TW.BG[0].rotation_euler=(0,0,t*.006)
    for i in range(6): o=MV['isle%d'%i]; h=o['home']; o.location=(h[0],h[1],h[2]+1.6*sin(t*.35+i*2))
    for i in(0,1): a=t*.05+(.95 if i else 2.35); R=(76,96)[i]; MV['ship%d'%i].location=(cos(a)*R,sin(a)*R,(40,54)[i]+1.2*sin(t*.6+i)); MV['ship%d'%i].rotation_euler=(.03*sin(t*.7),.02*sin(t*.5),a)
    for k_,c_ in(('r',RED),('g',GOLD),('b',(.12,.45,1))): tint(STR[k_].o.data.materials[0],c_,7*GE(c_)); tint(ORB[k_].o.data.materials[0],c_,12*GE(c_))
    tint(HALO.o.data.materials[0],WHT,9*GE(WHT)); CRD.o.location=CRK.o.location=(0,0,0); M_['crk'].node_tree.nodes['em'].inputs[0].default_value=(1,.85,.5,1); tint(M_['ring'],(.7,.35,1),2.6); tint(M_['ray'],(1,.8,.45)); tint(M_['w'],WHT); tint(BEAM.o.data.materials[0],(1,.92,.78)); tint(STORM.o.data.materials[0],(1,.45,.6)); tint(PUFM,tuple(lerp(a,b,q) for a,b in zip((.80,.70,.58),(.30,.10,.12)))); E['dial'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=lerp(1.4,.5,q)
    c=MV['heart'].data.materials[0].node_tree.nodes['Principled BSDF'].inputs; c['Emission Color'].default_value=(*[lerp(a,b,q) for a,b in zip((.2,.85,1),(1,.05,.08))],1); c['Emission Strength'].default_value=2.2
PUFM=soft('puffm3',(.8,.7,.58),.6); PUFF=Cloud('DustPuff',90,PUFM,'puff'); ASH=Cloud('Ash',130,glow('ash',(1,.35,.08),4)); FX+=[PUFF.o,ASH.o]
def billow(m,al):   # smoke with a lit top and a dark belly, thin enough to see through
    nt=m.node_tree; N=nt.nodes.new; K=nt.links.new; g=N('ShaderNodeNewGeometry'); d=N('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; d.inputs[1].default_value=(.35,-.35,.87); K(g.outputs['Normal'],d.inputs[0]); mr=N('ShaderNodeMapRange'); e=nt.nodes['em'].inputs[1].default_value; mr.inputs[1].default_value=-.9; mr.inputs[2].default_value=1; mr.inputs[3].default_value=.25*e; mr.inputs[4].default_value=1.9*e; K(d.outputs['Value'],mr.inputs[0]); K(mr.outputs[0],nt.nodes['em'].inputs[1]); nt.nodes['al'].inputs[1].default_value=al
billow(SMK.o.data.materials[0],.34); billow(PUFF.o.data.materials[0],.30)
def puff(t,ev,k=1):   # dust kicked out where something lands. ev: (time,x,y,radius)
    u=PUFF.u; n=len(ev); i=np.arange(90)%n; e=np.array(ev,float)[i]; q=np.clip(t-e[:,0],0,9); R=e[:,3]*(1-np.exp(-q*4.2))*(.5+.6*u[:,1]); a=u[:,2]*2*pi; s=.62*k*(.4+.8*u[:,4])*np.clip(q*9,0,1)*np.exp(-q*1.5)*(.5+.22*e[:,3]); p=np.stack([e[:,1]+np.cos(a)*R,e[:,2]+np.sin(a)*R,.15+R*.2*u[:,3]+q*.5],1); PUFF.set(p,np.minimum(s,2.6)*near(p,6,8))
def ash(t,x,y,r=14,h=12,k=1,up=1): u=ASH.u; f=(u[:,0]+up*t*.10*(.5+u[:,1]))%1; ASH.set(np.stack([x+(u[:,2]-.5)*2*r+1.5*np.sin(t*.8+u[:,3]*9),y+(u[:,4]-.5)*2*r,f*h],1),.075*k*(.4+u[:,5]),t*3*u[:,3])
def rubble(t,t0,x,y,R0=2,R1=8,vz=7,k=1):   # paving blown up by a hit, falls back and stays
    u=ROCK.u; a=u[:,0]*2*pi; q=max(0,t-t0); R=R0+(R1-R0)*u[:,1]*min(1,q*1.9)**.6; z=np.maximum(.1,(2+vz*u[:,2])*q-9*q*q); p=np.stack([x+np.cos(a)*R,y+np.sin(a)*R,z],1); w=q*6*(u[:,5]-.5)*(z>.12)+u[:,4]*6; ROCK.set(p,(k*(.14+.42*u[:,3]**2)*(q>0)*near(p,5,6))[:,None]*np.array([.62,1.1,.8]),rots(w,w*.7+u[:,6]*6,w*.5+u[:,2]*6))
def wave(t,t0,x=0,y=0,k=1,col=(.7,.35,1),sp=26):
    c=cam.location; k*=min(1,max(0,(math.hypot(c.x-x,c.y-y)-max(0,t-t0)*sp)/9)); rings(t,x,y,.35,t0,sp,.42,.14); tint(M_['ring'],col,2.8); galpha(M_['ring'],.85*k*math.exp(-max(0,t-t0)*1.3))
# ---- acting
def face(r,t=None,**k):   # fear and grief turn the open mouth down; flat on top it reads as a grin
    if r in(HERO,KING) and k.get('sad',0)>=.4 and 'frown' not in k: k['frown']=min(1,1.6*k.get('open',0))*max(0,1-k.get('smile',0))
    engine.face(r,t,**k)
def hero(t,x,y,dir=(0,-1),z=0,amp=.7): put(HERO,x,y,z,dir=dir,sc=1.0); idle(HERO,t,amp); arms(HERO,(.12+.03*sin(t*2),.05),(.12-.03*sin(t*2),.05),.35,.35); legs(HERO,.04,-.05,.03,.03); face(HERO,t)
def king3(t,x,y,dir=(0,-1),z=0,line=None,masked=True,sc=1.22,**f):
    put(KING,x,y,z,dir=dir,sc=sc); a=t*1.5; P(KING,'torso',.04+.025*sin(a)); P(KING,'head',.07,.015*sin(a*.7),.03*sin(a*.5)); arms(KING,(.12,.20+.02*sin(a)),(.12,.20+.02*sin(a)),.3,.3); legs(KING,.09,-.10,.08,.08); lift(KING,.03*sin(a)); f['open']=f.get('open',0)+(talk(t,line) if line else 0); f.setdefault('angry',.6 if masked else 0); face(KING,t,**f)
def vaura(t,x,y,z=0,k=1): motes(VM,t,x,y,z,2.6,7.5,.13,.35,k); galpha(SM['v'],.6*k,4.5); smoke(t,x,y,z,3.2,1.3,.55*k)
def stride(r,t,x0,y0,dir,sp,t0,amp=.62):   # walks with feet that hold the ground
    d=V((*dir,0)).normalized(); s=r.scale.x; q=t-t0; r.location=(x0+d.x*sp*q,y0+d.y*sp*q,r.location.z); walk(r,q*sp/(s*2*sin(amp)*.98)*pi/2*1.0,amp); return r.location
def shiver(r,t,k=1): a=t*43+r['s']; b=r.pose.bones; [setattr(b[n].rotation_euler,'z',b[n].rotation_euler.z+.035*k*sin(a+i)) for i,n in enumerate(('torso','head','armU.L','armU.R'))]
def gold_aura(t,r,k=1): p=r.location; galpha(SM['g'],.85*k,6); motes(GM,t,p.x,p.y,p.z,2.6,8,.13,.4,k); halos(t,p.x,p.y,p.z+3.1*r.scale.x,2.2*r.scale.x,.75*k,(1,.42,.03)); tint(HALO.o.data.materials[0],(1,.42,.03),2.6); alight(0,(p.x,p.y-3.2,p.z+4.5),900*k*(.92+.08*sin(t*13)),GOLD)
def red_flames(t,r,k=1,h=6): p=r.location; galpha(SM['r'],.85*k,6); tongues(t,p.x,p.y+.25,p.z,1.75,h*1.05,k,FIRP); flames(t,p.x,p.y+.35,p.z,1.7,h*1.5,.42*k); alight(1,(p.x,p.y-3.0,p.z+4),1100*k*(.8+.2*sin(t*27)*sin(t*11)),(1,.30,.06))
def blue_sparks(t,r,k=1): p=r.location; galpha(SM['b'],.85*k,6); bolts(t,p.x,p.y,p.z,1.9,6) if k>.3 else None; alight(2,(p.x+1,p.y-3.2,p.z+4),900*k*(.6+.4*sin(t*31)),BLUE)
def white_aura(t,x,y,z=0,k=1): galpha(SM['w'],.9*k,6); motes(WM,t,x,y,z,3.0,10,.14,.5,k); halos(t,x,y,z+3.1,2.1,.9*k,SIL); tint(HALO.o.data.materials[0],SIL,3.2); tint(M_['w'],SIL); alight(0,(x,y-3.4,z+4.6),1500*k*(.92+.08*sin(t*17)),SIL)

# ---- the crowd of this town: walkers on their own lanes round the great dial, talkers, shoppers, four running children
LANE={2:(9,1),3:(11.4,-1),4:(13.3,1),5:(15.2,-1),8:(16.8,1),10:(18.2,-1),11:(10.2,-1)}; SPOT={0:(-12,3,(1,.2)),1:(-9.4,3.6,(-1,-.2)),6:(11.5,-12.4,(.5,1)),7:(12.6,-9.7,(-.5,-1)),12:(8,8.5,(1,.4)),13:(10.6,9.4,(-1,-.4)),9:(16.9,7.4,(1,-.3)),14:(-17.2,8.9,(-1,-.3)),15:(-16.6,-8.8,(-1,-.4))}
def size(i): return .66 if i>15 else .92+.05*(i%4)
def folk(t,skip=(),glow_=0):
    for i,r in enumerate(NP):
        if i in skip: continue
        CROWD.append(r); s=r['s']
        if i in LANE:
            Rr,d=LANE[i]; sp=2.0+.12*(i%5); L=4.8*Rr; q=(t*sp+s*17)%(2*L); f=1 if q<L else -1; a=-3.97+(q if q<L else 2*L-q)/Rr
            put(r,Rr*cos(a),Rr*sin(a),0,dir=(-sin(a)*f,cos(a)*f),sc=size(i)); walk(r,t*sp*1.95/size(i)+i,.5); face(r,t,smile=.7)
        elif i>15:
            a=t*1.5+(i-16)*pi/2+.3*sin(t*2+i); put(r,-2+4.4*cos(a),-3+3.7*sin(a),0,dir=(-sin(a),cos(a)),sc=.66); run(r,t*13+i*1.7); face(r,smile=1,open=.7)
        else:
            x,y,d=SPOT[i]; put(r,x,y,0,dir=d,sc=size(i)); idle(r,t,1.5); g=max(0,sin(t*2.6+s*3)); arms(r,(.5*g+.1,.05),(1.1*g,.1),1.2*g+.1,1.3*g+.1); face(r,t,smile=.8,open=.5*abs(sin(t*9+s))*g)
    if glow_: town_auras(t,glow_)
def ringof(t,act,cx=0,cy=0,Ra=11,a0=-.5,a1=pi+.5,skip=(),out=False,sp=0):   # everybody in two or three rows on an arc, doing act(r,t)
    n=[i for i in range(20) if i not in skip]
    for j,i in enumerate(n):
        r=NP[i]; a=lerp(a0,a1,j/(len(n)-1)); q=Ra+2.7*((j*2)%3)+sp*(1+.25*sin(i*3)); x,y=cx+q*cos(a),cy+q*sin(a)
        if abs(x)<7.5 and 9.5<y<25: y=9.5
        k=-1 if not out else 1; put(r,x,y,0,dir=(k*(x-cx),k*(y-cy)),sc=size(i)); act(r,t); CROWD.append(r)
def scared(r,t): idle(r,t,.4); shiver(r,t); q=r['s']; P(r,'torso',-.08); (arms(r,(1.9,-.15),(1.9,-.15),1.6,1.6) if int(q*7)%2 else arms(r,(1.0,-.1),(1.2,-.1),1.5,1.4)); legs(r,.12,-.12,.12,.12); face(r,t,wide=1,sad=1,open=.5)
def gaze(r,t): idle(r,t,.5); P(r,'torso',-.10); P(r,'head',-.34); arms(r,(1.9,-.1) if int(r['s']*7)%2 else (.3,.15),(.3,.2),1.3,.3); face(r,t,wide=1,open=.8,sad=.5)
def flee(r,t): run(r,t*14+r['s']*3); P(r,'armU.L',2.5,.3); P(r,'armU.R',2.5,.3); face(r,wide=1.1,sad=1,open=1)
def stampede(t,q):
    for i,r in enumerate(NP): s=1 if i%2 else -1; put(r,s*(4.6+1.1*(i//2)+.10*q*(i%5)),-7+1.9*(i//3)-(8+i%3)*q,0,dir=(s*.18,-1),sc=size(i)); flee(r,t); i in(4,9,14,15) and P(r,'head',0,0,1.1*s)
def shield(r,t): idle(r,t,.4); shiver(r,t); P(r,'torso',-.12); arms(r,(1.75,-.2),(1.75,-.2),1.3,1.3); face(r,t,wide=.7,open=.6)
# ---- more pieces
g_=bpy.data.node_groups.new('dissolve','GeometryNodeTree'); [g_.interface.new_socket('Geometry',in_out=io,socket_type='NodeSocketGeometry') for io in('INPUT','OUTPUT')]   # eats a body away cell by cell, feet first
_n=lambda t,**k:(lambda x:[setattr(x,a,b) for a,b in k.items()] and x or x)(g_.nodes.new(t)); a_,z_,po,vm,fl_,wn,sx,m1,m2,cp,dg=_n('NodeGroupInput'),_n('NodeGroupOutput'),_n('GeometryNodeInputPosition'),_n('ShaderNodeVectorMath',operation='SCALE'),_n('ShaderNodeVectorMath',operation='FLOOR'),_n('ShaderNodeTexWhiteNoise'),_n('ShaderNodeSeparateXYZ'),_n('ShaderNodeMath',operation='MULTIPLY'),_n('ShaderNodeMath',operation='MULTIPLY_ADD'),_n('ShaderNodeMath',operation='LESS_THAN'),_n('GeometryNodeDeleteGeometry',domain='FACE')
vm.inputs['Scale'].default_value=3.6; m1.inputs[1].default_value=.82/6.4; m2.inputs[1].default_value=.18; cp.name='t'; cp.inputs[1].default_value=-1
for a,b in((po.outputs[0],vm.inputs[0]),(vm.outputs[0],fl_.inputs[0]),(fl_.outputs[0],wn.inputs[0]),(po.outputs[0],sx.inputs[0]),(sx.outputs[2],m1.inputs[0]),(wn.outputs['Value'],m2.inputs[0]),(m1.outputs[0],m2.inputs[2]),(m2.outputs[0],cp.inputs[0]),(cp.outputs[0],dg.inputs['Selection']),(a_.outputs[0],dg.inputs[0]),(dg.outputs[0],z_.inputs[0])): g_.links.new(a,b)
KING.children[0].modifiers.new('dissolve','NODES').node_group=g_
def dissolve(k): cp.inputs[1].default_value=k if k>0 else -1
def to_light(t,x,y,z=0,yaw=0,sc=1.22,wind=(.9,.5)):   # the eaten cells fly up as white blocks
    u=WCUBE.u; q=RM('Z',yaw); b=np.stack([(u[:,0]-.5)*3.6,(u[:,1]-.5)*1.5,u[:,2]*6.2],1); v=u[:,3]*.18+b[:,2]*.82/6.4; t0,t1=ST('faded')+.15,EN('changed')+.04; d=(t1-t0)/.50; ag=t-np.where(v<.50,t0+v*d,t1+(v-.50)*1.0); g=np.clip(ag,0,9); p=sc*(b@q.T)+np.array([x,y,z]); p=p+np.stack([wind[0]*g*(.5+u[:,4])+.35*np.sin(g*3+u[:,5]*9),wind[1]*g*(.3+u[:,5])+.3*np.cos(g*2.6+u[:,4]*9),(1.1+2.4*u[:,6])*g+.7*g*g],1)
    WCUBE.set(p,.12*(.45+.8*u[:,7])*np.clip(ag*7,0,1)*np.clip(1.25-g*.42,0,1),rots(g*3*u[:,4],g*4*u[:,5],g*2)); dissolve((t-t0)/d if t<t1 else .50+(t-t1)/1.0)
def blocks(t,drift=None,blade=None,rise=None):   # drift: (x,y,z,radius,k) blocks circling a body; blade: (hand,direction,length,k,fall time); rise: (x,y,radius,height,k)
    PP=[];HH=[];RR=[]; u=CUBES.u
    if drift: x,y,z,Rr,k=drift; w=u[:46]; f=(w[:,0]+t*.16*(.5+w[:,1]))%1; a=w[:,2]*2*pi+t*(.5+.6*w[:,3]); R_=Rr*(.75+.5*w[:,4]); PP.append(np.stack([x+np.cos(a)*R_,y+np.sin(a)*R_,z+f*7],1)); HH.append(k*(.09+.17*w[:,5]**2)*np.sin(np.pi*f)); RR.append(rots(t*w[:,5]*2,t*w[:,6]*2,a))
    if blade:
        h,d,L_,k,fall=blade; w=u[50:120]; i=np.arange(70)/69; d=np.array(V(d).normalized()); sd=np.cross(d,[0,0,1]); sd/=np.linalg.norm(sd)+1e-9; up=np.cross(sd,d); r_=.34*(1-i)**.6; p=np.array(h)+d*(.2+L_*i)[:,None]+sd*((w[:,0]-.5)*r_*1.0)[:,None]+up*((w[:,1]-.5)*r_*2.6)[:,None]; g=np.clip(k*1.6-i*.6,0,1)[:,None]; g=g*g*(3-2*g); s_=p+(w[:,2:5]-.5)*5+np.array([0,0,-2.5]); p=s_*(1-g)+p*g; hs=(.20*(1-i)**.55+.05)*g[:,0]; ro=(1-g[:,0])*7
        if fall is not None: q=np.clip(t-fall-.55*(1-i)*w[:,5]-.10*w[:,6],0,9); p=p+np.stack([(w[:,3]-.5)*1.6*np.minimum(q,.9),(w[:,4]-.5)*1.6*np.minimum(q,.9),-4.9*q*q],1); ro=np.minimum(q,.8)*6*w[:,5]; p[:,2]=np.maximum(p[:,2],hs)
        PP.append(p); HH.append(hs[:,None]*np.array([1.9,.75,1.0])); RR.append(rots(ro*w[:,5],ro*w[:,6]-math.asin(d[2]),ro*0+math.atan2(d[1],d[0])))
    if rise: x,y,Rr,H_,k=rise; w=u; a=w[:,0]*2*pi; R_=Rr*np.sqrt(.08+.92*w[:,1]); PP.append(np.stack([x+np.cos(a)*R_,y+np.sin(a)*R_,(w[:,2]*H_)*k+.2*np.sin(t*1.6+w[:,3]*9)*k],1)); HH.append((.12+.34*w[:,4]**2)*min(1,k*4)); RR.append(rots(t*w[:,5]*k,t*w[:,6]*k,a))
    p=np.concatenate(PP)[:150]; h_=np.concatenate([h if np.ndim(h)>1 else np.repeat(np.asarray(h)[:,None],3,1) for h in HH])[:150]; r_=np.concatenate(RR)[:150]; n=150-len(p); CUBES.set(np.pad(p,((0,n),(0,0))),np.pad(h_,((0,n),(0,0))),np.concatenate([r_,np.repeat(np.eye(3)[None],n,0)]))
def bubble(x,y,z,Rr,k=1,col=SIL,core=0): DOME.location=(x,y,z); DOME.scale=(max(.01,Rr),)*3; DOME.hide_render=False; tint(M_['dome'],col,3.2); galpha(M_['dome'],.85*k); CORE.hide_render=core<=0; CORE.location=(x,y,z); CORE.scale=(max(.01,Rr*.55),)*3; tint(M_['core'],col); galpha(M_['core'],.5*core)
def prop(name,fn): M=C.Mesh(); fn(M); o=TW.static(M,name); FX.append(o); return o
LOAF=[prop('Loaf%d'%i,lambda M:(M.ball((0,0,0),.34,mat('crust',(.82,.47,.16),.7),'x',(1.5,1,.8)),[M.box((-.25+.25*j,-.02,.25),(.06,.34,.05),mat('flour',(.98,.92,.8),.9),'x',.01,rot=C.Matrix.Rotation(.4,4,'Z')) for j in range(3)])) for i in range(4)]
def lit(p,e=1,col=(1,.88,.72),rc=(1,.72,.42),d=9,s=1,h=6.4,re=1):   # key 40 degrees off the lens, rim from behind; call after the camera is set
    v=V(cam.location)-V(p); v.z=0; v.normalize(); a=Matrix.Rotation(-.7*s,3,'Z')@v; b=Matrix.Rotation(.6*s,3,'Z')@-v; key(V(p)+a*d+V((0,0,h)),p,900*e*(d/9)**2,col); rim(V(p)+b*7+V((0,0,4.5)),p,1000*e*re,rc)
RD=dict(col=(1,.80,.76),rc=(.62,.20,1)); CL=dict(col=(.86,.92,1),rc=(.75,.88,1)); DW=dict(col=(1,.92,.82),rc=(1,.86,.62))
def dol(u,p0,p1,q0,q1=None,l0=34,l1=None,dof=None,fst=2.4,roll=0): cam3(V(p0).lerp(V(p1),u),V(q0).lerp(V(q1 or q0),u),lerp(l0,l1 or l0,u),dof,fst,roll)
def strike(t,k=1,seed=0): storm(t,0,22,34,66,k,seed); n=int(t*9)+seed; fl=max(0,sin(n*7.3+1.1))**8*k; bg.inputs[1].default_value+=.8*fl; alight(1,(-14,-6,30),90000*fl,(1,.5,.6))
def fly(r,x,y,z,t): r.location=(x,y,z); legs(r,.25+.08*sin(t*3),-.12+.08*sin(t*3+1),.35,.55); arms(r,(.15,.75+.06*sin(t*2.6)),(.15,.75-.06*sin(t*2.6)),.2,.2)
HZ,KZ=4.62,5.64; HP,KP=(-2.8,-13),(2.8,-13); C0=(0,0)
def duo(t,masked=False,hs=1,crowd_=True,d=0,mo='doom'):   # the two of them face to face on the dial
    at('plaza',mo,run=STOPT); crowd_ and ringof(t,scared,0,-13,13.5,.25,pi-.25,skip=(16,17)); hero(t,*HP,(1,-.50)); king3(t,KP[0]+d,KP[1],(-1,-.62),masked=masked); vaura(t,KP[0]+d,KP[1],0,.8); blocks(t,drift=(KP[0]+d,KP[1],0,3.4,1)); masked and mask(t)
def others(t,act=scared,y=-4): 
    for r,x,d in((MAYOR,-8.6,1),(JAKE,8.8,-1),(BAKER,11.6,-1)): put(r,x,y,0,dir=(d*.6,-1),sc=1); act(r,t)

# ================================================================ 1 the town and its story
def S_town(t,u):
    at('plaza','gold'); folk(t); dol(ss(u,-.2,1.2),(66,-98,58),(36,-82,46),(4,6,6),(2,10,12),30); doves(t,2,-22,max(0,t-ST('town')-.7),8)
def S_years(t,u):   # a hundred years run over the dial
    q=t-TS[TI['years']]; at('plaza','gold',run=t*5,clock=9.4+q*q*3.1+q*1.2); folk(t); dol(u,(-9,6,21),(7,3,25),(0,41,29),(0,41,31),30,33); birds(t)
def S_legend(t,u):   # five children on five plinths, a hand of blocks comes down out of the dark
    at('legend','past'); k=ss(u,.0,.85)
    for i,j in enumerate((16,19,18,17,7)): r=NP[j]; x=(i-2)*3.6; put(r,x,1.2-.9*abs(i-2),1.16+.55*(i==2),dir=(-x*.05,-1),sc=.62); scared(r,t); P(r,'head',-.42*k)
    night(t,(0,17,-6),sc=1.05,spread=.35+.4*k,heat=.5,eyes=.3+.9*ss(u,.25,.5),chest=(.35,0,0),head=(.10,0,.05*sin(t)),upL=(.4,-.5,0),upR=(.4,.5,0)); a=.10*sin(t*2.2); fist(t,(lerp(-7,0,k)+.6*sin(t*1.4),2.6,lerp(17,9.8,k)+a),RM('Y',.14*sin(t))@RM('X',pi*.92),.22+.12*sin(t*3),1.0,ss(u,-.2,.45),lambda t,u_:np.stack([-6+(u_[:,0]-.5)*18,9+6*u_[:,1],14+9*u_[:,2]],1))
    fog(t,0,2,13,.8); motes(GM,t,0,0,0,12,9,.09,.12); dol(u,(-5.5,-16,3.0),(2.0,-15.0,3.6),(0,1.5,5.4),(0,1.5,6.2),27); key((-6,-9,12),(0,1,3),2600,(1,.80,.55)); rim((7,9,13),(0,1,5),4200,VIO); alight(0,(0,3.5,13),1600,VIO)
def S_strong(t,u):   # the strongest one: he flexes, gold runs up his arms, fingers close behind him
    at('legend','past'); r=NP[18]; put(r,0,1.2,1.71,dir=(0,-1),sc=.62); a=TS[TI['strong']]; k=ss(t,a+.15,a+.55); idle(r,t,.5); P(r,'torso',-.08*k); arms(r,(1.5*k,.95*k),(1.5*k,.95*k),1.9*k+.04*sin(t*30),1.9*k); face(r,t,smile=1,angry=.7,open=.3*k)
    for i,j in enumerate((16,19,None,17,7)):
        if j is not None: x=(i-2)*3.6; put(NP[j],x,1.2-.9*abs(i-2),1.16,dir=(-x*.3,-1),sc=.62); idle(NP[j],t); P(NP[j],'head',0,0,.5*(1 if x<0 else -1)); face(NP[j],t,wide=.8,open=.4)
    motes(GM,t,0,1.2,1.7,1.5,5,.13,.5,k); halos(t,0,1.2,3.6,1.35,.8*k,(1,.42,.03)); tint(HALO.o.data.materials[0],(1,.42,.03),2.6); q=ss(u,.3,1); fist(t,(0,5.4-1.5*q,10.2-2.2*q),RM('X',pi*.86),.25+.2*q,1.1); fog(t,0,2,13,.7)
    dol(u,(2.8,-8.4,2.5),(1.4,-7.6,2.9),(0,1.2,4.3),(0,1.2,4.7),30,None,(0,1.2,4),3); key((-4,-6,9),(0,1.2,4.5),1100,(1,.82,.55)); rim((4,7,10),(0,1.2,4.5),2400,VIO); alight(0,(0,-1,4),260*k,GOLD)
def S_takes(t,u):   # the fist shuts; the gold is torn out of him
    at('legend','past'); r=NP[18]; a=TS[TI['takes']]; night(t,(0,17,-6),sc=1.05,spread=.75,heat=.8,eyes=1.2,jaw=(.35,0,0),chest=(.42,0,0),head=(.15,0,0),upL=(.4,-.5,0),upR=(.4,.5,0)); k=ss(t,a+.05,a+.5); d=ss(u,.55,.95); z=1.71+1.0*k*(1-d); put(r,0,1.2,z,dir=(0,-1),sc=.62); idle(r,t,.3); shiver(r,t,2*k*(1-d)); P(r,'torso',-.25*k+.5*d); P(r,'head',-.4*k+.8*d); arms(r,(-.35*k+.5*d,.7*k*(1-d)),(-.35*k+.5*d,.7*k*(1-d)),.4,.4); legs(r,.15*k,-.1*k,.4*k,.2*k); face(r,wide=k*(1-d),open=k*(1-d),sad=1)
    STR['g'].set([[(1.0*sin(i*2.1+x*5+t*3)*(1-x)*.9,1.2+.4*cos(i+x*4)*(1-x),z+2.6+(10.6-z-2.6)*x+.2*sin(x*9+t*8+i)) for x in np.linspace(0,1,22)] for i in range(8)],np.tile(np.sin(np.linspace(.15,pi*.92,22))*.085*k*(1-d),(8,1))); ORB['g'].set([(1.0*sin(i*2.1+q*5+t*3)*(1-q)*.9,1.2,z+2.6+(8-z)*q) for i in range(8) for q in[(t*1.6+i*.37)%1]],np.full(8,.13)*k*(1-d))
    fist(t,(0,1.9,12.6+.10*sin(t*30)*k),RM('X',pi*1.0),.25+.52*k,1.1); motes(GM,t,0,1.6,8,2.2,3,.12,.7,k); rays(t,0,2.6,10,9,.9*k*(1-d),.8); tint(M_['ray'],GOLD); fog(t,0,2,13,.7); dol(u,(-4.6,-9.5,2.2),(-3.6,-10.6,2.6),(0,1.4,6.0),(0,1.4,6.4),25); key((-4,-6,9),(0,1.2,4.5),900,(1,.82,.55)); rim((4,7,10),(0,1.2,5),2600,VIO); alight(0,(0,-1,9),900*k,GOLD)
def S_survive(t,u):   # and the stolen gold runs through the streets, house by house
    at('plaza','cold','gold',.9*ss(u,.05,.8)); a=TS[TI['survive']]; rings(t,0,0,.5,a+.05,34,1.0,.22); tint(M_['ring'],(1,.55,.10),3); folk(t); beam(0,0,2.0,1-ss(u,.3,1),(1,.62,.2)); motes(GM,t,0,0,0,22,14,.25,.3); dol(u,(-7,-34,21),(5,-33,17),(0,12,11),(0,14,13),27)
# ================================================================ 2 the powers
def S_mayor(t,u):   # checks his watch-chain, plants the cane, lets everybody admire the gold
    at('plaza','gold'); folk(t,(3,8,11)); a=TS[TI['mayor']]; k=ss(t,a+.35,a+.65); put(MAYOR,0,-6,0,dir=(-.08,-1),sc=1.06); idle(MAYOR,t,.8); P(MAYOR,'torso',-.07*k,.03*sin(t*2)); P(MAYOR,'head',-.12*k,.05*sin(t*1.7),.10*sin(t*1.3)); arms(MAYOR,(.25+.9*k,.35*k+.1),(.45-.25*pop(t,a+.2,.2)*(1-k),.12),.5+.4*k,.35); face(MAYOR,t,smile=1,open=.15*k); gold_aura(t,MAYOR,k); wave(t,a+.45,0,-6,.8,(1,.62,.15),15)
    doves(t,0,-11,max(0,t-a-.42),6)
    dol(u,(-3.6,-17.6,1.5),(2.6,-17.4,2.0),(0,-6,4.6),(0,-6,4.7),30,None,(0,-6,4),3.2); lit((0,-6,4.2))
def S_jake(t,u):   # knocks his fists together and goes up like a torch
    at('plaza','gold'); folk(t,(0,1,14,2,11)); a=TS[TI['jake']]; k=ss(t,a+.30,a+.42); x,y=-7,-3; put(JAKE,x,y,0,dir=(1,-.55),sc=1.0); idle(JAKE,t,.7); w=ss(t,a,a+.18)*(1-ss(t,a+.22,a+.30)); q=ss(t,a+.42,a+.75); arms(JAKE,(1.25,.45*w-.28*(1-w)*(1-q)+.55*q),(1.25,.45*w-.28*(1-w)*(1-q)+.55*q),1.2+.4*q,1.2+.4*q); P(JAKE,'torso',.10*(1-q)-.08*q,0,.05*sin(t*4)); P(JAKE,'head',.05-.15*q); legs(JAKE,.12,-.12,.1,.1); face(JAKE,t,smile=1.2,angry=1,open=.5*q); red_flames(t,JAKE,k*(1+.4*math.exp(-max(0,t-a-.3)*4)),6.4); sparks(t,[(a+.30,x+.9,y-1.2,4.3,15,.5)]); wave(t,a+.30,x,y,.9,(1,.30,.05),16); puff(t,[(a+.30,x,y,3)])
    dol(u,(2.6,-12.6,1.2),(.4,-14.2,1.9),(x,y,4.0),(x,y,4.2),29,None,(x,y,4),3); lit((x,y,4),s=-1)
def S_baker(t,u):   # blue sparks between the mitts, the loaves dance
    at('plaza','gold'); folk(t,(9,5,12,13,4)); x,y=16.9,5.0; a=TS[TI['baker']]; k=ss(t,a+.25,a+.5); put(BAKER,x,y,0,dir=(-.93,-.42),sc=1.0); idle(BAKER,t,1.1); arms(BAKER,(1.25+.12*sin(t*6),.10),(1.25-.12*sin(t*6),.10),.85+.1*sin(t*5),.85-.1*sin(t*5)); P(BAKER,'head',-.04,.07*sin(t*3),.1*sin(t*2)); face(BAKER,t,smile=1.2,open=.35,blink=.4*k); blue_sparks(t,BAKER,k)
    for i,o in enumerate(LOAF): q=t*2.6+i*pi/2; o.hide_render=False; o.location=(x-2.0+1.5*cos(q)*.9,y-.9+1.5*sin(q)*.4,5.3+.5*sin(q*1.3+i)); o.rotation_euler=(q,q*.7,0)
    h=(x-1.6,y-.75,3.4); p=[]; g=np.random.default_rng(int(t*18))
    dol(u,(6.8,-4.6,3.0),(7.8,-6.4,3.4),(x-.3,y,3.9),(x,y,4.2),31,None,(x,y,4),3); lit((x,y,4),s=1)
def S_me(t,u):   # everybody shines as they pass. One boy does not
    at('plaza','gold'); folk(t,(16,17,18,19,2,11),.9); hero(t,0,-5,(0,-1)); q=ss(u,.2,.7); P(HERO,'head',.05+.2*q,0,.3*sin(t*1.1)); arms(HERO,(.25,.02),(.3,.02),.5,.6); face(HERO,t,sad=.6); motes(GM,t,0,4,0,15,8,.13,.25,.8)
    for j,(i,d) in enumerate(((2,1),(11,-1))): r=NP[i]; x=d*(-7+3.2*(t-TS[TI['me']])*1.0)+d*0; put(r,x,-2.0+5.0*j-1.5*j,0,dir=(d,0),sc=1); walk(r,t*6.2+i,.5); face(r,t,smile=1)
    dol(u,(-1.6,-17.5,3.0),(1.6,-17.0,2.8),(0,-5,4.3),None,31,None,(0,-5,4),2.6); lit((0,-5,4),.85)
def S_palm(t,u):   # he tries. a cough of smoke
    at('plaza','gold'); folk(t,(16,17,18,19,2,11)); a=TS[TI['palm']]; hero(t,0,-5,(.25,-1)); k=ss(t,a+.05,a+.4); f=a+.62; j=math.exp(-abs(t-f)*16); arms(HERO,(.2,.02),(1.35*k,-.18),.4,.55+.15*j); P(HERO,'torso',.06*k); P(HERO,'head',.30*k-.1*j+.2*ss(t,f+.1,f+.4),0,-.16*k); face(HERO,t,sad=.4+.6*ss(t,f,f+.3),angry=.5*(1-ss(t,f,f+.2)),frown=ss(t,f+.1,f+.3)); h=V(hand(HERO,'R')); q=max(0,t-f); u_=PUFF.u; g=np.arange(90)<9
    PUFF.set(np.stack([h.x+(u_[:,0]-.5)*(.4+q),h.y-.25+(u_[:,1]-.5)*(.4+q),h.z+.4+q*1.6*(.5+u_[:,2])],1),g*.17*(.5+u_[:,3])*min(1,q*9)*math.exp(-q*1.9)); dol(u,(2.6,-12.6,5.4),(2.0,-12.9,5.7),(-.4,-5.6,4.2),None,38,None,(-.3,-5.6,4),2.2); lit((0,-5,4),.8)
def S_laugh(t,u):   # the whole ring of them, from above, turning
    at('plaza','gold'); ringof(t,laugh,0,-3,7.6,0,2*pi*.95); [put(r,x,y,0,dir=(-x,-3-y),sc=1) or laugh(r,t) for r,x,y in((JAKE,-4.6,-7.6),(MAYOR,5.0,1.4),(BAKER,-5.6,1.2))]; hero(t,0,-3,(0,-1)); cower(HERO,t*.25); P(HERO,'head',.42); arms(HERO,(.3,.0),(.3,.0),.6,.6); lift(HERO,-.05); legs(HERO,.05,-.05,.05,.05); face(HERO,t,sad=1,frown=1); CROWD.clear()
    a=-1.9+.5*u; dol(u,(17*cos(a),-3+17*sin(a),15.5),(17*cos(a),-3+17*sin(a),14),(0,-3,2.4),None,30); lit((0,-3,3),1.2,d=12)
def S_kid(t,u):   # Jake leans in and points
    at('plaza','gold'); ringof(t,laugh,0,-3,8.5,.35,pi-.3,(2,3)); o=talk(t,'kid'); x,y=1.2,-6.2; put(JAKE,x,y,0,dir=(-.35,-1),sc=1.02); idle(JAKE,t); P(JAKE,'torso',.20+.04*o,.05*sin(t*5)); P(JAKE,'head',.10-.10*o,.10*sin(t*6)); arms(JAKE,(.5,.45),(1.35+.07*sin(t*13)*o,.06),1.9,.05); face(JAKE,t,smile=1.2,angry=.8,open=1.0*o+.1); red_flames(t,JAKE,.7,6); put(BAKER,-5.5,1.6,0,dir=(.4,-1),sc=1); laugh(BAKER,t); CROWD.clear()
    dol(u,(-2.8,-14.6,2.3),(-3.6,-14.2,2.7),(.4,-6.2,4.3),(.3,-6.2,4.4),33,None,(x,y,4.6),2.6,-.05); lit((x,y,4.4),s=-1)
def S_down(t,u):   # he takes it
    at('plaza','gold'); ringof(t,laugh,0,-3,6.8,.2,pi-.2); hero(t,0,-6,(.06,-1)); P(HERO,'torso',.12+.05*u); P(HERO,'head',.24+.16*ss(u,.1,.7),0,.05); arms(HERO,(.22,.0),(.22,.0),.5,.5); face(HERO,t,sad=1.2,frown=1,blink=.35+.4*ss(u,.5,.8)); CROWD.clear(); dol(u,(1.9,-13.0,3.5),(1.2,-12.7,3.3),(0,-6,4.35),None,42,None,(0,-6.6,4.5),1.7); lit((0,-6,4.4),.8)
# ================================================================ 3 the sky turns
def S_then(t,u):   # a shadow slides over the stones; one after another they look up
    k=ss(u,.1,.95); at('plaza','gold','blood',.55*k); ringof(t,lambda r,t:(laugh(r,t) if u<.22+.3*(r['s']%1) else gaze(r,t)),0,-3,9,.15,pi-.15); hero(t,0,-6,(.1,1)); P(HERO,'head',-.30*k); face(HERO,t,wide=k); SMK.o.hide_render=True; dol(u,(1.6,-12.8,2.0),(1.0,-12.6,1.7),(0,-3,5.4),(0,0,9.5),27); lit((0,-6,4),.6*(1-.4*k)); CROWD.clear()
def S_red(t,u):   # the colour drains out of the sky, a hole opens in it
    at('plaza','gold','blood',lerp(.45,1,ss(u,0,.55))); folk(t*0+20,(16,17,18,19)); [gaze(r,t) or P(r,'head',-.3) for i,r in enumerate(NP) if i<16]; portal(t,.30*ss(u,.45,1),0); birds(t*1.0-TS[TI['red']]+1.6); strike(t,ss(u,.4,.8)); leaves(t,0,-14,18,6); dol(u,(3,-41,4.6),(-1.5,-42,4.0),(0,14,20),(0,12,30),25)
def S_stop(t,u):   # the pendulum sticks in mid swing
    r_=min(t,STOPT); at('plaza','blood',run=r_); q=math.exp(-max(0,t-STOPT)*9)*sin(max(0,t-STOPT)*70); MV['pend'].rotation_euler.y+=.02*q; MV['min'].rotation_euler.y+=.10*q; MV['hour'].rotation_euler.y+=.04*q; portal(t,.3,0); strike(t,.5,3); dol(u,(-4.4,16.5,18),(-1.6,17.5,15.5),(0,41,29),(0,41,27.5),27); key((-9,24,30),(0,41,27),14000,(1,.55,.45)); rim((13,30,34),(0,41,30),5000,VIO)
def S_still(t,u):   # leaves hang in the air. he turns his head, nothing else moves
    at('plaza','blood',run=STOPT); ringof(STOPT,gaze,0,-3,11,.1,pi-.1); leaves(STOPT,0,-8,9,2); LEAF.o.hide_render=False; hero(t,0,-7,(0,-1)); P(HERO,'head',-.14,0,.75*sin(u*pi*1.3)); arms(HERO,(.5,.1),(.5,.1),.9,.9); face(HERO,wide=1,open=.35,sad=.4); dol(u,(-3.2,-15.6,3.7),(-1.9,-16.1,3.9),(0,-7,4.4),None,33,None,(0,-7,4.4),2.6); lit((0,-7,4.3),.8,**RD)
def S_portal(t,u):   # the sky tears open
    a=PORT; k=pop(t,a,.9); at('plaza','blood',run=STOPT); ringof(t,gaze,0,-10,12,.0,pi,(4,5)); hero(t,1.6,-17,(-.1,1)); P(HERO,'head',-.42); P(HERO,'torso',-.08); arms(HERO,(1.7,.0),(.3,.2),1.5,.4); face(HERO,wide=1); portal(t,.3+.7*min(1.08,k),ss(t,a+.3,a+.9)); strike(t,1); blocks(t,rise=(0,-4,16,13*ss(t,a+.2,a+2.2),ss(t,a+.2,a+.8))); tendrils(t,ss(t,a+.35,a+1.9),44); leaves(t,0,-10,16,5); wave(t,a+.12,0,0,.7,VIO,30); CROWD.clear()
    dol(u,(4.8,-31,1.4),(-2.4,-30,1.7),(0,4,22),(0,4,25),21,None,None,2.4,.05*sin(t*.8)); lit((1.6,-17,4),.7,**RD)
CROUCH=dict(hip=(.42,0,0),legL=(-.42,.10,0),legR=(-.42,-.10,0),chest=(.52,0,0),head=(-.35,0,0),upL=(-1.0,-.22,0),upR=(-1.0,.22,0),loL=(.05,0,0),loR=(.05,0,0))
STAND=dict(hip=(0,0,0),legL=(0,.04,0),legR=(0,-.04,0),chest=(.12,0,0),head=(-.05,0,0),upL=(.15,-.22,0),upR=(.15,.22,0),loL=(-.45,0,0),loR=(-.45,0,0))
ROARP=dict(hip=(.04,0,0),legL=(-.04,.10,0),legR=(-.04,-.10,0),chest=(.10,0,0),head=(.10,0,0),upL=(.45,-.80,0),upR=(.45,.80,0),loL=(-1.15,0,0),loR=(-1.15,0,0))
mixp=lambda A,B,k:{n:tuple(lerp(x,y,k) for x,y in zip(A[n],B[n])) for n in A}
def S_drop(t,u):   # the Night folds its wings, comes out of the hole head first and hits the square like a train
    at('plaza','blood','doom',.6*u,run=STOPT); ringof(t,gaze if t<LAND else flee,0,-4,13,-.3,pi+.3,(4,5),t>=LAND,max(0,t-LAND)*6); portal(t,1,1); tendrils(t,1,40); strike(t,1,5); q=max(0,t-LAND); f=min(1,max(0,(t-(LAND-.62))/.62)); k=ss(t,LAND-.10,LAND+.03); sink=1.1*math.exp(-q*5)*(t>=LAND)
    night(t,(0,6-5*f,60*(1-f**1.7)-sink),sc=max(.01,ss(f,0,.45)),pitch=1.15*(1-k),spread=.02+.55*math.exp(-q*3)*k,eyes=.03+1.2*(q>0)*0,heat=.5+3*math.exp(-q*2)*k,tail=1+1.6*(1-k),jaw=(.1,0,0),**mixp(STAND,CROUCH,k)); smoke(t,0,0,0 if q else 60*(1-f**1.7)+6,10 if q else 3.5,5,2.2*(q>0)+1.2*(q<=0)*(f>0)); puff(t,[(LAND,0,0,16)],3.0); rubble(t,LAND,0,0,2,13,13,2.2); wave(t,LAND,0,0,1,VIO,36); wall(t,LAND,0,0,11,30); crater(t,LAND,0,-1); sparks(t,[(LAND,0,-2,1,34,.5)],(.75,.35,1),20,.10); alight(0,(0,-6,5),16000*math.exp(-q*4)*(t>LAND-.02),VIO); k=ss(t,LAND-.55,LAND-.05); dol(k,(-3,-34,2.4),(-1.5,-35,2.2),(0,2,34),(0,0,8),22); lit((0,-10,3),.8,d=14,**RD)
def S_rise(t,u):   # smoke. four eyes open in it. then the wings
    at('plaza','doom',run=STOPT); a=TS[TI['rise']]; ringof(t,scared,0,-2,15,-.1,pi+.1); portal(t,1,.6); tendrils(t,1,34); strike(t,.8,7); q=ss(u,.22,.78); w=pop(t,a+.45*(ROAR-a),.55); night(t,(0,1,0),spread=.10+.90*min(1.06,w),flap=.10*sin(t*2.4)*w+.35*(1-min(1,w)),eyes=ss(u,.04,.12)*(1.35-.35*q),heat=.5+.7*q,jaw=(.12*q,0,0),**mixp(CROUCH,STAND,q)); smoke(t,0,0,0,11,4+3*(1-q),2.4-.9*q); crater(t,LAND,0,-1); hero(t,-3.0,-21.5,(.1,1)); P(HERO,'head',-.4*q); P(HERO,'torso',-.12*q); arms(HERO,(.6,.35),(.6,.35),.8,.8); face(HERO,wide=1); CROWD.clear(); alight(0,(0,-7,9),5000*q,VIO); leaves(t,0,-12,14,9*min(1,w))
    dol(ss(u,0,1),(3.6,-30.5,1.6),(2.4,-32.0,1.3),(0,-2,8),(0,-2,13.0),23); lit((0,-4,10),1.9,d=18,**RD)
def S_roar(t,u):   # a voice like a landslide
    at('plaza','doom',run=STOPT); k=ss(t,ROAR-.12,ROAR+.05)*(1-ss(t,ROAR+.95,ROAR+1.25)); j=.05*sin(t*47)*k; portal(t,1,.7); tendrils(t,1,34); strike(t,1,11); p=mixp(mixp(STAND,CROUCH,.35*(1-k)),ROARP,k); p['head']=(p['head'][0],j,.08*sin(t*31)*k); fn=night(t,(0,1,0),spread=.75+.27*k,flap=-.12*k+.03*sin(t*37)*k,heat=1+1.8*k,eyes=1+.4*k,jaw=(.95*k,0,.05*sin(t*43)*k),**p); m_=fn('jaw',(0,-6.5,18)); wave(t,ROAR,0,-4,.9,(.9,.3,.8),44); wall(t,ROAR,0,-1,6,34,VIO,.7); crater(t,LAND,0,-1,1+k); motes(VM,t*3,float(m_[0]),float(m_[1])-3,float(m_[2])-6,6,7,.10,.9,k); smoke(t,0,0,0,10,4,1.7); alight(0,tuple(m_+np.array([0,-5,-1])),7000*(.2+k),VIO); hero(t,-2.4,-22,(.1,1)); P(HERO,'torso',-.25*k); P(HERO,'head',-.3); arms(HERO,(1.9,.2),(1.9,.2),1.7,1.7); legs(HERO,.3*k,-.25*k,.3,.1); shiver(HERO,t,2); dol(u,(-7.0,-26.5,4.6),(-5.0,-28.5,4.0),(0,-3,14.2),(0,-3,15.2),24,None,None,2.4,.06); lit((0,-5,16),2.6,d=18,**RD); leaves(t*2,0,-14,14,16*k,3.5)
def S_shrink(t,u):   # they run. behind them it folds its wings round itself, and a man steps out of the feathers
    at('plaza','doom',run=STOPT); a=TS[TI['shrink']]; stampede(t,t-a); [put(r,x*(1+.5*(t-a)),y-7*(t-a),0,dir=(x*.08,-1),sc=1) or flee(r,t) for r,x,y in((MAYOR,-5.4,-13.5),(BAKER,5.8,-12))]; portal(t,1,.6); strike(t,.7,13); k=ss(u,.02,.62); w=ss(u,.50,.80); king3(t,0,0,(0,-1)); P(KING,'torso',.30*(1-w)); P(KING,'head',.35*(1-w)); dissolve(.9*(1-w)); w>.35 and mask(t,eye=w)
    if k<.995: night(t,(0,1*(1-k),0),sc=lerp(1,.25,k),spread=.75*(1-ss(u,0,.35)),loose=k*.95,heat=1+2*k,eyes=1-k,**mixp(STAND,CROUCH,k*.6))
    smoke(t,0,0,0,lerp(10,2.6,k),lerp(9,5,k),2.6*sin(pi*min(1,k*.9+.1))+.7); vaura(t,0,0,0,w) if w>.6 else None; crater(t,LAND,0,-1); wave(t,a+.62*(TS[TI['shrink']+1]-a),0,0,.8,VIO,20); CROWD.clear(); alight(0,(0,-4,5),3000*(1-u)+900,VIO); dol(u,(2.6,-30,2.5),(1.6,-27,2.3),(0,-4,9),(0,-2,5.0),27); lit((0,-6,5),1.1,d=13,**RD)
# ================================================================ 4 he chooses
KW=1.9   # walking speed of the king
def ky(t): return -3.5-KW*(t-TS[TI['ignored']])
def kwalk(t,y,x=0,dir=(0,-1)): put(KING,x,y,0,dir=dir,sc=1.22); walk(KING,(t*KW)/(1.22*2*sin(.42))*pi/2*1.02,.42); P(KING,'torso',.05,.03*sin(t*2.6)); arms(KING,(.18*sin(t*3),.22),(-.18*sin(t*3),.22),.25,.25); P(KING,'head',.06); face(KING,t,angry=.6); vaura(t,x,y,0,1); blocks(t,drift=(x,y,0,3.6,1))
def S_ignored(t,u):   # the Mayor bows; the King does not even turn his head
    at('plaza','doom',run=STOPT); y=ky(t); kwalk(t,y); mask(t); ringof(t,scared,0,-6,13.5,.0,pi,(2,)); x,ym=-4.2,-7.4; q=ss(-y,5,8.4); put(MAYOR,x,ym,0,dir=(1,-.35-.5*q),sc=1.02); idle(MAYOR,t,.4); shiver(MAYOR,t,1.4); P(MAYOR,'torso',.36*ss(u,0,.35)*(1-.5*ss(u,.7,1))); P(MAYOR,'head',-.20,0,0); arms(MAYOR,(.9,.1),(.5,.3),1.1,.3); face(MAYOR,t,wide=1,sad=1,smile=.4,open=.3); gold_aura(t,MAYOR,(1-ss(u,.35,.62))*(.7+.3*sin(t*37))); CROWD.clear(); strike(t,.4,17)
    dol(u,(1.6,-19.6,3.0),(.4,-21.0,2.8),(-2.0,-7.0,4.7),(-1.6,-8.2,4.7),28); lit((-2.4,-7.4,4.8),1.1,d=10,**RD)
def S_ignored2(t,u):   # Jake throws his fire up. it goes out like a match
    at('plaza','doom',run=STOPT); y=ky(t); kwalk(t,y); mask(t); ringof(t,scared,0,-9,13.5,.0,pi,(2,)); x,yj=4.3,-10.6; q=ss(u,.42,.55); put(JAKE,x,yj,0,dir=(-1,-.35-.3*u),sc=1.0); idle(JAKE,t,.5); arms(JAKE,(1.6-1.0*q,.1),(1.6-1.0*q,.1),1.4-.6*q,1.4-.6*q); P(JAKE,'torso',-.05-.14*q); P(JAKE,'head',0,0,.1-.5*ss(u,.55,1)); face(JAKE,t,angry=1-q,wide=1.1*q,sad=q,open=.6*q); shiver(JAKE,t,1.5*q); q<.98 and red_flames(t,JAKE,1-q,6.5*(1-q)+.5); smoke(t,x,yj,1.5,1.2,5,.6*ss(u,.45,.6)*(1-ss(u,.75,1))); vaura(t,0,y); CROWD.clear(); strike(t,.4,19)
    dol(u,(-1.6,-23.2,3.0),(-.4,-24.4,2.8),(2.0,-10.2,4.7),(1.6,-11.6,4.7),28); lit((2.4,-10.6,4.8),1.1,d=10,s=-1,**RD)
def S_walked(t,u):   # straight at the lens
    at('plaza','doom',run=STOPT); y=ky(t); kwalk(t,y); mask(t,eye=1.3); ringof(t,scared,0,-9,14,-.1,pi+.1); others(t,scared,-8); portal(t,1,.35); strike(t,.8,23); puff(t,[(t-.15,0,y,1.0)],.4); CROWD.clear(); dol(u,(1.4,y-9.4,1.0),(1.0,y-9.6,1.1),(0,y,4.6),None,25,None,(0,y,5),3); lit((0,y,5),1.0,**RD)
HR=(0,-22)
def S_over(t,u):   # and stops an arm's length away
    at('plaza','doom',run=STOPT); y=lerp(-15.4,-17.4,ss(u,0,.75)); kwalk(t,y); u>.75 and king3(t,0,y); mask(t); hero(t,*HR,(0,1)); shiver(HERO,t,1.2); P(HERO,'torso',-.14); P(HERO,'head',-.22); arms(HERO,(.5,.25),(.5,.25),.7,.7); face(HERO,wide=1); ringof(t,scared,0,-9,14,.1,pi-.1); portal(t,1,.35); CROWD.clear(); blocks(t,drift=(0,y,0,3.6,1)); dol(u,(-3.4,-28.6,3.6),(-2.6,-28.8,3.4),(.4,-18,5.0),None,28,None,(0,y,5.4),3.4); lit((0,-18,5),.95,**RD)
def S_finally(t,u):   # two violet slits
    at('plaza','doom',run=STOPT); king3(t,0,-17.4); o=talk(t,'finally'); P(KING,'head',.16-.05*o,.05*u); mask(t,eye=1+1.4*o); portal(t,1,.2); vaura(t,0,-17.4); dol(u,(1.7,-23.6,5.0),(1.2,-23.4,5.1),(0,-17.4,5.7),None,42,None,(0,-18.6,5.7),1.8,.03); lit((0,-17.4,5.6),.8,**RD)
def S_found(t,u):   # he bends down to the boy's height
    at('plaza','doom',run=STOPT); y=-17.9; o=talk(t,'found'); k=ss(u,0,.5); king3(t,0,y); P(KING,'torso',.34*k); P(KING,'head',.05-.05*o); arms(KING,(.35,.35),(1.15*k,.02),.4,.35+.2*(1-k)); mask(t,eye=1+1.2*o); hero(t,*HR,(0,1)); shiver(HERO,t,1.5); P(HERO,'torso',-.22*k); P(HERO,'head',-.12,0,.0); arms(HERO,(.9,.2),(.9,.2),1.2,1.2); face(HERO,wide=1.2,sad=1,open=.35); vaura(t,0,y); blocks(t,drift=(0,y,0,3.6,1)); ringof(t,scared,8,-14,11,pi*.55,pi*1.25,range(8,20)); CROWD.clear(); dol(u,(12.4,-23.4,3.6),(11.6,-24.6,3.8),(0,-20,4.7),None,33); lit((0,-20,4.8),1.0,**RD)
def S_ran(t,u):   # he turns and runs for his life
    at('plaza','doom',run=STOPT); a=TS[TI['ran']]; q=t-a; k=ss(q,.0,.16); y=-22-9.5*max(0,q-.10); put(HERO,.5*sin(q*2),y,0,dir=(.05,-1),sc=1); run(HERO,q*14.5); P(HERO,'head',-.05,0,.9*max(0,sin(q*3.2-.6))); face(HERO,wide=1.1,sad=1,open=.8); king3(t,0,-17.9); K_r=ss(q,.5,1.0); P(KING,'torso',.1); arms(KING,(.2,.3),(1.5*K_r,.05),.4,.1); mask(t,eye=1.6); vaura(t,0,-17.9); puff(t,[(a+.12+.216*i,0,-22-2.05*i,1.1) for i in range(8)],.5)
    n=26; s_=np.arange(150); f=np.clip((t-a-.55)*9.5*1.35-s_*.02,0,40); hx=y+3.2; yy=np.maximum(-18.5-f+ (s_%7)*.25,hx); w=CUBES.u; CUBES.set(np.stack([(w[:,0]-.5)*2.6+.9*np.sin(yy*.8+t*6),yy+(w[:,1]-.5)*2,.4+1.7*w[:,2]*np.clip((yy+18.5)*-1,0,1)+.6*np.sin(yy*1.3+t*12)],1),(.18+.34*w[:,3])*(f>0),rots(t*4*w[:,4],t*5*w[:,5],yy)); strike(t,.6,29)
    dol(u,(-2.2,y-9.6,1.7),(-1.4,y-9.0,1.5),(0,y,3.9),None,26); lit((0,y,4),1.0,**RD)
GP=(0,-38)
def S_caught(t,u):   # the street itself grabs him
    at('plaza','doom',run=STOPT); a=TS[TI['caught']]; k=ss(t,GRAB-.10,GRAB+.06); up=ss(t,GRAB+.25,GRAB+.95); y=-31.5-lerp(0,6.3,ss(t,a,GRAB)); z=3.6*up; put(HERO,0,y,z,dir=(0,-1),sc=1)
    if t<GRAB: run(HERO,t*14.5); face(HERO,wide=1,sad=1,open=.6)
    else: q=t-GRAB; idle(HERO,t,.2); legs(HERO,.55*sin(q*13),-.55*sin(q*13),.6,.6); arms(HERO,(1.8+.3*sin(q*15),.5),(1.8+.3*sin(q*15+2),.5),.7,.7); P(HERO,'torso',-.15*math.exp(-q*4)); P(HERO,'head',-.2+.1*sin(q*9),0,.3*sin(q*7)); face(HERO,wide=1.2,sad=1,open=1)
    e=ss(t,a-.05,GRAB-.04); fist(t,(-1.75-3.4*(1-k),y+1.15,z+2.1),RM('Y',pi/2),.12+.80*k,.70,.30+.72*e,lambda t,w:np.stack([-3-5*w[:,0],y+3*(w[:,1]-.5)+1,.3+.4*w[:,2]],1)); puff(t,[(GRAB,0,y,5)],1); rubble(t,GRAB-.25,-4,y+1,1,5,7,1); wave(t,GRAB,0,y,.7,VIO,16); smoke(t,-6,y+1,0,4,2,1); dol(u,(4.2,y-13.5,1.6),(2.6,-51.6,2.4),(-.2,y,3.6),(-.4,-37.8,6.4),26); lit((0,y,4+z),1.1,d=10,**RD)
def held(t,y,z,k=.92): put(HERO,0,y,z,dir=(0,-1),sc=1); idle(HERO,t,.3); q=t*11; legs(HERO,.3*sin(q),-.3*sin(q),.5,.5); fist(t,(-1.75,y+1.15,z+2.1),RM('Y',pi/2),k+.02*sin(t*9),.70)
def S_why(t,u):
    at('plaza','doom',run=STOPT); held(t,-24,3.6); o=talk(t,'why'); arms(HERO,(1.25,.05),(1.25,.05),1.2,1.2); P(HERO,'torso',.08*o); P(HERO,'head',-.06-.14*o,.05*sin(t*9),.12*sin(t*5)); face(HERO,wide=.9,sad=1.3,open=1.0*o+.15); others(t,scared,-9); ringof(t,scared,0,-9,13,.1,pi-.1); portal(t,1,.3); CROWD.clear(); dol(u,(1.9,-31.4,7.2),(1.2,-31.6,7.5),(-.1,-24,7.7),None,36,None,(0,-24.6,8),2.4); lit((0,-24,8),.95,**RD)
def S_weak(t,u):   # held up like a toy in front of him
    at('plaza','doom',run=STOPT); held(t,-24,3.6); HERO.rotation_euler.z=0; o=talk(t,'why'); arms(HERO,(1.6,.2),(1.6,.2),.6+.5*o,.6+.5*o); P(HERO,'head',.18,0,.2*sin(t*5)); face(HERO,wide=.9,sad=1.3,open=1.0*o+.15); king3(t,3.4,-31.0,(-.4,1)); P(KING,'head',-.34); arms(KING,(.15,.25),(1.5,.10),.3,.15); mask(t); vaura(t,3.4,-31.0); ringof(t,scared,0,-9,13,.1,pi-.1); portal(t,1,.3); CROWD.clear(); dol(u,(1.6,-42.0,1.7),(.4,-42.6,1.9),(.9,-26,6.4),None,27); lit((0,-26,6.5),1.4,d=11,**RD)
# ================================================================ 5 the clash
def S_punch(t,u):   # he is dropped; the King winds up and comes
    at('plaza','doom',run=STOPT); a=TS[TI['punch']]; q=t-a; n=HIT-.10-a; k=min(1,q/n); w=ss(k,0,.45); g=ss(k,.52,1.0); x=lerp(9.2,3.3,g); hero(t,*HP,(1,-.15)); z=max(0,1.6-9*(q-.0)**2*1.2); HERO.location.z=z; b=ss(k,.25,.6); legs(HERO,.45*b,-.4*b,.35*b,.1); arms(HERO,(1.5*b,-.2),(1.5*b,-.2),1.5*b+.2,1.5*b+.2); P(HERO,'torso',.14*b); lift(HERO,-.18*b); face(HERO,t,wide=.8,angry=b,open=.4)
    put(KING,x,-13,0,dir=(-1,-.05),sc=1.22); run(KING,g*7+1); P(KING,'torso',.10+.32*g,0,-.55*w*(1-g)+.25*g); arms(KING,(.4,.5),(-.95*w+1.0*g,.18),.6,1.7*w*(1-g)+.5*g); P(KING,'head',-.1); mask(t,eye=1.8); vaura(t,x,-13); h=np.array(hand(KING,'R')); yw=lerp(-2.3,-pi/2,g); claw(t,h+np.array([.5*(1-g),0,.1]),RM('Y',yw)@RM('Z',.4),.25+.72*ss(k,.2,.5),.56,ss(k,.02,.42)); blocks(t,drift=(x,-13,0,3.2,1)); smoke(t,x,-13,0,2.6,3,1.2); puff(t,[(a+.55*n,9,-13,3),(a+.18,HP[0],-13,1.6)],1); ringof(t,scared,0,-13,15,.2,pi-.2); CROWD.clear(); strike(t,1,31)
    dol(ss(k,.45,1),(6.0,-27,2.6),(-1.0,-25.6,2.2),(7.6,-13,4.8),(0,-13,4.3),27,29,None,2.4,-.06*g); lit((lerp(3,0,g),-13,4.6),1.1,d=10,**RD)
def bigfist(t,p,k,burst=0):   # the monster's fist on a man's arm. burst: it flies to splinters against the block
    p=np.array(p); g=1-ss(burst,.25,.75); g>.02 and claw(t,p+np.array([.35,0,0]),RM('Y',-pi/2)@RM('Z',.4),.97,.56*max(.05,g),1); w=CUBES.u; q=max(0,burst); a=w[:,0]*2*pi; e=np.arccos(2*w[:,1]-1); r_=.9+(1+3.4*w[:,2])*(1-np.exp(-q*3))*3; CUBES.set(np.stack([p[0]+np.cos(a)*np.sin(e)*r_*.8+.5,p[1]+np.sin(a)*np.sin(e)*r_,np.maximum(.1,p[2]+np.cos(e)*r_-3*q*q)],1),(.05+.17*w[:,3]**2)*(q>0)*np.clip(1.5-q*.8,0,1),rots(t*5*w[:,4],t*4*w[:,5],a))
def S_block(t,u):   # forearms crossed. the ground under him gives, he does not
    a=TS[TI['block']]; q=t-a; h_=t-HIT; at('plaza','doom',run=STOPT); m=max(0,h_); s_=2.5*(1-math.exp(-m*2.6)); x=HP[0]-s_; i=ss(t,HIT-.10,HIT)
    put(HERO,x,-13,0,dir=(1,-.10),sc=1); idle(HERO,t,.1); legs(HERO,.62,-.66,.5,.12); lift(HERO,-.36-.10*math.exp(-m*6)*(h_>0)); P(HERO,'torso',.22-.30*math.exp(-m*5)*(h_>0)); P(HERO,'head',.12); arms(HERO,(1.62,-.32),(1.62,-.32),1.45,1.45); face(HERO,angry=1.2,open=.7,blink=.25,sad=.2); shiver(HERO,t,2.2*math.exp(-m*1.2)); awaken(.8*math.exp(-m*1.5)*(h_>0))
    kx=lerp(3.3,1.15,i)-s_*.55; put(KING,kx,-13,0,dir=(-1,-.05),sc=1.22); legs(KING,.7,-.6,.4,.15); lift(KING,-.25); P(KING,'torso',.42,0,.55*i); arms(KING,(-.4,.35),(1.0+.62*i,-.12),.8,.5-.45*i); P(KING,'head',-.18); face(KING); mask(t,eye=2,gap=.02*ss(h_,.25,.6)); vaura(t,kx,-13); c=(x+1.5,-13.0,3.7); bigfist(t,hand(KING,'R'),1,max(0,h_-.04)*1.6); wave(t,HIT,x+1.2,-13,1,(.85,.75,1),26); cracks(ss(h_,0,.1),math.exp(-m*1.2)); CRD.o.location=CRK.o.location=(x,-13,.07); rubble(t,HIT,x+1,-13,1,7,8,1.2); puff(t,[(HIT,x,-13,7)],.9); sparks(t,[(HIT,x+1.5,-13.6,3.9,30,.35),(HIT+.04,x+1.5,-13.6,3.9,18,.5)],(.85,.70,1),14,.085); wall(t,HIT,x+1.2,-13,4.5,26,VIO,.8); bubble(*c,.4+5.2*(1-math.exp(-m*7)),math.exp(-m*4)*(h_>0),(.75,.7,1),math.exp(-m*9)*(h_>0)); alight(0,(c[0],-16,4),9000*math.exp(-m*5)*(h_>0),SIL); ringof(t,shield,0,-13,15,.2,pi-.2); CROWD.clear()
    e=1-math.exp(-m*3); dol(e,(-1.8,-24.6,2.1),(-3.4,-25.4,1.6),(-.4,-13,4.1),(-2.0,-13,4.0),29,None,None,2.4,-.05); lit((x+1,-13,4.4),1.1,d=10,**RD)
def S_back(t,u):   # his own strength comes back at him and finds the mask
    at('plaza','doom',run=STOPT); a=TS[TI['back']]; q=t-a; j=math.exp(-abs(q-.22)*12); king3(t,2.8+.9*ss(q,.2,.7),-13,(-1,-.35)); P(KING,'torso',-.28*ss(q,.18,.3)); P(KING,'head',-.30*ss(q,.18,.26)+.1*j,0,-.25*ss(q,.18,.3)); arms(KING,(.7,.5),(.9,.5),.8,.8); mask(t,eye=1.5-1.2*ss(q,.2,.3),gap=.03*ss(q,.2,.3)); x=lerp(-4,1.9,ss(q,0,.2)); RING.set([[(x-.5*i,-13+cos(b)*(1.2+q*5+.4*i),5+sin(b)*(1.2+q*5+.4*i)) for b in np.linspace(0,2*pi,49)] for i in range(3)],np.full((3,49),.045*max(0,1-q*1.4))); tint(M_['ring'],SIL,3); vaura(t,3,-13); others(t,shield,-5); ringof(t,scared,0,-13,15,.2,pi-.2); CROWD.clear(); alight(0,(0,-15,6),3000*j,SIL)
    dol(u,(-3.4,-20.6,5.0),(-2.6,-21.4,5.2),(3.0,-13,5.6),(3.4,-13,5.6),35,None,(3,-13,5.6),2.8); lit((3,-13,5.6),.9,**RD)
def S_cracked(t,u):   # a line of light across the bone
    at('plaza','doom',run=STOPT); king3(t,3.6,-13,(-.35,-1)); g=.01+.075*ss(t,CRACK-.02,CRACK+.05)+.05*ss(t,CRACK+.55,CRACK+.6); l=.25*ss(t,TS[TI['cracked']],CRACK)+.75*ss(t,CRACK,CRACK+.12); j=math.exp(-max(0,t-CRACK)*9)*(t>=CRACK); P(KING,'head',.05+.10*j,.08*j+.03*sin(t*21)*l,-.05); arms(KING,(.35,.3),(.35,.3),.5,.5); mask(t,gap=g,light=2.2*l*(.85+.15*sin(t*19)),eye=.7+.4*sin(t*23)); sparks(t,[(CRACK,3.4,-14.6,6.0,9,.3)],SIL,8,.03); motes(WM,t,3.6,-14.6,4.2,1.6,3,.08,.6,l); vaura(t,3.6,-13); alight(0,(3.6,-16.5,5.6),240*l,SIL); dol(u,(.4,-19.6,5.9),(1.5,-19.9,6.0),(3.55,-13.2,5.95),None,46,None,(3.4,-14.3,5.9),2.0,.04); lit((3.6,-13,5.6),.7,**RD)
def S_light(t,u):   # it pours out between his fingers
    at('plaza','doom','white3',.25*u,run=STOPT); king3(t,3.6,-13,(-.2,-1)); k=ss(u,0,.5); s_=sin(t*9); P(KING,'torso',.18+.05*s_,.06*s_); P(KING,'head',.22,.10*sin(t*13)); arms(KING,(1.9,-.28),(1.9,-.28),1.55,1.55); legs(KING,.25,-.3,.35,.2); lift(KING,-.12); mask(t,gap=.10+.02*sin(t*31),light=1.1,eye=0); p=(3.6,-14.2,5.8); rays(t,*p,17,1.0*k+.2,1.0); tint(M_['ray'],SIL); motes(WM,t,3.6,-13,0,5,10,.16,.6,k); hero(t,-3.6,-14.5,(1,.1)); shiver(HERO,t); arms(HERO,(1.9,-.1),(.4,.3),1.5,.4); P(HERO,'torso',-.1); face(HERO,t,wide=.6,open=.4); ringof(t,shield,0,-13,14,.2,pi-.2); others(t,shield,-6); CROWD.clear(); vaura(t,3.6,-13,0,1-k); blocks(t,rise=(3,-13,9,9,ss(u,0,1))); alight(0,(3.2,-17,6.5),4200*k*(.85+.15*sin(t*27)),SIL); dol(u,(-2.0,-27.0,2.2),(-.4,-27.6,2.4),(1.2,-13,5.4),None,27); lit((2,-13,5),.8,**RD)
def S_fell(t,u):   # slow motion: fourteen plates let go of a face
    at('plaza','doom','white3',.35,run=STOPT); k=ss(t,SHATTER,SHATTER+1.4); king3(t,3.6,-13,(-.55,-1)); P(KING,'torso',.10); P(KING,'head',.42*(1-k*.75),0,0); arms(KING,(.3+.9*(1-k),.35),(.3+.9*(1-k),.35),.6+.6*(1-k),.6+.6*(1-k)); face(KING,blink=1-ss(u,.80,.95),sad=.6); g=ss(t,SHATTER-.25,SHATTER); mask(t,gap=.10+.10*g,light=1.1+.6*g if t<SHATTER else 0,eye=0,fall=SHATTER,slow=.40); f=math.exp(-max(0,t-SHATTER)*1.6)*(t>=SHATTER); bubble(3.6,-13,5.7,1+7*(1-f),.8*f,SIL,.9*f**2); sparks(SHATTER+(t-SHATTER)*.45,[(SHATTER,3.4,-14.2,5.8,18,.25)],SIL,7,.05); motes(WM,t*.4,3.6,-13,2,4,8,.14,.5,.6+.4*f); alight(0,(2.4,-17,6.5),1500+5200*f,SIL); ringof(t*.4,shield,0,-13,14,.2,pi-.2); CROWD.clear()
    dol(u,(-1.2,-20.6,4.6),(.6,-21.4,5.0),(3.5,-13.2,5.6),(3.5,-13.2,5.5),36,None,(3.5,-13.6,5.6),2.6,.03); lit((3.6,-13,5.6),.8,**CL)
# ================================================================ 6 the same face
def S_face(t,u):
    at('plaza','doom','white3',.30,run=STOPT); king3(t,3.6,-13,(-.18,-1)); k=ss(u,.0,.35); P(KING,'torso',.03); P(KING,'head',.20*(1-k),0,0); arms(KING,(.2,.15),(.2,.15),.3,.3); face(KING,t,sad=.7,blink=.0 if k>.3 else .6,frown=.3); motes(WM,t,3.6,-13,2,4,7,.10,.3,.7); dol(u,(4.9,-20.2,5.5),(4.3,-20.4,5.6),(3.6,-13,5.65),None,45,None,(3.6,-13.8,5.7),2.2); lit((3.6,-13,5.6),.85,**CL)
def S_mine(t,u):   # the boy, framed just the same
    at('plaza','doom','white3',.30,run=STOPT); ringof(t,scared,0,-13,14,pi*.55,pi*1.4,range(10,20)); hero(t,-3.6,-13,(.18,-1)); k=ss(u,.05,.35); P(HERO,'head',-.02-.06*k); P(HERO,'torso',-.05*k); arms(HERO,(.5,.1),(.5,.1),.8,.8); face(HERO,wide=1.2*k,sad=.8,open=.45*k); motes(WM,t,-3.6,-13,2,4,7,.08,.3,.6); CROWD.clear(); dol(u,(-4.9,-20.0,4.5),(-4.3,-20.2,4.6),(-3.6,-13,4.62),None,45,None,(-3.6,-13.7,4.7),2.2); lit((-3.6,-13,4.6),.85,**CL)
def S_older(t,u):   # past his shoulder to his profile
    at('plaza','doom','white3',.25,run=STOPT); king3(t,3.6,-13,(-1,-.25)); face(KING,t,sad=.8,frown=.4); P(KING,'head',.10,0,.1*u); motes(WM,t,3.6,-13,2,4,7,.10,.3,.6); hero(t,-3.6,-13,(1,-.1)); face(HERO,wide=1,sad=.6); dol(u,(1.2,-20.4,6.4),(.2,-19.8,6.1),(3.5,-13,5.6),None,42,None,(3.4,-13.4,5.7),2.2); lit((3.6,-13,5.6),.85,**CL)
def S_scar(t,u):   # eye, scar
    at('plaza','doom','white3',.25,run=STOPT); king3(t,3.6,-13,(-.05,-1)); lift(KING,0); P(KING,'torso',0); P(KING,'head',.0); face(KING,t,sad=.8,blink=.0,lookR=.35*ss(u,.4,.6)); dol(u,(4.9,-17.5,5.35),(4.5,-17.7,5.75),(4.0,-13.7,5.56),(3.98,-13.7,5.70),46,None,(3.98,-13.75,5.6),1.9,.05); lit((3.9,-13.7,5.6),.55,d=7,**CL)
def S_cross1(t,u):
    at('plaza','doom','white3',.25,run=STOPT); king3(t,3.6,-13,(-.1,-1)); lift(KING,0); a=TS[TI['cross1']]; face(KING,sad=1); g=.5+.5*sin(t*4); dol(u,(2.4,-18.0,4.3),(3.2,-18.2,4.05),(3.55,-14,4.0),None,44,None,(3.5,-14.2,3.95),1.8); lit((3.6,-14,4),.62,d=7,**CL); alight(0,(2.6,-16,5),90,SIL)
def S_cross2(t,u):
    at('plaza','doom','white3',.25,run=STOPT); hero(t,-3.6,-13,(.1,-1)); lift(HERO,0); k=ss(u,.35,.8); arms(HERO,(.2,.02),(1.05*k,-.52*k),.4,1.75*k+.3*(1-k)); P(HERO,'head',.32*k); face(HERO,t,wide=.7,sad=.8); dol(u,(-2.5,-18.2,3.9),(-3.1,-18.6,4.1),(-3.6,-13.8,3.8),(-3.6,-13.8,4.05),42,40,(-3.6,-13.9,3.9),2.0); lit((-3.6,-13.6,3.8),.62,d=7,**CL); alight(0,(-4.6,-16,5),90,SIL)
def S_imyou(t,u):   # face to face
    duo(t); o=talk(t,'imyou'); P(KING,'head',.10-.06*o); face(KING,t,sad=.9,open=.9*o); arms(KING,(.2,.15),(.9*ss(u,.0,.4),.1),.3,1.4*ss(u,0,.4)); face(HERO,t,wide=1.1,sad=.8,open=.2); portal(t,1,.25); dol(u,(-1.6,-30.5,3.4),(1.2,-30.5,3.6),(0,-13,5.0),None,28); lit((0,-13,5),1.25,d=11,**RD)
def talk_k(t,u,line,f=(-6.0,-18.6,5.0),g=(-5.0,-19.2,5.2),lens=37,tear=0,**k):   # over the boy's shoulder to the King
    duo(t); o=talk(t,line); P(KING,'torso',.05+.05*o,.03*sin(t*2)); P(KING,'head',.10-.10*o,.05*sin(t*1.7),.06*sin(t*2.3)); face(KING,t,sad=k.pop('sad',.9),open=1.0*o,tear=min(1,tear),tear2=max(0,tear-1),**k); dol(u,f,g,(2.3,-13.1,5.35),None,lens,None,(2.4,-13.4,5.6),2.4); lit((2.7,-13,5.5),.95,**RD)
def S_twenty(t,u): talk_k(t,u,'twenty'); a=ss(t,TS[TI['twenty']],TS[TI['twenty']]+.5); arms(KING,(.2,.15),(1.0*a,.45*a),.3,1.1*a+.2)
# ================================================================ 7 what will happen
def fut(t,x,y,z=0,k=1,**f): put(HERO,x,y,z,dir=(0,-1),sc=1.0); idle(HERO,t,.6); face(HERO,t,scar=1,**f); awaken(k,.8*k); white_aura(t,x,y,z,k)
def S_future(t,u):   # he lands on nothing: the town cheers, light everywhere
    at('plaza','white3'); a=TS[TI['future']]; z=3.4*ss(u,0,.7)+.25*sin(t*2); ringof(t,cheer,0,-3,10.5,-.2,pi+.2); fut(t,0,-7,z,ss(u,0,.35),smile=1,open=.3); fly(HERO,0,-7,z,t); P(HERO,'torso',-.10); P(HERO,'head',-.18); arms(HERO,(.5,1.0*ss(u,.1,.6)),(.5,1.0*ss(u,.1,.6)),.3,.3); rays(t,0,-5.5,z+4,15,1.0,1.2); tint(M_['ray'],SIL); wave(t,a+.35,0,-7,.9,SIL,24); beam(0,-5,1.2,.5,SIL); CROWD.clear(); dol(u,(4.4,-23.5,1.3),(-2.0,-23,1.6),(0,-7,z+3.6),None,25); lit((0,-7,z+4),1.0,d=10,**CL)
METEOR=[(-16,8,.0),(9,20,.16),(18,-4,.3),(-6,26,.45),(-20,-10,.55),(4,4,.7)]
def S_save(t,u):   # black stars fall; he holds a roof of light over them all
    at('plaza','doom','white3',.35,run=t); a=TS[TI['save']]; folk(t,(16,17,18,19)); [scared(r,t) for i,r in enumerate(NP) if i<16]; fut(t,0,-6,9.5,1,angry=.9,open=.5); fly(HERO,0,-6,9.5+.1*sin(t*30),t); arms(HERO,(2.75,.35),(2.75,.35),.1,.1); P(HERO,'head',-.3); shiver(HERO,t,1.5); k=ss(u,.0,.30); bubble(0,4,0,34*k,.75+.2*sin(t*40),SIL); u_=CUBES.u; n=np.arange(150)%6; M_e=np.array(METEOR)[n]; q=np.clip((t-a)*1.35-M_e[:,2]*1.1,0,1.2); d=np.stack([M_e[:,0],M_e[:,1]+4*0,np.sqrt(np.maximum(1,34**2-M_e[:,0]**2-(M_e[:,1]-4)**2))],1); src=d*1.0+np.array([26,20,62.]); f=np.minimum(q/.55,1)[:,None]; p=src*(1-f)+d*f+(u_[:,:3]-.5)*4.0+np.where(q[:,None]>.55,(u_[:,3:6]-.5)*46*(q[:,None]-.55),0); CUBES.set(p,(.8+1.1*u_[:,6])*(q>0)*np.clip(1.6-q*1.2,0,1),rots(t*3*u_[:,1],t*2*u_[:,2],u_[:,3]*6)); wave(t,a+.62,0,-6,.8,SIL,30); strike(t,1,37); alight(0,(0,-10,14),16000,SIL); dol(u,(-9,-37,4),(-4,-38,3.4),(0,0,14),(0,0,16),24); 
def S_destroy(t,u):   # the light keeps growing. it does not know how to stop
    k=ss(t,BOOM-.05,BOOM+.5); at('plaza','white3','end',k,run=t,ruin=ss(t,BOOM,BOOM+1.2)); q=max(0,t-BOOM); c=1-ss(t,TS[TI['destroy']],BOOM); z=9.5; ringof(t,flee,0,-4,9,0,2*pi*.95,(),True,max(0,t-TS[TI['destroy']])*7); fut(t,0,-6,z,1,wide=1.2,sad=1,open=1); fly(HERO,0,-6,z,t); shiver(HERO,t,3); arms(HERO,(.3,1.4),(.3,1.4),.2,.2); P(HERO,'torso',-.3); P(HERO,'head',-.3); R_=(3+3*sin(t*46)*.06+4*(1-c)) if q<=0 else 7+75*(1-math.exp(-q*1.5)); bubble(0,-4,z+2,R_,1 if q<=0 else math.exp(-q*.9),SIL if q<=0 else (1,.62,.35),.8 if q<=0 else math.exp(-q*2.5)); wave(t,BOOM,0,-4,1.2,(1,.7,.4),62); wall(t,BOOM,0,-4,18,44,(1,.32,.06),1.2); sparks(t,[(BOOM,0,-4,6,70,.5)],(1,.6,.2),14,.16); rubble(t,BOOM,0,-4,4,34,24,3.6); puff(t,[(BOOM+.05,0,-4,26),(BOOM+.3,-24,8,16),(BOOM+.36,24,10,16)],1.2); ash(t,0,-10,26,26,2.2*k); beam(0,-4,3.0,1.2*(q<=0)*(1-c)+math.exp(-q*1.5)*(q>0),SIL); CROWD.clear(); alight(0,(0,-10,14),20000+90000*math.exp(-q*3)*(q>0),(1,.85,.7)); dol(u,(7,-42,6),(4,-46,7.5),(0,4,14),None,24)
def ruins(t,u): at('plaza','end',run=STOPT,ruin=1); ash(t,0,-8,18,16,1.7); smoke(t,0,6,0,16,7,1.5); fog(t,0,12,22,.8); f=ROCK.u; ROCK.set(np.stack([(f[:,0]-.5)*44,-20+34*f[:,1],.2+.3*f[:,2]],1),(.30+.9*f[:,3]**2)[:,None]*np.array([.62,1.1,.8]),rots(f[:,4]*6,f[:,5]*6,f[:,6]*6))
def S_dies(t,u):   # nobody left on the square but him
    ruins(t,u); [ (put(r,x,y,.05,yaw=w,sc=1),idle(r,0,0),setattr(r.rotation_euler,'x',-1.52),setattr(r.location,'z',.55),arms(r,(0,.7),(0,.5),.2,.3),face(r,blink=1)) for r,x,y,w in((NP[3],-5.6,-3,.6),(NP[8],5.2,-1.2,-.8),(NP[4],7.0,-9.6,2.2))]; put(HERO,0,-5,0,dir=(0,1),sc=1); idle(HERO,t,.3); kneel(HERO,t); face(HERO,scar=1); motes(WM,t,0,-5,0,2,5,.07,.3,.6); dol(u,(-6.0,-20,6.4),(-3.6,-21,5.4),(0,-3,4.2),(0,-3,4.8),25); lit((0,-5,2.5),.9,rc=(1,.40,.12))
def kneel(r,t,h=1): P(r,'torso',.34*h); P(r,'head',.40*h); arms(r,(.75*h,.10),(.75*h,.10),.25,.25); legs(r,1.35*h,-.05*h,2.0*h,1.45*h); lift(r,-1.55*h)
def S_because(t,u):   # he grew old here
    ruins(t,u); put(KING,0,-9,0,dir=(.05,-1),sc=1.22); idle(KING,t,.4); kneel(KING,t); P(KING,'torso',.18); P(KING,'head',.02+.05*sin(t*8),0,.03); face(KING,t,sad=1.3,frown=1,blink=.15,tear=ss(u,.1,.5),tear2=.6*ss(u,.55,1)); dol(u,(2.4,-17.4,2.5),(1.4,-17.6,2.8),(0,-9,4.0),None,36,None,(0,-10,3.9),2.4); lit((0,-9,3.8),.8,rc=(1,.40,.12))
# ================================================================ 8 the choice
def S_kill(t,u):   # night runs down his arm and becomes a blade
    duo(t); o=talk(t,'kill'); k=ss(u,.08,.6); P(KING,'torso',.02,0,-.15*k); P(KING,'head',.08-.06*o); arms(KING,(.2,.25),(.35+1.15*k,.32),.4,.25); face(KING,t,sad=.8,angry=.5*k,open=.95*o); h=hand(KING,'R'); d=V((-1,-.18,.10)); blocks(t,blade=(h,d,3.6,1.05*k,None)); alight(0,V(h)+V((-1,-2,0)),500*k,VIO); P(HERO,'torso',-.12*k); arms(HERO,(.7,.2),(.7,.2),1,1); face(HERO,wide=1.1,sad=1,open=.2); strike(t,.6,41); portal(t,1,.25); dol(u,(1.0,-28.5,2.6),(3.4,-28.0,2.8),(.4,-13,5.0),None,29); lit((.6,-13,5),1.2,d=11,**RD)
def S_before(t,u):   # the point stops a hand's breadth from his chest
    duo(t,d=.6); o=talk(t,'kill'); shiver(HERO,t,1.4); P(HERO,'torso',-.16); P(HERO,'head',-.10); arms(HERO,(.5,.35),(.5,.35),.6,.6); face(HERO,wide=1.2,sad=1.1,open=.3); face(KING,t,sad=1,angry=.4,open=.95*o); arms(KING,(.2,.25),(1.5,-.02),.4,.08); P(KING,'torso',.10,0,.30); j=.05*sin(t*37); h=hand(KING,'R'); blocks(t,blade=(h,V((-1,.02,.05+j)),2.5,1.05,None)); alight(0,V((-1.4,-15,5)),260,VIO); dol(u,(1.4,-20.0,5.3),(.4,-20.8,5.0),(-2.2,-13,4.4),None,35,None,(-2.6,-13.4,4.6),2.6); lit((-2.6,-13,4.5),.95,**RD)
def S_shook(t,u):
    duo(t); shiver(HERO,t,2.2); P(HERO,'torso',.04); P(HERO,'head',.05-.10*ss(u,.4,1)); arms(HERO,(.30,.02),(.30,.02),.7,.7); face(HERO,t,sad=1.3,wide=.4,open=.15,frown=1); dol(u,(1.8,-19.8,3.9),(1.0,-20.2,4.1),(-2.7,-13,4.55),None,42,None,(-2.6,-13.5,4.6),2.0); lit((-2.8,-13,4.5),.85,**RD)
def S_crying(t,u):
    duo(t); o=talk(t,'crying'); P(HERO,'torso',.08*o); P(HERO,'head',-.10-.05*o,.04*sin(t*5)); arms(HERO,(.25,.05),(.8*ss(u,0,.5),.15),.5,1.0); face(HERO,t,sad=1.1,open=1.0*o); arms(KING,(.2,.25),(1.5,.02),.4,.08); blocks(t,blade=(hand(KING,'R'),V((-1,0,.02)),2.3,1.05,None)); dol(u,(6.2,-18.8,5.8),(5.2,-19.6,5.6),(-2.2,-13,4.6),None,37,None,(-2.4,-13.5,4.6),2.6); lit((-2.8,-13,4.5),.95,s=-1,**RD)
def S_tear(t,u):   # he had not noticed
    at('plaza','doom','white3',.15,run=STOPT); king3(t,3.6,-13,(-.10,-1)); lift(KING,0); P(KING,'torso',0); P(KING,'head',.04+.012*sin(t*31)); face(KING,sad=1.4,frown=1,wide=.3*ss(u,.1,.3),tear=ss(u,0,.35),tear2=.8*ss(u,.40,1)); dol(u,(2.3,-18.3,5.35),(2.8,-18.4,5.5),(3.6,-13.6,5.50),None,47,None,(3.6,-13.7,5.5),2.0,-.03); lit((3.6,-13.6,5.5),.62,d=7,**CL)
def S_stopped(t,u):   # the blade forgets what it was
    a=ST('stopped')+.55; duo(t); q=ss(t,a,a+.7); arms(KING,(.2,.2),(1.5-1.2*q,.10),.4-.2*q,.1+.2*q); P(KING,'torso',.05+.12*q); P(KING,'head',.06+.20*q); face(KING,t,sad=1.3,frown=.7,tear=1,wide=.4*(1-q)); h=V((lerp(.65,.65,q),-12.9,4.95)); h=V(hand(KING,'R')) if t<a else V((.72,-13.2,4.85)); blocks(t,blade=(h,V((-1,0,.02)),2.3,1.05,a)); face(HERO,t,sad=.9,wide=.3); arms(HERO,(.3,.05),(.3,.05),.5,.5); portal(t,1,.2); dol(u,(-2.2,-29.0,2.2),(.4,-29.4,2.4),(0,-13,4.6),None,29); lit((0,-13,4.6),1.2,d=11,**RD)
def S_lives(t,u):   # he looks past the boy at the people he once lost
    at('plaza','doom',run=STOPT); ringof(t,scared,-5,-4,9.5,.35,pi+.15); others(t,scared,-5); o=talk(t,'lives'); king3(t,3.4,-15,(-.55,-1)); vaura(t,3.4,-15,0,.6); P(KING,'torso',.10); P(KING,'head',.12-.08*o,0,-.15+.45*ss(u,.45,.8)); arms(KING,(.2,.15),(.75*ss(u,.02,.3),.25),.3,1.5*ss(u,.02,.3)); face(KING,t,sad=1.2,open=.95*o,tear=1); CROWD.clear(); portal(t,1,.2); dol(u,(-1.6,-24.4,4.2),(-.4,-25.0,4.4),(2.4,-14.4,5.0),None,33,None,(3.3,-15.5,5.4),2.8); lit((3.4,-15,5.3),1.0,**RD)
def S_loop(t,u):   # from straight above the square is a clock; its hand goes round and round over the two of them
    at('plaza','doom',run=STOPT); a=TS[TI['loop']]; q=(t-a)*2.6; hero(t,-2.4,-.6,(1,0)); face(HERO,t,sad=1); king3(t,2.4,-.6,(-1,0)); face(KING,t,sad=1,open=talk(t,'loop'),tear=1); vaura(t,2.4,-.6,0,.7); [put(NP[i],10.3*cos(i*pi/5+.2),10.3*sin(i*pi/5+.2)*1.0,0,dir=(-cos(i*pi/5+.2),-sin(i*pi/5+.2)),sc=size(i)) or scared(NP[i],t) for i in range(10)]
    al=pi/2-q; HALO.set([[(cos(al-j*.10)*(1.2+(11.6-1.2)*x),sin(al-j*.10)*(1.2+(11.6-1.2)*x),.28) for x in np.linspace(0,1,49)] for j in range(4)],np.array([.75,.52,.34,.18])[:,None]*np.linspace(.15,1,49)[None],True); tint(HALO.o.data.materials[0],VIO,4); RING.set([[(cos(al-x*5.6)*R_,sin(al-x*5.6)*R_,.24) for x in np.linspace(0,1,49)] for R_ in(12.3,12.9,13.5)],np.tile(np.linspace(.22,0,49),(3,1)),True); tint(M_['ring'],VIO,3); alight(0,(0,0,12),6000,VIO); r_=.35*(t-a); cam3((.01+3*sin(r_),-6,41),(0,-.2,0),30,None,2.4,-.35+.20*(t-a)); key((-10,-12,24),(0,0,2),16000,(1,.78,.72)); rim((12,10,16),(0,0,2),5000,VIO); CROWD.clear()
def S_stood(t,u):   # up off his knee
    at('plaza','doom',run=STOPT); ringof(t,scared,0,-13,14,.2,pi-.2); others(t,scared,-5); put(HERO,-1.5,-15,0,dir=(.25,-1),sc=1); k=1-ss(u,.05,.7); idle(HERO,t,.4); kneel(HERO,t,k); k<.02 and (P(HERO,'head',-.06),arms(HERO,(.1,.10),(.1,.10),.5,.5)); face(HERO,t,angry=.9*(1-k),sad=.7*k); motes(WM,t,-1.5,-15,0,2.2,6,.10,.4,1-k); portal(t,1,.2); strike(t,.4,43); CROWD.clear(); dol(ss(u,0,1),(.6,-24.6,1.3),(1.4,-24.2,1.8),(-1.3,-15,3.2),(-1.3,-15,4.5),30); lit((-1.5,-15,4),1.0,**RD)
def S_keep(t,u):   # something white wakes behind his ribs
    duo(t); o=talk(t,'keep'); k=ss(u,.25,1); awaken(.75*k,.3*k); P(HERO,'torso',-.03); P(HERO,'head',-.06-.04*o,.03*sin(t*4)); arms(HERO,(.35,.10),(.35,.10),1.2,1.2); face(HERO,t,angry=1,open=1.0*o); galpha(SM['w'],.6*k,5); motes(WM,t,*HP,0,2.4,7,.12,.5,k); alight(0,(HP[0]+.6,-16,4.8),700*k,SIL); dol(u,(1.9,-19.4,4.1),(1.0,-20.2,4.0),(-2.7,-13,4.6),None,39,None,(-2.6,-13.5,4.6),2.2); lit((-2.8,-13,4.5),.9,**RD)
def S_give(t,u):   # arms open, the ground lets go of its stones
    at('plaza','doom','white3',.45*u,run=STOPT); k=ss(u,0,.8); o=talk(t,'give'); ringof(t,shield,0,-13,14.5,.2,pi-.2); others(t,shield,-4); put(HERO,-1.8,-14,1.6*k,dir=(.05,-1),sc=1); idle(HERO,t,.5); P(HERO,'torso',-.14*k); P(HERO,'head',-.14*k-.05*o); arms(HERO,(.7,.95*k),(.7,.95*k),.45,.45); legs(HERO,.18*k,-.10*k,.4*k,.25*k); face(HERO,t,angry=.8,open=1.0*o,smile=.3); awaken(k,.6*k); white_aura(t,-1.8,-14,1.6*k,k); rays(t,-1.8,-12.8,5.6,14,k,1.1); tint(M_['ray'],SIL); king3(t,3.4,-10.5,(-.6,-1)); P(KING,'torso',-.10*k); arms(KING,(.9*k,.2),(.4,.2),1.3*k,.4); face(KING,wide=1.1*k,open=.5*k,sad=.8,tear=1); blocks(t,rise=(-1,-13,10,10,k)); wave(t,TS[TI['give']]+.5,-1.8,-14,.5,SIL,18); CROWD.clear(); dol(u,(2.6,-26.0,1.5),(-1.6,-26.6,1.7),(-.6,-13.5,5.2),(-.8,-13.5,5.8),27); lit((-1.4,-14,5),1.0,d=10,**CL)
# ================================================================ 9 white
def S_explode(t,u):   # held breath, then the whole valley turns white
    q=max(0,t-WHITE); k=ss(t,WHITE,WHITE+.35); at('plaza','doom','white3',k,run=STOPT); folk(20,(16,17,18,19,2,11)); [shield(r,t) for i,r in enumerate(NP) if i not in(16,17,18,19,2,11)]; put(HERO,0,-6,2.4+3*k,dir=(0,-1),sc=1); awaken(1,1); fly(HERO,0,-6,2.4+3*k,t); arms(HERO,(.4,1.35),(.4,1.35),.1,.1); P(HERO,'torso',-.25); P(HERO,'head',-.35); face(HERO,open=1,blink=1); white_aura(t,0,-6,2.4+3*k,1); z=6+3*k; R_=2.6 if q<=0 else 3+70*(1-math.exp(-q*1.35)); bubble(0,-6,z,R_,1.0*math.exp(-q*.75),SIL,.9*math.exp(-q*3)); wave(t,WHITE,0,-6,1.2,SIL,64); wall(t,WHITE,0,-6,15,46,SIL,1.2); sparks(t,[(WHITE,0,-6,z,60,.4)],SIL,10,.14); rays(t,0,-4,z,60*k+6,1.6*math.exp(-q*.9),3.0*k+.8); tint(M_['ray'],SIL); beam(0,-5,3.4*k,1.3*k,SIL); w=CUBES.u; a_=w[:,0]*2*pi; r_=3+30*(1-np.exp(-q*(1+w[:,1]))); CUBES.set(np.stack([np.cos(a_)*r_,-6+np.sin(a_)*r_,1+14*w[:,2]*(1-math.exp(-q*2))],1),(.12+.4*w[:,3])*np.clip(1.4-q,0,1),rots(t*4*w[:,4],t*3*w[:,5],a_)); puff(t,[(WHITE,0,-6,24)],2.2); portal(t,1-.9*ss(q,.3,1.6),0); alight(0,(0,-12,12),50000*k*math.exp(-q*.6),SIL); CROWD.clear(); dol(1-math.exp(-q*1.6),(4,-25,3),(6.5,-38,5),(0,-6,7.5),(0,0,13),25)
def comets(t,src,dst,t0,d,n=8,w=.22,wob=1.8):   # braided white light from one place to another
    for c,k in enumerate('rgb'):
        ps=[];ws=[];hd=[];hs=[]; tint(STR[k].o.data.materials[0],SIL,3.4); tint(ORB[k].o.data.materials[0],(1,1,1),4)
        for i in range(8):
            j=c*8+i; a=V(src); b=V(dst[j%len(dst)]); g=(t-t0-.03*(j%9))/d; on=j<n; f=np.clip(g-np.linspace(.42,0,22),0,1); ph=j*2.4; q=[(a.x+(b.x-a.x)*x+wob*sin(pi*x)*sin(x*7+ph),a.y+(b.y-a.y)*x+wob*sin(pi*x)*cos(x*6+ph),a.z+(b.z-a.z)*x+(2.5+3*(j%3))*sin(pi*x)) for x in f]; ps.append(q); live=on and 0<g<1.42; ws.append(np.linspace(0,w,22)*live); hd.append(q[-1]); hs.append(w*1.7*(on and 0<g<1.0))
        STR[k].set(ps,ws); ORB[k].set(hd,hs)
def S_flew(t,u):   # riding with the light, over the heads, down to the Mayor
    at('plaza','white3','dawn',.25*u,run=STOPT); a=TS[TI['flew']]; folk(20,(0,1,2,3,4,5,8,10,11,16,17,18,19)); [gaze(NP[i],t) for i in(6,7,9,12,13,14,15)]; x,y=-7.5,2; k=ss(t,a+.62,a+.85); put(MAYOR,x,y,0,dir=(.55,-1),sc=1.05); idle(MAYOR,t); P(MAYOR,'torso',-.16*k); P(MAYOR,'head',-.28*(1-k)-.1); arms(MAYOR,(.5+.4*k,.2+.9*k),(.5+.4*k,.2+.6*k),.7,.5); face(MAYOR,wide=1,open=.7,smile=1.1*k,sad=.5*(1-k)); k>0 and gold_aura(t,MAYOR,k); wave(t,a+.64,x,y,.9,(1,.75,.3),18); comets(t,(9,-20,11),[(x,y,3.6)],a-.15,.8,12,.11); CROWD.clear(); dol(u,(2.6,-12.5,3.4),(.0,-11.4,2.5),(x+.6,y,4.8),(x,y,4.6),27); lit((x,y,4.4),.9,**DW)
def S_fjake(t,u):
    at('plaza','white3','dawn',.35,run=STOPT); a=TS[TI['fjake']]; x,y=8,-1; k=ss(t,a+.16,a+.26); put(JAKE,x,y,0,dir=(-.5,-1),sc=1.02); idle(JAKE,t); P(JAKE,'torso',-.18*k); P(JAKE,'head',-.2); arms(JAKE,(2.4*k+.3,.5),(2.4*k+.3,.5),.5,.5); face(JAKE,wide=1,smile=1.2*k,open=.9*k); red_flames(t,JAKE,1.25*k,7.5); comets(t,(-16,-2,13),[(x,y,3.4)],a-.35,.55,12,.11); wave(t,a+.18,x,y,.9,(1,.4,.1),18); folk(t,(9,12,13,5,4,16,17,18,19,2,3,8,10,11)); CROWD.clear(); dol(u,(1.4,-11.6,1.4),(2.2,-12.2,1.2),(x-.2,y,4.6),None,27); lit((x,y,4.4),.9,s=-1,**DW)
def S_fbaker(t,u):
    at('plaza','white3','dawn',.45,run=STOPT); a=TS[TI['fbaker']]; x,y=16.6,4.6; k=ss(t,a+.18,a+.30); put(BAKER,x,y,0,dir=(-.8,-.7),sc=1.0); idle(BAKER,t); arms(BAKER,(1.3+.9*k,.4*k),(1.3+.9*k,.4*k),.9-.5*k,.9-.5*k); P(BAKER,'head',-.16); face(BAKER,wide=.8,smile=1.2,open=.8*k); k>.2 and blue_sparks(t,BAKER,1.2*k); comets(t,(4,10,15),[(x,y,3.4)],a-.35,.58,12,.11); wave(t,a+.20,x,y,.9,(.3,.6,1),18); folk(t,(9,12,13,5,4,2,3,8,10,11,6,7,16,17,18,19)); CROWD.clear()
    for i,o in enumerate(LOAF): q=t*3+i*pi/2; o.hide_render=k<.05; o.location=(x+2.0*cos(q),y+1.2*sin(q)-1,3.4+2.2*k+.5*sin(q*1.3+i)); o.rotation_euler=(q,q*.7,0)
    dol(u,(7.8,-5.6,3.4),(8.4,-6.6,2.8),(x,y,4.3),None,29); lit((x,y,4.2),.9,**DW)
ROOFS=[tuple(o.location+V((0,0,14))) for o in TW.HOUSES]
def S_whole(t,u):   # a fountain of light over every roof
    at('plaza','white3','dawn',.35+.5*u,run=STOPT); a=TS[TI['whole']]; folk(t,(),.9*ss(u,.3,.7)); comets(t,(0,-6,16),ROOFS[::2]+ROOFS[1::2],a-.10,1.15,24,.42,5); wave(t,a,0,-6,1,SIL,40); beam(0,-6,2.4,1-.5*u,SIL); bubble(0,-6,16,3.4,.9*(1-u),SIL,.7*(1-u)); motes(WM,t,0,0,4,34,26,.36,.2); dol(u,(-30,-62,34),(-18,-64,38),(0,6,10),(0,8,12),26)
def S_faded(t,u):   # he comes apart into light, feet first
    a=TS[TI['faded']]; at('plaza','white3','dawn',.55+.35*u,run=STOPT); king3(t,2.6,-13,(-.75,-1)); P(KING,'head',.02); face(KING,t,sad=.7*(1-u),smile=.9*ss(u,.25,.6),tear=1); hero(t,-2.6,-13.6,(1,.1)); P(HERO,'head',-.10); arms(HERO,(.9*ss(u,.3,.7),.05),(.2,.05),.2,.4); face(HERO,t,sad=.9,wide=.3); awaken(.25); ringof(t,gaze,0,-10,13,.25,pi-.25); to_light(t,2.6,-13,0,KING.rotation_euler.z,1.22); motes(WM,t,2.6,-13,0,3,12,.14,.4); CROWD.clear(); alight(0,(2,-16,3),500,SIL); dol(u,(-2.0,-27.5,3.4),(1.0,-27.2,4.0),(.4,-13,4.8),(.8,-13,5.2),29); lit((1,-13,5),1.05,d=11,**DW)
def S_changed(t,u):   # the last of him is the smile
    a=TS[TI['faded']]; at('plaza','white3','dawn',.92,run=STOPT); king3(t,2.6,-13,(-.45,-1)); o=talk(t,'changed'); q=ss(t,ST('changed')-.1,EN('changed')); P(KING,'head',-.04*q,.03*sin(t*2)); P(KING,'torso',0); face(KING,t,sad=.3,smile=1.0,open=.8*o,tear=1); to_light(t,2.6,-13,0,KING.rotation_euler.z,1.22); g=ss(t,EN('changed')+.02,EN('changed')+.42); motes(WM,t,2.6,-13,3,2.6,7,.12,.5); alight(0,(1.6,-16,5),260+900*g*(1-g)*4,SIL); dol(u,(-.2,-20.4,5.2),(.6,-20.6,5.6),(2.5,-13,5.6),(2.5,-13,5.8),39,None,(2.5,-13.5,5.6),2.4); lit((2.6,-13,5.6),.85,**DW)
# ================================================================ 10 morning, and the price
def S_lit(t,u):
    at('plaza','dawn',run=STOPT); ringof(t,cheer,0,-4,9.5,-.25,pi+.25,(16,)); put(HERO,0,-9,0,dir=(.05,-1),sc=1); idle(HERO,t); arms(HERO,(.4,.25),(.4,.25),1.0,1.0); P(HERO,'head',-.05,.05*sin(t*3),.3*sin(t*2)); face(HERO,t,smile=1,open=.4); [put(r,x,y,0,dir=(-x*.12,-1),sc=1) or cheer(r,t) for r,x,y in((MAYOR,-5.0,-6.6),(JAKE,5.0,-6.8),(BAKER,-2.6,-2.2))]; town_auras(t,.9); motes(GM,t,0,-4,0,16,11,.18,.25); leaves(t,0,-8,15,2); tint(LEAF.o.data.materials[0],(1,.7,.8)) if 0 else None; CROWD.clear(); birds(t-TS[TI['lit']]+1.0); dol(u,(-7,-27,2.0),(-3.4,-27.6,3.2),(0,-6,6.4),(0,-4,8.6),24); lit((0,-8,4),.9,d=12,**DW)
def S_moved(t,u):   # tick
    a=ST('moved')-.02; r_=STOPT+max(0,t-a); at('plaza','dawn',run=r_,clock=11.62+STOPT*.004+max(0,t-a)*.12); q=math.exp(-max(0,t-a)*7)*sin(max(0,t-a)*45)*(t>a); MV['min'].rotation_euler.y+=.05*q; birds(t-TS[TI['moved']]+.8); dol(u,(4.2,15.5,20),(1.6,17,17),(0,41,29),(0,41,27),27); key((-8,22,32),(0,41,28),9000,(1,.88,.7))
FN=(0,11.0)
def S_mirror(t,u):   # everyone celebrates behind him. he bends over the water
    r_=t; at('plaza','dawn','cold',.35*ss(u,.3,1),run=r_); hero(t,FN[0],9.9,(0,1)); k=ss(u,.15,.75); P(HERO,'torso',.50*k); P(HERO,'head',.30*k); arms(HERO,(1.05*k+.1,.14),(1.05*k+.1,.14),.12,.12); face(HERO,t,smile=.5); motes(GM,t,0,15,1,5,6,.08,.15,1-k); dol(ss(u,0,1),(-8.8,8.6,8.4),(-6.8,7.0,7.4),(0,12.4,3.0),(0,12.2,2.6),29); lit((0,11,3.4),.8,**DW); alight(0,(0,14.5,2.4),420*k,(.5,.85,1))
def S_appeared(t,u):   # what looks back at him
    at('mirror','dawn','cold',.55+.25*u,run=t); a=ST('appeared'); [setattr(o,'hide_render',False) for o in TW.SET['plaza'] if o.name in('ClockTower','HandHour','HandMinute','Pendulum') or o.name.startswith('Gear')]; k=ss(t,a+.25,a+1.35); put(HERO,0,.5,-3.75,dir=(0,-1),sc=1.92); HERO.scale.x=-1.92; idle(HERO,t,.5); w=.02*sin(t*2.3); P(HERO,'torso',.16,w); P(HERO,'head',.02-.06*ss(u,.45,.7),w,0); arms(HERO,(.5,.12),(.5,.12),.2,.2); face(HERO,t,smile=.8*(1-ss(t,a-.2,a+.2)),wide=1.1*ss(t,a+.5,a+.8),sad=.9*ss(t,a+.4,a+.9),open=.35*ss(t,a+.7,a+1),scar=k,blink=0 if t>a else max(0,1-abs(t-a+.28)/.08)); alight(0,(.4,-3.6,5.4),160*k*(1-ss(t,a+1.3,a+1.9))+30,(1,.35,.3)); dol(u,(.5,-12.3,5.3),(-.4,-12.3,5.3),(0,0,5.25),None,36,None,(0,-.8,5.2),3.2); lit((0,0,5),.75,**CL)
def S_same(t,u):   # his own fingers find it
    at('plaza','dawn','cold',.75+.2*u,run=t); a=TS[TI['same']]; ringof(t,cheer,0,-3,8,pi*1.1,pi*1.9,range(8,20)); hero(t,.0,9.6,(-.25,-1)); k=ss(t,a+.10,a+.62); arms(HERO,(1.60*k+.1,-.30*k),(.2,.05),1.5*k+.2,.4); P(HERO,'armU.L',1.6*k+.1,-.3*k,-.7*k); P(HERO,'armL.L',1.5*k+.2); P(HERO,'torso',.02); P(HERO,'head',.10*k,-.05*k,.06*k); shiver(HERO,t,.5*k); face(HERO,t,wide=.9*k,sad=1.1,open=.3*k,scar=1); dol(u,(-2.6,2.3,4.4),(-1.8,2.0,4.6),(0,9.6,4.55),None,40,None,(0,9.0,4.6),2.0); lit((0,9.6,4.5),.75,**CL)
def S_again(t,u):   # tock
    s_=LAST; at('plaza','cold','blood',.55*ss(t,s_,s_+.5),run=min(t,s_)); q=math.exp(-max(0,t-s_)*9)*sin(max(0,t-s_)*70)*(t>s_); MV['pend'].rotation_euler.y+=.02*q; MV['min'].rotation_euler.y+=.08*q; hero(t,0,20.5,(0,1)); HERO.children[0].hide_render=True; dol(u,(-3.6,18.5,15),(-1.2,19.5,14.0),(0,41,27.5),(0,41,28.5),26); key((-9,24,30),(0,41,28),8000*(1-.5*ss(t,s_,s_+.4)),(.75,.85,1)); rim((13,30,34),(0,41,30),4000,(1,.25,.25))
sh=lambda k,o=-.10:ST(k)+o
SHOTS=[(0,S_town),(sh('hundred'),S_years),(sh('chooses'),S_legend),(sh('strong'),S_strong),(sh('takes'),S_takes),(lerp(ST('takes'),EN('takes'),.52),S_survive),(sh('mayor',-.2),S_mayor),(sh('jake',-.2),S_jake),(sh('baker',-.2),S_baker),(sh('me',-.25),S_me),(sh('nothing',-.2),S_palm),(sh('laughed'),S_laugh),(sh('ha',-.02),S_kid),(EN('kid')+.10,S_down),(sh('then',-.15),S_then),(sh('red'),S_red),(sh('clock',-.35),S_stop),(EN('clock')+.05,S_still),(PORT-.10,S_portal),(LAND-1.0,S_drop),(LAND+.62,S_rise),(ROAR-.22,S_roar),(ROAR+1.45,S_shrink),
(sh('ignored',-.15),S_ignored),(sh('ignored2',-.15),S_ignored2),(sh('walked',-.15),S_walked),(lerp(ST('walked'),EN('walked'),.72),S_over),(sh('finally',-.15),S_finally),(sh('found'),S_found),(sh('ran'),S_ran),(sh('caught',-.45),S_caught),(sh('why'),S_why),(lerp(ST('why'),EN('why'),.45),S_weak),(sh('punched',-.15),S_punch),(HIT-.12,S_block),(sh('cracked',-.62),S_back),(sh('cracked',.08),S_cracked),(sh('light'),S_light),(sh('fell',-.05),S_fell),
(sh('face',-.12),S_face),(lerp(ST('face'),EN('face'),.56),S_mine),(sh('older'),S_older),(sh('scar'),S_scar),(sh('cross',-.12),S_cross1),(lerp(ST('cross'),EN('cross'),.62),S_cross2),(sh('imyou',-.15),S_imyou),(sh('twenty',-.12),S_twenty),(sh('future',-.12),S_future),(sh('save',-.12),S_save),(sh('destroy',-.12),S_destroy),(sh('dies',-.12),S_dies),(lerp(ST('dies'),EN('dies'),.52),S_because),
(sh('kill',-.15),S_kill),(lerp(ST('kill'),EN('kill'),.60),S_before),(sh('shook',-.12),S_shook),(sh('crying',-.10),S_crying),(EN('crying')+.12,S_tear),(sh('stopped',-.10),S_stopped),(sh('lives',-.15),S_lives),(sh('loop',-.15),S_loop),(sh('stood',-.12),S_stood),(sh('keep',-.12),S_keep),(sh('give',-.12),S_give),(WHITE-.22,S_explode),(sh('flew',-.10),S_flew),(sh('fjake',-.10),S_fjake),(sh('fbaker',-.08),S_fbaker),(sh('whole',-.08),S_whole),(sh('faded',-.10),S_faded),(sh('changed',-.25),S_changed),
(sh('lit',-.10),S_lit),(sh('moved',-.12),S_moved),(sh('mirror',-.12),S_mirror),(sh('appeared',-.20),S_appeared),(sh('same',-.15),S_same),(sh('again',-.15),S_again)]
TS=[a for a,_ in SHOTS]+[END]; TI={f.__name__[2:]:i for i,(_,f) in enumerate(SHOTS)}; assert TS==sorted(TS),[(SHOTS[i][1].__name__,TS[i],TS[i+1]) for i in range(len(SHOTS)) if TS[i]>TS[i+1]]
if __name__=='__main__': main(SHOTS,TS)
