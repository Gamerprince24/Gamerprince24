# 18. Cookbook

Inside `shots.py`. `KA` is the hero, `KE` stands for your enemy (`KE=AZ`, Azrael, or a new one; with `CAST=('AZ','VI')` in `film.py` for the people of older films). `x,y` where he stands, `ex,ey` where the enemy stands. Copy, then change numbers.

**A new film**
```
python tools/studio.py film10 new
# edit code/film10/script.py, then:
python tools/studio.py film10 voice ; python tools/studio.py film10 plan
# edit world.py, shots.py; after each shot:
python tools/studio.py film10 look .15,.55,.92 myshot
```

**A talking close shot**
```python
@sh(S_('k1')-.12)
def k1(t,u):
    scene(t); me(t,'stand',0,0,yaw=0)                        # place, light, body
    say(KA,t,'k1',sad=.2,wide=.15)                           # mouth follows the voice; the rest is feeling
    P(KA,'head',-.02,0,.10-.18*soft(u))                      # head turns a little while he speaks
    cu(KA,u,.44,.20,4.8,42,-.25,4.45,hand=.5)                # from .44 to .20 rad beside his nose, 4.8 away, lens 42
    lights(head(KA),.75,1,k=(1,.86,.7),r=(.45,.55,1))
```

**Two people talking.** Shot on A: camera near B's shoulder, A looks past the lens to B's side. Shot on B: camera on the *same side* of the line between them. Both keep moving a little in both shots.

**Walk into a shot**
```python
go(KA,t,ts,te,(0,-20),(0,-4)); face(KA,t); y=KA.location.y
shoot((1.5-.5*u,y+7.4,3.6),(-.1,y,4.2),36,hand=.8)           # goes backwards in front of him
```

**A blow**
```python
HIT=S_('@strike')+.28; MA_('HIT',HIT); HT['strike']=(HIT,'gold',4); BEATS.append((HIT,1.4))
q=t-HIT
me(t,track(t,[(HIT-.6,'guard'),(HIT-.3,'wind','o'),(HIT-.08,'wind'),(HIT,'punch','i'),(HIT+.5,'punch')]),x,y,yaw=yw((x,y),(ex,ey)),angry=1)
pose(KE,track(t,[(HIT,'guard'),(HIT+.05,'hurt','x'),(HIT+.5,'fly')])); body(KE,ex+14*max(0,q),ey,3*bump(q,0,.3,.4,.8),yaw=...)
p=tuple(fist(KA)); hit(t,HIT,p,G_,4.,1.1,GC)
shock(R2,t,HIT,(p[0],p[1],.3),22,.8); SG.burst(t,HIT,p,12,15,.2,80); PB.blast(t,HIT+.04,(p[0],p[1],.1),9,1.4,.8,24,cols=GDUST)
```

**Slow time before the blow:** use a bent clock for bodies and particles: `T_=t if t<a else a+(t-a)*.12 if t<b else a+(b-a)*.12+(t-b)`; the camera keeps `t`.

**Aura and awakening**
```python
k=ss(t,a,a+1.5); goldeyes(k); aeron_gold(t,k,3); MG.rise(t,(x,y,.1),7,12,.07,.35,k)
MARKS[0].set(t,(x,y,.12),5*k,spin=.3,open=k,al=k,flat=True)      # sign on the ground
mood(t,'starnight','stargold',k); shoot(...)
```

**Afterimages**
```python
for i in range(4):
    if 0<t-t0-.05*i<.35: ghost(i,lambda g,i=i:(pose(g,'fly'),put(g,*path(t0+.05*i),yaw=a)),.6-.13*i)
```

**Lightning around a body:** `arcs(t,tuple(chest(KA)),2.2,4,(1,.7,.25),n=4)`; between two points: `bolts(t,a,b,(1,.7,.25),n=2)`.

**Sound of it**
```python
swing(HIT-.05,.6,.30); P(suck(.4),HIT-.40,.9); rblast(HIT,.95,0,50,1.6); P(boom(3.4,38),HIT+.08,.9); P(rocks(2.4,60),HIT+.25,.3)
HUSH.append((A_,HIT-.06,HIT-.004,.0)); BIG.append(HIT)
```

**Many cameras** (when you cannot find a good angle): make a temporary shot list with the same moment from 8 angles, one row in the sheet, choose:
```python
i=int(u*7.99); a=i*pi/4; c=head(KA); shoot((c.x+sin(a)*8,c.y-cos(a)*8,3.2),tuple(c),34)      # look .06,.18,.31,.43,.56,.68,.81,.93 shotname
```

**Does the lens see the face?** Put this in `shots.py`, call it at the end of a shot during `dry`:
```python
def sees(p,q):   # name of the first thing between lens p and point q that will be drawn
    p,q=V(p),V(q); d=(q-p).normalized(); bpy.context.view_layer.update()
    for _ in range(40):
        ok,h,_n,_i,o,_m=SC.ray_cast(bpy.context.view_layer.depsgraph,p,d)
        if not ok or (h-p).length>(q-p).length: return None
        if not o.hide_render: return o.name
        p=h+d*.02
print(sees(cam.location,head(KA)))      # should be the person's own body, or None
```

**Distance of a blow:** `print((fist(KA)-chest(KE)).length)` at `HIT`. Move the attacker's end position nearer until it is under .5.

**One of thirty people:** `r=VI[i%7]; pose(r,alive('stand',t+i*1.3,r)); put(r,x,y,yaw=yaw,sc=r['sc']); face(r,t,wide=.4)`

**A place from an older film:** put its name in `USE` in `film.py`, call its scene function (`temple_`, `abyss_`, `hall9_` in `film9/moods9.py`) in your shot.

**A new mood:** copy the line `starnight` in `world.py`, change horizon and sun first, then the rest.

## The easy way (no studio, plain Blender)

`code/simple/lesson.py`: six ideas with explanations. `code/simple/hero_scene.py`: the real hero from `character/hero.blend`, poses, walking, face, camera cuts, a stone hall, a blast, in one file that runs in Blender's Scripting tab. An AI that cannot run Blender should write its scenes by rewriting PART 2 of that file.
