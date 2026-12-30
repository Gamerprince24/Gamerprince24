"""What New Year's Eve is made of. Fireworks are not sprites: every star is flown (drag, gravity, wind) and drags its own burning trail, all of it added up like light. Also paper lanterns, a crowd, confetti, smoke, sparklers."""
from stage import *
from stage import _v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing
from world4 import nodesmat
import stage
def additive(name,fn):   # fn -> (colour vector, strength): light on top of light, order does not matter
    m=bpy.data.materials.new(name); m.use_nodes=True; X.nt=n=m.node_tree; n.nodes.clear(); c,e=fn(); o=n.nodes.new('ShaderNodeOutputMaterial'); em=n.nodes.new('ShaderNodeEmission'); tr=n.nodes.new('ShaderNodeBsdfTransparent'); ad=n.nodes.new('ShaderNodeAddShader'); X.link(c,em.inputs[0]); X.link(e,em.inputs[1]); n.links.new(em.outputs[0],ad.inputs[0]); n.links.new(tr.outputs[0],ad.inputs[1]); n.links.new(ad.outputs[0],o.inputs[0]); m.surface_render_method='BLENDED'; return m
def _vec(n): m=X.nt.nodes.new('ShaderNodeAttribute'); m.attribute_name=n; return X(m.outputs['Vector'])
def pxu(p): d=np.linalg.norm(np.asarray(p,float)-np.array(cam.location),axis=-1); return cam.data.lens/36*1920/np.maximum(d,.5)   # pixels per unit at p
rnd=lambda s,*sh: np.random.default_rng(s).random(sh)
def sphere(n,s): i=np.arange(n)+.5; q=np.random.default_rng(s); z=1-2*i/n; a=i*2.39996+q.random()*6; r=np.sqrt(1-z*z); d=np.stack([np.cos(a)*r,np.sin(a)*r,z],1)+q.normal(size=(n,3))*.06; return d/np.linalg.norm(d,axis=1,keepdims=True)
def starline(n,k=.42): P_=np.array([((1 if i%2==0 else k)*cos(pi/2+i*pi/5),(1 if i%2==0 else k)*sin(pi/2+i*pi/5)) for i in range(11)]); u=np.linspace(0,10,n,endpoint=False); i=u.astype(int); f=(u-i)[:,None]; q=P_[i]*(1-f)+P_[i+1]*f; return np.stack([q[:,0],0*u,q[:,1]],1)
def heartline(n): a=np.linspace(0,2*pi,n,endpoint=False); return np.stack([np.sin(a)**3,0*a,(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a))/16+.1],1)
def textpts(s,n):
    from PIL import Image,ImageDraw,ImageFont; f=ImageFont.truetype(D+'/../film/Lilita.ttf',200); I=Image.new('L',(700,260)); ImageDraw.Draw(I).text((350,130),s,fill=255,font=f,anchor='mm'); a=np.array(I)>128; ys,xs=np.nonzero(a); q=np.random.default_rng(5); P_=np.stack([xs,ys],1).astype(float); out=[P_[q.integers(len(P_))]]; d=np.full(len(P_),1e9)
    for _ in range(n-1): d=np.minimum(d,((P_-out[-1])**2).sum(1)); out.append(P_[d.argmax()])   # evenly spread over the letters
    o=np.array(out); return np.stack([(o[:,0]-350)/200,0*o[:,0],(130-o[:,1])/200],1)
