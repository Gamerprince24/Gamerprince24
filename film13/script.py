"""FALLEN STAR: REBIRTH OF THE FIRST ANGEL. Episode 8, "War Between Realms": every line, how it is acted, and the silences and action beats between them.
script.py lines OUT.json  -> input for the voice desk (skill_pack/tools/voice)"""
import json,sys
ACT='A film actor in a real scene, not a reader: uneven rhythm, breaths, words that break or bite. '
_H="Male, mid twenties, American accent. Low, dark, slightly husky voice with a little breath in it"
VO={'aeron':_H+". ",'narr':_H+", close to the microphone. ",
'varkaz':"Male, fifties, British accent. The king of the abyss: an enormous, very deep, slow, gravelly voice, royal and ancient, full of weight, a growl under every word. ",
'nyxara':"Female, mid thirties, soft foreign elegance, British accent. The queen of shadows: a low, velvet, smoky voice, slow, secretive, almost a whisper, as if she already knows how it ends. ",
'sera':"Male, forties, refined British accent. The ruler of heaven: a smooth, deep, quiet voice of cold elegance, noble, never in a hurry. ",
'lyra':"Female, early twenties, American accent. Bright, warm, lively voice, a childhood friend who cares. ",
'comm':"Male, forties, British accent. A battle commander of heaven: a big, bright, ringing voice that carries over an army. "}
# (id, who, words, direction, silence after) | ('@mark', seconds): something happens, nobody speaks but perhaps the storyteller
L=[('@girl',4.0),('@split',3.6),('@pour',10.6),('@black1',.35),('@title',2.3),
('@descend',5.0),('@hell',4.6),('@vark',3.4),
('v1','varkaz',"So... Heaven finally decided to show its face.","Dark amusement, looking up at an army of light, a long pause after the first word.",.15),
('@nyx',2.2),
('x1','nyxara',"This war will destroy more than either kingdom expects.","Quiet, close, a warning she does not explain.",.30),
('v2','varkaz',"Then let the heavens witness what they buried.","Old rage held down, rising on the last words.",.20),
('@face',7.4),
('@raise',1.1),
('c1','comm',"For Heaven!","A battle cry with the whole chest, sword in the air, the second word long and ringing.",.10),
('@hand',.9),
('v3','varkaz',"Let the Abyss answer!","A roar of command that shakes the ground, every word a hammer.",.05),
('@charge',3.2),('@meet',2.5),('@spears',2.6),('@giant',3.3),('@shield',3.6),('@archers',2.2),('@beam',4.6),('@war',8.4),
('@road',3.4),('@beast',2.6),
('l1','lyra',"Everyone, run!","Screaming over chaos, terrified and brave, the last word torn out.",.05),
('@streak',2.7),('@wings',2.3),
('k1','aeron',"You're not getting past me.","Very low, calm, a promise, iron under the breath.",.10),
('@rushb',1.5),('@step',1.8),('@strike',3.2),('@crash',1.9),
('l2','lyra',"Aeron... what have you become?","Barely a voice, she knows the face and not what stands in front of her, fear and love.",.45),
('k2','aeron',"I don't know anymore.","Quiet, honest, tired, almost ashamed.",.30),
('@choice',9.4),
('@hush',3.2),
('v4','varkaz',"Seraphiel.","One name, barely breathed, hatred and for the first time fear.",.15),
('@seal',4.2),('@descent',8.8),('@touch',2.8),('@kneel',2.3),
('s1','sera',"Seven thousand years...","Slow, calm, almost tender, terrible.",.95),
('s2','sera',"And you still refuse to disappear.","Quiet, cold, no anger at all.",.35),
('k3','aeron',"Why did you betray me?","Hurt under control, the voice nearly breaks on betray.",.45),
('s3','sera',"You still don't understand what you were protecting.","Patient, sad, above him, slow on protecting.",.15),
('v5','varkaz',"Enough lies, Seraphiel!","Bursting out, a growl that becomes a shout.",.35),
('s4','sera',"This matter concerns the First Angel.","Not looking at who spoke, flat, bored, final.",.30),
('@silence',2.4),
('k4','aeron',"I'm done running from Heaven.","Deep, calm, every word its own step.",.35),
('s5','sera',"Then come, and face your judgment.","Calm, cold, an invitation to an execution.",.30),
('k5','aeron',"I will. But this time...","Low, a breath before the second sentence, something waking up in it.",.10),
('@eyes',1.1),
('k6','aeron',"I won't let you take anything from me again.","Slow burn, grief turned into power, hard on anything and again.",.10),
('@sword',2.8),('@power',3.2),
('x2','nyxara',"The war has only begun.","A whisper to nobody, she smiles and is afraid.",.10),
('@launch',3.4),('@freeze',5.9),('@flash',.7),('@last',4.4),('@end',3.2)]
# the storyteller has the hero's own voice. (id, words, direction, during which beat, seconds into it)
N=[('n1',"Seven thousand years ago, Heaven and Hell fought a war no human was meant to witness. But now... that war had returned to the world of men.","Opening a dark legend by a fire, slow, grave, a long pause after but now, dread in the last words.",'@pour',.2),
('n2',"The armies of Heaven and Hell had entered the Mortal World. And neither side intended to retreat.","Low, tense, the second sentence colder and slower.",'@face',.3),
('n3',"The first clash shook the mountains. Every strike changed the battlefield. Every explosion brought the war closer to the village.","Urgent, breath short, each sentence bigger than the last, then quiet fear on village.",'@war',.2),
('n4',"But Aeron had made his choice. Whatever Heaven called him, whatever Hell feared him for, he would not allow the people he cared about to suffer.","Warm, proud, steady, soft on the people he cared about.",'@choice',.3),
('n5',"Then the Supreme Archangel himself descended. The one who once stood beside Aeron... and the one who helped destroy him.","Hushed awe, a long pause, then bitter and low.",'@descent',.5),
('n6',"And when the First Angel finally faced the brother who betrayed him...","Slow, holding its breath, hanging in the air.",'@freeze',.5),
('n7',"The fate of all three realms would hang in the balance.","Very deep, slow, final, a door closing in the dark.",'@last',.5)]
FIXED=('@black1','@flash')   # beats that do not stretch when the film is fitted to LENGTH
LENGTH=179.0
LINES=[q for l in L for q in([l] if l[0][0]!='@' else [(i,'narr',w,d,0) for i,w,d,m,_ in N if m==l[0]])]
if __name__=='__main__': json.dump([[i,w,ACT+d,VO[who]] for i,who,w,d,_ in LINES],open(sys.argv[2],'w')); print(len(LINES),'lines, beats',round(sum(l[1] for l in L if l[0][0]=='@'),1),'gaps',round(sum(l[4] for l in LINES),1))
