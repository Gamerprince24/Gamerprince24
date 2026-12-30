"""ONE MORE NIGHT TOGETHER, the New Year 2027 film of KISHH CLIPS: every line, how it is acted, and the beats between them.
script.py lines OUT.json  -> input for ../film/qwen_voice.py | script.py crowd OUT.json -> the town counting down"""
import json,sys
HERO="Male, mid twenties, American accent. Low, slightly husky voice with a little breath in it. "   # the hero's own voice (Shadow), without the menace
VO=dict(narr=HERO+"Here he is the storyteller of an animated movie: warm, deep, mature, close to the microphone, unhurried, friendly and comforting. ",
niko=HERO+"Here he is a cheerful, energetic, friendly young man who jokes a lot, bright and full of life. ",
mira="Female, eighteen, American accent. Gentle, warm, expressive voice, soft and sincere, a caring friend.",
theo="Male, eighteen, American accent. Higher, bright, goofy, playful voice with lots of energy, the clown of the group, always exaggerating.",
lio="Male, eighteen, American accent. Calm, soft-spoken, gentle light tenor voice, shy and sincere, speaks quietly.",
ylio="A real eight year old boy, American accent. Small, soft, shy, sincere child's voice.",
yniko="A real eight year old boy, American accent. Loud, cheeky, happy, excited child's voice.")
# (id, who, words, direction, silence after) | ('@mark', least seconds): a beat grows if its narration needs more
L=[('@open',17.0),('@empty',4.9),('@star',1.6),('@mems',11.6),('@draw',2.3),
('yl','ylio',"Promise me something. Even when we're old, we'll meet here.","Earnest, a little shy, a small pause between the two sentences.",.25),
('yn','yniko',"Even when we're a hundred!","Shouting with joy, laughing.",.12),
('@hands',2.5),('@back',3.1),
('@fest',2.7),('@food',2.1),('@miss',2.3),('@dare',1.2),('@fail',2.3),
('t1','theo',"That was definitely rigged.","Deadpan, offended, trying to keep his dignity.",.14),
('k1','niko',"You didn't even hit the target!","Laughing out loud while he says it, teasing his best friend.",.12),
('t2','theo',"The target moved!","Loud, outraged, ridiculous, voice going up.",.12),
('@cel',9.7),('@fourth',3.6),
('@lio',12.9),('@climb',2.5),
('k2','niko',"Guys...?","One word, very quiet, breath caught in his throat, he cannot believe what he sees.",.10),
('@hush',1.5),
('m1','mira',"Lio?","One word, a trembling whisper full of hope, close to tears.",.45),
('o1','lio',"Did you really think I'd forget?","Quiet, tender, smiling, emotional, voice almost breaking.",.35),
('@hug',5.6),('@whole',4.9),
('@sit',8.6),('@faces',8.4),('@chime',2.6),
('@count',10.0),('@hny',3.0),('@sky',5.5),
('o2','lio',"Same place next year?","Soft, happy, a smile in the voice.",.18),
('k3','niko',"Obviously!","Bright, laughing, instantly, full of joy.",.10),
('@pull',8.2),('@last',9.0),('@title',5.5)]
# the storyteller. (id, words, direction, during which beat, seconds into it | '+x': x seconds after his last line)
N=[('n1',"In this town, three friends were waiting for someone.","Mysterious and inviting, soft, slow, the first line of a film.",'@open',1.7),
('n2',"For years, four of them had welcomed every New Year together.","Warm, remembering.",'@open','+.42'),
('n3',"They made a promise as children. No matter how much life changed, they would always return to this hill.","Warm, sincere, a pause between the two sentences.",'@open','+.42'),
('n4',"But this year... someone was missing.","Very quiet, sad, a long pause in the middle.",'@empty',.75),
('n5',"They remembered the silly jokes, the terrible drawings, the snacks they shared, and the promises they made without knowing how quickly childhood would pass.","Nostalgic and playful, smiling, slower and wistful at the end.",'@mems',1.2),
('n6',"And of course, they promised.","Soft, a smile, tender.",'@back',.9),
('n7',"They knew their friend might not return. But they decided to celebrate anyway.","Warm, a little sad at first, then cheerful.",'@cel',.5),
('n8',"Because if Lio were there, he would have wanted them to enjoy the night.","Warm, tender.",'@cel','+.35'),
('n9',"But sometimes, the people we miss are making their own way back.","Gentle, hopeful, quiet, slow.",'@lio',2.0),
('n10',"And sometimes, the best surprises arrive when we have almost stopped expecting them.","Gentle, sincere, slow, emotional.",'@lio','+.9'),
('n11',"And just like that, the empty place was empty no more.","Moved, gentle, sincere, smiling.",'@whole',.6),
('n12',"Years had passed. They had grown up. Things had changed.","Gentle, reflective, a short pause after each sentence.",'@sit',.5),
('n13',"But sitting together beneath the same sky, they realized something.","Warm, quiet wonder.",'@sit','+.4'),
('n14',"Growing up didn't mean leaving every beautiful thing behind.","Sincere, warm, certain.",'@faces',.25),
('n15',"Sometimes, it meant finding your way back to the people who made those moments special.","Warm, rising with emotion.",'@faces','+.35'),
('n16',"And as another year began, four friends made the same promise once again.","Uplifting, inspiring, full of warmth.",'@pull',.35),
('n17',"Because some traditions are too beautiful to leave behind.","Uplifting, tender.",'@pull','+.35'),
('n18',"Wherever life takes you, remember the people who made your days brighter.","Speaking straight to the listener, inspiring, heartfelt, slow.",'@last',.3),
('n19',"And if you still have them beside you, make this year count.","Powerful but tender, heartfelt, slow, the last line of the film.",'@last','+.5')]
LINES=[q for l in L for q in([l] if l[0][0]!='@' else [(i,'narr',w,d,0) for i,w,d,m,_ in N if m==l[0]])]
NUM=['Ten','Nine','Eight','Seven','Six','Five','Four','Three','Two','One']; CROWD=["Male, forty, a big hearty voice","Female, thirty, bright voice","A happy ten year old girl","Male, twenty, excited voice","Female, fifty, warm loud voice"]
if __name__=='__main__':
    o=[[i,w,d]+[VO[who]] for i,who,w,d,_ in LINES] if sys.argv[1]=='lines' else [[f'c{v}_{10-i}',n+'!','Shouts it out loud in a crowd, joyful and excited, counting down to New Year.',c+', American accent.'] for v,c in enumerate(CROWD) for i,n in enumerate(NUM)]+[[f'c{v}_0','Happy New Year!','Screams it with pure joy, cheering in a crowd at midnight.',c+', American accent.'] for v,c in enumerate(CROWD)]+[[f'f{k}','Happy New Year!','Screams it with pure joy, laughing, arms in the air.',VO[k]] for k in('niko','mira','theo','lio')]
    json.dump(o,open(sys.argv[2],'w')); print(len(o),'lines, beats',round(sum(l[1] for l in L if l[0][0]=='@'),1))
