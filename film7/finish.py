"""The lab: light that spills over the lens, bloom, the colour of each part of the story, dissolves, captions, the count, the cards -> mp4.
finish.py FRAMES OUT.mp4 AUDIO [start end]  |  finish.py FRAMES OUTDIR/ : graded stills of whatever frames exist. The drawing pen is Episode 2's (film6/finish.py)."""
import os,sys; D_=os.path.dirname(os.path.abspath(__file__)); _s=open(D_+'/../film6/finish.py').read(); exec(compile(_s[:_s.index('# ---- impact frames')],'film6/finish.py','exec'))
from functools import lru_cache
M=PL['marks']; NEW=('leak','dust','photo','stars','speedw','title'); sm=lambda a,b,t:(lambda q:q*q*(3-2*q))(min(1,max(0,(t-a)/(b-a)))); C3=lambda *c:np.array(c[::-1],np.float32)
# ---- captions
CAP=[]; WHO=dict(narr=(255,240,214),niko=(140,205,255),mira=(255,168,178),theo=(255,212,74),lio=(158,232,150)); WHO.update(ylio=WHO['lio'],yniko=WHO['niko'])
for id,who,tx,*_ in LINES:
    if id[0]=='@' or id not in T: continue
    w=tx.split(); ch=[]
    while w: n=2 if len(w)>1 and w[0][-1] not in '.!?,' and len(w[0]+w[1])<12 and len(w)!=3 else 1; ch.append(' '.join(w[:n])); w=w[n:]
    a,b=T[id]; b+=.06; q=[len(c)+1.5 for c in ch]; t=a
    for c,l_ in zip(ch,q): CAP.append((t,t+(b-a)*l_/sum(q),c,who)); t+=(b-a)*l_/sum(q)
def art(tx,i,who):
    z=92 if who=='narr' else 116; f=ImageFont.truetype(FP,z); W_=f.getlength(tx)
    if W_>880: f=ImageFont.truetype(FP,int(z*880/W_)); W_=f.getlength(tx)
    im=Image.new('RGBA',(1000,240)); d=ImageDraw.Draw(im); d.text((500,126),tx,font=f,anchor='mm',fill=(16,10,22),stroke_width=14,stroke_fill=(16,10,22)); d.text((500,118),tx,font=f,anchor='mm',fill=WHO[who],stroke_width=1)
    return np.asarray(im.transform(im.size,Image.AFFINE,(1,.20,-24,0,1,0),resample=3) if who=='narr' else im.rotate((-2.0,1.4,0)[i%3],resample=3)).astype(np.float32)   # the storyteller leans
ART=[art(c[2],i,c[3]) for i,c in enumerate(CAP)]
# ---- letters of gold
def words(lines,size,font,gap,y0,wght=None):
    im=Image.new('L',(X,Y)); d=ImageDraw.Draw(im); y=y0
    for l,s in zip(lines,size):
        f=ImageFont.truetype(F4+'/'+font,s); wght and f.set_variation_by_axes([wght]); q=min(1,980/f.getlength(l))
        if q<1: f=ImageFont.truetype(F4+'/'+font,int(s*q)); wght and f.set_variation_by_axes([wght])
        d.text((X/2,y),l,font=f,anchor='mm',fill=255); y+=s*gap
    return np.asarray(im).astype(np.float32)/255
