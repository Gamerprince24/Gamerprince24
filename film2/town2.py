"""Eight places: round market square, city gate, bakery, training yard, harbour, treasure vault, attic, Shadow King's keystone ruins.
Each place is a group of objects in SET built round the origin, one shown at a time; BG (hills, mountains, clouds) always shows."""
import bpy, math, os, random
from chars import Mesh, mat, V, Matrix
from town import ENV, static, xf, house, tree, lamp, stall
SET={}; AT={k:V((0,0,0)) for k in('square','gate','bakery','yard','ruins','harbour','vault','attic')}; BG=[]; PLATES=[]; FLAGS=[]
sin,cos,pi=math.sin,math.cos,math.pi
RZ=lambda a:Matrix.Rotation(a,4,'Z')
def put(M,name,at,**k):
    o=static(M,name); o.location=AT[at]; SET.setdefault(at,[]).append(o); return o
gold=lambda:mat('gold',(1,.62,.12),.25,metal=.9)
iron=lambda:mat('iron',(.04,.04,.05),.4,metal=.6)
timber=lambda:mat('timber2',(.3,.17,.08),.85)
def pave(M,r0,r1,cols,seed,tag,w=1.75,h=.16,skip=None):   # hand-laid rings of bevelled stones
    r=random.Random(seed); R=r0
    while R<r1:
        d=r.uniform(1.0,1.35); n=max(6,int(2*pi*R/w)); q=r.random()*6
        for i in range(n):
            a=q+2*pi*i/n; x,y=cos(a)*R,sin(a)*R
            if skip and skip(x,y): continue
            k=r.randrange(len(cols)); M.box((x,y,r.uniform(-.045,.0)-h/2+.06),(d*.94,2*pi*R/n*.94,h),mat('%s%d'%(tag,k),cols[k],.82),'x',.05,rot=RZ(a))
        R+=d
def crate(M,p,s,a=0):
    i0=len(M.v); wd=timber(); M.box((0,0,s/2),(s,s,s),wd,'x',.04)
    for z in(.08,s-.08):
        for y in(-1,1): M.box((0,y*s/2,z),(s*1.04,.08,.18),mat('timber',(.16,.085,.045),.85),'x',.02)
    M.box((0,-s/2-.02,s/2),(s*1.2,.07,.16),mat('timber',(.16,.085,.045),.85),'x',.02,rot=Matrix.Rotation(.75,4,'Y')); xf(M,i0,p,a)
def barrel(M,p,s=1):
    i0=len(M.v); M.cyl((0,0,.45*s),.55*s,.9*s,timber(),'x',r2=.68*s,n=14); M.cyl((0,0,1.35*s),.68*s,.9*s,timber(),'x',r2=.55*s,n=14); [M.cyl((0,0,z*s),(.6 if z!=.9 else .71)*s,.12*s,iron(),'x',n=14) for z in(.25,.9,1.55)]; xf(M,i0,p,0)
def flag(at,p,w,h,col,emblem=True,name='Flag'):   # hanging banner on its own hinge, sways every frame
    M=Mesh(); m=mat('flag%.2f%.2f'%col[:2],col,.8); n=6; vs=[(-w/2+w*i/n,.03*sin(i*2.1),-h*j/6-(.35*abs(i-n/2)/(n/2)*0+(.5 if i in(0,n) else 0)*-1*(j==6))) for j in range(7) for i in range(n+1)]
    M.add(vs,[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(6) for i in range(n)],m,'x'); M.cyl((0,0,.05),.07,w+.5,gold(),'x',axis='X',n=8)
    if emblem: M.cyl((0,-.06,-h*.42),w*.26,.05,gold(),'x',axis='Y',n=20); [M.cyl((sin(a)*w*.36,-.06,-h*.42+cos(a)*w*.36),w*.05,.05,gold(),'x',axis='Y',n=8) for a in[i*pi/4 for i in range(8)]]
    o=static(M,name); o.location=AT[at]+V(p); SET.setdefault(at,[]).append(o); FLAGS.append(o); return o
def blossom(M,loc,r,cols=((.95,.5,.62),(.98,.66,.72),(.85,.36,.52)),tag='blos'):
    i0=len(M.v); s=r.uniform(.9,1.25); M.tube([(0,0,0),(.15,0,1.8*s),(-.1,.1,3.4*s),(.1,0,5*s)],[.5*s,.36*s,.3*s,.16*s],mat('bark',(.18,.1,.06),.9),'x',n=8)
    for a in(.4,2.4,4.5): M.tube([(0,0,3*s),(cos(a)*1.2*s,sin(a)*1.2*s,4.4*s),(cos(a)*2*s,sin(a)*2*s,5.2*s)],[.2*s,.14*s,.06*s],mat('bark',(.18,.1,.06),.9),'x',n=6)
    for i in range(16): a=i*2.4; R=(.3+1.9*(i%4)/3)*s; M.ball((sin(a)*R,cos(a)*R,(5.3+1.7*cos(R*.8)+.3*(i%3))*s),r.uniform(.8,1.25)*s,mat('%s%d'%(tag,i%3),cols[i%3],.9),'x',(1,1,.8))
    xf(M,i0,loc,r.random()*6)
def bush(M,p,r,s=1):
    for i in range(5): M.ball((p[0]+r.uniform(-.7,.7)*s,p[1]+r.uniform(-.7,.7)*s,p[2]+.5*s),r.uniform(.5,.85)*s,mat('hedge%d'%(i%2),[(.16,.42,.1),(.24,.5,.13)][i%2],.9),'x',(1,1,.8))
    for i in range(5): M.ball((p[0]+r.uniform(-1,1)*s,p[1]-.75*s,p[2]+r.uniform(.4,1.1)*s),.13*s,mat('fl%d'%(i%3),[(.8,.15,.2),(.9,.7,.15),(.75,.3,.7)][i%3],.8),'x')

def mansion(M,y):   # the Mayor's hall: cream walls, teal roofs, twin stairs, clock
    i0=len(M.v); w=mat('cream',(.86,.62,.34),.7); s=mat('trim',(.98,.93,.82),.6); g=gold(); rf=mat('teal',(.02,.27,.31),.55); wi=ENV['win']; fr=mat('frame',(.8,.76,.68),.7); st=mat('stone2',(.6,.57,.53),.8)
    M.box((0,0,1.5),(46,16,3),st,'x',.15); M.box((0,0,11),(42,13,17),w,'x',.15); M.box((0,-1.2,13),(15,14,21),w,'x',.15)
    for z in(3.4,11.2,19.4): M.box((0,0,z),(43,14,.55),s,'x',.08); M.box((0,-1.2,z),(16,15,.6),s,'x',.08)
    def roof(x,yy,z,a,b,h): M.add([(x-a,yy-b,z),(x+a,yy-b,z),(x+a,yy+b,z),(x-a,yy+b,z),(x-a*.72,yy-b*.45,z+h),(x+a*.72,yy-b*.45,z+h),(x+a*.72,yy+b*.45,z+h),(x-a*.72,yy+b*.45,z+h)],[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7],[3,2,1,0]],rf,'x'); [M.box((x,yy-b*(1-.55*t)-.04,z+h*t),(2*a*(1-.28*t),.16,.14),rf,'x',.03) for t in(.2,.4,.6,.8)]; M.box((x,yy,z+h),(a*1.5,b,.4),g,'x',.08)
    roof(0,0,19.6,22,7.6,6); roof(0,-1.2,23.6,8.6,8.4,7)
    M.cyl((0,-1,33),2.6,5,w,'x',n=8); M.cyl((0,-1,35.6),3.1,.5,g,'x',n=8); M.ball((0,-1,35.8),2.7,rf,'x',(1,1,1.25)); M.cyl((0,-1,41),.16,4,g,'x',r2=.02); M.ball((0,-1,39.4),.45,g,'x')
    M.cyl((0,-9,20.3),2.3,.4,s,'x',axis='Y',n=28); M.cyl((0,-9.2,20.3),2,.3,mat('clockf',(.98,.95,.86),.5),'x',axis='Y',n=28); M.box((0,-9.4,21),(.16,.08,1.4),iron(),'x',0); M.box((.45,-9.4,20.3),(.95,.08,.16),iron(),'x',0)
    for i in range(12): a=i*pi/6; M.box((sin(a)*1.65,-9.38,20.3+cos(a)*1.65),(.12,.06,.34),g,'x',0,rot=Matrix.Rotation(a,4,'Y'))
    for x in(-18.5,-14.5,-10.5,10.5,14.5,18.5):
        for z in(7.2,15.2):
            M.box((x,-6.6,z),(2.5,.35,4.6),fr,'x',.06); M.box((x,-6.75,z),(2,.3,4.1),wi,'x',.03); M.cyl((x,-6.6,z+2.3),1.25,.36,fr,'x',axis='Y',n=18); M.cyl((x,-6.76,z+2.2),1,.3,wi,'x',axis='Y',n=18); M.box((x,-6.95,z),(.12,.08,4.1),fr,'x',0); M.box((x,-6.95,z+.6),(2,.08,.12),fr,'x',0)
            M.box((x,-7,z-2.7),(2.9,.9,.35),s,'x',.06)
            for j in range(6): M.ball((x-1.1+j*.44,-7.3,z-2.3),.3,mat('fl%d'%(j%3),[(.8,.15,.2),(.9,.7,.15),(.75,.3,.7)][j%3],.8),'x')
        M.box((x,-4,22.3),(2,2.4,2.8),s,'x',.08); M.box((x,-5.25,22.3),(1.3,.12,1.8),wi,'x',.03); M.cyl((x,-4,24),1.7,1.2,rf,'x',r2=.1,n=4)
    for x in(-6,-3.4,3.4,6): M.cyl((x,-9.6,8.4),.55,10.2,s,'x',n=16); M.cyl((x,-9.6,13.4),.8,.5,g,'x',n=16); M.cyl((x,-9.6,3.5),.8,.5,g,'x',n=16)
    M.box((0,-9.4,14.1),(15,3.4,1),s,'x',.1)
    for i in range(15): M.cyl((-7+i,-10.9,15.3),.13,1.4,s,'x',n=8)
    M.box((0,-10.9,16.1),(15,.35,.3),g,'x',.05); M.box((0,-8.2,7.4),(4,.4,8),mat('pdoor',(.35,.13,.06),.6),'x',.1); M.box((0,-8.45,7.4),(.1,.1,7.6),g,'x',0); [M.ball((q*.45,-8.55,7.2),.2,g,'x') for q in(-1,1)]
    for i in range(6): M.box((0,-10.5-i*1.15,2.7-i*.5),(16+i*1.2,1.2,1+.001*i),st,'x',.05)
    M.box((0,-13.6,1.95),(3.6,7.4,.05),mat('carpet',(.6,.04,.07),.9),'x',0,rot=Matrix.Rotation(.41,4,'X'))
    for q in(-1,1): M.box((q*10,-13,1.8),(1.6,6.6,3.6),st,'x',.12); M.cyl((q*10,-15.6,4.2),1,1.3,g,'x',r2=1.4,n=16); [M.ball((q*10+sin(a)*.7,-15.6+cos(a)*.7,5.3),.6,mat('hedge%d'%(int(a)%2),(.16,.42,.1),.9),'x') for a in range(6)]
    xf(M,i0,(0,y,0),0)
