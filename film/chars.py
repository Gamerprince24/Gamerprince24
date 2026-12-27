"""Rigged R6 block characters. 1 unit = 1 stud, feet at z=0, facing -Y.
R6 proportions; elbow/knee bones exist for bending, leave them at 0 for a strict R6 pose.
Bones: root torso head armU/armL/legU/legL .L/.R
Shape keys: blink wide smile frown open angry sad lookL lookR
"""
import bpy, bmesh, math, random
from mathutils import Vector as V, Matrix

_m = {}; NOTEX={'ink','eyewhite','ground'}
def mat(name, col, rough=.6, emit=0, metal=0, alpha=1, sheen=0):
    if name in _m: return _m[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; I = b.inputs
    I['Base Color'].default_value = (*col, 1); I['Roughness'].default_value = rough
    I['Metallic'].default_value = metal
    if emit: I['Emission Color'].default_value = (*col, 1); I['Emission Strength'].default_value = emit
    if sheen: I['Sheen Weight'].default_value = sheen
    if not emit and not metal and rough>=.5 and name not in NOTEX:   # surface grain, so nothing reads as flat plastic
        nt=m.node_tree; N=nt.nodes.new; K=nt.links.new
        tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); no=N('ShaderNodeTexNoise'); bu=N('ShaderNodeBump'); mx=N('ShaderNodeMix'); mx.data_type='RGBA'
        wood=any(k in name for k in('timber','bark','door','spear')); hair='hair' in name; cloth=any(k in name for k in('top','pants','hood','cape','apron'))
        mp.inputs['Scale'].default_value=(9,9,1.1) if wood else (7,7,1.2) if hair else (1,1,1)
        no.inputs['Scale'].default_value=2 if wood or hair else 1.6 if cloth else 2.4 if 'skin' in name else 3.2; no.inputs['Detail'].default_value=3
        d=.45 if hair or wood else .12 if 'skin' in name else .3
        mx.inputs[6].default_value=(*[c*(1-d) for c in col],1); mx.inputs[7].default_value=(*[min(1,c*(1+d)+.003) for c in col],1)
        bu.inputs['Strength'].default_value=.03 if 'skin' in name else .55 if cloth or wood else .35; bu.inputs['Distance'].default_value=.12
        K(tc.outputs['Object'],mp.inputs[0]); K(mp.outputs[0],no.inputs['Vector']); K(no.outputs[0],mx.inputs[0]); K(mx.outputs[2],I['Base Color']); K(no.outputs[0],bu.inputs['Height']); K(bu.outputs[0],I['Normal'])
    m.diffuse_color = (*col, 1); _m[name] = m; return m

class Mesh:
    """Accumulates parts into one skinned mesh."""
    def __init__(s): s.v=[]; s.f=[]; s.mi=[]; s.sm=[]; s.mats=[]; s.w=[]; s.keys={}
    def slot(s, m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def add(s, vs, fs, m, w, smooth=False):
        o=len(s.v); s.v+=[V(p) for p in vs]; s.f+=[[i+o for i in f] for f in fs]
        s.mi+=[s.slot(m)]*len(fs); s.sm+=[smooth]*len(fs)
        s.w+=[w(V(p)) if callable(w) else {w:1} for p in vs]; return range(o,len(s.v))
    def bm(s, bm, m, w, smooth=False):
        bm.verts.index_update()
        r=s.add([v.co.copy() for v in bm.verts],[[v.index for v in f.verts] for f in bm.faces],m,w,smooth); bm.free(); return r
    def box(s, c, d, m, w, bev=.06, zcuts=0, rot=None, taper=1):
        b=bmesh.new(); bmesh.ops.create_cube(b,size=1)
        for v in b.verts:
            k=taper if v.co.z<0 else 1; v.co=V((v.co.x*d[0]*k,v.co.y*d[1]*k,v.co.z*d[2]))
        if bev: bmesh.ops.bevel(b,geom=b.edges[:],offset=bev,segments=2,profile=.5,affect='EDGES')
        for i in range(zcuts):
            z=(-.5+(i+1)/(zcuts+1))*d[2]
            bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(0,0,z),plane_no=(0,0,1))
        M=Matrix.Translation(c)@(rot or Matrix()); b.transform(M); return s.bm(b,m,w,False)
    def cyl(s, c, r, h, m, w, axis='Z', r2=None, n=20, smooth=False):
        b=bmesh.new(); bmesh.ops.create_cone(b,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h)
        R={'Z':Matrix(),'X':Matrix.Rotation(math.pi/2,4,'Y'),'Y':Matrix.Rotation(math.pi/2,4,'X')}[axis]
        b.transform(Matrix.Translation(c)@R); return s.bm(b,m,w,smooth)
    def ball(s, c, r, m, w, sc=(1,1,1)):
        b=bmesh.new(); bmesh.ops.create_uvsphere(b,u_segments=16,v_segments=10,radius=r)
        b.transform(Matrix.Translation(c)@Matrix.Diagonal((*sc,1))); return s.bm(b,m,w,True)
    def tube(s, pts, rad, m, w, n=8, flat=1, up=None, smooth=True):
        """Swept tube; rad is a number or list; flat squashes along the outward normal `up(p)`."""
        pts=[V(p) for p in pts]; R=rad if isinstance(rad,list) else [rad]*len(pts); vs=[];fs=[]
        for i,p in enumerate(pts):
            t=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized()
            u=(up(p) if up else V((0,0,1) if abs(t.z)<.9 else (0,1,0))); a=t.cross(u)
            a=a.normalized() if a.length>1e-4 else V((1,0,0)); b=a.cross(t)
            vs+=[p+(a*math.cos(2*math.pi*k/n)+b*math.sin(2*math.pi*k/n)*flat)*max(R[i],.002) for k in range(n)]
        for i in range(len(pts)-1):
            for k in range(n): fs.append([i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k])
        fs+=[list(range(n))[::-1],list(range((len(pts)-1)*n,len(pts)*n))]
        return s.add(vs,fs,m,w,smooth)
    def flat(s, poly, y, m, w):  # polygon on a plane facing -Y
        return s.add([(x,y,z) for x,z in poly],[list(range(len(poly)))],m,w)
    def key(s, name, rng, fn):
        d=s.keys.setdefault(name,{})
        for i in rng: d[i]=V(fn(s.v[i].copy()))

