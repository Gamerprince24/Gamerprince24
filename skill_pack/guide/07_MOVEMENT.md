# 7. Movement: poses, timing, fights, facing, eyelines

There are no keyframe curves to draw, but the thinking is the same as in anime: strong key poses, and the *time between them* tells the weight. `track` is your keyframe list:

```python
him(t,track(t,[(c0,'stand'), (c0+.55,WINDUP,'o'), (HIT-.12,WINDUP), (HIT,STRIKE,'i'), (HIT+.5,STRIKE), (HIT+1.2,'guard')]))
#              time  pose     time     pose   how it arrives
```

Eases: `s` smooth, `o` fast then settling (hits landing, dashes), `i` slow then fast (falling, striking), `x` almost instantly there, `b` overshoots, `l` even (machines only).

## Six anime rules

1. **Anticipation.** Move the wrong way first. A punch turns the body away for .3 to .6 s. The bigger the hit the longer the wait.
2. **Contact is fast.** From wind-up to contact 2 to 5 pictures. Slower looks weak.
3. **Hold.** After contact the pose stands almost still for 6 to 14 pictures while everything around it flies. Then recovery, slowly.
4. **The whole body does it.** Hips and torso first, then shoulder, arm, fist; head stays on the enemy; the back leg pushes; coat, hair and scarf arrive late.
5. **Line.** One clear curve from the back foot through the body to the fist. Exaggerate it by a third more than feels right.
6. **Contrast.** Fast needs slow next to it. Slow the time (`t` runs at .15) for a third of a second before the biggest hit.

## A pose in numbers

`B(t=, h=, l=, r=, el=, er=, a=, b=, ka=, kb=, z=)`, angles in radians:

| | |
|---|---|
| `t` | torso: lean forward, lean sideways, twist |
| `h` | head: nod (+ down), tilt, turn |
| `l`, `r` | left, right upper arm: forward/up (1.57 = straight ahead, 3 = up), out to the side, twist |
| `el`, `er` | elbows bend |
| `a`, `b` | left, right leg: forward, out |
| `ka`, `kb` | knees bend |
| `z` | hips down (- .4 deep stance) |

32 ready poses in `film4/moves.py` (`PO`): stand guard wind punch windl hook upper duck block blockup hurt gut fly limp kneel kneelup crouch land up smash chamber kick heel heeld cast castup open hang roar sit bound sweep back. Start from the nearest, change it, give it a name. Look at it from the front **and** from the camera.

If both knees bend, the hips must go down (`z`), or the feet float. If the torso twists, the head twists back so that the eyes stay on target.

## Nobody is a statue

`alive(pose,t,rig)` adds breathing, weight shift, small corrections, with another phase for each person. On top: blinking, a look to something, a finger or a scarf. Listeners react: a blink, half a step back, a turned head. Someone waiting shifts weight every 2 to 4 seconds.

## Walking

`go(r,t,start,end,(x,y),(x,y))` walks or runs so that step length fits the way: feet do not slide. Walk 2.1 units a step, run 3.9. Speed about 3 to 4 units a second for a walk, 9 to 14 for a run. Heavy characters: longer steps, slower, body drops at each contact, ground shakes, sound .02 s after.

Never simply move somebody across the ground in a standing pose. If a cut lands in the middle of a walk, start the walk earlier than the shot.

## Weight, flying, landing

- Thrown: fold first (gut pose), then fly in an arc `p+v*q-.5*g*q*q`, limbs trailing behind, spin a little, hit, bounce once low, slide, dust, stay down for a moment.
- Landing: one knee, one hand, hips lowest .08 s after contact, dust ring, then slowly up.
- Hovering: slow up-down, legs hang, cloth moves, a light under the feet.
- Heavy swords: the body leans against the weight, the blade arrives after the hands and pulls them on.

## The six ideas of an anime hit, in time

```
-0.60  wind-up, light and air pulled in, sound rises
-0.06  sound drops to nothing
 0.00  contact. 1st picture normal
+0.02  impact frames: 3 pictures (5 or 6 for the biggest), ink on white / white on black / colour
+0.07  flash, ring, sparks, debris, camera kicked away from the blow
+0.10  hold 6-14 pictures, everything around flies
+0.35  second ring, dust rolls out, the world breaks (column falls, windows)
+0.80  consequence: a face
```

`hit(t,HIT,point,colour,...)` gives burst, sparks, flare, bent air and blur in one call; you add ground, debris, light, reaction.

## Fight choreography

- Write it as a list: who attacks, with what, from where, what the other does, who has the advantage after it, what breaks.
- 3 to 6 exchanges, each a different idea: straight, sweep, from above, thrown object, block that costs something, dodge that gives an opening, a trick.
- Keep the line between the two people. If A is left of B he stays left, until one shot shows him crossing.
- Distance changes all the time: far, close, thrown apart, dash.
- One shot = one idea. .3 to .9 s each, but after three quick ones, one wide shot that shows where everybody is.
- A blow must **reach**: compute the target point from the enemy (`chest(KB)`) and place the attacker so that the fist gets there at `HIT`. Print the distance; under .5 is contact.
- Teleports: afterimages, a blade of light, air sucked in where he left, 3 to 5 empty pictures, dust where he arrives, and then the hit. Fast, but the eye must be able to follow.

## Facing

People look along **-Y** at yaw 0. `yaw=pi` looks along +Y. To look from a to b: `yw(a,b)`.

Checklist for each shot with two people:
- Does the speaker's **face** point within 60 degrees of the camera? If not, turn the camera, not the story.
- Are both turned a bit to the camera (15 to 25 degrees "cheat") rather than exactly at each other?
- Backs only when the back is the point (cape, wings, alone before something huge).

## Eyelines

- Eyes lead: eyes move first, the head follows .1 s later, the body .3 s later.
- `face(...,lookL=.8)` / `lookR` moves the eyes; `P(rig,'head',nod,tilt,turn)` the head.
- In a close shot of A, A looks to the side where B is, a little past the lens, never into it (except the hook or the last picture).
- Height: talking to a giant means head up; the king looks down. Match in both shots.
- Everyone in a crowd looks at the same event, with different delays of 0 to .5 s.

## Cloth and hair

Tails and tips: `P(KA,'tail.L',...)`, `P(KA,'tip.L',...)`, or `wind=.6` in `me(...)`. They follow the body late, and swing on after it stopped. In a blast they point away from the blast for half a second. Never through the ground, never over the face.

## Smooth, not laggy

60 real pictures per second, no frame blending. Things that jump by accident come from: a different pose at the cut between two shots of one action (use the same `track` in both), `round`, random numbers that change per frame, angles that jump from +pi to -pi. On purpose you may animate a hit "on twos" (`two(t,t0,24)`) for the hand-drawn feel; never a walk or the camera.
