"""ONE MORE NIGHT TOGETHER, the New Year 2027 film. Shot by shot. film7.py render OUT START END STEP [scale%] | film7.py times OUT t,t,t [scale%] | film7.py plan"""
import os,sys; F_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[F_]+[F_+'/../film%d'%i for i in(6,5,4,3,2)]+[F_+'/../film']
from world7 import *
from moves import *
from stage import _v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing
import stage,moves,cast7,fire7
from fire7 import *
build7(); S_,E_=ST,EN; W=stage.W
# ================================================================ who
def cast(r,sc,bulk=1): r['s']=len(CASTL)*.37+.2; r['sc']=sc; r['ax']=1.0+.5*bulk+.01; r.rotation_mode='XYZ'; CASTL.append(r); return r
NI=cast(cast7.niko(),1.); MI=cast(cast7.mira(),.96,.92); TH=cast(cast7.theo(),1.02,1.04); LI=cast(cast7.lio(),1.); FOUR=(NI,MI,TH,LI)
KN=cast(cast7.kid_niko(),.64); KM=cast(cast7.kid_mira(),.61,.92); KT=cast(cast7.kid_theo(),.65,1.04); KL=cast(cast7.kid_lio(),.62); KIDS=(KN,KM,KT,KL)
TO=[cast(cast7.towns(i),cast7.TOWN[i][-1],(1.,.94,1.06)[i%3]) for i in range(len(cast7.TOWN))]
def _out(b,x,y,z):   # an arm's middle number means 'away from the body' however high the arm is: below zero the hands meet
    k=1 if b.endswith('L') else -1; return x,y*cos(x),z+k*max(-.85,min(1.2,y*sin(x)*(2.7 if y<0 else 1)))
_P,_po=P,pose
def P(r,b,x=0,y=0,z=0): _P(r,b,*(_out(b,x,y,z) if b[:4]=='armU' else (x,y,z)))
def pose(r,v): v=np.array(PO[v] if isinstance(v,str) else v,float); v[6:9]=_out('L',*v[6:9]); v[9:12]=_out('R',*v[9:12]); return _po(r,v)
LN=Lanterns(); CF=Confetti(); MO=Motes('Dust7',90,(1,.62,.22),3); STM=Puffs('Steam7',18,((.62,.52,.44),(.86,.78,.70),(1,.96,.90)),.55)
def say(r,t,*lines,**k): o=max([talk(t,l) for l in lines] or [0]); face(r,t,open=min(1,o*k.pop('amp',.85)),**k)
# ================================================================ things in their hands
def bm(r,b): pb=r.pose.bones[b]; return r.matrix_world@(pb.matrix@pb.bone.matrix_local.inverted())
def prop(M,name): o=fxo(M,name,True); o.rotation_mode='XYZ'; return o
def on(o,r,b,p,rot=None,sc=1.): o.matrix_world=bm(r,b)@Matrix.Translation(p)@(rot or Matrix()).to_4x4()@Matrix.Scale(sc,4); o.hide_render=False
def lay(o,p,rot=None,sc=1.): o.matrix_world=Matrix.Translation(p)@(rot or Matrix()).to_4x4()@Matrix.Scale(sc,4); o.hide_render=False
def mid(r): return (fist(r,'R')+fist(r,'L'))/2
def look(p,q,roll=0): return (V(q)-V(p)).to_track_quat('-Y','Z').to_matrix().to_4x4()@RY(roll)   # the front of a thing turned to q
CAM7=prop(cast7.camera7(),'Camera7')
def _star(i):   # folded out of one sheet of paper in the year they were eight. a coloured edge says whose it is, and only one has something written on its back
    M=C.Mesh(); a=mat('ps_a',(.98,.78,.34),.85); b=mat('ps_b',(.88,.62,.20),.85); e=mat('ps_e%d'%i,((.10,.24,.80),(.82,.08,.14),(.95,.42,.06),(.08,.46,.18))[i],.8); P_=[((1 if j%2==0 else .50)*cos(pi/2+j*pi/5),(1 if j%2==0 else .50)*sin(pi/2+j*pi/5)) for j in range(10)]; k=.10
    M.add([V((x,0,z)) for x,z in P_]+[V((0,-k,0))],[[j,(j+1)%10,10] for j in range(0,10,2)],a,'x'); M.add([V((x,0,z)) for x,z in P_]+[V((0,-k,0))],[[j,(j+1)%10,10] for j in range(1,10,2)],b,'x'); M.add([V((x,.012,z)) for x,z in P_],[list(range(10))[::-1]],a,'x'); M.tube([V((x,0,z)) for x,z in P_+P_[:1]],.026,e,'x',n=5); [M.tube([(0,-k-.004,0),(P_[j][0]*.96,-.012,P_[j][1]*.96)],.007,b,'x',n=3) for j in range(0,10,2)]; M.ball((-.13,-k*.92,.09),.035,mat('ps_ink',(.10,.06,.05),.8),'x',(1,.4,1)); M.ball((.13,-k*.92,.09),.035,mat('ps_ink',(.10,.06,.05),.8),'x',(1,.4,1)); M.tube([(-.14+.04*j,-k*.93-.004,-.06-.055*sin(pi*j/7)) for j in range(8)],.012,mat('ps_ink',(.10,.06,.05),.8),'x',n=4)
    if i==3: q=mat('ps_pen',(.12,.05,.30),.8); [words(M,s,(0,.032,z),sz,q,RZ(pi),.004) for s,z,sz in(('WE SAVED',.17,.205),('YOUR',-.035,.235),('PLACE.',-.25,.235))]
    return prop(M,'PStar%d'%i)
