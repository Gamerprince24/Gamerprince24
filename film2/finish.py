"""Grade, bloom, heat-warp round the King, captions -> mp4. usage: finish.py FRAMES OUT.mp4 AUDIO [start end]"""
import cv2,numpy as np,json,sys,subprocess,os,re
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_); import voice
W=os.environ['WORK']; FPS=int(os.environ.get('FPS',60)); X,Y=1080,1920; FP=D_+'/../film/Lilita.ttf'
T=json.load(open(W+'/timing.json')); D,OUT,AU=(sys.argv[1:4]+['']*3)[:3]; N=int(T['end']*FPS); A,B=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (0,N)
cv2.setNumThreads(1); CAP=[]
for l in voice.L:   # one or two words at a time, timed by letter count
    for id,tx,_ in l[4]:
        if id=='ha': continue
        w=re.sub(r'<\w+> *','',tx).replace('...','').replace('!!','!').split(); ch=[]
        while w: n=2 if len(w)>1 and len(w[0]+w[1])<12 and len(w)!=3 else 1; ch.append(' '.join(w[:n])); w=w[n:]
        a,b=T[id]; b+=.06; q=[len(c)+1.5 for c in ch]; t=a
        for c,l_ in zip(ch,q): CAP.append((t,t+(b-a)*l_/sum(q),c,l[0])); t+=(b-a)*l_/sum(q)
GO,RE,PU,YE=(255,200,45),(255,75,55),(190,105,255),(255,236,60)
KEY_={**dict.fromkeys(('gold','legendary','mayor','ten','pay','paying','raise'),GO),**dict.fromkeys(('fell','fall','falls','stomped','breaks','still'),RE),**dict.fromkeys(('shadow','king','king.','him','cracks','shaking'),PU),**dict.fromkeys(('aura','me','everything','everyone','what','standing'),YE)}
def art(tx,i,v):   # words pop in white, key words in their colour; the Mayor speaks in gold, the King in violet
    f=ImageFont.truetype(FP,124); W_=f.getlength(tx)
    if W_>880: f=ImageFont.truetype(FP,int(124*880/W_)); W_=f.getlength(tx)
    im=Image.new('RGBA',(1000,240)); d=ImageDraw.Draw(im); d.text((500,128),tx,font=f,anchor='mm',fill=(12,8,26),stroke_width=18,stroke_fill=(12,8,26)); x=500-W_/2
    for w in tx.split(): d.text((x,118),w,font=f,anchor='lm',fill={voice.MAYOR:GO,voice.KING:PU}.get(v) or KEY_.get(re.sub('[^a-z]','',w.lower()),(255,255,255)),stroke_width=1); x+=f.getlength(w+' ')
    return np.asarray(im.rotate((-2.2,1.6,0)[i%3],resample=3)).astype(np.float32)
ART=[art(c[2],i,c[3]) for i,c in enumerate(CAP)]
yy,xx=np.mgrid[0:Y,0:X].astype(np.float32); VG=(1-.24*np.clip((((xx-X/2)/X)**2+((yy-Y/2)/Y)**2)*1.7,0,1))[...,None]
GR=[(np.random.default_rng(i).standard_normal((Y,X,1))*.009).astype(np.float32) for i in range(8)]
IMP,KIN=T['stomp'][1]-.05,T['point'][0]+.78; FLASH=[(IMP,.55,(.45,.85,1)),(KIN,.7,(1,.7,.85)),(T['breaks'][0]+.1,.3,(1,.6,.8))]; WHIP=[KIN,T['because'][0]-.15]
def frame(f):
    t=f/FPS; im=cv2.imread(f'{D}/{f:05d}.jpg'); shot,(px,py,_)=json.load(open(f'{D}/{f:05d}.json'))
    if im.shape[0]!=Y: im=cv2.resize(im,(X,Y),interpolation=cv2.INTER_LANCZOS4)
    dark=min(1,max(0,(t-T['point'][0])/.8))
    if t>=KIN and not T['breaks'][0]-.12<t<T['back'][0]-.15:   # the air bends round him
        dx,dy=xx-px*X,yy-(1-py)*Y; r=np.sqrt(dx*dx+(dy*.7)**2)+1; w=np.sin(r/42-t*9)*np.exp(-((r-420)/260)**2)*7; im=cv2.remap(im,xx+dx/r*w,yy+dy/r*w,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    g=im.astype(np.float32)/255
    for e,a,c in FLASH:
        q=t-e
        if 0<=q<.6: g=g+(1-g)*a*np.exp(-q*9)*np.array(c,np.float32)
    sm=cv2.resize(g,(X//4,Y//4),interpolation=cv2.INTER_AREA); mx=sm.max(2,keepdims=True); mn=sm.min(2,keepdims=True); hot=sm*np.clip((mx-.8)/.2,0,1)*np.clip((mx-mn)*2.5+.15,0,1)+sm*np.clip((mx-mn-.45)*1.6,0,1)*.3
    bl=cv2.GaussianBlur(hot,(0,0),5)*.38+cv2.GaussianBlur(hot,(0,0),22)*.36; g=1-(1-np.clip(g,0,1))*(1-np.clip(cv2.resize(bl,(X,Y))*.7,0,1))
    l=g.mean(2,keepdims=True); g=np.clip(l+(g-l)*(1.34-.12*dark),0,1)**(.98-.10*dark); g=g*g*(3-2*g)*.5+g*.5; g=g*(1+np.array([-.045,0,.035],np.float32)*(1-dark)); g*=VG; g+=GR[f%8]*(.35+.65*(1-g))
    for e,_,_ in FLASH:
        q=t-e
        if 0<=q<.4: n=int(10*np.exp(-q*7)); g[...,2]=np.roll(g[...,2],n,1); g[...,0]=np.roll(g[...,0],-n,1)
    for c in WHIP:
        q=abs(t-c)*30
        if q<3: g=cv2.blur(g,(int((3-q)*38)+1,1))
    if t>T['end']-.3: g*=max(0,(T['end']-t)/.3)
    for i,(a,b,_,_) in enumerate(CAP):
        if a<=t<b:
            q=min(1,(t-a)/.1); z=.78+.22*q+.09*np.sin(q*np.pi); m=np.float32([[z,0,500*(1-z)+40],[0,z,120*(1-z)]]); o=cv2.warpAffine(ART[i],m,(X,240)); al=o[...,3:]/255; y0=1430; g[y0:y0+240]=g[y0:y0+240]*(1-al)+o[...,2::-1]/255*al
    return (np.clip(g,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    if OUT.endswith('/'):   # graded stills of whatever frames exist
        os.makedirs(OUT,exist_ok=True); fs=sorted(int(x[:5]) for x in os.listdir(D) if x.endswith('.jpg') and 'tmp' not in x)
        with ThreadPoolExecutor(4) as ex: list(ex.map(lambda f:cv2.imwrite(f'{OUT}{f:05d}.jpg',frame(f)),fs)); sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{X}x{Y}','-r',str(FPS),'-i','-','-ss',str(A/FPS),'-i',AU,'-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with ThreadPoolExecutor(4) as ex:
        for i in range(A,B,16):
            for im in ex.map(frame,range(i,min(B,i+16))): p.stdin.write(im.tobytes())
    p.stdin.close(); sys.exit(p.wait())