GOLD_,EMB=(1,.62,.20),(1,.26,.045); COL=dict(gold=((1,.56,.085),(1,.27,.020)),amber=((1,.34,.03),(1,.11,.008)),blue=((.05,.24,1),(.02,.06,1)),silver=((.62,.78,1),(.24,.40,1)),pink=((1,.10,.38),(1,.02,.16)),violet=((.42,.10,1),(.18,.02,1)),red=((1,.05,.03),(1,.02,.01)),green=((.08,1,.20),(.02,.55,.08)),aqua=((.05,.85,.80),(.02,.30,.85)),white=((1,.88,.66),(1,.62,.28)),sign=((1,.80,.36),(1,.66,.18)))
#            n    trail life  drag grav width glitter
KIND=dict(peony=(150,.20,1.9,2.6,9,1.35,0),chrys=(170,.62,2.4,2.3,10,1.15,.25),willow=(150,1.25,4.2,1.7,11,1.0,.8),palm=(16,.80,2.4,1.9,13,2.6,.5),star=(130,.30,2.7,2.4,5,1.7,.15),ring=(64,.24,2.1,2.5,8,1.5,0),crackle=(150,.16,2.6,2.6,9,1.0,1.),heart=(80,.22,2.5,2.4,4,1.7,0),text=(900,.05,6.6,3.4,.35,2.5,.10),mini=(26,.20,.9,3.4,7,1.1,.4))
class Fire:
    M_=9; W=1.0
    def __init__(s,name='Fire7',K=5200):
        s.K=K; m=s.M_; f=[[a*m*2+2*i,a*m*2+2*i+1,a*m*2+2*i+3,a*m*2+2*i+2] for a in range(K) for i in range(m-1)]
        def fn(): x,y,z=_attr('uv'); return _vec('c'),(1-x.abs()**1.7)*_val('e',1.)
        s.m=additive(name,fn); M=C.Mesh(); M.v=[V((0,0,0))]*(K*m*2); M.f=f; M.mats=[s.m]; M.mi=[0]*len(f); M.sm=[False]*len(f); s.o=fxo(M,name); attr(s.o,'uv',np.stack([np.tile([-1.,1.],K*m),np.tile(np.repeat(np.linspace(0,1,m),2),K),np.zeros(K*m*2)],1)); attr(s.o,'c',np.zeros((K*m*2,3))); s.q=[]; s.last=0
        s.r=s.o.copy(); SC.collection.objects.link(s.r); s.r.name=name+'_mirror'; s.r.scale=(1,1,-1); s.r.location=(0,0,2*-1.6); s.r.hide_render=True; FX.append(s.r); s.cache={}
    def add(s,p,w,c): s.q.append((p,np.broadcast_to(w,p.shape[:2]),c))   # p (n,m,3), w in pixels, c (n,m,3) light
    def draw(s,mirror=False):
        m=s.M_; K=s.K; co=np.zeros((K,m,2,3),np.float32); cc=np.zeros((K,m,2,3),np.float32); n=0
        for p,w,c in s.q:
            k=min(len(p),K-n)
            if k<=0: break
            p=p[:k]; g=np.gradient(p,axis=1); g[(np.abs(g).sum(2)<1e-6)]=(0,0,1e-3); v=np.array(cam.location)[None,None]-p; d=np.cross(g,v); d/=np.linalg.norm(d,axis=2,keepdims=True)+1e-9; d*=(w[:k]*s.W/pxu(p))[...,None]; co[n:n+k]=np.stack([p-d,p+d],2); cc[n:n+k]=c[:k][:,:,None]; n+=k
        s.o.data.vertices.foreach_set('co',co.ravel()); s.o.data.attributes['c'].data.foreach_set('vector',cc.ravel()); s.o.data.update(); s.o.hide_render=n==0; s.r.hide_render=not mirror or n==0; s.q=[]; s.n=n
    def dirs(s,kind,n,seed):
        k=(kind,n,seed)
        if k not in s.cache:
            if kind in('star','heart','text'): d={'star':lambda:np.concatenate([starline(int(n*.66)),starline(n-int(n*.66))*.52]),'heart':lambda:heartline(n),'text':lambda:textpts('2027',n)}[kind](); d=d+np.random.default_rng(seed).normal(size=d.shape)*.012*(kind!='text')
            elif kind=='ring': a=np.linspace(0,2*pi,n,endpoint=False); q=RX(.5+seed%5*.25)@RZ(seed); d=np.array([tuple(q@V((cos(b),sin(b),0))) for b in a])
            elif kind=='palm': a=np.arange(n)*2*pi/n; e=np.where(np.arange(n)%2,.35,.85); d=np.stack([np.cos(a)*np.cos(e),np.sin(a)*np.cos(e),np.sin(e)],1)
            else: d=sphere(n,seed)
            s.cache[k]=(d,np.random.default_rng(seed+99).random((n,4)))
        return s.cache[k]
    def shell(s,t,t0,c,kind='chrys',R_=40,col='gold',col2=None,seed=1,e=1.,launch=1.25,n=None,frm=None,core=None):
        """one shell: a rising comet, then the flower. t0: the moment it opens. returns how much light it throws on the world"""
        q=t-t0; m=s.M_; N,L,life,k,g,w,gl=KIND[kind]; N=n or N; c=np.asarray(c,float); C1=np.array(COL[col][0]); C2=np.array(COL[col2 or col][1]); R=np.random.default_rng(seed)
        if launch and -launch<q<.05:   # up it goes, whistling
            a=np.array(frm if frm else (c[0]*.55+R.uniform(-8,8),c[1]-R.uniform(0,10),4.)); f=lambda x:1-(1-np.clip(x,0,1))**1.9; x=f((q+launch)/launch-np.linspace(0,.16,m)); p=a+(c-a)*x[:,None]; p[:,0]+=np.sin(x*15+seed)*.25; b=np.linspace(1,0,m)**1.2; s.add(p[None],1.9*(.4+.6*b)[None],(np.array((1,.72,.40))*b[:,None]*3.2*e)[None]); z=R.random((14,3)); x2=f((q+launch)/launch-z[:,0]*.22); p2=a+(c-a)*x2[:,None]+(z-.5)*np.array([1.6,1.6,0])-np.array([0,0,1])*(z[:,1:2]*2.2); s.add(p2[:,None]+np.array([0,0,1.])*np.linspace(0,-.8,m)[None,:,None],.9,np.broadcast_to(np.array((1,.5,.16))*1.4*e*((1-z[:,0])*(np.sin(t*50+z[:,1]*60)>-.2))[:,None,None],(14,m,3)))
        if not 0<=q<life*1.25: return np.zeros(3)
        d,r=s.dirs(kind,N,seed); sp=R_*k*(1 if kind in('star','ring','heart','text') else (.80+.28*r[:,0])[:,None]); lf=life*(.78+.34*r[:,1]); tau=np.clip(q-np.linspace(0,min(L,.75*q+.02),m)[None]*(1+.0*r[:,:1]),0,None); ek=(1-np.exp(-k*tau))/k
        p=c+(d*sp)[:,None]*ek[...,None]; p[...,2]-=g*(tau-ek)/k; p[...,0]+=.55*tau**1.5*.6; u=np.clip(q/lf,0,1)[:,None]; b=np.linspace(1,0,m)[None]**(1.0 if L>.5 else 1.5); A=(1-np.clip((u-.52)/.48,0,1)**1.5)*(1+2.4*np.exp(-q*7))
        if kind=='text': p[...,2]+=np.linspace(.75,-.75,m); b=np.ones((1,m))*.8   # the numbers hang there: each star stays a spark, not a point
        if gl: h=np.sin((r[:,2:3]*50+np.arange(m)[None]*7.3+np.floor(t*22)*(3.1+r[:,3:4])*2.7)*12.9)*.5+.5; A=A*(1-gl*np.clip(u*1.6-.1,0,1)+gl*np.clip(u*1.6-.1,0,1)*(h>.52)*2.0)
        hot=np.exp(-q*(3.2 if kind!='willow' else 1.8))[...,None] if 0 else np.exp(-q*3.0); mixk=np.clip(u*1.25-.05,0,1)[...,None]*(1-.0*b[...,None]); col_=C1*(1-mixk)+C2*mixk; col_=col_*(1-.6*hot)+np.array((1,.93,.80))*.6*hot; col_=np.broadcast_to(col_,(N,m,3))*(.35+.65*b[...,None]); s.add(p,w*(.55+.75*b)*(1-.35*u),col_*(b*A)[...,None]*3.0*e)
        if kind=='crackle' and u.max()>.5: z=(np.floor(t*30)+r[:,2]*97)*7.77; on=(np.sin(z*3.3)>.72); o=p[on,:1]; s.add(o+np.linspace(-.35,.35,m)[None,:,None]*np.array([1,0,.4]),2.4,np.broadcast_to(np.array((1,.95,.85))*5*e,(on.sum(),m,3))) if on.any() else None
        G.add(c,R_*(.55+.9*(1-np.exp(-q*4))),(C1*.6+.4*np.array(GOLD_))*e*(1.1*np.exp(-q*5)+.10*max(0,1-q/life))); q<.16 and G.add(c,R_*.30,np.array((1,.95,.85))*3.0*e*(1-q/.16)); q>.35 and SMK.puff(c,R_,q,(C1+C2)*.5*e*max(0,1-q/life),seed)
        core and s.shell(t,t0+.02,c,'peony',R_*.45,core,None,seed+7,e,0,60); return C1*e*(R_/40)**1.3*(1.6*math.exp(-q*3.4)+.42*max(0,1-q/life))
    def fount(s,t,p,h=7,col='gold',k=1.,n=90,spread=.22,seed=3):   # a fountain of sparks standing on the ground
        r=rnd(seed,n,5); f=(r[:,0]+t*(.85+.3*r[:,1]))%1; T_=.62*math.sqrt(h/3.0); a=r[:,2]*2*pi; th=spread*(.2+r[:,3]); v0=2*h/T_*(.72+.36*r[:,4]); d=np.stack([np.cos(a)*np.sin(th),np.sin(a)*np.sin(th),np.cos(th)],1)*v0[:,None]; tau=np.clip((f*T_*1.35)[:,None]-np.linspace(0,.10,s.M_)[None],0,None); q=np.asarray(p,float)+d[:,None]*tau[...,None]; q[...,2]-=h/T_**2*tau**2; b=np.linspace(1,0,s.M_)[None]; s.add(q,1.25,np.array(COL[col][0])*(b*(1-f[:,None])**.7)[...,None]*3.0*k); G.add((p[0],p[1],p[2]+h*.35),h*.55,np.array(COL[col][0])*.28*k)
    def spark(s,t,p,R_=.9,n=26,seed=1,k=1.):   # a sparkler in somebody's hand
        i=math.floor(t*26); r=rnd(seed*991+i,n,4); a=r[:,0]*2*pi; z=r[:,1]*2-1; q=np.sqrt(1-z*z); d=np.stack([np.cos(a)*q,np.sin(a)*q,z],1); L=R_*(.35+.65*r[:,2]); u=np.linspace(1,.15,s.M_)[None,:,None]; s.add(np.asarray(p,float)+d[:,None]*L[:,None,None]*u,1.15,np.broadcast_to(np.array((1,.80,.46))*2.8*k,(n,s.M_,3))*np.linspace(.6,1,s.M_)[None,:,None]); G.add(p,R_*1.5,np.array((1,.66,.28))*.55*k)
