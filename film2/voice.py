"""HE PAID EVERYONE TO FALL: acted lines. Each line has a feeling (pitch, liveliness, pace, loudness) and human noises (breath, sigh,
laugh); many takes are spoken, only takes with every word right may win, and the one closest to the feeling does.
-> $WORK/voice.wav + timing.json + env.npy. `voice.py redo ID` re-acts one untagged line in place. Run from the folder holding tts/ and asr/."""
import sherpa_onnx as so,numpy as np,json,os,sys,re,glob,soundfile as sf
from scipy.signal import resample_poly
W=os.environ.get('WORK','.'); SR=44100; ME,MAYOR,KING=5,6,9; BASE={ME:141,MAYOR:98,KING:112}; TAKES=7
L=[ # voice, pace, loudness, (pitch in semitones from normal, liveliness), [(id, words, silence after)]
(ME,.93,.85,(-1.5,4),[('town',"<breath> In this town...",.45),('aura',"aura is everything.",.6)]),                 # a secret being shared
(ME,1.0,1.05,(1.5,6),[('gold',"The Mayor had gold aura...",.4),('legend',"Legendary!",.65)]),                          # awe
(ME,1.0,1.0,(0,5.5),[('stomp',"Every time he stomped...",.6),('fell',"everyone fell.",.6)]),                         # tension, then flat
(ME,1.02,1.0,(2,6.5),[('guards',"Guards!",.3),('baker',"Baker!",.35),('bully',"Even the Bully?!",.6)]),               # can't believe it
(ME,.9,.85,(-1.5,4.5),[('every',"Everyone...",.6),('except',"except me.",.85)]),                                       # smug, quiet
(MAYOR,1.03,1.25,(4,7),[('why',"Why are you still standing?!",.8)]),                                                   # furious
(ME,.92,.85,(-2,3.5),[('because',"<sigh> Because...",.5),('pay',"you didn't pay me.",.45)]),                          # bored
(ME,.85,.6,(-3,2),[('silence',"Silence.",1.5)]),                                                                         # nearly whispered
(MAYOR,1.0,1.15,(5,7),[('what',"What?!",.5)]),                                                                          # caught
(ME,.93,.9,(-1,4),[('ten',"Ten gold.",.4),('fall',"You pay them... to fall.",.5)]),                                    # knows everything
(MAYOR,1.0,1.1,(4,7),[('ha',"<laugh> Ha ha ha ha!",.05)]),
(ME,1.0,.85,(-1,4),[('laugh',"The Mayor laughed.",.25)]),
(MAYOR,.88,.95,(0,6),[('you',"And you?",.6)]),                                                                           # sly
(ME,.88,.9,(-2,4.5),[('him',"<breath> I pay him...",.5),('stand',"to stay standing.",.7)]),                            # the bomb, softly
(ME,.95,.8,(-1.5,4),[('point',"I pointed at the Shadow King.",.6)]),                                                    # hushed
(ME,1.04,1.0,(2,6),[('shaking',"The King was shaking!",.45),('cracks',"Cracks spread under his feet!",.55)]),          # afraid
(ME,.9,.95,(-.5,5.5),[('if',"<breath> If he falls...",.55),('breaks',"the whole town breaks.",.7)]),                   # grave
(ME,1.03,.9,(0,4.5),[('back',"The Mayor stepped back.",.2)]),
(MAYOR,1.08,1.35,(6,7.5),[('keep',"Then keep paying him!!",.75)]),                                                       # panic
(ME,.92,.85,(-1.5,4),[('look1',"I looked at the King.",.6),('look2',"He looked at me.",.85)]),                         # slow
(KING,.95,1.0,(-1,5),[('raise',"<sigh> I want a raise.",2.6)]),                                                          # exhausted giant
]
def model():
    d=glob.glob('tts/st/*supertonic-3*')[0]+'/'; f=lambda k:d+next(x for x in os.listdir(d) if k in x)
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=f('duration'),text_encoder=f('text_enc'),vector_estimator=f('vector'),vocoder=f('vocoder'),tts_json=f('tts.json'),unicode_indexer=f('unicode'),voice_style=f('voice')),num_threads=1)))
def words(x): return re.sub(r"<\w+>|[^a-z' ]"," ",x.lower()).split()
def ears():   # -> [(word, start second)]
    d=glob.glob('asr/sherpa*v2-int8')[0]; r=so.OfflineRecognizer.from_transducer(encoder=d+'/encoder.int8.onnx',decoder=d+'/decoder.int8.onnx',joiner=d+'/joiner.int8.onnx',tokens=d+'/tokens.txt',model_type='nemo_transducer',num_threads=1)
    def hear(a):
        s=r.create_stream(); s.accept_waveform(16000,np.pad(resample_poly(a,160,441),(4000,8000)).astype(np.float32)); r.decode_stream(s); o=[]
        for k,t in zip(s.result.tokens,s.result.timestamps):
            if k[:1] in ' ▁' or not o: o.append([k.strip(' ▁'),t-.25])
            else: o[-1][0]+=k
        return [(words(w)[0],t) for w,t in o if words(w)]
    return hear
def start():
    global tts,hear; tts,hear=model(),ears()