def _limb(z, up, lo):  # smooth bend weight across the joint
    def w(p):
        k=min(1,max(0,(p.z-z)/.24+.5)); return {up:k,lo:1-k}
    return w

HX,HY,HZ=.62,.6,.6; HC=V((0,0,4.62))  # head half size / centre
def _shell(az, el, off):
    """Point on a rounded-box shell around the head. az 0 = front (-Y)."""
    d=V((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))
    k=(abs(d.x)**3.2+abs(d.y)**3.2+abs(d.z)**3.2)**(-1/3.2)
    return HC+V((d.x*k*(HX+off),d.y*k*(HY+off),d.z*k*(HZ+off)))

def hair_messy(M, m, seed=4, long=1.0):
    r=random.Random(seed); up=lambda p:(p-HC).normalized()
    # skull cap: shell patches above hairline, lower at the back
    vs=[];fs=[];n=36;k=9
    for j in range(k+1):
        for i in range(n):
            a=2*math.pi*i/n; low=.42-.95*(1-math.cos(a))/2
            vs.append(_shell(a,math.pi/2+(low-math.pi/2)*j/k,.07))
    for j in range(k):
        for i in range(n): fs.append([j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n])
    M.add(vs,fs,m,'head',True)
    def lock(a0,e0,a1,e1,wd,off,flick):
        P=[];R=[];N=9
        for i in range(N):
            t=i/(N-1); a=a0+(a1-a0)*t+.16*math.sin(t*5+a0*7); e=e0+(e1-e0)*t
            p=_shell(a,e,off+.12*math.sin(t*math.pi)+flick*max(0,t-.6)**2*4)
            if t>.7: p.z+=flick*(t-.7)*1.1
            P.append(p); R.append(wd*(.45+1.1*t if t<.4 else .89)*(1 if t<.55 else max(0,(1-t)/.45)**.75))
        M.tube(P,R,m,'head',n=8,flat=.42,up=up)
    for ring,(e0,lo,cnt,off,fl) in enumerate([(1.38,.6,24,.2,.26),(1.1,.2,32,.15,.36),(.75,-.28,34,.09,.4)]):
        for i in range(cnt):
            a=2*math.pi*(i+.5*ring+r.uniform(-.25,.25))/cnt; a=(a+math.pi)%(2*math.pi)-math.pi
            front=abs(a)<.75; e1=lo+r.uniform(-.1,.1)
            if front: e1=max(e1,[.45,.2,.12][ring]+r.uniform(-.1,.05))
            elif abs(a)>1.9: e1-=.32
            lock(a+r.uniform(-.3,.3),e0,a+r.uniform(-.12,.3)*(1 if a>0 else -1),e1*long,r.uniform(.095,.15),off,fl*(.25 if front else r.uniform(.6,1.2)))
    for x in (-.56,-.44,-.33,-.2,-.08,.04,.17,.29,.42,.55):   # bangs between the eyes
        lock(x*1.6+.25,1.15,x*1.15,-.2-r.uniform(0,.12)-(.28 if abs(x)>.45 else 0)+(.1 if abs(x)<.1 else 0),r.uniform(.075,.11),.1,.0)
    for a,h in ((.5,.3),(-.35,.26),(1.9,.22)):   # crown strands
        P=[HC+V((.1,0,.7))+V((math.sin(a)*t*.75,-math.cos(a)*t*.3,h*math.sin(t*2.6))) for t in [i/8 for i in range(9)]]
        M.tube(P,[.07*(1-i/8)**.7 for i in range(9)],m,'head',flat=.6)

