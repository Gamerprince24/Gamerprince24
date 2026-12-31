# 19. Reference: every function in the studio

Made automatically from the code. `name(arguments)`: what the comment in the code says. Read the function itself before using it for the first time.

## Characters: meshes, faces, skeleton

### film/chars.py
Rigged R6 block characters. 1 unit = 1 stud, feet at z=0, facing -Y.
- `mat(name, col, rough=0.6, emit=0, metal=0, alpha=1, sheen=0)`
- **class Mesh** Accumulates parts into one skinned mesh.
  - `Mesh.__init__()`
  - `Mesh.slot(m)`
  - `Mesh.add(vs, fs, m, w, smooth=False)`
  - `Mesh.bm(bm, m, w, smooth=False)`
  - `Mesh.box(c, d, m, w, bev=0.06, zcuts=0, rot=None, taper=1)`
  - `Mesh.cyl(c, r, h, m, w, axis='Z', r2=None, n=20, smooth=False)`
  - `Mesh.ball(c, r, m, w, sc=(1, 1, 1))`
  - `Mesh.tube(pts, rad, m, w, n=8, flat=1, up=None, smooth=True)`: Swept tube; rad is a number or list; flat squashes along the outward normal `up(p)`.
  - `Mesh.flat(poly, y, m, w)`
  - `Mesh.key(name, rng, fn)`
- `_limb(z, up, lo)`
- `_shell(az, el, off)`: Point on a rounded-box shell around the head. az 0 = front (-Y).
- `hair_messy(M, m, seed=4, long=1.0)`
- `hair_simple(M, m, kind, seed)`
- `face(M, eye=(0.12, 0.13, 0.16), sleepy=0, brow=(0.02, 0.02, 0.025), glow=0, W=None)`
- `make(name, skin=(0.8, 0.55, 0.42), top=(0.2, 0.3, 0.6), pants=(0.1, 0.1, 0.14), shoe=(0.05, 0.05, 0.06), hair='short', haircol=(0.05, 0.03, 0.02), eye=(0.1, 0.12, 0.16), extra=None, seed=0, sleeve=1, sleepy=0, glow=0, bulk=1, brow=None, skinrough=0.5, eyemat=None, tails=False)`
- `cross(M, c, h, m, bone, axis='Y', t=0.03)`
- `tailw(S)`: cloth weight: torso -> tail -> tip, blended
- `sheet(M, pts, th, m, w, rows=9)`: cloth panel: quad (x0,x1 top)-(x0,x1 bottom) hanging behind/around the legs
- `hero_extra(M)`
- `hero()`
- `mayor()`
- `bully()`
- `baker()`
- `king()`
- `npc(i)`

### film/pose.py
How the block people move. Shared by every film.
- `P(r, b, x=0, out=0, z=0)`
- `arms(r, l=(0, 0, 0), rr=(0, 0, 0), el=0, er=0)`
- `legs(r, l=0, rr=0, kl=0, kr=0)`
- `lift(r, z)`
- `face(r, t=None, **k)`
- `put(r, x, y, z=0, dir=None, yaw=None, sc=None)`
- `idle(r, t, amp=1)`
- `walk(r, ph, amp=0.55)`
- `run(r, ph)`
- `laugh(r, t)`
- `cheer(r, t)`
- `cower(r, t)`
- `droop(r, t)`

### film2/cast2.py
The people of the second film. Same rig as chars.py, everybody a different person: own body, hair, hat, clothes, trade.
- `belt(M, z=2.12, m=None, b=None, w=2.08)`
- `cuffs(M, m, z=2.42, b=1.0, h=0.2)`
- `boots(M, m, h=0.8, trim=None)`
- `collar(M, m, h=0.24, r=0.62)`
- `buttons(M, m, n=4, x=0, z0=3.6, y=-0.55, st=0.34)`
- `ears(M, sk)`
- `nose(M, sk, r=0.085)`
- `blush(M, c=(0.95, 0.32, 0.28))`
- `belly(M, m, r=0.95, z=2.75)`
- `skirt(M, m, h=1.75, r=1.62, trim=None, n=18)`: pleated, hangs from the waist
- `glasses(M, m=None)`
- `beard(M, m, L=0.6, w=0.5, seed=1)`
- `stache(M, m, curl=0, w=0.34)`
- `hairdo(M, m, kind, seed=0)`: strands laid over the skull, so no two heads match
- `book(M, c, col, b='torso', rot=None)`
- `scarf(M, m, r=0.2)`
- `brim(M, m, r=1.0, z=0.6, tilt=0, h=0.45, top=0.5, band=None)`
- `hero()`
- `mayor()`: powdered wig, monocle, belly, ermine and far too much gold
- `bully()`: green mohawk, broken nose, fur vest, more muscle than sense
- `baker()`: a round man in love with bread
- `king()`: a crowned colossus of cracked black plate, curved horns, chains, a burning heart
- `_bard(M, n, h, sk)`
- `_florist(M, n, h, sk)`
- `_gran(M, n, h, sk)`
- `_scholar(M, n, h, sk)`
- `_merchant(M, n, h, sk)`
- `_fish(M, n, h, sk)`
- `_guard1(M, n, h, sk)`: tall, visor, tower shield, halberd
- `_guard2(M, n, h, sk)`: round, kettle hat, sausage in the belt
- `_captain(M, n, h, sk)`
- `_pirate(M, n, h, sk)`
- `_monk(M, n, h, sk)`
- `_lumber(M, n, h, sk)`
- `_miner(M, n, h, sk)`
- `_raincoat(M, n, h, sk)`
- `_lady(M, n, h, sk)`
- `_farmer(M, n, h, sk)`
- `_balloon(M, n, h, sk)`
- `_prince(M, n, h, sk)`
- `_propeller(M, n, h, sk)`
- `_frog(M, n, h, sk)`
- `npc(i)`

### film3/cast3.py
The people of the third film. The hero is untouched (cast2.hero); everybody else is new: his older self, Jake, the Mayor, the Baker, twenty citizens of the sky town.
- `gear(M, c, r, m, b, axis='Y', n=8, t=0.08)`
- `add(M, q, m, w)`
- `_sq(a, b, e=2.8)`
- `plate(M, c, R, az, el, m, w, trim=None, n=22, k=8)`: lame: a patch of a rounded shell, az 0 faces the viewer
- `sleeve(M, c, R, z, m, w, flare=0, trim=None, n=28)`: rounded tube over a square limb, z: (top, bottom), flares upwards
- `cuirass(M, a, b, tr, g)`: breastplate with a keel, ribs of steel under it
- `scarline(M, grow)`: over the left eye. grow: hidden inside the head until the 'scar' key draws it
- `hero()`
- `king()`
- `mayor()`: Lord Mayor of the clock town: thin moustache, tall clockwork hat, emerald tails, never on time
- `bully()`: Jake: a walking bonfire who knows everybody is looking
- `baker()`: Rosa: strong arms, warm heart, sparks in the oven gloves
- `goggles(M, m, z=0.42, up=0)`
- `pilot(M, n, h, sk)`
- `tinker(M, n, h, sk)`
- `lamplighter(M, n, h, sk)`
- `porter(M, n, h, sk)`
- `sailor(M, n, h, sk)`
- `dame(M, n, h, sk)`
- `miner(M, n, h, sk)`
- `student(M, n, h, sk)`
- `sweep(M, n, h, sk)`
- `cook(M, n, h, sk)`
- `automaton(M, n, h, sk)`: a brass citizen, wound up every morning
- `postman(M, n, h, sk)`
- `witch(M, n, h, sk)`
- `bunny(M, n, h, sk)`
- `raincoat(M, n, h, sk)`
- `propkid(M, n, h, sk)`
- `npc(i)`

