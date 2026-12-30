# every shot of the film, in order. run inside film7.py
r_=random.Random(41); _sp=[]
while len(_sp)<250:
    x,y=r_.uniform(-21.5,21.5),r_.uniform(-19,27)
    if math.hypot(x,y-2)<2.4 or math.hypot(abs(x)-14.5,y-9)<4.4 or (abs(x)<5 and y>25) or any(math.hypot(x-a,y-b)<2.3 for a,b,*_ in _sp): continue
    _sp.append((x,y,r_.uniform(0,6.28),0))
SQ=Crowd(_sp,1,'CrowdSquare'); _wk=np.random.default_rng(6).random((64,4)); WK=Crowd([(0,0,0,0)]*64,2,'CrowdStreet')
def square(t,joy=0.,face_=0.,clear=None):   # the people in the square. face_: how many have turned to the clock
    p=SQ.p.copy(); y=p[:,2]*(1-face_)+(pi+.12*np.sin(p[:,0]*3))*face_
    if clear: x0,y0,q=clear; m=np.hypot(p[:,0]-x0,p[:,1]-y0)<q; p[m,3]=-60
    SQ.set(t,joy,p,y,None,.35)
def limbs(r,H=None,w=1.):   # read a whole body, or lead it the share w of the way to one that was read
    B_=list(r.pose.bones); K=r.children[0].data.shape_keys.key_blocks[1:]
    if H is None: return [(b.rotation_euler.to_quaternion(),b.location.copy()) for b in B_],r.location.copy(),tuple(r.rotation_euler),[q.value for q in K]
    for b,(q,l) in zip(B_,H[0]): b.rotation_euler=b.rotation_euler.to_quaternion().slerp(q,w).to_euler(b.rotation_mode); b.location=b.location.lerp(l,w)
    r.location=r.location.lerp(H[1],w); r.rotation_euler=[a+((h-a+pi)%(2*pi)-pi)*w for a,h in zip(r.rotation_euler,H[2])]
    for q,v in zip(K,H[3]): q.value+=(v-q.value)*w
def melt(*M_,then=None):   # (moment, how long, who): where a shot changes from one pose to another, nobody jumps there in a single picture
    def deco(f):
        def g(t,u):
            on_=[(1-ss(t,a,a+d),a,R_) for a,d,R_ in M_ if a<=t<a+d]; old=[]
            for w,a,R_ in on_: f(a-1e-3,u); old+=[(r,limbs(r),w) for r in R_]
            D2.clear(); f(t,u); [limbs(r,h,w) for r,h,w in old]; old and then and (bpy.context.view_layer.update(),then(t))
        g.__name__=f.__name__; return g
    return deco
def walkers(t,y0=-34.,y1=-92.,keep=None,n=64):   # up one side of the street, down the other. keep: (y, how near) stays free for people with faces
    u=_wk; dn=u[:,0]<.5; sp=1.7+1.3*u[:,1]; L=y0-y1; d=(u[:,2]*L+t*sp)%L; y=np.where(dn,y0-d,y1+d); sd=np.where(dn,-1,1); q_=min(4.5,L/3.5); k_=np.clip(1-np.minimum(d,L-d)/q_,0,1); x=sd*(1.1+2.6*u[:,3]+6.2*k_**1.6); vx=sd*6.2*1.6*k_**.6/q_*np.where(d<L/2,-1,1)*(k_>0); z=np.zeros(64); z[n:]=-60
    if keep: z[np.abs(y-keep[0])<keep[1]]=-60
    WK.set(t,0,np.stack([x,y,z,z],1),np.arctan2(vx,np.where(dn,1.,-1.)),step=pi*t*sp/2.05,wave=.0)
def band(t,x=0.,y=33.,z=1.1,yaw=0.): fiddler(TO[3],t,x-3.4,y,yaw+.15,z); drummer(TO[6],t,x,y+.8,yaw,z); piper(TO[7],t,x+3.4,y,yaw-.15,z)
def three(t,theo=None,mira=None,niko=None,wrap=True):   # the three on the hill, as they wait
    seat(NI,t,0,turn(SIT,hz=.10*sin(t*.5),hx=-.04),smile=.18,sad=.15) if niko is None else niko()
    if mira is None: seat(MI,t,1,HOLD,.6,smile=.12,sad=.35,blink=.35); bpy.context.view_layer.update(); lay(PS[3],mid(MI)+V((0,.30,.25)),RZ(pi)@RX(-.55)@RZ(pi)@RZ(pi),.40)
    else: mira()
    if theo is None: a=t*3.1; seat(TH,t,2,turn(HOLD,tx=.08,hx=.30,ho=.08*sin(t*.9),el=1.0+.12*sin(a),er=1.0-.12*sin(a+.6)),.8,frown=.25,sad=.25); bpy.context.view_layer.update(); lay(WRAP,mid(TH)+V((.05*sin(a),.18,.18)),RZ(pi+.2*sin(a))@RX(.4*sin(a*1.3)),.8)
    else: theo()
    neck()
TB=(0.,BENCHY+4.3,gh(0,BENCHY+4.3)+.86)   # the stump that is a table
o0=S_('@open')
@sh(o0)
def a1(t,u):   # Everlight, tonight
    night(t); square(t); walkers(t); band(t); dol(u,(58,-122,50),(26,-84,33),(2,40,34),(0,48,30),26,hand=.6); d2('grade',mode='open'); d2('glow',(DIAL[0],DIAL[1]-3,DIAL[2]),r=16,k=.22,col=(1,.72,.36)); d2('fade',k=1-ss(t,0,.8))
@sh(o0+3.55)
def a2(t,u):   # children, and light on sticks
    night(t,STREET); q=t-o0-3.3; square(t,.05,0,(-5,-17,13)); band(t); x=-9.5+4.6*q
    for i,(r,dx,dy) in enumerate(((TO[8],0,0),(TO[11],-2.7,1.5),(TO[9],-5.0,-.4),(TO[10],-7.4,1.1))): X0=x+dx; stroll(r,t,(X0-4.6*t*0-60,-13.4+dy),(X0+60,-13.4+dy),0.,60.,True,smile=1,open=.6); run(r,pi*(X0+30)/(3.9*r['sc'])); lift(r,.07*abs(cos(pi*(X0+30)/(3.9*r['sc'])))); P(r,'armU.L',2.75+.15*sin(t*9+i),-.10); P(r,'armL.L',.1); P(r,'head',0,0,-.85)
    bpy.context.view_layer.update(); [F.spark(t,at(r,'armL.L',(1.51,-1.5,2.05)),1.0,30,i+1) for i,r in enumerate((TO[8],TO[11]))]; alight(0,at(TO[8],'armL.L',(1.51,-1.6,2.3)),420,(1,.66,.28))
    shoot((x+1.2-1.5*u,-24.2,3.5),(x-1.9,-11,4.3),29); warm((x-1,-13.4,2.6),.55); d2('grade',mode='open')
@sh(o0+6.6)
def a3(t,u):   # tonight's sky is still standing in a rack
    night(t,STREET); square(t,.05,0,(0,6,11.5)); band(t); lay(RACK,(-1.2,13.6,0),RZ(.08)); lay(RACK2,(5.6,17.8,0),RZ(-.3)); a=t*4.2
    stand(TO[13],t,-5.3,13.0,yw((-5.3,13.0),(-2.6,11.6)),B(t=(.30,0,.05*sin(a)),h=(.02,0,.1*sin(a*.5)),l=(1.25+.12*sin(a),-.12,0),r=(1.15-.15*sin(a),-.12,0),el=.5,er=.6+.2*sin(a),a=(.35,.12),b=(-.25,.12),ka=.4,kb=.35,z=-.08),smile=.6); stand(TO[15],t,2.9,12.6,yw((2.9,12.6),(1.2,9.8)),B(t=(-.04,0,0),h=(-.25+.1*sin(t*2),0,.35),l=(1.5+.1*sin(a*.7),.1,.5),r=(.5,-.05,0),el=.1,er=1.2),smile=.8,open=.3)
    dol(u,(5.0,-1.6,2.6),(3.4,-.6,3.0),(-.6,14,6.2),(-1.0,14,7.4),25); warm((-1.2,11.6,3),.8,-1); d2('grade',mode='open')
@sh(o0+8.9)
def a4(t,u):   # away from the noise, over the water
    night(t,moon=2.6); three(t); dol(u,(-34,-84,40),(-6.5,-158,28.5),(4,-172,20),(1.2,-187,22.6),28,hand=.6); d2('grade',mode='open'); e=ss(u,.55,.95); warm((0,-186.5,23),.55*e)
@sh(o0+12.5)
def a5(t,u):   # three, side by side
    night(t,BACK); three(t); dol(u,(-4.6,-167.4,24.6),(1.6,-167.6,24.2),(-1.2,-187,22.0),(-.1,-187,22.0),25); warm((0,-186.5,23),.95,-1); dust(t,(0,-184,20),9,8,.7); d2('grade',mode='open')
@sh(S_('@empty'))
def a6(t,u):   # and a green cushion nobody has sat on
    night(t,BACK); three(t,mira=lambda:(seat(MI,t,1,turn(HOLD,hz=-.75*ss(u,.15,.5),hx=.16,tz=-.12*ss(u,.15,.5)),.6,sad=.55,frown=.2,lookR=.5),bpy.context.view_layer.update(),lay(PS[3],mid(MI)+V((0,.30,.25)),RZ(pi)@RX(-.55),.40)))
    dol(u,(-6.4,-175.6,24.6),(.2,-178.4,23.8),(6.0,-186.2,22.2),(11.0,-188.4,22.45),34,46); warm((6,-186,21.6),.75,-1); alight(1,(14.6,-187.6,25.5),900,(1,.72,.40)); dust(t,(6,-184,20),6,6,.8); d2('grade',mode='open')
@sh(S_('@star'))
def a7(t,u):   # the oldest thing she owns
    night(t,('town','far','lake','land','hill','wild')); three(t); p=V(mid(MI))+V((0,.45,.62)); lay(PS[3],p,look((0,0,0),(.12*(1-u),.95,.22))@RZ(.05*sin(t*1.5)),.52); e=ei(0,1,u,1.7); c=p+V((.12*(1-u),.95,.22)).normalized()*lerp(4.3,.42,e); shoot(c,p.lerp(p+V((0,0,.0)),e),40,hand=.4,dof=p,fst=1.2); key(c+V((-1.5,1,2)),p,260,(1,.78,.48)); d2('grade',mode='open'); d2('leak',k=ss(u,.72,1.))
