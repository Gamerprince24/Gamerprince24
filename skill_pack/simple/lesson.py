"""LESSON 1: one character, one punch, one explosion.

HOW TO RUN: open Blender > "Scripting" tab at the top > Open this file > press the Run (play) button.
Then press numpad 0 to look through the camera, switch the view to "Rendered" (top right), and press Space to play.
WARNING: it empties the open scene first, so run it in a new file.

The real film uses the same six ideas, only with far more detail. Change a number, run it again, see what happens.
"""
import bpy, math, random
from mathutils import Vector

bpy.ops.object.select_all(action='DESELECT')
for old in list(bpy.data.objects):
    bpy.data.objects.remove(old, do_unlink=True)

scene = bpy.context.scene
scene.render.fps = 60
scene.render.resolution_x, scene.render.resolution_y = 1080, 1920   # vertical video
scene.frame_start, scene.frame_end = 1, 180                         # 3 seconds
HIT = 78                                                            # the frame where the fist lands. Everything is timed from it


# ------------------------------------------------------------------ IDEA 1: a material is a colour plus a few numbers
def material(name, color, rough=0.6, metal=0.0, glow=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    node = m.node_tree.nodes['Principled BSDF'].inputs
    node['Base Color'].default_value = (*color, 1)
    node['Roughness'].default_value = rough
    node['Metallic'].default_value = metal
    if glow:                                  # above 1 it shines like a light
        node['Emission Color'].default_value = (*color, 1)
        node['Emission Strength'].default_value = glow
    return m

SKIN  = material('skin',  (0.80, 0.52, 0.36))
COAT  = material('coat',  (0.03, 0.03, 0.05), 0.5)
PANTS = material('pants', (0.10, 0.10, 0.16))
RED   = material('red',   (0.75, 0.03, 0.02))
HAIR  = material('hair',  (0.85, 0.85, 0.90))
INK   = material('ink',   (0.00, 0.00, 0.00), 1.0)
STONE = material('stone', (0.30, 0.28, 0.26), 0.9)
GRASS = material('grass', (0.07, 0.16, 0.04), 1.0)
LEAF  = material('leaf',  (0.03, 0.13, 0.07), 0.9)
BARK  = material('bark',  (0.10, 0.05, 0.03), 0.9)
GOLD  = material('gold',  (1.00, 0.38, 0.04), glow=4)
CORE  = material('core',  (1.00, 0.75, 0.30), glow=9)


# ------------------------------------------------------------------ IDEA 2: a character is blocks hanging on joints
def link(obj, parent=None, at=(0, 0, 0), mat=None):
    scene.collection.objects.link(obj)
    obj.parent = parent
    obj.location = at
    if mat:
        obj.data.materials.append(mat)
    return obj

def shape(name, verts, faces, mat, parent=None, at=(0, 0, 0), bevel=0.0):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    obj = link(bpy.data.objects.new(name, mesh), parent, at, mat)
    if bevel:                                 # soft edges catch the light, hard ones look cheap
        b = obj.modifiers.new('soft edges', 'BEVEL')
        b.width, b.segments = bevel, 3
    return obj

def block(name, size, mat, parent=None, at=(0, 0, 0), bevel=0.08):
    x, y, z = (s / 2 for s in size)
    verts = [(-x,-y,-z), (x,-y,-z), (x,y,-z), (-x,y,-z), (-x,-y,z), (x,-y,z), (x,y,z), (-x,y,z)]
    faces = [(3,2,1,0), (4,5,6,7), (0,1,5,4), (1,2,6,5), (2,3,7,6), (3,0,4,7)]
    return shape(name, verts, faces, mat, parent, at, bevel)

def joint(name, parent, at):                  # an invisible hinge. Turn it and everything below it turns too
    return link(bpy.data.objects.new(name, None), parent, at)

# He faces the -Y direction and is about 5 units tall. The hips are the root: move them and he moves.
J = {}
J['hips']  = joint('hips', None, (0, 0, 2))
J['torso'] = joint('torso', J['hips'], (0, 0, 0))
J['head']  = joint('head', J['torso'], (0, 0, 2))
block('body',  (2, 1, 2), COAT, J['torso'], (0, 0, 1))
block('scarf', (1.5, 1.2, 0.35), RED, J['torso'], (0, 0, 1.95))
block('face',  (1.2, 1.2, 1.2), SKIN, J['head'], (0, 0, 0.65), 0.18)
for side in (-1, 1):
    block('eye', (0.18, 0.06, 0.30), INK, J['head'], (0.27 * side, -0.61, 0.70), 0.02)
random.seed(4)
for i in range(26):                           # hair: many pointed locks, never one lump
    a = i / 26 * 2 * math.pi
    lock = shape('lock', [(-.2,-.1,0), (.2,-.1,0), (0,.15,0), (0,.1,-random.uniform(.45,.75) if math.cos(a) > -.6 else -.40)], [(0,1,2), (0,3,1), (1,3,2), (2,3,0)], HAIR, J['head'],
                 (0.66 * math.sin(a), 0.66 * math.cos(a), 1.40))
    lock.rotation_euler = (0, 0, -a)
block('hair top', (1.35, 1.35, 0.35), HAIR, J['head'], (0, 0, 1.30), 0.15)
for side, s in (('L', 1), ('R', -1)):
    J['arm' + side]   = joint('arm' + side, J['torso'], (1.5 * s, 0, 1.8))
    J['elbow' + side] = joint('elbow' + side, J['arm' + side], (0, 0, -0.9))
    J['leg' + side]   = joint('leg' + side, J['hips'], (0.5 * s, 0, 0))
    J['knee' + side]  = joint('knee' + side, J['leg' + side], (0, 0, -1))
    block('sleeve', (0.95, 0.95, 1.1), COAT, J['arm' + side], (0, 0, -0.35))
    block('fist',   (0.90, 0.90, 1.1), SKIN, J['elbow' + side], (0, 0, -0.45))
    block('thigh',  (0.95, 0.95, 1.1), PANTS, J['leg' + side], (0, 0, -0.5))
    block('boot',   (0.98, 1.05, 1.0), INK, J['knee' + side], (0, -0.03, -0.5))


# ------------------------------------------------------------------ IDEA 3: animation is a few strong poses and the time between them
# Each joint gets (x, y, z) in degrees. A joint that is not named goes back to zero.
# x on an arm or leg: minus swings it forward. x on the torso: plus leans forward. z on the torso: twist.
STAND  = {'armL': (0, -6, 0), 'armR': (0, 6, 0)}
WINDUP = {'torso': (0, 0, -50), 'head': (0, 0, 45), 'armL': (-75, 0, 0), 'elbowL': (-40, 0, 0), 'armR': (55, 15, 0), 'elbowR': (-110, 0, 0),
          'legL': (-30, 0, 0), 'kneeL': (35, 0, 0), 'legR': (25, 0, 0), 'kneeR': (25, 0, 0)}
PUNCH  = {'torso': (20, 0, 50), 'head': (-10, 0, -45), 'armL': (35, 10, 0), 'elbowL': (-90, 0, 0), 'armR': (-105, 0, 0),
          'legL': (-45, 0, 0), 'kneeL': (45, 0, 0), 'legR': (45, 0, 0), 'kneeR': (5, 0, 0)}

def key_pose(frame, pose, y, z=2.0):          # y: where he stands, z: hip height (lower = heavier)
    for name, j in J.items():
        j.rotation_euler = [math.radians(a) for a in pose.get(name, (0, 0, 0))]
        j.keyframe_insert('rotation_euler', frame=frame)
    J['hips'].location = (0, y, z)
    J['hips'].keyframe_insert('location', frame=frame)

key_pose(1,        STAND,  3.0)
key_pose(24,       STAND,  3.0)
key_pose(48,       WINDUP, 3.3, 1.75)         # ANTICIPATION: go back before you go forward
key_pose(HIT - 6,  WINDUP, 3.4, 1.70)         # ...and hold it. The wait is what makes the hit feel strong
key_pose(HIT,      PUNCH, -0.6, 1.55)         # THE ACTION: only 6 frames
key_pose(HIT + 34, PUNCH, -0.8, 1.55)         # FOLLOW-THROUGH: stay in it so the eye can enjoy it
key_pose(HIT + 70, STAND, -0.6)


# ------------------------------------------------------------------ IDEA 4: an effect is a shape that is born, grows and dies
def key(obj, what, frame, value):             # set one property and remember it at this frame
    setattr(obj, what, value)
    obj.keyframe_insert(what, frame=frame)

def show(obj, first, last):                   # only exists between two frames
    for f, hidden in ((1, True), (first, False), (last, True)):
        for what in ('hide_render', 'hide_viewport'):
            key(obj, what, f, hidden)

def ball(name, r, mat, at):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=at, segments=32, ring_count=16)
    o = bpy.context.object
    o.name = name
    o.data.materials.append(mat)
    bpy.ops.object.shade_smooth()
    return o

