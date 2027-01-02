"""The places of Episode 8. vale is Eldoria, the village of Episode 1, now with flags, a sign and a torn sky; field is the Battlefield of Three Realms outside it: a broken road, older ruins, craters, a river that mirrors the sky; road is the forest road out of the village. The same sky, the same two gates and the same floating land hang over all three."""
from world6 import *
from world6 import column6
from world5 import *
from world5 import vale,chalet,pine,oaktree,bx,lathe,rock
from world9 import sheets,_spin
from world4 import nodesmat,_pos,_nz,put,again,puffy
from stage import _v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing,energy,grid,attr
import numpy as np, bpy
GP=V((-80,262,188)); DP=V((86,250,150)); HG=V((96,18,0))   # heaven's gate, hell's gate, and the door hell has opened on the ground
_ax=lambda c:(lambda n:(n,(a:=n.cross(V((0,0,1))).normalized()),a.cross(n)))(V(c).normalized())
SETS3=('vale','field','road')
def skyfn(x,y,z,fine=True):
    """colour and strength of the sky in direction (x,y,z): two whirlpools of cloud, one of light and one of blood, and what is left of an ordinary day between them"""
    t=_val('t'); op=_val('op',1.); cr=_val('crk',0.); d_=8 if fine else 3; out=[]
    for c in(GP,DP):
        n,a,b=_ax(c); u=x*a.x+y*a.y+z*a.z; v=x*b.x+y*b.y+z*b.z; f=x*n.x+y*n.y+z*n.z; r=(u*u+v*v)**.5+(1-f.step(-.3,.5))*1.4; w=(r+.10).op('LOGARITHM',2.718)*-1.5*op-t*.10/(1)*op; pu,pv=_spin(u,v,w); out.append((u,v,r,_noise(_v(pu*2.6+c.x,pv*2.6,t*.03),1.5,d_,.7)))
    (u1,v1,r1,w1),(u2,v2,r2,w2)=out; h=z.op('MAXIMUM',0.)+.22; w0=_noise(_v(x/h*.8+t*.02,y/h*.8,t*.02),1.4,d_,.8); lo=1-z.step(-.02,.42)
    c=_mixc(w0.step(.36,.66),_rgb('n1',(.045,.125,.175)),_rgb('n2',(.20,.36,.40))); c=_mixc(lo*.75,c,_rgb('n3',(.36,.55,.50))); c=_mixc(_val('dark',.0),c,_mixc(w0.step(.36,.66),_rgb('k1',(.014,.030,.042)),_rgb('k2',(.075,.115,.13))))
    gold=_mixc(w1.step(.34,.66),_rgb('g1',(.23,.125,.060)),_mixc(w1.step(.50,.74),_rgb('g2',(.80,.48,.18)),_rgb('g3',(1,.88,.66)))); hell=_mixc(w2.step(.34,.64),_rgb('h1',(.014,.006,.010)),_mixc(w2.step(.50,.72),_rgb('h2',(.36,.018,.022)),_rgb('h3',(1,.20,.035))))
    kg=(1-(r1+(w1-.5)*.5).step(.10,_val('gr',1.05)))*_val('gk',1.)*op; kh=(1-(r2+(w2-.5)*.5).step(.10,_val('hr',1.05)))*_val('hk',1.)*op; k=kg-kh; c=_mixc(kg.op('MINIMUM',1.)*(k+.35).step(-.1,.5),c,gold); c=_mixc(kh.op('MINIMUM',1.)*(.35-k).step(-.1,.5),c,hell)
    e=.55+kg*w1.step(.45,.75)*.55+kh*w2.step(.48,.75)*.6+(1-r1.step(.0,.34))*.9*op+(1-r2.step(.0,.30))*.5*op+_val('fl',0.)*w0*1.2+_val('day',0.)*.5
    if fine:   # before it opens it breaks
        for (u,v,r,w),c1 in((out[0],(1,.86,.50)),(out[1],(1,.12,.10))): ed=_voro(_v(u*7+(w-.5)*1.1,v*7,c1[1]*9),1.,'DISTANCE_TO_EDGE'); q=(1-ed.step(.0,.045))*(1-(r*1.0-cr*.75).step(-.10,.05))*cr.step(0,.05); c=_mixc(q,c,_rgb('cr%d'%int(c1[2]*100),c1)); e=e+q*2.0
    return c,e*_val('e',1.)
def sky13():
    def fn(): x,y,z=_attr('uv'); c,e=skyfn(x,y,z); return z*0+1.,c,e
    MV['sky13']=m=energy('w13_sky',fn); m.surface_render_method='DITHERED'; nu,nv=121,41; u_,v_,f=grid(nu,nv); a=u_*2*pi; e=-.6+(pi/2+.6)*v_; D=np.stack([np.cos(a)*np.cos(e),np.sin(a)*np.cos(e),np.sin(e)],1); o=sheets('W13Sky','vale',D*980,f,m,D,False); [SETS.setdefault(k,[]).append(o) for k in SETS3[1:]]
