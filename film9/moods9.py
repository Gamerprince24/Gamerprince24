# The light of each place, and the machinery that moves it. Run inside film9.py.
#       horizon        middle         top             nebula       nk  star  e    sun dir          power colour
MD.update(
day9=((1,.88,.68),(.62,.70,.86),(.22,.36,.62),(1,.94,.86),.7,0.,.62,(.62,.42,0),3.6,(1,.87,.66)),
gold9=((1,.74,.38),(.42,.36,.36),(.10,.11,.20),(1,.74,.42),.9,.1,.46,(.62,.42,0),2.2,(1,.80,.48)),
red9=((.62,.16,.12),(.20,.10,.16),(.045,.030,.075),(1,.18,.12),1.,.2,.42,(.62,.42,0),1.25,(1,.62,.56)),
gate9=((.50,.09,.09),(.16,.055,.13),(.030,.016,.055),(1,.12,.10),1.,.25,.36,(.62,.42,0),.75,(1,.55,.55)),
tun9=((.10,.005,.010),(.05,.002,.02),(.02,.0,.02),(.4,.02,.05),.5,0.,.30,(0,0,0),.05,(1,.5,.4)),
dark9=((.002,.001,.001),(.001,.0,.001),(0,0,0),(0,0,0),0.,0.,.05,(0,0,0),0.,(1,.5,.4)),
hell9=((.60,.070,.050),(.20,.030,.085),(.060,.012,.055),(.75,.08,.09),1.,0.,1.5,(.95,.25,.5),2.5,(1,.42,.30)),
dread9=((.40,.030,.032),(.13,.016,.045),(.034,.006,.026),(.55,.04,.05),1.,0.,1.15,(.95,.25,.5),1.5,(1,.34,.26)),
gold10=((.60,.26,.09),(.20,.07,.045),(.045,.014,.020),(1,.40,.12),1.,0.,.90,(.95,.25,.5),2.2,(1,.66,.40)),
king9=((.42,.045,.038),(.15,.026,.055),(.050,.014,.034),(.4,.03,.03),.6,0.,1.35,(.75,.15,0),1.6,(1,.36,.26)),
rage9=((.75,.065,.040),(.26,.026,.034),(.060,.010,.018),(1,.09,.05),1.,0.,1.5,(.75,.15,0),1.8,(1,.30,.20)))
AX=np.arange
def temple_(t,a='day9',b=None,k=0,lit=0.,lr=0.,red=0.,sk=.25,slr=2.,sred=0.,rune=0.,runer=0.,rise=-1.,open_=0.,on=0.,gred=0.,slab=0.,shaft=.20,spin=1.,shake=0.,pit=0.,storm=1.):
    """lit, lr: light in the paving and how far it has run; sk, slr, sred: the sign; rune: writing on the columns; rise -1..0: the gate; on: how many of its signs are awake; open_: the storm in it; slab 0..1: the floor letting go"""
    show('temple'); mood(t,a,b,k); setm(MV['pavem'],lit=lit,lr=lr,red=red,t=t); setm(MV['symm'],k=sk,lr=slr,red=sred,t=t); [setm(MV[m],lit=rune,red=runer) for m in('rune9','runeb')]; setm(MV['shaft9'],t=t,al=shaft); MV['shaft9o'].hide_render=shaft<=.01; setm(MV['pitm'],t=t,k=pit)
    G=MV['groot']; G.location=(shake*.10*sin(t*47),0,28.*rise+shake*.10*sin(t*39)); hid=rise<=-.98; [setattr(o,'hide_render',hid) for o in G.children_recursive if o.type=='MESH']; MV['gring'].rotation_euler=(0,-.16*t*spin,0); MV['gring2'].rotation_euler=(0,.30*t*spin,0); setm(MV['gsign'],on=on,red=gred,t=t); setm(MV['gseam'],on=max(0,on*1.25-.25),t=t)
    for i,(o,m) in enumerate(MV['vort']):
        q=max(.001,ss(open_,.0,1.)); o.scale=(q,.25+.75*q,q); o.hide_render=hid or open_<=.01; setm(m,t=t*(1.+.6*i),e=(1.05+.5*(1-q))*storm)
    o,b_,R_=MV['slab']; n=len(R_); x0,y0=R_[:,0],R_[:,1]; d=np.hypot(x0,(y0-GY)*1.2)/14; q=np.clip(slab*2.1-d*.75-R_[:,2]*.25,0,1); q=q*q*(3-2*q); a_=np.arctan2(y0-GY+R_[:,3]-.5,x0)*1.+R_[:,2]*6.28+t*.12*(.5+R_[:,3]); rr=15.5+6.5*R_[:,4]; P1=np.stack([np.cos(a_)*rr,GY-3.5+7*(R_[:,3]-.5),np.maximum(1.2,GZ+np.sin(a_)*rr*.92+1.5)],1); P0=np.stack([x0,y0,0*x0],1); up=P0+np.array([0,0,1.])*(7+7*R_[:,2:3]); w=np.clip(q*2,0,1)[:,None]; w2=np.clip(q*2-1,0,1)[:,None]; w2=w2*w2*(3-2*w2); C_=(P0*(1-w)+up*w)*(1-w2)+P1*w2; C_[:,2]+=(shake*.12*np.sin(t*50+x0*3+y0)*(q<.02))
    an=(q*(R_[:,2]-.5)*3.0+(q>0)*t*.35*(R_[:,3]-.5)*q); an2=q*(R_[:,4]-.5)*2.6+q*t*.25*(R_[:,2]-.5); ca,sa,cb,sb=np.cos(an),np.sin(an),np.cos(an2),np.sin(an2); v=b_; X_=v[:,:,0]*cb[:,None]+v[:,:,2]*sb[:,None]; Z_=-v[:,:,0]*sb[:,None]+v[:,:,2]*cb[:,None]; Y_=v[:,:,1]*ca[:,None]-Z_*sa[:,None]; Z2=v[:,:,1]*sa[:,None]+Z_*ca[:,None]; o.data.vertices.foreach_set('co',(np.stack([X_,Y_,Z2],2)+C_[:,None]).astype(np.float32).ravel()); o.data.update()
    [(setattr(o,'location',(o.location.x,o.location.y,z+.4*sin(t*.8+i*1.9)+shake*.1*sin(t*41+i))),setattr(o,'rotation_euler',(.12*sin(t*.4+i),.10*cos(t*.33+i*2),o.rotation_euler.z))) for o,z,i in MV.get('p9float',[])]