def say(v,x,pace,steps=14): c=so.GenerationConfig(); c.sid=v; c.speed=pace; c.num_steps=steps; c.extra={'lang':'en'}; return np.array(tts.generate(x,c).samples,float)
def cut(a,ph,h):   # sample ranges of the phrases plus where each one's first word starts; None if any word is wrong
    want=[words(p) for _,p,_ in ph]; H=441; e=np.sqrt(np.convolve(a**2,np.ones(882)/882,'same')[::H]); on=np.where(e>.03*e.max())[0]; first,last=on[0],on[-1]
    if '<laugh>' in ph[0][1]: return [(max(0,first*H-900),min(len(a),last*H+2600),first*H)]
    if [w for w,_ in h]!=sum(want,[]): return None
    ed=[first]; n=0; st=[]
    for i,w in enumerate(want):
        s=int(h[n][1]*100); lo=max(first,s-12); st.append(min(lo if n else s,last)); n+=len(w)
        if i==len(want)-1: break
        p,q=int(h[n-1][1]*100)+6,int(h[n][1]*100)+8; quiet=e[p:q]<.05*e.max(); run=best=0; end=p
        for k,z in enumerate(quiet):
            run=run+1 if z else 0
            if run>best: best,end=run,p+k+1
        if best<4: return None
        ed+=[end-best,end]
    ed.append(last); o=[(max(0,ed[2*i]*H-900),min(len(a),ed[2*i+1]*H+2400),max(st[i],ed[2*i])*H if i==0 else ed[2*i]*H) for i in range(len(ph))]
    return o if all(j-i>SR*.2 for i,j,_ in o) else None
def act(l):
    import pyworld as pw
    v,pace,vol,(up,live),ph=l; x=' '.join(p for _,p,_ in ph); best=None; ok=0
    for k in range(TAKES*3):
        if ok>=TAKES: break
        a=say(v,x,pace*1.05); pc=cut(a,ph,hear(a))
        if pc is None: continue
        ok+=1; f,_=pw.dio(a,SR,f0_floor=60,f0_ceil=450); f=f[f>0]; sd=12*np.std(np.log2(f)); lv=12*np.log2(np.median(f)/BASE[v]); s=-abs(lv-up)*.7-abs(sd-live)*.5
        if best is None or s>best[0]: best=(s,a,pc,lv,sd)
    print('%-58s'%x,'NO TAKE' if best is None else 'pitch %+.1f (want %+.1f) lively %.1f, %d good takes'%(best[3],up,best[4],ok),flush=True); return best
def shape(l,b):   # -> [(id, audio, first word at, pause)]
    (v,pace,vol,(up,live),ph),(s,a,pc,lv,sd)=l,b; m=round(100*2**(np.clip((up-lv)*.35,-.8,.8)/12))-9*(v==KING)   # what the take lacks: under a semitone of tape-style pitch; the giant sits lower
    if m!=100: a=resample_poly(a,100,m); pc=[tuple(q*100//m for q in z) for z in pc]
    a=a/np.sqrt((a[abs(a)>.03*abs(a).max()]**2).mean())*.12*vol; o=[]
    for (id,_,p),(i,j,w) in zip(ph,pc): y=a[i:j].copy(); y[:400]*=np.linspace(0,1,400); y[-1500:]*=np.linspace(1,0,1500); o.append((id,y,max(0,w-i)/SR,p*.93))
    return o
def save(out,T):
    talk=sum(b-a for k,(a,b) in((k,v) for k,v in T.items() if k!='end')); sf.write(W+'/voice.wav',out,SR); json.dump(T,open(W+'/timing.json','w')); h=SR//60; env=np.sqrt(np.convolve(out**2,np.ones(h*2)/(h*2),'same')[::h]); np.save(W+'/env.npy',(env/np.percentile(env,97)).clip(0,1).astype(np.float32)); print('length %.1f s, talking %.0f%%'%(T['end'],100*talk/T['end']))
if __name__=='__main__' and sys.argv[1:2]==['redo']:
    start(); T=json.load(open(W+'/timing.json')); out,_=sf.read(W+'/voice.wav'); l=next(l for l in L if any(p[0]==sys.argv[2] for p in l[4])); ids=[p[0] for p in l[4]]; a,b=T[ids[0]][0]-.02,T[ids[-1]][1]+.04; ref=np.sqrt((out[int(a*SR):int(b*SR)]**2).mean())
    P=shape(l,act(l)); new=np.concatenate([np.concatenate([y,np.zeros(int(p*SR)*(i<len(P)-1))]) for i,(_,y,_,p) in enumerate(P)]); print([w for w,_ in hear(new)]); new*=ref/np.sqrt((new**2).mean()); d=len(new)/SR-(b-a); t=a; N_={}
    for id,y,w,p in P: N_[id]=[round(t+w,3),round(t+len(y)/SR-.04,3)]; t+=len(y)/SR+p
    save(np.concatenate([out[:int(a*SR)],new,out[int(b*SR):]]),{k:N_.get(k) or (round(v+d,3) if k=='end' else [round(x+d*(v[0]>a),3) for x in v]) for k,v in T.items()})
elif __name__=='__main__':
    from multiprocessing import get_context
    T={}; t=.35; out=np.zeros(SR*90)
    with get_context('spawn').Pool(4,start) as p: R=p.map(act,L,1)
    for l,b in zip(L,R):
        for id,y,w,p in shape(l,b): o=int(t*SR); out[o:o+len(y)]+=y; T[id]=[round(t+w,3),round(t+len(y)/SR-.04,3)]; t+=len(y)/SR+p
    T['end']=round(t,3); out=np.tanh(out[:int(t*SR)]*1.5)/1.5; save(out*.89/abs(out).max(),T)
