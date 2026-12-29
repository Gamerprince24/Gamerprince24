"""New places of Episode 2, added to the ones of Episode 1. ruins: a holy place that fell long before the village was built, standing stones, a broken giant, a gate of rock; it can be broken further.
heaven gets waterfalls, white temples and turning signs; the hall of the Seven gets its great doors."""
from world5 import *
from world5 import _pos,_nz,_v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing
import world5
def rz(x,y): r=math.hypot(x,y-4); return (.16*sin(x*.5+1)*sin(y*.45)+.08*sin(x*1.3+y*.9))*min(1,r/9)+(max(0,r-25)*.10)**1.6*(1+.35*sin(math.atan2(y-4,x)*3+1))
NS=6   # places where the ground can burn: x, y, radius, heat
def ground6():
    def fn():
        p,(x,y,z)=_pos(); n=_noise(p,.45,6,.6); ed=_voro(p,.42,'DISTANCE_TO_EDGE'); ed2=_voro(p,1.5,'DISTANCE_TO_EDGE'); sl=(((x*x+(y-4)*(y-4))**.5)+(n-.5)*16).step(17,25)   # old paving inside, dead grass outside
        st=_mixc(_noise(p,1.1,3).step(.3,.7),_rgb('s1',(.20,.17,.155)),_rgb('s2',(.40,.35,.31))); st=_mixc(ed2.step(.015,.07),_rgb('gap',(.055,.045,.04)),st); er=_mixc(n.step(.35,.65),_rgb('e1',(.105,.078,.058)),_rgb('e2',(.20,.155,.105))); gr=_mixc(_noise(p,.9,4).step(.35,.65),_rgb('g1',(.085,.11,.035)),_rgb('g2',(.20,.20,.075)))
        c=_mixc((n+_noise(p,.17,3)*.8).step(.80,.98),st,er); c=_mixc(sl,c,_mixc(_noise(p,.22,4).step(.40,.60),er,gr)); cr=1-ed.step(.010,.050); c=_mixc(cr*.92,c,_rgb('ck',(.020,.014,.012)))
        h=None
        for i in range(NS): dx,dy=x-_val('x%d'%i,0.),y-_val('y%d'%i,-300.); R_=_val('r%d'%i,1.); q=1-((dx*dx+dy*dy)**.5/R_+(n-.5)*.7); b=q.step(0,.5); c=_mixc(b*.80,c,_rgb('burn%d'%i,(.026,.018,.016))); e=(q+.18).step(0,.35)*_val('h%d'%i,0.); h=e if h is None else h+e
        k=_val('crk',0.); w=1-ed.step(.006,.030+.06*k); g=w*(h+k*(1-(x*x+(y-4)*(y-4))**.5/26).step(0,.4)); gl=_mixc((ed*18).step(.0,.5),_rgb('hot',(1,.34,.05)),_rgb('hotr',(1,.05,.006))); gl=_mixc(_val('gold',0.),gl,_rgb('hotg',(1,.56,.10))); return _mixc((g*1.4).step(0,.6),c,gl),n*.6+ed.step(0,.10)*1.0,g*2.0
    MV['ruinm']=nodesmat('r6_ground',fn,.95); return MV['ruinm']
CUT=(7.2,5.5); FORM=(0.,37.)   # the tree his sword goes through; the gate of rock he is thrown into
def column6(M,h,st,st2,q,z0=0,cap=False,rough=1.):   # fluted, chipped. h: how much stands, from z0
    n=20; k=max(4,int(h/1.1)); ph=q.uniform(0,6); f=lambda a,z:(1.12-.014*z)*(1+.045*cos(a*10))*(1+.02*sin(z*2+a*3+ph)); zs=[z0+h*j/k for j in range(k+1)]; A=[2*pi*i/n for i in range(n)]; brk=[q.uniform(-.55,.55)*rough for _ in A]; lo=[q.uniform(-.35,.35)*rough if z0>0 else 0 for _ in A]
    M.add([(cos(a)*f(a,z),sin(a)*f(a,z),z+(0 if cap or j<k else brk[i])+(lo[i] if j==0 else 0)) for j,z in enumerate(zs) for i,a in enumerate(A)]+[(0,0,z0+h-(.0 if cap else .15)),(0,0,z0)],[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(k) for i in range(n)]+[[k*n+i,k*n+(i+1)%n,(k+1)*n] for i in range(n)]+[[(i+1)%n,i,(k+1)*n+1] for i in range(n)],st,'x')
    if z0==0: lathe(M,(0,0,0),[(1.9,-.4),(1.9,.35),(1.6,.5),(1.62,.75),(1.25,.95)],st2,20); bx(M,(0,0,-.1),(4.1,4.1,.7),st2,None,.12)
    if cap: lathe(M,(0,0,z0+h-.1),[(1.0,0),(1.5,.7),(1.55,.95)],st2,20); bx(M,(0,0,z0+h+1.1),(3.6,3.6,.6),st2,None,.1)
