"""Everything alive that is not a person: sculpted, never blocky. The Night (horned, feathered, winged, 23 high), its hand, sky whales, doves, cats.
Bodies are primitives melted together (voxel remesh + smooth) and skinned in numpy, so they bend without seams."""
import bpy, math, random
import numpy as np
import chars as C
from chars import V, Matrix, mat
sin,cos,pi=math.sin,math.cos,math.pi
RM=lambda ax,a: np.array(Matrix.Rotation(a,3,ax))
def melt(M,vox,it=6,ratio=1):   # M: chars.Mesh of overlapping solids -> (verts, faces) of one smooth skin
    me=bpy.data.meshes.new('t'); me.from_pydata(M.v,[],M.f); o=bpy.data.objects.new('t',me); bpy.context.scene.collection.objects.link(o)
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; s=o.modifiers.new('s','SMOOTH'); s.factor=.5; s.iterations=it
    if ratio<1: o.modifiers.new('d','DECIMATE').ratio=ratio
    g=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v=np.empty(len(g.vertices)*3); g.vertices.foreach_get('co',v); f=[tuple(p.vertices) for p in g.polygons]; n=np.empty(len(v)); g.vertices.foreach_get('normal',n); bpy.data.objects.remove(o); bpy.data.meshes.remove(me); return v.reshape(-1,3),f,n.reshape(-1,3)
def body(name,parts):   # parts: (verts, faces, material, tint 0..1 per vertex) -> one object that remembers its rest shape
    vs=[];fs=[];mi=[];ti=[];ms=[];o_=0
    for v,f,m,t in parts:
        if m not in ms: ms.append(m)
        vs.append(np.asarray(v,float)); fs+=[[i+o_ for i in q] for q in f]; mi+=[ms.index(m)]*len(f); ti.append(np.broadcast_to(t,(len(v),))); o_+=len(v)
    v=np.concatenate(vs); me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],fs); [me.materials.append(m) for m in ms]; me.polygons.foreach_set('material_index',mi); me.polygons.foreach_set('use_smooth',[True]*len(fs))
    a=me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',v.ravel()); a=me.attributes.new('tip','FLOAT','POINT'); a.data.foreach_set('value',np.concatenate(ti).astype(np.float32)); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o,v
def move(o,v): o.data.vertices.foreach_set('co',v.ravel().astype(np.float32)); o.data.update()
def horn(pts,r0,rib=0,n=10,m=26,power=.8):   # swept, ribbed, sharp
    P=np.array(pts,float); u=np.linspace(0,1,len(P)); t=np.linspace(0,1,m); q=np.stack([np.interp(t,u,P[:,i]) for i in range(3)],1)
    for _ in range(3): q[1:-1]=(q[:-2]+2*q[1:-1]+q[2:])/4
    d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); a=np.cross(d,[.31,.17,.93]); a/=np.linalg.norm(a,axis=1,keepdims=True); b=np.cross(d,a); r=r0*(1-t)**power*(1+rib*np.sin(t*m*1.9)*(1-t)); w=np.linspace(0,2*pi,n,endpoint=False)
    v=(q[:,None]+a[:,None]*np.cos(w)[None,:,None]*r[:,None,None]+b[:,None]*np.sin(w)[None,:,None]*r[:,None,None]).reshape(-1,3); f=[[i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k] for i in range(m-1) for k in range(n)]+[list(range(n))[::-1]]; return v,f,np.repeat(t,n)
def plume(p,d,nrm,L,w,bend=.35,seg=4):   # one feather: a ridged blade that lifts off the skin and falls back
    p,d,nrm=[np.asarray(x,float) for x in(p,d,nrm)]; d=d-nrm*d.dot(nrm); d/=np.linalg.norm(d)+1e-9; s=np.cross(d,nrm); v=[];t=[]
    for i in range(seg+1):
        x=i/seg; c=p+d*L*x+nrm*(L*bend*sin(x*pi*.80)); h=w*(.35+1.5*x if x<.4 else 1.0*(1-((x-.4)/.6)**1.7)); v+=[c-s*h,c+nrm*h*.45,c+s*h]; t+=[x]*3
    return np.array(v),[[i*3+k,i*3+k+1,i*3+k+4,i*3+k+3] for i in range(seg) for k in(0,1)],np.array(t)
