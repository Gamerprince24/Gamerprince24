"""The people of the fourth film. Kael is the permanent hero (cast2.hero), given eyes that can light up; his mother, his father, the champion, the four gods and the village are new.
People are blocks; armour, hair, horns, cloth, crowns and the giant of light are not."""
import cast2, cast3
from cast2 import *
from cast2 import _limb,_shell
from cast3 import plate,sleeve,cuirass,add,gear,lerp,_sq
from beast3 import horn,plume,hide,blend,melt
import numpy as np
def eyelit(M,s0=1):   # a second pair of eyes with no pupils, asleep inside the skull until the 'lit' key brings them forward
    m=mat('eye_lit',(1,1,1),.4,emit=6); z0=HC.z-.02; h=.125
    for s in(-1,1):
        cx=s*.27; q=[(cx-.17,z0-h*.5),(cx-.09,z0-h),(cx+.09,z0-h),(cx+.17,z0-h*.5),(cx+.17,z0+h*.6),(cx+.1,z0+h),(cx-.1,z0+h),(cx-.17,z0+h*.6)]; r=M.flat([(cx+(x-cx)*1.03,z0+(z-z0)*1.03) for x,z in q],-HY-.0175,m,'head')
        M.key('lit',r,lambda p:tuple(p)); M.key('litwide',r,lambda p:(p.x,p.y,z0+(p.z-z0)*1.5))
        for i in r: M.v[i]=V((M.v[i].x,-.40,M.v[i].z))
def hero():
    mk=cast2.make
    cast2.make=lambda *a,extra=None,**k: mk(*a,extra=lambda M:(extra(M),eyelit(M)),**k)
    try: return cast2.hero()
    finally: cast2.make=mk
def locks(M,m,pts,r0,n=8,flat=.6,b='head'): M.tube(pts,[r0*q for q in np_ramp(len(pts))],m,b,n=n,flat=flat)
np_ramp=lambda n:[(.7+.3*min(1,i*1.5))*(1-(i/(n-1))**2.2)+.015 for i in range(n)]
def vein(name,col,e): return mat(name,col,.4,emit=e)
def zblend(name,a,b,z0,z1,e=0,sheen=0):   # colour runs with height on the body
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes.new; K=nt.links.new; I=nt.nodes['Principled BSDF'].inputs; tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); mr=N('ShaderNodeMapRange'); no=N('ShaderNodeTexNoise'); ad=N('ShaderNodeMath'); no.inputs['Scale'].default_value=2.2; ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=(z1-z0)*.5; mr.inputs[1].default_value=z0+(z1-z0)*.25; mr.inputs[2].default_value=z1+(z1-z0)*.25; mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*a,1); mx.inputs[7].default_value=(*b,1)
    K(tc.outputs['Object'],sp.inputs[0]); K(tc.outputs['Object'],no.inputs['Vector']); K(no.outputs[0],ad.inputs[0]); K(sp.outputs[2],ad.inputs[2]); K(ad.outputs[0],mr.inputs[0]); K(mr.outputs[0],mx.inputs[0]); K(mx.outputs[2],I['Base Color']); I['Roughness'].default_value=.5; I['Sheen Weight'].default_value=sheen
    if e: K(mx.outputs[2],I['Emission Color']); I['Emission Strength'].default_value=e
    return m
def mouthfwd(M,d):   # a mouth has to be seen through a beard
    q=set(M.keys['open'])
    for i in q: M.v[i].y-=d
    for k in M.keys.values():
        for i in q&set(k): k[i].y-=d
def tattoo(M,pts,m,b,w=.03): M.tube(pts,[w]*(len(pts)-1)+[w*.2],m,b,n=5)
# ---- home
def mother():
    def x(M):
        dr=mat('m_dress_top',(.24,.30,.22),.9); ap=mat('m_apron',(.80,.72,.58),.9); sh=mat('m_shawl',(.52,.16,.10),.9); hm=mat('Mother_hair',(.17,.075,.035),.55); gy=mat('m_grey',(.55,.52,.50),.55); sk=mat('Mother_skin',(.84,.60,.48),.5); th=mat('m_thread',(.92,.78,.42),.8)
        skirt(M,dr,1.95,1.42,mat('m_hem',(.15,.19,.14),.9)); M.box((0,-.56,2.75),(1.12,.08,1.15),ap,'torso',.04); sheet(M,((-.66,.66,-.80,2.2),(-.80,.80,-1.10,.62)),.05,ap,'torso',8); [M.box((x_,-1.0,.98),(.09,.05,.09),th,'torso',.01,rot=RY(.78)) for x_ in(-.5,-.25,0,.25,.5)]
        M.box((.34,-1.0,1.55),(.42,.05,.36),mat('m_patch',(.46,.34,.40),.9),'torso',.02,rot=RY(.1)); [M.box((.34+.21*cos(a),-1.03,1.55+.18*sin(a)),(.07,.02,.02),th,'torso',0,rot=RY(-a+1.57)) for a in[i*pi/5 for i in range(10)]]
        sheet(M,((-1.12,1.12,.58,4.04),(-.30,.30,.72,2.35)),.10,sh,'torso',9); [M.tube([(s*1.0,.1,4.02),(s*.92,-.42,3.9),(s*.52,-.70,3.35),(s*.10,-.74,2.92)],[.24,.27,.25,.09],sh,'torso',n=8,flat=.5) for s in(-1,1)]; [M.box((-.30+.1*i,.77,2.28-.02*abs(i-3)),(.05,.05,.22),sh,'torso',.01) for i in range(7)]; M.ball((0,-.80,2.98),.10,mat('m_clasp',(.70,.42,.16),.4,metal=.8),'torso')
        M.tube([(sin(q)*1.05,-cos(q)*.72,2.2) for q in[i*pi/14 for i in range(29)]],.07,ap,'torso',n=6); cuffs(M,mat('m_cuff',(.72,.64,.50),.9),2.92,1.0,.16); boots(M,leather(),.45)
        for S,s in sides: M.box((s*1.51,0,2.74),(1.05,1.05,.28),dr,'armL.'+S,.08); M.box((s*1.51,-.525,3.35),(.3,.03,.26),mat('m_patch',(1,1,1)),'armU.'+S,.01) if s<0 else None
        hairdo(M,hm,'bun'); [M.tube([_shell(a,.95,.12),_shell(a+.05*s,.45,.15),_shell(a+.22*s,-.05,.12),_shell(a+.30*s,-.55,.10)],[.10,.14,.12,.015],hm if k else gy,'head',n=6,flat=.5) for s in(-1,1) for k,a in enumerate((s*.42,s*.62,s*.84))]   # hair coming loose, one side gone grey
        kc=mat('m_kerchief',(.68,.55,.30),.85); M.tube([H(sin(q)*.72,-cos(q)*.70,.42) for q in[i*pi/14 for i in range(29)]],.12,kc,'head',n=8,flat=.6); [M.tube([H(s*.06,.74,.32),H(s*.30,.98,.05),H(s*.34,.95,-.35)],[.06,.13,.03],kc,'head',n=6,flat=.4) for s in(-1,1)]
        ears(M,sk); nose(M,sk,.075); blush(M,(.92,.44,.36)); cr=mat('m_line',(.64,.40,.32),.8); [M.box(H(s*.30,-.603,-.20),(.18,.010,.012),cr,'head',0,rot=RY(s*.12)) for s in(-1,1)]; M.flat([(x_*.10,HC.z-.33+.012*(1-x_*x_)) for x_ in(-1,-.5,0,.5,1)]+[(.05,HC.z-.352),(-.05,HC.z-.352)],-HY-.0035,mat('m_lip',(.70,.30,.28),.6),'head')
    return make('Mother',skin=(.84,.60,.48),top=(.24,.30,.22),pants=(.24,.18,.13),shoe=(.12,.07,.04),hair=None,haircol=(.17,.075,.035),eye=(.10,.30,.30),brow=(.14,.07,.035),extra=x,bulk=.92)
