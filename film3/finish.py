"""Grade, bloom, impact frames, speed lines, air that bends, captions -> mp4. usage: finish.py FRAMES OUT.mp4 AUDIO [start end], or OUT ending in / for graded stills"""
import cv2,numpy as np,json,sys,subprocess,os,re
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_); import voice
W=os.environ['WORK']; FPS=int(os.environ.get('FPS',60)); X,Y=1080,1920; FP=D_+'/../film/Lilita.ttf'
T=json.load(open(W+'/timing.json')); D,OUT,AU=(sys.argv[1:4]+['']*3)[:3]; N=int(T['end']*FPS); A,B=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (0,N)
cv2.setNumThreads(1); CAP=[]; S={k:v[0] for k,v in T.items() if k!='end'}
LAND=S['landed']+.10; ROAR=LAND+1.55; GRAB=S['caught']-.16; HIT=S['blocked']-.10; CRACK=S['cracked']+.62; SHATTER=S['fell']+.34; BOOM=S['destroy']+.72; WHITE=S['exploded']+.06; STOPT=S['clock']+.10; PORT=S['king']-.15; LAST=S['again']+.52; BLACK=T['again'][1]+.10
for id,who,tx,*_ in voice.L:   # one or two words at a time, timed by letter count
    w=tx.replace('...','').split(); ch=[]
    while w: n=2 if len(w)>1 and len(w[0]+w[1])<12 and len(w)!=3 else 1; ch.append(' '.join(w[:n])); w=w[n:]
    a,b=T[id]; b+=.06; q=[len(c)+1.5 for c in ch]; t=a
    for c,l_ in zip(ch,q): CAP.append((t,t+(b-a)*l_/sum(q),c,who)); t+=(b-a)*l_/sum(q)
GO,RE,BL,PU,YE=(255,200,45),(255,75,55),(80,185,255),(196,120,255),(255,236,60)
KEY_={**dict.fromkeys(('gold','mayor','strongest','everyone','town'),GO),**dict.fromkeys(('red','flames','jake','laughed','powerless','punched','dies','kill','destroy','destroyed'),RE),**dict.fromkeys(('blue','sparks','baker'),BL),**dict.fromkeys(('shadow','king','mask','cracked','takes','scar'),PU),**dict.fromkeys(('me','mine','nothing','blocked','ran','light','white','aura','exploded','stopped','same','crying'),YE)}
def art(tx,i,v):
    f=ImageFont.truetype(FP,124); W_=f.getlength(tx)
    if W_>880: f=ImageFont.truetype(FP,int(124*880/W_)); W_=f.getlength(tx)
    im=Image.new('RGBA',(1000,240)); d=ImageDraw.Draw(im); d.text((500,128),tx,font=f,anchor='mm',fill=(12,8,26),stroke_width=18,stroke_fill=(12,8,26)); x=500-W_/2
    for w in tx.split(): d.text((x,118),w,font=f,anchor='lm',fill={voice.KING:PU,voice.JAKE:RE}.get(v) or KEY_.get(re.sub('[^a-z]','',w.lower()),(255,255,255)),stroke_width=1); x+=f.getlength(w+' ')
    return np.asarray(im.rotate((-2.2,1.6,0)[i%3],resample=3)).astype(np.float32)
ART=[art(c[2],i,c[3]) for i,c in enumerate(CAP)]
yy,xx=np.mgrid[0:Y,0:X].astype(np.float32); VG=(1-.26*np.clip((((xx-X/2)/X)**2+((yy-Y/2)/Y)**2)*1.7,0,1))[...,None]
GR=[(np.random.default_rng(i).standard_normal((Y,X,1))*.009).astype(np.float32) for i in range(8)]
# soft flashes: (time, strength, colour); a hold: the pose hangs in the air, then time catches up; ink: frames drawn like a manga page, two each
FLASH=[(S['jake']+.12,.22,(1,.55,.25)),(PORT,.45,(.8,.35,1)),(LAND,.55,(.85,.55,1)),(ROAR,.22,(1,.5,.8)),(HIT,.55,(1,.92,1)),(CRACK,.18,(1,1,1)),(SHATTER,.45,(1,1,1)),(BOOM,.55,(1,.50,.25)),(WHITE,.65,(1,1,1))]
HOLD=[(LAND,.050,.20),(GRAB,.067,.20),(HIT,.100,.30),(SHATTER,.050,.25)]
INK=[(LAND,('sil','red')),(GRAB,('sil',)),(HIT,('neg','sil')),(SHATTER,('sil',)),(BOOM,('red','neg')),(WHITE,('ink',))]
LINES=[(LAND,.30,.8),(ROAR,1.3,.42),(GRAB,.25,.7),(HIT,.35,.9),(BOOM,.4,.7),(WHITE,.4,.45),(S['punched']+.55,.5,.5)]; WHIP=[S['ran']-.15,S['punched']-.15]; RAD=[(LAND,.9),(ROAR,1.1),(HIT,.9),(SHATTER,.5),(BOOM,1.1),(WHITE,.9),(PORT,.6)]
def src(t):
    for a,h,c in HOLD:
        if a<=t<a+h: return a+.017
        if a+h<=t<a+c: return a+.017+(t-a-h)*(c-.017)/(c-h)
    return t
