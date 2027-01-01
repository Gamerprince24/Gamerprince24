"""The places of Episode 6. hall9 + hall10: the abyssal throne room, and in it a relic. heaven: as it was before the betrayal. library: where it found him. council: where they turned. war: what was left of the council. first: the place that is older than all of them."""
import bmesh
from world10 import *
from world10 import _img,_pos,_nz,_v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing
import world10,world4,world6
from world9 import _spin
from world4 import heaven,puffy,leafcloud,islet,lowfolk,dgold
from world6 import heaven6
RELIC=V((0.,46.2,5.6)); SYMB=V((0.,84.,10.)); GIANT=V((0.,620.,40.))   # the relic; the sealed sign; whoever waits beyond the First Creation
WH=lambda:marble('k_white',(.95,.92,.88),(.84,.82,.82),(.92,.70,.36),.12,.26); BL=lambda:marble('k_blue',(.58,.68,.84),(.46,.58,.78),(.94,.80,.50),.2,.14); GO=lambda:mat('t5_gold',(1,.66,.20),.20,metal=.95); GO2=lambda:mat('t5_gold2',(.62,.36,.09),.32,metal=.9); SI=lambda:mat('k_silver',(.80,.86,.95),.22,metal=.95); LAMP=lambda:mat('k_lamp',(1,.80,.42),.4,emit=2.6)
ring_=lambda R_,z=0.,n=48,cx=0.,cy=0.:[(cx+cos(2*pi*i/n)*R_,cy+sin(2*pi*i/n)*R_,z) for i in range(n+1)]
def bridge(M,a,b,w=3.,rise=5.,n=18,m=None,g=None,arch=True):   # a white road through the air, hung on gold
    a,b=V(a),V(b); m=m or WH(); g=g or GO(); d=b-a; s=V((-d.y,d.x,0)).normalized(); P=[a+d*(i/n)+V((0,0,rise*sin(pi*i/n))) for i in range(n+1)]; vs=[p+s*q*w/2+V((0,0,z)) for p in P for q,z in((-1,0),(1,0),(1,-.9),(-1,-.9))]; M.add(vs,[[4*i+j,4*i+(j+1)%4,4*i+4+(j+1)%4,4*i+4+j][::-1] for i in range(n) for j in range(4)],m,'x')
    for q in(-1,1):
        M.tube([p+s*q*w*.5+V((0,0,1.3)) for p in P],.13,g,'x',n=6); M.tube([p+s*q*w*.5+V((0,0,.02)) for p in P],.17,g,'x',n=6); [M.tube([p+s*q*w*.5,p+s*q*w*.5+V((0,0,1.3))],.11,m,'x',n=6) for p in P[::1]]
        if arch: [M.tube([P[k]+s*q*w*.45+V((0,0,-.5)),P[k].lerp(P[k+3],.5)+s*q*w*.45+V((0,0,-.6-d.length*.045)) if 0 else P[k]+s*q*w*.45+V((0,0,-d.length*.10*(1-abs(2*k/n-1)*.3)))],.34,m,'x',n=7) for k in range(3,n-2,4)]
    if arch: hh=d.length*.20; [M.tube([a+d*.5+V((0,0,rise))+(d.normalized()*cos(t)*d.length*.30+V((0,0,sin(t)*hh-1)))+s*q*w*.55 for t in np.linspace(0,pi,21)],.30,g,'x',n=7) for q in(-1,1)]
def flowers(M,c,r,n,q,cols=((.45,.72,1),(1,.84,.42),(.98,.96,1),(.72,.60,1)),hs=(.5,1.3),name='k_bloom'):   # they make their own light
    st=mat('k_stem',(.10,.26,.12),.8); cs=[mat('%s%d'%(name,i),c_,.5,emit=1.15) for i,c_ in enumerate(cols)]
    for i in range(n):
        a,R_=q.uniform(0,6.283),r*math.sqrt(q.random()); x,y=c[0]+cos(a)*R_,c[1]+sin(a)*R_; h=q.uniform(*hs); dx=q.uniform(-.15,.15); M.tube([(x,y,c[2]),(x+dx,y,c[2]+h)],[.035,.02],st,'x',n=4); m=cs[q.randrange(len(cs))]; z=c[2]+h; k=q.uniform(.13,.24); M.ball((x+dx,y,z+.03),k*.42,mat('k_pollen',(1,.78,.3),.5,emit=2.),'x'); vs=[];f=[]
        for j in range(5): b=2*pi*j/5+i; i0=len(vs); vs+=[(x+dx,y,z),(x+dx+cos(b-.42)*k,y+sin(b-.42)*k,z+k*.45),(x+dx+cos(b)*k*1.7,y+sin(b)*k*1.7,z+k*.75),(x+dx+cos(b+.42)*k,y+sin(b+.42)*k,z+k*.45)]; f.append([i0,i0+1,i0+2,i0+3]); f.append([i0+3,i0+2,i0+1,i0])
        M.add(vs,f,m,'x')
def tree11(M,x,y,z,h,q): bk=mat('k_bark',(.80,.76,.72),.7); M.tube([(x,y,z),(x+.25*sin(x),y+.2,z+h*.35),(x-.2,y,z+h*.62)],[.42,.28,.16],bk,'x',n=8); [M.tube([(x,y+.1,z+h*.42),(x+cos(a)*h*.28,y+sin(a)*h*.28,z+h*.78)],[.16,.05],bk,'x',n=6) for a in(.4,2.3,4.4)]; leafcloud(M,(x,y,z+h*.84),h*.36,90,((1,.86,.56),(1,.94,.78),(.96,.74,.42)),'k_leaf',q,.62)
def spire11(M,x,y,z,w,h,m,g,win=True):   # a tower of this city: drum, waist, balcony, lantern, needle
    lathe(M,(x,y,z),[(w*1.3,0),(w*1.05,h*.05),(w*.92,h*.30),(w*.80,h*.52),(w*1.16,h*.545),(w*1.16,h*.575),(w*.70,h*.59),(w*.58,h*.80),(w*.86,h*.82),(w*.86,h*.84),(w*.50,h*.85)],m,16); lathe(M,(x,y,z+h*.85),[(w*.62,0),(w*.74,w*.5),(w*.48,w*1.3),(w*.12,w*2.2),(w*.06,w*4.0),(0,w*5.2)],g,14); [M.tube(ring_(w*k,z+h*f,24,x,y),w*.045,g,'x',n=5) for k,f in((1.18,.56),(.95,.30),(.88,.83))]
    win and [bx(M,(x+cos(a)*w*k,y+sin(a)*w*k,z+h*f),(w*.10,w*.20,h*.055),LAMP(),RZ(a),None or .01) for f,k in((.14,.99),(.24,.93),(.38,.86),(.68,.64)) for a in[2*pi*i/7+f*9 for i in range(7)]]
