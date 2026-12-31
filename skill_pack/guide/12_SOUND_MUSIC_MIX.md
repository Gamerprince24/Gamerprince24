# 12. Sound effects, music, mix

All effects are made from numbers (`numpy`): nothing to license. `P(sound, second, loudness, pan)` places one. The toolbox: `film/synth.py`, `film3/kit.py`, and the "hands" of film5, 6, 8, 9.

## Order of work

1. **Air.** Every place has a constant bed: wind, hall, lava, forest, crowd. Never digital silence, except on purpose.
2. **Bodies.** Steps on the right ground, cloth, breath, armour plates.
3. **Actions.** Each visible action has its own sound at the exact picture.
4. **Powers.** Each power has its voice (guide 9).
5. **Big moments**, built in layers.
6. **Score.** 7. **Mix.**

## Layers of a big hit

| When | What | Tool |
|---|---|---|
| -1.0 to -.1 | rising tone, air pulled in | `riser`, `suck`, reversed `shimmer` |
| -.06 to 0 | **silence** | `HUSH` |
| 0 | click or crack: tells the ear *when* | `crack`, `clink`, `imp` |
| 0 | body, 60-150 Hz | `thud`, `boom`, `taiko` |
| 0 | the material: steel, stone, glass, light | `clink`, `rocks`, `shards`, `zap`, `divine` |
| +.02 | sub, 25-60 Hz, long | `sub`, `boom(3.4,38)` |
| +.2 to 3 | debris, rumble, ringing, echo | `rocks`, `rumble`, `bell`, `thunder` |

Change pitch, length and side each time. Same sword, three blows: 220, 260, 190 Hz.

Small things sell big ones: a scarf before the dash, dust trickling after the blow, chain links settling.

**Real time, not guessed time.** Hits, landings, steps come from `plan.json` (`PLAN['marks']['HIT']`) or `S['k1']`. If a shot moves, the sound moves. Light arrives before sound for far things (+.1 to .4 s).

Steps: `steps(start,end,gap,loud)`, gap = step length / speed (walk .5 to .55, run .28 to .32).

## Music

**Where it breathes.** Loud music all the time is no music. Plan for each scene: how loud, how many instruments, how fast. Silent or one note before the most important line and before the biggest hit.

| Scene | Music |
|---|---|
| hook | one deep hit, single note, choir far away |
| ordinary life | piano or plucked strings, major with one wrong note |
| something is wrong | drone, slow beat of the heart, high thin strings |
| fight | driving low strings in sixteenths, drums on 1 and 3, brass in short blows |
| awakening | choir rises step by step, bass enters at the light |
| reveal of the villain | low brass, two notes, slow drum |
| cliffhanger | swell, cut dead at black, one bell |

Made score: `pad`, `choir`, `piano`, `mbox`, `stab`, `ost` (driving strings), `hits`, `chords`, `mel`, `fanfare`, `drive`. MIDI numbers; D minor 38 50 57 62 65. One small melody for the hero (3 to 5 notes) in every film, played differently.

**Finished music.** Only tracks whose licence allows it, and credit them. This channel has used Scott Buckley (CC-BY 4.0): credit line for each track in the video description, see `code/film9/MUSIC.md`. Download from the artist's own site. A song is not free because it is on YouTube, and never pull sound out of YouTube videos.

How to use a track:
1. `python tools/music/analyse.py track.mp3`: key, tempo, the seconds where it lifts.
2. Put the biggest lift exactly on your biggest hit: `song('name', second_in_track, t0, t1, loud, fade_in, fade_out)`.
3. Change tracks under a big hit or in silence, with related keys. 3 to 5 tracks in a 2:45 film.
4. Cut on the beat. Keep effects in tune if they ring (bells, hums).

## Mix

- Voices are king: every line at least **8 dB** above everything else while it is spoken. The desk does it: the bed goes down .07 s before the words and comes back after.
- `LOUD` sets how strongly each scene's bed gives way. `BIG` lists hits that may come through for the first .2 s, except over a line.
- `HUSH` cuts sound to nothing before the biggest hits: this makes them feel twice as loud.
- Quiet scenes about -20 to -24 dB, fights -9 to -13. Contrast is what feels loud, not the limit.
- Bass in the middle, small things to the sides. Something from the left in the picture sounds from the left.
- Peak: -1.5 dB before AAC, because compression adds peaks.
- Phones have no bass: every deep hit needs a part above 200 Hz.

`sound` prints "voice above bed" for every line that is less than 9 dB clear. Fix those.

## Checks

Each line heard word for word in the **final** mix (`check`). No sound cut off at a shot change. No clicks (always a few ms of fade). Nothing sounds where nothing happens, nothing happens without sound. The loudest second belongs to the biggest hit.
