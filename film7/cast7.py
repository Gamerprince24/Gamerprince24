"""The people of ONE MORE NIGHT TOGETHER. Niko is the channel's permanent hero (cast2.hero: same skull, face, eyes, hair, headphones) in his New Year clothes; Mira, Theo, Lio, all four at eight years old, and the people of Everlight are new.
People are blocks; hair, cloth and props are not."""
from cast4 import *
import cast2
from cast2 import _limb,_shell
from stage import V,Matrix,mat
import stage
JK=lambda n,c,s=.5,r=.7: mat(n+'_top',c,r,sheen=s)
def ring(M,x,y,z,a,b,r,m,w,n=6,wob=0.): M.tube([(x+(cos(q)*a if abs(cos(q)*a)<a else 0),y+sin(q)*b,z+wob*sin(q*3)) for q in[i*pi/12 for i in range(25)]],r,m,w,n=n)
def sq(M,x,y,z,a,b,r,m,w,n=6,wob=0.,k=0):   # a ring round a square limb
    f=lambda q:max(-1,min(1,1.30*q)); M.tube([(x+f(cos(q))*a,y+f(sin(q))*b,z+wob*sin(q*2+k)) for q in[i*pi/16 for i in range(33)]],r,m,w,n=n)
def folds(M,m,arms_=True,legs_=False):   # cloth that has been worn: ridges where it bends
    for S,s in sides:
        if arms_: [sq(M,s*1.51,0,z,.50,.50,.040+.012*(i%2),m,'armU.'+S if z>3.05 else 'armL.'+S,5,.07,i*1.9) for i,z in enumerate((3.42,3.22,2.92,2.78))]
        if legs_: [sq(M,s*.505,0,z,.485,.485,.034,m,'legU.'+S if z>1.05 else 'legL.'+S,5,.06,i*2.1) for i,z in enumerate((1.36,1.14,.90,.56,.46))]
def sneaks(M,acc):
    w=mat('sn_white',(.90,.91,.94),.45); l=mat('sn_lace',(.98,.98,1),.7)
    for S,s in sides:
        x=s*.505; b='legL.'+S; M.box((x,-.10,.30),(1.03,1.20,.36),w,b,.12); M.box((x,-.50,.22),(1.05,.46,.30),w,b,.12); M.box((x,.0,.46),(.92,.96,.14),acc,b,.05); [M.box((x,-.30-.10*i,.50-.05*i),(.46,.05,.045),l,b,.01) for i in range(4)]; [M.box((x+q*.515,-.08+.16*i,.27),(.03,.09,.24),acc,b,.01,rot=RX(.45)) for q in(-1,1) for i in range(3)]; M.box((x,-.08,.095),(1.09,1.26,.07),acc,b,.02)
def front(M,m,w=.62,y=-.03,d=1.16,z=3.02,h=2.06): [M.box((s*(1.02-w/2),y,z),(w,d,h),m,'torso',.07) for s in(-1,1)]
def back(M,m): M.box((0,.50,3.02),(1.9,.14,2.06),m,'torso',.05)
def pack(M,m,m2,b,sc=1.):
    M.box((0,.90,3.05),(1.35*sc,.62,1.62*sc),m,'torso',.18); M.box((0,1.22,2.75),(1.02*sc,.26,.80*sc),m2,'torso',.10); M.box((0,.92,3.90*sc+.0),(1.20*sc,.60,.22),m2,'torso',.08); M.box((0,1.37,2.98),(.26,.05,.10),b,'torso',.02); [M.tube([(s*.58,.60,3.95),(s*.60,.05,4.09),(s*.66,-.62,3.88),(s*.72,-.68,3.3),(s*.86,-.66,2.75),(s*1.06,-.45,2.45)],.085,m2,'torso',n=6,flat=.5) for s in(-1,1)]; [M.box((s*.63,-.68,3.42),(.24,.05,.14),b,'torso',.02) for s in(-1,1)]
