"""THE REAL HERO IN ANY BLENDER 5, ONE FILE, NOTHING TO INSTALL.   Use this when the AI cannot run Blender itself.

HOW TO RUN: Blender > "Scripting" tab > open this file > set HERO below > press Run (the triangle).
Then numpad 0 (camera), "Rendered" view (top right), Space to play.  Finished film: Render > Render Animation.
WARNING: it empties the open scene first, so run it in a new file.

An AI that writes a new scene keeps PART 1 as it is and rewrites only PART 2.
"""
HERO = ''          # full path of character/hero.blend, for example r'C:\Users\me\KISHH_STUDIO\character\hero.blend'. Empty: looks next to this file

# =============================================================== PART 1: THE KIT (do not change)
import bpy, math, os, random
from mathutils import Vector as V, Matrix, Euler
sin, cos, pi = math.sin, math.cos, math.pi
here = os.path.dirname(os.path.abspath(bpy.context.space_data.text.filepath if getattr(bpy.context, 'space_data', None) and getattr(bpy.context.space_data, 'text', None) else globals().get('__file__', '.')))
HERO = HERO or next((p for p in (here + '/hero.blend', here + '/../character/hero.blend', here + '/../../character/hero.blend') if os.path.exists(p)), '')
assert os.path.exists(HERO), 'Set HERO at the top of the script to the place where hero.blend is'
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
SC = bpy.context.scene; SC.timeline_markers.clear(); SC.render.fps = 60; SC.render.resolution_x, SC.render.resolution_y = 1080, 1920; SC.render.engine = 'BLENDER_EEVEE'; SC.view_settings.view_transform = 'Standard'; SC.view_settings.exposure = -.15   # Standard keeps gold gold; the usual AgX turns it to salmon

def F(seconds): return int(round(seconds * 60)) + 1                 # seconds -> frame

def pose_values(t=(0,0,0), h=(0,0,0), l=(0,.06,0), r=(0,.06,0), el=.15, er=.15, a=(0,0), b=(0,0), ka=0, kb=0, z=0):
    """radians. t torso, h head: (forward, sideways, turn). l r upper arms: (forward/up, out, turn), el er elbows. a b left/right leg: (forward, out), ka kb knees, z hips down"""
    return dict(t=t, h=h, l=l, r=r, el=el, er=er, a=a, b=b, ka=ka, kb=kb, z=z)
POSES = {
#POSES#
}

