"""The people of the third film. The hero is untouched (cast2.hero); everybody else is new: his older self, Jake, the Mayor, the Baker, twenty citizens of the sky town."""
import cast2
from cast2 import *
from cast2 import _limb,_shell
brass=lambda:mat('brass',(.86,.46,.16),.28,metal=.9); glowc=lambda:mat('crystal',(.2,.85,1),.2,emit=2.2); white=lambda:mat('white_top',(.92,.92,.9),.8)
def gear(M,c,r,m,b,axis='Y',n=8,t=.08):
    M.cyl(c,r,t,m,b,axis=axis,n=20); M.cyl(c,r*.42,t*1.7,dark(),b,axis=axis,n=12)
    for i in range(n): a=2*pi*i/n; q=V((sin(a)*r,0,cos(a)*r)) if axis=='Y' else V((0,sin(a)*r,cos(a)*r)) if axis=='X' else V((sin(a)*r,cos(a)*r,0)); M.box(V(c)+q,(r*.34,t*.8,r*.34) if axis=='Y' else (t*.8,r*.34,r*.34) if axis=='X' else (r*.34,r*.34,t*.8),m,b,.01,rot=RY(a) if axis=='Y' else RX(-a) if axis=='X' else RZ(-a))
# ---- armour is smith's work: hammered, curved, layered. only the body under it is a block
def add(M,q,m,w): return M.add([tuple(p) for p in q[0]],q[1],m,w,True)
def _sq(a,b,e=2.8): k=(abs(cos(a))**e+abs(sin(a))**e)**(-1/e); return cos(a)*k,sin(a)*k*1.0
def plate(M,c,R,az,el,m,w,trim=None,n=22,k=8):   # lame: a patch of a rounded shell, az 0 faces the viewer
    P=[]; f=lambda a,e,q=1:(lambda x,y:(c[0]+x*R[0]*q*cos(e)**.75,c[1]+y*R[1]*q*cos(e)**.75,c[2]+R[2]*q*sin(e)))(*(lambda u:(-u[1],-u[0]))(_sq(a,0)))
    vs=[f(lerp(az[0],az[1],i/n),lerp(el[0],el[1],j/k)) for j in range(k+1) for i in range(n+1)]; F=[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(k) for i in range(n)]; M.add(vs,F,m,w,True)
    vs=[f(lerp(az[0],az[1],i/n),lerp(el[0],el[1],j/k),.93) for j in(0,1) for i in range(n+1)]; M.add(vs,[[i,n+1+i,n+2+i,i+1] for i in range(n)],m,w,True)
    if trim: M.tube([f(lerp(az[0],az[1],i/n),el[0],1.005) for i in range(n+1)],.030,trim,w,n=6)
lerp=lambda a,b,t:a+(b-a)*t
def sleeve(M,c,R,z,m,w,flare=0,trim=None,n=28):   # rounded tube over a square limb, z: (top, bottom), flares upwards
    zs=[z[0],lerp(*z,.18),lerp(*z,.55),lerp(*z,.88),z[1]]; q=[1+flare,1+flare*.55,1.0,1.03,.97]; vs=[(c[0]+x*R[0]*k,c[1]+y*R[1]*k,zz) for zz,k in zip(zs,q) for x,y in[_sq(2*pi*i/n,0,4) for i in range(n)]]; vs+=[(c[0]+x*R[0]*.86,c[1]+y*R[1]*.86,z[0]-.02) for x,y in[_sq(2*pi*i/n,0,4) for i in range(n)]]
    M.add(vs,[[j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n] for j in range(4) for i in range(n)]+[[5*n+i,i,(i+1)%n,5*n+(i+1)%n] for i in range(n)],m,w,True)
    if trim: [M.tube([(c[0]+x*R[0]*k,c[1]+y*R[1]*k,zz) for x,y in[_sq(2*pi*i/n,0,4) for i in range(n+1)]],.030,trim,w,n=6) for zz,k in((z[0],1+flare),(z[1],1.0))]
def cuirass(M,a,b,tr,g):   # breastplate with a keel, ribs of steel under it
    f=lambda x,z:(x*(1.03-.10*max(0,3.0-z)),-.54-.30*(1-abs(x)**2.6)*(.55+.45*sin(min(1,max(0,(z-2.1)/1.7))*pi*.75))-.07*math.exp(-(x/.07)**2)-.09*math.exp(-((abs(x)-.45)/.26)**2-((z-3.50)/.26)**2)+.05*math.exp(-((z-3.13+.18*abs(x))/.05)**2),z)
    n=36;k=30; vs=[f(-1+2*i/n,2.18+1.72*j/k) for j in range(k+1) for i in range(n+1)]; F=[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(k) for i in range(n)]; M.add(vs,F,b,'torso',True)
    for i in range(3): M.tube([V(f(x,2.95-.26*i-.16*abs(x)))+V((0,-.02,0)) for x in[-1+2*j/24 for j in range(25)]],[.075*(1-.5*abs(-1+j/12)) for j in range(25)],a,'torso',n=8)
    for s in(-1,1): M.tube([V(f(s*x,z))+V((0,-.015,0)) for x,z in((.04,3.10),(.30,3.18),(.62,3.32),(.90,3.62),(.98,3.88))],.030,tr,'torso',n=6); M.tube([V(f(s*x,z))+V((0,-.02,0)) for x,z in((.30,3.78),(.52,3.62),(.46,3.48),(.72,3.36))],.022,g,'torso',n=5)
def scarline(M,grow):   # over the left eye. grow: hidden inside the head until the 'scar' key draws it
    m=mat('scar',(.78,.10,.10),.5); m2=mat('scar_edge',(.95,.55,.48),.6); y=-HY-.0165
    pts=[(.40,.36),(.335,.20),(.30,.04),(.262,-.12),(.225,-.27)]; n=len(pts)
    for w,yy,mm in((.052,y,m2),(.026,y-.004,m)):
        L=[(x-w*(1-abs(i-2)/2.6),z) for i,(x,z) in enumerate(pts)]; R=[(x+w*(1-abs(i-2)/2.6),z) for i,(x,z) in enumerate(pts)]
        vs=[(x,yy,HC.z+z) for x,z in L+R]; fs=[[i,i+1,n+i+1,n+i] for i in range(n-1)]; r=M.add(vs,fs,mm,'head')
        for k,(z) in enumerate((.10,-.02)): q=M.box((.315-.05*k,yy,HC.z+z),(.13 if mm is m else .16,.004,.018 if mm is m else .03),mm,'head',0,rot=RY(.35)); r=(*r,*q)
        if grow:
            top=HC.z+pts[0][1]; M.key('scar',r,lambda p:tuple(p))
            for i in r: M.v[i]=V((.36+(M.v[i].x-.36)*.05,-.40,top+(M.v[i].z-top)*.05))   # rests inside the skull
def hero():
    mk=cast2.make
    def make2(*a,extra=None,**k): return mk(*a,extra=lambda M:(extra(M),scarline(M,True)),**k)
    cast2.make=make2
    try: return cast2.hero()
    finally: cast2.make=mk

