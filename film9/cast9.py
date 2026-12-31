"""New in Episode 4: Varkaz, king of the abyss, his crown and his sword; the captain, the messenger, six soldiers of whom no two are alike; what flies over their kingdom; and the road clothes Aeron wears on the way down."""
from cast6 import *
from cast6 import _shell
import cast2,cast4,cast5,stage
from stage import C,fxo,_v,_noise,_voro,_val,_attr,_rgb,_mixc,_facing
OBS=lambda:mat('v_obsidian',(.012,.010,.014),.16,metal=.55,sheen=.1); OB2=lambda:mat('v_plate',(.045,.036,.046),.30,metal=.85); OB3=lambda:mat('v_edge',(.20,.16,.18),.24,metal=.95); MOLT=lambda:vein('v_molten',(1,.050,.008),2.6)
def lit9(M,name,col,e=1.6):   # sleeping eyes that burn in his own colour
    q=cast4.mat; cast4.mat=lambda n,*a,**k:q(name,col,.4,emit=e)
    try: eyelit(M)
    finally: cast4.mat=q
    z0=cast4.HC.z-.02
    for s in(-1,1):   # and in each a pupil like a cut
        r=M.flat([(s*.27+a*.034,z0+b*.118) for a,b in((-1,0),(-.45,-.6),(0,-1),(.45,-.6),(1,0),(.45,.6),(0,1),(-.45,.6))],-cast4.HY-.0215,mat('slit9',(.02,.002,.002),.5),'head'); M.key('lit',r,lambda p:tuple(p))
        for i in r: M.v[i]=V((M.v[i].x,-.39,M.v[i].z))
def runes(M,pts,m,b,w=.024): M.tube([V(p) for p in pts],[w]*(len(pts)-1)+[w*.25],m,b,n=5)
def capeW(p): k=min(1,max(0,(3.9-p.z)/3.4)); return {'torso':1-k,'tail.L' if p.x>0 else 'tail.R':k*(1-k*.6),'tip.L' if p.x>0 else 'tip.R':k*k*.6}
def travel(M):   # on top of what he always wears: gold thread on the coat, a belt, bracers, the sign on his wrist
    g=mat('t_gold',(1,.62,.18),.24,metal=.95); lt=mat('t_leather',(.060,.036,.026),.55); dk=mat('t_dark',(.020,.020,.030),.5,sheen=.3); ru=vein('t_rune',(1,.62,.16),2.2); st=mat('t_plate',(.050,.050,.068),.30,metal=.85)
    M.box((0,-.02,2.12),(2.09,1.12,.20),lt,'torso',.04); M.box((0,-.60,2.12),(.34,.08,.28),g,'torso',.03); M.box((0,-.63,2.12),(.18,.06,.14),dk,'torso',.02)
    for S,s in sides:
        x=s*1.51; M.tube([(s*.36,-.60,3.86),(s*.44,-.615,3.3),(s*.42,-.615,2.7),(s*.50,-.61,2.28)],.026,g,'torso',n=5); M.tube([(s*.46,-.60,3.80),(s*.74,-.61,3.52),(s*.52,-.61,3.24),(s*.72,-.61,2.95)],.014,g,'torso',n=4)
        plate(M,(x+s*.06,.0,4.0),(.74,.68,.44),(-pi,pi),(.02,1.45),st,'armU.'+S,g); plate(M,(x+s*.03,.0,3.82),(.70,.65,.40),(-pi,pi),(.05,.60),dk,'armU.'+S,g)
        sleeve(M,(x,0),(.60,.60),(2.92,2.40),lt,'armL.'+S,.05,g); [M.tube([(x+cos(q)*.63,sin(q)*.63,z) for q in[i*pi/10 for i in range(21)]],.022,g,'armL.'+S,n=5) for z in(2.52,2.78)]
        M.ball((x,-.64,2.66),.085,ru,'armL.'+S,(1,.5,1)); [add(M,horn([(x+cos(q)*.10,-.64,2.66+sin(q)*.10),(x+cos(q)*(.24 if j%2==0 else .17),-.63,2.66+sin(q)*(.24 if j%2==0 else .17))],.035,0,5,4,1),ru,'armL.'+S) for j,q in enumerate([k*pi/4 for k in range(8)])]
        M.box((s*.505,-.02,.66),(1.05,1.10,.10),lt,'legL.'+S,.03); M.box((s*.505,-.02,.92),(1.05,1.08,.10),lt,'legL.'+S,.03); M.box((s*.505,-.57,.66),(.20,.06,.16),g,'legL.'+S,.02)
def traveller():
    mk=cast2.make; cast2.make=lambda *a,extra=None,**k: mk(*a,extra=lambda M:(extra(M),travel(M)),**k)
    try: return cast5.hero()
    finally: cast2.make=mk
