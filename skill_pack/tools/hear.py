"""Listens to a finished video and compares every spoken line with the script. usage: hear.py VIDEO  (needs $WORK/timing.json; pip install faster-whisper soundfile)"""
import sys,os,json,re,subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from faster_whisper import WhisperModel
D=os.environ["SCRIPT"]; sys.path.insert(0,D)   # the film folder with script.py
from script import LINES
W=os.environ["WORK"]; T=json.load(open(W+"/timing.json")); M=os.environ.get("EAR","small")   # EAR: folder of a whisper model, else "small" is downloaded once from huggingface.co
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
m=WhisperModel(M,device='cpu',compute_type='int8',cpu_threads=1,num_workers=4)
words=lambda s:re.sub('[^a-z0-9 ]','',s.lower()).split()
def line(l):   # each line alone, so a neighbour cannot hint at it
    a,b=T[l[0]]; s,_=m.transcribe(x[max(0,int((a-.25)*16000)):int((b+.35)*16000)],language='en',condition_on_previous_text=False); return ' '.join(q.text.strip() for q in s)
L=[l for l in LINES if words(l[2])]; bad=0
for l,h in zip(L,ThreadPoolExecutor(4).map(line,L)):
    miss=[w for w in words(l[2]) if w not in words(h)]; bad+=bool(miss); print(f"{'miss' if miss else 'ok  '} {T[l[0]][0]:6.1f}  {l[2]}"+(f'   -> heard: {h}' if miss else ''))
print(f'{len(L)-bad} of {len(L)} lines heard word for word')