CD='CinzelDecorative-Black.ttf'; TI=words(['ONE MORE','NIGHT','TOGETHER'],[128,176,128],CD,1.02,250); TK=words(['KISHH CLIPS PRESENTS'],[40],'Cinzel.ttf',1.3,140,700)
HN=words(['HAPPY','NEW YEAR'],[150,150],CD,1.05,470); YR=words(['2027!'],[330],CD,1.,850); KC=words(['KISHH CLIPS'],[84],'Cinzel.ttf',1.,1150,800); QT=words(["Here's to more memories,",'more laughter, and more','beautiful beginnings.'],[56]*3,'Cinzel.ttf',1.38,1330,600)
SHO=words(['HAPPY','NEW YEAR!'],[190,190],CD,1.0,1400)
def num(n): return words([str(n)],[560 if n<10 else 500],'Cinzel.ttf',1,1420,900)   # its 1 is a one, not an I
NUMS={n:num(n) for n in range(1,11)}
def goldtx(M_,t,k,sweep):   # cast letters: bevel, a sweep of light, a glow, and a shadow that keeps them readable over fire
    b=cv2.GaussianBlur(M_,(0,0),3.5); gy=cv2.Sobel(b,cv2.CV_32F,0,1,ksize=3)*.9; gx=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=3)*.5; v=.66+.34*np.cos((yy-900)/120)+.9*(gy+gx); s=np.exp(-((xx+yy*.35-sweep)/90)**2); c=np.clip(np.stack([.22+.40*v+.6*s,.56+.36*v+.4*s,.82+.28*v+.3*s],-1),0,1.1); m=cv2.resize(M_,(QX,QY),interpolation=cv2.INTER_AREA); return c,M_[...,None]*k,up(cv2.GaussianBlur(m,(0,0),5)*.9+cv2.GaussianBlur(m,(0,0),16)*.9)[...,None]*k,up(cv2.GaussianBlur(m,(0,0),22))[...,None]*k
def lay(g,q,dark=.75):   # letters over a picture
    c,m,sh,gl=q; g=g*(1-np.clip(sh,0,1)*dark); g=1-(1-g)*(1-np.clip(gl*C3(.62,.34,.08)*.55,0,1)); return g*(1-m)+c*m
def zoom(m,z,cy): return cv2.warpAffine(m,np.float32([[z,0,X/2*(1-z)],[0,z,cy*(1-z)]]),(X,Y)) if abs(z-1)>1e-3 else m
def ink(g,m,k,col=(1,.93,.80)): b=up(cv2.GaussianBlur(cv2.resize(m,(QX,QY),interpolation=cv2.INTER_AREA),(0,0),6)*1.5)[...,None]*k; g=g*(1-np.clip(b,0,1)*.75); return g*(1-m[...,None]*k)+C3(*col)*m[...,None]*k
def card(g,t):
    k=sm(.55,1.15,t)*(1-sm(3.0,3.5,t))
    if k>0: g=lay(g,goldtx(zoom(TI,1.+.02*(t-.5),410),t,k,-200+(t-.7)*900),.6); g=ink(g,TK,k*.95)
    a,b=T['@count']
    if a<=t<b: n=10-int(t-a); q=(t-a)%1; z=1.55-.55*min(1,q/.13)**.5 if q<.13 else 1+.04*(q-.13); kk=1-sm(.72,.97,q); g=lay(g,goldtx(zoom(NUMS[n],z,1420),t,kk,-100+q*2200),.55)
    a=M['T_MID']-.45
    if a<=t<a+1.9: q=t-a; z=1.5-.5*min(1,q/.16)**.5 if q<.16 else 1+.02*(q-.16); g=lay(g,goldtx(zoom(SHO,z,1500),t,1-sm(1.35,1.85,q),-300+q*1200),.6)
    a,b=T['@title']
    if a<=t:
        o=1-sm(T['end']-.75,T['end']-.05,t); q=t-a; g=g*(1-.34*sm(0,.7,q)); k=sm(.10,.70,q)*o; g=lay(g,goldtx(HN,t,k,-300+(q-.4)*800),.6); y=sm(.45,.62,q)*o; z=1.4-.4*sm(.45,.70,q)+.012*q
        if y>0: g=lay(g,goldtx(zoom(YR,z,850),t,y,-300+(q-1.1)*800),.6)
        g=ink(g,KC,sm(1.1,1.6,q)*o,(1,.84,.50)); g=ink(g,QT,sm(1.6,2.2,q)*o)
    return g