### film4/cast4.py
The people of the fourth film. Kael is the permanent hero (cast2.hero), given eyes that can light up; his mother, his father, the champion, the four gods and the village are new.
- `eyelit(M, s0=1)`: a second pair of eyes with no pupils, asleep inside the skull until the 'lit' key brings them forward
- `hero()`
- `locks(M, m, pts, r0, n=8, flat=0.6, b='head')`
- `vein(name, col, e)`
- `zblend(name, a, b, z0, z1, e=0, sheen=0)`: colour runs with height on the body
- `mouthfwd(M, d)`: a mouth has to be seen through a beard
- `tattoo(M, pts, m, b, w=0.03)`
- `mother()`
- `father()`: the first one. The same hair, the same eyes, a red sash her hands made; no crown at all
- `champion()`
- `war()`
- `starcloth(name, base, neb, e=1.0)`: night sky worn as a dress
- `destruction()`
- `timegod()`
- `judgment()`
- `_straw(M, z=0.55, r=1.15, c=(0.78, 0.6, 0.3))`
- `_poncho(M, c, c2)`
- `farmer(M, h, sk)`
- `carrier(M, h, sk)`
- `elder(M, h, sk)`
- `smith(M, h, sk)`
- `washer(M, h, sk)`
- `hunter(M, h, sk)`
- `girl(M, h, sk)`
- `boy(M, h, sk)`
- `folk(i)`
- `titan(m)`

### film5/cast5.py
The people of FALLEN STAR. Aeron is the permanent hero (cast4.hero), given marks that can light up along his arms; Lyra, the soldier of heaven, Seraphiel and the village are new.
- `markm()`
- `markings(M)`
- `hero()`
- `feather(name, base, tipc, glowc, e=0.0)`
- **class Wings** origin in body space, one mirrored pair. spread 0 folded .. 1 open; flap in radians, up is positive; scale; lost: share of feathers torn from the right one
  - `Wings.__init__(name, m, seed=1, lost=0.0, at=(0.42, 0.62, 3.62), size=1.0, tilt=0.0, shadow=True)`
  - `Wings.bones(f, side)`: shoulder, elbow, wrist, fingertip
  - `Wings.set(r, t, spread=1.0, flap=0.0, lag=0.0, g=0.0, e=2.4, mat4=None, ruffle=1.0)`
  - `Wings.sparks(n)`
- `lyra()`
- `soldier()`
- `seraphiel()`
- `_vest(M, c, n='v')`
- `fruiter(M, h, sk)`
- `potter(M, h, sk)`
- `shepherd(M, h, sk)`
- `granny(M, h, sk)`
- `carpenter(M, h, sk)`
- `kidsword(M, h, sk)`
- `kidwheel(M, h, sk)`
- `folk(i)`

### film6/cast6.py
New in Episode 2: Azrael, angel of war, and the wings and the sword that go with him. Aeron, Lyra, Seraphiel, the soldier and the village are film5/cast5.py, unchanged.
- `flamewing(name, cols=((0.22, 0.004, 0.003), (0.95, 0.022, 0.004), (1, 0.14, 0.012), (1, 0.6, 0.2)))`: a feather that never stops burning: its edge is torn by fire, its rib is white hot
- `redlit(M)`: the same second pair of eyes, but his burn red
- `firewings(name, m, seed, size, tilt, at)`: the arm of the wing burns too, in moving bands
- `azrael()`
- `warblade()`: taller than the man who carries it. grip at the origin, point up +Z; the edge burns, the middle is written on

### film7/cast7.py
The people of ONE MORE NIGHT TOGETHER. Niko is the channel's permanent hero (cast2.hero: same skull, face, eyes, hair, headphones) in his New Year clothes; Mira, Theo, Lio, all four at eight years old, and the people of Everlight are new.
- `ring(M, x, y, z, a, b, r, m, w, n=6, wob=0.0)`
- `sq(M, x, y, z, a, b, r, m, w, n=6, wob=0.0, k=0)`: a ring round a square limb
- `folds(M, m, arms_=True, legs_=False)`: cloth that has been worn: ridges where it bends
- `sneaks(M, acc)`
- `front(M, m, w=0.62, y=-0.03, d=1.16, z=3.02, h=2.06)`
- `back(M, m)`
- `pack(M, m, m2, b, sc=1.0)`
- `crew(M, m, r=0.1)`
- `cap(M, m, front_=0.52, drop=1.0, off=0.06)`
- `lashes(M, m, k=1.0)`
- `lid(M, m)`
- `knit(M, m, w=0.9, z0=2.15, z1=3.85, y=-0.555)`
- `two_back(S, x)`: weight of a loose end: hangs from the neck, swings on the tail bones
- `headN(M)`: exactly the head he always has
- `niko()`
- `kid_niko()`
- `headM(M, kid=0)`
- `mira()`
- `kid_mira()`
- `headT(M, kid=0)`
- `theo()`
- `kid_theo()`
- `headL(M, kid=0)`
- `lio()`
- `kid_lio()`
- `towns(i)`
- `camera7(m=None)`
- `add_star(M, c, R_, m, w='x', th=0.34)`: a fat five pointed star

### film8/cast8.py
New in Episode 3: the mantle of the First Angel, which dresses Aeron when he remembers his first step, and Malachor, angel of judgment, who stays in the dark. The boy himself, Azrael, Seraphiel and the soldier are untouched.
- `mantle(M)`: the same boy, the same scarf and headphones; over his coat a longer one, black as a night with gold in it
- `risen()`: the hero of every episode, dressed in it
- `malachor()`

### film9/cast9.py
New in Episode 4: Varkaz, king of the abyss, his crown and his sword; the captain, the messenger, six soldiers of whom no two are alike; what flies over their kingdom; and the road clothes Aeron wears on the way down.
- `lit9(M, name, col, e=1.6)`: sleeping eyes that burn in his own colour
- `runes(M, pts, m, b, w=0.024)`
- `capeW(p)`
- `travel(M)`: on top of what he always wears: gold thread on the coat, a belt, bracers, the sign on his wrist
- `traveller()`
- `varkaz()`
- `capemat(name, base, glow, e)`: black cloth in which something red is still awake
- `cape9(M, tr, name, ru, w1, n, base=(0.012, 0.009, 0.013), e=2.6, L=0.02)`
- `crown()`: it does not touch his head: nine blades of black glass round a ring of fire. origin at its middle
- `greatsword()`: older than the war. grip at the origin, point up +Z: a slab of volcanic glass, chipped, with a river of fire down the middle
- `horns9(M, k, m, s)`
- `soldier9(i)`
- `weapon9(M, k, p, a, ed, ru, hn, b='armL.R')`: held upright in front of the fist (arm down: -Y is forward)
- `captain()`
- `messenger()`
- **class Drakes** long bodies, torn wings, a light in the throat. each beats its wings in its own time
  - `Drakes.__init__(n=14, name='Drakes')`
  - `Drakes.one(i, t)`: shape in its own space, nose towards -Y
  - `Drakes.set(t, P)`: P: list of (x,y,z,yaw,size,roll)

## Creatures

### film3/beast3.py
Everything alive that is not a person: sculpted, never blocky. The Night (horned, feathered, winged, 23 high), its hand, sky whales, doves, cats.
- `melt(M, vox, it=6, ratio=1)`: M: chars.Mesh of overlapping solids -> (verts, faces) of one smooth skin
- `body(name, parts)`: parts: (verts, faces, material, tint 0..1 per vertex) -> one object that remembers its rest shape
- `move(o, v)`
- `horn(pts, r0, rib=0, n=10, m=26, power=0.8)`: swept, ribbed, sharp
- `plume(p, d, nrm, L, w, bend=0.35, seg=4)`: one feather: a ridged blade that lifts off the skin and falls back
- `nodes(m)`
- `hide(name, col, glowc, rough=0.5, scale=0.42, width=0.035, metal=0.1)`: dark skin with light in the cracks; 'heat' node turns it up
- `blend(name, a, b, rough=0.55, metal=0, p0=0.0, p1=1, emit=0, sheen=0)`: colour runs from root to tip
- `segd(p, a, b)`
- `_night()`
- `pose(**a)`: joint angles (x,y,z) -> per bone (rotation, offset)
- `_tube(q, r, n=8)`
- `wing(k, fl, t=0)`: left wing in chest space. k: 0 folded .. 1 spread, fl: beat
- `lerp(a, b, k)`
- `_wv(k, fl, t)`
- `_wing()`
- `tailv(t, amp=1, lift_=0)`
- `night(t, pos, yaw=0, sc=1, spread=1, flap=0, loose=0, heat=1, eyes=1, tail=1, wings=1, pitch=0, **a)`: loose 0..1: the plumage lets go and whirls away
- `_hand()`
- `claw(t, pos, R0, curl, sc=1, k=1)`: curl 0 open .. 1 closed. k: how far it has grown out of the dark
- `_whale()`
- `whale(i, t, p, yaw, sc=1, roll=0)`: swims with a slow wave from nose to fluke
- `_dove()`
- `_flock()`
- `doves(t, x, y, up=0, r=7, sc=1.25)`: up: seconds since something scared them. below 0 they walk and peck
- `cat(name, col, belly)`: sits, tail round its paws. static: only the tail tip and ears would move at this size