def nodes(m): nt=m.node_tree; return nt,nt.nodes.new,nt.links.new,nt.nodes['Principled BSDF'].inputs
def hide(name,col,glowc,rough=.5,scale=.42,width=.035,metal=.1):   # dark skin with light in the cracks; 'heat' node turns it up
    m=bpy.data.materials.new(name); m.use_nodes=True; nt,N,K,I=nodes(m); at=N('ShaderNodeAttribute'); at.attribute_name='rest'; vo=N('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=scale; no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.7; no.inputs['Detail'].default_value=4
    ad=N('ShaderNodeVectorMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=(.8,.8,.8); K(no.outputs['Color'],ad.inputs[0]); K(at.outputs['Vector'],ad.inputs[2]); K(at.outputs['Vector'],no.inputs['Vector']); K(ad.outputs[0],vo.inputs['Vector'])
    mr=N('ShaderNodeMapRange'); mr.inputs[1].default_value=0; mr.inputs[2].default_value=width; mr.inputs[3].default_value=1; mr.inputs[4].default_value=0; K(vo.outputs['Distance'],mr.inputs[0]); n2=N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=.22; K(at.outputs['Vector'],n2.inputs['Vector']); m2=N('ShaderNodeMapRange'); m2.inputs[1].default_value=.44; m2.inputs[2].default_value=.60; K(n2.outputs[0],m2.inputs[0]); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; K(mr.outputs[0],mu.inputs[0]); K(m2.outputs[0],mu.inputs[1]); h=N('ShaderNodeMath'); h.operation='MULTIPLY'; h.name='heat'; h.inputs[1].default_value=3; K(mu.outputs[0],h.inputs[0]); K(h.outputs[0],I['Emission Strength'])
    I['Emission Color'].default_value=(*glowc,1); mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*[c*.5 for c in col],1); mx.inputs[7].default_value=(*[c*1.8 for c in col],1); K(no.outputs[0],mx.inputs[0]); K(mx.outputs[2],I['Base Color']); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=.6; bu.inputs['Distance'].default_value=.25; K(no.outputs[0],bu.inputs['Height']); K(bu.outputs[0],I['Normal']); return m
def blend(name,a,b,rough=.55,metal=0,p0=.0,p1=1,emit=0,sheen=0):   # colour runs from root to tip
    m=bpy.data.materials.new(name); m.use_nodes=True; nt,N,K,I=nodes(m); at=N('ShaderNodeAttribute'); at.attribute_name='tip'; cr=N('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].color=(*a,1); e[0].position=p0; e[1].color=(*b,1); e[1].position=p1; K(at.outputs['Fac'],cr.inputs[0]); K(cr.outputs[0],I['Base Color']); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Sheen Weight'].default_value=sheen
    if emit: K(cr.outputs[0],I['Emission Color']); I['Emission Strength'].default_value=emit
    return m
def segd(p,a,b): a,b=np.array(a,float),np.array(b,float); ab=b-a; t=np.clip(((p-a)@ab)/(ab@ab+1e-9),0,1); return np.linalg.norm(p-a-t[:,None]*ab,axis=1)
SKIN=hide('night_skin',(.020,.016,.034),(.50,.06,1)); FEATH=blend('night_plume',(.008,.006,.014),(.17,.02,.24),.42,.15,.30,1.0,sheen=.4); HORN=blend('night_horn',(.045,.035,.05),(.62,.55,.60),.35,.1,.05,.75); TOOTH=mat('night_tooth',(.86,.82,.74),.3); CLAW=blend('night_claw',(.05,.04,.06),(.30,.27,.34),.2,.4)
# ---- the Night. faces -Y. joints are the old ones, so are the poses
S2=(('L',1),('R',-1))
BONE=[('hip',None,(0,0,8),(0,0,8),(0,0,10)),('chest','hip',(0,.2,9.6),(0,0,10.5),(0,.3,16.5)),('head','chest',(0,-1.6,17.4),(0,-1.8,17.8),(0,-6.0,19.0)),('jaw','head',(0,-2.6,17.6),(0,-3.0,17.0),(0,-7.0,16.6))]
for S,s in S2: BONE+=[('up'+S,'chest',(s*5.2,0,16.4),(s*5.6,0,16.0),(s*7.6,.4,11.6)),('lo'+S,'up'+S,(s*7.6,.4,11.4),(s*7.8,.2,10.8),(s*8.2,-1.2,5.6)),('claw'+S,'lo'+S,(s*8.2,-1.2,5.2),(s*8.3,-1.6,4.6),(s*8.3,-2.2,2.0)),('leg'+S,'hip',(s*2.3,0,8.0),(s*2.8,-.4,7.2),(s*3.3,0,.6))]
BN=[b[0] for b in BONE]; MOB=dict(name=None)
def _night():
    M=C.Mesh(); B=lambda c,r,sc=(1,1,1):M.ball(c,r,SKIN,'x',sc); T=lambda p,r:M.tube(p,r,SKIN,'x',n=14)
    B((0,.2,14.6),4.1,(1.18,.82,1.0)); B((0,.9,16.7),3.2,(1.5,.85,.75)); B((0,.1,11.0),2.9,(1.05,.80,1)); B((0,.2,8.6),2.9,(1.10,.85,.8))
    [B((s*2.0,-2.5,15.2),1.9,(1.1,.62,.85)) for s in(-1,1)]; [B((s*(.95),-2.35+.12*i,12.9-1.25*i),.85,(1,.6,.7)) for s in(-1,1) for i in range(3)]; [B((s*3.6,-.9,12.6),1.3,(.6,.9,1.6)) for s in(-1,1)]
    T([(0,.8,16.0),(0,-.4,17.6),(0,-1.8,18.8)],[2.9,2.4,1.9])
    # skull: long muzzle, heavy brow, cheekbones
    B((0,-2.4,19.4),2.0,(1.02,1.05,.92)); T([(0,-2.8,19.3),(0,-4.8,18.8),(0,-6.5,18.35),(0,-7.0,18.25)],[1.75,1.35,1.05,.7]); [B((s*1.25,-3.7,20.05),.75,(1.1,1.2,.55)) for s in(-1,1)]; [B((s*1.55,-3.2,18.7),.85,(.8,1.3,.8)) for s in(-1,1)]; [B((s*.42,-7.05,18.62),.36,(1,1,.8)) for s in(-1,1)]; T([(0,-4.0,20.1),(0,-5.6,19.5),(0,-6.8,18.95)],[.5,.42,.3])
    for S,s in S2:
        B((s*5.6,.2,16.4),2.25,(1.05,1,1.05)); T([(s*5.4,.1,16.4),(s*6.6,.4,14.2),(s*7.6,.4,11.6)],[1.9,1.85,1.35]); B((s*6.5,-.8,14.1),1.25,(.9,1,1.5)); B((s*7.0,1.4,13.4),1.15,(.8,1,1.7)); T([(s*7.6,.4,11.6),(s*8.1,.0,9.4),(s*8.2,-.8,7.0),(s*8.2,-1.2,5.4)],[1.35,1.9,1.35,1.05]); B((s*8.2,-1.6,4.7),1.3,(1.1,.7,1.1))
        for f in range(4): x=s*(7.15+.78*f); T([(x*.98+s*.15,-1.7,4.4),(x,-2.3,3.2),(x,-2.4,2.2)],[.50,.42,.36]); B((x,-2.35,3.25),.46)
        T([(s*7.0,-1.8,5.0),(s*6.2,-2.6,4.2),(s*6.0,-3.0,3.4)],[.55,.45,.36])
        # digitigrade legs
        B((s*2.7,-.3,7.0),2.15,(.95,1.05,1.35)); T([(s*2.7,-.6,7.0),(s*3.1,-1.7,4.9),(s*3.2,-.6,3.6),(s*3.3,1.1,2.3),(s*3.3,.4,1.0),(s*3.3,-.9,.62)],[1.9,1.35,1.05,.80,.85,.80]); [T([(s*3.3+x,-.7,.7),(s*3.3+x*1.7,-2.4,.42)],[.62,.42]) for x in(-.75,0,.75)]
    v,f,n=melt(M,.17,7,.45)
    M=C.Mesh(); M.tube([(0,-2.4,17.5),(0,-4.4,17.1),(0,-6.4,17.0),(0,-6.9,17.15)],[1.25,1.05,.75,.5],SKIN,'x',n=14); [M.ball((s*1.05,-3.0,17.5),.75,SKIN,'x',(.7,1.3,1)) for s in(-1,1)]; [M.tube([(0,-6.3+.7*i,16.6),(0,-6.5+.7*i,15.9-.1*i)],[.24,.05],SKIN,'x') for i in range(3)]; jv,jf,_=melt(M,.15,4,.6)
    P=[(v,f,SKIN,0)]; own=[None]; jid=len(P); P.append((jv,jf,SKIN,0)); own.append('jaw')
    def add(q,m,bone): P.append((q[0],q[1],m,q[2] if len(q)>2 else 0)); own.append(bone)
    for S,s in S2:
        add(horn([(s*1.5,-2.6,20.6),(s*3.4,-2.2,21.7),(s*5.2,-1.2,21.4),(s*6.0,-1.6,19.8),(s*5.4,-3.4,18.9),(s*4.6,-4.9,19.6)],.95,.10,14,44,.62),HORN,'head'); add(horn([(s*1.0,-3.6,20.7),(s*1.5,-3.2,23.0),(s*2.2,-1.6,25.0),(s*2.0,-.4,26.8)],.55,.08,10,26,.8),HORN,'head'); add(horn([(s*1.9,-2.6,18.5),(s*3.2,-2.0,18.0),(s*4.0,-1.6,17.0)],.36,.05),HORN,'head'); add(horn([(s*1.5,-3.0,17.2),(s*2.3,-3.0,16.4),(s*2.6,-3.6,15.6)],.26),HORN,'jaw')
        [add(horn([(s*(.95-.10*i),-3.9-.62*i,18.0-.10*i),(s*(1.0-.10*i),-4.0-.63*i,17.5-.10*i),(s*(.92-.10*i),-4.0-.64*i,17.0-(.45 if i==4 else .1*(i%2)))],.17+.10*(i==4),0,7,7,.9),TOOTH,'head') for i in range(5)]; [add(horn([(s*(.82-.08*i),-3.8-.6*i,17.45),(s*(.86-.08*i),-3.85-.6*i,18.0+(.35 if i==4 else 0))],.15+.05*(i==4),0,7,6,.9),TOOTH,'jaw') for i in range(5)]
        [add(horn([(s*(7.15+.78*f),-2.4,2.3),(s*(7.15+.78*f),-3.0,1.2),(s*(7.15+.80*f),-2.7,-.2-.1*(f in(1,2)))],.34,0,9,14,.9),CLAW,'claw'+S) for f in range(4)]; add(horn([(s*6.0,-3.0,3.5),(s*5.6,-3.7,2.7),(s*5.7,-3.8,1.7)],.32,0,9,12,.9),CLAW,'claw'+S); [add(horn([(s*(3.3+x*1.7),-2.3,.45),(s*(3.3+x*1.8),-3.3,.55),(s*(3.3+x*1.8),-3.9,.05)],.34,0,9,12,.9),CLAW,'leg'+S) for x in(-.75,0,.75)]
        [add(horn([(s*(8.9+.1*i),.6+.2*i,10.6-1.5*i),(s*(9.9-.2*i),1.6,11.0-1.5*i),(s*(10.3-.3*i),2.4,12.0-1.5*i)],.34-.05*i,0,8,12),HORN,'lo'+S) for i in range(3)]; [add(horn([(s*(4.6+1.0*i),.2+.3*i,18.0-.45*i),(s*(5.4+1.3*i),.5+.3*i,19.8-.6*i),(s*(6.2+1.6*i),1.6,20.6-.8*i)],.42,.05,8,14),HORN,'up'+S) for i in range(3)]
    [add(horn([(0,3.2-.10*i,18.0-1.35*i),(0,4.9,19.0-1.35*i),(0,6.0,20.4-1.5*i)],.46-.03*i,.05,8,14),HORN,'chest' if i<6 else 'hip') for i in range(8)]
    # plumage grows out of the skin: mane, shoulders, forearms, flanks, thighs
    r=random.Random(4); idx=np.random.default_rng(4).permutation(len(v)); cnt=0; taken=[]
    for i in idx:
        x,y,z=v[i]; ax=abs(x); nn=n[i]; L=0
        if z>15.4 and z<20.3 and y>-1.7 and ax<6: L=3.3; w=.42; d=np.array([x*.25,.9,-1.0])
        elif ax>4.4 and z>14.0: L=2.9; w=.40; d=np.array([x*.10,.35,-1.0])
        elif ax>6.4 and 6.4<z<11.8 and (y>-.4 or ax>8.6): L=2.3; w=.33; d=np.array([0,.9,.55])
        elif y>1.4 and z>7 and ax<4.6: L=2.8; w=.42; d=np.array([x*.1,.5,-1.0])
        elif 4.6<z<8.6 and ax>1.4 and ax<5.6 and (y>-.6 or ax>3.8): L=2.0; w=.36; d=np.array([x*.1,.5,-1.0])
        if not L or r.random()<.25: continue
        q=v[i]; g=.52 if L>2.5 else .46
        if taken and np.min(np.sum((np.array(taken[-1400:])-q)**2,1))<g*g: continue
        taken.append(q); k=r.uniform(.75,1.3); own_=('skin',i); P.append((*plume(q-nn*.05,d+np.array([r.uniform(-.25,.25) for _ in range(3)]),nn,L*k,w*k,r.uniform(.16,.34))[:2],FEATH,plume(q,d,nn,1,1)[2])); own.append(own_); cnt+=1
    o,rest=body('Night',P); nb=len(BN)
    # weights: near a bone means moved by it
    D=np.stack([segd(v,a,b) for _,_,_,a,b in BONE],1)-np.array([1.5,2.6,1.8,9.]+[1.2,1.0,.8,1.4]*2)*.55; D[:,3]=99; W=np.exp(-np.maximum(D,-1)*2.3)
    for j,(nm,*_) in enumerate(BONE):   # left never pulls right; arms stay arms
        if nm[-1] in 'LR' and nm not in('jaw',): W[:,j]*=(v[:,0]*(1 if nm[-1]=='L' else -1)>.0)
    up=v[:,2]>8.2; W[~up]*=np.array([1,0,0,0]+[1,1,1,1]*2)[None]; far=np.abs(v[:,0])>6.2; W[far&(v[:,2]>1.6)]*=np.array([0,1,0,0]+[1,1,1,0]*2)[None]; W/=W.sum(1,keepdims=True)
    A=np.zeros((len(rest),nb)); piece=np.zeros(len(rest),int); at=0; fe=[]
    for i,((pv,*_),ow) in enumerate(zip(P,own)):
        s_=slice(at,at+len(pv)); piece[s_]=i
        if ow is None: A[s_]=W
        elif isinstance(ow,tuple): A[s_]=W[ow[1]]; fe.append((at,len(pv)))
        else: A[s_,BN.index(ow)]=1
        at+=len(pv)
    MOB.update(o=o,rest=rest,W=A,fe=np.array(fe),n=cnt)
_night()
def pose(**a):   # joint angles (x,y,z) -> per bone (rotation, offset)
    X={}
    for n,p,j,*_ in BONE:
        r=a.get(n,(0,0,0)); R=RM('Z',r[2])@RM('Y',r[1])@RM('X',r[0]); j=np.array(j,float); L=(R,j-R@j)
        if p: Q=X[p]; L=(Q[0]@L[0],Q[0]@L[1]+Q[1])
        X[n]=L
    return X
# wings and tail are drawn afresh each frame from a handful of angles
WG=(5,15,9); MEMB=blend('night_membrane',(.05,.006,.03),(.26,.02,.10),.5,0,0,1); WBONE=blend('night_wingbone',(.03,.025,.04),(.12,.10,.14),.4,.2)
def _tube(q,r,n=8):
    q=np.asarray(q); d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; a=np.cross(d,[.05,.99,.12]); a/=np.linalg.norm(a,axis=1,keepdims=True)+1e-9; b=np.cross(d,a); w=np.linspace(0,2*pi,n,endpoint=False); return (q[:,None]+a[:,None]*np.cos(w)[None,:,None]*r[:,None,None]+b[:,None]*np.sin(w)[None,:,None]*r[:,None,None]).reshape(-1,3)
_tf=lambda m,n=8:[[i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k] for i in range(m-1) for k in range(n)]
def wing(k,fl,t=0):   # left wing in chest space. k: 0 folded .. 1 spread, fl: beat
    sh=np.array([2.6,2.4,16.6]); a=.95-.35*k+fl*.5; el=sh+np.array([cos(a)*(3+4.2*k),2.6-.8*k,sin(a)*7.0]); b=lerp(1.45,.62,k)+fl*.8; wr=el+np.array([cos(b)*(1+8.0*k),1.4-1.6*k,sin(b)*(5.5+2.5*k)]); F=[]
    for i in range(5):
        th=lerp(-1.42-.05*i,(.50,.05,-.42,-.95,-1.50)[i],k)+fl*(.9-.1*i); L=(15.5,17,16,13.5,10.5)[i]*(.80+.20*k); s=np.linspace(0,1,15); c=th-.55*s*k*(1-.12*i)-.10*np.sin(t*2+i)*s; F.append(wr+np.stack([np.cos(c)*s*L,(1.2+.5*i)*np.sin(s*pi*.8)*.9+1.1*s*(1-k),np.sin(c)*s*L],1))
    F.append(np.array([sh*(1-x)+np.array([2.2,2.0,9.0])*x for x in np.linspace(0,1,15)])); return sh,el,wr,F
def lerp(a,b,k): return a+(b-a)*k
def _wv(k,fl,t):
    sh,el,wr,F=wing(k,fl,t); out=[_tube(np.array([sh*(1-x)+el*x for x in np.linspace(0,1,6)]),np.array([.95,.9,.75,.65,.6,.7])),_tube(np.array([el*(1-x)+wr*x for x in np.linspace(0,1,6)]),np.array([.7,.6,.5,.45,.45,.6]))]+[_tube(f,.40*(1-np.linspace(0,1,15))**.7+.03) for f in F[:5]]+[_tube(np.array([wr,wr+[0,-.6,1.2],wr+[.3,-1.6,2.0]]),np.array([.42,.28,.02]))]
    for i in range(5):   # skin between the fingers, hollow at the hem
        A,B=F[i],F[i+1]; u=np.linspace(0,1,WG[2])[None,:,None]; hem=np.linspace(0,1,15)[:,None,None]; P=A[:,None]*(1-u)+B[:,None]*u; mid=(A[0]+B[0])/2; s=4*u*(1-u); P=P-(P-mid)*s*hem**2.2*.24; P[...,1:2]+=s*hem*(1.5+.35*np.sin(t*5+i+hem*4))*(.35+.65*k); out.append(P.reshape(-1,3))
    return np.concatenate(out)
def _wing():
    f=[];o_=0; mi=[]
    for m in(6,6,15,15,15,15,15,3): q=_tf(m); f+=[[i+o_ for i in p] for p in q]; mi+=[0]*len(q); o_+=m*8
    for i in range(5): q=[[a*9+b,a*9+b+1,(a+1)*9+b+1,(a+1)*9+b] for a in range(14) for b in range(8)]; f+=[[j+o_ for j in p] for p in q]; mi+=[1]*len(q); o_+=135
    return f,mi,o_
_f,_mi,_n=_wing(); WING=[]
for S,s in S2:
    ti=np.concatenate([np.zeros(_n-675),np.tile(np.repeat(np.linspace(0,1,15),9),5)]); o,_=body('NightWing'+S,[(np.random.rand(_n,3),_f if s>0 else [q[::-1] for q in _f],MEMB,ti)]); o.data.materials.append(WBONE); o.data.polygons.foreach_set('material_index',[1-x for x in _mi]); WING.append((o,s))
TN=30; _tl=[(np.random.rand(TN*10,3),_tf(TN,10),SKIN,0)]
for i in range(12): h=horn([(0,0,0),(0,.35,.8),(0,1.1,1.5)],.32,0,7,8); _tl.append((h[0],h[1],HORN,h[2]))
for i in range(90): _tl.append((*plume((0,0,0),(0,1,0),(0,0,1),1,.16,.2)[:2],FEATH,plume((0,0,0),(0,1,0),(0,0,1),1,.16)[2]))
TAIL,_=body('NightTail',_tl); TS_=[(len(p[0]),p[0]) for p in _tl]
def tailv(t,amp=1,lift_=0):
    s=np.linspace(0,1,TN); x=amp*(3.2*np.sin(s*4.2-t*1.7)*s); z=8.6-8.2*np.sin(np.minimum(1,s*1.9)*pi/2)+lift_*6*s**2+(.7+1.8*s**3*(1+np.sin(t*2.1))); y=1.6+17*s; q=np.stack([x,y,z],1); r=1.75*(1-s)**.75+.12; out=[_tube(q,r,10)]; d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)
    for i in range(12): j=2+i*2; k=1.25-.06*i; X=np.cross(d[j],[0,0,1]); X/=np.linalg.norm(X); Z=np.cross(X,d[j]); h=TS_[1+i][1]*k; out.append(q[j]+Z*r[j]*.8+h[:,:1]*X+h[:,1:2]*d[j]+h[:,2:]*Z)
    for i in range(90): u=.60+.40*(i/90); j=min(TN-1,int(u*(TN-1))); a=i*2.4; X=np.cross(d[j],[0,0,1]); X/=np.linalg.norm(X); Z=np.cross(X,d[j]); N_=X*cos(a)+Z*sin(a); Y=d[j]+N_*.35; Y/=np.linalg.norm(Y); sd=np.cross(Y,N_); h=TS_[13+i][1]*(2.0+1.2*sin(i*3)**2); out.append(q[j]+N_*r[j]*.7+h[:,:1]*sd+h[:,1:2]*Y+h[:,2:]*N_)
    return np.concatenate(out)
