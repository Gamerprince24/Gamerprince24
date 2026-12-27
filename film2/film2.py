"""IN THIS TOWN, HE PAID EVERYONE TO FALL. usage: see ../film/engine.py"""
import os,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+'/../film']; os.environ.update(TOWN='town2',CAST='cast2')
import engine
from engine import *
TW=engine.town; ST=lambda k:T[k][0]; EN=lambda k:T[k][1]
MOOD['sun']=((1,.8,.52),4.6,(.78,.1,-.62),(.78,.87,1),(.3,.6,1),(.09,.36,.98),.66,1.0,2,(1,1,1),0,0)
MOOD['cozy']=((.5,.6,1),.6,(.8,.1,-.6),(.12,.09,.10),(.06,.05,.09),(.02,.02,.05),.45,1.5,5,(1,1,1),0,0)
MOOD['doom']=((.5,.45,1),1.5,(.8,.1,.7),(.3,.13,.48),(.1,.05,.22),(.02,.012,.07),.8,.3,5,(.7,.55,1),1.6,2)
IMP=EN('stomp')-.05; BEATS=[(IMP,.34),(ST('point')+.78,.22),(ST('cracks')+.35,.12),(ST('breaks')+.1,.2),(EN('raise')+1.35,.16)]
def cam2(p,t,lens,dof=None,fst=2.2,roll=0):   # engine camera + a decaying jolt on impacts
    q=NOW[0]; a=sum(k*math.exp(-(q-b)*5.5)*(q>=b) for b,k in BEATS); shoot(V(p)+V((a*sin(q*61)*.5,0,a*sin(q*73))),V(t)+V((0,0,a*.4*sin(q*67))),lens,dof,fst,roll+a*.03*sin(q*51))
def tint(m,c): m.node_tree.nodes['em'].inputs[0].default_value=(*c,1)
def lights(x,y,e=1,s=1,col=(1,.9,.74),rc=(1,.75,.45)): key((x-3.0*s,y-8.5,6.2),(x,y,4.2),760*e,col); rim((x+4.5*s,y+5,8.5),(x,y,4.4),800*e,rc)

