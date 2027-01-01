"""FALLEN STAR: REBIRTH OF THE FIRST ANGEL. Episode 6, "The Forgotten War": every line, how it is acted, and the silences and action beats between them.
script.py lines OUT.json  -> input for the voice desk (skill_pack/tools/voice)"""
import json,sys
ACT='A film actor in a real scene, not a reader: uneven rhythm, breaths, words that break or bite. '
_H="Male, mid twenties, American accent. Low, dark, slightly husky voice with a little breath in it"
VO={'aeron':_H+". ",'narr':_H+", close to the microphone. ",
'varkaz':"Male, ageless, British accent. The king of the abyss: an extremely deep, slow, resonant bass voice from a huge chest, controlled and commanding, calm even in anger, ancient and intelligent. ",
'voice':"Ageless ancient spirit. A very soft, deep, slow, breathy whisper close to the ear, calm and mysterious. ",
'sera':"Male, forties, refined British accent. The ruler of heaven: a smooth, deep, quiet voice of cold elegance, noble, never in a hurry. ",
'entity':"Neither man nor woman, older than the stars. A gigantic, extremely low, slow, hollow voice, as if a mountain were breathing under the sea, every word drawn out, patient, without any anger. "}
# (id, who, words, direction, silence after) | ('@mark', seconds): something happens, nobody speaks but perhaps the storyteller
L=[('@open',10.0),
('k1','aeron',"You said the Seven Archangels betrayed me. Why?","Quiet, hard, anger held behind the teeth, the last word alone after a breath.",.30),
('v1','varkaz',"Because you discovered something... they wanted hidden forever.","Slow, grave, almost pity, a long breath in the middle.",.10),
('@relic',1.5),
('v2','varkaz',"Look into your past, First Angel.","A solemn invitation, deep and soft, like opening a door.",.05),
('@dive',3.0),('@heaven',8.2),
('s1','sera',"Do you think the kingdoms will ever understand what you created?","Young, warm, at peace, talking to his best friend, a smile in the voice, gentle wonder.",.35),
('k2','aeron',"They don't need to understand everything. They only need... to live without fear.","Gentle, warm, a quiet smile, sure of it, tender on the last words.",.20),
('@smile',1.5),('@seven',8.6),
('@library',7.0),('@symbol',3.2),('@vision',4.4),
('x1','voice',"The First Light... was never meant to remain divided.","A long slow whisper from behind the stars, solemn, ancient, sad.",.30),
('k3','aeron',"What... are you?","Hushed awe, barely a breath, afraid and drawn to it.",.20),
('@gone',1.4),
('s2','sera',"He found it.","A frightened whisper to himself, the breath stops before the last word, dread.",.15),
('@but',7.6),
('@council',3.0),
('k4','aeron',"Seraphiel. What is happening?","Friendly at first, then unsure, he feels that something is wrong.",.30),
('s3','sera',"You were never supposed to see... what lies beyond the First Creation.","Controlled, heavy, every word costs him something, he cannot look at his friend.",.20),
('k5','aeron',"Then help me understand it.","Open, pleading quietly, reaching out a hand.",.30),
('s4','sera',"You don't understand what you've awakened.","The calm cracks, fear under it, sharper, faster.",.05),
('@powers',10.),
('k6','aeron',"You're all... turning against me?","Disbelief, the voice breaks a little, looking from one face to the next.",.25),
('s5','sera',"We cannot allow you to continue.","Cold and formal, hiding behind duty, a judge.",.25),
('k7','aeron',"After everything we built together?","Deeply hurt, near tears, louder at the start and failing at the end.",.15),
('@lower',1.5),
('s6','sera',"I'm sorry... Aeron.","A broken whisper, real grief, his friend's name almost without voice.",.10),
('@unleash',2.3),('@six',4.3),
('k8','aeron',"Stop! We don't have to fight!","A desperate shout over a storm, begging, not threatening.",.10),
('s7','sera',"Forgive me, brother.","Quiet, shaking, tears in the throat, then decided.",.05),
('@attack',10.4),('@wall',4.6),('@flash',.9),('@shock',7.),('@feathers',3.0),
('k9','aeron',"Why...?","One word, almost no voice, a dying breath, a child's question.",.45),
('s8','sera',"Because you were becoming something... even Heaven could not control.","Slow, hollow, heartbroken, terrified of what he says.",.15),
('@last',7.4),
('@wake',3.4),
('k10','aeron',"Seraphiel...","Choked, on his knees, out of breath, the name hurts.",.75),
('k11','aeron',"We were brothers.","Empty, quiet, on the edge of tears.",.45),
('v3','varkaz',"Once.","One single word, very deep, soft, final.",.55),
('@hand',4.9),
('k12','aeron',"Why did he do it?","Nearly a whisper, lost, staring at his own hand.",.35),
('v4','varkaz',"Because the truth... frightened him more than the war itself.","Very slow, grave, a secret that he would rather keep.",.20),
('@eye',1.5),
('x2','voice',"You remember now.","A whisper right behind the ear, soft, almost pleased.",.60),
('x3','voice',"But you still don't know... what they were trying to prevent.","A slow whisper, a warning, each word further away.",.20),
('@create',3.6),
('e1','entity',"Seven thousand years...","Waking up, unbelievably slow and deep, each word a step of a giant.",.20),
('@lid',2.6),
('e2','entity',"Yet the First Angel... still remembers.","Slow, enormous, satisfied, it has been waiting for this.",.10),
('@wave',2.8),('@black',.5),('@end',3.3)]
# the storyteller has the hero's own voice. (id, words, direction, during which beat, seconds into it)
N=[('n1',"Every kingdom has a history. But some truths are buried so deeply, even the gods fear remembering them.","Opening a dark legend by a fire, slow, low, warm, a long pause after history, the end almost a whisper.",'@open',1.2),
('n2',"And so he opened his eyes in a Heaven no living soul remembers.","Soft wonder, warm, a man who sees his lost home again.",'@heaven',1.6),
('n3',"Before the betrayal, Aeron was more than Heaven's strongest angel. He was the one who brought the realms together.","Warm pride, slow and noble, love for what is lost in the last words.",'@seven',.5),
('n4',"But beneath the oldest library of Heaven, something had been waiting for him.","Mystery told quietly, leaning closer, tension grows, the last words very soft.",'@library',.3),
('n5',"But the discovery Aeron believed would unite the realms became the reason Heaven turned against him.","Heavy, slow, bitter, something closes in the last words.",'@but',.5),
('n6',"One by one, the brothers and sisters he trusted raised their power against him.","Tense, low, each word a nail, held back anger.",'@powers',.5),
('n7',"That day, Heaven burned brighter than the sun. And its very first light went out.","Shaken, almost no voice, a long pause between the sentences.",'@shock',1.1),
('n8',"They scattered his soul across the stars. But they could not scatter his memory.","Very slow, grief first, then a quiet hard promise in the last words.",'@last',1.9),
('n9',"The war was over. But the wound had only begun to hurt.","Close to the ear, tired, tender, sad.",'@hand',.5)]
FIXED=('@black','@flash')   # beats that do not stretch when the film is fitted to LENGTH
LENGTH=179.2
LINES=[q for l in L for q in([l] if l[0][0]!='@' else [(i,'narr',w,d,0) for i,w,d,m,_ in N if m==l[0]])]
if __name__=='__main__': json.dump([[i,w,ACT+d,VO[who]] for i,who,w,d,_ in LINES],open(sys.argv[2],'w')); print(len(LINES),'lines, beats',round(sum(l[1] for l in L if l[0][0]=='@'),1),'gaps',round(sum(l[4] for l in LINES),1))