def heaven11():   # the age of gold: one more city, gardens, bridges, the terrace where two friends used to stand
    q=random.Random(601); w,b_,g,si=WH(),BL(),GO(),SI(); fw=MV['fallw']
    M=C.Mesh(); islet(M,13.5,26,random.Random(5),w); lathe(M,(0,0,-.8),[(0,.78),(4.2,.78)],b_,48,False); [lathe(M,(0,0,-.8),[(r0,.78),(r1,.78)],m,72,False) for r0,r1,m in((4.2,4.5,g),(4.5,8.4,w),(8.4,8.7,g),(8.7,11.2,b_),(11.2,11.6,g),(11.6,13.6,w))]; lathe(M,(0,0,-1.2),[(13.6,1.18),(14.0,1.0),(14.0,.2),(13.2,-.8)],w,72)
    for i in range(40):
        a=2*pi*(i+.5)/40
        if abs((a-pi/2+pi)%(2*pi)-pi)<.17: continue
        lathe(M,(cos(a)*13.2,sin(a)*13.2,0),[(.22,0),(.30,.12),(.14,.3),(.24,.7),(.13,1.05),(.22,1.2)],w,8)
    for a0,a1 in((pi/2+.17,pi*1.5-.0),(-pi/2+.0,pi/2-.17)): M.tube([(cos(a)*13.2,sin(a)*13.2,1.3) for a in np.linspace(a0,a1,40)],.19,g,'x',n=7)
    put(M,'K11Terrace','heaven'); M=C.Mesh()
    for s in(-1,1):   # beds of flowers, lamps, white trees
        for a in(.35,-.35,-.95): x,y=s*cos(a)*10.4,sin(a)*10.4; lathe(M,(x,y,0),[(1.7,0),(1.8,.5),(1.55,.5),(1.5,.35),(0,.45)],w,20); M.tube(ring_(1.72,.5,24,x,y),.07,g,'x',n=5); flowers(M,(x,y,.4),1.4,34,q)
        x,y=s*2.4,13.0; lathe(M,(x,y,0),[(.9,0),(.9,.5),(.45,.8),(.34,3.6),(.7,4.0),(.8,4.3)],w,14); M.ball((x,y,5.0),.55,LAMP(),'x'); [add(M,horn([(x+cos(a)*.6,y+sin(a)*.6,4.3),(x+cos(a)*.9,y+sin(a)*.9,5.2),(x+cos(a)*.25,y+sin(a)*.25,6.2)],.10,0,5,9,.8),g,'x') for a in[k*pi/3 for k in range(6)]]
    [tree11(M,x,y,0,h,q) for x,y,h in((-9.4,-6.2,7.5),(9.8,-5.6,8.4))]; put(M,'K11Garden','heaven')
    M=C.Mesh(); bridge(M,(0,13.4,-.1),(0,80,2.6),5.2,7,26,w,g)
    for a,b,r_,k in(((-7,98,3),(-22,126,21),3,2.6),((7,100,3),(31,133,18),3,2.6),((-12,92,2),(-46,90,-7),2,2.6),((12,94,2),(49,96,-3),2,2.6),((-34,142,22),(-66,188,38),6,4),((42,150,18),(70,188,34),6,4)): bridge(M,a,b,k,r_,14,w,g)
    put(M,'K11Bridges','heaven',shadow=False)
    # the great city: a citadel on its own land, and land after land behind it
    M=C.Mesh(); [lathe(M,(0,0,z),[(R_,0),(R_*1.03,3),(R_*1.03,5),(R_*.96,6),(R_*.96,h)],w if k%2 else b_,56) for k,(R_,z,h) in enumerate(((66,0,16),(52,15,16),(38,30,18),(25,47,22)))]; [M.tube(ring_(R_,z,80),1.0,g,'x',n=6) for R_,z in((68,5),(53.5,20),(39,35),(25.8,52))]
    for R_,z,n_,w_,h in((59,15,22,3.0,46),(45,30,16,3.2,64),(31,47,11,3.6,86),(0,66,1,9,190)): [spire11(M,cos(2*pi*(i+.5)/n_)*R_,sin(2*pi*(i+.5)/n_)*R_,z,w_*(1+.25*(i%3==0)),h*(1+.28*(i%3==0)+.10*sin(i*2.3)),w,g) for i in range(n_)]
    for i in range(18): a=2*pi*i/18; x,y=cos(a)*67.6,sin(a)*67.6; M.tube([(x+sin(a)*cos(t)*4.4,y-cos(a)*cos(t)*4.4,1+sin(t)*10) for t in np.linspace(0,pi,13)],.8,g,'x',n=6)
    islet(M,74,90,random.Random(9),w); cit=static(M,'K11Citadel'); place('heaven',cit); cit.location=(0,620,10); cit.scale=(1.35,)*3; MV['cit']=cit; MV['h11']=[]
    far=[again(cit,'heaven',p,i*.7,s,'K11Cit%d'%i) for i,(p,s) in enumerate((((-420,560,60),.62),((430,640,36),.70),((-250,820,130),.66),((270,900,150),.72),((-560,300,20),.44),((560,330,44),.42),((-300,-420,10),.6),((340,-380,30),.62)))]; MV['h11']+=[(o,o.location.z,i) for i,o in enumerate([cit,*far])]
    K0=[o for o,_,_ in MV['isles'][:4]]; T0=next(o for o in SETS['heaven'] if o.data.name.startswith('HTemple') or o.name.startswith('HTemple'))
    for i,(x,y,z,s) in enumerate(((-62,60,26,.8),(70,54,34,.9),(-110,96,58,1.2),(118,104,66,1.3),(-96,250,84,1.6),(104,262,92,1.6),(-40,330,40,1.5),(56,340,54,1.5),(-190,300,20,2.),(200,320,10,2.),(-150,20,40,1.2),(158,10,46,1.3),(-120,-90,30,1.3),(120,-100,20,1.3),(0,-150,38,1.8),(-60,-210,66,1.6),(80,-220,60,1.7))): o=again(K0[i%4],'heaven',(x,y,z),i*1.9,s,'K11Isle%d'%i); MV['h11'].append((o,z,i+9)); i%3==1 and MV['h11'].append((again(T0,'heaven',(x*.86,y*.9+14,z-10),i*.8,1.0*s,'K11Tmp%d'%i),z-10,i+9))
    u,v,f=grid(6,18); q_=u*2-1   # more light that pours
    for i,(x,y,z,w_,h,a) in enumerate(((-62,48,24,5,70,.2),(70,42,32,5,80,-.2),(0,527,26,46,230,0),(-62,545,26,20,220,.25),(62,545,26,20,220,-.25),(-110,82,55,8,110,.3),(118,90,63,8,120,-.3),(-30,536,92,10,70,.1),(30,536,92,10,70,-.1),(-398,520,64,24,200,.4),(410,594,40,24,200,-.4))):
        M=C.Mesh(); M.add([(a_*w_*(1+.35*b),-3.2*math.sin(min(1,b*5)*pi/2)-abs(a_)*.8,-h*b) for a_,b in zip(q_,v)],f,fw,'x',True); o=put(M,'K11Fall%d'%i,'heaven',(x,y,z),a,1,False); attr(o,'uv',np.stack([q_,v*0+i*.43,v],1))
    for o in SETS['heaven']: o.name.startswith('K11') and not o.name.startswith(('K11Ter','K11Gar')) and setattr(o,'visible_shadow',False)