def drakes(t,L): DK.set(t,L)   # L: (x,y,z,yaw,size,roll)
def flock9(t,c=(0,150,60),r=90,n=12,sz=2.6):   # they circle, high and low
    L=[]
    for i in range(n): a=t*(.10+.05*(i%3))*(1 if i%2 else -1)+i*2.4; R=r*(.45+.18*(i%5)); d=1 if i%2 else -1; L.append((c[0]+cos(a)*R,c[1]+sin(a)*R,c[2]+14*sin(i*1.7)+5*sin(t*.5+i),a+(pi if d>0 else 0),sz*(.7+.25*(i%4)),.35*d))
    return L
LTN=[]   # (time, strength): when the sky answers
def flash9(t): return sum(k*(math.exp(-(t-a)*9)+.7*math.exp(-((t-a-.13)/.035)**2)) for a,k in LTN if a<=t<a+.6)
def skybolts(t,every=1.15,off=0.,k=1.,L=((-130,380,150),(150,360,160),(-60,520,190),(230,300,150),(-250,300,140),(40,470,210))):   # crimson lightning, never twice in the same place
    i=int((t-off)//every); q=(t-off)-i*every; g=random.Random(i*7+3); x,y,z=L[g.randrange(len(L))]; x+=g.uniform(-30,30); f=math.exp(-q*8)+.6*math.exp(-((q-.12)/.03)**2)
    if q<.24: a=(x,y,z+40); b=(x+g.uniform(-40,40),y,max(-20,z-130-g.uniform(0,40))); [d2('bolt',a,b,w=1.1,col=(1,.20,.10),seed=i*31+j+int(t*24)*7,j=.13) for j in range(2)]; d2('glow',(x,y,z),r=150,k=.55*f*k,col=(1,.12,.06))
    return f*k*(q<.5)
def abyss_(t,a='hell9',b=None,k=0,fl=None,bolt=1.,win=1.,cx=0.,cy=0.,lit=0.,lr=0.,h0=0.,x0=0.,y0=-900.,r0=1.,gold=0.,drk=True,walk=True,still=1.):
    show('abyss'); mood(t,a,b,k); q=(skybolts(t,k=bolt) if bolt else 0)+flash9(t) if fl is None else fl; stage.bg.inputs[1].default_value*=1+.9*q; SUN_=bpy.data.objects['Sun'].data; SUN_.energy*=1+.6*q; tt=t*still
    setm(MV['sea9'],t=t); setm(MV['riv9'],t=t); setm(MV['storm9'],t=tt,fl=q); setm(MV['win9'],t=t,k=win); setm(MV['rune9a'],lit=.8); setm(MV['sqm'],cx=cx,cy=cy,lit=lit,lr=lr,h0=h0,x0=x0,y0=y0,r0=r0,gold=gold)
    for o,z,i in MV['isl9']: o.location.z=z+1.8*sin(tt*.25+i*1.7); o.rotation_euler.x=.012*sin(tt*.3+i)
    if walk:
        W0,W1,W2,W3=MV['walk9']; W0.location=(0,((t*1.6)%6.)-3,.10*abs(sin(t*5))); W1.location=(2.2*sin(t*.35),0,.08*abs(sin(t*4))); W2.location=(0,0,.05*abs(sin(t*3.3))); W3.location=(1.5*sin(t*.3),1.5*cos(t*.3),.06*abs(sin(t*4)))
    x,y=MV['volc'][0][:2]; n=0; ps,sz,ag=[],[],[]   # smoke over the mountains that burn
    for j,(x,y,h,r_) in enumerate(MV['volc']):
        for i in range(6): f=(t*.045+i/6+j*.17)%1; ps.append((x+60*f*f+6*sin(i*2+j),y-10*f,h+150*f)); sz.append(16+46*f); ag.append(.18+.75*f)
    PK.set(ps,sz,ag,((.030,.008,.010),(.10,.022,.022),(.42,.10,.05))); drk and drakes(t,flock9(t))
def firepots(t,P_,n=10,h=3.4,w=.85,k=1.):   # open fires, k: how high they jump
    P_=P_[:6]; m=min(60//max(1,len(P_)),n); a=[]; hh=[]; ww=[]; u=RF5.r
    for j,(x,y,z) in enumerate(P_):
        for i in range(m): r=u[j*m+i]; g=(t*(1.1+.8*r[1])+r[0])%1; b=r[2]*6.28; a.append((x+cos(b)*1.0*r[3],y+sin(b)*1.0*r[3],z+g*h*.55*k)); hh.append(h*(.5+.7*r[4])*(1-g*.75)*k); ww.append(w*(1-.6*g)*(.6+.6*r[5])*min(1.4,k))
        d2('glow',(x,y,z+1.6*k),r=7*k,k=.34*min(1.6,k),col=(1,.26,.06))
    RF5.set(t,np.array(a),np.array(hh),np.array(ww))
def hall_9(t,a='king9',b=None,k=0,lit=0.,lr=0.,run=.55,win=1.,fire=1.,near=0.,shk=0.):
    show('hall9'); mood(t,a,b,k); setm(MV['h9floor'],lit=lit,lr=lr,t=t); setm(MV['h9run'],lit=run); setm(MV['h9win'],t=t,e=win); c=cam.matrix_world.translation; F9=sorted(MV['h9fire'],key=lambda p:abs(p[1]-near)); firepots(t,F9,10,4.2,1.0,fire)
    if shk: [setattr(o,'location',V(o.location)+V((shk*.10*sin(t*53+i*2),shk*.08*sin(t*47+i),0))) for i,o in enumerate(MV['h9col'])]
def smoke9(t,c,r=12,k=1.,h=5.,cols=((.040,.006,.010),(.14,.018,.024),(.50,.060,.040))):   # crimson smoke along the ground
    PR2.set([(c[0]+r*sin(i*2.4+.06*t),c[1]+r*.8*cos(i*1.7+.04*t),c[2]+.3+h*((i*.37+t*.05)%1)) for i in range(26)],[(1.0+1.6*((i*.31)%1))*k for i in range(26)],[.50+.42*((i*.7+t*.09)%1) for i in range(26)],cols)
# ================================================================ the king
def vk(t,v,x,y,z=0.,yaw=0.,am=.8,pitch=None,roll=0.,crown=1.,glow=1.,sc=None,wind=0.,**f):
    pose(VK,alive(v,t,VK,am)); sc=sc or VK['sc']; put(VK,x,y,z,yaw=yaw,sc=sc) if pitch is None else body(VK,x,y,z,yaw=yaw,pitch=pitch,roll=roll,sc=sc)
    for S,s in(('L',1),('R',-1)): P(VK,'tail.'+S,.10+.10*sin(t*1.1+s)+.55*wind+.12*wind*sin(t*6+s),.03*s+.10*wind*sin(t*4)); P(VK,'tip.'+S,.10+.12*sin(t*1.4+s*.7)+.40*wind+.18*wind*sin(t*7.3+s))
    face(VK,t,**{**dict(angry=.55,lit=1),**f}); VEYE['Emission Strength'].default_value=1.5*glow+.35; VMOL['Emission Strength'].default_value=1.7*glow; setm(VCAP,e=2.6*glow) if VCAP.node_tree.nodes.get('e') else None; bpy.context.view_layer.update()
    if crown>0:
        m=VK.matrix_world@(VK.pose.bones['head'].matrix@VK.pose.bones['head'].bone.matrix_local.inverted()); s=sc; CRW.matrix_world=m@Matrix.Translation((0,.05,6.15+.06*sin(t*1.7)))@RZ(t*.35)@Matrix.Scale(1.0,4); CRW.hide_render=False; q=np.linspace(0,2*pi,23)[:22]; c=m@V((0,.05,6.15)); n=len(q); P_=np.array([tuple(m@V((cos(b+t*.35)*.86,.05+sin(b+t*.35)*.80,6.10))) for b in q]); RF4.set(t,P_,(.75+.75*RF4.r[:,5]+.25*np.sin(t*9+q*3))*s*crown*(.8+.3*glow),.20*s,al=.92); d2('glow',tuple(c),r=2.6*s,k=.34*crown*glow,col=(1,.16,.03)); MR.rise(t,tuple(c-V((0,0,.6*s))),1.2*s,3.4*s,.022*s,.45,crown)
def vsword(t,dl=(0,-1,.12),roll=0.,sc=.86,g=1.):   # the slab of glass in his right fist
    p=fist(VK); q=VK.matrix_world.to_3x3()@(VK.pose.bones['armL.R'].matrix@VK.pose.bones['armL.R'].bone.matrix_local.inverted()).to_3x3(); q.normalize(); d=(q@V(dl)).normalized(); s=(q@V((1,0,0))); s=(s-d*(s@d)).normalized(); u=d.cross(s); k=sc*VK.scale[0]; m=Matrix.Translation(p)@Matrix(((s.x,u.x,d.x),(s.y,u.y,d.y),(s.z,u.z,d.z))).to_4x4()@Matrix.Rotation(roll,4,'Z')@Matrix.Scale(k,4); KB.matrix_world=m; KB.hide_render=False; g>0 and d2('glow',p+d*6*k,r=4.5*k,k=.26*g,col=(1,.12,.03)); return p,d,p+d*11.2*k
def planted(p,yaw=0.,sc=1.7): KB.matrix_world=Matrix.Translation(V(p)+V((0,0,10.4*sc)))@RZ(yaw)@RX(pi)@Matrix.Scale(sc,4); KB.hide_render=False
def abyssal(t,k=1.,b=3,aura=.70):   # Dominion: crimson over black, and the light round him forgets which way is up
    p=VK.location; s=VK.scale[0]/1.; AVD.set(t*.7,(p.x,p.y,p.z-.2),s*1.05,k*.9,.62*k); AV.set(t,(p.x,p.y,p.z),s*1.0,k,aura*k); b and arcs(t,(p.x,p.y,p.z+.6*s),2.0*s,5.2*s,(1,.14,.05),int(b*k+.5),.07*s); d2('glow',(p.x,p.y,p.z+3*s),r=7.5*s,k=.34*k,col=(1,.09,.03)); d2('warp',(p.x,p.y,p.z+3.4*s),kind='heat',r=8*s,k=.8*k); floorbolts(t,(p.x,p.y),7*s,3,k,(1,.16,.06))
def tendrils(t,c,r=9.,h=9.,k=1.,n=12,sp=1.,w=.30):   # shadow with a red edge, climbing in spirals
    s=np.linspace(0,1,34); RT.set([[(c[0]+cos(i*2.4+x*3.6+t*1.6*sp)*(r*(1-.55*x)),c[1]+sin(i*2.4+x*3.6+t*1.6*sp)*(r*(1-.55*x)),c[2]+x*h*k*(.6+.5*sin(i*1.9+t*.7)**2)) for x in s] for i in range(n)],w*k*(np.sin(pi*np.clip(s,.02,.98))**.6)[None],t=t)
# ================================================================ Aeron on the road
def me(t,v,x,y,z=0.,yaw=0.,am=1.,pitch=None,roll=0.,sc=1.,wind=0.,**f):
    pose(KA,alive(v,t,KA,am)); put(KA,x,y,z,yaw=yaw) if pitch is None else body(KA,x,y,z,yaw=yaw,pitch=pitch,roll=roll,sc=sc)
    if wind: [ (P(KA,'tail.'+S,.30*wind+.22*wind*sin(t*7+s),.12*wind*sin(t*5+s)),P(KA,'tip.'+S,.40*wind+.30*wind*sin(t*8.3+s))) for S,s in(('L',1),('R',-1))]
    face(KA,t,**f)
def goldeyes(k=1.): lit((1,.62,.12),5.*k)
def wrist(t,k=1.):   # the sign on his wrist answers
    p=at(KA,'armL.R',(-KA['ax'],-.66,2.66)); d2('flare',p,r=1.1*k,k=.7*k,col=G_)
def crowd(t,L):   # L: (who, pose, x, y, yaw, face...)
    for i,v,x,y,yaw,kw in L: r=SD[i]; pose(r,alive(v,t+i*1.3,r,1.1)); put(r,x,y,kw.pop('z',0.),yaw=yaw,sc=r['sc']); say9=kw.pop('say',None); (say if say9 else face)(r,t,*([say9] if say9 else []),**{**dict(angry=.6,lit=1),**kw})
