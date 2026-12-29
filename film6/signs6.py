"""The signs of Episode 1, and three new ones: the red circle that opens over the village, the seal under the angel of war, the ring that answers when the First Angel wakes. usage: signs6.py OUTDIR"""
import sys,os; F=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[F+'/../film5',F+'/../film4']
import runpy,signs; from signs5 import *
def portal():   # rings inside rings, seven blades that all point at the ground, flames for teeth
    p=Pen(); p.spikes(56,.90,.995,.030,0,255,.7); p.ring(.895,.014); p.runes(72,.852,.056,91,.006); p.ring(.808,.006); p.ring(.790,.012); p.star(9,4,.785,.007,0,215); p.star(9,2,.785,.004,pi/9,150)
    for i in range(9): x,y=p.p(.668,2*pi*(i+.5)/9); r=.070*c; p.d.ellipse([x-r,y-r,x+r,y+r],fill=0); p.d.ellipse([x-r,y-r,x+r,y+r],outline=255,width=int(.010*c)); q=2*pi*(i+.5)/9; p.poly([(x+sin(a)*r*k,y-cos(a)*r*k) for a,k in((q,.8),(q+2.5,.6),(q+pi,.2),(q-2.5,.6))])
    p.ring(.575,.014); p.runes(40,.532,.052,92,.006); p.ring(.490,.006); p.spikes(18,.30,.475,.095,0,255,.62); p.spikes(18,.30,.41,.05,pi/18,150,.6); disc(p,.31); p.ring(.31,.012); p.spikes(9,.10,.285,.24,0,255,.5); disc(p,.10); p.ring(.10,.012); disc(p,.045,255)
    p.save(signs.O+'portal.png')
def seal():   # his own: a blade standing in a burning wheel, twelve tongues of fire
    p=Pen(); p.ring(.97,.016); p.ring(.935,.005); p.runes(54,.885,.064,95,.007); p.ring(.835,.010); [p.poly([p.p(.44,a-.20),p.p(.62,a-.15),p.p(.80,a+.13*(-1)**i),p.p(.64,a+.12),p.p(.44,a+.20)]) for i,a in enumerate([2*pi*k/12 for k in range(12)])]; disc(p,.46); p.ring(.46,.012); p.ring(.415,.005); sword(p,-.40,.40,.045); [p.arc(.33,.5+k*pi,2.6+k*pi,.018) for k in(0,1)]
    p.save(signs.O+'war.png')
if __name__=='__main__': runpy.run_path(F+'/../film5/signs5.py',run_name='__main__'); signs.O=sys.argv[1].rstrip('/')+'/'; portal(); seal()