def hair_simple(M, m, kind, seed):
    r=random.Random(seed)
    if kind=='short':
        M.box(HC+V((0,.06,.5)),(1.36,1.34,.42),m,'head',.12); M.box(HC+V((0,.5,.1)),(1.34,.4,.95),m,'head',.12)
        for i in range(5): M.box(HC+V((-.5+i*.25,-.6,.42)),(.24,.2,r.uniform(.22,.36)),m,'head',.05)
    if kind=='long':
        M.box(HC+V((0,.06,.5)),(1.4,1.36,.42),m,'head',.14); M.box(HC+V((0,.52,-.4)),(1.38,.42,1.9),m,'head',.14)
        for s in(-1,1): M.box(HC+V((s*.66,-.05,-.12)),(.2,1.0,1.2),m,'head',.08)
        M.box(HC+V((.2,-.6,.4)),(.95,.2,.32),m,'head',.08)
    if kind=='bun':
        M.box(HC+V((0,.06,.46)),(1.38,1.34,.4),m,'head',.14); M.box(HC+V((0,.5,.1)),(1.34,.42,.9),m,'head',.12); M.ball(HC+V((0,.3,.86)),.32,m,'head')
    if kind=='spiky':
        M.box(HC+V((0,.06,.45)),(1.36,1.34,.4),m,'head',.12)
        for i in range(16):
            a=i*2.4; p=HC+V((math.sin(a)*.42,math.cos(a)*.42+.05,.55)); d=V((math.sin(a)*.35,math.cos(a)*.35,.62))
            M.tube([p,p+d*.5,p+d],[.24,.16,.01],m,'head',n=6,smooth=False)

def face(M, eye=(.12,.13,.16), sleepy=0, brow=(.02,.02,.025), glow=0, W=None):
    y=-HY-.006; z0=HC.z-.02
    white=mat('eyewhite',(.9,.92,1),.35,emit=.35); ir=W or mat('iris%.2f%.2f%.2f'%eye,eye,.25,emit=glow); blk=mat('ink',(.012,.012,.016),.5); hi=mat('glint',(1,1,1),.3,emit=1.5)
    h=.17 if not sleepy else .125
    ring=mat('ring%.2f%.2f%.2f'%eye,tuple(min(1,c*2.6+.12) for c in eye),.3)
    for s in(-1,1):
        cx=s*.27; top=z0+h; lidz=z0-h*.75
        ew=[(cx-.17,z0-h*.5),(cx-.09,z0-h),(cx+.09,z0-h),(cx+.17,z0-h*.5),(cx+.17,z0+h*.6),(cx+.1,top),(cx-.1,top),(cx-.17,z0+h*.6)]
        parts=[M.flat(ew,y,ir if glow else white,'head')]
        look=[]
        if not glow: parts.append(M.flat([(cx+(x-cx)*1.06,z0+(z-z0)*1.08) for x,z in ew],y+.003,blk,'head'))
        if not glow:
            c=[(cx+.09*math.cos(a),max(z0-h,min(top,z0+.01+.125*math.sin(a)))) for a in [i*math.pi/8 for i in range(16)]]
            look.append(M.flat(c,y-.004,ring,'head'))
            c=[(cx+.066*math.cos(a),max(z0-h,min(top,z0+.01+.092*math.sin(a)))) for a in [i*math.pi/8 for i in range(16)]]
            look.append(M.flat(c,y-.0055,ir,'head'))
            c=[(cx+.045*math.cos(a),max(z0-h,min(top,z0+.01+.065*math.sin(a)))) for a in [i*math.pi/6 for i in range(12)]]
            look.append(M.flat(c,y-.007,blk,'head'))
            look.append(M.flat([(cx+.02+.025*math.cos(a),z0+h*.45+.022*math.sin(a)) for a in [i*math.pi/4 for i in range(8)]],y-.010,hi,'head'))
        lid=M.flat([(cx-.2*1,z0+h*.55),(cx+.2,z0+h*.55),(cx+.19,z0+h*.85),(cx+.1,top+.035),(cx-.1,top+.035),(cx-.19,z0+h*.85)],y-.002,blk,'head')
        lid_front=M.flat([(cx-.19,z0+h*.62),(cx-.1,top-.012),(cx+.1,top-.012),(cx+.19,z0+h*.62),(cx+.19,z0+h*.85),(cx+.1,top+.035),(cx-.1,top+.035),(cx-.19,z0+h*.85)],y-.012,blk,'head')
        for rg in parts+look:
            M.key('blink',rg,lambda p:(p.x,p.y,lidz+(p.z-lidz)*.04)); M.key('wide',rg,lambda p:(p.x,p.y,z0+(p.z-z0)*(1.45 if not sleepy else 1.7)))
        for rg in(lid,lid_front):
            M.key('blink',rg,lambda p:(p.x,p.y,lidz+(p.z-top)*.35)); M.key('wide',rg,lambda p:(p.x,p.y,p.z+h*(.45 if not sleepy else .7)))
        for rg in look:
            M.key('lookL',rg,lambda p:(p.x-.07,p.y,p.z)); M.key('lookR',rg,lambda p:(p.x+.07,p.y,p.z))
        bz=z0+(.27 if not sleepy else .2)
        b=M.box((cx,y-.01,bz),(.34,.03,.055),mat('brow%.2f%.2f%.2f'%brow,brow,.7),'head',.01,rot=Matrix.Rotation(s*-.05,4,'Y'))
        M.key('angry',b,lambda p:(p.x-s*.03,p.y,p.z-.07+(p.x-cx)*s*.42)); M.key('sad',b,lambda p:(p.x,p.y,p.z+.04-(p.x-cx)*s*.42)); M.key('wide',b,lambda p:(p.x,p.y,p.z+.09))
    mz=HC.z-.33; n=9; vs=[];w=.13
    for row in(0,1):
        for i in range(n): x=-w+2*w*i/(n-1); vs.append((x,y-.004,mz+(.011 if row else -.011)))
    mo=M.add(vs,[[i,i+1,n+i+1,n+i] for i in range(n-1)],W if glow else blk,'head')
    e=lambda p:1-(p.x/w)**2
    M.key('smile',mo,lambda p:(p.x*1.45,p.y,p.z+.075-.12*e(p)+(.012 if p.z>mz else 0)))
    M.key('frown',mo,lambda p:(p.x*1.2,p.y,p.z-.05+.08*e(p)))
    M.key('open',mo,lambda p:(p.x*1.0,p.y,p.z+(.03*e(p) if p.z>mz else -.15*e(p))))

