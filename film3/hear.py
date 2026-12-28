"""Listens to a finished video and compares every spoken line with the script. usage: hear.py VIDEO  (needs $WORK/timing.json; pip install faster-whisper soundfile)"""
import sys,os,json,re,subprocess,hashlib,io,tarfile,urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from faster_whisper import WhisperModel
D=os.environ.get('SCRIPT'); sys.path.insert(0,D or os.path.dirname(os.path.abspath(__file__)))   # SCRIPT: folder of a film that keeps its lines in script.py
if D: from script import LINES
else: from voice import L as LINES
W=os.environ['WORK']; T=json.load(open(W+'/timing.json')); M=os.environ.get('EAR',W+'/ear'); SHA='ca732cb1379efc49417d028465f543d83a39de2c61f3027678de103dc404ce73'
def fetch():   # Whisper small as plain data files, in four npm packages; nothing in them is run
    os.makedirs(M,exist_ok=True); b=b''
    for i in range(4):
        n=f'shortmovie-telop-model-p{i}'
        for f in(t:=tarfile.open(fileobj=io.BytesIO(urllib.request.urlopen(f'https://registry.npmjs.org/@skillninja/{n}/-/{n}-1.0.0.tgz').read()))).getmembers():
            k=os.path.basename(f.name)
            if k.startswith('model.bin'): b+=t.extractfile(f).read()
            elif k in('config.json','preprocessor_config.json','tokenizer.json','vocabulary.json'): open(f'{M}/{k}','wb').write(t.extractfile(f).read())
    assert hashlib.sha256(b).hexdigest()==SHA,'model file is not the one that was checked'
    open(M+'/model.bin','wb').write(b)
if not os.path.exists(M+'/model.bin'): fetch()
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
m=WhisperModel(M,device='cpu',compute_type='int8',local_files_only=True,cpu_threads=1,num_workers=4)
words=lambda s:re.sub('[^a-z0-9 ]','',s.lower()).split()
def line(l):   # each line alone, so a neighbour cannot hint at it
    a,b=T[l[0]]; s,_=m.transcribe(x[max(0,int((a-.25)*16000)):int((b+.35)*16000)],language='en',condition_on_previous_text=False); return ' '.join(q.text.strip() for q in s)
L=[l for l in LINES if words(l[2])]; bad=0
for l,h in zip(L,ThreadPoolExecutor(4).map(line,L)):
    miss=[w for w in words(l[2]) if w not in words(h)]; bad+=bool(miss); print(f"{'miss' if miss else 'ok  '} {T[l[0]][0]:6.1f}  {l[2]}"+(f'   -> heard: {h}' if miss else ''))
print(f'{len(L)-bad} of {len(L)} lines heard word for word')
