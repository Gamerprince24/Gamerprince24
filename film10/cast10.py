"""New in Episode 5: Razeth, general of the abyss, his greatsword and what it turns into, his wings of smoke and fire, and the thing that stands behind him when he stops holding back."""
from cast9 import *
from cast9 import _shell
from stage import grid
from stage import energy,setm
from world4 import nodesmat,_pos
from stage import _attr,_val,_rgb,_mixc,_noise,_voro,_v,_facing
from beast3 import melt
def rest(o): n=len(o.data.vertices); a=np.zeros(n*3,np.float32); o.data.vertices.foreach_get('co',a); attr(o,'rest',a.reshape(-1,3)); return o
def obsidian(name,a,b,cr=1.):   # scratched volcanic glass. 'hot': the fire in it comes to the surface, from the heart outwards
    def fn():
        x,y,z=_attr('rest'); p=_v(x,y,z); n=_noise(p,1.5,5,.6); s=_noise(_v(x*2.2+z*3,y*2.2,z*34+x*21),1.0,2); s2=_noise(_v(x*30-z*12,y*3,z*3),1.0,2); sc_=(1-(s-.5).abs().step(.0,.010))*n.step(.50,.66)*.8+(1-(s2-.5).abs().step(.0,.012))*n.step(.55,.4)*.7
        d=_voro(_v(x+n*.5,y,z+n*.6),1.25,'DISTANCE_TO_EDGE'); h=_val('hot',0.); k=(1-d.step(.0,.032))*(h*1.6-(1-n)*1.1).step(.0,.5)*cr; c=_mixc(n.step(.3,.75),_rgb('a',a),_rgb('b',b)); c=_mixc(sc_*.45,c,_rgb('s',(.34,.28,.30))); return _mixc(k,c,_mixc(d.step(.0,.018),_rgb('g2',(1,.24,.03)),_rgb('g1',(1,.055,.008)))),n*.35-sc_*.25-k*.4,k*2.4
    return nodesmat(name,fn,.20,.62)
