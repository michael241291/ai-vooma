"""Pip v2: sculpted character (real 3D eyes, lids, brows, soft body) + cinematic cosy-night living room."""
import math
import os
import random

import bpy
import cairo

import pip_kit as K

TEX2 = '/home/claude/pip_tex2'


def setup(res=60, samples=8, world='#26346B'):
    sc = K.setup(res=res, samples=samples)
    vs = sc.view_settings
    vs.view_transform = 'AgX'; vs.look = 'AgX - Medium High Contrast'; vs.exposure = 0.35
    try:
        vs.view_transform = 'Khronos PBR Neutral'; vs.look = 'None'; vs.exposure = 0.0
    except TypeError:
        pass
    sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2
    bg = sc.world.node_tree.nodes['Background']
    bg.inputs['Color'].default_value = K.hexcol(world); bg.inputs['Strength'].default_value = 0.25
    return sc


def soft(col, rough=0.5, coat=0.0, sss=0.0, bump=0.0, bscale=60.0, name=None, sheen=0.0):
    m = bpy.data.materials.new(name or 'soft' + col); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    c = K.hexcol(col)
    b.inputs['Base Color'].default_value = c; b.inputs['Roughness'].default_value = rough
    b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = 0.25
    b.inputs['Sheen Weight'].default_value = sheen
    b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (0.1, 0.04, 0.02)
    if bump:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bscale; n.inputs['Detail'].default_value = 3
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.01
        nt.links.new(n.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def wood(col1, col2, scale=3.0, name='wood'):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 9, 9)
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 5; n.inputs['Distortion'].default_value = 0.8
    r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = K.hexcol(col1); r.color_ramp.elements[1].color = K.hexcol(col2)
    r.color_ramp.elements[0].position = 0.35; r.color_ramp.elements[1].position = 0.65
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], n.inputs['Vector'])
    nt.links.new(n.outputs['Fac'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.35; b.inputs['Coat Weight'].default_value = 0.2
    return m


def puff(loc, size, m, parent=None, rot=(0, 0, 0), crease=0.0, lv=3):
    """Pillow-soft rounded block (subdivided cube blended toward a box)."""
    bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0)); o = bpy.context.object
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bv = o.modifiers.new('b', 'BEVEL'); bv.width = min(size) * (0.36 - 0.3 * crease); bv.segments = 2
    ss = o.modifiers.new('s', 'SUBSURF'); ss.levels = lv - 1; ss.render_levels = lv - 1
    for p in o.data.polygons:
        p.use_smooth = True
    o.location = loc; o.rotation_euler = rot; o.data.materials.append(m)
    if parent:
        o.parent = parent
    return o


MOUTHS = ('o', 'wobble', 'smile', 'grin', 'flat', 'scream')


def mouth_png(kind):
    os.makedirs(TEX2, exist_ok=True); p = f'{TEX2}/mouth_{kind}.png'
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 512, 512); c = cairo.Context(s); dark = (0.16, 0.03, 0.05)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)

    def cavity():
        c.set_source_rgb(*dark); c.fill_preserve(); c.save(); c.clip()
    if kind == 'smile':
        c.move_to(130, 220); c.curve_to(190, 330, 322, 330, 382, 220); c.set_source_rgb(*dark); c.set_line_width(26); c.stroke()
    elif kind == 'flat':
        c.move_to(170, 262); c.line_to(342, 250); c.set_source_rgb(*dark); c.set_line_width(26); c.stroke()
    elif kind == 'wobble':                              # clenched, wavy grimace with teeth
        c.move_to(90, 230); c.curve_to(150, 170, 200, 215, 256, 200); c.curve_to(312, 185, 362, 170, 422, 230)
        c.curve_to(430, 300, 380, 330, 340, 312); c.curve_to(290, 292, 230, 335, 180, 312); c.curve_to(130, 330, 82, 300, 90, 230); c.close_path()
        c.set_source_rgb(1, 0.99, 0.95); c.fill_preserve(); c.set_source_rgb(*dark); c.set_line_width(20); c.stroke()
        c.set_line_width(9)
        for x in (150, 205, 256, 307, 362):
            c.move_to(x, 205); c.line_to(x, 308); c.stroke()
        c.move_to(100, 256); c.curve_to(190, 246, 320, 266, 412, 256); c.stroke()
    else:
        if kind == 'grin':
            c.move_to(100, 190); c.curve_to(200, 215, 312, 215, 412, 190); c.curve_to(400, 380, 112, 380, 100, 190); c.close_path()
        elif kind == 'scream':
            c.move_to(256, 80); c.curve_to(420, 80, 400, 440, 256, 440); c.curve_to(112, 440, 92, 80, 256, 80); c.close_path()
        else:
            c.save(); c.translate(256, 256); c.scale(0.8, 1); c.arc(0, 0, 90, 0, 7); c.restore()
        cavity()
        c.save(); c.translate(256, 430 if kind == 'scream' else 350); c.scale(1.25, 0.75); c.arc(0, 0, 90, 0, 7); c.restore(); c.set_source_rgb(0.93, 0.36, 0.42); c.fill()
        if kind != 'o':
            c.rectangle(0, 0, 512, 125 if kind == 'scream' else 236); c.set_source_rgb(1, 0.99, 0.95); c.fill()
        c.restore(); c.new_path()
    s.write_to_png(p); return p


class Pip2:
    """Feet at root origin, about 0.62 tall, 0.62 wide, faces -Y."""

    def __init__(self, loc=(0, 0, 0), col='#FF7A12', dark='#E85D04', leaf=True, iris='#5B2E0F'):
        self.root = K.empty(loc); r = self.root
        self.m = soft(col, 0.42, coat=0.35, sss=0.12, bump=0.05, bscale=90, name='p2body')
        lidm = soft(dark, 0.45, coat=0.2, sss=0.1, name='p2lid')
        self.body = puff((0, 0, 0.33), (0.64, 0.52, 0.56), self.m, r)
        white = soft('#FFFFFF', 0.12, coat=1.0, name='p2eye'); irm = soft(iris, 0.2, coat=1.0, name='p2iris')
        blk = soft('#0A0508', 0.1, coat=1.0, name='p2pup'); hl = K.mat('#FFFFFF', 0.2, emit=5.0, name='p2hl')
        self.eyes = []
        for sx in (-1, 1):
            e = K.empty((sx * 0.125, -0.225, 0.405), r)
            ball = K.sphere((0, 0, 0), 0.115, parent=e, m=white, seg=40); ball.scale = (1, 0.62, 1.12)
            g = K.empty((0, 0, 0), e)                                   # gaze pivot
            ir = K.sphere((0, -0.052, 0), 0.062, parent=g, m=irm, seg=32); ir.scale = (1, 0.42, 1.05)
            pu = K.sphere((0, -0.066, 0), 0.038, parent=g, m=blk, seg=24); pu.scale = (1, 0.42, 1.05)
            h1 = K.sphere((-0.024, -0.080, 0.028), 0.014, parent=g, m=hl); h1.scale = (1, 0.4, 1); K.sphere((0.02, -0.080, -0.022), 0.007, parent=g, m=hl).scale = (1, 0.4, 1)
            lsc = K.empty((0, 0, 0), e); lsc.scale = (1.0, 0.78, 1.12); lid = K.empty((0, 0, 0), lsc); bpy.ops.mesh.primitive_uv_sphere_add(radius=0.122, segments=40, ring_count=24); lo = bpy.context.object
            import bmesh
            bm = bmesh.new(); bm.from_mesh(lo.data)
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_inner=True)
            bm.to_mesh(lo.data); bm.free()
            for p in lo.data.polygons:
                p.use_smooth = True
            so = lo.modifiers.new('t', 'SOLIDIFY'); so.thickness = 0.006
            lo.data.materials.append(lidm); lo.parent = lid
            brow = K.empty((0, -0.075, 0.16), e)
            b = puff((0, 0, 0), (0.15, 0.035, 0.036), soft('#5A2407', 0.6, name='p2brow'), brow, lv=2)
            self.eyes.append(dict(root=e, gaze=g, iris=ir, pupil=pu, lid=lid, brow=brow, sx=sx, ball=ball))
        self.mouths = {}
        for k in MOUTHS:
            bpy.ops.mesh.primitive_grid_add(x_subdivisions=16, y_subdivisions=16, size=1); q = bpy.context.object
            q.rotation_euler = (math.pi / 2, 0, 0); bpy.ops.object.transform_apply(rotation=True, location=False, scale=False)
            q.scale = (0.24, 1, 0.24); q.location = (0, -0.4, 0.2); q.parent = r
            sw = q.modifiers.new('w', 'SHRINKWRAP'); sw.target = self.body; sw.wrap_method = 'PROJECT'
            sw.use_project_y = True; sw.use_project_x = False; sw.use_project_z = False; sw.use_positive_direction = True; sw.offset = 0.004
            m = K.imgmat(mouth_png(k), alpha=True); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = 0.35
            q.data.materials.append(m); self.mouths[k] = q
        blush = soft('#FF4D5E', 0.6, name='p2blush')
        blush.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = 0.55
        for sx in (-1, 1):
            c = K.sphere((sx * 0.235, -0.236, 0.255), 0.04, parent=r, m=blush, seg=20); c.scale = (1, 0.18, 0.6); c.rotation_euler = (0, 0, sx * 0.35)
        self.arms = []
        for sx in (-1, 1):
            a = K.empty((sx * 0.29, -0.04, 0.33), r)
            puff((sx * 0.045, -0.01, -0.07), (0.11, 0.11, 0.2), self.m, a, lv=2, rot=(0, -sx * 0.25, 0))
            K.sphere((sx * 0.075, -0.02, -0.17), 0.066, parent=a, m=self.m, seg=24)
            self.arms.append(a)
        for sx in (-1, 1):
            puff((sx * 0.14, -0.06, 0.035), (0.17, 0.24, 0.09), lidm, r, lv=2)
        self.leaf = K.empty((0, 0, 0.6), r)
        if leaf:
            K.cyl((0, 0, 0.035), 0.017, 0.1, m=soft('#5B7A1F', 0.6, name='stem'), parent=self.leaf)
            lf = K.sphere((0.085, 0, 0.1), 0.085, m=soft('#7ED321', 0.35, coat=0.4, sss=0.2, name='leaf'), parent=self.leaf, seg=28)
            lf.scale = (1, 0.5, 0.2); lf.rotation_euler = (0, -0.55, 0)

    def pose(self, loc, rz=0.0, rx=0.0, ry=0.0, mouth='smile', gaze=(0, 0), pupil=1.0, lid=0.0, brow=(0.0, 0.0), wide=1.0,
             arms=((0, 0, 0), (0, 0, 0)), squash=0.0, leaf=0.0):
        """gaze (x, z) in -1..1; pupil/iris scale; lid 0 open..1 shut; brow (raise, angle: + worried, - angry); arms euler per side."""
        r = self.root; K.show(r, True); r.location = loc; r.rotation_euler = (rx, ry, rz)
        r.scale = (1 + 0.14 * squash, 1 + 0.14 * squash, 1 - 0.18 * squash)
        for e in self.eyes:
            e['root'].scale = (wide, 1, wide)
            e['gaze'].location = (gaze[0] * 0.04, 0.012 * abs(gaze[0]), gaze[1] * 0.045)
            e['gaze'].rotation_euler = (-gaze[1] * 0.35, 0, gaze[0] * 0.45)
            e['iris'].scale = (pupil, 0.42, 1.05 * pupil); e['pupil'].scale = (pupil, 0.42, 1.05 * pupil)
            e['lid'].rotation_euler = (-1.15 + 1.75 * lid, 0, 0)          # tucked back when open
            e['brow'].location = (0, -0.075, 0.150 + 0.028 * brow[0]); e['brow'].rotation_euler = (0, e['sx'] * brow[1], 0)
        for k, o in self.mouths.items():
            K.show(o, k == mouth)
        for a, eu in zip(self.arms, arms):
            a.rotation_euler = eu
        self.leaf.rotation_euler = (0, leaf, 0)


