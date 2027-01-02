"""FALLEN STAR, Episode 8: War Between Realms. Shot by shot. film13.py render OUT START END STEP [scale%] | film13.py times OUT t,t,t [scale%] | film13.py plan
Effects, moods and helpers are the earlier episodes' own: the first part of film6.py is run here on the new places, then fx11.py (Seraphiel), what is needed of fx10.py and fx12.py (the Fallen); fx13.py is the war between realms, shots13.py is the story."""
import os,sys; F_=os.path.dirname(os.path.abspath(__file__)); F6_=F_+'/../film6'; F8_=F_+'/../film8'; F9_=F_+'/../film9'; F10_=F_+'/../film10'; F11_=F_+'/../film11'; F12_=F_+'/../film12'; sys.path[:0]=[F_,F12_,F11_,F10_,F9_,F8_,F6_]
_s6=open(F6_+'/film6.py').read().split("exec(open(F_+'/shots6.py').read())")[0]
class _Any(dict):   # older cues, which this story does not have
    def __missing__(s,k): return (1e6,1e6)
sys.path[:0]=[F_+'/../film5',F_+'/../film4']; import stage; stage.T=_Any(stage.T); import cast5,cast8,cast9,cast11,cast12,cast13
def _rep(s,*p):
    for a,b in p: assert a in s,a; s=s.replace(a,b)
    return s
import inspect; exec(_rep(inspect.getsource(cast5.soldier),(",(.10,-.33,.13,-.42,.11,-.52))",",)"),("M.box(H(.42,-.606,-.18)","0 and M.box(H(.42,-.606,-.18)"),("M.box(H(-.22,-.606,-.36)","0 and M.box(H(-.22,-.606,-.36)")),cast5.__dict__)   # nobody here still has the wounds of Episode 1
_ly=cast5.lyra; cast5.lyra=lambda:cast13.lyra13(_ly)   # dressed for the road
exec(compile(_rep(_s6,("'from world6 import *'","'from world13 import *'"),("'build5()','build6()')","'build5()','build13()').replace(\"assert len(TR)==len(MV['wtrees'])>50\",'0').replace('cast5.hero()','cast9.traveller()')")),'film6.py','exec'),globals())
def borrow_(path,*names):   # helpers of an older episode, taken as they are
    L=open(path).read().split('\n')
    for n in names:
        i=next(k for k,l in enumerate(L) if l.startswith(n)); j=i+1
        while j<len(L) and L[j].startswith(' '): j+=1
        exec(compile('\n'.join(L[i:j]),path,'exec'),globals())
borrow_(F8_+'/film8.py','def ap','class Hex','STP=','def stepmark','def sharp','def floorbolts','def soft'); HT.clear(); BEATS.clear()
from world11 import PL7,SEAT7,CR7,LZ,_img,SYMB,GIANT
from world10 import TY,TZ,DY
import world13
RELIC=V((0,0,-90)); MV.setdefault('relic',[])
def purge(rigs,objs):   # nobody from the old stories is in this one: what is not drawn costs nothing
    for r in rigs: CASTL.remove(r); [bpy.data.objects.remove(c,do_unlink=True) for c in list(r.children)]; bpy.data.objects.remove(r,do_unlink=True)
    for o in objs: o in FX and FX.remove(o); [l.remove(o) for l in SETS.values() if o in l]; bpy.data.objects.remove(o,do_unlink=True)