class Hero:
    """h = Hero(); h.at(second, 'guard', x, y, z, yaw) ; h.face(second, angry=1) ; h.walk(from, to, (x,y), (x,y))    yaw 0 looks along -Y, pi along +Y"""
    def __init__(s, name='Hero', scale=1.0):
        with bpy.data.libraries.load(HERO) as (src, dst): dst.objects = [n for n in src.objects if n in ('Hero', 'HeroBody')]
        for o in dst.objects: SC.collection.objects.link(o)
        s.rig = next(o for o in dst.objects if o.type == 'ARMATURE'); s.body = next(o for o in dst.objects if o.type == 'MESH'); s.rig.animation_data_clear(); s.rig.scale = (scale,) * 3; s.rig.rotation_mode = 'XYZ'
        s.keys = s.body.data.shape_keys.key_blocks; s.body.data.shape_keys.animation_data_clear(); s.now = {}
        for k in s.keys[1:]: k.value = 0
    def bone(s, b, x=0, out=0, z=0):
        q = 1 if b.endswith('.L') else -1
        R = Matrix.Rotation(z, 3, 'Z') @ (Matrix.Rotation(out, 3, 'Y') @ Matrix.Rotation(x, 3, 'X') if b in ('torso', 'head') else Matrix.Rotation(-q * out, 3, 'Y') @ Matrix.Rotation(-x, 3, 'X'))
        B = s.rig.data.bones[b].matrix_local.to_3x3(); pb = s.rig.pose.bones[b]; pb.rotation_mode = 'XYZ'; pb.rotation_euler = (B.inverted() @ R @ B).to_euler('XYZ', s.now.get(b, Euler())); s.now[b] = pb.rotation_euler.copy()
    def pose(s, sec, p, ease='s'):
        """ease: how it ARRIVES. s smooth, i slow then fast (a blow), o fast then settling (a landing)"""
        p = POSES[p] if isinstance(p, str) else p; prev = getattr(s, 'last', None)
        s.bone('torso', *p['t']); s.bone('head', *p['h']); s.bone('armU.L', *p['l']); s.bone('armU.R', *p['r']); s.bone('armL.L', p['el']); s.bone('armL.R', p['er']); s.bone('legU.L', *p['a']); s.bone('legU.R', *p['b']); s.bone('legL.L', -p['ka']); s.bone('legL.R', -p['kb'])
        tb = s.rig.pose.bones['torso']; tb.location = tb.bone.matrix_local.to_3x3().inverted() @ V((0, 0, p['z']))
        for b in ('torso', 'head', 'armU.L', 'armU.R', 'armL.L', 'armL.R', 'legU.L', 'legU.R', 'legL.L', 'legL.R'): s.rig.pose.bones[b].keyframe_insert('rotation_euler', frame=F(sec))
        tb.keyframe_insert('location', frame=F(sec)); s.arrive(sec, ease)
    def place(s, sec, x, y, z=0, yaw=0): s.rig.location = (x, y, z); s.rig.rotation_euler = (0, 0, yaw); s.rig.keyframe_insert('location', frame=F(sec)); s.rig.keyframe_insert('rotation_euler', frame=F(sec))
    def at(s, sec, p, x, y, z=0, yaw=0, ease='s'): s.place(sec, x, y, z, yaw); s.pose(sec, p, ease)
    def arrive(s, sec, ease):                                          # the shape of the curve INTO this pose belongs to the key before it
        for c in curves(s.rig):
            ks = sorted(c.keyframe_points, key=lambda k: k.co.x); i = next((i for i, k in enumerate(ks) if round(k.co.x) == F(sec)), 0)
            if i: k = ks[i - 1]; k.interpolation = {'s': 'SINE', 'i': 'CUBIC', 'o': 'CUBIC', 'l': 'LINEAR'}[ease]; k.easing = {'s': 'EASE_IN_OUT', 'i': 'EASE_IN', 'o': 'EASE_OUT', 'l': 'AUTO'}[ease]
    def face(s, sec, **k):
        """blink wide smile frown open angry sad lookL lookR lit. Not named = 0. Fear is wide+sad+frown, never open alone"""
        for b in s.keys[1:]:
            v = k.get(b.name, 0)
            if v or b.name in ('blink', 'open', 'angry', 'sad', 'smile', 'frown', 'wide', 'lit', 'lookL', 'lookR'): b.value = v; b.keyframe_insert('value', frame=F(sec))
    def blink(s, sec):
        b = s.keys['blink']
        for q, v in ((-.05, 0), (0, 1), (.08, 0)): b.value = v; b.keyframe_insert('value', frame=F(sec + q))
    def talk(s, start, end, k=.55, seed=1):                            # no sound file needed: a mouth that opens unevenly, about 5 times a second
        q = random.Random(seed); t = start; b = s.keys['open']; b.value = 0; b.keyframe_insert('value', frame=F(start - .04)); up = True
        while t < end: b.value = q.uniform(.55, 1) * k if up else q.uniform(0, .2) * k; b.keyframe_insert('value', frame=F(t)); t += q.uniform(.07, .14); up = not up
        b.value = 0; b.keyframe_insert('value', frame=F(end + .05))
    def walk(s, t0, t1, p, q, run=False):
        """step length fits the way, so feet do not slide"""
        d = math.dist(p, q); n = max(1, round(d / (3.9 if run else 2.15))); yaw = math.atan2(q[0] - p[0], -(q[1] - p[1])); m = n * 8
        for i in range(m + 1):
            u = i / m; ph = pi * n * u; w = 1.05 if run else .55; g = sin(ph); c = cos(ph); lean = .28 if run else .04; e = 1.4 if run else .25
            s.pose(t0 + (t1 - t0) * u, pose_values(t=(lean, .03 * g, .07 * g), h=(0, 0, -.05 * g), l=(-g * w * .9, .05, 0), r=(g * w * .9, .05, 0), el=e + .2 * max(0, -g), er=e + .2 * max(0, g), a=(g * w, 0), b=(-g * w, 0), ka=w * 1.1 * max(0, c), kb=w * 1.1 * max(0, -c), z=.07 * abs(c) * w - .03), 'l')
            s.place(t0 + (t1 - t0) * u, p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u, 0, yaw)
            for c_ in curves(s.rig):
                for k in c_.keyframe_points:
                    if F(t0) <= k.co.x < F(t1): k.interpolation = 'LINEAR'
    def breathe(s, t0, t1):                                            # nobody stands like a statue
        t = t0
        while t < t1: s.rig.scale.z = s.rig.scale.x * (1 + .006 * sin(t * 2.3)); s.rig.keyframe_insert('scale', index=2, frame=F(t)); t += .25

