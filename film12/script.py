"""FALLEN STAR: REBIRTH OF THE FIRST ANGEL. Episode 7, "The Fallen Wings": every line, how it is acted, and the silences and action beats between them.
script.py lines OUT.json  -> input for the voice desk (skill_pack/tools/voice)"""
import json,sys
ACT='A film actor in a real scene, not a reader: uneven rhythm, breaths, words that break or bite. '
_H="Male, mid twenties, American accent. Low, dark, slightly husky voice with a little breath in it"
VO={'aeron':_H+". ",'narr':_H+", close to the microphone. ",
'mala':"Male, late forties, refined British accent. The angel of judgment: a deep, hard, controlled voice, cold and arrogant, like a judge who enjoys the sentence, every consonant precise, never in a hurry. ",
'sera':"Male, forties, refined British accent. The ruler of heaven: a smooth, deep, quiet voice of cold elegance, noble, never in a hurry. ",
'herald':"Male, early twenties, British accent. A young soldier of heaven, respectful, out of breath, afraid of what he has to say. "}
# (id, who, words, direction, silence after) | ('@mark', seconds): something happens, nobody speaks but perhaps the storyteller
L=[('@open',8.6),
('m1','mala',"By order of the Supreme Archangel... the First Angel will be captured.","Reading a sentence aloud over a battlefield, cold, proud, a short pause before the verdict.",.10),
('@links',1.3),
('m2','mala',"His memories... end today.","Quiet, cruel, tasting the words.",.10),
('@army',2.2),
('@walk',4.6),('@land',2.5),
('k1','aeron',"Another angel?","Tired, dry, not afraid.",.35),
('m3','mala',"Malachor. Angel of Judgment.","His own name like a verdict, a long pause after it.",.30),
('k2','aeron',"Did Seraphiel send you?","Quiet, the name still hurts, anger under it.",.25),
('m4','mala',"He ordered your capture. Your memories are a danger to Heaven.","Matter of fact, contempt, slow on danger.",.30),
('k3','aeron',"Then Heaven is hiding something.","Calm, hard, sure of it.",.30),
('m5','mala',"Enough.","One word, cut off like a door, sudden cold anger.",.05),
('@erupt',1.3),('@dodge',4.4),('@step',2.5),('@strike',2.6),
('m6','mala',"You still believe your old power... will save you?","Amused, slow, pity from above, a cold smile.",.10),
('@sky',5.0),('@cage',2.6),
('m7','mala',"Divine... Binding!","A roar of command, the first word slow and low, the second a thunderclap.",.05),
('@bound',4.4),
('@look',1.6),
('s1','sera',"Do you think the kingdoms will ever understand what you created?","Young, warm, at peace, talking to his best friend, a smile in the voice, gentle wonder.",.35),
('k4','aeron',"We were supposed to protect them.","Broken, quiet, to somebody who is not there.",.25),
('s2','sera',"Forgive me, brother.","Quiet, shaking, tears in the throat, then decided.",.25),
('@close',9.8),
('m8','mala',"Forget the First Angel, Aeron. Accept your judgment.","Almost gentle, which is worse, a judge lowering the hammer, slow.",.45),
('@raise',1.3),
('k5','aeron',"No.","One word, very low, calm, final.",1.05),
('k6','aeron',"I remember... who I am.","Slow, rising from a whisper to something nobody can move, iron under the breath.",.20),
('@silent',2.4),('@pupil',1.5),('@burst',2.3),
('m9','mala',"What?","Shock, the breath stops, the arrogance gone for the first time.",.05),
('@crack',2.0),('@pillar',3.7),('@armor',5.4),('@wings',7.6),('@orbit',3.5),
('k7','aeron',"I am done running.","Deep, calm, enormous certainty, every word its own step.",.15),
('@shatter',2.8),
('@spears',2.1),('@rush',3.3),('@wave',1.9),('@clash',2.8),('@boom',4.4),
('m10','mala',"Those wings...","Out of breath, hurt, disbelief.",.10),
('@near',1.4),
('m11','mala',"The Fallen Angel...","A whisper, he knows the name from a prophecy, fear.",.35),
('k8','aeron',"Tell Seraphiel... I'm coming.","Very low, close, a promise and a threat, no hurry.",.25),
('@throne',1.7),
('g1','herald',"Supreme Archangel. Malachor has failed.","Kneeling, out of breath, afraid of the second sentence.",.15),
('@turn',1.1),
('g2','herald',"The First Angel... has awakened his fallen wings.","Nearly a whisper, he does not want to believe it.",.25),
('@lids',1.2),
('s3','sera',"Then Heaven has no choice.","Quiet, grief closed away behind duty.",.15),
('@seven',1.8),
('s4','sera',"Declare him... the enemy of Heaven.","Slow, cold, final, a door closing for ever.",.15),
('@above',8.4),('@black',.5),('@end',3.2)]
# the storyteller has the hero's own voice. (id, words, direction, during which beat, seconds into it)
N=[('n1',"After remembering the truth behind his betrayal, Aeron became Heaven's greatest threat once again.","Opening a dark legend by a fire, slow, low, a pause after betrayal, dread in the last words.",'@open',1.3),
('n2',"He felt it before he saw it. The sky itself had come for him.","Hushed, tense, leaning closer, a pause between the sentences.",'@walk',.3),
('n3',"Divine Binding. An ancient judgment, made to hold even the strongest of angels.","A warning told slowly, awe and dread, the first two words alone.",'@sky',.5),
('n4',"He had lost his kingdom. His wings. His brothers. And now Heaven wanted to take away the memories which remained.","Very slow, sad, each loss its own breath, quiet anger in the last words.",'@close',.3),
('n5',"And after thousands of years, the wings Heaven had destroyed finally returned.","Awe growing, warm and proud, the voice opens on the last word.",'@wings',.50),
('n6',"The whole Abyss saw that light. And so did Heaven.","Breathless, low, a long pause between the sentences.",'@boom',1.0),
('n7',"The First Angel had returned. And this time, Heaven would no longer be able to hide from him.","Slow, proud, dark promise, the last words almost a whisper.",'@above',.5)]
FIXED=('@black','@silent')   # beats that do not stretch when the film is fitted to LENGTH
LENGTH=178.6
LINES=[q for l in L for q in([l] if l[0][0]!='@' else [(i,'narr',w,d,0) for i,w,d,m,_ in N if m==l[0]])]
if __name__=='__main__': json.dump([[i,w,ACT+d,VO[who]] for i,who,w,d,_ in LINES if i not in('s1','s2')],open(sys.argv[2],'w')); print(len(LINES),'lines, beats',round(sum(l[1] for l in L if l[0][0]=='@'),1),'gaps',round(sum(l[4] for l in LINES),1))   # s1 and s2 are memories: last episode's own recordings