IMPACT = Vector((-0.2, -3.6, 3.3))            # where the fist meets the stone

# the stone: whole before the hit, 40 flying pieces after it
rock = block('rock', (2.6, 1.8, 5), STONE, None, (0, -4.6, 2.5), 0.3)
for what in ('hide_render', 'hide_viewport'):
    key(rock, what, 1, False)
    key(rock, what, HIT, True)
for i in range(40):
    r = random.uniform(0.25, 0.7)
    start = Vector((random.uniform(-1.2, 1.2), -4.6, random.uniform(0.4, 4.8)))
    speed = Vector((random.uniform(-9, 9), random.uniform(-16, -4), random.uniform(3, 13)))
    piece = block('piece', (r, r * 1.2, r * 0.9), STONE, None, start, 0.05)
    show(piece, HIT, 999)
    for f in range(0, 80, 5):                 # real physics in one line: start + speed * time - gravity
        t = f / 60
        p = start + speed * t
        p.z = max(r / 2, p.z - 14 * t * t)
        key(piece, 'location', HIT + f, p)
        key(piece, 'rotation_euler', HIT + f, (speed.x * min(t, .9), speed.y * min(t, .9), 0))

# the flash: big at once, then gone. Fast in, slow out
flash = ball('flash', 1, CORE, IMPACT)
show(flash, HIT, HIT + 14)
for f, s in ((0, 0.6), (3, 1.6), (14, 0.0)):
    key(flash, 'scale', HIT + f, (s, s, s))

