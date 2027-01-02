"""The places of Episode 7. hall9 is the fortress; battle is the plain of Episode 5, and in its middle now lies the courtyard: a round floor somebody laid before there were demons, with the kings of the abyss standing round it. throne is Seraphiel's hall from Episode 1, which gets its window. heaven and war are what Aeron remembers."""
from world11 import *
from world11 import _img
from world10 import *
from world10 import bh,battle,hall10
from world5 import throne
from world4 import nodesmat,_pos
from stage import _v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing,energy,grid,attr
import numpy as np
CYR=31.
def court12():
    o=bpy.data.objects['B10Land']; n=len(o.data.vertices); co=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',co); co=co.reshape(-1,3); r=np.hypot(co[:,0],co[:,1]); k=np.clip((CYR+1.5-r)/3,0,1); co[:,2]=co[:,2]*(1-k)-.75*k; o.data.vertices.foreach_set('co',co.ravel()); o.data.update()
    for o in SETS['battle']:   # the small stones that used to lie here
        if o.name.startswith('B10Rocks'):
            n=len(o.data.vertices); co=np.empty(n*3,np.float32); o.data.vertices.foreach_get('co',co); co=co.reshape(-1,3); r=np.hypot(co[:,0],co[:,1]); co[r<CYR+.5,2]-=40; o.data.vertices.foreach_set('co',co.ravel()); o.data.update()
    q=random.Random(712); gm=MV['bgr']; st,s2,ed=[bpy.data.materials[n] for n in('b10_stone','b10_stone2','b10_edge')]; M=C.Mesh(); N=C.Mesh()
    def block(R0,R1,a0,a1,z,m,th=.9,k=4):   # a stone cut to lie in a circle
        P=[]; e=.07
        for (r_,zz) in((R0+e,z-th),(R0,z-.10),(R0+.10,z),(R1-.10,z),(R1,z-.10),(R1-e,z-th)):
            d=e/max(1.,r_); P+=[(cos(a)*r_,sin(a)*r_,zz) for a in[a0+d+(a1-a0-2*d)*i/k for i in range(k+1)]]
        F=[[j*(k+1)+i,j*(k+1)+i+1,(j+1)*(k+1)+i+1,(j+1)*(k+1)+i][::-1] for j in range(5) for i in range(k)]; F+=[[j*(k+1) for j in range(6)],[j*(k+1)+k for j in range(6)][::-1]]; m.add(P,F,gm,'x')
    M.add([(cos(i*pi/16)*2.6,sin(i*pi/16)*2.6,.02) for i in range(32)]+[(cos(i*pi/16)*2.66,sin(i*pi/16)*2.66,-.9) for i in range(32)],[list(range(32))]+[[i,i+32,(i+1)%32+32,(i+1)%32] for i in range(32)],gm,'x')
    R_=[2.72,5.4,8.6,12.2,16.2,20.6,25.4,30.6]
    for j in range(7):
        n=(8,12,16,20,26,32,38)[j]
        for i in range(n):
            a0=2*pi*i/n+j*.17; lost=j>3 and q.random()<(.0,0,0,0,.08,.16,.30)[j]
            if not lost: block(R_[j]+.05,R_[j+1]-.05,a0,a0+2*pi/n,.02-(.0 if j<4 else q.choice((0,0,.05,.12)))-(.10 if j in(2,5) else 0),M)
    for R0,w in((8.45,.10),(12.3,.10),(20.45,.14)): M.tube([(cos(a)*R0,sin(a)*R0,.0) for a in np.linspace(0,2*pi,97)],w,ed,'x',n=5)
    put(M,'C12Floor','battle')
    # black glass pillars that somebody broke, at the rim
    for i in range(11):
        a=2*pi*i/11+.22; r_=34.5+1.2*sin(i*2.3); x,y=cos(a)*r_,sin(a)*r_; h=(5,11,3.2,8,14,4)[i%6]; nn=6
        if abs(x)<8 and y<0: h=2.4
        pr=[(2.3,-1),(2.3,.5),(1.7,.9),(1.35,1.6),(1.25,h)]; vs=[(x+cos(2*pi*k/nn+i)*a_,y+sin(2*pi*k/nn+i)*a_,z) for a_,z in pr for k in range(nn)]; vs[-nn:]=[(vx,vy,vz+q.uniform(-.9,1.1)) for vx,vy,vz in vs[-nn:]]; N.add(vs,[[j*nn+k,j*nn+(k+1)%nn,(j+1)*nn+(k+1)%nn,(j+1)*nn+k] for j in range(4) for k in range(nn)]+[[4*nn+k for k in range(nn)]],st,'x')
        [rock(N,(x+q.uniform(-4,4),y+q.uniform(-4,4),.2),q.uniform(.4,1.1),q,s2,.7) for _ in range(3)]
    put(N,'C12Pillars','battle')
    # the kings. eight of them, standing, looking at whoever stands in the middle
    c=next(o for o in SETS['battle'] if o.name.startswith('B10ColK')); MV['kings']=[]
    for i in range(8):
        a=pi/2+2*pi*(i+.5)/8; r_=62.+5*(i%2); x,y=cos(a)*r_,sin(a)*r_
        if y<-50: continue
        o=c.copy(); o.name='C12King%d'%i; SC.collection.objects.link(o); o.location=(x,y,-3.); o.rotation_mode='XYZ'; o.rotation_euler=(0,.04*sin(i*2),a-pi/2); o.scale=(.72,.72,.72*(1 if i!=3 else .8)); SETS['battle'].append(o); MV['kings'].append(o)