def statue(M,p):   # fountain crowned with a golden Mayor who admires himself
    i0=len(M.v); st=mat('stone2',(.6,.57,.53),.8); s=mat('trim',(.98,.93,.82),.6); wt=mat('water',(.12,.5,.68),.06); g=gold()
    M.cyl((0,0,.5),5.2,1,st,'x',n=32); M.cyl((0,0,1.05),5.45,.22,s,'x',n=32); M.cyl((0,0,1.12),4.7,.2,wt,'x',n=32); M.cyl((0,0,2),1.1,2.6,st,'x',r2=.7,n=16); M.cyl((0,0,3.4),.8,.7,s,'x',r2=2.7,n=24); M.cyl((0,0,3.78),2.45,.1,wt,'x',n=24); M.cyl((0,0,4.6),.9,1.7,st,'x',n=16)
    z=5.4
    for q in(-1,1): M.box((q*.5,0,z+1),(.95,1,2),g,'x',.07)
    M.box((0,0,z+3),(2,1,2),g,'x',.08); M.box((1.55,0,z+3),(1,1,2),g,'x',.08,rot=Matrix.Rotation(-.25,4,'Y')); M.box((-1.6,0,z+4.6),(1,1,2),g,'x',.08,rot=Matrix.Rotation(.3,4,'Y')); M.box((0,0,z+4.7),(1.25,1.2,1.2),g,'x',.17); M.cyl((0,0,z+5.5),.66,.4,g,'x',n=8)
    for i in range(8): a=i*pi/4; M.cyl((sin(a)*.58,cos(a)*.58,z+5.85),.16,.4,g,'x',r2=0,n=4)
    for i in range(8):   # water arcs
        a=i*pi/4; M.tube([(cos(a)*(2.5+1.9*t),sin(a)*(2.5+1.9*t),3.8+1.1*t-3.7*t*t) for t in[j/8 for j in range(9)]],[.1-.05*j/8 for j in range(9)],mat('spray',(.7,.92,1),.1),'x',n=6)
    xf(M,i0,p,0)