# ---- the Shadow King: the same boy twenty years on. Same face, eyes, hair, headphones, scarf and cross, all of it worn out
def king():
    from beast3 import horn,plume   # sculpted after the stage is cleared, not before
    def x(M):
        a=mat('king_armor',(.03,.028,.045),.34,metal=.7); b=mat('king_plate',(.075,.065,.11),.3,metal=.75); c=mat('king_cape',(.022,.014,.04),.85); g=mat('king_rune',(.42,.04,1),.4,emit=1.6); sv=mat('silver',(.72,.7,.8),.28,metal=.6); sc=mat('king_scarf',(.17,.008,.02),.9); hp=mat('hp',(.012,.012,.016),.25); r=random.Random(9); lt=mat('hero_strap',(.13,.06,.035),.5); gy=mat('King_stubble',(.34,.33,.38),.8); tr=mat('king_trim',(.34,.30,.42),.25,metal=.9); bn=mat('king_bone',(.50,.45,.50),.38); pl=mat('king_plume',(.050,.014,.080),.45,sheen=.4)
        for S,s in sides:
            tw=tailw(S); x=s*1.51
            sheet(M,((s*.02,s*1.25,.62,3.95),(s*.1,s*2.0,1.4,.12)),.07,c,tw,14); [sheet(M,((s*(.1+.42*i),s*(.42+.42*i),1.3,.8),(s*(.2+.5*i),s*(.34+.5*i),1.55,-.0+.17*(i%2))),.05,c,'tip.'+S,5) for i in range(4)]; sheet(M,((s*.6,s*1.12,-.52,2.2),(s*.85,s*1.5,-.66,.4)),.05,c,tw)
            for i in range(3): plate(M,(x+s*.02,0,3.98-.30*i),(.98+.05*i,.94+.05*i,.66),(-pi,pi),(.02,1.45) if i==0 else (.05,.62),b if i%2==0 else a,'armU.'+S,g if i==0 else tr)
            for i,(px,pz,q) in enumerate(((.30,4.50,1.0),(.62,4.22,.85),(.86,3.86,.62))): add(M,horn([(x+s*(px-.18),.05,pz-.1),(x+s*(px+.22*q),.0,pz+.40*q),(x+s*(px+.34*q),-.1,pz+.95*q)],.19*q,.05,9,12),bn,'armU.'+S)
            [add(M,plume((x-s*.3+s*.14*i,.30+.1*(i%3),4.42-.05*(i%4)),(s*(.4+.06*i),.75,-.2-.05*(i%3)),(0,.2,1),r.uniform(.8,1.35),.15,.3),pl,'armU.'+S) for i in range(9)]
            sleeve(M,(x,0),(.62,.62),(3.02,2.42),a,'armL.'+S,.10,tr); sleeve(M,(x,0),(.60,.60),(2.52,2.26),b,'armL.'+S,.16,tr); add(M,horn([(x+s*.5,.2,2.75),(x+s*.95,.45,3.0),(x+s*1.1,.6,3.45)],.15,0,8,10),bn,'armL.'+S); M.tube([(x,-.70,2.95),(x+.10,-.69,2.72),(x-.08,-.69,2.62),(x,-.70,2.40)],.026,g,'armL.'+S,n=5)
            sleeve(M,(x,0),(.55,.55),(2.34,1.97),hp,'armL.'+S,.0); [add(M,horn([(x-.36+.24*i,-.50,2.10),(x-.36+.24*i,-.66,1.90),(x-.36+.24*i,-.60,1.66)],.11,0,8,8),bn,'armL.'+S) for i in range(4)]
            for i in range(3): plate(M,(s*.52,0,1.95-.24*i),(.66+.03*i,.66+.03*i,.42),(-1.5,1.5),(-.9,.25),b if i%2 else a,'legU.'+S,tr)
            sleeve(M,(s*.505,0),(.58,.58),(1.00,.16),a,'legL.'+S,.07,tr); plate(M,(s*.505,-.30,1.05),(.44,.46,.40),(-1.4,1.4),(-1.2,1.3),b,'legL.'+S,tr); add(M,horn([(s*.505,-.70,1.08),(s*.505,-.98,1.20),(s*.505,-1.06,1.46)],.13,0,8,10),bn,'legL.'+S); M.tube([(s*.505,-.66,.84),(s*.56,-.67,.62),(s*.44,-.67,.50),(s*.505,-.68,.26)],.024,g,'legL.'+S,n=5); [plate(M,(s*.505,-.20-.18*i,.02),(.58-.07*i,.62-.02*i,.40-.06*i),(-1.6,1.6),(.05,1.4),b if i%2 else a,'legL.'+S) for i in range(3)]; add(M,horn([(s*.505,-.95,.14),(s*.505,-1.25,.14),(s*.505,-1.42,.30)],.14,0,8,8),bn,'legL.'+S)
        cuirass(M,a,b,tr,g)
        for i in range(34): q=-pi*.5+pi*2*i/34; rr=.88+.10*(i%2); c_=V((sin(q)*rr,cos(q)*rr*.66+.05,3.98+.04*(i%3))); cos(q)>-.35 and add(M,plume(c_,(sin(q),cos(q),-.35),(0,0,1),r.uniform(.75,1.2),.17,.35),pl,'torso')
        belt(M,2.12,lt,sv,2.08); M.box((0,-.60,1.62),(.78,.04,.85),c,'torso',.015); M.tube([(0,-.64,1.95),(.08,-.64,1.66),(-.06,-.64,1.50),(0,-.64,1.25)],.024,g,'torso',n=5)
        # the red scarf, burnt; the same cross on the chest
        scarf(M,sc,.25); M.tube([(sin(q)*.8,-cos(q)*.62+.02,3.86-.12*cos(q)) for q in[i*2*pi/28 for i in range(29)]],.17,sc,'torso',n=10); [M.tube([(s*.62,-.55,3.98),(s*.36,-.86,3.72),(0,-.94,3.50)],.022,sv,'torso',n=5) for s in(-1,1)]
        cross(M,(0,-.96,3.24),.46,sv,'torso',t=.05)
        # one cup of the headphones survived
        M.cyl(H(.72,0,-.1),.36,.2,hp,'head',axis='X',n=28); M.cyl(H(.85,0,-.1),.3,.1,hp,'head',axis='X',n=28); M.tube([H(.87,cos(q)*.3,-.1+sin(q)*.3) for q in[i*pi/14 for i in range(29)]],.024,sc,'head',n=6); cross(M,H(.92,0,-.1),.34,sv,'head','X'); M.tube([H(cos(q)*.78,0,-.05+sin(q)*.88) for q in[i*pi/16 for i in range(10)]],.055,hp,'head')
        rt=mat('hero_undercut',(.012,.011,.016),.6)
        for i in range(26): q=1.1+(2*pi-2.2)*i/25; M.tube([_shell(q,.15,.05),_shell(q,-.25,.08),_shell(q,-.62,.05)],[.12,.12,.02],rt,'head',n=6,flat=.5)
        M.tube([H(.2,-.42,.78),H(.36,-.78,.5),H(.46,-.80,.22),H(.55,-.72,.02)],[.1,.13,.09,.01],rt,'head',n=7,flat=.5); [M.box(H(-.47,-.74,.2+.1*i),(.24,.04,.045),sv,'head',.01,rot=RY(.5)) for i in range(2)]
        hm=mat('King_hair',(.62,.64,.72),.5); [M.tube([H(x,.62,-.2),H(x*1.2,.84,-.75),H(x*1.3,.86,-1.25-.25*(i%2))],[.15,.15,.02],hm,'head',n=7) for i,x in enumerate((-.55,-.33,-.11,.11,.33,.55))]
        # twenty years: stubble, tired eyes, creases
        for i in range(70): q=r.uniform(-.50,.50); z=r.uniform(-.52,-.38) if abs(q)<.3 else r.uniform(-.50,-.22); M.box(H(q,-.604,z),(.022,.012,.05),gy,'head',0,rot=RY(r.uniform(-.4,.4)))
        cr=mat('crease',(.52,.30,.27),.8)
        for s in(-1,1): M.box(H(s*.27,-.603,-.215),(.26,.010,.016),cr,'head',0,rot=RY(s*.12)); M.box(H(s*.30,-.603,-.255),(.16,.010,.012),cr,'head',0,rot=RY(s*.16)); M.box(H(s*.235,-.603,-.36),(.014,.010,.15),cr,'head',0,rot=RY(-s*.35))
        [M.box(H(0,-.603,.40+.055*i),(.42-.08*i,.010,.012),cr,'head',0) for i in range(2)]
        t=mat('tear',(.55,.85,1),.05,emit=.5)   # runs down the cheek with the 'tear' key
        for s in(1,-1): q=M.ball(H(s*.27,-.40,-.14),.05,t,'head',(.8,.5,1.35)); M.key('tear',q,lambda p,s=s:(p.x+s*.02,p.y-.225,p.z-.02)); M.key('tear2',q,lambda p,s=s:(p.x+s*.05,p.y-.235,p.z-.42))
        scarline(M,False)
    return make('King',skin=(.76,.54,.49),top=(.03,.028,.045),pants=(.025,.022,.035),shoe=(.015,.015,.02),hair='messy',haircol=(.62,.64,.72),eye=(.02,.34,.42),brow=(.16,.16,.2),extra=x,sleepy=1,tails=True)

