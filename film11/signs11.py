"""Episode 6's signs: the First Angel's own, whole; the seven formations of the Seven and the one they make together; and the sign that is older than Heaven. usage: signs11.py OUTDIR"""
import sys,os; F=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[F+'/../film10',F+'/../film9',F+'/../film8',F+'/../film6',F+'/../film5',F+'/../film4']
import runpy,signs; from signs6 import *; from PIL import Image,ImageChops
def disc(p,r,v=0): p.d.ellipse([c-r*c,c-r*c,c+r*c,c+r*c],fill=v)
q_=lambda x,y:(c+x*c,c-y*c)
def paste(p,name,r,x=0.,y=0.): n=int(2*r*c); im=Image.open(signs.O+name).convert('L').resize((n,n),Image.LANCZOS); b=(int(c+x*c-n/2),int(c-y*c-n/2)); p.im.paste(ImageChops.lighter(im,p.im.crop((*b,b[0]+n,b[1]+n))),b); p.d=signs.ImageDraw.Draw(p.im)
def wing(p,s,a,L,w=.05,n=7,r0=.17):   # one wing: feathers that fan out from a shoulder
    x0,y0=s*r0*cos(a),r0*sin(a)
    for i in range(n): b=a+.62-.19*i; l=L*(1-.09*i); e=(x0+s*cos(b)*l,y0+sin(b)*l); d=(-sin(b)*w*(1-.06*i)*.55,cos(b)*w*(1-.06*i)*.55); m=(x0+s*cos(b)*l*.62,y0+sin(b)*l*.62); p.poly([q_(x0,y0),q_(m[0]+s*d[0],m[1]+d[1]),q_(*e),q_(m[0]-s*d[0]*.6,m[1]-d[1]*.6)])
def first():   # a halo nobody had broken yet, six wings, a star that had not fallen
    p=Pen(); p.ring(.98,.014); p.ring(.945,.005); p.runes(48,.885,.070,7001,.008); p.ring(.835,.014); p.ticks(96,.805,.83,.004); p.spikes(24,.845,.80,.02,pi/24,255); p.star(6,2,.795,.006,0,150); p.star(6,2,.795,.006,pi/6,150); disc(p,.60); p.ring(.60,.016); p.ring(.57,.004)
    for s in(-1,1): wing(p,s,.75,.50,.085); wing(p,s,-.05,.44,.075); wing(p,s,-.85,.38,.065,6)
    disc(p,.155); p.ring(.155,.010); p.spikes(8,.03,.135,.42,0,255,.55); disc(p,.03,255); p.save(signs.O+'first.png')
def formations():   # each of the Seven draws the sky in another hand
    def s0(p): p.spikes(48,.94,1.,.03,0,255,.6); p.ring(.935,.016); p.runes(44,.875,.07,80,.008); p.ring(.82,.008); [p.poly([p.p(.81,a),p.p(.70,a-.030),p.p(.56,a),p.p(.70,a+.030)]) for a in[2*pi*i/16 for i in range(16)]]; p.ring(.69,.005); p.ring(.545,.012)   # swords that all point at the middle
    def s1(p):
        p.ring(.80,.020); p.runes(30,.72,.08,81,.010); p.ring(.655,.010); p.ring(.56,.014)
        for i in range(18): a=2*pi*i/18; p.poly([p.p(.81,a-.15),p.p(.90,a-.10),p.p(.995,a+.10),p.p(.915,a+.06),p.p(.81,a+.13)])   # a wheel of flames
    def s2(p):
        p.ring(.98,.010); p.ticks(120,.93,.97,.005); p.ticks(12,.88,.97,.018); p.ring(.875,.006)
        for i in range(12): a=2*pi*i/12+pi/12; x,y=p.p(.73,a); r=.115*c; p.d.ellipse([x-r,y-r,x+r,y+r],outline=255,width=int(.010*c)); [p.line([(x,y),(x+sin(b)*r*k,y-cos(b)*r*k)],.010) for b,k in((a*3+i,.85),(a*7,.55))]   # twelve hours, every one tells another time
        p.ring(.585,.010); p.ticks(60,.55,.585,.006)
    def s3(p): p.spikes(16,.57,1.,.085,0,255,.72); p.spikes(32,.57,.80,.03,pi/32,160); disc(p,.60); p.ring(.60,.010); p.ring(.565,.016)
    def s4(p):
        p.ring(.965,.016); p.ring(.60,.014); p.ring(.565,.005); p.runes(24,.665,.065,84,.010)
        for i in range(24):   # a chain that has no end
            a=2*pi*i/24; P=[p.p(.84+(.055 if i%2 else .030)*sin(t),a+(.155 if i%2 else .145)*cos(t)) for t in[2*pi*k/24 for k in range(25)]]; p.line(P,.018)
        p.ring(.735,.008)
    def s5(p):
        for k in range(5): p.line([p.p(.60+.38*j/50,2*pi*k/5+1.5*j/50) for j in range(51)],.030*1.0); p.line([p.p(.60+.34*j/50,2*pi*k/5+.28+1.5*j/50) for j in range(51)],.010)   # the eye of a storm
        q=random.Random(5)
        for i in range(10):
            a=2*pi*i/10+.3; r=.60; P=[p.p(r,a)]
            while r<.96: r+=.06; a+=q.uniform(-.09,.09); P.append(p.p(r,a))
            p.line(P,.012)
        p.ring(.585,.020); p.ring(.985,.008)
    def s6(p):
        p.d.ellipse([c-.98*c]*2+[c+.98*c]*2,fill=255); p.d.ellipse([c-.88*c,c-.97*c,c+.965*c,c+.875*c],fill=0); q=random.Random(6)
        for i in range(70): a,r=q.uniform(0,6.28),q.uniform(.60,.93); x,y=p.p(r,a); e=q.choice((.004,.006,.012))*c; p.d.ellipse([x-e,y-e,x+e,y+e],fill=255)
        for i in range(7): a=2*pi*i/7+.2; p.line([p.p(.60,a),p.p(.72,a+.10),p.p(.79,a-.06),p.p(.92,a+.08)],.010)   # cracks in what is
        p.ring(.60,.012); p.ring(.575,.004)
    for k,f in enumerate((s0,s1,s2,s3,s4,s5,s6)): p=Pen(); f(p); disc(p,.53); paste(p,'seven%d.png'%k,.53); p.save(signs.O+'form%d.png'%k)
