"""New places of Episode 3, added to the ones of Episodes 1 and 2. city: the abandoned city above the clouds, round the square and the statue of the First Angel.
ruins gets the wall he goes through and the weapons of a forgotten war; the throne room gets the mirror."""
from world6 import *
from world6 import _pos,_nz,_v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing
import world6
def bk_(name,sc=1.): return bpy.data.materials[name]
STATUE=(0.,52.); TOWER=(27.,13.); GATE8=(0.,-33.); WALL8=(0.,-25.)
def _img(name,vec):
    m=X.nt.nodes.new('ShaderNodeTexImage'); m.image=bpy.data.images.load(W+'/signs/'+name,check_existing=True); m.image.colorspace_settings.name='Non-Color'; X.link(vec,m.inputs[0]); q=X.nt.nodes.new('ShaderNodeSeparateXYZ'); X.nt.links.new(m.outputs['Color'],q.inputs[0]); return [X(o) for o in q.outputs]
def oldmarble(name,a,b,stain,vein,sc=.10,k=0.):   # white once. rain, a thousand years, and gold running through it
    def fn():
        p,(x,y,z)=_pos(); n=_noise(p,sc,6,1.8); w=1-(n-.5).abs().step(0,.022); st=(_noise(_v(x*.9,y*.9,z*.10),.55,5,.6)+(.5-_nz())*.10+k).step(.50,.74); c=_mixc(_noise(p,sc*3.1,4).step(.3,.7),_rgb('a',a),_rgb('b',b)); c=_mixc(st*.62,c,_rgb('s',stain)); return _mixc(w*.55,c,_rgb('v',vein)),_noise(p,2.6,5)*.5+w*.2,None
    return nodesmat(name,fn,.42)
def gold8(): return mat('c8_gold',(1,.63,.20),.26,metal=.92)
def paving():   # inlay that can be lit from the middle outwards, gold for him, red for the other one; and it scorches
    def fn():
        p,(x,y,z)=_pos(); g,j,s=_img('plaza.png',_v(x/62+.5,y/62+.5,0)); R_=(x*x+y*y)**.5; n=_noise(p,.35,6,.7); mo=(_noise(p,.22,5,.5)+j*.10).step(.60,.72)
        c=_mixc(s,_rgb('a',(.42,.42,.46)),_rgb('b',(.86,.82,.75))); c=_mixc(n.step(.35,.75)*.45,c,_rgb('d',(.50,.46,.42))); c=_mixc(mo*.55,c,_rgb('m',(.20,.24,.13))); c=_mixc(j.step(.35,.8)*.85,c,_rgb('j',(.10,.095,.10)))
        ga=g.step(.3,.6); c=_mixc(ga,c,_mixc(n.step(.4,.7),_rgb('g1',(.95,.62,.22)),_rgb('g2',(.50,.33,.13)))); burn=None; heat=None
        for i in range(5):
            d=((x-_val('x%d'%i))*(x-_val('x%d'%i))+(y-_val('y%d'%i,-300.))*(y-_val('y%d'%i,-300.)))**.5/_val('r%d'%i,1.); q=(1.15-d+(n-.5)*.9).step(0,.5); h=(1.05-d+(_noise(p,.9,5,.6)-.5)*1.1).step(.10,.5)*_val('h%d'%i); burn=q if burn is None else burn.op('MAXIMUM',q); heat=h if heat is None else heat.op('MAXIMUM',h)
        c=_mixc(burn*.88,c,_rgb('bn',(.030,.024,.022))); L_=_val('lit',0.); lr=_val('lr',0.); fr=(1-((R_-lr).abs()/3.2)).op('MAXIMUM',0.); li=(ga*1.0+j.step(.55,.9)*.55)*((lr-R_).step(-1.,1.5))*L_+ga*fr*L_*2.0+fr*.10*L_
        hot=(1-(_voro(_v(x,y,_val('t')*.2),1.3,'DISTANCE_TO_EDGE')).step(.0,.10))*heat+heat*.18; e=li*2.6+hot*2.4; gl=_mixc(_val('red',0.),_rgb('gl',(1,.60,.13)),_rgb('rl',(1,.07,.012)))
        c=_mixc((li*1.4).op('MINIMUM',1.),c,gl); c=_mixc((hot*1.6).op('MINIMUM',1.),c,_rgb('ho',(1,.16,.03))); return c,(1-j)*.5+n*.25-ga*.05,e
    MV['pavem']=m=nodesmat('c8_paving',fn,.36); return m
def runeglow(name,a,b):
    def rn(): x,y,z=_attr('uv'); w=(_voro(_v(x,z*1.1,y*7),1.7,'DISTANCE_TO_EDGE')); a_=(1-w.step(.02,.055))*(_noise(_v(x*2,z*2,y),1.3,2)).step(.46,.52)*(1-x.abs().step(.7,.95)); return a_*.92,_mixc(_val('red',0.),_rgb('a',a),_rgb('b',b)),_val('lit',.6)*2.4+.4
    return energy(name,rn)
