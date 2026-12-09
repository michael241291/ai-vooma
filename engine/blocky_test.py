"""Look-test for the blocky-world style: Pip on a desk next to a phone at 1%, a blocky roommate asleep behind.
Usage: python3 engine/blocky_test.py <out_dir>"""
import math
import os
import sys

import bpy
import cairo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blocky_face import face_png  # noqa: E402

OUT = sys.argv[-1]; os.makedirs(OUT, exist_ok=True)
for e in ('panic', 'smug'):
    face_png(f'{OUT}/face_{e}.png', e)
face_png(f'{OUT}/face_sleepy.png', 'sleepy', lid_col=(0.95, 0.76, 0.49))
# phone screen texture
sz = (512, 1024); s = cairo.ImageSurface(cairo.FORMAT_RGB24, *sz); c = cairo.Context(s)
c.set_source_rgb(0.06, 0.07, 0.12); c.paint()
c.set_source_rgb(0.95, 0.2, 0.2); c.set_line_width(22); c.rectangle(126, 380, 240, 130); c.stroke(); c.rectangle(366, 420, 26, 50); c.fill()
c.rectangle(146, 400, 22, 90); c.fill()
c.select_font_face('Luckiest Guy'); c.set_font_size(150); c.move_to(150, 720); c.show_text('1%')
s.write_to_png(f'{OUT}/screen.png')


def hexcol(h):
    h = h.lstrip('#'); v = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return (*[x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in v], 1)


bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.engine = 'CYCLES'
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; sc.render.resolution_percentage = 70
cy = sc.cycles; cy.samples = 32; cy.use_denoising = True; cy.max_bounces = 4
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'
MC = {}


def mat(col, rough=0.55, emit=0):
    if (col, rough, emit) in MC:
        return MC[(col, rough, emit)]
    m = bpy.data.materials.new(col); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexcol(col); b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = hexcol(col); b.inputs['Emission Strength'].default_value = emit
    MC[(col, rough, emit)] = m; return m


