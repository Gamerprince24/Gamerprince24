"""The finisher: grades each 600-frame part as soon as all its pictures are there. finisher.py FRAMES PARTS N"""
import os,sys,time,subprocess
D,O,N=sys.argv[1],sys.argv[2],int(sys.argv[3]); os.makedirs(O,exist_ok=True); left=[a for a in range(0,N,600) if not os.path.exists(f'{O}/{a:05d}.mp4')]; H=os.path.dirname(os.path.abspath(__file__)); bad={}
ok=lambda n:os.path.exists(f'{D}/{n:05d}.jpg') and os.path.exists(f'{D}/{n:05d}.json')
while left:
    a=next((a for a in left if all(ok(n) for n in range(a,min(a+600,N)))),None)
    if a is None: time.sleep(10); continue
    o=f'{O}/{a:05d}'; r=subprocess.run([sys.executable,'-W','ignore',H+'/finish.py',D,o+'.t.mp4','-',str(a),str(min(a+600,N))],capture_output=True,text=True)
    if r.returncode==0: os.rename(o+'.t.mp4',o+'.mp4'); left.remove(a); print('PART',a,flush=True)
    else: bad[a]=bad.get(a,0)+1; print('FAIL',a,r.stderr[-300:],flush=True); time.sleep(20); bad[a]>3 and left.remove(a)
print('FINISHED',flush=True)
