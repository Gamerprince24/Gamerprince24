"""Grade + bloom + aura heat-warp + captions -> final mp4. usage: finish.py FRAMES OUT.mp4 AUDIO [start end]"""
import cv2,numpy as np,json,sys,subprocess,os,re
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); W=os.environ['WORK']; FPS=int(os.environ.get('FPS',60)); X,Y=1080,1920
T=json.load(open(W+'/timing.json')); src=open(os.path.dirname(os.path.abspath(__file__))+'/voice.py').read()
LN=dict(re.findall(r"^\('(\w+)',\w,[\d.]+,[\d.]+,\"(.*?)\"\)",src,re.M)); D,OUT,AU=sys.argv[1:4]; N=int(T['end']*FPS); A,B=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (0,N)
cv2.setNumThreads(1); FONT=ImageFont.truetype(os.environ['FONT'],116)
CAP=[]   # two-word caption chunks, timed by letter count
for k,tx in LN.items():
    w=tx.split(); ch=[]; 
    while w:
        n=2 if len(w)>1 and len(w[0]+w[1])<13 and len(w)!=3 or len(w)==2 and len(w[0]+w[1])<14 else 1; ch.append(' '.join(w[:n])); w=w[n:]
    a,b=T[k]; L=[len(c)+1.5 for c in ch]; s=sum(L); t=a
    for c,l in zip(ch,L): CAP.append((t,t+(b-a)*l/s,c)); t+=(b-a)*l/s
KEY_={'red':(255,70,50),'strong':(255,70,50),'flames':(255,70,50),'gold':(255,205,50),'legendary':(255,205,50),'bright':(255,205,50),'sun':(255,205,50),'blue':(90,185,255),'weak':(90,185,255),'weakest':(90,185,255),'sparks':(90,185,255),'shadow':(185,95,255),'king':(185,95,255),'stole':(185,95,255),'dark':(185,95,255),'nothing':(255,235,60),'powerless':(255,235,60),'invisible':(255,235,60),'impossible':(255,235,60),'strongest':(255,235,60),'aura':(255,235,60),'power':(255,235,60),'hiding':(255,235,60),'exploded':(255,235,60),'next':(255,70,50)}
def art(tx,i):   # white words, key words in their aura's colour
    f=FONT; W_=f.getlength(tx)
    if W_>900: f=ImageFont.truetype(os.environ['FONT'],int(116*900/W_)); W_=f.getlength(tx)
    im=Image.new('RGBA',(1000,240)); d=ImageDraw.Draw(im); d.text((500,128),tx,font=f,anchor='mm',fill=(12,8,26),stroke_width=17,stroke_fill=(12,8,26)); x=500-W_/2
    for w in tx.split(): d.text((x,118),w,font=f,anchor='lm',fill=KEY_.get(re.sub('[^a-z]','',w.lower()),(255,255,255)),stroke_width=1); x+=f.getlength(w+' ')
    return np.asarray(im.rotate((-2.2,1.6,0)[i%3],resample=3,expand=False)).astype(np.float32)
