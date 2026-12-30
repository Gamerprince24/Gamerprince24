"""New in Episode 3: the mantle of the First Angel, which dresses Aeron when he remembers his first step, and Malachor, angel of judgment, who stays in the dark. The boy himself, Azrael, Seraphiel and the soldier are untouched."""
from cast6 import *
from cast6 import _shell
import cast2,cast4,cast5
from stage import C
def mantle(M):   # the same boy, the same scarf and headphones; over his coat a longer one, black as a night with gold in it
    a=mat('m_night',(.016,.017,.030),.55,sheen=.35); b=mat('m_plate',(.035,.032,.050),.28,metal=.8); g=mat('m_gold',(1,.60,.17),.22,metal=.96); g2=mat('m_gold2',(.58,.34,.09),.32,metal=.95); ln=mat('m_lining',(.55,.36,.12),.6,sheen=.4); ru=vein('m_rune',(1,.60,.14),2.2); pl=mat('m_feather',(.020,.018,.028),.42,sheen=.4); r=random.Random(21)
    for S,s in sides:
        x=s*1.51; tw=tailw(S)
        for i in range(3): p=((s*(.02+.42*i),s*(.44+.42*i),.70+.02*i,3.98),(s*(.10+.62*i),s*(.52+.64*i),1.75+.12*i,.10+.16*((i*2)%3))); sheet(M,p,.07,a,tw,15); sheet(M,tuple((u+s*.01,v-s*.01,y-.075,z+.04*k) for k,(u,v,y,z) in enumerate(p)),.02,ln,tw,15); M.tube([V(((p[0][0]+p[0][1])/2+(p[1][0]+p[1][1]-p[0][0]-p[0][1])/2*q+0*s,p[0][2]+(p[1][2]-p[0][2])*q**1.2+.05,p[0][3]+(p[1][3]-p[0][3])*q)) for q in(.05,.35,.65,.97)],.022,g2,tw,n=5)
        for i in range(3): plate(M,(x+s*(.12-.02*i),.02,4.04-.24*i),(1.12-.06*i,1.04-.05*i,.60),(-pi,pi),(.02,1.45) if i==0 else (.06,.60),(b,g,b)[i],'armU.'+S,g)
        [add(M,plume((x-s*.35+s*.17*i,.30+.12*(i%3),4.50-.06*(i%4)),(s*(.45+.07*i),.75,.05-.06*(i%3)),(0,.2,1),r.uniform(.9,1.5),.17,.3),pl if i%3 else g2,'armU.'+S) for i in range(9)]
        [add(M,horn([(x+s*(.02+.24*i),.02,4.46-.10*i),(x+s*(.36+.34*i),.14,5.05-.20*i),(x+s*(.42+.50*i),.30,5.72-.50*i)],.13,.03,8,14,.75),g,'armU.'+S) for i in range(3)]
        M.ball((x+s*.10,-1.02,4.10),.13,ru,'armU.'+S,(1,.6,1)); [add(M,horn([(x+s*.10+cos(q)*.15,-1.0,4.10+sin(q)*.15),(x+s*.10+cos(q)*(.42 if j%2==0 else .28),-.98,4.10+sin(q)*(.42 if j%2==0 else .28))],.055,0,5,4,1),g,'armU.'+S) for j,q in enumerate([k*pi/4 for k in range(8)])]
        sleeve(M,(x,0),(.68,.68),(3.0,2.52),b,'armL.'+S,.12,g); add(M,horn([(x+s*.60,.10,2.80),(x+s*.95,.26,3.02),(x+s*1.10,.42,3.42)],.12,0,7,9),g,'armL.'+S)
        for i in range(2): plate(M,(s*.52,0,1.96-.26*i),(.68,.68,.44),(-1.5,1.5),(-.9,.25),b if i==0 else a,'legU.'+S,g)
        sleeve(M,(s*.505,0),(.59,.59),(1.02,.16),b,'legL.'+S,.08,g); M.tube([(s*.505,-.66,.88),(s*.60,-.68,.66),(s*.44,-.68,.48),(s*.505,-.66,.26)],.022,ru,'legL.'+S,n=5)
        M.tube([(s*.92,-.66,3.92),(s*.60,-.74,3.55),(s*.40,-.74,3.0),(s*.52,-.70,2.35)],.040,g,'torso',n=6); M.tube([(s*.80,-.70,3.75),(s*.92,-.70,3.40),(s*.70,-.72,3.15),(s*.86,-.70,2.75)],.022,ru,'torso',n=5)
        [add(M,horn([(s*(.52+.10*i),.42+.05*i,3.98),(s*(.86+.10*i),.62+.06*i,4.45-.05*i),(s*(.92+.12*i),.74+.08*i,4.95-.22*i)],.20-.03*i,0,7,12,.6),(b,g)[i%2],'torso') for i in range(2)]
    M.tube([(sin(q)*1.0,-cos(q)*.72+.04,4.00-.04*cos(q)) for q in[.75+i*(2*pi-1.5)/24 for i in range(25)]],.085,g,'torso',n=8)
    for k in range(5): q=-.9+.45*k; plate(M,(sin(q)*.30,-cos(q)*.10,1.70),(.98,.74,.90+.10*(k%2==0)),(q-.20,q+.20),(-1.1,.5),b if k%2 else a,'torso',g,6,9) if abs(k-2)>0 else None
    M.ball((0,-.80,2.12),.16,ru,'torso',(1,.6,1)); [add(M,horn([(cos(q)*.16,-.78,2.12+sin(q)*.16),(cos(q)*.40,-.74,2.12+sin(q)*.40)],.07,0,5,4,1),g,'torso') for q in[k*pi/3+pi/6 for k in range(6)]]
    hl=mat('m_halo',(1,.66,.22),.3,emit=2.2)   # the ring behind his head was broken when he fell; it never closed
    for a0,a1 in((.55,2.9),(3.25,5.35)): M.tube([H(sin(q)*1.18,.80,.25+cos(q)*1.18) for q in[a0+(a1-a0)*i/26 for i in range(27)]],[.02]+[.045]*25+[.02],hl,'head',n=6)
    [add(M,horn([H(sin(q)*1.24,.80,.25+cos(q)*1.24),H(sin(q)*(1.62 if i%2 else 1.44),.82,.25+cos(q)*(1.62 if i%2 else 1.44))],.055,0,5,4,1),hl,'head') for i,q in enumerate([.8+.42*j for j in range(11)]) if not 2.9<q<3.25]