def area(loc, look, energy, col, size):
    bpy.ops.object.light_add(type='AREA', location=loc); o = bpy.context.object
    o.data.energy = energy; o.data.color = col; o.data.size = size
    t = K.empty(look); k = o.constraints.new('TRACK_TO'); k.target = t; k.track_axis = 'TRACK_NEGATIVE_Z'; k.up_axis = 'UP_Y'
    return o


def cosy_room(seed=4, wall='#17636B', panel='#1F7A80', c1='#C2406B', c2='#D14E79'):
    """Night living room. Couch seat top z=0.5 centred on x=0,y=0; camera on -Y."""
    rnd = random.Random(seed)
    K.box((0, 0, -0.05), (10, 10, 0.1), m=wood('#5A331C', '#8A5430', 2.0, 'floor'))
    K.box((0, 1.6, 2), (10, 0.1, 5), m=soft(wall, 0.85, bump=0.08, bscale=200, name='wall'))
    for i in range(-6, 7):                                                         # panelled wainscot
        K.box((i * 0.62, 1.53, 0.55), (0.52, 0.04, 0.95), m=soft(panel, 0.6, name='panel'), bevel=0.015)
    K.box((0, 1.52, 1.1), (10, 0.08, 0.06), m=soft('#2B8F93', 0.5, name='rail'), bevel=0.012)
    rug = soft('#F2E3C6', 0.95, bump=0.5, bscale=120, sheen=0.5, name='rug'); K.cyl((0, -0.9, 0.01), 1.6, 0.03, m=rug, verts=64)
    couch = soft(c1, 0.85, bump=0.25, bscale=170, sheen=0.6, name='couch'); couch2 = soft(c2, 0.85, bump=0.25, bscale=170, sheen=0.6, name='couch2')
    puff((0, 0.15, 0.2), (2.5, 1.0, 0.36), couch, crease=0.5)
    for sx in (-1, 1):
        puff((sx * 0.56, 0.02, 0.42), (1.1, 0.95, 0.26), couch2)
        puff((sx * 0.56, 0.5, 0.78), (1.1, 0.32, 0.66), couch2, rot=(-0.12, 0, 0))
        puff((sx * 1.28, 0.12, 0.42), (0.32, 1.05, 0.66), couch)
    # window with moonlit snow, left
    glow = K.mat('#3C5FD0', 0.4, emit=1.6, name='night'); K.box((-0.95, 1.5, 1.75), (0.85, 0.03, 1.0), m=glow)
    fr = soft('#F3EADB', 0.5, name='frame')
    for x in (-1.39, -0.95, -0.51):
        K.box((x, 1.47, 1.75), (0.05, 0.06, 1.06), m=fr)
    for z in (1.24, 1.75, 2.26):
        K.box((-0.95, 1.45, z), (0.97, 0.05, 0.05), m=fr)
    for _ in range(26):
        K.sphere((-0.95 + rnd.uniform(-0.4, 0.4), 1.46, 1.75 + rnd.uniform(-0.45, 0.45)), rnd.uniform(0.008, 0.018), m=K.mat('#FFFFFF', 0.5, emit=2.0, name=None), seg=8)
    # lamp, right
    K.cyl((1.62, 0.75, 0.75), 0.025, 1.5, m=soft('#C99A3B', 0.3, name='brass')); K.cone((1.62, 0.75, 1.62), 0.32, 0.2, 0.4, m=K.mat('#FFC27A', 0.7, emit=4.5, name='shade'), verts=40)
    lamp = K.point((1.45, 0.45, 1.6), 55, (1.0, 0.66, 0.36)); lamp.data.shadow_soft_size = 0.3
    # string lights
    wire_m = soft('#12343A', 0.6, name='wire'); cols = ['#FF4D4D', '#FFC93C', '#4CD964', '#4DA3FF', '#FF6AD5']
    for i in range(17):
        x = -2.0 + i * 0.25; z = 2.38 - 0.16 * math.sin((i % 8) / 8 * math.pi)
        K.sphere((x, 1.42, z), 0.035, m=K.mat(cols[i % 5], 0.3, emit=9.0, name=f'sl{i % 5}'), seg=12)
    # pictures + plant + tree bokeh
    for x, z, c, s in ((0.35, 1.75, '#FFB703', 0.42), (0.85, 1.6, '#FB8500', 0.3)):
        K.box((x, 1.5, z), (s + 0.08, 0.04, s * 1.2 + 0.08), m=soft('#3B2417', 0.4, name='pf')); K.box((x, 1.47, z), (s, 0.03, s * 1.2), m=soft(c, 0.7, name='pp' + c))
        K.sphere((x, 1.45, z - 0.03), s * 0.22, m=soft('#FFF1D0', 0.7, name='sun')).scale = (1, 0.1, 1)
    for k, (r0, z) in enumerate(((0.6, 0.65), (0.48, 1.05), (0.34, 1.42))):
        K.cone((-1.95, 0.7, z), r0, 0.04, 0.62, m=soft('#1E7A43', 0.8, bump=0.8, bscale=60, name='tree'), verts=28)
    for i in range(24):
        a = i * 2.4; zz = 0.45 + i / 24 * 1.15; rr = 0.62 - (zz - 0.4) * 0.42
        K.sphere((-1.95 + rr * math.cos(a), 0.7 - abs(rr * math.sin(a)), zz), 0.03, m=K.mat(cols[i % 5], 0.3, emit=9.0, name=f'sl{i % 5}'), seg=10)
    # three-point lighting
    area((1.6, -1.9, 2.1), (0, 0, 0.8), 62, (1.0, 0.80, 0.60), 1.1)       # warm key
    area((-1.9, -1.4, 1.5), (0, 0, 0.7), 22, (0.45, 0.60, 1.0), 1.6)      # cool fill
    area((-0.9, 1.25, 2.3), (0, 0, 0.9), 75, (0.55, 0.72, 1.0), 0.7)      # moon rim
    return dict(lamp=lamp)


# ---------------- acting: eased pose keys + automatic secondary motion ----------------
ZERO = dict(x=0, y=0, z=0, rx=0, ry=0, rz=0, gx=0, gz=0, pupil=1, lid=0, br=0, ba=0, wide=1, lx=0, ly=0, lz=0, Rx=0, Ry=0, Rz=0, sq=0)


def back(u, s=1.4):
    """Ease-out with a small overshoot (snappy cartoon settle)."""
    u = max(0.0, min(1.0, u)) - 1; return u * u * ((s + 1) * u + s) + 1