class Glow:   # soft balls of light in the air
    def __init__(s,name,N,smoke=False):
        s.N=N
        def fn():
            x,y,z=_attr('uv'); r=(x*x+y*y)**.5; k=(1-r).op('MAXIMUM',0)**(1.6 if smoke else 2.6)
            if smoke: k=k*(_noise(_v(x*1.3+z*13,y*1.3+z*7,_val('t')*.12+z*3),1.9,4,.7).step(.36,.72))
            return _vec('c'),k
        s.m=additive(name,fn); M=C.Mesh(); M.v=[V((0,0,0))]*(N*4); M.f=[[4*i,4*i+1,4*i+2,4*i+3] for i in range(N)]; M.mats=[s.m]; M.mi=[0]*N; M.sm=[False]*N; s.o=fxo(M,name); r=np.random.default_rng(N).random(N); attr(s.o,'uv',np.stack([np.tile([-1.,1,1,-1],N),np.tile([-1.,-1,1,1],N),np.repeat(r,4)],1)); attr(s.o,'c',np.zeros((N*4,3))); s.q=[]
    def add(s,p,r,c): s.q.append((p,r,c))
    def puff(s,c,R_,q,col,seed):   # what stays in the air after the flower is gone, lit by the next one
        z=rnd(seed,5,3)-.5; [s.add(np.asarray(c)+z[i]*R_*1.2+np.array([q*1.6,0,-q*1.1]),R_*(.42+.16*q),np.asarray(col)*.050*min(1,(q-.35)*2)) for i in range(5)]
    def draw(s,t=0):
        n=min(s.N,len(s.q)); co=np.zeros((s.N,4,3),np.float32); cc=np.zeros((s.N,4,3),np.float32)
        if n:
            p=np.array([q[0] for q in s.q[:n]],float); r=np.array([q[1] for q in s.q[:n]],float); m=np.array(cam.matrix_world.to_3x3()); x,y=m[:,0],m[:,1]; k=np.array([[-1,-1],[1,-1],[1,1],[-1,1]],float); co[:n]=p[:,None]+r[:,None,None]*(k[None,:,:1]*x+k[None,:,1:]*y); cc[:n]=np.array([q[2] for q in s.q[:n]],float)[:,None]
        s.o.data.vertices.foreach_set('co',co.ravel()); s.o.data.attributes['c'].data.foreach_set('vector',cc.ravel()); s.o.data.update(); s.o.hide_render=n==0; s.m.node_tree.nodes.get('t') and setm(s.m,t=t); s.q=[]
