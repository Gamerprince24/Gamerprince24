"""Seven places. village / room: poor, warm, alive. gate + heaven: the way up. hall: four thrones over the universe. arena, ruin: the same floor before and after. void: where he is kept."""
from stage import *
from stage import _v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing
from town import xf
from town3 import bx,lathe,leafcloud,islet,barrel,pot,gear,spire
from beast3 import horn,melt
from cast3 import add,plate
import cast4 as K
def nodesmat(name,fn,rough=.6,metal=0):   # fn() -> (colour, height or None, emission strength or None)
    m=bpy.data.materials.new(name); m.use_nodes=True; X.nt=n=m.node_tree; I=n.nodes['Principled BSDF'].inputs; c,h,e=fn(); X.link(c,I['Base Color']); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal
    if h is not None: b=n.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.5; b.inputs['Distance'].default_value=.3; X.link(h,b.inputs['Height']); n.links.new(b.outputs[0],I['Normal'])
    if e is not None: X.link(c,I['Emission Color']); X.link(e,I['Emission Strength'])
    return m
def _pos(obj=False): m=X.nt.nodes.new('ShaderNodeTexCoord' if obj else 'ShaderNodeNewGeometry'); o=m.outputs['Object' if obj else 'Position']; q=X.nt.nodes.new('ShaderNodeSeparateXYZ'); X.nt.links.new(o,q.inputs[0]); return X(o),[X(k) for k in q.outputs]
def _nz(): m=X.nt.nodes.new('ShaderNodeNewGeometry'); q=X.nt.nodes.new('ShaderNodeSeparateXYZ'); X.nt.links.new(m.outputs['Normal'],q.inputs[0]); return X(q.outputs[2])
def marble(name,a,b,v,scale=.35,rough=.28,metal=0,glowv=None):
    def fn(): p,_=_pos(); n=_noise(p,scale,6,1.8); w=1-(n-.5).abs().step(0,.035); c=_mixc(_noise(p,scale*2.3,3).step(.35,.65),_rgb('a',a),_rgb('b',b)); return _mixc(w*.85,c,_rgb('v',v)),None,None if glowv is None else w*glowv
    return nodesmat(name,fn,rough,metal)
def put(M,name,at,loc=(0,0,0),rz=0,sc=1,shadow=True): o=static(M,name); o.location=loc; o.rotation_euler=(0,0,rz); o.scale=(sc,)*3; o.visible_shadow=shadow; return place(at,o)
def again(o,at,loc,rz=0,sc=1,name=None): q=o.copy(); SC.collection.objects.link(q); q.location=loc; q.rotation_euler=(0,0,rz); q.scale=sc if hasattr(sc,'__len__') else (sc,)*3; return place(at,q)
gold=lambda:mat('gold',(1,.62,.12),.25,metal=.9); dgold=lambda:mat('old_gold',(.60,.34,.08),.38,metal=.9); iron=lambda:mat('iron',(.04,.04,.05),.4,metal=.6); oak=lambda:mat('oak_timber',(.23,.125,.06),.85); oak2=lambda:mat('oak2_timber',(.33,.20,.10),.85); wool=lambda i:mat('wool%d'%(i%6),((.58,.14,.09),(.70,.50,.18),(.22,.34,.40),(.74,.66,.52),(.30,.36,.20),(.48,.26,.36))[i%6],.95)
MV={}   # everything that has a life of its own
# ================================================================ the village
thatch=lambda:[mat('thatch%d'%i,c,.95) for i,c in enumerate(((.56,.41,.20),(.66,.50,.26),(.44,.31,.15),(.36,.30,.16)))]; plaster=lambda k:mat('plaster%d'%(k%3),((.74,.64,.50),(.66,.56,.44),(.70,.62,.55))[k%3],.95); fst=lambda i:mat('fstone%d'%(i%3),((.36,.34,.32),(.44,.41,.38),(.29,.28,.28))[i%3],.95)
winglow=mat('v_window',(1,.62,.26),.5,emit=1.2)
def cottage(M,k,w=8,d=7,h=4.4):   # crooked, patched, warm. door faces -Y
    r=random.Random(k*7+1); sag=lambda x:.35*(1-(2*x/w)**2)
    for i in range(int(w*2.2)+int(d*2.2)):   # dry stone foot
        for j in(0,1):
            on=i<int(w*2.2); u=(i+.5*j)/(w*2.2) if on else (i-int(w*2.2)+.5*j)/(d*2.2)
            for s in(-1,1): c=((u-.5)*w,s*d/2,.3+.5*j) if on else (s*w/2,(u-.5)*d,.3+.5*j); bx(M,c,(r.uniform(.42,.58),r.uniform(.42,.56),r.uniform(.42,.56)) if on else (r.uniform(.42,.56),r.uniform(.42,.58),r.uniform(.42,.56)),fst(r.randrange(3)),RZ(r.uniform(-.2,.2)),.14)
    bx(M,(0,0,1+h/2),(w-.3,d-.3,h),plaster(k),None,.05)
    for x in(-w/2,-w/6,w/6,w/2): [bx(M,(x,s*d/2,1+h/2),(.36,.34,h+.2),oak(),RY(r.uniform(-.03,.03)),.06) for s in(-1,1)]
    for y in(-d/6,d/6): [bx(M,(s*w/2,y,1+h/2),(.34,.36,h+.2),oak(),None,.06) for s in(-1,1)]
    for z in(1.1,1+h): [bx(M,(0,s*d/2,z),(w+.5,.40,.34),oak(),RY(r.uniform(-.012,.012)),.06) for s in(-1,1)]; [bx(M,(s*w/2,0,z),(.40,d+.5,.34),oak(),None,.06) for s in(-1,1)]
    [bx(M,(q*w/3,-d/2-.02,1+h/2),(.24,.26,h*1.05),oak(),RY(q*.55),.05) for q in(-1,)]
    # gable walls under the thatch, then the thatch itself, combed row by row
    H=h*.95; z0=1+h
    for s in(-1,1): M.add([(s*w/2-s*.1,-d/2,z0),(s*w/2-s*.1,d/2,z0),(s*w/2-s*.1,0,z0+H)],[[0,1,2]],plaster(k),'x'); bx(M,(s*w/2,0,z0+H*.45),(.3,.3,H*.9),oak(),None,.05)
    T=thatch(); L=w/2+.9; n=20; rows=9
    for s in(-1,1):
        M.add([(x,s*(d/2+1.0)*(1-q)+0,z0-.55+(H+.55)*q-sag(x)*q) for q in(0,.5,1) for x in[-L+2*L*i/8 for i in range(9)]],[[j*9+i,j*9+i+1,(j+1)*9+i+1,(j+1)*9+i] for j in(0,1) for i in range(8)],T[2],'x')
        for j in range(rows):
            for i in range(n*2):
                x=-L+2*L*(i+.5*(j%2)+r.uniform(-.2,.2))/(n*2); q=(j+.2)/rows; q2=max(-.12,q-.24); P=lambda q,o:V((x+r.uniform(-.04,.04),s*(d/2+1.0)*(1-q)+s*o*.7,z0-.55+(H+.55)*q-sag(x)*max(0,q)+o)); M.tube([P(q,.10),P((q+q2)/2,.26),P(q2,.12+r.uniform(-.05,.06))],[.12,.17,.07],T[r.choice((0,0,1,1,2,3))],'x',n=5)
    [M.tube([(x-.3,0,z0+H-sag(x)+.10),(x+.3,0,z0+H-sag(x+.1)+.10)],.26,T[i%2],'x',n=7) for i,x in enumerate([-L+.3+.5*i for i in range(int(2*L/.5))])]
    [M.tube([(x,-1.0,z0+H*.80-sag(x)+.15),(x,0,z0+H+.22-sag(x)),(x,1.0,z0+H*.80-sag(x)+.15)],.07,oak(),'x',n=5) for x in[-L+1+i*1.4 for i in range(int((2*L-2)/1.4)+1)]]
    # door, windows, chimney, step, lamp
    dx=-w/6*(1 if k%2 else -1)*0; bx(M,(dx,-d/2-.08,2.35),(1.9,.22,2.9),oak2(),None,.05); [bx(M,(dx-.7+.35*i,-d/2-.21,2.35),(.30,.05,2.8),oak2(),None,.02) for i in range(5)]; [bx(M,(dx,-d/2-.25,z),(1.7,.05,.14),iron(),None,.02) for z in(1.5,3.2)]; M.ball((dx+.6,-d/2-.3,2.3),.09,iron(),'x'); bx(M,(dx,-d/2-.16,3.95),(2.5,.34,.32),oak(),None,.06); bx(M,(dx,-d/2-.9,.42),(2.6,1.4,.4),fst(1),None,.12); bx(M,(dx,-d/2-1.8,.18),(3.0,1.0,.3),fst(0),None,.12)
    for x in(-w/3,w/3):
        bx(M,(x,-d/2-.03,3.1),(1.3,.12,1.4),winglow,None,.02); [bx(M,(x+q,-d/2-.12,3.1),(.10,.10,1.5),oak(),None,.02) for q in(-.65,0,.65)]; [bx(M,(x,-d/2-.12,3.1+q),(1.4,.10,.10),oak(),None,.02) for q in(-.7,0,.7)]; [bx(M,(x+s*1.12,-d/2-.12,3.1),(.62,.09,1.5),wool(k+2),RZ(s*.18),.03) for s in(-1,1)]; bx(M,(x,-d/2-.38,2.25),(1.7,.5,.34),oak2(),None,.05); [M.ball((x-.6+.24*i,-d/2-.42,2.52+.05*(i%2)),.17,mat('herb%d'%(i%3),((.24,.44,.14),(.70,.24,.16),(.86,.72,.24))[i%3],.8),'x') for i in range(6)]
    cx,cy=w/2-1.3,.6
    for j in range(9): [bx(M,(cx+q*.36,cy+e*.36,z0+H*.35+.5*j),(.68,.68,.46),fst(j+int(q)),RZ(r.uniform(-.1,.1)),.12) for q in(-1,1) for e in(-1,1)]
    MV.setdefault('chim',[]).append((cx,cy,z0+H*.35+4.6)); [bx(M,(-w/2-.55,-d/2+1+.42*i,.4+.42*(j)),(.7,.38,.38),oak2(),RX(.785),.12) for j in range(3) for i in range(7-j)]   # firewood