## Stage: time, shaders, camera, light, 3D effects

### film4/stage.py
Stage of the fourth film: sky, light, camera, anime effects in 3D, and the list of effects that finish.py draws by hand on top.
- `ss(t, a, b)`
- `lerp(a, b, k)`
- `mix(a, b, k)`
- `bump(t, a, b, c, d)`
- `talk(t, line)`
- **class X**
  - `X.__init__(o)`
  - `X.op(k, b=None, c=None, flip=0)`
  - `X.link(q, i)`
  - `X.abs()`
  - `X.sin()`
  - `X.cos()`
  - `X.step(a, b)`: smoothstep between a and b
- `_v(x, y, z)`
- `_noise(vec, scale, det=2, dist=0)`
- `_voro(vec, scale, f='F1')`
- `_attr(n)`
- `_val(n, x=0.0)`
- `_rgb(n, c)`
- `_mixc(k, a, b)`
- `_facing(b=0.5)`
- `energy(name, fn, back=False)`: fn() -> (alpha, colour, strength)
- `setm(m, **k)`
- `sky(hor, mid, top, neb=(1, 1, 1), nk=0, stars=0, e=1, t=0)`
- `light(n, k, **a)`
- `aim(o, p, t)`
- `shoot(p, t, lens, dof=None, fst=2.4, roll=0, hand=1)`: somebody holds this camera: breathing, a trace of roll, and it feels the hits
- `dol(u, p0, p1, t0, t1, lens, lens1=None, **k)`
- `orb(u, c, r, a0, a1, z0, z1, lens, r1=None, tz=None, **k)`
- `key(p, t, e, col=(1, 0.85, 0.68))`
- `rim(p, t, e, col=(0.45, 0.6, 1))`
- `alight(i, p, e, c)`
- `sun(d, e, c)`
- `lights(p, e=1, s=1, k=(1, 0.88, 0.72), r=(0.55, 0.7, 1), re=1)`: three-point light that follows a face
- `d2(kind, /, *pts, **k)`
- `place(name, o)`
- `fxo(M, name, shadow=False)`
- `attr(o, name, v)`
- `grid(nu, nv)`
- `toon(col, core, k, lo=0.1, hi=0.34, e=1.7)`: k: how far inside the shape we are. rim colour, then body, then a hot heart, with hard steps like paint
- **class Aura** flames of light round a body: one surface, eaten away by noise that climbs
  - `Aura.__init__(name, col, core=(1, 1, 1), e=1.7, r=1.9, h=8.6)`
  - `Aura.set(t, p, sc=1, k=1, al=0.85, h=1)`
- **class Tongues** licking fire: strips that face the lens, each a flame painted in three flat colours
  - `Tongues.__init__(name, n, cols, e=1.9)`
  - `Tongues.set(t, p, h, w, lean=(0, 0, 0), al=0.95)`: p (n,3), h,w (n,)
  - `Tongues.body(t, p, r, h, k=1, n=None)`: a man on fire
- **class Puffs** painted smoke: three flat greys, holes open in it as it dies
  - `Puffs.__init__(name, n, cols=((0.16, 0.14, 0.2), (0.42, 0.38, 0.46), (0.86, 0.82, 0.86)), e=1.0)`
  - `Puffs.set(p, size, age, cols=None)`
  - `Puffs.blast(t, t0, p, r=6, life=1.4, up=0.5, n=None, k=1, cols=None)`: thrown out from a point along the ground
- **class Shards** broken stone or glass, every piece its own shape
  - `Shards.__init__(name, n, m, shadow=True)`
  - `Shards.set(p, h, rt)`: rt (n,3) angles
  - `Shards.burst(t, t0, p, v=9, g=16, size=0.3, n=None, floor=0, up=1.0, dirn=None)`: flies, falls, stays where it lands
  - `Shards.hang(t, p, r, h, size=0.3, k=1, n=None, r0=0)`: weightless, turning slowly; k: how far they have risen
- **class Ribbon** strips of light, soft at the edges, facing the lens (or lying on the ground)
  - `Ribbon.__init__(name, k, m, col, e=2.2, streak=0, core=(1, 1, 1))`
  - `Ribbon.set(p, w, flat=False, t=0, al=1)`
- **class Motes** sparks of light
  - `Motes.__init__(name, n, col, e=6)`
  - `Motes.set(p, h)`
  - `Motes.rise(t, p, r, h, size=0.06, sp=0.25, k=1, down=False)`
- `solid(name, geo, col, fn=None, e=1.7, core=(1, 1, 1))`: beam / orb / dome / shock ring: a surface with a painted energy texture
- `_beam(x, y, z, t)`
- `_ring(x, y, z, t)`
- `_dome(x, y, z, t)`
- `_orb(x, y, z, t)`
- **class Solid**
  - `Solid.__init__(name, geo, col, core=(1, 1, 1), e=1.7)`
  - `Solid.set(t, p, sc, al=1, rot=None)`
- `shock(R_, t, t0, p, r=18, life=0.7, rot=None, al=1)`: one ring of pressure
- **class Seal** a circle of signs, drawn once, turned in the world. signs.py paints them
  - `Seal.__init__(name, img, col, e=2.0, mask=None)`
  - `Seal.set(t, p, r, spin=0, open=1, al=1, face=None, flat=False, e=None)`: face: yaw it looks along; flat: lies on the ground
- **class Chains** links forged one by one, laid along any curve
  - `Chains.__init__(name, k, n, m)`
  - `Chains.set(curves, size=0.5, show=1.0, hide=None)`: curves (k,n,3) already spaced by link; hide: mask (k,n) 0..1 scale
- `cloth(name, m, nu=7, nv=12)`
- `wave(o, t, p, w, h, yaw=0, amp=0.35, ph=0)`: banner: hangs from its top edge
- `show(*names)`
- `fresh()`: every frame starts from the scene as it was built, so it looks the same whatever was rendered before it
- `state(t)`
- `clear_lens(i)`: rubble that would sit on the lens at any moment of this shot stays out of the whole shot
- `ink(path)`: the same instant with only the bodies in it, lit from one side: raw material for the drawn impact frames
- `main(shots, ts, inkf)`: film4.py render OUT START END STEP [scale%] | film4.py times OUT t,t,t [scale%]

## Poses, timing, blows

### film4/moves.py
How they fight. Key poses, the timing between them, and the marks a blow leaves on the picture.
- `B(t=(0, 0, 0), h=(0, 0, 0), l=(0, 0.06, 0), r=(0, 0.06, 0), el=0.15, er=0.15, a=(0, 0), b=(0, 0), ka=0, kb=0, z=0)`: a: left leg, b: right leg
- `pose(r, v)`
- `track(t, ks)`: [(time, value, how it gets there)]
- `alive(v, t, r, k=1)`: nobody holds a pose like a statue: breath, weight, small corrections
- `body(r, x, y, z=0, yaw=0, pitch=0, roll=0, sc=None)`: turns about the hips. pitch>0: falls on his face
- `yw(a, b)`
- `go(r, t, ts, te, p, q, sc=None, runs=False, ease=None, arms_=True)`: walks from p to q; the feet pay for every step
- `at(r, b, p)`
- `fist(r, s='R')`
- `foot(r, s='R')`
- `head(r)`
- `chest(r)`
- `cu(r, u, a0, a1, d, lens=50, dz=0, tz=4.55, ox=0, dof=False, d1=None, **k)`: a portrait: a0->a1 angle off his nose, moving sideways, never a zoom
- `two(t, t0, fps=24)`
- `hit(t, t0, p, col=(1, 0.8, 0.4), r=3.0, k=1.0, core=(1, 1, 1), ink=None)`: everything the eye should get from one blow
- `blink_(t, t0, p, col=(0.75, 0.88, 1), h=5.2)`: the flash a teleport leaves: one tall blade of light, the air sucked in
- `bolts(t, a, b, col, n=2, w=0.1, seed=0, j=0.18)`
- `arcs(t, p, r, h, col, n=4, w=0.06, seed=0)`: lightning that crawls round a body
- `eyes(r, col, k=1, streak=1)`

## Helpers and effects of the later films

