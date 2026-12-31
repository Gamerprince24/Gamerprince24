# 4. How the code is built

```
KISHH_STUDIO/
  code/film ... film9   the finished films. Each adds something new and borrows the rest
  code/film_new         the practice film and template: copy it with  studio.py film10 new
  tools/studio.py       one command for every step
  voices/  character/   who they are
  work/FILM/            everything that is made: frames, sound, plan (never edit, safe to delete)
```

## One film = six files

| File | What it says | Read by |
|---|---|---|
| `script.py` | lines, acting, silences, beats, length | everything |
| `voice.py` | who gets which room and effect; lays recordings on the clock | gives `voice.wav`, `timing.json`, `env.npy` |
| `world.py` | new places and materials, moods | film.py |
| `shots.py` | one function per shot | film.py |
| `sound.py` | air, actions, score, music, mix | gives `mix.wav` |
| `finish.py` | 2D effects, impact frames, colour, captions, title | the finisher |

`film.py` loads the studio (all characters, effects and helpers of the earlier films), then your world and shots, then either writes the plan or draws. `plan.json` is how pictures and sound agree: shot starts, hits, impact frames, marks.

**Order:** `script → voice → plan → sound` and `plan → render → finish → join`. After any change of `script.py`, run `voice`, `plan` and `sound` again.

## Time

- `t` is seconds in the film. Frame = `t*60`.
- `S_('k1')`, `S_('@strike')`: when a line or beat starts. `ap('@open',.56)`: 56 % into a beat. Never type a second by hand; when a line gets longer everything moves with it.
- A shot is `@sh(start) def name(t,u)`; `u` runs 0 to 1 through it. It ends where the next one starts.
- `ss(t,a,b)`: 0 before a, 1 after b, smooth between. `bump(t,a,b,c,d)`: up between a and b, down between c and d. `lerp`, `mix`. `soft(u)`: a camera's ease. Almost all animation is these five and `sin`.

## The law: a picture remembers nothing

`fresh()` puts the scene back as it was built before every picture. Your shot must then say everything: which place, mood, who stands where, which face, which effects, which camera, which light. Consequences:

- Random numbers come from a fixed seed (`random.Random(7)`), never from the clock.
- Things that fly are formulas of the time since they were thrown (`p + v*q - 4.9*g*q*q`), not simulations.
- If two shots share an event (the smoke of the blow before), both call it with the same start time.
- If you add an object or material value that a shot changes, make sure it is set in *every* shot that shows it, or reset in `fresh`.
- Test: draw frame 500 alone, and after frame 900. They must be the same.

This is why two renderers can work on one film, why a crash costs nothing, and why one bad picture can be redrawn alone.

## Showing and hiding

`show('starhole')` shows one place and hides all others; people and effects are hidden until something places them this frame (`me(...)`, `.set(...)`, `.burst(...)`). A film can hold ten places at no cost to the pictures that do not use them, only memory. `USE` in `film.py` picks which finished places of older films are built at all: leave out what you do not need. `CAST` next to it does the same for people: only those you name are kept (`'AZ'` Azrael, `'SE'` Seraphiel, `'LY'` Lyra, `'SO'` the angel, `'VI'` villagers). Forgetting it gives `StructRNA of type Object has been removed`. Malachor and the hero's mantle are made by `cast8.malachor()` and `cast8.risen()`.

## Lists the film fills

- `HT['strike']=(HIT,'gold',6)`: drawn impact frames, style and number of pictures.
- `BEATS.append((HIT,1.6))`: the camera feels it.
- `MA_('HIT',HIT)`: a moment sound and finishing must know.
- `d2(kind, points, ...)`: an effect painted onto the finished picture in `finish.py` at the place where the 3D point is.

## Style of the code

Dense on purpose: one line per thought, short names, a comment only for *why*. When you extend it, look at how the newest film does the same thing and copy that. Prefer a new line in `shots.py` to a new class. Search first: `grep -rn "def lightning\|bolts(" code/`.

When you borrow by text (`s[s.index('A'):s.index('B')]`), assert that the markers exist, so that a change breaks loudly.

## Adding to the studio

- New person: function in `world.py` or a `cast.py`, returns a rig; `KB=cast(newman(),1.0)`; then `pose(KB,alive(...))`, `put(KB,x,y,yaw=...)`, `face(KB,t,...)` in each shot (look at `me` in `film9/moods9.py`). Guide 5.
- New place: `M=C.Mesh(); ...; put(M,'Name','place',(x,y,z),turn)`; mood in `MD`. Guide 6.
- New effect: first try to combine the fifteen that exist. Guide 9.

## Which film to open for what

forest film4, film5 · village film5 · big town with people film2, film3 · throne room film5, film9 · ruins, falling things film6 · celestial city, statue, bridges film8 · lava kingdom, fortress, gate, vortex film9 · snow, fireworks, crowd, food stalls film7 · creatures, wolves, dragons, whale film3 · titan film4 · demons film9 · wings film5 (light), film6 (fire) · sword fights film6, film8 · fist fight film4.