def make(name, skin=(.8,.55,.42), top=(.2,.3,.6), pants=(.1,.1,.14), shoe=(.05,.05,.06), hair='short', haircol=(.05,.03,.02),
         eye=(.1,.12,.16), extra=None, seed=0, sleeve=1, sleepy=0, glow=0, bulk=1, brow=None, skinrough=.5, eyemat=None, tails=False):
    M=Mesh(); sk=mat(name+'_skin',skin,skinrough); tp=mat(name+'_top',top,.8); pt=mat(name+'_pants',pants,.8); sh=mat(name+'_shoe',shoe,.5); so=mat('sole',(.75,.75,.78),.6)
    M.box((0,0,3),(2,1,2),tp,'torso',.07)
    for S,s in(('L',1),('R',-1)):
        aw=_limb(3.0,'armU.'+S,'armL.'+S); lw=_limb(1.0,'legU.'+S,'legL.'+S)
        x=s*(1.0+.5*bulk+.01); hz=.42 if sleeve else 1.1
        M.box((x,0,3+hz/2),(bulk,bulk,2-hz),tp,aw,.07,zcuts=9)
        M.box((x,0,2+hz/2+.03),(bulk*.95,bulk*.95,hz+.06),sk,aw if not sleeve else 'armL.'+S,.07,zcuts=0 if sleeve else 8)
        M.box((s*.505,0,1.17),(.98,.98,1.66),pt,lw,.06,zcuts=9)
        M.box((s*.505,-.07,.23),(1.0,1.14,.3),sh,'legL.'+S,.08); M.box((s*.505,-.07,.055),(1.04,1.2,.11),so,'legL.'+S,.03)
    M.cyl((0,0,4.02),.3,.14,sk,'head'); M.box(HC,(HX*2,HY*2,HZ*2),sk,'head',.17)
    face(M,eye,sleepy,brow or haircol,glow,eyemat)
    hm=mat(name+'_hair',haircol,.5)
    if hair=='messy': hair_messy(M,hm)
    elif hair: hair_simple(M,hm,hair,seed)
    if extra: extra(M)
    # mesh + armature
    me=bpy.data.meshes.new(name); me.from_pydata(M.v,[],M.f); [me.materials.append(m) for m in M.mats]
    me.polygons.foreach_set('material_index',M.mi); me.polygons.foreach_set('use_smooth',M.sm)
    ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    for i,w in enumerate(M.w):
        for b,k in w.items():
            if k>0: (ob.vertex_groups.get(b) or ob.vertex_groups.new(name=b)).add([i],k,'REPLACE')
    ob.shape_key_add(name='Basis')
    for k,d in M.keys.items():
        kb=ob.shape_key_add(name=k); kb.slider_max=1.5; kb.value=0
        for i,co in d.items(): kb.data[i].co=co
    ar=bpy.data.armatures.new(name+'_rig'); rig=bpy.data.objects.new(name+'_rig',ar); bpy.context.scene.collection.objects.link(rig)
    bpy.context.view_layer.objects.active=rig; bpy.ops.object.mode_set(mode='EDIT')
    B=[('root',(0,0,0),(0,0,.6),None),('torso',(0,0,2),(0,0,4),'root'),('head',(0,0,4),(0,0,5.2),'torso')]
    for S,s in(('L',1),('R',-1)):
        x=s*(1.0+.5*bulk+.01)
        B+=[('armU.'+S,(x,0,3.8),(x,0,3),'torso'),('armL.'+S,(x,0,3),(x,0,2),'armU.'+S),('legU.'+S,(s*.5,0,2),(s*.5,0,1),'torso'),('legL.'+S,(s*.5,0,1),(s*.5,0,0),'legU.'+S)]
    if tails: B+=[('tail.L',(.5,.5,2.1),(.5,.5,1),'torso'),('tail.R',(-.5,.5,2.1),(-.5,.5,1),'torso'),('tip.L',(.5,.5,1.1),(.5,.5,.2),'tail.L'),('tip.R',(-.5,.5,1.1),(-.5,.5,.2),'tail.R')]
    for n,h,t,p in B:
        e=ar.edit_bones.new(n); e.head,e.tail=h,t; e.roll=0
        if p: e.parent=ar.edit_bones[p]
    bpy.ops.object.mode_set(mode='OBJECT')
    ob.parent=rig; ob.modifiers.new('rig','ARMATURE').object=rig; ar.display_type='STICK'; rig.show_in_front=True
    for b in rig.pose.bones: b.rotation_mode='XYZ'
    return rig

