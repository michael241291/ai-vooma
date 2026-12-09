"""Pip EP.1 "When your phone hits 1%" - blocky-world 3D, no dialogue, 12 s seamless loop.

Shots: 0.0 CU phone 1% blinking | 1.4 Pip panics | 3.0 toaster gag | 5.0 plugs into own leaf, ZAP
       | 6.9 power strip, sparks, blackout | 8.8 CU phone 100% | 10.2 CU Pip: 1% icon on its forehead, falls asleep
Usage: python3 engine/pip_ep1.py <out_dir> [--preview f,f,f]
"""
import math
import os
import sys

import bpy
import cairo
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blocky_face import face_png  # noqa: E402

args = [a for a in sys.argv if not a.startswith('-')]
OUT = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else sys.argv[1]
TEX = os.path.join(OUT, 'tex'); os.makedirs(TEX, exist_ok=True); os.makedirs(os.path.join(OUT, 'frames'), exist_ok=True)
FPS, DUR = 25, 12.0
N = int(FPS * DUR)

# ---------- textures ----------
for e in ('panic', 'smug', 'shock', 'happy'):
    face_png(f'{TEX}/face_{e}.png', e)
face_png(f'{TEX}/face_sleepy.png', 'sleepy')
face_png(f'{TEX}/face_room.png', 'sleepy', lid_col=(0.95, 0.76, 0.49))


def battery_png(path, pct, col, w=512, h=1024, bg=(0.06, 0.07, 0.12), label=True, alpha=False):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s)
    if not alpha:
        c.set_source_rgb(*bg); c.paint()
    cx, cy = w / 2, h * 0.42; bw, bh = w * 0.5, w * 0.27
    c.set_source_rgb(*col); c.set_line_width(w * 0.045)
    c.rectangle(cx - bw / 2, cy - bh / 2, bw, bh); c.stroke()
    c.rectangle(cx + bw / 2, cy - bh * 0.2, w * 0.05, bh * 0.4); c.fill()
    fillw = (bw - w * 0.07) * max(0.06, pct / 100)
    c.rectangle(cx - bw / 2 + w * 0.035, cy - bh / 2 + w * 0.035, fillw, bh - w * 0.07); c.fill()
    if label:
        c.select_font_face('Luckiest Guy'); c.set_font_size(w * 0.3)
        txt = f'{pct}%'; e = c.text_extents(txt); c.move_to(cx - e.width / 2 - e.x_bearing, cy + bh / 2 + w * 0.38); c.show_text(txt)
    s.write_to_png(path)


battery_png(f'{TEX}/scr_1.png', 1, (0.95, 0.2, 0.2))
battery_png(f'{TEX}/scr_100.png', 100, (0.25, 0.9, 0.4))
battery_png(f'{TEX}/forehead.png', 1, (0.95, 0.15, 0.15), w=512, h=512, alpha=True, label=False)


def hexcol(h):
    h = h.lstrip('#'); v = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return (*[x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in v], 1)


bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = int(os.environ.get('RES', 60))
sc.frame_start, sc.frame_end = 0, N - 1; sc.render.fps = FPS
cy = sc.cycles; cy.samples = 12; cy.use_adaptive_sampling = True; cy.use_denoising = True; cy.denoising_prefilter = 'FAST'
cy.max_bounces = 3; cy.diffuse_bounces = 2; cy.glossy_bounces = 1; cy.transparent_max_bounces = 4
sc.render.use_persistent_data = True
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'
MC = {}


def mat(col, rough=0.55, emit=0, name=None):
    key = (col, rough, emit, name)
    if key in MC:
        return MC[key]
    m = bpy.data.materials.new(name or col); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexcol(col); b.inputs['Roughness'].default_value = rough
    b.inputs['Emission Color'].default_value = hexcol(col); b.inputs['Emission Strength'].default_value = emit
    MC[key] = m; return m


def imgmat(path, alpha=False, emit=0.0):
    m = bpy.data.materials.new(os.path.basename(path)); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(path)
    nt.links.new(t.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.6
    nt.links.new(t.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    if alpha:
        nt.links.new(t.outputs['Alpha'], b.inputs['Alpha'])
    return m


def box(loc, size, col, parent=None, bevel=0.0, rot=(0, 0, 0), m=None):
    bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0)); o = bpy.context.object
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.location = loc; o.rotation_euler = rot
    if bevel:
        md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 4
        for p in o.data.polygons:
            p.use_smooth = True
    o.data.materials.append(m or mat(col))
    if parent:
        o.parent = parent
    return o