### film5/film5.py
FALLEN STAR, Episode 1: The Angel Who Fell. Shot by shot. film5.py render OUT START END STEP [scale%] | film5.py times OUT t,t,t [scale%]
- `cast(r, sc, bulk=1)`
- `lit(c=(1, 0.7, 0.16), e=6)`
- `_gh(i)`
- `ghost(i, f, al)`: the light he leaves standing where he was
- `say(r, t, *lines, **k)`
- `wings(t, sp=1.0, fl=0.0, g=0.0, e=2.4, ruf=1.0)`
- **class Slash** one stroke of light: a crescent, white at the edge that cuts, torn to streaks behind it
  - `Slash.__init__(name, col=(1, 0.5, 0.06), core=(1, 0.97, 0.85), e=2.6)`
  - `Slash.set(t, c, U, Vv, R_, a0, a1, w=0.35, al=1.0)`
- **class Lances** javelins of light
  - `Lances.__init__(name, n)`
  - `Lances.set(p, d, L, w, al=1)`
- `_blade(M, z0, z1, w, th, m, g, jag=0)`: faceted, with a channel of light
- `_hilt(M, s, g, g2, gm)`: wings for a guard, a small sun for a pommel
- `_broken()`
- `_lblade()`: the part heaven gives back to him
- `_giant()`
- `held(r, L=0.0, al=1.0, t=0, sc=1.0)`: a sword in his right fist; L: how long the light has grown out of the broken steel
- `laid(p, rot)`
- `giant(p, sc=1.0, rot=(pi, 0, 0))`: p: where the point is
- `_crate()`
- `carry(r=None)`
- `birds(t, c, r=16, n=9, o=[None])`
- `_quill(M, m)`
- **class Feathers** torn loose, turning over as they fall
  - `Feathers.__init__(n, m, name)`
  - `Feathers.set(p, sz, rt)`
  - `Feathers.drift(t, c, r, h, size=0.6, sp=1.1, k=1.0)`
  - `Feathers.burst(t, t0, p, v=9, size=0.6, dirn=(0, 0, 0))`
- `m3(a, b, k)`
- `mood(t, a, b=None, k=0)`
- `split(t)`: the tree that was in the way
- `wood_(t, a='deep', b=None, k=0, hot=1.0, burn=1.0, shafts=0.16, wind=0.35, lean=None, rel=0.0)`: lean: (centre, strength) everything that stands is pushed away from there
- `vale_(t, a='morn', b=None, k=0, brd=1)`
- `hall_(t, a='hall', b=None, k=0, lit_=0.0, sh=0.16)`: lit_: how many of the seven are awake
- `clouds_(t, a='cloud', b=None, k=0, fall=0.0)`
- `shoot(p, t, *a, **k)`
- `clear5(i)`: no trunk may stand between the lens and a face at any moment of a shot
- `proxies()`: far trees throw their shadow from a light copy of themselves
- `cull(i)`
- `cull_(i)`: what no moment of this shot can see, and whose shadow cannot reach the picture, is not drawn: same picture, faster frames
- `sh(t0)`
- `ph(r, u, a0, a1, d, lens=44, dz=0.0, dx=0.0, d1=None, oz=0.0, **k)`: a portrait of a head that may be anywhere: on the ground, in the air
- `swing(i, t, t0, r, dur=0.2, R_=6.2, a=(2.5, -1.0), tilt=0.0, al=1.0, side=1, z=3.6)`: the stroke of a blade drawn in the plane he cuts in
- `fire_(t, r=SO, k=1.0)`: wings alight
- `aeron_gold(t, k=1.0, b=2, aura=0.62)`
- `embers(t, c=(0, 9, 0), k=1.0)`
- `crater_smoke(t, k=1.0)`
- `prone(r, t, x, y, yaw=0, up=0.0, reach=0.0, sc=None)`: on his belly. up: how far the chest is off the ground, reach: phase of the crawl
- `fallen_(t, x, y, up=0, reach=0.0, **f)`
- `hook_(t, up=0.9, **f)`
- `folk_(t, who=None)`: everyone has something to do
- `kids(t, y0=26, y1=-12, t0=None, d=4.6)`
- `carrying(t, x, y, yaw, **k)`
- `duo(t, h=(0, 0, 0), lp=None, lk=None, k=0, b='morn')`
- `wrist(t, al, k, u)`: the hand that holds the crate, and what is written on it
- `skyflash(t)`
- `lying(t, up=0.0, **f)`
- `meet(t, v='stand', **f)`
- `risen(t, q, k=1.0, **f)`
- `alight_(t, k=1.0, sp=1.0, fl=0.25, L=3.4, b=1)`
- `fly_(t, r, p, q, ts, te, h=0.0, pitch=0.55, ease=1.6)`
- `ring_of(t, k, n=9, r=5.2)`
- `runner(t, t0, t1, **f)`
- `bang(P_, S__, R_, t, t0, p, r=5.0, ink=False)`
- `lance_at(L, t, t0, p, src, k=0, fl=0.34, n=1)`
- `volley(t, items, fl=0.34)`: items: (time it lands, where, where from)
- `down(t, up=0.0, **f)`
- `landsun(t, q)`
- `foe(t, v=ANG, x=AF[0], sp=0.95, fl=0.15, k=1.0, L=3.4, y=AF[1], yaw=-pi / 2)`
- `kup(t, q, **f)`
- `charging(t, x, pp=0.0, L=5.5, fl=0.35)`
- `still(t, k=1.0, **f)`: one heartbeat, stretched until it breaks
- `aer(t, v='stand', am=1.0, **f)`
- `first(t, z=0, v=None, sc=1.6, fold=1.0, g=0.3)`: who he was, seen only from behind and against the sun
- `rising(t, k, c=None)`
- `mandala(t, k=1.0, c=None, r=9.0)`
- `path_(s)`
- `turned(t, q, a=0.0, b=1.0)`
- `palm()`
- `gather(t, k, p=None, r=3.6)`
- `caster(t, k=1.0, rec=0.0)`
- `rubble(t)`
- `dust_(t, k=1.0, x=-19)`
- `aft(t, **k)`
- `soul(t, v=KNE, up=0.0, k=1.0, **f)`
- `judge_(t, v='stand', **f)`
- `seated(t, bl=1.0, v=None, fold=0.1, **f)`
- `star_(t, k)`
- `upright(t, q=9.0, fold=1.0, **f)`

### film6/film6.py
FALLEN STAR, Episode 2: Heaven's Executioner. Shot by shot. film6.py render OUT START END STEP [scale%] | film6.py times OUT t,t,t [scale%] | film6.py plan
- `borrow(*names)`: helpers further down in Episode 1, taken as they are
- `wz(t, sp=1.0, fl=0.12, g=1.0, e=1.25, lag=0.0, beat=3.0, am=0.09)`
- `zfire(t, k=1.0, n=48)`: the wings never stop burning
- `zsword(t, fl=1.0, L=0.0, dl=(0, -1, 0.12), roll=1.15, sc=0.8, off=0.0)`: fl: how hard the edge burns, L: a second blade made of nothing but fire
- `az(t, v, x, y, z=0.0, yaw=0.0, am=1.2, sp=1.0, fl=0.12, k=1.0, pitch=None, lag=0.0, beat=3.0, g=1.0, roll_=0.0, **f)`
- `rswing(*a, **k)`
- `rhit(t, t0, p, r=3.0, k=1.0)`
- `cres(i, t, p, d, s, R_=3.2, al=1.0, w=0.55, a=1.05)`: a blade of fire with nobody holding it
- `rbang(P_, S__, R_, t, t0, p, r=5.0, smk=True)`
- `rarcs(t, p, r, h, n=4, w=0.07, seed=0)`
- `ruins_(t, a='ruin', b=None, k=0, wind=0.5, lean=None, crk=0.0, gold=0.0, rune=0.0, heat=1.0, brd=0)`: lean: (centre, strength) everything rooted is pushed away from there; crk: fire in every crack of the old floor; gold: whose fire it is
- `dustair(t, k=1.0, c=(0, 2, 0), r=15)`
- `groundfire(t, k=1.0, c=(0, -8), r=12, n=46, h=1.0)`
- `aer(t, v='stand', am=1.0, **f)`
- `kat(t, v, x, y, yaw, am=1.0, **f)`
- `clear5(i)`: no trunk of the ruins between the lens and a face
- `soft(u)`: a camera that eases but never stands still

