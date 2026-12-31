"""STEP 1 of a film: the words, how they are acted, and the silences between them. Everything else is timed from this file.
Order of L = order in the film.
  ('id','who',"words","how it is acted",silence after in seconds)
  ('@beat',seconds)   something happens and nobody speaks, except perhaps the storyteller (N)
script.py lines OUT.json   writes the job list for ../tools/voice/act.py"""
import json,sys
TITLE=("FALLEN","STAR","PRACTICE FILM","THE STAR UNDER THE FLOOR")   # end card: two big words, two small lines
ACT='A film actor in a real scene, not a reader: uneven rhythm, breaths, words that break or bite. '
VO={'aeron':"Male, mid twenties, American accent. Low, dark, slightly husky voice with a little breath in it. ",
    'narr':"Male, mid twenties, American accent. Low, dark, slightly husky voice with a little breath in it, close to the microphone. "}
L=[('@open',4.6),            # hook: something wrong and beautiful, and the storyteller's first line
   ('@walk',3.2),            # the place, and who comes into it
   ('k1','aeron',"You waited for me.","Quiet, certain, a small breath before the last word.",.35),
   ('@charge',1.5),          # anticipation: hold it longer than feels right
   ('@strike',2.6),          # the hit, and everything the world does because of it
   ('k2','aeron',"I'm awake now.","Low, dangerous, almost a smile.",.45),
   ('@last',1.2),('@black',.3),('@end',3.0)]
# storyteller: (id, words, direction, during which beat, seconds into it). He never talks over a character.
N=[('n1',"They buried a star here. It never stopped breathing.","Hushed, slow, a secret told by a fire; the second sentence colder.",'@open',.45)]
FIXED=('@black',)            # beats that keep their length when the film is fitted to LENGTH
LENGTH=22.                   # the whole film in seconds; silences stretch to fit. Never above 180
LINES=[q for l in L for q in([l] if l[0][0]!='@' else [(i,'narr',w,d,0) for i,w,d,m,_ in N if m==l[0]])]
if __name__=='__main__': json.dump([[i,w,ACT+d,VO[who]] for i,who,w,d,_ in LINES],open(sys.argv[2],'w')); print(len(LINES),'lines')
