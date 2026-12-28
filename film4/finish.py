"""The pen: draws the 2D part of every effect over the rendered frames, the impact frames, grade, bloom, captions, cards -> mp4.
finish.py FRAMES OUT.mp4 AUDIO [start end]  |  finish.py FRAMES OUTDIR/ : graded stills of whatever frames exist"""
import cv2,numpy as np,json,sys,subprocess,os,re,math,random
from math import sin,cos,pi
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_); from script import LINES
W=os.environ['WORK']; FPS=60; X,Y=1080,1920; FP=D_+'/../film/Lilita.ttf'; Q=4; QX,QY=X//Q,Y//Q
T=json.load(open(W+'/timing.json')); PL=json.load(open(W+'/plan.json')); D,OUT,AU=(sys.argv[1:4]+['']*3)[:3]; N=int(T['end']*FPS); A,B=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (0,N)
cv2.setNumThreads(1); S={k:v[0] for k,v in T.items() if k!='end'}; TS=[a for a,_ in PL['shots']]+[T['end']]; INK={int(k):v for k,v in PL['ink'].items()}; CUT=S['@kick']+1.04; HOME=S['@home']
yy,xx=np.mgrid[0:Y,0:X].astype(np.float32); qy,qx=np.mgrid[0:QY,0:QX].astype(np.float32); qy=qy*Q+Q/2; qx=qx*Q+Q/2
VG=(np.clip((((xx-X/2)/X)**2+((yy-Y/2)/Y)**2)*1.7,0,1))[...,None]; GR=[(np.random.default_rng(i).standard_normal((Y,X,1))*.008).astype(np.float32) for i in range(8)]
bgr=lambda c,k=1.:tuple(float(np.clip(v*k,0,1)*255) for v in c[::-1]); up=lambda a:cv2.resize(a.astype(np.float32),(X,Y),interpolation=cv2.INTER_LINEAR); P16=lambda p:np.round(np.asarray(p,np.float64)*16).astype(np.int32)
def poly(im,p,c): cv2.fillPoly(im,[P16(p)],c,cv2.LINE_AA,4)
def stroke(im,p,w,c):   # a pen stroke that swells and thins: points, half widths
    p=np.asarray(p,float); d=np.gradient(p,axis=0); n=np.stack([-d[:,1],d[:,0]],1)/np.maximum(1e-6,np.hypot(*d.T))[:,None]; w=np.asarray(w,float)[:,None]; poly(im,np.concatenate([p+n*w,(p-n*w)[::-1]]),c)
def jag(a,b,j,seed,n=9): r=np.random.default_rng(seed%2**31); a,b=np.array(a,float),np.array(b,float); s=np.linspace(0,1,n); d=b-a; m=np.array([-d[1],d[0]]); o=r.uniform(-1,1,n)*np.sin(np.pi*s)*j; return a+s[:,None]*d+o[:,None]*m
def star(c,r0,r1,n,seed,sq=1.): r=np.random.default_rng(seed%2**31); a=np.sort(r.uniform(0,2*pi,n)); k=np.empty((2*n,2)); b=(a+np.roll(a,-1)+np.where(np.arange(n)==n-1,2*pi,0))/2; R1=r1*(.35+.65*r.random(n)**1.6); R0=r0*(.8+.4*r.random(n)); k[0::2]=np.stack([c[0]+np.cos(a)*R1,c[1]+np.sin(a)*R1*sq],1); k[1::2]=np.stack([c[0]+np.cos(b)*R0,c[1]+np.sin(b)*R0*sq],1); return k
def focus(im,c,col,n,seed,inner,k=1.,wd=.012):   # wedges that point at the blow
    r=np.random.default_rng(seed%2**31); R=2600
    for a,w,i in zip(r.uniform(0,2*pi,n),r.random(n)**2.2*wd+.0012,r.uniform(.75,1.5,n)*inner): poly(im,[(c[0]+cos(a)*i,c[1]+sin(a)*i*1.15),(c[0]+cos(a+w)*R,c[1]+sin(a+w)*R),(c[0]+cos(a-w)*R,c[1]+sin(a-w)*R)],col)