### film7/film7.py
ONE MORE NIGHT TOGETHER, the New Year 2027 film. Shot by shot. film7.py render OUT START END STEP [scale%] | film7.py times OUT t,t,t [scale%] | film7.py plan
- `cast(r, sc, bulk=1)`
- `_out(b, x, y, z)`: an arm's middle number means 'away from the body' however high the arm is: below zero the hands meet
- `P(r, b, x=0, y=0, z=0)`
- `pose(r, v)`
- `say(r, t, *lines, **k)`
- `bm(r, b)`
- `prop(M, name)`
- `on(o, r, b, p, rot=None, sc=1.0)`
- `lay(o, p, rot=None, sc=1.0)`
- `mid(r)`
- `look(p, q, roll=0)`: the front of a thing turned to q
- `_star(i)`: folded out of one sheet of paper in the year they were eight. a coloured edge says whose it is, and only one has something written on its back
- `_paper()`
- `_book()`
- `_pencil()`
- `_snack()`: a skewer of three dumplings: the thing everybody steals from Theo
- `_wrap()`
- `_pile()`: everything Theo thought he could carry
- `_rack()`: tonight's sky, still asleep
- `neck(k=0.0, p=(0, -1.02, 4.66))`: her camera: 0 on its strap, 1 at her eye
- `dress(lampk=1.0, **k)`: every lamp in town. lampk: how bright, other names: their own factor
- `hands(sec)`: seconds after twelve
- `wind(t, k=1.0)`
- `night(t, sets=ALL, k=1.0, moon=1.7, sec=None, clouds=0.25, **d)`: fw: what the fireworks throw on everything
- `golden(t, sets=BACK, low=1.0)`: how childhood looks from ten years away
- `warm(p, e=1.0, s=1, k=(1, 0.74, 0.46), r=(0.42, 0.56, 1), re=1.0)`
- `dust(t, c, r=9, h=8, k=1.0, size=0.05)`
- `steam(t, x, y, z, k=1.0, i0=0)`
- `sh(t0)`
- `seat(r, t, i, v=None, am=1.0, **f)`: in his own place
- `stand(r, t, x, y, yaw, v='stand', z=None, am=1.0, **f)`
- `turn(v, **k)`: a pose with some of its numbers changed
- `stroll(r, t, p, q, sp=2.6, ph0=0.0, runs=False, **f)`: along p->q at a steady pace, feet on the stones
- `chat(r, t, x, y, yaw, joy=0.5)`: talks with the whole body, listens in between
- `dance(r, t, x, y, yaw, ph=0.0, am=1.0)`: two steps left, two steps right, a clap, a turn
- `fiddler(r, t, x, y, yaw, z=0)`
- `drummer(r, t, x, y, yaw, z=0)`
- `piper(r, t, x, y, yaw, z=0)`
- `vendor(r, t, x, y, yaw, ph=0.0)`
- `cheers(r, t, x, y, yaw, ph=0.0, z=None, h=0.8)`
- `snap(r, t, t0, x, y, yaw, z=None, k0=0.35, **f)`: up to the eye, still, click, down, look at them again
- `flash7(t, t0, p, k=1.0)`
- `fire_(dt, x, y, z, kind, R_, col, col2=None, e=1.0, core=None, ln=1.25, n=None)`
- `fw(t)`: tonight's sky at t; draws it and returns the colour it throws on the town

### film8/film8.py
FALLEN STAR, Episode 3: The First Archangel. Shot by shot. film8.py render OUT START END STEP [scale%] | film8.py times OUT t,t,t [scale%] | film8.py plan
- **class _Any** Episode 2's cues, which this story does not have
- `borrow6(*names)`
- `ap(m, k)`: a moment inside a beat, whatever length the beat was given
- `wear(m)`: 0: the boy as he came. 1: dressed in what he remembers
- `ghost(i, f, al)`
- `statue()`: cut from the same face
- **class Hex** his guard: a wall of light made of cells, each of which can ring, crack and fly off
  - `Hex.__init__(name='HexGuard', R_=1.0)`
  - `Hex.mat()`
  - `Hex.set(t, c, yaw, R_, op=1.0, h=(0, 0.2), th=-9, brk=0.0, al=1.0)`: op: grown from the middle, h: where it is struck, th: when, brk: 0..1 flying apart
- `stepmark(i, t, t0, p, yaw=0.0, r=3.6, life=1.0)`: the sign every Celestial Step leaves on the ground
- `sharp(t, t0, P_, w=0.5, life=0.55, z=(1.0, 2.2, 3.4, 4.6))`: the trail of a step: blades of gold laid along the road he took
- `floorbolts(t, c, r, n=5, k=1.0, col=(1, 0.8, 0.34), seed=0)`: lightning that runs along the paving
- `_phx()`: head, beak and crest of the thing his fire turns into
- `phoenix(t, p, yaw, sc=1.0, k=1.0, fl=0.0)`: p: its heart; flies the way a body with this yaw would look
- `field_(t, a='war', b=None, k=0, way=None, **w)`
- `city_(t, a='day8', b=None, k=0, lit=0.0, lr=0.0, red=0.0, rune=0.55, way=0.9, still=1.0, col=None)`: lit, lr: how strongly and how far out the inlay glows; way: the door back; still: 0 when even the stones hold their breath
- `clear5(i)`: no column, stone or statue of the city between the lens and a face
- `soft(u)`

### film9/film9.py
FALLEN STAR, Episode 4: The Gate to Hell. Shot by shot. film9.py render OUT START END STEP [scale%] | film9.py times OUT t,t,t [scale%] | film9.py plan
- **class _Any** older cues, which this story does not have
- `_rep(s, *p)`
- `borrow_(path, *names)`: helpers of an older episode, taken as they are
- `purge(rigs, objs)`

### film9/moods9.py
- `temple_(t, a='day9', b=None, k=0, lit=0.0, lr=0.0, red=0.0, sk=0.25, slr=2.0, sred=0.0, rune=0.0, runer=0.0, rise=-1.0, open_=0.0, on=0.0, gred=0.0, slab=0.0, shaft=0.2, spin=1.0, shake=0.0, pit=0.0, storm=1.0)`: lit, lr: light in the paving and how far it has run; sk, slr, sred: the sign; rune: writing on the columns; rise -1..0: the gate; on: how many of its signs are awake; open_: the storm in it; slab 0..1: the floor letting go
- `drakes(t, L)`: L: (x,y,z,yaw,size,roll)
- `flock9(t, c=(0, 150, 60), r=90, n=12, sz=2.6)`: they circle, high and low
- `flash9(t)`
- `skybolts(t, every=1.15, off=0.0, k=1.0, L=((-130, 380, 150), (150, 360, 160), (-60, 520, 190), (230, 300, 150), (-250, 300, 140), (40, 470, 210)))`: crimson lightning, never twice in the same place
- `abyss_(t, a='hell9', b=None, k=0, fl=None, bolt=1.0, win=1.0, cx=0.0, cy=0.0, lit=0.0, lr=0.0, h0=0.0, x0=0.0, y0=-900.0, r0=1.0, gold=0.0, drk=True, walk=True, still=1.0)`
- `firepots(t, P_, n=10, h=3.4, w=0.85, k=1.0)`: open fires, k: how high they jump
- `hall_9(t, a='king9', b=None, k=0, lit=0.0, lr=0.0, run=0.55, win=1.0, fire=1.0, near=0.0, shk=0.0)`
- `smoke9(t, c, r=12, k=1.0, h=5.0, cols=((0.04, 0.006, 0.01), (0.14, 0.018, 0.024), (0.5, 0.06, 0.04)))`: crimson smoke along the ground
- `vk(t, v, x, y, z=0.0, yaw=0.0, am=0.8, pitch=None, roll=0.0, crown=1.0, glow=1.0, sc=None, wind=0.0, **f)`
- `vsword(t, dl=(0, -1, 0.12), roll=0.0, sc=0.86, g=1.0)`: the slab of glass in his right fist
- `planted(p, yaw=0.0, sc=1.7)`
- `abyssal(t, k=1.0, b=3, aura=0.7)`: Dominion: crimson over black, and the light round him forgets which way is up
- `tendrils(t, c, r=9.0, h=9.0, k=1.0, n=12, sp=1.0, w=0.3)`: shadow with a red edge, climbing in spirals
- `me(t, v, x, y, z=0.0, yaw=0.0, am=1.0, pitch=None, roll=0.0, sc=1.0, wind=0.0, **f)`
- `goldeyes(k=1.0)`
- `wrist(t, k=1.0)`: the sign on his wrist answers
- `crowd(t, L)`: L: (who, pose, x, y, yaw, face...)

