"""Episode 2's voice desk with this episode's rooms; the silences are stretched or tightened so that the film ends exactly at script.LENGTH. -> $WORK/voice.wav, timing.json, env.npy"""
import os,sys,importlib.util; D_=os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault('TAKES',D_+'/takes'); sys.path.insert(0,D_)
from script import L,N,LENGTH,FIXED
_s=importlib.util.spec_from_file_location('voice6',D_+'/../film6/voice.py'); v=importlib.util.module_from_spec(_s); _s.loader.exec_module(v); np,json,sf,SR,W=v.np,v.json,v.sf,v.SR,v.W
v.FX.update(aeron=(1,1,1.0,''),narr=(1,1,.92,''),varkaz=(.90,1.06,1.15,'dark'),voice=(.92,1.0,.95,'ghost'),captain=(.95,1.03,1.0,''),messenger=(1.06,1.0,.95,''),guard=(.93,1.03,1.05,''),elder=(.97,1.0,.98,''),scout=(1.0,1.0,.95,''))
def space(id):   # a broken temple under the sky, the mouth of a storm, a cliff in open air, a hall as deep as a mountain
    if id[0]=='n': return .30,.03
    if id=='u2': return 3.0,.38   # it speaks over a storm
    if id[0]=='u': return 4.5,.85
    if id in('c1','m1','v1','v2','v3'): return 3.6,.26
    if id in('k1','k2','k3'): return 2.4,.17
    return 1.8,.11
Y={id:v.take(id,who) for id,who,*_ in[q for q in L if q[0][0]!='@']+[(n[0],'narr') for n in N]}; miss=[k for k,y in Y.items() if y is None]; words={q[0]:(q[2] if q[0][0]!='n' else q[1]) for q in[*L,*N] if q[0][0]!='@'}
for k in miss: Y[k]=np.zeros(int(SR*(.4+.066*len(words[k]))))
say_=sum(len(Y[l[0]])/SR+l[4] for l in L if l[0][0]!='@'); fix=sum(l[1] for l in L if l[0] in FIXED); beats=sum(l[1] for l in L if l[0][0]=='@')-fix; need={m:off+len(Y[i])/SR+.12 for i,_,_,m,off in N}
k=(LENGTH-.4-say_-fix)/beats; low={m for m in need if dict((l[0],l[1]) for l in L if l[0][0]=='@')[m]*k<need[m]}   # a beat with the storyteller in it is never shorter than what he says
B={l[0]:l[1] for l in L if l[0][0]=='@'}; k=(LENGTH-.4-say_-fix-sum(need[m] for m in low))/(beats-sum(B[m] for m in low)); B={m:(b if m in FIXED else need[m] if m in low else b*k) for m,b in B.items()}
T={}; t=0.; P=[]
for l in L:
    if l[0][0]=='@': T[l[0]]=[round(t,3),round(t+B[l[0]],3)]; t+=B[l[0]]; continue
    y=Y[l[0]]; T[l[0]]=[round(t+.03,3),round(t+len(y)/SR-.06,3)]; P.append((t,l[0],y)); t+=len(y)/SR+l[4]
for id,_,_,m,off in N: a,b=T[m]; t0=a+off; e=t0+len(Y[id])/SR; T[id]=[round(t0+.03,3),round(e-.06,3)]; P.append((t0,id,Y[id])); e>b and print('NARRATION RUNS OVER',id,m,round(e-b,2))
T['end']=END=round(t+.4,2); dry=np.zeros(int(SR*(END+6))); wet=dry.copy()
for t0,id,y in P: o=int(t0*SR); dry[o:o+len(y)]+=y; w=v.room(y,*space(id)); wet[o:o+len(w)]+=w[:len(wet)-o]
out=np.tanh(wet[:int(END*SR)]*1.5)/1.5; out*=.89/max(1e-9,abs(out).max()); h=SR//60; e=np.sqrt(np.convolve(dry[:int(END*SR)]**2,np.ones(h*2)/(h*2),'same')[::h])
sf.write(W+'/voice.wav',out,SR); json.dump(T,open(W+'/timing.json','w')); np.save(W+'/env.npy',(e/max(1e-9,np.percentile(e[e>0] if (e>0).any() else e+1,93))).clip(0,1).astype(np.float32))
print('length %.2f s, speech %.1f s, silences x%.2f, held for the storyteller %s, missing %s'%(END,sum(len(y) for y in Y.values())/SR,k,sorted(low),miss))
