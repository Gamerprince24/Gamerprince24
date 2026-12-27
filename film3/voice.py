"""THE SHADOW KING CHOSE ME: acted takes (takes/*.mp3, Fish Audio drama-3) cut into phrases and laid out with the pauses.
The Shadow King is the hero twenty years on, so he is the hero's own voice, pitched down. -> $WORK/voice.wav + timing.json + env.npy"""
TEMPO,LEN=1.36,120.   # speed of the takes (pitch untouched); the silences stretch to fill exactly two minutes
import numpy as np,json,os,subprocess,soundfile as sf
W=os.environ.get('WORK','.'); SR=44100; ME,KING,JAKE='me','king','jake'
L=[ # id, who, words, take, from, to, loudness, silence after
('town',ME,"In this town...",'n1',.08,1.06,.9,.3),('hundred',ME,"every hundred years...",'n1',1.72,3.54,.9,.3),('chooses',ME,"the Shadow King chooses one kid.",'n1',4.10,6.97,.95,.45),
('strong',ME,"The strongest kid.",'n1',7.62,9.66,.9,.35),('takes',ME,"And takes his power... so the town can survive.",'n1',10.46,14.96,.95,.55),
('mayor',ME,"The Mayor had gold aura.",'n2',.09,1.73,1,.8),('jake',ME,"Jake had red flames!",'n2',2.25,4.00,1.05,.8),('baker',ME,"Even the Baker had blue sparks.",'n2',4.58,6.93,1,.8),
('me',ME,"Me?",'n2',7.57,7.98,.9,.8),('nothing',ME,"I had nothing.",'n2',8.82,9.66,.85,.7),('laughed',ME,"Everybody laughed.",'n2',10.41,11.51,.9,.1),
('ha',JAKE,"",'j1',.09,1.04,.9,.0),('kid',JAKE,"Powerless kid!",'j1',1.05,2.99,1,1.2),
('then',ME,"Then...",'n3',.08,.48,.85,.6),('red',ME,"the sky turned red.",'n3',1.05,2.86,.95,1.0),('clock',ME,"The clock stopped.",'n3',3.80,5.29,.95,1.3),
('king',ME,"The Shadow King...",'n3',6.30,7.74,.95,1.9),('landed',ME,"landed in the plaza!",'n3',7.80,9.78,1.05,3.5),
('ignored',ME,"He ignored the Mayor.",'n3',10.49,12.20,.9,.75),('ignored2',ME,"Ignored Jake.",'n3',12.74,14.24,.9,.65),('walked',ME,"And walked straight to me.",'n3',14.87,17.53,.85,.9),
('finally',KING,"Finally.",'k1',.07,.78,1.1,.6),('found',KING,"I found you.",'k1',1.71,2.72,1.1,.6),
('ran',ME,"I ran!",'n4',.13,.79,1.05,1.7),('caught',ME,"He caught me!",'n4',1.35,2.17,1.05,.8),('why',ME,"Why me?! I'm the weakest!",'n4',2.55,4.95,1.1,.8),
('punched',ME,"He punched!",'n4',5.42,6.48,1.05,.35),('blocked',ME,"I blocked!",'n4',6.58,7.58,1.05,1.0),('cracked',ME,"And his mask cracked.",'n4',8.06,9.71,.95,.75),
('light',ME,"Light came out...",'n4',10.21,11.47,.85,.7),('fell',ME,"and the mask fell.",'n4',11.90,13.42,.9,1.3),
('face',ME,"The face... was mine.",'n5',.04,2.04,.85,.55),('older',ME,"Older.",'n5',2.66,3.26,.85,.55),('scar',ME,"A scar.",'n5',3.79,4.69,.85,.45),('cross',ME,"The same cross.",'n5',5.01,6.55,.85,.9),
('imyou',KING,"I'm you.",'k2',.09,.73,1,.55),('twenty',KING,"Twenty years from now.",'k2',1.40,2.70,.95,.8),('future',KING,"In the future, you get power.",'k2',3.60,5.71,1,.4),
('save',KING,"You try to save the town.",'k2',6.19,7.66,1,.6),('destroy',KING,"But you destroy it instead.",'k2',8.29,10.08,1,.9),('dies',KING,"Everyone dies... because of you.",'k2',11.09,13.74,1,1.0),
('kill',KING,"I came back to kill you... before you become me.",'k3',.08,4.10,1,.7),
('shook',ME,"I shook.",'n5',7.47,8.32,.85,.6),('crying',ME,"Then why are you crying?",'n5',9.22,10.95,.95,1.0),('stopped',ME,"Future me... stopped.",'n5',12.04,13.97,.85,.7),
('lives',KING,"If I kill you, the town lives.",'k3',6.18,9.56,.95,.4),('loop',KING,"If I don't... the loop repeats.",'k3',10.61,13.96,.95,.6),
('stood',ME,"I stood.",'n6',.10,.60,.95,.45),('keep',ME,"Then I won't keep the power.",'n6',1.45,3.00,1,.4),('give',ME,"I'll give it to everyone!",'n6',3.78,5.40,1.15,.55),
('exploded',ME,"White aura exploded!",'n6',6.31,8.28,1.1,.5),('flew',ME,"Light flew to the Mayor...",'n6',8.87,10.48,1.05,.15),('fjake',ME,"Jake...",'n6',10.94,11.30,1.05,.25),('fbaker',ME,"the Baker...",'n6',11.68,12.45,1.05,.2),('whole',ME,"the whole town!",'n6',12.71,13.95,1.1,.6),
('faded',ME,"Future me faded into particles... smiling.",'n7',.07,3.02,.9,.3),('changed',KING,"You changed it.",'k3',15.55,17.0,.95,.6),
('lit',ME,"The town lit again.",'n7',3.85,5.10,.95,.35),('moved',ME,"The clock moved.",'n7',5.62,6.62,.95,.7),
('mirror',ME,"Then... the mirror in the fountain.",'n7',7.80,9.95,.9,.55),('appeared',ME,"A scar appeared on my face.",'n7',10.90,13.26,.9,.5),('same',ME,"The same scar.",'n7',13.92,15.18,.85,.7),('again',ME,"The clock stopped again.",'n7',16.0,17.64,.85,1.4)]
def take(k):   # the older self: lower and larger; behind the mask also an octave-down shadow
    af='atempo=%s'%TEMPO
    if k[0]=='k': af+=',rubberband=pitch=.86' if k!='k1' else ',asplit[a][b];[a]rubberband=pitch=.80[a];[b]rubberband=pitch=.5,lowpass=900,volume=.7[b];[a][b]amix=2:normalize=0'
    D=os.path.dirname(os.path.abspath(__file__))+'/takes/'
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','mp3','-i',D+k+'.mp3','-filter_complex',af,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
if __name__=='__main__':
    A={k:take(k) for k in{l[3] for l in L}}; Y=[]
    for id,who,_,k,a,b,vol,gap in L:
        y=A[k][max(0,int((a/TEMPO-.04)*SR)):int((b/TEMPO+.09)*SR)].astype(float); y[:800]*=np.linspace(0,1,800); y[-3000:]*=np.linspace(1,0,3000); Y.append(y*.12*vol/np.sqrt((y[abs(y)>.03*abs(y).max()]**2).mean()))
    say=sum(map(len,Y))/SR; G=(LEN-.4-say)/sum(l[7] for l in L); assert .75<G<1.3,G
    T={}; t=.4; out=np.zeros(int(SR*(LEN+1)))
    for (id,*_,gap),y in zip(L,Y): o=int(t*SR); out[o:o+len(y)]+=y; T[id]=[round(t+.04,3),round(t+len(y)/SR-.08,3)]; t+=len(y)/SR+gap*G
    T['end']=LEN; out=np.tanh(out[:int(LEN*SR)]*1.5)/1.5; out*=.89/abs(out).max(); h=SR//60; e=np.sqrt(np.convolve(out**2,np.ones(h*2)/(h*2),'same')[::h])
    sf.write(W+'/voice.wav',out,SR); json.dump(T,open(W+'/timing.json','w')); np.save(W+'/env.npy',(e/np.percentile(e,97)).clip(0,1).astype(np.float32)); print('speech %.1f s, silence x%.2f'%(say,G)); print(' '.join('%s %.1f'%(k,v[0]) for k,v in T.items() if k!='end'))
