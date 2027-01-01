"""Episode 5's signs: the formation of the Demon General, the geometry of the power of origin, a letter that hangs in the air, and the oldest sign there is. usage: signs10.py OUTDIR"""
import sys,os; F=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[F+'/../film9',F+'/../film8',F+'/../film6',F+'/../film5',F+'/../film4']
import runpy,signs; from signs6 import *
def infernal():   # wheels inside wheels, blades that all point outwards, and in the middle a horned skull
    p=Pen(); p.spikes(48,.93,1.0,.030,0,255,.55); p.ring(.925,.016); p.runes(56,.872,.070,501,.008); p.ring(.822,.006); p.ring(.800,.016); p.star(6,2,.795,.012); p.star(6,1,.795,.006,pi/6,200); p.star(12,5,.79,.004,0,120)
    for i in range(6):
        x,y=p.p(.62,2*pi*(i+.5)/6); r=.105*c; p.d.ellipse([x-r,y-r,x+r,y+r],fill=0,outline=255,width=int(.012*c)); a=2*pi*(i+.5)/6; p.poly([(x+sin(a+q)*r*k,y-cos(a+q)*r*k) for q,k in((0,.85),(2.2,.55),(pi,.15),(-2.2,.55))])
    p.d.ellipse([c-.44*c]*2+[c+.44*c]*2,fill=0); p.ring(.44,.016); p.runes(24,.392,.055,502,.007); p.ring(.352,.006); q=lambda x,y:(c+x*c,c-y*c)
    for s in(-1,1): p.poly([q(s*.05,.10),q(s*.15,.13),q(s*.27,.10),q(s*.32,.19),q(s*.28,.31),q(s*.24,.21),q(s*.15,.20),q(s*.06,.17)]); p.poly([q(s*.03,.02),q(s*.15,.05),q(s*.12,-.04),q(s*.04,-.05)]); p.poly([q(s*.17,.06),q(s*.20,-.06),q(s*.10,-.24),q(s*.02,-.30),q(s*.02,-.26),q(s*.13,-.08)])
    p.poly([q(-.02,-.07),q(.02,-.07),q(0,-.16)]); [p.poly([q(x-.012,-.19),q(x+.012,-.19),q(x,-.25)]) for x in(-.05,-.017,.017,.05)]; p.save(signs.O+'infernal.png')
def origin():   # nothing in it is borrowed from heaven: squares that turn into circles, eight doors, a point that everything looks at
    p=Pen(); p.ring(.975,.008); p.ring(.945,.018); p.ticks(144,.905,.935,.004); p.ticks(24,.88,.935,.010); p.ring(.880,.005)
    for a0,w,v in((0,.012,255),(pi/4,.012,255),(pi/8,.005,170),(-pi/8,.005,170)): p.star(4,1,.875,w,a0,v)
    p.d.ellipse([c-.615*c]*2+[c+.615*c]*2,fill=0); p.ring(.615,.016); p.runes(32,.565,.060,777,.007); p.ring(.520,.005); p.star(3,1,.515,.010); p.star(3,1,.515,.010,pi/3); p.star(6,1,.515,.005,0,170)
    for i in range(8): x,y=p.p(.745,2*pi*i/8); r=.052*c; p.d.ellipse([x-r,y-r,x+r,y+r],fill=0,outline=255,width=int(.010*c)); p.d.ellipse([x-r*.4,y-r*.4,x+r*.4,y+r*.4],fill=255)
    p.d.ellipse([c-.245*c]*2+[c+.245*c]*2,fill=0); p.ring(.245,.014); p.star(4,1,.235,.008); p.star(4,1,.235,.008,pi/4); p.ring(.11,.008); p.d.ellipse([c-.045*c]*2+[c+.045*c]*2,fill=255); p.save(signs.O+'origin.png')
