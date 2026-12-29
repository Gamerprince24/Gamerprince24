"""The places of FALLEN STAR. vale: a wooden village between green mountains, Heaven a rumour above the clouds. wood: the ancient forest, its temple, the ring of standing stones, the crater. sky: the clouds a sword falls through.
heaven / throne: the golden city and the hall of the Seven."""
from world4 import *
from world4 import _pos,_nz,_v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing
import world4
from town3 import tiles,rf,GREEN
from town import ENV
# ================================================================ the ancient forest. clearing round (0,2), crater at CR, temple at +Y, standing stones at -X, the tree that will be cut at SPLIT
CR=(0.,9.); STONE=(-25.,-1.); SPLIT=(1.5,-21.)
def fz(x,y):   # flat where people fight, a crater where heaven landed, roots and swells further out
    d=math.hypot(x-CR[0],y-CR[1]); c=-1.5*max(0,1-(d/3.4)**2)+.55*math.exp(-((d-4.3)/.75)**2); r=max(abs(x+8)*.62,abs(y-3)*.8); w=min(1,max(0,(r-15)/14)); return c+w*(1.1*sin(x*.13+1)*cos(y*.11)+.35*sin(x*.41)*sin(y*.37))+max(0,r-34)*.09
def floor_wood():
    def fn():
        p,(x,y,z)=_pos(); n=_noise(p,.35,5,.8); lf=_voro(p,2.6); c=_mixc(_noise(p,5,2).step(.35,.65),_rgb('l1',(.15,.085,.030)),_rgb('l2',(.34,.19,.06))); c=_mixc((lf*1.4).step(.1,.7),c,_rgb('l3',(.075,.050,.026))); c=_mixc((n+_noise(p,1.4,3)*.35-.12).step(.48,.62),c,_mixc(_noise(p,3.1,3),_rgb('m1',(.045,.12,.022)),_rgb('m2',(.16,.26,.05))))
        dx=x-CR[0]; dy=y-CR[1]; d=(dx*dx+dy*dy)**.5; c=_mixc((d+(n-.5)*3.5).step(3.4,6.6),_mixc(n,_rgb('b1',(.018,.014,.012)),_rgb('b2',(.085,.06,.045))),c)
        im=X.nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(W+'/signs/fall.png'); im.image.colorspace_settings.name='Non-Color'; im.extension='CLIP'; X.link(_v(dx/21.+.5,dy/21.+.5,0),im.inputs[0]); s=X(im.outputs[0]).step(.22,.6); heat=_noise(_v(x,y,_val('t')*.7),.9,3); c=_mixc(s*_val('burn',1.),c,_mixc((heat*1.3-.2)*_val('hot',1.),_rgb('g1',(1,.30,.03)),_rgb('g2',(1,.80,.34))))
        return c,n*.6+lf*.5,s*_val('burn2',1.)*(heat*3.2+.6)
    MV['floorm']=nodesmat('w_floor',fn,.95); return MV['floorm']
bark=lambda k=0:_bk(k)
def _bk(k,C_={}):
    if k not in C_:
        def fn(): p,(x,y,z)=_pos(True); n=_noise(_v(x*3.0,y*3.0,z*.45),1.5,6,1.2); g=_noise(p,.55,4); return _mixc((g+_nz()*.35-z*.012).step(.46,.60),_mixc(n.step(.3,.7),_rgb('a',(.050,.032,.022)),_rgb('b',(.26,.17,.105))),_rgb('m',(.085,.17,.035))),n,None
        C_[k]=nodesmat('w_bark%d'%k,fn,.95)
    return C_[k]
def trunk(M,r,R,H,m,lean=0.,half=None,roots=7,n=18):   # an old one: fluted, twisted, standing on its own roots. half: -1 / 1 only that side, with the cut face
    k=15; ph=[r.uniform(0,6) for _ in range(6)]; f=lambda a,z:R*(1-.52*(max(0,z)/H)**.8)*(1+1.05*math.exp(-z/(R*1.15))*(.6+.55*max(0,cos(a*roots/2+ph[0]))**2)+.10*sin(a*5+z*.25+ph[1])+.06*sin(a*9-z*.4+ph[2]))
    ax=lambda z:(lean*(max(0,z)/H)**1.6*H+.35*sin(z*.16+ph[3]),.35*sin(z*.13+ph[4])); zs=[-.6]+[H*(j/(k-1))**1.5 for j in range(1,k)]
    if half is None: A=[2*pi*i/n for i in range(n)]; M.add([(ax(z)[0]+cos(a)*f(a,max(0,z)),ax(z)[1]+sin(a)*f(a,max(0,z)),z) for z in zs for a in A],[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(k-1) for i in range(n)],m,'x',True)
    else:
        A=[-pi/2+pi*i/n if half>0 else pi/2+pi*i/n for i in range(n+1)]; N=n+1; M.add([(ax(z)[0]+cos(a)*f(a,max(0,z)),ax(z)[1]+sin(a)*f(a,max(0,z)),z) for z in zs for a in A],[[j*N+i,j*N+i+1,(j+1)*N+i+1,(j+1)*N+i] for j in range(k-1) for i in range(n)],m,'x',True)
        hw=MV['heartm']; q=random.Random(5); vs=[(ax(z)[0]+(0 if u in(0,1) else half*q.uniform(-.10,.16)*R),ax(z)[1]+lerp(-1,1,u)*f(pi/2 if u>.5 else -pi/2,max(0,z)),z) for z in zs for u in(0,.17,.33,.5,.67,.83,1)]; M.add(vs,[[j*7+i,j*7+i+1,(j+1)*7+i+1,(j+1)*7+i][::half] for j in range(k-1) for i in range(6)],hw,'x')
    return ax
def boughs(M,r,ax,R,H,m,n=7,side=None,q=.62,cs=((.10,.22,.035),(.21,.32,.055),(.050,.13,.028))):
    for i in range(n):
        z=H*(.42+.56*(i+r.random()*.5)/n); a=i*2.4+r.uniform(-.3,.3); a=a if side is None else (r.uniform(-1.2,1.2) if side>0 else pi+r.uniform(-1.2,1.2)); L=(5.2-2.6*i/n)*R*1.0; o=V((*ax(z),z)); e=o+V((cos(a)*L,sin(a)*L,L*.42)); M.tube([o,o.lerp(e,.5)+V((0,0,-.25)),e],[R*.36,R*.22,R*.07],m,'x',n=7); leafcloud(M,e,2.5*R*r.uniform(.85,1.15),260,cs,'w_leaf',r,q*R*.66,(1.15,1.15,.62)); leafcloud(M,o.lerp(e,.62)+V((0,0,.9*R)),1.8*R,150,cs,'w_leaf',r,q*R*.66,(1.1,1.1,.6))
        if i%2==0: [M.tube([e+V((dx,dx*.4,-.6)),e+V((dx+.1,dx*.4,-2.6)),e+V((dx-.1,dx*.5,-4.2-r.random()*2.5))],[.05,.045,.012],mat('w_vine',(.07,.14,.035),.9),'x',n=4) for dx in(-1.1,.2,1.3)]
def rock(M,c,s,r,m,sq=.75):
    n,k=9,6; ph=[r.uniform(0,6) for _ in range(4)]; vs=[]
    for j in range(k):
        e=-pi/2+pi*j/(k-1)
        for i in range(n): a=2*pi*i/n; q=s*(1+.22*sin(a*2+ph[0]+e*2)+.13*sin(a*5+ph[1]-e*3)+r.uniform(-.06,.06)); vs.append((c[0]+cos(a)*cos(e)*q,c[1]+sin(a)*cos(e)*q*.9,c[2]+sin(e)*q*sq))
    M.add(vs,[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(k-1) for i in range(n)],m,'x')
