"""EVERLIGHT on New Year's Eve, one continuous place: the square under the giant clock (0,0), the old festival street down to the lake (y -28 to -100), a bridge, and the childhood hill (0,-190) that looks at all of it.
Sets: town, far (light houses for the distance), lake, hill, wild (forest, mountains, moon)."""
from world4 import *
from world4 import _pos,_nz,_v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing
from town3 import tiles,rf,GREEN,house,tower,lantern,leafcloud,flowers,lathe,bx,barrel,pot,spire
from town import ENV,static,xf
from world5 import pine,rock
import world5
FONT=None
HILL=(0.,-190.); BENCHY=-187.; SIGN=(16.5,-192.); TREE=(-11.,-196.); TOWER=(0.,62.,1.4); DIAL=(0.,52.9,43.4); WATER=-1.6
def S(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def gh(x,y):   # the ground
    h=20*S(1-(math.hypot(x*.92,y-HILL[1])-19)/47); lk=3.6*S((y+134)/6)*S((-101-y)/3)*S((230-abs(x))/40); out=max(0,math.hypot(x,y+30)-215)*.22; return h-lk+out+(1-S((y+140)/14))*(.5*sin(x*.11+1)*cos(y*.09))*S((math.hypot(x,y-HILL[1])-24)/20)
PATH=[(0,-134),(4,-142),(15,-151),(27,-162),(31,-174),(26,-182),(18,-185),(12,-186.5)]
def pathp(u): u=min(.9999,max(0,u))*(len(PATH)-1); i=int(u); f=u-i; P_=[PATH[max(0,min(len(PATH)-1,i+k))] for k in(-1,0,1,2)]; q=tuple(.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3) for a,b,c,d in zip(*P_)); return (*q,gh(*q))
def words(M,s,c,size,m,R_=None,ext=.04,font='Lilita.ttf',w='x'):   # letters cut out and stood up, facing -Y, centred on c
    cu_=bpy.data.curves.new('t','FONT'); cu_.body=s; cu_.font=bpy.data.fonts.load(D+'/../film/'+font,check_existing=True) if font=='Lilita.ttf' else bpy.data.fonts.load(D+'/../film4/'+font,check_existing=True); cu_.size=size; cu_.extrude=ext; cu_.align_x='CENTER'; cu_.align_y='CENTER'; cu_.resolution_u=3; cu_.space_line=.95; o=bpy.data.objects.new('t',cu_); SC.collection.objects.link(o); bpy.context.view_layer.update(); me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); Q=(R_ or Matrix()).to_3x3(); M.add([V(c)+Q@V((v.co.x,-v.co.z,v.co.y)) for v in me.vertices],[list(p.vertices) for p in me.polygons],m,w); o.to_mesh_clear(); bpy.data.objects.remove(o)
def glowmat(name,col,e,noise=0.,col2=None):   # a light that can be turned up and down (node 'e'), and mirrors the sky a little (node 'fw')
    def fn():
        p,_=_pos(); k=1.
        if noise: k=_noise(p,.23,0).step(.42,.50)*.92+.08
        c=_rgb('col',col); c=_mixc(_noise(p,.31,0).step(.45,.55),c,_rgb('col2',col2)) if col2 else c; return c,None,_val('e',e)*k+_val('fw',0.)
    m=nodesmat(name,fn,.35); return m