def spire(M,k,h,w,iv,iv2,g,win,q,broken=0.):   # a tower standing on nothing: tiers, ribs, arches of light, a crown of gold. broken: the crown is gone
    n=(8,12,16,10)[k%4]; tiers=(3,4,3,5)[k%4]; z=0.; r=w; H=h*(1-.45*broken)
    lathe(M,(0,0,0),[(.0,-h*.55),(w*.18,-h*.42),(w*.42,-h*.24),(w*.80,-h*.10),(w*1.35,-1.2),(w*1.5,0),(w*1.5,.7),(w*1.2,.9)],iv2,n*2 if k%2 else n)
    for j in range(tiers):
        th=H/tiers*(1.18-.12*j); r1=r*(.84 if k%2 else .90); lathe(M,(0,0,z),[(r*1.12,0),(r*1.12,.5),(r,.9),(r1,th*.88),(r1*1.16,th*.93),(r1*1.16,th),(r1*.9,th)],iv,n*2 if k%2 else n)
        for i in range(n):
            a=2*pi*i/n+(.0 if j%2 else pi/n); c,s=cos(a),sin(a)
            if i%2==0: M.tube([(c*r*1.03,s*r*1.03,z+.5),(c*(r+r1)*.52,s*(r+r1)*.52,z+th*.5),(c*r1*1.08,s*r1*1.08,z+th*.95)],[r*.10,r*.075,r*.09],iv2,'x',n=6)
            else: hw=r*.16; rr=(r*.62+r1*.38)*1.0; bx(M,(c*rr,s*rr,z+th*.42),(.5,hw*2,th*.42),win,RZ(a),.1); lathe(M,(c*rr,s*rr,z+th*.61),[(hw,0),(hw*.75,hw*.8),(0,hw*1.5)],win,8)
        M.tube([(cos(2*pi*i/n)*r1*1.18,sin(2*pi*i/n)*r1*1.18,z+th) for i in range(n+1)],r*.055,g,'x',n=6); z+=th; r=r1*.93
        if j<tiers-1 and k in(1,3): [M.tube([(cos(a)*r*1.15,sin(a)*r*1.15,z),(cos(a)*r*1.5,sin(a)*r*1.5,z+H*.05),(cos(a)*r*1.05,sin(a)*r*1.05,z+H*.12)],[r*.07,r*.09,.03],g,'x',n=6) for a in[2*pi*i/6 for i in range(6)]]
    if broken:
        for i in range(n*2): a=2*pi*i/(n*2); hh=q.uniform(.6,1)*w*(1.6 if i%5 else 3.0); bx(M,(cos(a)*r*.95,sin(a)*r*.95,z+hh*.4),(r*.30,r*.36,hh),(iv,iv2)[i%2],RZ(a)@RY(q.uniform(-.1,.1)),.12)
        return z
    if k%2: lathe(M,(0,0,z),[(r*1.02,0),(r*1.1,r*.5),(r*.82,r*1.3),(r*.34,r*1.9),(r*.16,r*2.5),(r*.10,r*3.6),(0,r*4.8)],g,20)
    else: lathe(M,(0,0,z),[(r,0),(r*.86,r*.9),(r*.42,r*3.4),(r*.12,r*6.0),(0,r*8.4)],g,n); [add(M,horn([(cos(a)*r*1.0,sin(a)*r*1.0,z),(cos(a)*r*1.45,sin(a)*r*1.45,z+r*1.5),(cos(a)*r*1.2,sin(a)*r*1.2,z+r*3.2)],r*.16,0,6,9,.8),iv,'x') for a in[2*pi*i/6 for i in range(6)]]
    M.tube([(cos(a)*r*1.9,sin(a)*r*1.9,z+r*3.4) for a in[2*pi*i/24 for i in range(25)]],r*.09,g,'x',n=6); return z
def bridge(M,p,q_,w,iv,g,rise=3.,gap=None,n=26):   # an arched road of gold and marble from p to q. gap: the part that fell
    p,q_=V(p),V(q_); d=(q_-p); d.z=0; d.normalize(); s=V((-d.y,d.x,0)); P=[p.lerp(q_,i/n)+V((0,0,sin(pi*i/n)*rise)) for i in range(n+1)]
    for i in range(n):
        if gap and gap[0]<i/n<gap[1]: continue
        a,b=P[i],P[i+1]; c=(a+b)/2; an=math.atan2(d.y,d.x); pit=-math.atan2(b.z-a.z,(b-a).to_2d().length); bx(M,c-V((0,0,.4)),((b-a).length*1.03,w,.8),iv,RZ(an)@RY(pit),.06); [M.tube([a+s*k*w*.5+V((0,0,.1)),b+s*k*w*.5+V((0,0,.1))],.16,g,'x',n=6) for k in(-1,1)]
        if i%2==0: [(bx(M,a+s*k*w*.48+V((0,0,.8)),(.35,.35,1.6),iv,RZ(an),.05),M.ball(a+s*k*w*.48+V((0,0,1.75)),.26,g,'x')) for k in(-1,1)]
        if i%3==0: M.tube([a-V((0,0,.8)),a-V((0,0,.8+w*.35*(1+sin(pi*i/n)))),b-V((0,0,.8))],.22,g,'x',n=6)