EYEM=mat('night_eye',(1,.42,.95),.3,emit=8); GUL=mat('night_gullet',(.75,.10,1),.4,emit=4); M=C.Mesh()
EB=[]   # slanted slits: (centre, half length, half height, slant)
for s in(-1,1):
    for c,L_,h_,sl in(((s*1.20,-4.42,19.72),.70,.17,.50),((s*1.42,-3.45,20.52),.42,.11,.55)):
        i0=len(M.v); M.ball((0,0,0),1,EYEM,'x',(L_,.34,h_)); Q_=np.array(RM('Z',s*.62)@RM('Y',-s*sl))
        for i in range(i0,len(M.v)): q=M.v[i]; q.z*=1-.55*max(0,-s*q.x/L_); M.v[i]=V(tuple(Q_@np.array(q)+np.array(c)))
        EB.append((i0,len(M.v),c[2]))
M.ball((0,-3.9,17.9),1.0,GUL,'x',(1.0,2.0,.42)); _eyes,EV=body('NightEyes',[(np.array([tuple(p) for p in M.v[:len(M.v)]]),M.f,EYEM,0)]); _eyes.data.materials.append(GUL); _eyes.data.polygons.foreach_set('material_index',M.mi)
NIGHT=[MOB['o'],_eyes,TAIL]+[w[0] for w in WING]; _eyes.visible_shadow=False
def night(t,pos,yaw=0,sc=1,spread=1,flap=0,loose=0,heat=1,eyes=1,tail=1,wings=1,pitch=0,**a):   # loose 0..1: the plumage lets go and whirls away
    Q=RM('Z',yaw)@RM('X',pitch); X=pose(**a); R=np.stack([Q@X[n][0] for n in BN]); O=np.stack([sc*(Q@X[n][1])+np.array(pos) for n in BN]); v=MOB['rest']; W=MOB['W']
    p=sc*np.einsum('vb,bij,vj->vi',W,R,v,optimize=True)+W@O; br=.05*sin(t*1.8)*sc; p[:,1]-=br*W[:,1]*1.5; p[:,2]+=br*W[:,1]
    st,n=MOB['fe'][:,0],MOB['fe'][0,1]; ix=st[:,None]+np.arange(n)[None]; F=p[ix]; c=F[:,:3].mean(1,keepdims=True); e=np.arange(len(st)); fl=np.sin(t*(2.2+(e%5)*.3)+c[:,0,2]*.7+c[:,0,0]*.5)[:,None]*np.linspace(0,1,n)[None]**2*.16*sc; F[:,:,0]+=fl; F[:,:,2]+=fl*.6
    if loose>0: u=(e*.618)%1; g=np.clip(loose*1.7-u*.7,0,1)[:,None,None]; an=u*40+t*3; F=(F-c)*(1-g**2)+c+np.stack([np.cos(an)*9,np.sin(an)*9,2+5*np.sin(an*2)],1)[:,None]*g*(1-.6*g)*sc
    p[ix]=F; move(MOB['o'],p); hd=BN.index('head'); ey=EV.copy(); 
    for i0,i1,cz in EB: ey[i0:i1,2]=cz+(ey[i0:i1,2]-cz)*max(.03,min(1.5,eyes))
    j=BN.index('jaw'); move(_eyes,sc*(ey@R[hd].T)+O[hd]); ch=1; h=0
    for o,s in WING: w=_wv(spread,flap,t+(s<0)*.2); w=w*np.array([s,1,1]); move(o,sc*(w@R[ch].T)+O[ch]); o.hide_render=wings<=0
    move(TAIL,sc*(tailv(t,1,tail-1)@R[h].T)+O[h])
    for o in NIGHT: o.hide_render=o in[w[0] for w in WING] and wings<=0
    SKIN.node_tree.nodes['heat'].inputs[1].default_value=heat*(2.4+.8*sin(t*5)); EYEM.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=8*min(1.6,eyes); GUL.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.6*heat; return lambda b,q: sc*(R[BN.index(b)]@np.array(q,float))+O[BN.index(b)]

