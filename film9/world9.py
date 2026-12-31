"""The places of Episode 4. temple: a fallen temple over the clouds, with the gate asleep under its floor. tunnel: the way through. abyss: the kingdom, from the cliff to the fortress. hall9: where the king sits.
Nothing of the older episodes is built here except the materials they lend."""
from world8 import *
from world8 import _img
from world6 import _pos,_nz,_v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing
import world8
GY=15.; GZ=11.6   # middle of the gate
def _vec(n): m=X.nt.nodes.new('ShaderNodeAttribute'); m.attribute_name=n; return X(m.outputs['Vector'])
def _dist(): m=X.nt.nodes.new('ShaderNodeCameraData'); return X(m.outputs['View Distance'])
def _spin(cx,cy,a): c,s=a.cos(),a.sin(); return cx*c-cy*s,cx*s+cy*c
def sheets(name,at,P,F,m,uv=None,shadow=True,smooth=True): M=C.Mesh(); M.add([tuple(p) for p in P],F,m,'x',smooth); o=put(M,name,at,shadow=shadow); uv is not None and attr(o,'uv',uv); return o
# ================================================================ the temple
def temple():
    q=random.Random(404); wh=oldmarble('p9_white',(.86,.83,.76),(.66,.66,.68),(.30,.28,.25),(.86,.62,.28)); w2=oldmarble('p9_white2',(.68,.67,.66),(.52,.53,.58),(.25,.25,.24),(.80,.56,.26),.14,.03); g=gold8(); MV['rune9']=rn=runeglow('p9_runes',(1,.68,.22),(1,.07,.012)); MV['runeb']=rb=runeglow('p9_runes_b',(1,.68,.22),(1,.07,.012))
    old=world8._pos; world8._pos=lambda obj=False:(_vec('rest'),_attr('rest'))   # the paving remembers where every stone belonged
    try: pv=paving()
    finally: world8._pos=old
    # ---- the floor: fixed stones, and forty that will not stay
    st=1.3; V_=[]; F_=[]; SL_={}
    for i in range(-24,24):
        for j in range(-24,24):
            x,y=i*st,j*st; c=(x+st/2,y+st/2)
            if math.hypot(*c)>30.6: continue
            if -13<=c[0]<13 and 7.8<=c[1]<23.4: SL_.setdefault((int(math.floor(x/2.6+1e-6)),int(math.floor(y/2.6+1e-6))),1); continue
            n=len(V_); V_+=[(x,y,0),(x+st,y,0),(x+st,y+st,0),(x,y+st,0)]; F_.append([n,n+1,n+2,n+3])
    o=sheets('P9Floor','temple',V_,F_,pv,smooth=False); attr(o,'rest',V_)
    S_=[]; M=C.Mesh(); rest=[]
    for a,b in SL_:
        x,y=a*2.6+1.3,b*2.6+1.3; h=q.uniform(.8,1.5); d=1.285; vs=[(sx*d,sy*d,0) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]+[(sx*d*q.uniform(.55,.9),sy*d*q.uniform(.55,.9),-h*q.uniform(.7,1.2)) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]; S_.append((x,y,q.random(),q.random(),q.random())); M.add(vs,[[0,1,2,3]],pv,'x'); n=len(M.v)-8; M.f+=[[n+k,n+4+k,n+4+(k+1)%4,n+(k+1)%4] for k in range(4)]+[[n+7,n+6,n+5,n+4]]; M.mi+=[M.slot(w2)]*5; M.sm+=[False]*5; rest+=[(x+v[0],y+v[1],0) for v in vs]
    o=put(M,'P9Slabs','temple'); attr(o,'rest',rest); MV['slab']=(o,np.array([tuple(v) for v in M.v]).reshape(-1,8,3),np.array(S_))
    M=C.Mesh(); dk=mat('p9_pit',(.030,.024,.030),.95); [M.add(p,[[0,1,2,3]],dk,'x') for p in([(-13,7.8,0),(13,7.8,0),(13,7.8,-34),(-13,7.8,-34)],[(13,23.4,0),(-13,23.4,0),(-13,23.4,-34),(13,23.4,-34)],[(-13,23.4,0),(-13,7.8,0),(-13,7.8,-34),(-13,23.4,-34)],[(13,7.8,0),(13,23.4,0),(13,23.4,-34),(13,7.8,-34)])]; [bx(M,(s*13+s*-.5*q.random(),7.8+15.6*q.random(),-1.5-1.6*k),(1.6,2.6,1.5),(w2,dk)[k%2],RZ(q.uniform(-.2,.2)),.12) for s in(-1,1) for k in range(16)]; put(M,'P9Pit','temple')
    def pit(): p,(x,y,z)=_pos(); w=_noise(_v(x*.3,y*.3,_val('t')*.5),1.2,5,1.2); return _mixc(w.step(.35,.7),_rgb('a',(.10,.004,.006)),_rgb('b',(1,.10,.02))),None,w.step(.3,.8)*_val('k',0.)*5.
    MV['pitm']=pm=nodesmat('p9_pitfire',pit,.9); sheets('P9PitFire','temple',[(-13,7.8,-26),(13,7.8,-26),(13,23.4,-26),(-13,23.4,-26)],[[0,1,2,3]],pm,shadow=False)
    # ---- the sign, cut deep, under broken stone
    def sg_():
        x,y,z=_attr('uv'); p=_vec('uv'); a=_img('symbol.png',_v(x,z,0))[0]; n=_noise(p,9,7,.7); cr=_voro(_v(x+(n-.5)*.10,z+(n-.5)*.10,.3),5.5,'DISTANCE_TO_EDGE'); ck=1-cr.step(.0,.020); f=_noise(p,60,4); r_=((x-.5)*(x-.5)+(z-.5)*(z-.5))**.5*2; go=a.step(.45,.62); k=_val('k',.25); lr=_val('lr',2.); on=(lr-r_).step(0,.18); pu=.80+.20*(r_*9-_val('t')*2.2).sin(); red=_val('red',0.)
        c=_mixc(n.step(.3,.7),_rgb('a',(.40,.375,.34)),_rgb('b',(.66,.62,.56))); c=_mixc(f*.35,c,_rgb('d',(.30,.28,.26))); c=_mixc(go,c,_rgb('g',(.70,.46,.16))); c=_mixc(ck*.95,c,_rgb('k0',(.035,.030,.030))); li=go*(1-ck*.7)*k*on*pu; hal=a.step(.02,.5)*k*.10*on; gl=_mixc(red,_rgb('gl',(1,.60,.14)),_rgb('rl',(1,.045,.010))); e=(li+hal+ck*red*k*.8)*2.6; c=_mixc((li*1.3+hal*2+ck*red*k).op('MINIMUM',1.),c,gl); return c,n*.5+f*.18-ck*1.1-go*.55,e
    MV['symm']=sm=nodesmat('p9_symbol',sg_,.62); n=64; R_=3.3; V_=[(0,0,.035)]+[(cos(2*pi*i/n)*R_*k,sin(2*pi*i/n)*R_*k,.035 if k<1 else .0) for k in(.5,.97,1.02) for i in range(n)]; F_=[[0,1+i,1+(i+1)%n] for i in range(n)]+[[1+k*n+i,1+(k+1)*n+i,1+(k+1)*n+(i+1)%n,1+k*n+(i+1)%n] for k in(0,1) for i in range(n)]; sheets('P9Symbol','temple',V_,F_,sm,[(.5+v[0]/R_/2,0,.5+v[1]/R_/2) for v in V_])
    M=C.Mesh()   # chips and slivers lying over it, moss between them
    for i in range(70): a=q.uniform(0,6.28); r_=R_*math.sqrt(q.uniform(.25,1.5)); s=q.uniform(.03,.20)*(1.8 if i%9==0 else 1); rock(M,(cos(a)*r_,sin(a)*r_,s*.35+.03),s,q,(wh,w2)[i%2],.55)
    [leafcloud(M,(cos(a)*r_,sin(a)*r_,.02),.22,14,((.16,.24,.08),(.24,.32,.12),(.11,.17,.06)),'p9_moss',q,.10,(1,1,.35)) for a,r_ in[(q.uniform(0,6.28),q.uniform(3.0,4.4)) for _ in range(16)]]; put(M,'P9Chips','temple')
    # ---- columns in a ring, the ribs of a dome that let the sky in
    MV['p9col']=[]
    for i in range(16):
        a=2*pi*(i+.5)/16; x,y=cos(a)*27,sin(a)*27+2; h=(19,19,11,19,7,19,19,14,19,5,19,9,19,19,12,19)[i]; M=C.Mesh(); cap=h==19; column6(M,h,wh,w2,q,0,cap,.9); M.tube([(cos(b)*1.36,sin(b)*1.36,2.0) for b in[pi*j/10 for j in range(21)]],.13,g,'x',n=6); o=put(M,'P9Col%d'%i,'temple',(x,y,0),a); MV['p9col'].append((o,x,y,h))
        if not cap and i%2==0: M=C.Mesh(); column6(M,4.,wh,w2,q,.001,True,.9); o=put(M,'P9Up%d'%i,'temple',(x,y,h+3.),a); o.rotation_mode='XYZ'; MV.setdefault('p9float',[]).append((o,h+3.,i))
    M=C.Mesh()
    for i in range(16):
        a0,a1=2*pi*(i+.5)/16,2*pi*(i+1.5)/16; u=[(cos(a)*27,sin(a)*27+2) for a in(a0,a1)]; hs=[MV['p9col'][k%16][3] for k in(i,i+1)]
        if hs[0]==hs[1]==19:
            for z,d_,w_ in((20.6,2.0,3.0),(22.2,1.1,3.6)): bx(M,((u[0][0]+u[1][0])/2,(u[0][1]+u[1][1])/2,z),(math.dist(*u)*1.02,w_,d_),(wh,w2)[z>21],RZ((a0+a1)/2+pi/2),.12)
            M.tube([(u[0][0]*.965,u[0][1]*.965,21.5),(u[1][0]*.965,u[1][1]*.965,21.5)],.16,g,'x',n=6)
        if hs[0]==19 or i in(4,): top=(.62,.95,1,.50,.98,1,.78,.4)[i%8]; [bx(M,(cos(a0)*27*cos(b),sin(a0)*27*cos(b)+2,22.4+sin(b)*19),(2.1,1.7,3.2),(wh,w2)[j%2],RZ(a0)@RY(-b),.14) for j,b in enumerate(np.linspace(.06,1.38*top,int(12*top)))]
    M.tube([(cos(a)*5.2,sin(a)*5.2+2,41.2) for a in[2*pi*i/40 for i in range(27)]],.95,w2,'x',n=9); M.tube([(cos(a)*5.2,sin(a)*5.2+2,40.3) for a in[2*pi*i/40 for i in range(27)]],.22,g,'x',n=6)
    for k in(2,3): R_=27*cos(.42*k); z=22.4+19*sin(.42*k); [M.tube([(cos(a)*R_,sin(a)*R_+2,z) for a in np.linspace(a0,a0+l,14)],.55,(wh,w2)[k%2],'x',n=7) for a0,l in((.6,1.5),(2.6,.9),(3.9,1.7))]
    put(M,'P9Dome','temple')
    # ---- behind the columns: broken walls with arches, stairs, a giant who sank to the waist
    M=C.Mesh()
    for i in range(24):
        a=2*pi*(i+.5)/24
        if i in(17,18,5,6): continue
        x,y=cos(a)*35,sin(a)*35+2; h=q.choice((6,9,13,16,4)); [bx(M,(x+cos(a+pi/2)*(k-1)*3.1,y+sin(a+pi/2)*(k-1)*3.1,1.3+2.6*j),(3.0,2.2,2.5),(wh,w2)[(j+k)%2],RZ(a+pi/2+q.uniform(-.03,.03)),.14) for k in range(3) for j in range(int(h/2.6)+q.randint(0,1)) if not(k==1 and 1<j<4 and i%2)]
    [bx(M,(0,-32.5-1.1*i,-.2-.42*i),(16,1.3,.5),(wh,w2)[i%2],None,.06) for i in range(14)]; [bx(M,(x_*1.0,30.5+1.0*i,.2+.45*i),(9,1.2,.5),(wh,w2)[i%2],None,.06) for x_ in(-19,19) for i in range(9)]
    lathe(M,(0,2,0),[(0,-40),(5,-33),(14,-21),(27,-9),(37,-3),(38.6,-1.0),(38.2,-.05),(30.0,-.04)],w2,56); put(M,'P9Walls','temple')
    M=C.Mesh()
    for x,y,a,h in((-17,-9,.5,8),(18,-12,2.5,7),(20,6,1.5,6),(-21,7,1.2,7)): i0=len(M.v); column6(M,h,wh,w2,q,.001,False); [M.v.__setitem__(i,V((x,y,.95))+RZ(a).to_3x3()@(RY(pi/2+.02).to_3x3()@V(M.v[i]))) for i in range(i0,len(M.v))]
    for i in range(150):
        a=q.uniform(0,6.28); r_=q.uniform(12,30); x,y=cos(a)*r_,sin(a)*r_; w=q.uniform(.25,1.7)
        if abs(x)<14.5 and y>4 or abs(x)<4.5 or math.hypot(x,y)<9: continue
        bx(M,(x,y,w*.16),(w,w*q.uniform(.5,.9),w*q.uniform(.3,.6)),(wh,w2)[i%2],RZ(q.uniform(0,3))@RX(q.uniform(-.35,.35)),.06)
    [leafcloud(M,(cos(a)*r_,sin(a)*r_,.25),q.uniform(.4,1.2),24,((.20,.28,.10),(.30,.36,.14),(.13,.19,.07)),'p9_leaf',q,.30,(1,1,.45)) for a,r_ in[(q.uniform(0,6.28),q.uniform(22,30)) for _ in range(26)] if not(abs(cos(a)*r_)<14 and sin(a)>0)]; put(M,'P9Rubble','temple')
    gs=[]
    for k in(0,1): M=C.Mesh(); guardian(M,k); o=static(M,'P9GuardK%d'%k); [o.data.materials.__setitem__(i,wh) for i,m in enumerate(o.data.materials) if m.name=='g_stone']; o.location=(0,-900,0); gs.append(o)
    [again(gs[k],'temple',(x,y,z),a,s,'P9Guard%d'%i).__setattr__('rotation_euler',(tx,ty,a)) for i,(x,y,z,a,s,k,tx,ty) in enumerate(((-24.5,24,-6,.75,.52,0,.05,.10),(25,23,-11,-.8,.56,1,-.12,-.05),(-31,-8,0,1.75,.50,1,0,0),(32,-6,0,-1.75,.50,0,0,0),(0,47,-4,0,.95,0,0,0)))]; [bpy.data.objects.remove(o) for o in gs]
    # writing on the stones round the middle, asleep until somebody touches the sign
    M=C.Mesh(); f=[]
    for i,(o,x,y,h) in enumerate(MV['p9col']):
        a=math.atan2(y-2,x); d=V((-cos(a),-sin(a),0)); s=V((-d.y,d.x,0)); hh=min(h-1.2,13); c=V((x,y,0))+d*1.30; M.add([c-s*.62+V((0,0,2.6)),c+s*.62+V((0,0,2.6)),c+s*.55+V((0,0,hh)),c-s*.55+V((0,0,hh))],[[0,1,2,3]],rn,'x'); f+=[(-.8,i*.7,0),(.8,i*.7,0),(.8,i*.7,hh/1.5),(-.8,i*.7,hh/1.5)]
    o=put(M,'P9Writing','temple',shadow=False); attr(o,'uv',f)
    # ---- the gate: down there since before there was a floor
    roots=[]; E_=bpy.data.objects.new('GateRoot',None); SC.collection.objects.link(E_); MV['groot']=E_
    def part(M,name,loc=(0,GY,GZ)): o=put(M,name,'temple',loc); o.rotation_mode='XYZ'; o.parent=E_; return o
    bk=nodesmat('p9_black',lambda:(lambda p,n:(_mixc(n.step(.35,.7),_rgb('a',(.030,.027,.034)),_rgb('b',(.10,.092,.105))),n,None))(_pos(True)[0],_noise(_pos(True)[0],1.1,6,.6)),.42,.25); b2=nodesmat('p9_black2',lambda:(lambda p,n:(_mixc(n.step(.3,.7),_rgb('a',(.055,.048,.056)),_rgb('b',(.16,.145,.15))),n,None))(_pos(True)[0],_noise(_pos(True)[0],1.4,6,.6)),.5,.15)
    def gl9(name,a,b):   # signs and seams that wake one after another; z of uv: when
        def fn(): x,y,z=_attr('uv'); t=_val('t'); on=(_val('on',0.)*1.12-z).step(0,.05); fl=(1-((_val('on',0.)*1.12-z)*9-.4).abs()).op('MAXIMUM',0.); return _mixc(on,_rgb('off',(.10,.075,.05)),_mixc(_val('red',0.),_rgb('a',a),_rgb('b',b))),None,(on*(1.9+.5*(t*3+z*40).sin())+fl*7)*_val('e',1.)
        return nodesmat(name,fn,.4)
    MV['gsign']=gm=gl9('p9_gsign',(1,.62,.16),(1,.09,.015)); MV['gseam']=gc=gl9('p9_gseam',(1,.045,.010),(1,.045,.010)); MV['gorn']=go_=gold8()
    def arcblock(M,r0,r1,a0,a1,y0,y1,m,k=5,bv=.0):
        vs=[]; 
        for j in range(k+1): a=a0+(a1-a0)*j/k; vs+=[(cos(a)*r0,y0,sin(a)*r0),(cos(a)*r1,y0+bv,sin(a)*r1),(cos(a)*r1,y1-bv,sin(a)*r1),(cos(a)*r0,y1,sin(a)*r0)]
        M.add(vs,[[4*j+i,4*j+4+i,4*j+4+(i+1)%4,4*j+(i+1)%4] for j in range(k) for i in range(4)]+[[0,1,2,3],[4*k+3,4*k+2,4*k+1,4*k]],m,'x')
    M=C.Mesh(); uvs=[]   # outer frame, does not turn: twenty-four black stones, claws, feet
    for i in range(24): a=2*pi*i/24; arcblock(M,12.2,14.6+.5*(i%2),a+.012,a+2*pi/24-.012,-1.9-.25*(i%2),1.9,(bk,b2)[i%2],4,.35)
    for i in range(12): a=2*pi*(i+.5)/12; c,s=cos(a),sin(a); add(M,horn([(c*14.4,-.6,s*14.4),(c*17.0,-1.4,s*17.0),(c*18.6-s*1.4,-3.2,s*18.6+c*1.4)],1.15,.05,8,18,.7),b2 if i%2 else bk,'x'); add(M,horn([(c*12.4,-1.9,s*12.4),(c*13.4,-2.9,s*13.4),(c*14.6+s*1.2,-3.3,s*14.6-c*1.2)],.5,0,7,14,.8),go_,'x')
    [bx(M,(s*(8+3.6*k),.4,-13.4+1.3*k),(4.4,6.5,4.4+1.2*k),(bk,b2)[k%2],RZ(.05*s),.25) for s in(-1,1) for k in(0,1,2)]; bx(M,(0,.3,-14.0),(17,7,2.4),bk,None,.25); [bx(M,(0,-3.6-1.1*k,-12.35-.42*k),(11+1.6*k,1.3,.55),(b2,bk)[k%2],None,.08) for k in range(4)]; [M.tube([(cos(a)*r_,-1.98,sin(a)*r_) for a in np.linspace(0,2*pi,97)],.16,go_,'x',n=6) for r_ in(12.35,14.4)]; part(M,'GateFrame')
    M=C.Mesh(); f=[]   # crimson in the joints of the frame
    for i in range(24): a=2*pi*i/24; n0=len(M.v); M.tube([(cos(a)*12.3,-2.25,sin(a)*12.3),(cos(a+.03)*13.4,-2.3,sin(a+.03)*13.4),(cos(a)*14.7,-2.2,sin(a)*14.7)],[.10,.15,.07],gc,'x',n=5); f+=[(0,0,((a+pi/2)%(2*pi))/(2*pi))]*(len(M.v)-n0)
    attr(part(M,'GateSeams'),'uv',f)
    M=C.Mesh(); [arcblock(M,10.0,12.05,2*pi*i/32+.006,2*pi*(i+1)/32-.006,-1.35-.15*(i%2),1.3,(b2,bk)[i%2],3,.2) for i in range(32)]; [M.tube([(cos(a)*r_,-1.55,sin(a)*r_) for a in np.linspace(0,2*pi,97)],.11,go_,'x',n=6) for r_ in(10.15,11.9)]; [add(M,horn([(cos(a)*10.1,-1.2,sin(a)*10.1),(cos(a)*9.2,-1.7,sin(a)*9.2),(cos(a+.1)*8.5,-1.4,sin(a+.1)*8.5)],.38,0,6,9,.8),go_ if i%2 else bk,'x') for i,a in enumerate([2*pi*j/16 for j in range(16)])]; ro=part(M,'GateRing')
    M=C.Mesh(); f=[]; r9=random.Random(77)   # sixteen signs on the ring that turns
    for i in range(16):
        a=pi/2-2*pi*i/16; c=V((cos(a)*11.02,-1.72,sin(a)*11.02)); u=V((sin(a),0,-cos(a))); w=V((cos(a),0,sin(a))); n0=len(M.v); P_=[(-.5,-.62),(0,-.62),(.5,-.62),(-.5,0),(0,0),(.5,0),(-.5,.62),(0,.62),(.5,.62)]
        k=[P_[j] for j in r9.sample(range(9),5)]; M.tube([c+u*x_*.95+w*y_ for x_,y_ in k[:3]],.105,gm,'x',n=6); M.tube([c+u*x_*.95+w*y_ for x_,y_ in k[2:5]],.105,gm,'x',n=6); M.tube([c+u*cos(b)*.92+w*sin(b)*.86 for b in np.linspace(.3,5.6+r9.random(),18)],.075,gm,'x',n=5); f+=[(0,0,i/16)]*(len(M.v)-n0)
    o=part(M,'GateSigns',(0,0,0)); o.parent=ro; attr(o,'uv',f); MV['gring']=ro
    M=C.Mesh(); [arcblock(M,9.0,9.85,2*pi*i/20+.05,2*pi*(i+1)/20-.05,-.8,.8,go_ if i%2 else b2,3,.12) for i in range(20)]; [add(M,horn([(cos(a)*9.1,-.3,sin(a)*9.1),(cos(a+.06)*8.3,-.6,sin(a+.06)*8.3),(cos(a+.2)*7.6,-.3,sin(a+.2)*7.6)],.30,0,6,9,.8),go_,'x') for a in[2*pi*j/10 for j in range(10)]]; MV['gring2']=part(M,'GateInner')
    # ---- what is inside the ring: a throat of storm, forty deep
    MV['vort']=[funnel('GateStorm',0),funnel('GateStorm2',1)]; [setattr(o,'parent',E_) for o,_ in MV['vort']]; [setattr(o,'location',(0,GY,GZ)) for o,_ in MV['vort']]
    # ---- beams of daylight
    def sh(): x,y,z=_attr('uv'); q_=1-x.abs()**1.4; n_=_noise(_v(x*2.0+z*9,y*.3,_val('t')*.10),1.7,2); return q_*(n_*1.6-.25)*(1-y*.80)*(y*6).op('MINIMUM',1.)*_val('al',.2),_rgb('col',(1,.90,.70)),_val('e',1.6)
    MV['shaft9']=sm=energy('p9_shaft',sh); M=C.Mesh(); uv=[]; u,v,f=grid(7,8)
    for j,(x,y,w,l) in enumerate(((-9,7,2.6,40),(-2,2,3.4,41),(5,9,2.0,40),(-15,-3,2.4,36),(9,-6,2.8,38),(-6,14,1.6,39),(2,-3,1.5,40))): M.add([(x+20*(1-b)+(a*2-1)*w*.8,y-8*(1-b)+(a*2-1)*w*.6,l*(1-b)) for a,b in zip(u,v)],f,sm,'x'); uv.append(np.stack([u*2-1,v,0*u+j*.7],1))
    o=put(M,'P9Shafts','temple',shadow=False); attr(o,'uv',np.concatenate(uv)); MV['shaft9o']=o
    # ---- and outside: what is left of the city, islands of cloud
    g3=gold8(); win=mat('p9_win',(.55,.62,.75),.4,emit=.4); ts=[]
    for k in range(3): M=C.Mesh(); spire(M,k,(46,58,40)[k],(6.5,6.0,8.0)[k],wh,w2,g3,win,random.Random(k+60),1. if k==2 else 0.); o=static(M,'P9TowK%d'%k); o.location=(0,-900,0); ts.append(o)
    for i,(x,y,z,k,s) in enumerate(((-70,40,-14,0,1.0),(74,52,-18,1,1.1),(-52,96,-20,2,1.2),(46,110,-16,0,1.3),(-104,110,-30,1,1.7),(110,126,-28,2,1.8),(0,170,-26,1,2.2),(-60,-60,-18,1,1.1),(66,-66,-22,2,1.3),(-22,-120,-24,0,1.6),(30,-140,-26,1,1.8))): o=again(ts[k],'temple',(x,y,z),i*1.3,s,'P9Tow%d'%i); o.visible_shadow=False
    [bpy.data.objects.remove(o) for o in ts]; m=nodesmat('p9_cloud',lambda:(_mixc((_nz()*.5+.5+(_noise(_pos()[0],.05,4)-.5)*.6).step(.2,.95),_rgb('lo',(.46,.50,.62)),_rgb('hi',(.96,.92,.86))),None,None),.95); M=C.Mesh(); [puffy(M,(cos(a)*r_,sin(a)*r_+10,z),s,m,q) for a,r_,z,s in[(q.uniform(0,6.28),q.uniform(56,240),q.uniform(-44,-22),q.uniform(9,24)) for _ in range(80)]]; put(M,'P9Clouds','temple',shadow=False)