def gates13():   # each gate: a funnel that goes in, a torn rim of cloud, splinters of sky round it
    MV['gate13']=[]
    def mk(name,c,hell,cols=None):
        cols=cols or ((.20,.010,.012),(1,.085,.030),(1,.50,.16),(.42,.06,1)) if hell else ((.62,.30,.06),(1,.60,.17),(1,.93,.74),(.78,.86,1))
        def fn():   # uv: x angle, y 0 rim .. 1 deep
            x,y,z=_attr('uv'); t=_val('t'); px,py=(x*2*pi).cos(),(x*2*pi).sin(); a=x*2*pi+y*3.0-t*(.9 if hell else .55); qx,qy=a.cos(),a.sin(); n=_noise(_v(qx*1.9,qy*1.9,y*6.5-t*.5),1.3,7,1.3); n2=_noise(_v(qx*4,qy*4,y*15-t*1.4),1.4,5,.8); k=n*.75+n2*.45-.10+y*.22
            c=_mixc(k.step(.30,.52),_rgb('a',cols[0]),_rgb('b',cols[1])); c=_mixc(k.step(.58,.78),c,_rgb('c',cols[2])); c=_mixc(n2.step(.50,.72)*(1-y)*(.85 if hell else .35),c,_rgb('d',cols[3])); al=(y*9+(n-.5)*2.2-.3).step(0,.5); return al*_val('al',1.),c,(.42+k.step(.45,.85)*.85+y*(.25 if hell else .9))*_val('e',1.)
        m=energy(name+'_in',fn); nu,nv=49,14; u,v,f=grid(nu,nv); R=(1-v**1.5*.80); P=np.stack([np.cos(u*2*pi)*R,np.sin(u*2*pi)*R,-v*1.25],1); o=sheets(name+'In','vale',P,f,m,np.stack([u,v,0*u],1),False); s1=_rim(name,cols,hell); [SETS[k].append(q) for k in SETS3[1:] for q in(o,s1)]
        for q in(o,s1): q.rotation_mode='QUATERNION'; q.location=c; q.rotation_quaternion=(V((0,-30,14))-c).to_track_quat('Z','Y')
        return [o,s1],m,s1.data.materials[0]
    def _rim(name,cols,hell):   # the clouds that fall round and round it: a wide dish, denser at its lip
        def fn():
            x,y,z=_attr('uv'); t=_val('t'); a=x*2*pi+(y+.30).op('LOGARITHM',2.718)*-1.35-t*(.55 if hell else .35)-z*.7; ry=.55+y*1.3; qx,qy=a.cos()*ry,a.sin()*ry; n=_noise(_v(qx*2.1,qy*2.1,z*3+t*.05),1.4,8,1.2); n2=_noise(_v(qx*5,qy*5,z*2-t*.12),1.4,6,.8); k=n*.8+n2*.35; hot=(1-y*2.1).op('MAXIMUM',0.); c=_mixc((k+hot*.28).step(.46,.86),_rgb('a',tuple(.45*q for q in cols[0])),_rgb('b',tuple(q**1.25 for q in cols[1]))); c=_mixc((k+hot*.42).step(.90,1.14),c,_rgb('c',cols[2])); al=(k-.43-y*.22).step(.0,.22)*(1-y.step(.45,.95))*y.step(.0,.05)
            return al*_val('al',1.)*.93,c,(.26+hot*.85*k.step(.4,.8)+n2.step(.6,.8)*.18)*_val('e',1.)
        m=energy(name+'_rim',fn); nu,nv=73,12; P=[];UV=[];F=[]
        for j in range(3): u,v,f=grid(nu,nv); R=.93+v*(1.15+.3*j); i0=len(P); P+=[tuple(p) for p in np.stack([np.cos(u*2*pi)*R,np.sin(u*2*pi)*R,.05+.16*j+v*v*.55*(1+.5*j)+.03*np.sin(u*2*pi*7+j)],1)]; UV+=[(a,b,float(j)) for a,b in zip(u,v)]; F+=[[q+i0 for q in g] for g in f]
        return sheets(name+'Rim','vale',P,F,m,UV,False)
    MV['gate13']=[mk('GateHeaven',GP,False),mk('GateHell',DP,True)]; g=MV['gateground']=[]   # the one on the ground is the same fire
    for o in MV['gate13'][1][0]: q=o.copy(); SC.collection.objects.link(q); q.location=HG+V((0,0,15)); q.rotation_quaternion=V((-1,-.10,.02)).to_track_quat('Z','Y'); place('field',q); g.append(q)
    MV['gateviolet']=mk('GateViolet',V((0,0,-300)),True,((.030,.006,.075),(.40,.07,1),(.86,.60,1),(.10,.02,.30))); [l.remove(q) for l in SETS.values() for q in MV['gateviolet'][0] if q in l]; [FX.append(q) for q in MV['gateviolet'][0]]