PS=[_star(i) for i in range(4)]
def _paper():
    def f(): x,y,z=_attr('uv'); m=X.nt.nodes.new('ShaderNodeTexImage'); m.image=bpy.data.images.load(W+'/signs/drawing7.png'); X.link(_v(x,z,0),m.inputs[0]); return X(m.outputs[0]),None,None
    m=nodesmat('w7_drawing',f,.9); u,v,q=grid(13,9); M=C.Mesh(); M.add([((a-.5)*1.4,-.05*abs(sin(a*2*pi)),(b-.5)*1.0) for a,b in zip(u,v)],q,m,'x'); n=len(M.v); M.add([((a-.5)*1.4,.006-.05*abs(sin(a*2*pi)),(b-.5)*1.0) for a,b in zip(u,v)],[f_[::-1] for f_ in q],mat('w7_paperback',(.86,.78,.62),.9),'x'); o=prop(M,'Drawing7'); attr(o,'uv',np.concatenate([np.stack([u,0*u,v],1)]*2)); return o
DRAW=_paper()
def _book(): M=C.Mesh(); M.box((0,.05,0),(1.5,.10,1.1),mat('l_book',(.46,.22,.10),.7),'x',.03); M.box((0,-.02,0),(1.42,.06,1.02),linen_(),'x',.01); [M.tube([(-.65+.13*i,-.05,.50),(-.65+.13*i,.0,.60),(-.65+.13*i,.10,.52)],.018,iron(),'x',n=4) for i in range(11)]; return prop(M,'Book7')
linen_=lambda:mat('w7_cream',(.90,.84,.70),.85); BOOK=_book()
def _pencil(): M=C.Mesh(); M.tube([(0,0,0),(0,0,.62)],.05,mat('w7_pencil',(.95,.42,.10),.5),'x',n=6); M.tube([(0,0,0),(0,0,-.12)],[.05,.004],linen_(),'x',n=6); return prop(M,'Pencil7')
PEN=_pencil()
def _snack():   # a skewer of three dumplings: the thing everybody steals from Theo
    M=C.Mesh(); M.tube([(0,0,-.55),(0,0,.75)],.03,oak2(),'x',n=5); [M.ball((0,0,.0+.30*q),.19,mat('w7_dumpl%d'%q,((.95,.55,.60),(.95,.92,.82),(.45,.68,.32))[q],.6),'x') for q in range(3)]; return prop(M,'Skewer7')
