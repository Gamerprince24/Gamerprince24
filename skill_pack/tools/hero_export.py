"""Writes the hero as files any Blender opens: hero.blend (rig, faces, a pose library on the timeline, light and camera), hero.glb, and his reference pictures.
hero_export.py OUTFOLDER      (WORK = a work/FILM folder with timing.json and env.npy, any film will do)"""
import sys,os,math; O=os.path.abspath(sys.argv[1]); H=os.path.dirname(os.path.abspath(__file__)); CD_=next(p for p in(H+'/../code',H+'/../..') if os.path.isdir(p+'/film4')); os.makedirs(O,exist_ok=True)
sys.argv=['x','plan']; sys.path[:0]=[CD_+'/film4',CD_+'/film3',CD_+'/film2',CD_+'/film']
from moves import *
import stage,bpy; from PIL import Image,ImageDraw,ImageFont
SC=stage.SC; r=K.hero(); r.children[0].name='HeroBody'; r.name='Hero'; r['s']=.2; r['sc']=1.; r['ax']=1.51; r.rotation_mode='XYZ'
i_=bpy.data.materials['eye_lit'].node_tree.nodes['Principled BSDF'].inputs; i_['Base Color'].default_value=i_['Emission Color'].default_value=(1,.55,.08,1); i_['Emission Strength'].default_value=2.2   # power is gold
bpy.context.view_layer.update(); keep={r,*r.children_recursive}; [bpy.data.objects.remove(o,do_unlink=True) for o in list(bpy.data.objects) if o not in keep]
def lamp(n,p,t,e,c,size=4): d=bpy.data.lights.new(n,'AREA'); d.energy,d.color,d.size=e,c,size; o=bpy.data.objects.new(n,d); SC.collection.objects.link(o); o.location=p; o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler(); return o
lamp('Key',(-5,-8,8),(0,0,3.5),1500,(1,.93,.84)); lamp('Rim',(4,7,8),(0,0,3.5),1900,(.55,.7,1)); lamp('Fill',(7,-6,3),(0,0,3),420,(.7,.8,1)); w=bpy.data.worlds.new('Studio'); w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.10,.14,1); SC.world=w
c=bpy.data.objects.new('Camera',bpy.data.cameras.new('Camera')); SC.collection.objects.link(c); SC.camera=c; R=SC.render; R.engine='BLENDER_EEVEE'; SC.eevee.taa_render_samples=16; SC.view_settings.exposure=.2
def cam(az,d,z,tz,lens): c.data.lens=lens; p=V((sin(az)*d,-cos(az)*d,z)); c.location=p; c.rotation_euler=(V((0,0,tz))-p).to_track_quat('-Z','Y').to_euler()
def pic(name,v,az,fc={},d=17.,z=3.,tz=2.75,lens=78,wh=(520,700)):
    (v() if callable(v) else pose(r,v)); face(r,**fc); cam(az,d,z,tz,lens); R.resolution_x,R.resolution_y=wh; R.resolution_percentage=100; R.image_settings.file_format='PNG'; R.filepath=O+'/_t.png'; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); return name,Image.open(O+'/_t.png').convert('RGB')
f=lambda s:ImageFont.truetype(CD_+'/film4/Cinzel.ttf',s)
def sheet_(P,out,cols=4):
    w_,h_=P[0][1].size; im=Image.new('RGB',(cols*w_,-(-len(P)//cols)*(h_+44)),(18,17,22)); d=ImageDraw.Draw(im)
    for i,(n,p) in enumerate(P): x,y=i%cols*w_,i//cols*(h_+44); im.paste(p,(x,y)); d.text((x+w_/2,y+h_+22),n,font=f(26),fill=(246,214,140),anchor='mm')
    im.save(O+'/'+out,quality=92); print(out,im.size,flush=True)
st=B(l=(.05,.10,0),r=(.05,.10,0),el=.12,er=.12); FC=dict(calm={},happy=dict(smile=1,open=.5),angry=dict(angry=1,open=.35,frown=.3),fear=dict(wide=.9,sad=.5,open=.3,frown=.5),grief=dict(sad=1,blink=.3,frown=.6),cold=dict(angry=.45,smile=.25),pain=dict(blink=.8,angry=.5,open=.5,frown=.5),power=dict(lit=1,angry=.5))
if 'fast' not in os.environ:
    sheet_([pic('FRONT',st,0),pic('THREE-QUARTER',st,-.75),pic('SIDE',st,-pi/2),pic('BACK',st,pi)],'hero_turnaround.jpg')
    sheet_([pic(n.upper(),B(h=((.12 if n in('cold','angry') else -.04),0,0)),-.35,q,d=8.,z=4.6,tz=4.5,lens=58,wh=(520,520)) for n,q in FC.items()],'hero_faces.jpg')
# ---- the pose library: one pose every 10 pictures, a marker with its name on each; then a walk and a run you can loop
bones=r.pose.bones; ks=r.children[0].data.shape_keys.key_blocks; F=1; R.fps=60
def key_(fr): [(b.keyframe_insert('rotation_euler',frame=fr),b.keyframe_insert('location',frame=fr)) for b in bones]
for n,v in PO.items(): pose(r,v); key_(F); SC.timeline_markers.new(n,frame=F); F+=10
for n,fn,k in(('WALK loop',walk,30),('RUN loop',run,20)):
    F+=10; SC.timeline_markers.new(n,frame=F)
    for i in range(0,2*k+1,2): fn(r,pi*i/k); key_(F+i)
    F+=2*k; SC.timeline_markers.new(n+' end',frame=F)
SC.frame_start,SC.frame_end=1,F; R.resolution_x,R.resolution_y=1080,1920; R.image_settings.file_format='JPEG'; R.filepath='//hero_'; cam(-.5,15,3.6,2.9,50); face(r); SC.frame_set(1)
[os.path.exists(O+'/_t.png') and os.remove(O+'/_t.png')]; bpy.data.orphans_purge(do_recursive=True); bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=O+'/hero.blend',compress=True); print('poses',len(PO),'frames',F,'bones',[b.name for b in bones],'faces',[k.name for k in ks][1:])
try: bpy.ops.export_scene.gltf(filepath=O+'/hero.glb',export_animations=True,export_cameras=False,export_lights=False)
except Exception as e: print('no glb:',str(e)[:200])
print({n:os.path.getsize(O+'/'+n)>>10 for n in os.listdir(O)})
