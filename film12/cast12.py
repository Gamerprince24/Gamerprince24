"""New in Episode 7: the Fallen Angel (the same boy, the same scarf and headphones, and over them the armour he wore as the First Angel, burnt black), his two wings, Malachor out of the dark, his spear, and the soldiers of heaven. The boy, Seraphiel, Varkaz and the First Angel are untouched."""
from cast11 import *
from cast6 import _shell
import cast2,cast4,cast5,cast8,cast9,stage
from stage import C,energy,attr,grid,X,_v,_noise,_attr,_val,_rgb,_mixc
from world4 import nodesmat
RUN=['fw_r%d'%i for i in range(7)]   # emblem, breastplate, shoulders, forearms, waist, legs, the ring behind his head
RNG=[0,0]
def fallenarmor(M):
    i0=len(M.v); a=mat('fw_black',(.014,.013,.017),.24,metal=.92); b=mat('fw_plate',(.040,.036,.044),.30,metal=.88); g=mat('fw_gold',(1,.60,.16),.20,metal=.97); g2=mat('fw_gold2',(.60,.35,.09),.30,metal=.95); cl=mat('fw_cape_top',(.012,.011,.016),.75,sheen=.35); ln=mat('fw_lining',(.62,.36,.08),.5,metal=.35,sheen=.3); pl=mat('fw_plume',(.018,.016,.022),.34,metal=.5,sheen=.4); r_=[vein(n,(1,.36,.030),1.2) for n in RUN]; E,RC,RS_,RA,RW_,RL_,HL=r_; r=random.Random(77)
    cuirass(M,a,b,g,RC); M.tube([(sin(q)*1.02,-cos(q)*.78+.04,4.02-.05*cos(q)) for q in[.7+i*(2*pi-1.4)/28 for i in range(29)]],.075,g,'torso',n=8)
    for s in(-1,1):   # two wings of metal folded over his heart
        [add(M,plume((s*(.17+.13*i),-.95+.04*i,3.26+.07*i),(s*.9,0,.62-.10*i),(0,-1,0),.70+.05*i,.11,.2),g if i%2 else a,'torso') for i in range(5)]; M.tube([(s*.22,-1.03,3.08),(s*.50,-1.03,2.84),(s*.30,-1.01,2.64),(s*.52,-.97,2.40)],.026,RC,'torso',n=5); M.tube([(s*.98,-.70,3.94),(s*.68,-.84,3.55),(s*.54,-.84,3.0),(s*.62,-.78,2.30)],.040,g,'torso',n=6); M.tube([(s*.84,-.78,3.80),(s*.96,-.74,3.42),(s*.76,-.80,3.14),(s*.90,-.74,2.74)],.024,RC,'torso',n=5)
        [plate(M,(s*.58,-.12+.03*i,2.72-.30*i),(.60-.04*i,.96-.03*i,.34),((-1.2,.9) if s<0 else (-.9,1.2)),(-.55,.75),(a,b)[i%2],'torso',g) for i in range(2)]
    M.ball((0,-1.09,3.40),.19,E,'torso',(1,.6,1)); [M.tube([(R_*cos(q),-1.07,3.40+R_*sin(q)) for q in[i*pi/12 for i in range(25)]],w,m,'torso',n=6) for R_,w,m in((.30,.032,g),(.40,.016,E))]; [add(M,horn([(cos(q)*.22,-1.10,3.40+sin(q)*.22),(cos(q)*(.62 if i%2==0 else .42),-1.06,3.40+sin(q)*(.62 if i%2==0 else .42))],.060,0,6,5,1),E if i%2==0 else g,'torso') for i,q in enumerate([j*pi/4 for j in range(8)])]
    belt(M,2.12,a,g,2.20); M.ball((0,-.88,2.12),.16,RW_,'torso',(1,.6,1)); [add(M,horn([(cos(q)*.16,-.86,2.12+sin(q)*.16),(cos(q)*.40,-.82,2.12+sin(q)*.40)],.07,0,5,4,1),g,'torso') for q in[k*pi/3+pi/6 for k in range(6)]]
    for i in range(7): q=-1.35+.45*i; i!=3 and plate(M,(sin(q)*.38,-cos(q)*.14,1.66),(1.02,.80,1.04+.14*(i%2==0)),(q-.21,q+.21),(-1.2,.55),a if i%2 else b,'torso',g,6,9)
    sheet(M,((-.30,.30,-.90,2.02),(-.36,.36,-1.16,.48)),.05,cl,'torso',12); [M.tube([(s*.30,-.93,2.0),(s*.36,-1.19,.50)],.028,g,'torso',n=5) for s in(-1,1)]; M.tube([(0,-.96,1.85),(0,-1.08,1.2),(0,-1.17,.62)],.028,RW_,'torso',n=5)
    for S,s in sides:
        x=s*1.53; tw=tailw(S)
        # the cape hangs from his waist, so that there is room for what grows out of his back
        for i in range(3): p=((s*(.05+.40*i),s*(.45+.40*i),.66-.10*i,2.18),(s*(.14+.72*i),s*(.70+.74*i),2.05-.28*i,.04+.14*(i%2))); sheet(M,p,.06,cl,tw,15); sheet(M,tuple((u+s*.01,v-s*.01,y-.06,z+.04*k) for k,(u,v,y,z) in enumerate(p)),.02,ln,tw,15); [M.tube([(p[0][e]+(p[1][e]-p[0][e])*q,p[0][2]+(p[1][2]-p[0][2])*q**1.1+.05,p[0][3]+(p[1][3]-p[0][3])*q) for q in(0,.3,.6,.99)],.032,g,tw,n=5) for e in(0,1)]; add(M,horn([((p[1][0]+p[1][1])/2,p[1][2]+.06,p[1][3]+.10),((p[1][0]+p[1][1])/2,p[1][2]+.02,p[1][3]+.55),((p[0][0]+p[1][1])/2,p[1][2]-.20,p[1][3]+.95)],.06,0,5,5,1),g,tw)
        for i in range(5): plate(M,(x+s*(.15-.02*i),0,4.10-.23*i),(1.05-.045*i,1.0-.045*i,.58),(-pi,pi),(.03,1.45) if i==0 else (.07,.60),(a,g,b,a,b)[i],'armU.'+S,g)
        [add(M,plume((x-s*.32+s*.16*i,.18+.10*(i%3),4.60-.05*(i%4)),(s*(.42+.10*i),.60,.50-.10*(i%3)),(0,.2,1),.95+.14*(i%4),.15,.3),pl if i%3 else g2,'armU.'+S) for i in range(9)]
        [add(M,horn([(x+s*(.0+.24*i),.0,4.58-.12*i),(x+s*(.34+.34*i),.10,5.30-.24*i),(x+s*(.36+.52*i),.26,6.20-.60*i)],.16,.02,8,14,.75),(a,g,a)[i],'armU.'+S) for i in range(3)]; [M.tube([(x+s*(.05+.24*i),-.10,4.64-.12*i),(x+s*(.33+.33*i),-.03,5.28-.24*i),(x+s*(.35+.50*i),.16,6.0-.58*i)],[.035,.03,.008],RS_,'armU.'+S,n=5) for i in(0,2)]
        M.ball((x+s*.12,-1.10,4.16),.14,RS_,'armU.'+S,(1,.6,1)); [add(M,horn([(x+s*.12+cos(q)*.16,-1.08,4.16+sin(q)*.16),(x+s*.12+cos(q)*(.44 if j%2==0 else .29),-1.06,4.16+sin(q)*(.44 if j%2==0 else .29))],.055,0,5,4,1),g,'armU.'+S) for j,q in enumerate([k*pi/4 for k in range(8)])]
        # gauntlets: four lames, claws of gold at the elbow, writing round the wrist
        sleeve(M,(x-s*.02,0),(.70,.70),(3.04,2.06),a,'armL.'+S,.14,g); [plate(M,(x-s*.02,-.05,2.90-.22*i),(.84-.03*i,.86-.03*i,.34),(-1.3,1.3),(-.5,.7),(b,a,b,a)[i],'armL.'+S,g) for i in range(4)]; M.tube([(x,-.94,2.96),(x+.12,-.95,2.74),(x-.10,-.94,2.52),(x,-.92,2.22)],.030,RA,'armL.'+S,n=5); [M.tube([(x+cos(q)*.80,sin(q)*.80,z) for q in[k*pi/10 for k in range(21)]],.030,RA,'armL.'+S,n=5) for z in(2.14,2.44)]; [add(M,horn([(x+s*(.58+.04*i),.10+.14*i,2.84-.16*i),(x+s*(1.02+.02*i),.30+.16*i,3.14-.12*i),(x+s*(1.18+.06*i),.50+.18*i,3.72-.26*i)],.12,0,7,9),(g,a,g)[i],'armL.'+S) for i in range(3)]; [add(M,horn([(x+.26*(j-1.5),-.60,2.10),(x+.27*(j-1.5),-.74,1.94),(x+.26*(j-1.5),-.66,1.72)],.09,0,5,6),g,'armL.'+S) for j in range(4)]
        plate(M,(s*.52,0,1.86),(.70,.70,.46),(-1.5,1.5),(-.9,.25),a,'legU.'+S,g); sleeve(M,(s*.505,0),(.61,.61),(1.08,.12),a,'legL.'+S,.09,g); M.tube([(s*.505,-.69,.94),(s*.62,-.71,.72),(s*.42,-.71,.50),(s*.505,-.69,.28)],.026,RL_,'legL.'+S,n=5); plate(M,(s*.505,-.28,1.12),(.45,.42,.40),(-1.4,1.4),(-1.2,1.3),g,'legL.'+S,g2); [plate(M,(s*.505,-.20-.18*i,.02),(.60-.07*i,.64-.02*i,.40-.06*i),(-1.6,1.6),(.05,1.4),a if i%2==0 else b,'legL.'+S,g) for i in range(3)]; [add(M,horn([(s*.60,.10+.1*i,1.02-.3*i),(s*1.0,.30+.1*i,1.22-.3*i),(s*1.20,.55+.1*i,1.66-.34*i)],.13,0,7,9),g if i==0 else a,'legL.'+S) for i in range(2)]
        [add(M,horn([H(s*(.70+.02*i),.20+.12*i,.50-.16*i),H(s*(.98+.05*i),.36+.14*i,.86-.16*i),H(s*(1.04+.12*i),.56+.16*i,1.42-.30*i)],.095,0,6,10,.6),(a,g,a)[i],'head') for i in range(3)]   # behind the headphones
    # the ring: whole again, and dark, with the light only on its edges
    for R_,w_,m in((1.30,.050,HL),(1.46,.060,a),(1.60,.020,HL)): M.tube([H(sin(q)*R_,.92,.34+cos(q)*R_) for q in[2*pi*i/60 for i in range(61)]],w_,m,'head',n=7)
    for j in range(20): q=2*pi*j/20; L=(2.55 if j==0 else 2.15 if j%5==0 else 1.98 if j%2==0 else 1.80); add(M,horn([H(sin(q)*1.52,.92,.34+cos(q)*1.52),H(sin(q)*L,.94,.34+cos(q)*L)],.070,0,5,4,1),(HL,a)[j%2] if j%5 else g,'head')
    RNG[:]=[i0,len(M.v)]
