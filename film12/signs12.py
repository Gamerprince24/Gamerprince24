"""Episode 7's signs: the judgment that fills a sky, the First Angel's own sign burnt black, and what is written in his eyes. usage: signs12.py OUTDIR"""
import sys,os; F=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[F+'/../film11',F+'/../film10',F+'/../film9',F+'/../film8',F+'/../film6',F+'/../film5',F+'/../film4']
import runpy,signs; from signs6 import *; from signs11 import disc,wing,paste,q_
def judgment():   # a chain without an end, seven gates, a pair of scales
    p=Pen(); p.ring(.985,.010); p.runes(72,.935,.055,1201,.006); p.ring(.895,.006)
    for i in range(30):
        a=2*pi*i/30; P=[p.p(.84+(.036 if i%2 else .020)*sin(t),a+(.122 if i%2 else .115)*cos(t)) for t in[2*pi*k/24 for k in range(25)]]; p.line(P,.011)
    p.ring(.785,.014); p.star(8,3,.775,.007); p.star(8,2,.775,.005,pi/8,170)
    for i in range(8): x,y=p.p(.655,2*pi*i/8+pi/8); r=.088*c; p.d.ellipse([x-r,y-r,x+r,y+r],fill=0,outline=255,width=int(.010*c)); p.poly([(x,y-r*.7),(x+r*.45,y),(x,y+r*.7),(x-r*.45,y)]); p.poly([(x,y-r*.35),(x+r*.2,y),(x,y+r*.35),(x-r*.2,y)],0)
    disc(p,.52); p.ring(.52,.012); p.runes(34,.472,.050,1202,.007); p.ring(.43,.014); p.spikes(32,.42,.36,.03,0,255,.6)
    p.poly([q_(0,.33),q_(.030,.20),q_(.030,-.24),q_(0,-.33),q_(-.030,-.24),q_(-.030,.20)]); p.line([q_(-.24,.15),q_(.24,.15)],.022); p.ring(.345,.004)
    for s in(-1,1): x=s*.22; p.line([q_(x,.15),q_(x-.085,-.06)],.007); p.line([q_(x,.15),q_(x+.085,-.06)],.007); x0,y0=q_(x,-.06); r=.10*c; p.d.pieslice([x0-r,y0-r,x0+r,y0+r],0,180,fill=255)
    p.save(signs.O+'judgment.png')
def fallen():   # his sign: two wings where there were six, points that fall outwards, and the star is open
    p=Pen(); p.ring(.99,.006); p.spikes(36,.90,.985,.022,0,255,.55); p.ring(.890,.018); p.runes(54,.835,.066,7001,.008); p.ring(.785,.008); p.ticks(72,.755,.785,.006); [p.arc(.725,a+.10,a+.95,.016) for a in[2*pi*i/6 for i in range(6)]]; p.star(6,2,.70,.007,0,170); p.star(12,5,.70,.005,pi/12,130); disc(p,.545); p.ring(.545,.016); p.ring(.515,.004)
    for s in(-1,1): wing(p,s,.80,.50,.095,9,.14); wing(p,s,.10,.34,.060,5,.14)
    p.poly([q_(0,.42),q_(.045,.08),q_(.0,-.46),q_(-.045,.08)]); p.poly([q_(0,.20),q_(.016,.05),q_(0,-.20),q_(-.016,.05)],0); [p.line([q_(s*.05,-.16),q_(s*.17,-.30),q_(s*.10,-.42)],.014) for s in(-1,1)]; p.save(signs.O+'fallen.png')
def hollow(n):   # big filled parts become outlines with a breath of colour inside: on the floor they looked like paint
    from PIL import Image,ImageFilter,ImageChops; i=Image.open(signs.O+n).convert('L'); q=i.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(1.2)); ImageChops.subtract(i,q.point(lambda v:int(v*.84))).save(signs.O+n)
def pupil():   # older than letters
    p=Pen(); p.ring(.97,.030); p.ticks(48,.84,.93,.014); p.ring(.80,.018); p.star(3,1,.78,.026); p.star(3,1,.78,.026,pi/3); disc(p,.42); p.ring(.42,.030); p.spikes(12,.40,.24,.10,0,255,.6); disc(p,.13,255); p.save(signs.O+'pupil.png')
if __name__=='__main__': runpy.run_path(F+'/../film11/signs11.py',run_name='__main__'); signs.O=sys.argv[1].rstrip('/')+'/'; judgment(); fallen(); hollow('fallen.png'); pupil()
