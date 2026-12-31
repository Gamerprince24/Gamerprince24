# 15. Every mistake made so far, and its cure

Read this once before each film. Each line cost hours.

## Pictures

| What you see | Cause | Cure |
|---|---|---|
| flicker, thing jumps in one picture | something carried over from the picture drawn before (door, colour, pose, hidden flag) | say everything in every shot, reset in `fresh`; draw alone and after another one, compare |
| pale patch flickers on glove, belt, sleeve, floor | two surfaces at the same place | at least .02 apart, or delete the hidden one |
| one second looks different within a shot | code changed in mid-render, old and new mixed | `redo` the whole shot, always; team renders from a frozen copy |
| blank or one-colour picture | lens inside something, or a disc of light in the lens | move camera, smaller ring; test start, middle, end |
| face hidden | arm drawn back on the camera's side, hat, hair, other person, fire, ribbon | film from the other side; lower the arm; move the effect behind |
| fear looks like a grin | open mouth alone | add `frown`, `sad` |
| mouth on the nose while talking | mouth moved, its shape keys not | move both, after all other changes to the head |
| smoke looks like rocks | few hard lumps | many billows, holes as it dies, three greys |
| fire salmon, gold cream | too bright for the view transform | lower strength, deeper colour, `KEEP` |
| cracks or rings float over people | drawn onto the finished picture | make it real geometry on the ground |
| ring, leaf, lantern, petals fill the picture | passes through the lens | smaller radius, clear zone 4 units round the camera |
| animal, monster, armour looks like toy blocks | made of boxes | curves, noise, layers (guide 5) |
| town looks empty | equal houses, nobody works | guide 6, "alive" |
| person slides | moved without steps | `go` |
| floats with bent knees | hips not lowered | `z` |
| arms splayed or in front of face in crowds | same pose, other body width | check poses for each `bulk` |
| crowd people pop or stand in each other | random numbers not fixed; too close | seed; print smallest distance |
| pose snaps at a cut | two shots of one action with different key lists | share the same list |
| impact frames feel like an error | too many, same style | 3 pictures, 5-6 for the biggest, alternate |
| picture brighter after impact frames | exposure not put back | same light before and after |
| hole in the roof repaired itself | damage only in one shot | damage is part of the scene function |
| size of somebody changes | scale typed by hand | one scale, in `cast` |
| end card pops back after fading | last beat shorter than the film | card lasts to the end |
| last pictures missing | render range ended early | count pictures = seconds x 60 |
| film looks soft, doubled | frames interpolated from fewer | draw all 60 |
| effect comes before the blow | time guessed | everything from `HIT` |

## Code

| Problem | Cure |
|---|---|
| `put()`, `mark`, `CORE` suddenly means something else | names clash between files; save the old one, or choose another |
| name with `_` not found after `from x import *` | import it by name |
| complex numbers | negative number to a power: `max(0,z)**1.5` |
| `KeyError 'end'` when going through times | `T['end']` is a number, the others are pairs |
| shot missing signs in the frozen copy | copy pictures too |
| object not found in a list | names differ; `assert len(list)` after collecting |
| `StructRNA of type Object has been removed` | the person was left out to save memory: name them in `CAST` in `film.py` |
| things vanish after importing a module | module clears the scene: import first |
| a helper drew into a shared array | give back copies |

## Computer

| Problem | Cure |
|---|---|
| process killed without a word | out of memory: two renderers at most on 16 GB, no voices beside them |
| "Segmentation fault" now and then | software drivers: run in a loop that starts again and skips what is done. Linux: `sysctl -w vm.max_map_count=1000000` |
| render stops after some hours | time limit of the machine: same command again, it goes on |
| disk full | delete old frames of delivered films; 10,000 pictures are about 5 to 10 GB |
| file too big to send | maxrate 7.5M |
| an old picture shows after a fix | viewer keeps old files: new file name for each sheet |

## Voice and sound

| Problem | Cure |
|---|---|
| "it sounds like AI", flat | acting direction per line, `ACT` sentence, several seeds |
| hero sounds like another person in each line | one fixed recording (guide 11) |
| a word is wrong or missing | other seed, spell for the ear |
| shout is only noise | other seed, other words |
| talks without a break | silences are beats in the script |
| too many words, silences squeezed | cut lines, do not speed up |
| voice under the hit | give way per line, at least 8 dB |
| clipping after export | -1.5 dB before AAC |
| sound late or early | take times from plan.json |

## Working

| Mistake | Better |
|---|---|
| said "no errors" after reading only the last log | logs are overwritten at restarts: count restarts, say exactly what was checked |
| said "finished" when it was only started | count files |
| rendered for hours, then found a hidden face | sheets first |
| fixed one place only | search for all of the same kind |
| long explanations | the owner wants the picture |
| redesigned the hero | never |