bulb=lambda M,c,r,m: lathe(M,c,[(0,-r*1.35),(r*.75,-r*.85),(r,-r*.05),(r*.72,r*.75),(r*.3,r*1.15)],m,6)
def flat_(M,pts,m): M.add(pts,[list(range(len(pts)))],m,'x')
CLOTH=[(.62,.05,.05),(.90,.58,.10),(.08,.26,.42),(.10,.34,.20),(.52,.14,.38),(.86,.80,.68)]
cl=lambda i:mat('w7_cloth%d'%(i%6),CLOTH[i%6],.85)
def paper(i): return mat('w7_paper%d'%(i%6),((.95,.20,.12),(1,.66,.12),(.16,.52,.86),(.95,.42,.62),(.20,.66,.40),(.98,.92,.80))[i%6],.75,emit=.18)
def star7(M,c,R_,m,rot=0,th=.3,k=.46,w='x'): P_=[((R_ if i%2==0 else R_*k)*cos(pi/2+i*pi/5+rot),(R_ if i%2==0 else R_*k)*sin(pi/2+i*pi/5+rot)) for i in range(10)]; c=V(c); M.add([c+V((x,0,z)) for x,z in P_]+[c+V((0,-th*R_,0)),c+V((0,th*R_,0))],[[i,(i+1)%10,10] for i in range(10)]+[[(i+1)%10,i,11] for i in range(10)],m,w)
def paperlamp(M,c,r,i=0,w='x'): m=(ENV['pl0'],ENV['pl1'],ENV['pl2'])[i%3]; lathe(M,(c[0],c[1],c[2]),[(r*.45,-r*1.05),(r*.86,-r*.7),(r*1.0,0),(r*.86,r*.7),(r*.45,r*1.05)],m,12); [lathe(M,(c[0],c[1],c[2]+q*r*1.05),[(r*.48,-.05*r),(r*.52,.0),(r*.48,.08*r),(0,.09*r)],gold(),12) for q in(-1,1)]; M.tube([(c[0],c[1],c[2]-r*1.1),(c[0],c[1],c[2]-r*1.9)],r*.07,cl(0),'x',n=4)
def sag(a,b,d,n): a,b=V(a),V(b); return [a.lerp(b,i/n)-V((0,0,d*4*(i/n)*(1-i/n))) for i in range(n+1)]
def string(M,a,b,d,kind=0,step=1.0,r=.13):   # a rope of small lamps; kind 1: pennants, 2: stars and paper balls
    L=(V(b)-V(a)).length; n=max(4,int(L/step)); P_=sag(a,b,d,n); M.tube(P_,.028,iron(),'x',n=3)
    for i,p in enumerate(P_[1:-1]):
        if kind==0: bulb(M,p+V((0,0,-.16)),r,ENV['bulb%d'%(i%2)])
        elif kind==1: q=P_[i+2]-p; M.add([p,p+q*.86,p+q*.43+V((0,0,-1.05)),p+V((0,.03,0)),p+q*.86+V((0,.03,0)),p+q*.43+V((0,.03,-1.05))],[[0,2,1],[3,4,5]],cl(i),'x')
        else:
            if i%2: star7(M,p+V((0,0,-.75)),.42,paper(i//2),0,.25); M.tube([p,p+V((0,0,-.4))],.015,iron(),'x',n=3)
            else: paperlamp(M,p+V((0,0,-.8)),.40,i//2)
def wreath(M,c,r,yaw=0): i0=len(M.v); q=random.Random(int(c[0]*7+c[1]*3)); leafcloud_ring(M,r,q); [M.ball((cos(a)*r,-.16*r,sin(a)*r),.13*r,mat('w7_berry',(.78,.05,.05),.4),'x') for a in[i*pi/4 for i in range(8)]]; [M.tube([(0,-.25*r,-r),(s*.35*r,-.3*r,-r*1.05),(s*.30*r,-.25*r,-r*1.7)],.09*r,cl(0),'x',n=5) for s in(-1,1)]; xf(M,i0,c,yaw)
def leafcloud_ring(M,r,q):
    ms=[mat('w7_fir%d'%i,c,.9) for i,c in enumerate(((.05,.19,.07),(.09,.28,.10),(.035,.13,.05)))]
    for i in range(70): a=q.uniform(0,6.28); d=V((cos(a),0,sin(a))); o=d*r*q.uniform(.86,1.14); t=V((q.uniform(-1,1),q.uniform(-1,.1),q.uniform(-1,1))).normalized()*r*.34; n=t.cross(V((.3,1,.2))).normalized()*r*.07; M.add([o-n,o+n,o+t],[[0,1,2]],ms[i%3],'x')
# ================================================================ stalls: the front looks along -Y
def stall7(kind,k):
    M=C.Mesh(); r=random.Random(k*3+1); wd=oak2(); wd2=oak(); w=5.4; c1,c2=cl(k),mat('w7_cream',(.90,.84,.70),.85)
    bx(M,(0,0,1.15),(w,2.0,2.3),wd,None,.06); [bx(M,(-w/2+.35+i*.67,-1.03,1.1),(.60,.08,2.0),(wd,wd2)[i%2],None,.02) for i in range(8)]; bx(M,(0,-.15,2.38),(w+.5,2.6,.18),wd2,None,.05)
    for sx in(-1,1): [bx(M,(sx*(w/2+.1),y,3.4),(.22,.22,6.8),wd2,None,.04) for y in(-1.1,1.4)]
    n=12
    for i in range(n):   # striped awning with scallops
        x0,x1=-w/2-.5+(w+1)*i/n,-w/2-.5+(w+1)*(i+1)/n; m=c1 if i%2 else c2; A=[(x,-2.3+4.2*j/6,6.0+1.5*sin(j/6*pi*.62)) for j in range(7) for x in(x0,x1)]; M.add(A,[[2*j,2*j+1,2*j+3,2*j+2] for j in range(6)],m,'x',True); xm=(x0+x1)/2; M.add([(x0,-2.3,6.0),(x1,-2.3,6.0)]+[(xm+cos(pi*q/6)*(x1-x0)/2,-2.31,5.72-sin(pi*q/6)*.26) for q in range(7)],[list(range(9))],m,'x')
    string(M,(-w/2-.4,-2.35,5.75),(w/2+.4,-2.35,5.75),.35,0,.55,.11); bx(M,(0,1.5,4.2),(w,.12,3.6),wd,None,.03); [bx(M,(0,1.1,3.5+1.1*j),(w-.2,.7,.09),wd2,None,.02) for j in(0,1)]
    NM=dict(bread='FRESH BREAD',pastry='PASTRIES',cocoa='HOT CHOCOLATE',sweets='SWEETS',snacks='SNACKS',lamp='LANTERNS',game='TRY YOUR LUCK')[kind]; bx(M,(0,-2.42,7.35),(w*.92,.14,1.05),mat('w7_board',(.10,.045,.022),.7),None,.08); words(M,NM,(0,-2.50,7.34),.72 if len(NM)<11 else .60,mat('w7_goldtxt',(1,.66,.20),.4,emit=.55),ext=.02)
    P_=lambda:(r.uniform(-w/2+.4,w/2-.4),r.uniform(-1.0,.6)); bk=[mat('w7_crust%d'%i,c,.6) for i,c in enumerate(((.62,.30,.09),(.76,.44,.16),(.48,.21,.06)))]
    if kind=='bread':
        for i in range(26): x,y=P_(); z=2.55+.18*(i%2); (M.ball((x,y,z),.33,bk[i%3],'x',(1.5,.8,.62)),[bx(M,(x+q*.2,y,z+.19),(.04,.34,.03),mat('w7_flour',(.95,.86,.68),.9),RZ(.5),0) for q in(-1,0,1)]) if i%2 else M.tube([(x-.5,y,z),(x,y+.05,z+.05),(x+.5,y,z)],[.10,.19,.10],bk[i%3],'x',n=8)
        for j in(0,1): [M.ball((-2.2+.55*i,1.05,3.78+1.1*j),.26,bk[(i+j)%3],'x',(1,1,.8)) for i in range(9)]
    if kind=='pastry':
        for i in range(24): x,y=-2.3+.66*(i%8),-1.0+.62*(i//8); lathe(M,(x,y,2.47),[(.24,0),(.27,.05),(.02,.06)],mat('w7_plate',(.9,.9,.92),.3),12); (add_(M,[(x-.25,y+.08,2.60),(x,y-.12,2.66),(x+.25,y+.08,2.60)],bk[1]),) if i%3==0 else (lathe(M,(x,y,2.50),[(.18,0),(.22,.18),(.02,.19)],bk[0],10),lathe(M,(x,y,2.68),[(.21,0),(.20,.08),(.12,.18),(.02,.30)],mat('w7_icing%d'%(i%3),((1,.72,.78),(.98,.95,.88),(.74,.88,.98))[i%3],.5),10),M.ball((x,y,3.0),.06,mat('w7_berry',(.78,.05,.05),.4),'x')) if i%3==1 else M.tube([(x+cos(a)*.15,y+sin(a)*.15,2.6) for a in[q*pi/6 for q in range(13)]],.085,mat('w7_choc',(.20,.075,.03),.4),'x',n=7)
        [lathe(M,(-1.8+1.2*i,1.05,3.55+1.1*j),[(.34,0),(.36,.35),(.30,.42),(.28,.62),(.02,.66)],mat('w7_icing%d'%((i+j)%3),(1,1,1),.5),14) for i in range(4) for j in(0,1)]
    if kind=='cocoa':
        cp=mat('w7_copper',(.85,.36,.14),.25,metal=.9)
        for x in(-1.5,1.4): lathe(M,(x,.1,2.47),[(.55,0),(.72,.3),(.74,.9),(.60,1.15),(.62,1.2)],cp,20); lathe(M,(x,.1,3.52),[(.60,0),(.0,.02)],mat('cocoa',(.20,.08,.035),.3),16); M.tube([(x-.74,.1,3.0),(x-1.0,.1,3.2),(x-.74,.1,3.45)],.05,cp,'x',n=6); M.tube([(x+.2,.0,3.4),(x+.5,-.2,4.3)],.04,oak2(),'x',n=5)
        [(lathe(M,(-2.3+.42*i,-.95+.3*(i%2),2.47),[(.13,0),(.17,.36),(.14,.36),(.13,.30),(0,.30)],mat('w7_cup%d'%(i%3),((.93,.90,.84),(.70,.10,.08),(.12,.30,.42))[i%3],.4),12),M.ball((-2.3+.42*i,-.95+.3*(i%2),2.80),.075,mat('w7_marsh',(1,.95,.92),.8),'x')) for i in range(12)]; [lathe(M,(-2.2+.5*i,1.05,3.55+1.1*j),[(.13,0),(.17,.36),(0,.36)],mat('w7_cup%d'%((i+j)%3),(1,1,1),.4),10) for i in range(10) for j in(0,1)]
    if kind=='sweets':
        sw=[mat('w7_sweet%d'%i,c,.25) for i,c in enumerate(((.95,.12,.18),(1,.72,.10),(.12,.68,.42),(.20,.45,.95),(.92,.35,.75),(1,.45,.12)))]
        for i in range(7): x=-2.3+.76*i; bx(M,(x,-.55,2.62),(.66,1.1,.32),wd2,None,.03); [M.ball((x+r.uniform(-.25,.25),-.55+r.uniform(-.45,.45),2.82),.095,sw[(i+(q%5==0))%6],'x') for q in range(26)]
        [(M.tube([(-2.2+.4*i,.55,2.5),(-2.2+.4*i,.45,3.3+.2*(i%2))],.025,c2,'x',n=4),M.cyl((-2.2+.4*i,.42,3.45+.2*(i%2)),.24,.07,sw[i%6],'x',axis='Y',n=16),M.tube([(-2.2+.4*i+cos(a)*a*.026,.37,3.45+.2*(i%2)+sin(a)*a*.026) for a in[q*.6 for q in range(15)]],.018,c2,'x',n=4)) for i in range(12)]; [lathe(M,(-2.1+.7*i,1.05,3.55+1.1*j),[(.26,0),(.28,.55),(.18,.65),(.2,.72),(0,.75)],sw[(i+2*j)%6],12) for i in range(7) for j in(0,1)]
    if kind=='snacks':
        for i in range(8): x=-2.3+.65*i; lathe(M,(x,-.75,2.47),[(.17,0),(.25,.55),(.0,.5)],(mat('w7_red',(.80,.07,.05),.6),c2)[i%2],8); [M.ball((x+r.uniform(-.18,.18),-.75+r.uniform(-.18,.18),3.05+r.uniform(-.03,.14)),.095,mat('w7_pop',(1,.90,.62),.8),'x') for _ in range(12)]
        [(M.tube([(-2.2+.36*i,.1,2.5),(-2.2+.36*i,.3,3.6)],.022,oak2(),'x',n=4),[M.ball((-2.2+.36*i,.17+.05*q,2.9+.23*q),.13,mat('w7_dumpl%d'%q,((.95,.55,.60),(.95,.92,.82),(.45,.68,.32))[q],.6),'x') for q in range(3)]) for i in range(13)]; [M.ball((-2.2+.55*i,1.05,3.75+1.1*j),.22,bk[(i+j)%3],'x') for i in range(9) for j in(0,1)]
    if kind=='lamp': [paperlamp(M,(-2.2+.88*i,-1.6+.5*(i%2),4.9-.35*(i%3)),.38,i) for i in range(6)]; [paperlamp(M,(-2.0+1.0*i,-.2,3.1),.42,i+1) for i in range(5)]
    if kind=='game':
        bx(M,(0,1.36,4.2),(w-.2,.1,3.4),mat('w7_gameback',(.055,.085,.20),.8),None,.02); [star7(M,(r.uniform(-2.4,2.4),1.28,r.uniform(2.8,5.6)),.14,mat('w7_goldtxt',(1,.66,.20),.4,emit=.55)) for _ in range(14)]
        for x,z,c in((-2.2,2.9,0),(2.15,2.95,1),(-2.1,.0,2)):
            if z: M.ball((x,.5,z),.42,(mat('w7_plush0',(.86,.46,.52),.95),mat('w7_plush1',(.45,.60,.80),.95))[c],'x'); M.ball((x,.4,z+.55),.32,(mat('w7_plush0',(.86,.46,.52),.95),mat('w7_plush1',(.45,.60,.80),.95))[c],'x'); [M.ball((x+q*.22,.4,z+.86),.13,(mat('w7_plush0',(.86,.46,.52),.95),mat('w7_plush1',(.45,.60,.80),.95))[c],'x') for q in(-1,1)]; [M.ball((x+q*.12,.10,z+.6),.04,iron(),'x') for q in(-1,1)]
        [M.ball((-.6+.3*i,-1.1,2.58),.13,mat('w7_ball%d'%(i%2),((.86,.10,.08),(1,.74,.16))[i%2],.5),'x') for i in range(5)]
    i0=len(M.v); wreath(M,(0,0,0),.55); xf(M,i0,(0,-2.55,8.25),0); return M
def add_(M,p,m): M.tube([V(p[0]),V(p[0]).lerp(V(p[1]),.5),V(p[1]),V(p[1]).lerp(V(p[2]),.5),V(p[2])],[.03,.10,.14,.10,.03],m,'x',n=7)
def target():   # what nobody hits
    M=C.Mesh(); [M.cyl((0,-.03*i,0),R_,.08,m,'x',axis='Y',n=28) for i,(R_,m) in enumerate(((1.02,mat('w7_red',(.80,.07,.05),.6)),(.78,mat('w7_cream',(.90,.84,.70),.85)),(.52,mat('w7_red',(.80,.07,.05),.6)),(.24,gold())))]; M.tube([(0,.05,1.0),(0,.05,1.6)],.04,iron(),'x',n=5); return M
# ================================================================ houses seen from afar: honest shapes, few faces
def lo(k):
    r=random.Random(k*11+3); M=C.Mesh(); w,d=r.uniform(7.5,10),r.uniform(7,9); n=2+k%2; H=3.9*n; wl=mat('lo_wall%d'%(k%5),((.72,.62,.48),(.64,.46,.36),(.78,.72,.62),(.52,.56,.58),(.70,.54,.38))[k%5],.92); tm=mat('lo_beam',(.16,.085,.045),.85); bx(M,(0,0,H/2),(w,d,H),wl,None,.05); bx(M,(0,0,.5),(w+.3,d+.3,1.0),mat('lo_stone',(.36,.34,.33),.95),None,.05)
    for f in range(n):
        z=3.9*f; bx(M,(0,0,z+3.85),(w+.35,d+.35,.28),tm,None,.03); m=3 if w>8.6 else 2
        for i in range(m):
            for s in(-1,1): x=(i-(m-1)/2)*w/m; bx(M,(x,s*(d/2+.03),z+2.1),(1.35,.10,1.75),ENV['win'],None,.02); bx(M,(x,s*(d/2+.07),z+1.15),(1.7,.22,.14),tm,None,.02); bx(M,(x,s*(d/2+.09),z+2.1),(.09,.06,1.75),tm,None,.01)
        for i in(0,1): [bx(M,(s*(w/2+.03),(i-.5)*d/2,z+2.1),(.10,1.2,1.75),ENV['win'],None,.02) for s in(-1,1)]
    [bx(M,(a*w/2,b*d/2,H/2),(.34,.34,H),tm,None,.03) for a in(-1,1) for b in(-1,1)]; h=r.uniform(4.2,6.6); ms=[mat('lo_roof%d_%d'%(k%5,i),tuple(min(1,x*q+.01) for x in((.34,.10,.07),(.10,.16,.30),(.28,.13,.09),(.09,.23,.22),(.26,.12,.24))[k%5]),.55) for i,q in enumerate((1,1.4,.75))]; W_,D_=w/2+.7,d/2+.6
    for s in(-1,1): [M.add([(s*W_*(1-j/9),-D_,H-.3+h*j/9),(s*W_*(1-j/9),D_,H-.3+h*j/9),(s*W_*(1-(j+1.2)/9),D_,H-.3+h*(j+1.2)/9-.12),(s*W_*(1-(j+1.2)/9),-D_,H-.3+h*(j+1.2)/9-.12)],[[0,1,2,3][::s]],ms[(j*7+k)%3],'x') for j in range(9)]
    for s in(-1,1): M.add([(-w/2,s*(d/2),H-.1),(w/2,s*(d/2),H-.1),(0,s*(d/2),H-.3+h*w/2/W_)],[[0,1,2][::-s]],wl,'x'); bx(M,(0,s*(d/2+.04),H+1.3),(1.1,.10,1.3),ENV['win'],None,.02)
    bx(M,(w*.27,d*.2,H+h*.62),(.95,.95,h*.8),mat('lo_brick',(.36,.17,.12),.95),None,.04); string(M,(-W_,-D_-.05,H-.35),(0,-D_-.05,H-.3+h),.25,0,.9,.13); string(M,(W_,-D_-.05,H-.35),(0,-D_-.05,H-.3+h),.25,0,.9,.13); [string(M,(s*W_,-D_,H-.4),(s*W_,D_,H-.4),.25,0,1.1,.13) for s in(-1,1)]; me=static(M,'Lo%d'%k); return me
# ================================================================ the ground
def groundmat():
    def fn():
        p,(x,y,z)=_pos(); zc,zp,zg=_attr('zone'); n=_noise(p,.35,4,.4); e=_voro(p,1.15,'DISTANCE_TO_EDGE'); cell=_noise(p,1.9,1); st=_mixc(cell.step(.35,.65),_rgb('s1',(.17,.145,.125)),_rgb('s2',(.34,.29,.24))); st=_mixc(n.step(.45,.62)*.5,st,_rgb('s3',(.26,.20,.16))); st=_mixc(1-e.step(.015,.075),st,_rgb('gr',(.045,.038,.034)))
        g=_mixc(_noise(p,1.2,4).step(.35,.65),_rgb('g1',(.028,.085,.020)),_rgb('g2',(.085,.185,.040))); g=_mixc(n.step(.52,.68)*.6,g,_rgb('g3',(.13,.17,.045))); d=_mixc(_noise(p,2.1,4).step(.3,.7),_rgb('d1',(.13,.085,.050)),_rgb('d2',(.27,.19,.115))); k=(zp+(n-.5)*.9).step(.42,.58); c=_mixc(k,g,d); c=_mixc((zc+(n-.5)*.3).step(.45,.55),c,st); return c,_mixc((zc).step(.45,.55),_v(n*.8,0,0),_v(e.step(0,.10),0,0)),None
    m=nodesmat('w7_ground',fn,.62); m.use_backface_culling=True; return m
def ground7():
    xs=np.unique(np.concatenate([np.arange(-60,60.1,.9),np.arange(-600,-59,9),np.arange(60,601,9)])); ys=np.unique(np.concatenate([np.arange(-250,-98,.9),np.arange(-620,-249,10),np.arange(-98,560,8)])); nx,ny=len(xs),len(ys); X_,Y_=np.meshgrid(xs,ys); Z=np.array([gh(x,y) for x,y in zip(X_.ravel(),Y_.ravel())]); P_=np.array([pathp(i/160)[:2] for i in range(161)]); Q=np.stack([X_.ravel(),Y_.ravel()],1); near=np.abs(Q[:,0])<60; pd=np.full(len(Q),99.); pd[near]=np.min(np.linalg.norm(Q[near][:,None]-P_[None],axis=2),1)
    zc=((Q[:,1]>-102)&(np.hypot(Q[:,0],Q[:,1]*.9)<150)).astype(float); zp=np.clip(1.25-pd/3.4,0,1); bench=np.clip(1.1-np.hypot(Q[:,0]/1.5,Q[:,1]-BENCHY-1.4)/4.4,0,1); zp=np.maximum(zp,bench*.8); f=[[j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i] for j in range(ny-1) for i in range(nx-1) if not(-130.6<ys[j]<-104.4 and abs(xs[i])<195)]; M=C.Mesh(); M.add(np.stack([Q[:,0],Q[:,1],Z],1).tolist(),f,groundmat(),'x',True); o=put(M,'Ground7','land'); attr(o,'zone',np.stack([zc,zp,0*zp],1)); o.visible_shadow=False
def lake7():
    M=C.Mesh(); st=mat('w7_quay',(.36,.32,.29),.85); [bx(M,(-200+8*i,-101.4,-1.0),(7.9,1.4,3.6),st,None,.12) for i in range(51)]; [bx(M,(-200+8*i,-101.4,1.05),(8.0,1.7,.4),mat('w7_quay2',(.48,.43,.38),.85),None,.1) for i in range(51) if abs(-200+8*i)>5]
    [lathe(M,(x,-101.4,1.2),[(.28,0),(.2,.4),(.2,1.3),(.3,1.5)],iron(),8) for x in range(-196,200,16) if abs(x)>5]; [lathe(M,(x,-101.4,2.75),[(0,0),(.34,.1),(.40,.45),(.28,.8),(0,.9)],ENV['lamp'],10) for x in range(-196,200,16) if abs(x)>5]
    for s in(-1,1):   # the bridge: three arches, a parapet, lamps
        [bx(M,(s*4.2,-101.5-1.7*i,1.0+.9*sin(pi*(i+.5)/20)),(.6,1.66,1.5),st,None,.08) for i in range(20)]
        for k in range(3): c=-107.2-10.8*k; [bx(M,(s*4.2,c+cos(a)*4.6,-1.9+sin(a)*2.9),(.7,1.25,.7),mat('w7_quay2',(.48,.43,.38),.85),RX(a+pi/2),.06) for a in[pi*(j+.5)/11 for j in range(11)]]
        for i in range(5): y=-102.5-7.6*i; z=1.75+.9*sin(pi*(i*.2+.1)); lathe(M,(s*4.2,y,z),[(.3,0),(.12,.3),(.10,2.6),(.2,2.7)],iron(),8); lathe(M,(s*4.2,y,z+2.7),[(0,0),(.30,.1),(.36,.5),(.24,.85),(0,1.0)],ENV['lamp'],10)
    [bx(M,(0,-101.5-1.7*i,.05+.9*sin(pi*(i+.5)/20)),(8.4,1.68,.5),mat('w7_deck%d'%(i%2),((.30,.26,.22),(.36,.31,.26))[i%2],.85),None,.05) for i in range(20)]
    # the barge the big shells are fired from
    bx(M,(46,-118,-1.2),(13,6,1.2),oak(),None,.2); [lathe(M,(41+2.2*i,-119.6+3.2*(j%2),-.7),[(.34,0),(.34,2.0),(.26,2.0),(.26,.2)],iron(),10) for i in range(6) for j in(0,1)]; put(M,'Lake7','lake')
    def wf():
        p,(x,y,z)=_pos(); t=_val('t'); w=_noise(_v(x*.20,y*.9+t*.25,t*.2),1.4,4,.6); c=_mixc(w.step(.40,.66),_rgb('deep',(.004,.010,.028)),_rgb('lift',(.020,.045,.10))); return _val('al',.50)*(w.step(.30,.62)*.55+.55),c,_val('e',1.)
    MV['waterm']=m=energy('w7_water',wf); m.surface_render_method='BLENDED'; M=C.Mesh(); M.add([(-240,-134.5,WATER),(240,-134.5,WATER),(240,-100.8,WATER),(-240,-100.8,WATER)],[[0,1,2,3]],m,'x'); put(M,'Water7','lake',shadow=False)
# ================================================================ the clock
def clock7():
    x,y,s=TOWER; M=C.Mesh(); tower(M); o=put(M,'Tower7','town',(x,y-48*s,0),0,s); MV['tower']=o
    for n,L,w,z in(('HandM',5.4*s,.42*s,-.55),('HandH',3.5*s,.62*s,-.35)):
        M=C.Mesh(); M.add([(-w*.4,0,-1.0*s),(w*.4,0,-1.0*s),(w*.62,0,L*.55),(0,0,L),(-w*.62,0,L*.55)]+[(a,.18,b) for a,b in((-w*.4,-1.0*s),(w*.4,-1.0*s),(w*.62,L*.55),(0,L),(-w*.62,L*.55))],[[0,1,2,3,4],[1,0,5,6],[2,1,6,7],[3,2,7,8],[4,3,8,9],[0,4,9,5]],mat('w7_hand',(.035,.018,.012),.4),'x'); M.cyl((0,-.05,0),.62*s,.3,gold(),'x',axis='Y',n=16); q=put(M,n,'town',(DIAL[0],DIAL[1]-1.15+z,DIAL[2])); q.rotation_mode='XYZ'; MV[n]=q
    M=C.Mesh(); b=ENV['tlamp']   # lamps along every edge of the tower: they wake at four
    def line(a,c,st=1.0): n=max(2,int((V(c)-V(a)).length/st)); [M.add([V(a).lerp(V(c),i/n)+V(q)*.20 for q in((1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,1),(0,0,-1))],[[0,1,4],[1,2,4],[2,3,4],[3,0,4],[1,0,5],[2,1,5],[3,2,5],[0,3,5]],b,'x') for i in range(n+1)]
    T_=lambda a,b_,c:(x+a*s,y+(b_-48)*s,c*s)
    for q in(-1,1): line(T_(q*9.3,41.3,22),T_(q*9.3,41.3,39.6)); line(T_(q*8.6,42.0,3),T_(q*8.6,42.0,21)); line(T_(q*9.2,40.2,44.4),T_(0,46.0,60)); line(T_(q*10.6,42,3.5),T_(q*10.6,42,20)); line(T_(q*10.9,42,47.8),T_(q*8.6,43.8,56.5)); line(T_(q*6.3,42,47.8),T_(q*8.6,43.8,56.5))
    [line(T_(-9.9,39.6,z),T_(9.9,39.6,z)) for z in(22.4,41.0)]; [M.add([V((DIAL[0]+cos(a)*7.95*s,DIAL[1]+.1,DIAL[2]+sin(a)*7.95*s))+V(q)*.26 for q in((1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,1),(0,0,-1))],[[0,1,4],[1,2,4],[2,3,4],[3,0,4],[1,0,5],[2,1,5],[3,2,5],[0,3,5]],b,'x') for a in[i*pi/30 for i in range(60)]]; put(M,'TowerLamps','town',shadow=False)
    MV['bells']=[]
    for i,(bx_,bz,r_) in enumerate(((0,19.5,2.5),(-4.1,15.0,1.7),(4.1,15.0,1.7))): M=C.Mesh(); lathe(M,(0,0,-r_*2.1),[(r_*1.05,0),(r_*1.0,.16*r_),(r_*.74,.65*r_),(r_*.62,1.25*r_),(r_*.42,1.7*r_),(0,1.85*r_)],mat('w7_bell',(1,.56,.14),.24,metal=.95),28); lathe(M,(0,0,-r_*2.1),[(r_*.98,.02),(r_*.6,.6*r_),(0,.7*r_)],mat('w7_bellin',(.20,.10,.03),.5),20); M.ball((0,0,-r_*2.15),r_*.24,iron(),'x'); M.tube([(0,0,0),(0,0,-r_*.3)],r_*.12,iron(),'x',n=6); o=put(M,'Bell%d'%i,'town',(bx_*1.0,y+(44.6-48)*s-1.0,bz*s*.98)); o.rotation_mode='XYZ'; MV['bells'].append(o)
# ================================================================ the square and the street
def square7():
    hs=[]
    for k in range(6): me=house(k); o=bpy.data.objects.new('Near%d'%k,me); SC.collection.objects.link(o); o.location=(0,-900,0); hs.append(o)
    r=random.Random(5); i=0; P_=[]
    for y in(-16,-5,6,17,28): P_+=[(-33,y,pi/2),(33,y,-pi/2)]
    P_+=[(-15,-27.5,pi),(15,-27.5,pi),(-25.5,-27,pi),(25.5,-27,pi),(-25,44,0),(25,44,0),(-35,46,.1),(35,46,-.1)]
    for j,y in enumerate((-41,-51.5,-62,-72.5,-83,-93)): P_+=[(-13.2,y,pi/2),(13.2,y,-pi/2)]
    q=[0,3,5,1,4,2]; MV['near']=[(x,y) for x,y,_ in P_]
    for i,(x,y,a) in enumerate(P_): again(hs[q[(i*5+i//6)%6]],'town',(x,y,0),a,(1.02 if i%2 else -1.02,1.02,1.02),'NearH%d'%i)
    [bpy.data.objects.remove(o) for o in hs]
    K=[('bread',-6.9,-34,1),('cocoa',6.9,-37,-1),('sweets',-6.9,-46.5,1),('pastry',6.9,-48.5,-1),('snacks',-6.9,-58,1),('game',6.9,-61,-1),('lamp',-6.9,-69.5,1),('bread',6.9,-73.5,-1),('cocoa',-6.9,-81,1),('sweets',6.9,-85,-1),('pastry',-24.5,-9,1),('snacks',24.5,-7,-1),('lamp',-24.5,12,1),('cocoa',24.5,13,-1),('sweets',-19.5,31,.4),('bread',19.5,31,-.4)]; MV['stalls']=K; o={}
    for j,(k,x,y,s) in enumerate(K):
        a=s*pi/2
        if k in o: again(o[k],'town',(x,y,0),a)
        else: o[k]=put(stall7(k,j),'Stall_'+k,'town',(x,y,0),a)
    MV['target']=put(target(),'Target','town',(7.9,-61,4.15),-pi/2); MV['target'].rotation_mode='XYZ'
    M=C.Mesh()   # ropes of light over the street, paper things between them
    for j,y in enumerate(range(-96,-29,5)): string(M,(-8.8,y,10.6+(j%2)),(8.8,y+1.2,10.6+(j%3)*.6),1.7,(0,2,0,1)[j%4],(1.0,1.5,1.0,1.25)[j%4]); string(M,(-8.8,y+2.5,11.8),(8.8,y+2.2,12.2),1.3,0,.9)
    for i in range(12): a=2*pi*(i+.5)/12; string(M,(sin(a)*2,2-cos(a)*2,17.5),(sin(a)*28,2-cos(a)*(26 if cos(a)>0 else 34),11.5),2.6,0 if i%2 else 2,1.0 if i%2 else 1.9,.15)
    lathe(M,(0,2,0),[(1.3,0),(1.3,.5),(.8,.8),(.34,1.4),(.26,17),(.5,17.3),(.0,18.5)],mat('w7_pole',(.50,.06,.05),.6),16); star7(M,(0,2,20.2),1.9,mat('w7_topstar',(1,.70,.20),.3,emit=1.7),0,.3); [M.tube([(cos(a+z*.55)*.36,2+sin(a+z*.55)*.36,z) for z in[1.4+.5*i for i in range(32)]],.07,gold(),'x',n=5) for a in(0,pi)]
    put(M,'Strings7','town',shadow=False); M=C.Mesh()
    for x,y in((-20,-20),(20,-20),(-22,2),(22,2),(-17,22),(17,22),(-8,-29.5),(8,-29.5),(-5.4,-41),(5.4,-54),(-5.4,-64),(5.4,-79),(-5.6,-92),(5.6,-97)): lantern(M,(x,y,0)); wreath(M,(x,y-.5,4.2),.62); [M.tube([(x+s*.1,y-.6,3.7),(x+s*.35,y-.62,3.0),(x+s*.25,y-.6,2.3)],.07,cl(0),'x',n=4) for s in(-1,1)]
    for x,y in((-9.5,-29),(9.5,-29)): bx(M,(x,y,7),(.7,.7,14),oak(),None,.08)
    A=[(-9+18*i/24,-29.6-.25*sin(i*.8+j*.6),12.9-.5*sin(pi*i/24)-2.7*j/6) for j in range(7) for i in range(25)]; M.add(A,[[j*25+i,(j+1)*25+i,(j+1)*25+i+1,j*25+i+1] for j in range(6) for i in range(24)],cl(0),'x',True); words(M,'HAPPY NEW YEAR',(0,-30.05,11.35),1.75,mat('w7_goldtxt',(1,.66,.20),.4,emit=.55),ext=.03); [words(M,'2027',(x,-4.7+.0*x,0),.1,gold()) for x in()]
    bx(M,(0,33.5,.55),(17,8,1.1),oak2(),None,.1); [bx(M,(0,29.2-.7*i,.75-.25*i),(9,.8,.3),oak(),None,.05) for i in(0,1,2)]   # the band stand
    for s in(-1,1):   # long ribbons and banners on the first houses
        for y in(-16,6,28): A=[(s*(27.8-.10*sin(j*.8)),y-1.1+2.2*i/5,12.2-8.5*j/10-(.8*(1-abs(i-2.5)/2.5) if j==10 else 0)) for j in range(11) for i in range(6)]; M.add(A,[[j*6+i,(j+1)*6+i,(j+1)*6+i+1,j*6+i+1] for j in range(10) for i in range(5)],cl(0 if y!=6 else 1),'x',True); star7(M,(s*27.45,y,8.3),.85,gold(),0,.12) if 0 else None
        for y in(-41,-62,-83): i0=len(M.v); wreath(M,(0,0,0),.95); xf(M,i0,(s*8.55,y+3.6,6.2),s*pi/2 if s<0 else -pi/2)
    put(M,'Deco7','town')
    for i,(x,y) in enumerate(((-14.5,9),(14.5,9))):   # trees full of light
        M=C.Mesh(); q=random.Random(i+3); fir7(M,q,11.5); o=put(M,'LightTree%d'%i,'town',(x,y,0))
    M=C.Mesh(); x,y=CORNER; st=mat('w7_quay2',(.48,.43,.38),.85); lathe(M,(x,y,0),[(1.5,0),(1.5,1.35),(1.65,1.4),(1.65,1.7),(1.2,1.7),(1.2,.6),(0,.6)],st,14,False); [bx(M,(x+s*1.35,y,2.9),(.22,.22,3.0),oak(),None,.04) for s in(-1,1)]; M.tube([(x-1.5,y,4.1),(x+1.5,y,4.1)],.12,oak2(),'x',n=7); [M.add([(x-1.9,y+s*1.4,4.1),(x+1.9,y+s*1.4,4.1),(x+1.9,y,5.4),(x-1.9,y,5.4)],[[0,1,2,3][::-s]],rf(0)[0],'x') for s in(-1,1)]; M.tube([(x,y,4.0),(x,y,2.6)],.03,iron(),'x',n=4); lathe(M,(x,y,2.05),[(.28,0),(.34,.55),(.28,.55),(.2,.05)],oak2(),10); pot(M,(x+2.2,y-.7,0),random.Random(3),.8)
    ch=mat('w7_chalk',(.86,.84,.78),.95); [M.tube([(x+4.6+a,y-3.4+1.15*i+b,.045) for a,b in((-.55,-.5),(.55,-.5),(.55,.5),(-.55,.5),(-.55,-.5))],.035,ch,'x',n=4) for i in range(6)]; put(M,'Well7','town')   # the corner where they played
CORNER=(-4.6,-96.)
def fir7(M,q,H):
    cs=[mat('w7_fir%d'%i,c,.9) for i,c in enumerate(((.05,.19,.07),(.09,.28,.10),(.035,.13,.05)))]; M.tube([(0,0,0),(0,0,H)],[.35,.08],oak(),'x',n=7); L=11
    for k in range(L):
        z=1.3+(H-1.8)*k/L; R_=(1-k/L)*3.7+.3
        for i in range(12): a=i*pi/6+k*.4; M.tube([(0,0,z+.55),(cos(a)*R_*.6,sin(a)*R_*.6,z+.15),(cos(a)*R_,sin(a)*R_,z-.45)],[.35,.40,.04],cs[(i+k)%3],'x',n=5,flat=.45)
        for i in range(max(3,int(11*(1-k/L)))): a=i*2*pi/max(3,int(11*(1-k/L)))+k*.7; c=V((cos(a)*R_*.93,sin(a)*R_*.93,z-.42)); bulb(M,c,.16,ENV['bulb%d'%((i+k)%2)]); (i+k)%3==0 and M.ball(c*.97+V((.2,0,-.35)),.24,(mat('w7_ornr',(.78,.05,.05),.18,metal=.5),gold())[i%2],'x')
    star7(M,(0,0,H+.7),1.0,mat('w7_topstar',(1,.70,.20),.3,emit=1.7))
def far7():
    L=[lo(k) for k in range(8)]; [setattr(o,'location',(0,-900,0)) for o in L]; r=random.Random(9); n=0; P_=list(MV['near'])
    for gx in range(-13,14):
        for gy in range(-9,15):
            x,y=gx*11.2+r.uniform(-1.6,1.6),gy*11.4+r.uniform(-1.6,1.6)
            if y<-95 or math.hypot(x,y*.85)>138 or (abs(x)<41 and -36<y<52 ) or (abs(x)<18.5 and y<-30) or (abs(x)<18 and y<84): continue
            if any(math.hypot(x-a,y-b)<10.2 for a,b in P_): continue
            P_.append((x,y)); a=r.choice((0,pi/2,pi,-pi/2))+r.uniform(-.12,.12); s=r.uniform(.92,1.2); again(L[n%8],'far',(x,y,gh(x,y)-.1),a,s,'Far%d'%n).visible_shadow=False; n+=1
    [bpy.data.objects.remove(o) for o in L]; print('far houses',n)
    M=C.Mesh(); q=random.Random(4)   # chapels and turrets among the roofs, lamps in the lanes
    for x,y,h in((-62,24,20),(58,-30,24),(84,40,18),(-92,-22,22),(-48,-70,18),(46,-78,16),(30,88,22),(-36,92,26)): bx(M,(x,y,h/2),(5,5,h),mat('lo_wall2',(.78,.72,.62),.92),None,.1); [bx(M,(x+a*2.55,y+b*2.55,h-2.4),(1.3 if b else .1,.1 if b else 1.3,2.4),ENV['win'],None,.02) for a,b in((1,0),(-1,0),(0,1),(0,-1))]; spire(M,(x,y,h),3.0,11,q.randrange(5),q,8,7,gold())
    for _ in range(260): x,y=q.uniform(-125,125),q.uniform(-92,120); c=V((x,y,gh(x,y)+4.6)); (abs(x)>19 and math.hypot(x,y*.85)<130) and M.add([c+V(p)*.34 for p in((1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,1),(0,0,-1))],[[0,1,4],[1,2,4],[2,3,4],[3,0,4],[1,0,5],[2,1,5],[3,2,5],[0,3,5]],ENV['lamp'],'x')
    put(M,'FarBits','far',shadow=False)
# ================================================================ the hill
def hill7():
    q=random.Random(12); M=C.Mesh(); oaktree7(M,random.Random(8)); x,y=TREE; put(M,'OldOak','hill',(x,y,gh(x,y)-.1))
    M=C.Mesh(); z=gh(0,BENCHY); w1,w2=oak2(),mat('w7_oldwood',(.36,.23,.13),.85)
    [bx(M,(0,BENCHY-.35+.44*i,z+.60),(8.4,.38,.14),(w1,w2)[i%2],None,.04) for i in range(4)]; [bx(M,(0,BENCHY-1.05-.07*i,z+1.20+.50*i),(8.4,.14,.38),(w2,w1)[i%2],RX(.12),.04) for i in range(3)]; [(bx(M,(s*3.8,BENCHY+.3,z+.27),(.34,1.7,.56),oak(),None,.06),bx(M,(s*3.8,BENCHY-1.0,z+1.25),(.30,.26,2.6),oak(),RX(.10),.06)) for s in(-1,1)]
    M.tube([(-3.6,BENCHY-1.12,z+2.4),(-3.4,BENCHY-1.15,z+2.42)],.02,w1,'x',n=4)
    for i,(cx,cy) in enumerate(SEATS):   # four places. nobody ever had to ask whose is whose
        c=mat('w7_cush%d'%i,((.05,.11,.36),(.46,.04,.07),(.86,.55,.07),(.05,.30,.12))[i],.9,sheen=.4); zz=gh(cx,cy)
        if i in(2,3): lathe(M,(cx,cy,zz-.1),[(1.36,0),(1.18,.2),(1.12,.66),(1.0,.70),(0,.71)],mat('w7_log',(.20,.12,.07),.95),16); [M.tube([(cx+cos(a)*R_,cy+sin(a)*R_,zz+.63) for a in[j*pi/12 for j in range(25)]],.022,w1,'x',n=4) for R_ in(.4,.7)]
        M.box((cx,cy,zz+.76),(1.75,1.55,.24),c,'x',.13); [M.ball((cx+a*.78,cy+b*.68,zz+.76),.10,gold(),'x') for a in(-1,1) for b in(-1,1)]
    lathe(M,(0,BENCHY+4.3,z-.05),[(1.15,0),(1.0,.2),(.95,.60),(1.45,.68),(1.45,.84),(0,.85)],mat('w7_log',(.20,.12,.07),.95),18)   # a stump for a table
    put(M,'Bench7','hill'); M=C.Mesh(); words7sign(M); put(M,'Sign7','hill',(*SIGN,gh(*SIGN)),2.88)
    M=C.Mesh(); zt=gh(*TREE)   # lanterns in the oak and on two posts
    for dx,dy,dz,k in((3.6,2.6,7.6,0),(6.2,4.2,8.2,1),(1.6,5.4,7.8,2),(-3.4,3.6,7.4,1),(8.2,1.0,8.8,0),(4.6,-2.4,8.0,2),(-1.0,-4.6,7.6,0),(-5.6,-.4,7.9,1)): paperlamp(M,(TREE[0]+dx,TREE[1]+dy,zt+dz),.52,k); M.tube([(TREE[0]+dx,TREE[1]+dy,zt+dz+.55),(TREE[0]+dx,TREE[1]+dy,zt+dz+2.8)],.022,iron(),'x',n=4)
    for x,y in((10.6,-195.5),(19.6,-188.4)): z=gh(x,y); bx(M,(x,y,z+2.9),(.26,.26,5.8),oak(),None,.05); M.tube([(x,y,z+5.5),(x-.8,y+.3,z+5.9),(x-1.1,y+.4,z+5.4)],.06,iron(),'x',n=5); paperlamp(M,(x-1.1,y+.4,z+4.75),.48,1)
    string(M,(TREE[0]+4,TREE[1]+3.2,zt+9.2),(10.6,-195.5,gh(10.6,-195.5)+5.7),2.6,0,.85); string(M,(10.6,-195.5,gh(10.6,-195.5)+5.7),(19.6,-188.4,gh(19.6,-188.4)+5.7),.9,0,.8); string(M,(TREE[0]-2,TREE[1]+4,zt+9),(TREE[0]+4,TREE[1]+3.2,zt+9.2),1.4,0,.8); put(M,'HillLamps','hill',shadow=False)
    M=C.Mesh(); mr=mat('w7_rock',(.30,.29,.28),.95); [rock(M,(x,y,gh(x,y)+.05),s,q,mr) for x,y,s in((-20,-183,1.2),(-21.5,-185,.7),(23,-196,1.0),(9,-177,.6),(-7,-174,.9),(35,-168,1.3),(-30,-176,1.5),(21,-157,.9),(8,-139,.8))]; put(M,'HillRocks','hill')
    # grass that the wind can move: every blade is three points
    n=42000; g=np.random.default_rng(3); a=g.random(n)*2*pi; R_=np.where(g.random(n)<.62,4+22*np.sqrt(g.random(n)),20+38*np.sqrt(g.random(n))); x=R_*np.cos(a); y=HILL[1]+2+R_*np.sin(a); P_=np.array([pathp(i/120)[:2] for i in range(121)]); pd=np.min(np.linalg.norm(np.stack([x,y],1)[:,None]-P_[None],axis=2),1); ok=(pd>1.7)&~((np.abs(x)<7.2)&(y>BENCHY-2)&(y<BENCHY+6.2))&(np.hypot(x-TREE[0],y-TREE[1])>1.9); x,y=x[ok],y[ok]; n=len(x); z=np.array([gh(i,j) for i,j in zip(x,y)]); h=g.uniform(.32,.95,n)*np.where(np.hypot(x,y-BENCHY)<11,.72,1.1); b=g.random(n)*pi; w=g.uniform(.022,.048,n); lx,ly=g.uniform(-.25,.25,n)*h,g.uniform(-.25,.25,n)*h
    co=np.zeros((n,3,3)); co[:,0]=np.stack([x-np.cos(b)*w,y-np.sin(b)*w,z-.04],1); co[:,1]=np.stack([x+np.cos(b)*w,y+np.sin(b)*w,z-.04],1); co[:,2]=np.stack([x+lx,y+ly,z+h],1); M=C.Mesh(); ms=[mat('w7_blade%d'%i,c,.8) for i,c in enumerate(((.10,.28,.05),(.19,.40,.08),(.33,.46,.13)))]
    M.v=[V(p) for p in co.reshape(-1,3).tolist()]; M.f=[[3*i,3*i+1,3*i+2] for i in range(n)]; M.mats=ms; M.mi=[i%3 for i in range(n)]; M.sm=[False]*n; o=static(M,'Grass7'); o.visible_shadow=False; place('hill',o); MV['grass']=(o,co,h)
    M=C.Mesh()
    for i in range(420):
        a=q.uniform(0,6.28); R_=5+42*q.random()**.7; x,y=cos(a)*R_,HILL[1]+2+sin(a)*R_
        if (abs(x)<8 and BENCHY-2<y<BENCHY+6) or min((x-p[0])**2+(y-p[1])**2 for p in P_[::4])<4: continue
        z=gh(x,y); h=q.uniform(.35,.7); c=mat('w7_flw%d'%(i%4),((.96,.94,.88),(.98,.76,.20),(.86,.40,.52),(.55,.55,.92))[i%4],.7); M.tube([(x,y,z),(x+.05,y,z+h)],.018,mat('w7_blade1',(.11,.24,.05),.8),'x',n=3); M.add([(x+.05+cos(e)*(.13 if j%2 else .055),y+sin(e)*(.13 if j%2 else .055),z+h+.03*(j%2)) for j,e in enumerate([k*pi/5 for k in range(10)])],[list(range(10))],c,'x')
    put(M,'Flowers7','hill',shadow=False)
SEATS=[(-1.95,BENCHY+.28),(1.95,BENCHY+.28),(-5.7,BENCHY+1.9),(5.7,BENCHY+1.9)]
def words7sign(M):   # painted by four eight year olds, repainted every year
    w=mat('w7_oldwood',(.36,.23,.13),.85); w2=oak2(); [bx(M,(s*1.75,.12,1.9),(.30,.30,3.9),oak(),None,.06) for s in(-1,1)]; [bx(M,(0,0,2.35+.66*i),(4.6+.12*(i%2),.20,.62),(w,w2,w)[i],RY((.012,-.010,.008)[i]),.05) for i in range(3)]; c=mat('w7_signtxt',(1,.90,.66),.6,emit=.32); words(M,'FOUR FRIENDS.',(0,-.13,3.42),.66,c,ext=.02); words(M,'EVERY',(0,-.13,2.93),.50,c,ext=.02); words(M,'NEW YEAR.',(0,-.13,2.36),.66,c,ext=.02); [star7(M,(x,-.14,z),.19,mat('w7_cush%d'%i,(1,1,1),.9),.1*i,.2) for i,(x,z) in enumerate(((-1.95,2.93),(-1.35,2.93),(1.35,2.93),(1.95,2.93)))]; [bx(M,(s*1.75,-.12,z),(.10,.05,.10),iron(),None,.01) for s in(-1,1) for z in(2.35,3.67)]
    [M.tube([(s*2.3,-.05,3.9),(s*1.2,-.14,3.78+.05*s),(0,-.16,3.92)],.055,mat('w7_fir1',(.09,.28,.10),.9),'x',n=5) for s in(-1,1)]
def oaktree7(M,r):   # it was old when their grandparents were young
    bk=mat('w7_oak_bark',(.15,.090,.055),.95); H=8.2; M.tube([(0,0,-.5),(.35,.1,1.6),(.1,.3,4.2),(.5,.2,H)],[1.75,1.12,.95,.78],bk,'x',n=14); [M.tube([(cos(a)*.6,sin(a)*.6,1.1),(cos(a)*1.7,sin(a)*1.7,.25),(cos(a+.2)*3.3,sin(a+.2)*3.3,-.35)],[.62,.42,.08],bk,'x',n=7) for a in[i*.95 for i in range(7)]]; cs=((.055,.150,.030),(.105,.225,.045),(.180,.270,.070))
    for i in range(9):
        a=i*.698+.2; L=5.6+1.6*(i%3); z0=5.2+.42*i; e=V((cos(a)*L,sin(a)*L,z0+3.0+.9*(i%2))); o=V((.3,.2,z0)); M.tube([o,o.lerp(e,.45)+V((0,0,-.2)),e],[.52,.34,.12],bk,'x',n=8); leafcloud(M,e+V((0,0,.8)),2.7,330,cs,'w7_leaf',r,.40,(1.2,1.2,.62)); leafcloud(M,o.lerp(e,.62)+V((0,0,1.9)),2.3,240,cs,'w7_leaf',r,.40,(1.2,1.2,.62))
    leafcloud(M,(.5,.2,12.6),3.6,420,cs,'w7_leaf',r,.42,(1.25,1.25,.68))
def wild7():
    r=random.Random(31); L=[]
    for k in range(3): M=C.Mesh(); pine(M,random.Random(k+60),1+.15*k); o=static(M,'Pine7_%d'%k); o.location=(0,-900,0); L.append(o)
    n=0
    while n<330:
        a=r.uniform(0,6.283); R_=r.uniform(46,170); x,y=cos(a)*R_*1.15,HILL[1]-14+sin(a)*R_
        if y>-139 or (abs(x)<38 and y>-216) or (y>-190 and math.hypot(x,y-HILL[1])<60): continue
        o=again(L[n%3],'wild',(x,y,gh(x,y)-.2),r.uniform(0,6),r.uniform(1.1,2.1),'P7_%d'%n); o.visible_shadow=False; n+=1
    for i in range(90): a=r.uniform(-.35,3.5); R_=r.uniform(150,215); x,y=cos(a)*R_,sin(a)*R_-10; (y>-96) and setattr(again(L[i%3],'wild',(x,y,gh(x,y)-.2),r.uniform(0,6),r.uniform(1.2,2.2),'P8_%d'%i),'visible_shadow',False)
    [bpy.data.objects.remove(o) for o in L]
    def mf():
        p,(x,y,z)=_pos(); n_=_noise(p,.020,7,.4); sn=((z+(n_-.5)*90)*.01).step(.62,1.15)*(_nz()+(n_-.5)*.8).step(.18,.42); c=_mixc(sn,_mixc(_noise(p,.06,5).step(.3,.7),_rgb('r1',(.040,.052,.085)),_rgb('r2',(.095,.105,.140))),_rgb('snow',(.62,.70,.86))); d=(z*.012).step(0,.7); return _mixc(d,_rgb('mist',(.10,.12,.20)),c),n_,None
    MV['mount7']=m=nodesmat('w7_mount',mf,.95); M=C.Mesh(); nu,nv=300,18
    for R0,H,sd in((330,105,3),(520,210,8)):
        q=np.random.default_rng(sd); ph=q.uniform(0,6.28,9); vs=[]
        for j in range(nv):
            v=j/(nv-1)
            for i in range(nu): a=2*pi*i/nu; rid=sum(abs(sin(a*f+ph[k]))*w for k,(f,w) in enumerate(((2.5,.40),(5.5,.30),(12.5,.16),(27.5,.07)))); w=v**1.2; jag=(abs(sin(a*41+v*7+ph[5]))+abs(sin(a*83-v*13+ph[6])))*.05*H*(v*(1.15-v)); vs.append((sin(a)*(R0+w*R0*.30+jag*2),cos(a)*(R0+w*R0*.30+jag*2)-60,H*(.22+rid)*w+jag+R0*.05-14))
        M.add(vs,[[j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i] for j in range(nv-1) for i in range(nu)],m,'x',True)
    put(M,'Mountains7','wild',shadow=False)
    def moon(): x,y,z=_attr('uv'); r2=(x*x+z*z)**.5; n_=_noise(_v(x*2.2,z*2.2,1.5),1.6,5); disc=1-r2.step(.415,.425); return disc+(1-r2.step(.40,1.0))**3*.34*(1-disc),_mixc(disc*n_.step(.42,.62)*.45,_rgb('c',(1,.93,.80)),_rgb('sea',(.60,.62,.70))),_mixc(disc,_v(_val('halo',.75),0,0),_v(_val('e',1.5),0,0))
    m=energy('w7_moon',moon); M=C.Mesh(); M.add([(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[[0,1,2,3]],m,'x'); o=put(M,'Moon7','wild',(150,-900,330),0,95,False); attr(o,'uv',[(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)]); aim_=(V((0,-190,24))-o.location); o.rotation_mode='XYZ'; o.rotation_euler=(-aim_).to_track_quat('Y','Z').to_euler(); MV['moon']=m
# ================================================================ lamps that light people
def mirror7():   # the town upside down under the water: that is what a lake shows
    f=lambda o: (q:=again(o,'mirror',(o.location.x,o.location.y,2*WATER-o.location.z),o.rotation_euler.z,(o.scale[0],o.scale[1],-o.scale[2]),'Mir_'+o.name),setattr(q,'visible_shadow',False))
    [f(o) for k in('town','far') for o in list(SETS[k]) if o.type=='MESH' and (o.name[:6] in('Tower7','TowerL','HandM','HandH','Lights') or (o.name[:3] in('Far','Nea') and o.location.y<-62))]
def lamps7():
    LP=[]
    def L(set_,x,y,z,e,c=(1,.60,.27),r=.6): l=bpy.data.lights.new('W7L','POINT'); l.energy=e; l.color=c; l.shadow_soft_size=r; l.use_shadow=False; l.use_custom_distance=True; l.cutoff_distance=46; o=bpy.data.objects.new('W7L',l); SC.collection.objects.link(o); o.location=(x,y,z); place(set_,o); LP.append((o,e,c)); return o
    for i,y in enumerate((-34,-46,-58,-70,-82,-94)): L('town',(-1)**i*3.2,y,8.6,1500,((1,.60,.27),(1,.50,.24),(1,.66,.34))[i%3])
    for x,y in((-17,-13),(17,-13),(-17,13),(17,13)): L('town',x,y,8.5,2300)
    L('town',0,30,9,1800); [setattr(L('town',x,36,z,e,(1,.60,.26)).data,'cutoff_distance',80) for x,z,e in((-16,12,7000),(16,12,7000),(0,46,9000),(-14,66,6000),(14,66,6000))]; L('lake',0,-118,6,1500); z=gh(0,-190); L('hill',-4,-191.5,z+6.6,1300); L('hill',12,-191.5,z+5.6,1050); L('hill',28,-168,gh(28,-168)+5,500); MV['lamps']=LP
def build7():
    ENV['win']=glowmat('w7_win',(1,.36,.07),1.35,1,(1,.50,.15)); ENV['lamp']=glowmat('w7_lamp',(1,.44,.11),2.6); ENV['dial']=glowmat('w7_dial',(1,.62,.26),.85); ENV['bulb0']=glowmat('w7_bulb0',(1,.34,.05),2.6); ENV['bulb1']=glowmat('w7_bulb1',(1,.50,.14),2.8); ENV['tlamp']=glowmat('w7_tlamp',(1,.44,.10),.25); ENV['pl0']=glowmat('w7_pl0',(1,.26,.07),1.25); ENV['pl1']=glowmat('w7_pl1',(1,.52,.12),1.35); ENV['pl2']=glowmat('w7_pl2',(1,.72,.36),1.25); ENV['moon']=ENV['star']=ENV['lamp']
    for f in(ground7,lake7,clock7,square7,far7,hill7,wild7,mirror7,lamps7): q=time.time(); f(); print(f.__name__,round(time.time()-q,1),flush=True)
