# 11. Voices and script timing

Everything here is free and runs on the computer itself: no account, no credits.

## The method

1. **Act.** Qwen3-TTS *VoiceDesign* speaks each line from a description of the person and a direction for *this* line. It acts well, but every line is a slightly different person.
2. **Same person.** Chatterbox voice conversion lays that acting onto the character's **one fixed recording** in `voices/`. Feeling, rhythm and breath stay; the person becomes the same each time.
3. **Choose.** Two or three takes with different seeds; measured for right words, same person, natural pitch, liveliness; the best goes to `code/FILM/takes/ID.mp3`.

`bash tools/voice/setup.sh` once (about 12 GB), then `bash tools/voice/record.sh film10 "23 37 11"` in the background. About a minute per line and seed without a graphics card.

**Never** make the hero or the storyteller from the description alone and use that directly; never use another recording than `voices/shadow.flac`; never pitch the hero up or down afterwards.

## Directing a line

In `script.py`: `("k1","aeron","You waited for me.","Quiet, certain, a small breath before the last word.",.35)`.

A direction has three parts: feeling, how it moves within the line, one physical thing.

| Weak | Strong |
|---|---|
| "sad" | "Holding it together; the last word almost does not come out; swallows." |
| "angry" | "Quiet first, then *killed* bites; teeth together." |
| "scared" | "Breath too fast, whispering so that nobody hears, voice cracks on *gate*." |
| "epic narrator" | "Low, by a fire, a secret; long pause before the last three words, colder." |

Every direction starts with the actor sentence in `ACT` ("A film actor in a real scene, not a reader: uneven rhythm, breaths, words that break or bite"). Without it, lines sound read.

Shouts: write them in words that can be shouted (open vowels, short), direct "from the chest, hoarse at the end". If a take comes out as whispering noise without voice, use another seed.

Laughs, sighs, breaths: direct them, or write a short sound ("Hah."). Not in brackets, they may be read out.

## A new character

1. Describe: sex, age, accent, height of voice, texture, temperament. Twenty words.
2. Make 4 to 6 test sentences with different seeds, pick the one that is *him*. Needs 3 to 8 s of clean speech, no music, no room.
3. Save as `voices/name.flac` (mono, 24 kHz), enter in `voices/voices.json`. That is now this person for ever.
4. Make voices of one film clearly different: height, speed, accent, age.
5. Only invented voices. Never clone an actor, singer or any real person who did not agree.

## Rooms and effects

`voice.py`: `FX` = (pitch, tempo, loudness, effect) for each person: `dark` adds an octave below, `ghost` a thin echo above. Never on the hero. `space(id)` = (seconds, amount) of echo:

| Place | seconds, amount |
|---|---|
| storyteller | .30, .03 (close to the ear) |
| outside | 1.8, .10 |
| ruins, square | 2.4, .17 |
| great hall | 3.6, .26 |
| inside the head | 4.5, .85 |

## Timing

- `studio.py FILM voice` lays all lines and silences on the clock and stretches the silences so that the film ends exactly at `LENGTH`. "silences x1.09" is fine. Below .75 you have too many words: cut lines. Above 1.3: too much air: add a beat.
- No line starts sooner than .25 s after another person's line, except interruptions (-.05 to .1).
- Breath .3 s before an important line, silence .5 to 1.2 s after it.
- The storyteller sits inside a beat at an offset. "NARRATION RUNS OVER" means the beat is too short.
- Missing takes are replaced by silence of the right length, so you can work on pictures while voices are made.
- A pause in the middle of a line is shortened to .44 s automatically. Need a longer one? Make two lines.

## Checking a voice without ears

- Words: a listening program hears 100 % of the script (`choose.py`, `hear.py`). Under .99: another seed or another spelling.
- Same person: above .80 for `same`.
- Hero pitch: middle 78 to 115 Hz. Very lively lines may go higher.
- Alive: above 2.0; flat reading is below.
- If you can hear audio: listen for metallic tone, swallowed ends, wrong stress, laughter in a sad line.
- Say honestly that measurements are not ears, and send the owner two or three lines before a long render if the method changed.

## If you cannot run these models

Take any voice tool that keeps **one saved voice** for each person and accepts acting directions. Use `voices/shadow.flac` as the reference (it is an invented voice, made for this channel). Save each line as `takes/ID.mp3`; everything else works the same. Or record a person who agrees and put step 2 over it.

## Memory

The acting model needs about 8 GB, changing the voice about 4. **Never at the same time as two renderers** on 16 GB: something gets killed. Voices first, or renders first.
