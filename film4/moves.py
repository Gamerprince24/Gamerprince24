"""How they fight. Key poses, the timing between them, and the marks a blow leaves on the picture."""
from stage import *
import cast4 as K
def B(t=(0,0,0),h=(0,0,0),l=(0,.06,0),r=(0,.06,0),el=.15,er=.15,a=(0,0),b=(0,0),ka=0,kb=0,z=0): return np.array([*t,*h,*l,*r,el,er,*a,*b,ka,kb,z],float)   # a: left leg, b: right leg
PO=dict(
stand=B(t=(-.03,0,0),l=(.05,.12,0),r=(.05,.12,0),el=.25,er=.25,a=(0,.06),b=(0,.06)),
guard=B(t=(.14,0,.35),h=(-.04,0,-.3),l=(1.25,.02,-.15),r=(.75,.10,0),el=1.35,er=1.8,a=(.42,.08),b=(-.38,.12),ka=.45,kb=.40,z=-.20),
wind=B(t=(.02,0,-.85),h=(0,0,.75),l=(1.35,.10,0),r=(-.95,.30,0),el=.5,er=1.9,a=(.45,.05),b=(-.40,.1),ka=.45,kb=.5,z=-.30),
punch=B(t=(.30,0,.95),h=(-.12,0,-.85),l=(-.55,.25,0),r=(1.62,-.05,.0),el=1.7,er=.0,a=(.75,.05),b=(-.70,.05),ka=.65,kb=.12,z=-.42),
windl=B(t=(.02,0,.85),h=(0,0,-.75),r=(1.35,.10,0),l=(-.95,.30,0),er=.5,el=1.9,b=(.45,.05),a=(-.40,.1),kb=.45,ka=.5,z=-.30),
hook=B(t=(.22,.10,-1.05),h=(-.05,0,.9),r=(-.45,.25,0),l=(1.55,.10,-.35),er=1.7,el=.65,b=(.65,.05),a=(-.55,.05),kb=.6,ka=.2,z=-.38),
upper=B(t=(-.32,0,.65),h=(-.35,0,-.4),l=(-.4,.3,0),r=(2.55,.05,0),el=1.5,er=.55,a=(.35,.05),b=(-.35,.05),ka=.1,kb=.1,z=.02),
duck=B(t=(.75,.10,.3),h=(-.55,0,-.2),l=(1.3,.0,-.2),r=(1.1,.0,.2),el=1.9,er=1.9,a=(1.15,.15),b=(.55,.2),ka=1.75,kb=1.6,z=-.85),
block=B(t=(.20,0,.1),h=(.22,0,0),l=(1.45,-.30,-.25),r=(1.55,-.30,.25),el=1.35,er=1.35,a=(.55,.1),b=(-.55,.1),ka=.65,kb=.35,z=-.34),
blockup=B(t=(-.10,0,0),h=(-.25,0,0),l=(2.55,-.20,-.2),r=(2.55,-.20,.2),el=.85,er=.85,a=(.55,.15),b=(-.45,.15),ka=.95,kb=.8,z=-.50),
hurt=B(t=(-.45,0,.25),h=(-.45,.1,.2),l=(1.0,.55,0),r=(1.25,.45,0),el=.55,er=.4,a=(.55,.1),b=(.15,.15),ka=.25,kb=.55,z=-.05),
gut=B(t=(.75,0,0),h=(.35,0,0),l=(1.35,.15,0),r=(1.45,.15,0),el=.25,er=.2,a=(.55,.05),b=(.65,.1),ka=.35,kb=.25,z=.05),
fly=B(t=(.35,0,.1),h=(.25,0,0),l=(1.55,.25,0),r=(1.70,.20,0),el=.20,er=.1,a=(1.0,.08),b=(.80,.12),ka=.25,kb=.45),
limp=B(t=(-.12,0,.1),h=(-.35,0,.3),l=(.25,1.05,0),r=(.15,1.20,0),el=.35,er=.2,a=(.15,.18),b=(-.05,.22),ka=.25,kb=.1),
kneel=B(t=(.42,0,.1),h=(.35,0,0),l=(.95,.10,0),r=(.55,.12,0),el=.55,er=.25,a=(1.50,.05),b=(-.05,.05),ka=1.55,kb=1.60,z=-1.02),
kneelup=B(t=(.10,0,0),h=(-.05,0,0),l=(.55,.10,0),r=(.30,.10,0),el=.45,er=.25,a=(1.50,.05),b=(-.05,.05),ka=1.55,kb=1.60,z=-1.02),
crouch=B(t=(.62,0,0),h=(-.40,0,0),l=(-.75,.25,0),r=(-.75,.25,0),el=.5,er=.5,a=(1.25,.12),b=(.35,.12),ka=1.75,kb=1.45,z=-.80),
land=B(t=(.70,0,.25),h=(-.35,0,-.2),l=(-.6,.7,0),r=(1.35,.1,0),el=.3,er=.1,a=(1.45,.30),b=(.55,.30),ka=1.95,kb=1.55,z=-1.02),
up=B(t=(-.22,0,0),h=(-.25,0,0),l=(2.95,.05,0),r=(2.95,.05,0),el=.45,er=.45,a=(-.25,.1),b=(.35,.1),ka=.8,kb=1.0),
smash=B(t=(.70,0,0),h=(-.25,0,0),l=(1.05,-.10,0),r=(1.05,-.10,0),el=.1,er=.1,a=(.85,.12),b=(-.45,.12),ka=1.0,kb=.7,z=-.55),
chamber=B(t=(-.12,-.10,.75),h=(0,0,-.65),l=(1.0,.25,0),r=(-.35,.5,0),el=1.4,er=1.0,a=(-.08,0),b=(1.45,.35),ka=.15,kb=1.75,z=-.05),
kick=B(t=(-.45,-.18,.95),h=(.15,0,-.8),l=(.35,.70,0),r=(-.75,.55,0),el=.9,er=.4,a=(-.20,-.05),b=(1.72,.20),ka=.10,kb=.0,z=-.02),
heel=B(t=(-.25,0,.2),h=(.35,0,0),l=(.6,.9,0),r=(-.3,.95,0),el=.5,er=.5,a=(-.25,.05),b=(2.45,.05),ka=.9,kb=.05),
heeld=B(t=(.45,0,.2),h=(.25,0,0),l=(-.5,.8,0),r=(-.6,.8,0),el=.4,er=.4,a=(-.35,.05),b=(.75,.05),ka=1.1,kb=.0),
cast=B(t=(.05,0,.45),h=(0,0,-.4),l=(-.25,.25,0),r=(1.55,.05,0),el=.6,er=.05,a=(.30,.08),b=(-.25,.10),ka=.25,kb=.15,z=-.08),
castup=B(t=(-.18,0,0),h=(-.28,0,0),l=(2.45,.45,0),r=(2.45,.45,0),el=.35,er=.35,a=(.15,.1),b=(-.15,.1),ka=.1,kb=.1),
open=B(t=(-.16,0,0),h=(-.12,0,0),l=(.35,.85,0),r=(.35,.85,0),el=.35,er=.35,a=(.02,.08),b=(-.04,.08),ka=.05,kb=.10),
hang=B(t=(.10,0,0),h=(.45,0,0),l=(.15,.35,0),r=(.10,.35,0),el=.25,er=.2,a=(.18,.05),b=(-.12,.05),ka=.35,kb=.55),
roar=B(t=(-.25,0,0),h=(-.45,0,0),l=(.55,.85,0),r=(.55,.85,0),el=1.35,er=1.35,a=(.30,.22),b=(-.30,.22),ka=.4,kb=.35,z=-.20),
sit=B(t=(-.08,0,0),h=(.05,0,0),l=(.50,.12,0),r=(.50,.12,0),el=.95,er=.95,a=(1.50,.10),b=(1.50,.10),ka=1.45,kb=1.45),
bound=B(t=(-.18,0,0),h=(.1,0,0),l=(.10,1.45,0),r=(.10,1.45,0),el=.2,er=.2,a=(.05,.2),b=(-.05,.2),ka=.1,kb=.15),
sweep=B(t=(.25,.15,-1.1),h=(0,0,.9),l=(1.35,.35,0),r=(.35,1.15,0),el=.35,er=.25,a=(1.1,.1),b=(.5,.95),ka=1.65,kb=.1,z=-.75),
back=B(t=(.10,0,.1),h=(-.05,0,0),l=(1.45,.30,0),r=(1.35,.25,0),el=.55,er=.7,a=(.45,.08),b=(-.55,.1),ka=.2,kb=.7,z=-.18))
def pose(r,v):
    v=PO[v] if isinstance(v,str) else v; P(r,'torso',*v[0:3]); P(r,'head',*v[3:6]); P(r,'armU.L',*v[6:9]); P(r,'armU.R',*v[9:12]); P(r,'armL.L',v[12]); P(r,'armL.R',v[13]); P(r,'legU.L',v[14],v[15]); P(r,'legU.R',v[16],v[17]); P(r,'legL.L',-v[18]); P(r,'legL.R',-v[19]); lift(r,v[20]); return v.copy()
