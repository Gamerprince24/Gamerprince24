"""FALLEN STAR, Episode 4: The Gate to Hell. Shot by shot. film9.py render OUT START END STEP [scale%] | film9.py times OUT t,t,t [scale%] | film9.py plan
Effects, moods and helpers are the earlier episodes' own: the first part of film6.py is run here on the new places; shots9.py is the story."""
import os,sys; F_=os.path.dirname(os.path.abspath(__file__)); F6_=F_+'/../film6'; F8_=F_+'/../film8'; sys.path[:0]=[F_,F8_,F6_]
_s6=open(F6_+'/film6.py').read().split("exec(open(F_+'/shots6.py').read())")[0]
class _Any(dict):   # older cues, which this story does not have
    def __missing__(s,k): return (1e6,1e6)
sys.path[:0]=[F_+'/../film5',F_+'/../film4']; import stage; stage.T=_Any(stage.T); import cast9
def _rep(s,*p):
    for a,b in p: assert a in s,a; s=s.replace(a,b)
    return s
exec(compile(_rep(_s6,("'from world6 import *'","'from world9 import *'"),("'build5()','build6()')","'build5()','build9()').replace(\"assert len(TR)==len(MV['wtrees'])>50\",'0').replace('cast5.hero()','cast9.traveller()')")),'film6.py','exec'),globals())
def borrow_(path,*names):   # helpers of an older episode, taken as they are
    L=open(path).read().split('\n')
    for n in names:
        i=next(k for k,l in enumerate(L) if l.startswith(n)); j=i+1
        while j<len(L) and L[j].startswith(' '): j+=1
        exec(compile('\n'.join(L[i:j]),path,'exec'),globals())
borrow('SEAT='); borrow_(F6_+'/shots6.py','def kneeler'); borrow_(F8_+'/film8.py','def ap','class Hex','STP=','def stepmark','def sharp','def floorbolts','def soft'); HT.clear(); BEATS.clear()
from world9 import SEA9,FY,TY,TZ,GY,GZ,tunp,th
# ---- nobody from the old stories is in this one: what is not drawn costs nothing
def purge(rigs,objs):
    for r in rigs: CASTL.remove(r); [bpy.data.objects.remove(c,do_unlink=True) for c in list(r.children)]; bpy.data.objects.remove(r,do_unlink=True)
    for o in objs: o in FX and FX.remove(o); [l.remove(o) for l in SETS.values() if o in l]; bpy.data.objects.remove(o,do_unlink=True)
purge([LY,SO,SE,AZ,*VI],[w.o for w in [WSO,*WZ]]+[WB,RBL,_s,CRA])
# ================================================================ who is new
VK=cast(cast9.varkaz(),2.05,1.22); VK['ax']=1.68; CP=cast(cast9.captain(),1.28,1.14); MS=cast(cast9.messenger(),.80,.86); SD=[cast(cast9.soldier9(i),q[1],q[2]) for i,q in enumerate(cast9.SOLD)]
CRW=cast9.crown(); KB=cast9.greatsword(); DK=cast9.Drakes()
for _n in('v_cape','q_cape','Eld_cape','Syx_cape','Moru_cape'): assert _n in bpy.data.materials,_n
VEYE=bpy.data.materials['v_eyelit'].node_tree.nodes['Principled BSDF'].inputs; VMOL=bpy.data.materials['v_molten'].node_tree.nodes['Principled BSDF'].inputs; VCAP=bpy.data.materials['v_cape']
RF4=Tongues('FireCrown',22,REDF,2.2); RF5=Tongues('FireBraziers',60,((.55,.03,.004),(1,.16,.015),(1,.66,.22)),2.1)
AV=Aura('AuraAbyss',(.70,.006,.010),(1,.16,.03),1.8); AVD=Aura('AuraShade',(.030,.004,.010),(.35,.010,.016),1.0,2.4,9.6)
HX=Hex(); SAB=[Seal('SAbyss%d'%i,sg+'abyss.png',(1,.045,.008),1.8) for i in range(3)]; SSY=[Seal('SSymbol%d'%i,sg+'symbol.png',(1,.60,.14),2.6) for i in range(3)]; [setm(q.m,core=(1,.30,.05)) for q in SAB]
RV=Ribbon('TrailViolet',20,34,(.42,.05,.95),2.4,1,(.95,.70,1)); PV=Puffs('SmokeViolet',28,((.05,.010,.10),(.20,.035,.36),(.62,.18,.86)),1.3); MV9=Motes('MViolet',90,(.62,.20,1)); GCL=Solid('OrbClash','orb',(1,.30,.05),(1,1,1),3.2); DV=Solid('DomeAbyss','dome',(.85,.010,.012),(1,.24,.05),2.0)
for _p in(PU,P2,PD): _p.cols=((.040,.016,.022),(.17,.080,.085),(.46,.25,.21))   # dust, in a red light
exec(open(F_+'/moods9.py').read())
clear5=lambda i:set()   # every camera of this story was walked by hand
stage.clear_lens=cull_
exec(open(F_+'/shots9.py').read())
INK={}
for t,s,n in[(h if len(h)==3 else (*h,3)) for h in HT.values()]:
    f0=int(math.ceil(t*FPS-1e-6)); INK.update({f0+j:(s,j,n) for j in range(n)})
if __name__=='__main__':
    json.dump(dict(ink=INK,hits={k:(v[0],v[2] if len(v)==3 else 3) for k,v in HT.items()},shots=[(round(a,3),f.__name__) for a,f in SH],beats=BEATS,marks=MARKS_T),open(W+'/plan.json','w'))
    # same picture, less waiting: solid things need no see-through test in the shadow pass, flames throw no shadow, nothing needs a shadow finer than a centimetre
    bpy.data.objects['Sun'].data.shadow_maximum_resolution=.01; clear_=lambda m:not m.node_tree or any(n.type in('BSDF_TRANSPARENT','GROUP','BSDF_GLASS') or n.type=='BSDF_PRINCIPLED' and (n.inputs['Alpha'].is_linked or n.inputs['Alpha'].default_value<1) for n in m.node_tree.nodes)
    for m in bpy.data.materials: m.use_transparent_shadow=m.use_transparent_shadow and clear_(m)
    if sys.argv[1:2]!=['plan']: main([(a,f) for a,f in SH],[a for a,_ in SH]+[END],INK)
