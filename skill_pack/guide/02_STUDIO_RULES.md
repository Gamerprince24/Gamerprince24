# 2. The studio: rules, the channel, the story so far

## Standing rules from the owner

These came from their own messages while the films were made. They hold for every film until the owner changes them.

**Film**
- Vertical 9:16, 1080x1920, 60 FPS, English, never longer than 3 minutes. The final file under 400 MB.
- Same main character in everything. **Never redesign** the hero. Clothes may change when the story calls for it.
- Original stories, places, creatures and music. No show footage, no copied characters, no actor's cloned voice.
- Main cast in Roblox style (blocky). **Not** blocky: armour details, animals, monsters, towns, nature, transformations, effects.
- Supporting characters are different people in each story: size, clothes, hair, age, way of standing.
- Towns and places full of detail and life, and several places per film, not one.
- The camera **never zooms in on characters**. It moves, it is placed well, it cuts.
- Rich anime effects: impact frames, some of them long, energy, lightning, trails, debris, shockwaves. "Like it's literally an anime."
- No laggy movement. Smooth animation, delivered as a rendered video.
- Every important action has its own sound.

**Voice**
- The hero's voice is **Shadow**. The storyteller is the same voice and is in **every** film.
- The voice never changes, whatever the story, unless the hero grows old.
- Real emotion, breaths, uneven rhythm, pauses. Nobody talks without a break. It must not sound like AI.

**Work**
- "Make no mistakes." If one is named, fix it fully and everywhere, and learn it for all later films (`guide/15`).
- Render to the end without stopping. Use the team on every film; add a member for special ones.
- Very few words while working. Send pictures, voices and videos instead of explanations.
- Be frugal: reuse, do not start extra AI helpers, do not repeat checks that say nothing new.
- Say limits plainly.

**Before every delivery**: the mp4, three to five pictures, music credits for the description, one or two lines of what was skipped or not checked.

## The hero

White, messy hair with one black streak. Pale blue-green eyes, calm, a little tired. Black headphones with a silver cross. Red scarf with two long tails. Dark coat over a light shirt, silver cross, dark trousers, belt. Quiet, observant, brave, kinder than he looks. When power wakes: golden eyes, golden lines on skin and coat, golden light. See `character/`.

In code: `cast2.py` holds his final body and head, `cast4.hero()` the look used since film 4, `cast5.hero()` adds the golden markings, `cast9.traveller()` the travel clothes of Episode 4.

## The films so far

| Folder | Film | New in it |
|---|---|---|
| film | The Invisible Aura | block people, faces, first town, sound kit |
| film2 | In This Town, He Paid Everyone To Fall | the hero's final look, a big town |
| film3 | In This Town, The Shadow King Chose Me | sculpted creatures, large sound kit, giant clocktower town |
| film4 | The Boy Who Challenged the Gods | the anime stage: painted effects, fights, impact frames, magic circles |
| film5 | FALLEN STAR 1: The Angel Who Fell | wings, forest, village, heaven's throne room, golden markings |
| film6 | FALLEN STAR 2: Heaven's Executioner | Azrael, fire wings, falling trees and columns, the finishing desk used since |
| film7 | One More Night Together (New Year) | fireworks, festival, crowds, friends, children, music on beat |
| film8 | FALLEN STAR 3: The First Archangel | celestial city, light guard of hexagons, Celestial Step, the voice method, the team |
| film9 | FALLEN STAR 4: The Gate to Hell | gate and vortex, abyssal kingdom, Varkaz, demon soldiers |
| film_new | practice film and template | copy this for every new film |

## FALLEN STAR: REBIRTH OF THE FIRST ANGEL (10 episodes planned)

**Premise.** He was once the first angel, the strongest being in Heaven. After a rebellion his name was erased and his soul cast out, to be reborn as a human. Thousands of years later he wakes in a world where Heaven rules the skies, Hell waits beneath the earth, and humanity lives between. The angels have one rule: never let the First Angel remember who he was. Somebody in Heaven has just broken it.

**So far**
1. *The Angel Who Fell.* A wounded angel recognises Aeron, a quiet young man in a village. They fight. A voice says "Remember...". First awakening: gold eyes, gold marks. The angel warns Heaven. Seraphiel: "Impossible. He's alive." Seven signs light up.
2. *Heaven's Executioner.* Seraphiel sends Azrael, angel of war, crimson and gold, six wings of fire. Aeron tells Lyra. The duel in the ruins of a sealed gate; Azrael tests him rather than kills him.
3. *The First Archangel.* Thrown through the gate into a dead celestial city with a giant statue of himself. "You were always faster": the **Celestial Step** (golden sign under the foot, afterimages, sharp trail of light, two bell notes). Azrael yields and tells part of the truth. Seraphiel, by the golden mirror: "Awaken Malachor." Two golden eyes open in the dark.
4. *The Gate to Hell.* Under broken temple stones his touch wakes a gate. A whisper: "Welcome back... Do not trust the heavens." Through the vortex to the Abyssal Kingdom. Its king, Varkaz, feels a presence he has not felt since the forgotten war, kneels to nobody, leaps down and crosses swords with him. "I know who you were. And I know who killed you." Aeron's eyes turn gold. Cut.

**Next: Episode 5.** The story comes from the owner. Open questions to pay off some day: who killed him, who broke the rule in Heaven, whose the whispering voice is, what Malachor will judge, why the gate knew his hand.

**Saved, do not spend early.** The full angel form and his **own wings: not before Episode 7**. Until then only eyes, markings, aura, step, glimpses in memory with the face hidden.

**People**

| Who | Look | Power, colour | Voice |
|---|---|---|---|
| Aeron Vale | the hero | primordial gold, black | Shadow |
| Lyra | warm, brave friend, no powers | | bright, a smile in it |
| Seraphiel | white and gold armour, six radiant wings, crown, huge sword | gold, white | smooth, quiet, cold |
| Azrael | crimson-gold armour, six wings of flame | war, crimson fire | deep, rough, proud |
| Malachor | black-gold armour, chains, deep cowl, only eyes seen | judgment, black and gold | not heard yet |
| Valerion / Elyndra / Thael / Orion | not seen yet, only their signs | time silver-blue / light / storms electric blue / void purple | |
| Varkaz | huge, layered obsidian armour, crimson seams, two great horns, burning crown above his head, cape, slab of a sword | Abyssal Dominion, crimson-black | extremely deep, calm, British |
| his captain, messenger, soldiers Gor, Eld, Syx, Brak, Vesh, Moru | all different | small crimson | `voices/voices.json` |
| the voice | never shown | a crimson-violet mist | whisper |

**Look of the world.** Human world warm and natural. Heaven gold, white, cool blue. Abyss black, crimson, violet, rivers of fire. Awakening: brilliant gold against darkened surroundings.
