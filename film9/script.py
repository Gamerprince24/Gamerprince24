"""FALLEN STAR: REBIRTH OF THE FIRST ANGEL. Episode 4, "The Gate to Hell": every line, how it is acted, and the silences and action beats between them.
script.py lines OUT.json  -> input for ../film/qwen_voice.py (the acting); voices are then laid over it by ../film8/same_voice.py"""
import json,sys
ACT='A film actor in a real scene, not a reader: uneven rhythm, breaths, words that break or bite. '
VO={'aeron':"Male, mid twenties, American accent. Low, dark, slightly husky voice with a little breath in it. ",'narr':"Male, mid twenties, American accent. Low, dark, slightly husky voice with a little breath in it, close to the microphone. ",
'varkaz':"Male, ageless, British accent. The king of the abyss: an extremely deep, slow, resonant bass voice from a huge chest, controlled and commanding, calm even in anger, ancient and intelligent. ",
'voice':"Ageless ancient spirit. A very soft, deep, slow, breathy whisper close to the ear, calm and mysterious. ",
'captain':"Male, forties. A rough, gravelly, disciplined soldier's voice, deep and scarred, respectful. ",
'messenger':"Male, young, slightly high and thin raspy voice, a small nervous creature who bows while he speaks. ",
'guard':"Male, thirties. A hoarse, growling, aggressive soldier's voice. ",
'elder':"Male, sixties. A dry, cracked, bitter old soldier's voice. ",
'scout':"Male, twenties. A low breathy voice, quick and uneasy. "}
# (id, who, words, direction, silence after) | ('@mark', seconds): something happens, nobody speaks but perhaps the storyteller
L=[('@open',5.9),('@approach',7.4),('@kneel',1.7),('@touch',2.7),
('k1','aeron',"What is this place?","Hushed wonder, almost afraid to speak, a breath before the question.",0.15),
('@red',2.0),
('u1','voice',"Welcome back...","A long slow whisper, tender and terrible, like someone who has waited a very long time.",0.55),
('k2','aeron',"Who said that?","Startled, sharp, his heart racing, half a shout into the dark.",0.10),
('@calling',5.8),
('@split',2.9),('@rise',3.6),('@seal',3.4),('@vortex',5.6),
('u2','voice',"Do not trust the heavens.","An urgent whisper, a warning, slow and heavy with sorrow.",0.35),
('k3','aeron',"Who are you?","Demanding, frightened under it, voice rising against a storm.",0.10),
('@breath',2.1),('@enter',2.7),('@tunnel',3.3),
('@dark',1.7),('@fly1',3.9),('@fly2',8.6),('@cliff',3.6),
('d1','guard',"An angel?","Growling disbelief, a weapon coming up.",0.12),
('d2','elder',"Impossible. No angel has crossed the gate in centuries.","Scoffing, bitter, sure of himself, then less sure.",0.15),
('@sense',1.2),
('d3','scout',"Wait... that energy...","The voice dies away in fear, stepping backwards.",0.10),
('@retreat',1.5),
('k4','aeron',"Where am I?","Quiet, dazed, awe and dread in one breath.",0.12),
('@horn',3.3),('@felt',5.9),
('@throne',3.4),
('c1','captain',"My king. An angel has entered our territory.","Kneeling, tense, careful with every word.",0.70),
('v1','varkaz',"An angel?","Barely interested, bored, amused, without moving.",0.35),
('m1','messenger',"His energy is unlike anything we've encountered.","Trembling, stumbling, frightened of saying it.",0.10),
('@pulse',1.5),('@deep',5.9),('@flare',1.8),
('v2','varkaz',"That energy...","Very slow, the boredom falls off him, a memory waking up.",0.10),
('@vision',2.8),('@stand',3.3),
('v3','varkaz',"It can't be!","A roar that breaks out of a calm king, shock and awe, thunderous.",0.10),
('@quake',2.6),
('@walk',2.5),('@bow',3.0),
('k5','aeron',"What are you doing?","Confused, uneasy, turning from one to the other, a nervous half laugh.",0.10),
('@shadow',2.6),('@tilt',3.2),
('v4','varkaz',"So. You finally came back.","Slow, warm and dangerous, an old king greeting the dead.",0.12),
('@leap',2.3),('@land',2.6),('@clash',4.4),
('k6','aeron',"You know who I am?","Out of breath, desperate hope hidden under anger.",0.35),
('v5','varkaz',"I know who you were.","Low, close, solemn, almost gentle.",0.75),
('v6','varkaz',"And I know who killed you.","A whisper from a giant, cold rage held perfectly still.",0.12),
('@last',2.3),('@black',0.35),('@end',3.5)]
# the storyteller has the hero's own voice. (id, words, direction, during which beat, seconds into it)
N=[('n1',"In this world, Heaven ruled above, Hell ruled below, and humanity lived between them.","Opening a dark legend by a fire, slow, low, every world gets its own colour.",'@open',.35),
('n2',"But beneath the ruins of an ancient celestial city, Aeron discovered a secret neither realm wanted him to find.","Leaning in, hushed, building, a dangerous smile on secret.",'@approach',.15),
('n3',"And for the first time since his awakening, something was calling him from beneath the world.","Quiet dread, slowing down, the last words almost a whisper.",'@calling',.15),
('n4',"The gate had been sealed for thousands of years.","Awe, heavy and slow, over the sound of moving stone.",'@seal',.10),
('n5',"Yet it opened at the touch of the very soul it was designed to keep away.","Rising, breath catching, disbelief.",'@vortex',.15),
('n6',"Beyond the gate lay the Abyssal Kingdom.","Pure wonder and fear, grand, slow.",'@fly1',.55),
('n7',"A world of ancient monsters, forgotten kings, and creatures who remembered a war Heaven had erased from history.","Telling a forbidden story, each thing worse than the last, anger under the final words.",'@fly2',.10),
('n8',"But the moment Aeron stepped into the Abyss, something ancient had already felt his arrival.","Tense, quickening, then dropping to a cold hush.",'@felt',.15),
('n9',"Deep within the fortress, the ruler of Hell felt a presence he had not sensed since the forgotten war.","Slow, ominous, close to the ear.",'@deep',.10)]
FIXED=('@black',)   # beats that do not stretch when the film is fitted to LENGTH
LENGTH=165.
LINES=[q for l in L for q in([l] if l[0][0]!='@' else [(i,'narr',w,d,0) for i,w,d,m,_ in N if m==l[0]])]
if __name__=='__main__': json.dump([[i,w,ACT+d,VO[who]] for i,who,w,d,_ in LINES],open(sys.argv[2],'w')); print(len(LINES),'lines, beats',round(sum(l[1] for l in L if l[0][0]=='@'),1),'gaps',round(sum(l[4] for l in LINES),1))
