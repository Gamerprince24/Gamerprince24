# 10. Light, colour, materials, rendering

## Mood

A mood is one line in `MD`:

`(horizon, middle, top, nebula colour, nebula amount, stars, sky strength, sun direction, sun strength, sun colour)`

`mood(t,'starnight','stargold',k)` blends two of them, for an awakening or a sunset. Ready ones: look for `MD.update` / `MD=` in film4 to film9 (noon, forest, dusk, storm, heaven, city, dark, hell, dread, king, rage ...).

- **Two colours per place**, one warm, one cool, one of them 80 %. The power colour is the third and appears only with the power.
- The colour changes when the story turns.
- Darkness needs shapes: black sky, but a rim on people and one lit thing in the distance.

## Lighting people

`lights(head(KA), strength, side, k=key colour, r=rim colour)` puts three lights that follow a face:
- key 40 degrees to the side and above, warm or in the colour of the source we see
- fill weak, cooler
- rim from behind, the strongest: it cuts dark hair and dark coats out of a dark background

Rules: the face is brighter than what is behind it, or clearly darker (silhouette), never the same. Light comes from where the picture says (fire, window, sign). Lights that belong to effects flicker with them: `alight(i,point,energy,colour)`. For fear from below, for beauty from three-quarter above, for a villain only rim and eyes.

## Exposure and colour

- Colours in the code are linear, 0 to 1: skin around (.80,.55,.42), "black" cloth (.02,.02,.03), white marble (.62,.62,.72), never 1.
- Emission above about 6 turns to white. To keep fire red: lower strength, deeper colour (1,.07,.01).
- The view transform turns strong red to salmon and bright gold to cream. Go deeper and darker in the material and correct in `finish.py` (`KEEP`, `PLACE`).
- Check a grey copy of the picture: do you still see the hero at once?

## Materials

`mat(name,(r,g,b),roughness,emit=0,metal=0)`: skin .5, cloth .8, leather .55, wet stone .25, old metal .4, polished gold .2 with metal .95 and something bright to reflect. Painted ones with `nodesmat` (guide 6). Energy materials with `energy(name,fn)`: transparent, coloured, unlit, hard painted steps.

Glass and many transparent layers are slow: thin them out.

## Render settings that worked

| Setting | Value | Why |
|---|---|---|
| Blender | 5.x as Python module `bpy`, engine EEVEE | runs without window; works on CPU |
| delivered size | 1080x1920, 60 FPS | |
| drawn size | 120 % (1296x2304), 1 sample (`SAMPLES=1`), then scaled down | clean edges for much less time than several samples at 100 % |
| tests | 35 %, `look` | seconds each |
| soft shadows, reflections by ray tracing | off unless a shot needs it | speed |
| sun shadow resolution | limited (`shadow_maximum_resolution=.01`) | speed, no visible loss |
| fire and light objects | cast no shadow | speed, looks right |
| hidden things | `cull` leaves out what the camera cannot see | faster, same picture |
| pictures | JPEG quality 92 | small, no visible loss |
| motion blur | none in 3D; `d2('blur')`, `d2('whip')` on hits | clear anime pictures |

Without a graphics card expect 2 to 4 s per picture with two renderers: 9,900 pictures (2:45) in 6 to 8 hours. With a graphics card EEVEE is many times faster.

**Final file:** H.264, slow, crf 19, maxrate 14M, yuv420p, AAC 256k at -1.5 dB, faststart. `join` does it.

## Making it faster without making it worse

1. Build only the places the film uses (`USE`).
2. Do not draw what cannot be seen (`cull`), no shadows from energy.
3. Fewer transparent layers in front of each other, not fewer effects.
4. Copies share meshes (`again`).
5. Two renderers. A third on 16 GB is killed for lack of memory.
Never save by blending frames, 30 FPS, smaller size, or by leaving out checks.
