"""THE INVISIBLE AURA: the shots. usage: see engine.py"""
import engine
from engine import *
# ---- shots: (start, function(t, u)); u runs 0..1 inside the shot. Cameras truck, arc, crane or hold; none push in.
def S_town(t,u):
    mood('day'); crowd(t,'day'); town_auras(t); put(MAYOR,0,44,1.6,dir=(0,-1),sc=1); idle(MAYOR,t); put(BAKER,-10,8.2,0,dir=(1,-.3),sc=1); idle(BAKER,t); put(BULLY,4,3,0,dir=(-1,-.4),sc=1); idle(BULLY,t)
    k=ss(u,-.15,1.05); shoot((lerp(-10,-3.5,k),-31,lerp(19,9.5,k)),(0,22,lerp(9.5,11.5,k)),27); motes(DUST,t,0,-12,1,16,14,.05,.06); birds(t); leaves(t,0,-14,14)
def S_power(t,u):   # one truck past three citizens; each aura fires on its word
    mood('day'); crowd(t,'day',(0,6,1,2,3,4,12)); X=(-6,0,6); Y=-1
    for i,(r,ln) in enumerate(((NP[0],'red'),(NP[6],'gold'),(NP[1],'blue'))):
        put(r,X[i],Y,0,dir=(0,-1),sc=1); idle(r,t); k=pop(t,T[ln][0]-.05)
        if i==0: arms(r,(.35*k,.9*k),(.35*k,.9*k),1.9*k,1.9*k); face(r,t,angry=.8,smile=1)
        if i==1: P(r,'armU.R',.12); P(r,'armL.R',0); P(r,'armU.L',.2,.5*k); P(r,'armL.L',1.6*k); P(r,'head',-.12*k); face(r,t,smile=.7)
        if i==2: arms(r,(.8*k,0),(.8*k,0),.9*k,.9*k); P(r,'head',.25*k); P(r,'torso',.08*k); face(r,t,sad=1,frown=.9)
        galpha(SM['rgb'[i]],.95*k*(.9+.1*sin(t*21)),6)
    a=T['gold'][0]; b=T['blue'][0]; x=lerp(-6,0,ss(t,a-.28,a+.24))+lerp(0,6,ss(t,b-.28,b+.24)); shoot((x-1.2,-12.8,3.0),(x,Y,3.35),44,(x,Y,3),1.6)
    if t<a+.1: flames(t,-6,Y,0,1.55,6.6,min(1,pop(t,T['red'][0]-.05))); 
    k=pop(t,a-.05); 
    if a-.1<t<b+.1: rays(t,0,Y+1.2,3.4,9,1.2*k); motes(GM,t,0,Y,0,2.3,7,.09,.3,k)
    if t>b-.1: bolts(t,6,Y,.3,1.7,5)
    alight(0,(-6,-3,4),500*(t<a+.2),RED); alight(1,(0,-3,4.5),700*k*(t<b+.2),GOLD); alight(2,(6,-3,3),450*(t>b),BLUE)
    key((x-5,-9,8),(x,Y,3.5),420); rim((x+5,6,9),(x,Y,4),900)
def hero_lights(x=0,y=0,e=1,s=1): key((x-4.5*s,y-7,8),(x,y,4),430*e); rim((x+4.5*s,y+5,8.5),(x,y,4.4),1100*e)
def S_me(t,u):
    leaves(t,0,3,11)
    mood('day'); crowd(t,'day',(4,9,10,16,17,18,19)); town_auras(t,.8); put(HERO,0,-2,0,dir=(0,-1),sc=1); idle(HERO,t); k=ss(t,T['none'][0]-.2,T['none'][0]+.35); q=T['me'][0]
    P(HERO,'head',.36*k-.05*(1-k),0,-.18*(1-k)*ss(t,q-.1,q+.25)); arms(HERO,(.75*k+.9*(1-k)*ss(t,q-.1,q+.2),.02),(.75*k,.02),1.05*k+1.4*(1-k)*ss(t,q-.1,q+.2),1.05*k); face(HERO,t,sad=1.4*k,frown=1.3*k,wide=.6*(1-k)); sweat(t,HERO,k)
    shoot((lerp(-2.6,2.0,ss(u,-.1,1.1)),-12.2,3.9),(0,-2,3.85),50,(0,-2.6,4.4),1.8); hero_lights(0,-2)