def swirl(name,back):   # crimson storm, violet cloud, black gaps, gold in the wind; turned by depth so that it drags the eye inwards
    def fn():
        x,y,z=_attr('uv'); t=_val('t'); sp=_val('sp',1.); a=z*_val('tw',5.)-t*sp; X_,Y_=_spin(x,y,a); d=z*_val('dep',4.)+t*sp*_val('in',.55); w=_noise(_v(X_*1.7,Y_*1.7,d),1.35,5,.9); w2=_noise(_v(X_*3.6,Y_*3.6,d*1.5+3),1.6,4,1.3); st=_noise(_v(X_*7.,Y_*7.,d*.6),2.0,2,.4)
        c=_mixc(w.step(.36,.50),_rgb('blk',(.006,.002,.008)),_rgb('vio',(.16,.018,.30))); c=_mixc((w*.7+w2*.4).step(.50,.60),c,_rgb('red',(.62,.010,.014))); c=_mixc((w*.7+w2*.4).step(.62,.70),c,_rgb('hot',(1,.12,.02))); gd=st.step(.70,.78)*(w2).step(.42,.6); c=_mixc(gd,c,_rgb('gold',(1,.66,.22))); e=(.55+(w*.7+w2*.4).step(.5,.75)*2.3+gd*2.6)*_val('e',1.); dp=1-z.step(.55,1.)*.75
        al=1. if back else ((w*.6+w2*.55-_val('gap',.60)).step(.0,.05)*.80)*(1-z*.5); return (al*_val('al',1.) if not back else (z*0+1.)),c,e*dp
    m=energy(name,fn); back and setattr(m,'surface_render_method','DITHERED'); return m