def city():
    q=random.Random(808); wh=oldmarble('c8_white',(.90,.88,.84),(.72,.72,.76),(.36,.33,.29),(.86,.62,.28)); w2=oldmarble('c8_white2',(.76,.75,.76),(.60,.61,.66),(.30,.29,.28),(.80,.56,.26),.14,.03); g=gold8(); win=mat('c8_win',(1,.76,.42),.4,emit=1.5); pv=paving(); lf=mat('c8_ivy',(.17,.25,.09),.9)
    MV['rune8']=rn=runeglow('c8_runes',(.62,.86,1),(1,.09,.012)); MV['runeg']=rg=runeglow('c8_runes_gold',(1,.68,.22),(1,.09,.012))
    # ---- the square
    M=C.Mesh(); n=96; k=30; vs=[(cos(2*pi*i/n)*31*j/k,sin(2*pi*i/n)*31*j/k,0.) for j in range(k+1) for i in range(n)]; M.add(vs,[[j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n] for j in range(k) for i in range(n)],pv,'x',True); put(M,'Square','city')
    M=C.Mesh(); lathe(M,(0,0,0),[(0,-34),(3,-29),(8,-20),(15,-11),(24,-5),(31.8,-2.6),(32.6,-1.4),(32.6,-.05),(31.0,-.02)],w2,64); M.tube([(cos(2*pi*i/96)*32.6,sin(2*pi*i/96)*32.6,-.7) for i in range(97)],.30,g,'x',n=6)
    for i in range(64):   # a rail with teeth missing
        a=2*pi*i/64; x,y=cos(a)*31.6,sin(a)*31.6
        if abs(x)<6.5 or (y>-9 and y<-1 and x<0) or q.random()<.26: continue
        h=q.choice((1,1,1,.55)); lathe(M,(x,y,0),[(.42,0),(.42,.2),(.26,.4),(.36,.9*h),(.22,1.5*h),(.42,1.7*h),(.42,1.95*h)],wh,8)
        if h==1 and q.random()<.8: a2=2*pi*(i+1)/64; bx(M,((x+cos(a2)*31.6)/2,(y+sin(a2)*31.6)/2,2.15),(.6,3.2,.34),wh,RZ(a),.05)
    put(M,'SquareRim','city')
    # ---- eight columns round it, some broken, the tops of two never came down
    MV['c8col']=[]
    for i,(a,h,c) in enumerate(((.62,15,1),(1.02,9,0),(-.55,12,0),(-1.05,15,1),(pi-.42,15,1),(pi-1.04,6,0),(pi+.50,10,0),(pi+1.02,15,1))):
        x,y=cos(a)*26.8,sin(a)*26.8; M=C.Mesh(); column6(M,h,wh,w2,q,0,bool(c),.8); M.tube([(cos(b)*1.36,sin(b)*1.36,2.0) for b in[pi*j/10 for j in range(21)]],.13,g,'x',n=6); o=put(M,'C8Col%d'%i,'city',(x,y,0),a); o.rotation_mode='QUATERNION'; MV['c8col'].append((o,x,y,h))
        if not c: M=C.Mesh(); column6(M,3.6,wh,w2,q,.001,i%2==0,.8); o=put(M,'C8Float%d'%i,'city',(x*1.02,y*1.02,h+4.5),a); o.rotation_mode='XYZ'; MV.setdefault('float8',[]).append((o,h+4.5,i))
    M=C.Mesh()   # what fell and stayed
    for x,y,a,h in((-17,17,.5,7),(19,-15,2.4,6),(-22,-9,1.3,5)): i0=len(M.v); column6(M,h,wh,w2,q,.001,False); [M.v.__setitem__(i,V((x,y,.95))+RZ(a).to_3x3()@(RY(pi/2+.02).to_3x3()@V(M.v[i]))) for i in range(i0,len(M.v))]
    for i in range(96):
        a=q.uniform(0,6.28); R_=q.uniform(17,30.5); x,y=cos(a)*R_,sin(a)*R_; w=q.uniform(.35,1.7)
        if abs(x)<5.5: continue
        bx(M,(x,y,w*.16),(w,w*q.uniform(.5,.9),w*q.uniform(.3,.6)),(wh,w2)[i%2],RZ(q.uniform(0,3))@RX(q.uniform(-.35,.35)),.06)
    [leafcloud(M,(cos(a)*r_,sin(a)*r_,.25),q.uniform(.5,1.3),26,((.20,.28,.10),(.30,.36,.14),(.13,.19,.07)),'c8_leaf',q,.34,(1,1,.45)) for a,r_ in[(q.uniform(0,6.28),q.uniform(24,31)) for _ in range(26)] if abs(cos(a)*r_)>6]
    put(M,'SquareRubble','city')
    # ---- obelisks with writing that still burns, one of them for the sword
    MV['obel']=[]
    for i,(x,y,h) in enumerate(((-13.5,24,13),(13.5,24.5,13),(-21,-19,11),(21.5,-20.5,8.5))):
        M=C.Mesh(); r=1.5; n4=lambda z,w:[(-w,-w,z),(w,-w,z),(w,w,z),(-w,w,z)]; bx(M,(0,0,.5),(4.4,4.4,1.0),w2,None,.12); bx(M,(0,0,1.3),(3.6,3.6,.7),wh,None,.1); vs=n4(1.6,r)+n4(h,r*.62)+[(0,0,h+1.8)]; M.add(vs,[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],wh,'x'); M.add(vs[4:],[[0,1,4],[1,2,4],[2,3,4],[3,0,4]],g,'x'); M.tube([V(p) for p in n4(h*.98,r*.66)+n4(h*.98,r*.66)[:1]],.10,g,'x',n=6)
        o=put(M,'Obel%d'%i,'city',(x,y,0)); o.rotation_mode='QUATERNION'; M=C.Mesh(); f=[]
        for a in range(4): R=RZ(a*pi/2); M.add([R@V((-.95,-1.42,2.1)),R@V((.95,-1.42,2.1)),R@V((.66,-.99,h-.5)),R@V((-.66,-.99,h-.5))],[[0,1,2,3]],rg,'x'); f+=[(-1,a*.7+i,0),(1,a*.7+i,0),(1,a*.7+i,h/1.9),(-1,a*.7+i,h/1.9)]
        s=static(M,'ObelRune%d'%i); s.parent=o; s.visible_shadow=False; attr(s,'uv',f); MV['obel'].append((o,x,y,h)); place('city',s)
    # ---- the island of the statue: stairs, two rows of lamps, a base with writing
    x,y=STATUE; M=C.Mesh(); lathe(M,(x,y,0),[(0,-42),(4,-30),(10,-16),(17,-6),(19,-3),(19,.0),(18.4,.3)],w2,40); [lathe(M,(x,y,0),[(r_,z),(r_,z+1.0),(0,z+1.0)],wh,40) for r_,z in((17.0,.2),(15.6,1.2),(14.2,2.2),(12.8,3.2))]; [bx(M,(0,30.6+i*.0,-.35),(13,6,.8),wh,None,.1) for i in(0,)]
    [bx(M,(0,34.2+.95*i,.12+.40*i),(12.5-.12*i,1.1,.46),(wh,w2)[i%2],None,.05) for i in range(10)]; bx(M,(x,y,6.4),(15,13,4.6),wh,None,.25); bx(M,(x,y,8.9),(16,14,.9),w2,None,.15); bx(M,(x,y,9.5),(14.6,12.6,.4),g,None,.08); bx(M,(x,y,4.4),(16.6,14.6,.9),w2,None,.15); [M.tube([(s*7.52,y-6.5,4.8),(s*7.52,y-6.5,8.5)],.28,g,'x',n=8) for s in(-1,1)]
    for s in(-1,1):
        for i in range(3): yy_=30.5+4.2*i; zz=.05+.40*max(0,(yy_-34.2)/.95); lathe(M,(s*7.6,yy_,zz),[(.75,0),(.75,.5),(.30,.9),(.24,3.0),(.55,3.4),(.62,3.6)],wh,10); lathe(M,(s*7.6,yy_,zz+3.6),[(.55,0),(.75,.35),(.60,.75),(.0,.8)],g,12); M.ball((s*7.6,yy_,zz+4.5),.42,win,'x',(1,1,1.4))
    put(M,'StatueIsle','city'); M=C.Mesh(); M.add([(-6.6,y-6.62,4.95),(6.6,y-6.62,4.95),(6.6,y-6.62,8.35),(-6.6,y-6.62,8.35)],[[0,1,2,3]],rg,'x'); o=put(M,'StatueName','city',shadow=False); attr(o,'uv',[(-1.0*0,.3,0),(0,.3,0),(0,.3,0),(0,.3,0)]); attr(o,'uv',[(-.62,1.7,0),(.62,1.7,0),(.62,1.7,1.6),(-.62,1.7,1.6)])
    # ---- the gate he came through: two blocks of the old wall, and behind them the way back, closing
    gx,gy=GATE8; M=C.Mesh(); [bx(M,(gx+s*(6.2+.2*(i%2)),gy,1.6+3.1*i),(4.6-.35*i,4.2-.2*i,3.0),(wh,w2)[i%2],RZ(.04*(-1)**i),.18) for s in(-1,1) for i in range(5)]; [bx(M,(gx+cos(a)*6.4,gy,16.2+sin(a)*5.6),(3.4,3.9,3.6),(wh,w2)[i%2],RY(-a+pi/2),.18) for i,a in enumerate([pi*(j+.5)/7 for j in range(7)]) if i!=4]; M.tube([(gx+cos(a)*4.6,gy-1.9,16+sin(a)*4.6) for a in[pi*i/16 for i in range(17)]],.26,g,'x',n=8); [M.tube([(gx+s*4.5,gy-1.9+3.8*b,.2),(gx+s*4.5,gy-1.9+3.8*b,16)],.26,g,'x',n=8) for s in(-1,1) for b in(0,1)]; [add(M,horn([(gx+s*8.5,gy,8+3*i),(gx+s*(12-i),gy,12+3.4*i),(gx+s*(13.5-2*i),gy,18+3*i)],.9,0,7,14,.6),g,'x') for s in(-1,1) for i in range(3)]; bx(M,(gx,gy+.8,-.8),(11,6,1.5),wh,None,.1); put(M,'Gate8','city')
    M=C.Mesh(); [bx(M,(gx+q.gauss(0,3.2),gy+q.uniform(1.5,7),.4),(q.uniform(.5,1.8),q.uniform(.5,1.4),q.uniform(.4,1.1)),(wh,w2)[i%2],RZ(q.uniform(0,3))@RX(q.uniform(-.5,.5)),.08) for i in range(26)]; put(M,'Gate8Rubble','city')
    def pt(): p,(x,y,z)=_pos(); t=_val('t'); w=_noise(_v(x*.5+t*.3,z*.28-t*1.3,3),1.4,5,1.2); r_=((x-gx)/4.6).abs(); return ((w*1.3+.25-r_*.55).step(.35,.65))*_val('al',.9),_mixc(w.step(.45,.72),_rgb('a',(1,.60,.18)),_rgb('b',(1,.96,.84))),_val('e',2.2)
    MV['way8']=wm=energy('c8_way',pt); M=C.Mesh(); M.add([(gx+x_*4.5,gy+.2,z_) for z_ in(0,8,16,18.6,20.4) for x_ in((-1,0,1) if z_<17 else (-.78,0,.78) if z_<19 else (-.35,0,.35))],[[3*j+i,3*j+i+1,3*j+4+i,3*j+3+i] for j in range(4) for i in range(2)],wm,'x'); MV['way8o']=put(M,'Way8','city',shadow=False)
    # ---- the tower he will be thrown into
    M=C.Mesh(); spire(M,3,44,6.4,wh,w2,g,win,random.Random(5),1.); o=put(M,'Tower8','city',(*TOWER,-.3)); o.rotation_mode='XYZ'; MV['tower8']=o
    M=C.Mesh(); [bx(M,(cos(a)*6.0,sin(a)*6.0,1.0),(2.0,2.4,1.6),(wh,w2)[i%2],RZ(a)@RX(.2*sin(i*3)),.15) for i,a in enumerate([2*pi*j/9 for j in range(9)])]; o=put(M,'TowerFoot','city',(*TOWER,-.2))
    M=C.Mesh(); r_=random.Random(77); B_=mat('c8_hole',(.030,.026,.030),1.); vs=[(0,cos(a)*(3.0+.8*r_.random()),sin(a)*(3.6+.9*r_.random())) for a in[2*pi*i/18 for i in range(18)]]; M.add(vs+[(1.2,0,0)],[[(i+1)%18,i,18] for i in range(18)],B_,'x'); [bx(M,(-.1,cos(a)*3.9,sin(a)*4.6),(.9,1.3,1.1),(wh,w2)[i%2],RX(a+r_.random()),.1) for i,a in enumerate([2*pi*j/15 for j in range(15)])]; MV['hole8']=put(M,'TowerHole','city',(0,0,-400))
    # ---- towers near and far, six deep
    ts=[]; far=[mat('c8_f%d'%i,c,.8) for i,c in enumerate(((.80,.80,.84),(.70,.72,.80)))]
    for k in range(5): M=C.Mesh(); spire(M,k%4,(46,58,40,66,50)[k],(6.5,6.0,8.0,6.6,7)[k],wh,w2,g,win,random.Random(k+60),1. if k==4 else 0.); o=static(M,'TowerK%d'%k); o.location=(0,-900,0); ts.append(o)
    MV['tow8']=[]
    for i,(x,y,z,k,s) in enumerate(((-48,34,-6,0,1.0),(50,44,-10,1,1.05),(-66,-6,-14,3,1.1),(66,-14,-12,2,1.15),(-34,86,-14,1,1.2),(36,92,-10,3,1.15),(-84,60,-20,2,1.5),(92,66,-18,0,1.6),(-20,128,-8,3,1.5),(26,140,-14,0,1.7),(-70,128,-24,1,1.9),(76,132,-20,2,1.8),(-120,20,-30,0,1.9),(124,14,-28,1,1.9),(-46,-52,-16,4,1.1),(48,-58,-18,0,1.2),(-92,-56,-30,3,1.7),(96,-62,-26,1,1.7),(-18,-96,-22,2,1.5),(22,-104,-18,3,1.6),(-58,-120,-30,1,2.0),(66,-128,-26,0,2.1),(0,196,-20,1,2.6),(-60,206,-30,0,2.8),(64,214,-26,3,2.7),(-140,120,-40,3,2.8),(146,128,-36,2,2.9),(-110,-130,-40,0,2.8),(120,-140,-36,3,2.8),(0,-170,-24,1,2.6))): o=again(ts[k],'city',(x,y,z),i*1.3,s,'Tow%d'%i); o.visible_shadow=math.hypot(x,y)<75; MV['tow8'].append((o,z,i))
    [bpy.data.objects.remove(o) for o in ts]
    # ---- roads of gold between them
    M=C.Mesh(); bridge(M,(-32,-5,-.3),(-59,-6,3),6,wh,g,3.0,(.46,.74)); bridge(M,(32.4,-6,-.3),(60,-13,2),6,wh,g,3.4); bridge(M,(-47,42,10),(-35,79,14),4.4,wh,g,4); bridge(M,(48,52,8),(38,84,12),4.4,wh,g,4,(.30,.62)); bridge(M,(-28,88,20),(28,94,24),5,wh,g,9); bridge(M,(-78,64,18),(-56,36,14),4,wh,g,5,(.55,.75)); bridge(M,(84,66,20),(58,46,14),4,wh,g,5); bridge(M,(-62,-14,12),(-50,-46,10),4.4,wh,g,4); bridge(M,(64,-22,12),(52,-52,8),4.4,wh,g,4,(.4,.6)); bridge(M,(-40,-58,18),(42,-62,20),5,wh,g,12,(.62,.72)); bridge(M,(-14,132,40),(22,140,46),4,wh,g,6); bridge(M,(-10,-98,30),(16,-104,34),4,wh,g,6); put(M,'Bridges8','city')
    # ---- the guards: angels of stone as high as houses, one has lost his head
    gs=[]
    for k in(0,1): M=C.Mesh(); guardian(M,k); lathe(M,(0,0,-4.6),[(0,-26),(3,-20),(7,-9),(11,-2),(11.5,0),(11.5,.7),(0,.7)],w2,24); o=static(M,'GuardK%d'%k); o.location=(0,-900,0); gs.append(o)
    MV['guard8']=[(again(gs[k],'city',(x,y,z),a,s,'Guard8_%d'%i),z,i) for i,(x,y,z,a,s,k) in enumerate(((-40,14,1.5,1.35,.82,0),(43,28,2,-1.9+pi/2*0+.45,.82,0),(-24,49,3,.42,.80,0),(24,49,3,-.42,.80,1),(-38,-26,1,2.1,.80,1),(40,-32,1.5,-2.2,.80,0),(-58,66,12,.9,1.1,0),(60,72,14,-.9,1.1,0)))]; [bpy.data.objects.remove(o) for o in gs]
    # ---- islands, temples and water that falls into the clouds: Heaven's own stone
    H={o.name.split('.')[0]:o for o in SETS['heaven']}; [again(H[n],'city',(0,0,-6),0,1,'C8'+n).__setattr__('visible_shadow',False) for n in('CloudSea',)]
    tm=MV['h6'][1][0]; rk=MV['h6'][0][0]; isl=[MV['isles'][i][0] for i in range(4)]; MV['h8']=[]
    for i,(x,y,z,s,a) in enumerate(((-30,176,22,1.0,.2),(104,24,16,.95,-1.2),(-104,-22,18,1.0,1.4),(30,-142,20,1.0,pi))): o=again(rk,'city',(x,y,z),i,s); o2=again(tm,'city',(x,y,z),a,s*.92); MV['h8']+=[(o,z,i),(o2,z,i)]
    for i,(x,y,z,s) in enumerate(((-120,170,40,1.8),(110,190,54,2.0),(-44,300,70,2.6),(150,-60,40,1.8),(-150,-70,46,1.9),(60,-230,60,2.4),(-70,-250,50,2.3),(170,290,80,3.0),(-190,240,90,3.0))): o=again(isl[i%4],'city',(x,y,z),i*1.1,s); MV['h8'].append((o,z,i+3))
    [setattr(o,'visible_shadow',False) for o,*_ in MV['h8']]
    fl=[H['HFall0_0'],H['HFall0_1'],H['HFall1_0'],H['HFall1_1']]; MV['fallo']=[]
    for i,(x,y,z,a,s) in enumerate(((-18.6,45,-1.4,-1.35,.62),(18.6,45,-1.4,1.35,.62),(-31.5,-9,-1.6,-1.25,.55),(29,-16,-1.5,1.0,.55),(-36,86,2,-.4,.8),(40,92,6,.5,.8),(104,8,14,0,.9),(-92,-22,16,.9,.9),(-30,160,20,0,1.1),(66,-50,2,0,.8),(-120,150,38,0,1.5),(110,170,52,0,1.6))): [again(fl[(i%2)*2+j],'city',(x,y,z),a,s,'C8Fall%d_%d'%(i,j)).__setattr__('visible_shadow',False) for j in(0,1)]
    # ---- pieces of the city that never decided to fall
    MV['bits8']=[]
    for i in range(16):
        M=C.Mesh(); r_=random.Random(i+500); a=i*2.4; R_=36+9*(i%4); z=8+3.1*((i*7)%11); k=i%4
        if k==0: bx(M,(0,0,0),(5,4,1.4),wh,None,.15); bx(M,(.4,.2,1.2),(3.2,2.8,1.2),w2,None,.1); rock(M,(0,0,-1.6),2.2,r_,w2)
        elif k==1: column6(M,6,wh,w2,r_,.001,True)
        elif k==2: [bx(M,(cos(b)*5,0,sin(b)*5),(1.9,2.2,2.1),(wh,w2)[j%2],RY(-b+pi/2),.12) for j,b in enumerate([pi*(j+.5)/8 for j in range(6)])]; M.tube([(cos(b)*3.9,-1.1,sin(b)*3.9) for b in[pi*j/14 for j in range(11)]],.16,g,'x',n=6)
        else: [bx(M,(0,.9*j,.42*j),(5-.2*j,1,.5),(wh,w2)[j%2],None,.05) for j in range(6)]; rock(M,(0,2,-1.0),1.8,r_,w2)
        o=put(M,'Bit8_%d'%i,'city',(cos(a)*R_,8+sin(a)*R_,z)); o.rotation_mode='XYZ'; o.visible_shadow=False; MV['bits8'].append((o,z,i))
    M=C.Mesh(); mist=C.Mesh(); m=bpy.data.materials['h_cloud']; [puffy(mist,(cos(a)*R_,sin(a)*R_+10,z),s,m,q) for a,R_,z,s in[(q.uniform(0,6.28),q.uniform(46,120),q.uniform(-34,-16),q.uniform(5,12)) for _ in range(34)]]; o=put(mist,'Mist8','city',shadow=False); MV['mist8']=o