def window12():   # at the far end of the hall: a window as high as a tower, and behind it nothing but morning
    g=bpy.data.materials['t5_gold']; w=bpy.data.materials['t5_white']; Y=-71.; W_,H_=17.,38.; M=C.Mesh()
    def out(q,k=1.): return (cos(q)*W_*k,H_-W_*.35+sin(q)*W_*1.25*k)
    def gf(): x,y,z=_attr('uv'); v=_voro(_v(x*9,y*9,1),1.,'DISTANCE_TO_EDGE'); n=_noise(_v(x*2.0,y*1.5-_val('t')*.02,_val('t')*.03),1.4,6,1.); r_=((x)*(x)+(y-1.1)*(y-1.1))**.5; c=_mixc((n*1.3-.1).step(.25,.85),_rgb('a',(.36,.58,.95)),_rgb('b',(1,.90,.66))); c=_mixc((1-r_*.9).step(.0,.9),c,_rgb('s',(1,.95,.82))); return z*0+1.,c,(.62+(1-r_).op('MAXIMUM',0.)*1.0+(1-v.step(.0,.03))*.0)*_val('e',1.)
    m=energy('w12_glass',gf); m.surface_render_method='DITHERED'; MV['glass12']=m; P=[(0,Y,20)]+[(-W_,Y,1.5),(W_,Y,1.5)]+[(out(q)[0],Y,out(q)[1]) for q in np.linspace(0,pi,25)]; sheets('W12Glass','throne',P,[[0,i,i+1] for i in range(2,27)]+[[0,27,1],[0,1,2]],m,[(x/W_,z/30,0) for x,_,z in P],False,False)
    for k,wd in((1.02,.95),(1.10,.40)): M.tube([(-W_*k,Y+.6,0),(-W_*k,Y+.6,H_-W_*.35)]+[(out(q,k)[0],Y+.6,out(q,k)[1]) for q in np.linspace(pi,0,27)]+[(W_*k,Y+.6,H_-W_*.35),(W_*k,Y+.6,0)],wd,(w,g)[k>1.05],'x',n=8)
    for x in(-10.2,-3.4,3.4,10.2): h=H_-W_*.35+W_*1.25*math.sqrt(max(0,1-(x/W_)**2)); M.tube([(x,Y+.5,0),(x,Y+.5,h)],.42,w,'x',n=8); M.tube([(x,Y+.95,0),(x,Y+.95,h)],.13,g,'x',n=5)
    for z in(9,18,27): M.tube([(-W_,Y+.5,z),(W_,Y+.5,z)],.26,g,'x',n=6)
    c=(0,H_-1.5)
    for R0,wd in((9.5,.55),(6.8,.25),(3.0,.35)): M.tube([(c[0]+cos(a)*R0,Y+.8,c[1]+sin(a)*R0) for a in np.linspace(0,2*pi,49)],wd,g,'x',n=7)
    [M.tube([(c[0]+cos(a)*3.0,Y+.8,c[1]+sin(a)*3.0),(c[0]+cos(a)*9.5,Y+.8,c[1]+sin(a)*9.5)],.20,g,'x',n=5) for a in np.arange(14)*pi/7]
    for s in(-1,1): bx(M,(s*(W_+9),Y,30),(15.5,2.,64),w,None,.3); [add(M,horn([(s*(W_+1.5),Y+1.2,14+3*i),(s*(W_+6+.6*i),Y+1.6,19+3.4*i),(s*(W_+9.5-.6*i),Y+2.,27+3.8*i)],1.0,0,7,14,.6),(g,w)[i%2],'x') for i in range(6)]
    bx(M,(0,Y,62),(2*W_+4,2.,12),w,None,.3); bx(M,(0,Y+2.5,.6),(2*W_+3,5,1.2),w,None,.2); put(M,'W12Frame','throne')
def build12():
    SETS['wood']=[]; MV['wtrees']=[]; MV['seat']=(0,0,0)
    for f in(hall9,hall10,throne,window12,heaven,heaven6,heaven11,war11,battle,court12): q=time.time(); f(); print(f.__name__,round(time.time()-q,1),flush=True)
