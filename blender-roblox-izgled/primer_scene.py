import bpy, sys, math, random
from mathutils import Vector
R = math.radians
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
FONT = 'Montserrat-Bold.ttf'  # any bold font file (Montserrat Bold is free, OFL)
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.fps = 30; S.frame_start = 1; S.frame_end = 300
S.render.resolution_x = 576; S.render.resolution_y = 1024
S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'
S.cycles.samples = 10; S.cycles.use_adaptive_sampling = False
S.cycles.use_denoising = True
try: S.cycles.denoiser = 'OPENIMAGEDENOISE'
except Exception as e: print('denoiser', e)
S.cycles.max_bounces = 3; S.cycles.diffuse_bounces = 2; S.cycles.glossy_bounces = 1
S.render.use_persistent_data = True
S.view_settings.view_transform = 'Standard'
S.render.image_settings.file_format = 'JPEG'; S.render.image_settings.quality = 95
prefs = bpy.context.preferences.edit
prefs.keyframe_new_interpolation_type = 'LINEAR'
font = bpy.data.fonts.load(FONT)
COL = S.collection

# ---------- materials ----------
MATS = {}
def mat(name, rgb, rough=0.38, emit=0.0):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1)
    b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = (*rgb, 1); b.inputs['Emission Strength'].default_value = emit
    MATS[name] = m; return m
def hexc(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x ** 2.2 for x in c)
def M(name, h, rough=0.38, emit=0.0): return mat(name, hexc(h), rough, emit)
def brickmat(name, c1, c2, mortar, scale=3.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 0.6
    t = nt.nodes.new('ShaderNodeTexBrick'); t.inputs['Color1'].default_value = (*hexc(c1), 1)
    t.inputs['Color2'].default_value = (*hexc(c2), 1); t.inputs['Mortar'].default_value = (*hexc(mortar), 1)
    t.inputs['Scale'].default_value = scale; t.inputs['Mortar Size'].default_value = 0.012
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], t.inputs['Vector'])
    nt.links.new(t.outputs['Color'], b.inputs['Base Color']); return m

# ---------- geometry helpers ----------
def finish(o, m, bevel, parent):
    if m: o.data.materials.append(m)
    COL.objects.link(o)
    if parent: o.parent = parent
    if bevel:
        b = o.modifiers.new('bev', 'BEVEL'); b.width = bevel; b.segments = 3; b.limit_method = 'ANGLE'
        for p in o.data.polygons: p.use_smooth = True
        o.modifiers.new('wn', 'WEIGHTED_NORMAL')
    return o
