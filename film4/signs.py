"""Paints the magic circles, white on black: one hand per god. usage: signs.py OUTDIR"""
import sys,os,math,random
from PIL import Image,ImageDraw,ImageFilter
N=2048; c=N/2; sin,cos,pi=math.sin,math.cos,math.pi
class Pen:
    def __init__(s): s.im=Image.new('L',(N,N),0); s.d=ImageDraw.Draw(s.im)
    p=staticmethod(lambda r,a:(c+sin(a)*r*c,c-cos(a)*r*c))
    def ring(s,r,w,v=255): s.d.ellipse([c-r*c,c-r*c,c+r*c,c+r*c],outline=v,width=int(w*c))
    def arc(s,r,a,b,w,v=255): s.poly([s.p(r+w/2,a+(b-a)*i/40) for i in range(41)]+[s.p(r-w/2,b-(b-a)*i/40) for i in range(41)],v)
    def line(s,q,w,v=255): s.d.line(q,fill=v,width=max(1,int(w*c)),joint='curve')
    def poly(s,q,v=255): s.d.polygon(q,fill=v)
    def star(s,n,k,r,w,a0=0,v=255):
        for i in range(n): s.line([s.p(r,a0+2*pi*i/n),s.p(r,a0+2*pi*(i+k)/n)],w,v)
    def spikes(s,n,r0,r1,b,a0=0,v=255,alt=1): [s.poly([s.p(r0,a0+2*pi*i/n-b),s.p(r0+(r1-r0)*(alt if i%2 else 1),a0+2*pi*i/n),s.p(r0,a0+2*pi*i/n+b)],v) for i in range(n)]
    def ticks(s,n,r0,r1,w,v=255): [s.line([s.p(r0,2*pi*i/n),s.p(r1,2*pi*i/n)],w,v) for i in range(n)]
    def dots(s,n,r,q,a0=0,v=255): [s.d.ellipse([x-q*c,y-q*c,x+q*c,y+q*c],fill=v) for x,y in[s.p(r,a0+2*pi*i/n) for i in range(n)]]
    def runes(s,n,r,h,seed,w=.007,v=255):   # an alphabet nobody taught us
        q=random.Random(seed)
        for i in range(n):
            a=2*pi*i/n; k=h*.62/r/1.0; P=lambda x,y:s.p(r+y*h,a+x*k*.5); s.line([P(-.5,-.5) if q.random()<.4 else P(0,-.5),P(0,.5)],w,v)
            for _ in range(q.choice((2,2,3))): s.line([P(q.choice((-.6,0,.6)),q.choice((-.5,-.2,.1,.5))),P(q.choice((-.6,0,.6)),q.choice((-.5,0,.3,.5)))],w,v)
            if q.random()<.35: x,y=P(q.choice((-.5,.5)),.35); s.d.ellipse([x-h*.13*c,y-h*.13*c,x+h*.13*c,y+h*.13*c],fill=v)
    def save(s,n): im=s.im; g=im.filter(ImageFilter.GaussianBlur(14)).point(lambda x:int(x*.42)); from PIL import ImageChops; ImageChops.lighter(im,g).resize((1024,1024),Image.LANCZOS).save(n)
def judge():
    p=Pen(); p.ring(.97,.012); p.ring(.94,.005); p.runes(40,.885,.075,1); p.ring(.83,.010); p.ticks(120,.80,.83,.004); p.star(12,5,.80,.006,0,190); p.spikes(12,.56,.70,.05,pi/12); p.ring(.56,.014); p.runes(24,.505,.06,2,.006); p.ring(.455,.006)
    p.spikes(24,.30,.44,.045,0,235,.6); p.d.ellipse([c-.30*c]*2+[c+.30*c]*2,fill=0); p.ring(.30,.010)   # scales held by a sword
    p.poly([p.p(.27,0),(c+.022*c,c-.20*c),(c+.022*c,c+.18*c),(c-.022*c,c+.18*c),(c-.022*c,c-.20*c)]); p.line([(c-.17*c,c-.09*c),(c+.17*c,c-.09*c)],.018)
    for s in(-1,1): x=c+s*.16*c; p.line([(x,c-.09*c),(x-.065*c,c+.06*c)],.006); p.line([(x,c-.09*c),(x+.065*c,c+.06*c)],.006); p.d.pieslice([x-.075*c,c-.01*c,x+.075*c,c+.13*c],0,180,fill=255)
    p.save(O+'judge.png')
