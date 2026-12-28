"""Reference sheet of the hero, drawn from the film's own model: ref.py OUT.png"""
import sys,os
F=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,F); OUT=sys.argv[1]; sys.argv=['film4.py','plan']; g={'__name__':'__main__','__file__':F+'/film4.py'}
exec(compile(open(F+'/film4.py').read(),'film4.py','exec'),g); globals().update({k:v for k,v in g.items() if k[:2]!='__'}); import stage,bpy; from PIL import Image,ImageDraw,ImageFont,ImageFilter
R=stage.R; R.film_transparent=True; R.image_settings.file_format='PNG'; R.image_settings.color_mode='RGBA'; stage.SC.eevee.taa_render_samples=16
def shot(name,v,az=0.,z=2.75,d=17.,tz=2.75,lens=88,wh=(520,700),fc={},fn=None,lift=0,pitch=0):
    for o in stage.SC.objects:
        if o.type=='MESH': o.hide_render=True
    for c in KA.children: c.hide_render=False
    pose(KA,v) if fn is None else fn(); body(KA,0,0,lift,yaw=0,pitch=pitch); face(KA,**fc); shoot((sin(az)*d,-cos(az)*d,z),(0,0,tz),lens)
    for l in LAMPS: l.data.energy=0
    aim=stage.aim; stage.key((sin(az-.6)*9,-cos(az-.6)*9,9),(0,0,3),2600,(1,.95,.88)); stage.rim((sin(az+2.6)*8,-cos(az+2.6)*8,8),(0,0,3),2400,(.6,.75,1)); stage.alight(0,(sin(az+.9)*8,-cos(az+.9)*8,3),700,(.75,.85,1)); stage.sun((.7,0,az+.5),1.2,(1,.97,.92))
    R.resolution_x,R.resolution_y,R.resolution_percentage=*wh,100; R.filepath=OUT+'_t.png'; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); return name,Image.open(OUT+'_t.png').convert('RGBA')
st=B(t=(0,0,0),h=(0,0,0),l=(.05,.10,0),r=(.05,.10,0),el=.12,er=.12)
A=[shot('FRONT',st),shot('THREE-QUARTER',st,-.75),shot('SIDE',st,-pi/2),shot('BACK',st,pi)]
h=dict(z=4.75,d=8.,tz=4.45,lens=62,wh=(520,560))
E=[shot('NEUTRAL',st,-.35,**h),shot('ANGRY',B(h=(.16,0,0)),-.20,fc=dict(angry=1,sad=0,open=.12),**{**h,'z':4.3}),shot('SHOCKED',B(h=(-.08,0,0)),-.35,fc=dict(wide=1,open=.8,sad=.3),**h),shot('HAPPY',B(h=(-.06,.08,0)),-.35,fc=dict(smile=1,open=.55),**h)]
M=[shot('WALKING',0,-.95,fn=lambda:walk(KA,.9,.62)),shot('RUNNING',0,-1.05,fn=lambda:run(KA,1.2),pitch=.16,tz=2.6),
   shot('JUMPING',B(t=(-.10,0,.15),h=(-.25,0,0),l=(1.5,1.15,0),r=(2.0,1.2,0),el=.35,er=.45,a=(1.15,.12),b=(-.35,.12),ka=1.35,kb=.9),.45,lift=.55,fc=dict(open=.4,wide=.3)),
   shot('ACTION',B(t=(.22,.05,.55),h=(-.05,0,-.45),l=(1.0,.35,0),r=(1.62,.05,0),el=1.5,er=.05,a=(.75,.18),b=(-.55,.18),ka=.75,kb=.25,z=-.35),.55,fc=dict(angry=1,open=.5))]
os.remove(OUT+'_t.png'); W,H=2200,2370; im=Image.new('RGB',(W,H),(24,22,28)); d=ImageDraw.Draw(im); f=lambda n,s:ImageFont.truetype(F+'/'+n,s)
for y in range(H): d.line([(0,y),(W,y)],fill=tuple(int(a+(b-a)*y/H) for a,b in zip((52,48,60),(18,16,22))))
d.text((W/2,92),'KAEL',font=f('CinzelDecorative-Black.ttf',104),fill=(246,214,140),anchor='mm'); d.text((W/2,172),'PERMANENT HERO  ·  REFERENCE SHEET',font=f('Cinzel.ttf',36),fill=(214,208,200),anchor='mm')
y=220
for row,hh in((A,740),(E,600),(M,740)):
    for i,(n,p) in enumerate(row):
        x=40+i*532; d.rounded_rectangle([x,y,x+520,y+hh],22,fill=(64,60,74),outline=(150,126,80),width=2); im.paste(p,(x,y+4),p.split()[3]); d.rounded_rectangle([x+110,y+hh-46,x+410,y+hh-8],14,fill=(28,25,33)); d.text((x+260,y+hh-27),n,font=f('Cinzel.ttf',28),fill=(246,214,140),anchor='mm')
    y+=hh+22
im.save(OUT); print('sheet',im.size)