def box(name, dims, loc, m, bevel=0.04, parent=None):
    x, y, z = [d / 2 for d in dims]
    v = [(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
    f = [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update()
    o = bpy.data.objects.new(name, me); o.location = loc
    return finish(o, m, bevel, parent)
def prism(name, W, D, h, loc, m, parent=None):
    v = [(-W,-D,0),(W,-D,0),(0,-D,h),(-W,D,0),(W,D,0),(0,D,h)]
    f = [(0,1,2),(5,4,3),(0,2,5,3),(1,4,5,2),(0,3,4,1)]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update()
    o = bpy.data.objects.new(name, me); o.location = loc
    return finish(o, m, 0.06, parent)
_sph = None
def ball(name, r, loc, m, parent=None, scale=(1,1,1)):
    global _sph
    if _sph is None:
        import bmesh
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
        _sph = bpy.data.meshes.new('sph'); bm.to_mesh(_sph); bm.free()
        for p in _sph.polygons: p.use_smooth = True
    me = _sph.copy(); o = bpy.data.objects.new(name, me); o.location = loc
    o.scale = (r*scale[0], r*scale[1], r*scale[2])
    return finish(o, m, 0, parent)
def empty(name, loc=(0,0,0), parent=None):
    e = bpy.data.objects.new(name, None); e.location = loc; COL.objects.link(e)
    if parent: e.parent = parent
    return e
def text(name, body, size, m, parent=None, loc=(0,0,0)):
    c = bpy.data.curves.new(name, 'FONT'); c.body = body; c.font = font; c.size = size
    c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = 0.01
    o = bpy.data.objects.new(name, c); o.location = loc; o.data.materials.append(m)
    COL.objects.link(o)
    if parent: o.parent = parent
    return o

# ---------- keyframes ----------
LAST = {}
def key(o, f, loc=None, rot=None, scale=None):
    if loc is not None: o.location = loc; o.keyframe_insert('location', frame=f)
    if rot is not None: o.rotation_euler = [R(a) for a in rot]; o.keyframe_insert('rotation_euler', frame=f)
    if scale is not None:
        o.scale = (scale,)*3 if isinstance(scale, (int, float)) else scale; o.keyframe_insert('scale', frame=f)
    d = LAST.setdefault(o.name, {})
    if loc is not None: d['loc'] = tuple(loc)
    if rot is not None: d['rot'] = tuple(rot)
    if scale is not None: d['scale'] = scale
def snap(o, f, **kw):
    """Hold previous value until f-1, then jump (a cut)."""
    d = LAST.get(o.name, {})
    prev = {k: d[k] for k in kw if k in d}
    if prev and f > 1: key(o, f - 1, **prev)
    key(o, f, **kw)
def F(t): return int(round(t * 30)) + 1

# ---------- world, light ----------
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
nt = w.node_tree; bg = nt.nodes['Background']; bg.inputs['Strength'].default_value = 1.15
tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); cr = nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'], sp.inputs[0]); nt.links.new(sp.outputs['Z'], cr.inputs['Fac'])
cr.color_ramp.elements[0].position = 0.0; cr.color_ramp.elements[0].color = (*hexc('#bfe6ff'), 1)
cr.color_ramp.elements[1].position = 0.75; cr.color_ramp.elements[1].color = (*hexc('#1466ea'), 1)
nt.links.new(cr.outputs['Color'], bg.inputs['Color'])
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 3.6; sun.angle = R(9); sun.color = (1.0, 0.96, 0.88)
so = bpy.data.objects.new('sun', sun); so.rotation_euler = (R(52), R(8), R(-38)); COL.objects.link(so)

# ---------- ground ----------
grass = M('grass', '#3fd03a', 0.8); road = M('road', '#5a5f6b', 0.7); white = M('white', '#ffffff', 0.4)
walk = brickmat('walk', '#f2e3c4', '#e6d2ac', '#c9b58c', 1.6)
box('ground', (500, 500, 0.2), (0, 0, -0.1), grass, 0)
box('road', (8, 400, 0.06), (0, 0, 0.03), road, 0)
for sx in (-1, 1): box('walk', (2.6, 400, 0.22), (sx * 5.3, 0, 0.11), walk, 0.03)
yel = M('yel', '#ffd91a', 0.5)
for i in range(-20, 30): box('dash', (0.28, 2.2, 0.02), (0, i * 5.0, 0.07), yel, 0)
for zy in (7.5, 31.5):
    for i in range(8): box('zebra', (0.55, 3.2, 0.02), (-3.5 + i * 1.0, zy, 0.07), white, 0)
cloud = M('cloud', '#ffffff', 0.9, 0.25)
for i in range(16):
    cx, cy, cz = random.uniform(-120, 120), random.uniform(20, 220), random.uniform(38, 70)
    for j in range(5): ball('cl', random.uniform(4, 8), (cx + j * 5 - 10, cy + random.uniform(-3, 3), cz + random.uniform(-1.5, 2)), cloud, scale=(1.2, 1, 0.75))
hill = M('hill', '#2fb844', 0.9)
for i in range(10): ball('hill', random.uniform(30, 55), (random.uniform(-160, 160), random.uniform(150, 230), -12), hill, scale=(1.4, 1, 0.55))
for sx in (-1, 1):
    for i in range(6): ball('hill', random.uniform(22, 36), (sx * random.uniform(70, 110), -40 + i * 40, -10), hill, scale=(1, 1.3, 0.5))

# ---------- houses ----------
glass = M('glass', '#9fdcff', 0.15); wood = M('wood', '#9b6a3c', 0.6); leaf = M('leaf', '#27b53d', 0.8)
leaf2 = M('leaf2', '#49d94f', 0.8); trunk = M('trunk', '#8a5a33', 0.7); pink = M('pink', '#ff6fb1', 0.5)
def house(name, pos, rotz, w, d, floors, wall, roof, door, shut, fence=True):
    e = empty(name, pos); e.rotation_euler = (0, 0, R(rotz)); h = floors * 3.3
    box('body', (w, d, h), (0, 0, h / 2), M('w' + wall, wall, 0.5), 0.08, e)
    prism('roof', w / 2 + 0.6, d / 2 + 0.5, w * 0.32, (0, 0, h), M('r' + roof, roof, 0.45), e)
    box('trim', (w + 1.0, 0.25, 0.3), (0, -d / 2 - 0.5, h + 0.05), white, 0.04, e)
    box('chim', (1.0, 1.0, 2.6), (w * 0.28, 1.0, h + w * 0.2), M('chim', '#c8553d', 0.6), 0.06, e)
    fy = -d / 2; ms = M('s' + shut, shut, 0.45)
    cols = [-w * 0.3, 0, w * 0.3]
    for fl in range(floors):
        for ci, cx in enumerate(cols):
            if fl == 0 and ci == 1: continue
            z = fl * 3.3 + 1.9
            box('wf', (1.7, 0.16, 1.9), (cx, fy - 0.04, z), white, 0.04, e)
            box('wg', (1.35, 0.2, 1.55), (cx, fy - 0.05, z), glass, 0.02, e)
            box('wb', (1.35, 0.22, 0.08), (cx, fy - 0.06, z), white, 0, e)
            box('wv', (0.08, 0.22, 1.55), (cx, fy - 0.06, z), white, 0, e)
            for sx in (-1, 1): box('sh', (0.42, 0.12, 1.9), (cx + sx * 1.1, fy - 0.03, z), ms, 0.03, e)
            box('fb', (1.8, 0.42, 0.3), (cx, fy - 0.26, z - 1.1), wood, 0.04, e)
            for k in range(4): ball('fl', 0.17, (cx - 0.6 + k * 0.4, fy - 0.28, z - 0.9), pink if k % 2 else yel, e)
    box('df', (1.9, 0.18, 2.75), (0, fy - 0.04, 1.375), white, 0.04, e)
    box('door', (1.5, 0.24, 2.5), (0, fy - 0.06, 1.25), M('d' + door, door, 0.4), 0.05, e)
    ball('knob', 0.09, (0.5, fy - 0.22, 1.2), yel, e)
    box('step', (2.6, 1.4, 0.35), (0, fy - 0.7, 0.175), white, 0.05, e)
    box('path', (1.8, 4.2, 0.08), (0, fy - 3.4, 0.04), walk, 0, e)
    if fence:
        fyy = fy - 5.3
        for sx in (-1, 1):
            L = w / 2 + 0.6
            for zz in (0.35, 0.75): box('rail', (L, 0.07, 0.12), (sx * (L / 2 + 1.3), fyy, zz), white, 0.02, e)
            p = box('pick', (0.16, 0.09, 1.0), (sx * 1.4, fyy - 0.05, 0.5), white, 0.03, e)
            a = p.modifiers.new('arr', 'ARRAY'); a.count = int(L / 0.42); a.use_relative_offset = False
            a.use_constant_offset = True; a.constant_offset_displace = (sx * 0.42, 0, 0)
    for sx in (-1, 1):
        ball('bush', 0.85, (sx * (w / 2 - 0.3), fy - 1.0, 0.6), leaf, e, (1.2, 1, 0.9))
        ball('bush', 0.6, (sx * (w / 2 - 1.4), fy - 1.3, 0.45), leaf2, e)
    tx = w / 2 + 1.5
    box('trunk', (0.5, 0.5, 2.6), (tx, fy - 3.0, 1.3), trunk, 0.06, e)
    for (dx, dy, dz, r) in ((0, 0, 3.3, 1.6), (0.9, 0.3, 2.9, 1.1), (-0.8, -0.2, 3.0, 1.2), (0.1, 0.2, 4.3, 1.1)):
        ball('crown', r, (tx + dx, fy - 3.0 + dy, dz), leaf if r > 1.3 else leaf2, e)
    return e
pal = [('#ffd6e7', '#ff5d8f', '#3aa0ff', '#ff5d8f'), ('#d9f2ff', '#2f7bff', '#ff9a1f', '#2f7bff'), ('#fff3bf', '#ff7a1a', '#18b46b', '#ff7a1a'),
       ('#d8ffe0', '#1fb86a', '#ff4d4d', '#1fb86a'), ('#eadcff', '#8b4dff', '#ffcf1a', '#8b4dff'), ('#ffe2c7', '#e8452e', '#2f7bff', '#e8452e')]
k = 0
for y in range(-46, 110, 14):
    for sx in (-1, 1):
        if sx == -1 and y in (24, 38): continue
        c = pal[k % len(pal)]; k += 1
        house('h', (sx * 17.5, y, 0), 90 if sx == -1 else -90, 9.5, 9, 2, *c)
FOX = house('foxhouse', (-19.5, 24, 0), 90, 13, 11, 3, '#5a2df0', '#3c1bb8', '#ff8a1f', '#ffffff')
house('nb', (-17.5, 39.5, 0), 90, 9.5, 9, 2, '#2f8cff', '#e8452e', '#ffffff', '#ffffff')
lamp = M('lamp', '#2b2f3a', 0.4); bulb = M('bulb', '#fff3b0', 0.3, 1.5)
for y in range(-40, 100, 14):
    for sx in (-1, 1):
        if sx == -1 and abs(y + 7 - 24) < 9: continue
        box('lp', (0.18, 0.18, 4.2), (sx * 6.9, y + 7, 2.1), lamp, 0.03); ball('lb', 0.32, (sx * 6.9, y + 7, 4.35), bulb)
carm = [M('car1', '#ff3b3b', 0.25), M('car2', '#ffcf1a', 0.25), M('car3', '#18c6c6', 0.25)]
tire = M('tire', '#1d1f26', 0.6)
for i, (cx, cy) in enumerate(((2.3, 46), (-2.3, 70), (2.3, -26))):
    e = empty('car', (cx, cy, 0))
    box('cb', (1.9, 4.2, 0.9), (0, 0, 0.75), carm[i], 0.15, e); box('ct', (1.7, 2.2, 0.8), (0, -0.2, 1.5), carm[i], 0.2, e)
    box('cw', (1.74, 1.9, 0.5), (0, -0.2, 1.55), glass, 0.05, e)
    for sx in (-1, 1):
        for sy in (-1, 1): ball('t', 0.42, (sx * 0.95, sy * 1.35, 0.42), tire, e, (0.5, 1, 1))

# ---------- characters ----------
black = M('black', '#15161c', 0.3); mouthm = M('mouth', '#3a1218', 0.5)
def character(name, pos, rotz, skin, shirt, pants, shoes, hair_fn, brow='#3b2416'):
    c = {}; r = c['root'] = empty(name, pos); r.rotation_euler = (0, 0, R(rotz))
    sk = M(name + 'skin', skin, 0.42); sh = M(name + 'shirt', shirt, 0.4); pa = M(name + 'pants', pants, 0.45)
    hip = c['hip'] = empty(name + 'hip', (0, 0, 0.9), r)
    c['torso'] = box(name + 'torso', (0.9, 0.46, 0.9), (0, 0, 0.45), sh, 0.07, hip)
    for side, sx in (('L', 1), ('R', -1)):
        a = c['arm' + side] = empty(name + 'arm' + side, (sx * 0.68, 0, 0.84), hip)
        box(name + 'armm', (0.44, 0.44, 0.62), (0, 0, -0.25), sh, 0.07, a)
        box(name + 'hand', (0.42, 0.42, 0.3), (0, 0, -0.68), sk, 0.07, a)
        l = c['leg' + side] = empty(name + 'leg' + side, (sx * 0.23, 0, 0.9), r)
        box(name + 'legm', (0.44, 0.44, 0.7), (0, 0, -0.35), pa, 0.06, l)
        box(name + 'shoe', (0.46, 0.5, 0.22), (0, -0.03, -0.79), M(name + 'shoe', shoes, 0.35), 0.06, l)
    h = c['head'] = empty(name + 'head', (0, 0, 0.92), hip)
    box(name + 'headm', (0.66, 0.62, 0.62), (0, 0, 0.31), sk, 0.14, h)
    fy = -0.315
    for side, sx in (('L', 1), ('R', -1)):
        c['eye' + side] = ball(name + 'eye', 1, (sx * 0.15, fy, 0.34), black, h, (0.062, 0.02, 0.095))
        ball(name + 'gl', 1, (sx * 0.15 + 0.02, fy - 0.012, 0.375), white, h, (0.02, 0.012, 0.028))
        c['brow' + side] = box(name + 'brow', (0.17, 0.03, 0.04), (sx * 0.15, fy - 0.005, 0.5), M(name + 'brow', brow, 0.5), 0.01, h)
    c['mouth'] = box(name + 'mouth', (0.2, 0.03, 0.045), (0, fy - 0.005, 0.15), mouthm, 0.012, h)
    hair_fn(name, h)
    return c
def face(c, f, mood, cut=True):
    k = snap if cut else key
    P = {'neutral': (0, 0.5, 1, 1.0, 1), 'grin': (0, 0.5, 1.5, 2.2, 1), 'squint': (0, 0.47, 1.6, 2.4, 0.35), 'shock': (0, 0.56, 0.75, 4.2, 1.25),
         'smug': (-10, 0.49, 1.3, 1.0, 0.7), 'angry': (24, 0.46, 1.25, 3.0, 0.85), 'talk': (0, 0.5, 1.0, 3.0, 1)}[mood]
    ang, bz, mw, mh, es = P
    for side, sx in (('L', 1), ('R', -1)):
        b = c['brow' + side]; k(b, f, loc=(sx * 0.15, b.location.y, bz), rot=(0, sx * ang, 0))
        e = c['eye' + side]; k(e, f, scale=(0.062, 0.02, 0.095 * es))
    k(c['mouth'], f, scale=(mw, 1, mh))
def pose(c, f, cut=True, **parts):
    k = snap if cut else key
    for p, rot in parts.items(): k(c[p], f, rot=rot)

def hair_doksey(n, h):
    m = M(n + 'hair', '#7a4a22', 0.5)
    box(n + 'h1', (0.74, 0.7, 0.24), (0, 0.02, 0.66), m, 0.08, h); box(n + 'h2', (0.74, 0.2, 0.5), (0, 0.3, 0.42), m, 0.07, h)
    for sx in (-1, 1): box(n + 'h3', (0.1, 0.5, 0.36), (sx * 0.36, 0.08, 0.48), m, 0.04, h)
    for i, dx in enumerate((-0.24, 0, 0.24)): box(n + 'fr', (0.22, 0.12, 0.16 + 0.04 * (i % 2)), (dx, -0.31, 0.6), m, 0.04, h)
def hair_fox(n, h):
    for sx, col in ((1, '#17171d'), (-1, '#ff6a12')):
        m = M(n + 'hair' + col, col, 0.4)
        box(n + 'h1', (0.38, 0.72, 0.24), (sx * 0.19, 0.02, 0.66), m, 0.08, h)
        box(n + 'h2', (0.14, 0.56, 1.15), (sx * 0.39, 0.1, 0.12), m, 0.06, h)
        box(n + 'h3', (0.38, 0.16, 1.2), (sx * 0.19, 0.36, 0.1), m, 0.06, h)
        box(n + 'fr', (0.3, 0.1, 0.2), (sx * 0.17, -0.32, 0.6), m, 0.04, h)
def hair_old(n, h):
    m = M(n + 'hair', '#b9bcc4', 0.5)
    box(n + 'h1', (0.72, 0.68, 0.2), (0, 0.03, 0.66), m, 0.08, h); box(n + 'h2', (0.72, 0.18, 0.4), (0, 0.3, 0.46), m, 0.06, h)
    box(n + 'mu', (0.3, 0.05, 0.07), (0, -0.33, 0.23), m, 0.02, h)

D = character('dok', (0, 0, 0), 0, '#f2c39a', '#e8232a', '#1f4fd6', '#ffffff', hair_doksey)
box('hood', (0.8, 0.3, 0.42), (0, 0.3, 0.86), M('dokshirt', '#e8232a'), 0.1, D['hip'])
box('pocket', (0.5, 0.04, 0.24), (0, -0.24, 0.22), M('dokpocket', '#c81c22'), 0.03, D['hip'])
FX = character('fox', (-12.6, 24, 0.35), 90, '#f6d2b6', '#17171d', '#17171d', '#17171d', hair_fox, '#17171d')
N = character('nb', (-9.2, 39.5, 0.22), 90, '#e2b28c', '#d9342b', '#c9b07a', '#5a3a22', hair_old, '#9da0a8')
for i in range(3): box('plaid', (0.92, 0.47, 0.05), (0, 0, 0.2 + i * 0.25), M('plaid', '#8f1d18'), 0.01, N['hip'])

# ---------- camera ----------
cam_d = bpy.data.cameras.new('cam'); cam_d.lens = 20; cam_d.clip_end = 800
cam = bpy.data.objects.new('cam', cam_d); COL.objects.link(cam); S.camera = cam
def camkey(f, loc, tgt, lens=20, roll=0):
    cam.location = loc
    q = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y'); e = q.to_euler()
    cam.rotation_euler = e
    if roll: cam.rotation_euler.rotate_axis('Z', R(roll))
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
    cam_d.lens = lens; cam_d.keyframe_insert('lens', frame=f)
def shot(f0, f1, a, b, lens=20, roll=0, steps=None):
    """a,b = (loc,tgt). eased move sampled so the camera never freezes."""
    n = max(2, (f1 - f0) // 3)
    for i in range(n + 1):
        u = i / n; s = u * u * (3 - 2 * u) if steps is None else steps(u)
        loc = Vector(a[0]).lerp(Vector(b[0]), s); tgt = Vector(a[1]).lerp(Vector(b[1]), s)
        camkey(f0 + round((f1 - f0) * u), loc, tgt, lens, roll)

# ---------- billboards (money counters) ----------
plate_m = M('plate', '#111318', 0.35); txt_w = M('txtw', '#ffffff', 0.4, 1.2); txt_g = M('txtg', '#35ff6e', 0.4, 1.6)
def counter(name, pos, wdt, hgt, size, values):
    e = empty(name, pos); c = e.constraints.new('COPY_ROTATION'); c.target = cam
    box(name + 'pl', (wdt, hgt, 0.06), (0, 0, -0.04), plate_m, 0.05, e)
    box(name + 'ed', (wdt + 0.1, hgt + 0.1, 0.04), (0, 0, -0.07), white, 0.05, e)
    prefs.keyframe_new_interpolation_type = 'CONSTANT'
    for i, (f, body, green) in enumerate(values):
        t = text(name + 't', body, size, txt_g if green else txt_w, e, (0, 0, 0.0))
        fend = values[i + 1][0] if i + 1 < len(values) else 10 ** 6
        if f > 1:
            t.scale = (0, 0, 0); t.keyframe_insert('scale', frame=1); t.keyframe_insert('scale', frame=f - 1)
        t.scale = (1, 1, 1); t.keyframe_insert('scale', frame=f)
        if fend < 10 ** 6:
            t.keyframe_insert('scale', frame=fend - 1); t.scale = (0, 0, 0); t.keyframe_insert('scale', frame=fend)
    prefs.keyframe_new_interpolation_type = 'LINEAR'
    return e
cD = counter('cD', (0, 0, 3.15), 1.35, 0.55, 0.34, [(1, '$12', False), (F(2.79), '$13', True)])
cF = counter('cF', (-10.5, 24, 16.2), 8.4, 1.5, 0.95, [(1, '$1,000,000,000', False), (F(5.05), '$1,000,000,001', True), (F(5.57), '$1,000,000,002', True),
                                                      (F(5.91), '$1,000,000,003', True), (F(6.85), '$1,000,000,004', True), (F(8.15), '$1,000,000,005', True), (F(8.85), '$1,000,000,006', True)])
for cc, f in ((cD, F(2.79)),) + tuple((cF, F(t)) for t in (5.05, 5.57, 5.91)):
    key(cc, f - 1, scale=1.0); key(cc, f + 1, scale=1.35); key(cc, f + 5, scale=1.0)

# ---------- money ----------
bill_m = M('bill', '#2fd45a', 0.5, 0.25); bill_i = M('billi', '#c9ffd6', 0.5)
def bill(f0, p0, vel, life=40, spin=1.0):
    e = empty('bill', (0, 0, -200))
    box('b', (0.62, 0.3, 0.02), (0, 0, 0), bill_m, 0.008, e); box('bi', (0.3, 0.16, 0.024), (0, 0, 0), bill_i, 0, e)
    key(e, 1, loc=(0, 0, -200)); key(e, max(2, f0 - 1), loc=(0, 0, -200))
    rx, ry, rz = [random.uniform(0, 360) for _ in range(3)]
    for i in range(0, life + 1, 3):
        t = i / 30
        p = (p0[0] + vel[0] * t, p0[1] + vel[1] * t, p0[2] + vel[2] * t - 4.2 * t * t)
        key(e, f0 + i, loc=p, rot=(rx + 400 * t * spin, ry + 260 * t * spin, rz + 180 * t))
    key(e, f0 + life + 1, loc=(0, 0, -200))

# =============== SHOTS ===============
key(D['root'], 1, loc=(0, 0, 0), rot=(0, 0, 0)); key(cD, 1, loc=(0, 0, 3.15)); key(cF, 1, loc=(-10.5, 24, 16.2))
key(FX['root'], 1, loc=(-12.6, 24, -60), rot=(0, 0, 90)); key(FOX, 1, loc=(-19.5, 24, 0), rot=(0, 0, 90), scale=1.0)
# S1 0.0-1.3 hook: camera flies down the street to Doksey (he waves)
f = 1
pose(D, 1, cut=False, armR=(0, 150, 0), armL=(0, -14, 0), head=(0, 0, 0), hip=(0, 0, 0), legL=(0, 0, 0), legR=(0, 0, 0)); face(D, 1, 'grin', cut=False)
for i, fr in enumerate(range(1, 40, 5)): key(D['armR'], fr, rot=(0, 138 + 30 * (i % 2), 0)); key(D['hip'], fr, loc=(0, 0, 0.9 + 0.05 * (i % 2)))
shot(1, 39, ((3, -62, 30), (0, 10, 4)), ((0.5, -6.2, 1.5), (0, 0, 1.75)), 18, steps=lambda u: 1 - (1 - u) ** 2.6)
# S2 1.3-2.4 low close: he cracks his knuckles ("every time you crack")
f = F(1.3) + 1
pose(D, f, armR=(-60, 0, 34), armL=(-60, 0, -34), hip=(0, 0, 0)); snap(D['hip'], f, loc=(0, 0, 0.9)); face(D, f, 'smug')
fc = F(1.98)
for prt, sgn in (('armR', 1), ('armL', -1)):
    key(D[prt], fc - 2, rot=(-60, 0, sgn * 34)); key(D[prt], fc, rot=(-78, 0, sgn * 40)); key(D[prt], fc + 3, rot=(-56, 0, sgn * 30))
key(D['hip'], fc - 2, scale=1.0); key(D['hip'], fc, scale=(1.08, 1.08, 0.9)); key(D['hip'], fc + 4, scale=1.0)
face(D, fc - 1, 'smug', cut=False); face(D, fc, 'squint'); face(D, fc + 6, 'grin')
key(D['head'], f, rot=(0, 0, 0)); key(D['head'], fc, rot=(0, 12, 0)); key(D['head'], fc + 6, rot=(-6, -6, 0))
shot(f, F(2.4), ((1.15, -2.9, 0.75), (0, 0, 1.55)), ((0.85, -2.45, 0.8), (0, 0, 1.6)), 20, roll=-5)
# S3 2.4-3.3 counter above his head: $12 -> $13, a bill flies up
f = F(2.4) + 1
pose(D, f, armR=(0, 150, 0), armL=(0, -150, 0), head=(-22, 0, 0)); face(D, f, 'grin')
for i, fr in enumerate(range(f, F(3.3), 4)): key(D['hip'], fr, loc=(0, 0, 0.9 + 0.12 * (i % 2)))
shot(f, F(3.3), ((-0.9, -3.6, 1.2), (0, 0, 2.55)), ((-0.6, -3.1, 1.3), (0, 0, 2.7)), 22, roll=4)
for i in range(5): bill(F(2.79) + i, (random.uniform(-0.4, 0.4), -0.5, 2.2), (random.uniform(-1.6, 1.6), random.uniform(-1.2, 0.2), random.uniform(3.2, 4.6)), 26)
# S4 3.3-4.5 Fox's huge house from the ground, shaking ("Fox is a billionaire")
f = F(3.3) + 1
shot(f, F(4.5), ((-6.6, 25.6, 0.35), (-14.5, 24, 9.0)), ((-7.4, 25.2, 0.4), (-14.5, 24, 10.5)), 13, roll=-6)
snap(D['root'], f, loc=(-9.6, 22.6, 0.05), rot=(0, 0, -100))  # tiny hero in the foreground corner, looking up
pose(D, f, armR=(0, 12, 0), armL=(0, -12, 0), head=(-30, 0, 0), hip=(0, 0, 0)); snap(D['hip'], f, loc=(0, 0, 0.9)); face(D, f, 'shock')
snap(cD, f, loc=(0, 0, -300))
for i, fr in enumerate(range(f, F(5.0), 2)): key(FOX, fr, loc=(-19.5 + 0.06 * ((i % 2) * 2 - 1), 24, 0), rot=(0, 0, 90))
# S5 4.5-5.0 fast push-in to her window
f = F(4.5) + 1
shot(f, F(5.0), ((1.5, 23.2, 2.4), (-13, 24, 6.2)), ((-7.2, 23.9, 5.6), (-13, 24, 6.4)), 20, steps=lambda u: u * u)
# S6 5.05-6.5 "Crack crack crack": the house jumps on every crack, money shoots out of the windows
f = F(5.0) + 1
shot(f, F(6.5), ((-0.5, 27.5, 0.9), (-14.5, 24, 7.6)), ((-1.6, 26.8, 1.0), (-14.5, 24, 8.0)), 15, roll=4)
snap(FOX, f, loc=(-19.5, 24, 0), scale=1.0)
for t in (5.05, 5.57, 5.91):
    fc = F(t)
    key(FOX, fc - 2, scale=(1, 1, 1), loc=(-19.5, 24, 0)); key(FOX, fc, scale=(1.06, 1.06, 0.9), loc=(-19.5, 24, 0))
    key(FOX, fc + 3, scale=(0.97, 0.97, 1.09), loc=(-19.5, 24, 0.5)); key(FOX, fc + 7, scale=(1, 1, 1), loc=(-19.5, 24, 0))
    for i in range(9):
        wy = 24 + random.choice((-3.9, 0, 3.9)); wz = random.choice((1.9, 5.2, 8.5))
        bill(fc + i % 3, (-13.8, wy, wz), (random.uniform(4, 9), random.uniform(-2.5, 2.5), random.uniform(2, 6)), 34)
# S7 6.5-7.15 reaction: Doksey's shocked face
f = F(6.5) + 1
snap(D['root'], f, loc=(0, 0, 0), rot=(0, 0, 0)); pose(D, f, armR=(0, 25, 0), armL=(0, -25, 0), head=(-8, 0, -38)); face(D, f, 'shock')
key(D['hip'], f, scale=(1.0, 1.0, 1.0)); key(D['hip'], f + 2, scale=(0.94, 0.94, 1.1)); key(D['hip'], f + 6, scale=1.0)
key(D['head'], F(7.15), rot=(-12, 0, -46))
shot(f, F(7.15), ((-1.45, -1.9, 2.05), (0, 0, 2.08)), ((-1.2, -1.55, 2.08), (0, 0, 2.1)), 24, roll=-6)
# S8 7.15-8.3 Fox in her doorway cracking her neck ("She cracks all the time")
f = F(7.15) + 1
snap(FX['root'], f, loc=(-12.6, 24, 0.35))
pose(FX, 1, cut=False, armR=(0, 38, 0), armL=(0, -38, 0), head=(0, 0, 0), hip=(0, 0, 0)); face(FX, 1, 'smug', cut=False)
for t, a in ((7.31, 30), (7.75, -30), (8.15, 30)):
    fc = F(t); key(FX['head'], fc - 2, rot=(0, -a * 0.3, 0)); key(FX['head'], fc, rot=(0, a, 0)); key(FX['head'], fc + 5, rot=(0, a * 0.7, 0))
    key(FX['hip'], fc - 2, scale=1.0); key(FX['hip'], fc, scale=(1.06, 1.06, 0.93)); key(FX['hip'], fc + 4, scale=1.0)
    for i in range(4): bill(fc + i, (-12.2, 24 + random.uniform(-0.3, 0.3), 2.3), (random.uniform(1.5, 4), random.uniform(-2.2, 2.2), random.uniform(3, 5)), 28)
shot(f, F(8.3), ((-9.3, 25.5, 0.75), (-12.6, 24, 1.95)), ((-9.9, 25.1, 0.8), (-12.6, 24, 2.0)), 20, roll=5)
# S9 8.3-9.2 bird's eye: money raining on her lawn ("every day")
f = F(8.3) + 1
shot(f, F(9.2), ((3.5, 21, 21), (-11.5, 24, 1.5)), ((1.5, 22, 17), (-11.5, 24, 1.5)), 18, roll=-4)
snap(cF, f, loc=(0, 0, -300))
for i in range(46): bill(f - 14 + i % 22, (random.uniform(-13.5, -6.5), random.uniform(18.5, 29.5), random.uniform(9, 19)), (random.uniform(-0.5, 0.5), random.uniform(-0.5, 0.5), -1.5), 50, 0.6)
# S10 9.2-10 the angry neighbour ("Her neighbors complain")
f = F(9.2) + 1
pose(N, 1, cut=False, armR=(0, 12, 0), armL=(-150, 0, 0), head=(6, 0, 0), hip=(10, 0, 0)); face(N, 1, 'angry', cut=False)
for i, fr in enumerate(range(f, 302, 3)):
    key(N['armL'], fr, rot=(-150 + 26 * (i % 2), 0, -8)); key(N['hip'], fr, loc=(0, 0, 0.9 + 0.04 * (i % 2)))
    key(N['mouth'], fr, scale=(1.25, 1, 3.4 if i % 2 else 1.6))
shot(f, 300, ((-6.6, 38.3, 0.7), (-9.2, 39.5, 1.95)), ((-7.1, 38.6, 0.8), (-9.2, 39.5, 2.0)), 20, roll=-7)

def set_interp(mode='LINEAR'):
    for a in bpy.data.actions:
        for layer in a.layers:
            for strip in layer.strips:
                for cb in strip.channelbags:
                    for fc in cb.fcurves:
                        for kp in fc.keyframe_points: kp.interpolation = mode
set_interp()
# ---------- render ----------
out = './'
mode = argv[0] if argv else 'none'
if mode == 'stills':
    S.cycles.samples = 8; S.render.resolution_percentage = 50
    for fr in [int(x) for x in argv[1].split(',')]:
        S.frame_set(fr); S.render.filepath = f'{out}stills/{fr:04d}.jpg'; bpy.ops.render.render(write_still=True)
elif mode == 'range':
    a, b = int(argv[1]), int(argv[2])
    for fr in range(a, b + 1):
        S.frame_set(fr); S.render.filepath = f'{out}frames/{fr:04d}.jpg'; bpy.ops.render.render(write_still=True)
print('DONE', mode)
