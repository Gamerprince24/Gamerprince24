"""The people of the second film. Same rig as chars.py, everybody a different person: own body, hair, hat, clothes, trade."""
import random,math
from chars import *
from chars import _limb,_shell
sin,cos,pi=math.sin,math.cos,math.pi
RY=lambda a:Matrix.Rotation(a,4,'Y'); RX=lambda a:Matrix.Rotation(a,4,'X'); RZ=lambda a:Matrix.Rotation(a,4,'Z')
gold=lambda:mat('gold',(1,.62,.12),.25,metal=.9); steel=lambda:mat('steel',(.55,.58,.65),.3,metal=.7); leather=lambda:mat('leather',(.2,.09,.04),.55); dark=lambda:mat('iron',(.04,.04,.05),.4,metal=.6); linen=lambda:mat('linen',(.86,.8,.68),.85); wood=lambda:mat('spear',(.25,.14,.07),.8); red=lambda:mat('redcloth',(.7,.04,.05),.75)
H=lambda x,y,z:HC+V((x,y,z))
sides=(('L',1),('R',-1))
# ---- shared tailoring
def belt(M,z=2.12,m=None,b=None,w=2.08): M.box((0,0,z),(w,1.14,.26),m or leather(),'torso',.04); M.box((0,-.57,z),(.4,.06,.32),b or gold(),'torso',.03); M.box((0,-.6,z),(.2,.05,.14),dark(),'torso',.01)
def cuffs(M,m,z=2.42,b=1.0,h=.2):
    for S,s in sides: M.box((s*(1.01+.5*b),0,z),(b+.1,b+.1,h),m,'armL.'+S,.05)
def boots(M,m,h=.8,trim=None):
    for S,s in sides:
        M.box((s*.505,-.02,.16+h/2),(1.06,1.1,h),m,'legL.'+S,.08); M.box((s*.505,-.02,.16+h),(1.12,1.16,.16),trim or m,'legL.'+S,.05); M.box((s*.505,-.62,.2),(.94,.26,.26),m,'legL.'+S,.1)
        for z in(.36,.62): M.box((s*.505,-.59,z),(.6,.04,.06),trim or dark(),'legL.'+S,.01)
def collar(M,m,h=.24,r=.62): 
    for s in(-1,1): M.box((s*.36,-.34,4.0),(.62,.34,h),m,'torso',.05,rot=RY(-s*.3)@RX(-.3)); M.box((s*.5,.1,4.06),(.3,.95,h),m,'torso',.05,rot=RY(-s*.3))
def buttons(M,m,n=4,x=0,z0=3.6,y=-.55,st=.34): [M.ball((x,y,z0-i*st),.06,m,'torso') for i in range(n)]
def ears(M,sk):
    for s in(-1,1): M.ball(H(s*.65,.02,-.06),.15,sk,'head',(.5,.8,1.1))
def nose(M,sk,r=.085): M.ball(H(0,-.63,-.12),r,sk,'head',(1,.9,.9))
def blush(M,c=(.95,.32,.28)):
    m=mat('blush%.2f'%c[0],c,.9)
    for s in(-1,1): M.flat([(s*.42+.095*cos(a),HC.z-.2+.055*sin(a)) for a in[i*pi/6 for i in range(12)]],-HY-.008,m,'head')
def belly(M,m,r=.95,z=2.75): M.ball((0,-.22,z),r,m,'torso',(1.02,.75,.95))
def skirt(M,m,h=1.75,r=1.62,trim=None,n=18):   # pleated, hangs from the waist
    vs=[];k=6
    for j in range(k):
        t=j/(k-1)
        for i in range(n*2): a=pi*i/n; q=(1.02+(r-1.02)*t**.8)*(1+.055*t*(1 if i%2 else -1)); vs.append((sin(a)*q,cos(a)*q*.72,2.25-h*t))
    N=n*2; M.add(vs,[[j*N+i,(j+1)*N+i,(j+1)*N+(i+1)%N,j*N+(i+1)%N] for j in range(k-1) for i in range(N)]+[list(range((k-1)*N,k*N))],m,'torso',True)
    if trim: M.tube([(sin(a)*r,cos(a)*r*.72,2.25-h) for a in[2*pi*i/36 for i in range(37)]],.06,trim,'torso',n=6)
def glasses(M,m=None):
    m=m or gold()
    for s in(-1,1): M.tube([H(s*.27+.2*cos(a),-.66,-.02+.2*sin(a)) for a in[i*pi/10 for i in range(21)]],.022,m,'head',n=5); M.box(H(s*.62,-.32,.02),(.03,.66,.04),m,'head',0)
    M.box(H(0,-.66,.02),(.16,.03,.03),m,'head',0)
def beard(M,m,L=.6,w=.5,seed=1):
    r=random.Random(seed)
    for i in range(17): x=-w+2*w*i/16; q=L*(1-.55*(x/w)**2)*r.uniform(.8,1.1); M.tube([H(x,-.6,-.36+.22*abs(x/w)),H(x*.95,-.72,-.5-q*.4),H(x*.6,-.66,-.5-q)],[.09,.1,.015],m,'head',n=6)
def stache(M,m,curl=0,w=.34):
    for s in(-1,1): M.tube([H(s*.03,-.67,-.2),H(s*w*.55,-.7,-.24),H(s*w,-.67,-.2),H(s*(w+.14),-.64,-.1+curl*.12),H(s*(w+.08),-.64,.0+curl*.12)][:5 if curl else 3],[.07,.075,.05,.03,.015][:5 if curl else 3],m,'head',n=7)
def hairdo(M,m,kind,seed=0):   # strands laid over the skull, so no two heads match
    r=random.Random(seed)
    def lock(a,e0,e1,w,off,sw=0,fl=0):
        P=[_shell(a+sw*t+.1*sin(t*5+a*7),e0+(e1-e0)*t,off+.07*sin(t*pi)+fl*t*t) for t in[i/6 for i in range(7)]]; M.tube(P,[w*q for q in(.6,.95,1,.95,.8,.55,.08)],m,'head',n=6,flat=.5,up=lambda p:(p-HC).normalized())
    def cap(front=.42,back=-.5,off=.06):
        n,k=30,7; vs=[_shell(2*pi*i/n,pi/2+((front+(back-front)*(1-cos(2*pi*i/n))/2)-pi/2)*j/k,off) for j in range(k+1) for i in range(n)]; M.add(vs,[[j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n] for j in range(k) for i in range(n)],m,'head',True)
    def strands(n,front,side,back,w=.11,sw=0,fl=.05,off=.08):
        for k in range(2):
            for i in range(n): a=2*pi*(i+.5*k)/n; a=(a+pi)%(2*pi)-pi; e=(front if abs(a)<.8 else side if abs(a)<1.9 else back)+r.uniform(-.1,.06); lock(a,1.35-.35*k,e,w,off+.05*(1-k),sw,fl)
    if kind=='curly': cap(); [M.ball(_shell(r.uniform(-pi,pi),e,.08),r.uniform(.15,.24),m,'head') for e in[r.uniform(.5,1.5) for _ in range(40)]]; [M.ball(_shell(a,r.uniform(-.4,.5),.1),r.uniform(.15,.22),m,'head') for a in[r.choice((-1,1))*r.uniform(1.3,pi) for _ in range(34)]]
    elif kind=='wig':
        cap(.5,-.6,.1); [M.tube([H(s*.68,-.35+.33*j,.32-.3*k),H(s*.95,-.35+.33*j,.32-.3*k)],.17,m,'head',n=12) for s in(-1,1) for j in range(3) for k in range(3)]; [M.ball(_shell(a,.75,.08),.24,m,'head') for a in[i*pi/7-pi for i in range(14)]]; M.tube([H(0,.7,-.2),H(0,.85,-.7),H(0,.8,-1.2)],[.2,.24,.05],m,'head'); M.box(H(0,.95,-.42),(.6,.12,.24),dark(),'head',.05)
    elif kind in('under','under_pony'):   # what shows below a hat
        for k in range(2): [lock((i+.5*k)*2*pi/22-pi,.32,r.uniform(.08,.2) if abs((i+.5*k)*2*pi/22-pi)<.8 else r.uniform(-.55,-.3),.12,.05+.04*k) for i in range(22)]
        if kind=='under_pony': M.tube([H(0,.6,.1),H(0,1.0,.1),H(.05,1.15,-.4),H(.1,1.0,-1.1)],[.16,.24,.22,.02],m,'head',n=10); M.tube([H(0,.7,.1),H(0,.8,.1)],.2,red(),'head',n=10)
    elif kind=='pony': cap(); strands(16,.5,.25,-.2); M.tube([H(0,.6,.5),H(0,1.0,.55),H(.05,1.2,.0),H(.1,1.05,-.7),H(.15,1.15,-1.2)],[.16,.26,.27,.2,.02],m,'head',n=10); M.tube([H(0,.72,.52),H(0,.82,.54)],.22,red(),'head',n=10)
    elif kind=='braids':
        cap(); strands(16,.45,-.1,-.5)
        for s in(-1,1): [M.ball(H(s*(.72+.05*sin(j)),-.12-.05*j,-.3-.2*j),.17-.012*j,m,'head',(1,1,.9)) for j in range(7)]; M.ball(H(s*.74,-.47,-1.68),.12,red(),'head')
    elif kind=='bun': cap(); strands(18,.5,.2,-.3); M.ball(H(0,.35,.85),.36,m,'head'); M.tube([H(.36*cos(a),.35+.36*sin(a),.72) for a in[i*pi/8 for i in range(17)]],.08,m,'head',n=6)
    elif kind=='updo': cap(); strands(18,.5,.1,-.2); [M.ball(H(.32*sin(j*2.4)*(1-j/16),.1+.3*cos(j*2.4)*(1-j/16),.72+j*.07),.3-.012*j,m,'head') for j in range(14)]
    elif kind=='long': cap(.42,-.7); strands(20,.35,-.5,-.85,.13); [M.tube([H(x,.55,-.3),H(x*1.15,.68,-.95),H(x*1.2,.62,-1.6+r.uniform(-.2,.1))],[.15,.16,.02],m,'head',n=7) for x in[-.6+.15*i for i in range(9)]]
    elif kind=='mohawk':
        [M.tube([H(r.uniform(-.06,.06),-.5+i*.1,.5),H(r.uniform(-.1,.1),-.56+i*.115,.95),H(r.uniform(-.08,.08),-.6+i*.14,1.35-.5*abs(i/11-.45))],[.17,.12,.01],m,'head',n=6,smooth=False) for i in range(12)]
    elif kind=='fringe': [lock(s*a,.25,-.45,.12,.05) for s in(-1,1) for a in[1.35+.2*i for i in range(10)]]
    elif kind=='swept': cap(); strands(20,.3,.0,-.4,.12,.45,.1)
    elif kind=='short': cap(); strands(18,.5,.3,-.1,.12)