# ---- its hand alone: palm faces -Y, fingers up, 9 high, plumed at the wrist
def _hand():
    M=C.Mesh(); T=lambda p,r:M.tube(p,r,SKIN,'x',n=14); B=lambda c,r,sc=(1,1,1):M.ball(c,r,SKIN,'x',sc)
    B((0,0,2.2),2.3,(1.05,.48,1.0)); B((0,.1,.4),1.7,(1.0,.62,1.0)); T([(0,.1,.6),(0,.3,-1.8),(0,.4,-6.2)],[1.35,1.25,1.9]); B((1.5,-.45,1.3),1.05,(1,.7,1.3)); B((-1.5,-.4,1.2),.9,(.8,.7,1.4)); [B((-1.75+1.17*f,-.35,3.7),.62,(1,.8,1)) for f in range(4)]
    for f in range(4): x=-1.75+1.17*f; L=(.92,1.06,1.0,.86)[f]; T([(x,0,3.6),(x,.05,4.7),(x,0,5.9),(x,0,7.0),(x,0,4.1+4.4*L)],[.56,.54,.47,.42,.34]); [B((x,.16,4.1+1.15*j),.50-.05*j,(1,.95,.8)) for j in range(1,4)]
    T([(1.6,-.2,.9),(2.6,-.3,1.7),(3.3,-.3,2.6),(3.75,-.3,3.5)],[.75,.60,.52,.38]); v,f_,n=melt(M,.13,5,.55); P=[(v,f_,SKIN,0)]; seg=[None]
    for f in range(4): x=-1.75+1.17*f; z=4.1+4.4*(.92,1.06,1.0,.86)[f]; P.append(horn([(x,.05,z-.5),(x,-.05,z+.9),(x,-.55,z+1.9),(x,-1.2,z+2.4)],.43,0,10,16,.8)); P[-1]=(P[-1][0],P[-1][1],CLAW,P[-1][2]); seg.append((f,3))
    h=horn([(3.65,-.3,3.2),(4.1,-.45,4.2),(4.0,-1.1,5.0)],.34,0,10,14,.8); P.append((h[0],h[1],CLAW,h[2])); seg.append((4,2)); r=random.Random(2); tk=[]
    for i in np.random.default_rng(1).permutation(len(v)):
        q=v[i]
        if not(q[2]<-.6 or (q[1]>.55 and q[2]<3.2)) or (tk and np.min(np.sum((np.array(tk)-q)**2,1))<.22): continue
        tk.append(q); g=plume(q-n[i]*.04,np.array([q[0]*.2,.2,1.0]) if q[2]<-.6 else np.array([q[0]*.3,.3,-1.0]),n[i],r.uniform(1.3,2.2),r.uniform(.2,.32),.3); P.append((g[0],g[1],FEATH,g[2])); seg.append(None)
    o,rest=body('NightHand',P); nb=17; J=[(f,j) for f in range(4) for j in range(4)]+[(4,j) for j in range(3)]; A=np.zeros((len(rest),20)); at=0   # column 0 palm, then finger joints
    for (pv,*_),sg in zip(P,seg):
        sl=slice(at,at+len(pv)); at+=len(pv)
        if sg: A[sl,1+J.index(sg)]=1; continue
        A[sl,0]=1
        if len(pv)<len(v): continue
        for i,q in enumerate(pv):
            if q[2]>3.9 and abs(q[0])<2.6: f=int(np.clip(round((q[0]+1.75)/1.17),0,3)); x=(q[2]-4.1)/1.15; c=1; A[i,0]=0; w=[np.clip((x-j)/.5+.5,0,1) for j in range(4)]+[0]; A[i,0]=1-w[0]; [A.__setitem__((i,1+J.index((f,j))),w[j]-w[j+1]) for j in range(4)]
            elif q[0]>1.9 and q[2]>.7: x=((q[0]-2.4)*.5+(q[2]-1.2)*.87)/1.1; w=[np.clip((x-j)/.6+.5,0,1) for j in range(3)]+[0]; A[i,0]=1-w[0]; [A.__setitem__((i,1+J.index((4,j))),w[j]-w[j+1]) for j in range(3)]
    return o,rest,A,J