# ================================================================ 2. ten years ago
m0=S_('@mems')
def grass(x,y): return gh(x,y)
@sh(m0)
def b1(t,u):   # the first one up is the king of the hill
    golden(t,ALL); [setattr(o,'hide_render',True) for o in SETS['hill'] if o.name in('Bench7','HillRocks')]; q=t-m0; y=-157+6.0*q
    for r,dx,dy,sp in((KN,1.0,0,0),(KT,-2.0,1.6,1),(KM,2.6,2.8,2),(KL,-.6,4.2,3)): y_=-162.5-6.0*q+dy; x_=3.0+dx-.10*(y_+162)*-1; stroll(r,t,(x_,-120),(x_,-200),0.,0.,True); d=-120-y_; run(r,pi*d/(3.3*r['sc'])); put(r,x_,y_,gh(x_,y_),yaw=yw((0,0),(0,-1))); face(r,t,smile=1,open=.7 if r is not KL else .2)
    P(KN,'armU.L',2.7+.3*sin(t*11),.35); P(KN,'armL.L',.2); P(KT,'armU.L',1.6+.2*sin(t*9),.0); P(KT,'armU.R',1.6-.2*sin(t*9),.0); P(KT,'armL.L',.15); P(KT,'armL.R',.15); face(KT,t,wide=.5,open=.9); on(BOOK,KL,'armL.L',(1.50,-.62,2.35),RX(pi/2)@RZ(.3),.9)
    yk=-162.5-6.0*q; dol(u,(-4.0,yk-10.5,gh(-4,yk-10.5)+5.6),(-1.6,yk-10.5,gh(-2,yk-10)+5.0),(2.9,yk+1.5,gh(2,yk+2)+1.2),(2.9,yk+1.5,gh(2,yk+2)+1.1),23); warm((2,yk+1,gh(2,yk)+2),.5,1,(1,.80,.52),(1,.72,.40)); dust(t,(1,yk-3,gh(1,yk)-1),9,8,1.); d2('leak',k=1-ss(u,0,.28))
@sh(m0+2.35)
@melt((m0+2.65,.17,(KT,)),(m0+3.10,.20,(KN,KM,KL)))
def b2(t,u):   # he meant to do that
    golden(t); q=t-m0-2.35; x,y=1.2,-181.; z=gh(x,y); a=yw((0,0),(-.35,1)); f=ss(q,.30,.62); up=ss(q,1.15,1.62)
    if q<.30: run(KT,q*17); put(KT,x+1.6-4.6*q,y-1.5+4.4*q,z,yaw=a); face(KT,t,smile=1,open=.8)
    else: k=f*(1-up); pose(KT,(1-k)*np.array(alive(turn('stand',lx=-.25,lo=.35,rx=-.25,ro=.35,el=1.0,er=1.0,hx=-.25,hz=.35*sin((q-1.6)*3)),t,KT))+k*B(t=(-.12,0,0),h=(-.45,0,.1*sin(q*8)),l=(2.8,.35,0),r=(2.7,.35,0),el=.1,er=.1,a=(.25*(1-f)+.1,.2),b=(-.3,.2),ka=.6+.5*sin(q*9)*(1-up),kb=.4)); body(KT,x+.22-.35*ss(q,.3,.9),y-.18+.7*ss(q,.3,.9),z+.45*sin(pi*f)*(f<1)-2.0*(1-cos(1.45*k))-.1*k,a,1.45*k,sc=1.); face(KT,t,**(dict(wide=1,open=.8) if q<1.15 else dict(smile=.35,blink=.8,open=.25)))
    for r,px,py,s in((KN,-2.5,-184.4,1),(KM,.6,-185.6,1),(KL,3.6,-184.6,.4)): laugh(r,t) if q>.75 else pose(r,alive('stand',t,r)); put(r,px,py,gh(px,py),yaw=yw((px,py),(1,-178))); face(r,t,wide=1,open=.6) if q<.75 else face(r,t,smile=1,open=s*(.6+.35*sin(t*15+px)),blink=.6)
    d2('dust',(x,y+.8,z+.2),q=(q-.55)/.7,r=1.6) if .55<q<1.25 else None; shoot((-2.6+.6*u,-170.0,z+3.2),(.55,-182.6,z+2.35),28); warm((.6,-182,z+2),.55,1,(1,.80,.52),(1,.72,.40)); dust(t,(1,-181,z-1),8,7)
@sh(m0+4.75)
@melt((m0+5.47,.16,(KN,)),(m0+5.75,.16,(KT,)),then=lambda t:on(SKW,KN,'armL.R',(-1.51,-.28,2.05),RX(-.35),1.25))
def b3(t,u):   # one dumpling less
    golden(t); [setattr(o,'hide_render',True) for o in SETS['hill'] if o.name=='HillRocks']; q=t-m0-4.75; z=gh(0,-182); g=ss(q,.25,.62); fl=ss(q,.72,.9)
    x=1.2; ta=yw((0,0),(-.6,1)); no=q>.92; stand(KT,t,x,-181.6,ta,B(t=(.02,0,0),h=(-.12,0,-.5*(1-ss(q,.85,1.05))+.7*ss(q,.85,1.05)),l=(.3,.1,0),r=(1.25*(1-ss(q,.6,.8))+.5,.05,0),el=.4,er=.8),z,smile=.8*(not no),open=.3 if q<.85 else .8,wide=float(q>.85),angry=.5*(q>1.1)) if q<1.0 else (run(KT,(q-1.0)*15),put(KT,x-(q-1.0)*6.6,-181.4,z,yaw=yw((0,0),(-1,0))),P(KT,'armU.R',1.7,.0),P(KT,'armL.R',.1),face(KT,t,angry=.7,open=.9))
    if q<.72: stand(KN,t,x-2.35+.45*g,-182.6,yw((0,0),(1,.42)),B(t=(.30*g,0,0),h=(-.12,0,.1),l=(.2,.1,0),r=(1.75*g+.2,-.10,0),el=.4,er=.35,a=(.35,.05),b=(-.35,.05),ka=.5,kb=.3,z=-.10),z,smile=.9,wide=.3)
    else: run(KN,(q-.72)*17); put(KN,x-1.9-(q-.72)*6.4,-182.3,z,yaw=yw((0,0),(-1,.06))); P(KN,'armU.R',2.6,.2); P(KN,'armL.R',.2); face(KN,t,smile=1,open=.85)
    bpy.context.view_layer.update(); on(SKW,KN if q>.60 else KT,'armL.R',(-1.51,-.28,2.05),RX(-.35),1.25)
    for r,px,py in((KM,4.4,-184.4),(KL,6.0,-183.2)): laugh(r,t); put(r,px,py,gh(px,py),yaw=yw((px,py),(0,-180)))
    cx=(KN.location.x+KT.location.x)/2; shoot((cx+1.2-1.6*u,-170.6,z+3.3),(cx,-182,z+2.5),26); warm((cx,-182,z+2),.55,-1,(1,.80,.52),(1,.72,.40)); dust(t,(cx,-181,z-1),8,7)
@sh(m0+7.1)
def b4(t,u):   # the face you make when somebody says smile
    golden(t); q=t-m0-7.1; z=gh(0,-184); f=.95; k=ss(q,.45,.8)
    for i,(r,x,y,v,fc) in enumerate(((KN,-1.05,-184.0,turn('stand',ho=.25,rx=2.95,ro=.12,er=.1,lx=.4,lo=.2,el=.9),dict(blink=.55,smile=1,open=.9)),(KT,1.20,-184.0,turn('stand',ho=-.25,lx=.7,rx=.7,lo=.25,ro=.25,el=1.9,er=1.9),dict(wide=1,open=1,angry=.3)),(KL,3.40,-184.5,turn('stand',ho=.18,rx=2.6,ro=.1,er=.35),dict(smile=.9,lookL=1,open=.15)))): stand(r,t,x,y,yw((x,y),(0,-174)),turn(v,z=.10*abs(sin(t*6+i))),z if y>-185 else gh(x,y),**({a:b*k for a,b in fc.items()} if k>.02 else dict(smile=.8,open=.4)))
    stand(KM,t,-3.25,-183.6,yw((-3.25,-183.6),(-.2,-174)),turn('stand',ho=-.12,lx=2.6,lo=.35,el=.3,rx=.3,ro=.1,er=1.2),gh(-3.25,-183.6),smile=1,open=.35,blink=.6*k); bpy.context.view_layer.update(); d2('photo',k=1.) if q>1.18 else None; flash7(t,m0+7.1+1.16,(-1.5,-179,z+3),.8)
    shoot((-.5+.3*min(q,1.18),-172.6,z+2.35),(.05,-184.2,z+2.6),22.5,hand=0 if q>1.18 else .7,roll=.05); warm((0,-184,z+2),.6,1,(1,.80,.52),(1,.72,.40))
def ring4(t,ps,**k):   # four children round the stump
    for r,x,y in ps: pass
@sh(m0+9.15)
def b5(t,u):   # the artist at work
    golden(t); x,y=.5,-184.2; z=gh(x,y); pose(KL,alive(B(t=(.14,0,0),h=(.38,0,.04*sin(t*2)),l=(.50,-.25,0),r=(.62+.05*sin(t*13),-.22+.06*sin(t*9),0),el=.75,er=.80+.06*sin(t*13),a=(1.50,.32),b=(1.50,.32),ka=.9,kb=.9),t,KL)); put(KL,x,y,z-1.5*KL['sc'],yaw=yw((0,0),(.12,1))); face(KL,t,smile=.45,blink=.3)
    for r,px,py,q_ in((KN,-2.5,-184.9,.26),(KM,-.9,-186.4,.20),(KT,2.4,-185.0,.36)): stand(r,t,px,py,yw((px,py),(0,-182.6)),B(t=(q_+.03*sin(t*2+px),0,0),h=(.20,.08*sin(t*1.7+px),.05),l=(.35,.12,0),r=(.4,.12,0),el=.5,er=.5,a=(.12,.05),b=(-.1,.05)),gh(px,py),smile=.9,open=.35*max(0,sin(t*7+px*3)))
    bpy.context.view_layer.update(); p=mid(KL)+V((0,.25,-.20)); lay(BOOK,p,RZ(pi)@RX(-1.02),.95); lay(DRAW,p+V((0,-.03,.09)),RZ(pi)@RX(-1.02),.95); lay(PEN,fist(KL,'R')+V((0,.12,.10)),RX(.5)@RY(.2*sin(t*13)),.9)
    shoot((-1.6+.8*u,-173.9,z+4.4),(0,-184.8,z+2.0),29); warm((0,-184,z+2),.6,-1,(1,.80,.52),(1,.72,.40)); dust(t,(0,-183,z-1),7,6)
@sh(S_('@draw'))
def b6(t,u):   # here. so that nobody forgets
    golden(t); q=t-S_('@draw'); z=gh(0,-184); g=ss(q,.45,1.0); stand(KL,t,0,-185.2,yw((0,0),(0,1)),B(t=(.05,0,0),h=(.18*(1-g)-.05,0,0),l=(.70+.45*g,-.28,0),r=(.70+.45*g,-.28,0),el=.9-.65*g,er=.9-.65*g),gh(0,-185.2),smile=.6,open=0)
    for r,px,py in((KN,-2.7,-184.0),(KM,2.7,-184.2),(KT,-1.1,-187.2)): stand(r,t,px,py,yw((px,py),(0,-185)),B(t=(.08,0,0),h=(.10,.05*sin(t+px),0),l=(.5+.5*g*(r is KM),.02,0),r=(.5+.5*g*(r is KM),.02,0),el=.7,er=.7),gh(px,py),smile=.9)
    bpy.context.view_layer.update(); p=mid(KL)+V((0,.22,-.10)); lay(DRAW,p,look((0,0,0),(-.15,1,.25)),1.05); q<.5 and lay(BOOK,p+V((0,-.16,-.12)),look((0,0,0),(-.25,1,.55)),.95); shoot((-1.0+.4*u,-175.4,z+3.5),(.05,-185,z+2.2),27); warm((0,-184.4,z+2),.55,1,(1,.80,.52),(1,.72,.40)); dust(t,(0,-183,z-1),6,6)