def ruins():
    q=random.Random(66); fm=ground6(); n=150; L=66; M=C.Mesh(); M.add([(x,y,rz(x,y)) for j in range(n+1) for i in range(n+1) for x,y in[((i/n-.5)*2*L,(j/n-.5)*2*L+4)]],[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(n) for i in range(n)],fm,'x',True); put(M,'RuinFloor','ruins')
    st=mossrock('r6_stone',(.30,.27,.25),(.62,.56,.49),-.16); st2=mossrock('r6_stone2',(.22,.205,.20),(.47,.43,.385),-.02); dk=mossrock('r6_dark',(.12,.115,.12),(.30,.285,.275),-.06)
    def rn():   # letters cut into the stones: asleep, or awake in the colour of whoever is angry
        x,y,z=_attr('uv'); w=(_voro(_v(x,z*1.1,y*7),1.7,'DISTANCE_TO_EDGE')); a=(1-w.step(.02,.055))*(_noise(_v(x*2,z*2,y),1.3,2)).step(.46,.52)*(1-x.abs().step(.7,.95)); return a*.9,_mixc(_val('lit',0.),_rgb('col',(.05,.042,.038)),_mixc(_val('gold',0.),_rgb('red',(1,.09,.012)),_rgb('gl',(1,.66,.18)))),_val('lit')*1.0*2.2+.25
    MV['runem']=rm=energy('r6_runes',rn)
    # colonnade: each column is a foot and a top, so that the top can be cut off, tilt and fall
    MV['rcol']=[]
    for i,(x,y,h,c) in enumerate(((-13,-10,7,0),(13,-11,4.2,0),(-13.4,-1,13,1),(14,-1.5,9,0),(-12.6,9,10,1),(13.4,12.5,13,1),(-13,18.5,5,0),(12.6,21,8,0),(-12.4,27.5,13,1),(12.6,30,13,1))):
        z=3.0+.35*(i%3); z=min(z,h*.6); M=C.Mesh(); column6(M,z,st,st2,q,0,rough=.5); a=put(M,'RCol%da'%i,'ruins',(x,y,rz(x,y)),i*.7); M=C.Mesh(); column6(M,h-z,st,st2,q,z,bool(c)); b=put(M,'RCol%db'%i,'ruins',(x,y,rz(x,y)),i*.7); b.rotation_mode='QUATERNION'; MV['rcol'].append((a,b,z,h))
    M=C.Mesh()   # fallen drums, slabs, steps to nowhere, walls worn down to teeth
    for x,y,a,h in((-7.6,14.5,.35,6),(8.6,-6.5,2.5,5),(-17,4,1.5,7),(17.5,17,1.1,6),(5.5,25.5,2.9,5)): i0=len(M.v); column6(M,h,st,st2,q,.001,False); [M.v.__setitem__(i,V((x,y,rz(x,y)+.85))+RZ(a).to_3x3()@(RY(pi/2+.03).to_3x3()@V(M.v[i]))) for i in range(i0,len(M.v))]
    for i in range(70): a=q.uniform(0,6.28); R_=q.uniform(8,30); x,y=cos(a)*R_,4+sin(a)*R_; w=q.uniform(.5,2.2); bx(M,(x,y,rz(x,y)+.12),(w,w*q.uniform(.5,.9),q.uniform(.2,.7)),(st,st2)[i%2],RZ(q.uniform(0,3))@RX(q.uniform(-.3,.3)),.06)
    for s in(-1,1): [bx(M,(s*(20.5+q.uniform(-.2,.2)),-14+1.7*j,rz(20.5*s,-14+1.7*j)+.5*hh),(1.5,1.62,hh+.8),(st,st2)[j%2],RZ(q.uniform(-.04,.04)),.08) for j in range(24) for hh in[q.choice((.8,1.6,2.8,4.2,5.0)) if not 9<j<13 else .5]]
    put(M,'RuinStones','ruins')
    def runes_on(o_loc,w,h,rot,nm): M=C.Mesh(); M.add([(-w,0,0),(w,0,0),(w,0,h),(-w,0,h)],[[0,1,2,3]],rm,'x'); o=put(M,nm,'ruins',o_loc,rot,1,False); attr(o,'uv',[(-1,o_loc[0]*.37,0),(1,o_loc[0]*.37,0),(1,o_loc[0]*.37,h/w),(-1,o_loc[0]*.37,h/w)])
    M=C.Mesh()   # nine standing stones, one for every order of angels
    for i,(x,y,w,h,a,c) in enumerate(((-18.5,-9,3.0,10,.5,1),(-20.5,13,3.4,12,.9,1),(-18,24,3.0,9,.7,.6),(18.5,-6.5,3.0,9,-.6,1),(20.5,8,3.6,13,-.9,1),(19,26,3.0,11,-.7,1),(-8.6,33,2.6,8,.2,.7),(9,35,2.8,9,-.2,1),(23,-18,3.2,10,-.5,.5))):
        i0=len(M.v); menhir(M,w,1.7,h,q,dk,c,.5 if c<1 else 0); xf(M,i0,(x,y,rz(x,y)),a); d=RZ(a)@V((0,-.93,0)); runes_on((x+d.x,y+d.y,rz(x,y)+1.2),w*.36,h*c*.62,a,'RRune%d'%i)
    put(M,'Menhirs','ruins')
    # a giant who used to guard this place: he still holds the sword, his head lies where it fell
    M=C.Mesh(); guardian(M,1); o=put(M,'Giant6','ruins',(-27,30,rz(-27,30)-1),.62,.62); M=C.Mesh(); B=C.Mesh(); [B.ball(*b) for b in(((0,0,0),2.1,st,'x',(.92,1,1.18)),((0,.8,.4),2.6,st,'x',(1,.95,1.15)),((.7,-1.95,.25),.42,st,'x',(1.3,.5,.6)),((-.7,-1.95,.25),.42,st,'x',(1.3,.5,.6)),((0,-2.05,-.5),.36,st,'x',(.7,.8,1.5)),((0,-1.95,-1.25),.50,st,'x',(1.3,.4,.35)))]; v,f,_=melt(B,.30,4,.5); M.add(v.tolist(),f,st,'x',True); o=put(M,'GiantHead','ruins',(-16.6,-4.5,1.6),.9,1.05); o.rotation_euler=(.25,-.75,.9)
    # the gate of rock at the far end: whole, and what is left of it
    M=C.Mesh(); X0,Y0=FORM; [menhir_at(M,q,dk,X0+x,Y0+y,w,d,h,a) for x,y,w,d,h,a in((-6.4,0,4.2,3.4,16,.05),(6.4,0,4.4,3.6,17.5,-.05),(-11.5,1.6,4.0,3.2,12,.2),(11.8,1.4,4.0,3.0,13,-.2),(-16.6,3.4,4.0,3.0,8.5,.4),(16.6,3.2,4.0,3.0,9.5,-.4))]; bx(M,(X0,Y0,17.4),(20,4.6,3.2),dk,RY(.02),.4); bx(M,(X0,Y0+.2,20.2),(13,3.6,2.4),dk,RY(-.03),.4); bx(M,(X0,Y0+1.9,8),(9.6,1.0,16.5),st2,None,.1); put(M,'Gate','ruins')
    M=C.Mesh(); p=signs_plane('seven1.png'); o=put(p,'GateSign','ruins',(X0,Y0+1.36,9.2),0,4.4,False); attr(o,'uv',[(0,0,0),(1,0,0),(1,0,1),(0,0,1)])
    M=C.Mesh(); [menhir_at(M,q,dk,X0+x,Y0+y,w,d,h,a,c) for x,y,w,d,h,a,c in((-6.6,.3,4.2,3.4,16,.10,.42),(6.6,.4,4.4,3.6,17.5,-.12,.30),(-11.6,1.6,4.0,3.2,12,.2,.8),(11.8,1.4,4.0,3.0,13,-.2,.66),(-16.6,3.4,4.0,3.0,8.5,.4,1),(16.6,3.2,4.0,3.0,9.5,-.4,1))]; [rock(M,(X0+q.gauss(0,5.5),Y0+q.gauss(-1.5,2.2),q.uniform(.2,2.4)*math.exp(-abs(i-20)/26)),q.uniform(.6,2.0),q,dk) for i in range(46)]; bx(M,(X0-4.8,Y0-1.6,2.0),(8,3.4,2.8),dk,RZ(.35)@RY(.28),.4); bx(M,(X0+5.6,Y0-1.2,2.4),(7,3.0,2.4),dk,RZ(-.4)@RY(-.36),.4); put(M,'GateBroken','ruins')
    # trees that lean away from this place, each its own object: they feel every wave
    ts=[]
    for k,(R_,H,cs) in enumerate(((.95,17,((.30,.17,.030),(.44,.25,.045),(.17,.11,.026))),(.80,15,((.13,.19,.030),(.22,.28,.050),(.075,.13,.024))),(1.15,20,((.36,.12,.022),(.48,.19,.035),(.20,.075,.020))))): M=C.Mesh(); ax=trunk(M,random.Random(k+90),R_,H,bark(),.10); boughs(M,random.Random(k+95),ax,R_,H,bark(),7,None,.62,cs); o=static(M,'RTreeK%d'%k); o.location=(0,-900,0); ts.append(o)
    MV['rtree']=[]
    for i,(x,y,k,s) in enumerate(((-17.5,-17,0,1.0),(17,-18,1,1.1),(-25,-6,2,1.1),(25.5,0,0,1.15),(-24.5,18,1,1.05),(26,17,2,1.2),(-12,43,0,1.2),(13,45,2,1.25),(-31,8,0,1.3),(33,9,1,1.3),(-36,-14,1,1.4),(35,-14,2,1.4),(-22,46,2,1.4),(24,42,0,1.35),(0,51,1,1.5),(-40,28,0,1.6),(41,31,1,1.5),(-46,4,2,1.6),(48,6,0,1.6),(-9,-34,1,1.2),(12,-36,0,1.2),(-26,-34,2,1.5),(29,-36,1,1.5),(-52,-24,0,1.6),(54,-22,2,1.6),(-34,54,1,1.7),(36,56,2,1.7),(8,62,0,1.8))):
        a=math.atan2(y-4,x); o=again(ts[k],'ruins',(x,y,rz(x,y)-.15),a,s,'RTree%d'%i); o.rotation_mode='XYZ'; MV['rtree'].append((o,a))
    [bpy.data.objects.remove(o) for o in ts]
    # the one his sword goes through: a stump, and everything above the cut
    def slab(z,r_,up): M.add([(cos(2*pi*i/24)*r_*(1+.06*sin(i*2.1)),sin(2*pi*i/24)*r_*(1+.06*cos(i*1.7)),z+cos(2*pi*i/24)*r_*.42) for i in range(24)]+[(0,0,z)],[([i,(i+1)%24,24] if up else [(i+1)%24,i,24]) for i in range(24)],hm,'x')
    def hw(): p,(x,y,z)=_pos(True); rr=((x*x+y*y)**.5); g=(rr*15+_noise(p,1.5,3)*3).sin()*.5+.5; e=_val('hot',0.); w=_noise(p,2.2,4); k=(e*1.5-w).step(0,.4); return _mixc(k,_mixc(g,_rgb('a',(.42,.23,.10)),_rgb('b',(.78,.54,.28))),_mixc(e.step(.5,1.),_rgb('g',(1,.10,.012)),_rgb('g2',(1,.42,.08)))),g,k*2.6
    MV['cutm']=hm=nodesmat('r6_heart',hw,.85); TR_=random.Random(7); M=C.Mesh(); full=C.Mesh(); ax=trunk(full,random.Random(8),1.25,21,bark(),.02); zc=2.7
    def part(keep):   # the same trunk, cut by a leaning plane
        N=C.Mesh(); ax_=trunk(N,random.Random(8),1.25,21,bark(),.02,None,7,18); 
        for i,v in enumerate(N.v):
            v=V(v); a_=math.atan2(v.y,v.x); r_=1.30; lim=zc+cos(a_)*r_*.42*min(1,math.hypot(v.x,v.y)/r_)
            if (v.z>lim if keep<0 else v.z<lim): v=V((cos(a_)*r_,sin(a_)*r_,zc+cos(a_)*r_*.42))
            N.v[i]=v
        return N,ax_
    M,_a=part(-1); slab(zc+.012,1.27,True); o=put(M,'CutStump','ruins',(*CUT,rz(*CUT)-.05)); M,_a=part(1); slab(zc-.012,1.27,False); boughs(M,random.Random(9),ax,1.25,21,bark(),8,None,.62,((.32,.16,.028),(.46,.24,.040),(.18,.10,.024))); o=put(M,'CutTop','ruins',(*CUT,rz(*CUT)-.05)); o.rotation_mode='QUATERNION'; MV['cut']=(o,zc)
    # craters that open when something lands: slabs of paving stood on end round a hole
    MV['crat']=[]
    for i in range(7):
        M=C.Mesh(); r_=random.Random(i+300); lathe(M,(0,0,0),[(0,-.02),(.45,.015),(.75,.07),(.98,.10),(1.3,.0)],mat('r6_pit',(.030,.024,.022),.98),26)
        for ring,(R_,k,s) in enumerate(((.92,13,.34),(1.18,17,.26),(1.48,19,.15))):
            for j in range(k): a=2*pi*(j+r_.uniform(-.3,.3))/k; w=s*r_.uniform(.7,1.5); bx(M,(cos(a)*R_,sin(a)*R_,s*.26),(w*.42,w*1.15,w*.95),(st,st2,dk)[j%3],RZ(a)@RY(-.62+.18*ring+r_.uniform(-.25,.25)),.02)
        o=put(M,'Crat%d'%i,'ruins',(0,0,-50),0,1); MV['crat'].append(o)
    # dry grass, brush, roots
    M=C.Mesh(); g=[mat('r6_blade%d'%i,c,.9) for i,c in enumerate(((.24,.22,.07),(.36,.30,.11),(.16,.19,.055)))]
    for i in range(5600):
        x,y=q.uniform(-38,38),q.uniform(-30,46); d=math.hypot(x,y-4)
        if d<9 and q.random()<.93 or d<20 and q.random()<.55 or math.hypot(x-CUT[0],y-CUT[1])<1.6: continue
        z=rz(x,y); h=q.uniform(.25,.95); a=q.uniform(0,6.28); l=q.uniform(-.3,.3); M.add([(x-cos(a)*.05,y-sin(a)*.05,z-.03),(x+cos(a)*.05,y+sin(a)*.05,z-.03),(x+l,y+l*.6,z+h)],[[0,1,2]],g[i%3],'x')
    put(M,'RuinGrass','ruins',shadow=False)
    M=C.Mesh(); [rock(M,(x,y,rz(x,y)+.05),q.uniform(.25,1.5)*(1 if math.hypot(x,y-4)>12 else .4),q,(dk,st2)[i%2]) for i,(x,y) in enumerate((q.uniform(-34,34),q.uniform(-26,44)) for _ in range(120)) if math.hypot(x,y-4)>7]; put(M,'RuinRocks','ruins')
    m=bpy.data.objects['ValeMountains']; o=again(m,'ruins',(0,-14,-3),0,1,'RuinMounts'); o.visible_shadow=False; o=again(m,'ruins',(0,20,-9),pi,1.1,'RuinMountsS'); o.visible_shadow=False
    for i,(x,y,a) in enumerate(((-9,-74,.2),(3,-79,-.1),(14,-73,.4),(-20,-80,0),(24,-82,.3))): c=[o for o in SETS['vale'] if o.name.startswith('Chalet')]; o=again(c[i%len(c)],'ruins',(x,y,rz(x,y)-.5 if abs(y)<62 else 3.4),a+pi,1.1,'FarHome%d'%i)
