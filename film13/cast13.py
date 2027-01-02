"""New in Episode 8: Nyxara, queen of shadows, and her wings; Lyra's road clothes; a little girl of Eldoria; five soldiers of heaven and five of hell, no old one among them; the crowds behind them; what flies, and the two giants that walk."""
from cast12 import *
from cast12 import static_
from cast5 import H,_shell,ears,nose,blush,hairdo,boots,linen,leather,gold
from cast3 import _sq
import cast2,cast4,cast5,cast9,stage
from stage import C,fxo,energy,attr,grid,X,_v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing
from cast9 import horns9,lit9,runes,cape9
Z=lambda n,c,*a,**k:mat(n,c,*a,**k)
# ================================================================ Lyra, dressed for the road. the face, the hair and the girl in them are the ones of Episode 1
def lyra13(src):
    import inspect; s=inspect.getsource(src); a=s.index("        M.box((0,-.01,2.72)"); b=s.index("        # copper hair"); new='''        tn=mat('l_tunic_top',(.78,.70,.55),.9,sheen=.2); ck=mat('l_cloak_top',(.060,.17,.13),.9,sheen=.35); db=mat('l_boot13',(.070,.034,.018),.55); df=mat('l_fold13',(.15,.075,.040),.65)
        M.box((0,-.01,2.98),(1.90,1.06,1.92),tn,'torso',.09); skirt(M,tn,1.25,1.30,hem,18); M.tube([(sin(a)*1.20,cos(a)*1.20*.72,1.28) for a in[2*pi*i/36 for i in range(37)]],.030,rib,'torso',n=5); belt(M,2.14,lt,br,2.0); M.box((.34,-.60,1.90),(.14,.06,.62),lt,'torso',.02)
        [M.tube([(s*.10,-.56,3.95),(s*.07,-.57,3.5),(s*.02,-.57,3.15)],.022,rib,'torso',n=5) for s in(-1,1)]; [M.tube([(-.15,-.585,3.72-.15*i),(.15,-.585,3.64-.15*i)],.016,lt,'torso',n=4) for i in range(4)]; [M.ball((.72-.02*i,-.56,2.5+.2*i),.02,br,'torso') for i in range(5)]
        [M.tube([(sin(q)*(.92+.10*k),-cos(q)*(.66+.08*k)+.03,4.0-.16*k-.06*cos(q)) for q in[i*2*pi/28 for i in range(29)]],.17-.03*k,ck,'torso',n=9) for k in(0,1)]; M.ball((0,-.74,3.86),.13,br,'torso',(1,.5,1)); M.ball((0,-.80,3.86),.065,mat('l_stone',(.15,.75,.55),.2,emit=.5),'torso')
        for S,s in sides: sheet(M,((s*.0,s*1.06,.60,3.98),(s*.03,s*1.42,1.18,2.05)),.05,ck,tailw(S),10); M.tube([(s*.02,1.20,2.04),(s*.7,1.24,2.02),(s*1.42,1.16,2.06)],.035,hem,tailw(S),n=5); sheet(M,((s*.98,s*1.22,-.20,3.90),(s*1.10,s*1.55,.10,2.75)),.05,ck,'armU.'+S,6)
        for S,s in sides:
            X_=s*1.41; M.box((X_,0,3.42),(.90,.90,1.08),tn,'armU.'+S,.08); M.tube([(X_+sin(a)*.50,-cos(a)*.50,2.96) for a in[i*pi/10 for i in range(21)]],.045,rib,'armU.'+S,n=6); M.box((X_,0,2.55),(.90,.90,.62),lt,'armL.'+S,.08); [M.tube([(X_-.24,-.47,2.34+.13*i),(X_+.24,-.47,2.42+.13*i)],.02,hem,'armL.'+S,n=4) for i in range(4)]
        boots(M,db,.78,df); [M.box((s*.505,-.60,.30+.20*i),(.52,.05,.07),df,'legL.'+S,.02) for S,s in sides for i in range(3)]; M.box((1.12,-.12,1.75),(.42,.80,.66),lt,'torso',.10); M.box((1.34,-.12,1.88),(.05,.72,.36),mat('l_fold',(.46,.24,.11),.7),'torso',.05); M.tube([(.98,-.10,2.0),(.5,-.62,2.95),(-.72,-.60,3.92),(-.80,.0,4.05),(-.60,.60,3.8),(.6,.62,2.7),(.98,.1,2.0)],.05,lt,'torso',n=6,flat=.5)
'''; exec(compile(s[:a].replace('def lyra','def _ly13')+new+s[b:].replace("extra=x,bulk=.80)","extra=x,bulk=.80,tails=True)"),'lyra13','exec'),cast5.__dict__); return cast5.__dict__['_ly13']()
def girl():   # the one who looks up first
    def x(M):
        h=mat('Girl_hair',(.62,.40,.16),.55); sk=mat('Girl_skin',(.94,.72,.60),.5); d=mat('gl_dress_top',(.62,.20,.16),.9); cr=mat('gl_cream',(.90,.84,.70),.9); skirt(M,d,1.45,1.5,cr); M.box((0,-.55,2.85),(1.1,.07,1.3),cr,'torso',.04); M.tube([(sin(q)*.68,-cos(q)*.53+.02,4.0) for q in[i*pi/12 for i in range(25)]],.09,cr,'torso',n=7); hairdo(M,h,'braids'); ears(M,sk); nose(M,sk,.05); blush(M,(.96,.46,.38)); [add(M,horn([H(s*.60,-.10,.52),H(s*.86,-.06,.74),H(s*.72,-.02,.40)],.12,0,6,9,.5),mat('gl_bow',(.12,.42,.50),.8),'head') for s in(-1,1)]
        for i in range(7): X_=-.45+.15*i; add(M,horn([H(X_*.6,-.40,.76),H(X_*1.05,-.78,.56),H(X_*1.15,-.74,.24+.05*abs(i-3))],.12,0,7,12,.6),h,'head')
    return cast4.make('Girl',skin=(.94,.72,.60),top=(.62,.20,.16),pants=(.5,.44,.36),shoe=(.14,.08,.05),hair=None,haircol=(.62,.40,.16),eye=(.13,.34,.55),brow=(.40,.24,.08),extra=x,bulk=.86)