def mayor():   # Lord Mayor of the clock town: thin moustache, tall clockwork hat, emerald tails, never on time
    def x(M):
        g=gold(); e=mat('emerald_top',(.01,.26,.17),.7,sheen=.5); e2=mat('emerald2_top',(.03,.40,.27),.7); w=white(); k=dark(); sk=mat('Mayor_skin',(.93,.68,.55),.5); hm=mat('Mayor_hair',(.80,.78,.74),.5); cr=glowc(); st=mat('mstripe_pants',(.62,.60,.58),.8)
        M.box((0,-.5,3.0),(1.06,.12,1.96),mat('brocade',(.80,.52,.10),.5,metal=.4),'torso',.03); [M.box((0,-.572,2.3+.24*i),(1.0,.02,.05),e2,'torso',0) for i in range(7)]; buttons(M,g,4,0,3.5,-.6,.34)
        for S,s in sides:
            x=s*1.51; tw=tailw(S); M.box((s*.79,-.02,3.0),(.54,1.18,2.12),e,'torso',.07); M.box((s*.62,-.66,3.5),(.42,.08,.86),e2,'torso',.03,rot=RY(s*.28)); M.tube([(s*.53,-.64,2.98),(s*.56,-.66,2.4),(s*.62,-.62,2.0)],.04,g,'torso',n=6); [M.ball((s*.84,-.64,2.9-.3*i),.07,g,'torso') for i in range(3)]
            sheet(M,((s*.04,s*1.08,.56,2.2),(s*.30,s*1.0,1.0,.35)),.08,e,tw,10); M.tube([(s*1.08,.6,2.2),(s*1.04,.85,1.3),(s*1.0,1.05,.36)],.035,g,tw,n=6)
            M.box((x,0,3.95),(1.22,1.18,.16),g,'armU.'+S,.05); [M.tube([(x+.55*sin(q),.53*cos(q),3.9),(x+.6*sin(q),.58*cos(q),3.62)],.045,g,'armU.'+S,n=5) for q in[i*pi/7 for i in range(14)]]; M.box((x,0,2.66),(1.12,1.12,.34),e2,'armL.'+S,.05); M.box((x,0,2.86),(1.16,1.16,.07),g,'armL.'+S,.01); M.box((x,0,2.17),(1.04,1.04,.40),w,'armL.'+S,.06); [M.box((x-.25+.25*i,-.53,2.18),(.03,.03,.26),mat('stitch',(.55,.55,.55),.8),'armL.'+S,0) for i in range(3)]
            [M.box((s*.505-.36+.24*i,-.50,1.35),(.05,.03,1.2),st,_limb(1.0,'legU.'+S,'legL.'+S),0,zcuts=6) for i in range(4)]; M.box((s*.505,-.04,.42),(1.05,1.16,.34),w,'legL.'+S,.05); [M.ball((s*(.505+.46),-.3+.2*i,.44),.05,g,'legL.'+S) for i in range(3)]
        # chain of office: seven little gears
        for i in range(7): q=-1.05+.35*i; gear(M,(sin(q)*.86,-.72-.10*cos(q),3.75-.62*cos(q)),.15 if i!=3 else .27,g if i%2 else brass(),'torso')
        [M.tube([(s*.06,-.68,3.92),(s*.26,-.78,3.82),(s*.08,-.80,3.70)],[.09,.12,.03],w,'torso',n=6) for s in(-1,1)]; collar(M,w,.22)
        hairdo(M,hm,'under'); M.box(H(0,-.005,.42),(1.262,1.262,.40),hm,'head',.05); ears(M,sk); M.tube([H(0,-.60,.02),H(0,-.80,-.13),H(0,-.64,-.19)],[.05,.11,.05],sk,'head',n=8); [M.tube([H(s*.03,-.68,-.235),H(s*.22,-.73,-.25),H(s*.44,-.69,-.20),H(s*.60,-.66,-.05),H(s*.55,-.66,.06)],[.06,.06,.04,.026,.012],hm,'head',n=7) for s in(-1,1)]; M.tube([H(0,-.62,-.5),H(0,-.74,-.72),H(0,-.70,-1.02)],[.11,.09,.01],hm,'head',n=7); blush(M,(.96,.42,.36))
        # the clockwork hat
        M.cyl(H(0,0,.58),1.02,.09,e,'head',n=30); M.tube([H(1.02*cos(q),1.02*sin(q),.60) for q in[i*pi/16 for i in range(33)]],.045,g,'head',n=6); M.cyl(H(0,0,1.22),.62,1.22,e,'head',r2=.72,n=28); M.cyl(H(0,0,.74),.66,.2,g,'head',n=28); M.cyl(H(0,0,1.84),.76,.08,g,'head',n=28)
        M.cyl(H(0,-.66,1.26),.36,.12,g,'head',axis='Y',n=26); M.cyl(H(0,-.715,1.26),.30,.05,mat('dialc',(1,.96,.84),.5),'head',axis='Y',n=26); M.box(H(0,-.75,1.36),(.03,.02,.2),k,'head',0); M.box(H(.07,-.75,1.26),(.15,.02,.03),k,'head',0); [M.box(H(.24*sin(i*pi/6),-.745,1.26+.24*cos(i*pi/6)),(.022,.014,.05),k,'head',0,rot=RY(i*pi/6)) for i in range(12)]
        gear(M,H(.66,-.12,1.36),.28,brass(),'head','X'); gear(M,H(.68,.26,1.02),.2,g,'head','X',7); [M.tube([H(-.68,.1+.1*i,.8),H(-.78-.06*i,.2+.12*i,1.4),H(-.70-.05*i,.4+.2*i,2.1-.2*i)],[.05,.11,.01],mat('plume3',(.95,.93,.86),.8),'head',n=6,flat=.35) for i in range(3)]
        M.cyl((-1.51,-.62,1.55),.06,3.0,k,'armL.R',n=10); M.cyl((-1.51,-.62,3.1),.1,.12,g,'armL.R',n=10); M.box((-1.51,-.62,3.32),(.24,.24,.36),cr,'armL.R',.08); M.cyl((-1.51,-.62,.1),.08,.16,g,'armL.R',n=8)
    return make('Mayor',skin=(.93,.68,.55),top=(.01,.26,.17),pants=(.16,.15,.17),shoe=(.03,.03,.035),hair=None,haircol=(.80,.78,.74),eye=(.42,.26,.05),brow=(.5,.48,.44),extra=x,bulk=.98)

