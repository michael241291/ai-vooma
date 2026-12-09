"""3D "What if X doubled every step?" scale video (Blender/Cycles).

The hero (cat / coffee mug / cash stack) is modelled 1 unit tall and stays put; the whole world (street, city,
landmarks, clouds, Earth, Moon) is parented to one empty that shrinks by 1/height(t), so the hero seems to grow
from street size to bigger than the Earth without float-precision trouble.

Usage: python3 engine/whatif3d.py episodes/<id>/whatif.json [--preview 0,300,600]
whatif.json: fps, dur, hero ('cat'|'mug'|'cash'), keys [[t, height_m], ...] (log-interpolated, eased),
             pops [t, ...] (squash-and-stretch on each doubling), out_dir, res_pct, samples
Writes <out_dir>/frames/####.png (opaque).
"""
import json
import math
import os
import random
import sys

import bpy
from mathutils import Vector

C = json.load(open(sys.argv[1]))
OUT = C['out_dir']
FPS, DUR = C.get('fps', 25), C['dur']
N = int(round(FPS * DUR))
rng = random.Random(C.get('seed', 7))


def hexcol(h, a=1.0):
    h = h.lstrip('#'); s = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return (*[c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in s], a)


def ease(u):
    u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)


bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.resolution_percentage = C.get('res_pct', 75); sc.render.fps = FPS
sc.frame_start, sc.frame_end = 0, N - 1
sc.render.image_settings.color_mode = 'RGB'
sc.render.use_persistent_data = True
sc.render.use_overwrite = False; sc.render.use_placeholder = True
cy = sc.cycles; cy.device = 'CPU'; cy.samples = C.get('samples', 8); cy.use_adaptive_sampling = True
cy.adaptive_threshold = 0.06; cy.use_denoising = True; cy.denoising_prefilter = 'FAST'
cy.max_bounces = 2; cy.diffuse_bounces = 1; cy.glossy_bounces = 1; cy.transmission_bounces = 0; cy.transparent_max_bounces = 4
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'

MATS = {}


def mat(col, rough=0.6, emit=0.0, coat=0.0):
    key = (col, rough, emit, coat)
    if key in MATS:
        return MATS[key]
    m = bpy.data.materials.new(col); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexcol(col); b.inputs['Roughness'].default_value = rough
    b.inputs['Coat Weight'].default_value = coat
    if emit:
        b.inputs['Emission Color'].default_value = hexcol(col); b.inputs['Emission Strength'].default_value = emit
    MATS[key] = m
    return m


def smooth(o):
    for p in o.data.polygons:
        p.use_smooth = True


def prim(kind, loc, scale, col, parent=None, rot=(0, 0, 0), m=None, **kw):
    getattr(bpy.ops.mesh, f'primitive_{kind}_add')(location=(0, 0, 0), **kw)
    o = bpy.context.object; o.scale = scale; o.rotation_euler = rot
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    o.location = loc
    if kind in ('uv_sphere', 'cylinder', 'cone', 'torus'):
        smooth(o)
    o.data.materials.append(m or mat(col))
    if parent:
        o.parent = parent
    return o


# ---------------- world (meters, under WORLD) ----------------
bpy.ops.object.empty_add(location=(0, 0, 0)); WORLD = bpy.context.object; WORLD.name = 'WORLD'
R_E = 6_371_000.0

