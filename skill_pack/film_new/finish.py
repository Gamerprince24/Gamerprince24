"""STEP 5: the finishing desk. Bloom, painted lightning, drawn impact frames, hit-stop, colour, grain, captions, end card.
finish.py FRAMES OUT.mp4 AUDIO|- [start end]  |  finish.py FRAMES OUTDIR/ -  : graded stills of whatever frames exist"""
import os,sys; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_); from script import TITLE
_s=open(D_+'/../film9/finish.py').read()
def r_(a,b):
    global _s; assert a in _s,a; _s=_s.replace(a,b)
r_("D_=os.path.dirname(os.path.abspath(__file__)); ","D_=os.path.dirname(os.path.abspath(__file__))+'/../film9'; ")
_i=_s.index("_r('EPISODE 2'"); _s=_s[:_i]+"_r(\"'FALLEN','STAR'\",repr(TITLE[0])+','+repr(TITLE[1])); _r('EPISODE 2',TITLE[2],2); _r(\"'HEAVEN\\\\'S EXECUTIONER'\",repr(TITLE[3]),2)"+_s[_s.index('\n',_i):]
r_("(.30 if t<PL['marks']['RED'] or PL['marks']['VI1']<=t<S['@stand'] else .92)","KEEP")   # 0..1: how strongly red is kept from turning into salmon. .92 for hell, .30 for gold and night
r_("('angel','who','where','place')","KEYW")                                              # words that light up yellow in the captions
KEEP=.30; KEYW=('star','breathing','waited','awake')
# THE LIGHT OF EACH PART: (from second, shadow tint, gain, gamma)
_a=_s.index('PLACE=['); _b=_s.index('def tone('); _s=_s[:_a]+"PLACE=[(0,(.006,.008,.030),(1.0,.99,1.05),1.),(S['@charge'],(.012,.006,.012),(1.05,1.,.95),1.),(S['@black'],(0,0,0),(1.04,1.,.98),1.)]\n"+_s[_b:]
exec(compile(_s,__file__,'exec'))
