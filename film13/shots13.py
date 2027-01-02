# The shots of Episode 8. Each one is a function of time and nothing else. The battlefield runs along x: Heaven on the left, Hell on the right.
MARKS_T={}; MA_=MARKS_T.__setitem__; A=ap; VW=lambda x,y,z=0.:V((x,y,vh(x,y)+z)); FW_=lambda x,y,z=0.:V((x,y,gz(x,y)+z))
def sl(t,t0,d,k=.12): q=t-t0; return t if q<0 else t0+(q*k if q<d else d*k+(q-d))   # time that thickens for d seconds after t0
_fw13=fw
def fw(*a,**k): k.setdefault('lit',1); return _fw13(*a,**k)   # in this form his eyes are always gold
# ================================================================ 1. the sky turns black
G0=S_('@girl'); BSTOP=A('@girl',.62); SPL=S_('@split')+1.02; GPZ=(0.,2.)
for o_ in [GI]+list(GI.children_recursive):   # the sun must not wash her face out when the camera passes it
    for sl_ in getattr(o_,'material_slots',()):
        if sl_.material and sl_.material.use_nodes and not sl_.material.name.endswith('_mt'):
            n_=sl_.material.name+'_mt'; m_=bpy.data.materials.get(n_)
            if m_ is None:
                m_=sl_.material.copy(); m_.name=n_
                for q_ in m_.node_tree.nodes:
                    if q_.type=='BSDF_PRINCIPLED': q_.inputs['Specular IOR Level'].default_value=.06
            sl_.link='OBJECT'; sl_.material=m_
def girl(t,v,x=0.,y=2.,yaw=0.,**f): pose(GI,alive(v,t,GI,1.3)); put(GI,x,y,vh(x,y),yaw=yaw,sc=GI['sc']); face(GI,t,**f)
LUP=B(t=(-.06,0,.05),h=(-.46,0,.0),l=(.12,.12,0),r=(.55,.10,0),el=.3,er=1.5,a=(.04,.04),b=(-.04,.04))
@sh(G0)
def girl1(t,u):   # she was watching the birds
    q=t-G0; eldoria(t,wind=1.25); girl(t,track(q,[(0,B(t=(.02,0,.12),h=(-.05,0,.35),l=(.3,.12,0),r=(.5,.1,0),el=.5,er=1.1)),(.75,LUP),(9,LUP)]),wide=.2+.4*ss(q,.6,1.),open=.12,smile=.35*(1-ss(q,.5,.9))); cu(GI,u,-.30,-.06,2.9,44,-.06,4.42,d1=2.3); lights(head(GI),.62,1,(1,.90,.72),(.8,.9,1),1.5); d2('leaves',n=12,k=1.)
@sh(A('@girl',.40))
def girl2(t,u):   # all at once they have nowhere to fly to
    k=1-ss(t,BSTOP-.15,BSTOP+.25); eldoria(t,'eld0','eldw',.5*(1-k),wind=.06+1.2*k,sk=dict(crk=.10*(1-k))); birds(min(t,BSTOP)-.0,(0,19,15),7.5,11); shoot((-1.6,-3.5+1.2*u,2.2),(.6,24,17.5),22,hand=.5+3.5*(1-k)); d2('leaves',n=14,k=k); (1-k)>.1 and d2('warp',(0,30,16),kind='heat',r=30,k=.9*(1-k))
@sh(A('@girl',.76))
def girl3(t,u):   # gold in one eye, red in the other
    k=ss(u,.1,.7); eldoria(t,'eld0','eldw',.5+.3*k,wind=.05,crk=.12*k); girl(t,LUP,wide=.6+.5*k,open=.35*k,sad=.3*k); p=head(GI); shoot(p+V((-.12,-2.25,.36)),p+V((0,0,.27)),52,hand=2.+4*k); lights(p,.50,1,(1,.90,.72),(.8,.9,1),.6); alight(0,p+V((-2.4,-1.5,.9)),210*k,(1,.70,.26)); alight(1,p+V((2.4,-1.5,.9)),230*k,(1,.10,.04)); P2.set([(1.6*sin(i*2.4),2+1.2*cos(i*1.7),vh(0,2)+.1+.25*((t*3+i*.3)%1)) for i in range(8)],[.10]*8,[.6]*8)
def crowd_v(t,t0=None,up=1.,sp=1.):   # the people of Eldoria. t0: when they start to run
    for i,(r,x,y,yw0) in enumerate(((FRU,-2.9,7.5,2.9),(POT,2.9,10.5,-2.8),(SHE,-1.5,13.5,3.3),(GRA,3.3,4.5,-2.5),(CAR,1.4,16.5,3.),(KIA,-2.1,3.6,2.7),(KIB,2.0,7.2,3.4))):
        if t0 and t>t0+.13*i: go(r,t,t0+.13*i,t0+.13*i+3.6,(x,y),(x*.9+.6*sin(i*3),y-25*sp),r['sc'],True); face(r,t,wide=1.,open=.6,sad=.6)
        else: pose(r,alive(B(t=(-.10*up,0,.1*sin(i*2)),h=(-.45*up,0,.12*sin(i*3)),l=(.3+1.5*(i%3==0),.25,0),r=(.3+.9*(i%3==1),.25,0),el=.9,er=.8,a=(.1,.05),b=(-.12,.05)),t,r,1.4)); put(r,x,y,vh(x,y),yaw=yw0,sc=r['sc']); face(r,t,wide=.9,open=.45+.2*sin(t*3+i),sad=.5)
@sh(S_('@split'))
def split1(t,u):   # from her eyes to the end of the world
    q=t-SPL; k=ez(0,.5,q); e=ez(0,.72,u); eldoria(t,'eldw',op=k*.999+(.001 if q>0 else 0),crk=ss(t,S_('@split')-.1,SPL),wind=.05+2.2*bump(q,.25,.5,1.2,2.5),sk=dict(fl=max(0,1-abs(q)/.25)*1.3)); girl(t,LUP,wide=1,open=.6,sad=.3); crowd_v(t); p=head(GI); a=p+V((-.10,-2.1,.05)); b=VW(.9,-25,4.9); tg=p.lerp(V((1,90,66)),ss(u,.18,.66)); shoot(a.lerp(b,e),tg,lerp(40,18,ss(u,.05,.55)),hand=2.+7*bump(q,0,.05,.4,1.1)); lights((0,2,5),.6,1,(1,.84,.60),(1,.30,.16)); alight(0,(-9,6,14),2400*k,(1,.72,.30)); alight(1,(9,6,14),2400*k,(1,.13,.05))
    for c,cl in((GP,(1,.82,.46)),(DP,(1,.16,.06))): d2('rays',c,r=150*k,k=1.*(1-ss(q,.3,1.4))*k,col=cl); 0<=q<.9 and d2('burst',c,q=min(.99,q/.9),r=70,col=cl); d2('warp',c,kind='ring',r=8+190*max(0,q),k=1.4*max(0,1-q/1.1)) if q>0 else d2('warp',c,kind='pinch',r=70,k=.9*ss(q,-.8,0))
    0<=q<.10 and d2('flash',k=.9*(1-q/.10),col=(1,.93,.84)); shock(RGB[0],t,SPL+.28,(0,46,5),74,1.0); shock(RGB[1],t,SPL+.36,(0,46,3),78,1.1); PU.blast(t,SPL+.42,(0,12,.3),26,1.5,1.); q>.3 and d2('leaves',n=24,k=2.); d2('lines',(0,60,50),k=.7*bump(q,0,.05,.25,.6),col=(1,.9,.7))
HT['split']=(SPL,'black',4)
@sh(A('@split',.72))
def split2(t,u):   # hell does not open a door, it breaks one
    q=t-A('@split',.72)-.10; eldoria(t,'eldw',op=1.,crk=1-.3*u,wind=1.,sk=dict(fl=.5)); c=DP; shoot((18,70,64),(40+10*u,250,150),20,hand=2.+6*bump(q,0,.04,.3,.8)); clash13(t,A('@split',.72)+.10,c+V((-6,-30,-4)),.85,1.,2.4,True); S2.hang(t,(40,140,70),60,60,2.6,1.,70,20); d2('embers',n=40,col=(1,.36,.10),k=1.4)
@sh(S_('@pour'))
def pour1(t,u):   # they have been waiting behind it
    t0=S_('@pour'); eldoria(t,'eldw','fldg',.4,op=1.,wind=1.); show('vale','cloud13'); pour(t,0,1.,0.); e=soft(u); c=V((-62,128,104)).lerp(V((-30,112,86)),e); n=11; i=np.arange(n); f=((t-t0)*.30+i/n)%1*.60; P_=np.stack([GP.x+10+(c.x-GP.x+18*np.cos(i*2.4))*f**1.3,GP.y-8-(GP.y-c.y+26)*f**1.3,GP.z-10-(GP.z-c.z+10*np.sin(i*1.9))*f**1.3+3],1); D_=np.tile(np.array(c-GP),(n,1)); CH['sword'].set(t,P_,math.atan2(D_[0][0],-D_[0][1]),1.5,'fly',.9,arm=1.5); wingtrails(t,P_,D_,46,.55); shafts13(t,.9,None,(-40,60,0),11.,70); dg=(GP-c).normalized(); sd=dg.cross(V((0,0,1))).normalized(); yf=math.atan2(-dg.x,dg.y)
    for j,(k_,a0,sx,z0) in enumerate(((1,34.,-4.6,-2.5),(0,52.,5.5,-5.),(4,66.,-1.,-.5))): p=c+dg*(a0-22*(t-t0)/2.8)+sd*(sx+.6*sin(t*2+j))+V((0,0,z0+.5*sin(t*3+j*2))); cel(k_,t+j,B(t=(.02,0,.15),h=(.35,0,0),l=(.25,.45,0),r=(1.5,.2,0),el=.5,er=.25,a=(-.05,.1),b=(-.35,.1),ka=.4,kb=.8),p.x,p.y,p.z-3,yf,1.,.15,8.,pitch=.85,wd=tuple(-dg+V((0,0,.05))),angry=.8)
    lights(c+dg*30,2.2,1,**HGL); shoot(c,GP+V((18*e,-6,-4)),22,hand=1.6); d2('rays',GP,r=150,k=.55,col=(1,.84,.52)); d2('lines',GP,k=.28,col=(1,.90,.66)); GPL.set([tuple(c+V((9*sin(i*1.9)+4,40+18*cos(i*2.3),10*sin(i*2.7)))) for i in range(18)],*FET(t,18)) if 0 else None
@sh(A('@pour',.26))
def pour2(t,u):   # and so have they
    t0=A('@pour',.26); eldoria(t,'eldw','fldh',.6,op=1.,wind=1.); pour(t,0,0.,1.); e=soft(u); c=V((52,112,84)).lerp(V((44,98,70)),e); tit(t,DP.x+2,DP.y-40,DP.z-76+44*ez(0,1.2,u),math.atan2(-.35,1.),2.5,None,0.,.9*bump(u,.35,.5,.85,1.)); L=[]; n=13
    for i in range(n): f=((t-t0)*.27+i/n)%1; a=DP+V((0,-14,0)); b=c+V((16*cos(i*2.4),-30,13*sin(i*1.9)+1)); p=a.lerp(b,f**1.35); d=(b-a); L.append((p.x+3*sin(t*3+i),p.y,p.z+2*cos(t*2.6+i),math.atan2(d.x,-d.y),2.3+.8*sin(i*3.),-.25,.5*sin(t*2+i)))
    FI.set(t,L); wingtrails(t,[q[:3] for q in L],(c-DP),40,.45,.9,RWR); shoot(c,DP+V((-4,0,-14+6*e)),22,hand=2.); THE.set(t,np.stack([DP.x+np.cos(THE.r[:,0]*6.28)*52,0*THE.r[:,0]+DP.y-12,DP.z+np.sin(THE.r[:,0]*6.28)*50],1),9+9*THE.r[:,1],3.2,al=.9); d2('rays',DP,r=140,k=.45,col=(1,.24,.09)); d2('embers',n=40,col=(1,.34,.10),k=1.5); skybolts(t,1.4,10,False,True,1.5)
@sh(A('@pour',.50))
def pour3(t,u):   # nobody here has a word for it
    eldoria(t,'eldw',op=1.,wind=1.); pour(t); crowd_v(t); girl(t,LUP,-.2,1.2,.1,wide=1.,open=.4,sad=.5); v=B(t=(.12,0,-.1),h=(-.30,0,.10),l=(.9,.1,0),r=(.35,.25,0),el=.6,er=.6,a=(.12,.05),b=(-.12,.05)); pose(LY,alive(v,t,LY,1.3)); put(LY,1.25,2.1,vh(1.2,2.1),yaw=.05); face(LY,t,wide=.8,sad=.5,open=.3); e=soft(u); shoot(VW(-3.4+2.0*e,-6.2,3.0),VW(.35+.3*e,3.0,3.75),31,hand=1.1); lights((.5,1,4.4),.55,1,(1,.84,.62),(1,.4,.2),.8); alight(0,(-7,-3,8),1100,(1,.72,.30)); alight(1,(8,-3,7),1200,(1,.13,.05)); d2('leaves',n=14,k=1.)
@sh(A('@pour',.74))
def pour4(t,u):   # seven thousand years ago. tonight
    t0=A('@pour',.74)+.25; eldoria(t,'eldw',op=1.,wind=1.5); pour(t); crowd_v(t,t0); pose(LY,alive(B(t=(.05,0,0),h=(-.2,0,0),l=(.2,.2,0),r=(.5,.2,0),el=.4,er=.5),t,LY)); q=t-t0-.5; go(LY,t,t0+.5,t0+3.,(1.1,1.8),(.8,-16),None,True) if q>0 else put(LY,1.1,1.8,vh(1,1.8),yaw=pi); (go(GI,t,t0+.5,t0+3.,(-.3,1.2),(-.5,-16),GI['sc'],True) if q>0 else girl(t,LUP,-.3,1.2,pi)); e=soft(u); shoot(VW(-.8,-15-5*e,2.2+2.4*e),V((3,90,52-6*e)),18,hand=1.5); lights((0,-3,6),.5,1,(1,.72,.48),(1,.30,.14)); d2('leaves',n=20,k=1.4)
@sh(S_('@black1'))
def black1(t,u): show('none'); mood(t,'hush13'); d2('fade',k=1.); shoot((0,-52,2),(0,0,6),30)
BELL=S_('@title')+.06
@sh(S_('@title'))
def title(t,u):   # the bell of the last day
    q=t-BELL; field_(t,'hush13',smoke=0,fire=0,gg=0,isl=1.); pour(t); shoot((3,-10,26+5*u),(3,250,166-8*u),17,hand=1.); [shock(RGB[0 if i%2 else 2],t,BELL+.16*i,GP+V((0,-20,0)),170,1.7,(pi/2,0,.3)) for i in range(3)]; d2('warp',GP,kind='ring',r=10+220*max(0,q),k=1.2*max(0,1-q/1.3)); d2('rays',GP,r=170,k=.7*max(.2,1-q/1.2),col=(1,.84,.50))
# ================================================================ 2. the armies arrive
DS0=S_('@descend'); LAND=A('@descend',.58)
@sh(DS0)
def desc1(t,u):   # in order, as they do everything
    q=(t-DS0)/(LAND-DS0); li=46*(1-min(1,q*.9))**1.3+3; field_(t,'fldg',shaft=1.6,smoke=.0,fire=0.,cl=False); pour(t,0,1.,.6); Q=ranksH(t,-30,'fly',-3,'fly',n=(0,96,96),lift=li,gap=5.2); wingtrails(t,Q[:40],(.15,-.25,-1),30,.34); cel(4,t,B(t=(.05,0,0),h=(.05,0,0),l=(.5,.7,0),r=(.4,.5,0),el=.4,er=.6,a=(.3,.1),b=(-.2,.1),ka=.5,kb=.7),-17,-10,li*.62+1.,EA-.5,1.,.15,7.,pitch=.10,dl=(.1,-.5,-.8)); shoot(FW_(-9+1.2*u,-25,1.6),V((-25,2,22-5*u)),20,hand=1.2); lights(head(HS[4]),.8,1,**HGL); d2('rays',GP,r=150,k=.45,col=(1,.84,.52)); d2('petals',n=12,col=(1,.84,.50),k=.8)
@sh(A('@descend',.50))
def desc2(t,u):   # the line closes like a gate
    q=t-LAND; z=lambda d:9*max(0,1-ez(-.55,0,q-d,1.)) if q<d else 0.; field_(t,'fldg',shaft=1.2,heat=(-36,-3,26*ss(q,0,.6)+.1,.35*ss(q,0,.3)*(1-ss(q,.8,1.6))),gold=1.); ranksH(t,-38,'stand',lift=z(.05)); LV=track(q,[(-9,'fly'),(-.12,'fly'),(.04,'land','x'),(.55,'land'),(1.2,CGU[0]),(9,CGU[0])])
    for i,x,y,d in((2,-27,-9,0.),(0,-28,-2.5,.10),(1,-29,4,.18)): cel(i,t,LV,x,y,gz(x,y)+z(d),EA-.35,1.-.35*ss(q,.3,1.),.45*(1-ss(q,0,.3))+.05,dl=(0,-.4,.9) if i==1 else (0,-1,.12)); dustring(t,LAND+d,FW_(x,y,.2),9,1.); q>=d and shock(RGB[2 if i else 0],t,LAND+d,FW_(x,y,.4),15,.6)
    formH(t,ss(q,.05,.7)); d2('rays',GP,r=150,k=.4,col=(1,.84,.52)); shoot(FW_(-20.5+1.5*u,-25,2.4),V((-29.5,0,10.2)),22,hand=1.+3.5*bump(q,0,.04,.2,.5)); lights((-27,-4,6.5),1.3,-1,**HGL); wavesE(t,-26,1,3,.7*ss(q,.3,.8))
HL0=S_('@hell'); FOOT=A('@hell',.30)
@sh(HL0)
def hell1(t,u):   # the first thing that comes through is a foot
    q=t-FOOT; w=pi*(.5+.5*ez(-.7,0,q)) if q<0 else pi; x=86-4*ss(q,-.7,.3); field_(t,'fldh',heat=(76,2,20*ez(0,.25,q)+.1,1.3*(q>0)),hell=1.,shaft=0.); tit(t,x,2,None,WE,1.25,dict(luL=(-.95*(1-ez(-.22,0,q,1.)),0,0),llL=(.8*(1-ez(-.22,0,q,1.)),0,0),chest=(.25,0,0)),0.,.7*bump(q,.5,.7,1.3,1.8)); ranksD(t,88,'stand',n=(30,0,0)); shoot(FW_(57,-18+1.5*u,1.1),V((80,2,lerp(3.4,18.5,ss(q,.18,.7)))),18,hand=1.+8*bump(q,0,.03,.2,.55)); hit(t,FOOT,(76,-.5,1.6),(1,.24,.06),12,1.2); rbang(PR,S1,RR[0],t,FOOT,(78,1,.2),9); PU.blast(t,FOOT,(80,3,.2),18,1.8,.9); shock(RGB[1],t,FOOT,(76,-1,.5),34,.8); S2.burst(t,FOOT,(75,-1,.3),15,18,.6,40); lights((76,-4,10),2.2,1,**HEL); rim((92,10,26),(80,0,10),30000,(1,.18,.05))
