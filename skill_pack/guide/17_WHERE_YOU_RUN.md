# 17. Where you are running, and what then

First find out what you can do. Try it, do not assume:

1. Can I run commands? (`python --version`)
2. Can I install? (`pip install bpy`)
3. Can I open pictures I made?
4. How long may one command run? How much memory, disk?
5. Can I give files to the person?

## A. You have a computer with a terminal (coding agent, or the person's own PC)

Everything works. Set up once:

```
python3.13 -m venv env ; env/bin/pip install "bpy==5.*" numpy scipy pillow opencv-python-headless soundfile imageio-ffmpeg faster-whisper
ffmpeg must be installed (ffmpeg -version)
env/bin/python tools/studio.py film_new voice ; ... plan ; ... dry ; ... look .5
```

`bpy` wants exactly one Python version; if pip finds nothing, look at the page of `bpy` on pypi.org for the matching one. No window and no graphics card needed (Linux without either: install `libegl1 libgl1 libxkbcommon0 libsm6 libxi6 libxxf86vm1 libxfixes3`). Windows: `env\Scripts\python`, and Git Bash or WSL for the two `.sh` files.

## B. You can run code, but only for short times, or memory is small

- Draw in small pieces; every command skips what is done. `film.py times OUT t,t,t 35` for tests.
- Smaller first: `studio.py FILM team 60` gives a complete preview in a quarter of the time.
- Save finished parts outside before the machine is wiped.
- If bpy cannot be installed: do A's work as code and let the person run it (C).

## C. You cannot run anything (chat only)

You still are director, writer, animator. The person has the free program Blender. Then:

1. Plan as in guides 1 to 3. Show the shot table, short.
2. Write **one complete Blender script**, following `code/simple/lesson.py`: same six ideas (materials, joints, poses with timing, effects, camera, light), with real keyframes, no other files, Blender 5 compatible, clears the scene first, ends by setting the render output.
3. Tell them in four lines: Blender → *Scripting* → *New* → paste → ▶ → *Render → Render Animation*.
4. Ask for **a screenshot or the exact error text** and correct from it. You are blind: put `print` lines and check positions with arithmetic (distance fist to target, lens to objects).
5. Work in small steps: hero alone → place → one shot → next shot. One file per shot is fine.
6. If they have Python on the PC, give them files for this studio instead (`script.py`, `world.py`, `shots.py`, `sound.py`) and the commands from START_HERE.

Do not say that you rendered something if you could not.

## D. Files too many to upload

`ALL_IN_ONE.md` holds this file and all guides. The most useful code after that, in this order: `code/film_new/*.py`, `code/film4/stage.py`, `code/film4/moves.py`, `code/film/chars.py`, `code/film9/shots9.py`.

## Long work and short memory

If your memory of the conversation is limited, keep `work/NOTES.md`: request word for word, decisions, what is done, what runs, next step, open faults. Read it at the start of each turn. Read a guide when you need it, not all at once.