def cross(M, c, h, m, bone, axis='Y', t=.03):
    a=(h*.17,t,h) if axis=='Y' else (t,h*.17,h); b=(h*.62,t,h*.17) if axis=='Y' else (t,h*.62,h*.17)
    M.box(c,a,m,bone,.006); M.box(V(c)+V((0,0,h*.14)),b,m,bone,.006)

def tailw(S):   # cloth weight: torso -> tail -> tip, blended
    def w(p):
        a=min(1,max(0,(2.25-p.z)/.5)); b=min(1,max(0,(1.35-p.z)/.6)); return {'torso':1-a,'tail.'+S:a*(1-b),'tip.'+S:a*b}
    return w
def sheet(M,pts,th,m,w,rows=9):   # cloth panel: quad (x0,x1 top)-(x0,x1 bottom) hanging behind/around the legs
    (xa,xb,y0,z0),(xc,xd,y1,z1)=pts; vs=[];fs=[]; n=5
    for i in range(rows):
        t=i/(rows-1)
        for j in range(n):
            u=j/(n-1); x=(xa+(xb-xa)*u)*(1-t)+(xc+(xd-xc)*u)*t; y=y0+(y1-y0)*t+.05*math.sin(u*9+t*3)*t; vs+=[(x,y,z0+(z1-z0)*t),(x,y+th,z0+(z1-z0)*t)]
    q=lambda i,j,k:(i*n+j)*2+k
    for i in range(rows-1):
        for j in range(n-1): fs+=[[q(i,j,0),q(i+1,j,0),q(i+1,j+1,0),q(i,j+1,0)],[q(i,j,1),q(i,j+1,1),q(i+1,j+1,1),q(i+1,j,1)]]
        fs+=[[q(i,0,0),q(i,0,1),q(i+1,0,1),q(i+1,0,0)],[q(i,n-1,1),q(i,n-1,0),q(i+1,n-1,0),q(i+1,n-1,1)]]
    fs.append([q(rows-1,j,0) for j in range(n)]+[q(rows-1,j,1) for j in range(n)][::-1]); M.add(vs,fs,m,w,True)