EASE=dict(s=lambda x:x*x*(3-2*x),o=lambda x:1-(1-x)**3,i=lambda x:x**3,l=lambda x:x,x=lambda x:1-(1-x)**6,b=lambda x:1+2.2*(x-1)**3+1.2*(x-1)**2)
def track(t,ks):   # [(time, value, how it gets there)]
    f=lambda v:np.array(PO[v] if isinstance(v,str) else v,float)   # a copy: callers lean on what they get
    if t<=ks[0][0]: return f(ks[0][1])
    for a,b in zip(ks,ks[1:]):
        if t<b[0]: k=EASE[b[2] if len(b)>2 else 's']((t-a[0])/(b[0]-a[0])); return f(a[1])*(1-k)+f(b[1])*k
    return f(ks[-1][1])
def alive(v,t,r,k=1):   # nobody holds a pose like a statue: breath, weight, small corrections
    v=np.array(PO[v] if isinstance(v,str) else v,float); a=t*2.3+r['s']*2; v[0]+=.022*sin(a)*k; v[1]+=.02*sin(a*.47)*k; v[3]+=.03*sin(a*.8+1)*k; v[5]+=.05*sin(a*.41)*k; v[6]+=.03*sin(a+.6)*k; v[9]+=.03*sin(a+1.1)*k; v[20]+=.02*sin(a)*k; return v