def menhir(M,w,d,h,r,m,cut=1.,jag=0.):   # a standing stone nobody could have carried. cut: how much of it still stands
    n=8; k=9; ph=[r.uniform(0,6) for _ in range(4)]; H=h*cut; zs=[-1.]+[H*j/(k-2) for j in range(k-1)]; f=lambda z:(1-.34*(max(0,z)/h)**1.6)*(1+.05*sin(z*1.1+ph[0])); A=[(.5,-.36),(.5,.36),(.36,.5),(-.36,.5),(-.5,.36),(-.5,-.36),(-.36,-.5),(.36,-.5)]; vs=[(x*w*f(z)+.10*sin(z*1.7+i+ph[1]),y*d*f(z)+.08*sin(z*2.1+i*2+ph[2]),z+(jag*r.uniform(-1,1) if j==k-1 else 0)) for j,z in enumerate(zs) for i,(x,y) in enumerate(A)]
    M.add(vs+[(0,0,H+(.35 if cut==1 else jag*.4))],[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(k-1) for i in range(n)]+[[(k-1)*n+i,(k-1)*n+(i+1)%n,k*n] for i in range(n)],m,'x')
def mossrock(name='w_rock',a=(.15,.16,.17),b=(.38,.37,.35),k=.0):
    def fn(): p,(x,y,z)=_pos(); n=_noise(p,.8,6,.6); return _mixc((_nz()*.75+(n-.5)*1.5+k).step(.42,.62),_mixc(n.step(.25,.75),_rgb('a',a),_rgb('b',b)),_mixc(_noise(p,3,3),_rgb('m1',(.05,.12,.025)),_rgb('m2',(.17,.27,.06)))),n+_noise(p,3.5,3)*.4,None
    return nodesmat(name,fn,.92)