def hero_extra(M):
    # awakened look: long coat with hidden seams that only light up when he stops hiding (material 'hero_vein')
    ct=mat('coat_top',(.02,.02,.028),.62,sheen=.4); ln=mat('coat_lining',(.2,.19,.25),.6); vn=mat('hero_vein',(.05,.05,.06),.35); sv=mat('silver',(.72,.7,.8),.28,metal=.6)
    for s in(-1,1):
        S='L' if s>0 else 'R'; x=s*1.51
        M.box((s*.79,-.02,3.02),(.5,1.14,2.08),ct,'torso',.06); M.box((s*.79,-.6,3.02),(.035,.03,2.0),vn,'torso',.0)     # open coat fronts + seam
        sheet(M,((s*.02,s*1.08,.53,2.25),(s*.1,s*1.42,1.0,.42)),.06,ct,tailw(S)); sheet(M,((s*.06,s*1.0,.50,2.2),(s*.14,s*1.34,.96,.5)),.02,ln,tailw(S))
        M.tube([(s*1.05,.56,2.2),(s*1.2,.75,1.4),(s*1.4,1.02,.46)],.028,vn,tailw(S),n=6)
        aw=_limb(3.0,'armU.'+S,'armL.'+S)
        M.box((x,0,3.86),(1.12,1.12,.34),ct,'armU.'+S,.1); M.box((x,0,3.68),(1.14,1.14,.035),sv,'armU.'+S,0)                 # shoulder caps
        for q in(-.28,.28): M.box((x+q,-.505,3.2),(.03,.03,1.1),vn,aw,0,zcuts=6)
        M.box((x,-.53,2.62),(.62,.03,.03),vn,'armL.'+S,0); cross(M,(x,-.545,2.72) if 0 else (x+s*.0,-.54,3.45),.34,vn,'armU.'+S)
        M.box((s*.505,-.51,.95),(.62,.06,.5),ct,'legL.'+S,.04); M.box((s*.505,-.545,.95),(.3,.02,.03),vn,'legL.'+S,0)       # shin guards
        M.box((x,0,2.12),(1.02,1.02,.26),mat('glove',(.03,.03,.036),.5),'armL.'+S,.06)                                       # fingerless gloves
        M.tube([HC+V((s*.92,math.cos(a)*.225,-.1+math.sin(a)*.225)) for a in [i*2*math.pi/20 for i in range(21)]],.014,vn,'head',n=5)
    M.box((0,.6,3.2),(.04,.03,1.3),vn,'torso',0); cross(M,(0,.72,3.45),.9,vn,'torso')                                        # big hidden cross on the back
    for s in(-1,1): M.box((s*.5,-.1,4.12),(.62,.9,.3),ct,'torso',.09,rot=Matrix.Rotation(-s*.35,4,'Y'))                      # raised collar
    blk=mat('hero_hood',(.016,.016,.02),.75,sheen=.3); sil=mat('silver',(.72,.7,.8),.28,metal=.6); cord=mat('cord',(.68,.66,.74),.7); hp=mat('hp',(.012,.012,.016),.25); den=mat('hero_seam',(.05,.05,.062),.9); gry=mat('hero_tee',(.42,.41,.47),.8)
    M.tube([(math.sin(a)*.74,-math.cos(a)*.5+.04,4.06-.13*math.cos(a)) for a in [i*2*math.pi/28 for i in range(29)]],.16,blk,'torso',n=10)
    M.box((0,.52,3.72),(1.35,.34,.75),blk,'torso',.14)                                      # hood
    M.box((0,0,2.1),(2.06,1.06,.24),blk,'torso',.05)
    M.box((0,-.52,2.55),(1.2,.07,.6),blk,'torso',.03)                                       # hem, pocket
    M.flat([(-.36,3.98),(0,3.42),(.36,3.98)],-.512,gry,'torso'); M.flat([(-.2,3.8),(0,3.62),(.2,3.8),(.2,3.73),(0,3.53),(-.2,3.73)][::-1],-.515,blk,'torso')
    for s in(-1,1):
        M.tube([(s*.42,-.56,3.93),(s*.45,-.55,3.6),(s*.46,-.55,3.0)],.026,cord,'torso'); M.cyl((s*.46,-.55,2.93),.045,.2,sil,'torso',n=10)
        M.tube([(s*.3,-.53,3.9),(s*.14,-.54,3.55),(0,-.545,3.36)],.012,sil,'torso',n=6)
        S='L' if s>0 else 'R'
        M.box((s*1.51,0,2.5),(1.04,1.04,.16),blk,'armL.'+S,.03)                              # cuffs
        for z in(3.14,2.93): M.box((s*1.51,0,z),(1.03,1.03,.05),blk,'armU.'+S if z>3 else 'armL.'+S,.02)
        M.cyl(HC+V((s*.72,0,-.1)),.36,.2,hp,'head',axis='X',n=28); M.cyl(HC+V((s*.85,0,-.1)),.3,.1,hp,'head',axis='X',n=28)
        t=[HC+V((s*.86,math.cos(a)*.3,-.1+math.sin(a)*.3)) for a in [i*2*math.pi/28 for i in range(29)]]; M.tube(t,.022,sil,'head',n=6)
        cross(M,HC+V((s*.91,0,-.1)),.34,sil,'head','X')
        # jeans: seam, chain + buckle
        M.box((s*.505,-.495,1.2),(.02,.02,1.4),den,_limb(1.0,'legU.'+S,'legL.'+S),0,zcuts=6)
        M.tube([(s*.55,-.55,1.98),(s*.72,-.57,1.72),(s*.93,-.53,1.6),(s*1.02,-.3,1.85)],.02,sil,'legU.'+S,n=6)
        for dx,dz,w,h in((0,.1,.2,.035),(0,-.1,.2,.035),(.085,0,.035,.2),(-.085,0,.035,.2)): M.box((s*.72+dx,-.56,1.72+dz),(w,.05,h),sil,'legU.'+S,.008)
    # headband
    M.tube([HC+V((math.cos(a)*.76,0,-.05+math.sin(a)*.84)) for a in [i*math.pi/16 for i in range(17)]],.05,hp,'head')
    cross(M,(0,-.565,3.18),.32,sil,'torso')