def crew(M,m,r=.10): M.tube([(sin(q)*.46,-cos(q)*.40+.0,4.0-.05*cos(q)) for q in[i*pi/14 for i in range(29)]],r,m,'torso',n=8)
def cap(M,m,front_=.52,drop=1.0,off=.06): c=[_shell(2*pi*i/36,pi/2+((front_-drop*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,off) for j in range(9) for i in range(36)]; add(M,(c,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),m,'head')
def lashes(M,m,k=1.): [M.tube([H(s*(.12+.10*j),-.614,.135+.05*sin(j*.8)-.012*j) for j in range(5)],[.010*k,.016*k,.018*k,.020*k,.004],m,'head',n=5) for s in(-1,1)]
def lid(M,m): [M.tube([H(s*(.11+.11*j),-.612,.13+.03*sin(j*1.0)) for j in range(4)],[.012,.015,.013,.004],m,'head',n=5) for s in(-1,1)]
def knit(M,m,w=.9,z0=2.15,z1=3.85,y=-.555): [M.tube([(-w/2+w*i/8,y-.015*(i%2),z0+(z1-z0)*j/9+.03*(i%2)) for i in range(9)],.030,m,'torso',n=5) for j in range(10)]
def two_back(S,x):   # weight of a loose end: hangs from the neck, swings on the tail bones
    return lambda p:(lambda a,b:{'torso':1-a,'tail.'+S:a*(1-b),'tip.'+S:a*b})(min(1,max(0,(3.6-p.z)/1.4)),min(1,max(0,(1.9-p.z)/.8)))
# ---------------------------------------------------------------- the hero
def headN(M):   # exactly the head he always has
    hp=mat('hp',(.012,.012,.016),.25); sv=mat('silver',(.72,.7,.8),.28,metal=.6); bl=mat('n_blue',(.05,.16,.52),.6); rt=mat('hero_undercut',(.012,.011,.016),.6)
    for s in(-1,1): M.cyl(H(s*.72,0,-.1),.36,.2,hp,'head',axis='X',n=28); M.cyl(H(s*.85,0,-.1),.3,.1,hp,'head',axis='X',n=28); M.tube([H(s*.87,cos(a)*.3,-.1+sin(a)*.3) for a in[i*pi/14 for i in range(29)]],.024,bl,'head',n=6); cross(M,H(s*.92,0,-.1),.34,sv,'head','X')
    M.tube([H(cos(a)*.78,0,-.05+sin(a)*.88) for a in[i*pi/16 for i in range(17)]],.055,hp,'head')
    for i in range(26): a=1.1+(2*pi-2.2)*i/25; M.tube([_shell(a,.15,.05),_shell(a,-.25,.08),_shell(a,-.62,.05)],[.12,.12,.02],rt,'head',n=6,flat=.5)
    M.tube([H(.2,-.42,.78),H(.36,-.78,.5),H(.46,-.80,.22),H(.55,-.72,.02)],[.1,.13,.09,.01],rt,'head',n=7,flat=.5); [M.box(H(-.47,-.74,.2+.1*i),(.24,.04,.045),sv,'head',.01,rot=RY(.5)) for i in range(2)]
N_=dict(skin=(.86,.62,.56),hair='messy',haircol=(.62,.64,.72),eye=(.02,.34,.42),brow=(.10,.10,.13),sleepy=1)
def niko():
    def x(M):
        j=JK('n_bomber',(.020,.040,.125),.7,.48); rib=mat('n_rib_top',(.012,.024,.075),.9); w=mat('n_tee',(.86,.87,.90),.85); sv=mat('silver',(.72,.7,.8),.28,metal=.6); sc=mat('n_scarf_top',(.045,.085,.30),.9,sheen=.4); bl=mat('n_blue',(.05,.16,.52),.6)
        headN(M); M.box((0,-.5,3.0),(.9,.12,2.0),w,'torso',.04); [M.tube([(-.30+.12*i,-.57,2.3+.22*(i%3)),(-.12+.10*i,-.575,2.55+.2*(i%3))],.018,w,'torso',n=4) for i in range(5)]; front(M,j,.70); back(M,j)
        for s in(-1,1):
            M.box((s*.335,-.625,3.05),(.05,.04,1.95),sv,'torso',.01); [M.box((s*.30,-.63,2.2+.10*i),(.055,.03,.035),sv,'torso',0) for i in range(18)]; M.box((s*.70,-.62,2.62),(.05,.04,.52),rib,'torso',.01,rot=RY(-s*.35)); M.tube([(s*1.0,-.62,3.95),(s*.98,-.63,3.0),(s*.96,-.62,2.2)],.022,rib,'torso',n=5); M.tube([(s*.42,-.61,3.35),(s*.70,-.635,3.28),(s*.98,-.61,3.36)],.030,j,'torso',n=5); M.tube([(s*.42,-.61,2.45),(s*.66,-.64,2.38),(s*.98,-.61,2.50)],.034,j,'torso',n=5)
        M.box((0,0,2.10),(2.12,1.20,.26),rib,'torso',.08); [M.box((-1.0+.155*i,-.61,2.10),(.05,.03,.22),j,'torso',.01) for i in range(14) if abs(-1.0+.155*i)>.32]
        for S,s in sides:
            x_=s*1.51; M.box((x_,0,3.60),(1.12,1.12,.80),j,'armU.'+S,.14); M.box((x_,0,2.84),(1.09,1.09,.42),j,'armL.'+S,.12); M.box((x_,0,2.55),(1.06,1.06,.24),rib,'armL.'+S,.06); M.tube([(x_+s*.0,-.565,3.95),(x_,-.57,3.2)],.018,rib,'armU.'+S,n=4)
        folds(M,j); M.box((-1.56,-.12,3.62),(.06,.46,.05),sv,'armU.R',.01); M.box((1.51,0,2.33),(1.05,1.05,.10),sv,'armL.L',.03); M.cyl((2.05,0,2.33),.19,.07,sv,'armL.L',axis='X',n=20); M.cyl((2.09,0,2.33),.15,.03,mat('n_dial',(.04,.06,.12),.2),'armL.L',axis='X',n=20)
        belt(M,2.02,mat('n_belt',(.02,.02,.025),.5),sv,2.0); folds(M,mat('Hero_pants',(.022,.023,.028),.8),False,True); sneaks(M,bl)
        cast2.scarf(M,sc,.22); M.tube([(sin(a)*.82,-cos(a)*.66+.02,3.84-.14*cos(a)) for a in[i*2*pi/28 for i in range(29)]],.18,sc,'torso',n=10); sheet(M,((.16,.62,-.80,3.75),(.22,.74,-.86,2.42)),.09,sc,'torso',9); [M.box((.27+.10*i,-.82,2.36),(.055,.06,.20),sc,'torso',.02) for i in range(5)]; [M.box((.47,-.905,z),(.50,.02,.05),mat('n_scarf_l',(.55,.66,.90),.9),'torso',0) for z in(2.62,2.74)]
        sheet(M,((-.62,-.12,.80,3.92),(-.86,-.26,1.22,1.55)),.08,sc,two_back('R',-1),12); [M.box((-.80+.13*i,1.24,1.48),(.06,.07,.22),sc,'tip.R',.02) for i in range(5)]
    return make('Hero',top=(.020,.040,.125),pants=(.022,.023,.028),shoe=(.90,.91,.94),extra=x,tails=True,**N_)
def kid_niko():
    def x(M):
        h=JK('kn_hood',(.06,.22,.62),.5); w=mat('n_tee',(.86,.87,.90),.85); c=mat('sn_lace',(.98,.98,1),.7); headN(M); front(M,h,.78); M.box((0,-.50,3.0),(.6,.1,2.0),w,'torso',.03); M.box((0,0,2.12),(2.08,1.18,.22),h,'torso',.06); M.box((0,.60,3.75),(1.35,.36,.72),h,'torso',.15); M.tube([(sin(a)*.76,-cos(a)*.52+.04,4.04-.12*cos(a)) for a in[i*2*pi/28 for i in range(29)]],.15,h,'torso',n=9); [M.tube([(s*.36,-.62,3.85),(s*.38,-.66,3.3)],.030,c,'torso',n=6) for s in(-1,1)]; folds(M,h)
        for S,s in sides: M.box((s*.505,0,.80),(1.0,1.0,.60),mat('Hero_skin',(.86,.62,.56),.5),'legL.'+S,.06)
        sneaks(M,mat('n_blue',(.05,.16,.52),.6)); [M.box((s*.505,-.05,.32),(1.06,1.22,.30),mat('kn_shoe',(.08,.24,.66),.5),'legL.'+S,.12) for S,s in sides]
    return make('KidNiko',top=(.06,.22,.62),pants=(.05,.055,.09),shoe=(.08,.24,.66),extra=x,**N_)
# ---------------------------------------------------------------- Mira
MS=(.93,.70,.58)
def headM(M,kid=0):
    hm=mat('m_hair',(.225,.095,.036),.5); hl=mat('m_hair_l',(.34,.155,.060),.5); sk=mat('Mira_skin',MS,.5); cap(M,hm,.54,1.05); L=-.98 if not kid else -.62
    for k in range(2):   # layers down to the shoulders, the ends turned in
        for i in range(24):
            q=1.02+(2*pi-2.04)*(i+.5*k)/23.5; X_=sin(q); Y_=-cos(q); e=L*(1-.30*k)+.07*sin(i*2.3); add(M,horn([H(X_*.24,Y_*.2+.10,.84),H(X_*.72,Y_*.72,.56),H(X_*(.84+.06*k),Y_*(.84+.06*k),-.10),H(X_*(.90+.08*k),Y_*(.88+.08*k)+.04,e*.62),H(X_*.76,Y_*.76+.02,e)],.150,.02,7,15,.55),(hm,hl,hm,hm)[(i+k)%4],lambda p:(lambda a:{'head':1-a,'torso':a})(min(.55,max(0,(4.0-p.z)/1.2))))
    for i in range(6): a=.30-.155*i; add(M,horn([H(.24,-.36,.82),H(.10-.13*i,-.80+.02*i,.62),H(-.02-.145*i,-.80+.03*i,.36-.030*i),H(-.12-.115*i,-.74+.03*i,.20-.085*i)],.115,0,7,14,.6),(hm,hl)[i%2],'head')   # small fringe swept to one side
    [add(M,horn([H(.26,-.38,.82),H(.50+.05*i,-.76,.60),H(.70+.03*i,-.68,.20),H(.72,-.62,-.25-.12*i)],.110,0,7,14,.6),(hl,hm)[i],'head') for i in(0,1)]
    ears(M,sk); nose(M,sk,.065); blush(M,(.96,.46,.40)); lashes(M,mat('m_lash',(.05,.022,.012),.7)); [M.ball(H(s*.70,-.10,-.26),.062,gold(),'head') for s in(-1,1)]; M.flat([(x_*.095,HC.z-.33+.010*(1-x_*x_)) for x_ in(-1,-.5,0,.5,1)]+[(.05,HC.z-.348),(-.05,HC.z-.348)],-HY-.0035,mat('mi_lip',(.80,.34,.34),.6),'head')
    if kid: [(add(M,horn([H(-.62,-.38,.46),H(-.62+q*.22,-.46,.64),H(-.62+q*.26,-.46,.34)],.09,.02,6,8,.5),mat('m_bow',(.80,.06,.09),.6),'head')) for q in(-1,1)]; M.ball(H(-.62,-.44,.47),.07,mat('m_bow',(.8,.06,.09),.6),'head')
M_=dict(skin=MS,hair=None,haircol=(.225,.095,.036),eye=(.20,.085,.030),brow=(.12,.05,.02))
def mira():
    def x(M):
        c=JK('m_coat',(.30,.022,.040),.7); cr=mat('m_knit_top',(.88,.80,.66),.95,sheen=.4); lt=mat('m_bag',(.26,.125,.050),.55); lt2=mat('m_bag2',(.36,.19,.08),.6); headM(M); front(M,c,.72); back(M,c); M.box((0,-.50,3.0),(.95,.12,2.0),cr,'torso',.04); knit(M,cr); crew(M,cr,.17); skirt(M,c,1.42,1.36,JK('m_coat_d',(.20,.014,.028)),16); M.box((0,-.86,1.55),(.10,.30,1.3),mat('m_dark',(.10,.010,.018),.9),'torso',.03)
        for s in(-1,1): M.box((s*.46,-.665,3.40),(.34,.07,1.10),c,'torso',.04,rot=RY(s*.20)); M.box((s*.44,-.70,3.80),(.44,.07,.34),c,'torso',.04,rot=RY(s*.42)); M.box((s*.72,.0,4.02),(.40,1.1,.16),c,'torso',.07,rot=RY(-s*.25)); [M.cyl((s*.48,-.655,2.95-.36*i),.065,.05,gold(),'torso',axis='Y',n=12) for i in range(3)]; M.box((s*.80,-.72,1.72),(.44,.10,.16),c,'torso',.04)
        for S,s in sides: x_=s*1.51; M.box((x_,0,3.55),(1.10,1.10,.90),c,'armU.'+S,.13); M.box((x_,0,2.72),(1.08,1.08,.56),c,'armL.'+S,.10); M.box((x_,0,2.44),(1.12,1.12,.16),JK('m_coat_d',(.20,.014,.028)),'armL.'+S,.05); M.box((x_,0,2.33),(1.02,1.02,.14),cr,'armL.'+S,.05)
        folds(M,c); w=mat('m_boot',(.88,.86,.84),.5)
        for S,s in sides: x_=s*.505; M.box((x_,-.03,.56),(1.05,1.08,.62),w,'legL.'+S,.12); M.box((x_,-.12,.28),(1.05,1.22,.34),w,'legL.'+S,.12); M.box((x_,-.03,.90),(1.10,1.13,.14),cr,'legL.'+S,.06); [M.box((x_,-.60-.02*(i<1),.40+.14*i),(.50,.04,.04),mat('m_lace',(.62,.56,.50),.7),'legL.'+S,.01) for i in range(4)]; M.box((x_,-.08,.08),(1.09,1.26,.12),mat('m_sole',(.42,.26,.14),.7),'legL.'+S,.03)
        M.box((-1.10,-.16,1.92),(.46,.92,.66),lt,'torso',.10); M.box((-1.34,-.16,2.05),(.06,.86,.40),lt2,'torso',.03); M.ball((-1.39,-.16,1.90),.055,gold(),'torso'); M.tube([(-1.0,-.45,2.15),(-.5,-.70,2.8),(.62,-.72,3.85),(.80,-.10,4.12),(.55,.62,3.85),(-.55,.66,2.7),(-1.0,.2,2.1)],.055,lt,'torso',n=6,flat=.5)
        M.tube([(-.62,.30,4.05),(-.66,-.42,3.98),(-.34,-.76,3.25),(-.22,-.84,2.92)],.030,mat('m_strap',(.05,.035,.03),.6),'torso',n=5); M.tube([(.62,.30,4.05),(.66,-.42,3.98),(.34,-.76,3.25),(.22,-.84,2.92)],.030,mat('m_strap',(.05,.035,.03),.6),'torso',n=5)
    return make('Mira',top=(.30,.022,.040),pants=(.085,.042,.024),shoe=(.88,.86,.84),extra=x,bulk=.92,**M_)
def kid_mira():
    def x(M):
        c=JK('km_card',(.90,.83,.68),.6,.9); r=mat('km_skirt_top',(.74,.045,.055),.85); headM(M,1); front(M,c,.80); back(M,c); knit(M,c,.5); M.box((0,-.50,3.0),(.7,.1,2.0),mat('n_tee',(.86,.87,.90),.85),'torso',.03); [M.ball((.26,-.64,3.6-.36*i),.06,mat('km_btn',(.74,.045,.055),.4),'torso') for i in range(5)]; skirt(M,r,1.12,1.50,mat('km_hem',(.90,.83,.68),.9),16); crew(M,c,.12); folds(M,c)
        for S,s in sides: M.box((s*.505,0,.62),(1.01,1.01,.5),mat('sn_lace',(.98,.98,1),.7),'legL.'+S,.05); M.box((s*.505,-.10,.26),(1.04,1.2,.36),mat('k_brown',(.24,.105,.045),.5),'legL.'+S,.12); M.box((s*.505,-.30,.52),(1.03,.14,.10),mat('k_brown',(.24,.105,.045),.5),'legL.'+S,.03)
    return make('KidMira',top=(.90,.83,.68),pants=MS,shoe=(.24,.105,.045),extra=x,bulk=.92,**M_)
# ---------------------------------------------------------------- Theo
TS_=(.80,.53,.37)
def headT(M,kid=0):
    hm=mat('t_hair',(.060,.026,.012),.55); hl=mat('t_hair_l',(.115,.052,.024),.55); sk=mat('Theo_skin',TS_,.5); cap(M,hm,.50,.86); r=random.Random(12)
    for i in range(58):   # nobody has ever combed this
        q=r.uniform(-pi,pi); e=r.uniform(.42,1.45) if abs(q)<1.2 else r.uniform(-.05,1.4); a=_shell(q,e,.02); o=(a-HC).normalized(); d=(o+V((r.uniform(-.75,.75),r.uniform(-.55,.55),r.uniform(.0,.75)))).normalized(); L=r.uniform(.26,.46); add(M,horn([a-o*.08,a+o*.10+d*L*.45,a+d*L+V((0,0,-.05))],.135,0,6,9,.65),(hm,hl,hm)[i%3],'head')
    for k in(0,1):
        for i in range(17): q=1.05+(2*pi-2.1)*(i+.5*k)/16.5; X_=sin(q); Y_=-cos(q); e=(-.05,-.40)[k]+.10*sin(i*2.7); t_=.16*(-1)**i; add(M,horn([H(X_*.55,Y_*.55,.60-.2*k),H(X_*.80,Y_*.80,.34-.22*k),H(X_*.86+Y_*t_,Y_*.86-X_*t_,e+.10),H(X_*.98+Y_*t_*1.6,Y_*.98-X_*t_*1.6,e-.04)],.150,0,6,10,.6),(hm,hl,hm)[i%3],'head')
    [add(M,horn([H(-.44+.20*i,-.44,.74),H(-.46+.21*i,-.80,.56),H(-.38+.20*i+.10*(-1)**i,-.78,.24+.07*(i%2))],.120,0,6,10,.6),(hm,hl)[i%2],'head') for i in range(5)]
    ears(M,sk); nose(M,sk,.095); lid(M,hm); bw=mat('t_brow',(.045,.020,.010),.8)
    for s in(-1,1): b=M.tube([H(s*.09,-.63,.235),H(s*.26,-.645,.285),H(s*.47,-.63,.235)],[.040,.052,.018],bw,'head',n=7); cx=s*.27; M.key('angry',b,lambda p,s=s,cx=cx:(p.x-s*.03,p.y,p.z-.07+(p.x-cx)*s*.42)); M.key('sad',b,lambda p,s=s,cx=cx:(p.x,p.y,p.z+.04-(p.x-cx)*s*.42)); M.key('wide',b,lambda p:(p.x,p.y,p.z+.12))
    [M.ball(H(s*q,-.603,z),.016,mat('t_freckle',(.50,.27,.17),.8),'head') for s in(-1,1) for q,z in((.34,-.19),(.44,-.22),(.40,-.28))]
T_=dict(skin=TS_,hair=None,haircol=(.060,.026,.012),eye=(.42,.30,.055),brow=(.045,.020,.010))
def theo():
    def x(M):
        h=mat('t_hood_top',(.80,.46,.045),.9,sheen=.3); v=JK('t_varsity',(.020,.105,.055),.5); cr=mat('t_cream',(.86,.80,.66),.8); ch=mat('Theo_pants',(.045,.048,.055),.8); headT(M); M.box((0,-.50,3.0),(1.0,.16,2.02),h,'torso',.05); front(M,v,.60); back(M,v); M.box((0,-.60,2.42),(.72,.07,.50),h,'torso',.04); M.box((0,.62,3.80),(1.30,.38,.70),h,'torso',.15); M.tube([(sin(a)*.76,-cos(a)*.54+.03,4.04-.14*cos(a)) for a in[i*2*pi/28 for i in range(29)]],.17,h,'torso',n=9); [M.tube([(s*.22,-.62,3.80),(s*.24,-.66,3.15+.12*s)],.030,cr,'torso',n=6) for s in(-1,1)]
        M.box((0,0,2.10),(2.12,1.20,.24),cr,'torso',.08); [M.box((0,0,2.05+.10*i),(2.135,1.215,.035),v,'torso',.01) for i in(0,1)]; M.box((0,-.52,2.10),(.76,.30,.27),h,'torso',.05); [M.ball((s*.50,-.635,3.55-.36*i),.06,cr,'torso') for s in(-1,1) for i in range(4)]; M.tube([(.74+.13*cos(a)*(1.0),-.625,3.45+.15*sin(a)) for a in[.8+i*4.7/12 for i in range(13)]],.032,cr,'torso',n=5)   # a letter on his chest
        for S,s in sides:
            x_=s*1.51; M.box((x_,0,3.55),(1.10,1.10,.90),v,'armU.'+S,.14); M.box((x_,0,2.80),(1.07,1.07,.44),v,'armL.'+S,.10); M.box((x_,0,2.52),(1.05,1.05,.22),cr,'armL.'+S,.05); M.box((x_,0,2.52),(1.065,1.065,.06),v,'armL.'+S,.01); [M.box((x_,0,3.86-.13*i),(1.115,1.115,.05),cr,'armU.'+S,.01) for i in(0,1)]; M.box((x_,0,2.32),(1.02,1.02,.24),mat('t_glove',(.018,.018,.022),.6),'armL.'+S,.06)
            M.box((s*(.505+.50),-.02,1.30),(.16,.60,.56),ch,'legU.'+S,.05); M.box((s*(.505+.58),-.02,1.52),(.05,.62,.14),ch,'legU.'+S,.03)
        folds(M,v); folds(M,ch,False,True); sneaks(M,mat('t_yel',(.92,.62,.06),.6)); pack(M,mat('t_pack',(.62,.30,.10),.8),mat('t_pack2',(.30,.13,.05),.7),gold(),.92)
    return make('Theo',top=(.020,.105,.055),pants=(.045,.048,.055),shoe=(.9,.91,.94),extra=x,bulk=1.04,**T_)
def kid_theo():
    def x(M):
        h=mat('kt_top',(.96,.70,.08),.9,sheen=.3); g=mat('kt_star',(.98,.95,.86),.8); headT(M,1); M.box((0,0,3.0),(2.08,1.08,2.02),h,'torso',.10); crew(M,h,.13); M.box((0,0,2.08),(2.10,1.12,.18),mat('kt_rib_top',(.80,.54,.05),.9),'torso',.05); M.flat([((.42 if i%2==0 else .18)*cos(pi/2+i*pi/5),3.12+(.42 if i%2==0 else .18)*sin(pi/2+i*pi/5)) for i in range(10)],-.562,g,'torso'); folds(M,h)
        for S,s in sides: M.box((s*.505,0,.80),(1.0,1.0,.60),mat('Theo_skin',TS_,.5),'legL.'+S,.06)
        sneaks(M,mat('t_yel',(.92,.62,.06),.6)); M.box((-.62,-.53,.98),(.34,.05,.20),mat('kt_plaster',(.94,.78,.62),.8),'legL.R',.02,rot=RY(.4))
    return make('KidTheo',top=(.96,.70,.08),pants=(.10,.34,.12),shoe=(.9,.91,.94),extra=x,bulk=1.04,**T_)
# ---------------------------------------------------------------- Lio
LS=(.90,.67,.54)
def headL(M,kid=0):
    hm=mat('l_black',(.012,.012,.017),.42); hl=mat('l_black_l',(.030,.032,.046),.42); sk=mat('Lio_skin',LS,.5); cap(M,hm,.52,1.0)
    for i in range(30): q=.95+(2*pi-1.9)*i/29; X_=sin(q); Y_=-cos(q); e=-.42+.08*sin(i*2.1); add(M,horn([H(X_*.22,Y_*.2+.10,.83),H(X_*.70,Y_*.70,.60),H(X_*.79,Y_*.79,.10),H(X_*.76,Y_*.76,e)],.135,.0,7,14,.55),(hm,hl,hm)[i%3],'head')
    for i in range(8): x0=-.62+.177*i; add(M,horn([H(x0*.5+.05,-.36,.84),H(x0*.95+.04,-.80,.62),H(x0*1.04+.02,-.79,.36),H(x0*1.06-.05,-.72,.13+.05*abs(i-3.5)*.4-.09*(i in(0,7)))],.125,0,7,14,.6),(hm,hl)[i%2],'head')   # long soft fringe
    add(M,horn([H(.06,-.42,.84),H(.20,-.86,.62),H(.12,-.82,.28),H(-.03,-.74,.02),H(-.01,-.70,-.10)],.062,0,6,18,.7),hl,'head')   # the strand that never stays put
    ears(M,sk); nose(M,sk,.070); lid(M,hm); lashes(M,hm,.7)
L_=dict(skin=LS,hair=None,haircol=(.012,.012,.017),eye=(.085,.038,.018),brow=(.020,.018,.020))
def lio():
    def x(M):
        c=JK('l_coat',(.022,.115,.050),.7,.8); cd=JK('l_coat_d',(.014,.075,.034)); b=mat('l_knit_top',(.76,.64,.46),.95,sheen=.4); br=mat('l_boot',(.20,.095,.040),.55); pk=mat('l_pack',(.030,.085,.050),.8); headL(M); front(M,c,.74); back(M,c); M.box((0,-.50,3.0),(.95,.12,2.0),b,'torso',.04); knit(M,b); crew(M,b,.19); skirt(M,c,1.30,1.32,cd,16); M.box((0,-.84,1.62),(.10,.30,1.2),cd,'torso',.03)
        for s in(-1,1): M.box((s*.46,-.665,3.42),(.36,.07,1.00),c,'torso',.04,rot=RY(s*.20)); M.box((s*.72,.0,4.04),(.42,1.12,.20),c,'torso',.08,rot=RY(-s*.28)); [(M.cyl((s*.50,-.67,2.9-.38*i),.05,.22,mat('l_toggle',(.52,.32,.16),.5),'torso',axis='X',n=8)) for i in range(3)]; M.box((s*.80,-.70,1.78),(.46,.12,.20),c,'torso',.05)
        for S,s in sides:
            x_=s*1.51; M.box((x_,0,3.55),(1.11,1.11,.90),c,'armU.'+S,.13); M.box((x_,0,2.72),(1.08,1.08,.56),c,'armL.'+S,.10); M.box((x_,0,2.44),(1.11,1.11,.14),cd,'armL.'+S,.05); x_=s*.505; M.box((x_,-.03,.66),(1.05,1.08,.80),br,'legL.'+S,.12); M.box((x_,-.12,.28),(1.05,1.24,.36),br,'legL.'+S,.12); M.box((x_,-.03,1.06),(1.09,1.12,.12),mat('l_boot2',(.32,.17,.08),.7),'legL.'+S,.05); M.box((x_,-.08,.08),(1.09,1.28,.13),mat('m_sole',(.42,.26,.14),.7),'legL.'+S,.03); [M.tube([(x_-.24*(-1)**i,-.60,.42+.10*i),(x_+.24*(-1)**i,-.60,.52+.10*i)],.026,mat('l_lace',(.62,.42,.20),.7),'legL.'+S,n=5) for i in range(5)]
        folds(M,c); [M.ball((-1.51+.545*max(-1,min(1,1.3*cos(q))),.545*max(-1,min(1,1.3*sin(q))),2.27),.062,mat('l_bead%d'%(i%4),((.86,.12,.10),(.96,.76,.14),(.14,.42,.80),(.92,.90,.84))[i%4],.5),'armL.R') for i,q in enumerate([j*pi/14 for j in range(28)])]
        pack(M,pk,mat('l_pack2',(.018,.055,.034),.8),mat('l_brass2',(.70,.46,.18),.35,metal=.8)); M.box((.22,.92,4.12),(.80,.16,.62),mat('l_book',(.46,.22,.10),.7),'torso',.03); M.box((.22,.92,4.12),(.74,.12,.66),linen(),'torso',.01)
    return make('Lio',top=(.022,.115,.050),pants=(.080,.044,.026),shoe=(.20,.095,.040),extra=x,**L_)
def kid_lio():
    def x(M):
        g=mat('kl_top',(.09,.36,.15),.95,sheen=.4); headL(M,1); M.box((0,0,3.0),(2.08,1.08,2.02),g,'torso',.10); knit(M,g,1.5,y=-.545); crew(M,g,.15); folds(M,g); [M.box((s*.505,-.10,.26),(1.04,1.2,.36),mat('k_brown',(.24,.105,.045),.5),'legL.'+S,.12) for S,s in sides]; folds(M,mat('KidLio_pants',(.66,.54,.36),.8),False,True); [M.ball((-1.51+.545*max(-1,min(1,1.3*cos(q))),.545*max(-1,min(1,1.3*sin(q))),2.27),.062,mat('l_bead%d'%(i%4),(1,1,1),.5),'armL.R') for i,q in enumerate([j*pi/14 for j in range(28)])]
    return make('KidLio',top=(.09,.36,.15),pants=(.66,.54,.36),shoe=(.24,.105,.045),extra=x,**L_)
# ---------------------------------------------------------------- the people of Everlight, dressed for a cold and happy night
#      skin, coat, trousers, hair, hair kind, hat, scarf, carries, skirt?, size
A_,B_,C_,D_=(.90,.66,.54),(.74,.48,.34),(.46,.27,.17),(.27,.15,.095)
TOWN=[(A_,(.62,.10,.07),(.10,.10,.14),(.36,.18,.06),'long','beanie',(.92,.80,.52),'lantern',1,.95),(C_,(.10,.22,.42),(.14,.11,.09),(.02,.016,.016),'short',None,(.86,.50,.10),'cup',0,1.02),(D_,(.82,.54,.14),(.12,.12,.16),(.015,.012,.012),'curly','band',(.60,.08,.10),None,1,.96),(B_,(.18,.30,.20),(.20,.16,.12),(.10,.055,.03),'swept','flat',(.84,.78,.66),'fiddle',0,1.0),
(A_,(.88,.86,.82),(.16,.14,.14),(.70,.46,.18),'short','cook',(.70,.10,.08),'apron',0,1.04),(B_,(.44,.12,.34),(.12,.10,.14),(.045,.025,.02),'bun',None,(.94,.72,.30),'apron',1,.95),(D_,(.12,.34,.40),(.12,.10,.10),(.02,.015,.015),'short','beanie',(.92,.40,.12),'drum',0,1.05),(A_,(.72,.32,.10),(.12,.16,.26),(.62,.60,.58),'swept','flat',(.16,.28,.46),'flute',0,.98),
(A_,(.90,.34,.40),(.30,.16,.16),(.82,.56,.24),'braids','pom',(.98,.92,.84),'sparkler',1,.60),(C_,(.16,.46,.72),(.12,.12,.18),(.03,.02,.016),'curly','pom',(.98,.80,.20),'balloon',0,.62),(D_,(.94,.68,.12),(.16,.24,.40),(.015,.012,.012),'bun','band',(.86,.16,.14),None,1,.58),(B_,(.24,.56,.32),(.22,.16,.12),(.20,.09,.04),'mohawk','pom',(.90,.24,.14),'sparkler',0,.64),
(C_,(.70,.08,.12),(.10,.09,.10),(.05,.03,.02),'long',None,(.96,.88,.70),None,1,.95),(A_,(.12,.13,.17),(.09,.09,.12),(.16,.08,.04),'short',None,(.74,.12,.12),None,0,1.04),(B_,(.52,.40,.28),(.18,.14,.12),(.78,.76,.74),'bun','band',(.42,.16,.36),'lantern',1,.90),(A_,(.34,.24,.44),(.14,.12,.14),(.86,.84,.82),'short','flat',(.72,.70,.62),'cup',0,.98)]
def towns(i):
    sk,co,pt,hc,hk,hat,sf,it,sk_,sc=TOWN[i]; n='Town%d'%i; kid=sc<.7
    def x(M):
        s_=mat(n+'_skin',sk,.5); hm=mat(n+'_hair',hc,.55); c=mat(n+'_top',co,.8); d=mat(n+'_trim',tuple(v*.62 for v in co),.85); f=mat(n+'_scarf_top',sf,.92,sheen=.4); hairdo(M,hm,hk if hat in(None,'band') or hk in('long','braids') or (hat=='flat' and hk=='curly') else 'under',i); ears(M,s_); nose(M,s_,.075+.02*(i%3)); (kid or sk_) and blush(M,(.93,.42,.36))
        M.box((0,-.02,3.0),(2.08,1.12,2.06),c,'torso',.09); M.box((0,-.59,3.0),(.10,.04,1.95),d,'torso',.01); [M.ball((.16,-.61,3.55-.42*k),.06,gold() if i%2 else mat('town_btn',(.08,.06,.05),.4),'torso') for k in range(4)]; skirt(M,c,1.55 if sk_ else .95,1.46 if sk_ else 1.26,d,14); [M.box((s*.62,-.62,2.42),(.46,.07,.12),d,'torso',.03) for s in(-1,1)]
        for S,s in sides: M.box((s*1.51,0,2.52),(1.08,1.08,.20),d,'armL.'+S,.05); M.box((s*1.51,0,2.20),(1.02,1.02,.42),f,'armL.'+S,.10) if i%3!=1 else None; M.box((s*.505,-.06,.46),(1.04,1.14,.70),mat('town_boot%d'%(i%3),((.14,.07,.04),(.06,.06,.075),(.30,.16,.08))[i%3],.6),'legL.'+S,.12)
        cast2.scarf(M,f,.20); sheet(M,((-.62,-.14,-.72,3.8),(-.70,-.18,-.80,2.6)),.08,f,'torso',7)
        if hat in('beanie','pom'): M.ball(H(0,.04,.38),.80,f,'head',(1,1,.86)); M.tube([H(sin(q)*.76,-cos(q)*.75+.02,.42) for q in[k*pi/12 for k in range(25)]],.13,mat(n+'_hatrim',tuple(min(1,v*1.25+.04) for v in sf),.95),'head',n=7); hat=='pom' and M.ball(H(0,.04,1.12),.24,linen(),'head')
        if hat=='flat': b=mat(n+'_cap',tuple(v*.5 for v in co),.9); M.ball(H(0,.06,.52),.80,b,'head',(1.02,1.06,.42)); M.box(H(0,-.76,.44),(1.0,.52,.09),b,'head',.04,rot=RX(.18))
        if hat=='cook': w=linen(); M.cyl(H(0,.02,.62),.66,.36,w,'head',n=20); [M.ball(H(sin(a)*.40,cos(a)*.40,1.0),.36,w,'head') for a in[k*.9 for k in range(7)]]
        if hat=='band': M.tube([H(cos(a)*.76,0,-.05+sin(a)*.84) for a in[k*pi/16 for k in range(17)]],.055,f,'head'); [M.ball(H(s*.74,0,-.08),.25,f,'head',(.6,1,1)) for s in(-1,1)]
        if it=='apron': M.box((0,-.70,2.75),(1.35,.08,1.6),linen(),'torso',.04); M.box((0,-1.08,1.55),(1.5,.08,1.0),linen(),'torso',.04,rot=RX(.30))
        if it=='lantern': b='armL.R'; M.tube([(-1.51,-.5,2.05),(-1.51,-1.9,2.15)],.05,wood(),b,n=6); M.tube([(-1.51,-1.85,2.15),(-1.51,-1.85,1.85)],.02,dark(),b,n=4); M.ball((-1.51,-1.85,1.42),.40,mat('paperlamp%d'%(i%2),((1,.42,.12),(1,.66,.22))[i%2],.6,emit=1.5),b,(1,1,1.15)); [M.cyl((-1.51,-1.85,1.42+q*.44),.20,.07,gold(),b,n=12) for q in(-1,1)]
        if it=='cup': M.cyl((-1.51,-.72,2.12),.17,.34,linen(),'armL.R',n=14,r2=.21); M.cyl((-1.51,-.72,2.30),.18,.02,mat('cocoa',(.20,.08,.035),.3),'armL.R',n=14)
        if it=='sparkler': M.tube([(-1.51,-.4,2.05),(-1.51,-1.5,2.05)],.022,steel(),'armL.R',n=4)
        if it=='balloon': M.tube([(-1.51,-.3,2.05),(-1.60,-.3,4.6),(-1.5,-.2,7.2)],.018,linen(),'armL.R',n=4); add_star(M,(-1.5,-.2,8.1),1.05,mat('bl_gold',(1,.66,.16),.22,metal=.6),'armL.R')
        if it=='fiddle': w=mat('fiddle',(.46,.16,.05),.3); M.ball((1.28,-.95,2.32),.36,w,'armL.L',(.8,1.25,.32)); M.ball((1.28,-.45,2.32),.28,w,'armL.L',(.8,1.1,.32)); M.box((1.28,-1.62,2.36),(.10,1.0,.08),dark(),'armL.L',.02); M.tube([(-1.51,-.4,2.05),(-1.51,-2.3,2.30)],.025,wood(),'armL.R',n=4)
        if it=='flute': M.tube([(-1.51,-.62,2.1),(-.2,-.72,2.15)],.055,mat('silver',(.72,.7,.8),.28,metal=.6),'armL.R',n=8)
        if it=='drum': M.cyl((0,-1.02,2.35),.62,.72,mat('drum',(.70,.09,.06),.5),'torso',n=22); [M.cyl((0,-1.02,2.35+q*.38),.65,.07,gold(),'torso',n=22) for q in(-1,1)]; M.cyl((0,-1.02,2.74),.60,.02,linen(),'torso',n=22); [M.tube([(s*1.51,-.45,2.05),(s*1.35,-1.5,2.15)],.035,wood(),'armL.'+S,n=5) for S,s in sides]
    r=make(n,skin=sk,top=co,pants=pt,shoe=(.10,.06,.045),hair=None,haircol=hc,eye=((.14,.08,.04),(.10,.24,.34),(.12,.26,.14))[i%3],brow=tuple(q*.8 for q in hc),extra=x,seed=i,bulk=(1.,.94,1.06)[i%3]); r['item']=it or ''; return r
def camera7(m=None):
    M=stage.C.Mesh(); b=mat('cam_body',(.045,.035,.032),.55); sv=mat('silver',(.72,.7,.8),.28,metal=.6); lt=mat('m_bag',(.26,.125,.050),.55); M.box((0,0,0),(.92,.34,.56),lt,'x',.06); M.box((0,0,.22),(.94,.36,.16),sv,'x',.04); M.box((0,0,.36),(.34,.28,.14),sv,'x',.04); M.cyl((0,-.22,-.03),.23,.20,b,'x',axis='Y',n=20); M.cyl((0,-.34,-.03),.20,.08,sv,'x',axis='Y',n=20); M.cyl((0,-.385,-.03),.15,.02,mat('cam_lens',(.05,.10,.22),.08),'x',axis='Y',n=20); M.cyl((.32,0,.33),.07,.07,mat('w7_red',(.8,.07,.05),.6),'x',n=10); M.box((-.32,-.17,.24),(.18,.04,.12),mat('cam_flash',(.95,.95,1),.2,emit=.4),'x',.01); return M
def add_star(M,c,R_,m,w='x',th=.34):   # a fat five pointed star
    P=[((R_ if i%2==0 else R_*.46)*cos(pi/2+i*pi/5),(R_ if i%2==0 else R_*.46)*sin(pi/2+i*pi/5)) for i in range(10)]; c=V(c); M.add([c+V((x,0,z)) for x,z in P]+[c+V((0,-th,0)),c+V((0,th,0))],[[i,(i+1)%10,10] for i in range(10)]+[[(i+1)%10,i,11] for i in range(10)],m,w)