def plane(loc, w, h, m, rot=(math.pi / 2, 0, 0), parent=None):
    bpy.ops.mesh.primitive_plane_add(location=(0, 0, 0)); o = bpy.context.object
    o.scale = (w / 2, h / 2, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.location = loc; o.rotation_euler = rot; o.data.materials.append(m)
    if parent:
        o.parent = parent
    return o


def sphere(loc, r, m):
    bpy.ops.mesh.primitive_uv_sphere_add(location=loc, radius=r, segments=12, ring_count=8); o = bpy.context.object
    o.data.materials.append(m); return o


# ---------- room ----------
box((0, 0, -0.05), (12, 12, 0.1), '#C98E5A')
box((0, 4, 2.5), (12, 0.2, 5), '#8FD3F5'); box((-4, 0, 2.5), (0.2, 12, 5), '#FFC98B')
win_m = mat('#9AD8FF', 0.2, emit=1.5, name='window')
box((1.6, 3.89, 2.6), (2.2, 0.05, 1.6), '', m=win_m)
for x in (0.5, 2.7):
    box((x, 3.86, 2.6), (0.12, 0.1, 1.8), '#FFFFFF')
box((1.6, 3.86, 2.6), (2.3, 0.1, 0.12), '#FFFFFF')
box((-2.0, 3.85, 2.9), (1.0, 0.05, 1.3), '#FF6B6B'); box((-2.0, 3.82, 2.9), (0.8, 0.05, 1.1), '#FFE066')
box((-0.6, -0.3, 0.005), (2.6, 1.8, 0.01), '#F25F8C')
box((-2.2, 1.9, 0.35), (2.2, 3.4, 0.7), '#8D5A3B'); box((-2.2, 1.9, 0.78), (2.0, 3.2, 0.2), '#F2F2F2')
box((-2.2, 1.4, 0.95), (2.05, 2.3, 0.22), '#5DADE2', bevel=0.06); box((-2.2, 3.1, 0.98), (1.0, 0.6, 0.25), '#FFFFFF', bevel=0.08)
box((-2.2, 3.0, 1.35), (0.62, 0.62, 0.62), '#F1C27D', bevel=0.05); box((-2.2, 3.0, 1.71), (0.66, 0.66, 0.16), '#3B2A20', bevel=0.03)
plane((-2.2, 2.685, 1.33), 0.56, 0.56, imgmat(f'{TEX}/face_room.png', alpha=True))
for zz, xx in ((1.9, -1.9), (2.2, -1.75), (2.5, -1.55)):
    bpy.ops.object.text_add(location=(xx, 2.7, zz), rotation=(math.pi / 2, 0, 0)); t = bpy.context.object
    t.data.body = 'z'; t.data.size = 0.25 + (zz - 1.9) * 0.3; t.data.extrude = 0.02; t.data.materials.append(mat('#FFFFFF'))
DESK_Z = 0.79
box((1.0, 0.6, 0.75), (2.6, 1.3, 0.08), '#E9C46A', bevel=0.02)
for x in (-0.2, 2.2):
    for y in (0.05, 1.15):
        box((x, y, 0.36), (0.1, 0.1, 0.72), '#B08B4F')
box((2.0, 0.9, 0.84), (0.3, 0.3, 0.1), '#264653'); box((2.0, 0.9, 1.1), (0.06, 0.06, 0.5), '#264653')
lamp_m = mat('#F4A261', 0.5, emit=0.0, name='lampshade')
box((1.85, 0.9, 1.38), (0.45, 0.35, 0.22), '', bevel=0.03, m=lamp_m)
# toaster (left) and power strip (right front)
box((-0.05, 0.85, DESK_Z + 0.17), (0.42, 0.26, 0.34), '#D9DEE3', bevel=0.05, m=mat('#D9DEE3', 0.25))
box((-0.05, 0.85, DESK_Z + 0.345), (0.32, 0.12, 0.01), '#333333')
lever = box((0.17, 0.85, DESK_Z + 0.26), (0.04, 0.08, 0.04), '#222222')
toast = box((-0.05, 0.85, DESK_Z + 0.3), (0.26, 0.05, 0.26), '#E2A35B', bevel=0.03, m=mat('#E2A35B', 0.8))
box((1.95, 0.15, DESK_Z + 0.03), (0.6, 0.16, 0.06), '#F7F7F7', bevel=0.015)
for k in range(4):
    box((1.73 + k * 0.145, 0.15, DESK_Z + 0.065), (0.07, 0.06, 0.01), '#555555')
strip_led = box((2.21, 0.06, DESK_Z + 0.04), (0.03, 0.01, 0.02), '', m=mat('#FF3B30', 0.3, emit=3, name='led'))
# phone
PH = Vector((1.25, 0.45, DESK_Z + 0.01))
box(PH, (0.34, 0.66, 0.03), '#1B1B1F', bevel=0.02, rot=(0, 0, 0.25))
scr1_m = imgmat(f'{TEX}/scr_1.png', emit=2.5); scr100_m = imgmat(f'{TEX}/scr_100.png', emit=2.5)
scr1 = plane(PH + Vector((0, 0, 0.017)), 0.3, 0.6, scr1_m, rot=(0, 0, 0.25))
scr100 = plane(PH + Vector((0, 0, 0.018)), 0.3, 0.6, scr100_m, rot=(0, 0, 0.25))
# charger plug + cable (cable is a cylinder stretched between the phone port and the plug)
plug = box((0, 0, 0), (0.07, 0.11, 0.05), '#FFFFFF', bevel=0.01)
bpy.ops.mesh.primitive_cylinder_add(radius=0.012, depth=1.0, vertices=8); cable = bpy.context.object
cable.data.materials.append(mat('#FFFFFF', 0.4))
PORT = PH + Vector((-0.33 * math.sin(0.25) * -1, -0.33 * math.cos(0.25), 0.0))
# sparks
spark_m = mat('#FFE066', 0.3, emit=12, name='spark')
sparks = [sphere((1.7 + 0.1 * k, 0.1 + 0.05 * (k % 2), DESK_Z + 0.12 + 0.04 * k), 0.025, spark_m) for k in range(6)]

# ---------- Pip ----------
bpy.ops.object.empty_add(location=(0.45, 0.55, DESK_Z)); PIP = bpy.context.object
body_m = mat('#FF8C1A', 0.5, emit=0.0, name='pipbody')
box((0, 0, 0.27), (0.5, 0.42, 0.46), '', PIP, bevel=0.12, m=body_m)
faces = {}
for e in ('panic', 'smug', 'shock', 'happy', 'sleepy'):
    faces[e] = plane((0, -0.212, 0.3), 0.4, 0.4, imgmat(f'{TEX}/face_{e}.png', alpha=True), parent=PIP)
glow_face = plane((0, -0.213, 0.3), 0.4, 0.4, imgmat(f'{TEX}/face_shock.png', alpha=True, emit=4.0), parent=PIP)
fh_m = imgmat(f'{TEX}/forehead.png', alpha=True, emit=3.0)
forehead = plane((0, -0.2135, 0.47), 0.16, 0.16, fh_m, parent=PIP)
for sx in (-1, 1):
    box((sx * 0.29, 0, 0.25), (0.09, 0.09, 0.2), '', PIP, bevel=0.03, rot=(0, sx * -0.5, 0), m=body_m)
    box((sx * 0.11, 0, 0.03), (0.11, 0.12, 0.08), '#E0700A', PIP, bevel=0.03)
bpy.ops.object.empty_add(location=(0, 0, 0.5)); LEAF = bpy.context.object; LEAF.parent = PIP
box((0, 0, 0.05), (0.025, 0.025, 0.1), '#3A7D2C', LEAF)
box((0.06, 0, 0.1), (0.14, 0.03, 0.07), '#6BCB3A', LEAF, bevel=0.012, rot=(0, -0.5, 0))

# ---------- lights ----------
bpy.ops.object.light_add(type='SUN', location=(0, 0, 5)); sun = bpy.context.object
sun.data.energy = 5.0; sun.rotation_euler = (math.radians(55), 0, math.radians(200))
bpy.ops.object.light_add(type='AREA', location=(0.8, -2.2, 2.0)); area = bpy.context.object
area.data.energy = 420; area.data.size = 2.5; area.rotation_euler = (math.radians(60), 0, 0)
bpy.ops.object.light_add(type='POINT', location=(1.85, 0.9, 1.22)); lampL = bpy.context.object; lampL.data.color = (1, 0.8, 0.5)
bpy.ops.object.light_add(type='POINT', location=(1.25, 0.45, 0.95)); phoneL = bpy.context.object
bpy.ops.object.light_add(type='POINT', location=(0.5, 0.2, 1.4)); zapL = bpy.context.object; zapL.data.color = (1, 0.95, 0.5)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; wbg = w.node_tree.nodes['Background']
wbg.inputs['Color'].default_value = hexcol('#DDEEFF')

# ---------- cameras + shot list ----------
def cam(loc, look, lens, fstop):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object; c.data.lens = lens; c.data.sensor_fit = 'VERTICAL'
    bpy.ops.object.empty_add(location=look); t = bpy.context.object
    k = c.constraints.new('TRACK_TO'); k.target = t; k.track_axis = 'TRACK_NEGATIVE_Z'; k.up_axis = 'UP_Y'
    c.data.dof.use_dof = True; c.data.dof.focus_object = t; c.data.dof.aperture_fstop = fstop
    return c, t


cam_phone, tgt_phone = cam(PH + Vector((0.05, -0.35, 0.55)), PH, 45, 2.8)
cam_wide, tgt_wide = cam((2.35, -1.55, 1.45), (0.6, 1.0, 0.95), 26, 5.6)
cam_cu, tgt_cu = cam((0.62, -0.35, 1.18), (0.5, 0.55, DESK_Z + 0.33), 40, 2.8)
SHOTS = [(0.0, cam_phone), (1.4, cam_wide), (8.8, cam_phone), (10.2, cam_cu)]
for t0, c in SHOTS:
    m = sc.timeline_markers.new(f'm{t0}', frame=int(round(t0 * FPS))); m.camera = c
sc.camera = cam_phone


def ease(u):
    u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)