def father():   # the first one. The same hair, the same eyes, a red sash her hands made; no crown at all
    def x(M):
        w=mat('f_robe_top',(.86,.83,.76),.85,sheen=.3); w2=mat('f_inner_top',(.62,.58,.52),.9); g=mat('f_gold',(1,.70,.28),.3,metal=.8); sa=mat('hero_scarf',(.6,.012,.02),.8,sheen=.3); st=vein('f_star',(1,.80,.42),2.2); hm=mat('Father_hair',(.80,.80,.84),.5); r=random.Random(7)
        skirt(M,w,2.05,1.40,g); [M.box((s*.66,-.03,3.02),(.76,1.16,2.06),w,'torso',.09) for s in(-1,1)]; M.box((0,-.5,3.05),(.7,.1,1.9),w2,'torso',.03); [M.tube([(s*.34,-.66,4.0),(s*.22,-.67,3.2),(s*.02,-.68,2.35)],.045,g,'torso',n=6) for s in(-1,1)]
        for S,s in sides:
            tw=tailw(S); sheet(M,((s*.0,s*1.15,.60,4.02),(s*.05,s*1.72,1.30,.08)),.06,w,tw,14); M.tube([(s*1.15,.62,4.0),(s*1.45,.98,2.0),(s*1.72,1.32,.12)],.035,g,tw,n=6)
            pts=[(s*(.16+.92*r.random()),.70+.36*k/9,3.7-.36*k) for k in range(9)]; [M.ball((a,b+.12+.03*(3.8-c)*.5,c),r.uniform(.035,.07),st,tw) for a,b,c in pts]; [M.tube([(a[0],a[1]+.12,a[2]),(b[0],b[1]+.12,b[2])],.010,g,tw,n=4) for a,b in zip(pts,pts[1:])]   # constellations sewn into the cloak
            M.box((s*1.51,0,3.30),(1.10,1.10,1.36),w,_limb(3.0,'armU.'+S,'armL.'+S),.12,zcuts=6); sleeve(M,(s*1.51,0),(.66,.66),(2.95,2.36),w,'armL.'+S,-.10,g); M.cyl((s*1.51,0,2.18),.56,.10,g,'armL.'+S,n=20)
        M.tube([(sin(q)*1.12,-cos(q)*.76,2.2) for q in[i*pi/14 for i in range(29)]],.17,sa,'torso',n=8,flat=.7); sheet(M,((.30,.74,-.86,2.15),(.38,.92,-1.02,.50)),.05,sa,'torso',9); cross(M,(.62,-1.08,.86),.22,mat('silver',(.72,.7,.8),.28,metal=.6),'torso')
        [M.tube([H(x_,.60,-.1),H(x_*1.18,.84,-.8),H(x_*1.30,.90,-1.6),H(x_*1.22,.86,-2.15-.2*(i%2))],[.16,.19,.15,.02],hm,'head',n=8) for i,x_ in enumerate((-.60,-.40,-.20,0,.20,.40,.60))]; [M.tube([H(s*.66,-.30,.25),H(s*.82,-.36,-.35),H(s*.78,-.40,-1.05)],[.12,.13,.015],hm,'head',n=7) for s in(-1,1)]
        for v in M.v:   # the same hair as his son, parted so that his eyes can be read
            if abs(v.x)<.55 and v.y<-.62 and HC.z-.5<v.z<HC.z+.24: v.z=HC.z+.24+(v.z-HC.z-.24)*.22
        mouthfwd(M,.20)   # after the parting, which would carry his mouth up with the hair
        beard(M,hm,.40,.44,9); M.box(H(0,-.61,-.23),(.40,.09,.07),hm,'head',.03); nose(M,mat('Father_skin',(.82,.60,.48),.5),.085); cr=mat('crease',(.52,.30,.27),.8)
        for s in(-1,1): M.box(H(s*.29,-.603,-.215),(.24,.010,.014),cr,'head',0,rot=RY(s*.14)); [M.box(H(s*(.49+.02*k),-.603,-.03-.05*k),(.10,.010,.012),cr,'head',0,rot=RY(s*(.1+.35*k))) for k in range(2)]
        M.box(H(0,-.612,.40),(.05,.012,.05),st,'head',0,rot=RY(.785)); eyelit(M)
    return make('Father',skin=(.82,.60,.48),top=(.86,.83,.76),pants=(.62,.58,.52),shoe=(.62,.42,.30),hair='messy',haircol=(.80,.80,.84),eye=(.02,.34,.42),brow=(.50,.50,.54),extra=x,bulk=.98,tails=True)
# ---- the arena's champion: a furnace that learned to walk
def champion():
    def x(M):
        a=mat('c_iron',(.035,.030,.034),.42,metal=.8); b=mat('c_plate',(.15,.085,.055),.34,metal=.9); g=mat('c_brass',(.80,.38,.09),.30,metal=.95); hot=vein('c_hot',(1,.20,.02),2.2); bn=mat('c_horn',(.20,.13,.09),.4); sk=mat('Champion_skin',(.36,.17,.11),.5); r=random.Random(2)
        cuirass(M,a,b,g,hot); M.cyl((0,-.98,3.05),.30,.08,g,'torso',axis='Y',n=8); M.cyl((0,-1.03,3.05),.21,.05,hot,'torso',axis='Y',n=20); [M.box((0,-1.07,2.92+.09*i),(.44,.05,.035),a,'torso',.01) for i in range(4)]   # a furnace door for a heart
        [M.tube([(.34*sin(q),-.95,3.05+.34*cos(q)),(.50*sin(q+.1),-.90,3.05+.50*cos(q+.1)),(.72*sin(q),-.80,3.05+.60*cos(q))],[.035,.028,.004],hot,'torso',n=5) for q in[i*2*pi/9+.2 for i in range(9)]]
        M.box((0,.5,3.1),(1.9,.35,1.7),a,'torso',.12); [M.cyl((s*.5,.86,3.9),.20,1.1,g,'torso',n=14) for s in(-1,1)]; [M.cyl((s*.5,.86,4.47),.15,.06,hot,'torso',n=14) for s in(-1,1)]; belt(M,2.08,a,g,2.2); M.tube([(sin(q)*.80,-cos(q)*.62,4.02) for q in[i*pi/14 for i in range(29)]],.22,a,'torso',n=9)
        for i in range(7): q=-1.2+.4*i; plate(M,(sin(q)*.35,-cos(q)*.12,1.75),(.95,.72,.80),(q-.22,q+.22),(-1.1,.55),b if i%2 else a,'torso',g,6,8)
        for S,s in sides:
            x=s*1.66
            for i in range(4): plate(M,(x+s*.04,0,4.02-.27*i),(1.18-.05*i,1.08-.03*i,.62),(-pi,pi),(.05,1.45) if i==0 else (.08,.62),(b,a)[i%2],'armU.'+S,g if i%2==0 else None)
            add(M,horn([(x-s*.1,0,4.55),(x+s*.35,-.05,4.98),(x+s*.95,-.35,5.10),(x+s*1.20,-.75,4.75)],.30,.08,12,24,.7),bn,'armU.'+S); [M.ball((x+.62*sin(q),-.62*cos(q),4.12),.09,g,'armU.'+S) for q in[i*pi/5 for i in range(10)]]
            sleeve(M,(x,0),(.76,.76),(3.05,2.05),a,'armL.'+S,.10,g); plate(M,(x,-.10,2.55),(.86,.88,.62),(-1.3,1.3),(-.8,.8),b,'armL.'+S,g); [M.tube([(x-.34+.22*i,-.98,2.85),(x-.30+.22*i,-.99,2.55),(x-.36+.23*i,-.97,2.28)],.026,hot,'armL.'+S,n=5) for i in range(4)]; [add(M,horn([(x-.42+.28*i,-.62,2.12),(x-.42+.28*i,-.98,2.04),(x-.42+.28*i,-1.16,2.02)],.14,0,8,8),g,'armL.'+S) for i in range(4)]; M.box((x,0,2.0),(1.18,1.18,.30),a,'armL.'+S,.10)
            sleeve(M,(s*.52,0),(.62,.62),(1.12,.10),a,'legL.'+S,.08,g); plate(M,(s*.52,-.28,1.12),(.50,.50,.46),(-1.4,1.4),(-1.2,1.3),b,'legL.'+S,g); add(M,horn([(s*.52,-.72,1.16),(s*.52,-1.06,1.26),(s*.52,-1.16,1.5)],.13,0,8,8),bn,'legL.'+S); M.tube([(s*.44,-.68,.88),(s*.56,-.69,.62),(s*.46,-.70,.36)],.026,hot,'legL.'+S,n=5)
        # bull helm with the jaw left open
        plate(M,HC+V((0,.02,.10)),(.84,.84,.80),(-pi,pi),(.34,1.55),a,'head',g,36,8); [plate(M,HC+V((0,.02,.0)),(.86,.86,.90),(s*.80,s*3.12),(-.85,.42),b,'head',g,18,10) for s in(-1,1)]; M.tube([H(0,-.90,.30),H(0,-.86,.62),H(0,-.45,.96),H(0,.20,1.0),H(0,.70,.72)],[.05,.09,.11,.10,.04],g,'head',n=7); [add(M,plume(H(0,-.30+.12*i,.95-.02*(i-4)**2*.3),(0,.75,.75),(0,-.6,.6),.75,.14,.4),mat('c_crest',(.70,.08,.02),.6),'head') for i in range(10)]
        for s in(-1,1): add(M,horn([H(s*.66,-.05,.45),H(s*1.25,.05,.55),H(s*1.72,-.15,.95),H(s*1.62,-.55,1.55),H(s*1.38,-.72,1.85)],.27,.10,12,32,.62),bn,'head'); [M.cyl(H(s*(.90+.0*i),.0,.48),.27,.10,g,'head',axis='X',n=16) for i in range(1)]
        beard(M,mat('c_beard',(.045,.03,.03),.6),.46,.50,3); [M.box(H(s*.36,-.612,-.12),(.035,.014,.34),vein('c_hot',(1,.20,.02),2.2),'head',0,rot=RY(s*.18)) for s in(-1,1)]; nose(M,sk,.13); mouthfwd(M,0.17)
        M.tube([H(.10*cos(q),-.76,-.22+.10*sin(q)) for q in[i*pi/8 for i in range(17)]],.022,g,'head',n=5)
    return make('Champion',skin=(.36,.17,.11),top=(.05,.04,.045),pants=(.05,.04,.045),shoe=(.03,.025,.03),hair=None,haircol=(.03,.02,.02),eye=(1,.42,.05),brow=(.03,.02,.02),extra=x,bulk=1.28)
