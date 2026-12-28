"""THE BOY WHO CHALLENGED THE GODS, shot by shot. film4.py render OUT START END STEP [scale%] | film4.py times OUT t,t,t [scale%]"""
from world4 import *
from moves import *
from stage import _v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing
import world4
from world4 import _pos
build()
# ================================================================ who
def cast(r,sc,bulk=1): r['s']=len(CASTL)*.37+.2; r['sc']=sc; r['ax']=1.0+.5*bulk+.01; r.rotation_mode='XYZ'; CASTL.append(r); return r
KA=cast(K.hero(),1.); MO=cast(K.mother(),1.0,.92); FA=cast(K.father(),1.22,.98); CH=cast(K.champion(),1.72,1.28); WA=cast(K.war(),1.82,1.25); DE=cast(K.destruction(),1.62,.80); TM=cast(K.timegod(),1.66,.98); JU=cast(K.judgment(),1.95,1.12); VI=[cast(K.folk(i),(.95,.93,.92,1.05,.95,1.0,.66,.68)[i],1.12 if i==3 else 1) for i in range(8)]; FARMER,CARRIER,ELDER,SMITH,WASHER,HUNTER,GIRL,BOY=VI
LIT=bpy.data.materials['eye_lit'].node_tree.nodes['Principled BSDF'].inputs
def lit(c,e): LIT['Base Color'].default_value=(*c,1); LIT['Emission Color'].default_value=(*c,1); LIT['Emission Strength'].default_value=e
def _gh(i):
    m=energy('ghost%d'%i,lambda:(_facing(.35)*.75*_val('al',1.)+_val('al2',.12),_rgb('col',(.62,.80,1)),_val('e',1.5))); a=KA.copy(); o=KA.children[0].copy(); o.data=o.data.copy(); SC.collection.objects.link(a); SC.collection.objects.link(o); o.parent=a; o.name='ghost%d'%i; [setattr(q,'object',a) for q in o.modifiers if q.type=='ARMATURE']
    for j in range(len(o.data.materials)): o.data.materials[j]=m
    o.visible_shadow=False; CASTL.append(a); return a,m
GH=[_gh(i) for i in range(3)]
def ghosts(t,f,dt=(.05,.10,.16),col=(.62,.80,1),al=.8):   # where he was a moment ago
    for (g,m),d,i in zip(GH,dt,range(3)): f(g,t-d); setm(m,al=al*(1-.25*i),al2=.10*al,col=col)
def say(r,t,*lines,**k):   # whoever has the line opens his mouth
    o=max([talk(t,l) for l in lines] or [0]); face(r,t,open=min(1,o*k.pop('amp',.85)),**k)