def clock():
    p=Pen(); p.ring(.98,.016); p.ring(.945,.004); p.ticks(60,.90,.945,.005); p.ticks(12,.87,.945,.014); p.ring(.87,.006)
    for i,s in enumerate(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')):
        a=2*pi*i/12; w={'I':.026,'V':.062,'X':.062}; L=sum(w[q] for q in s); x=-L/2
        for q in s:
            P=lambda u,v,x=x,q=q:p.p(.785+v*.06,a+(x+u*w[q])/.785); B=.011
            if q=='I': p.line([P(.5,-1),P(.5,1)],B)
            if q=='V': p.line([P(.1,1),P(.5,-1)],B); p.line([P(.5,-1),P(.9,1)],B*.6)
            if q=='X': p.line([P(.1,1),P(.9,-1)],B); p.line([P(.1,-1),P(.9,1)],B*.6)
            x+=w[q]
    p.ring(.70,.012); p.ring(.67,.004)
    def gear(x,y,r,n,v=210):
        for i in range(n): a=2*pi*i/n; p.line([(x+cos(a)*r*c*.86,y+sin(a)*r*c*.86),(x+cos(a)*r*c*1.05,y+sin(a)*r*c*1.05)],r*.16,v)
        p.d.ellipse([x-r*c*.9,y-r*c*.9,x+r*c*.9,y+r*c*.9],outline=v,width=int(r*c*.16)); [p.line([(x,y),(x+cos(i*pi/3)*r*c*.8,y+sin(i*pi/3)*r*c*.8)],r*.09,v) for i in range(6)]
    gear(c-.27*c,c-.22*c,.24,18); gear(c+.24*c,c-.10*c,.21,16,170); gear(c-.02*c,c+.32*c,.23,18,190)
    q=[p.p(.02+.62*i/300,i/300*6*pi) for i in range(301)]; p.line(q,.004,150); p.d.ellipse([c-.05*c]*2+[c+.05*c]*2,fill=255); p.save(O+'clock.png')
def hands():
    p=Pen()
    for a,L,w in((0,.66,.045),): p.poly([p.p(.0,0),(c-w*c,c-.12*c),(c-w*.5*c,c-.42*c),(c,c-L*c),(c+w*.5*c,c-.42*c),(c+w*c,c-.12*c)]); p.d.ellipse([c-.075*c,c-.50*c,c+.075*c,c-.35*c],outline=255,width=int(.02*c)); p.line([(c,c),(c,c+.16*c)],.03); p.d.ellipse([c-.05*c,c+.12*c,c+.05*c,c+.22*c],fill=255)
    p.save(O+'hand.png')
def void():
    p=Pen(); q=random.Random(6)
    for k in range(7):   # rings that were broken and never put back
        r=.95-.105*k
        for i in range(q.choice((3,4,5))): a=q.uniform(0,2*pi); p.arc(r+q.uniform(-.015,.015),a,a+q.uniform(.5,1.7),q.choice((.006,.012,.024)),q.choice((255,200,150)))
    for i in range(26): a=2*pi*i/26+q.uniform(-.06,.06); r=q.uniform(.55,.9); p.poly([p.p(r,a-.035),p.p(r+q.uniform(.08,.2),a+q.uniform(-.05,.05)),p.p(r,a+.035),p.p(r-.05,a)])
    p.runes(13,.60,.085,8,.008); p.spikes(9,.24,.52,.13,.2,255,.62); p.d.ellipse([c-.27*c]*2+[c+.27*c]*2,fill=0); p.ring(.27,.018); p.ring(.225,.005); p.poly([p.p(.2,pi/2),p.p(.085,0),p.p(.2,-pi/2),p.p(.085,pi)]); p.poly([p.p(.03,pi/2),p.p(.085,0),p.p(.03,-pi/2),p.p(.085,pi)],0); p.save(O+'void.png')
def crest():   # the first sign, from which the others were stolen: sun, petals, an open eye
    p=Pen(); p.ring(.985,.006); p.spikes(72,.90,.98,.018,0,255,.5); p.ring(.90,.010); p.ring(.875,.004); p.runes(54,.82,.07,11,.006); p.ring(.765,.008)
    for k,(r,n,v) in enumerate(((.74,16,255),(.60,12,220))):
        for i in range(n):
            a=2*pi*i/n+k*pi/n; q=[p.p(r*(.42+.58*t),a+.17*sin(pi*t**.8)*(16/n)) for t in[j/20 for j in range(21)]]+[p.p(r*(.42+.58*t),a-.17*sin(pi*t**.8)*(16/n)) for t in[1-j/20 for j in range(21)]]; p.line(q+[q[0]],.007,v); p.line([p.p(r*.5,a),p.p(r*.92,a)],.004,v)
    p.d.ellipse([c-.31*c]*2+[c+.31*c]*2,fill=0); p.ring(.31,.014); p.spikes(24,.20,.29,.05,0,255,.7); p.d.ellipse([c-.205*c]*2+[c+.205*c]*2,fill=0); q=[(c+.19*c*x,c-.10*c*(1-x*x)) for x in[-1+j/20 for j in range(41)]]+[(c+.19*c*x,c+.10*c*(1-x*x)) for x in[1-j/20 for j in range(41)]]; p.line(q+[q[0]],.012); p.d.ellipse([c-.065*c]*2+[c+.065*c]*2,fill=255); p.d.ellipse([c-.028*c]*2+[c+.028*c]*2,fill=0); p.save(O+'crest.png')
def call():   # the tournament: four thrones round a small man
    p=Pen(); p.ring(.97,.022); p.ring(.92,.006); p.runes(36,.855,.08,21,.009); p.ring(.79,.012); p.star(8,3,.77,.010,0,220); p.star(4,1,.77,.020,pi/4); p.dots(8,.785,.022)
    for i in range(4):
        x,y=p.p(.56,i*pi/2); r=.135*c; p.d.ellipse([x-r,y-r,x+r,y+r],fill=0); p.d.ellipse([x-r,y-r,x+r,y+r],outline=255,width=int(.012*c)); u=r*.6
        if i==0: p.poly([(x,y-u*1.2),(x+u*.16,y+u*.4),(x-u*.16,y+u*.4)]); p.line([(x-u*.5,y+u*.4),(x+u*.5,y+u*.4)],.016); p.line([(x,y+u*.4),(x,y+u)],.014)
        if i==1: p.d.ellipse([x-u,y-u,x+u,y+u],fill=255); p.d.ellipse([x-u*.4,y-u*1.05,x+u*1.4,y+u*.85],fill=0)
        if i==2: p.poly([(x-u*.7,y-u),(x+u*.7,y-u),(x-u*.7,y+u),(x+u*.7,y+u)])
        if i==3: p.line([(x-u,y-u*.5),(x+u,y-u*.5)],.012); p.line([(x,y-u),(x,y+u)],.012); [p.d.pieslice([x+s*u*.8-u*.4,y-u*.1,x+s*u*.8+u*.4,y+u*.6],0,180,fill=255) for s in(-1,1)]
    p.d.ellipse([c-.24*c]*2+[c+.24*c]*2,fill=0); p.ring(.24,.012); p.spikes(16,.17,.235,.09,0,255,.6); p.d.ellipse([c-.17*c]*2+[c+.17*c]*2,fill=0); p.d.ellipse([c-.035*c,c-.125*c,c+.035*c,c-.055*c],fill=255); p.poly([(c-.05*c,c-.04*c),(c+.05*c,c-.04*c),(c+.035*c,c+.13*c),(c-.035*c,c+.13*c)]); p.save(O+'call.png')
def war():
    p=Pen(); p.spikes(28,.80,.98,.07,0,255,.62); p.d.ellipse([c-.82*c]*2+[c+.82*c]*2,fill=0); p.ring(.82,.020); p.ring(.77,.006); p.runes(18,.69,.12,31,.013); p.ring(.60,.012); p.star(7,3,.60,.016); p.star(7,2,.60,.006,pi/7,200); p.save(O+'war.png')
if __name__=='__main__': O=sys.argv[1].rstrip('/')+'/'; os.makedirs(O,exist_ok=True); [f() for f in(judge,clock,hands,void,crest,call,war)]