def risen():   # the hero of every episode, dressed in it
    mk=cast2.make; cast2.make=lambda *a,extra=None,**k: mk(*a,extra=lambda M:(extra(M),mantle(M)),**k)
    try: return cast5.hero()
    finally: cast2.make=mk
def malachor():
    def x(M):
        a=mat('y_black',(.016,.015,.018),.26,metal=.85); a2=mat('y_dark',(.040,.034,.034),.42,metal=.75); g=mat('y_gold',(.95,.56,.15),.25,metal=.96); g2=mat('y_gold2',(.48,.27,.07),.36,metal=.95); ru=vein('y_rune',(1,.52,.08),2.4); cl=mat('y_cloth_top',(.011,.010,.013),.9,sheen=.25); vo=mat('y_void',(0,0,0),1.); r=random.Random(13)
        M.box((0,0,2.98),(2.30,1.18,2.0),a2,'torso',.06); cuirass(M,a,a2,g,ru); belt(M,2.10,a2,g,2.36)
        [M.tube([(s*(.16+.20*i),-.86+.03*i,3.78-.06*i),(s*(.30+.18*i),-.92+.03*i,3.42),(s*(.14+.20*i),-.90+.03*i,3.10),(s*(.26+.16*i),-.84,2.70)],.024,ru,'torso',n=5) for s in(-1,1) for i in range(4)]
        M.tube([(0,-1.0,3.84),(0,-1.04,3.0),(0,-.92,2.3)],.045,g,'torso',n=6); M.tube([(-.62,-.98,3.58),(.62,-.98,3.58)],.040,g,'torso',n=6)   # a pair of scales on the breastplate
        for s in(-1,1): [M.tube([(s*.58,-.98,3.56),(s*(.58+d),-.98,3.12)],.014,g,'torso',n=4) for d in(-.20,.20)]; M.tube([(s*.58+.24*cos(q),-.98,3.12+.13*sin(q)) for q in[pi+i*pi/10 for i in range(11)]],.036,g,'torso',n=6)
        for i in range(9): q=-1.6+.4*i; plate(M,(sin(q)*.42,-cos(q)*.16,1.60),(1.06,.84,1.10+.14*(i%2==0)),(q-.19,q+.19),(-1.2,.55),a if i%2 else a2,'torso',g,6,9)
        [sheet(M,((x0,x1,-.92,2.0),(x0-.08,x1+.08,-1.18,.12)),.05,cl,'torso',10) for x0,x1 in((-.46,.46),)]; M.tube([(0,-.99,1.9),(0,-1.10,1.1),(0,-1.20,.35)],.03,ru,'torso',n=5)
        for S,s in sides:
            X_=s*1.66; tw=tailw(S); [sheet(M,((s*(.0+.45*i),s*(.46+.45*i),.70,4.0),(s*(.06+.70*i),s*(.60+.76*i),1.75+.2*i,.02+.12*r.random())),.07,cl,tw,15) for i in range(3)]
            for i in range(5): plate(M,(X_+s*(.16-.02*i),0,4.08-.24*i),(1.40-.07*i,1.20-.05*i,.74),(-pi,pi),(.04,1.45) if i==0 else (.08,.60),(a,a2)[i%2],'armU.'+S,g if i%2==0 else g2)
            [add(M,horn([(X_+s*(.0+.24*i),.0+.08*i,4.62-.10*i),(X_+s*(.30+.34*i),.05+.1*i,5.7-.30*i),(X_+s*(.20+.52*i),.20+.1*i,7.0-.75*i)],.19,.04,8,15,.85),(a,g2,a)[i],'armU.'+S) for i in range(3)]; [M.tube([(X_+s*(.02+.2*j),-1.16+.05*j,4.45),(X_+s*(.14+.2*j),-1.20+.05*j,4.10),(X_+s*(.0+.2*j),-1.12,3.80)],.024,ru,'armU.'+S,n=5) for j in(0,1,2)]
            sleeve(M,(X_,0),(.72,.72),(3.05,2.05),a,'armL.'+S,.16,g); [M.tube([(X_+q,-.86,2.95),(X_+q+.10,-.88,2.68),(X_+q-.05,-.86,2.35)],.024,ru,'armL.'+S,n=5) for q in(-.2,.18)]; [M.tube([(X_+cos(q)*.80,sin(q)*.80,z) for q in[k*pi/10 for k in range(21)]],.07,g,'armL.'+S,n=6) for z in(2.30,2.62)]
            sleeve(M,(s*.505,0),(.62,.62),(1.05,.08),a,'legL.'+S,.10,g); plate(M,(s*.52,0,1.80),(.70,.70,.46),(-1.5,1.5),(-.9,.25),a,'legU.'+S,g)
        # a cowl deep enough to keep a face from everybody
        n=30; k=9; vs=[]
        for j in range(k):
            q=j/(k-1); yy=-1.16+2.05*q**.85; rr=(.98+.10*sin(q*pi))*(1-.55*max(0,q-.62)/.38); up=.30-.22*q
            for i in range(n+1): w=-2.25+4.5*i/n; vs.append(tuple(H(sin(w)*rr*1.02,yy+.16*(1-cos(w))*(1-q),up+cos(w)*rr*1.16-.22*(abs(w)>1.7)*(abs(w)-1.7))))
        add(M,(vs,[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(k-1) for i in range(n)]),cl,'head'); add(M,([tuple(V(v)*.985+V((0,0,.07))) for v in vs],[[j*(n+1)+i+1,j*(n+1)+i,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1] for j in range(k-1) for i in range(n)]),vo,'head')
        M.tube([V(v) for v in vs[:n+1]],.055,g,'head',n=6); [add(M,horn([H(s*.0+sin(q)*1.0,-1.0,.30+cos(q)*1.14),H(sin(q)*1.30,-.92,.40+cos(q)*1.62),H(sin(q)*1.36,-.60,.52+cos(q)*(2.25 if abs(q)<.1 else 1.95))],.10,0,6,10,.85),g,'head') for s in(1,) for q in(-1.0,-.5,0,.5,1.0)]
        M.tube([(sin(q)*1.02,-cos(q)*.80+.02,3.98-.08*cos(q)) for q in[i*pi/14 for i in range(29)]],.20,cl,'torso',n=9)
    return cast4.make('Malachor',skin=(.004,.0035,.004),top=(.012,.011,.013),pants=(.012,.011,.013),shoe=(.02,.018,.016),hair=None,haircol=(.004,.004,.004),eye=(.006,.004,.002),brow=(.004,.004,.004),extra=lambda M:(x(M),cast4.eyelit(M)),bulk=1.20,tails=True)