RZM=['rz_m%d'%i for i in range(7)]   # his markings, in the order in which they wake: heart, throat and belly, shoulders, forearms, hands and skirt, legs, face and horns
def razeth():
    def x(M):
        a=obsidian('rz_obs',(.010,.008,.010),(.046,.036,.042)); a2=obsidian('rz_obs2',(.022,.015,.018),(.070,.050,.054)); ed=mat('rz_edge',(.36,.27,.27),.22,metal=.96); br=mat('rz_bronze',(.30,.085,.045),.32,metal=.95); m=[vein(n,(1,.050,.008),1.2) for n in RZM]; un=obsidian('rz_mail',(.014,.009,.010),(.034,.022,.024),1.3); hr=mat('rz_hair',(.17,.010,.010),.45,sheen=.4); h2=mat('rz_hair2',(.42,.030,.016),.45); dk=mat('rz_dark',(.012,.009,.011),.55); bone=zblend('rz_horn',(.020,.013,.013),(.30,.050,.022),5.0,7.0); tu=mat('rz_tusk',(.62,.50,.38),.45); sk=mat('Razeth_skin',(.21,.052,.045),.5); r=random.Random(55)
        M.box((0,0,2.98),(2.62,1.42,2.04),un,'torso',.07)
        # chest: two slabs like cliff faces that nearly meet, a furnace behind the gap
        for s in(-1,1):
            plate(M,(s*.62,-.06,3.40),(.92,1.02,.66),((-1.2,.85) if s<0 else (-.85,1.2)),(-.62,.85),a,'torso',ed,14,10); plate(M,(s*.60,-.16,3.48),(.72,1.00,.40),((-1.0,.6) if s<0 else (-.6,1.0)),(-.4,.7),a2,'torso',br,12,8)
            for i in range(3): plate(M,(s*.46,-.02,2.86-.30*i),(.80-.06*i,1.06-.04*i,.38),((-1.3,.75) if s<0 else (-.75,1.3)),(-.5,.75),(a2,a)[i%2],'torso',ed)
            [runes(M,[(s*(.26+.24*i),-1.30+.05*i,3.98),(s*(.40+.22*i),-1.335+.05*i,3.72),(s*(.24+.24*i),-1.33+.05*i,3.50),(s*(.42+.20*i),-1.29+.05*i,3.22)],m[0],'torso',.030) for i in range(3)]; [runes(M,[(s*(.20+.20*i),-1.14+.02*i,2.92),(s*(.36+.16*i),-1.13+.02*i,2.68),(s*(.18+.2*i),-1.10+.02*i,2.42)],m[1],'torso',.028) for i in range(3)]
            [M.tube([(s*(.42+.22*i),-1.30+.06*i,3.95-.16*i),(s*(.78+.16*i),-1.26+.07*i,3.44-.16*i)],.012,ed,'torso',n=4) for i in range(2)]
        add(M,horn([(0,-1.05,4.02),(0,-1.18,3.35),(0,-1.0,2.2)],.15,0,7,12,.6),m[0],'torso'); M.ball((0,-1.24,3.50),.20,m[0],'torso',(1,.55,1.2)); [add(M,horn([(cos(q)*.24,-1.22,3.50+sin(q)*.30),(cos(q)*.44,-1.24,3.50+sin(q)*.46),(cos(q+.35)*.56,-1.16,3.50+sin(q+.35)*.56)],.10,0,6,8,.9),br,'torso') for q in[j*pi/3+pi/6 for j in range(6)]]
        belt(M,2.08,dk,ed,2.72); plate(M,(0,-.36,2.04),(.60,.86,.58),(-1.,1.),(-.8,.8),a,'torso',br); M.ball((0,-1.24,2.08),.15,m[1],'torso',(1,.5,1)); [add(M,horn([(s*.26,-1.16,2.16),(s*.62,-1.26,2.36),(s*.80,-1.18,2.86)],.115,0,7,10),ed,'torso') for s in(-1,1)]
        for i in range(9):
            q=-1.72+.43*i
            if abs(q)<.6: continue
            plate(M,(sin(q)*.46,-cos(q)*.20,1.62),(1.24,1.0,.86+.18*(i%2==0)),(q-.23,q+.23),(-1.22,.55),a if i%2 else a2,'torso',ed if i%2==0 else br,7,9); i%2==0 and runes(M,[(sin(q)*1.72,-cos(q)*1.22,1.66),(sin(q)*1.76,-cos(q)*1.26,1.26),(sin(q)*1.70,-cos(q)*1.20,.80)],m[4],'torso',.030)
        sheet(M,((-.50,.50,-1.14,2.0),(-.58,.58,-1.42,-.02)),.06,mat('rz_cloth',(.115,.006,.008),.85,sheen=.4),'torso',10); runes(M,[(0,-1.22,1.80),(-.18,-1.28,1.42),(.16,-1.34,1.02),(-.12,-1.40,.60),(0,-1.45,.22)],m[4],'torso',.036)
        M.tube([(-1.35,-.62,4.12),(-.6,-1.42,3.30),(.35,-1.40,2.66),(1.18,-.86,2.22)],.075,ed,'torso',n=6); [M.ball(V((-1.35,-.62,4.12)).lerp(V((1.18,-.86,2.22)),k)+V((0,-.72*sin(pi*k)**.8,0)),.115,ed,'torso',(1.3,.7,.8)) for k in[.12*j+.06 for j in range(8)]]   # a chain across the chest, from those who did not surrender either
        for S,s in sides:
            X_=s*1.68
            for i in range(3):   # shoulders like roofs of a fortress: three slabs, each wider than the last
                w=(1.46,1.32,1.18)[i]; z=(3.86,3.50,3.18)[i]; plate(M,(X_+s*(.52-.12*i),0,z),(w,1.48-.14*i,(.84,.66,.54)[i]),(-pi,pi),(-.05,1.45) if i==0 else (.02,.62),(a,a2,a)[i],'armU.'+S,(ed,br,ed)[i],28,8)
            for q in(-.75,0,.75): c_=V((X_+s*(.52+1.10*cos(q)),-1.16*sin(q),4.26)); add(M,horn([c_-V((0,0,.2)),c_+V((s*.30*cos(q),-.24*sin(q),.34)),c_+V((s*.36*cos(q),-.30*sin(q),.86))],.24,0,7,9,.9),ed,'armU.'+S)
            # on each shoulder the skull of something that had horns too
            K_=V((X_+s*.34,-1.42,3.92)); M.ball(K_,.40,br,'armU.'+S,(.95,.75,1.05)); M.box(K_+V((0,-.10,-.38)),(.44,.44,.34),br,'armU.'+S,.08); [M.ball(K_+V((q*.17,-.27,.03)),.105,m[2],'armU.'+S,(1,.6,1)) for q in(-1,1)]; [add(M,horn([K_+V((q*.24,-.02,.24)),K_+V((q*.60,-.10,.42)),K_+V((q*.66,-.24,.78))],.11,0,7,10,.8),ed,'armU.'+S) for q in(s,)]; [add(M,horn([K_+V((q,-.32,-.46)),K_+V((q,-.36,-.58)),K_+V((q,-.32,-.72))],.045,0,5,5),tu,'armU.'+S) for q in(-.14,-.05,.05,.14)]
            [runes(M,[(X_+s*(.52+1.36*cos(q)),-1.38*sin(q),4.18),(X_+s*(.52+1.47*cos(q+.10)),-1.49*sin(q+.10),3.88),(X_+s*(.40+1.35*cos(q-.02)),-1.37*sin(q-.02),3.52),(X_+s*(.28+1.22*cos(q+.10)),-1.24*sin(q+.10),3.20)],m[2],'armU.'+S,.034) for q in(-.35,.10,.55,.95)]
            sleeve(M,(X_,0),(.90,.90),(3.12,2.00),a,'armL.'+S,.26,ed); [plate(M,(X_,-.05,2.92-.33*i),(1.10-.05*i,1.12-.05*i,.46),(-1.35,1.35),(-.55,.75),(a2,a)[i%2],'armL.'+S,(br,ed)[i%2]) for i in range(3)]; [runes(M,[(X_+q,-1.20,3.06),(X_+q+.15,-1.215,2.80),(X_+q-.06,-1.17,2.52),(X_+q+.10,-1.12,2.22)],m[3],'armL.'+S,.034) for q in(-.34,-.02,.30)]; [M.tube([(X_+cos(q)*1.02,sin(q)*1.02,z) for q in[j*pi/10 for j in range(21)]],.034,m[3],'armL.'+S,n=5) for z in(2.10,)]
            [add(M,horn([(X_+s*.84,-.35+.35*i,2.86-.2*i),(X_+s*1.34,-.30+.38*i,3.12-.16*i),(X_+s*1.52,-.18+.42*i,3.62-.2*i)],.20,0,7,11),ed,'armL.'+S) for i in range(3)]; M.box((X_,0,2.02),(1.42,1.42,.44),a2,'armL.'+S,.10); [M.box((X_+(-.46+.31*j),-.72,2.04),(.26,.18,.32),ed,'armL.'+S,.05) for j in range(4)]
            sleeve(M,(s*.505,0),(.76,.76),(1.12,.10),a,'legL.'+S,.16,ed); plate(M,(s*.505,-.32,1.18),(.58,.56,.56),(-1.4,1.4),(-1.2,1.3),a2,'legL.'+S,br); add(M,horn([(s*.52,-.80,1.20),(s*.56,-1.22,1.46),(s*.56,-1.20,1.98)],.22,0,7,12),ed,'legL.'+S); [plate(M,(s*.52,-.28-.22*i,.02),(.80-.07*i,.82-.02*i,.52-.07*i),(-1.6,1.6),(.05,1.4),(a,a2)[i%2],'legL.'+S,ed if i==0 else br) for i in range(3)]; plate(M,(s*.54,0,1.86),(.88,.88,.56),(-1.5,1.5),(-.9,.25),a,'legU.'+S,ed); runes(M,[(s*.505,-.86,1.0),(s*.64,-.89,.76),(s*.42,-.89,.50),(s*.56,-.87,.22)],m[5],'legL.'+S,.036); [M.box((s*(.52+.24*(k-1)),-1.02,.12),(.20,.34,.20),ed,'legL.'+S,.05) for k in range(3)]
        cape9(M,ed,'rz_cape',m[4],4.1,6,(.125,.006,.009),1.1,.03)
        M.tube([(sin(q)*1.06,-cos(q)*.82+.04,3.98-.06*cos(q)) for q in[i*pi/14 for i in range(29)]],.19,a,'torso',n=9); M.tube([(sin(q)*1.12,-cos(q)*.90+.04,3.86-.06*cos(q)) for q in[i*pi/14 for i in range(29)]],.060,m[1],'torso',n=6)
        # an open helm, cheeks of iron, horns that come forward like a charge, a warrior's tail of red hair
        cap=[_shell(2*pi*i/36,pi/2+((.46-1.10*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,.085) for j in range(9) for i in range(36)]; add(M,(cap,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),a,'head')
        plate(M,H(0,-.02,.40),(.80,.80,.34),(-1.35,1.35),(-.55,.95),a2,'head',ed,22,8); add(M,horn([H(0,-.36,.62),H(0,-.44,.94),H(0,-.08,1.22),H(0,.42,1.26)],.11,0,8,18,.6),ed,'head')
        for s in(-1,1):
            P_=[H(s*.56,-.02,.50),H(s*1.18,.16,.92),H(s*1.92,.0,.98),H(s*2.22,-.62,.92),H(s*1.98,-1.22,1.22),H(s*1.55,-1.42,1.86)]; add(M,horn(P_,.42,.10,14,38,.62),bone,'head'); [M.tube([V(P_[1]).lerp(V(P_[2]),k)+V((sin(q+.6)*.10,cos(q)*.37*(1-.22*k),sin(q)*.37*(1-.22*k))) for q in[j*pi/8 for j in range(17)]],.034,m[6],'head',n=5) for k in(-.30,.12,.52)]
            plate(M,H(s*.64,-.20,-.20),(.27,.62,.70),((-1.4,.45) if s<0 else (-.45,1.4)),(-1.2,1.0),a,'head',ed,9,9); add(M,horn([H(s*.70,-.50,.02),H(s*.62,-.80,-.42),H(s*.40,-.92,-.80)],.13,0,7,11,.7),a2,'head'); add(M,horn([H(s*.62,-.66,.36),H(s*.42,-.78,.33),H(s*.16,-.74,.27)],.075,0,6,9,.8),a,'head')
            add(M,horn([H(s*.27,-.60,-.42),H(s*.32,-.76,-.38),H(s*.31,-.78,-.16)],.062,0,7,9,.8),tu,'head'); runes(M,[H(s*.42,-.618,-.06),H(s*.36,-.622,-.20),H(s*.46,-.618,-.32),H(s*.40,-.616,-.48)],m[6],'head',.024)
        M.tube([H(-.10,-.622,.14),H(-.24,-.626,-.06),H(-.30,-.622,-.28)],[.022,.026,.006],mat('rz_scar',(.55,.22,.18),.7),'head',n=5); nose(M,sk,.065)
        for i in range(16): q=i*2.4; w=.10+.05*r.random(); L=2.6+.8*r.random(); add(M,horn([H(.10*cos(q),.30+.08*sin(q),1.02),H(.16*cos(q),.86,1.34+.08*sin(q)),H(.30*cos(q),1.30,.60),H(.46*cos(q),1.50+.1*sin(q),-.7),H(.56*cos(q),1.62+.2*sin(q),-L)],.15,0,7,20,.55),(hr,h2,hr)[i%3],lambda p:(lambda k:{'head':1-k,'torso':k})(min(1,max(0,(4.3-p.z)/1.6)))); 
        M.tube([H(cos(q)*.24,.52+.02,1.12+sin(q)*.24) for q in[j*pi/8 for j in range(17)]],.085,ed,'head',n=7)
    o=cast4.make('Razeth',skin=(.21,.052,.045),top=(.016,.011,.012),pants=(.016,.011,.012),shoe=(.02,.015,.016),hair=None,haircol=(.10,.008,.008),eye=(1,.20,.02),brow=(.012,.006,.006),extra=lambda M:(x(M),lit9(M,'rz_eyelit',(1,.17,.015),2.4)),bulk=1.34,tails=True); rest(o.children[0]); return o
# ================================================================ the sword. grip at the origin, point up +Z, edge on +X
def cleaver(name,L,W_,jag,hot):   # a slab of black glass split by the fire inside it
    def fn():
        p,(x,y,z)=_pos(True); n=_noise(p,.9,5,.7); d=_voro(_v(x*1.0+n*.7,y*.3,z*.62+n*.8),1.25,'DISTANCE_TO_EDGE'); d2_=_voro(_v(x*1.1+n,y*.3,z*.9+n*.6),3.1,'DISTANCE_TO_EDGE'); h=_val('hot',hot); w=_noise(_v(x*.8,z*.7-_val('t')*1.6,_val('t')*.4),1.2,3); k=((1-d.step(.0,.075))+(1-d2_.step(.0,.030))*.55)*(.45+h*.55)*(.55+w); k=(k+(h-1).op('MAXIMUM',0.)*(w-.25)*.55).op('MINIMUM',1.); c=_mixc(n.step(.3,.7),_rgb('a',(.012,.008,.010)),_rgb('b',(.065,.042,.046))); return _mixc(k,c,_mixc(k.step(.45,.95),_rgb('g1',(1,.050,.006)),_rgb('g2',(1,.46,.10)))),n*.3-k*.5,k*(1.6+2.0*h)
    M=C.Mesh(); g=nodesmat(name+'_glass',fn,.16,.5); ed=mat('rz_edge',(.36,.27,.27),.22,metal=.96); br=mat('rz_bronze',(.30,.085,.045),.32,metal=.95); dk=mat('rz_grip',(.05,.012,.012),.65); ru=vein(name+'_fire',(1,.12,.015),3.6); r=random.Random(7); s0=W_/.95
    M.tube([(0,0,-2.3),(0,0,1.0)],.19*s0,dk,'x',n=8); M.tube([(cos(q*3)*.21*s0,sin(q*3)*.21*s0,-2.2+.32*q) for q in[i*.25 for i in range(40)]],.045,ed,'x',n=5); M.box((0,0,-2.55),(.62*s0,.42*s0,.5),br,'x',.1); [add(M,horn([(s*.25,0,-2.6),(s*.55,0,-2.9),(s*.42,0,-3.5)],.17,0,6,8),ed,'x') for s in(-1,1)]; M.ball((0,-.2*s0,-2.55),.16*s0,ru,'x'); M.ball((0,.2*s0,-2.55),.16*s0,ru,'x')
    M.box((0,0,1.25),(1.9*s0,.62*s0,.66),br,'x',.14); [add(M,horn([(s*.9*s0,0,1.2),(s*1.75*s0,0,1.0),(s*(2.35 if s>0 else 2.0)*s0,0,(2.3 if s>0 else .1))],.34*s0,.04,8,14,.75),ed,'x') for s in(-1,1)]; [M.ball((0,q*.34*s0,1.25),.27*s0,ru,'x',(1.2,.6,1)) for q in(-1,1)]
    n=30; P=[]   # spine on the left, edge on the right; a hook near the point, bites taken out by other swords
    for i in range(n):
        u=i/(n-1); z=1.6+(L-1.6)*u; xl=-.62*W_*(1-.12*u); xr=W_*(.80+.32*u**1.5)*(1+.05*sin(u*19))+jag*(.34 if i%5==3 else -.10*(i%5==4))*(u>.12)
        if u>.80: k=(u-.80)/.20; xl=lerp_(xl,W_*1.18,k**1.35); xr=lerp_(xr,W_*1.30,k)
        P.append((z,xl,max(xr,xl+.02)))
    vs=[]
    for i,(z,l,q) in enumerate(P): w=q-l; t_=.20*W_/.95*(1-.45*i/(n-1))*min(1,w/.6); vs+=[(l,-t_*.5,z),(l+w*.28,-t_,z),(l+w*.70,-t_*.9,z),(q-w*.02,0,z),(l+w*.70,t_*.9,z),(l+w*.28,t_,z),(l,t_*.5,z)]
    f=lambda js:[[7*i+j,7*i+(j+1)%7,7*i+7+(j+1)%7,7*i+7+j] for i in range(n-1) for j in js]; M.add(vs,f((0,1,4,5,6)),g,'x'); M.add(vs,f((2,3)),ed if not jag else ru,'x'); M.add(vs,[list(range(6,-1,-1)),[7*(n-1)+j for j in range(7)]],g,'x')
    [add(M,horn([(-.60*W_,0,2.0+(L-4)*k),(-1.05*W_,0,2.7+(L-4)*k),(-.98*W_,0,3.7+(L-4)*k+jag)],.24*s0,0,6,10,.8),ed if not jag else g,'x') for k in((.06,.30,.54) if not jag else (.02,.16,.30,.44,.58,.72))]
    if jag: [add(M,horn([(W_*.9,0,3+(L-5)*k),(W_*1.7,0,3.5+(L-5)*k),(W_*1.95,0,4.9+(L-5)*k)],.30,0,6,11,.75),ru,'x') for k in(.10,.32,.55,.78)]
    o=fxo(M,name,True); o.rotation_mode='XYZ'; return o,o.data.materials[[q.name for q in o.data.materials].index(name+'_glass')]
def lerp_(a,b,k): return a+(b-a)*k
# ================================================================ wings of smoke and fire: a skin between long bones, eaten from below
class DWings:
    def __init__(s,name):
        def fn():
            x,y,z=_attr('uv'); t=_val('t'); w=_noise(_v(x*5.2+z*7,y*2.6-t*1.5,t*.25+z*3),1.3,5,1.0); w2=_noise(_v(x*13+z*3,y*4.5-t*3.4,t*.3),1.5,3,.6); rib=(1-((x*6).op('FRACT')-.5).abs()*2).op('POWER',7.)*0+(1-(((x*6+.5).op('FRACT')-.5).abs()*9).op('MINIMUM',1.)); k=1.04-y*1.02+(w-.5)*1.25+(w2-.5)*.45*y+(_val('k',1.)-1)*1.5; e=k.step(.56,.14); c=_mixc(e,_rgb('smoke',(.030,.006,.009)),_rgb('col',(1,.040,.006))); c=_mixc((rib*(1-y*.6)*.95+e*w2.step(.45,.7)).op('MINIMUM',1.),c,_rgb('core',(1,.20,.025))); c=_mixc(((w2-.42).step(.0,.2)*(1-e)*.45),c,_rgb('mid',(.34,.012,.010))); return (k.step(.0,.05)*_val('al',1.)).op('MINIMUM',1.),c,(e*1.9+rib*(1-y)*1.7+.55)*_val('e',1.5)
        s.m=energy(name,fn); s.m.surface_render_method='DITHERED'; nu,nv=37,15; s.nu,s.nv=nu,nv; u,v,f=grid(nu,nv); s.u,s.v=u,v; M=C.Mesh(); [M.add([(0,0,0)]*len(u),f,s.m,'x',True) for _ in(0,1)]; s.o=fxo(M,name); attr(s.o,'uv',np.concatenate([np.stack([u,v,0*u+q],1) for q in(0.,1.)])); s.tips=np.zeros((2,nu,3))
    def set(s,t,p,yaw,sc=1.,k=1.,sp=1.,flap=0.,al=1.):   # p: between the shoulder blades. sp: how far open
        u,v=s.u,s.v; out=[]
        for q,sd in enumerate((-1,1)):
            a=u; X_=(1.0+15.5*a**.86)*(.30+.70*sp); Z_=9.5*np.sin(np.minimum(1.,a*1.9)*pi/2)*(1-.62*np.maximum(0,a-.42)/.58)*(.55+.45*sp)+flap*7*a**1.4+.5*np.sin(t*2.1+a*4+q)*a; Y_=1.2+2.6*a+1.2*np.sin(t*1.7+a*3)*a
            sc_=np.abs(np.sin(pi*(a*6)))**.7; L=(9.5*(1-.55*a)+2.2)*(.72+.28*(1-sc_))*(1+.06*np.sin(t*3.1+a*9)); dx=(.10+.75*(a-.35))*v*L*.62; P=np.stack([sd*(X_+dx),Y_+.9*np.sin(v*2.4+t*2.2+a*5)*v,Z_-v*L*(1.0-.30*np.maximum(0,a-.35))],1)*sc; c_,s_=cos(yaw),sin(yaw); P=np.stack([P[:,0]*c_-P[:,1]*s_,P[:,0]*s_+P[:,1]*c_,P[:,2]],1)+np.array(p,float); out.append(P); s.tips[q]=P.reshape(s.nv,s.nu,3)[-4]
        s.o.data.vertices.foreach_set('co',np.concatenate(out).ravel().astype(np.float32)); s.o.data.update(); s.o.hide_render=k<=.02; setm(s.m,t=t,k=k,al=al); return s.tips
def phantom():   # what his shadow would look like if it stood up: head, horns, shoulders and two reaching arms, forty high. origin between its elbows
    B_=C.Mesh(); st=None; T=lambda p,r,n=11:B_.tube(p,r,st,'x',n=n); B_.ball((0,0,12),6.2,st,'x',(1.25,.8,1.0)); B_.ball((0,.2,17.6),5.4,st,'x',(1.55,.8,.62)); T([(0,-.2,19),(0,-.8,23)],[2.6,2.0]); B_.ball((0,-1.2,25.2),2.9,st,'x',(.86,1.,1.12)); B_.ball((0,-2.2,23.4),1.7,st,'x',(.9,1,.9)); T([(0,0,12),(0,.6,5),(0,1,-3)],[5.5,4.2,2.0])
    for s in(-1,1): B_.ball((s*8.4,0,19),3.4,st,'x',(1.1,1,.9)); T([(s*8.4,0,18.6),(s*13.0,-1.5,13.2),(s*11.6,-6.5,17.0)],[2.6,2.1,1.4]); B_.ball((s*11.5,-7.2,17.6),1.8,st,'x'); [T([(s*(10.6+.9*i),-7.6,18.4),(s*(10.3+1.1*i),-9.0,20.0),(s*(10.6+.9*i),-10.2,19.4)],[.55,.42,.06],7) for i in range(4)]
    v,f,_=melt(B_,.62,4,.55)
    def fn():
        x,y,z=_attr('rest'); t=_val('t'); w=_noise(_v(x*.13,y*.13,z*.15-t*.55),1.5,5,1.1); w2=_noise(_v(x*.32,y*.3,z*.30-t*1.5),1.4,3,.6); fc=_facing(.40); k=fc*.95+(w-.5)*1.15-.10+(_val('k',1.)-1)*1.2; lo=z.step(-2.,12.); c=_mixc(k.step(.42,.62),_rgb('smoke',(.030,.004,.007)),_rgb('col',(.95,.030,.006))); c=_mixc(k.step(.80,.98),c,_rgb('core',(1,.38,.07))); return (k.step(.02,.30)*.92+.30*w2)*lo*_val('al',1.),c,(k.step(.4,.95)*1.7+.42)*_val('e',1.35)
    m=energy('phantom',fn); m.surface_render_method='DITHERED'; M=C.Mesh(); M.add(v.tolist(),f,m,'x',True)
    for s in(-1,1): add(M,horn([(s*1.9,-.8,27.0),(s*5.0,-.2,28.8),(s*8.0,-1.4,28.8),(s*8.8,-4.2,29.6),(s*7.2,-6.2,33.0)],1.35,.08,11,26,.65),m,'x')
    ey=vein('phantom_eye',(1,.34,.05),7.); [M.add([V(q) for q in((s*.55,-3.95,25.6),(s*2.25,-3.35,26.35),(s*2.05,-3.55,25.55),(s*.95,-3.98,25.15))],[[0,1,2,3]],ey,'x') for s in(-1,1)]
    o=rest(fxo(M,'Phantom')); o.rotation_mode='XYZ'; return o,m