HT['foot']=(FOOT,'black',4)
RO2=A('@hell',.60)
@sh(A('@hell',.52))
def hell2(t,u):   # and after it, everything that was ever thrown down
    field_(t,'fldh',hell=1.,shaft=0.,heat=(52,0,26,.8)); q=t-RO2; r=bump(q,0,.15,1.,1.4); tit(t,70-3*u,11,None,WE+.1,1.2,None,(t-HL0)*3.2,.8*r); bst(t,48-4*u,-1,None,WE-.15,1.05,None,'walk',1.1,.55,r); ranksD(t,66,'run',adv=10*u,rate=5.,lean=.2); fiends(t,22,(62,24,30),(30,30,12),sz=2.); formD(t,ss(u,.2,.7),56); shoot(FW_(29,-19-1.5*u,4.2),V((52,3,10.5)),20,hand=1.5+4.5*r); lights((44,-6,9),2.6,1,**HEL); d2('embers',n=36,col=(1,.34,.10),k=1.5); r>.1 and d2('lines',(48,-4,9),k=.5*r,col=(1,.30,.12))
VK0=S_('@vark'); VX0,VY0=76.,-3.
def vwalk(t): d=min(1,(t-VK0)/(S_('v1')+.25-VK0)); return VX0-8.5*(1-(1-d)**1.3),8.5*(1-(1-d)**1.3),d
def guards(t,x,y,walk=0.,skip=()): [i in skip or dem(i,t,walkp(walk*1.1+j,2.5) if walk else None,x+dx,y+dy,None,WE+.05*dy/4,wind=.7,dl=(0,-.2,1) if i!=0 else (.2,-.4,-.9)) for j,(i,dx,dy) in enumerate(((4,5.5,-6.5),(1,7,6.5),(3,11,10.5),(0,12,-11)))]
@sh(VK0)
def vark1(t,u):   # he does not hurry
    x,d,k=vwalk(t); field_(t,'fldh',hell=1.,shaft=0.,heat=(x,VY0,11,.9),sk=dict(fl=.2+flash13(t))); vk(t,walkp(d,3.3,.40,.22,.05) if k<1 else KSTAND,x,VY0,gz(x,VY0),WE,.7,wind=1.1,glow=2.2,crown=1.2,angry=.7,blink=0); vsword(t,(.1,-.25,-.95)); guards(t,x,VY0,d if k<1 else 0.); ranksD(t,98,'stand',n=(22,40,0)); abyssal(t,.9,2,.5); shoot(FW_(x-14.,VY0-7.5+1.5*u,2.6),V((x,VY0,8.2)),22,hand=1.1); lights((x-2,VY0,8.5),1.5,1,(1,.66,.48),(1,.18,.06),2.6); rim((x+10,VY0+8,20),(x,VY0,8),22000,(1,.18,.05)); d2('embers',n=36,col=(1,.34,.10),k=1.6)
    for i in range(1,4): tf=VK0+i*3.3/8.5*(S_('v1')+.25-VK0)*.92; PR.blast(t,tf,FW_(x-1.5,VY0,.1),5,.45,.6) if tf<t<tf+.9 else None; 0<t-tf<.3 and d2('warp',(x,VY0,1),kind='ring',r=12*(t-tf)/.3,k=.5)
VKX=VX0-8.5
def vst(t,v=None,sayl=None,**f): w=f.pop('w',.9); pose_=KSTAND if v is None else v; vk(t,pose_,VKX,VY0,gz(VKX,VY0),WE,f.pop('am',.7),wind=w,glow=f.pop('glow',1.9),crown=1.1,**{**dict(angry=.55,blink=0),**f}); sayl and say(VK,t,sayl,lit=1,amp=.95,**{**dict(angry=.55,blink=0),**f}); vsword(t,(.1,-.25,-.95))
@sh(S_('v1')-.22)
def v1(t,u):   # so
    field_(t,'fldh',hell=1.,shaft=0.); guards(t,VKX,VY0,0.,(1,)); ranksD(t,98,'stand',n=(22,40,0)); vst(t,B(t=(-.05,0,-.05),h=(-.20,0,-.10),l=(.15,.45,0),r=(.22,.45,0),el=.4,er=.5,a=(.10,.14),b=(-.10,.14)),'v1',smile=.45,angry=.4); cu(VK,u,-.42,-.24,5.2,36,-.45,4.3,hand=.8); lights(head(VK),1.05,1,(1,.72,.50),(1,.20,.08),2.4); alight(0,head(VK)+V((-14,-6,10)),4200,(1,.76,.40)); eyes(VK,(1,.14,.04),.45); d2('embers',n=26,col=(1,.36,.12),k=1.2)
NX0=S_('@nyx'); NXP=(VKX+1.5,-14.5)
@sh(NX0-.05)
def nyx1(t,u):   # a door that was not there
    q=t-NX0; k=ez(0,.45,q)*(1-.0*q); field_(t,'fldh',hell=.8,shaft=0.); ranksD(t,98,'stand',n=(22,40,0)); vst(t,B(t=(-.02,0,.25),h=(0,0,.45),l=(.15,.45,0),r=(.22,.45,0),el=.4,er=.5,a=(.10,.14),b=(-.10,.14))); d=3.6*ss(q,.35,1.7); x=NXP[0]+2.2-d; gk=ss(q,.25,.5); nyx(t,walkp(d,2.2,.34,.16,.0) if q<1.7 else None,x,NXP[1],None,WE,.25+.6*ss(q,.5,1.5),gk,1.,gk,smile=.25); gk<.02 and setattr(NXW.o,'hide_render',True); q<.3 and [setattr(o,'hide_render',True) for o in NX.children]; vio(t,V((NXP[0]+2.7,NXP[1],gz(*NXP)+5.2)),7.,k); VSL[0].set(t,FW_(*NXP,.3),6.5*k,t*.6,1.4,.9*k,flat=True); hit(t,NX0+.05,(NXP[0]+2,NXP[1],5.2),NYC,6,.9,(.9,.8,1)); shock(RGV,t,NX0+.05,(NXP[0]+2,NXP[1],.5),20,.7); nightribbons_v(t,(NXP[0]+2.6,NXP[1],0),k); shoot(FW_(VKX-17,-20+2*u,2.6),V((VKX,-10,6.4)),23,hand=1.+2*bump(q,0,.04,.2,.5)); lights((x-1,NXP[1],6),1.3,1,**VIL_); d2('embers',n=18,col=(.62,.22,1),k=1.3)
def nightribbons_v(t,c,k=1.,r=4.4,h=11.,n=6): q=np.linspace(0,1,30); RVT.set([np.stack([c[0]+np.cos(j*2*pi/n+q*5-t*2.2)*r*(1.1-.4*q)*.5,c[1]+np.sin(j*2*pi/n+q*5-t*2.2)*r*(1.1-.4*q),c[2]+q*h],1) for j in range(n)],np.stack([.30*k*np.sin(pi*q)**.7]*n),t=t)
@sh(S_('x1')-.16)
def x1(t,u):   # she says it to him, and to nobody
    field_(t,'fldh',hell=.8,shaft=0.); ranksD(t,98,'stand',n=(22,0,0)); vst(t); nyx(t,B(t=(-.02,0,.05),h=(.02,0,.22*sin(u*2.4)),l=(.25,.42,0),r=(.55,.35,0),el=.55,er=1.25,a=(.12,.05),b=(-.14,.07)),NXP[0]-1.4,NXP[1],None,WE,.85,.9,sayl='x1',smile=.22,angry=.15); cu(NX,u,-.34,-.16,5.0,40,-.42,4.45,hand=.6); lights(head(NX),.95,1,**VIL_); d2('embers',n=20,col=(.62,.22,1),k=1.1)
@sh(S_('v2')-.18)
def v2(t,u):   # what they buried
    k=ss(t,S_('v2')+1.3,S_('v2')+2.); field_(t,'fldh',hell=1.,shaft=0.,heat=(VKX,VY0,14*k+.1,1.1*k)); guards(t,VKX,VY0,0.,(0,)); vst(t,track(t-S_('v2'),[(-1,KSTAND),(1.2,KSTAND),(1.9,B(t=(.10,0,-.12),h=(.06,0,.05),l=(.35,.75,0),r=(.30,.60,0),el=.8,er=.6,a=(.22,.16),b=(-.16,.16),ka=.2,z=-.06)),(9,'guard')]),'v2',angry=.6+.35*k,glow=1.9+1.1*k); abyssal(t,.9*k,2,.5); cu(VK,u,.34,.16,4.9,36,-.30,4.35,hand=.8+1.6*k); lights(head(VK),.95,-1,(1,.66,.46),(1,.18,.06),2.6); eyes(VK,(1,.14,.04),.45+.5*k); d2('embers',n=32,col=(1,.34,.10),k=1.5)
FA0=S_('@face')
@sh(FA0)
def face1(t,u):   # between them lies a country of farmers
    field_(t,'fld',shaft=.9); ranksH(t); ranksD(t); formH(t,1.); formD(t,1.); tit(t,60,16,None,WE,1.2); bst(t,46,-22,None,WE,1.05); fiends(t,24); FLH.set(t,np.stack([-60+90*(HOSTU[:200,0]-.5),60+80*(HOSTU[:200,1]-.5),40+50*HOSTU[:200,2]],1),(1,-.2,0),1.8,6.,.3); e=soft(u); shoot(V((-26,-88,34)).lerp(V((16,-78,20)),e),V((2,14,27)),19,hand=1.); wavesE(t,-24,1,4,.6); wavesE(t,24,-1,4,.6,True); lights((0,-10,10),.6,1)
@sh(A('@face',.40))
def face2(t,u):   # the ones who never doubted
    field_(t,'fldg',shaft=.9); ranksH(t,-33,n=(26,60,0)); [cel(i,t,None,-26.5,-13+j*5.6,None,EA-.1,.55,dl=((0,-.5,.85),(0,-.25,1),(0,-1,0),(0,-.4,.5),(0,-.5,.85))[i]) for j,i in enumerate((1,0,2,3))]; y=lerp(-14.5,2.2,soft(u)); shoot(FW_(-15.5,y-3.,4.0),V((-27,y+1.6,6.0)),31,hand=.9); lights((-26,y+1,6.4),1.05,-1,**HGL); d2('petals',n=10,col=(1,.84,.50),k=.7)
@sh(A('@face',.68))
def face3(t,u):   # the ones who never forgot
    q=t-A('@face',.68); field_(t,'fldh',shaft=0.,hell=1.); ranksD(t,36,n=(33,60,30)); tit(t,50,14,None,WE,1.2,None,0.,.5*bump(u,.4,.55,.8,1.)); [dem(i,t,None,27,-14+j*6.4,None,WE+.1,dl=(0,-.35,.9)) for j,i in enumerate((2,0,1,4))]; y=lerp(6.5,-9.5,soft(u)); shoot(FW_(14.5,y-3.,3.2),V((28,y+1.4,6.8)),29,hand=1.3); whip_(q,.24,-900); lights((26,y+1,7),1.35,1,**HEL); d2('embers',n=30,col=(1,.34,.10),k=1.4)
# ================================================================ 3. the first clash
RA0=S_('@raise'); RSW=B(t=(-.12,0,.1),h=(-.16,0,0),l=(.35,.65,0),r=(2.95,.18,0),el=.7,er=.10,a=(.34,.12),b=(-.30,.14),ka=.35,kb=.15,z=-.05)
@sh(RA0)
def raise1(t,u):   # one sword, and everybody's breath
    q=t-RA0; k=ss(q,.15,.6); field_(t,'fldg',shaft=1.2); ranksH(t,-34,arm=1.1+1.5*k); p=cel(4,t,track(q,[(0,CGU[0]),(.15,CGU[0]),(.5,RSW,'x'),(9,RSW)]),-22,-3,None,EA-.35,.7+.35*k,.25*k,dl=(0,-1,.12) if k<.1 else (0,-.15,-1) if 0 else (0,-1,.0),wd=None if k<.3 else (.0,-.12,1),sayl='c1',angry=.9,amp=1.1); tp=p[2]; d2('flare',tp,r=5*k+5*bump(t,S_('c1'),S_('c1')+.1,S_('c1')+.3,S_('c1')+.8),k=.95*k,col=(1,.84,.46)); d2('rays',tp,r=26*k,k=.55*k,col=(1,.86,.55)); shoot(FW_(-14.5,-9.5+1.*u,1.5),V((-22.3,-3,7.4+1.4*k)),25,hand=1.+1.5*k); lights(head(HS[4]),1.25,-1,**HGL); MSP_burst(t,RA0+.5,tuple(tp),9); shock(RGB[2],t,S_('c1')+.05,FW_(-22,-3,5),26,.7,(pi/2,0,.5))
HD0=S_('@hand'); HUP=B(t=(-.10,0,.15),h=(-.10,0,0),l=(.30,.60,0),r=(2.55,.35,0),el=.6,er=.30,a=(.28,.16),b=(-.26,.16),ka=.25,kb=.1,z=-.04); HDN=B(t=(.20,0,-.20),h=(.04,0,.1),l=(.35,.75,0),r=(1.55,.10,0),el=.6,er=.05,a=(.40,.16),b=(-.34,.16),ka=.4,kb=.2,z=-.10)
@sh(HD0-.05)
def hand1(t,u):   # and the other answer
    q=t-HD0; e0=E_('v3'); field_(t,'fldh',hell=1.,shaft=0.,heat=(44,-3,20*ss(t,S_('v3'),S_('v3')+.8)+.1,1.4*ss(t,S_('v3'),S_('v3')+.4))); ranksD(t,52,lean=.15+.1*sin(t*9)); tit(t,70,14,None,WE,1.2,None,0.,.8*bump(t,S_('v3')+1.6,S_('v3')+1.9,e0+.2,e0+.5)); vk(t,track(q,[(0,KSTAND),(.10,KSTAND),(.55,HUP,'x'),(e0-HD0-.55,HUP),(e0-HD0-.30,HDN,'x'),(99,HDN)]),42,-3,gz(42,-3),WE,.7,wind=1.2,glow=2.6,crown=1.3,angry=1.,blink=0); say(VK,t,'v3',lit=1,angry=1.,amp=1.25,blink=0); abyssal(t,1.,3,.55); f=fist(VK,'R'); d2('glow',f,r=7,k=.6,col=(1,.16,.05)); gatherr(t,f,ss(q,.3,.7)); e=soft(u); shoot(V((24.5,-6.8,1.6)).lerp(V((28.,-5.6,2.2)),e)+V((0,0,gz(26,-6))),V((42,-2.4,9.2)),22,hand=1.2+3.5*bump(t,S_('v3')+.1,S_('v3')+.3,e0-.3,e0)); lights(head(VK),1.05,1,(1,.66,.46),(1,.18,.06),2.6); eyes(VK,(1,.14,.04),.7); d2('embers',n=40,col=(1,.34,.10),k=1.8); d2('warp',head(VK),kind='ring',r=30*((t*1.7)%1),k=.8*(1-(t*1.7)%1)*ss(t,S_('v3'),S_('v3')+.2)); HRD[3].set(t,f+V((3,0,0)),4.6*ss(q,.3,.8),t*.9,1.5,.9*ss(q,.3,.6),face=EA)
def gatherr(t,p,k): [d2('bolt',p,V(p)+V((cos(a)*5*k,sin(a)*2,sin(a)*5*k)),w=.12*k,col=(1,.16,.05),seed=i+int(t*20)*3,j=.24) for i,a in enumerate([(int(t*20)*2.3+j*1.05)%6.28 for j in range(6)])]; 
CG0=S_('@charge'); ME0=A('@meet',.30)
ADV=lambda t:30*ei(CG0-.1,ME0,t,1.55)
def rundust(t,x,k=1.): i=np.arange(26); f=(t*1.6+i*.37)%1; PU.set([(x-np.sign(x)*-1*6*f_-9*sin(j*1.7)*np.sign(x)*-.3,-3+28*((j*.618)%1)*2-28,.4+2.6*f_) for j,f_ in zip(i,f)],[(.9+1.6*f_)*k for f_ in f],[.35+.6*f_ for f_ in f])
@sh(CG0)
def charge1(t,u):   # nobody has ever heard this sound twice
    a=ADV(t)*.8+10; field_(t,'fld',shaft=.7,heat=(40-a,-3,24,.9)); Q=ranksH(t,-34,'run',adv=a,lean=.38); ranksD(t,34,'run',adv=a,lean=.34); wingtrails(t,Q[:30],(1,0,0),18,.20); fiends(t,24,(40-a,14,26),(26,26,9),sp=26); tit(t,58-a*.6,18,None,WE,1.2,None,t*6.); rundust(t,-36+a); P2.set([(36-a+5*sin(i*2.1),-30+54*((i*.618)%1),.5+2*((t*1.7+i*.3)%1)) for i in range(26)],[1.2+1.2*((t*1.7+i*.3)%1) for i in range(26)],[.35+.6*((t*1.7+i*.3)%1) for i in range(26)]); e=soft(u); shoot(V((-3,-46,11)).lerp(V((1,-35,5.2)),e),V((0,10,14)),19,hand=2.2); d2('lines',(0,0,8),k=.30*u,col=(1,.90,.72)); lights((0,-10,10),.6,1)
@sh(A('@charge',.42))
def charge2(t,u):   # with the spears
    q=t-A('@charge',.42); a=ADV(t); x0=-26+a; field_(t,'fldg',shaft=.6); ranksH(t,-37,'run',adv=a,lean=.38,n=(0,96,96)); ps=[]
    for i,dx,y,z in((1,0,-8,3.2),(0,-5.5,-2.5,5.0),(4,-3,3.5,2.4)): zz=gz(x0+dx,y)+z+.5*sin(t*4+i); cel(i,t,B(t=(-.05,0,.15),h=(.45,0,-.1),l=(.2,.5,0),r=(1.45,.20,0),el=.6,er=.3,a=(-.15,.1),b=(-.35,.1),ka=.5,kb=.9),x0+dx,y,zz,EA,1.,.15,9.,pitch=.95,wd=(1,0,-.04),angry=1.,open=.5); ps.append((x0+dx-3,y,zz+3))
    wingtrails(t,ps+[(p_[0],p_[1]+.7,p_[2]+.7) for p_ in ps],(1,0,0),26,.34,1.,RG); shoot(V((x0+9.5-2*u,-22,2.4)),V((x0+.5,-2,6.0)),25,hand=3.); whip_(q,.18,900); d2('speed',k=.55,col=(1,.93,.78)); rundust(t,x0-3,1.3); lights((x0+1,-6,6),1.3,1,**HGL); d2('blur',k=.35,dx=260,dy=0)
