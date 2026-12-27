"""Clockhaven: a crooked old town of tiled roofs, blossom and brass on a floating island, wound up by one enormous clock. Everything that moves is its own object (hands, gears, pendulum, sails, ships, islets).
SET: groups shown per place. The town itself is 'plaza'; 'legend' is the dark hall of the old story, 'mirror' the water of the fountain seen face on."""
import bpy, math, random
from chars import Mesh, mat, V, Matrix
from town import ENV, static, xf
SET={}; HOUSES=[]; MOVE={}; BG=[]
sin,cos,pi=math.sin,math.cos,math.pi
RX=lambda a:Matrix.Rotation(a,4,'X'); RY=lambda a:Matrix.Rotation(a,4,'Y'); RZ=lambda a:Matrix.Rotation(a,4,'Z')
_C=[(sx,sy,sz) for sx in(-1,1) for sy in(-1,1) for sz in(-1,1)]
def bx(M,c,d,m,rot=None,b=.05):   # chamfered block, 26 faces: a tenth of the weight of Mesh.box
    h=V(d)/2; b=min(b,min(h)*.6); vs=[]
    for s in _C:
        for k in range(3): p=[s[i]*(h[i]-(0 if i==k else b)) for i in range(3)]; vs.append(V(p))
    ix=lambda s,k:_C.index(s)*3+k; fs=[]
    for k in range(3):
        i,j=[q for q in range(3) if q!=k]
        for s in(-1,1):
            q=[]
            for a,e in((-1,-1),(1,-1),(1,1),(-1,1)): t=[0,0,0]; t[k]=s; t[i]=a; t[j]=e; q.append(ix(tuple(t),k))
            fs.append(q if (s>0)==(k!=1) else q[::-1])
        for a in(-1,1):
            for e in(-1,1):
                t1=[0,0,0]; t2=[0,0,0]; t1[k],t2[k]=-1,1; t1[i]=t2[i]=a; t1[j]=t2[j]=e; f=[ix(tuple(t1),i),ix(tuple(t2),i),ix(tuple(t2),j),ix(tuple(t1),j)]; n=(vs[f[1]]-vs[f[0]]).cross(vs[f[2]]-vs[f[0]]); o=V((0,0,0)); o[i],o[j]=a,e; fs.append(f if n.dot(o)>0 else f[::-1])
    for s in _C: f=[ix(s,0),ix(s,1),ix(s,2)]; fs.append(f if s[0]*s[1]*s[2]>0 else f[::-1])
    R=Matrix.Translation(c)@(rot or Matrix()); return M.add([R@v for v in vs],fs,m,'x')
gold=lambda:mat('gold',(1,.62,.12),.25,metal=.9); brass=lambda:mat('brass',(.86,.46,.16),.28,metal=.9); iron=lambda:mat('iron',(.04,.04,.05),.4,metal=.6); timber=lambda:mat('timber2',(.3,.17,.08),.85); stone=lambda:mat('isle_stone',(.50,.47,.50),.9); pale=lambda:mat('isle_pale',(.80,.76,.70),.85); crys=lambda:mat('crystal',(.2,.85,1),.2,emit=2.2)
def put(M,name,at='plaza',loc=(0,0,0),mesh=None):
    if mesh: o=bpy.data.objects.new(name,mesh); bpy.context.scene.collection.objects.link(o)
    else: o=static(M,name)
    o.location=loc; SET.setdefault(at,[]).append(o); return o
def gear(M,c,r,m,n=16,t=.5,ax='Y'):
    R={'Y':Matrix(),'X':RZ(pi/2),'Z':RX(pi/2)}[ax]; i0=len(M.v); N=n*4; vs=[]
    for y in(-t/2,t/2):
        for q in(.62,1): vs+=[(sin(2*pi*i/N)*r*(q if q<1 or i%4 in(0,1) else .86),y,cos(2*pi*i/N)*r*(q if q<1 or i%4 in(0,1) else .86)) for i in range(N)]
    fs=[]
    for i in range(N): j=(i+1)%N; fs+=[[i,N+i,N+j,j],[2*N+j,3*N+j,3*N+i,2*N+i],[N+i,3*N+i,3*N+j,N+j],[2*N+i,i,j,2*N+j]]
    M.add(vs,fs,m,'x'); [bx(M,V((sin(a),0,cos(a)))*r*.36,(r*.13,t*.7,r*.62),m,RY(a)) for a in[i*pi/3 for i in range(6)]]; M.cyl((0,0,0),r*.18,t*1.4,iron(),'x',axis='Y',n=12)
    for i in range(i0,len(M.v)): M.v[i]=V(c)+R.to_3x3()@M.v[i]

# ---- craft: turned stone, tiles laid one by one, arches, leaves
WALL=[(.93,.86,.74),(.52,.72,.70),(.90,.62,.46),(.84,.80,.88),(.95,.78,.50),(.62,.68,.82)]; ROOF=[(.10,.17,.38),(.05,.30,.34),(.42,.10,.16),(.24,.13,.36),(.14,.26,.24)]
wood=lambda:mat('frame3',(.30,.17,.09),.7)
def rf(k): c=ROOF[k%5]; return [mat('hr%d_%d'%(k%5,i),tuple(min(1,x*q+.012*i) for x in c),.62) for i,q in enumerate((1,1.35,.72))]
def lathe(M,c,prof,m,n=28,sm=True):   # prof: (radius, height) from bottom to top
    k=len(prof); return M.add([(c[0]+cos(2*pi*i/n)*q,c[1]+sin(2*pi*i/n)*q,c[2]+z) for q,z in prof for i in range(n)],[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(k-1) for i in range(n)],m,'x',sm)
def tiles(M,A,B,C,D,rows,ms,r,w=.72):   # shingles on a slope. A,B: eaves left to right seen from outside, C,D: ridge above B,A
    A,B,C,D=map(V,(A,B,C,D)); up=((D+C)/2-(A+B)/2); H=up.length/rows; n=(B-A).cross(up).normalized(); M.add([A-n*.08,B-n*.08,C-n*.08,D-n*.08],[[0,1,2,3]] if (C-D).length>.01 else [[0,1,2]],ms[0],'x')
    for j in range(rows):
        q0=j/rows; L=A.lerp(D,q0); R=B.lerp(C,q0); L1=A.lerp(D,min(1,(j+1.35)/rows)); R1=B.lerp(C,min(1,(j+1.35)/rows)); c=max(1,round((R-L).length/w)); o=.5*(j%2)
        for i in range(-1 if o else 0,c):
            f0=max(0,(i+o)/c); f1=min(1,(i+1+o)/c)
            if f1-f0<.02: continue
            g=.03; a,b_=L.lerp(R,f0+g/c),L.lerp(R,f1-g/c); d,e=L1.lerp(R1,f0+g/c),L1.lerp(R1,f1-g/c); u=(d-a); l=.10+r.uniform(0,.06); x=[a+u*.22+n*l,a+(b_-a)*.22+u*.04+n*l,a+(b_-a)*.78+u*.04+n*l,b_+u*.22+n*l,e+n*.03,d+n*.03]; y=[q-n*.10 for q in x[:4]]
            M.add(x+y,[[0,1,2,3,4,5],[6,7,1,0],[7,8,2,1],[8,9,3,2]],ms[r.choice((0,0,1,2))],'x')
def spire(M,c,R,H,k,r,n=8,rows=9,fin=None,sq=False,flare=.22):   # tiled cone, eaves kicked out; sq: four-sided
    n=4 if sq else n; off=pi/4 if sq else 0; P=lambda a,q,z:(c[0]+cos(a)*q,c[1]+sin(a)*q,c[2]+z); ms=rf(k)
    for i in range(n):
        a,b_=off+2*pi*i/n,off+2*pi*(i+1)/n; tiles(M,P(a,R*(1+flare),0),P(b_,R*(1+flare),0),P(b_,R*.78,H*.20),P(a,R*.78,H*.20),2,ms,r); tiles(M,P(a,R*.80,H*.19),P(b_,R*.80,H*.19),P(b_,.05,H),P(a,.05,H),rows,ms,r)
        if n<=8: M.tube([P(a,R*(1+flare)+.05,.0),P(a,R*.80,H*.20+.05),P(a,.06,H+.05)],[.16,.14,.07],fin or brass(),'x',n=6)
    if fin: lathe(M,(c[0],c[1],c[2]+H-.25),[(.30,0),(.42,.2),(.16,.45),(.34,.8),(.12,1.15),(.07,1.7),(.0,2.6)],fin,12)
def leafcloud(M,c,R,n,cs,tag,r,q=.30,sc=(1,1,.8)):   # foliage: small bent leaves on a ball
    ms=[mat('%s%d'%(tag,i),x,.75) for i,x in enumerate(cs)]; M.ball(c,R*.84,mat('%s_in'%tag,tuple(x*.55 for x in cs[-1]),.95),'x',sc); c=V(c)
    for i in range(n): d=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))); d.normalize(); p_=c+V((d.x*sc[0],d.y*sc[1],d.z*sc[2]))*R*r.uniform(.80,1.08); t=d.cross(V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)))).normalized(); u=(d.cross(t)*.8+d*.55).normalized(); z=q*r.uniform(.7,1.4); M.add([p_-t*z*.5,p_+u*z*.8-t*z*.42+d*.06,p_+u*z*1.35,p_+u*z*.8+t*z*.42+d*.06,p_+t*z*.5],[[0,4,3,1],[1,3,2]],ms[i%len(ms)],'x')