def bits(im,al,t,n,col,k,kind):   # what the wind carries past the lens
    for i in range(int(n*min(1.6,k))):
        r=random.Random(i*7+3); d=r.random(); sp=(.16+.30*d)*(1.3 if kind=='leaf' else .55)*(1+.5*max(0,k-1)); ph=(r.random()+t*sp)%1.0; z=(8+22*d**2)*(1 if kind!='ember' else .28); w=t*(1.5+2*r.random())+i
        if kind=='ember': x=((r.random()+.10*sin(t*.9+i))%1)*X; y=(1.06-ph*1.12)*Y; a=.5+.5*sin(t*7+i*2.1); cv2.circle(im,(int(x*16),int(y*16)),int((z*.55+1.2)*16),bgr(col,.55+.45*a),-1,cv2.LINE_AA,4); continue
        x=(-.12+1.24*ph)*X; y=((r.random()*1.1-.05)+.10*sin(w*.7)+(.16 if kind=='leaf' else .30)*ph)*Y; a=w*.9; f=abs(sin(w*1.3))*.8+.2; s=np.linspace(0,pi,7); p=np.concatenate([np.stack([np.cos(s)*z,np.sin(s)*z*.42*f],1),np.stack([-np.cos(s[1:-1])*z,-np.sin(s[1:-1])*z*.42*f],1)]); c_,s_=cos(a),sin(a); p=p@np.array([[c_,s_],[-s_,c_]])+(x,y); v=.62+.38*r.random(); poly(im,p,bgr(col,v)); poly(al,p,.92*255)
class Pen:
    def __init__(s): s.P=np.zeros((Y,X,3),np.uint8); s.used=False; s.soft=np.zeros((QY,QX,3),np.float32); s.dx=np.zeros((QY,QX),np.float32); s.dy=s.dx.copy(); s.bend=False; s.dark=None; s.over=None; s.al=None; s.rad=[]; s.whip=None; s.fade=0; s.flash=[]; s.vig=0; s.modes=[]; s.hit=None
    def light(s,c,r,col,k,p=2.): d=np.hypot(qx-c[0],qy-c[1])/max(1.,r); s.soft+=(np.clip(1-d,0,1)**p*k)[...,None]*np.array(col[::-1],np.float32)