# Earth with procedural continents; its top is forced to land so the city never floats on sea
earth_m = bpy.data.materials.new('earth'); earth_m.use_nodes = True; nt = earth_m.node_tree; b = nt.nodes['Principled BSDF']
tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise')
nz.inputs['Scale'].default_value = 2.2; nz.inputs['Detail'].default_value = 6
nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs['Vector'])
top = nt.nodes.new('ShaderNodeMapRange'); top.inputs['From Min'].default_value = 0.85; top.inputs['From Max'].default_value = 0.98
nt.links.new(sep.outputs['Z'], top.inputs['Value'])
add = nt.nodes.new('ShaderNodeMath'); add.operation = 'ADD'; nt.links.new(nz.outputs['Fac'], add.inputs[0]); nt.links.new(top.outputs['Result'], add.inputs[1])
ramp = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(add.outputs['Value'], ramp.inputs['Fac'])
ramp.color_ramp.elements[0].position = 0.5; ramp.color_ramp.elements[0].color = hexcol('#1F5FBF')
ramp.color_ramp.elements[1].position = 0.53; ramp.color_ramp.elements[1].color = hexcol('#3E8E3A')
e2 = ramp.color_ramp.elements.new(0.7); e2.color = hexcol('#5E8F3E')
nt.links.new(ramp.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.7
bpy.ops.mesh.primitive_uv_sphere_add(segments=192, ring_count=96, radius=1.0)
earth = bpy.context.object; smooth(earth); earth.scale = (R_E, R_E, R_E); earth.location = (0, 0, -R_E - 2.0)
earth.data.materials.append(earth_m); earth.parent = WORLD
# thin atmosphere shell
atm = bpy.data.materials.new('atm'); atm.use_nodes = True; an = atm.node_tree; an.nodes.remove(an.nodes['Principled BSDF'])
fr = an.nodes.new('ShaderNodeLayerWeight'); fr.inputs['Blend'].default_value = 0.12
em = an.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value = hexcol('#6FB6FF'); em.inputs['Strength'].default_value = 0.7
tr = an.nodes.new('ShaderNodeBsdfTransparent'); mx = an.nodes.new('ShaderNodeMixShader')
an.links.new(fr.outputs['Facing'], mx.inputs['Fac']); an.links.new(tr.outputs[0], mx.inputs[1]); an.links.new(em.outputs[0], mx.inputs[2])
an.links.new(mx.outputs[0], an.nodes['Material Output'].inputs['Surface'])
bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=1.0)
sh = bpy.context.object; smooth(sh); sh.scale = (R_E * 1.025,) * 3; sh.location = (0, 0, -R_E - 2.0); sh.data.materials.append(atm); sh.parent = WORLD
sh.visible_shadow = False

# local ground: grass disk, road, sidewalks
prim('cylinder', (0, 0, -0.05), (6000, 6000, 0.05), '#6DAA4E', WORLD, vertices=96)
prim('cube', (0, 0, -0.02), (900, 4.0, 0.02), '#3B3F46', WORLD)          # road along x, in front of the hero line
prim('cube', (0, 6.0, 0.03), (900, 2.0, 0.05), '#C9C2B6', WORLD)       # far sidewalk
prim('cube', (0, -6.0, 0.03), (900, 2.0, 0.05), '#C9C2B6', WORLD)      # near sidewalk
for x in range(-60, 61, 6):
    prim('cube', (x, 1.6, 0.0006), (1.4, 0.06, 0.0006), '#F2F2F2', WORLD)    # lane dashes

# city blocks behind the road (kept clear around the landmarks)
CLEAR = [(-70, 33, 30), (-248, 116, 110), (-621, 290, 250)]
cols = ['#F25F5C', '#FFE066', '#247BA0', '#70C1B3', '#B8B8FF', '#FF9F1C', '#E5E5E5', '#9B5DE5', '#00BBF9', '#F15BB5']
for i in range(170):
    x = rng.uniform(-420, 420); y = rng.uniform(14, 520)
    if any((x - cx) ** 2 + (y - cy) ** 2 < r * r for cx, cy, r in CLEAR):
        continue
    w = rng.uniform(8, 18); d = rng.uniform(8, 18); h = rng.uniform(10, 70) * (1.4 if abs(x) < 120 else 1.0)
    prim('cube', (x, y, h / 2), (w / 2, d / 2, h / 2), rng.choice(cols), WORLD)
    if rng.random() < 0.5:  # window band
        prim('cube', (x, y - d / 2 - 0.05, h * 0.62), (w / 2 * 0.85, 0.05, h * 0.18), '#2B3A55', WORLD)
