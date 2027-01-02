"""Episode 8's signs: the descent (six wings round an eye, the widest thing ever written on a sky), the order of heaven's ranks, the order of hell's. usage: signs13.py OUTDIR"""
import sys,os; F=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[F+'/../film12',F+'/../film11',F+'/../film10',F+'/../film9',F+'/../film8',F+'/../film6',F+'/../film5',F+'/../film4']
import signs; from signs6 import *; from signs11 import disc,wing,paste,q_
def descent():
    p=Pen(); p.ring(.985,.012); p.runes(96,.945,.050,1301,.006); p.ring(.908,.005); p.ring(.890,.012); p.spikes(64,.885,.845,.020,0,255,.7); p.star(12,5,.84,.005); p.star(12,3,.84,.008); p.star(6,2,.84,.014)
    for i in range(12): x,y=p.p(.735,2*pi*i/12+pi/12); r=.070*c; p.d.ellipse([x-r,y-r,x+r,y+r],fill=0,outline=255,width=int(.009*c)); p.d.ellipse([x-r*.45,y-r*.45,x+r*.45,y+r*.45],fill=255)
    disc(p,.60); p.ring(.60,.014); p.runes(44,.555,.050,1302,.007); p.ring(.512,.006)
    for s in(-1,1):   # six wings
        for k,(a,L) in enumerate(((1.02,.49),(.10,.47),(-.80,.42))):
            for j in range(9): e=a+.13*(j-4)*(1-.04*j); r0=.17; l=L*(.62+.38*sin(pi*(j+1.5)/11)); f=lambda r,o:q_(s*cos(e+o)*r,sin(e+o)*r); p.poly([f(r0,0),f((r0+l)*.55,.050),f(l,0),f((r0+l)*.55,-.030)])
    disc(p,.165); p.ring(.165,.012); p.poly([q_(.145*cos(a),.085*sin(a)) for a in[i*pi/24 for i in range(48)]]); x,y=q_(0,0); r=.055*c; p.d.ellipse([x-r,y-r,x+r,y+r],fill=0); r=.026*c; p.d.ellipse([x-r,y-r,x+r,y+r],fill=255); return p
def ranks():
    p=Pen(); p.ring(.98,.014); p.runes(60,.925,.065,1311,.008); p.ring(.870,.006); p.star(4,1,.86,.012); p.star(4,1,.86,.012,pi/4); p.star(8,3,.86,.005); disc(p,.44); p.ring(.44,.014); p.runes(26,.385,.070,1312,.009); p.ring(.325,.006); p.spikes(16,.31,.12,.055,0,255,.5); disc(p,.10); p.ring(.10,.02)
    for i in range(4): x,y=p.p(.655,2*pi*i/4+pi/4); r=.095*c; p.d.ellipse([x-r,y-r,x+r,y+r],fill=0,outline=255,width=int(.012*c)); p.poly([(x,y-r*.75),(x+r*.25,y),(x,y+r*.75),(x-r*.25,y)])
    return p
def horde():
    p=Pen(); p.ring(.97,.020); p.spikes(40,.985,.90,.030,0,255,.9); p.runes(48,.845,.075,1321,.010); p.ring(.785,.008); p.star(7,3,.78,.014); p.star(7,2,.78,.006); disc(p,.40); p.ring(.40,.018); p.spikes(13,.38,.14,.07,.3,255,.55); disc(p,.15); p.ring(.15,.014); x,y=q_(0,0); r=.10*c; p.poly([(x,y-r),(x+r*.32,y),(x,y+r),(x-r*.32,y)]); return p
if __name__=='__main__':
    signs.O=sys.argv[1].rstrip('/')+'/'; [f().save(signs.O+n+'.png') for n,f in(('descent',descent),('ranks',ranks),('horde',horde))]