def hero():
    return make('Hero',skin=(.86,.62,.56),top=(.013,.013,.017),pants=(.022,.022,.03),shoe=(.015,.015,.02),hair='messy',haircol=(.01,.009,.013),eye=(.16,.15,.24),extra=hero_extra,sleepy=1,tails=True)

def mayor():
    def x(M):
        g=mat('gold',(1,.62,.12),.25,metal=.9); r=mat('cape',(.42,.03,.06),.7); w=mat('fur',(.9,.88,.82),.9)
        M.box((0,.58,2.4),(2.3,.1,3.1),r,'torso',.04); M.box((0,.05,3.95),(2.3,1.25,.3),w,'torso',.12)
        M.tube([(-.6,-.55,3.85),(-.3,-.58,3.4),(0,-.6,3.22),(.3,-.58,3.4),(.6,-.55,3.85)],.05,g,'torso'); M.cyl((0,-.6,3.1),.2,.07,g,'torso',axis='Y')
        for i in range(3): M.ball((0,-.52,2.85-i*.3),.05,g,'torso')
        M.cyl(HC+V((0,0,.72)),.68,.28,g,'head',n=24)
        for i in range(8): a=i*math.pi/4; M.cyl(HC+V((math.sin(a)*.6,-math.cos(a)*.6,1.0)),.17,.34,g,'head',r2=0,n=4)
        M.box(HC+V((0,-.61,-.23)),(.5,.1,.1),mat('stache',(.75,.72,.68),.8),'head',.03)
    return make('Mayor',skin=(.78,.5,.36),top=(.9,.82,.62),pants=(.3,.04,.07),hair='short',haircol=(.7,.68,.64),extra=x)

def bully():
    def x(M):
        k=mat('spike',(.6,.6,.65),.3,metal=.8); b=mat('vest',(.05,.04,.05),.6)
        for s in(-1,1):
            M.box((s*.66,0,3),(.7,1.08,2.03),b,'torso',.06); S='L' if s>0 else 'R'
            for i in range(3): M.cyl((s*(1.2+i*.28),0,4.08),.09,.2,k,'armU.'+S,r2=0,n=6)
            M.box((s*1.59,0,2.45),(1.2,1.2,.16),b,'armL.'+S,.03)
    return make('Bully',skin=(.72,.44,.32),top=(.55,.05,.04),pants=(.09,.07,.07),hair='spiky',haircol=(.4,.05,.02),extra=x,sleeve=0,bulk=1.15)

def baker():
    def x(M):
        w=mat('apron',(.88,.86,.8),.85)
        M.box((0,-.52,2.75),(1.5,.08,1.9),w,'torso',.03); M.box((0,-.53,1.6),(1.7,.07,.75),w,'torso',.03)
        M.cyl(HC+V((0,.02,.74)),.6,.42,w,'head',n=20)
        for i in range(7): a=i*.9; M.ball(HC+V((math.sin(a)*.38,math.cos(a)*.38,1.08)),.36,w,'head')
        M.box(HC+V((0,-.61,-.22)),(.42,.09,.09),mat('bstache',(.2,.09,.04),.8),'head',.03)
    return make('Baker',skin=(.84,.6,.46),top=(.35,.5,.75),pants=(.2,.14,.1),hair='short',haircol=(.2,.09,.04),extra=x)