class Act:
    """keys: [(t, move_seconds, {pose changes}, mouth or None)]; each key starts at t and eases to its pose. Values persist."""

    def __init__(self, char, keys, blinks=(), dur=10.0, shiver=()):
        self.c = char; self.blinks = blinks; self.shiver = shiver
        cur = dict(ZERO); self.k = []; mouth = 'smile'
        for t, d, ch, m in keys:
            cur = {**cur, **ch}; mouth = m or mouth; self.k.append((t, max(d, 1e-3), dict(cur), mouth))
        # leaf: damped spring pushed by the body's sideways / vertical acceleration
        n = int(dur * 25) + 2; self.leaf = [0.0] * n; a = v = 0.0; px = [self.at(i / 25) for i in range(n)]
        for i in range(2, n):
            ax = (px[i]['x'] - 2 * px[i - 1]['x'] + px[i - 2]['x']) * 625; az = (px[i]['z'] - 2 * px[i - 1]['z'] + px[i - 2]['z']) * 625
            for _ in range(4):
                v += (-260 * a - 9 * v - 5 * ax - 3 * az) * 0.01; a += v * 0.01
            self.leaf[i] = max(-0.9, min(0.9, a))

    def at(self, t):
        prev = self.k[0][2]; out = prev; m = self.k[0][3]
        for t0, d, p, mo in self.k:
            if t < t0:
                break
            u = back((t - t0) / d); out = {q: out[q] + (p[q] - out[q]) * u for q in p}; m = mo
        return {**out, 'mouth': m}

    def pose(self, t):
        p = self.at(t); lid = p['lid']
        for b in self.blinks:
            if abs(t - b) < 0.09:
                lid = max(lid, 1.0 - abs(t - b) / 0.09 * 0.6)
        sh = sum(a for t0, t1, a in self.shiver if t0 <= t < t1)
        x = p['x'] + sh * math.sin(t * 95); br = 0.10 * math.sin(t * 2.6)
        self.c.pose((x, p['y'], p['z']), rz=p['rz'], rx=p['rx'], ry=p['ry'] + 0.4 * sh * math.sin(t * 80), mouth=p['mouth'], gaze=(p['gx'], p['gz']),
                    pupil=p['pupil'], lid=lid, brow=(p['br'], p['ba']), wide=p['wide'],
                    arms=((p['lx'], p['ly'], p['lz']), (p['Rx'], p['Ry'], p['Rz'])), squash=p['sq'] + br, leaf=self.leaf[min(len(self.leaf) - 1, int(t * 25))])


# ---------------- shots: one full plate per shot, then only the moving region ----------------
def run_shots(update, shots, dur, out):
    """shots: [dict(t0, cam=(loc, look, lens, fstop), box=(left, right, bottom, top) in 0..1)]. Writes plate_<i>.png and f/%04d.png crops."""
    import json
    import sys
    sc = bpy.context.scene; os.makedirs(out + '/f', exist_ok=True); cams = []
    if os.environ.get('FAST', '1') == '1':
        for m in bpy.data.materials:                  # tiny bulbs glow but are not sampled as lamps (much faster)
            if m.name.startswith(('sl', 'star', 'p2hl', 'fire', 'skyn', 'word_dg')):
                m.cycles.emission_sampling = 'NONE'
    for s in shots:
        c = K.Cam(*s['cam']); cams.append(c)
    rd = sc.render; n = int(round(dur * 25)); json.dump(dict(dur=dur, shots=[dict(t0=s['t0'], box=s['box']) for s in shots]), open(out + '/shots.json', 'w'))

    def shoot(f, full, dst):
        t = f / 25; i = max(k for k, s in enumerate(shots) if t >= s['t0'] - 1e-6); update(t); sc.camera = cams[i].c
        b = shots[i]['box']; rd.use_border = not full; rd.use_crop_to_border = not full
        rd.border_min_x, rd.border_max_x, rd.border_min_y, rd.border_max_y = b
        rd.filepath = dst; bpy.ops.render.render(write_still=True)
    if os.environ.get('EXTRA'):                      # "shot:l,r,b,t;..." second small crop into f2/ (something poked out of the main box)
        dn = os.environ.get('EXDIR', 'f2'); ta = float(os.environ.get('EXFROM', 0)); tz = float(os.environ.get('EXTO', 1e9)); os.makedirs(f'{out}/{dn}', exist_ok=True); ex = {int(a.split(':')[0]): tuple(float(x) for x in a.split(':')[1].split(',')) for a in os.environ['EXTRA'].split(';')}
        json.dump(ex, open(f'{out}/{dn}.json', 'w'))
        for f in range(n):
            i = max(k for k, s in enumerate(shots) if f / 25 >= s['t0'] - 1e-6); d = f'{out}/{dn}/{f:04d}.png'
            if i in ex and ta <= f / 25 < tz and not (os.path.exists(d) and os.path.getsize(d) > 0):
                shots[i]['box'] = ex[i]; shoot(f, False, d)
        return
    if os.environ.get('PLATE'):                      # "shot:frame;..." redo a plate from another frame (something stood outside the box at the cut)
        for a in os.environ['PLATE'].split(';'):
            i, f = a.split(':'); shoot(int(f), True, f'{out}/plate_{i}.png')
        return
    if '--preview' in sys.argv:
        for f in [int(x) for x in sys.argv[sys.argv.index('--preview') + 1].split(',')]:
            shoot(f, True, f'{out}/prev_{f:04d}.png')
        return
    for i, s in enumerate(shots):
        d = f'{out}/plate_{i}.png'
        if not os.path.exists(d) or os.path.getsize(d) == 0:
            shoot(int(math.ceil(s['t0'] * 25 - 1e-6)), True, d)
    order = list(range(0, n, 2)) + list(range(1, n, 2))
    for f in order:
        d = f'{out}/f/{f:04d}.png'
        if os.path.exists(d) and os.path.getsize(d) > 0:
            continue
        shoot(f, False, d)


# ---------------- family + Christmas set ----------------
def glasses(ch, col='#2B1B12'):
    m = soft(col, 0.2, coat=1, name='gls')
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.128, minor_radius=0.011, major_segments=40, minor_segments=10); o = bpy.context.object
        o.location = (sx * 0.13, -0.32, 0.40); o.rotation_euler = (math.pi / 2, 0, 0); o.scale = (1, 1.05, 1); o.data.materials.append(m); o.parent = ch.root


def hair_bun(ch, col='#D8D3E3'):
    m = soft(col, 0.7, bump=0.5, bscale=60, sheen=0.5, name='hair'); rnd = random.Random(4)
    for ring, (z, rx, ry, k, s) in enumerate(((0.545, 0.27, 0.20, 13, 0.085), (0.61, 0.20, 0.15, 10, 0.09), (0.665, 0.09, 0.08, 5, 0.095))):   # permed curls
        for i in range(k):
            a = i / k * 2 * math.pi + ring * 0.4
            if ring == 0 and math.sin(a) < -0.75:
                continue
            K.sphere((rx * math.cos(a), 0.03 + ry * math.sin(a), z + rnd.uniform(-.012, .012)), s * rnd.uniform(.9, 1.08), m=m, parent=ch.root, seg=20)


def santa_hat(ch):
    r = soft('#E5243B', 0.8, bump=0.3, bscale=120, sheen=0.5, name='hat'); w = soft('#FFFFFF', 0.95, bump=0.6, bscale=70, sheen=0.6, name='fluff')
    h = K.empty((0.02, 0, 0.60), ch.root); h.rotation_euler = (0, 0.18, 0)
    puff((0, 0, 0.02), (0.50, 0.42, 0.10), w, h, lv=2); K.cone((0.02, 0, 0.22), 0.20, 0.05, 0.36, m=r, parent=h, verts=32)
    K.sphere((0.03, 0, 0.42), 0.065, m=w, parent=h, seg=20)
    return h


def moustache(ch, col='#4A2C1A'):
    m = soft(col, 0.8, name='mst')
    for sx in (-1, 1):
        puff((sx * 0.06, -0.285, 0.272), (0.14, 0.05, 0.045), m, ch.root, rot=(0, sx * 0.3, 0), lv=2)


class Cat:
    """Sleepy loaf cat facing -Y; pose(open 0..1)."""

    def __init__(self, loc, col='#8D99AE', belly='#EDF2F4'):
        self.root = K.empty(loc); r = self.root
        m = soft(col, 0.9, bump=0.35, bscale=140, sheen=0.7, name='fur'); b = soft(belly, 0.9, bump=0.35, bscale=140, sheen=0.7, name='fur2'); pk = soft('#FF9EB5', 0.5, name='pink')
        dk = soft('#1B1420', 0.3, name='cdk')
        self.body = puff((0, 0.12, 0.20), (0.52, 0.66, 0.38), m, r); puff((0, -0.17, 0.13), (0.30, 0.14, 0.24), b, r, lv=2)
        self.head = K.empty((0, -0.24, 0.40), r); h = self.head
        puff((0, 0, 0), (0.42, 0.32, 0.33), m, h); puff((0, -0.15, -0.065), (0.19, 0.08, 0.11), b, h, lv=2); K.sphere((0, -0.198, -0.03), 0.02, m=pk, parent=h).scale = (1.3, 0.8, 0.8)
        for sx in (-1, 1):
            e = K.cone((sx * 0.13, 0, 0.18), 0.085, 0.012, 0.15, m=m, parent=h, verts=20); e.scale = (1, 0.6, 1); e.rotation_euler = (0, sx * 0.25, 0)
            K.cone((sx * 0.13, -0.03, 0.172), 0.05, 0.008, 0.10, m=pk, parent=h, verts=16).scale = (1, 0.5, 1)
            bpy.ops.mesh.primitive_torus_add(major_radius=0.042, minor_radius=0.009, major_segments=24, minor_segments=8); o = bpy.context.object    # closed happy eye (lower half hidden in the fur)
            o.location = (sx * 0.10, -0.155, 0.012); o.rotation_euler = (math.pi / 2, 0, 0); o.scale = (1, 0.75, 1); o.data.materials.append(dk); o.parent = h
            lid = K.sphere((sx * 0.10, -0.135, -0.022), 0.052, m=m, parent=h, seg=20); lid.scale = (1.25, 0.62, 0.62)
            puff((sx * 0.10, -0.24, 0.045), (0.13, 0.16, 0.09), b, r, lv=2)
        self.tail = K.empty((0.24, 0.32, 0.10), r)
        for i in range(6):
            a = i * 0.42; K.sphere((0.05 + 0.20 * math.sin(a), -0.28 + 0.24 * math.cos(a) - 0.02 * i, 0.0), 0.062 - 0.004 * i, m=m, parent=self.tail, seg=16)

    def pose(self, t):
        b = 1 + 0.03 * math.sin(t * 3); self.body.scale = (b, 1, b); self.head.location = (0, -0.24, 0.40 + 0.006 * math.sin(t * 3)); self.tail.rotation_euler = (0, 0, 0.12 * math.sin(t * 2))


