# beside the render: calm in-between frames are worked out from their two real neighbours, everything quick is left for the renderer
# fill.py K OF. shortcut: only odd frames, and only where the two halves agree (res<38, seen by eye against 28 real ones); quick shots keep every rendered frame
import sys,os,time,json,cv2; sys.path.insert(0,'w7'); from mid import *
N=int(open('run7/N').read()); K,OF=map(int,sys.argv[1:3]); J=lambda n:json.load(open('f7/%05d.json'%n)); ex=lambda n:os.path.exists('f7/%05d.jpg'%n)
class No(Exception): pass
def half(a,b):
    if type(a) in(int,float) and type(b) in(int,float):
        if a==b: return a
        if type(a) is int and type(b) is int: raise No   # a counter or a seed, not a place
        return (a+b)/2
    if type(a)!=type(b): raise No
    if isinstance(a,list):
        if len(a)!=len(b): raise No
        return [half(x,y) for x,y in zip(a,b)]
    if isinstance(a,dict):
        if a.keys()!=b.keys(): raise No
        return {k:half(a[k],b[k]) for k in a}
    if a!=b: raise No
    return a
assert half([1,[2.,'x']],[1,[4.,'x']])==[1,[3.,'x']]
todo=[n for o in(1,7,3,9,5,11) for n in range(o,N-1,12)][K::OF]; log=open(f'w7/fill{K}.txt','a')
done={int(l.split()[0]) for l in open(f'w7/fill{K}.txt')}
todo=[n for n in todo if n not in done]
while todo:
    left=[]
    for n in todo:
        if ex(n): continue
        if not(ex(n-1) and ex(n+1)): left.append(n); continue
        r=-1
        try:
            j=half(J(n-1),J(n+1)); a,b=[cv2.imread('f7/%05d.jpg'%k) for k in(n-1,n+1)]; r=res(a,b)
            if r<38:
                m=crisp(mid(a,b),a,b); t=f'f7/{n:05d}_mid.jpg'; cv2.imwrite(t,m,[cv2.IMWRITE_JPEG_QUALITY,95])
                if not ex(n): json.dump(j,open('f7/%05d.json'%n,'w')); os.replace(t,'f7/%05d.jpg'%n)
        except No: pass
        print(n,round(r,1),int(0<=r<38),file=log,flush=True)
    todo=left
    if todo: time.sleep(20)
print('FILLED')