SKW=_snack(); SK2=SKW.copy(); SC.collection.objects.link(SK2); SK2.name='Skewer7b'; FX.append(SK2)
def _wrap(): M=C.Mesh(); m=mat('w7_foil',(.85,.10,.12),.25,metal=.5); M.box((0,0,0),(.62,.06,.38),m,'x',.02); [M.tube([(s*.31,0,0),(s*.44,.02,.08),(s*.50,-.02,-.06)],[.16,.10,.18],mat('w7_foil2',(1,.72,.20),.25,metal=.6),'x',n=6,flat=.3) for s in(-1,1)]; return prop(M,'Wrapper7')
WRAP=_wrap()
def _pile():   # everything Theo thought he could carry
    M=C.Mesh(); r=random.Random(4); c=linen_(); bk=[mat('w7_crust%d'%i,q,.6) for i,q in enumerate(((.62,.30,.09),(.76,.44,.16),(.48,.21,.06)))]; lathe(M,(-.62,0,-.2),[(.34,0),(.50,1.0),(0,.9)],mat('w7_red',(.80,.07,.05),.6),10); [M.ball((-.62+r.uniform(-.36,.36),r.uniform(-.36,.36),.86+r.uniform(0,.30)),.13,mat('w7_pop',(1,.90,.62),.8),'x') for _ in range(34)]
    M.tube([(.1,.1,-.3),(.16,.15,1.5)],[.17,.15],bk[1],'x',n=9); M.tube([(.42,.18,-.3),(.62,.22,1.65)],[.17,.14],bk[0],'x',n=9); [M.tube([(.60+cos(a)*.24,-.12+sin(a)*.24,.10+.20*j) for a in[q*pi/6 for q in range(13)]],.12,(mat('w7_choc',(.20,.075,.03),.4),mat('w7_icing0',(1,.72,.78),.5))[j%2],'x',n=8) for j in range(4)]
    [(M.tube([(-.1+.22*i,-.30,.0),(-.16+.24*i,-.36,1.35+.2*i)],.03,c,'x',n=4),M.cyl((-.16+.24*i,-.36,1.55+.2*i),.24,.08,mat('w7_sweet%d'%i,((.95,.12,.18),(1,.72,.10))[i],.25),'x',axis='Y',n=16)) for i in(0,1)]; M.box((.05,0,-.30),(1.7,.95,.12),mat('w7_board',(.10,.045,.022),.7),'x',.04); return prop(M,'Pile7')
PILE=_pile()
BALL=prop((lambda M:(M.ball((0,0,0),.20,mat('w7_ball0',(.86,.10,.08),.5),'x'),M)[1])(C.Mesh()),'Ball7')
def _rack():   # tonight's sky, still asleep
    M=C.Mesh(); bx(M,(0,0,.35),(6.6,1.3,.7),oak2(),None,.05); bx(M,(0,.4,1.7),(6.6,.14,.24),oak(),None,.03)
    for i in range(7): x=-2.7+.9*i; h=1.9+.35*(i%3); M.tube([(x,.25,.5),(x,.25,3.2+h)],.045,oak(),'x',n=5); m=cl(i); M.cyl((x,0,2.2+.35*(i%3)),.29,h,m,'x',n=14); [M.tube([(x+cos(a+.9*q)*.30,sin(a+.9*q)*.30,1.4+.35*(i%3)+q*h*.24) for q in range(5)],.035,gold(),'x',n=4) for a in(0,2.1,4.2)]; M.cyl((x,0,2.5+.35*(i%3)+h/2),.40,.62,(gold(),mat('w7_red',(.80,.07,.05),.6))[i%2],'x',r2=0,n=14); M.tube([(x,-.1,1.25),(x+.1,-.4,1.0),(x+.05,-.6,.75)],.03,linen_(),'x',n=4)
    return prop(M,'Rack7')
RACK=_rack(); RACK2=RACK.copy(); SC.collection.objects.link(RACK2); RACK2.name='Rack7b'; FX.append(RACK2)
def neck(k=0.,p=(0,-1.02,4.66)):   # her camera: 0 on its strap, 1 at her eye
    if MI.location.y<-800 or MI.children[0].hide_render: return
    a=bm(MI,'torso')@Matrix.Translation((0,-.86,2.72)); b=bm(MI,'head')@Matrix.Translation(p); k=ss(k,0,1); CAM7.matrix_world=Matrix.Translation(a.translation.lerp(b.translation,k))@a.to_quaternion().slerp(b.to_quaternion(),k).to_matrix().to_4x4(); CAM7.hide_render=False
# ================================================================ light
LAMP={k:ENV[k] for k in('win','lamp','dial','bulb0','bulb1','tlamp','pl0','pl1','pl2')}; E0={k:m.node_tree.nodes['e'].outputs[0].default_value for k,m in LAMP.items()}
NIGHT=((.150,.082,.070),(.022,.036,.092),(.007,.013,.045))
def dress(lampk=1.,**k):   # every lamp in town. lampk: how bright, other names: their own factor
    for q,m in LAMP.items(): setm(m,e=E0[q]*k.get(q,lampk))
    for o,e,_ in MV['lamps']: o.data.energy=e*k.get('pt',lampk)
