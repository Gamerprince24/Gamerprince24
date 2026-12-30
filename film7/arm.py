# re-render only the corner of the picture that holds a jacket's shoulder top. arm.py OUT START END STEP [list]
import sys,os,time,json
A=sys.argv[1:]; sys.argv=['film7.py','plan']; F='run7/film7/film7.py'; sys.path.insert(0,os.path.abspath('run7/film7'))
g={'__name__':'arm','__file__':os.path.abspath(F)}; exec(compile(open(F).read(),F,'exec'),g)
import bpy; from bpy_extras.object_utils import world_to_camera_view as wv; from mathutils import Vector as V
st=g['state']; e=st.__globals__; e['SHOTS']=[(a,f) for a,f in g['SH']]; e['TS']=[a for a,_ in g['SH']]+[g['END']]
SC=bpy.context.scene; R=SC.render; R.resolution_percentage=120; W,H=1296,2304; os.makedirs(A[0],exist_ok=True)
def tops():
    cam=SC.camera; c=cam.matrix_world.translation; O=[]
    for k,r in zip('NMTL',g['FOUR']):
        if r.children[0].hide_render: continue
        for s,S in((-1,'R'),(1,'L')):
            b=r.pose.bones['armU.'+S]; m=r.matrix_world@b.matrix@b.bone.matrix_local.inverted(); p=[m@V((s*1.51+x*.57,y*.57,z)) for z in(4.02,) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]
            n=(p[1]-p[0]).cross(p[3]-p[0]); mid=sum(p,V())/4; n=n if n.dot(m@V((s*1.51,0,5))-mid)>0 else -n
            if n.normalized().dot((c-mid).normalized())<.01: continue
            q=[wv(SC,cam,v) for v in p]
            if min(v.z for v in q)<.05: continue
            a=abs(sum(q[i].x*q[(i+1)%4].y-q[(i+1)%4].x*q[i].y for i in range(4)))/2*1080*1920
            x0,x1=max(0,min(v.x for v in q)),min(1,max(v.x for v in q)); y0,y1=max(0,min(v.y for v in q)),min(1,max(v.y for v in q))
            if a>300 and x1-x0>.004 and y1-y0>.002: O.append((k+S,round(a),(x0,y0,x1,y1)))
    return O
fr=[int(x) for x in A[4].split(',')] if len(A)>4 else range(int(A[1]),int(A[2]),int(A[3]))
for f in fr:
    o=f'{A[0]}/{f:05d}'
    if os.path.exists(o+'.json'): continue
    t=time.time(); i,_=st(f/60); t1=time.time()-t; T=tops(); J=dict(shot=e['SHOTS'][i][1].__name__,tops=T); t=time.time()
    if T and 'dry' not in os.environ:
        d=(10/W,10/H); x0=int(max(0,min(q[2][0] for q in T)-d[0])*W); y0=int(max(0,min(q[2][1] for q in T)-d[1])*H); x1=int(min(1,max(q[2][2] for q in T)+d[0])*W); y1=int(min(1,max(q[2][3] for q in T)+d[1])*H)
        R.use_border=True; R.use_crop_to_border=True; R.border_min_x,R.border_max_x,R.border_min_y,R.border_max_y=(x0+.001)/W,(x1+.001)/W,(y0+.001)/H,(y1+.001)/H; J['box']=(x0,H-y1,x1,H-y0); R.image_settings.quality=97; R.filepath=o+'.jpg'; bpy.ops.render.render(write_still=True)
    json.dump(J,open(o+'.json','w')); print('arm',f,J['shot'],[q[:2] for q in T],round(t1,2),round(time.time()-t,2),J.get('box'),flush=True)