@sh(A('@charge',.74))
def charge3(t,u):   # with the claws
    q=t-A('@charge',.74); a=ADV(t); x0=27-a; field_(t,'fldh',shaft=0.,hell=1.,heat=(x0,-3,18,1.2)); ranksD(t,38,'run',adv=a,lean=.36,n=(33,60,50)); [dem(i,t,walkp(t*19+j*1.3,2.6,.72,.6,.35),x0+dx,y,None,WE,wd=(-1,0,.35) if i else (-.6,0,.8),angry=1.,open=.8,wind=1.6) for j,(i,dx,y) in enumerate(((0,1,-3),(1,4,4),(2,-1,-10)))]; shoot(FW_(x0-9.5,-19,1.5),V((x0+1,-2.5,6.2)),24,hand=3.5); whip_(q,.18,-900); d2('speed',k=.55,col=(1,.62,.46)); d2('embers',n=36,col=(1,.34,.10),k=2.); P2.set([(x0+5*sin(i*2.1),-12+20*((i*.618)%1),.5+2*((t*1.7+i*.3)%1)) for i in range(26)],[1.+1.2*((t*1.7+i*.3)%1) for i in range(26)],[.35+.6*((t*1.7+i*.3)%1) for i in range(26)]); lights((x0-1,-5,7),1.6,1,**HEL)
MT0=S_('@meet')
@sh(MT0)
def meet1(t,u):   # the line where they touch
    tt=sl(t,ME0,.45,.10); q=tt-ME0; a=ADV(min(tt,ME0)); field_(t,'fld',shaft=.5,heat=(0,-3,34*ez(0,.5,q)+.1,1.5*(q>0)),gold=.5); f=q>0
    if not f: ranksH(t,-34,'run',adv=a+2.2,lean=.38); ranksD(t,34,'run',adv=a+2.2,lean=.34)
    else: melee(tt,(0,-3),(16+6*q,24))
    clash13(t,ME0,(0,4,5),.30,.55,1.0); x=-3.4 if f else -3.4-9*max(0,-q)/.5; cel(0,tt,track(tt-ME0,[(-9,'windl'),(-.10,'windl'),(.03,'punch','x'),(9,'punch')]) if 1 else None,x,-9,None,EA,1.,.1,pitch=.25,wd=(.72,-.1,.70),angry=1.,open=.6); dem(0,tt,track(tt-ME0,[(-9,'wind'),(-.10,'wind'),(.03,'punch','x'),(9,'punch')]),-x+.9,-9,None,WE,pitch=.22,wd=(-.72,-.1,.70),angry=1.,open=.9); H_=(0,-9.6,7.4); duelhit(t,ME0,H_,5.5,.75,.8); shock(RGB[3],t,ME0,(0,-9.6,.5),44,.9); e=soft(u); sdv=1.2*ss(t,ME0,ME0+.45); shoot(V((-.5+sdv*2,-27+sdv*3,3.4)),V((0,-7,6.9)),25,hand=1.5+7*bump(t-ME0,0,.03,.2,.6)); lights((0,-11,7),.8,1); d2("lines",H_,k=.9*bump(t-ME0,-.1,0,.35,.6),col=(1,.90,.70)); d2('speed',k=.4*(1-ss(u,0,.3)))
HT['meet']=(ME0,'clash',9)
SP0=S_('@spears'); SPH_=A('@spears',.30); SPC=V((0,2,17))
@sh(SP0)
def spears1(t,u):   # one falls out of the light, one climbs out of the dark
    tt=sl(t,SPH_,.35,.12); q=tt-SPH_; field_(t,'fld',shaft=.8); melee(t,(0,8),(30,22),seed=3); clashes(t,(0,8),(28,20),8); k=ei(SP0-.05,SPH_,tt,1.5) if q<0 else 1.+min(1.2,q*1.1); a=SPC+V((-13,-2,15))*(1-k)+V((-2.6,0,1.5)); b=SPC+V((12,1,-14))*(1-k)+V((2.8,0,-5.6)); da=V((.66,.05,-.74)); cel(1,tt,B(t=(.10,0,.2),h=(.1,0,0),l=(.9,.3,0),r=(1.5,.1,0),el=.5,er=.15,a=(-.1,.1),b=(-.5,.1),ka=.6,kb=.8),a.x,a.y,a.z-3.5,EA,1.,.35,9.,pitch=1.15,wd=tuple(da),angry=1.,open=.6); dem(1,tt,track(q,[(-9,'up'),(-.06,'up'),(.04,'smash','x'),(9,'hurt')]),b.x,b.y,b.z-.5,WE,pitch=-.25,wd=(-.70,0,.72),angry=1.,open=1.); duelhit(t,SPH_,tuple(SPC),7,1.3,.8); wingtrails(t,[tuple(a+V((0,0,i*.8)) ) for i in range(4)],tuple(da),30,.34,1-ss(q,.1,.5),RG); e=soft(u); shoot(V((4-3*e,-20+1*e,11.5)),V((.2,2,16.6)),25,roll=.14-.10*u,hand=1.5+6*bump(t-SPH_,0,.03,.2,.5)); lights(tuple(SPC),1.5,1); d2('lines',tuple(SPC),k=.8*bump(t-SPH_,-.1,0,.3,.5)); d2('speed',k=.5*(1-ss(u,.2,.35)))
HT['spears']=(SPH_,'black',5)
DU0=A('@spears',.56); DUH=[DU0+.20,DU0+.46,DU0+.74]
@sh(DU0)
def duel(t,u):   # steel that burns against claws that do not reflect
    q=t-DU0; whip_(q,.14,-800); field_(t,'fld',shaft=.4); melee(t,(2,8),(26,18),seed=5); clashes(t,(2,9),(24,16),7); j=sum(t>h for h in DUH); v=track(t,[(DU0,'wind'),(DUH[0]-.05,'wind'),(DUH[0]+.03,'hook','x'),(DUH[1]-.10,'windl'),(DUH[1]+.03,'upper','x'),(DUH[2]-.12,'wind'),(DUH[2]+.03,'punch','x'),(99,'punch')]); w=track(t,[(DU0,'guard'),(DUH[0]+.02,'block','x'),(DUH[1]-.08,'duck'),(DUH[1]+.02,'blockup','x'),(DUH[2]+.02,'hurt','x'),(99,'hurt')]); dx=1.6*ez(DUH[2],DUH[2]+.4,t); cel(0,t,v,-3.3+.5*j,-7,None,EA-.15,.9,.1,wd=((.6,-.5,.5),(.7,-.3,.6),(.4,-.2,1.),(1,-.2,.05))[j],angry=1.,open=.5); dem(2,t,w,3.0+.5*j+dx,-7,gz(3,-7)+.8*bump(t,DUH[2],DUH[2]+.1,DUH[2]+.2,DUH[2]+.4),WE+.1,angry=1.,open=.8)
    for i,h in enumerate(DUH): p=(.3+.5*i,-8.2,(5.4,6.6,5.2)[i]); duelhit(t,h,p,(3.6,3.6,6)[i],(.8,.8,1.2)[i],.3,i); cutline(t,h,p,((1,0,.55),(.3,0,1),(1,0,-.2))[i],8); SR[i].set(t,(-2.4+.5*i,-7.4,5.4),(1,0,0),((0,0,1),(0,.3,1),(0,1,.1))[i],5.4,(-1.1,-1.2,-1.)[i],(1.,1.3,1.1)[i],.38,1-ss(t,h+.06,h+.26)) if h-.03<t<h+.26 else None
    a=-.30+.75*soft(u); shoot(V((.6+sin(a)*16,-7-cos(a)*16,3.4)),V((.8,-7,5.3)),27,roll=.06*sin(t*5),hand=2.2+4*max(bump(t-h,0,.02,.1,.3) for h in DUH)); lights((0,-8,6.4),1.25,1)
GA0=S_('@giant'); GHT=A('@giant',.44); GPT=(-7.,-4.)
def gswing(t): return track(t-GHT,[(-9,np.array([-2.7,-.25,-.20,.35])),(-.42,np.array([-2.95,-.25,-.35,.45])),(-.02,np.array([-.95,-.05,.42,-.30]),'x'),(9,np.array([-.85,-.05,.46,-.30]))])
@sh(GA0)
def giant1(t,u):   # his shadow arrives first
    g=gswing(t); q=t-GHT; field_(t,'fldh',shaft=.2,hell=1.); tit(t,20,3,None,WE+.05,1.25,dict(auR=(g[0],g[1],0),chest=(g[2],0,-g[3]),hip=(0,0,-g[3]*.5),luL=(-.45,0,0),llL=(.35,0,0),luR=(.30,0,0)),0.,.8*(1-ss(q,-.3,0))); u_=_rg(60,77); CH['spear'].set(t,np.stack([-10+16*(u_[:,0]-.5),-3+30*(u_[:,1]-.5),0*u_[:,0]],1)+[0,0,0],EA,1.25,'stand' if q<-.4 else 'run',-.1,arm=1.8); CH['shield'].set(t,np.stack([-4-2*u_[:24,0],-18+30*u_[:24,1],0*u_[:24,0]],1),EA,1.3,'stand',-.15,arm=2.2); shoot(FW_(-21,-15,10.5),V((17,2,lerp(18.5,13.5,ss(u,.3,1.)))),28,hand=1.5+2.*u); lights((14,-6,18),3.4,1,**HEL); d2('glow',TI.at('alR',(-5.9,-12.8,7.4)),r=12,k=.45,col=(1,.22,.06)); d2('speed',k=.5*ss(q,-.25,0)); d2('embers',n=34,col=(1,.34,.10),k=1.6)
@sh(GHT-.10)
def giant2(t,u):   # the road that the grandfathers built
    tt=sl(t,GHT,.30,.12); q=tt-GHT; g=gswing(tt); field_(t,'fld',shaft=.3,hell=1.,heat=(*GPT,30*ez(0,.4,q)+.1,1.7*(q>0))); tip=tit(tt,20,3,None,WE+.05,1.25,dict(auR=(g[0],g[1],0),chest=(g[2],0,-g[3]),hip=(0,0,-g[3]*.5),luL=(-.45,0,0),llL=(.35,0,0),luR=(.30,0,0))); P_=FW_(*GPT,.3)
    u_=_rg(40,78); a=u_[:,0]*6.28; R_=5+5*u_[:,1]; e=max(0,q); CH['spear'].set(tt,np.stack([GPT[0]+np.cos(a)*(R_+16*e*(.5+u_[:,2])),GPT[1]+np.sin(a)*(R_+14*e*(.5+u_[:,2])),np.maximum(0,(13+8*u_[:,3])*e-15*e*e)+gz(*GPT)],1),a,1.25,'fly' if q>0 else 'stand',-.7*(q>0),arm=2.4); cel(2,tt,track(q,[(-9,'block'),(0,'block'),(.06,'blockup','x'),(9,'blockup')]),-17-3.5*ez(0,.4,q),-11,None,EA-.2,.9,.3*(q>0),angry=.9,wide=.5,open=.5); rbang(PR,S1,RR[0],t,GHT,tuple(P_),17); hit(t,GHT,tuple(P_+V((0,0,1.5))),(1,.30,.08),17,1.9,(1,.9,.7)); [shock(RGB[i],t,GHT+.07*i,tuple(P_+V((0,0,.5))),40+14*i,.9) for i in range(3)]; slabs(t,GHT,tuple(P_),(3,17),5.,54,1.); S2.burst(t,GHT,tuple(P_),24,17,1.1,70); SG.burst(t,GHT,tuple(P_),20,15,.4,60); PU.blast(t,GHT,tuple(P_),34,2.,1.6,None,1.3); PB.blast(t,GHT,tuple(P_),22,1.2,1.6); shoot(FW_(-27,-17,2.0),V((-5,-2,7.0)),20,hand=1.5+10*bump(t-GHT,0,.03,.3,.9),roll=.05); lights((-16,-10,7),1.3,-1,**HEL); d2('lines',tuple(P_),k=.9*bump(t-GHT,-.05,0,.3,.6),col=(1,.72,.44)); floorbolts(t,GPT,18,7,1.*(q>0),(1,.24,.06))
HT['giant']=(GHT,'fire',7)
SH0=S_('@shield'); SHH=A('@shield',.56); SHC=(-12.,-3.)
def wall13(t,k,brk=0.): a=(k); c=FW_(*SHC); DSH.set(t,(c.x,c.y,c.z-.3),13.5*a+.01,.55*min(1,a*1.3)*(1-.6*brk)); [h.set(t,(c.x,c.y,c.z+.5),EA+(i-1)*.62,13.8,a,(.1*sin(i*3),.75),SHH if t>SHH-.05 else -9.,0.,.9) for i,h in enumerate(HXA[:3])]; RKS13[3].set(t,(c.x,c.y,c.z+.35),14*a,t*.4,1.5,.9*min(1,a),flat=True); d2('glow',(c.x+6,c.y,6),r=15*a,k=.22*a,col=(1,.78,.38))
def wardens(t,k,jolt=0.): n=18; i=np.arange(n); a=EA+(i/(n-1)-.5)*2.5; CH['shield'].set(t,np.stack([SHC[0]+np.sin(a)*10-1.2*jolt,SHC[1]-np.cos(a)*10,0*a],1),a,1.32,'stand',.18-.3*jolt,arm=1.3); cel(2,t,B(t=(.20,0,.2),h=(-.05,0,-.1),l=(1.45,.05,0),r=(.9,.3,0),el=.15,er=.9,a=(.6,.12),b=(-.45,.14),ka=.6,kb=.3,z=-.16),SHC[0]+7.5-.9*jolt,SHC[1]-5,None,EA-.1,.9,.1,angry=1.,open=.5*jolt); cel(4,t,RSW,SHC[0]-1,SHC[1]-1,None,EA-.2,.9,.2,wd=(.3,0,1),angry=.9,open=.4)
@sh(SH0)
def shield1(t,u):   # shoulder to shoulder
    q=t-SH0; k=ez(.10,.55,q); field_(t,'fldg',shaft=.6); wardens(t,k); wall13(t,k); x=lerp(54,18,ei(SH0,SHH,t,1.1)); bst(t,x,-3,None,WE,1.1,None,'run',2.3,1.1,.6); melee(t,(0,24),(40,10),.6,seed=9,air=False); shoot(FW_(-30+1.5*u,-13,4.4),V((6,-3,7.6)),21,hand=1.6+2*u); whip_(q,.16,700); lights((-10,-6,7),1.1,-1,**HGL); lk=ss(q,.1,.2)*(1-ss(q,.5,.8)); d2('rays',FW_(*SHC,6),r=34,k=.7*lk,col=(1,.84,.50)); PU.set([(x+6*sin(i*2.1)+5,-3+6*cos(i*1.7),.5+2.5*((t*1.9+i*.3)%1)) for i in range(26)],[1.3+1.5*((t*1.9+i*.3)%1) for i in range(26)],[.3+.65*((t*1.9+i*.3)%1) for i in range(26)])
@sh(A('@shield',.44))
def shield2(t,u):   # thirty tons at a gallop
    tt=sl(t,SHH,.40,.10); q=tt-SHH; x=12.5+(SHH-tt)*26 if q<0 else 12.5+7*ez(0,.5,q); field_(t,'fldg',shaft=.5,heat=(3,-3,24*ez(0,.4,q)+.1,1.2*(q>0)),gold=1.); j=bump(q,0,.05,.3,.7); wardens(tt,1.,j); wall13(t,1.); g,up=gait(tt,2.3,1.1); bst(tt,x,-3,gz(x,-3)+(3.*bump(q,0,.15,.3,.6)),WE,1.1,None if q<0 else dict(neck=(.45,0,.2),head=(.3,0,.3),jaw=(.8,0,0),chest=(-.35,0,.1),fuL=(-.8,0,0),fuR=(-.5,0,0),huL=(.3,0,0)),'run' if q<0 else 'idle',2.3,1.1,0.,1.4,pitch=-.28*ez(0,.3,q)); H_=(2.6,-3.4,7.4); hit(t,SHH,H_,GLD,13,1.8,(1,1,1)); rhit(t,SHH,H_,8,1.); [shock(RGB[i],t,SHH+.05*i,H_,22+9*i,.7,(pi/2,0,pi/2+.1)) for i in range(3)]; shock(RGB[4],t,SHH+.04,(0,-3,.5),46,.9); SG.burst(t,SHH,H_,18,13,.34,90); S1.burst(t,SHH,(3,-3,.3),17,18,.7,60); MSP_burst(t,SHH,H_,26); PU.blast(t,SHH,(3,-3,.2),28,1.8,1.3); e=soft(u); shoot(FW_(1-2*e,-35+2.5*e,4.6),V((.6,-3,7.2)),23,hand=1.5+9*bump(t-SHH,0,.03,.25,.8),roll=-.05); lights((0,-9,8),1.4,1); d2('lines',H_,k=1.*bump(t-SHH,-.05,0,.4,.7),col=(1,.88,.60)); 0<=q<.6 and [d2('bolt',H_,V(H_)+V((cos(a)*14-3,-2,sin(a)*12)),w=.25*(1-q/.6),col=((1,.80,.36),(1,.20,.07))[i%2],seed=i+int(t*18)*3,j=.2) for i,a in enumerate([(int(t*18)*1.9+j_*.9)%6.28 for j_ in range(7)])]