def menhir_at(M,q,m,x,y,w,d,h,a,c=1.): i0=len(M.v); menhir(M,w,d,h,q,m,c,.8 if c<1 else 0); xf(M,i0,(x,y,rz(x,y)-.2),a)
def signs_plane(img):
    def f(): x,y,z=_attr('uv'); m=X.nt.nodes.new('ShaderNodeTexImage'); m.image=bpy.data.images.load(W+'/signs/'+img); m.image.colorspace_settings.name='Non-Color'; X.link(_v(x,z,0),m.inputs[0]); return X(m.outputs[0]).step(.2,.6)*.92,_mixc(_val('lit',0.),_rgb('col',(.045,.036,.034)),_rgb('gl',(1,.10,.014))),_val('lit')*2.4+.3
    MV['gatem']=m=energy('r6_gate',f); M=C.Mesh(); M.add([(-1,0,-1),(1,0,-1),(1,0,1),(-1,0,1)],[[0,1,2,3]],m,'x'); return M
# ================================================================ more of Heaven
def heaven6():
    iv=marble('h6_white',(.95,.92,.88),(.84,.82,.82),(.92,.70,.36),.12,.30); g=dgold()
    def ff(): x,y,z=_attr('uv'); t=_val('t'); w=_noise(_v(x*5.5,z*2.2-t*1.7,y*7),1.5,5,.6); w2=_noise(_v(x*13,z*3.5-t*2.8,y*3),1.5,3); ed=1-x.abs().step(.55,1.); k=(w*.7+w2*.5+ed*.35-z*.10).step(.42,.78); return k*ed.step(0,.35)*(1-z.step(.80,1.))*.92,_mixc(w2.step(.4,.7),_rgb('a',(.55,.78,.98)),_rgb('b',(1,.98,.93))),_val('e',1.5)
    MV['fallw']=fw=energy('h6_fall',ff); u,v,f=grid(6,18); MV['hfall']=[]
    for i,(x,y,z,w,h,a) in enumerate(((0,82,3,9,78,0),(-26,120,22,6,74,.2),(34,128,18,7,80,-.2),(66,168,34,9,95,-.4),(-72,142,20,8,90,.45),(18,236,44,12,120,0),(-44,214,40,9,110,.1))):
        for j,(k,dy) in enumerate(((1,0),(.62,-1.3))): M=C.Mesh(); q=u*2-1; M.add([(a_*w*k*(1+.35*b),-3.2*math.sin(min(1,b*5)*pi/2)+dy-abs(a_)*.8,-h*b**1.0) for a_,b in zip(q,v)],f,fw,'x',True); o=put(M,'HFall%d_%d'%(i,j),'heaven',(x,y,z),a,1,False); attr(o,'uv',np.stack([q,v*0+i*.37+j*.2,v],1)); MV['hfall'].append(o)
    # a temple of white marble, and the islands the water falls from
    M=C.Mesh(); [bx(M,(0,0,.4+.7*i),(30-2*i,20-2*i,.75),iv,None,.08) for i in range(5)]; z0=3.7
    for x in(-10,-6,-2,2,6,10): [lathe(M,(x,y,z0),[(1.05,0),(1.05,.4),(.80,.7),(.70,6),(.64,10.6),(1.0,11.1),(1.05,11.5)],iv,14) for y in(-5.2,5.2)]
    [lathe(M,(s*10,y,z0),[(1.05,0),(.80,.7),(.64,10.6),(1.05,11.5)],iv,12) for s in(-1,1) for y in(-1.8,1.8)]; bx(M,(0,0,z0+12.3),(24,14,1.7),iv,None,.1); bx(M,(0,0,z0+13.3),(25,15,.4),g,None,.05); M.add([(-12.5,-7.4,z0+13.5),(12.5,-7.4,z0+13.5),(0,-7.4,z0+18.6),(-12.5,7.4,z0+13.5),(12.5,7.4,z0+13.5),(0,7.4,z0+18.6)],[[0,1,2],[4,3,5],[0,2,5,3],[2,1,4,5]],iv,'x'); [M.tube([(-12.5,s*7.5,z0+13.5),(0,s*7.5,z0+18.7),(12.5,s*7.5,z0+13.5)],.35,g,'x',n=6) for s in(-1,1)]; lathe(M,(0,0,z0),[(0,0),(4.0,.1),(4.0,8),(3.2,9),(0,9)],mat('h6_inner',(1,.80,.46),.5,emit=1.1),18); M.ball((0,-7.9,z0+15.6),1.2,g,'x',(1,.4,1)); [add(M,horn([(0,0,z0+18.4),(s*1.6,0,z0+20.5),(s*4.2,0,z0+22.6)],.7,0,7,12,.6),g,'x') for s in(-1,1)]
    tp=static(M,'HTemple'); tp.location=(0,-900,0); ks=[]
    for k in range(2): M=C.Mesh(); islet(M,20,30+8*k,random.Random(k+71),mat('h_lawn',(.24,.40,.22),.9)); o=static(M,'HRock%d'%k); o.location=(0,-900,0); ks.append(o)
    MV['h6']=[]
    for i,(x,y,z,s,a) in enumerate(((0,96,2.6,.72,0),(-26,134,21.4,.74,.35),(36,142,17.4,.76,-.4),(-58,92,-8,.8,.7),(62,98,-4,.85,-.7))): o=again(ks[i%2],'heaven',(x,y,z),i,(s,)*3 if False else s); o2=again(tp,'heaven',(x,y,z),a,s*.92); [setattr(p,'visible_shadow',False) for p in(o,o2)]; MV['h6']+=[(o,z,i),(o2,z,i)]
    [bpy.data.objects.remove(o) for o in(tp,*ks)]
    # rings of light round the great tower, seven small signs drifting
    M=C.Mesh(); [M.tube([(cos(a)*R_,sin(a)*R_,0) for a in[2*pi*i/90 for i in range(91)]],w,mat('h6_ring',(1,.78,.40),.3,emit=1.6),'x',n=6) for R_,w in((30,.5),(34,.22))]; [add(M,horn([(cos(a)*30,sin(a)*30,0),(cos(a)*30,sin(a)*30,3.4),(cos(a)*30,sin(a)*30,6)],.6,0,6,6,1),g,'x') for a in[2*pi*i/18 for i in range(18)]]; MV['hring']=[]
    r0=static(M,'HRing'); r0.location=(0,-900,0)
    for z,s in((46,1.5),(72,1.15),(96,.8)): o=again(r0,'heaven',(15.4,298,z+30),0,s); o.rotation_mode='XYZ'; o.visible_shadow=False; MV['hring'].append(o)
    bpy.data.objects.remove(r0)
