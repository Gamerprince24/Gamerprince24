# 8. Camera

`shoot(position, target, lens, hand=.6)`; `cu(rig,u,a0,a1,distance,lens)` portrait; `ph` portrait of a head anywhere; `dol` moves between two points; `orb` circles. `hand` is a trace of human holding: .3 calm, .8 walking, 1.5 + in a fight.

**Never zoom.** The lens stays the same in a shot. The camera travels, or it cuts.

## Upright picture (9:16)

- The world is tall. Use height: towers, falling, looking up, giants, stairs.
- People stand one behind the other rather than side by side. Two faces fit when one is near (shoulder, half) and one is deeper.
- Eyes at 30 to 40 % from the top. The words live at 72 to 84 % of the height: keep hands, faces and hits out of there. The outer 8 % and the lowest 12 % may be covered by the app.
- Fill: a person in a full shot takes 45 to 60 % of the height, not 20.

## Sizes

| Size | For | Distance and lens (character 5 high) |
|---|---|---|
| very wide | how big, how alone | 25-70, lens 20-28 |
| wide | who is where, big blows | 12-20, 24-32 |
| medium | gesture, walking | 7-9, 32-38 |
| close | lines, decisions | 4.3-5, 40-46 |
| detail | eye, hand, sign on the wrist, blade | 1.5-3, 50-70 |

Lens 20 to 28 makes power, speed and depth. 40 to 60 makes feeling and calm. Close with a wide lens (24 at 3 units) for a fist coming at us.

## Height

Low (z .6 to 1.5, looking up): power, giants, landings. Eye level (z 4 to 4.7): talk. High (z 12+): small, alone, map of a fight. Under the ground plane never.

## Movement and what it says

| Move | Says |
|---|---|
| slow sideways slide (.3-1 unit a second) | thinking, tension: the standard for lines |
| slow push past something near | arriving, discovering |
| backwards, him walking towards us | purpose |
| crane up from detail to wide | how much bigger it is |
| half circle, 90 to 200 degrees | awakening, choice |
| follow behind a dash, low | speed |
| kick on a hit: .15 s away, slow back | force |
| dead still | shock, the moment before |

Every shot moves a little, but one shot, one move. Ease in and out over the shot (`soft(u)`). Neighbouring moves flow in the same direction or oppose on purpose.

## Cutting

- Change size by two steps or the angle by 30 degrees or more, or it looks like a mistake.
- Cut on movement: 2 to 4 pictures after it starts.
- The point of interest of the new shot is where the eye was in the old one.
- Keep people on their side of the line.
- Rhythm: 2.2, 1.4, 1.0, .7, .4, **hold 2.8**. Not a metronome.
- Hide a change (new costume, other size of a creature) in a flash, smoke, a passing column.

## The camera hits things

The most frequent fault of all. Before you render, for every shot and for the *whole* travel (test at .15, .55, .92):

- Is the lens inside a wall, column, tree, cape, wing, crowd?
- Does something stand between lens and face? Arms (especially the arm that is drawn back: film from *that* arm's side turned away, or lower the arm), hats, hair, swords, other people's shoulders, fire.
- Do rings, dust, petals, embers or lanterns fly through the lens and fill it? Smaller radius, or start further away.
- Is the horizon cutting through a head? Is a column growing out of it?

Films 5 to 8 hide small props near the lens by themselves (`clear5`); film9 and film_new do not (`clear5=lambda i:set()`), there every camera is walked by hand. Trees and walls never hide themselves: hide the object in that one shot or move the camera.

If a shot cannot be saved in three tries, drop the idea and film it from the other side.

## Focus

Depth of field sparingly: `dof=True` in portraits, never when the background matters. In EEVEE without graphics card it is slow and grainy; haze and light separate as well.