@sh(S_('yl')-.2)
def b7(t,u):   # the quiet one asks
    golden(t); z=gh(0,-185); stand(KL,t,0,-185.2,pi,B(t=(.04,0,.05*sin(t)),h=(.04,.05*sin(t*1.3),.08*sin(t*.9)),l=(.58,-.28,0),r=(.58+.12*talk(t,'yl'),-.28,0),el=.75,er=.75),z); say(KL,t,'yl',smile=.35,sad=.35); bpy.context.view_layer.update(); lay(DRAW,mid(KL)+V((0,.12,-.30)),RZ(pi)@RX(-.7),.8)
    for r,px,py in((KN,-2.0,-183.2),(KM,2.1,-183.0)): stand(r,t,px,py,yw((px,py),(0,-185)),turn('stand',hx=-.02),gh(px,py),smile=.6)
    cu(KL,u,-.16,.12,5.3,44,.15,3.95); warm(head(KL),.5,1,(1,.82,.56),(1,.72,.40)); dust(t,(0,-184,z),6,5)
@sh(S_('yn')-.12)
def b8(t,u):   # a hundred is not a number, it is a promise
    golden(t); z=gh(0,-184); j=abs(sin((t-S_('yn'))*7))*.35*(t<E_('yn')); stand(KN,t,-.9,-183.8,yw((-.9,-183.8),(-.6,-176)),B(t=(-.08,0,0),h=(-.12,0,.08*sin(t*5)),l=(2.75,.3,0),r=(2.75,.3,0),el=.15,er=.15,a=(.15,.1),b=(-.1,.1)),gh(-.9,-183.8)+j); say(KN,t,'yn',smile=1,amp=1.)
    for r,x,y in((KM,1.15,-185.0),(KT,3.0,-184.4),(KL,-3.4,-185.0)): laugh(r,t); put(r,x,y,gh(x,y),yaw=yw((x,y),(-.6,-176)))
    shoot((.3-.6*u,-172.4,z+2.8),(-.2,-184.4,z+2.8),24.5); warm((0,-184,z+2),.6,-1,(1,.80,.52),(1,.72,.40)); dust(t,(0,-183,z-1),7,6)
def stack(t,rs,c,rad,z,up,ang0=0.,k=.0):   # everybody's hand on everybody's hand
    for i,r in enumerate(rs): a=ang0+i*pi/2; s=r['sc']; x,y=c[0]+cos(a)*rad,c[1]+sin(a)*rad; stand(r,t,x,y,yw((x,y),c),B(t=(.20-.25*up,0,.10),h=(.22-.45*up,0,0),l=(.15,.12,0),r=(1.38+.95*up,-.72+.35*up,0),el=.35,er=.06),gh(x,y)+0*z+.12*up*abs(sin(t*9)),smile=1,open=.3+.6*up)
@sh(S_('@hands'))
def b9(t,u):   # four hands
    golden(t); q=t-S_('@hands'); z=gh(0,-184); up=ss(q,1.30,1.60); go=ss(q,.0,.45)
    for i,(r,x,y) in enumerate(((KL,2.35,-183.3),(KT,.92,-184.3),(KN,-.92,-184.3),(KM,-2.35,-183.3))):   # one after the other, over the stump
        g=ss(q,.10+.16*i,.38+.16*i); arm=(.92*g*(1-up)+.2,-.50*g*(1-up)+.05*up,0); far_=(.25+2.65*up,.12+.05*up,0); inn=dict(l=arm,r=far_) if x>0 else dict(r=arm,l=far_)
        stand(r,t,x*(1-.06*g),y,yw((x,y),(0,-181.0 if abs(x)>1.5 else -178.5)),B(t=(.16*g*(1-up)-.06*up,0,0),h=(.20*g*(1-up)-.22*up,0,0),el=.25,er=.25,z=.10*up*abs(sin(t*9+i)),**inn),gh(x,y),smile=1,open=.3+.6*up)
    e=soft_(u); shoot((-1.3+1.6*e,-173.0+.3*e,z+5.0),(0,-183.4,z+2.1),30); warm((0,-183.4,z+2.4),.6,1,(1,.82,.56),(1,.72,.40)); dust(t,(0,-183,z),6,6); d2('leak',k=ss(u,.80,1.))
soft_=lambda u:u*u*(3-2*u)*.5+u*.5
@sh(S_('@back'))
def c1(t,u):   # the same star, the same hand
    night(t,BACK); q=t-S_('@back'); lk=ss(q,1.6,2.3); three(t,mira=lambda:(seat(MI,t,1,turn(HOLD,hx=.30-.34*lk,hz=.15*lk),.7,smile=.15+.55*ss(q,1.2,2.2),sad=.45,blink=.35*(1-lk)),bpy.context.view_layer.update(),lay(PS[3],mid(MI)+V((0,.34,.30)),RZ(pi)@RX(.25+.1*sin(t)),.42))); cu(MI,u,.34,.16,5.4,42,.35,4.1); warm(head(MI),.75,1); d2('leak',k=1-ss(u,0,.22)); d2('grade',mode='open'); dust(t,(2,-184,20),6,7,.8)
# ================================================================ 3. one more celebration
f0=S_('@fest'); GX,GY=1.7,-61.
def pack7(t,r=None,k=1.): on(PILE,r or TH,'torso',(0,-1.62,2.18+.05*sin(t*7)),RY(.05*sin(t*5)),1.0)
CARRY=B(t=(-.07,0,0),h=(-.02,0,0),l=(1.12,-.20,0),r=(1.12,-.20,0),el=.55,er=.55)
@sh(f0)
def d1(t,u):   # down the old street
    night(t,STREET,.95); q=t-f0; y=-58.5-2.9*q; walkers(t,-30,-55,None); band(t); arms_=lambda r,*a:(P(r,'armU.L',*a[0]),P(r,'armL.L',a[1]),P(r,'armU.R',*a[2]),P(r,'armL.R',a[3]))
    for r,x,dy in((NI,-.3,0),(MI,2.6,.6),(TH,-3.9,.5)): stroll(r,0,(x,0),(x,-200),0,-(y+dy)); face(r,t,smile=.9,open=.35*max(0,sin(t*6+x)))
    arms_(NI,(1.05+.2*sin(t*5),.1),.9,(.7,.35+.25*max(0,sin(t*4))),.8); P(NI,'head',0,0,.35*sin(t*1.5)); arms_(TH,(.9+.2*sin(t*5),-.1),.9,(2.5+.25*sin(t*6),.5),.4); P(TH,'head',-.12,0,-.45+.2*sin(t*2)); P(MI,'head',-.1,0,-.35); P(MI,'armU.L',1.1,-.3); P(MI,'armL.L',1.2); neck(); [stroll(TO[i],t,p,q_,2.2,ph) for i,p,q_,ph in((0,(4.6,-60),(4.6,-90),1.),(1,(-4.6,-92),(-4.6,-50),13.))]; [vendor(TO[i],t,x_,y_,a_) for i,x_,y_,a_ in((4,-8.1,-58,pi/2),(5,8.0,-48.5,-pi/2))]
    shoot((.9-1.2*u,y-14.0,4.0),(-.2,y+3,5.1),27); warm((0,y,3.4),.7,1); d2('grade',mode='fest')
@sh(S_('@food'))
def d2_(t,u):   # one of everything, please
    night(t,STREET,.95); q=t-S_('@food'); walkers(t,-36,-52,None); tr=bump(q,1.0,1.15,1.3,1.6); pose(TH,alive(turn(CARRY,tx=-.07+.35*tr,to=.07*sin(t*4)+.1*tr,a=0) if 0 else turn(CARRY,tx=-.07+.38*tr,to=.07*sin(t*4)+.12*tr),t,TH)); put(TH,-1.7+.5*ss(q,.9,1.3),-59.6,0,yaw=yw((-1.7,-59.6),(.2,-70))); face(TH,t,smile=1 if tr<.3 else 0,open=.8,wide=.4+tr); bpy.context.view_layer.update(); pack7(t); vendor(TO[4],t,-7.9,-58,pi/2+.2); P(TO[4],'armU.R',1.5,-.2); P(TO[4],'armL.R',.2); stand(NI,t,2.1,-57.8,yw((2.1,-57.8),(-1.5,-62)),turn('stand',lx=.5,el=1.2,rx=.4,er=1.),smile=1,open=.55+.4*sin(t*14)); stand(MI,t,4.6,-59.3,yw((4.6,-59.3),(-1.5,-62)),turn('stand',lx=1.3,lo=-.3,el=1.7),smile=1,open=.3); neck()
    shoot((1.7-.6*u,-72.3,5.3),(-.3,-59,4.0),34); warm((-1,-60,3.6),.75,-1); d2('grade',mode='fest')
def thrower(r,t,q,x=GX,y=GY,wild=0): w=ss(q,.10,.55); g=ss(q,.62,.78); f=ss(q,.95,1.5); v=B(t=(-.22*w+.60*g-.30*f,0,-.55*w+.95*g-.35*f),h=(.10*w-.1*g,0,.5*w-.8*g+.3*f),l=(1.3*w-.9*g,.15,0),r=(-.75*w+2.6*g*(1-f)+.4*f+3.0*w*(1-g)*.0,.25*(1-g),0),el=.3,er=1.5*w*(1-g)+.15,a=(.35*w-.1*g,.08),b=(-.35*w-.15*g+.3*f,.08),ka=.3*w,kb=.25*w,z=-.05*w); stand(r,t,x,y,pi/2,v)
def tgt(t,k=1.): MV['target'].rotation_euler=(0,.18*sin(t*3)*k,-pi/2)
def stallcast(t,niko=None,theo=None,mira=None):
    vendor(TO[5],t,8.4,-63.0,-pi/2+.3,1.); walkers(t,-30,-48,None); niko and niko(); theo and theo(); mira and mira(); neck()
@sh(S_('@miss'))
@melt((S_('@miss')+1.2,.18,(TH,)))
def d3(t,u):   # easy
    night(t,STREET,.95); q=t-S_('@miss')
    def ni(): thrower(NI,t,q); face(NI,t,**(dict(angry=.35,smile=.5) if q<1.05 else dict(wide=.9,open=.5,sad=.5)))
    def th(): (laugh(TH,t),put(TH,-2.2,-58.4,0,yaw=yw((-2.2,-58.4),(4,-64)))) if q>1.2 else stand(TH,t,-2.2,-58.4,yw((-2.2,-58.4),(5,-62.5)),turn('stand',lx=.4,el=1.1),smile=.7)
    stallcast(t,ni,th,lambda:stand(MI,t,1.2,-56.0,yw((1.2,-56.0),(3.5,-62)),turn('stand',lx=.9,lo=-.3,el=1.3,rx=.9,ro=-.3,er=1.3),smile=.8)); tgt(t); bpy.context.view_layer.update(); p0=V(fist(NI))
    if q<.70: lay(BALL,p0)
    elif q<1.6: k=(q-.70); a=V((GX+1.1,GY-.6,4.8)); b=V((8.2,GY-1.75,5.2)); lay(BALL,a.lerp(b,min(1,k/.32))+V((-2.2*max(0,k-.32),0,-9*max(0,k-.32)**2+.9*sin(min(1,k/.32)*pi))))
    0<=q-1.02<.12 and d2('burst',(8.2,GY-1.75,5.2),r=.7,col=(1,.9,.6),core=(1,1,1),seed=3,k=.5); shoot((6.6-.5*u,-69.4,4.7),(2.6,-60.4,4.6),24); warm((2.5,-61.5,3.8),.8,1); d2('grade',mode='fest')
