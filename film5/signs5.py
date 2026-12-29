"""The signs of heaven, white on black: seven archangels, the mark of the First Angel, the circle a falling soldier burns into the ground. usage: signs5.py OUTDIR"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../film4')
import signs; from signs import *
def disc(p,r,v=0): p.d.ellipse([c-r*c,c-r*c,c+r*c,c+r*c],fill=v)
def rim(p,k,n=30): p.ring(.97,.020); p.ring(.925,.005); p.runes(n,.86,.075,60+k,.008); p.ring(.79,.010); p.dots(7,.945,.020)
def sword(p,y0,y1,w,x=0,v=255): X=c+x*c; a,b=c+y0*c,c+y1*c; h=b-a; p.poly([(X,a),(X+w*c,a+h*.10),(X+w*.8*c,a+h*.70),(X-w*.8*c,a+h*.70),(X-w*c,a+h*.10)],v); p.line([(X-w*3.6*c,a+h*.72),(X+w*3.6*c,a+h*.72)],w*.9,v); p.line([(X,a+h*.72),(X,b)],w*.8,v); p.d.ellipse([X-w*c,b-w*c,X+w*c,b+w*c],fill=v)
def almond(p,w,h,lw): q=[(c+w*c*x,c-h*c*(1-x*x)) for x in[-1+j/20 for j in range(41)]]+[(c+w*c*x,c+h*c*(1-x*x)) for x in[1-j/20 for j in range(41)]]; p.line(q+[q[0]],lw)
def s0(p): p.spikes(24,.44,.76,.055,0,255,.66); disc(p,.44); p.ring(.44,.016); almond(p,.38,.21,.018); disc(p,.125,255); disc(p,.05); [p.line([p.p(.17,a),p.p(.31,a*1.0)],.010) for a in(-.5,0,.5)]   # authority: the eye in the sun
def s1(p): [p.poly([p.p(.30,a-.16),p.p(.50,a-.10),p.p(.75,a+.10*(-1)**i),p.p(.52,a+.10),p.p(.30,a+.16)]) for i,a in enumerate([2*pi*k/12 for k in range(12)])]; disc(p,.36); p.ring(.36,.014); sword(p,-.62,.62,.060)   # war: a blade in a burning wheel
def s2(p): p.ticks(12,.62,.76,.030); p.ticks(60,.70,.76,.007); p.ring(.60,.010); p.poly([p.p(.0,0),(c-.05*c,c-.10*c),(c,c-.58*c),(c+.05*c,c-.10*c)]); p.poly([p.p(.42,2.1),p.p(.09,2.1+.5),p.p(.05,2.1+pi),p.p(.09,2.1-.5)]); disc(p,.075,255); disc(p,.03); p.arc(.44,.5,1.9,.02); p.arc(.44,3.3,5.4,.02)   # time
def s3(p): p.spikes(8,.13,.76,.33,0,255,.62); p.spikes(8,.07,.48,.30,pi/8,150); p.poly([p.p(.25,i*pi/4) for i in range(8)],0); p.star(8,3,.25,.010); disc(p,.07,255)   # light
def s4(p):   # judgment: scales held by a chain
    sword(p,-.66,.60,.035); p.line([(c-.46*c,c-.34*c),(c+.46*c,c-.34*c)],.030)
    for s in(-1,1): x=c+s*.44*c; [p.line([(x,c-.34*c),(x+q*.19*c,c+.10*c)],.010) for q in(-1,1)]; p.d.pieslice([x-.23*c,c-.10*c,x+.23*c,c+.32*c],0,180,fill=255)
    for i in range(24): a=2*pi*i/24; x,y=p.p(.70,a); q=.050*c if i%2 else .036*c; p.d.ellipse([x-q,y-q,x+q,y+q],outline=255,width=int(.012*c))
def s5(p): p.poly([(c+.13*c,c-.72*c),(c-.30*c,c+.08*c),(c-.03*c,c+.08*c),(c-.16*c,c+.72*c),(c+.32*c,c-.14*c),(c+.05*c,c-.14*c)]); [p.line([p.p(.72-.40*t,a+t*1.5) for t in[j/24 for j in range(25)]],.022) for a in(1.0,1.8,1.0+pi,1.8+pi)]   # storms
def s6(p): disc(p,.60,255); p.d.ellipse([c-.38*c,c-.62*c,c+.70*c,c+.46*c],fill=0); p.line([p.p(.05+.40*t,1+t*3.4*pi) for t in[j/160 for j in range(161)]],.018); q=random.Random(4); [p.poly([p.p(r,a-.05),p.p(r+.09,a),p.p(r,a+.06),p.p(r-.05,a)]) for a,r in[(q.uniform(.0,1.7),q.uniform(.56,.70)) for _ in range(9)]]   # the void
SEVEN=(s0,s1,s2,s3,s4,s5,s6)
def mark():   # his: a halo somebody broke, a star that is still falling, two wings
    p=Pen(); p.arc(.62,.42,2*pi-.42,.050); p.arc(.72,.60,2.2,.012); p.arc(.72,2*pi-2.2,2*pi-.60,.012); L=lambda n,r0,r1,b,a0: p.spikes(n,r0,r1,b,a0)
    p.poly([(c,c-.95*c),(c+.085*c,c-.12*c),(c+.40*c,c),(c+.085*c,c+.12*c),(c,c+.80*c),(c-.085*c,c+.12*c),(c-.40*c,c),(c-.085*c,c-.12*c)]); disc(p,.085); disc(p,.045,255)
    for s in(-1,1):
        for i in range(4): a=s*(1.05+.30*i); p.poly([p.p(.66,a-.05*s),p.p(.80,a-.11*s),p.p(.985-.055*i,a-.02*s),p.p(.78,a+.09*s),p.p(.66,a+.07*s)])
    p.save(signs.O+'mark.png')
def fall():   # what a soldier of heaven burns into the earth when he hits it
    p=Pen(); p.ring(.985,.012); p.ring(.955,.004); p.runes(64,.905,.062,41,.006); p.ring(.855,.012); p.star(7,3,.85,.009,0,235); p.star(7,2,.85,.005,pi/7,170); disc(p,.40); p.ring(.40,.014); p.runes(28,.345,.060,42,.007); p.ring(.295,.007); p.spikes(14,.12,.285,.16,0,255,.6); disc(p,.085); disc(p,.05,255)
    for i in range(7): x,y=p.p(.62,2*pi*i/7); r=.105*c; p.d.ellipse([x-r,y-r,x+r,y+r],fill=0); p.d.ellipse([x-r,y-r,x+r,y+r],outline=255,width=int(.012*c)); p.poly([(x+sin(a)*r*(.72 if k%2==0 else .26),y-cos(a)*r*(.72 if k%2==0 else .26)) for k,a in enumerate([2*pi*j/(2*(i+3)) for j in range(2*(i+3))])])
    p.save(signs.O+'fall.png')
if __name__=='__main__':
    signs.O=sys.argv[1].rstrip('/')+'/'; os.makedirs(signs.O,exist_ok=True); mark(); fall()
    for k,f in enumerate(SEVEN): p=Pen(); rim(p,k); f(p); p.save(signs.O+'seven%d.png'%k)