DOORY=-70.5
def doors6():   # two leaves of beaten gold, fifteen men high, and what waits behind them
    w=bpy.data.materials['t5_white']; g=mat('t5_gold',(1,.66,.20)); g2=mat('t5_gold2',(.62,.36,.09)); y=DOORY; M=C.Mesh(); hw,hh=8.0,30.
    import bmesh; me=next(o for o in SETS['throne'] if o.name.startswith('HallRib')).data; b=bmesh.new(); b.from_mesh(me); bmesh.ops.delete(b,geom=[q for q in b.verts if abs(q.co.x)<4 and q.co.z<4],context='VERTS'); b.to_mesh(me); b.free()
    for s in(-1,1): bx(M,(s*(hw+10.5),y,30),(21,2.4,62),w,None,.2); [bx(M,(s*(hw+3.5+5*i),y+1.3,30),(1.0,.5,60),g,None,.1) for i in range(4)]; lathe(M,(s*(hw+1.2),y+1.6,0),[(1.6,0),(1.6,1.2),(1.1,1.8),(1.0,hh-1),(1.6,hh),(1.7,hh+.8)],g,18)
    bx(M,(0,y,hh+16),(2*hw+2,2.4,32),w,None,.2); [M.tube([(cos(a)*(hw+q),y+1.6+d,hh+sin(a)*(hw+q)*.72) for a in[pi*i/28 for i in range(29)]],r_,g,'x',n=8) for q,d,r_ in((1.2,.1,.8),(2.6,.0,.35),(-.4,.2,.3))]; [add(M,horn([(cos(a)*(hw+2.6),y+1.6,hh+sin(a)*(hw+2.6)*.72),(cos(a)*(hw+7),y+1.8,hh+sin(a)*(hw+7)*.72)],.55,0,6,7,1),g,'x') for a in[pi*i/14 for i in range(15)]]; [add(M,horn([(s*(hw+2),y+1.8,hh+6+2.2*i),(s*(hw+7),y+2.4,hh+12+2.5*i),(s*(hw+13-i),y+2.6,hh+17+2.6*i)],.8,0,7,14,.6),g,'x') for s in(-1,1) for i in range(5)]; put(M,'DoorWall','throne')
    M=C.Mesh(); q=lambda x:hh+math.sqrt(max(0,1-(x/hw)**2))*hw*.72*.96; n=10; xs=[.06+(hw-.06)*i/n for i in range(n+1)]
    for d in(0,-.9): M.add([(x-hw,d,z) for x in xs for z in(0,q(x))],[([2*i,2*i+2,2*i+3,2*i+1] if d==0 else [2*i+1,2*i+3,2*i+2,2*i]) for i in range(n)],g2,'x')
    M.add([(xs[0]-hw,0,0),(xs[0]-hw,0,q(xs[0])),(xs[0]-hw,-.9,q(xs[0])),(xs[0]-hw,-.9,0)],[[0,1,2,3],[3,2,1,0]],g,'x')
    for j in range(5): z=3.0+6.0*j; bx(M,(-hw/2,.12,z),(hw-1.4,.4,5.0),g,None,.15); bx(M,(-hw/2,.30,z),(hw-2.2,.4,4.2),g2,None,.12); M.tube([(-hw/2+cos(a)*1.35,.62,z+sin(a)*1.35) for a in[i*pi/12 for i in range(25)]],.13,g,'x',n=6); [add(M,horn([(-hw/2+cos(a)*.4,.62,z+sin(a)*.4),(-hw/2+cos(a)*1.9,.62,z+sin(a)*1.9)],.22,0,6,5,1),g,'x') for a in[i*2*pi/(5+j)+pi/2 for i in range(5+j)]]
    for z in(9,15): M.tube([(-1.0+.55*cos(a),.95+.15*sin(a),z*.0+12+.95*sin(a)) for a in[i*pi/10 for i in range(21)]],.13,g,'x',n=6)
    a=put(M,'DoorR','throne',(hw,y+.2,0)); M=None; b=a.copy(); SC.collection.objects.link(b); place('throne',b); b.location=(-hw,y+.2,0); b.scale=(-1,1,1); MV['doors']=(a,b)
