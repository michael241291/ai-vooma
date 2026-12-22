"""Reusable Blender kit for Pip episodes (blocky 3D world, cartoon face decals, no dialogue).

An episode script builds its set with the helpers here, then calls run(update, ...): update(t) sets every
animated property directly for time t (stateless), and run renders each frame with write_still, so renders are
resumable and need no keyframes.
"""
import math
import os
import sys

import bpy
import cairo
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blocky_face import face_png  # noqa: E402

FPS = 25
TEX = '/home/claude/pip_tex'
EXPR = ('neutral', 'smug', 'panic', 'shock', 'happy', 'sleepy', 'angry')
SKIN = (0.95, 0.76, 0.49)


def textures():
    os.makedirs(TEX, exist_ok=True)
    for e in EXPR:
        if not os.path.exists(f'{TEX}/pip_{e}.png'):
            face_png(f'{TEX}/pip_{e}.png', e)
        if not os.path.exists(f'{TEX}/hum_{e}.png'):
            face_png(f'{TEX}/hum_{e}.png', e, lid_col=SKIN)


def hexcol(h):
    h = h.lstrip('#'); v = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return (*[x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in v], 1)


def setup(res=50, samples=10):
    textures()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.resolution_percentage = int(os.environ.get('RES', res))
    cy = sc.cycles; cy.samples = samples; cy.use_adaptive_sampling = True; cy.use_denoising = True
    cy.denoising_prefilter = 'FAST'; cy.max_bounces = 3; cy.diffuse_bounces = 2; cy.glossy_bounces = 1
    cy.transparent_max_bounces = 4; cy.transmission_bounces = 1
    sc.render.use_persistent_data = True
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs['Color'].default_value = hexcol('#DDEEFF')
    w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.6
    return sc


MC = {}


def mat(col, rough=0.55, emit=0.0, name=None, alpha=1.0):
    key = (col, rough, emit, name, alpha)
    if name is None and key in MC:
        return MC[key]
    m = bpy.data.materials.new(name or col); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexcol(col); b.inputs['Roughness'].default_value = rough
    b.inputs['Emission Color'].default_value = hexcol(col); b.inputs['Emission Strength'].default_value = emit
    if alpha < 1:
        b.inputs['Alpha'].default_value = alpha
        if 'Transmission Weight' in b.inputs:
            b.inputs['Transmission Weight'].default_value = 0.6
    MC[key] = m; return m


def emit(m, v):
    m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = v


def imgmat(path, alpha=False, em=0.0):
    m = bpy.data.materials.new(os.path.basename(path)); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(path)
    nt.links.new(t.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.6
    nt.links.new(t.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = em
    if alpha:
        nt.links.new(t.outputs['Alpha'], b.inputs['Alpha'])
    return m


def _finish(o, m, col, parent, smooth=False):
    o.data.materials.append(m or mat(col))
    if smooth:
        for p in o.data.polygons:
            p.use_smooth = True
    if parent:
        o.parent = parent
    return o


def box(loc, size, col='#FFFFFF', parent=None, bevel=0.0, rot=(0, 0, 0), m=None):
    bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0)); o = bpy.context.object
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.location = loc; o.rotation_euler = rot
    if bevel:
        md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 3
    return _finish(o, m, col, parent, smooth=bool(bevel))


