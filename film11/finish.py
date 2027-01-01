"""The pen of Episode 2 (film6/finish.py) with the words and the light of Episode 6.
finish.py FRAMES OUT.mp4 AUDIO [start end]  |  finish.py FRAMES OUTDIR/ : graded stills of whatever frames exist"""
import os,sys; D_=os.path.dirname(os.path.abspath(__file__)); _s=open(D_+'/../film6/finish.py').read()
def _r(a,b,n=1): global _s; assert _s.count(a)>=n,a; _s=_s.replace(a,b)
_r('EPISODE 2','EPISODE 6',2); _r("HEAVEN\\'S EXECUTIONER",'THE FORGOTTEN WAR',2)
_r("    a,b=T['@title']\n","    a,b=(1e9,1e9)\n"); _r("if not S['@village']<=t<S['@portal']: ",''); _r("(.55 if S['@vision']<=t<S['@spread'] else 1)","warm_(t)")   # his gold stays gold, the abyss stays red
_r("    M_=dict(p.modes); l=g.mean(2,keepdims=True); g=np.clip(l+(g-l)*1.20,0,1)","    g=tone(g,t); M_=dict(p.modes); l=g.mean(2,keepdims=True); g=np.clip(l+(g-l)*.93,0,1)")
_r("    if 'violet' in M_:","    if 'drain' in M_: w=M_['drain']; l=g.mean(2,keepdims=True); sat=np.clip((g.max(2,keepdims=True)-g.min(2,keepdims=True)-.42)*3,0,1)*.75; g=g*(1-w*(1-sat))+(l*1.12)*np.array([.96,.98,1.02],np.float32)*w*(1-sat)   # the world forgets its colour, the two powers do not\n    if 'violet' in M_:")
_r("KEY_=dict.fromkeys(('angel','happened','happening','who','never','why')","KEY_=dict.fromkeys(('angel','truth','fear','brothers','betrayed','heaven','light','remembers')")
_r("sera=(255,226,120))","sera=(255,226,120),varkaz=(255,74,52),entity=(206,150,255))")
_r("cv2.remap(im,xx+up(p.dx),yy+up(p.dy),","cv2.remap(im,in_(xx,up(p.dx),X),in_(yy,up(p.dy),Y),")
def in_(x,d,L): a=np.where(d>0,L-1-x,x)+1e-3; return (x+np.sign(d)*a*(1-np.exp(-np.abs(d)/a))).astype(np.float32)   # bent space is squeezed at the edge of the picture, never mirrored
_r("    bl=cv2.GaussianBlur(hot,(0,0),4)*.34","    hot=hot*blo_(t); bl=cv2.GaussianBlur(hot,(0,0),4)*.34")   # white marble is not a lamp
_m=_s.index("if __name__=='__main__':"); exec(compile(_s[:_m],'film6/finish.py','exec'))
S1=lambda a,b,t:(lambda q:q*q*(3-2*q))(min(1,max(0,(t-a)/max(1e-6,b-a)))); C3=lambda *c:np.array(c[::-1],np.float32); K_=PL['marks']
def blo_(t): i=max(j for j,q in enumerate(PLACE) if t>=q[0]); return .22 if PLACE[i][1:]==EDEN_ else .5 if PLACE[i][1:]==WAR_ else .8
def warm_(t): return .46*(1-S1(K_['touch']-.1,K_['touch']+.6,t)*(1-S1(S['@wake']+.2,S['@wake']+1.2,t)))*(1-S1(S['@create']-.05,S['@create'],t))*S1(K_['pull'],K_['pull']+1,t)+(.24 if S['@powers']<=t<S['@wake'] else 0)
#       shadow tint          gain             gamma      hall: crimson, black, muted orange. heaven: white, gold, pale blue. library: silver and dusk. war: dark gold over deep blue. first creation: black, violet, gold-white
HALL_=((.012,.004,.012),(1.05,.97,1.00),.90); EDEN_=((-.13,-.115,-.085),(1.15,1.13,1.13),1.30); LIB_=((.006,.006,.018),(1.02,1.,1.01),.93); CONC_=((-.065,-.06,-.045),(1.13,1.10,1.07),1.02); WAR_=((-.045,-.045,-.03),(1.12,1.09,1.07),1.0); VOID_=((.008,.002,.020),(1.03,.99,1.03),.90)
PLACE=[(0,*VOID_),(K_['pull'],*HALL_),(K_['fall'],*EDEN_),(S['@library'],*LIB_),(S['@vision'],*VOID_),(S['@gone'],*LIB_),(K_['dusk'],*EDEN_),(K_['doors'],*CONC_),(K_['openair'],*WAR_),(K_['scatter'],*VOID_),(S['@wake'],*HALL_),(S['@create'],*VOID_),(S['@black'],(0,0,0),(1.03,1.,.97),1.)]
def tone(g,t):
    i=max(j for j,q in enumerate(PLACE) if t>=q[0]); a=PLACE[max(0,i-1)]; b=PLACE[i]; k=S1(b[0],b[0]+.02,t); li=C3(*[x*(1-k)+y*k for x,y in zip(a[1],b[1])]); gn=C3(*[x*(1-k)+y*k for x,y in zip(a[2],b[2])]); return np.clip(g*gn+li*(1-np.clip(g,0,1))**3,0,1)**(a[3]*(1-k)+b[3]*k)
exec(_s[_m:])