def hands(sec): MV['HandM'].rotation_euler=(0,2*pi*(sec/3600),0); MV['HandH'].rotation_euler=(0,2*pi*(sec/43200),0)   # seconds after twelve
def wind(t,k=1.):
    o,co,h=MV['grass']; b=co.copy(); a=np.sin(t*1.7+co[:,2,0]*.22+co[:,2,1]*.13)*.6+np.sin(t*3.1+co[:,2,0]*.6)*.25+.35; b[:,2,0]+=a*h*.42*k; b[:,2,1]-=a*h*.15*k; o.data.vertices.foreach_set('co',b.ravel().astype(np.float32)); o.data.update()
ALL=('town','far','lake','hill','wild','land','mirror'); BACK=('hill','wild','land','lake'); STREET=('town','far','land','wild')
def night(t,sets=ALL,k=1.,moon=1.7,sec=None,clouds=.25,**d):   # fw: what the fireworks throw on everything
    show(*sets); L=fw(t); q=np.array(NIGHT)*1.; q[0]+=L*.030; q[1]+=L*.012; q[2]+=L*.004; sky(*map(tuple,q),(.10,.13,.26),clouds,1.,1.15,t); m=float(L.max()); c=np.array((.50,.64,1.))*moon*(1-.55*min(1,m))+L*(1.5 if len(sets)==len(ALL) else 2.6); mid_=t>T_MID-.08; SUN.data.angle=.006 if mid_ else .03; e=float(c.max()); sun((-.92,.22*sin(t*.7),0) if mid_ else (.62,.40,.5),e,tuple(c/max(e,1e-6))); dress(k,**d); hands((-(T_MID-t) if t<T_MID+30 else 0) if sec is None else sec); setm(MV['moon'],e=1.35,halo=.62)
    setm(LAMP['win'],fw=.55*min(1.4,m)); setm(MV['waterm'],t=t,al=.42); 'hill' in sets and wind(t)
def golden(t,sets=BACK,low=1.):   # how childhood looks from ten years away
    show(*sets); bpy.data.objects['Moon7'].hide_render=True; sky((1,.47,.12),(.80,.50,.34),(.16,.34,.72),(1,.66,.30),.9,0,1.0,t); sun((1.02,.0,2.45) if 'town' not in sets else (.85,.25,.55),5.2*low,(1,.62,.28)); dress(.0,win=.25,lamp=.12,dial=.45,bulb0=.32,bulb1=.32,pl0=.45,pl1=.45,pl2=.45); setm(MV['moon'],e=0.,halo=0.); hands(5*3600+1800); setm(MV['waterm'],t=t,al=.7); 'hill' in sets and wind(t,.8); d2('grade',mode='mem',k=1.)
def warm(p,e=1.,s=1,k=(1,.74,.46),r=(.42,.56,1),re=1.): lights(p,e*(1.5 if SETS['town'][0].hide_render else 1.2),s,k,r,re)
def dust(t,c,r=9,h=8,k=1.,size=.05): MO.rise(t,c,r,h,size,.10,k)
def steam(t,x,y,z,k=1.,i0=0): STM.set([(x+.12*sin(i*2+t)+.25*((t*.45+i/9)%1),y+.1*cos(i*3),z+1.9*((t*.45+i/9)%1)) for i in range(9)],[(.10+.34*((t*.45+i/9)%1))*k for i in range(9)],[.35+.65*((t*.45+i/9)%1) for i in range(9)])
SH=[]
def sh(t0): return lambda f:(SH.append((round(t0,3),f)),f)[1]
# ================================================================ bodies
SIT=B(t=(-.04,0,0),h=(.03,0,0),l=(.62,-.10,0),r=(.62,-.10,0),el=.75,er=.75,a=(1.46,.05),b=(1.46,.05),ka=1.42,kb=1.36); HOLD=B(t=(.03,0,0),h=(.26,0,0),l=(.72,-.26,0),r=(.72,-.26,0),el=.85,er=.85,a=(1.46,.05),b=(1.46,.05),ka=1.42,kb=1.42)
def seat(r,t,i,v=None,am=1.,**f):   # in his own place
    x,y=SEATS[i]; a=pi+(0,0,-.42,.42)[i]; pose(r,alive(SIT if v is None else v,t,r,am)); put(r,x-sin(a)*.25,y+cos(a)*.25-.0,gh(x,y)+.86-1.5*r['sc'],yaw=a); face(r,t,**f)
