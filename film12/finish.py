"""The pen of Episode 2 (film6/finish.py) with the words and the light of Episode 7.
finish.py FRAMES OUT.mp4 AUDIO [start end]  |  finish.py FRAMES OUTDIR/ : graded stills of whatever frames exist"""
import os,sys; D_=os.path.dirname(os.path.abspath(__file__)); _s=open(D_+'/../film6/finish.py').read()
def _r(a,b,n=1): global _s; assert _s.count(a)>=n,a; _s=_s.replace(a,b)
_r('EPISODE 2','EPISODE 7',2); _r("HEAVEN\\'S EXECUTIONER",'THE FALLEN WINGS',2)
_r("    a,b=T['@title']\n","    a,b=(1e9,1e9)\n"); _r("if not S['@village']<=t<S['@portal']: ",''); _r("(.55 if S['@vision']<=t<S['@spread'] else 1)","warm_(t)")   # his gold stays gold, the abyss stays red
_r("    M_=dict(p.modes); l=g.mean(2,keepdims=True); g=np.clip(l+(g-l)*1.20,0,1)","    g=tone(g,t); M_=dict(p.modes); l=g.mean(2,keepdims=True); g=np.clip(l+(g-l)*.93,0,1)")
_r("    if 'violet' in M_:","    if 'drain' in M_: w=M_['drain']; l=g.mean(2,keepdims=True); sat=np.clip((g.max(2,keepdims=True)-g.min(2,keepdims=True)-.42)*3,0,1)*.75; g=g*(1-w*(1-sat))+(l*1.12)*np.array([.96,.98,1.02],np.float32)*w*(1-sat)   # the world forgets its colour, the two powers do not\n    if 'violet' in M_:")
_r("KEY_=dict.fromkeys(('angel','happened','happening','who','never','why')","KEY_=dict.fromkeys(('angel','betrayal','judgment','sky','wings','brothers','memories','heaven','light','hide')")
_r("sera=(255,226,120))","sera=(255,226,120),varkaz=(255,74,52),mala=(255,176,58),herald=(196,220,255))")
_r("cv2.remap(im,xx+up(p.dx),yy+up(p.dy),","cv2.remap(im,in_(xx,up(p.dx),X),in_(yy,up(p.dy),Y),")
_r("q=a['q']; n=a['n'];","q=a['q']; n=a.get('n',26);")   # a spark effect without a count
def in_(x,d,L): a=np.where(d>0,L-1-x,x)+1e-3; return (x+np.sign(d)*a*(1-np.exp(-np.abs(d)/a))).astype(np.float32)   # bent space is squeezed at the edge of the picture, never mirrored
_r("    bl=cv2.GaussianBlur(hot,(0,0),4)*.34","    hot=hot*blo_(t); bl=cv2.GaussianBlur(hot,(0,0),4)*.34")   # white marble is not a lamp
_m=_s.index("if __name__=='__main__':"); exec(compile(_s[:_m],'film6/finish.py','exec'))
S1=lambda a,b,t:(lambda q:q*q*(3-2*q))(min(1,max(0,(t-a)/max(1e-6,b-a)))); C3=lambda *c:np.array(c[::-1],np.float32); K_=PL['marks']
def blo_(t): i=max(j for j,q in enumerate(PLACE) if t>=q[0]); return .22 if PLACE[i][1:]==HVN_ else .7
def warm_(t): return .30*(1-S1(K_['burst']-.1,K_['burst']+.8,t))+.10
#       shadow tint          gain             gamma      courtyard: dark red, black, muted orange. memory: pale gold. transformation: metal gold, black, warm white. heaven: white and gold
YARD_=((.010,.003,.008),(1.04,.985,.975),.92); MEM_=((-.045,-.045,-.035),(1.09,1.07,1.03),1.02); WING_=((.008,.004,.003),(1.05,1.0,.95),.90); HVN_=((-.10,-.095,-.08),(1.13,1.11,1.08),1.18)
PLACE=[(0,*YARD_),(K_['mem1'],*MEM_),(S['k4'],*YARD_),(K_['mem2'],*MEM_),(K_['pullmem'],*YARD_),(K_['burst'],*WING_),(K_['window'],*HVN_),(K_['kneel']-.1,*WING_),(S['@throne'],*HVN_),(S['@above'],*WING_),(S['@black'],(0,0,0),(1.03,1.,.97),1.)]
def tone(g,t):
    i=max(j for j,q in enumerate(PLACE) if t>=q[0]); a=PLACE[max(0,i-1)]; b=PLACE[i]; k=S1(b[0],b[0]+.02,t); li=C3(*[x*(1-k)+y*k for x,y in zip(a[1],b[1])]); gn=C3(*[x*(1-k)+y*k for x,y in zip(a[2],b[2])]); return np.clip(g*gn+li*(1-np.clip(g,0,1))**3,0,1)**(a[3]*(1-k)+b[3]*k)
exec(_s[_m:])