def funnel(name,k,at='temple'):
    nu,nv=73,26; u,v,f=grid(nu,nv); a=u*2*pi; r_=(9.6-(8.0 if k==0 else 6.6)*(1-(1-v)**2.0))*(1 if k==0 else .80); y=v*(40 if k==0 else 26)+(.2 if k==0 else .9); m=swirl(name.lower(),k==0); o=sheets(name,at,np.stack([np.cos(a)*r_,y,np.sin(a)*r_],1),f,m,np.stack([np.cos(a),np.sin(a),v],1),False); k and setm(m,tw=7.,sp=1.7,dep=5.); return o,m
def tunnel():
    MV['tun']=[]
    for k,(R_,tw) in enumerate(((11.,22.),(7.6,-15.))): nu,nv=65,60; u,v,f=grid(nu,nv); a=u*2*pi; wob=1+.10*np.sin(v*40+k); m=swirl('tunnel%d'%k,k==0); setm(m,tw=tw,dep=34.,sp=(1.1,-1.8)[k],e=1.25); k and setm(m,gap=.66); o=sheets('Tunnel%d'%k,'tunnel',np.stack([np.cos(a)*R_*wob+4*np.sin(v*9),-20+v*260,np.sin(a)*R_*wob+3*np.sin(v*7)],1),f,m,np.stack([np.cos(a),np.sin(a),v],1),False); MV['tun'].append((o,m))
def tunp(y): v=(y+20)/260; return V((4*sin(v*9),y,3*sin(v*7)))
# ================================================================ the kingdom
def _vn(x,y,s):   # smooth noise on a lattice
    x,y=np.asarray(x,float),np.asarray(y,float); i,j=np.floor(x).astype(int),np.floor(y).astype(int); a,b=x-i,y-j; a,b=a*a*(3-2*a),b*b*(3-2*b); h=lambda i,j:np.modf(np.abs(np.sin(i*127.1+j*311.7+s*74.7)*43758.5453))[0]; return (h(i,j)*(1-a)+h(i+1,j)*a)*(1-b)+(h(i,j+1)*(1-a)+h(i+1,j+1)*a)*b
def fbm(x,y,sc,o=5,s=0,ridge=False):
    r=0; k=1.; t=0
    for i in range(o): n=_vn(x*sc,y*sc,s+i*7); n=(1-np.abs(n*2-1))**1.6 if ridge else n; r=r+n*k; t+=k; k*=.5; sc*=2.03
    return r/t
SEA9=-62.; FY=250.   # the crimson sea; where the wall of the fortress stands
def _ss(x,a,b): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def rivers(x,y):   # distance from the three rivers of fire
    c=[np.abs(x-(62*np.sin(y*.013+.6)-120-.10*y)),np.abs(x-(150+50*np.sin(y*.016)+.12*y)),np.abs(y-(150+40*np.sin(x*.015+2)))+np.maximum(0,60-np.abs(x))*.5]; return np.minimum(np.minimum(c[0],c[1]),c[2])
def th(x,y):   # the ground of the abyss
    x,y=np.asarray(x,float),np.asarray(y,float); ax=np.abs(x+20*np.sin(y*.012)); m=fbm(x+900,y+700,.0052,6,3,True); hills=fbm(x,y,.013,5,9); far=_ss(ax,85,330)*.9+_ss(y,430,700)*1.0+_ss(-y,140,320)*.7; z=SEA9-9+22*hills*_ss(ax,40,90)+far*250*m**1.35; r=rivers(x,y); z=np.where(z>SEA9,SEA9+(z-SEA9)*_ss(r,7,60)-2.5*(1-_ss(r,4,13)),z)
    f=_ss(np.hypot(x,(y-(FY+75))*.85),150,105); z=z*(1-f)+(-1.2)*f*1.0; return z   # the rock the fortress grew out of
def haze(c,e=None,a=100.,b=640.,mx=.90):   # air you can see: the further, the redder
    k=_dist().step(a,b)*mx; c=_mixc(k,c,_rgb('haze',(.34,.036,.060))); q=k*.52; return c,(q if e is None else e*(1-k*.6)+q)
def rockmat(name='a9_rock',a=(.020,.017,.022),b=(.085,.066,.078),glow=1.):
    def fn():
        p,(x,y,z)=_pos(); n=_noise(p,.055,8,.6); n2=_noise(p,.6,5,.5); s=(_nz()*.8+(n-.5)*1.1).step(.30,.75); c=_mixc(s,_rgb('a',a),_rgb('b',b)); c=_mixc(n2*.4,c,_rgb('c',tuple(.4*q for q in a))); lo=1-(z-SEA9).step(4.,46.); cr=(1-_voro(_v(x+n*9,y+n*9,z),.085,'DISTANCE_TO_EDGE').step(.0,.045))*(n).step(.40,.55); g=cr*lo*glow*_val('k',1.); c,e=haze(_mixc(g,c,_rgb('hot',(1,.11,.014))),g*1.5); return c,n*.8+n2*.35,e
    return nodesmat(name,fn,.72)