@sh(S_('@dare'))
def d4(t,u):   # you, then
    night(t,STREET,.95); q=t-S_('@dare'); stand(NI,t,GX,GY,yw((GX,GY),(-2.4,-59.4)),B(t=(.08,0,.1),h=(-.02,0,0),l=(.15,.15,0),r=(1.55*ss(q,.0,.22)+.05*sin(t*18),-.05,0),el=.9,er=.05,a=(.12,.1),b=(-.12,.1)),smile=.5,angry=.45,open=.6*abs(sin(t*9))); laugh(TH,t); put(TH,-2.6,-59.2,0,yaw=yw((-2.6,-59.2),(3.,-63))); q>.7 and face(TH,t,wide=1,open=.4); stand(MI,t,-4.6,-62.4,yw((-4.6,-62.4),(0,-60)),turn('stand',lx=1.4,lo=-.3,el=1.6),smile=1,open=.4); walkers(t,-30,-50); neck(); shoot((2.2+.3*u,-73.0,4.7),(-.9,-60,4.1),34); warm((-.5,-60,3.8),.75,-1); d2('grade',mode='fest')
@sh(S_('@fail'))
def d5(t,u):   # the ball goes up. the ball comes down
    night(t,STREET,.95); q=t-S_('@fail'); bonk=1.62
    def th(): w=ss(q,.05,.45); a=q*13*(q<.62); g=ss(q,.60,.76); b=bump(q,bonk,bonk+.05,bonk+.12,bonk+.5); stand(TH,t,GX,GY,pi/2,B(t=(-.25*w+.55*g*(1-ss(q,1.0,1.3))+.18*b,.05*sin(q*9),-.6*w*(1-g)+.5*g*(1-ss(q,1.,1.3))),h=(-.35*ss(q,1.0,1.25)*(1-b)+.35*b,0,.2*sin(q*5)*(q>1)),l=(1.2*w*(1-ss(q,1.0,1.3)),.2,0),r=((2.6+.8*sin(a))*w*(1-g)+2.2*g*(1-ss(q,1.0,1.4)),.3,0),el=.3,er=.4,a=(.4*w*(1-g),.12),b=(-.3*w,.12),ka=.4*w*(1-g)+.25*b,kb=.25*b,z=-.12*b)); face(TH,t,**(dict(angry=.8,smile=.6,open=.5) if q<.95 else dict(wide=1,open=.35) if q<bonk else dict(blink=.9 if q<bonk+.35 else .0,open=.6,sad=.6)))
    stallcast(t,lambda:stand(NI,t,-2.2,-58.4,yw((-2.2,-58.4),(4,-63.5)),turn('stand',lx=.6,el=1.4,rx=.5,er=1.2),smile=.7,wide=.5*(q>.9),open=.7*(q>1.7)),th,lambda:stand(MI,t,1.4,-55.6,yw((1.4,-55.6),(2.4,-62)),turn('stand',lx=1.0,lo=-.3,el=1.3,rx=1.,ro=-.3,er=1.3),smile=.8,open=.4*(q>1.6))); tgt(t); bpy.context.view_layer.update()
    if q<.66: lay(BALL,fist(TH))
    else: k=q-.66; T_=bonk-.66; a=V((GX-.2,GY-.8,5.9)); b=V((GX+.05,GY,5.75)); w=min(1,k/T_); p=a.lerp(b,w)+V((0,0,4*5.0*w*(1-w))); k2=max(0,k-T_); lay(BALL,p+V((-2.4*k2,-1.5*k2,3.0*k2-10*k2*k2)))
    0<=q-bonk<.14 and d2('burst',(GX,GY-.3,5.9),r=.9,col=(1,.86,.4),core=(1,1,1),seed=5,k=.6); q>bonk+.05 and d2('stars',(GX,GY,6.1),q=q-bonk,r=.9); shoot((6.6-.5*u,-69.4,4.7),(2.6,-60.4,5.2),24); warm((2.5,-61.5,3.8),.8,1); d2('grade',mode='fest')
def after(t,**k): vendor(TO[5],t,8.4,-63.0,-pi/2+.3,1.); walkers(t,-30,-48); tgt(t)
@sh(S_('t1')-.18)
def t1(t,u):
    night(t,STREET,.95); after(t); stand(TH,t,-.2,-61.,yw((-.2,-61),(-.4,-72)),B(t=(-.06,0,.06*sin(t)),h=(-.08,.05,.10*sin(t*2.2)),l=(.60,-.42,0),r=(.60,-.42,0),el=1.15,er=1.10,a=(.08,.12),b=(-.08,.12))); say(TH,t,'t1',angry=.35,frown=.25,blink=.35); stand(NI,t,-3.7,-59.6,yw((-3.7,-59.6),(-.5,-62)),turn('stand',lx=.5,el=1.4),smile=.8,open=.1); stand(MI,t,3.5,-59.4,yw((3.5,-59.4),(0,-62)),turn('stand',lx=1.4,lo=-.3,el=1.6),smile=1); neck(); shoot((.8-.4*u,-72.0,4.9),(-.2,-60.8,4.4),33); warm((0,-61,4),.8,1); d2('grade',mode='fest')
@sh(S_('k1')-.06)
def k1(t,u):
    night(t,STREET,.95); after(t); q=t-S_('k1'); stand(NI,t,-1.6,-60.6,yw((-1.6,-60.6),(1.2,-67.5)),B(t=(.10+.05*sin(t*11),0,.10),h=(-.10+.04*sin(t*11),0,-.12),l=(.85,-.25,0),r=(1.35+.12*sin(t*9),.25,.35),el=1.6,er=.25,a=(.08,.12),b=(-.08,.12))); say(NI,t,'k1',smile=1,blink=.35*(sin(t*4)>.3)); stand(TH,t,2.7,-61.2,yw((2.7,-61.2),(-1.5,-64.5)),B(l=(.60,-.42,0),r=(.60,-.42,0),el=1.15,er=1.10,h=(0,0,.1)),frown=.4,angry=.5); shoot((-1.0+.5*u,-73.2,4.8),(.7,-60.8,4.4),30); warm((-1,-61,4),.8,-1); d2('grade',mode='fest')
@sh(S_('t2')-.05)
def t2(t,u):
    night(t,STREET,.95); after(t); q=t-S_('t2'); stand(TH,t,1.0,-61.,yw((1,-61),(-.6,-70)),B(t=(-.08,.05*sin(t*8),.12*sin(t*6)),h=(-.12,.08*sin(t*7),.15*sin(t*5)),l=(2.2+.35*sin(t*11),.45,0),r=(1.45,.75,.4),el=.5,er=.05,a=(.12,.14),b=(-.12,.14),z=.10*abs(sin(t*8)))); say(TH,t,'t2',wide=.8,angry=.4,amp=1.); laugh(NI,t); put(NI,-2.7,-60.2,0,yaw=yw((-2.7,-60.2),(-.4,-70))); laugh(MI,t); put(MI,-5.0,-59.2,0,yaw=yw((-5,-59.2),(-.4,-70))); neck(); MV['target'].location.x=7.9; MV['target'].location.y=-61+.5*sin(t*6); shoot((-.6+.4*u,-73.6,4.9),(-.2,-60.4,4.3),33); warm((0,-61,4),.8,1); d2('grade',mode='fest')
c0=S_('@cel')
@sh(c0)
def d6(t,u):   # dancing with people whose names they do not know
    night(t,STREET,.95); walkers(t,-26,-40); band(t,0,-48.5,0.,0); ps=((TO[2],-3.6,-54.5,.4),(TO[12],3.7,-55.2,-.4),(TO[13],-4.0,-60.6,1.),(TO[0],4.2,-61.6,-1.)); [dance(r,t,x,y,a,i*1.57) for i,(r,x,y,a) in enumerate(ps)]; dance(TH,t,-1.9,-60.2,.1,.6,1.15); dance(NI,t,1.7,-59.4,-.1,2.3); dance(TO[8],t,-.2,-56.8,0,.2); [stroll(TO[i],t,p,q,3.6,ph,True,smile=1,open=.6) for i,p,q,ph in((9,(-5,-52),(5,-52),2.),(11,(5,-65.0),(-5,-65.5),2.5)) if 0]; stand(MI,t,4.4,-57.6,-.4,turn('stand',lx=1.35+.3*sin(t*13),lo=-.38,rx=1.35-.3*sin(t*13),ro=-.38,el=1.,er=1.),smile=1,open=.4); neck(); e=soft_(u); a=lerp(-.20,.24,e); shoot((sin(a)*15,-59-cos(a)*15.5,6.2),(0,-57.5,4.3),26); warm((0,-59,3.6),.75,1); CF.set(t,(0,-60,0),7,13,.12,.5); d2('grade',mode='fest')
@sh(c0+2.9)
def d7(t,u):   # something hot, something sweet
    night(t,STREET,.95); walkers(t,-44,-60); q=t-c0-2.9; vendor(TO[4],t,8.7,-36.4,-pi/2,.5); stand(TO[10],t,4.0,-39.7,yw((4.0,-39.7),(6.2,-38.2)),B(t=(-.06,0,0),h=(-.22,0,0),l=(1.75,-.1,0),r=(1.75,-.1,0),el=.35,er=.35,z=.12*abs(sin(t*8))),smile=1,open=.6); steam(t,6.7,-37.9,3.6,1.1); dol(u,(-2.8,-38.9,4.9),(-2.0,-38.3,4.6),(7.0,-37.9,3.3),(7.0,-37.7,3.3),27); warm((6,-38,3.2),.65,-1); d2('grade',mode='fest')
def posing(t): stand(NI,t,-2.6,-59.4,yw((-2.6,-59.4),(2.6,-67)),B(t=(0,.10,0),h=(0,.16,0),l=(1.45,.55,0),r=(2.6,.4,0),el=.35,er=.3,a=(.1,.12),b=(-.1,.12)),smile=1,open=.6); stand(TH,t,1.0,-59.0,yw((1.,-59),(2.6,-67)),turn(CARRY,ho=-.14,to=-.06),smile=1,wide=.4,open=.9,blink=.0); bpy.context.view_layer.update(); pack7(t)
@sh(c0+4.6)
def d8(t,u):   # hold it. hold it
    night(t,STREET,.95); q=t-c0-4.6; walkers(t,-72,-92,None,40); t0=c0+4.6+1.15; k=snap(MI,t,t0,.5,-67.6,yw((.5,-67.6),(-.8,-59.6)),k0=.75); neck(k); flash7(t,t0,(.3,-66.2,4.7),.8); posing(t); stroll(TO[9],t,(-9,-72.5),(9,-72.5),2.4,3.,smile=1); shoot((-1.6+.9*u,-52.2,8.3),(-.35,-64.6,3.2),24); warm((.4,-65.4,3.8),.75,-1); d2('grade',mode='fest')
