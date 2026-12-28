"""Free acted voices: Qwen3-TTS (Apache-2.0) on the CPU, one acting direction per line, no account or credits.
usage: qwen_voice.py LINES.json OUTDIR [Ryan|Aiden]   LINES.json: [[id, words, direction], ...] -> OUTDIR/id.wav; the pauses go in when the film lays them out
setup: uv venv -p python3.12 V; uv pip install -p V/bin/python qwen-tts   hosts needed: huggingface.co, us.aws.cdn.hf.co"""
import sys,os,json,torch,soundfile as sf
os.environ.setdefault('HF_HUB_DISABLE_XET','1')
from qwen_tts import Qwen3TTSModel
L=json.load(open(sys.argv[1])); D=sys.argv[2]; who=(sys.argv[3:]+['Ryan'])[0]; os.makedirs(D,exist_ok=True); torch.manual_seed(7)
m=Qwen3TTSModel.from_pretrained(os.environ.get('QWEN','Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice'),device_map='cpu',dtype=torch.float32)
for i in range(0,len(L),8):   # eight lines at a time
    b=L[i:i+8]; w,sr=m.generate_custom_voice([l[1] for l in b],speaker=[who]*len(b),language=['English']*len(b),instruct=[l[2] for l in b],max_new_tokens=300)
    for l,x in zip(b,w): sf.write(f'{D}/{l[0]}.wav',x,sr); print(l[0],round(len(x)/sr,2),flush=True)
