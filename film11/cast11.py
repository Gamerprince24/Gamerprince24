"""New in Episode 6: the First Angel (the same boy, in the armour he wore before he fell), and four of the Seven who had only been names: Valerion of time, Elyndra of light, Thael of storms, Orion of the void. Seraphiel, Azrael, Malachor and Varkaz are untouched."""
from cast9 import *
from cast6 import _shell
from cast5 import Wings,feather
import cast2,cast4,cast5,bmesh,bpy
from cast2 import _limb
from cast3 import gear
from stage import energy,attr,_v,_noise,_voro,_val,_attr,_rgb,_mixc,_facing
from world4 import _pos,nodesmat
FA_RU=lambda:vein('fa_rune',(1,.52,.10),2.0)
def crackm():   # where his armour will break. k: how far the light has eaten its way out of the emblem on his chest
    def fn(): x,y,z=_attr('ck'); k=_val('k',0.); a=(k-x).step(0,.04); hot=1-((k-x)*6).op('MINIMUM',1.); return a*_val('al',1.),_mixc(hot,_rgb('col',(1,.58,.12)),_rgb('core',(1,.98,.86))),_val('e',3.4)+hot*6
    return energy('fa_crack',fn)
CRK=[]
def cracks(M):   # lightning frozen into metal: runs over breastplate, shoulders, arms, legs and face
    m=mat('crack_tmp',(1,1,1)); r=random.Random(61); o0=V((0,-1.05,3.4))
    def run(p,d,n,st,bone,f,w=.022,lv=0):   # f(x,z) -> y keeps it on the surface
        P=[]; x,z=p
        for i in range(n): P.append((x,f(x,z),z)); d+=r.uniform(-.75,.75); x+=cos(d)*st; z+=sin(d)*st; (lv<2 and i>0 and r.random()<.38) and run((x,z),d+r.choice((-1,1))*r.uniform(.6,1.2),max(3,n-i-1),st*.8,bone,f,w*.7,lv+1)
        i0=len(M.v); M.tube([V(q) for q in P],[w]*(len(P)-1)+[w*.2],m,bone,n=4); k=(len(M.v)-i0)//len(P); CRK.extend((i0+j,min(.95,(V(P[min(j//k,len(P)-1)])-o0).length/4.6)) for j in range(len(M.v)-i0))
    fc=lambda x,z:-.97-.10*(1-min(1,abs(x))**2)*(1 if 2.5<z<3.9 else .5)
    [run((.30*cos(a),3.4+.30*sin(a)),a,7,.16,'torso',fc,.026) for a in[.2+i*2*pi/9 for i in range(9)]]
    for S,s in sides:
        x=s*1.56; [run((x+q,4.25),-1.6+q,5,.20,'armU.'+S,lambda a,z:-1.10) for q in(-.3,.15)]; [run((x+q,2.95),-1.6,6,.15,'armL.'+S,lambda a,z:-.90) for q in(-.25,.05,.3)]
        run((s*.5,1.9),-1.5,5,.18,'legU.'+S,lambda a,z:-.80); [run((s*.5+q,1.0),-1.6,6,.14,'legL.'+S,lambda a,z:-.72) for q in(-.2,.2)]; run((s*.50,HC.z+.10),-1.6+s*.3,4,.11,'head',lambda a,z:-.616,.014,1)
