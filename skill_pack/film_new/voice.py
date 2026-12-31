"""STEP 2: lays the recordings (takes/ID.mp3) out with their silences, puts each voice in the room it speaks in, and writes the clock of the film.
-> $WORK/voice.wav, timing.json (when every line and beat starts and ends), env.npy (loudness 60 times a second: it opens the mouths)
A line without a recording gets silence of a likely length, so pictures can be tried before the voices exist."""
import os; D_=os.path.dirname(os.path.abspath(__file__)); _s=open(D_+'/../film9/voice.py').read()
def r_(a,b):
    global _s; assert a in _s,a; _s=_s.replace(a,b,1)
# (pitch, speed, loudness, extra) per speaker. The hero and the storyteller stay at 1,1: their voice never changes. extra: 'dark' adds an octave below, 'ghost' an echo above
r_("v.FX.update(","v.FX.update(**MYFX); 0 and v.FX.update("); MYFX=dict(aeron=(1,1,1.0,''),narr=(1,1,.92,''))
# (seconds of echo, how much of it): .30,.03 right next to you | .5,.05 outdoors | 1.7,.13 ruins | 3.6,.26 a hall | 4.5,.85 inside his head
_a=_s.index('def space(id):'); _b=_s.index('Y={id:'); _s=_s[:_a]+"def space(id): return (.30,.03) if id[0]=='n' else (1.7,.12)\n"+_s[_b:]
exec(compile(_s,__file__,'exec'))