def grand():   # all seven in one wheel, and nothing in the middle
    p=Pen(); p.ring(.99,.010); p.ring(.955,.018); p.runes(90,.915,.050,7007,.006); p.ring(.880,.008); p.star(7,3,.60,.008); p.star(7,2,.60,.006,0,170); p.star(7,1,.60,.012)
    for i in range(7): x,y=p.p(.60,2*pi*i/7); X,Y=(x-c)/c,(c-y)/c; r=.255*c; p.d.ellipse([x-r,y-r,x+r,y+r],fill=0); paste(p,'form%d.png'%i,.25,X,Y)
    disc(p,.27); p.ring(.27,.016); p.ring(.235,.005); p.spikes(28,.235,.16,.03,0,255,.6); p.save(signs.O+'grand.png')
def ancient():   # red: what is gold. blue: what is violet. green: what is black
    def gold():
        p=Pen(); p.ring(.985,.006); [p.arc(.95,a+.06,a+.84,.020) for a in[2*pi*i/7 for i in range(7)]]; r=random.Random(70)
        for k in range(3):   # three arms that turn into each other and never meet
            a0=2*pi*k/3; P=[p.p(.10+.74*(j/80),a0+3.6*(j/80)**.8) for j in range(81)]; p.line(P,.022); [p.line([p.p(.10+.74*(j/80),a0+3.6*(j/80)**.8),p.p(.10+.74*(j/80)+.07*(1 if j%16 else -1),a0+3.6*(j/80)**.8+.10)],.010) for j in range(16,80,8)]
        for i in range(21): a=2*pi*i/21; h=r.uniform(.03,.07); p.line([p.p(.885-h/2,a),p.p(.885+h/2,a)],.012); x,y=p.p(.885,a+.15); e=.010*c; p.d.ellipse([x-e,y-e,x+e,y+e],fill=255)
        almond_=[q_(.27*cos(t),.13*sin(t)*abs(sin(t))**.3) for t in[2*pi*j/60 for j in range(61)]]; p.poly(almond_,0); p.line(almond_,.016); return p
    def violet():
        p=Pen()
        for k in range(3): a0=2*pi*k/3+pi/3; p.line([p.p(.12+.66*(j/80),a0+3.6*(j/80)**.8) for j in range(81)],.034); p.line([p.p(.14+.56*(j/80),a0+.35-2.6*(j/80)**.9) for j in range(81)],.008,190)
        p.star(7,3,.84,.005,0,200); p.ring(.84,.006); p.ring(.56,.004,150); p.d.ellipse([c-.10*c,c-.10*c,c+.10*c,c+.10*c],fill=255); p.poly([q_(0,.13),q_(.022,0),q_(0,-.13),q_(-.022,0)],0); return p
    def black():
        p=Pen(); disc(p,.97,235); [p.line([p.p(.1+.85*(j/80),2*pi*k/3+.55+3.6*(j/80)**.8) for j in range(81)],.10,255) for k in range(3)]; return p
    g,v,b=[f().im.resize((1024,1024),Image.LANCZOS) for f in(gold,violet,black)]; Image.merge('RGB',(g,b,v)).save(signs.O+'ancient.png')
if __name__=='__main__': runpy.run_path(F+'/../film10/signs10.py',run_name='__main__'); signs.O=sys.argv[1].rstrip('/')+'/'; first(); formations(); grand(); ancient()