# ================================================================ the battlefield
CRT=[(-17,13,6.5,2.0),(21,-17,7.5,2.2),(30,17,5,1.5),(-34,-15,6,1.8),(7,15,4,1.1),(-50,10,8,2.4),(52,-8,8,2.4),(-8,-26,5,1.4),(40,40,9,2.4),(-28,52,10,2.6)]
RIV=lambda x:33+5*np.sin(x*.045+.8)+.0016*x*x
def fh(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float); r=np.hypot(x,y*1.1); z=.35*np.sin(x*.09+1)*np.cos(y*.11)+.22*np.sin(x*.31+y*.23)+np.clip((r-62)/90,0,None)**1.5*9*(1+.35*np.sin(np.arctan2(y,x)*5+1)); z=z-3.2*np.exp(-((y-RIV(x))/5.2)**4)*(np.abs(x)<230)
    for a,b,R,d in CRT: q=np.hypot(x-a,y-b)/R; z=z-d*np.exp(-q**4*1.6)+d*.42*np.exp(-((q-1.12)/.22)**2)
    return z
def groundmat13(name='w13_ground',road=True):
    def fn():
        p,(x,y,z)=_pos(); n=_noise(p,.33,6,.6); n2=_noise(p,.055,4,.4); n3=_noise(p,1.9,4,.5); g=_mixc((n*.7+n3*.5).step(.40,.72),_rgb('g1',(.040,.085,.022)),_rgb('g2',(.15,.21,.055))); dt=_mixc(n3.step(.30,.70),_rgb('d1',(.075,.052,.034)),_rgb('d2',(.21,.155,.100))); c=_mixc((n2*.9+n*.45).step(.52,.74),g,dt)
        h=n+0.
        if road:
            w=((y+3+(x*.05).sin()*3).abs()+(n-.5)*6.5).step(3.4,5.6); ed=_voro(p,.62,'DISTANCE_TO_EDGE').step(.02,.10); lost=_noise(p,.22,2).step(.50,.60); pv=_mixc(ed,_rgb('gap',(.040,.034,.026)),_mixc(_noise(p,.8,2).step(.3,.7),_rgb('p1',(.20,.19,.18)),_rgb('p2',(.40,.375,.34)))); c=_mixc((1-w)*(1-lost*.8),c,pv); h=h+ed*(1-w)*.8
        burn=(((x-4)/46).step(0,1.)*.75+(n2-.45)*.9*x.step(-30,20)).step(.18,.62)*_val('burn',1.); c=_mixc(burn*.88,c,_mixc(n.step(.35,.7),_rgb('b1',(.016,.012,.014)),_rgb('b2',(.085,.055,.050)))); c=_mixc((1-_nz().step(.55,.82))*.8,c,_mixc(n,_rgb('s1',(.055,.048,.046)),_rgb('s2',(.23,.20,.18))))
        t=_val('t'); q=_v(x+(n-.5)*3.2,y+(n3-.5)*2.4,0.); e1=_voro(q,.16,'DISTANCE_TO_EDGE'); e2=_voro(q,.47,'DISTANCE_TO_EDGE'); ck=(1-e1.step(.006,.050))+(1-e2.step(.004,.035))*.55; d=((x-_val('cx',0.))**2+(y-_val('cy',0.))**2)**.5; near=(1-(d/_val('cr',1.)).step(.35,1.))*_val('heat',0.); far=((x-30)/40).step(0,1.)*(n2-.30).step(0,.3)*_val('hell',.6); k=(ck*(near+far*.75)).op('MINIMUM',1.5); pul=.7+.3*(t*2.1+d*.5).sin()
        red=_mixc(k.step(.4,1.),_rgb('c1',(1,.060,.010)),_rgb('c2',(1,.42,.10))); gld=_mixc(k.step(.4,1.),_rgb('c3',(1,.42,.05)),_rgb('c4',(1,.84,.46))); hot=_mixc(_val('gold',0.)*near.step(0,.05),red,gld); far_=((x*x+y*y)**.5/330).step(.15,1.); hz=_mixc((x/160+.5).step(0,1.),_rgb('z1',(.46,.38,.27)),_rgb('z2',(.20,.050,.052))); c=_mixc(far_*.62,c,hz); return _mixc(k.step(.02,.35),c,hot),h*.8-ck*.6*(near+far),k*pul*2.4+far_*.10
    return nodesmat(name,fn,.9)
def rivermat13():
    def fn():
        q=X.nt.nodes.new('ShaderNodeNewGeometry'); p,(x,y,z)=_pos(); t=_val('tw'); tc=X.nt.nodes.new('ShaderNodeTexCoord'); s=X.nt.nodes.new('ShaderNodeSeparateXYZ'); X.nt.links.new(tc.outputs['Reflection'],s.inputs[0]); a,b,c_=[X(o) for o in s.outputs]; n1=_noise(_v(x*.35+t*.35,y*1.1,t*.25),1.,4,.6)-.5; n2=_noise(_v(x*1.3+t*.9,y*3.,t*.4),1.,3)-.5; c,e=skyfn(a+n1*.10,b,c_.abs()+n1*.22+n2*.10,False); f=_facing(.35); return z*0+1.,_mixc((1-f)*.55,c,_rgb('deep',(.010,.030,.036))),e*(.55+.45*f)+n2.step(.16,.24)*.5
    m=energy('w13_river',fn); m.surface_render_method='DITHERED'; return m