@sh(c0+5.95)
def d8b(t,u):   # this is the one she will keep
    night(c0+5.95,STREET,.95); walkers(c0+5.95,-30,-50); posing(c0+5.95); shoot((1.6,-71.4,4.9),(-.7,-59.4,3.9),26,hand=0); warm((0,-60,3.8),1.0,-1); d2('photo',k=1.); d2('grade',mode='fest')
@sh(c0+6.75)
def d9(t,u):   # somebody could not wait for midnight
    night(t,STREET,.9); walkers(t,-20,-44,None,40)
    for r,x,v in((NI,-.1,turn('stand',lx=1.5,lo=.75,el=.3,rx=2.2+.05*sin(t*3),ro=.15,er=.1,hx=-.30)),(MI,3.3,turn('stand',lx=.9,lo=-.3,el=1.4,rx=.9,ro=-.3,er=1.4,hx=-.32,ho=.10)),(TH,-3.7,turn(CARRY,hx=-.34))): stand(r,t,x,-70.4,pi,v,smile=1,open=.35)
    bpy.context.view_layer.update(); pack7(t); neck(); dol(u,(1.2,-83.8,5.2),(-.6,-82.2,5.0),(-.2,-60,10.5),(0,-60,11.6),25); warm((0,-71,4),.4,1); d2('grade',mode='fest')
q0=S_('@fourth')
@sh(q0)
def d10(t,u):   # the fourth star
    night(t,STREET,.85); q=t-q0; walkers(t,-30,-52,None,44); f=ss(q,.55,1.15); stand(MI,t,0,-66.,yw((0,0),(.10,-1)),B(t=(.04,0,0),h=(.32,0,0),l=(.78,-.30,0),r=(.78,-.30,0),el=.80,er=.80),smile=.35,sad=.35,blink=.3); bpy.context.view_layer.update(); p=V(mid(MI))+V((0,-.42,.52)); lay(PS[3],p,look((0,0,0),(.16,-.95,.42))@RZ(pi*f)@RY(.03*sin(t*2)),.50); shoot(p+V((.30-.10*u,-1.95+.15*u,.80)),p+V((0,0,.05)),38,dof=p,fst=1.0); key(p+V((-1.5,-1.8,2.2)),p,330,(1,.80,.52)); d2('grade',mode='fest')
@sh(q0+2.15)
def d11(t,u):   # and the hill, dark, over there
    night(t,('town','far','land','hill','wild','lake'),.85); q=t-q0-2.15; lk=ss(q,.15,.65); stand(MI,t,0,-88.,yw((0,0),(-.25,-1)),B(t=(.02,0,0),h=(.26-.32*lk,0,.12*lk),l=(.72,-.30,0),r=(.72,-.30,0),el=.80,er=.80),smile=.3,sad=.55); bpy.context.view_layer.update(); lay(PS[3],V(mid(MI))+V((0,-.30,.40)),look((0,0,0),(0,-.80,.60))@RZ(pi),.42); neck(); walkers(t,-40,-76,None,44); cu(MI,u,-.46,-.34,6.2,40,.1,4.1); warm(head(MI),.75,1); d2('grade',mode='reun',k=.5)
# ================================================================ 4. the unexpected visitor
l0=S_('@lio'); LW=B(t=(.02,0,0),h=(0,0,0))
def liowalk(t,p,q,d,look_=0.,up=0.,**f):   # hands on the straps of his bag
    L=math.dist(p,q); e=d/L; x,y=lerp(p[0],q[0],e),lerp(p[1],q[1],e); ph=pi*d/2.15; walk(LI,ph,.50); P(LI,'armU.L',.30,-.18); P(LI,'armU.R',.30+.10*sin(ph),-.18); P(LI,'armL.L',1.55); P(LI,'armL.R',1.50); P(LI,'head',.02-up,0,look_); put(LI,x,y,gh(x,y),yaw=yw(p,q)); lift(LI,.04*abs(cos(ph))-.025); face(LI,t,**f); return x,y
@sh(l0)
def e1(t,u):   # one more face in the crowd
    night(t,STREET,.95); q=t-l0; walkers(t,-16,-40.5); liowalk(t,(.5,-40),(.5,-90),4+2.0*q,.25*sin(t*.9),.05,smile=.1); [stroll(TO[i],t,p,q_,1.9,ph,smile=.8) for i,p,q_,ph in((0,(3.6,-70),(3.6,-36),12.),(1,(-3.4,-36),(-3.4,-74),17.),(14,(-2.2,-76),(-2.2,-40),9.),(12,(4.8,-38),(4.8,-76),20.))]; dol(u,(2.4,-71,8.6),(1.2,-65.5,6.4),(.3,-44,4.9),(.4,-49,4.3),30); d2('grade',mode='reun',k=.6)
@sh(l0+2.35)
def e2(t,u):   # he remembers where everything is
    night(t,STREET,.95); q=t-l0-2.35; x,y=liowalk(t,(.4,-56),(.4,-96),1.9*q,.55*sin(q*1.5-.4),.14,smile=.22,sad=.25); walkers(t,-24,-51); [stroll(TO[i],t,p,q_,1.9,ph,smile=.8) for i,p,q_,ph in((15,(-3.7,-68),(-3.7,-40),1.),)]; shoot((2.1-.9*u,y-9.6,4.2),(x,y,4.1),35); warm((x,y,4.2),.8,1); d2('grade',mode='reun',k=.6)
CX=(-1.7,-91.0)
def corner(t,q,**f): stand(LI,t,*CX,yw(CX,(1.4,-98.5)),B(t=(.03,0,0),h=(.10,.04*sin(t),.05*sin(t*.8)),l=(.30,-.18,0),r=(.30,-.18,0),el=1.55,er=1.50),**f)
def cornercam(u): dol(u,(5.4,-100.0,4.5),(4.6,-99.6,4.3),(-1.9,-93.0,3.0),(-1.9,-93.0,3.0),29)
@sh(l0+4.5)
def e3(t,u):   # this corner
    night(t,STREET,.95); corner(t,u,smile=.15,sad=.45,blink=.12); walkers(t,-40,-82,None,40); cornercam(u*.3); warm((-1.7,-91,4.2),.7,1); d2('grade',mode='reun',k=.6)
@sh(l0+5.35)
def e4(t,u):   # it has not moved an inch in ten years
    golden(t,STREET); q=t-l0-5.35; w=CX
    for i,(r,ph,rr) in enumerate(((KN,0,2.35),(KT,-2.0,2.5),(KM,-4.1,2.3))): a=2.5*q+ph+4.4; x,y=w[0]+cos(a)*rr,w[1]+sin(a)*rr; run(r,pi*(a*rr)/(3.0*r['sc'])); put(r,x,y,0,yaw=yw((0,0),(-sin(a),cos(a)))); face(r,t,smile=1,open=.8); P(r,'head',0,0,.35); i==1 and (P(r,'armU.L',1.0,.0),P(r,'armU.R',1.0,.0))
    stand(KL,t,*w,yw(w,(1.4,-98.5))+.35*sin(q*3),B(t=(-.03,.06*sin(q*8),0),h=(-.08,.08*sin(q*4),0),l=(1.2,.5,0),r=(1.2+.3*sin(q*8),.5,0),el=.5,er=.5,a=(.1,.06),b=(-.1,.06)),.18*abs(sin(q*8)),smile=1,open=.6); cornercam(.3+u*.4); dust(t,(-1.5,-95,0),7,7); warm((-1.7,-95,2.4),.5,1,(1,.80,.52),(1,.72,.40))
@sh(l0+7.05)
def e5(t,u):   # he smiles, and goes on
    night(t,STREET,.95); corner(t,u,smile=.2+.6*ss(u,.1,.6),sad=.3); walkers(t,-40,-82,None,40); cornercam(.7+u*.3); warm((-1.7,-91,4.2),.7,1); d2('grade',mode='reun',k=.7)
def bz(y): return .30+.9*sin(pi*min(1,max(0,((-100.7-y)/1.7)/20)))*(y>-136)
def stairs(t,d,**f):   # over the bridge, up the path
    y=-104-d; ph=pi*d/2.15; walk(LI,ph,.50); P(LI,'armU.L',.30,-.18); P(LI,'armU.R',.30,-.18); P(LI,'armL.L',1.55); P(LI,'armL.R',1.50); put(LI,-.6,y,bz(y),yaw=0); lift(LI,.04*abs(cos(ph))-.025); face(LI,t,**f); return y
@sh(l0+7.9)
def e6(t,u):   # boots on old stone
    night(t,STREET,.95); q=t-l0-7.9; x,y=liowalk(t,(.4,-80),(.4,-120),2.0*q); shoot((4.4-.4*u,y-3.8,.85),(x,y-.3,1.05),38,hand=.5); walkers(t,-40,-70,None,40); warm((x,y,1.2),.55,1); d2('grade',mode='reun',k=.7)
@sh(l0+9.25)
def e7(t,u):   # out of the light, toward three small lamps
    night(t,('town','lake','hill','wild','land')); q=t-l0-9.25; three(t); y=stairs(t,3+2.1*q); shoot((1.9-.8*u,y+9.8,6.0),(1.0,-150,14.2),30); d2('grade',mode='reun',k=.8); warm((-.6,y,4),.45,1)
s0=S_('@climb'); LP_=(14.7,-185.0)
def atsign(t,v,yaw=None,**f): stand(LI,t,*LP_,yw(LP_,(SIGN[0],SIGN[1]+1)) if yaw is None else yaw,v,**f)
@sh(s0-.7)
def e8(t,u):   # the paint is new. the words are not
    night(t,BACK); atsign(t,B(t=(.02,0,0),h=(.03,.05*ss(u,.3,.8),0),l=(.30,-.18,0),r=(.30,-.18,0),el=1.55,er=1.50)); dol(u,(20.3,-178.4,25.4),(19.2,-179.0,25.0),(16.0,-190,22.9),(16.2,-190,22.9),31); warm((16,-188,23),.65,-1); dust(t,(16,-187,20),7,7,.8); d2('grade',mode='reun')
@sh(s0+.75)
def e9(t,u):   # folded and unfolded a hundred times
    night(t,BACK); atsign(t,B(t=(.05,0,0),h=(.32,0,0),l=(1.25,-.22,0),r=(1.25,-.22,0),el=.25,er=.25)); bpy.context.view_layer.update(); a=LI.rotation_euler.z; fw_=V((sin(a),-cos(a),0)); p=V(mid(LI))+fw_*.45+V((0,0,.10)); c=p+fw_*1.25+V((0,0,2.35)); lay(DRAW,p,look(p,c),1.30); shoot(c+V((.12-.25*u,0,0)),p+V((0,0,.05)),25,hand=.5,dof=p,fst=1.4); key(c+V((-1,1,1.5)),p,360,(1,.80,.54)); d2('grade',mode='reun')
hs=S_('k2')
@sh(hs-.95)
def f1(t,u):   # a step in the grass
    night(t,BACK); k=ss(t,hs-.55,hs-.08); three(t,niko=lambda:(seat(NI,t,0,turn(SIT,hz=-.85*k,hx=-.02,tz=-.38*k,lx=.62+.2*k),.6,wide=.55*k),say(NI,t,'k2',wide=.85*k,sad=.35*k,amp=.7))); seat(TH,t,2,turn(HOLD,hz=-.30*k,hx=.25-.3*k),.6,wide=.5*k); dol(u,(3.4,-175.4,24.1),(2.4,-176.2,23.9),(-1.2,-187,22.7),(-1.5,-187,22.8),34); warm(head(NI),.8,-1); d2('grade',mode='reun')