HAND,HR_,HA,HJ=_hand()
def claw(t,pos,R0,curl,sc=1,k=1):   # curl 0 open .. 1 closed. k: how far it has grown out of the dark
    Rs=[np.eye(3)];Os=[np.zeros(3)]
    for f,j in HJ:
        a=curl*(1.18 if f<4 else .55)*(1+.05*sin(t*2+f)); piv=np.array([-1.75+1.17*f,0,4.1]) if f<4 else np.array([2.4,-.2,1.2]); Q=np.eye(3); o=np.zeros(3)
        for q in range(j+1): r=RM('X',a) if f<4 else RM('Z',-curl*.6)@RM('Y',a); pv=piv+(np.array([0,0,1.15*q]) if f<4 else np.array([.55*q,0,.95*q])); o=o+Q@(pv-r@pv); Q=Q@r
        Rs.append(Q);Os.append(o)
    p=np.einsum('vb,bij,vj->vi',HA,np.array(Rs),HR_,optimize=True)+HA@np.array(Os); g=.35+.65*k; p[:,2]=-6.2+(p[:,2]+6.2)*g; p[:,:2]*=g; move(HAND,sc*(p@R0.T)+np.array(pos)); HAND.hide_render=False; SKIN.node_tree.nodes['heat'].inputs[1].default_value=2.4+.8*sin(t*5)