def isle13(M,k,rk,gr,st,r_):   # land that used to be a hill
    R_=(7,11,5,9)[k]; D=(13,21,10,17)[k]; nu=20; vs=[]
    for j in range(9): e=j/8; vs+=[(cos(2*pi*i/nu)*R_*(1-e)**.55*(1+.22*sin(i*1.3+k)+.12*sin(i*2.9+j)),sin(2*pi*i/nu)*R_*(1-e)**.55*(1+.22*cos(i*1.1+k)+.12*cos(i*2.3+j)),-D*e**1.25+(r_.uniform(-1.1,1.1) if 0<j<8 else 0)) for i in range(nu)]
    M.add(vs,[[j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i][::-1] for j in range(8) for i in range(nu)],rk,'x'); M.add([(x*1.03,y*1.03,.12) for x,y,_ in vs[:nu]]+[(x*.55,y*.55,.75) for x,y,_ in vs[:nu]]+[(0,0,1.)],[[i,(i+1)%nu,nu+(i+1)%nu,nu+i] for i in range(nu)]+[[nu+i,nu+(i+1)%nu,2*nu] for i in range(nu)],gr,'x',True); [M.tube([(cos(a)*R_*.95,sin(a)*R_*.95,0),(cos(a)*R_*1.0,sin(a)*R_*1.0,-2.5),(cos(a)*R_*.8+r_.uniform(-1,1),sin(a)*R_*.8,-6.5)],[.22,.14,.02],mat('w13_root',(.10,.065,.04),.95),'x',n=4) for a in[r_.uniform(0,6.28) for _ in range(7)]]
    if k in(1,3): [lathe(M,(cos(a)*R_*.45,sin(a)*R_*.45,.4),[(1.1,0),(1.1,.4),(.75,.7),(.72,h),(0,h+.3)],st,12,False) for a,h in((.4,5.5),(2.3,3.2),(4.1,7.))]