# ================================================================ the library
LZ=60.   # the wall with the sealed door
def library11():
    q=random.Random(611); w,b_,g,g2=WH(),BL(),GO(),GO2(); wd=nodesmat('l_wood',lambda:(lambda p,n:(_mixc(n.step(.3,.7),_rgb('a',(.20,.13,.09)),_rgb('b',(.36,.25,.17))),n,None))(_pos(True)[0],_noise(_v(_pos(True)[1][0]*6,_pos(True)[1][1]*6,_pos(True)[1][2]*.6),1.1,5,.6)),.5); cs=[mat('l_book%d'%i,c,.62) for i,c in enumerate(((.62,.50,.30),(.20,.30,.46),(.76,.70,.58),(.34,.14,.12),(.18,.30,.26),(.52,.40,.56),(.84,.80,.72)))]; gl=mat('l_glow',(1,.80,.44),.4,emit=1.8); bg=mat('l_glowb',(.46,.72,1),.4,emit=1.9)
    ks=[]
    for k in range(3):   # a bay: fourteen shelves, every book its own height, some of them awake. faces +X, centre at the floor
        M=C.Mesh(); bx(M,(-1.0,0,21),(.3,11.2,42),wd,None,.05); [bx(M,(-.1,s*5.5,21),(2.0,.45,42),wd,None,.06) for s in(-1,1)]; [M.tube([(1.0,s*5.5,0),(1.0,s*5.5,42)],.12,g,'x',n=6) for s in(-1,1)]; add(M,horn([(.9,-5.5,42),(.9,-3,45.2),(.9,0,46.4)],.35,.1,6,12,1),g,'x'); add(M,horn([(.9,5.5,42),(.9,3,45.2),(.9,0,46.4)],.35,.1,6,12,1),g,'x')
        for j in range(14):
            z=.5+2.95*j; bx(M,(-.1,0,z),(1.9,11,.24),wd,None,.03); bx(M,(.88,0,z),(.10,11,.16),g,None,.02); y=-5.1
            while y<5.0:
                t=q.uniform(.16,.44); h=q.uniform(1.3,2.35); r_=q.random()
                if r_<.06: M.ball((.1,y+.5,z+.65),.5,(g,bg)[q.randrange(2)],'x'); y+=1.1; continue
                if r_<.10: y+=q.uniform(.5,1.2); continue
                m=cs[q.randrange(7)] if q.random()>.035 else (gl,bg)[q.randrange(2)]; bx(M,(-.05+q.uniform(-.1,.1),y+t/2,z+.12+h/2),(1.3,t*.93,h),m,RX(q.choice((0,0,0,0,.10,-.10))),.0); t>.3 and [bx(M,(.64,y+t/2,z+.12+h*e),(.06,t*.95,.07),g,None,0) for e in(.2,.8)]; y+=t
        o=static(M,'LBay%d'%k); o.location=(0,-900,0); ks.append(o)
    for j in range(8):
        for s in(-1,1): again(ks[(j+(s>0))%3],'library',(s*17,-39+13*j,0),0 if s<0 else pi)
    [bpy.data.objects.remove(o) for o in ks]; M=C.Mesh()
    lathe(M,(0,0,0),[(2.1,0),(2.1,.8),(1.5,1.3),(1.5,1.9),(1.15,2.4)]+[(1.1-.01*i,3+4*i) for i in range(10)]+[(1.5,41),(2.3,43.2),(2.3,44.2)],w,20); [M.tube(ring_(r_,z,24),.13,g,'x',n=6) for r_,z in((1.95,1),(1.5,1.6),(1.16,13.6),(1.16,14.3),(1.12,28.3),(1.6,41.2),(2.3,43.7))]; [M.tube([(cos(a)*1.13,sin(a)*1.13,3),(cos(a)*1.05,sin(a)*1.05,40)],.07,g,'x',n=4) for a in[2*pi*i/10 for i in range(10)]]; co=static(M,'LCol'); co.location=(0,-900,0); [again(co,'library',(s*14.6,-45.5+13*j,0),0) for j in range(9) for s in(-1,1)]; bpy.data.objects.remove(co)
    M=C.Mesh()   # floor, galleries, ribs, lamps
    for j in range(28):
        for i in range(-4,5): bx(M,(i*3.9,-46+3.9*j,-.12),(3.82,3.82,.24),(w,b_)[(i+j)%2] if abs(i)>1 else w,None,.03)
    [bx(M,(s*5.85,5,-.01),(.26,112,.10),g,None,.02) for s in(-1,1)]; put(M,'LFloor','library'); M=C.Mesh()
    for s in(-1,1):
        for z in(14.,28.2): bx(M,(s*14.5,6,z),(3.4,108,.5),w,None,.08); bx(M,(s*12.8,6,z+.05),(.2,108,.7),g,None,.05); M.tube([(s*12.85,-46,z+1.6),(s*12.85,LZ,z+1.6)],.12,g,'x',n=6); [M.tube([(s*12.85,-46+2.17*i,z+.2),(s*12.85,-46+2.17*i,z+1.6)],.07,g,'x',n=5) for i in range(49)]
        bx(M,(s*19.5,6,24),(1.5,110,50),w,None,.2)
        for y,z0 in((-20,.3),(19,14.5),(45,.3)): [M.tube([(s*(15.3),y+d,z0),(s*(13.2),y+d,z0+12.6)] if z0<1 else [(s*15.2,y+d,z0),(s*13.3,y+d,z0+13)],.10,wd,'x',n=6) for d in(-.8,.8)]; [M.tube([(s*(15.3-2.1*k/9),y-.8,z0+12.6*k/9),(s*(15.3-2.1*k/9),y+.8,z0+12.6*k/9)],.07,wd,'x',n=5) for k in range(1,9)]
    for j in range(9): y=-45.5+13*j; M.tube([(14.6*cos(a),y,44+13*sin(a)) for a in np.linspace(0,pi,25)],.8,w,'x',n=9); M.tube([(13.7*cos(a),y,44+12.1*sin(a)) for a in np.linspace(0,pi,25)],.18,g,'x',n=6)
    for j in range(6): y=-33+16*j; M.tube([(0,y,57),(0,y,37)],.06,g,'x',n=4); [M.tube(ring_(r_,z,28,0,y),.14,g,'x',n=6) for r_,z in((2.9,35.6),(2.0,36.8))]; [M.ball((cos(a)*2.9,y+sin(a)*2.9,36.1),.28,LAMP(),'x',(1,1,1.5)) for a in[2*pi*i/9 for i in range(9)]]
    for x,y in((-8.5,-8),(8.6,10),(-8.4,30)):   # great globes of worlds that were only planned
        lathe(M,(x,y,0),[(1.7,0),(1.7,.5),(.7,.9),(.5,2.2),(.9,2.6)],g2,14); M.ball((x,y,4.9),1.9,mat('l_globe%d'%int(x+9),((.24,.42,.66),(.62,.44,.26))[x>0],.35,metal=.2),'x'); [M.tube([(x+cos(a)*2.4*cos(k),y+cos(a)*2.4*sin(k),4.9+sin(a)*2.4) for a in np.linspace(0,2*pi,33)],.08,g,'x',n=5) for k in(.3,1.4,2.4)]
    put(M,'LStone','library')
    def vf(): p,(x,y,z)=_pos(); st=_voro(_v(x*.9,y*.9,z*.9),.62).step(.05,.13); nb=_noise(p,.05,5,1.).step(.35,.7); return _mixc(st,_rgb('st',(1,.88,.60)),_mixc(nb,_rgb('a',(.030,.06,.20)),_rgb('b',(.12,.20,.46)))),None,(1-st)*2.0+.10+nb*.10
    M=C.Mesh(); nu,ny=24,18; M.add([(15.6*cos(pi*i/nu),-47+6.4*j,44+14.2*sin(pi*i/nu)) for j in range(ny) for i in range(nu+1)],[[j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i] for j in range(ny-1) for i in range(nu)],nodesmat('l_vault',vf,.7),'x',True); put(M,'LVault','library',shadow=False)
    def sh(): x,y,z=_attr('uv'); q_=1-x.abs()**1.4; n_=_noise(_v(x*2.0+z*9,y*.3,_val('t')*.08),1.7,2); return q_*(n_*1.6-.25)*(1-y*.75)*(y*6).op('MINIMUM',1.)*_val('al',.14),_rgb('col',(1,.90,.66)),_val('e',1.6)
    MV['lshaft']=sm=energy('l_shaft',sh); M=C.Mesh(); uv=[]; u,v,f=grid(7,8)
    for j in range(7): M.add([V((15-27*b,-39+14*j+(a*2-1)*2.6,40-40*b)) for a,b in zip(u,v)],f,sm,'x'); uv.append(np.stack([u*2-1,v,0*u+j*.7],1))
    o=put(M,'LShafts','library',shadow=False); attr(o,'uv',np.concatenate(uv))
    # the sealed door and the room that was never on any plan
    nt=nodesmat('l_night',lambda:(lambda p,n:(lambda s:(_mixc(s,_mixc(n.step(.35,.7),_rgb('a',(.030,.024,.058)),_rgb('b',(.15,.11,.24))),_rgb('s',(1,.56,.16))),n,s*1.0*_val('k',.6)))((1-_voro(p,.16,'DISTANCE_TO_EDGE').step(.0,.010))*_noise(p,.10,3).step(.50,.62)))(_pos()[0],_noise(_pos()[0],.3,6,.8)),.24,.3); MV['night']=nt; R0,ZC=7.2,9.4; M=C.Mesh(); nn=40
    hole=[(R0*cos(2*pi*i/nn),ZC+R0*sin(2*pi*i/nn)) for i in range(nn)]
    def outr(i): a=2*pi*i/nn; c_,s_=cos(a),sin(a); k=min((19.5/abs(c_) if abs(c_)>1e-6 else 1e9),((58-ZC)/s_ if s_>1e-6 else 1e9),((ZC)/-s_ if s_<-1e-6 else 1e9)); return (k*c_,ZC+k*s_)
    for y_,fl in((LZ,0),(LZ+2.2,1)): M.add([(x,y_,z) for x,z in hole]+[(x,y_,z) for x,z in[outr(i) for i in range(nn)]],[[i,(i+1)%nn,nn+(i+1)%nn,nn+i][::1 if fl else -1] for i in range(nn)],w,'x')
    M.add([(x,y_,z) for y_ in(LZ,LZ+2.2) for x,z in hole],[[i,(i+1)%nn,nn+(i+1)%nn,nn+i] for i in range(nn)],g,'x',True); [M.tube([(r_*cos(a),LZ-.15,ZC+r_*sin(a)) for a in np.linspace(0,2*pi,61)],t_,g,'x',n=8) for r_,t_ in((R0+.5,.42),(R0+1.7,.16),(R0+3.2,.26))]; [add(M,horn([(cos(a)*(R0+3.2),LZ-.1,ZC+sin(a)*(R0+3.2)),(cos(a)*(R0+5.4),LZ-.1,ZC+sin(a)*(R0+5.4))],.34,0,5,5,1),g,'x') for a in[2*pi*i/24 for i in range(24)]]
    [bx(M,(0,LZ-1.5+.9*i-2.2,.18+.36*i),(15-.8*i,3.4-.0*i,.36),w if i%2 else b_,None,.04) for i in range(5)]; bx(M,(0,LZ+1.2,1.02),(13,3.6,1.9),w,None,.05); put(M,'LDoorWall','library'); MV['ldoor']=[]
    for s in(-1,1):   # two halves of a golden sun
        M=C.Mesh(); ar=[pi/2+s*(-pi)*i/24 for i in range(25)]; P=[(R0*.985*cos(a),ZC+R0*.985*sin(a)) for a in ar]; [M.add([(x,y_,z) for x,z in P],[list(range(25))[::-1] if y_<LZ+1 else list(range(25))],g2,'x') for y_ in(LZ+.5,LZ+1.3)]; M.add([(x,y_,z) for y_ in(LZ+.5,LZ+1.3) for x,z in P],[[i,i+1,26+i,25+i] for i in range(24)]+[[i+25,26+i,i+1,i] for i in range(24)],g,'x'); M.tube([(s*-.0+(.1 if s>0 else -.1)*-1*0,LZ+.4,ZC-R0*.97),(0,LZ+.4,ZC+R0*.97)],.10,g,'x',n=5)
        for r_,t_ in((6.2,.16),(4.3,.13),(2.0,.20)): M.tube([(r_*cos(a),LZ+.42,ZC+r_*sin(a)) for a in ar],t_,g,'x',n=6)
        [add(M,horn([(cos(a)*2.3,LZ+.42,ZC+sin(a)*2.3),(cos(a)*4.1,LZ+.35,ZC+sin(a)*4.1)],.28,0,5,6,.6),g,'x') for a in[pi/2-s*(pi*(i+.5)/7) for i in range(7)]]; o=put(M,'LLeaf%d'%s,'library'); MV['ldoor'].append((o,s))
    M=C.Mesh(); R_=21.; nu,nv=40,16; D=[(cos(2*pi*i/nu)*R_*sin(pi*(.06+.80*j/(nv-1))),84+sin(2*pi*i/nu)*R_*sin(pi*(.06+.80*j/(nv-1))),10+R_*cos(pi*(.06+.80*j/(nv-1)))) for j in range(nv) for i in range(nu)]
    F_=[[j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i] for j in range(nv-1) for i in range(nu)]; F_=[f_ for f_ in F_ if not (sum(D[k][1] for k in f_)/4<68 and abs(sum(D[k][0] for k in f_)/4)<9 and sum(D[k][2] for k in f_)/4<20)]; M.add(D,F_,nt,'x',True); lathe(M,(0,84,0),[(0,-.02),(17,-.02)],nt,48,False); bx(M,(0,66,-.1+.9),(10,9,.3),nt,None,.05); [bx(M,(0,70.5+1.0*i,.85-.22*i),(10,1.1,.3),nt,None,.04) for i in range(4)]; [M.tube(ring_(r_,.06,72,0,84),.09,g,'x',n=5) for r_ in(4,7.5,11.5,15.5)]
    for i in range(9): a=2*pi*(i+.5)/9+pi/2; x,y=cos(a)*16.4,84+sin(a)*16.4; (abs(x)>6.5 or y>84) and add(M,horn([(x,y,0),(x*1.03,84+(y-84)*1.03,9),(x*.86,84+(y-84)*.86,19),(x*.45,84+(y-84)*.45,26)],1.1,.1,6,22,.6),nt,'x')
    put(M,'LChamber','library',shadow=False)
    MV['lbook']=[]   # books that go back to their places by themselves
    for k in range(3):
        M=C.Mesh(); [M.add([(0,-.9,0),(s*1.15,-.9,.42),(s*1.2,.9,.42),(0,.9,0)],[[0,1,2,3],[3,2,1,0]],cs[k*2],'x') for s in(-1,1)]; [M.add([(0,-.82,.05+.03*j),(s*.55,-.82,.34+.04*j),(s*1.08,-.82,.44+.05*j),(s*1.08,.82,.44+.05*j),(s*.55,.82,.34+.04*j),(0,.82,.05+.03*j)],[[0,1,4,5],[1,2,3,4],[5,4,1,0],[4,3,2,1]],cs[6],'x') for s in(-1,1) for j in range(3)]; o=static(M,'LBookK%d'%k); o.location=(0,-900,0)
        [MV['lbook'].append((again(o,'library',(0,-900,0),0,1.,'LBk%d_%d'%(k,i)),k*9+i)) for i in range(9)]; bpy.data.objects.remove(o)
    for o,_ in MV['lbook']: o.rotation_mode='XYZ'