def imgmat(path, alpha=False, emit=0):
    m = bpy.data.materials.new(os.path.basename(path)); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(path)
    nt.links.new(t.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.6
    if alpha:
        nt.links.new(t.outputs['Alpha'], b.inputs['Alpha'])
    if emit:
        nt.links.new(t.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    return m


def box(loc, size, col, parent=None, bevel=0.0, rot=(0, 0, 0), m=None):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 4
        for p in o.data.polygons:
            p.use_smooth = True
    o.data.materials.append(m or mat(col))
    if parent:
        o.parent = parent
    return o


def plane(loc, w, h, m, rot=(math.pi / 2, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(location=loc, rotation=rot); o = bpy.context.object
    o.scale = (w / 2, h / 2, 1); o.data.materials.append(m); return o


# room
box((0, 0, -0.05), (12, 12, 0.1), '#C98E5A')                       # wood floor
box((0, 4, 2.5), (12, 0.2, 5), '#8FD3F5')                         # back wall
box((-4, 0, 2.5), (0.2, 12, 5), '#FFC98B')                        # side wall
box((1.6, 3.89, 2.6), (2.2, 0.05, 1.6), '#7EC8F5', m=mat('#9AD8FF', 0.2, emit=1.5))   # window (sky)
for x in (0.5, 2.7):
    box((x, 3.86, 2.6), (0.12, 0.1, 1.8), '#FFFFFF')
box((1.6, 3.86, 2.6), (2.3, 0.1, 0.12), '#FFFFFF')
box((-2.0, 3.85, 2.9), (1.0, 0.05, 1.3), '#FF6B6B'); box((-2.0, 3.82, 2.9), (0.8, 0.05, 1.1), '#FFE066')  # poster
# bed with a blocky roommate asleep
box((-2.2, 1.9, 0.35), (2.2, 3.4, 0.7), '#8D5A3B'); box((-2.2, 1.9, 0.78), (2.0, 3.2, 0.2), '#F2F2F2')
box((-2.2, 1.4, 0.95), (2.05, 2.3, 0.22), '#5DADE2', bevel=0.06)                     # blanket
box((-2.2, 3.1, 0.98), (1.0, 0.6, 0.25), '#FFFFFF', bevel=0.08)                     # pillow
head = box((-2.2, 3.0, 1.35), (0.62, 0.62, 0.62), '#F1C27D', bevel=0.05)
box((-2.2, 3.0, 1.71), (0.66, 0.66, 0.16), '#3B2A20', bevel=0.03)                   # blocky hair
plane((-2.2, 2.685, 1.33), 0.56, 0.56, imgmat(f'{OUT}/face_sleepy.png', alpha=True))
for zz, xx in ((1.9, -1.9), (2.2, -1.75), (2.5, -1.55)):                               # zzz
    bpy.ops.object.text_add(location=(xx, 2.7, zz), rotation=(math.pi / 2, 0, 0)); t = bpy.context.object
    t.data.body = 'z'; t.data.size = 0.25 + (zz - 1.9) * 0.3; t.data.extrude = 0.02; t.data.materials.append(mat('#FFFFFF'))
box((-0.6, -0.3, 0.005), (2.6, 1.8, 0.01), '#F25F8C')   # rug
# desk + lamp + phone
box((1.0, 0.6, 0.75), (2.6, 1.3, 0.08), '#E9C46A', bevel=0.02)
for x in (-0.2, 2.2):
    for y in (0.05, 1.15):
        box((x, y, 0.36), (0.1, 0.1, 0.72), '#B08B4F')
box((2.0, 0.9, 0.84), (0.3, 0.3, 0.1), '#264653'); box((2.0, 0.9, 1.1), (0.06, 0.06, 0.5), '#264653')
box((1.85, 0.9, 1.38), (0.45, 0.35, 0.22), '#F4A261', bevel=0.03)
bpy.ops.object.light_add(type='POINT', location=(1.85, 0.9, 1.22)); bpy.context.object.data.energy = 25; bpy.context.object.data.color = (1, 0.8, 0.5)
phone = box((1.25, 0.45, 0.80), (0.34, 0.66, 0.03), '#1B1B1F', bevel=0.02, rot=(0, 0, 0.25))
scr = plane((1.25, 0.45, 0.817), 0.3, 0.6, imgmat(f'{OUT}/screen.png', emit=2.5), rot=(0, 0, 0.25))
bpy.ops.object.light_add(type='POINT', location=(1.25, 0.45, 0.95)); bpy.context.object.data.energy = 6; bpy.context.object.data.color = (1, 0.25, 0.2)

# Pip: rounded orange block, face decal, leaf, stubby limbs
bpy.ops.object.empty_add(location=(0.45, 0.55, 0.79)); PIP = bpy.context.object; PIP.rotation_euler = (0, 0, -0.35)
box((0, 0, 0.27), (0.5, 0.42, 0.46), '#FF8C1A', PIP, bevel=0.12)
fp = plane((0, -0.212, 0.3), 0.4, 0.4, imgmat(f'{OUT}/face_panic.png', alpha=True)); fp.parent = PIP
for sx in (-1, 1):
    box((sx * 0.29, 0, 0.27), (0.09, 0.09, 0.2), '#FF8C1A', PIP, bevel=0.03, rot=(0, sx * -0.9, 0))   # arms raised
    box((sx * 0.11, 0, 0.03), (0.11, 0.12, 0.08), '#E0700A', PIP, bevel=0.03)                     # feet
box((0, 0, 0.53), (0.025, 0.025, 0.1), '#3A7D2C', PIP)
lf = box((0.06, 0, 0.6), (0.14, 0.03, 0.07), '#6BCB3A', PIP, bevel=0.012, rot=(0, -0.5, 0))

# light + camera
bpy.ops.object.light_add(type='SUN', location=(0, 0, 5)); sun = bpy.context.object
sun.data.energy = 5.0; sun.rotation_euler = (math.radians(55), 0, math.radians(200))
bpy.ops.object.light_add(type='AREA', location=(0.8, -2.2, 2.0)); a = bpy.context.object
a.data.energy = 420; a.data.size = 2.5; a.rotation_euler = (math.radians(60), 0, 0)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = hexcol('#DDEEFF'); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.6


def cam(name, loc, look, lens, fstop):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object; sc.camera = c; c.data.lens = lens; c.data.sensor_fit = 'VERTICAL'
    bpy.ops.object.empty_add(location=look); t = bpy.context.object
    k = c.constraints.new('TRACK_TO'); k.target = t; k.track_axis = 'TRACK_NEGATIVE_Z'; k.up_axis = 'UP_Y'
    c.data.dof.use_dof = True; c.data.dof.focus_object = t; c.data.dof.aperture_fstop = fstop
    sc.render.filepath = f'{OUT}/{name}.png'; bpy.ops.render.render(write_still=True)


cam('wide', (2.35, -1.55, 1.45), (0.2, 1.3, 0.95), 26, 5.6)
cam('closeup', (0.12, -0.75, 1.16), (0.45, 0.55, 1.07), 40, 2.8)