def seamat():
    def fn():
        p,(x,y,z)=_pos(); t=_val('t'); w=_noise(_v(x+t*3.2,y-t*2.4,t*.7),.045,6,1.1); w2=_noise(_v(x-t*4.,y,t*1.2+4),.16,5,.8); k=w*.65+w2*.45; c=_mixc(k.step(.42,.56),_rgb('a',(.050,.002,.005)),_rgb('b',(.44,.010,.012))); c=_mixc(k.step(.60,.68),c,_rgb('d',(1,.13,.02))); fo=(1-(k-.585).abs().step(.0,.012)); c=_mixc(fo*.7,c,_rgb('f',(1,.42,.14))); e=k.step(.40,.66)*1.1+k.step(.62,.72)*2.0+fo*.9+.05; c,e=haze(c,e); return c,k,e
    m=nodesmat('a9_sea',fn,.22); return m
def rivmat():
    def fn():
        x,y,z=_attr('uv'); t=_val('t'); n=_noise(_v(x*2.2,y*1.0-t*1.4,z),1.0,5,1.0); n2=_noise(_v(x*5,y*2.6-t*2.6,3),1.2,3,.6); q=1-x.abs()**2.2; k=n*.7+n2*.4+q*.22-.10; c=_mixc(k.step(.42,.52),_rgb('a',(.055,.008,.006)),_rgb('b',(1,.10,.010))); c=_mixc(k.step(.62,.74),c,_rgb('d',(1,.52,.12))); c,e=haze(c,k.step(.42,.7)*3.4+.05); return c,None,e
    return nodesmat('a9_river',fn,.5)
