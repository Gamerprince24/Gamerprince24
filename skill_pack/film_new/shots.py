# THE STORY, SHOT BY SHOT. @sh(start) def name(t,u): t = second of the film, u = 0..1 through this shot. A shot runs until the next one starts.
# Never keep anything from one picture to the next: say every time where everything is. Then any picture can be drawn alone, by either renderer, in any order.
MARKS_T={}; MA_=MARKS_T.__setitem__       # moments that sound.py and finish.py need to know
NS=dict(k=(1,.86,.74),r=(.45,.55,1)); GS=dict(k=(1,.88,.70),r=(1,.70,.30))   # key and rim colour of his face light: night, gold
HIT=S_('@strike')+.28; MA_('HIT',HIT)     # the blow lands .28 s into its beat
STAR=V((0,4,2.6)); AT=(0,-1.2)            # where the star floats, where he stands to strike
WINDUP=B(t=(.04,0,-.95),h=(0,0,.80),l=(1.20,.15,0),r=(-1.05,.35,0),el=.5,er=1.95,a=(.55,.06),b=(-.50,.12),ka=.55,kb=.55,z=-.36)
STRIKE=B(t=(.22,0,.95),h=(-.10,0,-.85),l=(-.60,.30,0),r=(1.66,-.05,0),el=1.7,er=0,a=(.80,.05),b=(-.75,.05),ka=.70,kb=.12,z=-.44)
def scene(t,a='starnight',b=None,k=0,lit=.3,run=0.,beat=1.):   # everything that is always there, once
    show(PLACE_); mood(t,a,b,k); setm(MV['starm'],lit=lit); setm(MV['starr'],lit=run); o=MV['star']; p=.5+.5*sin(t*2.6)
    o.location=STAR+V((0,0,.18*sin(t*1.3))); o.rotation_euler=(t*.3,t*.45,t*.2); d2('glow',tuple(o.location),r=3.6+.8*p,k=(.45+.25*p)*beat,col=(1,.62,.22)); MG.rise(t,(0,4,.2),6,8,.045,.16,.9)
def gone(): MV['star'].hide_render=True
def him(t,v,x=AT[0],y=AT[1],**f): me(t,v,x,y,yaw=pi,**{**dict(am=.9),**f})   # yaw=pi: he looks away from us, along +Y, at the star

o_=S_('@open'); O2=ap('@open',.56)       # ap(beat,.56): 56 % into that beat
@sh(0)
def hook(t,u):   # 0-2.5 s: one strange thing, big, already moving
    e=soft(u); scene(t,lit=.4); shoot(V((.5,1.5,1.7)).lerp(V((1.1,-.4,1.9)),e),(0,4,2.45),42,hand=.5); d2('flare',tuple(STAR+V((.15,-.5,.45))),r=1.5,k=.32+.18*sin(t*2.6),col=G_); d2('vignette',k=.5)
@sh(O2)
def place(t,u):   # how big it is, and one small man in it
    e=soft(u); scene(t,lit=.3,run=.3); go(KA,t,O2-1.5,S_('@walk')+3.4,(0,-21.,ground_h(0,-21)),(0,-6.)); face(KA,t); shoot(V((6.,-27,3.4)).lerp(V((3.4,-26,5.0)),e),(0,8,11.5),24,hand=.4); lights((0,KA.location.y,4.4),.6,1,**NS); d2('rays',(0,60,30),k=.35,col=(.75,.72,1))
w_=S_('@walk')
@sh(w_)
def walk1(t,u):   # his face, walking. the lens goes back as fast as he comes
    scene(t,lit=.3,run=.3); go(KA,t,O2-1.5,w_+3.4,(0,-21.,ground_h(0,-21)),(0,-6.)); face(KA,t,wide=.15); y=KA.location.y; shoot((1.5-.5*u,y+7.4,3.6),(-.1,y,4.2),36,hand=.8); lights(head(KA),.6,1,**NS)
W2=ap('@walk',.55)
@sh(W2)
def walk2(t,u):   # over his shoulder: what he sees
    scene(t,lit=.35+.2*u,run=.5); go(KA,t,O2-1.5,w_+3.4,(0,-21.,ground_h(0,-21)),(0,-6.)); face(KA,t); y=KA.location.y; e=soft(u); shoot((-2.6+.5*e,y-6.6,7.6),(.4,5,3.3),30,hand=.7); lights((0,y,4.4),.5,-1,**GS)
@sh(S_('k1')-.12)
def k1(t,u):   # a line: eyes in the upper third, mouth driven by the voice, one feeling, slow sideways lens
    scene(t,lit=.5,run=.6); him(t,'stand',y=-3.2); say(KA,t,'k1',sad=.15,wide=.15); P(KA,'head',-.02,0,.10-.18*soft(u)); cu(KA,u,.44,.20,4.8,42,-.25,4.45,hand=.5); lights(head(KA),.75,1,**GS); d2('embers',n=12,col=(1,.72,.30),k=.7)
