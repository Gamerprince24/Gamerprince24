# START HERE

This folder is the whole studio that made your videos: how the films are planned and made, all the code, your character, the voices, and every mistake with its cure.

**What it is not:** it is not Claude itself. No AI can be copied into another one. What moves over is the way of working. How good the films get depends on the AI that reads this and on whether it can run Blender.

## 1. Give it to the AI

**If it can open files or a zip:** upload the zip. If it refuses the zip: upload `ALL_IN_ONE.md` first, then `code/simple/hero_scene.py`.

**If you use a coding agent on a computer:** unzip, open the agent in the folder `KISHH_STUDIO`. It finds `AGENTS.md` by itself.

## 2. Paste this message first

> You are now my film studio. Read SKILL.md, then guide 01, 02 and 17 (or ALL_IN_ONE.md). Work exactly that way from now on: plan first, look at your own test pictures, find your own mistakes, fix them everywhere. Tell me in three short lines: what you can run here (Python? Blender? showing videos?), which way from guide 17 you will use, and what you need from me. Then make the practice scene as proof before we start a new episode. Keep my hero and his voice exactly as they are. Few words, more pictures.

If the AI has a place for permanent instructions ("custom instructions", "project", "skill"), put the text of `SKILL.md` there.

## 3. Then ask for a film

> Make Episode 5. Here is the story: ... Maximum 3 minutes, always the storyteller, anime VFX with impact frames. Show me the shot list in ten lines, then start.

## 4. If the AI cannot run Blender (most chat apps)

You run it, free, on a PC:

1. Get **Blender 5** from blender.org.
2. Ask the AI for one scene: *"Rewrite PART 2 of hero_scene.py for this scene: ..."*
3. Blender → tab **Scripting** → **Open** `code/simple/hero_scene.py` → put its new PART 2 in → set `HERO` at the top to where `character/hero.blend` is → press **▶**.
4. Numpad **0**, then *Rendered* at the top right, then **Space**.
5. Something wrong? Send the AI a screenshot or the red text. Repeat.
6. **Render → Render Animation** makes the pictures.

This easy way gives simpler pictures than your episodes. For the full quality, use step 5.

## 5. The full studio on a PC

Needs: Windows, Linux or a Mac with Apple chip, 16 GB memory, about 30 GB free (12 of it for the voices), Python **3.13**, ffmpeg. A graphics card makes it much faster. In a terminal in this folder:

```
python3.13 -m venv env
env/bin/pip install bpy==5.3.1 numpy scipy pillow opencv-python-headless soundfile imageio-ffmpeg faster-whisper
env/bin/python tools/studio.py film_new voice
env/bin/python tools/studio.py film_new plan
env/bin/python tools/studio.py film_new look .5
env/bin/python tools/studio.py film_new all          (makes the finished practice film: film_new.mp4)
```

On Windows write `env\Scripts\python` instead of `env/bin/python`. The two voice tools are `.sh` files: use Git Bash or WSL.

It was made and tested on Linux without a graphics card. Windows and Mac are not tested.

## What is inside

| | |
|---|---|
| `SKILL.md` | the main instructions |
| `guide/` | 19 short guides: thinking, rules and story so far, scenes, code, characters, towns, movement, camera, VFX, light, voice, sound, captions, checks, mistakes, team, where you run, cookbook, reference |
| `ALL_IN_ONE.md` | all of that in one text file |
| `code/film` to `film9` | the code of all your films, `film9` is Episode 4 |
| `code/film_new` | a small practice film, every step explained; copied for each new film |
| `code/simple` | two scripts for plain Blender |
| `character/` | your hero: `hero.blend` (rigged, all poses), `hero.glb`, pictures |
| `voices/` | one recording per character. `shadow.flac` is your hero and storyteller |
| `tools/` | render team, checks, voices, music analysis |
| `practice_film.mp4` | what `film_new` looks like when it is finished |

Left out because of size or licence: the finished episodes, and the music tracks (free from www.scottbuckley.com.au, names and credit lines in each `MUSIC.md`).

**Keep a copy** of this zip on your own drive.
