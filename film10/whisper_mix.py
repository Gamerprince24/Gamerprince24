# the whisper a little nearer: its own voice over its own mix, only while it speaks
import wave,numpy as np
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
def L(f):
    w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32).reshape(-1,w.getnchannels())/32768,w.getframerate()
M,sr=L('w10/mix.wav'); v,r=L('run10/W/voice.wav'); v=resample_poly(v[:,0],sr//300,r//300); v=np.pad(v,(0,max(0,len(M)-len(v))))[:len(M)]
a,b=102.80,107.30; t=np.arange(len(M))/sr; e=np.clip(np.minimum((t-a)/.25,(b-t)/.25),0,1)[:,None]
m=WhisperModel('ear/ws',device='cpu',compute_type='int8',cpu_threads=4)
def hear(x): s,_=m.transcribe(resample_poly(x,1,3).astype(np.float32),language='en',beam_size=5,condition_on_previous_text=False); return ' '.join(q.text for q in s)
i,j=int(a*sr),int((b+.3)*sr); print('dry',hear(v[i:j]),'rms v',np.sqrt((v[i:j]**2).mean()),'mix',np.sqrt((M[i:j]**2).mean()))
best=None
for lo,g in((.45,.75),(.4,.8),(.3,.8),(.2,.85)):
    X=M*(1-e*(1-lo))+v[:,None]*e*g; print(lo,g,hear(X[i:j].mean(1)),'peak',round(float(np.abs(X[i:j]).max()),2),'rms',round(float(np.sqrt((X[i:j]**2).mean())),3))
    wave_=(np.clip(X,-.999,.999)*32767).astype(np.int16); w=wave.open(f'look/mx{int(lo*100)}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(wave_.tobytes()); w.close()