# ================================================================ the council
CR7=14.6   # how far from the middle each of them stands
SEAT7=[pi/2+2*pi*k/7 for k in range(7)]   # the angle of each place. 0 is Seraphiel's, straight ahead of the door
PL7=lambda k,r=CR7:(cos(SEAT7[k])*r,sin(SEAT7[k])*r)
def inlay(name,img,set_,r,z,cols=((.80,.48,.12),(1,.78,.36)),e=.7,parent=None):   # a sign cut into a floor; lit says how awake it is
    def fn(): x,y,_=_attr('uv'); g=_img(img,_v(x,y,0))[0]; lt=_val('lit',0.); R_=((x-.5)*(x-.5)+(y-.5)*(y-.5))**.5*2; w=_noise(_v(x*9,y*9-_val('t')*.5,_val('t')*.3),1.,3,.6); k=(lt*1.15-R_).step(0,.12); return g.step(.25,.6)*(.55+.45*k),_mixc(k,_rgb('a',cols[0]),_rgb('b',cols[1])),.30+k*(.9+w*1.2)*_val('e',e*2)
    m=energy(name,fn); o=sheets(name,set_,[(-r,-r,z),(r,-r,z),(r,r,z),(-r,r,z)],[[0,1,2,3]],m,[(0,0,0),(1,0,0),(1,1,0),(0,1,0)],False,False); return m
def council_floor(M,R1=31.,test=lambda a,r:True,z=0.):
    w,b_,g=WH(),BL(),GO(); bands=[(0,4.0,b_),(4.0,4.35,g),(4.35,10.4,w),(10.4,10.8,g),(10.8,18.2,b_),(18.2,18.6,g),(18.6,25.4,w),(25.4,25.8,g),(25.8,R1,b_)]
    for r0,r1,m in bands:
        n=max(14,int(r1*(1.15 if m is not g else 1.6)))
        for i in range(n):
            a,b=2*pi*i/n,2*pi*(i+1)/n-(.02/max(1,r1)*4 if m is not g else 0)
            if not test((a+b)/2,(r0+r1)/2): continue
            k=3; M.add([(cos(a+(b-a)*j/k)*e,sin(a+(b-a)*j/k)*e,z+h) for h in(0,-1.) for e in(r0+.03,r1-.03) for j in range(k+1)],[[j,j+1,k+2+j,k+1+j][::-1] for j in range(k)]+[[k+1+j,k+2+j,3*k+4+j,3*k+3+j][::-1] for j in range(k)],m,'x')