def S_laugh(t,u):
    mood('day'); crowd(t,'ring'); town_auras(t,.8); put(HERO,0,-1,0,dir=(-.25,-1),sc=1); idle(HERO,t,.3); P(HERO,'head',.3,0,-.15); P(HERO,'torso',.1); arms(HERO,(.1,-.02),(.1,-.02),.2,.2); face(HERO,t,sad=1.5,frown=1.5,wide=.3,lookL=.6); sweat(t,HERO)
    put(BULLY,3.6,3.4,0,dir=(-.8,-1),sc=1.08); laugh(BULLY,t); k=ss(t,T['kid'][0]-.3,T['kid'][0]); P(BULLY,'armU.R',lerp(.7,1.5,k),.05); P(BULLY,'armL.R',lerp(1.5,.05,k)+.06*sin(t*13))
    face(BULLY,smile=1.3,angry=.9,open=.4+1.1*talk(t,'kid') if k>.5 else 1.3); shoot((lerp(-4.6,-2.2,ss(u,0,1)),-15.5,5.2),(1.0,1,3.5),42,(1,0,4),3.2); hero_lights(0,-1); alight(0,(4,2,4),250,RED)
def S_mayor(t,u):
    mood('day'); Z=2.85; Y=48.6; put(MAYOR,0,Y,Z,dir=(0,-1),sc=1.15); idle(MAYOR,t); k=pop(t,T['mayor'][0]+.55,.5); P(MAYOR,'head',-.12); arms(MAYOR,(.1,1.15*k),(.1,1.15*k),.35*k,.35*k); face(MAYOR,t,smile=1,open=.15); galpha(SM['g'],.95*max(.35,k),8)
    rays(t,0,Y+1.4,Z+4,19,1.7*k,1.6); halos(t,0,Y,Z+3.4,2.6,1.6*k,GOLD); motes(GM,t,0,Y-1,Z-1,4.5,11,.13,.3); alight(0,(0,Y-4,Z+6),2600*k,GOLD); alight(1,(0,Y+2,Z+5),1500*k,GOLD)
    for n,i in enumerate((2,3,5,7,9,11,12,14)):
        r=NP[i]; x=(-1 if n%2 else 1)*(3.0+(n//2)*1.6); y=41-(n//2)*1.1; CROWD.clear(); put(r,x,y,0,dir=(-x*.05,1),sc=.95); idle(r,t,.5); h=ss(t,T['mayor'][0]+1.2+.09*n,T['mayor'][0]+1.6+.09*n); P(r,'torso',-.12*h); P(r,'head',.1*h,0,.5*h*(1 if n%2 else -1)); arms(r,(2.0*h,-.25*h),(.3*h,.1),1.25*h,.4*h); face(r,blink=1)
    shoot((lerp(1.3,-1.3,ss(u,-.1,1.1)),31.6,3.8),(0,46,6.7),31); key((-6,38,10),(0,Y,6),500)
def S_bully(t,u):
    mood('day'); crowd(t,'day',(3,9,16,17,18,19)); put(BULLY,0,0,0,dir=(0,-1),sc=1.12); idle(BULLY,t); k=pop(t,T['bully'][0]+.35,.3); b=sin(t*8)*.04; a=max(0,sin((t-T['bully'][0]-1.0)*9))*(t>T['bully'][0]+1.0)
    arms(BULLY,(.95*k+b,.18),(.95*k-b+.35*a,.18-.2*a),1.55*k-.9*a,1.55*k); P(BULLY,'torso',.1); P(BULLY,'head',.05,0,.1*sin(t*3)); legs(BULLY,.2,-.2,.1,.1); face(BULLY,t,angry=1.2,smile=.9,open=.35*k)
    fists(t,[hand(BULLY,'L'),hand(BULLY,'R')]); galpha(SM['r'],.6*k,5); alight(0,(0,-3.2,4),900*k*(1+.2*sin(t*23)),(1,.3,.08)); shoot((lerp(3.4,1.2,ss(u,0,1)),-10.8,1.3),(0,0,4.3),37,(0,-1,4),3,.07); hero_lights(0,0,.8,-1)
def S_baker(t,u):
    mood('day'); crowd(t,'day',(0,4,13,15)); x,y=-10.6,7.6; put(BAKER,x,y,0,dir=(1,-.55),sc=1); idle(BAKER,t,1.3); a=t*6; arms(BAKER,(1.1+.25*sin(a),.1),(1.1-.25*sin(a),.1),.8,.8); P(BAKER,'head',-.1,0,.12*sin(t*3)); face(BAKER,t,smile=1,open=.35+.2*sin(a))
    put(NP[0],x+5.4,y-1.6,0,dir=(-1,.3),sc=.95); idle(NP[0],t); arms(NP[0],(.9,.0),(.9,0),.9,.9); face(NP[0],t,smile=1)
    halos(t,x,y,2.4,2.3,.35,BLUE); bolts(t,x,y,.4,1.9,5.2); galpha(SM['b'],.75,6); alight(0,(x+2,y-3,4),420*(1+.4*sin(t*31)),BLUE); shoot((x+8.6,lerp(-7.2,-4.6,ss(u,0,1)),3.6),(x+.9,y,3.6),42,(x,y,4),2.6); key((x+7,y-8,8),(x,y,4),450); rim((x+3,y+6,8),(x,y,4.5),500)
def S_nothing(t,u):   # small and alone, high angle
    leaves(t,0,3,11)
    mood('day'); crowd(t,'day',(4,9,10,11,16,17,18,19,0)); town_auras(t,.8); put(HERO,0,-1,0,dir=(0,-1),sc=1); idle(HERO,t,.4); P(HERO,'torso',.13); P(HERO,'head',.33); arms(HERO,(.25,-.02),(.25,-.02),.1,.1); face(HERO,t,sad=1,frown=1)
    shoot((lerp(5,3,ss(u,0,1)),-13.5,lerp(10,12,ss(u,0,1))),(0,2.2,2.2),36); hero_lights(0,-1,.7)
def S_came(t,u):
    k=ss(t,T['came'][0]-.25,T['came'][0]+.75); mood('day','dark',k); crowd(t,'panic'); town_auras(t,.7); a=ss(t,T['came'][0]+.1,T['came'][0]+1.05); z=lerp(30,0,a*a*(1.0)); king(t,0,14,z); P(KING,'armU.L',-.2,lerp(1.2,.35,a)); P(KING,'armU.R',-.2,lerp(1.2,.35,a)); smoke(t,0,14,max(0,z-3),lerp(4,8,a),3,1.5)
    beam(0,14,3.5,.8*k*(1-.5*a),VIO); alight(0,(0,10,z+6),3500*k,VIO); rim((6,24,16),(0,14,z+5),5000*k,(.5,.4,1)); storm(t,0,34,34,75,k); HIT=T['came'][0]+1.05; fl=(.5+.5*sin(int(t*9)*7.3))*k; bg.inputs[1].default_value+=.9*fl*(fl>.75); STORM.o.data.materials[0].node_tree.nodes["em"].inputs[0].default_value=(.72,.5,1,1)
    if t>HIT: STORM.o.data.materials[0].node_tree.nodes['em'].inputs[0].default_value=(.72,.5,1,1); rings(t,0,14,.4,HIT,22,.35); galpha(M_['ring'],.6,4); ROCK.set(np.stack([np.cos(ROCK.u[:,0]*2*pi)*(3+(t-HIT)*(4+9*ROCK.u[:,1])),14+np.sin(ROCK.u[:,0]*2*pi)*(3+(t-HIT)*(4+9*ROCK.u[:,1])),np.maximum(.1,(t-HIT)*(9+9*ROCK.u[:,2])-14*(t-HIT)**2)],1),.12+.3*ROCK.u[:,3]**2,t*8*(ROCK.u[:,5]-.5));
    shoot((lerp(-4.5,1.5,u),-11,1.4),(0,14,lerp(11,7.2,ss(t,T['came'][0]+.3,T['came'][0]+1.1))),30)
def S_stole(t,u):
    fog(t)
    mood('dark'); crowd(t,'drain',(13,14,15,16)); a,b=T['stole'][0]-.1,T['gone'][1]-.1; town_auras(t,1-ss(t,a+.5,b-.2)); k=pop(t,a,.6); king(t,0,4,1.2*ss(t,a,a+1),open=.6); arms(KING,(.3,1.9*k),(.3,1.9*k),.25,.25); P(KING,'head',-.25); smoke(t,0,4,0,8,2,1.3)
    halos(t,0,4,6,3.4,1.5,VIO); streams(CITY(),(0,3.4,7.4),t,a,b); g=ss(t,a+.4,b); alight(0,(0,-1,8),3800*g,VIO); alight(1,(0,4,12),1500*g,(1,.4,.3)); shoot((lerp(-7,7,ss(u,-.1,1.1)),-21,6.5),(0,4,6.2),32); rim((0,20,16),(0,4,6),4000,(.45,.4,1)); key((-9,-12,12),(0,4,5),1500,(.55,.6,1))
def S_dark(t,u):
    fog(t)
    MOOD['pre']=MOOD['dark'][:7]+(4,10)+MOOD['dark'][9:]; k=ss(t,T['dark'][0]+.05,T['dark'][0]+.7); mood('pre','dark',k+.22*(k<1)*(sin(t*61)>.2)*(1-k)); crowd(t,'sad'); king(t,0,30); smoke(t,0,24,0,9,2,1.5); alight(0,(0,24,9),1800,VIO)
    shoot((lerp(5,3,u),-27,lerp(12,15,ss(u,0,1))),(0,20,9),27); key((-14,-20,24),(0,8,0),5000,(.4,.5,1))
def duo_light(e=1): key((-6,-7,9),(0,0,4),1000*e,(.6,.68,1)); rim((5,8,10),(0,0,5),1800*e,(.55,.35,1))
def S_point(t,u):
    fog(t)
    mood('dark'); crowd(t,'sad'); put(HERO,.95,-4.5,0,dir=(-.1,1),sc=1); idle(HERO,t,.4); face(HERO,t); p=ss(t,T['point'][0]-.1,T['point'][0]+.3); n=ss(t,T['next'][0]-.15,T['next'][0]+.1); king(t,-.4,7,0,dir=(.05,-1),line='next',open=.5*abs(sin(t*11))*(1-n)); arms(KING,(.2,.3),(1.42*p,.05),.4,.12); P(KING,'head',.1-.22*(1-n)*p,0,.0); P(KING,'torso',.08*n+.03*sin(t*13)*(1-n))
    smoke(t,1.2,8,0,6,2,1.2); alight(0,(0,3,8),1500,VIO); shoot((lerp(-3.0,-2.2,u),-13.2,5.2),(.1,6,5.4),36,(-.4,6,6),4); key((-7,-4,11),(1,7,6),2200,(.6,.62,1)); rim((5,-1,8),(0,-4.5,4),700,(.5,.5,1))
def reach(t,stop=1.0,sh=0):   # king looms at -X facing +X, hero at +X facing him
    a=ss(t,T['reach'][0]-.05,T['reach'][1]+.05); q=sh*(.035*sin(t*47)+.025*sin(t*71)); put(HERO,2.25,0,0,dir=(-1,0),sc=1); idle(HERO,t,.3); king(t,lerp(-4.1,-2.0,a),0,0,dir=(1,0)); P(KING,'torso',.24*a); arms(KING,(lerp(.3,1.3,a)+q,-.06+q),(-.25*a,.3),lerp(1.2,.1,a)+q*1.5,.35); P(KING,'head',.12); legs(KING,.45*a,-.4*a,.3*a,.2)
def S_reach(t,u):
    fog(t)
    mood('dark'); crowd(t,'sad',(4,5,6,7,8,14,15,16)); reach(t); k=ss(t,T['stop'][0],T['stop'][0]+.12); P(HERO,'head',-.22,0,0); P(HERO,'torso',-.08*(1-k)); face(HERO,wide=.7*(1-k),sad=.6*(1-k)); face(KING,angry=1,smile=1-k,open=.4*(1-k),wide=k); smoke(t,-4,2,0,5,1.6,1); alight(0,(-1,-3,5),700,VIO)
    shoot((lerp(4.5,7.5,ss(u,0,1)),-18,4.6),(-.5,0,4.3),33,(0,0,4),4); duo_light(1.5); 
    if k: motes(WM,t,2.4,0,0,2.4,6,.045*k,.1)
def S_shake(t,u):
    awaken(.12+.1*sin(t*30))
    mood('dark'); reach(t,1,1); P(HERO,'head',-.18); face(HERO,t); face(KING,wide=1.1,open=.5,sad=1); smoke(t,-5,3,0,4,1.6,1); motes(WM,t,2,0,0,2.2,6,.06,.12); alight(0,(.6,-1.6,4),260,WHT); shoot((lerp(4.2,5.4,ss(u,0,1)),-13,4.9),(-.2,0,4.6),38,(.2,-.3,4),2.6); duo_light(1.2); key((-4,-7,8),(0,0,4.5),700,(.7,.74,1))
def S_reveal(t,u):   # face; the air itself starts to bend (warp added in finish.py)
    fog(t,0,4,14)
    awaken(.75*ss(t,T['invis'][0]-.1,T['invis'][0]+.5))
    mood('dark'); crowd(t,'sad',(9,10,11,3,4)); put(HERO,0,-2,0,dir=(0,-1),sc=1); idle(HERO,t,.3); k=ss(t,T['invis'][0]-.1,T['invis'][0]+.3); P(HERO,'head',lerp(.3,-.06,k)); P(HERO,'torso',.05*(1-k)-.03*k); arms(HERO,(.12,.05+.13*k),(.12,.05+.13*k),.1+.3*k,.1+.3*k); face(HERO,blink=1-k if t<T['invis'][0]+.3 else max(0,1-abs(t-T['invis'][1]+.1)/.07)*.9,angry=.55*k,wide=.15*k)
    motes(WM,t,0,-2,-.2,3.2,8,.06*(.3+k),.13+.1*k); shoot((lerp(1.9,-1.5,ss(u,-.1,1.1)),-9.6,4.35),(0,-2,4.15),56,(0,-2.6,4.6),2); key((-4,-8,7.5),(0,-2,4.4),lerp(330,600,k),(.78,.82,1)); rim((4,3,8.5),(0,-2,4.6),lerp(900,1700,k),(.7,.75,1))
def S_strong(t,u):
    fog(t)
    awaken(.8)
    mood('dark','white',.18*u); crowd(t,'look'); put(HERO,0,0,0,dir=(0,-1),sc=1); idle(HERO,t,.5); arms(HERO,(-.05,.3),(-.05,.3),.35,.35); P(HERO,'head',-.08); face(HERO,t,angry=.6); king(t,0,11,0,wide=1,smile=0,sad=1,angry=0,open=.6); P(KING,'torso',-.15); arms(KING,(1.2,.3),(1.2,.3),1.2,1.2)
    motes(WM,t,0,0,0,7,12,.1,.3); RING.set([[(cos(a)*R,sin(a)*R,.12) for a in np.linspace(0,2*pi,49)] for R in [((t*.75+i/3)%1)*13+.1 for i in range(3)]],[np.full(49,.07*(1-((t*.75+i/3)%1))) for i in range(3)],True); galpha(M_['ring'],.6,4); shoot((17*sin(lerp(-.5,.5,ss(u,-.1,1.1))),-17*cos(lerp(-.5,.5,ss(u,-.1,1.1))),2.6),(0,0,4.9),33); duo_light(1.3); alight(0,(0,-2,1),400*u,WHT)
def S_crack(t,u):
    awaken(.95)
    k=ss(t,T['crack'][0]-.02,T['crack'][0]+.75); mood('dark','white',.2+.15*u); crowd(t,'look'); put(HERO,0,0,0,dir=(0,-1),sc=1); idle(HERO,t,.4); arms(HERO,(-.1,.42),(-.1,.42),.4,.4); legs(HERO,.12,-.12,0,0); P(HERO,'head',.02); face(HERO,angry=1); cracks(k,.6+.4*sin(t*20)*.3+.4*u); debris(t,T['crack'][0]+.05,.55)
    motes(WM,t,0,0,0,6,9,.09,.5); alight(0,(0,-3.5,.8),700*k,WHT); shoot((lerp(4.5,-1.0,u),-15,1.5),(0,0,3.1),36); duo_light(1.2)
def S_moon(t,u):
    awaken(1)
    k=ss(t,T['moon'][0]+.1,T['moon'][0]+.8); mood('dark','white',.35+.5*k); emi(E['moon'],lerp(.7,6,k),tuple(lerp(a,1,k) for a in(.6,.3,.75))); emi(E['crater'],lerp(.4,3.8,k),(1,1,1)); put(HERO,0,4,0,dir=(0,1),sc=1); idle(HERO,t,.4); P(HERO,'head',-.3); arms(HERO,(0,.35),(0,.35),.3,.3); face(HERO); crowd(t,'sad',(0,1,4,5,6,14,15,16,17,18,19)); motes(WM,t,0,4,0,8,15,.12,.35)
    shoot((lerp(-1.6,-2.4,u),-10,2.5),(6.4*ss(u,-.2,.8),40,lerp(10,24,ss(u,-.2,.8))),30); rim((-4,-4,9),(0,4,4),900,(.7,.8,1))
def blast(t): return T['sun'][0]+.62
def S_sun(t,u):
    awaken(1,ss(t,blast(t)-.05,blast(t)+.35))
    b=blast(t); c=ss(t,T['sun'][0]-.1,b); k=ss(t,b,b+.18); f=ss(t,b,b+1.9); mood('dark','white',min(1,.55+.45*k)); crowd(t,'look',tuple(range(10,20))); put(HERO,0,0,1.6*c+1.0*k,dir=(0,-1),sc=1); idle(HERO,t,.4)
    arms(HERO,(lerp(.9*c,-.35,k),lerp(-.1,1.25,k)),(lerp(.9*c,-.35,k),lerp(-.1,1.25,k)),lerp(1.5*c,.15,k),lerp(1.5*c,.15,k)); P(HERO,'head',lerp(.4*c,-.28,k)); P(HERO,'torso',lerp(.25*c,-.2,k)); legs(HERO,.25,-.1,.55,.25); face(HERO,angry=1,blink=.8*(1-k),open=.9*k,wide=.3*k)
    g=max(0,t-b); king(t,2.5,9+20*(1-math.exp(-1.6*g))*(g>0),2.4*sin(min(pi,g*1.7)),wide=1,smile=0,angry=0,sad=1,open=1); P(KING,'torso',-.55*k); arms(KING,(1.6*k,.9),(1.6*k,.9),.9,.9); legs(KING,.7*k,.4*k,.3,.3)
    cracks(1,1+.6*k); debris(t,T['sun'][0]-.8,1.3); R=.1+1*c*3.2*(1-k)+k*(3+36*(1-math.exp(-1.5*g)))
    for o,q in((DOME,1),(CORE,.55)): o.hide_render=False; o.location=(0,0,4.6); o.scale=(R*q,)*3
    galpha(M_['dome'],.42*(1-.8*f),lerp(2,6,k)); galpha(M_['core'],.10*(1-.7*f),1.6); galpha(SM['w'],.0); 
    if k: storm(t,0,0,26,46,1.4,5,7,.11); STORM.o.data.materials[0].node_tree.nodes['em'].inputs[0].default_value=(1,.9,.62,1)
    if k: rings(t,0,0,.5,b,27,.55); galpha(M_['ring'],.8*(1-.5*f),7); az=lerp(.4,-.5,ss(u,-.05,1.1)); beam(-6*sin(az),6*cos(az),3.4*(1-.55*f),.5); halos(t,0,0,4.0,3.4,.5*k); rays(t,-3*sin(az),3*cos(az),6,34*k,1.5*(1-.45*f),2.6)
    u_=WM.u; q=(u_[:,0]+(t-b)*.5*k)%1; a=u_[:,1]*2*pi; e=(u_[:,2]-.35)*1.7; D=np.where(True,(1-q)*8*(1-k)+q*30*k,0)+.8; WM.set(np.stack([np.cos(a)*np.cos(e)*D,np.sin(a)*np.cos(e)*D,np.abs(4.5+np.sin(e)*D)],1),.08*(.4+u_[:,3])*(c+k)*np.where((np.sin(a)<-.5)&(D>5),0,1))   # none between lens and hero
    alight(0,(0,-6,7),500*c+1500*k*(1-.45*f),WHT); alight(1,(0,3,9),12000*k*(1-.4*f),(1,.82,.5)); shoot((21*sin(lerp(.4,-.5,ss(u,-.05,1.1))),-21*cos(lerp(.4,-.5,ss(u,-.05,1.1))),lerp(3.4,2.4,k)),(0,2,lerp(5.2,7.0,k)),32); duo_light(.9)
def S_imp(t,u):
    mood('white'); put(KING,0,0,0); king(t,0,14,0,dir=(0,-1),line='imp',wide=1.5,smile=0,sad=1.4,angry=.2); sweat(t,KING); s=.03*sin(t*37); P(KING,'torso',-.12+s); P(KING,'head',-.05+s,0,.12*sin(t*5)); arms(KING,(1.5+s,.35),(1.9-s,.1),1.1,1.55); legs(KING,.6,-.3,.8,.6); lift(KING,-.35); smoke(t,0,15,0,5,2,1.0); u_=VM.u; f=(u_[:,0]+t*.9)%1; VM.set(np.stack([(u_[:,1]-.5)*5,14+f*11,1+u_[:,2]*8],1),.2*np.sin(np.pi*f))   # his shadow blows off him
    motes(WM,t,0,8,0,7,9,.09,.4); alight(0,(0,5,5),2600,(1,.86,.6)); shoot((lerp(2.4,1.0,u),-1.2,2.4),(0,14,5.9),45,None,2,-.08); rim((-6,22,12),(0,14,6),2500,(.6,.4,1)); key((3,3,7),(0,14,6),2200,(1,.88,.65)); crowd(t,'sad',(3,4,9,10,11,12,16,17,18,19,1,2,13,14,0,15))
def S_smile(t,u):
    awaken(1,1)
    mood('white'); crowd(t,'look',(9,10,11,3,4,14,15)); put(HERO,0,-2,0,dir=(0,-1),sc=1); idle(HERO,t,.6); k=ss(t,T['smile'][0]-.05,T['smile'][0]+.45); h=T['hiding'][0]; P(HERO,'head',-.04,.09*ss(t,h-.1,h+.25),.12*sin(max(0,t-h)*9)*max(0,1-(t-h)*2.2)*(t>h)); arms(HERO,(.05,.12),(.05,.12),.25,.25)
    face(HERO,t,smile=1.1*k,open=.75*talk(t,'hiding'),angry=.35); motes(WM,t,0,-1,0,3.6,8,.08,.3); motes(GM,t,0,1,0,5,9,.09,.25); rays(t,0,1.5,4.5,12,.9,1.4); shoot((lerp(-1.8,1.5,ss(u,-.1,1.1)),-10,4.2),(0,-2,4.1),54,(0,-2.6,4.6),2.2); key((-4,-8,7.5),(0,-2,4.4),560,(1,.9,.74)); rim((4,3,8.5),(0,-2,4.6),2000,(1,.86,.6))
def S_back(t,u):
    awaken(1,1)
    a,b=T['back'][0]-.25,T['back'][1]-.05; mood('white','night',ss(u,.2,1)); crowd(t,'look'); k=ss(t,a+.8,b); [r.location.__setitem__(1,-200) for r in NP[13:17]]; town_auras(t,k); put(HERO,0,4,0,dir=(0,-1),sc=1); idle(HERO,t,.5); q=pop(t,a,.6); arms(HERO,(.3,2.2*q),(.3,2.2*q),.15,.15); P(HERO,'head',-.3); face(HERO,smile=1,open=.3); streams(CITY(),(0,4,13),t,a,b,True); CORE.hide_render=False; CORE.location=(0,4,13); CORE.scale=(2.4*(1-.6*k),)*3; galpha(M_['core'],.7,9); alight(0,(0,0,13),4500,WHT); motes(GM,t,0,4,0,13,15,.12,.2)
    if k>.6: 
        for i,r in enumerate(NP): cheer(r,t) if (i*.37)%1<(k-.6)*2.5 else None
    shoot((lerp(6,-6,ss(u,-.1,1.1)),-24,7.5),(0,4,7.2),30); key((-9,-14,12),(0,4,4),1800)
def S_lit(t,u):
    awaken(.6,1)
    k=ss(t,T['lit'][0]-.05,T['lit'][0]+.75); MOOD['pre2']=MOOD['night'][:7]+(.1,.2)+MOOD['night'][9:]; mood('pre2','night',k); crowd(t,'cheer'); town_auras(t); put(HERO,0,4,0,dir=(0,-1),sc=1); idle(HERO,t); face(HERO,t,smile=1); put(BAKER,-6,1,0,dir=(.6,-1),sc=1); cheer(BAKER,t); put(MAYOR,5.5,9,0,dir=(-.3,-1),sc=1); cheer(MAYOR,t); motes(GM,t,0,10,2,20,22,.16,.12); alight(0,(0,0,9),2200*k,(1,.75,.4)); shoot((lerp(-4,-8,ss(u,0,1)),-29,lerp(8,17,ss(u,0,1))),(0,20,10),27)
def S_day(t,u):   # walking tall, tracked from the front; the town greets him
    awaken(.25,0)
    mood('night'); a=T['day'][0]; y=10-(t-a)*3.1; crowd(t,'happy',tuple(range(16))); town_auras(t,.8); put(HERO,0,y,0,dir=(0,-1),sc=1); walk(HERO,t*6.6,.5); P(HERO,'head',-.05,0,.22*sin(t*1.7)); face(HERO,t,smile=1)
    for n in range(12):
        r=NP[n]; s=1 if n%2 else -1; x=s*(4.6+(n%3)*1.1); yy=13-n*2.1; put(r,x,yy,0,dir=(-s,(y-yy)*.12-.35),sc=.95); idle(r,t); w=ss(t,a+.05*n-.3,a+.05*n+.1); q=sin(t*9+n*2)*.3
        if n%3==2: arms(r,(1.3*w,-.15),(1.3*w,-.15),1.0+.3*abs(q)*2,1.0+.3*abs(q)*2)     # clapping
        else: arms(r,(.1,.05),(.4*w,2.35*w+q),.1,.3)                                        # waving
        face(r,t,smile=1,open=.45)
    put(BULLY,-4.7,4.6,0,dir=(1,.5),sc=1.05); idle(BULLY,t); z=ss(t,a+.9,a+1.4); P(BULLY,'torso',.55*z); P(BULLY,'head',.3*z); arms(BULLY,(.2*z,0),(1.0*z,-.2*z),.1,1.4*z); face(BULLY,t,smile=.4,sad=.7)
    shoot((lerp(1.6,-1.2,ss(u,0,1)),y-13.5,4.3),(0,y,3.9),42,(0,y,4),3.5); key((-5,y-8,9),(0,y,4),700); rim((5,y+6,9),(0,y,4.5),1500,(.5,.65,1)); motes(GM,t,0,y,0,8,11,.08,.15)
def S_end(t,u):   # alone under the white moon, then he looks back at us
    awaken(.9*ss(t,T['see'][0]+.2,T['see'][0]+.8),0)
    mood('night'); a=T['see'][0]; k=ss(t,a-.25,a+.45); put(HERO,0,8,0,yaw=lerp(pi,.32,k)); idle(HERO,t,.7); P(HERO,'head',lerp(-.25,0,k),0,-.18*k); arms(HERO,(.05,.08),(lerp(.05,.62,ss(t,a+.3,a+.8)),.02),.15,lerp(.15,1.75,ss(t,a+.3,a+.8))); face(HERO,t,smile=.95*k,wide=.15*k); kk=ss(t,a+.35,a+1.0); motes(WM,t,0,8,0,3.6,8,.04+.03*kk,.16); motes(GM,t,0,14,0,16,16,.12,.1)
    shoot((lerp(2.2,-1.6,ss(u,-.1,1.05)),-6.5,2.3),(.9,8,6.3),33,(0,8,4),4); key((-4,0,8),(0,8,4.2),650,(1,.85,.65)); rim((4.5,13,9),(0,8,4.6),1900,(.75,.84,1)); emi(E['moon'],2.6,(1,1,1))
SHOTS=[(0,S_town),('red',S_power),('me',S_me),('laugh',S_laugh),('mayor',S_mayor),('bully',S_bully),('baker',S_baker),('nothing',S_nothing),('came',S_came),('stole',S_stole),('dark',S_dark),('point',S_point),('reach',S_reach),('shake',S_shake),('missing',S_reveal),('strong',S_strong),('crack',S_crack),('moon',S_moon),('sun',S_sun),('imp',S_imp),('smile',S_smile),('back',S_back),('lit',S_lit),('day',S_day),('power',S_end)]
TS=[0 if a==0 else T[a][0]-(.3 if a=='came' else .1) for a,_ in SHOTS]+[END]
if __name__=='__main__': main(SHOTS,TS)
