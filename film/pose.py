"""How the block people move. Shared by every film."""
import math
from chars import V, Matrix
sin,cos,pi=math.sin,math.cos,math.pi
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