def council11():
    w,b_,g,g2=WH(),BL(),GO(),GO2(); M=C.Mesh(); council_floor(M); [lathe(M,(*PL7(k),0),[(3.1,0),(3.1,.35),(2.9,.42),(2.7,.42),(2.7,.75),(0,.76)],(w,g)[0],30,False) for k in range(7)]; [M.tube(ring_(3.02,.38,36,*PL7(k)),.08,g,'x',n=6) for k in range(7)]; put(M,'CFloor','council'); MV['cin']=inlay('c_inlay','grand.png','council',13.0,.035)
    M=C.Mesh()
    for k in range(7):   # behind everyone a stone as tall as a house, with a place for the sign
        a=SEAT7[k]; c_=mat('c_arch%d'%k,tuple(.35*x+.10 for x in ARCH[k]),.35,metal=.5); i0=len(M.v); bx(M,(0,0,1.0),(8.4,4.0,2.0),w,None,.2); bx(M,(0,0,11),(6.2,1.8,19),w,None,.25); [bx(M,(s*3.5,-.2,11.6),(1.0,2.6,21),b_,None,.2) for s in(-1,1)]; [lathe(M,(s*3.5,-.2,22),[(.9,0),(1.0,.5),(.5,1.5),(.1,2.8),(0,4.)],g,10) for s in(-1,1)]; M.add([(-3.1,-.9,20.5),(3.1,-.9,20.5),(0,-.9,26.5),(-3.1,.9,20.5),(3.1,.9,20.5),(0,.9,26.5)],[[0,1,2],[4,3,5],[0,2,5,3],[2,1,4,5]],w,'x'); M.tube([(-3.2,-1.,20.4),(0,-1.,26.7),(3.2,-1.,20.4)],.22,g,'x',n=6); [M.tube([(r_*cos(t),-1.05,14.5+r_*sin(t)) for t in np.linspace(0,2*pi,41)],t_,g,'x',n=6) for r_,t_ in((2.7,.20),(2.35,.07))]; M.cyl((0,-.95,14.5),2.6,.12,mat('t5_disc',(.10,.12,.22),.35,metal=.5),'x',axis='Y',n=36); [bx(M,(s*1.5,-1.0,6),(.25,.25,8),c_,None,.05) for s in(-1,0,1)]
        T=Matrix.Translation((cos(a)*21.2,sin(a)*21.2,0))@RZ(a-pi/2); [M.v.__setitem__(i,T@M.v[i]) for i in range(i0,len(M.v))]
    put(M,'CStones','council'); M=C.Mesh(); fl=[(2.0,0),(2.0,1.0),(1.5,1.6),(1.6,2.1),(1.25,2.8)]+[(1.2-.012*j,3+j*2.6) for j in range(12)]+[(1.3,32.4),(2.0,33.6),(2.4,35.0),(2.4,36)]; lathe(M,(0,0,0),fl,w,20); [M.tube(ring_(r_,z,24),.15,g,'x',n=6) for r_,z in((1.9,1.3),(1.5,2.8),(1.75,33.4),(2.4,35.4),(1.22,14.),(1.2,15.))]; [add(M,horn([(cos(a)*1.3,sin(a)*1.3,30.8),(cos(a)*2.1,sin(a)*2.1,33.0),(cos(a)*2.7,sin(a)*2.7,33.6),(cos(a)*2.5,sin(a)*2.5,32.6)],.32,0,6,10,.6),g,'x') for a in[i*pi/4 for i in range(8)]]; co=static(M,'CCol'); co.location=(0,-900,0); MV['ccol']=[]
    for i in range(21):
        a=pi/2+2*pi*(i+.5)/21
        if abs((a+pi/2+pi)%(2*pi)-pi)<.10: continue
        MV['ccol'].append(again(co,'council',(cos(a)*29.4,sin(a)*29.4,0),a,1.,'CCol%d'%i))
    bpy.data.objects.remove(co); M=C.Mesh(); lathe(M,(0,0,36),[(27.4,0),(31.6,0),(31.6,3),(32.4,3.4),(32.4,4.2),(27.4,4.2),(27.4,0)],w,84); [M.tube(ring_(r_,z,90),.24,g,'x',n=6) for r_,z in((27.4,36.3),(27.3,40.0),(32.4,39.8))]
    for i in range(21):
        a=pi/2+2*pi*(i+.5)/21; P=[(cos(a)*r_,sin(a)*r_,z) for r_,z in((29,40),(28.2,47),(25.4,54),(20.6,60),(14.5,64),(8.6,66))]; M.tube(P,[.9,.85,.75,.62,.5,.42],w,'x',n=8); M.tube([(x*.965,y*.965,z-.5) for x,y,z in P],.13,g,'x',n=5)
    [M.tube(ring_(r_,z,80),t_,m,'x',n=8) for r_,z,t_,m in((8.6,66,1.0,g),(20.6,60,.4,w),(26.6,51,.4,w),(5.6,66.5,.25,g))]; [add(M,horn([(cos(a)*8.6,sin(a)*8.6,66),(cos(a)*4.6,sin(a)*4.6,65.2)],.35,0,5,6,.7),g,'x') for a in[2*pi*i/14 for i in range(14)]]; put(M,'CDome','council',shadow=False)
    def gf(): p,(x,y,z)=_pos(); st=1-_voro(_v(x*.9,y*.9,z*.9),.50).step(.05,.12); nb=_noise(p,.04,5,1.).step(.35,.7); return (nb*.3+.55+st).op('MINIMUM',1.)*.92,_mixc(st,_mixc(nb,_rgb('a',(.05,.10,.28)),_rgb('b',(.20,.32,.62))),_rgb('s',(1,.90,.66))),.42+st*2.2+nb*.2
    M=C.Mesh(); pr=[(29.4,40),(28.6,47),(25.8,54),(21,60),(14.8,64),(8.8,66)]; n=84; M.add([(cos(2*pi*i/n)*r_,sin(2*pi*i/n)*r_,z) for r_,z in pr for i in range(n)],[[k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i] for k in range(5) for i in range(n)],energy('c_sky',gf),'x',True); M.mats[0].surface_render_method='DITHERED'; put(M,'CGlass','council',shadow=False)
    M=C.Mesh(); cl=MV['cloudm']; r=random.Random(8); [puffy(M,(cos(a)*R_,sin(a)*R_,z),s,cl,r) for a,R_,z,s in[(r.uniform(0,6.28),r.uniform(60,210),r.uniform(-34,-8),r.uniform(12,24)) for _ in range(46)]]; put(M,'CClouds','council',shadow=False)
    for i in range(9): a=2*pi*i/9+.35; R_=(150,210,120)[i%3]; o=again(MV['isles'][i%4][0],'council',(cos(a)*R_,sin(a)*R_,(4,22,-4)[i%3]),i*1.3,(1.4,2.,1.2)[i%3],'CIsle%d'%i); o.visible_shadow=False
    sm=MV['lshaft'].copy(); sm.name='c_shaft'; MV['cshaft']=sm; u,v,f=grid(7,8); M=C.Mesh(); uv=[]
    for j in range(5): a=j*2*pi/5+.3; d=V((-sin(a),cos(a),0)); M.add([V((0,0,66))+V((cos(a)*(4+13*b),sin(a)*(4+13*b),-66*b))+d*((a_*2-1)*(2.+2.6*b)) for a_,b in zip(u,v)],f,sm,'x'); uv.append(np.stack([u*2-1,v,0*u+j*.9],1))
    o=put(M,'CShafts','council',shadow=False); attr(o,'uv',np.concatenate(uv))
# ================================================================ what is left of it
def storm11():   # the sky of the betrayal. gold where they stand, deep blue above, red where it burns. uv: direction
    def fn():
        x,y,z=_attr('uv'); t=_val('t'); h=z.op('MAXIMUM',0.)+.20; px,py=x/h,y/h; r_=(px*px+py*py)**.5; px,py=_spin(px,py,(r_+.25).op('LOGARITHM',2.718)*-.95*_val('sw',.6)-t*.035+_val('bend',0.)*2.6/(r_+.4)); w=_noise(_v(px*.9,py*.9+t*.05,t*.04),1.25,8,1.1); w2=_noise(_v(px*3.0-t*.07,py*3.0,t*.06+7),1.3,5,.6); k=w*.74+w2*.34; lo=1-z.step(.0,.45); q=_val('gold',0.)
        c=_mixc(k.step(.34,.56),_rgb('a',(.008,.014,.046)),_rgb('b',(.040,.085,.25))); c=_mixc(k.step(.60,.78)*(.35+lo*.6),c,_rgb('d',(.95,.46,.10))); c=_mixc((w2.step(.55,.72)*lo*.8),c,_rgb('cr',(.72,.07,.05))); c=_mixc(lo*lo*.45,c,_rgb('hz',(.18,.10,.14))); g=_mixc(k.step(.35,.68),_rgb('g1',(.52,.17,.015)),_rgb('g2',(1,.54,.11))); eye=(1-r_/1.1).op('MAXIMUM',0.)**2.; c=_mixc((q*(.55+k*.8)).op('MINIMUM',1.),c,g); c=_mixc(eye*_val('eye',.8),c,_rgb('ey',(1,.74,.32)))
        return z*0+1.,c,(.40+k.step(.45,.72)*.75+eye*1.6*_val('eye2',.8)+_val('fl',0.)*k*1.1+q*.18)*_val('e',1.)
    m=energy('w11_sky',fn); m.surface_render_method='DITHERED'; return m
