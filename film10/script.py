"""FALLEN STAR: REBIRTH OF THE FIRST ANGEL. Episode 5, "The Demon General": every line, how it is acted, and the silences and action beats between them.
script.py lines OUT.json  -> input for ../film/qwen_voice.py (the acting); voices are then laid over it by ../film8/same_voice.py"""
import json,sys
ACT='A film actor in a real scene, not a reader: uneven rhythm, breaths, words that break or bite. '
VO={'aeron':"Male, mid twenties, American accent. Low, dark, slightly husky voice with a little breath in it. ",'narr':"Male, mid twenties, American accent. Low, dark, slightly husky voice with a little breath in it, close to the microphone. ",
'varkaz':"Male, ageless, British accent. The king of the abyss: an extremely deep, slow, resonant bass voice from a huge chest, controlled and commanding, calm even in anger, ancient and intelligent. ",
'voice':"Ageless ancient spirit. A very soft, deep, slow, breathy whisper close to the ear, calm and mysterious. ",
'razeth':"Male, late forties. A demon general: a very deep, rough, hoarse voice like iron dragged over gravel, commanding, proud, hard consonants, a growl in the throat, the voice of a man who has shouted over a thousand battles. "}
# (id, who, words, direction, silence after) | ('@mark', seconds): something happens, nobody speaks but perhaps the storyteller
L=[('@open',8.4),
('v1','varkaz',"You have returned... after all these centuries.","Slow, almost tender, an old king looking at a ghost, a long breath before the last words.",.45),
('k1','aeron',"Tell me what happened to me.","Quiet and hard, fear held down, he has waited too long for this.",.15),
('@rise',3.0),
('v2','varkaz',"First... you must survive my general.","Calm, a dark amusement, each word a step down a stair.",.10),
('@door',3.0),('@steps',3.3),('@enter',5.4),
('r1','razeth',"So this is the First Angel?","Contempt and curiosity, looking him up and down, a low growling laugh under the first word.",.95),
('r2','razeth',"You look weaker than the legends described.","Leaning in, disappointed, a slow insult, bites on weaker.",.12),
('@legend',6.6),
('r3','razeth',"Show me whether those legends were true!","A command on a battlefield, rising to a shout, hungry for the fight.",.05),
('@shift',2.9),('@first',6.6),
('r4','razeth',"Is this all the First Angel has left?","Mocking roar between two blows, out of the chest, teeth together.",.05),
('@combo',6.0),('@slam',4.7),
('k2','aeron',"You're stronger... than the angel I fought.","Out of breath, hurt, honest surprise, getting up while he speaks.",.25),
('r5','razeth',"And I'm only getting started.","Low, slow, a terrible smile, growling pleasure.",.10),
('@berserk',12.6),('@roar',2.7),('@vanish',1.5),('@above',4.7),
('@quiet',9.6),
('u1','voice',"Remember the power... before the realms were divided.","A long slow whisper from very far away, tender, ancient, almost a prayer.",.20),
('@sphere',3.2),
('k3','aeron',"What... is this power?","Hushed awe, barely a breath, the first word alone, afraid and drawn to it.",.10),
('@charge',2.3),('@meet',9.6),('@burst',3.5),('@silence',1.8),
('@watch',2.0),
('v3','varkaz',"So... the power of origin... has begun to awaken.","Very slow, shaken under perfect control, a fear he has not felt for ages, almost a whisper.",.15),
('@stand',2.3),
('r6','razeth',"That power... It should not exist.","Broken breath, all pride gone, dread, very quiet for so huge a man.",.30),
('k4','aeron',"Tell me the truth. What happened during the rebellion?","Steady at first, then it breaks out of him, demanding, a wound in the voice.",.45),
('v4','varkaz',"Your rebellion... was never what Heaven told you.","Low, solemn, a judge reading a forgotten verdict.",.95),
('v5','varkaz',"Seven angels betrayed you, because they feared what you were about to discover.","Quiet cold anger for another man's sake, slows down on feared.",.25),
('k5','aeron',"What was I going to discover?","Nearly a whisper, he is not sure that he wants the answer.",.85),
('v6','varkaz',"The truth... about the first creation.","The deepest whisper of a giant, awe, like opening a grave.",.25),
('@question',6.3),('@symbol',3.4),('@black',.45),('@end',3.1)]
# the storyteller has the hero's own voice. (id, words, direction, during which beat, seconds into it)
N=[('n1',"Deep beneath the world of men, the king of demons finally stood before the soul Heaven had tried to erase.","Opening a dark legend by a fire, slow, low, warm, a pause after men, anger hidden in the last word.",'@open',.90),
('n2',"Among the creatures of the Abyss, Razeth was known as the warrior who had never surrendered.","A warning told quietly, respect and dread, the last two words slow and heavy.",'@legend',.15),
('n3',"But Razeth had not yet revealed his true power. The Demon General was about to unleash his Infernal Berserk.","Tense, building, the breath gets shorter, the last two words like an iron door.",'@berserk',.9),
('n4',"Then something impossible happened. The power inside Aeron did not reject the darkness. It began to understand it.","Hushed, amazed, almost not believing it, a long pause before the last sentence, which is a whisper.",'@quiet',1.5),
('n5',"And for the first time, Aeron began to question everything Heaven had taught the world.","Slow, heavy, close to the ear, something breaks quietly in the last words.",'@question',.20)]
FIXED=('@black',)   # beats that do not stretch when the film is fitted to LENGTH
LENGTH=174.
LINES=[q for l in L for q in([l] if l[0][0]!='@' else [(i,'narr',w,d,0) for i,w,d,m,_ in N if m==l[0]])]
if __name__=='__main__': json.dump([[i,w,ACT+d,VO[who]] for i,who,w,d,_ in LINES],open(sys.argv[2],'w')); print(len(LINES),'lines, beats',round(sum(l[1] for l in L if l[0][0]=='@'),1),'gaps',round(sum(l[4] for l in LINES),1))
