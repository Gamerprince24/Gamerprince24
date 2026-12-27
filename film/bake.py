"""Bakes state(t) into real keyframes, so the scene plays and can be edited in Blender. Called by: film.py blend OUT.blend"""
import bpy, numpy as np, os
from mathutils import Euler
def lin(x,y,tol):   # drop keys a straight line already covers (Douglas-Peucker)
    keep={0,len(x)-1}; st=[(0,len(x)-1)]
    while st:
        a,b=st.pop()
        if b-a<2: continue
        d=abs(y[a+1:b]-(y[a]+(y[b]-y[a])*(x[a+1:b]-x[a])/(x[b]-x[a]))); i=int(d.argmax())
        if d[i]>tol: i+=a+1; keep.add(i); st+=[(a,i),(i,b)]
    return sorted(keep)
def curve(act,idb,path,i,x,y,tol,step=False):
    fc=act.fcurve_ensure_for_datablock(idb,path,index=i) if i>=0 else act.fcurve_ensure_for_datablock(idb,path)
    k=[0]+[j for j in range(1,len(y)) if y[j]!=y[j-1]] if step else lin(x,y,tol); k=np.array(k); kp=fc.keyframe_points; kp.add(len(k))
    kp.foreach_set('co',np.stack([x[k],y[k]],1).ravel().astype(np.float32)); kp.foreach_set('interpolation',np.full(len(k),0 if step else 1,np.int32)); fc.update()
def slots():   # (datablock, path, getter owner, attribute): everything state() can touch
    o_=list(bpy.data.objects)
    for o in o_:
        for a in('location','rotation_euler','scale','hide_render'): yield o,a,o,a
        if o.type=='ARMATURE':
            for b in o.pose.bones:
                for a in('location','rotation_euler'): yield o,b.path_from_id(a),b,a
    for m in bpy.data.meshes:
        if m.shape_keys:
            for kb in m.shape_keys.key_blocks[1:]: yield m.shape_keys,kb.path_from_id('value'),kb,'value'
    for l in bpy.data.lights: yield l,'energy',l,'energy'; yield l,'color',l,'color'
    for c in bpy.data.cameras:
        yield c,'lens',c,'lens'
        for a in('use_dof','focus_distance','aperture_fstop'): yield c,'dof.'+a,c.dof,a
    for g in bpy.data.node_groups:   # the glow hulls' slide behind the body
        if g.name.startswith('back'):
            for k in('Scale','Translation'): q=g.nodes['t'].inputs[k]; yield g,q.path_from_id('default_value'),q,'default_value'
    for g in bpy.data.node_groups:   # a body eaten away
        if g.name=='dissolve': q=next(n for n in g.nodes if n.type=='COMPARE').inputs[1]; yield g,q.path_from_id('default_value'),q,'default_value'
    for q in(*bpy.data.materials,*bpy.data.worlds):
        nt=q.node_tree
        for n in nt.nodes if nt else():
            for s in n.inputs:
                if hasattr(s,'default_value') and not s.is_linked and s.type in('VALUE','RGBA'): yield nt,s.path_from_id('default_value'),s,'default_value'
            if n.type=='VALTORGB':
                for e in n.color_ramp.elements: yield nt,e.path_from_id('color'),e,'color'
def bake(out,state,FX,END,FPS,shots,audio):
    SC=bpy.context.scene; N=int(END*FPS); cuts=[int(np.ceil(t*FPS-1e-4)) for t,_ in shots]
    F=sorted({*range(0,N,2),N-1,*cuts,*(c-1 for c in cuts if c)}); x=np.array(F,float); fx=[o for o in FX if len(o.data.vertices)>0 and o.name not in('AuraDome','AuraCore')]
    edge={*cuts,*(c-1 for c in cuts)}   # big creatures: a shape every 8th frame and at each cut, straight lines between
    S=list(slots()); rows=[]; co={o.name:{} for o in fx}
    for f in F:
        state(f/FPS); r=[]
        for _,_,o,a in S: v=getattr(o,a); r.append(tuple(v) if hasattr(v,'__len__') else(float(v),))
        rows.append(r)
        for o in fx:
            if not o.hide_render and (len(o.data.vertices)<3000 or f%8==0 or f in edge): c=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',c); co[o.name][f]=c
        if f%300==0: print('sampled',f,flush=True)
    acts={}
    def act(idb):
        if idb.as_pointer() not in acts:
            a=acts[idb.as_pointer()]=bpy.data.actions.new('Film '+idb.name); (idb.animation_data or idb.animation_data_create()).action=a
        return acts[idb.as_pointer()]
    n=0
    for j,(idb,path,o,a) in enumerate(S):
        Y=np.array([r[j] for r in rows]); v=getattr(o,a)
        if not(abs(Y-Y[0])>1e-6).any(): continue
        if a=='rotation_euler':
            e=Euler(Y[0]); 
            for k in range(1,len(Y)): q=Euler(Y[k]); q.make_compatible(e); Y[k]=q; e=q
        vec=hasattr(v,'__len__'); step=isinstance(v,bool); tol=max(1e-4,3e-4*np.ptp(Y)) if a in('energy','default_value') else 4e-4
        for i in range(Y.shape[1]):
            if np.ptp(Y[:,i])>1e-6: curve(act(idb),idb,path,i if vec else -1,x,Y[:,i],tol,step); n+=1
        if a=='hide_render': curve(act(idb),idb,'hide_viewport',-1,x,Y[:,0],0,True)
    for o in fx:   # particles, trails and lightning: one absolute shape key per sampled frame
        D=co[o.name]
        if not D: continue
        for f,c in D.items(): kb=o.shape_key_add(name=f'f{f:05d}',from_mix=False); kb.data.foreach_set('co',c)
        K=o.data.shape_keys; K.use_relative=False; fr=np.array(list(D),float); pos=np.array([kb.frame for kb in K.key_blocks])
        fc=act(K).fcurve_ensure_for_datablock(K,'eval_time'); fc.keyframe_points.add(len(fr)); fc.keyframe_points.foreach_set('co',np.stack([fr,pos],1).ravel().astype(np.float32)); fc.keyframe_points.foreach_set('interpolation',np.ones(len(fr),np.int32)); fc.update()
        for kb in K.key_blocks: kb.interpolation='KEY_LINEAR'
    SC.frame_start,SC.frame_end=0,N-1; SC.render.fps=FPS; SC.sync_mode='AUDIO_SYNC'
    for c,(_,name) in zip(cuts,shots): SC.timeline_markers.new(name,frame=c)
    s=SC.sequence_editor_create().strips.new_sound('Voice, music, SFX',os.path.abspath(audio),1,0); s.sound.pack()
    SC.frame_set(0); bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(out),compress=True); print('curves',n,'actions',len(acts),'MB',os.path.getsize(out)/1e6)