@sh(S_('@hush'))
def f2(t,u):   # nobody breathes
    night(t,BACK); stand(LI,t,15.8,-187.2,yw((15.8,-187.2),(4,-185.5)),B(t=(.02,0,0),h=(.02,.03,0),l=(.55,.02,0),r=(.95,-.18,0),el=.5,er=.9),smile=.15,sad=.55); bpy.context.view_layer.update(); lay(DRAW,fist(LI,'R')+V((-.35,.15,.10)),look((0,0,0),(-1,.3,.3)),.95); dol(u,(1.7,-183.6,24.3),(3.6,-184.1,24.1),(15.4,-187.4,22.9),(15.6,-187.3,23.0),33); warm((15.8,-187,23.4),.75,-1); dust(t,(14,-186,20),8,8,1.); d2('grade',mode='reun')
@sh(S_('m1')-.45)
def f3(t,u):   # she is on her feet before she knows it
    night(t,BACK); q=t-S_('m1')+.45; k=ss(q,.0,.45); x,y=SEATS[1]; a=pi-.95*k; seat(NI,t,0,turn(SIT,hz=-.95,tz=-.45),.5,wide=.8,open=.25); seat(TH,t,2,turn(SIT,hz=-.55),.6,wide=.9,open=.35); v=np.array(HOLD)*(1-k)+B(t=(.03,0,0),h=(-.04,0,-.25),l=(.72,-.28,0),r=(.35,.05,0),el=1.25,er=.35)*k; pose(MI,alive(v,t,MI,.6)); z=gh(x,y); put(MI,x,lerp(y-.25,y+1.15,k),lerp(z+.86-1.5*MI['sc'],z,k),yaw=a); say(MI,t,'m1',wide=.8,sad=.6); neck(); dol(u,(5.8,-175.6,24.5),(5.0,-176.2,24.3),(1.7,-186.2,23.2),(1.6,-186.0,23.5),37); warm(head(MI),.8,1); d2('grade',mode='reun')
@sh(S_('o1')-.35)
def f4(t,u):   # the smile they know
    night(t,BACK); stand(LI,t,15.8,-187.2,yw((15.8,-187.2),(4,-183.8)),B(t=(.02,0,.04*sin(t*.9)),h=(.02,.08,0),l=(.35,.05,0),r=(.90,-.18,0),el=.4,er=.9)); say(LI,t,'o1',smile=.55+.2*ss(u,.6,.9),sad=.6); bpy.context.view_layer.update(); lay(DRAW,fist(LI,'R')+V((-.35,.15,.10)),look((0,0,0),(-1,.3,.3)),.95); cu(LI,u,.22,.06,5.5,43,.10,4.15); warm(head(LI),.85,1); dust(t,(14,-185,20),7,8,1.); d2('grade',mode='reun')
h0=S_('@hug'); HC_=V((13.6,-187.2,0)); HIT=h0+1.72
HUG=B(t=(.10,0,0),h=(.02,-.22,.25),l=(1.42,-.34,0),r=(1.42,-.34,0),el=.55,er=.55,a=(.10,.06),b=(-.18,.06)); HUGL=B(t=(-.02,0,0),h=(.04,-.24,.20),l=(1.12,-.30,0),r=(1.12,-.30,0),el=.75,er=.75,a=(.12,.06),b=(-.12,.06))
def pair(t,q,rock=1.):   # q: since they met
    b=.55*math.exp(-q*3)*sin(q*9)*(q>0); s=.07*sin(t*2.3)*rock; n=V((cos(s),sin(s),0)); v=turn(HUG,tx=.10+.10*b,to=.05*sin(t*2.3)); w=turn(HUGL,tx=-.02-.16*b,to=-.05*sin(t*2.3)); pose(NI,alive(v,t,NI)); pose(LI,alive(w,t,LI)); w_=V((-n.y,n.x,0))*.40; a=HC_-n*.64+w_; c=HC_+n*.64-w_; put(NI,a.x,a.y,gh(a.x,a.y),yaw=yw(a,c)); put(LI,c.x,c.y,gh(c.x,c.y),yaw=yw(c,a)); face(NI,t,smile=1,sad=.35,blink=.75,open=.35+.3*sin(t*12)*(q>.4)); face(LI,t,smile=.9,sad=.55,blink=.7,open=.15)
@sh(h0)
@melt((h0+.22,.15,(NI,)))
def f5(t,u):   # ten metres have never been so long
    night(t,BACK); q=t-h0; x0=-.4; ST_=.22; T_=HIT-h0-ST_; k=min(1,max(0,(q-ST_)/T_)); e=.22*k+.78*k**1.5; x=lerp(x0,HC_.x-.9,e); y=lerp(-184.6,HC_.y,ss(k,0,.7)); d=x-x0; seat(TH,t,2,turn(SIT,hz=-.6,lx=1.1,rx=1.1),.6,wide=1,open=.8); stand(MI,t,1.95,-185.6,pi-.95,B(t=(.03,0,0),h=(-.04,0,-.2),l=(1.5,-.36,0),r=(1.5,-.36,0),el=1.55,er=1.55),smile=.7,sad=.8,wide=.4,open=.4); neck()
    if q<ST_: pose(NI,alive(B(t=(.35,0,-.3),h=(-.2,0,-.2),l=(-.4,.1,0),r=(.6,.1,0),el=.6,er=.6,a=(.5,.05),b=(-.4,.05),ka=.7,kb=.5,z=-.2),t,NI)); put(NI,x,y,gh(x,y),yaw=pi/2)
    else: run(NI,pi*d/3.9); put(NI,x,y,gh(x,y),yaw=yw((0,0),(1,-.14))); lift(NI,.07*abs(cos(pi*d/3.9))); o=ss(k,.72,.95); o and (P(NI,'armU.L',1.3*o,.55*(1-o*.6)),P(NI,'armU.R',1.3*o,.55*(1-o*.6)),P(NI,'armL.L',.6),P(NI,'armL.R',.6))
    face(NI,t,smile=1,sad=.6,open=.8,wide=.3); stand(LI,t,HC_.x+.75,HC_.y,-pi/2,B(t=(-.03,0,0),h=(0,0,0),l=(.5+.7*ss(k,.6,.95),.25,0),r=(.5+.7*ss(k,.6,.95),.25,0),el=.4,er=.4),smile=.9,sad=.5,open=.3)
    cx=x+min(2.4,(HC_.x+.75-x)/2); shoot((cx+.9-.8*u,-171.6,24.5),(cx,-186.4,23.0),26); warm((x+1,y,23.2),.75,1); dust(t,(cx,-185,20),9,8,1.); d2('speedw',k=.35*bump(q,.35,.6,1.2,1.6)); d2('grade',mode='reun')
GRP=((MI,-1.55,-1.45,.72),(TH,1.62,-1.50,-.78))
def group(t,q,lift_=0.,arr=99.):   # four again
    pair(t,q)
    for r,dx,dy,b in GRP: x,y=HC_.x+dx,HC_.y+dy; pose(r,alive(B(t=(.16,.06*sin(t*2.1),0),h=(-.02,.20 if r is MI else -.20,0),l=(1.35,.10,0),r=(1.35,.10,0),el=.45,er=.45,a=(.12,.06),b=(-.12,.06)),t,r)); put(r,x,y,gh(x,y)+(.10*abs(sin(t*7)) if r is TH else 0),yaw=yw((dx,dy),(0,.1))); face(r,t,**(dict(smile=1,sad=.7,blink=.6,open=.2) if r is MI else dict(smile=1,open=.75+.2*sin(t*11),blink=.35)))
    neck()
@sh(HIT)
def f6(t,u):   # there
    night(t,BACK); q=t-HIT; pair(t,q); k=min(1,q/1.5); x=lerp(3.4,HC_.x-1.55,ss(k,0,1)); y=lerp(-185.8,HC_.y-1.45,ss(k,0,1)); d=math.hypot(x-3.4,y+185.8); q<1.5 and (walk(MI,pi*d/2.6,.8),put(MI,x,y,gh(x,y),yaw=yw((3.4,-185.8),(HC_.x-1.5,HC_.y-1.4))),P(MI,'armU.L',1.5,-.3),P(MI,'armL.L',1.5),face(MI,t,smile=.8,sad=.8,open=.4)); neck(); a=lerp(-1.02,-.66,soft_(u)); shoot((HC_.x-sin(a)*11.2,HC_.y+cos(a)*11.2,24.7),(HC_.x,HC_.y,23.4),33); warm((HC_.x,HC_.y,23.4),.85,1); dust(t,(HC_.x,HC_.y,20),7,8,1.4,.07); d2('glow',(HC_.x,HC_.y-1,24),r=7,k=.30*math.exp(-q*1.2)+.10,col=(1,.72,.38)); d2('grade',mode='reun')
@sh(HIT+1.5)
def f7(t,u):   # and Theo does nothing slowly
    night(t,BACK); q=t-HIT; k=(t-HIT-1.5)/.72; group(t,q)
    if k<1.35:   # he runs in, and what is left of the run melts into the hug
        w=ss(k,1,1.35); H=limbs(TH); k_=min(k,1); x=lerp(HC_.x+1.62-9.5*0+8.0,HC_.x+1.62,k_); y=lerp(HC_.y-5.0,HC_.y-1.5,k_); run(TH,pi*(1-k_)*2.2); put(TH,x,y,gh(x,y),yaw=yw((8,-5),(1.6,-1.5))); P(TH,'armU.L',1.5,.8); P(TH,'armU.R',1.5,.8); P(TH,'armL.L',.2); P(TH,'armL.R',.2); face(TH,t,smile=1,open=1,wide=.4); k>=1 and (limbs(TH,H,w),neck())
    b=math.exp(-max(0,k-1)*2.6)*(k>1); a=lerp(-.40,.12,soft_(u)); shoot((HC_.x-sin(a)*12.6,HC_.y+cos(a)*12.6,24.5),(HC_.x+.15*b*sin(t*30)*.3,HC_.y-.6,23.0),33); warm((HC_.x,HC_.y,23.4),.9,-1); dust(t,(HC_.x,HC_.y,20),7,8,1.6,.07); d2('grade',mode='reun')
w0=S_('@whole')
@sh(w0)
def f8(t,u):   # faces
    night(t,BACK); c=HC_; ps=((NI,-1.35,-.15,.30),(LI,1.35,-.15,-.30),(MI,-3.75,-1.0,.55),(TH,3.85,-1.0,-.55)); q=t-w0
    for r,dx,dy,b in ps: v={NI:turn('stand',rx=1.05,ro=.75,er=.4,lx=.5,hz=-.35,z=.04*abs(sin(t*9))),LI:turn('stand',lx=.4,rx=.5,er=.9,hx=.05,ho=.08),MI:turn('stand',rx=2.05,ro=-.62,er=1.65,hx=.10,lx=.4),TH:turn('stand',lx=1.6+.2*sin(t*9),lo=.4,rx=1.6,ro=.7,er=.6,z=.10*abs(sin(t*8)))}[r]; x,y=c.x+dx,c.y+dy; stand(r,t,x,y,pi-b,v,**{NI:dict(smile=1,open=.55+.35*sin(t*13),sad=.3),LI:dict(smile=.85,sad=.45),MI:dict(smile=.9,sad=.65,blink=.55),TH:dict(smile=1,open=.8)}[r])
    neck(); a=lerp(.16,-.16,soft_(u)); shoot((c.x-sin(a)*15,c.y+cos(a)*15,24.3),(c.x,c.y-.5,22.9),32); warm((c.x,c.y,23.4),.9,1); dust(t,(c.x,c.y,20),8,8,1.4,.07); d2('grade',mode='reun')