def book(M,c,col,b='torso',rot=None): R=rot or Matrix(); M.box(c,(.62,.2,.8),mat('book%.2f'%col[0],col,.6),b,.03,rot=R); M.box(V(c)+R.to_3x3()@V((.03,0,0)),(.6,.14,.74),linen(),b,.01,rot=R)
def scarf(M,m,r=.2): M.tube([(sin(a)*.76,-cos(a)*.56+.02,4.04-.1*cos(a)) for a in[i*2*pi/28 for i in range(29)]],r,m,'torso',n=10)
def brim(M,m,r=1.0,z=.6,tilt=0,h=.45,top=.5,band=None): R=RX(tilt); M.cyl(H(0,0,z),r,.08,m,'head',n=28); M.cyl(H(0,0,z+h/2),.62,h,m,'head',r2=top,n=24); band and M.cyl(H(0,0,z+.1),.65,.13,band,'head',n=24)

# ---- the hero, remade: snow-white hair, a long red scarf, the coat of someone who keeps the books of the whole town
def hero():
    def x(M):
        ct=mat('hero_coat',(.022,.026,.045),.7,sheen=.3); ln=mat('hero_lining',(.42,.02,.035),.7); sv=mat('silver',(.72,.7,.8),.28,metal=.6); vn=mat('hero_vein',(.05,.05,.06),.35); hp=mat('hp',(.012,.012,.016),.25); sc=mat('hero_scarf',(.6,.012,.02),.8,sheen=.3); lt=mat('hero_strap',(.13,.06,.035),.5); sh=mat('hero_shirt',(.62,.64,.7),.85); rt=mat('hero_undercut',(.012,.011,.016),.6)
        sk=mat('Hero_skin',(.86,.62,.56),.5)
        for S,s in sides:
            x=s*1.51; aw=_limb(3.0,'armU.'+S,'armL.'+S); tw=tailw(S)
            M.box((s*.78,-.03,3.0),(.52,1.16,2.1),ct,'torso',.06); M.box((s*.52,-.625,3.0),(.035,.03,2.0),sv,'torso',0); M.box((s*.62,-.66,3.62),(.36,.07,.62),ct,'torso',.03,rot=RY(s*.32)); M.box((s*.62,-.7,3.62),(.3,.02,.54),ln,'torso',0,rot=RY(s*.32))   # open coat, lapels
            [M.ball((s*.86,-.63,3.2-.4*i),.055,sv,'torso') for i in range(3)]; M.box((s*.8,-.64,2.42),(.4,.05,.24),ct,'torso',.03); M.box((s*.8,-.675,2.52),(.42,.03,.05),sv,'torso',0)
            sheet(M,((s*.02,s*1.1,.56,2.25),(s*.12,s*1.5,1.05,.30)),.07,ct,tw,11); sheet(M,((s*.06,s*1.02,.52,2.2),(s*.18,s*1.42,1.0,.38)),.02,ln,tw,11); sheet(M,((s*.62,s*1.12,-.5,2.2),(s*.8,s*1.5,-.62,.55)),.05,ct,tw); M.tube([(s*1.1,.6,2.2),(s*1.27,.82,1.3),(s*1.5,1.1,.32)],.03,sv,tw,n=6)
            M.box((x,0,3.78),(1.14,1.14,.46),ct,'armU.'+S,.12); M.box((x,0,3.52),(1.16,1.16,.05),sv,'armU.'+S,0); cross(M,(x+s*.0,-.585,3.76),.3,sv,'armU.'+S)
            M.box((x,0,2.68),(1.13,1.13,.34),ct,'armL.'+S,.06); M.box((x,0,2.84),(1.17,1.17,.06),sv,'armL.'+S,.01); [M.ball((x+s*.0+q,-.6,2.68),.045,sv,'armL.'+S) for q in(-.25,0,.25)]; M.box((x,0,2.185),(1.03,1.03,.43),mat('glove',(.03,.03,.036),.5),'armL.'+S,.06); M.box((x,-.53,2.24),(.5,.03,.2),vn,'armL.'+S,.01)
            M.cyl(H(s*.72,0,-.1),.36,.2,hp,'head',axis='X',n=28); M.cyl(H(s*.85,0,-.1),.3,.1,hp,'head',axis='X',n=28); M.tube([H(s*.87,cos(a)*.3,-.1+sin(a)*.3) for a in[i*pi/14 for i in range(29)]],.024,sc,'head',n=6); cross(M,H(s*.92,0,-.1),.34,sv,'head','X')
            M.box((s*.505,-.52,1.42),(.5,.04,.03),lt,'legU.'+S,0); M.box((s*.505,0,1.5),(1.04,1.04,.12),lt,'legU.'+S,.02)
        M.tube([H(cos(a)*.78,0,-.05+sin(a)*.88) for a in[i*pi/16 for i in range(17)]],.055,hp,'head')
        M.box((0,-.5,3.0),(1.0,.1,1.95),sh,'torso',.03); [M.ball((0,-.57,3.35-i*.33),.045,sv,'torso') for i in range(4)]; [M.box((0,-.565,2.3+i*.02),(.9,.02,.02),sv,'torso',0) for i in range(1)]
        belt(M,2.12,lt,sv,2.04); boots(M,mat('hero_boot',(.02,.02,.026),.45),.86,sv)
        # the tools of a paymaster: ledger on the hip, coin purse, coins on a chain
        book(M,(1.13,-.1,1.86),(.33,.03,.04),'torso',RZ(pi/2)); M.box((1.24,-.1,1.86),(.03,.3,.34),gold(),'torso',.01); M.ball((-.98,-.52,1.82),.27,lt,'torso',(1,.8,1)); M.cyl((-.98,-.52,2.06),.12,.14,gold(),'torso',n=10); M.tube([(-.75,-.6,2.05),(-.45,-.64,1.78),(-.1,-.63,2.02)],.02,gold(),'torso',n=6); [M.cyl((-.62+.2*i,-.66,1.84-.05*(i%2)),.09,.03,gold(),'torso',axis='Y',n=14) for i in range(3)]
        M.tube([(-.75,-.63,3.95),(.1,-.68,3.0),(.95,-.6,2.2)],.05,lt,'torso',n=6,flat=.5)
        # scarf: two thick wraps, one long tail each side of the back
        scarf(M,sc,.25); M.tube([(sin(a)*.8,-cos(a)*.62+.02,3.86-.12*cos(a)) for a in[i*2*pi/28 for i in range(29)]],.17,sc,'torso',n=10)
        for S,s,L in(('L',1,.35),('R',-1,.85)):
            sheet(M,((s*.12,s*.62,.78,3.95),(s*.3,s*.95,1.35,L)),.07,sc,lambda p,S=S:{'torso':1-min(1,max(0,(3.6-p.z)/1.4)),'tail.'+S:min(1,max(0,(3.6-p.z)/1.4))*(1-min(1,max(0,(1.6-p.z)/.8))),'tip.'+S:min(1,max(0,(3.6-p.z)/1.4))*min(1,max(0,(1.6-p.z)/.8))},14)
            [M.box((s*(.34+.13*i),1.38,L-.06),(.07,.07,.26),sc,'tip.'+S,.02) for i in range(5)]; M.box((s*.61,1.27,L+.42),(.62,.12,.07),sv,'tip.'+S,.01)
        cross(M,(0,-.80,3.62),.3,sv,'torso')
        # white hair over a black undercut, one black streak, a silver clip
        for i in range(26): a=1.1+(2*pi-2.2)*i/25; M.tube([_shell(a,.15,.05),_shell(a,-.25,.08),_shell(a,-.62,.05)],[.12,.12,.02],rt,'head',n=6,flat=.5)
        M.tube([H(.2,-.42,.78),H(.36,-.78,.5),H(.46,-.80,.22),H(.55,-.72,.02)],[.1,.13,.09,.01],rt,'head',n=7,flat=.5)
        [M.box(H(-.47,-.74,.2+.1*i),(.24,.04,.045),sv,'head',.01,rot=RY(.5)) for i in range(2)]
    return make('Hero',skin=(.86,.62,.56),top=(.022,.026,.045),pants=(.045,.048,.06),shoe=(.015,.015,.02),hair='messy',haircol=(.62,.64,.72),eye=(.02,.34,.42),brow=(.10,.10,.13),extra=x,sleepy=1,tails=True)

