"""Pip: Wrapping one gift. How hard can it be? (12 s loop)."""
import math
import random
import sys

import cairo

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402
from mathutils import Vector  # noqa: E402

OUT = sys.argv[1]
K.setup()
L = K.livingroom()
tree = K.Tree()
# candy-stripe wrapping paper texture
p = f'{K.TEX}/wrap.png'
s = cairo.ImageSurface(cairo.FORMAT_RGB24, 256, 256); c = cairo.Context(s)
c.set_source_rgb(0.85, 0.1, 0.15); c.paint(); c.set_source_rgb(1, 1, 1)
for k in range(-4, 8):
    c.move_to(k * 48, 0); c.line_to(k * 48 + 24, 0); c.line_to(k * 48 + 24 + 256, 256); c.line_to(k * 48 + 256, 256); c.fill()
s.write_to_png(p)
paper_m = K.imgmat(p)
box_plain = K.box((-0.25, 0.75, 0.15), (0.4, 0.32, 0.3), '#C8A27A', bevel=0.01)
roll = K.cyl((0, 0, 0), 0.05, 0.6, m=paper_m, rot=(0, math.pi / 2, 0))
sheet = K.plane((0, 0, 0), 0.7, 0.6, paper_m, rot=(0, 0, 0))
tape_m = K.mat('#EAF6FF', 0.1, name='tape', alpha=0.55)
tape = K.cyl((0, 0, 0), 0.025, 1.0, m=tape_m, verts=4)
leaf_tape = K.box((0, 0, 0), (0.12, 0.04, 0.02), m=tape_m)
disp = K.box((0.15, 0.55, 0.06), (0.22, 0.1, 0.12), '#2A9D8F', bevel=0.02)
pipgift = K.gift((0, 0, 0), (0.6, 0.5, 0.55), '#C1121F', ribbon='#FFD23F')
bow = K.box((0, 0, 0.6), (0.2, 0.08, 0.1), '#FFD23F', pipgift, bevel=0.03)
gleaf = K.box((0.1, 0.0, 0.66), (0.12, 0.03, 0.06), '#6BCB3A', pipgift, bevel=0.01, rot=(0, -0.5, 0))
rng = random.Random(5)
conf = [(K.box((0, 0, 0), (0.04, 0.04, 0.004), rng.choice(['#FF2D95', '#FFD23F', '#34C759', '#2F7BFF'])),
         rng.uniform(-0.6, 0.6), rng.uniform(-0.4, 0.3), rng.uniform(0.6, 1.2), rng.uniform(0, 8)) for _ in range(20)]
pip = K.Pip((-0.75, 0.7, 0))
mate = K.Human((-3.0, 0.0, 0), shirt='#FF9F1C')
cam = K.Cam((0.3, -1.9, 1.45), (-0.8, 0.75, 0.62), 26, 6.0)


def update(t):
    L.level(0.85); tree.lights(True)
    face = K.step(t, [(0, 'smug'), (3.2, 'neutral'), (3.6, 'shock'), (4.0, 'angry'), (5.0, 'panic'), (6.6, 'neutral'),
                      (10.3, 'happy'), (11.2, 'smug')])
    wrapped = 6.6 <= t < 10.3
    loc = (-0.75, 0.7, 0.0); rz = 0.35; arms = (0.25, 0.25); ry = 0.0
    if t < 3.0 or t >= 11.2:
        arms = (1.2, 1.2); ry = 0.05 * math.sin(t * 3)
    if 3.0 <= t < 4.0:
        arms = (0.25, K.path(t, [(3.0, 0.5), (3.3, 1.8), (4.0, 1.2)]))
    if 4.0 <= t < 5.0:
        arms = (0.25, 1.0 + 0.8 * math.sin(t * 30)); ry = 0.08 * math.sin(t * 15)
    if 5.0 <= t < 6.6:
        rz = 0.35 + (t - 5.0) * 4.0                       # spins while the paper wraps around
    sq = K.squash(t, [3.3, 6.6, 10.4])
    pip.pose(t, loc, rz, face, ry=ry, arms=arms, squash=sq)
    if wrapped:
        K.show(pip.root, False)
    # tape gag
    on = 3.3 <= t < 4.0
    K.show(tape, on)
    if on:
        a = Vector((-0.42, 0.62, 0.3)); b = Vector((-0.25, 0.6, 0.28))
        d = b - a; tape.location = (a + b) / 2; tape.scale = (1, 1, d.length); tape.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    K.show(leaf_tape, 4.0 <= t < 6.6)
    leaf_tape.location = (-0.75, 0.7, 0.62); leaf_tape.rotation_euler = (0, 0, 0.4 + 0.2 * math.sin(t * 20))
    # roll + sheet
    K.show(roll, t < 5.0 or t >= 11.2)
    roll.location = (-1.2, 0.75, 0.05) if (t < 3.0 or t >= 11.2) else (-0.2, 0.45, 0.05)
    K.show(sheet, 5.0 <= t < 6.6)
    if 5.0 <= t < 6.6:
        u = (t - 5.0) / 1.6
        sheet.location = (-0.75, 0.7 - 0.25 * math.cos(u * 12), 0.28); sheet.rotation_euler = (math.pi / 2, 0, u * 12)
    # Pip, now a gift
    K.show(pipgift, wrapped)
    if wrapped:
        if t < 8.6:
            pipgift.location = (-0.75, 0.7, 0.0); pipgift.rotation_euler = (0, 0, 0.35 + 0.04 * math.sin(t * 25))
        elif t < 9.6:                                   # roommate picks it up and shakes it
            pipgift.location = (-1.1, 0.95, 0.95 + 0.05 * math.sin(t * 40)); pipgift.rotation_euler = (0.1 * math.sin(t * 30), 0, 0.3)
        else:
            pipgift.location = (-0.75, 0.7, 0.0); pipgift.rotation_euler = (0, 0, 0.35)
    # surprise!
    for o, dx, dy, h, spin in conf:
        vis = 10.3 <= t < 11.2
        K.show(o, vis)
        if vis:
            u = (t - 10.3) / 0.9
            o.location = (-0.75 + dx * u, 0.7 + dy * u, max(0.01, 0.6 + h * math.sin(min(1, u * 1.5) * math.pi * 0.5) - 1.4 * u * u))
            o.rotation_euler = (spin * u, spin * 0.6 * u, spin * u)
    # roommate
    if t < 8.0 or t >= 11.2:
        mloc = (-3.0, 1.3, 0); mrz = -1.2; walk = 0.0
    elif t < 8.6:
        mloc = K.lerp((-3.0, 1.3, 0), (-1.15, 1.35, 0), K.ease((t - 8.0) / 0.6)); mrz = -1.3; walk = math.sin(t * 14) * 0.5
    elif t < 10.8:
        mloc = (-1.15, 1.35, 0); mrz = 0.2; walk = 0.0
    else:
        mloc = K.lerp((-1.15, 1.35, 0), (-3.0, 1.3, 0), K.ease((t - 10.8) / 0.4)); mrz = 1.9; walk = math.sin(t * 14) * 0.5
    arm = -1.4 if 8.6 <= t < 9.7 else (-0.8 if 9.7 <= t < 10.3 else 0.0)
    mface = K.step(t, [(0, 'neutral'), (8.6, 'happy'), (10.3, 'shock'), (10.8, 'neutral')])
    mate.pose(mloc, mrz, mface, arms=(arm if arm else walk * 0.6, arm if arm else -walk * 0.6), legs=(walk, -walk))
    cam.set(loc=(0.3, -1.9, 1.45), look=(-0.8, 0.75, 0.62))


K.run(update, 12.0, OUT)