def tower9(M,h,w,k,st,st2,ed,win,q,horns=True):   # black, ribbed, narrow windows with somebody awake behind them, a crown of thorns
    n=(8,6,10)[k%3]; z=0.; r_=w; T_=(3,4,3)[k%3]; lathe(M,(0,0,0),[(w*1.5,-w*2.2),(w*1.35,-.5),(w*1.15,1.0)],st2,n,False)
    for j in range(T_):
        t_=h/T_*(1.2-.13*j); r1=r_*.82; lathe(M,(0,0,z),[(r_*1.12,0),(r_*1.12,t_*.03),(r_,t_*.07),(r1,t_*.86),(r1*1.22,t_*.94),(r1*1.22,t_),(r1*.9,t_)],st,n,False)
        for i in range(n):
            a=2*pi*i/n; c,s=cos(a),sin(a); add(M,horn([(c*r_*1.08,s*r_*1.08,z),(c*(r_+r1)*.56,s*(r_+r1)*.56,z+t_*.5),(c*r1*1.34,s*r1*1.34,z+t_*.92),(c*r1*1.62,s*r1*1.62,z+t_*1.16)],r_*.13,0,5,8,.5),st2,'x'); a+=pi/n; c,s=cos(a),sin(a); rr=(r_+r1)*.5*cos(pi/n)*1.01
            for q_ in range(2 if t_>14 else 1):
                if q.random()<.82: zz=z+t_*(.30+.30*q_); hw=r_*.075; M.add([(c*rr-s*hw,s*rr+c*hw,zz),(c*rr+s*hw,s*rr-c*hw,zz),(c*rr+s*hw,s*rr-c*hw,zz+t_*.13),(c*rr*.995,s*rr*.995,zz+t_*.18),(c*rr-s*hw,s*rr+c*hw,zz+t_*.13)],[[0,1,2,3,4]],win,'x')
        z+=t_; r_=r1*.92
    lathe(M,(0,0,z),[(r_*1.1,0),(r_*.8,h*.05),(r_*.34,h*.20),(.0,h*.42)],st,n,False); horns and [add(M,horn([(cos(a)*r_*1.0,sin(a)*r_*1.0,z-.5),(cos(a)*r_*2.0,sin(a)*r_*2.0,z+h*.07),(cos(a)*r_*1.75,sin(a)*r_*1.75,z+h*.22)],r_*.22,0,6,10,.8),ed,'x') for a in[2*pi*i/(n//2)+.4 for i in range(n//2)]]
def linkchain(M,p,q_,sag_,m,L=4.2,w=.62):   # links as big as houses
    p,q_=V(p),V(q_); n=max(4,int((q_-p).length/(L*1.45))); P_=[p.lerp(q_,i/n)-V((0,0,sag_*4*(i/n)*(1-i/n))) for i in range(n+1)]
    for i in range(n): c=(P_[i]+P_[i+1])/2; d=(P_[i+1]-P_[i]).normalized(); s=d.cross(V((0,0,1))).normalized(); u=s.cross(d); s=s if i%2 else u; M.tube([c+d*cos(a)*L+s*sin(a)*L*.46 for a in np.linspace(0,2*pi,11)],w,m,'x',n=5)
def colossus(M,st,ed,ru):   # a kneeling king of the old world, one fist on his sword. forty high
    B=C.Mesh(); T=lambda p,r,n=11:B.tube(p,r,st,'x',n=n); T([(0,0,14),(0,-.3,21),(0,-.6,27)],[5.4,6.6,5.0],16); B.ball((0,-.4,25.5),6.8,st,'x',(1.2,.72,.72)); T([(0,-.8,28),(0,-1.5,31)],[2.4,2.0]); B.ball((0,-1.7,33.4),2.9,st,'x',(.9,1,1.2)); B.ball((0,0,13),6.0,st,'x',(1.2,.9,.7))
    T([(3.2,-.5,13),(5.2,-9,14.5),(5.4,-9.6,2),(5.6,-12,.8)],[3.0,2.6,2.0,1.5]); T([(-3.2,-.5,12.5),(-5.4,-6.5,3.0),(-5.6,4.5,1.6)],[3.0,2.5,1.7])
    T([(8,-.5,27),(10.8,-4,21),(3.2,-11,20.6)],[2.7,2.1,1.6]); T([(-8,-.5,27),(-10.4,-5,20.5),(-2.4,-11,19.6)],[2.7,2.1,1.6]); [B.ball((s*8.6,-.4,28),3.6,st,'x',(1.1,1,.9)) for s in(-1,1)]; v,f,_=melt(B,.55,4,.5); M.add(v.tolist(),f,st,'x',True)
    for s in(-1,1): add(M,horn([(s*1.8,-1.6,35.4),(s*4.6,-3.2,38),(s*7.2,-2.6,43),(s*6.0,-1.5,48)],1.15,.06,9,24,.7),ed,'x'); [add(M,horn([(s*(7.5+1.6*i),.2+.5*i,30.6-.6*i),(s*(9.6+2.0*i),.4+.6*i,35-1.4*i),(s*(9.4+2.8*i),1+.8*i,39.5-3*i)],1.0,0,7,13,.8),ed,'x') for i in range(3)]; M.ball((s*1.05,-4.3,33.8),.42,ru,'x',(1.4,.7,.6))
    lathe(M,(0,-11.6,0),[(0,-.5),(.6,.5),(1.7,2.5),(1.9,18),(1.9,18.5)],ed,4,False); M.tube([(-4.4,-11.6,19.2),(4.4,-11.6,19.2)],.75,ed,'x',n=8); M.tube([(0,-11.6,19),(0,-11.6,25.6)],.55,st,'x',n=8); M.ball((0,-11.6,26.2),1.0,ru,'x'); M.tube([(0,-13.4,3),(0,-13.5,17.6)],.20,ru,'x',n=5); [M.tube([(s*(1+2.2*i),-6.0+.4*i,22+1.0*i),(s*(1.6+2.0*i),-6.1+.4*i,24.5+.8*i),(s*(1.1+2.2*i),-5.6+.4*i,27)],.18,ru,'x',n=5) for s in(-1,1) for i in range(3)]; bx(M,(0,-3,-1.6),(22,26,3.4),st,None,.4); bx(M,(0,-3,-4.8),(25,29,3.4),st,None,.4)
def folk9(M,p,yaw,r,ms,sc=1.):   # one of the thousands, seen from far away: legs, cloak, arms, horns, eyes and sometimes a spear or a torch
    st,cl,ey,fi=ms; i0=len(M.v); [bx(M,(s*.5,0,1.0),(.9,.95,2),cl,None,.06) for s in(-1,1)]; bx(M,(0,0,3),(2,1,2),st if r.random()<.5 else cl,None,.08); [bx(M,(s*1.45,-.1,3),(.85,.95,2),st,RX(r.uniform(-.3,.3)),.08) for s in(-1,1)]; bx(M,(0,0,4.6),(1.2,1.15,1.15),cl if r.random()<.6 else st,None,.15); k=r.uniform(.5,1.2); [M.tube([(s*.4,0,5.05),(s*(.4+.5*k),-.1,5.4+.3*k),(s*(.35+.4*k),-.1,5.8+.6*k)],[.17,.12,.02],st,'x',n=4) for s in(-1,1)]; M.add([(-.42,-.60,4.55),(.42,-.60,4.55),(.42,-.60,4.78),(-.42,-.60,4.78)],[[0,1,2,3]],ey,'x')
    j=r.random()
    if j<.5: M.tube([(1.5,-.7,.2),(1.5,-.7,7.4)],.09,cl,'x',n=4); M.tube([(1.5,-.7,7.2),(1.5,-.7,8.6)],[.24,.01],st,'x',n=4)
    elif j<.75: M.tube([(-1.5,-.9,3),(-1.5,-1.1,5.6)],.10,cl,'x',n=4); M.ball((-1.5,-1.1,6.0),.42,fi,'x',(.8,.8,1.4))
    R=Matrix.Translation(p)@RZ(yaw)@Matrix.Scale(sc,4)
    for i in range(i0,len(M.v)): M.v[i]=R@M.v[i]
def abyss():
    q=random.Random(666); rk=rockmat(); st=nodesmat('a9_stone',lambda:(lambda p,n:(lambda c:(c[0],n,c[1]))(haze(_mixc(n.step(.35,.7),_rgb('a',(.028,.022,.030)),_rgb('b',(.092,.074,.088))))))(_pos()[0],_noise(_pos()[0],.30,7,.6)),.38,.2); s2=nodesmat('a9_stone2',lambda:(lambda p,n:(lambda c:(c[0],n,c[1]))(haze(_mixc(n.step(.35,.7),_rgb('a',(.050,.036,.044)),_rgb('b',(.15,.115,.125))))))(_pos()[0],_noise(_pos()[0],.45,6,.6)),.5,.1); ed=mat('a9_edge',(.16,.10,.095),.32,metal=.85)
    win=nodesmat('a9_win',lambda:(lambda n:(_mixc(n.step(.4,.6),_rgb('a',(1,.060,.012)),_rgb('b',(1,.30,.05))),None,(1.5+1.6*n)*_val('k',1.)))(_noise(_v(_pos()[1][0]*.2,_pos()[1][1]*.2,_pos()[1][2]*.2+_val('t')*.8),1.3,2)),.5); MV['win9']=win; fi=mat('a9_fire',(1,.30,.05),.5,emit=4.5); ey=mat('a9_eyes',(1,.10,.02),.5,emit=3.); bl=mat('a9_bone',(.34,.27,.24),.7); ch=nodesmat('a9_chain',lambda:(lambda c:(c[0],None,c[1]))(haze(_rgb('a',(.050,.040,.044)))),.42,.6); MV['rune9a']=ra=runeglow('a9_runes',(1,.06,.012),(1,.62,.18))
    # ---- ground
    nx,ny=230,250; xs=np.sign(np.linspace(-1,1,nx))*np.abs(np.linspace(-1,1,nx))**1.5*820; ys=-330+1330*np.linspace(0,1,ny)**1.12; gx,gy=np.meshgrid(xs,ys); gz=th(gx,gy); P_=np.stack([gx.ravel(),gy.ravel(),gz.ravel()],1); F_=[[j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i] for j in range(ny-1) for i in range(nx-1)]; o=sheets('A9Land','abyss',P_,F_,rk,shadow=False)
    sm=seamat(); MV['sea9']=sm; sheets('A9Sea','abyss',[(-900,-420,SEA9),(900,-420,SEA9),(900,1000,SEA9),(-900,1000,SEA9)],[[0,1,2,3]],sm,shadow=False)
    # rivers fall out of the mountains into the sea
    rm=rivmat(); MV['riv9']=rm; M=C.Mesh(); uv=[]
    for k,(w,n) in enumerate(((11,70),(12,70),(9,60))):
        L_=[]
        for i in range(n):
            f=i/(n-1); y=-60+640*f if k<2 else None; x=(62*sin(y*.013+.6)-120-.10*y) if k==0 else (150+50*sin(y*.016)+.12*y) if k==1 else -330+660*f
            if k==2: y=150+40*sin(x*.015+2)
            L_.append((x,y))
        for i,(x,y) in enumerate(L_): a,b=L_[max(0,i-1)],L_[min(n-1,i+1)]; d=V((b[0]-a[0],b[1]-a[1],0)).normalized(); s=V((-d.y,d.x,0)); zz=max(float(th(x,y))+1.8,SEA9+.5); uv+=[(-1,i*.5,k*3.),(0,i*.5,k*3.),(1,i*.5,k*3.)]; M.v+=[V((x,y,zz))-s*w,V((x,y,zz)),V((x,y,zz))+s*w]; M.w+=[{'x':1}]*3
        b0=len(M.v)-3*n; M.f+=[[b0+3*i+j,b0+3*i+j+1,b0+3*i+j+4,b0+3*i+j+3] for i in range(n-1) for j in(0,1)]; M.mi+=[M.slot(rm)]*(2*(n-1)); M.sm+=[True]*(2*(n-1))
    o=put(M,'A9Rivers','abyss',shadow=False); attr(o,'uv',uv)
    # ---- the cliff he comes out on
    M=C.Mesh(); nu,nz=64,16; cr=random.Random(3); of=[cr.uniform(-1,1) for _ in range(nu)]; prof=[(0,.0),(6,.0),(11,.05),(14.5,.15),(16.2,-.6),(16.6,-3),(15.6,-8),(17.2,-15),(16.4,-24),(18.5,-34),(18.0,-46),(23,-60),(30,-76)]; vs=[]
    for j,(r_,z) in enumerate(prof): vs+=[(cos(2*pi*i/nu)*r_*(1+(.07*of[i]+.05*of[(i*3+j*5)%nu]+.06*sin(i*.6+j))*(j>2)),-2+sin(2*pi*i/nu)*r_*(1+(.07*of[i]+.05*of[(i*5+j*3)%nu])*(j>2))*1.0,z+(.10*of[(i*7+j)%nu] if 0<j<4 else 0)) for i in range(nu)]
    M.add(vs,[[j*nu+i,(j+1)*nu+i,(j+1)*nu+(i+1)%nu,j*nu+(i+1)%nu] for j in range(len(prof)-1) for i in range(nu)],rk,'x'); [rock(M,(cos(a)*r_,-2+sin(a)*r_,.15),q.uniform(.3,1.3),q,(st,s2)[i%2],.7) for i,(a,r_) in enumerate([(q.uniform(0,6.28),q.uniform(9.5,15.8)) for _ in range(46)]) if not(abs(cos(a)*r_)<5 and sin(a)>0)]
    [add(M,horn([(cos(a)*r_,-2+sin(a)*r_,-1),(cos(a)*r_*1.03,-2+sin(a)*r_*1.03,h*.6),(cos(a)*r_*.92,-2+sin(a)*r_*.92,h)],h*.16,0,6,9,.9),(st,rk)[i%2],'x') for i,(a,r_,h) in enumerate([(pi+.5+.27*k,14.2+q.uniform(-1,1),q.uniform(3,9)) for k in range(9)])]; put(M,'A9Cliff','abyss')
    # ---- the great bridge: towers with horns, chains for railings
    M=C.Mesh(); y0,y1=12.,FY-62; n=44; hz=lambda f:10*sin(pi*f)*0+ .0
    for i in range(n): a=y0+(y1-y0)*i/n; bx(M,(0,a+(y1-y0)/n/2,-.7),(9.6,(y1-y0)/n*1.0,1.3),(st,s2)[i%2],None,.10); [bx(M,(s*4.7,a+1.6,.7),(.7,1.0,1.7),ed if i%2 else st,None,.08) for s in(-1,1)]; [add(M,horn([(s*4.7,a+1.6,1.4),(s*5.0,a+1.6,2.2),(s*4.7,a+1.6,3.0)],.28,0,5,5,.9),ed,'x') for s in(-1,1)]
    for f in(.26,.50,.74,.98):
        y=y0+(y1-y0)*f
        for s in(-1,1): lathe(M,(s*8.2,y,0),[(5.2,-74),(4.0,-40),(3.0,-6),(3.2,0),(2.6,1),(2.2,24),(2.9,26),(2.9,28)],st,8,False); add(M,horn([(s*8.2,y,27),(s*10.8,y,33),(s*8.2,y,42)],1.6,.05,8,16,.7),ed,'x'); lathe(M,(s*8.2,y,28),[(1.0,0),(1.7,.8),(1.4,1.2)],ed,10); M.ball((s*8.2,y,30.2),1.25,fi,'x',(1,1,1.5)); [M.tube([(s*8.2+2.4*sin(a),y-2.3*cos(a),z) for a in np.linspace(-1.2,1.2,7)],.16,ra if 0 else ed,'x',n=5) for z in(8,16)]
        bx(M,(0,y,20),(14,2.2,3.0),st,None,.3); bx(M,(0,y,-4),(15,5,5),s2,None,.4)
    put(M,'A9Bridge','abyss'); M=C.Mesh(); Y=[y0+(y1-y0)*f for f in(.26,.50,.74,.98)]; [linkchain(M,(s*8.2,a,25),(s*8.2,b,25),13,ch,1.7,.30) for s in(-1,1) for a,b in zip(Y,Y[1:])]; put(M,'A9BridgeChains','abyss',shadow=False)
    # ---- the fortress. everything about it was made to be looked up at
    M=C.Mesh(); W_=[(-96,20),(-62,4),(-34,0),(34,0),(62,4),(96,20)]
    for (xa,ya),(xb,yb) in zip(W_,W_[1:]):
        L=math.hypot(xb-xa,yb-ya); a=math.atan2(yb-ya,xb-xa)
        for j in range(5): bx(M,((xa+xb)/2,FY+(ya+yb)/2+.5*j,3.6+7.2*j),(L+3-1.2*j,9-1.1*j,7.1),(st,s2)[j%2],RZ(a),.35)
        k=int(L/4.6); [bx(M,(xa+(xb-xa)*(i+.5)/k,FY+ya+(yb-ya)*(i+.5)/k-1.4,38.4),(2.3,2.0,3.4),st,RZ(a),.2) for i in range(k)]; [add(M,horn([(xa+(xb-xa)*(i+.5)/(k//2),FY+ya+(yb-ya)*(i+.5)/(k//2)-4.6,2+z),(xa+(xb-xa)*(i+.5)/(k//2),FY+ya+(yb-ya)*(i+.5)/(k//2)-6.6,14+z),(xa+(xb-xa)*(i+.5)/(k//2),FY+ya+(yb-ya)*(i+.5)/(k//2)-4.0,27+z)],1.0,0,5,8,.6),s2,'x') for i in range(k//2) for z in(0,)]
        for i in range(int(L/7)): x_=xa+(xb-xa)*(i+.5)/int(L/7); y_=FY+ya+(yb-ya)*(i+.5)/int(L/7)-4.7; [M.add([(x_-.7,y_+.35*jj,z),(x_+.7,y_+.35*jj,z),(x_+.7,y_+.35*jj,z+3.0),(x_,y_+.35*jj,z+4.2),(x_-.7,y_+.35*jj,z+3.0)],[[0,1,2,3,4]],win,'x') for jj,z in((2.0,17),(3.0,24.5)) if q.random()<.75]
    put(M,'A9Walls','abyss')
    M=C.Mesh()   # the great gate, a mouth
    bx(M,(0,FY-3.5,41),(40,14,8),st,None,.8); [bx(M,(s*15.5,FY-4,20),(9,13,42),(st,s2)[k],None,.6) for k,s in((0,-1),(1,1))]; bx(M,(0,FY+1,17),(23,3,34),mat('a9_gate',(.032,.020,.022),.4,metal=.8),None,.2); [M.tube([(s*(1.2+2.0*i),FY-.9,1),(s*(1.2+2.0*i),FY-.9,33)],.24,ed,'x',n=5) for s in(-1,1) for i in range(5)]; [M.tube([(-11,FY-.8,z),(11,FY-.8,z)],.34,ed,'x',n=6) for z in(6,14,22,30)]; [add(M,horn([(x_,FY-9.8,38.5),(x_*1.02,FY-11.4,33.5),(x_*.94,FY-10.4,28.5+.12*abs(x_))],1.0,0,7,13,.8),bl if i%2 else ed,'x') for i,x_ in enumerate(np.linspace(-10.5,10.5,8))]
    for s in(-1,1): add(M,horn([(s*17,FY-6,43),(s*32,FY-12,50),(s*41,FY-10,68),(s*33,FY-7,88)],4.6,.06,12,34,.7),ed,'x'); M.ball((s*8.6,FY-11,43.4),1.9,win,'x',(1.7,.6,.65)); [M.tube([(s*(4+4.0*i),FY-10.8,37.4+.0*i),(s*(5+4.2*i),FY-11,41),(s*(4+4.2*i),FY-10.8,44.4)],.26,win,'x',n=5) for i in range(1,4)]
    put(M,'A9Gate','abyss')
    # the balcony over the gate, and the keep that goes on up into the storm
    M=C.Mesh(); by=FY-9; bz=49.; lathe(M,(0,by,bz-9),[(1.5,-4),(6,0),(11,5.5),(15.6,8.0),(16.2,8.4),(16.2,9.0),(0,9.0)],s2,24,False); MV['balc']=(0.,by-10.5,bz)
    for i in range(25): a=pi+pi*i/24; x_,y_=cos(a)*15.2,by+sin(a)*15.2; add(M,horn([(x_,y_,bz-.1),(x_*1.05,by+(y_-by)*1.05,bz+1.5),(x_,y_,bz+3.0)],.55,0,6,8,.8),ed if i%2 else st,'x') if abs(x_)>4.6 else bx(M,(x_,y_,bz+.35),(1.5,1.3,.8),st,RZ(a),.1)
    M.tube([(cos(a)*15.4,by+sin(a)*15.4,bz-.6) for a in np.linspace(pi,2*pi,40)],.42,win,'x',n=6); bx(M,(0,by+15,bz+10),(26,14,20),st,None,.6); bx(M,(0,by+7.6,bz+7.5),(9,1.2,15),mat('a9_void',(.004,.003,.004),1.),None,.2); [M.tube([(s*4.8,by+7,bz),(s*5.0,by+7,bz+12),(s*2.8,by+7,bz+17.5),(0,by+7,bz+20.5)],.55,win,'x',n=7) for s in(-1,1)]; [lathe(M,(s*10,by+4,bz),[(1.6,0),(1.0,.8),(.7,4.4),(1.9,5.4),(2.1,6.2),(1.5,6.2)],ed,10) for s in(-1,1)]; [M.ball((s*10,by+4,bz+7.2),1.5,fi,'x',(1,1,1.5)) for s in(-1,1)]; MV['brazb']=[(s*10,by+4,bz+6.4) for s in(-1,1)]; put(M,'A9Balcony','abyss')
    kp=[]
    for k in range(3): M=C.Mesh(); tower9(M,100,13,k,st,s2,ed,win,random.Random(k+11)); o=static(M,'A9TowK%d'%k); o.location=(0,-900,0); kp.append(o)
    MV['tow9']=[again(kp[k],'abyss',(x,y,z),a,s,'A9Tow%d'%i) for i,(x,y,z,k,s,a) in enumerate(((0,FY+44,40,0,2.0,0),(-38,FY+34,30,1,1.15,.3),(38,FY+34,30,2,1.15,.7),(-66,FY+20,10,2,.90,.2),(66,FY+20,10,0,.92,.5),(-100,FY+34,-4,0,.95,0),(100,FY+34,-4,1,.95,0),(-22,FY+62,40,1,1.35,1),(24,FY+66,40,2,1.45,.2),(-60,FY+84,16,0,1.2,.1),(62,FY+88,16,1,1.2,.6),
      (-230,190,-46,1,1.0,.4),(-262,214,-40,0,.72,0),(-206,226,-50,2,.62,.2),(236,150,-46,2,1.05,.3),(268,176,-40,0,.75,.1),(212,196,-50,1,.66,0),(-330,430,-20,0,1.7,0),(330,420,-10,1,1.8,.4),(-150,64,-54,2,.52,0),(158,40,-56,0,.50,.3),(-128,-90,-50,1,.60,0),(140,-120,-50,2,.62,0)))]; [setattr(o,'visible_shadow',i<7) for i,o in enumerate(MV['tow9'])]; [bpy.data.objects.remove(o) for o in kp]
    # ---- the square in front of the gate
    M=C.Mesh(); n=72; lathe(M,(0,FY-38,0),[(41,-60),(38,-30),(35.5,-6),(35.5,-1.0),(34.6,-.05),(0,-.05)],st,56,False); put(M,'A9SquareBase','abyss')
    def fl():
        p,(x,y,z)=_pos(); y_=y-(FY-38); g,j,s=_img('plaza.png',_v(x/62+.5,y_/62+.5,0)); n=_noise(p,.5,6,.7); R_=((x-_val('cx',0.))*(x-_val('cx',0.))+(y_-_val('cy',0.))*(y_-_val('cy',0.)))**.5; lr=_val('lr',0.); lit=_val('lit',0.); c=_mixc(s,_rgb('a',(.034,.028,.036)),_rgb('b',(.135,.108,.122))); c=_mixc(n.step(.4,.8)*.5,c,_rgb('d',(.05,.034,.036))); c=_mixc(j.step(.35,.8)*.8,c,_rgb('j',(.010,.007,.009))); fr=(1-((R_-lr).abs()/4.)).op('MAXIMUM',0.); ga=g.step(.3,.6); li=(ga*.8+j.step(.55,.9)*.7)*((lr-R_).step(-1.,1.5))*lit+(ga+.12)*fr*lit*1.6; c=_mixc(ga*.6,c,_rgb('g',(.22,.085,.060)))
        hx=(1-_voro(_v(x+n*2,y+n*2,0),.42,'DISTANCE_TO_EDGE').step(.0,.05))*(_val('r0',1.)*1.0-(((x-_val('x0',0.))*(x-_val('x0',0.))+(y-_val('y0',-900.))*(y-_val('y0',-900.)))**.5)+(n-.5)*4).step(0.,2.5)*_val('h0',0.); c=_mixc(((li+hx)*1.5).op('MINIMUM',1.),c,_mixc(_val('gold',0.),_rgb('rl',(1,.055,.012)),_rgb('gl',(1,.60,.16)))); return c,(1-j)*.5+n*.25-hx*.4,li*2.8+hx*3.0
    MV['sqm']=qm=nodesmat('a9_square',fl,.34); M=C.Mesh(); k=26; n=80; M.add([(cos(2*pi*i/n)*34.8*j/k,FY-38+sin(2*pi*i/n)*34.8*j/k,0.) for j in range(k+1) for i in range(n)],[[j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n] for j in range(k) for i in range(n)],qm,'x',True); put(M,'A9Square','abyss')
    M=C.Mesh()
    for i in range(24): a=2*pi*(i+.5)/24; x_,y_=cos(a)*33.6,FY-38+sin(a)*33.6; abs(x_)>9 and (lathe(M,(x_,y_,0),[(1.5,0),(1.5,.6),(1.0,1.0),(.8,5.0),(1.2,5.6)],s2,6,False),add(M,horn([(x_,y_,5.4),(x_*1.05,FY-38+(y_-FY+38)*1.05,8),(x_*.98,FY-38+(y_-FY+38)*.98,11)],.75,0,6,9,.8),ed,'x'))
    BZ=[(s*x_,FY-38+y_,0) for s in(-1,1) for x_,y_ in((14,-22),(22,-6),(20,14))]; MV['braz9']=[(x_,y_,5.2) for x_,y_,_ in BZ]
    for x_,y_,_ in BZ: lathe(M,(x_,y_,0),[(1.8,0),(1.6,.5),(.7,1.0),(.55,3.0),(1.5,4.0),(2.0,5.0),(1.8,5.3),(1.2,5.0)],ed,12); [add(M,horn([(x_+cos(a)*1.9,y_+sin(a)*1.9,4.9),(x_+cos(a)*2.5,y_+sin(a)*2.5,5.7),(x_+cos(a)*2.2,y_+sin(a)*2.2,6.7)],.22,0,5,7,.8),ed,'x') for a in[k*pi/3 for k in range(6)]]; M.ball((x_,y_,5.3),1.3,fi,'x',(1,1,.5))
    put(M,'A9SquareRim','abyss'); M=C.Mesh(); colossus(M,st,ed,win); co=static(M,'A9ColK'); co.location=(0,-900,0); [again(co,'abyss',(s*40,FY-26,6),s*-.35,1.05,'A9Col%d'%s) for s in(-1,1)]; [again(co,'abyss',(s*86,120,-52),s*-.9,2.1,'A9ColB%d'%s) for s in(-1,1)]; bpy.data.objects.remove(co)
    # ---- islands that hang from nothing, chained so they cannot leave
    isl=[]
    for k in range(4):
        M=C.Mesh(); r_=random.Random(k+30); nu=26; R_=(17,24,13,20)[k]; D=(34,46,30,40)[k]; vs=[]
        for j in range(9): f=j/8; vs+=[(cos(2*pi*i/nu)*R_*(1-f)**.62*(1+.16*sin(i*1.3+k)+.10*sin(i*2.9+j)),sin(2*pi*i/nu)*R_*(1-f)**.62*(1+.16*cos(i*1.1+k)+.10*cos(i*2.3+j)),-D*f**1.25+(r_.uniform(-1.6,1.6) if 0<j<8 else 0)) for i in range(nu)]
        M.add(vs+[(0,0,.6)],[[j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i][::-1] for j in range(8) for i in range(nu)]+[[i,(i+1)%nu,9*nu] for i in range(nu)],rk,'x'); [(lambda x_,y_,h,w:[tower9(N:=C.Mesh(),h,w,i,st,s2,ed,win,r_),M.add([V(v)+V((x_,y_,0)) for v in N.v],N.f,st,'x'),[M.mi.__setitem__(len(M.mi)-len(N.mi)+a,M.slot(N.mats[b])) for a,b in enumerate(N.mi)]])(cos(i*2.1+k)*R_*.45*(i>0),sin(i*2.1+k)*R_*.45*(i>0),(34,20,16)[i],(4.6,3.2,2.8)[i]) for i in range(3)]
        [M.tube([(cos(a)*R_*.93,sin(a)*R_*.93,.4),(cos(a)*R_*1.0,sin(a)*R_*1.0,-8),(cos(a)*R_*.9,sin(a)*R_*.9,-22)],[.5,1.1,.3],rm if 0 else win,'x',n=5) for a in(.6+k,3.4+k)]; o=static(M,'A9IslK%d'%k); o.location=(0,-900,0); isl.append(o)
    MV['isl9']=[]
    for i,(x,y,z,k,s) in enumerate(((-58,96,30,0,1.0),(62,128,44,1,.95),(-96,170,62,1,1.1),(104,60,26,2,1.2),(-34,170,92,2,1.1),(120,230,84,3,1.3),(-170,280,96,0,1.7),(190,330,110,1,1.7),(-120,20,22,3,.9),(40,40,-24,2,.9),(-60,-70,34,1,1.0),(80,-90,40,0,1.1),(-250,120,70,3,1.6),(270,60,90,0,1.7))): o=again(isl[k],'abyss',(x,y,z),i*1.7,s,'A9Isl%d'%i); o.rotation_mode='XYZ'; o.visible_shadow=False; MV['isl9'].append((o,z,i))
    [bpy.data.objects.remove(o) for o in isl]; M=C.Mesh(); [linkchain(M,a,b,s,ch,l,w) for a,b,s,l,w in(((-150,60,30),(-72,96,22),10,4.6,.72),((-46,98,20),(-6,72,-8),6,3.0,.5),((76,128,34),(168,150,40),12,5,.8),((-82,170,50),(-30,FY-2,38),14,4.4,.7),((-170,150,70),(-112,170,50),8,4.4,.7),((90,60,16),(8,60,-4),12,3.6,.58),((110,226,70),(60,FY+10,42),10,4.6,.75),((-160,280,70),(-98,FY+30,60),12,6,1.),((180,330,84),(100,FY+34,60),14,6,1.),((-104,20,10),(-14,-4,-6),10,3.4,.55),((250,64,60),(130,60,16),16,6,1.),((-240,120,44),(-150,64,20),14,6,1.),((-50,-70,20),(-10,-14,-10),8,3.4,.55),((66,-88,24),(12,-14,-10),9,3.4,.55))]; put(M,'A9Chains','abyss',shadow=False)
    # ---- volcanoes, with their hearts open
    M=C.Mesh(); MV['volc']=[]
    for x,y,h,r_ in((-300,300,190,120),(330,260,170,110),(-210,560,230,150),(220,600,260,160),(20,760,300,190)):
        nu=40; pr=[(r_,-70),(r_*.62,h*.30),(r_*.36,h*.62),(r_*.20,h*.90),(r_*.17,h),(r_*.12,h*.94)]; vs=[(x+cos(2*pi*i/nu)*a*(1+.10*sin(i*2.6+j)+.07*sin(i*5.1)),y+sin(2*pi*i/nu)*a*(1+.10*cos(i*2.2+j)),b) for j,(a,b) in enumerate(pr) for i in range(nu)]; M.add(vs+[(x,y,h*.94)],[[j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i] for j in range(5) for i in range(nu)],rk,'x',True); M.add([(x+cos(2*pi*i/16)*r_*.13,y+sin(2*pi*i/16)*r_*.13,h*.955) for i in range(16)],[list(range(16))],fi,'x'); MV['volc'].append((x,y,h,r_))
        for k in range(4): a=-pi/2+(k-1.5)*.55+.2*sin(x); M.tube([(x+cos(a+.12*sin(f*7+k))*(r_*.17+(r_*.75)*f**.8),y+sin(a+.12*sin(f*7+k))*(r_*.17+(r_*.75)*f**.8),h*(1-f)**1.5+2) for f in np.linspace(0,.85,14)],[2.2-.9*f for f in np.linspace(0,1,14)],rm if 0 else win,'x',n=5)
    put(M,'A9Volcanoes','abyss',shadow=False)
    # ---- settlements: roofs, lit windows, streets, people who live here
    ms=(mat('a9_f1',(.07,.05,.06),.5,metal=.5),mat('a9_f2',(.035,.022,.030),.9),ey,fi); hs=[]
    for k in range(4):
        M=C.Mesh(); r_=random.Random(k+80); w,d,h=((7,6,6),(5,7,9),(9,6,5),(6,6,13))[k]; bx(M,(0,0,h/2-1),(w,d,h+2),(st,s2)[k%2],None,.2); M.add([(-w*.62,-d*.62,h),(w*.62,-d*.62,h),(w*.62,d*.62,h),(-w*.62,d*.62,h),(0,-d*.40,h*1.0+w*.75),(0,d*.40,h+w*.75)],[[0,1,4],[1,2,5,4],[2,3,5],[3,0,4,5]],s2,'x'); [add(M,horn([(s*w*.5,-d*.58,h),(s*w*.72,-d*.70,h+1.6),(s*w*.60,-d*.66,h+3.4)],.4,0,5,7,.9),ed,'x') for s in(-1,1)]
        for a in range(4): R=RZ(a*pi/2); ww,dd=((w,d),(d,w))[a%2]; [M.add([R@V((x_-.45,-dd/2-.04,z)),R@V((x_+.45,-dd/2-.04,z)),R@V((x_+.45,-dd/2-.04,z+1.3)),R@V((x_,-dd/2-.04,z+1.9)),R@V((x_-.45,-dd/2-.04,z+1.3))],[[0,1,2,3,4]],win,'x') for x_ in(-ww*.28,ww*.28) for z in np.arange(1.4,h-1.4,3.2) if r_.random()<.8]
        o=static(M,'A9HouseK%d'%k); o.location=(0,-900,0); hs.append(o)
    V_=[]; F_=[]; Mi=[]; big=C.Mesh(); r_=random.Random(12); fs=[(np.array([tuple(v.co) for v in o.data.vertices]),[list(p.vertices) for p in o.data.polygons],[p.material_index for p in o.data.polygons],list(o.data.materials)) for o in hs]; MV['homes']=[]
    for cx,cy,n,sp in((-92,58,46,38),(98,92,44,36),(-128,130,40,34),(-60,186,26,22),(64,196,26,22),(84,-40,30,30),(-86,-46,30,30),(170,190,34,34),(-190,60,30,32)):
        for _ in range(n):
            a,q9=r_.uniform(0,6.28),sp*math.sqrt(r_.random()); x,y=cx+cos(a)*q9,cy+sin(a)*q9; z=float(th(x,y))
            if z<SEA9+1.5 or rivers(x,y)<17 or z>40 or abs(x)<18: continue
            vv,ff,mi,mm=fs[r_.randrange(4)]; s=r_.uniform(.8,1.35); R=np.array(RZ(r_.randrange(4)*pi/2+a*.1).to_3x3()); n0=len(big.v); big.v+=[V(p) for p in (vv*s@R.T+[x,y,z-.4]).tolist()]; big.f+=[[i+n0 for i in f] for f in ff]; big.mi+=[big.slot(mm[i]) for i in mi]; big.sm+=[False]*len(ff); big.w+=[{'x':1}]*len(vv); MV['homes'].append((x,y,z))
    put(big,'A9Homes','abyss',shadow=False); [bpy.data.objects.remove(o) for o in hs]; print('homes',len(MV['homes']),flush=True)
    # ---- the garrison: on the walls, along the bridge, in the streets. three groups that keep moving
    MV['walk9']=[]
    for k in range(4):
        M=C.Mesh(); r_=random.Random(k+50); n=34
        for i in range(n):
            if k==0: folk9(M,(r_.choice((-3,-1.5,1.5,3)),52+ (y1-60)*i/n,0),0 if i%2 else pi,r_,ms,r_.uniform(.8,1.2))
            elif k==1: folk9(M,(-34+68*i/n,FY-1.2,39.4),r_.uniform(-.4,.4),r_,ms,r_.uniform(.9,1.2))
            elif k==2: a=r_.uniform(0,6.28); folk9(M,(cos(a)*r_.uniform(20,31),FY-38+sin(a)*r_.uniform(18,30),0),a+pi/2,r_,ms,r_.uniform(.85,1.35))
            elif MV['homes']: x,y,z=r_.choice(MV['homes']); a=r_.uniform(0,6.28); x+=cos(a)*7; y+=sin(a)*7; folk9(M,(x,y,float(th(x,y))),a,r_,ms,1.1)
        MV['walk9'].append(put(M,'A9Folk%d'%k,'abyss',shadow=False))
    # ---- the sky: an eye of storm over the keep, and cracks through which something golden still shines
    def sf():
        x,y,z=_attr('uv'); t=_val('t'); r_=(x*x+y*y)**.5; X_,Y_=_spin(x,y,(r_+.08).op('LOGARITHM',2.718)*-2.6-t*.10); w=_noise(_v(X_*3.0,Y_*3.0,t*.05),1.4,7,.9); w2=_noise(_v(X_*8,Y_*8,t*.08+5),1.3,5,.6); k=w*.7+w2*.35; c=_mixc(k.step(.36,.52),_rgb('a',(.040,.006,.030)),_rgb('b',(.26,.014,.050))); c=_mixc(k.step(.55,.72),c,_rgb('d',(.95,.10,.030))); ey_=1-r_.step(.02,.15); c=_mixc(ey_,c,_rgb('ey',(1,.17,.045))); return (k*1.5-.18-r_.step(.45,1.)*1.2).step(.05,.6),c,k.step(.4,.75)*1.15+.30+ey_*.85+_val('fl',0.)*k*3
    MV['storm9']=m=energy('a9_storm',sf); nu,nv=97,22; u,v,f=grid(nu,nv); a=u*2*pi; r_=20+780*v**1.4; MV['storm9o']=sheets('A9Storm','abyss',np.stack([np.cos(a)*r_,FY+44+np.sin(a)*r_,330-90*(v-.0)**1.2+26*np.exp(-v*8)*0-60*np.exp(-v*9)],1),f,m,np.stack([np.cos(a)*(.02+.98*v**1.4),np.sin(a)*(.02+.98*v**1.4),v],1),False)
    fr=mat('a9_fracture',(1,.62,.24),.5,emit=3.4); M=C.Mesh(); g_=random.Random(21)
    for x,y,z,l in((-250,520,260,120),(280,560,300,150),(-420,300,250,130),(60,900,380,170),(430,180,280,120)):
        P=[V((x,y,z))]; [P.append(P[-1]+V((g_.uniform(-.35,.75)*l*.16*(1 if x<0 else -1),0,-l*.13*g_.uniform(.5,1.4)))) for _ in range(9)]; M.tube(P,[.2]+[1.7,2.4,1.9,2.6,1.6,2.0,1.2,.8]+[.1],fr,'x',n=4,flat=.4); [M.tube([P[k],P[k]+V((g_.uniform(-1,1)*l*.22,0,-g_.uniform(.02,.2)*l)),P[k]+V((g_.uniform(-1,1)*l*.34,0,-g_.uniform(.1,.35)*l))],[1.1,.8,.05],fr,'x',n=4,flat=.4) for k in(2,3,5,6,7)]
    put(M,'A9Fractures','abyss',shadow=False)
# ================================================================ the throne room
TY=64.; TZ=11.2   # where he sits
def hall9():
    q=random.Random(99); bk=nodesmat('h9_black',lambda:(lambda p,n:(_mixc(n.step(.35,.7),_rgb('a',(.020,.016,.021)),_rgb('b',(.075,.058,.070))),n,None))(_pos()[0],_noise(_pos()[0],.45,7,.6)),.30,.35); b2=nodesmat('h9_black2',lambda:(lambda p,n:(_mixc(n.step(.35,.7),_rgb('a',(.040,.028,.034)),_rgb('b',(.12,.092,.10))),n,None))(_pos()[0],_noise(_pos()[0],.6,6,.6)),.45,.2); ed=mat('h9_metal',(.22,.13,.11),.28,metal=.92); fi=mat('h9_fire',(1,.26,.04),.5,emit=4.); MV['h9run']=ru=runeglow('h9_runes',(1,.055,.012),(1,.60,.18))
    def fl():
        p,(x,y,z)=_pos(); n=_noise(p,.7,6,.7); sx,sy=x/4.4,y/4.4; e_=((sx-sx.op('ROUND')).abs()).op('MAXIMUM',(sy-sy.op('ROUND')).abs()).step(.470,.495); R_=(x*x+(y-_val('y0',TY))*(y-_val('y0',TY)))**.5; lr=_val('lr',0.); fr=(1-((R_-lr).abs()/3.6)).op('MAXIMUM',0.); cr=1-_voro(_v(x+n*2,y+n*2,0),.30,'DISTANCE_TO_EDGE').step(.0,.030); on=(lr-R_).step(-1.,2.); lit=_val('lit',0.); w=_noise(_v(x*.4,y*.4-_val('t')*.8,_val('t')*.5),1.2,4,1.); li=(e_*.55+cr)*on*lit*(.35+w)+fr*lit*(.35+w*1.4); c=_mixc(n.step(.3,.7),_rgb('a',(.016,.012,.016)),_rgb('b',(.060,.046,.054))); c=_mixc(e_*.8,c,_rgb('j',(.10,.030,.024))); return _mixc((li*1.5).op('MINIMUM',1.),c,_mixc(w.step(.45,.7),_rgb('r1',(1,.035,.010)),_rgb('r2',(1,.20,.035)))),n*.2-e_*.3-cr*.2,li*3.2
    MV['h9floor']=fm=nodesmat('h9_floor',fl,.13,.25); nx,ny=24,60; V_=[(-34+68*i/nx,-70+150*j/ny,0) for j in range(ny+1) for i in range(nx+1)]; sheets('H9Floor','hall9',V_,[[j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i] for j in range(ny) for i in range(nx)],fm,smooth=False)
    # columns like the legs of something, wrapped in writing
    M=C.Mesh(); lathe(M,(0,0,0),[(4.0,0),(4.0,1.2),(3.3,2.0),(3.5,3.0),(2.5,4.4)]+[(2.4-.10*j,5+4.*j) for j in range(9)]+[(2.0,40),(3.6,44),(4.6,48),(4.6,50)],bk,8,False); [add(M,horn([(cos(a)*3.4,sin(a)*3.4,.5),(cos(a)*3.1,sin(a)*3.1,14),(cos(a)*2.3,sin(a)*2.3,30),(cos(a)*4.6,sin(a)*4.6,46)],.55,0,5,14,.25),b2,'x') for a in[(i+.5)*pi/4 for i in range(8)]]; [add(M,horn([(cos(a)*2.5,sin(a)*2.5,36),(cos(a)*4.6,sin(a)*4.6,38),(cos(a)*5.4,sin(a)*5.4,42.5)],.5,0,6,9,.8),ed,'x') for a in[i*pi/4 for i in range(8)]]; [M.tube([(cos(a)*r_,sin(a)*r_,z) for a in np.linspace(0,2*pi,17)],.22,ed,'x',n=6) for r_,z in((3.5,2.6),(2.55,12),(2.35,24),(2.2,35))]; co=static(M,'H9ColK'); co.location=(0,-900,0)
    MV['h9col']=[again(co,'hall9',(s*17,-52+15*j,0),0) for j in range(8) for s in(-1,1)]+[again(co,'hall9',(s*30,-52+15*j,0),0,1.12) for j in range(8) for s in(-1,1)]; bpy.data.objects.remove(co)
    M=C.Mesh(); f=[]; 
    for j in range(8):
        for s in(-1,1):
            for d in((0,-1),(-s,0)): c=V((s*17,-52+15*j,0))+V((d[0],d[1],0))*2.62; t_=V((-d[1],d[0],0)); M.add([c-t_*.8+V((0,0,4.8)),c+t_*.8+V((0,0,4.8)),c+t_*.7+V((-d[0]*.55,-d[1]*.55,33)),c-t_*.7+V((-d[0]*.55,-d[1]*.55,33))],[[0,1,2,3]],ru,'x'); f+=[(-.8,j+s*.3,0),(.8,j+s*.3,0),(.8,j+s*.3,14),(-.8,j+s*.3,14)]
    o=put(M,'H9Writing','hall9',shadow=False); attr(o,'uv',f)
    M=C.Mesh()   # walls, ribs of the ceiling, the far window with a red moon of fire behind it
    [bx(M,(s*36,5,26),(3,152,54),bk,None,.3) for s in(-1,1)]; [M.tube([(17*cos(a)*1.0,-52+15*j,48+20*sin(a)) for a in np.linspace(0,pi,17)],1.2,b2,'x',n=7) for j in range(8)]; [M.tube([(s*(17+6.5+6.5*cos(a)),-52+15*j,49+9*sin(a)) for a in np.linspace(0,pi,11)],.9,b2,'x',n=6) for j in range(8) for s in(-1,1)]; bx(M,(0,5,70.5),(70,152,2),bk,None,.2); [M.add([(s*36,-70,48),(s*36,80,48),(s*24,80,69.8),(s*24,-70,69.8)],[[0,1,2,3]],bk,'x') for s in(-1,1)]; bx(M,(0,-71,35),(72,2,72),bk,None,.2)
    for s in(-1,1): bx(M,(s*25,80,35),(24,4,72),bk,None,.3)
    bx(M,(0,80,66),(30,4,10),bk,None,.3); [M.tube([(s*x_,77.6,0),(s*x_,77.6,38),(s*x_*.55,77.6,56),(0,77.6,63)],w,m,'x',n=7) for s in(-1,1) for x_,w,m in((12.6,.9,ed),(8.0,.45,b2),(3.6,.45,b2))]; [M.tube([(-12.5,77.6,z),(12.5,77.6,z)],.35,b2,'x',n=6) for z in(16,32)]; put(M,'H9Walls','hall9')
    def wf(): p,(x,y,z)=_pos(); t=_val('t'); r_=((x*x+(z-40)*(z-40))**.5)/15; w=_noise(_v(x*.09,z*.09-t*.10,t*.05),1.6,6,1.); c=_mixc(w.step(.35,.65),_rgb('a',(.16,.006,.010)),_rgb('b',(1,.085,.020))); c=_mixc((1-r_.step(.3,1.0))*.9,c,_rgb('m',(1,.32,.10))); return z*0+1.,c,((1-r_.step(.1,1.9))*1.5+w*.6+.12)*_val('e',1.)
    MV['h9win']=wm=energy('h9_window',wf); wm.surface_render_method='DITHERED'; sheets('H9Window','hall9',[(-13,81.4,0),(13,81.4,0),(13,81.4,66),(-13,81.4,66)],[[0,1,2,3]],wm,shadow=False)
    # the stair and the seat
    M=C.Mesh(); n=16
    for i in range(n): bx(M,(0,TY-19+1.15*i+8,.34+.68*i),(30-1.05*i,16,.70),(bk,b2)[i%2],None,.08); i%2==0 and M.tube([(-(15-.525*i),TY-19+1.15*i-.02,.64+.68*i),((15-.525*i),TY-19+1.15*i-.02,.64+.68*i)],.08,mat('h9_seam',(1,.05,.012),.4,emit=1.8),'x',n=5)
    tz=TZ; ty=TY; bx(M,(0,ty+6,tz-.4),(26,16,1.0),b2,None,.2); MV['seat9']=(0.,ty-1.4,tz+3.05)
    bx(M,(0,ty+.6,tz+1.4),(8.4,6.6,3.0),bk,None,.5); bx(M,(0,ty-2.6,tz+2.9),(8.8,.8,.7),ed,None,.2); bx(M,(0,ty+4.0,tz+12),(8.6,1.8,20),bk,None,.6)
    for s in(-1,1):
        bx(M,(s*4.6,ty+.2,tz+4.1),(1.7,6.6,1.5),b2,None,.35); bx(M,(s*4.6,ty+.0,tz+5.0),(1.9,6.9,.4),ed,None,.12); add(M,horn([(s*4.6,ty-2.2,tz+4.6),(s*4.7,ty-4.2,tz+4.9),(s*4.6,ty-5.0,tz+3.9)],.85,0,7,11,.8),ed,'x'); lathe(M,(s*4.6,ty-2.6,tz-.2),[(1.3,0),(.9,.6),(.75,3.2),(1.1,4.2)],ed,8,False); MV.setdefault('arm9',[]).append((s*4.6,ty-2.7,tz+5.25))
        for i in range(9): a=.16+.17*i; L=25-1.05*abs(i-1)-.6*i; add(M,horn([(s*(2.6+.25*i),ty+4.4,tz+9+.6*(9-i)),(s*(3.4+sin(a)*L*.55),ty+4.6,tz+11+cos(a)*L*.55),(s*(2.4+sin(a)*L*.92),ty+3.2,tz+11+cos(a)*L)],1.15-.05*i,.05,7,19,.7),(bk,b2,ed)[i%3],'x')   # a sun of swords and horns behind it
        [M.tube([(s*(1.0+1.1*i),ty+3.0,tz+5.0+.6*i),(s*(1.5+1.0*i),ty+3.0,tz+10),(s*(.9+1.1*i),ty+3.0,tz+15.5),(s*(1.4+.8*i),ty+3.0,tz+20.5)],.14,mat('h9_seam',(1,1,1)),'x',n=5) for i in range(3)]; add(M,horn([(s*3.6,ty+3.6,tz+21),(s*8.0,ty+2.4,tz+25),(s*8.6,ty+1.0,tz+32),(s*5.0,ty+.6,tz+36)],1.7,.06,10,26,.7),ed,'x')
    put(M,'H9Throne','hall9')
    # braziers down the nave, kings of stone between them, chains from the dark
    M=C.Mesh(); MV['h9fire']=[]
    for j in range(5):
        for s in(-1,1): x_,y_=s*11.5,-44.5+20*j; lathe(M,(x_,y_,0),[(2.0,0),(1.8,.6),(.8,1.2),(.62,4.6),(1.6,5.8),(2.4,7.0),(2.2,7.4),(1.4,7.0)],ed,10); [add(M,horn([(x_+cos(a)*2.3,y_+sin(a)*2.3,6.9),(x_+cos(a)*3.0,y_+sin(a)*3.0,8.0),(x_+cos(a)*2.6,y_+sin(a)*2.6,9.4)],.26,0,5,7,.8),ed,'x') for a in[k*pi/3 for k in range(6)]]; M.ball((x_,y_,7.3),1.6,fi,'x',(1,1,.5)); MV['h9fire'].append((x_,y_,7.2))
    put(M,'H9Braziers','hall9'); M=C.Mesh(); colossus(M,b2,ed,mat('h9_seam',(1,1,1))); st=static(M,'H9StK'); st.location=(0,-900,0); [again(st,'hall9',(s*24,-44.5+30*j,1.),-s*pi/2*1.0,.56) for j in range(4) for s in(-1,1)]; bpy.data.objects.remove(st)
    M=C.Mesh(); [linkchain(M,(-15,y_,46),(15,y_+6,46),7,ed,1.7,.30) for y_ in(-46,-16,14,40)]; [linkchain(M,(x_,y_,66),(x_+.4,y_,z),0.,ed,1.2,.22) for x_,y_,z in((-6,-34,34),(7,-10,30),(-8,20,32),(6,46,38))]; put(M,'H9Chains','hall9',shadow=False)
    M=C.Mesh(); ba=mat('h9_banner',(.12,.010,.014),.85); nu,nv=8,16; u,v,f=grid(nu,nv)   # torn banners
    for j in range(7):
        for s in(-1,1): x_=s*14.4; y_=-44.5+15*j; M.add([(x_-s*.3*sin(b*5+j),y_+(a-.5)*4.2,40-(19+3*sin(a*9+j)*(b>.9))*b) for a,b in zip(u,v)],f,ba,'x',True); M.tube([(x_,y_-2.4,40.1),(x_,y_+2.4,40.1)],.16,ed,'x',n=6)
    put(M,'H9Banners','hall9',shadow=False)
def build9():
    SETS['wood']=[]; MV['wtrees']=[]; MV['seat']=(0,0,0)   # places of older episodes that their helpers ask for
    for f in(temple,tunnel,abyss,hall9): q=time.time(); f(); print(f.__name__,round(time.time()-q,1),flush=True)
