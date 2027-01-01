"""The places of Episode 5. hall9 is Episode 4's throne room, given a door as tall as a tower, fire behind its walls and more chains. battle: the plain outside the fortress. To the north the volcanoes (the infernal battlefield), to the south the ground ends and the crimson abyss begins."""
from world9 import *
from world9 import _img,_dist,_spin,_ss,_vec
from world6 import _pos,_nz,_v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing
import world9
LK=-13.; CE=-120.   # the lake of fire in the north, the sea of mist in the south
CRASH=V((3.,45.,0)); RUIN=V((-9.,-43.5,0)); DY=-70.
def bh(x,y):   # flat where they fight, torn at the rim; mountains to the north, nothing to the south
    x,y=np.asarray(x,float),np.asarray(y,float); r=np.hypot(x,y); z=.16*(fbm(x+50,y+20,.22,4,5)-.5)*2*_ss(r,3,12); rim=_ss(r,39,53)*(1-_ss(r,60,86)); z=z+rim*(9*fbm(x+300,y+80,.055,5,4,True)-1.2); out=_ss(r,58,104); m=fbm(x+900,y+700,.0060,6,3,True); far=_ss(r,170,430); zn=LK-4+10*fbm(x,y,.02,5,9)+far*300*m**1.3; z=z*(1-out)+zn*out
    s=_ss(-y-.10*np.abs(x)+6*np.sin(x*.11)+3*np.sin(x*.31+1),44,58)*(1-_ss(np.abs(x),260,430)); return z*(1-s)+(CE-20)*s+s*(1-s)*4*(-14+16*fbm(x,y,.12,4,2))
def groundmat():
    def fn():
        p,(x,y,z)=_pos(); n=_noise(p,.30,7,.6); n2=_noise(p,2.1,5,.6); t=_val('t'); d=_voro(_v(x+n*2.6,y+n*2.2,z*.6),.095,'DISTANCE_TO_EDGE'); d2_=_voro(_v(x+n*1.4,y-n*1.2,z*.6),.52,'DISTANCE_TO_EDGE'); R_=((x-_val('cx',0.))*(x-_val('cx',0.))+(y-_val('cy',0.))*(y-_val('cy',0.)))**.5; w=_noise(_v(x*.35,y*.35,t*.7),1.2,3,.6)
        s=(_nz()*.75+(n-.5)*1.3).step(.30,.85); c=_mixc(s,_rgb('a',(.023,.021,.026)),_rgb('b',(.128,.113,.122))); c=_mixc(n2.step(.35,.8)*.5,c,_rgb('c',(.050,.042,.048))); ck=1-d.step(.0,.030); ck2=1-d2_.step(.0,.024); c=_mixc((ck*.8+ck2*.45).op('MINIMUM',1.),c,_rgb('j',(.007,.005,.006)))
        lr=_val('lr',0.); lit=_val('lit',0.); on=(lr-R_).step(-1.5,2.5); fr=(1-(R_-lr).abs()/5.).op('MAXIMUM',0.); amb=ck*n.step(.46,.60)*_val('amb',.8)*(.35+w); g=amb+(ck*1.1+ck2*.45*(1-(R_/(lr+1.)).step(.1,.7)))*on*lit*(.45+w*.9)+fr*lit*(ck+ck2*.8+n2*.18)
        u_=(x-_val('sx',0.))*_val('dx',0.)+(y-_val('sy',0.))*_val('dy',1.); v_=((x-_val('sx',0.))*_val('dy',1.)-(y-_val('sy',0.))*_val('dx',0.)).abs(); sc_=(1-(v_+(n-.5)*3.0-.35)/(.4+_val('sw',1.4))).op('MAXIMUM',0.)*u_.step(-.5,1.)*(_val('sl',0.)-u_).step(-.5,2.)*_val('sk',0.); g=g+sc_*1.6   # the furrow a sword leaves
        q=_val('gold',0.)*(1-(R_/_val('gr',60.)).step(.75,1.)); hot=_mixc((g*.8+w*.3).step(.45,1.1),_rgb('r1',(1,.050,.008)),_rgb('r2',(1,.21,.028))); gd=_mixc((g*.8+w*.3).step(.5,1.1),_rgb('g1',(1,.46,.08)),_rgb('g2',(1,.86,.52))); c=_mixc((g*1.4).op('MINIMUM',1.),c,_mixc(q,hot,gd)); c,e=haze(c,g*1.5); return c,n*.8+n2*.35-ck*.55-ck2*.3,e
    return nodesmat('b10_ground',fn,.58)