# ---- gentle beasts
def _whale():
    M=C.Mesh(); k=mat('t','' and 0 or (1,1,1)); B=lambda c,r,sc=(1,1,1):M.ball(c,r,k,'x',sc); T=lambda p,r:M.tube(p,r,k,'x',n=18)
    T([(0,-9.6,.3),(0,-8,.4),(0,-5,.5),(0,-1,.4),(0,3,.3),(0,7,.6),(0,10.5,1.0),(0,12.6,1.2)],[1.2,2.5,3.5,3.7,3.0,1.8,.85,.45]); B((0,-6,-.9),2.9,(1.05,1.5,.8)); B((0,-1,-1.2),3.0,(.95,1.7,.75))
    [T([(s*2.8,-3.6,-1.0),(s*5.4,-2.2,-1.8),(s*7.8,.4,-2.2),(s*8.8,2.2,-2.0)],[.9,.85,.6,.15]) for s in(-1,1)]; [T([(s*.2,12.4,1.2),(s*2.2,13.4,1.3),(s*4.3,15.4,1.5)],[.55,.6,.12]) for s in(-1,1)]; T([(0,3.6,3.0),(0,4.9,4.2),(0,6.0,4.3)],[.8,.45,.08]); v,f,n=melt(M,.30,8,.5)
    for i in range(len(v)):   # flippers and flukes are thin
        if abs(v[i,0])>3.6 and v[i,1]<6: v[i,2]+=(np.interp(abs(v[i,0]),[2.8,5.4,7.8,8.8],[-1.0,-1.8,-2.2,-2.0])-v[i,2])*.55
        if v[i,1]>12.6: v[i,2]+=(1.35-v[i,2])*.5
    tint=np.clip((v[:,2]+.6+.25*np.sin(v[:,0]*5)*(v[:,2]<0))/2.2,0,1); w=blend('whale_skin',(.88,.86,.80),(.07,.17,.32),.42,0,.25,.75); P=[(v,f,w,tint)]; r=random.Random(3); bk=mat('whale_eye',(.01,.01,.02),.1); br=mat('brass',(.86,.46,.16),.28,metal=.9)
    def pc(m,fn): M=C.Mesh(); fn(M); P.append((np.array([tuple(p) for p in M.v]),M.f,m,0))
    [pc(bk,lambda M,s=s:M.ball((s*2.95,-6.8,.2),.30,bk,'x',(.6,1,1))) for s in(-1,1)]; [pc(mat('whale_lid',(.80,.78,.72),.6),lambda M,s=s:M.tube([(s*2.98,-7.3,.35),(s*3.14,-6.8,.62),(s*3.10,-6.3,.35)],[.05,.12,.05],bk,'x')) for s in(-1,1)]
    [pc(mat('whale_groove',(.42,.44,.46),.8),lambda M,x=x:M.tube([(x*.55,-9.0,-1.1-.02*x*x),(x*.8,-6.5,-2.75+.10*x*x),(x*.85,-3,-3.15+.13*x*x),(x*.7,0,-2.9+.12*x*x)],[.03,.07,.07,.02],bk,'x',n=5)) for x in(-3,-2,-1,0,1,2,3)]; [pc(mat('barnacle',(.80,.76,.68),.9),lambda M,q=v[r.choice(np.where((v[:,1]<2)&(np.abs(v[:,0])<3.4))[0])]:M.ball(q,r.uniform(.10,.24),bk,'x',(1,1,.7))) for _ in range(34)]
    # a harness of lanterns: somebody lives up here
    pc(br,lambda M:M.tube([(cos(a)*3.72,-2.0,.3+sin(a)*3.72) for a in [i*2*pi/40 for i in range(41)]],.16,br,'x',n=8)); pc(br,lambda M:M.tube([(cos(a)*3.35,1.2,.35+sin(a)*3.35) for a in [i*2*pi/40 for i in range(41)]],.16,br,'x',n=8)); pc(mat('timber2',(.3,.17,.08),.85),lambda M:[M.box((0,-.4,4.25),(3.4,4.6,.35),br,'x',.1),M.box((0,-.4,5.3),(2.0,2.6,1.9),br,'x',.12)]); pc(mat('hr2',(.42,.10,.16),.7),lambda M:M.add([(-1.5,-2,6.2),(1.5,-2,6.2),(1.5,1.2,6.2),(-1.5,1.2,6.2),(0,-2,7.5),(0,1.2,7.5)],[[0,1,4],[1,2,5,4],[2,3,5],[3,0,4,5]],br,'x')); lm=mat('lampglow',(1,.7,.35),.4,emit=8); pc(lm,lambda M:[M.ball(p,.34,lm,'x') for p in((3.9,-2,.0),(-3.9,-2,.0),(3.5,1.2,0),(-3.5,1.2,0),(1.7,-2.4,4.9),(-1.7,-2.4,4.9),(0,-3.0,5.0))]); return body('SkyWhale',P)