def plane(loc, w, h, m, rot=(math.pi / 2, 0, 0), parent=None):
    bpy.ops.mesh.primitive_plane_add(location=(0, 0, 0)); o = bpy.context.object
    o.scale = (w / 2, h / 2, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.location = loc; o.rotation_euler = rot
    return _finish(o, m, None, parent)


def sphere(loc, r, col='#FFFFFF', parent=None, m=None, scale=(1, 1, 1), seg=16):
    bpy.ops.mesh.primitive_uv_sphere_add(location=(0, 0, 0), radius=r, segments=seg, ring_count=max(6, seg // 2)); o = bpy.context.object
    o.scale = scale; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.location = loc
    return _finish(o, m, col, parent, smooth=True)


def cyl(loc, r, depth, col='#FFFFFF', parent=None, m=None, rot=(0, 0, 0), verts=24):
    bpy.ops.mesh.primitive_cylinder_add(location=(0, 0, 0), radius=r, depth=depth, vertices=verts); o = bpy.context.object
    o.location = loc; o.rotation_euler = rot
    return _finish(o, m, col, parent, smooth=True)


def cone(loc, r1, r2, depth, col='#FFFFFF', parent=None, m=None, rot=(0, 0, 0), verts=24):
    bpy.ops.mesh.primitive_cone_add(location=(0, 0, 0), radius1=r1, radius2=r2, depth=depth, vertices=verts); o = bpy.context.object
    o.location = loc; o.rotation_euler = rot
    return _finish(o, m, col, parent, smooth=True)


def text3d(body, loc, size, col='#FFFFFF', parent=None, rot=(math.pi / 2, 0, 0), m=None, extrude=0.01, align='CENTER'):
    bpy.ops.object.text_add(location=loc, rotation=rot); o = bpy.context.object
    o.data.body = body; o.data.size = size; o.data.extrude = extrude; o.data.align_x = align; o.data.align_y = 'CENTER'
    o.data.materials.append(m or mat(col))
    if parent:
        o.parent = parent
    return o


def empty(loc=(0, 0, 0), parent=None):
    bpy.ops.object.empty_add(location=loc); o = bpy.context.object
    if parent:
        o.parent = parent
    return o


def show(o, on):
    o.hide_render = not on
    for c in o.children_recursive:
        c.hide_render = not on


# ---------------- characters ----------------
class Pip:
    """Rounded orange block, face decals, stubby arms on pivots, a leaf on top. Height 0.5, feet at root."""

    def __init__(self, loc=(0, 0, 0), body='#FF8C1A', feet='#E0700A', leaf=True, tuft=None, name='pip'):
        self.root = empty(loc)
        self.body_m = mat(body, 0.5, name=name + 'body')
        box((0, 0, 0.27), (0.5, 0.42, 0.46), parent=self.root, bevel=0.12, m=self.body_m)
        self.faces = {e: plane((0, -0.212, 0.3), 0.4, 0.4, imgmat(f'{TEX}/pip_{e}.png', alpha=True), parent=self.root) for e in EXPR}
        self.glow = plane((0, -0.2135, 0.3), 0.4, 0.4, imgmat(f'{TEX}/pip_shock.png', alpha=True, em=4.0), parent=self.root)
        self.arms = []
        for sx in (-1, 1):
            p = empty((sx * 0.25, 0, 0.36), self.root)
            box((sx * 0.04, 0, -0.08), (0.09, 0.09, 0.2), parent=p, bevel=0.03, m=self.body_m)
            self.arms.append(p)
        for sx in (-1, 1):
            box((sx * 0.11, 0, 0.03), (0.11, 0.12, 0.08), feet, self.root, bevel=0.03)
        self.leaf = empty((0, 0, 0.5), self.root)
        if leaf:
            box((0, 0, 0.05), (0.025, 0.025, 0.1), '#3A7D2C', self.leaf)
            box((0.06, 0, 0.1), (0.14, 0.03, 0.07), '#6BCB3A', self.leaf, bevel=0.012, rot=(0, -0.5, 0))
        if tuft:                                      # spiky hair tuft for other block characters
            for k, (dx, h) in enumerate(((-0.08, 0.12), (0.0, 0.17), (0.08, 0.12))):
                box((dx, 0, h / 2), (0.05, 0.05, h), tuft, self.leaf, bevel=0.015, rot=(0, dx * 3, 0))
        self.extra = {}

    def pose(self, t, loc, rz=0.0, face='neutral', rx=0.0, ry=0.0, squash=0.0, scale=1.0, arms=(0.25, 0.25), leaf=None,
             dark=False, glow=0.0):
        show(self.root, True)
        self.root.location = loc; self.root.rotation_euler = (rx, ry, rz)
        s = scale
        self.root.scale = (s * (1 + 0.15 * squash), s * (1 + 0.15 * squash), s * (1 - 0.18 * squash))
        for e, o in self.faces.items():
            show(o, e == face and not dark)
        show(self.glow, dark)
        self.arms[0].rotation_euler = (0, arms[0], 0); self.arms[1].rotation_euler = (0, -arms[1], 0)
        self.leaf.rotation_euler = (0, 0.25 * math.sin(t * 5) if leaf is None else leaf, 0)
        emit(self.body_m, glow)


class Human:
    """Blocky roommate (about 1.7 tall): skin head with a face decal, block hair, hoodie, jeans, pivoting limbs."""

    def __init__(self, loc=(0, 0, 0), shirt='#5DADE2', hair='#3B2A20', pants='#2F5DA8'):
        self.root = empty(loc)
        sk = mat('#F1C27D', 0.5)
        self.legs = []
        for sx in (-1, 1):
            p = empty((sx * 0.12, 0, 0.78), self.root); box((0, 0, -0.39), (0.22, 0.24, 0.78), pants, p); self.legs.append(p)
        box((0, 0, 1.12), (0.56, 0.32, 0.7), shirt, self.root, bevel=0.03)
        self.arms = []
        for sx in (-1, 1):
            p = empty((sx * 0.4, 0, 1.42), self.root)
            box((0, 0, -0.3), (0.2, 0.22, 0.62), shirt, p, bevel=0.02); box((0, 0, -0.66), (0.18, 0.2, 0.12), '', p, m=sk)
            self.arms.append(p)
        self.head = empty((0, 0, 1.47), self.root)
        box((0, 0, 0.24), (0.48, 0.48, 0.48), '', self.head, bevel=0.04, m=sk)
        box((0, 0.02, 0.5), (0.52, 0.52, 0.12), hair, self.head, bevel=0.02)
        self.faces = {e: plane((0, -0.243, 0.22), 0.44, 0.44, imgmat(f'{TEX}/hum_{e}.png', alpha=True), parent=self.head) for e in EXPR}

    def pose(self, loc, rz=0.0, face='neutral', arms=(0, 0), legs=(0, 0), head=(0, 0, 0), lean=0.0):
        self.root.location = loc; self.root.rotation_euler = (lean, 0, rz)
        for e, o in self.faces.items():
            show(o, e == face)
        self.arms[0].rotation_euler = (arms[0], 0, 0); self.arms[1].rotation_euler = (arms[1], 0, 0)
        self.legs[0].rotation_euler = (legs[0], 0, 0); self.legs[1].rotation_euler = (legs[1], 0, 0)
        self.head.rotation_euler = head


# ---------------- sets ----------------
class Lights:
    def __init__(self, sun=5.0, area=420):
        bpy.ops.object.light_add(type='SUN', location=(0, 0, 5)); self.sun = bpy.context.object
        self.sun.data.energy = sun; self.sun.rotation_euler = (math.radians(55), 0, math.radians(200))
        bpy.ops.object.light_add(type='AREA', location=(0.8, -2.2, 2.2)); self.area = bpy.context.object
        self.area.data.energy = area; self.area.data.size = 3; self.area.rotation_euler = (math.radians(60), 0, 0)
        self.base = (sun, area); self.world = bpy.context.scene.world.node_tree.nodes['Background']
        self.extra_emit = []

    def level(self, k):
        self.sun.data.energy = self.base[0] * k; self.area.data.energy = self.base[1] * k
        self.world.inputs['Strength'].default_value = 0.6 * k + 0.01
        for m, v in self.extra_emit:
            emit(m, v * k)


def point(loc, energy, color=(1, 1, 1)):
    bpy.ops.object.light_add(type='POINT', location=loc); o = bpy.context.object
    o.data.energy = energy; o.data.color = color; o.data.shadow_soft_size = 0.15; return o


DESK_Z = 0.79


def bedroom():
    """Desk at x 0..2 (top z 0.79), bed on the left, window on the back wall."""
    box((0, 0, -0.05), (12, 12, 0.1), '#C98E5A')
    box((0, 4, 2.5), (12, 0.2, 5), '#8FD3F5'); box((-4, 0, 2.5), (0.2, 12, 5), '#FFC98B')
    win = mat('#9AD8FF', 0.2, emit=1.5, name='bedwin')
    box((1.6, 3.89, 2.6), (2.2, 0.05, 1.6), m=win)
    for x in (0.5, 2.7):
        box((x, 3.86, 2.6), (0.12, 0.1, 1.8), '#FFFFFF')
    box((1.6, 3.86, 2.6), (2.3, 0.1, 0.12), '#FFFFFF')
    box((-2.0, 3.85, 2.9), (1.0, 0.05, 1.3), '#FF6B6B'); box((-2.0, 3.82, 2.9), (0.8, 0.05, 1.1), '#FFE066')
    box((-0.6, -0.3, 0.005), (2.6, 1.8, 0.01), '#F25F8C')
    box((-2.2, 1.9, 0.35), (2.2, 3.4, 0.7), '#8D5A3B'); box((-2.2, 1.9, 0.78), (2.0, 3.2, 0.2), '#F2F2F2')
    box((1.0, 0.6, 0.75), (2.6, 1.3, 0.08), '#E9C46A', bevel=0.02)
    for x in (-0.2, 2.2):
        for y in (0.05, 1.15):
            box((x, y, 0.36), (0.1, 0.1, 0.72), '#B08B4F')
    box((2.0, 0.9, 0.84), (0.3, 0.3, 0.1), '#264653'); box((2.0, 0.9, 1.1), (0.06, 0.06, 0.5), '#264653')
    box((1.85, 0.9, 1.38), (0.45, 0.35, 0.22), '#F4A261', bevel=0.03)
    L = Lights(); L.extra_emit.append((win, 1.5))
    lamp = point((1.85, 0.9, 1.22), 25, (1, 0.8, 0.5))
    return L, lamp


def bed_props():
    """Blanket + pillow on the bed (separate so episodes can move them)."""
    blanket = box((-2.2, 1.4, 0.95), (2.05, 2.3, 0.22), '#5DADE2', bevel=0.06)
    pillow = box((-2.2, 3.1, 0.98), (1.0, 0.6, 0.25), '#FFFFFF', bevel=0.08)
    return blanket, pillow


def kitchen():
    """Counter along the back (top z 0.95, front edge y 0.7), fridge on the left, window above the counter."""
    box((0, 0, -0.05), (12, 12, 0.1), '#F3E9DC')
    for i in range(-6, 7):
        for j in range(-6, 7):
            if (i + j) % 2 == 0:
                box((i * 0.5, j * 0.5, 0.002), (0.5, 0.5, 0.004), '#E2D2BE')
    box((0, 2.2, 2.5), (12, 0.2, 5), '#B8E3D0'); box((-4, 0, 2.5), (0.2, 12, 5), '#FFE1A8')
    box((0.4, 1.3, 0.47), (4.4, 1.2, 0.9), '#FFFFFF', bevel=0.02)          # cabinets
    box((0.4, 1.3, 0.93), (4.5, 1.3, 0.06), '#5A6B7B', bevel=0.01)          # counter top (z 0.96)
    for x in (-1.2, -0.1, 1.0, 2.1):
        box((x, 0.69, 0.5), (0.04, 0.02, 0.25), '#9AA5B1')                  # handles
    win = mat('#9AD8FF', 0.2, emit=1.4, name='kitwin')
    box((0.6, 2.09, 1.9), (1.8, 0.05, 1.0), m=win); box((0.6, 2.07, 1.9), (1.9, 0.06, 0.08), '#FFFFFF'); box((0.6, 2.07, 1.9), (0.08, 0.06, 1.1), '#FFFFFF')
    box((-0.9, 1.9, 2.0), (1.0, 0.5, 0.06), '#C98E5A')                       # shelf
    L = Lights(); L.extra_emit.append((win, 1.4))
    return L


def fridge(loc=(-2.4, 1.2, 0)):
    x, y, z = loc
    box((x, y, 0.95), (1.0, 0.9, 1.9), '#E8EEF3', bevel=0.04)
    hinge = empty((x + 0.5, y - 0.46, 0.95))
    door = box((-0.5, -0.03, 0), (1.0, 0.06, 1.88), '#F4F8FB', hinge, bevel=0.03)
    box((-0.9, -0.08, 0.2), (0.05, 0.04, 0.5), '#9AA5B1', hinge)
    light = point((x, y - 0.1, 1.5), 0, (0.8, 0.9, 1))
    inner = box((x, y + 0.05, 0.95), (0.9, 0.75, 1.8), '#FFFFFF', m=mat('#DDF2FF', 0.4, emit=0.0, name='fridgein'))
    return hinge, light, inner


def whiteroom(col='#F6F1FF', wall='#E9DDFF'):
    box((0, 0, -0.05), (14, 14, 0.1), col); box((0, 3, 3), (14, 0.2, 6), wall)
    L = Lights(sun=4, area=520)
    return L


def livingroom():
    """Couch on the right, Christmas tree on the left, rug in the middle, gifts under the tree."""
    box((0, 0, -0.05), (12, 12, 0.1), '#B07A4F')
    box((0, 3, 2.5), (12, 0.2, 5), '#F7C6C7'); box((-4, 0, 2.5), (0.2, 12, 5), '#C9E4CA')
    box((0, 0.6, 0.006), (3.4, 2.4, 0.012), '#2E8B57')
    box((2.2, 2.2, 0.35), (2.4, 0.9, 0.5), '#6C5B7B', bevel=0.06); box((2.2, 2.6, 0.75), (2.4, 0.3, 0.7), '#6C5B7B', bevel=0.06)
    for sx in (-1, 1):
        box((2.2 + sx * 1.15, 2.2, 0.55), (0.25, 0.9, 0.5), '#5B4A6A', bevel=0.05)
    win = mat('#2B3A67', 0.2, emit=0.6, name='lrwin')
    box((0.2, 2.89, 2.4), (1.6, 0.05, 1.3), m=win)
    L = Lights(); L.extra_emit.append((win, 0.6))
    return L


class Tree:
    def __init__(self, loc=(-1.9, 1.6, 0), h=2.3, n_bulbs=18):
        x, y, z = loc
        cyl((x, y, 0.15), 0.1, 0.3, '#6B4226')
        for k, (r, zz) in enumerate(((0.95, 0.55), (0.75, 1.05), (0.55, 1.5), (0.35, 1.9))):
            cone((x, y, zz), r, 0.0, 0.8, '#1F7A3A', verts=10)
        self.star_m = mat('#FFD23F', 0.3, emit=2.0, name='star')
        self.star = cone((x, y, 2.35), 0.14, 0.0, 0.25, m=self.star_m, rot=(0, 0, 0), verts=5)
        self.bulbs = []
        cols = ['#FF3B30', '#FFD23F', '#34C759', '#2F7BFF', '#FF2D95']
        for i in range(n_bulbs):
            a = i * 2.4; zz = 0.35 + (i / n_bulbs) * 1.7; r = 0.95 - (zz - 0.2) * 0.42
            m = mat(cols[i % 5], 0.3, emit=3.0, name=f'bulb{i}')
            sphere((x + r * math.cos(a), y - abs(r * math.sin(a)) - 0.02, zz), 0.045, m=m)
            self.bulbs.append(m)
        self.loc = loc

    def lights(self, on, dead=()):
        for i, m in enumerate(self.bulbs):
            emit(m, 0.0 if (i in dead or not on) else 3.0)


def gift(loc, size, col, ribbon='#FFD23F', parent=None):
    g = empty(loc, parent)
    box((0, 0, size[2] / 2), size, col, g, bevel=0.01)
    box((0, 0, size[2] / 2), (size[0] + 0.01, 0.06, size[2] + 0.01), ribbon, g)
    box((0, 0, size[2] / 2), (0.06, size[1] + 0.01, size[2] + 0.01), ribbon, g)
    return g


# ---------------- camera / timing helpers ----------------
class Cam:
    def __init__(self, loc, look, lens=30, fstop=4.0):
        bpy.ops.object.camera_add(location=loc); self.c = bpy.context.object
        self.c.data.lens = lens; self.c.data.sensor_fit = 'VERTICAL'
        self.t = empty(look)
        k = self.c.constraints.new('TRACK_TO'); k.target = self.t; k.track_axis = 'TRACK_NEGATIVE_Z'; k.up_axis = 'UP_Y'
        self.c.data.dof.use_dof = True; self.c.data.dof.focus_object = self.t; self.c.data.dof.aperture_fstop = fstop

    def set(self, loc=None, look=None, lens=None):
        if loc is not None:
            self.c.location = loc
        if look is not None:
            self.t.location = look
        if lens is not None:
            self.c.data.lens = lens
        bpy.context.scene.camera = self.c


def ease(u):
    u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)


def lerp(a, b, u):
    if isinstance(a, (tuple, list, Vector)):
        return tuple(x + (y - x) * u for x, y in zip(a, b))
    return a + (b - a) * u


def path(t, keys):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            return lerp(v0, v1, ease((t - t0) / max(1e-6, t1 - t0)))
    return keys[-1][1]


def step(t, keys):
    """Piecewise-constant value: last key whose time <= t."""
    v = keys[0][1]
    for t0, val in keys:
        if t >= t0:
            v = val
    return v


def hop(t, t0, d=0.35, h=0.18):
    u = (t - t0) / d
    return h * math.sin(u * math.pi) if 0 <= u <= 1 else 0.0


def squash(t, times, d=0.3):
    s = 0.0
    for p in times:
        if 0 <= t - p < d:
            s = max(s, math.sin((t - p) / d * math.pi) * (1 - (t - p) / d))
    return s


def shake(t, t0, t1, amp=0.02, f=80):
    return amp * math.sin(t * f) if t0 <= t < t1 else 0.0


def screen_png(path, lines, fg=(1, 1, 1), bg=(0.06, 0.07, 0.12), w=512, h=256, size=150):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s)
    c.set_source_rgb(*bg); c.paint(); c.set_source_rgb(*fg); c.select_font_face('Luckiest Guy'); c.set_font_size(size)
    e = c.text_extents(lines); c.move_to(w / 2 - e.width / 2 - e.x_bearing, h / 2 + e.height / 2); c.show_text(lines)
    s.write_to_png(path)


def run(update, dur, out):
    sc = bpy.context.scene
    os.makedirs(os.path.join(out, 'frames'), exist_ok=True)
    n = int(round(dur * FPS))
    if '--preview' in sys.argv:
        frames = [int(x) for x in sys.argv[sys.argv.index('--preview') + 1].split(',')]
        for f in frames:
            update(f / FPS); sc.render.filepath = os.path.join(out, 'frames', f'prev_{f:04d}.png'); bpy.ops.render.render(write_still=True)
        return
    step = int(os.environ.get('STEP', 1))      # STEP=2: render on twos (explainers), post duplicates frames
    for f in range(0, n, step):
        dst = os.path.join(out, 'frames', f'{f:04d}.png')
        if os.path.exists(dst) and os.path.getsize(dst) > 0:
            continue
        update(f / FPS); sc.render.filepath = dst; bpy.ops.render.render(write_still=True)


class Meter:
    """Readable on-screen meter: label above a bar that fills left to right; green -> yellow -> red.
    Face it to camera with .root.rotation_euler; call set(level 0..1, blink=False)."""

    def __init__(self, loc, label, w=0.6, h=0.13, name='meter', invert=False):
        self.root = empty(loc); self.w = w; self.invert = invert
        box((0, 0.01, 0), (w + 0.06, 0.03, h + 0.06), '#14213D', self.root, bevel=0.02)
        box((0, 0.0, 0), (w, 0.03, h), '#3A3F5C', self.root)
        self.fills = {c: box((0, -0.012, 0), (w, 0.02, h), parent=self.root, m=mat(hx, 0.3, emit=2.5, name=f'{name}{c}'))
                      for c, hx in (('g', '#34C759'), ('y', '#FFD23F'), ('r', '#FF3B30'))}
        self.label = text3d(label, (0, -0.02, h / 2 + 0.09), 0.1, m=mat('#FFFFFF', 0.3, emit=2.0, name=name + 'lb'), parent=self.root)
        self.pct = text3d('0%', (w / 2 + 0.17, -0.02, -0.04), 0.09, m=mat('#FFFFFF', 0.3, emit=2.0, name=name + 'pc'), parent=self.root)

    def set(self, level, blink=False):
        level = max(0.0, min(1.0, level))
        bad = level if not self.invert else 1 - level
        col = 'g' if bad < 0.45 else ('y' if bad < 0.75 else 'r')
        for c, o in self.fills.items():
            show(o, c == col and not blink)
            o.scale = (max(0.02, level), 1, 1); o.location = (-self.w / 2 * (1 - level), -0.012, 0)
        self.pct.data.body = f'{int(round(level * 100))}%'