# ---- props that one place or one joke needs
PROPS=[]
def prop(name,fn): M=C.Mesh(); fn(M); o=TW.static(M,name); o.hide_render=True; PROPS.append(o); return o
gd=mat('gold',(1,.62,.12),.25,metal=.9); wt=mat('goosew',(.95,.95,.92),.8); og=mat('beak',(1,.45,.05),.5); ink=mat('ink',(.012,.012,.016),.5)
def _coin(M): M.cyl((0,0,0),.36,.09,gd,'x',axis='Y',n=24); M.cyl((0,0,0),.27,.12,mat('coin2',(.95,.5,.08),.3,metal=.9),'x',axis='Y',n=24); M.box((0,0,0),(.09,.15,.3),gd,'x',.01)
COIN=prop('Coin',_coin); BOX=[prop('Carry%d'%i,lambda M:TW.crate(M,(0,0,-.6),1.3)) for i in range(2)]
def _bag(M): b=mat('bag',(.5,.28,.1),.9); M.ball((0,0,.55),.6,b,'x',(1,1,.9)); M.cyl((0,0,1.15),.2,.3,b,'x',r2=.34,n=10); M.cyl((0,0,1.05),.24,.09,gd,'x',n=10); [M.cyl((.7+.25*(i%3),-.3+.3*(i//3),.05+.08*(i%2)),.26,.08,gd,'x',n=16) for i in range(6)]
BAG=prop('CoinBag',_bag)
def _tray(M): M.box((0,0,0),(2.6,1.5,.12),mat('timber2',(.3,.17,.08),.85),'x',.04)
TRAY=prop('Tray',_tray)
def _goose(M):
    M.ball((0,.1,1),.62,wt,'x',(.8,1.25,.75)); M.tube([(0,-.45,1.1),(0,-.72,1.6),(0,-.66,2.1),(0,-.78,2.4)],[.3,.17,.14,.16],wt,'x',n=10); M.ball((0,-.82,2.45),.24,wt,'x',(.9,1.15,.95)); M.tube([(0,-1.0,2.42),(0,-1.4,2.34)],[.13,.05],og,'x',n=8); M.tube([(0,.7,1.1),(0,1.15,1.4)],[.3,.03],wt,'x',n=8)
    for s in(-1,1): M.ball((s*.19,-.92,2.53),.055,ink,'x'); M.ball((s*.46,.15,1.08),.42,mat('goosewing',(.8,.8,.78),.85),'x',(.3,1.2,.7))
GOOSE=prop('Goose',_goose); GLEG=[prop('GooseLeg%d'%i,lambda M:(M.cyl((0,0,-.3),.05,.6,og,'x',n=6),M.box((0,-.12,-.6),(.3,.4,.06),og,'x',.01))) for i in(0,1)]
def goose(t,x,y,z,yaw,sp=0,fall=0):   # waddles in step with its feet; never falls
    a=t*sp*4.2; Rz=Matrix.Rotation(yaw,3,'Z'); GOOSE.location=(x,y,z+.05*abs(sin(a))*(sp>0)); GOOSE.rotation_euler=(.05*sin(t*2)*(sp==0),.13*sin(a)*(sp>0),yaw+.06*sin(t*1.3)); GOOSE.hide_render=False
    for i,o in enumerate(GLEG): q=sin(a+i*pi)*(sp>0); o.location=V((x,y,z+.62))+Rz@V(((i-.5)*.42,.1,0)); o.rotation_euler=(.55*q,0,yaw); o.hide_render=False
LOAF=Cloud('FlyingLoaves',12,mat('loaf0',(.8,.46,.16),.7),'puff'); SPL=Cloud('Splash',60,mat('spray',(.7,.92,1),.1),'drop'); PUFF=Cloud('DustPuff',72,soft('puffm',(.78,.62,.44),.55),'puff'); PURP=Cloud('RisingStones',46,mat('slate',(.2,.19,.25),.8),'rock'); FX.extend([LOAF.o,PUFF.o,PURP.o,SPL.o])
def puff(t,ev,k=1):   # dust kicked out where something lands. ev: (time,x,y,radius)
    u=PUFF.u; n=len(ev); i=np.arange(72)%n; e=np.array(ev,float)[i]; q=np.clip(t-e[:,0],0,9); R=e[:,3]*(1-np.exp(-q*4.5))*(.5+.6*u[:,1]); a=u[:,2]*2*pi; s=.55*k*(.4+.8*u[:,4])*np.clip(q*9,0,1)*np.exp(-q*1.9)*(.5+.25*e[:,3]); PUFF.set(np.stack([e[:,1]+np.cos(a)*R,e[:,2]+np.sin(a)*R,.15+R*.18*u[:,3]+q*.35],1),s)
def _tag(txt,col,m2):
    c=bpy.data.curves.new('t','FONT'); c.body=txt; c.font=FNT; c.size=1; c.align_x='CENTER'; c.align_y='CENTER'; o=bpy.data.objects.new('t',c); SC.collection.objects.link(o); M=C.Mesh()
    for off,z,m in((.07,-.03,mat('tagink',(.012,.012,.02),.9)),(0,0,mat('tag%.1f%.1f%.1f'%col,col,.6,emit=1.6))):
        c.offset=off; bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); M.add([(v.co.x,v.co.y,z) for v in me.vertices],[list(p.vertices) for p in me.polygons],m,'x')
    bpy.data.objects.remove(o); o=TW.static(M,'Tag '+txt); o.hide_render=True; o.visible_shadow=False; PROPS.append(o); return o
[setattr(C._m[k].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'],'default_value',v) for k,v in(('king_eye',1.7),('king_rune',1.1))]; [setattr(C._m[k].node_tree.nodes['Principled BSDF'].inputs[n],'default_value',(.42,.04,1,1)) for k in('king_eye','king_rune') for n in('Base Color','Emission Color')]
FNT=bpy.data.fonts.load(D+'/../film/Lilita.ttf')
TAG={k:_tag('AURA '+n,c,0) for k,n,c in(('mayor','9,999',(1,.66,.08)),('mayor2','3',(1,.66,.08)),('hero','0',(1,1,1)),('a','12',(.35,.8,1)),('b','45',(.4,1,.35)),('c','8',(1,.45,.35)),('king','999,999',(.72,.3,1)))}
def tag(k,r,s=1,h=None):   # floats over a head, always faces the lens; call after the camera is set
    o=TAG[k]; o.hide_render=s<.02; bpy.context.view_layer.update(); o.location=r.location+V((0,0,(h or(7.35 if r is MAYOR else 6.5))*r.scale.x+.08*sin(NOW[0]*2.4+len(k)))); o.rotation_euler=cam.rotation_euler; o.scale=(max(s,.01),)*3
def at(place,m,b=None,k=0):
    for p,os_ in TW.SET.items():
        for o in os_: o.hide_render=p!=place
    for o in PROPS: o.hide_render=True
    mood(m,b,k); q=lerp(m=='doom',(b or m)=='doom',k); TW.BG[2].hide_render=q<.85; CROWD.clear(); t=NOW[0]
    for i,o in enumerate(TW.FLAGS): o.rotation_euler=(.07*sin(t*1.9+i*1.7)+.05*sin(t*3.1+i),.02*sin(t*1.4+i),.05*sin(t*1.1+i*.6))
    TW.BG[1].rotation_euler=(0,0,t*.004); tint(M_['ring'],(1,.5,.06)); M_['ring'].node_tree.nodes['em'].inputs[1].default_value=2.6; [setattr(x.o.location,'z',.07*(place=='ruins')) for x in(CRK,CRD)]; tint(M_['ray'],(1,.8,.45)); tint(PUFF.o.data.materials[0],tuple(lerp(a,b,q) for a,b in zip((.78,.62,.44),(.2,.12,.34)))); E['under'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.2
    if place=='ruins': plates(t,0)

# ---- acting
def falling(r,t,t0,d=-1,z=.5):   # loses balance (arms windmill), topples, bounces once, lies there. d=-1 back, 1 face first
    p=t-t0
    if p<=0: return
    k=min(1,max(0,(p-.08)/.5))**2; b=.10*math.exp(-(p-.58)*6)*abs(sin((p-.58)*13)) if p>.58 else 0; w=1-ss(p,.5,.75); sc=r.scale.x
    r.rotation_euler.x=d*(1.545*k-b-.13*sin(pi*min(1,p/.22))); r.location.z+=z*sc*k; P(r,'torso',-.12*w*d); P(r,'head',.2*w*d,0,.35*(1-w)*sin(r['s']*5))
    a=p*24; arms(r,(1.5*w+w*1.3*sin(a),.4*w+1.25*(1-w)),(1.5*w+w*1.3*sin(a+2.2),.4*w+1.05*(1-w)),.3*w+.25,.3*w+.4); q=.55*math.exp(-max(0,p-.5)*4)*k; legs(r,.35*w*sin(a*.6)+q+.05,-.35*w*sin(a*.6)+q*.7-.05,.4*w+.1,.3*w); lift(r,0)
    face(r,wide=1.1*w,open=1.2*w+.12*(1-w),sad=.7*w,blink=1-w)
def aura(t,x,y,z=0,k=1,sc=1.15):   # the Mayor's gold: hull glow, rays behind, turning rings, sparks, light on the ground
    galpha(SM['g'],.85*k,7); rays(t,x,y+1.4,z+3.6*sc,11*sc,.5*k,.9); halos(t,x,y,z+3.1*sc,2.0*sc,.62*k,(1,.42,.03)); HALO.o.data.materials[0].node_tree.nodes['em'].inputs[1].default_value=2.6; motes(GM,t,x,y,z,3.0*sc,8.5,.12,.35,k); alight(0,(x,y-3.2,z+4.5),900*k*(.92+.08*sin(t*13)),GOLD)
def stand_mayor(t,x,y,dir,z=.06,sc=1.15): put(MAYOR,x,y,z,dir=dir,sc=sc); idle(MAYOR,t,.9)
def hero(t,x,y,dir,z=.06): put(HERO,x,y,z,dir=dir,sc=1.05); idle(HERO,t,.45); arms(HERO,(.22,.03),(.22,.03),.55,.55); legs(HERO,.05,-.05,.03,.03); face(HERO,t)
def shaky(t,k=1,z=.1,**f):   # the King, trying very hard to stand still
    a=t*41; j=.028*k*(sin(a)+.6*sin(a*1.7+1)); sc=1.75; put(KING,j*1.4,.05*k*sin(t*29),z,dir=(0,-1),sc=sc); P(KING,'torso',.06*k+j,j*1.6+.05*k*sin(t*2.6)); P(KING,'head',.10,j*1.5,.03*sin(t*37)*k)
    arms(KING,(.12+.1*k+j*2,.32+.5*k+.10*sin(t*3.1)*k),(.12+.1*k-j*2,.32+.5*k-.10*sin(t*3.1)*k),.35+j*3,.35-j*3); w=.05*k*sin(t*33); legs(KING,.16*k+w,.16*k-w,.34*k+w*2,.34*k-w*2); lift(KING,-.10*k)
    face(KING,**f); galpha(SM['v'],.6,5); motes(VM,t,0,0,0,4.2,13,.16,.35); WARP[0]=V((0,-.5,6)); alight(2,(0,-4.5,5),500*(.8+.2*sin(t*17)*sin(t*7)),VIO)
def plates(t,k,sh=0):   # keystone wedges sag and grind; k: how badly
    for i,o in enumerate(TW.PLATES): c=V(o['c']); s=sin(i*2.4); d=c.normalized(); o.location=c+d*.22*k*(.6+.4*s)+V((0,0,.10*k*s+.03*sh*sin(t*37+i*2))); o.rotation_euler=(.045*k*sin(i*1.7)+.006*sh*sin(t*41+i),.045*k*cos(i*2.9),0)
    TW.ENV['floating'].rotation_euler=(0,0,t*.05); TW.ENV['floating'].location.z=.35*sin(t*.8)
def risen(t,k,R0=3,R1=9): u=PURP.u; a=u[:,0]*2*pi; R=R0+u[:,1]*(R1-R0); p=np.stack([np.cos(a)*R,np.sin(a)*R,-.4+k*(.6+3.6*u[:,2])+.14*np.sin(t*2.4+u[:,3]*9)],1); PURP.set(p,(.10+.34*u[:,4]**2)*min(1,k*3)*np.clip((np.linalg.norm(p-np.array(cam.location),axis=1)-4)/3,0,1),t*(u[:,5]-.5)*2.5)
def doom(t,k=1,st=1):   # shared look of the King's place
    fog(t,0,2,20,.9); smoke(t,0,0,0,6.5,3,1.2*k); tint(STORM.o.data.materials[0],(.75,.45,1)); n=int(t*9); fl=(.5+.5*sin(n*7.3))**6*st; bg.inputs[1].default_value+=1.1*fl
    if st: storm(t,0,40,34,75,st)

# ---- citizens of the square: every one has a job until the stomp
LIFE={0:('talk',-9,2,(1,-.4)),1:('talk',-6.6,.6,(-1,.4)),7:('talk',9.4,-1.6,(-.6,1)),8:('talk',8.2,.8,(.6,-1)),14:('shop',20.4,3.1,(1,.15)),15:('shop',17.4,10.7,(1,.6)),3:('shop',-17.4,10.7,(-1,.6)),4:('sell',-26.3,2.4,(1,-.1)),5:('sell',26.3,4,(-1,-.15)),
 6:('guard',-5.2,4.2,(0,-1)),13:('guard',5.2,4.2,(0,-1)),2:('walk',11,.3,1),9:('walk',13.6,2.2,-1),10:('carry',12.3,4.1,1),11:('carry',14.2,5.4,-1),12:('walk',9.6,3.3,-1),16:('kid',7.4,0,1),17:('kid',7.4,1.5,1),18:('kid',7.4,3.1,1),19:('kid',7.4,4.6,1)}
WAVE=ST('fell')-.1
def life(t,down=False,skip=()):   # down: the shockwave drops them, nearest first
    CROWD.clear(); hits=[]
    for i,(act,a,b,c) in LIFE.items():
        if i in skip: continue
        r=NP[i]; s=r['s']; sc=.68 if i in KID else .95+.05*(i%4)
        R=math.hypot(a,b) if act in('talk','shop','sell','guard') else a; tf=WAVE+R*.028+.05*(i%3); q=min(t,tf) if down else t
        if act in('walk','carry','kid'):
            sp=c*(2.0+.25*(i%4)) if act!='kid' else 5.2; cy=0 if act!='kid' else 21; th=b+q*sp/a; x,y=a*cos(th),cy+a*sin(th)
            if down and abs(x)<8.5 and -19<y<-7.5: y+=13 if x*x<30 else 10
            put(r,x,y,.06,dir=(-sin(th)*c,cos(th)*c),sc=sc); ph=q*abs(sp)*1.65/sc
            (run if act=='kid' else walk)(r,ph); face(r,q,smile=1 if act=='kid' else .5,open=.6*(act=='kid'))
            if act=='carry':
                arms(r,(1.15,-.08),(1.15,-.08),.35,.35); o=BOX[i-10]; o.hide_render=False; f=max(0,t-tf-.2) if down else 0; d=V((-sin(th)*c,cos(th)*c,0)); o.location=r.location+d*(1.55+min(f,.5)*3)+V((0,0,max(.6,3.0+f*1.5-14*f*f))); o.rotation_euler=(min(f,.5)*3.14,0,r.rotation_euler.z)
        else:
            put(r,a,b,.06,dir=c,sc=sc); idle(r,q,1.4); g=max(0,sin(q*2.6+s*3))
            if act=='talk': arms(r,(.5*g+.1,.05),(1.1*g,.12),1.2*g+.1,1.3*g+.1); face(r,q,smile=.8,open=.6*abs(sin(q*9+s))*g)
            elif act=='guard': P(r,'armU.R',.1); P(r,'armL.R',0); face(r,q,angry=.4)
            else: arms(r,(.95+.35*sin(q*2.3+i),0),(.15,.05),.6+.3*sin(q*2.3+i),.2); face(r,q,smile=.8,open=.4*g)
        if down: falling(r,t,tf,-1 if i%3 else 1); hits.append((tf+.55,r.location.x,r.location.y,2.4))
        elif act in('walk','carry'): CROWD.append(r)
    return hits
def wave(t,t0,x=0,y=0,k=1): rings(t,x,y,.3,t0,21,.55,.16); galpha(M_['ring'],.75*k*math.exp(-(t-t0)*1.1),8)
HX_,MX,CY=-3.1,3.1,-12   # where the two of them talk
def pair(t,skip=(),mk=.6): life(t,True,skip); hero(t,HX_,CY,(1,-.12)); stand_mayor(t,MX,CY,(-1,-.12)); aura(t,MX,CY,0,mk)

# ---- shots
def S_town(t,u):
    at('square','sun'); life(t); stand_mayor(t,0,0,(0,-1)); aura(t,0,0,0,.55); arms(MAYOR,(.1,.5),(.1,.5),1.5,1.5); face(MAYOR,t,smile=1); k=ss(u,-.15,1.1); goose(t,-4.2,-9+t*.4,.06,pi,.4); birds(t)
    cam2((lerp(-8,-3,k),lerp(-27,-21.5,k),lerp(15,6.5,k)),(0,10,lerp(6.2,7.2,k)),25); motes(DUST,t,0,-14,1,16,14,.05,.06); tag('mayor',MAYOR,1.3)
def S_life(t,u):   # the harbour: even the sailors wear their number
    at('harbour','sun'); TW.ENV['sea'].inputs['Scale'].default_value=.55+.02*sin(t*1.3); q=t-TS[1]
    put(NP[7],.3,-3.4,.08,dir=(-.1,-1),sc=1); idle(NP[7],t,1.4); arms(NP[7],(.4,.1),(2.3+.35*sin(t*9),.3),.6,.4); face(NP[7],t,smile=1.2,open=.4); put(NP[12],-3.4,1.2-q*1.9,.08,dir=(.12,-1),sc=.95); walk(NP[12],t*1.9*1.7,.5); P(NP[12],'armU.R',.1); P(NP[12],'armL.R',.1); face(NP[12],t,smile=1); put(NP[8],3.9,-2.6,.08,dir=(-.5,-1),sc=1.02); idle(NP[8],t); arms(NP[8],(1.0,-.5),(1.0,-.5),1.4,1.4); face(NP[8],t,angry=.9,frown=.8)
    put(NP[5],-7.4,-3.2,.08,dir=(.8,-.6),sc=1); idle(NP[5],t); arms(NP[5],(1.1+.3*sin(t*6),.1),(.2,.1),.6,.3); face(NP[5],t,open=.6,smile=.5); put(NP[14],7.8,-4.2,.08,dir=(-1,-.4),sc=1); idle(NP[14],t); face(NP[14],t,smile=.6); birds(t+1); goose(t,-1.7,-5.2,.08,.6)
    cam2((lerp(-2.6,1.6,ss(u,-.1,1.1)),-16.2,3.9),(.2,0,4.9),25,(0,-3.4,4),4); lights(0,-3,1); tag('a',NP[7],pop(t,ST('aura')-.02,.3)*.8,6.9); tag('b',NP[12],pop(t,ST('aura')+.14,.3)*.8,7.0); tag('c',NP[8],pop(t,ST('aura')+.28,.3)*.8)
def S_gold(t,u):
    at('square','sun'); life(t,skip=(12,2)); stand_mayor(t,0,0,(0,-1)); k=pop(t,ST('gold')+.1,.4); g=pop(t,ST('legend')-.05,.35); P(MAYOR,'head',-.16*k); arms(MAYOR,(.12,lerp(.1,1.05,g)),(.12,lerp(.1,1.05,g)),.4+1.1*(1-g),.4+1.1*(1-g)); face(MAYOR,t,smile=1.2,open=.3*g,angry=.3); aura(t,0,0,0,.7*k+.75*g)
    cam2((lerp(3.2,-2.2,ss(u,-.1,1.1)),-11.2,1.5),(0,0,4.9),27,(0,-1,4),4); lights(0,0,.8); tag('mayor',MAYOR,.95*g,7.5)
def S_stomp(t,u):
    at('square','sun'); life(t,skip=(12,2,9,0,1)); stand_mayor(t,0,0,(0,-1)); a=ss(t,IMP-.75,IMP-.2)*(1-ss(t,IMP-.13,IMP)); q=t-IMP; b=math.exp(-max(0,q)*6)*(q>0)
    P(MAYOR,'torso',-.2*a+.28*b); P(MAYOR,'head',-.1*a+.2*b); arms(MAYOR,(2.3*a+.2,.5*a+.35*b),(2.3*a+.2,.5*a+.35*b),.5,.5); legs(MAYOR,1.35*a+.1*b,-.05,1.5*a+.35*b,.3*b); lift(MAYOR,.12*a-.16*b); face(MAYOR,t,angry=1.2,open=.9*a+.6*b,smile=.5); aura(t,0,0,0,.8+.6*b); goose(t,-3.4,-2.6,.06+.5*max(0,q*4-9*q*q)*(q<.45),2.6)
    if q>0: wave(t,IMP); puff(t,[(IMP,.6,-.6,6)],1.2); alight(1,(0,-2,1.2),5200*math.exp(-q*4),GOLD); debris(t,IMP,.0) if 0 else None
    k=ss(t,IMP-.8,IMP-.15); cam2((lerp(2.6,1.9,u),lerp(-10.5,-8.6,k),lerp(2.4,1.0,k)),(0,-.3,lerp(3.6,2.5,k)),25); lights(0,0,.8)
def S_fell(t,u):   # the whole square goes down, in a wave
    at('square','sun'); h=life(t,True,(12,)); stand_mayor(t,0,0,(0,-1)); arms(MAYOR,(.1,.9),(.1,.9),.4,.4); face(MAYOR,t,smile=1.2,open=.5); aura(t,0,0,0,.8); puff(t,h[:18]); wave(t,WAVE-.25)
    cam2((lerp(7,4.5,ss(u,0,1)),-12.5,lerp(7.6,8.8,u)),(0,5,1.4),24); goose(t,2.6,-3.4,.06,pi*.8)
def S_dock(t,u):   # two sailors leave the quay backwards
    at('harbour','sun'); a=TS[TI['dock']]+.03
    for i,(j,x) in enumerate(((8,-2.0),(5,2.2))):
        r=NP[j]; y=.7; put(r,x,y,.08,dir=(-.1*x,-1),sc=1.05); idle(r,t); f=a+.05*i; falling(r,t,f,-1); q=max(0,t-f-.2); r.location.y+=5.5*q; r.location.z-=9*q*q; arms(r,(2.4+.5*sin(t*30),.5),(2.4+.5*sin(t*30+2),.5),.3,.3) if q>0 else None; face(r,wide=1.3,open=1.3,sad=.6)
    put(NP[14],-5.6,-1.6,.08,dir=(.9,-.4),sc=1); idle(NP[14],t); falling(NP[14],t,a+.02,1); rings(t,0,-6,.3,a-.25,24,.4,.2); galpha(M_['ring'],.5); goose(t,.1,-1.4,.08,.2)
    u_=SPL.u; q=np.maximum(0,t-a-.42-.05*(np.arange(60)%2)); ang=u_[:,0]*2*pi; R=.5+q*(2+4*u_[:,1]); SPL.set(np.stack([np.where(np.arange(60)%2,2.2,-2.0)+np.cos(ang)*R,5.0+np.sin(ang)*R*.8,-1.3+q*(9+8*u_[:,2])-16*q*q],1),(.12+.3*u_[:,3])*(q>0)); cam2((lerp(-1.6,-.6,u),-9.6,5.0),(0,2.2,1.9),27); lights(0,0,1)
def S_vault(t,u):   # how it really works: pay day under the town hall
    at('vault','cozy'); put(MAYOR,0,4.6,.05,dir=(0,-1),sc=1.12); idle(MAYOR,t); k=ss(u,.05,.45); arms(MAYOR,(.3,.2),(1.5*k,-.05),.8,.1); face(MAYOR,t,smile=1.3,lookL=.5); P(MAYOR,'torso',.16*k)
    for i,(r,x,y) in enumerate(((BULLY,-2.5,-.7),(BAKER,.5,-1.2),(NP[6],3.3,-.6),(NP[13],-5.2,-1.6))): put(r,x,y,.05,dir=(-x*.12+.02,1),sc=1.0); idle(r,t); g=ss(u,.1+.12*i,.5+.12*i); arms(r,(.2,.05),(1.35*g,.0),.3,.35) if r not in(NP[6],NP[13]) else None; P(r,'head',0,0,(.9 if x<0 else -.9)*.7*ss(u,.35,.7)); face(r,t,smile=1.2,open=.3)
    BAG.hide_render=False; h=V(hand(MAYOR,'R')); BAG.location=h.lerp(V((-1.0,.6,3.4)),ss(u,.35,.8))+V((0,-.3,-.5)); BAG.scale=(.8,)*3; motes(GM,t,0,3,.5,9,9,.09,.12); alight(0,(0,-2,9.5),1500*(1+.06*sin(t*21)),(1,.66,.3)); alight(1,(-7,2,5),600,(1,.6,.2)); alight(2,(7,2,5),600,(1,.6,.2)); key((-4,-9,8),(0,3,3.5),900,(1,.8,.55)); rim((3,9,9),(0,3,4),900,GOLD); cam2((lerp(-4.6,-3.2,u),-10.8,6.3),(0,3.6,4.0),24)
def S_attic(t,u):   # and who pays for the rest: a tiny room, a big ledger, no lunch
    at('attic','cozy'); put(HERO,-1.0,4.4,.05,dir=(.05,-1),sc=1.05); idle(HERO,t,.4); k=ss(u,.1,.5); P(HERO,'torso',.18); P(HERO,'head',.22-.16*ss(u,.6,.8),0,.10); arms(HERO,(1.0,-.1),(lerp(.9,1.2,k),lerp(.25,-.25,k)),.6,.5); face(HERO,t,smile=.3*ss(u,.6,.85),sad=.5); BAG.hide_render=False; BAG.location=(lerp(-1.6,-.4,k),2.0,2.72); BAG.scale=(.75,)*3; BAG.rotation_euler=(0,0,.4)
    motes(DUST,t,0,1,1,7,7,.04,.05); f=1+.08*sin(t*19)*sin(t*7.3); alight(0,(-1.2,2.4,4.4),420*f,(1,.55,.2)); alight(1,(2.9,1.6,4.2),200*f,(1,.55,.2)); alight(2,(-6,4.6,5.4),240*f,(1,.55,.2)); key((-3,-6,7),(0,4,4.2),340,(1,.75,.5)); rim((1.5,6.6,8),(0,4.4,4.8),500,(.45,.6,1)); goose(t,3.5,.2,.05,.5); cam2((lerp(-1.6,-.5,ss(u,-.1,1.1)),lerp(-8.6,-7.6,u),5.0),(1.0,4.4,4.5),27,(0,4.2,4.8),4)
def S_guards(t,u):
    at('gate','sun'); t0=ST('guards')-.02
    for i,(j,x) in enumerate(((6,-2.0),(13,2.3))): r=NP[j]; put(r,x,.4,.1,dir=(-x*.05,-1),sc=1.12); idle(r,t,.3); P(r,'armU.R',.1); P(r,'armL.R',0); face(r,t,wide=.8); falling(r,t,t0+.07*i,-1 if i else 1)
    puff(t,[(t0+.55,-2.9,-3,3.4),(t0+.62,2.9,3,3.4)]); rings(t,0,-6,.3,t0-.25,24,.4,.2); galpha(M_['ring'],.5); cam2((lerp(-1.6,.6,u),-12.2,3.6),(0,0,2.9),29); lights(0,0,1.1)
def S_baker(t,u):
    at('bakery','sun'); t0=ST('baker')-.03; put(BAKER,0,.4,.05,dir=(.1,-1),sc=1.12); idle(BAKER,t); arms(BAKER,(1.3,-.02),(1.3,-.02),.3,.3); face(BAKER,t,smile=1); q=max(0,t-t0); falling(BAKER,t,t0,-1)
    if q>0: arms(BAKER,(2.4,.5),(2.4,.6),.3,.3); face(BAKER,wide=1.4,open=1.4,sad=.6)
    TRAY.hide_render=False; TRAY.location=(.2+3.6*q,-1.9-1.5*q,max(.15,3.0+2.6*q-15*q*q)); TRAY.rotation_euler=(q*3,q*6,.3); u_=LOAF.u; vx=1.2+u_[:,0]*5.5-(np.arange(12)%5==0)*7; vy=-(u_[:,1])*5; vz=4+6*u_[:,2]; g=np.arange(12)
    LOAF.set(np.stack([-.7+(g%4)*.6+vx*q,-2.3+(g//4)*.45+vy*q,np.maximum(.35,3.35+vz*q-13*q*q)],1),np.tile([.27,.58,.24],(12,1)),q*9*(u_[:,3]-.5)); puff(t,[(t0+.58,0,3,3)],.9)
    cam2((lerp(3.2,2.2,u),-10.6,3.9),(0,.6,3.5),29,(0,0,3.5),4); key((-5,-7,10),(0,0,4),900,(1,.82,.6)); rim((4,5,8),(0,0,4),900,(1,.5,.15)); alight(0,(0,4,4),900*(1+.25*sin(t*23)),(1,.4,.08)); alight(1,(-7,-3,10),900,(1,.75,.45)); alight(2,(7,-3,10),900,(1,.75,.45))
def S_bully(t,u):
    at('yard','sun'); t0=ST('bully')+.02; put(BULLY,0,.5,.04,dir=(0,-1),sc=1.25); idle(BULLY,t); b=.06*sin(t*20); arms(BULLY,(.5,1.35),(.5,1.35),1.7+b,1.7+b); legs(BULLY,.15,-.15); face(BULLY,t,angry=1.3,smile=1.1); q=t-t0; falling(BULLY,t,t0,1,.6)
    if q>0: arms(BULLY,(.2,.12),(.2,.12),.1,.1); legs(BULLY,0,0); face(BULLY,wide=1.4,open=1,sad=1); P(BULLY,'torso'); P(BULLY,'head',-.35*ss(q,.1,.5))
    puff(t,[(t0+.56,0,-3,5)],1.5); rings(t,0,-6,.3,t0-.25,24,.4,.2); galpha(M_['ring'],.5); cam2((lerp(3.4,2.6,u),-12.4,2.4),(0,-.8,3.3),30); lights(0,-1,1.1); tag('c',BULLY,.0)
def S_every(t,u):   # from the hall roof: the whole town flat on its back
    at('square','sun'); life(t,True); stand_mayor(t,0,0,(-.3,-1)); face(MAYOR,t,smile=1); aura(t,0,0,0,.6); hero(t,HX_,CY,(0,-1)); goose(t,-7.2,-13.5,.06,.5); cam2((lerp(-8,-4.5,ss(u,-.1,1.1)),lerp(13,11,u),lerp(20,17.5,ss(u,0,1))),(-.6,-4.2,0),23); alight(1,(HX_+1.5,CY-1,8),900,(1,.9,.7))
def S_except(t,u):   # the slow walk of the lens towards the only one standing
    at('square','sun'); life(t,True,(9,)); stand_mayor(t,4.6,1,(-.55,-1)); face(MAYOR,t,wide=1.2,open=.7,angry=.4); aura(t,4.6,1,0,.4); hero(t,HX_,CY,(.12,-1)); k=ss(t,ST('except')+.0,ST('except')+.35); P(HERO,'head',.02,.09*k); goose(t,-6.3,-13.4,.06,.35)
    put(NP[0],-7.6,-10.4,.06,dir=(0,-1),sc=1); falling(NP[0],t,0); put(NP[1],1.2,-8.6,.06,dir=(.6,-1),sc=1); falling(NP[1],t,0,1); cam2((HX_+lerp(.9,.3,ss(u,0,1)),lerp(-23.5,-20.2,ss(u,-.05,1)),lerp(3.0,3.7,ss(u,0,1))),(HX_+.35,CY,3.7),33,(HX_,CY-.6,4.5),2.0); lights(HX_,CY); tag('hero',HERO,pop(t,ST('except')-.02,.3)*.9)
def S_why(t,u):   # over the hero's shoulder: the Mayor storms up
    at('square','sun'); pair(t,(2,9,10,7,14),.7); k=ss(t,ST('why')-.25,ST('why')+.35); x=lerp(6.6,MX,k); stand_mayor(t,x,CY,(-1,-.1)); aura(t,x,CY,0,.7)
    if k<1: walk(MAYOR,(1-k)*-3.4*1.65*1.0,.55)
    q=ss(t,ST('why')+.45,ST('why')+.7); o=talk(t,'why'); P(MAYOR,'torso',.14*q+.04*o); P(MAYOR,'head',.02,.05*sin(t*7)*q); arms(MAYOR,(.25,.6*q),(lerp(.1,1.45,q)+.08*sin(t*17)*q,.05),1.1*q,.12); face(MAYOR,t,angry=1.4,wide=1.2,open=1.4*o)
    cam2((HX_-4.3,CY-3.5,5.9),(MX-.5,CY+.2,4.3),lerp(35,37,u),(MX,CY,4.8),1.8); lights(MX,CY,.8,1); key((-2,CY-7,8),(MX,CY,4.5),520)
def S_pay(t,u):   # hero: close, still, bored
    at('square','sun'); pair(t,(0,1,3,4,2,9,10),.4); o=talk(t,'because')+talk(t,'pay'); k=ss(t,ST('pay')-.25,ST('pay')); P(HERO,'head',.03-.05*k,.07*k,.06); face(HERO,t,open=.9*o,smile=.35*ss(t,EN('pay')-.2,EN('pay')),wide=.15*k); MAYOR.children[0].hide_render=True; [setattr(x.o if hasattr(x,'o') else x,'hide_render',True) for x in(HALO,RAY,GM)]
    cam2((lerp(3.0,2.4,ss(u,0,1)),CY-3.7,4.7),(HX_+.1,CY,4.65),44,(HX_+.4,CY-.4,4.8),1.7); key((3,CY-6,8),(HX_,CY,4.5),680); rim((HX_-4,CY+4,8),(HX_,CY,4.6),900,(1,.75,.45))
def S_silence(t,u):   # nobody moves. a goose crosses
    at('square','sun'); pair(t,(2,),.35); face(HERO,t); P(MAYOR,'torso',.1); arms(MAYOR,(.25,.1),(1.4,.05),.3,.1); face(MAYOR,wide=1.3,open=.35,blink=max(0,1-abs(t-ST('silence')-1.15)/.09)); x=lerp(-7.0,5.4,u); goose(t,x,CY-3.4,.06,pi/2,(12.4/(TS[TI['silence']+1]-TS[TI['silence']]))/1.6)
    put(NP[5],-1.6,CY-7.0,.06,dir=(1,.2),sc=1); falling(NP[5],t,0,-1); cam2((0,CY-lerp(16.5,15.3,u),2.8),(0,CY,3.6),30); lights(0,CY,.8); tag('hero',HERO,.75); tag('mayor',MAYOR,.75,7.4)
def S_what(t,u):
    at('square','sun'); pair(t,(7,14,5,2,9,10,13),.5); HERO.children[0].hide_render=True; o=talk(t,'what'); k=pop(t,ST('what')-.03,.2); P(MAYOR,'head',-.06*k,.14*k); arms(MAYOR,(.2,.1),(.2,.1),.2,.2); face(MAYOR,wide=1.5*k,open=.5+1.1*o,sad=.6*k); HALO.o.hide_render=True; cam2((-1.9,CY-2.7,4.9),(MX,CY,5.35),lerp(46,49,u),(MX-.5,CY-.3,5.3),2); key((-2,CY-7,8),(MX,CY,4.8),480); rim((MX+4,CY+5,8),(MX,CY,5),700,GOLD)
def S_ten(t,u):   # flips the coin while he says it
    at('square','sun'); pair(t,(0,1,3,4,2,9,10),.3); MAYOR.children[0].hide_render=True; HALO.o.hide_render=RAY.o.hide_render=GM.o.hide_render=True; o=talk(t,'ten'); a=ST('ten')-.05; q=max(0,t-a); arms(HERO,(.2,.03),(1.15+.25*sin(pi*min(1,q/.2)),-.12),.5,1.25); P(HERO,'head',.04-.08*sin(pi*min(1,q/.8)),.05,.05); face(HERO,t,open=.9*o,smile=.5)
    h=V(hand(HERO,'R')); COIN.hide_render=False; f=min(q,.8); COIN.location=h+V((.25,-.1,.45+max(0,6.2*f-7.75*f*f))); COIN.rotation_euler=(q*26 if q<.8 else 1.57,0,.4); COIN.scale=(1.15,)*3
    cam2((lerp(2.7,2.3,u),CY-4.4,4.6),(HX_+.5,CY-.2,4.5),38,(HX_+.5,CY-.4,4.7),2); key((3,CY-6,8),(HX_,CY,4.5),680); rim((HX_-4,CY+4,8),(HX_,CY,4.6),900,(1,.75,.45)); alight(0,tuple(COIN.location),60,GOLD)
def S_fallpay(t,u):   # ground level: a "victim" opens his eyes, sees the money, grins, plays dead again
    at('square','sun'); life(t,True,(0,1,2,7,9,10,12)); r=NP[0]; put(r,0,-6,.06,dir=(-1,0),sc=1.05); idle(r,t,.2); falling(r,t,0); a=TS[TI['fallpay']]; k=ss(t,a+.08,a+.26)*(1-ss(t,a+.82,a+.95)); P(r,'head',.0,0,1.15*k); arms(r,(0,.03),(.15,1.2),.05,.3); face(r,blink=1-k,smile=1.4*ss(t,a+.3,a+.5),wide=.6*k); BAG.hide_render=False; BAG.location=(6.7,-7.4,.06); BAG.rotation_euler=(0,0,-.6); BAG.scale=(.95,)*3
    put(NP[7],8.2,-1.2,.06,dir=(-1,.4),sc=1); falling(NP[7],t,0); hero(t,0,2,(0,-1)); HERO.children[0].hide_render=True; cam2((lerp(4.4,4.9,u),-12.6,2.3),(5.5,-6,1.05),34,(4.8,-6.4,.8),2.4); lights(4.5,-6,.9); alight(0,(5.4,-9,1.5),130,GOLD)
def S_laugh(t,u):
    at('square','sun'); pair(t,(7,14,5,2,9,10,13),.9); HERO.children[0].hide_render=True; put(MAYOR,MX,CY,.06,dir=(-.75,-1),sc=1.15); laugh(MAYOR,t); face(MAYOR,smile=1.5,open=1.1+.4*sin(t*15),blink=.85); P(MAYOR,'torso',-.24+.06*sin(t*15)); cam2((lerp(-.6,.1,u),CY-8.4,3.0),(MX-.1,CY,4.2),33,(MX,CY-.5,4.5),2.4,.05); lights(MX,CY,.9)
def S_you(t,u):   # leans right into the hero's space
    at('square','sun'); pair(t,(2,9,10,7,14,5),.6); k=ss(t,ST('you')-.1,ST('you')+.2); o=talk(t,'you'); P(MAYOR,'torso',.34*k,.06*k); P(MAYOR,'head',-.12*k,.12*k); arms(MAYOR,(-.4*k,.25),(-.4*k,.25),.6,.6); face(MAYOR,t,smile=.9,open=1.1*o,angry=.5); cam2((HX_-3.9,CY-3.6,5.8),(MX-1.2,CY,4.4),lerp(38,41,u),(MX-1,CY-.3,4.6),1.8); key((-2,CY-7,8),(MX,CY,4.5),480); rim((MX+4,CY+5,8),(MX,CY,5),700,GOLD)
def S_him(t,u):   # the smile that worries the Mayor
    k=ss(t,ST('him')+.1,EN('stand')); at('square','sun','doom',.28*k); pair(t,(0,1,3,4,2,9,10),.3); MAYOR.children[0].hide_render=True; HALO.o.hide_render=RAY.o.hide_render=GM.o.hide_render=True; o=talk(t,'him')+talk(t,'stand'); h=ss(t,ST('him')+.25,EN('him')); P(HERO,'torso',.06*h); P(HERO,'head',.10*h,.05,.10-.15*h); face(HERO,t,open=.85*o,smile=1.1*ss(t,ST('stand')+.3,EN('stand')+.1),angry=.35*h)
    cam2((lerp(2.2,.9,ss(u,0,1)),CY-lerp(3.9,3.0,ss(u,0,1)),4.7),(HX_+.1,CY,4.75),44,(HX_+.4,CY-.4,4.8),1.8); key((3,CY-6,8),(HX_,CY,4.5),680*(1-.4*k)); rim((HX_-4,CY+4,8),(HX_,CY,4.6),900+700*k,tuple(lerp(a,b,k) for a,b in zip((1,.75,.45),VIO)))
def S_smile(t,u): S_him(t,.7+.3*u)
def S_point(t,u):
    k=ss(t,ST('point')-.1,ST('point')+.6); at('square','sun','doom',.28+.5*k); pair(t,(2,9,10,0,1),.35); put(HERO,HX_+.6,CY,.06,dir=(.05,-1),sc=1.05); idle(HERO,t,.3); a=pop(t,ST('point')+.05,.35); arms(HERO,(.2,.03),(.25*a,1.5*a),.5*(1-a),.5*(1-a)); P(HERO,'head',0,0,-.55*a); face(HERO,t,lookL=.8*a,angry=.3); stand_mayor(t,MX,CY,(-1,-.5)); q=ss(t,ST('point')+.25,ST('point')+.5); face(MAYOR,wide=1.5*q,open=.9*q,sad=q); P(MAYOR,'torso',-.12*q); arms(MAYOR,(.3,.3*q),(.3,.3*q),.8,.8)
    w=ss(t,TS[TI['king']]-.16,TS[TI['king']]); cam2((lerp(-.4,-1.0,u),CY-12.8,3.2),(lerp(-1.3,-15,w*w),CY,4),28); lights(0,CY,.8); beam(-24,40,5,.5*k,VIO); alight(1,(-9,CY-2,6),2600*k,VIO)
def S_king(t,u):   # low, wide, thunder: he looks terrifying
    at('ruins','doom'); shaky(t,.12,face_=0) if 0 else shaky(t,.12,angry=1.2,smile=.2); doom(t); plates(t,.15,.3); beam(0,14,4,.55,VIO); rim((5,12,16),(0,0,8),5200,VIO); key((-7,-11,10),(0,0,6),1300,(.62,.55,1)); storm(t,0,30,26,75,1.4); risen(t,.8); k=ss(u,-.2,1); cam2((lerp(-5.5,-3.0,k),lerp(-18,-15.5,k),1.3),(0,0,lerp(6.3,6.9,k)),27); tag('king',KING,1.5*pop(t,TS[TI['king']]+.1,.3),7.5)
def sad_king(t,k=1,**f): shaky(t,k,**dict(dict(sad=1.4,wide=.9,frown=1.0,open=.35+.25*abs(sin(t*21))),**f)); sweat(t,KING)
def S_shaking(t,u):   # ...and then you see his knees
    at('ruins','doom'); sad_king(t,1.35); doom(t,1,.5); plates(t,.3,1); k=ss(u,.0,1); key((-6,-11,9),(0,0,7),1500,(.7,.62,1)); rim((6,8,14),(0,0,8),4200,VIO); risen(t,.6); cam2((lerp(2.6,1.6,k),-12.4,lerp(2.6,6.9,ss(u,.05,.75))),(0,0,lerp(1.8,7.4,ss(u,.05,.75))),34,(0,-1,5),4)
def S_cracks(t,u):   # his boots, the stone, the light underneath
    at('ruins','doom'); a=ST('cracks'); k=ss(t,a+.1,EN('cracks')+.1); sad_king(t,1.5); doom(t,1,.5); plates(t,.3+1.0*k,1.4); cracks(.05+.95*k,(1.5+.5*sin(t*15))*(.5+k*.7)); tint(M_['crk'],(.45,.05,1)); risen(t,.4+1.6*k,2,8); puff(t,[(a+.35,1,-2,3),(a+.8,-2,-3,3)],.6); E['under'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1.2+4*k
    alight(0,(0,-3,1.0),1500*k*(.7+.3*sin(t*19)),VIO); key((-5,-9,7),(0,-1,1.5),900,(.7,.62,1)); rim((5,7,8),(0,0,2),2500,VIO); cam2((lerp(3.8,2.6,ss(u,0,1)),lerp(-11.0,-13.0,u),lerp(2.4,5.6,ss(u,0,1))),(0,-1.6,lerp(1.1,.5,u)),lerp(42,34,ss(u,0,1)))
RH,RM=(-2.5,-10.6),(2.9,-11.2)
def duo(t,k=1.2,ck=1): at('ruins','doom'); sad_king(t,k); plates(t,1,1); cracks(1,.75+.2*sin(t*15)); tint(M_['crk'],(.45,.05,1)); risen(t,1.4,3,6.5); hero(t,*RH,(.12,1)); stand_mayor(t,*RM,(-.1,1)); galpha(SM['g'],.3*ck*(.5+.5*(sin(t*31)>-.2)),6); galpha(SM['v'],0)
def S_if(t,u):   # from behind the King's knees: two small men who understand
    duo(t); fog(t,0,-14,16,.7); o=talk(t,'if'); k=ss(t,ST('if')-.3,ST('if')+.1); face(HERO,t,open=.9*o,angry=.3); P(HERO,'head',-.12,0,-.2*k); face(MAYOR,wide=1.3,open=.4,sad=1); P(MAYOR,'head',-.28); sweat(t,MAYOR); arms(MAYOR,(.9,-.1),(.9,-.1),1.5,1.5)
    cam2((lerp(4.3,3.9,u),.8,lerp(2.0,2.2,u)),(-.1,-10.7,3.7),27,(-1.5,-10.5,4),3.2); key((-1,-3,8),(0,-10.6,4),1100,(.75,.62,1)); rim((-6,-17,8),(-.5,-10.6,4.5),2200,(.8,.5,1)); alight(0,(0,-6,1),500,VIO)
def S_breaks(t,u):   # what would happen to the square
    a=ST('breaks'); k=ss(t,a,a+.9); at('square','sun','doom',.86+.14*k); life(t,True); j=.12*k
    for i,o in enumerate(TW.SET['square']):
        if o.name.startswith(('SqHouses','SqHall','SqFountain','SqProps')): o.location=(j*sin(t*47+i*2),0,j*.6*sin(t*53+i)); o.rotation_euler=(0,.006*k*sin(t*31+i),0)
    cracks(k,2.4+.6*sin(t*19)); tint(M_['crk'],(.45,.05,1)); risen(t,2.2*k,3,16); storm(t,0,40,34,75,k); puff(t,[(a+.2,-8,6,7),(a+.4,9,2,7),(a+.6,0,-5,6)],1.6); alight(0,(0,0,3),7000*k*(.7+.3*sin(t*23)),VIO); alight(1,(-14,14,5),4000*k,VIO); cam2((lerp(-7,-3,u),-25,lerp(9,11.5,u)),(0,12,6.5),25,None,2,.03*sin(t*9)*k)
def S_back(t,u):   # his gold is running out
    duo(t,1.2,1-ss(u,.3,.9)); fog(t,0,-14,16,.7); a=ST('back'); k=ss(t,a+.05,a+.8); y=RM[1]-2.6*k; put(MAYOR,RM[0],y,.06,dir=(-.1,1),sc=1.15); walk(MAYOR,-k*2.6*1.65,.42 if k<1 else .0); face(MAYOR,wide=1.5,open=.7,sad=1.3); P(MAYOR,'torso',-.16); P(MAYOR,'head',-.12); arms(MAYOR,(1.2,.25),(1.2,.25),.9+.05*sin(t*40),.9); sweat(t,MAYOR); face(HERO,t); P(HERO,'head',-.05,0,-.5*k)
    motes(GM,t,RM[0],y,0,1.6,4,.09,.5,1-ss(u,.2,.8)); cam2((lerp(4.2,4.8,u),-2.2,1.8),(1.6,-12.5,3.6),31,(RM[0],y,4),3); key((1,-4,8),(2,-12,4),1200,(.75,.62,1)); rim((-5,-19,8),(2,-12,4.5),2200,(.8,.5,1)); tag('mayor2',MAYOR,.9*pop(t,a+.45,.3),6.8)
def S_keep(t,u):
    duo(t,1.2,0); y=RM[1]-2.6; put(MAYOR,RM[0],y,.06,dir=(-.25,1),sc=1.15); idle(MAYOR,t); o=talk(t,'keep'); q=.05*sin(t*38); P(MAYOR,'torso',.12+.08*o,q*.5); P(MAYOR,'head',-.05,.08*sin(t*13)); arms(MAYOR,(2.2+.25*sin(t*17),.35),(2.2+.25*sin(t*17+1.5),.35),.9,.9); face(MAYOR,wide=1.5,sad=1.5,open=.5+1.1*o); sweat(t,MAYOR); HERO.children[0].hide_render=True
    cam2((lerp(1.9,2.1,u),lerp(-7.4,-8.2,ss(u,0,1)),4.4),(RM[0],y,4.9),40,(RM[0],y+.5,5.2),2.2,.05); key((0,-6,8),(RM[0],y,4.8),700,(.85,.75,1)); rim((6,-19,8),(RM[0],y,5),1600,VIO)
def S_look1(t,u):   # over the King's shoulder, down at the hero
    duo(t,1.1,0); stand_mayor(t,RM[0]+1,RM[1]-2.6,(-.2,1)); face(MAYOR,t,wide=1.2,sad=1.2,open=.3); put(HERO,-.6,-10.2,.06,dir=(0,1),sc=1.05); idle(HERO,t,.3); k=ss(t,ST('look1')+.05,ST('look1')+.6); P(HERO,'head',-.42*k); arms(HERO,(.2,.03),(.2,.03),.5,.5); face(HERO,t,wide=.3*k); cam2((lerp(6.4,6.0,u),1.2,9.6),(.5,-9.8,3.9),31,(-.6,-10.2,4.5),3.2); key((-3,-4,10),(-.6,-10.2,4),1300,(.78,.68,1)); rim((-5,-17,8),(-.6,-10.2,4.5),2200,(.8,.5,1)); goose(t,-3.4,-11,.06,pi-.2)
def S_look2(t,u):   # and back up at him
    at('ruins','doom'); k=ss(t,ST('look2'),ST('look2')+.45); sad_king(t,1-.45*k,open=.1,wide=.9+.4*k,frown=.8); P(KING,'head',.10+.30*k); doom(t,1,.4); plates(t,1,.8); risen(t,1.4); put(HERO,-3.6,-10.6,.06,dir=(.25,1),sc=1.05); idle(HERO,t,.3); P(HERO,'head',-.3); key((-6,-11,10),(0,0,7.5),1500,(.7,.62,1)); rim((6,8,14),(0,0,8),4200,VIO); cam2((lerp(-1.7,-1.5,u),-16.8,4.2),(-.6,0,lerp(6.3,6.7,u)),32,(0,-1,8),3.4)
def S_raise(t,u):   # his face fills the frame; a very polite giant
    at('ruins','doom'); a,b=T['raise']; o=talk(t,'raise'); sad_king(t,.45,open=1.2*o,wide=.9-.3*ss(t,b,b+.3),sad=1.3,frown=.5*(t>b),smile=0); P(KING,'head',.30+.05*o,.10*ss(t,a-.1,a+.2)); doom(t,.6,.25); plates(t,1,.5); key((-5,-12,10),(0,0,8),1300,(.78,.68,1)); rim((6,8,14),(0,0,8.5),4200,VIO); cam2((lerp(-.9,-.5,u),lerp(-10.6,-9.5,ss(u,0,1)),6.6),(0,-.6,8.0),36,(0,-1.2,8),2.6)
def S_end(t,u):   # nobody speaks. the Mayor finally falls, for free
    a=EN('raise')+.8; duo(t,1.1,0); fog(t,0,-14,16,.7); face(HERO,blink=max(0,1-abs(t-a-.05)/.09),wide=.25); P(HERO,'head',-.1,0,.3*ss(t,a+.75,a+1.05)); stand_mayor(t,RM[0],RM[1],(-.1,1)); face(MAYOR,wide=1.5,open=.9,sad=1.2); P(MAYOR,'head',-.25); falling(MAYOR,t,a,-1,.55); puff(t,[(a+.57,RM[0],RM[1]-3,3.6)]); goose(t,-6.0,-10.6,.06,pi-.5)
    cam2((lerp(4.2,3.8,u),.9,2.4),(-.3,-10.9,3.2),27,(-2,-10.6,4),4); key((-1,-3,8),(0,-10.6,4),1200,(.78,.66,1)); rim((-6,-17,8),(-.5,-10.6,4.5),2200,(.8,.5,1)); alight(0,(0,-6,1),500,VIO); tag('hero',HERO,.85)
SHOTS=[(0,S_town),(ST('aura')-.12,S_life),(ST('gold')-.12,S_gold),(ST('stomp')-.15,S_stomp),(ST('fell')-.18,S_fell),(ST('fell')+.40,S_dock),(ST('guards')-.12,S_guards),(ST('baker')-.12,S_baker),(ST('bully')-.12,S_bully),(ST('every')-.12,S_every),(ST('except')-.2,S_except),(ST('why')-.3,S_why),(ST('because')-.15,S_pay),(EN('pay')+.22,S_silence),(ST('what')-.08,S_what),(ST('ten')-.15,S_ten),(ST('fall')-.12,S_vault),(ST('fall')+.72,S_fallpay),(ST('ha')-.12,S_laugh),(ST('you')-.1,S_you),(ST('him')-.15,S_him),(ST('stand')-.12,S_attic),(EN('stand')+.04,S_smile),(ST('point')-.2,S_point),(ST('point')+.78,S_king),(ST('shaking')-.12,S_shaking),(ST('cracks')-.12,S_cracks),(ST('if')-.2,S_if),(ST('breaks')-.12,S_breaks),(ST('back')-.15,S_back),(ST('keep')-.1,S_keep),(ST('look1')-.2,S_look1),(ST('look2')-.18,S_look2),(ST('raise')-.25,S_raise),(EN('raise')+.62,S_end)]
TS=[a for a,_ in SHOTS]+[END]; TI={f.__name__[2:]:i for i,(_,f) in enumerate(SHOTS)}
if __name__=='__main__': main(SHOTS,TS)