G=Glow('Glow7',520); SMK=Glow('Smoke7',260,True); F=Fire()
def paint(t,mirror=False): F.draw(mirror); G.draw(t); SMK.draw(t)   # last thing in every shot, once the camera stands
class Lanterns:   # thin paper, one flame. each has its own second of leaving, its own way of swaying
    def __init__(s,N=2600):
        s.N=N; n=8; pr=[(.30,-.62),(.44,-.30),(.52,.16),(.40,.50),(.14,.64)]; a=np.arange(n)*2*pi/n; b=np.array([(np.cos(q)*r,np.sin(q)*r,z) for r,z in pr for q in a]); f=[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(4) for i in range(n)]; s.b=b; k=len(b); s.k=k; r=np.random.default_rng(7); s.r=r.random((N,8))
        def fn(): c=_vec('c'); return c,None,_val('e',1.25)
        s.m=nodesmat('w7_skylamp',fn,.8); M=C.Mesh(); M.v=[V((0,0,0))]*(N*k); M.f=[[q+i*k for q in g] for i in range(N) for g in f]; M.mats=[s.m]; M.mi=[0]*len(M.f); M.sm=[True]*len(M.f); s.o=fxo(M,'SkyLamps'); h=np.repeat(np.array([1.25,1.0,.62,.42,.34]),n); c0=np.where(s.r[:,:1]<.72,np.array([[1,.27,.030]]),np.where(s.r[:,:1]<.9,np.array([[1,.40,.09]]),np.array([[1,.16,.035]]))); attr(s.o,'c',(c0[:,None]*h[None,:,None]*np.array([1,1,1])).reshape(-1,3)); s.m2=s.o.copy(); SC.collection.objects.link(s.m2); s.m2.name='SkyLamps_mirror'; s.m2.scale=(1,1,-1); s.m2.location=(0,0,-3.2); s.m2.hide_render=True; FX.append(s.m2)
        x=(r.random(N)-.5); y=r.random(N); g=r.random(N); s.p0=np.stack([np.where(g<.05,x*46,np.where(g<.09,x*11,x*290)),np.where(g<.05,-20+y*50,np.where(g<.09,-98+y*68,-98+y*200)),np.where(g<.09,5.,9.)],1); s.p0[g>.93]=np.stack([x[g>.93]*170,-133+y[g>.93]*30,0*x[g>.93]+1],1)
    def set(s,t,t0,n=None,spread=5.,size=1.5,mirror=False,rise=5.2,extra=None):   # t0: when the first leave
        n=n or s.N; r=s.r[:n]; q=t-t0-r[:,1]**1.4*spread; on=q>0; q=np.maximum(q,0); z=rise*(.62+.75*r[:,2]); p=s.p0[:n].copy(); p[:,2]+=z*(q-(1-np.exp(-1.2*q))/1.2*.75); p[:,0]+=np.sin(q*.5+r[:,3]*20)*1.4+q*.55*(r[:,4]-.25); p[:,1]+=np.cos(q*.43+r[:,5]*20)*1.2-q*.35*r[:,6]
        if extra is not None: p[:len(extra)]=extra; on[:len(extra)]=True
        h=size*(.72+.55*r[:,7])*on*np.minimum(1,q*2+.0 if extra is None else 1); a=.10*np.sin(q*1.1+r[:,3]*9); w=s.b[None]*h[:,None,None]; w=w+np.stack([w[...,2]*a[:,None],w[...,2]*a[:,None]*.6,0*w[...,2]],2); fl=1+.05*np.sin(t*13+r[:,4]*40); o=np.zeros((s.N,s.k,3)); o[:n]=w*np.stack([fl,fl,1+0*fl],1)[:,None]+p[:,None]; s.o.data.vertices.foreach_set('co',o.ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False; s.m2.hide_render=not mirror
class Crowd:   # everybody who is too far away for a face of their own, and still nobody stands still
    PT=[((0,0,3),(2,1,2),0),((0,0,4.62),(1.24,1.24,1.2),1),((-1.5,0,3),(.98,.98,2),2),((1.5,0,3),(.98,.98,2),2),((-.5,0,1),(.98,.98,2),3),((.5,0,1),(.98,.98,2),3),((0,.08,5.12),(1.40,1.36,.44),4),((0,.42,4.75),(1.40,.62,.9),4),((0,0,3.92),(1.75,1.35,.36),5),((0,0,1.75),(2.2,1.3,.9),0),((-.27,-.63,4.70),(.17,.03,.24),6),((.27,-.63,4.70),(.17,.03,.24),6),((0,-.63,4.36),(.36,.03,.13),7),((-1.5,0,1.86),(.90,.90,.32),1),((1.5,0,1.86),(.90,.90,.32),1)]
    def __init__(s,spots,seed=1,name='Crowd7'):   # spots: (x,y,yaw,z)
        s.p=np.array(spots,float); N=s.N=len(spots); q=np.random.default_rng(seed); cb=np.array([(x,y,z) for z in(-.5,.5) for x,y in((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))]); fq=[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]; s.b=np.array([cb*np.array(d)+np.array(c) for c,d,_ in s.PT]); P_=len(s.PT); s.P_=P_
        co=np.array([(.52,.06,.05),(.08,.20,.42),(.78,.48,.10),(.10,.30,.16),(.74,.70,.62),(.36,.10,.32),(.10,.34,.40),(.70,.30,.08),(.10,.10,.13),(.44,.30,.18),(.80,.28,.36),(.14,.42,.66)]); sk=np.array([(.88,.64,.52),(.72,.46,.32),(.46,.27,.17),(.27,.15,.10)]); hr=np.array([(.03,.02,.018),(.14,.06,.03),(.40,.20,.07),(.72,.50,.22),(.66,.64,.62),(.62,.08,.06),(.14,.30,.60)]); pt=np.array([(.06,.06,.08),(.14,.10,.08),(.08,.12,.22),(.22,.16,.11)]); sc=np.array([(.94,.80,.46),(.80,.08,.08),(.90,.88,.82),(.14,.30,.58),(.90,.44,.12)])
        a=co[q.integers(len(co),size=N)]; b=sk[q.integers(4,size=N)]; pal=np.stack([a,b,a*.86,pt[q.integers(4,size=N)],hr[q.integers(len(hr),size=N)],sc[q.integers(5,size=N)],np.full((N,3),.02),np.tile((.42,.08,.07),(N,1))],1); c=np.stack([pal[:,k] for *_,k in s.PT],1); s.sc=np.where(q.random(N)<.22,q.uniform(.56,.70,N),q.uniform(.88,1.06,N)); s.r=q.random((N,6))
        def fn(): return _vec('c'),None,None
        m=bpy.data.materials.get('w7_crowd') or nodesmat('w7_crowd',fn,.85); M=C.Mesh(); M.v=[V((0,0,0))]*(N*P_*8); M.f=[[i*8+k for k in g] for i in range(N*P_) for g in fq]; M.mats=[m]; M.mi=[0]*len(M.f); M.sm=[False]*len(M.f); s.o=fxo(M,name); attr(s.o,'c',np.repeat(c.reshape(-1,3),8,0))
    def set(s,t,joy=0.,pos=None,yaw=None,step=None,wave=.3):   # joy 0: chatting, 1: jumping with both arms up. step: phase of the walk (N,)
        N=s.N; r=s.r; p=s.p if pos is None else pos; y=s.p[:,2] if yaw is None else yaw; ph=t*(5.5+2*r[:,0])+r[:,1]*6.28; j=np.clip(joy*1.25-r[:,2]*.25,0,1); up=(np.sin(t*(.6+r[:,3])+r[:,4]*6.28)>1-2*wave).astype(float)*(1-j); aL=j*(2.75+.22*np.sin(ph*2))+(1-j)*(.25+.25*np.sin(t*1.7+r[:,1]*9)); aR=j*(2.75-.22*np.sin(ph*2+1))+(1-j)*(up*(2.6+.35*np.sin(ph*1.6))+(1-up)*(.3+.3*np.sin(t*1.3+r[:,2]*9))); lL=.22*j*np.maximum(0,np.sin(ph)); lR=-lL*.6
        if step is not None: k=np.sin(step); aL,aR,lL,lR=-.5*k,.5*k,.55*k,-.55*k
        o=np.repeat(s.b[None],N,0)
        def rot(i,a,z):   # swing part i about a horizontal axis at height z
            c_,s_=np.cos(a)[:,None],np.sin(a)[:,None]; Y=o[:,i,:,1].copy(); Z=o[:,i,:,2]-z; o[:,i,:,1]=Y*c_-Z*-s_*1.0; o[:,i,:,2]=z-Y*s_*1.0+Z*c_
        for i,a,z in((2,aR,3.75),(3,aL,3.75),(13,aR,3.75),(14,aL,3.75),(4,lR,2.),(5,lL,2.)): rot(i,a,z)
        tw=.10*np.sin(t*1.1+r[:,5]*6.28)*(1-j); hz=y+tw; c_,s_=np.cos(hz)[:,None,None],np.sin(hz)[:,None,None]; z=o*s.sc[:,None,None,None]; q=np.empty_like(z); q[...,0]=z[...,0]*c_-z[...,1]*s_; q[...,1]=z[...,0]*s_+z[...,1]*c_; q[...,2]=z[...,2]+(j*.95*np.maximum(0,np.sin(ph))+(.06*np.abs(np.cos(step)) if step is not None else 0))[:,None,None]; q+=np.stack([p[:,0],p[:,1],p[:,3] if p.shape[1]>3 else 0*p[:,0]],1)[:,None,None]; s.o.data.vertices.foreach_set('co',q.ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False
class Confetti:
    def __init__(s,N=700):
        s.N=N; q=np.random.default_rng(3); s.r=q.random((N,8))
        def fn(): return _vec('c'),None,_val('e',.35)
        m=nodesmat('w7_confetti',fn,.45); M=C.Mesh(); M.v=[V((0,0,0))]*(N*4); M.f=[[4*i,4*i+1,4*i+2,4*i+3] for i in range(N)]; M.mats=[m]; M.mi=[0]*N; M.sm=[False]*N; s.o=fxo(M,'Confetti7'); c=np.array([(1,.66,.14),(.90,.10,.08),(.96,.92,.84),(.14,.42,.90),(.95,.36,.60),(1,.80,.34)])[q.integers(6,size=N)]; attr(s.o,'c',np.repeat(c,4,0))
    def set(s,t,c,r=9,h=14,size=.16,k=1.,sp=2.2):   # drifting down through a box round c
        u=s.r; n=int(s.N*min(1,k)); z=(u[:,0]*h-t*sp*(.6+.7*u[:,1]))%h; p=np.stack([c[0]+(u[:,2]*2-1)*r+np.sin(t*1.7+u[:,3]*9)*.5,c[1]+(u[:,4]*2-1)*r+np.cos(t*1.4+u[:,3]*7)*.4,c[2]+z],1); a=t*(3+4*u[:,5])+u[:,6]*6; b=t*(2+3*u[:,6])+u[:,7]*6; x=np.stack([np.cos(a),np.sin(a),0*a],1); y=np.stack([-np.sin(a)*np.cos(b),np.cos(a)*np.cos(b),np.sin(b)],1); d=np.linalg.norm(p-np.array(cam.location),axis=1); w=size*(.6+.8*u[:,7])*np.clip((d-3)/3,0,1)*(np.arange(s.N)<n); o=np.stack([p-x*w[:,None]-y*w[:,None]*.6,p+x*w[:,None]-y*w[:,None]*.6,p+x*w[:,None]+y*w[:,None]*.6,p-x*w[:,None]+y*w[:,None]*.6],1); s.o.data.vertices.foreach_set('co',o.ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False
