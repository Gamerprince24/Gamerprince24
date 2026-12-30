# the finisher: grades each 600-frame part as soon as every patched frame in it has been checked and laid in
import os,json,time,subprocess
L={int(x) for x in open('w7/arm.lst').read().split(',')}; N=10572; os.makedirs('seg7',exist_ok=True); m=os.path.getmtime
def ready(n):
    p='arm/%05d.json'%n
    try: return os.path.exists(p) and ('box' not in json.load(open(p)) or m('f7/%05d.jpg'%n)>m(p))
    except (ValueError,OSError): return False
left=list(range(0,N,600)); fail={}
while left:
    for a in list(left):
        b=min(a+600,N); o='seg7/%05d'%a
        if os.path.exists(o+'.mp4'): left.remove(a); continue
        if not all(ready(n) for n in L if a-1<=n<b): continue
        r=subprocess.run([*os.environ['PY'].split(),os.environ['F5']+'/finish.py','f7',o+'.t.mp4','-',str(a),str(b)],capture_output=True,text=True)
        if r.returncode==0: os.rename(o+'.t.mp4',o+'.mp4'); left.remove(a); print('PART',a,flush=True)
        else:
            fail[a]=fail.get(a,0)+1; print('FAIL',a,r.stderr[-300:],flush=True)
            if fail[a]>2: left.remove(a)
        break
    else: time.sleep(10)
print('FINISHED',len([1 for a in range(0,N,600) if os.path.exists('seg7/%05d.mp4'%a)]),'of 18',flush=True)