# ================================================================ what they throw at each other
FIRE=((.75,.03,.01),(1,.20,.02),(1,.72,.22)); GOLDF=((.75,.30,.03),(1,.62,.14),(1,.95,.72)); VIOF=((.12,.01,.30),(.42,.06,.95),(.92,.72,1)); WHF=((.25,.42,.85),(.70,.86,1),(1,1,1))
AW=Aura('AuraWhite',(.42,.68,1)); AG=Aura('AuraGold',(1,.56,.10),(1,.96,.80),2.0); AR=Aura('AuraRed',(1,.12,.02),(1,.70,.25)); AV=Aura('AuraViolet',(.46,.08,1),(.95,.75,1)); AB=Aura('AuraBlue',(.06,.34,1),(.75,.92,1))
FR=Tongues('FireRed',44,FIRE); F2=Tongues('FireTwo',30,FIRE); FG=Tongues('FireGold',44,GOLDF); FV=Tongues('FireViolet',30,VIOF); FW=Tongues('FireWhite',40,WHF,1.7); FBR=Tongues('Braziers',32,GOLDF,1.6)
DUST=((.34,.26,.20),(.66,.54,.42),(.95,.86,.72)); DARK=((.05,.045,.05),(.16,.14,.15),(.34,.30,.30)); PU=Puffs('Dust',30,DUST); P2=Puffs('Dust2',26,DUST); PD=Puffs('Smoke',26,DARK); PC=Puffs('Chimney',28,((.56,.45,.36),(.84,.74,.62),(1,.93,.82)),.75); PB=Puffs('Blast',30,((.75,.10,.02),(1,.45,.08),(1,.95,.7)),2.0)
S1=Shards('Stone1',80,mat('r_stone',(.40,.34,.29),.9)); S2=Shards('Stone2',70,mat('a_ivory',(.82,.75,.63),.5)); SG=Shards('GoldShards',90,mat('gold',(1,.62,.12),.25,metal=.9),False); SB=Shards('ClockShards',90,mat('t_blue',(.08,.45,1),.4,emit=1.8),False); SV=Shards('VoidShards',50,mat('d_violet',(.50,.08,1),.4,emit=2.0),False)
RW=Ribbon('TrailWhite',10,26,(.45,.72,1),2.4,1); RG=Ribbon('TrailGold',26,34,(1,.55,.08),2.4,1); RR=Ribbon('TrailRed',10,26,(1,.14,.02),2.4,1,(1,.8,.3)); RV=Ribbon('TrailViolet',12,26,(.45,.06,1),2.4,1,(1,.8,1)); RB=Ribbon('TrailBlue',10,26,(.05,.35,1),2.4,1,(.8,.95,1)); RT=Ribbon('Roots',90,18,(1,.52,.06),3.0,0)
MW=Motes('MWhite',70,(.80,.90,1)); MG=Motes('MGold',130,(1,.62,.16)); MV_=Motes('MViolet',60,(.55,.12,1)); ME=Motes('Ember',60,(1,.28,.04)); MB=Motes('MBlack',60,(.0,.0,.0),0); MS=Motes('Straw',60,(.80,.62,.30),.3)
BG=Solid('BeamGold','tube',(1,.60,.12),(1,.97,.84),2.2); BV=Solid('BeamViolet','tube',(.42,.05,1),(1,.80,1),2.2); BW=Solid('BeamWhite','tube',(.45,.70,1)); BR=Solid('BeamRed','tube',(1,.14,.02),(1,.75,.3),2.0); BB=Solid('BeamBlue','tube',(.05,.35,1),(.8,.95,1),2.0)
R1=Solid('RingA','ring',(.9,.72,.45),e=1.6); R2=Solid('RingB','ring',(1,.58,.12),(1,.95,.8),2.0); R3=Solid('RingC','ring',(.5,.75,1),e=1.8); DG=Solid('DomeGold','dome',(1,.56,.10),(1,.96,.8),1.9); DW=Solid('DomeWhite','dome',(.50,.74,1),e=1.7); DV=Solid('DomeViolet','dome',(.45,.06,1),(1,.8,1)); OG=Solid('OrbGold','orb',(1,.58,.10),(1,.98,.88),2.4); OV=Solid('OrbViolet','orb',(.40,.05,1),(.02,.0,.05),1.8); OW=Solid('OrbWhite','orb',(.55,.78,1),e=2.0)
G_=(1,.58,.12); Bl=(.06,.36,1); Vi=(.45,.07,1); Re=(1,.16,.03); sg=W+'/signs/'
CALL=Seal('SCall',sg+'call.png',G_,2.6); JS=[Seal('SJudge%d'%i,sg+'judge.png',G_,2.2) for i in range(4)]; CR_=Seal('SCrest',sg+'crest.png',(1,.66,.22),2.6); WS=Seal('SWar',sg+'war.png',Re,2.2); VS=[Seal('SVoid%d'%i,sg+'void.png',Vi,2.2) for i in range(2)]; CL=[Seal('SClock%d'%i,sg+'clock.png',Bl,2.0) for i in range(3)]; HA=[Seal('SHand%d'%i,sg+'hand.png',(.5,.8,1),3.0) for i in range(4)]
CN=Chains('Chains',16,44,mat('chain',(1,.60,.14),.25,metal=.7,emit=.55))
class Clocks:   # hundreds of them, one drawing
    def __init__(s,n):
        q=np.random.default_rng(5); s.n=n; s.u=q.random((n,8)); M=C.Mesh(); m=CL[0].m.copy(); m.name='clockfield'; s.m=m; [M.add([(0,0,0)]*4,[[0,1,2,3]],m,'x') for _ in range(n)]; s.o=fxo(M,'ClockField'); attr(s.o,'uv',np.tile([(0,0,0),(1,0,0),(1,0,1),(0,0,1)],(n,1)))
    def set(s,t,c,r0,r1,h0,h1,size=1.6,k=1,al=1,spin=.5):
        u=s.u; a=u[:,0]*2*pi+t*.05*(u[:,1]-.5)*spin*2; R=r0+(r1-r0)*u[:,2]; p=np.stack([c[0]+np.cos(a)*R,c[1]+np.sin(a)*R,c[2]+h0+(h1-h0)*u[:,3]],1); z=size*(.45+1.6*u[:,4]**2)*np.clip(k*1.9-u[:,5],0,1); y=a+pi/2+(u[:,6]-.5)*1.1; w=t*spin*(u[:,7]-.5)*3; X_=np.stack([np.cos(y),np.sin(y),0*y],1); Z=np.array([0,0,1.]); q=[]
        for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1)): A=sx*np.cos(w)-sz*np.sin(w); B_=sx*np.sin(w)+sz*np.cos(w); q.append(p+(X_*A[:,None]+Z*B_[:,None])*z[:,None])
        s.p=p; s.o.data.vertices.foreach_set('co',np.stack(q,1).ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False; setm(s.m,t=t,al=al,open=1.)
CF=Clocks(190)
TG=K.titan(energy('titan_light',lambda:((_facing(.42)*.95+.04)*_val('al',1.)*(1-_noise(_v(*_pos()[1]),.10,3)*.45),_mixc(_facing(.3).step(.45,.9),_rgb('col',(1,.50,.08)),_rgb('core',(1,.95,.78))),_val('e',2.0))))[0]; TG.name='TitanLight'; TG.visible_shadow=False; FX.append(TG)
def _sword():   # as long as a house, forged from one flame
    M=C.Mesh(); d=mat('w_iron',(.05,.035,.035),.4,metal=.8); g=mat('w_gold',(.95,.50,.12),.28,metal=.95); h=zf=K.zblend('w_blade',(1,.62,.16),(.75,.03,.005),1.5,10.5,2.6)
    vs=[]; n=22
    for i in range(n): z=1.2+9.8*i/(n-1); w=(.62+.30*sin(i*.9)*.5+.55*(i/(n-1)))*(1 if i<n-4 else (n-1-i)/3.6+.02); c=.35*sin(i*.55); vs+=[(c-w,0,z),(c,-.20*min(1,w+.1),z),(c+w*(1.0+.25*(i%3==0)),0,z+.25*(i%3==0)),(c,.20*min(1,w+.1),z)]
    M.add(vs,[[4*i+j,4*i+(j+1)%4,4*i+4+(j+1)%4,4*i+4+j] for i in range(n-1) for j in range(4)],h,'x'); M.tube([(0,0,-2.0),(0,0,1.2)],.17,d,'x',n=8); [M.tube([(0,0,-1.6+.4*i),(0,0,-1.5+.4*i)],.22,g,'x',n=8) for i in range(7)]; M.ball((0,0,-2.2),.36,g,'x'); add(M,horn([(-.2,0,1.1),(-1.3,0,1.2),(-1.9,0,2.1)],.32,0,8,10),g,'x'); add(M,horn([(.2,0,1.1),(1.3,0,1.2),(1.9,0,2.1)],.32,0,8,10),g,'x'); M.ball((0,-.2,1.2),.34,mat('w_bolt',(1,.55,.08),.4,emit=2.2),'x'); return fxo(M,'BladeWar',True)
SWD=_sword()
def sword(t,sc=1.5,al=1):   # held in both fists; the fire runs off its edge
    p=fist(WA); q=WA.matrix_world.to_3x3()@(WA.pose.bones['armL.R'].matrix@WA.pose.bones['armL.R'].bone.matrix_local.inverted()).to_3x3(); d=(q@V((0,-1,.12))).normalized(); s=(q@V((1,0,0))).normalized(); u=d.cross(s); SWD.matrix_world=Matrix.Translation(p)@Matrix(((s.x,u.x,d.x),(s.y,u.y,d.y),(s.z,u.z,d.z))).to_4x4()@Matrix.Scale(sc,4); SWD.hide_render=al<.02
    n=26; k=FR.r[:n]; z=(2+9*k[:,0])*sc; FR.set(t,np.array(p)[None]+np.array(d)[None]*z[:,None]+np.array(s)[None]*((k[:,1]-.5)*1.5*sc)[:,None]*0+(k[:,2:5]-.5)*.5,(1.5+1.8*k[:,5])*sc*.7*al,.42*sc,lean=tuple(-np.array(d)*.1),al=.9); return p,d
def bell():
    M=C.Mesh(); g=gold(); lathe(M,(0,0,0),[(0,9.6),(1.6,9.4),(2.9,8.6),(3.4,7.0),(3.7,4.5),(4.5,2.2),(6.2,.4),(6.4,0),(5.8,.1),(4.0,2.4),(3.2,4.6)],g,48); [M.tube([(cos(a)*r_,sin(a)*r_,z) for a in[i*pi/20 for i in range(41)]],.14,dgold(),'x',n=6) for z,r_ in((1.6,4.95),(2.2,4.6),(6.8,3.5),(7.4,3.4))]; [M.ball((cos(a)*4.05,sin(a)*4.05,4.0),.42,dgold(),'x',(1,1,1.6)) for a in[i*pi/8 for i in range(16)]]; M.tube([(0,0,8),(0,0,.4)],.25,iron(),'x',n=8); M.ball((0,0,-.2),1.1,iron(),'x'); o=static(M,'Bell'); o.rotation_mode='XYZ'; MV['bell']=place('bell',o); M=C.Mesh(); iv=mat('a_ivory',(.82,.75,.63),.5); [lathe(M,(s*11,-104,40),[(2.2,0),(1.7,1),(1.4,32),(2.1,33),(2.4,35),(0,37)],iv,20) for s in(-1,1)]; bx(M,(0,-104,72),(27,2.4,2.4),g,None,.4); [M.tube([(s*11+cos(a)*2.0,-104+sin(a)*2.0,58) for a in[i*pi/10 for i in range(21)]],.25,g,'x',n=6) for s in(-1,1)]; bx(M,(0,-104,39),(34,14,3),iv,None,.5); world4.put(M,'BellFrame','bell')
bell()
def _small(name,fn): M=C.Mesh(); fn(M); o=static(M,name); o.rotation_mode='XYZ'; return place(name,o)
BREAD=_small('bread',lambda M:(M.ball((0,0,0),.26,mat('crust',(.70,.38,.13),.75),'x',(1.2,.9,.7)),M.ball((.12,-.05,.02),.22,mat('crumb',(.90,.74,.48),.9),'x',(.6,.9,.62))))
HAMMER=_small('ladle',lambda M:(M.tube([(0,0,-1.5),(0,0,.4)],.05,oak2(),'x',n=6),M.ball((0,0,-1.6),.18,oak2(),'x')))
def birds(t,c,r=16,n=9,o=[None]):   # paper-thin, always turning
    if o[0] is None: M=C.Mesh(); m=mat('bird',(.10,.10,.13),.9); [M.add([(0,0,0)]*6,[[0,1,2],[0,3,1],[4,5,0]],m,'x') for _ in range(12)]; o[0]=fxo(M,'Birds')
    v=np.zeros((12,6,3)); q=random.Random(4)
    for i in range(n): a=t*.45+i*.62+q.random(); R=r*(.7+.5*q.random()); p=np.array([c[0]+cos(a)*R,c[1]+sin(a)*R,c[2]+3*sin(i*2.1)+sin(t*.8+i)]); d=np.array([-sin(a),cos(a),0]); s=np.array([cos(a),sin(a),0]); f=sin(t*9+i*1.7)*.55; b=p-d*.9; v[i]=[p+d*.7,b,p+s*1.5+[0,0,f],p-s*1.5+[0,0,f],b-d*.5+s*.3,b-d*.5-s*.3]
    o[0].data.vertices.foreach_set('co',v.ravel().astype(np.float32)); o[0].data.update(); o[0].hide_render=False
# ================================================================ where, and in what light
def m3(a,b,k): return tuple(mix(x,y,k) if isinstance(x,tuple) else lerp(x,y,k) for x,y in zip(a,b))
#       horizon        middle         top             nebula       nk  star  e    sun dir          power colour
MD=dict(
morn=((1,.66,.40),(.42,.60,.78),(.10,.26,.55),(1,.80,.60),.5,0.,.9,(1.0,.25,-.9),4.6,(1,.74,.46)),
omen=((.62,.36,.14),(.13,.12,.18),(.035,.035,.07),(.55,.38,.18),1.,0.,.55,(.5,.0,.2),1.3,(1,.72,.36)),
eve=((1,.52,.20),(.62,.46,.56),(.16,.20,.44),(1,.62,.40),.8,.25,.85,(1.15,.2,.95),4.8,(1,.58,.26)),
gold=((1,.74,.46),(.46,.52,.82),(.10,.14,.42),(.95,.6,.9),.8,.6,.9,(.9,.15,-.6),4.4,(1,.84,.6)),
hush=((.80,.62,.46),(.30,.32,.48),(.06,.08,.22),(.6,.5,.7),.7,.6,.7,(.9,.15,-.6),3.0,(1,.84,.66)),
white=((.80,.90,1),(.30,.42,.66),(.05,.09,.24),(.80,.90,1),1.,.8,.75,(.9,.2,-.6),3.0,(.86,.93,1)),
god=((.95,.24,.10),(.30,.05,.13),(.045,.008,.05),(.75,.10,.35),1.,.7,.62,(.95,.2,-.7),3.0,(1,.56,.36)),
ruin=((.62,.24,.12),(.16,.07,.12),(.02,.015,.05),(.45,.12,.16),1.,.8,.55,(.95,.2,-.7),2.4,(1,.62,.42)),
true=((1,.80,.42),(.62,.42,.24),(.16,.10,.12),(1,.74,.34),1.,.8,.72,(.85,.2,-.6),3.4,(1,.86,.56)),
violet=((.50,.10,.80),(.17,.03,.36),(.02,.004,.07),(.62,.16,1),1.,1.,.62,(.9,.2,-.7),2.4,(.86,.66,1)),
blue=((.16,.42,.85),(.04,.10,.32),(.008,.018,.08),(.12,.42,1),1.,1.,.62,(.9,.2,-.7),2.2,(.60,.80,1)),
law=((.30,.27,.25),(.055,.052,.062),(.008,.008,.014),(.32,.28,.24),1.,.35,.60,(.95,.1,1.3),3.6,(1,.95,.86)),
hall=((.10,.05,.14),(.05,.03,.12),(.01,.01,.04),(.9,.4,.6),1.,1.,1.2,(.9,.2,.4),2.5,(1,.8,.5)),
void=((.030,.020,.022),(.012,.009,.016),(.002,.002,.008),(.50,.28,.10),.45,1.,1.,(.6,.2,.2),.5,(1,.8,.5)),
loom=((.42,.34,.95),(.12,.09,.42),(.02,.015,.12),(.55,.45,1),1.,1.,1.,(.9,.2,-.6),3.0,(.82,.86,1)))
def mood(t,a,b=None,k=0): q=MD[a] if b is None else m3(MD[a],MD[b],min(1,max(0,k))); sky(*q[:7],t); sun(*q[7:])
def ar(t,a='gold',b=None,k=0,ruin=0,up=(0,),crowd=.25,extra=()):   # up: pillars still standing in the ruin
    show('heaven','arena','floor','guard',*(('floormid','guardx') if not ruin else ('ruin',)),*[('pil%d' if not ruin or i in up else 'pilb%d')%i for i in range(8)],*extra); mood(t,a,b,k); setm(MV['inlay'],e=.9)
    for i,o in enumerate(MV['crowd']): o.location.z=crowd*abs(sin(t*(5.2+.3*i)+i*1.1)); o.rotation_euler.z=.004*sin(t*1.3+i)
    for l,f in((MV['isles'],1.6),(MV['terr'],.8)):
        for o,z,i in l: o.location.z=z+f*sin(t*.5+i*1.7)
    for o,p,y in MV['ban']: wave(o,t,p,6.0,13,y-pi/2,.55,y*3)
    z=np.array(MV['braz']); FBR.set(t,np.repeat(z,2,0)+[(0,0,0),(.35,.1,-.1)]*16,2.7,.85,al=.9)
def vil(t,a='morn',b=None,k=0,wind=0,smoke=1):
    show('village'); mood(t,a,b,k); hens(t)
    for i,o in enumerate(MV['trees']): o.rotation_euler.x=.012*(1+4*wind)*sin(t*(1.2+wind)+i); o.rotation_euler.y=.014*(1+4*wind)*sin(t*(1.5+wind)+i*1.3)
    for o,p in MV['wash']: wave(o,t*(1+wind),(p[0],11.2,5.75),1.5,2.3,0,.25+.5*wind,p[0])
    ch=[(9.2,3,-pi/2,0),(-10.5,1,pi/2,1),(10.2,14,-pi/2,2),(-10.2,13,pi/2,0)]; ps,sz,ag=[],[],[]
    for j,(x,y,a_,kd) in enumerate(ch):
        c=MV['chim'][kd]; X0,Y0=x+cos(a_)*c[0]-sin(a_)*c[1],y+sin(a_)*c[0]+cos(a_)*c[1]
        for i in range(7): f=(t*.13+i/7+j*.03)%1; ps.append((X0+1.8*f*f*3+.4*sin(i*2+f*5),Y0+1.0*f,c[2]+6.5*f)); sz.append(.35+1.15*f); ag.append(.25+f*.75)
    if smoke: PC.set(ps,np.array(sz)*smoke,ag)
    x,y,z=MV['camp']; q=F2.r[:12]; F2.set(t,np.stack([x+(q[:,0]-.5)*1.1,y+(q[:,1]-.5)*1.1,q[:,2]*0+z],1),.7+.9*q[:,3],.26,al=.9); SETS['village']  # cooking fire
def hens(t,scare=0):
    for i,o in enumerate(MV['hens']): a=t*(.25+.1*i)+i*1.9; x,y=-1.8+sin(a)*2.2+(i%3)*1.1,-3.5+cos(a*.8+i)*3.4+i*.9; dx=cos(a); dy=-sin(a*.8+i)*.8; o.location=(x,y,hill(x,y)+.18*abs(sin(t*9+i))*(.35+scare)); o.rotation_euler=(.25*max(0,sin(t*2.2+i*2)),0,math.atan2(dx,-dy))
    g=MV['goat']; g.location=(-3.4,5.6,hill(-3.4,5.6)); g.rotation_euler=(.05*sin(t*1.3),0,.9+.25*sin(t*.5))
def work(r,t,x,y,yaw,rate=1.0,phase=0):   # lift, strike, let it settle
    f=(t*rate+phase)%1; v=track(f,[(0,B(t=(.05,0,0),r=(2.5,.1,0),er=.7,l=(.7,.05,0),el=.7)),(.35,B(t=(.45,0,.1),r=(.85,.05,0),er=.3,l=(.8,.05,0),el=.6),'i'),(.5,B(t=(.36,0,.1),r=(1.0,.05,0),er=.4,l=(.8,.05,0),el=.6)),(1,B(t=(.05,0,0),r=(2.5,.1,0),er=.7,l=(.7,.05,0),el=.7))]); pose(r,v); put(r,x,y,hill(x,y),yaw=yaw,sc=r['sc']); face(r,t); return f
def town_(t):   # a morning like every other
    y=-20+((t*1.5)%46); go(FARMER,y,-20,26,(-1.9,-20),(-1.9,26)); P(FARMER,'armU.R',.55); face(FARMER,t,smile=.5)
    y=24-((t*1.6+6)%44); go(CARRIER,-y,-24,20,(1.7,24),(1.7,-20)); P(CARRIER,'armU.L',1.15,-.1); P(CARRIER,'armU.R',1.15,-.1); P(CARRIER,'armL.L',.9); P(CARRIER,'armL.R',.9); face(CARRIER,t,smile=.6)
    work(SMITH,t,-4.4,-4.6,1.2,.8); pose(ELDER,alive(B(t=(.16,0,0),h=(-.1,0,.2+.3*sin(t*.4)),r=(.35,.05,0),er=.9,l=(.3,.1,0),el=.8),t,ELDER)); put(ELDER,3.7,6.4,0,yaw=-.9,sc=ELDER['sc']); face(ELDER,t,smile=.5)
    pose(WASHER,alive(B(t=(-.08,0,.2*sin(t*.7)),l=(2.4+.2*sin(t*1.7),.1,0),r=(2.4+.2*sin(t*1.7+1),.1,0),el=.4,er=.4,h=(-.3,0,0)),t,WASHER)); put(WASHER,1.2,9.9,hill(1.2,9.9),yaw=pi,sc=WASHER['sc']); face(WASHER,t,smile=.4)
    for i,r in enumerate((GIRL,BOY)): a=t*1.25+i*.75; x,y=.2+3.0*cos(a),-6.5+3.6*sin(a); run(r,t*11+i); put(r,x,y,hill(x,y)+.1*abs(sin(t*11+i)),yaw=math.atan2(-sin(a),-cos(a)*1.0),sc=r['sc']); face(r,t,smile=1,open=.5+.3*sin(t*7+i)); P(r,'armU.L',2.2+.4*sin(t*9)) if i else None
def rm(t,a='morn',b=None,k=0,fire=1):
    show('room'); mood(t,a,b,k); sun((1.1,0,-1.75),7*(1-.9*k),(1,.76,.5)); q=F2.r[:14]; F2.set(t,np.stack([(q[:,0]-.5)*2.4,6.55+q[:,1]*.25,.5+q[:,2]*.1],1),(.8+1.1*q[:,3])*fire,.34,al=.95); alight(0,(0,5.4,1.6),300*fire*(1+.15*sin(t*17)*sin(t*7)),(1,.42,.12)); MS.rise(t,(-2,0,1),6,6,.035,.05)
def hl(t,m='hall',fire=1):   # four thrones over the universe
    show('hall'); mood(t,m); x,y,z=MV['warfire']; q=FR.r; n=30; k=q[:n]; FR.set(t,np.stack([x+(k[:,0]-.5)*6.5,y+k[:,1]*.8,z-4+k[:,2]*4],1),(1.8+3*k[:,3])*fire,.75,al=.9)
    for i,o in enumerate(MV['dshard']): a=t*.35+i*.70; x,y,z=SEAT['dest']; o.location=(x+cos(a)*5.4,y+3+sin(a)*3.0,z+6+3.2*sin(i*2+t*.4)); o.rotation_euler=(t*.4+i,t*.3,i)
    for o,w in MV['tgear']: o.rotation_euler.y=t*.35*w
    [AL[j].__setattr__('location',p) for j,p in enumerate(())]
def seat(r,k,v='sit',t=0,**kw): x,y,z=SEAT[k]; pose(r,alive(v,t,r)); put(r,x,y+1.0,z+2.45-2*r['sc'],yaw={'war':.35,'dest':-.35,'time':-.6,'judge':0}[k],sc=r['sc'])
def throneset(t,j=1,who='wdtj'):
    if 'j' in who: seat(JU,'judge',B(t=(-.06,0,0),l=(.55,.15,0),r=(.55,.15,0),el=1.0,er=1.0,a=(1.5,.12),b=(1.5,.12),ka=1.45,kb=1.45),t); face(JU,t)
    if 'w' in who: seat(WA,'war',B(t=(.18,.1,.1),l=(.7,.25,0),r=(1.0,.1,0),el=.8,er=1.9,a=(1.5,.35),b=(1.5,.25),ka=1.4,kb=1.4,h=(-.05,0,0)),t); face(WA,t,angry=.5)
    if 'd' in who: seat(DE,'dest',B(t=(-.18,.12,0),h=(.05,.12,.1),l=(.45,.35,0),r=(1.25,.05,0),el=.5,er=1.95,a=(1.45,.02),b=(1.55,-.05),ka=1.5,kb=1.2),t); face(DE,t,smile=.5)
    if 't' in who: seat(TM,'time',B(t=(.10,0,0),l=(.7,.1,0),r=(.95,.12,0),el=1.1,er=.55,a=(1.5,.08),b=(1.5,.08),ka=1.45,kb=1.45),t); face(TM,t)
    x,y,z=SEAT['judge']; JS[0].set(t,(x,y+4.6,z+10),7.5,t*.12); x,y,z=SEAT['time']; CL[0].set(t,(x-4.5,y+3,z+12),2.2,0,face=-.3); HA[0].set(t,(x-4.5,y+2.9,z+12),2.0,-t*.9); CL[1].set(t,(x+4.6,y+2,z+9.5),1.7,0,face=-.6); HA[1].set(t,(x+4.6,y+1.9,z+9.5),1.5,t*1.7,face=-.6)
def vd(t,near=1):   # the dark, where everything he remembers floats
    show('void'); mood(t,'void'); setm(MV['water'],t=t*.12) if 't' in MV['water'].node_tree.nodes else None; SG.hang(t*.6,(0,8,1.2),26,15,.20,1,80,4); MG.rise(t,(0,6,0),22,12,.05,.03)
    for i,(o,m) in enumerate(MV['mem']): a=(-1.05,-.62,.62,1.05,.12)[i]; R=(15,20,20,15,30)[i]; o.location=(sin(a)*R,cos(a)*R,6.5+(0,4,3.4,.6,7)[i]+.4*sin(t*.5+i*1.4)); o.rotation_euler=(.06*sin(t*.4+i),.05*sin(t*.3+i),-a); o.scale=(2.0,)*3; setm(m,al=.85)
    d2('grade',mode='void',k=1.)
def crowd8(t,mode='cheer'):   # the ones who prayed for him
    for i,r in enumerate(VI):
        a=-pi/2+(i-3.5)*.055; cheer(r,t+i*.21) if mode=='cheer' else (idle(r,t),face(r,t,sad=1,wide=.6)); z=r.location.z if mode=='cheer' else 0; put(r,cos(a)*43.9,sin(a)*43.9,7.0+(.55*max(0,sin((t+i*.21)*6.5+r['s']*2.1)) if mode=='cheer' else 0),yaw=a-pi/2+pi+pi,sc=r['sc']*1.05)
SH=[]
def sh(t):
    def f(fn): SH.append((t,fn)); return fn
    return f
S_=ST; E_=EN
# ================================================================ 1. the village
v0=S_('@village')
@sh(v0)
def aerial(t,u):
    vil(t); town_(t); hens(t); birds(t,(2,4,30),17); e=u*u*(3-2*u); shoot(V((16,-66,46)).lerp(V((.8,-29,14.5)),e),V((-3,60,17)).lerp(V((3.5,8,4.6)),e),lerp(25,30,e),hand=.6); d2('rays',(-90,190,150),k=.45*(1-u*.4),col=(1,.80,.50))
@sh(v0+3.3)
def street(t,u):
    vil(t); town_(t); hens(t,.6); birds(t,(0,30,26),12); dol(u,(3.4,-16.0,1.9),(1.7,-13.6,2.6),(-1.0,0,4.4),(-1.5,3.5,5.4),26); d2('leaves',n=14,col=(.85,.62,.22),k=.7)
KP=(-1.3,2.55); MP=(1.05,2.65)
def kael_cook(t,v=None,**f): pose(KA,alive(v if v is not None else B(t=(.20,0,.1*sin(t*1.7)),h=(.10,0,.1),l=(.95,.02,-.2),r=(1.0+.12*sin(t*7),.02,.2),el=.75,er=.65+.25*sin(t*7)),t,KA)); put(KA,*KP,0,yaw=.0,sc=1.)
@sh(S_('m1')-.12)
def kitchen(t,u):
    rm(t); kael_cook(t); face(KA,t,smile=.5); s=t*2.6; pose(MO,B(t=(.18,0,.10*sin(s)),h=(.05,0,1.0*ss(t,S_('m1')-.1,S_('m1')+.35)),r=(1.15,.1,.25*sin(s)),l=(.35,.15,0),er=.35+.15*cos(s),el=1.3,a=(.05,.05),b=(-.05,.05))); put(MO,1.0,4.65,0,yaw=pi-.35,sc=1.); say(MO,t,'m1',smile=.7)
    dol(u,(-4.6,-9.6,4.6),(-2.6,-9.2,4.4),(-.2,2.5,3.5),(.1,2.5,3.5),36); lights((0,2.6,4.6),.35,1,(1,.8,.55),(1,.62,.35),.5); d2('steam',(0,6.2,3.0),k=.8); d2('rays',(-9.5,1,6),k=.5,col=(1,.82,.55))
@sh(S_('k1')-.12)
def k1(t,u): rm(t); kael_cook(t); say(KA,t,'k1',smile=.9,happy=1); pose(MO,alive('stand',t,MO)); put(MO,1.0,4.65,0,yaw=pi-.35,sc=1.); face(MO,t); cu(KA,u,-.55,-.35,4.7,46,.15,4.3,dof=True); lights(head(KA),.42,1,(1,.82,.58),(1,.62,.35),.6)
@sh(S_('m2')-.12)
def m2(t,u): rm(t); kael_cook(t); face(KA,t,smile=.8); pose(MO,alive(B(t=(-.02,.05,.1),h=(.0,.14*sin(t*2),-.1),l=(.35,.62,0),r=(.35,.62,0),el=1.7,er=1.7,a=(.05,.05),b=(-.05,.05)),t,MO)); put(MO,1.35,3.7,0,yaw=-.55,sc=1.); say(MO,t,'m2',smile=.7,angry=.15); cu(MO,u,.10,.34,4.9,46,.05,4.35,dof=True); lights(head(MO),.42,1,(1,.8,.56),(1,.5,.25),.8)
@sh(S_('kl')-.10)
def laugh2(t,u):
    rm(t); a=t*13; kael_cook(t,B(t=(-.06+.03*sin(a),0,-.15),h=(-.16+.04*sin(a),.06,-.35),l=(.8,.0,-.2),r=(.6,.1,.1),el=1.0,er=1.2)); face(KA,t,smile=1,open=.25+.35*max(talk(t,'kl'),.2)*abs(sin(a*.5)),happy=1,blink=.7); pose(MO,alive(B(h=(.05,.1,.35),l=(.35,.62,0),r=(.35,.62,0),el=1.7,er=1.7),t,MO)); put(MO,1.35,3.4,0,yaw=-.75,sc=1.); face(MO,t,smile=.9); dol(u,(1.2,-5.4,4.5),(.2,-5.6,4.5),(0,2.8,3.7),(0,2.8,3.7),30); lights((0,2.7,4.6),.38,1,(1,.8,.55),(1,.6,.35),.5)
def bread(t,p): BREAD.hide_render=False; BREAD.location=p
@sh(S_('m3')-.75)
def eat(t,u):
    rm(t); show('room','bread'); t0=S_('m3')-.75; k=ss(t,t0,t0+.9); q=ss(t,t0+1.1,t0+1.7); kael_cook(t,B(t=(.10,0,-.15),h=(.18,0,-.2),l=(.75,.0,-.2),r=(.70,.0,.2),el=.9,er=.9)); face(KA,t,smile=.5,lookL=.6)
    pose(MO,B(t=(.10+.12*k,0,.1),h=(.12,0,.15),r=(1.25,.05,.25),er=.45-.3*k,l=(.35,.1,0),el=.6)); put(MO,lerp(1.9,1.2,k),2.9,0,yaw=-.60,sc=1.); say(MO,t,'m3',smile=.6); h=at(MO,'armL.R',(-MO['ax'],-.25,1.95)); bread(t,h if q<.5 else V((-.15,1.25,2.78))); dol(u,(-2.6,-3.6,4.6),(-1.9,-3.8,4.6),(.05,2.2,3.6),(.05,2.2,3.6),27); lights((0,2.7,4.6),.40,1,(1,.8,.55),(1,.6,.35),.5)
@sh(S_('k2')-.45)
def k2(t,u):
    rm(t); show('room','bread'); bread(t,(-.15,1.25,2.78)); k=ss(t,S_('k2')-.3,S_('k2')+.5); kael_cook(t,B(t=(.10,0,-.2*k),h=(.22-.20*k,0,-.45*k),l=(.75,.0,-.2),r=(.70,.0,.2),el=.9,er=.9)); say(KA,t,'k2',sad=.7,lookR=.4*k); cu(KA,u,-.70,-.95,4.1,48,.05,4.4,dof=True); lights(head(KA),.42,-1,(1,.84,.62),(1,.6,.35),.5)
@sh(S_('m4')-.55)
def m4(t,u): rm(t); kael_cook(t); pose(MO,alive(B(t=(.04,0,0),h=(.06,.05,.05),l=(.9,-.1,0),r=(.9,-.1,0),el=1.35,er=1.35),t,MO)); put(MO,1.2,2.9,0,yaw=-.95,sc=1.); say(MO,t,'m4',sad=.75,wide=.25); cu(MO,u,.25,.05,4.1,48,.05,4.4,dof=True); lights(head(MO),.42,1,(1,.82,.6),(1,.55,.3),.7)
@sh(S_('k3')-.25)
def k3(t,u):
    rm(t); show('room','bread'); bread(t,(-.15,1.25,2.78)); kael_cook(t,B(t=(.10,0,-.6),h=(.05+.1*sin(t*.8),0,-.5),l=(.55,.05,0),r=(.35,.05,0),el=.9,er=.4)); say(KA,t,'k3','k3b',sad=.8,lookR=.5); pose(MO,alive(B(h=(.08,0,.2),l=(.9,-.1,0),r=(.9,-.1,0),el=1.35,er=1.35),t,MO)); put(MO,1.3,2.9,0,yaw=-1.1,sc=1.); face(MO,t,sad=.7); dol(u,(-5.6,-3.0,4.5),(-4.9,-4.0,4.6),(-.5,2.7,3.9),(-.3,2.7,3.9),32); lights((-1,2.6,4.6),.42,-1,(1,.84,.62),(1,.6,.35),.5)
@sh(S_('k3c')-.2)
def k3c(t,u): rm(t); kael_cook(t,B(t=(.22,0,-.3),h=(.34,0,-.1),l=(.35,.05,0),r=(.35,.05,0),el=.6,er=.6)); say(KA,t,'k3c',sad=1,frown=.6); cu(KA,u,-.38,-.18,3.8,48,-.35,4.35,dof=True); lights(head(KA),.40,1,(1,.84,.62),(1,.6,.35),.5)
def shoulder(t,k=1,far=2.35):   # her hand on him
    pose(MO,alive(B(t=(.12*k,0,-.10*k),h=(.06,0,.55),r=(1.30*k+.1,-.02,.18),er=.25,l=(.45,.05,0),el=.9),t,MO,.6)); put(MO,KP[0]+far,KP[1]+.15,0,yaw=-pi/2+.18,sc=1.)
@sh(S_('m5')-.35)
def m5(t,u):
    rm(t); show('room','bread'); bread(t,(-.15,1.25,2.78)); k=ss(t,S_('m5')-.35,S_('m5')+.45); shoulder(t,k); q=ss(t,S_('m5')+.6,S_('m5')+1.4); kael_cook(t,B(t=(.16-.1*q,0,.25*q),h=(.32-.35*q,0,.75*q),l=(.35,.05,0),r=(.35,.05,0),el=.6,er=.6)); face(KA,t,sad=.8-.5*q); say(MO,t,'m5',smile=.35,sad=.25); dol(u,(2.8,-4.6,4.8),(1.6,-5.0,4.7),(-.1,2.6,3.9),(-.1,2.6,3.9),32); lights((0,2.6,4.6),.42,1,(1,.82,.58),(1,.6,.35),.6); d2('rays',(-9.5,1,6),k=.5,col=(1,.82,.55))
@sh(S_('m5b')-.25)
def m5b(t,u): rm(t); shoulder(t); kael_cook(t,B(h=(-.05,0,.8),l=(.35,.05,0),r=(.35,.05,0),el=.6,er=.6)); face(KA,t); say(MO,t,'m5b',smile=.8); cu(MO,u,.62,.45,3.7,50,.0,4.45,dof=True); lights(head(MO),.45,1,(1,.82,.58),(1,.6,.35),.8)
tr=S_('@tremble')
@sh(tr)
def tremble(t,u):
    k=ss(t,tr,tr+1.2); rm(t,'morn','omen',k,1-.6*k); show('room','bread'); q=.03*sin(t*70)*(1-u*.4); bread(t,(-.15+q,1.25,2.78+abs(q))); shoulder(t,1-ss(t,tr+.2,tr+.6)); P(MO,'head',-.35*k,0,.4*sin(t*3)); face(MO,t,wide=.8*k,sad=k,open=.3*k); kael_cook(t,B(t=(-.05,0,.1),h=(-.40*k,.05,.3*sin(t*2.5)),l=(.6,.35,0),r=(.6,.35,0),el=.7,er=.7)); face(KA,t,wide=k,open=.25*k); shoot((-.6+.06*sin(t*47),-6.6,4.4+.05*sin(t*53)),(-.1,2.7,4.2),34); lights((0,2.6,4.6),.40*(1-.5*k),1,(1,.8,.6),(1,.55,.3),.6); P2.set([((i*1.7)%9-4.5,1+(i*2.3)%5,8.4-((t-tr)*3+i*.7)%8) for i in range(14)],[.05+.03*(i%3) for i in range(14)],[.45]*14,DUST); d2('warp',(0,2.6,3.5),kind='heat',r=6,k=.35*k)
def lookup(t,i,r,x,y,yaw,k=1): pose(r,alive(B(t=(-.12*k,0,.1),h=(-.55*k,0,.05*sin(t+i)),l=(.3+.9*(i%3==0),.25,0),r=(.3+1.6*(i%3==1),.25,0),el=.8,er=.7+.4*(i%3==1)),t,r)); put(r,x,y,hill(x,y),yaw=yaw,sc=r['sc']); face(r,t,wide=.9,open=.35,sad=.4)
SGN=(-14,176,118)
@sh(tr+1.15)
def omen(t,u):   # the first sign over the forgotten god
    k=ss(t,tr+1.0,S_('a1')+.2); vil(t,'morn','omen',.45+.55*k,1.0); hens(t,1.5); CALL.set(t,SGN,72,t*.10,.15+1.0*ss(t,tr+1.3,S_('a1')+.9)); [lookup(t,i,r,x,y,pi+.2*(i-2)) for i,(r,x,y) in enumerate(((FARMER,-1.9,-6),(CARRIER,2.0,-4.5),(ELDER,.4,-1.5),(HUNTER,-3.0,1.5),(WASHER,3.0,1.0)))]
    dol(u,(.6,-17.5,2.2),(-.6,-15.8,2.0),(-2,20,14),(-6,60,40),25,23); d2('rays',SGN,k=.9*k,col=(1,.72,.30)); d2('glow',SGN,r=70,k=.5*k,col=(1,.62,.2)); d2('leaves',n=34,col=(.70,.52,.22),k=1.6); bolts(t,(-60,170,150),(-20,168,60),(1,.80,.45),2 if sin(t*9)>.2 else 0,1.1)
@sh(S_('a2')-.25)
def rush(t,u):   # doors open; everyone runs out
    t0=S_('a2')-.25; vil(t,'omen',None,0,1.2); hens(t,1.5); CALL.set(t,SGN,72,t*.10); go(KA,t,t0,t0+1.5,(5.3,3.0),(.6,.6),runs=True); face(KA,t,wide=.8,open=.3); go(MO,t,t0+.35,t0+1.9,(5.3,3.2),(2.6,1.5),runs=True); face(MO,t,wide=.8,sad=.7,open=.4)
    if t>t0+1.5: q=ss(t,t0+1.5,t0+2.0); pose(KA,B(t=(-.12*q,0,0),h=(-.60*q,0,0),l=(.3,.3,0),r=(.3,.3,0),el=.6,er=.6)); KA.rotation_euler.z=lerp(yw((5.3,3),(.6,.6)),pi-.3,q)
    for i,(r,a,b) in enumerate(((SMITH,(-5.6,-1),(-2.6,-.5)),(GIRL,(-3,-8),(-1.6,-3.5)),(BOY,(-2,-9),(-.4,-4.2)),(HUNTER,(-5,2),(-4.4,1.2)))): go(r,t,t0,t0+1.3+.2*i,a,b,runs=True); face(r,t,wide=.8,open=.5)
    e=u*u*(3-2*u); shoot(V((-3.4,10.2,2.6)).lerp(V((-1.6,8.6,2.2)),e),V((1.2,0,3.6)).lerp(V((.7,.2,4.6)),e),27); d2('leaves',n=30,col=(.70,.52,.22),k=1.5); lights((1,1.5,4.6),1.0,1,(1,.78,.48),(1,.6,.3),1.0); d2('rays',SGN,k=.7,col=(1,.72,.30))
be=S_('@beam')
def column(t,k,p=(.6,.6),r=2.3): z=hill(*p); BG.set(t,(p[0],p[1],z-.1),(r*k,r*k,95)); FG.set(t,np.stack([p[0]+np.cos(FG.r[:20,0]*6.28)*r*1.05,p[1]+np.sin(FG.r[:20,0]*6.28)*r*1.05,FG.r[:20,1]*0+z],1),(1.2+2.2*FG.r[:20,2])*k,.4*k); MG.rise(t,(p[0],p[1],z),r*2.2,16,.07,.8,k); CR_.set(t,(p[0],p[1],z+.16),r*2.1*k,t*.7,flat=True)
@sh(be)
def beam(t,u):   # it chooses
    vil(t,'omen',None,0,2.4); CALL.set(t,SGN,72,t*.10); q=t-be; k=ez(.32,.55,q); pose(KA,B(t=(-.15,0,0),h=(-.6,0,0),l=(.6+.9*k,.4,0),r=(.6+1.1*k,.4,0),el=.9,er=.9)); put(KA,.6,.6,hill(.6,.6),yaw=pi-.3); face(KA,t,wide=1,open=.4)
    s=ez(.42,1.1,q); pose(MO,track(q,[(.35,'stand'),(.7,'hurt','o'),(1.5,'kneelup')])); put(MO,2.6+1.6*s,1.5+.5*s,hill(3,2),yaw=yw((3,2),(.6,.6))); face(MO,t,wide=1,open=.8,sad=1)
    for i,(r,x,y) in enumerate(((SMITH,-2.6,-.5),(GIRL,-1.6,-3.5),(BOY,-.4,-4.2),(HUNTER,-2.4,4),(ELDER,3.4,-3),(FARMER,-3.6,-6))): d=V((x-.6,y-.6,0)).normalized(); pose(r,track(q,[(.4,'stand'),(.62+.03*i,'hurt','o'),(1.3,'kneel')])); put(r,x+d.x*2.2*s,y+d.y*2.2*s,hill(x,y),yaw=yw((x,y),(.6,.6)),sc=r['sc']); face(r,t,wide=1,open=.7,sad=.6)
    if q>.32: column(t,k); d2('glow',(.6,.6,6),r=12,k=1.0*k,col=G_); shock(R2,t,be+.40,(.6,.6,.6),20,.9); PU.blast(t,be+.42,(.6,.6,0),12,1.6); hit(t,be+.42,(.6,.6,.8),G_,3.2)
    dol(u,(-5.8,-17,8.5),(-3.8,-15.6,8.0),(.6,2.5,6.2),(.6,2.5,6.2),25); alight(0,(.6,.6,3),5200*k,G_); d2('leaves',n=40,col=(.80,.6,.26),k=2.2)
@sh(S_('m6')-.12)
def m6(t,u):   # she has him by the arm
    vil(t,'omen',None,0,2.4,0); MG.rise(t,(1.6,.3,0),3.5,12,.06,.5); CALL.set(t,SGN,72,t*.10); pose(KA,B(t=(-.05,0,.25),h=(-.05,0,.55),l=(.62,.25,0),r=(.4,.4,0),el=.25,er=.6)); body(KA,.6,.6,hill(.6,.6)+.35+.1*sin(t*3),yaw=yw((.6,.6),(3.0,-.2))); face(KA,t,wide=.8,open=.2,sad=.4)
    pose(MO,B(t=(.35,0,.05*sin(t*20)),h=(-.25,0,0),l=(1.02,-.02,0),r=(1.06,-.05,0),el=.1,er=.1,a=(.7,.1),b=(-.6,.1),ka=.7,kb=.2,z=-.3)); put(MO,2.95,-.18,hill(2.9,-.2),yaw=yw((2.95,-.18),(.6,.6)),sc=1.); say(MO,t,'m6',wide=.9,sad=1,amp=1.2); cu(MO,u,-.70,-.52,5.2,40,.12,4.05); lights(head(MO),.8,-1,(1,.76,.36),(1,.7,.3),1.2); d2('glow',(.6,.6,5),r=6,k=.55,col=G_); d2('leaves',n=22,col=(.80,.6,.26),k=2.4)
@sh(S_('k4')-.30)
def k4(t,u): vil(t,'omen',None,0,2.4,0); column(t,.42,p=(-1.8,2.6),r=2.6); pose(KA,alive(B(t=(-.05,0,.1),h=(.0,.06,.35),l=(1.05,.55,0),r=(.4,.4,0),el=.25,er=.6),t,KA,1.5)); body(KA,.6,.6,.5+.5*u,yaw=yw((.6,.6),(3.0,-.2))); say(KA,t,'k4',wide=.7,sad=.7); cu(KA,u,-.62,-.44,3.9,48,-.05,4.4); lights(head(KA),.65,1,(1,.80,.42),(1,.75,.4),1.3); d2('glow',(.6,.6,5),r=5,k=.45,col=G_)
fl=S_('@flash')
@sh(fl)
def flash(t,u): k4(t,1.); vil(t,'omen',None,0,2.4,0); column(t,1+2.5*u,r=2.6); d2('glow',(.6,.6,4),r=10+20*u,k=1.2+3*u,col=(1,.85,.5)); d2('flash',k=ei(.25,.92,u,2),col=(1,.97,.88))
# ================================================================ 2. the loom of heaven
tx=S_('@transit'); LZ=600
SEALP=[CALL,CR_,JS[0],CL[0],VS[0],JS[1],WS]
@sh(tx)
def loom(t,u):   # every life is a thread. his is being pulled
    show(); mood(t,'loom'); q=t-tx; v=q*46+q*q*9; y=np.linspace(-34,150,34); p=np.zeros((26,34,3))
    for i in range(26): a=i*.2417*2*pi; R=7.5+(i*37%11)*1.0; w=a+(y+v*.35)*.028*(1 if i%2 else -1)+.25*np.sin(y*.05+i); p[i]=np.stack([np.cos(w)*R,y,LZ+3+np.sin(w)*R],1)
    RG.set(p[:12],.11+.05*sin(1),t=t*1.2); RB.set(p[12:22][:, ::1][:, :26],.13,t=t*1.2); RV.set(p[22:26][:,:26],.16,t=t*1.2); z=np.random.default_rng(3).random((70,3)); MW.set(np.stack([np.cos(z[:,0]*6.28)*(3+15*z[:,1]),(z[:,2]*190-v*1.6)%190-34,LZ+3+np.sin(z[:,0]*6.28)*(3+15*z[:,1])],1),.05+.10*z[:,1])
    for i,s in enumerate(SEALP): yy=(i*30-v)%210-26; s.set(t,(0,yy,LZ+3),11.5+2*sin(i*2),t*(.5 if i%2 else -.4)+i,1.2,al=min(1,(184-yy)/60,(yy+30)/12))
    pose(KA,alive(B(t=(.15,.1*sin(t*1.3),.1),h=(-.25,0,.3*sin(t*1.7)),l=(.5+.3*sin(t*1.9),.95,0),r=(.4+.3*sin(t*2.3),1.05,0),el=.4,er=.5,a=(.35+.2*sin(t*2),.15),b=(-.15+.2*sin(t*2.2),.2),ka=.5,kb=.8),t,KA)); body(KA,.5*sin(q*1.1),0,LZ+.3+.4*sin(q*1.5),yaw=.3+.5*sin(q*.9),pitch=-.35+.2*sin(q),roll=.35*sin(q*1.3)); face(KA,t,wide=.9,open=.35)
    orb(u,(0,0,LZ+3),9.8,-.55,.75,LZ+1.6,LZ+5.0,30,r1=8.6,roll=.18*sin(q)); lights((0,0,LZ+4.5),.55,1,(.86,.86,1),(1,.72,.4),1.2); d2('lines',(0,120,LZ+3),k=.45,col=(.80,.80,1)); d2('flash',k=1-ez(0,.5,q),col=(1,.97,.9))
x2=tx+3.0
@sh(x2)
def passage(t,u):   # between two giants, into a country nobody has mapped
    show('heaven','gate'); mood(t,'loom','gold',.35+.45*u); q=t-x2; e=u*u*(3-2*u); d2('flash',k=1-ez(0,.35,q),col=(.92,.92,1)); y=lerp(8,150,u**1.4); x=2.5*sin(u*4.2)*(1-u); z=9+5*sin(u*3.1); w=np.linspace(0,1,26); p=[[(2.5*sin(max(0,u-.25*s)*4.2)*(1-max(0,u-.25*s))+.7*cos(i*2.1+s*9),lerp(8,150,max(0,u-.25*s)**1.4),9+5*sin(max(0,u-.25*s)*3.1)+.7*sin(i*2.1+s*9)) for s in w] for i in range(5)]; RG.set(np.array([np.pad(np.array(a),((0,8),(0,0)),'edge') for a in p]),.35,t=t)
    pose(KA,B(t=(.2,0,0),h=(-.6,0,0),l=(.2,.9,0),r=(.2,.9,0),el=.2,er=.2,a=(-.1,.1),b=(-.2,.15),ka=.3,kb=.5)); body(KA,x,y,z-2.6,yaw=pi,pitch=1.15,roll=.4*sin(u*7),sc=1.0); d2('glow',(x,y,z),r=5,k=.8,col=G_); CR_.set(t,(0,120,14),23*ss(u,.05,.5),t*.5,1.2,al=.8*(1-ss(u,.80,.95))); d2('warp',(0,120,14),kind='heat',r=22,k=.5); BG.set(t,(0,120,14),(0.01,.01,.01),.02)
    dol(u,(-7,-16,7),(2,58,12),(0,90,20),(0,160,24),24,22,hand=.5); d2('rays',(330,1150,560),k=.6,col=(1,.86,.72)); birds(t,(10,70,16),12)
aa=S_('@arena')
@sh(aa)
def reveal(t,u):   # built by those who never doubted they would be watched
    ar(t,crowd=.4); e=u*u*(3-2*u); shoot(V((34,-196,120)).lerp(V((14,-128,74)),e),V((0,10,6)).lerp(V((0,4,14)),e),25,hand=.4); birds(t,(-10,-80,70),14); q=t-aa; k=bump(q,1.1,1.35,1.8,2.4); BG.set(t,(0,0,0),(2.6*k,2.6*k,150),k); d2('glow',(0,0,4),r=26,k=1.1*k,col=G_); d2('rays',(330,1150,560),k=.5,col=(1,.86,.72)); shock(R2,t,aa+1.35,(0,0,1),34,1.1)
@sh(aa+2.3)
def alone(t,u):   # and there he is, very small
    t0=aa+2.3; ar(t,crowd=.45); q=t-t0; pose(KA,alive(track(q,[(0,'land'),(.55,'land'),(1.15,'stand'),(1.5,B(h=(-.25,0,.75),t=(-.05,0,.25),l=(.3,.2,0),r=(.3,.2,0),el=.5,er=.5)),(2.2,B(h=(-.30,0,-.75),t=(-.05,0,-.25),l=(.3,.2,0),r=(.3,.2,0),el=.5,er=.5))]),t,KA)); put(KA,0,0,yaw=pi-.4+.3*u); face(KA,t,wide=.8*ss(q,.7,1.1),open=.3); PU.blast(t,t0-.12,(0,0,0),6,1.3); shock(R2,t,t0-.05,(0,0,.3),14,.8); MG.rise(t,(0,0,0),5,9,.07,.5,1-u*.7); CR_.set(t,(0,0,.08),4.2,t,1.2*(1-ss(q,.4,1.4))+.0,flat=True)
    orb(u,(0,0,3.2),10.5,2.7,3.75,1.5,4.0,27,tz=6.2); lights(head(KA),.42); d2('flash',k=.8*(1-ez(0,.25,q)),col=(1,.96,.85))
# ---- four thrones
@sh(S_('w1')-1.15)
def hall0(t,u): hl(t); throneset(t); dol(u,(6,-31,3.6),(1,-28,5.4),(1,10,13),(1,10,13),23); key((0,-14,20),(0,8,6),5200,(1,.75,.4)); d2('grade',mode='hall',k=1.); d2('flash',k=0,col=(0,0,0))
def godcu(r,u,a0,a1,d,e=.6,k=(1,.80,.5),rc=(1,.5,.3),dz=-.15,lens=44,tz=4.45,ox=0,s=1,re=1.2): cu(r,u,a0,a1,d,lens,dz,tz,ox); lights(head(r),e*2.2,s,k,rc,re); d2('grade',mode='hall',k=1.)
@sh(S_('w1')-.12)
def w1(t,u): hl(t); throneset(t,who='wj'); k=ss(t,S_('w1'),S_('w1')+.4); seat(WA,'war',B(t=(.30*k,.1,.1),l=(.7,.25,0),r=(1.0,.1,0),el=.8,er=1.9,a=(1.5,.35),b=(1.5,.25),ka=1.4,kb=1.4,h=(.10,.10*sin(t*6)*k,0)),t); say(WA,t,'w1',angry=.8,smile=.3); godcu(WA,u,.35,.55,5.0,rc=(1,.25,.08)); arcs(t,WA.location+V((0,0,3)),3.2,7,(1,.75,.3),3,.10)
@sh(S_('d1')-.15)
def d1(t,u): hl(t); throneset(t,who='dj'); seat(DE,'dest',B(t=(-.18,.12,0),h=(.05,.16+.05*sin(t*2),.15),l=(1.25,.35,0),r=(1.25,.05,0),el=.7+.2*sin(t*3),er=1.95,a=(1.45,.02),b=(1.55,-.05),ka=1.5,kb=1.2),t); say(DE,t,'d1',smile=.7,sleepy=.4); OV.set(t,at(DE,'armL.L',(DE['ax'],-.6,1.5))+V((0,0,.9)),.75+.08*sin(t*5)); VS[0].set(t,DE.location+V((0,5.5,8)),5.2,-t*.3,face=-.35); MV_.rise(t,DE.location,5,11,.08,.12); godcu(DE,u,-.45,-.22,5.0,rc=(.55,.15,1),k=(.95,.75,1),s=-1)
@sh(S_('t1')-.15)
def t1(t,u): hl(t); throneset(t,who='t'); say(TM,t,'t1',wide=.35,sad=.3); P(TM,'head',.12*ss(t,S_('t1'),S_('t1')+.6),.10,.15*sin(t*.9)); CL[2].set(t,TM.location+V((0,4.6,8)),5.6,t*.05,face=-.6); HA[2].set(t,TM.location+V((-.1,4.5,8)),5.0,-t*.35,face=-.6); godcu(TM,u,.18,.42,5.1,rc=(.2,.5,1),k=(.80,.90,1))
@sh(S_('j1')-.2)
def j1(t,u): hl(t); throneset(t,who='wdj'); k=ss(t,S_('j1')-.15,S_('j1')+.12); seat(JU,'judge',B(t=(-.02,0,0),h=(.02,0,0),l=(.55,.15,0),r=(.55+1.0*k,.15,0),el=1.0,er=1.0-.6*k+.5*k,a=(1.5,.12),b=(1.5,.12),ka=1.45,kb=1.45),t); say(JU,t,'j1',angry=.6); godcu(JU,u,-.12,.08,5.4,rc=(1,.7,.3),dz=-.6,re=1.6)
@sh(S_('j1b')-.2)
def j1b(t,u): hl(t); throneset(t); seat(JU,'judge',B(t=(-.10,0,0),h=(-.03,.06,0),l=(.75,.65,0),r=(.75,.65,0),el=.5,er=.5,a=(1.5,.2),b=(1.5,.2),ka=1.45,kb=1.45),t); say(JU,t,'j1b',smile=.7,angry=.35); dol(u,(-3.6,-9,4.6),(-1.8,-8.4,4.2),(0,9,13.8),(0,9,14.4),27); lights(head(JU),2.2,1,(1,.8,.5),(1,.7,.3),1.2); d2('grade',mode='hall',k=1.); d2('flare',(0,12,16),r=11,k=.5,col=G_)
# ================================================================ the champion
gt=S_('@gate')
def doors(k): [setattr(MV['door%d'%s],'rotation_euler',(0,0,s*1.45*k)) for s in(-1,1)]
def furnace(t,k=1,n=26): p=CH.location; FR.body(t,(p.x,p.y,p.z+.2),2.0,10.5,k,n); ME.rise(t,(p.x,p.y,p.z),3.4,12,.09,.4,k)
@sh(gt)
def gate_(t,u):
    q=t-gt; ar(t,crowd=.6); doors(ss(q,.25,1.7)); d2('glow',(0,47,6),r=15,k=.9*ss(q,.3,1.3),col=(1,.35,.08)); go(CH,t,gt+.9,gt+3.9,(0,48),(0,38)); face(CH,t,angry=.8); furnace(t,ss(q,.6,1.5)); PD.set([(sin(i*2.1)*7*(.5+f),41-f*9,.6+f*2.2) for i in range(18) for f in[((t-gt)*.35+i/18)%1]],[(1.0+1.6*((t-gt)*.35+i/18)%1)*ss(q,.2,.8) for i in range(18)],[.3+.7*(((t-gt)*.35+i/18)%1) for i in range(18)])
    dol(u,(-4.5,17,1.3),(-2.6,19,1.2),(0,43,9.5),(0,43,9.0),27); alight(0,(0,44,6),9000*ss(q,.3,1.3),(1,.35,.08)); lights((0,40,7),.6,1,(1,.6,.35),(1,.35,.1),1.6)
@sh(S_('a3')-.15)
def a3(t,u): ar(t,crowd=1.2); doors(1); t0=S_('a3')-.15; go(CH,t,t0,t0+(E_('a3')-t0)+.35,(0,36),(0,28)); face(CH,t,angry=.8); furnace(t); y=CH.location.y; shoot((3.4-1.0*u,y-13.5,1.4),(0,y,6.2),30); lights(head(CH),1.2,1,(1,.72,.45),(1,.4,.12),1.6); PU.blast(t,t0+(int((t-t0)/.62))*.62,(0,y-.8,0),4,.6,n=14)
@sh(S_('a4')-.2)
def a4(t,u):   # how big he is, how small the other one
    ar(t,crowd=1.6); doors(1); t0=S_('a4')-.2; pose(KA,alive(B(t=(-.06,0,0),h=(-.38,0,0),l=(.25,.15,0),r=(.25,.15,0),el=.4,er=.4),t,KA)); put(KA,0,0,yaw=pi); face(KA,t); q=t-t0; go(CH,t,t0,t0+1.0,(0,13.5),(0,9.5)); pose(CH,track(q,[(1.0,'stand'),(1.35,'roar','o'),(2.2,'roar'),(2.7,'stand')])) if q>1 else None; face(CH,t,angry=1,open=ss(q,1.05,1.3)); furnace(t,1+.6*ss(q,1.0,1.4)); d2('warp',head(CH),kind='ring',r=14*ss(q,1.0,2.0),k=.7*bump(q,1,1.2,1.5,2.0)); shoot((2.1+.5*u,-7.2,2.5),(-.2,6,6.6),28); lights((0,2,5),1.0,1,(1,.75,.5),(1,.45,.15),1.4)
@sh(S_('c1')-.15)
def c1(t,u): ar(t,crowd=.5); doors(1); pose(CH,alive(B(t=(.16,0,.1),h=(.30,.12*sin(t*1.6),0),l=(.3,.45,0),r=(.3,.45,0),el=1.1,er=1.1),t,CH)); put(CH,0,9.5,yaw=0,sc=CH['sc']); say(CH,t,'c1',angry=.5,smile=.5); furnace(t,.8,16); cu(CH,u,-.32,-.10,4.6,40,-1.25,4.45); lights(head(CH),1.5,1,(1,.78,.55),(1,.35,.1),1.5)
@sh(S_('gl')-.1)
def gl(t,u): hl(t); throneset(t); laugh(WA,t); x,y,z=SEAT['war']; [P(WA,b,1.5,.25) for b in('legU.L','legU.R')]; [P(WA,b,-1.4) for b in('legL.L','legL.R')]; face(DE,t,smile=1,open=.35+.2*sin(t*13)); P(DE,'head',-.2,.1,.2); face(JU,t,smile=.8,open=.2+.15*sin(t*11)); dol(u,(-7.5,-9,6),(-5.5,-9.5,6),(-3,7,9.5),(-2.4,7,9.5),25); lights((-4,3,11),3.0,1,(1,.75,.45),(1,.4,.2),1.0); d2('grade',mode='hall',k=1.)
@sh(S_('k5')-.45)
def k5(t,u): ar(t,crowd=.7); q=t-(S_('k5')-.45); pose(KA,alive(B(t=(.04,0,.1),h=(-.05,0,.25*sin(t*1.4)),l=(.25,.25,0),r=(.25,.25,0),el=.7,er=.7),t,KA)); put(KA,0,0,yaw=pi); say(KA,t,'k5',sad=.6,angry=.25,wide=.25); cu(KA,u,.42,.20,4.5,46,.1,4.35,dof=True); lights(head(KA),.5)
@sh(S_('j2')-.2)
def j2(t,u): hl(t); throneset(t,who='wdj'); seat(JU,'judge',B(t=(.28,0,0),h=(-.02,.05,0),l=(.85,.25,0),r=(1.15,-.05,0),el=.5,er=1.75,a=(1.5,.2),b=(1.5,.2),ka=1.45,kb=1.45),t); say(JU,t,'j2',smile=.8,angry=.4); godcu(JU,u,.28,.10,4.8,rc=(1,.7,.3),dz=-.25,re=1.5)
su=S_('@shut')
@sh(su)
def shut(t,u): ar(t,crowd=.9); q=t-su; doors(1-ei(0,.45,q,2)); put(CH,0,9.5,yaw=0,sc=CH['sc']); pose(CH,alive('stand',t,CH)); face(CH,t,angry=.6); pose(KA,alive('stand',t,KA)); put(KA,0,0,yaw=pi); PU.blast(t,su+.45,(0,42,0),13,1.4); shoot((-3,17,2.0),(0,43,9.5),27); hit(t,su+.45,(0,42,8),(1,.7,.35),5,.6)
# ================================================================ 3. the first battle
bl=S_('@bell')
@sh(bl)
def bell_(t,u):
    ar(t,crowd=1.2,extra=('bell',)); q=t-bl; a=.42*sin(q*4.2-.6)*min(1,q*2+.3); o=MV['bell']; o.location=(0,-104,71.4)+0*V((0,0,0)) if 0 else V((0,-104,71.4))-RX(a).to_3x3()@V((0,0,9.8)); o.rotation_euler=(a,0,0); b=bl+.42; p=(0,-104,64); hit(t,b,p,(1,.80,.40),7,.6); [d2('warp',p,kind='ring',r=46*ez(0,.9,t-b-.22*i),k=.8*(1-ez(0,.9,t-b-.22*i))) for i in range(3) if 0<t-b-.22*i<.9]; dol(u,(-14,-150,52),(-10,-149,54),(0,-100,56),(0,-90,53),25); lights((0,-104,62),2.5,1,(1,.8,.5),(1,.7,.4),1)
f1=S_('@fight1')
@sh(f1)
def f1a(t,u):   # he is there. then he is not
    q=t-f1; ar(t,crowd=1.0); pose(KA,alive(track(q,[(0,'stand'),(.4,'guard')]),t,KA)); put(KA,0,-6,yaw=pi); face(KA,t); v=ss(q,.52,.60); pose(CH,track(q,[(0,'stand'),(.42,'crouch'),(.60,'crouch')])); put(CH,0,7,yaw=0,sc=CH['sc']) if q<.60 else None; face(CH,t,angry=1,smile=.4); q<.60 and furnace(t,.6+2.0*ss(q,.2,.55),40)
    PB.blast(t,f1+.54,(0,7,2),7,.5,.9); ME.rise(t,(0,7,0),4,10,.12,1.2,ss(q,.5,.6)); hit(t,f1+.55,(0,7,5),(1,.35,.08),5,.7); shoot((2.0,-12.6,3.0),(-.3,3,5.6),30); lights((0,1,6),.9,1,(1,.75,.5),(1,.4,.15),1.4)
HT['c1']=(f1+1.12,'fire')
@sh(f1+.74)
def f1b(t,u):   # in front of him, already swinging
    q=t-f1; ar(t,crowd=.8); a=.86; pose(KA,track(q,[(.74,'guard'),(1.02,B(t=(-.08,0,.1),h=(-.35,0,0),l=(1.5,-.1,0),r=(1.1,.1,0),el=1.2,er=1.5,a=(.2,.1),b=(-.4,.1),ka=.2,kb=.5,z=-.1)),(1.12,'block','i'),(1.17,'fly','x')])); s=ez(1.12,1.24,q); put(KA,0,-6-3.4*s,.5*s,yaw=pi); face(KA,t,wide=1,open=.4 if q<1.1 else .9,sad=.6)
    if q>.80: pose(CH,track(q,[(.80,'wind'),(1.0,'wind'),(1.12,'punch','i'),(1.4,'punch')])); put(CH,0,lerp(3.0,-.9,ei(.80,1.12,q,2)),yaw=0,sc=CH['sc']); face(CH,t,angry=1,open=.6); furnace(t,1.3)
    PB.blast(t,f1+.80,(0,2.4,3),6,.35,.7); p=(0,-5.0,3.6); hit(t,f1+1.12,p,(1,.42,.10),4.2,1.1,(1,1,.8)); shock(R1,t,f1+1.12,(0,-5,3.4),9,.4,(pi/2,0,0)); shoot((-12.0,-6.2,3.2),(0,-3.6,4.7),31); lights((0,-4,5),.9,-1,(1,.75,.5),(1,.4,.15),1.4)
@sh(f1+1.27)
def f1c(t,u):   # the length of the arena
    q=t-f1-1.27; ar(t,crowd=1.3); y=lerp(-9,-27,ez(0,1.2,q,1.6)); z=.4+4.2*sin(pi*min(1,q/1.05))**.9; pose(KA,track(q,[(0,'fly'),(.6,'limp'),(1.2,'limp')])); body(KA,0,y,z,yaw=pi,pitch=-1.25*ss(q,0,.3)-5.0*ss(q,.25,1.2),roll=.25*sin(q*5)); face(KA,t,blink=.8,open=.7,sad=1); w=np.linspace(0,1,26); RR.set([[(.5*sin(i*2.1)+.25*sin(s*9+i),y+1+s*11*min(1,q*3),z+2.6+.7*cos(i*2.1)-s*1.0) for s in w] for i in range(4)],.22,t=t); shoot((9.5,y-1.6,3.0),(0,y+.8,z*.7+2.6),30); d2('speed',ang=0,k=.8,col=(1,.95,.9)); lights((0,y,z+3),.6,1); P2.set([(sin(i*2.3)*1.2,y+1.5+i*1.1,z+1.8+cos(i*1.7)*.9) for i in range(10)],[.55*(1-i/11) for i in range(10)],[.25+.07*i for i in range(10)])
@sh(f1+2.45)
def f1d(t,u):   # he slides, and they find it funny
    q=t-f1-2.45; ar(t,crowd=1.5); y=lerp(-24.5,-31,ez(0,1.05,q,2.4)); pose(KA,track(q,[(0,B(t=(.2,0,.3),h=(-.3,0,0),l=(1.6,.7,0),r=(1.9,.5,0),el=.5,er=.6,a=(.4,.2),b=(-.1,.2),ka=.6,kb=.7)),(1.0,B(t=(.1,0,.1),h=(-.1,0,.4),l=(1.4,.6,0),r=(1.7,.5,0),el=.9,er=.9,a=(.2,.2),b=(.0,.2),ka=.4,kb=.3))])); body(KA,0,y,-1.85,yaw=0,pitch=1.42,roll=.12*sin(q*9)*(1-ss(q,.6,1.0))); face(KA,t,blink=.9,open=.3,sad=1); k=1-ss(q,.7,1.1); PU.set([(sin(i*2.4)*(.8+.12*i),y+1+i*.55,.3+.12*i) for i in range(22)],[(.35+.075*i)*max(.25,k) for i in range(22)],[min(1,.2+.035*i+.5*(1-k)) for i in range(22)]); S1.burst(t,f1+2.45,(0,-25,0),5,16,.16,24,dirn=(0,-1.2,.2)); pose(CH,alive('stand',t,CH)); put(CH,0,-1,yaw=0,sc=CH['sc']); face(CH,t,smile=.6); furnace(t,.8); shoot((1.6,-37.5,1.25),(-.2,-22,4.4),25,hand=1.5); lights((0,-31,2),.7,1)
@sh(S_('c2')-.1)
def c2(t,u): t0=S_('c2')-.1; ar(t,crowd=1.1); go(CH,t,t0,t0+(E_('c2')-t0)+.5,(0,-9),(0,-15.5)); say(CH,t,'c2',smile=.9,angry=.5); P(CH,'armU.L',.5,.9); P(CH,'armU.R',.5,.9); furnace(t); y=CH.location.y; shoot((-3.8+u,y-10.5,1.9),(0,y,6.4),34); lights(head(CH),1.3,1,(1,.76,.5),(1,.35,.1),1.6)
f2=S_('@fight2'); YK=-30
@sh(f2)
def f2a(t,u):
    q=t-f2; ar(t,crowd=1.0); pose(KA,alive(track(q,[(0,'kneel'),(.35,'kneel'),(.85,'guard')]),t,KA)); put(KA,0,YK,yaw=pi); face(KA,t,angry=.7,sad=.3,open=.3+.2*sin(t*9)); shoot((-2.8+.8*u,YK+7.4,2.9),(.1,YK,3.2),38); lights(head(KA),.6); PU.set([(sin(i*2.4)*3,YK-1.5+cos(i*1.7)*2,.4+.5*u+.1*i) for i in range(10)],[.6+.05*i for i in range(10)],[.55+.4*u]*10)
HT['b1']=(f2+1.50,'clash')
@sh(f2+.95)
def f2b(t,u):   # block. duck. and an answer that does nothing
    q=t-f2; ar(t,crowd=1.0); s=ez(1.50,1.78,q); yk=YK-1.8*s; yc=lerp(-16,YK+4.9,ei(.95,1.48,q,1.4))-1.6*ss(q,1.72,2.0)
    pose(KA,track(q,[(.95,'guard'),(1.36,'guard'),(1.47,'block','o'),(1.52,B(t=(-.05,0,.1),h=(.3,0,0),l=(1.45,-.30,-.25),r=(1.55,-.30,.25),el=1.5,er=1.5,a=(.75,.1),b=(-.35,.1),ka=.4,kb=.5,z=-.3),'x'),(1.80,'guard'),(1.98,'duck','o'),(2.18,'duck'),(2.30,'wind','o'),(2.44,'punch','i'),(2.9,'punch')])); put(KA,0,yk+1.3*ss(q,2.28,2.44),yaw=pi); face(KA,t,angry=.9,open=.3+.6*bump(q,1.45,1.5,1.7,1.8),blink=bump(q,1.47,1.5,1.62,1.7))
    pose(CH,track(q,[(.95,'back'),(1.15,'wind'),(1.38,'wind'),(1.50,'punch','i'),(1.66,'punch'),(1.88,'windl'),(2.06,'hook','i'),(2.35,'hook'),(2.60,B(t=(-.05,0,0),h=(.25,0,0),l=(.2,.4,0),r=(.2,.4,0),el=.8,er=.8))])); put(CH,0,yc,yaw=0,sc=CH['sc']); face(CH,t,angry=.9,open=.4*(q<2.1),smile=.6*(q>2.3)); furnace(t,1.1)
    hit(t,f2+1.50,(0,YK+1.3,3.7),(1,.62,.25),3.2,.8); hit(t,f2+2.44,(0,yc-1.7,4.0),(1,.9,.7),1.2,.35); PU.blast(t,f2+1.50,(0,YK-1.0,0),4.5,.8,n=16); w=np.linspace(0,1,26); RR.set([[(3.4*cos(2.6-s_*2.6*ss(q,1.92,2.10)),yc-3.0-1.4*sin(2.6-s_*2.6*ss(q,1.92,2.10)),5.9+j*.35) for s_ in w] for j in range(3)],[.38*np.sin(np.pi*w)*bump(q,1.95,2.02,2.12,2.3)]*3,t=t)
    dol(u,(-12.4,YK+1.0,2.6),(-11.2,YK-1.2,3.4),(0,YK+1.6,4.3),(0,YK+.8,4.2),30); lights((0,YK+1,5),.9,-1,(1,.78,.55),(1,.4,.15),1.3)
HT['b2']=(f2+3.36,'fire')
@sh(f2+2.72)
def f2c(t,u):   # he looks at the small fist on his chest
    q=t-f2; ar(t,crowd=1.0); yc=YK+3.0; s=ez(3.36,3.6,q); pose(KA,track(q,[(2.72,'punch'),(3.0,B(t=(.1,0,.4),h=(-.55,0,-.35),l=(.2,.1,0),r=(1.5,-.05,0),el=1.2,er=.2,a=(.6,.05),b=(-.6,.05),ka=.5,kb=.2,z=-.3)),(3.32,B(t=(.0,0,.1),h=(-.5,0,-.1),l=(.9,.1,0),r=(.9,.05,0),el=1.2,er=1.0,a=(.4,.05),b=(-.5,.05),ka=.3,kb=.2,z=-.2)),(3.37,'hurt','x')])); body(KA,-3.6*s,YK-.5,.8*sin(pi*s),yaw=pi+3.6*s,roll=-.6*s); face(KA,t,wide=1,open=.3+.6*s,sad=.6)
    pose(CH,track(q,[(2.72,B(t=(.18,0,0),h=(.55,0,0),l=(.2,.4,0),r=(.2,.4,0),el=.8,er=.8)),(3.02,B(t=(.18,0,0),h=(.50,.15,0),l=(.2,.4,0),r=(.2,.4,0),el=.8,er=.8)),(3.22,B(t=(.1,0,.8),h=(.3,0,-.5),l=(1.0,.2,0),r=(.9,1.2,-1.2),el=1.2,er=1.7,a=(.4,.1),b=(-.3,.1),ka=.3,kb=.3,z=-.2)),(3.38,B(t=(.15,0,-.9),h=(.2,0,.7),l=(-.3,.4,0),r=(1.3,.9,.5),el=.9,er=.1,a=(-.3,.1),b=(.6,.1),ka=.2,kb=.5,z=-.3),'i')])); put(CH,.6,yc+1.4,yaw=0,sc=CH['sc']); face(CH,t,smile=.9 if q<3.2 else .2,angry=.8); furnace(t,.9); hit(t,f2+3.36,(-.4,YK+.3,4.4),(1,.42,.10),3.6,1.); shoot((-5.6,YK-6.6,1.5),(.2,YK+2.2,5.8),29); lights((0,YK+1,6),1.1,-1,(1,.78,.55),(1,.4,.15),1.3)
HT['b3']=(f2+4.02,'white')
@sh(f2+3.66)
def f2d(t,u):   # up, out of the world
    q=t-f2; ar(t,crowd=1.0); z=15*ez(4.02,4.75,q,2.0); pose(KA,track(q,[(3.66,'hurt'),(3.95,'gut'),(4.02,'gut'),(4.12,'limp','x')])); body(KA,-1.0,YK,z,yaw=pi,pitch=-.5*ss(q,4.0,4.2)-1.6*ss(q,4.1,4.75)); face(KA,t,open=.8,sad=1,blink=.8); pose(CH,track(q,[(3.66,B(t=(.45,.1,-.6),h=(-.1,0,.3),l=(1.2,.2,0),r=(-.6,.3,0),el=1.2,er=1.2,a=(.9,.1),b=(.2,.2),ka=1.2,kb=1.0,z=-.6)),(3.86,B(t=(.50,.1,-.7),h=(-.1,0,.3),l=(1.2,.2,0),r=(-.7,.3,0),el=1.2,er=1.0,a=(.95,.1),b=(.2,.2),ka=1.35,kb=1.1,z=-.7)),(4.03,'upper','i'),(4.6,'upper')])); put(CH,-.2,YK+2.9,yaw=0,sc=CH['sc']); face(CH,t,angry=1,open=.8); furnace(t,1.3); hit(t,f2+4.02,(-.9,YK+.5,3.6),(1,.55,.2),3.8,1.); PU.blast(t,f2+4.02,(-.6,YK+1,0),6,.8); w=np.linspace(0,1,26); RR.set([[(-1.0+.5*sin(i*2.1+s*5),YK+.5*cos(i*2.1+s*5),max(1,z+2.4-s*8)) for s in w] for i in range(4)],.20*(q>4.02),t=t); shoot((-8.6,YK-6.8,1.4),(-.6,YK+1,lerp(4.4,z+4.0,ss(q,4.05,4.5))),27); lights((0,YK+1,5),.9,-1,(1,.78,.55),(1,.4,.15),1.3)
HT['b4']=(f2+4.98,'fire'); HT['b5']=(f2+5.34,'white')
@sh(f2+4.72)
def f2e(t,u):   # from above: the hammer, and the long way down
    q=t-f2; ar(t,crowd=1.0); zk=lerp(20,0,ei(4.98,5.34,q,1.6))-2.0*ss(q,5.30,5.34); pose(KA,track(q,[(4.72,'limp'),(4.98,'limp'),(5.05,'gut','x'),(5.34,'hurt')])); body(KA,-.8,YK,zk if q<5.34 else -1.9,yaw=0,pitch=-1.45,roll=.0); face(KA,t,open=.9,sad=1,wide=.6)
    pose(CH,track(q,[(4.72,'up'),(4.88,'up'),(4.98,'smash','i'),(5.3,'smash')])); body(CH,-.5,YK+2.0,lerp(21.5,20.3,ss(q,4.8,5.0)),yaw=0,pitch=.35); face(CH,t,angry=1,open=.8); p=CH.location; FR.body(t,(p.x,p.y,p.z),2,9,1.1,30); hit(t,f2+4.98,(-.8,YK+.2,22.6),(1,.42,.1),3.6,1.); w=np.linspace(0,1,26); RR.set([[(-.8+.6*sin(i*1.6),YK+.6*cos(i*1.6),min(23,zk+2.4+s*13)) for s in w] for i in range(5)],.16*(q>4.98),t=t); d2('lines',(-.8,YK,0),k=.8*ss(q,4.98,5.06)*(q<5.34),col=(1,.96,.9)); hit(t,f2+5.34,(-.8,YK,.6),(1,.85,.6),5.5,1.2); PU.blast(t,f2+5.34,(-.8,YK,0),13,1.6); S1.burst(t,f2+5.34,(-.8,YK,0),12,18,.42,70); shock(R1,t,f2+5.34,(-.8,YK,.4),20,.8); q>5.33 and cracked(-.8,YK); shoot((-4.6,YK-5.8,33),(-.8,YK+.4,5),30,roll=.25*u); lights((0,YK,22),1.0,-1,(1,.8,.6),(1,.5,.2),1)
def lie(r,x,y,z,yaw,t=0,v=None,back=1): pose(r,v if v is not None else B(t=(.04*sin(t*3),0,0),h=(.1,0,.35),l=(.5,1.1,0),r=(.2,1.25,0),el=.5,er=.3,a=(.15,.2),b=(-.05,.25),ka=.3,kb=.1)); body(r,x,y,z-2.6*r['sc']+.55*r['sc'],yaw=yaw,pitch=-pi/2 if back else pi/2)
def _split():   # a blow's cracks, cut into the floor so that whoever stands on them hides them
    M=C.Mesh(); g=np.random.default_rng(7); m=bpy.data.materials['crackdark']
    def arm(p,an,L,w,n):
        q=[p]
        for _ in range(n): an+=g.uniform(-.5,.5); q.append(q[-1]+np.array([cos(an),sin(an)])*L/n); an-=(an-a)*.35
        q=np.array(q); d=np.gradient(q,axis=0); d=np.stack([-d[:,1],d[:,0]],1)/np.linalg.norm(d,axis=1)[:,None]*(w*np.linspace(1,.04,n+1))[:,None]; M.add(np.pad(np.stack([q-d,q+d],1).reshape(-1,2),((0,0),(0,1))).tolist(),[[2*j,2*j+1,2*j+3,2*j+2] for j in range(n)],m,'x'); return q
    for i in range(9):
        a=i*.698+.3+g.uniform(-.15,.15); q=arm(np.zeros(2),a,g.uniform(6,9),.17,14); b=a
        for j,e in((4,.75),(6,-.7),(9,.6)): a=b+e*g.uniform(.7,1.3); arm(q[j],a,g.uniform(1.2,2.6),.09,6)
    return fxo(M,'FloorCracks')
SPLIT=_split()
def cracked(x,y,r=7.5): SPLIT.hide_render=False; SPLIT.location=(x,y,.05); SPLIT.scale=(r/7.5,r/7.5,1)
@sh(f2+5.62)
def f2f(t,u): q=t-f2; ar(t,crowd=1.8); lie(KA,-.8,YK,0,.6,t); face(KA,t,blink=1,sad=1); PU.blast(t,f2+5.34,(-.8,YK,0),13,1.9); S1.burst(t,f2+5.34,(-.8,YK,0),12,18,.42,70); cracked(-.8,YK); shoot((13,YK-17,17),(-.4,YK+7,3),26); pose(CH,'land') if q<5.9 else pose(CH,alive(track(q,[(5.9,'land'),(6.35,'stand')]),t,CH)); put(CH,1.0,YK+8,10*(1-ss(q,5.5,5.78))**2,yaw=0,sc=CH['sc']); furnace(t,1); PB.blast(t,f2+5.78,(1,YK+8,0),6,.5); lights((0,YK,4),.9,1)
@sh(S_('w2')-.12)
def w2(t,u): hl(t); throneset(t,who='wj'); k=ss(t,S_('w2')-.1,S_('w2')+.1); seat(WA,'war',B(t=(.45*k,0,0),h=(-.25*k,0,0),l=(1.2,.45,0),r=(1.55,.30,0),el=.6,er=.5-.2*k,a=(1.5,.35),b=(1.5,.35),ka=1.4,kb=1.4),t); say(WA,t,'w2',angry=1,amp=1.3); arcs(t,WA.location+V((0,0,3)),3.2,7,(1,.75,.3),6,.12); godcu(WA,u,-.30,-.18,4.6,rc=(1,.25,.08))
r1=S_('@rise1')
@sh(r1)
def rise1(t,u):   # hands first
    q=t-r1; ar(t,crowd=.7); sk=.025*sin(t*41); pose(KA,B(t=(.10,0,0),h=(-.55+.2*u,.05,.15),l=(1.50+sk,.25,0),r=(1.50-sk,.25,0),el=.9-.7*ss(q,.1,1.1),er=.95-.7*ss(q,.2,1.15),a=(.1+.9*u,.1),b=(.0,.12),ka=.3+1.2*u,kb=.3)); body(KA,-.8,YK,-1.75+.75*ss(q,.1,1.1),yaw=.15,pitch=1.32-.12*u); face(KA,t,angry=.6,sad=.6,blink=.35,open=.25); cracked(-.8,YK); shoot((1.4,YK-6.4,.95),(-.7,YK-1.4,1.7),34); lights(head(KA),.55); PU.set([(-.8+sin(i*2.4)*4,YK+2+cos(i*1.7)*3,.6+.1*i+.4*u) for i in range(12)],[.8+.05*i for i in range(12)],[.6+.35*u]*12)
@sh(S_('c3')-.15)
def c3(t,u): ar(t,crowd=.7); pose(CH,alive(B(t=(.25,0,.05),h=(.40,.1,0),l=(.2,.3,0),r=(.2,.3,0),el=.7,er=.7),t,CH)); put(CH,.2,YK+6.6,yaw=0,sc=CH['sc']); say(CH,t,'c3',smile=.4,angry=.5); furnace(t,.8,18); kneelk(t); shoot((-2.6+.5*u,YK-5.6,1.5),(.1,YK+4,6.0),29); lights(head(CH),1.2,-1,(1,.76,.5),(1,.35,.1),1.5)
def kneelk(t,v=None,**f): pose(KA,alive(v if v is not None else 'kneel',t,KA)); put(KA,-.8,YK,yaw=pi); face(KA,t,**(f or dict(sad=.7,blink=.3)))
lk=S_('@look')
@sh(lk)
def look(t,u): ar(t,crowd=1.6); v=np.array(PO['kneel']); v[3]=lerp(.35,-.35,ss(u,0,.7)); v[5]=.5*sin(u*3); kneelk(t,v,sad=.8,wide=.3,open=.25); y0=YK; shoot((2.6-.6*u,y0+6.4,1.5),(-.7,y0-.4,3.9),33); lights(head(KA),.55)
@sh(S_('m7')-.45)
def m7(t,u):   # a room, a hand, bread
    t0=S_('m7')-.45; rm(t); show('room','bread'); bread(t,(-.15,1.25,2.78)); shoulder(t); kael_cook(t,B(t=(.06,0,.25),h=(-.03,0,.75),l=(.35,.05,0),r=(.35,.05,0),el=.6,er=.6)); face(KA,t,sad=.2,smile=.2); say(MO,t,'m7',smile=.8); dol(u,(-1.5,-3.9,4.7),(-2.1,-3.7,4.7),(.35,2.6,4.25),(.2,2.6,4.25),38); lights((0,2.6,4.6),.5,1,(1,.84,.62),(1,.7,.45),1.0); d2('grade',mode='dream',k=1.); d2('flash',k=1-ez(0,.5,t-t0),col=(1,.96,.86))
@sh(S_('k6')-.75)
def k6(t,u):   # he gets up anyway
    q=t-S_('k6')+.75; ar(t,crowd=.6); v=track(q,[(0,'kneelup'),(.9,B(t=(.18,0,.1),h=(-.02,0,0),l=(.35,.15,0),r=(.35,.15,0),el=.5,er=.5,a=(.3,.08),b=(-.2,.1),ka=.3,kb=.3,z=-.08)),(1.6,'stand')]); v[0]+=.02*sin(t*13); kneelk(t,v,angry=.8*ss(q,.3,.9),sad=.4*(1-ss(q,.3,.9)),open=.7*talk(t,'k6')); cu(KA,u,.35,.14,5.0,44,-.25,4.2); lights(head(KA),.6,1,(1,.86,.66),(1,.6,.3),1.2); MG.rise(t,(-.8,YK,0),3,7,.035,.15,ss(q,1,2)*.6)
cg=S_('@charge')
@sh(cg)
def charge(t,u): q=t-cg; ar(t,crowd=1.4); go(CH,t,cg-.2,cg+1.2,(-.4,-2),(-.4,-22),runs=True); face(CH,t,angry=1,open=.8); furnace(t,1.5,40); y=CH.location.y; PU.set([(sin(i*2.4)*1.6,y+1+i*.9,.5+.14*i) for i in range(20)],[.6+.08*i for i in range(20)],[.2+.04*i for i in range(20)]); shoot((-13,y-3.0,2.4),(0,y-.8,5.6),29,hand=1.4); d2('speed',ang=0,k=.55,col=(1,.9,.8)); lights((0,y,6),1.1,-1,(1,.75,.5),(1,.35,.1),1.5)
@sh(cg+1.05)
def ready(t,u): q=t-cg-1.05; ar(t,crowd=.8); v=track(q,[(0,'stand'),(.45,'wind')]); v[0]+=.02*sin(t*21); pose(KA,v); put(KA,-.8,YK,yaw=pi); face(KA,t,angry=1); pose(CH,'back'); go(CH,t,cg+.6,cg+2.3,(-.6,-8),(-.8,-22.0),runs=True); face(CH,t,angry=1,open=.9); furnace(t,1.4); shoot((1.7,YK-6.6,2.9),(-1.1,YK+7,5.1),30); lights((0,YK+2,5),.8,1,(1,.8,.6),(1,.4,.15),1.4)
pn=S_('@punch'); HT['p1']=(pn+1.24,'gold')
@sh(pn)
def spark(t,u):   # no sound at all. one spark
    q=t-pn; ar(t,crowd=0); pose(KA,alive(B(t=(.02,0,-.35),h=(0,0,.3),l=(1.0,.10,0),r=(.55,.25,0),el=.5,er=1.55,a=(.45,.05),b=(-.40,.1),ka=.45,kb=.5,z=-.3),t,KA,.4)); put(KA,-.8,YK,yaw=pi); face(KA,t,angry=1); p=fist(KA); d=V((1.0,1.5,.35)); shoot(p+d*1.95,p+V((0,0,-.1)),46,dof=p,fst=2.0,hand=.4); lights(p,.35,1,(1,.8,.55),(1,.6,.25),1.0); k=ss(q,.25,.8); c=p+V((.35,.55,.1)); q>.2 and [d2('bolt',c+V((sin(i*2.4+int(t*18)*1.3)*.15,.1,cos(i*2.4+int(t*18)*1.7)*.15)),c+V((sin(i*2.4+int(t*18)*1.3)*.62*k,.2,cos(i*2.4+int(t*18)*1.7)*.55*k)),w=.018+.02*k,col=(1,.72,.22),seed=i+int(t*18)*9,j=.25) for i in range(4)]; d2('flare',c,r=.75*k*(1+.15*sin(t*50)),col=(1,.70,.22),k=.9*k,streak=1); MG.rise(t,p-V((0,0,1.0)),1.0,2,.010,.22,k)
@sh(pn+.98)
def punch(t,u):   # one punch
    q=t-pn; ar(t,crowd=0); s=ez(1.24,1.6,q); pose(KA,track(q,[(.98,'wind'),(1.10,'wind'),(1.24,'punch','i'),(2,'punch')])); put(KA,-.8,YK+1.5*ei(1.05,1.24,q,2),yaw=pi); face(KA,t,angry=1,open=.8); pose(CH,track(q,[(.98,'wind'),(1.24,B(t=(.2,0,-.4),h=(-.1,0,.4),l=(1.2,.2,0),r=(.4,.3,0),el=.5,er=1.8,a=(.75,.05),b=(-.70,.05),ka=.65,kb=.12,z=-.42)),(1.29,'gut','x')])); put(CH,-.6,YK+5.6+1.2*s,yaw=0,sc=CH['sc']); face(CH,t,angry=1 if q<1.24 else 0,wide=float(q>1.24),open=.9); furnace(t,1.2 if q<1.24 else .3); p=(-.7,YK+3.7,4.1); hit(t,pn+1.24,p,(1,.74,.28),5.5,1.4); shock(R2,t,pn+1.24,p,13,.5,(pi/2,0,0)); MG.set(np.array(p)+(MG.u[:,:3]-.5)*30*ss(q,1.24,1.5)*[1,1.4,1],.12*(q>1.24)*(1-ss(q,1.4,1.62))*np.ones(130)); shoot((-11.0,YK+1.4,3.3),(-.6,YK+3.2,4.7),32); lights((0,YK+3,5),.8,-1,(1,.82,.6),(1,.6,.25),1.3)
@sh(pn+1.40)
def boom(t,u):   # the whole sky hears it
    q=t-pn-1.24; ar(t,crowd=.0); pose(KA,'punch'); put(KA,-.8,YK+1.5,yaw=pi); pose(CH,'gut'); put(CH,-.6,YK+6.8+q*1.5,yaw=0,sc=CH['sc']); [shock(R,t,pn+1.24+d,(-.7,YK+3.5,.6),r_,l) for R,d,r_,l in((R2,0,62,1.1),(R1,.10,44,1.0))]; DG.set(t,(-.7,YK+3.5,0),34*ez(0,.8,q),.8*(1-ss(q,.3,.8))); PU.blast(t,pn+1.24,(-.7,YK+3.5,0),34,1.8,.35); d2('warp',(-.7,YK+3.5,2),kind='ring',r=52*ez(0,.8,q),k=1-ez(0,.8,q)); d2('glow',(-.7,YK+3.5,3),r=20,k=1.0*(1-ss(q,.1,.7)),col=G_); shoot((26,-76,38),(0,-14,6),26); S1.burst(t,pn+1.24,(-.7,YK+3.5,0),22,20,.5,80)
@sh(pn+1.98)
def steps(t,u):   # one. two. three
    q=t-pn-1.98; ar(t,crowd=0); y=YK+7.5; S3=(.12,.62,1.12); y+=sum(1.9*ez(a,a+.30,q) for a in S3); n=sum(q>a for a in S3); f=[bump(q,a-.12,a,a+.05,a+.3) for a in S3]; L=B(t=(.42-.25*sum(f),.0,.1*sin(q*9)),h=(.15-.3*sum(f),0,0),l=(.45,.60,0),r=(.5,.60,0),el=.35,er=.35,a=(.55 if n%2 else -.55,.1),b=(-.55 if n%2 else .55,.1),ka=.45,kb=.45,z=-.25); pose(CH,L); put(CH,-.6,y,yaw=0,sc=CH['sc']); face(CH,t,wide=1,open=.5); [PU.blast(t,pn+1.98+a+.02,(-.6,YK+7.5+1.9*(i+1)+1,0),5.5,.9) for i,a in enumerate(S3) if q>a and (i==2 or q<S3[i+1])]; [S1.burst(t,pn+1.98+a+.02,(-.6,YK+7.5+1.9*(i+1)+1,0),5,16,.22,26) for i,a in enumerate(S3) if q>a and (i==2 or q<S3[i+1])]; furnace(t,.25,14); pose(KA,alive('punch',t,KA,.5)); put(KA,-.8,YK+1.5,yaw=pi); face(KA,t,angry=.8)
    FG.set(t,np.stack([-.6+(FG.r[:14,0]-.5)*1.6,YK+8+(y-YK-8)*FG.r[:14,1],0*FG.r[:14,2]+.05],1),.5+.7*FG.r[:14,3],.22,al=.8*(1-ss(q,.9,1.8))); shoot((-8.6,YK-2.0+1.8*u,2.0),(-.6,YK+9.0+2.6*u,5.0),26,hand=.7); lights((0,y,6),.9,-1,(1,.82,.62),(1,.5,.2),1.2)
@sh(S_('c4')-.35)
def c4(t,u): ar(t,crowd=0); y=YK+13.2; pose(CH,alive(B(t=(.30,0,.05),h=(.30-.35*ss(t,S_('c4')-.2,S_('c4')+.5),0,0),l=(1.15,-.1,0),r=(.35,.2,0),el=1.5,er=.6,a=(.3,.1),b=(-.3,.1),ka=.4,kb=.4,z=-.2),t,CH,1.6)); put(CH,-.6,y,yaw=0,sc=CH['sc']); say(CH,t,'c4',wide=1,sad=.7); furnace(t,.2,10); cu(CH,u,-.25,-.42,4.5,42,-.6,4.4); lights(head(CH),1.3,1,(1,.82,.62),(1,.5,.2),1.1)
@sh(S_('j3')-.75)
def j3(t,u): hl(t,fire=.5); throneset(t); k=ss(t,S_('j3')-.6,S_('j3')); seat(JU,'judge',B(t=(.30*k,0,0),h=(-.05,0,0),l=(1.0,.35,0),r=(1.0,.35,0),el=.7,er=.7,a=(1.5,.2),b=(1.5,.2),ka=1.45,kb=1.45),t,); say(JU,t,'j3',wide=.8,angry=.5); face(WA,t,wide=.9); face(DE,t,wide=.8); godcu(JU,u,.15,.32,5.2,rc=(1,.7,.3),re=1.4)
# ================================================================ 4. the first awakening
aw=S_('@awake'); WC=(.78,.90,1)
def whitek(t,k=1,b=1): p=KA.location; AW.set(t,(p.x,p.y,p.z),1.0,k,.7); FW.body(t,(p.x,p.y,p.z+.1),1.5,8.0,.95*k,40); MW.rise(t,(p.x,p.y,p.z),3.6,9,.05,.5,k); lit((.86,.94,1),7); d2('glow',(p.x,p.y,p.z+3),r=6,k=.28*k,col=(.62,.80,1)); b and arcs(t,(p.x,p.y,p.z+.5),1.7,5,(.72,.88,1),int(2*k+.5),.045)
@sh(aw)
def eyes_(t,u):   # what looks out is not quite him
    q=t-aw; ar(t,'gold','white',ss(q,.4,2.0),crowd=0); k=ss(q,1.15,1.6); pose(KA,alive(B(t=(.10-.12*k,0,.05),h=(.28-.30*k,0,.10*(1-k)),l=(.12,.18,0),r=(.12,.18,0),el=.3,er=.3),t,KA,.7)); put(KA,-.8,YK+1.5,yaw=pi); lit((.88,.95,1),7*k); face(KA,t,blink=bump(q,.75,.95,1.12,1.30),lit=float(k>.02),angry=.5*k); k>.02 and [setattr(KA.children[0].data.shape_keys.key_blocks['lit'],'value',1)]; cu(KA,u,.55,.05,3.6,47,.0,4.5); lights(head(KA),.5,1,mix((1,.86,.66),(.86,.93,1),k),(.6,.8,1),1+k); k>.2 and eyes(KA,(.75,.90,1),.8*k+.5*bump(q,1.2,1.35,1.5,2.0)); S2.hang(t,(-.8,YK+1.5,.0),4.5,7,.07,ss(q,1.0,2.2),40,1.8); AW.set(t,KA.location,1.0,k*.8,.7); d2('leaves',n=16,col=(.8,.86,.95),k=1.6*k); d2('warp',head(KA),kind='heat',r=4,k=.6*k)
@sh(aw+2.15)
def aura1(t,u):   # white fire, and the stones forget to fall
    q=t-aw-2.15; ar(t,'gold','white',.8+.2*u,crowd=0); pose(KA,track(q,[(0,'crouch'),(.30,'crouch'),(.55,'open','o'),(1.6,'open')])); put(KA,-.8,YK+1.5,.0,yaw=pi); k=ez(.32,.7,q); whitek(t,k); face(KA,t,lit=1,angry=.8,open=.6*bump(q,.3,.45,.9,1.3)); S1.hang(t,(-.8,YK+1.5,0),11,12,.34,ez(.35,1.5,q),70,2.4); shock(R3,t,aw+2.50,(-.8,YK+1.5,.3),26,1.0); DW.set(t,(-.8,YK+1.5,0),16*ez(.35,1.0,q),.7*(1-ss(q,.6,1.1))); PU.blast(t,aw+2.50,(-.8,YK+1.5,0),15,1.6,cols=((.40,.46,.60),(.70,.78,.92),(.95,.98,1))); d2('warp',(-.8,YK+1.5,3),kind='ring',r=30*ez(.35,1.1,q),k=1-ez(.35,1.1,q)); cracked(-.8,YK+1.5,9); BW.set(t,(-.8,YK+1.5,0),(1.3*k,1.3*k,70),.55*k*(1-ss(q,.9,1.6))); shoot((-5.6+1.2*u,YK+13.5,1.4),(-.8,YK,5.4),26); lights(head(KA),.7,1,(.86,.93,1),(.6,.8,1),2.0)
@sh(S_('t2')-.2)
def t2(t,u): hl(t,fire=.6); throneset(t,who='tj'); k=ss(t,S_('t2'),S_('t2')+.8); seat(TM,'time',B(t=(.30*k,0,0),h=(-.05,.05,.1),l=(.9,.15,0),r=(1.05,.12,0),el=.9,er=.45,a=(1.5,.08),b=(1.5,.08),ka=1.45,kb=1.45),t); say(TM,t,'t2','t2b',wide=.9,sad=.5); q=.35*sin(t*31)*k; CL[2].set(t,TM.location+V((0,4.6,8)),5.6,q*.2,face=-.6); HA[2].set(t,TM.location+V((-.1,4.5,8)),5.0,t*2.2+q,face=-.6); godcu(TM,u,-.12,.20,4.9,rc=(.2,.5,1),k=(.80,.90,1))
f3=S_('@fight3'); YC=YK+13.2
def wk(t,**f): whitek(t); face(KA,t,**{**dict(lit=1,angry=.8),**f})
def wtrail(t,pts,k=1,w=.34,n=3): a=np.array(pts,float); s=np.linspace(0,len(a)-1,26); p=np.stack([np.interp(s,range(len(a)),a[:,j]) for j in range(3)],1); RW.set([p+[.35*sin(i*2.1),.2*cos(i*2.1),.75*(i-1)] for i in range(n)],w*k,t=t)
@sh(f3)
def f3a(t,u):   # the champion swings at where he was
    q=t-f3; ar(t,'white',crowd=.4); yc=lerp(YC,YK+6.4,ei(0,.80,q,1.5)); go(CH,t,f3-.3,f3+.62,(-.6,YC+3),(-.6,YK+7.6),runs=True) if q<.55 else (pose(CH,track(q,[(.55,'wind'),(.78,'wind'),(.92,'punch','i'),(1.2,'punch')])),put(CH,-.6,YK+7.6-1.4*ss(q,.6,.9),yaw=0,sc=CH['sc'])); face(CH,t,angry=1,open=.8); furnace(t,1.2); q<.86 and (pose(KA,alive('stand',t,KA,.5)),put(KA,-.8,YK+1.5,yaw=pi),wk(t)); blink_(t,f3+.86,(-.8,YK+1.5,0)); hit(t,f3+.94,(-.6,YK+1.6,4.0),(.8,.9,1),2.0,.3); shoot((2.2,YK-5.6,2.3),(-.9,YK+4,5.0),29); lights((0,YK+3,5),.9,1,(.88,.93,1),(1,.4,.15),1.3)
@sh(f3+1.12)
def f3b(t,u):   # behind you
    q=t-f3; ar(t,'white',crowd=.4); y=YK+6.2; pose(CH,track(q,[(1.12,'punch'),(1.55,B(t=(.0,0,0),h=(0,0,1.0),l=(.4,.5,0),r=(.6,.4,0),el=.9,er=.9,a=(.3,.1),b=(-.3,.1))),(1.86,B(t=(.05,0,1.0),h=(.1,0,.9),l=(.2,1.3,-1.3),r=(.4,.4,0),el=.5,er=.9,a=(.3,.1),b=(-.3,.1),ka=.3,kb=.3)),(2.02,'hook','i')])); s=ss(q,1.72,2.02); put(CH,-.6,y,yaw=-3.0*s,sc=CH['sc']); face(CH,t,wide=.8,open=.4,angry=.4); furnace(t,.8); a=q>1.26; a and q<1.97 and (pose(KA,alive(track(q,[(1.26,'land'),(1.55,'stand')]),t,KA,.4)),put(KA,-.6,y+5.0,yaw=0),wk(t)); blink_(t,f3+1.24,(-.6,y+5.0,0)); blink_(t,f3+1.97,(-.6,y+5.0,0)); shoot((-9.8,y+4.2,3.0),(-.6,y+2.0,4.9),30); d2('whip',dx=900,k=(1-ez(1.12,1.30,q))); lights((0,y+2,5),.9,-1,(.88,.93,1),(1,.4,.15),1.3); wtrail(t,[(-.8,YK+1.5,3),(2.6,y,4.2),(-.6,y+5,3)],1-ss(q,1.3,1.8))
HT['w1']=(f3+2.72,'white')
@sh(f3+2.10)
def f3c(t,u):   # above you
    q=t-f3; ar(t,'white',crowd=.4); y=YK+6.2; pose(CH,track(q,[(2.10,'hook'),(2.45,B(h=(-.75,0,0),t=(-.2,0,0),l=(.5,.6,0),r=(.5,.6,0),el=.8,er=.8)),(2.68,'blockup'),(2.74,B(t=(.55,0,.2),h=(.5,.2,.2),l=(1.6,.5,0),r=(1.6,.5,0),el=.7,er=.7,a=(.9,.1),b=(.0,.1),ka=1.2,kb=1.2,z=-.7),'x')])); put(CH,-.6,y,yaw=pi,sc=CH['sc']); face(CH,t,wide=1,open=.8); furnace(t,.7); zk=lerp(12.5,7.0,ei(2.45,2.72,q,1.6)) if q<2.72 else 7+3.0*ez(2.72,3.1,q); q>2.24 and (pose(KA,track(q,[(2.24,'heel'),(2.55,'heel'),(2.72,'heeld','i')])),body(KA,-.6,y+2.6,zk,yaw=0,pitch=.25),wk(t,open=.5)); blink_(t,f3+2.22,(-.6,y+2.6,12)); p=(-.6,y+.8,9.4); hit(t,f3+2.72,p,(.80,.90,1),4.2,1.); PU.blast(t,f3+2.74,(-.6,y,0),9,1.0); shock(R3,t,f3+2.72,(-.6,y,.3),15,.7); w=[2.3*x for x in np.linspace(0,1,8)]; q>2.45 and RW.set([[(-.6+.25*j,y+2.6-1.2*sin(a),zk+2+3.4*cos(a)*min(1,(q-2.45)*5)) for a in np.linspace(0,2.0,26)] for j in range(3)],.42*(1-ss(q,2.72,3.0)),t=t); shoot((-6.8,y-9.4,1.5),(-.6,y+1,7.6),25); d2('whip',dx=0,dy=-900,k=(1-ez(2.10,2.26,q))); lights((0,y,8),1.1,-1,(.88,.93,1),(1,.4,.15),1.3)
@sh(f3+3.12)
def f3d(t,u):   # everywhere: he hits five of him and none of them is there
    q=t-f3-3.12; ar(t,'white',crowd=.6); y=YK+6.2; cy=q*3.2; i=int(cy); f=cy-i; pose(CH,track(f,[(0,'wind' if i%2 else 'windl'),(.45,'punch' if i%2 else 'hook','i'),(1,'wind' if not i%2 else 'windl')])); yc=y+.6*q; put(CH,-.6,yc,yaw=pi+.25*sin(q*5),sc=CH['sc']); face(CH,t,angry=1,open=.6); furnace(t,1.0)
    def kp(r,tt): x=tt-f3-3.12; s=x*3.2*pi; j=int(x*3.2); pose(r,track((x*3.2)%1,[(0,'guard'),(.35,B(t=(.25,.65*(1 if j%2 else -1),.1),h=(-.1,-.2,0),l=(.9,.2,0),r=(.9,.2,0),el=1.5,er=1.5,a=(.5,.15),b=(-.3,.2),ka=.7,kb=.6,z=-.35),'o'),(.7,'duck' if j%3==1 else 'guard'),(1,'guard')])); put(r,-.6+2.6*sin(s),yc+5.4+.5*cos(s*2),yaw=0,sc=1.); face(r,lit=1,angry=.7,smile=.3)
    def kg(r,tt): kp(r,tt); r.location.y-=1.3
    kp(KA,t); ghosts(t,kg,(.10,.17,.24),al=.20); whitek(t,.9,0); lit((.86,.94,1),7); shoot((8.2,yc+11.5,2.2),(-.6,yc+3,4.8),30); lights((0,yc+3,5),.9,1,(.88,.93,1),(1,.4,.15),1.4); d2('lines',(-.6,yc+3,4),k=.25,col=(.9,.96,1)); PU.set([(-.6+sin(k*2.4)*3,yc+3+cos(k*1.9)*3,.4+.1*k) for k in range(10)],[.5+.05*k for k in range(10)],[.5+.03*k for k in range(10)])
HT['w2']=(f3+4.98,'white')
@sh(f3+4.36)
def f3e(t,u):   # he stops the last fist with one hand, and answers
    q=t-f3; ar(t,'white',crowd=.4); y=YK+6.6; pose(CH,track(q,[(4.36,'wind'),(4.52,'punch','i'),(4.96,'punch'),(5.01,'gut','x'),(5.4,'gut')])); z=5.0*ez(5.0,5.45,q,2); put(CH,-.6,y+.0-.8*ez(4.98,5.2,q),z,yaw=pi,sc=CH['sc']); face(CH,t,angry=1-ss(q,4.55,4.7),wide=ss(q,4.55,4.7),open=.5); furnace(t,.7 if q<4.98 else .2); pose(KA,track(q,[(4.36,'guard'),(4.52,B(t=(.1,0,-.3),h=(-.25,0,.3),l=(1.75,.0,-.1),r=(-.5,.2,0),el=.1,er=1.8,a=(.5,.1),b=(-.5,.1),ka=.4,kb=.3,z=-.2),'x'),(4.85,B(t=(.1,0,-.7),h=(-.25,0,.6),l=(1.75,.0,-.1),r=(-.9,.2,0),el=.1,er=1.9,a=(.6,.1),b=(-.5,.1),ka=.7,kb=.6,z=-.4)),(4.98,'punch','i'),(5.4,'punch')])); put(KA,-.6,y+5.3-.6*ss(q,4.85,4.98),yaw=0); wk(t,open=.7*ss(q,4.85,4.95)); hit(t,f3+4.52,(-.4,y+4.1,4.9),(.9,.95,1),1.6,.4); hit(t,f3+4.98,(-.6,y+2.6,4.1),(.75,.88,1),5.0,1.2); shock(R3,t,f3+4.98,(-.6,y+2.2,4.1),12,.5,(pi/2,0,0)); PU.blast(t,f3+4.98,(-.6,y+3,0),9,1.0); shoot((-11.2,y+4.4,2.6),(-.6,y+2.4,5.0+z*.5),30); lights((0,y+3,5),.9,-1,(.88,.93,1),(1,.4,.15),1.3); sum_=0
HT['w3']=(f3+5.82,'blue'); 
@sh(f3+5.42)
def f3f(t,u):   # three blows in the air, each from another side of the sky
    q=t-f3; ar(t,'white',crowd=.4); y=YK+5.6; H3=(5.82,6.24,6.66); zc=9+3.6*ss(q,5.42,6.9); w=sum(1.6*(1 if i%2 else -1)*ez(h,h+.35,q) for i,h in enumerate(H3)); pose(CH,'limp' if int(q*12)%7 else 'hurt'); body(CH,-.6+w,y,zc,yaw=.8*q,pitch=-.6+1.3*sin(q*4),roll=.8*sin(q*3)); face(CH,t,wide=1,open=.9,sad=1); furnace(t,.25,12); PT=[(-6.5,-3,1),(6.5,-2,3.5),(-5.5,3,5.5),(5,0,8.5)]; i=min(2,sum(q>h+.16 for h in H3)); h=H3[i]; a=V(PT[i]); s=ei(h-.24,h,q,1.8); c=V((-.6+w,y,zc+2)); pk=(c+a).lerp(c+a.normalized()*2.9,s) if q<h else (c+a.normalized()*2.9).lerp(c-a*.7,ez(h,h+.16,q)); pose(KA,track(q,[(h-.24,'chamber'),(h,('kick','punch','kick')[i],'i'),(h+.2,('kick','punch','kick')[i])])); body(KA,pk.x,pk.y,pk.z-2.6,yaw=yw(pk,c),pitch=.3); wk(t,open=.6)
    for j,(h_,b) in enumerate(zip(H3,PT)): hit(t,f3+h_,c+V(b).normalized()*1.4,(.70,.86,1),4.2,1.); blink_(t,f3+h_-.25,c+V(b)-V((0,0,2.6)))
    wtrail(t,[c+V(PT[j]) if j%1==0 else c for j in range(i+1)]+[pk],1.0,.40,3); orb(u,(-.6,y,zc+2),17,-.9,.5,zc-4,zc+1,29,tz=zc+1.6); d2('lines',c,k=.55,col=(.86,.93,1)); lights(c,1.3,1,(.88,.93,1),(.6,.8,1),1.4); AW.o.hide_render=False
HT['w4']=(f3+7.34,'white'); 
@sh(f3+7.0)
def f3g(t,u):   # down
    q=t-f3; ar(t,'white',crowd=.3); y=YK+5.6; z=lerp(15,0,ei(7.34,7.72,q,1.5)); pose(CH,track(q,[(7.0,'limp'),(7.34,'limp'),(7.40,'gut','x')])); body(CH,-.6,y,z if q<7.72 else -3.2,yaw=pi,pitch=-1.3); face(CH,t,wide=1,open=1,sad=1); zk=19.5-1.6*ss(q,7.2,7.34); pose(KA,track(q,[(7.0,'up'),(7.2,'up'),(7.34,'smash','i'),(7.8,'smash')])); body(KA,-.6,y-.6,zk,yaw=0,pitch=.7); wk(t,open=.9); hit(t,f3+7.34,(-.6,y,18.2),(.75,.88,1),5,1.2); BW.set(t,(-.6,y,z+3),(1.0,1.0,max(.1,16-z)),.9*ss(q,7.34,7.40)*(1-ss(q,7.72,8.1))); shoot((-11.0,y+15,2.2),(-.6,y+1,lerp(15,5.5,ss(q,7.34,7.72))),25); hit(t,f3+7.72,(-.6,y,1.0),(.75,.88,1),7,1.3); PU.blast(t,f3+7.72,(-.6,y,0),16,1.8); S1.burst(t,f3+7.72,(-.6,y,0),15,20,.45,80); shock(R3,t,f3+7.72,(-.6,y,.4),34,.9); DW.set(t,(-.6,y,0),20*ez(7.72,8.3,q),.9*(1-ss(q,8.0,8.5))); d2('glow',(-.6,y,2),r=24*ss(q,7.72,7.9),k=1.5*(1-ss(q,8.0,8.8))*(q>7.72),col=(.85,.93,1)); lights((-.6,y,z+4),1.3,1,(.88,.93,1),(.6,.8,1),1.4)
fa=S_('@fall')
def fallen(t,smoke=1): y=YK+5.6; lie(CH,-.6,y,.1,pi,t*.3); face(CH,t,blink=1,sad=1); cracked(-.6,y,11); PD.set([(-.6+sin(i*2.4)*3.5,y+cos(i*1.7)*3,((t*.35+i/16)%1)*6+.6) for i in range(16)],[(.5+1.1*((t*.35+i/16)%1))*smoke for i in range(16)],[.35+.65*((t*.35+i/16)%1) for i in range(16)]); S1.burst(t,f3+7.72,(-.6,y,0),15,20,.45,80)
@sh(fa)
def fall(t,u): ar(t,'white','hush',.3+.3*u,crowd=0); fallen(t); k=1-.6*ss(u,.3,1); pose(KA,alive('stand',t,KA)); put(KA,-.6,YK-2.6,6*(1-ez(0,.18,u))**2,yaw=pi); whitek(t,k,0); face(KA,t,lit=1); shoot((3.0,YK-11.5,2.1),(-.5,YK+3,4.4),28); lights(head(KA),.6,1,(.88,.93,1),(.7,.85,1),1.4)
@sh(S_('h1')-.2)
def h1(t,u): ar(t,'hush','gold',u*.6,crowd=.9); crowd8(t); [face(r,t,smile=1,open=.5+.5*max(talk(t,'h1') if i%2==0 else .4,0)) for i,r in enumerate(VI)]; dol(u,(-5.0,-31.6,7.6),(-2.4,-31.6,7.9),(-.6,-44,11.2),(.6,-44,11.2),29); lights((0,-43,11.5),.9,1,(1,.84,.6))
@sh(S_('h2')-.12)
def h2(t,u): ar(t,'hush','gold',.6,crowd=1.2); crowd8(t); face(CARRIER,t,smile=1,open=.95*talk(t,'h2')+.1); face(WASHER,t,smile=1,open=.7); face(ELDER,t,smile=1,sad=.8); [(P(r,'armU.L',2.75+.22*sin(t*9+i),.55),P(r,'armU.R',2.75+.22*sin(t*9+i+1),.55)) for i,r in enumerate(VI)]; shoot((1.6+.5*u,-38.0,13.6),(1.2,-44,12.0),36); lights((1.4,-43,12),.7,1,(1,.84,.6)); d2('petals',n=26,col=(1,.86,.55),k=1.)
ce=S_('@cheer')
@sh(ce)
def cheer_(t,u): ar(t,'hush','gold',.5*(1-u),crowd=1.4); fallen(t,.6); br=.05*sin(t*7.5); pose(KA,B(t=(.16+br,0,.1),h=(.05-br,0,.5*sin(u*3.5)),l=(.12,.15,0),r=(.12,.15,0),el=.35,er=.35,a=(.1,.08),b=(-.1,.1),ka=.15,kb=.15,z=-.05+br*.6)); put(KA,-.6,YK-2.6,yaw=pi+.35*sin(u*2)); lit((.86,.94,1),7*(1-u)); face(KA,t,open=.35+.2*sin(t*7.5),wide=.4,lit=float(u<.35)); cu(KA,u,.30,.02,5.6,42,-.2,4.1); lights(head(KA),.55); d2('petals',n=20,col=(1,.86,.55),k=1.); d2('sweat',k=.0)
@sh(S_('j4')-.3)
def j4(t,u):   # he does not like the sound of it
    hl(t); throneset(t,who='wd'); t0=S_('j4')-.3; q=ss(t,t0+.2,t0+1.9); v=PO['sit']*(1-q)+PO['stand']*q; v[0]+=.35*sin(pi*q); x,y,z=SEAT['judge']; pose(JU,alive(v,t,JU)); put(JU,x,y+1.0-2.6*q,z+(2.45-2*JU['sc'])*(1-q),yaw=0,sc=JU['sc']); say(JU,t,'j4',angry=1); JS[0].set(t,(x,y+4.6,z+10),7.5+2*q,t*(.12+.3*q)); JS[1].set(t,(x,y+4.4,z+10),12*q+.1,-t*.2,al=.7*q); e=u; shoot((-2.6+1.4*e,-7.5,6.6),(0,y-1,z+8.2),31); lights(head(JU),1.9,1,(1,.8,.5),(1,.7,.3),1.6); d2('grade',mode='hall',k=1.); d2('glow',(0,12,16),r=12,k=.4*q,col=G_)
@sh(S_('j5')-.12)
def j5(t,u): hl(t); throneset(t,who=''); x,y,z=SEAT['judge']; q=t-S_('j5'); pose(JU,track(q,[(-.12,B(t=(.1,0,-.4),h=(0,0,.3),l=(.3,.3,0),r=(1.8,.9,0),el=.6,er=.9)),(.12,B(t=(.2,0,.3),h=(-.05,0,-.2),l=(.3,.5,0),r=(1.5,.10,0),el=.6,er=.05),'x')])); put(JU,x,y-1.6,z,yaw=0,sc=JU['sc']); say(JU,t,'j5',angry=1,amp=1.4); JS[0].set(t,(x,y+3.6,z+10),9.5,t*.5); d2('warp',head(JU),kind='ring',r=14*ez(0,.6,q),k=1-ez(0,.6,q)); cu(JU,u,.12,.16,4.3,42,-.55,4.45,hand=2); lights(head(JU),2.0,1,(1,.8,.5),(1,.7,.3),1.8); d2('grade',mode='hall',k=1.)
# ================================================================ 5. the four
de=S_('@descend'); GP=dict(w=(9,8,0),d=(-9,8.5,2.6),t=(14,-5,0),j=(0,14.5,0)); KG=(0,-4)
def wfire(t,k=1,n=44): p=WA.location; FR.body(t,(p.x,p.y,p.z+.2),2.3,12*k**.5,k,n); arcs(t,(p.x,p.y,p.z+1),2.6,9,(1,.76,.28),int(3*k+.5),.09)
def dvoid(t,k=1): p=DE.location; AV.set(t,(p.x,p.y,p.z-.3),1.75,.85*k,.7); MB.rise(t,(p.x,p.y,p.z-2),4.2,13,.13,.22,k); MV_.rise(t,(p.x,p.y,p.z-2),4.2,13,.08,.18,k)
def tclock(t,k=1,r=5.0): p=TM.location; y=TM.rotation_euler.z; b=V((-sin(y),cos(y),0)); AB.set(t,(p.x,p.y,p.z),1.7,.45*k,.5); c=V((p.x,p.y,p.z+7))+b*2.6; CL[0].set(t,c,r*k,t*.12,face=y); HA[0].set(t,c-b*.1,r*.9*k,-t*.5,face=y); HA[1].set(t,c-b*.1,r*.62*k,-t*2.9,face=y)
def jseal(t,k=1,r=7.0): p=JU.location; y=JU.rotation_euler.z; b=V((-sin(y),cos(y),0)); JS[0].set(t,V((p.x,p.y,p.z+7.6))+b*3.0,r*k,t*.18,face=y); MG.rise(t,(p.x,p.y,p.z),5,13,.07,.15,k)
def four(t,who='wdtj',/,look=None,**po):
    L_=look or KG
    for c,r in zip('wdtj',(WA,DE,TM,JU)):
        if c in who: p=GP[c]; v=po[c] if c in po else dict(w='stand',d='open',t='stand',j='stand')[c]; pose(r,alive(v,t,r)); put(r,p[0],p[1],p[2]+(.35*sin(t*1.4) if c=='d' else 0),yaw=yw(p,L_),sc=r['sc']); face(r,t,angry=.6,smile=.25 if c in 'wd' else 0)
def kstand(t,v='guard',p=KG,k=1,yaw=pi,**f): pose(KA,alive(v,t,KA)); put(KA,p[0],p[1],yaw=yaw); whitek(t,k) if k>0 else None; face(KA,t,**{**dict(lit=float(k>.05),angry=.8),**f})
@sh(de)
def signs_(t,u):   # the sky signs its name
    ar(t,'gold','god',u*1.1,crowd=.3); q=t-de; kstand(t,B(h=(-.55,0,.2*sin(q*2)),t=(-.12,0,0),l=(.3,.25,0),r=(.3,.25,0),el=.6,er=.6),k=.35); [s.set(t,((-34,0,34,0)[i],(60,78,60,40)[i],(66,84,66,50)[i]),(20,27,20,14)[i],t*(.2 if i%2 else -.15),ss(q,.08*i,.08*i+.6)*1.1) for i,s in enumerate(JS)]; d2('rays',(0,78,84),k=.8*u,col=(1,.6,.25)); shoot((3.5,-15,1.6),(0,18,19),22); lights((0,-4,5),.7,1,(1,.75,.4),(1,.4,.2),1.4)
def meteor(t,t0,r,p,bm,cols,shk,v0='land',h=60):
    q=t-t0; z=h*(1-min(1,max(0,q+.22)/.22)) if q<0 else 0; bm.set(t,(p[0],p[1],p[2]+max(0,z)),(1.5,1.5,h),1-ss(q,.05,.5)); pose(r,track(q,[(0,v0),(.45,v0),(.95,'stand')])); put(r,p[0],p[1],p[2]+max(0,z),yaw=yw(p,KG),sc=r['sc']); PU.blast(t,t0,(p[0],p[1],0),13,1.5,cols=cols); S1.burst(t,t0,(p[0],p[1],0),12,18,.4,60); shock(shk,t,t0,(p[0],p[1],.4),28,.9); d2('glow',(p[0],p[1],3),r=16,k=1.4*(1-ss(q,0,.7))*(q>-.02),col=cols[1])
@sh(de+.95)
def landw(t,u): ar(t,'god',crowd=.2); t0=de+1.12; meteor(t,t0,WA,GP['w'],BR,((.45,.05,.02),(.95,.32,.08),(1,.8,.4)),R1); wfire(t,ss(t,t0,t0+.2)); face(WA,t,angry=1); hit(t,t0,(9,7,1),Re,6,1.); shoot((2.5,-8.5,1.3),(8,7,5.4),25); lights((9,7,7),1.5,1,(1,.7,.45),(1,.3,.1),1.6)
@sh(de+1.68)
def landd(t,u): ar(t,'god',crowd=.2); t0=de+1.84; meteor(t,t0,DE,GP['d'],BV,((.10,.02,.22),(.40,.12,.80),(.85,.65,1)),R3,'open'); dvoid(t,ss(t,t0,t0+.2)); VS[0].set(t,(-9,8.5,.12),9,t*.8,ss(t,t0,t0+.3)*1.2,flat=True); face(DE,t,smile=.8); hit(t,t0,(-9,7.5,2),Vi,6,1.,(1,.9,1)); d2('warp',(-9,8,5),kind='swirl',r=13,k=.8*(1-ss(t,t0,t0+.7))); shoot((-2.5,-8.0,1.5),(-8,7,6.2),25); lights((-9,8,8),1.3,-1,(.9,.7,1),(.5,.1,1),1.6)
@sh(de+2.40)
def landt(t,u): ar(t,'god',crowd=.2); t0=de+2.55; meteor(t,t0,TM,GP['t'],BB,((.02,.08,.35),(.12,.42,.95),(.7,.9,1)),R3,'stand'); tclock(t,ss(t,t0,t0+.35)); CL[1].set(t,(14,-5,.12),9,-t,ss(t,t0,t0+.3)*1.2,flat=True); face(TM,t); hit(t,t0,(13,-5,1),Bl,6,1.); shoot((2.5,-15,1.5),(12.5,-5,5.8),25); lights((14,-5,8),1.3,1,(.75,.88,1),(.1,.4,1),1.6)
@sh(de+3.10)
def landj(t,u):   # and last, the one who thinks he is first
    ar(t,'god',crowd=.2); t0=de+3.32; four(t,'wdt'); kstand(t,'block',k=.8); meteor(t,t0,JU,GP['j'],BG,((.50,.22,.04),(1,.66,.22),(1,.95,.75)),R2,h=90); jseal(t,ss(t,t0+.1,t0+.5)); face(JU,t,angry=.9); wfire(t,.8,24); hit(t,t0,(0,12,2),G_,8,1.2); q=ez(t0,t0+.4,t); KA.location.y-=1.3*q; shoot((-3.4,-18.5,2.1),(0,8,7.2),23); lights((0,10,9),1.4,1,(1,.78,.45),(1,.6,.2),1.5)
@sh(S_('w3')-.2)
def w3(t,u): ar(t,'god',crowd=.15); t0=S_('w3')-.2; go(WA,t,t0,E_('w3b')+.4,(7.4,14),(3.0,3.4)); say(WA,t,'w3','w3b',angry=.9); wfire(t,1.2); WS.set(t,WA.location+V((1,3.4,8)),6.5,t*.3,face=-.3,al=.8); shoot((1.2-1.0*u,WA.location.y-12.5,1.5),(WA.location.x-.4,WA.location.y,7.0),30); lights(head(WA),1.4,1,(1,.72,.45),(1,.3,.08),1.8); PU.blast(t,t0+int((t-t0)/.6)*.6,(WA.location.x,WA.location.y-.8,0),4,.6,n=14)
@sh(S_('d2')-.3)
def d2_(t,u): ar(t,'god','violet',.75,crowd=.15); k=ss(t,S_('d2')-.2,S_('d2')+.6); four(t,'d',d=B(t=(-.08,0,.1),h=(.02,.12,-.05),l=(.2,.7,0),r=(.4+1.2*k,.25,0),el=.4,er=.9-.7*k,a=(.1,.05),b=(-.05,.05),ka=.2,kb=.35)); say(DE,t,'d2',smile=.9,angry=.3); dvoid(t); OV.set(t,fist(DE)+V((.2,-1.2,.9)),.9*k+.05); VS[0].set(t,DE.location+V((-2.6,4,8)),7,-t*.5,face=.8,al=.8); cu(DE,u,-.40,-.15,5.0,42,-.5,4.2); lights(head(DE),1.3,1,(.92,.75,1),(.5,.12,1),1.8); d2('warp',DE.location+V((-2,3,8)),kind='swirl',r=9,k=.5*k)
@sh(E_('d2')-.75)
def twist(t,u): ar(t,'god','violet',.75,crowd=.15); kstand(t,B(t=(.10,.15*sin(t*4),.2),h=(-.05,0,.4*sin(t*2)),l=(.9,.6,0),r=(.9,.6,0),el=.7,er=.7,a=(.4,.15),b=(-.4,.15),ka=.5,kb=.5,z=-.2),k=.7); d2('warp',(0,-4,3),kind='swirl',r=9,k=1.1*ss(u,0,.4)); VS[1].set(t,(0,-4,.12),7.5,t*1.4,1.2*ss(u,0,.35),flat=True); SV.hang(t*2,(0,-4,0),7,8,.3,1,30,2.5); shoot((4.6,4.5,5.4),(0,-4,2.9),31,roll=.10*sin(u*4)); lights(head(KA),.7,1,(.9,.8,1),(.5,.15,1),1.4)
@sh(S_('t3')-.35)
def t3(t,u): ar(t,'god','blue',.8,crowd=.05); k=ss(t,S_('t3')-.3,S_('t3')+.6); four(t,'t',t=B(t=(-.05,0,.1),h=(-.02,0,0),l=(.4+1.9*k,.35,0),r=(.4,.1,0),el=.5,er=.8,a=(.1,.06),b=(-.1,.06))); say(TM,t,'t3',wide=.3,angry=.4); tclock(t,1,5.4); CF.set(t,(4,0,0),9,34,3,24,1.7,k); cu(TM,u,.30,.10,5.4,38,-.7,4.6); lights(head(TM),1.3,1,(.78,.9,1),(.12,.45,1),1.8); S1.hang(t*.25,(12,-8,0),12,9,.3,k,40,3); d2('grade',mode='time',k=.55*k)
@sh(S_('j6')-.4)
def j6(t,u):
    ar(t,'god',crowd=.05); t0=S_('j6')-.4; pose(JU,'stand'); go(JU,t,t0,E_('j6')+.5,(0,15),(0,8.5)); say(JU,t,'j6',angry=.7,smile=.2); jseal(t,1,7.5); k=ss(t,t0,t0+1.4); w=np.linspace(0,1,44); y=JU.location.y; CN.set([[(sin(i*1.1)*(3.4+i*.55)+.5*sin(s*7+t*2+i),y+cos(i*1.7)*(2.4+i*.25)+1.5,-2+(s*(9+3*(i%3)))*k-1.5*s*s+.3*sin(t*2+s*5+i)) for s in w] for i in range(9)],.42); S1.burst(t,t0+.1,(0,y,0),7,15,.3,50); shoot((2.8-1.2*u,y-14,1.6),(0,y,7.4),29); lights(head(JU),1.5,1,(1,.8,.5),(1,.65,.25),1.7)
@sh(S_('j6b')-.15)
def j6b(t,u): ar(t,'god',crowd=.05); four(t,'j',j=B(t=(.05,0,0),h=(.18,0,0),l=(.2,.3,0),r=(.2,.3,0),el=.6,er=.6)); say(JU,t,'j6b',angry=1); jseal(t,1,7.5); cu(JU,u,-.22,-.05,4.7,42,-.6,4.45); lights(head(JU),1.4,1,(1,.8,.5),(1,.65,.25),1.8)
@sh(S_('k7')-.55)
def k7(t,u): q=t-S_('k7')+.55; ar(t,'god',crowd=.05); kstand(t,track(q,[(0,'stand'),(.5,'stand'),(1.1,'guard')]),smile=.55*ss(q,.6,1.4),open=.75*talk(t,'k7')); d2('leaves',n=14,col=(1,.6,.4),k=1.2); cu(KA,u,.36,.10,4.8,44,-.2,4.25); lights(head(KA),.65,1,(.95,.93,1),(1,.35,.2),1.8); eyes(KA,WC,.6)
f4=S_('@fight4')
@sh(f4)
def f4a(t,u):   # War falls out of the sky like an anvil
    q=t-f4; ar(t,'god',crowd=.2); s=min(1,max(0,q/.86)); pose(WA,track(q,[(0,'crouch'),(.12,'up','o'),(.68,'up'),(.86,'smash','i'),(1.3,'smash')])); put(WA,lerp(9,.3,s),lerp(8,-1.6,s),13*sin(pi*s)**.8 if s<1 else 0,yaw=yw((9,8),(0,-4)),sc=WA['sc']); face(WA,t,angry=1,open=.9); wfire(t,1.4)
    if q<.80: kstand(t,'guard')
    blink_(t,f4+.79,(0,-4,0)); hit(t,f4+.86,(.2,-4,.6),Re,6.5,1.1); PB.blast(t,f4+.86,(.2,-4,0),12,.8,.7); S1.burst(t,f4+.86,(.2,-4,0),14,19,.42,80); shock(R1,t,f4+.86,(.2,-4,.3),24,.8); q>.86 and cracked(.2,-4,9); shoot((-8,-17,1.8),(1.5,-2,lerp(7.5,5.0,ss(q,.5,.9))),25); lights((0,-2,6),1.2,-1,(1,.75,.5),(1,.3,.1),1.5)
HT['g1']=(f4+1.90,'clash')
@sh(f4+1.16)
def f4b(t,u):
    q=t-f4; ar(t,'god',crowd=.2); xk=-6.4-2.6*ez(1.90,2.2,q); pose(KA,track(q,[(1.16,'land'),(1.32,'guard'),(1.44,'duck','o'),(1.66,'duck'),(1.82,'block','o'),(1.93,B(t=(-.12,0,0),h=(.3,0,0),l=(1.35,-.30,-.25),r=(1.45,-.30,.25),el=1.5,er=1.5,a=(.75,.1),b=(-.35,.1),ka=.4,kb=.5,z=-.3),'x'),(2.3,'block')])); put(KA,xk,-4.4,yaw=pi/2); whitek(t); face(KA,t,lit=1,angry=1,open=.5*bump(q,1.88,1.92,2.1,2.2)); blink_(t,f4+1.14,(-6.4,-4.4,0)); xw=-1.6-.9*ss(q,1.55,1.85)
    pose(WA,track(q,[(1.16,'windl'),(1.32,'windl'),(1.52,'hook','i'),(1.70,'chamber'),(1.90,'kick','i'),(2.3,'kick')])); put(WA,xw,-4.2,yaw=-pi/2,sc=WA['sc']); face(WA,t,angry=1,open=.7); wfire(t,1.1); w=np.linspace(0,1,26); RR.set([[(xw-4.2*sin(2.7*s*ss(q,1.36,1.54)),-4.2-3.6*cos(2.7*s*ss(q,1.36,1.54)),5.6+.4*j) for s in w] for j in range(3)],[.42*np.sin(np.pi*w)*bump(q,1.4,1.46,1.56,1.72)]*3,t=t); hit(t,f4+1.90,(-5.2,-4.4,4.0),(1,.55,.22),4.2,1.1); PU.blast(t,f4+1.90,(xk+1,-4.4,0),7,.8); shoot((-5.4,-17.0,2.4),(-4.6,-4,5.0),29); lights((-4.5,-4,5),1.0,1,(1,.8,.62),(1,.3,.1),1.4)
HT['g2']=(f4+2.94,'white')
@sh(f4+2.36)
def f4c(t,u):   # behind War. nobody has been behind War before
    q=t-f4; ar(t,'god',crowd=.4); s=ez(2.94,3.5,q,2.0); pose(WA,track(q,[(2.36,'kick'),(2.6,B(h=(0,0,.8),t=(0,0,.4),l=(.6,.4,0),r=(.6,.4,0),el=.9,er=.9,a=(.3,.1),b=(-.3,.1))),(2.92,B(h=(0,0,1.0),t=(0,0,.7),l=(.6,.6,0),r=(.6,.6,0),el=.9,er=.9,a=(.3,.1),b=(-.3,.1))),(2.99,B(t=(.65,.2,-.3),h=(.35,0,0),l=(1.3,.7,0),r=(1.2,.8,0),el=.4,er=.4,a=(.9,.1),b=(.0,.1),ka=.6,kb=.9,z=-.3),'x')])); put(WA,-2.5-9.5*s,-4.2,yaw=-pi/2,sc=WA['sc']); face(WA,t,wide=ss(q,2.6,2.8),open=.7,angry=.3); wfire(t,.8 if q<2.94 else .3); zk=4.8+.5*sin((q-2.6)*3); pose(KA,track(q,[(2.52,'chamber'),(2.78,'chamber'),(2.94,'kick','i'),(3.5,'kick')])); q>2.5 and (body(KA,2.4-1.4*ss(q,2.8,2.94),-4.2,zk*(1-ss(q,3.2,3.55)),yaw=-pi/2,roll=-.25),wk(t,open=.7)); blink_(t,f4+2.50,(2.4,-4.2,zk)); hit(t,f4+2.94,(-1.4,-4.6,8.0),(.75,.88,1),5.0,1.2); shock(R3,t,f4+2.94,(-1.6,-4.2,7.6),13,.5,(0,pi/2,0)); q>2.7 and RW.set([[(1.2+.0-2.6*sin(a*ss(q,2.76,2.94)),-4.2-3.2*cos(a*ss(q,2.76,2.94)),zk+2.6+.25*j) for a in np.linspace(0,2.2,26)] for j in range(3)],[.45*np.sin(np.pi*np.linspace(0,1,26))*(1-ss(q,2.98,3.2))]*3,t=t); PU.set([(-1.5-9.5*s*(i/22),-4.2+sin(i*2.4)*1.3,.4+.1*(i%4)) for i in range(22)],[(.4+.06*i)*ss(q,2.94,3.1) for i in range(22)],[.25+.03*i+.3*ss(q,3.2,3.6) for i in range(22)]); shoot((-1.8,-19.5,2.6),(lerp(-1.2,-4.5,s),-4,5.6),27); d2('whip',dx=1000,k=1-ez(2.36,2.52,q)); lights((-1,-4,7),1.0,1,(.92,.93,1),(1,.35,.15),1.5)
@sh(f4+3.55)
def f4d(t,u):   # violet rain
    q=t-f4-3.55; ar(t,'god','violet',.8,crowd=.2); x=lerp(-14,11,u); yk=-9.5+1.4*sin(q*5); hop=1.9*max(0,sin((q-.55)*5.2))*(.55<q<1.15); run(KA,q*19); body(KA,x,yk,hop,yaw=pi/2+.25*cos(q*5),pitch=.12); P(KA,'armU.L',-.9*cos(q*19),.2); wk(t,open=.4); four(t,'d',d='castup'); dvoid(t); VS[0].set(t,(-9,11,9),8,t); N_=24; pp,hh,rr=[],[],[]
    for i in range(N_):
        th=.04+i*.052; g=V((lerp(-14,11,(th+.10)/1.35)-1.2+1.7*sin(i*2.7),-9.5+1.4*sin(th*5)+2.6*sin(i*1.9),0)); s_=g+V((-8+3*sin(i),16,17)); f=(q-th+.28)/.28
        if 0<f<1: c=s_.lerp(g,f); pp.append(c); hh.append(.85); d=(g-s_).normalized(); rr.append((0,-math.asin(d.z),math.atan2(d.y,d.x))); d2('trail',c,c-d*7,w=.35,col=Vi)
        elif f>=1 and q-th<.45: hit(t,t-(q-th),g+V((0,0,.4)),Vi,2.6,.55,(1,.9,1)); pp.append(g); hh.append(.8*(1-(q-th)/.45)); rr.append((0,1.1,0))
    pp and SV.set(pp,hh,rr); P2.set([(x-1.2-i*.8,yk+sin(i*2.3)*1.1,.35+.1*i) for i in range(18)],[.35+.07*i for i in range(18)],[.25+.04*i for i in range(18)],((.14,.05,.25),(.42,.28,.62),(.80,.70,.95))); shoot((x+1.0,-23.5,2.7),(x-.4,-7,5.2),27,hand=1.4); lights((x,yk,5),.8,1,(.92,.82,1),(.5,.12,1),1.5); d2('speed',ang=0,k=.35,col=(.9,.8,1))
VP=(-7.5,-3.0,5.5)
@sh(f4+4.92)
def f4e(t,u):   # she opens a hole where the air was
    q=t-f4-4.92; ar(t,'violet',crowd=.05); k=ss(q,0,.35); e=ei(.15,1.18,q,1.7); p=V((9.5,-9.0,0)).lerp(V((-3.4,-4.4,2.2)),e); pose(KA,track(q,[(0,'guard'),(.25,B(t=(.7,0,0),h=(-.5,0,0),l=(1.7,.3,0),r=(1.7,.3,0),el=.15,er=.15,a=(1.0,.1),b=(-.8,.1),ka=1.3,kb=.6,z=-.75)),(.7,B(t=(.6,0,0),h=(-.5,0,0),l=(2.1,.3,0),r=(2.0,.3,0),el=.1,er=.1,a=(-.3,.1),b=(-.6,.1),ka=.4,kb=.6)),(1.15,'fly')])); body(KA,p.x,p.y,p.z,yaw=pi/2,pitch=.9*ss(q,.4,.9)); whitek(t,.8,0); face(KA,t,lit=1,angry=.8,open=.8,sad=.3); OV.set(t*1.6,VP,2.4*k+.2*sin(t*11)); VS[0].set(t,(VP[0],VP[1]+.4,VP[2]),6.8*k,-t*1.8,face=-.5); VS[1].set(t,(VP[0],VP[1]+.8,VP[2]),10*k,t*1.1,al=.6,face=-.5); w=np.linspace(0,1,26); RV.set([[(VP[0]+(2.6+16*s)*cos(i*.524+t*2.2-s*3.0)*1.0,VP[1]+(2.6+16*s)*.45*sin(i*.524+t*2.2-s*3.0),VP[2]+(2.6+9*s)*sin(i*.524+t*2.2-s*3.0)*.8) for s in w] for i in range(12)],.24*k,t=t*2); S1.set(*(lambda f,a: (np.stack([VP[0]+18*(1-f)**.7*np.cos(a),VP[1]+9*(1-f)**.7*np.sin(a),VP[2]*f+2.5*np.sin(a*3)*f*(1-f)],1),.38*np.minimum(1,(1-f)*4),np.stack([a+t*3,a*2,t*4+a],1)))((S1.u[:,0]+t*.8)%1,S1.u[:,1]*6.28+t)); d2('warp',VP,kind='swirl',r=12,k=1.3*k); d2('lines',VP,k=.4,col=(.8,.6,1)); [d2('sparks',fist(KA,s)+V((0,0,-.2)),q=(t*3)%1,r=1.6,col=(1,.8,.5),n=9,seed=int(t*3)+j) for j,s in enumerate('LR') if .2<q<.7]; shoot((2.6,-21.5,3.0),(.6,-4.5,4.9),24,roll=.08*sin(q*3)); lights(p+V((0,0,4)),.9,1,(.92,.82,1),(.5,.12,1),1.8)
FZ=V((-3.4,-4.4,2.2)); FB=B(t=(-.25,.1,.2),h=(-.35,.1,.2),l=(1.6,.8,0),r=(2.0,.6,0),el=.3,er=.3,a=(.6,.2),b=(-.3,.2),ka=.6,kb=.9)
@sh(f4+6.12)
def f4f(t,u):   # and Time closes his hand
    q=t-f4-6.12; k=ez(.10,.35,q); tf=f4+6.12+min(q,.12); ar(tf,'violet','blue',k,crowd=0); pose(KA,FB); body(KA,*FZ,yaw=pi/2,pitch=.5); AW.set(tf,KA.location,1.0,.6,.6); lit((.86,.94,1),7); face(KA,lit=1,angry=.6,open=.8,wide=.5); c=V((-3.4,1.5,5.4)); CL[0].set(tf,c,8.2,0,1.2*ez(0,.3,q)); HA[0].set(tf,c-V((0,.1,0)),7.4,-2.2*ez(0,.5,q)); HA[1].set(tf,c-V((0,.1,0)),5.4,-9*ez(0,.55,q)); CF.set(tf,(-3,0,0),9,26,1,22,1.6,ss(q,.0,.6)); S1.hang(tf*.0,(-3.4,-1.4,.5),9,9,.34,1,60,3); d2('grade',mode='time',k=k); d2('warp',(-3.4,-4.4,5),kind='ring',r=30*ez(.08,.6,q),k=1-ez(.08,.6,q)); orb(u,(-3.4,-4.4,4.6),13.5,.5,-.15,3.0,5.0,29); lights(FZ+V((0,0,4)),1.0,1,(.78,.9,1),(.15,.5,1),1.8)
@sh(f4+7.30)
def f4g0(t,u): ar(t,'god',crowd=0); q=t-f4-7.30; four(t,'j',j=track(q,[(0,'cast'),(.20,'cast'),(.36,B(t=(.1,0,.3),h=(0,0,-.3),l=(.2,.4,0),r=(1.15,.05,0),el=.6,er=1.55),'x')])); face(JU,t,angry=1,smile=.4); jseal(t,1,7.5); cu(JU,u,.35,.28,5.0,40,-.7,4.2); lights(head(JU),1.5,1,(1,.8,.5),(1,.65,.25),1.8); d2('flare',fist(JU),r=2.6*ss(q,.2,.36),col=G_,k=1)
def bind(t,k,n=16,c=None,loose=0):   # out of the floor, round him, tight
    c=c or V((-3.4,-4.4,4.6)); w=np.linspace(0,1,44); o=[]
    for i in range(n):
        a=i*2*pi/n+.2; g=np.array([c.x+cos(a)*(8+2*(i%3)),c.y+sin(a)*(7+2*(i%3)),-1.0]); e=np.array([c.x+cos(a+.5)*1.25,c.y+sin(a+.5)*.95,c.z-1.6+3.2*((i*5)%n)/n]); m=(g+e)/2+np.array([0,0,3.5+2*(i%2)]); s=w[:,None]; p=(1-s)**2*g+2*s*(1-s)*m+s*s*e; tw=np.clip((w-.74)/.26,0,1); an=a+.5+tw*4.4; rr_=np.stack([c.x+np.cos(an)*1.3,c.y+np.sin(an)*1.0,e[2]+0*an],1); p=np.where((w>.74)[:,None],rr_,p*1.0); p[:,2]+=.18*np.sin(w*9+t*7+i)*(1-k*.6); o.append(p)
    CN.set(o,.40,show=k)
@sh(f4+7.78)
def f4g(t,u): q=t-f4-7.78; ar(t,'god',crowd=0); pose(KA,track(q,[(0,FB),(.55,'bound','x'),(1.2,'bound')])); body(KA,*FZ.lerp(V((-3.4,-4.4,2.0)),.5),yaw=pi+.3,pitch=.05*sin(t*9)); whitek(t,1-.5*ss(q,.4,1),0); face(KA,t,lit=1,angry=1,open=.7*ss(q,.4,.6)); bind(t,ez(0,.55,q,2)); S1.burst(t,f4+7.80,(-3.4,-4.4,0),9,17,.34,60); JS[1].set(t,(-3.4,-4.4,.12),10,t*.6,1.2*ss(q,0,.4),flat=True); hit(t,f4+8.30,(-3.4,-5.2,4.6),G_,3.4,.8); orb(u,(-3.4,-4.4,4.3),12.5,2.7,3.3,2.0,2.8,28,tz=4.8); lights(FZ+V((0,0,3)),1.0,1,(1,.86,.62),(1,.6,.2),1.7)
def ball(t,r,s,c,k,sol): p=fist(r,s); sol.set(t,p+V((0,0,.6))*0+(V((-3.4,-4.4,4.6))-p).normalized()*1.2,1.25*k); return p
@sh(f4+9.02)
def g_w(t,u): ar(t,'god',crowd=0); four(t,'w',look=(-3.4,-4.4),w='cast'); face(WA,t,angry=1,open=.7); wfire(t,1.3); p=fist(WA); PB.set([p+V((sin(i*2.4+t*9)*.5,cos(i*1.9+t*7)*.5,.4*sin(i+t*8)))+(V((-3.4,-4.4,4.6))-p).normalized()*1.4 for i in range(10)],[.5+.25*u]*10,[.25+.05*(i%3) for i in range(10)]); d2('flare',p,r=3.4,col=Re,k=1); arcs(t,p-V((0,0,1.4)),1.5,3,(1,.8,.35),5,.07); cu(WA,u,.55,.45,4.9,38,-.4,4.1); lights(head(WA),1.4,1,(1,.7,.45),(1,.3,.08),2)
@sh(f4+9.54)
def g_d(t,u): ar(t,'violet',crowd=0); four(t,'d',look=(-3.4,-4.4),d='cast'); face(DE,t,smile=1,angry=.6,open=.3); dvoid(t); p=ball(t,DE,'R',Vi,.6+.6*u,OV); d2('flare',p,r=3.2,col=Vi,k=1); cu(DE,u,-.50,-.42,4.9,38,-.4,4.1); lights(head(DE),1.3,-1,(.92,.75,1),(.5,.12,1),2)
@sh(f4+10.06)
def g_t(t,u): ar(t,'blue',crowd=0); four(t,'t',look=(-3.4,-4.4),t=B(t=(.05,0,-.3),h=(0,0,.3),l=(1.55,.05,0),r=(.4,.1,0),el=.05,er=.8,a=(.1,.06),b=(-.1,.06))); face(TM,t,angry=.8,wide=.4); tclock(t,1,5.4); p=fist(TM,'L'); CL[1].set(t,p+(V((-3.4,-4.4,4.6))-p).normalized()*1.4,2.0,t*3,face=TM.rotation_euler.z); d2('flare',p,r=3.0,col=Bl,k=1); cu(TM,u,.45,.38,5.1,37,-.4,4.2); lights(head(TM),1.3,1,(.78,.9,1),(.12,.45,1),2)
@sh(f4+10.58)
def g_j(t,u): ar(t,'god',crowd=0); four(t,'j',look=(-3.4,-4.4),j='cast'); face(JU,t,angry=1,open=.5); jseal(t,1,8); p=ball(t,JU,'R',G_,.6+.6*u,OG); d2('flare',p,r=3.4,col=G_,k=1); cu(JU,u,-.42,-.34,5.0,38,-.6,4.1); lights(head(JU),1.4,-1,(1,.8,.5),(1,.65,.25),2)
def beamto(s,t,p,q,r,al=1): p,q=V(p),V(q); d=q-p; s.set(t,p,(r,r,d.length),al,d.to_track_quat('Z','Y').to_euler())
mg=S_('@merge'); MC=V((-3.4,-4.4,4.4)); HT['m1']=(mg+1.02,'black')
@sh(f4+11.08)
def m_a(t,u):   # four colours, one small target
    q=t-mg; ar(t,'god',crowd=0); four(t,look=(-3.4,-4.4),w='cast',d='cast',t=B(t=(.05,0,-.3),l=(1.55,.05,0),r=(.4,.1,0),el=.05,er=.8),j='cast'); pose(KA,'bound'); body(KA,-3.4,-4.4,2.0,yaw=pi+.2,pitch=-.15*ss(q,0,.6)); face(KA,t,lit=1,angry=1,open=1); AW.set(t,KA.location,1,.5,.6); bind(t,1); k=ei(-.10,.22,q,1.5); [beamto(s,t,fist(r,h),fist(r,h).lerp(MC,max(.02,k)),w*(1+.15*sin(t*40+i)),1. if q>-.12 else 0) for i,(s,r,h,w) in enumerate(((BR,WA,'R',.95),(BV,DE,'R',.95),(BB,TM,'L',.95),(BG,JU,'R',1.1)))]; q>.18 and [d2('flare',MC,r=(3+7*ss(q,.2,1.0))*(1-.2*i),col=c,k=.8) for i,c in enumerate((Re,Vi,Bl,G_))]; d2('warp',MC,kind='pinch',r=16*ss(q,.2,1),k=1.1*ss(q,.2,1)); q>.2 and OW.set(t*3,MC,.6+3.0*ss(q,.2,1.0)); hit(t,mg+1.02,MC,(1,.9,1),9,1.5); wfire(t,.8,20); shoot((-14+2*u,-27,17),(-1.5,1,4.4),25,hand=1.6); lights((-3.4,-4.4,6),1.2,1); d2('flash',k=ei(.92,1.02,q)*(q<1.02),col=(1,1,1))
@sh(mg+1.10)
def m_b(t,u):   # seen from the end of the world
    q=t-mg-1.02; ar(t,'god',crowd=0,ruin=q>.35); r=58*ez(0,1.4,q,2.4); DG.set(t,(0,0,0),r,.95*(1-ss(q,1.0,1.9))); DV.set(t*1.3,(-1,1,0),r*.80,.95*(1-ss(q,.9,1.8))); DW.set(t*1.6,(0,0,0),r*.55,(1-ss(q,.7,1.6))); PB.blast(t,mg+1.02,(0,0,2),40,1.9,.9,k=1.2,cols=((.60,.06,.20),(1,.42,.20),(1,.92,.7))); [shock(R_,t,mg+1.02+d,(0,0,1+3*i),(95,75,60)[i],1.5) for i,(R_,d) in enumerate(((R2,0),(R1,.15),(R3,.3)))]; BW.set(t,(0,0,0),(5*(1-ss(q,.6,1.7)),5*(1-ss(q,.6,1.7)),200),.95); [bolts(t,(0,0,3),(cos(i*1.05+int(t*12))*46,sin(i*1.05+int(t*12))*46,26),c,1,.6) for i,c in enumerate((Re,Vi,Bl,G_,Re,Vi)) if q<1.4]; S1.burst(t,mg+1.02,(0,0,2),34,16,1.0,80); S2.burst(t,mg+1.05,(0,0,2),44,14,1.3,70); d2('warp',(0,0,4),kind='ring',r=90*ez(0,1.2,q),k=1.2*(1-ez(0,1.2,q))); d2('glow',(0,0,6),r=60,k=1.6*(1-ss(q,.3,1.7)),col=(1,.80,.85)); d2('flash',k=1-ez(0,.45,q,2),col=(1,1,1)); shoot((4,-122,88),(0,4,10),25,hand=1.2)
@sh(mg+3.15)
def m_c(t,u):   # what is left
    q=t-mg-3.15; ar(t,'ruin',ruin=1,up=(0,1,4),crowd=0); PD.set([(sin(i*2.4)*(6+i*.9),cos(i*1.9)*(6+i*.8),1.5+i*.35+2.0*u) for i in range(26)],[2.6+.09*i for i in range(26)],[.35+.45*u+.006*i for i in range(26)]); S1.hang(t,(0,0,1),26,18,.6,1,80,6); ME.rise(t,(0,0,0),20,18,.12,.12); d2('embers',n=40,col=(1,.45,.12),k=1.); shoot((-8+3*u,-25,3.2),(0,2,8),24); lights((0,0,4),.6); d2('glow',(0,0,0),r=14,k=.7*(1-u),col=(1,.5,.35))
cr=S_('@crater')
def incrater(t,yaw=2.5,**f): lie(KA,.3,-.2,-2.42,yaw,t); face(KA,t,**(f or dict(blink=.6,sad=1,open=.2)))
def ash(t,k=1): ME.rise(t,(0,0,0),16,15,.09,.10,k); d2('embers',n=26,col=(1,.45,.14),k=.8*k); S1.hang(t*.5,(0,2,4),26,16,.5,1,60,9)
@sh(cr)
def crater_(t,u): ar(t,'ruin',ruin=1,up=(0,1,4),crowd=0); ash(t); incrater(t); k=1-ss(u,.05,.75); AW.set(t,(0,-.2,-2.4),1.0,.75*k,.8*k); MW.rise(t,(0,0,-2.3),2.5,6,.05,.3,k); lit((.86,.94,1),7*k); face(KA,t,blink=.55,lit=0,sad=1,open=.25); PD.set([(sin(i*2.4)*9,cos(i*1.9)*9,.5+.3*i) for i in range(16)],[1.6+.1*i for i in range(16)],[.5+.4*u+.005*i for i in range(16)]); e=u*u*(3-2*u); shoot((1.5,-8.5+1.5*e,lerp(24,11,e)),(.2,-.4,-2),29,roll=.2*u); lights((0,0,1),.8,1,(1,.85,.75),(.6,.7,1),1)
RIM_=dict(w=(6.6,8.2,.1),d=(-6.8,8.0,2.4),t=(-13.0,3.0,.1),j=(0,11.5,.1))
def rimgods(t,who='wdtj',look=(0,0),**po):
    for c,r in zip('wdtj',(WA,DE,TM,JU)):
        if c in who: p=RIM_[c]; v=po[c] if c in po else dict(w='stand',d='open',t='stand',j='stand')[c]; pose(r,alive(v,t,r)); P(r,'head',.38,0,.05*sin(t+r['s'])); put(r,p[0],p[1],p[2]+(.3*sin(t*1.4) if c=='d' else 0),yaw=yw(p,look),sc=r['sc']); face(r,t,angry=.4,smile=.4)
@sh(S_('w4')-.15)
def w4(t,u): ar(t,'ruin',ruin=1,up=(0,1,4),crowd=0); ash(t); rimgods(t); say(WA,t,'w4',smile=.9,angry=.6); wfire(t,.7,26); shoot((1.0+.7*u,-6.0,1.5),(6.0,8.2,7.3),27); lights(V((3,8,8)),1.5,1,(1,.75,.55),(1,.35,.15),1.5)
@sh(S_('gl2')-.1)
def gl2(t,u): ar(t,'ruin',ruin=1,up=(0,1,4),crowd=0); ash(t); rimgods(t); laugh(WA,t); put(WA,*RIM_['w'],yaw=yw(RIM_['w'],(0,0)),sc=WA['sc']); face(DE,t,smile=1,open=.35+.2*sin(t*12)); face(JU,t,smile=.9,open=.3+.2*sin(t*10)); face(TM,t,smile=.8); wfire(t,.7,26); incrater(t); shoot((-3.4,-13.5+u,1.5),(-.4,8,6.8),24); lights(V((0,8,9)),1.7,1,(1,.75,.55),(1,.35,.15),1.5)
bk=S_('@black')
@sh(bk)
def black(t,u):   # the light goes out behind his eyes
    q=t-bk; ar(t,'ruin',ruin=1,up=(0,1,4),crowd=0); ash(t,1-u); k=ss(q,.55,1.5); lie(KA,0,0,-2.42,.0,t*.3,B(h=(.02,0,.2+.10*sin(q)),l=(.5,1.1,0),r=(.2+.25*bump(q,.1,.4,.5,.9),1.25,0),el=.5,er=.3)); lit(mix((.70,.75,.85),(.0,.0,.0),k),.8*(1-k)); face(KA,t,blink=.35+.25*ss(q,1.6,2.4),lit=1,sad=1,open=.18*(1-k)); h=head(KA); shoot(h+V((1.5-.4*u,-1.2,3.3)),h+V((0,.15,0)),44,roll=.35-.1*u); lights(h,.45*(1-.4*u),1,(.95,.88,.85),(.6,.7,1),.8); d2('fade',k=ss(q,1.9,2.75))
# ================================================================ 6. the father
vo=S_('@void'); KV=(0,0)
def kv(t,v=None,yaw=pi,**f): pose(KA,alive(v if v is not None else 'stand',t,KA,1.2)); put(KA,0,0,yaw=yaw); face(KA,t,**f)
def fav(t,p,v=None,yaw=0,z=0,**f): pose(FA,alive(v if v is not None else 'stand',t,FA)); put(FA,p[0],p[1],z,yaw=yaw,sc=FA['sc']); face(FA,t,**f); h=head(FA); d2('glow',(p[0],p[1]+1,h.z-1.2),r=5.2,k=.30,col=(1,.74,.36)); alight(1,(p[0],p[1]-1.2,h.z+1.5),260,(1,.74,.40))
def vl(p,e=.4,s=1): lights(p,e*1.45,s,(1,.86,.64),(1,.68,.36),1.5); KEY.data.specular_factor=0
def rip(t,p,k=1): [d2('ripple',(p[0],p[1],.03),r=.6+3.2*f,k=k*(1-f)) for f in[(t*.35+i/3)%1 for i in range(3)]]
@sh(vo)
def void_(t,u): vd(t); q=t-vo; kv(t,B(t=(.10,0,0),h=(.35-.35*ss(q,.9,1.7),0,0),l=(.1,.14,0),r=(.1,.14,0),el=.2,er=.2),blink=1-ss(q,.7,1.2)); rip(t,KV); d2('fade',k=1-ss(q,0,.9)); dol(u,(5.4,-20,7.5),(4.0,-17.5,5.8),(0,1.5,5.6),(0,1.5,5.2),25); vl((0,0,4.6),.45); RIM.data.specular_factor=0
@sh(S_('k8')-.35)
def k8(t,u): vd(t); kv(t,B(h=(-.08,.05,.5*sin((t-S_('k8'))*1.6)),l=(.15,.2,0),r=(.15,.2,0),el=.35,er=.35),open=.75*talk(t,'k8'),wide=.4,sad=.4); rip(t,KV); cu(KA,u,.55,.30,4.7,44,.05,4.35); vl(head(KA),.42)
li=S_('@light')
def fwalk(t): return lerp(46,6.2,ss(t,li-.3,S_('@kneel')-.1))
@sh(li)
def light_(t,u): vd(t); y0=fwalk(t); kv(t,B(h=(-.02,0,0),l=(.1,.14,0),r=(.1,.14,0),el=.25,er=.25)); go(FA,t,li-.3,S_('@kneel')-.1,(0,46),(0,6.2),ease=lambda x:x*x*(3-2*x)); face(FA,t,smile=.2); k=ss(u,0,.5); d2('flare',(0,y0,5),r=9*k*(.4+.6*(y0/46)),k=1.1*k,col=(1,.80,.45)); d2('rays',(0,y0+3,6),k=.7*k,col=(1,.78,.42)); d2('glow',(0,y0,4.6),r=9,k=.7*k,col=(1,.74,.36)); rip(t,(0,y0)); rip(t,KV); alight(1,(0,y0-1.5,7),900*k,(1,.74,.4)); shoot((2.9-.4*u,-8.6,4.9),(.2,12,4.9),27); vl((0,0,4.6),.25)
@sh(S_('k9')-.3)
def k9(t,u): vd(t); y0=fwalk(t); kv(t,B(t=(-.03,0,.05),h=(-.02,0,0),l=(.2,.18,0),r=(.2,.18,0),el=.45,er=.45),open=.75*talk(t,'k9'),wide=.45,sad=.5); go(FA,t,li-.3,S_('@kneel')-.1,(0,46),(0,6.2),ease=lambda x:x*x*(3-2*x)); face(FA,t); alight(1,(0,y0-1.5,7),700,(1,.74,.4)); cu(KA,u,-.45,-.28,4.6,45,.05,4.35); vl(head(KA),.42,-1); d2('glow',(0,y0,5),r=8,k=.4,col=(1,.74,.36))
kn=S_('@kneel'); FK=(0,3.55)
@sh(kn-.35)
def kneel_(t,u): vd(t); q=t-kn; kv(t,h_:=B(h=(-.05+.22*ss(q,.5,1.3),0,0),l=(.12,.16,0),r=(.12,.16,0),el=.3,er=.3),wide=.4,sad=.4); s=ss(q,-.3,.35); go(FA,t,kn-.9,kn+.35,(0,6.2),(0,FK[1])) if q<.35 else fav(t,FK,track(q,[(.35,'stand'),(1.2,'kneelup')]),smile=.4,sad=.3); face(FA,t,smile=.4,sad=.3); rip(t,FK); dol(u,(-13.0,-1.4,4.2),(-11.2,-1.0,3.7),(0,1.8,3.7),(0,1.8,3.5),29); vl((0,2,4.6),.5,-1); RIM.data.specular_factor=0; alight(1,(0,2.4,7.4),420,(1,.74,.40))
FKN=np.array(PO['kneelup']); 
@sh(S_('f1')-.45)
def f1_(t,u): vd(t); kv(t,wide=.5,sad=.4); fav(t,FK,B(t=(.06,0,0),h=(-.12,.03,0),l=(.6,.1,0),r=(.9,.10,0),el=.5,er=.5,a=(1.5,.05),b=(-.05,.05),ka=1.55,kb=1.6,z=-1.02),open=.8*talk(t,'f1'),smile=.45,sad=.55); cu(FA,u,-.38,-.20,4.0,46,.1,3.55); vl(head(FA),.45)
@sh(S_('k10')-.55)
def k10(t,u): vd(t); q=t-S_('k10')+.55; kv(t,B(t=(-.04*ss(q,0,.3),0,0),h=(.10,.0,0),l=(.12,.16,0),r=(.12,.16,0),el=.3,er=.3),open=.75*talk(t,'k10'),wide=.8,sad=.8); fav(t,FK,'kneelup'); cu(KA,u,.30,.14,4.1,48,.0,4.4); vl(head(KA),.42); d2('tear',at(KA,'head',(.42,-.66,4.52)),k=.0)
@sh(S_('f2')-.45)
def f2_(t,u): vd(t); q=t-S_('f2')+.45; kv(t,B(h=(.15,0,0),l=(.12,.16,0),r=(.12,.16,0),el=.3,er=.3),wide=.4,sad=.7); fav(t,FK,B(t=(.05,0,0),h=(-.08+.16*bump(q,.0,.25,.25,.5),0,0),l=(.6,.1,0),r=(.6,.10,0),el=.5,er=.5,a=(1.5,.05),b=(-.05,.05),ka=1.55,kb=1.6,z=-1.02),open=.8*talk(t,'f2'),smile=.6,sad=.6); cu(FA,u,.38,.18,4.2,46,.1,3.5); vl(head(FA),.45)
@sh(S_('k11')-.4)
def k11(t,u): vd(t); kv(t,B(t=(.06,0,0),h=(.08,.03*sin(t*5),.05),l=(.30,.2,0),r=(.30,.2,0),el=.7,er=.7),open=.85*max(talk(t,'k11'),talk(t,'k11b')),sad=1,angry=.2,frown=.4); fav(t,FK,'kneelup',sad=.8); cu(KA,u,-.34,-.12,4.2,47,.0,4.4); vl(head(KA),.42,-1)
@sh(S_('f3')-.75)
def f3_(t,u): vd(t); q=t-S_('f3')+.75; kv(t,sad=.8); fav(t,FK,B(t=(.16,0,0),h=(-.05+.17*ss(q,.1,.7),0,.05),l=(.6,.1,0),r=(.6,.10,0),el=.5,er=.5,a=(1.5,.05),b=(-.05,.05),ka=1.55,kb=1.6,z=-1.02),open=.75*talk(t,'f3'),sad=1,blink=.25); cu(FA,u,.42,.22,4.2,46,-.05,3.5); vl(head(FA),.42)
vi=S_('@vision')
@sh(vi)
def vision(t,u):   # how a sky is stolen
    q=t-vi; vd(t); k=ss(q,.2,1.0)*(1-ss(q,3.2,3.75)); [setattr(o,'hide_render',True) for o,_ in MV['mem']]; kv(t,B(h=(-.45,0,0),t=(-.05,0,0),l=(.15,.2,0),r=(.15,.2,0),el=.35,er=.35),wide=.8); fav(t,FK,B(t=(.18,0,0),h=(.35,0,0),l=(.6,.1,0),r=(.6,.10,0),el=.5,er=.5,a=(1.5,.05),b=(-.05,.05),ka=1.55,kb=1.6,z=-1.02),sad=1)
    c=V((0,48,2)); TG.hide_render=k<.02; TG.location=c-V((0,0,3)); TG.scale=(1.35,)*3; TG.rotation_euler=(-.12*ss(q,1.6,3),0,0); setm(TG.material_slots[0].material,al=k*(1-.45*ss(q,1.6,3.2)))
    P_=dict(w=(17,44,12),d=(-17,44,13),t=(11,40,1),j=(-11,40,1))
    for (n,p),r,s,co in zip(P_.items(),(WA,DE,TM,JU),(BR,BV,BB,BG),(Re,Vi,Bl,G_)): pose(r,'cast'); put(r,*p,yaw=yw(p,(0,48)),sc=r['sc']*1.15); r.children[0].hide_render=k<.35; face(r,angry=1); f=fist(r); beamto(s,t,f,f.lerp(c+V((0,-4,16)),max(.02,ez(1.0,1.35,q))),.8,k*(q>1.0)); d2('flare',f,r=3.5*k*(q>.9),col=co,k=.9*k)
    d2('flare',c+V((0,-4,16)),r=9*k*ss(q,1.3,1.6),k=k,col=(1,.9,.8)); d2('warp',(0,40,14),kind='heat',r=26,k=.7*k); CR_.set(t,(0,56,18),19*k+.1,t*.1,1.2,al=.55*k*(1-ss(q,1.8,3))); S1.hang(t,(0,46,0),26,30,.7,k,40,10); shoot((3.8-1.0*u,-10.8,3.1),(0,30,12.0),24); vl((0,2,4),.32); lights((0,40,12),1.3); d2('glow',(0,48,16),r=26,k=.55*k,col=(1,.70,.32))
@sh(S_('f4')-.4)
def f4_(t,u): vd(t); kv(t,wide=.5,sad=.4); q=t-S_('f4')+.4; fav(t,FK,track(q,[(0,'kneelup'),(1.3,'stand')]),yaw=0,open=.75*max(talk(t,'f4'),talk(t,'f4b')),angry=.1,sad=.4); r=ss(q,1.0,2.6); CR_.set(t,(0,FK[1]+2.6,6.4),5.0*r+.05,t*.12,1.2,al=.75*r); dol(u,(-10.0,-3.0,3.0),(-8.2,-4.6,2.8),(0,2.3,4.3),(0,2.7,5.0),30); vl(head(FA),.5); alight(2,(0,FK[1]+2,6),500*r,(1,.7,.35))
FS=(0,3.3)
@sh(S_('k12')-.4)
def k12(t,u): vd(t); kv(t,B(h=(-.12,0,.05),t=(-.05,0,0),l=(.2,.2,0),r=(.2,.2,0),el=.5,er=.5),open=.75*talk(t,'k12'),wide=.9,sad=.3); cu(KA,u,.22,.38,4.2,47,.05,4.4); vl(head(KA),.42)
@sh(S_('f5')-.35)
def f5(t,u): vd(t); kv(t,sad=.5); fav(t,FS,B(t=(.03,0,.12),h=(.02,0,.06),l=(.1,.15,0),r=(.3,.15,0),el=.3,er=.8),open=.75*max(talk(t,'f5'),talk(t,'f5b')),sad=.7,angry=.45); cu(FA,u,-.44,-.24,4.3,45,-.05,4.45); vl(head(FA),.45)
def fhand(t,k=1): return B(t=(.10*k,0,.12*k),h=(.22*k,0,-.05),l=(.1,.12,0),r=(1.05*k+.1,-.05,.1),el=.25,er=.25)
@sh(S_('f6')-.5)
def f6(t,u): vd(t); q=ss(t,S_('f6')-.5,S_('f6')+.4); kv(t,B(h=(-.20,0,0),l=(.12,.16,0),r=(.12,.16,0),el=.3,er=.3),wide=.4,sad=.5); fav(t,(0.35,2.75),fhand(t,q),open=.75*max(talk(t,'f6'),talk(t,'f6b')),smile=.35); dol(u,(-9.0,-3.6,4.4),(-7.0,-6.0,4.4),(0,1.4,4.4),(0,1.4,4.5),33); vl((0,1.5,4.8),.5,-1); rip(t,KV)
@sh(S_('k13')-.45)
def k13(t,u): vd(t); q=t-S_('k13')+.45; kv(t,B(t=(.16,0,0),h=(.05+.32*ss(q,0,.6),0,.05),l=(.15,.12,0),r=(.15,.12,0),el=.3,er=.3),open=.7*max(talk(t,'k13'),talk(t,'k13b')),sad=1,frown=.5,blink=.3); fav(t,(0.35,2.75),fhand(t)); cu(KA,u,-.50,-.32,4.0,47,-.55,4.3); vl(head(KA),.40,-1)
@sh(S_('f7')-.5)
def f7(t,u): vd(t); kv(t,B(h=(.25-.35*ss(t,S_('f7'),S_('f7')+1.0),0,0),l=(.15,.12,0),r=(.15,.12,0),el=.3,er=.3),sad=.8); fav(t,(0.35,2.75),fhand(t),open=.75*talk(t,'f7'),smile=.4,sad=.2); cu(FA,u,-.36,-.16,4.1,46,-.05,4.4); vl(head(FA),.48)
@sh(S_('f8')-.45)
def f8(t,u): vd(t); kv(t,B(h=(-.15,0,0),l=(.15,.12,0),r=(.15,.12,0),el=.3,er=.3),wide=.4,sad=.4); fav(t,(0.35,2.75),fhand(t),open=.8*max(talk(t,'f8'),talk(t,'f9')),angry=.15,sad=.35); cu(FA,u,.24,.08,3.9,47,.0,4.4); vl(head(FA),.45)
re_=S_('@remember')
@sh(re_)
def remember(t,u): rm(t); show('room','bread'); bread(t,(-.15,1.25,2.78)); shoulder(t,.9); pose(KA,'stand'); put(KA,*KP,yaw=.6); face(MO,t,smile=1,open=.15); y=MO.rotation_euler.z; cu(MO,u,.55,.35,3.6,48,.05,4.5); lights(head(MO),.55,1,(1,.86,.64),(1,.72,.45),1.3); d2('grade',mode='dream',k=1.); d2('flash',k=1-ez(0,.45,t-re_)+ei(1.2,1.45,t-re_),col=(1,.95,.84))
@sh(re_+1.45)
def resolve(t,u): vd(t); q=t-re_-1.45; kv(t,B(t=(.02,0,0),h=(.10-.2*ss(q,.1,.8),0,0),l=(.2,.2,0),r=(.2,.2,0),el=.9*ss(q,.3,.9),er=.9*ss(q,.3,.9)),sad=.6*(1-ss(q,.3,1.1)),angry=.7*ss(q,.3,1.1)); p=fist(KA); cu(KA,u,-.62,-.44,4.6,42,-1.2,3.3); vl(p,.7); alight(1,p+V((-1.6,2.6,1.2)),260,(1,.80,.50)); d2('flare',p+V((0,.6,0)),r=.8*ss(q,.5,.9),k=.7,col=(1,.75,.3))
@sh(S_('k14')-.35)
def k14(t,u): vd(t); kv(t,B(t=(.03,0,0),h=(-.08,0,0),l=(.2,.2,0),r=(.2,.2,0),el=.9,er=.9),open=.85*talk(t,'k14'),angry=.65,sad=.35); cu(KA,u,.20,.02,3.9,47,-.02,4.42); vl(head(KA),.48); MG.rise(t,(0,0,0),3,7,.035,.15,1); d2('glow',(0,.5,4),r=5,k=.3*u,col=G_)
@sh(S_('f10')-.5)
def f10(t,u):   # rise
    vd(t); q=t-S_('f10')+.5; k=ss(q,.1,.8); kv(t,angry=.6); lit((1,.86,.50),6*k); fav(t,FS,B(t=(-.06,0,0),h=(-.05,0,0),l=(.3,.5,0),r=(.3,.5,0),el=.3,er=.3),open=.85*talk(t,'f10'),lit=float(k>.05),smile=.3); k>.1 and eyes(FA,(1,.80,.40),.9*k); w=ss(q,1.0,2.4); CR_.set(t,(0,FS[1]+2.6,6.0),7*w+.05,t*.4,1.2); AG.set(t,FA.location,1.3,w,.7); d2('rays',(0,FS[1]+3,6),k=1.0*w,col=(1,.8,.45)); cu(FA,u,-.10,.08,4.4,41,-.35,4.3); vl(head(FA),.5+.5*w); d2('flash',k=ei(E_('f10')+.1,S_('@back')-.02,t,2),col=(1,.96,.86))
# ================================================================ 7. the true awakening
ba=S_('@back'); GD=(1,.80,.40)
@sh(ba)
def back_(t,u): ar(t,'ruin',ruin=1,up=(0,1,4),crowd=0); ash(t); rimgods(t); incrater(t,2.5,blink=1); wfire(t,.6,24); d2('flash',k=1-ez(0,.3,t-ba),col=(1,.96,.86)); orb(u,(0,1,0),25,.35,.05,13,9.5,25,tz=2.5); lights((0,4,8),1.2,1,(1,.75,.55),(1,.35,.15),1.4)
@sh(S_('w5')-.15)
def w5(t,u): ar(t,'ruin',ruin=1,up=(0,1,4),crowd=0); ash(t); k=ss(t,S_('w5b')-.1,S_('w5b')+.9); rimgods(t,'wj'); pose(WA,alive(B(t=(-.04,0,0),h=(.36-.3*k,0,.3*k),l=(.3,.5,0),r=(.3,.5,0),el=1.0,er=1.0),t,WA)); put(WA,*RIM_['w'],yaw=yw(RIM_['w'],(0,0))+.7*k,sc=WA['sc']); say(WA,t,'w5','w5b',smile=.6,angry=.4); wfire(t,.6,24); shoot((1.2+.5*u,-4.2,2.2),(6.2,8,7.0),30); lights(head(WA),1.3,1,(1,.75,.55),(1,.35,.15),1.5)
tb=S_('@true')
def roots(t,k,w=1.):   # the law of the first one, writing itself back into the stone
    c=MV['cracks']; o=[]; s=np.linspace(0,17,18)
    for i in range(18):
        o.append(c[i]); 
        for j in(4,8,11,14): d=c[i][j]-c[i][j-1]; a=math.atan2(d[1],d[0])+(.75 if (i+j)%2 else -.75); L=(18-j)*.55; o.append(np.stack([c[i][j,0]+np.cos(a+.18*np.sin(s*.9+i))*s*L/9,c[i][j,1]+np.sin(a+.18*np.sin(s*.9+i))*s*L/9,0*s+.05],1))
    p=np.array(o[:90]); r=np.hypot(p[...,0],p[...,1]); p[...,2]=.09; RT.set(p,(.34*np.linspace(1,.12,18)[None]*np.where((np.arange(90)%5==0)[:,None],1,.5))*np.clip((k*46-r)/4,0,1)*w,True,t)
def pillar_(t,k,r=5.5,h=170): BG.set(t,(0,0,-2.6),(r*k,r*k,h)); q=FG.r[:26]; a=q[:,0]*6.28; FG.set(t,np.stack([np.cos(a)*r*1.1,np.sin(a)*r*1.1,0*a-.2],1),(3+5*q[:,1])*k,.9*k); MG.rise(t,(0,0,-2),11,26,.10,.9,k); d2('glow',(0,0,6),r=26,k=.8*k,col=G_)
def godk(t,k=1,halo=1,silk=1,yb=None):   # nothing burns now. a crown of light, silk of light, a quiet that bends the air
    p=KA.location; y=KA.rotation_euler.z if yb is None else yb; b=V((-sin(y),cos(y),0)); s=V((cos(y),sin(y),0)); lit((1,.86,.50),9); h=V((p.x,p.y,p.z+4.7)); halo and CR_.set(t,h+b*1.5,2.9*k,t*.35,1.2,face=y,al=.95)
    if silk:
        w=np.linspace(0,1,34); RG.set([[tuple(V((p.x,p.y,p.z+3.6-.35*(i%3)))+s*((1 if i%2 else -1)*(.55+v*(2.2+.6*(i//2)))+.35*sin(v*7+t*2.6+i)*v)+b*(.6+v*(4.2+.5*i))+V((0,0,(1.7-.55*i)*v+.55*sin(v*6-t*3.1+i*1.3)*v))) for v in w] for i in range(6)],.30*np.sin(np.pi*np.clip(w*.92+.06,0,1))*k,t=t)
    AG.set(t,(p.x,p.y,p.z),1.15,.55*k,.45); MG.rise(t,(p.x,p.y,p.z-.5),5,11,.065,.16,k); d2('glow',(p.x,p.y,p.z+3.2),r=7,k=.36*k,col=G_)
def ruinsky(t,m='true',m2=None,k=0,up=(0,1,4),crowd=0): ar(t,m,m2,k,ruin=1,up=up,crowd=crowd)
@sh(tb)
def tr1(t,u):   # pebbles, first
    q=t-tb; ruinsky(t,'ruin'); rimgods(t); P(WA,'head',.5*ss(q,.4,.7),0,0); WA.rotation_euler.z=yw(RIM_['w'],(0,0))+.7*(1-ss(q,.35,.8)); wfire(t,.5,20); k=ss(q,.1,.9); roots(t,.10+.13*k,.6); S1.hang(t+.02*sin(t*60),(2,1,-.2),9,3.4,.20,k,80,2); S2.hang(t,(2,1,-.2),9,2.6,.12,k,60,2); d2('glow',(0,0,-1),r=8,k=1.1*k,col=G_); MG.rise(t,(0,0,-2),7,6,.05,.5,k); alight(0,(0,0,0),2600*k,G_); shoot((-4.0,-9.4+.6*u,3.6),(3.0,6,3.3),25,hand=1+3*k); lights((6,8,7),1.0,1,(1,.75,.55),(1,.6,.25),1.2)
HT['g0']=(tb+1.0,'gold')
@sh(tb+.96)
def tr2(t,u):   # BOOM
    q=t-tb-1.0; k=ez(0,.14,q); ruinsky(t,'ruin','true',ss(q,0,.9)); rimgods(t); [setattr(r,'location',V(r.location)+V((r.location.x,r.location.y,0)).normalized()*4.5*ez(.05,.8,q)) for r in(WA,DE,TM,JU)]; [pose(r,'block') for r in(WA,TM,JU)]; pose(DE,'hurt'); k>0 and pillar_(t,k,6.5*(1+.10*sin(t*37)),240); [shock(R_,t,tb+1.0+d,(0,0,.6),r_,1.3) for R_,d,r_ in((R2,0,60),(R1,.12,48))]; PU.blast(t,tb+1.0,(0,0,0),38,1.9,.4,cols=((.55,.34,.12),(.95,.74,.40),(1,.95,.80))); S1.burst(t,tb+1.0,(0,0,0),26,17,.75,80); S2.burst(t,tb+1.02,(0,0,0),34,15,.9,70); roots(t,.25+.8*ss(q,.3,1.4)); hit(t,tb+1.0,(0,0,3),G_,12,1.4); d2('warp',(0,0,6),kind='ring',r=70*ez(0,1,q),k=1.2*(1-ez(0,1,q))); d2('rays',(0,0,20),k=.9*k,col=(1,.86,.55)); shoot((-22,-68,30),(0,4,17),23,hand=1.8); lights((0,10,8),1.3,1,(1,.85,.55),(1,.7,.3),1)
@sh(tb+2.35)
def tr3(t,u):   # the clouds let go of the sky
    q=t-tb-2.35; ruinsky(t,'true'); pillar_(t,1,6.5,400); e=ez(0,1.0,q,2); [s.set(t,(0,30+20*i,150+30*i),(26+30*i)*e+.1,t*(.35 if i%2 else -.25)+i,1.2,flat=True,al=.95) for i,s in enumerate((CR_,JS[1],JS[2]))]; a=np.arange(26)*.2417; PC.set(np.stack([np.cos(a*6.28)*(22+70*e+12*np.sin(a*9)),40+np.sin(a*6.28)*(22+70*e),160+8*np.sin(a*17)],1),16+7*np.sin(a*13),[.15+.35*e]*26,((.72,.42,.20),(1,.80,.50),(1,.96,.84))); d2('rays',(0,60,170),k=1.0,col=(1,.88,.58)); d2('glow',(0,50,170),r=60,k=.8,col=(1,.78,.4)); shoot((-9,-34,1.5),(0,14,52),20,hand=1.2,roll=.05*sin(q)); S1.hang(t,(0,-6,0),18,40,.6,1,80,5)
@sh(tb+3.30)
def tr4(t,u):   # roots of light
    q=t-tb-3.30; ruinsky(t,'true'); roots(t,.18+.95*u,1.2); pillar_(t,1,6,240); MG.rise(t,(6,-18,0),16,4,.05,.5); rimgods(t); S1.hang(t,(5,-20,-.2),13,4.5,.24,ss(u,.1,.9),70,1.5); e=u; shoot((9.5+4*e,-22-12*e,1.5+1.6*e),(2,-6,1.6+1.5*e),24,hand=1.5); d2('lines',(0,0,3),k=.35,col=(1,.9,.6)); lights((4,-14,3),.6,1,(1,.85,.55),(1,.7,.3),1)
@sh(tb+4.35)
def tr5(t,u):   # he is not climbing. the ground is being left behind
    q=t-tb-4.35; ruinsky(t,'true'); z=lerp(-2.4,3.0,u*u*(3-2*u)); pose(KA,alive(track(q,[(0,'hang'),(.5,'hang'),(1.3,B(t=(-.10,0,0),h=(.10,0,0),l=(.25,.60,0),r=(.25,.60,0),el=.35,er=.35,a=(.10,.05),b=(-.12,.05),ka=.25,kb=.45))]),t,KA,1.5)); body(KA,0,0,z,yaw=.25*(1-u),pitch=-.05); face(KA,t,blink=1); FG.set(t,np.stack([np.cos(FG.r[:26,0]*3.14)*6.5,1+np.sin(FG.r[:26,0]*3.14)*6.0,0*FG.r[:26,1]-.3],1),4+5*FG.r[:26,1],.9); BG.set(t,(0,11,-2.6),(7.5,7.5,240),.9); godk(t,1,0,1); roots(t,1,1); S1.hang(t,(0,0,-1),10,16,.42,1,80,3.4); S2.hang(t,(0,0,-1),12,18,.34,1,70,4); d2('glow',(0,0,z+3),r=13,k=.8,col=G_); d2('rays',(0,1,z+7),k=.8,col=(1,.86,.55)); shoot((1.6,-16.0,1.0),(0,0,z*.75+3.4),30,hand=1.4); lights((0,0,z+4.6),.9,1,(1,.86,.6),(1,.75,.4),2.6)
@sh(tb+5.72)
def tr6(t,u):   # eyes like a morning
    q=t-tb-5.72; ruinsky(t,'true'); k=ss(q,.22,.36); pose(KA,alive(B(t=(-.06,0,0),h=(.10-.14*k,0,0),l=(.25,.5,0),r=(.25,.5,0),el=.35,er=.35),t,KA)); body(KA,0,0,3.0,yaw=.1); godk(t,1,1,1); face(KA,t,blink=1-k,lit=k,angry=.55); k>.1 and eyes(KA,(1,.86,.5),1.2*k+1.2*bump(q,.25,.36,.42,.7)); d2('warp',head(KA),kind='ring',r=7*ez(.28,.8,q),k=1-ez(.28,.8,q)); cu(KA,u,.16,.06,3.9,47,-.02,4.45,hand=1.3); lights(head(KA),.7,1,(1,.88,.62),(1,.78,.42),2.4)
def titanl(t,k,p=(0,62,-20),s=6.0,e=3.0): TG.hide_render=k<.02; TG.location=p; TG.scale=(s,)*3; TG.rotation_euler=(.02*sin(t*.6),0,0); setm(TG.material_slots[0].material,al=k,e=e)
@sh(tb+6.45)
def tr7(t,u):   # what stands behind him
    q=t-tb-6.45; ruinsky(t,'true',crowd=0); k=ss(q,.0,.85); titanl(t,k*.95); pose(KA,alive('open',t,KA)); body(KA,0,0,3.0,yaw=0); godk(t,1,1,1); face(KA,t,lit=1,angry=.6); roots(t,1); s=2.2*ss(q,.5,1.1)
    for c,r in zip('wdtj',(WA,DE,TM,JU)): p=dict(w=(12.5,-7.5,0),d=(-8,-10.5,2.4),t=(-14,-1,0),j=(6.6,-15.5,0))[c]; d=V((p[0],p[1],0)).normalized(); pose(r,alive('back' if c!='d' else 'hurt',t,r)); put(r,p[0]+d.x*s,p[1]+d.y*s,p[2],yaw=yw(p,(0,0)),sc=r['sc']); face(r,t,wide=1,open=.5,sad=.6)
    wfire(t,.35,16); CR_.set(t,(0,70,84),50*k+.1,t*.12,1.2,al=.85*k); d2('rays',(0,62,84),k=.9*k,col=(1,.86,.55)); shoot((-5.5+1.5*u,-39.5,3.0),(0,0,20.5),21,hand=1.2); lights((0,0,8),1.2,1,(1,.86,.6),(1,.75,.4),1.6)
BKP=dict(w=(9,11,0),d=(-10,11,2.4),t=(-16,-4,0),j=(1,17,0))
def scared(t,c,*lines,**k):
    r=dict(w=WA,d=DE,t=TM,j=JU)[c]; p=BKP[c]; n=V((p[0],p[1],0)).normalized(); t0=S_(lines[0])-.15; s=1.4*ss(t,t0+.2,t0+.75); pose(r,alive(k.pop('v','back'),t,r,1.6)); put(r,p[0]+n.x*s,p[1]+n.y*s,p[2],yaw=yw(p,(0,0)),sc=r['sc']); say(r,t,*lines,wide=1,sad=.6,**k); return r
@sh(S_('t4')-.15)
def t4(t,u): ruinsky(t); roots(t,1); r=scared(t,'t','t4',v=B(t=(-.08,0,.1),h=(-.06,.05*sin(t*9),0),l=(1.35,.1,0),r=(.4,.1,0),el=1.2,er=.8,a=(.3,.08),b=(-.35,.1),ka=.1,kb=.5,z=-.1)); tclock(t,.8,4.6); d2('crackring',CL[0].o.location,r=4.4,k=.8,col=(.7,.9,1)); cu(r,u,.26,.12,4.8,42,-.4,4.4); lights(head(r),1.3,1,(1,.86,.6),(.3,.55,1),1.3)
@sh(S_('d3')-.12)
def d3(t,u): ruinsky(t); roots(t,1); r=scared(t,'d','d3',v=B(t=(-.18,0,.1),h=(-.10,0,.1),l=(1.5,.3,0),r=(1.2,.5,0),el=1.0,er=.8,a=(.2,.05),b=(-.3,.1),ka=.4,kb=.7),amp=1.1); dvoid(t,.5); cu(r,u,-.30,-.16,4.6,43,-.4,4.4); lights(head(r),1.2,-1,(1,.86,.6),(.6,.2,1),1.4)
@sh(S_('j7')-.12)
def j7(t,u): ruinsky(t); roots(t,1); r=scared(t,'j','j7','j7b',v=B(t=(-.06,0,.1),h=(-.04,0,0),l=(1.15,.35,0),r=(.4,.4,0),el=1.1,er=.8,a=(.3,.08),b=(-.35,.1),ka=.1,kb=.5,z=-.1)); jseal(t,.8,6.5); cu(r,u,.18,-.05,4.6,43,-.45,4.45); lights(head(r),1.3,1,(1,.88,.62),(1,.7,.3),1.4)
op=S_('@open')
def kgod(t,v='open',p=(0,0,3.0),yaw=pi,halo=1,silk=1,**f): pose(KA,alive(v,t,KA)); body(KA,*p,yaw=yaw); godk(t,1,halo,silk); face(KA,t,**{**dict(lit=1,angry=.55),**f})
@sh(op)
def open_(t,u):   # he does not break them. he forgives them for existing
    q=t-op; ruinsky(t); k=ss(q,.35,1.5); kgod(t,track(q,[(0,'bound'),(.3,'bound'),(1.0,B(t=(-.08,0,.1),h=(.05,0,0),l=(.25,.55,0),r=(1.35,.35,0),el=.35,er=.25,a=(.05,.05),b=(-.1,.05),ka=.1,kb=.2))]),silk=0); w=np.linspace(0,1,44); N_=14; cv=[]; hd=[]
    for i in range(N_): a=i*2*pi/N_; cv.append([(cos(a+s*(1.5+.3*(i%3)))*(8.5*(1-s)+1.5),sin(a+s*(1.5+.3*(i%3)))*(8.5*(1-s)+1.35),-1.0*(1-s)+(3.4+1.0*(i%4))*s**.7+2.0) for s in w]); hd.append(np.clip((k*1.25-(1-w)*1.0+.05*np.sin(w*40+i))*-7+1,0,1))
    CN.set(cv,.40,hide=hd); m=MG.u; j=(m[:,0]*N_).astype(int)%N_; s=(m[:,1]*43).astype(int); base=np.array(cv)[j,s]; go_=np.clip((k*1.25-(1-w[s]))*3,0,1); MG.set(base+np.stack([np.sin(m[:,2]*20+t*2)*1.4,np.cos(m[:,3]*20+t*2)*1.4,3.2*m[:,4]],1)*go_[:,None],.13*np.sin(np.pi*np.clip(go_*.96+.02,0,1))); f=fist(KA); d2('flare',f+V((0,.4,.0)),r=2.4*ss(q,.3,.8),col=GD,k=.9); shoot((4.8-.8*u,9.0,5.6),(-.2,0,6.0),33); lights(head(KA),.8,1,(1,.88,.62),(1,.78,.42),2.0)
@sh(S_('k15')-.25)
def k15(t,u): ruinsky(t); kgod(t,B(t=(-.05,0,0),h=(.10,0,0),l=(.2,.35,0),r=(.2,.35,0),el=.3,er=.3),open=.7*talk(t,'k15'),sad=.2); eyes(KA,(1,.86,.5),.6); cu(KA,u,-.30,-.12,4.4,45,-.10,4.4); lights(head(KA),.65,-1,(1,.88,.62),(1,.78,.42),2.2)
@sh(S_('k16')-.3)
def k16(t,u): ruinsky(t); kgod(t,B(t=(-.03,0,0),h=(.16,0,0),l=(.2,.38,0),r=(.2,.38,0),el=.5,er=.5),open=.75*talk(t,'k16'),angry=.9); four(t,look=(0,0)); shoot((-2.9+1.4*u,6.8,3.3),(0,0,7.0),33); titanl(t,.75,(0,-34,-8),2.7,2.0); lights(head(KA),.8,1,(1,.88,.62),(1,.78,.42),2.2); eyes(KA,(1,.86,.5),.7)
au=S_('@aura')
@sh(au)
def aura2(t,u): q=t-au; ruinsky(t); kgod(t,track(q,[(0,'open'),(.25,'castup','o'),(.6,'open')]),open=.5*bump(q,.1,.3,.7,1.0)); r=46*ez(.18,1.1,q,2.2); DG.set(t,(0,0,0),r+.1,.9*(1-ss(q,.7,1.25))); shock(R2,t,au+.2,(0,0,.6),70,1.1); shock(R1,t,au+.3,(0,0,.6),52,1.1); roots(t,1,1.3); PU.blast(t,au+.2,(0,0,0),42,1.6,.25,cols=((.55,.34,.12),(.95,.74,.40),(1,.95,.80))); S1.burst(t,au+.2,(0,0,2),30,14,.6,80); four(t,'wdtj',look=(0,0),w='block',d='hurt',t='block',j='block'); d2('warp',(0,0,5),kind='ring',r=60*ez(.18,1,q),k=1.1*(1-ez(.18,1,q))); shoot((-19,-50,22),(0,2,9),24,hand=1.6); titanl(t,.5); lights((0,0,8),1.0,1,(1,.88,.62),(1,.78,.42),1.5)
@sh(S_('k17')-.3)
def k17(t,u): ruinsky(t); kgod(t,B(t=(-.02,0,0),h=(.08,0,0),l=(.2,.35,0),r=(.2,.35,0),el=.3,er=.3),halo=1,open=.75*talk(t,'k17'),smile=.25*ss(u,.5,.9),angry=.7); eyes(KA,(1,.86,.5),.7+.5*ss(u,.6,1)); cu(KA,u,.10,.0,3.7,47,-.05,4.45); lights(head(KA),.7,1,(1,.88,.62),(1,.78,.42),2.4)
# ================================================================ 8. the fall of the gods
KW=(0,-13.5,0)
@sh(S_('wr')-.1)
def wr(t,u): ruinsky(t,'true','god',.8); pose(WA,alive('roar',t,WA)); P(WA,'head',-.12+.05*sin(t*40)); put(WA,3,19,yaw=0,sc=WA['sc']); say(WA,t,'wr',angry=1,amp=1.5); face(WA,angry=1,open=max(.6,talk(t,'wr'))); wfire(t,.75); WS.set(t,(3,23,9),9,t*.5); PB.blast(t,S_('wr'),(3,19,0),10,.9,.6); d2('warp',head(WA),kind='heat',r=9,k=1.); S1.hang(t,(3,18,0),8,9,.3,ss(u,0,.6),50,3); shoot((-.6+.5*u,5.6,3.4),(3,19,7.6),30,hand=2.2); lights(head(WA),1.5,1,(1,.7,.45),(1,.3,.08),2)
@sh(S_('w6')-.15)
def w6(t,u):   # out of the flame, a blade as long as a house
    q=t-S_('w6')+.15; ruinsky(t,'true','god',.8); pose(WA,alive(track(q,[(0,B(t=(-.05,0,.3),h=(0,0,-.2),l=(.5,.5,0),r=(1.3,.25,0),el=1.1,er=.3,a=(.3,.15),b=(-.3,.15),ka=.3,kb=.3,z=-.1)),(.8,B(t=(-.10,0,.3),h=(0,0,-.2),l=(.5,.6,0),r=(2.0,.35,0),el=1.2,er=.15,a=(.3,.15),b=(-.3,.15),ka=.3,kb=.3,z=-.1))]),t,WA)); put(WA,3,19,yaw=0,sc=WA['sc']); say(WA,t,'w6',angry=1,amp=1.3); bk_=ss(q,.1,.75); sword(t,.02+1.40*bk_); arcs(t,fist(WA),2.2,9*bk_,(1,.8,.35),4,.09); d2('flare',fist(WA),r=6*bump(q,.0,.2,.5,1.0),col=Re,k=1); ME.rise(t,WA.location,6,16,.12,.6); shoot((10.6-.8*u,4.6,1.9),(3.0,19,9.0),27); lights(head(WA),1.5,1,(1,.72,.45),(1,.3,.08),2); d2('glow',(3,19,9),r=14,k=.5*bk_,col=(1,.3,.08))
wf=S_('@warfall')
@sh(wf)
def wf1(t,u):   # over the crater in one leap
    q=t-wf; ruinsky(t,'true','god',.7); y=lerp(19,9,min(1,q/.62)) if q<.62 else lerp(9,-7.4,min(1,(q-.62)/1.3)); z=0 if q<.62 else 11.5*sin(pi*min(1,(q-.62)/1.3)); q<.62 and run(WA,q*15); put(WA,lerp(3,.6,min(1,q/1.9)),y,z,yaw=0,sc=WA['sc']); (P(WA,'armU.R',2.5,.3),P(WA,'armL.R',.2)) if q<.62 else pose(WA,track(q,[(.62,'up'),(1.5,'up'),(1.95,'smash','i')])); face(WA,t,angry=1,open=1); sword(t,1.42); roots(t,1); kgod(t,B(t=(-.02,0,0),h=(-.08,0,0),l=(.1,.12,0),r=(.1,.12,0),el=.15,er=.15),KW); q>.6 and PU.blast(t,wf+.62,(1.8,9,0),8,.9); shoot((KW[0]-5.2+.8*u,KW[1]-10.5,2.4),(lerp(1.8,.6,u),lerp(8,-4,u),lerp(6.0,7.6,sin(pi*u))),23,hand=1.5); lights((0,-8,7),1.2,-1,(1,.82,.55),(1,.35,.1),1.4)
HT['wf1']=(wf+2.0,'black')
@sh(wf+1.42)
def wf2(t,u):   # one hand
    q=t-wf; ruinsky(t,'true','god',.7*(1-ss(q,2.0,2.3)),up=(0,1,4)); y=lerp(-3.2,-8.3,min(1,(q-1.42)/.58)); z=lerp(7.5,0,min(1,(q-1.42)/.58)**1.3); W_=B(t=(.50,0,0),h=(-.25,0,0),l=(1.55,-.12,.0),r=(1.62,-.12,0),el=.05,er=.05,a=(.85,.12),b=(-.45,.12),ka=1.0,kb=.7,z=-.45); pose(WA,track(q,[(1.42,'up'),(1.72,'up'),(2.0,W_,'i')])); put(WA,.6,y+1.2,z,yaw=0,sc=WA['sc']); face(WA,t,angry=1 if q<2.05 else .2,wide=ss(q,2.05,2.2),open=.9 if q<2.05 else .4)
    kgod(t,track(q,[(1.42,B(t=(-.02,0,0),h=(-.12,0,0),l=(.1,.12,0),r=(.1,.12,0),el=.15,er=.15)),(1.86,B(t=(-.02,0,0),h=(-.18,0,0),l=(.1,.12,0),r=(.1,.12,0),el=.15,er=.15)),(1.99,B(t=(-.05,0,.15),h=(-.16,0,-.1),l=(.1,.15,0),r=(2.05,.02,0),el=.2,er=.12,a=(.1,.06),b=(-.12,.06),ka=.05,kb=.1),'x')]),KW,silk=1)
    k=1-ss(q,2.02,2.30); sword(t,1.0,1); setm_sword(.25+2.35*k); q>2.0 and setattr(FR.o,'hide_render',k<.05); setm(FR.m,al=.9*k); p=fist(KA)+V((0,.3,.35)); hit(t,wf+2.0,p,(1,.80,.40),6,1.4); shock(R2,t,wf+2.0,(0,-13.5,.3),24,.8); PU.blast(t,wf+2.0,(0,-13.5,0),13,1.4); S1.burst(t,wf+2.0,(0,-13.5,0),10,18,.35,60); q>2 and cracked(0,-13.5,9); shoot((-11.8,-15.2,2.0),(0,-11.6,5.2),29,hand=.8); lights((0,-11,6),1.1,-1,(1,.85,.6),(1,.4,.15),1.6)
def setm_sword(e): bpy.data.materials['w_blade'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=e
def held(t): pose(WA,B(t=(.50,0,0),h=(-.25,.04*sin(t*30),0),l=(1.55,-.12,.0),r=(1.62,-.12,0),el=.05,er=.05,a=(.85,.12),b=(-.45,.12),ka=1.0,kb=.7,z=-.45)); put(WA,.6,-7.1,yaw=0,sc=WA['sc']); sword(t,1.0); FR.o.hide_render=True; setm_sword(.25)
KH=B(t=(-.05,0,.15),h=(-.16,0,-.1),l=(.1,.15,0),r=(2.05,.02,0),el=.2,er=.12,a=(.1,.06),b=(-.12,.06),ka=.05,kb=.1)
@sh(wf+2.72)
def wf3(t,u): ruinsky(t); kgod(t,KH,KW); held(t); face(WA,t,wide=1,sad=.8,open=.5); cu(WA,u,.35,.45,4.4,42,-.9,4.0); lights(head(WA),1.3,1,(1,.88,.62),(1,.7,.35),1.8)
HT['wf2']=(wf+3.58,'gold')
@sh(wf+3.30)
def wf4(t,u):   # and then he lets him know
    q=t-wf; ruinsky(t); s=ei(3.60,4.20,q,1.2); pose(KA,track(q,[(3.30,KH),(3.48,B(t=(-.05,0,.1),h=(-.1,0,-.1),l=(.1,.15,0),r=(1.95,.02,0),el=.2,er=.7,a=(.1,.06),b=(-.12,.06),ka=.05,kb=.1)),(3.58,B(t=(.08,0,.3),h=(-.06,0,-.2),l=(-.1,.25,0),r=(1.60,.0,0),el=.3,er=.0,a=(.35,.06),b=(-.32,.06),ka=.3,kb=.15,z=-.08),'i')])); body(KA,*KW,yaw=pi); godk(t); face(KA,t,lit=1,angry=.9); q<3.59 and (held(t),face(WA,t,wide=1,sad=.8,open=.7)); 
    if q>=3.59: pose(WA,'fly'); body(WA,.6+9*s,-7.1+24*s,2+8*s,yaw=0,pitch=-.4-2.5*s); face(WA,t,wide=1,open=1,sad=1); SWD.matrix_world=Matrix.Translation((3-6*s,-6+12*s,6+14*s))@RX(8*s)@RY(3*s)@Matrix.Scale(1.0,4); SWD.hide_render=False
    p=V((0,-10.6,5.0)); hit(t,wf+3.58,p,G_,7,1.5); shock(R2,t,wf+3.58,p,26,.7,(pi/2,0,0)); shock(R1,t,wf+3.58,p,18,.6,(pi/2,0,0)); q>3.58 and beamto(BG,t,p,p+V((9,26,6))*min(1,(q-3.58)*6),2.2*(1-ss(q,3.75,4.15)),.9*(1-ss(q,3.75,4.15))); PU.blast(t,wf+3.58,(0,-11,0),16,1.2,cols=((.55,.34,.12),(.95,.74,.40),(1,.95,.80))); shoot((-13,-20.5,2.6),(1.5,-8+5*s,5.6),25,hand=1.3); lights((0,-12,6),1.0,-1,(1,.88,.62),(1,.78,.42),2)
PIL=(MV['pil'][1][0],MV['pil'][1][1])
@sh(wf+4.18)
def wf5(t,u):   # a pillar that had stood since the beginning
    q=t-wf; h=wf+4.42; ruinsky(t,up=(0,1,4) if t<h else (0,4)); d=V((PIL[0],PIL[1],0)).normalized(); a=V((9.6,17,10)); b=V((PIL[0],PIL[1],0))-d*2.6+V((0,0,6)); s=min(1,max(0,(q-4.18)/.24)); p=a.lerp(b,s); z=p.z if t<h else max(-.2,6-9*(t-h)**2*2.4); pose(WA,'fly' if t<h else track(t,[(h,'hurt'),(h+.6,'limp')])); body(WA,p.x,p.y,z,yaw=yw(PIL,(0,0)),pitch=-.9 if t<h else -.25); face(WA,t,wide=float(t<h+.2),blink=float(t>=h+.2),open=.8,sad=1); hit(t,h,(b.x,b.y,8),(1,.80,.5),7,1.2); S2.burst(t,h,(PIL[0],PIL[1],9),13,14,.85,70); S1.burst(t,h,(PIL[0],PIL[1],14),11,14,.6,80); PU.blast(t,h+.05,(PIL[0]-3,PIL[1]-6,0),17,1.8,.9); P2.blast(t,h,(PIL[0],PIL[1],8),9,1.6,1.2); shoot((-1.5,1.5,3.0),(PIL[0]-1,PIL[1],9.0),25,hand=1.2); lights((b.x,b.y,8),1.6,1,(1,.85,.6),(1,.6,.3),1.4)
DP=V((-5,24,17))
def dsky(t,v='castup',**f): pose(DE,alive(v,t,DE)); put(DE,DP.x,DP.y,DP.z+.5*sin(t*1.3),yaw=yw((DP.x,DP.y),(0,-13)),sc=DE['sc']*1.25); face(DE,t,**{**dict(angry=1,open=.6),**f}); dvoid(t,1); VS[0].set(t,DP+V((-1,4,6)),13,t*.7,face=.1); VS[1].set(t,DP+V((-1,6,6)),20,-t*.4,face=.1,al=.7)
def bend(t,k=1): d2('warp',(0,6,8),kind='swirl',r=30,k=.55*k*(1+.25*sin(t*2))); d2('grade',mode='violet',k=.5*k)
@sh(S_('d4')-.35)
def d4(t,u): ruinsky(t,'violet'); k=ss(t,S_('d4')-.3,S_('d4')+.6); dsky(t,open=.95*talk(t,'d4')+.1); bend(t,k); OV.set(t*2,DP+V((.6,-3,14.6)),3.4*k+.05); S1.hang(t,(-4,16,2),16,22,.8,1,80,4); [bolts(t,DP+V((.6,-3,14.6)),DP+V((14*cos(i*2.1+int(t*9)),-2,8+10*sin(i*2.1+int(t*9)))),Vi,1,.25) for i in range(4)]; shoot((-1.6,2.4,20.5),DP+V((0,0,8.0)),24,hand=1.6,roll=.10*sin(t*1.2)); lights(DP+V((0,0,8)),2.2,1,(.95,.8,1),(.5,.12,1),2)
df=S_('@destfall'); 
def kwalk(t): return -15.0+1.55*max(0,min(3.0,t-df-.55))
def vbeam(t,k,tip): s=DP+V((.5,-3,6)); beamto(BV,t*1.4,s,s.lerp(V(tip),max(.02,k)),2.7*(1+.08*sin(t*43)),1); d2('glow',s,r=9,k=.8,col=Vi)
@sh(df)
def df1(t,u):   # everything she has
    q=t-df; ruinsky(t,'violet'); k=ei(.12,.42,q,1.5); y=kwalk(t); dsky(t,'cast',open=1); bend(t); q>.1 and vbeam(t,k,(0,y+2.4,3.6)); go(KA,t,df+.55,df+3.55,(0,-15),(0,-10.35)); godk(t,1,1,0); face(KA,t,lit=1,angry=.5); hit(t,df+.42,(0,y+2.6,3.6),Vi,7,1.1,(1,.9,1)); q>.4 and splitbeam(t,y); shoot((-8.5,y-10.5,3.2),(1.0,y+7,6.0),23,hand=1.6); lights((0,y,5),1,1,(.95,.85,1),(1,.7,.35),2)
def splitbeam(t,y):   # it comes to him and goes round
    w=np.linspace(0,1,26); a0=np.arange(12)*.5236+.26; o=[]
    for i,a in enumerate(a0): rr_=.9+3.3*np.sin(np.pi*np.clip(w*1.3,0,1)*.5)**.8+.25*np.sin(w*14-t*16+i); o.append(np.stack([np.cos(a)*rr_,y+3.0-w*15,np.maximum(.25,3.4+np.sin(a)*rr_*1.05+w*.6)],1))
    RV.set(o,.95*(1-w*.55)[None]*np.where(np.cos(a0)*np.sign(cam.location.x)>.2,.12,1)[:,None],t=t*3); DG.set(t*2,(0,y,3.0),(2.5,2.5,2.9),.55,(-pi/2-.35,0,0)); d2('warp',(0,y+1.6,3.6),kind='ring',r=5+.6*sin(t*33),k=.35); [d2('sparks',(0,y+2.3,3.6),q=(t*2.6+j*.33)%1,r=7,col=(1,.8,.6),n=12,seed=int(t*2.6+j*.33)*3+j) for j in range(3)]
@sh(df+1.05)
def df2(t,u):   # he walks through it as if it were weather
    q=t-df; ruinsky(t,'violet'); y=kwalk(t); dsky(t,'cast',open=1); go(KA,t,df+.55,df+3.55,(0,-15),(0,-10.35)); P(KA,'head',.02,0,0); godk(t,1,1,0); face(KA,t,lit=1,angry=.55); eyes(KA,(1,.86,.5),.6); splitbeam(t,y); beamto(BV,t*1.4,DP+V((.5,-3,6)),(0,y+3.0,3.8),2.1,1); BV.o.hide_render=False; PU.set([(sin(i*2.4)*3.2,y-1-i*.6,.3+.08*i) for i in range(18)],[.5+.06*i for i in range(18)],[.3+.03*i for i in range(18)],((.22,.08,.36),(.55,.36,.78),(.9,.8,1))); shoot((-10.6+1.4*u,y+2.6,3.2),(.1,y+.5,3.9),30,hand=1.0); lights(head(KA),.9,1,(1,.90,.72),(.6,.2,1),2.4); d2('lines',(0,y,3.8),k=.35,col=(.85,.65,1))
@sh(df+2.95)
def df3(t,u):   # a small sun
    q=t-df; ruinsky(t,'violet'); y=-10.9; k=ss(q,3.05,3.8); kgod(t,track(q,[(2.95,'stand'),(3.35,B(t=(-.02,0,.25),h=(-.12,0,-.2),l=(.1,.2,0),r=(1.95,.06,0),el=.3,er=.12,a=(.2,.06),b=(-.2,.06),ka=.15,kb=.1),'o')]),(0,y,0),silk=0); p=fist(KA)+V((0,.6,1.0)); OG.set(t*2,p,.15+1.15*k); splitbeam(t,y) if q<3.5 else None; d2('flare',p,r=4.2*k,col=GD,k=1); d2('warp',p,kind='pinch',r=5,k=.7*k*(1-ss(q,3.85,4))); w=np.linspace(0,1,34); RG.set([[tuple(p+V((cos(i*.785+t*5-s*3)*(1.2+3.2*s),1.2*sin(i*2+s*3),sin(i*.785+t*5-s*3)*(1.2+3.2*s)))) for s in w] for i in range(8)],.10*k,t=t); shoot((-3.4+.5*u,y+5.9,2.7),(-.35,y,5.0),34); lights(head(KA),.8,1,(1,.88,.62),(.6,.2,1),1.8); alight(0,p+V((0,1,0)),700*k,GD)
HT['df1']=(df+4.62,'purple')
@sh(df+3.98)
def df4(t,u):   # it does not fight the beam. it eats it
    q=t-df; ruinsky(t,'violet'); y=-10.9; s_=ei(4.0,4.62,q,1.8); a=V((0,y+1.2,6.6)); b=DP+V((.6,-2.4,6.0)); p=a.lerp(b,s_); dsky(t,'cast' if q<4.45 else 'hurt',wide=ss(q,4.2,4.5),angry=1-ss(q,4.2,4.5),open=1); bend(t,1-ss(q,4.62,4.8)); q<4.6 and beamto(BV,t*1.4,b,p,2.2,1); q<4.64 and OG.set(t*3,p,1.4+3.0*s_); d2('trail',p,a,w=1.2,col=GD); d2('flare',p,r=7,col=GD,k=1); kgod(t,'cast',(0,y,0),silk=1); hit(t,df+4.62,b,G_,9,1.5); shock(R2,t,df+4.62,b,30,.8,(pi/2,0,0)); q>4.62 and SV.burst(t,df+4.62,b,26,10,1.0,50); shoot((4.6,-22,2.2),(-2.0,8,lerp(9.5,14.5,ss(q,4.0,4.5))),24,hand=1.3); lights((0,y,5),.9,1,(1,.88,.62),(.6,.2,1),1.8)
@sh(df+4.86)
def df5(t,u):   # up through the clouds she used to walk on
    q=t-df-4.86; ruinsky(t,'violet','true',ss(q,0,.6)); s=ez(0,1.35,q,1.7); p=DP+V((-10*s,60*s,86*s+6)); pose(DE,'limp'); body(DE,p.x,p.y,p.z,yaw=t*3,pitch=-1.2+q*2.2,sc=DE['sc']*1.25*(1-.2*s)); face(DE,t,wide=1,open=1,sad=1); d2('warp',(-6,30,28),kind='ring',r=60*ez(0,.8,q),k=1.2*(1-ez(0,.8,q))); SV.burst(t,df+4.62,DP+V((0,0,6)),30,7,1.3,50); w=np.linspace(0,1,26); a=DP+V((.6,-2,6)); RV.set([[tuple(a.lerp(p,v)+V((1.4*sin(i*2.1+v*9)*(1-v),0,1.4*cos(i*2.1+v*9)*(1-v)))) for v in w] for i in range(5)],.7*(1-ss(q,.7,1.3)),t=t); r=np.arange(24)*.2618; e=ez(.25,1.1,q); PC.set(np.stack([-15+np.cos(r)*(4+24*e),84+0*r,103+np.sin(r)*(4+17*e)],1),(6+3*np.sin(r*5))*ss(q,.2,.4),[.15+.5*e]*24,((.40,.20,.62),(.80,.62,.95),(1,.92,1))); q>.85 and d2('flare',p+V((0,0,3)),r=16*bump(q,.85,1.0,1.05,1.35),col=(.9,.7,1),k=1); d2('rays',(-15,84,104),k=.8*e,col=(1,.88,.6)); shoot((2,-24,2.0),(-7,40,lerp(30,54,s)),22,hand=1.0)
TP=(-15.5,-13,0); K2=(0,-11.0,0)
def tstop(t): return min(t,S_('t5')+.35)
@sh(S_('t5')-.3)
def t5(t,u):   # hundreds of clocks
    k=ss(t,S_('t5')-.25,S_('t5')+.8); ruinsky(tstop(t),'true','blue',k); pose(TM,alive(B(t=(-.14,0,0),h=(-.16,0,0),l=(1.35,1.25,0),r=(1.25,1.25,0),el=.35,er=.45,a=(.15,.1),b=(-.15,.1),ka=.1,kb=.1),t,TM)); put(TM,*TP,yaw=yw(TP,K2),sc=TM['sc']); say(TM,t,'t5',angry=1,wide=.5,amp=1.2); tclock(t,1,6.5); CF.set(t,(-6,-6,0),7,44,1.5,34,2.1,k,spin=1.6); S1.hang(tstop(t),(-7,-12,1),16,14,.5,1,80,3); S2.hang(tstop(t),(-7,-12,1),18,14,.42,1,70,3); kgod(tstop(t),'stand',K2,yaw=pi,silk=0); d2('grade',mode='time',k=.8*k); d2('warp',(-15,-13,6),kind='ring',r=60*ez(S_('t5')-.1,S_('t5')+.9,t),k=1-ez(S_('t5')-.1,S_('t5')+.9,t)); dt=(V((K2[0]-TP[0],K2[1]-TP[1],0))).normalized(); st=V((-dt.y,dt.x,0)); shoot(V((TP[0],TP[1],0))+dt*12+st*(3.2-1.0*u)+V((0,0,5.6)),V((TP[0],TP[1],0))+V((0,0,7.2)),26); lights(head(TM),1.5,1,(.78,.9,1),(.12,.45,1),1.8)
tu=S_('@turn')
def frozen(t,cl=1): ts=S_('t5')+.35; ruinsky(ts,'blue'); cl and CF.set(ts+.1*(t-ts),(-6,-6,0),7,44,1.5,34,2.1,1,spin=1.6); S1.hang(ts,(0,-11,1),13,12,.40,1,80,2.4); S2.hang(ts,(0,-11,1),15,12,.34,1,70,2.6); d2('grade',mode='time',k=.8)
@sh(tu-.55)
def turn_(t,u):   # everything has stopped. he has not
    q=t-tu; frozen(t); k=ss(q,.05,1.05); pose(KA,B(t=(-.02,0,-.12*k),h=(-.02,0,-1.05*k),l=(.12,.14,0),r=(.12,.14,0),el=.2,er=.2)); put(KA,*K2,yaw=pi-.55); lit((1,.86,.50),5+7*k); face(KA,lit=1,angry=.5+.4*k); eyes(KA,(1,.86,.5),.45+1.0*k); CR_.set(t,V((K2[0]+1.0,K2[1]-1.5,4.7)),2.9,0,1.2,face=pi-.55); y=pi-.55-1.05*k; a=pi-1.35; shoot((K2[0]+sin(a)*5.0,K2[1]-cos(a)*5.0,4.5),(K2[0],K2[1],4.4),42,hand=.3); lights(head(KA),.7,1,(.84,.92,1),(1,.78,.42),2.0)
@sh(S_('k18')-.12)
def k18(t,u): frozen(t); lit((1,.86,.50),12); pose(KA,B(t=(-.02,0,-.12),h=(.05,0,-1.05),l=(.12,.14,0),r=(.12,.14,0),el=.2,er=.2)); put(KA,*K2,yaw=pi-.55); face(KA,lit=1,angry=.95,open=.7*talk(t,'k18')); eyes(KA,(1,.86,.5),1.2); a=pi-1.6+.10*u; shoot((K2[0]+sin(a)*3.7,K2[1]-cos(a)*3.7,4.45),(K2[0],K2[1],4.4),46,hand=.4); lights(head(KA),.7,1,(.84,.92,1),(1,.78,.42),2.2)
tf=S_('@timefall')
@sh(tf)
def tf1(t,u):   # clocks are glass, it turns out
    q=t-tf; b=ss(q,.95,1.15); k=ss(q,0,.9); (frozen(t) if q<.98 else (ruinsky(t,'blue','true',ss(q,.98,1.5)),d2('grade',mode='time',k=.8*(1-b)))); pose(TM,alive(B(t=(-.10,0,0),h=(-.12,0,.3*sin(q*6)),l=(1.6,.6,0),r=(1.3,.5,0),el=.6,er=.6,a=(.15,.1),b=(-.25,.1),ka=.1,kb=.3),t,TM,2)); put(TM,*TP,yaw=yw(TP,K2),sc=TM['sc']); face(TM,t,wide=1,sad=.8,open=.7); [d2('crackring',tuple(p),r=float(r),k=k,col=(.85,.95,1),seed=i) for i,(p,r) in enumerate(zip(CF.p[:46],2.1*(.45+1.6*CF.u[:46,4]**2))) if q<.98]; q<.98 and (tclock(S_('t5'),1,6.5),d2('crackring',CL[0].o.location,r=6.3,k=k*1.3,col=(.9,.97,1),seed=99)); f=max(0,q-.98); q>.98 and SB.set(CF.p[:90]+np.array([0,0,-1.])*5.5*f*f+(SB.u[:,:3]-.5)*9*f,.75*(1-ss(f,.3,1.2))*(.5+SB.u[:,3]),(SB.u[:,4:7]-.5)*14*f); hit(t,tf+.98,(-14,-9,7),(.55,.85,1),9,1.0); S1.hang(S_('t5'),(-7,-12,1),16,14,.5,1-f*.9,80,3); shoot((-9.6,-25.5,2.6),(-14.6,-12,6.8),27,hand=.8); lights(head(TM),1.4,1,(.85,.93,1),(.3,.6,1),1.5); d2('screencrack',k=k*(q<.98),col=(.85,.95,1))
HT['tf1']=(tf+2.30,'gold'); TB=(-20.6,-13.4,0)
@sh(tf+1.42)
def tf2(t,u):   # he is already behind him
    q=t-tf; ruinsky(t); s=ei(2.32,2.75,q,1.1); pose(TM,track(q,[(1.42,B(t=(-.02,0,0),h=(0,0,0),l=(.5,.3,0),r=(.5,.3,0),el=.9,er=.9)),(1.85,B(t=(-.02,0,.5),h=(0,0,1.0),l=(.5,.3,0),r=(.5,.3,0),el=.9,er=.9)),(2.29,B(t=(-.05,0,.6),h=(-.05,0,1.1),l=(.8,.5,0),r=(.5,.4,0),el=.9,er=.9)),(2.36,'fly','x')])); body(TM,TP[0]+14*s,TP[1]+0*s,3.2*sin(pi*min(1,s))*.8,yaw=pi/2 if q<2.3 else -pi/2,pitch=0 if q<2.3 else -.35*0+.5*s); face(TM,t,wide=1,open=.6+.4*s,sad=.8); q>1.52 and (pose(KA,track(q,[(1.52,B(t=(0,0,-.3),h=(0,0,.3),l=(.15,.15,0),r=(.1,.2,0),el=.2,er=1.0)),(2.0,B(t=(0,0,-.6),h=(0,0,.6),l=(.4,.15,0),r=(-.4,.2,0),el=.4,er=1.9,a=(.3,.05),b=(-.3,.05),ka=.3,kb=.3,z=-.12)),(2.30,B(t=(.12,0,.4),h=(-.1,0,-.35),l=(-.2,.3,0),r=(1.75,.0,0),el=.4,er=.0,a=(.5,.05),b=(-.45,.05),ka=.45,kb=.15,z=-.18),'i')])),put(KA,*TB,yaw=pi/2),godk(t,1,1,1),face(KA,t,lit=1,angry=.9)); blink_(t,tf+1.50,TB,GD); p=V((-17.9,-13.4,5.2)); q>2.0 and q<2.32 and OG.set(t*3,fist(KA)+V((.7,0,0)),.2+1.0*ss(q,2.0,2.28)); hit(t,tf+2.30,p,G_,7,1.5); shock(R2,t,tf+2.30,p,22,.7,(0,pi/2,0)); q>2.3 and beamto(BG,t,p,p+V((34*min(1,(q-2.3)*7),0,0)),2.4*(1-ss(q,2.45,2.75)),.95*(1-ss(q,2.45,2.75))); shoot((-15.8+4*s,-27.5,2.7),(-16.4+6*s,-13,5.3),26,hand=1.0); lights((-17,-13,6),1.0,-1,(1,.88,.62),(.4,.65,1),1.8)
@sh(tf+2.78)
def tf3(t,u):   # into the floor he had stopped
    q=t-tf; h=tf+3.02; ruinsky(t); x=lerp(-1.5,6,min(1,max(0,(q-2.78)/.24))); xx=x if t<h else lerp(6,14,ez(h,h+1.0,t,2.2)); pose(TM,'fly' if t<h else track(t,[(h,'hurt'),(h+.7,'limp')])); body(TM,xx,-13,lerp(3.0,-3.4,min(1,max(0,(q-2.78)/.24))) if t<h else -3.4,yaw=-pi/2,pitch=-1.35); face(TM,t,blink=float(t>h+.1),open=.8,sad=1); hit(t,h,(6.5,-13,.8),(1,.86,.55),7,1.2); S1.burst(t,h,(6.5,-13,0),13,17,.5,80,dirn=(.7,0,.1)); SB.burst(t,h,(6.5,-13,1),12,15,.4,90,dirn=(.6,0,.2)); PU.blast(t,h,(8,-13,0),15,1.8); t>h and PD.set([(6+(xx-6)*i/20,-13+sin(i*2.4)*1.4,.5+.1*(i%5)) for i in range(20)],[.8+.05*i for i in range(20)],[.35+.3*ss(t,h,h+1.2)+.01*i for i in range(20)]); t>h and cracked(7,-13,10); shoot((15.0,-27,2.4),(8.5,-12.5,3.2),26,hand=1.4); lights((xx,-13,4),1.2,1,(1,.88,.62),(.4,.65,1),1.4)
# ---- the last one
si=S_('@silence'); JP=(13,-20,0); KJ=(-14,-15,0)
def jlaw(t,k=0): ruinsky(t,'true','law',.55+.45*k,up=(0,4)); d2('embers',n=22,col=(1,.75,.4),k=.7); d2('grade',mode='law',k=.6+.4*k)
def jstand(t,v='stand',p=JP,**f): pose(JU,alive(v,t,JU)); put(JU,*p,yaw=yw(p,KJ),sc=JU['sc']); face(JU,t,**f)
def kpath(t): return min(1,max(0,sum(max(0,min(t,b)-a)*r for a,b,r in((S_('k19')-.2,E_('k19')+.45,.075),(S_('@chains')+.5,S_('j10')-.1,.095),(S_('j10')-.1,E_('j10')+.4,.05)))))
def kcome(t,stop=.84,**f):   # he walks. he does not hurry
    k=min(stop,kpath(t)); a,b=V(KJ),V(JP); p=a.lerp(b,k); d=(b-a).length*k; mv=kpath(t+.03)>kpath(t)+1e-5 and k<stop; ph=pi*d/2.15; walk(KA,ph,.5) if mv else pose(KA,alive('stand',t,KA)); put(KA,p.x,p.y,yaw=yw(KJ,JP)); P(KA,'head',.10,0,0); godk(t,1,1,1); face(KA,t,**{**dict(lit=1,angry=.7),**f}); return p
@sh(si)
def silence(t,u): jlaw(t,.3); jstand(t,B(t=(-.02,0,0),h=(-.05,0,.5*sin(t*1.7)),l=(.3,.3,0),r=(.3,.3,0),el=.7,er=.7),wide=.7,sad=.5); dj=(V(KJ)-V(JP)).normalized(); shoot(V(JP)+dj*15+V((-dj.y,dj.x,0))*(4.0-1.2*u)+V((0,0,3.4)),V(JP)+V((0,0,6.2)),24); lights((13,-20,8),1.4,1,(1,.95,.86),(1,.85,.6),1.2); PD.set([(sin(i*2.4)*20+4,cos(i*1.9)*12-8,1.2+.3*(i%5)) for i in range(24)],[2.2+.1*(i%7) for i in range(24)],[.55+.02*(i%9) for i in range(24)])
@sh(S_('j8')-.3)
def j8(t,u): jlaw(t,.4); k=ss(t,S_('j8')+1.0,S_('j8')+2.2); jstand(t,B(t=(-.03,0,.1),h=(-.03+.02*sin(t*23),0,0),l=(.9,.25,0),r=(.4,.3,0),el=1.3,er=.8,a=(.2,.08),b=(-.3,.1),ka=.1,kb=.4),wide=.9,sad=.7,open=.8*talk(t,'j8')); [s.set(t,(JP[0]+4.5+3*i,JP[1]-1.0,9+3*i),(8+6*i)*k+.05,t*(.2 if i%2 else -.15),1.2,face=yw(JP,KJ),al=.9*k) for i,s in enumerate(JS[:3])]; cu(JU,u,.30,.12,4.6,42,-.40,4.45); lights(head(JU),1.4,1,(1,.95,.85),(1,.75,.4),1.8)
@sh(S_('k19')-.3)
def k19(t,u): jlaw(t,.5); p=kcome(t,open=.75*talk(t,'k19')); d=(V(JP)-V(KJ)).normalized(); s=V((-d.y,d.x,0)); shoot(p+d*8.2+s*(2.2-.8*u)+V((0,0,2.5)),p+V((0,0,3.9)),36,hand=.7); eyes(KA,(1,.86,.5),.6); lights(head(KA),.7,1,(1,.95,.86),(1,.78,.42),2.4)
ch=S_('@chains')
def storm(t,k,p):   # a thousand links, every one of them the law
    a=V(JP)+V((-1,0,6)); w=np.linspace(0,1,44); o=[]; hd=[]; p=np.array(p)+[0,0,3.2]
    for i in range(16):
        g=np.array([JP[0]-1+3.5*cos(i*2.4),JP[1]+9*sin(i*1.31),1.5+7.5*((i*.37)%1)]); e=p+np.array([-3.5,1.5*cos(i*1.9),1.8*sin(i*2.3)]); m=(g+e)/2+np.array([0,6*cos(i*1.7),5*abs(sin(i*2.9))+1]); s=(w*k)[:,None]; c=(1-s)**2*g+2*s*(1-s)*m+s*s*e; c[:,2]+=.35*np.sin(w*16-t*15+i); o.append(c); hd.append(np.clip((np.linalg.norm(c-p,axis=1)-2.3-.4*sin(i*3))/1.4,0,1))
    CN.set(o,.50,hide=hd); u=MG.u; j=(u[:,0]*16).astype(int)%16; f=(u[:,1]+t*1.1)%1; b=np.array(o)[j,-6]; near=np.linalg.norm(b-p,axis=1)<9; MG.set(p+(b-p)*0+np.stack([1.8-5.5*f*(.4+u[:,2]),(u[:,3]-.5)*6*(.6+f),(u[:,4]-.5)*6+1.8*f],1),.13*np.sin(np.pi*f)*near*(k>.8))
@sh(S_('j9')-.2)
def j9(t,u): jlaw(t,.7); k=ss(t,S_('j9'),S_('j9')+.7); jstand(t,track(t,[(S_('j9')-.2,'stand'),(S_('j9')+.35,B(t=(-.12,0,0),h=(.10,0,0),l=(2.0,1.15,0),r=(2.0,1.15,0),el=.25,er=.25,a=(.2,.1),b=(-.2,.1),ka=.1,kb=.2),'o')]),open=.95*talk(t,'j9'),angry=.9,wide=.6); f=yw(JP,KJ); [s.set(t,(JP[0]+4.5+3*i,JP[1]-1.0,9+3*i),8+6*i,t*(.5 if i%2 else -.4),1.2,face=f) for i,s in enumerate(JS)]; w=np.linspace(0,1,44); CN.set([[(JP[0]+3*sin(i)-6*s*k,JP[1]+(i-6.5)*1.6+1.2*sin(s*6+t*3+i),-1.5+16*s*k*(.6+.4*((i*.37)%1))+.8*sin(s*9-t*5+i)) for s in w] for i in range(14)],.46); S1.burst(t,S_('j9'),(JP[0]-2,JP[1],0),13,15,.45,80); MG.rise(t,JP,8,18,.09,.5); d2('rays',(JP[0]+6,JP[1],10),k=.7*k,col=(1,.8,.45)); shoot((JP[0]-15.5,JP[1]-3.6,1.7),(JP[0],JP[1],8.6),25,hand=1.4); lights(head(JU),1.6,1,(1,.93,.80),(1,.7,.3),2)
@sh(ch)
def ch1(t,u):
    q=t-ch; jlaw(t,.8); p=kcome(t); jstand(t,'cast',angry=1,open=.8); storm(t,ei(.05,.60,q,1.6),p); f=yw(JP,KJ); [s.set(t,(JP[0]+4.5+3*i,JP[1]-1.0,9+3*i),8+6*i,t*(.5 if i%2 else -.4),1.2,face=f) for i,s in enumerate(JS)]; shoot((-3.5,-37.5,3.6),(1.5,-17,5.2),24,hand=1.2); q<.62 and d2('speed',ang=0,k=.6,col=(1,.85,.5)); lights((0,-17,6),1.0,1,(1,.93,.80),(1,.7,.3),1.6)
@sh(ch+1.10)
def ch2(t,u):   # not one of them ever reaches him
    jlaw(t,.8); p=kcome(t); storm(t,1.,p); d=(V(JP)-V(KJ)).normalized(); s=V((-d.y,d.x,0)); shoot(p+d*7.0-s*(3.8-1.4*u)+V((0,0,1.9)),p+V((0,0,3.8)),30,hand=1.0); eyes(KA,(1,.86,.5),.7); lights(head(KA),.8,-1,(1,.93,.80),(1,.7,.3),2.4); d2('lines',p+V((0,0,3.8)),k=.22,col=(1,.9,.6)); jstand(t,'cast',angry=.6,wide=.6,open=.8)
@sh(ch+2.75)
def ch3(t,u): jlaw(t,.85); p=kcome(t); storm(t,1.,p); q=t-ch-2.75; jstand(t,B(t=(-.05,0,.2+.1*sin(t*13)),h=(-.02,0,-.1),l=(1.5,.3,0),r=(1.5+.1*sin(t*17),.2,0),el=.3,er=.2,a=(.3,.08),b=(-.4,.1),ka=.1,kb=.5,z=-.1),wide=1,sad=.6,angry=.3,open=.7); d=(V(KJ)-V(JP)).normalized(); s=V((-d.y,d.x,0)); shoot(V(JP)+d*9.0+s*(4.2-1.0*u)+V((0,0,5.6)),V(JP)+V((0,0,8.0)),31,hand=1.3); lights(head(JU),1.4,1,(1,.95,.85),(1,.75,.4),1.6)
@sh(S_('j10')-.25)
def j10(t,u):   # the law walks backwards, and falls over its own cape
    jlaw(t,.9); q=t-S_('j10')+.25; kcome(t); d=(V(JP)-V(KJ)).normalized(); s=ss(q,.1,1.0); p=V(JP)+d*3.0*s; jstand(t,track(q,[(0,B(t=(-.15,0,0),h=(0,0,0),l=(.9,.7,0),r=(1.0,.7,0),el=.8,er=.8,a=(.4,.1),b=(-.4,.1),ka=.3,kb=.5,z=-.1)),(.55,B(t=(-.25,0,0),h=(.05,0,0),l=(.8,.9,0),r=(.8,.9,0),el=.5,er=.5,a=(.7,.1),b=(-.2,.1),ka=.4,kb=.7,z=-.3)),(1.05,B(t=(-.35,0,.1),h=(.25,0,0),l=(.7,.8,0),r=(-.7,.35,0),el=.3,er=.3,a=(1.45,.25),b=(1.25,.25),ka=1.25,kb=1.05,z=-1.75),'i')]),p,wide=1,sad=.9,open=.95*talk(t,'j10')+.15); PU.blast(t,S_('j10')+.80,(p.x,p.y,0),9,1.2); shoot(V(JP)-d*8.6+V((1.0,-6.5,3.0)),p+V((0,0,lerp(7.6,5.2,ss(q,.5,1.05)))),30,hand=1.6); lights(head(JU),1.3,1,(1,.95,.85),(1,.75,.4),1.6)
pv=S_('@pov'); JF=V(JP)+(V(JP)-V(KJ)).normalized()*3.0; EY=JF+V((0,0,4.9)); PD_=(V(KJ)-V(JP)).normalized()
def povhands(t,k=1): jstand(t,B(t=(-.35,0,0),h=(.25,0,0),l=(1.75+.03*sin(t*19),.20,-.10),r=(1.70+.03*sin(t*23),.20,.10),el=.30,er=.30,a=(1.45,.25),b=(1.25,.25),ka=1.25,kb=1.05,z=-1.75),JF)
def povcam(t,k=1.,lens=23): shoot(EY+PD_*1.6+V((0,0,.6)),EY+PD_*9+V((0,0,-1.0)),lens,hand=1.8,roll=.03*sin(t*2.1)); br=.5+.5*sin(t*5.2); d2('vignette',k=.55+.15*br); d2('grade',mode='law',k=1.)
def hide_head(): pass
@sh(pv)
def pov1(t,u):   # through his eyes: dust, then a shape, then two lights
    q=t-pv; ruinsky(t,'law',up=(0,4)); povhands(t); a=JF+PD_*lerp(17,6.4,ss(q,0,2.35)); ph=pi*(17-6.4)*ss(q,0,2.35)/2.15; walk(KA,ph,.5); put(KA,a.x,a.y,yaw=yw(KJ,JP)); P(KA,'head',.06,0,0); k=ss(q,.9,2.2); lit((1,.86,.50),12); face(KA,lit=1,angry=.85); eyes(KA,(1,.86,.5),1.5-.5*k); CR_.set(t,V((a.x,a.y,4.7))+PD_*1.5,2.9,t*.35,1.2,face=yw(KJ,JP),al=.35+.6*k); MG.rise(t,(a.x,a.y,0),5,10,.05,.15,k); s=V((-PD_.y,PD_.x,0)); PD.set([tuple(JF+PD_*(5+.55*i-1.5*u)+s*(sin(i*2.4)*(2.8+2.2*u)*(1 if i%2 else -1))+V((0,0,.9+1.5*((i*.37)%1)*3))) for i in range(26)],[1.5+.05*i for i in range(26)],[min(.98,.42+.55*k+.004*i) for i in range(26)],((.20,.19,.20),(.40,.39,.40),(.74,.73,.74))); povcam(t); lights(head(KA),.35+.4*k,1,(1,.95,.86),(1,.80,.45),3.0)
@sh(S_('j11')-.35)
def j11(t,u): jlaw(t,1.); jstand(t,B(t=(-.30,0,0),h=(-.10+.02*sin(t*27),.03*sin(t*19),0),l=(1.2,.3,0),r=(-.6,.35,0),el=1.0,er=.3,a=(1.45,.25),b=(1.25,.25),ka=1.25,kb=1.05,z=-1.75),JF,wide=1,sad=1,open=.8*talk(t,'j11')+.08); a=JF+PD_*6.4; pose(KA,'stand'); put(KA,a.x,a.y,yaw=yw(KJ,JP)); godk(t); face(KA,t,lit=1); c=head(JU); s=V((-PD_.y,PD_.x,0)); shoot(c+PD_*7.4+s*(1.6-1.0*u)+V((0,0,.8)),c+V((0,0,-.1)),44,hand=1.2); lights(c,1.2,1,(1,.92,.75),(1,.75,.4),1.8)
def kleg(k): return track(k,[(0,'stand'),(1,B(t=(-.18,-.08,.55),h=(.10,0,-.5),l=(.8,.35,0),r=(-.3,.5,0),el=1.2,er=.9,a=(-.05,0),b=(1.75,.12),ka=.12,kb=1.95,z=-.03))])
@sh(S_('k20')-.35)
def k20(t,u):   # he lifts one foot
    ruinsky(t,'law',up=(0,4)); povhands(t); k=ss(t,E_('k20')-1.0,E_('k20')+.1); a=JF+PD_*lerp(6.4,5.6,k); pose(KA,alive(kleg(k),t,KA,.7)); put(KA,a.x,a.y,yaw=yw(KJ,JP)); godk(t,1,1,1); face(KA,t,lit=1,angry=.9,open=.75*talk(t,'k20')); eyes(KA,(1,.86,.5),.9); povcam(t); lights(head(KA),.75,1,(1,.95,.86),(1,.80,.45),3.0)
kk=S_('@kick'); HT['k1']=(kk+.62,'gold'); HT['k2']=(kk+.72,'black')
@sh(kk)
def kick_(t,u):   # toward the screen
    q=t-kk; ruinsky(t,'law',up=(0,4)); povhands(t); a=JF+PD_*lerp(5.6,4.7,ei(.35,.64,q,2)); pose(KA,track(q,[(0,kleg(1)),(.40,B(t=(-.22,-.10,.65),h=(.10,0,-.6),l=(.8,.45,0),r=(-.5,.5,0),el=1.3,er=.9,a=(-.05,0),b=(1.85,.12),ka=.2,kb=2.15,z=-.08)),(.63,B(t=(-.50,-.10,.7),h=(.35,0,-.6),l=(.3,.7,0),r=(-.8,.6,0),el=.8,er=.4,a=(-.15,0),b=(1.98,.02),ka=.08,kb=.0,z=.0),'i')])); put(KA,a.x,a.y,yaw=yw(KJ,JP)); godk(t,1,1,1); face(KA,t,lit=1,angry=1,open=.8*ss(q,.4,.6)); f=foot(KA); povcam(t,1.,23); d2('flare',f,r=.8+4.5*ei(.25,.62,q,2),col=GD,k=1); q>.2 and d2('lines',f,k=1.0*ss(q,.3,.6),col=(1,.93,.7)); w=ss(q,.1,.6); hit(t,kk+.62,f,G_,9,1.5); d2('blur',f,k=.8*ss(q,.45,.62)); d2('flash',k=ei(.70,.86,q,1.5),col=(1,.80,.32)); lights(head(KA),.75,1,(1,.95,.86),(1,.80,.45),3.0)
@sh(kk+.92)
def dark(t,u): show(); mood(t,'void'); sky((0,0,0),(0,0,0),(0,0,0)); shoot((0,0,900),(0,10,900),30); d2('flash',k=1.,col=(1,.80,.32)) if t<kk+1.04 else d2('fade',k=1.)
# ================================================================ after: home
ho=S_('@home'); DR=(4.2,1.2)
def eve(t,k=0): vil(t,'eve',smoke=1); hens(t)
@sh(ho)
def home1(t,u):   # a step, a cloth in her hands, a road
    q=t-ho; eve(t); d2('fade',k=1-ss(q,0,.8)); pose(MO,alive(track(q,[(0,B(t=(.30,0,0),h=(.38,0,0),l=(.9,-.05,0),r=(.9,-.05,0),el=.9,er=.9,a=(1.45,.05),b=(1.45,.05),ka=1.35,kb=1.35,z=-1.25)),(1.6,B(t=(.30,0,0),h=(.38,0,0),l=(.9,-.05,0),r=(.9,-.05,0),el=.9,er=.9,a=(1.45,.05),b=(1.45,.05),ka=1.35,kb=1.35,z=-1.25)),(2.1,B(t=(.10,0,0),h=(-.15,0,0),l=(.9,-.05,0),r=(.9,-.05,0),el=.9,er=.9,a=(1.45,.05),b=(1.45,.05),ka=1.35,kb=1.35,z=-1.25)),(2.9,'stand')]),t,MO)); put(MO,*DR,.05,yaw=-.55,sc=1.); face(MO,t,sad=1-.6*ss(q,1.9,2.6),blink=.5*(1-ss(q,1.6,1.9)),wide=.7*ss(q,1.8,2.3),open=.35*ss(q,1.9,2.4)); go(KA,t,ho-1,ho+4.0,(-1.2,-26),(-.4,-12.5)); face(KA,t,smile=.4); lit((1,1,1),0); d2('leaves',n=16,col=(1,.66,.24),k=.7); shoot((1.7-.5*u,9.0,4.8),(2.0,-8.0,3.2),25); lights((4.2,1.2,3.6),.5,1,(1,.72,.42),(1,.6,.3),1.4); d2('rays',(-60,-150,40),k=.55,col=(1,.72,.38))
@sh(ho+2.95)
def home2(t,u):   # she runs. so does he
    q=t-ho-2.95; eve(t); A,B_=V((1.55,-4.2,0)),V((.62,-5.15,0)); m=min(1,q/1.05); a=V((*DR,0)).lerp(A,m); b=V((-.6,-13.2,0)).lerp(B_,m)
    if m<1: go(MO,t,ho+2.95,ho+4.0,DR,(A.x,A.y),runs=True); go(KA,t,ho+2.95,ho+4.0,(-.6,-13.2),(B_.x,B_.y),runs=True); P(MO,'armU.L',1.3,.4); P(MO,'armU.R',1.3,.4); k=ss(q,.7,1.04); [setattr(r.rotation_euler,'z',r.rotation_euler.z+k*((y-r.rotation_euler.z+pi)%(2*pi)-pi)) for r,y in((MO,yw(A,B_)),(KA,yw(B_,A)))]; k>0 and (P(KA,'armU.L',1.45*k,.3*(1-k)),P(KA,'armU.R',1.45*k,.3*(1-k)))   # the last steps already turn into the arms
    else: s=ss(q,1.05,1.35); hug=lambda sg:B(t=(.16*s,0,.05*sin(t*2)),h=(.12*s,0,.55*s*sg),l=(1.45,-.10*s,.25*s*0),r=(1.45,-.10*s,0),el=.75*s,er=.75*s,a=(.15,.05),b=(-.15,.05),ka=.15,kb=.25,z=-.04); c=(A+B_)/2; d=(A-B_).normalized(); pose(MO,hug(1)); put(MO,*(c+d*.62),yaw=yw(A,B_),sc=1.); pose(KA,hug(1)); put(KA,*(c-d*.62),yaw=yw(B_,A))
    face(MO,t,sad=.7,smile=.8,blink=.9 if m>=1 else 0,open=.4*(m<1)); face(KA,t,smile=.9,blink=.9 if m>=1 else 0,sad=.3); d2('leaves',n=16,col=(1,.66,.24),k=.7); shoot((6.4-.9*u,-10.0-.7*u,3.3),(1.0,-4.7,3.7),30); lights((1.1,-4.6,4.4),.5,-1,(1,.72,.42),(1,.6,.3),1.6); [face(r,t,smile=1) for r in(GIRL,BOY)]; [cheer(r,t+i) or put(r,x,y,r.location.z*0+hill(x,y)+.4*max(0,sin((t+i)*6.5)),yaw=yw((x,y),(1,-4.6)),sc=r['sc']) for i,(r,x,y) in enumerate(((GIRL,5.8,-3.4),(BOY,-3.0,-3.0),(ELDER,-3.8,.6),(SMITH,-5.4,-2.4)))]
@sh(ho+5.1)
def home3(t,u):   # ordinary evening. the old god has the sun in his hands
    eve(t); A,B_=V((1.55,-4.2,0)),V((.62,-5.15,0)); c=(A+B_)/2; d=(A-B_).normalized(); hug=B(t=(.16,0,.05*sin(t*2)),h=(.12,0,.55),l=(1.45,-.10,0),r=(1.45,-.10,0),el=.75,er=.75,a=(.15,.05),b=(-.15,.05),ka=.15,kb=.25,z=-.04); pose(MO,hug); put(MO,*(c+d*.62),yaw=yw(A,B_),sc=1.); pose(KA,hug); put(KA,*(c-d*.62),yaw=yw(B_,A)); face(MO,t,smile=1,blink=.9); face(KA,t,smile=1,blink=.9)
    [cheer(r,t+i) or put(r,x,y,hill(x,y)+.4*max(0,sin((t+i)*6.5)),yaw=yw((x,y),(1,-4.6)),sc=r['sc']) for i,(r,x,y) in enumerate(((GIRL,5.8,-3.4),(BOY,-3.0,-3.0),(ELDER,-3.8,.6),(SMITH,-5.4,-2.4),(WASHER,4.4,-1.5),(FARMER,-2.4,3.5),(CARRIER,2.4,4.5),(HUNTER,-1.0,6.5)))]; birds(t,(-6,40,40),20); e=u*u*(3-2*u); d2('glow',(-14,150,64),r=40,k=.55*ss(u,.2,.8),col=(1,.74,.36)); d2('rays',(-14,170,72),k=.6*ss(u,.2,.8),col=(1,.76,.40)); d2('leaves',n=14,col=(1,.66,.24),k=.6); shoot(V((-1.6,-16,5.2)).lerp(V((-1.5,-33,17)),e),V((1,-4,4.4)).lerp(V((-5,60,28)),e),lerp(29,26,e)); d2('fade',k=ss(t,END-1.0,END-.12))
# ================================================================
SH.sort(key=lambda s:s[0]); SH[0]=(0.,SH[0][1])
for a,k in((bl+.42,.25),(f1+.55,.3),(f1+1.12,.6),(f2+1.50,.5),(f2+3.36,.5),(f2+4.02,.6),(f2+4.98,.5),(f2+5.34,1.),(f2+5.78,.4),(pn+1.24,.9),(aw+2.5,.5),(f3+2.72,.6),(f3+4.98,.8),(f3+5.82,.4),(f3+6.24,.4),(f3+6.66,.4),(f3+7.34,.6),(f3+7.72,1.),(de+1.12,.8),(de+1.84,.7),(de+2.55,.7),(de+3.32,1.),(f4+.86,.9),(f4+1.90,.6),(f4+2.94,.7),(mg+1.02,1.2),(tb+1.0,1.1),(au+.2,.8),(wf+2.0,1.),(wf+3.58,.8),(wf+4.42,.8),(df+.42,.6),(df+4.62,.9),(tf+.98,.5),(tf+2.30,.8),(tf+3.02,.8),(S_('j10')+.8,.3),(kk+.62,.8),*[(pn+1.98+a+.02,.22) for a in(.12,.62,1.12)],(su+.45,.35),(be+.42,.7)): BEATS.append((a,k))
INK={int(math.ceil(t*FPS-1e-6))+j:(s,j) for t,s in HT.values() for j in range(3)}
if __name__=='__main__':
    json.dump(dict(ink={k:v for k,v in INK.items()},hits={k:v[0] for k,v in HT.items()},shots=[(round(a,3),f.__name__) for a,f in SH],beats=BEATS),open(W+'/plan.json','w'))
    if sys.argv[1:2]!=['plan']: main([(a,f) for a,f in SH],[a for a,_ in SH]+[END],INK)