purge([],[RBL,CRA])
# ================================================================ who is in this one
VK=cast(cast9.varkaz(),2.05,1.22); VK['ax']=1.68; CRW=cast9.crown(); KB=cast9.greatsword()
_f=cast11.first(); FA,FMK,FCK=cast(_f[0],1.45,1.),_f[1],_f[2]; FA['ax']=KA['ax']
VA=cast(cast11.valerion(),1.52,.90); EL=cast(cast11.elyndra(),1.42,.80); TH=cast(cast11.thael(),1.66,1.22); OR_=cast(cast11.orion(),1.54,.98); MAL=cast(cast12.malachor(),1.62,1.2); MAL['ax']=1.66
_f=cast12.fallen(); FW,FWK,FWG,FWR=cast(_f[0],KA['sc'],1.),_f[1],_f[2],_f[3]; FW['ax']=KA['ax']
GU=[cast(cast12.guard(0),1.36,1.)]*5   # fx12 wants to see five
NX=cast(cast13.nyxara(),1.50,.84); GI=cast(cast13.girl(),.78,.86); HS=[cast(cast13.celest(i),cast13.HEAV[i][1],1.0) for i in range(5)]; DS=[cast(cast13.demon(i),cast13.HELL[i][1],cast13.HELL[i][2]) for i in range(5)]
BE=cast13.beast(); TI=cast13.titan(); AH=cast13.armsH(); AD=cast13.armsD(); SBL=cast13.sunblade(); AV=Aura('AuraAbyss',(.70,.006,.010),(1,.16,.03),1.8); AVD=Aura('AuraShade',(.030,.004,.010),(.35,.010,.016),1.0,2.4,9.6); NBL=cast13.nightblade()
CH={k:cast13.crowdH(k,'CrowdH_'+k,n) for k,n in(('shield',26),('spear',96),('sword',96))}; CDM={k:cast13.crowdD(k,'CrowdD_'+k,n) for k,n in(('brute',44),('spear',96),('shade',50))}; FI=cast13.Fiends()
SEVEN=(SE,AZ,VA,EL,MAL,TH,OR_)   # in the order of ARCH
_I=lambda n:bpy.data.materials[n].node_tree.nodes['Principled BSDF'].inputs; VEYE=_I('v_eyelit'); VMOL=_I('v_molten'); VCAP=bpy.data.materials['v_cape']
RF4=Tongues('FireCrown',22,REDF,2.2); RF5=Tongues('FireBraziers',60,((.55,.03,.004),(1,.16,.015),(1,.66,.22)),2.1)
DK=None; exec(open(F9_+'/moods9.py').read()); borrow_(F9_+'/shots9.py','RS=','LOOKU=','WARY=','SHIELD=','HANDUP=','BACKOFF=','SITK0=','SITK1=','KSTAND=','KLEAN=','def crv','def ei','VS=','def king','def court')
borrow_(F10_+'/fx10.py','IRM=','def iris','def _guards','_guards()','def hall_10','GDC=','RKS=','RFA=','PW=','SINF=','[setm(q.m,core=(1,.17','RBK=','MST=','class Trail','ss2=','def behind','def orbitrocks','def rockbolts','def slabs','def firewall','def streams','def battle_','STB=','def stormbolts','def erupt','def floaters','def ash','def arm10','def handp','def origin10','def garcs','def aura10','AVG=','def rings10','def gho')
GOLD10=lambda t:1.   # his eyes have been gold since the last episode
_iris=iris
def iris(g):   # deeper gold: this story goes right up to the eye
    _iris(g)
    for m,(c,e) in zip(IRM,IR0): I=m.node_tree.nodes['Principled BSDF'].inputs; I['Emission Color'].default_value=(*mix(c,(1,.33,.015) if m.name[0]=='i' else (1,.50,.05),g),1); I['Emission Strength'].default_value=e*(1-g)+.75*g
exec(open(F11_+'/fx11.py').read().replace("F_+'/moods11.py'","F11_+'/moods11.py'"))
borrow_(F11_+'/shots11.py','def blast7','FL=','def sway','def whip_','AP=','WH_=','IS=','FC=','def ring7','def centre')
exec(open(F12_+'/fx12.py').read())
exec(open(F_+'/fx13.py').read())
purge([FA,VA,EL,TH,OR_,MAL,GU[0],AZ],[])   # they are in Heaven's other stories, not in this one
clear5=lambda i:set()   # every camera of this story was walked by hand
stage.clear_lens=cull_
_was=dict(globals()); exec(open(os.environ.get('SHOTS13',F_+'/shots13.py')).read())
if sys.argv[1:2]==['plan']: print('OVER',[k for k,v in _was.items() if k in globals() and globals()[k] is not v and k not in('_was','SH')])
INK={}
for t,s,n in[(h if len(h)==3 else (*h,3)) for h in HT.values()]:
    f0=int(math.ceil(t*FPS-1e-6)); INK.update({f0+j:(s,j,n) for j in range(n)})
if __name__=='__main__':
    'TEST' in os.environ or json.dump(dict(ink=INK,hits={k:(v[0],v[2] if len(v)==3 else 3) for k,v in HT.items()},shots=[(round(a,3),f.__name__) for a,f in SH],beats=BEATS,marks=MARKS_T),open(W+'/plan.json','w'))
    # same picture, less waiting: solid things need no see-through test in the shadow pass, flames throw no shadow, nothing needs a shadow finer than a centimetre
    bpy.data.objects['Sun'].data.shadow_maximum_resolution=.01; clear_=lambda m:not m.node_tree or any(n.type in('BSDF_TRANSPARENT','GROUP','BSDF_GLASS') or n.type=='BSDF_PRINCIPLED' and (n.inputs['Alpha'].is_linked or n.inputs['Alpha'].default_value<1) for n in m.node_tree.nodes)
    for m in bpy.data.materials: m.use_transparent_shadow=m.use_transparent_shadow and clear_(m)
    if sys.argv[1:2]!=['plan']: main([(a,f) for a,f in SH],[a for a,_ in SH]+[END],INK)