def mayor():   # powdered wig, monocle, belly, ermine and far too much gold
    def x(M):
        g=gold(); v=mat('velvet',(.36,.012,.03),.75,sheen=.6); f=mat('fur',(.9,.88,.82),.9); k=dark(); w=linen(); jw=[mat('jewel%d'%i,c,.1,metal=.1) for i,c in enumerate([(.8,.02,.05),(.02,.3,.85),(.02,.55,.2)])]; hm=mat('Mayor_hair',(.86,.84,.8),.5); sk=mat('Mayor_skin',(.86,.52,.4),.5)
        belly(M,w,1.02,2.72); [M.box((s*.78,-.1,3.02),(.56,1.3,2.06),v,'torso',.1) for s in(-1,1)]; [M.tube([(s*.52,-.75,3.95),(s*.56,-.98,2.9),(s*.62,-.8,2.02)],.05,g,'torso',n=6) for s in(-1,1)]; [M.ball((0,-1.0+.03*abs(i-1.5)**2,3.25-.32*i),.075,g,'torso') for i in range(4)]
        [M.tube([(s*.08,-.66,3.95-.13*j),(s*.3,-.78,3.86-.13*j),(s*.12,-.8,3.78-.13*j)],[.1,.1,.03],w,'torso',n=6) for s in(-1,1) for j in range(4)]                 # lace
        M.tube([(-1.02,-.72,3.75),(-.2,-1.04,2.95),(.9,-.86,2.2)],.13,mat('sash',(.05,.16,.5),.6),'torso',n=6,flat=.4); [M.cyl((.78-.2*i,-.80,3.35),.13,.06,g,'torso',axis='Y',n=6) for i in range(3)]; [M.box((.78-.2*i,-.79,3.56),(.12,.04,.24),jw[i],'torso',.01) for i in range(3)]; belt(M,2.1,k,g,2.16)
        sheet(M,((-1.25,1.25,.66,4.0),(-1.75,1.75,1.5,.10)),.1,v,'torso',12); [M.ball((-1.72+.215*i,1.5,.14),.2,f,'torso') for i in range(17)]
        for i in range(26): a=2*pi*i/26; M.ball((sin(a)*1.02,-cos(a)*.66+.04,3.98-.10*cos(a)),.24,f,'torso')
        for i in range(11): a=2*pi*(i+.4)/11; M.ball((sin(a)*1.06,-cos(a)*.76+.04,4.12-.1*cos(a)),.055,k,'torso')
        M.tube([(-.8,-.8,3.75),(-.42,-1.0,3.25),(0,-1.1,3.05),(.42,-1.0,3.25),(.8,-.8,3.75)],.06,g,'torso'); M.cyl((0,-1.13,2.9),.27,.09,g,'torso',axis='Y',n=20); M.ball((0,-1.18,2.9),.14,jw[0],'torso')
        for S,s in sides:
            M.box((s*1.53,0,3.92),(1.24,1.24,.2),g,'armU.'+S,.06); [M.tube([(s*1.53+.56*sin(a),.56*cos(a),3.85),(s*1.53+.62*sin(a),.62*cos(a),3.55)],.05,g,'armU.'+S,n=5) for a in[i*pi/8 for i in range(16)]]
            M.box((s*1.53,0,2.62),(1.16,1.16,.4),v,'armL.'+S,.08); M.box((s*1.53,0,2.82),(1.2,1.2,.07),g,'armL.'+S,.01); [M.box((s*1.53,0,2.4),(1.12,1.12,.09),w,'armL.'+S,.04)]; [M.tube([(s*1.53-.33+.3*j,-.54,2.12),(s*1.53-.2+.3*j,-.58,2.12)],.07,g,'armL.'+S,n=6) for j in range(3)]; [M.ball((s*1.53-.26+.3*j,-.62,2.12),.07,jw[j],'armL.'+S) for j in range(3)]
            M.box((s*.505,0,1.02),(1.03,1.03,.1),g,'legL.'+S,.02); M.box((s*.505,-.02,.62),(1.0,1.0,.75),w,'legL.'+S,.06); M.box((s*.505,-.66,.36),(.42,.12,.34),g,'legL.'+S,.04)
        hairdo(M,hm,'wig'); ears(M,sk); nose(M,sk,.13); blush(M); stache(M,mat('stache',(.22,.17,.15),.6),1,.36); M.tube([H(.27+.23*cos(a),-.68,-.02+.23*sin(a)) for a in[i*pi/12 for i in range(25)]],.03,g,'head',n=6); M.tube([H(.5,-.66,-.08),H(.64,-.62,-.5),H(.5,-.6,-.75)],.016,g,'head',n=5)
        M.cyl(H(0,0,.84),.66,.3,g,'head',n=28); M.ball(H(0,0,1.02),.56,v,'head',(1,1,.7)); [M.cyl(H(0,0,z),.70,.07,f if z<.75 else g,'head',n=28) for z in(.7,.98)]
        for i in range(8): a=i*pi/4; p=H(sin(a)*.64,-cos(a)*.64,1.12); M.cyl(p,.16,.42,g,'head',r2=.02,n=4); M.ball(p+V((0,0,.26)),.08,g,'head'); M.ball(H(sin(a+.39)*.68,-cos(a+.39)*.68,.85),.09,jw[i%3],'head')
        M.tube([H(0,-.6*cos(a),1.0+.45*sin(a)) for a in[i*pi/8 for i in range(9)]],.07,g,'head',n=6); M.ball(H(0,0,1.56),.13,jw[0],'head'); cross(M,H(0,0,1.8),.32,g,'head')
    return make('Mayor',skin=(.86,.52,.4),top=(.36,.012,.03),pants=(.86,.8,.68),hair=None,haircol=(.86,.84,.8),eye=(.1,.24,.1),brow=(.22,.17,.15),extra=x)