# shockwaves: rings that race outward and get thinner
for delay, size, tilt in ((0, 11, 0), (4, 7, 90), (9, 15, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=0.05, major_segments=96, location=IMPACT if tilt else (0, -3.6, 0.15))
    ring = bpy.context.object
    ring.data.materials.append(GOLD)
    ring.rotation_euler.x = math.radians(tilt)
    show(ring, HIT + delay, HIT + delay + 30)
    for f in range(0, 31, 3):
        e = 1 - (1 - f / 30) ** 3             # "ease out": the curve behind almost every anime effect
        key(ring, 'scale', HIT + delay + f, (size * e + .1, size * e + .1, 3 * (1 - e) + .01))

# sparks: long thin needles that fly away from the hit and shrink
for i in range(60):
    way = Vector((random.gauss(0, 1), random.gauss(-.3, 1), random.gauss(.3, 1))).normalized()
    spark = shape('spark', [(-.05,0,0), (.05,0,0), (0,.05,0), (0,0,1.4)], [(0,1,2), (0,1,3), (1,2,3), (2,0,3)], GOLD, None, IMPACT)
    spark.rotation_euler = way.to_track_quat('Z', 'Y').to_euler()
    life, far = random.randint(14, 34), random.uniform(4, 13)
    show(spark, HIT, HIT + life)
    key(spark, 'location', HIT, IMPACT)
    key(spark, 'location', HIT + life, IMPACT + way * far)
    key(spark, 'scale', HIT, (1.4, 1.4, 1.4))
    key(spark, 'scale', HIT + life, (0, 0, 0))


# ------------------------------------------------------------------ IDEA 5: light, camera, shake
ground = block('ground', (400, 400, 1), GRASS, None, (0, 0, -0.5), 0)
forest = joint('forest', None, (0, 0, 0))
for i in range(70):                           # DEPTH: near, middle and far things. An empty background looks unfinished
    x, y, h = random.uniform(-60, -9), random.uniform(-45, 45), random.uniform(7, 15)
    for level in range(3):                    # a pine tree is three cones and a trunk
        bpy.ops.mesh.primitive_cone_add(vertices=9, radius1=h * (.26 - .06 * level), depth=h * .45, location=(x, y, h * (.38 + .25 * level)))
        bpy.context.object.data.materials.append(LEAF)
        bpy.context.object.parent = forest
    block('trunk', (.7, .7, h * .3), BARK, forest, (x, y, h * .1))
world = bpy.data.worlds.new('dusk')
world.use_nodes = True
sky = world.node_tree.nodes['Background'].inputs
sky[0].default_value = (0.42, 0.20, 0.16, 1)                                    # sunset
scene.world = world

def light(name, kind, at, power, color, turn=(0, 0, 0)):
    data = bpy.data.lights.new(name, kind)
    data.energy, data.color = power, color
    o = link(bpy.data.objects.new(name, data), None, at)
    o.rotation_euler = [math.radians(a) for a in turn]
    return data

sun = light('sun', 'SUN', (0, 0, 20), 3.0, (1, 0.72, 0.45), (50, 0, 60))
rim = light('rim', 'SUN', (0, 0, 20), 2.0, (0.4, 0.55, 1), (-60, 0, 40))        # cold light from behind draws his outline
boom = light('boom', 'POINT', IMPACT + Vector((1.5, 1, 1)), 0, (1, 0.6, 0.2))   # an explosion must LIGHT the world, or it looks pasted on
for f, power in ((HIT + 5, 0), (HIT + 6, 5000), (HIT + 32, 0)):
    boom.energy = power
    boom.keyframe_insert('energy', frame=f)

camera = link(bpy.data.objects.new('camera', bpy.data.cameras.new('camera')))
camera.data.lens = 30
scene.camera = camera
target = Vector((0, -1.3, 3.1))
for f in range(1, 181, 1):
    k = f / 180
    place = Vector((17 - 1.5 * k, -4 - 3 * k, 2.6))                           # a slow slide to the side, never a dead camera
    power = 0.5 * math.exp(-(f - HIT) / 9) if f >= HIT else 0                   # SHAKE: strong at the hit, dies away
    place += Vector((0, math.sin(f * 2.1), math.sin(f * 2.9))) * power
    key(camera, 'location', f, place)
    key(camera, 'rotation_euler', f, (target - place).to_track_quat('-Z', 'Y').to_euler())


# ------------------------------------------------------------------ IDEA 6: the IMPACT FRAME
# For a few frames the whole world becomes a drawing: pale paper, black lines, black bodies.
PAPER = material('paper', (1.0, 0.90, 0.72), glow=3.0)
card = joint('impact card', camera, (0, 0, -40))                                # hangs far behind him, glued to the camera
paper = shape('paper', [(-60,-60,-1), (60,-60,-1), (60,60,-1), (-60,60,-1)], [(0,1,2,3)], PAPER, card)
verts, faces = [], []
for i in range(46):                                                             # speed lines: thin wedges pointing at the hit
    a, w, near = random.uniform(0, 6.283), random.uniform(0.01, 0.05), random.uniform(9, 17)
    n = len(verts)
    verts += [(near * math.cos(a), near * math.sin(a), 0), (60 * math.cos(a - w), 60 * math.sin(a - w), 0), (60 * math.cos(a + w), 60 * math.sin(a + w), 0)]
    faces.append((n, n + 1, n + 2))
lines = shape('lines', verts, faces, INK, card)
FRAMES = 6                                                                      # 6 frames = a tenth of a second. Try 3, try 12
show(paper, HIT, HIT + FRAMES)
show(lines, HIT, HIT + FRAMES)
for real in [ground, *forest.children]:                                         # the real world steps out of the picture
    for f, hidden in ((1, False), (HIT, True), (HIT + FRAMES, False)):
        for what in ('hide_render', 'hide_viewport'):
            key(real, what, f, hidden)
for thing, what, power in ((sun, 'energy', 3.0), (rim, 'energy', 2.0), (sky[1], 'default_value', 1.0)):
    for f, p in ((HIT - 1, power), (HIT, 0), (HIT + FRAMES - 1, 0), (HIT + FRAMES, power)):
        key(thing, what, f, p)                                                  # and the lights go out: only black shapes are left

scene.frame_set(1)
print('Lesson ready: press Space to play')