# ---- the four who took the sky
def war():
    def x(M):
        sk=mat('War_skin',(.52,.125,.065),.5); g=mat('w_gold',(.95,.50,.12),.28,metal=.95); ir=mat('w_iron',(.05,.035,.035),.4,metal=.8); fu=mat('w_fur',(.13,.065,.045),.95); hm=zblend('w_flame',(.62,.012,.004),(1,.50,.05),5.0,6.6,1.1); bd=zblend('w_beard',(1,.30,.02),(.60,.012,.004),3.2,4.3,.9); lt=mat('w_leather',(.17,.05,.03),.6); zp=vein('w_bolt',(1,.55,.08),2.2); bn=mat('w_bone',(.72,.60,.46),.5); r=random.Random(3)
        def fl(p,L,rr,b='head',m=hm): add(M,horn(p,rr,0,8,14,.75),m,b)
        [M.ball((s*.50,-.40,3.42),.60,sk,'torso',(1,.55,.72)) for s in(-1,1)]; [M.ball((s*.26,-.46,2.86-.30*j),.22,sk,'torso',(1.1,.5,.72)) for s in(-1,1) for j in range(3)]; [M.ball((s*.86,-.10,2.85),.42,sk,'torso',(.5,1,1.5)) for s in(-1,1)]
        for s in(-1,1): tattoo(M,[(s*.95,-.60,3.82),(s*.62,-.74,3.62),(s*.74,-.76,3.42),(s*.36,-.77,3.22),(s*.46,-.74,3.02),(s*.20,-.70,2.70)],zp,'torso',.032)   # lightning under the skin
        M.tube([(-1.0,-.62,3.95),(-.25,-.86,3.25),(.95,-.70,2.45)],.13,lt,'torso',n=7,flat=.4); [M.ball((-1.0+.24*i,-.80+.03*abs(i-3),3.88-.19*i),.10,bn,'torso',(1,.7,1.15)) for i in range(8)]   # trophies
        belt(M,2.12,lt,g,2.2); M.ball((0,-.74,2.10),.34,g,'torso',(1,.5,1)); [add(M,horn([(s*.20,-.86,2.22),(s*.48,-.95,2.42),(s*.52,-1.0,2.70)],.10,0,8,8),bn,'torso') for s in(-1,1)]
        for i in range(9): q=-1.6+.4*i; plate(M,(sin(q)*.35,-cos(q)*.12,1.62),(.92,.70,.95),(q-.17,q+.17),(-1.15,.55),lt if i%2 else ir,'torso',g if i%2==0 else None,6,8)
        for S,s in sides:
            x=s*1.625; sheet(M,((s*.0,s*1.30,.66,3.95),(s*.05,s*1.75,1.35,.55)),.10,mat('w_cape',(.33,.02,.015),.85),tailw(S),13); [M.ball((s*(.18+.17*i),.62+.03*i,4.02+.05*(i%2)),.25,fu,'torso') for i in range(7)]; [add(M,plume((s*(.55+.17*i),.45-.10*(i%3),4.12),(s*.5,.5,-.3),(0,0,1),.75,.20,.3),fu,'torso') for i in range(6)]
            M.ball((x,-.03,3.42),.72,sk,'armU.'+S,(.95,1,.88)); tattoo(M,[(x-.30,-.70,3.70),(x+.05,-.735,3.52),(x-.12,-.74,3.36),(x+.22,-.71,3.14)],zp,'armU.'+S,.034)
            for i in range(3): plate(M,(x+s*.08,0,3.95-.24*i),(1.10-.06*i,1.02-.04*i,.66),(-pi,pi),(.04,1.45) if i==0 else (.08,.60),(ir,g)[i%2],'armU.'+S,g if i%2==0 else None) if s>0 else None
            if s<0:   # the skull of something that lost
                M.ball((x,-.05,4.10),.86,bn,'armU.'+S,(1,1.0,.66)); M.ball((x,-.86,3.95),.46,bn,'armU.'+S,(1,1.1,.62)); [M.ball((x+q*.36,-.74,4.22),.19,ir,'armU.'+S) for q in(-1,1)]; [M.ball((x+q*.36,-.84,4.22),.08,zp,'armU.'+S) for q in(-1,1)]; [add(M,horn([(x-.36+.18*i,-1.12,3.80),(x-.36+.18*i,-1.24,3.62),(x-.36+.18*i,-1.18,3.42)],.075,0,7,7),bn,'armU.'+S) for i in range(5)]; [add(M,horn([(x+q*.55,.0,4.45),(x+q*.95,.1,4.85),(x+q*.85,-.2,5.35)],.20,.08,9,16),ir,'armU.'+S) for q in(-1,1)]
            sleeve(M,(x,0),(.72,.72),(2.92,2.22),ir,'armL.'+S,.10,g); [add(M,horn([(x+s*.60,-.2+.25*i,2.70-.06*i),(x+s*.95,-.2+.28*i,2.84-.06*i),(x+s*1.12,-.2+.3*i,3.06)],.13,0,8,8),g,'armL.'+S) for i in range(3)]; tattoo(M,[(x-.2,-.80,2.80),(x+.12,-.80,2.62),(x-.08,-.80,2.50),(x+.14,-.80,2.30)],zp,'armL.'+S,.03)
            sleeve(M,(s*.505,0),(.60,.60),(1.0,.12),ir,'legL.'+S,.09,g); M.ball((s*.505,-.60,1.02),.25,g,'legL.'+S,(1,.6,1)); [M.ball((s*.505+.46*sin(q),-.46*cos(q),1.10),.22,fu,'legL.'+S) for q in[i*pi/5 for i in range(10)]]
        for i in range(46):   # a mane that burns
            q=i*2.4; R=.66*math.sqrt((i+.5)/46); p=H(sin(q)*R,-cos(q)*R*.95+.10,.50+.12*(1-R)); d=V((sin(q)*R*1.3,-cos(q)*R*.3+.50,.75+.7*(1-R)+r.uniform(-.1,.3))); fl([p,p+d*.5+V((.10*sin(i*3),0,.05)),p+d+V((.18*sin(i*5),.20,.0)),p+d*1.2+V((.1*sin(i*5),.25,.20))],1,.17)
        for i in range(15): x_=-.56+1.12*i/14; k=1-.55*(x_/.56)**2; fl([H(x_,-.58,-.34+.25*abs(x_)),H(x_*1.05,-.80,-.66*k-.15),H(x_*.8+.05*sin(i*3),-.86,-1.0*k-.2),H(x_*.5+.1*sin(i*3),-.78,-1.35*k-.15)],1,.12,m=bd)
        for s in(-1,1): fl([H(s*.05,-.68,-.20),H(s*.30,-.80,-.26),H(s*.56,-.74,-.12),H(s*.72,-.66,.12)],1,.09); add(M,horn([H(s*.50,-.45,.50),H(s*.92,-.52,.72),H(s*1.10,-.62,1.15),H(s*.95,-.70,1.55)],.20,.10,10,20,.7),ir,'head')
        mouthfwd(M,0.27)
        M.tube([H(sin(q)*.70,-cos(q)*.69,.34) for q in[i*pi/14-.5*pi for i in range(15)]],.09,g,'head',n=8,flat=.6); M.ball(H(0,-.76,.38),.12,zp,'head'); nose(M,sk,.13); M.box(H(.30,-.612,.02),(.05,.016,.56),mat('w_scar',(.80,.34,.24),.7),'head',0,rot=RY(-.22)); ears(M,sk)
    return make('War',skin=(.52,.125,.065),top=(.52,.125,.065),pants=(.07,.035,.03),shoe=(.04,.03,.03),hair=None,haircol=(.55,.05,.01),eye=(1,.66,.10),brow=(.75,.12,.02),extra=x,sleeve=0,bulk=1.25,tails=True)