ART=[art(c[2],i) for i,c in enumerate(CAP)]
yy,xx=np.mgrid[0:Y,0:X].astype(np.float32); VG=(1-.20*np.clip((((xx-X/2)/X)**2+((yy-Y/2)/Y)**2)*1.7,0,1))[...,None]
GR=[(np.random.default_rng(i).standard_normal((Y,X,1))*.011).astype(np.float32) for i in range(8)]   # fine grain
def frame(f):
    t=f/FPS; im=cv2.imread(f'{D}/{f:05d}.jpg'); shot,(px,py,_)=json.load(open(f'{D}/{f:05d}.json'))
    if im.shape[0]!=Y: im=cv2.resize(im,(X,Y),interpolation=cv2.INTER_LANCZOS4)
    # invisible aura: only the air bends
    k=0
    if T['missing'][0]<t<T['crack'][1]: k=min(1,max(0,(t-T['invis'][0]+.4)/1.2))
    if k>0:
        cx,cy=px*X,(1-py)*Y; dx,dy=xx-cx,yy-cy; r=np.sqrt(dx*dx+(dy*.75)**2)+1; w=np.sin(r/38-t*11)*np.exp(-((r-430)/300)**2)*13*k; im=cv2.remap(im,xx+dx/r*w,yy+dy/r*w,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    g=im.astype(np.float32)/255
    # impacts: small decaying shake + flash
    for ev,amp,fl in(('crack',9,0),('blast',22,1.0),('came2',14,.0)):
        e=EV[ev]; q=t-e
        if 0<=q<1.0:
            s=amp*np.exp(-q*4.5); g=cv2.warpAffine(g,np.float32([[1,0,s*np.sin(q*71)],[0,1,s*np.cos(q*83)]]),(X,Y),borderMode=cv2.BORDER_REFLECT)
            if fl: g=g+(1-g)*fl*np.exp(-q*7)*np.array([.82,.95,1],np.float32)
    sm=cv2.resize(g,(X//4,Y//4),interpolation=cv2.INTER_AREA); mx=sm.max(2,keepdims=True); mn=sm.min(2,keepdims=True); hot=sm*np.clip((mx-.72)/.28,0,1)+sm*np.clip((mx-mn-.5)*1.6,0,1)*.45
    bl=cv2.GaussianBlur(hot,(0,0),5)*.42+cv2.GaussianBlur(hot,(0,0),20)*.38; bl=cv2.resize(bl,(X,Y)); w_=float(np.clip((t-EV['blast'])/.2,0,1)*np.clip((T['lit'][0]-t)/.8,0,1)); bl=bl*(1+w_*np.array([-.38,-.04,.22],np.float32)); g=g*(1+w_*np.array([-.16,-.03,.03],np.float32)); g=1-(1-np.clip(g,0,1))*(1-np.clip(bl*.75,0,1))
    l=g.mean(2,keepdims=True); g=np.clip(l+(g-l)*1.3,0,1)**.84; g=g*g*(3-2*g)*.32+g*.68; g*=VG
    for ev in('blast','crack','came2'):   # lens splits colour for a moment on impact
        q=t-EV[ev]
        if 0<=q<.45: n=int(11*np.exp(-q*7)); g[...,2]=np.roll(g[...,2],n,1); g[...,0]=np.roll(g[...,0],-n,1)
    g+=GR[f%8]*(.35+.65*(1-g))
    # whip blur into the big cuts
    for c in CUTS:
        q=abs(t-c)*30
        if q<3: n=int((3-q)*34)+1; g=cv2.blur(g,(n,1))

    if t>T['end']-.45: g*=max(0,(T['end']-t)/.45)
    for i,(a,b,_) in enumerate(CAP):
        if a<=t<b:
            q=min(1,(t-a)/.1); z=.8+.2*q+.08*np.sin(q*np.pi); m=np.float32([[z,0,500*(1-z)+40],[0,z,120*(1-z)]]); o=cv2.warpAffine(ART[i],m,(X,240)); al=o[...,3:]/255; y0=1440; g[y0:y0+240]=g[y0:y0+240]*(1-al)+o[...,2::-1]/255*al
    return (np.clip(g,0,1)*255+.5).astype(np.uint8)
EV={'crack':T['crack'][0]+.05,'blast':T['sun'][0]+.62,'came2':T['came'][0]+1.05}
CUTS=[T[x][0]-(.3 if x=='came' else .1) for x in('me','mayor','bully','baker','came','stole','reach','back','day')]
if __name__=='__main__':
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{X}x{Y}','-r',str(FPS),'-i','-','-ss',str(A/FPS),'-i',AU,'-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with ThreadPoolExecutor(4) as ex:
        for i in range(A,B,16):
            for im in ex.map(frame,range(i,min(B,i+16))): p.stdin.write(im.tobytes())
    p.stdin.close(); sys.exit(p.wait())
