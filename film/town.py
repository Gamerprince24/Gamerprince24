"""Static fantasy town around a square at the origin; palace to the north (+Y)."""
import bpy, math, random
from chars import Mesh, mat, V, Matrix
ENV={}   # materials whose emission the film animates

def static(M,name):
    me=bpy.data.meshes.new(name); me.from_pydata(M.v,[],M.f); [me.materials.append(m) for m in M.mats]
    me.polygons.foreach_set('material_index',M.mi); me.polygons.foreach_set('use_smooth',M.sm)
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o

def xf(M,i0,loc,ang):
    R=Matrix.Translation(loc)@Matrix.Rotation(ang,4,'Z')
    for i in range(i0,len(M.v)): M.v[i]=R@M.v[i]

WALLS=[(.85,.68,.45),(.72,.42,.3),(.8,.77,.68),(.45,.58,.62),(.78,.5,.42),(.55,.62,.42),(.62,.5,.66)]
ROOFS=[(.42,.12,.08),(.16,.24,.4),(.3,.17,.1),(.15,.33,.28),(.38,.2,.36)]
def house(M,loc,ang,r,shop=None):
    i0=len(M.v); w=r.uniform(8,11); d=8; fl=r.choice([2,2,3]); h=4.6*fl; wi=ENV['win']
    wl=mat('wall%d'%(k:=r.randrange(7)),WALLS[k],.9); rf=mat('roof%d'%(k:=r.randrange(5)),ROOFS[k],.8); wd=mat('timber',(.16,.085,.045),.85); st=mat('stone',(.42,.4,.4),.95); fr=mat('frame',(.8,.76,.68),.7)
    M.box((0,0,h/2),(w,d,h),wl,'x',.08); M.box((0,0,.5),(w+.4,d+.4,1),st,'x',.1)
    if r.random()<.6:
        for x in(-w/2,0,w/2): M.box((x,-d/2-.02,h/2),(.35,.3,h),wd,'x',.04)
    for f in range(1,fl): M.box((0,-d/2-.05,4.6*f),(w+.3,.4,.4),wd,'x',.05)
    kind=r.randrange(3); H=r.uniform(4,6)
    if kind<2:   # gable, ridge along x or y
        q=[(-w/2-.8,-d/2-.9,h),(w/2+.8,-d/2-.9,h),(w/2+.8,d/2+.9,h),(-w/2-.8,d/2+.9,h)]
        rg=[(-w/2-.8,0,h+H),(w/2+.8,0,h+H)] if kind else [(0,-d/2-.9,h+H),(0,d/2+.9,h+H)]
        fs=[[0,1,5,4],[2,3,4,5],[1,2,5],[3,0,4],[3,2,1,0]] if kind else [[1,2,5,4],[3,0,4,5],[0,1,4],[2,3,5],[3,2,1,0]]
        M.add(q+rg,fs,rf,'x')
        if kind:
            for j in range(1,6): t=j/6; M.box((0,-(d/2+.9)*(1-t)-.03,h+H*t),(w+1.7,.25,.14),rf,'x',.03)
        else:
            M.cyl((0,-d/2-.95,h+H*.38),.8,.2,wi,'x',axis='Y',n=16)
    else: M.cyl((0,0,h+H/2),w*.82,H,rf,'x',r2=.4,n=4) ; xf(M,len(M.v)-8,(0,0,0),math.pi/4)
    M.box((w*.3,d*.15,h+H*.6),(1.1,1.1,H),st,'x',.06)
    for f in range(fl):
        for x in(-w*.3,w*.3) if f==0 or w<9 else (-w*.33,0,w*.33):
            if f==0 and shop: continue
            z=4.6*f+2.9; M.box((x,-d/2-.08,z),(1.9,.2,2.3),fr,'x',.05); M.box((x,-d/2-.14,z),(1.5,.16,1.9),wi,'x',.02); M.box((x,-d/2-.24,z),(.12,.06,1.9),fr,'x',0); M.box((x,-d/2-.24,z),(1.5,.06,.12),fr,'x',0)
            if f: M.box((x,-d/2-.4,z-1.4),(1.9,.6,.45),wd,'x',.05); [M.ball((x-.6+j*.4,-d/2-.45,z-1.08),.24,mat('fl%d'%(j%3),[(.8,.15,.2),(.9,.7,.15),(.75,.3,.7)][j%3],.8),'x') for j in range(4)]
    M.box((0,-d/2-.1,2.5),(2.3,.3,4.2),wd,'x',.06); M.box((0,-d/2-.2,2.4),(1.8,.24,3.7),mat('door%d'%(k:=r.randrange(3)),[(.3,.1,.07),(.1,.22,.28),(.28,.2,.08)][k],.7),'x',.05)
    if shop:
        c=[mat('aw_a_'+shop,{'bakery':(.75,.32,.2),'fruit':(.2,.5,.25),'cloth':(.35,.25,.6)}[shop],.8),mat('aw_b',(.9,.87,.78),.8)]
        n=8
        for i in range(n): M.box((-w/2+w/n*(i+.5),-d/2-1.5,4.5),(w/n,3.3,.16),c[i%2],'x',.03,rot=Matrix.Rotation(.3,4,'X'))
        for x in(-w*.32,w*.32): M.box((x,-d/2-.1,2.8),(2.2,.2,2.4),wi,'x',.03)
        M.box((0,-d/2-.35,6.4),(3.6,.25,1.4),wd,'x',.1); M.tube([(-.7,-d/2-.6,6.4),(0,-d/2-.6,6.6),(.7,-d/2-.6,6.4)],[.15,.32,.15],mat('bread',(.72,.4,.14),.7),'x')
    xf(M,i0,loc,ang)