def build6():
    build5()
    for f in(ruins,heaven6,doors6,bench6,apart6): q=time.time(); f(); print(f.__name__,round(time.time()-q,1),flush=True)
BENCH=(5.75,4.5)
def bench6():   # in front of his own door, where the last light comes down the street
    x,y=BENCH; M=C.Mesh(); [bx(M,(x+.1+.42*i,y,.72),(.36,3.6,.12),oak2(),None,.03) for i in range(3)]; [bx(M,(x+.5,y+s*1.4,.32),(1.0,.18,.72),oak(),None,.03) for s in(-1,1)]; bx(M,(x+1.35,y,1.45),(.12,3.6,.50),oak2(),RY(.14),.03); [bx(M,(x+1.30,y+s*1.4,1.1),(.12,.16,1.1),oak(),RY(.14),.02) for s in(-1,1)]
    pot(M,(x+.6,y-2.5,vh(x,y)),random.Random(2),.8); M.ball((x+.6,y-2.5,1.25),.55,mat('b6_leaf',(.16,.34,.07),.9),'x',(1,1,.8)); [M.ball((x+.6+.42*cos(i*1.3),y-2.5+.42*sin(i*1.3),1.35+.12*sin(i*2)),.12,mat('c_bloom%d'%(i%4),(1,1,1),.7),'x') for i in range(9)]; put(M,'Bench6','vale')
