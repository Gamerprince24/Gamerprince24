"""The pen of Episode 2 (film6/finish.py) with the words and the light of Episode 8.
finish.py FRAMES OUT.mp4 AUDIO [start end]  |  finish.py FRAMES OUTDIR/ : graded stills of whatever frames exist"""
import os,sys; D_=os.path.dirname(os.path.abspath(__file__)); _s=open(D_+'/../film6/finish.py').read()
def _r(a,b,n=1): global _s; assert _s.count(a)>=n,a; _s=_s.replace(a,b)

_i=_s.index("    a,b=T['@title']\n"); _j=_s.index("    a,b=T['@end']\n",_i); _s=_s[:_i]+"""    a,b=T['@title']
    if a<=t<b: q=t-a-.06; z=1+1.1*(1-min(1,max(0,q)/.14))**2+.030*max(0,q); m=np.float32([[z,0,X/2*(1-z)],[0,z,930*(1-z)]]); g=g*(.50+.50*(1-min(1,max(0,q)/.15)))+goldtx(cv2.warpAffine(TI,m,(X,Y)),t,1. if q>=0 else 0.,-300+(q-.3)*1500)+(TE[...,None]*np.array([.86,.92,.98],np.float32))*sm(a+.40,a+.65,t)   # the words land with the bell
"""+_s[_j:]
_r("TI=words(['FALLEN','STAR'],[196,250],'CinzelDecorative-Black.ttf',1.02,790)","TI=words(['WAR','BETWEEN','REALMS'],[270,128,200],'CinzelDecorative-Black.ttf',1.02,760)"); _r("TE=words(['EPISODE 2','HEAVEN\\'S EXECUTIONER'],[50,58],'Cinzel.ttf',1.45,1500,600)","TE=words(['FALLEN STAR','EPISODE 2'],[60,46],'Cinzel.ttf',1.45,1380,600)")
_r("if not S['@village']<=t<S['@portal']: ",''); _r("(.55 if S['@vision']<=t<S['@spread'] else 1)","warm_(t)")   # his gold stays gold, the abyss stays red
_r("    M_=dict(p.modes); l=g.mean(2,keepdims=True); g=np.clip(l+(g-l)*1.20,0,1)","    g=tone(g,t); M_=dict(p.modes); l=g.mean(2,keepdims=True); g=np.clip(l+(g-l)*.93,0,1)")
_r("    if 'violet' in M_:","    if 'drain' in M_: w=M_['drain']; l=g.mean(2,keepdims=True); sat=np.clip((g.max(2,keepdims=True)-g.min(2,keepdims=True)-.42)*3,0,1)*.75; g=g*(1-w*(1-sat))+(l*1.12)*np.array([.96,.98,1.02],np.float32)*w*(1-sat)   # the world forgets its colour, the two powers do not\n    if 'violet' in M_:")
_r("KEY_=dict.fromkeys(('angel','happened','happening','who','never','why')","KEY_=dict.fromkeys(('war','heaven','hell','abyss','seraphiel','angel','judgment','aeron','disappear','betray','choice','buried','realms','destroy')")
_r("sera=(255,226,120))","sera=(255,226,120),varkaz=(255,74,52),mala=(255,176,58),herald=(196,220,255),nyxara=(206,150,255),comm=(255,232,170))")
_r("cv2.remap(im,xx+up(p.dx),yy+up(p.dy),","cv2.remap(im,in_(xx,up(p.dx),X),in_(yy,up(p.dy),Y),")
_s=_s.replace("a['seed']","a.get('seed',7)")
_r("q=a['q']; n=a['n'];","q=a['q']; n=a.get('n',26);")   # a spark effect without a count
_r('EPISODE 2','EPISODE 8',2); _r("HEAVEN\\'S EXECUTIONER",'WAR BETWEEN REALMS')
def in_(x,d,L): a=np.where(d>0,L-1-x,x)+1e-3; return (x+np.sign(d)*a*(1-np.exp(-np.abs(d)/a))).astype(np.float32)   # bent space is squeezed at the edge of the picture, never mirrored
_r("    bl=cv2.GaussianBlur(hot,(0,0),4)*.34","    hot=hot*blo_(t); bl=cv2.GaussianBlur(hot,(0,0),4)*.34")   # white marble is not a lamp
_m=_s.index("if __name__=='__main__':"); exec(compile(_s[:_m],'film6/finish.py','exec'))
S1=lambda a,b,t:(lambda q:q*q*(3-2*q))(min(1,max(0,(t-a)/max(1e-6,b-a)))); C3=lambda *c:np.array(c[::-1],np.float32); K_=PL['marks']
def blo_(t): i=max(j for j,q in enumerate(PLACE) if t>=q[0]); return .25 if PLACE[i][1:]==HVN_ else .6
def warm_(t): return .30*(1-S1(S['@descend']-.1,S['@descend']+.3,t))+.10
#       shadow tint          gain             gamma      the village: earth and green. heaven: pale gold held down. hell: crimson and black. the war: both. the descent: gold in the dark
TOWN_=((.000,.006,.010),(1.02,1.0,.97),.96); HVN_=((-.050,-.040,-.015),(.99,1.0,1.05),.96); HELL_=((.010,.002,.008),(1.05,.97,.97),.92); WAR_=((.004,.002,.006),(1.05,1.0,.96),.90); DIV_=((-.015,-.015,.000),(1.03,1.0,.96),.95); END_=((.006,.004,.003),(1.05,1.0,.95),.90)
H_={n.removeprefix('q_'):a for a,n in PL['shots']}
PLACE=[(0,*TOWN_),(S['@pour'],*WAR_),(S['@descend'],*HVN_),(S['@hell'],*HELL_),(S['@face'],*WAR_),(S['@raise'],*HVN_),(S['@hand'],*HELL_),(S['@charge'],*WAR_),(S['@descent'],*DIV_),(S['@silence'],*END_),(S['@end'],(0,0,0),(1.03,1.,.97),1.)]
def tone(g,t):
    i=max(j for j,q in enumerate(PLACE) if t>=q[0]); a=PLACE[max(0,i-1)]; b=PLACE[i]; k=S1(b[0],b[0]+.02,t); li=C3(*[x*(1-k)+y*k for x,y in zip(a[1],b[1])]); gn=C3(*[x*(1-k)+y*k for x,y in zip(a[2],b[2])]); return np.clip(g*gn+li*(1-np.clip(g,0,1))**3,0,1)**(a[3]*(1-k)+b[3]*k)
exec(_s[_m:])
