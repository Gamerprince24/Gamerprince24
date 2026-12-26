"""Narration: one wav per line -> voice.wav + timing.json (line start/end seconds)."""
import sherpa_onnx,numpy as np,json,soundfile as sf
from scipy.signal import resample
N,B,K=16,15,17   # am_michael narrator/hero, am_liam bully, am_onyx king
L=[ # id, voice, speed, pause after, text
('town',N,1.12,.25,"In this town, your aura shows your power."),
('red',N,1.12,.12,"Red means strong."),
('gold',N,1.1,.12,"Gold means legendary."),
('blue',N,1.1,.3,"Blue means weak."),
('me',N,1.0,.2,"And me?"),
('none',N,1.05,.2,"I had no aura at all."),
('laugh',N,1.12,.1,"Everybody laughed."),
('kid',B,1.1,.25,"Look! The powerless kid!"),
('mayor',N,1.18,.15,"The mayor had a gold aura so bright, it hurt to look at."),
('bully',N,1.18,.15,"The bully had red flames around his fists."),
('baker',N,1.15,.15,"Even the baker had blue sparks."),
('nothing',N,1.0,.45,"But I had nothing."),
('came',N,1.05,.25,"Then, the Shadow King came."),
('stole',N,1.15,.1,"He stole everybody's aura."),
('gone',N,1.12,.15,"Red, gold, blue. All gone."),
('dark',N,1.05,.2,"The town went dark."),
('point',N,1.15,.1,"He pointed at me, and laughed."),
('next',K,1.0,.2,"You're next."),
('reach',N,1.12,.2,"He reached for my chest."),
('stop',N,1.0,.35,"And stopped."),
('shake',N,1.1,.2,"His hand started shaking."),
('missing',N,1.1,.15,"Because my aura wasn't missing."),
('invis',N,.95,.2,"It was invisible."),
('strong',N,1.1,.25,"Too strong for eyes to see."),
('crack',N,1.12,.1,"The ground cracked."),
('moon',N,1.1,.15,"The moon turned white."),
('sun',N,1.08,.6,"My aura exploded like a second sun!"),
('imp',K,1.1,.25,"Impossible! You're the weakest!"),
('smile',N,1.1,.1,"I smiled."),
('hiding',N,1.0,.35,"No. I was just hiding."),
('back',N,1.15,.12,"Every stolen aura flew back home."),
('lit',N,1.12,.25,"The town lit up again."),
('day',N,1.15,.25,"And from that day, nobody laughed at invisible things."),
('power',N,1.05,.3,"Because sometimes, the strongest power,"),
('see',N,.98,1.3,"is the one you can't see."),
]
if __name__=='__main__':
    c=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model='tts/kokoro-multi-lang-v1_0/model.onnx',voices='tts/kokoro-multi-lang-v1_0/voices.bin',tokens='tts/kokoro-multi-lang-v1_0/tokens.txt',data_dir='tts/kokoro-multi-lang-v1_0/espeak-ng-data',lexicon='tts/kokoro-multi-lang-v1_0/lexicon-us-en.txt'),num_threads=4))
    tts=sherpa_onnx.OfflineTts(c); out=[];T={};t=.35;SR=24000
    out.append(np.zeros(int(t*SR)))
    for i,v,sp,p,x in L:
        a=np.array(tts.generate(x,sid=v,speed=sp*1.17).samples)
        if v==K: a=resample(a,int(len(a)*1.16))   # deeper king
        k=np.where(abs(a)>.012)[0]; a=a[max(0,k[0]-400):k[-1]+900]
        a=a/abs(a).max()*.8; a[-300:]*=np.linspace(1,0,300)
        T[i]=[round(t,3),round(t+len(a)/SR,3)]
        out+=[a,np.zeros(int(p*.9*SR))]; t+=(len(a)+int(p*.9*SR))/SR
    T['end']=t; sf.write('work/voice.wav',np.concatenate(out),SR); json.dump(T,open('work/timing.json','w'))
    print(t,T)
