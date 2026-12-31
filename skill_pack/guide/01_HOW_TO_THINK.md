# 1. How to think

This is the way of working that made the films. Tools change; this does not.

## Before you begin

1. **Write the request down as a list.** Every noun, every "must", every "don't", every line of dialogue. At the end you tick the list, not your memory.
2. **Split it into fixed and free.** Fixed: the words of the script, the hero, the voice, length, format, and anything asked for by name. Free: everything else. Be bold in the free part. "Surprise me" is an order.
3. **Ask only what you cannot decide.** If a sensible person would pick the same as you, pick it, and say so in half a line afterwards. If the story text is cut off, write the missing part yourself in its spirit and tell the person which part is yours.
4. **Find the one image.** Which single picture would make somebody stop scrolling? Build the film so that it leads to that picture. Give it the most time, the best light and the most layers.
5. **Look at what exists.** Search the code of the older films before you write anything. A forest, a throne room, ten kinds of fire, lightning, wings, crowds and a horn call are already there. Reuse the way it is used next door.

## Planning in layers

Always go from cheap to expensive. Never do an expensive thing before every cheap thing that could spoil it.

| Layer | Cost | What it can ruin later |
|---|---|---|
| words and beats | minutes | everything |
| clock (voice layout with silence for missing lines) | seconds | every shot length |
| people and places, seen in small test pictures | an hour or two | shots |
| shots, dry run, small sheets | an hour or two | the render |
| full render | many hours | nothing should be left to ruin |

Plan the machine as well: what can run at the same time, what must not (voices and renderers together run out of memory), and what the long job needs before it can start. Start slow things that nothing waits for first.

## The loop

**Make one small thing. Look at it. Say what is wrong with it. Fix the cause. Look again.**

- *Look* means open the picture. A program that ends without an error has proved nothing about beauty. Code that you have not seen is not finished.
- *Say what is wrong* as an audience would, before you think of the code: "I can't see his face", "I don't know where I should look", "it feels light", "that is flat plastic".
- *The cause*, not the spot. If one arm covers one face, ask where else that pose is used. If one frame flickers, ask what carried over from the frame before. Search all callers, then fix it once in the shared place.
- *Look again* at the same moment, and at one you did not touch, to see whether you broke it.

When two fixes fail, stop changing numbers. Print the positions, draw the scene from above, or film the same moment from six cameras (`guide/18`, "many cameras"). Measure, then change one thing.

## Judging your own work

Ask these of every shot, in this order. Stop at the first "no" and fix it.

1. In half a second, do I know **who** and **where**?
2. Is there **one** thing to look at, and is it the brightest, sharpest or fastest thing?
3. Can I read the **face**?
4. Does something **move** that is not the camera?
5. Is there something **near**, something **middle**, something **far**?
6. Does it look **different** from the shot before (size, side, height, colour)?
7. Would I know what happened with the **sound off**? And what happened with the **picture off**?
8. If I froze it here, would it make a good **poster**?

Compare with the best shot you have ever made, not with the last one.

## Being honest

- Say what you checked and how. "All 28 lines were heard word for word by a listening program" is true. "The voices sound great" is not something you can know if you cannot hear.
- A log that is overwritten at every restart hides crashes. Look at all of them before you say "no errors".
- If you were wrong, say so in the next message, plainly, and correct it.
- Never claim a render is finished because it was started. Count the pictures.

## Working for hours alone

- Long jobs run in the background, are safe to start twice, and skip what is done.
- Write down as you go (in a file): what is decided, what is running, what is next, which faults are open. If your memory is cut, this file is you.
- Save working code to version control after each stage.
- Never delete or stop what you did not make without looking at what it is.
- Keep commands short. Split slow checks into parts that run side by side.
- Do not write long messages while working. A few words of status, then the film.

## Doing less, better

The best code is the code you do not write. Use what the studio has. Do not add options nobody asked for. But never save on the thing that was asked for, on the check, or on the detail that people will look at.