c0=S_('@charge')
@sh(c0)
def charge(t,u):   # anticipation: he folds away from the target, light is pulled in, sound drops
    q=t-c0; e=soft(u); scene(t,'starnight','stargold',.6*u,lit=.5+.8*u,run=1.); him(t,track(t,[(c0-.2,'stand'),(c0+.55,WINDUP,'o'),(c0+9,WINDUP)]),angry=.8*ss(q,0,.3)); f=fist(KA); aeron_gold(t,.25+.75*u,2,.5); d2('warp',tuple(f),kind='pinch',r=3.2,k=.8*u); d2('glow',tuple(f),r=2.6*u,k=.9*u,col=G_); arcs(t,f,.6,.9,(1,.80,.34),4,.05); d2('lines',tuple(f),k=.5*u,col=(1,.85,.55)) if u>.3 else None
    shoot(V((4.4,4.4,2.3)).lerp(V((3.7,3.7,2.0)),e),(.1,-1.2,3.5),30,hand=.7+1.3*u); lights(head(KA),.6,1,**GS)   # from the side of the arm that is drawn back: nothing in front of his face
s0=S_('@strike')
@sh(s0)
def strike(t,u):   # five pictures from rest to contact, then the picture stops being a photograph
    q=t-HIT; on=ss(q,0,.12); scene(t,'stargold',lit=1.2+1.2*bump(q,-.02,.05,.3,1.2),run=1.5); q>0 and gone()
    y=lerp(-1.2,1.3,EASE['o'](min(1,max(0,(t-s0-.08)/.20)))); him(t,track(t,[(s0,WINDUP),(s0+.10,WINDUP),(HIT-.02,STRIKE,'i'),(HIT+.9,STRIKE)]),y=y,angry=1,open=.8*on); p=tuple(STAR)
    e=EASE['o'](min(1,max(0,q/1.6))); shoot(V((-6.6,3.6,1.7)).lerp(V((-9.2,4.6,2.4)),e),V((.2,1.9,3.1)),30,hand=1+2.5*on); lights(head(KA),.6,-1,**GS)
    hit(t,HIT,p,G_,4.2,1.2,GC)                                      # burst, sparks, flare, ring of bent air, blur: all from one call
    shock(R2,t,HIT,(0,3.6,.3),24,.8); shock(R3,t,HIT+.07,(0,3.6,.3),38,1.1); SG.burst(t,HIT,p,13,15,.20,90); PB.blast(t,HIT+.05,(0,4,.1),11,1.5,.8,24,cols=GDUST)
    BG.set(t,(0,4,0),(1.7*ss(q,.02,.14),1.7*ss(q,.02,.14),42),.75*(1-ss(q,.7,1.3))); d2('flash',k=.8*bump(q,.10,.13,.14,.30),col=(1,.93,.78)); d2('embers',n=26,col=(1,.72,.30),k=1.3*on)
HT['strike']=(HIT,'gold',6); BEATS.append((HIT,1.6))   # drawn impact frames for 6 pictures; camera shake
S2_=ap('@strike',.52)
@sh(S2_)
def after(t,u):   # the world pays: columns lit from inside, stones in the air, he has not moved
    q=t-HIT; e=soft(u); scene(t,'stargold',lit=1.6,run=2.); gone(); him(t,track(t,[(S2_-.2,STRIKE),(S2_+.8,'stand')]),y=1.3,angry=.5); S2.hang(t,(0,2,0),13,9,.24,ss(q,.6,2.),60,4.); aeron_gold(t,.9,3); shock(R2,t,S2_-.05,(0,3.6,.3),46,1.2)
    shoot(V((7.5,9.5,1.1)).lerp(V((5.6,11.5,1.5)),e),(0,1.4,5.0),23,hand=.8); lights((0,1.3,4.4),.6,1,**GS); MG.rise(t,(0,2,0),12,14,.07,.35,1.3)
@sh(S_('k2')-.10)
def k2(t,u):   # the line he will be remembered by: closer, lower, eyes lit
    scene(t,'stargold',lit=1.4,run=2.); gone(); him(t,'stand',y=1.3); say(KA,t,'k2',angry=.45,smile=.25); P(KA,'head',.10-.06*u,0,-.12); goldeyes(.25+.5*ss(u,.4,.9)); cu(KA,u,-.36,-.16,4.3,44,-.55,4.5,hand=.5); lights(head(KA),.7,-1,**GS); S2.hang(t,(0,2,0),13,9,.20,1,60,4.); aeron_gold(t,.55,1,.35); d2('embers',n=18,col=(1,.72,.30),k=1.)
@sh(S_('@last'))
def last(t,u):   # leave on a new question: something in the sky answers
    scene(t,'stargold',lit=1.5,run=2.+2*u); gone(); him(t,B(t=(-.12,0,0),h=(-.32,0,0),l=(.10,.16,0),r=(.10,.16,0)),y=1.3,wide=.5); aeron_gold(t,.6,1,.4); shoot((1.6,-9.5+.8*u,1.0),(.6,8,14.5),20,hand=.9+1.5*u); lights((0,1.3,4.4),.5,1,**GS); SSY[0].set(t,(6,52,46),15*ss(u,.05,.6),t*.25,1.2*ss(u,0,.6),.9,face=0); d2('rays',(6,52,46),k=.9*u,col=(1,.80,.45)); d2('flash',k=.9*ss(u,.86,1.),col=(1,.95,.85))
@sh(S_('@black'))
def black(t,u): show(); mood(t,'dark9'); shoot((0,-10,3),(0,0,3),35)
@sh(S_('@end'))
def endcard(t,u): show(); mood(t,'dark9'); shoot((0,-10,3),(0,0,3),35); MG.rise(t,(0,0,0),7,8,.05,.10,1.)