WHALE=[_whale()]; o=WHALE[0][0].copy(); o.data=WHALE[0][0].data.copy(); bpy.context.scene.collection.objects.link(o); WHALE.append((o,WHALE[0][1]))
def whale(i,t,p,yaw,sc=1,roll=0):   # swims with a slow wave from nose to fluke
    o,v=WHALE[i]; q=v.copy(); y=v[:,1]; a=t*1.15+i*2; q[:,2]+=.9*np.sin(a-y*.16)*np.clip((y+4)/12,0,1.3)**1.5*1.6; f=np.clip((np.abs(v[:,0])-3.2)/5,0,1)*(y<6); q[:,2]+=f*2.6*np.sin(a*.9+.6)+f*.6; move(o,q); o.location=p; o.rotation_euler=(.05*sin(a),roll+.05*sin(a*.6),yaw); o.scale=(sc,)*3; o.hide_render=False
def _dove():
    M=C.Mesh(); k=mat('dove',(.90,.90,.93),.7); M.ball((0,0,0),.26,k,'x',(.8,1.5,.8)); M.ball((0,-.40,.20),.16,k,'x',(.9,1.05,1)); M.tube([(0,-.2,.05),(0,-.36,.15)],[.18,.14],k,'x'); M.add([(0,.3,.02),(-.22,.78,.0),(.0,.86,.02),(.22,.78,.0)],[[0,1,2],[0,2,3]],k,'x'); b=mat('beak',(.95,.55,.15),.5); M.add([(-.05,-.54,.2),(.05,-.54,.2),(0,-.54,.26),(0,-.70,.18)],[[0,1,3],[1,2,3],[2,0,3]],b,'x'); [M.ball((s*.12,-.46,.24),.03,mat('ink',(.01,.01,.01),.4),'x') for s in(-1,1)]; n0=len(M.v)
    for s in(-1,1):
        for r_ in range(6): x0,x1=.18+.20*r_,.42+.20*r_; M.add([(s*x0,-.20+.02*r_,.08),(s*x1,-.20+.05*r_,.08),(s*(x1+.03),.30-.03*r_*r_*.5+.05,.07),(s*x0,.32-.02*r_,.07)],[[0,1,2,3]],mat('dove_wing',(.70,.72,.80),.8) if r_>3 else k,'x',True)
    return np.array([tuple(p) for p in M.v]),M.f,[M.mats[i] for i in M.mi],n0