def stall(M,k,r):
    c=wool(k); [bx(M,(x,y,2.2),(.22,.22,4.4),oak(),RY(.02*x),.04) for x in(-2.4,2.4) for y in(-1.1,1.1)]; bx(M,(0,-.2,1.9),(5.2,2.0,.22),oak2(),None,.05); [bx(M,(0,-1.2,.6+.45*i),(5.0,.14,.38),oak2(),None,.04) for i in range(3)]
    n=10; [M.add([(x0,-1.9,3.9-.25*abs(sin(i*1.57))),(x0+.54,-1.9,3.9-.25*abs(sin(i*1.57+1.57))),(x0+.54,.0,4.9),(x0,.0,4.9)],[[0,1,2,3]],c if i%2 else wool(3),'x') for i,x0 in enumerate([-2.7+.54*i for i in range(n)])]; [M.add([(x0,1.5,4.3),(x0+.54,1.5,4.3),(x0+.54,.0,4.9),(x0,.0,4.9)],[[0,3,2,1]],c if i%2 else wool(3),'x') for i,x0 in enumerate([-2.7+.54*i for i in range(n)])]
    for b in range(4):
        x=-1.8+1.2*b; bx(M,(x,-.3,2.14),(1.0,1.2,.3),oak2(),RX(-.12),.04); m=mat('ware%d'%((b+k)%5),((.72,.10,.06),(.82,.52,.12),(.36,.52,.14),(.62,.36,.18),(.54,.20,.34))[(b+k)%5],.55); [M.ball((x-.3+.3*(i%3),-.7+.38*(i//3),2.38+.06*((i*7)%3)),.19,m,'x',(1,1,.9)) for i in range(9)]
def hen(c=0):   # sculpted, not stacked
    M=C.Mesh(); b=mat('hen%d'%c,((.62,.30,.12),(.86,.80,.70),(.14,.11,.10))[c],.8); M.ball((0,.05,.62),.40,b,'x',(.82,1.2,.9)); M.tube([(0,-.28,.80),(0,-.42,1.05),(0,-.46,1.22)],[.24,.17,.15],b,'x',n=9); M.ball((0,-.48,1.26),.17,b,'x'); [M.tube([(x*.10,.42,.75),(x*.2,.66,1.05),(x*.28,.74,1.30-.1*abs(x))],[.17,.12,.02],b,'x',n=6,flat=.4) for x in(-1,0,1)]; [M.ball((s*.32,.08,.66),.27,b,'x',(.35,1.15,.75)) for s in(-1,1)]; add(M,horn([(0,-.62,1.24),(0,-.76,1.20)],.06,0,6,4),mat('beak',(.92,.56,.12),.5),'x'); [M.ball((0,-.42-.09*i,1.45-.03*i),.075,mat('comb',(.80,.06,.05),.6),'x',(.5,1,1.2)) for i in range(3)]; [M.ball((s*.13,-.56,1.30),.03,iron(),'x') for s in(-1,1)]; [M.tube([(s*.14,0,.32),(s*.15,-.02,.03),(s*.15,-.18,.02)],.03,mat('beak',(1,1,1)),'x',n=5) for s in(-1,1)]; return M
def goat():
    M=C.Mesh(); b=mat('goat_top',(.80,.74,.66),.95); k=mat('goat_dark',(.24,.17,.13),.9); M.tube([(0,1.3,1.75),(0,.6,1.85),(0,-.4,1.8),(0,-1.1,1.95)],[.42,.62,.58,.42],b,'x',n=14); M.tube([(0,-1.0,2.0),(0,-1.45,2.55),(0,-1.65,2.85)],[.38,.27,.25],b,'x',n=11); M.tube([(0,-1.55,2.95),(0,-1.95,2.80),(0,-2.25,2.62)],[.27,.21,.12],b,'x',n=10)
    [add(M,horn([(s*.12,-1.5,3.1),(s*.22,-1.3,3.6),(s*.34,-.9,3.75),(s*.40,-.6,3.55)],.10,.1,8,14),k,'x') for s in(-1,1)]; [M.tube([(s*.22,-1.55,3.0),(s*.55,-1.5,2.9)],[.10,.03],b,'x',n=6,flat=.5) for s in(-1,1)]; [M.tube([(s*.32,y,1.5),(s*.34,y+.05,.8),(s*.34,y,.12)],[.20,.11,.09],b,'x',n=8) for s in(-1,1) for y in(-.85,1.05)]; [M.ball((s*.34,y-.03,.08),.12,k,'x',(1,1.2,.7)) for s in(-1,1) for y in(-.85,1.05)]; M.tube([(0,-2.1,2.50),(0,-2.12,2.15)],[.09,.01],k,'x',n=6); [M.ball((s*.21,-1.78,2.93),.05,iron(),'x') for s in(-1,1)]; M.tube([(0,1.6,1.95),(0,1.85,2.2)],[.12,.03],b,'x',n=6); return M
def hill(x,y): r=math.hypot(x,y-6); return .25*sin(x*.13+1)*cos(y*.11)+(max(0,r-34)*.16)**1.35+.12*sin(x*.7)*sin(y*.6)*(abs(x+1.2*sin(y*.12))>3.4)
def ground(M):
    def fn(): p,(x,y,z)=_pos(); n=_noise(p,.55,5,.6); w=((x+(y*.12).sin()*1.2).abs()+(n-.5)*3.2).step(2.4,4.4); c=_mixc(_noise(p,1.7,3),_rgb('d1',(.30,.20,.12)),_rgb('d2',(.46,.33,.20))); g=_mixc(_noise(p,.22,3).step(.3,.7),_rgb('g1',(.13,.21,.055)),_rgb('g2',(.30,.31,.10))); return _mixc(w,c,g),n*.7+_noise(p,4,2)*.3,None
    n=90; L=78; M.add([((i/n-.5)*2*L,(j/n-.5)*2*L+16,hill((i/n-.5)*2*L,(j/n-.5)*2*L+16)) for j in range(n+1) for i in range(n+1)],[[j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i] for j in range(n) for i in range(n)],nodesmat('v_ground',fn,.95),'x',True)
def mountains(M,r):
    def fn(): p,(x,y,z)=_pos(); n=_noise(p,.022,7,.4); s=((z+(n-.5)*70)*.012).step(.62,.86)*_nz().step(.22,.50); c=_mixc(_noise(p,.05,5),_rgb('r1',(.13,.15,.20)),_rgb('r2',(.30,.29,.30))); return _mixc(s,_mixc((z*.02).step(.25,.95),_rgb('f',(.10,.17,.10)),c),_rgb('s',(.86,.90,.98))),n,None
    m=nodesmat('v_mount',fn,.95); nu,nv=150,22
    for R0,H,sd in((130,62,1),(230,130,2),(370,205,3)):
        q=np.random.default_rng(sd); ph=q.uniform(0,6.28,9); vs=[]
        for j in range(nv):
            v=j/(nv-1)
            for i in range(nu):
                a=-1.9+3.8*i/(nu-1); rid=sum(abs(sin(a*f+ph[k]))*w for k,(f,w) in enumerate(((2.3,.42),(5.1,.27),(11.7,.15),(23.,.08)))); hh=H*(.35+rid)*(1-.35*math.exp(-(a/.16)**2)*(sd>1)); w=v**1.25; jag=(abs(sin(a*37+v*9+ph[5]))+abs(sin(a*71-v*15+ph[6])))*.07*H*(v*(1.15-v)); vs.append((sin(a)*(R0+w*R0*.35+jag*2),cos(a)*(R0+w*R0*.35+jag*2),hh*w+jag-4))
        M.add(vs,[[j*nu+i,j*nu+i+1,(j+1)*nu+i+1,(j+1)*nu+i] for j in range(nv-1) for i in range(nu-1)],m,'x',True)
def oaktree(M,r,s=1,autumn=0):
    bk=mat('bark',(.18,.1,.06),.9); a0=r.uniform(0,6); top=V((.5*s*cos(a0),.5*s*sin(a0),4.6*s)); M.tube([(0,0,-.3),(.3*s*cos(a0+2),.3*s*sin(a0+2),1.5*s),(.1*s,0,3.0*s),top],[.85*s,.50*s,.42*s,.30*s],bk,'x',n=9); [M.tube([(0,0,.35*s),(cos(a)*.8*s,sin(a)*.8*s,.08),(cos(a)*1.5*s,sin(a)*1.5*s,-.2)],[.3*s,.2*s,.05],bk,'x',n=6) for a in(a0,a0+2,a0+4.2)]
    cs=((.22,.40,.10),(.34,.48,.13),(.13,.28,.08)) if not autumn else ((.72,.46,.12),(.80,.58,.18),(.50,.36,.10))
    for i in range(6): a=a0+i*1.05; R=(1.9+.5*(i%2))*s; e=top+V((cos(a)*R,sin(a)*R,(1.2+.6*(i%3))*s)); M.tube([top-V((0,0,.8*s)),top.lerp(e,.55)+V((0,0,-.25*s)),e],[.25*s,.15*s,.05*s],bk,'x',n=6); leafcloud(M,e+V((0,0,.3*s)),r.uniform(1.4,1.8)*s,110,cs,'leafv%d'%autumn,r,.42*s)
    leafcloud(M,top+V((0,0,2.8*s)),2.0*s,150,cs,'leafv%d'%autumn,r,.42*s)
def village():
    r=random.Random(11); M=C.Mesh(); ground(M); put(M,'Ground','village')
    M=C.Mesh(); mountains(M,r); put(M,'Mountains','village',shadow=False)
    kinds=[]
    for k,(w,d,h) in enumerate(((8,7,4.4),(9.5,7,4.8),(7,6.5,4.0))): M=C.Mesh(); cottage(M,k,w,d,h); o=static(M,'Cottage%d'%k); o.location=(0,-900,0); kinds.append(o)
    MV['kael']=(9.2,3.0,-pi/2)
    for i,(k,x,y,a) in enumerate(((0,9.2,3,-pi/2),(1,-10.5,1,pi/2),(2,10.2,14,-pi/2-.15),(0,-10.2,13,pi/2+.1),(1,11,26,-pi/2+.1),(2,-10,24,pi/2-.1),(0,9.5,38,-pi/2-.2),(1,-10.5,37,pi/2+.2),(2,10.5,-9.5,-pi/2+.1),(0,-10.8,-11,pi/2),(1,20,20,-2.2),(2,-21,18,1.9),(0,0,50,0),(2,19,-2,-2.0),(0,-20.5,5,1.7),(1,21,34,-2.0),(0,-20,31,2.0))):
        q=again(kinds[k],'village',(x,y,hill(x,y)-.1),a); q['chim']=k
    for o in kinds: bpy.data.objects.remove(o)
    M=C.Mesh()   # everything small that people left lying about
    i0=0
    for k,x,y,a in((0,-5.8,18.5,pi/2),(1,5.9,20.5,-pi/2),(2,-5.6,-5.2,pi/2+.1)): i0=len(M.v); stall(M,k,r); xf(M,i0,(x,y,hill(x,y)),a)
    wx,wy=-5.0,8.2; [bx(M,(wx+cos(a)*1.35,wy+sin(a)*1.35,.35+.5*j),(.62,.85,.48),fst(i+j),RZ(a),.12) for j in range(3) for i,a in enumerate([k*2*pi/10+.3*j for k in range(10)])]; [bx(M,(wx+s*1.5,wy,2.4),(.26,.26,4.4),oak(),None,.05) for s in(-1,1)]; bx(M,(wx,wy,3.2),(3.2,.22,.22),oak2(),None,.05); T=thatch(); [M.tube([(wx-1.9+.19*i,wy,5.6),(wx-1.9+.19*i,wy+s*1.0,4.9),(wx-1.9+.19*i,wy+s*1.55,4.35)],[.12,.17,.06],T[i%4],'x',n=5) for i in range(21) for s in(-1,1)]; M.tube([(wx,wy,3.1),(wx,wy,1.9)],.04,T[1],'x',n=5); lathe(M,(wx,wy,1.35),[(0,0),(.30,0),(.38,.6),(.34,.6),(.28,.08)],oak2(),12); M.cyl((wx,wy,1.0),1.05,.05,mat('wellwater',(.05,.12,.14),.06),'x',n=20)
    for x,y in((4.7,8.0),(-4.6,-1.6),(5.2,-4.6),(-5.2,28)): barrel(M,(x,y,hill(x,y)),1.0); barrel(M,(x+1.2,y+.5,hill(x,y)),.8); pot(M,(x-.9,y-.9,hill(x,y)),r,.9)
    for sx,y0,y1 in((4.4,-22,-13),(-4.6,-24,-14),(4.6,44,58),(-4.8,43,58),(14.5,-8,-3)):   # fences leaning on each other
        n=int((y1-y0)/1.5); [bx(M,(sx+.3*sin(i*1.7),y0+1.5*i,1.0+hill(sx,y0+1.5*i)),(.22,.22,2.2),oak2(),RX(r.uniform(-.1,.1))@RY(r.uniform(-.1,.1)),.05) for i in range(n+1)]; [bx(M,(sx,(y0+y1)/2,z+hill(sx,(y0+y1)/2)),(.14,y1-y0,.18),oak2(),RX(r.uniform(-.01,.01)),.04) for z in(.8,1.6)]
    # cart with hay, cooking fire
    i0=len(M.v); bx(M,(0,0,1.5),(2.8,4.6,.2),oak2(),None,.05); [bx(M,(s*1.4,0,2.0),(.14,4.6,.9),oak2(),None,.04) for s in(-1,1)]; [(M.tube([(s*1.75,.6+cos(a)*1.25,1.25+sin(a)*1.25) for a in[i*pi/12 for i in range(25)]],.13,oak(),'x',n=6),[bx(M,(s*1.75,.6,1.25),(.10,.14,2.3),oak(),RX(a),.03) for a in(0,.785,1.57,2.356)]) for s in(-1,1)]; [M.tube([(s*.8,-2.2,1.5),(s*.8,-5.0,1.0)],.10,oak2(),'x',n=6) for s in(-1,1)]; M.ball((0,.2,2.5),1.5,T[0],'x',(1,1.35,.75)); [M.tube([(p:=V((r.uniform(-1.4,1.4),r.uniform(-1.8,2.2),r.uniform(2.4,3.5)))),p+V((r.uniform(-.7,.7),r.uniform(-.7,.7),r.uniform(-.3,.5)))],.035,T[i%4],'x',n=4) for i in range(160)]; xf(M,i0,(5.4,31.5,hill(5.4,31.5)),.5)
    fx,fy=-4.4,-10.5; MV['camp']=(fx,fy,.25); [bx(M,(fx+cos(a)*1.1,fy+sin(a)*1.1,.2),(.55,.55,.42),fst(i),RZ(a),.14) for i,a in enumerate([k*2*pi/10 for k in range(10)])]; [M.tube([(fx+cos(a)*.9,fy+sin(a)*.9,.25),(fx-cos(a)*.3,fy-sin(a)*.3,.5)],.13,mat('char',(.04,.03,.03),.9),'x',n=6) for a in(0,1.1,2.2,3.3,4.4,5.5)]; [M.tube([(fx+cos(a)*1.5,fy+sin(a)*1.5,0),(fx,fy,3.6)],.07,oak(),'x',n=5) for a in(.4,2.5,4.6)]; M.tube([(fx,fy,3.5),(fx,fy,2.3)],.03,iron(),'x',n=4); lathe(M,(fx,fy,1.25),[(0,0),(.55,.05),(.78,.5),(.70,.95),(.78,1.05),(.6,1.0),(.0,.85)],iron(),18)
    put(M,'Clutter','village')
    M=C.Mesh(); g=[mat('blade%d'%i,c,.9) for i,c in enumerate(((.20,.34,.08),(.32,.42,.12),(.44,.44,.16)))]
    for i in range(5200):
        a=r.uniform(-24,24); y=r.uniform(-28,56)
        if abs(a+1.2*sin(y*.12))<3.0+r.random()*1.4 or 5.4<abs(a)<13.5 and r.random()<.75: continue
        z=hill(a,y); h=r.uniform(.25,.75); q=r.uniform(0,6.28); l=r.uniform(-.25,.25); M.add([(a-cos(q)*.05,y-sin(q)*.05,z),(a+cos(q)*.05,y+sin(q)*.05,z),(a+l,y+l*.6,z+h)],[[0,1,2]],g[i%3],'x')
        if i%13==0: M.ball((a+l,y+l*.6,z+h),.10,mat('bloom%d'%(i%5),((.86,.16,.22),(.98,.76,.18),(.80,.38,.80),(.98,.95,.92),(.35,.45,.95))[i%5],.7),'x',(1,1,.7))
    put(M,'Grass','village',shadow=False)
    ts=[]
    for k in(0,1): M=C.Mesh(); oaktree(M,random.Random(k+3),1.15-.2*k,k); o=static(M,'Oak%d'%k); o.location=(0,-900,0); ts.append(o)
    MV['trees']=[again(ts[i%2],'village',(x,y,hill(x,y)-.2),i*1.3,s) for i,(x,y,s) in enumerate(((-6.4,4.4,.8),(15.5,8,1.2),(-15.5,8,1.3),(5.9,-15.5,1.0),(-15,-6,1.2),(16,20,1.1),(-15.5,30,1.3),(15,45,1.4),(-14.5,46,1.2),(27,12,1.6),(-28,24,1.7),(-7.5,-19.5,1.1),(28,40,1.8),(-28,44,1.8),(6.8,54,1.1)))]
    for o in ts: bpy.data.objects.remove(o)
    MV['hens']=[put(hen(i%3),'Hen%d'%i,'village') for i in range(6)]; MV['goat']=put(goat(),'Goat','village')
    MV['wash']=[(place('village',cloth('Wash%d'%i,wool(i*2+(i>2)),6,8)),(-3.6+1.75*i,.0+.0*i)) for i in range(4)]; M=C.Mesh(); M.tube([(-5.5+x*11,11.2,6.1-.7*sin(pi*x)) for x in[i/12 for i in range(13)]],.04,oak2(),'x',n=4); put(M,'Line','village')
    # the god nobody remembers: carved by the first people, broken by the weather
    def fn(): p,(x,y,z)=_pos(); n=_noise(p,.09,6,.5); return _mixc((_nz()+(n-.5)*.9).step(.35,.8),_mixc(n,_rgb('a',(.19,.19,.21)),_rgb('b',(.40,.38,.37))),_rgb('g',(.20,.28,.12))),n,None
    MV['titan'],MV['titan_v']=K.titan(nodesmat('v_titan',fn,.95)); TI=MV['titan']; TI.scale=(6.2,)*3; TI.location=(-14,196,-14); TI.rotation_euler=(0,0,.12); TI.visible_shadow=False; place('village',TI)
# ================================================================ the room
def room():
    r=random.Random(5); M=C.Mesh(); fl=[mat('floor%d_timber'%i,c,.8) for i,c in enumerate(((.26,.15,.08),(.31,.19,.10),(.21,.12,.065)))]
    for i in range(18): 
        for j in range(3): bx(M,(-8.5+i,-6+6.2*j+(i%2)*1.6,-.1),(.97,6.1,.2),fl[(i*5+j)%3],None,.04)
    W_=mat('roomwall',(.62,.50,.37),.95); bx(M,(0,7.6,4.5),(18,.4,9.4),W_,None,.02); bx(M,(9,0,4.5),(.4,16,9.4),W_,None,.02); bx(M,(-9,-4.6,4.5),(.4,6.4,9.4),W_,None,.02); bx(M,(-9,5.6,4.5),(.4,4.4,9.4),W_,None,.02); bx(M,(-9,1,1.5),(.4,5,3.0),W_,None,.02); bx(M,(-9,1,8.2),(.4,5,2.2),W_,None,.02)
    [bx(M,(x,7.35,4.5),(.42,.3,9.2),oak(),None,.06) for x in(-8.7,-4.4,4.4,8.7)]; [bx(M,(0,y,8.5),(18,.5,.55),oak(),RX(.02*y),.08) for y in(-5,-1,3,7)]; [bx(M,(x,1,9.0),(.42,14,.42),oak(),None,.06) for x in(-6,0,6)]; bx(M,(0,1,9.4),(18.4,16,.3),oak2(),None,.02); [bx(M,(8.72,y,4.5),(.3,.42,9.2),oak(),None,.06) for y in(-6,-1,4)]
    [bx(M,(-8.85,y,4.95),(.3,.22,4.2),oak(),None,.04) for y in(-1.4,-.2,1,2.2,3.4)]; [bx(M,(-8.85,1,z),(.3,5.2,.22),oak(),None,.04) for z in(3.0,5.0,7.0)]; bx(M,(-8.5,1,2.95),(1.0,5.4,.2),oak2(),None,.05); [pot(M,(-8.45,-.7+1.15*i,3.05),r,.62) for i in range(4)]
    # table and breakfast
    bx(M,(0,0,2.35),(6.6,3.4,.26),oak2(),None,.08); [bx(M,(-2.8+.94*i,0,2.50),(.90,3.36,.06),fl[i%3],None,.03) for i in range(7)]; [bx(M,(x,y,1.15),(.36,.36,2.3),oak(),None,.07) for x in(-2.9,2.9) for y in(-1.35,1.35)]
    cr=mat('crust',(.70,.38,.13),.75); cr2=mat('crumb',(.90,.74,.48),.9); cl=mat('clayware',(.50,.24,.14),.6); wd=mat('bowlwood',(.44,.26,.13),.7); bx(M,(-1.3,-.35,2.60),(1.8,1.2,.12),wd,RZ(.2),.05); M.ball((-1.55,-.30,2.92),.52,cr,'x',(1.25,.95,.72)); [M.tube([(-1.95+.28*i,-.62,3.10-.03*(i-1.5)**2),(-1.85+.28*i,-.05,3.22-.03*(i-1.5)**2)],[.02,.03],cr2,'x',n=4) for i in range(4)]; [M.ball((-.82+.12*i,-.45+.05*i,2.80),.30,cr2 if i else cr,'x',(.22,1,.9)) for i in range(3)]
    lathe(M,(1.6,.5,2.55),[(0,0),(.36,.02),(.48,.35),(.40,.75),(.26,.95),(.32,1.10),(.26,1.10),(.2,.95)],cl,20); M.tube([(1.98,.5,3.45),(2.35,.5,3.3),(2.05,.5,2.85)],.06,cl,'x',n=7); [lathe(M,(x,y,2.55),[(0,0),(.22,.0),(.42,.24),(.38,.26),(.2,.06)],wd,18) for x,y in((.5,-.75),(1.6,-.8),(-2.4,.7))]; [M.ball((2.5+.24*(i%2),-.2+.3*(i//2),2.72),.20,mat('v_apple%d'%(i%2),((.70,.08,.05),(.55,.62,.14))[i%2],.5),'x') for i in range(4)]; M.cyl((-.2,.9,2.62),.22,.14,iron(),'x',n=14); M.cyl((-.2,.9,2.95),.09,.6,mat('wax2',(.95,.88,.7),.5),'x',n=10)
    [(M.cyl((x,y,1.4),.62,.18,oak2(),'x',n=16),[M.tube([(x+cos(a)*.4,y+sin(a)*.4,1.3),(x+cos(a)*.62,y+sin(a)*.62,0)],.09,oak(),'x',n=6) for a in(.3,2.4,4.5)]) for x,y in((-2.2,-2.7),(4.6,-.6),(2.3,2.6))]
    # hearth
    for j in range(17):
        for i in range(-4,5):
            if abs(i)<=2 and j<7: continue
            if j>9 and abs(i)>3: continue
            bx(M,(i*.92+.46*(j%2)-.2,7.0-.02*(j%3),.3+.5*j),(.88,.9,.47),fst(i*3+j*5+99),RZ(r.uniform(-.04,.04)),.12)
    bx(M,(0,6.5,3.95),(7.6,1.3,.42),oak(),None,.08); bx(M,(0,6.2,.18),(6.4,2.4,.36),fst(0),None,.12); bx(M,(0,7.2,1.8),(4.4,.2,3.6),mat('soot',(.02,.016,.015),.95),None,.01); [M.tube([(-.9+.45*i,6.5,.55),(-.6+.4*i,7.0,.75)],.17,mat('char',(.04,.03,.03),.9),'x',n=7) for i in range(5)]; M.tube([(0,6.5,3.7),(0,6.5,2.9)],.03,iron(),'x',n=4); lathe(M,(0,6.5,1.75),[(0,0),(.50,.05),(.74,.5),(.66,.95),(.74,1.05),(.56,1.0),(.0,.85)],iron(),18); MV['hearth']=(0,6.6,.55)
    [lathe(M,(-3.2+1.05*i,6.4,4.16),[(0,0),(.22,.0),(.30,.25+.1*(i%3)),(.16,.6+.1*(i%2)),(.22,.75+.1*(i%2)),(.12,.72)],(cl,wd,mat('glaze',(.12,.30,.32),.25))[i%3],14) for i in range(7)]
    # shelves, herbs, ladder, bed, chest
    for z in(3.6,5.2): bx(M,(6.3,7.0,z),(3.4,1.0,.16),oak2(),None,.04); [lathe(M,(5.0+.62*i,6.95,z+.08),[(0,0),(.24,0),(.26,.5),(.16,.66),(.18,.78),(.0,.80)],mat('jar%d'%(i%3),((.60,.44,.20),(.36,.46,.30),(.56,.24,.18))[i%3],.35),12) for i in range(5)]
    for i in range(9): x=-7.6+1.9*i; M.tube([(x,2.8,8.2),(x,2.8,7.5)],.02,oak2(),'x',n=4); [M.tube([(x,2.8,7.55),(x+r.uniform(-.3,.3),2.8+r.uniform(-.3,.3),6.6+r.uniform(-.2,.2))],[.05,.10],mat('herb%d'%(i%3),((.24,.44,.14),(.70,.24,.16),(.86,.72,.24))[i%3],.8),'x',n=5) for _ in range(9)]
    bx(M,(6.6,2.6,.9),(3.8,6.2,.5),oak2(),None,.08); bx(M,(6.6,2.5,1.35),(3.6,6.0,.6),wool(3),None,.22); [bx(M,(5.15+.72*i,.35+.72*j,1.70),(.70,.70,.10),wool(i*2+j*3),None,.04) for i in range(5) for j in range(5)]; bx(M,(6.6,4.9,1.95),(2.8,1.2,.5),wool(3),RX(.15),.22); bx(M,(6.6,5.9,1.9),(3.9,.25,3.2),oak(),None,.08)
    [bx(M,(-6.9+q,5.6,4.5),(.18,.2,9.4),oak2(),RX(.18),.04) for q in(-.7,.7)]; [bx(M,(-6.9,6.4-.18*z+.0,z),(1.4,.16,.16),oak2(),None,.04) for z in(1,2,3,4,5,6,7,8)]; [M.tube([(3.9,7.1,.1),(3.8,7.2,5.0)],.06,oak2(),'x',n=6)]; [M.tube([(3.9+.08*i,7.05,1.3),(3.9+.17*i,6.95,.05)],.03,thatch()[0],'x',n=4) for i in range(-4,5)]
    M.cyl((0,0,.02),3.9,.05,wool(0),'x',n=40); [M.cyl((0,0,.03+.012*i),3.4-.7*i,.05,wool(i+1),'x',n=40) for i in range(4)]
    M.tube([(-4.4,7.1,6.0),(-4.4,6.9,6.0)],.06,iron(),'x',n=5); put(M,'Room','room')
    # a child's drawings, pinned to the wall: the statue on the mountain, and two people holding hands
    M=C.Mesh(); pp=mat('paper',(.80,.72,.56),.95); ch=mat('chalk',(.16,.10,.09),.9); 
    for x,z,a in((-6.2+.0,5.6,.06),(-2.9,6.3,-.08),(2.7,6.2,.05)): bx(M,(x,6.45 if abs(x)<4 else 7.3,z),(1.3,.03,1.5),pp,RY(a),.01)
    [M.tube([(-6.5+.6*s,7.26,5.2),(-6.5+.6*s,7.26,5.7)],.03,ch,'x',n=4) for s in(0,1)]; [M.ball((-6.5+.6*s,7.26,5.85),.11,ch,'x',(1,.2,1)) for s in(0,1)]; M.tube([(-6.5,7.26,5.5),(-5.9,7.26,5.5)],.02,ch,'x',n=4); put(M,'Drawings','room')
# ================================================================ heaven
def lowfolk(M,p,yaw,r,s=1):   # one of thousands: robe, arms, head, halo
    c=((.86,.80,.70),(.62,.16,.12),(.16,.24,.50),(.70,.50,.16),(.40,.20,.48),(.16,.40,.36))[r.randrange(6)]; m=mat('sp%.2f_top'%c[0],c,.8); sk=mat('spskin%d'%(r.randrange(4)),((.86,.66,.52),(.50,.34,.60),(.36,.52,.66),(.56,.34,.22))[r.randrange(4)],.6) if 0 else mat('spskin',(.76,.58,.46),.6); i0=len(M.v)
    M.add([(-.62,-.45,0),(.62,-.45,0),(.62,.45,0),(-.62,.45,0),(-.5,-.3,1.7),(.5,-.3,1.7),(.5,.3,1.7),(-.5,.3,1.7)],[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7]],m,'x'); up=r.random()<.45
    for q in(-1,1): x=q*.72; z0,z1=(1.5,2.6) if up else (.7,1.6); M.add([(x-.17,-.2,z0),(x+.17,-.2,z0),(x+.17,.15,z0),(x-.17,.15,z0),(x-.17,-.2,z1),(x+.17,-.2,z1),(x+.17,.15,z1),(x-.17,.15,z1)],[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7]],m,'x')
    M.add([(a*.31,b*.31,z) for z in(1.78,2.38) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7]],sk,'x')
    if r.random()<.5: M.add([(cos(a)*q,.34,2.1+sin(a)*q) for q in(.46,.58) for a in[i*pi/6 for i in range(12)]],[[i,(i+1)%12,12+(i+1)%12,12+i] for i in range(12)],mat('sphalo',(1,.66,.22),.4,emit=2.0),'x')
    else: M.add([(a*.35,b*.35,z) for z in(2.30,2.62) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7]],mat('sphair%d'%r.randrange(3),((.08,.05,.04),(.70,.66,.60),(.50,.18,.06))[r.randrange(3)],.7),'x')
    R=Matrix.Translation(p)@RZ(yaw)@Matrix.Scale(s,4)
    for i in range(i0,len(M.v)): M.v[i]=R@M.v[i]
def guardian(M,ruin=0):   # forty high, robed in stone and gold, hands on a sword
    s_=marble('g_stone%d'%ruin,(.62,.56,.48),(.80,.74,.64),(.92,.60,.20),.10,.45) if 0 else mat('g_stone',(.74,.67,.56),.55); g=dgold(); B=C.Mesh()
    T=lambda p,r,n=12:B.tube(p,r,s_,'x',n=n)
    T([(0,0,0),(0,0,8),(0,.1,17),(0,.1,23)],[6.0,5.0,3.6,3.4],18); [T([(sin(a)*3.0,-cos(a)*2.6,19),(sin(a)*4.6,-cos(a)*4.2,9),(sin(a)*6.1,-cos(a)*5.8,0)],[.7,1.0,1.2]) for a in[i*pi/7 for i in range(14)]]; B.ball((0,.1,25.5),4.2,s_,'x',(1.15,.78,.95)); T([(0,.1,28),(0,-.2,30.4)],[1.7,1.4]); 
    for q in(-1,1): B.ball((q*4.4,.1,27.2),2.1,s_,'x'); T([(q*4.6,0,27),(q*5.4,-1.4,22.6),(q*1.2,-4.6,20.2)],[1.7,1.4,1.1]); B.ball((q*.7,-4.9,20.0),1.2,s_,'x')
    if not ruin: B.ball((0,-.3,32.4),2.1,s_,'x',(.92,1,1.18)); B.ball((0,.5,32.8),2.6,s_,'x',(1,.95,1.15)); T([(0,-2.3,32.6),(0,-2.5,31.7)],[.3,.45])
    v,f,_=melt(B,.42,5,.5); M.add(v.tolist(),f,s_,'x',True)
    M.tube([(0,-5.4,20.6),(0,-5.6,10),(0,-5.8,1.6)],[.8,1.0,.12],g,'x',n=6,flat=.35); M.tube([(-2.6,-5.4,18.9),(2.6,-5.4,18.9)],.45,g,'x',n=8); M.ball((0,-5.4,21.8),.7,g,'x'); M.tube([(sin(a)*4.0,-cos(a)*3.0-.2,18.6) for a in[i*pi/12 for i in range(25)]],.40,g,'x',n=7); bx(M,(0,0,-1.2),(14,13,2.6),s_,None,.4); bx(M,(0,0,-3.6),(16,15,2.6),s_,None,.4)
    if not ruin: M.tube([(sin(a)*4.4,1.4,33+cos(a)*4.4) for a in[i*pi/18 for i in range(37)]],.28,mat('halo_gold',(1,.62,.16),.3,emit=1.3),'x',n=7); [add(M,horn([(sin(a)*4.8,1.4,33+cos(a)*4.8),(sin(a)*6.6,1.4,33+cos(a)*6.6)],.35,0,6,5,1),g,'x') for a in[i*pi/8 for i in range(16)]]
def puffy(M,c,q,m,r):   # a cloud head: one mass and the small curls that boil out of it
    M.ball(c,q,m,'x',(1.5,1.3,.62)); [M.ball((c[0]+cos(a)*q*1.05*k,c[1]+sin(a)*q*.95*k,c[2]+q*(.42-.25*k)+r.uniform(-.1,.1)*q),q*r.uniform(.28,.50),m,'x',(1.15,1.1,.85)) for a,k in[(i*1.05+r.random(),r.uniform(.45,1.05)) for i in range(6)]]
def heaven():
    r=random.Random(3)
    def fn(): p,(x,y,z)=_pos(); n=_noise(p,.030,5,.4); return _mixc(((z+78)*.022+(n-.5)*.7+_nz()*.35).step(.25,.95),_rgb('lo',(.55,.50,.66)),_rgb('hi',(1,.95,.88))),None,_val('e',.35)
    MV['cloudm']=m=nodesmat('h_cloud',fn,1.0); M=C.Mesh()
    for i in range(230): a=r.uniform(0,6.28); R=r.uniform(85,520); q=r.uniform(11,30)*(1+R/600); puffy(M,(cos(a)*R,sin(a)*R,-72-r.uniform(0,20)-R*.03),q,m,r)
    for i in range(16):
        a=i*.392+r.uniform(-.1,.1); R=r.uniform(330,470); z=r.uniform(-20,30); [M.ball((cos(a)*R+r.uniform(-44,44),sin(a)*R+r.uniform(-24,24),z+r.uniform(-14,20)+(-abs(j-4)*4)),r.uniform(14,28),m,'x',(1.3,1,.85)) for j in range(9)]
    put(M,'CloudSea','heaven',shadow=False)
    top=mat('h_lawn',(.24,.40,.22),.9); iv=mat('h_ivory',(.84,.78,.68),.5); g=dgold(); ks=[]; [mat(n,c,.95) for n,c in(('rock3',(.44,.38,.40)),('rock4',(.52,.46,.46)))]
    for k in range(4):
        q=random.Random(k+20); M=C.Mesh(); islet(M,15,24+4*k,q,top)
        for i in range(5+k):
            a=i*2.4; R=3.0+1.7*i**.9 if i else 0; h=(26-3*i+3*k)*q.uniform(.8,1.1); w=2.4-.22*i; x,y=cos(a)*R,sin(a)*R; lathe(M,(x,y,0),[(w*1.25,0),(w,1.2),(w*.88,h*.55),(w*1.12,h*.58),(w*1.12,h*.62),(w*.74,h*.64),(w*.70,h),(w*1.0,h+.4),(w*1.0,h+.9),(w*.66,h+1.0)],iv,14); lathe(M,(x,y,h+1),[(w*.78,0),(w*.92,w*.7),(w*.6,w*1.6),(w*.16,w*2.3),(w*.10,w*3.6),(0,w*4.4)],g,14); [bx(M,(x+cos(b)*w*.86,y+sin(b)*w*.86,h*(.2+.17*j)),(.24,.5,1.5),mat('h_win',(1,.72,.34),.5,emit=2.2),RZ(b),.02) for j in range(2) for b in[j*.6+c*1.257 for c in range(5)]]
        [leafcloud(M,(cos(b)*11,sin(b)*11,1.6),2.2,40,((.86,.62,.30),(.94,.76,.44),(.70,.46,.20)),'h_leaf',q,.8) for b in[q.uniform(0,6.28) for _ in range(5)]]; o=static(M,'Isle%d'%k); o.location=(0,-900,0); o.visible_shadow=False; ks.append(o)
    MV['isles']=[(again(ks[i%4],'heaven',(cos(a)*R,sin(a)*R,z),i*1.1,s),z,i) for i,(a,R,z,s) in enumerate(((1.15,170,34,1.4),(2.05,150,18,1.1),(1.62,300,60,2.4),(.55,240,50,1.8),(2.7,230,44,1.9),(3.5,180,20,1.3),(-.3,190,30,1.5),(-1.2,210,24,1.6),(-2.0,230,46,1.9),(.95,390,20,2.6),(2.25,400,90,2.4)))]
    for o in ks: bpy.data.objects.remove(o)
    def pf(): p,(x,y,z)=_pos(True); n=_noise(_v(x*.3,y*.3,z*3.2),1.6,5,.8); return _mixc(n.step(.3,.7),_rgb('a',(.86,.56,.34)),_rgb('b',(.98,.86,.68))),None,_facing(.3)*.2+.45
    M=C.Mesh(); M.ball((0,0,0),1,nodesmat('h_planet',pf,.9),'x'); o=static(M,'Planet'); o.scale=(150,)*3; o.location=(330,1150,560); place('heaven',o); M=C.Mesh(); n=72
    for a,b,c in((1.35,1.62,(.92,.72,.48)),(1.66,1.98,(.80,.62,.50)),(2.04,2.14,(.98,.84,.62))): M.add([(cos(t)*q,sin(t)*q,0) for q in(a,b) for t in[2*pi*i/n for i in range(n)]],[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)],mat('h_ring%.2f'%a,c,.9,emit=.55),'x')
    o=static(M,'PlanetRing'); o.scale=(150,)*3; o.location=(330,1150,560); o.rotation_euler=(.42,.32,0); place('heaven',o); [setattr(o,'visible_shadow',False) for o in SETS['heaven']]
def arena():
    r=random.Random(9); w=marble('a_marble',(.74,.68,.58),(.84,.78,.68),(.58,.44,.28)); w2=marble('a_marble2',(.44,.35,.28),(.52,.42,.33),(.86,.60,.26)); g=dgold(); iv=mat('a_ivory',(.82,.75,.63),.5)
    def disc(M,R0,R1):
        a_=[(8.2,w2),(9.0,g),(15,w),(15.7,g),(22,w2),(22.6,g),(30,w),(30.8,g),(41.5,w2)]; q0=R0
        for q,m in a_:
            if q<=R0 or q0>=R1: continue
            n=max(10,int(q*1.15)) if m is not g else 60; z=0 if m is not g else .02
            for i in range(n): a,b=2*pi*i/n+(.0 if m is g else .012*8/q),2*pi*(i+1)/n-(.0 if m is g else .012*8/q); k=3; vs=[(cos(a+(b-a)*j/k)*e,sin(a+(b-a)*j/k)*e,z-(.0 if m is g else r.choice((0,0,.015,.03)) if j==0 and 0 else 0)) for e in(q0+.05,q-.05) for j in range(k+1)]; M.add(vs,[[j,j+1,k+2+j,k+1+j] for j in range(k)],m,'x')
            q0=q
    M=C.Mesh(); lathe(M,(0,0,0),[(8.0,-.06),(42,-.06)],mat('a_seam',(.10,.07,.05),.9),80); disc(M,9.0,42); put(M,'Floor','floor'); M=C.Mesh(); M.cyl((0,0,-.12),9.2,.12,mat('a_seam',(.10,.07,.05),.9),'x',n=64); disc(M,0,9.0); put(M,'FloorMid','floormid')
    def dec(): 
        x,y,z=_attr('uv'); m=X.nt.nodes.new('ShaderNodeTexImage'); m.image=bpy.data.images.load(W+'/signs/call.png'); m.image.colorspace_settings.name='Non-Color'; X.link(_v(x,z,0),m.inputs[0]); a=X(m.outputs[0]); return a.step(.25,.6),_rgb('col',(.62,.36,.08)),_val('e',.9)
    m=energy('a_inlay',dec); M=C.Mesh(); M.add([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[[0,1,2,3]],m,'x'); o=put(M,'Inlay','floormid',(0,0,.04),0,8.4); attr(o,'uv',[(0,0,0),(1,0,0),(1,0,1),(0,0,1)]); MV['inlay']=m
    # ring wall with arches, stairs of stone, and the thousands
    M=C.Mesh(); n=48
    for i in range(n):
        a=2*pi*(i+.5)/n
        if abs((a-pi/2+pi)%(2*pi)-pi)<.21: continue
        i0=len(M.v); bx(M,(0,0,3.6),(5.6,1.6,7.2),iv,None,.12); bx(M,(0,-.86,3.0),(3.4,.14,4.8),w2,None,.05); M.tube([(-1.75,-.95,.8),(-1.75,-.95,4.2),(-1.2,-.95,5.3),(0,-.95,5.8),(1.2,-.95,5.3),(1.75,-.95,4.2),(1.75,-.95,.8)],.16,g,'x',n=6); bx(M,(0,-.2,7.4),(5.8,2.4,.5),g,None,.12); i%3==0 and lathe(M,(0,-.4,7.6),[(.7,0),(.4,.3),(.5,1.2),(1.1,1.7),(1.2,2.1),(.9,2.0)],g,14); M.ball((0,-1.0,2.6),.55,g,'x',(1,.35,1)); xf(M,i0,(cos(a)*42.6,sin(a)*42.6,0),a-pi/2)
    MV['braz']=[(cos(2*pi*(i+.5)/n)*42.2,sin(2*pi*(i+.5)/n)*42.2,9.4) for i in range(0,n,3)]; put(M,'RingWall','arena')
    M=C.Mesh(); N=96
    for j in range(10): R0,R1,z=44+3.4*j,44+3.4*(j+1),7+2.3*j; M.add([(cos(2*pi*i/N)*q,sin(2*pi*i/N)*q,h) for q,h in((R0,z-2.4),(R0,z),(R1,z)) for i in range(N)],[[k*N+i,k*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i] for k in(0,1) for i in range(N)],w if j%2 else iv,'x')
    for i in range(24): a=2*pi*(i+.5)/24; i0=len(M.v); [bx(M,(0,1.7+3.4*j,7.5+2.3*j-1),(1.5,3.4,2.6),g if j%3==0 else w2,None,.1) for j in range(10)]; xf(M,i0,(cos(a)*44,sin(a)*44,0),a-pi/2)
    M.add([(cos(2*pi*i/N)*q,sin(2*pi*i/N)*q,h) for q,h in((78,28),(80,28),(80,33),(78.5,33),(90,8),(70,-26),(30,-52),(4,-66)) for i in range(N)],[[k*N+i,k*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i] for k in range(7) for i in range(N)],mat('a_under',(.50,.42,.36),.9),'x'); put(M,'Tiers','arena',shadow=False)
    MV['crowd']=[]
    for g_ in range(6):
        M=C.Mesh()
        for j in range(10):
            n_=int((44+3.4*j)*1.05)
            for i in range(n_):
                if (i*7+j*3)%6!=g_ or r.random()<.08: continue
                a=2*pi*(i+r.uniform(-.2,.2))/n_; R_=45.4+3.4*j
                if abs((a*24/(2*pi)-.5)%1-.0)<.06 or (abs((a-pi/2+pi)%(2*pi)-pi)<.30 and j>2): continue
                lowfolk(M,(cos(a)*R_,sin(a)*R_,7+2.3*j),a-pi/2+pi+pi,r,1.35)
        MV['crowd'].append(put(M,'Crowd%d'%g_,'arena',shadow=False))
    # pillars, some of which will not survive
    def pillar(M,h=26,top=1,broken=0):
        n=24; H=h; vs=[(cos(2*pi*i/n)*1.9*(1-.07*(i%2)),sin(2*pi*i/n)*1.9*(1-.07*(i%2)),z+(1.6*sin(i*1.9)+1.2*sin(i*3.1) if broken and k==4 else 0)) for k,z in enumerate((1.6,H*.3,H*.6,H*.85,H)) for i in range(n)]; M.add(vs,[[k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i] for k in range(4) for i in range(n)]+[list(range(4*n,5*n))],iv,'x'); lathe(M,(0,0,0),[(2.9,0),(2.9,.7),(2.5,.9),(2.5,1.3),(2.1,1.7)],g,24); [M.tube([(cos(q)*1.97,sin(q)*1.97,z+.9*sin(q*2)) for q in[i*pi/14 for i in range(29)]],.13,g,'x',n=6) for z in((6,13,20) if not broken else (6,))]
        if top: lathe(M,(0,0,H),[(1.9,0),(2.2,.3),(3.0,1.4),(3.2,1.5),(3.2,2.1),(2.2,2.3),(1.2,2.4)],g,24); M.tube([(sin(a)*1.7,0,H+4.8+cos(a)*1.7) for a in[i*pi/12 for i in range(25)]],.22,g,'x',n=7); M.ball((0,0,H+4.8),.62,mat('a_flame',(1,.66,.24),.4,emit=2.2),'x')
    M=C.Mesh(); pillar(M); P0=static(M,'Pillar'); M=C.Mesh(); pillar(M,10,0,1); P1=static(M,'PillarStump'); M=C.Mesh(); i0=len(M.v); pillar(M,15,1); xf(M,i0,(0,0,0),0); [setattr(v,'xyz',(v.z,v.y,-v.x)) for v in M.v]; P2=static(M,'PillarFallen')
    MV['pil']=[]
    for i in range(8):
        a=pi/8+i*pi/4; x,y=cos(a)*35,sin(a)*35; MV['pil'].append((x,y)); again(P0,'pil%d'%i,(x,y,0)); again(P1,'pilb%d'%i,(x,y,0)); q=again(P2,'pilb%d'%i,(x-cos(a+.9)*6,y-sin(a+.9)*6,2.0),a+.9+pi)
    [bpy.data.objects.remove(o) for o in(P0,P1,P2)]
    M=C.Mesh(); guardian(M); G0=static(M,'Guardian'); M=C.Mesh(); guardian(M,1); G1=static(M,'GuardianRuin')
    for i in range(10): 
        a=pi/2+pi/10+i*pi/5; x,y=cos(a)*89,sin(a)*89; again(G0,'guard' if i not in(1,8) else 'guardx',(x,y,20),a-pi/2+0*pi,1.25)
        if i in(1,8): again(G1,'ruin',(x,y,20),a-pi/2,1.25)
    [bpy.data.objects.remove(o) for o in(G0,G1)]
    # the north front: gate below, the gods' balcony above
    M=C.Mesh(); [bx(M,(s*11.5,45,11),(6,8,24),iv,None,.3) for s in(-1,1)]; [bx(M,(s*11.5,40.8,12),(3.6,.5,18),w2,None,.1) for s in(-1,1)]; [lathe(M,(s*8.0,41.5,0),[(1.4,0),(1.4,.8),(1.0,1.1),(.9,15),(1.3,15.6),(1.5,16.6)],g,18) for s in(-1,1)]; bx(M,(0,45,20.4),(18,8,6),iv,None,.3); M.tube([(-8,41.2,16.6),(-6.6,41.0,19.4),(0,40.9,21.6),(6.6,41.0,19.4),(8,41.2,16.6)],.55,g,'x',n=9); M.cyl((0,40.9,21.0),2.4,.6,g,'x',axis='Y',n=30); bx(M,(0,49.5,8.5),(16,.6,17),mat('gate_dark',(.015,.010,.012),.9),None,.02)
    bx(M,(0,50,25),(44,18,2.2),iv,None,.4); bx(M,(0,41.4,26.6),(44,.8,1.4),g,None,.2); [bx(M,(-21+3*i,41.4,25),(.8,.7,2.6),g,None,.15) for i in range(15)]; [lathe(M,(s*21,52,26),[(2.6,0),(2.0,1),(1.7,26),(2.6,27),(2.9,29)],iv,20) for s in(-1,1)]
    for i in range(23): a=pi*i/22; M.tube([(cos(a)*21,56,54+sin(a)*21),(cos(a)*(26+2*(i%2)),57,54+sin(a)*(26+2*(i%2)))],[.9,.12],g,'x',n=6)
    M.tube([(cos(pi*i/30)*21,56,54+sin(pi*i/30)*21) for i in range(31)],1.1,g,'x',n=10); put(M,'NorthFront','arena')
    M=C.Mesh(); 
    for x,k,h in((-13,0,9),(-4.5,3,13),(4.5,1,10),(13,2,9)): c=(mat('w_iron',(.05,.035,.035),.4,metal=.8),mat('d_obsidian',(.018,.010,.030),.12,metal=.4),mat('t_robe2_top',(.050,.12,.30),.85),g)[k]; bx(M,(x,53,27.6),(5,5,3),c,None,.3); bx(M,(x,55,30+h/2),(4.4,1.0,h),c,None,.4); add(M,horn([(x-2,55,30+h),(x,55,31.4+h),(x,55,34+h)],.6,0,8,8),g,'x'); add(M,horn([(x+2,55,30+h),(x,55,31.4+h),(x,55,34+h)],.6,0,8,8),g,'x')
    put(M,'FarThrones','arena',shadow=False)
    for s in(-1,1): M=C.Mesh(); bx(M,(s*-3.7,0,8.5),(7.4,.8,17),dgold(),None,.12); [bx(M,(s*-3.7+q,-.5,8.5),(.35,.3,16),g,None,.08) for q in(-3.2,3.2)]; [bx(M,(s*-3.7,-.5,z),(6.6,.3,.4),g,None,.08) for z in(1,5,9,13,16.4)]; [M.ball((s*-3.7+q,-.55,z),.42,iron(),'x') for q in(-1.8,1.8) for z in(3,7,11,14.7)]; M.tube([(s*-7.0,-.9,8),(s*-6.0,-1.3,9.4),(s*-5.2,-.9,8)],.25,iron(),'x',n=7); MV['door%d'%s]=put(M,'Door%d'%s,'arena',(s*7.4,43.4,0))
    # floating terraces with more of them, banners
    def terr(M,q): lathe(M,(0,0,0),[(0,.3),(9.6,.3),(9.9,1.3),(10.3,1.3),(10.3,-.6),(7.5,-3.2),(3.0,-7),(1.0,-11),(0,-13)],iv,36); M.tube([(cos(a)*10.2,sin(a)*10.2,1.35) for a in[i*pi/18 for i in range(37)]],.25,g,'x',n=6); lathe(M,(0,0,-13.4),[(0,-1.4),(.8,-.2),(.5,.8),(0,1.4)],mat('a_flame',(1,.66,.24),.4,emit=2.2),10); [lowfolk(M,(cos(a)*R,sin(a)*R,.3+(1.2 if R<5 else 0)),a+pi/2+pi,q,1.25) for R,n in((8.4,20),(6.2,14),(3.6,8)) for a in[2*pi*i/n+R for i in range(n)]]
    M=C.Mesh(); terr(M,random.Random(4)); T0=static(M,'Terrace'); MV['terr']=[(again(T0,'arena',(cos(a)*R,sin(a)*R,z),i*1.3,s),z,i) for i,(a,R,z,s) in enumerate(((.62,66,47,1.1),(2.55,64,50,1.0),(1.05,80,66,1.25),(2.12,82,70,1.2),(0,70,52,1.0),(3.14,72,48,1.1),(-.7,74,50,1.1),(-2.4,74,54,1.1),(-1.57,84,62,1.3)))]; bpy.data.objects.remove(T0)
    MV['ban']=[(place('arena',cloth('Banner%d'%i,mat('ban%d_top'%(i%4),((.55,.04,.03),(.26,.04,.46),(.04,.14,.44),(.70,.44,.10))[i%4],.8,sheen=.4),7,14)),(cos(a)*43.0,sin(a)*43.0,24.5),a) for i,a in enumerate([pi/2+(i-3.5)*.42+(.18 if i>3 else -.18) for i in range(8)])]
    M=C.Mesh(); [(lathe(M,(p[0]*1.03,p[1]*1.03,7.4),[(.5,0),(.34,.5),(.30,17),(.6,17.5),(.0,19.2)],g,10),M.tube([(p[0]-sin(a)*3.2*1,p[1]+cos(a)*3.2,24.6),(p[0]+sin(a)*3.2,p[1]-cos(a)*3.2,24.6)],.16,g,'x',n=6)) for _,p,a in MV['ban']]; put(M,'BannerPoles','arena')
def ruin():
    r=random.Random(31); iv=mat('a_ivory',(.82,.75,.63),.5); d=mat('scorch',(.055,.045,.045),.95); s2=mat('r_stone',(.40,.34,.29),.9); g=dgold()
    M=C.Mesh(); n=64; k=16; vs=[]   # the crater: nine wide, two and a half deep, its lip thrown up
    for j in range(k):
        R_=9.6*(j/(k-1)); 
        for i in range(n): a=2*pi*i/n; q=R_*(1+.05*sin(a*7+j)); z=-2.5*(1-(R_/8.2)**2)*(R_<8.2)+(.55*math.exp(-((R_-8.3)/.7)**2))+r.uniform(-.13,.13)*(1<=j<k-1); vs.append((cos(a)*q,sin(a)*q,z if j<k-1 else -.02))
    M.add(vs,[[j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i] for j in range(k-1) for i in range(n)],d,'x')
    for i in range(46): a=r.uniform(0,6.28); q=r.uniform(7.6,9.9); bx(M,(cos(a)*q,sin(a)*q,.30+r.uniform(-.2,.4)),(r.uniform(.9,2.4),r.uniform(.8,1.8),.55),(s2,iv,s2)[i%3],RZ(a+r.uniform(-.3,.3))@RY(-r.uniform(.3,1.0)),.12)
    for i in range(130): a=r.uniform(0,6.28); q=r.uniform(3,40); s=r.uniform(.15,.9)*(1 if q>8 else .5); z=-2.4*(1-(q/8.2)**2) if q<8 else 0; bx(M,(cos(a)*q,sin(a)*q,z+s*.3),(s*r.uniform(.7,1.6),s,s*r.uniform(.6,1.1)),(s2,iv,d,s2)[i%4],RZ(r.uniform(0,3))@RX(r.uniform(-.5,.5)),.1)
    put(M,'Crater','ruin')
    M=C.Mesh(); [xf(M,(i0:=len(M.v),bx(M,(0,0,0),(r.uniform(3,7),r.uniform(2,5),r.uniform(1.2,3)),(iv,s2,g)[i%3],RX(r.uniform(-1,1))@RY(r.uniform(-1,1)),.3))[0],(cos(a)*q,sin(a)*q,z),0) for i,(a,q,z) in enumerate([(r.uniform(0,6.28),r.uniform(28,66),r.uniform(16,60)) for _ in range(34)])]; put(M,'HangingRubble','ruin',shadow=False)
    # cracks: long, forked, burnt into the floor
    CR=[]
    for k in range(18):
        a=k*2*pi/18+r.uniform(-.15,.15); p=[(cos(a)*8.6,sin(a)*8.6,.05)]
        for i in range(17): a+=r.uniform(-.4,.4)*.8+.0; L=r.uniform(1.0,2.6); p.append((p[-1][0]+cos(a)*L,p[-1][1]+sin(a)*L,.05))
        CR.append(p)
    MV['cracks']=np.array(CR); M=C.Mesh(); p=MV['cracks']; t=np.gradient(p,axis=1); nn=np.stack([-t[...,1],t[...,0],0*t[...,0]],2); nn/=np.linalg.norm(nn,axis=2,keepdims=True); w=(.17*(1-np.arange(18)/18)**.8+.02)[None,:,None]
    for i in range(18): q=np.stack([p[i]-nn[i]*w[0],p[i]+nn[i]*w[0]],1).reshape(-1,3); M.add(q.tolist(),[[2*j,2*j+1,2*j+3,2*j+2] for j in range(17)],mat('crackdark',(.012,.01,.012),.95),'x')
    put(M,'Cracks','ruin',shadow=False)
# ================================================================ the throne hall
SEAT=dict(judge=(0,8.0,5.6),war=(-10.5,3.0,2.6),dest=(10.5,3.0,2.6),time=(21,-4.5,1.2))
def hall():
    r=random.Random(12); bk=marble('hl_black',(.020,.016,.020),(.040,.030,.034),(.90,.55,.16),.16,.10,0,.25); g=gold(); dg=dgold(); iv=mat('a_ivory',(.82,.75,.63),.5); M=C.Mesh()
    [M.cyl((0,6,-1.0+.0),70,2,bk,'x',n=64)]; [M.cyl((0,10,.25+.5*i),17-1.3*i,.5,bk if i%2 else dg,'x',n=64) for i in range(10)]; [M.tube([(sin(a)*R,6-cos(a)*R,.06) for a in[i*pi/40 for i in range(81)]],.10,g,'x',n=5) for R in(26,27,44)]
    for x,y,z in(SEAT['war'],SEAT['dest'],SEAT['time'],(-21,-4.5,1.2)): [M.cyl((x,y+1,z-.25-.55*i),5.0+.8*i,.55,bk if i%2 else dg,'x',n=40) for i in range(int(z/.55)+1)]
    # tall broken window: pointed arches on the universe
    for i in range(-3,4):
        x=i*17; [bx(M,(x+8.5*s,38+abs(i)*-2.2,26),(2.0,3.0,54),bk,None,.3) for s in(-1,1)]; [M.tube([(x+s*7.4,37-abs(i)*2.2,0),(x+s*7.4,37-abs(i)*2.2,36),(x+s*5.5,37-abs(i)*2.2,46),(x,37-abs(i)*2.2,54)],.55,g,'x',n=8) for s in(-1,1)]; [M.tube([(x+s*3.4,37-abs(i)*2.2,0),(x+s*3.4,37-abs(i)*2.2,30),(x,37-abs(i)*2.2,38)],.28,dg,'x',n=6) for s in(-1,1)]; M.tube([(x+cos(a)*3.0,37-abs(i)*2.2,41+sin(a)*3.0) for a in[k*pi/14 for k in range(29)]],.30,g,'x',n=6); [M.tube([(x,37-abs(i)*2.2,41),(x+cos(a)*3,37-abs(i)*2.2,41+sin(a)*3)],.14,g,'x',n=5) for a in[k*pi/4 for k in range(8)]]
    # stairs that forget which way is down
    for k,(x,y,z,yaw,rl,s) in enumerate(((-26,14,16,.6,0,1.2),(27,16,20,-2.4,.9,1.2),(-16,26,38,2.0,2.6,1.1),(18,27,42,-.8,-2.2,1.0),(-36,4,34,1.2,1.57,1.3),(38,2,38,-1.4,-1.57,1.3),(2,30,58,.3,pi,1.2))):
        i0=len(M.v); [bx(M,(0,i*1.1,i*.75),(5,1.25,.55),bk if i%2 else iv,None,.08) for i in range(18)]; [M.tube([(q*2.6,0,1.6),(q*2.6,18.7,14.4)],.16,g,'x',n=6) for q in(-1,1)]; [M.tube([(q*2.6,i*1.1,i*.75),(q*2.6,i*1.1,i*.75+1.6)],.09,g,'x',n=5) for q in(-1,1) for i in range(0,18,2)]; R_=Matrix.Translation((x,y,z))@RZ(yaw)@RY(rl)@Matrix.Scale(s,4)
        for i in range(i0,len(M.v)): M.v[i]=R_@M.v[i]
    for s in(-1,1):
        for y in(-14,4): lathe(M,(s*33,y,0),[(3.4,0),(3.4,1),(2.6,1.6),(2.2,3),(2.0,44),(2.8,46),(3.6,49)],bk,24); [M.tube([(s*33+cos(a)*(2.25-.0*a),y+sin(a)*2.25,3+a*2.1) for a in[i*pi/10+q for i in range(200)]],.20,g,'x',n=5) for q in(0,)]
    put(M,'Hall','hall')
    # four seats, four hearts
    jx,jy,jz=SEAT['judge']; M=C.Mesh(); bx(M,(jx,jy+1.8,jz+1.2),(6.2,4.2,2.4),g,None,.35); bx(M,(jx,jy+3.6,jz+6),(5.6,1.0,12),iv,None,.4); [bx(M,(jx+s*2.9,jy+1.2,jz+3.4),(.9,3.6,.7),g,None,.25) for s in(-1,1)]
    for i in range(13): a=-1.45+2.9*i/12; L=9.5-1.6*abs(a); p=V((jx+sin(a)*2.6,jy+4.2,jz+8.6+cos(a)*2.4)); d=V((sin(a),0,cos(a))); M.tube([p,p+d*L*.8,p+d*L],[.46,.40,.02],dg if i%2 else g,'x',n=4,flat=.3); M.tube([p+d*.6-V((cos(a),0,-sin(a)))*.9,p+d*.6+V((cos(a),0,-sin(a)))*.9],.16,g,'x',n=6)
    M.tube([(jx-5.6,jy+3.8,jz+10),(jx+5.6,jy+3.8,jz+10)],.26,g,'x',n=8); [(M.tube([(jx+s*5.6,jy+3.8,jz+10),(jx+s*(5.6+q),jy+3.8,jz+6.4)],.05,g,'x',n=4),lathe(M,(jx+s*5.6,jy+3.8,jz+5.6),[(0,0),(1.1,.25),(1.55,.85),(1.4,.85),(0,.3)],g,20)) for s in(-1,1) for q in(-1.4,1.4)]; put(M,'ThroneJudge','hall')
    x,y,z=SEAT['war']; ir=mat('w_iron',(.05,.035,.035),.4,metal=.8); ho=mat('w_ember',(1,.16,.02),.5,emit=2.4); M=C.Mesh(); bx(M,(x,y+1.8,z+1.2),(5.6,4.2,2.4),ir,None,.3); bx(M,(x,y+3.7,z+5),(5,1.0,9),ir,RX(-.08),.3); [bx(M,(x+s*2.6,y+1.2,z+3.3),(1.0,3.6,.8),ir,None,.2) for s in(-1,1)]
    for i in range(22): a=r.uniform(-1.3,1.3); p=V((x+sin(a)*2.2,y+4.4+r.uniform(-.2,.5),z+6+r.uniform(0,2.5))); d=V((sin(a)*1.1,r.uniform(0,.3),cos(a))).normalized(); L=r.uniform(4,8); M.tube([p,p+d*L*.85,p+d*L],[.28,.24,.01],(ir,mat('steel',(.55,.58,.65),.3,metal=.7),dg)[i%3],'x',n=4,flat=.3)
    [M.tube([(x-2+i*.8,y+3.1,z+1.5),(x-1.8+i*.75+.3*sin(i*2),y+3.1,z+4),(x-2+i*.8,y+3.1,z+6.6)],[.10,.07,.02],ho,'x',n=5) for i in range(6)]; [M.ball((x+s*2.6,y-.7,z+3.5),.75,mat('w_bone',(.72,.60,.46),.5),'x',(1,1,.9)) for s in(-1,1)]; put(M,'ThroneWar','hall'); MV['warfire']=(x,y+4.6,z+7)
    x,y,z=SEAT['dest']; ob=mat('d_obsidian',(.018,.010,.030),.12,metal=.4); vi=mat('d_violet',(.50,.08,1),.4,emit=2.0); M=C.Mesh(); add(M,horn([(x+2.6,y+3.4,z+1.0),(x+5.6,y+4,z+5.0),(x+4.2,y+4.2,z+10.5),(x,y+4.2,z+12.6)],1.5,0,14,34,.55),ob,'x'); add(M,horn([(x-2.6,y+3.4,z+1.0),(x-5.8,y+4,z+4.6),(x-5.2,y+4.2,z+8.2)],1.5,0,14,28,.55),ob,'x'); bx(M,(x,y+1.8,z+1.2),(5.0,4.0,2.4),ob,None,.7); [add(M,horn([(x-1.8+.9*i,y+3.6,z+2),(x-2.0+1.0*i,y+3.9,z+6+1.2*sin(i*1.57)),(x-2.4+1.2*i,y+4.1,z+8.5+2*sin(i*.785))],.62,0,6,10,.8),ob,'x') for i in range(5)]; M.tube([(x+3.0,y+2.9,z+2),(x+4.6,y+3.0,z+5.2),(x+3.4,y+3.2,z+9.6),(x+.4,y+3.4,z+11.8)],[.10,.14,.10,.02],vi,'x',n=6); put(M,'ThroneDest','hall')
    MV['dshard']=[]
    for i in range(9): M=C.Mesh(); add(M,horn([(0,0,-.9),(0,0,0)],.42,0,5,5,.7),ob if i%3 else vi,'x'); add(M,horn([(0,0,-.9),(0,0,-1.6)],.42,0,5,4,1),ob if i%3 else vi,'x'); MV['dshard'].append(put(M,'DShard%d'%i,'hall'))
    x,y,z=SEAT['time']; M=C.Mesh(); nv=mat('t_robe2_top',(.050,.12,.30),.85); bx(M,(x,y+1.8,z+1.2),(5.2,4.0,2.4),nv,None,.4); bx(M,(x,y+3.4,z+4.5),(4.2,.8,7.5),nv,None,.5); [bx(M,(x+s*2.5,y+1.2,z+3.2),(.8,3.4,.6),dg,None,.25) for s in(-1,1)]; put(M,'ThroneTime','hall'); MV['tgear']=[]
    for i,(dx,dz,R_,n_,c) in enumerate(((0,8.5,5.4,28,dg),(5.6,4.2,2.6,14,g),(-5.2,12.8,2.9,16,g))): M=C.Mesh(); gear(M,(0,0,0),R_,c,n_,.7); MV['tgear'].append((put(M,'TGear%d'%i,'hall',(x+dx,y+4.4+.5*(i>0),z+dz)),(1,-2,-1.8)[i]))
# ================================================================ the void
def void():
    def wf(): p,(x,y,z)=_pos(); n=_noise(_v(x,y,_val('t')),.8,3,.5); return _mixc(n.step(.4,.7),_rgb('a',(.006,.005,.008)),_rgb('b',(.022,.016,.012))),n,None
    M=C.Mesh(); m=nodesmat('vd_water',wf,.09); m.node_tree.nodes['Bump'].inputs['Strength'].default_value=.12; MV['water']=m; M.cyl((0,0,-.2),260,.2,m,'x',n=64); put(M,'BlackWater','void',shadow=False)
    # columns of a temple that was never finished, far out in the dark
    M=C.Mesh(); r=random.Random(2); iv=mat('vd_stone',(.30,.25,.20),.8); g=dgold()
    for i in range(18): a=r.uniform(-1.4,1.4); R=r.uniform(26,90); h=r.uniform(8,30); x,y=sin(a)*R,cos(a)*R; lathe(M,(x,y,r.uniform(-2,14)),[(0,0),(1.3,.2),(1.5,.8),(1.2,1.4),(1.1,h),(1.6,h+.6),(1.7,h+1.4),(0,h+1.6)],iv,14); i%3==0 and M.tube([(x+cos(q)*2.6,y,h*.6+sin(q)*2.6) for q in[k*pi/12 for k in range(25)]],.14,g,'x',n=6)
    put(M,'Columns','void',shadow=False)
    MV['mem']=[]
    for i in range(5):   # panes of memory, filled with stills of this film once they exist
        f=W+'/mem%d.jpg'%i; M=C.Mesh(); m=bpy.data.materials.new('mem%d'%i); M.add([(-1,0,-1.25),(-.25,0,-1.5),(.8,0,-1.3),(1.05,0,-.2),(.85,0,1.2),(.1,0,1.5),(-.9,0,1.15),(-1.1,0,.1)],[[0,1,2,3,4,5,6,7]],m,'x'); 
        def fn():
            x,y,z=_attr('uv'); im=X.nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(f) if os.path.exists(f) else None; X.link(_v(x,z,0),im.inputs[0]); e=x*(1-x)*z*(1-z)*16; return (e*3).op('MINIMUM',1.)*_val('al',.9),_mixc(e.step(.0,.35)*.98,_rgb('edge',(1,.70,.28)),X(im.outputs[0])),_val('e',1.0)
        q=energy('memory%d'%i,fn); M.mats=[q]; o=put(M,'Memory%d'%i,'void',shadow=False); attr(o,'uv',[((v.x+1.1)/2.2,0,(v.z+1.5)/3.0) for v in M.v]); bpy.data.materials.remove(m); MV['mem'].append((o,q))
def gate():   # the door between the worlds: two kneeling giants and a ring of light
    g=dgold(); T_=MV['titan']; 
    for s in(-1,1): o=again(T_,'gate',(s*34,120,-30),s*-.55,3.3); o.data=o.data.copy(); o.data.materials[0]=mat('g_stone',(.74,.67,.56),.55); o.visible_shadow=False
    M=C.Mesh(); M.tube([(cos(a)*24,120,14+sin(a)*24) for a in[i*pi/40 for i in range(81)]],2.0,g,'x',n=12); M.tube([(cos(a)*27.5,121,14+sin(a)*27.5) for a in[i*pi/40 for i in range(81)]],.8,g,'x',n=8); [add(M,horn([(cos(a)*27.5,120,14+sin(a)*27.5),(cos(a)*35,120,14+sin(a)*35)],1.3,0,6,6,1),g,'x') for a in[i*pi/16 for i in range(32)]]; [M.ball((cos(a)*24,117.6,14+sin(a)*24),1.3,mat('a_flame',(1,.66,.24),.4,emit=2.2),'x') for a in[i*pi/6 for i in range(12)]]; put(M,'GateRing','gate',shadow=False)
def build():
    for f in(village,room,heaven,arena,ruin,hall,void,gate): q=time.time(); f(); print(f.__name__,round(time.time()-q,1),flush=True)