def square():
    r=random.Random(21); g=mat('grass',(.2,.5,.1),.95)
    M=Mesh(); M.add([(-190,-190,-.12),(190,-190,-.12),(190,190,-.12),(-190,190,-.12)],[[0,1,2,3]],g,'x'); M.cyl((0,0,-.13),34,.2,mat('grout',(.3,.24,.18),.95),'x',n=64); M.box((0,-60,-.1),(12,70,.2),mat('grout',(.3,.24,.18),.95),'x',0)
    W=[(.60,.46,.31),(.52,.39,.26),(.67,.53,.37),(.46,.36,.26)]; D=[(.6,.36,.26),(.66,.42,.3),(.55,.32,.25)]
    M.cyl((0,0,.0),1.3,.12,gold(),'x',n=24); pave(M,2,9.2,W,1,'pv'); pave(M,9.6,12,D,2,'pr'); pave(M,12.4,33,W,3,'pv')
    for i in range(12): a=i*pi/6; M.box((cos(a)*1.9*3.2,sin(a)*1.9*3.2,.02),(4.8,.18,.1),gold(),'x',.02,rot=RZ(a))   # sunburst inlay
    for i in range(70): M.box((r.uniform(-5.3,5.3),-34-i*.75,-.03),(r.uniform(1.6,2.6),1,.16),mat('pv%d'%(i%4),(1,1,1)),'x',.05,rot=RZ(r.uniform(-.05,.05)))
    put(M,'SqGround','square')
    M=Mesh(); ks=['bakery','cloth','fruit',None]; n=0
    for i in range(16):
        a=2*pi*i/16+pi/16
        if abs(cos(a))<.42: continue   # gaps: hall to the north, road to the south
        R=39; house(M,(cos(a)*R,sin(a)*R,0),a-pi/2+pi if 0 else a-pi/2,r,ks[n%4]); n+=1
    for a in(-1.12,-1.32,-1.82,-2.02): house(M,(cos(a)*(40 if abs(a+pi/2)>.3 else 41),sin(a)*42,0),a-pi/2,r,ks[n%4]); n+=1
    for i in range(20):
        a=2*pi*i/20+.1
        if abs(cos(a))>.35: house(M,(cos(a)*56,sin(a)*56,0),a-pi/2,r)
    put(M,'SqHouses','square')
    M=Mesh(); mansion(M,54); put(M,'SqHall','square'); M=Mesh(); statue(M,(0,21,0)); put(M,'SqFountain','square')
    M=Mesh()
    for a,c,gd in((.15,(.72,.2,.16),'fruit'),(.55,(.2,.35,.65),'bread'),(2.6,(.25,.5,.28),'fruit'),(3.05,(.75,.5,.12),'bread'),(-.45,(.55,.2,.5),'fruit'),(3.62,(.85,.35,.2),'bread')): stall(M,(cos(a)*24,sin(a)*24,0),a-pi/2,c,gd)
    for a in(.85,2.29,-.75,3.89): blossom(M,(cos(a)*27,sin(a)*27,0),r); M.cyl((cos(a)*27,sin(a)*27,.35),1.9,.7,mat('stone2',(.6,.57,.53),.8),'x',n=10); [bush(M,(cos(a)*27+cos(q)*1.2,sin(a)*27+sin(q)*1.2,.5),r,.55) for q in range(6)]
    for x in(-15,-11.5,11.5,15): tree(M,(x,37.5,0),r); bush(M,(x+1.8,35,0),r,1.1)
    for a in(.35,.7,2.45,2.8,-.2,3.35,-1.25,-1.9,1.2,1.94): lamp(M,(cos(a)*20.5,sin(a)*20.5,0))
    for i in range(26):
        a=r.choice((r.uniform(-.8,.9),r.uniform(2.2,4.0))); R=r.uniform(26.5,30); p=(cos(a)*R,sin(a)*R,0); barrel(M,p,r.uniform(.8,1.05)) if i%2 else crate(M,p,r.uniform(1.1,1.7),r.random()*3)
    for i in range(10):   # benches, planters
        a=.02+i*2*pi/10
        if abs(cos(a))<.3: continue
        i0=len(M.v); wd=timber(); [M.box((0,y,1.05),(3.4,.32,.12),wd,'x',.03) for y in(-.4,0,.4)]; M.box((0,.7,1.8),(3.4,.12,.6),wd,'x',.03); [M.box((x,.1,.5),(.16,1.1,1),iron(),'x',.02) for x in(-1.4,1.4)]; xf(M,i0,(cos(a)*17.5,sin(a)*17.5,0),a-pi/2)
    k=iron()
    for j,(a,b,z) in enumerate(((.35,2.45,9.5),(.7,2.8,10.5),(-.2,3.35,10),(-1.25,-1.9,9))):   # bunting across the square
        A=V((cos(a)*31,sin(a)*31,z+3)); B=V((cos(b)*31,sin(b)*31,z+3)); pts=[A.lerp(B,i/30)-V((0,0,3.4*(1-((i-15)/15)**2))) for i in range(31)]; M.tube(pts,.05,k,'x',n=4); u=(B-A).normalized()
        for i,p in enumerate(pts[1:-1]):
            if i%2: M.ball(p-V((0,0,.28)),.2,ENV['lamp'],'x')
            else: M.add([p-u*.55,p+u*.55,p-V((0,0,1.15))],[[0,1,2]],mat('bunt%d'%(i//2%4),[(.9,.16,.14),(1,.68,.1),(.12,.5,.75),(.95,.45,.6)][i//2%4],.8),'x')
    for i in range(1500): a,R=r.uniform(0,6.28),r.uniform(34,75); p=V((cos(a)*R,sin(a)*R,-.1)); M.add([p-V((.09,0,0)),p+V((.09,0,0)),p+V((r.uniform(-.2,.2),0,r.uniform(.5,1)))],[[0,1,2]],mat('blade%d'%(i%2),[(.22,.55,.1),(.3,.62,.14)][i%2],.9),'x') if abs(p.x)>6.5 or p.y>0 else None
    put(M,'SqProps','square')
    for x,c in((-14.5,(.75,.05,.08)),(14.5,(.75,.05,.08))): flag('square',(x,45.6,17.5),3,7,c)
    for x in(-5,5): flag('square',(x,42.4,13.2),1.9,4.6,(.05,.25,.6))

def gate():
    r=random.Random(5); st=mat('wallst',(.5,.42,.32),.9); s2=mat('wallst2',(.38,.32,.26),.9); wd=timber(); k=iron(); g=gold()
    M=Mesh(); M.add([(-190,-190,-.12),(190,-190,-.12),(190,190,-.12),(-190,190,-.12)],[[0,1,2,3]],mat('grass',(.2,.5,.1),.95),'x')
    M.box((0,-10,-.02),(17,40,.16),mat('grout',(.3,.24,.18),.95),'x',0)
    for j in range(32):
        x=-8
        while x<7.4: d=r.uniform(1.2,2.2); M.box((x+d/2,-29+j*1.22,r.uniform(.0,.05)),(d*.95,1.15,.18),mat('pv%d'%r.randrange(4),[(.60,.46,.31),(.52,.39,.26),(.67,.53,.37),(.46,.36,.26)][r.randrange(4)],.82),'x',.05); x+=d
    put(M,'GtGround','gate')
    M=Mesh()
    for q in(-1,1):
        M.box((q*26.5,9,8),(36,5,16),st,'x',.1)
        for i in range(12): M.box((q*(10+i*3),6.6,17),(1.7,1,2),st,'x',.08)
        for i in range(70): M.box((q*r.uniform(11,43),6.42,r.uniform(.6,15)),(r.uniform(1.2,2.4),.25,.8),s2 if i%3 else st,'x',.07)
        M.cyl((q*9.5,7.5,11),4,22,st,'x',n=20); M.cyl((q*9.5,7.5,22.3),4.7,1.4,s2,'x',n=20); [M.box((q*9.5+cos(a)*4.3,7.5+sin(a)*4.3,23.8),(1.3,1.3,1.9),st,'x',.08,rot=RZ(a)) for a in[i*pi/4 for i in range(8)]]; M.cyl((q*9.5,7.5,28.5),4.6,8,mat('redroof',(.62,.14,.08),.7),'x',r2=.05,n=20); M.cyl((q*9.5,7.5,34),.1,4,g,'x')
        for a in range(40): b=r.uniform(-2.6,-.5); M.box((q*9.5+cos(b)*4,7.5+sin(b)*4,r.uniform(.5,21)),(.35,r.uniform(1,1.9),.75),s2,'x',.08,rot=RZ(b))
        for z in(8,15): M.box((q*9.5,3.55,z),(.7,.5,2.6),ENV['win'],'x',.1)
        M.cyl((q*5.3,3.6,4.8),.12,1.5,wd,'x',n=8); M.box((q*5.3,3.7,4.2),(.3,.9,.2),k,'x',.03); M.ball((q*5.3,3.6,5.9),.42,ENV['lamp'],'x',(.8,.8,1.5))
        M.cyl((q*7.2,-1,3.4),.9,.16,mat('shieldb',(.08,.24,.55),.5),'x',axis='Y',n=24); M.cyl((q*7.2,-1.12,3.4),.5,.1,g,'x',axis='Y',n=6)
        M.box((q*7.2,-.7,1.7),(.22,.22,3.4),wd,'x',.03); M.box((q*7.2,-.7,.1),(1.6,1.6,.2),wd,'x',.04)
    M.box((0,8,17),(12,6,9),st,'x',.12); [M.box((-5+i*2.5,5,22.3),(1.5,1,1.8),st,'x',.08) for i in range(5)]
    for i in range(13): a=pi*i/12; M.box((cos(a)*4.9,4.8,8+sin(a)*4.9),(1.25,.9,1.5),s2,'x',.08,rot=Matrix.Rotation(-a+pi/2,4,'Y'))   # arch stones
    M.add([(cos(pi*i/12)*4.4,9,8+sin(pi*i/12)*4.4) for i in range(13)]+[(-4.4,9,0),(4.4,9,0)],[list(range(15))],mat('beyond',(.95,.78,.5),1,emit=.7),'x')
    for i in range(7): M.box((-3.9+i*1.3,7.6,10.4),(.28,.28,6),k,'x',.03); M.cyl((-3.9+i*1.3,7.6,7.1),.2,.6,k,'x',r2=.4,n=4)
    for i in range(3): M.box((0,7.6,8.6+i*1.4),(8.4,.22,.28),k,'x',.03)
    M.cyl((0,4.9,18.4),1.7,.3,g,'x',axis='Y',n=28); M.cyl((0,4.7,18.4),1.2,.2,mat('shieldb',(.08,.24,.55),.5),'x',axis='Y',n=28)
    for p,s in(((-11,-4,0),1.1),((-12.4,-5,0),.9),((11.5,-3.5,0),1)): barrel(M,p,s)
    for p,s,a in(((-13.5,-3,0),1.8,.3),((12,-6,0),1.6,.8),((13.6,-4.8,0),2,.2),((12.6,-5.2,1.7),1.1,.5)): crate(M,p,s,a)
    i0=len(M.v); M.box((0,0,1.6),(4.2,2.4,.3),wd,'x',.04); [M.box((0,y,2.3),(4.2,.15,1.2),wd,'x',.03) for y in(-1.2,1.2)]; [M.cyl((x,y,1),1,.2,wd,'x',axis='Y',n=14) for x in(-1.2,1.2) for y in(-1.4,1.4)]; [M.ball((r.uniform(-1.6,1.6),r.uniform(-.8,.8),2.4+r.random()*.7),.75,mat('hay',(.85,.62,.18),.95),'x',(1.2,1,.7)) for _ in range(12)]; xf(M,i0,(-13.5,-10.5,0),.5)
    for x in(-17,17,-26,27): tree(M,(x,-2+x*.08,0),r); bush(M,(x*.75,1.8,0),r,1.3)
    for i in range(1300): p=V((r.choice((-1,1))*r.uniform(8.8,40),r.uniform(-30,5),-.1)); M.add([p-V((.09,0,0)),p+V((.09,0,0)),p+V((r.uniform(-.2,.2),0,r.uniform(.4,.9)))],[[0,1,2]],mat('blade%d'%(i%2),[(.22,.55,.1),(.3,.62,.14)][i%2],.9),'x')
    put(M,'GtWalls','gate')
    for q in(-1,1): flag('gate',(q*9.5,3.2,19.5),2.6,7,(.75,.05,.08)); flag('gate',(q*18,6.1,14),2.6,6,(.05,.25,.6))

def bakery():
    r=random.Random(9); br=[mat('brick%d'%i,c,.9) for i,c in enumerate([(.62,.27,.17),(.7,.34,.2),(.54,.22,.15)])]; wd=timber(); dk=mat('timber',(.16,.085,.045),.85); cr=mat('cream',(.86,.62,.34),.7); k=iron(); lo=[mat('loaf%d'%i,c,.7) for i,c in enumerate([(.8,.46,.16),(.7,.36,.11),(.9,.64,.3)])]; co=mat('copper',(.85,.38,.18),.25,metal=.9)
    M=Mesh()
    for i in range(16):
        for j in range(14): M.box((-15+i*2,-13+j*2,-.05),(1.95,1.95,.2),mat('tile%d'%((i+j)%2),[(.93,.86,.72),(.6,.24,.16)][(i+j)%2],.35),'x',.03)
    M.box((0,9.3,8),(34,1,16),cr,'x',0); M.box((-15.5,0,8),(1,20,16),cr,'x',0); M.box((15.5,0,8),(1,20,16),cr,'x',0); M.box((0,8.7,.9),(34,.5,1.8),wd,'x',.05)
    for i in range(6): M.box((-14+i*5.6,3,14.4),(.8,20,.9),dk,'x',.08)
    M.box((0,4,15.4),(34,14,.4),wd,'x',0); [M.box((x,8.7,8),(.7,.5,16),dk,'x',.06) for x in(-9.5,9.5,-15,15)]
    # brick oven with a mouth of fire
    for z in range(12):
        n=9; [M.box((-4.6+i*1.15+(.55 if z%2 else 0),6.2,.5+z*.8),(1.08,3.6,.74),br[r.randrange(3)],'x',.06) for i in range(n) if not(2<=z<=6 and abs(-4.6+i*1.15+(.55 if z%2 else 0))<2.3)]
    M.box((0,7.6,4),(5,.8,5),mat('soot',(.03,.02,.02),1),'x',0); M.box((0,7,9.9),(11.4,4.4,.6),wd,'x',.08); M.box((0,7.2,13),(5,3,6),br[0],'x',.1)
    for i in range(9): a=pi*i/8; M.box((cos(a)*2.9,4.2,4.4+sin(a)*2.5),(1,.7,.95),mat('stone2',(.6,.57,.53),.8),'x',.08,rot=Matrix.Rotation(-a+pi/2,4,'Y'))
    for i in range(16): M.ball((r.uniform(-1.8,1.8),6.6,2+r.random()*.5),r.uniform(.25,.5),mat('coal',(1,.25,.04),.8,emit=5),'x');
    for i in range(7): x=-1.6+i*.53; M.tube([(x,6.5,2.1),(x+.15,6.4,2.9),(x-.05,6.4,3.5+.7*sin(i*2))],[.38,.26,.02],mat('ovenfire',(1,.45,.07),.8,emit=7),'x',n=6)
    for q in(-1,1):   # shelves stacked with bread
        for z in(3,5.6,8.2,10.8):
            M.box((q*10.8,7.9,z),(7.6,1.8,.25),wd,'x',.04)
            for i in range(9):
                x=q*10.8-3.2+i*.8; kd=(i+int(z))%3
                if kd==0: M.ball((x,7.6,z+.45),.42,lo[i%3],'x',(1,1,.75))
                elif kd==1: M.ball((x,7.6,z+.4),.36,lo[i%3],'x',(1,1.9,.8))
                else: M.cyl((x,7.7,z+.75),.16,1.2,lo[i%3],'x',n=8)
        for x in(-3.8,3.8): M.box((q*10.8+x,7.9,6.4),(.25,1.8,12),wd,'x',.04)
        i0=len(M.v); M.box((0,0,1.6),(5.4,2.4,3.2),wd,'x',.08); M.box((0,0,3.3),(5.9,2.9,.3),mat('trim',(.98,.93,.82),.6),'x',.05); [M.box((-2+i*1.3,-1.25,1.6),(1,.12,2.4),dk,'x',.05) for i in range(4)]
        for i in range(5): M.ball((-2+i,.1,3.8),.48,lo[i%3],'x',(1,.9,.7)); M.ball((-2+i,.1,4.1),.2,mat('icing%d'%(i%2),[(.98,.6,.72),(.98,.95,.9)][i%2],.5),'x')
        M.cyl((2.2,.6,4.3),.35,1.6,mat('jar',(.7,.85,.9),.05),'x',n=14); xf(M,i0,(q*8.6,-1.5,0),q*-.35)
    for i in range(9): x=-4+i; M.tube([(x,5.2,12.5),(x,5.2,11.4+.4*sin(i*3))],.03,k,'x',n=4); M.cyl((x,5.2,10.9+.4*sin(i*3)),.42,.14,co if i%2 else k,'x',axis='Y',n=18)
    for i in range(6): p=(r.choice((-1,1))*r.uniform(11.5,13.5),r.uniform(-7,3)); M.ball((*p,.9),1,mat('sack',(.82,.74,.58),.95),'x',(1,.85,1.1)); M.cyl((*p,2.05),.28,.4,mat('sack',(.82,.74,.58),.95),'x',n=8)
    for x in(-6.5,0,6.5): M.tube([(x,-1,14),(x,-1,11.6)],.05,k,'x',n=4); M.cyl((x,-1,11.3),1.1,.8,co,'x',r2=.3,n=16); M.ball((x,-1,10.9),.4,ENV['lamp'],'x')
    put(M,'Bakery','bakery')

def yard():
    r=random.Random(31); wd=timber(); dk=mat('timber',(.16,.085,.045),.85); k=iron(); sd=mat('sand',(.72,.47,.22),.95); rd=mat('ragred',(.7,.08,.06),.9); hy=mat('hay',(.85,.62,.18),.95); st=mat('steel',(.55,.58,.65),.3,metal=.7)
    M=Mesh(); M.add([(-190,-190,-.12),(190,-190,-.12),(190,190,-.12),(-190,190,-.12)],[[0,1,2,3]],mat('dirt',(.46,.32,.18),.95),'x'); M.cyl((0,0,-.08),11,.2,sd,'x',n=48)
    for i in range(34): a=i*2*pi/34; M.box((cos(a)*11.3,sin(a)*11.3,.2),(.9,1.8,.7),mat('stone2',(.6,.57,.53),.8),'x',.12,rot=RZ(a))
    for i in range(90): a,R=r.uniform(0,6.28),r.uniform(1,24); M.box((cos(a)*R,sin(a)*R,.02),(r.uniform(.1,.35),.2,.1),mat('stone2',(.6,.57,.53),.8),'x',.03,rot=RZ(a*3))
    for i in range(46):   # sharpened palisade
        a=-.35+i*(pi+.7)/45; h=r.uniform(8,9.6); p=(cos(a)*21,sin(a)*21); M.cyl((*p,h/2),.78,h,wd if i%3 else dk,'x',n=9); M.cyl((*p,h+.8),.78,1.6,wd,'x',r2=.03,n=9)
    for z in(3,6.6): M.tube([(cos(a)*20.1,sin(a)*20.1,z) for a in[-.35+i*(pi+.7)/30 for i in range(31)]],.22,dk,'x',n=6)
    for a,h in((.75,0),(1.25,1),(1.95,0),(2.45,1)):   # training dummies with worried faces
        i0=len(M.v); M.cyl((0,0,1.6),.2,3.2,dk,'x',n=8); M.box((0,0,3.4),(1.6,1,2),hy,'x',.25); M.box((0,0,4),(4,.3,.3),dk,'x',.05); M.ball((0,0,5.3),.8,mat('sack',(.82,.74,.58),.95),'x'); M.cyl((0,-.55,3.5),.6,.08,rd,'x',axis='Y',n=18); M.cyl((0,-.62,3.5),.3,.08,mat('trim',(.98,.93,.82),.6),'x',axis='Y',n=18)
        for q in(-1,1): [M.box((q*.3,-.76,5.4),(.3,.05,.07),k,'x',0,rot=Matrix.Rotation(b,4,'Y')) for b in(.8,-.8)]
        M.box((0,-.77,5.0),(.35,.05,.06),k,'x',0); xf(M,i0,(cos(a)*14.5,sin(a)*14.5,0),a-pi/2)
    for q in(-1,1):   # weapon racks
        i0=len(M.v); [M.box((x,0,2),(.25,.5,4),dk,'x',.04) for x in(-2.5,2.5)]; [M.box((0,0,z),(5.2,.3,.25),dk,'x',.04) for z in(1.2,3.2)]
        for i in range(5): M.box((-2+i,-.3,2.9),(.16,.08,3.4),st,'x',.02); M.box((-2+i,-.3,1.3),(.7,.16,.16),gold(),'x',.03); M.cyl((-2+i,-.3,.85),.08,.8,dk,'x',n=6)
        xf(M,i0,(q*13.5,3,0),-q*pi/2*.8)
        M.cyl((q*4.6,6,1),.14,5.2,st,'x',axis='X',n=10); [M.cyl((q*4.6+x,6,1),1,.45,k,'x',axis='X',n=20) for x in(-2.1,-1.6,1.6,2.1)]
        M.cyl((q*8.8,9.8,4.6),.14,9,dk,'x',n=8); [M.box((q*8.8,9.8,3+i*1.4),(1.5,.3,.7),mat('trim',(.98,.93,.82),.6) if i%2 else rd,'x',.05,rot=Matrix.Rotation(q*.12*(-1)**i,4,'Y')) for i in range(4)]
    for p,s,a in(((-9.5,-1.5,0),1.9,.3),((-10.4,1,0),1.5,.9),((-9.6,-1.4,1.9),1.2,.6),((10,-2,0),1.7,.4)): crate(M,p,s,a)
    for p in((9.8,1,0),(11,-.4,0),(-12,-2,0)): barrel(M,p,1.1)
    M.box((0,19.4,9.4),(13,.5,3),wd,'x',.1); M.tube([(-5,19.05,9),(-4,19.05,10.2),(-3,19.05,9),(-2,19.05,10.2)],.18,rd,'x',n=6); M.tube([(5,19.05,9),(4,19.05,10.2),(3,19.05,9),(2,19.05,10.2)],.18,rd,'x',n=6); M.ball((0,19,9.6),.95,mat('trim',(.98,.93,.82),.6),'x',(1,.4,1)); [M.ball((q*.35,18.55,9.7),.24,k,'x',(1,.5,1)) for q in(-1,1)]
    put(M,'Yard','yard')
    for x in(-10.5,10.5): flag('yard',(x,16.6,9.4),2.6,5.6,(.7,.08,.06),False)

def txt(M,s,loc,size,m,rot=Matrix()):   # lettering as mesh, faces -Y
    c=bpy.data.curves.new('t','FONT'); c.body=s; c.font=bpy.data.fonts.load(os.path.dirname(os.path.abspath(__file__))+'/../film/Lilita.ttf',check_existing=True); c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.02; o=bpy.data.objects.new('t',c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); Q=Matrix.Translation(loc)@rot@Matrix.Rotation(pi/2,4,'X'); M.add([Q@v.co for v in me.vertices],[list(p.vertices) for p in me.polygons],m,'x'); bpy.data.objects.remove(o)
def coins(M,c,R,h,n,r):   # a heap with every coin its own disc
    g=gold(); M.cyl(V(c)+V((0,0,h/2-.1)),R*.92,h,g,'x',r2=.1,n=20)
    for i in range(n): a,q=r.uniform(0,6.28),r.random()**.55; M.cyl(V(c)+V((cos(a)*R*q,sin(a)*R*q,h*(1-q)+.04)),r.uniform(.16,.24),.06,g if i%4 else mat('coin2',(.95,.5,.08),.3,metal=.9),'x',n=9); b=len(M.v)-18; T_=Matrix.Translation(M.v[b]); X=T_@Matrix.Rotation(r.uniform(-.7,.7),4,'X')@Matrix.Rotation(r.uniform(-.7,.7),4,'Y')@T_.inverted(); [M.v.__setitem__(j,X@M.v[j]) for j in range(b,len(M.v))]
def chest(M,p,a,r,s=1):
    i0=len(M.v); w=timber(); g=gold(); M.box((0,0,.6*s),(2.4*s,1.4*s,1.2*s),w,'x',.06); M.cyl((0,.65*s,1.75*s),.72*s,2.4*s,w,'x',axis='X',n=16); [M.box((x*s,0,.62*s),(.16*s,1.46*s,1.24*s),g,'x',.02) for x in(-1,0,1)]; M.box((0,-.74*s,.95*s),(.4*s,.1,.44*s),g,'x',.03); coins(M,(0,-.1,1.05*s),.85*s,.6*s,40,r); xf(M,i0,p,a)
def ship(M,p):
    i0=len(M.v); hu=mat('hull',(.36,.15,.06),.7); wl=mat('hullt',(.62,.33,.12),.7); g=gold(); sa=mat('sailm',(.93,.86,.72),.85); rs=mat('sailr',(.72,.09,.07),.85); dk=mat('timber',(.16,.085,.045),.85); n=15; k=7; vs=[]
    for i in range(n):
        u=i/(n-1)*2-1; w=3.3*(1-max(0,u)**2.6)*(1-.25*max(0,-u)**3); top=3.4+1.9*max(0,-u)**3+1.6*max(0,u)**3
        for j in range(k): v=j/(k-1); a=pi*v; vs.append((u*10+(1.4*u if u>.6 else 0)*abs(cos(a)),-w*cos(a)*(1 if abs(cos(a))>.3 else 1),top*abs(cos(a))**.6*1.0-1.6*(1-abs(cos(a))**.6)))
    M.add(vs,[[i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1] for i in range(n-1) for j in range(k-1)]+[list(range(k)),list(range((n-1)*k,n*k))[::-1]],hu,'x')
    for f,m in((.94,wl),(.7,g),(.45,wl)):
        for s in(-1,1): P=[]; [P.append((( u:=i/(n-1)*2-1)*10+(1.4*u if u>.6 else 0),s*(3.36*(1-max(0,u)**2.6)*(1-.25*max(0,-u)**3)*f**.12+.05),(3.4+1.9*max(0,-u)**3+1.6*max(0,u)**3)*f)) for i in range(n)]; M.tube(P,.16 if m is not g else .1,m,'x',n=6)
    M.box((0,0,2.7),(17,5.4,.2),wl,'x',0); M.box((-8,0,4.6),(4,5.4,2.8),hu,'x',.1); [M.box((-8+x,-2.78,4.8),(.8,.12,1),ENV['win'],'x',.04) for x in(-1.1,0,1.1)]; M.box((-8,0,6.1),(4.6,6,.25),wl,'x',.05); [M.box((-6.4+x*2.6,-3.35,2.3),(.85,.25,.85),dk,'x',.05) for x in range(6)]
    M.tube([(10.5,0,5),(14.5,0,7.2)],[.3,.12],dk,'x',n=8); M.ball((11.6,0,4.4),.55,g,'x',(1.5,.8,1))
    for x,h in((-4,17),(3.5,19)):
        M.cyl((x,0,h/2+2),.3,h,dk,'x',r2=.16,n=10); M.cyl((x,0,h*.86+2),.9,.7,wl,'x',r2=1.1,n=12)
        for z0,z1,wd in((5,10.4,4.6),(11,14.6,3.5)):
            M.cyl((x,0,z1+.1),.14,2*wd+.8,dk,'x',axis='Y',n=8); vs=[(x-.35-1.5*sin(pi*j/6),(-1+2*i/8)*wd*(1.05-.12*j/6*0),z1-(z1-z0)*j/6) for j in range(7) for i in range(9)]; [M.add([vs[j*9+i],vs[j*9+i+1],vs[(j+1)*9+i+1],vs[(j+1)*9+i]],[[0,1,2,3]],rs if i%2 else sa,'x') for j in range(6) for i in range(8)]
        for s in(-1,1): [M.tube([(x+q,s*3.1,3.4),(x,0,h*.86+1.8)],.035,dk,'x',n=4) for q in(-1.6,-.8,0,.8)]
        M.add([(x,0,h+2),(x-2.6,.3,h+1.5),(x,0,h+1)],[[0,1,2]],rs,'x')
    xf(M,i0,p,pi*.0)

def harbour():
    r=random.Random(41); wd=timber(); dk=mat('timber',(.16,.085,.045),.85); st=mat('wallst',(.5,.42,.32),.9); k=iron(); w=mat('sea',(.02,.22,.34),.07); nt=w.node_tree; b=nt.nodes['Principled BSDF']; no=nt.nodes.new('ShaderNodeTexNoise'); bu=nt.nodes.new('ShaderNodeBump'); tc=nt.nodes.new('ShaderNodeTexCoord'); no.inputs['Scale'].default_value=.55; no.inputs['Detail'].default_value=4; bu.inputs['Strength'].default_value=.55; nt.links.new(tc.outputs['Object'],no.inputs['Vector']); nt.links.new(no.outputs[0],bu.inputs['Height']); nt.links.new(bu.outputs[0],b.inputs['Normal']); ENV['sea']=no
    M=Mesh(); M.add([(-190,2,-1.3),(190,2,-1.3),(190,190,-1.3),(-190,190,-1.3)],[[0,1,2,3]],w,'x'); put(M,'Sea','harbour')
    M=Mesh(); M.box((0,-24,-1.4),(120,51,2.6),st,'x',0)
    for j in range(22):
        x=-24
        while x<24: d=r.uniform(1.4,2.6); M.box((x+d/2,1-j*1.22,r.uniform(-.04,.0)),(d*.95,1.15,.2),mat('pv%d'%r.randrange(4),[(.60,.46,.31),(.52,.39,.26),(.67,.53,.37),(.46,.36,.26)][r.randrange(4)],.82),'x',.05); x+=d
    for i in range(24): M.box((-23+i*2,1.65,.12),(1.9,.7,.5),mat('trim',(.98,.93,.82),.6),'x',.07)
    for x in(-12.5,13.5):   # jetties
        for i in range(15): M.box((x,2.6+i*1.05,-.12),(4,.95,.16),wd,'x',.04,rot=RZ(r.uniform(-.02,.02)))
        for i in range(5): [M.cyl((x+s*1.9,3+i*3.4,-.3),.26,3.2,dk,'x',n=9) for s in(-1,1)]; [M.cyl((x+s*1.9,3+i*3.4,1.2),.3,.16,mat('trim',(1,1,1)),'x',n=9) for s in(-1,1)]
        [M.tube([(x+s*1.9,3+i*3.4,1.0),(x+s*1.9,4.7+i*3.4,.55),(x+s*1.9,6.4+i*3.4,1.0)],.07,mat('rope',(.6,.43,.22),.95),'x',n=6) for s in(-1,1) for i in range(4)]
    for x in(-7,-1.5,4,9): M.cyl((x,.9,.55),.34,1.0,k,'x',n=12); M.cyl((x,.9,1.05),.5,.24,k,'x',n=12); M.tube([(x,.5,.6),(x+.6,2,.3),(x+1,6,2)],.07,mat('rope',(.6,.43,.22),.95),'x',n=6)
    put(M,'Quay','harbour'); M=Mesh(); ship(M,(1,12,-.6)); put(M,'Ship','harbour'); M=Mesh()
    for q,p in enumerate(((-13.5,22,-1),(20,26,-1),(27,17,-1),(-30,30,-1))): i0=len(M.v); c=[(.8,.15,.1),(.1,.4,.6),(.95,.7,.1),(.2,.55,.3)][q]; M.ball((0,0,.4),1,mat('boat%d'%q,c,.6),'x',(3,1.2,.9)); M.box((0,0,1.0),(4.6,1.9,.12),wd,'x',.04); M.cyl((0,0,4),.1,6,dk,'x',n=7); M.add([(.1,0,7),(.1,0,1.8),(2.8,.3,1.9)],[[0,1,2]],mat('sailm',(1,1,1)),'x'); M.add([(-.1,0,6.4),(-.1,0,1.8),(-2.0,.3,1.9)],[[0,1,2]],mat('boat%d'%q,(1,1,1)),'x'); xf(M,i0,p,r.uniform(-.5,.5))
    c=V((-44,74,-1)); [M.ball(c+V((r.uniform(-7,7),r.uniform(-5,5),0)),r.uniform(3,5),mat('stone2',(.6,.57,.53),.8),'x',(1,1,.7)) for _ in range(12)]; [M.cyl(c+V((0,0,5+i*3.4)),2.9-.2*i,3.4,mat('trim',(.98,.93,.82),.6) if i%2 else mat('boat0',(1,1,1)),'x',r2=2.7-.2*i,n=20) for i in range(7)]; M.cyl(c+V((0,0,28)),2.4,.5,k,'x',n=20); M.cyl(c+V((0,0,29.6)),1.3,2.8,ENV['lamp'],'x',n=14); M.cyl(c+V((0,0,32)),2,2,mat('redroof',(.62,.14,.08),.7),'x',r2=.1,n=20)
    for p,s in(((-8.6,-1.2,0),1.2),((-9.9,-.6,0),1.05),((-9.2,-2.4,0),.9),((10.6,-1.4,0),1.15),((11.8,-2.2,0),1)): barrel(M,p,s)
    for p,s,a in(((-11.4,-2.2,0),2,.2),((-11.2,-2.1,2.05),1.3,.6),((12.6,-.6,0),1.9,.3),((14.4,-1.5,0),1.5,.8)): crate(M,p,s,a)
    for x,y in((-7.2,-1.9),(9.0,-2.6)): i0=len(M.v); M.box((0,0,.5),(1.8,1.3,.9),wd,'x',.05); [M.ball((-.6+.3*(i%5),-.35+.35*(i//5),1.05),.26,mat('fishm',(.5,.62,.7),.25,metal=.4),'x',(1.6,.6,.5)) for i in range(15)]; xf(M,i0,(x,y,0),r.uniform(-.4,.4))
    for x in(-17,17,-5.4,6.2): lamp(M,(x,-.6,0))
    stall(M,(-16.5,-5,0),1.1,(.2,.45,.7),'fruit'); stall(M,(16.5,-6,0),-1.1,(.8,.3,.2),'bread')
    put(M,'HbProps','harbour')
    M=Mesh(); [house(M,(s*(27+3*i),4+i*11 if 0 else -6-i*11,0),-s*pi/2,r,['fruit','cloth'][i%2]) for s in(-1,1) for i in range(3)]; put(M,'HbHouses','harbour'); flag('harbour',(-17,-1.1,8.2),1.6,3.6,(.05,.25,.6)); flag('harbour',(17,-1.1,8.2),1.6,3.6,(.05,.25,.6))

def candle(M,p,s=1): M.cyl(V(p)+V((0,0,.3*s)),.12*s,.6*s,mat('wax2',(.95,.88,.7),.5),'x',n=10); M.ball(V(p)+V((0,0,.76*s)),.09*s,mat('flame',(1,.55,.1),.5,emit=9),'x',(1,1,2)); M.ball(V(p)+V((.09*s,0,.5*s)),.05*s,mat('wax2',(1,1,1)),'x',(1,1,2))
def vault():
    r=random.Random(19); st=mat('vst',(.32,.25,.2),.85); s2=mat('vst2',(.24,.19,.16),.9); g=gold(); wd=timber(); dk=mat('timber',(.16,.085,.045),.85); k=iron(); stl=mat('steel',(.55,.58,.65),.3,metal=.7)
    M=Mesh()
    for i in range(12):
        for j in range(13): M.box((-12+i*2.2,-13+j*2.2,-.05),(2.13,2.13,.2),mat('vt%d'%((i+j)%2),[(.36,.26,.2),(.16,.1,.09)][(i+j)%2],.35),'x',.03)
    M.box((0,12.2,8),(28,1,18),st,'x',0); [M.box((s*13.4,-1,8),(1,28,18),st,'x',0) for s in(-1,1)]; M.box((0,-1,16.6),(28,28,.6),s2,'x',0)
    for i in range(110): x=r.uniform(-13,13); M.box((x,11.65,r.uniform(.6,15)),(r.uniform(1.2,2.3),.22,.85),s2 if i%2 else st,'x',.07)
    for y in(-6,1,8):   # ribs of the ceiling
        for a in range(15): q=pi*a/14; M.box((cos(q)*12.4,y,9+sin(q)*7),(2.5,1.1,1),s2 if a%2 else st,'x',.09,rot=Matrix.Rotation(-q+pi/2,4,'Y'))
        for s in(-1,1): M.cyl((s*12.1,y,4.5),.85,9,st,'x',n=14); M.cyl((s*12.1,y,9),1.2,.8,g,'x',n=14); M.cyl((s*12.1,y,.5),1.2,1,g,'x',n=14)
    M.cyl((0,11.4,7.2),4.6,.8,stl,'x',axis='Y',n=36); M.cyl((0,10.9,7.2),3.7,.5,k,'x',axis='Y',n=36); M.cyl((0,10.6,7.2),3.2,.4,stl,'x',axis='Y',n=36); [M.cyl((cos(a)*4.1,10.9,7.2+sin(a)*4.1),.26,.5,g,'x',axis='Y',n=8) for a in[i*pi/8 for i in range(16)]]; [M.tube([(0,10.2,7.2),(cos(a)*2.1,10.1,7.2+sin(a)*2.1)],.15,g,'x',n=7) for a in[i*pi/3 for i in range(6)]]; M.tube([(cos(a)*2.1,10.1,7.2+sin(a)*2.1) for a in[i*pi/12 for i in range(25)]],.16,g,'x',n=8); M.ball((0,10.1,7.2),.5,g,'x')
    for c,R,h,n in(((-6.9,6.4,0),3.7,5.4,210),((6.9,6.6,0),3.8,6.0,220),((-10,-.5,0),2.6,2.2,90),((10.4,.5,0),2.4,2.1,90),((3.6,9.4,0),2.2,1.6,60)): coins(M,c,R,h,n,r)
    chest(M,(-5.6,3.4,0),.5,r,1.1); chest(M,(6.0,3.8,0),-.5,r,1.2); chest(M,(8.6,-2.6,0),-1.0,r)
    for i in range(6): a=r.uniform(0,6); M.box((-7+r.uniform(-1.5,1.5),6+r.uniform(-1.6,1.6),3.2+r.random()*.9),(.95,.42,.32),g,'x',.05,rot=RZ(a)@Matrix.Rotation(.3,4,'X'))
    M.box((0,-2,.05),(4.6,20,.06),mat('carpet',(.6,.04,.07),.9),'x',.01); [M.box((s*2.2,-2,.07),(.16,20,.06),g,'x',0) for s in(-1,1)]
    M.box((0,2.6,1.5),(6.4,2.2,2.6),dk,'x',.1); M.box((0,2.6,2.9),(7,2.7,.28),wd,'x',.06); [M.box((-2.2+i*2.2,1.45,1.5),(1.7,.12,1.9),wd,'x',.05) for i in range(3)]; [M.cyl((-2.2+i*2.2,1.35,1.5),.34,.1,g,'x',axis='Y',n=8) for i in range(3)]
    for i in range(9): [M.cyl((-2.9+.42*(i%5)+(3.9 if i>4 else 0),2.2+.4*(i//5),3.08+.07*j),.18,.06,g,'x',n=12) for j in range(3+(i*5)%6)]
    [candle(M,(x,3.2,3.05),1.2) for x in(-3.1,3.1)]
    M.cyl((0,1,14.4),2.6,.18,g,'x',n=24); M.cyl((0,1,15.6),.07,4,k,'x',n=6); [candle(M,(cos(a)*2.4,1+sin(a)*2.4,14.5),1.3) for a in[i*pi/5 for i in range(10)]]
    M.box((0,11.4,13.2),(9.5,.3,1.9),dk,'x',.1); txt(M,'FALL FUND',(0,11.2,13.2),1.7,mat('signglow',(1,.55,.08),.4,emit=2.2)); put(M,'Vault','vault'); [flag('vault',(s*6.6,11.2,12),2,5.4,(.6,.04,.07)) for s in(-1,1)]

def attic():
    r=random.Random(23); wd=mat('timber2',(.3,.17,.08),.85); dk=mat('timber',(.16,.085,.045),.85); g=gold(); k=iron(); pa=mat('paperm',(.88,.78,.56),.9); M=Mesh()
    for i in range(16): M.box((-8+i*1.07,-2,-.05),(1.02,20,.16),wd if i%3 else dk,'x',.03)
    M.box((0,7.4,5),(18,.4,12),mat('plasterw',(.42,.33,.26),.95),'x',0)
    for s in(-1,1):
        for i in range(9): M.box((s*(8.4-i*.86),-2,2.4+i*1.02),(1.45,20,.2),wd if i%2 else dk,'x',.03,rot=Matrix.Rotation(s*.87,4,'Y'))
        for y in(-6,0,6.6): M.tube([(s*8.6,y,1.6),(s*.1,y,11.2)],.3,dk,'x',n=6)
        M.box((s*8.5,-2,1),(.3,20,2.4),wd,'x',0)
    M.box((0,-2,10.7),(3.4,20,.2),dk,'x',.03)
    for y in(-6,0,6.6): M.box((0,y,8.4),(6,.42,.45),dk,'x',.05)
    M.cyl((0,7.2,7.0),1.9,.3,dk,'x',axis='Y',n=30); M.cyl((0,7.08,7.0),1.6,.24,mat('moonwin',(.35,.55,1),.3,emit=1.5),'x',axis='Y',n=30); M.box((0,6.95,7.0),(.14,.1,3.2),dk,'x',0); M.box((0,6.95,7.0),(3.2,.1,.14),dk,'x',0); M.cyl((.55,6.98,7.4),.5,.08,mat('moondisc',(1,.96,.8),.8,emit=2.6),'x',axis='Y',n=22)
    M.box((0,2.4,2.55),(6.2,2.5,.25),wd,'x',.05); [M.box((x,y,1.25),(.3,.3,2.5),dk,'x',.03) for x in(-2.8,2.8) for y in(1.4,3.4)]; M.box((2.0,2.4,2.0),(1.7,2.2,.8),dk,'x',.05); M.ball((2.0,1.25,2.0),.12,g,'x')
    for x,y,n in((-2.4,2.9,9),(-1.95,2.6,6),(-2.5,2.3,4),(2.3,2.9,3)): [M.cyl((x+r.uniform(-.03,.03),y,2.71+.07*j),.19,.06,g,'x',n=14) for j in range(n)]
    M.box((.2,2.2,2.72),(1.9,1.3,.1),pa,'x',.02,rot=RZ(.05)); M.box((.2,2.2,2.70),(2.1,1.45,.08),mat('ledger',(.4,.05,.05),.6),'x',.02,rot=RZ(.05)); [M.box((-.25+.9*(i//5),1.8+.18*(i%5),2.78),(.7,.03,.01),k,'x',0,rot=RZ(.05)) for i in range(10)]; M.cyl((1.5,3,2.85),.2,.34,k,'x',n=12); M.tube([(1.5,3,2.9),(1.7,3.1,3.6),(1.9,3.15,4.1)],[.02,.08,.01],mat('feather',(.95,.95,.9),.8),'x',n=6)
    candle(M,(-1.2,3.2,2.68),1.4); candle(M,(2.75,2.1,2.68),1.1); candle(M,(-6.2,5.6,3.6),1.2)
    for z in(3.4,5.2): M.box((-6.0,6.6,z),(3.6,1.2,.18),wd,'x',.03)
    for i in range(16): z=3.5 if i<8 else 5.3; M.box((-7.4+.36*(i%8),6.6,z+.62),(.3,.95,r.uniform(1,1.3)),mat('bk%d'%(i%5),[(.5,.06,.05),(.06,.2,.4),(.1,.32,.14),(.55,.38,.08),(.28,.08,.35)][i%5],.7),'x',.03)
    # the plan on the wall: who gets paid, and the note that explains everything
    M.box((4.6,7.1,5.0),(4.6,.12,3.6),mat('cork',(.5,.3,.14),.95),'x',.04); [M.box((x,7.02,z),(w,.05,h),pa,'x',.01,rot=Matrix.Rotation(a,4,'Y')) for x,z,w,h,a in((3.1,6.0,1.1,.9,.1),(3.3,4.3,1.2,1.0,-.12),(6.1,6.1,1.0,.9,-.08),(6.1,4.2,1.1,1.0,.1),(4.65,5.1,1.7,1.5,.03))]
    txt(M,'KING',(4.65,6.96,5.42),.46,mat('ink',(.012,.012,.016),.5)); txt(M,'10 GOLD',(4.65,6.96,5.0),.36,mat('redink',(.7,.03,.03),.8)); txt(M,'EVERY DAY',(4.65,6.96,4.64),.25,mat('ink',(1,1,1)))
    [M.tube([a,b],.02,mat('redink',(1,1,1)),'x',n=4) for a,b in(((3.1,6.9,6.3),(4.65,6.9,5.7)),((3.3,6.9,4.7),(4.65,6.9,5.7)),((6.1,6.9,6.4),(4.65,6.9,5.7)),((6.1,6.9,4.6),(4.65,6.9,5.7)))]; [M.ball((x,6.9,z),.08,g,'x') for x,z in((3.1,6.3),(3.3,4.7),(6.1,6.4),(6.1,4.6),(4.65,5.7))]
    M.cyl((-3.6,2.0,.7),.7,1.4,mat('jar',(.7,.85,.9),.05),'x',n=18) if 0 else barrel(M,(-4.4,1.6,0),.9); M.cyl((-4.4,1.6,2.15),.42,.9,mat('jarx',(.55,.75,.85),.08),'x',n=18); M.box((-4.4,1.16,2.15),(.62,.05,.4),pa,'x',.01); txt(M,'LUNCH',(-4.4,1.12,2.15),.2,mat('ink',(1,1,1)))
    i0=len(M.v); M.box((0,0,.7),(3.2,6,.5),dk,'x',.06); M.box((0,0,1.15),(3,5.8,.5),mat('trim',(.98,.93,.82),.6),'x',.15); M.box((0,-.8,1.35),(3.1,4.2,.4),mat('quilt',(.12,.2,.42),.95),'x',.14); [M.box((-1+i,-2.4+1.05*j,1.57),(.9,.95,.04),mat('patch%d'%((i+j)%3),[(.6,.12,.1),(.15,.3,.55),(.75,.55,.15)][(i+j)%3],.95),'x',.02) for i in range(3) for j in range(4)]; M.ball((0,2.2,1.55),.9,linen_(),'x',(1.2,.7,.4)); xf(M,i0,(6.4,2.6,0),0)
    M.tube([(-8,-1,6.6),(-3.6,-1,5.8),(0,-1,8.3)],.03,k,'x',n=4) if 0 else None; M.cyl((-5.2,3.0,8.2),.03,2,k,'x',n=5); M.cyl((-5.2,3.0,7.1),.5,.5,k,'x',r2=.15,n=12); M.ball((-5.2,3.0,6.85),.2,ENV['lamp'],'x')
    put(M,'Attic','attic')
linen_=lambda:mat('linen',(.86,.8,.68),.85)

def ruins():
    r=random.Random(77); st=mat('slate',(.2,.19,.25),.8); s2=mat('slate2',(.13,.12,.17),.85); k=iron(); rn=mat('rune',(.42,.05,1),.4,emit=2); cy=mat('crystal',(.3,.04,.8),.12,emit=.45)
    M=Mesh(); M.add([(-190,-190,-.3),(190,-190,-.3),(190,190,-.3),(-190,190,-.3)],[[0,1,2,3]],mat('ash',(.12,.11,.15),.95),'x'); M.cyl((0,0,-.35),25,.3,s2,'x',n=48)
    C_=[(.24,.23,.3),(.18,.17,.23),(.29,.27,.34)]; pave(M,6.6,24,C_,4,'sl',2.2,.3); put(M,'RuGround','ruins')
    for i in range(12):   # the keystone: twelve heavy wedges that tilt and grind when he shakes
        M=Mesh(); a0,a1=2*pi*i/12+.012,2*pi*(i+1)/12-.012; am=(a0+a1)/2; pts=[(cos(a)*R,sin(a)*R) for R,aa in((.0,[am]),(6.35,[a0,(a0+am)/2,am,(am+a1)/2,a1])) for a in aa]; c=V((cos(am)*3.6,sin(am)*3.6,0)); n=len(pts)
        M.add([(x-c.x,y-c.y,.1) for x,y in pts]+[(x-c.x,y-c.y,-.7) for x,y in pts],[list(range(n)),list(range(n,2*n))[::-1]]+[[j,j+n,(j+1)%n+n,(j+1)%n] for j in range(n)],st if i%2 else mat('sl0',(1,1,1)),'x')
        M.box((cos(am)*1.6,sin(am)*1.6,.11),(.9,.12,.05),rn,'x',0,rot=RZ(am)); o=put(M,'Plate%d'%i,'ruins'); o.location=AT['ruins']+c; o['c']=tuple(o.location); PLATES.append(o)
    M=Mesh(); ENV['under']=mat('under',(.6,.12,1),.6,emit=3); M.cyl((0,0,-.2),6.4,.1,ENV['under'],'x',n=40); put(M,'KeyGlow','ruins')   # light that leaks between the wedges
    M=Mesh()
    for i in range(11):   # broken colonnade, chained to the middle
        a=.55+i*(2*pi-1.1)/10+-pi/2; x,y=cos(a)*17,sin(a)*17; h=r.choice((5,8,11,13,15)); M.box((x,y,.6),(3.4,3.4,1.4),st,'x',.15,rot=RZ(a));
        for z in range(int(h/1.6)): M.cyl((x+r.uniform(-.08,.08),y+r.uniform(-.08,.08),2+z*1.6),1.2,1.5,st if z%2 else s2,'x',n=12)
        M.cyl((x,y,1.5+h),1.25,.9,s2,'x',r2=r.uniform(.3,.9),n=7); M.box((x-cos(a)*1.22,y-sin(a)*1.22,3.6),(.12,.35,2.2),rn,'x',0,rot=RZ(a))
        P0=V((x,y,min(h,8)));P1=V((cos(a)*7,sin(a)*7,.5))
        if i%2==0:
            for q in range(26): p=P0.lerp(P1,q/25)-V((0,0,1.6*sin(pi*q/25))); M.box(p,(.62,.16,.34) if q%2 else (.62,.34,.16),k,'x',.05,rot=RZ(a)@Matrix.Rotation(.45,4,'Y'))
    # giant broken ring gate behind him
    for i in range(22):
        a=-.5+i*(pi+1)/21
        if i in(14,15): continue
        d=.0 if i<16 else .8; p=(cos(a)*11,21+r.uniform(-.2,.2),9.5+sin(a)*11+d); M.box(p,(2.9,3,1.75),st if i%2 else s2,'x',.16,rot=Matrix.Rotation(-a,4,'Y')); M.box((p[0],p[1]-1.55,p[2]),(1.1,.1,.32),rn,'x',0,rot=Matrix.Rotation(-a,4,'Y'))
    for i in range(6): M.box((0,14.6+i*.9,.25+i*.35),(12-i*.7,1,.7),s2,'x',.08)
    for i in range(26):   # crystals
        a=r.uniform(0,6.28); R=r.uniform(12.5,23)
        if -2.3<a-(2*pi if a>pi else 0)<-.85: continue
        c=V((cos(a)*R,sin(a)*R,0))
        for j in range(4): d=V((r.uniform(-.5,.5),r.uniform(-.5,.5),1)).normalized()*r.uniform(1.2,3.6); q=V((r.uniform(-.7,.7),r.uniform(-.7,.7),0)); M.tube([c+q,c+q+d*.75,c+q+d],[.34,.4,.01],cy,'x',n=6,smooth=False)
    for p,s in(((-20,12),1.3),((20,9),1.5),((-22,-4),1.1),((23,-7),1.2),((-14,24),1.6)):   # dead trees
        i0=len(M.v); b=mat('deadbark',(.09,.07,.09),.95); M.tube([(0,0,0),(.3,0,3),(-.2,.2,6),(.4,0,9)],[.8,.55,.4,.1],b,'x',n=8)
        for j in range(9): a=j*2.4; z=3+j*.62; M.tube([(0,0,z),(cos(a)*1.6,sin(a)*1.6,z+1),(cos(a)*2.6,sin(a)*2.4,z+.7+r.random()),(cos(a+.3)*3.6,sin(a+.3)*3.4,z+2)],[.24,.16,.1,.01],b,'x',n=5)
        for v in range(i0,len(M.v)): M.v[v]=M.v[v]*s
        xf(M,i0,(*p,0),r.random()*6)
    for i in range(60): a,R=r.uniform(0,6.28),r.uniform(8,27); s=r.uniform(.2,1.1); M.box((cos(a)*R,sin(a)*R,s*.2),(s*1.4,s,s*.8),st if i%2 else s2,'x',.1*s,rot=RZ(a*5)@Matrix.Rotation(r.uniform(-.4,.4),4,'X'))
    put(M,'RuStones','ruins')
    M=Mesh()
    for i in range(16): a=i*2.4; R=9+i*.8; M.ball((cos(a)*R,sin(a)*R+4,9+(i%5)*2.4),1,st,'x',(r.uniform(.6,1.8),r.uniform(.6,1.5),r.uniform(.4,1))) if 0 else M.box((cos(a)*R,sin(a)*R+4,9+(i%5)*2.4),(r.uniform(.8,2.6),r.uniform(.8,2),r.uniform(.6,1.4)),st,'x',.2,rot=RZ(a)@Matrix.Rotation(a,4,'X'))
    o=put(M,'RuFloating','ruins'); ENV['floating']=o

def background():
    r=random.Random(8); M=Mesh()
    for i in range(34):   # rolling hills with toy pines, then blue peaks
        a=2*pi*i/34+r.uniform(-.05,.05); R=r.uniform(125,150); h=r.uniform(16,30); c=V((sin(a)*R,cos(a)*R,-4)); M.ball(c,1,mat('hill%d'%(i%3),[(.26,.52,.14),(.34,.6,.18),(.2,.45,.16)][i%3],.95),'x',(r.uniform(26,40),22,h))
        for j in range(5): q=c+V((r.uniform(-16,16)*cos(a),r.uniform(-16,16)*-sin(a),0))-V((sin(a),cos(a),0))*14; z=h*.55+r.uniform(-3,2); [M.cyl((q.x,q.y,z+k*2.1),2.6-k*.7,3,mat('pine',(.1,.32,.14),.95),'x',r2=.05,n=7) for k in range(3)]
    for R,h,c,n in((215,75,(.38,.5,.72),46),(185,44,(.3,.46,.52),40)):
        vs=[]; [vs.extend([(sin(2*pi*i/n)*R,cos(2*pi*i/n)*R,-1),(sin(2*pi*i/n)*(R+20),cos(2*pi*i/n)*(R+20),h*r.uniform(.4,1)*(1 if i%2 else .55))]) for i in range(n)]
        M.add(vs,[[2*i,2*((i+1)%n),2*((i+1)%n)+1,2*i+1] for i in range(n)],mat('peak%d'%R,c,1),'x')
    for a in(-.5,.62,2.6):   # windmills
        c=V((sin(a)*118,cos(a)*118,20)); M.cyl(c+V((0,0,5)),2.6,12,mat('trim',(.98,.93,.82),.6),'x',r2=1.7,n=10); M.cyl(c+V((0,0,12.4)),2.3,3,mat('redroof',(.62,.14,.08),.7),'x',r2=.1,n=10); [M.box(c+V((sin(b)*4.4,-2.8,11+cos(b)*4.4)),(1.3,.2,8),mat('trim',(.98,.93,.82),.6),'x',.03,rot=Matrix.Rotation(b,4,'Y')) for b in(.4,.4+pi/2,.4+pi,.4+3*pi/2)]
    BG.append(static(M,'Hills')); M=Mesh(); cm=ENV['cloud']=mat('cloudm',(.95,.95,1),1,emit=.35)
    for a,e,q in((-.62,.34,1.15),(-.2,.55,.9),(.45,.32,1.25),(.95,.5,1),(-1.25,.42,1.2),(2.2,.45,1.2),(3.2,.4,1.3),(4.2,.5,1),(.1,.8,.9),(-.95,.75,1)):
        c=V((sin(a)*cos(e),cos(a)*cos(e),sin(e)))*270; u=V((cos(a),-sin(a),0))
        for i in range(12): t=(i-5.5)/5.5; M.ball(c+u*t*32*q+V((0,0,r.uniform(-1,6)*(1-t*t)*q)),(4+10*(1-t*t)*r.uniform(.6,1.1))*q,cm,'x',(1.15,1,.62))
    BG.append(static(M,'Clouds')); [setattr(o,'visible_shadow',False) for o in BG]
    M=Mesh(); r=random.Random(12)
    for i in range(300): a,e=r.uniform(0,6.28),r.uniform(.2,1.4); d=V((sin(a)*cos(e),cos(a)*cos(e),sin(e)))*480; q=r.uniform(.4,1); M.add([d+V(o)*q for o in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))],[[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]],ENV['star'],'x')
    M.ball((60,430,190),24,ENV['moon'],'x'); o=static(M,'NightSky'); o.visible_shadow=False; BG.append(o)

def build():
    ENV['win']=mat('win',(1,.72,.38),.25,emit=1.4); ENV['lamp']=mat('lampglow',(1,.75,.4),.4,emit=4); ENV['moon']=mat('moonm',(.75,.6,1),.9,emit=1); ENV['star']=mat('starm',(.9,.93,1),.5,emit=2); ENV['crater']=mat('craterm',(.8,.66,.5),.9,emit=.8)
    background(); square(); gate(); bakery(); yard(); harbour(); vault(); attic(); ruins()