@sh(w0+2.25)
def f9(t,u):   # the green cushion
    night(t,BACK); q=t-w0-2.25; k=ss(q,.35,1.05); x,y=SEATS[3]; a=pi+.42; v=np.array(PO['stand'],float)*(1-k)+np.array(SIT)*k; v[0]+=.45*sin(pi*k); pose(LI,alive(v,t,LI,.6)); z=gh(x,y); put(LI,x-sin(a)*(.25-1.1*(1-k)),y+cos(a)*(.25-1.1*(1-k)),lerp(z,z+.86-1.5,k),yaw=a); face(LI,t,smile=.5+.4*k,sad=.35,blink=.8 if .9<q<1.05 else 0); seat(MI,t,1,turn(SIT,hz=-.55,tz=-.15),.8,smile=1,sad=.3,open=.15); seat(NI,t,0,turn(SIT,hz=-.6,tz=-.2,lx=.8+.15*sin(t*5)),.8,smile=1,open=.4+.3*sin(t*10)); seat(TH,t,2,turn(SIT,hz=-.6),1.,smile=1,open=.3); neck(); dol(u,(-1.6,-173.8,24.0),(.6,-172.4,24.3),(4.4,-186,21.9),(2.6,-186.4,22.1),35,32); warm((4.5,-186,22.4),.85,-1); dust(t,(4,-184,20),7,7,1.2,.06); d2('grade',mode='reun')
# ================================================================ 5. the countdown
g0=S_('@sit')
def four(t,vs={},**k):   # everyone in his own place
    for i,r in enumerate(FOUR): d=dict(vs.get(r,{})); v=d.pop('v',None); a=t*1.7+i*2.1; on_=ss(sin(a),.1,.6); v=turn(SIT,hz=(-.5,0.45*sin(t*.8),-.45,.45)[i]*(.6+.4*sin(t*.7+i)),lx=.62+.7*on_*(.6+.4*sin(t*7+i)),el=.75+.3*on_) if v is None else v; seat(r,t,i,v,1.,**(d or dict(smile=.9,open=.55*on_*abs(sin(t*8+i)))))
    neck()
def stars4(t,n=4,k=1.): [lay(PS[i],(TB[0]-.72+.48*i,TB[1]+.10*(i%2),TB[2]+.04+(0 if i<n else 9)),RZ(pi+(.25,-.15,.1,-.2)[i])@RX(-pi/2),.33) for i in range(4)]
@sh(g0)
def g1(t,u):   # four paper stars
    night(t,BACK); q=t-g0; d=1-ss(q,.35,.95); lb=ss(q,1.15,1.6); stars4(t,3); four(t); c=V(TB); x=TB[0]+1.9; pose(LI,alive(B(t=(.42,0,0),h=(.15,0,0),l=(.3,.1,0),r=(1.30+.25*d+.95*lb,.02+.5*lb,0),el=.4,er=.25,a=(.5,.1),b=(-.2,.1),ka=.8,kb=.6,z=-.25),t,LI,.4)); put(LI,x+.4,TB[1]+1.2-.35,gh(x,TB[1])+.0,yaw=yw((x+.4,TB[1]+.85),(TB[0]+.5,TB[1]))); face(LI,t,smile=.7); bpy.context.view_layer.update(); f_=V(fist(LI,'R')); p=V((TB[0]+.72,TB[1]+.10,TB[2]+.045)); lay(PS[3],p.lerp(f_+V((0,0,-.05)),d),RZ(pi-.2)@RX(-pi/2+.5*d),.33); shoot((c.x-2.5+.35*u,c.y+1.9,c.z+4.6),(c.x+.05,c.y+.02,c.z+.1),36); key(c+V((-2,3,4)),c,420,(1,.80,.52)); warm((0,-186,22.4),.3); d2('grade',mode='reun',k=.8)
@sh(g0+2.1)
def g2(t,u):   # ten years in four minutes
    night(t,BACK); four(t); stars4(t); a=lerp(-.62,.62,soft_(u)); shoot((sin(a)*17.4,-185.6+cos(a)*17.4,24.4),(0,-186.2,22.6),22.5); warm((0,-186,22.8),.85,1); dust(t,(0,-184,20),9,8,1.,.05); d2('grade',mode='reun',k=.7)
@sh(g0+5.6)
def g3(t,u):   # the town they grew up in
    night(t,ALL); LK={r:dict(v=turn(SIT,hz=z,hx=-.05,rx=rx,ro=.25,er=.15),smile=.8) for r,z,rx in((NI,-.15,1.55),(MI,.12,.6),(TH,-.2,.6),(LI,.2,.6))}; four(t,LK); stars4(t); square(t); dol(u,(1.6,-201.5,26.6),(-.8,-199.4,26.0),(0,-60,28),(0,-60,30),24); warm((0,-187,23),.4,-1); d2('grade',mode='reun',k=.6)
p0=S_('@faces'); PQ=(E_('@faces')-p0)/4
def portrait(i,r,a0,a1,s,**kw):
    @sh(p0+i*PQ)
    def f(t,u): night(t,BACK,.95); four(t,{r:dict(v=turn(SIT,hz=.10*sin(t*1.1),ho=.05*sin(t*.9),hx=-.03),smile=.35+.65*ss(u,.15,.6),**kw)}); cu(r,u,a0,a1,5.0,43,.10,4.2); warm(head(r),.9,s); dust(t,(r.location.x,-184,20),6,8,1.,.05); d2('grade',mode='reun',k=.7)
    f.__name__='p%d'%i; SH[-1]=(SH[-1][0],f); return f
portrait(0,NI,-.30,-.10,1); portrait(1,MI,.30,.10,-1,sad=.25); portrait(2,TH,-.16,.10,1,open=.35); portrait(3,LI,.22,-.02,-1,sad=.40)
b0=S_('@chime')
def bells(t,k=1.): [setattr(o,'rotation_euler',(.0,(.42 if i else .34)*sin((t-b0)*4.6+i*1.4)*k,0)) for i,o in enumerate(MV['bells'])]
@sh(b0)
def g4(t,u):   # the old clock clears its throat
    night(t,STREET,1.,tlamp=1.); bells(t,ss(t,b0,b0+.4)); square(t,.12,1.,(3.0,-13,6.5)); [cheers(TO[i],t,x,y,pi,i,h=.35) if i in(8,10) else stand(TO[i],t,x,y,pi+dy,turn('stand',hx=-.30,rx=2.2 if i in(13,) else .5,er=.3,lx=.4)) for i,x,y,dy in((13,-1.4,-9.5,.15),(12,2.6,-9.6,-.1),(8,4.4,-10.6,0),(1,6.0,-9.0,-.3),(10,-3.4,-11.4,0))]; dol(u,(2.0,-19.8,3.6),(.4,-18.6,4.2),(0,40,26),(0,40,31),25); d2('grade',mode='mid',k=.6)
n0=S_('@count')
def cnt(k): return sh(n0+10-k)
UPV=lambda t,i=0:B(t=(-.06,.05*sin(t*6+i),0),h=(-.12,0,.1*sin(t*3+i)),l=(2.6+.2*sin(t*12+i),.25,0),r=(2.6-.2*sin(t*12+i),.25,0),el=.2,er=.2,a=(1.46,.05),b=(1.46,.05),ka=1.42,kb=1.36)
SHOUT=lambda t,k:max(0,1-abs((t-(n0+10-k))-.28)/.30)   # everybody's mouth on the number
@cnt(10)
def h10(t,u): night(t,BACK,.95); four(t,{NI:dict(v=turn(SIT,hx=-.10,lx=1.5+.3*sin(t*11),lo=.3,el=1.2),smile=1,open=.8*SHOUT(t,10))}); cu(NI,u,-.25,-.10,5.8,42,.1,4.0); warm(head(NI),.9,1); d2('grade',mode='mid',k=.4)
@cnt(9)
def h9(t,u):
    night(t,BACK,.95); q=t-n0-1; seat(NI,t,0,UPV(t,1),1.,smile=1,open=.8); seat(TH,t,2,UPV(t,2),1.,wide=.5,smile=1,open=.9); seat(LI,t,3,turn(SIT,rx=2.3,er=.8,ho=.1),1.,smile=1,open=.3); t0=n0+1.52; x,y=-1.2,-178.6; k=snap(MI,t,t0,x,y,yw((x,y),(0,-187)),k0=.8); neck(k); stars4(t); flash7(t,t0,(-.6,-180,24),.55); shoot((4.7,-171.2,24.9),(-.5,-184.6,22.6),30); warm((0,-185,23),.85,1); d2('grade',mode='mid',k=.4)
@cnt(8)
def h8(t,u): night(t,BACK,.95); four(t,{TH:dict(v=UPV(t),smile=1,open=.9,wide=.3)}); cu(TH,u,.12,-.05,6.8,40,.0,4.5); warm(head(TH),.9,1); d2('grade',mode='mid',k=.4)
@cnt(7)
def h7(t,u): night(t,BACK,.95); four(t,{LI:dict(v=turn(SIT,hz=.75-1.0*ss(u,.1,.8)*.4,hx=0),smile=.95,sad=.45,open=.5*SHOUT(t,7))}); cu(LI,u,.70,.55,5.8,42,.1,4.05); warm(head(LI),.9,-1); d2('grade',mode='mid',k=.4)
def standing(t,j=0.,shout=.6,yawk=1.):   # in a row in front of the bench
    for i,(r,x) in enumerate(((TH,-4.45),(NI,-1.5),(LI,1.5),(MI,4.45))): a=pi+(-.18,-.05,.05,.18)[i]*-1; cheers(r,t,x,-181.6+.4*abs(i-1.5),a,i*1.3,h=j) if j else stand(r,t,x,-181.6+.4*abs(i-1.5),a,B(t=(-.04,.05*sin(t*4+i),0),h=(-.12,0,(-.3,.2,-.2,.3)[i]*.6),l=(1.10,.95,0) if i in(1,2,3) else (2.4+.2*sin(t*10),.2,0),r=(1.10,.95,0) if i in(0,1,2) else (2.4+.2*sin(t*10),.2,0),el=.25,er=.25),smile=1,open=shout)
    neck()