def wall8():   # the wall in the ruins nobody could open, and the same wall a second later
    q=random.Random(31); st=bpy.data.materials['r6_stone']; dk=bpy.data.materials['r6_stone2']; g=gold8(); X0,Y0=WALL8
    for broke in(0,1):
        M=C.Mesh()
        for j in range(8):
            for i in range(9):
                w=2.6; x=(i-4+(.5 if j%2 else 0))*w; z=.9+1.75*j; d=math.hypot(x,(z-5.4)*1.05)
                if abs(x)>11.6 or (j==7 and q.random()<.45) or (j==6 and q.random()<.2): continue
                if broke and d<4.4+q.uniform(-.4,.6): continue
                t=broke*max(0,1-(d-4.4)/4)*.22; bx(M,(X0+x,Y0+q.uniform(-.12,.12)-t*3,rz(X0+x,Y0)+z),(w-.10,2.2,1.68),(st,dk)[(i+j)%2],RZ(q.uniform(-.02,.02)-t*q.uniform(-1,1))@RY(t*q.uniform(-1,1)),.12)
        [menhir_at(M,q,dk,X0+s*13.4,Y0,3.4,3.0,17,.04*s) for s in(-1,1)]; [M.tube([(X0+s*(5.6+.1*sin(z)),Y0+1.35,z) for z in(.5,4,8,12.6)],.16,g,'x',n=6) for s in(-1,1)]
        if broke: [rock(M,(X0+q.gauss(0,4.6),Y0+q.gauss(0,2.6),.3),q.uniform(.4,1.3),q,(st,dk)[i%2]) for i in range(34)]
        else: M.tube([(X0+cos(a)*3.9,Y0+1.25,5.6+sin(a)*3.9) for a in[pi*i/20 for i in range(41)]],.20,g,'x',n=8)
        MV['wall8%d'%broke]=put(M,'Wall8_%d'%broke,'ruins')
    p=C.Mesh(); m=runeglow('w8_rune',(1,.62,.16),(1,.09,.012)); MV['wallm']=m; p.add([(-3.4,1.34,2.2),(3.4,1.34,2.2),(3.4,1.34,9.0),(-3.4,1.34,9.0)],[[0,1,2,3]],m,'x'); o=put(p,'WallSign','ruins',(X0,Y0,0),0,1,False); attr(o,'uv',[(-.7,4.2,0),(.7,4.2,0),(.7,4.2,2),(-.7,4.2,2)]); MV['walls']=o
    def pt(): p,(x,y,z)=_pos(); t=_val('t'); w=_noise(_v(x*.35+t*.3,z*.3-t*1.1,3),1.4,5,1.2); r_=(((x-X0)/6)*((x-X0)/6)+((z-5.6)/6)*((z-5.6)/6))**.5; return (w*.9+.85-r_*1.0).step(.25,.6),_mixc(w.step(.42,.70),_rgb('a',(1,.58,.16)),_rgb('b',(1,.97,.86))),_val('e',2.4)
    MV['way6']=wm=energy('w8_way',pt); M=C.Mesh(); M.add([(X0-7,Y0-.6,0),(X0+7,Y0-.6,0),(X0+7,Y0-.6,12.5),(X0-7,Y0-.6,12.5)],[[0,1,2,3]],wm,'x'); MV['way6o']=put(M,'WallWay','ruins',shadow=False)
    # weapons of a war nobody remembers, standing where they were dropped
    M=C.Mesh(); stl=mat('a8_steel',(.40,.38,.37),.38,metal=.85); br=mat('a8_bronze',(.42,.26,.10),.45,metal=.8); rg=mat('a8_rag_top',(.34,.05,.04),.95)
    for i in range(34):
        a=q.uniform(0,6.28); R_=q.uniform(9.5,27); x,y=cos(a)*R_,2+sin(a)*R_
        if abs(x)<4.5 or math.hypot(x-CUT[0],y-CUT[1])<2.2: continue
        R=RZ(q.uniform(0,6.28))@RX(q.uniform(-.45,.45)); b=V((x,y,rz(x,y)-.5)); f=lambda x_,y_,z_:b+R@V((x_,y_,z_)); s=q.uniform(.9,1.6); k=i%3
        if k<2: M.add([f(-.17*s,0,0),f(0,-.05*s,0),f(.17*s,0,0),f(0,.05*s,0),f(-.15*s,0,3.0*s),f(0,-.045*s,3.0*s),f(.15*s,0,3.0*s),f(0,.045*s,3.0*s)],[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],stl,'x'); M.tube([f(-.62*s,0,3.05*s),f(.62*s,0,3.05*s)],.09*s,br,'x',n=6); M.tube([f(0,0,3.05*s),f(0,0,3.95*s)],.075*s,rg,'x',n=6); M.ball(f(0,0,4.0*s),.14*s,br,'x')
        else: M.tube([f(0,0,0),f(0,0,6.0*s)],.07*s,oak(),'x',n=6); add(M,horn([f(0,0,5.9*s),f(0,0,6.5*s),f(0,0,7.3*s)],.20*s,0,4,6,1),stl,'x'); M.add([f(0,.02,5.6*s),f(1.5*s,.10,5.5*s),f(1.1*s,.0,4.9*s),f(1.6*s,.12,4.4*s),f(0,.02,4.3*s)],[[0,1,2,3,4]],rg,'x')
    for i in range(9): a=i*2.4+.5; x,y=cos(a)*(11+i),2+sin(a)*(10+i); lathe(M,(x,y,rz(x,y)+.12),[(1.15,0),(1.05,.16),(.4,.32),(0,.36)],(stl,br)[i%2],20)
    put(M,'OldArms','ruins')