# ================================================================ Nyxara
def nyxara():
    def x(M):
        a=Z('ny_black',(.016,.012,.022),.20,metal=.85); b=Z('ny_plate',(.055,.038,.080),.28,metal=.88); ed=Z('ny_edge',(.36,.28,.50),.22,metal=.96); ru=vein('ny_glow',(.52,.10,1),2.0); cl=Z('ny_cloth_top',(.022,.012,.040),.8,sheen=.5); hr=Z('ny_hair',(.020,.012,.035),.36,sheen=.4); h2=Z('ny_hair2',(.16,.060,.30),.4); sk=Z('Nyxara_skin',(.62,.52,.62),.48); r=random.Random(13)
        cuirass(M,a,b,ed,ru); [plate(M,(0,0,2.62-.22*i),(1.02-.05*i,.72-.03*i,.30),(-1.25,1.25),(-.5,.7),(a,b)[i%2],'torso',ed) for i in range(3)]; M.ball((0,-1.0,3.42),.14,ru,'torso',(.8,.5,1.5)); belt(M,2.06,a,ed,2.0)
        for s in(-1,1): runes(M,[(s*.20,-.97,3.72),(s*.44,-.98,3.44),(s*.24,-.96,3.08),(s*.40,-.86,2.72)],ru,'torso',.022); [add(M,horn([(s*(.10+.16*i),-.90,3.02-.10*i),(s*(.45+.14*i),-1.0,3.28-.10*i),(s*(.86+.06*i),-.80,3.62-.16*i)],.085,0,6,10,.7),(ed,a)[i%2],'torso') for i in range(3)]
        for j in range(9): q=-2.0+.5*j; L=1.35+.20*(j%2); plate(M,(sin(q)*.34,-cos(q)*.12,1.55),(.92,.74,L*.72),(q-.24,q+.24),(-1.25,.5),(a,b)[j%2],'torso',ed if j%2==0 else None,6,9)
        [sheet(M,((x0,x1,y0,2.0),(x0*1.35,x1*1.35,y0*1.9,.04)),.05,cl,'torso' if y0<0 else tailw('L' if x0>=0 else 'R'),12) for x0,x1,y0 in((-.42,.42,-.78),(0,.95,.66),(-.95,0,.66))]; runes(M,[(0,-.86,1.9),(-.13,-.98,1.45),(.12,-1.10,1.0),(-.08,-1.24,.55),(0,-1.34,.2)],ru,'torso',.028)
        for S,s in sides:
            X_=s*1.42; [plate(M,(X_+s*(.10-.02*j),0,4.02-.22*j),(.94-.08*j,.86-.05*j,.54),(-pi,pi),(.04,1.45) if j==0 else (.08,.6),(a,b)[j%2],'armU.'+S,ed) for j in range(3)]; [add(M,horn([(X_+s*(.05+.20*j),.05,4.34-.08*j),(X_+s*(.34+.26*j),.12,5.0-.16*j),(X_+s*(.20+.42*j),.30,5.75-.42*j)],.12,0,7,13,.75),(ed,a,ed)[j],'armU.'+S) for j in range(3)]
            sleeve(M,(X_,0),(.53,.53),(2.98,2.05),a,'armL.'+S,.16,ed); runes(M,[(X_-.1,-.63,2.9),(X_+.06,-.64,2.6),(X_-.08,-.60,2.3)],ru,'armL.'+S,.024); [add(M,horn([(X_+s*.5,.0,2.85-.2*j),(X_+s*.84,.12,2.92-.16*j),(X_+s*.98,.30,3.28-.2*j)],.09,0,6,9),ed,'armL.'+S) for j in range(3)]; [add(M,horn([(X_+(-.30+.2*j),-.44,2.10),(X_+(-.31+.2*j),-.62,1.95),(X_+(-.28+.19*j),-.58,1.68)],.07,0,5,7,.8),ed,'armL.'+S) for j in range(4)]
            sleeve(M,(s*.505,0),(.57,.57),(1.06,.12),a,'legL.'+S,.08,ed); plate(M,(s*.505,-.26,1.16),(.40,.38,.42),(-1.4,1.4),(-1.2,1.3),b,'legL.'+S,ed); add(M,horn([(s*.505,-.60,1.1),(s*.505,-.84,1.4),(s*.505,-.76,1.86)],.12,0,6,10),ed,'legL.'+S); plate(M,(s*.505,-.22,.02),(.56,.72,.32),(-1.6,1.6),(.05,1.4),b,'legL.'+S)
        # a collar like an opened flower of knives
        [add(M,horn([(sin(q)*.84,cos(q)*.60,3.96),(sin(q)*1.16,cos(q)*.92,4.55),(sin(q)*1.24,cos(q)*1.05,5.25-.12*abs(j-4))],.15,0,7,14,.7),(a,ed)[j%2],'torso') for j,q in enumerate(np.linspace(-1.25,1.25,9))]
        cap=[_shell(2*pi*i/36,pi/2+((.50-1.15*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,.055) for j in range(9) for i in range(36)]; add(M,(cap,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),hr,'head')
        W_=lambda p:(lambda k:{'head':1-k,'torso':k})(min(1,max(0,(4.3-p.z)/1.4)))
        for i in range(36): q=.98+(2*pi-1.96)*i/35; X_=sin(q); Y_=-cos(q); L=3.1+.5*sin(i*2.7); add(M,horn([H(X_*.20,Y_*.2+.10,.82),H(X_*.72,Y_*.74,.56),H(X_*.84,Y_*.88+.05,-.20),H(X_*.95,Y_*1.05+.30,-1.3),H(X_*1.05+.14*sin(i*3),Y_*1.1+.66,-L)],.15,0,7,18,.55),(hr,hr,h2)[i%3],W_)
        [add(M,horn([H(s*(.05+.06*k),-.42,.82),H(s*(.42+.08*k),-.80,.52),H(s*(.68+.03*k),-.74,.0),H(s*(.74+.02*k),-.66,-.75-.3*k),H(s*(.66+.06*k),-.64,-1.5-.3*k)],.105,0,7,18,.6),(hr,h2,hr)[k],W_) for s in(-1,1) for k in(0,1,2)]
        # the crown: a moon with its points up, and something violet that hangs in it
        [add(M,horn([H(s*.12,-.66,.52),H(s*.62,-.62,.66),H(s*.98,-.36,1.10),H(s*.92,-.10,1.75),H(s*.62,.0,2.20)],.12,0,8,20,.75),ed,'head') for s in(-1,1)]; [add(M,horn([H(s*(.20+.20*k),-.62,.56),H(s*(.25+.24*k),-.60,.90),H(s*(.24+.22*k),-.50,1.25-.14*k)],.07,0,6,10,.8),a,'head') for s in(-1,1) for k in range(3)]; M.ball(H(0,-.74,.50),.10,ru,'head',(.7,.6,1.6)); M.ball(H(0,-.55,1.25),.11,ru,'head',(.8,.8,1.5)); M.tube([H(s_*.72,-.64+.05*abs(s_),.47+.05*abs(s_)) for s_ in np.linspace(-1,1,13)],.035,ed,'head',n=6)
        nose(M,sk,.05); ears(M,sk); ls=Z('ny_lash',(.03,.012,.05),.6); [M.tube([H(s*(.10+.11*j),-.614,.135+.06*sin(j*.8)) for j in range(5)],[.012,.020,.024,.022,.004],ls,'head',n=5) for s in(-1,1)]; [runes(M,[H(s*.27,-.617,-.10),H(s*.30,-.617,-.24),H(s*.27,-.616,-.42)],ru,'head',.014) for s in(-1,1)]; M.box(H(0,-.608,-.335),(.20,.012,.035),Z('ny_lip',(.26,.05,.24),.4),'head',0)
    return cast4.make('Nyxara',skin=(.62,.52,.62),top=(.02,.014,.03),pants=(.02,.014,.03),shoe=(.02,.014,.03),hair=None,haircol=(.02,.012,.035),eye=(.58,.16,1),brow=(.03,.012,.05),extra=lambda M:(x(M),lit9(M,'ny_eyelit',(.56,.12,1),1.6)),bulk=.84,tails=True)
class Shadow:   # her wings are not feathers: they are what light leaves behind, and they never hold one shape
    def __init__(s,name,n=5):
        s.n=n; nu,nv=16,20; s.nu,s.nv=nu,nv; u,v,f=grid(nu,nv); s.u,s.v=u,v; M=C.Mesh()
        def fn():
            x,y,z=_attr('uv'); t=_val('t'); w=_noise(_v(x*1.7+z*3.1,y*3.4-t*.75,z*2+t*.12),1.5,6,1.1); w2=_noise(_v(x*5+z,y*8-t*1.6,z*5),1.4,3,.6); ed=(x*(1-x)*4).op('MAXIMUM',0.)**.55; k=ed*1.05+(w-.5)*1.5+(w2-.5)*.4-y*.62-.06; rim=(1-((k-.13)/.10).abs()).op('MAXIMUM',0.); vn=(1-(w-.5).abs()/.035).op('MAXIMUM',0.)*k.step(.1,.4)
            return k.step(.03,.14)*_val('al',1.)*.97,_mixc((rim+vn*.7).op('MINIMUM',1.),_mixc(w.step(.35,.7),_rgb('a',(.006,.003,.012)),_rgb('b',(.055,.018,.12))),_rgb('c',(.55,.15,1))),.45+(rim*1.5+vn*.9)*_val('g',1.)
        s.m=energy(name,fn); [M.add([(0,0,0)]*len(u),f,s.m,'x',True) for _ in range(2*n)]; s.o=fxo(M,name); attr(s.o,'uv',np.concatenate([np.stack([u,v,0*u+k*1.37],1) for k in range(2*n)]))
    def set(s,r,t,sp=1.,g=1.,al=1.,size=1.,flow=1.):
        bpy.context.view_layer.update(); Mw=np.array(r.matrix_world@(r.pose.bones['torso'].matrix@r.pose.bones['torso'].bone.matrix_local.inverted())); P=[]
        for sd in(1,-1):
            for k in range(s.n):   # lobes, fanned from straight up to trailing on the ground
                a0=lerp(1.25,-.95,k/(s.n-1))*lerp(.75,1.,sp); L=(5.4,6.6,6.2,5.0,4.2)[k%5]*(.55+.45*sp)*size; v=s.v; u=s.u-.5; an=a0+.30*np.sin(t*1.5*flow+k*.9-v*2.6)*v-.75*v**1.6*(1-.3*k/(s.n)); wd=(.55+2.3*v**.8-1.1*v**3)*size*(.65+.35*sp); w=wd*u; x=.30+np.cumsum(np.cos(an.reshape(s.nv,s.nu)),0).ravel()*L/s.nv; z=3.55+np.cumsum(np.sin(an.reshape(s.nv,s.nu)),0).ravel()*L/s.nv; y=.66+.18*k+.75*v*v+.34*np.sin(t*2.2*flow+k*1.7+v*5+u*2)*v; P.append(np.stack([(x-np.sin(an)*w)*sd,y,z+np.cos(an)*w],1))
        P=np.concatenate(P); P=P@Mw[:3,:3].T+Mw[:3,3]; s.o.data.vertices.foreach_set('co',P.astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=al<=.01; setm(s.m,t=t,g=g,al=al)
from stage import setm
# ================================================================ the host of heaven, one of each
HEAV=[('Knight',1.34,(.86,.68,.58),'sword'),('Spearman',1.28,(.50,.34,.26),'pike'),('Warden',1.40,(.72,.54,.44),'shield'),('Archer',1.22,(.88,.74,.64),'bow'),('Commander',1.62,(.80,.62,.50),'blade')]
def celest(i):   # white steel like folded wings, a closed helm with light in the slit, a mantle of pale gold
    n,sc,skc,kd=HEAV[i]
    def x(M):
        w=Z('ce_white',(.60,.62,.68),.26,metal=.35); s_=Z('ce_silver',(.46,.52,.63),.22,metal=.96); g=Z('ce_gold',(1,.66,.22),.18,metal=.97); bl=Z('ce_blue_top',(.50,.63,.80),.8,sheen=.4); cr=Z('ce_cream_top',(.92,.86,.72),.8,sheen=.4); un=Z('ce_mail',(.30,.33,.40),.42,metal=.8); sy=vein('ce_light',(1,.72,.28),2.2); cl=(cr,bl,cr,bl,cr)[i]
        M.box((0,0,2.98),(2.04,1.06,1.98),un,'torso',.06)
        # a breastplate of overlapping feathers that meet in the middle
        for r_ in range(5):
            for s in(-1,1): [add(M,plume((s*(.14+.25*k),-.62-.18*(1-(k/4)**2),3.86-.33*r_-.05*k),(s*.55,-.10,-1),(0,-1,.1),.62,.19,.25),(w,s_,w)[(k+r_)%3] if r_<4 else g,'torso') for k in range(4)]
        M.tube([(0,-.88,3.9),(0,-.96,3.3),(0,-.86,2.3)],[.07,.09,.04],g,'torso',n=7); M.ball((0,-.97,3.42),.19,sy,'torso',(.75,.5,1.3)); [add(M,horn([(s*.10,-.96,3.42),(s*.46,-.98,3.62+.10*k),(s*(.86-.1*k),-.84,3.98+.02*k-.28*(k==1))],.06,0,6,9,.8),g,'torso') for s in(-1,1) for k in(0,1)]; belt(M,2.10,g,w,2.10)
        for j in range(9): q=-1.6+.4*j; add(M,plume((sin(q)*.96,-cos(q)*.56,2.08),(sin(q)*.18,-cos(q)*.16,-1),(sin(q),-cos(q),0),1.15+.28*(j%2==0),.25,.12),(w,g)[j%2],'torso')
        for S,s in sides:
            X_=s*1.55; [add(M,plume((X_-s*.35+s*.16*k,.25-.18*(k%3),4.10-.05*k),(s*1.,.1-.2*(k%3-1),-.22-.12*k),(0,0,1),1.05-.06*k,.26,.35),(w,s_,g)[k%3],'armU.'+S) for k in range(7)]; plate(M,(X_,0,3.96),(.74,.76,.50),(-pi,pi),(.04,1.45),w,'armU.'+S,g); sleeve(M,(X_,0),(.62,.62),(3.04,2.06),w,'armL.'+S,.18,g); [add(M,plume((X_+s*.52,.05,2.95-.28*k),(s*.5,.35,.9),(s,0,0),.62-.10*k,.14,.2),(g,w,g)[k],'armL.'+S) for k in range(3)]
            sleeve(M,(s*.505,0),(.575,.575),(1.08,.10),w,'legL.'+S,.10,g); plate(M,(s*.505,-.25,1.16),(.42,.38,.42),(-1.4,1.4),(-1.2,1.3),g,'legL.'+S,s_); add(M,plume((s*.95,.05,1.0),(s*.35,.45,.9),(s,0,0),.75,.15,.2),g,'legL.'+S); plate(M,(s*.505,-.24,.02),(.57,.74,.34),(-1.6,1.6),(.05,1.4),s_,'legL.'+S,g); plate(M,(s*.52,0,1.80),(.64,.64,.44),(-1.5,1.5),(-.9,.25),s_,'legU.'+S,g); sheet(M,((s*.0,s*1.0,.62,3.92),(s*.04,s*(1.45 if i==4 else 1.2),1.5 if i==4 else 1.1,.12 if i==4 else 1.25)),.05,cl,tailw(S),12)
        # the helm
        cap=[_shell(2*pi*q/36,pi/2+((-.10-.75*(1-cos(2*pi*q/36))/2)-pi/2)*j/9,.12) for j in range(10) for q in range(36)]; add(M,(cap,[[j*36+q,(j+1)*36+q,(j+1)*36+(q+1)%36,j*36+(q+1)%36] for j in range(9) for q in range(36)]),w if i!=1 else s_,'head') if i!=4 else None
        if i!=4: M.box(H(0,-.735,.02),(.98,.05,.14),sy,'head',.02); M.box(H(0,-.74,-.24),(.11,.06,.44),sy,'head',.02); M.tube([H(sin(q)*.79,-cos(q)*.76,.14) for q in np.linspace(-1.1,1.1,15)],.045,g,'head',n=6); [plate(M,H(s*.40,-.18,-.36),(.44,.66,.36),((-1.5,.35) if s<0 else (-.35,1.5)),(-1.1,1.1),w,'head',g,10,8) for s in(-1,1)]
        else: hairdo(M,Z('ce_hair',(.80,.72,.58),.5),'swept'); ears(M,Z(n+'_skin',skc,.5)); cast5.beard(M,Z('ce_hair',(1,1,1)),.30,.40,6); M.tube([H(sin(q)*.74,-cos(q)*.72,.36+.06*cos(q)) for q in[j*pi/14 for j in range(29)]],.07,g,'head',n=7); M.ball(H(0,-.80,.44),.11,sy,'head',(.8,.6,1.5))
        for s in(-1,1): [add(M,plume(H(s*.66,-.05+.10*k,.28-.16*k),(s*(.42+.16*k),.45,.95-.24*k),(s,0,0),(1.15,.95,.75)[k]*(1.25 if i in(0,4) else .8),.17,.2),(w,g,s_)[k],'head') for k in range(3)]
        if i==1: [add(M,plume(H(0,-.50+.26*j,.78+.05*j),(0,.55,1),(0,-1,.4),1.05-.07*j,.16,.3),(cl,g)[j%2],'head') for j in range(5)]
        if i==3: cast5.sheet(M,((-.9,.9,.66,4.95),(-.85,.85,.95,3.6)),.06,bl,'head',8)
        nose(M,Z(n+'_skin',skc,.5),.07); b='armL.R'; X_=-1.55; P=lambda u,v,w_=0:(X_+w_,-.12-u,2.12+v)
        if i==2:   # a shield as tall as a door, in front of his left arm
            sx=1.55; vs=[]; nu,nv=13,11
            for j in range(nv):
                v=j/(nv-1); hw=1.15*(1-.10*(2*v-1)**2)*(1 if v>.22 else .45+.55*(v/.22)**.7)
                for q in range(nu): u=q/(nu-1)*2-1; vs.append((sx+u*hw,-1.02-.42*(1-u*u),.35+4.3*v))
            M.add(vs,[[j*nu+q,j*nu+q+1,(j+1)*nu+q+1,(j+1)*nu+q] for j in range(nv-1) for q in range(nu-1)],w,'armL.L',True); M.add([(x_,y_+.10,z_) for x_,y_,z_ in vs],[[j*nu+q,(j+1)*nu+q,(j+1)*nu+q+1,j*nu+q+1] for j in range(nv-1) for q in range(nu-1)],s_,'armL.L',True); rim=[vs[q] for q in range(nu)]+[vs[j*nu+nu-1] for j in range(nv)]+[vs[(nv-1)*nu+q] for q in range(nu)][::-1]+[vs[j*nu] for j in range(nv)][::-1]; M.tube(rim,.07,g,'armL.L',n=6); M.ball((sx,-1.48,2.7),.30,sy,'armL.L',(1,.5,1)); [add(M,horn([(sx+cos(q)*.32,-1.47,2.7+sin(q)*.32),(sx+cos(q)*.9,-1.40,2.7+sin(q)*(1.5 if k%2 else 1.0))],.09,0,5,8,.9),g,'armL.L') for k,q in enumerate([j*pi/4 for j in range(8)])]
    return cast2.make(n,skin=skc,top=(.28,.31,.38),pants=(.30,.33,.40),shoe=(.66,.71,.80),hair=None,haircol=(.3,.2,.1),eye=(1,.72,.28) if i!=4 else (.30,.55,.90),brow=(.55,.46,.34),extra=x,bulk=1.0,tails=True)
def armsH():   # what they carry, origin in the fist, pointing up
    g=Z('ce_gold',(1,1,1)); w=Z('ce_silver',(1,1,1)); e=Z('ce_edge',(1,.72,.30),.25,emit=1.7); d=Z('ce_mail',(1,1,1)); O=[]
    def blade(M,z0,z1,wd,sc=1.): M.add([(0,0,z1),(wd,0,z1-1.1*sc),(wd*.8,0,z0),(-wd*.8,0,z0),(-wd,0,z1-1.1*sc),(0,-.10*sc,z0),(0,.10*sc,z0),(0,-.10*sc,z1-1.1*sc),(0,.10*sc,z1-1.1*sc)],[[0,1,7],[0,7,4],[0,8,1],[0,4,8],[1,2,5,7],[4,7,5,3],[1,8,6,2],[4,3,6,8]],e,'x')
    M=C.Mesh(); M.tube([(0,0,-.9),(0,0,.5)],.09,d,'x',n=8); [add(M,horn([(0,0,.45),(s*.55,0,.50),(s*.95,0,.95)],.13,0,6,9,.7),g,'x') for s in(-1,1)]; M.ball((0,0,-1.0),.15,g,'x'); blade(M,.6,4.9,.24); O.append(static_(M,'CeSword'))
    M=C.Mesh(); M.tube([(0,0,-4.),(0,0,4.9)],.085,w,'x',n=8); blade(M,4.9,7.3,.30); [add(M,horn([(s*.06,0,4.7),(s*.60,0,5.0),(s*.66,0,6.0)],.11,0,6,10,.7),g,'x') for s in(-1,1)]; [M.ball((0,0,z),.15,g,'x') for z in(-4,4.6,0)]; O.append(static_(M,'CePike'))
    O.append(None)
    M=C.Mesh(); a=np.linspace(-1.15,1.15,23); M.tube([(-1.0+cos(q)*2.4-1.4,0,sin(q)*2.75) for q in a],[.05+.10*cos(q*1.2) for q in a],g,'x',n=7); M.tube([(-1.0+cos(1.15)*2.4-1.4,0,z) for z in np.linspace(-2.5,2.5,9)],.022,e,'x',n=4); [add(M,horn([(-1.0+cos(q)*2.4-1.4,0,sin(q)*2.75),(-.5,0,s*3.1),(.1,0,s*3.5)],.10,0,6,9,.7),w,'x') for s,q in((1,1.1),(-1,-1.1))]; O.append(static_(M,'CeBow'))
    M=C.Mesh(); M.tube([(0,0,-1.3),(0,0,.6)],.10,d,'x',n=8); M.ball((0,0,.6),.26,Z('ce_light',(1,1,1)),'x'); [add(M,horn([(0,0,.55-.05*k),(s*(.75-.1*k),0,.55-.25*k),(s*(1.5-.3*k),0,1.25-.7*k)],.17,0,6,11,.7),g,'x') for s in(-1,1) for k in(0,1)]; blade(M,.8,6.6,.34,1.3); O.append(static_(M,'CeBlade'))
    return O
# ================================================================ the host of hell
HELL=[('Brute',1.72,1.42,(.20,.060,.050),(1,.10,.02)),('Impaler',1.44,.92,(.15,.10,.095),(1,.16,.03)),('Shade',1.36,.86,(.050,.035,.075),(.56,.14,1)),('Warlock',1.40,1.0,(.17,.055,.060),(1,.34,.05)),('Bloodguard',1.66,1.16,(.12,.050,.050),(1,.05,.02))]
def demon(i):
    n,sc,bk,skc,gl=HELL[i]
    def x(M):
        a=Z(n+'_a',((.040,.034,.038),(.055,.038,.036),(.014,.010,.022),(.050,.030,.030),(.022,.018,.022))[i],.34,metal=.75); b=Z(n+'_b',((.090,.070,.068),(.10,.065,.055),(.045,.030,.075),(.10,.060,.050),(.075,.022,.026))[i],.42,metal=.7); ed=Z(n+'_e',((.36,.28,.25),(.34,.24,.19),(.22,.16,.34),(.40,.26,.16),(.46,.30,.24))[i],.28,metal=.92); ru=vein(n+'_g',gl,2.1); bn=zblend(n+'_h',(.030,.022,.022),(.36,.26,.20) if i!=2 else (.20,.10,.36),5.2,7.0); sk=Z(n+'_skin',skc,.55); cl=Z(n+'_cl',(.05,.014,.016) if i!=2 else (.016,.008,.032),.9,sheen=.3); r=random.Random(200+i); ax=1.0+.5*bk+.01; R_=.5*bk
        M.box((0,0,2.98),(2.14,1.14,2.0),a,'torso',.06)
        if i==0:   # bare skin under straps, a plate of bone over the heart
            M.ball((0,-.18,3.30),1.05,sk,'torso',(1.05,.72,.82)); [M.ball((s*.48,-.66,3.55),.46,sk,'torso',(1.05,.55,.8)) for s in(-1,1)]; [M.tube([(s*1.0,-.55,4.0),(0,-1.02,3.2),(-s*.95,-.55,2.3)],.15,cl,'torso',n=6,flat=.5) for s in(-1,1)]; M.ball((0,-1.04,3.2),.30,ed,'torso',(1,.5,1)); M.ball((0,-1.18,3.2),.15,ru,'torso',(1,.5,1))
        elif i==2: [plate(M,(0,0,3.75-.28*k),(1.06-.05*k,.72-.02*k,.34),(-1.35,1.35),(-.5,.7),(a,b)[k%2],'torso',ru if k%2 else None) for k in range(6)]
        elif i==3: [M.tube([(sin(q)*(1.02-.05*k),-cos(q)*(.72-.03*k)+.03,3.7-.30*k) for q in np.linspace(-1.4,1.4,15)],.10,ed,'torso',n=6) for k in range(5)]; M.ball((0,-.72,3.05),.42,ru,'torso',(1,.5,1.3)); [M.tube([(sin(q)*1.0,-cos(q)*.74+.03,4.0-.05*cos(q)) for q in np.linspace(0,2*pi,25)],.26,cl,'torso',n=9)]
        else: cuirass(M,a,b,ed,ru); [add(M,horn([(s*.12,-1.0,2.6+.34*k),(s*.55,-1.12,2.95+.32*k),(s*1.02,-.86,3.35+.26*k)],.13,0,6,11,.75),(ed,a)[k%2],'torso') for s in(-1,1) for k in range(3)]
        [runes(M,[(s*.25,-1.02,3.66),(s*.48,-1.04,3.36),(s*.24,-1.02,3.02),(s*.42,-.95,2.66)],ru,'torso',.030) for s in(-1,1)]; belt(M,2.06,cl,ed,2.16)
        nn=(5,7,9,8,7)[i]
        for k in range(nn): q=-1.45+2.9*k/(nn-1); plate(M,(sin(q)*.38,-cos(q)*.13,1.62),(1.02,.80,(.66,.95,1.2,1.25,1.05)[i]*(1 if k%2 else .84)),(q-1.35/nn,q+1.35/nn),(-1.2,.5),(a,b)[k%2] if i!=3 else cl,'torso',ed if k%2==0 else None,6,8)
        for S,s in sides:
            X_=s*ax
            if i==0: M.ball((X_,0,3.85),R_*1.22,sk,'armU.'+S,(1,.95,.9)); s>0 and [plate(M,(X_+s*.1,0,4.10-.28*k),(R_+.50-.08*k,R_+.40-.06*k,.66),(-pi,pi),(.02,1.45) if k==0 else (.08,.6),(a,b)[k%2],'armU.'+S,ed) for k in range(3)]; s>0 and [add(M,horn([(X_+.1+.3*k,0,4.6-.1*k),(X_+.35+.4*k,.05,5.3-.25*k),(X_+.3+.55*k,.2,6.0-.6*k)],.19,.04,8,13,.8),bn,'armU.'+S) for k in range(3)]; [M.tube([(X_+cos(q)*R_*1.06,sin(q)*R_*1.06,3.2) for q in np.linspace(0,2*pi,17)],.10,ed,'armU.'+S,n=6)]
            else: [plate(M,(X_+s*(.12-.02*k),0,4.04-.24*k),(R_+.46-.06*k,R_+.36-.05*k,.60),(-pi,pi),(.03,1.45) if k==0 else (.08,.6),(a,b)[k%2],'armU.'+S,ed) for k in range((0,2,2,2,4)[i])]
            if i in(1,4): [add(M,horn([(X_+s*(.1+.22*k),.0,4.45-.1*k),(X_+s*(.45+.3*k),-.15+.2*k,5.05-.2*k),(X_+s*(.5+.45*k),.05+.25*k,5.85-.5*k)],.15,0,7,12,.8),(ed,bn)[k%2],'armU.'+S) for k in range(2+(i==4))]
            if i==2: [add(M,horn([(X_+s*.3,.1,4.2-.3*k),(X_+s*.85,.35,4.55-.3*k),(X_+s*1.5,.8,4.3-.5*k)],.16,0,6,13,.6),(a,cl)[k%2],'armU.'+S) for k in range(4)]; [add(M,horn([(X_+(-.24+.24*k),-.42,2.10),(X_+(-.26+.26*k),-1.15,1.85),(X_+(-.20+.20*k),-1.95,1.10)],.11,0,6,14,.85),ed if k%2==0 else ru,'armL.'+S) for k in range(3)]   # blades for fingers
            sleeve(M,(X_,0),(R_+.14,R_+.14),(2.96,2.10),a if i!=0 else b,'armL.'+S,.12,ed); runes(M,[(X_-.14,-(R_+.19),2.92),(X_+.08,-(R_+.20),2.62),(X_-.10,-(R_+.17),2.3)],ru,'armL.'+S,.028); i in(0,1,4) and [add(M,horn([(X_+s*(R_+.12),0,2.9-.25*k),(X_+s*(R_+.52),.1,3.05-.2*k),(X_+s*(R_+.66),.25,3.5-.25*k)],.12,0,6,9),ed,'armL.'+S) for k in range(2)]
            sleeve(M,(s*.505,0),(.61,.61),(1.02,.10),a,'legL.'+S,.10,ed); [add(M,horn([(s*(.25+.25*k),-.55,.28),(s*(.22+.28*k),-.95,.26),(s*(.20+.30*k),-1.18,.05)],.12,0,6,8,.8),bn,'legL.'+S) for k in range(3)]; i!=2 and add(M,horn([(s*.505,-.60,1.0),(s*.505,-.92,1.3),(s*.505,-.84,1.78)],.15,0,6,9),ed,'legL.'+S)
            if i==0: add(M,horn([H(s*.50,-.05,.48),H(s*1.25,-.25,.55),H(s*1.60,-.80,.35),H(s*1.45,-1.25,.75)],.30,.07,10,26,.65),bn,'head')
            elif i==1: add(M,horn([H(s*.34,-.30,.66),H(s*.50,-.15,1.30),H(s*.42,.30,2.0),H(s*.18,.95,2.5)],.17,.05,8,26,.75),bn,'head')
            elif i==2: [add(M,horn([H(s*(.25+.16*k),-.20+.15*k,.70-.05*k),H(s*(.60+.30*k),.10+.2*k,1.15-.2*k),H(s*(.75+.5*k),.75+.25*k,1.30-.45*k)],.13,0,7,16,.7),bn,'head') for k in range(3)]
            elif i==3: add(M,horn([H(s*(.46+.26*sin(q*2.4)),-.05+.26*(1-cos(q*2.4)),.60+.30*q) for q in[j*.2 for j in range(18)]],.20,.04,8,32,.8),bn,'head')
            else: [add(M,horn([H(s*(.40+.10*k),-.30+.2*k,.64),H(s*(.85+.10*k),-.35+.3*k,1.05+.05*k),H(s*(.80+.12*k),-.05+.35*k,1.75-.35*k)],.18-.04*k,.03,8,18,.75),bn,'head') for k in(0,1)]
        # faces
        if i==0: plate(M,H(0,-.02,-.42),(.90,.80,.44),(-1.5,1.5),(-.95,.35),sk,'head',None,14,8); [add(M,horn([H(s*(.14+.16*k),-.74,-.32),H(s*(.15+.17*k),-.90,-.18),H(s*(.14+.17*k),-.84,.10-.08*k)],.075,0,6,9,.9),Z('k9_bone',(.72,.62,.48),.5),'head') for s in(-1,1) for k in range(3)]; nose(M,sk,.15); [add(M,horn([H(s*.08,-.66,.30),H(s*.36,-.80,.34),H(s*.66,-.66,.20)],.10,0,6,9,.7),sk,'head') for s in(-1,1)]
        elif i==1: plate(M,H(0,.02,-.05),(.80,.80,.92),(-1.25,1.25),(-1.0,1.25),b,'head',ed,20,12); [M.box(H(s*.27,-.80,-.02),(.30,.10,.10),ru,'head',.02,rot=RY(s*.30)) for s in(-1,1)]; [M.box(H(-.30+.15*k,-.78,-.42),(.055,.08,.30),Z('k9_dark',(.02,.016,.018),.6),'head',.01) for k in range(5)]; add(M,horn([H(0,-.78,.70),H(0,-1.02,.20),H(0,-.80,-.20)],.10,0,6,10),ed,'head')
        elif i==2: cap=[_shell(2*pi*q/36,pi/2+((.35-1.35*(1-cos(2*pi*q/36))/2)-pi/2)*j/8,.10) for j in range(9) for q in range(36)]; add(M,(cap,[[j*36+q,(j+1)*36+q,(j+1)*36+(q+1)%36,j*36+(q+1)%36] for j in range(8) for q in range(36)]),cl,'head'); plate(M,H(0,.06,-.38),(.72,.72,.42),(-1.1,1.1),(-.9,.75),a,'head',ru,14,8)
        elif i==3: [M.tube([H(s*(.15+.14*k),-.62,.48-.1*k),H(s*(.22+.15*k),-.66,.0),H(s*(.14+.13*k),-.60,-.48)],.030,ed,'head',n=5) for s in(-1,1) for k in range(3)]; [add(M,horn([H(-.36+.12*k,-.58,-.46),H(-.38+.13*k,-.78,-.95),H(-.30+.10*k,-.66,-1.6-.2*sin(k))],.10,0,6,13,.7),Z('wl_beard',(.10,.035,.035),.7),'head') for k in range(7)]; nose(M,sk,.13)
        else: plate(M,H(0,0,.34),(.84,.82,.54),(-pi,pi),(-.35,1.5),a,'head',ed,26,8); plate(M,H(0,.03,-.40),(.80,.78,.44),(-1.35,1.35),(-.95,.55),b,'head',ed,16,8); add(M,horn([H(0,-.84,.62),H(0,-.94,.10),H(0,-.84,-.30)],.10,0,6,10),ed,'head'); [add(M,horn([H(0,-.55+.3*k,.82),H(0,-.45+.36*k,1.30),H(0,-.05+.45*k,1.62)],.13,0,5,9,.5),Z('bg_crest',(.30,.02,.02),.7),'head') for k in range(4)]
        if i in(1,3,4): cape9(M,ed,n+'_cape',ru,(0,2.3,0,3.1,2.7)[i],4+i,(.05,.012,.014),1.3,(0,1.2,0,.10,.30)[i])
    return cast4.make(n,skin=skc,top=tuple(.35*q+.008 for q in skc),pants=(.03,.022,.026),shoe=(.03,.02,.022),hair=None,haircol=(.02,.014,.018),eye=gl,brow=tuple(.25*q for q in skc),extra=lambda M:(x(M),lit9(M,n+'_eyelit',gl,1.6)),bulk=bk,tails=i in(1,3,4))
def armsD():
    hf=Z('k9_haft',(.055,.030,.026),.6); O=[]; E=lambda n:Z(n+'_e',(1,1,1)); G=lambda n:Z(n+'_g',(1,1,1)); A_=lambda n:Z(n+'_a',(1,1,1))
    M=C.Mesh(); M.tube([(0,0,-1.6),(0,0,4.2)],.14,hf,'x',n=8)   # a cleaver nobody else could lift
    for y in(-.10,.10): M.add([(.10,y,1.9),(1.0,y*.5,1.3),(2.2,y*.3,2.0),(2.35,y*.3,3.6),(1.5,y*.5,4.9),(.10,y,4.4)],[[0,1,2,3,4,5][::1 if y<0 else -1]],A_('Brute'),'x')
    M.tube([(1.0,0,1.3),(2.2,0,2.0),(2.35,0,3.6),(1.5,0,4.9)],[.06,.13,.13,.06],E('Brute'),'x',n=5); [M.tube([(.45+.45*k,s*.085,2.1+.2*k),(.65+.45*k,s*.085,3.0),(.5+.45*k,s*.085,3.9)],.05,G('Brute'),'x',n=5) for k in range(3) for s in(-1,1)]; add(M,horn([(-.1,0,3.9),(-.8,0,4.1),(-1.4,0,3.5)],.24,0,7,10,.8),E('Brute'),'x'); O.append(static_(M,'DeCleaver'))
    M=C.Mesh(); M.tube([(0,0,-3.8),(0,0,4.6)],.085,hf,'x',n=7); add(M,horn([(0,0,4.5),(0,0,5.8),(0,0,7.6)],.28,0,4,11,.9),E('Impaler'),'x'); [add(M,horn([(0,0,4.7+.4*k),(s*.55,0,4.5+.4*k),(s*.85,0,5.3+.4*k)],.12,0,6,10,.8),A_('Impaler'),'x') for s in(-1,1) for k in(0,1)]; M.ball((0,0,4.6),.20,G('Impaler'),'x'); O.append(static_(M,'DeImpaler')); O.append(None)
    M=C.Mesh(); M.tube([(0,0,-2.6),(.10,0,1.5),(-.05,0,4.0)],.09,hf,'x',n=7); [add(M,horn([(0,0,3.9),(cos(q)*.55,sin(q)*.55,4.4),(cos(q)*.45,sin(q)*.45,5.4),(0,0,5.9)],.11,0,6,14,.7),E('Warlock'),'x') for q in np.arange(4)*pi/2]; M.ball((0,0,4.8),.34,G('Warlock'),'x'); O.append(static_(M,'DeStaff'))
    M=C.Mesh(); M.tube([(0,0,-.9),(0,0,.5)],.10,hf,'x',n=7); [add(M,horn([(0,0,.5),(s*.5,0,.35),(s*.85,0,.85)],.14,0,6,9,.8),A_('Bloodguard'),'x') for s in(-1,1)]; n=11; vs=[]
    for k in range(n): z=.5+4.6*k/(n-1); q=(.26+.12*(k%2))*(1-.75*(k/(n-1))**3); vs+=[(-q,0,z),(0,-.08,z),(q,0,z),(0,.08,z)]
    M.add(vs,[[4*k+j,4*k+(j+1)%4,4*k+4+(j+1)%4,4*k+4+j] for k in range(n-1) for j in range(4)],E('Bloodguard'),'x'); M.tube([(0,-.09,.7),(0,-.05,4.6)],.05,G('Bloodguard'),'x',n=5); M.tube([(0,.09,.7),(0,.05,4.6)],.05,G('Bloodguard'),'x',n=5); O.append(static_(M,'DeSaw')); return O
# ================================================================ crowds: a soldier of a hundred corners, but one who runs, flies and swings
class Crowd:
    """parts: (verts, faces, material index, name of the limb). limbs turn about a pivot: torso, head, legs, arms, wings"""
    PIV=dict(body=(0,0,2.),head=(0,0,4.),legL=(.5,0,2.),legR=(-.5,0,2.),armL=(1.5,0,3.8),armR=(-1.5,0,3.8),wgL=(.4,.6,3.6),wgR=(-.4,.6,3.6))
    def __init__(s,name,n,parts,mats):
        s.n=n; B=[];P=[];F=[];MI=[]; names=list(s.PIV); k=0
        for v,f,m,l in parts: B+=[tuple(q) for q in v]; P+=[names.index(l)]*len(v); F+=[[i+k for i in g] for g in f]; MI+=[m]*len(f); k+=len(v)
        s.b=np.array(B,float); s.l=np.array(P); s.k=k; s.pv=np.array([s.PIV[q] for q in names])[s.l]; me=bpy.data.meshes.new(name); me.from_pydata([(0,0,-900)]*(k*n),[],[[i+j*k for i in g] for j in range(n) for g in F]); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('material_index',np.tile(np.asarray(MI,np.int32),n)); o=bpy.data.objects.new(name,me); stage.SC.collection.objects.link(o); o.hide_render=True; o.visible_shadow=True; stage.FX.append(o); s.o=o; s.u=np.random.default_rng(n+k).random((n,8))
    def set(s,t,p,yaw,sc=1.,mode='run',lean=.25,rate=9.,arm=None,k=None,shadow=True,roll=0.):
        """p: feet. mode run | fly | stand | fight | kneel"""
        p=np.asarray(p,float).reshape(-1,3)[:s.n]; n=len(p); u=s.u[:n]; yaw=np.broadcast_to(yaw,(n,)); sc=np.broadcast_to(sc,(n,)); ph=t*rate*(.85+.3*u[:,0])+u[:,1]*6.283; S_=np.sin(ph); A=np.zeros((n,8)); Wz=np.zeros((n,8)); ln=np.broadcast_to(lean,(n,)).copy(); up=np.zeros(n)
        if mode=='run': A[:,2]=S_*.85; A[:,3]=-S_*.85; A[:,4]=-S_*.7+.3; A[:,5]=1.15+.25*np.sin(ph*.5) if arm is None else arm; up=.28*np.abs(np.cos(ph))
        elif mode=='fight': q=(t*1.15*(.7+.6*u[:,2])+u[:,3])%1; A[:,2]=.55+.15*S_; A[:,3]=-.5; A[:,4]=1.0; A[:,5]=np.where(q<.35,1.2+q/.35*1.6,np.where(q<.48,2.8-(q-.35)/.13*2.4,.4+.8*(q-.48)/.52)); ln+=np.where((q>.35)&(q<.7),.30,-.08); up=.1*np.abs(S_)
        elif mode=='fly': A[:,2]=-.35+.12*S_; A[:,3]=-.15-.12*S_; A[:,4]=.25; A[:,5]=1.45 if arm is None else arm; up=.35*np.sin(ph*.3)
        elif mode=='kneel': A[:,2]=1.35; A[:,3]=-.2; A[:,4]=.5; A[:,5]=.55; A[:,1]=.45; up=-1.15*np.ones(n); ln+=.25
        else: A[:,2]=.06*S_; A[:,3]=-.06; A[:,4]=.15+.06*S_; A[:,5]=.95+.08*np.sin(ph*.4) if arm is None else arm; up=.03*S_
        w=np.sin(ph*(1.15 if mode=='fly' else .5))*(.62 if mode=='fly' else .18)+(.15 if mode=='fly' else .0); Wz[:,6]=w; Wz[:,7]=-w; B=np.repeat(s.b[None],n,0)-s.pv[None]; a=A[:,s.l]; c,d=np.cos(a),np.sin(a); y=B[...,1]*c-(-B[...,2])*d*-1*-1 if 0 else B[...,1]*c+B[...,2]*d; z=-B[...,1]*d+B[...,2]*c; B[...,1],B[...,2]=y,z   # a>0 lifts a hanging limb forward (-y)
        a=Wz[:,s.l]; c,d=np.cos(a),np.sin(a); x=B[...,0]*c-B[...,2]*d; z=B[...,0]*d+B[...,2]*c; B[...,0],B[...,2]=x,z; B+=s.pv[None]; h=2.2; c,d=np.cos(ln)[:,None],np.sin(ln)[:,None]; y=B[...,1]*c-(B[...,2]-h)*d; z=B[...,1]*d+(B[...,2]-h)*c+h; B[...,1],B[...,2]=y,z
        c,d=np.cos(yaw)[:,None],np.sin(yaw)[:,None]; x=B[...,0]*c-B[...,1]*d; y=B[...,0]*d+B[...,1]*c; o=np.full((s.n,s.k,3),-900.); o[:n]=np.stack([x,y,B[...,2]+up[:,None]],2)*sc[:,None,None]+p[:,None]; s.o.data.vertices.foreach_set('co',o.ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False; s.o.visible_shadow=shadow
def _bxp(c,d,m,l,tp=1.): x,y,z=[q/2 for q in d]; v=[(c[0]+a*x*(tp if e>0 else 1),c[1]+b*y*(tp if e>0 else 1),c[2]+e*z) for e in(-1,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; return v,[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],m,l
def _spk(a,b,w,m,l): a,b=V(a),V(b); d=(b-a).normalized(); s=d.cross(V((.3,.9,.2))).normalized()*w; u=d.cross(s).normalized()*w; return [tuple(a+s),tuple(a+u),tuple(a-s),tuple(a-u),tuple(b)],[[0,1,4],[1,2,4],[2,3,4],[3,0,4]],m,l
def crowdH(kind,name,n):   # 0 white 1 gold 2 cloth 3 light 4 mail 5 feather
    P=[_bxp((0,0,3.05),(2.0,1.15,1.9),0,'body',1.15),_bxp((0,-.55,3.35),(1.1,.35,.9),1,'body',.6),_bxp((0,.05,1.85),(2.1,1.3,.7),2,'body',.9),_bxp((0,0,4.7),(1.25,1.2,1.25),0,'head',.82),_bxp((0,-.62,4.72),(.9,.06,.16),3,'head'),_bxp((0,-.62,4.5),(.14,.06,.5),3,'head')]
    for s,S in((1,'L'),(-1,'R')): P+=[_bxp((s*.5,0,1.35),(.85,.9,1.3),4,'leg'+S),_bxp((s*.5,-.08,.4),(.95,1.1,.85),0,'leg'+S,.9),_bxp((s*1.55,0,3.7),(1.15,1.15,.75),1,'arm'+S,.7),_bxp((s*1.5,0,2.65),(.8,.8,1.5),0,'arm'+S),_spk((s*.6,0,5.0),(s*1.15,.5,6.3),.22,1,'head')]
    F_=lambda s:[(0,0,.0),(1.6,.35,1.6),(4.3,.5,2.3),(5.6,.7,1.3),(4.9,.7,.2),(3.6,.6,-1.2),(2.1,.5,-2.2),(.5,.3,-1.5)]
    for s,S in((1,'L'),(-1,'R')): [P.append(([(s*(.4+x),.6+y+.05*(j%2),3.6+z) for x,y,z in((.1+.30*j,.05,.26*j),(.1+.30*j+cos(q)*l_*.55-sin(q)*.55,.3,.26*j+sin(q)*l_*.55+cos(q)*.55),(.1+.30*j+cos(q)*l_,.5,.26*j+sin(q)*l_),(.1+.30*j+cos(q)*l_*.55+sin(q)*.45,.3,.26*j+sin(q)*l_*.55-cos(q)*.45))],[[0,1,2],[0,2,3]],5+j%2,'wg'+S)) for j,(q,l_) in enumerate(((-1.15,2.0),(-.90,2.7),(-.62,3.2),(-.34,3.6),(-.05,3.9),(.22,3.9)))]
    if kind=='spear': P+=[_bxp((-1.5,-1.9,2.0),(.14,8.4,.14),1,'armR'),_spk((-1.5,-6.0,2.0),(-1.5,-8.2,2.0),.34,3,'armR')]
    elif kind=='sword': P+=[_bxp((-1.5,-.75,2.0),(.9,.16,.2),1,'armR'),([(-1.72,-.8,2.),(-1.28,-.8,2.),(-1.28,-4.0,2.),(-1.5,-5.0,2.),(-1.72,-4.0,2.),(-1.5,-.8,2.14),(-1.5,-4.2,2.14)],[[0,1,2,3,4],[0,5,1],[1,5,6,2],[2,6,3],[3,6,4],[4,6,5,0]],3,'armR')]
    elif kind=='shield': P+=[([(.6,-1.0,.6),(1.55,-1.35,.1),(2.5,-1.0,.6),(2.6,-1.0,4.2),(1.55,-1.45,4.7),(.5,-1.0,4.2)],[[0,1,4,5],[1,2,3,4],[5,4,1,0],[4,3,2,1]],0,'body'),_bxp((1.55,-1.5,2.6),(.5,.12,2.2),3,'body'),_bxp((-1.5,-1.5,2.0),(.14,6.,.14),1,'armR'),_spk((-1.5,-4.4,2.),(-1.5,-6.2,2.),.3,3,'armR')]
    return Crowd(name,n,P,[Z('ce_white',(1,1,1)),Z('ce_gold',(1,1,1)),Z('cw_cloth',(.62,.70,.84),.85),mat('cw_light',(1,.74,.32),.3,emit=1.6),Z('ce_mail',(1,1,1)),mat('cw_wing',(.62,.61,.62),.7,emit=.03),mat('cw_wing2',(.36,.38,.45),.7)])
def crowdD(kind,name,n):   # 0 armour 1 edge 2 skin 3 glow 4 cloth
    bg=kind=='brute'; w=2.6 if bg else 2.0; P=[_bxp((0,0,3.1),(w,1.3 if bg else 1.1,2.0),0,'body',1.22),_bxp((0,-.6,3.2),(.5,.2,.9),3,'body',.3),_bxp((0,0,1.9),(w*.9,1.2,.6),4,'body',.9),_bxp((0,-.12,4.65),(1.3,1.3,1.2),2 if bg else 0,'head',.85),_bxp((-.3,-.80,4.75),(.3,.06,.15),3,'head'),_bxp((.3,-.80,4.75),(.3,.06,.15),3,'head')]
    for s,S in((1,'L'),(-1,'R')):
        ax=1.0+(.75 if bg else .5); P+=[_bxp((s*.55,0,1.3),(1.,1.,1.4),2,'leg'+S),_bxp((s*.55,-.15,.35),(1.1,1.4,.75),0,'leg'+S,.85),_bxp((s*ax,0,3.75),(1.5 if bg else 1.2,1.4,.9),0,'arm'+S,.75),_bxp((s*ax,0,2.6),(1.15 if bg else .8,1.1 if bg else .8,1.6),2,'arm'+S),_spk((s*ax,0,4.1),(s*(ax+.5),.2,5.5),.3,1,'arm'+S)]
        P+=[_spk((s*.45,0,5.1),(s*1.2,-.1,5.5),.28,1,'head'),_spk((s*1.0,-.1,5.4),(s*1.25,-.6,6.6),.22,1,'head')] if bg else [_spk((s*.35,0,5.1),(s*.75,.5,7.0),.22,1,'head')]
    if kind=='brute': P+=[_bxp((-1.75,-1.3,2.0),(.22,5.,.22),4,'armR'),([(-1.75,-2.2,2.1),(-1.65,-2.,3.4),(-1.75,-3.4,4.0),(-1.85,-2.,3.4),(-1.75,-4.3,2.1),(-1.75,-3.9,3.5)],[[0,1,2,4],[0,4,2,3],[2,5,4]],1,'armR')]
    elif kind=='spear': P+=[_bxp((-1.5,-1.7,2.0),(.15,8.,.15),4,'armR'),_spk((-1.5,-5.6,2.),(-1.5,-8.,2.),.34,1,'armR'),_bxp((-1.5,-5.5,2.),(.4,.4,.4),3,'armR')]
    elif kind=='shade':
        for s,S in((1,'L'),(-1,'R')): P+=[_spk((s*1.5+.2*k,-.4,1.95),(s*1.5+.3*k,-2.9,1.3),.14,3,'arm'+S) for k in(-1,1)]; P.append(([(s*.3,.5,4.0),(s*2.6,1.4,4.6),(s*3.4,2.6,2.6),(s*2.0,2.2,1.6),(s*.9,1.6,.3)],[[0,1,2,3],[0,3,4]],4,'wg'+S))
    sh=kind=='shade'; return Crowd(name,n,P,[mat('cd_arm_s' if sh else 'cd_arm',(.022,.014,.036) if sh else (.050,.040,.042),.4,metal=.7),mat('cd_edge_s' if sh else 'cd_edge',(.20,.12,.34) if sh else (.30,.21,.18),.35,metal=.8),mat('cd_skin_s' if sh else 'cd_skin',(.040,.022,.065) if sh else (.19,.050,.042),.6),mat('cd_glow_s' if sh else 'cd_glow',(.56,.14,1) if sh else (1,.10,.025),.4,emit=2.),mat('cd_cloth_s' if sh else 'cd_cloth',(.020,.010,.040) if sh else (.055,.022,.022),.9)])
class Fiends:   # what flies for them: a skull with four wings, and a tail that is mostly knife
    def __init__(s,name='Fiends',n=36):
        sk=mat('fi_skin',(.060,.022,.028),.5); bn=mat('fi_bone',(.42,.34,.27),.55); wb=mat('fi_wing',(.20,.022,.026),.6,emit=.12); gl=mat('fi_glow',(1,.24,.04),.4,emit=2.4); s.n=n; P=[];F=[];M_=[]
        def ad(v,f,m): i0=len(P); P.extend(tuple(map(float,q)) for q in v); F.extend([[i+i0 for i in g] for g in f]); M_.extend([m]*len(f))
        v,f,_=horn([(0,-1.0,0),(0,.6,.1),(0,2.6,-.1),(0,5.2,.5)],.62,.03,8,16,.75); ad(v,f,0); k=20; v,f,_=horn([(0,-.9,.05),(0,-2.0,.0),(0,-3.1,-.35)],.58,0,8,8,.55); ad(v,f,1); [ad(*horn([(sg*.3,-1.3,.3),(sg*.8,-.9,.9),(sg*1.0,-.1,1.4)],.20,0,6,9,.8)[:2],1) for sg in(-1,1)]; [ad([(sg*.18,-2.05,.33),(sg*.42,-1.8,.30),(sg*.30,-1.6,.44)],[[0,1,2],[2,1,0]],3) for sg in(-1,1)]; ad(*horn([(0,-1.1,-.35),(0,-2.0,-.75),(0,-2.7,-.85)],.26,0,6,7,.7)[:2],1); [ad([(x,-2.2-.25*abs(j-2)*-1,-.25),(x+.1,-2.25,-.25),(x+.05,-2.35,-.72)],[[0,1,2],[2,1,0]],1) for j,x in enumerate(np.linspace(-.35,.25,5))]; [ad(*horn([(0,4.6,.35),(sg*.5,5.3,.6),(sg*.25,6.5,.9)],.16,0,5,8,.9)[:2],1) for sg in(-1,1)]; [ad(*horn([(0,-.4+.55*j,.55-.03*j),(0,-.1+.55*j,1.05-.06*j),(0,.4+.55*j,1.25-.1*j)],.13,0,5,7,.9)[:2],1) for j in range(5)]
        s.nb=len(P); nu,nv=7,4; s.nu,s.nv=nu,nv; [ad([(0,0,0)]*(nu*nv),[[j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i] for j in range(nv-1) for i in range(nu-1)],2) for _ in range(4)]; s.b=np.array(P); s.k=len(P); me=bpy.data.meshes.new(name); me.from_pydata([(0,0,-900)]*(s.k*n),[],[[i+j*s.k for i in g] for j in range(n) for g in F]); [me.materials.append(m) for m in(sk,bn,wb,gl)]; me.polygons.foreach_set('material_index',np.tile(np.asarray(M_,np.int32),n)); me.polygons.foreach_set('use_smooth',np.ones(len(M_)*n,bool)); s.o=bpy.data.objects.new(name,me); stage.SC.collection.objects.link(s.o); s.o.hide_render=True; stage.FX.append(s.o); s.u=np.random.default_rng(5).random((n,6))
    def set(s,t,P,shadow=False):   # P: (x,y,z,yaw,size,pitch,roll)
        o=np.full((s.n,s.k,3),-900.); x=np.tile(np.linspace(0,1,s.nu),s.nv); v=np.repeat(np.linspace(0,1,s.nv),s.nu)
        for i,(px,py,pz,yaw,sz,pi_,ro) in enumerate(P[:s.n]):
            w=t*(6.+2.5*s.u[i,0])+i*1.9; B=s.b.copy(); uu=np.clip((B[:s.nb,1]-.8)/5,0,1); B[:s.nb,0]+=.55*np.sin(uu*4-t*4+i)*uu; B[:s.nb,2]+=.4*np.sin(uu*3-w*.5)*uu; q=s.nb
            for j,(sd,yo,L,ph) in enumerate(((1,-.3,5.2,0),(-1,-.3,5.2,0),(1,.9,3.5,1.2),(-1,.9,3.5,1.2))): a=.72*sin(w-ph)*(1-.3*x)+.15; bend=.5*(sin(w-ph-.9))*x*x; B[q:q+s.nu*s.nv]=np.stack([sd*(.3+L*x*np.cos(a)),yo-1.0*np.sin(np.minimum(1,x*2.1)*pi*.5)+1.5*x*x+v*(2.1-1.0*x)*(1-.34*np.abs(np.sin(x*pi*3))*(v>.9)),L*x*np.sin(a)+bend*1.6-.25*v*np.sin(pi*x)+.15],1); q+=s.nu*s.nv
            for ax_,an in((1,ro),(0,pi_),(2,yaw)): c,d=cos(an),sin(an); m=[[1,0,0],[0,1,0],[0,0,1]]; a,b=[k for k in range(3) if k!=ax_]; g=1 if ax_!=1 else -1; m[a][a]=c; m[a][b]=-d*g; m[b][a]=d*g; m[b][b]=c; B=B@np.array(m).T
            o[i]=B*sz+[px,py,pz]
        s.o.data.vertices.foreach_set('co',o.ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=False; s.o.visible_shadow=shadow
# ================================================================ the big ones: melted together from muscle, moved by bones
def hidem(name,a,b,glow,e,sc=.34):
    def fn():
        r=X.nt.nodes.new('ShaderNodeAttribute'); r.attribute_name='rest'; p=X(r.outputs['Vector']); q=X.nt.nodes.new('ShaderNodeSeparateXYZ'); X.link(p,q.inputs[0]); x,y,z=[X(o) for o in q.outputs]; n=_noise(p,.55,6,.7); n2=_noise(p,2.6,4,.5); w=_v(x+n*1.9,y+n2*.8,z+n*1.3); ed=_voro(w,sc,'DISTANCE_TO_EDGE'); ck=(1-ed.step(.006,.055))*n.step(.36,.56); t=_val('t'); c=_mixc((n*.6+n2*.5).step(.34,.74),_rgb('a',a),_rgb('b',b)); k=ck*_val('hot',1.); return _mixc(k.step(.02,.4).op('MINIMUM',1.),c,_mixc(k.step(.5,1.1),_rgb('g',glow[0]),_rgb('h',glow[1]))),n*.6+n2*.5-ck*.8,k*e*(.75+.3*(t*2.2+z*.6).sin())
    return nodesmat(name,fn,.62,.0)
class Giant13:
    """a skin over bones. balls: (bone, centre, radius, squash) ; hard: (bone, verts, faces, material) ; bones: name -> (pivot, parent)"""
    def __init__(s,name,bones,balls,hard,skin,vox=.34,it=5,ratio=.55):
        M=C.Mesh(); cen=[]; 
        for b,c,r,q in balls: M.ball(c,r,skin,'x',q); cen.append((list(bones).index(b),c,r*max(q)))
        import beast3; v,f,_=beast3.melt(M,vox,it,ratio); v=np.asarray(v,float); D=np.stack([np.linalg.norm(v-np.array(c),axis=1)/r for _,c,r in cen],1); W=np.zeros((len(v),len(bones))); w=np.clip(1.75-D,0,None)**4+1e-9; [np.add.at(W,(slice(None),b),w[:,i]) for i,(b,_,_) in enumerate(cen)]; W/=W.sum(1,keepdims=True); P=[v]; F=list(map(list,f)); MI=[0]*len(F); ms=[skin]; WW=[W]; k=len(v)
        for b,hv,hf,m in hard:
            if m not in ms: ms.append(m)
            hv=np.asarray([tuple(q) for q in hv],float); P.append(hv); F+=[[i+k for i in g] for g in hf]; MI+=[ms.index(m)]*len(hf); w=np.zeros((len(hv),len(bones))); w[:,list(bones).index(b)]=1; WW.append(w); k+=len(hv)
        s.v=np.concatenate(P); s.W=np.concatenate(WW); s.bones=bones; me=bpy.data.meshes.new(name); me.from_pydata(s.v.tolist(),[],F); [me.materials.append(m) for m in ms]; me.polygons.foreach_set('material_index',np.asarray(MI,np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); a=me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',s.v.astype(np.float32).ravel()); s.o=bpy.data.objects.new(name,me); stage.SC.collection.objects.link(s.o); s.o.hide_render=True; stage.FX.append(s.o); s.m=skin; s.T={}
    def set(s,t,ang,loc=(0,0,0),yaw=0.,sc=1.,pitch=0.,roll=0.,hot=1.,piv=(0,0,6)):   # ang: bone -> (x,y,z) turns; the whole thing turns about piv
        W0=Matrix.Translation(V(loc))@Matrix.Scale(sc,4)@Matrix.Rotation(yaw,4,'Z')@Matrix.Translation(V(piv))@Matrix.Rotation(pitch,4,'X')@Matrix.Rotation(roll,4,'Y')@Matrix.Translation(-V(piv)); T={}
        for b,(p,par) in s.bones.items(): a=ang.get(b,(0,0,0)); R=Matrix.Translation(V(p))@Matrix.Rotation(a[2],4,'Z')@Matrix.Rotation(a[1],4,'Y')@Matrix.Rotation(a[0],4,'X')@Matrix.Translation(-V(p)); T[b]=(T[par] if par else W0)@R
        s.T=T; A=np.array([np.array(T[b]) for b in s.bones]); h=np.concatenate([s.v,np.ones((len(s.v),1))],1); m=np.einsum('vb,bij->vij',s.W,A); o=np.einsum('vij,vj->vi',m[:,:3],h); s.o.data.vertices.foreach_set('co',o.astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render=False; setm(s.m,t=t,hot=hot)
    def at(s,b,p): return s.T[b]@V(p)
def _eyes(b,pts,r,m): out=[]; [(lambda M:(M.ball(p,r,m,'x',(1,.6,.7)),out.append((b,M.v,M.f,m))))(C.Mesh()) for p in pts]; return out
def _hn(b,pts,r,m,rib=.04,n=9,k=22,pw=.75): v,f,_=horn(pts,r,rib,n,k,pw); return (b,v,f,m)
def beast():   # four legs, a head like a battering ram. it looks along -Y; its back is 9 high
    sk=hidem('be_hide',(.018,.013,.015),(.085,.050,.048),((1,.075,.012),(1,.50,.12)),2.6,.30); bn=mat('be_horn',(.11,.080,.068),.42); b2=mat('be_bone',(.44,.34,.26),.5); ey=mat('be_eye',(1,.34,.05),.3,emit=5.); th=mat('be_throat',(1,.14,.02),.4,emit=2.4); pl=mat('be_plate',(.045,.034,.038),.35,metal=.7)
    B=dict(body=((0,1.5,6.2),None),chest=((0,-1.5,6.4),'body'),neck=((0,-3.8,7.2),'chest'),head=((0,-6.0,7.8),'neck'),jaw=((0,-6.4,7.0),'head'),tail1=((0,5.2,6.4),'body'),tail2=((0,8.0,6.0),'tail1'),tail3=((0,10.6,5.6),'tail2'))
    for S,s in(('L',1),('R',-1)): B.update({'fu'+S:((s*2.2,-2.4,5.8),'chest'),'fl'+S:((s*2.7,-2.6,3.0),'fu'+S),'hu'+S:((s*1.9,4.0,5.8),'body'),'hl'+S:((s*2.3,4.8,3.0),'hu'+S)})
    b=[('body',(0,1.6,6.3),2.35,(1,1.25,1)),('body',(0,4.0,6.2),2.0,(1,1.1,.95)),('chest',(0,-1.6,6.7),2.95,(1.05,1.05,1.0)),('chest',(0,-1.0,8.3),2.0,(1.1,1.2,.8)),('neck',(0,-3.9,7.5),1.95,(1,1.1,1)),('neck',(0,-5.0,7.8),1.55,(1,1,1)),('head',(0,-6.6,7.9),1.50,(1,1.15,.85)),('head',(0,-8.1,7.4),1.05,(1,1.2,.68)),('head',(0,-9.0,7.25),.78,(1.1,1,.66)),('jaw',(0,-7.4,6.45),.86,(1.05,1.3,.42)),('jaw',(0,-8.5,6.35),.62,(1.1,1,.45)),('tail1',(0,5.8,6.3),1.2,(1,1.2,1)),('tail1',(0,7.2,6.1),.85,(1,1.3,1)),('tail2',(0,8.8,5.9),.62,(1,1.5,1)),('tail3',(0,10.9,5.6),.45,(1,1.8,1))]
    for S,s in(('L',1),('R',-1)): b+=[('fu'+S,(s*2.45,-2.4,5.5),1.42,(.9,1,1.2)),('fu'+S,(s*2.7,-2.5,3.9),1.05,(.9,1,1.3)),('fl'+S,(s*2.75,-2.9,2.5),.82,(1,1,1.4)),('fl'+S,(s*2.75,-3.2,1.2),.72,(1,1,1.2)),('fl'+S,(s*2.75,-3.7,.55),.90,(1.1,1.25,.55)),('hu'+S,(s*2.1,4.2,5.4),1.45,(.85,1.1,1.25)),('hu'+S,(s*2.3,4.6,3.8),1.0,(.9,1,1.2)),('hl'+S,(s*2.35,5.3,2.5),.68,(1,1,1.4)),('hl'+S,(s*2.35,4.9,1.1),.62,(1,1,1.2)),('hl'+S,(s*2.35,4.3,.5),.82,(1.1,1.25,.55)),('head',(s*.85,-6.6,8.5),.55,(1,1.3,.7))]
    h=_eyes('head',[(s*1.02,-7.55,8.05) for s in(-1,1)]+[(s*1.22,-7.0,7.85) for s in(-1,1)],.25,ey)+_eyes('head',[(0,-7.2,6.95)],.62,th)
    for s in(-1,1):
        h+=[_hn('head',[(s*.9,-6.3,8.7),(s*2.6,-5.9,9.5),(s*3.9,-7.0,10.3),(s*3.9,-8.9,11.0),(s*3.1,-10.2,11.9)],.62,bn,.06,10,30,.65),_hn('head',[(s*1.2,-6.6,7.3),(s*2.1,-6.9,6.9),(s*2.4,-8.3,6.9),(s*1.9,-9.4,7.5)],.34,bn),_hn('head',[(s*.35,-9.4,7.7),(s*.42,-10.1,8.3),(s*.3,-10.1,9.1)],.22,bn)]
        h+=[_hn('head',[(s*(.25+.20*k),-9.35+.42*k,6.95),(s*(.28+.22*k),-9.5+.42*k,6.5),(s*(.26+.2*k),-9.3+.42*k,6.05-.1*(k==0))],.13,b2,0,6,9,.9) for k in range(4)]+[_hn('jaw',[(s*(.22+.19*k),-9.0+.45*k,6.45),(s*(.24+.21*k),-9.2+.45*k,6.95),(s*(.22+.2*k),-9.1+.45*k,7.35)],.11,b2,0,6,9,.9) for k in range(4)]
        for L,(x,y) in(('fl',(2.75,-4.3)),('hl',(2.35,3.7))): h+=[_hn(L+('L' if s>0 else 'R'),[(s*x+.5*j,y,.6),(s*x+.58*j,y-.55,.55),(s*x+.58*j,y-1.0,.05)],.24,bn,0,7,9,.8) for j in(-1,0,1)]
        h+=[_hn('chest',[(s*1.9,-1.9+1.0*k,8.6-.25*k),(s*(3.0+.2*k),-1.9+1.2*k,9.6-.3*k),(s*(3.2+.2*k),-1.2+1.4*k,10.9-.6*k)],.42,bn) for k in range(3)]
    for k in range(9): y=-4.2+1.25*k; z=9.3-.12*(k-2.5)**2*(k>2)-.25*(k<2); h.append(_hn('neck' if k<1 else 'chest' if k<4 else 'body' if k<8 else 'tail1',[(0,y,z-.8),(0,y+.35,z+.6),(0,y+1.1,z+1.75-.10*abs(k-3))],.46,(pl,bn)[k%2],0,7,11,.8))
    h+=[_hn('tail3',[(0,11.4,5.5),(s*.9,12.3,5.8),(s*.5,13.8,6.3)],.28,bn) for s in(-1,1)]; return Giant13('Beast13',B,b,h,sk,.30,5,.5)
def titan():   # a giant demon: two legs, three horns, and a tower for a weapon. 24 high, looks along -Y
    sk=hidem('ti_hide',(.016,.011,.013),(.090,.046,.042),((1,.070,.012),(1,.46,.10)),2.4,.17); bn=mat('be_horn',(1,1,1)); pl=mat('be_plate',(1,1,1)); ey=mat('be_eye',(1,1,1)); ru=mat('ti_rune',(1,.10,.02),.4,emit=2.); ed=mat('ti_edge',(.20,.14,.12),.4,metal=.8); b2=mat('be_bone',(1,1,1))
    B=dict(hip=((0,0,9.5),None),chest=((0,0,12.),'hip'),head=((0,-.8,18.3),'chest'),jaw=((0,-1.4,18.6),'head'))
    for S,s in(('L',1),('R',-1)): B.update({'au'+S:((s*4.3,0,16.6),'chest'),'al'+S:((s*5.6,0,12.0),'au'+S),'lu'+S:((s*1.7,0,9.0),'hip'),'ll'+S:((s*2.2,-.3,4.8),'lu'+S)})
    b=[('hip',(0,0,9.6),2.5,(1.1,.9,.9)),('chest',(0,0,12.0),2.7,(1.1,.85,1.)),('chest',(0,.1,14.9),3.5,(1.15,.85,.95)),('chest',(0,.6,17.0),2.3,(1.5,.9,.8)),('head',(0,-.9,18.9),1.5,(.95,1.05,1.05)),('head',(0,-1.9,18.5),.95,(1.05,.9,.8)),('jaw',(0,-1.7,17.7),.85,(1.1,1.05,.5))]
    for S,s in(('L',1),('R',-1)): b+=[('chest',(s*1.6,-1.6,15.4),1.9,(1.,.6,.8)),('au'+S,(s*4.5,0,16.5),1.95,(1,1,1)),('au'+S,(s*5.0,0,14.2),1.50,(1,1,1.3)),('al'+S,(s*5.6,-.1,11.8),1.25,(1,1,1.1)),('al'+S,(s*5.8,-.3,10.0),1.40,(1,1,1.3)),('al'+S,(s*5.9,-.5,8.0),1.15,(1,1.1,1)),('lu'+S,(s*1.9,0,8.2),1.95,(1,1,1.1)),('lu'+S,(s*2.1,-.2,6.2),1.55,(1,1,1.2)),('ll'+S,(s*2.2,-.1,3.9),1.25,(1,1,1.3)),('ll'+S,(s*2.2,0,2.0),1.05,(1,1,1.3)),('ll'+S,(s*2.2,-.7,.75),1.25,(1.05,1.4,.6))]
    h=_eyes('head',[(s*.58,-2.25,19.15) for s in(-1,1)],.22,ey)+_eyes('head',[(0,-2.3,17.95)],.42,ru)
    for s in(-1,1):
        S='L' if s>0 else 'R'; h+=[_hn('head',[(s*.9,-.6,20.0),(s*2.8,-.4,20.8),(s*4.1,-1.1,22.4),(s*3.5,-1.8,24.6)],.66,bn,.06,10,28,.65),_hn('head',[(s*1.1,-.9,18.7),(s*2.0,-1.3,18.2),(s*2.0,-2.6,18.1)],.32,bn)]; h+=[_hn('jaw',[(s*(.25+.28*k),-2.5+.2*k,17.9),(s*(.27+.3*k),-2.75+.2*k,18.5),(s*(.25+.28*k),-2.65+.2*k,19.0-.15*k)],.13,b2,0,6,9,.9) for k in range(3)]
        h+=[_hn('au'+S,[(s*(4.6+.7*k),.2,17.9-.5*k),(s*(5.4+1.0*k),.4,19.6-.9*k),(s*(5.5+1.3*k),1.0,21.6-1.8*k)],.62,(pl,bn)[k%2]) for k in range(3)]+[_hn('al'+S,[(s*6.8,.1,11.2-.9*k),(s*8.1,.5,11.6-.8*k),(s*8.5,1.1,12.9-.9*k)],.36,bn) for k in range(3)]
        M=C.Mesh(); plate(M,(s*4.7,0,16.9),(2.4,2.2,1.6),(-pi,pi),(.0,1.45),pl,'x',ed); [plate(M,(s*4.8,0,16.4-.8*k),(2.3-.12*k,2.1-.1*k,1.4),(-pi,pi),(.06,.6),pl,'x',ed) for k in(0,1)]; h.append(('au'+S,M.v[:],M.f[:],pl)); M=C.Mesh(); sleeve(M,(s*5.85,-.3),(1.65,1.65),(11.0,8.8),pl,'x',.15); h.append(('al'+S,M.v[:],M.f[:],pl)); M=C.Mesh(); sleeve(M,(s*2.2,-.1),(1.5,1.5),(4.4,1.3),pl,'x',.15); h.append(('ll'+S,M.v[:],M.f[:],pl)); h+=[_hn('ll'+S,[(s*2.2+.75*j,-1.9,.8),(s*2.2+.8*j,-2.8,.75),(s*2.2+.8*j,-3.4,.1)],.34,bn,0,7,9,.8) for j in(-1,0,1)]+[_hn('ll'+S,[(s*2.2,-1.5,4.2),(s*2.2,-2.4,5.2),(s*2.2,-2.2,6.8)],.5,pl)]
    M=C.Mesh(); [plate(M,(0,0,10.0-.9*k),(3.0,2.5,1.5),(q-.33,q+.33),(-1.1,.5),pl,'x') for k in(0,1) for q in np.linspace(-2.6,2.6,9)]; h.append(('hip',M.v[:],M.f[:],pl)); M=C.Mesh(); [M.tube([(s*3.4,-1.6,17.4),(0,-3.1,14.6),(-s*2.8,-2.1,11.2)],.42,pl,'x',n=6) for s in(-1,1)]; h.append(('chest',M.v[:],M.f[:],pl)); M=C.Mesh(); M.ball((0,-3.3,14.6),.95,ru,'x',(1,.5,1)); h.append(('chest',M.v[:],M.f[:],ru)); [h.append(_hn('chest',[(0,2.2,17.4-1.5*k),(0,3.6,18.2-1.5*k),(0,4.6,19.6-1.6*k)],.5,bn)) for k in range(4)]
    # the mace: a tower with teeth, held in the right hand, standing up along +Z from the fist when the arm hangs forward
    M=C.Mesh(); M.tube([(-5.9,2.5,7.4),(-5.9,-9.5,7.4)],.42,mat('k9_haft',(1,1,1)),'x',n=8); h.append(('alR',M.v[:],M.f[:],mat('k9_haft',(1,1,1)))); M=C.Mesh(); [M.tube([(-5.9,-9.2-1.25*k,7.4),(-5.9,-10.3-1.25*k,7.4)],[1.9-.05*k,2.25-.05*k],pl,'x',n=7) for k in range(5)]; h.append(('alR',M.v[:],M.f[:],pl)); M=C.Mesh(); [M.tube([(-5.9,-10.35-1.25*k,7.4),(-5.9,-10.5-1.25*k,7.4)],1.98,ru,'x',n=9) for k in range(4)]; h.append(('alR',M.v[:],M.f[:],ru)); h+=[_hn('alR',[(-5.9+cos(q)*1.9,-9.9-1.4*k,7.4+sin(q)*1.9),(-5.9+cos(q)*3.9,-10.1-1.4*k,7.4+sin(q)*3.9)],.5,ed,0,6,8,1.) for k in range(4) for q in[j*pi/3+.5*k for j in range(6)]]
    return Giant13('Titan13',B,b,h,sk,.52,4,.6)

def sunblade():   # Seraphiel's: white fire in a frame of gold, longer than a man is tall. grip at the origin, point up
    M=C.Mesh(); g=Z('ce_gold',(1,1,1)); w=Z('sb_white',(.95,.95,.98),.14,metal=.5); e=mat('sb_edge',(1,.80,.42),.2,emit=2.0); M.tube([(0,0,-1.5),(0,0,.5)],.12,Z('sb_grip',(.24,.28,.40),.5),'x',n=8); [M.tube([(cos(q*3)*.14,sin(q*3)*.14,-1.4+.30*q) for q in[i*.25 for i in range(25)]],.03,g,'x',n=5)]; M.ball((0,0,-1.65),.22,e,'x'); M.ball((0,0,.85),.36,e,'x',(1,.6,1.2))
    for s in(-1,1): [add(M,plume((s*.30,0,.75+.12*k),(s*1.,0,.15+.42*k),(0,-1,0),1.9-.30*k,.20,.12),(g,w,g)[k],'x') for k in range(3)]
    n=18; zs=np.linspace(1.,9.4,n); vs=[]
    for i,z in enumerate(zs): u=i/(n-1); q=.50*(1-.30*sin(u*pi))*(1 if u<.82 else max(0.,1-(u-.82)/.18)**.8)+.01; t_=.11*(1-.4*u); vs+=[(-q,0,z),(-q*.55,-t_,z),(-.07,-t_*1.1,z),(.07,-t_*1.1,z),(q*.55,-t_,z),(q,0,z),(q*.55,t_,z),(.07,t_*1.1,z),(-.07,t_*1.1,z),(-q*.55,t_,z)]
    f=lambda js:[[10*i+j,10*i+(j+1)%10,10*i+10+(j+1)%10,10*i+10+j] for i in range(n-1) for j in js]; M.add(vs,f((0,4,5,9)),e,'x'); M.add(vs,f((1,3,6,8)),w,'x'); M.add(vs,f((2,7)),g,'x'); return static_(M,'SunBlade')
def nightblade():   # Aeron's answer: night with an edge of gold. it is there only while he wants it
    M=C.Mesh(); k=Z('nb_black',(.012,.010,.014),.10,metal=.8); e=mat('nb_edge',(1,.50,.10),.25,emit=2.4); M.tube([(0,0,-1.2),(0,0,.6)],.11,k,'x',n=8); M.ball((0,0,.7),.26,e,'x',(1,.6,1.1)); [add(M,horn([(s*.15,0,.7+.1*j),(s*(1.0-.2*j),0,.45+.35*j),(s*(1.9-.5*j),0,1.0+.5*j)],.19,0,6,13,.75),(k,e)[j],'x') for s in(-1,1) for j in(0,1)]; n=18; vs=[]
    for i in range(n): u=i/(n-1); z=.9+8.2*u; q=(.44+.10*sin(u*7+.4))*(1 if u<.80 else max(0.,1-(u-.80)/.20)**.8)+.01; b=-.35*u*u; vs+=[(b-q,0,z),(b-q*.45,-.10,z),(b+q*.45,-.10,z),(b+q,0,z),(b+q*.45,.10,z),(b-q*.45,.10,z)]
    f=lambda js:[[6*i+j,6*i+(j+1)%6,6*i+6+(j+1)%6,6*i+6+j] for i in range(n-1) for j in js]; M.add(vs,f((0,2,3,5)),e,'x'); M.add(vs,f((1,4)),k,'x'); return static_(M,'NightBlade')