def dome11(name,set_,m,R_=980,lo=-.5): nu,nv=121,37; u_,v_,f=grid(nu,nv); a=u_*2*pi; e=lo+(pi/2-lo)*v_; D=np.stack([np.cos(a)*np.cos(e),np.sin(a)*np.cos(e),np.sin(e)],1); return sheets(name,set_,D*R_,f,m,D,False)
def war11():
    q=random.Random(621); w,b_,g=WH(),BL(),GO(); br=nodesmat('w11_rock',lambda:(lambda p,n:(_mixc((_nz()*.5+n*.9).step(.45,1.),_rgb('a',(.085,.080,.105)),_rgb('b',(.38,.34,.34))),n,None))(_pos()[0],_noise(_pos()[0],.4,7,.6)),.75); MV['wsky']=storm11(); dome11('WSky','war',MV['wsky'],lo=-.75)
    edge=lambda a:24+5.0*sin(a*3+.6)+3.0*sin(a*7+1.3)+1.6*sin(a*13); M=C.Mesh(); council_floor(M,31.,lambda a,r_:r_<edge(a)); [lathe(M,(*PL7(k),0),[(3.1,0),(3.1,.35),(2.9,.42),(2.7,.42),(2.7,.75),(0,.76)],w,30,False) for k in range(7)]
    nu=46; vs=[]
    for j in range(8): e=j/7; vs+=[(cos(2*pi*i/nu)*(edge(2*pi*i/nu)-.6)*(1-e)**.55+(q.uniform(-1,1) if 0<j<7 else 0),sin(2*pi*i/nu)*(edge(2*pi*i/nu)-.6)*(1-e)**.55+(q.uniform(-1,1) if 0<j<7 else 0),-.9-34*e**1.15) for i in range(nu)]
    M.add(vs,[[j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i][::-1] for j in range(7) for i in range(nu)],br,'x')
    for i in range(21):   # stumps of the ring of columns
        a=pi/2+2*pi*(i+.5)/21; h=(4,9,2.6,14,6,3)[i%6]; r_=29.4*.93
        if edge(a)<25 or h>10 and i%4==0: continue
        r_=min(r_,edge(a)-1.6); x,y=cos(a)*r_,sin(a)*r_; n=16; M.add([(x+cos(2*pi*k/n)*1.2,y+sin(2*pi*k/n)*1.2,(0 if z==0 else h+1.1*sin(k*1.9+i)+.7*sin(k*3.1))) for z in(0,1) for k in range(n)]+[(x,y,h-.2)],[[k,(k+1)%n,n+(k+1)%n,n+k] for k in range(n)]+[[n+k,n+(k+1)%n,2*n] for k in range(n)],w,'x'); lathe(M,(x,y,0),[(2.0,0),(2.0,1.0),(1.5,1.6),(1.3,2.0)],g,18)
    for i in range(34):
        a=q.uniform(0,6.28); r_=q.uniform(19.4,edge(a)-1.)
        if min((V((cos(a)*r_,sin(a)*r_,0))-V((*PL7(k),0))).length for k in range(7))>4: bx(M,(cos(a)*r_,sin(a)*r_,.4),(q.uniform(.6,2.2),q.uniform(.5,1.6),q.uniform(.5,1.6)),(w,b_,g)[q.randrange(3)],RZ(q.uniform(0,3))@RX(q.uniform(-.6,.6)),.08)
    put(M,'WFloor','war'); MV['win']=inlay('w_inlay','grand.png','war',13.0,.035)
    fr=[]   # land that was a city this morning
    for k in range(4):
        M=C.Mesh(); r_=random.Random(k+640); nu=26; R_=(16,22,12,30)[k]; D_=(26,34,20,44)[k]; vs=[]
        for j in range(8): e=j/7; vs+=[(cos(2*pi*i/nu)*R_*(1-e)**.6*(1+.20*sin(i*1.3+k)+.12*sin(i*2.9+j)),sin(2*pi*i/nu)*R_*(1-e)**.6*(1+.20*cos(i*1.1+k)+.12*cos(i*2.3+j)),-D_*e**1.2+(r_.uniform(-1.3,1.3) if 0<j<7 else 0)) for i in range(nu)]
        M.add(vs+[(0,0,.8)],[[j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i][::-1] for j in range(7) for i in range(nu)]+[[i,(i+1)%nu,8*nu] for i in range(nu)],br,'x')
        for i in range((4,6,3,9)[k]):   # towers that end in the air
            a=i*2.4+k; r0=R_*.62*math.sqrt((i+.3)/(4,6,3,9)[k]); x,y=cos(a)*r0,sin(a)*r0; h=r_.uniform(8,26)*(1+.3*(k==3)); wd=r_.uniform(1.7,2.9); n=14; M.add([(x+cos(2*pi*j/n)*wd*(1-.12*z),y+sin(2*pi*j/n)*wd*(1-.12*z),(0 if z==0 else h+2.4*sin(j*1.7+i)+1.4*sin(j*3.3))) for z in(0,1) for j in range(n)],[[j,(j+1)%n,n+(j+1)%n,n+j] for j in range(n)]+[[n+(j+1)%n,n+j,j,(j+1)%n] for j in range(n)],(w,b_)[i%2],'x'); M.tube(ring_(wd*1.03,h*.4,16,x,y),.22,g,'x',n=5); r_.random()<.6 and [bx(M,(x+cos(b)*wd*.97,y+sin(b)*wd*.97,h*.3),(.2,.5,1.4),mat('w_burn',(1,.38,.08),.5,emit=3.),RZ(b),.02) for b in(.3,1.9,3.8,5.1)]
        [M.tube([(R_*.8*cos(t),0+k,1+R_*.55*sin(t)) for t in np.linspace(.0,(1.9,2.3,1.4,2.6)[k],14)],1.0,w,'x',n=7)]; o=static(M,'WFrK%d'%k); o.location=(0,-900,0); fr.append(o)
    MV['wisl']=[]
    for i,(x,y,z,k,s) in enumerate(((-54,66,4,0,1.),(58,72,10,1,1.),(0,120,-10,3,1.2),(-110,110,36,1,1.3),(116,130,44,0,1.5),(-44,190,60,2,1.6),(60,210,76,3,1.1),(-190,210,20,3,1.6),(190,240,10,1,2.2),(-30,300,120,0,2.0),(0,420,40,3,2.6),(-78,10,30,2,1.1),(84,4,24,2,1.2),(-66,-60,12,1,.9),(64,-70,20,0,1.),(0,-120,30,3,1.1),(-130,-120,60,0,1.8),(140,-130,50,1,1.6),(40,-200,80,2,2.),(-60,-240,20,3,1.8))): o=again(fr[k],'war',(x,y,z),i*1.7,s,'WFr%d'%i); o.rotation_mode='XYZ'; o.visible_shadow=False; MV['wisl'].append((o,V((x,y,z)),i,i*1.7))
    [bpy.data.objects.remove(o) for o in fr]
    MV['wtow']=[]   # towers on their way down
    for i,(x,y,z,s,ax) in enumerate(((-84,150,-20,1.,1),(96,176,-16,1.2,-1),(-30,250,-30,1.5,-1),(150,60,-26,.9,1),(-150,50,-30,1.1,-1),(24,360,-40,2.,1))): M=C.Mesh(); spire11(M,0,0,0,5.,74,w,g); o=static(M,'WTower%d'%i); place('war',o); o.location=(x,y,z); o.scale=(s,)*3; o.rotation_mode='XYZ'; o.visible_shadow=False; MV['wtow'].append((o,i,ax,V((x,y,z)))) if 1 else None
    def cf(): p,(x,y,z)=_pos(); n=_noise(p,.030,5,.4); gl=_val('k',.4); return _mixc(((z+78)*.022+(n-.5)*.7+_nz()*.35).step(.25,.95),_rgb('lo',(.075,.085,.17)),_rgb('hi',(.86,.58,.34))),None,.16+gl*(1-((z+80)*.02)).op('MAXIMUM',0.)*n
    MV['wcloud']=cm=nodesmat('w_cloud',cf,1.); M=C.Mesh(); r=random.Random(3); MV['wpuff']=[]
    for i in range(190): a=r.uniform(0,6.28); R_=r.uniform(50,520); s=r.uniform(11,28)*(1+R_/600); puffy(M,(cos(a)*R_,sin(a)*R_,-66-r.uniform(0,20)-R_*.03),s,cm,r)
    put(M,'WClouds','war',shadow=False)
    def rf(): x,y,z=_attr('uv'); t=_val('t'); n=_noise(_v(x*2.2,y*9-t*1.1,z*3),1.3,5,.9); n2=_noise(_v(x*5,y*18-t*2.3,z),1.3,3); ed=1-x.abs()**1.6; k=(n*.8+n2*.4+ed*.4); return k.step(.70,1.)*ed.step(0,.6)*y.step(0.,.5)*(3.-y).step(0.,.5)*_val('al',.9),_mixc(n2.step(.48,.75),_rgb('a',(1,.40,.05)),_rgb('b',(1,.84,.46))),_val('e',.9)+n*.5
    MV['wriv']=m=energy('w_river',rf); P=[];UV=[];F_=[]; nu,nv=5,60; u,v,f=grid(nu,nv)   # rivers of gold in the air
    for i,(a0,R_,z,am,wd) in enumerate(((.3,120,70,16,9),(2.2,170,104,22,12),(4.1,230,60,26,14),(1.2,330,150,40,22))): i0=len(P); P+=[((R_+am*sin(b*9+i))*cos(a0+b*3.6)+0*a,(R_+am*sin(b*9+i))*sin(a0+b*3.6),z+am*.8*sin(b*7+i*2)+(a*2-1)*wd*(.6+.5*sin(b*11))) for a,b in zip(u,v)]; UV+=[(a*2-1,b*3,i*1.7) for a,b in zip(u,v)]; F_+=[[k+i0 for k in g_] for g_ in f]
    sheets('WRivers','war',P,F_,m,UV,False)
# ================================================================ older than heaven and hell
def voidsky():
    def fn():
        x,y,z=_attr('uv'); t=_val('t'); wv=_val('wave',-9.); p=_v(x,y,z); w=_noise(_v(x*1.7+t*.006,y*1.7,z*1.7),1.3,8,1.3); w2=_noise(_v(x*4+2,y*4,z*4+t*.01),1.3,6,.8); d=_noise(_v(x*2.2-5,y*2.2,z*2.2),1.2,7,1.6)
        c=_mixc(w.step(.42,.72),_rgb('a',(.002,.002,.006)),_rgb('b',(.050,.014,.13))); c=_mixc((w2*w).step(.26,.42),c,_rgb('c',(.030,.070,.28))); c=_mixc((d.step(.58,.80)*w2.step(.4,.7)),c,_rgb('g',(.85,.46,.14))); lane=1-(d-.52).abs().step(.0,.05); c=_mixc(lane*.7,c,_rgb('k',(.001,.001,.002)))
        s1=(1-_voro(_v(x*26,y*26,z*26),1.).step(.035,.11)); s2=(1-_voro(_v(x*58+t*.02,y*58,z*58),1.).step(.04,.16))*w2.step(.35,.65); tw=.6+.4*((x*91+y*57+t*2.2).sin()); st=(s1*1.4+s2*.8)*tw*(1-lane*.8); a=(x*_val('wx',0.)+y*_val('wy',1.)+z*_val('wz',0.)); ring=(1-((a*-1+1)-wv).abs()/.10).op('MAXIMUM',0.)
        c=_mixc((st).op('MINIMUM',1.),c,_mixc(_noise(p,9.,1),_rgb('s1',(.72,.80,1)),_rgb('s2',(1,.84,.60)))); c=_mixc(ring*.85,c,_rgb('rg',(.80,.56,1))); return z*0+1.,c,(.60+st*3.0+ring*1.6+w.step(.5,.8)*.5)*_val('e',1.)
    m=energy('f_sky',fn); m.surface_render_method='DITHERED'; return m
