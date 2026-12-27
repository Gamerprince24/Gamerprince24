"""Clockhaven: a town of stacked roofs on a floating island, wound up by one enormous clock. Everything that moves is its own object (hands, gears, pendulum, sails, ships, islets).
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

# ---- houses: crooked stacks of boxes under stepped roofs. Built once each, placed many times
WALL=[(.93,.86,.74),(.52,.72,.70),(.90,.62,.46),(.84,.80,.88),(.95,.78,.50),(.62,.68,.82)]; ROOF=[(.10,.17,.38),(.05,.30,.34),(.42,.10,.16),(.24,.13,.36),(.14,.26,.24)]
def window(M,c,w,h,s=1):   # on a wall facing -Y
    x,y,z=c; fr=mat('frame3',(.30,.17,.09),.7); bx(M,(x,y,z),(w+.42,.22,h+.42),fr); bx(M,(x,y-.09,z),(w,.16,h),ENV['win'],b=.02); bx(M,(x,y-.16,z),(.10,.12,h),fr,b=0); bx(M,(x,y-.16,z+h*.12),(w,.12,.10),fr,b=0); bx(M,(x,y-.28,z-h/2-.3),(w+.8,.62,.2),fr)
def steps(M,z,w,d,m,n,h,gd=None):   # stepped roof
    for i in range(n): k=1-i/n*.86; bx(M,(0,0,z+h*(i+.5)),((w+1.7)*k,(d+1.7)*k,h),m,b=.12)
    if gd: bx(M,(0,0,z+h*n+.3),(.6,.6,.7),gd); M.cyl((0,0,z+h*n+1.5),.09,2.0,gd,'x',r2=.01,n=6); M.ball((0,0,z+h*n+1.1),.24,gd,'x')
def house(k):
    r=random.Random(k*7+1); M=Mesh(); w1=mat('hw%d'%(k%6),WALL[k%6],.9); w2=mat('hw%d'%((k+2)%6),WALL[(k+2)%6],.9); rf=mat('hr%d'%(k%5),ROOF[k%5],.7); wd=mat('frame3',(.30,.17,.09),.7); st=stone(); fl=[mat('fl%d'%i,c,.8) for i,c in enumerate([(.8,.15,.2),(.9,.7,.15),(.75,.3,.7)])]; z=0; w,d=r.uniform(8,9.6),8
    bx(M,(0,0,.6),(w+.7,d+.7,1.2),st,b=.12); n=2+k%2+(k==4)
    for f in range(n):
        h=5.0 if f==0 else 4.3; W,D=w+(.0,1.3,.2,1.0)[f],d+(.0,1.0,.1,.8)[f]; ox=(0,.35,-.5,.3)[f]*(-1)**k; i0=len(M.v)
        bx(M,(0,0,h/2),(W,D,h),w1 if f%2==0 else w2,b=.1); [bx(M,(x*W/2,-D/2-.02,h/2),(.42,.34,h+.02),wd) for x in(-1,1)]; bx(M,(0,-D/2-.05,h-.18),(W+.35,.45,.42),wd)
        if f==0:
            bx(M,(0,-D/2-.10,2.3),(2.6,.36,4.4),wd); bx(M,(0,-D/2-.24,2.2),(2.0,.2,3.9),mat('door%d'%(k%3),[(.55,.10,.08),(.06,.30,.36),(.70,.42,.08)][k%3],.6)); M.ball((.65,-D/2-.42,2.2),.14,brass(),'x'); bx(M,(0,-D/2-.9,.45),(3.2,1.6,.3),st); bx(M,(0,-D/2-1.5,.2),(3.8,1.6,.3),st)
            for x in(-W*.34,W*.34): window(M,(x,-D/2-.1,2.9),1.5,1.9)
            q=mat('awn%d'%(k%3),[(.85,.25,.12),(.95,.72,.16),(.10,.50,.55)][k%3],.8); [bx(M,(-1.75+.5*i,-D/2-.95,5.0),(.48,1.9,.14),q if i%2 else pale(),RX(.38),b=.02) for i in range(8)]
        else:
            for x in((-W*.28,W*.28) if (k+f)%2 else (-W*.33,0,W*.33)): window(M,(x,-D/2-.1,2.1),1.4,2.0)
            if (k+f)%2: bx(M,(0,-D/2-.95,.15),(3.6,1.9,.3),wd); [bx(M,(-1.6+.53*i,-D/2-1.8,.75),(.12,.12,1.0),brass(),b=0) for i in range(7)]; bx(M,(0,-D/2-1.8,1.3),(3.6,.2,.16),brass()); bx(M,(0,-D/2-.1,1.9),(1.7,.3,3.2),wd); bx(M,(0,-D/2-.2,1.9),(1.3,.2,2.8),ENV['win'],b=.02); [M.ball((-1.5+.6*i,-D/2-1.95,1.55),.28,fl[i%3],'x') for i in range(6)]
            [bx(M,(sx*(W/2+.06),0,2.1),(.3,1.6,2.0),ENV['win']) for sx in(-1,1)]
        for x in(-W*.28,W*.28): bx(M,(x,D/2+.10,2.6),(1.9,.26,2.5),wd); bx(M,(x,D/2+.20,2.6),(1.4,.2,2.0),ENV['win'],b=.02); bx(M,(x,D/2+.28,2.6),(.1,.14,2.0),wd,b=0); bx(M,(x,D/2+.40,1.3),(2.3,.6,.2),wd)
        bx(M,(0,D/2+.05,h-.18),(W+.35,.45,.42),wd); [bx(M,(x*W/2,D/2+.02,h/2),(.42,.34,h+.02),wd) for x in(-1,1)]
        for i in range(i0,len(M.v)): M.v[i]+=V((ox,0,z))
        z+=h
    ox=(0,.35,-.5,.3)[n-1]*(-1)**k; i0=len(M.v)
    if k==3: M.cyl((0,0,z+2.2),3.6,4.4,w1,'x',n=8); [bx(M,(3.5*sin(a),-3.5*cos(a),z+2.3),(1.3,.4,2.3),ENV['win'],RZ(a)) for a in(-.79,0,.79)]; M.cyl((0,0,z+4.6),4.3,.5,brass(),'x',n=8); M.ball((0,0,z+4.7),3.7,rf,'x',(1,1,1.05)); M.cyl((0,0,z+9.4),.12,2.4,gold(),'x',r2=.01,n=6)
    else: steps(M,z,w+.4,d+.4,rf,6,1.05,gold() if k%2 else brass()); bx(M,(w*.28,.6,z+3.6),(1.3,1.3,6.2),st); bx(M,(w*.28,.6,z+6.8),(1.7,1.7,.4),wd); gear(M,(-w*.18,-d/2-1.02,z+.9),1.15,brass(),12,.24)
    for i in range(i0,len(M.v)): M.v[i].x+=ox
    M.cyl((w/2+.1,-d/2-.9,3.9),.05,1.5,iron(),'x',axis='Y',n=6); bx(M,(w/2+.1,-d/2-1.5,3.35),(.5,.5,.75),ENV['lamp']); bx(M,(w/2+.1,-d/2-1.5,3.82),(.7,.7,.16),iron())
    me=static(M,'House%d'%k); g=me.data; bpy.data.objects.remove(me); g['h']=z; return g
def mill():   # tower with sails
    M=Mesh(); M.cyl((0,0,7),4.2,14,pale(),'x',r2=2.9,n=8); M.cyl((0,0,.6),4.7,1.2,stone(),'x',n=8); M.cyl((0,0,14.4),3.5,.8,brass(),'x',n=8); M.cyl((0,0,17),3.4,4.6,mat('hr2',ROOF[2],.7),'x',r2=.2,n=8); [bx(M,(0,-3.62 if z<8 else -3.07,z),(1.3,.5,1.9),ENV['win'],b=.05) for z in(4.5,10)]; M.cyl((0,-3.4,14.8),.4,1.6,iron(),'x',axis='Y',n=10)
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
def ltree(M,p,r,s=1,cols=((.96,.56,.66),(.99,.74,.78),(.86,.40,.56)),tag='petal'):   # cubic blossom
    x,y,z=p; bk=mat('bark',(.18,.1,.06),.9); M.tube([(x,y,z),(x+.2,y,z+1.6*s),(x-.1,y+.1,z+3.6*s)],[.5*s,.36*s,.26*s],bk,'x',n=7); [M.tube([(x,y,z+2.6*s),(x+1.5*s*cos(a),y+1.5*s*sin(a),z+4.4*s)],[.2*s,.08*s],bk,'x',n=5) for a in(.3,2.3,4.4)]
    for i in range(15): a=i*2.4; R=(.2+2.1*(i%4)/3)*s; q=r.uniform(1.3,2.1)*s; bx(M,(x+sin(a)*R,y+cos(a)*R,z+(5.2+1.5*cos(R*.7/s)+.4*(i%3))*s),(q,q,q*.8),mat('%s%d'%(tag,i%3),cols[i%3],.9),RZ(a),.12)
def lantern(M,p):
    x,y,z=p; k=iron(); bx(M,(x,y,z+.3),(.9,.9,.6),k); M.cyl((x,y,z+3.4),.13,6.0,k,'x',n=8); M.tube([(x,y,z+6.2),(x+.2,y,z+6.9),(x+.9,y,z+7.0),(x+1.1,y,z+6.5)],.09,k,'x',n=6); bx(M,(x+1.1,y,z+5.95),(.62,.62,.9),ENV['lamp']); bx(M,(x+1.1,y,z+6.5),(.86,.86,.18),k); bx(M,(x+1.1,y,z+5.42),(.74,.74,.14),k)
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
    w=pale(); s=stone(); b=brass(); g=gold(); y=48; rf=mat('hr0',ROOF[0],.7); wd=mat('frame3',(.30,.17,.09),.7)
    for i in range(5): bx(M,(0,y-9-i*1.5,2.2-i*.5),(20+i*2.2,1.6,.9),s,b=.08)
    bx(M,(0,y,1.6),(24,18,3.2),s,b=.2); [bx(M,(q*6.6,y-5.6,11.5),(3.0,3.2,20),w,b=.15) for q in(-1,1)]; bx(M,(0,y+2,11.5),(16,9,20),w,b=.2); bx(M,(0,y-2.8,11),(10.4,.6,18),mat('shaft',(.05,.045,.06),.9),b=0); [bx(M,(q*8.4,y-4.0,11.5),(.9,5.4,20),b,b=.08) for q in(-1,1)]
    bx(M,(0,y-.6,21.8),(19.5,14.6,1.6),b,b=.2); bx(M,(0,y,31),(16.6,12.4,17.4),w,b=.25); [bx(M,(q*8.3,y-6.2,31),(1.5,1.5,17.4),s,b=.1) for q in(-1,1)]; bx(M,(0,y-.4,40.3),(20,15.4,1.5),b,b=.2); bx(M,(0,y,42.6),(14,10.6,3.6),w,b=.2); [bx(M,(x,y-5.4,42.6),(1.7,.4,2.5),ENV['win']) for x in(-4.6,-1.6,1.6,4.6)]
    i0=len(M.v); steps(M,0,13.6,10.6,rf,8,1.35,g); xf(M,i0,(0,y,44.4),0)
    for q in(-1,1): i0=len(M.v); bx(M,(0,0,3),(3.4,3.4,7),w,b=.1); bx(M,(0,-1.75,3.4),(1.3,.3,2.6),ENV['win']); bx(M,(0,0,6.8),(4.2,4.2,.6),b); steps(M,7.0,3.0,3.0,rf,5,.95,g); xf(M,i0,(q*8.6,y-4.2,40.9),0)
    M.cyl((0,y-6.35,31),7.3,.7,b,'x',axis='Y',n=48); M.cyl((0,y-6.72,31),6.6,.3,ENV['dial'],'x',axis='Y',n=48); M.cyl((0,y-6.90,31),4.0,.08,mat('dial2',(.10,.13,.30),.5),'x',axis='Y',n=40); M.cyl((0,y-6.95,31),3.65,.08,ENV['dial'],'x',axis='Y',n=40)
    for i in range(60): a=i*pi/30; bx(M,(sin(a)*6.15,y-6.92,31+cos(a)*6.15),(.42,.12,1.15) if i%15==0 else (.26,.12,.85) if i%5==0 else (.08,.10,.36),iron(),RY(a),.01)
    [gear(M,(q*6.4,y-6.5,22.9),2.0,g,14,.5) for q in(-1,1)]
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
    for a in range(8): b=a*pi/4; bx(M,F+V((cos(b)*5.0,sin(b)*5.0,.75)),(1.0,4.35,1.5),s,RZ(b),.1); bx(M,F+V((cos(b)*5.0,sin(b)*5.0,1.6)),(1.3,4.6,.25),stone(),RZ(b),.06)
    M.cyl(F+V((0,0,1.02)),4.8,.1,wt,'x',n=32); bx(M,F+V((0,0,1.9)),(1.7,1.7,2.6),s,b=.12); bx(M,F+V((0,0,3.4)),(4.6,4.6,.6),s,b=.12); bx(M,F+V((0,0,3.76)),(4.0,4.0,.12),wt,b=0); [bx(M,F+V((x,y,4.2)),(.34,.34,1.0),brass()) for x in(-1.2,1.2) for y in(-1.2,1.2)]
    for q in range(4): i0=len(M.v); fall(M,(0,-2.25,3.5),2.6,2.45); [M.v.__setitem__(j,RZ(q*pi/2)@M.v[j]+F) for j in range(i0,len(M.v))]
    for a in(.42,.98,2.16,2.72,-.32,3.46,-.86,4.0): ltree(M,(cos(a)*27.6,sin(a)*27.6,.3),r,r.uniform(.9,1.15)); bx(M,(cos(a)*27.6,sin(a)*27.6,.35),(3.2,3.2,.8),stone(),RZ(a),.1); [bx(M,(cos(a)*27.6+r.uniform(-1.2,1.2),sin(a)*27.6+r.uniform(-1.2,1.2),.95),(.5,.5,.5),mat('hedge3',(.16,.42,.12),.9),RZ(i),.08) for i in range(7)]
    for a in(.15,.70,2.44,3.0,-.58,3.72,-.92,-2.22): lantern(M,(cos(a)*22.5,sin(a)*22.5,0))
    for j,(x,y,a,c) in enumerate(((19.5,6,-1.2,(.10,.45,.75)),(-19.5,8,1.2,(.80,.20,.16)),(19,-9,-2.0,(.92,.62,.12)),(-19,-10,2.0,(.35,.55,.22)))):   # stalls
        i0=len(M.v); wd=timber(); q=mat('stall%d'%j,c,.8); bx(M,(0,0,1.3),(5.4,2,2.5),wd); bx(M,(0,-.1,2.65),(5.9,2.5,.24),mat('frame3',(.30,.17,.09),.7)); [bx(M,(x_,y_,3.4),(.22,.22,6.6),wd) for x_ in(-2.6,2.6) for y_ in(-1,1)]; [bx(M,(-2.6+.87*i,-.2,6.7),(.84,4.0,.18),q if i%2 else pale(),RX(.22),.03) for i in range(7)]
        for i in range(16): p=(-2.3+(i%8)*.66,-.6+(i//8)*.75,3.0); (M.ball(p,.30,mat('bun%d'%(i%3),[(.82,.47,.16),(.70,.35,.11),(.92,.66,.32)][i%3],.7),'x',(1.1,1.25,.75)) if j==0 else bx(M,p,(.45,.45,.45),mat('good%d%d'%(j,i%3),[[(.9,.2,.1),(.95,.7,.1),(.4,.7,.15)],[(.2,.85,1),(.7,.3,.9),(.3,.6,1)],[(.95,.5,.6),(.98,.9,.8),(.8,.3,.5)]][j-1][i%3],.5),RZ(i),.08))
        xf(M,i0,(x,y,0),a)
    for i in range(18): a=r.choice((r.uniform(-.7,.9),r.uniform(2.3,3.9))); R=r.uniform(23.6,26); q=r.uniform(1.1,1.8); bx(M,(cos(a)*R,sin(a)*R,q/2),(q,q,q),timber(),RZ(r.random()*3)); bx(M,(cos(a)*R,sin(a)*R,q/2),(q*1.03,q*.24,q*1.03),brass(),RZ(a),.02)
    k=iron()
    for a,b,z in((.15,3.0,12),(.70,2.44,14.5),(-.58,3.72,12)):   # strings of lights and pennants
        A=V((cos(a)*31,sin(a)*31,z)); B=V((cos(b)*31,sin(b)*31,z)); pts=[A.lerp(B,i/28)-V((0,0,3.2*(1-((i-14)/14)**2))) for i in range(29)]; M.tube(pts,.05,k,'x',n=4); u=(B-A).normalized()
        for i,p in enumerate(pts[1:-1]):
            if i%2: bx(M,p-V((0,0,.3)),(.3,.3,.4),ENV['lamp'])
            else: M.add([p-u*.5,p+u*.5,p-V((0,0,1.2))],[[0,1,2]],mat('penn%d'%(i//2%4),[(.95,.35,.20),(1,.75,.2),(.15,.62,.70),(.62,.35,.75)][i//2%4],.8),'x')
    for i in range(72):   # balustrade at the edge of the world
        a=2*pi*i/72; sin(a)<.9 and (bx(M,(cos(a)*62,sin(a)*62,1.0),(.6,.6,2.0),s,RZ(a)),bx(M,(cos(a+pi/72)*62,sin(a+pi/72)*62,2.1),(.7,5.5,.3),s,RZ(a+pi/72)))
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
    for i in range(n): a=2*pi*(i+.5)/n; bx(M,(sin(a)*2.95,-2.1,5.2+cos(a)*4.6),(1.5,.8,1.05),s if i%2 else stone(),RY(a),.12)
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