def domemat():   # the sky as a thing that can be bent. uv: direction
    def fn():
        x,y,z=_attr('uv'); t=_val('t'); b=_val('bend',0.); h=z.op('MAXIMUM',0.)+.16; px,py=x/h,y/h; r_=(px*px+py*py)**.5; px,py=_spin(px,py,(r_+.25).op('LOGARITHM',2.718)*-1.1*_val('sw',.5)+b*2.8/(r_*.9+.35)-t*.02); w=_noise(_v(px*.95,py*.95+t*.035,t*.03),1.25,8,1.1); w2=_noise(_v(px*3.1-t*.05,py*3.1,t*.05+7),1.3,5,.6); k=w*.74+w2*.34; lo=1-z.step(.0,.42)
        c=_mixc(k.step(.36,.56),_rgb('a',(.010,.006,.013)),_rgb('b',(.095,.019,.040))); c=_mixc((k.step(.52,.70)*(.35+lo*.75)).op('MINIMUM',1.),c,_rgb('d',(.66,.085,.028))); c=_mixc(lo*lo*.55,c,_rgb('hz',(.27,.044,.046))); s=y*-1.; ux=x/(s+.0001); uz=z/(s+.0001)-.40; f=s.step(.02,.10); R_=(ux*ux+uz*uz)**.5; cor=(1-(R_-.150).abs()/.050).op('MAXIMUM',0.)**2.; ha=(1-R_/.62).op('MAXIMUM',0.)**2.; di=1-R_.step(.146,.152); mo=_val('moon',1.)*f
        c=_mixc(((ha*.8+cor)*(1-di)*mo).op('MINIMUM',1.),c,_rgb('co',(1,.13,.035))); c=_mixc(di*mo,c,_rgb('di',(.012,.002,.004))); q=_val('gold',0.); lines=(1-(k-.53).abs().step(.0,.022)); c=_mixc((lines*q*1.2*(1-r_.step(1.2,5.))).op('MINIMUM',1.),c,_rgb('gl',(1,.62,.16)))
        return z*0+1.,c,(.42+k.step(.45,.72)*.80+cor*2.4*mo+ha*.7*mo+_val('fl',0.)*k*2.6+lines*q*2.0*(1-r_.step(1.2,5.)))*(1-di*mo*.7)*_val('e',1.)
    m=energy('b10_dome',fn); m.surface_render_method='DITHERED'; return m
def plumemat():   # what a volcano breathes out: soot, lit from below
    def fn(): x,y,z=_attr('uv'); t=_val('t'); w=_noise(_v(x*1.5+z*7,y*2.2-t*.09,z*3+t*.02),1.5,7,1.0); w2=_noise(_v(x*4+z,y*7-t*.8,z),1.4,4,.6); q=1-(x.abs()/(.16+.80*y**.8)); k=q*1.15+(w-.5)*1.5-.12-y.step(.72,1.)*1.3; f=(1-(x.abs()/(.05+.10*y)))+(w2-.5)*1.9-y*4.2; c=_mixc(w.step(.35,.65),_rgb('a',(.018,.010,.012)),_rgb('b',(.12,.034,.030))); c=_mixc((1-y.step(.0,.42))*w.step(.40,.62),c,_rgb('u',(1,.10,.018))); c=_mixc(f.step(.0,.25),c,_rgb('f',(1,.44,.10))); return (k.step(.0,.4)*.94+f.step(.0,.2)).op('MINIMUM',1.),c,.55+(1-y.step(.0,.4))*.9+f.step(.0,.3)*3.
    m=energy('b10_plume',fn); m.surface_render_method='DITHERED'; return m