def field13():
    q=random.Random(1308); gm=groundmat13(); MV['gr13']=gm; rk=nodesmat('w13_rock',lambda:(lambda p,n:(_mixc((_nz()*.5+n*.9).step(.45,1.),_rgb('a',(.050,.046,.048)),_rgb('b',(.27,.25,.23))),n,None))(_pos()[0],_noise(_pos()[0],.5,7,.6)),.8); st=nodesmat('w13_stone',lambda:(lambda p,n:(_mixc((_nz()*.35+n*.9).step(.40,.95),_rgb('a',(.13,.125,.12)),_rgb('b',(.48,.45,.40))),n,None))(_pos()[0],_noise(_pos()[0],.9,6,.5)),.75); gr=mat('w13_grass',(.10,.17,.045),.95); MV['rk13'],MV['st13']=rk,st
    n=230; u=np.linspace(-1,1,n); xs=np.sign(u)*np.abs(u)**1.8*520; gx,gy=np.meshgrid(xs,xs); sheets('F13Land','field',np.stack([gx.ravel(),gy.ravel(),fh(gx,gy).ravel()],1),[[j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i] for j in range(n-1) for i in range(n-1)],gm)
    m=rivermat13(); MV['river13']=m; X_=np.linspace(-230,230,70); P=[(x,RIV(x)+s*6.4,-1.55) for x in X_ for s in(-1,1)]; sheets('F13River','field',P,[[2*i,2*i+1,2*i+3,2*i+2] for i in range(69)],m,None,False)
    # mountains: three walls of them, each paler than the last, a saddle under the two gates
    def mf(): p,(x,y,z)=_pos(); n=_noise(p,.030,7,.4); sl=_nz(); g=_mixc((n*1.1).step(.35,.65),_rgb('g1',(.030,.075,.030)),_rgb('g2',(.11,.17,.060))); c=_mixc(_noise(p,.08,5),_rgb('r1',(.085,.090,.105)),_rgb('r2',(.27,.26,.26))); k=(sl+(n-.5)*.7-z*.0022).step(.30,.52); c=_mixc(k,c,g); s=((z+(n-.5)*55)*.01).step(1.15,1.5); c=_mixc(s*sl.step(.25,.55),c,_rgb('s',(.72,.76,.84))); d=((x*x+y*y)**.5*.0022).step(.15,1.); hz=_mixc((x/260+.5).step(0,1.),_rgb('z1',(.52,.44,.33)),_rgb('z2',(.19,.045,.055))); return _mixc(d*.60,c,hz),n,d*.16
    mm=nodesmat('w13_mount',mf,.95); MV['mnt13']=mm; M=C.Mesh(); nu,nv=220,20
    for R0,H,sd in((165,58,4),(240,105,5),(350,165,6)):
        g=np.random.default_rng(sd); ph=g.uniform(0,6.28,9); vs=[]
        for j in range(nv):
            v=j/(nv-1)
            for i in range(nu): a=2*pi*i/nu; rid=sum(abs(sin(a*f+ph[k]))*w for k,(f,w) in enumerate(((2.,.46),(5.,.27),(11.,.13),(23.,.07)))); aa=(a+pi)%(2*pi)-pi; hh=H*(.34+rid)*(1-.50*math.exp(-(aa/.55)**2)); w=v**1.15; jag=(abs(sin(a*31+v*7+ph[5]))+abs(sin(a*63-v*13+ph[6])))*.05*H*(v*(1.15-v)); R=R0*(1+w*.42)+jag*2; vs.append((sin(a)*R,cos(a)*R,hh*w+jag-6))
        M.add(vs,[[j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i] for j in range(nv-1) for i in range(nu)],mm,'x',True)
    o=put(M,'F13Mountains','field',shadow=False); SETS.setdefault('road',[]).append(o)
    # ruins of something that stood here before there was a village
    M=C.Mesh(); N=C.Mesh()
    def col(x,y,h,lean=0.,r_=1.1):
        z=float(fh(x,y)); i0=len(M.v); nn=14; lathe(M,(0,0,0),[(r_*1.6,-1),(r_*1.6,.6),(r_*1.15,1.0),(r_,1.3)],st,nn,False); M.add([(cos(2*pi*k/nn)*r_*(1+.05*(k%2)),sin(2*pi*k/nn)*r_*(1+.05*(k%2)),(1.2 if j==0 else 1.2+(h-1.2)*.5 if j==1 else h+.9*sin(k*1.9+x)+.5*sin(k*3.1))) for j in range(3) for k in range(nn)]+[(0,0,h-.3)],[[j*nn+k,j*nn+(k+1)%nn,(j+1)*nn+(k+1)%nn,(j+1)*nn+k] for j in(0,1) for k in range(nn)]+[[2*nn+k,2*nn+(k+1)%nn,3*nn] for k in range(nn)],st,'x'); T=Matrix.Translation((x,y,z))@RY(lean); [M.v.__setitem__(i,T@V(M.v[i])) for i in range(i0,len(M.v))]
    def drum(x,y,yaw,L=3.,r_=1.1): z=float(fh(x,y)); i0=len(M.v); lathe(M,(0,0,-L/2),[(0,0),(r_,0),(r_*.97,L/2),(r_,L),(0,L)],st,14,False); T=Matrix.Translation((x,y,z+r_*.75))@RZ(yaw)@RY(pi/2); [M.v.__setitem__(i,T@V(M.v[i])) for i in range(i0,len(M.v))]
    for i,(x,y,h,l) in enumerate(((-24,21,11,.03),(-17,23,7,-.06),(-9,24,13,.0),(-1,24.5,13,.02),(9,24,4.5,.12),(17,23,9,-.05),(27,24,12,.04),(-40,20,8,.08),(41,22,6,-.1),(-27,-24,6,.05),(28,-27,9,-.07),(-46,-20,10,.04),(44,-24,5,.1),(-62,24,12,0),(64,25,10,0))): col(x,y,h,l); i%2 and drum(x+3.4,y-3.,i*1.3); i%3==0 and drum(x-4.,y-2.2,i*2.1,2.2)
    bx(M,(-5,24.2,14.1),(11,2.7,1.6),st,RY(.01),.2); bx(M,(-5,24.2,15.4),(8.4,2.2,1.1),st,RY(.03),.2)
    for x0,y0,yw_ in((-33,27,.3),(35,29,-.35)):   # arches, half of them gone
        z=float(fh(x0,y0)); T=Matrix.Translation((x0,y0,z))@RZ(yw_)
        for j in range(13):
            a=pi*j/12
            if (x0<0 and j in(8,9,10)) or (x0>0 and j in(3,4)): continue
            p=T@V((cos(a)*6,0,6+sin(a)*6)); bx(M,p,(2.1,2.2,1.55),st,RZ(yw_)@RY(pi/2-a),.16)
        for s in(-1,1): [bx(M,T@V((s*6,0,1+1.9*k)),(2.3,2.4,1.85),st,RZ(yw_+.05*k),.16) for k in range(3)]
    for i in range(170):
        x=q.uniform(-85,85); y=q.choice((q.uniform(-34,-9),q.uniform(7,26),q.uniform(40,75)))
        if abs(y+3)<5.5: continue
        s=q.uniform(.22,.75) if q.random()<.75 else q.uniform(.9,2.2); s=min(s,.34) if y<-7 else s; rock(N,(x,y,float(fh(x,y))+s*.12),s,q,(rk,st)[i%2],.72)
    for i in range(70): x=q.uniform(-60,60); y=-3-3*sin(x*.05)+q.uniform(-4.6,4.6); s=q.uniform(.5,1.1); bx(N,(x,y,float(fh(x,y))+.05),(s,s*.8,.35),st,RZ(q.uniform(0,3))@RX(q.uniform(-.35,.35)),.06)   # paving that no longer lies flat
    wd_=mat('w13_wood',(.14,.085,.05),.9)
    for x,y,a in((-20,-8.5,.4),(14,-10,-.7),(33,8,.3)):   # carts somebody left in a hurry
        z=float(fh(x,y)); T=Matrix.Translation((x,y,z+1.))@RZ(a)@RX(.28); bx(N,T@V((0,0,0)),(3.4,1.9,.2),wd_,RZ(a)@RX(.28),.03); [bx(N,T@V((0,s*.95,.4)),(3.4,.12,.7),wd_,RZ(a)@RX(.28),.03) for s in(-1,1)]; [N.tube([T@V((-.7+cos(w)*.95,s*1.15,-.1+sin(w)*.95)) for w in np.linspace(0,2*pi,17)],.09,wd_,'x',n=5) for s in(-1,1)]; [N.tube([T@V((1.6,s*.5,0)),T@V((4.2,s*.5,-.6))],.08,wd_,'x',n=5) for s in(-1,1)]
    put(M,'F13Ruins','field'); put(N,'F13Rocks','field')
    M=C.Mesh(); g=[mat('v5_blade%d'%i,c,.9) for i,c in enumerate(((.12,.30,.05),(.24,.40,.09),(.34,.42,.12)))]
    for i in range(5200):   # grass that has not burnt yet
        x=q.uniform(-70,24); y=q.uniform(-34,26)
        if abs(y+3+3*sin(x*.05))<4.6 or x>0 and q.random()<x/24: continue
        z=float(fh(x,y)); h=q.uniform(.25,.75); a=q.uniform(0,6.28); M.add([(x-cos(a)*.06,y-sin(a)*.06,z),(x+cos(a)*.06,y+sin(a)*.06,z),(x+q.uniform(-.25,.25),y+q.uniform(-.2,.2),z+h)],[[0,1,2]],g[i%3],'x')
    put(M,'F13Grass','field',shadow=False)
    T_=[]
    for k in range(2): M=C.Mesh(); pine(M,random.Random(k+3)); o=static(M,'FPine%d'%k); o.location=(0,-900,0); T_.append(o)
    PT_=[]
    for i in range(210):
        a=q.uniform(0,6.283); R=q.uniform(74,150); x,y=cos(a)*R,sin(a)*R
        if abs(y-RIV(x))<9 or x>55 and abs(y)<40: continue
        PT_.append((i%2,x,y,float(fh(x,y))-.4,i,q.uniform(.9,1.9)))
    for k in range(2):   # the whole forest is one thing: far away, nobody sees a single tree move
        me=T_[k].data; n=len(me.vertices); v=np.zeros(n*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); Q=[p for p in PT_ if p[0]==k]; W_=np.concatenate([np.stack([(v[:,0]*cos(r_)-v[:,1]*sin(r_))*s_+x,(v[:,0]*sin(r_)+v[:,1]*cos(r_))*s_+y,v[:,2]*s_+z],1) for _,x,y,z,r_,s_ in Q]); F_=[tuple(p.vertices) for p in me.polygons]; nm=bpy.data.meshes.new('FForest%d'%k); nm.from_pydata(W_.tolist(),[],[tuple(i+j*n for i in f) for j in range(len(Q)) for f in F_]); [nm.materials.append(m) for m in me.materials]; mi=np.zeros(len(F_),int); me.polygons.foreach_get('material_index',mi); nm.polygons.foreach_set('material_index',np.tile(mi,len(Q))); sm=np.zeros(len(F_),bool); me.polygons.foreach_get('use_smooth',sm); nm.polygons.foreach_set('use_smooth',np.tile(sm,len(Q))); o=bpy.data.objects.new('FForest%d'%k,nm); SC.collection.objects.link(o); o.visible_shadow=False; place('field',o)
    MV['pineK']=T_
    fr=[]
    for k in range(4): M=C.Mesh(); isle13(M,k,rk,gr,st,random.Random(k+60)); o=static(M,'IslK%d'%k); o.location=(0,-900,0); fr.append(o)
    MV['isl13']=[]
    for i,(x,y,z,k,s) in enumerate(((-34,66,38,0,1.),(40,72,30,2,1.1),(-62,110,70,1,1.1),(70,120,60,3,1.2),(8,96,62,2,1.3),(-20,150,96,3,1.3),(36,170,110,0,1.6),(-110,90,54,0,1.4),(118,84,48,2,1.8),(-54,30,52,2,.9),(58,28,56,0,.8),(0,210,130,1,1.5),(-90,190,120,2,2.),(104,200,104,1,1.6),(-26,-50,60,0,.9),(34,-60,70,2,1.),(-80,-70,80,1,1.1),(90,-80,66,3,1.1))): o=again(fr[k],'field',(x,y,z),i*1.7,s,'Isl%d'%i); o.rotation_mode='XYZ'; o.visible_shadow=False; MV['isl13'].append((o,V((x,y,z)),i)); [SETS[k_].append(o) for k_ in('vale','road') if y>60]
    [bpy.data.objects.remove(o) for o in fr]
    def cf(): p,(x,y,z)=_pos(); n=_noise(p,.045,6,.5); k=((n-.5)*.9+_nz()*.5+.15); s=(x/130+(n-.5)*.6).step(-.5,.5); c=_mixc(s,_mixc(k.step(.0,.7),_rgb('a',(.16,.13,.13)),_rgb('b',(.95,.74,.48))),_mixc(k.step(.0,.7),_rgb('c',(.018,.010,.014)),_rgb('d',(.34,.045,.035)))); return c,n,.10+k.step(.3,.8)*.16+_val('fl',0.)*n
    MV['cld13']=cm=nodesmat('w13_cloud',cf,1.); M=C.Mesh(); r=random.Random(5)
    for i in range(64): a=r.uniform(0,6.28); R=r.uniform(95,330); s=r.uniform(7,15)*(1+R/500); puffy(M,(cos(a)*R,sin(a)*R,r.uniform(44,66)+R*.05),s,cm,r)
    o=put(M,'F13Clouds','cloud13',shadow=False)