GREEN=((.20,.46,.12),(.30,.56,.16),(.12,.32,.10)); BLOOM=[(.86,.16,.22),(.98,.76,.18),(.80,.38,.80),(.98,.95,.92),(.35,.45,.95)]
def flowers(M,c,w,d,n,r,z=.0):   # a box or bed in bloom
    g=mat('leafg',GREEN[0],.85)
    for i in range(n): p_=V(c)+V((r.uniform(-w,w)/2,r.uniform(-d,d)/2,z)); h=r.uniform(.18,.42); a=r.uniform(0,6); M.add([p_+V((cos(a)*.10,sin(a)*.10,0)),p_-V((cos(a)*.10,sin(a)*.10,0)),p_+V((sin(a)*.16,cos(a)*.16,h))],[[0,1,2]],g,'x'); lathe(M,p_+V((0,0,h)),[(q*cos(e),q*sin(e)*.7) for q in(r.uniform(.11,.17),) for e in(-1.57,-.6,.3,1.0,1.57)],mat('bloom%d'%(i%5),BLOOM[i%5],.7),7) if i%2 else M.add([p_+V((cos(a+q*1.257)*.17,sin(a+q*1.257)*.17,h+.02*(q%2))) for q in range(5)],[[0,1,2,3,4]],mat('bloom%d'%(i%5),BLOOM[i%5],.7),'x')
def arch(M,x,y,z,w,h,m,t=.0,seg=8): return M.add([(x-w/2,y,z),(x+w/2,y,z)]+[(x+cos(pi*i/seg)*w/2,y,z+h-w/2+sin(pi*i/seg)*w/2) for i in range(seg+1)],[list(range(seg+3))],m,'x')
def window(M,c,w,h,s=1,r=None,shut=None):   # arched, leaded, shuttered, on a wall facing -Y. c: middle
    x,y,z=c; fr=wood(); z0=z-h/2; pts=[(x-w/2-.10,y-.14,z0)]+[(x-cos(pi*i/10)*(w/2+.10),y-.14,z0+h-w/2+sin(pi*i/10)*(w/2+.10)) for i in range(11)]+[(x+w/2+.10,y-.14,z0)]; M.tube(pts,.13,fr,'x',n=6); arch(M,x,y-.08,z0,w,h,ENV['win']); bx(M,(x,y-.12,z),(.09,.07,h),fr,b=0); [bx(M,(x,y-.12,z0+h*q),(w,.07,.07),fr,b=0) for q in(.33,.64)]; bx(M,(x,y-.26,z0-.10),(w+.7,.55,.16),fr)
    if shut:
        for q in(-1,1): bx(M,(x+q*(w*.5+.42),y-.13,z-.10),(.56,.12,h*.90),shut,RZ(q*.25),.03); [bx(M,(x+q*(w*.5+.42),y-.20,z-.10+j*h*.2),(.44,.08,.10),shut,RZ(q*.25),0) for j in(-1.6,-.8,0,.8,1.6)]
    if r: bx(M,(x,y-.46,z0-.26),(w+.5,.50,.42),fr,b=.06); flowers(M,(x,y-.48,z0-.06),w+.3,.4,11,r)
def ivy(M,x,y,z0,h,w,r,n=70):
    ms=[mat('ivy%d'%i,c,.8) for i,c in enumerate(((.10,.30,.08),(.18,.42,.12),(.32,.46,.14)))]
    for i in range(n): q=r.random()**1.4; px=x+r.gauss(0,.33)*w*(1.15-q); pz=z0+q*h; z=r.uniform(.16,.34); a=r.uniform(-.7,.7); M.add([(px+cos(a+t)*z*k,y-.05-r.uniform(0,.16),pz+sin(a+t)*z*k) for t,k in((-1.57,1),(-.5,.7),(.3,.9),(1.57,.6),(2.84,.9),(3.64,.7))],[[0,1,2,3,4,5]],ms[i%3],'x')
def barrel(M,c,s=1,r=None): lathe(M,c,[(.0,0),(.52*s,0),(.66*s,.45*s),(.68*s,.8*s),(.62*s,1.2*s),(.50*s,1.55*s),(.44*s,1.55*s),(.0,1.48*s)],timber(),16); [lathe(M,c,[(.60*s,(z-.07)*s),(.71*s,(z-.05)*s),(.71*s,(z+.05)*s),(.60*s,(z+.07)*s)],iron(),16) for z in(.30,1.25)]
def pot(M,c,r,s=1,top='bush'): lathe(M,c,[(.0,0),(.34*s,0),(.52*s,.5*s),(.56*s,.85*s),(.66*s,.9*s),(.64*s,1.0*s),(.5*s,.98*s)],mat('terra',(.72,.32,.18),.8),16); leafcloud(M,(c[0],c[1],c[2]+1.55*s),.78*s,60,GREEN,'bush',r,.26*s); flowers(M,(c[0],c[1],c[2]+1.75*s),1.0*s,1.0*s,8,r,.25)
SIGN=['clock','boot','bread','key','potion','fish']
def sign(M,k,c):   # wrought iron and a painted shape
    x,y,z=c; g=gold(); f=iron(); M.tube([(x,y,z),(x,y-.9,z+.12),(x,y-1.7,z)],.06,f,'x',n=6); M.tube([(x,y,z-.8),(x,y-.5,z-.7),(x,y-.9,z-.2),(x,y-.8,z+.05)],.045,f,'x',n=5); [M.tube([(x,y-1.0-.6*i,z),(x,y-1.0-.6*i,z-.35)],.025,f,'x',n=4) for i in(0,1)]; q=(x,y-1.3,z-.95)
    if k==0: M.cyl(q,.62,.14,g,'x',axis='X',n=24); M.cyl(q,.50,.18,pale(),'x',axis='X',n=24); [bx(M,V(q)+V((0,sin(a)*.18,cos(a)*.18)),(.24,.06,.40),f,RX(-a),0) for a in(.3,2.2)]
    elif k==1: M.tube([V(q)+V(v) for v in((0,.2,.5),(0,.18,-.1),(0,-.05,-.32),(0,-.45,-.36))],[.24,.22,.22,.15],mat('boot',(.45,.20,.08),.5),'x',n=10)
    elif k==2: M.tube([V(q)+V((0,.55*cos(a),.30*sin(a*2))) for a in[i*2*pi/24 for i in range(25)]],.14,mat('crust',(.82,.47,.16),.7),'x',n=8)
    elif k==3: M.tube([V(q)+V((0,.42+.24*cos(a),.24*sin(a))) for a in[i*2*pi/20 for i in range(21)]],.07,g,'x',n=6); M.tube([V(q)+V((0,.18,0)),V(q)+V((0,-.62,0))],.07,g,'x',n=6); [bx(M,V(q)+V((0,-.42-.16*i,-.14)),(.1,.09,.26),g,b=0) for i in(0,1)]
    elif k==4: lathe(M,V(q)-V((0,0,.5)),[(0,0),(.42,.08),(.50,.36),(.34,.62),(.14,.74),(.14,1.0),(.20,1.02)],mat('phial',(.30,.95,.55),.1,emit=1.2),14)
    else: M.ball(q,.30,mat('fishs',(.35,.62,.82),.3,metal=.4),'x',(.45,1.7,.9)); M.add([V(q)+V(v) for v in((0,.42,0),(0,.86,.34),(0,.74,0),(0,.86,-.34))],[[0,1,2],[0,2,3]],mat('fishs',(.35,.62,.82),.3),'x')