def bully():   # green mohawk, broken nose, fur vest, more muscle than sense
    def x(M):
        k=leather(); st=mat('spike',(.6,.6,.65),.3,metal=.8); fu=mat('wolf',(.23,.17,.13),.95); sk=mat('Bully_skin',(.62,.36,.24),.5); tt=mat('tattoo',(.03,.10,.12),.7); r=random.Random(3)
        [M.ball((s*.5,-.42,3.45),.52,sk,'torso',(1,.5,.75)) for s in(-1,1)]; [M.ball((s*.26,-.46,2.85-.3*j),.2,sk,'torso',(1.1,.5,.7)) for s in(-1,1) for j in range(3)]
        for s in(-1,1):
            M.box((s*.84,.03,3),(.42,1.14,2.06),k,'torso',.08); [M.ball((s*(.72+r.uniform(-.1,.2)),r.uniform(-.55,.6),4.0+r.uniform(-.1,.12)),r.uniform(.2,.3),fu,'torso') for _ in range(9)]; [M.ball((s*.64,-.58,3.7-.3*i),.13,fu,'torso') for i in range(6)]
        for S,s in sides:
            x=s*1.585; aw=_limb(3.0,'armU.'+S,'armL.'+S); M.ball((x,-.05,3.45),.66,sk,'armU.'+S,(.95,1,.85)); [M.box((x,-.6,3.3-.16*i),(.75-.12*i,.03,.07),tt,'armU.'+S,0,rot=RY(s*.3)) for i in range(4)]
            M.box((x,0,2.52),(1.26,1.26,.5),k,'armL.'+S,.06); [M.cyl((x-.36+.36*i,-.7,2.52),.09,.24,st,'armL.'+S,axis='Y',r2=0,n=6) for i in range(3)]; [M.cyl((x+s*.7,-.3+.3*i,2.52),.09,.24,st,'armL.'+S,axis='X',r=.09,n=6) if 0 else M.ball((x+s*.63,-.3+.3*i,2.52),.09,st,'armL.'+S) for i in range(3)]; M.box((x,0,2.14),(1.2,1.2,.2),linen(),'armL.'+S,.05)
            M.box((s*.505,-.52,1.25),(.62,.1,.5),k,'legU.'+S,.06); M.ball((s*.505,-.6,1.25),.14,st,'legU.'+S)
        belt(M,2.12,k,st); M.ball((0,-.66,2.12),.26,mat('bone',(.85,.8,.68),.6),'torso',(1,.5,1)); [M.ball((s*.09,-.8,2.16),.06,tt,'torso') for s in(-1,1)]
        [M.tube([(s*.4,-.66,2.05),(s*.7,-.72,1.72),(s*1.02,-.45,2.0)],.045,st,'torso',n=6) for s in(-1,1)]; boots(M,k,.9,st); hairdo(M,mat('Bully_hair',(.12,.62,.08),.5),'mohawk'); ears(M,sk); [M.tube([H(-.72,.06*cos(a),-.2+.09*sin(a)) for a in[i*pi/6 for i in range(13)]],.025,gold(),'head',n=5)]
        nose(M,sk,.13); M.box(H(0,-.72,-.1),(.4,.05,.13),mat('plaster',(.92,.72,.52),.8),'head',.02); M.box(H(.36,-.63,.05),(.05,.03,.52),mat('scar',(.8,.35,.3),.7),'head',0,rot=RY(.25)); M.flat([(-.09,HC.z-.33),(-.09,HC.z-.42),(.0,HC.z-.42),(.0,HC.z-.33)],-HY-.013,mat('tooth',(1,.98,.9),.3),'head'); [M.ball(H(r.uniform(-.4,.4),-.6,-.5+r.uniform(-.08,.1)),.03,tt,'head') for _ in range(22)]
    return make('Bully',skin=(.62,.36,.24),top=(.62,.36,.24),pants=(.13,.10,.08),hair=None,haircol=(.12,.62,.08),eye=(.35,.12,.04),brow=(.05,.12,.03),extra=x,sleeve=0,bulk=1.15)

def baker():   # a round man in love with bread
    def x(M):
        w=mat('apron',(.93,.9,.84),.85); ck=mat('check_apron',(.75,.08,.07),.8); sk=mat('Baker_skin',(.93,.66,.52),.5); hm=mat('Baker_hair',(.45,.17,.05),.5); cr=mat('loaf0',(.8,.46,.16),.7)
        belly(M,w,1.12,2.66); M.box((0,-.5,1.55),(1.8,.16,.95),w,'torso',.05); [M.box((-.75+.3*i,-.6,1.55),(.12,.04,.93),ck,'torso',0) for i in range(6)]; [M.box((0,-.605,1.2+.25*i),(1.78,.03,.09),ck,'torso',0) for i in range(4)]
        [M.box((s*.62,-.52,3.65),(.16,.1,.7),w,'torso',.03) for s in(-1,1)]; M.box((0,-.98,2.45),(.8,.12,.4),ck,'torso',.05); [M.tube([(-.2+.2*i,-1.02,2.6),(-.22+.22*i,-1.02,3.0)],[.07,.09],cr,'torso',n=8) for i in range(3)]
        scarf(M,ck,.17); [M.tube([(s*.05,-.72,3.88),(s*.28,-.84,3.7),(s*.2,-.86,3.5)],[.06,.12,.02],ck,'torso',n=6) for s in(-1,1)]; r=random.Random(2)
        cuffs(M,w,2.95,1.0,.34); [M.ball((s*(1.51+r.uniform(-.4,.4)),-.5,2.5+r.uniform(-.35,.3)),r.uniform(.05,.12),w,'armL.'+S,(1,.2,1)) for S,s in sides for _ in range(6)]; M.cyl((1.15,-.3,1.7),.13,1.1,wood(),'torso',n=10); [M.cyl((1.15,-.3,z),.06,.3,wood(),'torso',n=8) for z in(1.05,2.35)]; belt(M,2.02,leather(),gold(),2.14)
        hairdo(M,hm,'fringe'); ears(M,sk); nose(M,sk,.16); blush(M,(.98,.38,.3)); stache(M,hm,1,.42); beard(M,hm,.18,.3,5)
        M.cyl(H(0,.02,.76),.62,.42,w,'head',n=24); [M.box(H(.62*sin(a),.02+.62*cos(a),.76),(.04,.04,.4),linen(),'head',0) for a in[i*pi/10 for i in range(20)]]; [M.ball(H(sin(a)*R,cos(a)*R+.02,z),q,w,'head') for R,z,q,n in((.46,1.18,.36,8),(.3,1.5,.36,6),(0,1.72,.34,1)) for a in[i*2*pi/n for i in range(n)]]
    return make('Baker',skin=(.93,.66,.52),top=(.25,.42,.68),pants=(.27,.18,.12),hair=None,haircol=(.45,.17,.05),eye=(.12,.22,.4),brow=(.45,.17,.05),extra=x)