for i in range(18):  # trees on the near sidewalk line
    x = -50 + i * 6 + rng.uniform(-1, 1)
    if abs(x) < 3:
        continue
    prim('cylinder', (x, -7.6, 1.2), (0.15, 0.15, 1.2), '#7A5230', WORLD, vertices=8)
    prim('uv_sphere', (x, -7.6, 3.1), (1.3, 1.3, 1.4), '#3FA34D', WORLD, segments=12, ring_count=8)
# parked cars
for x in (-14, -7, 9, 16):
    c = rng.choice(['#E63946', '#1D3557', '#FFB703', '#2A9D8F'])
    prim('cube', (x, 2.4, 0.65), (2.1, 0.9, 0.45), c, WORLD)
    prim('cube', (x - 0.2, 2.4, 1.3), (1.2, 0.85, 0.35), '#BFD7EA', WORLD)

# the Tiny Chaos guy (white hoodie, blue jeans), 1.8 m, standing next to the hero
GUY = tuple(C.get('guy', (-0.9, -1.2)))
gx, gy = GUY
prim('cylinder', (gx - 0.11, gy, 0.42), (0.09, 0.09, 0.42), '#2F5DA8', WORLD, vertices=12)
prim('cylinder', (gx + 0.11, gy, 0.42), (0.09, 0.09, 0.42), '#2F5DA8', WORLD, vertices=12)
prim('cylinder', (gx, gy, 1.15), (0.25, 0.17, 0.36), '#F4F4F4', WORLD, vertices=16)
prim('uv_sphere', (gx, gy, 1.62), (0.14, 0.14, 0.16), '#F1C27D', WORLD, segments=16, ring_count=10)
prim('uv_sphere', (gx, gy + 0.03, 1.66), (0.165, 0.16, 0.16), '#EDEDED', WORLD, segments=16, ring_count=10)  # hood
prim('cylinder', (gx - 0.31, gy, 1.12), (0.065, 0.065, 0.3), '#F4F4F4', WORLD, rot=(0, 0.25, 0), vertices=10)
prim('cylinder', (gx + 0.31, gy, 1.12), (0.065, 0.065, 0.3), '#F4F4F4', WORLD, rot=(0, -0.25, 0), vertices=10)
for sx in (-0.05, 0.05):
    prim('uv_sphere', (gx + sx, gy - 0.13, 1.64), (0.018, 0.01, 0.022), '#111111', WORLD, segments=8, ring_count=6)

# landmarks, each placed so it stands right beside the hero when the hero reaches its height
def statue(h=93.0, x=-70, y=33):
    g = '#6FAF9B'
    prim('cube', (x, y, h * 0.25), (h * 0.11, h * 0.11, h * 0.25), '#B8A88A', WORLD)               # pedestal
    prim('cone', (x, y, h * 0.62), (h * 0.075, h * 0.075, h * 0.13), g, WORLD, vertices=16)        # robe
    prim('uv_sphere', (x, y, h * 0.77), (h * 0.03, h * 0.03, h * 0.035), g, WORLD, segments=12, ring_count=8)
    prim('cylinder', (x + h * 0.035, y, h * 0.83), (h * 0.012, h * 0.012, h * 0.08), g, WORLD, vertices=8)  # raised arm
    prim('cone', (x + h * 0.035, y, h * 0.93), (h * 0.02, h * 0.02, h * 0.03), '#FFC94D', WORLD, vertices=10, m=mat('#FFC94D', emit=3))
    for k in range(7):
        a = k / 7 * 2 * math.pi
        prim('cone', (x + math.cos(a) * h * 0.03, y + math.sin(a) * h * 0.03, h * 0.81), (h * 0.006,) * 2 + (h * 0.02,), g, WORLD, vertices=6)


def eiffel(h=330.0, x=-248, y=116):
    c = '#8C6A4F'
    for sx in (-1, 1):
        for sy in (-1, 1):
            prim('cylinder', (x + sx * h * 0.09, y + sy * h * 0.09, h * 0.17), (h * 0.022, h * 0.022, h * 0.19), c, WORLD,
                 rot=(-sy * 0.42, sx * 0.42, 0), vertices=6)
    prim('cube', (x, y, h * 0.33), (h * 0.13, h * 0.13, h * 0.012), c, WORLD)
    prim('cone', (x, y, h * 0.62), (h * 0.085, h * 0.085, h * 0.3), c, WORLD, vertices=4)
    prim('cylinder', (x, y, h * 0.96), (h * 0.006, h * 0.006, h * 0.04), c, WORLD, vertices=6)