def firstarmor(M):
    w=mat('fa_white',(.93,.91,.87),.24,metal=.18); w2=mat('fa_pearl',(.80,.80,.84),.30,metal=.45); g=mat('fa_gold',(1,.66,.20),.19,metal=.98); g2=mat('fa_gold2',(.72,.44,.13),.30,metal=.95); cl=mat('fa_cape_top',(.94,.92,.88),.8,sheen=.5); ln=mat('fa_lining',(1,.66,.22),.45,metal=.35,sheen=.4); ru=FA_RU(); em=vein('fa_emblem',(1,.60,.14),2.6); pl=mat('fa_plume',(.96,.94,.90),.5,sheen=.4)
    cuirass(M,g,w,g,ru); M.tube([(sin(q)*1.0,-cos(q)*.76+.04,4.02-.05*cos(q)) for q in[i*pi/16 for i in range(33)]],.075,g,'torso',n=8)
    for s in(-1,1):   # golden wings folded over his heart, and between them the star
        [add(M,plume((s*(.16+.13*i),-.93+.04*i,3.28+.07*i),(s*.9,0,.62-.10*i),(0,-1,0),.66+.05*i,.11,.2),g if i%2 else w2,'torso') for i in range(5)]; M.tube([(s*.22,-1.0,3.10),(s*.50,-1.0,2.86),(s*.30,-.98,2.66),(s*.52,-.94,2.42)],.022,ru,'torso',n=5)
        M.tube([(s*.96,-.68,3.94),(s*.66,-.80,3.55),(s*.52,-.80,3.0),(s*.60,-.74,2.30)],.036,g,'torso',n=6)
    M.ball((0,-1.06,3.40),.17,em,'torso',(1,.6,1)); M.tube([(.27*cos(q),-1.05,3.40+.27*sin(q)) for q in[i*pi/12 for i in range(25)]],.030,g,'torso',n=6); [add(M,horn([(cos(q)*.20,-1.07,3.40+sin(q)*.20),(cos(q)*(.50 if i%2==0 else .34),-1.04,3.40+sin(q)*(.50 if i%2==0 else .34))],.055,0,6,5,1),em,'torso') for i,q in enumerate([j*pi/4 for j in range(8)])]
    belt(M,2.12,g2,g,2.18); M.ball((0,-.86,2.12),.15,ru,'torso',(1,.6,1))
    for i in range(7): q=-1.35+.45*i; i!=3 and plate(M,(sin(q)*.38,-cos(q)*.14,1.66),(1.0,.78,1.02+.10*(i%2==0)),(q-.21,q+.21),(-1.2,.55),w if i%2 else w2,'torso',g,6,9)
    sheet(M,((-.34,.34,-.88,2.02),(-.46,.46,-1.28,.22)),.05,cl,'torso',12); [M.tube([(s*.34,-.90,2.0),(s*.46,-1.30,.24)],.03,g,'torso',n=5) for s in(-1,1)]; M.tube([(0,-.93,1.85),(0,-1.10,1.1),(0,-1.28,.45)],.03,ru,'torso',n=5); [M.box((0,-1.0-.10*i,1.55-.36*i),(.20,.04,.05),ru,'torso',0,rot=RX(-.25)) for i in range(3)]
    for S,s in sides:
        x=s*1.53; tw=tailw(S)
        # the cape: white, lined with gold, longer than he is
        P=((s*.0,s*1.26,.72,4.02),(s*.0,s*2.45,2.75,.02)); sheet(M,P,.07,cl,tw,19); sheet(M,((s*.0,s*1.22,.70,3.98),(s*.0,s*2.38,2.66,.05)),.02,ln,tw,19); M.tube([(s*1.26,.76,4.02),(s*1.66,1.48,2.3),(s*2.45,2.80,.05)],.06,g,tw,n=6); [M.tube([(s*(.12+.36*i),.80,3.9),(s*(.16+.52*i),1.66,2.0),(s*(.20+.70*i),2.86,.10)],.020,g,tw,n=4) for i in range(3)]; [add(M,horn([(s*(.45+.62*i),2.36+.12*i,.75+.05*i),(s*(.45+.62*i),2.30+.12*i,1.25),(s*(.45+.62*i),2.05+.12*i,1.6)],.07,0,5,5,1),g,tw) for i in range(3)]
        for i in range(4): plate(M,(x+s*(.12-.02*i),0,4.08-.25*i),(1.10-.06*i,1.04-.05*i,.60),(-pi,pi),(.03,1.45) if i==0 else (.07,.60),(w,g,w2,w)[i],'armU.'+S,g)
        [add(M,plume((x-s*.30+s*.16*i,.16+.10*(i%3),4.58-.05*(i%4)),(s*(.42+.10*i),.55,.55-.10*(i%3)),(0,.2,1),.95+.12*(i%4),.15,.3),pl if i%3 else g,'armU.'+S) for i in range(8)]
        [add(M,horn([(x+s*(.0+.24*i),.0,4.55-.12*i),(x+s*(.34+.34*i),.08,5.20-.24*i),(x+s*(.40+.52*i),.22,5.95-.55*i)],.14,.02,8,14,.75),g,'armU.'+S) for i in range(3)]
        M.ball((x+s*.10,-1.06,4.16),.13,ru,'armU.'+S,(1,.6,1)); [add(M,horn([(x+s*.10+cos(q)*.15,-1.04,4.16+sin(q)*.15),(x+s*.10+cos(q)*(.40 if j%2==0 else .27),-1.02,4.16+sin(q)*(.40 if j%2==0 else .27))],.05,0,5,4,1),g,'armU.'+S) for j,q in enumerate([k*pi/4 for k in range(8)])]
        sleeve(M,(x-s*.02,0),(.68,.68),(3.02,2.10),w,'armL.'+S,.14,g); plate(M,(x-s*.02,-.05,2.66),(.79,.81,.52),(-1.1,1.1),(-.7,.85),g,'armL.'+S,g2); M.tube([(x,-.89,2.94),(x+.10,-.90,2.72),(x-.08,-.90,2.54),(x,-.88,2.28)],.026,ru,'armL.'+S,n=5); add(M,horn([(x+s*.60,.10,2.80),(x+s*.95,.26,3.06),(x+s*1.12,.42,3.50)],.12,0,7,9),g,'armL.'+S)
        plate(M,(s*.52,0,1.86),(.68,.68,.46),(-1.5,1.5),(-.9,.25),w,'legU.'+S,g); sleeve(M,(s*.505,0),(.60,.60),(1.08,.12),w,'legL.'+S,.09,g); M.tube([(s*.505,-.67,.92),(s*.60,-.69,.70),(s*.44,-.69,.50),(s*.505,-.67,.28)],.022,ru,'legL.'+S,n=5); [plate(M,(s*.505,-.20-.18*i,.02),(.59-.07*i,.62-.02*i,.39-.06*i),(-1.6,1.6),(.05,1.4),w if i%2 else g,'legL.'+S) for i in range(3)]; add(M,horn([(s*.60,.10,1.02),(s*1.0,.30,1.22),(s*1.20,.55,1.62)],.13,0,7,9),g,'legL.'+S)
    hl=vein('fa_halo',(1,.58,.13),2.6)   # the ring that is broken in every other episode. here it is whole
    for R_,w_ in((1.18,.050),(1.36,.018)): M.tube([H(sin(q)*R_,.84,.30+cos(q)*R_) for q in[2*pi*i/56 for i in range(57)]],w_,hl,'head',n=7)
    for j in range(16): q=2*pi*j/16; L=(1.95 if j==0 else 1.72 if j%4==0 else 1.58 if j%2==0 else 1.48); add(M,horn([H(sin(q)*1.36,.84,.30+cos(q)*1.36),H(sin(q)*L,.86,.30+cos(q)*L)],.065,0,5,4,1),hl if j%2==0 else g,'head')
    for s in(-1,1): [add(M,horn([H(s*.78,.02+.08*i,.12-.06*i),H(s*(1.02+.05*i),.16+.12*i,.42-.12*i),H(s*(1.14+.10*i),.34+.14*i,.86-.24*i)],.085,0,6,10,.6),g if i%2==0 else pl,'head') for i in range(3)]   # where the headphones will be one day: two small wings
    cracks(M)
