"""Episode 4's signs: the mark of the First Angel cut in the temple floor, and the seal of the abyss. The paving comes from Episode 3. usage: signs9.py OUTDIR"""
import sys,os; F=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[F+'/../film8',F+'/../film6',F+'/../film5',F+'/../film4']
import runpy,signs; from signs6 import *
q_=lambda x,y:(c+x*c,c-y*c)
def symbol():   # a ring that was broken once; six wings folded round a star; writing nobody may read
    p=Pen(); [p.arc(.955,a+.05,a+2*pi/3-.05,.026) for a in(0.,2*pi/3,4*pi/3)]; p.ring(.905,.006); p.runes(42,.845,.075,909,.0085); p.ring(.785,.014); p.ring(.755,.004); p.spikes(24,.70,.75,.028,0,255,.55); p.star(8,3,.70,.006,0,180)
    for s in(-1,1):
        for k,(a0,L) in enumerate(((.30,.66),(.62,.58),(.96,.47))):
            for i in range(5): a=a0+.10*i; r0=.17+.015*i; r1=L*(1-.10*i); p.poly([p.p(r0,s*(a-.05)),p.p((r0+r1)/2,s*(a-.055)),p.p(r1,s*(a+.05)),p.p((r0+r1)/2,s*(a+.030))])
    p.d.ellipse([c-.175*c]*2+[c+.175*c]*2,fill=0); p.ring(.165,.014); p.poly([p.p(.60 if i==0 else .145 if i%2==0 else .042,pi*i/4) if i else p.p(.150,0) for i in range(8)]); p.poly([q_(-.022,-.20),q_(.022,-.20),q_(.012,-.62),q_(0,-.70),q_(-.012,-.62)]); [p.poly([q_(s*.03,-.40),q_(s*.16,-.34),q_(s*.12,-.42),q_(s*.03,-.46)]) for s in(-1,1)]; p.save(signs.O+'symbol.png')
def abyss():   # two horns, a crown, an eye that does not close
    p=Pen(); p.ring(.975,.014); p.spikes(36,.90,.965,.040,0,255,.5); p.ring(.895,.006); p.runes(48,.835,.075,666,.009); p.ring(.775,.018); p.star(9,4,.765,.007,0,210); p.star(9,2,.765,.004,pi/9,130); p.d.ellipse([c-.50*c]*2+[c+.50*c]*2,fill=0); p.ring(.50,.016); p.ring(.47,.004)
    for s in(-1,1): p.poly([q_(s*.05,.02),q_(s*.20,.05),q_(s*.32,.16),q_(s*.33,.33),q_(s*.20,.44),q_(s*.24,.30),q_(s*.20,.20),q_(s*.09,.13)]); p.poly([q_(s*.03,-.04),q_(s*.24,.0),q_(s*.12,-.12),q_(s*.03,-.13)]); p.poly([q_(s*.03,-.18),q_(s*.15,-.22),q_(s*.03,-.44)])
    [p.poly([q_(x-.03,.24),q_(x,.40-.35*abs(x)),q_(x+.03,.24)]) for x in(-.10,0,.10)]; p.save(signs.O+'abyss.png')
if __name__=='__main__': runpy.run_path(F+'/../film8/signs8.py',run_name='__main__'); signs.O=sys.argv[1].rstrip('/')+'/'; symbol(); abyss()