def bully():   # Jake: a walking bonfire who knows everybody is looking
    def x(M):
        rj=mat('jacket_top',(.72,.025,.02),.6,sheen=.4); k=mat('jblack_top',(.02,.018,.022),.7); y=mat('jyellow',(1,.50,.03),.55); w=white(); st=steel(); sk=mat('Jake_skin',(.82,.53,.38),.5); h1=mat('Jake_hair',(.80,.06,.012),.5); h2=mat('Jake_hair2',(1,.36,.02),.5,emit=.15); r=random.Random(4)
        M.box((0,-.5,3.0),(1.1,.1,1.96),k,'torso',.03); fl=[(-.34,2.55),(-.40,2.95),(-.22,2.85),(-.24,3.3),(-.04,3.05),(.06,3.62),(.2,3.1),(.32,3.3),(.38,2.9),(.34,2.55),(0,2.4)]; M.flat(fl[::-1],-.561,y,'torso'); M.flat([(x*.55,2.62+(z-2.55)*.55) for x,z in fl][::-1],-.566,rj,'torso')
        for S,s in sides:
            x=s*1.51; aw=_limb(3.0,'armU.'+S,'armL.'+S); M.box((s*.82,-.01,3.02),(.48,1.18,2.0),rj,'torso',.09); M.box((s*.60,-.61,3.0),(.05,.04,1.9),st,'torso',0); M.box((s*.55,-.45,4.04),(.62,.34,.42),rj,'torso',.08,rot=RY(-s*.3)@RX(-.25)); M.box((s*.62,.15,4.08),(.32,1.0,.40),k,'torso',.08,rot=RY(-s*.3))
            M.box((s*.85,-.63,2.4),(.34,.05,.30),k,'torso',.02,rot=RY(s*.3)); M.box((x,0,3.3),(1.10,1.10,1.38),rj,aw,.10,zcuts=6); [M.box((x,0,3.62-.17*i),(1.13,1.13,.07),y if i==1 else w,'armU.'+S,.01) for i in range(3)]; M.box((x,0,2.62),(1.12,1.12,.16),k,'armL.'+S,.04); M.box((x,0,2.18),(1.06,1.06,.42),k,'armL.'+S,.06); [M.box((x-.3+.2*i,-.54,2.26),(.14,.08,.12),st,'armL.'+S,.02) for i in range(4)]
            M.box((s*.505,-.52,1.12),(.66,.10,.46),y,'legL.'+S,.04); M.box((s*.505,-.585,1.12),(.36,.04,.2),k,'legL.'+S,.01); [M.box((s*.505+.12*(-1)**i,-.50,1.72-.12*i),(.42,.03,.05),sk,'legU.'+S,0,rot=RY(.2*(-1)**i)) for i in range(2)]; M.box((s*.505,-.10,.38),(1.06,1.24,.44),rj,'legL.'+S,.09); M.box((s*.505,-.10,.13),(1.10,1.32,.14),w,'legL.'+S,.03); [M.box((s*.505,-.70,.36+.10*i),(.44,.05,.045),w,'legL.'+S,0) for i in range(3)]
        belt(M,2.10,k,y,2.10); M.tube([(-.4,-.63,2.06),(-.75,-.68,1.7),(-1.02,-.4,2.0)],.035,st,'torso',n=6); M.box((0,.62,3.15),(1.2,.04,1.2),k,'torso',.02); M.flat([(x*1.5,2.35+(z-2.4)*1.15) for x,z in fl],0,y,'torso')
        for i in range(len(M.v)-len(fl),len(M.v)): M.v[i].y=.645
        # hair: tongues of flame, dark red at the roots, orange tips
        M.box(H(0,.05,.12),(1.262,1.17,1.0),h1,'head',.06); n=30; M.add([_shell(2*pi*i/n,pi/2+((.36-.8*(1-cos(2*pi*i/n))/2)-pi/2)*j/6,.06) for j in range(7) for i in range(n)],[[j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n] for j in range(6) for i in range(n)],h1,'head',True)
        for i in range(34):
            a=i*2.4; R=.62*math.sqrt((i+.5)/34); p=H(sin(a)*R,-cos(a)*R*.95+.05,.50+.16*(1-R)); d=V((sin(a)*R*.9,-cos(a)*R*.5+.35,.78+.5*(1-R)+r.uniform(-.1,.25))); q=p+d*.55+V((.08*sin(i*3),0,0)); M.tube([p,q,p+d+V((.1*sin(i*5),.1,.05))],[.19,.15,.012],h1,'head',n=6); M.tube([q-d*.10,q+d*.22,p+d*1.12+V((.1*sin(i*5),.12,.07))],[.105,.10,.006],h2,'head',n=6)
        for a in(-.75,-.4,-.05,.3,.65): M.tube([_shell(a,.55,.12),_shell(a+.06,.32,.16),_shell(a+.14,.10,.13)],[.13,.12,.01],h1 if a<0 else h2,'head',n=6,flat=.6)
        M.tube([H(sin(q)*.70,-cos(q)*.69,.27) for q in[i*pi/14 for i in range(29)]],.085,k,'head',n=8,flat=.5); M.box(H(0,-.76,.27),(.36,.05,.20),st,'head',.03); M.flat([(x*.32,HC.z+.27+(z-2.95)*.12) for x,z in fl][::-1],-.79,y,'head')
        ears(M,sk); nose(M,sk,.09); M.box(H(0,-.715,-.10),(.36,.04,.12),mat('plaster',(.95,.80,.62),.8),'head',.02,rot=RY(.12)); [M.ball(H(s*(.33+.09*(i%2)),-.603,-.19-.05*i),.022,mat('freckle',(.55,.28,.16),.8),'head') for s in(-1,1) for i in range(3)]; M.flat([(.07,HC.z-.33),(.10,HC.z-.40),(.13,HC.z-.33)],-HY-.014,mat('tooth',(1,.98,.9),.3),'head'); M.cyl(H(-.71,.0,-.22),.05,.05,gold(),'head',axis='X',n=10)
    return make('Jake',skin=(.82,.53,.38),top=(.02,.018,.022),pants=(.045,.045,.06),hair=None,haircol=(.80,.06,.012),eye=(.85,.24,.02),brow=(.45,.04,.01),extra=x)