# ================================================================ the forest road
def rh(x,y): x,y=np.asarray(x,float),np.asarray(y,float); c=2.2*np.sin(y*.045); d=np.abs(x-c); return .10*np.sin(x*.7+y*.4)+np.clip((d-5.5)/9,0,None)**1.4*2.4+.5*np.sin(y*.10+1)*np.clip((d-5)/8,0,1)-.16*np.exp(-((d-1.3)/.55)**2)
def road13():
    q=random.Random(88)
    def fn():
        p,(x,y,z)=_pos(); n=_noise(p,.45,6,.6); n2=_noise(p,2.1,4,.5); w=((x-(y*.045).sin()*2.2).abs()+(n-.5)*2.6).step(3.4,5.0); d=_mixc((n*.6+n2*.55).step(.35,.75),_rgb('a',(.095,.066,.042)),_rgb('b',(.27,.20,.130))); g=_mixc((n*.6+n2*.5).step(.35,.72),_rgb('g1',(.030,.070,.020)),_rgb('g2',(.13,.20,.050))); c=_mixc(w,d,g); t=_val('t'); dd=((x-_val('cx'))**2+(y-_val('cy'))**2)**.5; R_=_val('cr',1.); H_=_val('heat',0.); v=_v(x+(n-.5)*1.8,y+(n2-.5)*1.4,0.); ck=(1-_voro(v,.42,'DISTANCE_TO_EDGE').step(.006,.06))+(1-_voro(v,1.1,'DISTANCE_TO_EDGE').step(.004,.045))*.5; nr=(1-(dd/R_).step(.55,1.))*H_; fr=(1-((dd-R_).abs()/1.2)).op('MAXIMUM',0.)*H_; k=(ck*nr+fr*n2.step(.4,.6)*.7).op('MINIMUM',1.5); return _mixc(k.step(.03,.35),c,_mixc(k.step(.4,1.),_rgb('c1',(1,.40,.05)),_rgb('c2',(1,.84,.46)))),n*.7+n2*.3-ck*nr*.6,k*(1.9+.5*(t*3+dd).sin())
    MV['rd13']=gm=nodesmat('w13_road',fn,.95); n=150; u=np.linspace(-1,1,n); xs=np.sign(u)*np.abs(u)**1.6*190; gx,gy=np.meshgrid(xs,xs); sheets('R13Land','road',np.stack([gx.ravel(),gy.ravel(),rh(gx,gy).ravel()],1),[[j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i] for j in range(n-1) for i in range(n-1)],gm)
    MV['trees13']=[]; oaks=[]
    for k in range(2): M=C.Mesh(); oaktree(M,random.Random(k+13),1.0,0); o=static(M,'ROak%d'%k); o.location=(0,-900,0); oaks.append(o)
    for i in range(190):
        y=q.uniform(-62,120); s_=1 if i%2 else -1; d=q.uniform(8.5,16) if i<84 else q.uniform(16,62); x=2.2*sin(y*.045)+s_*d
        if y>46 and abs(x)<26+(y-46)*.6: continue
        pn=q.random()<.62; o=again(MV['pineK'][i%2] if pn else oaks[i%2],'road',(x,y,float(rh(x,y))-.25),i,q.uniform(.8,1.45)*(1. if pn else 1.05)); o.rotation_mode='XYZ'; MV['trees13'].append((o,i*1.0,1. if pn else .5))
    M=C.Mesh(); rk=MV['rk13']
    for i in range(70): y=q.uniform(-50,60); s_=q.choice((-1,1)); x=2.2*sin(y*.045)+s_*q.uniform(5.2,12); s=q.uniform(.2,.9); rock(M,(x,y,float(rh(x,y))+s*.1),s,q,rk,.7)
    wd_=mat('w13_wood',(1,1,1))
    for s_ in(-1,1):   # a fence that has seen better days
        for i in range(26):
            y=-44+3.1*i; x=2.2*sin(y*.045)+s_*5.9; z=float(rh(x,y))
            if (i*7+int(s_))%9==0 or abs(y-6)<7: continue
            M.tube([(x,y,z-.2),(x+.06*sin(i*3),y,z+1.35)],.10,wd_,'x',n=5); y2=y+3.1; x2=2.2*sin(y2*.045)+s_*5.9; [M.tube([(x,y,z+h),(x2,y2,float(rh(x2,y2))+h+.1*sin(i*2+h))],.055,wd_,'x',n=4) for h in(.55,1.05)]
    g=[mat('v5_blade%d'%i,(1,1,1)) for i in range(3)]
    for i in range(4200):
        y=q.uniform(-42,42); x=2.2*sin(y*.045)+q.choice((-1,1))*q.uniform(4.2,15); z=float(rh(x,y)); h=q.uniform(.25,.8); a=q.uniform(0,6.28); M.add([(x-cos(a)*.05,y-sin(a)*.05,z),(x+cos(a)*.05,y+sin(a)*.05,z),(x+q.uniform(-.25,.25),y+q.uniform(-.2,.2),z+h)],[[0,1,2]],g[i%3],'x')
    put(M,'R13Small','road')
    for k in range(3):   # the village they come from
        M=C.Mesh(); chalet(M,k,*((7.6,7.4,3.3),(8.8,7.6,3.5),(6.8,7.0,3.1))[k]); o=static(M,'RChalet%d'%k); o.location=(0,-900,0)
        for x,y,a,s in(((-15,62,.3,1.1),(20,74,-.5,1.1)),((13,58,-.2,1.05),(-26,80,.5,1.1)),((-4,84,0,1.2),(32,60,-.7,1.)))[k]: again(o,'road',(x,y,float(rh(x,y))-1.4 if abs(x)<14 else float(rh(x,y))-2.2),a,s)
        bpy.data.objects.remove(o)
    [bpy.data.objects.remove(o) for o in(*oaks,*MV['pineK'])]