def king():
    ey=mat('king_eye',(.75,.12,1),.3,emit=9)
    def x(M):
        a=mat('king_armor',(.05,.035,.075),.32,metal=.7); c=mat('king_cape',(.03,.018,.05),.85); g=mat('king_rune',(.55,.06,.95),.4,emit=5)
        [sheet(M,((s*-.02,s*1.3,.6,3.9),(s*-.05,s*1.9,1.25,.12)),.07,c,tailw('L' if s>0 else 'R'),14) for s in(-1,1)]
        for i in range(3):
            for s in(-1,1): M.box((s*.62,-.66,2.35+i*.27),(.7,.07,.09),a,'torso',.02,rot=Matrix.Rotation(s*.25,4,'Y'))
        M.box((0,-.6,1.75),(.75,.1,1.3),c,'torso',.03); M.box((0,-.66,1.5),(.07,.03,.7),g,'torso',0)
        M.box((0,-.08,3.2),(2.1,1.1,1.5),a,'torso',.12); cross_=[(0,3.75),(-.3,3.3),(0,2.75),(.3,3.3)]; M.flat(cross_[::-1],-.66,g,'torso')
        for s in(-1,1):
            S='L' if s>0 else 'R'
            M.box((s*1.6,0,3.9),(1.45,1.35,.42),a,'armU.'+S,.12)
            for i in range(3): M.cyl((s*(1.25+i*.4),0,4.35+i*.08),.15,.65,a,'armU.'+S,r2=0,n=6)
            M.box((s*1.56,0,2.5),(1.25,1.25,.7),a,'armL.'+S,.08); M.box((s*1.56,-.64,2.5),(.5,.03,.07),g,'armL.'+S,0)
            M.box((s*.52,-.03,.75),(1.1,1.1,1.1),a,'legL.'+S,.08)
            P=[HC+V((s*(.45+.55*math.sin(t*1.7)),.05,.5+t*1.25)) for t in [i/8 for i in range(9)]]; M.tube(P,[.2*(1-i/8)**.8+.01 for i in range(9)],a,'head',n=8)
        M.cyl(HC+V((0,0,.62)),.72,.26,a,'head',n=8)
        for i in range(8): b=i*math.pi/4; M.cyl(HC+V((math.sin(b)*.62,-math.cos(b)*.62,.98)),.15,.6,a,'head',r2=0,n=4)
        M.box(HC+V((0,.3,-.2)),(1.5,1.1,1.5),c,'head',.16)
    return make('King',skin=(.07,.05,.1),top=(.04,.03,.06),pants=(.035,.025,.05),hair=None,haircol=(.02,.01,.03),eye=(.75,.12,1),extra=x,glow=9,bulk=1.12,eyemat=ey,tails=True)

def npc(i):
    r=random.Random(i*17+3); C=[(.75,.22,.16),(.9,.55,.15),(.2,.5,.35),(.25,.35,.7),(.6,.3,.6),(.85,.75,.5),(.2,.6,.65),(.8,.4,.45)]
    S=[(.86,.62,.5),(.7,.44,.3),(.42,.25,.16),(.26,.15,.1),(.8,.55,.4)]; H=[(.05,.03,.02),(.3,.14,.05),(.7,.45,.15),(.45,.42,.4),(.02,.02,.025)]
    guard=i%7==6
    def x(M):
        if guard:
            a=mat('steel',(.55,.58,.65),.3,metal=.7); M.box((0,0,3.1),(2.08,1.08,1.6),a,'torso',.1); M.box(HC+V((0,.04,.42)),(1.42,1.4,.6),a,'head',.18); M.box(HC+V((0,0,.8)),(.12,1.0,.35),mat('plume',(.7,.08,.08),.8),'head',.04)
            w=mat('spear',(.25,.14,.07),.8); M.cyl((-1.51,-.6,2.6),.06,5.6,w,'armL.R',n=8); M.cyl((-1.51,-.6,5.7),.17,.65,a,'armL.R',r2=0,n=4)
        elif i%3==0: M.box((0,-.515,2.5),(1.3,.05,1.3),mat('ap%d'%i,r.choice(C),.8),'torso',.02)
        elif i%3==1: M.tube([(math.sin(a)*.6,-math.cos(a)*.52,4.02) for a in [k*math.pi/8 for k in range(17)]],.14,mat('sc%d'%i,r.choice(C),.9),'torso')
        if i%5==1 and not guard: h=mat('hat%d'%i,r.choice([(.55,.4,.2),(.2,.13,.1)]),.8); M.cyl(HC+V((0,0,.62)),1.0,.08,h,'head'); M.cyl(HC+V((0,0,.85)),.58,.45,h,'head',r2=.5)
    return make('NPC%d'%i,skin=r.choice(S),top=r.choice(C),pants=r.choice([(.12,.1,.1),(.2,.2,.32),(.3,.2,.12)]),hair=['short','long','spiky','bun'][i%4],haircol=r.choice(H),extra=x,seed=i,sleeve=i%2)