def baker():   # Rosa: strong arms, warm heart, sparks in the oven gloves
    def x(M):
        w=mat('apron3',(.95,.92,.86),.85); b=mat('gingham_top',(.10,.34,.72),.8); b2=mat('gingham2',(.70,.84,.97),.8); sk=mat('Baker_skin',(.56,.33,.21),.5); hm=mat('Baker_hair',(.10,.035,.015),.5); cr=mat('crust',(.82,.47,.16),.7); mt=mat('mitt_top',(.05,.22,.60),.9)
        belly(M,b,.92,2.6); [M.ball((s*.42,-.36,3.32),.46,b,'torso',(1,.75,.85)) for s in(-1,1)]; skirt(M,b,1.62,1.62,b2); M.tube([(sin(q)*1.45,cos(q)*1.45*.72,1.02) for q in[2*pi*i/36 for i in range(37)]],.05,b2,'torso',n=6)
        M.box((0,-.86,2.72),(1.25,.14,1.15),w,'torso',.05); sheet(M,((-.78,.78,-.98,2.2),(-.98,.98,-1.27,.85)),.07,w,'torso',8); [M.tube([(s*.55,-.90,3.2),(s*.60,-.62,3.85),(s*.55,-.2,4.06)],.07,w,'torso',n=6,flat=.5) for s in(-1,1)]; M.box((0,-1.24,1.62),(.9,.08,.42),b2,'torso',.03); M.tube([(-.2,-1.30,1.7),(-.25,-1.32,2.15)],.035,wood(),'torso',n=6); [M.tube([(-.25,-1.32,2.12),(-.25+.13*cos(q),-1.32+.1*sin(q),2.32),(-.25,-1.32,2.52)],.014,steel(),'torso',n=4) for q in[i*pi/3 for i in range(6)]]; [M.ball((.12+.17*i,-1.27,1.9),.12,cr,'torso',(1,.8,.8)) for i in range(2)]
        M.tube([(sin(q)*1.06,-cos(q)*.74,2.2) for q in[i*pi/14 for i in range(29)]],.09,w,'torso',n=7); [M.tube([(s*.05,.78,2.2),(s*.42,.95,2.42),(s*.46,.95,2.05),(s*.06,.82,2.15)],[.05,.12,.12,.04],w,'torso',n=6,flat=.4) for s in(-1,1)]; M.cyl((0,.86,3.2),.17,1.5,wood(),'torso',n=12); [M.cyl((0,.86,z),.07,.36,cr,'torso',n=8) for z in(2.3,4.1)]
        for S,s in sides:
            x=s*1.51; M.ball((x,0,3.6),.68,b2,'armU.'+S,(.95,.92,.72)); M.box((x,0,3.18),(1.09,1.09,.14),b,'armU.'+S,.04); M.box((x,0,2.30),(1.16,1.16,.62),mt,'armL.'+S,.16); M.box((x,0,2.66),(1.20,1.20,.13),w,'armL.'+S,.04); M.ball((x-s*.5,-.38,2.36),.25,mt,'armL.'+S,(1,1,1.2)); M.flat([(x-.13,2.38),(x+.02,2.38),(x-.04,2.26),(x+.13,2.28),(x-.08,2.04),(x-.02,2.2),(x-.15,2.2)],-.587,mat('boltic',(.45,.85,1),.4,emit=1.2),'armL.'+S)
            M.box((s*.505,-.08,.32),(1.04,1.2,.36),mat('clog',(.45,.16,.07),.5),'legL.'+S,.1); M.box((s*.505,0,.9),(1.01,1.01,.7),b2,'legL.'+S,.05)
        scarf(M,mat('redcloth',(.7,.04,.05),.75),.13); hairdo(M,hm,'bun'); [M.ball(_shell(a,.62,.10),.2,hm,'head') for a in(-.9,-.55,-.2,.2,.55,.9)]; M.tube([H(sin(q)*.74,-cos(q)*.72,.38) for q in[i*pi/14 for i in range(29)]],.10,mat('redcloth',(.7,.04,.05),.75),'head',n=8,flat=.6); [M.tube([H(.1*s,-.80,.42),H(.32*s,-.84,.62),H(.12*s,-.82,.5)],[.05,.10,.03],mat('redcloth',(1,1,1)),'head',n=6) for s in(-1,1)]
        ears(M,sk); nose(M,sk,.12); blush(M,(.75,.26,.20)); [M.ball(H(s*.68,-.05,-.30),.075,gold(),'head') for s in(-1,1)]; M.box(H(.40,-.606,.12),(.16,.01,.06),w,'head',0,rot=RY(.5)); [M.box(H(s*(.44+.03*i),-.612,.17+.03*i),(.09,.012,.018),dark(),'head',0,rot=RY(-s*(.4+.3*i))) for s in(-1,1) for i in range(2)]
    return make('Baker',skin=(.56,.33,.21),top=(.10,.34,.72),pants=(.70,.84,.97),hair=None,haircol=(.10,.035,.015),eye=(.25,.12,.04),brow=(.08,.03,.015),extra=x)

# ---- citizens of the sky town
def goggles(M,m,z=.42,up=0):
    for s in(-1,1): M.cyl(H(s*.27,-.74,z),.20,.16,m,'head',axis='Y',n=18); M.cyl(H(s*.27,-.83,z),.15,.03,mat('lens',(.08,.5,.6),.05),'head',axis='Y',n=18)
    M.tube([H(sin(q)*.72,-cos(q)*.70,z) for q in[i*pi/12 for i in range(25)]],.06,leather(),'head',n=6)
