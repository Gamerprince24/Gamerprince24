"""Paints what paper and pencil make: the drawing of the four, done by an eight year old and carried in a bag for ten years."""
import os,math,random; from PIL import Image,ImageDraw,ImageFilter,ImageFont,ImageChops; import numpy as np
W=os.environ['WORK']; os.makedirs(W+'/signs',exist_ok=True); D=os.path.dirname(os.path.abspath(__file__)); w,h=1400,1000; r=random.Random(8); n=np.random.default_rng(2)
I=Image.new('RGB',(w,h),(244,232,204)); d=ImageDraw.Draw(I)
def cray(pts,c,wd=9,k=3):   # one wobbly stroke of a wax crayon
    for _ in range(k): q=[(x+r.uniform(-3,3),y+r.uniform(-3,3)) for x,y in pts]; d.line(q,fill=tuple(int(max(0,min(255,v+r.uniform(-14,14)))) for v in c),width=max(2,int(wd*r.uniform(.6,1))),joint='curve')
def fill(x0,y0,x1,y1,c,wd=13): y=y0; f=1; [cray([(x0+r.uniform(-4,8),y0+i*(y1-y0)/max(1,int((y1-y0)/11))),(x1+r.uniform(-8,4),y0+i*(y1-y0)/max(1,int((y1-y0)/11))+r.uniform(-6,6))],c,wd,1) for i in range(int((y1-y0)/11)+1)]
for i in range(70): x=i*21; y=lambda x:700-120*math.exp(-((x-700)/420)**2); cray([(x,h-40),(x+30,y(x)+r.uniform(-8,8))],((70,150,60),(100,175,70),(60,130,60))[i%3],20,2)
cray([(210,640),(215,450),(205,330)],(120,75,40),34,5); [cray([(x+math.cos(a)*q,y+math.sin(a)*q*.8) for a in [j*.5 for j in range(15)]],(60,140,55),16,1) for x,y in((150,300),(260,280),(200,220),(120,240),(290,230)) for q in(15,32,50,66)]
for x,y,q,c in((980,170,95,(240,150,30)),(620,130,70,(215,60,70)),(1220,260,60,(70,110,215)),(400,190,46,(170,80,190))):
    for i in range(12): a=i*math.pi/6; cray([(x+math.cos(a)*q*.25,y+math.sin(a)*q*.25),(x+math.cos(a)*q,y+math.sin(a)*q)],c,9,2)
for i,(x,hair,sh,pt,sk) in enumerate(((470,(190,192,205),(50,95,205),(40,45,70),(240,195,170)),(650,(140,80,40),(205,45,55),(235,215,180),(245,205,175)),(830,(90,50,28),(240,185,40),(60,140,70),(225,175,135)),(1010,(35,35,45),(45,140,75),(205,175,125),(240,200,170)))):
    y=560-60*math.exp(-((x-740)/300)**2); fill(x-42,y+72,x+42,y+165,sh); fill(x-38,y+168,x-6,y+245,pt); fill(x+6,y+168,x+38,y+245,pt); fill(x-44,y-22,x+44,y+64,sk); [cray([(x-50+k*13,y-36+r.uniform(-14,4)),(x-46+k*12.5,y-2+r.uniform(-8,10))],hair,14,2) for k in range(9)]; [d.ellipse([x+s*20-6,y+16-8,x+s*20+6,y+16+8],fill=(30,25,25)) for s in(-1,1)]; cray([(x-22,y+38),(x-10,y+50),(x+10,y+50),(x+22,y+38)],(180,40,40),7,2)
    if i<3: cray([(x+44,y+95),(x+92,y+128),(x+138,y+95)],sk,17,3)
cray([(426,650),(380,560)],(240,195,170),17,3); cray([(1054,650),(1100,560)],(240,200,170),17,3)
f=ImageFont.truetype(D+'/../film/Lilita.ttf',78); [d.text((x,900+r.uniform(-9,9)),c,font=f,fill=(70,60,150),anchor='mm') for x,c in zip([470+k*62 for k in range(9)],'US 4EVER!')]
a=np.asarray(I).astype(float); g=n.normal(size=(h//2,w//2)); g=np.asarray(Image.fromarray(g.astype(np.float32)).resize((w,h),2)); a+=g[...,None]*7; yy,xx=np.mgrid[0:h,0:w]
for p,ax in((w/2,xx),(h/2,yy),(w*.25,xx),(w*.75,xx)): e=ax-p+4*np.sin((yy if ax is xx else xx)*.02); a-=38*np.exp(-(e/3.)**2)[...,None]; a+=22*np.exp(-((e-7)/5.)**2)[...,None]   # folded and unfolded a hundred times
v=np.minimum(np.minimum(xx,w-xx),np.minimum(yy,h-yy)); a*=(1-.30*np.exp(-v/38.)*(.7+.3*np.sin(xx*.013+yy*.02)))[...,None]*np.array([1,.97,.90]); a[(np.hypot(xx-1180,yy-820)<70)&(np.hypot(xx-1180,yy-820)>62)]*=np.array([.86,.78,.66]); Image.fromarray(a.clip(0,255).astype(np.uint8)).save(W+'/signs/drawing7.png'); print('drawing done')
