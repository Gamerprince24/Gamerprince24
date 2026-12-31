#!/usr/bin/env python3
"""The whole studio behind one command. Run it with the Python that has bpy:   python tools/studio.py FILM COMMAND ...
FILM is a folder name in code/ (film_new, film9 ...). Everything it makes goes to work/FILM/.
  new                      make code/FILM as a copy of code/film_new
  lines                    script.py -> work/FILM/lines.json, the job list for tools/voice/act.py
  voice                    lay out the recordings: voice.wav, timing.json, env.npy
  plan                     work out shots, hits and impact frames: plan.json
  dry                      run every shot at 4 moments without drawing: finds crashes in a minute or two
  look F[,F] [shot ...]    finished test pictures of every shot (or these) at that fraction (0..1) -> look.jpg
  at S,S,S                 finished test pictures at these seconds -> at.jpg
  sound                    all music and effects, mixed under the voices: mix.wav
  team [SCALE]             freeze the code, then 2 renderers + checker + finisher until all is drawn (run it in the background)
  status                   how far the team is, and what the checker flagged
  sheet FROM TO STEP       contact sheet of graded frames that are already rendered -> sheet.jpg
  redo shot ...            after a fix: throw away the pictures of these shots (then run team again)
  one FRAME ...            redraw single broken pictures (then run team again)
  join [OUT.mp4]           graded parts + sound -> the film
  check [OUT.mp4]          size, length, black and frozen stretches, loudness, and every word heard back
  all                      voice plan dry sound team join check
Settings (environment): MUSIC=folder with mp3s, RENDERERS=2, FPS=60, EAR=folder of a whisper model"""
import sys,os,json,math,shutil,subprocess,time,glob,re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CODE=ROOT+'/code'
if len(sys.argv)<3: sys.exit(__doc__)
FILM,CMD,A=sys.argv[1],sys.argv[2],sys.argv[3:]; F=f'{CODE}/{FILM}'; W=f'{ROOT}/work/{FILM}'; PY=[sys.executable,'-W','ignore']
if CMD=='new': assert not os.path.exists(F),F+' exists already'; shutil.copytree(CODE+'/film_new',F,ignore=shutil.ignore_patterns('__pycache__','takes')); os.makedirs(F+'/takes'); sys.exit('made '+F)
assert os.path.isdir(F),F+' is not there'; os.makedirs(W+'/signs',exist_ok=True)
for d in(CODE+'/film_new/signs',F+'/signs'):   # the magic circles
    for p in glob.glob(d+'/*.png'): os.path.exists(q:=f'{W}/signs/{os.path.basename(p)}') and os.path.getmtime(q)>=os.path.getmtime(p) or shutil.copy(p,q)