@cnt(6)
def h6(t,u): night(t,BACK,.95); four(t,{r:dict(v=UPV(t,i) if i%2==0 else None,smile=1,open=.9*SHOUT(t,6)) for i,r in enumerate(FOUR)}); stars4(t); a=lerp(.75,.10,u); shoot((sin(a)*17,-185.6+cos(a)*17,24.6),(0,-186,22.8),23); warm((0,-186,22.8),.85,1); d2('grade',mode='mid',k=.4)
@cnt(5)
def h5(t,u): night(t,ALL); four(t,{r:dict(v=turn(SIT,hx=-.1),smile=1) for r in FOUR}); square(t,.5,1.); shoot((.8,-200.4,26.6),(0,-60,31),26); warm((0,-187,23),.35,-1); [d2('glow',(x,120,24),r=46,k=.42*bump(t,n0+5.05+i*.28,n0+5.15+i*.28,n0+5.3+i*.28,n0+5.95),col=c) for i,(x,c) in enumerate(((-30,(1,.62,.24)),(38,(.45,.55,1)),(2,(1,.35,.55))))]; d2('grade',mode='mid',k=.6)
@cnt(4)
def h4(t,u): q=t-n0-6; lm=.25+13*ss(q,.10,.75); night(t,STREET,1.,tlamp=lm); bells(t); square(t,.6,1.,(3.5,-12,7)); shoot((5.5-1.0*u,-14.5,5.6),(0,46,38),24); d2('glow',(DIAL[0],DIAL[1]-3,DIAL[2]),r=15,k=.45*ss(q,.15,.6),col=(1,.72,.36)); d2('grade',mode='mid',k=.7)
TL=dict(tlamp=13)
@cnt(3)
def h3(t,u): night(t,BACK,.95); standing(t,0,SHOUT(t,3)); shoot((-1.2+.5*u,-166.2,24.2),(0,-181.6,23.4),22.5); warm((0,-181.6,23.4),.9,1); d2('grade',mode='mid',k=.5)
@cnt(2)
def h2(t,u): night(t,ALL,**TL); standing(t); square(t,.8,1.); dol(u,(.6,-192.5,24.6),(.4,-198.5,27.0),(0,-60,30),(0,-60,33),28); warm((0,-182,23),.35,-1); d2('grade',mode='mid',k=.8)
@cnt(1)
def h1(t,u): night(t,STREET,**TL); bells(t); square(t,.95,1.,(1.2,-13,6.0)); [cheers(TO[i],t,x,y,pi+.2*(-1)**i,i,h=.5) for i,x,y in((13,-1.2,-9.6),(12,2.3,-10.6),(8,.6,-11.8),(9,5.4,-11.8),(1,6.2,-8.8),(2,-4.4,-9.0))]; dol(u,(2.6,-20.6,3.4),(1.6,-19.8,3.8),(0,40,33),(0,40,37),24); d2('grade',mode='mid')
y0=S_('@hny')
@sh(y0)
def i1(t,u): night(t,BACK,.95); standing(t,.9); shoot((-.8,-165.4,23.0),(0,-181.4,23.9),22.5); warm((0,-181.6,23.6),1.0,-1); CF.set(t,(0,-181,19),9,14,.15,.6); d2('grade',mode='mid')
def sky7(t,n=1100,mirror=False,size=1.35): LN.set(t,T_MID+.9,n,9.5,size,mirror)
@sh(T_MID-.06)
def i2(t,u):   # midnight
    night(t,ALL,**TL); q=t-T_MID; standing(t,.75); square(t,1.,1.); sky7(t); e=soft_(u); shoot((6.2-1.0*e,-203.5-3*e,27.6+1.2*e),(1.5,-40,74),23); 0<=q<.5 and d2('flash',k=.55*(1-q/.5)**2,col=(1,.86,.58)); 0<=q<.9 and d2('flare',(0,84,150),r=60*(1-q/.9),col=(1,.72,.30),k=.9*(1-q/.9),streak=1); d2('rays',(0,84,150),k=.55*math.exp(-q*1.3),col=(1,.74,.36)); d2('grade',mode='mid')
k0=S_('@sky')
@sh(k0)
def i3(t,u):   # what it does to four faces
    night(t,BACK,.95); standing(t,.55 if u<.5 else 0,.7); CF.set(t,(0,-181,19),9,14,.15,.8); a=lerp(.22,-.20,soft_(u)); shoot((sin(a)*15.5,-181.6+cos(a)*15.5,23.0),(0,-181.8,23.8),22); warm((0,-181.6,23.6),.75,1); d2('grade',mode='mid')
@sh(k0+1.75)
def i4(t,u):   # the whole town
    night(t,STREET,**TL); bells(t); square(t,1.,1.,(0,-15,8.5)); band(t); sky7(t,420,size=1.1); [cheers(TO[i],t,x,y,a,i,h=.75) for i,x,y,a in((13,-2.6,-9.4,.3),(12,3.0,-9.8,-.3),(8,.2,-12.2,.1),(9,1.9,-13.0,-.2),(2,5.9,-8.4,-.5),(1,-5.8,-8.8,.4))]; CF.set(t,(0,-10,0),12,18,.17,1.); shoot((1.6-1.4*u,-22.4,2.7),(0,30,30),24); warm((0,-10,3.6),.5,1); d2('grade',mode='mid')
@sh(k0+3.75)
def i5(t,u):   # a town hugging itself
    night(t,STREET,**TL); square(t,1.,1.,(0,-16,10.5)); sky7(t,420,size=1.1); CF.set(t,(0,-10,0),12,18,.17,1.); ps=((TO[1],TO[0],-2.6,-10.2),(TO[15],TO[14],3.1,-9.6))
    for j,(a,b,x,y) in enumerate(ps): s=.10*sin(t*2.5+j); pose(a,alive(turn(HUG,to=s),t,a)); pose(b,alive(turn(HUGL,to=-s),t,b)); put(a,x-.66,y,0,yaw=pi/2); put(b,x+.66,y,0,yaw=-pi/2); face(a,t,smile=1,blink=.7); face(b,t,smile=1,blink=.7,sad=.3)
    [cheers(TO[i],t,x,y,a,i,h=.9) for i,x,y,a in((8,.3,-12.4,0.),(10,-.9,-13.4,.2),(11,1.7,-13.2,-.3))]; dol(u,(-3.8,-24.0,4.4),(-1.2,-24.4,5.4),(0,-8,5.4),(0,0,9.5),27); warm((0,-11,3.6),.6,-1); d2('grade',mode='mid')
@sh(S_('o2')-.22)
def j1(t,u):   # same place
    night(t,BACK,.95); k=ss(t,S_('k3')-.15,S_('k3')+.15); stand(LI,t,1.75,-181.8,yw((1.75,-181.8),(.2,-176.5)),B(t=(-.02,0,0),h=(0,.08,-.25),l=(.4,.1,0),r=(1.12,.95,0),el=.4,er=.30)); say(LI,t,'o2',smile=.95,sad=.2); stand(NI,t,-1.75,-181.8,yw((-1.75,-181.8),(-.1,-176.5)),B(t=(-.05-.05*k,0,0),h=(-.05-.14*k,-.05,.30-.15*k),l=(1.45,.80,0),r=(.4+2.1*k,.2,0),el=.35,er=.5,z=.12*k*abs(sin(t*8)))); say(NI,t,'k3',smile=1,amp=1.1); stand(MI,t,4.6,-182.6,pi+.3,B(t=(-.06*k,0,0),h=(-.10*k,.06,.35*(1-k)),l=(.35+.5*k,.25,0),r=(.30,.2,0),el=.6,er=.7,z=.10*k*abs(sin(t*8.6)))); stand(TH,t,-4.6,-182.6,pi-.3,B(t=(-.08*k,0,.03*k*sin(t*8)),h=(-.16*k,0,-.35*(1-k)),l=(.35,.25,0),r=(.3+.3*k,.55,0),el=.6,er=.25,z=.14*k*abs(sin(t*7.8+1)))); face(MI,t,smile=1,open=.5*k,blink=.4*k); face(TH,t,smile=1,open=.8*k,blink=.5*k); neck(); CF.set(t,(0,-181,19),9,14,.13,.5); shoot((.9-1.0*u,-167.2,24.0),(0,-181.8,23.7),24); warm((0,-181.8,23.9),.7,1); d2('grade',mode='mid')
u0=S_('@pull')
@sh(u0)
def j2(t,u):   # smaller and smaller, and still the middle of everything
    night(t,ALL,**TL); standing(t,.35*(1-ss(u,.3,.6)) if u<.6 else 0); square(t,1.,1.); sky7(t); e=u*u*(3-2*u)*.7+u*.3; shoot(V((3.4,-192,25.4)).lerp(V((3,-262,62)),e),V((0,-60,38)).lerp(V((0,10,84)),e),lerp(26,22,e),hand=.5); warm((0,-182,23),.30*(1-u),-1); d2('grade',mode='mid'); d2('glow',(0,60,20),r=70,k=.10,col=(1,.60,.26))
v0=S_('@last')
@sh(v0)
def j3(t,u):   # twice: once above, once in the water
    night(t,ALL,**TL); [setattr(o,'hide_render',True) for o in SETS['hill'] if o.name in('Grass7','Flowers7')]; sky7(t,1100,True,1.45); square(t,1.,1.); e=u*u*(3-2*u)*.5+u*.5; shoot(V((6.6,-134,1.9)).lerp(V((5.5,-133,2.5)),e),V((1.5,40,36)).lerp(V((1,40,42)),e),20,hand=.5); d2('grade',mode='mid'); d2('glow',(0,60,24),r=70,k=.10,col=(1,.60,.26))
@sh(S_('@title'))
def j4(t,u): night(t,ALL,**TL); [setattr(o,'hide_render',True) for o in SETS['hill'] if o.name in('Grass7','Flowers7')]; sky7(t,1100,True,1.45); shoot((5.5-.4*u,-133,2.5+.3*u),(1,40,42+14*u),20,hand=.4); d2('title',k=ss(t,S_('@title'),S_('@title')+.7)); d2('grade',mode='mid'); d2('fade',k=ss(t,T['end']-.75,T['end']-.05))
# ================================================================
def _paint(t): paint(t,not SETS['mirror'][0].hide_render)
stage.HOOK[0]=_paint; _n0=night; _g0=golden
def night(*a,**k): F.q=[]; G.q=[]; SMK.q=[]; _n0(*a,**k)
def golden(*a,**k): F.q=[]; G.q=[]; SMK.q=[]; _g0(*a,**k)
SH.sort(key=lambda s:s[0]); SH[0]=(0.,SH[0][1])
for a,k in((T_MID,.45),(T_MID+1.05,.12),(T_MID+4.0,.18),(HIT,.12),(HIT+2.22,.22),(T27,.12)): BEATS.append((a,k))
INK={}
if __name__=='__main__':
    json.dump(dict(ink=INK,shots=[(round(a,3),f.__name__) for a,f in SH],beats=BEATS,shells=[(round(s[0],3),s[1],s[2],s[3],s[8]) for s in SHELLS],marks=dict(T_MID=T_MID,T27=T27,HIT=HIT,BONK=S_('@fail')+1.62,THROW1=S_('@miss')+.70,THROW2=S_('@fail')+.66,SNAP=[m0+7.1+1.16,c0+4.6+1.15,n0+1.52],SLIP=m0+2.35+.55,JOIN=HIT+2.22,CEL=c0,RISE=T_MID+.9)),open(W+'/plan.json','w'))
    if sys.argv[1:2]!=['plan']: main([(a,f) for a,f in SH],[a for a,_ in SH]+[END],INK)