HT['shield']=(SHH,'clash',9)
AR0=S_('@archers'); ARL=A('@archers',.42); BOW=B(t=(-.14,0,-.55),h=(-.18,0,.5),l=(1.95,.10,0),r=(1.75,.45,0),el=.05,er=1.9,a=(.35,.12),b=(-.35,.14),ka=.3,kb=.1)
@sh(AR0)
def archers(t,u):   # an answer for everything that flies
    q=t-ARL; field_(t,'fldg',shaft=.7); d=V((.62,.42,.66)).normalized(); y=math.atan2(d.x,-d.y); cel(3,t,track(q,[(-9,BOW),(-.02,BOW),(.05,B(t=(-.14,0,-.55),h=(-.18,0,.5),l=(1.95,.10,0),r=(1.2,1.1,0),el=.05,er=.9,a=(.35,.12),b=(-.35,.14)),'x'),(9,BOW)]),-16,-12,None,y,.55,.1,wd=(-d.x*.66,-d.y*.66,.75),angry=.8); n=30; i=np.arange(n); CH['spear'].set(t,np.stack([-26+(i%10)*3.1,-4+5*(i//10),0*i],1),y,1.25,'stand',-.12,arm=2.2); p=head(HS[3]); s=p+d*3.0-V((0,0,.5)); k=ss(q,-.7,-.05)*(q<0); k>0 and (chargeg(t,s,k),d2('trail',tuple(s+d*4),tuple(s-d*2),w=.25*k,col=(1,.84,.46),k=1.))
    F=fiends(t,22,(26,44,40),(26,16,12),sz=2.3,sp=12)
    if q>=0:
        r=random.Random(5); P_=[];D_=[]
        for j in range(16): a=s if j==0 else V((-26+(j%10)*3.1,-4+5*(j//8),6)); tg=V(F[j][:3]); dl=.02*j; f=(q-dl)/.50; v=(tg-a); f>=0 and (f<1 and (P_.append(tuple(a+v*f)),D_.append(tuple(v))) or (f>=1 and j<9 and (d2('burst',tuple(tg),q=min(.99,(f-1)*1.1),r=8,col=(1,.74,.30)) if f<1.9 else 0,d2('flare',tuple(tg),r=9*max(0,1-(f-1)*1.5),k=.9*max(0,1-(f-1)*1.5),col=(1,.72,.30)))))
        P_ and volley(t,P_,D_,1.5); hit(t,ARL,tuple(s),GLD,5,1.); shock(RGB[2],t,ARL,tuple(s),11,.5,d.to_track_quat('Z','Y').to_euler()); PB.blast(t,ARL+.5,F[1][:3],15,1.2,1.); PR.blast(t,ARL+.56,F[3][:3],14,1.2,1.)
    shoot(FW_(-7.5,-25+1.*u,1.8),V((-14,-8,8.2)).lerp(V((14,20,27)),ss(q,.06,.42)),22,hand=1.2+3*bump(q,0,.03,.15,.4)); lights(p,1.1,-1,**HGL)
def chargeg(t,p,k,r=1.): OG.set(t*4,p,(.2+.35*k)*r,min(1,k*2)); gather12(t,tuple(p),k,8*r,.05,2.4); d2('glow',p,r=5*r,k=.6*k,col=GLD); d2('flare',p,r=3.5*r*k,k=.8*k,col=(1,.84,.46))
BM0=S_('@beam'); BMH=A('@beam',.40); BMC=V((2,176,112))
def _bm(t,a,b,c0,c1,w,k): d=V(b)-V(a); r=d.to_track_quat('Z','Y').to_euler(); c0.set(t*2.2,a,((w*.5)*k+.01,)*2+(d.length,),.95*min(1,k),r); c1.set(t*1.4,a,(w*k+.01,)*2+(d.length,),.8*min(1,k),r)
@sh(BM0)
def beam1(t,u):   # both gates at once
    q=t-BMH; field_(t,'fld',shaft=.6,sk=dict(fl=.5+.6*flash13(t,.4))); pour(t); melee(t,(0,2),(40,26)); clashes(t,(0,2),(36,24),10); ca=ss(t,BM0,BM0+.45); ka=ez(BM0+.38,BM0+.95,t); pa=GP+V((6,-20,-6)); pb=DP+V((-6,-20,-4)); [(d2('glow',p_,r=50*ca,k=.7*ca,col=c_),d2('warp',p_,kind='pinch' if t<BM0+.4 else 'ring',r=60,k=.8*ca),d2('flare',p_,r=34*ca,k=.7*ca,col=c_)) for p_,c_ in((pa,(1,.82,.44)),(pb,(1,.15,.05)))]
    if ka>0: a=pa.lerp(BMC+V((-3,0,0)),ka); b=pb.lerp(BMC+V((3,0,0)),ka); f=1-ss(q,.25,.8); f>0 and (_bm(t,pa,a,BGM,BGO,9*f,1.),_bm(t,pb,b,BRM,BRO,10*f,1.)); q<0 and [d2('glow',p_,r=32,k=.8,col=c_) for p_,c_ in((a,(1,.82,.44)),(b,(1,.16,.05)))]; d2('trail',tuple(a),tuple(pa),w=5*f,col=(1,.80,.40),k=.6*f); d2('trail',tuple(b),tuple(pb),w=5*f,col=(1,.16,.05),k=.6*f)
    clash13(t,BMH,BMC,1.5,1.2,3.); e=soft(u); shoot(V((-2,-58,9)).lerp(V((2,-52,7)),e),V((2,120,78)),17,hand=1.5+8*bump(q,0,.04,.5,1.2)); d2('lines',tuple(BMC),k=.8*bump(q,-.05,.0,.4,.9),col=(1,.90,.66))
HT['beam']=(BMH,'fire',10)
@sh(A('@beam',.66))
def beam2(t,u):   # what comes down the hill after the light
    q=t-A('@beam',.66); field_(t,'blast','fld',ss(q,.1,1.),shaft=.3,sk=dict(fl=1.2*(1-u))); qq=ez(-.1,.9,q); clash13(t,BMH,BMC,1.5,.8,3.); u_=_rg(150,88); x=(u_[:,0]-.5)*70; y=-20+50*u_[:,1]; hitw=ss(q,.10,.4); CH['spear'].set(t,np.stack([-4-30*u_[:96,0],y[:96]-6*hitw,0*x[:96]],1),pi,1.25,'stand' if hitw<.3 else 'kneel',-.5*hitw,arm=2.3); CDM['spear'].set(t,np.stack([4+30*u_[:96,0],y[:96]-6*hitw,0*x[:96]],1),pi,1.35,'stand' if hitw<.3 else 'kneel',-.5*hitw,arm=2.3); cel(0,t,GSH,-5,-20-2.5*hitw,None,pi-.3,.8,.4,angry=.3,wide=.8); dem(1,t,GSH,6,-19-2.5*hitw,None,pi+.3,wind=2.,angry=.3,wide=.8); w=130*(1-qq)-40; RGB[5].set(t,(0,30,1),(160-90*(1-qq),)*2+(26,),.8*(1-ss(q,.5,1.1))); PU.set([(x_,w+10*sin(j),3+5*((j*.37)%1)) for j,x_ in enumerate(np.linspace(-46,46,30))],[6.]*30,[.35+.5*ss(q,.4,1.1)]*30); S1.burst(t,A('@beam',.66)+.15,(0,2,1),30,13,.6,80,0,1.,(0,-1,.25)); shoot(FW_(.5,-34-2*u,2.8),V((0,40,26)),19,hand=3+7*bump(q,.1,.2,.5,1.)); lights((0,-20,6),.9,1,(1,.84,.6),(1,.6,.3)); d2('speed',k=.5*bump(q,.05,.15,.5,.9)); d2('leaves',n=22,k=2.2); rim((0,40,60),(0,-18,5),40000,(1,.74,.40))
WR0=S_('@war')
@sh(WR0)
def war1(t,u):   # the mountains hear it
    field_(t,'fld',shaft=.7); melee(t,(0,-2),(44,30)); clashes(t,(0,-2),(40,28),12,z=(3,16)); booms(t,(0,0),(36,26),1.35); crossbeams(t,1.); ranksD(t,62,'run',n=(20,48,0)); tit(t,22,12,None,WE+.3*sin(t*1.3),1.2,dict(auR=(-1.8+1.5*sin(t*2.4),-.2,0),chest=(.2+.2*sin(t*2.4+.6),0,.4*sin(t*2.4)))); fiends(t,24,(10,30,34),(60,40,14),sp=14); i=np.arange(200); FLH.set(t,np.stack([-40+110*(HOSTU[:200,0]-.5)+20*np.sin(t*.9+i),50+90*(HOSTU[:200,1]-.5),30+50*HOSTU[:200,2]+6*np.sin(t*1.7+i)],1),np.stack([np.cos(t*.9+i),-.4+0*i,.2*np.sin(t+i)],1),1.9,8.,.5); e=soft(u); shoot(V((-38,-96,54)).lerp(V((-10,-82,38)),e),V((6,22,20)),19,hand=1.6+2*flash13(t,.8)); [PU.blast(t,WR0+.5+.5*j,(x_,y_,z_),34,2.4,-.2,None,2.2) if 0 else None for j,(x_,y_,z_) in enumerate(((-120,150,50),(60,170,60)))]; [P2.blast(t,WR0+.4,(-96,138,44),40,2.6,.2,26,2.4)]; S2.burst(t,WR0+.4,(-96,138,46),22,10,2.8,60)
@sh(A('@war',.24))
def war2(t,u):   # the man in front of you
    t0=A('@war',.24); q=t-t0; H_=[t0+.30,t0+.72,t0+1.16]; field_(t,'fld',shaft=.4); melee(t,(0,10),(28,20),seed=14); clashes(t,(0,10),(26,18),8); booms(t,(0,18),(26,12),1.1,seed=4); v=track(t,[(t0,'windl'),(H_[0]-.06,'windl'),(H_[0]+.03,'punch','x'),(H_[1]-.12,'guard'),(H_[1]+.02,'blockup','x'),(H_[2]-.14,'chamber'),(H_[2]+.03,'kick','x'),(99,'guard')]); w=track(t,[(t0,'guard'),(H_[0]+.03,'block','x'),(H_[1]-.12,'castup'),(H_[1]+.03,'smash','x'),(H_[2]+.03,'gut','x'),(H_[2]+.5,'back'),(99,'back')]); b=5.*ez(H_[2],H_[2]+.5,t); cel(4,t,v,-3.2,-8,None,EA-.1,.9,.1,wd=(.7,-.2,.5) if t<H_[1]-.1 else (-.3,-.2,1) if t<H_[2]-.1 else (.3,-.3,.9),angry=1.,open=.5); dem(4,t,w,3.2+b,-8,gz(3,-8)+1.3*sin(pi*min(1,b/5)),WE+.1,wd=(-.6,-.2,.8) if t<H_[1]-.06 else (-1,-.1,.3),angry=1.,open=.8,wind=1.)
    for i,h in enumerate(H_): p=(.2,-9,(6.2,8.2,5.)[i]); duelhit(t,h,p,(3.8,4.6,5)[i],(.6,.7,.7)[i],.8,i); cutline(t,h,p,((1,0,.3),(.8,0,-.7),(1,0,0))[i],9)
    PU.blast(t,H_[1],(0,-9,.2),14,1.1,1.); a=.55-.9*soft(u); shoot(V((sin(a)*18,-8-cos(a)*18,2.6)),V((.6,-8,6.1)),27,roll=-.05,hand=2+5*max(bump(t-h,0,.02,.12,.35) for h in H_)); whip_(q,.18,800); lights((0,-9,7),1.3,1)
HT['war2']=(A('@war',.24)+.72,'black',4)
@sh(A('@war',.46))
def war3(t,u):   # the sky over Eldoria
    t0=A('@war',.46); q=t-t0; field_(t,'fldg',shaft=.9,cl=True); pour(t,0,1,1); melee(t,(0,0),(44,30),.7); booms(t,(0,0),(36,26),1.5); crossbeams(t,1.2,seed=7); c=crv([(-52,-46,30),(-22,-16,37),(4,8,41),(22,46,47)],u*.92+.02); l=crv([(-52,-46,30),(-22,-16,37),(4,8,41),(22,46,47)],min(.999,u*.92+.20)); d=(l-c).normalized(); s=d.cross(V((0,0,1))).normalized(); yw_=math.atan2(d.x,-d.y); p=c+d*17+s*(2.5*sin(q*1.8))+V((0,0,-3.2+.8*sin(q*2.3))); f=c+d*(33-9*ss(u,.25,.55))-s*(5*cos(q*1.6))+V((0,0,1.5)); cel(1,t,B(t=(.05,0,.15),h=(.5,0,0),l=(.3,.4,0),r=(1.5,.2,0),el=.6,er=.3,a=(-.1,.1),b=(-.35,.1),ka=.5,kb=.9),p.x,p.y,p.z-3,yw_,1.,.2,8.,pitch=1.05,roll=.5*sin(q*1.8+.5),wd=tuple(d+V((0,0,.1))),angry=1.); n=10; i=np.arange(n); Q=np.stack([c.x+d.x*(24+9*(i%5))+s.x*(-16+32*(i%2))+3*np.sin(t+i),c.y+d.y*(24+9*(i%5))+s.y*(-16+32*(i%2)),c.z+6*np.sin(i*2.1)+2],1); CH['sword'].set(t,Q,yw_,1.4,'fly',.9,arm=1.5); wingtrails(t,[tuple(p)]+[tuple(x) for x in Q],tuple(d),22,.24); HF=t0+.55*(E_('@war')-WR0)*.28; kf=ss(t,HF,HF+.1); FI.set(t,[(f.x+6*kf,f.y,f.z-14*max(0,t-HF)**1.4,yw_+pi+.3,2.9*(1-.0*kf),.1+1.2*kf,.5*sin(t*3)+3*kf)]+[(c.x+d.x*(40+12*j)+s.x*14*sin(j*2.+t),c.y+d.y*(40+12*j)+s.y*14*sin(j*2.+t),c.z+8*cos(j*1.7),yw_+pi+.5*sin(t+j),2.3,0.,.5*sin(t*2+j)) for j in range(9)]); hit(t,HF,tuple(f),(1,.66,.24),9,1.3); PR.blast(t,HF,tuple(f),14,1.2,.8); shock(RGB[0],t,HF,tuple(f),22,.6,(pi/2,0,yw_)); shoot(c,c+d*20+V((0,0,-1.5)),21,roll=-.28*sin(q*1.8),hand=2.4); lights(tuple(p),1.6,1,**HGL); d2('speed',k=.38)
@sh(A('@war',.74))
def war4(t,u):   # closer
    t0=A('@war',.74); eldoria(t,'eldw','fldh',.35,op=1.,wind=1.8); pour(t); crowd_v(t,t0-.9,sp=1.5); e=soft(u)
    for i,(x,y,z,dt,big) in enumerate(((-30,74,14,.25,1.),(27,58,12,.85,1.2),(-10,66,12,1.45,1.3))):
        ti=t0+dt; q=t-ti; s=V((DP.x*.5,190,120)); p=V((x,y,z)); G=i==1
        if -.55<q<0: c=s.lerp(p,1+q/.55); d2('trail',tuple(c),tuple(c+(s-p).normalized()*34),w=2.6,col=(1,.30,.08) if not G else (1,.80,.40),k=1.); d2('flare',tuple(c),r=12,k=.9,col=(1,.40,.12))
        rbang((PR,PB,PK)[i],(S1,SG,S2)[i],(RR[0],R1,RR[1])[i],t,ti,tuple(p),16*big); shock(RGB[i],t,ti,tuple(p),60*big,1.1); d2('warp',tuple(p),kind='ring',r=90*max(0,q),k=.9*max(0,1-q)) if q>0 else 0
    smokes(t,((-24,66),(20,60)),30.,1.2,W=PD,w=4.); shoot(VW(1.6-1.5*e,-16+1.5*e,7.6),V((-1,60,16)),21,hand=2+5*max(bump(t-t0-dt,0,.05,.3,.8) for dt in(.25,.85,1.45))); d2('embers',n=36,col=(1,.40,.12),k=1.6); d2('leaves',n=14,k=1.5); lights((0,2,5),.6,1,(1,.66,.44),(1,.3,.14))
# ================================================================ 4. the one who stands in the road
RD0=S_('@road'); RYD=lambda y:2.2*sin(y*.045)
def flee(t,t0,sp=5.6,y0=8.,n=7,look=True):   # down the road, with whoever they could carry
    for i,(r,dx,dy) in enumerate(((KIA,-.9,-2.0),(KIB,.9,-.6),(FRU,-2.1,3.2),(POT,2.3,4.6),(SHE,-.4,6.2),(GRA,2.6,1.2),(CAR,-2.7,8.2))[:n]): y=y0+dy-sp*(t-t0); d=sp*(t-t0)+i; pose(r,walkp(d*1.,1.45*r['sc'],.72,.75,.22+.06*sin(i))); put(r,RYD(y)+dx+.15*sin(d),y,rz_(RYD(y)+dx,y),yaw=.1*sin(t*3+i),sc=r['sc']); face(r,t,wide=.9,open=.55+.25*sin(t*4+i),sad=.7); r.rotation_euler.z+=0
def lyr(t,v,x,y,yaw=0.,am=1.1,sayl=None,**f): pose(LY,alive(v,t,LY,am)); put(LY,x,y,rz_(x,y),yaw=yaw); (say(LY,t,sayl,**f) if sayl else face(LY,t,**f)); [P(LY,'tail.'+S,.20+.12*sin(t*5+s),.05*s) for s,S in((1,'L'),(-1,'R'))]
@sh(RD0)
def road1(t,u):   # she counts them
    q=t-RD0; road_(t); flee(t,RD0,5.6,4.); y=6.-5.0*q; lyr(t,walkp(5.*q+.5,1.55,.66,.3,.20)+B(l=(.9,.1,0),r=(.0,.0,0),el=.3,er=.1,z=0)*1.,RYD(y)+.6,y,.05,wide=.6,angry=.35,open=.5+.2*sin(t*7)); pose(GI,walkp(5.*q+1,1.2,.72,.5,.2)); put(GI,RYD(y)+2.2,y-.2,rz_(2,y),yaw=.05,sc=GI['sc']); face(GI,t,wide=1,sad=.8,open=.4); yc=-10.5-5.*q; shoot(V((RYD(yc)-.8,yc,rz_(0,yc)+2.3)),V((RYD(y),y+1.,3.5)),27,hand=3.); lights((RYD(y),y-2,4.6),.85,1,(1,.86,.66),(1,.44,.22)); d2('embers',n=22,col=(1,.40,.12),k=1.1); PU.set([(RYD(y)+2.5*sin(i*2.1),y+3+3*((i*.37)%1),.3+1.2*((t*1.5+i*.3)%1)) for i in range(20)],[.4+.6*((t*1.5+i*.3)%1) for i in range(20)],[.45+.5*((t*1.5+i*.3)%1) for i in range(20)])
BS0=S_('@beast'); BLD=BS0+.52; BRO_=BS0+.80; BYP=25.
def crash_trees(t,t0,c): SW_.burst(t,t0,c,15,15,.9,60); S1.burst(t,t0,c,10,17,.4,40)
@sh(BS0)
def beast1(t,u):   # the forest opens
    q=t-BLD; road_(t,wind=1.+2*bump(q,-.2,0,.4,1.),heat=(0,BYP,13*ez(0,.3,q)+.1,0.)); e=ss(t,BS0,BLD); y=lerp(46,BYP,e); z=rz_(0,y)+9*sin(pi*min(1,e))*(q<0); r=bump(t-BRO_,0,.18,.9,1.3); bst(t,RYD(y)+.5*(1-e),y,z,.0,1.1,None if q<0 else dict(chest=(.05,0,0),fuL=(-.12+.3*bump(q,0,.05,.1,.4),0,0),fuR=(.18,0,0),flL=(.15,0,0),huL=(.1,0,0),jaw=(.3,0,0),tail1=(.2,0,.3*sin(t*3)),tail2=(.2,0,.4*sin(t*3-.7)),tail3=(.2,0,.5*sin(t*3-1.4))),'run' if q<0 else 'idle',1.2,1.,r,1.2,pitch=.25*(1-e)); crash_trees(t,BS0+.06,(0,44,6)); rbang(PR,S2,RR[0],t,BLD,(0,BYP-2,.2),11); PU.blast(t,BLD,(0,BYP-2,.2),22,1.6,1.1); shock(RGB[1],t,BLD,(0,BYP-2,.5),30,.8); flee(t,BS0-2.2,5.,10.,5); yc=3.2; shoot(V((2.6-.8*u,yc,rz_(2,yc)+1.7)),V((.3,BYP,lerp(8.,8.6,u))),20,hand=1.5+7*bump(q,0,.03,.2,.5)+4*r); lights((0,BYP-9,10),2.8,1,**HEL); rim((0,44,26),(0,BYP,8),30000,(1,.34,.14)); r>.1 and d2('lines',(0,BYP-9,9),k=.7*r,col=(1,.50,.30)); d2('leaves',n=30,k=2.*(r+.3))
@sh(S_('l1')-.14)
def l1(t,u):   # all of them but her
    q=t-S_('l1'); road_(t,wind=1.4); flee(t,BS0-2.9,5.,10.); lyr(t,B(t=(.18,0,.25),h=(-.08,0,-.2),l=(1.0,.75,0),r=(1.2,.65,0),el=.5,er=.6,a=(.35,.1),b=(-.35,.12),ka=.3,kb=.3,z=-.08),RYD(8)+.2,8,pi-.55,1.6,'l1',wide=.7,angry=.45,sad=.35,amp=1.3); pose(GI,alive(B(t=(.3,0,.2),h=(.2,0,.4),l=(1.4,.1,0),r=(1.4,.1,0),el=1.2,er=1.2,a=(.2,.05),b=(-.2,.05),ka=.3,kb=.3,z=-.06),t,GI,3)); put(GI,RYD(8)-1.2,6.9,rz_(-1,7),yaw=pi-.2,sc=GI['sc']); face(GI,t,wide=1,sad=.9,open=.3); cu(LY,u,.30,.14,5.0,38,-.45,4.35,hand=2.6); lights(head(LY),.85,1,(1,.84,.62),(1,.34,.16),1.8); d2('embers',n=22,col=(1,.40,.12),k=1.2); d2('leaves',n=14,k=1.6)
ST0=S_('@streak'); STH=A('@streak',.50); AEP=(0.,13.)
def ah(t,v='stand',x=AEP[0],y=AEP[1],z=None,yaw=pi,**k): return fw(t,v,x,y,rz_(x,y) if z is None else z,yaw,**k)
@sh(ST0)
def streak(t,u):   # something black with fire on its edges
    q=t-STH; road_(t,wind=1.5+3*bump(q,0,.05,.5,1.),heat=(*AEP,22*ez(0,.35,q)+.1,1.5*(q>0))); y=lerp(30,21.5,ss(t,ST0,STH)); bst(t,RYD(y),y,None,0.,1.1,None,'run' if q<0 else 'idle',1.7,1.,.35*(q<0)+.25,1.2,pitch=-.10*bump(q,0,.1,.4,.8)); s=V((-46,-6,62)); p=V((*AEP,rz_(*AEP))); f=ei(ST0+.18,STH,t,1.35); c=s.lerp(p+V((0,0,3)),f); d=(p-s).normalized()
    if q<0: ah(t,B(t=(.1,0,0),h=(.3,0,0),l=(-.3,.3,0),r=(-.3,.3,0),el=.2,er=.2,a=(-.1,.05),b=(-.3,.05),ka=.3,kb=.7),c.x,c.y,c.z-3,EA+.9,pitch=1.25,sp=.35,fl=.2,lit=1); t>ST0+.18 and (d2('trail',tuple(c),tuple(c-d*52*min(1,f*2+.1)),w=2.2,col=(1,.62,.18),k=1.),d2('glow',tuple(c),r=9,k=.7,col=GLD),[d2('bolt',tuple(c),tuple(c-d*(14+9*i)+V((3*sin(t*40+i),0,3*cos(t*37+i)))),w=.25,col=(1,.66,.22),seed=i+int(t*24)*5,j=.14) for i in range(4)],RNG_.set([[tuple(c-d*x*60+V((cos(x*14+t*16+j)*1.4*x**.4,0,sin(x*14+t*16+j)*1.4*x**.4))) for x in np.linspace(0,1,40)] for j in range(6)],.55*(1-np.linspace(0,1,40))[None]**.6,t=t))
    else: ah(t,track(q,[(0,'land'),(.9,'land'),(9,'land')]),sp=.25+.3*ss(q,.2,.9),fl=.3*(1-ss(q,0,.3)),lit=1,angry=.8); nightaura(t,ss(q,.05,.4)); beastless=1
    goldblow(t,STH,tuple(p+V((0,0,.8))),1.6,11); hit(t,STH,tuple(p+V((0,0,1))),GLD,17,2.,(1,1,1)); [shock((RNK[0],RGB[0],RGB[2])[i],t,STH+.06*i,tuple(p+V((0,0,.4))),30+13*i,.9) for i in range(3)]; slabs(t,STH,tuple(p),(2.6,11),3.6,46,1.); SGB.burst(t,STH,tuple(p),18,16,.45,70); PK.blast(t,STH,tuple(p),22,1.5,1.2); MSP_burst(t,STH,tuple(p+V((0,0,1))),24); BNK.set(t,(p.x,p.y,-1),(2.6*(1-ss(q,.1,.5))+.01,)*2+(160,),.9*(q>0)*(1-ss(q,.1,.5))); BG.set(t*1.3,(p.x,p.y,-1),(1.2*(1-ss(q,.1,.5))+.01,)*2+(160,),.8*(q>0)*(1-ss(q,.1,.5))); lyr(t,GSH,RYD(4)+1,3.5,pi,1.4,wide=1,sad=.4); shoot(V((-19+1.5*u,8.5,3.0)),V((1.5,15.5,7.4)),21,hand=1.6+9*bump(q,0,.03,.3,.9)); lights((0,10,7),1.3,-1,(1,.82,.56),(1,.56,.24)); d2('lines',tuple(p+V((0,0,3))),k=1.*bump(q,-.06,0,.3,.6),col=(1,.84,.50)); d2('leaves',n=30,k=2.)
HT['streak']=(STH,'black',9)
WG0=S_('@wings')
@sh(WG0)
def wings1(t,u):   # the night opens
    q=t-WG0; k=ez(.10,.75,q); road_(t,'road0','roadg',.6*k,wind=1.5+k,heat=(*AEP,lerp(12,30,k),1.5)); ah(t,track(q,[(0,'land'),(.15,'land'),(.95,B(t=(-.08,0,0),h=(.05,0,0),l=(.30,.55,0),r=(.30,.55,0),el=.6,er=.6,a=(.16,.12),b=(-.14,.12),ka=.1)),(9,'stand')]),sp=.25+.85*k,fl=.10+.25*k*(1-ss(q,.7,1.2)),g=1.2,lit=1,angry=.85,wind=1.); nightaura(t,.5+.6*k); wingdust(t,1.,1.,.065); sigil(t,V((*AEP,rz_(*AEP)+.1)),7.5,k); blink=0; shock(RGB[0],t,WG0+.35,V((*AEP,1.)),34,.9); shock(RNK[1],t,WG0+.42,V((*AEP,.6)),26,.8); FNT.drift(t,(AEP[0],AEP[1],0),9,11,.5,1.,k) if hasattr(FNT,'drift') else None; lyr(t,GSH,RYD(3)+1.6,2.,pi,1.4,wide=1,sad=.4); flee(t,BS0-2.4,1.2,6.,4); e=soft(u); shoot(V((-1.7+1.1*e,24.5-.6*e,rz_(0,24)+1.0)),V((0,13,6.3+.6*k)),21,hand=1.2+3*bump(q,.3,.4,.6,1.)); lights(head(FW),1.15,1,(1,.84,.60),(1,.60,.20),2.4); d2('warp',V((*AEP,6)),kind='ring',r=3+30*k,k=1.*(1-k)); d2('rays',V((*AEP,7)),r=32,k=.35*k,col=(1,.72,.30))
@sh(S_('k1')-.10)
def k1(t,u):   # he means it
    road_(t,'roadg',wind=1.2,heat=(*AEP,24,1.1)); ah(t,B(t=(-.02,0,0),h=(.10,0,-.06),l=(.25,.45,0),r=(.28,.45,0),el=.5,er=.6,a=(.14,.1),b=(-.12,.1)),sp=.9,lit=1,sayl='k1',angry=.75,blink=0,wind=.7); nightaura(t,.75); wingdust(t,.8); lyr(t,GSH,RYD(3)+2.2,3.,pi,1.,wide=1,sad=.4); cu(FW,u,-.30,-.14,4.9,40,-.22,4.45,hand=.9); lights(head(FW),.95,1,(1,.84,.62),(1,.58,.20),2.2); eyes(FW,(1,.60,.14),.45)
RB0=S_('@rushb')
@sh(RB0)
def rushb(t,u):   # from behind his shoulder it is a very large thing
    q=t-RB0; road_(t,'road0',wind=1.4,heat=(*AEP,20,.9)); y=lerp(44,24,ei(RB0-.1,S_('@step')+.05,t,1.2)); bst(t,RYD(y),y,None,0.,1.1,None,'run',2.2,1.2,.75,1.5); ah(t,'guard',sp=.30,fl=.1,lit=1,wind=1.2); nightaura(t,.6,back=False); shoot(V((7.2,-1.5+.8*u,rz_(3,3)+9.6)),V((-1.4,25,8.5)),22,hand=2.+5*u); lights((0,y-10,10),2.8,1,**HEL); PU.set([(RYD(y)+6*sin(i*2.1),y+5*cos(i*1.7),.5+2.5*((t*1.9+i*.3)%1)) for i in range(26)],[1.3+1.5*((t*1.9+i*.3)%1) for i in range(26)],[.3+.65*((t*1.9+i*.3)%1) for i in range(26)]); d2('speed',k=.3+.4*u); d2('leaves',n=20,k=2.)
TP0=S_('@step'); TPV=TP0+.34; GST=B(t=(.14,0,.1),h=(-.06,0,0),l=(.6,.4,0),r=(.6,.4,0),el=.9,er=.9,a=(.45,.1),b=(-.35,.12),ka=.5,kb=.3,z=-.12)
@sh(TP0)
def step1(t,u):   # Celestial Step
    q=t-TPV; road_(t,'roadg',wind=1.3,heat=(*AEP,20,.9)); y=lerp(23.5,7.5,ss(t,TP0-.05,E_('@step')+.1)); bst(t,RYD(y),y+2,None,0.,1.1,None,'run',2.2,1.2,.5,1.5); al=1-ss(q,.5,.95)
    if q<0: ah(t,GST,sp=.6,fl=.2,lit=1,angry=.9); nightaura(t,.7,back=False); d2('warp',V((*AEP,5)),kind='pinch',r=12,k=1.1*ss(q,-.3,0)); d2('lines',V((*AEP,5)),k=.7*ss(q,-.3,0),col=(1,.84,.50))
    else:
        ah(TPV,GST,sp=.6,fl=.2,lit=1); bpy.context.view_layer.update(); GSN[0].take(al*.95); p=V((-1.5,15,lerp(6,21,ez(0,.3,q)))); ah(t,'up',p.x,p.y,p.z,pitch=-.2,sp=1.,fl=-.3,lit=1) if q>.12 else ah(t,GST,0,13,-60.); q>.12 and (d2('glow',tuple(p+V((0,0,4))),r=7,k=.5,col=GLD)); d2('trail',tuple(V((-1.5,15,24)) if q>.2 else p+V((0,0,3))),(0,13,4),w=.9*(1-ss(q,.15,.5)),col=(1,.70,.24),k=1.-ss(q,.15,.5)); d2('glow',(0,13,5),r=8,k=.55*al,col=(1,.70,.24)); MGO.rise(t,(0,13,0),3.6,9,.06,.6,al)
    blink_(t,TPV,(0,13,4.5),(1,.72,.24),9.); blink_(t,TPV+.12,(-1.5,15,24),(1,.72,.24),8.); [d2('warp',(0,13,5),kind='ring',r=2+20*max(0,q-.07*i),k=1.*max(0,1-q*1.8)) for i in range(2)] if q>0 else 0; shoot(V((-22,11.,3.6)),V((0,16.5,lerp(8.,11.,ss(q,.0,.4)))),21,hand=2.+3*bump(q,0,.03,.1,.3)); lights((0,11,7),1.4,-1,(1,.82,.56),(1,.40,.16)); HXA[0].set(t,(0,13,5),0,1.,0,(0,0),-9.,0,0) if 0 else None
SK0=S_('@strike'); SKH=A('@strike',.52); AB=V((-1.,15.5,21.))
SKW=B(t=(-.25,0,.75),h=(.35,0,-.5),l=(1.0,.5,0),r=(2.7,.35,0),el=.5,er=1.4,a=(1.0,.15),b=(-.5,.15),ka=1.4,kb=1.1)
@sh(SK0)
def strike1(t,u):   # all of it in one hand
    q=t-SK0; k=ss(u,.05,.85); road_(t,'roadg','night',.55*k,wind=.4,heat=(*AEP,20,.6)); ah(t,SKW,AB.x,AB.y,AB.z+.6*u,pi+.25,pitch=.30,sp=1.,fl=.30,g=1.3,lit=1,angry=1.,open=.3*k,wind=1.3); f=fist(FW,'R')+V((0,.4,.6)); chargeup(t,tuple(f),k,1.5); coil(t,.8*k); wingdust(t,1.,1.,.06); y=8.; bst(t,0,y,None,0.,1.1,dict(neck=(-.5*k,0,.15),head=(-.3*k,0,0),jaw=(.5,0,0)),hot=1.4); e=soft(u); shoot(V((7.-2*e,26.5-1.2*e,18.5)),AB+V((0,0,4.6)),25,roll=.10*u,hand=1.2+2*k); lights(head(FW),1.1,1,(1,.84,.60),(1,.60,.20),2.4); eyes(FW,(1,.62,.16),.7*k); d2('grade',mode='drain',k=.35*k); d2('vignette',k=.5*k)
@sh(A('@strike',.46))
def strike2(t,u):   # and then none of it
    tt=sl(t,SKH,.34,.10); q=tt-SKH; road_(t,'roadg',wind=1.+4*bump(q,0,.05,.4,1.),heat=(0,13,30*ez(0,.3,q)+.1,1.8*(q>0))); y0=12.; e=max(0,q); by=y0+62*e**1.25; bz=rz_(0,y0)+max(0,16*e-5*e*e); bst(tt,RYD(0)*.0,by,bz,0.,1.1,None if q<0 else dict(neck=(-.9,0,.3),head=(-.5,0,0),jaw=(.9,0,0),fuL=(-1.1,0,0),fuR=(-.7,0,0),huL=(-.7,0,0),huR=(-1.,0,0),tail1=(-.4,0,.3),tail2=(-.5,0,.4)),'run' if q<0 else 'idle',2.,.6,0.,2.,pitch=-1.15*min(1.6,e*1.8),roll=.5*e); HP=V((.0,y0-6.5,10.5)); f=ei(A('@strike',.46)-.02,SKH,tt,.8); p=AB.lerp(HP+V((-.6,-1.5,1.2)),f); ah(tt,track(q,[(-9,SKW),(-.05,SKW),(.03,'punch','x'),(9,'punch')]),p.x,p.y,p.z-2.6*f,lerp(pi+.25,pi,f),pitch=lerp(.5,.35,f),sp=1.,fl=.5*(1-f)-.1,lit=1,angry=1.,open=.8,wind=1.8); beastblow(t,SKH,tuple(HP),(0,1,.18),1.25,1.2); d2('trail',tuple(p+V((0,0,3))),tuple(AB+V((0,0,4))),w=1.4*(1-ss(q,.05,.3)),col=(1,.66,.22),k=1-ss(q,.05,.3)); slabs(t,SKH,(0,y0-4,0),(2.6,10),3.,40,.9); PU.blast(t,SKH,(0,y0-3,.2),26,1.8,1.2); [shock(RGB[2*i],t,SKH+.05*i,(0,y0-4,.5),36+10*i,.9) for i in range(2)]; goldblow(t,SKH,tuple(HP),1.3,9); shoot(V((-22,6.+2.*u,4.2)),V((0,11.5+5*min(1,e*2.),8.6)),21,hand=1.5+10*bump(t-SKH,0,.03,.3,.9),roll=.06); lights((0,7,9),1.5,-1,(1,.82,.56),(1,.56,.24)); d2('lines',tuple(HP),k=1.*bump(t-SKH,-.05,0,.4,.8),col=(1,.84,.50)); q>.02 and d2('speed',k=.5*(1-ss(q,.3,.7))); d2('leaves',n=30,k=2.5)
HT['strike']=(SKH,'black',11)
CR0=S_('@crash'); CRH_=CR0+.34
@sh(CR0)
def crash1(t,u):   # the empty half of the battlefield
    q=t-CRH_; field_(t,'fld',shaft=.5,heat=(-4,-26,20*ez(0,.3,q)+.1,1.3*(q>0)),gold=.6); melee(t,(0,16),(40,14),.8,air=True); clashes(t,(0,18),(36,12),7); e=max(0,q); x=-4+16*(1-math.exp(-e*3.2)) if q>0 else -4+52*q; z=(-q)*46 if q<0 else 0; bst(t,x,-26,gz(-4,-26)+max(0,z)+1.2,EA,1.1,dict(neck=(-.3,0,.5),head=(.2,0,.3),jaw=(.6,0,0),fuL=(-.9,0,0),fuR=(.4,0,0),huL=(.8,0,0),huR=(-.6,0,0),tail1=(-.3,0,.5)),pitch=-.5,roll=1.15+.35*e,hot=1.2*(1-.6*ss(q,.2,1.))); rbang(PU,S1,R1,t,CRH_,(-4,-26,.2),18); P2.blast(t,CRH_+.08,(4,-26,.2),24,1.8,1.1,None,1.4); PB.blast(t,CRH_,(-4,-26,.2),20,1.4,1.3); S2.burst(t,CRH_,(-2,-26,.3),20,17,.9,70,0,1.,(1,0,.6)); [shock(RGB[i],t,CRH_+.06*i,(-4,-26,.5),40+12*i,.9) for i in(0,2)]; slabs(t,CRH_,(0,-26,0),(3,14),3.4,46,.9); shoot(FW_(8,-50,2.6),V((1,-26,6.)),21,hand=1.5+9*bump(q,0,.03,.25,.7)); hit(t,CRH_,(-4,-26,2),GLD,13,1.3); lights((0,-32,8),2.,1,(1,.78,.54),(1,.34,.14)); d2('speed',k=.5*(1-ss(q,-.1,.1)))
HT['crash']=(CRH_,'fire',4)
LYP=(-1.6,8.)
def two_(t,lv=None,av=None,asp=.5,lf={},af={},ls=None,ks=None,ay=pi-.25,al=.5): road_(t,'road0',wind=.8,heat=(*AEP,16,.5)); ah(t,av if av is not None else B(t=(.03,0,.06),h=(.08,0,.0),l=(.15,.35,0),r=(.15,.35,0),el=.4,er=.45,a=(.10,.07),b=(-.10,.07)),yaw=ay,sp=asp,fl=-.10,sayl=ks,wind=.4,**{**dict(lit=1,angry=.1),**af}); nightaura(t,al,back=False); wingdust(t,.5); lyr(t,lv if lv is not None else B(t=(.06,0,0),h=(-.05,0,0),l=(.55,.15,0),r=(.35,.15,0),el=.9,er=.8,a=(.12,.05),b=(-.14,.05)),*LYP,yw(LYP,AEP),1.,ls,**lf); girl13(t)
def girl13(t,x=-3.4,y=5.6,v=None,**f): pose(GI,alive(B(t=(.05,0,0),h=(-.15,0,.1),l=(.9,.05,0),r=(.9,.05,0),el=1.3,er=1.3) if v is None else v,t,GI)); put(GI,x,y,rz_(x,y),yaw=yw((x,y),AEP),sc=GI['sc']); face(GI,t,**{**dict(wide=.6,open=.2),**f})
@sh(S_('l2')-.20)
def l2(t,u): two_(t,ls='l2',lf=dict(sad=.75,wide=.45),af=dict(wing=0.)); cu(LY,u,.42,.24,4.8,42,-.20,4.4,hand=.6); lights(head(LY),.8,1,(1,.84,.64),(1,.62,.28),1.8); d2('embers',n=12,col=(1,.60,.22),k=.9)
@sh(S_('k2')-.24)
def k2(t,u):   # he does not turn all the way
    k=ss(t,S_('k2')-.3,S_('k2')+.5); two_(t,av=B(t=(.06,0,.25*k),h=(.16,0,.45*k),l=(.12,.30,0),r=(.12,.30,0),el=.35,er=.35,a=(.10,.07),b=(-.10,.07)),ks='k2',lf=dict(sad=.6,wide=.3),af=dict(sad=.6,angry=.0),ay=pi-.75); cu(FW,u,.20,.34,4.9,40,-.22,4.4,hand=.6); lights(head(FW),.85,-1,(1,.84,.64),(1,.58,.22),2.0)
CHO=S_('@choice')
@sh(CHO)
def choice1(t,u):   # the burning sky, and one man in front of it
    road_(t,'road0',wind=1.,heat=(*AEP,16,.6)); ah(t,B(t=(-.03,0,0),h=(-.06,0,0),l=(.18,.38,0),r=(.18,.38,0),el=.4,er=.45,a=(.10,.07),b=(-.10,.07)),sp=.62+.1*sin(t*.9),fl=-.02,lit=1,wind=.7); nightaura(t,.6); wingdust(t,.8); lyr(t,'stand',*LYP,yw(LYP,AEP),1.); girl13(t); [(pose(r,alive(B(t=(.05,0,.1*sin(i)),h=(-.10,0,.1*sin(i*2)),l=(.4,.15,0),r=(.6,.15,0),el=.9,er=1.,a=(.05,.05),b=(-.05,.05)),t,r)),put(r,x,y,rz_(x,y),yaw=yw((x,y),AEP),sc=r['sc']),face(r,t,wide=.6,sad=.4)) for i,(r,x,y) in enumerate(((FRU,4.9,5.4),(POT,-5.0,2.6),(SHE,-2.7,2.2),(KIA,-4.2,6.4),(CAR,5.6,2.2)))]; crossbeams(t,.8,seed=3); e=soft(u); shoot(V((3.8-1.6*e,-8.+.8*e,rz_(3,-8)+3.3+.5*e)),V((0,30,11.)),22,hand=.9); lights((0,2,5),.5,1,(1,.84,.64),(1,.5,.24)); rim((0,34,24),(0,10,5),26000,(1,.62,.30)); pour(t)
@sh(A('@choice',.34))
def choice2(t,u):   # she is not afraid of him
    k=ss(u,.25,.6); road_(t,'roadg',wind=.7,heat=(*AEP,14,.4)); kv=B(t=(.20,0,.05),h=(.28,0,0),l=(.55,.2,0),r=(.55+.75*k,.12,0),el=.7,er=.5-.2*k,a=(1.35,.1),b=(.05,.08),ka=1.45,kb=1.45,z=-.55); ah(t,kv,-1.6,9.8,None,-.55,sp=.42,fl=-.25,lit=1,angry=-.0,sad=.3,smile=.25*k,wind=.3); wingdust(t,.5); girl13(t,-2.9,6.8,B(t=(.04,0,0),h=(-.10,0,0),l=(.3,.1,0),r=(.5+.9*k,.05,0),el=.5,er=.35),wide=.4,smile=.7*k,open=.1); GI.rotation_euler.z=yw((-2.9,6.8),(-1.6,9.8)); lyr(t,'stand',.9,6.0,yw((.9,6.),(-1.6,9.8)),1.,smile=.35*k,sad=.4); shoot(V((-9.6+1.0*soft(u),5.0,rz_(-7,5)+2.6)),V((-2.2,8.2,3.4)),29,hand=.6); lights((-2.4,8,4.6),.8,-1,(1,.86,.64),(1,.62,.28),1.8); d2('petals',n=8,col=(1,.80,.40),k=.6)
CTO=A('@choice',.66)+.55
@sh(A('@choice',.66))
def choice3(t,u):   # and up
    q=t-CTO; road_(t,'roadg',wind=1.+3*bump(q,0,.05,.6,1.3),heat=(*AEP,20,1.2)); z=rz_(*AEP)+(60*max(0,q)**1.7+6*max(0,q)); ah(t,track(q,[(-9,'guard'),(-.35,'crouch'),(-.05,'crouch'),(.08,'up','x'),(9,'up')]),z=z,sp=1.,fl=(.55*ss(q,-.45,-.1)-.9*ez(-.02,.12,q)+.7*ss(q,.2,.5)),lit=1,angry=.7,wind=1.5,**(dict(pitch=-.12) if q>0 else {})); q<.3 and nightaura(t,.9); goldblow(t,CTO,(*AEP,.8),1.4,9); [shock((RNK[1],RGB[0])[i],t,CTO+.06*i,(*AEP,.5),30+12*i,.9) for i in(0,1)]; slabs(t,CTO,(*AEP,0),(2.6,9),3.,40,.8); q>0 and d2('trail',(AEP[0],AEP[1],z+2),(*AEP,1),w=1.6*(1-ss(q,.3,.8)),col=(1,.64,.20),k=1-ss(q,.3,.8)); lyr(t,GSH if q>0 else 'stand',*LYP,yw(LYP,AEP),1.,wide=.6,sad=.3); girl13(t); shoot(V((-2.6,-1.5,rz_(0,-2)+2.0)),V((0,14,lerp(6.4,16+min(26,z*.6),ss(q,0,.5)))),20,hand=1.+6*bump(q,0,.03,.25,.7)); lights((0,9,6),.9,1,(1,.82,.58),(1,.56,.24)); pour(t); d2('leaves',n=26,k=1.6+q)
@sh(A('@choice',.84))
def choice4(t,u):   # back to where it hurts
    q=t-A('@choice',.84); field_(t,'fld',shaft=.7); melee(t,(0,0),(40,28)); clashes(t,(0,0),(38,26),12,z=(3,14)); booms(t,(0,4),(34,24),1.2); crossbeams(t,1.,seed=11); fiends(t,20,(30,26,32),(40,26,10),sp=12); c=V((-44+54*u,-52+22*u,26-3*u)); d=V((.92,.38,-.10)).normalized(); p=c+d*13+V((0,0,-1.5+.5*sin(t*4))); fw(t,B(t=(-.02,0,.05),h=(.55,0,0),l=(-.25,.30,0),r=(-.25,.30,0),el=.2,er=.2,a=(-.05,.06),b=(-.20,.06),ka=.25,kb=.5),p.x,p.y,p.z-3,math.atan2(d.x,-d.y),pitch=1.30,sp=.95,fl=.15,beat=7.,roll=.18*sin(t*2.5),lit=1,wind=1.8); wingdust(t,1.,1.,.06,2.); wingtrails(t,[tuple(p+V((-1.5*s,3.5*s,1))) for s in(-1.6,-.8,.8,1.6)],tuple(d),30,.40,1.,RG); shoot(c+V((0,0,2.6)),c+d*20+V((0,0,-1.)),21,roll=-.12*sin(t*2.5),hand=2.4); lights(tuple(p),.22,1,(1,.84,.60),(1,.60,.22)); d2('speed',k=.42)
# ================================================================ 5. the sky kneels
HU0=S_('@hush'); HST=HU0+1.15
slow_=lambda t:HU0+(lambda q:q-q*q/2.3 if q<1.15 else .575)(max(0,t-HU0)) if t>HU0 else t
APX=V((-1.5,-15,0)); SPX=V((0,7,0)); APX.z,SPX.z=gz(APX.x,APX.y),gz(SPX.x,SPX.y)
CL13=(0,-4,17)
def hosts13(t,tt=None,kn=False,bow=0.,near=True):   # two armies that have stopped
    tt=t if tt is None else tt; ranksH(tt*.25,-26,'stand',kn=kn,n=(20,72,60)); ranksD(tt*.25,26,'stand',n=(22,72,30),bow=bow)
@sh(HU0)
def hush1(t,u):   # first the noise goes
    tt=slow_(t); k=ss(t,HU0+.2,HU0+1.2); field_(t,'fld','hush13',k,shaft=.5*(1-k),tc=tt,bolt=1-k,emb=1-k*.6); melee(tt,(0,4),(30,20),seed=2); clashes(t,(0,4),(28,18),int(9*(1-k))); cel(0,tt,track(tt-HU0,[(-9,'windl'),(.0,'windl'),(.30,'guard'),(9,B(t=(-.06,0,.1),h=(-.45*k,0,.1),l=(.35,.4,0),r=(.4,.4,0),el=.6,er=.5,a=(.2,.1),b=(-.2,.1)))]),-3.6,-10,None,EA-.5,.7,wd=(.3,-.2,lerp(.9,-.8,k)),wide=.8*k,angry=.5*(1-k)); dem(0,tt,track(tt-HU0,[(-9,'wind'),(0,'wind'),(.35,'guard'),(9,B(t=(-.04,0,-.1),h=(-.40*k,0,-.1),l=(.3,.5,0),r=(.35,.5,0),el=.6,er=.6,a=(.2,.1),b=(-.2,.1)))]),4.2,-9,None,WE+.5,wd=(-.3,-.2,lerp(.9,-.8,k)),wide=.8*k,angry=.9*(1-k)); gp=ss(u,.35,.9); [SHF[i].set(t*.15,(-20+10*i,40,120),(6.,6.,160),.28*gp,(pi+.30,.06*(i-2),0)) for i in range(5)]; shoot(V((.5,-28+1.6*soft(u),2.8)),V((.3,-2,lerp(6.2,10.5,ss(u,.4,1.)))),24,hand=1.1); lights((0,-12,7),1.2,1); alight(0,(0,-14,26),5200*gp,(1,.84,.52)); d2('grade',mode='drain',k=.35*k)
@sh(A('@hush',.56))
def hush2(t,u):   # then his face
    k=ss(u,.2,.8); field_(t,'hush13',shaft=0.,tc=HST,bolt=0.,emb=.5,hell=.5); ranksD(t*.2,40,'stand'); vk(t,track(u,[(0,'guard'),(.25,'guard'),(.85,B(t=(-.10,0,.05),h=(-.34,0,.06),l=(.15,.42,0),r=(.2,.42,0),el=.35,er=.4,a=(.08,.13),b=(-.10,.13))),(9,KSTAND)]),20,0,gz(20,0),WE,.7,wind=.25,glow=1.8-.8*k,crown=1.-.35*k,angry=.6*(1-k),wide=.55*k,blink=0); vsword(t,(.1,-.25,-.95)); nyx(t,None,24,-9,None,WE,.6,.6,smile=0.,wide=.5*k); shoot(V((7.,-9+1.*u,3.2)),V((20,-2,8.6)),25,hand=.7); lights((18,-2,9),1.1,1,(1,.80,.56),(1,.24,.10)); alight(0,(6,4,24),7600*k,(1,.84,.50)); SHF[0].set(t*.15,(8,22,120),(9,9,160),.26*k,(pi+.25,0,0))
@sh(S_('v4')-.16)
def v4(t,u): field_(t,'hush13',shaft=0.,tc=HST,bolt=0.,emb=.4); ranksD(t*.2,40,'stand',n=(30,0,0)); vk(t,B(t=(-.08,0,.05),h=(-.30,0,.05),l=(.15,.42,0),r=(.2,.42,0),el=.35,er=.4,a=(.08,.13),b=(-.10,.13)),20,0,gz(20,0),WE,.5,wind=.2,glow=1.,crown=.7,wide=.5,blink=0); say(VK,t,'v4',lit=1,wide=.55,sad=.25,angry=.1,amp=1.,blink=0); cu(VK,u,-.22,-.10,4.5,38,-.30,4.4,hand=.5); lights(head(VK),.85,1,(1,.82,.56),(1,.30,.12),2.); alight(0,head(VK)+V((-9,-5,12)),3600,(1,.86,.54))
SE0=S_('@seal')
def divsky(t,k,tc=None): field_(t,'hush13','div13',k,shaft=0.,tc=(HST+(t-HST)*1.6*k),bolt=0.,emb=.4*(1-k),smoke=.7,fire=.6,sk=dict(gr=1.05+1.1*k,hk=1-.35*k,fl=.25*k))
@sh(SE0)
def seal1(t,u):   # written once, and the sky remembers
    k=ss(t,SE0,SE0+1.9); divsky(t,.15+.6*k); hosts13(t); seal13(t,k); goldbolts(t,(0,20),92,80,1.1*ss(u,.3,.6),5); skybolts(t,1.2*k,10,True,False,1.4); d2('warp',(0,20,92),kind='swirl',r=110,k=.8*k); fw(t,B(t=(-.06,0,0),h=(-.40,0,0),l=(.2,.4,0),r=(.2,.4,0),el=.4,er=.4),*APX,pi,sp=.6,lit=1); e=soft(u); shoot(V((3,-70,6)).lerp(V((-3,-56,4.5)),e),V((0,26,lerp(40,60,e))),16,hand=1.+1.5*k); d2('rays',(0,20,92),r=150,k=.45*k,col=(1,.84,.50)); shock(RGB[0],t,SE0+.5,(0,20,90),190,1.6); shock(RGB[2],t,SE0+1.1,(0,20,90),220,1.7)
DE0=S_('@descent'); TC0=A('@touch',.34)
def sez(t): x=min(1,max(0,(t-DE0)/(TC0-DE0))); return SPX.z+78*(1-x)**1.75
def servo(t,**k): z=sez(t); q=t-DE0; sp=.04+1.0*ez(.6,3.2,q); return ser(t,B(t=(-.03,0,0),h=(.10,0,0),l=(.28,.62,0),r=(.28,.62,0),el=.25,er=.25,a=(.06,.04),b=(-.02,.05),ka=.05,kb=.28),SPX.x,SPX.y,z,0.,sp,-.55+.62*ez(.6,3.0,q),**{**dict(fl_=1.5,wide=0.),**k})
@sh(DE0)
def desc13a(t,u):   # first the light, then the wings
    q=t-DE0; k=ez(0,.7,q); divsky(t,.75+.25*k); hosts13(t); seal13(t,1.,sp=1.5); column13(t,k,(SPX.x,SPX.y),9); servo(t); divine(t,ss(q,1.,2.)); goldbolts(t,(0,10),92,46,.9,4); z=sez(t); e=soft(u); shoot(V((7-2*e,-52+6*e,z-9+2*e)),V((SPX.x,SPX.y,z+5.2)),22,hand=1.2); lights(head(SE),1.6,1,(1,.90,.70),(1,.84,.56),2.6); d2('rays',(SPX.x,SPX.y,z+6),r=70,k=.55*k,col=(1,.90,.62)); d2('petals',n=16,col=(1,.90,.66),k=.9); FGO.drift(t,(SPX.x,SPX.y,z-6),9,16,.55,.8,k); rim((0,40,z+20),(0,7,z+5),52000,(1,.86,.56)); wingsring=0
@sh(A('@descent',.36))
def desc13b(t,u):   # closer. he does not blink
    divsky(t,1.); seal13(t,1.,sp=1.5); column13(t,1.,(SPX.x,SPX.y+18),11,.8,.25); servo(t); divine(t,1.,8.); halo_(t,(SPX.x,SPX.y+3,sez(t)+7.3),5.2,.75); z=sez(t); e=soft(u); shoot(V((-5.5+4.3*e,lerp(-20,-6.6,e),z+lerp(1.5,5.6,e))),V((SPX.x,SPX.y,z+lerp(5.6,6.5,e))),30,hand=.6); lights(head(SE),1.05,1,(1,.90,.70),(1,.84,.56),2.2); eyes(SE,(1,.86,.50),.35); d2('petals',n=12,col=(1,.90,.66),k=.8); FGO.drift(t,(SPX.x,SPX.y,z-8),8,16,.5,.8,1.); hosts13(t)
@sh(A('@descent',.70))
def desc13c(t,u):   # from where everybody else is
    divsky(t,1.); seal13(t,1.,sp=1.2); column13(t,1.,(SPX.x,SPX.y+14),10,.85,.35); servo(t); divine(t,1.,8.); hosts13(t); halo_(t,(SPX.x,SPX.y+3,sez(t)+7.3),5.6,.7); fw(t,B(t=(-.05,0,0),h=(-.42,0,0),l=(.2,.42,0),r=(.2,.42,0),el=.4,er=.4,a=(.1,.08),b=(-.1,.08)),*APX,pi,sp=.16+.03*sin(t),lit=1,wind=.8); nightaura(t,.35,back=False); z=sez(t); shoot(FW_(3.0-.6*u,-25.5,2.6),V((SPX.x-.6,SPX.y-2,z*.72+6.4)),19,hand=.9); goldbolts(t,(0,20),92,50,.8,3); lights((SPX.x,SPX.y-2,z+6),1.5,1,(1,.90,.70),(1,.84,.56),2.); d2('rays',(SPX.x,SPX.y,z+10),r=80,k=.5,col=(1,.90,.62)); d2('warp',(SPX.x,SPX.y,z+5),kind='ring',r=34*((t*.6)%1),k=.6*(1-(t*.6)%1))
@sh(S_('@touch'))
def touch(t,u):   # one foot
    tt=t; q=t-TC0; divsky(t,1.); field_gold=1; setm(MV['gr13'],cx=SPX.x,cy=SPX.y,cr=44*ez(0,.5,q)+.1,heat=1.7*(q>0),gold=1.); servo(t) if q<0 else ser(t,track(q,[(0,B(t=(-.03,0,0),h=(.10,0,0),l=(.28,.62,0),r=(.28,.62,0),el=.25,er=.25,a=(.06,.04),b=(-.02,.05),ka=.05,kb=.28)),(.5,SRS),(9,SRS)]),*SPX,0.,1.04-.1*ss(q,.3,1.),.07); hosts13(t,bow=ss(q,.2,.7)); column13(t,1.-.5*ss(q,.1,.9),(SPX.x,SPX.y+14),9,.7,.3); hit(t,TC0,tuple(SPX+V((0,-.5,.6))),(1,.82,.44),11,.9,(1,1,1)); [shock(RGB[(0,2,3)[i]],t,TC0+.09*i,tuple(SPX+V((0,0,.5+i))),90+50*i,1.5) for i in range(3)]; blastring=0; DBL.set(t,(SPX.x,SPX.y,0),1+66*ez(0,.9,q),.8*(q>0)*(1-ss(q,.3,1.))); PB.blast(t,TC0,tuple(SPX),40,2.,1.,None,1.5); SFR.o.hide_render=False; slabs(t,TC0,tuple(SPX),(4,18),3.4,54,.8); MSP_burst(t,TC0,tuple(SPX+V((0,0,.6))),34,6,.09,1.8); S2.burst(t,TC0,tuple(SPX),20,13,.5,60); RKS13[0].set(t,tuple(SPX+V((0,0,.25))),17*ez(0,.5,q),t*.3,1.5,.9*(q>0),flat=True); e=ss(q,.10,.75); shoot(V((3.4,-4.2,1.0)).lerp(V((9,-30,3.4)),e)+V((0,0,SPX.z)),V((SPX.x,SPX.y,SPX.z+1.1)).lerp(V((0,7,SPX.z+8.5)),e),lerp(30,21,e),hand=.8+9*bump(q,0,.04,.3,1.)); lights((SPX.x,SPX.y-3,SPX.z+5),1.4,1,(1,.90,.70),(1,.84,.56),2.); d2('lines',tuple(SPX+V((0,0,2))),k=1.*bump(q,-.03,0,.4,.8),col=(1,.90,.64)); d2('rays',tuple(SPX+V((0,0,3))),r=90,k=.5*(q>0)*(1-ss(q,.15,.7)),col=(1,.90,.62))
HT['touch']=(TC0,'gold',8)
KN0=S_('@kneel')
def still_(t,a='div13',b=None,mx=0,isl=1.,**k): field_(t,a,b,mx,isl=isl,shaft=.5,tc=HST+(t-HST)*.4,bolt=.0,emb=.3,smoke=.7,fire=.5,sk=dict(gr=2.0,hk=.75,fl=.1),gold=1.,heat=(SPX.x,SPX.y,20,.35),**k); seal13(t,.9)
@sh(KN0)
def kneel1(t,u):   # on one side they kneel
    q=t-KN0; still_(t); ranksH(t*.3,-28,'stand',kn=True,n=(26,96,60)); KNV=track(q,[(0,'stand'),(.10,'stand'),(.62,'kneel'),(9,'kneel')]); [cel(i,t+.1*j,KNV+B(h=(.25*ss(q,.3,.7),0,0),l=(0,-.06,0),r=(0,-.06,0),el=-.15,er=-.15),-21+.8*j,-13+5.4*j,None,EA-.1,.35,-.2,wd=(.15,0,-1) if i!=1 else (.05,0,1),angry=0.,sad=.2,blink=.6*ss(q,.3,.7)) for j,i in enumerate((0,4,2))]; shoot(FW_(-11,-20+2*u,2.3),V((-23,-4,5.4)),25,hand=.7); lights((-20,-7,5),1.1,-1,**HGL)
@sh(A('@kneel',.52))
def kneel2(t,u):   # on the other they cannot help it
    q=t-A('@kneel',.52); k=ss(q,.05,.55); still_(t); ranksD(t*.2,28,'stand',bow=.45+.1*k,n=(22,72,30)); bst(t,24,4,None,WE-.1,1.05,bow=k,hot=.6); tit(t,46,20,None,WE,1.2,bow=k); [dem(i,t,track(q,[(0,'guard'),(.5,B(t=(.35,0,0),h=(.50,0,0),l=(.3,.35,0),r=(.3,.35,0),el=.6,er=.6,a=(.5,.1),b=(-.2,.1),ka=.9,kb=.5,z=-.2)),(9,'guard')]),18.5+.8*j,-14+6.2*j,None,WE+.1,angry=.2,sad=.5,open=.1,glow=.3) for j,i in enumerate((1,0))]; shoot(FW_(6,-22+1.5*u,2.6),V((23,-2,6.4)),21,hand=.8); lights((18,-9,7),1.5,1,(1,.78,.54),(1,.30,.12)); d2('warp',(10,0,6),kind='ring',r=40*((t*.8)%1),k=.7*(1-(t*.8)%1))
AST=B(t=(-.02,0,0),h=(-.06,0,0),l=(.18,.42,0),r=(.20,.42,0),el=.45,er=.5,a=(.12,.09),b=(-.12,.09))
def duo13(t,sv=None,av=None,sf={},af={},ss_=None,ks=None,ssp=.8,asp=.72,sw=None,aur=.45,hosts=True,ax=None):
    hosts and hosts13(t,bow=.5,kn=True); p=ax or APX; fw(t,AST if av is None else av,p.x,p.y,p.z,pi,sp=asp,sayl=ks,**{**dict(lit=1,angry=.45,wind=.5),**af}); nightaura(t,aur,back=False); wingdust(t,.6); r=ser(t,SRS if sv is None else sv,*SPX,0.,ssp,-.03,sw,ss_,**sf); divine(t,.8,7.5); return r
@sh(S_('s1')-.42)
def s1(t,u):   # first his eyes
    d=S_('s1')-.06
    if t<d: still_(t,'hush13'); duo13(t,af=dict(angry=.55+.35*ss(t,d-.3,d),blink=0)); p=head(FW); shoot(p+V((.35,3.1,-.10)),p+V((0,0,-.02)),40,hand=.5); lights(p,.9,1,(1,.86,.62),(1,.60,.22),2.); eyes(FW,(1,.60,.14),.55)
    else: k=ss(t,d,d+1.1); still_(t); duo13(t,B(t=(0,0,.20*(1-k)),h=(.14,0,.55*(1-k)),l=(.16,.28,0),r=(.18,.30,0),el=.30,er=.35,a=(.03,.05),b=(-.03,.05)),ss_='s1',hosts=False); cu(SE,u,-.26,-.10,5.0,38,-.25,4.45,hand=.4); lights(head(SE),.85,1,(1,.90,.70),(1,.84,.56),1.8); eyes(SE,(1,.86,.50),.3)
@sh(S_('s2')-.34)
def s2(t,u): still_(t); duo13(t,B(t=(0,0,0),h=(.16,0,-.05),l=(.16,.28,0),r=(.18,.30,0),el=.30,er=.35),ss_='s2',hosts=False,sf=dict(angry=.12)); cu(SE,u,.20,.10,4.0,40,-.10,4.5,hand=.3); lights(head(SE),.80,-1,(1,.90,.70),(1,.84,.56),1.6); eyes(SE,(1,.86,.50),.45)
@sh(S_('k3')-.22)
def k3(t,u):   # the only question
    still_(t,'hush13'); k=ss(t,S_('k3')+.5,S_('k3')+1.2); duo13(t,av=B(t=(.10*k,0,0),h=(.02,0,0),l=(.25,.42,0),r=(.35,.42,0),el=.6,er=.7,a=(.14,.09),b=(-.12,.09)),ks='k3',af=dict(angry=.35,sad=.70,blink=0),aur=.4+.3*k); cu(FW,u,-.28,-.14,4.7,40,-.20,4.45,hand=.6+.8*k); lights(head(FW),.9,1,(1,.86,.64),(1,.58,.22),2.); eyes(FW,(1,.60,.14),.4)
@sh(S_('s3')-.24)
def s3(t,u):   # as one speaks to a child
    still_(t); duo13(t,B(t=(0,0,0),h=(.13,0,.06),l=(.16,.28,0),r=(.55,.22,0),el=.30,er=.9,a=(.03,.05),b=(-.03,.05)),ss_='s3',sf=dict(sad=.35),asp=.10); e=soft(u); shoot(V((-4.2+1.6*e,-8.8+.5*e,3.2+.2*e)),V((-.1,7,6.6)),30,hand=.5); lights(head(SE),1.05,1,(1,.90,.70),(1,.84,.56),2.); eyes(SE,(1,.86,.50),.3)
@sh(S_('v5')-.24)
def v5(t,u):   # he has waited longer than either of them
    k=ss(t,S_('v5')-.2,S_('v5')+.7); still_(t,'fldh',hell=1.); ranksD(t*.2,38,'stand',n=(33,48,0)); x=20-3.2*k; vk(t,walkp(3.2*k,3.2,.36,.1,.14) if k<.97 else HDN,x,2,gz(x,2),WE+.25,.9,wind=.9,glow=2.6,crown=1.3,angry=1.,blink=0); say(VK,t,'v5',lit=1,angry=1.,amp=1.25,blink=0); vsword(t,(.1,-.25,-.95)); abyssal(t,1.*k,3,.5); cu(VK,u,-.32,-.18,4.9,36,-.35,4.35,hand=1.6); lights(head(VK),1.05,1,(1,.68,.48),(1,.18,.06),2.6); eyes(VK,(1,.14,.04),.8); d2('embers',n=36,col=(1,.34,.10),k=1.7)
@sh(S_('s4')-.32)
def s4(t,u):   # he does not even turn his head
    still_(t); ranksD(t*.2,34,'stand',n=(22,48,0),bow=.45); vk(t,HDN,13.5,15,gz(13,15),WE-.35,.7,wind=.7,glow=2.2,crown=1.2,angry=1.,blink=0); vsword(t,(.1,-.25,-.95)); ser(t,B(t=(0,0,0),h=(.10,0,0),l=(.16,.28,0),r=(.18,.30,0),el=.30,er=.35),*SPX,0.,.55,-.15,'off','s4',sf_=0) if 0 else ser(t,B(t=(0,0,0),h=(.10,0,0),l=(.16,.28,0),r=(.18,.30,0),el=.30,er=.35),*SPX,0.,.55,-.15,'off',sayl='s4'); SBL.hide_render=True; p=head(SE); e=soft(u); shoot(p+V((-3.9+.5*e,-7.6,-.5)),p+V((2.5,1.5,-.35)),30,hand=.4); lights(p,.95,1,(1,.90,.70),(1,.60,.36),1.8); eyes(SE,(1,.86,.50),.3); d2('glow',head(VK),r=8,k=.3,col=(1,.14,.05))
# ================================================================ 6. the war stops
SI0=S_('@silence')
@sh(SI0)
def sil1(t,u):   # you could hear a feather
    still_(t,'hush13','div13',.5); d=4.5*ss(u,.05,.9); duo13(t,av=walkp(d,1.95,.34,.16,.02),asp=.6+.4*ss(u,.3,1.),ax=APX+V((0,d,0)),sw=None,aur=.5+.3*u); FE.drift(t,(0,-4,0),16,16,.42,.5,.9); e=soft(u); shoot(V((-37+3*e,-5,4.2)),V((-.5,-3.6,8.4)),19,hand=.5); lights((0,-9,6),1.1,-1,(1,.86,.62),(1,.62,.28)); 
AP2=APX+V((0,4.5,0)); AP2.z=gz(AP2.x,AP2.y)
@sh(S_('k4')-.14)
def k4(t,u): still_(t,'hush13'); duo13(t,av=AST,ks='k4',ax=AP2,af=dict(angry=.55,blink=0),asp=.95,aur=.7); cu(FW,u,.26,.12,5.3,38,-.55,4.3,hand=.6); lights(head(FW),.95,-1,(1,.86,.64),(1,.58,.22),2.2); eyes(FW,(1,.60,.14),.45)
SW1=S_('s5')-.30
DRW=B(t=(-.02,0,-.15),h=(.10,0,.05),l=(.18,.35,0),r=(1.25,.35,0),el=.35,er=.45,a=(.10,.06),b=(-.08,.06))
@sh(SW1)
def s5(t,u):   # the sword comes to his hand as if it had been called by name
    q=t-SW1; k=ss(q,0,.5); still_(t); r=duo13(t,track(q,[(0,SRS),(.45,DRW),(9,DRW)]),ss_='s5',ax=AP2,sw=None if k<.9 else (0,-.35,1),hosts=True); p=fist(SE,'R'); hit(t,SW1+.45,tuple(p),(1,.84,.46),5,1.); shock(RGB[2],t,SW1+.45,tuple(p),14,.6,(pi/2,0,0)); d2('rays',tuple(p),r=18,k=.5*ss(q,.4,.6)*(1-ss(q,1.,1.8)),col=(1,.88,.56)); k<.9 and d2('trail',tuple(SBL.matrix_world.translation),tuple(V(SPX)+V((-4.6,-.6,4))),w=.5,col=(1,.84,.46),k=k); cu(SE,u,-.34,-.20,6.2,38,-.55,4.2,hand=.5); lights(head(SE),.95,1,(1,.90,.70),(1,.84,.56),1.8); eyes(SE,(1,.86,.50),.4)
@sh(S_('k5')-.16)
def k5(t,u): k=ss(t,S_('k5')+1.2,E_('k5')); still_(t,'hush13'); duo13(t,av=B(t=(.06,0,0),h=(.14-.10*k,0,0),l=(.22,.42,0),r=(.25,.42,0),el=.5,er=.55,a=(.12,.09),b=(-.12,.09)),ks='k5',ax=AP2,af=dict(angry=.35+.3*k,sad=.3*(1-k),blink=.35*(1-k)),asp=.95,aur=.6+.3*k); cu(FW,u,-.24,-.12,4.6,40,-.20,4.45,hand=.5); lights(head(FW),.9,1,(1,.86,.64),(1,.58,.22),2.2); eyes(FW,(1,.60,.14),.3+.3*k)
EY0=S_('@eyes')
@sh(EY0)
def eyes1(t,u):   # something behind them wakes up
    k=ez(.10,.6,u); still_(t,'hush13','night',.7*k); duo13(t,av=AST,ax=AP2,af=dict(angry=.65+.2*k,blink=0,wide=.25*k),asp=.95,aur=.6,hosts=False); eyesign(t,1.2*k,FW); p=head(FW); shoot(p+V((-.25+.2*u,2.25,-.14)),p+V((0,0,-.12)),42,hand=.6+2.5*k); lights(p,.85-.3*k,1,(1,.86,.64),(1,.58,.22),2.2); goldeyes(1+.4*k); eyes(FW,(1,.62,.16),.25+.45*k); d2('grade',mode='drain',k=.3*k); d2('vignette',k=.6*k); d2('lines',p,k=.5*bump(u,.1,.2,.5,.8),col=(1,.80,.40)); hit(t,EY0+.12,tuple(p+V((0,.8,0))),GLD,3.,.5,(1,1,1))
@sh(S_('k6')-.10)
def k6(t,u):   # never again
    k=ss(u,.1,.8); still_(t,'hush13','night',.6); duo13(t,av=B(t=(.10+.05*k,0,0),h=(-.02,0,0),l=(.35,.60,0),r=(.35,.60,0),el=.8,er=.8,a=(.22,.12),b=(-.18,.12),ka=.15),ks='k6',ax=AP2,af=dict(angry=.85,sad=.25,blink=0,amp=1.1,wind=.6+1.2*k),asp=1.,aur=.8+.5*k); coil(t,.7*k); S2.hang(t,(AP2.x,AP2.y,0),9,9,.18,k,50,2.4); floorbolts(t,(AP2.x,AP2.y),11,int(6*k),k,GLD); cu(FW,u,-.10,.16,5.0,38,-.30,4.4,hand=.7+2*k); lights(head(FW),.9,1,(1,.86,.64),(1,.58,.22),2.4); eyes(FW,(1,.62,.16),.6+.5*k)
SWD=S_('@sword'); SUP=B(t=(-.06,0,-.05),h=(.02,0,0),l=(.35,.75,0),r=(2.95,.15,0),el=.3,er=.08,a=(.10,.07),b=(-.08,.07))
def heavenform(t,k): c=SPX+V((0,15,22)); DSC[2].set(t,tuple(c),24*ez(0,1,k),t*.16,1.5*min(1,k),.95*min(1,k),face=0); DSC[3].set(t,tuple(c+V((0,5,0))),37*ez(0,1,k),-t*.10,1.4*min(1,k),.55*min(1,k),face=0); [RKS13[i].set(t,tuple(c+V((cos(i*pi+t*.3)*31,2,sin(i*pi+t*.3)*18))),8*ez(0,1,k),t*.5,1.5,.8*min(1,k),face=0) for i in(0,1)]; swords(t,tuple(c-V((0,2,0))),17,k,14,0.,1.0); d2('glow',tuple(c),r=34*k,k=.34*k,col=(1,.78,.36)); d2('rays',tuple(c),r=60,k=.55*k,col=(1,.88,.56))
@sh(SWD)
def sword1(t,u):   # everything that heaven has, behind one man
    q=t-SWD; k=ez(.25,1.3,q); still_(t); ranksH(t*.3,-26,'stand',kn=True,n=(20,72,40)); r=ser(t,track(q,[(0,DRW),(.15,DRW),(.75,SUP,'x'),(9,SUP)]),*SPX,0.,1.,.10+.12*k,(0,-.10,-1) if 0 else (0,-.2,1) if q<.4 else (.0,-.9,.35) if 0 else (0,-.05,1) if q<.5 else (0,0,-1),wide=0.,angry=.2); p,d,tip=hold(SBL,SE,'R',(0,0,1),0.,.80,0.,(0,-.10,1)); heavenform(t,k); divine(t,1.,8.); d2('flare',tuple(tip),r=8*k,k=.95*k,col=(1,.90,.58)); column13(t,.5*k,(tip.x,tip.y),3.5,.7); goldbolts(t,(0,20),92,40,1.*k,4); shock(RGB[0],t,SWD+.75,tuple(SPX+V((0,0,.6))),60,1.2); e=soft(u); shoot(V((-3.5+2*e,-17.5+1.*e,1.5+SPX.z)),SPX+V((0,0,11.+2.5*e)),19,hand=.9+2*bump(q,.7,.8,1.1,1.6)); lights(head(SE),1.15,1,(1,.90,.70),(1,.84,.56),2.2)
PW0=S_('@power')
@sh(PW0)
def power1(t,u):   # everything that is left to him
    q=t-PW0; k=ez(.10,1.2,q); still_(t,'hush13','night',.55); setm(MV['gr13'],cx=AP2.x,cy=AP2.y,cr=26*k+.1,heat=1.7*k,gold=1.); fw(t,track(q,[(0,'guard'),(.45,'crouch'),(.9,B(t=(-.10,0,0),h=(-.10,0,0),l=(.55,.95,0),r=(.55,.95,0),el=.9,er=.9,a=(.35,.16),b=(-.35,.16),ka=.4,kb=.4,z=-.12)),(9,'open')]),*AP2,pi,sp=1.,fl=.15+.2*k,g=1.4,lit=1,angry=1.,open=.5*k,wind=1.+k,marks=7.,glow=1.+.8*k); nightaura(t,.55+.35*k,1.,b=1); nightribbons(t,tuple(AP2+V((0,-3.5,0))),.75*k,7.,15.,3,6.,.40,2.6); wingdust(t,1.3,1.,.07); sigil(t,AP2+V((0,0,.15)),9,k); backring(t,tuple(AP2+V((0,0,7.5))),11,k,pi); blacksmoke(t,tuple(AP2+V((0,-3,0))),.7*k); S2.hang(t,(AP2.x,AP2.y,0),13,13,.3,k,70,3.); floorbolts(t,(AP2.x,AP2.y),15,8,k,GLD); garcs(t,(AP2.x,AP2.y,AP2.z+1),8.,13.,int(2*k),.06); nblade(t,ss(q,.7,1.2),wd=(.62,.15,.78)); shock(RNK[0],t,PW0+.5,tuple(AP2+V((0,0,.5))),44,1.); shock(RGB[0],t,PW0+.56,tuple(AP2+V((0,0,.6))),58,1.1); e=soft(u); a=-.45+.8*e; shoot(V((AP2.x+sin(a)*15,AP2.y+cos(a)*15,2.4+AP2.z+.8*e)),AP2+V((0,0,6.4)),21,hand=1.4+3*bump(q,.4,.5,.9,1.4)); lights(head(FW),1.1,1,(1,.86,.62),(1,.56,.20),2.6); eyes(FW,(1,.62,.16),1.)
@sh(S_('x2')-.14)
def x2(t,u):   # only the first page
    still_(t,'hush13'); ranksD(t*.2,38,'stand',n=(22,48,0),bow=.4); vk(t,B(t=(0,0,0),h=(.02,0,.06),l=(.15,.42,0),r=(.2,.42,0),el=.35,er=.4,a=(.08,.13),b=(-.10,.13)),27.5,2.5,gz(27,2),WE,.5,wind=.6,glow=1.6,crown=1.,angry=.5,wide=.2,blink=0); vsword(t,(.1,-.25,-.95)); nyx(t,B(t=(0,0,.05),h=(.06,0,.10),l=(.25,.42,0),r=(1.15,.10,0),el=.55,er=1.75,a=(.12,.05),b=(-.14,.07)),24,-4.5,None,WE,.9,1.,sayl='x2',smile=.45*ss(u,.55,.9),wide=.2,amp=.7); cu(NX,u,-.28,-.14,4.8,38,-.30,4.45,ox=.25,hand=.5); lights(head(NX),.9,1,**VIL_); alight(0,head(NX)+V((-8,-3,4)),1700*(.7+.3*sin(t*9)),(1,.74,.34)); d2('embers',n=18,col=(.62,.22,1),k=1.)
LN0=S_('@launch'); LU=LN0+.42; LC=V((0,-3,24)); FZT=S_('@freeze')+.10
def path13(t):   # where the two are: straight at each other, upwards
    k=ei(LU,FZT,t,1.45); a=AP2.lerp(LC+V((-5.3,-.4,-5.6)),k); b=SPX.lerp(LC+V((5.5,.4,-5.0)),k); h=sin(pi*k)*3; return a+V((-9*sin(pi*k),0,h)),b+V((9*sin(pi*k),0,h)),k
def fly13(t,fz=0.,k_=None):
    a,b,k=path13(t); p=min(1,k*3); w_=ss(k,.72,1.); ya=lerp(pi,EA-.62*w_,p); yb=-lerp(0,EA-.66*w_,p); g=t>LU; AV_=track(t-LU,[(-9,'crouch'),(-.03,'crouch'),(.08,'fly','x'),(FZT-LU-.35,SKW),(FZT-LU-.06,SKW),(FZT-LU+.02,'punch','o'),(99,'punch')]); BV_=track(t-LU,[(-9,SRS),(-.03,SRS),(.08,B(t=(0,0,0),h=(.1,0,0),l=(.1,.5,0),r=(.8,.5,0),el=.2,er=.3,a=(-.05,.05),b=(-.2,.05),ka=.1,kb=.4),'x'),(FZT-LU-.35,'wind'),(FZT-LU-.06,'wind'),(FZT-LU+.02,'punch','o'),(99,'punch')])
    fw(t,AV_,a.x,a.y,a.z,ya,sp=.95,fl=.35-.5*bump(t,LU-.02,LU+.1,LU+.3,LU+.6)+.12*w_,lit=1,angry=1.,open=.7,wind=1.6,g=1.3,**(dict(pitch=(.62-.34*w_)*p) if g else {})); nblade(t,1.,wd=(.62,-.25,.72) if k>.75 else (-.5,0,.85)); hold(SBL,ser(t,BV_,b.x,b.y,b.z,yb,.95-.15*w_,.15+.2*w_,'off',angry=.35,**(dict(pitch=(.55-.33*w_)*p) if g else {})),'R',(0,0,1),0.,.80,0.,(-.66,-.25,.70) if k>.75 else (.5,0,.85)); return a,b,k
@sh(LN0)
def launch1(t,u):   # the ground cannot hold them
    q=t-LU; still_(t); setm(MV['gr13'],cx=0,cy=-3,cr=40*ez(0,.5,q)+.1,heat=1.6*(q>0)+.4,gold=1.); hosts13(t,bow=.5,kn=True); a,b,k=fly13(t); heavenform(t,1-ss(q,.0,.4)); [d2('warp',tuple(p_+V((0,0,5))),kind='pinch',r=16,k=1.*ss(q,-.4,0)*(q<0)) for p_ in(a,b)]; goldblow(t,LU,tuple(AP2+V((0,0,.6))),1.6,11); goldblow(t,LU+.02,tuple(SPX+V((0,0,.6))),1.6,11); [shock((RNK[0],RGB[0],RGB[2],RGB[3])[i],t,LU+.05*i,tuple((AP2,SPX)[i%2]+V((0,0,.6))),42+10*i,1.) for i in range(4)]; slabs(t,LU,tuple(AP2),(2.6,11),4.,46,1.); PK.blast(t,LU,tuple(AP2),24,1.5,1.3); PB.blast(t,LU,tuple(SPX),24,1.5,1.3); q>0 and (d2('trail',tuple(a+V((0,0,4))),tuple(AP2+V((0,0,1))),w=1.8,col=(1,.60,.16),k=1.),d2('trail',tuple(b+V((0,0,4))),tuple(SPX+V((0,0,1))),w=1.8,col=(1,.92,.66),k=1.)); q<0 and (nightaura(t,1.2),coil(t,1.)); wingdust(t,1.2,1.,.07); shoot(V((-30+1.5*u,-4.5,3.0)),V((0,-3,7.4+5*ss(q,0,.5))),20,hand=1.2+9*bump(q,0,.03,.3,.8)); lights((0,-3,7),1.3,-1,(1,.86,.62),(1,.70,.34)); q>0 and d2('speed',k=.6*(1-ss(q,.3,.7)))
@sh(A('@launch',.52))
def launch2(t,u):   # two lines that were always going to cross
    still_(t,'div13','blast',.35*u); a,b,k=fly13(t); ta=lambda s_:path13(t-s_); x=np.linspace(0,.55,24); RNH.set([[tuple(path13(t-s_)[0]+V((.9*cos(s_*30+t*20+j*2.1)*min(1,s_*6),.9*sin(s_*30+t*20+j*2.1)*min(1,s_*6),4))) for s_ in np.linspace(0,.55,40)] for j in range(4)],.50*(1-np.linspace(0,1,40))[None]**.6,t=t); RG.set([[tuple(path13(t-s_)[1]+V((.9*cos(s_*30-t*20+j*2.1)*min(1,s_*6),.9*sin(s_*30-t*20+j*2.1)*min(1,s_*6),4))) for s_ in np.linspace(0,.55,34)] for j in range(4)],.46*(1-np.linspace(0,1,34))[None]**.6,t=t); wingdust(t,1.2,1.,.07); hosts13(t,bow=.4,kn=True); c=(a+b)/2+V((0,0,5)); d2('glow',tuple(a+V((0,0,4))),r=9,k=.55,col=GLD); d2('glow',tuple(b+V((0,0,4))),r=9,k=.55,col=(1,.92,.66)); [d2('bolt',tuple(a+V((0,0,4))),tuple(b+V((0,0,4))),w=.16*k,col=((1,.70,.26),(1,.95,.80))[i%2],seed=i+int(t*22)*3,j=.12) for i in range(3)]; d2('warp',tuple(c),kind='pinch',r=30,k=.9*k); shoot(V((3-3*u,-38+6*u,10+8*u)),tuple(c*.6+(LC)*.4),24-0*u,hand=2.5+2*u,roll=.10*(1-u)); lights(tuple(c),1.5,1); d2('speed',k=.7); d2('lines',tuple(c),k=.5+.5*u,col=(1,.90,.66))
FZC=[FZT+1.55,FZT+2.65,FZT+3.65]   # the blow that does not land is looked at from four sides
def frz(t,eff=1.):   # a hand's width
    tt=min(t,FZT)+.035*max(0,t-FZT); q=t-FZT; fz=ss(q,0,.12); still_(t,'div13','night',.6*fz,isl=1.); hosts13(FZT,bow=.4,kn=True); a,b,k=fly13(tt); hp=LC+V((.1,-1.6,1.2)); wingdust(tt,1.,1.,.06)
    S2.hang(FZT+.1*q,(LC.x,LC.y+6,LC.z-14),15,26,.5,1.,60,5.); ONK.set(t*.6,tuple(hp),(.55+.06*q)*eff,.95); OG.set(t,tuple(hp),(.26+.05*q+.03*sin(t*9))*eff,1.); MPL.set(np.array(hp)+(MPL.u[:,:3]-.5)*np.array([44,30,34]),.050*(.4+MPL.u[:,5]))
    [d2('bolt',tuple(hp),tuple(hp+V((cos(a_)*(5+3*sin(i*2.)),.5,sin(a_)*(5+2*cos(i*1.7))))),w=.075*eff,col=((1,.72,.28),(1,.95,.80))[i%2],seed=i*7+int(t*6),j=.16) for i,a_ in enumerate(np.arange(6)*1.047+.3+.05*t)]; d2('flare',tuple(hp),r=(3.4+.7*q)*eff,k=.8,col=(1,.84,.46)); d2('warp',tuple(hp),kind='pinch',r=12,k=.5); d2('grade',mode='drain',k=.25*fz); d2('vignette',k=.45*fz); 0<=q<.14 and d2('flash',k=.5*(1-q/.14),col=(1,.95,.84)); return hp,q
def frw(t,e,R0,R1,a0,a1): hp,q=frz(t); RGB[0].set(t,tuple(hp+V((0,9,0))),(11+.8*q,)*2+(1.2,),.45,(pi/2,0,.1*q)); an=lerp(a0,a1,e); R_=lerp(R0,R1,e); shoot(V((LC.x+sin(an)*R_,LC.y-cos(an)*R_,LC.z-3.+3*e)),LC+V((0,0,-.9)),24,roll=.07*(1-2*e),hand=.35); lights(tuple(hp+V((0,-3,0))),1.2,1,(1,.90,.70),(1,.66,.30),2.2)
def frf(t,u,r,col,s,dz=0.): frz(t,.6); p=head(r); y=r.rotation_euler.z if r is SE else r.rotation_euler.z; f_=V((sin(y),-cos(y),0)); sd=V((cos(y),sin(y),0)); e=soft(u); shoot(p+f_*5.0+sd*s*(1.7-.8*e)+V((0,0,dz-.9+.3*e)),p+V((0,0,-.15)),36,roll=.06*s,hand=.45); lights(p,1.,1 if s>0 else -1,(1,.88,.66),col,2.4); eyes(r,(1,.62,.16) if r is FW else (1,.86,.50),.45); d2('petals',n=10,col=(1,.84,.50),k=.8)
@sh(S_('@freeze'))
def freeze(t,u): frw(t,soft(u),27,23,-.42,.10)
@sh(FZC[0])
def freeze2(t,u): frf(t,u,FW,(1,.56,.20),1)
@sh(FZC[1])
def freeze3(t,u): frf(t,u,SE,(1,.84,.56),.35,2.1)
@sh(FZC[2])
def freeze4(t,u): frw(t,ei(0,1,u,1.3) if 0 else u*u,22,17,.30,.05)
@sh(S_('@flash'))
def flash1(t,u):   # the brother and the brother
    tt=FZT+.18; q=t-S_('@flash'); still_(t,'div13','night',.6,isl=1.); a,b,k=fly13(tt); hp=LC+V((.15,-.6,2.6)); beastblow(t,S_('@flash'),tuple(hp),(0,-1,.1),1.6,1.6); clash13(t,S_('@flash'),hp,.5,1.,2.,False); ONK.set(t*3,tuple(hp),.9+34*u**2.2,1.); d2('flash',k=.85*bump(u,.22,.42,.46,.72),col=(1,.90,.62)); [d2('bolt',tuple(hp),tuple(hp+V((cos(x_)*26,0,sin(x_)*26))),w=.5,col=((1,.70,.24),(.06,.03,.01))[i%2],seed=i+int(t*24)*5,j=.16) for i,x_ in enumerate(np.arange(12)*.5236+t)]; d2('fade',k=ss(u,.80,.92)) ; shoot(V((LC.x+sin(.66)*21.5,LC.y-cos(.66)*21.5,LC.z+1.5)),LC+V((0,0,.6)),25,hand=4+8*u); d2('lines',tuple(hp),k=1.,col=(1,.84,.50)); lights(tuple(hp),2.,1)
HT['flash']=(S_('@flash'),'gold',9)
@sh(S_('@last'))
def last(t,u): show('none'); mood(t,'hush13'); d2('fade',k=1.); shoot((0,-52,2),(0,0,6),30)
@sh(S_('@end'))
def end(t,u): show('none'); mood(t,'hush13'); MGO.rise(t,(0,0,-20),22,44,.14,.10); MVI.rise(t,(0,0,-20),22,44,.10,.08); DSC[0].set(t,(0,2,8),15,t*.05,1.5*ss(u,.0,.3),.45,face=0); HRD[0].set(t,(0,1,8),8.4,-t*.07,1.5*ss(u,.05,.4),.40,face=0); shoot((0,-52,2),(0,0,6),30)
# ================================================================
SH.sort(key=lambda s:s[0]); SH[0]=(0.,SH[0][1])
for a,k in((BSTOP,.5),(SPL,2.2),(SPL+.34,1.5),(A('@split',.72)+.10,1.6),(BELL,1.6),(LAND,1.2),(FOOT,2.),(RO2,1.),(NX0+.05,1.1),(S_('c1'),.7),(ME0,2.2),(SPH_,1.5),*[(h,.9) for h in DUH],(GHT,2.4),(SHH,2.2),(ARL,.8),(BMH,2.4),(BLD,1.6),(BRO_,1.),(STH,2.3),(WG0+.35,1.),(TPV,.9),(SKH,2.4),(CRH_,2.),(CTO,1.6),(SE0+.5,1.),(TC0,2.4),(EY0+.12,.5),(SW1+.45,.7),(SWD+.75,1.2),(PW0+.5,1.3),(LU,2.),(FZT,.9),(S_('@flash'),2.4)): BEATS.append((a,k))
MA_('FZ2',FZC[0]); MA_('FZ3',FZC[1]); MA_('FZ4',FZC[2])
for k_,v_ in dict(BSTOP=BSTOP,SPL=SPL,SP2=A('@split',.72)+.10,PO2=A('@pour',.26),PO3=A('@pour',.50),PO4=A('@pour',.74),BELL=BELL,LAND=LAND,FOOT=FOOT,RO2=RO2,VK0=VK0,NX0=NX0,FA2=A('@face',.40),FA3=A('@face',.68),RA0=RA0,HD0=HD0,CG0=CG0,CG2=A('@charge',.42),CG3=A('@charge',.74),ME0=ME0,SP0=SP0,SPH=SPH_,DU=DUH,GA0=GA0,GHT=GHT,SH0=SH0,SHH=SHH,AR0=AR0,ARL=ARL,BM0=BM0,BMH=BMH,BM2=A('@beam',.66),WR0=WR0,WR2=A('@war',.24),WR3=A('@war',.46),WR4=A('@war',.74),RD0=RD0,BS0=BS0,BLD=BLD,BRO=BRO_,ST0=ST0,STH=STH,WG0=WG0,RB0=RB0,TPV=TPV,SK0=SK0,SKH=SKH,CRH=CRH_,CTO=CTO,CH4=A('@choice',.84),HU0=HU0,SE0=SE0,DE0=DE0,TC0=TC0,KN0=KN0,SI0=SI0,SW1=SW1,EY0=EY0,SWD=SWD,PW0=PW0,LN0=LN0,LU=LU,FZT=FZT,FL=S_('@flash')).items(): MA_(k_,v_)
