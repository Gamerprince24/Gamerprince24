# 6. Places and towns

## How to think a place

Answer five questions first: What was it for? What happened to it? What is its one symbol? Which two colours? Where will people stand, and what do we see behind them from each side?

Then build in layers, near to far:

1. **Touch:** pebbles, petals, a cup, chains, a rope. Things the size of a hand.
2. **Ground:** never a flat single colour. Slabs with joints, cracks, dirt, wet patches, grass at the edges, something that can light up.
3. **People-high:** walls, stalls, columns, rails, steps, bushes.
4. **Tall:** towers, trees, arches, statues, banners.
5. **Enormous:** the thing that makes a human tiny. A half ring in the hill, a clock tower, a statue of him.
6. **Far:** mountains, clouds, other islands, city lights, softened by haze.
7. **Air:** dust, motes, embers, snow, birds, light shafts.

A place is finished when the camera can look in any direction it needs and still finds four of the seven.

## Building

- `M=C.Mesh()` collects parts; `put(M,'Name','place',(x,y,z),turn,scale)` makes an object that belongs to that place. `again(o,'place',loc,rz,sc)` repeats it for almost no memory.
- `bx` block with chamfer, `lathe` anything turned (columns, bowls, barrels, bells), `M.tube` pipes, ropes, roots, trims, `rock`, `column6`, `spire`, `arch`, `window`, `house`, `chalet`, `cottage`, `stall`, `oaktree`, `pine`, `trunk`, `boughs`, `leafcloud`, `flowers`, `ivy`, `lantern`, `barrel`, `pot`, `bridge`, `guardian` (giant statue), `mountains`, `puffy` (clouds). See guide 19.
- **Always a fixed seed.** Vary height, turn, tilt, chips, colour of every copy. Nothing repeats visibly.
- Broken things: cut unevenly, rubble at the foot, dust, plants in cracks. Damage follows gravity.
- Leave a clear stage: about 12 units wide where people move, open towards the camera side.
- Ground is a grid with small squares near the action and large ones far away, height from a formula, which you also use to put feet on it (`ground_h(x,y)`).

## A town that is alive

- Streets are not straight lines of equal houses. Turn each house 3 to 12 degrees, change floors, roof, colour; let some lean out.
- Every house: base stones, frame or trim, door with step, windows with depth, shutters, sill, roof with separate tiles, chimney with smoke, gutter, one personal thing (laundry, sign, flower box, cat).
- Reasons: a well, a market, a baker with bread in the window, a workshop with sparks, a shrine. People do jobs, not "standing".
- Movement in every wide shot: smoke, cloth, birds, water, wheel, children running, lights going on.
- Height: stairs, bridges, terraces, towers in several distances.
- Story leaves marks: after the fight there is a hole in the roof in all later shots.
- Several quarters per film, each with its own colour and time of day.

## Painted materials instead of picture files

`nodesmat(name, fn, rough, metal)`: `fn` returns colour, height (bumps), light. Recipe for stone:

```python
def stone():
    p,(x,y,z)=_pos(); n=_noise(p,.35,6,.6); f=_noise(p,4.,4)          # big patches, fine grain
    cr=_voro(p,.42,'DISTANCE_TO_EDGE'); ck=1-cr.step(0,.035)          # joints and cracks
    c=_mixc(n.step(.3,.7),_rgb('a',(.10,.11,.16)),_rgb('b',(.27,.28,.36)))
    c=_mixc(ck*.9,c,_rgb('k',(.015,.015,.025)))
    return c, n*.6+f*.25-ck*1.2, ck*_val('lit',0.)*3                   # colour, bumps, light in the cracks
MV['starm']=nodesmat('n_floor',stone,.8)
# in a shot:  setm(MV['starm'],lit=.8)      the cracks glow
```

Three scales always: large patches, medium shapes, fine grain. Two or three close colours, not one. Edges lighter (worn), corners darker (dirt). Metals need something bright to reflect. A dial (`_val`) for whatever the story changes.

## Haze and size

Things get bigger when the air in front of them gets lighter. Far things take the horizon colour. Put one small known thing (a person, a bird, a door) next to the enormous thing, and move big things slowly.

## Test

Render the place from the four directions you will use, at 35 %, with its real mood. Look for: floating objects, holes at the edge of the world, repeated copies, two surfaces flickering, a too-bright wall behind a face, objects standing where the camera travels.