def curve(t,p): return np.interp(t,[a for a,_ in p],[b for _,b in p])
def radial(im,cx,cy,k,n=5): o=im.copy(); [cv2.accumulate(cv2.warpAffine(im,np.float32([[1+k*i/n,0,-cx*k*i/n],[0,1+k*i/n,-cy*k*i/n]]),(X,Y),borderMode=cv2.BORDER_REFLECT),o) for i in range(1,n)]; return o/n
def lines(cx,cy,f,k,n=260): r=np.random.default_rng(f//2).random(n+1)**3; r[-1]=r[0]; a=(np.arctan2(yy-cy,xx-cx)/6.28318+.5)*n; i=a.astype(int); q=1-abs(a-i-.5)*2; R=np.hypot(xx-cx,(yy-cy)*.8)/620; return np.clip((r[np.minimum(i,n)]*1.5-.42)*q*2.2,0,1)*np.clip(R-.62,0,1)*k
def frame(f):
    t=f/FPS
    if t>=BLACK: return np.zeros((Y,X,3),np.uint8)
    s=min(N-1,int(round(src(t)*FPS))) if any(a<=t<a+c for a,_,c in HOLD) else f; s=s if os.path.exists(f'{D}/{s:05d}.jpg') else f; im=cv2.imread(f'{D}/{s:05d}.jpg'); shot,(px,py,_)=json.load(open(f'{D}/{s:05d}.json')); cx,cy=np.clip(px,.1,.9)*X,np.clip(1-py,.2,.75)*Y
    if im.shape[0]!=Y: im=cv2.resize(im,(X,Y),interpolation=cv2.INTER_LANCZOS4)
    h=curve(t,[(PORT-.1,0),(PORT+.3,3.2),(S['ignored'],3.4),(S['ran'],2.6),(HIT,3.5),(SHATTER,2.5),(S['face'],0),(S['save'],0),(BOOM,5),(S['dies']+1,4),(S['kill'],0),(WHITE-1,0),(WHITE,4),(WHITE+1.6,0)])
    if h>.05: dx=np.sin(yy/33+t*7)*np.sin(yy/91-t*4.3+xx/170)*h; dy=np.sin(xx/41-t*6)*h*.6; im=cv2.remap(im,(xx+dx).astype(np.float32),(yy+dy).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)   # heat over the square
    for e,sp in((LAND,1500),(HIT,1500),(BOOM,1500),(WHITE,1700)):   # the ring of pressure bends what is behind it
        q=t-e
        if 0<q<.7: r=np.hypot(xx-cx,(yy-cy)*1.15)+1; w=np.exp(-((r-60-q*sp)/80)**2)*34*(1-q/.7); im=cv2.remap(im,(xx-(xx-cx)/r*w).astype(np.float32),(yy-(yy-cy)/r*w).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    g=im.astype(np.float32)/255
    k=sum(a*.11*np.exp(-(t-e)*6) for e,a in RAD if 0<=t-e<.7)
    if k>.004: g=radial(g,cx,cy,k).astype(np.float32)
    for e,a,c in FLASH:
        q=t-e
        if 0<=q<.6: g=g+(1-g)*a*np.exp(-q*8)*np.array(c[::-1],np.float32)
    sm=cv2.resize(g,(X//4,Y//4),interpolation=cv2.INTER_AREA); mx=sm.max(2,keepdims=True); mn=sm.min(2,keepdims=True); hot=sm*np.clip((mx-.78)/.22,0,1)*np.clip((mx-mn)*2.5+.15,0,1)+sm*np.clip((mx-mn-.42)*1.6,0,1)*.34
    st=curve(t,[(PORT,0),(PORT+.1,1),(S['face'],.5),(S['future'],.3),(WHITE-2,.6),(WHITE,1.3),(S['faded'],.5),(S['lit'],0)]); bl=cv2.GaussianBlur(hot,(0,0),4)*.36+cv2.GaussianBlur(hot,(0,0),20)*.40+(cv2.GaussianBlur(hot,(0,0),sigmaX=46,sigmaY=1.1)*.55*st if st>0 else 0); g=1-(1-np.clip(g,0,1))*(1-np.clip(cv2.resize(bl.astype(np.float32),(X,Y))*.75,0,1))
    # evening gold -> blood -> violet dusk -> clean dawn -> a dawn that is a little too cold
    dusk=curve(t,[(S['red'],0),(S['red']+.6,1),(WHITE-.05,1),(WHITE+.4,0)]); hall=S['chooses']-.15<t<S['takes']+(T['takes'][1]-S['takes'])*.52
    l=g.mean(2,keepdims=True); g=np.clip(l+(g-l)*(1.42-.34*dusk),0,1); g=g**(.92-.02*dusk-.10*hall); c=.62; g=g*g*(3-2*g)*c+g*(1-c); lo_=(1-l)**2; g=g+lo_*np.array([.030,.004,.014],np.float32)*(.5+.5*dusk); g=g*(1+np.array([-.05,.0,.045],np.float32)*(1-dusk)*(t<S['mirror'])+np.array([.05,.0,-.04],np.float32)*(t>S['mirror'])); g*=VG; g+=GR[f%8]*(.35+.65*(1-g))
    v=sum(a*(1-(t-e)/d) for e,d,a in LINES if 0<=t-e<d)
    if v>0: L=lines(cx,cy,f,v)[...,None]; g=g*(1-L)+L*np.array((1,.97,.99) if t<BOOM+.5 or t>WHITE else (1,1,1),np.float32)
    for e,_,_ in FLASH[2:]:
        q=t-e
        if 0<=q<.4: n=int(13*np.exp(-q*7)); g[...,2]=np.roll(g[...,2],n,1); g[...,0]=np.roll(g[...,0],-n,1)
    for e,ks in INK:   # two frames, then one of the second, on the hit
        i=int(round((t-e)*FPS)); 
        if 0<=i<1+len(ks):
            k=ks[i//2]; y=cv2.GaussianBlur(g.mean(2).astype(np.float32),(0,0),2); m=np.clip((y-cv2.GaussianBlur(cv2.resize(y,(X//8,Y//8)),(0,0),14).mean()*.9)*9+.5,0,1)[...,None]; ln=lines(cx,cy,f,1.4,180)[...,None]
            if k=='sil': g=np.clip(m*.92*(1-ln)+ln*.92*(1-m)+.03,0,1)*np.array([1,.97,.98],np.float32)
            elif k=='red': g=(1-m)*np.array([.05,.02,.05],np.float32)+m*np.array([.10,.10,.92],np.float32); g=g*(1-ln)+ln*np.array([.25,.85,1],np.float32)
            elif k=='neg': g=np.clip(1-g,0,1)*.9
            else: e_=np.clip(cv2.Laplacian(cv2.GaussianBlur(y,(0,0),2.2),cv2.CV_32F,ksize=5)*2.2,0,1)[...,None]; g=np.clip(.93-e_-ln*.9-(1-m)*.18,0,1)*np.ones(3,np.float32)
    for c in WHIP:
        q=abs(t-c)*30
        if q<3: g=cv2.blur(g.astype(np.float32),(int((3-q)*38)+1,1))
    g=np.clip(g,0,1)
    for i,(a,b,_,_) in enumerate(CAP):
        if a<=t<b:
            q=min(1,(t-a)/.1); z=.78+.22*q+.09*np.sin(q*np.pi); m=np.float32([[z,0,500*(1-z)+40],[0,z,120*(1-z)]]); o=cv2.warpAffine(ART[i],m,(X,240)); al=o[...,3:]/255; y0=1430; g[y0:y0+240]=g[y0:y0+240]*(1-al)+o[...,2::-1]/255*al
    return (g*255+.5).astype(np.uint8)
if __name__=='__main__':
    if OUT.endswith('/'):
        os.makedirs(OUT,exist_ok=True); fs=sorted(int(x[:5]) for x in os.listdir(D) if re.fullmatch(r'\d{5}\.jpg',x))
        with ThreadPoolExecutor(4) as ex: list(ex.map(lambda f:cv2.imwrite(f'{OUT}{f:05d}.jpg',frame(f)),fs)); sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{X}x{Y}','-r',str(FPS),'-i','-','-ss',str(A/FPS),'-i',AU,'-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with ThreadPoolExecutor(4) as ex:
        for i in range(A,B,16):
            for im in ex.map(frame,range(i,min(B,i+16))): p.stdin.write(im.tobytes())
    p.stdin.close(); sys.exit(p.wait())