def burj(h=828.0, x=-621, y=290):
    m = mat('#C9D6DF', rough=0.15, coat=0.6)
    z = 0; r = h * 0.06
    for k in range(7):
        seg = h * (0.2 if k < 3 else 0.12)
        prim('cylinder', (x, y, z + seg / 2), (r, r, seg / 2), '', WORLD, vertices=6, m=m); z += seg; r *= 0.72
    prim('cone', (x, y, z + (h - z) / 2), (r, r, (h - z) / 2), '', WORLD, vertices=6, m=m)


def everest(h=8849.0, x=-6640, y=3100):
    prim('cone', (x, y, h / 2), (h * 0.5, h * 0.45, h / 2), '#8C8178', WORLD, vertices=9, rot=(0, 0, 0.3))
    prim('cone', (x, y, h * 0.86), (h * 0.14, h * 0.126, h * 0.14), '#F7F9FB', WORLD, vertices=9, rot=(0, 0, 0.3))


statue(); eiffel(); burj(); everest()
# clouds at 2-3 km
for i in range(70):
    x = rng.uniform(-30000, 30000); y = rng.uniform(-8000, 45000); z = rng.uniform(2000, 3200)
    if abs(x) < 900 and y < 2000:
        continue
    s = rng.uniform(500, 1400)
    prim('uv_sphere', (x, y, z), (s, s * 0.8, s * 0.35), '#FFFFFF', WORLD, segments=12, ring_count=8, m=mat('#FFFFFF', rough=0.9))
# airliner at 11 km
ax, ay, az = 2600, 3200, 11000
prim('cylinder', (ax, ay, az), (2.0, 2.0, 30), '#FFFFFF', WORLD, rot=(0, math.pi / 2, 0), vertices=10)
prim('cube', (ax, ay, az), (6, 30, 0.4), '#D0D6DD', WORLD)
# ISS (enlarged so it reads on screen)
ix, iy, iz = -330000, 250000, 408000
prim('cube', (ix, iy, iz), (9000, 1600, 1600), '#E9E9E9', WORLD)
for s in (-1, 1):
    prim('cube', (ix + s * 15000, iy, iz), (5000, 9000, 200), '#2B4C9B', WORLD, m=mat('#2B4C9B', rough=0.2, coat=0.8))
# Moon
prim('uv_sphere', (-72e6, 288e6, 90e6), (1737e3,) * 3, '#BDBDBD', WORLD,
     segments=48, ring_count=24)

# ---------------- hero (1 unit tall, at origin) ----------------
bpy.ops.object.empty_add(location=(0, 0, 0)); HERO = bpy.context.object


def hp(kind, loc, scale, col, **kw):
    return prim(kind, loc, scale, col, HERO, **kw)


