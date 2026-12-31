# 16. The team

The owner gave the studio a permanent team. It works on every film.

| Who | Job | Program |
|---|---|---|
| **You** | director: story, build, look, decide, fix | |
| **Renderer 1, 2** | draw pictures, each takes every second one | `film.py render` |
| **Checker** | looks at each picture as soon as its neighbours are there: broken, blank, jumping | `check.py` |
| **Finisher** | grades each finished ten seconds | `finisher.py` |
| **Extra member** (special films) | whatever that film needs most: second checker who reads every sheet, crowd maker, music cutter | |

`python tools/studio.py film10 team` starts all of them as **background programs**. They cost no tokens. You only look when there is something to see.

## Rules of the team

1. **Frozen copy.** The team works from a copy of the code (`work/FILM/frozen`), so you can go on editing.
2. **Order does not matter.** Any picture can be drawn by anybody at any time.
3. **Everything can be started twice.** What exists is skipped. Crash, power cut, time limit: same command again.
4. **The checker starts with the renderers**, not after them.
5. **A fix goes round the whole way:** you change the code → look at 3 pictures → `redo shot` (copies code to the frozen copy, removes *all* pictures of that shot and the graded part) → `team` again → look at the finished stretch.
6. Nobody marks their own work: the program that drew a picture does not decide that it is good.
7. Two renderers for 16 GB. More memory or a graphics card: `RENDERERS=3`.

## A production day

```
0:00  read request, one-page plan, script            you
0:20  clock with silent voices                       studio voice
0:25  voices start in the background                 record.sh
0:25  people, places, shots                          you (one small Blender at a time beside the voices)
2:30  voices ready -> voice, plan, sound             studio
2:45  dry, look, fix, look, fix                      you
4:00  team starts                                    2 + 1 + 1
      sound, music, check sheets, single fixes       you
11:00 join, check, last look, deliver
```

## If you have AI helpers (sub-agents)

They are costly. Use them only if the owner agrees, and only for work that is large, separate, and can be described in full. The programs above are enough for most films.

Give each helper **one** job with: goal in one sentence, the files to read, what it may change, what it must not touch, how it proves the result (test pictures, numbers), what to return (file names, 5 lines, no essays).

| Helper | Job | Proof |
|---|---|---|
| Writer | three versions of the last scene | reading time |
| Builder A / B | one place each, in its own file | 4 views at 35 % |
| Character maker | one villain in `cast.py` | front, side, back, faces, black shape |
| Critic | gets **only** the contact sheet and the checklist in guide 14, not your excuses | list: picture number, fault, how bad |
| Sound | effects for a list of marks | table of times, dB |

- Never two helpers in the same file.
- The critic is always somebody who did not make it. With no helper: come back after another task, look at the sheet as a stranger, and find at least three faults.
- You read the result yourself. "Helper says it is good" is not a check.
- Conflicts: story before beauty, owner's words before both.

## Fixing in order

Wrong story or word → hidden face or wrong person → broken, flickering → unclear action → sound off time → ugly light → small detail. Stop when only small details remain and the time is better spent on delivering.
