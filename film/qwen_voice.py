"""Free acted voices: Qwen3-TTS (Apache-2.0) on the CPU, one acting direction per line, no account or credits.
usage: qwen_voice.py LINES.json OUTDIR [Shadow|Ryan|Aiden]   LINES.json: [[id, words, direction, (another character's voice in words)], ...] -> OUTDIR/id.wav; the pauses go in when the film lays them out
Shadow is the main character, designed from the words below (voices/hero_shadow.mp3 is how it should sound)
setup: uv venv -p python3.12 V; uv pip install -p V/bin/python qwen-tts   hosts needed: huggingface.co, us.aws.cdn.hf.co"""
import sys,os,json,torch,soundfile as sf
os.environ.setdefault('HF_HUB_DISABLE_XET','1')
from qwen_tts import Qwen3TTSModel
L=json.load(open(sys.argv[1])); D=sys.argv[2]; who=(sys.argv[3:]+['Shadow'])[0]; os.makedirs(D,exist_ok=True); torch.manual_seed(int(os.environ.get('SEED',7)))
SHADOW='Male, mid twenties, American accent. Low, dark, slightly husky voice with a little breath in it. Calm and dangerous, like he already knows he will win. '; own=who=='Shadow'
m=Qwen3TTSModel.from_pretrained(os.environ.get('QWEN','Qwen/Qwen3-TTS-12Hz-1.7B-'+('VoiceDesign' if own else 'CustomVoice')),device_map='cpu',dtype=torch.float32)
for i in range(0,len(L),8):   # eight lines at a time
    b=L[i:i+8]; k=dict(text=[l[1] for l in b],language=['English']*len(b),max_new_tokens=300)
    w,sr=m.generate_voice_design(instruct=[(l[3]+' ' if len(l)>3 else SHADOW)+l[2] for l in b],**k) if own else m.generate_custom_voice(speaker=[who]*len(b),instruct=[l[2] for l in b],**k)
    for l,x in zip(b,w): sf.write(f'{D}/{l[0]}.wav',x,sr); print(l[0],round(len(x)/sr,2),flush=True)