def king():   # a crowned colossus of cracked black plate, curved horns, chains, a burning heart
    ey=mat('king_eye',(.75,.12,1),.3,emit=9)
    def x(M):
        a=mat('king_armor',(.045,.032,.07),.34,metal=.7); b=mat('king_plate',(.10,.075,.15),.3,metal=.75); c=mat('king_cape',(.035,.012,.06),.85); g=mat('king_rune',(.55,.06,.95),.4,emit=5); bn=mat('king_horn',(.16,.12,.2),.45); r=random.Random(9)
        for s in(-1,1):
            S='L' if s>0 else 'R'; sheet(M,((s*-.02,s*1.3,.7,3.95),(s*-.05,s*2.1,1.45,.10)),.08,c,tailw(S),14); [sheet(M,((s*(.1+.42*i),s*(.45+.42*i),1.35,.75),(s*(.2+.5*i),s*(.4+.5*i),1.6,-.0+.15*(i%2))),.05,c,'tip.'+S,5) for i in range(4)]
        M.box((0,-.06,3.2),(2.14,1.16,1.56),a,'torso',.14); [M.box((s*.52,-.68,3.55),(.95,.14,.62),b,'torso',.08,rot=RY(s*.22)) for s in(-1,1)]; [M.box((s*.42,-.66-.02*i,2.95-.27*i),(.86-.08*i,.16,.24),b,'torso',.05,rot=RY(-s*.16)) for s in(-1,1) for i in range(4)]
        M.cyl((0,-.72,3.3),.42,.14,b,'torso',axis='Y',n=8); M.cyl((0,-.8,3.3),.3,.08,g,'torso',axis='Y',n=6); [M.cyl((.52*sin(q),-.74,3.3+.52*cos(q)),.07,.3,bn,'torso',axis='Y',r2=0,n=5) for q in[i*pi/4 for i in range(8)]]
        for i in range(9): q=r.uniform(0,6.3); p=V((.45*cos(q),-.765,3.3+.42*sin(q))); d=V((cos(q)*.22+r.uniform(-.1,.1),0,sin(q)*.2)); M.tube([p,p+d,p+d*1.7+V((r.uniform(-.1,.1),0,.06))],[.03,.022,.004],g,'torso',n=4)                 # heat leaking through the plate
        belt(M,2.08,a,b,2.2); M.ball((0,-.72,2.06),.3,bn,'torso',(1,.55,1.05)); [M.ball((s*.11,-.88,2.1),.075,g,'torso') for s in(-1,1)]; sheet(M,((-.5,.5,-.66,2.0),(-.34,.34,-.74,.55)),.06,c,'torso'); M.box((0,-.75,1.35),(.07,.03,.9),g,'torso',0)
        for S,s in sides:
            x=s*1.58
            for j in range(3): M.box((x+s*.1*(2-j),0,4.02-.24*j),(1.62-.14*j,1.5-.1*j,.3),b if j%2==0 else a,'armU.'+S,.1,rot=RY(s*.2))
            [M.tube([(x+s*(.0+.33*i),-.2+.2*i,4.1),(x+s*(.15+.42*i),-.25+.2*i,4.55),(x+s*(.42+.48*i),-.25+.2*i,4.95-.1*i)],[.2,.13,.01],bn,'armU.'+S,n=7) for i in range(3)]
            M.box((x,0,2.55),(1.3,1.3,.8),a,'armL.'+S,.1); [M.box((x,-.68,2.78-.22*i),(.95-.14*i,.08,.15),b,'armL.'+S,.03) for i in range(3)]; M.box((x,-.735,2.55),(.09,.03,.55),g,'armL.'+S,0); [M.tube([(x-.36+.24*i,-.45,2.05),(x-.36+.24*i,-.62,1.82),(x-.34+.23*i,-.5,1.6)],[.12,.1,.01],bn,'armL.'+S,n=6) for i in range(4)]
            [M.tube([(x+.70*sin(q),.70*cos(q),2.2+.05*(i%2)),(x+.70*sin(q+.3),.70*cos(q+.3),2.2+.05*(i%2))],.07,mat('chain',(.3,.28,.34),.35,metal=.8),'armL.'+S,n=6) for i,q in enumerate([k*pi/8 for k in range(16)])]; [M.box((x+s*.66,.1,2.0-.2*i),(.09,.2,.22) if i%2 else (.2,.09,.22),mat('chain',(1,1,1)),'armL.'+S,.03) for i in range(5)]
            M.box((s*.52,-.03,1.62),(1.06,1.08,.6),b,'legU.'+S,.08); M.ball((s*.52,-.55,1.1),.32,b,'legL.'+S,(1,.6,1)); M.cyl((s*.52,-.78,1.1),.1,.26,bn,'legL.'+S,axis='Y',r2=0,n=5); M.box((s*.52,-.03,.62),(1.14,1.16,.8),a,'legL.'+S,.1); M.box((s*.52,-.63,.62),(.5,.06,.62),b,'legL.'+S,.03); M.box((s*.52,-.67,.62),(.06,.03,.45),g,'legL.'+S,0); [M.cyl((s*.52-.3+.3*i,-.72,.18),.13,.4,bn,'legL.'+S,axis='Y',r2=0,n=6) for i in range(3)]
            P=[H(s*(.55+.75*sin(t*2.2)),.08-.35*t*t,.42+t*1.75) for t in[i/12 for i in range(13)]]; M.tube(P,[(.27*(1-t)**.8+.012)*(1+.10*(k%2)) for k,t in enumerate([i/12 for i in range(13)])],bn,'head',n=9)
            M.box(H(s*.66,-.2,-.35),(.2,.95,.62),b,'head',.06,rot=RY(s*.12)); [M.cyl(H(s*(.16+.17*i),-.66,-.58),.05,.17,bn,'head',r2=0,n=4) for i in range(3)]
        M.box(H(0,-.1,-.63),(1.3,1.2,.18),b,'head',.05); M.cyl(H(0,0,.64),.74,.3,b,'head',n=10); M.box(H(0,-.68,.42),(.24,.12,.55),b,'head',.05); M.cyl(H(0,-.76,.5),.09,.06,g,'head',axis='Y',n=4)
        for i in range(9): q=i*2*pi/9; h=1.0 if i==0 else r.uniform(.5,.85); M.cyl(H(sin(q)*.64,-cos(q)*.64,.76+h/2),.17,h,b if i%2 else a,'head',r2=0,n=4)
        for i in range(8): q=i*pi/4+.3; M.tube([H(sin(q)*.95,-cos(q)*.95,1.35+.12*(i%3)),H(sin(q)*.98,-cos(q)*.98,1.62+.12*(i%3)),H(sin(q)*.95,-cos(q)*.95,1.85+.1*(i%3))],[.01,.09,.01],g,'head',n=4,smooth=False)     # crown shards that float
        M.box(H(0,.32,-.2),(1.55,1.1,1.55),c,'head',.18)
    return make('King',skin=(.07,.05,.1),top=(.04,.03,.06),pants=(.035,.025,.05),hair=None,haircol=(.02,.01,.03),eye=(.75,.12,1),extra=x,glow=9,bulk=1.12,eyemat=ey,tails=True)

