"""STEP 3: the pictures. Loads the whole studio (hero, villains, effects, places of the finished films), then this film's own place and shots.
film.py plan | film.py times OUT t,t,t [scale%] | film.py render OUT START END STEP [scale%]     (tools/studio.py calls these for you)"""
import os,sys; ME_=os.path.dirname(os.path.abspath(__file__)); _f=ME_+'/../film9/film9.py'
sys.path[:0]=[ME_+'/../film9',ME_+'/../film8',ME_+'/../film6',ME_+'/../film5',ME_+'/../film4',ME_+'/../film3',ME_+'/../film2',ME_+'/../film']
USE=()   # finished places to build as well: 'temple','tunnel','abyss','hall9' (films/9). Each costs start-up time and memory, so only what the story needs
import world9; [setattr(world9,n,(lambda n:lambda:print('not built:',n))(n)) for n in('temple','tunnel','abyss','hall9') if n not in USE]
_s=open(_f).read()
def r_(a,b):
    global _s; assert a in _s,a; _s=_s.replace(a,b,1)
r_("exec(open(F_+'/shots9.py').read())","exec(compile(open(ME_+'/world.py').read(),ME_+'/world.py','exec')); exec(compile(open(ME_+'/shots.py').read(),ME_+'/shots.py','exec'))")
__file__=_f; exec(compile(_s,_f,'exec'))