## Places and building parts

### film2/town2.py
Eight places: round market square, city gate, bakery, training yard, harbour, treasure vault, attic, Shadow King's keystone ruins.
- `put(M, name, at, **k)`
- `pave(M, r0, r1, cols, seed, tag, w=1.75, h=0.16, skip=None)`: hand-laid rings of bevelled stones
- `crate(M, p, s, a=0)`
- `barrel(M, p, s=1)`
- `flag(at, p, w, h, col, emblem=True, name='Flag')`: hanging banner on its own hinge, sways every frame
- `blossom(M, loc, r, cols=((0.95, 0.5, 0.62), (0.98, 0.66, 0.72), (0.85, 0.36, 0.52)), tag='blos')`
- `bush(M, p, r, s=1)`
- `mansion(M, y)`: the Mayor's hall: cream walls, teal roofs, twin stairs, clock
- `statue(M, p)`: fountain crowned with a golden Mayor who admires himself
- `square()`
- `gate()`
- `bakery()`
- `yard()`
- `txt(M, s, loc, size, m, rot=Matrix())`: lettering as mesh, faces -Y
- `coins(M, c, R, h, n, r)`: a heap with every coin its own disc
- `chest(M, p, a, r, s=1)`
- `ship(M, p)`
- `harbour()`
- `candle(M, p, s=1)`
- `vault()`
- `attic()`
- `ruins()`
- `background()`
- `build()`

### film3/town3.py
Clockhaven: a crooked old town of tiled roofs, blossom and brass on a floating island, wound up by one enormous clock. Everything that moves is its own object (hands, gears, pendulum, sails, ships, islets).
- `bx(M, c, d, m, rot=None, b=0.05)`: chamfered block, 26 faces: a tenth of the weight of Mesh.box
- `put(M, name, at='plaza', loc=(0, 0, 0), mesh=None)`
- `gear(M, c, r, m, n=16, t=0.5, ax='Y')`
- `rf(k)`
- `lathe(M, c, prof, m, n=28, sm=True)`: prof: (radius, height) from bottom to top
- `tiles(M, A, B, C, D, rows, ms, r, w=0.72)`: shingles on a slope. A,B: eaves left to right seen from outside, C,D: ridge above B,A
- `spire(M, c, R, H, k, r, n=8, rows=9, fin=None, sq=False, flare=0.22)`: tiled cone, eaves kicked out; sq: four-sided
- `leafcloud(M, c, R, n, cs, tag, r, q=0.3, sc=(1, 1, 0.8))`: foliage: small bent leaves on a ball
- `flowers(M, c, w, d, n, r, z=0.0)`: a box or bed in bloom
- `arch(M, x, y, z, w, h, m, t=0.0, seg=8)`
- `window(M, c, w, h, s=1, r=None, shut=None)`: arched, leaded, shuttered, on a wall facing -Y. c: middle
- `ivy(M, x, y, z0, h, w, r, n=70)`
- `barrel(M, c, s=1, r=None)`
- `pot(M, c, r, s=1, top='bush')`
- `sign(M, k, c)`: wrought iron and a painted shape
- `house(k)`
- `mill()`: tower with sails
- `slab_ring(M, r0, r1, cols, tag, r, w=2.3)`
- `ltree(M, p, r, s=1, cols=((0.98, 0.62, 0.72), (1, 0.8, 0.84), (0.88, 0.42, 0.58)), tag='petal')`: old cherry: a twisted trunk, clouds of petals
- `lantern(M, p)`
- `islet(M, R, H, r, top)`: floating rock: green crown, broken cone below
- `fall(M, p, w, h, yaw=0)`: a sheet of falling water, streaks move in the material
- `fallmat()`
- `tower(M)`: the great clock. dial centre (0,41.6,31)
- `plaza()`
- `legend()`: the hall where the story is told: a black dial, seven plinths, candles
- `mirror()`: looking straight into the basin: stone rim round a sheet of water
- `build()`
- `spin(t, run=1.0, clock=None)`: t: how far the machinery has run. clock: hours shown

### film4/world4.py
Seven places. village / room: poor, warm, alive. gate + heaven: the way up. hall: four thrones over the universe. arena, ruin: the same floor before and after. void: where he is kept.
- `nodesmat(name, fn, rough=0.6, metal=0)`: fn() -> (colour, height or None, emission strength or None)
- `_pos(obj=False)`
- `_nz()`
- `marble(name, a, b, v, scale=0.35, rough=0.28, metal=0, glowv=None)`
- `put(M, name, at, loc=(0, 0, 0), rz=0, sc=1, shadow=True)`
- `again(o, at, loc, rz=0, sc=1, name=None)`
- `cottage(M, k, w=8, d=7, h=4.4)`: crooked, patched, warm. door faces -Y
- `stall(M, k, r)`
- `hen(c=0)`: sculpted, not stacked
- `goat()`
- `hill(x, y)`
- `ground(M)`
- `mountains(M, r)`
- `oaktree(M, r, s=1, autumn=0)`
- `village()`
- `room()`
- `lowfolk(M, p, yaw, r, s=1)`: one of thousands: robe, arms, head, halo
- `guardian(M, ruin=0)`: forty high, robed in stone and gold, hands on a sword
- `puffy(M, c, q, m, r)`: a cloud head: one mass and the small curls that boil out of it
- `heaven()`
- `arena()`
- `ruin()`
- `hall()`
- `void()`
- `gate()`: the door between the worlds: two kneeling giants and a ring of light
- `build()`

### film5/world5.py
The places of FALLEN STAR. vale: a wooden village between green mountains, Heaven a rumour above the clouds. wood: the ancient forest, its temple, the ring of standing stones, the crater. sky: the clouds a sword falls through.
- `fz(x, y)`: flat where people fight, a crater where heaven landed, roots and swells further out
- `floor_wood()`
- `_bk(k, C_={})`
- `trunk(M, r, R, H, m, lean=0.0, half=None, roots=7, n=18)`: an old one: fluted, twisted, standing on its own roots. half: -1 / 1 only that side, with the cut face
- `boughs(M, r, ax, R, H, m, n=7, side=None, q=0.62, cs=((0.1, 0.22, 0.035), (0.21, 0.32, 0.055), (0.05, 0.13, 0.028)))`
- `rock(M, c, s, r, m, sq=0.75)`
- `menhir(M, w, d, h, r, m, cut=1.0, jag=0.0)`: a standing stone nobody could have carried. cut: how much of it still stands
- `mossrock(name='w_rock', a=(0.15, 0.16, 0.17), b=(0.38, 0.37, 0.35), k=0.0)`
- `wood()`
- `ivy_(M, x, y, z0, h, w, r)`
- `vh(x, y)`
- `chalet(M, k, w=8, d=7.4, h=3.4)`: stone below, dark wood above, a balcony with flowers, a steep tiled roof
- `window5(M, c, w, h, m, side=0)`
- `lantern5(M, p)`
- `gmount(M)`: green shoulders, rock only where it is too steep for grass, snow a long way up
- `pine(M, r, s=1)`
- `vale()`
- `stall5(M, k, r)`
- `cloudsky()`
- `throne()`
- `build5()`

### film6/world6.py
New places of Episode 2, added to the ones of Episode 1. ruins: a holy place that fell long before the village was built, standing stones, a broken giant, a gate of rock; it can be broken further.
- `rz(x, y)`
- `ground6()`
- `column6(M, h, st, st2, q, z0=0, cap=False, rough=1.0)`: fluted, chipped. h: how much stands, from z0
- `ruins()`
- `menhir_at(M, q, m, x, y, w, d, h, a, c=1.0)`
- `signs_plane(img)`
- `heaven6()`
- `doors6()`: two leaves of beaten gold, fifteen men high, and what waits behind them
- `build6()`
- `bench6()`: in front of his own door, where the last light comes down the street
- `apart6()`: what a falling star may smash, and what may stand in front of a face, become things of their own