def pilot(M,n,h,sk): c=mat(n+'_cap',(.30,.13,.05),.6); f=mat('fur',(.9,.88,.82),.9); M.ball(H(0,.22,.22),.80,c,'head',(.98,.98,.88)); [M.box(H(s*.70,.02,-.25),(.18,.62,.62),c,'head',.07) for s in(-1,1)]; goggles(M,brass(),.45); [M.box((s*.80,-.02,3.0),(.50,1.16,2.08),c,'torso',.08) for s in(-1,1)]; [M.ball((sin(q)*.86,-cos(q)*.60,4.0),.24,f,'torso') for q in[i*pi/9 for i in range(18)]]; belt(M,2.12,dark(),brass()); cuffs(M,f,2.6,1.0,.26); boots(M,c,.8,f); M.tube([(-.9,-.6,3.8),(.1,-.66,3.0),(1.0,-.55,2.3)],.06,dark(),'torso',n=6)
def tinker(M,n,h,sk): a=mat('tapron',(.36,.17,.07),.6); M.box((0,-.56,2.6),(1.5,.09,2.2),a,'torso',.03); [M.box((s*.5,-.55,3.8),(.14,.08,.5),a,'torso',.02) for s in(-1,1)]; [gear(M,(x,-.66,z),q,brass() if i%2 else gold(),'torso') for i,(x,z,q) in enumerate(((-.36,3.05,.22),(.06,2.82,.17),(.42,3.12,.26)))]; [M.tube([(-.5+.25*i,-.64,2.0),(-.5+.25*i,-.66,2.5)],.04,steel(),'torso',n=6) for i in range(4)]; M.cyl(H(.27,-.70,-.01),.20,.14,brass(),'head',axis='Y',n=18); M.cyl(H(.27,-.80,-.01),.13,.10,dark(),'head',axis='Y',n=14); M.tube([H(sin(q)*.70,-cos(q)*.68,.12) for q in[i*pi/12 for i in range(25)]],.03,leather(),'head',n=5); brim(M,dark(),.82,.56,h=.34,top=.56,band=brass()); cuffs(M,leather(),2.7,1,.5); beard(M,h,.42,.42,3)
def lamplighter(M,n,h,sk): c=mat(n+'_coat',(.05,.26,.32),.8); [M.box((s*.79,-.02,3.0),(.54,1.16,2.1),c,'torso',.07) for s in(-1,1)]; skirt(M,c,1.5,1.3,gold()); scarf(M,mat('mustard',(.92,.62,.08),.85),.2); brim(M,c,.9,.56,h=.9,top=.52,band=gold()); M.cyl((-1.51,-.64,3.2),.055,6.2,wood(),'armL.R',n=8); M.box((-1.51,-.64,6.5),(.42,.42,.55),mat('lampglow',(1,.7,.35),.4,emit=8),'armL.R',.06); M.cyl((-1.51,-.64,6.95),.36,.3,dark(),'armL.R',r2=.03,n=4); M.cyl((-1.51,-.64,6.18),.3,.08,dark(),'armL.R',n=8); cuffs(M,gold()); boots(M,dark(),.7)
def porter(M,n,h,sk): v=mat(n+'_vest',(.60,.16,.10),.75); [M.box((s*.80,-.02,2.98),(.50,1.12,1.9),v,'torso',.06) for s in(-1,1)]; [M.box((0,1.0+.02*i,2.5+.92*i),(1.9-.3*(i%2),.95,.85),mat('case%d'%i,[(.45,.2,.08),(.12,.32,.36),(.62,.42,.14)][i],.6),'torso',.08) for i in range(3)]; [M.box((x,.505+.02*i,2.5+.92*i),(.12,.05,.8),brass(),'torso',.01) for x in(-.5,.5) for i in range(3)]; [M.tube([(s*.55,.5,3.9),(s*.56,-.1,4.12),(s*.6,-.6,3.7),(s*.7,-.6,2.6)],.07,leather(),'torso',n=6) for s in(-1,1)]; M.cyl(H(0,0,.66),.64,.36,v,'head',n=22); M.cyl(H(0,0,.52),.67,.10,gold(),'head',n=22); belt(M,2.12,leather(),brass()); cuffs(M,gold())
def sailor(M,n,h,sk): w=white(); nv=mat('sky_navy',(.05,.16,.42),.8); [M.box((0,0,2.35+.36*i),(2.035,1.035,.13),nv,'torso',.02) for i in range(4)]; M.box((0,.54,3.7),(1.5,.08,.62),nv,'torso',.03); [M.box((s*.42,-.56,3.68),(.22,.08,.70),nv,'torso',.02,rot=RY(s*.5)) for s in(-1,1)]; M.box((0,-.60,3.36),(.22,.10,.40),red(),'torso',.04); M.cyl(H(0,0,.58),.66,.22,nv,'head',n=24); M.cyl(H(0,0,.78),.70,.24,w,'head',r2=.86,n=24); [M.tube([H(s*.08,.68,.5),H(s*.2,.9,.1),H(s*.18,.85,-.4)],.05,nv,'head',n=5,flat=.4) for s in(-1,1)]; cuffs(M,nv); belt(M,2.10,nv,gold())
def dame(M,n,h,sk): v=mat(n+'_gown',(.48,.14,.50),.55,sheen=.5); v2=mat(n+'_gown2',(.86,.62,.88),.7); skirt(M,v,2.0,1.95,v2); skirt(M,v2,1.1,1.45,gold()); collar(M,v2,.3); M.ball((0,-.62,3.6),.14,glowc(),'torso'); [M.ball((s*1.51,0,3.66),.70,v,'armU.'+S,(.95,.95,.7)) for S,s in sides]; cuffs(M,v2,2.55,1,.2); M.cyl(H(.12,0,.66),1.12,.08,v,'head',n=28); M.cyl(H(.12,.02,.82),.56,.3,v,'head',r2=.46,n=22); [M.tube([H(.5,.1,.8),H(.85+.1*i,.3,1.25-.1*i),H(1.15+.12*i,.6,1.15-.3*i)],[.05,.17,.01],v2,'head',n=6,flat=.35) for i in range(3)]; [M.ball(H(-.3+.2*i,-.52,.78),.10,mat('fl%d'%(i%3),[(.8,.15,.2),(.9,.7,.15),(.75,.3,.7)][i%3],.8),'head') for i in range(4)]; blush(M)
def miner(M,n,h,sk): st=steel(); d=mat('mdenim',(.14,.20,.30),.9); M.box((0,-.54,2.75),(1.35,.08,1.4),d,'torso',.03); [M.box((s*.5,-.53,3.7),(.18,.08,.7),d,'torso',.02) for s in(-1,1)]; M.ball(H(0,.02,.46),.76,mat(n+'_helm',(.88,.52,.06),.4),'head',(1,1,.72)); M.cyl(H(0,0,.42),.86,.08,mat(n+'_helm',(1,1,1)),'head',n=24); M.box(H(0,-.78,.62),(.26,.2,.26),glowc(),'head',.05); [M.box((x,.66+.1*(i%2),2.9+.3*i),(.26,.3,.6),glowc(),'torso',.06,rot=RY(.4*(-1)**i)) for i,x in enumerate((-.4,0,.42))]; M.ball((0,.62,2.7),.62,mat('mbag',(.3,.2,.12),.9),'torso',(1.1,.6,1)); beard(M,h,.5,.46,6); cuffs(M,leather(),2.6,1,.4); boots(M,leather(),.9,st)
def student(M,n,h,sk): j=mat(n+'_blazer',(.10,.20,.46),.75); [M.box((s*.80,-.02,3.0),(.50,1.14,2.06),j,'torso',.07) for s in(-1,1)]; [M.box((s*.60,-.61,3.5),(.32,.06,.7),j,'torso',.02,rot=RY(s*.3)) for s in(-1,1)]; M.box((0,-.545,3.2),(.24,.06,1.1),red(),'torso',.03); collar(M,white(),.2); M.box((0,.78,3.0),(1.4,.55,1.5),mat('pack',(.62,.36,.10),.8),'torso',.12); M.box((0,1.08,2.7),(1.0,.14,.6),mat('pack2',(.45,.24,.07),.8),'torso',.05); [M.tube([(s*.6,.5,3.9),(s*.62,-.1,4.1),(s*.66,-.64,3.6),(s*.75,-.6,2.7)],.07,mat('pack2',(1,1,1)),'torso',n=6) for s in(-1,1)]; glasses(M,dark())
def sweep(M,n,h,sk): k=mat('sootc_top',(.06,.055,.06),.95); M.box((0,-.02,3.0),(2.05,1.07,2.03),k,'torso',.08); buttons(M,brass(),4,.2,3.6,-.58); M.ball(H(0,-.05,.52),.74,k,'head',(1.02,1.1,.42)); M.box(H(0,-.86,.42),(.85,.36,.07),k,'head',.03); M.cyl((-1.51,-.62,3.4),.05,5.6,wood(),'armL.R',n=8); [M.tube([(-1.51,-.62,6.1),(-1.51+.45*cos(q),-.62+.45*sin(q),6.35)],.035,k,'armL.R',n=4) for q in[i*pi/8 for i in range(16)]]; [M.flat([(s*.35+.12*cos(q),HC.z-.25+.07*sin(q)) for q in[i*pi/5 for i in range(10)]],-HY-.009,k,'head') for s in(-1,1)]; scarf(M,mat('soots',(.35,.33,.34),.9),.17)
def cook(M,n,h,sk): c=mat(n+'_happi',(.10,.12,.36),.8); w=white(); [M.box((s*.60,-.02,3.0),(.92,1.12,2.08),c,'torso',.06) for s in(-1,1)]; [M.box((s*.22,-.60,3.1),(.12,.05,1.9),w,'torso',.01,rot=RY(-s*.10)) for s in(-1,1)]; M.box((0,-.60,1.75),(1.5,.08,1.0),w,'torso',.03); belt(M,2.25,red(),red(),2.12); M.tube([H(sin(q)*.70,-cos(q)*.68,.30) for q in[i*pi/14 for i in range(29)]],.10,w,'head',n=8,flat=.55); M.ball(H(0,.72,.3),.15,w,'head'); [M.tube([H(s*.05,.75,.3),H(s*.25,.95,.05)],[.06,.09],w,'head',n=6,flat=.4) for s in(-1,1)]; cuffs(M,w,3.0,1,.12); stache(M,h,0,.3)
def automaton(M,n,h,sk):   # a brass citizen, wound up every morning
    b=brass(); k=dark(); g=glowc(); M.box(H(0,0,0),(1.33,1.28,1.24),b,'head',.10); M.box(H(0,-.645,-.04),(1.0,.06,.78),k,'head',.06); [M.cyl(H(s*.27,-.70,.05),.17,.10,g,'head',axis='Y',n=18) for s in(-1,1)]; [M.box(H(-.3+.15*i,-.69,-.30),(.09,.05,.12),g if i%2 else b,'head',.01) for i in range(5)]; [M.cyl(H(s*.70,0,0),.26,.16,k,'head',axis='X',n=16) for s in(-1,1)]; M.cyl(H(0,0,.86),.05,.6,k,'head',n=8); M.ball(H(0,0,1.22),.14,mat('lampglow',(1,.7,.35),.4,emit=8),'head'); M.box((0,0,3.0),(2.06,1.10,2.05),b,'torso',.12); M.cyl((0,-.58,3.15),.52,.08,k,'torso',axis='Y',n=22); gear(M,(-.1,-.64,3.22),.26,gold(),'torso'); gear(M,(.22,-.65,2.98),.17,steel(),'torso',n=7); M.tube([(0,.6,3.1),(0,1.1,3.1)],.08,k,'torso',n=8); [M.ball((s*.32,1.15,3.1),.28,gold(),'torso',(1,.3,.8)) for s in(-1,1)]
    for S,s in sides: M.cyl((s*1.51,0,3.98),.62,.14,k,'armU.'+S,n=16); M.box((s*1.51,0,2.55),(1.12,1.12,.50),k,'armL.'+S,.08); M.box((s*1.51,0,2.86),(1.16,1.16,.08),gold(),'armL.'+S,.01); M.box((s*.505,0,.72),(1.08,1.10,.86),b,'legL.'+S,.08); [M.ball((s*1.51+x,-.52,3.4),.055,k,'armU.'+S) for x in(-.3,.3)]