hero = C.get('hero', 'cat')
if hero == 'cat':
    o = '#F28C28'
    hp('uv_sphere', (0, 0.1, 0.36), (0.26, 0.4, 0.27), o, segments=24, ring_count=16)            # body
    hp('uv_sphere', (0, -0.33, 0.62), (0.24, 0.22, 0.21), o, segments=24, ring_count=16)         # head
    for s in (-1, 1):
        hp('cone', (s * 0.13, -0.33, 0.86), (0.08, 0.05, 0.12), o, vertices=12, rot=(0, s * -0.25, 0))   # ears
        hp('cone', (s * 0.13, -0.355, 0.85), (0.045, 0.02, 0.08), '#FFB3C1', vertices=10, rot=(0, s * -0.25, 0))
        hp('uv_sphere', (s * 0.085, -0.52, 0.66), (0.05, 0.03, 0.06), '#1B1B1B', segments=12, ring_count=8)  # eyes
        hp('uv_sphere', (s * 0.07, -0.545, 0.68), (0.015, 0.01, 0.015), '#FFFFFF', segments=8, ring_count=6)
        for fy in (-0.2, 0.35):
            hp('cylinder', (s * 0.14, fy, 0.08), (0.07, 0.07, 0.09), o, vertices=12)              # legs
            hp('uv_sphere', (s * 0.14, fy - 0.02, 0.02), (0.08, 0.09, 0.05), '#FFF4E6', segments=12, ring_count=8)
        for k in range(3):
            hp('cylinder', (s * 0.2, -0.5, 0.56 + k * 0.03), (0.004, 0.004, 0.09), '#FFFFFF', vertices=6,
               rot=(0, math.pi / 2, s * (0.15 - k * 0.15)))                                        # whiskers
    hp('uv_sphere', (0, -0.53, 0.59), (0.03, 0.02, 0.022), '#E75480', segments=10, ring_count=6)   # nose
    for k in range(3):
        hp('cube', (0, 0.1 + (k - 1) * 0.18, 0.62), (0.2, 0.03, 0.03), '#D9731A')                    # stripes
    # tail
    bpy.ops.curve.primitive_bezier_curve_add(); t = bpy.context.object
    t.data.bevel_depth = 0.045; t.data.bevel_resolution = 4
    pts = t.data.splines[0].bezier_points
    pts[0].co = (0, 0.48, 0.3); pts[0].handle_left = (0, 0.4, 0.2); pts[0].handle_right = (0, 0.62, 0.4)
    pts[1].co = (0.12, 0.6, 0.85); pts[1].handle_left = (0.05, 0.7, 0.6); pts[1].handle_right = (0.18, 0.5, 1.0)
    t.data.materials.append(mat(o)); t.parent = HERO
elif hero == 'mug':
    hp('cylinder', (0, 0, 0.45), (0.33, 0.33, 0.45), '#F5F1EA', vertices=48, m=mat('#F5F1EA', rough=0.25, coat=0.6))
    hp('cylinder', (0, 0, 0.87), (0.3, 0.3, 0.02), '#4B2A14', vertices=48, m=mat('#4B2A14', rough=0.15, coat=0.8))
    hp('torus', (0.36, 0, 0.47), (1, 1, 1), '#F5F1EA', rot=(math.pi / 2, 0, 0), major_radius=0.16, minor_radius=0.045)
    hp('cube', (0, -0.335, 0.5), (0.22, 0.01, 0.09), '#E63946')                                       # red band logo
    bpy.ops.object.text_add(location=(0, -0.347, 0.5)); o = bpy.context.object
    o.data.body = 'MONDAY'; o.data.size = 0.085; o.data.extrude = 0.003; o.data.align_x = 'CENTER'; o.data.align_y = 'CENTER'
    o.rotation_euler = (math.pi / 2, 0, 0); o.data.materials.append(mat('#FFFFFF')); o.parent = HERO
    for k in range(3):  # steam puffs
        hp('uv_sphere', (-0.08 + k * 0.08, 0, 1.0 + k * 0.06), (0.07, 0.07, 0.07), '#FFFFFF', segments=10, ring_count=6,
           m=mat('#FFFFFF', rough=1.0))
