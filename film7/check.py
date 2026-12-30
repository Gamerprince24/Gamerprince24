# the checker: every patch the two renderers hand over is measured at its edge against the picture around it, laid in, and proved calmer; a bad one goes back
import json,glob,os,time,cv2,shutil,numpy as np
todo={int(x) for x in open('w7/arm.lst').read().split(',')}; bad={}; ok=set()
def look(n):
    p='arm/%05d'%n; J=json.load(open(p+'.json'))
    if 'box' not in J: return True
    if not os.path.exists('f7o/%05d.jpg'%n): shutil.copy2('f7/%05d.jpg'%n,'f7o/%05d.jpg'%n)
    x0,y0,x1,y1=J['box']; c=cv2.imread(p+'.jpg'); I=cv2.imread('f7o/%05d.jpg'%n); o=I[y0:y1,x0:x1]
    if c is None or c.shape!=o.shape: return False
    d=cv2.absdiff(c,o).max(2); r=np.ones(d.shape,bool); h,w=d.shape; r[4*(y0>0):h-4*(y1<2304),4*(x0>0):w-4*(x1<1296)]=0   # the edge of the film itself is no seam
    if c.std()<2 or r.any() and d[r].mean()>14: return False
    I[y0:y1,x0:x1]=c; t='f7/%05d_t.jpg'%n; cv2.imwrite(t,I,[cv2.IMWRITE_JPEG_QUALITY,97]); os.replace(t,'f7/%05d.jpg'%n); return True
while ok|{n for n in bad if bad[n]>2}!=todo:
    new=[n for n in todo-ok if bad.get(n,0)<3 and os.path.exists('arm/%05d.json'%n)]
    for n in new:
        try: g=look(n)
        except (ValueError,json.JSONDecodeError): continue   # still being written
        if g: ok.add(n)
        else:
            bad[n]=bad.get(n,0)+1; print('BACK',n,bad[n],flush=True)
            if bad[n]<3: [os.remove(q) for q in glob.glob('arm/%05d.*'%n)]
    print('checked',len(ok),'of',len(todo),flush=True); time.sleep(10)
print('CHECKED',len(ok),'bad',[n for n in bad if bad[n]>2],flush=True)
