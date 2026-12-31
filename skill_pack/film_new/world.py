# A PLACE: built once, before the first picture. Runs inside film.py, so every material and building helper of the older films is at hand.
# Rules: 1 unit = 1 Roblox stud, characters are about 5 high, the hero looks along -Y, the action is near (0,0,0).
# Layers, near to far: something small to touch | something to stand on | something tall | something enormous | the sky.
import bmesh
_keep=dict(globals())   # two helpers share the name put(): one places a person, one places a building. people get theirs back at the end
from world9 import *
from world9 import _pos,_nz,_v,_noise,_voro,_attr,_val,_rgb,_mixc,_facing
PLACE_='starhole'
def ground_h(x,y): r=math.hypot(x,y); return -.05+(max(0,r-15)*.12)**1.5*(1+.4*sin(math.atan2(y,x)*3))+.10*sin(x*.6)*sin(y*.5)*(r>9)
def starhole():
    q=random.Random(7)   # always seed: the place must be the same on every machine and in both renderers
    # --- a painted material: colour, height for bumps, light. _val('lit') is a dial that shots can turn with setm()
    def stone():
        p,(x,y,z)=_pos(); n=_noise(p,.35,6,.6); f=_noise(p,4.,4); cr=_voro(p,.42,'DISTANCE_TO_EDGE'); ck=1-cr.step(.0,.035); r_=(x*x+y*y)**.5
        c=_mixc(n.step(.3,.7),_rgb('a',(.10,.11,.16)),_rgb('b',(.27,.28,.36))); c=_mixc(f*.35,c,_rgb('d',(.05,.05,.09))); c=_mixc(ck*.9,c,_rgb('k',(.015,.015,.025)))
        near=1-r_.step(.0,16.); e=ck*near*(_val('lit',0.)+.15)*3.; return _mixc((ck*near*_val('lit',0.)).op('MINIMUM',1.),c,_rgb('g',(1,.55,.12))),n*.6+f*.25-ck*1.2,e
    MV['starm']=m=nodesmat('n_floor',stone,.8)
    n=97; X_,Y_=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,n)); X_=np.sign(X_)*np.abs(X_)**1.8*150; Y_=np.sign(Y_)*np.abs(Y_)**1.8*150   # small squares where people stand, big ones far away
    sheets('NGround',PLACE_,[(x,y,ground_h(x,y)) for x,y in zip(X_.ravel(),Y_.ravel())],[[j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i] for j in range(n-1) for i in range(n-1)],m)
    wh=oldmarble('n_white',(.62,.62,.72),(.42,.43,.55),(.16,.16,.22),(.90,.62,.25)); w2=oldmarble('n_white2',(.40,.41,.52),(.30,.31,.42),(.12,.12,.18),(.85,.55,.22)); g=gold8(); rn=runeglow('n_runes',(1,.62,.18),(1,.07,.012)); MV['starr']=rn
    # --- a ring of broken columns: one shape is never copied with the same height, chips and turn
    for i in range(12):
        a=2*pi*(i+.5)/12; h=(15,6,15,11,3.5,15,8,15,5,13,15,4)[i]; M=C.Mesh(); column6(M,h,wh,w2,q,0,h==15,.8); M.tube([(cos(b)*1.36,sin(b)*1.36,1.9) for b in[pi*j/10 for j in range(21)]],.13,g,'x',n=6)
        if math.sin(a)>-.8: put(M,'NCol%d'%i,PLACE_,(cos(a)*17,sin(a)*17,0),a)   # the two in front would stand on the lens
    # --- rubble, all of it real geometry, none of it where the camera likes to be
    M=C.Mesh()
    for i in range(90):
        a=q.uniform(0,6.28); r=q.uniform(7,30); s=q.uniform(.12,.55)*(1 if r<14 else 2.2); rock(M,(cos(a)*r,sin(a)*r,ground_h(cos(a)*r,sin(a)*r)+s*.3),s,q,(wh,w2)[i%2],.6)
    put(M,'NRubble',PLACE_)
    # --- an altar, and something enormous behind it: half a stone ring, forty high, standing in the hill
    M=C.Mesh(); lathe(M,(0,4,0),[(0,.9),(1.5,.9),(1.7,.7),(1.25,.55),(1.25,.2),(2.3,.15),(2.5,-.1)],wh,40); lathe(M,(0,4,0),[(1.27,.34),(1.34,.40),(1.27,.46)],g,40); put(M,'NAltar',PLACE_)
    M=C.Mesh(); [bx(M,(cos(b)*30,62,sin(b)*30+4),(6.4,5,7.6),(wh,w2)[j%2],RY(-b+pi/2)@RY(pi/2),.35) for j,b in enumerate(np.linspace(-.1,2.35,14))]; put(M,'NGiant',PLACE_)
    M=C.Mesh(); [bx(M,(cos(b)*26,59.4,sin(b)*26+4),(.6,.4,3.2),rn,RY(-b),.05) for b in np.linspace(.1,2.2,12)]; put(M,'NGiantRunes',PLACE_,shadow=False)
    # --- the star: a cut stone that is only light
    def cut():   # every facet looks another way, so every facet gets its own brightness, and it changes as the stone turns. one even glow would look like cardboard
        p,_=_pos(); e_=X.nt.nodes.new('ShaderNodeSeparateXYZ'); X.nt.links.new(X.nt.nodes.new('ShaderNodeNewGeometry').outputs['Normal'],e_.inputs[0]); nx,ny,nz_=[X(o_) for o_ in e_.outputs]; k=(nx*.62-ny*.45+nz_*.64)*.5+.5; f=_noise(p,2.6,4,1.2); v=1-(f-.5).abs().step(.0,.045); k=k+(f-.5)*.30
        return _mixc(k.step(.72,.98),_mixc(k.step(.15,.72),_rgb('a',(.16,.018,.004)),_rgb('b',(.95,.26,.025))),_rgb('c',(1,.80,.42))),None,k.step(.10,1.)*1.7+v*.9+.10
    b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=2,radius=1.); [setattr(v_,'co',v_.co*q.uniform(.86,1.10)) for v_ in b.verts]; M=C.Mesh(); M.bm(b,nodesmat('n_star',cut,.18,.3),'x'); o=put(M,'NStar',PLACE_,(0,4,2.6),shadow=False); o.scale=(.62,.62,.95); o.rotation_mode='XYZ'; MV['star']=o
starhole(); build_put=put; globals().update({k:_keep[k] for k in('put',)})
# THE LIGHT OF THE PLACE. (horizon, middle, top, nebula colour, how much nebula, stars, sky strength, sun direction, sun strength, sun colour)
MD.update(starnight=((.30,.20,.42),(.10,.10,.26),(.020,.026,.085),(.55,.25,.80),1.,.9,.70,(.95,.35,.6),1.5,(.62,.70,1)),
          stargold=((1,.52,.22),(.34,.16,.26),(.050,.035,.10),(1,.55,.25),1.,.6,.85,(.95,.35,.6),1.7,(1,.74,.50)))
