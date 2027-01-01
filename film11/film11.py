"""FALLEN STAR, Episode 6: The Forgotten War. Shot by shot. film11.py render OUT START END STEP [scale%] | film11.py times OUT t,t,t [scale%] | film11.py plan
Effects, moods and helpers are the earlier episodes' own: the first part of film6.py is run here on the new places; fx11.py is what heaven, the Seven and the First Creation needed, shots11.py is the story."""
import os,sys; F_=os.path.dirname(os.path.abspath(__file__)); F6_=F_+'/../film6'; F8_=F_+'/../film8'; F9_=F_+'/../film9'; F10_=F_+'/../film10'; sys.path[:0]=[F_,F10_,F9_,F8_,F6_]
_s6=open(F6_+'/film6.py').read().split("exec(open(F_+'/shots6.py').read())")[0]
class _Any(dict):   # older cues, which this story does not have
    def __missing__(s,k): return (1e6,1e6)
sys.path[:0]=[F_+'/../film5',F_+'/../film4']; import stage; stage.T=_Any(stage.T); import cast5,cast8,cast9,cast11
def _rep(s,*p):
    for a,b in p: assert a in s,a; s=s.replace(a,b)
    return s
exec(compile(_rep(_s6,("'from world6 import *'","'from world11 import *'"),("'build5()','build6()')","'build5()','build11()').replace(\"assert len(TR)==len(MV['wtrees'])>50\",'0').replace('cast5.hero()','cast9.traveller()')")),'film6.py','exec'),globals())
def borrow_(path,*names):   # helpers of an older episode, taken as they are
    L=open(path).read().split('\n')
    for n in names:
        i=next(k for k,l in enumerate(L) if l.startswith(n)); j=i+1
        while j<len(L) and L[j].startswith(' '): j+=1
        exec(compile('\n'.join(L[i:j]),path,'exec'),globals())
borrow_(F8_+'/film8.py','def ap','class Hex','STP=','def stepmark','def sharp','def floorbolts','def soft'); HT.clear(); BEATS.clear()
from world11 import RELIC,SYMB,GIANT,PL7,SEAT7,CR7,LZ,_img
from world10 import TY,TZ,DY
def purge(rigs,objs):   # nobody from the old stories is in this one: what is not drawn costs nothing
    for r in rigs: CASTL.remove(r); [bpy.data.objects.remove(c,do_unlink=True) for c in list(r.children)]; bpy.data.objects.remove(r,do_unlink=True)
    for o in objs: o in FX and FX.remove(o); [l.remove(o) for l in SETS.values() if o in l]; bpy.data.objects.remove(o,do_unlink=True)
purge([LY,SO,*VI],[WSO.o,RBL,CRA])
# ================================================================ who is in this one
VK=cast(cast9.varkaz(),2.05,1.22); VK['ax']=1.68; CRW=cast9.crown(); KB=cast9.greatsword()
_f=cast11.first(); FA,FMK,FCK=cast(_f[0],1.45,1.),_f[1],_f[2]; FA['ax']=KA['ax']
VA=cast(cast11.valerion(),1.52,.90); EL=cast(cast11.elyndra(),1.42,.80); TH=cast(cast11.thael(),1.66,1.22); OR_=cast(cast11.orion(),1.54,.98); MAL=cast(cast8.malachor(),1.62,1.2); MAL['ax']=1.66
SEVEN=(SE,AZ,VA,EL,MAL,TH,OR_)   # in the order of ARCH
_I=lambda n:bpy.data.materials[n].node_tree.nodes['Principled BSDF'].inputs; VEYE=_I('v_eyelit'); VMOL=_I('v_molten'); VCAP=bpy.data.materials['v_cape']
RF4=Tongues('FireCrown',22,REDF,2.2); RF5=Tongues('FireBraziers',60,((.55,.03,.004),(1,.16,.015),(1,.66,.22)),2.1)
DK=None; exec(open(F9_+'/moods9.py').read()); borrow_(F9_+'/shots9.py','RS=','LOOKU=','WARY=','SHIELD=','HANDUP=','BACKOFF=','SITK0=','SITK1=','KSTAND=','KLEAN=','def crv','def ei','VS=','def king','def court')
borrow_(F10_+'/fx10.py','IRM=','def iris','def _guards','_guards()','def hall_10')
_iris=iris
def iris(g):   # deeper gold than last time: the last push goes right up to this eye
    _iris(g)
    for m,(c,e) in zip(IRM,IR0): I=m.node_tree.nodes['Principled BSDF'].inputs; I['Emission Color'].default_value=(*mix(c,(1,.33,.015) if m.name[0]=='i' else (1,.50,.05),g),1); I['Emission Strength'].default_value=e*(1-g)+.75*g
exec(open(F_+'/fx11.py').read())
clear5=lambda i:set()   # every camera of this story was walked by hand
stage.clear_lens=cull_
exec(open(os.environ.get('SHOTS11',F_+'/shots11.py')).read())
INK={}
for t,s,n in[(h if len(h)==3 else (*h,3)) for h in HT.values()]:
    f0=int(math.ceil(t*FPS-1e-6)); INK.update({f0+j:(s,j,n) for j in range(n)})
if __name__=='__main__':
    'TEST' in os.environ or json.dump(dict(ink=INK,hits={k:(v[0],v[2] if len(v)==3 else 3) for k,v in HT.items()},shots=[(round(a,3),f.__name__) for a,f in SH],beats=BEATS,marks=MARKS_T),open(W+'/plan.json','w'))
    # same picture, less waiting: solid things need no see-through test in the shadow pass, flames throw no shadow, nothing needs a shadow finer than a centimetre
    bpy.data.objects['Sun'].data.shadow_maximum_resolution=.01; clear_=lambda m:not m.node_tree or any(n.type in('BSDF_TRANSPARENT','GROUP','BSDF_GLASS') or n.type=='BSDF_PRINCIPLED' and (n.inputs['Alpha'].is_linked or n.inputs['Alpha'].default_value<1) for n in m.node_tree.nodes)
    for m in bpy.data.materials: m.use_transparent_shadow=m.use_transparent_shadow and clear_(m)
    if sys.argv[1:2]!=['plan']: main([(a,f) for a,f in SH],[a for a,_ in SH]+[END],INK)