# ---- twenty citizens: (skin, shirt, trousers, hair, hair colour, eyes, sleeves, clothes)
def _bard(M,n,h,sk): g=mat('green2',(.08,.42,.2),.75); brim(M,g,.95,.55,h=.3,top=.35,band=gold()); M.tube([H(.5,.1,.7),H(.85,.35,1.15),H(.95,.7,1.35)],[.05,.16,.01],red(),'head',n=6,flat=.3); M.ball((0,.72,2.9),.55,mat('lute',(.6,.3,.1),.4),'torso',(1,.4,1.2)); M.box((.3,.72,3.95),(.2,.12,1.5),wood(),'torso',.03,rot=RY(.35)); M.tube([(-.9,-.56,3.95),(.1,-.6,3.0),(1.0,-.5,2.3)],.06,leather(),'torso',n=6); belt(M); cuffs(M,gold()); boots(M,leather(),.7); stache(M,h,1,.26)
def _florist(M,n,h,sk): p=mat('rose',(.92,.42,.52),.8); skirt(M,p,1.6,1.55,linen()); M.box((0,-.55,2.85),(1.1,.08,1.2),linen(),'torso',.04); collar(M,linen()); belt(M,2.2,linen(),p); M.ball((1.51,-.62,2.0),.5,mat('basket',(.55,.34,.14),.9),'armL.L',(1,.8,.7)); [M.ball((1.51+.36*sin(i*2.4),-.62+.28*cos(i*2.4),2.4+.1*(i%3)),.17,mat('fl%d'%(i%3),[(.8,.15,.2),(.9,.7,.15),(.75,.3,.7)][i%3],.8),'armL.L') for i in range(9)]; [M.ball(_shell(-.9+i*.45,.95,.14),.12,mat('fl%d'%(i%3),(1,1,1)),'head') for i in range(5)]
def _gran(M,n,h,sk): sh=mat('shawl',(.5,.18,.42),.9); skirt(M,mat('granskirt',(.24,.2,.33),.85),1.85,1.6,linen()); sheet(M,((-1.1,1.1,.6,4.0),(-.5,.5,.72,2.4)),.1,sh,'torso'); [M.tube([(s*.95,-.4,4.0),(s*.5,-.66,3.4),(s*.1,-.68,2.9)],[.2,.24,.08],sh,'torso',n=7,flat=.5) for s in(-1,1)]; glasses(M,steel()); [M.box(H(s*.4,-.625,-.18-.06*i),(.14,.01,.012),mat('wrinkle',(.6,.35,.27),.8),'head',0) for s in(-1,1) for i in range(2)]; M.cyl((-1.51,-.62,1.5),.06,2.6,wood(),'armL.R',n=8); M.tube([(-1.51,-.62,2.75),(-1.51,-.62,3.0),(-1.51,-.4,3.1),(-1.51,-.25,2.95)],.07,wood(),'armL.R',n=7)
def _scholar(M,n,h,sk): rb=mat('robe1',(.1,.13,.34),.8); skirt(M,rb,2.0,1.35,gold()); [M.box((s*.8,-.05,3),(.5,1.16,2.05),rb,'torso',.06) for s in(-1,1)]; [M.box((s*.54,-.63,3),(.08,.04,2.0),gold(),'torso',0) for s in(-1,1)]; glasses(M); book(M,(1.51,-.7,2.3),(.5,.06,.05),'armL.L'); book(M,(1.55,-.72,2.55),(.05,.3,.2),'armL.L',RY(.1)); M.box(H(0,0,.8),(1.7,1.7,.08),rb,'head',.02,rot=RZ(.3)); M.cyl(H(0,0,.62),.6,.32,rb,'head',n=20); M.tube([H(0,0,.86),H(.8,-.3,.86),H(.85,-.32,.4)],.025,gold(),'head',n=5); beard(M,h,.5,.34,4)
def _merchant(M,n,h,sk): t=mat('turban',(.95,.62,.12),.8); [M.tube([H(sin(a)*(.74-.09*j),-cos(a)*(.74-.09*j),.42+.2*j+.08*sin(a*2+j)) for a in[i*pi/12 for i in range(25)]],.17,t if j%2 else mat('turban2',(.8,.25,.1),.8),'head',n=8) for j in range(4)]; M.ball(H(0,-.86,.52),.13,mat('jewel1',(.02,.3,.85),.1),'head'); belly(M,linen(),.9,2.75); [M.box((s*.8,-.05,3),(.5,1.2,2.05),mat('mvest',(.42,.08,.3),.75),'torso',.08) for s in(-1,1)]; [M.box((s*.56,-.68,3),(.08,.04,2),gold(),'torso',0) for s in(-1,1)]; belt(M,2.12,mat('turban',(1,1,1)),gold(),2.14); beard(M,h,.75,.46,8); stache(M,h,1); cuffs(M,gold(),2.5); [M.tube([(-1.51+.16*i,-.58,2.1),(-1.4+.16*i,-.58,2.1)],.07,gold(),'armL.R',n=6) for i in(-1,1)]
def _fish(M,n,h,sk): w=mat('wax',(.9,.85,.7),.4); M.box((0,-.56,2.4),(1.6,.09,2.4),w,'torso',.05); [M.box((s*.55,-.54,3.7),(.13,.08,.7),w,'torso',.02) for s in(-1,1)]; M.ball(H(0,.05,.42),.74,mat('beanie',(.1,.35,.5),.95),'head',(1,1,.75)); M.tube([H(sin(a)*.72,-cos(a)*.7,.36) for a in[i*pi/12 for i in range(25)]],.13,mat('beanie2',(.07,.24,.36),.95),'head',n=8); M.ball(H(0,.05,1.02),.16,linen(),'head'); beard(M,h,.55,.5,2); cuffs(M,w,2.9); boots(M,mat('welly',(.12,.3,.16),.35),1.2); M.ball((1.2,-.45,1.75),.3,mat('fishm',(.5,.62,.7),.25,metal=.4),'torso',(.5,.5,1.4))
def _guard1(M,n,h,sk):   # tall, visor, tower shield, halberd
    a=steel(); g=gold(); b=mat('tabard',(.06,.2,.55),.8); M.box((0,0,3.1),(2.14,1.14,1.7),a,'torso',.14); M.box((0,-.6,2.55),(1.05,.07,2.5),b,'torso',.02); M.cyl((0,-.66,3.05),.32,.06,g,'torso',axis='Y',n=8); [M.cyl((.45*sin(q),-.66,3.05+.45*cos(q)),.05,.05,g,'torso',axis='Y',n=6) for q in[i*pi/4 for i in range(8)]]; belt(M,2.12,leather(),g,2.2)
    for S,s in sides:
        [M.box((s*1.55,0,3.98-.2*j),(1.32-.1*j,1.24-.06*j,.24),a,'armU.'+S,.09) for j in range(3)]; M.box((s*1.51,0,2.6),(1.12,1.12,.55),a,'armL.'+S,.08); M.box((s*1.51,0,2.9),(1.18,1.18,.07),g,'armL.'+S,.02); M.box((s*.505,-.02,.8),(1.08,1.12,1.2),a,'legL.'+S,.08); M.ball((s*.505,-.55,1.25),.24,a,'legL.'+S)
    M.box(H(0,.04,.4),(1.46,1.44,.62),a,'head',.2); M.box(H(0,.42,-.15),(1.46,.7,1.1),a,'head',.12); [M.box(H(s*.68,-.2,-.2),(.14,.9,.95),a,'head',.05) for s in(-1,1)]; M.box(H(0,-.73,.3),(1.4,.12,.16),g,'head',.03); M.box(H(0,-.74,.02),(.13,.1,.5),a,'head',.03); [M.tube([H(0,-.35+.17*i,.7),H(0,-.3+.22*i,1.2-.02*i*i),H(0,-.1+.28*i,1.3-.05*i*i)],[.1,.15,.02],red(),'head',n=6) for i in range(7)]
    M.cyl((-1.51,-.66,2.8),.065,6.4,wood(),'armL.R',n=8); M.cyl((-1.51,-.66,6.3),.13,.8,a,'armL.R',r2=0,n=4); M.box((-1.86,-.66,5.6),(.62,.07,.72),a,'armL.R',.05); M.cyl((-1.18,-.66,5.6),.12,.4,a,'armL.R',axis='X',r2=.02,n=4); M.cyl((-1.51,-.66,5.15),.1,.12,g,'armL.R',n=8)
    M.box((1.62,-.72,2.35),(1.15,.14,2.0),b,'armL.L',.12); M.box((1.62,-.8,2.35),(.12,.05,1.85),g,'armL.L',.01); M.box((1.62,-.8,2.6),(1.0,.05,.12),g,'armL.L',.01); [M.ball((1.62+q*.45,-.8,2.35+z*.85),.06,g,'armL.L') for q in(-1,1) for z in(-1,1)]
def _guard2(M,n,h,sk):   # round, kettle hat, sausage in the belt
    a=steel(); ch=mat('mail',(.3,.32,.36),.45,metal=.6); belly(M,ch,1.1,2.7); M.box((0,0,3.3),(2.1,1.12,1.3),ch,'torso',.12); M.tube([(-.95,-.66,3.9),(0,-1.02,2.9),(1.0,-.7,2.1)],.1,red(),'torso',n=6,flat=.5); belt(M,2.05,leather(),gold(),2.16); [M.tube([(-.75+.2*i,-.72,2.0),(-.72+.2*i,-.8,1.75),(-.6+.2*i,-.76,1.6)],.09,mat('sausage',(.6,.16,.1),.4),'torso',n=7) for i in range(3)]
    [M.ball((s*1.51,0,3.85),.66,a,'armU.'+S,(1,1,.6)) for S,s in sides]; cuffs(M,leather(),2.5,1,.4); boots(M,leather(),.8,a); M.cyl(H(0,0,.5),1.05,.1,a,'head',n=26); M.ball(H(0,0,.5),.72,a,'head',(1,1,.75)); M.ball(H(0,0,1.05),.09,gold(),'head'); [M.ball(H(sin(q)*.9,-cos(q)*.9,.57),.045,gold(),'head') for q in[i*pi/6 for i in range(12)]]; stache(M,h,1,.4); nose(M,sk,.15); blush(M)
    M.cyl((-1.51,-.62,2.5),.06,5.4,wood(),'armL.R',n=8); M.cyl((-1.51,-.62,5.45),.17,.7,a,'armL.R',r2=0,n=4); [M.tube([(-1.51,-.62,5.0),(-1.51+s*.3,-.62,5.1),(-1.51+s*.36,-.62,5.5)],[.06,.05,.01],a,'armL.R',n=6) for s in(-1,1)]
