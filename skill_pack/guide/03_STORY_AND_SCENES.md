# 3. Story and scenes

## From an idea to a film, step by step

1. **One sentence:** *Who* wants *what*, *what* stands in the way, and *what changes*. "A boy touches a gate that should not know his hand, and the king behind it does."
2. **The hook (first 2 to 4 seconds).** Either the world's rule ("In this town, everyone had power. Everyone except me.") or a shocking picture with a question in it (a sword falls from heaven; a star breathes under a floor). No logo, no slow fade, no hello.
3. **The turn.** One moment after which nothing is as before. It sits at 55 to 70 % of the film and gets the biggest picture.
4. **The last question.** The final 5 seconds open something new: eyes open in the dark, "And I know who killed you." Then black, then the card. Never explain after that.
5. **Beats between.** Each scene must change something: a danger gets closer, somebody learns something, a power costs something. If a scene can be cut without missing it, cut it.

## The shape that works

| Part | Share | Job |
|---|---|---|
| Hook | 3-5 % | one impossible picture or sentence |
| World | 10-15 % | where, who, what is normal, one warm or funny detail |
| Disturbance | 15 % | something is wrong; silence; a sign |
| Rise | 25-30 % | the first clash, each exchange different from the last |
| The quiet before | 5 % | everything stops, sound drops away, a face |
| The turn | 15 % | awakening, reveal, biggest hit |
| What it cost | 10 % | reaction shots, few words |
| New question | 5 % | the villain, the eyes, the last line |
| Card | 3 s | title, episode, "to be continued" |

For 2:45 that is roughly 28 lines, 60 to 90 shots, 5 places.

## Write lines that can be acted

- Short. 3 to 9 words. A line longer than 12 words is two lines.
- One feeling per line, and say in `script.py` *how* it is spoken: "almost laughing, then the last word cold".
- People do not explain what we can see. If the picture says it, cut the line.
- Spell for the ear: names the voice says wrong are written as they sound, only in the voice job list.
- The storyteller says what the picture cannot: time, meaning, irony. He never describes the action. 5 to 9 storyteller lines in a 2:45 film, never over somebody who is speaking.
- Give the words that matter air: .35 s of silence before, .5 to 1.2 s after.
- **Given dialogue is sacred.** Use the owner's words exactly. If something will not fit in the time, make room in the pictures.

## Silence is a scene

Speech should fill 30 to 45 % of a story film. Silences are where animation, music and faces live. In `script.py` a silence is a beat: `('@charge',1.5)`. Name beats after what happens in them; shots, sound and captions all hang from those names.

## From beats to shots

Write a table before you write code:

```
beat      sec   what changes            shot (size, side, height, move)            light       sound
@open     4.6   a star breathes         big close, low, drifting back              violet/gold heartbeat, one bell
@open+    2.4   how big, how alone      very wide, high, small man enters left     violet      wind
@walk     1.7   who he is               face, lens goes back with him              gold rim    steps on stone
k1        1.4   "You waited for me."    close, eyes upper third, slides right      gold key    near silence
@charge   1.5   he winds up             side of the drawn arm, low                 dark->gold  rising tone, sucks in
@strike   2.6   the blow                side on, wide; impact frames; then wide    white->gold silence, then everything
```

Rules for the table:
- **Every phrase gets its own picture.** 1 to 2.5 s for normal shots, .3 to .9 s inside fights, 3 to 5 s for a reveal or a feeling.
- Two neighbours never share size **and** side **and** height.
- A new place starts wide or with a detail that could only be from there; never with a talking head.
- Reveal a big thing in steps: its effect, its shadow or eyes, a part, the whole beside a tiny hero.
- After every hit one shot shows what it did (the world, or a face). Reaction is half of power.
- Put a running thread through the film: a mark that grows, a number, a repeated sound, a prop that comes back.
- End each shot on movement, start the next on movement.

## Fights are conversations

Establish distance → first attack → reaction → answer → new angle → escalate → the hit you remember → quiet. Every exchange tells who is stronger *now*. No attack repeats. Somebody must learn something. The ground, the walls, the air pay for every blow.

## Comedy, feeling

One to three words after something serious. A warm detail early (a supper, a scarf, a promise) makes the danger real later. Let a character *not* say the thing and let the face do it.

## Making it original

- Mix two things that do not belong together (a gate and a heartbeat; a throne room in an attic).
- Take the first idea, throw it away, take the third.
- Give each place one symbol, each power one shape and one sound, each person one habit.
- Never use names, faces, voices, logos, music or scenes from existing shows. "In the mood of" is a direction for light and energy, not something to copy.

## Check before moving on

Read the whole script aloud against a clock. Is it under 180 s? Does it make sense with only the storyteller? With only the pictures? Is the best thing at 60 %, not at 20 %? Does each named must-have from the request appear? Then run `voice` and use the real clock.
