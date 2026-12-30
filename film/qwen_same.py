"""One person says everything: Qwen3-TTS Base speaks each line in the voice of ONE recording, so that a character sounds the same in every line and every film.
(qwen_voice.py invents the voice anew from words each time: good for finding a voice, not for keeping it.)
usage: qwen_same.py LINES.json OUTDIR REF.wav "words of REF" [seeds]   LINES.json as for qwen_voice.py -> OUTDIR/id_seed.wav
The hero and the storyteller are shadow_voice.flac: "In this town, everyone had power. Everyone except me."  Always this file."""
import sys,os,json,torch,soundfile as sf
os.environ.setdefault('HF_HUB_DISABLE_XET','1')
from qwen_tts import Qwen3TTSModel
L=json.load(open(sys.argv[1])); D=sys.argv[2]; os.makedirs(D,exist_ok=True)
B=int(os.environ.get('BATCH',4)); m=Qwen3TTSModel.from_pretrained(os.environ.get('QWEN','Qwen/Qwen3-TTS-12Hz-0.6B-Base'),device_map='cpu',dtype=getattr(torch,os.environ.get('DTYPE','float32')))
p=m.create_voice_clone_prompt(ref_audio=sys.argv[3],ref_text=sys.argv[4])
for s in map(int,(sys.argv[5:]+['7'])[0].split(',')):
    torch.manual_seed(s)
    for i in range(0,len(L),B):
        b=L[i:i+B]; w,sr=m.generate_voice_clone(text=[l[1] for l in b],language=['English']*len(b),voice_clone_prompt=p*len(b),max_new_tokens=220)
        for l,x in zip(b,w): sf.write(f'{D}/{l[0]}_{s}.wav',x,sr); print(l[0],s,round(len(x)/sr,2),flush=True)