def stand(r,t,x,y,yaw,v='stand',z=None,am=1.,**f): pose(r,alive(v,t,r,am)); put(r,x,y,gh(x,y) if z is None else z,yaw=yaw); face(r,t,**f)
def turn(v,**k):   # a pose with some of its numbers changed
    v=np.array(PO[v] if isinstance(v,str) else v,float); I=dict(tx=0,to=1,tz=2,hx=3,ho=4,hz=5,lx=6,lo=7,rx=9,ro=10,el=12,er=13,z=20); [v.__setitem__(I[q],x) for q,x in k.items()]; return v
def stroll(r,t,p,q,sp=2.6,ph0=0.,runs=False,**f):   # along p->q at a steady pace, feet on the stones
    L=math.dist(p,q); d=(t*sp+ph0)%L; e=d/L; x,y=lerp(p[0],q[0],e),lerp(p[1],q[1],e); ph=pi*d/((3.9 if runs else 2.15)*r['sc']); (run if runs else walk)(r,ph); put(r,x,y,gh(x,y),yaw=yw(p,q),sc=r['sc']); lift(r,.07*abs(cos(ph))*(1.05 if runs else .55)-.05); face(r,t,**f)
    if r.get('item')=='lantern': P(r,'armU.R',.55,.05); P(r,'armL.R',.55)
def chat(r,t,x,y,yaw,joy=.5):   # talks with the whole body, listens in between
    a=t*1.35+r['s']*7; on_=ss(sin(a),-.2,.3); b=t*6+r['s']; v=B(t=(.02,.03*sin(a),.10*sin(a*.7)),h=(-.05*on_,0,.20*sin(a*.6)),l=(.25+.75*on_*(.6+.4*sin(b*.6)),.12,0),r=(.35+.65*on_*(.6+.4*cos(b*.5)),.10,0),el=.4+.8*on_,er=.5+.7*on_,a=(.04,.05),b=(-.03,.05)); 
    if r.get('item') in('cup','lantern'): v[9:11]=(.85,.02); v[13]=1.0
    stand(r,t,x,y,yaw,v,smile=.5+.4*joy,open=max(0,.55*on_*abs(sin(b*1.3))))
def dance(r,t,x,y,yaw,ph=0.,am=1.):   # two steps left, two steps right, a clap, a turn
    a=t*pi*2.1+ph; s=sin(a); c=cos(a); spin=2*pi*ss((t*.5+ph)%1.7,1.1,1.7); v=B(t=(.02,.13*s*am,.12*c),h=(-.06,-.08*s,.12*s),l=(1.7+.7*s,.35,0),r=(1.7-.7*s,.35,0),el=.55+.3*c,er=.55-.3*c,a=(.30*max(0,s),.10),b=(.30*max(0,-s),.10),ka=.65*max(0,s),kb=.65*max(0,-s)); pose(r,v); put(r,x+.45*s*cos(yaw)*am,y+.45*s*sin(yaw)*am,gh(x,y)+.16*abs(c),yaw=yaw+spin); face(r,t,smile=1,open=.45+.35*abs(s),blink=.0 if am else 0)
