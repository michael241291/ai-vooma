"""Pip v2: sculpted character (real 3D eyes, lids, brows, soft body) + cinematic cosy-night living room."""
import math
import os
import random

import bpy
import cairo

import pip_kit as K

TEX2 = '/home/claude/pip_tex2'


def setup(res=50, samples=24):
    sc = K.setup(res=res, samples=samples)
    vs = sc.view_settings
    vs.view_transform = 'AgX'; vs.look = 'AgX - Medium High Contrast'; vs.exposure = 0.35
    try:
        vs.view_transform = 'Khronos PBR Neutral'; vs.look = 'None'; vs.exposure = 0.0
    except TypeError:
        pass
    sc.cycles.max_bounces = 5; sc.cycles.diffuse_bounces = 3; sc.cycles.glossy_bounces = 2
    bg = sc.world.node_tree.nodes['Background']
    bg.inputs['Color'].default_value = K.hexcol('#26346B'); bg.inputs['Strength'].default_value = 0.25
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
            h1 = K.sphere((-0.024, -0.086, 0.028), 0.014, parent=g, m=hl); K.sphere((0.02, -0.086, -0.022), 0.007, parent=g, m=hl)
            lid = K.empty((0, 0, 0), e); bpy.ops.mesh.primitive_uv_sphere_add(radius=0.122, segments=40, ring_count=24); lo = bpy.context.object
            import bmesh
            bm = bmesh.new(); bm.from_mesh(lo.data)
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_inner=True)
            bm.to_mesh(lo.data); bm.free()
            for p in lo.data.polygons:
                p.use_smooth = True
            so = lo.modifiers.new('t', 'SOLIDIFY'); so.thickness = 0.008
            lo.scale = (1.0, 0.68, 1.12); lo.data.materials.append(lidm); lo.parent = lid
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
            e['brow'].location = (0, -0.075, 0.155 + 0.05 * brow[0]); e['brow'].rotation_euler = (0, e['sx'] * brow[1], 0)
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


def cosy_room(seed=4):
    """Night living room. Couch seat top z=0.5 centred on x=0,y=0; camera on -Y."""
    rnd = random.Random(seed)
    K.box((0, 0, -0.05), (10, 10, 0.1), m=wood('#5A331C', '#8A5430', 2.0, 'floor'))
    K.box((0, 1.6, 2), (10, 0.1, 5), m=soft('#17636B', 0.85, bump=0.08, bscale=200, name='wall'))
    for i in range(-6, 7):                                                         # panelled wainscot
        K.box((i * 0.62, 1.53, 0.55), (0.52, 0.04, 0.95), m=soft('#1F7A80', 0.6, name='panel'), bevel=0.015)
    K.box((0, 1.52, 1.1), (10, 0.08, 0.06), m=soft('#2B8F93', 0.5, name='rail'), bevel=0.012)
    rug = soft('#F2E3C6', 0.95, bump=0.5, bscale=120, sheen=0.5, name='rug'); K.cyl((0, -0.9, 0.01), 1.6, 0.03, m=rug, verts=64)
    couch = soft('#C2406B', 0.85, bump=0.25, bscale=170, sheen=0.6, name='couch'); couch2 = soft('#D14E79', 0.85, bump=0.25, bscale=170, sheen=0.6, name='couch2')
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
        K.box((-0.95, 1.465, z), (0.96, 0.05, 0.05), m=fr)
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