def postman(M,n,h,sk): c=mat(n+'_post',(.12,.30,.62),.75); [M.box((s*.52,-.02,3.0),(1.01,1.12,2.06),c,'torso',.07) for s in(-1,1)]; buttons(M,gold(),4,0,3.6,-.62); M.box((1.15,-.35,1.9),(.55,1.2,.95),leather(),'torso',.08); [M.box((1.15,-.55+.18*i,2.42),(.40,.05,.30),linen(),'torso',.01,rot=RX(.2*(i-1))) for i in range(4)]; M.tube([(-.85,-.62,3.9),(.1,-.66,3.1),(1.1,-.60,2.3)],.07,leather(),'torso',n=6); M.cyl(H(0,0,.64),.67,.34,c,'head',n=24); M.box(H(0,-.78,.50),(.9,.42,.07),dark(),'head',.03,rot=RX(.22)); M.cyl(H(0,-.68,.68),.13,.05,gold(),'head',axis='Y',n=6); belt(M,2.12,leather(),gold()); cuffs(M,gold())
def witch(M,n,h,sk): p=mat(n+'_robe',(.16,.09,.34),.8); skirt(M,p,2.0,1.6,mat('starsilver',(.8,.8,.95),.3,metal=.5)); M.box((0,0,3.0),(2.05,1.06,2.03),p,'torso',.08); M.cyl(H(0,0,.56),1.18,.08,p,'head',n=28); M.tube([H(0,0,.55),H(.02,.05,1.1),H(.12,.2,1.6),H(.42,.35,1.9),H(.72,.35,1.8)],[.64,.46,.28,.15,.02],p,'head',n=14); M.cyl(H(0,0,.68),.66,.16,mat('starsilver',(1,1,1)),'head',n=24); [M.box((-.6+.4*i,-.56,3.5-.45*(i%2)),(.16,.04,.16),mat('starsilver',(1,1,1)),'torso',.01,rot=RY(pi/4)) for i in range(4)]; M.ball((1.51,-.66,2.2),.34,glowc(),'armL.L'); cuffs(M,mat('starsilver',(1,1,1)))
def bunny(M,n,h,sk): f=mat(n+'_plush',(.93,.80,.86),.95,sheen=.6); p=mat('plushin',(.95,.45,.58),.9); M.box(H(0,.14,.10),(1.52,1.30,1.42),f,'head',.24); [M.box(H(0,-.56,z),(1.42,.24,.20),f,'head',.09) for z in(.66,-.62)]; [M.box(H(s*.68,-.56,.02),(.18,.24,1.3),f,'head',.08) for s in(-1,1)]; [M.tube([H(s*.36,.1,.75),H(s*.44,.12,1.35),H(s*(.44+.32*(s>0)),.1,1.85-.35*(s>0))],[.17,.22,.08],f,'head',n=8,flat=.5) for s in(-1,1)]; [M.tube([H(s*.36,-.0,.85),H(s*.44,.01,1.32)],[.08,.12],p,'head',n=8,flat=.3) for s in(-1,1)]; M.box((0,0,3.0),(2.10,1.12,2.06),f,'torso',.16); M.ball((0,-.45,2.8),.62,p,'torso',(1,.4,1)); M.ball((0,.7,2.2),.3,white(),'torso'); cuffs(M,p); M.ball(H(0,-.72,.66),.09,p,'head')
def raincoat(M,n,h,sk): y=mat(n+'_rain',(.10,.62,.60),.3); M.box((0,0,3.0),(2.08,1.10,2.05),y,'torso',.12); skirt(M,y,.95,1.35); buttons(M,white(),4,0,3.6,-.60); M.ball(H(0,.30,.16),.88,y,'head',(.98,.92,.98)); M.tube([H(.72*sin(q),-.50,.06+.70*cos(q)) for q in[i*pi/14 for i in range(29)]],.09,y,'head',n=7); boots(M,mat('yboot',(.98,.72,.04),.3),.7); cuffs(M,white(),2.4,1,.1)
def propkid(M,n,h,sk): cs=[(.95,.30,.10),(.98,.85,.72),(.10,.50,.72)]; [M.box((0,0,2.3+.5*i),(2.04,1.04,.24),mat('pk%d'%(i%3),cs[i%3],.8),'torso',.03) for i in range(4)]; M.ball(H(0,.02,.40),.75,mat('pk0',cs[0],.8),'head',(1,1,.75)); M.box(H(0,-.80,.36),(.8,.45,.07),mat('pk2',cs[2],.8),'head',.03); M.cyl(H(0,0,1.04),.04,.25,dark(),'head',n=6); [M.box(H(s*.38,0,1.16),(.7,.18,.04),mat('pk2',cs[2],.8),'head',.02,rot=RX(.3*s)) for s in(-1,1)]; [M.box((s*.66,-.54,3.4),(.16,.07,1.1),mat('pk2',cs[2],.8),'torso',.02) for s in(-1,1)]
_A,_B,_C,_D2,_E=(.93,.70,.57),(.80,.54,.38),(.60,.37,.23),(.36,.21,.13),(.97,.80,.70)
PEOPLE=[(_B,(.62,.5,.36),(.22,.16,.11),'under',(.30,.12,.04),(.2,.3,.1),1,pilot),(_A,(.86,.80,.68),(.26,.2,.16),'under',(.62,.60,.58),(.15,.1,.05),0,tinker),(_D2,(.10,.34,.38),(.08,.1,.12),'under',(.02,.015,.012),(.14,.08,.03),1,lamplighter),(_E,(.95,.88,.74),(.34,.12,.08),'under',(.85,.42,.10),(.1,.4,.25),1,porter),(_C,(.92,.92,.9),(.05,.16,.42),'under',(.06,.03,.02),(.2,.1,.04),1,sailor),
 (_A,(.48,.14,.50),(.86,.62,.88),'long',(.92,.74,.36),(.1,.35,.6),1,dame),(_B,(.78,.30,.12),(.14,.20,.30),'under',(.42,.18,.06),(.1,.2,.3),1,miner),(_C,(.92,.92,.9),(.12,.14,.22),'braids',(.04,.02,.02),(.2,.1,.05),1,student),(_E,(.06,.055,.06),(.09,.08,.09),'under',(.55,.30,.12),(.1,.3,.5),1,sweep),(_A,(.92,.92,.9),(.10,.12,.36),'under',(.02,.02,.025),(.12,.07,.03),0,cook),
 ((.86,.46,.16),(.86,.46,.16),(.10,.09,.10),None,(.04,.04,.05),(.2,.85,1),1,automaton),(_D2,(.12,.30,.62),(.10,.14,.26),'under',(.02,.015,.015),(.12,.06,.03),1,postman),(_E,(.16,.09,.34),(.10,.06,.22),'long',(.40,.10,.48),(.35,.1,.6),1,witch),(_C,(.86,.42,.10),(.30,.14,.08),'updo',(.05,.02,.015),(.15,.07,.03),1,dame),(_B,(.32,.36,.18),(.16,.14,.10),'under',(.10,.05,.03),(.1,.2,.1),1,pilot),(_E,(.90,.90,.92),(.16,.12,.10),'pony',(.75,.22,.06),(.1,.5,.3),1,tinker),
 (_A,(.93,.80,.86),(.93,.80,.86),None,(.5,.25,.1),(.4,.15,.2),1,bunny),(_C,(.10,.62,.60),(.12,.2,.3),'under',(.05,.03,.02),(.15,.08,.03),1,raincoat),(_B,(.98,.85,.72),(.10,.20,.40),'under',(.25,.10,.04),(.1,.3,.5),0,propkid),(_E,(.92,.92,.9),(.42,.10,.10),'curly',(.90,.62,.22),(.1,.4,.6),1,student)]
def npc(i):
    sk,top,pt,hair,hc,eye,sl,wear=PEOPLE[i]; n='NPC%d'%i
    if wear is dame and i==13:   # her own colours
        mat(n+'_gown',(.80,.30,.05),.55,sheen=.5); mat(n+'_gown2',(.98,.84,.55),.7)
    if wear is student and i==19: mat(n+'_blazer',(.42,.08,.10),.75)
    if wear is pilot and i==14: mat(n+'_cap',(.10,.16,.10),.6)
    def x(M):
        m=mat(n+'_hair',hc,.5); s=mat(n+'_skin',sk,.5)
        if hair: hairdo(M,m,hair,i)
        if hair=='under' and wear is not pilot: M.box(H(0,-.005,.42),(1.262,1.262,.40),m,'head',.05)
        if wear not in(automaton,bunny,raincoat,pilot): ears(M,s)
        if wear is not automaton: nose(M,s)
        wear(M,n,m,s)
    return make(n,skin=sk,top=top,pants=pt,shoe=[(.16,.08,.04),(.05,.05,.06),(.3,.12,.08)][i%3],hair=None,haircol=hc,eye=eye,extra=x,seed=i,sleeve=sl)