def prog(d): return next(p for p in(d+'/film.py',f'{d}/{os.path.basename(d)}.py') if os.path.exists(p))
def env(**k): return {**os.environ,'WORK':W,'S':W,'FPS':os.environ.get('FPS','60'),**k}
FPS=int(env()['FPS']); J=lambda n:json.load(open(f'{W}/{n}.json'))
def run(*a,cwd=None,**k): r=subprocess.run([*PY,*map(str,a)],env=env(**k),cwd=cwd or W); r.returncode and sys.exit('stopped: %s failed (%d)'%(os.path.basename(str(a[0])),r.returncode))
def end(): return J('timing')['end']
def shots(): s=J('plan')['shots']; return [(n,a,b) for (a,n),(b,_) in zip(s,s[1:]+[[end(),0]])]
def span(n): return next((math.ceil(a*FPS-1e-6),math.ceil(b*FPS-1e-6)) for m,a,b in shots() if m==n)
def contact(d,out,cols=7,w=214):
    from PIL import Image,ImageDraw
    L=sorted(glob.glob(d+'/*.jpg')); 
    if not L: sys.exit('no pictures were made: read '+W+'/test.log')
    h=w*16//9; S=Image.new('RGB',(min(cols,len(L))*w,-(-len(L)//cols)*h))
    for i,f in enumerate(L): im=Image.open(f).resize((w,h)); ImageDraw.Draw(im).text((4,4),os.path.basename(f)[:5]+' %.2fs'%(int(os.path.basename(f)[:5])/FPS),fill=(255,255,0)); S.paste(im,(i%cols*w,i//cols*h))
    S.save(out,quality=88); print(out,len(L),'pictures')
def stills(ts,name,scale=35):   # software drivers crash now and then: whatever is missing is asked for again
    d=f'{W}/t_{name}'; shutil.rmtree(d,ignore_errors=True); shutil.rmtree(d+'_g',ignore_errors=True); fr=sorted({min(int(end()*FPS)-1,int(round(t*FPS))) for t in ts})
    for _ in range(6):
        left=[f for f in fr if not os.path.exists(f'{d}/{f:05d}.jpg')]
        if not left: break
        with open(W+'/test.log','w') as log: subprocess.run([*PY,prog(F),'times',d,','.join('%.4f'%(f/FPS) for f in left),str(scale)],env=env(),cwd=W,stdout=log,stderr=log)
    if not glob.glob(d+'/*.jpg'): print(open(W+'/test.log').read()[-1500:]); sys.exit('no pictures were made, see above')
    run(F+'/finish.py',d,d+'_g/','-'); contact(d+'_g',f'{W}/{name}.jpg')
def dry():
    os.environ.update(env()); sys.argv=[prog(F),'plan']; import traceback; g={'__file__':prog(F),'__name__':'__main__'}; sys.path.insert(0,F); os.chdir(W); exec(compile(open(prog(F)).read(),prog(F),'exec'),g); T=[a for a,_ in g['SH']]+[g['END']]; bad=0
    for i,(a,f) in enumerate(g['SH']):
        for u in(.02,.35,.7,.98):
            try: g['D2'].clear(); f(a+(T[i+1]-a)*u,u)
            except Exception as e: x=traceback.extract_tb(e.__traceback__)[-2:]; print('BAD',f.__name__,u,type(e).__name__,str(e)[:160],[(os.path.basename(q.filename),q.lineno,q.name) for q in x]); bad+=1; break
        if T[i+1]-a<.25: print('SHORT',f.__name__,'%.2f s'%(T[i+1]-a))
    print('DRY',len(g['SH']),'shots',bad,'bad',flush=True); os._exit(bad>0)
def team(scale=120):
    Z=W+'/frozen'
    if not os.path.exists(Z): shutil.copytree(CODE,Z,ignore=shutil.ignore_patterns('__pycache__','takes','*.blend','*.mp3','*.flac'))   # edits made while it renders must not mix two films
    R=f'{Z}/{FILM}'; n=int(end()*FPS); P,O=W+'/frames',W+'/parts'; os.makedirs(P,exist_ok=True); k=int(os.environ.get('RENDERERS',2)); log=lambda x:open(f'{W}/{x}.log','a')
    if not os.path.exists(R+'/check.py'): [shutil.copy(f'{Z}/film_new/{x}.py',R) for x in('check','finisher')]
    [subprocess.Popen([*PY,f'{R}/{x}.py',*b],env=env(),cwd=W,stdout=open(f'{W}/{x}.log','w'),stderr=subprocess.STDOUT) for x,b in(('check',[P,str(n)]),)]; fin=subprocess.Popen([*PY,R+'/finisher.py',P,O,str(n)],env=env(),cwd=W,stdout=open(W+'/finisher.log','w'),stderr=subprocess.STDOUT)
    go=lambda i:subprocess.Popen([*PY,prog(R),'render',P,str(i),str(n),str(k),str(scale)],env=env(SAMPLES='1'),cwd=W,stdout=log(f'render{i}'),stderr=subprocess.STDOUT); w={i:go(i) for i in range(k)}; tries=0
    while w:   # a crashed renderer is started again and skips what is drawn already
        time.sleep(3)
        for i,p in list(w.items()):
            if p.poll() is None: continue
            if p.returncode==0: del w[i]
            else: tries+=1; tries>80*k and sys.exit('the renderers keep crashing: read '+W+'/render0.log'); w[i]=go(i)
    print('all pictures drawn, finishing',flush=True); fin.wait(); print('TEAM DONE'); status()
def status():
    n=int(end()*FPS); print(len(glob.glob(W+'/frames/?????.jpg')),'of',n,'pictures,',len(glob.glob(W+'/parts/?????.mp4')),'of',-(-n//600),'parts graded')
    for f in('check','finisher'): os.path.exists(p:=f'{W}/{f}.log') and [print(' ',l.strip()) for l in open(p) if re.match('BROKEN|FLAT|JUMP|FAIL|CHECKED|FINISHED',l)][-25:]
def forget(frames):
    for f in frames: [os.remove(p) for p in glob.glob(f'{W}/frames/{f:05d}.*')]
    [os.path.exists(p:=f'{W}/parts/{a:05d}.mp4') and os.remove(p) for a in{f//600*600 for f in frames}]
def redo(names):
    shutil.copytree(F,f'{W}/frozen/{FILM}',dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__','takes'))   # the fix goes into the frozen copy
    for n in names: a,b=span(n); forget(range(max(0,a-1),b+1)); print('redo',n,a,b)
def sheet(a,b,c):
    d=W+'/pick'; shutil.rmtree(d,ignore_errors=True); shutil.rmtree(d+'_g',ignore_errors=True); os.makedirs(d); [shutil.copy(p,d) for f in range(a,b,c) for p in glob.glob(f'{W}/frames/{f:05d}.*')]; run(F+'/finish.py',d,d+'_g/','-'); contact(d+'_g',W+'/sheet.jpg',8,250)
OUT=lambda:os.path.abspath(A[0]) if A and CMD!='all' else f'{ROOT}/{FILM}.mp4'
def join():
    n=int(end()*FPS); L=[f'{W}/parts/{a:05d}.mp4' for a in range(0,n,600)]; miss=[p for p in L if not os.path.exists(p)]; miss and sys.exit('not graded yet: '+' '.join(miss)); open(W+'/parts.txt','w').write(''.join(f"file '{p}'\n" for p in L))
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',W+'/parts.txt','-i',W+'/mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','slow','-crf','19','-maxrate','14M','-bufsize','28M','-pix_fmt','yuv420p','-af','volume=-1.5dB','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',OUT()],check=True); print(OUT(),os.path.getsize(OUT())>>20,'MB')
def check():
    o=OUT(); f=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',o],capture_output=True,text=True,check=True).stdout); v=next(s for s in f['streams'] if s['codec_type']=='video'); d=float(f['format']['duration'])
    print(v['width'],v['height'],v['r_frame_rate'],'%.2f s'%d,int(f['format']['size'])>>20,'MB','' if (v['width'],v['height'])==(1080,1920) and abs(d-end())<.2 and d<=180 else '<-- WRONG SIZE OR LENGTH')
    e=subprocess.run(['ffmpeg','-i',o,'-vf','blackdetect=d=0.08:pix_th=0.04,freezedetect=n=0.0005:d=0.35','-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr; print('\n'.join(x for x in re.findall(r'(black_start.*|freeze_start.*|freeze_duration.*|(?:mean|max)_volume.*)',e)) or 'no black or frozen stretch'); print('(black and still stretches must be ones you planned)')
    try: import faster_whisper
    except ImportError: return print('words NOT checked: pip install faster-whisper')
    run(ROOT+'/tools/hear.py',o,SCRIPT=F)
def cmd(c):
    if c=='lines': run(F+'/script.py','lines',W+'/lines.json')
    elif c=='voice': run(F+'/voice.py',TAKES=F+'/takes')
    elif c=='plan': run(prog(F),'plan')
    elif c=='dry': r=subprocess.run([*PY,__file__,FILM,'_dry']).returncode; r and sys.exit('fix the bad shots first')
    elif c=='_dry': dry()
    elif c=='look': stills([a+(b-a)*float(u) for n,a,b in shots() if not A[1:] or n in A[1:] for u in(A[0] if A else '.5').split(',')],'look')
    elif c=='at': stills([float(x) for x in A[0].split(',')],'at',50)
    elif c=='sound': run(F+'/sound.py')
    elif c=='team': team(int(A[0]) if A and CMD=='team' else 120)
    elif c=='status': status()
    elif c=='sheet': sheet(*map(int,A))
    elif c=='redo': redo(A)
    elif c=='one': forget([int(x) for x in A])
    elif c=='join': join()
    elif c=='check': check()
    else: sys.exit(__doc__)
for c in('voice','plan','dry','sound','team','join','check') if CMD=='all' else(CMD,): cmd(c)