def originring():   # only the outer words, for rings that run away over the land
    p=Pen(); p.ring(.99,.010); p.ring(.965,.022); p.runes(64,.905,.085,778,.010); p.ring(.850,.012); p.ticks(192,.820,.845,.004); p.ring(.815,.005); [p.arc(.785,a+.03,a+pi/6-.03,.012) for a in[i*pi/6 for i in range(12)]]; p.save(signs.O+'originring.png')
def glyph():   # one word of the abyss, taller than a house
    p=Pen(); r=random.Random(31); q=lambda x,y:(c+x*c,c-y*c); L=lambda a,b,w:p.line([q(*a),q(*b)],w); L((0,.86),(0,-.86),.060); [p.poly([q(-.05,s*.80),q(.05,s*.80),q(0,s*.99)]) for s in(-1,1)]
    for y,x0,x1,d in((.58,-.42,.42,.16),(.22,0,.40,-.22),(.10,-.36,0,.20),(-.24,-.44,.30,.0),(-.52,0,.38,.24)): L((x0,y-d/2),(x1,y+d/2),.044); [p.poly([q(x-.05,y+(d/2 if x==x1 else -d/2)),q(x,y+(d/2 if x==x1 else -d/2)+.075),q(x+.05,y+(d/2 if x==x1 else -d/2)),q(x,y+(d/2 if x==x1 else -d/2)-.075)]) for x in(x0,x1) if x]
    for x,y,s in((-.30,.36,.07),(.30,-.02,.06),(-.28,-.60,.07)): p.d.ellipse([c+(x-s)*c,c-(y+s)*c,c+(x+s)*c,c-(y-s)*c],outline=255,width=int(.022*c))
    p.save(signs.O+'glyph.png')
def creation():   # the first creation: two halves of one eye, a feather and a horn that grow out of the same point; seven small lights, and one that was struck out
    p=Pen(); p.ring(.975,.010); p.runes(72,.925,.058,1,.006); p.ring(.885,.016); p.ring(.862,.004); q=lambda x,y:(c+x*c,c-y*c)
    for i in range(8):
        x,y=p.p(.755,2*pi*i/8); r=(.060 if i else .085)*c; p.d.ellipse([x-r,y-r,x+r,y+r],outline=255,width=int((.010 if i else .014)*c))
        if i: p.d.ellipse([x-r*.45,y-r*.45,x+r*.45,y+r*.45],fill=255)
        else: p.line([(x-r*1.25,y+r*1.25),(x+r*1.25,y-r*1.25)],.016)
    p.d.ellipse([c-.625*c]*2+[c+.625*c]*2,fill=0); p.ring(.625,.018)
    for k in range(5):   # left: feathers
        a=-.35-.42*k; p.poly([p.p(.20,a-.06),p.p(.42,a-.16),p.p(.585-.02*k,a+.02),p.p(.40,a+.10),p.p(.20,a+.05)])
    for k in range(3): a0=.30+.62*k; P_=[p.p(.20+.375*(i/14),a0+.95*(i/14)**1.6) for i in range(15)]; Q_=[p.p(.20+.375*(i/14),a0+.95*(i/14)**1.6+.30*(1-i/14)**.8) for i in range(15)]; p.poly(P_+Q_[::-1])   # right: horns
    E=[(.30*cos(t),.135*sin(t)) for t in[2*pi*k/60 for k in range(60)]]; p.poly([q(x*1.12,y*1.35) for x,y in E],0); p.poly([q(x,y*(1-abs(x)/.62)*1.25) for x,y in E]); p.d.ellipse([c-.098*c]*2+[c+.098*c]*2,fill=0); p.poly([q(0,.095),q(.026,0),q(0,-.095),q(-.026,0)])
    p.line([q(0,.60),q(0,.19)],.012); p.line([q(0,-.19),q(0,-.60)],.012)
    p.save(signs.O+'creation.png')
if __name__=='__main__': runpy.run_path(F+'/../film9/signs9.py',run_name='__main__'); signs.O=sys.argv[1].rstrip('/')+'/'; infernal(); origin(); originring(); glyph(); creation()