# ---- the pen's new strokes
def more(g,L,t):
    for kind,pt,u,a in L:
        k=a.get('k',1.); c=pt[0] if pt else (X/2,Y/2)
        if kind=='leak' and k>.004:   # light that got into the camera: how a memory starts and ends
            p=np.clip(1.15-np.hypot((qx-X*(1.1-.5*k))/X,(qy-Y*(.30+.2*k))/Y)*(1.25-.95*k),0,1.3); g=1-(1-g)*(1-np.clip(up(p)[...,None]*C3(1,.80,.42)*min(1,k*1.25),0,1)); g=g+(C3(1,.95,.80)-g)*max(0,k-.62)/.38*.96
        elif kind=='dust' and 0<a['q']<1:
            q=a['q']; R=a['r']*u; s=np.zeros((QY,QX),np.float32); r=np.random.default_rng(3)
            for i in range(16): an=r.uniform(0,2*pi); d=R*(.3+.9*q**.5)*r.uniform(.5,1.1); s=np.maximum(s,np.exp(-(np.hypot(qx-c[0]-cos(an)*d,(qy-c[1]+abs(sin(an))*d*.45)*1.4)/(R*(.22+.35*q)))**2)*r.uniform(.5,1))
            g=g+(C3(.86,.80,.58)-g)*up(s)[...,None]*.55*(1-q)**1.2
        elif kind=='stars' and a['q']<1.1:   # what a small red ball does to a head
            q=a['q']; R=a['r']*u; o=np.zeros((Y,X,3),np.uint8); m=np.zeros((Y,X),np.uint8)
            for i in range(5): an=q*7+i*2*pi/5; p=(c[0]+cos(an)*R*1.25,c[1]+sin(an)*R*.34); z=R*.24*(1+.25*sin(an)); s=np.array([(p[0]+(z if j%2==0 else z*.45)*sin(j*pi/5+q*4),p[1]-(z if j%2==0 else z*.45)*cos(j*pi/5+q*4)) for j in range(10)]); poly(o,s,bgr((1,.86,.20))); poly(m,s,255)
            m=m[...,None].astype(np.float32)/255*min(1,(1.1-q)*4)*min(1,q*12); g=g*(1-m)+o.astype(np.float32)/255*m
        elif kind=='speedw' and k>.01:
            r=np.random.default_rng(int(t*30)*7+1); o=np.zeros((Y,X,3),np.uint8)
            for _ in range(22): y=Y/2+r.choice((-1,1))*(330+620*r.random()**.8); x=r.uniform(-200,X); l=r.uniform(200,560); s=np.linspace(-1,1,9); stroke(o,np.stack([x+s*l,np.full(9,y)],1),(1-np.abs(s))**.8*r.uniform(1,3),bgr((1,.92,.78)))
            g=1-(1-g)*(1-o.astype(np.float32)/255*k)
        elif kind=='photo':   # a print with a white border
            im=cv2.resize(g,(900,1200)) if 0 else g[250:1530,60:1020]; w=np.full((Y,X,3),0,np.float32); w[:]=g*.30; w[190:1700,30:1050]=C3(.97,.95,.90); w[250:1530,60:1020]=im; g=cv2.warpAffine(w,cv2.getRotationMatrix2D((X/2,Y/2),2.2,1.0),(X,Y),borderMode=cv2.BORDER_REFLECT)
    return g
# ---- the colour of the story. lift, gamma, gain for (r,g,b), contrast, colour, bloom, vignette
LOOK=dict(
open=((.004,.012,.034),(1.02,1.0,1.00),(1.10,1.02,.90),.34,1.16,.55,.34),   # amber windows, navy night
mem=((.036,.022,.010),(1.08,1.03,.98),(1.09,1.03,.91),.26,1.14,1.05,.30),   # everything was golden then
fest=((.012,.008,.016),(1.06,1.02,.98),(1.08,1.02,.94),.40,1.22,.65,.28),
reun=((.026,.018,.018),(1.15,1.09,1.0),(1.12,1.04,.90),.24,1.10,.80,.26),   # cream and gold, soft
mid=((.004,.008,.036),(1.02,1.0,1.03),(1.09,1.02,.95),.42,1.24,1.0,.26),   # deep blue, and all that light
none=((.008,.008,.012),(1,1,1),(1.04,1,.98),.32,1.14,.6,.28))
def look(g,m,k):
    a,b=LOOK['open' if m!='mid' else 'fest'],LOOK[m]; q=[np.array(x)*(1-k)+np.array(y)*k for x,y in zip(a,b)]; li,ga,gn=(C3(*v) for v in q[:3]); co,sa,bl,vi=map(float,q[3:])
    s=cv2.resize(g,(QX,QY),interpolation=cv2.INTER_AREA); mx=s.max(2,keepdims=True); mn=s.min(2,keepdims=True); hot=s*np.clip((mx-.70)/.30,0,1)*np.clip((mx-mn)*2.+.30,0,1); g=1-(1-np.clip(g,0,1))*np.exp(-up(cv2.GaussianBlur(hot,(0,0),3)*.30+cv2.GaussianBlur(hot,(0,0),12)*.34+cv2.GaussianBlur(hot,(0,0),42)*.42)*bl)
    if m=='mid': w=np.clip((np.minimum(g[...,2:3],g[...,1:2]*1.7)-g[...,:1])*1.8,0,1)*k; g=np.concatenate([g[...,:1]*(1-.50*w),g[...,1:2]*(1+.03*w),g[...,2:3]],2)   # gold stays gold where the film stock would turn it to salmon
    if m=='mem': g=1-(1-g)*(1-up(cv2.GaussianBlur(s,(0,0),8))*.22*k)
    g=np.clip(g*gn,0,1); g=g+li*(1-g)**3; g=np.power(np.clip(g,0,1),1/ga); l=g@C3(.30,.59,.11).reshape(3,1); sat=(g.max(2,keepdims=True)-g.min(2,keepdims=True)); g=np.clip(l+(g-l)*(1+(sa-1)*(1.35-sat)),0,1); g=g*g*(3-2*g)*co+g*(1-co)   # what is pale gets more colour than what is already loud
    return g*(1-vi*VG)