def starcloth(name,base,neb,e=1.0):   # night sky worn as a dress
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes.new; K=nt.links.new; I=nt.nodes['Principled BSDF'].inputs; tc=N('ShaderNodeTexCoord'); vo=N('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=6.5; no=N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=1.1; no.inputs['Detail'].default_value=4
    a=N('ShaderNodeMapRange'); a.inputs[1].default_value=.0; a.inputs[2].default_value=.13; a.inputs[3].default_value=1; a.inputs[4].default_value=0; b=N('ShaderNodeMapRange'); b.inputs[1].default_value=.50; b.inputs[2].default_value=.75; ad=N('ShaderNodeMix'); ad.data_type='RGBA'; ad.inputs[6].default_value=(*[q*.6 for q in neb],1); ad.inputs[7].default_value=(1,.92,1,1); mx=N('ShaderNodeMath'); mx.operation='MAXIMUM'
    K(tc.outputs['Object'],vo.inputs['Vector']); K(tc.outputs['Object'],no.inputs['Vector']); K(vo.outputs['Distance'],a.inputs[0]); K(no.outputs[0],b.inputs[0]); K(a.outputs[0],ad.inputs[0]); K(a.outputs[0],mx.inputs[0]); K(b.outputs[0],mx.inputs[1]); K(ad.outputs[2],I['Emission Color']); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=e; K(mx.outputs[0],mu.inputs[0]); K(mu.outputs[0],I['Emission Strength']); I['Base Color'].default_value=(*base,1); I['Roughness'].default_value=.45; I['Sheen Weight'].default_value=.5; return m
def destruction():
    def x(M):
        n_=starcloth('d_night',(.012,.006,.028),(.42,.06,.85),.95); k=mat('d_obsidian',(.018,.010,.030),.12,metal=.4); sv=mat('d_silver',(.62,.54,.78),.22,metal=.95); v=vein('d_violet',(.50,.08,1),2.0); sk=mat('Destruction_skin',(.60,.47,.70),.45); hm=zblend('d_hair',(.34,.04,.66),(.012,.006,.022),1.2,4.6,.30,.6); r=random.Random(5)
        [M.ball((s*.40,-.34,3.36),.44,n_,'torso',(1,.72,.80)) for s in(-1,1)]; M.box((0,0,2.98),(1.72,1.06,1.75),n_,'torso',.14); skirt(M,n_,2.12,1.45,v,14)
        for S,s in sides:
            tw=tailw(S); sheet(M,((s*.0,s*1.0,.58,2.4),(s*.1,s*1.9,2.1,.05)),.06,n_,tw,14); sheet(M,((s*.55,s*1.05,-.52,2.3),(s*.9,s*1.75,-.95,.05)),.05,n_,tw,12)
            [add(M,horn([(s*.82,.05,3.98-.1*i),(s*(1.20+.12*i),.12+.1*i,4.55-.25*i),(s*(1.75+.25*i),.25+.15*i,4.95-.45*i)],.17-.02*i,0,9,16,.8),k,'torso') for i in range(3)]; sleeve(M,(s*1.41,0),(.46,.46),(3.10,2.0),k,'armL.'+S,.16,sv); [add(M,horn([(s*1.41-.27+.18*i,-.36,2.06),(s*1.41-.28+.185*i,-.44,1.80),(s*1.41-.28+.185*i,-.40,1.55)],.075,0,7,8),k,'armL.'+S) for i in range(4)]; M.cyl((s*1.41,0,3.55),.60,.09,sv,'armU.'+S,n=24); M.cyl((s*1.41,0,3.40),.60,.04,v,'armU.'+S,n=24)
            [M.tube([(s*(.96-.13*i),-.60-.03*i,3.95-.05*i),(s*(.5-.07*i),-.86,3.62-.16*i),(0,-.92,3.42-.22*i)],.022,sv,'torso',n=5) for i in range(3)]
        M.ball((0,-.97,2.92),.15,v,'torso',(.7,.5,1.3)); M.tube([(sin(q)*.98,-cos(q)*.70,2.22) for q in[i*pi/14 for i in range(29)]],.07,sv,'torso',n=6); [M.tube([(sin(q)*1.0,-cos(q)*.72,2.18),(sin(q)*1.06,-cos(q)*.84,1.75)],[.035,.005],sv,'torso',n=5) for q in[-1+.2*i for i in range(11)]]
        vs=[_shell(2*pi*i/36,pi/2+((.50-1.15*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,.07) for j in range(9) for i in range(36)]; add(M,(vs,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),hm,'head')
        for i in range(30):   # a river of hair
            q=-1.75+3.5*i/29; X_=sin(q)*.72; Y_=cos(q)*.55+.12; L=3.6+.5*cos(q*2)+r.uniform(-.3,.3); w=tailw('L' if X_>0 else 'R'); p=[H(X_*.7,Y_*.5,.62),H(X_*1.05,Y_*1.1,.15),H(X_*1.25,Y_*1.35+.10,-.9),H(X_*1.5,Y_*1.5+.35,-2.1),H(X_*1.9+.15*sin(i),Y_*1.6+.75,-L)]
            add(M,horn(p,.17,0,7,16,.55),hm,lambda p_,w=w:({'head':1} if p_.z>4.2 else (lambda k_:{'head':k_,**{a:b*(1-k_) for a,b in w(p_).items()}})(max(0,(p_.z-3.2)/1.0))))
        [add(M,horn([H(-.10+.12*i,-.42,.72),H(.18+.13*i,-.82,.42),H(.34+.07*i,-.80,.02),H(.44+.05*i,-.70,-.55-.1*i)],.12,0,7,14,.6),hm,'head') for i in range(3)]; add(M,horn([H(-.2,-.45,.70),H(-.52,-.80,.40),H(-.70,-.62,-.10),H(-.74,-.50,-.75)],.12,0,7,14,.6),hm,'head')
        for a,b_,R in((.30,1.5,1.15),(1.75,2.75,1.15),(3.05,4.3,1.15),(4.55,5.9,1.15),(.9,2.3,1.38),(3.6,5.3,1.38)): M.tube([H(sin(lerp(a,b_,i/14))*R,.42,.35+cos(lerp(a,b_,i/14))*R) for i in range(15)],[.012+.05*sin(pi*i/14) for i in range(15)],sv if R<1.2 else v,'head',n=6)   # a halo she broke herself
        [add(M,horn([H(sin(q)*.62,-cos(q)*.50+.05,.56),H(sin(q)*.78,-cos(q)*.55+.05,.95),H(sin(q)*.80,-cos(q)*.45+.05,1.30+.40*cos(q))],.09,0,6,8,.8),k,'head') for q in[-1.4+.35*i for i in range(9)]]; M.box(H(0,-.66,.46),(.10,.06,.20),v,'head',.02,rot=RY(.785))
        for s in(-1,1): M.tube([H(s*.27+q*.17*s,-.617,.115+.02*(q>0)+.05*q*q) for q in(-1,-.3,.4,1.15)],[.012,.018,.016,.003],k,'head',n=5); M.flat([(s*.27+.20*q,HC.z-.02+.10*(1-q*q)+.10) for q in(-1,-.4,.2,1)]+[(s*.27+.20*q,HC.z+.09) for q in(1,0,-1)],-HY-.003,mat('d_shadow',(.30,.12,.46),.7),'head')
        M.flat([(x_*.10,HC.z-.325+.016*(1-abs(abs(x_)-.4)*2)) for x_ in(-1,-.4,0,.4,1)]+[(.05,HC.z-.362),(-.05,HC.z-.362)],-HY-.0035,mat('d_lip',(.24,.03,.34),.35),'head'); nose(M,sk,.055); M.tube([H(-.14,-.612,-.12),H(-.30,-.614,-.24),H(-.26,-.612,-.38),H(-.40,-.61,-.52)],[.014,.014,.012,.002],v,'head',n=4)
    return make('Destruction',skin=(.60,.47,.70),top=(.012,.006,.028),pants=(.012,.006,.028),shoe=(.02,.01,.03),hair=None,haircol=(.03,.01,.05),eye=(.75,.20,1),brow=(.05,.02,.08),extra=x,bulk=.80,sleeve=0,tails=True)
def timegod():
    def x(M):
        nv=mat('t_robe_top',(.020,.055,.17),.85,sheen=.4); nv2=mat('t_robe2_top',(.050,.12,.30),.85); g=mat('t_gold',(.86,.58,.24),.28,metal=.95); gl=vein('t_blue',(.08,.45,1),1.8); hm=mat('Time_hair',(.80,.84,.90),.55); sk=mat('Time_skin',(.44,.53,.62),.5); pr=mat('t_page',(.78,.76,.66),.8); r=random.Random(8)
        skirt(M,nv,2.14,1.72,g,20); skirt(M,nv2,1.25,1.42,g,20); [M.box((s*.74,-.02,3.02),(.62,1.18,2.1),nv,'torso',.09) for s in(-1,1)]; M.box((0,-.5,3.0),(.95,.12,1.95),nv2,'torso',.03); sheet(M,((-.34,.34,-.70,3.4),(-.44,.44,-1.42,.35)),.05,pr,'torso',12); [M.box((0,-.90-.045*i,2.85-.26*i),(.44,.05,.03),mat('t_ink',(.05,.08,.2),.8),'torso',0) for i in range(8)]
        for S,s in sides:
            x=s*1.51; tw=tailw(S); sheet(M,((s*.0,s*1.20,.62,4.0),(s*.05,s*2.0,1.5,.05)),.08,nv,tw,14); M.tube([(s*1.2,.64,4.0),(s*1.55,1.05,2.0),(s*2.0,1.52,.08)],.04,g,tw,n=6); gear(M,(x,0,4.10),.66,g,'armU.'+S,'Z',14,.12); gear(M,(x+s*.1,.1,4.26),.40,brass_(),'armU.'+S,'Z',10,.10); M.ball((x+s*.1,.1,4.36),.16,gl,'armU.'+S)
            sleeve(M,(x,0),(.70,.70),(3.05,2.02),nv,'armL.'+S,-.22,g); sheet(M,((x-.55,x+.55,.45,2.5),(x-.42,x+.42,.95,1.1)),.06,nv,'armL.'+S,6); M.tube([(x-.38,-.73,2.62),(x+.38,-.73,2.62)],.03,gl,'armL.'+S,n=5)
        M.tube([(sin(q)*1.10,-cos(q)*.80,2.2) for q in[i*pi/14 for i in range(29)]],.09,g,'torso',n=7); gear(M,(0,-.98,2.2),.26,g,'torso','Y',12); [M.tube([(s*.9,-.66,3.95),(s*.55,-.90,3.4),(0,-1.0,3.12)],.035,g,'torso',n=6) for s in(-1,1)]; M.cyl((0,-1.02,3.02),.24,.10,g,'torso',axis='Y',n=22); M.cyl((0,-1.08,3.02),.18,.04,gl,'torso',axis='Y',n=22)
        hood=[]; R_=lambda a,e,q:H(sin(a)*cos(e)*.98*q,-cos(a)*cos(e)*1.0*q+.12,sin(e)*1.10*q+.02); vs=[R_(lerp(.62,2*pi-.62,i/30),lerp(-.75,1.55,j/12),1+.05*sin(j*1.3+i*.5)) for j in range(13) for i in range(31)]; add(M,(vs,[[j*31+i,j*31+i+1,(j+1)*31+i+1,(j+1)*31+i] for j in range(12) for i in range(30)]),nv,'head'); M.tube([R_(.62,lerp(-.75,1.55,j/12),1.02) for j in range(13)]+[R_(2*pi-.62,lerp(1.55,-.75,j/12),1.02) for j in range(13)],.055,g,'head',n=6); add(M,horn([H(0,.25,1.02),H(0,.80,1.10),H(0,1.30,.55),H(0,1.35,.0)],.30,.03,10,18,.7),nv,'head')
        for i in range(17): x_=-.50+1.0*i/16; k=1-.5*(x_/.5)**2; M.tube([H(x_,-.58,-.36+.2*abs(x_)),H(x_*1.05,-.78,-.85*k),H(x_*.85+.05*sin(i*2),-.90,-1.55*k),H(x_*.4+.05*sin(i*2),-.95,-2.25*k)],[.09,.12,.09,.01],hm,'head',n=6)
        [M.tube([H(s*.04,-.68,-.22),H(s*.26,-.78,-.30),H(s*.46,-.80,-.75),H(s*.44,-.84,-1.35)],[.07,.08,.06,.01],hm,'head',n=6) for s in(-1,1)]; [M.tube([H(s*.10,-.64,.20),H(s*.30,-.72,.28),H(s*.55,-.70,.16),H(s*.66,-.66,-.10)],[.05,.07,.05,.01],hm,'head',n=6) for s in(-1,1)]
        M.tube([H(.27+.225*cos(q),-.665,-.02+.225*sin(q)) for q in[i*pi/14 for i in range(29)]],.034,g,'head',n=6); [M.box(H(.27+.20*sin(i*pi/6),-.668,-.02+.20*cos(i*pi/6)),(.02,.02,.05),g,'head',0,rot=RY(i*pi/6)) for i in range(12)]; M.box(H(.27,-.672,.05),(.018,.014,.15),gl,'head',0); M.box(H(.32,-.672,-.02),(.10,.014,.018),gl,'head',0); nose(M,sk,.11); [M.box(H(0,-.603,.34+.06*i),(.44-.07*i,.010,.013),mat('t_line',(.28,.34,.42),.8),'head',0) for i in range(3)]
        mouthfwd(M,0.24)
        # staff with an hourglass that never empties
        X_,Y_=-1.51,-.66; M.cyl((X_,Y_,2.6),.07,6.4,mat('t_staff',(.10,.07,.05),.5),'armL.R',n=10); [M.cyl((X_,Y_,z),.13,.12,g,'armL.R',n=12) for z in(.3,1.6,3.6,5.75)]; [M.cyl((X_,Y_,z),.42,.10,g,'armL.R',n=18) for z in(5.9,7.3)]; M.add(*(lambda P:(P,[[j*16+i,j*16+(i+1)%16,(j+1)*16+(i+1)%16,(j+1)*16+i] for j in range(10) for i in range(16)]))([(X_+cos(i*pi/8)*(.06+.30*abs(sin((j/10-.5)*pi))**.8),Y_+sin(i*pi/8)*(.06+.30*abs(sin((j/10-.5)*pi))**.8),5.96+1.28*j/10) for j in range(11) for i in range(16)]),mat('t_glass',(.10,.42,.85),.08,emit=.9),'armL.R',True); [M.cyl((X_+cos(q)*.38,Y_+sin(q)*.38,6.6),.035,1.4,g,'armL.R',n=6) for q in(0,1.57,3.14,4.71)]; M.ball((X_,Y_,7.6),.20,gl,'armL.R')
    return make('Time',skin=(.44,.53,.62),top=(.020,.055,.17),pants=(.02,.05,.14),shoe=(.02,.03,.06),hair=None,haircol=(.80,.84,.90),eye=(.10,.55,1),brow=(.80,.84,.90),extra=x,bulk=.98,tails=True)
brass_=lambda:mat('brass',(.86,.46,.16),.28,metal=.9)
def judgment():
    def x(M):
        a=mat('j_gold',(.95,.60,.16),.24,metal=.95); b=mat('j_gold2',(.62,.34,.07),.32,metal=.95); w=mat('j_ivory',(.86,.82,.74),.45); cl=mat('j_cape',(.80,.76,.68),.85,sheen=.3); g=vein('j_rune',(1,.55,.10),2.0); k=mat('j_black',(.020,.016,.018),.5); sk=mat('Judgment_skin',(.86,.64,.50),.5); hm=mat('Judgment_hair',(.030,.022,.022),.5); gy=mat('j_temple',(.55,.52,.50),.5); r=random.Random(4)
        cuirass(M,b,a,w,g); [add(M,plume((s*(.10+.16*i),-.84+.06*i,3.52-.05*i),(s*.9,0,.45-.1*i),(0,-1,0),.52+.05*i,.10,.2),w,'torso') for s in(-1,1) for i in range(5)]; M.ball((0,-1.0,3.42),.15,g,'torso'); belt(M,2.10,k,a,2.18); M.cyl((0,-.66,2.10),.26,.14,a,'torso',axis='Y',n=24); [M.box((0,-.75,2.10),(.30,.03,.03),k,'torso',0),M.box((0,-.75,2.10),(.03,.03,.32),k,'torso',0)]
        for i in range(9): q=-1.6+.4*i; plate(M,(sin(q)*.34,-cos(q)*.12,1.66),(.92,.70,1.0),(q-.20,q+.20),(-1.2,.55),a if i%2 else w,'torso',b,6,9)
        sheet(M,((-.34,.34,-.86,2.0),(-.42,.42,-1.05,.28)),.05,cl,'torso',9); M.box((0,-1.0,1.25),(.05,.03,1.0),g,'torso',0,rot=RX(-.10)); M.box((0,-.98,1.45),(.36,.03,.05),g,'torso',0,rot=RX(-.10))
        for S,s in sides:
            x=s*1.57; tw=tailw(S); sheet(M,((s*.0,s*1.30,.68,4.05),(s*.05,s*2.25,1.75,.03)),.09,cl,tw,15); M.tube([(s*1.30,.70,4.05),(s*1.70,1.15,2.0),(s*2.25,1.78,.06)],.06,a,tw,n=6); [M.box((s*(.25+.28*i),.92+.01*i,2.7-.28*i),(.13,.05,.13),a,tw,.01,rot=RY(.785)) for i in range(4)]
            for i in range(4): plate(M,(x+s*(.10-.02*i),0,4.02-.25*i),(1.16-.06*i,1.06-.04*i,.62),(-pi,pi),(.05,1.45) if i==0 else (.08,.60),(a,w)[i%2],'armU.'+S,b)
            [add(M,horn([(x-s*.05+s*.22*i,.10,4.48-.10*i),(x+s*(.25+.28*i),.14,5.15-.22*i),(x+s*(.48+.42*i),.18,5.95-.50*i)],.13,0,7,12,.7),a,'armU.'+S) for i in range(4)]   # wings of blades
            sleeve(M,(x,0),(.68,.68),(3.0,2.06),a,'armL.'+S,.12,w); plate(M,(x,-.06,2.62),(.80,.82,.60),(-1.2,1.2),(-.7,.8),w,'armL.'+S,b); M.tube([(x,-.89,2.98),(x+.12,-.90,2.72),(x-.10,-.90,2.56),(x,-.88,2.28)],.028,g,'armL.'+S,n=5); [add(M,horn([(x-.36+.24*i,-.50,2.06),(x-.36+.24*i,-.62,1.90),(x-.36+.24*i,-.56,1.72)],.12,0,8,7),b,'armL.'+S) for i in range(4)]
            for i in range(2): plate(M,(s*.52,0,1.95-.26*i),(.68,.68,.44),(-1.5,1.5),(-.9,.25),a,'legU.'+S,b)
            sleeve(M,(s*.505,0),(.60,.60),(1.05,.12),a,'legL.'+S,.08,w); plate(M,(s*.505,-.28,1.10),(.46,.40,.40),(-1.4,1.4),(-1.2,1.3),a,'legL.'+S,b); add(M,horn([(s*.505,-.60,1.12),(s*.505,-.84,1.22),(s*.505,-.94,1.5)],.12,0,8,8),b,'legL.'+S); M.tube([(s*.505,-.67,.86),(s*.505,-.68,.24)],.028,g,'legL.'+S,n=5); [plate(M,(s*.505,-.20-.18*i,.02),(.60-.07*i,.64-.02*i,.40-.06*i),(-1.6,1.6),(.05,1.4),a if i%2 else b,'legL.'+S) for i in range(3)]
        M.tube([(sin(q)*.78,-cos(q)*.60+.02,4.04-.06*cos(q)) for q in[i*pi/14 for i in range(29)]],.19,w,'torso',n=10); M.tube([(sin(q)*.84,-cos(q)*.66+.02,3.92-.06*cos(q)) for q in[i*pi/14 for i in range(29)]],.07,a,'torso',n=8)
        vs=[_shell(2*pi*i/36,pi/2+((.46-1.05*(1-cos(2*pi*i/36))/2)-pi/2)*j/8,.06) for j in range(9) for i in range(36)]; add(M,(vs,[[j*36+i,(j+1)*36+i,(j+1)*36+(i+1)%36,j*36+(i+1)%36] for j in range(8) for i in range(36)]),hm,'head')
        for i in range(15): x_=-.58+1.16*i/14; add(M,horn([H(x_*.8,-.58,.44),H(x_*1.05,-.40,.76),H(x_*1.10,.25,.82),H(x_*1.12,.72,.35),H(x_*1.10,.78,-.45),H(x_*1.15,.95,-.85)],.12,0,7,18,.4),hm,'head')
        for i in range(21): x_=-.56+1.12*i/20; M.tube([H(x_,-.57,-.30+.42*max(0,abs(x_)-.30)),H(x_*.98,-.71,-.52+.35*max(0,abs(x_)-.3)),H(x_*.74,-.72,-.76+.30*abs(x_))],[.07,.085,.012],hm if abs(x_)>.10 else gy,'head',n=6)
        [M.tube([H(s*.03,-.665,-.215),H(s*.20,-.70,-.24),H(s*.33,-.66,-.40)],[.045,.055,.02],hm,'head',n=6) for s in(-1,1)]; nose(M,sk,.10); ears(M,sk)
        mouthfwd(M,0.15)
        M.tube([H(sin(q)*.72,-cos(q)*.70,.46) for q in[i*pi/16 for i in range(33)]],.09,a,'head',n=8,flat=.7)   # crown of seven swords
        for i in range(7): q=-1.35+.45*i; h_=.95-.10*abs(i-3); p=H(sin(q)*.74,-cos(q)*.72,.50); M.box(p+V((0,0,h_*.55)),(.13,.035,h_),a,'head',.015,rot=RZ(q)); M.box(p+V((0,0,.12)),(.30,.06,.05),w,'head',.01,rot=RZ(q)); add(M,horn([p+V((0,0,h_)),p+V((0,0,h_+.20)),p+V((0,0,h_+.34))],.075,0,4,5,1),a,'head')
        M.ball(H(0,-.79,.48),.10,g,'head',(1,.6,1)); [M.box(H(s*.05,-.603,.20),(.012,.010,.10),mat('crease',(.52,.30,.27),.8),'head',0) for s in(-1,1)]
    return make('Judgment',skin=(.86,.64,.50),top=(.62,.34,.07),pants=(.30,.20,.10),shoe=(.4,.25,.08),hair=None,haircol=(.030,.022,.022),eye=(.85,.52,.10),brow=(.030,.022,.022),extra=x,bulk=1.12,tails=True)
# ---- the village
def _straw(M,z=.55,r=1.15,c=(.78,.60,.30)): m=mat('straw%.2f'%c[0],c,.9); add(M,([H(cos(2*pi*i/28)*q,sin(2*pi*i/28)*q,z+h) for q,h in((r,-.10),(r*.86,.02),(.62,.14),(.44,.46),(.10,.62)) for i in range(28)],[[j*28+i,j*28+(i+1)%28,(j+1)*28+(i+1)%28,(j+1)*28+i] for j in range(4) for i in range(28)]),m,'head'); M.tube([H(sin(q)*.64,-cos(q)*.64,z+.15) for q in[i*pi/12 for i in range(25)]],.06,mat('m_shawl',(.52,.16,.10),.9),'head',n=6)
def _poncho(M,c,c2): m=mat('pon%.2f'%c[0],c,.95); m2=mat('ponb%.2f'%c2[0],c2,.95); n=36; vs=[(sin(2*pi*i/n)*q,-cos(2*pi*i/n)*q*.62,z-.10*abs(sin(2*pi*i/n*2))*(k>2)) for k,(q,z) in enumerate(((.62,4.10),(1.10,3.95),(1.25,3.60),(1.42,3.10),(1.52,2.55))) for i in range(n)]; [M.add(vs[j*n:(j+2)*n],[[i,n+i,n+(i+1)%n,(i+1)%n] for i in range(n)],(m,m,m2,m)[j],'torso',True) for j in range(4)]; [M.box((sin(2*pi*i/18)*1.52,-cos(2*pi*i/18)*.95,2.45),(.05,.05,.24),m2,'torso',.01) for i in range(18)]
def farmer(M,h,sk): mouthfwd(M,.12); _poncho(M,(.50,.30,.16),(.80,.62,.30)); _straw(M); stache(M,h,0,.30); M.cyl((-1.51,-.62,2.9),.05,5.6,wood(),'armL.R',n=8); [M.tube([(-1.51+.22*i,-.62,5.6),(-1.51+.22*i,-.66,6.4)],[.045,.01],dark(),'armL.R',n=5) for i in(-1,0,1)]; M.box((-1.51,-.62,5.62),(.55,.07,.07),dark(),'armL.R',.01)
def carrier(M,h,sk): d=mat('v_blue',(.20,.32,.42),.9); skirt(M,d,1.8,1.45,linen()); M.box((0,-.54,2.85),(1.1,.08,1.2),linen(),'torso',.03); hairdo(M,h,'braids'); bk=mat('v_basket',(.52,.34,.15),.95); M.ball((0,-.92,2.55),.72,bk,'torso',(1.25,.8,.62)); M.tube([(.9*cos(q),-.92+.57*sin(q),2.80) for q in[i*pi/10 for i in range(21)]],.09,bk,'torso',n=6); [M.ball((.55*cos(i*2.4)*(i%3+1)/3,-.92+.35*sin(i*2.4)*(i%3+1)/3,2.95),.18,mat('v_apple%d'%(i%2),((.70,.08,.05),(.55,.62,.14))[i%2],.5),'torso') for i in range(9)]; blush(M)
def elder(M,h,sk): mouthfwd(M,.18); rb=mat('v_moss_top',(.22,.26,.16),.9); skirt(M,rb,2.0,1.4); [M.box((s*.6,-.02,3.0),(.9,1.12,2.06),rb,'torso',.08) for s in(-1,1)]; scarf(M,mat('v_ochre',(.70,.46,.14),.9),.19); beard(M,h,.9,.46,3); hairdo(M,h,'fringe'); M.tube([(-1.51,-.62,.1),(-1.46,-.62,2.0),(-1.56,-.62,4.2),(-1.3,-.62,5.0),(-1.6,-.62,5.3)],[.07,.08,.08,.09,.05],wood(),'armL.R',n=7); [M.box(H(s*.3,-.603,-.2),(.2,.01,.014),mat('m_line',(.64,.40,.32),.8),'head',0) for s in(-1,1)]
def smith(M,h,sk): mouthfwd(M,.18); M.box((0,-.56,2.5),(1.4,.10,2.3),leather(),'torso',.04); [M.ball((s*1.6,0,3.4),.62,sk,'armU.'+S,(.95,1,.9)) for S,s in sides]; cuffs(M,leather(),2.55,1.12,.42); hairdo(M,h,'short'); beard(M,h,.35,.48,5); M.cyl((-1.57,-.66,2.4),.07,2.2,wood(),'armL.R',n=8); M.box((-1.57,-.66,3.5),(.75,.42,.42),steel(),'armL.R',.05); belt(M)
def washer(M,h,sk): d=mat('v_rose_top',(.62,.34,.34),.9); skirt(M,d,1.75,1.5,linen()); scarf(M,mat('v_cream',(.86,.80,.66),.9),.17); hairdo(M,h,'long'); cuffs(M,linen(),3.0,1,.14); M.box((0,-.56,2.5),(1.2,.07,1.6),mat('v_cream',(1,1,1)),'torso',.03)
def hunter(M,h,sk): lt=leather(); c=mat('v_pine_top',(.10,.19,.12),.9); [M.box((s*.7,-.02,3.0),(.66,1.14,2.06),c,'torso',.07) for s in(-1,1)]; f=mat('w_fur',(.13,.065,.045),.95); [M.ball((sin(q)*.86,-cos(q)*.6,4.02),.23,f,'torso') for q in[i*pi/9 for i in range(18)]]; M.tube([(-.5+.12*sin(i*.52),.80,1.6+i*.3) for i in range(10)],.05,wood(),'torso',n=6); M.cyl((.45,.78,3.1),.22,1.7,lt,'torso',n=10); [M.cyl((.38+.07*i,.78,4.15),.02,.7,wood(),'torso',n=5) for i in range(4)]; hairdo(M,h,'swept'); belt(M); cuffs(M,lt,2.6,1,.45); boots(M,lt,.95)
def girl(M,h,sk): d=mat('v_sun_top',(.86,.60,.16),.9); skirt(M,d,1.35,1.5,linen()); hairdo(M,h,'bun'); [M.ball(H(s*.62,.15,.62),.30,h,'head') for s in(-1,1)]; [M.tube([H(s*.62,.15,.42),H(s*.80,.10,.40)],.10,red(),'head',n=6) for s in(-1,1)]; blush(M)
def boy(M,h,sk): hairdo(M,h,'curly'); [M.box((s*.45,-.53,3.5),(.16,.06,1.1),leather(),'torso',.02) for s in(-1,1)]; M.box((.2,-.53,2.4),(.34,.04,.30),mat('m_patch',(.46,.34,.40),.9),'torso',.01); [M.ball(H(s*.40,-.603,-.18-.05*i),.02,mat('freckle',(.55,.28,.16),.8),'head') for s in(-1,1) for i in range(2)]
FOLK=[('Farmer',farmer,(.62,.40,.27),(.55,.48,.38),(.26,.20,.14),(.12,.08,.05)),('Carrier',carrier,(.80,.56,.42),(.20,.32,.42),(.2,.2,.2),(.34,.14,.05)),('Elder',elder,(.74,.52,.40),(.22,.26,.16),(.2,.2,.16),(.74,.72,.70)),('Smith',smith,(.40,.22,.14),(.40,.22,.14),(.16,.12,.10),(.03,.025,.025)),('Washer',washer,(.86,.64,.52),(.62,.34,.34),(.3,.2,.2),(.60,.36,.12)),('Hunter',hunter,(.66,.42,.28),(.10,.19,.12),(.18,.13,.08),(.10,.05,.03)),('Girl',girl,(.82,.58,.44),(.86,.60,.16),(.4,.3,.2),(.14,.06,.03)),('Boy',boy,(.56,.34,.22),(.66,.60,.48),(.24,.18,.13),(.05,.03,.02))]
def folk(i):
    n,fn,sk,top,pt,hc=FOLK[i]
    return make(n,skin=sk,top=top,pants=pt,shoe=(.12,.07,.04),hair=None,haircol=hc,eye=((.14,.09,.05),(.10,.24,.12),(.12,.18,.28))[i%3],brow=tuple(q*.8 for q in hc),extra=lambda M:(fn(M,mat(n+'_hair',hc,.55),mat(n+'_skin',sk,.5)),ears(M,mat(n+'_skin',sk,.5)),nose(M,mat(n+'_skin',sk,.5))),sleeve=0 if n=='Smith' else 1,bulk=1.12 if n=='Smith' else 1)
# ---- what stands behind Kael when he remembers whose son he is: a giant made of light, not of blocks
def titan(m):
    M=Mesh(); H_=Mesh(); B=lambda c,r,sc=(1,1,1),Q=M:Q.ball(c,r,m,'x',sc); T=lambda p,r,Q=M:Q.tube(p,r,m,'x',n=14)
    B((0,.2,13.6),2.9,(1.22,.78,1.0)); B((0,.3,15.3),2.0,(1.75,.80,.55)); B((0,.1,10.4),2.0,(1.10,.80,1.1)); T([(0,.1,15.5),(0,-.2,17.0)],[1.0,.80])
    # the head has its own, finer clay: closed eyes, long nose, a beard like a waterfall
    B((0,-.35,18.7),1.28,(.86,.98,1.22),H_); B((0,-.55,17.75),.85,(.86,.95,.9),H_); [B((s*.52,-1.28,18.38),.36,(1.05,.8,.8),H_) for s in(-1,1)]; T([(0,-1.50,18.95),(0,-1.72,18.45),(0,-1.88,18.12)],[.13,.17,.24],H_); [B((s*.17,-1.70,18.10),.13,(1,1,.9),H_) for s in(-1,1)]
    [T([(s*.10,-1.60,19.00),(s*.50,-1.62,19.12),(s*.95,-1.22,18.92)],[.15,.20,.08],H_) for s in(-1,1)]; [T([(s*.24,-1.50,18.62),(s*.50,-1.58,18.54),(s*.80,-1.38,18.62)],[.05,.075,.04],H_) for s in(-1,1)]
    for s in(-1,1): T([(s*.05,-1.78,17.88),(s*.40,-1.70,17.72),(s*.72,-1.45,17.25)],[.14,.17,.04],H_)
    for i in range(15): a=-1.15+2.3*i/14; k=cos(a*1.1); T([(sin(a)*.88,-1.02*cos(a)-.50,17.75),(sin(a)*1.05,-1.35*cos(a)-.40,16.9),(sin(a)*.75+.12*sin(i*2.),-1.45*cos(a)-.35,16.1-.5*k),(sin(a)*.35+.15*sin(i*2.),-1.45*cos(a)-.3,15.4-1.3*k)],[.24,.27,.22,.03],H_)
    for i in range(24): a=.80+(2*pi-1.6)*i/23; T([(sin(a)*.5,-cos(a)*.6-.2,19.95),(sin(a)*1.22,-cos(a)*1.15-.1,19.2),(sin(a)*1.55,-cos(a)*1.25+.1,17.8),(sin(a)*1.75+.15*sin(i*2),-cos(a)*1.35+.4,16.2),(sin(a)*2.1+.3*sin(i*2),-cos(a)*1.4+.8,14.6)],[.34,.40,.36,.30,.04],H_)
    for s in(-1,1):
        B((s*3.6,.2,15.0),1.25,(1.1,1,1)); T([(s*3.6,.1,15.0),(s*5.2,-.4,12.6),(s*5.9,-1.6,10.6)],[1.15,.95,.70]); T([(s*5.9,-1.6,10.6),(s*5.6,-3.8,10.9),(s*5.0,-5.6,11.6)],[.78,.70,.50]); T([(s*5.8,-1.7,10.6),(s*5.9,-1.5,9.0),(s*5.8,-1.3,7.6)],[.85,.8,.15])
        B((s*4.9,-6.1,11.8),.68,(1.05,1.15,.45),H_); [T([(s*(4.42+.32*f),-6.5,11.85),(s*(4.25+.38*f),-7.3,12.0),(s*(4.30+.37*f),-7.9,12.35)],[.19,.17,.10],H_) for f in range(4)]; T([(s*5.5,-6.0,11.8),(s*5.95,-6.5,12.1),(s*5.95,-6.9,12.4)],[.21,.18,.11],H_)   # open hands
    [T([(sin(a)*1.9,.1-cos(a)*1.5,10.2),(sin(a)*2.7,.2-cos(a)*2.2,5.0),(sin(a)*4.4,.6-cos(a)*3.4,-.5)],[.85,.95,.85]) for a in[i*pi/8 for i in range(16)]]; [T([(s*3.2,-.9,15.6),(s*1.6,-2.2,13.6),(s*.3,-2.4,11.0),(s*.1,-2.3,7.0)],[.45,.5,.45,.2]) for s in(-1,1)]
    v,f,_=melt(M,.20,3,.5); v2,f2,_=melt(H_,.085,2,.5); n=len(v); v=np.concatenate([v,v2]); f=[list(q) for q in f]+[[i+n for i in q] for q in f2]; me=bpy.data.meshes.new('Titan'); me.from_pydata(v.tolist(),[],f); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(f)); o=bpy.data.objects.new('Titan',me); bpy.context.scene.collection.objects.link(o); return o,v
