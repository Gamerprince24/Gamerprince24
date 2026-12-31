# 5. Characters, rigs, faces, creatures

## The block body (main cast)

1 unit = 1 stud. Feet at z=0, about 5 units tall, **facing -Y**. Left of the character is +X.

| Part | Size | Bone |
|---|---|---|
| head | about 1.2 wide, box with soft edges, centre z≈4.7 | head |
| torso | 2 x 1 x 2, z 2..4 | torso |
| arm | `bulk` x `bulk` x 2, shoulder z 3.8, elbow z 3 | armU, armL (.L/.R) |
| leg | 1 x 1 x 2, hip z 2, knee z 1 | legU, legL (.L/.R) |
| scarf or coat tails | cloth panels | tail, tip (.L/.R) |

Root bone: root. All bones use XYZ rotation. Weights blend smoothly across elbow and knee, so a limb bends instead of breaking. Every edge has a small bevel: sharp cubes look cheap, soft edges catch light.

**One mesh, one armature per person.** Build everything into `M=C.Mesh()` with a bone name as weight, then `C.make(...)` skins it.

```python
def guard(M):                                   # extra parts of one person: called by make(extra=...)
    st=mat('g_steel',(.35,.38,.44),.3,metal=.9); go=mat('g_gold',(1,.62,.18),.25,metal=.95)
    M.box((0,-.56,3.1),(1.7,.16,1.5),st,'torso',.08)                                        # breastplate
    for s in(-1,1): M.ball((s*1.5,0,3.95),.72,st,'armU.'+'RL'[s>0],(1,1,.7))                # shoulders, weighted to the upper arms
    M.tube([(.95*math.cos(a),.75*math.sin(a),4.05) for a in[i*math.pi/8 for i in range(17)]],.07,go,'torso')
r=cast(C.make('guard_',skin=(.70,.46,.34),top=(.10,.11,.16),hair='short',haircol=(.20,.10,.05),bulk=1.1,extra=guard),1.05,1.1)
```

`cast(rig, scale, bulk)` tells the studio about them (needed for shadows, hiding, `fist()`).

## Making different people

Change at least five of: height (.62 child, 1 normal, 1.35 captain, 2.1 king), bulk, skin, hair shape and colour, eye colour, clothes shape, one object, way of standing, voice. Silhouette first: could you tell them apart as black shapes?

**Detail that makes a block body look expensive**, in this order: hair of many separate locks (not a helmet), scarf and coat with thickness and folds, belt with buckle and pouches, stitched edges, metal trim with real reflections, one worn or asymmetrical thing, straps, small emblems. Armour is layered plates with bevels, engraved lines and glowing seams: not blocky.

Layer rule: any two surfaces must be at least .02 apart. Two at the same place flicker (gloves on hands, belts on shirts, sleeves on arms).

## The face

Eyes white, ring, iris, pupil, glint, lid; brows; mouth. They are flat pieces just in front of the head, moved by shape keys: `blink wide smile frown open angry sad lookL lookR`.

`face(KA, t, angry=.6, open=.3)` sets everything not named to zero, and blinks by itself.

| Feeling | Keys |
|---|---|
| calm | nothing, or smile .1 |
| fear | wide .8, sad .4, open .2, **frown .4** |
| grief | sad 1, blink .3, frown .5 |
| rage | angry 1, open .6, frown .3 |
| cold threat | angry .45, smile .25, head down |
| wonder | wide .5, open .15 |
| pain | blink .8, angry .5, open .5, frown .5 |
| effort | angry .9, open .35, frown .4 |

An open mouth alone reads as a **grin**. Fear, pain and grief always add frown or sad. If hair or a mask moves the mouth's base position, its shape keys must move by the same amount, or the mouth slides over the nose when speaking.

Talking: `say(KA,t,'k1',sad=.2)` opens the mouth with the loudness of that line. Lit eyes (`lit=1`, `goldeyes(k)`) mean power, not mood.

## Clothes for the story

Keep hero face, hair, scarf, headphones, colours. A costume is an extra-parts function on top of the same body (`cast9.travel`, `cast8.mantle`). One new outfit per story at most, and a reason for it.

## Weapons, wings, props

- A weapon is its own object with the grip at the origin and the blade along +Z, placed each frame from `fist(rig)`. See `held()` in film5, `zsword()` in film6, `greatsword()` in film9.
- `Wings(name, feather material, ...)` in `cast5.py`: hundreds of feathers on a moving arm; spread, flap, ruffle, glow are numbers. `film6` has wings of fire.
- Something carried is placed from the hands every frame; it never floats next to them.

## Creatures (never blocky)

Built from curves and noise, not boxes: `film3/beast3.py` (horns, plumes, hide, membranes, wolves, dragon, whale, birds, cat), `film4` (titan), `film9` (flying drakes, demons).

1. Start with a spine curve and a few radii (`tube` with a list of radii), then muscles as ellipsoids melted together (`melt`), then skin noise.
2. Head last and with the most detail: brow, jaw, teeth, eye sockets. Small bright eyes in a dark head.
3. Break the outline: horns, spikes, plumes, torn wings, tail.
4. Dark body with glowing cracks and hot eyes beats a coloured body.
5. Move the spine with a delay along it (`sin(t*w - i*.4)`), breathe with the chest, let weight arrive after the step.
6. Show it in steps: sound, shadow, eyes, part, whole next to something small.

## Crowds

30 different people are 6 builds with other colours, heights and phases. Nobody does the same thing at the same time: phase = index times a strange number. People at the back can be simple. Keep them out of each other (print distances) and out of the lens.

## Test a new person before using them

1. Front, side, three-quarter, back, in good light, big.
2. Every shape key at 1, close up.
3. `stand guard wind punch kneel fly` poses: do arms pass through armour, does cloth cut the legs?
4. As a black shape next to the hero.