def flags13():   # Eldoria: banners on poles that show where the wind comes from, and the name of the place
    M=C.Mesh(); MV['flag13']=[]; wd_=mat('w13_wood',(1,1,1)); cs=((.55,.07,.06),(.80,.55,.12),(.10,.26,.34),(.16,.34,.14))
    for i,(x,y,h) in enumerate(((5.3,-2.5,8.5),(-5.4,6.5,9.),(5.5,13.5,9.4),(-5.3,19.5,9.),(5.3,26.,9.6),(-5.2,30,10.),(-3.9,-9,7.6))):
        z=vh(x,y); M.tube([(x,y,z),(x,y,z+h)],.09,wd_,'x',n=6); M.ball((x,y,z+h+.12),.17,gold(),'x'); MV['flag13'].append((place('vale',cloth('V13Flag%d'%i,mat('w13_flag%d'%(i%4),cs[i%4],.85,sheen=.3),12,7)),V((x,y,z+h-.15))))
    put(M,'V13Poles','vale')
def flagset(t,wind=1.,d=(1,.35)):   # a flag is a wave that is nailed down at one end. wind 0: it hangs
    u,v,_=grid(12,7); k=min(1,wind)
    for i,(o,p) in enumerate(MV['flag13']): w=(u**.9)*(.16+.30*k)*np.sin(u*6.5-t*(3+6*k)-i*1.3+v*.8)*min(1.,.15+wind); L=2.9*u; an=(1-k)*1.38; P=np.stack([p.x+L*cos(an)*d[0]-w*d[1]*2,p.y+L*cos(an)*d[1]+w*d[0]*1.3,p.z-v*1.5*(1-.25*u)-L*sin(an)-.25*u*u*k],1); o.data.vertices.foreach_set('co',P.ravel().astype(np.float32)); o.data.update()
def build13():
    for k in('wood','throne','none'): SETS.setdefault(k,[])
    mat('b10_rock',(.10,.085,.082),.9); mat('b10_stone',(.16,.14,.13),.85)   # names fx10 asks for
    MV['wtrees']=[]; MV['seat']=(0,0,0); MV['ruinm']=None
    for f in(vale,flags13,sky13,gates13,field13,road13): q=time.time(); f(); print(f.__name__,round(time.time()-q,1),flush=True)
    for o in SC.objects:
        if o.name.startswith(('F13Land','F13Mount','F13River','W13Sky','IslK','F13Grass')): o.visible_shadow=False
    MV['cloudhide']=[o for o in SETS['vale'] if 'loud' in o.name]; MV['vtrees']=[(o,i*1.3,1. if 'Pine' in o.name else .55) for i,o in enumerate(o for o in SETS['vale'] if o.name[:5] in('VOak0','VOak1','VPine'))]; [setattr(o,'rotation_mode','XYZ') for o,_,_ in MV['vtrees']]
