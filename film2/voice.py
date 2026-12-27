"""HE PAID EVERYONE TO FALL: acted takes (takes/*.mp3, Fish Audio drama-3) cut into phrases and laid out with the pauses.
-> $WORK/voice.wav + timing.json + env.npy"""
TEMPO,GAP=1.25,.57   # the takes are read slowly: brought to a 50 s short without touching the pitch
import numpy as np,json,os,subprocess,soundfile as sf
W=os.environ.get('WORK','.'); SR=44100; ME,MAYOR,KING='me','mayor','king'
L=[ # id, who, words, take, from, to, loudness, silence after
('town',ME,"In this town...",'f1',.10,.96,.85,.45),('aura',ME,"aura is everything.",'f1',1.68,3.18,.85,.55),
('gold',ME,"The Mayor had gold aura...",'f1',4.14,6.12,1,.35),('legend',ME,"Legendary!",'f1',6.52,7.62,1.1,.6),
('stomp',ME,"Every time he stomped...",'f1',8.30,10.02,1,.5),('fell',ME,"everyone fell.",'f1',10.54,11.80,.95,.55),
('guards',ME,"Guards!",'f2',.10,.68,1.05,.3),('baker',ME,"Baker!",'f2',1.18,1.68,1.05,.35),('bully',ME,"Even the Bully?!",'f2',2.26,3.40,1.05,.55),
('every',ME,"Everyone...",'f2',4.40,5.14,.9,.55),('except',ME,"except me.",'f2',6.20,7.18,.9,.8),
('why',MAYOR,"Why are you still standing?!",'m1',.10,2.92,1.25,.7),
('because',ME,"Because...",'f2',8.34,9.10,.9,.45),('pay',ME,"you didn't pay me.",'f2',10.04,11.08,.9,.45),
('silence',ME,"Silence.",'f2',12.34,13.32,.6,1.3),
('what',MAYOR,"What?!",'m1',4.20,4.98,1.15,.5),
('ten',ME,"Ten gold.",'f3',.10,.74,.95,.4),('fall',ME,"You pay them... to fall.",'f3',1.24,2.92,.95,.5),
('ha',MAYOR,"",'m2',.10,1.95,1.05,.05),('laugh',ME,"The Mayor laughed.",'f3',3.70,4.78,.9,.25),
('you',MAYOR,"And you?",'m2',2.55,3.84,1,.55),
('him',ME,"I pay him...",'f3',5.48,6.54,.95,.45),('stand',ME,"to stay standing.",'f3',6.94,8.20,.95,.65),
('point',ME,"I pointed at the Shadow King.",'f3',8.80,10.50,.85,.55),
('shaking',ME,"The King was shaking!",'f4',.10,1.18,1,.4),('cracks',ME,"Cracks spread under his feet!",'f4',1.66,3.36,1,.5),
('if',ME,"If he falls...",'f4',4.10,5.12,.95,.5),('breaks',ME,"the whole town breaks.",'f4',5.54,7.30,1,.6),
('back',ME,"The Mayor stepped back.",'f4',8.18,9.50,.95,.2),
('keep',MAYOR,"Then keep paying him!",'m',9.05,11.26,1.3,.7),
('look1',ME,"I looked at the King.",'f4',10.16,11.22,.85,.55),('look2',ME,"He looked at me.",'f4',11.86,12.80,.85,.75),
('raise',KING,"I want a raise.",'k',.04,3.36,1,2.1)]
def squeeze(y,keep=.16):   # long holes inside a phrase shrink to a breath
    h=441; e=np.sqrt(np.convolve(y**2,np.ones(882)/882,'same')[::h]); q=e<.02*e.max(); out=[]; i=0; n=len(q); f=np.linspace(0,1,220)
    while i<n:
        j=i
        while j<n and q[j]==q[i]: j+=1
        if q[i] and 0<i and j<n and (j-i)*h>keep*SR: k=int(keep*SR/2); a,b=y[i*h:i*h+k].copy(),y[j*h-k:j*h].copy(); a[-220:]*=f[::-1]; b[:220]*=f; out+=[a,b]
        else: out.append(y[i*h:j*h] if j<n else y[i*h:])
        i=j
    return np.concatenate(out)
if __name__=='__main__':
    D=os.path.dirname(os.path.abspath(__file__))+'/takes/'; A={}; T={}; t=.35; out=np.zeros(SR*90)
    for id,who,_,k,a,b,vol,gap in L:
        if k not in A: A[k]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','mp3','-i',D+k+'.mp3','-af','atempo=%s'%TEMPO,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)   # -f mp3: the ID3 header confuses the probe
        y=A[k][max(0,int((a/TEMPO-.03)*SR)):int((b/TEMPO+.09)*SR)].astype(float); y=squeeze(y); y[:800]*=np.linspace(0,1,800); y[-3000:]*=np.linspace(1,0,3000); y*=.12*vol/np.sqrt((y[abs(y)>.03*abs(y).max()]**2).mean())
        o=int(t*SR); out[o:o+len(y)]+=y; T[id]=[round(t+.03,3),round(t+len(y)/SR-.08,3)]; t+=len(y)/SR+(gap*GAP if id!='raise' else gap)
    T['end']=round(t,3); out=np.tanh(out[:int(t*SR)]*1.5)/1.5; out*=.89/abs(out).max(); h=SR//60; env=np.sqrt(np.convolve(out**2,np.ones(h*2)/(h*2),'same')[::h])
    sf.write(W+'/voice.wav',out,SR); json.dump(T,open(W+'/timing.json','w')); np.save(W+'/env.npy',(env/np.percentile(env,97)).clip(0,1).astype(np.float32)); print('length %.1f s'%t)
