"""FALLEN STAR: REBIRTH OF THE FIRST ANGEL. Episode 3, "The First Archangel": every line, how it is acted, and the silences and action beats between them.
script.py lines OUT.json  -> input for ../film/qwen_voice.py (the acting); voices are then laid over it by same_voice.py"""
import json,sys
ACT='A film actor in a real scene, not a reader: uneven rhythm, breaths, words that break or bite. '
VO={'aeron':"Male, mid twenties, American accent. Low, dark, slightly husky voice with a little breath in it. ",'narr':"Male, mid twenties, American accent. Low, dark, slightly husky voice with a little breath in it, close to the microphone. ",
'azrael':"Male, late thirties, British accent. The angel of war: very deep, rough, powerful chest voice with gravel and fire in it, proud, amused and dangerous, a veteran who loves a worthy enemy. ",
'soldier':"Male, twenties, British accent. A young disciplined soldier of heaven, respectful and tense, clear noble voice. ",
'voice':"Ageless ancient spirit. A very soft, deep, slow, breathy whisper close to the ear, calm and mysterious. ",
'sera':"Male, forties, refined British accent. Smooth, deep, quiet and controlled voice, cold elegance, the ruler of heaven who never needs to shout. "}
# (id, who, words, direction, silence after) | ('@mark', seconds): something happens, nobody speaks
L=[('@open',3.3),
('z1','azrael',"You have no idea how much power you've lost.","Growling low with contempt and pity, savouring every word, a hard stress on lost.",0.22),
('k1','aeron',"Then stop talking and show me.","Out of breath but not afraid, jaw tight, a cold furious dare.",0.10),
('@vanish',1.75),('@launch',2.35),
('z2','azrael',"Still confident?","Mocking, amused, almost laughing at him.",0.20),
('@fallin',3.1),('@city',3.9),
('k2','aeron',"Where are we?","Hushed, dazed, awe and fear in the same breath.",0.26),
('z3','azrael',"A place you should remember.","Quiet for once, heavy, old grief under the pride.",0.20),
('@statue',2.7),
('k3','aeron',"Why does that statue look like me?","Stunned, nearly a whisper, his voice cracks on me.",0.25),
('@blade',0.8),
('z4','azrael',"Because this city was built in your honor.","Slow, solemn, bitter, each word a stone.",0.62),
('z5','azrael',"Before you betrayed Heaven.","Low, shaking with old rage, spat out through his teeth.",0.15),
('@shock',1.4),
('@charge',2.2),('@cut1',2.0),('@cut2',2.7),('@wave',3.6),('@rise',2.9),('@land',1.3),
('z6','azrael',"Your old body would have blocked that!","Roaring across a battlefield, laughing with the joy of the fight.",0.12),
('k4','aeron',"I'm not the person you remember!","Shouting with everything he has, anger and pain, voice breaking.",0.10),
('@pause',0.75),
('z7','azrael',"That's exactly what makes you dangerous.","The laughter is gone. Quiet, serious, a man who has just become afraid.",0.12),
('@storm',3.1),
('@quiet',2.7),('@memory',3.2),
('u1','voice',"You never needed to chase your enemies.","A long slow whisper, tender, like a father to a sleeping child.",0.40),
('@eyes',1.0),
('u2','voice',"You were always faster.","A whisper with a smile in it, proud, certain.",0.20),
('@awake',3.5),
('k5','aeron',"Celestial... Step.","Very quiet and slow, breathing out, utterly calm, deadly certain.",0.06),
('@gone',2.5),('@hit1',2.0),('@hit2',2.7),('@ring',3.0),
('@dust',1.9),
('z8','azrael',"That technique...","Hoarse, breathless disbelief, barely a voice.",0.30),
('k6','aeron',"Tell me who I was.","Low, steady, a command with a plea hidden inside it.",0.30),
('@look',1.0),
('z9','azrael',"You weren't simply the strongest angel.","Gentle, reverent, tears held back in a rough voice.",0.62),
('z10','azrael',"You were the reason Heaven existed.","Almost a sob, awe, very slow.",0.15),
('@stun',2.8),
('@mirror',1.5),
('o1','soldier',"Azrael has failed to eliminate him.","Kneeling, frightened of the answer, trying to keep his voice steady.",0.25),
('@stand',0.7),
('s1','sera',"Then I will send someone who knows the truth.","Very quiet, silken, cold, a threat wrapped in courtesy.",0.30),
('s2','sera',"Awaken Malachor.","Almost inaudible, final, an order he has dreaded giving.",0.20),
('@door',2.6),('@black',0.35),('@end',3.5)]
# the narrator is the hero himself, years later, in the same voice. (id, words, direction, during which beat, seconds into it)
N=[('n1',"In this town, angels fall. This one got back up.","Telling it to a friend late at night, dry, low, a breath of a laugh that is not happy.",'@open',.25),
('n2',"Behind that wall, there should have been a forest.","Still not believing it himself, hushed, slowing down.",'@fallin',.35),
('n3',"There was a city. In the sky.","Pure wonder, breath catching between the sentences.",'@city',.9),
('n4',"I couldn't win. I could only refuse to die.","Through clenched teeth, urgent, breathless, stubborn.",'@cut2',.15),
('n5',"I remembered a war I had never fought.","Soft, haunted, pain under it, a shaky breath before he begins.",'@memory',.45),
('n6',"He wasn't afraid of me. He was grieving me.","Very quiet, the realisation hurts, long pause between the sentences.",'@stun',.1)]
FIXED=('@black',)   # beats that do not stretch when the film is fitted to LENGTH
LENGTH=126.
LINES=[q for l in L for q in([l] if l[0][0]!='@' else [(i,'narr',w,d,0) for i,w,d,m,_ in N if m==l[0]])]
if __name__=='__main__': json.dump([[i,w,ACT+d,VO[who]] for i,who,w,d,_ in LINES],open(sys.argv[2],'w')); print(len(LINES),'lines, beats',round(sum(l[1] for l in L if l[0][0]=='@'),1),'gaps',round(sum(l[4] for l in LINES),1))