def tree_big(loc, h=2.6, r=0.95, bulbs=54, seed=2):
    x, y, z = loc; g = soft('#157A43', 0.85, bump=0.9, bscale=45, sheen=0.3, name='tr'); rnd = random.Random(seed); n = 5
    K.cyl((x, y, z + 0.12), 0.09, 0.3, m=soft('#5C3A21', 0.8, name='trk'))
    for k in range(n):
        f = k / n; K.cone((x, y, z + 0.45 + f * (h - 0.6)), r * (1 - f * 0.82), r * (1 - f) * 0.25, h / n * 1.5, m=g, verts=40)
    cols = ['#FF4D4D', '#FFC93C', '#5CE07B', '#5AB0FF', '#FF6AD5']
    for i in range(bulbs):
        f = (i + 0.5) / bulbs; a = i * 2.399; zz = z + 0.3 + f * (h - 0.6); rr = r * (1 - 0.86 * f) * 0.97
        if math.sin(a) > 0.25:
            continue
        p = (x + rr * math.cos(a), y + rr * math.sin(a), zz)
        if i % 3 == 0:
            K.sphere(p, 0.062, m=soft(['#E5243B', '#F4B41A', '#F1F1F1'][i // 3 % 3], 0.12, coat=1, name=f'orn{i // 3 % 3}'), seg=20)
        else:
            K.sphere(p, 0.028, m=K.mat(cols[i % 5], 0.3, emit=10.0, name=f'sl{i % 5}'), seg=10)
    K.cone((x, y, z + h + 0.12), 0.13, 0.0, 0.26, m=K.mat('#FFD23F', 0.3, emit=5, name='star'), verts=5)


def gift2(loc, s, col, rib):
    e = K.empty(loc); puff((0, 0, s[2] / 2), s, soft(col, 0.45, coat=0.3, name='g' + col), e, crease=0.75, lv=2); rm = soft(rib, 0.3, coat=0.6, name='r' + rib)
    K.box((0, 0, s[2] / 2), (0.05, s[1] + 0.012, s[2] + 0.012), m=rm, parent=e); K.box((0, 0, s[2] / 2), (s[0] + 0.012, 0.05, s[2] + 0.012), m=rm, parent=e)
    for sx in (-1, 1):
        q = K.sphere((sx * 0.055, 0, s[2] + 0.035), 0.055, m=rm, parent=e, seg=16); q.scale = (1.1, 0.6, 0.6); q.rotation_euler = (0, -sx * 0.5, 0)
    return e


def party_room():
    """Christmas party: tree behind x=0, fireplace left, quiet corner with a pouf at x=4."""
    K.box((2, 0, -0.05), (14, 10, 0.1), m=wood('#5A331C', '#8A5430', 2.0, 'floor'))
    K.box((2, 2.2, 2), (14, 0.1, 5), m=soft('#2A3F8F', 0.85, bump=0.08, bscale=200, name='wall'))
    for i in range(-8, 15):
        K.box((i * 0.62, 2.13, 0.5), (0.52, 0.04, 0.85), m=soft('#3650AD', 0.6, name='panel'), bevel=0.015)
    K.box((2, 2.12, 1.0), (14, 0.08, 0.06), m=soft('#4862C4', 0.5, name='rail'), bevel=0.012)
    rug = soft('#F2E3C6', 0.95, bump=0.5, bscale=120, sheen=0.5, name='rug'); K.cyl((0, -0.2, 0.01), 1.9, 0.03, m=rug, verts=64); K.cyl((4, 0, 0.01), 1.3, 0.03, m=soft('#C2406B', 0.95, bump=0.5, bscale=120, sheen=0.5, name='rug2'), verts=64)
    tree_big((0.05, 1.35, 0))
    st = soft('#EFE6DA', 0.8, bump=0.3, bscale=30, name='stone')
    for sx in (-1, 1):
        K.box((-1.75 + sx * 0.52, 1.95, 0.6), (0.26, 0.4, 1.2), m=st, bevel=0.02)
    K.box((-1.75, 1.92, 1.28), (1.5, 0.5, 0.14), m=wood('#6B3E22', '#A8693C', 2.5, 'mantel'), bevel=0.02); K.box((-1.75, 2.1, 0.6), (0.9, 0.1, 1.2), m=soft('#1A1210', 0.9, name='soot'))
    for i in range(7):
        K.sphere((-2.0 + i * 0.08, 1.9, 0.22 + 0.10 * (i % 3)), 0.11, m=K.mat('#FF7A1A' if i % 2 else '#FFC93C', 0.5, emit=9.0, name=f'fire{i % 2}'), seg=14).scale = (0.7, 0.6, 1.6)
    for i, c in enumerate(('#E5243B', '#2A9D8F', '#F4B41A')):
        K.box((-2.2 + i * 0.42, 1.62, 1.02), (0.16, 0.06, 0.34), m=soft(c, 0.9, name='st' + c), bevel=0.03); K.box((-2.2 + i * 0.42, 1.61, 1.18), (0.18, 0.08, 0.08), m=soft('#FFFFFF', 0.95, name='fluff2'), bevel=0.02)
    for x, y, s, c, r in ((-0.75, 0.75, (0.4, 0.36, 0.3), '#E5243B', '#FFE066'), (0.85, 0.8, (0.46, 0.4, 0.36), '#8338EC', '#FFFFFF'), (1.25, 0.65, (0.3, 0.3, 0.22), '#FFBE0B', '#E5243B')):
        gift2((x, y, 0.02), s, c, r)
    cols = ['#FF4D4D', '#FFC93C', '#4CD964', '#4DA3FF', '#FF6AD5']
    for i in range(34):
        K.sphere((-2.4 + i * 0.27, 2.05, 2.55 - 0.18 * math.sin((i % 8) / 8 * math.pi)), 0.038, m=K.mat(cols[i % 5], 0.3, emit=9.0, name=f'sl{i % 5}'), seg=10)
    # quiet corner: window, pouf, lamp
    K.box((3.55, 2.13, 1.75), (0.95, 0.03, 1.1), m=K.mat('#3C5FD0', 0.4, emit=1.8, name='night')); fr = soft('#F3EADB', 0.5, name='frame')
    for x in (3.06, 3.55, 4.04):
        K.box((x, 2.10, 1.75), (0.05, 0.06, 1.16), m=fr)
    for z in (1.19, 1.75, 2.31):
        K.box((3.55, 2.08, z), (1.05, 0.05, 0.05), m=fr)
    K.cyl((4.95, 1.4, 0.7), 0.025, 1.4, m=soft('#C99A3B', 0.3, name='brass')); K.cone((4.95, 1.4, 1.5), 0.32, 0.2, 0.4, m=K.mat('#FFC27A', 0.7, emit=4.5, name='shade'), verts=40)
    puff((4.0, 0.15, 0.17), (1.7, 1.0, 0.34), soft('#2EC4B6', 0.9, bump=0.3, bscale=150, sheen=0.6, name='pouf'))
    for bx, w in ((0, 1.0), (4.0, 0.62)):
        area((bx + 1.6, -2.2, 2.3), (bx, 0, 0.6), 80 * w, (1.0, 0.82, 0.62), 1.2)
        area((bx - 1.9, -1.6, 1.6), (bx, 0, 0.6), 26, (0.5, 0.62, 1.0), 1.6)
        area((bx - 0.6, 1.0, 2.6), (bx, 0, 0.7), 55, (0.7, 0.8, 1.0), 0.7)
    f = K.point((-1.6, 1.3, 0.5), 30, (1.0, 0.5, 0.2)); f.data.shadow_soft_size = 0.3


# ---------------- props shared by later episodes ----------------
class Burst:
    """Confetti / cereal burst: call pose(seconds since the pop); hidden when negative."""

    def __init__(self, loc, n=40, cols=('#FF4D4D', '#FFC93C', '#5CE07B', '#5AB0FF', '#FF6AD5'), seed=1, ring=False, up=3.0, out=1.2, floor=0.05, size=0.045, front=0.5):
        r = random.Random(seed); self.loc = loc; self.floor = floor; self.p = []
        for i in range(n):
            m = soft(cols[i % len(cols)], 0.5, name='bst' + cols[i % len(cols)])
            if ring:
                bpy.ops.mesh.primitive_torus_add(major_radius=size * 0.7, minor_radius=size * 0.32, major_segments=18, minor_segments=8); o = bpy.context.object; o.data.materials.append(m)
            else:
                o = K.box((0, 0, 0), (size, size * 1.5, 0.004), m=m)
            a = r.uniform(0, 6.28); q = out * math.sqrt(r.random())
            self.p.append((o, (q * math.cos(a), q * math.sin(a) * front - 0.15, up * r.uniform(0.6, 1.1)), [r.uniform(-9, 9) for _ in range(3)], r.uniform(0.5, 1) if not ring else 1.0))

    def pose(self, t, g=5.5):
        for o, (vx, vy, vz), w, dr in self.p:
            K.show(o, t >= 0)
            if t < 0:
                continue
            z = self.loc[2] + vz * t - g * dr * t * t / 2; z = max(self.floor, z); s = min(1, t / 0.06)
            o.location = (self.loc[0] + vx * t, self.loc[1] + vy * t, z); o.rotation_euler = tuple(k * min(t, 1.6) for k in w); o.scale = (s, s, s)


def party_hat(ch, c1='#FF4FA3', c2='#FFE066'):
    h = K.empty((0.0, 0, 0.59), ch.root); K.cone((0, 0, 0.13), 0.13, 0.012, 0.28, m=soft(c1, 0.4, coat=0.4, name='ph1'), parent=h, verts=40)
    K.sphere((0, 0, 0.28), 0.04, m=soft(c2, 0.8, bump=0.6, name='ph2'), parent=h, seg=16)
    for i in range(9):
        a = i * 2.4; f = (i + 0.7) / 10; rr = 0.13 * (1 - f) + 0.012 * f
        K.sphere((rr * math.cos(a), rr * math.sin(a), 0.28 * f - 0.01), 0.018, m=soft(c2, 0.5, name='ph3'), parent=h, seg=12)
    return h


def bow_tie(ch, col='#E5243B'):
    m = soft(col, 0.5, coat=0.3, name='bow')
    for sx in (-1, 1):
        puff((sx * 0.075, -0.265, 0.125), (0.13, 0.05, 0.10), m, ch.root, rot=(0, sx * 0.2, 0), lv=2)
    K.sphere((0, -0.28, 0.125), 0.032, m=m, parent=ch.root, seg=16)


def cap(ch, col='#E5243B'):
    m = soft(col, 0.7, bump=0.2, bscale=150, sheen=0.3, name='cap'); h = K.empty((0, 0, 0.555), ch.root)
    o = K.sphere((0, 0.02, 0), 0.27, m=m, parent=h, seg=40); o.scale = (1.0, 0.82, 0.62); puff((0, -0.25, 0.045), (0.40, 0.26, 0.05), m, h, rot=(0.10, 0, 0)); K.sphere((0, 0.02, 0.165), 0.025, m=m, parent=h, seg=12)


def market(seed=8):
    """Bright supermarket aisle: stocked shelf wall behind (y=1.7), shiny floor. Characters stand at z=0."""
    r = random.Random(seed)
    fl = soft('#E9EEF5', 0.18, coat=0.6, name='tile'); K.box((0, 0, -0.05), (12, 10, 0.1), m=fl)
    for i in range(-9, 10):
        K.box((i * 0.7, 0, 0.0012), (0.012, 10, 0.002), m=soft('#C7D0DD', 0.4, name='grout'))
    for j in range(-6, 4):
        K.box((0, j * 0.7, 0.0012), (12, 0.012, 0.002), m=soft('#C7D0DD', 0.4, name='grout'))
    K.box((0, 2.35, 2), (12, 0.1, 5), m=soft('#1C8C7D', 0.8, name='mw')); sh = soft('#F7F7FB', 0.4, name='shelf'); tag = soft('#FFD23F', 0.5, name='tag')
    cols = ['#FF5A5F', '#FFB400', '#3A86FF', '#8AC926', '#8338EC', '#FF7F11', '#00B4D8', '#F15BB5']
    ms = [soft(c, 0.45, coat=0.25, name='pk' + c) for c in cols]; wh = soft('#FFFFFF', 0.5, name='lbl')
    for k, z in enumerate((0.12, 0.72, 1.30, 1.88, 2.46)):
        K.box((0, 1.95, z), (12, 0.7, 0.05), m=sh, bevel=0.008); K.box((0, 1.59, z), (12, 0.02, 0.09), m=sh)
        x = -2.6
        while x < 2.6 and z < 2.4:
            kind = r.random(); w = r.uniform(0.17, 0.25); h = r.uniform(0.30, 0.42); m = r.choice(ms); cnt = r.choice((2, 3))
            for _ in range(cnt):
                if kind < 0.55:
                    K.box((x + w / 2, 1.76, z + 0.025 + h / 2), (w * 0.94, 0.2, h), m=m, bevel=0.012); K.box((x + w / 2, 1.655, z + 0.025 + h * 0.55), (w * 0.62, 0.012, h * 0.32), m=wh)
                elif kind < 0.8:
                    K.cyl((x + w / 2, 1.76, z + 0.025 + h * 0.36), w * 0.44, h * 0.72, m=m, verts=28); K.cyl((x + w / 2, 1.76, z + 0.025 + h * 0.36), w * 0.45, h * 0.28, m=wh, verts=28)
                else:
                    K.cyl((x + w / 2, 1.76, z + 0.025 + h * 0.34), w * 0.38, h * 0.68, m=m, verts=24); K.cyl((x + w / 2, 1.76, z + 0.025 + h * 0.78), w * 0.17, h * 0.22, m=wh, verts=20)
                x += w
            K.box((x - w, 1.575, z), (0.13, 0.012, 0.06), m=tag); x += 0.05
    for x in (-1.3, 1.3):
        K.box((x, 0.6, 3.25), (0.25, 2.4, 0.05), m=K.mat('#FFFFFF', 0.4, emit=6, name='tube'))
    area((1.5, -2.0, 2.4), (0, 0, 0.6), 75, (1.0, 0.90, 0.78), 1.2); area((-1.9, -1.6, 1.7), (0, 0, 0.6), 32, (0.65, 0.78, 1.0), 1.6)
    area((0, 0.4, 3.0), (0, 1.8, 0.9), 30, (1.0, 0.97, 0.92), 1.8); area((-0.8, 1.35, 2.5), (0, 0, 0.8), 45, (0.75, 0.88, 1.0), 0.7)


def chat_png(name, title, msgs, tex='/home/claude/pip_tex2'):
    """Phone chat screen 540x940. msgs: [(mine?, [lines])], newest last."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 940); c = cairo.Context(s); c.set_source_rgb(.95, .96, .99); c.paint()
    c.rectangle(0, 0, 540, 130); c.set_source_rgb(.36, .25, .85); c.fill(); c.select_font_face('Poppins', 0, 1); c.set_font_size(60); c.set_source_rgb(1, 1, 1); c.move_to(40, 90); c.show_text(title)
    y = 152
    for mine, lines in msgs:
        c.set_font_size(76); w = max(c.text_extents(l)[4] for l in lines) + 52; h = len(lines) * 84 + 44; x = 540 - w - 18 if mine else 18; r = 38
        c.new_path(); c.arc(x + w - r, y + r, r, -1.571, 0); c.arc(x + w - r, y + h - r, r, 0, 1.571); c.arc(x + r, y + h - r, r, 1.571, 3.1416); c.arc(x + r, y + r, r, 3.1416, 4.712); c.close_path()
        c.set_source_rgb(*((.18, .75, .42) if mine else (.80, .84, .93))); c.fill(); c.set_source_rgb(*((1, 1, 1) if mine else (.08, .08, .16)))
        for i, l in enumerate(lines):
            c.move_to(x + 28, y + 86 + i * 84); c.show_text(l)
        y += h + 20
    os.makedirs(tex, exist_ok=True); p = f'{tex}/chat_{name}.png'; s.write_to_png(p); return p


# ---------------- snowy street + falling words ----------------
def snow_street(seed=3):
    r = random.Random(seed); snow = soft('#F4F8FF', 0.75, bump=0.25, bscale=25, sheen=0.3, name='snow')
    K.box((0, 0, -0.05), (16, 12, 0.1), m=snow)
    K.box((0, 5.5, 3), (18, 0.1, 9), m=K.mat('#5DB7FF', 0.9, emit=0.75, name='sky'))
    for x, y, s in ((-2.4, 3.4, 2.2), (0.4, 3.9, 2.9), (2.9, 3.4, 2.3)):
        puff((x, y, 0.1), (s * 1.6, 1.6, s * 0.55), snow, lv=3)
    wall = ('#FF7A59', '#FFC93C', '#7B61FF', '#2EC4B6')
    for i, x in enumerate((-2.15, -0.75, 0.75, 2.15)):
        h = (1.25, 1.0, 1.15, 1.3)[i]; K.box((x, 2.35, h / 2), (1.0, 0.8, h), m=soft(wall[i], 0.6, name=f'hw{i}'), bevel=0.02)
        o = K.cone((x, 2.35, h + 0.28), 0.86, 0.02, 0.56, m=snow, verts=4); o.rotation_euler = (0, 0, math.pi / 4); o.scale = (1, 0.85, 1)
        K.box((x - 0.24, 1.94, h * 0.62), (0.24, 0.03, 0.26), m=K.mat('#FFE08A', 0.4, emit=2.2, name='win')); K.box((x + 0.24, 1.94, h * 0.62), (0.24, 0.03, 0.26), m=K.mat('#FFE08A', 0.4, emit=2.2, name='win'))
        K.box((x, 1.94, 0.24), (0.24, 0.04, 0.46), m=soft('#5A2E1A', 0.5, name='door'), bevel=0.02)
    g = soft('#1F8A55', 0.85, bump=0.8, bscale=40, name='pine')
    for x, y, s in ((-1.45, 1.35, 0.8), (1.5, 1.3, 0.9), (-2.7, 1.5, 1.0), (2.8, 1.5, 1.0)):
        for k in range(3):
            K.cone((x, y, s * (0.35 + 0.36 * k)), s * (0.42 - 0.10 * k), 0.02, s * 0.55, m=g, verts=32); K.cone((x, y, s * (0.52 + 0.36 * k)), s * (0.24 - 0.06 * k), 0.015, s * 0.24, m=snow, verts=32)
    area((1.9, -2.4, 2.8), (0, 0, 0.6), 95, (1.0, 0.90, 0.76), 1.1); area((-2.2, -1.8, 1.8), (0, 0, 0.6), 34, (0.6, 0.78, 1.0), 1.8); area((-0.5, 1.2, 3.0), (0, 0.2, 0.8), 60, (0.9, 0.96, 1.0), 1.0)


def word_png(name, lines, tex='/home/claude/pip_tex2', w=1000, h=560, ink=(.08, .08, .16)):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); c.select_font_face('Poppins', 0, 1); c.set_source_rgb(*ink); z = 400
    while True:
        c.set_font_size(z)
        if max(c.text_extents(l)[4] for l in lines) < w * 0.94 and len(lines) * z * 1.08 < h * 0.98:
            break
        z -= 6
    for i, l in enumerate(lines):
        e = c.text_extents(l); c.move_to(w / 2 - e[4] / 2, h / 2 + (i - (len(lines) - 1) / 2) * z * 1.06 + z * 0.35); c.show_text(l)
    os.makedirs(tex, exist_ok=True); p = f'{tex}/word_{name}.png'; s.write_to_png(p); return p


def word_bubble(name, lines, w=0.62, h=0.36, col='#FFFFFF', ink=(.08, .08, .16)):
    """3D speech bubble facing -Y, centre at origin."""
    e = K.empty((0, 0, 0)); m = soft(col, 0.35, coat=0.6, name='wb' + col); puff((0, 0, 0), (w, 0.13, h), m, e, crease=0.35)
    t = K.cone((-w * 0.22, 0, -h * 0.58), 0.075, 0.004, 0.17, m=m, parent=e, verts=24); t.rotation_euler = (math.pi, 0.35, 0); t.scale = (1, 0.7, 1)
    K.plane((0, -0.0665, 0), w * 0.84, h * 0.80, K.imgmat(word_png(name, lines, w=1000, h=int(1000 * h * 0.80 / (w * 0.84)), ink=ink), alpha=True), rot=(math.pi / 2, 0, 0), parent=e)
    return e


def umbrella(col='#FF3B5C', col2='#FFFFFF'):
    e = K.empty((0, 0, 0)); a = soft(col, 0.4, coat=0.4, name='um1'); b = soft(col2, 0.4, coat=0.4, name='um2'); n = 8
    import bmesh
    for i in range(n):
        me = bpy.data.meshes.new('um'); bm = bmesh.new(); rows = []
        for j in range(7):
            ph = j / 6 * 1.25; rows.append([bm.verts.new((0.56 * math.sin(ph) / math.sin(1.25) * math.cos(t), 0.56 * math.sin(ph) / math.sin(1.25) * math.sin(t), 0.34 * (math.cos(ph) - math.cos(1.25)) / (1 - math.cos(1.25)) - 0.035 * (j == 6) * math.sin((k / 4) * math.pi) * -1)) for k in range(5) for t in [(i + k / 4) / n * 2 * math.pi]])
        for j in range(6):
            for k in range(4):
                try:
                    bm.faces.new((rows[j][k], rows[j][k + 1], rows[j + 1][k + 1], rows[j + 1][k]))
                except ValueError:
                    pass
        bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('um', me); bpy.context.collection.objects.link(o); o.parent = e; me.materials.append(a if i % 2 else b)
        for p in me.polygons:
            p.use_smooth = True
        s = o.modifiers.new('t', 'SOLIDIFY'); s.thickness = 0.012
    K.cyl((0, 0, -0.10), 0.014, 0.9, m=soft('#3A2A1E', 0.4, name='umh'), parent=e); K.sphere((0, 0, 0.36), 0.025, m=b, parent=e, seg=12)
    return e


def headphones(ch, col='#1B1F3B', pad='#FF4FA3'):
    h = K.empty((0, 0, 0.33), ch.root); m = soft(col, 0.3, coat=0.7, name='hp1'); p = soft(pad, 0.5, coat=0.3, name='hp2')
    for i in range(61):
        a = math.pi * i / 60; K.sphere((0.345 * math.cos(a), 0.02, 0.33 * math.sin(a) + 0.02), 0.032, m=m, parent=h, seg=14)
    for sx in (-1, 1):
        puff((sx * 0.335, 0.0, 0.03), (0.11, 0.25, 0.27), p, h, lv=3); puff((sx * 0.385, 0.0, 0.03), (0.06, 0.18, 0.20), m, h, lv=2)
    return h


# ---------------- pastel room + money props ----------------
def pastel_room(wall='#FFB8C9', floor='#FFF1DC', stripe='#FFC7D5', table='#7BD3C6'):
    """Bright candy-coloured wall with stripes and a round table; table top z=0.5 at the origin."""
    K.box((0, 1.7, 2), (10, 0.1, 6), m=soft(wall, 0.85, name='pw')); K.box((0, 0, -0.05), (10, 8, 0.1), m=soft(floor, 0.5, coat=0.2, name='pfl'))
    for i in range(-8, 9):
        K.box((i * 0.5, 1.64, 2), (0.22, 0.02, 6), m=soft(stripe, 0.85, name='ps'))
    K.box((0, 1.62, 0.12), (10, 0.05, 0.24), m=soft('#FFFFFF', 0.5, name='skirt'))
    t = soft(table, 0.35, coat=0.5, name='tbl'); K.cyl((0, 0, 0.47), 1.15, 0.07, m=t, verts=72); K.cyl((0, 0, 0.22), 0.14, 0.5, m=soft('#FFFFFF', 0.4, name='leg'), verts=32)
    K.box((0.75, 1.60, 1.55), (0.62, 0.05, 0.62), m=soft('#FFFFFF', 0.4, name='pf'), bevel=0.02); K.box((0.75, 1.57, 1.55), (0.50, 0.03, 0.50), m=soft('#8EC5FF', 0.6, name='pfi')); K.sphere((0.75, 1.55, 1.48), 0.13, m=soft('#FFD23F', 0.5, name='pfs'), seg=20).scale = (1, 0.12, 1)
    area((1.6, -2.1, 2.5), (0, 0, 0.8), 80, (1.0, 0.92, 0.82), 1.2); area((-1.9, -1.7, 1.8), (0, 0, 0.8), 30, (0.75, 0.82, 1.0), 1.7); area((-0.4, 1.1, 2.8), (0, 0, 0.9), 45, (1.0, 0.95, 0.95), 0.8)


def piggy(col='#FF7FA8', dark='#E85A88'):
    e = K.empty((0, 0, 0)); m = soft(col, 0.25, coat=1, name='pig'); d = soft(dark, 0.3, coat=0.8, name='pigd'); k = soft('#2A1420', 0.2, name='pigk')
    puff((0, 0, 0.23), (0.46, 0.52, 0.38), m, e); puff((0, -0.27, 0.22), (0.17, 0.09, 0.13), d, e, lv=2)
    for sx in (-1, 1):
        K.sphere((sx * 0.035, -0.318, 0.22), 0.016, m=k, parent=e, seg=12); K.sphere((sx * 0.12, -0.225, 0.315), 0.024, m=k, parent=e, seg=16)
        o = K.cone((sx * 0.15, -0.12, 0.43), 0.06, 0.008, 0.11, m=d, parent=e, verts=20); o.rotation_euler = (0.2, sx * 0.3, 0)
        for y in (-0.14, 0.14):
            K.cyl((sx * 0.13, y, 0.04), 0.05, 0.09, m=d, parent=e, verts=24)
    K.box((0, 0.02, 0.415), (0.15, 0.025, 0.02), m=k, parent=e); return e


def pizza_slice():
    e = K.empty((0, 0, 0)); c = K.cyl((0, 0, 0), 0.25, 0.035, m=soft('#FFC83D', 0.4, coat=0.3, name='chz'), parent=e, verts=3); c.scale = (0.85, 1.15, 1)
    puff((0, -0.155, 0.01), (0.42, 0.075, 0.075), soft('#C97B35', 0.7, name='crust'), e, lv=2)
    for x, y in ((-0.07, -0.05), (0.08, -0.03), (0.0, 0.08)):
        K.cyl((x, y, 0.022), 0.042, 0.012, m=soft('#D93A2B', 0.45, name='pep'), parent=e, verts=24)
    return e


# ---------------- New Year's Eve party + night bedroom ----------------
def balloon(loc, r=0.2, col='#F4B41A', cord=0.7):
    m = soft(col, 0.12, coat=1, name='bal' + col); o = K.sphere(loc, r, m=m, seg=32); o.scale = (0.92, 0.92, 1.1); x, y, z = loc
    K.cone((x, y, z - r * 1.12), 0.028, 0.004, 0.05, m=m, verts=12); K.cyl((x, y, z - r * 1.12 - cord / 2), 0.004, cord, m=soft('#F7F1DF', 0.6, name='cord'), verts=6)


def nye_room(x0=0.0, wall='#3A1E6E', panel='#4B2A8C'):
    """Purple and gold party room; characters stand at z=0 around x0."""
    r = random.Random(5); gold = soft('#F4B41A', 0.22, coat=0.8, name='gold'); gold.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = 0.5
    K.box((x0, 0, -0.05), (5.6, 10, 0.1), m=wood('#4A2A5C', '#7A4A8C', 2.0, 'floorn')); K.box((x0, 2.0, 2), (5.6, 0.1, 5), m=soft(wall, 0.85, bump=0.08, bscale=200, name='walln'))
    for i in range(-4, 5):
        K.box((x0 + i * 0.62, 1.93, 0.5), (0.52, 0.04, 0.85), m=soft(panel, 0.6, name='paneln'), bevel=0.015)
    K.box((x0, 1.92, 1.0), (5.6, 0.08, 0.06), m=gold, bevel=0.012)
    for i in range(30):                                          # gold foil curtain
        K.box((x0 - 0.72 + i * 0.05, 1.86 + 0.02 * (i % 3), 1.75), (0.034, 0.008, 1.5), m=soft(('#F4B41A', '#FFD86B', '#D9921A')[i % 3], 0.2, coat=1, name=f'foil{i % 3}'), rot=(0, 0, r.uniform(-.7, .7)))
    for x, y, z, s, c in ((-1.15, 1.2, 1.55, .23, '#F4B41A'), (-0.86, 1.45, 1.95, .21, '#FF4FA3'), (-1.35, 1.5, 2.05, .20, '#F7F1DF'), (1.12, 1.2, 1.60, .23, '#FF4FA3'), (0.88, 1.45, 2.0, .20, '#F4B41A'), (1.36, 1.5, 2.05, .21, '#22C3D6')):
        balloon((x0 + x, y, z), s, c)
    cols = ['#FF4D4D', '#FFC93C', '#4CD964', '#4DA3FF', '#FF6AD5']
    for i in range(18):
        K.sphere((x0 - 2.3 + i * 0.27, 1.85, 2.62 - 0.18 * math.sin((i % 8) / 8 * math.pi)), 0.038, m=K.mat(cols[i % 5], 0.3, emit=9.0, name=f'sl{i % 5}'), seg=10)
    for _ in range(90):                                          # confetti already on the floor
        o = K.box((x0 + r.uniform(-1.6, 1.6), r.uniform(-1.6, 1.5), 0.006), (0.05, 0.075, 0.004), m=soft(cols[r.randrange(5)], 0.5, name='cf' + str(r.randrange(5)))); o.rotation_euler = (0, 0, r.uniform(0, 3))
    area((x0 + 1.6, -2.2, 2.3), (x0, 0, 0.6), 82, (1.0, 0.84, 0.64), 1.2); area((x0 - 1.9, -1.6, 1.6), (x0, 0, 0.6), 34, (0.8, 0.5, 1.0), 1.6)
    area((x0 - 0.5, 1.0, 2.7), (x0, 0, 0.7), 60, (1.0, 0.75, 0.9), 0.7); area((x0, 0.6, 2.9), (x0, 1.9, 1.3), 24, (1.0, 0.85, 0.6), 1.2)


class Confetti:
    """Endless gentle confetti: falls from top to floor inside the render box, scaling in and out."""

    def __init__(self, x0, n=36, top=1.75, seed=3, y=(-0.9, 0.9)):
        r = random.Random(seed); self.top = top; cols = ('#FF4D4D', '#FFC93C', '#5CE07B', '#5AB0FF', '#FF6AD5'); self.p = []
        for i in range(n):
            o = K.box((0, 0, 0), (0.042, 0.062, 0.004), m=soft(cols[i % 5], 0.5, name='cff' + cols[i % 5]))
            self.p.append((o, x0 + r.uniform(-1.2, 1.2), r.uniform(*y), r.random(), r.uniform(0.35, 0.6), r.uniform(-5, 5), r.uniform(-5, 5)))

    def pose(self, t, on=True):
        for o, x, y, ph, sp, a, b in self.p:
            K.show(o, on)
            if on:
                u = (ph + t * sp / self.top) % 1; s = min(1, u / 0.06, (1 - u) / 0.04); o.location = (x + 0.05 * math.sin(t * 3 + ph * 9), y, self.top * (1 - u)); o.rotation_euler = (a * t, b * t, ph * 6); o.scale = (s, s, s)


def blower(ch, sx=1, col='#22C3D6', col2='#FFE066'):
    """Party blower in a guest's mouth; returns the empty to scale on its x axis (0.15 rolled .. 1 blown out)."""
    e = K.empty((0.02 * sx, -0.33, 0.20), ch.root); e.rotation_euler = (0, 0, 0); g = K.empty((0, 0, 0), e)
    for i in range(7):
        K.box((sx * (0.035 + i * 0.05), 0, 0), (0.05, 0.022, 0.066), m=soft(col if i % 2 else col2, 0.4, coat=0.4, name='bl' + (col if i % 2 else col2)), parent=g)
    K.sphere((sx * 0.38, 0, 0.0), 0.04, m=soft(col, 0.4, coat=0.4, name='bl' + col), parent=g, seg=16)
    return g


def digits(name, txt, col=(1, .28, .2)):
    return K.imgmat(word_png('dg_' + name, [txt], w=640, h=260, ink=col), alpha=True, em=4.0)


class NightBedroom:
    """Bed facing the camera at x0 (pillow back, blanket front), nightstand clock on the left, window behind. flash(t) sets firework light."""

    def __init__(self, x0=6.0, wall='#1F3B73', times=('9:07', '12:00')):
        self.x0 = x0; r = random.Random(9)
        K.box((x0, 0, -0.05), (5.6, 10, 0.1), m=wood('#5A331C', '#8A5430', 2.0, 'floorb')); K.box((x0, 1.7, 2), (5.6, 0.1, 5), m=soft(wall, 0.85, bump=0.08, bscale=200, name='wallb'))
        w = wood('#7A4526', '#B87342', 2.5, 'bedw'); puff((x0, 0.86, 0.62), (1.16, 0.12, 1.05), w, crease=0.6); sh = soft('#F4EFFA', 0.9, bump=0.3, bscale=60, sheen=0.4, name='sheet')
        puff((x0, 0.05, 0.24), (1.02, 1.6, 0.40), sh, crease=0.5); puff((x0, 0.52, 0.66), (0.86, 0.34, 0.52), soft('#FFFFFF', 0.9, bump=0.3, bscale=60, sheen=0.5, name='pil'), rot=(-0.25, 0, 0))
        q = soft('#2EC4B6', 0.9, bump=0.5, bscale=40, sheen=0.7, name='quilt'); self.blanket = puff((x0, -0.40, 0.42), (1.08, 0.98, 0.34), q, lv=3); puff((x0, 0.04, 0.55), (1.04, 0.20, 0.13), soft('#BFF3EC', 0.9, bump=0.4, bscale=40, sheen=0.6, name='quilt2'))
        for i in range(9):
            K.sphere((x0 + (i % 3 - 1) * 0.32, -0.90, 0.32 + (i // 3) * 0.09), 0.026, m=soft('#FFE066', 0.7, name='dot'), seg=12).scale = (1, 0.5, 1)
        nx = x0 - 0.78; K.box((nx, 0.25, 0.30), (0.42, 0.42, 0.60), m=w, bevel=0.03); K.box((nx, 0.03, 0.40), (0.34, 0.02, 0.20), m=wood('#8A5430', '#C98650', 2.5, 'bedw2'), bevel=0.01); K.sphere((nx, 0.01, 0.40), 0.022, m=soft('#F4B41A', 0.3, name='knob'), seg=12)
        puff((nx + .02, 0.12, 0.70), (0.38, 0.14, 0.19), soft('#1B1F3B', 0.3, coat=0.7, name='clk'), crease=0.5); self.dg = []
        for i, t in enumerate(times):
            self.dg.append(K.plane((nx + .02, 0.045, 0.70), 0.32, 0.13, digits(str(i), t)))
        self.win = (x0 + 0.30, 1.62, 1.72); a, b, c = self.win; self.sky = K.mat('#22357F', 0.4, emit=0.9, name='skyn'); K.box((a, b, c), (1.15, 0.03, 0.95), m=self.sky); fr = soft('#F3EADB', 0.5, name='frame')
        for i in (-1, 0, 1):
            K.box((a + i * 0.57, b - 0.04, c), (0.05, 0.06, 1.0), m=fr)
        for i in (-1, 1):
            K.box((a, b - 0.05, c + i * 0.47), (1.2, 0.07, 0.05), m=fr)
        self.fw = []
        for k, (dx, dz, col) in enumerate(((-0.28, 0.10, '#FFC93C'), (0.28, -0.06, '#FF4FA3'), (0.02, 0.18, '#5CE07B'))):
            m = K.mat(col, 0.3, emit=9.0, name=f'slf{k}')
            self.fw.append([(K.sphere((0, 0, 0), 0.021, m=m, seg=8), a + dx, b - 0.03, c + dz, math.cos(j / 14 * 6.283) * (0.34 if j % 2 else 0.20), math.sin(j / 14 * 6.283) * (0.34 if j % 2 else 0.20)) for j in range(14)])
        K.cyl((x0 + 0.98, 0.9, 0.7), 0.025, 1.4, m=soft('#C99A3B', 0.3, name='brass')); self.shade = K.mat('#FFC27A', 0.7, emit=3.5, name='shadeb'); K.cone((x0 + 0.98, 0.9, 1.45), 0.26, 0.16, 0.34, m=self.shade, verts=40)
        area((x0 + 1.5, -2.0, 2.2), (x0, 0, 0.8), 50, (1.0, 0.80, 0.58), 1.1); area((x0 - 1.8, -1.5, 1.6), (x0, 0, 0.7), 24, (0.45, 0.60, 1.0), 1.6); area((x0 - 0.4, 1.2, 2.5), (x0, 0, 0.9), 42, (0.6, 0.75, 1.0), 0.7)
        self.fl = K.point((x0 + 0.3, -0.9, 2.4), 0.0, (1, .8, .4)); self.fl.data.shadow_soft_size = 0.4

    def pose(self, t, twelve=1e9, booms=()):
        """twelve: second the clock flips; booms: seconds of firework bursts."""
        for i, o in enumerate(self.dg):
            K.show(o, (t >= twelve) == bool(i))
        e = 0.0; col = (1, .8, .4)
        for k, tb in enumerate(booms):
            u = t - tb
            if 0 <= u < 0.6:
                q = 90 * (1 - u / 0.6) ** 2
                if q > e:
                    e = q; col = ((1, .78, .3), (1, .4, .75), (.45, 1, .55))[k % 3]
        self.fl.data.energy = e; self.fl.data.color = col
        for k, sp in enumerate(self.fw):
            u = max([t - tb for j, tb in enumerate(booms) if j % 3 == k and t >= tb] or [-1])
            for o, x, y, z, dx, dz in sp:
                on = 0 <= u < 0.75; K.show(o, on)
                if on:
                    g = 1 - (1 - min(1, u / 0.4)) ** 3; s = 1.3 * (1 - max(0, u - 0.35) / 0.42); o.location = (x + dx * g, y, z + dz * g - 0.12 * u * u); o.scale = (s, s, s)


# ---------------- elevator ----------------
class Elevator:
    """Small lift seen from the front; characters stand at z=0, doors in the back wall (y=0.95). pose(open 0..1, alarm 0..1)."""

    def __init__(self, x0=0.0):
        steel = soft('#AEB9CC', 0.28, coat=0.5, name='steel'); steel.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = 0.55
        steel2 = soft('#8E9BB3', 0.30, coat=0.5, name='steel2'); steel2.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = 0.55
        w = wood('#8A4B2A', '#C27B45', 2.2, 'liftw'); gold = soft('#F4B41A', 0.25, coat=0.8, name='gold2'); self.x0 = x0
        K.box((x0, -0.6, -0.05), (2.7, 3.2, 0.1), m=soft('#3B4A78', 0.95, bump=0.5, bscale=120, sheen=0.5, name='carpet')); K.box((x0, -0.6, 0.002), (2.0, 2.4, 0.006), m=soft('#5566A0', 0.95, bump=0.5, bscale=120, sheen=0.5, name='carpet2'))
        for sx in (-1, 1):                                       # back wall around the doors, side walls
            K.box((x0 + sx * 0.97, 1.0, 1.3), (0.72, 0.1, 2.7), m=w, bevel=0.01); K.box((x0 + sx * 0.60, 0.93, 0.93), (0.05, 0.06, 1.86), m=gold, bevel=0.01); K.box((x0 + sx * 1.33, -0.4, 1.3), (0.08, 2.9, 2.7), m=w)
            K.cyl((x0 + sx * 1.22, -0.2, 0.85), 0.028, 2.1, m=gold, rot=(math.pi / 2, 0, 0))
        K.box((x0, 1.0, 2.25), (1.25, 0.1, 0.80), m=w); K.box((x0, 0.93, 1.88), (1.25, 0.06, 0.05), m=gold, bevel=0.01)
        K.box((x0, -0.3, 2.68), (2.8, 2.8, 0.06), m=soft('#E9ECF5', 0.7, name='ceil')); K.box((x0, 0.1, 2.63), (1.5, 1.0, 0.03), m=K.mat('#FFF3DA', 0.5, emit=2.0, name='skyn2'))
        K.box((x0 + 0.93, 0.93, 1.05), (0.26, 0.03, 0.62), m=steel, bevel=0.02)
        for i in range(8):
            c = K.cyl((x0 + 0.875 + 0.11 * (i % 2), 0.905, 0.84 + 0.14 * (i // 2)), 0.036, 0.025, m=K.mat('#FFC93C' if i in (1, 6) else '#F4F6FB', 0.4, emit=5.0 if i in (1, 6) else 0.25, name='slb' + str(i in (1, 6))), rot=(math.pi / 2, 0, 0))
        self.d = [K.empty((x0, 0, 0)), K.empty((x0, 0, 0))]
        for e, sx in zip(self.d, (-1, 1)):
            K.box((sx * 0.293, 1.0, 0.93), (0.575, 0.05, 1.85), m=steel, parent=e, bevel=0.01); K.box((sx * 0.30, 0.970, 0.93), (0.36, 0.012, 1.45), m=steel2, parent=e, bevel=0.01)
        K.box((x0, 2.6, 1.0), (4.0, 0.1, 4.0), m=K.mat('#FFD9A0', 0.8, emit=0.9, name='skyn3')); K.box((x0, 1.8, -0.05), (3.0, 1.6, 0.1), m=soft('#E8D8BE', 0.5, name='hall'))
        area((x0 + 1.0, -2.3, 2.2), (x0, 0, 0.6), 70, (1.0, 0.86, 0.68), 1.1); area((x0 - 1.0, -2.1, 1.6), (x0, 0, 0.6), 26, (0.6, 0.72, 1.0), 1.5); area((x0, 0.55, 2.5), (x0, 0, 0.6), 38, (1.0, 0.95, 0.85), 0.9)
        self.main = [o for o in bpy.data.objects if o.type == 'LIGHT'][-3:]; self.e0 = [o.data.energy for o in self.main]
        self.red = K.point((x0, -0.5, 2.3), 0.0, (1.0, 0.16, 0.10)); self.red.data.shadow_soft_size = 0.3

    def pose(self, op=0.0, alarm=0.0, dim=1.0):
        for e, sx in zip(self.d, (-1, 1)):
            e.location = (self.x0 + sx * 0.56 * op, 0.035 * min(1, op * 8), 0)
        for o, q in zip(self.main, self.e0):
            o.data.energy = q * dim
        self.red.data.energy = 320 * alarm


class Cable:
    """Soft headphone cable with a jack: pose(start, end, sag)."""

    def __init__(self, col='#1B1F3B'):
        cu = bpy.data.curves.new('cable', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.010; cu.bevel_resolution = 3; s = cu.splines.new('BEZIER'); s.bezier_points.add(1); self.s = s
        self.o = bpy.data.objects.new('cable', cu); bpy.context.collection.objects.link(self.o); m = soft(col, 0.4, coat=0.5, name='cab'); cu.materials.append(m)
        self.j = K.empty((0, 0, 0)); K.cyl((0, 0, 0.035), 0.024, 0.09, m=m, parent=self.j, verts=20); g = soft('#F4B41A', 0.15, coat=1, name='jack'); K.cyl((0, 0, 0.115), 0.013, 0.08, m=g, parent=self.j, verts=20); K.sphere((0, 0, 0.158), 0.014, m=g, parent=self.j, seg=14)

    def pose(self, a, b, sag=0.35, tilt=0.0, on=True, end=None, size=1.0):
        K.show(self.j, on); self.o.hide_render = not on
        p, q = self.s.bezier_points; p.co = a; q.co = b; p.handle_left = a; q.handle_right = b
        p.handle_right = (a[0] - 0.05, a[1] - 0.24, a[2] - sag); q.handle_left = (b[0], b[1] - 0.10, b[2] + (-sag if end is None else end)); self.j.location = b; self.j.scale = (size, size, size); self.j.rotation_euler = (0, tilt, 0)


def coffee(parent, loc):
    e = K.empty(loc, parent); K.cone((0, 0, 0), 0.042, 0.056, 0.15, m=soft('#F7F3EA', 0.6, name='cup'), parent=e, verts=32); K.cone((0, 0, -0.005), 0.050, 0.054, 0.06, m=soft('#B5713C', 0.8, name='sleeve'), parent=e, verts=32); K.cyl((0, 0, 0.085), 0.060, 0.025, m=soft('#2B2B38', 0.4, name='cuplid'), parent=e, verts=32); return e


def carton(parent, loc, s=(0.5, 0.34, 0.34)):
    e = K.empty(loc, parent); K.box((0, 0, 0), s, m=soft('#C98F55', 0.85, bump=0.15, bscale=90, name='ctn'), parent=e, bevel=0.012); K.box((0, 0, 0), (0.075, s[1] + 0.006, s[2] + 0.006), m=soft('#EBD9B4', 0.5, name='tape'), parent=e); return e