def battle():
    q=random.Random(510); gm=groundmat(); MV['bgr']=gm; st=nodesmat('b10_stone',lambda:(lambda p,n:(lambda c:(c[0],n,c[1]))(haze(_mixc((_nz()*.5+n*.9).step(.45,1.),_rgb('a',(.030,.022,.026)),_rgb('b',(.135,.098,.098))))))(_pos()[0],_noise(_pos()[0],.40,7,.6)),.62,.05); s2=nodesmat('b10_stone2',lambda:(lambda p,n:(lambda c:(c[0],n,c[1]))(haze(_mixc((_nz()*.5+n*.9).step(.45,1.),_rgb('a',(.052,.038,.040)),_rgb('b',(.200,.150,.140))))))(_pos()[0],_noise(_pos()[0],.8,6,.6)),.7); rk=rockmat('b10_rock',(.019,.015,.018),(.100,.074,.080),0.); ed=mat('b10_edge',(.17,.10,.09),.34,metal=.85)
    win=mat('b10_seam',(1,.075,.014),.4,emit=2.4); fi=mat('b10_fire',(1,.30,.05),.5,emit=4.); ch=nodesmat('b10_chain',lambda:(lambda c:(c[0],None,c[1]))(haze(_rgb('a',(.060,.046,.048)))),.42,.6)
    # ---- the ground
    n=270; u=np.linspace(-1,1,n); xs=np.sign(u)*np.abs(u)**1.95*860; gx,gy=np.meshgrid(xs,xs); gz=bh(gx,gy); sheets('B10Land','battle',np.stack([gx.ravel(),gy.ravel(),gz.ravel()],1),[[j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i] for j in range(n-1) for i in range(n-1)],gm)
    rm=rivmat(); MV['riv10']=rm; P=[]; UV=[]; F_=[]; m_=26   # lake of fire
    for j in range(m_):
        for i in range(m_): x,y=-700+1400*i/(m_-1),-60+900*j/(m_-1); P.append((x,y,LK)); UV.append((0.,y*.05,x*.09))
    sheets('B10Lake','battle',P,[[j*m_+i,j*m_+i+1,(j+1)*m_+i+1,(j+1)*m_+i] for j in range(m_-1) for i in range(m_-1)],rm,UV,shadow=False); sm=seamat(); MV['sea10']=sm; sheets('B10Mist','battle',[(-900,-900,CE),(900,-900,CE),(900,-30,CE),(-900,-30,CE)],[[0,1,2,3]],sm,shadow=False)
    # ---- volcanoes, rivers down their sides, smoke to the roof of the world
    M=C.Mesh(); MV['volc10']=[]; pv=[]; pu=[]; pf=[]
    for k,(x,y,h,r_) in enumerate(((-200,330,210,130),(150,400,250,150),(-20,640,330,210),(400,230,200,130),(-430,160,210,140))):
        nu=44; pr=[(r_,-70),(r_*.66,h*.26),(r_*.40,h*.56),(r_*.22,h*.86),(r_*.17,h),(r_*.12,h*.94)]; vs=[(x+cos(2*pi*i/nu)*a*(1+.11*sin(i*2.6+j)+.08*sin(i*5.1+k)),y+sin(2*pi*i/nu)*a*(1+.11*cos(i*2.2+j)),b*(1+.03*sin(i*3.3+j*2))) for j,(a,b) in enumerate(pr) for i in range(nu)]; M.add(vs+[(x,y,h*.94)],[[j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i] for j in range(5) for i in range(nu)],rk,'x',True); M.add([(x+cos(2*pi*i/16)*r_*.13,y+sin(2*pi*i/16)*r_*.13,h*.955) for i in range(16)],[list(range(16))],fi,'x'); MV['volc10'].append((x,y,h,r_))
        for j in range(5): a=math.atan2(-y,-x)+(j-2)*.42+.2*sin(x+j); M.tube([(x+cos(a+.13*sin(f*7+j))*(r_*.17+(r_*.83)*f**.8),y+sin(a+.13*sin(f*7+j))*(r_*.17+(r_*.83)*f**.8),h*(1-f)**1.45+2.5) for f in np.linspace(0,.9,16)],[2.6-1.2*f for f in np.linspace(0,1,16)],win,'x',n=5)
        d=V((-x,-y,0)).normalized(); s=V((-d.y,d.x,0)); W_=r_*1.9; H_=h*1.75; g_u,g_v,g_f=grid(9,9); i0=len(pv); pv+=[tuple(V((x,y,h*.95))+s*(a*2-1)*W_+V((s.x*b*b*60,s.y*b*b*60,b*H_))) for a,b in zip(g_u,g_v)]; pu+=[(a*2-1,b,k*1.7) for a,b in zip(g_u,g_v)]; pf+=[[i+i0 for i in f] for f in g_f]
    put(M,'B10Volcanoes','battle',shadow=False); MV['plume']=pm=plumemat(); sheets('B10Plumes','battle',pv,pf,pm,pu,False)
    # ---- foreground: boulders and black glass teeth, everywhere but where they need the floor
    M=C.Mesh(); N_=C.Mesh()
    for i in range(210):
        a=q.uniform(0,6.283); r_=q.choice((q.uniform(17,38),q.uniform(36,56),q.uniform(36,56))); x,y=cos(a)*r_,sin(a)*r_; s=q.uniform(.25,.75) if r_<34 else q.uniform(.6,2.6)
        if -y>45 or (V((x,y,0))-RUIN).length<5 or abs(x)<6 and r_<34: continue
        rock(M if i%2 else N_,(x,y,float(bh(x,y))+s*.15),s,q,st,.72)
    for i in range(46):
        a=2*pi*i/46+q.uniform(-.06,.06); r_=q.uniform(43,58); x,y=cos(a)*r_,sin(a)*r_
        if y<-40 or (V((x,y,0))-CRASH).length<11: continue
        h=q.uniform(4,15); z=float(bh(x,y)); [add(N_,horn([(x+j*1.3,y+j*.7,z-2),(x+j*1.6+q.uniform(-1,1),y+j,z+h*.5*(1-.2*j)),(x*1.03+j*2+q.uniform(-2,2),y*1.03+j,z+h*(1-.28*j))],h*.17,0,5,7,.85),(rk,st)[j%2],'x') for j in range(3)]
    put(M,'B10Rocks1','battle'); put(N_,'B10Rocks2','battle')
    # ---- the mountain somebody will be thrown into
    M=C.Mesh(); cx,cy,_=CRASH
    for i,(dx,dy,s,h) in enumerate(((0,3,7.5,9),(-6,5,5.5,6),(6.5,5,6,7),(-2,8,7,13),(4,9,6,16),(-9,9,5,8),(10,10,5,9))): rock(M,(cx+dx,cy+dy,h*.42),s,q,(rk,st)[i%2],1.05); add(M,horn([(cx+dx,cy+dy+1,h*.3),(cx+dx*1.15,cy+dy+2,h*1.05),(cx+dx*1.4,cy+dy+3,h*1.75)],s*.55,.08,7,11,.8),(st,rk)[i%2],'x')
    put(M,'B10Crash','battle')
    # ---- ruins older than the demons: a ring of columns that once held a roof, an arch, a wall with writing
    MV['rune10']=ru=runeglow('b10_runes',(1,.055,.012),(1,.62,.20)); M=C.Mesh(); R=C.Mesh()
    def col(x,y,h,lean=0,r_=1.15):
        z=float(bh(x,y)); i0=len(M.v); lathe(M,(0,0,0),[(r_*1.6,-1),(r_*1.6,.6),(r_*1.15,1.0)]+[(r_*(1+.03*(j%2)),1.0+(h-1)*j/7) for j in range(8)]+[(r_*.5,h+.4)],s2,12,False); [bx(M,(cos(k)*r_*1.02,sin(k)*r_*1.02,h*.5),(.16,.16,h*.86),st,RZ(k),.03) for k in[j*pi/6 for j in range(12)]]; T=Matrix.Translation((x,y,z))@RY(lean); [M.v.__setitem__(i,T@M.v[i]) for i in range(i0,len(M.v))]
    def drum(x,y,yaw,L=2.4,r_=1.15): z=float(bh(x,y)); i0=len(M.v); lathe(M,(0,0,-L/2),[(0,0),(r_,0),(r_,L),(0,L)],s2,12,False); T=Matrix.Translation((x,y,z+r_*.8))@RZ(yaw)@RY(pi/2); [M.v.__setitem__(i,T@M.v[i]) for i in range(i0,len(M.v))]
    for i in range(13):
        a=2*pi*i/13+.35; r_=41+2*sin(i*2.2); x,y=cos(a)*r_,sin(a)*r_
        if (V((x,y,0))-CRASH).length<14 or y<-38: continue
        col(x,y,(13,5,9,3.4,15,7)[i%6],.10*sin(i*3),1.5); i%2 and drum(x*.90,y*.90+2,i*1.3,3.2,1.5)
    rx,ry,_=RUIN; col(rx-5.5,ry-1.5,8.5,-.06,1.2); col(rx-1.8,ry-4.4,12.5,.0,1.2); col(rx+3.6,ry-4.4,12.5,.03,1.2); col(rx+8.0,ry-1.2,4.2,.10,1.2); bx(M,(rx+.9,ry-4.4,13.4),(9.4,2.9,1.7),s2,RY(.03),.2); bx(M,(rx+.9,ry-4.4,14.8),(7.0,2.4,1.1),st,RY(.03),.2); drum(rx+4.6,ry+2.2,.5); drum(rx-4.4,ry+2.6,2.2,2.0); bx(M,(rx+1.2,ry-1.5,.8),(4.8,1.6,1.9),s2,RZ(.08),.2); bx(M,(rx-3.2,ry-1.2,.55),(2.4,1.7,1.4),st,RZ(-.3)@RY(.15),.18)
    f=[]
    for (x0,y0,w,h,yw_) in((-37,24,13,11,.55),(38,17,11,9,-.75)):
        z=float(bh(x0,y0)); m=Matrix.Translation((x0,y0,z))@RZ(yw_)
        for j in range(5):
            for i in range(6):
                if q.random()<(.02,.05,.15,.40,.65)[j]: continue
                bx(M,m@V(((i-2.5)*w/6+(j%2)*.5,0,h/5*(j+.45))),(w/6*.98,2.0,h/5*.97),(st,s2)[(i+j)%2],RZ(yw_)@RY(q.uniform(-.03,.03)),.14)
        R.add([m@V(v) for v in((-w*.42,-1.06,h*.10),(w*.42,-1.06,h*.10),(w*.42,-1.06,h*.62),(-w*.42,-1.06,h*.62))],[[0,1,2,3]],ru,'x'); f+=[(-.8,0,0),(.8,0,0),(.8,0,3),(-.8,0,3)]
    put(M,'B10Ruins','battle'); o=put(R,'B10RuinRunes','battle',shadow=False); attr(o,'uv',f)
    # ---- the statues of whoever ruled before, broken, sinking
    M=C.Mesh(); colossus(M,s2,ed,win); co=static(M,'B10ColK'); co.location=(0,-900,0)
    for i,(x,y,z,yw_,rx_,ry_,s) in enumerate(((-54,72,-11,.55,.10,.20,.92),(60,88,-15,-.6,-.12,-.26,1.05),(58,-6,-9,-1.45,1.28,.25,.62),(-66,-12,-6,1.35,.05,-.17,.80),(-120,170,-20,.4,0,.15,1.5),(130,190,-26,-.5,.1,-.2,1.5))): o=again(co,'battle',(x,y,z),0,s,'B10Col%d'%i); o.rotation_mode='XYZ'; o.rotation_euler=(rx_,ry_,yw_)
    bpy.data.objects.remove(co)
    # ---- chains that hold the land down
    M=C.Mesh(); [linkchain(M,a,b,s,ch,l,w) for a,b,s,l,w in(((-34,44,-1),(-70,112,46),6,2.6,.46),((36,40,-1),(84,130,52),7,2.8,.48),((-44,-14,0),(-96,-60,58),5,2.6,.46),((44,-26,0),(104,-90,64),6,2.8,.48),((-16,52,0),(20,62,1),-3,1.9,.36),((-100,150,30),(-210,250,120),18,6,1.1),((110,160,34),(170,330,150),18,6,1.1),((-24,-46,-2),(-34,-110,30),-6,2.2,.42),((20,-47,-2),(46,-130,44),-6,2.2,.42))]; put(M,'B10Chains','battle',shadow=False)
    # ---- the crimson abyss: rocks with shapes no hand would give them
    fr=[]
    for k in range(5):
        M=C.Mesh(); r_=random.Random(k+300)
        if k<3:   # islands torn out by the roots
            nu=22; R_=(9,13,7)[k]; D=(22,30,20)[k]; vs=[]
            for j in range(9): e=j/8; vs+=[(cos(2*pi*i/nu)*R_*(1-e)**.6*(1+.20*sin(i*1.3+k)+.12*sin(i*2.9+j)),sin(2*pi*i/nu)*R_*(1-e)**.6*(1+.20*cos(i*1.1+k)+.12*cos(i*2.3+j)),-D*e**1.2+(r_.uniform(-1.3,1.3) if 0<j<8 else 0)) for i in range(nu)]
            M.add(vs+[(0,0,.8)],[[j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i][::-1] for j in range(8) for i in range(nu)]+[[i,(i+1)%nu,9*nu] for i in range(nu)],rk,'x'); [add(M,horn([(cos(a)*R_*.6,sin(a)*R_*.6,-1),(cos(a)*R_*.7,sin(a)*R_*.7,5),(cos(a)*R_*.4,sin(a)*R_*.4,r_.uniform(9,17))],1.9,.05,6,11,.8),(st,rk)[j%2],'x') for j,a in enumerate([r_.uniform(0,6.28) for _ in range(6)])]; [M.tube([(cos(a)*R_*.97,sin(a)*R_*.97,.2),(cos(a+.1)*R_*1.02,sin(a+.1)*R_*1.02,-6),(cos(a)*R_*.86,sin(a)*R_*.86,-13)],[.3,.7,.15],win,'x',n=5) for a in(.5+k,2.6+k,4.4+k)]
        elif k==3:   # a ring that broke
            for i in range(17): a=2*pi*i/21; rock(M,(cos(a)*13,r_.uniform(-.8,.8),sin(a)*13),2.7+.7*sin(i*1.7),r_,(rk,st)[i%2],1.)
            for i in range(6): a=2*pi*(17.6+i*.6)/21; rock(M,(cos(a)*(13+i),r_.uniform(-2,2),sin(a)*(13+i)),.8,r_,rk,1.)
        else:   # a spindle, both ends sharp, turned like a screw
            for j in range(3): add(M,horn([(0,0,-2),(2*cos(j*2.1),2*sin(j*2.1),9),(1.2*cos(j*2.1+1),1.2*sin(j*2.1+1),20)],3.0,.10,7,18,.8),(rk,st)[j%2],'x'); add(M,horn([(0,0,2),(2.2*cos(j*2.1),2.2*sin(j*2.1),-10),(1.0*cos(j*2.1-1),1.0*sin(j*2.1-1),-24)],3.2,.10,7,18,.8),rk,'x')
        o=static(M,'B10FrK%d'%k); o.location=(0,-900,0); fr.append(o)
    MV['isl10']=[]
    for i,(x,y,z,k,s) in enumerate(((-30,-78,8,0,1.),(34,-84,16,1,.9),(4,-120,-8,1,1.2),(-62,-120,34,3,1.1),(66,-140,40,4,1.2),(-18,-170,46,2,1.2),(28,-210,66,3,1.6),(-90,-190,10,1,1.8),(100,-200,6,0,2.0),(-130,-260,70,4,2.4),(140,-280,84,2,2.4),(0,-300,20,0,2.6),(-46,-240,86,0,1.3),(62,-90,64,2,.8),(-52,-70,52,4,.7),(-46,86,52,2,1.),(46,110,64,0,1.0),(-10,150,86,4,1.2),(90,60,58,3,.8),(-88,40,62,0,.9))): o=again(fr[k],'battle',(x,y,z),i*1.7,s,'B10Fr%d'%i); o.rotation_mode='XYZ'; o.visible_shadow=False; MV['isl10'].append((o,z,i,i*1.7))
    [bpy.data.objects.remove(o) for o in fr]
    M=C.Mesh()   # the ribs of something that died before there were names, and a road of them to the fortress
    for j,(y,w,h) in enumerate(((-150,74,120),(-235,96,160),(-330,120,200),(-440,150,240))):
        for s in(-1,1): add(M,horn([(s*w*.9,y,CE-10),(s*w*1.25,y-6,CE+h*.55),(s*w*1.05,y+4,CE+h*1.05),(s*w*.45,y+8,CE+h*1.35),(s*w*.12,y+6,CE+h*1.42)],h*.062,.05,9,34,.55),(rk,st)[j%2],'x'); M.tube([(s*w*1.19,y+h*.05,CE+h*.35),(s*w*1.10,y+h*.065,CE+h*.70),(s*w*.92,y+h*.075,CE+h*1.0)],[.9,1.1,.2],win,'x',n=5); [add(M,horn([(s*w*(1.16-.08*i),y,CE+h*(.55+.2*i)),(s*w*(1.42-.05*i),y-4,CE+h*(.66+.22*i)),(s*w*(1.50-.05*i),y-8,CE+h*(.86+.24*i))],h*.022,0,6,9,.8),ed,'x') for i in range(3)]
    put(M,'B10Ribs','battle',shadow=False); wn=nodesmat('b10_win',lambda:(lambda c:(c[0],None,c[1]))(haze(_rgb('a',(1,.14,.025)),_val('k',1.)*2.4,100.,900.,.55)),.5)
    M=C.Mesh(); r_=random.Random(9)   # the fortress, small with distance and still too big
    tw=[]
    for k in range(3): T=C.Mesh(); tower9(T,100,13,k,st,s2,ed,wn,random.Random(k+61)); o=static(T,'B10TowK%d'%k); o.location=(0,-900,0); tw.append(o)
    for i,(x,z,k,s) in enumerate(((0,0,0,2.9),(-52,-14,1,2.0),(54,-14,2,2.1),(-104,-34,2,1.5),(108,-34,0,1.5),(-28,-6,2,2.3),(30,-8,1,2.4),(-160,-50,0,1.1),(166,-50,1,1.2),(-78,-20,0,1.6),(80,-24,1,1.7))): o=again(tw[k],'battle',(x,-560-.06*abs(x)-20*(i%3),z-20),i*.7,s,'B10Tow%d'%i); o.visible_shadow=False
    [bpy.data.objects.remove(o) for o in tw]; rock(M,(0,-575,-95),120,r_,rk,.62); rock(M,(-120,-575,-120),80,r_,rk,.7); rock(M,(130,-575,-120),84,r_,rk,.7); put(M,'B10FortRock','battle',shadow=False)
    def gl(): x,y,z=_attr('uv'); g=_img('glyph.png',_v(x,y,0))[0]; w=_noise(_v(x*4+z*9,y*4,_val('t')*.8+z),1.5,3,.6); return ((g.step(.05,.7))*(.55+w)*_val('al',1.)).op('MINIMUM',1.),_mixc(_val('gold',0.),_mixc(g.step(.55,.95),_rgb('col',(1,.035,.010)),_rgb('core',(1,.36,.10))),_rgb('gc',(1,.70,.24))),(1.1+w)*_val('e',1.7)
    MV['glyph']=m=energy('b10_glyph',gl); P=[]; UV=[]; F_=[]   # words that hang in the air
    for i,(x,y,z,s) in enumerate(((-26,-66,20,7),(30,-72,27,8),(-10,-100,34,10),(12,-130,16,9),(-60,-110,14,11),(58,-120,60,12),(0,-190,64,17),(-86,-170,60,16),(96,-180,40,16),(-34,-150,70,12),(40,-170,90,15),(-50,34,30,6),(52,44,36,7),(-18,84,46,8),(24,96,30,8))):
        d=V((-x,-y,0)).normalized(); r=V((-d.y,d.x,0)); c=V((x,y,z)); i0=len(P); P+=[tuple(c+r*a*s+V((0,0,b*s))) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; UV+=[(0,0,i*1.3),(1,0,i*1.3),(1,1,i*1.3),(0,1,i*1.3)]; F_.append([i0,i0+1,i0+2,i0+3])
    sheets('B10Glyphs','battle',P,F_,m,UV,False)
    # ---- the sky
    MV['dome']=m=domemat(); nu,nv=121,33; u_,v_,f=grid(nu,nv); a=u_*2*pi; e=-.16+(pi/2+.16)*v_; D=np.stack([np.cos(a)*np.cos(e),np.sin(a)*np.cos(e),np.sin(e)],1); sheets('B10Dome','battle',D*980,f,m,D,False)
# ================================================================ the throne room gets its door
def hall10():
    o=bpy.data.objects['H9Walls']; import bmesh; b=bmesh.new(); b.from_mesh(o.data); kill=[]; done=set()
    for v0 in b.verts:   # the old back wall is the one block that is as wide as the hall and does not reach the throne
        if v0 in done: continue
        S_=[v0]; seen={v0}
        while S_:
            for e in S_.pop().link_edges:
                for w in e.verts:
                    if w not in seen: seen.add(w); S_.append(w)
        done|=seen; xs=[v.co.x for v in seen]; ys=[v.co.y for v in seen]
        if min(xs)<-34 and max(xs)>34 and max(ys)<-69: kill.append(seen)
    assert len(kill)==1,[len(k) for k in kill]; seen=kill[0]; bmesh.ops.delete(b,geom=list(seen),context='VERTS'); b.to_mesh(o.data); b.free()
    bk,b2,ed=[bpy.data.materials[n] for n in('h9_black','h9_black2','h9_metal')]; se=mat('h9_seam',(1,.05,.012),.4,emit=1.8); ru=MV['h9run']; M=C.Mesh(); W_,H_=12.5,42.
    [bx(M,(s*(W_+(36-W_)/2),DY-1,35),(36-W_,2.4,72),bk,None,.3) for s in(-1,1)]; bx(M,(0,DY-1,H_+(71-H_)/2),(2*W_,2.4,71-H_),bk,None,.3)
    for s in(-1,1):   # the frame: two horns that meet over it
        lathe(M,(s*(W_+2.2),DY+1.6,0),[(3.4,0),(3.4,1.4),(2.6,2.4),(2.2,5),(1.9,H_-4),(2.8,H_),(3.4,H_+2)],b2,8,False); add(M,horn([(s*(W_+2.2),DY+1.8,H_-1),(s*(W_+5.5),DY+2.6,H_+9),(s*(W_-1),DY+3.2,H_+17),(s*2.2,DY+3.4,H_+18)],2.6,.06,10,30,.6),ed,'x'); [M.tube([(s*(W_+2.2)+2.15*cos(a),DY+1.6+2.15*sin(a),4+8*j) for a in np.linspace(0,2*pi,15)],.20,se,'x',n=5) for j in range(5)]; [add(M,horn([(s*(W_+3.9),DY+2,6+8*j),(s*(W_+6.6),DY+3,8+8*j),(s*(W_+7.0),DY+3.4,12+8*j)],.7,0,6,9,.8),ed,'x') for j in range(5)]
    M.ball((0,DY+3.0,H_+6),2.6,se,'x',(1.5,.6,.6)); [M.tube([(s*x_,DY+.6,H_+1.5),(s*x_*1.1,DY+.6,H_+10),(s*x_*.8,DY+.6,H_+13)],.24,se,'x',n=5) for s in(-1,1) for x_ in(4,7)]; bx(M,(0,DY-1,-.3),(2*W_+4,8,.5),b2,None,.1); put(M,'H10Gate','hall9')
    MV['leaf10']=[]
    for s in(-1,1):   # each leaf: ribs, spikes, half of one face. origin at the hinge
        M=C.Mesh(); w=W_-.15; c=-s*w/2; bx(M,(c,0,H_/2),(w,1.6,H_-.2),mat('h10_iron',(.040,.026,.028),.36,metal=.85),None,.25); [M.tube([(-s*.6,.95,z),(-s*w,.95,z)],.42,ed,'x',n=7) for z in(3,11,19,33,39.5)]; [M.tube([(-s*x_,.9,1),(-s*x_,.9,H_-1)],.26,ed,'x',n=6) for x_ in(1.4,5.0,8.6)]; [add(M,horn([(-s*x_,.8,z),(-s*x_,1.8,z+.1),(-s*x_,2.9,z+.3)],.42,0,6,6,.9),ed,'x') for x_ in(1.4,5.0,8.6) for z in(3,11,19,33,39.5)]
        add(M,horn([(-s*(w-.6),1.0,29.5),(-s*(w-4.5),1.9,31.5),(-s*(w-8.5),2.2,31),(-s*(w-10.6),2.4,35.5)],1.3,.05,8,20,.7),ed,'x'); M.add([V(v) for v in((-s*(w-1.2),1.15,26.2),(-s*(w-5.6),1.15,28.2),(-s*(w-4.8),1.15,26.0),(-s*(w-2.4),1.15,25.0))],[[0,1,2,3],[3,2,1,0]],se,'x'); [M.tube([(-s*(w-.2-1.7*i),1.0,23.6-.2*i),(-s*(w-.6-1.8*i),1.0,21.4+.5*i)],[.5,.05],ed,'x',n=5) for i in range(4)]; M.add([(-s*2.0,1.02,12.5),(-s*8.0,1.02,12.5),(-s*8.0,1.02,17.6),(-s*2.0,1.02,17.6)],[[0,1,2,3],[3,2,1,0]],ru,'x'); n=len(M.v)
        o=put(M,'H10Leaf%d'%s,'hall9',(s*W_,DY-.2,0)); a=np.zeros((n,3)); a[-4:]=[(-.8,s*.6,0),(.8,s*.6,0),(.8,s*.6,2.4),(-.8,s*.6,2.4)]; attr(o,'uv',a); o.rotation_mode='XYZ'; MV['leaf10'].append((o,s))
    def beyond(): x,y,z=_attr('uv'); t=_val('t'); w=_noise(_v(x*2.2,y*1.6-t*.16,t*.08),1.5,6,1.); r_=(x*x*1.2+(y-.32)*(y-.32)*1.5)**.5; return z*0+1.,_mixc((w*.8+(1-r_)*.5).step(.35,.85),_rgb('a',(.12,.004,.006)),_rgb('b',(1,.115,.022))),((1-r_.step(.0,.85))*1.8+w*.5)*_val('e',1.)
    MV['beyond']=m=energy('h10_beyond',beyond); m.surface_render_method='DITHERED'; sheets('H10Beyond','hall9',[(-26,DY-26,-1),(26,DY-26,-1),(26,DY-26,60),(-26,DY-26,60)],[[0,1,2,3]],m,[(-1,0,0),(1,0,0),(1,1,0),(-1,1,0)],False); M=C.Mesh(); bx(M,(0,DY-14,-.41),(40,27,.6),bk,None,.1); [bx(M,(s*15,DY-14,22),(4,26,46),bk,None,.3) for s in(-1,1)]; put(M,'H10Porch','hall9')
    # rivers of fire behind the walls, seen through tall windows
    M=C.Mesh(); rm=rivmat(); MV['h10riv']=rm; P=[]; UV=[]; F_=[]; MV['molt']=[]
    for j in range(8):
        for s in(-1,1):
            y=-44.5+15*j; x=s*34.42; hw=3.6; i0=len(P); P+=[(x,y-hw*a,z) for z,a in((5,1),(15,1),(23,1),(27.5,.62),(30,.06)) for a in(-a,a)]; UV+=[(k_,-z*.18,j*2.+s) for z,a in((5,1),(15,1),(23,1),(27.5,.62),(30,.06)) for k_ in(-.75,.75)]; F_+=[[i0+2*i,i0+2*i+1,i0+2*i+3,i0+2*i+2] for i in range(4)]; MV['molt'].append((x,y,14)); M.tube([(x-s*.3,y-hw-.2,4.6),(x-s*.3,y-hw-.2,23),(x-s*.3,y-hw*.62,28),(x-s*.3,y,30.6),(x-s*.3,y+hw*.62,28),(x-s*.3,y+hw+.2,23),(x-s*.3,y+hw+.2,4.6),(x-s*.3,y-hw-.2,4.6)],.42,ed,'x',n=6); [M.tube([(x-s*.4,y+a*hw,4.8),(x-s*.4,y+a*hw,25)],.13,ed,'x',n=5) for a in(-.33,.33)]
    sheets('H10Lava','hall9',P,F_,rm,UV,False,False); put(M,'H10Frames','hall9'); M=C.Mesh(); [linkchain(M,(x_,y_,66),(x_+.5,y_+.6,z),0.,ed,1.6,.30) for x_,y_,z in((-10,-52,20),(10,-40,26),(-9,-4,24),(9.5,8,20),(-9,34,28),(10,30,30),(0,-60,48))]; [linkchain(M,(-17,y_,50),(17,y_+4,50),9,ed,2.2,.42) for y_ in(-58,-30,0,28)]; put(M,'H10Chains','hall9',shadow=False)
def build10():
    SETS['wood']=[]; MV['wtrees']=[]; MV['seat']=(0,0,0)
    for f in(hall9,hall10,battle): q=time.time(); f(); print(f.__name__,round(time.time()-q,1),flush=True)