def _captain(M,n,h,sk): nv=mat('navy',(.03,.07,.2),.75); g=gold(); w=mat('capw',(.92,.92,.9),.7); [M.box((s*.52,-.06,3),(1.0,1.18,2.06),nv,'torso',.08) for s in(-1,1)]; [M.ball((s*.32,-.68,3.55-.4*i),.075,g,'torso') for s in(-1,1) for i in range(4)]; [M.box((s*1.51,0,3.95),(1.2,1.14,.16),g,'armU.'+S,.05) for S,s in sides]; [M.box((s*1.51,0,2.5+.14*i),(1.09,1.09,.06),g,'armL.'+S,.01) for S,s in sides for i in range(3)]; M.cyl(H(0,0,.62),.68,.24,nv,'head',n=26); M.cyl(H(0,0,.82),.72,.26,w,'head',r2=.86,n=26); M.box(H(0,-.78,.54),(.95,.42,.07),dark(),'head',.03,rot=RX(.25)); M.cyl(H(0,-.72,.72),.13,.05,g,'head',axis='Y',n=8); beard(M,h,.7,.5,6); M.tube([H(.14,-.7,-.33),H(.3,-1.0,-.38),H(.3,-1.05,-.2)],[.03,.04,.09],wood(),'head',n=7); belt(M); boots(M,dark(),.9)
def _pirate(M,n,h,sk): M.ball(H(0,.03,.3),.77,red(),'head',(1,1,.62)); [M.ball(H(.7*sin(i*2.4)*(.5+.5*(i%2)),-.3-.35*(i%2),.62),.05,linen(),'head') for i in range(7)]; [M.tube([H(-.66,.3,.2),H(-.9,.55,.0),H(-.85+.15*i,.6,-.4)],[.1,.09,.01],red(),'head',n=6) for i in range(2)]; M.box(H(.27,-.65,-.02),(.42,.06,.42),dark(),'head',.08); M.tube([H(-.6,-.55,.32),H(.1,-.68,.2),H(.64,-.5,-.05)],.025,dark(),'head',n=5); [M.box((0,-.01,3.75-.4*i),(2.04,1.06,.17),mat('stripe',(.12,.12,.3),.8),'torso',.02) for i in range(5)]; [M.box((s*.86,0,3),(.42,1.14,2.05),leather(),'torso',.06) for s in(-1,1)]; belt(M,2.12,red(),gold()); M.tube([(1.12,-.2,2.2),(1.2,.0,1.4),(1.2,.35,.8)],[.06,.09,.02],steel(),'torso',n=6,flat=.4); M.tube([(1.1,-.42,2.2),(1.1,-.5,2.4),(1.1,-.2,2.5)],.05,gold(),'torso',n=6); boots(M,dark(),1.0,leather()); beard(M,h,.3,.4,7); M.tube([H(-.72,.07*cos(a),-.24+.1*sin(a)) for a in[i*pi/6 for i in range(13)]],.028,gold(),'head',n=5); ears(M,sk)
def _monk(M,n,h,sk): rb=mat('robe2',(.7,.3,.06),.9); skirt(M,rb,2.0,1.35); M.box((0,0,3),(2.08,1.08,2.04),rb,'torso',.08); M.tube([(-.95,-.5,3.95),(.0,-.68,3.1),(1.05,-.3,2.3)],.22,mat('robe3',(.88,.6,.12),.9),'torso',n=7,flat=.4); [M.ball((.62*sin(a),-.62-.05*cos(a),3.6-.55*(1+cos(a))/1.4),.1,wood(),'torso') for a in[-2.2+i*.4 for i in range(12)]]; ears(M,sk); nose(M,sk); [M.ball(H(-.15+.15*(i%3),-.45,.61),.03,linen(),'head') for i in range(3)]; beard(M,h,.8,.22,3)
def _lumber(M,n,h,sk): k=mat('plaid',(.05,.04,.04),.85); [M.box((-.75+.5*i,0,3),(.13,1.03,2.02),k,'torso',0) for i in range(4)]; [M.box((0,0,2.3+.45*i),(2.03,1.03,.13),k,'torso',0) for i in range(4)]; [M.box((s*.55,-.03,3.0),(.17,1.1,2.03),leather(),'torso',.02) for s in(-1,1)]; [M.box((s*1.51,0,z),(1.03,1.03,.13),k,_limb(3.0,'armU.'+S,'armL.'+S),0) for S,s in sides for z in(3.7,3.3,2.8)]; beard(M,h,.75,.55,9); stache(M,h,0,.36); belt(M); boots(M,leather(),.8); nose(M,sk,.12); M.box((0,.68,3.2),(.14,.14,2.6),wood(),'torso',.03,rot=RY(.6)); M.box((.72,.68,4.15),(.6,.16,.62),steel(),'torso',.05,rot=RY(.6))
def _miner(M,n,h,sk): y=mat('helm',(.95,.68,.05),.4); M.ball(H(0,0,.38),.8,y,'head',(1,1,.75)); M.cyl(H(0,-.08,.36),.92,.07,y,'head',n=26); M.box(H(0,0,.95),(.14,1.2,.12),y,'head',.04); M.cyl(H(0,-.86,.62),.2,.22,dark(),'head',axis='Y',n=14); M.cyl(H(0,-.98,.62),.15,.03,mat('lampglow',(1,.75,.4),.4,emit=4),'head',axis='Y',n=14); [M.box((s*.55,-.52,3.4),(.2,.08,1.1),mat('denim',(.12,.2,.4),.85),'torso',.02) for s in(-1,1)]; M.box((0,-.53,2.6),(1.4,.08,1.0),mat('denim',(.12,.2,.4),.85),'torso',.03); r=random.Random(4); [M.ball(H(r.uniform(-.45,.45),-.605,r.uniform(-.45,.2)),r.uniform(.03,.08),mat('soot',(.05,.04,.04),1),'head',(1,.1,.8)) for _ in range(8)]; cuffs(M,leather(),2.2,1,.45); belt(M); boots(M,leather(),.9); scarf(M,red(),.13)
def _raincoat(M,n,h,sk): y=mat('rain',(.98,.72,.04),.3); M.box((0,-.02,3),(2.1,1.1,2.06),y,'torso',.08); skirt(M,y,.95,1.4); [M.box((.0,-.6,3.5-.42*i),(.42,.08,.1),wood(),'torso',.03) for i in range(4)]; [M.box((s*1.51,0,3.2),(1.06,1.06,1.7),y,_limb(3.0,'armU.'+S,'armL.'+S),.07,zcuts=7) for S,s in sides]; M.cyl(H(0,.12,.52),1.1,.07,y,'head',r2=.85,n=26); M.ball(H(0,.05,.52),.7,y,'head',(1,1,.75)); boots(M,mat('welly2',(.8,.12,.1),.3),1.0); blush(M); M.cyl((-1.51,-.6,3.0),.045,4.6,wood(),'armL.R',n=7); M.tube([(-1.51,-.6,5.3),(-1.4,-1.2,5.2),(-1.35,-1.3,3.6)],.012,linen(),'armL.R',n=4)
def _lady(M,n,h,sk): v=mat('gown',(.05,.42,.45),.5,sheen=.5); skirt(M,v,2.0,1.95,gold(),22); M.box((0,-.02,3.0),(2.06,1.06,2.02),v,'torso',.08); [M.tube([(sin(a)*.86,-cos(a)*.6,3.86-.1*cos(a)) for a in[i*pi/12 for i in range(25)]],.13,linen(),'torso',n=8)]; [M.ball((.5*sin(a),-.6-.03*cos(a),3.72-.24*cos(a)),.06,mat('pearl',(.95,.92,.88),.15),'torso') for a in[-1.3+i*.26 for i in range(11)]]; [M.ball((s*1.51,0,3.7),.72,v,'armU.'+S,(.95,.95,.75)) for S,s in sides]; cuffs(M,linen(),2.2,1,.5); [M.ball(H(s*.72,-.05,-.3),.09,mat('jewel1',(.02,.3,.85),.1),'head',(1,1,1.6)) for s in(-1,1)]; blush(M); M.ball(H(.36,-.62,-.3),.025,dark(),'head'); [M.tube([(-1.51,-.6,2.1),(-1.51+.7*sin(a),-.62,2.1+.85*cos(a))],[.03,.13],mat('fan%d'%(i%2),[(.9,.3,.4),(.95,.9,.85)][i%2],.8),'armL.R',n=5,flat=.3) for i,a in enumerate([-1+.25*j for j in range(9)])]
def _farmer(M,n,h,sk): d=mat('denim',(.12,.2,.4),.85); s_=mat('straw',(.85,.62,.25),.95); M.cyl(H(0,0,.52),1.2,.08,s_,'head',r2=1.12,n=28); M.cyl(H(0,0,.78),.64,.5,s_,'head',r2=.5,n=20); M.cyl(H(0,0,.6),.66,.12,red(),'head',n=20); M.box((0,-.53,2.7),(1.35,.09,1.35),d,'torso',.04); [M.box((s*.58,-.02,3.5),(.2,1.12,1.0),d,'torso',.03) for s in(-1,1)]; [M.ball((s*.56,-.6,3.25),.08,gold(),'torso') for s in(-1,1)]; M.box((0,-.6,2.75),(.55,.05,.42),d,'torso',.03); M.tube([H(.1,-.66,-.36),H(.3,-.95,-.34),H(.42,-1.15,-.28)],[.015,.015,.05],s_,'head',n=5); nose(M,sk,.13); [M.ball(H(s*(.3+.1*i),-.61,-.12-.05*(i%2)),.022,mat('freckle',(.6,.28,.14),.8),'head') for s in(-1,1) for i in range(3)]; boots(M,leather(),.7); cuffs(M,mat('NPC15_top',(1,1,1)),2.6)
def _balloon(M,n,h,sk): skirt(M,mat('kidpink',(.95,.35,.5),.8),1.2,1.45,linen()); collar(M,linen()); blush(M); M.tube([(-1.51,-.5,2.1),(-1.6,-.4,4.2),(-1.5,-.1,6.2)],.02,linen(),'armL.R',n=5); M.ball((-1.5,-.1,7.0),.8,mat('ballon',(.95,.08,.1),.15),'armL.R',(1,1,1.15)); M.cyl((-1.5,-.1,6.1),.1,.14,mat('ballon',(1,1,1)),'armL.R',r2=.02,n=8)
def _prince(M,n,h,sk): y=mat('paper',(.98,.8,.15),.8); M.cyl(H(0,0,.72),.7,.26,y,'head',n=7); [M.cyl(H(sin(a)*.6,-cos(a)*.6,1.0),.2,.4,y,'head',r2=0,n=3) for a in[i*2*pi/7 for i in range(7)]]; sheet(M,((-1.0,1.0,.58,3.95),(-1.25,1.25,1.15,.7)),.06,mat('towel',(.85,.15,.2),.95),'torso'); M.tube([(-1.51,-.6,2.0),(-1.51,-1.3,2.5),(-1.51,-2.2,3.1)],[.07,.08,.03],wood(),'armL.R',n=6); M.box((-1.51,-.95,2.25),(.55,.09,.1),wood(),'armL.R',.02,rot=RX(-.6)); blush(M); belt(M); boots(M,leather(),.6)
def _propeller(M,n,h,sk): cs=[(.9,.12,.1),(.1,.35,.85),(.98,.78,.1),(.1,.6,.25)]; [M.ball(H(.17*sx,.05+.17*sy,.42),.62,mat('prop%d'%i,cs[i],.7),'head',(.88,.88,.78)) for i,(sx,sy) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1)))]; M.box(H(0,-.8,.38),(.85,.5,.07),mat('prop1',(1,1,1)),'head',.03); M.cyl(H(0,.05,1.0),.04,.3,steel(),'head',n=6); [M.box(H(s*.32,.05,1.16),(.6,.2,.04),mat('prop0',(1,1,1)),'head',.02,rot=RX(s*.4)) for s in(-1,1)]; glasses(M,dark()); M.box((0,-.53,3.0),(.9,.05,.9),mat('prop2',(1,1,1)),'torso',.02); M.box((0,.62,3.1),(1.4,.5,1.4),mat('prop1',(1,1,1)),'torso',.15)
def _frog(M,n,h,sk): f=mat('froggy',(.25,.68,.12),.85); M.box(H(0,.1,.1),(1.56,1.3,1.5),f,'head',.3); M.box(H(0,-.42,.62),(1.5,.5,.42),f,'head',.15); [M.ball(H(s*.42,-.3,.98),.3,f,'head') for s in(-1,1)]; [M.ball(H(s*.42,-.5,1.02),.17,linen(),'head') for s in(-1,1)]; [M.ball(H(s*.42,-.64,1.03),.09,dark(),'head') for s in(-1,1)]; blush(M); M.box((0,-.02,3),(2.08,1.08,2.04),f,'torso',.12); M.ball((0,-.3,2.8),.78,linen(),'torso',(1,.45,1.1)); [M.box((s*1.51,0,3.2),(1.07,1.07,1.7),f,_limb(3.0,'armU.'+S,'armL.'+S),.08,zcuts=7) for S,s in sides]
_F,_T,_D,_B,_P=(.88,.62,.5),(.72,.45,.3),(.24,.13,.08),(.42,.25,.16),(.95,.72,.6)
PEOPLE=[(_F,(.5,.1,.4),(.1,.3,.2),'under',(.5,.2,.05),(.1,.3,.15),1,_bard),(_P,(.95,.9,.85),(.5,.35,.3),'braids',(.85,.45,.1),(.1,.35,.5),0,_florist),(_F,(.5,.42,.55),(.2,.2,.25),'bun',(.7,.7,.72),(.2,.25,.35),1,_gran),(_T,(.75,.72,.65),(.1,.1,.2),'fringe',(.35,.33,.33),(.2,.12,.06),1,_scholar),(_B,(.9,.82,.65),(.35,.1,.25),None,(.03,.02,.02),(.12,.07,.03),1,_merchant),
 (_F,(.2,.42,.55),(.2,.2,.24),None,(.55,.25,.08),(.1,.3,.45),0,_fish),(_T,(.3,.32,.38),(.2,.2,.25),None,(.1,.06,.03),(.12,.2,.3),1,_guard1),(_F,(.03,.07,.2),(.04,.07,.2),'under',(.8,.8,.82),(.08,.3,.5),1,_captain),(_T,(.85,.82,.75),(.25,.16,.1),None,(.04,.03,.03),(.15,.08,.04),0,_pirate),(_T,(.7,.3,.06),(.7,.3,.06),None,(.8,.8,.8),(.15,.1,.05),1,_monk),
 (_P,(.68,.08,.07),(.12,.16,.3),'curly',(.55,.18,.04),(.12,.35,.2),1,_lumber),(_D,(.5,.48,.44),(.12,.2,.4),'under',(.02,.015,.015),(.1,.06,.03),0,_miner),(_B,(.98,.72,.04),(.15,.25,.35),'under_pony',(.03,.02,.02),(.15,.08,.04),1,_raincoat),(_P,(.3,.32,.36),(.35,.2,.12),'under',(.75,.45,.12),(.1,.25,.4),1,_guard2),(_D,(.05,.42,.45),(.05,.3,.32),'updo',(.025,.015,.012),(.14,.08,.04),1,_lady),
 (_F,(.85,.35,.12),(.12,.2,.4),'under',(.8,.5,.15),(.1,.35,.25),0,_farmer),(_D,(.98,.9,.85),(.95,.9,.9),'curly',(.03,.02,.015),(.12,.07,.03),0,_balloon),(_P,(.15,.4,.75),(.4,.28,.16),'swept',(.9,.65,.2),(.08,.35,.6),1,_prince),(_T,(.2,.55,.75),(.6,.45,.25),'under',(.12,.06,.03),(.15,.09,.04),0,_propeller),(_F,(.25,.68,.12),(.25,.68,.12),None,(.4,.2,.08),(.12,.3,.12),1,_frog)]
def npc(i):
    sk,top,pt,hair,hc,eye,sl,wear=PEOPLE[i]; n='NPC%d'%i
    def x(M):
        m=mat(n+'_hair',hc,.5); s=mat(n+'_skin',sk,.5)
        if hair: hairdo(M,m,hair,i)
        if wear not in(_frog,_guard1): ears(M,s) if wear not in(_monk,_pirate) else None
        if wear not in(_monk,_lumber,_farmer,_guard2): nose(M,s)
        wear(M,n,m,s)
    return make(n,skin=sk,top=top,pants=pt,shoe=[(.16,.08,.04),(.05,.05,.06),(.3,.12,.08)][i%3],hair=None,haircol=hc,eye=eye,extra=x,seed=i,sleeve=sl)