def apart6():   # what a falling star may smash, and what may stand in front of a face, become things of their own
    import bmesh; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    o=next(q for q in SETS['vale'] if q.name=='ValeClutter'); me=o.data; n=len(me.vertices); co=np.empty(n*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); e=np.empty(len(me.edges)*2,int); me.edges.foreach_get('vertices',e); e=e.reshape(-1,2)
    _,lb=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n)),False); k=np.bincount(lb); c=np.stack([np.bincount(lb,co[:,i])/k for i in range(3)],1)[lb]
    part=np.where((abs(c[:,0])<4)&(c[:,1]>28.5)&(c[:,1]<37.5),1,np.where((c[:,0]>2)&(c[:,1]>-3)&(c[:,1]<10),2,0))
    for q,name in((1,'Fountain'),(2,'PorchClutter')):
        w=o.copy(); w.data=me.copy(); w.name=name; [u.objects.link(w) for u in o.users_collection]; SETS['vale'].append(w); b=bmesh.new(); b.from_mesh(w.data); b.verts.ensure_lookup_table(); bmesh.ops.delete(b,geom=[v for v in b.verts if part[v.index]!=q],context='VERTS'); b.to_mesh(w.data); b.free(); MV[name]=w; print(name,int((part==q).sum()))
    b=bmesh.new(); b.from_mesh(me); bmesh.ops.delete(b,geom=[v for v in b.verts if part[v.index]],context='VERTS'); b.to_mesh(me); b.free()