else:  # cash stack: a brick of $1 bills, bill face on the front, paper edges striped on the sides
    hp('cube', (0, 0, 0.5), (0.62, 0.3, 0.5), '#D8E8CC', m=mat('#D8E8CC', rough=0.9))
    for k in range(1, 25):
        z = k / 25
        for sx in (-1, 1):
            hp('cube', (sx * 0.621, 0, z), (0.002, 0.3, 0.004), '#9DB892')
        hp('cube', (0, 0.301, z), (0.62, 0.002, 0.004), '#9DB892')
    hp('cube', (0, -0.302, 0.5), (0.6, 0.004, 0.48), '#3E7A4A', m=mat('#3E7A4A', rough=0.7))      # bill border
    hp('cube', (0, -0.306, 0.5), (0.54, 0.004, 0.42), '#A9CF9A', m=mat('#A9CF9A', rough=0.8))     # bill field
    hp('cylinder', (0, -0.31, 0.5), (0.2, 0.004, 0.26), '#E9F2E1', rot=(math.pi / 2, 0, 0), vertices=32)  # portrait oval
    hp('cube', (0, -0.31, 0.16), (0.62, 0.006, 0.07), '#F4EBD0')                                     # paper band
    def txt(body, loc, size, col):
        bpy.ops.object.text_add(location=loc); o = bpy.context.object
        o.data.body = body; o.data.size = size; o.data.extrude = 0.004; o.data.align_x = 'CENTER'; o.data.align_y = 'CENTER'
        o.rotation_euler = (math.pi / 2, 0, 0); o.data.materials.append(mat(col)); o.parent = HERO
    txt('$', (0, -0.318, 0.5), 0.36, '#2F6B3B')
    for sx in (-1, 1):
        for sz in (-1, 1):
            txt('1', (sx * 0.44, -0.314, 0.5 + sz * 0.3), 0.16, '#2F6B3B')
    txt('$1,000', (0, -0.318, 0.16), 0.1, '#7A5C1E')