def body(r,x,y,z=0,yaw=0,pitch=0,roll=0,sc=None):   # turns about the hips. pitch>0: falls on his face
    sc=sc or r['sc']; h=2.6*sc; R=RZ(yaw)@RX(pitch)@RY(roll); r.rotation_euler=R.to_euler(); r.location=V((x,y,z+h))-R.to_3x3()@V((0,0,h)); r.scale=(sc,)*3; r.children[0].hide_render=False
def yw(a,b): return math.atan2(b[0]-a[0],-(b[1]-a[1]))
def go(r,t,ts,te,p,q,sc=None,runs=False,ease=None,arms_=True):   # walks from p to q; the feet pay for every step
    sc=sc or r['sc']; u=min(1,max(0,(t-ts)/(te-ts))); e=ease(u) if ease else u; d=math.dist(p[:2],q[:2]); x=lerp(p[0],q[0],e); y=lerp(p[1],q[1],e); z=lerp(p[2] if len(p)>2 else 0,q[2] if len(q)>2 else 0,e); st=(3.9 if runs else 2.15)*sc; n=max(1,round(d/st)); ph=pi*n*e
    if u<=0 or u>=1: pose(r,alive('stand',t,r))
    elif runs: run(r,ph)
    else: walk(r,ph)
    put(r,x,y,z,yaw=yw(p,q),sc=sc); lift(r,(r['lz'] if 'lz' in r else 0)+(.07*abs(cos(ph))*(1.05 if runs else .55)-.05)); return ph,n