def mirror8():   # a disc of gold hanging in front of the throne; what it shows is set shot by shot
    g=mat('t5_gold',(1,.66,.20)); M=C.Mesh(); [M.tube([(cos(a)*r_,0,sin(a)*r_) for a in[pi*i/36 for i in range(73)]],w,g,'x',n=8) for r_,w in((5.2,.34),(5.9,.14))]; [add(M,horn([(cos(a)*5.3,0,sin(a)*5.3),(cos(a)*(6.6+.9*(i%2)),-.1,sin(a)*(6.6+.9*(i%2))),(cos(a+.06)*(7.2+1.5*(i%2)),0,sin(a+.06)*(7.2+1.5*(i%2)))],.24,0,6,9,.8),g,'x') for i,a in enumerate([2*pi*j/20 for j in range(20)])]; o=put(M,'Mirror8','throne',(0,-900,0)); o.rotation_mode='XYZ'
    def fn(): x,y,z=_attr('uv'); t=_val('t'); w=_noise(_v(x*3,z*3,t*.5),1.6,3,.6); r_=((x-.5)*(x-.5)+(z-.5)*(z-.5))**.5; m=X.nt.nodes.new('ShaderNodeTexImage'); m.name='show'; m.interpolation='Linear'; X.link(_v(x+(w-.5)*.030*_val('rip',1.),z+(w-.5)*.030,0),m.inputs[0]); c=X(m.outputs[0]); ed=r_.step(.40,.50); return X.nt and (1-ed*.0),_mixc(ed*.75+(w-.62).step(0,.1)*.12,c,_rgb('g',(1,.72,.30))),_val('e',1.25)
    MV['mirm']=m=energy('t8_mirror',fn); M=C.Mesh(); n=48; M.add([(0,0,0)]+[(cos(2*pi*i/n)*5.1,0,sin(2*pi*i/n)*5.1) for i in range(n)],[[0,1+i,1+(i+1)%n] for i in range(n)],m,'x'); d=put(M,'Mirror8Glass','throne',(0,0,0),0,1,False); d.parent=o; attr(d,'uv',[(.5,0,.5)]+[(.5+.5*cos(2*pi*i/n),0,.5+.5*sin(2*pi*i/n)) for i in range(n)]); MV['mirror']=o
def build8():
    build6()
    for f in(city,wall8,mirror8): q=time.time(); f(); print(f.__name__,round(time.time()-q,1),flush=True)