def fallen():   # returns rig, arm marks, materials that grow, one input per group of runes
    mk=cast2.make; cast2.make=lambda *a,extra=None,**k: mk(*a,extra=lambda M:(extra(M),fallenarmor(M)),**k)
    try: r,m=cast5.hero()
    finally: cast2.make=mk
    o=r.children[0]; n=len(o.data.vertices); co=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',co); co=co.reshape(-1,3); i0,i1=RNG; d=np.linalg.norm((co-np.array([0,-1.05,3.4]))*np.array([1,.55,1]),axis=1); a=np.zeros((n,3),np.float32); a[i0:i1,0]=np.clip(d[i0:i1]/4.6,0,1)**.9; hd=co[:,2]>5.45; idx=np.zeros(n,bool); idx[i0:i1]=True; a[hd&idx&(np.abs(co[:,0])<2.0),0]=np.clip(.80+.10*np.abs(co[hd&idx&(np.abs(co[:,0])<2.0),0]),0,1); attr(o,'ck',a); G=[]; I_=[]
    for q in {q.name:q for q in o.data.materials if q.name.startswith('fw_')}.values():
        X.nt=nt=q.node_tree; x,_,_=_attr('ck'); k=_val('grow',1.); dd=k*1.25-x; al=dd.step(0,.012); I=nt.nodes['Principled BSDF'].inputs; X.link(al,I['Alpha']); G.append(q)
        if q.name.startswith('fw_r'): pass
        else: hot=(1-dd*8).op('MAXIMUM',0.); I['Emission Color'].default_value=(1,.50,.10,1); X.link(hot*hot*7,I['Emission Strength'])
    I_=[bpy.data.materials[n].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'] for n in RUN]; r.name='Fallen'; o.name='FallenBody'; return r,m,G,I_
# ================================================================ wings
def nightfeather(name):   # black metal, a line of light round the edge, and something that runs along it
    def fn():
        x,y,z=_attr('uv'); q=x.abs(); t=_val('t'); g=_val('g',1.); rib=(1-(q*13)).op('MAXIMUM',0.); barb=((y*52+q*9).sin()*.5+.5); ed=(q.step(.66,.86).op('MAXIMUM',y.step(.93,.985)))*y.step(.10,.30); fl=((y*7-t*4.2+z*19).sin()*.5+.5)**3; w=_noise(_v(x*2+z*9,y*5-t*1.4,z*13),1.7,3); vein_=rib*y.step(.05,.2)*(1-y.step(.75,.95)); k=(ed*(.62+.75*fl)+vein_*(.25+.9*fl)+(w-.60).op('MAXIMUM',0.)*2.2*fl)*g
        c=_mixc(barb*.35+y*.25,_rgb('b',(.008,.007,.010)),_rgb('b2',(.045,.040,.050))); c=_mixc((k*1.6).op('MINIMUM',1.),c,_mixc((k-.55).step(.1,.7),_rgb('e1',(1,.27,.018)),_rgb('e2',(1,.50,.10)))); return c,barb*.14+(1-rib)*.35,k*_val('e',1.1)
    return nodesmat(name,fn,.26,.88)
class Night(cast5.Wings):   # one pair, and nobody alive has seen a bigger one. grow: 0 nothing .. 1 whole; every feather has its own moment
    ROWS=((27,0.,1.0,.36),(23,-.07,.76,.35),(19,-.14,.55,.33),(16,-.20,.38,.31),(13,-.26,.24,.28))
    def set(s,r,t,spread=1.,flap=0.,lag=0.,g=1.,e=1.5,ruffle=1.,grow=1.):
        Mw=np.array(r.matrix_world@(r.pose.bones['torso'].matrix@r.pose.bones['torso'].bone.matrix_local.inverted())); F=s.F; sd=F[:,0]; q=F[:,1]; B=s.bones(spread,1); u=np.array([0,.30,.72,1.]); b=np.stack([np.interp(q,u,B[:,i]) for i in range(3)],1); G=np.clip(grow*1.75-.45*q-.30*F[:,5],0,1); G=G*G*(3-2*G)
        an=(-1.42+1.82*q**1.25)*spread+(-1.50+.10*q)*(1-spread)+F[:,6]*(.4+.6*ruffle); an=an+.05*np.sin(t*5+q*7+F[:,5]*6)*ruffle; d=np.stack([np.cos(an),.14+.10*np.sin(t*2.3+q*5)*ruffle+.55*lag*q,np.sin(an)],1); d/=np.linalg.norm(d,axis=1,keepdims=True); L=(2.1+3.3*q**1.15)*F[:,3]*G
        nrm=np.array([0,1.,0])-d*d[:,1:2]; nrm/=np.linalg.norm(nrm,axis=1,keepdims=True); w=np.cross(d,nrm); U,Vv=s.u,s.v; wd=(F[:,4]*(.72+.50*L/4)*G**.5)[:,None]*(np.sin(np.pi*np.clip(Vv*.93+.07,0,1)**.62)**.6)[None]
        fl_=(1-G)**2; a_=F[:,5]*6.28+t*3; off=np.stack([np.cos(a_)*2.2,-.6+np.sin(a_*1.3)*1.4,np.sin(a_)*2.2+.8],1)*fl_[:,None]   # until it is whole it is still on its way
        p=b[:,None]+off[:,None]+np.array([0,1,0])*(F[:,2]*.9)[:,None,None]+d[:,None]*(L[:,None]*Vv[None])[...,None]+w[:,None]*(wd*U[None])[...,None]+nrm[:,None]*(.16*L[:,None]*Vv[None]**2-.10*np.abs(U)[None]*F[:,4][:,None]-.02*(F[:,1]*19)[:,None]*.35)[...,None]; ar=[]; rk=min(1,grow*2.6)
        for side in(1,-1):
            c=np.stack([np.interp(np.linspace(0,1,10)*rk,u,B[:,i]) for i in range(3)],1); [c.__setitem__(slice(1,-1),(c[:-2]+2*c[1:-1]+c[2:])/4) for _ in range(2)]; rr=np.interp(np.linspace(0,1,10),[0,.3,.72,1],[.34,.27,.22,.05])*rk; a=np.linspace(0,2*pi,9)[:-1]; tn=np.gradient(c,axis=0); tn/=np.linalg.norm(tn,axis=1,keepdims=True)+1e-9; n1=np.cross(tn,[0,1.,0]); n1/=np.linalg.norm(n1,axis=1,keepdims=True)+1e-9; ar.append((side,(c[:,None]+n1[:,None]*np.cos(a)[None,:,None]*rr[:,None,None]+np.array([0,1.,0])*np.sin(a)[None,:,None]*rr[:,None,None]*.8).reshape(-1,3)))
        def world(x,side): a=(flap+s.tilt); c_,s_=np.cos(a),np.sin(a); X_=x[...,0]*c_-x[...,2]*s_; Z=x[...,0]*s_+x[...,2]*c_; y=x[...,1]; o=np.stack([(X_*s.size+s.at[0])*side,y*s.size+s.at[1],Z*s.size+s.at[2]],-1); return o@Mw[:3,:3].T+Mw[:3,3]
        P_=world(p,sd[:,None]); tip=P_.reshape(len(F),-1,3); s.p=tip[:,-3]; s.root=tip[:,2]; s.G=G; V_=np.concatenate([P_.reshape(-1,3)]+[world(k,side) for side,k in ar]); s.o.data.vertices.foreach_set('co',V_.astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=grow<=.01; setm_(s.m,t=t,g=g,e=e)
def setm_(m,**k):
    for n,v in k.items(): m.node_tree.nodes[n].outputs[0].default_value=v
# ================================================================ Malachor: the same armour, the same cowl. this time there is light enough to see who is in it
def malachor():
    mk=cast4.make; cast4.make=lambda *a,**k: mk(*a,**{**k,'skin':(.17,.125,.105),'brow':(.030,.022,.018)})
    try: r=cast8.malachor()
    finally: cast4.make=mk
    return r
def spear():   # the judgment: as long as two men, black and gold, and a blade that is its own light. +z to the point, 0 where the hand is
    M=C.Mesh(); k=mat('sp_black',(.020,.018,.022),.28,metal=.9); g=mat('sp_gold',(1,.62,.18),.20,metal=.97); e=mat('sp_blade',(1,.56,.11),.22,emit=1.5); e2=mat('sp_core',(1,.82,.46),.2,emit=2.6)
    M.tube([(0,0,z) for z in np.linspace(-5.2,5.4,12)],.15,k,'x',n=10); [M.tube([(cos(z*2.2+a)*.17,sin(z*2.2+a)*.17,z) for z in np.linspace(-4.6,5.0,60)],.030,g,'x',n=5) for a in(0,pi)]; [lathe_(M,z,R_,g) for z,R_ in((-5.0,.30),(-2.2,.24),(1.9,.24),(5.2,.36))]; add(M,horn([(0,0,-5.1),(0,0,-5.8),(0,0,-6.9)],.24,0,4,8,1),g,'x')
    w=.66; z0=5.5; z1=10.4; M.add([(0,0,z1),(w,0,z0+1.5),(0,.20,z0+1.5),(-w,0,z0+1.5),(0,-.20,z0+1.5),(0,0,z0-.2)],[[0,1,2],[0,2,3],[0,3,4],[0,4,1],[5,2,1],[5,3,2],[5,4,3],[5,1,4]],e,'x'); M.add([(0,0,z1-.9),(.20,0,z0+1.7),(0,.25,z0+1.7),(-.20,0,z0+1.7),(0,-.25,z0+1.7),(0,0,z0+.4)],[[0,1,2],[0,2,3],[0,3,4],[0,4,1],[5,2,1],[5,3,2],[5,4,3],[5,1,4]],e2,'x')
    for s in(-1,1): [add(M,horn([(s*.12,0,5.3+.18*i),(s*(1.0+.15*i),0,5.5+.5*i),(s*(1.35-.25*i),0,7.3+.75*i)],.17,0,5,10,.6),(g,k,g)[i],'x') for i in range(3)]; M.tube([(s*.10,0,5.0),(s*.85,0,4.5),(s*1.05,0,3.8)],[.11,.09,.01],g,'x',n=6)
    M.ball((0,0,5.45),.30,e2,'x',(1,.8,1)); o=static_(M,'JudgmentSpear'); return o
def lathe_(M,z,R_,m): M.tube([(cos(a)*R_*.7,sin(a)*R_*.7,z) for a in[i*pi/8 for i in range(17)]],R_*.36,m,'x',n=6)
def static_(M,name): o=stage.fxo(M,name,True); o.rotation_mode='QUATERNION'; return o
# ================================================================ the soldiers of heaven
def guard(i):
    def x(M):
        r=random.Random(40+i); a=mat('gd_white',(.86,.87,.90),.30,metal=.30); b=mat('gd_silver',(.58,.62,.70),.24,metal=.94); g=mat('gd_gold',(1,.62,.18),.20,metal=.97); cl=mat('gd_cloth_top',((.80,.78,.74),(.40,.30,.12),(.12,.18,.36))[i%3],.85,sheen=.35); un=mat('gd_mail',(.20,.22,.28),.5,metal=.6); sy=vein('gd_sign',(1,.60,.14),2.2)
        cuirass(M,a,b,g,sy); M.ball((0,-1.03,3.44),.17,sy,'torso',(1,.6,1)); [add(M,horn([(cos(q)*.20,-1.03,3.44+sin(q)*.20),(cos(q)*(.50 if j%2==0 else .34),-1.0,3.44+sin(q)*(.50 if j%2==0 else .34))],.05,0,5,4,1),sy if j%2==0 else g,'torso') for j,q in enumerate([k*pi/4 for k in range(8)])]; belt(M,2.10,un,g,2.16)
        for j in range(7): q=-1.35+.45*j; plate(M,(sin(q)*.34,-cos(q)*.12,1.72),(.92,.70,.90+.08*(j%2)),(q-.21,q+.21),(-1.15,.5),b if j%2 else a,'torso',g,6,8)
        sheet(M,((-.30,.30,-.86,2.0),(-.34,.34,-1.06,.55)),.05,cl,'torso',10)
        for S,s in sides:
            X_=s*1.55; tw=tailw(S); sheet(M,((s*.0,s*1.05,.62,3.9),(s*.06,s*1.55,1.55,.55)),.06,cl,tw,13); M.tube([(s*1.05,.66,3.9),(s*1.30,1.10,2.3),(s*1.55,1.60,.58)],.045,g,tw,n=5)
            for j in range(3): plate(M,(X_+s*(.10-.02*j),0,4.0-.25*j),(1.06-.05*j,1.0-.04*j,.60),(-pi,pi),(.05,1.45) if j==0 else (.08,.60),(a,b,a)[j],'armU.'+S,g)
            [add(M,horn([(X_+s*(.20+.14*j),.16,4.30-.12*j),(X_+s*(.55+.24*j),.26,4.86-.18*j),(X_+s*(.72+.36*j),.42,5.40-.42*j)],.13,0,7,12,.7),g if j%2==0 else a,'armU.'+S) for j in range(3)]
            sleeve(M,(X_,0),(.64,.64),(3.02,2.08),a,'armL.'+S,.13,g); plate(M,(X_,-.05,2.62),(.73,.75,.50),(-1.1,1.1),(-.7,.8),b,'armL.'+S,g); sleeve(M,(s*.505,0),(.585,.585),(1.05,.12),a,'legL.'+S,.08,g); plate(M,(s*.505,-.26,1.12),(.43,.38,.38),(-1.4,1.4),(-1.2,1.3),b,'legL.'+S,g); [plate(M,(s*.505,-.20-.18*j,.02),(.58-.07*j,.62-.02*j,.38-.06*j),(-1.6,1.6),(.05,1.4),b if j%2 else a,'legL.'+S) for j in range(3)]; plate(M,(s*.52,0,1.80),(.66,.66,.44),(-1.5,1.5),(-.9,.25),b,'legU.'+S,g)
            M.box(H(s*.64,-.20,-.26),(.15,.86,.84),g,'head',.06); M.box(H(s*.47,-.66,-.36),(.26,.10,.52),g,'head',.04,rot=RY(s*.30)); [add(M,horn([H(s*.74,-.02+.10*j,.14-.04*j),H(s*(1.02+.06*j),.14+.13*j,.56-.12*j),H(s*(1.12+.12*j),.34+.16*j,1.10-.26*j)],.11,0,6,10,.6),a if j%2 else g,'head') for j in range(3)]
        cap=[_shell(2*pi*q/36,pi/2+((.62-1.3*(1-cos(2*pi*q/36))/2)-pi/2)*j/8,.13) for j in range(9) for q in range(36)]; add(M,(cap,[[j*36+q,(j+1)*36+q,(j+1)*36+(q+1)%36,j*36+(q+1)%36] for j in range(8) for q in range(36)]),g,'head'); M.box(H(0,-.72,.06),(.13,.10,.60),g,'head',.03); M.tube([H(sin(q)*.80,-cos(q)*.80,.36+.05*cos(q)) for q in[j*pi/14 for j in range(29)]],.06,b,'head',n=7); M.ball(H(0,-.84,.44),.10,sy,'head',(.9,.6,1.3))
        [add(M,horn([H(0,-.62+.30*j,.80+.05*j),H(0,-.50+.36*j,1.25+.06*j),H(0,-.18+.46*j,1.62-.10*abs(j-1))],.13,0,5,9,.45),cl if i!=1 else a,'head') for j in range(5)]
        M.tube([(sin(q)*.82,-cos(q)*.64+.02,3.98-.06*cos(q)) for q in[j*pi/14 for j in range(29)]],.14,a,'torso',n=9); nose(M,mat('gd_skin%d'%i,((.86,.68,.58),(.48,.32,.24),(.70,.52,.42))[i%3],.5),.085)
    sk=((.86,.68,.58),(.48,.32,.24),(.70,.52,.42))[i%3]; return cast2.make('Guard%d'%i,skin=sk,top=(.20,.22,.28),pants=(.20,.22,.28),shoe=(.58,.62,.70),hair=None,haircol=(.3,.2,.1),eye=((.16,.50,.90),(.60,.38,.10),(.24,.56,.40))[i%3],brow=(.20,.13,.07),extra=x,bulk=1.0,tails=True)
def lance():   # what every soldier carries
    M=C.Mesh(); g=mat('gd_gold',(1,1,1)); w=mat('gd_silver',(1,1,1)); e=mat('gd_lance',(1,.66,.22),.3,emit=1.8); M.tube([(0,0,-4.2),(0,0,4.6)],.095,w,'x',n=8); M.add([(0,0,7.0),(.34,0,5.2),(0,.11,5.2),(-.34,0,5.2),(0,-.11,5.2),(0,0,4.5)],[[0,1,2],[0,2,3],[0,3,4],[0,4,1],[5,2,1],[5,3,2],[5,4,3],[5,1,4]],e,'x'); [add(M,horn([(s*.06,0,4.4),(s*.46,0,4.7),(s*.50,0,5.5)],.10,0,5,7,.7),g,'x') for s in(-1,1)]; [lathe_(M,z,.20,g) for z in(-4.1,4.4,0)]; return M