def at(r,b,p): pb=r.pose.bones[b]; return r.matrix_world@(pb.matrix@pb.bone.matrix_local.inverted())@V(p)
def fist(r,s='R'): return at(r,'armL.'+s,((-1 if s=='R' else 1)*r['ax'],-.1,2.15))
def foot(r,s='R'): return at(r,'legL.'+s,((-1 if s=='R' else 1)*.5,-.3,.1))
def head(r): return at(r,'head',(0,0,4.72))
def chest(r): return at(r,'torso',(0,-.6,3.2))
def cu(r,u,a0,a1,d,lens=50,dz=0,tz=4.55,ox=0,dof=False,d1=None,**k):   # a portrait: a0->a1 angle off his nose, moving sideways, never a zoom
    y=r.rotation_euler.z; e=u*u*(3-2*u)*.5+u*.5; a=y+lerp(a0,a1,e); s=r.scale[0]; c=V((r.location.x,r.location.y,r.location.z+tz*s)); q=lerp(d,d1 or d,e)*s*1.28; lens*=.78; sd=V((cos(a),sin(a),0)); p=c+V((sin(a)*q,-cos(a)*q,dz*s)); shoot(p,c+sd*ox*s,lens,dof=c if dof else None,**k)
    n=c-p; L=n.length; n/=L
    for o in CASTL:   # a portrait is for one: whoever stands between him and the lens steps out of it
        if o is not r and o.name[:5]!='ghost': w=V((o.location.x,o.location.y,o.location.z+3.6*o.scale[0]))-p; f=w@n; (-3<f<L*.86 and (w-n*f).length<2.3*o.scale[0]) and [setattr(x,'hide_render',True) for x in o.children]
# ---- what the pen adds
def two(t,t0,fps=24): return int((t-t0)*fps)
HT={}   # name -> (time, style): the blows that get drawn impact frames
def hit(t,t0,p,col=(1,.8,.4),r=3.0,k=1.0,core=(1,1,1),ink=None):   # everything the eye should get from one blow
    q=t-t0
    if q<-.004: return
    if q<.055: d2('hit',p)
    if q<.13: d2('burst',p,r=r*(.7+q*4),col=col,core=core,seed=two(t,t0,30),k=k)
    if q<.55: d2('sparks',p,q=q/.55,r=r*2.6,col=col,n=int(26*k),seed=int(t0*100)); d2('warp',p,kind='ring',r=r*3.2*ez(0,.5,q),k=.9*k*(1-q/.55))
    if q<.35: d2('flare',p,r=r*1.9*(1-q/.35),col=col,k=k*(1-q/.35)); d2('blur',p,k=.55*k*(1-q/.35)**2)
def blink_(t,t0,p,col=(.75,.88,1),h=5.2):   # the flash a teleport leaves: one tall blade of light, the air sucked in
    q=t-t0
    if 0<=q<.30: d2('slit',(p[0],p[1],p[2]-.4),(p[0],p[1],p[2]+h*1.25),w=1.5*(1-q/.30)**1.5,col=col,k=1-q/.3); d2('warp',(p[0],p[1],p[2]+h*.5),kind='pinch',r=h*.95,k=1-q/.3); d2('sparks',(p[0],p[1],p[2]+h*.5),q=q/.3,r=h*.9,col=col,n=16,seed=int(t0*77))
def bolts(t,a,b,col,n=2,w=.10,seed=0,j=.18): [d2('bolt',a,b,w=w,col=col,seed=seed*31+i+int(t*20)*7,j=j) for i in range(n)]
def arcs(t,p,r,h,col,n=4,w=.06,seed=0):   # lightning that crawls round a body
    q=random.Random(int(t*15)*13+seed)
    for _ in range(n): a=q.uniform(0,6.28); z=q.uniform(0,h); b=a+q.uniform(-1.3,1.3); z2=z+q.uniform(-1,1)*h*.4; d2('bolt',(p[0]+cos(a)*r,p[1]+sin(a)*r,p[2]+z),(p[0]+cos(b)*r*1.2,p[1]+sin(b)*r*1.2,p[2]+max(0,z2)),w=w,col=col,seed=q.randrange(9999),j=.30)
def eyes(r,col,k=1,streak=1): [d2('flare',at(r,'head',(s*.27,-.70,4.73)),r=.62*r.scale[0]*k,col=col,k=.75*k,streak=streak) for s in(-1,1)]