def recolour(o,pairs):
    for i,q in enumerate(o.data.materials):
        for a,m in pairs.items():
            if q.name.startswith(a): o.data.materials[i]=m() if callable(m) else m; break
def tint(q,name,col,e=0.,**k):   # a copy of a material in another colour
    m=bpy.data.materials.get(name)
    if m is None: m=q.copy(); m.name=name; I=m.node_tree.nodes['Principled BSDF'].inputs; I['Base Color'].default_value=(*col,1); e and (I['Emission Color'].__setattr__('default_value',(*col,1)),I['Emission Strength'].__setattr__('default_value',e))
    return m
def strip(o,test):   # things he does not own yet
    b=bmesh.new(); b.from_mesh(o.data); N=[m.name for m in o.data.materials]; bmesh.ops.delete(b,geom=[f for f in b.faces if test(N[f.material_index],f.calc_center_median())],context='FACES'); b.to_mesh(o.data); b.free()
def first():   # returns rig, arm-mark material, crack material
    mk=cast2.make; CRK.clear(); cast2.make=lambda *a,extra=None,**k: mk(*a,extra=lambda M:(extra(M),firstarmor(M)),**k)
    try: r,m=cast5.hero()
    finally: cast2.make=mk
    o=r.children[0]; a=np.zeros((len(o.data.vertices),3),np.float32); [a.__setitem__((i,0),u) for i,u in CRK]; attr(o,'ck',a); cm=crackm()
    strip(o,lambda n,c:n.startswith(('gold','book','leather','linen')) or n.startswith('hero_strap') and c.z>1.6)
    M_=lambda n:lambda:bpy.data.materials[n]; iv=lambda:mat('fa_cloth',(.90,.88,.84),.7,sheen=.3)
    recolour(o,{'crack_tmp':cm,'hero_coat':iv,'hero_lining':M_('fa_lining'),'silver':M_('fa_gold'),'hero_vein':M_('fa_rune'),'hp':M_('fa_pearl'),'hero_strap':M_('fa_gold2'),'hero_shirt':M_('fa_pearl'),'glove':M_('fa_white'),'hero_boot':M_('fa_white')})
    for i,q in enumerate(o.data.materials):
        if q.name.startswith('iris'): o.data.materials[i]=tint(q,'fa_iris',(1,.50,.035),.9)
        elif q.name.startswith('ring'): o.data.materials[i]=tint(q,'fa_ring',(1,.74,.22),1.2)
        elif q.name.startswith(('Hero_pants','Hero_top')): o.data.materials[i]=iv()
        elif q.name.startswith('Hero_shoe'): o.data.materials[i]=M_('fa_white')()
    r.name='First'; o.name='FirstBody'; return r,m,cm
