"""same_voice.py REF.wav OUTDIR in.wav ...   the acting of each take, spoken by the person in REF (Chatterbox voice conversion, MIT)"""
import sys,os,torch,soundfile as sf
from pathlib import Path
import perth
if getattr(perth,'PerthImplicitWatermarker',None) is None: perth.PerthImplicitWatermarker=perth.DummyWatermarker
from chatterbox.vc import ChatterboxVC
torch.set_num_threads(int(os.environ.get('N','2'))); m=ChatterboxVC.from_local(Path(os.environ['CB']),'cpu'); m.set_target_voice(sys.argv[1]); os.makedirs(sys.argv[2],exist_ok=True)
for f in sys.argv[3:]:
    torch.manual_seed(5); w=m.generate(f).squeeze().numpy(); o=f'{sys.argv[2]}/{os.path.basename(f)}'; sf.write(o,w,m.sr); print(o,round(len(w)/m.sr,2),flush=True)
