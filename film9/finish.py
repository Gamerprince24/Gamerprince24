"""The pen of Episode 2 (film6/finish.py) with the words and the light of Episode 4.
finish.py FRAMES OUT.mp4 AUDIO [start end]  |  finish.py FRAMES OUTDIR/ : graded stills of whatever frames exist"""
import os,sys; D_=os.path.dirname(os.path.abspath(__file__)); _s=open(D_+'/../film6/finish.py').read()
def _r(a,b,n=1): global _s; assert _s.count(a)>=n,a; _s=_s.replace(a,b)
_r('EPISODE 2','EPISODE 4',2); _r("HEAVEN\\'S EXECUTIONER",'THE GATE TO HELL',2)
_r("    a,b=T['@title']\n","    a,b=(1e9,1e9)\n"); _r("if not S['@village']<=t<S['@portal']: ",''); _r("(.55 if S['@vision']<=t<S['@spread'] else 1)","(.30 if t<PL['marks']['RED'] or PL['marks']['VI1']<=t<S['@stand'] else .92)")   # the abyss stays red where the film stock would turn it to salmon; gold stays gold
_r("    M_=dict(p.modes); l=g.mean(2,keepdims=True); g=np.clip(l+(g-l)*1.20,0,1)","    g=tone(g,t); M_=dict(p.modes); l=g.mean(2,keepdims=True); g=np.clip(l+(g-l)*1.18,0,1)")
_r("KEY_=dict.fromkeys(('angel','happened','happening','who','never','why')","KEY_=dict.fromkeys(('angel','who','where','place')")
_r("sera=(255,226,120))","sera=(255,226,120),varkaz=(255,74,52),captain=(255,150,120),messenger=(255,190,110),guard=(255,150,120),elder=(236,196,150),scout=(214,170,255)); WHO['voice']=(206,150,255)")
_m=_s.index("if __name__=='__main__':"); exec(compile(_s[:_m],'film6/finish.py','exec'))
# ---- the light of each place: shadow tint, gain, gamma
S1=lambda a,b,t:(lambda q:q*q*(3-2*q))(min(1,max(0,(t-a)/max(1e-6,b-a)))); C3=lambda *c:np.array(c[::-1],np.float32); K_=PL['marks']
PLACE=[(0,(.006,.012,.026),(1.05,1.01,.96),1.),(K_['RED'],(.014,.004,.020),(1.06,.97,1.),1.),(S['@tunnel'],(.010,.002,.020),(1.02,.98,1.04),1.),(S['@dark'],(.0,.0,.002),(1.04,.98,1.02),1.),(S['@fly1'],(.012,.004,.026),(1.05,.98,1.05),.90),(S['@throne'],(.012,.004,.016),(1.06,.98,1.02),.90),(K_['VI1'],(.004,.002,.0),(1.05,1.,.95),1.),(S['@stand'],(.012,.004,.016),(1.06,.98,1.02),.90),(K_['QU2'],(.012,.004,.026),(1.05,.98,1.05),.90),(S['@black'],(0,0,0),(1.04,1.,.98),1.)]
def tone(g,t):
    i=max(j for j,q in enumerate(PLACE) if t>=q[0]); a=PLACE[max(0,i-1)]; b=PLACE[i]; k=S1(b[0],b[0]+(.6 if i==1 else .02),t); li=C3(*[x*(1-k)+y*k for x,y in zip(a[1],b[1])]); gn=C3(*[x*(1-k)+y*k for x,y in zip(a[2],b[2])]); return np.clip(g*gn+li*(1-np.clip(g,0,1))**3,0,1)**(a[3]*(1-k)+b[3]*k)
exec(_s[_m:])