def varkaz():
    def x(M):
        a,a2,a3,ru=OBS(),OB2(),OB3(),MOLT(); g=mat('v_bronze',(.42,.17,.070),.34,metal=.95); un=mat('v_mail',(.020,.016,.020),.5,metal=.7); hr=mat('v_hair',(.018,.012,.018),.42,sheen=.3); h2=mat('v_hair2',(.075,.018,.024),.45); sk=mat('Varkaz_skin',(.20,.125,.13),.5); bone=zblend('v_horn',(.014,.011,.014),(.16,.055,.040),5.2,7.6); r=random.Random(66)
        M.box((0,0,2.98),(2.42,1.26,2.02),un,'torso',.06); cuirass(M,a,a2,a3,ru)
        # a breastplate of layers, split down the middle; what is inside shows through every joint
        for s in(-1,1):
            for i in range(4): plate(M,(s*.56,-.10+.03*i,3.70-.36*i),(.74-.05*i,1.00-.03*i,.46),((-1.25,.95) if s<0 else (-.95,1.25)),(-.55,.75),(a,a2)[i%2],'torso',a3 if i%2==0 else g)
            for i in range(4): add(M,horn([(s*(.10+.10*i),-1.02+.03*i,2.55+.30*i),(s*(.46+.12*i),-1.22+.04*i,2.92+.30*i),(s*(.92+.08*i),-1.02+.04*i,3.32+.27*i)],.15,0,7,13,.7),(a,a3)[i%2],'torso')
            [runes(M,[(s*(.16+.21*i),-1.13+.03*i,3.72),(s*(.27+.19*i),-1.16+.03*i,3.48),(s*(.15+.20*i),-1.14+.03*i,3.22),(s*(.29+.17*i),-1.10+.03*i,2.92),(s*(.18+.15*i),-1.03,2.60)],ru,'torso',.026) for i in range(4)]
            [M.tube([(s*(.30+.3*i),-1.05,3.9-.25*i),(s*(.62+.22*i),-1.09,3.45-.2*i)],.010,a3,'torso',n=4) for i in range(3)]   # what old enemies left
        add(M,horn([(0,-1.16,3.86),(0,-1.30,3.2),(0,-1.08,2.25)],.13,0,7,10,.8),ru,'torso'); M.ball((0,-1.22,3.52),.23,ru,'torso',(1,.55,1.25)); [add(M,horn([(cos(q)*.25,-1.20,3.52+sin(q)*.30),(cos(q)*(.60 if i%2 else .44),-1.12,3.52+sin(q)*(.66 if i%2 else .50))],.085,0,6,6,1),a3,'torso') for i,q in enumerate([j*pi/5+pi/10 for j in range(10)])]
        belt(M,2.10,a2,a3,2.50); plate(M,(0,-.32,2.04),(.52,.78,.52),(-1.0,1.0),(-.8,.8),a,'torso',g); M.ball((0,-1.10,2.08),.13,ru,'torso',(1,.5,1)); [add(M,horn([(s*.24,-1.06,2.2),(s*.52,-1.12,2.5),(s*.58,-1.04,2.95)],.09,0,7,9),a3,'torso') for s in(-1,1)]
        for i in range(11): q=-1.75+.35*i; plate(M,(sin(q)*.42,-cos(q)*.16,1.62),(1.14,.92,1.16+.16*(i%2==0)),(q-.18,q+.18),(-1.25,.55),a if i%2 else a2,'torso',a3 if i%2==0 else g,6,9); i%2==0 and runes(M,[(sin(q)*1.56,-cos(q)*1.08,1.64),(sin(q)*1.60,-cos(q)*1.12,1.28),(sin(q)*1.55,-cos(q)*1.07,.88)],ru,'torso',.028)
        sheet(M,((-.44,.44,-1.0,2.0),(-.52,.52,-1.30,.06)),.06,mat('v_cloth',(.040,.010,.014),.85,sheen=.3),'torso',10); runes(M,[(0,-1.08,1.86),(-.16,-1.14,1.5),(.14,-1.20,1.1),(-.10,-1.26,.7),(0,-1.32,.25)],ru,'torso',.034)
        for S,s in sides:
            X_=s*1.68
            for i in range(6): plate(M,(X_+s*(.22-.03*i),0,4.18-.25*i),(1.62-.09*i,1.34-.06*i,.84-.02*i),(-pi,pi),(.02,1.45) if i==0 else (.08,.58),(a,a2)[i%2],'armU.'+S,a3 if i%2==0 else ru if i==3 else g)
            [add(M,horn([(X_+s*(.05+.26*i),-.10+.12*i,4.80-.14*i),(X_+s*(.50+.38*i),.02+.14*i,5.75-.34*i),(X_+s*(.42+.62*i),.22+.12*i,7.05-.85*i)],.25,.05,9,17,.8),(a,a3,a,a3)[i],'armU.'+S) for i in range(4)]; [runes(M,[(X_+s*(.0+.25*j),-1.30+.06*j,4.66-.05*j),(X_+s*(.15+.25*j),-1.36+.06*j,4.34),(X_+s*(.02+.25*j),-1.32+.06*j,4.05),(X_+s*(.16+.24*j),-1.24+.06*j,3.72)],ru,'armU.'+S,.030) for j in(-1,0,1,2)]; M.ball((X_+s*.16,-1.36,4.34),.15,ru,'armU.'+S,(1,.6,1.2))
            sleeve(M,(X_,0),(.80,.80),(3.08,2.02),a,'armL.'+S,.20,a3); [plate(M,(X_,-.05,2.86-.34*i),(.96-.05*i,.98-.05*i,.50),(-1.25,1.25),(-.6,.75),(a2,a)[i%2],'armL.'+S,a3) for i in range(2)]; [runes(M,[(X_+q,-1.03,3.0),(X_+q+.13,-1.05,2.74),(X_+q-.05,-1.03,2.50),(X_+q+.08,-1.0,2.24)],ru,'armL.'+S,.030) for q in(-.26,.02,.28)]; [add(M,horn([(X_+s*.72,-.2+.24*i,3.0-.24*i),(X_+s*1.20,-.05+.26*i,3.22-.20*i),(X_+s*1.42,.14+.28*i,3.74-.26*i)],.16,0,7,11),a3,'armL.'+S) for i in range(3)]; M.box((X_,0,2.08),(1.22,1.22,.34),a2,'armL.'+S,.08); [add(M,horn([(X_+(-.42+.28*j),-.56,2.12),(X_+(-.44+.29*j),-.80,1.98),(X_+(-.40+.27*j),-.78,1.66)],.11,0,6,8,.8),a3,'armL.'+S) for j in range(4)]   # claws of the gauntlet
            sleeve(M,(s*.505,0),(.68,.68),(1.08,.10),a,'legL.'+S,.14,a3); plate(M,(s*.505,-.28,1.16),(.50,.50,.50),(-1.4,1.4),(-1.2,1.3),a2,'legL.'+S,a3); add(M,horn([(s*.505,-.70,1.20),(s*.52,-1.10,1.55),(s*.52,-1.02,2.10)],.19,0,7,12),a3,'legL.'+S); [plate(M,(s*.505,-.24-.20*i,.02),(.70-.07*i,.74-.02*i,.46-.06*i),(-1.6,1.6),(.05,1.4),(a,a2)[i%2],'legL.'+S,a3 if i==0 else None) for i in range(3)]; plate(M,(s*.52,0,1.84),(.78,.78,.52),(-1.5,1.5),(-.9,.25),a,'legU.'+S,a3); runes(M,[(s*.505,-.76,.98),(s*.62,-.79,.74),(s*.44,-.79,.50),(s*.54,-.77,.24)],ru,'legL.'+S,.032)
        cape9(M,a3,'v_cape',ru,3.7,7)
        M.tube([(sin(q)*.98,-cos(q)*.76+.04,4.04-.06*cos(q)) for q in[i*pi/14 for i in range(29)]],.22,a,'torso',n=9); M.tube([(sin(q)*1.06,-cos(q)*.84+.04,3.90-.06*cos(q)) for q in[i*pi/14 for i in range(29)]],.075,ru,'torso',n=6)
        # long black hair, a mask of horn round the face, two horns nobody forgets
        cap=[_shell(2*pi*i/36,pi/2+((.50-1.15*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,.055) for j in range(9) for i in range(36)]; add(M,(cap,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),hr,'head')
        for i in range(40): q=.92+(2*pi-1.84)*i/39; X_=sin(q); Y_=-cos(q); L=2.5+.6*sin(i*2.7); add(M,horn([H(X_*.22,Y_*.2+.10,.82),H(X_*.76,Y_*.76,.54),H(X_*.92,Y_*.92+.05,-.20),H(X_*1.10,Y_*1.10+.25,-1.2),H(X_*1.24+.14*sin(i*3),Y_*1.24+.62,-L)],.16,0,7,18,.55),(hr,hr,h2)[i%3],lambda p:(lambda k:{'head':1-k,'torso':k})(min(1,max(0,(4.1-p.z)/1.2))))
        [add(M,horn([H(s*(.06+.07*k),-.42,.82),H(s*(.38+.10*k),-.86,.56),H(s*(.66+.04*k),-.80,.06),H(s*(.76+.03*k),-.72,-.62-.25*k)],.12,0,7,16,.6),(hr,h2)[k%2],'head') for s in(-1,1) for k in(0,1,2)]
        for s in(-1,1):
            P_=[H(s*.52,-.18,.62),H(s*1.05,-.42,.98),H(s*1.72,-.30,1.50),H(s*1.95,.22,2.35),H(s*1.55,.55,3.25),H(s*1.02,.42,3.95)]; add(M,horn(P_,.36,.09,12,34,.62),bone,'head'); [M.tube([V(P_[1]).lerp(V(P_[2]),k)+V((cos(q)*.335*(1-.25*k),sin(q)*.30*(1-.25*k),sin(q+1.)*.18)) for q in[j*pi/8 for j in range(17)]],.030,ru,'head',n=5) for k in(-.35,.1,.55)]
            add(M,horn([H(s*.66,-.30,.20),H(s*1.05,-.20,.30),H(s*1.28,.08,.62)],.15,.04,8,12,.8),a3,'head'); plate(M,H(s*.64,-.16,-.06),(.24,.58,.72),((-1.35,.4) if s<0 else (-.4,1.35)),(-1.15,1.0),a,'head',a3,8,8); add(M,horn([H(s*.60,-.62,.40),H(s*.40,-.74,.32),H(s*.14,-.72,.24)],.075,0,6,9,.8),a,'head')   # brow plates: even at rest he frowns
            runes(M,[H(s*.30,-.618,-.02),H(s*.36,-.620,-.18),H(s*.27,-.618,-.36),H(s*.31,-.616,-.50)],ru,'head',.022)
        add(M,horn([H(0,-.70,.34),H(0,-.82,.66),H(0,-.62,1.10)],.13,0,7,10,.8),a3,'head'); add(M,horn([H(0,-.60,.52),H(0,-.74,.36),H(0,-.70,.16)],.09,0,6,8,.9),a,'head'); M.ball(H(0,-.82,.46),.075,ru,'head',(.8,.6,1.4)); nose(M,sk,.08)
        [M.tube([H(s*(.09+.11*j),-.612,.125-.035*sin(j*.9)+.02*j) for j in range(4)],[.016,.024,.022,.004],hr,'head',n=5) for s in(-1,1)]
    return cast4.make('Varkaz',skin=(.20,.125,.13),top=(.018,.014,.018),pants=(.018,.014,.018),shoe=(.02,.016,.018),hair=None,haircol=(.018,.012,.018),eye=(1,.06,.008),brow=(.010,.006,.008),extra=lambda M:(x(M),lit9(M,'v_eyelit',(1,.055,.006),2.2)),bulk=1.22,tails=True)
def capemat(name,base,glow,e):   # black cloth in which something red is still awake
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes.new; K=nt.links.new; I=nt.nodes['Principled BSDF'].inputs; stage.X.nt=nt; tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); K(tc.outputs['Object'],sp.inputs[0]); x,y,z=[stage.X(o) for o in sp.outputs]
    w=_noise(_v(x*1.1,y*.4,z*.9),1.1,3,.7); d=_voro(_v(x*1.0+w*.9,y*.2,z*.55+w*.7),1.35,'DISTANCE_TO_EDGE'); k=(1-d.step(.012,.045))*((z*-1+3.4)*.42).step(0,1.)*(w).step(.36,.56); I['Base Color'].default_value=(*base,1); I['Roughness'].default_value=.82; I['Sheen Weight'].default_value=.3; I['Emission Color'].default_value=(*glow,1); K((k*_val('e',e)).o,I['Emission Strength']); return m
def cape9(M,tr,name,ru,w1,n,base=(.012,.009,.013),e=2.6,L=.02):
    m=bpy.data.materials.get(name) or capemat(name,base,(1,.045,.008),e); nu,nv=25,18; vs=[]
    for j in range(nv):
        v=j/(nv-1)
        for i in range(nu): u=i/(nu-1)*2-1; hw=(1.38+(w1/2-1.38)*v**.8); vs.append((u*hw,.80+.10*(1-u*u)+1.05*v**1.4+.17*sin(u*n*2.2+.5)*v**.7,4.06-(4.06-L)*v+(.22*abs(sin(u*n*1.7))+.12*abs(sin(u*23)))*(v>.985)))
    add(M,(vs,[[j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i] for j in range(nv-1) for i in range(nu-1)]),m,capeW); M.tube([(s_,.84,4.06) for s_ in np.linspace(-1.4,1.4,9)],.10,tr,'torso',n=7)
def crown():   # it does not touch his head: nine blades of black glass round a ring of fire. origin at its middle
    M=C.Mesh(); a=mat('vc_glass',(.05,.012,.014),.18,metal=.7); ru=vein('vc_fire',(1,.17,.02),4.0); a3=OB3(); n=9
    M.tube([(cos(q)*.80,sin(q)*.74,0) for q in[i*pi/24 for i in range(49)]],.060,ru,'x',n=8); M.tube([(cos(q)*.90,sin(q)*.84,-.05) for q in[i*pi/24 for i in range(49)]],.045,a3,'x',n=6)
    for i in range(n):
        q=2*pi*i/n-pi/2; h=(1.5 if i==0 else 1.12 if i%2 else .82); c,s=cos(q),sin(q); add(M,horn([(c*.86,s*.80,-.14),(c*1.06,s*1.0,h*.42),(c*.94,s*.88,h)],.135,0,6,12,.7),a,'x'); add(M,horn([(c*.94,s*.90,.02),(c*1.12,s*1.05,h*.42),(c*1.0,s*.94,h*.86)],.050,0,5,10,.8),ru,'x'); M.ball((c*.93,s*.87,.02),.075,ru,'x')
    o=fxo(M,'CrownV',True); o.rotation_mode='XYZ'; return o
def greatsword():   # older than the war. grip at the origin, point up +Z: a slab of volcanic glass, chipped, with a river of fire down the middle
    M=C.Mesh(); a=mat('vs_glass',(.020,.014,.020),.10,metal=.6); ed=mat('vs_edge',(.30,.20,.22),.14,metal=.9); a3=OB3(); dk=mat('vs_grip',(.045,.014,.016),.65); ru=vein('vs_fire',(1,.070,.010),3.4); r=random.Random(9)
    M.tube([(0,0,-2.0),(0,0,1.0)],.17,dk,'x',n=8); [M.tube([(cos(q*3)*.19,sin(q*3)*.19,-1.9+.34*q) for q in[i*.25 for i in range(34)]],.045,a3,'x',n=5)]; add(M,horn([(0,0,-1.95),(0,0,-2.5),(0,0,-3.1)],.30,0,8,9,.8),a3,'x'); M.ball((0,0,-2.05),.32,ru,'x')
    M.ball((0,0,1.35),.48,ru,'x',(1,.7,1.2)); [add(M,horn([(s*.35,0,1.2-.1*i),(s*(1.35+.1*i),0,1.0-.35*i),(s*(2.35-.4*i),0,1.7-.95*i)],.32-.05*i,.04,8,15,.75),a3 if i else a,'x') for s in(-1,1) for i in range(3)]; [add(M,horn([(s*.5,0,1.6),(s*1.15,0,2.4),(s*.92,0,3.5)],.22,0,7,12,.7),a,'x') for s in(-1,1)]
    n=26; zs=[1.7+9.6*i/(n-1) for i in range(n)]; vs=[]
    for i,z in enumerate(zs): u=i/(n-1); q=(.78+.10*sin(u*5+.6))*(1 if u<.84 else max(0.,1-(u-.84)/.16)**.8)+.012; j0,j1=[r.uniform(0,.12)*(r.random()<.45)*(u<.9) for _ in(0,1)]; t_=.17*(1-.45*u); vs+=[(-q+j0,0,z),(-q*.66,-t_*.8,z),(-.10,-t_,z),(.10,-t_,z),(q*.66,-t_*.8,z),(q-j1,0,z),(q*.66,t_*.8,z),(.10,t_,z),(-.10,t_,z),(-q*.66,t_*.8,z)]
    f=lambda js:[[10*i+j,10*i+(j+1)%10,10*i+10+(j+1)%10,10*i+10+j] for i in range(n-1) for j in js]; M.add(vs,f((1,3,6,8)),a,'x'); M.add(vs,f((0,4,5,9)),ed,'x'); M.add(vs,f((2,7)),ru,'x')
    for i in range(11): z=2.6+.72*i; [M.tube([(sx*(.30+a_*.13),sy*(.165-.007*i),z+b*.20) for a_,b in p],.022,ru,'x',n=4) for sy in(-1,1) for sx in(-1,1) for p in(((-1,1),(1,.2),(-1,-.3),(1,-1)),((0,1),(0,-1)),((1,1),(-1,0),(1,-1)))[i%3:i%3+1]]
    o=fxo(M,'KingBlade',True); o.rotation_mode='XYZ'; return o
# ================================================================ the ones who serve him
SOLD=[   # name, height, bulk, skin, armour, glow, horns, face, weapon
('Gor',1.30,1.30,(.30,.055,.045),(.050,.040,.045),(1,.10,.02),'ram','tusk','axe'),
('Eld',1.02,1.0,(.27,.23,.24),(.075,.060,.050),(1,.42,.06),'broken','beard','staff'),
('Syx',1.08,.92,(.14,.10,.20),(.060,.040,.090),(.62,.16,1),'long','mask','spear'),
('Brak',1.46,1.40,(.085,.070,.075),(.090,.045,.030),(1,.24,.03),'bull','jaw','mace'),
('Vesh',.92,.86,(.38,.11,.05),(.040,.050,.060),(1,.55,.10),'crest','fang','twin'),
('Moru',1.18,1.10,(.17,.20,.24),(.045,.055,.075),(1,.05,.10),'spiral','visor','glaive')]
def horns9(M,k,m,s):
    if k=='ram': add(M,horn([H(s*.50,-.1,.60),H(s*1.05,.0,.80),H(s*1.30,-.05,.30),H(s*1.12,-.40,-.10),H(s*.98,-.66,.12)],.27,.08,10,28,.7),m,'head')
    elif k=='broken': add(M,horn([H(s*.44,-.2,.62),H(s*.66,-.10,1.0),H(s*(.80 if s<0 else .72),.10,1.7 if s<0 else 1.22)],.18 if s<0 else .22,.05,9,16 if s<0 else 6,.8 if s<0 else .25),m,'head')
    elif k=='long': add(M,horn([H(s*.38,-.15,.66),H(s*.62,.20,1.15),H(s*.60,.75,1.75),H(s*.42,1.5,2.0)],.15,.03,8,24,.7),m,'head')
    elif k=='bull': add(M,horn([H(s*.55,-.05,.48),H(s*1.25,-.08,.52),H(s*1.72,-.35,.92),H(s*1.70,-.55,1.52)],.28,.06,10,24,.65),m,'head')
    elif k=='crest': [add(M,horn([H(s*.16*(1+i),-.30+.18*i,.70),H(s*.22*(1+i),-.18+.24*i,1.05),H(s*.20*(1+i),.10+.30*i,1.42-.12*i)],.11,0,7,12,.8),m,'head') for i in range(3)]
    elif k=='spiral': add(M,horn([H(s*(.48+.22*sin(q*2.6)),-.10+.24*(1-cos(q*2.6))*.6,.62+.36*q) for q in[j*.2 for j in range(20)]],.19,.03,8,34,.8),m,'head')
    elif k=='small': add(M,horn([H(s*.42,-.32,.58),H(s*.70,-.42,.92),H(s*.62,-.30,1.40)],.16,.04,8,16,.8),m,'head')
    elif k=='nub': add(M,horn([H(s*.32,-.28,.66),H(s*.42,-.36,.92),H(s*.40,-.28,1.20)],.12,.02,7,12,.8),m,'head')
def soldier9(i):
    n,sc,bk,skc,arc,gl,hk,fk,wk=SOLD[i]
    def x(M):
        a=mat(n+'_arm',arc,.34,metal=.82); a2=mat(n+'_arm2',tuple(.45*q for q in arc),.46,metal=.7); ed=mat(n+'_edge',tuple(min(1,.16+2.2*q) for q in arc),.28,metal=.92); ru=vein(n+'_glow',gl,2.0); cl=mat(n+'_cloth',tuple(.02+.10*q for q in gl),.9); hn=zblend(n+'_horn',(.025,.018,.018),(.30,.20,.15),5.3,6.8); sk=mat(n+'_skin',skc,.55); dk=mat('k9_dark',(.02,.016,.018),.6); w=1+.5*bk; r=random.Random(40+i)
        M.box((0,0,3.0),(2.10,1.10,1.94),a2,'torso',.06); belt(M,2.10,dk,ed,2.12)
        if i%3==0: cuirass(M,a,a2,ed,ru)
        elif i%3==1: [plate(M,(0,0,3.72-.32*k),(1.12-.03*k,.86,.44),(-1.35,1.35),(-.5,.7),(a,a2)[k%2],'torso',ed) for k in range(5)]
        else: M.box((0,-.56,3.2),(1.5,.12,1.2),a,'torso',.05); [add(M,horn([(s*.15,-.62,2.6+.3*k),(s*.6,-.80,2.9+.3*k),(s*.98,-.60,3.15+.26*k)],.11,0,6,10,.7),ed,'torso') for s in(-1,1) for k in range(4)]
        [runes(M,[(s*.24,-.98+.18*(i%3==2)*0,3.55),(s*.42,-1.0,3.25),(s*.22,-.98,2.98),(s*.36,-.94,2.62)],ru,'torso') for s in(-1,1)]
        for k in range(5+i%3): q=-1.3+2.6*k/(4+i%3); plate(M,(sin(q)*.36,-cos(q)*.12,1.66),(1.0,.78,.80+.22*((k+i)%2)),(q-.24,q+.24),(-1.2,.5),(a,a2)[k%2],'torso',ed,6,8)
        for S,s in sides:
            X_=s*(1.0+.5*bk+.01); R_=.5*bk
            for k in range((3,1,2,4,1,3)[i]): plate(M,(X_+s*(.10-.02*k),0,4.02-.24*k),(R_+.42-.05*k,R_+.34-.05*k,.58),(-pi,pi),(.04,1.45) if k==0 else (.08,.6),(a,a2)[k%2],'armU.'+S,ed)
            if i in(0,3,5): [add(M,horn([(X_+s*(.0+.22*k),.0,4.42-.08*k),(X_+s*(.2+.3*k),.05,4.95-.2*k),(X_+s*(.12+.42*k),.1,5.5-.42*k)],.15,0,7,11,.8),ed if k%2 else hn,'armU.'+S) for k in range(1+(i!=0)+(i==3))]
            sleeve(M,(X_,0),(R_+.12,R_+.12),(2.95,2.12),a,'armL.'+S,.08,ed); [runes(M,[(X_+q,-(R_+.16),2.88),(X_+q+.1,-(R_+.17),2.6),(X_+q-.04,-(R_+.15),2.3)],ru,'armL.'+S) for q in(-.14,.14)]
            sleeve(M,(s*.505,0),(.60,.60),(1.0,.12),a,'legL.'+S,.08,ed); i%2==0 and add(M,horn([(s*.505,-.60,1.0),(s*.505,-.88,1.24),(s*.505,-.84,1.62)],.13,0,6,9),ed,'legL.'+S); horns9(M,hk,hn,s)
        if i in(1,2,5): sc_=((.10,.06,.045),(.045,.03,.09),(.03,.04,.06))[(1,2,5).index(i)]; cape9(M,ed,n+'_cape',ru,(2.5,2.3,2.9)[(1,2,5).index(i)],4+i%3,sc_,1.2 if i!=1 else .0,.35)
        if fk=='tusk': [add(M,horn([H(s*.34,-.58,-.36),H(s*.42,-.80,-.30),H(s*.40,-.84,.02)],.085,0,7,10,.8),mat('k9_bone',(.72,.62,.48),.5),'head') for s in(-1,1)]; nose(M,sk,.16)
        elif fk=='beard': mouthfwd(M,.12); [add(M,horn([H(-.42+.12*k,-.58,-.44),H(-.46+.13*k,-.80,-.80),H(-.36+.11*k,-.70,-1.35-.25*sin(k*1.3))],.12,0,6,12,.7),mat('k9_grey',(.46,.42,.42),.7),'head') for k in range(8)]; [add(M,horn([H(s*.10,-.62,.22),H(s*.34,-.78,.28),H(s*.60,-.72,.14)],.07,0,6,9,.7),mat('k9_grey',(.46,.42,.42),.7),'head') for s in(-1,1)]; nose(M,sk,.14)
        elif fk=='mask': plate(M,H(0,.05,-.34),(.74,.72,.42),(-1.0,1.0),(-.9,.75),a,'head',ru,14,8); [add(M,horn([H(s*.62,-.40,-.10),H(s*.80,-.36,.14),H(s*.78,-.10,.42)],.08,0,6,9),ed,'head') for s in(-1,1)]
        elif fk=='jaw': plate(M,H(0,-.02,-.46),(.86,.76,.40),(-1.5,1.5),(-.9,.45),a,'head',ed,14,8); [add(M,horn([H(-.45+.18*k,-.70,-.34),H(-.45+.18*k,-.80,-.20),H(-.45+.18*k,-.74,-.04)],.055,0,6,7,.9),mat('k9_bone',(.72,.62,.48),.5),'head') for k in range(6)]; nose(M,sk,.13)
        elif fk=='fang': [add(M,horn([H(s*.18,-.60,-.24),H(s*.19,-.66,-.36),H(s*.17,-.62,-.52)],.045,0,6,7,.9),mat('k9_bone',(.72,.62,.48),.5),'head') for s in(-1,1)]; [add(M,horn([H(s*.70,.0,.10),H(s*1.05,.08,.32),H(s*1.38,.22,.74)],.16,0,6,10,.7),sk,'head') for s in(-1,1)]; nose(M,sk,.06)
        elif fk=='visor': plate(M,H(0,.0,.42),(.82,.80,.46),(-pi,pi),(-.25,1.5),a,'head',ed,26,8); [add(M,horn([H(s*.10,-.78,.52),H(s*.42,-.80,.36),H(s*.74,-.56,.18)],.07,0,6,9),ed,'head') for s in(-1,1)]; add(M,horn([H(0,-.80,.55),H(0,-.88,.18),H(0,-.76,-.14)],.075,0,6,9),ed,'head')
        weapon9(M,wk,(-(1.0+.5*bk+.01),-.12,2.12),a,ed,ru,hn)
        if wk=='twin': weapon9(M,wk,((1.0+.5*bk+.01),-.12,2.12),a,ed,ru,hn,'armL.L')
    return cast4.make(n,skin=skc,top=tuple(.35*q+.01 for q in skc),pants=(.03,.026,.03),shoe=(.03,.022,.022),hair=None,haircol=(.02,.016,.018),eye=gl,brow=tuple(.25*q for q in skc),extra=lambda M:(x(M),lit9(M,n+'_eyelit',gl,1.6)),bulk=bk,tails=i in(1,2,5))
def weapon9(M,k,p,a,ed,ru,hn,b='armL.R'):   # held upright in front of the fist (arm down: -Y is forward)
    x,y,z=p; wd=mat('k9_haft',(.055,.030,.026),.6); P=lambda u,v,w=0:(x+w,y-u,z+v)   # u: along the fist, v: up
    if k=='axe': M.tube([P(-1.4,0),P(3.4,0)],.09,wd,b,n=7); [M.add([P(2.4,s*.10),P(2.1,s*1.25),P(2.7,s*1.55),P(3.5,s*1.15),P(3.1,s*.10),*[P(q,s*w_,.10) for q,w_ in((2.4,.10),(2.3,.8),(3.1,.10))]],[[0,1,5+1,5],[1,2,3],[1,3,6],[3,4,7],[3,7,6],[5,6,7],[0,5,7,4],[0,4,3,2,1]],(ed if s>0 else a),b) for s in(1,-1)]; M.ball(P(2.75,0),.22,ru,b)
    elif k=='staff': M.tube([P(-2.0,0),P(3.6,0)],.075,wd,b,n=7); M.tube([P(3.6+.42*sin(q),.42*(1-cos(q))-.1) for q in[j*.3 for j in range(18)]],[.10]*17+[.02],a,b,n=6); M.ball(P(3.62,.30),.20,ru,b)
    elif k in('spear','glaive'):
        L=4.6 if k=='spear' else 3.7; M.tube([P(-2.2,0),P(L,0)],.065,wd,b,n=7); add(M,horn([P(L-.2,0),P(L+.7,0),P(L+1.7,0)],.24,0,4,9,.9),ed,b); [M.tube([P(L-.5+.16*j,.10*cos(j)),P(L-.42+.16*j,.10)],.11,ru,b,n=6) for j in range(2)]
        if k=='glaive': add(M,horn([P(3.2,.05),P(4.3,.35),P(5.4,-.10),P(5.9,-.9)],.34,0,4,16,.8),a,b); add(M,horn([P(3.4,.18),P(4.3,.52),P(5.4,.06),P(5.9,-.75)],.09,0,4,14,.9),ru,b)
        else: [add(M,horn([P(L-.1,s*.1),P(L+.35,s*.5),P(L+.95,s*.46)],.10,0,6,9),a,b) for s in(-1,1)]
    elif k=='mace': M.tube([P(-1.0,0),P(2.6,0)],.12,wd,b,n=7); M.ball(P(3.1,0),.62,a,b); [add(M,horn([P(3.1+.5*cos(q)*cos(e),.5*sin(e),.5*sin(q)*cos(e)),P(3.1+.8*cos(q)*cos(e),.8*sin(e),.8*sin(q)*cos(e)),P(3.1+1.12*cos(q)*cos(e),1.12*sin(e),1.12*sin(q)*cos(e))],.16,0,5,6,.9),ed,b) for e in(-.7,.1,.9) for q in[j*1.256+e for j in range(5)]]; M.tube([P(2.35,0),P(2.6,0)],.22,ru,b,n=8)
    elif k=='twin': M.tube([P(-.5,0),P(.5,0)],.08,wd,b,n=6); add(M,horn([P(.5,0),P(1.5,.18),P(2.4,.55),P(3.0,1.15)],.20,0,4,16,.8),ed,b); add(M,horn([P(.6,-.12),P(1.5,.03),P(2.4,.40),P(2.85,.95)],.055,0,4,14,.9),ru,b)
    elif k=='sword': M.tube([P(-.7,0),P(.6,0)],.08,wd,b,n=6); add(M,horn([P(.6,0),P(2.4,0),P(4.4,0)],.24,0,4,14,1),ed,b); M.tube([P(.6,-.5),P(.62,.5)],.09,a,b,n=6); M.tube([P(.8,0,-.05),P(3.4,0,-.03)],.05,ru,b,n=5)
def captain():
    def x(M):
        a=mat('q_steel',(.080,.080,.098),.28,metal=.9); a2=mat('q_steel2',(.034,.034,.044),.42,metal=.8); ed=mat('q_edge',(.42,.40,.44),.24,metal=.95); ru=vein('q_glow',(1,.045,.012),2.4); hn=zblend('q_horn',(.02,.016,.02),(.20,.10,.08),5.3,6.7); sk=mat('Captain_skin',(.26,.10,.09),.55); hr=mat('q_hair',(.03,.022,.024),.5)
        M.box((0,0,3.0),(2.14,1.12,1.98),a2,'torso',.06); cuirass(M,a,a2,ed,ru); belt(M,2.10,a2,ed,2.2); [runes(M,[(s*.22,-1.0,3.62),(s*.46,-1.02,3.3),(s*.24,-1.0,3.0),(s*.40,-.94,2.62)],ru,'torso',.028) for s in(-1,1)]; M.ball((0,-1.02,3.4),.14,ru,'torso',(1,.5,1))
        for k in range(7): q=-1.35+.45*k; plate(M,(sin(q)*.38,-cos(q)*.13,1.64),(1.02,.80,.96+.14*(k%2==0)),(q-.21,q+.21),(-1.2,.5),(a,a2)[k%2],'torso',ed,6,8)
        for S,s in sides:
            X_=s*1.58
            for k in range(4): plate(M,(X_+s*(.14-.02*k),0,4.05-.24*k),(1.16-.06*k,1.02-.05*k,.66),(-pi,pi),(.04,1.45) if k==0 else (.08,.6),(a,a2)[k%2],'armU.'+S,ed)
            add(M,horn([(X_+s*.1,0,4.5),(X_+s*.45,.05,5.1),(X_+s*.35,.15,5.8)],.19,.03,8,14,.8),ed,'armU.'+S); sleeve(M,(X_,0),(.68,.68),(3.0,2.08),a,'armL.'+S,.14,ed); [runes(M,[(X_+q,-.86,2.95),(X_+q+.11,-.88,2.70),(X_+q-.05,-.86,2.46),(X_+q+.07,-.84,2.2)],ru,'armL.'+S,.030) for q in(-.2,.02,.22)]; [runes(M,[(X_+q,-1.02,3.9),(X_+q+.1,-1.0,3.6),(X_+q-.04,-.92,3.3)],ru,'armU.'+S,.03) for q in(-.18,.16)]
            sleeve(M,(s*.505,0),(.61,.61),(1.04,.10),a,'legL.'+S,.10,ed); plate(M,(s*.505,-.26,1.12),(.44,.42,.42),(-1.4,1.4),(-1.2,1.3),a2,'legL.'+S,ed); horns9(M,'small',hn,s); plate(M,H(s*.62,-.14,.0),(.22,.52,.66),((-1.35,.4) if s<0 else (-.4,1.35)),(-1.1,1.0),a,'head',ed,8,8)
        cap=[_shell(2*pi*i/36,pi/2+((.52-1.05*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,.05) for j in range(9) for i in range(36)]; add(M,(cap,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),a2,'head'); add(M,horn([H(0,-.62,.60),H(0,-.3,.98),H(0,.62,.62)],.12,0,7,14,.6),ed,'head'); M.tube([H(sin(q)*.72,-cos(q)*.70,.42-.06*max(0,cos(q))) for q in[i*pi/14-pi/2 for i in range(15)]],.06,ed,'head',n=6); nose(M,sk,.10); M.tube([H(-.12,-.612,.30),H(-.30,-.616,.02),H(-.34,-.614,-.34)],[.018,.024,.005],mat('q_scar',(.52,.26,.22),.7),'head',n=5); mouthfwd(M,.06); [add(M,horn([H(-.30+.12*k,-.58,-.46),H(-.32+.13*k,-.70,-.66),H(-.24+.10*k,-.62,-.92)],.09,0,6,9,.7),hr,'head') for k in range(6)]
        cape9(M,ed,'q_cape',ru,2.9,5,(.010,.009,.012),1.0,.10); weapon9(M,'sword',(-1.58,-.12,2.12),a,ed,ru,hn)
    return cast4.make('Captain',skin=(.26,.10,.09),top=(.03,.03,.036),pants=(.03,.03,.036),shoe=(.03,.03,.034),hair=None,haircol=(.03,.022,.024),eye=(1,.05,.02),brow=(.03,.016,.016),extra=lambda M:(x(M),lit9(M,'q_eyelit',(1,.05,.02),1.6)),bulk=1.14,tails=True)
def messenger():
    def x(M):
        a=mat('g_purple',(.10,.035,.17),.32,metal=.75); a2=mat('g_purple2',(.045,.020,.075),.5,metal=.6); ed=mat('g_edge',(.42,.26,.52),.3,metal=.9); ru=vein('g_glow',(1,.36,.04),2.0); cl=mat('g_cloth',(.050,.034,.060),.95,sheen=.3); hn=zblend('g_horn',(.03,.02,.03),(.36,.24,.22),5.3,6.4); sk=mat('Messenger_skin',(.34,.22,.36),.55); r=random.Random(5)
        M.box((0,-.02,3.05),(2.06,1.08,1.7),a2,'torso',.06); [plate(M,(0,0,3.5-.34*k),(1.06-.04*k,.80,.42),(-1.2,1.2),(-.5,.7),(a,a2)[k%2],'torso',ed) for k in range(4)]; belt(M,2.10,cl,ed,2.08); M.ball((0,-.88,3.36),.11,ru,'torso',(1,.5,1))
        for q,z,w in((0,4.0,.30),(.5,3.82,.26),(1.1,3.66,.20)): M.tube([(sin(p)*(1.0+.2*q),-cos(p)*(.74+.12*q)+.04,z-.10*cos(p)+.05*sin(p*3+q)) for p in[j*pi/14 for j in range(29)]],w,cl,'torso',n=9)
        for S,s in sides:
            X_=s*1.44; sleeve(M,(X_,0),(.55,.55),(2.92,2.25),a,'armL.'+S,.06,ed); plate(M,(X_+s*.05,0,3.98),(.66,.62,.44),(-pi,pi),(.04,1.45),a,'armU.'+S,ed); sleeve(M,(s*.505,0),(.57,.57),(.92,.18),a,'legL.'+S,.06,ed); horns9(M,'nub',hn,s); add(M,horn([H(s*.68,.0,.05),H(s*1.15,.10,.16),H(s*1.62,.28,.42)],.20,0,6,12,.6),sk,'head'); [sheet(M,((s*.05,s*.95,.62,3.9),(s*.0,s*(1.0+.1*k),1.0,1.5-.2*k)),.05,cl,'torso',10) for k in(0,)]
        cap=[_shell(2*pi*i/36,pi/2+((.62-1.0*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,.05) for j in range(9) for i in range(36)]; add(M,(cap,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),cl,'head'); nose(M,sk,.10)
    return cast4.make('Messenger',skin=(.34,.22,.36),top=(.05,.03,.08),pants=(.04,.026,.05),shoe=(.05,.03,.05),hair=None,haircol=(.05,.03,.05),eye=(1,.42,.05),brow=(.10,.05,.11),extra=lambda M:(x(M),lit9(M,'g_eyelit',(1,.42,.05),1.6)),bulk=.86)
# ================================================================ what flies there
class Drakes:   # long bodies, torn wings, a light in the throat. each beats its wings in its own time
    def __init__(s,n=14,name='Drakes'):
        sk=mat('dk_skin',(.040,.022,.028),.5); wb=mat('dk_wing',(.12,.020,.022),.65,emit=.10); gl=vein('dk_glow',(1,.20,.03),2.6); s.n=n; P=[]; F=[]; Mi=[]; base=0
        m=22; k=8; u=np.linspace(0,1,m); y=-2.6+9.4*u; rr=np.interp(u,[0,.04,.10,.16,.24,.38,.55,.75,1],[.04,.20,.34,.22,.30,.52,.34,.14,.02]); a=np.linspace(0,2*pi,k+1)[:-1]
        body=np.array([(cos(q)*r,yy,sin(q)*r*1.05) for yy,r in zip(y,rr) for q in a]); P.append(body); F+=[([j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i],0) for j in range(m-1) for i in range(k)]; base=len(body); s.nb=base
        nu,nv=9,5; s.nu,s.nv=nu,nv   # wing: fingers outward, a scalloped edge behind
        for sd in(0,1): F+=[([base+sd*nu*nv+j*nu+i,base+sd*nu*nv+j*nu+i+1,base+sd*nu*nv+(j+1)*nu+i+1,base+sd*nu*nv+(j+1)*nu+i],1) for j in range(nv-1) for i in range(nu-1)]
        s.y=y; b2=base+2*nu*nv; ex=[]
        for sx in(-1,1): ex.append(((sx*.12,-2.2,.30),(sx*.30,-1.7,.75),(sx*.34,-1.0,1.05)))
        E=[]; 
        for tri in ex: p0,p1,p2=map(np.array,tri); E+=[p0-[.06,0,0],p0+[.06,0,0],p1,p2]
        F+=[([b2+4*i,b2+4*i+1,b2+4*i+2],0) for i in(0,1)]+[([b2+4*i,b2+4*i+2,b2+4*i+3],0) for i in(0,1)]; g0=b2+8; G=[(-.10,-2.52,.0),(.10,-2.52,.0),(0,-2.75,.10),(0,-2.75,-.12),(-.14,-2.05,.22),(.14,-2.05,.22),(0,-2.25,.30)]; F+=[([g0,g0+2,g0+1],2),([g0,g0+1,g0+3],2),([g0+4,g0+5,g0+6],2)]; s.ex=np.array(E+[np.array(q) for q in G]); s.nt=b2+len(s.ex); M=C.Mesh()
        for q in range(n): M.add([(0,0,0)]*s.nt,[f for f,k_ in F if k_==0],sk,'x',True); [M.add([],[[i-s.nt for i in f] for f,k_ in F if k_==j],mx,'x',j==1) for j,mx in((1,wb),(2,gl))]
        s.o=fxo(M,name); s.r=np.random.default_rng(7).random((n,6)); s.body=body
    def one(s,i,t):   # shape in its own space, nose towards -Y
        w=t*(4.6+1.8*s.r[i,0])+i*1.9; fl=sin(w); b=s.body.copy(); u=np.repeat(np.linspace(0,1,len(s.y)),8); b[:,0]+=.55*np.sin(u*5-t*2.6+i)*np.clip(u-.35,0,1)*1.6; b[:,2]+=.30*np.sin(u*4-w*.5)*np.clip(u-.3,0,1)-.10*fl; out=[b]
        for sd in(-1,1):
            g=[]
            for j in range(s.nv):
                v=j/(s.nv-1)
                for k in range(s.nu): x=k/(s.nu-1); a=fl*.62*(1-.25*x)+.12; el=x*4.9; bend=.55*(fl*.5+.2-cos(w)*.35)*x*x; yy=-.9*sin(min(1,x*2.1)*pi*.5)+1.35*x*x+v*(2.35-1.05*x)*(1-.30*abs(sin(x*pi*4))*(v>.7)); g.append((sd*(.35+el*cos(a)),yy-.2,el*sin(a)+bend*1.5-.20*v*sin(pi*x)))
            out.append(np.array(g))
        return np.concatenate([*out,s.ex])
    def set(s,t,P):   # P: list of (x,y,z,yaw,size,roll)
        v=np.full((s.n,s.nt,3),0.); v[:,:,2]=-900
        for i,(x,y,z,yaw,sz,ro) in enumerate(P[:s.n]): q=s.one(i,t)*sz; c,k=cos(ro),sin(ro); q=np.stack([q[:,0]*c+q[:,2]*k,q[:,1],-q[:,0]*k+q[:,2]*c],1); c,k=cos(yaw),sin(yaw); v[i]=np.stack([q[:,0]*c-q[:,1]*k+x,q[:,0]*k+q[:,1]*c+y,q[:,2]+z],1)
        s.o.data.vertices.foreach_set('co',v.ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False
