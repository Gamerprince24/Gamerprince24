"""Episode 2's signs and three new ones: the rune under a Celestial Step, the paving of the square, the ring on the floor of the memory. usage: signs8.py OUTDIR"""
import sys,os,random; F=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[F+'/../film6',F+'/../film5',F+'/../film4']
import runpy,signs; from signs6 import *
from PIL import Image,ImageDraw
def step():   # a compass that has only one direction: forward. a wing on each side of the arrow, seven strokes of speed behind it
    p=Pen(); p.ring(.975,.012); p.runes(64,.925,.060,301,.0065); p.ring(.880,.016); p.ring(.850,.005); p.star(7,3,.845,.007,0,235); p.star(7,2,.845,.004,pi/7,140)
    for i in range(7): a=2*pi*i/7; p.poly([p.p(.86,a-.050),p.p(.70,a),p.p(.86,a+.050),p.p(.99,a)])
    disc(p,.56); p.ring(.56,.014); p.ring(.525,.005); p.runes(36,.485,.044,302,.006); p.ring(.445,.008)
    q=lambda x,y:(c+x*c,c-y*c)
    p.poly([q(0,.42),q(.085,.12),q(.030,.15),q(.030,-.36),q(0,-.42),q(-.030,-.36),q(-.030,.15),q(-.085,.12)])
    for s in(-1,1):
        for i in range(4): p.poly([q(s*.05,.10-.115*i),q(s*(.36-.05*i),.24-.13*i),q(s*(.30-.05*i),.10-.13*i),q(s*.05,.03-.115*i)])
    p.save(signs.O+'step.png')
def plaza(N=4096,R=31.):   # red: inlay of gold. green: joints and cracks. blue: how dark each slab is
    r=random.Random(88); K=N/2/R; ce=N/2; im=Image.new('RGB',(N,N),(0,0,128)); A,G,B_=[Image.new('L',(N,N),v) for v in(0,0,128)]; da,dg,db=[ImageDraw.Draw(q) for q in(A,G,B_)]
    P=lambda a,q:(ce+sin(a)*q*K,ce-cos(a)*q*K); box=lambda q:[ce-q*K,ce-q*K,ce+q*K,ce+q*K]
    q=30.6; k=0
    while q>3.2:
        w=r.choice((1.7,2.1,2.5)); n=max(8,int(2*pi*q/2.9)); o=r.random()
        for i in range(n):
            a0,a1=2*pi*(i+o)/n,2*pi*(i+1+o)/n; v=int(128+r.gauss(0,34)); pts=[P(a0+(a1-a0)*j/6,q) for j in range(7)]+[P(a1-(a1-a0)*j/6,max(0,q-w)) for j in range(7)]; db.polygon(pts,fill=max(20,min(240,v))); dg.line([P(a0,q),P(a0,q-w)],fill=200,width=5)
        dg.ellipse(box(q),outline=210,width=6); q-=w; k+=1
    for _ in range(46):   # cracks
        a,q=r.uniform(0,2*pi),30*math.sqrt(r.random()); x,y=P(a,q); d=r.uniform(0,2*pi); w=r.choice((3,4,7,9)); pts=[(x,y)]
        for _ in range(r.randint(8,22)): d+=r.gauss(0,.55); x+=cos(d)*46; y+=sin(d)*46; pts.append((x,y)); r.random()<.25 and dg.line([(x,y),(x+cos(d+1.1)*70,y+sin(d+1.1)*70)],fill=200,width=3)
        dg.line(pts,fill=255,width=w,joint='curve')
    ring=lambda q,w,v=255:da.ellipse(box(q),outline=v,width=int(w*K))
    [ring(*z) for z in((29.6,.34),(28.9,.10),(24.4,.14),(23.6,.30),(15.4,.26),(14.8,.09),(9.6,.09),(9.0,.26),(3.4,.20))]
    for i in range(14):   # rays of a sun: long and short, tapering like blades
        a=2*pi*i/14; l,w=(23.4,.020) if i%2==0 else (15.0,.012); da.polygon([P(a-w,9.2),P(a-w*1.6,(9.2+l)/2),P(a,l),P(a+w*1.6,(9.2+l)/2),P(a+w,9.2)],outline=255,width=9)
        b=a+pi/14; da.polygon([P(b,24.8),P(b+.045,26.6),P(b,28.6),P(b-.045,26.6)],fill=255)
    for i in range(7): a=2*pi*i/7; [da.line([P(a,8.9),P(a+j*2*pi/7,8.9)],fill=255,width=7) for j in(2,3)]
    f=lambda n,q,h,s:[(lambda a:[da.line([P(a+u0*h/q,q+v0*h),P(a+u1*h/q,q+v1*h)],fill=255,width=7) for u0,v0,u1,v1 in rr.sample(((0,-.5,0,.5),(-.35,.5,.35,.5),(-.35,-.5,.35,.5),(.35,-.5,-.35,.5),(-.35,0,.35,0),(-.35,-.5,-.35,.5),(.35,-.5,.35,.2),(-.35,-.5,.35,-.5)),3)])(2*pi*i/n) for rr in[random.Random(s)] for i in range(n)]
    f(120,26.6,1.0,5); f(84,19.6,1.3,6); f(48,12.2,1.1,7)
    Image.merge('RGB',(A,G,B_)).save(signs.O+'plaza.png')
if __name__=='__main__': runpy.run_path(F+'/../film6/signs6.py',run_name='__main__'); signs.O=sys.argv[1].rstrip('/')+'/'; step(); plaza()
