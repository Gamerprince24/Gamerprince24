"""The pen of Episode 2 (film6/finish.py) with the words, the light and the one new stroke of Episode 3: space that breaks like glass.
finish.py FRAMES OUT.mp4 AUDIO [start end]  |  finish.py FRAMES OUTDIR/ : graded stills of whatever frames exist"""
import os,sys; D_=os.path.dirname(os.path.abspath(__file__)); _s=open(D_+'/../film6/finish.py').read()
def _r(a,b,n=1): global _s; assert _s.count(a)>=n,a; _s=_s.replace(a,b)
_r('EPISODE 2','EPISODE 3',2); _r("HEAVEN\\'S EXECUTIONER",'THE FIRST ARCHANGEL',2)
_r("    a,b=T['@title']\n","    a,b=(1e9,1e9)\n"); _r("if not S['@village']<=t<S['@portal']: ",''); _r("(.55 if S['@vision']<=t<S['@spread'] else 1)","(.25 if S['@quiet']<=t<S['@dust'] or t>=S['@mirror'] else .85)")   # his fire is red, but the light of the Step stays gold
_r("    M_=dict(p.modes); l=g.mean(2,keepdims=True); g=np.clip(l+(g-l)*1.20,0,1)","    g=tone(g,t); M_=dict(p.modes); l=g.mean(2,keepdims=True); g=np.clip(l+(g-l)*1.20,0,1)")
_r("p=draw(L,t,f)","p=draw(L,t,f); glass(p,L)")
_r("KEY_=dict.fromkeys(('angel','happened','happening','who','never','why')","KEY_=dict.fromkeys(('celestial','step','who','statue','me')")
_m=_s.index("if __name__=='__main__':"); exec(compile(_s[:_m],'film6/finish.py','exec'))
def glass(p,L):   # a pane of air: spokes and rings, every piece shows the world a little beside itself, then they slide apart
    for kind,pt,u,a in L:
        k=a.get('k',1.)
        if kind!='glass' or k<=.01 or a['q']<=0: continue
        c=pt[0]; r=min(a['r']*u,1700); q=a['q']; g=np.random.default_rng(11); n=13; A_=np.sort((np.arange(n)+g.uniform(-.32,.32,n))*2*pi/n); fr=np.array([.17,.40,.70,1.05]); gr=min(1,q*7)**.6; J=1+g.uniform(-.13,.13,(4,n)); dx,dy=qx-c[0],qy-c[1]; R=np.hypot(dx,dy); an=np.mod(np.arctan2(dy,dx),2*pi); s=(np.searchsorted(A_,an)-1)%n; rg=np.searchsorted(fr*r,R); on=(R<fr[-1]*r*gr)&(rg<4); o=g.uniform(-1,1,(5,n,2)); m=(30+70*q)*k*on; p.dx+=(o[rg,s,0]*m).astype(np.float32); p.dy+=(o[rg,s,1]*m).astype(np.float32); p.bend=True; p.used=True; col=a.get('col',(1,.86,.5)); P_=lambda i,j:np.array(c)+np.array([cos(A_[j%n]),sin(A_[j%n])])*fr[i]*r*J[i,j%n]*gr*(1+.10*q*i)
        for j in range(n):
            for i in range(3):
                if g.random()<.34: poly(p.P,[P_(i,j),P_(i+1,j),P_(i+1,j+1),P_(i,j+1)],bgr(col,k*g.uniform(.10,.42)))
        for j in range(n): W_=(2.6+2.2*(j%3==0))*k; stroke(p.P,np.array([np.array(c)]+[P_(i,j) for i in range(4)]),np.array([1.3,1.1,.9,.6,.1])*W_,bgr(tuple(.4+.6*v for v in col),min(1,k*1.1))); [stroke(p.P,np.stack([P_(i,j),(P_(i,j)+P_(i,j+1))/2*1.0,P_(i,j+1)]),np.array([.8,.5,.8])*W_*(1-.2*i),bgr(tuple(.4+.6*v for v in col),k*.9)) for i in range(4) if (i*7+j*3)%5]
        p.light(c,r*.8,col,.35*k*(1-q),2)
# ---- the light of each place: shadow tint, gain, how much film contrast is taken back
S1=lambda a,b,t:(lambda q:q*q*(3-2*q))(min(1,max(0,(t-a)/max(1e-6,b-a)))); C3=lambda *c:np.array(c[::-1],np.float32)
PLACE=[(0,(.010,.004,.014),(1.02,.97,.98)),(PL['marks']['SL0'],(.004,.014,.034),(1.05,1.02,.97)),(S['@charge'],(.010,.008,.028),(1.05,.98,.95)),(S['@quiet'],(.002,.006,.020),(1.04,1.0,.95)),(S['@dust'],(.012,.012,.026),(1.05,1.01,.95)),(S['@mirror'],(.004,.012,.030),(1.04,1.01,.97)),(S['@door'],(.0,.0,.004),(1.02,1.,.97))]
def tone(g,t):
    i=max(j for j,q in enumerate(PLACE) if t>=q[0]); a=PLACE[max(0,i-1)]; b=PLACE[i]; k=S1(b[0],b[0]+(.8 if i in(3,4) else .02),t); li=C3(*[x*(1-k)+y*k for x,y in zip(a[1],b[1])]); gn=C3(*[x*(1-k)+y*k for x,y in zip(a[2],b[2])]); return np.clip(g*gn+li*(1-np.clip(g,0,1))**3,0,1)**(1.14 if i in(1,2,4) else 1.)
exec(_s[_m:])