# ---------------- lights, sky ----------------
bpy.ops.object.light_add(type='SUN', location=(0, 0, 10)); sun = bpy.context.object
sun.data.energy = 4.2; sun.data.angle = math.radians(3); sun.rotation_euler = (math.radians(50), math.radians(-25), math.radians(-30))
sun.data.color = (1, 0.96, 0.9)
bpy.ops.object.light_add(type='AREA', location=(1.6, -3.2, 2.2)); fill = bpy.context.object
fill.data.energy = 220; fill.data.size = 3; fill.rotation_euler = (math.radians(55), 0, math.radians(25)); fill.data.color = (0.9, 0.95, 1)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; wn = w.node_tree
bg = wn.nodes['Background']
tcw = wn.nodes.new('ShaderNodeTexCoord'); sepw = wn.nodes.new('ShaderNodeSeparateXYZ'); wn.links.new(tcw.outputs['Generated'], sepw.inputs['Vector'])
grad = wn.nodes.new('ShaderNodeValToRGB'); wn.links.new(sepw.outputs['Z'], grad.inputs['Fac'])
grad.color_ramp.elements[0].position = 0.5; grad.color_ramp.elements[0].color = hexcol('#CFE8FF')
grad.color_ramp.elements[1].position = 0.75; grad.color_ramp.elements[1].color = hexcol('#4A90E2')
vor = wn.nodes.new('ShaderNodeTexVoronoi'); vor.feature = 'F1'; vor.inputs['Scale'].default_value = 260
wn.links.new(tcw.outputs['Generated'], vor.inputs['Vector'])
st = wn.nodes.new('ShaderNodeMapRange'); st.inputs['From Min'].default_value = 0.0; st.inputs['From Max'].default_value = 0.035
st.inputs['To Min'].default_value = 1.0; st.inputs['To Max'].default_value = 0.0; st.clamp = True
wn.links.new(vor.outputs['Distance'], st.inputs['Value'])
space = wn.nodes.new('ShaderNodeMix'); space.data_type = 'RGBA'
space.inputs['A'].default_value = hexcol('#050814'); space.inputs['B'].default_value = (1, 1, 1, 1)
wn.links.new(st.outputs['Result'], space.inputs['Factor'])
sky = wn.nodes.new('ShaderNodeMix'); sky.data_type = 'RGBA'
wn.links.new(grad.outputs['Color'], sky.inputs['A']); wn.links.new(space.outputs['Result'], sky.inputs['B'])
wn.links.new(sky.outputs['Result'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 1.0

# ---------------- camera ----------------
bpy.ops.object.camera_add(location=(0, 0, 0)); cam = bpy.context.object; sc.camera = cam
cam.data.lens = C.get('lens', 30); cam.data.sensor_fit = 'VERTICAL'
bpy.ops.object.empty_add(location=(0, 0, 0)); tgt = bpy.context.object
tcn = cam.constraints.new('TRACK_TO'); tcn.target = tgt; tcn.track_axis = 'TRACK_NEGATIVE_Z'; tcn.up_axis = 'UP_Y'

# ---------------- animation ----------------
keys = C['keys']; pops = C.get('pops', [])


def height(t):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, h0), (t1, h1) in zip(keys, keys[1:]):
        if t <= t1:
            u = ease((t - t0) / max(1e-6, t1 - t0))
            return math.exp(math.log(h0) + (math.log(h1) - math.log(h0)) * u)
    return keys[-1][1]


CAM0 = Vector(C.get('cam', (0.5, -3.6, 0.55))); TGT0 = Vector(C.get('tgt', (0.0, 0.0, 0.62)))
for f in range(N):
    t = f / FPS; h = height(t)
    s = 1.0 / h
    WORLD.scale = (s, s, s); WORLD.keyframe_insert('scale', frame=f)
    # squash-and-stretch on each doubling
    sq = 0.0
    for p in pops:
        if 0 <= t - p < 0.35:
            sq = math.sin((t - p) / 0.35 * math.pi) * math.exp(-(t - p) * 4)
    HERO.scale = (1 + 0.12 * sq, 1 + 0.12 * sq, 1 - 0.14 * sq); HERO.keyframe_insert('scale', frame=f)
    # sky turns to space between 25 km and 250 km
    k = min(1.0, max(0.0, (math.log10(h) - math.log10(25e3)) / (math.log10(250e3) - math.log10(25e3))))
    sky.inputs['Factor'].default_value = k; sky.inputs['Factor'].keyframe_insert('default_value', frame=f)
    bg.inputs['Strength'].default_value = 1.0 - 0.7 * k; bg.inputs['Strength'].keyframe_insert('default_value', frame=f)
    # camera: slow orbit drift + a small shake on each landing
    shake = 0.0
    for p in pops:
        if 0.12 <= t - p < 0.5:
            shake = 0.025 * math.sin((t - p) * 70) * math.exp(-(t - p) * 7)
    t1 = pops[0] if pops else DUR
    drift = Vector((0.0, 0.35 * (1 - ease(t / t1)), 0.0)) if t < t1 else Vector((0, 0, 0))  # slow push-in during the hook
    cam.location = CAM0 + drift + Vector((shake, 0, shake * 0.6)); cam.keyframe_insert('location', frame=f)
    tgt.location = TGT0; tgt.keyframe_insert('location', frame=f)
    # clip range follows the scale so the Earth and Moon do not z-fight
    cam.data.clip_start = 0.02; cam.data.clip_end = max(1e4, 4e8 / h); cam.data.keyframe_insert('clip_end', frame=f)

os.makedirs(os.path.join(OUT, 'frames'), exist_ok=True)
if '--preview' in sys.argv:
    for f in [int(x) for x in sys.argv[sys.argv.index('--preview') + 1].split(',')]:
        sc.frame_set(f); sc.render.filepath = os.path.join(OUT, 'frames', f'prev_{f:04d}.png')
        bpy.ops.render.render(write_still=True)
else:
    # Only frames where something moves are rendered; held frames reuse the last rendered image.
    t1 = pops[0] if pops else DUR
    def live(f):
        t = f / FPS
        if f == 0 or t >= DUR - 0.05:
            return True
        if t < t1:
            return f % 3 == 0
        return any(-0.04 <= t - p < 0.5 for p in pops)
    src = {}
    last = 0
    for f in range(N):
        if live(f):
            last = f
        src[f] = last
    json.dump(src, open(os.path.join(OUT, 'frame_src.json'), 'w'))
    todo = sorted(set(src.values()))
    print('UNIQUE', len(todo), 'of', N)
    for f in todo:
        dst = os.path.join(OUT, 'frames', f'{f:04d}.png')
        if os.path.exists(dst) and os.path.getsize(dst) > 0:
            continue
        sc.frame_set(f); sc.render.filepath = dst; bpy.ops.render.render(write_still=True)
    import shutil
    for f, g in src.items():
        if f != g:
            shutil.copyfile(os.path.join(OUT, 'frames', f'{g:04d}.png'), os.path.join(OUT, 'frames', f'{f:04d}.png'))
