"""Which take is the best one? Measures every take of every line; people (or an AI that can hear) decide between the best two.
choose.py LINES.json REF.wav DIR DIR ... [--into TAKES]     DIR = folders of ID.wav, one per seed. CB = folder of the chatterbox model
  words  1.00 = a listening model hears exactly the script        same  how much it is the same person as REF (keep above .80)
  pitch  middle pitch in Hz (the hero: 85-115)                     alive how much pitch and loudness move (flat reading: under 2.0)
--into writes the best take of each line as TAKES/ID.mp3"""
import sys,os,json,re,glob,subprocess,difflib,numpy as np,torch,librosa
from faster_whisper import WhisperModel
from chatterbox.models.voice_encoder import VoiceEncoder
from safetensors.torch import load_file
a=sys.argv[1:]; into=None
if '--into' in a: i=a.index('--into'); into=a[i+1]; del a[i:i+2]; os.makedirs(into,exist_ok=True)
X={l[0]:l[1] for l in json.load(open(a[0]))}; ve=VoiceEncoder(); ve.load_state_dict(load_file(os.environ['CB']+'/ve.safetensors')); ve.eval(); ear=WhisperModel(os.environ.get('EAR','small'),device='cpu',compute_type='int8')
load=lambda f:librosa.load(f,sr=16000)[0]; em=lambda w:ve.embeds_from_wavs([w],sample_rate=16000)[0]; R=em(load(a[1])); R=R/np.linalg.norm(R); n=lambda s:re.sub('[^a-z ]','',s.lower().replace('-',' ')).split()
for id,text in X.items():
    L=[]
    for d in a[2:]:
        f=f'{d}/{id}.wav'
        if not os.path.exists(f): continue
        w=load(f); e=em(w); f0,v,_=librosa.pyin(w,fmin=55,fmax=420,sr=16000,frame_length=1024); q=f0[v&~np.isnan(f0)]; q=q if len(q) else np.array([1.]); r=librosa.feature.rms(y=w)[0]; r=20*np.log10(r[r>r.max()*.03]/r.max()); h=' '.join(s.text for s in ear.transcribe(w,language='en',beam_size=5)[0])
        ok=difflib.SequenceMatcher(None,n(text),n(h)).ratio(); same=float(R@e/np.linalg.norm(e)); al=float(np.std(12*np.log2(q/np.median(q)))+r.std()/3); L.append((ok*4+same*2+min(al,5)*.12,f,ok,same,np.median(q),al,h))
    L.sort(reverse=True); print(id,'|',text)
    for k,(s,f,ok,same,p,al,h) in enumerate(L): print('  %s %-28s words %.2f  same %.2f  pitch %3.0f  alive %.1f  %s'%('*' if k==0 else ' ',f,ok,same,p,al,'' if ok>.99 else 'heard: '+h),flush=True)
    if into and L: L[0][2]<.99 and print('  NO TAKE HAS ALL THE WORDS: record this line again with another SEED or spelling'); subprocess.run(['ffmpeg','-y','-v','error','-i',L[0][1],'-b:a','192k',f'{into}/{id}.mp3'],check=True)
