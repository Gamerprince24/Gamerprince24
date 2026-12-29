"""New in Episode 2: Azrael, angel of war, and the wings and the sword that go with him. Aeron, Lyra, Seraphiel, the soldier and the village are film5/cast5.py, unchanged."""
from cast5 import *
import cast4
from cast2 import _shell
from world4 import _attr,_val,_rgb,_mixc,_noise,_v
def flamewing(name,cols=((.22,.004,.003),(.95,.022,.004),(1,.14,.012),(1,.60,.20))):   # a feather that never stops burning: its edge is torn by fire, its rib is white hot
    def fn():
        x,y,z=_attr('uv'); q=x.abs(); w=_noise(_v(x*1.5+z*9,y*3.2-_val('t')*2.4,z*13),1.5,3,.5); g=_val('g',1.); k=1.05-q*(.30+.75*y)-y**1.5*.62+(w-.5)*(.55+1.0*y)+(g-1)*.8
        c=_mixc(k.step(.30,.36),_rgb('rim',cols[0]),_rgb('col',cols[1])); c=_mixc(k.step(.70,.78),c,_rgb('mid',cols[2])); rib=(1-(q*7).op('MINIMUM',1.))*(1-y*.8); c=_mixc((k+rib*.75).step(1.12,1.22),c,_rgb('core',cols[3])); return k.step(.20,.24),c,(k.step(.30,1.)*1.5+.55)*_val('e',1.6)
    m=energy(name,fn); m.surface_render_method='DITHERED'; return m
def redlit(M):   # the same second pair of eyes, but his burn red
    q=cast4.mat; cast4.mat=lambda n,*a,**k:q('z_eyelit',(1,.13,.015),.4,emit=1.5)
    try: eyelit(M)
    finally: cast4.mat=q
def firewings(name,m,seed,size,tilt,at):   # the arm of the wing burns too, in moving bands
    w=Wings(name,m,seed,0,at,size,tilt); n=len(w.o.data.vertices); a=np.zeros((n,3)); w.o.data.attributes['uv'].data.foreach_get('vector',u:=np.zeros(n*3,np.float32)); a[:]=u.reshape(-1,3); j=np.arange(160); a[-160:]=np.stack([.35+.3*np.sin(j*pi/4),.30+.22*np.sin(j*1.7),j/37.],1); attr(w.o,'uv',a); return w