def fiddler(r,t,x,y,yaw,z=0): b=t*pi*4; stand(r,t,x,y,yaw,B(t=(.03,.06*sin(t*pi*2),.06*sin(t*3)),h=(.10,-.16,-.12+.06*sin(t*pi*2)),l=(1.55,.15,-.35),r=(1.35+.12*sin(b),.10,.35+.25*sin(b)),el=1.0,er=1.0+.3*sin(b),a=(.06+.05*sin(t*pi*2),.08),b=(-.04,.08)),z,smile=.8)
def drummer(r,t,x,y,yaw,z=0): b=t*pi*4; stand(r,t,x,y,yaw,B(t=(.05+.03*sin(b),0,0),h=(.05+.06*sin(b),0,.1*sin(t*2)),l=(.75+.30*max(0,sin(b)),-.10,0),r=(.75+.30*max(0,-sin(b)),-.10,0),el=.75,er=.75,a=(.05,.12),b=(-.05,.12)),z,smile=.9,open=.3)
def piper(r,t,x,y,yaw,z=0): stand(r,t,x,y,yaw,B(t=(-.04,.07*sin(t*pi),0),h=(-.05,.08*sin(t*pi),0),l=(1.25,-.45,0),r=(1.25,-.10,0),el=1.55+.06*sin(t*9),er=1.45,a=(.05,.06),b=(-.05,.06)),z,smile=.2)
def vendor(r,t,x,y,yaw,ph=0.): a=t*2.6+ph; stand(r,t,x,y,yaw,B(t=(.10,.05*sin(a),.25*sin(a*.5)),h=(.05,0,.30*sin(a*.5+.4)),l=(1.05+.35*sin(a),-.05,0),r=(1.05-.35*sin(a),-.05,0),el=.7,er=.7),smile=.8,open=.35*max(0,sin(a*1.7)))
def cheers(r,t,x,y,yaw,ph=0.,z=None,h=.8): a=t*7+ph; j=max(0,sin(a)); pose(r,B(t=(-.06,0,.05*sin(a*.5)),h=(-.20,0,.12*sin(a*.4)),l=(2.65+.2*sin(a*2),.22,0),r=(2.65-.2*sin(a*2),.22,0),el=.2,er=.2,a=(.25*j,.06),b=(-.12*j,.06),ka=.5*j,kb=.2*j)); put(r,x,y,(gh(x,y) if z is None else z)+h*j*r['sc'],yaw=yaw); face(r,t,smile=1,open=.75)
def snap(r,t,t0,x,y,yaw,z=None,k0=.35,**f):   # up to the eye, still, click, down, look at them again
    k=bump(t,t0-k0,t0-.05,t0+.28,t0+.60); v=np.array(PO['stand'],float)*(1-k)+B(t=(-.02,0,0),h=(.05,0,0),l=(1.72,-.36,0),r=(1.72,-.36,0),el=1.18,er=1.18,a=(.10,.10),b=(-.12,.10))*k; pose(r,alive(v,t,r,1-.8*k)); put(r,x,y,gh(x,y) if z is None else z,yaw=yaw); face(r,t,smile=.6+.4*(1-k),blink=.0 if k<.5 else .35,**f); bpy.context.view_layer.update(); return k