def curves(o):
    a = o.animation_data and o.animation_data.action
    if not a: return []
    return [c for l in a.layers for st in l.strips for b in st.channelbags for c in b.fcurves]
def mat(name, col, rough=.6, metal=0., glow=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; i = m.node_tree.nodes['Principled BSDF'].inputs; i['Base Color'].default_value = (*col, 1) if not glow else (0, 0, 0, 1); i['Roughness'].default_value = rough; i['Metallic'].default_value = metal; i['Emission Color'].default_value = (*col, 1); i['Emission Strength'].default_value = glow; return m
def stone(name, a, b, crack=None, scale=.4):                            # patches, grain, joints that can glow
    m = mat(name, a, .8); t = m.node_tree; N = t.nodes.new; L = t.links.new; P_ = t.nodes['Principled BSDF']; g = N('ShaderNodeNewGeometry'); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 6; L(g.outputs['Position'], n.inputs['Vector']); r = N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .35, .65; r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*a, 1), (*b, 1); L(n.outputs[0], r.inputs[0])
    v = N('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = scale; L(g.outputs['Position'], v.inputs['Vector']); q = N('ShaderNodeMapRange'); q.inputs['From Max'].default_value = .022; L(v.outputs[0], q.inputs[0]); x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value = (*(c * .12 for c in a), 1); L(q.outputs[0], x.inputs[0]); L(r.outputs[0], x.inputs[7]); L(x.outputs[2], P_.inputs['Base Color'])
    u = N('ShaderNodeBump'); u.inputs['Strength'].default_value = .5; L(q.outputs[0], u.inputs['Height']); L(u.outputs[0], P_.inputs['Normal'])
    if crack: P_.inputs['Emission Color'].default_value = (*crack, 1); o = N('ShaderNodeMath'); o.operation = 'MULTIPLY_ADD'; o.inputs[1].default_value = -.9; o.inputs[2].default_value = .9; L(q.outputs[0], o.inputs[0]); e = N('ShaderNodeVectorMath'); e.operation = 'LENGTH'; L(g.outputs['Position'], e.inputs[0]); y = N('ShaderNodeMapRange'); y.inputs['From Min'].default_value, y.inputs['From Max'].default_value, y.inputs['To Min'].default_value, y.inputs['To Max'].default_value = 3, 24, 1, 0; L(e.outputs['Value'], y.inputs[0]); z = N('ShaderNodeMath'); z.operation = 'MULTIPLY'; L(o.outputs[0], z.inputs[0]); L(y.outputs[0], z.inputs[1]); L(z.outputs[0], P_.inputs['Emission Strength'])   # glows near the middle of the place only
    return m
def mesh(name, vs, fs, m, at=(0, 0, 0), rot=(0, 0, 0), bevel=0., smooth=False):
    d = bpy.data.meshes.new(name); d.from_pydata(vs, [], fs); d.materials.append(m); o = bpy.data.objects.new(name, d); SC.collection.objects.link(o); o.location, o.rotation_euler = at, rot
    if bevel: b = o.modifiers.new('soft', 'BEVEL'); b.width, b.segments = bevel, 2
    if smooth: d.polygons.foreach_set('use_smooth', [True] * len(d.polygons))
    return o
def box(name, size, m, at, rot=(0, 0, 0), bevel=.06): x, y, z = (q / 2 for q in size); return mesh(name, [(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)], [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], m, at, rot, bevel)
def lathe(name, prof, m, at, n=24, rot=(0, 0, 0)): vs = [(cos(2*pi*k/n)*r, sin(2*pi*k/n)*r, z) for r, z in prof for k in range(n)]; return mesh(name, vs, [(j*n+k, j*n+(k+1)%n, (j+1)*n+(k+1)%n, (j+1)*n+k) for j in range(len(prof)-1) for k in range(n)], m, at, rot, 0, True)   # columns, bowls, bells, rings
def key(o, what, sec, v, ease=None):
    setattr(o, what, v); o.keyframe_insert(what, frame=F(sec))
def only(o, t0, t1):                                                    # exists between two seconds
    for t, h in ((0, True), (t0, False), (t1, True)):
        for w in ('hide_render', 'hide_viewport'): key(o, w, t, h)
def sun(turn, power, col): d = bpy.data.lights.new('Sun', 'SUN'); d.energy, d.color, d.angle = power, col, .03; o = bpy.data.objects.new('Sun', d); SC.collection.objects.link(o); o.rotation_euler = turn; return o
def lamp(at, power, col, size=3, target=None): d = bpy.data.lights.new('Lamp', 'AREA' if target else 'POINT'); d.energy, d.color = power, col; o = bpy.data.objects.new('Lamp', d); SC.collection.objects.link(o); o.location = at; (setattr(d, 'size', size), setattr(o, 'rotation_euler', (V(target) - V(at)).to_track_quat('-Z', 'Y').to_euler())) if target else setattr(d, 'shadow_soft_size', size); return o
def sky(low, high, power=1.):
    w = bpy.data.worlds.new('Sky'); w.use_nodes = True; t = w.node_tree; g = t.nodes.new('ShaderNodeTexCoord'); s = t.nodes.new('ShaderNodeSeparateXYZ'); r = t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*low, 1), (*high, 1); r.color_ramp.elements[1].position = .55; t.links.new(g.outputs['Generated'], s.inputs[0]); t.links.new(s.outputs[2], r.inputs[0]); t.links.new(r.outputs[0], t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value = power; SC.world = w
SHOTS_ = []
def shot(t0, t1, p0, p1, aim0, aim1=None, lens=30, hand=.4, hits=()):
    """one camera for one shot. p0 -> p1 where it stands, aim0 -> aim1 what it looks at, hits: seconds that shake it. Never changes the lens: no zoom"""
    c = bpy.data.objects.new('Cam%d' % len(SHOTS_), bpy.data.cameras.new('Cam')); SC.collection.objects.link(c); c.data.lens = lens; c.data.clip_end = 2000; mk = SC.timeline_markers.new('shot%d' % len(SHOTS_), frame=F(t0)); mk.camera = c; SHOTS_.append((t0, t1)); SC.camera = SC.camera or c; aim1 = aim1 or aim0
    for f in range(F(t0), F(t1) + 1, 1 if hits else 3):
        t = (f - 1) / 60; u = min(1, max(0, (t - t0) / (t1 - t0))); e = u * u * (3 - 2 * u) * .5 + u * .5; sh = sum(.5 * math.exp(-(t - q) * 6) for q in hits if t >= q); p = V(p0).lerp(V(p1), e) + V((sin(t * 1.1) * .04 * hand + sh * sin(t * 71), 0, sin(t * 1.7) * .03 * hand + sh * sin(t * 83))); c.location = p; c.rotation_euler = (V(aim0).lerp(V(aim1), e) - p).to_track_quat('-Z', 'Y').to_euler(); c.keyframe_insert('location', frame=f); c.keyframe_insert('rotation_euler', frame=f)
    SC.frame_end = max(SC.frame_end if len(SHOTS_) > 1 else 1, F(t1) - 1); return c
def blast(sec, at, col=(1, .5, .08), size=1., floor=0., pieces=40, sparks=60, m=None, seed=3):
    """one hit: core, two rings, sparks, stones, light. Everything starts at contact and dies at its own speed"""
    q = random.Random(seed); at = V(at); n0 = len(SC.objects); glow = mat('Blast', col, glow=1.4); core = mat('Core', tuple(min(1, c * .5 + .5) for c in col), glow=2.6)   # more light than this and every colour turns to cream; m = m or mat('Debris', (.25, .24, .26), .9)
    b = lathe('Flash', [(sin(pi * i / 12), -cos(pi * i / 12)) for i in range(13)], core, at); only(b, sec, sec + .24); [key(b, 'scale', sec + t, (k * size,) * 3) for t, k in ((0, .5), (.05, 1.7), (.24, .01))]
    for dl, r, flat in ((0, 11, 1), (.06, 7, 0), (.15, 17, 1)):
        o = lathe('Ring', [(1, -.03), (1.05, 0), (1, .03), (.95, 0), (1, -.03)], glow, (at.x, at.y, floor + .15) if flat else at, 64, (0, 0, 0) if flat else (pi / 2, 0, 0)); only(o, sec + dl, sec + dl + .5)
        for i in range(0, 11): e = 1 - (1 - i / 10) ** 3; key(o, 'scale', sec + dl + i * .05, (r * size * e + .1, r * size * e + .1, 6 * (1 - e) + .01))
    for i in range(sparks):
        w = V((q.gauss(0, 1), q.gauss(0, 1), q.gauss(.3, 1))).normalized(); o = mesh('Spark', [(-.05,0,0),(.05,0,0),(0,.05,0),(0,0,1.4)], [(0,1,2),(0,1,3),(1,2,3),(2,0,3)], glow, at, w.to_track_quat('Z', 'Y').to_euler()); l = q.uniform(.2, .6); only(o, sec, sec + l); key(o, 'location', sec, at); key(o, 'location', sec + l, at + w * q.uniform(4, 13) * size); key(o, 'scale', sec, (1.4,) * 3); key(o, 'scale', sec + l, (.01,) * 3)
    for i in range(pieces):
        r = q.uniform(.12, .5) * size; o = box('Stone', (r, r * 1.2, r * .9), m, at, bevel=.03); v = V((q.uniform(-9, 9), q.uniform(-9, 9), q.uniform(4, 14))) * size ** .5; only(o, sec, 9999)
        for k in range(0, 17): t = k * .08; p = at + v * t; p.z = max(floor + r / 2, p.z - 14 * t * t); key(o, 'location', sec + t, p); key(o, 'rotation_euler', sec + t, (v.x * min(t, .9), v.y * min(t, .9), 0))
    l = lamp(at + V((0, 0, 1)), 0, col, 1.); [(setattr(l.data, 'energy', e), l.data.keyframe_insert('energy', frame=F(sec + t))) for t, e in ((-.02, 0), (0, 9000 * size), (.6, 0))]
    for o in list(SC.objects)[n0:]:
        if o.name[:5] != 'Stone': o.visible_shadow = False                # light throws no shadow
def impact(sec, who, frames=4, paper=(1, .90, .74), ink=(0, 0, 0)):
    """the drawn picture at contact: everything leaves except `who` (a list of bodies), black on paper, with speed lines. Call it LAST, start blast() at sec + frames/60"""
    f0, f1 = F(sec), F(sec) + frames; cam = next(m.camera for m in sorted((m for m in SC.timeline_markers if m.camera), key=lambda m: -m.frame) if m.frame <= f0)
    for o in list(SC.objects):
        if o in who or o.type in ('CAMERA', 'ARMATURE'): continue
        for w in ('hide_render', 'hide_viewport'):
            c = next((c for c in curves(o) if c.data_path == w), None); was = bool(c.evaluate(f0 - 1)) if c else getattr(o, w); then = bool(c.evaluate(f1)) if c else was
            for f, v in ((f0 - 1, was), (f0, True), (f1, then)): setattr(o, w, v); o.keyframe_insert(w, frame=f)
    b = SC.world.node_tree.nodes['Background'].inputs[1]; e = b.default_value
    for f, v in ((f0 - 1, e), (f0, 0), (f1 - 1, 0), (f1, e)): b.default_value = v; b.keyframe_insert('default_value', frame=f)
    q = random.Random(5); P_ = mat('Paper', paper, 1, glow=1.6); I_ = mat('InkLine', ink, 1); vs, fs = [], []
    for i in range(60): a, w, n = q.uniform(0, 6.283), q.uniform(.01, .05), q.uniform(7, 17); k = len(vs); vs += [(n * cos(a), n * sin(a), 0), (60 * cos(a - w), 60 * sin(a - w), 0), (60 * cos(a + w), 60 * sin(a + w), 0)]; fs.append((k, k + 1, k + 2))
    for n, v, f, m, z in (('PaperCard', [(-90, -90, 0), (90, -90, 0), (90, 90, 0), (-90, 90, 0)], [(0, 1, 2, 3)], P_, -41), ('SpeedLines', vs, fs, I_, -40)): o = mesh(n, v, f, m, (0, 0, z)); o.parent = cam; only(o, (f0 - 1) / 60, (f1 - 1) / 60)
# =============================================================== PART 2: THE SCENE (this is what changes). Say it as: place, light, people, shots, effects
q = random.Random(7)                                                     # always a fixed seed
floor = stone('Floor', (.10, .10, .15), (.17, .17, .25), (1, .24, .02)); marble = stone('Marble', (.45, .45, .55), (.68, .68, .78), None, .25); gold = mat('Gold', (1, .62, .18), .25, .95)
box('Ground', (600, 600, 1), floor, (0, 0, -.5), bevel=0)
for i in range(12):                                                      # a ring of broken columns: no two alike
    a = 2 * pi * (i + .5) / 12; h = (15, 6, 13, 4, 11, 8)[i % 6] + q.uniform(-1, 1)
    if sin(a) < -.8: continue                                            # nothing may stand where the camera stands
    lathe('Column', [(1.9, 0), (1.9, .6), (1.4, .9), (1.3, 1.2), (1.15, h - .3), (q.uniform(.5, 1.1), h), (0, h - .5)], marble, (cos(a) * 17, sin(a) * 17, 0), rot=(0, 0, a)); lathe('Band', [(1.32, 1.7), (1.45, 1.9), (1.32, 2.1)], gold, (cos(a) * 17, sin(a) * 17, 0))
for i in range(70): a, r, k = q.uniform(0, 6.28), q.uniform(8, 45), q.uniform(.2, 1.2); box('Rubble', (k, k * q.uniform(.6, 1.3), k * .7), marble, (cos(a) * r, sin(a) * r, k * .25), (q.uniform(-.4, .4), q.uniform(-.4, .4), a), .08)
star = lathe('Star', [(0, -1), (.5, -.35), (.62, 0), (.5, .35), (0, 1)], mat('StarLight', (1, .42, .05), .2, glow=1.5), (0, 4, 2.8), 8); key(star, 'rotation_euler', 0, (0, 0, 0)); key(star, 'rotation_euler', 4, (0, 0, 3))
sky((.34, .16, .30), (.015, .02, .08), .8); sun((.9, .2, .6), 1.4, (.62, .70, 1)); lamp((0, 4, 3.5), 700, (1, .6, .2), .6); lamp((-6, 8, 7), 1500, (1, .7, .35), 4, (0, 0, 3)); lamp((5, -7, 6), 500, (.6, .7, 1), 4, (0, 0, 3.5))

HIT = 5.0; h = Hero()
h.walk(0, 2.6, (0, -14), (0, -3)); h.at(3.0, 'stand', 0, -3, 0, pi); h.face(0); h.face(3.6); h.blink(3.2)
h.at(3.7, 'stand', 0, -3, 0, pi); h.at(4.35, 'wind', 0, -2.6, 0, pi, 'o'); h.at(HIT - .10, 'wind', 0, -2.6, 0, pi); h.at(HIT, 'punch', 0, 1.2, 0, pi, 'i'); h.at(HIT + .6, 'punch', 0, 1.3, 0, pi); h.at(HIT + 1.5, 'stand', 0, 1.3, 0, pi); h.face(4.2, angry=1); h.face(HIT, angry=1, open=.6, frown=.3); h.face(HIT + 1.4, angry=.4, smile=.2, lit=1)
only(star, 0, HIT); blast(HIT + 4 / 60, (0, 3.6, 2.8), m=marble)
shot(0, 2.6, (5, -22, 2.2), (3.5, -20, 3.4), (0, 2, 6), lens=24)          # where, and how small he is
shot(2.6, 3.7, (2.1, 1.4, 4.0), (1.5, 1.6, 4.0), (0, -3, 4.3), lens=42)   # his face
shot(3.7, 4.8, (4.6, 3.4, 2.0), (4.0, 2.9, 1.8), (0, -2, 3.4), lens=30)   # the wind-up, from the side where no arm hides him
shot(4.8, 7.0, (-11, 2.5, 1.7), (-13, 3.2, 2.6), (0, .6, 3.6), (0, 1.8, 3.4), lens=26, hits=(HIT,))   # the blow, side on
impact(HIT, [h.body])                                                    # always after everything else exists
SC.render.filepath = '//hero_scene.mp4' if False else '//frames/'; SC.render.image_settings.file_format = 'JPEG'; SC.frame_set(1); print('READY', SC.frame_end, 'frames')