def stall(M,loc,ang,col,goods):
    i0=len(M.v); wd=mat('timber2',(.3,.17,.08),.85); a=mat('st%.2f'%col[0],col,.8); b=mat('aw_b',(.9,.87,.78),.8)
    M.box((0,0,1.3),(5,1.8,2.4),wd,'x',.08); M.box((0,-.1,2.6),(5.4,2.3,.2),wd,'x',.05)
    for x in(-2.5,2.5):
        for y in(-1,1): M.box((x,y,3.2),(.2,.2,6.2),wd,'x',.03)
    for i in range(6): M.box((-2.5+i,0,6.3),(1,3.4,.16),a if i%2 else b,'x',.03,rot=Matrix.Rotation(.18,4,'X'))
    g=random.Random(int(col[0]*99))
    for i in range(18): M.ball((-2.2+(i%9)*.55,-.7+(i//9)*.6,2.9),.25,mat('g%d_%s'%(i%3,goods),{'fruit':[(.8,.12,.08),(.9,.55,.08),(.35,.6,.12)],'bread':[(.75,.42,.15),(.62,.32,.1),(.85,.6,.3)]}[goods][i%3],.55),'x',(1.1,1,.8))
    xf(M,i0,loc,ang)

def tree(M,loc,r):
    i0=len(M.v); s=r.uniform(.85,1.3); M.cyl((0,0,2.2*s),.45*s,4.4*s,mat('bark',(.18,.1,.06),.9),'x',r2=.3*s,n=8)
    for i in range(7):
        a=i*2.4; M.ball((math.sin(a)*1.4*s*(i>0),math.cos(a)*1.4*s*(i>0),(5.6+(i%3)*.9)*s),1.75*s,mat('leaf%d'%(i%3),[(.13,.3,.1),(.2,.38,.12),(.09,.24,.11)][i%3],.9),'x',(1,1,.85))
    M.cyl((0,0,.3),1.5,.6,mat('stone',(.42,.4,.4),.95),'x',n=8); xf(M,i0,loc,r.random()*6)

def lamp(M,loc):
    i0=len(M.v); k=mat('iron',(.04,.04,.05),.4,metal=.6)
    M.cyl((0,0,.3),.45,.6,k,'x',n=8); M.cyl((0,0,3.6),.13,6.6,k,'x',n=8); M.box((0,0,7.3),(.75,.75,1.0),ENV['lamp'],'x',.1); M.cyl((0,0,8),.75,.5,k,'x',r2=.05,n=4); M.cyl((0,0,6.75),.5,.14,k,'x',n=8); xf(M,i0,loc,0)

def palace(M,y):
    i0=len(M.v); w=mat('marble',(.82,.77,.68),.55); g=mat('gold',(1,.62,.12),.25,metal=.9); rf=mat('proof',(.12,.2,.42),.6); wi=ENV['win']; st=mat('stone2',(.6,.57,.53),.8)
    for i in range(6): M.box((0,-9-i*1.3,1.5-i*.27),(24-0*i,1.5+.01*i,3-.54*i),st,'x',.05)
    M.box((0,0,9),(34,14,18),w,'x',.2); M.box((0,0,18.4),(36,16,1),g,'x',.15); M.box((0,1,24),(18,11,11),w,'x',.2); M.box((0,1,29.8),(19.5,12.5,.9),g,'x',.15)
    M.ball((0,1,30),6.2,rf,'x',(1,1,1.1)); M.cyl((0,1,39),.35,7,g,'x',r2=.05); M.ball((0,1,37.4),.9,g,'x')
    for x in(-19,19,-11,11):
        b=abs(x)>15; H=27 if b else 22; R=3.6 if b else 2.2; yy=-3 if b else -4
        M.cyl((x,yy,H/2),R,H,w,'x',n=16); M.cyl((x,yy,H),R+.5,1,g,'x',n=16); M.cyl((x,yy,H+4.6),R+.7,8.4,rf,'x',r2=.05,n=16); M.ball((x,yy,H+9),.5,g,'x')
        for z in range(6,H-3,6): M.box((x,yy-R,z),(1.2,.4,2.6),wi,'x',.1)
    for i in range(6): x=-7.5+i*3; M.cyl((x,-8.2,8.5),.7,11,w,'x',n=14); M.cyl((x,-8.2,14),1,.5,g,'x',n=14); M.cyl((x,-8.2,3.2),1,.5,g,'x',n=14)
    M.box((0,-8,15),(20,4,1.4),w,'x',.1); M.box((0,-7.1,7.2),(5,.4,8.4),mat('pdoor',(.35,.13,.06),.6),'x',.1); M.box((0,-7.2,11.6),(5.6,.5,.4),g,'x',.05)
    for f in(6.5,13): 
        for x in(-14.5,14.5): M.box((x,-7.05,f),(2,.3,3.6),wi,'x',.1)
    for x in(-6,-2,2,6): M.box((x,-4.6,24.5),(1.8,.3,4.2),wi,'x',.1)
    for x in(-14.5,14.5): M.box((x,-7.4,10),(2.6,.14,3),mat('banner',(.5,.05,.09),.8),'x',0)
    xf(M,i0,(0,y,0),0)

def build():
    r=random.Random(11)
    ENV['win']=mat('win',(1,.62,.25),.4,emit=3); ENV['lamp']=mat('lampglow',(1,.7,.35),.4,emit=8); ENV['moon']=mat('moonm',(1,.86,.66),.9,emit=1); ENV['star']=mat('starm',(.9,.93,1),.5,emit=2)
    # cobbled ground
    g=mat('ground',(.4,.36,.33),.85); nt=g.node_tree; b=nt.nodes['Principled BSDF']; tc=nt.nodes.new('ShaderNodeTexCoord'); br=nt.nodes.new('ShaderNodeTexBrick'); nt.links.new(tc.outputs['Object'],br.inputs['Vector'])
    for k,v in {'Color1':(.36,.31,.27,1),'Color2':(.27,.24,.23,1),'Mortar':(.13,.115,.11,1),'Scale':.45,'Mortar Size':.025,'Brick Width':.9,'Row Height':.5}.items(): br.inputs[k].default_value=v
    nt.links.new(br.outputs['Color'],b.inputs['Base Color'])
    M=Mesh(); M.add([(-250,-250,0),(250,-250,0),(250,250,0),(-250,250,0)],[[0,1,2,3]],g,'x')
    sl=mat('slab',(.52,.47,.42),.8); dk=mat('slab2',(.3,.27,.29),.8)
    for R,m,z in((9,sl,.03),(8.3,dk,.05),(6.2,sl,.07),(1.6,dk,.09)): M.cyl((0,0,z-.05),R,.1,m,'x',n=48)
    for s in(-1,1): M.box((s*16.4,10,.15),(3,100,.3),sl,'x',.05)
    static(M,'Ground')
    M=Mesh(); P=math.pi/2
    for i,y in enumerate(range(-28,46,12)):
        house(M,(-23,y,0),P,r,'bakery' if i==3 else ('cloth' if i==1 else None)); house(M,(23,y+2,0),-P,r,'fruit' if i==4 else None)
    for x in(-27,-14.5,-2,10.5,23): house(M,(x,-44,0),math.pi,r)
    for x in(-32,-21,21,32): house(M,(x*1.35,52,0),0,r)
    for k in range(9): house(M,(-42-r.random()*6,-34+k*12,0),P,r); house(M,(42+r.random()*6,-34+k*12,0),-P,r)
    static(M,'Houses')
    M=Mesh(); wd=mat('timber',(.16,.085,.045),.85); st=mat('stone',(.42,.4,.4),.95); iv=[mat('leaf%d'%i,(.13,.3,.1),.9) for i in range(3)]; k=mat('iron',(.04,.04,.05),.4,metal=.6)
    # clock tower, seen over the west roofs
    x,y=-31,31; M.box((x,y,15),(8,8,30),mat('stone2',(.6,.57,.53),.8),'x',.2); M.box((x,y,30.5),(9.4,9.4,1),mat('gold',(1,.62,.12),.25,metal=.9),'x',.1); M.cyl((x,y,36),6.2,10,mat('proof',(.12,.2,.42),.6),'x',r2=.1,n=4)
    for ax,o in(('Y',(0,-4.1,0)),('X',(4.1,0,0))): M.cyl(V((x,y,25))+V(o),2.7,.3,ENV['win'],'x',axis=ax,n=28); M.cyl(V((x,y,25))+V(o)*.99,3.1,.24,k,'x',axis=ax,n=28)
    M.box((x-.0,y-4.3,25.9),(.22,.1,2.0),k,'x',0); M.box((x+.7,y-4.3,25),(1.5,.1,.22),k,'x',0)
    for i,yy in enumerate(range(-28,46,12)):
        for s in(-1,1):   # hanging signs, ivy, flower beds along the walls
            X=s*18.4; Y=yy+(2 if s>0 else 0)
            M.box((X-s*.9,Y+3.4,6.6),(2.2,.12,.12),k,'x',0); M.box((X-s*1.3,Y+3.4,5.7),(1.4,.14,1.2),wd,'x',.05); M.cyl((X-s*1.3,Y+3.32,5.7),.36,.06,mat('gold',(1,.62,.12),.25,metal=.9),'x',axis='Y',n=12)
            for j in range(16): M.ball((X+s*.35,Y-3.7+r.uniform(-.7,.7),r.uniform(.2,7.5)),r.uniform(.3,.6),iv[j%3],'x',(.45,1,1))
            M.box((X-s*.7,Y-1.9,.45),(.9,2.2,.7),st,'x',.08)
            for j in range(9): M.ball((X-s*(.45+.5*(j%2)),Y-2.8+j*.23,.98+.1*(j%3)),.21,mat('fl%d'%(j%3),[(.8,.15,.2),(.9,.7,.15),(.75,.3,.7)][j%3],.8),'x')
    for i in range(130):   # loose leaves and paving stones break up the ground
        a=r.uniform(0,6.28); R=r.uniform(9.5,34); X,Y=max(-14.6,min(14.6,R*math.cos(a))),R*math.sin(a); q=r.uniform(.12,.5)
        M.box((X,Y,.03),(q*1.7,q,.07),st if i%3 else iv[i%2],'x',.02,rot=Matrix.Rotation(r.uniform(0,3),4,'Z'))
    static(M,'Dressing')
    M=Mesh(); palace(M,58); static(M,'Palace')
    M=Mesh()
    stall(M,(11.5,16,0),-.5,(.72,.2,.16),'fruit'); stall(M,(-11.5,20,0),.5,(.2,.35,.65),'bread'); stall(M,(12.5,-13,0),-2.4,(.25,.5,.28),'fruit'); stall(M,(-12.5,-16,0),2.5,(.75,.5,.12),'bread'); stall(M,(-13.2,8,0),1.2,(.62,.3,.18),'bread')
    for p in((-14.5,30),(14.5,30),(-14.5,-24),(14.5,-26),(14.8,3),(-9,38),(9,38),(-26,41),(26,41)): tree(M,(*p,0),r)
    for p in((-13.5,14),(13.5,9),(-13.5,-7),(13.5,-7),(-7,30),(7,30),(-13.5,40),(13.5,40),(-7,-30),(7,-30)): lamp(M,(*p,0))
    wd=mat('timber2',(.3,.17,.08),.85); k=mat('iron',(.04,.04,.05),.4,metal=.6)
    for i in range(14):
        s=r.choice((-1,1)); x,y=s*r.uniform(13.5,15.5),r.uniform(-34,36)
        if i%2: M.cyl((x,y,.9),.7,1.8,wd,'x',n=12); [M.cyl((x,y,z),.74,.12,k,'x',n=12) for z in(.4,1.4)]
        else: M.box((x,y,.8),(1.6,1.6,1.6),wd,'x',.08)
    # fountain north of the square, bunting over the street
    st=mat('stone2',(.6,.57,.53),.8); wt=mat('water',(.15,.4,.55),.08); F=(0,26)
    M.cyl((*F,.6),4.4,1.2,st,'x',n=24); M.cyl((*F,1.12),4,.2,wt,'x',n=24); M.cyl((*F,2.2),.6,3,st,'x',n=12); M.cyl((*F,3.7),2,.5,st,'x',r2=2.3,n=20); M.cyl((*F,3.98),1.9,.1,wt,'x',n=20); M.ball((*F,5),.7,mat('gold',(1,.62,.12),.25,metal=.9),'x')
    for y,z in((12,13),(34,14),(-20,13)):
        pts=[(-18+36*i/24,y,z-3.2*(1-((i-12)/12)**2)) for i in range(25)]; M.tube(pts,.05,k,'x',n=4)
        for i,p in enumerate(pts[1:-1]):
            if i%2: M.ball((p[0],p[1],p[2]-.3),.2,ENV['lamp'],'x')
            else: M.add([(p[0]-.5,y,p[2]),(p[0]+.5,y,p[2]),(p[0],y,p[2]-1.1)],[[0,1,2]],mat('fl%d'%(i//2%3),(1,1,1)),'x')
    static(M,'Props')
    M=Mesh()
    for R,h,c in((230,52,(.16,.17,.27)),(180,30,(.1,.13,.17))):
        m=mat('mt%d'%R,c,1); n=70; vs=[]
        for i in range(n): a=2*math.pi*i/n; vs+=[(math.sin(a)*R,math.cos(a)*R,-1),(math.sin(a)*(R+25),math.cos(a)*(R+25),h*r.uniform(.35,1))]
        M.add(vs,[[2*i,2*((i+1)%n),2*((i+1)%n)+1,2*i+1] for i in range(n)],m,'x')
    static(M,'Mountains')
    M=Mesh()
    for i in range(420):
        a,e=r.uniform(0,6.28),r.uniform(.15,1.4); d=V((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)))*480; q=r.uniform(.4,1.1); M.add([d+V(o)*q for o in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))],[[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]],ENV['star'],'x')
    static(M,'Stars')
    M=Mesh(); b=__import__('bmesh').new(); __import__('bmesh').ops.create_uvsphere(b,u_segments=64,v_segments=32,radius=24); M.bm(b,ENV['moon'],'x',True); cr=ENV['crater']=mat('craterm',(.8,.66,.5),.9,emit=.8)
    for i in range(11):
        a,b2,q=r.uniform(0,6.28),r.uniform(.1,.85),r.uniform(1.6,4.6); d=V((math.cos(a)*b2,-math.sqrt(1-b2*b2),math.sin(a)*b2)); j=len(M.v); M.cyl((0,0,0),q,.2,cr,'x',n=18); R=d.to_track_quat('Z','Y').to_matrix().to_4x4()
        for v in range(j,len(M.v)): M.v[v]=d*23.7+R@M.v[v]
    o=static(M,'Moon'); o.location=(34,300,142); o.visible_shadow=False
    M=Mesh(); cm=ENV['cloud']=mat('cloudm',(.8,.55,.55),1,emit=.25); r=random.Random(3)
    for a,e,q in((-.62,.36,1.1),(-.3,.62,.8),(.52,.3,1.2),(.9,.55,1),(-1.2,.5,1.2),(2.4,.5,1.2),(3.4,.45,1.3),(4.2,.6,1),(.12,.86,.9)):
        c=V((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)))*270; u=V((math.cos(a),-math.sin(a),0))
        for i in range(11): t=(i-5)/5; M.ball(c+u*t*34*q+V((0,0,r.uniform(-1,5)*(1-t*t)*q)),(4+8*(1-t*t)*r.uniform(.6,1.1))*q,cm,'x',(1.15,1,.62))
    static(M,'Clouds')
    for o in bpy.context.scene.objects:
        if o.name in('Clouds','Stars','Mountains'): o.visible_shadow=False