def flash7(t,t0,p,k=1.): q=t-t0; 0<=q<.30 and (d2('flare',p,r=5*(1-q/.3),col=(.85,.92,1),k=k*(1-q/.3)),alight(2,p,2600*k*(1-q/.3)**2,(.85,.92,1))); 0<=q<.10 and d2('flash',k=.55*k*(1-q/.10),col=(1,.98,.94))
# ================================================================ the sky of 2027. when, where, what, how big, colours
T_MID=S_('@hny')+.62; SHELLS=[]
def fire_(dt,x,y,z,kind,R_,col,col2=None,e=1.,core=None,ln=1.25,n=None): SHELLS.append((T_MID+dt,(x,y,z),kind,R_,col,col2,len(SHELLS)*7+3,e,ln,n,core))
fire_(0,0,84,150,'willow',112,'gold',e=1.3,ln=1.62,n=420); fire_(.04,0,84,150,'chrys',72,'gold','amber',e=1.25,ln=0,n=280); fire_(.10,0,84,150,'peony',34,'white','gold',e=1.3,ln=0)
_e=T['end']-T_MID; _r=random.Random(27)
for a,w in((1.05,((-66,92,128,'chrys',52,'gold',None),(66,92,132,'chrys',52,'gold',None))),(1.65,((-34,88,190,'peony',56,'blue','violet'),(36,88,186,'peony',56,'silver','blue'))),(2.35,((0,96,205,'star',58,'gold',None),)),(2.75,((-82,96,150,'crackle',44,'silver',None),(84,96,152,'crackle',44,'silver',None))),(3.35,((-40,86,140,'chrys',54,'pink','violet'),(42,86,146,'chrys',54,'violet','pink'))),(4.0,((4,90,200,'willow',84,'gold',None),)),(4.6,((-80,94,185,'heart',32,'pink',None),(76,94,176,'ring',44,'aqua','blue'))),(5.2,((-28,86,130,'palm',50,'gold',None),(38,86,134,'palm',50,'gold',None)))): [fire_(a+.14*i,*q,core='silver' if q[3]=='peony' else None) for i,q in enumerate(w)]
_c=(('gold',None),('blue','violet'),('pink','violet'),('silver','blue'),('gold','amber'),('violet','pink'),('aqua','blue'),('pink','gold'),('blue','silver'),('green','gold')); hi=S_('@last')-T_MID; _k=('chrys','peony','chrys','willow','peony','crackle','chrys','ring','palm','star'); a=5.6; i=0
while a<_e+1.0:   # and it does not stop. side to side, low and high, so that no two open on top of each other
    s=(-1,1,-.45,.5,0,-.8,.8)[i%7]; z=((130,215,255,150,185,170,235) if a<hi-1 else (122,168,192,134,160,148,180))[(i*3)%7]; k=_k[(i*3+i//10)%10]; c=_c[(i*7+i//10)%10]; c=('gold',None) if k=='willow' or (k in('palm','star') and i%20>9) else c; fire_(a,s*84+_r.uniform(-10,10),_r.uniform(80,104),z+_r.uniform(-8,8),k,_r.uniform(44,58)*(1.35 if k=='willow' else 1)*(1.18 if a<hi-1 else 1),c[0],c[1],core=('gold','silver',None)[i%3] if k=='peony' else None); q_=a-(hi+1.15)
    if -2.6<q_<4.0: t0,c_,k_,R_,*z_=SHELLS[-1]; SHELLS[-1]=(t0,(math.copysign(78+.25*abs(c_[0]),c_[0]+.01),c_[1],92+.12*c_[2]),'peony' if k_ in('willow','star','ring') else k_,30,*z_)   # room in the middle for four numbers
    a+=(.24,.17,.30,.15,.28)[i%5]; i+=1
a=.7; i=0
while a<_e+.5: c=_c[(i*3)%10]; fire_(a,(-1)**i*_r.uniform(18,120),_r.uniform(118,140),_r.uniform(62,88),('mini','peony','crackle')[i%3],_r.uniform(15,22),c[0],c[1],e=.8,ln=.8 if i%2 else 0,n=(44,80,80)[i%3]); a+=(.33,.24,.42)[i%3]; i+=1   # and low over the roofs, from every yard and garden
T27=S_('@last')+1.15; fire_(T27-T_MID,0,92,176,'text',70,'sign',None,2.2,ln=1.1)
for s,x,z,R_,c in((S_('@fest')+1.0,-46,92,17,'gold'),(S_('@cel')+1.2,52,96,16,'pink'),(S_('@cel')+6.0,-26,122,30,'gold'),(S_('@cel')+7.15,34,112,27,'blue'),(S_('@cel')+8.3,-4,132,34,'gold'),(S_('@sit')+5.2,-34,92,14,'gold')): SHELLS.append((s,(x,128,z),'chrys',R_,c,None,int(x)+90,.75,1.0,90,None))   # somebody could not wait
def fw(t):   # tonight's sky at t; draws it and returns the colour it throws on the town
    L=np.zeros(3); F.W=1.5 if t>T_MID-2 else 1.1
    for t0,c,k,R_,col,col2,sd,e,ln,n,core in SHELLS:
        if t0-1.7<t<t0+KIND[k][2]*1.3: L=L+(1.3*np.tanh(R_/60))/max(1e-3,(R_/40)**1.3)*F.shell(t,t0,c,k,R_,col,col2,sd,e,ln,n,None,core)
    q=t-T_MID
    if -5.0<q<30:   # fountains wake on the tower and along the quay before twelve
        k=ss(q,-4.6,-2.5)*(1-ss(q,_e-3,_e)); h=(2.5+7*ss(q,-4.6,-1.))*(1+.5*ss(q,0,.4)); [F.fount(t,(x,40.5,z),h,'gold',k,70,.20,i) for i,(x,z) in enumerate(((-9,3),(9,3),(-13.8,31),(13.8,31)))]; [F.fount(t,(x,-103.6,1.6),h*1.1,'gold' if i%2 else 'silver',k,50,.14,20+i) for i,x in enumerate(range(-56,57,16)) if abs(x)>5]
    return 1.7*np.tanh(L/1.7)
exec(open(F_+'/shots7.py').read())