# ================================================================ time
def valerion():
    def x(M):
        a=mat('t_steel',(.50,.58,.72),.20,metal=.95); a2=mat('t_navy',(.035,.060,.15),.34,metal=.6); g=mat('t_silver',(.84,.88,.96),.18,metal=.98); cl=mat('t_cloth_top',(.045,.075,.19),.85,sheen=.5); ln=mat('t_lining',(.36,.52,.82),.6,sheen=.3); ru=vein('t_rune',(.40,.70,1),2.6); hm=mat('t_hair',(.78,.83,.94),.42); hd=mat('t_hair2',(.46,.54,.72),.45); sk=mat('Valerion_skin',(.90,.78,.76),.5); k=mat('t_face',(.90,.94,1),.35)
        cuirass(M,a,a2,g,ru)
        # the hour he was born is on his chest, and it runs
        M.cyl((0,-1.00,3.34),.42,.10,g,'torso',axis='Y',n=30); M.cyl((0,-1.055,3.34),.355,.03,k,'torso',axis='Y',n=30); [M.box((sin(q)*.30,-1.08,3.34+cos(q)*.30),(.018,.02,.07),a2,'torso',0,rot=RY(q)) for q in[i*pi/6 for i in range(12)]]; M.box((.05,-1.095,3.42),(.026,.02,.24),ru,'torso',0,rot=RY(.55)); M.box((-.08,-1.095,3.32),(.022,.02,.20),ru,'torso',0,rot=RY(-1.3)); [gear(M,(s*.62,-.92,z),r_,g if i else a,'torso',n=9,t=.07) for s,z,r_,i in((-1,3.62,.20,0),(1,3.02,.24,1),(-1,2.90,.15,1),(1,3.66,.13,0))]
        skirt(M,cl,1.95,1.62,g,20); belt(M,2.12,a2,g,2.16)
        for s in(-1,1): sheet(M,((s*.10,s*.98,-.66,2.1),(s*.50,s*1.62,-.86,.10)),.06,cl,'torso',12); M.tube([(s*.10,-.68,2.1),(s*.50,-.90,.10)],.035,g,'torso',n=5)
        for S,s in sides:
            X_=s*1.53; tw=tailw(S); sheet(M,((s*.0,s*1.18,.62,4.0),(s*.15,s*1.75,1.55,.04)),.07,cl,tw,16); sheet(M,((s*.0,s*1.14,.60,3.95),(s*.15,s*1.70,1.48,.08)),.02,ln,tw,16); M.tube([(s*1.18,.66,4.0),(s*1.40,1.0,2.2),(s*1.75,1.60,.06)],.04,g,tw,n=5)
            if s>0: [plate(M,(X_+.10,0,4.05-.24*i),(1.10-.05*i,1.02-.04*i,.60),(-pi,pi),(.03,1.45) if i==0 else (.07,.60),(a,a2,a)[i],'armU.'+S,g) for i in range(3)]; gear(M,(X_+.34,-.30,4.62),.52,g,'armU.'+S,n=12,t=.11); gear(M,(X_+.02,-.10,4.98),.34,a,'armU.'+S,n=10,t=.10); M.ball((X_+.34,-.44,4.62),.13,ru,'armU.'+S,(1,.6,1))   # one shoulder is a mechanism
            else: plate(M,(X_,0,3.98),(.98,.94,.52),(-pi,pi),(.03,1.45),a2,'armU.'+S,g); [add(M,horn([(X_-.10-.18*i,.05,4.40-.10*i),(X_-.42-.22*i,.10,4.86-.2*i)],.09,0,6,6,.8),g,'armU.'+S) for i in range(3)]
            sleeve(M,(X_,0),(.64,.64),(3.05,2.05),a2,'armL.'+S,.14,g); [M.tube([(X_+cos(q)*.70,sin(q)*.70,z) for q in[j*pi/10 for j in range(21)]],.045,ru if i%2 else g,'armL.'+S,n=6) for i,z in enumerate((2.28,2.48,2.70))]; sleeve(M,(s*.505,0),(.58,.58),(1.02,.12),a,'legL.'+S,.08,g); [plate(M,(s*.505,-.20-.18*i,.02),(.58-.07*i,.62-.02*i,.38-.06*i),(-1.6,1.6),(.05,1.4),g if i%2 else a,'legL.'+S) for i in range(3)]
        for s in(-1,1): M.box((s*.52,.06,4.10),(.50,1.0,.62),cl,'torso',.08,rot=RY(s*.20)); M.tube([(s*.72,-.46,3.9),(s*.84,-.40,4.42),(s*.84,.50,4.46)],.035,g,'torso',n=5)   # a high collar
        cap=[_shell(2*pi*i/36,pi/2+((.50-1.1*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,.055) for j in range(9) for i in range(36)]; add(M,(cap,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),hm,'head')
        for i in range(27): u=-.68+1.36*i/26; w_=.5*sin(i*2.1); add(M,horn([H(u*.98,-.64,.44+.05*w_),H(u*.95+.03*w_,-.66,.74+.06*(i%3)),H(u*.88+.10*w_,.02,1.0+.05*(i%2)),H(u*.90+.12*w_,.76,.62-.07*(i%2)),H(u*.80+.16*w_,1.06,-.02),H(u*.84+.24*w_,1.16+.05*(i%3),-.50-.12*(i%4))],.088,0,6,18,.75),(hm,hd,hm)[i%3],'head')   # combed back, every strand where it should be
        add(M,horn([H(.64,-.40,.50),H(.82,-.58,.05),H(.80,-.62,-.70),H(.70,-.66,-1.40),H(.74,-.70,-1.95)],.13,0,7,18,.55),hm,'head'); M.tube([H(.73+.10*cos(q),-.68+.10*sin(q),-1.30) for q in[i*pi/6 for i in range(13)]],.035,g,'head',n=5)   # one long lock on one side only
        M.tube([H(-.27+.215*cos(q),-.665,.0+.215*sin(q)) for q in[i*pi/12 for i in range(25)]],.022,g,'head',n=6); M.tube([H(-.49,-.66,.0),H(-.66,-.30,-.05),H(-.70,.1,.0)],.014,g,'head',n=4); [M.box(H(-.27+sin(q)*.215,-.675,cos(q)*.215),(.035,.02,.06),g,'head',0,rot=RY(q)) for q in[i*pi/4 for i in range(8)]]   # an eyeglass with teeth like a wheel
        # behind him: a dial without hands. he has them somewhere else
        for R_,w_,m in((1.16,.050,g),(1.02,.016,ru),(1.34,.016,ru)): M.tube([H(sin(q)*R_,.80,.40+cos(q)*R_) for q in[2*pi*i/48 for i in range(49)]],w_,m,'head',n=6)
        for i in range(12): q=i*pi/6; M.box(H(sin(q)*(1.27 if i%3 else 1.34),.80,.40+cos(q)*(1.27 if i%3 else 1.34)),(.06,.05,.20 if i%3 else .36),ru if i%3==0 else g,'head',.01,rot=RY(q))
        ears(M,sk); nose(M,sk,.065); [M.tube([H(s*(.12+.11*j),-.612,.14+.02*sin(j*1.0)) for j in range(4)],[.010,.014,.014,.004],hd,'head',n=5) for s in(-1,1)]
    return make('Valerion',skin=(.90,.78,.76),top=(.035,.060,.15),pants=(.05,.07,.14),shoe=(.2,.24,.34),hair=None,haircol=(.78,.83,.94),eye=(.30,.55,.95),brow=(.44,.50,.66),extra=lambda M:(x(M),lit9(M,'t_eyelit',(.45,.74,1),5.)),bulk=.90,tails=True)
# ================================================================ light
def elyndra():
    def x(M):
        w=mat('e_white',(.97,.95,.93),.22,metal=.15); g=mat('e_rose',(1,.70,.50),.20,metal=.97); cl=mat('e_dress_top',(.95,.92,.90),.75,sheen=.6); c2=mat('e_veil_top',(1,.86,.66),.6,sheen=.6); ru=vein('e_rune',(1,.94,.74),3.0); hm=mat('e_hair',(.97,.90,.72),.40); hd=mat('e_hair2',(.86,.72,.46),.42); sk=mat('Elyndra_skin',(.50,.30,.21),.45); r=random.Random(15)
        M.box((0,-.02,2.92),(1.78,1.02,1.7),cl,'torso',.10)
        for s in(-1,1):   # petals of white metal, closed over each other
            for i in range(5): add(M,plume((s*(.05+.05*i),-.66-.03*i,2.45+.26*i),(s*(.62+.08*i),-.12,.72),(0,-1,0),.78-.03*i,.17,.25),(w,g)[i%2],'torso')
            M.tube([(s*.92,-.40,3.90),(s*.62,-.62,3.64),(s*.22,-.76,3.46),(0,-.80,3.30)],.035,g,'torso',n=6)
        M.ball((0,-.84,3.28),.13,ru,'torso',(.8,.6,1.4)); [M.tube([(0,-.84,3.28),(cos(q)*.34,-.80,3.28+sin(q)*.34)],[.018,.003],ru,'torso',n=4) for q in[i*pi/4+.39 for i in range(8)]]
        skirt(M,cl,2.05,1.75,g,24); skirt(M,c2,1.25,1.45,g,22); [add(M,plume((sin(q)*.98,-cos(q)*.68,2.20),(sin(q)*.72,-cos(q)*.66,-1.0),(sin(q),-cos(q),0),1.20+.25*(i%2==0),.24,.3),w if i%2 else g,'torso') for i,q in enumerate([-2.4+.48*j for j in range(11)])]; M.tube([(sin(q)*1.02,-cos(q)*.66,2.20) for q in[i*pi/14 for i in range(29)]],.06,g,'torso',n=7)
        for S,s in sides:
            X_=s*1.41; tw=tailw(S); [sheet(M,((s*(.0+.55*i),s*(.56+.55*i),.60,3.95),(s*(.2+.95*i),s*(1.0+1.05*i),2.2+.3*i,.04)),.025,(c2,cl)[i],tw,16) for i in(0,1)]
            [add(M,plume((X_-s*.10+s*.13*i,.04-.05*(i%2),4.02-.10*i),(s*(.30+.16*i),.18,.95-.22*i),(0,-.4,1),.78-.05*i,.17,.3),(w,g)[i%2],'armU.'+S) for i in range(5)]; M.ball((X_,-.60,3.72),.10,ru,'armU.'+S); M.tube([(X_+cos(q)*.50,sin(q)*.50,3.30) for q in[j*pi/10 for j in range(21)]],.035,g,'armU.'+S,n=6)
            sleeve(M,(X_,0),(.55,.55),(2.95,2.10),w,'armL.'+S,.10,g); M.tube([(X_,-.66,2.90),(X_+.08,-.67,2.62),(X_-.05,-.66,2.34)],.022,ru,'armL.'+S,n=5); sheet(M,((X_-.45,X_+.45,.36,2.5),(X_-.6,X_+.6,1.35,.75)),.02,c2,'armL.'+S,8); sleeve(M,(s*.505,0),(.56,.56),(.95,.12),w,'legL.'+S,.06,g)
        cap=[_shell(2*pi*i/36,pi/2+((.54-1.1*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,.055) for j in range(9) for i in range(36)]; add(M,(cap,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),hm,'head')
        for i in range(34):   # hair to her knees, in waves
            q=.80+(2*pi-1.6)*i/33; X=sin(q); Y=-cos(q); L=3.9+.4*sin(i*2.3); wv=lambda k:.13*sin(k*2.4+i*.6); add(M,horn([H(X*.22,Y*.2+.10,.84),H(X*.70,Y*.68,.58),H(X*.82+wv(1),Y*.80,-.20),H(X*.90+wv(2),Y*.92+.14,-1.3),H(X*1.02+wv(3),Y*1.02+.34,-2.3),H(X*1.08+wv(4),Y*1.08+.52,-3.2),H(X*1.0+wv(5),Y*1.02+.62,-L)],.14,0,7,24,.45),(hm,hm,hd)[i%3],lambda p:(lambda k:{'head':1-k,'torso':k})(min(1,max(0,(4.3-p.z)/1.1))))
        [add(M,horn([H(s*(.10+.06*k),-.42,.84),H(s*(.38+.08*k),-.76,.56),H(s*(.62+.05*k),-.74,.12),H(s*(.70+.04*k),-.66,-.50),H(s*(.60+.08*k),-.70,-1.2-.4*k)],.12,0,7,18,.55),(hm,hd)[k],'head') for s in(-1,1) for k in(0,1)]
        for i in range(9): q=-1.1+.275*i; L=.62+.55*cos(q)**2; c_=H(sin(q)*1.02,.34,.30+cos(q)*1.02); d=V((sin(q),.10,cos(q))); M.add([c_-d*.16,c_+d*L*.45+V((.075*cos(q),0,-.075*sin(q))),c_+d*L,c_+d*L*.45-V((.075*cos(q),0,-.075*sin(q))),c_+d*L*.4+V((0,-.05,0)),c_+d*L*.4+V((0,.05,0))],[[0,1,4],[1,2,4],[2,3,4],[3,0,4],[1,0,5],[2,1,5],[3,2,5],[0,3,5]],ru if i%2==0 else g,'head')   # a crown of splinters of light that touches nothing
        M.tube([H(sin(q)*.73,-cos(q)*.71,.40-.12*max(0,cos(q))**6) for q in[i*pi/18 for i in range(37)]],.030,g,'head',n=6); M.ball(H(0,-.75,.24),.06,ru,'head',(.7,.6,1.5)); ears(M,sk); nose(M,sk,.055); [M.ball(H(s*.72,-.04,-.34),.06,ru,'head',(.7,.7,1.6)) for s in(-1,1)]; [M.tube([H(s*(.12+.10*j),-.614,.135+.05*sin(j*.8)-.012*j) for j in range(5)],[.010,.016,.018,.020,.004],mat('e_lash',(.05,.03,.02),.7),'head',n=5) for s in(-1,1)]; [M.ball(H(s*(.30+.07*k),-.604,-.20-.05*(k%2)),.016,ru,'head') for s in(-1,1) for k in range(3)]
    return make('Elyndra',skin=(.50,.30,.21),top=(.95,.92,.90),pants=(.90,.84,.78),shoe=(.95,.80,.6),hair=None,haircol=(.97,.90,.72),eye=(.95,.74,.30),brow=(.60,.44,.24),extra=lambda M:(x(M),lit9(M,'e_eyelit',(1,.95,.80),6.)),bulk=.80,tails=True)
# ================================================================ storms
def thael():
    def x(M):
        a=mat('o_slate',(.095,.13,.20),.30,metal=.85); a2=mat('o_steel',(.34,.42,.54),.26,metal=.92); g=mat('o_bright',(.72,.82,.95),.20,metal=.97); fu=mat('o_fur',(.56,.62,.72),.95,sheen=.4); lt=mat('o_hide',(.10,.075,.065),.7); ru=vein('o_rune',(.08,.42,1),3.0); cl=mat('o_cloth_top',(.030,.075,.20),.9,sheen=.3); hm=zblend('o_hair',(.045,.075,.16),(.30,.62,1),5.0,6.9,.18); hd=mat('o_beard',(.060,.090,.18),.6); sk=mat('Thael_skin',(.72,.50,.40),.55); r=random.Random(27)
        M.box((0,0,2.98),(2.28,1.20,2.0),lt,'torso',.07); cuirass(M,a2,a,g,ru)
        for s in(-1,1):   # scales like slate roofs, and a bolt struck into them
            [plate(M,(s*(.22+.44*(i%3)),-.46,3.66-.20*(i//3)-.06*(i%3)),(.27,.50,.24),(-1.0,1.0),(-1.1,.5),(a,a2)[(i+i//3)%2],'torso',None,7,5) for i in range(18)]
        M.tube([(.34,-1.06,3.86),(-.10,-1.12,3.36),(.16,-1.12,3.28),(-.22,-1.04,2.56)],[.07,.06,.055,.01],ru,'torso',n=5); belt(M,2.10,lt,g,2.36); M.ball((0,-.94,2.10),.18,ru,'torso',(1,.5,1))
        for i in range(8): q=-1.4+.40*i; plate(M,(sin(q)*.42,-cos(q)*.16,1.64),(1.06,.84,.96+.16*(i%2)),(q-.20,q+.20),(-1.15,.5),a if i%2 else a2,'torso',g,6,8)
        for i in range(46):   # a cloak cut from a cloud
            q=.5+(2*pi-1.0)*i/45; z=4.05+.10*sin(i*2.3); M.ball((sin(q)*(1.10+.07*(i%3)),-cos(q)*(.78+.06*(i%2)),z),.27+.07*r.random(),fu,'torso',(1,1,.85))
        for S,s in sides:
            X_=s*1.66; tw=tailw(S); [sheet(M,((s*(.0+.42*i),s*(.44+.42*i),.72,3.95),(s*(.05+.60*i),s*(.58+.62*i),1.6+.1*i,.15+.35*r.random())),.08,cl,tw,14) for i in range(3)]
            if s<0:   # the arm he throws with is bare, and the storm is written on it
                for k in range(4): q=k*pi/2+.4; M.tube([(X_+cos(q+.5*sin(j*1.9+k))*.68,sin(q+.5*sin(j*1.9+k))*.68,3.95-.26*j) for j in range(7)],[.035]*6+[.005],ru,_limb(3.0,'armU.'+S,'armL.'+S),n=5)
                [M.tube([(X_+cos(q)*.70,sin(q)*.70,z) for q in[j*pi/10 for j in range(21)]],.07,g,'armL.'+S,n=6) for z in(2.28,2.44)]
            else:
                for i in range(4): plate(M,(X_+.14,0,4.10-.25*i),(1.34-.06*i,1.18-.05*i,.70),(-pi,pi),(.04,1.45) if i==0 else (.08,.60),(a,a2)[i%2],'armU.'+S,g)
                [add(M,horn([(X_+.0+.26*i,.0,4.66-.12*i),(X_+.10+.36*i,.0,5.25-.2*i),(X_+.36+.40*i,.05,5.35-.24*i),(X_+.42+.50*i,.08,6.1-.5*i)],.17,0,6,12,.9),g if i%2 else a2,'armU.'+S) for i in range(3)]; sleeve(M,(X_,0),(.72,.72),(3.05,2.05),a,'armL.'+S,.14,g)
            sleeve(M,(s*.505,0),(.62,.62),(1.10,.10),a,'legL.'+S,.10,g); [M.ball((s*.505+cos(q)*.60,sin(q)*.60,1.14),.17,fu,'legL.'+S) for q in[j*pi/6 for j in range(12)]]; plate(M,(s*.52,0,1.80),(.70,.70,.46),(-1.5,1.5),(-.9,.25),a2,'legU.'+S,g)
        cap=[_shell(2*pi*i/36,pi/2+((.66-1.16*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,.055) for j in range(9) for i in range(36)]; add(M,(cap,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),hd,'head')
        [add(M,horn([H(u*.95,-.60,.66),H(u*1.0+.05*sin(i*3),-.84,.66-.05*(i%2)),H(u*.86+.09*sin(i*2),-.84,.40),H(u*.74+.14*sin(i*2),-.76,.12+.09*(i%3))],.12,0,6,12,.7),hm,'head') for i,u in enumerate([-.66+.165*k for k in range(9)])]; [add(M,horn([H(sin(q)*.60,-cos(q)*.60,.70),H(sin(q)*.86,-cos(q)*.84,.30),H(sin(q)*.84,-cos(q)*.84,-.25),H(sin(q)*1.05,-cos(q)*1.05,-.78-.10*(i%3))],.17,0,6,12,.7),hm,'head') for i,q in enumerate([pi-1.35+.27*k for k in range(11)])]
        for i in range(44):   # it stands up, and it is never still weather up there
            q=i*2.399; R_=.72*math.sqrt((i+.5)/44); X=sin(q)*R_; Y=-cos(q)*R_; L=.85+.55*r.random()+.35*(1-R_); add(M,horn([H(X*.9,Y*.9,.62),H(X*1.25+.10*sin(i),Y*1.2,.62+L*.45),H(X*1.15-.12*sin(i*2),Y*1.15,.62+L*.72),H(X*1.6+.10*sin(i*3),Y*1.55,.62+L*1.15)],.16,0,6,12,.7),hm,'head')
        [add(M,horn([H(s*.66,-.30+.12*i,.30),H(s*.78,-.36+.14*i,-.20),H(s*(.70-.02*i),-.44+.12*i,-.62)],.13,0,6,10,.6),hd,'head') for s in(-1,1) for i in range(3)]; mouthfwd(M,.12); beard(M,hd,.62,.52,9); stache(M,hd,0,.36)
        for s in(-1,1): M.tube([H(s*.80,.10,.52),H(s*1.10,.10,.92),H(s*.96,.10,1.10),H(s*1.34,.10,1.72)],[.085,.07,.06,.008],ru,'head',n=5)   # two bolts for horns
        ears(M,sk); nose(M,sk,.10); [M.tube([H(s*(.10+.11*j),-.612,.15+.035*sin(j*1.1)) for j in range(4)],[.016,.026,.024,.006],hd,'head',n=5) for s in(-1,1)]; M.tube([H(-.44,-.614,.26),H(-.36,-.616,.02),H(-.42,-.614,-.22)],[.014,.016,.003],ru,'head',n=4)
    return make('Thael',skin=(.72,.50,.40),top=(.10,.075,.065),pants=(.05,.07,.12),shoe=(.10,.12,.16),hair=None,haircol=(.045,.075,.16),eye=(.10,.48,1),brow=(.05,.08,.16),extra=lambda M:(x(M),lit9(M,'o_eyelit',(.20,.56,1),6.)),bulk=1.22,tails=True)
# ================================================================ the void
def starm(name='n_void',a=(.006,.004,.014),b=(.055,.014,.11),e=1.):   # cloth you can see stars through
    def fn(): p,(x,y,z)=_pos(True); n=_noise(p,.9,5,1.); s=(1-_voro(p,5.5).step(.02,.10))*_noise(p,2.1,1).step(.45,.60); return _mixc(s,_mixc(n.step(.4,.7),_rgb('a',a),_rgb('b',b)),_rgb('s',(.86,.74,1))),None,(s*3.0+n.step(.55,.8)*.25)*_val('e',e)
    return nodesmat(name,fn,.5)
def orion():
    def x(M):
        a=mat('n_black',(.014,.011,.024),.16,metal=.8); a2=mat('n_plum',(.070,.030,.13),.28,metal=.85); g=mat('n_edge',(.52,.36,.82),.20,metal=.97); st=starm(); ru=vein('n_rune',(.56,.14,1),2.8); sk=mat('Orion_skin',(.50,.43,.62),.45); bk=mat('n_nothing',(0,0,0),1.); r=random.Random(37)
        cuirass(M,a,a2,g,ru); M.cyl((0,-.98,3.36),.30,.06,bk,'torso',axis='Y',n=30); M.tube([(.31*cos(q),-1.02,3.36+.31*sin(q)) for q in[i*pi/14 for i in range(29)]],[.012+.045*max(0,cos(q-2.2)) for q in[i*pi/14 for i in range(29)]],ru,'torso',n=6)   # an eclipse where the heart should be
        [add(M,horn([(s*.20,-.94,2.84),(s*.62,-1.0,2.98),(s*.98,-.78,3.46)],.11,0,6,10,.7),(a,g)[j],'torso') for s in(-1,1) for j in(0,)]; skirt(M,st,1.95,1.50,g,20); belt(M,2.12,a,g,2.14)
        for i in range(7): q=-1.35+.45*i; add(M,horn([(sin(q)*1.02,-cos(q)*.72,2.12),(sin(q)*1.36,-cos(q)*1.0,1.50),(sin(q)*1.24,-cos(q)*.92,.72-.25*(i%2))],.24,0,6,10,.5),(a,a2)[i%2],'torso')
        for S,s in sides:
            X_=s*1.55; tw=tailw(S); [sheet(M,((s*(.0+.60*i),s*(.62+.60*i),.66,4.0),(s*(.0+1.0*i),s*(.95+1.05*i),2.2+.2*i,.03+.3*r.random())),.06,st,tw,16) for i in(0,1)]
            if s<0:   # one shoulder wears the moon
                plate(M,(X_,0,4.02),(1.08,1.02,.60),(-pi,pi),(.03,1.45),a,'armU.'+S,g); add(M,horn([(X_+.55*cos(q)-.25,-.15,4.55+.95*sin(q)) for q in[-.9+.42*i for i in range(9)]],.02,0,8,26,1),g,'armU.'+S); M.tube([(X_-.30+.98*cos(q),-.12,4.62+.98*sin(q)) for q in[pi*.55+i*pi*1.1/20 for i in range(21)]],[.02+.15*sin(pi*i/20) for i in range(21)],g,'armU.'+S,n=8)
            else: [plate(M,(X_+.10,0,4.05-.24*i),(1.08-.05*i,1.0-.04*i,.58),(-pi,pi),(.03,1.45) if i==0 else (.07,.60),(a,a2,a)[i],'armU.'+S,g) for i in range(3)]; [add(M,horn([(X_+.0+.22*i,.0,4.50-.1*i),(X_+.35+.30*i,.1,4.95-.22*i)],.13,0,4,4,1),ru if i==1 else a2,'armU.'+S) for i in range(3)]
            sleeve(M,(X_,0),(.65,.65),(3.05,2.05),a,'armL.'+S,.16,g); [M.tube([(X_+q,-.80,2.95),(X_-q*.4,-.82,2.62),(X_+q*.7,-.80,2.30)],.022,ru,'armL.'+S,n=5) for q in(-.2,.2)]; sleeve(M,(s*.505,0),(.58,.58),(1.05,.10),a,'legL.'+S,.09,g); add(M,horn([(s*.50,-.56,1.05),(s*.52,-.74,1.35),(s*.54,-.66,1.80)],.16,0,5,7,.7),a2,'legL.'+S)
        # long straight hair with the night in it, and nothing under his eyes but a mask
        cap=[_shell(2*pi*i/36,pi/2+((.70-1.29*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,.055) for j in range(9) for i in range(36)]; add(M,(cap,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),st,'head')
        for i in range(36): q=.95+(2*pi-1.9)*i/35; X=sin(q); Y=-cos(q); L=3.2+.5*sin(i*1.9); add(M,horn([H(X*.22,Y*.2+.10,.84),H(X*.70,Y*.68,.60),H(X*.80,Y*.78,-.10),H(X*.90,Y*.90+.14,-1.3),H(X*1.0,Y*1.0+.36,-2.3),H(X*1.05+.1*sin(i*3),Y*1.02+.55,-L)],.13,0,6,18,.42),st,lambda p:(lambda k:{'head':1-k,'torso':k})(min(1,max(0,(4.3-p.z)/1.1))))
        [add(M,horn([H(s*.12,-.44,.84),H(s*.42,-.78,.52),H(s*.66,-.74,.0),H(s*.70,-.66,-.8),H(s*.62,-.66,-1.6)],.13,0,7,18,.55),st,'head') for s in(-1,1)]; add(M,horn([H(.02,-.44,.84),H(-.22,-.82,.50),H(-.36,-.80,.02),H(-.40,-.74,-.30)],.10,0,7,14,.55),st,'head')
        pl_=[H(x_,y_,z_) for x_,y_,z_ in((-.62,-.60,-.20),(-.30,-.70,-.16),(0,-.76,-.06),(.30,-.70,-.16),(.62,-.60,-.20),(.56,-.60,-.52),(.28,-.70,-.66),(0,-.74,-.72),(-.28,-.70,-.66),(-.56,-.60,-.52))]; M.add(pl_+[H(0,-.80,-.38)],[[i,(i+1)%10,10] for i in range(10)]+[[(i+1)%10,i,10] for i in range(10)],a2,'head'); M.tube(pl_+[pl_[0]],.020,g,'head',n=5); M.tube([H(0,-.79,-.10),H(0,-.84,-.38),H(0,-.77,-.70)],.018,ru,'head',n=5)
        for R0,d_ in((1.06,0),): vs=[H(sin(q)*R0,.86,.42+cos(q)*R0) for q in[2*pi*i/40 for i in range(40)]]; M.add([H(0,.90,.42)]+vs,[[0,1+i,1+(i+1)%40] for i in range(40)]+[[0,1+(i+1)%40,1+i] for i in range(40)],bk,'head')   # he carries an eclipse behind him
        M.tube([H(sin(q)*1.10,.84,.42+cos(q)*1.10) for q in[2*pi*i/48 for i in range(49)]],[.022+.060*max(0,cos(2*pi*i/48-.7))**2 for i in range(49)],ru,'head',n=6); [M.add([c_+d*.0,c_+d*.32+e*.07,c_+d*(.55+.3*(i%3)),c_+d*.32-e*.07],[[0,1,2,3],[3,2,1,0]],g if i%2 else a2,'head') for i in range(11) for q in[.25+2*pi*i/11] for d in[V((sin(q),0,cos(q)))] for e in[V((cos(q),0,-sin(q)))] for c_ in[H(sin(q)*1.28,.84,.42+cos(q)*1.28)]]
        ears(M,sk); [M.tube([H(s*(.12+.11*j),-.612,.14+.02*sin(j)) for j in range(4)],[.010,.016,.014,.004],a,'head',n=5) for s in(-1,1)]
    return make('Orion',skin=(.50,.43,.62),top=(.014,.011,.024),pants=(.02,.015,.035),shoe=(.02,.015,.03),hair=None,haircol=(.03,.02,.06),eye=(.56,.18,1),brow=(.04,.03,.08),extra=lambda M:(x(M),lit9(M,'n_eyelit',(.66,.30,1),6.)),bulk=.98,tails=True)
# ================================================================ wings, each pair somebody's own
class Hands(Wings): ROWS=((11,0.,1.06,.17),(9,-.10,.70,.15),(8,-.20,.44,.14))   # hands of clocks
class Blades(Wings): ROWS=((8,0.,1.12,.30),(7,-.12,.72,.26))   # blades of light that hang where wings would be
class Shard(Wings): ROWS=((8,0.,1.10,.62),(7,-.12,.70,.52),(5,-.2,.4,.4))   # pieces of a broken night
