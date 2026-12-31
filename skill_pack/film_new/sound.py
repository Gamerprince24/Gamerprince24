"""STEP 4: every sound, made from maths (no samples), on the film's own clock, plus an optional music track, ducked under the voices. -> $WORK/mix.wav
P(x,t,loud,pan) puts a sound at a second. S['id'] / Z['id'] = when a line or beat starts / ends. Every visible action gets its own sound."""
import os,sys,json,subprocess; D_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D_+'/../film3',D_+'/../film']
from kit import *
Z={k:v[1] for k,v in T.items() if k!='end'}; TM=np.arange(N)/SR; PLAN=json.load(open(W+'/plan.json')); pi=np.pi; AIR='# ================================================================ air'
def hands(film,start):   # the instruments and effects of the earlier films
    s=open(D_+f'/../{film}/sound.py').read(); i=s.index(start); exec(compile(s[i:s.index(AIR,i)],film,'exec'),globals())
hands('film5','# ---- more hands'); hands('film6','# ---- the voice of his fire'); hands('film8','def cstep(')
HIT=PLAN['marks']['HIT']; AF=S['@strike']+.52*(Z['@strike']-S['@strike'])   # when the picture says so, not when we guess
# ---------------- 1. air: a place is never silent. (second, loudness) pairs for the wind
fx+=(gale(E)[:N]*np.interp(TM,[0,S['@walk'],S['k1'],S['@charge'],HIT-.05,HIT,S['k2'],S['@last'],S['@black'],E],[.16,.20,.10,.16,.30,.10,.10,.22,0,0]))[:,None]
# ---------------- 2. what we see, in the order we see it
P(aurahum(S['@charge'],50),0,.09); [heart(t,.42) for t in np.arange(.5,S['@charge'],1.21)]; P(shimmer(2.),.1,.09); P(bell(587,3.),.15,.08,-.3); P(bell(440,3.),1.5,.07,.3)
steps(S['@open']+2.4,S['@walk']+3.2,.55,.17); P(cloth(.5),S['@walk']+.3,.09); P(flock(1.6,40),S['@walk']+.4,.05,-.5)
P(cloth(.35),S['k1']-.35,.12); P(breath(.4,700),S['k1']-.42,.10)
P(cloth(.4),S['@charge']+.1,.22); P(riser(HIT-S['@charge']-.10),S['@charge'],.42); P(burn(HIT-S['@charge'],60),S['@charge'],.24); P(drag(.5),S['@charge']+.2,.12); [rzap(S['@charge']+q,.16,p) for q,p in((.4,-.4),(.9,.4))]
swing(HIT-.05,.6,.30); P(suck(.40),HIT-.40,.9); hexhit(HIT,1.4,60); rblast(HIT,.95,0,50,1.6); P(shards(1.8,60,1800,7000),HIT+.02,.22); P(divine(3.,57),HIT+.05,.30); P(boom(3.4,38),HIT+.08,.9); P(rocks(2.4,60),HIT+.25,.30); P(thunder(2.6),HIT+.05,.45); P(beamx(1.2,73),HIT+.03,.20)
P(whoosh(1.4,120,2400),AF-.1,.35); P(aurahum(S['@black']-AF,57),AF,.13); P(shimmer(2.),AF+.2,.10)
P(breath(.4,650),S['k2']-.45,.12); P(sub(1.6,60,28),S['k2']-.1,.3)
P(riser(S['@black']-S['@last']),S['@last'],.46); P(norm(np.tanh(2.4*saw(49,51,1.3,900)))*env(int(1.3*SR),.25,.35),S['@last'],.42); P(bell(98,5),S['@end']+.10,.24); P(boom(2.4,44),S['@end']+.08,.6); P(shimmer(1.4),S['@end']+.12,.06)
# ---------------- 3. the score: quiet under words, silent just before the hit, everything after it. Notes are MIDI numbers, 38,50,57,62,65 = D minor
[p_(m,t0,.13) for m,t0 in((62,.6),(69,1.7),(65,2.9),(64,S['@walk']+.2),(69,S['@walk']+1.6))]; two(mu,pad((38,45,50,53),S['@charge'],420),0,.13); two(mu,choir((50,57,62),3.,1,'u'),S['@walk'],.12)
ost(S['@charge'],HIT-.05,(38,50,41,50,39,50,41,48),.34,.10,1700); put(mu,stab((26,38,50,57,62,66,69),3.2,3400),HIT,1.1); hits((HIT,HIT+.16,HIT+.34),1.1,40); chords(HIT,S['k2'],[(38,50,57,62,66),(43,55,59,62,67)],.30,1900); two(mu,choir((50,57,62,66,69,74),2.4,1,'a'),HIT,.42)
two(mu,pad((38,45,50,57,62),S['@black']-S['k2'],520),S['k2'],.15); put(mu,stab((26,38,45,50,53),1.6,1700),S['@last'],.5); [p_(m,t0,.15) for m,t0 in((62,S['@end']+.4),(69,S['@end']+.9),(74,S['@end']+1.4))]
# ---------------- 4. a real track instead of (or under) the made score: $MUSIC/name.mp3
# song('name', second of the track that should sound at t0, t0, t1, loudness, fade in, fade out). Find the lift of the track with tools/music/analyse.py and put it on the hit:
#   song('memoriesofstone', 24.8-(HIT-0), 0, S['@black'], .8, .6, .3)
if os.environ.get('MUSIC'):
    MS=os.environ['MUSIC']+'/'; REF=np.sqrt((mu[int(HIT*SR):int((HIT+2)*SR)]**2).mean()); _8=open(D_+'/../film8/sound.py').read(); _i=_8.index('def song('); exec(_8[_i:_8.index("\nsong('juggernaut'",_i)+1])
# ================================================================ mix: the desk of film5, told where this film is silent, loud and hit
A_=(mu,mb,fx); HUSH=[(A_,HIT-.06,HIT-.004,.0),((mu,mb),S['k2']-.35,S['k2']-.05,.25),(A_,S['@black']-.02,S['@end']+.06,.0)]   # (which, from, to, what is left)
BIG=[HIT]                                                                   # hits that may be louder than the ducking allows, for a fifth of a second
LOUD=([0,S['@charge'],HIT,S['k2'],S['@last'],S['@end']],[1.2,1.4,2.,1.2,1.5,1.])   # how hard the bed gives way to a voice in each part
_s=open(D_+'/../film5/sound.py').read(); m_=_s[_s.index("v,s=sf.read(W+'/voice.wav')"):]
i=m_.index('[hush(b,CRASH'); j=m_.index('BIG=['); m_=m_[:i]+'[hush(b,x,y,l) for bs,x,y,l in HUSH for b in bs]\n'+m_[m_.index('\n',j)+1:]
i=m_.index('loud=np.interp('); m_=m_[:i]+'loud=np.interp(TM,*LOUD); '+m_[m_.index('dk=1/',i):]
i=m_.index('dk=np.maximum(dk,.55*punch)'); m_=m_[:i]+'spk_=np.zeros(N); [spk_.__setitem__(slice(int((a-.05)*SR),int((b+.05)*SR)),1) for k,(a,b) in SPK]; punch*=1-.78*spk_; '+m_[i:]; assert 'd=7-' in m_; m_=m_.replace('d=7-','d=8.5-')   # a hit under a voice is felt, not in its way
exec(m_)