def lerp(a, b, u):
    return a + (b - a) * u


def path(t, keys):
    """keys: [(t, value), ...] eased between; value can be tuple."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            u = ease((t - t0) / max(1e-6, t1 - t0))
            if isinstance(v0, tuple):
                return tuple(lerp(a, b, u) for a, b in zip(v0, v1))
            return lerp(v0, v1, u)
    return keys[-1][1]


def hop(t, t0, d=0.35, h=0.18):
    u = (t - t0) / d
    return h * math.sin(u * math.pi) if 0 <= u <= 1 else 0.0


FACE_AT = [(0, 'panic'), (3.0, 'smug'), (4.42, 'shock'), (5.0, 'smug'), (5.75, 'shock'), (6.9, 'smug'), (10.2, 'sleepy')]
F = lambda t: [e for t0, e in FACE_AT if t >= t0][-1]  # noqa: E731

for f in range(N):
    t = f / FPS
    # --- Pip position / pose ---
    pos = path(t, [(0, (0.45, 0.55)), (3.0, (0.45, 0.55)), (3.4, (0.42, 0.78)), (4.4, (0.42, 0.78)), (4.6, (0.6, 0.62)),
                   (5.0, (0.6, 0.6)), (6.9, (0.6, 0.6)), (7.3, (1.65, 0.42)), (8.8, (1.65, 0.42))])
    if t >= 8.8:
        pos = (0.5, 0.55)
    z = DESK_Z + hop(t, 1.5) + hop(t, 2.1) + hop(t, 3.0, 0.4, 0.12) + hop(t, 6.95, 0.4, 0.35)
    rz = path(t, [(0, 0.55), (3.0, 0.55), (3.3, 0.3), (4.45, 0.3), (4.6, 0.6), (6.9, 0.6), (7.1, 0.3)])
    if t >= 10.2:
        rz = 0.15
    rx = 0.0; ry = 0.0
    if 4.42 <= t < 4.9:                 # knocked back by toast
        rx = -0.5 * math.sin((t - 4.42) / 0.48 * math.pi)
    if t >= 10.9:                       # nods off
        rx = path(t, [(10.9, 0.0), (11.3, 0.22)])
    if 1.4 <= t < 3.0:                  # panic shiver
        ry = 0.06 * math.sin(t * 60)
    shake = 0.03 * math.sin(t * 90) if 5.75 <= t < 6.5 else 0.0
    PIP.location = (pos[0] + shake, pos[1], z); PIP.rotation_euler = (rx, ry, rz)
    sq = 0.0
    for p0 in (1.5, 2.1, 3.0, 4.42, 7.6, 11.3):
        if 0 <= t - p0 < 0.3:
            sq = math.sin((t - p0) / 0.3 * math.pi) * (1 - (t - p0) / 0.3)
    poof = 1.0 + (0.18 * min(1, (t - 5.75) / 0.1) if 5.75 <= t < 6.9 else 0.0)
    PIP.scale = (poof * (1 + 0.15 * sq), poof * (1 + 0.15 * sq), poof * (1 - 0.18 * sq))
    for k in ('location', 'rotation_euler', 'scale'):
        PIP.keyframe_insert(k, frame=f)
    LEAF.rotation_euler = (0, -0.9 if 5.75 <= t < 6.9 else 0.25 * math.sin(t * 5), 0); LEAF.keyframe_insert('rotation_euler', frame=f)
    LEAF.scale = (1, 1, 1.6 if 5.75 <= t < 6.9 else 1); LEAF.keyframe_insert('scale', frame=f)
    # --- faces ---
    dark = 7.8 <= t < 8.8
    cur = F(t)
    for e, o in faces.items():
        o.hide_render = (e != cur) or dark; o.keyframe_insert('hide_render', frame=f)
    glow_face.hide_render = not dark; glow_face.keyframe_insert('hide_render', frame=f)
    forehead.hide_render = t < 10.2; forehead.keyframe_insert('hide_render', frame=f)
    blink_on = int(t * 2.5) % 2 == 0
    fh_m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 4.0 if blink_on else 0.4
    fh_m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].keyframe_insert('default_value', frame=f)
    # --- body glow during the zap ---
    gl = (3.5 + 2.5 * math.sin(t * 40)) if 5.75 <= t < 6.6 else 0.0
    body_m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = gl
    body_m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].keyframe_insert('default_value', frame=f)
    zapL.data.energy = 300 if 5.75 <= t < 6.5 and int(t * 20) % 2 == 0 else 0; zapL.data.keyframe_insert('energy', frame=f)
    # --- phone screens ---
    full = 8.8 <= t < 10.2
    scr1.hide_render = full; scr100.hide_render = not full
    scr1.keyframe_insert('hide_render', frame=f); scr100.keyframe_insert('hide_render', frame=f)
    s1 = scr1_m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    s1.default_value = 3.0 if blink_on else 0.6; s1.keyframe_insert('default_value', frame=f)
    phoneL.data.color = (0.3, 1, 0.4) if full else (1, 0.2, 0.15)
    phoneL.data.energy = 8 if (full or blink_on) else 2
    phoneL.data.keyframe_insert('color', frame=f); phoneL.data.keyframe_insert('energy', frame=f)
    # --- toaster gag ---
    lever.location = (0.17, 0.85, DESK_Z + (0.14 if 3.6 <= t < 4.15 else 0.26)); lever.keyframe_insert('location', frame=f)
    if t < 4.15:
        tl = (-0.05, 0.85, DESK_Z + 0.3 - (0.12 if t >= 3.6 else 0))
        tr = (0, 0, 0)
    elif t < 4.42:
        u = (t - 4.15) / 0.27
        tl = (lerp(-0.05, 0.49, u), lerp(0.85, 0.54, u), DESK_Z + lerp(0.3, 0.33, u) + 0.5 * math.sin(u * math.pi))
        tr = (u * 2 * math.pi, 0, 0.3 * u)
    else:  # stuck on Pip's face for a moment, then drops
        u = min(1.0, (t - 4.42) / 0.5)
        tl = (0.49 + 0.03 * u, 0.53 - 0.06 * u, DESK_Z + 0.33 - 0.3 * u * u * (1 if t > 4.7 else 0))
        tr = (math.pi / 2 * (u if t > 4.7 else 0), 0, 0.3)
    toast.location = tl; toast.rotation_euler = tr; toast.keyframe_insert('location', frame=f); toast.keyframe_insert('rotation_euler', frame=f)
    # --- plug + cable ---
    if t < 3.0:
        pl = PORT + Vector((-0.1, -0.12, 0.0))
    elif t < 5.0:
        pl = Vector((0.1, 0.95, DESK_Z + 0.2))                            # plugged into the toaster
    elif t < 5.75:
        u = ease((t - 5.0) / 0.7); a = Vector((0.1, 0.95, DESK_Z + 0.2)); b = Vector((0.66, 0.55, DESK_Z + 0.68))
        pl = a.lerp(b, u)
    elif t < 6.9:
        pl = Vector((0.66, 0.55, DESK_Z + 0.68 * 1.18))
    else:
        u = ease((t - 6.9) / 0.5); a = Vector((0.66, 0.55, DESK_Z + 0.8)); b = Vector((1.73, 0.15, DESK_Z + 0.09))
        pl = a.lerp(b, u)
    plug.location = pl; plug.keyframe_insert('location', frame=f)
    d = pl - PORT; L = max(0.01, d.length)
    cable.location = (PORT + pl) / 2; cable.scale = (1, 1, L)
    cable.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    for k in ('location', 'scale', 'rotation_euler'):
        cable.keyframe_insert(k, frame=f)
    # --- sparks + blackout ---
    for i, sp in enumerate(sparks):
        on = 7.55 <= t < 7.85 and (int(t * 30) + i) % 2 == 0
        sp.scale = (1, 1, 1) if on else (0.001, 0.001, 0.001); sp.keyframe_insert('scale', frame=f)
    lights_on = 0.0 if dark else 1.0
    sun.data.energy = 5.0 * lights_on; area.data.energy = 420 * lights_on; lampL.data.energy = 25 * lights_on
    wbg.inputs['Strength'].default_value = 0.6 * lights_on + 0.01
    win_m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 1.5 * lights_on
    for o, k in ((sun.data, 'energy'), (area.data, 'energy'), (lampL.data, 'energy')):
        o.keyframe_insert(k, frame=f)
    wbg.inputs['Strength'].keyframe_insert('default_value', frame=f)
    win_m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].keyframe_insert('default_value', frame=f)
    # --- camera moves (small push-ins keep shots alive) ---
    if t < 1.4:
        cam_phone.location = PH + Vector((0.05, -0.35 + 0.08 * t / 1.4, 0.55 - 0.08 * t / 1.4))
    else:
        cam_phone.location = PH + Vector((0.05, -0.4, 0.62))
    cam_phone.keyframe_insert('location', frame=f)
    wl = Vector((2.35, -1.55, 1.45)); ww = Vector((0.6, 1.0, 0.95))
    if 3.0 <= t < 5.0:
        wl = Vector((1.3, -1.0, 1.3)); ww = Vector((0.3, 0.8, 1.0))
    elif 5.0 <= t < 6.9:
        wl = Vector((1.25, -0.75, 1.35)); ww = Vector((0.62, 0.58, 1.15))
    elif 6.9 <= t < 8.8:
        wl = Vector((2.4, -1.0, 1.4)); ww = Vector((1.5, 0.4, 0.95))
    if 4.42 <= t < 4.7 or 5.75 <= t < 6.3 or 7.6 <= t < 7.9:
        wl = wl + Vector((0.02 * math.sin(t * 80), 0, 0.02 * math.cos(t * 70)))
    cam_wide.location = wl; tgt_wide.location = ww
    cam_wide.keyframe_insert('location', frame=f); tgt_wide.keyframe_insert('location', frame=f)
    u = ease((t - 11.3) / 0.6)
    cam_cu.location = Vector((0.62, -0.35, 1.18)).lerp(Vector((0.56, -0.12, DESK_Z + 0.52)), u)
    tgt_cu.location = Vector((0.5, 0.38, DESK_Z + 0.33)).lerp(Vector((0.5, 0.36, DESK_Z + 0.44)), u)
    cam_cu.keyframe_insert('location', frame=f); tgt_cu.keyframe_insert('location', frame=f)

if '--preview' in sys.argv:
    for f in [int(x) for x in sys.argv[sys.argv.index('--preview') + 1].split(',')]:
        sc.frame_set(f); sc.render.filepath = os.path.join(OUT, 'frames', f'prev_{f:04d}.png')
        bpy.ops.render.render(write_still=True)
else:
    for f in range(N):
        dst = os.path.join(OUT, 'frames', f'{f:04d}.png')
        if os.path.exists(dst) and os.path.getsize(dst) > 0:
            continue
        sc.frame_set(f); sc.render.filepath = dst; bpy.ops.render.render(write_still=True)