def draw(L,t,f):
    p=Pen()
    for kind,pt,u,a in L:
        k=a.get('k',1.); col=a.get('col',(1,1,1)); c=pt[0] if pt else (X/2,Y/2); r=a.get('r',1.)*u
        if kind!='grade' and k<=.004: continue
        if kind=='glow': p.light(c,r,col,k*.62,2.4)
        elif kind=='flare':
            r=min(r,2600); p.light(c,r*.95,col,.75*k,2.6); p.light(c,r*.30,(1,1,1),.9*k,2); w=max(1.2,r*.030); p.used=True
            for ang,l,m in((0,1.25,1),(pi/2,.62,.8),(.62,.40,.6),(-.62,.40,.6)): d=np.array([cos(ang),sin(ang)]); s=np.linspace(-1,1,13); stroke(p.P,np.array(c)+s[:,None]*d*r*l,(1-np.abs(s))**1.5*w*m,bgr(tuple(.45+.55*v for v in col),min(1,k*1.05)))
        elif kind=='burst':
            p.used=True; c_=tuple(col); poly(p.P,star(c,r*.52,r*1.75,17,a['seed']*31+5),bgr(c_,min(1,.95*k))); poly(p.P,star(c,r*.38,r*1.25,13,a['seed']*17+2),bgr(tuple(.35+.65*v for v in c_))); poly(p.P,star(c,r*.30,r*.92,11,a['seed']*13+1),bgr(a.get('core',(1,1,1)))); p.light(c,r*2.6,col,.7*k,2)
        elif kind=='sparks':
            g=np.random.default_rng(a['seed']%2**31); q=a['q']; n=a['n']; p.used=True; an=g.uniform(0,2*pi,n); v=.25+.95*g.random(n)**1.4; e=1-(1-q)**3; e0=1-(1-max(0,q-.13))**3
            for i in range(n):
                d=np.array([cos(an[i]),sin(an[i])]); R=r*v[i]; g_=np.array([0,R*.35*q*q]); x0=np.array(c)+d*R*e0+g_*.7; x1=np.array(c)+d*R*e+g_; w=(1-q)*(.018+.030*g.random())*r*.55+.6; s=np.linspace(0,1,6); stroke(p.P,x0+(x1-x0)*s[:,None],w*s**.8*(1-s**9),bgr(tuple(.35*(1-q)+(.65+.35*q)*v_ for v_ in col) if i%3 else (1,1,1),1-q*.5))
        elif kind=='bolt':
            b=pt[1]; p.used=True; w=max(1.3,a['w']*u); s=np.linspace(0,1,12); J=jag(c,b,a.get('j',.18),a['seed'],12); stroke(p.P,J,w*(.4+1.2*np.sin(np.pi*s)),bgr(col)); stroke(p.P,J,w*.42*(.4+1.2*np.sin(np.pi*s)),(255,255,255)); g=np.random.default_rng(a['seed']%2**31)
            for _ in range(2): i=g.integers(3,9); d=J[min(11,i+2)]-J[i]; an=g.uniform(-.9,.9); d=np.array([cos(an)*d[0]-sin(an)*d[1],sin(an)*d[0]+cos(an)*d[1]])*g.uniform(1,2); stroke(p.P,jag(J[i],J[i]+d,.25,int(g.integers(9999)),6),w*.55*np.linspace(1,.1,6),bgr(tuple(.3+.7*v for v in col)))
            m=(np.array(c)+b)/2; p.light(m,max(60,np.hypot(*(np.array(b)-c))*.7),col,.20,2)
        elif kind=='slit':
            b=np.array(pt[1]); s=np.linspace(0,1,15); w=a['w']*u*.5*np.sin(np.pi*s)**.7; L_=np.array(c)+s[:,None]*(b-c); p.used=True; stroke(p.P,L_,w,bgr(col)); stroke(p.P,L_,w*.55,(255,255,255)); p.light((np.array(c)+b)/2,np.hypot(*(b-c))*.9,col,.8*k,2)
        elif kind=='trail':
            b=np.array(pt[1]); s=np.linspace(0,1,10); p.used=True; w=a['w']*u*.5; stroke(p.P,b+s[:,None]*(np.array(c)-b),w*s**1.3+.4,bgr(col,.9)); stroke(p.P,b+s[:,None]*(np.array(c)-b),w*.4*s**1.6+.2,(255,255,255))
        elif kind=='warp':
            K=a['kind']; dx,dy=qx-c[0],qy-c[1]; R=np.hypot(dx,dy)+1; r=min(max(r,1),3200)
            if K=='ring': w=np.exp(-((R-r)/(r*.13+24))**2)*46*min(1.4,k); p.dx-=dx/R*w; p.dy-=dy/R*w
            elif K=='pinch': w=np.clip(1-R/r,0,1)**1.4*.42*k; p.dx+=dx*w; p.dy+=dy*w
            elif K=='heat': w=np.clip(1.25-R/r,0,1)*9*k; p.dx+=np.sin(qy/27+t*9)*np.sin(qy/80-t*5+qx/140)*w; p.dy+=np.sin(qx/36-t*8)*w*.6
            else: q=np.clip(1-R/r,0,1)**2*1.5*k; cs,sn=np.cos(q),np.sin(q); p.dx+=dx*cs-dy*sn-dx; p.dy+=dx*sn+dy*cs-dy
            p.bend=True
        elif kind=='blur': p.rad.append((c,k))
        elif kind=='whip': p.whip=(a.get('dx',0)*k,a.get('dy',0)*k)
        elif kind=='rays':
            an=np.arctan2(qy-c[1],qx-c[0]); g=np.random.default_rng(5); v=sum(m*np.sin(an*n+ph+t*sp) for m,n,ph,sp in zip((.5,.35,.3,.22),(7,13,23,41),g.uniform(0,6,4),(.10,-.14,.2,-.25))); R=np.hypot(qx-c[0],qy-c[1])/1500; p.soft+=(np.clip(v*.6+.25,0,1)*np.exp(-R*1.25)*.62*k)[...,None]*np.array(col[::-1],np.float32)
        elif kind=='lines': p.used=True; focus(p.P,c,bgr(col,min(1,.35+.65*k)),int(26+46*min(1.2,k)),(f//2)*7+1,560-120*min(1.2,k),k,.010)
        elif kind=='speed':
            g=np.random.default_rng((f//2)*11+3); p.used=True; an=a.get('ang',0); d=np.array([cos(an),sin(an)]); m=np.array([-d[1],d[0]])
            for _ in range(int(34*k)): o=g.choice((-1,1))*(240+720*g.random()**.7); x=g.uniform(-700,700); l=g.uniform(200,620); s=np.linspace(-1,1,9); stroke(p.P,np.array([X/2,Y/2])+m*o+d*x+s[:,None]*d*l,(1-np.abs(s))**.8*g.uniform(1,4.5),bgr(col,.75))
        elif kind=='flash': p.flash.append((min(1,k),col))
        elif kind=='fade': p.fade=max(p.fade,k)
        elif kind=='vignette': p.vig=k
        elif kind=='grade': p.modes.append((a['mode'],k))
        elif kind=='hit': p.hit=c
        elif kind in('leaves','petals','embers','steam'):
            if kind=='embers': p.used=True; bits(p.P,None,t,a['n'],col,k,'ember')
            elif kind=='steam':
                for i in range(9): q=((i/9)+t*.28)%1; p.light((c[0]+u*(.22*sin(i*2.4)+.30*q*sin(t*1.2+i)),c[1]-u*1.7*q),u*(.20+.45*q),(1,.95,.88),.16*k*sin(pi*q),1.6)
            else:
                if p.over is None: p.over=np.zeros((Y,X,3),np.uint8); p.al=np.zeros((Y,X),np.uint8)
                bits(p.over,p.al,t,a['n'],col,k,'leaf' if kind=='leaves' else 'petal')
        elif kind=='crack':
            n=a['arms']; m=len(pt)//n; p.dark=np.zeros((Y,X),np.uint8) if p.dark is None else p.dark; w=a['w']*u*.5
            for i in range(n):
                q=np.array(pt[i*m:(i+1)*m]); s=np.linspace(0,1,14); l=np.stack([np.interp(s*(m-1),np.arange(m),q[:,j]) for j in(0,1)],1); g=np.random.default_rng(i*7+1); L_=np.hypot(*(l[-1]-l[0])); l[1:]+=g.uniform(-1,1,(13,2))*L_*.030*np.array([1,.45]); stroke(p.dark,l,w*np.linspace(1,.05,14)+.4,int(235*min(1,k)))
                for j in(4,8): e=l[j]+(l[j+2]-l[j])*2.2+g.uniform(-.14,.14,2)*L_*np.array([1,.5]); stroke(p.dark,jag(l[j],e,.12,i*31+j,7),w*.5*np.linspace(1,.05,7)+.3,int(215*min(1,k)))
        elif kind=='crackring':
            g=np.random.default_rng(a.get('seed',0)+4); p.used=True
            for _ in range(int(3+5*min(1,k))): an=g.uniform(0,2*pi); o=np.array(c)+g.uniform(-.3,.3,2)*r; e=o+np.array([cos(an),sin(an)])*r*g.uniform(.5,1.1)*min(1,k*1.2); stroke(p.P,jag(o,e,.16,int(g.integers(9999)),8),np.linspace(1,.15,8)*max(1.,r*.018),bgr(col))
        elif kind=='screencrack':
            p.used=True; g=np.random.default_rng(8); o=np.array([X*.46,Y*.44])
            for i in range(13):
                an=i*2*pi/13+g.uniform(-.2,.2); e=o+np.array([cos(an),sin(an)])*2100*min(1,k*1.15)**1.4; J=jag(o,e,.05,i+50,14); stroke(p.P,J,np.linspace(4,1,14),bgr(col,.9)); [stroke(p.P,jag(J[j],J[j]+g.uniform(-1,1,2)*260*k,.1,i*9+j,6),np.linspace(2.2,.4,6),bgr(col,.7)) for j in(2,4,6,8)]
        elif kind=='ripple': p.used=True; cv2.ellipse(p.P,(int(c[0]),int(c[1])),(int(r),max(1,int(r*.27))),0,0,360,bgr((1,.85,.6),.55*k),3,cv2.LINE_AA)
    return p
# ---- impact frames: three drawings, each its own page
PAL=dict(fire=((1,.97,.90),(.06,.01,.02),(1,.30,.06),(1,.78,.16)),clash=((.97,.98,1),(.02,.02,.05),(.95,.10,.12),(1,.86,.70)),white=((1,1,1),(.02,.03,.07),(.45,.72,1),(.86,.95,1)),gold=((1,.98,.90),(.07,.03,.01),(1,.66,.12),(1,.92,.55)),blue=((.95,.98,1),(.01,.02,.08),(.12,.42,1),(.60,.88,1)),purple=((.99,.95,1),(.04,.01,.09),(.62,.16,1),(1,.72,.98)),black=((1,1,1),(0,0,0),(1,.12,.16),(1,.80,.35)))
def splat(im,c,col,seed,R):
    g=np.random.default_rng(seed)
    for _ in range(46): a=g.uniform(0,2*pi); d=R*(.55+1.3*g.random()**1.5); s=(3+34*g.random()**4); e=np.array(c)+np.array([cos(a),sin(a)])*d; stroke(im,e+np.linspace(-1,1,7)[:,None]*np.array([cos(a),sin(a)])*s*g.uniform(1,4),np.sqrt(np.clip(1-np.linspace(-1,1,7)**2,0,1))*s*.5+.3,col)
def shockring(im,c,R,w,col,seed):   # one turn of a dry brush
    g=np.random.default_rng(seed); a=np.linspace(0,2*pi*.93,90)+g.uniform(0,6); n=np.convolve(g.standard_normal(98),np.ones(9)/9,'valid'); 
    for q in range(4): stroke(im,np.stack([c[0]+np.cos(a)*(R+q*w*.62),c[1]+np.sin(a)*(R+q*w*.62)*.86],1),np.maximum(0,w*(.5-.09*q)*(1+n*1.4-.35*q*g.random())*np.sin(np.linspace(.06,pi-.02,90))**.35),col)
def impact(im0,ink,style,j,c,f):
    bg,fg,ac,hi=[np.array(v[::-1],np.float32) for v in PAL[style]]; al=ink[...,3].astype(np.float32)/255; n=ink[...,:3].astype(np.float32)/255*2-1; d=np.stack([c[0]-xx,yy-c[1]],-1); d/=np.maximum(1,np.linalg.norm(d,axis=-1,keepdims=True)); lit=n[...,2]*d[...,0]+n[...,1]*d[...,1]   # lit by the blow itself
    e=np.zeros((Y,X),np.float32)
    for q in range(3): e=np.maximum(e,np.abs(cv2.Sobel(cv2.GaussianBlur(ink[...,q].astype(np.float32)/255,(0,0),1.2),cv2.CV_32F,1,0,ksize=3))+np.abs(cv2.Sobel(cv2.GaussianBlur(ink[...,q].astype(np.float32)/255,(0,0),1.2),cv2.CV_32F,0,1,ksize=3)))
    e=np.clip(cv2.dilate(e,np.ones((3,3)))*1.7-.35,0,1)*(al>.3); rim=np.clip(cv2.dilate(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))-al,0,1); s1=np.clip((lit-.25)*7,0,1)*al; s2=np.clip((lit-.62)*8,0,1)*al; dot=(np.sin((xx+yy)*.42)*np.sin((xx-yy)*.42)>.62-1.1*np.clip(lit+.35,0,1)).astype(np.float32)*al
    A3=lambda m:m[...,None]; mix=lambda a,b,m:a*(1-A3(m))+b*A3(m); full=lambda v:np.broadcast_to(v,(Y,X,3)).astype(np.float32).copy(); U=lambda v:tuple(float(q)*255 for q in v); cc=(float(np.clip(c[0],-200,X+200)),float(np.clip(c[1],-200,Y+200)))
    if style=='black' and j==0: back,sh,l1,l2,line=fg,fg,fg,bg,bg   # nothing but an outline
    elif (j==0)!=(style in('clash','blue')): back,sh,l1,l2,line=bg,fg,fg,ac,fg
    elif j==1: back,sh,l1,l2,line=fg,bg*0+ac,hi,bg,fg
    else: back,sh,l1,l2,line=(ac,fg,fg,bg,bg) if j==2 else (fg,bg,bg,hi,fg)
    L=(full(back)*255).astype(np.uint8); con=fg if back.mean()>.5 else bg; seed=int(f)*13+j
    if not(style=='black' and j==0): focus(L,cc,U(con),(70,120,90)[j],seed,(430,330,520)[j],1,(.020,.014,.030)[j])
    else: focus(L,cc,U(ac),26,seed,300,1,.006)
    if j!=0 or style!='black': poly(L,star(cc,(250,330,430)[j],(760,980,1250)[j],(15,21,25)[j],seed+3),U(ac if j<2 else hi)); poly(L,star(cc,(170,220,300)[j],(470,640,800)[j],(13,17,19)[j],seed+4),U(bg if back.mean()<.5 or j==1 else fg*0+bg))
    shockring(L,cc,(330,560,820)[j],(46,60,70)[j],U(con if j!=1 else hi),seed+5); splat(L,cc,U(con),seed+6,(420,620,800)[j]); g=L.astype(np.float32)/255
    g=mix(g,back,rim*(0 if style=='black' and j==0 else 1)); g=mix(g,sh,al); g=mix(g,l1,s1*(.0 if (l1==sh).all() else 1)); g=mix(g,ac if j==0 else l1,dot*(.0 if j==1 or style=='black' else .85)*(1-s2)); g=mix(g,l2,s2); g=mix(g,line,e*(1 if not (line==sh).all() else 0)); 
    if (line==sh).all(): g=mix(g,back,e*.9)
    O=np.zeros((Y,X,3),np.uint8); M_=np.zeros((Y,X),np.uint8); st=star(cc,(70,110,150)[j],(230,420,620)[j],(9,11,13)[j],seed+9); poly(O,st,U(hi)); poly(M_,st,255); st=star(cc,(44,74,100)[j],(150,270,400)[j],(9,11,13)[j],seed+9); poly(O,st,U(bg)); m=M_.astype(np.float32)/255; g=mix(g,O.astype(np.float32)/255,m)   # the white heart of it, over the bodies
    g+=cv2.resize(np.random.default_rng(seed).standard_normal((Y//2,X//2)).astype(np.float32),(X,Y))[...,None]*.025; return np.clip(g,0,1)
# ---- captions
CAP=[]; WHO=dict(ann=(255,206,70),war=(255,110,64),dest=(203,128,255),time=(96,190,255),judge=(255,206,70),champ=(255,150,70),father=(255,226,150))
for id,who,tx,_,_ in LINES:
    if id in('kl','gl','gl2','wr'): continue
    w=tx.replace('...','').split(); ch=[]
    while w: n=2 if len(w)>1 and len(w[0]+w[1])<12 and len(w)!=3 else 1; ch.append(' '.join(w[:n])); w=w[n:]
    a,b=T[id]; b+=.06; q=[len(c)+1.5 for c in ch]; t=a
    for c,l_ in zip(ch,q): CAP.append((t,t+(b-a)*l_/sum(q),c,who)); t+=(b-a)*l_/sum(q)
KEY_={**dict.fromkeys(('someone','important','special','arena','gods','tournament','champion','strength','home','father','mother','son','turn','law','heavens','power','everything'),(255,214,64)),**dict.fromkeys(('late','weaker','pathetic','impossible','enough','war','defeat','erase','betrayed','die','destroyed','fell','feared','back'),(255,92,70)),**dict.fromkeys(('not','finished','chosen','rise','ends','mine','won'),(255,238,90))}
def art(tx,i,who):
    f=ImageFont.truetype(FP,118); W_=f.getlength(tx)
    if W_>880: f=ImageFont.truetype(FP,int(118*880/W_)); W_=f.getlength(tx)
    im=Image.new('RGBA',(1000,240)); d=ImageDraw.Draw(im); d.text((500,128),tx,font=f,anchor='mm',fill=(10,8,20),stroke_width=17,stroke_fill=(10,8,20)); x=500-W_/2
    for w in tx.split(): d.text((x,118),w,font=f,anchor='lm',fill=WHO.get(who) or KEY_.get(re.sub("[^a-z]",'',w.lower()),(255,255,255)),stroke_width=1); x+=f.getlength(w+' ')
    return np.asarray(im.rotate((-2.0,1.4,0)[i%3],resample=3)).astype(np.float32)
ART=[art(c[2],i,c[3]) for i,c in enumerate(CAP)]
# ---- cards
def words(lines,size,font,gap,y0,wght=None):
    im=Image.new('L',(X,Y)); d=ImageDraw.Draw(im); y=y0
    for l,s in zip(lines,size): f=ImageFont.truetype(D_+'/'+font,s); wght and f.set_variation_by_axes([wght]); q=1000/max(1000,f.getlength(l)); q<1 and (f:=ImageFont.truetype(D_+'/'+font,int(s*q))) and wght and f.set_variation_by_axes([wght]); d.text((X/2,y),l,font=f,anchor='mm',fill=255); y+=s*gap
    return np.asarray(im).astype(np.float32)/255
TI=words(['THE BOY WHO','CHALLENGED','THE GODS'],[92,142,176],'CinzelDecorative-Black.ttf',1.12,800); E1=words(['They chose a human','for their','entertainment.'],[78,78,92],'Cinzel.ttf',1.35,850,500); E2=words(['Instead, they awakened','the son of','their creator.'],[74,78,100],'Cinzel.ttf',1.35,850,600)
def goldtx(M_,t,k,sweep):   # letters cast in gold: bevel, sweep of light, glow
    b=cv2.GaussianBlur(M_,(0,0),3.5); gy=cv2.Sobel(b,cv2.CV_32F,0,1,ksize=3)*.9; gx=cv2.Sobel(b,cv2.CV_32F,1,0,ksize=3)*.5; v=.62+.38*np.cos((yy-900)/120)+.9*(gy+gx); s=np.exp(-((xx+yy*.35-sweep)/90)**2); c=np.stack([.18+.42*v+.6*s,.50+.38*v+.4*s,.78+.30*v+.3*s],-1)*M_[...,None]; g=cv2.GaussianBlur(cv2.resize(M_,(QX,QY)),(0,0),9)+.6*cv2.GaussianBlur(cv2.resize(M_,(QX,QY)),(0,0),30); return (np.clip(c,0,1.1)+up(g)[...,None]*np.array([.06,.30,.62],np.float32)*.8)*k
CREST=cv2.imread(W+'/signs/crest.png',cv2.IMREAD_UNCHANGED); CREST=cv2.resize(CREST if CREST.ndim==2 else CREST[...,-1] if CREST.shape[2]==4 else CREST[...,:3].max(2),(1000,1000)).astype(np.float32)/255
sm=lambda a,b,t:(lambda q:q*q*(3-2*q))(min(1,max(0,(t-a)/(b-a))))
def card(t,f):
    g=np.zeros((Y,X,3),np.float32); a,b=T['@title']; P=np.zeros((Y,X,3),np.uint8)
    if a<=t<b:
        k=sm(a+.15,a+1.1,t)*(1-sm(b-.6,b-.05,t)); m=cv2.getRotationMatrix2D((500,500),(t-a)*5,.96+.03*(t-a)); m[:,2]+=(40,480); g+=(cv2.warpAffine(CREST,m,(X,Y))*.16*k)[...,None]*np.array([.16,.52,1.],np.float32); z=1.05-.05*sm(a,b,t); M_=cv2.warpAffine(TI,np.float32([[z,0,X/2*(1-z)],[0,z,960*(1-z)]]),(X,Y)); g+=goldtx(M_,t,k,-300+(t-a-.9)*1300); bits(P,None,t,34,(1,.72,.30),1,'ember'); g+=P.astype(np.float32)/255*k*.8
    for i,(e,M_) in enumerate((('@end1',E1),('@end2',E2))):
        a,b=T[e]
        if a<=t<b: k=sm(a+.1,a+.9,t)*(1-sm(b-.7,b-.1,t)); g+=(goldtx(M_,t,k,-400+(t-a-.8)*1100) if i else (M_[...,None]*np.array([.88,.90,.92],np.float32)+up(cv2.GaussianBlur(cv2.resize(M_,(QX,QY)),(0,0),8))[...,None]*.12)*k)
    return (np.clip(g+GR[f%8]*.6,0,1)*255+.5).astype(np.uint8)
HOLD=[a for a,_ in PL['hits'].items()]; HOLD=[t for t in PL['hits'].values()]
def src(t):   # a blow hangs in the air for five frames, then time catches up
    for a in HOLD:
        if a+.05<=t<a+.26 and not any(a<s<a+.27 for s in TS): return a+.05+(0 if t<a+.13 else (t-a-.13)*.21/.13)
    return t
def frame(f):
    t=f/FPS
    if CUT<=t<HOME: return card(t,f)
    s=int(round(src(t)*FPS)); s=s if os.path.exists(f'{D}/{s:05d}.jpg') else f; im=cv2.imread(f'{D}/{s:05d}.jpg'); shot,L=json.load(open(f'{D}/{s:05d}.json')); im=cv2.resize(im,(X,Y),interpolation=cv2.INTER_AREA if im.shape[0]>Y else cv2.INTER_LANCZOS4) if im.shape[0]!=Y else im; p=draw(L,t,f)
    if f in INK and os.path.exists(f'{D}/{f:05d}.png'):
        st,j=INK[f]; ink=cv2.imread(f'{D}/{f:05d}.png',cv2.IMREAD_UNCHANGED); ink=cv2.resize(ink,(X,Y),interpolation=cv2.INTER_AREA if ink.shape[0]>Y else cv2.INTER_CUBIC) if ink.shape[0]!=Y else ink; return (impact(im,ink,st,j,p.hit or (X/2,Y*.42),f)*255+.5).astype(np.uint8)
    if p.bend: im=cv2.remap(im,xx+up(p.dx),yy+up(p.dy),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    g=im.astype(np.float32)/255
    if p.dark is not None: d=p.dark.astype(np.float32)[...,None]/255; g=g*(1-d*.88)+np.roll(d,-3,0)*(1-d)*.10
    if p.over is not None: a=cv2.GaussianBlur(p.al,(0,0),1.1).astype(np.float32)[...,None]/255; lum=float(np.clip(g.mean()*2.4,.35,1.1)); g=g*(1-a)+cv2.GaussianBlur(p.over,(0,0),1.1).astype(np.float32)/255*lum*a
    k=sum(q for _,q in p.rad)
    if k>.02:
        (cx,cy),k=p.rad[-1][0],min(.8,k)*.13; o=g.copy(); [cv2.accumulate(cv2.warpAffine(g,np.float32([[1+k*i/6,0,-cx*k*i/6],[0,1+k*i/6,-cy*k*i/6]]),(X,Y),borderMode=cv2.BORDER_REFLECT),o) for i in range(1,6)]; g=o/6
    if p.whip and max(map(abs,p.whip))>25: g=cv2.blur(g,(1+int(abs(p.whip[0])*.22),1+int(abs(p.whip[1])*.22)))
    q=cv2.resize(g,(QX,QY),interpolation=cv2.INTER_AREA); mx=q.max(2,keepdims=True); mn=q.min(2,keepdims=True); hot=q*np.clip((mx-.80)/.20,0,1)*np.clip((mx-mn)*2.2+.22,0,1)+q*np.clip((mx-mn-.45)*1.5,0,1)*.28; soft=p.soft.copy()
    if p.used: ps=cv2.resize(p.P,(QX,QY),interpolation=cv2.INTER_AREA).astype(np.float32)/255; soft+=cv2.GaussianBlur(ps,(0,0),3.2)*.9+cv2.GaussianBlur(ps,(0,0),13)*.8
    bl=cv2.GaussianBlur(hot,(0,0),4)*.34+cv2.GaussianBlur(hot,(0,0),19)*.40+soft; g=1-(1-np.clip(g,0,1))*np.exp(-up(bl)*1.15)
    if p.used: a=p.P.astype(np.float32)/255; g=np.maximum(g,a)*.75+(1-(1-g)*(1-a))*.25
    # grade: a little more colour, a soft curve, shadows never dead black except where the story is
    M_=dict(p.modes); l=g.mean(2,keepdims=True); g=np.clip(l+(g-l)*1.14,0,1); c=.42+.18*M_.get('hall',0)+.2*M_.get('law',0); g=g*g*(3-2*g)*c+g*(1-c)
    if 'time' in M_: w=M_['time']; l=g.mean(2,keepdims=True); g=g*(1-.72*w)+(l*np.array([1.16,.98,.80],np.float32)+np.array([.030,.012,0],np.float32))*.72*w
    if 'violet' in M_: w=M_['violet']; g=g*(1+np.array([.16,-.12,.05],np.float32)*w)
    if 'law' in M_: w=M_['law']; l=g.mean(2,keepdims=True); warm=np.clip((g[...,2:3]-g[...,0:1])*2.6-.15,0,1); g=g*(1-w*.78*(1-warm))+l*np.array([1.03,1.,.98],np.float32)*w*.78*(1-warm)
    if 'dream' in M_: w=M_['dream']; g=1-(1-g)*(1-up(cv2.GaussianBlur(cv2.resize(g,(QX,QY)),(0,0),7))*.34*w); g=g*(1-.5*w*VG)+np.array([.70,.90,1],np.float32)*.5*w*VG
    if 'void' in M_ : g=g*np.array([.97,.99,1.02],np.float32)
    g*=1-(.24+.9*p.vig)*VG
    for k,c in p.flash: g=g+(np.array(c[::-1],np.float32)-g)*k if k>.98 else 1-(1-g)*(1-k*np.array(c[::-1],np.float32)); g=g*(1-max(0,k-.6)*2.5)+np.array(c[::-1],np.float32)*max(0,k-.6)*2.5 if k>.6 else g
    g=g*(1-p.fade); g+=GR[f%8]*(.35+.65*(1-g))*(1-p.fade); g=np.clip(g,0,1)
    for i,(a,b,_,_) in enumerate(CAP):
        if a<=t<b: q=min(1,(t-a)/.1); z=.80+.20*q+.08*sin(q*pi); m=np.float32([[z,0,500*(1-z)+40],[0,z,120*(1-z)]]); o=cv2.warpAffine(ART[i],m,(X,240)); al=o[...,3:]/255; g[1440:1680]=g[1440:1680]*(1-al)+o[...,2::-1]/255*al
    return (g*255+.5).astype(np.uint8)
if __name__=='__main__':
    if OUT.endswith('/'):
        os.makedirs(OUT,exist_ok=True); fs=[int(x[:5]) for x in sorted(os.listdir(D)) if re.fullmatch(r'\d{5}\.jpg',x) and not os.path.exists(OUT+x)]; fs=fs[A:B] if len(sys.argv)>5 else fs
        with ThreadPoolExecutor(2) as ex: list(ex.map(lambda f:cv2.imwrite(f'{OUT}{f:05d}.jpg',frame(f)),fs)); sys.exit()
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{X}x{Y}','-r',str(FPS),'-i','-',*(['-ss',str(A/FPS),'-i',AU,'-map','0:v','-map','1:a','-c:a','aac','-b:a','192k','-shortest'] if AU not in('','-') else []),'-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with ThreadPoolExecutor(4) as ex:
        for i in range(A,B,16):
            for im in ex.map(frame,range(i,min(B,i+16))): enc.stdin.write(im.tobytes())
    enc.stdin.close(); sys.exit(enc.wait())