def base(f):
    s=f if os.path.exists(f'{D}/{f:05d}.jpg') else None; im=cv2.imread(f'{D}/{f:05d}.jpg'); _,L=json.load(open(f'{D}/{f:05d}.json')); t=f/FPS
    if im.shape[0]!=Y: im=cv2.resize(im,(X,Y),interpolation=cv2.INTER_AREA if im.shape[0]>Y else cv2.INTER_LANCZOS4)
    p=draw([q for q in L if q[0] not in NEW],t,f); g=im.astype(np.float32)/255; soft=p.soft.copy()
    if p.used: ps=cv2.resize(p.P,(QX,QY),interpolation=cv2.INTER_AREA).astype(np.float32)/255; soft+=cv2.GaussianBlur(ps,(0,0),3.2)*.9+cv2.GaussianBlur(ps,(0,0),13)*.8
    g=1-(1-np.clip(g,0,1))*np.exp(-up(soft)*1.05)
    if p.used: a=p.P.astype(np.float32)/255; g=np.maximum(g,a)*.75+(1-(1-g)*(1-a))*.25
    m=p.modes[-1] if p.modes else ('none',1.); g=look(g,*m)
    for k,c in p.flash: g=1-(1-g)*(1-k*C3(*c)); g=g*(1-max(0,k-.6)*2.5)+C3(*c)*max(0,k-.6)*2.5 if k>.6 else g
    return np.clip(more(g,L,t),0,1),p.fade
# dissolves: the last picture of a shot stays a moment under the first of the next
DIS=dict(c1=0,e1=.5,e4=.45,e5=.45,g1=.5,p0=.35,g4=.3,j3=.6,j2=.35,e8=.35,a4=.35,a6=.35,b2=.18,b3=.18,b4=.18,b5=.25,p1=.25,p2=.25,p3=.25,f8=.3,f9=.35)
CUT=[(int(math.ceil(a*FPS-1e-6)),a,DIS[n]) for a,n in PL['shots'] if DIS.get(n,0)>0]
@lru_cache(4)
def under(f): return base(f)[0]
def frame(f):
    t=f/FPS; g,fade=base(f)
    for c,a,d in CUT:
        if c<=f<a*FPS+d*FPS and os.path.exists(f'{D}/{c-1:05d}.jpg'): k=sm(a-.02,a+d,t); g=under(c-1)*(1-k)+g*k
    g=g*(1-fade); g+=GR[f%8]*(.35+.55*(1-g))*(1-fade); g=np.clip(card(np.clip(g,0,1),t),0,1)
    for i,(a,b,_,_) in enumerate(CAP):
        if a<=t<b: q=min(1,(t-a)/.1); z=.84+.16*q+.05*sin(q*pi); m=np.float32([[z,0,500*(1-z)+40],[0,z,120*(1-z)]]); o=cv2.warpAffine(ART[i],m,(X,240)); al=o[...,3:]/255; g[1460:1700]=g[1460:1700]*(1-al)+o[...,2::-1]/255*al
    return (g*255+.5).astype(np.uint8)
exec(_s[_s.index("if __name__=='__main__':"):])