### film7/world7.py
EVERLIGHT on New Year's Eve, one continuous place: the square under the giant clock (0,0), the old festival street down to the lake (y -28 to -100), a bridge, and the childhood hill (0,-190) that looks at all of it.
- `S(x)`
- `gh(x, y)`: the ground
- `pathp(u)`
- `words(M, s, c, size, m, R_=None, ext=0.04, font='Lilita.ttf', w='x')`: letters cut out and stood up, facing -Y, centred on c
- `glowmat(name, col, e, noise=0.0, col2=None)`: a light that can be turned up and down (node 'e'), and mirrors the sky a little (node 'fw')
- `flat_(M, pts, m)`
- `paper(i)`
- `star7(M, c, R_, m, rot=0, th=0.3, k=0.46, w='x')`
- `paperlamp(M, c, r, i=0, w='x')`
- `sag(a, b, d, n)`
- `string(M, a, b, d, kind=0, step=1.0, r=0.13)`: a rope of small lamps; kind 1: pennants, 2: stars and paper balls
- `wreath(M, c, r, yaw=0)`
- `leafcloud_ring(M, r, q)`
- `stall7(kind, k)`
- `add_(M, p, m)`
- `target()`: what nobody hits
- `lo(k)`
- `groundmat()`
- `ground7()`
- `lake7()`
- `clock7()`
- `square7()`
- `fir7(M, q, H)`
- `far7()`
- `hill7()`
- `words7sign(M)`: painted by four eight year olds, repainted every year
- `oaktree7(M, r)`: it was old when their grandparents were young
- `wild7()`
- `mirror7()`: the town upside down under the water: that is what a lake shows
- `lamps7()`
- `build7()`

### film8/world8.py
New places of Episode 3, added to the ones of Episodes 1 and 2. city: the abandoned city above the clouds, round the square and the statue of the First Angel.
- `bk_(name, sc=1.0)`
- `_img(name, vec)`
- `oldmarble(name, a, b, stain, vein, sc=0.1, k=0.0)`: white once. rain, a thousand years, and gold running through it
- `gold8()`
- `paving()`: inlay that can be lit from the middle outwards, gold for him, red for the other one; and it scorches
- `runeglow(name, a, b)`
- `spire(M, k, h, w, iv, iv2, g, win, q, broken=0.0)`: a tower standing on nothing: tiers, ribs, arches of light, a crown of gold. broken: the crown is gone
- `bridge(M, p, q_, w, iv, g, rise=3.0, gap=None, n=26)`: an arched road of gold and marble from p to q. gap: the part that fell
- `city()`
- `wall8()`: the wall in the ruins nobody could open, and the same wall a second later
- `mirror8()`: a disc of gold hanging in front of the throne; what it shows is set shot by shot
- `build8()`

### film9/world9.py
The places of Episode 4. temple: a fallen temple over the clouds, with the gate asleep under its floor. tunnel: the way through. abyss: the kingdom, from the cliff to the fortress. hall9: where the king sits.
- `_vec(n)`
- `_dist()`
- `_spin(cx, cy, a)`
- `sheets(name, at, P, F, m, uv=None, shadow=True, smooth=True)`
- `temple()`
- `swirl(name, back)`: crimson storm, violet cloud, black gaps, gold in the wind; turned by depth so that it drags the eye inwards
- `funnel(name, k, at='temple')`
- `tunnel()`
- `tunp(y)`
- `_vn(x, y, s)`: smooth noise on a lattice
- `fbm(x, y, sc, o=5, s=0, ridge=False)`
- `_ss(x, a, b)`
- `rivers(x, y)`: distance from the three rivers of fire
- `th(x, y)`: the ground of the abyss
- `haze(c, e=None, a=100.0, b=640.0, mx=0.9)`: air you can see: the further, the redder
- `rockmat(name='a9_rock', a=(0.02, 0.017, 0.022), b=(0.085, 0.066, 0.078), glow=1.0)`
- `seamat()`
- `rivmat()`
- `tower9(M, h, w, k, st, st2, ed, win, q, horns=True)`: black, ribbed, narrow windows with somebody awake behind them, a crown of thorns
- `linkchain(M, p, q_, sag_, m, L=4.2, w=0.62)`: links as big as houses
- `colossus(M, st, ed, ru)`: a kneeling king of the old world, one fist on his sword. forty high
- `folk9(M, p, yaw, r, ms, sc=1.0)`: one of the thousands, seen from far away: legs, cloak, arms, horns, eyes and sometimes a spear or a torch
- `abyss()`
- `hall9()`
- `build9()`

## Magic circles

### film4/signs.py
Paints the magic circles, white on black: one hand per god. usage: signs.py OUTDIR
- **class Pen**
  - `Pen.__init__()`
  - `Pen.ring(r, w, v=255)`
  - `Pen.arc(r, a, b, w, v=255)`
  - `Pen.line(q, w, v=255)`
  - `Pen.poly(q, v=255)`
  - `Pen.star(n, k, r, w, a0=0, v=255)`
  - `Pen.spikes(n, r0, r1, b, a0=0, v=255, alt=1)`
  - `Pen.ticks(n, r0, r1, w, v=255)`
  - `Pen.dots(n, r, q, a0=0, v=255)`
  - `Pen.runes(n, r, h, seed, w=0.007, v=255)`: an alphabet nobody taught us
  - `Pen.save(n)`
- `judge()`
- `clock()`
- `hands()`
- `void()`
- `crest()`: the first sign, from which the others were stolen: sun, petals, an open eye
- `call()`: the tournament: four thrones round a small man
- `war()`

### film5/signs5.py
The signs of heaven, white on black: seven archangels, the mark of the First Angel, the circle a falling soldier burns into the ground. usage: signs5.py OUTDIR
- `disc(p, r, v=0)`
- `rim(p, k, n=30)`
- `sword(p, y0, y1, w, x=0, v=255)`
- `almond(p, w, h, lw)`
- `s0(p)`: authority: the eye in the sun
- `s1(p)`: war: a blade in a burning wheel
- `s2(p)`: time
- `s3(p)`: light
- `s4(p)`: judgment: scales held by a chain
- `s5(p)`: storms
- `s6(p)`: the void
- `mark()`: his: a halo somebody broke, a star that is still falling, two wings
- `fall()`: what a soldier of heaven burns into the earth when he hits it

### film8/signs8.py
Episode 2's signs and three new ones: the rune under a Celestial Step, the paving of the square, the ring on the floor of the memory. usage: signs8.py OUTDIR
- `step()`: a compass that has only one direction: forward. a wing on each side of the arrow, seven strokes of speed behind it
- `plaza(N=4096, R=31.0)`: red: inlay of gold. green: joints and cracks. blue: how dark each slab is

### film9/signs9.py
Episode 4's signs: the mark of the First Angel cut in the temple floor, and the seal of the abyss. The paving comes from Episode 3. usage: signs9.py OUTDIR
- `symbol()`: a ring that was broken once; six wings folded round a star; writing nobody may read
- `abyss()`: two horns, a crown, an eye that does not close

## Sound kit

### film/synth.py
Synth kit shared by the films: timing, mix buses, effects.
- `bp(x, a, b, o=2)`
- `lp(x, a, o=2)`
- `nz(d)`
- `put(b, x, t, g=1, pan=0)`
- `env(n, a, r)`
- `norm(x)`
- `whoosh(d=0.5, f0=300, f1=3000)`: swept noise
- `boom(d=2.4, f=95)`
- `crack(d=0.8)`
- `fire(d)`
- `zap(d)`
- `bell(f, d=1.8)`
- `shimmer(d=1.6, up=1)`
- `riser(d)`
- `voicey(d, f, sy)`: wordless crowd voice: glottal buzz through vowel formants
- `ha(f)`
- `crowd_laugh(t, d)`
- `babble(t, d, g)`
- `step(t, g=0.2)`
- `scream(t, d)`
- `pad(ch, d, br=1400)`
- `chords(a, b, seq, g, br, bass=1, pulse=0, arp=0)`
- `drums(a, b, st, g)`