def azrael():
    def x(M):
        a=mat('z_crimson',(.40,.012,.014),.24,metal=.72); a2=mat('z_deep',(.13,.008,.012),.36,metal=.7); g=mat('z_gold',(1,.56,.14),.22,metal=.97); g2=mat('z_gold2',(.62,.28,.05),.34,metal=.95); un=mat('z_mail',(.045,.030,.035),.5,metal=.7); ru=vein('z_rune',(1,.05,.004),.8); cl=mat('z_cloth_top',(.20,.010,.012),.85,sheen=.4); hm=zblend('z_hair',(.020,.008,.010),(.50,.020,.008),5.6,2.6,.25); hd=mat('z_hair2',(.075,.012,.012),.45); sk=mat('Azrael_skin',(.62,.38,.28),.5); r=random.Random(12)
        M.box((0,0,2.98),(2.24,1.16,2.0),un,'torso',.06); cuirass(M,a,a2,g,ru)
        for s in(-1,1):   # breastplate of overlapping flames, a sun with a blade through it on the heart
            for i in range(5): add(M,horn([(s*(.10+.16*i),-.90+.05*i,3.02+.05*i),(s*(.34+.17*i),-1.02+.06*i,3.42),(s*(.30+.21*i),-.88+.05*i,3.92+.06*(i%2))],.15,0,7,12,.7),g if i%2 else a,'torso')
            [M.tube([(s*(.30+.18*i),-.86,2.72-.05*i),(s*(.42+.17*i),-.90,2.52),(s*(.30+.16*i),-.84,2.32)],.022,ru,'torso',n=5) for i in range(3)]
        M.ball((0,-1.05,3.42),.17,ru,'torso',(1,.6,1)); M.tube([(.29*cos(q),-1.05,3.42+.29*sin(q)) for q in[i*pi/12 for i in range(25)]],.035,g,'torso',n=6); [add(M,horn([(cos(q)*.30,-1.05,3.42+sin(q)*.30),(cos(q)*(.62 if i%2 else .48),-1.02,3.42+sin(q)*(.62 if i%2 else .48))],.075,0,6,5,1),g,'torso') for i,q in enumerate([j*pi/6 for j in range(12)])]; add(M,horn([(0,-1.10,3.75),(0,-1.12,2.9),(0,-1.0,2.25)],.10,0,6,9,.8),ru,'torso')
        belt(M,2.10,a2,g,2.30); add(M,horn([(0,-.80,2.30),(0,-1.0,2.05),(0,-.92,1.55)],.26,0,8,10,.7),g,'torso'); M.ball((0,-1.02,2.10),.12,ru,'torso')
        for i in range(9): q=-1.5+.375*i; plate(M,(sin(q)*.40,-cos(q)*.15,1.62),(1.02,.80,1.02+.10*(i%2==0)),(q-.18,q+.18),(-1.2,.55),a if i%2 else a2,'torso',g,6,9); i%2==0 and M.tube([(sin(q)*1.42,-cos(q)*.96,1.62),(sin(q)*1.45,-cos(q)*.99,1.30),(sin(q)*1.44,-cos(q)*.96,1.05)],.026,ru,'torso',n=5)
        for k,(x0,x1,L) in enumerate(((-.40,-.02,.22),(.02,.42,.40))): sheet(M,((x0,x1,-.90,2.0),(x0-.06,x1+.06,-1.12,L)),.05,cl,'torso',10)
        for S,s in sides:
            X_=s*1.64; tw=tailw(S); [sheet(M,((s*(.02+.43*i),s*(.42+.43*i),.68,3.95),(s*(.10+.60*i),s*(.46+.62*i),1.6+.15*i,.12+.35*r.random())),.06,cl,tw,15) for i in range(3)]; M.tube([(s*.05,.72,3.98),(s*1.32,.72,3.98)],.08,g,tw,n=7)   # a war cloak in strips
            for i in range(4): plate(M,(X_+s*(.14-.02*i),0,4.02-.25*i),(1.28-.06*i,1.14-.05*i,.72),(-pi,pi),(.05,1.45) if i==0 else (.08,.60),(a,g,a2,a)[i],'armU.'+S,g)
            [add(M,horn([(X_+s*(.05+.20*i),-.05+.10*i,4.55-.10*i),(X_+s*(.42+.30*i),.10+.12*i,5.35-.26*i),(X_+s*(.34+.50*i),.24+.10*i,6.25-.60*i)],.20,.05,9,15,.8),(g,a,g,a)[i],'armU.'+S) for i in range(4)]; M.ball((X_+s*.12,-1.10,4.16),.15,ru,'armU.'+S,(1,.7,1)); [add(M,horn([(X_+s*.12+cos(q)*.17,-1.08,4.16+sin(q)*.17),(X_+s*.12+cos(q)*.36,-1.06,4.16+sin(q)*.36)],.06,0,5,4,1),g,'armU.'+S) for q in[j*pi/4 for j in range(8)]]
            sleeve(M,(X_,0),(.70,.70),(3.05,2.05),a,'armL.'+S,.16,g); plate(M,(X_,-.06,2.64),(.84,.86,.62),(-1.15,1.15),(-.7,.85),a2,'armL.'+S,g); [M.tube([(X_+q,-.92,2.95),(X_+q+.10,-.94,2.72),(X_+q-.06,-.93,2.55),(X_+q+.04,-.90,2.32)],.026,ru,'armL.'+S,n=5) for q in(-.18,.16)]; [add(M,horn([(X_+s*.62,-.1+.22*i,2.95-.22*i),(X_+s*1.0,.05+.24*i,3.12-.20*i),(X_+s*1.22,.22+.26*i,3.50-.24*i)],.12,0,7,9),g,'armL.'+S) for i in range(3)]; M.box((X_,0,2.12),(1.10,1.10,.30),un,'armL.'+S,.06)
            sleeve(M,(s*.505,0),(.60,.60),(1.05,.12),a,'legL.'+S,.10,g); plate(M,(s*.505,-.28,1.12),(.45,.42,.42),(-1.4,1.4),(-1.2,1.3),g,'legL.'+S,g2); add(M,horn([(s*.505,-.62,1.15),(s*.505,-.95,1.42),(s*.505,-.92,1.85)],.16,0,7,10),g,'legL.'+S); [plate(M,(s*.505,-.20-.18*i,.02),(.60-.07*i,.64-.02*i,.40-.06*i),(-1.6,1.6),(.05,1.4),a if i%2 else a2,'legL.'+S,g if i==0 else None) for i in range(3)]; plate(M,(s*.52,0,1.80),(.68,.68,.46),(-1.5,1.5),(-.9,.25),a,'legU.'+S,g); M.tube([(s*.505,-.66,.95),(s*.60,-.68,.72),(s*.46,-.68,.52),(s*.52,-.66,.30)],.024,ru,'legL.'+S,n=5)
        M.tube([(sin(q)*.86,-cos(q)*.66+.02,4.00-.06*cos(q)) for q in[i*pi/14 for i in range(29)]],.18,a,'torso',n=9); M.tube([(sin(q)*.93,-cos(q)*.73+.02,3.88-.06*cos(q)) for q in[i*pi/14 for i in range(29)]],.06,g,'torso',n=6); [add(M,horn([(s*.60,.32,4.0),(s*1.0,.50,4.55),(s*1.02,.66,5.25)],.26,0,7,12,.6),a,'torso') for s in(-1,1)]
        # hair like a banner after a battle, a crown that is half helm: sun rays and two swept horns
        cap=[_shell(2*pi*i/36,pi/2+((.54-1.15*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,.055) for j in range(9) for i in range(36)]; add(M,(cap,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),hd,'head')
        for i in range(34): q=1.0+(2*pi-2.0)*i/33; X_=sin(q); Y_=-cos(q); L=1.7+.5*sin(i*2.7); add(M,horn([H(X_*.22,Y_*.2+.10,.82),H(X_*.74,Y_*.74,.56),H(X_*.92,Y_*.92+.05,-.15),H(X_*1.12,Y_*1.12+.25,-.9),H(X_*1.22+.12*sin(i*3),Y_*1.2+.65,-L)],.15,0,7,18,.55),(hm,hd,hm)[i%3],lambda p:(lambda k:{'head':1-k,'torso':k})(min(1,max(0,(4.1-p.z)/1.2))))
        [add(M,horn([H(s*(.05+.06*k),-.42,.82),H(s*(.34+.10*k),-.84,.60),H(s*(.62+.05*k),-.80,.16),H(s*(.74+.04*k),-.70,-.42-.22*k)],.13,0,7,16,.6),(hm,hd)[k%2],'head') for s in(-1,1) for k in(0,1,2)]; add(M,horn([H(.02,-.44,.82),H(.12,-.90,.55),H(.20,-.82,.12)],.10,0,7,12,.6),hm,'head')
        M.tube([H(sin(q)*.77,-cos(q)*.75,.40-.12*max(0,cos(q))**3) for q in[i*pi/18 for i in range(37)]],.075,g,'head',n=8); M.ball(H(0,-.84,.30),.10,ru,'head',(.7,.6,1.6)); [add(M,horn([H(sin(q)*.78,-cos(q)*.76,.42),H(sin(q)*.94,-cos(q)*.92+.04,.70),H(sin(q)*.92,-cos(q)*.70+.22,.98+.34*cos(q)*(i%2==0))],.085,0,6,9,.8),g if i%2==0 else a,'head') for i,q in enumerate([-1.2+.4*i for i in range(7)])]
        [add(M,horn([H(s*.72,-.10,.42),H(s*1.18,.05,.62),H(s*1.45,.30,1.10),H(s*1.32,.45,1.75)],.21,.06,10,20,.75),a2,'head') for s in(-1,1)]; [plate(M,H(s*.62,-.20,.02),(.22,.52,.62),((-1.4,.4) if s<0 else (-.4,1.4)),(-1.1,1.0),a,'head',g,8,8) for s in(-1,1)]
        nose(M,sk,.07); M.tube([H(-.40,-.612,.22),H(-.34,-.616,.0),H(-.40,-.614,-.24)],[.020,.026,.006],mat('z_scar',(.86,.50,.40),.7),'head',n=5); [M.tube([H(s*.44,-.612,-.06),H(s*.52,-.613,-.20),H(s*.46,-.612,-.36)],[.020,.020,.003],ru,'head',n=4) for s in(-1,1)]; [M.tube([H(s*(.10+.11*j),-.612,.125+.035*sin(j*1.0)) for j in range(4)],[.012,.018,.018,.004],hd,'head',n=5) for s in(-1,1)]
    return cast4.make('Azrael',skin=(.62,.38,.28),top=(.045,.030,.035),pants=(.06,.03,.035),shoe=(.10,.02,.02),hair=None,haircol=(.05,.012,.012),eye=(1,.22,.03),brow=(.035,.010,.010),extra=lambda M:(x(M),redlit(M)),bulk=1.18,tails=True)
def warblade():   # taller than the man who carries it. grip at the origin, point up +Z; the edge burns, the middle is written on
    M=stage.C.Mesh(); st=mat('zb_steel',(.13,.030,.032),.20,metal=.9); ed=mat('zb_edge',(1,.07,.006),.3,emit=1.6); g=mat('z_gold',(1,.56,.14),.22,metal=.97); dk=mat('zb_grip',(.05,.02,.02),.6); ru=vein('z_rune2',(1,.20,.03),2.2)
    M.tube([(0,0,-1.5),(0,0,1.0)],.15,dk,'x',n=8); [M.tube([(0,0,-1.3+.32*i),(0,0,-1.2+.32*i)],.20,g,'x',n=8) for i in range(7)]; add(M,horn([(0,0,-1.45),(0,0,-1.9),(0,0,-2.4)],.24,0,8,7,.8),g,'x'); M.ball((0,0,-1.55),.27,ru,'x')
    M.ball((0,0,1.30),.42,ru,'x',(1,.8,1)); M.tube([(cos(q)*.56,0,1.30+sin(q)*.56) for q in[i*pi/12 for i in range(25)]],.09,g,'x',n=7); [add(M,horn([(s*.35,0,1.25-.12*i),(s*(1.25+.1*i),0,1.10-.30*i),(s*(2.05-.35*i),0,2.05-.95*i)],.27-.04*i,0,7,13,.7),g,'x') for s in(-1,1) for i in range(3)]
    n=22; W_=lambda u:(.62+.16*sin(u*9.5)*(1-u)+.10*u)*(1 if u<.80 else (1-(u-.80)/.20)**.75+.0)+.012; zs=[1.5+8.6*i/(n-1) for i in range(n)]; vs=[]   # flame shaped, wide as a door
    for i,z in enumerate(zs): u=i/(n-1); q=W_(u); vs+=[(-q,0,z),(-q*.72,-.10,z),(0,-.17*(1-.6*u),z),(q*.72,-.10,z),(q,0,z),(q*.72,.10,z),(0,.17*(1-.6*u),z),(-q*.72,.10,z)]
    f=lambda js:[[8*i+j,8*i+(j+1)%8,8*i+8+(j+1)%8,8*i+8+j] for i in range(n-1) for j in js]; M.add(vs,f((1,2,5,6)),st,'x'); M.add(vs,f((0,3,4,7)),ed,'x'); [M.tube([(0,s*.175,1.7),(0,s*.10,8.2)],.045,ru,'x',n=5) for s in(-1,1)]
    for i in range(9):   # letters older than heaven
        z=2.3+.62*i; [M.tube([(x_*.22+a*.12,s*.165*(1-.05*i)-s*.0,z+b*.17) for a,b in p],.022,ru,'x',n=4) for s in(-1,1) for x_ in(-1,1) for p in(((-1,1),(1,0),(-1,-1)),((0,1),(0,-1)),((1,1),(-1,.2),(1,-.4)))[i%3:i%3+1]]
    o=stage.fxo(M,'WarBlade',True); o.rotation_mode='XYZ'; return o