def house(k):
    r=random.Random(k*7+1); M=Mesh(); w1=mat('hw%d'%(k%6),WALL[k%6],.9); w2=mat('hw%d'%((k+2)%6),WALL[(k+2)%6],.9); wd=wood(); st=stone(); sh=mat('shut%d'%(k%4),[(.12,.34,.30),(.50,.14,.10),(.16,.22,.46),(.66,.42,.10)][k%4],.7); br=mat('brick',(.52,.24,.16),.9); z=0; w,d=r.uniform(8,9.6),8
    bx(M,(0,0,.6),(w+.7,d+.7,1.2),st,b=.12); [bx(M,(-w/2-.3+(w+.6)*(i+.5)/7,-d/2-.38,.30+.55*j),((w+.6)/7-.07,.16,.48),[st,pale(),st][(i+j*2)%3],b=.05) for i in range(7) for j in(0,1)]; n=2+k%2+(k==4)
    for f in range(n):
        h=5.0 if f==0 else 4.3; W,D=w+(.0,1.3,.2,1.0)[f],d+(.0,1.0,.1,.8)[f]; ox=(0,.35,-.5,.3)[f]*(-1)**k; i0=len(M.v); Y=-D/2
        bx(M,(0,0,h/2),(W,D,h),w1 if f%2==0 else w2,b=.1); [bx(M,(x*W/2,y*D/2,h/2),(.46,.46,h+.02),wd) for x in(-1,1) for y in(-1,1)]; [bx(M,(0,y*(D/2+.05),h-.18),(W+.5,.40,.40),wd) for y in(-1,1)]; [bx(M,(x*(W/2+.05),0,h-.18),(.40,D+.5,.40),wd) for x in(-1,1)]
        for i in range(9): q=(-W/2+.35+(W-.7)*i/8); bx(M,(q,Y-.30,h-.18),(.26,.5,.24),wd,b=.04)   # joist ends
        for _ in range(3): bx_=r.uniform(-W*.42,W*.42); bz=r.uniform(.6,h-1.0); [bx(M,(bx_+.42*(i%3)+.2*((i//3)%2)-.4,Y-.01,bz+.21*(i//3)),(.38,.10,.17),br,b=.02) for i in range(r.randrange(4,9))]   # plaster gone, brick shows
        if f==0:
            c=mat('door%d'%(k%3),[(.55,.10,.08),(.06,.30,.36),(.70,.42,.08)][k%3],.6); arch(M,0,Y-.14,.25,2.0,3.9,c); [bx(M,(-.75+.5*i,Y-.17,2.0),(.05,.05,3.1),wd,b=0) for i in range(4)]; M.tube([(-1.12,Y-.16,.2)]+[(-cos(pi*i/12)*1.12,Y-.16,3.15+sin(pi*i/12)*1.12) for i in range(13)]+[(1.12,Y-.16,.2)],.20,st,'x',n=7); [bx(M,(-.3,Y-.20,zz),(1.2,.06,.16),iron(),b=.02) for zz in(1.1,2.7)]; M.ball((.65,Y-.30,2.0),.13,brass(),'x'); [lathe(M,(0,Y-.7-.5*i,0),[(2.0+.5*i,0),(2.0+.5*i,.42-.16*i),(0,.42-.16*i)],st,20) for i in(0,1)]
            for x in(-W*.34,W*.34): window(M,(x,Y,2.9),1.5,2.1,r=r,shut=None)
            q=mat('awn%d'%(k%3),[(.85,.25,.12),(.95,.72,.16),(.10,.50,.55)][k%3],.8)
            for i in range(9): x=-2.0+.5*i; m_=q if i%2 else pale(); A=[(x+(j%2)*.5,Y-.10-1.9*(j//2)/5,5.0-.85*(j//2/5)**1.6) for j in range(12)]; M.add(A,[[j*2,j*2+1,j*2+3,j*2+2] for j in range(5)],m_,'x',True); M.add([(x,A[-1][1],A[-1][2]),(x+.5,A[-1][1],A[-1][2])]+[(x+.25+cos(pi*j/6)*.25,A[-1][1]-.01,A[-1][2]-.18-sin(pi*j/6)*.22) for j in range(7)],[list(range(9))],m_,'x')
            barrel(M,(-W*.5+.2,Y-1.2,0),.95); pot(M,(W*.5-.3,Y-1.2,0),r,.9); k%2 and barrel(M,(-W*.5+1.4,Y-1.4,0),.7); sign(M,k,(W/2-.1,Y-.1,4.7))
        else:
            for x in((-W*.28,W*.28) if (k+f)%2 else (-W*.33,0,W*.33)): window(M,(x,Y,2.1),1.35,2.3,r=r,shut=sh if (k+f)%2 else None)
            for x in((-W*.5+.25,-W*.5+1.5),(W*.5-.25,W*.5-1.5)):   # curved braces
                M.tube([(x[0],Y-.07,.3),(x[0]*.6+x[1]*.4,Y-.09,1.4),(x[1],Y-.07,h-.4)] if f%2 else [(x[1],Y-.07,.3),(x[0]*.55+x[1]*.45,Y-.09,2.0),(x[0],Y-.07,h-.4)],.15,wd,'x',n=6)
            if (k+f)%2:
                bx(M,(0,Y-.95,.12),(3.8,2.0,.24),wd); [lathe(M,(-1.7+.485*i,Y-1.82,.24),[(.05,0),(.11,.12),(.05,.3),(.10,.55),(.05,.85),(.09,1.0)],pale(),8) for i in range(8)]; M.tube([(-1.8,Y-.1,1.28),(-1.8,Y-1.82,1.28),(1.8,Y-1.82,1.28),(1.8,Y-.1,1.28)],.10,wd,'x',n=6); arch(M,0,Y-.09,.24,1.5,3.1,ENV['win']); M.tube([(-.82,Y-.12,.24)]+[(-cos(pi*i/10)*.82,Y-.12,2.55+sin(pi*i/10)*.82) for i in range(11)]+[(.82,Y-.12,.24)],.13,wd,'x',n=6); flowers(M,(0,Y-1.82,1.25),3.4,.35,16,r); [M.tube([(x,Y-.05,-1.1),(x,Y-.6,-.5),(x,Y-1.6,0)],.13,wd,'x',n=6) for x in(-1.4,1.4)]
            for sx in(-1,1): bx(M,(sx*(W/2+.06),0,2.1),(.3,1.6,2.0),wd); bx(M,(sx*(W/2+.14),0,2.1),(.3,1.2,1.6),ENV['win'],b=.02)
        for x in(-W*.28,W*.28): bx(M,(x,D/2+.10,2.6),(1.9,.26,2.5),wd); bx(M,(x,D/2+.20,2.6),(1.4,.2,2.0),ENV['win'],b=.02); bx(M,(x,D/2+.28,2.6),(.1,.14,2.0),wd,b=0); bx(M,(x,D/2+.40,1.3),(2.3,.6,.2),wd)
        for i in range(i0,len(M.v)): M.v[i]+=V((ox,0,z))
        z+=h
    if k%3!=1: ivy(M,-w*.44,-d/2-.12,.2,z*.72,1.7,r,120)
    ox=(0,.35,-.5,.3)[n-1]*(-1)**k; i0=len(M.v); W,D=w+1.7,d+1.6; g=gold() if k%2 else brass()
    if k==3:   # the observatory: a ribbed dome
        lathe(M,(0,0,z),[(4.2,0),(4.3,.4),(3.7,.6),(3.6,4.2),(4.3,4.4),(4.4,4.8)],w1,32); [(arch(M,3.68*sin(a),-3.68*cos(a),z+1.2,.01,.01,wd),bx(M,(3.6*sin(a),-3.6*cos(a),z+2.4),(1.2,.3,2.3),ENV['win'],RZ(a),.05),M.tube([(3.75*sin(a)+cos(a)*.7*q,-3.75*cos(a)+sin(a)*.7*q,z+zz) for q,zz in((-1,1.1),(-1,3.2),(-.6,3.75),(0,3.95),(.6,3.75),(1,3.2),(1,1.1))],.12,wd,'x',n=6)) for a in[i*pi/4 for i in range(8)]]
        lathe(M,(0,0,z+4.8),[(4.1*cos(i*pi/22)**.8+.02,4.0*sin(i*pi/22)*1.12) for i in range(12)],rf(k)[0],40); [M.tube([(sin(a)*(4.16*cos(q)**.8+.02),-cos(a)*(4.16*cos(q)**.8+.02),z+4.8+4.52*sin(q)) for q in[i*pi/22 for i in range(12)]],.09,g,'x',n=6) for a in[i*pi/6 for i in range(12)]]; lathe(M,(0,0,z+9.1),[(.8,0),(.9,.3),(.35,.7),(.5,1.1),(.1,1.6),(.0,3.2)],g,16)
    else:
        e=1.05 if k%2 else 1.0; H=(6.4,5.4,7.2,0,6.0,6.8)[k]; ms=rf(k); y0,y1=-D/2-.3,D/2+.3   # gable to the street, or ridge along it
        if k in(0,2,4):
            M.add([(-w/2-.4,-d/2-.25,z),(w/2+.4,-d/2-.25,z),(0,-d/2-.25,z+H*.90),(-w/2-.4,d/2+.25,z),(w/2+.4,d/2+.25,z),(0,d/2+.25,z+H*.90)],[[0,1,2],[4,3,5]],w2,'x')
            tiles(M,(-W/2,y1,z-.7),(-W/2,y0,z-.7),(0,y0,z+H),(0,y1,z+H),10,ms,r); tiles(M,(W/2,y0,z-.7),(W/2,y1,z-.7),(0,y1,z+H),(0,y0,z+H),10,ms,r); [M.tube([(-W/2-.1,y,z-.8),(-W/4,y,z+H*.47),(0,y,z+H+.05),(W/4,y,z+H*.47),(W/2+.1,y,z-.8)],.22,wd,'x',n=6) for y in(y0+.1,y1-.1)]; [M.ball((0,y0+(y1-y0)*i/12,z+H+.12),.27,ms[1],'x',(1,1.3,.8)) for i in range(13)]
            yy=-d/2-.32; bx(M,(0,yy,z+.1),(w+.6,.3,.35),wd); bx(M,(0,yy,z+H*.40),(w*.58,.26,.26),wd); [M.tube([(s*w*.40,yy,z+.2),(s*w*.22,yy-.03,z+H*.22),(s*w*.05,yy,z+H*.42)],.13,wd,'x',n=6) for s in(-1,1)]; gear(M,(0,yy-.05,z+H*.60),.95,g,12,.24); window(M,(0,yy+.10,z+1.25),1.3,1.9,r=r)
        else:
            tiles(M,(-W/2,-D/2,z-.5),(W/2,-D/2,z-.5),(W/2-1.6,0,z+H),(-W/2+1.6,0,z+H),10,ms,r); tiles(M,(W/2,D/2,z-.5),(-W/2,D/2,z-.5),(-W/2+1.6,0,z+H),(W/2-1.6,0,z+H),10,ms,r); tiles(M,(W/2,-D/2,z-.5),(W/2,D/2,z-.5),(W/2-1.6,0,z+H),(W/2-1.6,0,z+H),10,ms,r); tiles(M,(-W/2,D/2,z-.5),(-W/2,-D/2,z-.5),(-W/2+1.6,0,z+H),(-W/2+1.6,0,z+H),10,ms,r); [M.ball((-W/2+1.6+(W-3.2)*i/10,0,z+H+.1),.27,ms[1],'x',(1.4,1,.8)) for i in range(11)]
            for x in(-w*.24,w*.24):   # dormers
                yy=-D/2+1.0; bx(M,(x,yy+1.2,z+1.5),(1.8,2.4,2.4),w2,b=.05); window(M,(x,yy,z+1.5),1.05,1.7,r=r); tiles(M,(x-1.35,yy+2.8,z+2.4),(x-1.35,yy-.4,z+2.4),(x,yy-.4,z+4.0),(x,yy+2.8,z+4.0),4,ms,r,.6); tiles(M,(x+1.35,yy-.4,z+2.4),(x+1.35,yy+2.8,z+2.4),(x,yy+2.8,z+4.0),(x,yy-.4,z+4.0),4,ms,r,.6); M.add([(x-1.0,yy-.02,z+2.6),(x+1.0,yy-.02,z+2.6),(x,yy-.02,z+3.8)],[[0,1,2]],w1,'x')
            lathe(M,(0,0,z+H),[(.25,0),(.34,.2),(.12,.5),(.24,.8),(.05,1.2),(.02,2.4)],g,10); M.add([(0,0,z+H+2.0),(.9,0,z+H+2.3),(.9,0,z+H+1.7),(-.7,0,z+H+2.0)],[[0,1,2],[3,0,2]],g,'x')
        cx,cy=w*.30,1.0; bx(M,(cx,cy,z+H*.55),(1.25,1.25,H*.95),br,b=.04); [bx(M,(cx+r.uniform(-.4,.4),cy-.64,z+H*.4+r.uniform(0,H*.55)),(.4,.06,.18),st,b=0) for _ in range(7)]; bx(M,(cx,cy,z+H*1.04),(1.65,1.65,.3),st); [lathe(M,(cx+x,cy,z+H*1.07),[(.26,0),(.20,.7),(.28,.75),(.28,.9),(.16,.9)],mat('terra',(.72,.32,.18),.8),10) for x in(-.32,.32)]
        if k==5: q=(-W/2+.9,-D/2+.9); lathe(M,(q[0],q[1],z-5.2),[(.1,0),(.9,.8),(1.6,1.6),(1.65,6.2),(1.9,6.5)],w1,20); spire(M,(q[0],q[1],z+1.2),1.75,5.6,k,r,10,8,g); [bx(M,(q[0]+sin(a)*1.62,q[1]-cos(a)*1.62,z-1.3),(.75,.14,1.7),ENV['win'],RZ(a),.05) for a in(-1.3,-.4,.5)]
    for i in range(i0,len(M.v)): M.v[i].x+=ox
    lp=(w/2+.1,-d/2-1.5,3.35); M.tube([(w/2-.6,-d/2-.1,3.6),(w/2-.3,-d/2-1.0,4.3),(w/2+.1,-d/2-1.5,4.1)],.06,iron(),'x',n=5); lathe(M,lp,[(.0,-.42),(.22,-.36),(.30,.1),(.26,.36),(.0,.40)],ENV['lamp'],10); lathe(M,(lp[0],lp[1],lp[2]+.36),[(.40,0),(.14,.26),(.04,.46)],iron(),10)
    me=static(M,'House%d'%k); g=me.data; bpy.data.objects.remove(me); g['h']=z; return g
def mill():   # tower with sails
    M=Mesh(); M.cyl((0,0,7),4.2,14,pale(),'x',r2=2.9,n=8); M.cyl((0,0,.6),4.7,1.2,stone(),'x',n=8); M.cyl((0,0,14.4),3.5,.8,brass(),'x',n=8); spire(M,(0,0,14.7),3.3,5.2,2,random.Random(2),10,7,brass()); [bx(M,(0,-3.62 if z<8 else -3.07,z),(1.3,.5,1.9),ENV['win'],b=.05) for z in(4.5,10)]; M.cyl((0,-3.4,14.8),.4,1.6,iron(),'x',axis='Y',n=10)
    o=static(M,'Mill'); g=o.data; bpy.data.objects.remove(o); M=Mesh(); cl=mat('sailc',(.95,.88,.74),.85)
    for i in range(4):
        i0=len(M.v); bx(M,(0,0,3.9),(.24,.2,7.8),timber()); [bx(M,(.75,0,1.6+.95*j),(1.5,.08,.88),cl,b=.01) for j in range(6)]; [bx(M,(.75,-.08,1.15+.95*j),(1.7,.1,.09),timber(),b=0) for j in range(7)]
        for v in range(i0,len(M.v)): M.v[v]=RY(i*pi/2)@M.v[v]
    M.cyl((0,-.1,0),.6,.5,brass(),'x',axis='Y',n=12); o=static(M,'Sails'); s=o.data; bpy.data.objects.remove(o); return g,s

def slab_ring(M,r0,r1,cols,tag,r,w=2.3):
    R=r0
    while R<r1-.6:
        d=min(r.uniform(1.5,2.1),r1-R); n=max(8,int(2*pi*(R+d/2)/w)); q=r.random()*6
        for i in range(n): a=q+2*pi*i/n; k=r.randrange(len(cols)); bx(M,(cos(a)*(R+d/2),sin(a)*(R+d/2),-.05+r.uniform(-.03,.01)),(d-.09,2*pi*(R+d/2)/n-.09,.2),mat('%s%d'%(tag,k),cols[k],.85),RZ(a),.05)
        R+=d
def ltree(M,p,r,s=1,cols=((.98,.62,.72),(1,.80,.84),(.88,.42,.58)),tag='petal'):   # old cherry: a twisted trunk, clouds of petals
    x,y,z=p; bk=mat('bark',(.18,.1,.06),.9); a0=r.uniform(0,6); top=V((x+.3*s*cos(a0),y+.3*s*sin(a0),z+3.6*s)); M.tube([(x,y,z-.2),(x+.25*s*cos(a0+2),y+.25*s*sin(a0+2),z+1.2*s),(x+.1*s,y,z+2.4*s),top],[.78*s,.46*s,.40*s,.32*s],bk,'x',n=9); [M.tube([(x,y,z+.25*s),(x+cos(a)*.7*s,y+sin(a)*.7*s,z+.05),(x+cos(a)*1.3*s,y+sin(a)*1.3*s,z-.15)],[.28*s,.18*s,.05],bk,'x',n=6) for a in(a0,a0+1.9,a0+4.1)]
    for i in range(6):
        a=a0+i*1.05; R=(1.7+.5*(i%2))*s; e=top+V((cos(a)*R,sin(a)*R,(1.5+.6*(i%3))*s)); M.tube([top-V((0,0,.6*s)),top.lerp(e,.55)+V((0,0,-.25*s)),e],[.24*s,.15*s,.06*s],bk,'x',n=6); leafcloud(M,e+V((0,0,.35*s)),r.uniform(1.25,1.6)*s,95,cols,tag,r,.40*s)
    leafcloud(M,top+V((0,0,2.7*s)),1.75*s,130,cols,tag,r,.40*s)
def lantern(M,p):
    x,y,z=p; k=iron(); lathe(M,(x,y,z),[(.62,0),(.62,.18),(.42,.32),(.30,.75),(.16,.95),(.13,3.0),(.20,3.1),(.12,3.3),(.10,6.3),(.18,6.4)],k,14); M.tube([(x,y,z+6.2),(x+.05,y,z+7.0),(x+.6,y,z+7.35),(x+1.1,y,z+7.0),(x+1.1,y,z+6.6)],.08,k,'x',n=6); M.tube([(x,y,z+5.4),(x+.45,y,z+5.7),(x+.55,y,z+6.4),(x+.25,y,z+6.6)],.05,k,'x',n=5); lathe(M,(x+1.1,y,z+5.95),[(0,-.62),(.24,-.52),(.38,.1),(.32,.45),(0,.5)],ENV['lamp'],12); lathe(M,(x+1.1,y,z+6.4),[(.54,0),(.22,.28),(.06,.55)],k,12); [M.tube([(x+1.1+cos(a)*.24,y+sin(a)*.24,z+5.42),(x+1.1+cos(a)*.40,y+sin(a)*.40,z+6.05),(x+1.1+cos(a)*.36,y+sin(a)*.36,z+6.42)],.03,k,'x',n=4) for a in(0,1.57,3.14,4.71)]
def islet(M,R,H,r,top):   # floating rock: green crown, broken cone below
    n=22; k=8; vs=[]
    for j in range(k):
        t=j/(k-1); q=(1-t)**.62
        for i in range(n): a=2*pi*i/n; w=R*q*(1+.16*sin(i*2.3+j*1.7)*(j>0)+.10*r.uniform(-1,1)*(j>0)); vs.append((cos(a)*w,sin(a)*w,-.35-H*t+(.4*r.uniform(-1,1)*R*.06 if 0<j<k-1 else 0)))
    M.add(vs,[[j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n] for j in range(k-1) for i in range(n)],mat('rock3',(.34,.28,.33),.95),'x'); M.cyl((0,0,-.3),R,.5,top,'x',n=44)
    for i in range(n): a=2*pi*(i+.5)/n; bx(M,(cos(a)*R*.97,sin(a)*R*.97,-.7-.3*(i%3)),(R*.13,R*.28,1.1+.6*(i%3)),mat('rock4',(.42,.36,.40),.95),RZ(a),.2)
def fall(M,p,w,h,yaw=0):   # a sheet of falling water, streaks move in the material
    i0=len(M.v); n=10; q=[(-w/2+w*i/6,-.5*sin(min(1,j/3)*pi/2)*1.6,-h*j/n) for j in range(n+1) for i in range(7)]; M.add(q,[[j*7+i,(j+1)*7+i,(j+1)*7+i+1,j*7+i+1] for j in range(n) for i in range(6)],ENV['fallm'],'x',True); xf(M,i0,p,yaw)
def fallmat():
    m=mat('waterfall',(.62,.88,1),.2,emit=.35); nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; K=nt.links.new; tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); no=N('ShaderNodeTexNoise'); cr=N('ShaderNodeValToRGB'); mp.inputs['Scale'].default_value=(1.6,1.6,.16); no.inputs['Scale'].default_value=1.0; no.inputs['Detail'].default_value=2
    cr.color_ramp.elements[0].color=(.10,.42,.66,1); cr.color_ramp.elements[0].position=.38; cr.color_ramp.elements[1].color=(.94,.99,1,1); cr.color_ramp.elements[1].position=.62; K(tc.outputs['Object'],mp.inputs[0]); K(mp.outputs[0],no.inputs['Vector']); K(no.outputs[0],cr.inputs[0]); K(cr.outputs[0],b.inputs['Base Color']); K(cr.outputs[0],b.inputs['Emission Color']); ENV['fallmap']=mp; return m

def tower(M):   # the great clock. dial centre (0,41.6,31)
    w=pale(); s=stone(); b=brass(); g=gold(); y=48; wd=wood()
    for i in range(5): bx(M,(0,y-9-i*1.5,2.2-i*.5),(20+i*2.2,1.6,.9),s,b=.08)
    bx(M,(0,y,1.6),(24,18,3.2),s,b=.2); [bx(M,(q*6.6,y-5.6,11.5),(3.0,3.2,20),w,b=.15) for q in(-1,1)]; bx(M,(0,y+2,11.5),(16,9,20),w,b=.2); bx(M,(0,y-2.8,11),(10.4,.6,18),mat('shaft',(.05,.045,.06),.9),b=0); [bx(M,(q*8.4,y-4.0,11.5),(.9,5.4,20),b,b=.08) for q in(-1,1)]
    bx(M,(0,y-.6,21.8),(19.5,14.6,1.6),b,b=.2); bx(M,(0,y,31),(16.6,12.4,17.4),w,b=.25); [bx(M,(q*8.3,y-6.2,31),(1.5,1.5,17.4),s,b=.1) for q in(-1,1)]; bx(M,(0,y-.4,40.3),(20,15.4,1.5),b,b=.2); bx(M,(0,y,42.6),(14,10.6,3.6),w,b=.2); [bx(M,(x,y-5.4,42.6),(1.7,.4,2.5),ENV['win']) for x in(-4.6,-1.6,1.6,4.6)]
    r=random.Random(11); i0=len(M.v); spire(M,(0,0,0),8.2,17,0,r,sq=True,rows=17,fin=g,flare=.18); [M.v.__setitem__(i,V((M.v[i].x*1.12,M.v[i].y*.90,M.v[i].z))) for i in range(i0,len(M.v))]; xf(M,i0,(0,y,44.2),0)
    for q in(-1,1): i0=len(M.v); bx(M,(0,0,3),(3.4,3.4,7),w,b=.1); bx(M,(0,-1.75,3.4),(1.3,.3,2.6),ENV['win']); bx(M,(0,0,6.8),(4.2,4.2,.6),b); spire(M,(0,0,7.0),2.3,8.6,0,r,8,11,g); xf(M,i0,(q*8.6,y-4.2,40.9),0)
    M.cyl((0,y-6.35,31),7.3,.7,b,'x',axis='Y',n=48); M.cyl((0,y-6.72,31),6.6,.3,ENV['dial'],'x',axis='Y',n=48); M.cyl((0,y-6.90,31),4.0,.08,mat('dial2',(.10,.13,.30),.5),'x',axis='Y',n=40); M.cyl((0,y-6.95,31),3.65,.08,ENV['dial'],'x',axis='Y',n=40)
    for i in range(60): a=i*pi/30; bx(M,(sin(a)*6.15,y-6.92,31+cos(a)*6.15),(.42,.12,1.15) if i%15==0 else (.26,.12,.85) if i%5==0 else (.08,.10,.36),iron(),RY(a),.01)
    [gear(M,(q*6.4,y-6.5,22.9),2.0,g,14,.5) for q in(-1,1)]
    for q in(-1,1):   # stepped buttress, statue under a canopy, pinnacles, long banner
        [bx(M,(q*(10.4+.0),y-4.0,h_/2+3),(1.6-.3*i,5.0-1.1*i,h_),s,b=.12) for i,h_ in enumerate((9,14,18))]; lathe(M,(q*10.4,y-5.2,20.6),[(.9,0),(1.0,.3),(.6,.6),(.5,2.0),(.8,2.2),(.0,5.0)],s,10)
        x=q*6.6; f=y-7.25; lathe(M,(x,f,12.2),[(.9,0),(1.0,.3),(.7,.5)],s,16); lathe(M,(x,f,12.7),[(.72,0),(.60,1.0),(.42,2.0),(.50,2.7),(.30,3.0),(.0,3.05)],pale(),14); M.ball((x,f,16.1),.42,pale(),'x'); [M.tube([(x+e*.3,f+.1,15.3),(x+e*1.0,f+.35,16.6),(x+e*1.25,f+.4,15.4),(x+e*1.0,f+.35,13.6)],[.10,.26,.24,.04],pale(),'x',n=7) for e in(-1,1)]; M.tube([(x,f-.42,15.0),(x,f-.55,13.4)],.07,g,'x',n=5); bx(M,(x,f-.50,14.6),(.55,.08,.08),g,b=0); lathe(M,(x,f+.1,17.3),[(1.1,0),(1.1,.25),(.8,.5),(.0,2.2)],b,12)
        cl=mat('bannerc',(.52,.06,.12),.85); A=[(x-1.15+2.3*i/6,y-7.42-.12*sin(i*1.4+j*.5),10.6-7.4*j/12+(-.7*(1-abs(i-3)/3) if j==12 else 0)) for j in range(13) for i in range(7)]; M.add(A,[[j*7+i,(j+1)*7+i,(j+1)*7+i+1,j*7+i+1] for j in range(12) for i in range(6)],cl,'x',True); M.tube([(x-1.3,y-7.4,10.7),(x+1.3,y-7.4,10.7)],.10,g,'x',n=6); M.tube([(x+cos(a)*.62,y-7.55,8.0+sin(a)*.62) for a in[i*2*pi/20 for i in range(21)]],.07,g,'x',n=5); bx(M,(x,y-7.55,8.2),(.08,.06,.5),g,b=0); bx(M,(x+.16,y-7.55,8.0),(.36,.06,.08),g,b=0)
        [bx(M,(x_,y-6.25,z_),(1.5,.2,.5),b,b=.05) for x_,z_ in((q*7.4,38.6),(q*7.4,23.9))]; M.tube([(q*8.3,y-6.9,24.5),(q*8.3,y-7.1,30),(q*8.3,y-6.9,38.4)],[.32,.26,.32],pale(),'x',n=10)
    for i in range(12): a=i*pi/6; M.ball((sin(a)*7.32,y-6.75,31+cos(a)*7.32),.36,g,'x',(1,.6,1)); M.tube([(sin(a+o)*(7.65+.35*sin(j*pi/6)),y-6.6,31+cos(a+o)*(7.65+.35*sin(j*pi/6))) for j,o in[(j,.07+j*.065) for j in range(7)]],.09,b,'x',n=5)
    for i in range(24): a=(i+.5)*pi/12; M.add([(sin(a)*5.45,y-6.94,31+cos(a)*5.45),(sin(a+.045)*4.75,y-6.94,31+cos(a+.045)*4.75),(sin(a)*4.2,y-6.94,31+cos(a)*4.2),(sin(a-.045)*4.75,y-6.94,31+cos(a-.045)*4.75)],[[0,3,2,1]],g if i%2 else mat('dial2',(.10,.13,.30),.5),'x')
    [M.tube([(sin(a)*4.05,y-6.99,31+cos(a)*4.05) for a in[i*2*pi/48 for i in range(49)]],.09,g,'x',n=6)]; M.tube([(-5.0,y-3.0,3.2),(-5.0,y-3.0,15.0)]+[(-cos(pi*i/14)*5.0,y-3.1,15.0+sin(pi*i/14)*5.0) for i in range(15)]+[(5.0,y-3.0,15.0),(5.0,y-3.0,3.2)],.55,s,'x',n=8); ivy(M,-9.0,y-6.7,3.0,17,3.0,r,260); ivy(M,9.2,y-6.7,3.0,12,2.6,r,190)
def plaza():
    r=random.Random(5); M=Mesh(); gr=mat('grass3',(.26,.50,.16),.95); islet(M,64,58,r,gr); M.cyl((0,0,-.13),31,.12,mat('grout3',(.24,.22,.27),.95),'x',n=64)
    P=[(.70,.63,.58),(.62,.55,.53),(.76,.70,.63),(.57,.52,.55)]; T=[(.18,.27,.44),(.22,.33,.50),(.14,.22,.37)]
    slab_ring(M,1.6,7.0,T,'pt',r,2.0); slab_ring(M,8.0,12.6,P,'pp',r); slab_ring(M,13.4,16.4,T,'pt',r); slab_ring(M,16.4,30.4,P,'pp',r,2.8)
    for R in(7.5,13.0): M.tube([(cos(a)*R,sin(a)*R,.0) for a in[i*2*pi/72 for i in range(73)]],.36,brass(),'x',n=6,flat=.3)
    M.cyl((0,0,.02),1.5,.16,gold(),'x',n=24)
    for i in range(12): a=i*pi/6; bx(M,(sin(a)*10.3,cos(a)*10.3,.09),(.55,2.6,.12) if i%3 else (1.0,3.4,.14),gold() if i%3 else crys(),RZ(-a),.03)   # the square itself is a dial
    for q in(-1,1): [bx(M,(q*r.uniform(.5,3.6),-31.5-i*1.05,-.05),(r.uniform(2.2,3.2),.98,.2),mat('pp%d'%(i%4),(1,1,1)),RZ(r.uniform(-.04,.04))) for i in range(30)]
    put(M,'Island')
    M=Mesh(); tower(M); put(M,'ClockTower')
    H=[house(k) for k in range(6)]; ml,sl=mill(); n=0
    for ring,(R,a0,cnt,sk) in enumerate(((38.5,0,20,.40),(53,.12,26,.30))):
        for i in range(cnt):
            a=a0+2*pi*i/cnt
            if (sin(a)>.86 and ring<2) or (sin(a)<-.93): continue
            o=put(None,'House.%02d'%n,loc=(cos(a)*R,sin(a)*R,(0,2.2)[ring]-.1),mesh=H[(i*5+ring*3)%6]); o.rotation_euler=(0,0,a-pi/2); s=r.uniform(.92,1.12); o.scale=(s,s,s*(1,1.25)[ring]); o['home']=(*o.location,*o.rotation_euler); HOUSES.append(o); n+=1
    M=Mesh()
    for i in range(26): a=.12+2*pi*i/26; sin(a)<.86 and sin(a)>-.93 and bx(M,(cos(a)*53,sin(a)*53,1.0),(12,13.4,2.3),stone(),RZ(a),.2)
    put(M,'Terraces')
    for i,(a,R) in enumerate(((1.02,46),(2.20,47))): o=put(None,'Mill%d'%i,loc=(cos(a)*R,sin(a)*R,0),mesh=ml); o.rotation_euler=(0,0,a-pi/2); d=V((-cos(a),-sin(a),0)); s=put(None,'Sails%d'%i,loc=o.location+d*4.35+V((0,0,14.8)),mesh=sl); s.rotation_euler=(0,0,a-pi/2); MOVE['sail%d'%i]=s; HOUSES.append(o); o['home']=(*o.location,*o.rotation_euler)
    # fountain: two square basins, one floating heart of crystal
    M=Mesh(); F=V((0,17,0)); s=pale(); wt=ENV['water']
    lathe(M,F,[(5.9,0),(5.9,.25),(5.5,.35),(5.35,.6),(5.55,1.2),(5.75,1.45),(5.75,1.65),(5.45,1.75),(5.0,1.72),(4.85,1.5),(4.8,.9)],s,64)
    for a in range(16): b=a*pi/8; M.tube([F+V((cos(b)*5.45,sin(b)*5.45,.35)),F+V((cos(b)*5.62,sin(b)*5.62,.9)),F+V((cos(b)*5.75,sin(b)*5.75,1.4))],[.10,.20,.10],stone() if a%2 else brass(),'x',n=7)
    M.cyl(F+V((0,0,1.02)),4.8,.1,wt,'x',n=32); lathe(M,F,[(1.6,.9),(1.2,1.3),(.75,1.7),(.95,2.2),(.65,2.6),(.9,2.95),(2.2,3.2),(2.65,3.55),(2.7,3.78),(2.45,3.80),(2.35,3.6)],s,40); lathe(M,F,[(2.4,3.70),(0,3.72)],wt,32); lathe(M,F,[(.8,3.6),(.55,4.1),(.75,4.5),(.45,4.75),(.95,5.2),(.6,5.3)],brass(),20)
    for a in range(4):   # leaping fish carry the bowl
        b=a*pi/2+pi/4; q=lambda R,z:F+V((cos(b)*R,sin(b)*R,z)); M.tube([q(3.4,1.0),q(3.3,1.9),q(2.7,2.7),q(2.0,2.9),q(1.6,2.6)],[.14,.38,.46,.36,.20],brass(),'x',n=10); n_=V((-sin(b),cos(b),0)); M.add([q(3.4,1.15),q(3.9,.95)+n_*.6,q(3.7,1.3),q(3.9,.95)-n_*.6],[[0,1,2],[0,2,3]],brass(),'x'); M.add([q(3.2,2.2),q(3.7,2.9),q(2.7,3.05)],[[0,1,2]],brass(),'x')
    for q in range(4): i0=len(M.v); fall(M,(0,-2.55,3.72),2.2,2.65); [M.v.__setitem__(j,RZ(q*pi/2)@M.v[j]+F) for j in range(i0,len(M.v))]
    for a in(.42,.98,2.16,2.72,-.32,3.46,-.86,4.0): C_=(cos(a)*27.6,sin(a)*27.6); ltree(M,(*C_,.5),r,r.uniform(.9,1.12)); lathe(M,(*C_,0),[(2.1,0),(2.1,.2),(1.9,.3),(1.95,.75),(2.1,.85),(2.0,.95),(1.7,.9),(0,.85)],stone(),28); flowers(M,(*C_,.85),2.9,2.9,46,r); [M.add([(C_[0]+x_,C_[1]+y_,.07+.004*(i%5)),(C_[0]+x_+.16,C_[1]+y_+.05,.07),(C_[0]+x_+.10,C_[1]+y_+.20,.09)],[[0,1,2]],mat('petal%d'%(i%3),(1,1,1)),'x') for i in range(70) for x_,y_ in[(r.gauss(0,2.4),r.gauss(0,2.4))]]
    for a in(.15,.70,2.44,3.0,-.58,3.72,-.92,-2.22): lantern(M,(cos(a)*22.5,sin(a)*22.5,0))
    for j,(x,y,a,c) in enumerate(((19.5,6,-1.2,(.10,.45,.75)),(-19.5,8,1.2,(.80,.20,.16)),(19,-9,-2.0,(.92,.62,.12)),(-19,-10,2.0,(.35,.55,.22)))):   # stalls
        barrel(M,(x+3.6*cos(a),y+3.6*sin(a),0),1.0); barrel(M,(x+4.6*cos(a)+.4,y+4.6*sin(a),0),.8); pot(M,(x-3.9*cos(a),y-3.9*sin(a),0),r,1.0); i0=len(M.v); wd=timber(); q=mat('stall%d'%j,c,.8); bx(M,(0,0,1.3),(5.4,2,2.5),wd); bx(M,(0,-.1,2.65),(5.9,2.5,.24),mat('frame3',(.30,.17,.09),.7)); [bx(M,(x_,y_,3.4),(.22,.22,6.6),wd) for x_ in(-2.6,2.6) for y_ in(-1,1)]; [(M.add([(-3.05+.87*i+(j%2)*.87,-2.5+4.6*(j//2)/6,6.35+.95*sin(pi*(j//2)/6*.62+.35)) for j in range(14)],[[j*2,j*2+1,j*2+3,j*2+2] for j in range(6)],q if i%2 else pale(),'x',True),M.add([(-3.05+.87*i,-2.5,6.68),(-2.18+.87*i,-2.5,6.68)]+[(-2.615+.87*i+cos(pi*e/6)*.435,-2.52,6.40-sin(pi*e/6)*.38) for e in range(7)],[list(range(9))],q if i%2 else pale(),'x')) for i in range(7)]; [lathe(M,(x_,-1.6,5.6),[(0,-.4),(.2,-.3),(.26,.1),(0,.35)],ENV['lamp'],8) for x_ in(-1.8,1.8)]
        for i in range(16): p=(-2.3+(i%8)*.66,-.6+(i//8)*.75,3.0); (M.ball(p,.30,mat('bun%d'%(i%3),[(.82,.47,.16),(.70,.35,.11),(.92,.66,.32)][i%3],.7),'x',(1.1,1.25,.75)) if j==0 else bx(M,p,(.45,.45,.45),mat('good%d%d'%(j,i%3),[[(.9,.2,.1),(.95,.7,.1),(.4,.7,.15)],[(.2,.85,1),(.7,.3,.9),(.3,.6,1)],[(.95,.5,.6),(.98,.9,.8),(.8,.3,.5)]][j-1][i%3],.5),RZ(i),.08))
        xf(M,i0,(x,y,0),a)
    for i in range(18): a=r.choice((r.uniform(-.7,.9),r.uniform(2.3,3.9))); R=r.uniform(23.6,26); q=r.uniform(1.1,1.8); bx(M,(cos(a)*R,sin(a)*R,q/2),(q,q,q),timber(),RZ(r.random()*3)); bx(M,(cos(a)*R,sin(a)*R,q/2),(q*1.03,q*.24,q*1.03),brass(),RZ(a),.02)
    DR=M; M=Mesh(); k=iron()
    for a,b,z in((.15,3.0,12),(.70,2.44,14.5),(-.58,3.72,12)):   # strings of lights and pennants
        A=V((cos(a)*31,sin(a)*31,z)); B=V((cos(b)*31,sin(b)*31,z)); pts=[A.lerp(B,i/28)-V((0,0,3.2*(1-((i-14)/14)**2))) for i in range(29)]; M.tube(pts,.05,k,'x',n=4); u=(B-A).normalized()
        for i,p in enumerate(pts[1:-1]):
            if i%2: M.ball(p-V((0,0,.36)),.24,ENV['lamp'],'x',(1,1,1.25)); M.cyl(p-V((0,0,.08)),.10,.16,k,'x',n=6)
            else: M.add([p-u*.5,p+u*.5,p-V((0,0,1.2))],[[0,1,2]],mat('penn%d'%(i//2%4),[(.95,.35,.20),(1,.75,.2),(.15,.62,.70),(.62,.35,.75)][i//2%4],.8),'x')
    ENV['strings']=put(M,'Strings'); M=DR
    for i in range(72):   # balustrade at the edge of the world
        a=2*pi*i/72; sin(a)<.9 and (lathe(M,(cos(a)*62,sin(a)*62,0),[(.42,0),(.42,.25),(.20,.4),(.34,.9),(.18,1.5),(.38,1.8),(.38,2.0)],s,10),bx(M,(cos(a+pi/72)*62,sin(a+pi/72)*62,2.1),(.7,5.5,.3),s,RZ(a+pi/72)))
    for i in range(1500):   # grass, clover, wild flowers where nobody walks
        a=r.uniform(0,6.283); R=r.choice((r.uniform(31.5,34),r.uniform(58.5,61.6),r.uniform(43.6,46.5)))
        if sin(a)>.86 and R<56: continue
        x,y=cos(a)*R,sin(a)*R
        if abs(x)<4 and y<0: x=math.copysign(4.3+abs(x),x)
        z=r.uniform(.4,1.0); M.add([(x+cos(q)*.09*e+cos(q)*o,y+sin(q)*.09*e+sin(q)*o,.02) if e else (x+cos(q)*(o+.3),y+sin(q)*(o+.3),z) for q in(a,a+2.1,a+4.2) for e,o in((-1,.05),(1,.05),(0,.05))],[[0,1,2],[3,4,5],[6,7,8]],mat('blade%d'%(i%3),GREEN[i%3],.85),'x'); i%6==0 and flowers(M,(x,y,.05),1.6,1.6,5,r)
    for i in range(44):
        a=r.uniform(0,6.283); R=r.choice((33.0,59.6)); sin(a)<.84 and not(sin(a)<-.93) and leafcloud(M,(cos(a)*R,sin(a)*R,.6),r.uniform(.7,1.3),70,GREEN,'bush',r,.34)
    for q in(-1,1):   # the way in: a gate with two towers, lamps down the road, a bench, a cart
        lathe(M,(q*6.2,-59,0),[(2.0,0),(2.0,.8),(1.6,1.1),(1.55,9.0),(2.0,9.4),(2.0,10.2)],pale(),24); spire(M,(q*6.2,-59,10.2),2.1,6.0,0,r,10,8,gold()); ivy(M,q*6.2,-60.6,.4,8,1.6,r,60); [lantern(M,(q*4.9,yy,0)) for yy in(-52,)]
        i0=len(M.v); [M.tube([(-1.8,.35*e-.35,1.0+.42*max(0,e-1)),(1.8,.35*e-.35,1.0+.42*max(0,e-1))],.14,timber(),'x',n=6) for e in range(4)]; [M.tube([(x_,-.5,0),(x_,-.4,.9),(x_,.6,.95),(x_,.9,1.9)],.09,iron(),'x',n=6) for x_ in(-1.5,1.5)]; xf(M,i0,(q*24.4,1.5,0),-q*pi/2)
    M.tube([(-6.2,-59,8.6),(-4,-59,11.0),(0,-59,12.2),(4,-59,11.0),(6.2,-59,8.6)],.75,pale(),'x',n=10); gear(M,(0,-59.6,12.2),1.7,gold(),14,.5)
    i0=len(M.v); [(M.tube([(x_,cos(b)*1.1,1.1+sin(b)*1.1) for b in[i*2*pi/24 for i in range(25)]],.13,timber(),'x',n=6),[M.tube([(x_,0,1.1),(x_,cos(b)*1.1,1.1+sin(b)*1.1)],.07,timber(),'x',n=5) for b in[i*pi/4 for i in range(8)]],M.cyl((x_,0,1.1),.24,.4,iron(),'x',axis='X',n=12)) for x_ in(-1.6,1.6)]; bx(M,(0,.2,1.5),(2.7,4.6,.25),timber()); [bx(M,(x_*1.3,.2,2.0),(.16,4.6,.8),timber()) for x_ in(-1,1)]; [M.tube([(x_,-2.0,1.5),(x_,-4.6,1.0)],.09,timber(),'x',n=6) for x_ in(-1.0,1.0)]; [M.ball((r.uniform(-1,1),r.uniform(-1.6,2.0),1.9+r.uniform(0,.5)),r.uniform(.30,.46),mat('pump%d'%(i%2),((.95,.45,.08),(.86,.32,.06))[i%2],.6),'x',(1.1,1.1,.8)) for i in range(22)]; xf(M,i0,(-23.2,-14.5,0),.9)
    for i in range(70):   # paper lanterns let go into the evening
        a=r.uniform(0,6.283); R=r.uniform(24,66); z=r.uniform(17,46); q=r.uniform(.45,.75); R>30 or (z:=z+8); lathe(M,(cos(a)*R,sin(a)*R,z),[(0,-.9*q),(.55*q,-.9*q),(.8*q,0),(.6*q,.75*q),(0,.85*q)],mat('paperlamp',(1,.42,.12),.7,emit=1.7),10)
    put(M,'Dressing')
    M=Mesh(); [fall(M,(cos(a)*63.6,sin(a)*63.6,-.2),w,95,a+pi/2) for a,w in((-1.05,7),(-2.0,9),(-.35,6),(3.6,7),(.5,8),(2.7,7))]; put(M,'Falls')
    # machinery that turns
    M=Mesh(); bx(M,(0,0,1.45),(.55,.2,3.9),iron(),b=.05); bx(M,(0,0,3.6),(1.2,.18,1.2),iron(),RY(pi/4),.04); M.cyl((0,-.02,0),.55,.34,gold(),'x',axis='Y',n=20); MOVE['hour']=put(M,'HandHour',loc=(0,40.88,31))
    M=Mesh(); bx(M,(0,0,2.3),(.34,.18,5.8),iron(),b=.05); M.add([(-.45,0,4.6),(.45,0,4.6),(0,0,6.0)],[[0,1,2]],iron(),'x'); MOVE['min']=put(M,'HandMinute',loc=(0,40.62,31))
    M=Mesh(); bx(M,(0,0,-6.2),(.35,.3,12.4),brass(),b=.04); M.cyl((0,-.1,-12.6),2.1,.6,gold(),'x',axis='Y',n=32); M.cyl((0,-.45,-12.6),1.4,.2,crys(),'x',axis='Y',n=24); MOVE['pend']=put(M,'Pendulum',loc=(0,43.6,20.6))
    for i,(x,z,R,m) in enumerate(((-2.7,16.8,2.7,brass()),(2.3,15.4,2.1,gold()),(-.6,19.0,1.7,brass()),(3.0,9.0,1.6,brass()),(-3.1,8.6,1.9,gold()))): M=Mesh(); gear(M,(0,0,0),R,m,14,.5); MOVE['gear%d'%i]=put(M,'Gear%d'%i,loc=(x,44.35,z))
    M=Mesh(); M.add([(0,0,1.5),(1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,-1.5)],[[0,1,2],[0,2,3],[0,3,4],[0,4,1],[5,2,1],[5,3,2],[5,4,3],[5,1,4]],crys(),'x'); MOVE['heart']=put(M,'FountainHeart',loc=(0,17,6.4))
    for i,(x,y,z,R) in enumerate(((-98,40,8,17),(104,62,22,20),(-72,128,34,16),(84,-46,-14,13),(-88,-52,-20,14),(30,170,48,18))):   # neighbours in the sky
        M=Mesh(); q=random.Random(i); islet(M,R,R*1.3,q,mat('grass3',(.26,.50,.16),.95)); [ltree(M,(q.uniform(-.6,.6)*R,q.uniform(-.6,.6)*R,0),q,1.3) for _ in range(4)]; fall(M,(-R*.2,-R*.97,-.3),R*.28,R*2.6); o=put(M,'Islet%d'%i,loc=(x,y,z)); MOVE['isle%d'%i]=o; o['home']=(x,y,z)
        for j in range(2): h=put(None,'IsleHouse%d%d'%(i,j),mesh=H[(i+j*2)%6]); h.parent=o; h.location=(R*(.38 if j else -.36),R*.15,-.05); h.rotation_euler=(0,0,.3-.6*j)
    M=Mesh(); hl=mat('ballon',(.90,.28,.16),.7); h2=mat('ballon2',(.98,.84,.56),.7); n=16   # airships
    vs=[(cos(a)*3.9*sin(pi*j/12)**.75,7.6*-cos(pi*j/12),sin(a)*3.9*sin(pi*j/12)**.75) for j in range(1,12) for a in[2*pi*i/n for i in range(n)]]
    for c in(0,1): M.add(vs,[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(10) for i in range(n) if (i//2)%2==c],(hl,h2)[c],'x',True)
    M.cyl((0,-7.35,0),1.45,.3,brass(),'x',axis='Y',n=16); M.cyl((0,7.35,0),1.45,.3,brass(),'x',axis='Y',n=16); bx(M,(0,0,-5.6),(2.5,6.4,1.7),timber(),b=.2); [bx(M,(x,-1.8+1.8*i,-5.4),(.1,.9,.7),ENV['win']) for x in(-1.3,1.3) for i in range(3)]; [M.tube([(x,y,-4.8),(x*2.2,y*1.2,-2.6)],.06,iron(),'x',n=4) for x in(-1.1,1.1) for y in(-2.6,2.6)]; [bx(M,(q[0]*2.0,6.0,q[1]*2.0),(.2 if q[1] else 2.8,2.6,2.8 if q[1] else .2),h2,b=.05) for q in((1,0),(-1,0),(0,1),(0,-1))]
    a=put(M,'Airship0'); MOVE['ship0']=a; MOVE['ship1']=put(None,'Airship1',mesh=a.data)

def legend():   # the hall where the story is told: a black dial, seven plinths, candles
    M=Mesh(); k=mat('obsid',(.035,.030,.050),.35); s=mat('obsid2',(.10,.085,.14),.6); g=gold(); M.cyl((0,0,-.3),17,.6,k,'x',n=48); [M.tube([(cos(a)*R,sin(a)*R,.02) for a in[i*2*pi/64 for i in range(65)]],.12,g,'x',n=6,flat=.4) for R in(9.5,16.4)]
    for i in range(12): a=i*pi/6; bx(M,(sin(a)*13,cos(a)*13,.05),(.4,3.4,.12),g,RZ(-a),.03)
    for i in range(5): x=(i-2)*3.6; y=1.2-.9*abs(i-2); H=1.0+.55*(i==2); bx(M,(x,y,H/2),(2.6,2.6,H),s,b=.12); bx(M,(x,y,H+.06),(2.9,2.9,.2),g,b=.05)
    r=random.Random(3)
    for i in range(12): a=pi/2+(i-5.5)*.42; bx(M,(cos(a)*20,sin(a)*20,9),(2.4,2.4,19),s,RZ(a),.15); bx(M,(cos(a)*20,sin(a)*20,18.4),(3.2,3.2,.8),g,RZ(a)); bx(M,(cos(a)*20,sin(a)*20,1),(3.4,3.4,2),k,RZ(a))
    for i in range(44): a=r.uniform(0,6.28); R=r.uniform(10.4,15.6); h=r.uniform(.4,1.3); M.cyl((cos(a)*R,sin(a)*R,h/2),.17,h,mat('wax3',(.92,.86,.72),.6),'x',n=8); M.ball((cos(a)*R,sin(a)*R,h+.2),.10,ENV['lamp'],'x',(1,1,2))
    put(M,'Legend','legend')
def mirror():   # looking straight into the basin: stone rim round a sheet of water
    M=Mesh(); s=pale(); n=16
    for i in range(n): a=2*pi*(i+.5)/n; M.ball((sin(a)*2.95,-2.1,5.2+cos(a)*4.6),.62,s if i%2 else stone(),'x',(1.25,.75,1.0)) if 0 else bx(M,(sin(a)*2.95,-2.1,5.2+cos(a)*4.6),(1.5,.8,1.05),s if i%2 else stone(),RY(a),.22)
    put(M,'MirrorRim','mirror'); M=Mesh(); M.add([(-5,-1.9,-2),(5,-1.9,-2),(5,-1.9,12),(-5,-1.9,12)],[[0,1,2,3]],ENV['glass'],'x'); o=put(M,'MirrorWater','mirror'); o.visible_shadow=False
def build():
    ENV['win']=mat('win',(1,.62,.25),.4,emit=3); ENV['lamp']=mat('lampglow',(1,.7,.35),.4,emit=8); ENV['moon']=mat('moonm',(1,.86,.66),.9,emit=1); ENV['star']=mat('starm',(.9,.93,1),.5,emit=2); ENV['crater']=mat('craterm',(.8,.66,.5),.9,emit=.8); ENV['dial']=mat('dialm',(1,.93,.74),.5,emit=1.4)
    ENV['cloud']=mat('cloudm',(.8,.55,.55),1,emit=.25); ENV['fallm']=fallmat(); w=ENV['water']=mat('water3',(.05,.36,.50),.05); nt=w.node_tree; b=nt.nodes['Principled BSDF']; no=nt.nodes.new('ShaderNodeTexNoise'); no.noise_dimensions='4D'; bu=nt.nodes.new('ShaderNodeBump'); tc=nt.nodes.new('ShaderNodeTexCoord'); no.inputs['Scale'].default_value=1.7; bu.inputs['Strength'].default_value=.35; nt.links.new(tc.outputs['Object'],no.inputs['Vector']); nt.links.new(no.outputs[0],bu.inputs['Height']); nt.links.new(bu.outputs[0],b.inputs['Normal']); ENV['wave']=no
    g=bpy.data.materials.new('mirrorwater'); g.use_nodes=True; nt=g.node_tree; N=nt.nodes.new; o=nt.nodes['Material Output']; nt.nodes.remove(nt.nodes['Principled BSDF']); mx=N('ShaderNodeMixShader'); tr=N('ShaderNodeBsdfTransparent'); em=N('ShaderNodeEmission'); em.inputs[0].default_value=(.10,.42,.55,1); em.inputs[1].default_value=.55; ns=N('ShaderNodeTexNoise'); ns.noise_dimensions='4D'; ns.inputs['Scale'].default_value=.9; tc=N('ShaderNodeTexCoord'); cr=N('ShaderNodeMapRange'); cr.inputs[1].default_value=.42; cr.inputs[2].default_value=.75; cr.inputs[3].default_value=.10; cr.inputs[4].default_value=.55
    for a,b_ in((tc.outputs['Object'],ns.inputs['Vector']),(ns.outputs[0],cr.inputs[0]),(cr.outputs[0],mx.inputs[0]),(tr.outputs[0],mx.inputs[1]),(em.outputs[0],mx.inputs[2]),(mx.outputs[0],o.inputs[0])): nt.links.new(a,b_)
    g.surface_render_method='BLENDED'; ENV['glass']=g; ENV['glassn']=ns
    plaza(); legend(); mirror(); r=random.Random(8)
    M=Mesh(); cm=ENV['cloud']   # the sea of clouds under the town, and a few towers of cloud
    for i in range(120): a=r.uniform(0,6.28); R=r.uniform(40,330); q=r.uniform(10,26); M.ball((cos(a)*R,sin(a)*R,-64-r.uniform(0,14)-R*.02),q,cm,'x',(1.5,1.3,.45))
    for a,R,z in((.5,270,20),(1.1,300,45),(2.0,290,38),(2.7,260,10),(1.55,330,20),(-2.2,280,0),(-1.0,280,-10),(3.6,270,30),(-.2,280,25)):
        for i in range(9): M.ball((cos(a)*R+r.uniform(-40,40),sin(a)*R+r.uniform(-20,20),z+r.uniform(-14,16)),r.uniform(12,24),cm,'x',(1.35,1,.7))
    c=static(M,'Clouds'); BG.append(c)
    M=Mesh()
    for i in range(260): a,e=r.uniform(0,6.28),r.uniform(.1,1.4); d=V((sin(a)*cos(e),cos(a)*cos(e),sin(e)))*480; q=r.uniform(.4,1.1); M.add([d+V(o)*q for o in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))],[[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]],ENV['star'],'x')
    BG.append(static(M,'Stars')); M=Mesh(); M.ball((0,0,0),22,ENV['moon'],'x'); o=static(M,'Moon'); o.location=(120,300,120); BG.append(o)
    for o in BG: o.visible_shadow=False
def spin(t,run=1.0,clock=None):   # t: how far the machinery has run. clock: hours shown
    h=clock if clock is not None else 11.62+t*.004; MOVE['hour'].rotation_euler=(0,h*pi/6,0); MOVE['min'].rotation_euler=(0,(h%1)*2*pi,0); MOVE['pend'].rotation_euler=(0,.26*sin(t*pi),0); [setattr(MOVE['gear%d'%i],'rotation_euler',(0,t*(.9,-1.15,1.45,-1.5,1.3)[i],0)) for i in range(5)]
    [setattr(MOVE['sail%d'%i],'rotation_euler',(0,t*.55+i,MOVE['sail%d'%i].rotation_euler.z)) for i in(0,1)]