### film3/kit.py
Everything that makes a noise or a note: hands, feet, beasts, power, players. sound.py of each film puts them on the clock.
- `P(x, t, g=1, pan=0)`
- `far(x, a=1400)`
- `thud(f=70, d=0.45)`
- `clink(f=2600, d=0.7)`
- `cloth(d=0.35)`
- `stonestep(t, g=0.2, p=0, heel=1)`
- `plate(t, g=0.3, p=0)`: an armoured foot
- `splash(d=0.5)`
- `water(d)`
- `tick(hi=1)`
- `tock()`: the great works locking
- `creak(d, f=160)`
- `shards(d=1.6, n=40, lo=1500, hi=6500)`
- `rocks(d=1.6, n=26)`
- `wing(d=0.55)`
- `flock(d, n=60)`
- `whalesong(d=3.2, f=150)`
- `heart(t, g=0.5)`
- `breath(d=0.5, f=1100)`
- `sub(d=1.6, f0=90, f1=26)`
- `rev_(x)`
- `suck(d=0.9)`: air pulled in before a hit
- `drone(d, f=41, g=1)`
- `rumble(d)`
- `warp(d, f=180)`
- `crackle(d, k=0.9993, lo=1500, hi=8000)`
- `aurahum(d, m)`
- `growl(d, f=46, j=1)`
- `roar(d=2.0)`
- `gale(d, lo=250, hi=1100)`
- `choir(ch, d, g=1, v='a')`: voices with no words
- `two(b, x, t, g=1)`
- `mbox(m, d=1.6)`
- `piano(m, d=2.2)`
- `pluck(m, d=0.5)`
- `stab(ch, d=0.5, br=1700)`: brass and low strings together
- `taiko(f=62, d=0.9)`
- `ost(a, b, ms, g, st=0.15, br=1300)`: driving low strings
- `hits(ts, g=0.8, f=62)`
- `tune(seq, t0, st, g, fn=mbox, pan=0.15)`

### film5/sound.py
Score and every sound of FALLEN STAR 1, made from nothing (no samples), timed to timing.json and plan.json, ducked under the voices -> $WORK/mix.wav
- `lead(m, d, br=2600)`
- `mel(seq, t0, st, g, fn, b=None, pan=0.12, **k)`: (note, beats)
- `imp(t, g=1.0, f=120, bright=0.5, dirt=0.4, pan=0)`: one blow: air sucked in, body, crack, debris
- `ring(t, g=0.3, f=(420, 690))`: metal on metal
- `tele(t, g=0.3, pan=0)`
- `swing(t, g=0.3, d=0.28, lo=260, hi=3000, pan=0)`
- `chains_(d, n=60, f=1900)`
- `beamx(d, f=70)`
- `divine(d, m=62)`
- `steps(a, b, st, g=0.2, fn=stonestep, p=0)`
- `heavy(a, b, st, g=0.4)`
- `fanfare(t0, g=0.42, st=0.3)`
- `drive(a, b, ms=(38, 38, 41, 38, 43, 38, 41, 36), g=0.42, st=0.15, h=0.6, ch=None)`
- `hunt(a, b, c, k=1, st=0.12)`
- `wings_(t, n=1, g=0.3, st=0.34)`
- `sword(d, m=57)`: a blade that is only light
- `bang(t, g=0.7, pan=0, f=130)`
- `lance(t, fl, g=0.3, pan=0)`
- `flick(t, g=0.05)`
- `village(a, b, k=1)`
- `hush(b, a, z, lo=0.0, d=0.02)`

### film6/sound.py
Score and every sound of FALLEN STAR 2, made from nothing (no samples), timed to timing.json and plan.json, ducked under the voices -> $WORK/mix.wav
- `saw(f0, f1_, d, br=700)`
- `burn(d, f=95)`
- `rsw(t, g=0.5, d=0.36, pan=0, f=95)`
- `rblast(t, g=0.8, pan=0, f=84, d=1.3)`
- `cresc(t, fl_, g=0.34, pan=0, f=120)`
- `rzap(t, g=0.3, pan=0)`
- `wingbeat(t, g=0.6, pan=0)`
- `armour(a, b, st, g=0.26)`
- `drag(d)`
- `village(a, b, k=1)`
- `war(t0, st=0.22, g=0.5, up=0, n=9)`

### film7/sound.py
Score and every sound of ONE MORE NIGHT TOGETHER, made from nothing (no samples, no known tunes; with $MUSIC set, the licensed tracks of MUSIC.md instead of the made score), timed to timing.json and plan.json, ducked under the voices -> $WORK/mix.wav
- `gtr(m, d=2.2, br=0.5)`: a string let go
- `flute(m, d)`
- `fid(m, d, br=3400)`
- `horn(m, d)`
- `strs(ch, t0, d, g, br=1700, a=0.5)`
- `play(seq, t0, b, g, f, bus=None, pan=0.08, k=1.05, oct=0)`
- `shaker(a, b, st, g=0.05)`
- `arpg(a, b, ch, st, g, pat=(0, 2, 3, 4, 3, 2), f=gtr, oct=0)`: picked chords
- `tdrum(ts, g)`: a hand drum
- `cymb(t, g=0.3, d=3.0)`
- `swell(t, d, g=0.25)`
- `load(k)`
- `shift(x, k)`
- `shout(n, t, g=0.5)`: five voices make a town: each is heard near, and again from other mouths further off
- `crowdroar(t, d, g, a=0.4)`
- `whee(t, g=0.1)`
- `cheer(t, d, g=1.0)`
- `kids(a, b, n)`
- `crickets(a, b, g=0.012)`
- `wind_(a, b, g=0.05)`
- `town(a, b, g=1.0)`
- `jig(a, b, g, lo=1500)`: the three on the bandstand, heard over the crowd
- `feet(a, b, st, g=0.2, soft=0, p=0)`
- `paper(t, g=0.12, d=0.4)`
- `shutter(t, g=0.4)`
- `boing(t, g=0.3)`
- `tbell(t, g=0.5, f=110)`
- `whist(d)`
- `feast(a, b, g=1.0)`: everybody who owns an instrument
- `grand(t0, mel_, ch, b, g, dr=1.0, top=1.0)`: everybody

### film8/sound.py
Every sound of FALLEN STAR 3, made from nothing (no samples), plus the licensed orchestra of MUSIC.md ($MUSIC = folder with the mp3 files), timed to timing.json and plan.json, ducked under the voices -> $WORK/mix.wav
- `cstep(t, g=0.8, pan=0)`: the two notes of the Celestial Step
- `hexon(t, g=0.5)`
- `hexhit(t, g=1.0, f=110)`
- `glassair(t, g=0.3)`
- `birdcry(t, d, g=0.4)`
- `skylance(t, f=88, pan=0, g=0.6)`
- `air(k)`
- `song(name, a, t0, t1, g=1.0, fi_=0.05, fo=0.8)`: second a of the track sounds at t0; it plays until t1, g times as loud as the measure

### film9/sound.py
Every sound of FALLEN STAR 4, made from nothing (no samples), plus the licensed orchestra of MUSIC.md ($MUSIC = folder with the mp3 files), timed to timing.json and plan.json, ducked under the voices -> $WORK/mix.wav
- `grind(d, f=38)`: a mountain sliding on a mountain
- `horn(d, f=49)`
- `lock_(t, g=0.5, pan=0, f=196)`
- `abyss_v(d, m=26)`: what the gate and the king have in common
- `heartk(t, g=1.0)`
- `drakecry(t, g=0.2, pan=0, f=520)`

## Finishing

### film6/finish.py
The pen: draws the 2D part of every effect over the rendered frames, the impact frames, grade, bloom, captions, cards -> mp4.
- `poly(im, p, c)`
- `stroke(im, p, w, c)`: a pen stroke that swells and thins: points, half widths
- `jag(a, b, j, seed, n=9)`
- `star(c, r0, r1, n, seed, sq=1.0)`
- `focus(im, c, col, n, seed, inner, k=1.0, wd=0.012)`: wedges that point at the blow
- `bits(im, al, t, n, col, k, kind)`: what the wind carries past the lens
- **class Pen**
  - `Pen.__init__()`
  - `Pen.light(c, r, col, k, p=2.0)`
- `draw(L, t, f)`
- `splat(im, c, col, seed, R)`
- `shockring(im, c, R, w, col, seed)`: one turn of a dry brush
- `impact(im0, ink, style, j, c, f)`
- `art(tx, i, who)`
- `words(lines, size, font, gap, y0, wght=None)`
- `goldtx(M_, t, k, sweep)`: letters cast in gold: bevel, sweep of light, glow
- `card(g, t)`: letters over the picture that was filmed for them
- `src(t)`: a blow hangs in the air for five frames, then time catches up
- `frame(f)`

### film9/finish.py
The pen of Episode 2 (film6/finish.py) with the words and the light of Episode 4.
- `_r(a, b, n=1)`
- `tone(g, t)`