_dv,_df,_dm,_dn=_dove(); ND=34; M=C.Mesh(); [M.add(_dv,[_df[i] for i in range(len(_df)) if _dm[i]==m],m,'x',True) for _ in range(ND) for m in dict.fromkeys(_dm)]
def _flock():
    P=[]; ms=list(dict.fromkeys(_dm))
    for _ in range(ND): P+=[(_dv,[f for f,m in zip(_df,_dm) if m==q],q,0) for q in ms]
    return body('Doves',P)[0],len(ms)
FLOCK,_rep=_flock(); FU=np.random.default_rng(3).random((ND,8))
def doves(t,x,y,up=0,r=7,sc=1.25):   # up: seconds since something scared them. below 0 they walk and peck
    u=FU; a=u[:,0]*2*pi; R_=r*np.sqrt(.05+.95*u[:,1]); q=np.maximum(0,up-u[:,2]*.45); px=x+np.cos(a)*(R_+q*(5+4*u[:,3])); py=y+np.sin(a)*(R_+q*(4+4*u[:,4])); pz=.33+np.where(q>0,q*(6+5*u[:,5])+.6*np.sin(t*9+u[:,6]*6)*np.minimum(q,1),0); yaw=np.where(q>0,a+pi/2+np.sin(t+a)*.3,u[:,6]*9+np.sin(t*.7+u[:,7]*9)); fl=np.where(q>0,1.15*np.sin(t*24+u[:,6]*9),-1.35); pk=np.where(q>0,-.45,np.maximum(0,np.sin(t*3.1+u[:,7]*20))**3*.8)
    out=[]; cl=bpy.context.scene.camera.location; sz=sc*np.clip((np.sqrt((px-cl.x)**2+(py-cl.y)**2+(pz-cl.z)**2)-6)/5,0,1)   # none in the lens
    for i in range(ND):
        v=_dv.copy(); w=v[_dn:]; X=np.abs(w[:,0]); s=np.sign(w[:,0]); an=fl[i]*(1 if q[i]>0 else 1); w[:,0]=s*(.18+(X-.18)*cos(an)); w[:,2]+=(X-.18)*sin(an)
        if q[i]<=0: w[:,1]=w[:,1]*.8+(X-.18)*.35; w[:,0]=s*(.20+(X-.18)*.05); w[:,2]=.12-(X-.18)*.10
        v=v@RM('X',pk[i]).T@RM('Z',yaw[i]).T*sz[i]+np.array([px[i],py[i],pz[i]]); out+=[v]*_rep
    move(FLOCK,np.concatenate(out)); FLOCK.hide_render=False
def cat(name,col,belly):   # sits, tail round its paws. static: only the tail tip and ears would move at this size
    M=C.Mesh(); k=mat('t'+name,col); B=lambda c,r,sc=(1,1,1):M.ball(c,r,k,'x',sc); B((0,.15,.62),.52,(.85,.95,1.15)); B((0,-.12,1.05),.38,(.85,.8,1)); B((0,-.28,1.62),.36,(1,.92,.88)); B((0,-.56,1.52),.16,(1.1,.8,.7)); [M.tube([(s*.18,-.30,1.0),(s*.17,-.40,.45),(s*.17,-.46,.08)],[.15,.12,.13],k,'x',n=10) for s in(-1,1)]; [B((s*.36,.10,.34),.32,(.7,1.2,1)) for s in(-1,1)]; [M.tube([(s*.20,-.24,1.86),(s*.25,-.24,2.18)],[.15,.02],k,'x',n=8) for s in(-1,1)]; M.tube([(0,.55,.25),(.5,.6,.12),(.72,.1,.11),(.45,-.45,.11),(.1,-.62,.12)],[.13,.13,.12,.11,.08],k,'x',n=8); v,f,_=melt(M,.055,4,.4)
    P=[(v,f,blend('cat_'+name,col,belly,.8,0,.45,.7),np.clip(.5+(-v[:,1]-.30)*1.4*(np.abs(v[:,0])<.2),0,1))]; M=C.Mesh(); e=mat('cateye',(.55,.9,.25),.2,emit=.6); ink=mat('ink',(.01,.01,.01),.4)
    for m,fn in((e,lambda M:[M.ball((s*.15,-.57,1.68),.075,e,'x',(1,.6,1)) for s in(-1,1)]),(ink,lambda M:[M.ball((s*.15,-.615,1.68),.035,e,'x',(.5,.6,1.7)) for s in(-1,1)]),(mat('catnose',(.9,.45,.45),.5),lambda M:M.ball((0,-.70,1.57),.035,e,'x'))): M=C.Mesh(); fn(M); P.append((np.array([tuple(p) for p in M.v]),M.f,m,0))
    return body(name,P)[0]
ALLB=[*NIGHT,HAND,*[w[0] for w in WHALE],FLOCK]
for o in ALLB: o.hide_render=True