def wood():
    r=random.Random(21); fm=floor_wood(); n=130; L=62; M=C.Mesh(); M.add([(x,y,fz(x,y)) for j in range(n+1) for i in range(n+1) for x,y in[((i/n-.5)*2*L-6,(j/n-.5)*2*L+4)]],[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(n) for i in range(n)],fm,'x',True); put(M,'WoodFloor','wood')
    def hw(): p,(x,y,z)=_pos(True); g=_noise(_v(x*4,y*7,z*.5),1.6,4,.4); e=_val('hot',0.); w=_noise(_v(y*2,z*1.2,_val('t')),1.3,3); return _mixc((e*1.4-w).step(0,.35),_mixc(g,_rgb('a',(.50,.28,.12)),_rgb('b',(.86,.60,.32))),_rgb('g',(1,.62,.16))),g,(e*1.4-w).step(0,.35)*3.5
    MV['heartm']=nodesmat('w_heart',hw,.85)
    ts=[]
    for k,(R_,H) in enumerate(((1.45,30),(1.10,26),(1.85,34))): M=C.Mesh(); ax=trunk(M,random.Random(k+40),R_,H,bark(),.03*(k-1)); boughs(M,random.Random(k+50),ax,R_,H,bark(),8); o=static(M,'OldTree%d'%k); o.location=(0,-900,0); ts.append(o)
    T=[]; q=random.Random(77); ok=lambda x,y:(math.hypot(x-CR[0],(y-3)*.86)>16.5) and not(-36<x<-9 and -11<y<10) and not(abs(x)<11.5 and 8<y<56) and math.hypot(x-SPLIT[0],y-SPLIT[1])>5.5 and all(math.hypot(x-a,y-b)>5.6 for a,b,*_ in T)
    for _ in range(4000):
        a=q.uniform(0,6.283); R_=15+45*q.random()**.75; x,y=-6+cos(a)*R_*1.05,2+sin(a)*R_
        if ok(x,y) and len(T)<92: T.append((x,y,q.randrange(3),q.uniform(0,6.28),q.uniform(.8,1.25)))
    MV['wtrees']=T; [again(ts[k],'wood',(x,y,fz(x,y)-.1),a,s,'Tree%d'%i) for i,(x,y,k,a,s) in enumerate(T)]; [bpy.data.objects.remove(o) for o in ts]
    for nm,h in(('SplitL',-1),('SplitR',1)): M=C.Mesh(); ax=trunk(M,random.Random(61),1.25,27,bark(),0,h); boughs(M,random.Random(62+h),ax,1.25,27,bark(),5,h); o=put(M,nm,'wood',(*SPLIT,fz(*SPLIT)-.05)); o.rotation_mode='XYZ'; MV[nm]=o
    def far():
        x,y,z=_attr('uv'); a=0; w=_noise(_v(x*46,y*.35,0),1.0,3,.3).step(.50,.56); w2=_noise(_v(x*88+7,y*.4,3),1.0,3,.3).step(.52,.60); lf=_noise(_v(x*60,y*9,5),1.4,6,.4); c=_mixc(y.step(.0,.75),_rgb('mist',(.22,.33,.20)),_rgb('dark',(.035,.075,.040))); c=_mixc(w2*.55,c,_rgb('t2',(.075,.10,.065))); c=_mixc(w*.9,c,_rgb('t1',(.040,.045,.032))); c=_mixc((lf+y*.9-.62).step(.30,.36),c,_mixc(lf.step(.4,.7),_rgb('l1',(.020,.060,.020)),_rgb('l2',(.07,.16,.045)))); return c,None,_val('e',.55)
    MV['farm']=fm2=nodesmat('w_far',far,1.); M=C.Mesh(); u,v,f=grid(97,6); M.add([(-6+cos(a*2*pi)*61,3+sin(a*2*pi)*59,-3+b*34) for a,b in zip(u,v)],f,fm2,'x',True); o=put(M,'FarWood','wood',shadow=False); attr(o,'uv',np.stack([u,v,0*u],1))
    # what grows in their shade
    M=C.Mesh(); g=[mat('w_fern%d'%i,c,.85) for i,c in enumerate(((.10,.27,.05),(.19,.36,.07),(.07,.19,.045)))]; clear=lambda x,y:math.hypot(x-CR[0],y-CR[1])<7.5 or (abs(x)<11 and -13<y<8 and q.random()<.88) or (-24<x<-9 and -8<y<6 and q.random()<.9) or (abs(x)<3.4 and y>12)
    for i in range(620):
        x,y=q.uniform(-46,34),q.uniform(-34,40)
        if clear(x,y): continue
        z=fz(x,y); s=q.uniform(.7,1.7); m=g[i%3]
        for k in range(7):
            a=k*.898+q.uniform(-.2,.2); d=V((cos(a),sin(a),0)); w=V((-sin(a),cos(a),0)); P=[V((x,y,z))+d*s*u*1.25+V((0,0,s*(1.25*u-1.05*u*u))) for u in(0,.3,.6,.85,1.05)]; W_=[.03,.30,.26,.14,.0]; M.add([p+w*b*s+V((0,0,-.10*b*s)) for p,b in zip(P,W_)]+P+[p-w*b*s+V((0,0,-.10*b*s)) for p,b in zip(P,W_)],[[j,j+1,6+j,5+j] for j in range(4)]+[[5+j,6+j,11+j,10+j] for j in range(4)],m,'x')
    put(M,'Ferns','wood',shadow=False); M=C.Mesh(); b=[mat('w_blade%d'%i,c,.9) for i,c in enumerate(((.12,.25,.05),(.22,.34,.08),(.30,.33,.11)))]
    for i in range(5200):
        x,y=q.uniform(-40,28),q.uniform(-30,34); d=math.hypot(x-CR[0],y-CR[1])
        if d<6.2 or (abs(x)<9 and -10<y<4 and q.random()<.6): continue
        z=fz(x,y); h=q.uniform(.22,.70); a=q.uniform(0,6.28); l=q.uniform(-.25,.25); M.add([(x-cos(a)*.05,y-sin(a)*.05,z-.03),(x+cos(a)*.05,y+sin(a)*.05,z-.03),(x+l,y+l*.6,z+h)],[[0,1,2]],b[i%3],'x')
        if i%19==0: M.ball((x+l,y+l*.6,z+h),.075,mat('w_flower%d'%(i%2),((.90,.92,1),(1,.86,.50))[i%2],.7,emit=.35),'x',(1,1,.7))
    put(M,'Blades','wood',shadow=False)
    M=C.Mesh(); mr=mossrock(); cap=mat('w_cap',(.72,.30,.12),.6); stem=mat('w_stem',(.80,.74,.60),.8)
    for i in range(130):
        x,y=q.uniform(-44,32),q.uniform(-32,40)
        if math.hypot(x-CR[0],(y-3))<13 or (-22<x<0 and -9<y<8) or (abs(x)<4 and y>8): continue
        rock(M,(x,y,fz(x,y)+.05),q.uniform(.3,1.5),q,mr)
    for x,y,s in((9.5,3,1.5),(11,-4,1.1),(-9.5,10,1.3),(8,13,1.7),(-7.5,14,1.0),(12.5,9,2.1),(-11,-9.5,1.5),(9.5,-10.5,1.4)): rock(M,(x,y,fz(x,y)+.1),s,q,mr); [rock(M,(x+q.uniform(-2,2),y+q.uniform(-2,2),.1),s*.35,q,mr) for _ in range(3)]
    for i in range(16):   # earth thrown out of the crater
        a=i*.393+q.uniform(-.1,.1); R_=q.uniform(4.0,6.4); rock(M,(CR[0]+cos(a)*R_,CR[1]+sin(a)*R_,fz(CR[0]+cos(a)*R_,CR[1]+sin(a)*R_)+.12),q.uniform(.22,.62),q,mat('w_burnt',(.045,.038,.034),.95))
    for (x,y,*_) in T[::4]:
        for j in range(4): a=q.uniform(0,6.28); d=q.uniform(2.6,3.6); X_,Y_=x+cos(a)*d,y+sin(a)*d; h=q.uniform(.25,.6); z=fz(X_,Y_); M.tube([(X_,Y_,z-.1),(X_+.04,Y_,z+h)],.07,stem,'x',n=6); lathe(M,(X_+.04,Y_,z+h-.06),[(.02,.0),(.30*h+.10,.02),(.26*h+.06,.14),(.0,.24)],cap,10)
    i0=len(M.v); M.tube([(-7,0,.9),(-2,.2,1.0),(3,-.1,.95),(8,.1,.8)],[1.0,.92,.85,.7],bark(),'x',n=12); [M.tube([(k_,0,1.4),(k_+.3,.6*s_,2.4),(k_+.2,1.0*s_,3.0)],[.25,.16,.03],bark(),'x',n=6) for k_,s_ in((-3,1),(1.5,-1),(5,1))]; xf(M,i0,(16,-13,fz(16,-13)),.5); put(M,'Stones','wood')
    # the temple: older than the village, older than its own god
    M=C.Mesh(); st=mossrock('w_temple',(.27,.26,.23),(.55,.52,.45),-.12); st2=mossrock('w_temple2',(.20,.20,.19),(.42,.40,.36),.02); y0=31
    for i in range(6): bx(M,(0,y0-6.5+1.15*i,.22+.42*i),(19-1.2*i,1.4,.62),st,RZ(q.uniform(-.01,.01)),.10); [bx(M,(q.uniform(-8,8),y0-6.6+1.15*i,.55+.42*i),(q.uniform(1,2),.9,.10),st2,RZ(q.uniform(-.2,.2)),.05) for _ in range(3)]
    bx(M,(0,y0+8,1.1),(19,16,2.9),st,None,.15); zt=2.55
    for x,h in((-7.6,15),(-4.4,15),(4.4,15),(7.6,6.3)): lathe(M,(x,y0+1.6,zt),[(1.35,0),(1.35,.5),(1.05,.8)]+[((.95-.012*j)*(1+.03*(j%2)),.9+j*(h-2)/10) for j in range(11)]+([(1.0,h-1),(1.45,h-.4),(1.5,h)] if h>10 else [(.5,h-.6)]),st,20)
    for x in(-7.6,-4.4,4.4): lathe(M,(x,y0+13,zt),[(1.35,0),(1.05,.8),(.9,14),(1.45,14.6),(1.5,15)],st2,16)
    bx(M,(-3.1,y0+1.6,zt+15.9),(12.6,2.9,1.8),st,RY(-.012),.12); bx(M,(4.7,y0+1.5,zt+15.6),(3.6,2.8,1.7),st,RY(.10),.12); bx(M,(-2.6,y0+1.6,zt+17.6),(13.4,3.3,1.3),st2,RY(-.012),.12); [bx(M,(-8+1.5*i,y0+.1,zt+17.5),(.7,.5,.9),st,None,.06) for i in range(9)]
    i0=len(M.v); lathe(M,(0,0,0),[(1.0,0),(.95,4),(.86,8),(1.4,8.6),(1.45,9)],st,18); xf(M,i0,(0,0,0),0); [M.v.__setitem__(i,V((9.5,y0-9.5,1.1))+RZ(.5).to_3x3()@(RY(pi/2).to_3x3()@V(M.v[i]))) for i in range(i0,len(M.v))]
    [rock(M,(9+q.uniform(-4,4),y0-6+q.uniform(-4,3),.5),q.uniform(.5,1.3),q,st2) for _ in range(12)]; bx(M,(0,y0+15.4,zt+8.5),(18,1.2,17),st2,None,.1); put(M,'Temple','wood')
    M=C.Mesh(); [ivy_(M,x,y0+.45,zt+w,h,2.6,q) for x,w,h in((-7.6,1,15),(4.4,1,13),(-3,12,5.4),(1,12.5,5))]; put(M,'TempleIvy','wood',shadow=False)
    def rel(): x,y,z=_attr('uv'); m=X.nt.nodes.new('ShaderNodeTexImage'); m.image=bpy.data.images.load(W+'/signs/mark.png'); m.image.colorspace_settings.name='Non-Color'; X.link(_v(x,z,0),m.inputs[0]); a=X(m.outputs[0]).step(.2,.6); return a*(_val('al',.9)*(_noise(_v(x*6,z*6,1),1.5,3).step(.30,.5)*.7+.3)),_mixc(_val('lit',0.),_rgb('col',(.045,.04,.035)),_rgb('gl',(1,.66,.18))),_val('e',.9)
    MV['relief']=rm=energy('w_relief',rel); M=C.Mesh(); M.add([(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[[0,1,2,3]],rm,'x'); o=put(M,'Relief','wood',(0,y0+14.74,zt+8.4),0,6.2,False); attr(o,'uv',[(0,0,0),(1,0,0),(1,0,1),(0,0,1)])   # his sign, on the back wall of the temple. nobody in the village can read it
    # the standing stones
    ms=mossrock('w_menhir',(.17,.18,.20),(.42,.41,.40),-.05); S_=((0,-5.8,2.4,1.6,8.0,.10),(1.2,5.9,2.6,1.7,7.2,-.12),(-2.4,-3.4,2.3,1.5,9.8,.05),(-2.6,3.3,2.5,1.6,9.0,-.05),(2.8,-9.4,2.1,1.4,5.6,.25),(3.4,9.6,2.2,1.5,6.0,-.2))
    M=C.Mesh()
    for dx,dy,w,d,h,a in S_: i0=len(M.v); menhir(M,d,w,h,q,ms); xf(M,i0,(STONE[0]+dx,STONE[1]+dy,0),a)
    [rock(M,(STONE[0]+q.uniform(-4,4),STONE[1]+q.uniform(-11,11),.1),q.uniform(.3,.9),q,ms) for _ in range(20)]; put(M,'Menhirs','wood')
    M=C.Mesh(); menhir(M,2.6,4.6,14.5,random.Random(9),ms); MV['great']=put(M,'Great','wood',(STONE[0]-1.6,STONE[1],0)); M=C.Mesh(); menhir(M,2.6,4.6,14.5,random.Random(9),ms,.34,1.1); [rock(M,(q.uniform(-1.5,3.5),q.uniform(-4.5,4.5),.35),q.uniform(.5,1.5),q,ms,.8) for _ in range(17)]; i0=len(M.v); menhir(M,2.4,4.0,8.0,random.Random(9),ms,.8,.8); [M.v.__setitem__(i,V((-3.6,3.0,1.2))+RZ(.45).to_3x3()@(RY(-1.32).to_3x3()@V(M.v[i]))) for i in range(i0,len(M.v))]; MV['greatb']=put(M,'GreatBroken','woodb',(STONE[0]-1.6,STONE[1],0))
    # light coming down through the leaves
    def sh(): x,y,z=_attr('uv'); q_=1-x.abs()**1.5; n_=_noise(_v(x*2.6+z*9,y*.35,_val('t')*.10),1.7,2); return q_*(n_*1.7-.35)*(y*4).op('MINIMUM',1.)*(1-y*.72)*_val('al',.16)*_facing(.5).op('MAXIMUM',.0)**0,_rgb('col',(1,.90,.62)),_val('e',1.5)
    MV['shaftm']=sm=energy('w_shaft',sh); M=C.Mesh(); uv=[]; nu,nv=7,8; u,v,f=grid(nu,nv)
    for i,(x,y,w) in enumerate(((-3,16,2.6),(6,12,1.8),(-13,7,2.4),(12,-2,2.0),(-20,-9,2.2),(2,24,3.0),(-30,3,2.6),(-8,-17,2.2),(8,-20,2.4),(-16,18,2.6),(18,14,2.4))):
        for k in(0,1): d=V((cos(k*pi/2+i),sin(k*pi/2+i),0)); M.add([V((x,y,0))+V((9,5,30))*float(1-b)*1.0+d*float(a*2-1)*w*(1+.0*b) for a,b in zip(u,v)],f,sm,'x'); uv.append(np.stack([u*2-1,v,0*u+i+.37*k],1))
    o=put(M,'Shafts','wood',shadow=False); attr(o,'uv',np.concatenate(uv))
def ivy_(M,x,y,z0,h,w,r):
    ms=[mat('w_ivy%d'%i,c,.8) for i,c in enumerate(((.07,.20,.05),(.13,.30,.07),(.24,.34,.10)))]
    for i in range(int(16*h)): px=x+r.gauss(0,.30)*w; pz=z0+r.random()*h; z=r.uniform(.20,.42); a=r.uniform(-.7,.7); M.add([(px+cos(a+t)*z*k,y-r.uniform(.05,.5),pz+sin(a+t)*z*k) for t,k in((-1.57,1),(-.5,.7),(.3,.9),(1.57,.6),(2.84,.9),(3.64,.7))],[[0,1,2,3,4,5]],ms[i%3],'x')
# ================================================================ the village in the vale
def vh(x,y): r=math.hypot(x*.9,y-10); return .18*sin(x*.13+1)*cos(y*.11)*min(1,max(0,(abs(x)-5)/4))+(max(0,abs(x)-13)*.22)**1.3+(max(0,y-40)*.10)**1.5-2.6*math.exp(-((x-17.5-1.5*sin(y*.09))/2.6)**4)
def chalet(M,k,w=8,d=7.4,h=3.4):   # stone below, dark wood above, a balcony with flowers, a steep tiled roof
    r=random.Random(k*13+5); st=[mat('c_stone%d'%i,c,.95) for i,c in enumerate(((.46,.43,.38),(.55,.51,.45),(.37,.35,.33)))]; tm=mat('c_beam%d'%(k%2),((.17,.085,.04),(.25,.13,.06))[k%2],.85); pl=[mat('c_plank%d%d'%(k%3,i),tuple(v*q for v in((.42,.24,.12),(.50,.34,.19),(.33,.20,.12))[k%3]),.88) for i,q in enumerate((1,1.18,.84))]; wh=mat('c_lime%d'%(k%2),((.84,.78,.66),(.78,.72,.62))[k%2],.95)
    bx(M,(0,0,h/2),(w-.5,d-.5,h),wh,None,.05); zs=h+.15
    for i in range(int(w*2)+int(d*2)):
        for j in range(3):
            on=i<int(w*2); u=(i+.5*(j%2)+.25)/(w*2) if on else (i-int(w*2)+.5*(j%2)+.25)/(d*2)
            for s in(-1,1): c=((u-.5)*w*.97,s*(d/2-.2),.22+.46*j) if on else (s*(w/2-.2),(u-.5)*d*.97,.22+.46*j); bx(M,c,(r.uniform(.44,.54),.5,r.uniform(.40,.47)) if on else (.5,r.uniform(.44,.54),r.uniform(.40,.47)),st[r.randrange(3)],None,.12)
    for s in(-1,1):   # upper floor: planks, wider than the wall that carries it
        for i in range(int(w/.42)+3): bx(M,(-w/2-.55+.42*i+.02,s*(d/2+.35),zs+1.55),(.40,.18,3.1),pl[r.randrange(3)],None,.03)
        for i in range(int(d/.42)+2): bx(M,(s*(w/2+.45),-d/2-.25+.42*i,zs+1.55),(.18,.40,3.1),pl[r.randrange(3)],None,.03)
        for z in(zs,zs+3.05): bx(M,(0,s*(d/2+.42),z),(w+1.6,.36,.34),tm,None,.07); bx(M,(s*(w/2+.52),0,z),(.36,d+1.5,.34),tm,None,.07)
        for x in(-w/2-.5,w/2+.5): bx(M,(x,s*(d/2+.42),zs+1.5),(.40,.40,3.2),tm,None,.08)
        [M.tube([(x,s*(d/2-.2),h-1.0),(x,s*(d/2+.30),h-.35),(x,s*(d/2+.45),h+.05)],.14,tm,'x',n=6) for x in(-w/2+.4,-w/6,w/6,w/2-.4)]
    z0=zs+3.2; H=(w/2+1.3)*1.10; Lr=d/2+1.6; A=w/2+1.5   # ridge runs front to back: the gable looks at the street
    for s in(-1,1): M.add([(-w/2-.4,s*(d/2+.30),z0),(w/2+.4,s*(d/2+.30),z0),(0,s*(d/2+.30),z0+H*(w/2+.4)/A)],[[0,1,2][::-s]],pl[0],'x'); [bx(M,(x,s*(d/2+.40),z0+.5*H*(1-abs(x)/A)-.15),(.26,.14,H*(1-abs(x)/A)-.3),tm,None,.03) for x in(-w/3,-w/6,0,w/6,w/3)]
    ms=rf((k*2+1)%5) if k!=1 else [mat('c_slate%d'%i,c,.75) for i,c in enumerate(((.20,.23,.29),(.27,.30,.36),(.14,.17,.22)))]
    tiles(M,(A,-Lr,z0-.35),(A,Lr,z0-.35),(0,Lr,z0+H),(0,-Lr,z0+H),11,ms,r,.62); tiles(M,(-A,Lr,z0-.35),(-A,-Lr,z0-.35),(0,-Lr,z0+H),(0,Lr,z0+H),11,ms,r,.62)
    for y in(-Lr,Lr): [M.tube([(s*A*1.03,y,z0-.45),(s*A*.5,y,z0+H*.5-.05),(-s*.45,y,z0+H*1.10)],[.17,.17,.12],tm,'x',n=6) for s in(-1,1)]; M.ball((0,y,z0+H*.80),.20,mat('gold',(1,.62,.12),.25,metal=.9),'x')
    bx(M,(0,0,z0+H+.05),(.34,2*Lr+.1,.34),tm,None,.08)
    yb=-d/2-1.35; bx(M,(0,yb+.35,zs-.05),(w+1.0,1.9,.2),pl[1],None,.04); [bx(M,(-w/2-.3+(w+.6)*i/9,yb-.5,zs+.6),(.13,.13,1.1),tm,None,.03) for i in range(10)]; bx(M,(0,yb-.5,zs+1.15),(w+1.0,.2,.16),tm,None,.04); [M.tube([(x,-d/2+.1,h-1.6),(x,yb-.35,h-.0)],.15,tm,'x',n=6) for x in(-w/2+.3,w/2-.3)]
    for i in range(3): x=-w/3+i*w/3; bx(M,(x,yb-.62,zs+.95),(w/3-.5,.42,.36),pl[2],None,.05); [leafcloud(M,(x+dx,yb-.66,zs+1.25),.42,26,GREEN,'c_bush',r,.20) for dx in(-.55,.1,.7)]; [M.ball((x+r.uniform(-.9,.9),yb-.72-r.uniform(0,.35),zs+1.25+r.uniform(-.2,.42)),.11,mat('c_bloom%d'%((k+i)%4),((.90,.14,.16),(1,.70,.20),(.94,.44,.62),(.96,.94,.90))[(k+i)%4],.7),'x',(1,1,.75)) for _ in range(15)]
    for x in(-w/3+.1,w/3-.1): window5(M,(x,-d/2-.42,zs+1.65),1.25,1.6,tm); window5(M,(x,-d/2+.22,h*.62),1.2,1.35,tm)
    window5(M,(0,-d/2-.34,z0+H*.30),1.0,1.3,tm); [window5(M,(s*(w/2+.52),dy,zs+1.65),1.1,1.5,tm,s) for s in(-1,1) for dy in(-d/4,d/4)]
    bx(M,(0,-d/2+.18,1.55),(1.9,.3,3.0),mat('c_door%d'%(k%3),((.12,.28,.30),(.46,.13,.08),(.20,.26,.12))[k%3],.7),None,.05); M.tube([(-1.05,-d/2+.0,0),(-1.05,-d/2+.0,2.7),(0,-d/2+.0,3.35),(1.05,-d/2+.0,2.7),(1.05,-d/2+.0,0)],.17,tm,'x',n=6); [bx(M,(0,-d/2+.0,z),(1.7,.06,.13),iron(),None,.02) for z in(.7,2.3)]; bx(M,(0,-d/2-.7,.15),(2.6,1.6,.32),st[0],None,.1)
    cx,cy=w/4,d/5; [bx(M,(cx+q*.4,cy+e*.4,z0+H*.35+.5*j),(.76,.76,.47),st[(j+int(q))%3],None,.10) for j in range(9) for q in(-1,1) for e in(-1,1)]; bx(M,(cx,cy,z0+H*.35+4.7),(2.0,2.0,.3),st[2],None,.08); MV.setdefault('chimv',{})[k]=(cx,cy,z0+H*.35+5.0)
    lantern5(M,(1.55,-d/2-.05,2.7))
def window5(M,c,w,h,m,side=0):
    i0=len(M.v); bx(M,(0,0,0),(w,.12,h),winglow,None,.02); [bx(M,(s*w/2,-.08,0),(.14,.16,h+.2),m,None,.02) for s in(-1,0,1)]; [bx(M,(0,-.08,q*h/2),(w+.2,.16,.14),m,None,.02) for q in(-1,.15,1)]; [bx(M,(s*(w/2+.36),-.07,0),(.50,.10,h+.1),mat('c_shut',(.14,.32,.30),.8),RZ(s*.12),.03) for s in(-1,1)]; xf(M,i0,c,0 if not side else side*pi/2)
def lantern5(M,p): x,y,z=p; k=iron(); M.tube([(x,y,z+.5),(x,y-.35,z+.62),(x,y-.6,z+.4)],.035,k,'x',n=5); lathe(M,(x,y-.6,z-.15),[(0,-.02),(.13,0),(.17,.30),(.10,.38),(0,.42)],mat('c_lamp',(1,.70,.34),.4,emit=2.2),8); lathe(M,(x,y-.6,z+.22),[(.24,0),(.05,.18)],k,8)
def gmount(M):   # green shoulders, rock only where it is too steep for grass, snow a long way up
    def fn(): p,(x,y,z)=_pos(); n=_noise(p,.030,7,.4); sl=_nz(); g=_mixc((n*1.1).step(.35,.65),_rgb('g1',(.045,.13,.040)),_rgb('g2',(.20,.33,.085))); g=_mixc(_noise(p,.30,3).step(.50,.60),g,_rgb('g3',(.030,.085,.035))); c=_mixc(_noise(p,.09,5),_rgb('r1',(.20,.21,.24)),_rgb('r2',(.42,.41,.40))); k=(sl+(n-.5)*.7-z*.0016).step(.30,.52); c=_mixc(k,c,g); s=((z+(n-.5)*60)*.01).step(1.55,1.9); c=_mixc(s,c,_rgb('s',(.92,.95,1))); d=(y*.0021).step(.12,.95); return _mixc(d*.42,c,_rgb('haze',(.34,.52,.66))),n,None
    MV['mountm']=m=nodesmat('v5_mount',fn,.95); nu,nv=170,24
    for R0,H,sd,a0 in((74,46,4,.16),(150,118,5,.24),(300,215,6,.0)):
        q=np.random.default_rng(sd); ph=q.uniform(0,6.28,9); vs=[]
        for j in range(nv):
            v=j/(nv-1)
            for i in range(nu): a=-2.3+4.6*i/(nu-1); rid=sum(abs(sin(a*f+ph[k]))*w for k,(f,w) in enumerate(((1.9,.46),(4.3,.27),(10.1,.13),(21.,.06)))); hh=H*(.30+rid)*(1-(.80 if a0 else .15)*math.exp(-((a+.02)/(a0+.14))**2)); w=v**1.15; jag=(abs(sin(a*31+v*7+ph[5]))+abs(sin(a*63-v*13+ph[6])))*.05*H*(v*(1.15-v)); vs.append((sin(a)*(R0+w*R0*.42+jag*2),cos(a)*(R0+w*R0*.42+jag*2)+8,hh*w+jag-5))
        M.add(vs,[[j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i] for j in range(nv-1) for i in range(nu-1)],m,'x',True)
def pine(M,r,s=1): bk=mat('bark',(.18,.1,.06),.9); M.tube([(0,0,-.3),(0,0,9*s)],[.34*s,.08*s],bk,'x',n=7); cs=[mat('v_pine%d'%i,c,.9) for i,c in enumerate(((.045,.15,.07),(.075,.21,.085),(.03,.11,.06)))]; [M.tube([(0,0,(2.0+1.15*k+.55)*s),(cos(a)*(2.6-.38*k)*.6*s,sin(a)*(2.6-.38*k)*.6*s,(2.0+1.15*k+.15)*s),(cos(a)*(2.6-.38*k)*s,sin(a)*(2.6-.38*k)*s,(2.0+1.15*k-.45)*s)],[.34*s,.42*s,.03],cs[(i+k)%3],'x',n=5,flat=.45) for k in range(6) for i,a in enumerate([j*.785+k*.4+r.uniform(-.1,.1) for j in range(8)])]
def vale():
    r=random.Random(31); M=C.Mesh()
    def fn():
        p,(x,y,z)=_pos(); n=_noise(p,.5,5,.6); w=((x+(y*.10).sin()*.7).abs()+(n-.5)*1.8).step(3.9,5.0); pt=_voro(p,1.35); ed=_voro(p,1.35,'DISTANCE_TO_EDGE').step(.03,.12); pv=_mixc(ed,_rgb('gap',(.12,.095,.065)),_mixc(_noise(p,.9,2).step(.3,.7),_rgb('p1',(.36,.32,.27)),_rgb('p2',(.58,.52,.43)))); g=_mixc(_noise(p,.25,3).step(.3,.7),_rgb('g1',(.085,.20,.035)),_rgb('g2',(.24,.36,.08))); g=_mixc(((x-17.5-(y*.09).sin()*1.5).abs()).step(2.4,4.2),_rgb('mud',(.22,.17,.11)),g); return _mixc(w,pv,g),ed*(1-w)*.9+n*.4,None
    n=110; L=74; M.add([(x,y,vh(x,y)) for j in range(n+1) for i in range(n+1) for x,y in[((i/n-.5)*2*L,(j/n-.5)*2*L+22)]],[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(n) for i in range(n)],nodesmat('v5_ground',fn,.93),'x',True); put(M,'ValeGround','vale'); M=C.Mesh(); gmount(M); put(M,'ValeMountains','vale',shadow=False)
    ks=[]
    for k,(w,d,h) in enumerate(((7.6,7.4,3.3),(8.8,7.6,3.5),(6.8,7.0,3.1))): M=C.Mesh(); chalet(M,k,w,d,h); o=static(M,'Chalet%d'%k); o.location=(0,-900,0); ks.append(o)
    MV['chims']=[]
    for i,(k,x,y,a,s) in enumerate(((0,10.6,5,-pi/2,1),(1,-11.2,3,pi/2,1),(2,10.4,16.5,-pi/2-.08,1.05),(0,-10.8,15,pi/2+.08,1),(1,-11.0,27,pi/2,1.05),(2,-10.8,-9,pi/2-.05,1),(1,11.0,-8,-pi/2,1),(0,10.8,28.5,-pi/2-.1,1.1),(2,-11,39,pi/2+.15,1.05),(1,10.6,40,-pi/2-.2,1),(0,-23,10,1.9,1.1),(2,-24,24,1.6,1.1),(1,-24,-6,1.3,1.1),(0,26,12,-1.9,1.05),(2,26,27,-1.6,1.1),(1,27,-3,-1.3,1.05),(2,-2,57,0,1.25),(0,12,55,-.4,1.1),(1,-16,54,.4,1.1),(0,-36,34,1.2,1.1),(1,36,38,-1.3,1.1))):
        again(ks[k],'vale',(x,y,vh(x,y)-.12),a,s); c=RZ(a)@V(MV['chimv'][k]); MV['chims'].append((x+c.x*s,y+c.y*s,vh(x,y)+c.z*s))
    [bpy.data.objects.remove(o) for o in ks]
    M=C.Mesh(); [(lambda i0:(stall5(M,k,r),xf(M,i0,(x,y,vh(x,y)),a)))(len(M.v)) for k,x,y,a in((0,-6.2,9.5,pi/2+.05),(1,6.3,11.5,-pi/2),(2,-6.2,-3.0,pi/2-.05),(3,6.3,22,-pi/2),(4,-6.3,21.5,pi/2))]
    for x,y in((6.0,1.5),(-5.8,2.8),(6.0,-3.4),(-5.8,33)): barrel(M,(x,y,vh(x,y)),1.0); barrel(M,(x+.5,y+1.3,vh(x,y)),.8); pot(M,(x-.2,y-1.4,vh(x,y)),r,.9)
    for x,y in((5.0,6.2),(-5.0,15.5),(5.0,27),(-5.0,-6.5)): bx(M,(x,y,2.6),(.24,.24,5.2),oak(),None,.05); bx(M,(x-.5*(1 if x>0 else -1),y,5.0),(1.3,.16,.16),oak(),None,.04); lathe(M,(x-1.0*(1 if x>0 else -1),y,4.15),[(0,-.02),(.20,0),(.27,.45),(.15,.58),(0,.62)],mat('c_lamp',(1,1,1)),8); lathe(M,(x-1.0*(1 if x>0 else -1),y,4.70),[(.36,0),(.05,.26)],iron(),8)
    # crates of the merchants, a hand cart, sacks of flour
    for x,y,a in((-5.2,6.6,.2),(5.4,14.7,-.2),(-5.3,24.6,.1)): [bx(M,(x+dx,y+dy,.45+dz),(.95,.95,.85),oak2(),RZ(a+dz),.05) for dx,dy,dz in((0,0,0),(1.0*(-1 if x<0 else 1)*-.0,1.05,0),(.05,.5,.9))]; [M.ball((x+dx,y-1.0+dy,.42),.46,mat('c_sack',(.62,.50,.33),.95),'x',(.85,.85,1.1)) for dx,dy in((0,0),(.6,-.3))]
    # the fountain: an angel nobody has seen, seven spouts
    fx,fy=0,33; ws=mossrock('v5_stone',(.40,.38,.35),(.66,.62,.55),-.35); lathe(M,(fx,fy,0),[(3.6,0),(3.7,.3),(3.3,.45),(3.3,1.15),(3.6,1.35),(3.6,1.55),(3.05,1.55),(3.0,.75),(0,.7)],ws,32); lathe(M,(fx,fy,.7),[(1.2,0),(.9,.5),(.62,1.0),(.60,2.4),(1.0,2.7),(1.0,3.0),(0,3.05)],ws,20); M.cyl((fx,fy,1.32),3.05,.05,mat('v5_water',(.10,.30,.36),.06),'x',n=32)
    zf=3.7; M.box((fx,fy,zf+1.9),(1.15,.7,1.2),ws,'x',.1); lathe(M,(fx,fy,zf),[(.95,0),(.80,.6),(.55,1.4)],ws,14); M.box((fx,fy,zf+3.0),(.75,.72,.75),ws,'x',.14); [M.box((fx+s*.80,fy-.35,zf+1.95),(.42,1.1,.42),ws,'x',.08) for s in(-1,1)]; [add(M,horn([(fx+s*.3,fy+.4,zf+2.1),(fx+s*(1.3+.12*i),fy+.7,zf+3.3-.35*i),(fx+s*(2.7-.25*i),fy+.8,zf+4.6-1.0*i)],.36,0,7,14,.7),ws,'x') for s in(-1,1) for i in range(5)]; M.tube([(fx+.55*cos(a),fy+.1,zf+3.75+.14*sin(a)) for a in[i*pi/8 for i in range(17)]],.05,mat('gold',(1,.62,.12),.25,metal=.9),'x',n=6); [M.tube([(fx+cos(a)*.95,fy+sin(a)*.95,3.5),(fx+cos(a)*1.7,fy+sin(a)*1.7,3.3),(fx+cos(a)*2.2,fy+sin(a)*2.2,1.35)],[.05,.07,.10],mat('v5_jet',(.75,.92,1),.1,emit=.25),'x',n=5) for a in[2*pi*i/7 for i in range(7)]]
    put(M,'ValeClutter','vale')
    # pennants across the street
    M=C.Mesh()
    for y,zl,zr in((9,8.2,7.4),(20.5,8.4,8.0),(-5,7.6,8.2),(32,8.0,8.6)):
        P=lambda u:V((-7.2+14.4*u,y+.8*sin(u*3),lerp(zl,zr,u)-1.7*sin(pi*u))); M.tube([P(i/16) for i in range(17)],.035,oak2(),'x',n=4); [M.add([P((i+.1)/15),P((i+.85)/15),(P((i+.5)/15)+V((0,.05*(i%2),-.95)))],[[0,1,2],[2,1,0]],mat('v5_flag%d'%(i%5),((.80,.16,.10),(.95,.70,.20),(.18,.42,.50),(.92,.88,.78),(.42,.20,.44))[i%5],.9),'x') for i in range(15)]
    put(M,'Pennants','vale',shadow=False)
    # the stream, the mill wheel, a bridge
    M=C.Mesh(); ENV.get('fallm') or ENV.__setitem__('fallm',__import__('town3').fallmat()); ny=60; M.add([(17.5+1.5*sin(y*.09)+s*3.0,y,-1.15+max(0,(y-40)*.10)**1.5) for y in[-50+2.4*i for i in range(ny)] for s in(-1,1)],[[2*i,2*i+1,2*i+3,2*i+2] for i in range(ny-1)],mat('v5_stream',(.12,.36,.40),.08),'x'); put(M,'Stream','vale',shadow=False)
    M=C.Mesh(); [bx(M,(0,sin(a)*2.9,cos(a)*2.9),(1.5,.16,1.3),oak2(),RX(-a),.03) for a in[i*pi/6 for i in range(12)]]; [M.tube([(s*.8,sin(a)*2.6,cos(a)*2.6) for a in[i*pi/14 for i in range(29)]],.13,oak(),'x',n=6) for s in(-1,1)]; [bx(M,(0,0,0),(1.4,.2,5.2),oak(),RX(a),.03) for a in(0,1.05,2.1)]; o=put(M,'Wheel','vale',(16.2,9,1.4)); o.rotation_mode='XYZ'; MV['wheel']=o
    # trees: broad ones by the houses, pines climbing the slopes
    ts=[]
    for k in range(2): M=C.Mesh(); oaktree(M,random.Random(k+13),1.0,0); o=static(M,'VOak%d'%k); o.location=(0,-900,0); ts.append(o)
    for k in range(2): M=C.Mesh(); pine(M,random.Random(k+3)); o=static(M,'VPine%d'%k); o.location=(0,-900,0); ts.append(o)
    [again(ts[i%2],'vale',(x,y,vh(x,y)-.2),i*1.3,s) for i,(x,y,s) in enumerate(((7.3,10.2,.62),(-7.4,8.6,.66),(-17,3,1.2),(-17,19,1.3),(17,34,1.2),(-18,33,1.4),(-7.2,33,.8),(7.4,34.5,.8),(20,-12,1.3),(-18,-16,1.4)))]
    q=random.Random(8)
    for i in range(300):
        a=q.uniform(-1.75,1.75); R_=q.uniform(46,82); x,y=sin(a)*R_,cos(a)*R_+6
        if abs(x)<28 and y<48: continue
        z=vh(x,y) if max(abs(x),abs(y-22))<72 else 4; again(ts[2+i%2],'vale',(x,y,z-.3),i,q.uniform(.8,1.7))
    [bpy.data.objects.remove(o) for o in ts]
    M=C.Mesh(); g=[mat('v5_blade%d'%i,c,.9) for i,c in enumerate(((.12,.30,.05),(.24,.40,.09),(.34,.42,.12)))]
    for i in range(5200):
        x=q.uniform(-22,22); y=q.uniform(-26,52)
        if abs(x+.7*sin(y*.10))<4.7 or 6.6<abs(x)<15 and q.random()<.8 or abs(x-17.5)<3: continue
        z=vh(x,y); h=q.uniform(.22,.66); a=q.uniform(0,6.28); l=q.uniform(-.2,.2); M.add([(x-cos(a)*.05,y-sin(a)*.05,z),(x+cos(a)*.05,y+sin(a)*.05,z),(x+l,y+l*.6,z+h)],[[0,1,2]],g[i%3],'x')
        if i%7==0: M.ball((x+l,y+l*.6,z+h),.10,mat('c_bloom%d'%(i%4),(1,1,1),.7),'x',(1,1,.7))
    put(M,'ValeGrass','vale',shadow=False)
    MV['vwash']=[(place('vale',cloth('VWash%d'%i,wool(i*2+1),6,8)),(-7.6,17.2+1.5*i)) for i in range(3)]
def stall5(M,k,r): stall(M,k%5,r); [M.ball((-2.0+.55*i,-1.0,2.42),.24,mat('w5_loaf',(.74,.42,.15),.75),'x',(1.35,.8,.7)) for i in range(4)] if k%2 else [lathe(M,(-2.0+.8*i,-.9,2.03),[(0,0),(.24,.02),(.32,.3),(.18,.55),(.24,.66)],mat('w5_jar%d'%(i%3),((.12,.34,.44),(.66,.30,.12),(.80,.74,.60))[i%3],.3),12) for i in range(5)]; [M.tube([(-2.2+.6*i,-1.7,3.95),(-2.2+.6*i,-1.72,3.3)],[.03,.10],mat('herb%d'%(i%3),((.24,.44,.14),(.70,.24,.16),(.86,.72,.24))[i%3],.8),'x',n=5) for i in range(8)]
# ================================================================ clouds seen from above, something falling through them
def cloudsky():
    def fn(): p,(x,y,z)=_pos(); n=_noise(p,.030,5,.4); return _mixc(((z+30)*.020+(n-.5)*.7+_nz()*.40).step(.20,.95),_rgb('lo',(.34,.36,.52)),_rgb('hi',(1,.93,.82))),None,_val('e',.42)
    MV['skym']=m=nodesmat('k_cloud',fn,1.0); r=random.Random(12); M=C.Mesh(); MV['puff']=[]
    for i in range(46): a=r.uniform(0,6.28); R_=r.uniform(26,46) if i<16 else r.uniform(50,240); puffy(M,(cos(a)*R_,sin(a)*R_,-34-r.uniform(0,14)-R_*.05),r.uniform(12,19)*(1+R_/260),m,r)
    put(M,'SkyClouds','sky',shadow=False); [o.__setattr__('rotation_mode','XYZ') for o in SETS['sky']]
    ks=[]
    for k in range(3): M=C.Mesh(); q=random.Random(k); [puffy(M,(q.uniform(-.75,.75),q.uniform(-.75,.75),q.uniform(-.12,.30)*(j>0)),(.62 if j==0 else q.uniform(.22,.42)),m,q) for j in range(9)]; o=static(M,'Tuft%d'%k); o.location=(0,-900,0); o.visible_shadow=False; ks.append(o)
    MV['tuft']=[again(ks[i%3],'sky',(0,0,-34),i*.8,8) for i in range(40)]; [bpy.data.objects.remove(o) for o in ks]
# ================================================================ the hall of the Seven
ARCH=((1,.78,.30),(1,.16,.06),(.45,.70,1),(1,.97,.82),(.95,.62,.10),(.10,.48,1),(.55,.14,1))   # Seraphiel, Azrael, Valerion, Elyndra, Malachor, Thael, Orion
ORDER=(3,2,4,1,5,0,6); SYM=[(0,37.0)]   # where each sign hangs: Seraphiel's in the middle
def throne():
    r=random.Random(14); w=marble('t5_white',(.92,.89,.85),(.82,.79,.76),(.90,.66,.30),.16,.16); w2=marble('t5_blue',(.60,.68,.82),(.48,.58,.76),(.94,.80,.50),.2,.14); g=mat('t5_gold',(1,.66,.20),.20,metal=.95); g2=mat('t5_gold2',(.62,.36,.09),.32,metal=.9); gl=mat('t5_glow',(1,.80,.42),.4,emit=2.6)
    M=C.Mesh()   # floor: a road of light to the throne
    for j in range(34):
        for i in range(-5,6): bx(M,(i*4.2,-70+4.2*j,-.12),(4.12,4.12,.24),(w,w2)[(i+j)%2] if abs(i)>1 else w,None,.03)
    [bx(M,(s*6.35,0,-.02),(.32,143,.12),g,None,.02) for s in(-1,1)]; [bx(M,(s*22.9,0,-.02),(.6,143,.2),g,None,.02) for s in(-1,1)]; put(M,'HallFloor','throne')
    M=C.Mesh(); fl=[(2.9,0),(2.9,1.0),(2.4,1.6),(2.6,2.2),(2.0,2.8)]+[(1.75-.012*j,3+j*2.6) for j in range(12)]+[(2.0,32.4),(2.7,33.6),(3.2,35.0),(3.2,36)]; lathe(M,(0,0,0),fl,w,24); [M.tube([(cos(a)*1.78,sin(a)*1.78,3.4),(cos(a)*1.66,sin(a)*1.66,31.6)],.13,g,'x',n=5) for a in[2*pi*i/12 for i in range(12)]]; [M.tube([(cos(a)*q,sin(a)*q,z) for a in[i*pi/12 for i in range(25)]],.20,g,'x',n=6) for q,z in((2.75,1.3),(2.3,2.8),(2.5,33.4),(3.25,35.4),(1.95,14.),(1.92,15.0))]; [add(M,horn([(cos(a)*1.9,sin(a)*1.9,30.8),(cos(a)*2.9,sin(a)*2.9,33.0),(cos(a)*3.7,sin(a)*3.7,33.6),(cos(a)*3.5,sin(a)*3.5,32.6)],.42,0,6,12,.6),g,'x') for a in[i*pi/4 for i in range(8)]]; col=static(M,'HallCol'); col.location=(0,-900,0)
    for j in range(9): [again(col,'throne',(s*24,-62+14*j,0),0) for s in(-1,1)]; [again(col,'throne',(s*36,-62+14*j,0),0,(1.1,1.1,1.25)) for s in(-1,1)]
    bpy.data.objects.remove(col)
    M=C.Mesh(); bx(M,(0,0,0),(5,5,3),w,None,.3); pts=lambda R_:[(cos(a)*R_*.5,0,1.5+sin(a)*R_*.9) for a in[pi*i/24 for i in range(25)]]; M.tube([(24*cos(a),0,36+24*sin(a)) for a in[pi*i/28 for i in range(29)]],1.25,w,'x',n=10); [M.tube([(24.0*cos(a)*q,d,36+24*sin(a)*q) for a in[pi*i/28 for i in range(29)]],.26,g,'x',n=6) for q,d in((.955,0),(1,-1.25),(1,1.25))]; rib=static(M,'HallRib'); rib.location=(0,-900,0)
    [again(rib,'throne',(0,-62+14*j,0),0) for j in range(9)]; bpy.data.objects.remove(rib)
    M=C.Mesh()   # long windows between the columns, morning behind them; cornice; vault
    for s in(-1,1):
        bx(M,(s*24,-6,37.2),(6.5,126,2.6),w,None,.3); bx(M,(s*21.2,-6,37.2),(.6,126,.8),g,None,.1); [bx(M,(s*24,-62+3.5*i,39.4),(1.0,1.0,2.2),g2,None,.2) for i in range(33)]
    put(M,'HallCornice','throne')
    def vf(): p,(x,y,z)=_pos(); rr=((x*x+(z-36)*(z-36))**.5); st=_voro(_v(x*.9,y*.9,z*.9),.55).step(.05,.13); return _mixc(st,_rgb('st',(1,.88,.60)),_mixc(_noise(p,.05,4).step(.3,.7),_rgb('a',(.035,.07,.22)),_rgb('b',(.10,.17,.40)))),None,(1-st)*2.2+.10
    M=C.Mesh(); nu,ny=28,20; M.add([(25.2*cos(pi*i/nu),-68+7*j,36+25.2*sin(pi*i/nu)) for j in range(ny) for i in range(nu+1)],[[j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i] for j in range(ny-1) for i in range(nu)],nodesmat('t5_vault',vf,.7),'x',True); put(M,'HallVault','throne',shadow=False)
    # the dais and the throne at (0,58)
    M=C.Mesh(); y0=46
    for i in range(12): bx(M,(0,y0+1.0*i+6,.30+.62*i),(26-1.25*i,13-.0*i,.62),w if i%2 else w2,None,.06); bx(M,(0,y0+1.0*i-.55,.30+.62*i+.24),(26-1.25*i+.1,.16,.12),g,None,.02)
    ty,tz=y0+15.2,7.45; MV['seat']=(0,ty-1.3,tz+2.5); bx(M,(0,ty+2.5,tz-.2),(17,13,1.0),w,None,.1)
    bx(M,(0,ty,tz+1.2),(5.0,4.4,2.4),w,None,.25); bx(M,(0,ty-2.1,tz+2.25),(5.2,.4,.4),g,None,.1); bx(M,(0,ty-.1,tz+2.5),(3.9,3.8,.3),mat('t5_cush',(.16,.24,.52),.85),None,.14)
    for s in(-1,1): bx(M,(s*2.5,ty-.2,tz+3.5),(.95,4.4,.8),w,None,.25); bx(M,(s*2.5,ty-.2,tz+3.98),(1.05,4.5,.2),g,None,.08); lathe(M,(s*2.5,ty-2.1,tz+.0),[(.75,0),(.55,.5),(.42,2.9),(.65,3.4)],g,14); M.ball((s*2.5,ty-2.35,tz+4.25),.55,g,'x')
    n=26; P=[(sin(a)*3.0*(1-.15*(i/n)),tz+2.5+10.5*(i/n)**.8) for i,a in enumerate([.9+.0*k for k in range(n+1)])]; bx(M,(0,ty+2.0,tz+6.6),(4.6,.9,8.8),w,None,.3); bx(M,(0,ty+1.5,tz+6.4),(3.4,.3,7.2),mat('t5_cush',(1,1,1)),None,.12); [M.tube([(s*2.35,ty+1.6,tz+2.6),(s*2.6,ty+1.6,tz+8),(s*1.6,ty+1.6,tz+11.6),(0,ty+1.6,tz+13.6)],[.28,.30,.26,.10],g,'x',n=8) for s in(-1,1)]
    for s in(-1,1):   # wings of beaten gold rise from the back of the throne
        for i in range(13): a=.10+.118*i; L=17-.55*abs(i-3)-.35*i; add(M,horn([(s*1.6,ty+2.3,tz+5.0+.35*(12-i)*.5),(s*(1.6+sin(a)*L*.55),ty+2.9,tz+7+cos(a)*L*.62),(s*(1.6+sin(a)*L),ty+3.3,tz+6.0+cos(a)*L*1.06)],.62,0,7,16,.55),g if i%3 else w,'x')
    M.tube([(8.2*cos(a),ty+3.6,tz+14.5+8.2*sin(a)) for a in[i*pi/36 for i in range(73)]],.26,gl,'x',n=8); M.tube([(9.3*cos(a),ty+3.8,tz+14.5+9.3*sin(a)) for a in[i*pi/36 for i in range(73)]],.42,g,'x',n=8); [add(M,horn([(9.4*cos(a),ty+3.8,tz+14.5+9.4*sin(a)),(12.6*cos(a),ty+3.8,tz+14.5+12.6*sin(a))],.5,0,6,6,1),g,'x') for a in[i*pi/12 for i in range(24)]]
    M.tube([(0,ty+9,0),(0,ty+9,.1)],.1,g,'x',n=4); bx(M,(0,ty+14,30),(58,1.5,64),w2,None,.2); [bx(M,(x,ty+13.1,30),(1.0,.6,62),g,None,.1) for x in(-21,-15.5,15.5,21)]; put(M,'Throne','throne')
    # seven signs above it, asleep
    MV['sym']=[]
    for i in range(7):
        k=ORDER[i]; a=pi*(.5+(i-3)*-.150); x,z=cos(a)*17.6*(1.12 if i!=3 else 1),tz+16.5+sin(a)*19.0+(3.0 if i==3 else 0); R_=3.9 if i==3 else 3.1; M=C.Mesh(); M.tube([(cos(t)*R_*1.06,0,sin(t)*R_*1.06) for t in[j*pi/24 for j in range(49)]],.24,g,'x',n=8); M.cyl((0,.35,0),R_*1.02,.3,mat('t5_disc',(.10,.12,.22),.35,metal=.5),'x',axis='Y',n=48); [add(M,horn([(cos(t)*R_*1.1,0,sin(t)*R_*1.1),(cos(t)*R_*1.38,0,sin(t)*R_*1.38)],.22,0,5,5,1),g,'x') for t in[j*pi/8 for j in range(16)]]; put(M,'SymDisc%d'%i,'throne',(x,ty+11.4,z)); MV['sym'].append((k,(x,ty+11.0,z),R_))
    # statues of the host along the nave, holding light
    M=C.Mesh(); [M.box(c,d,w,'x',.12) for c,d in(((0,0,7.6),(3.2,1.8,3.4)),((0,-.1,10.4),(1.9,1.8,1.9)),((-2.2,-1.0,7.8),(1.1,2.8,1.1)),((2.2,-1.0,7.8),(1.1,2.8,1.1)))]; lathe(M,(0,0,0),[(3.2,0),(3.2,1.4),(2.4,1.7),(2.4,2.4)],g2,20); lathe(M,(0,0,2.4),[(2.3,0),(1.9,2),(1.45,4)],w,18); [add(M,horn([(s*.8,1.0,8.2),(s*(3.0+.2*i),1.6,11.0-.8*i),(s*(5.6-.5*i),1.9,14.6-2.2*i)],.85,0,7,16,.7),w if i%2 else g,'x') for s in(-1,1) for i in range(6)]; M.tube([(1.3*cos(a),.2,12.0+.35*sin(a)) for a in[i*pi/12 for i in range(25)]],.10,gl,'x',n=6); M.tube([(0,-2.6,3.0),(0,-2.6,15)],.16,g,'x',n=7); lathe(M,(0,-2.6,15),[(0,-.1),(.5,.3),(.6,.9),(0,2.0)],gl,10); st=static(M,'Host'); st.location=(0,-900,0)
    [again(st,'throne',(s*16.5,-55+14*j,0),-s*pi/2) for j in range(7) for s in(-1,1)]; bpy.data.objects.remove(st)
    M=C.Mesh(); nu,nv=8,14   # long banners
    for j in range(8):
        for s in(-1,1): x=s*21.0; y=-55+14*j; bl=mat('t5_banner',(.13,.24,.56),.85); u,v,f=grid(nu,nv); M.add([(x-s*.25*sin(b*5+j),y+(a-.5)*3.6,33-15*b+(1.6*abs(a-.5)*2 if b>.99 else 0)) for a,b in zip(u,v)],f,bl,'x',True); M.tube([(x,y-2.1,33.1),(x,y+2.1,33.1)],.14,g,'x',n=6); [M.tube([(x-s*.25*sin(b*5+j)-s*.05,y+e*1.75,33-15*b) for b in[q/13 for q in range(14)]],.07,g,'x',n=4) for e in(-1,1)]
    put(M,'Banners','throne',shadow=False)
    def sh(): x,y,z=_attr('uv'); q_=1-x.abs()**1.4; n_=_noise(_v(x*2.0+z*9,y*.3,_val('t')*.08),1.7,2); return q_*(n_*1.6-.25)*(1-y*.75)*(y*6).op('MINIMUM',1.)*_val('al',.14),_rgb('col',(1,.90,.66)),_val('e',1.6)
    MV['shaft2']=sm=energy('t5_shaft',sh); M=C.Mesh(); uv=[]; u,v,f=grid(7,8)
    for j in range(8):
        for s in(1,): M.add([V((40-62*b,-55+14*j+(a*2-1)*3.4,33-33*b)) for a,b in zip(u,v)],f,sm,'x'); uv.append(np.stack([u*2-1,v,0*u+j*.7],1))
    o=put(M,'HallShafts','throne',shadow=False); attr(o,'uv',np.concatenate(uv))
def build5():
    for f in(wood,vale,cloudsky,heaven,throne): q=time.time(); f(); print(f.__name__,round(time.time()-q,1),flush=True)