def galaxy(name,c1,c2,arms=2.,tw=5.):
    def fn(): x,y,z=_attr('uv'); r_=(x*x+y*y)**.5; px,py=_spin(x,y,(r_+.06).op('LOGARITHM',2.718)*-tw*.5-_val('t')*.03); a=(px*px-py*py)/(r_*r_+.0004); n=_noise(_v(px*6,py*6,z),1.3,6,.7); k=(a*.5+.5)*(1-r_).op('MAXIMUM',0.)*(.4+n)+(1-r_*5).op('MAXIMUM',0.)*1.6; s=(1-_voro(_v(px*40,py*40,1),1.).step(.06,.2))*k; return (k*1.5-.14+s).op('MINIMUM',1.).op('MAXIMUM',0.)*_val('al',.95),_mixc((k*.9).step(.1,.9),_rgb('a',c1),_rgb('b',c2)),.9+k*1.3+s*2
    return energy(name,fn)
def first11():
    q=random.Random(631); MV['fsky']=voidsky(); dome11('FSky','first',MV['fsky'],960,-pi/2+.02); MV['gal']=[]
    for i,(p,s,rx,ry,c1,c2) in enumerate((((-360,560,260),150,1.0,.5,(.30,.16,.9),(1,.90,.74)),((430,480,170),110,1.2,-.6,(.10,.30,.95),(.9,.95,1)),((150,640,430),90,.7,.3,(.9,.36,.20),(1,.9,.66)),((-420,300,-160),120,1.3,.2,(.55,.12,.8),(1,.8,.9)),((380,330,-220),90,.9,.8,(.16,.4,1),(1,1,.9)))):
        m=galaxy('f_gal%d'%i,c1,c2); o=sheets('FGal%d'%i,'first',[(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],[[0,1,2,3]],m,[(-1,-1,i),(1,-1,i),(1,1,i),(-1,1,i)],False,False); o.location=p; o.rotation_mode='XYZ'; o.rotation_euler=(rx,ry,i); MV['gal'].append((o,m,i))
    st=nodesmat('f_stone',lambda:(lambda p,n,v:(_mixc(v,_mixc(n.step(.3,.7),_rgb('a',(.075,.066,.12)),_rgb('b',(.34,.29,.46))),_rgb('g',(1,.52,.14))),n,v*1.5*_val('k',1.)))(_pos()[0],_noise(_pos()[0],.10,7,.7),(1-_voro(_pos()[0],.045,'DISTANCE_TO_EDGE').step(.0,.010))*_noise(_pos()[0],.03,2).step(.45,.6)),.42,.45); gd=mat('f_gold',(.62,.42,.16),.32,metal=.95); MV['fstone']=st; gw=mat('f_glow',(1,.46,.10),.4,emit=1.15); vw=mat('f_glowv',(.40,.10,1),.4,emit=1.5)
    ks=[]   # things nobody built: gates, broken rings, pillars with no floor, a stair, a cage round nothing
    M=C.Mesh(); [M.tube([(R_*cos(a),0,R_*sin(a)) for a in np.linspace(a0,a0+da,40)],t_,m,'x',n=8,flat=.6) for R_,a0,da,t_,m in((20,.4,2.3,2.4,st),(20,3.1,2.9,2.4,st),(23.6,1.0,3.6,.6,gd),(16,2.2,4.2,.5,gw))]; [add(M,horn([(cos(a)*21,0,sin(a)*21),(cos(a)*28,0,sin(a)*28)],1.6,0,5,6,.6),(st,gd)[i%2],'x') for i,a in enumerate(np.linspace(.5,5.9,13))]; ks.append(static(M,'FK0'))
    M=C.Mesh(); [lathe(M,(x,0,-30+4*i),[(0,0),(3.4,1),(3.4,3),(2.2,5),(2.0,46-6*i),(3.2,49-6*i),(3.6,52-6*i),(0,53-6*i)],st,10,False) for i,x in enumerate((-10,0,10))]; bx(M,(0,0,27),(32,7,3.4),st,RY(.05),.3); bx(M,(0,0,31),(24,6,2.4),gd,RY(.05),.3); [M.tube([(x,-3.5,-20),(x,-3.3,12)],.3,gw,'x',n=5) for x in(-10,0,10)]; ks.append(static(M,'FK1'))
    M=C.Mesh(); [bx(M,(cos(i*.42)*13,sin(i*.42)*13,-26+1.9*i),(9,4.2,1.1),(st,st,gd)[i%3],RZ(i*.42),.15) for i in range(30)]; M.tube([(0,0,-34),(0,0,36)],[.1,1.4],st,'x',n=7); add(M,horn([(0,0,30),(1,0,42),(0,0,54)],2.,0,6,9,1),gd,'x'); ks.append(static(M,'FK2'))
    M=C.Mesh(); [M.tube([(cos(k)*18*cos(a),sin(k)*18*cos(a),18*1.3*sin(a)) for a in np.linspace(-pi/2,pi/2,21)],[.15+1.1*abs(cos(a)) for a in np.linspace(-pi/2,pi/2,21)],st if i%2 else gd,'x',n=7) for i,k in enumerate(np.linspace(0,2*pi,10)[:-1]) if i!=3]; M.ball((0,0,0),5,vw,'x'); M.ball((0,0,0),6.2,st,'x',(1.2,.25,1.2)); ks.append(static(M,'FK3'))
    M=C.Mesh(); [add(M,horn([(q.uniform(-4,4),q.uniform(-4,4),-4),(q.uniform(-9,9),q.uniform(-9,9),16),(q.uniform(-12,12),q.uniform(-12,12),q.uniform(28,46))],3.2,0,5,9,.8),st,'x') for _ in range(6)]; [add(M,horn([(0,0,3),(q.uniform(-9,9),q.uniform(-9,9),-14),(q.uniform(-4,4),q.uniform(-4,4),-34)],3.4,0,5,9,.8),st,'x') for _ in range(5)]; ks.append(static(M,'FK4')); MV['fstr']=[]
    for i,(x,y,z,k,s) in enumerate(((-64,90,10,0,1.3),(74,110,-14,1,1.2),(-40,170,-44,2,1.3),(120,210,40,0,2.2),(-140,210,50,1,2.1),(30,150,60,4,1.),(-96,60,-40,4,1.1),(96,50,34,3,1.0),(-170,330,-60,2,2.8),(190,340,-50,4,2.8),(-60,300,120,3,1.8),(60,280,-90,0,2.0),(-250,420,120,0,4.),(260,430,150,2,3.4),(0,240,-130,1,3.),(-30,70,46,4,.5),(40,60,-30,4,.5),(-20,120,-70,3,1.2))): o=again(ks[k],'first',(x,y,z),i*1.3,s,'FStr%d'%i); o.rotation_mode='XYZ'; o.visible_shadow=False; MV['fstr'].append((o,V((x,y,z)),i))
    [bpy.data.objects.remove(o) for o in ks]
    def rf(): x,y,z=_attr('uv'); t=_val('t'); n=_noise(_v(x*1.8,y*6-t*.55,z*3),1.4,6,1.1); n2=_noise(_v(x*5+3,y*15-t*1.1,z),1.4,4,.6); ed=1-x.abs()**1.5; k=n*.85+n2*.35; gl=(1-(k-.60).abs()/.050).op('MAXIMUM',0.); return ((k.step(.30,.55)*.96)*ed.step(0,.55)*y.step(0.,.7)*(3.4-y).step(0.,.7)).op('MINIMUM',1.)*_val('al',1.),_mixc((gl*1.5).op('MINIMUM',1.),_rgb('n',(.004,.003,.006)),_mixc(gl.step(.72,1.),_rgb('a',(1,.38,.04)),_rgb('b',(1,.86,.50)))),.3+gl*1.7*_val('e',1.)
    MV['friv']=m=energy('f_river',rf); P=[];UV=[];F_=[]; u,v,f=grid(7,80)   # night with gold for banks
    for i,(R_,z0,a0,wd,am) in enumerate(((70,-26,2.2,9,18),(150,40,1.6,15,34),(260,-70,2.6,26,60),(330,120,1.2,24,70))): i0=len(P); P+=[((R_+am*sin(b*7+i))*cos(a0-b*3.)+(a*2-1)*wd*.5,(R_+am*sin(b*7+i))*sin(a0-b*3.)+20,z0+am*.9*sin(b*5+i*2)+(a*2-1)*wd*(.7+.4*sin(b*9+i))) for a,b in zip(u,v)]; UV+=[(a*2-1,b*3.4,i*1.9) for a,b in zip(u,v)]; F_+=[[k+i0 for k in g_] for g_ in f]
    sheets('FRivers','first',P,F_,m,UV,False)
    def hf(): x,y,z=_attr('uv'); r_=(x*x+y*y)**.5; n=_noise(_v(x*2.4,y*2.4,_val('t')*.03),1.3,7,1.2); k=(1-r_).op('MAXIMUM',0.)*(.25+n*1.3); return (k*1.5).op('MINIMUM',1.)*_val('al',.9),_mixc(k.step(.15,.8),_rgb('a',(.16,.05,.62)),_mixc(_val('gold',0.),_rgb('b',(.62,.50,1)),_rgb('c',(1,.66,.28)))),.55+k*1.1
    MV['fhalo']=m=energy('f_halo',hf); s=430; sheets('FHalo','first',[(GIANT.x-s,GIANT.y+120,GIANT.z+110-s),(GIANT.x+s,GIANT.y+120,GIANT.z+110-s),(GIANT.x+s,GIANT.y+120,GIANT.z+110+s),(GIANT.x-s,GIANT.y+120,GIANT.z+110+s)],[[0,1,2,3]],m,[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],False,False)   # the light that is behind it, never on it
    # it has no face. a hood of night, a crown of things that were stars, shoulders wider than a city, hands that hold the edge
    def bf(): p,(x,y,z)=_pos(); f_=_facing(.35); n=_noise(_v(x*.020,y*.02,z*.020-_val('t')*.05),1.3,6,1.); r_=f_.step(.42,1.)*(.35+n); s=(1-_voro(p,.11).step(.03,.10))*n.step(.42,.66); return _mixc(r_.op('MINIMUM',1.),_mixc(s,_rgb('a',(.0015,.0012,.003)),_rgb('s',(.72,.6,1))),_mixc(_val('gold',0.),_rgb('v',(.34,.12,.92)),_rgb('g',(1,.62,.22)))),None,(r_*1.5+s*2.2)*_val('e',1.)
    MV['gbody']=bm=nodesmat('f_being',bf,.9); B=C.Mesh(); T=lambda P_,r_,n=12:B.tube(P_,r_,bm,'x',n=n)
    B.ball((0,0,96),30,bm,'x',(.94,1.0,1.26)); B.ball((0,8,104),38,bm,'x',(1.,.95,1.22)); T([(0,4,60),(0,6,34),(0,10,-40),(0,14,-190)],[24,54,86,120],18); [B.ball((s*66,6,36),34,bm,'x',(1.3,1,.8)) for s in(-1,1)]; [T([(s*74,4,32),(s*112,-20,-30),(s*92,-66,-84)],[26,21,15]) for s in(-1,1)]; [T([(s*(92-10*i),-70,-84),(s*(88-11*i),-92,-80),(s*(86-11*i),-100,-98)],[6.5,5.4,2.0],8) for s in(-1,1) for i in range(5)]; [T([(s*(10+9*i),4,128-3*i),(s*(20+17*i),8,158-4*i),(s*(16+24*i),4,196-13*i)],[6.5,4.4,.5],8) for s in(-1,1) for i in range(4)]
    M=C.Mesh(); v_,f_,_=melt(B,2.6,5,.5); M.add(v_.tolist(),f_,bm,'x',True); o=static(M,'FBeing'); place('first',o); o.location=GIANT; o.scale=(1.55,)*3; o.visible_shadow=False; MV['being']=o
    def ef():   # the eye: lids that open, an iris with the old sign's three arms in it, gold, violet, and a slit with nothing in it
        x,y,z=_attr('uv'); o=_val('open',0.); t=_val('t'); w_=_noise(_v(x*3,y*3,t*.3),1.5,4,.8); lid=(1-x*x).op('MAXIMUM',0.)*o*.62; d=lid-(y+(w_-.5)*.02).abs(); inn=d.step(0.,.03); r_=((x*x*1.9+y*y*1.9))**.5; px,py=_spin(x,y,r_*-5.+t*.35); a=((px/(r_+.01))*3.).sin(); fib=_noise(_v(px*7/(r_+.15),py*7/(r_+.15),r_*3-t*.35),1.2,4,.6); iris=1-r_.step(.60,.66); pup=1-(x.abs()*3.4+y.abs()*.62).step(.18,.24); core=(1-(r_-.30).abs()/.07).op('MAXIMUM',0.)
        c=_mixc(r_.step(.18,.62),_rgb('i1',(1,.74,.26)),_mixc((a*.5+.5)*fib.step(.3,.7),_rgb('i2',(1,.44,.06)),_rgb('i3',(.46,.10,1)))); c=_mixc((core*fib*1.4).op('MINIMUM',1.),c,_rgb('i4',(1,.97,.86))); c=_mixc(1-iris,c,_rgb('wh',(.10,.030,.20))); c=_mixc(pup,c,_rgb('pu',(.0,.0,.0))); ed=(1-d.abs()/.035).op('MAXIMUM',0.); c=_mixc(ed,c,_rgb('ed',(1,.60,.20)))
        return (inn+ed*(o*20).op('MINIMUM',1.)).op('MINIMUM',1.),c,((.42+fib*1.0)*iris*(1-pup)+.25*(1-iris)+ed*1.3)*_val('e',1.25)
    MV['eyem']=m=energy('f_eye',ef); m.surface_render_method='DITHERED'; u,v,f=grid(49,33); s=30.*1.55; c_=GIANT+V((0,-34,98))*1.55; o=sheets('FEye','first',[((a*2-1)*s,26*((a*2-1)**2+.4*(b*2-1)**2)*1.,(b*2-1)*s*.66) for a,b in zip(u,v)],f,m,[(a*2-1,(b*2-1)*.66,0) for a,b in zip(u,v)],False); o.location=c_; MV['eyeo']=o; MV['eyep']=c_
def relic11():   # a tear of heaven in a claw of hell
    bk,b2,ed=[bpy.data.materials[n] for n in('h9_black','h9_black2','h9_metal')]; se=mat('h9_seam',(1,.05,.012),.4,emit=1.8); g=GO2(); x,y,z=RELIC; M=C.Mesh(); lathe(M,(x,y,0),[(2.5,0),(2.5,.35),(2.1,.45),(2.1,.8),(1.3,1.1),(.95,2.3),(1.25,3.0),(1.7,3.3),(1.7,3.6),(.9,3.7),(0,3.5)],b2,8,False); [M.tube(ring_(r_,h,24,x,y),.07,se,'x',n=5) for r_,h in((2.3,.42),(1.12,2.0),(1.72,3.45))]; [add(M,horn([(x+cos(a)*1.5,y+sin(a)*1.5,3.3),(x+cos(a)*2.3,y+sin(a)*2.3,4.6),(x+cos(a)*1.9,y+sin(a)*1.9,6.2),(x+cos(a)*1.25,y+sin(a)*1.25,7.0)],.26,0,6,12,.7),ed,'x') for a in[pi/4+k*pi/2 for k in range(4)]]; [add(M,horn([(x+cos(a)*2.3,y+sin(a)*2.3,.1),(x+cos(a)*3.3,y+sin(a)*3.3,.3),(x+cos(a)*3.7,y+sin(a)*3.7,1.2)],.32,0,6,8,.8),ed,'x') for a in[k*pi/4 for k in range(8)]]; put(M,'H11Pedestal','hall9')
    M=C.Mesh(); cr=vein('r_core',(1,.66,.20),2.2) if 'vein' in globals() else mat('r_core',(1,.62,.18),.25,emit=2.2); MV['rcore']=cr; M.add([(0,0,1.15),(.52,0,.1),(0,.52,.1),(-.52,0,.1),(0,-.52,.1),(0,0,-1.25)],[[0,1,2],[0,2,3],[0,3,4],[0,4,1],[5,2,1],[5,3,2],[5,4,3],[5,1,4]],cr,'x'); o=put(M,'H11Relic','hall9',RELIC); o.rotation_mode='XYZ'; MV['relic']=[o]
    for k in range(3): M=C.Mesh(); R_=1.0+.32*k; M.tube([(cos(a)*R_,sin(a)*R_,0) for a in np.linspace(.2*k,2*pi-.35*k,40)],.055-.008*k,g,'x',n=7); [add(M,horn([(cos(a)*R_,sin(a)*R_,0),(cos(a)*(R_+.24),sin(a)*(R_+.24),0)],.07,0,5,4,1),g,'x') for a in np.linspace(.4,5.6,7+k)]; o=put(M,'H11Ring%d'%k,'hall9',RELIC); o.rotation_mode='XYZ'; MV['relic'].append(o)
def build11():
    SETS['wood']=[]; MV['wtrees']=[]; MV['seat']=(0,0,0)
    for f in(hall9,hall10,relic11,heaven,heaven6,heaven11,library11,council11,war11,first11): q=time.time(); f(); print(f.__name__,round(time.time()-q,1),flush=True)
