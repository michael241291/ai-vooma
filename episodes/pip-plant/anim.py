"""Pip: Trying to keep one plant alive (12 s loop)."""
import math
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402
from mathutils import Vector  # noqa: E402

OUT = sys.argv[1]
K.setup()
L, lamp = K.bedroom()
Z = K.DESK_Z
plant = K.empty((0.65, 0.65, Z))
K.cyl((0, 0, 0.1), 0.12, 0.2, '#C8553D', plant); K.cyl((0, 0, 0.2), 0.11, 0.01, '#5B3A29', plant)
stem = K.cyl((0, 0, 0.35), 0.015, 0.3, '#3A7D2C', plant)
head = K.empty((0, 0, 0.5), plant)
leaves = []
for k in range(5):
    piv = K.empty((0, 0, 0), head); piv.rotation_euler = (0, 0, k * 2 * math.pi / 5)
    lf = K.sphere((0.1, 0, 0), 0.1, '#5BBF3A', piv, scale=(1.0, 0.45, 0.12))
    leaves.append(piv)
flower = K.sphere((0, 0, 0.05), 0.06, '#FF5DA2', head)
can = K.empty((0, 0, 0))
K.cyl((0, 0, 0.09), 0.08, 0.18, '#4D96FF', can); K.cyl((0.12, 0, 0.14), 0.012, 0.18, '#4D96FF', can, rot=(0, 1.0, 0))
bucket = K.empty((0, 0, 0)); K.cone((0, 0, 0.12), 0.13, 0.16, 0.24, '#9AA5B1', bucket)
water_m = K.mat('#7CC6FE', 0.05, name='water', alpha=0.5)
stream = K.cyl((0, 0, 0), 0.02, 1.0, m=water_m, verts=10)
splash = [K.sphere((0, 0, 0), 0.03, m=water_m) for _ in range(6)]
pip = K.Pip((1.2, 0.55, Z))
cam = K.Cam((1.05, -1.75, 1.5), (0.85, 0.6, 1.1), 26, 6.0)


def beam(a, b, r=1.0):
    a = Vector(a); b = Vector(b); d = b - a
    stream.location = (a + b) / 2; stream.scale = (r, r, max(0.01, d.length)); stream.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()


def update(t):
    L.level(1.0); lamp.data.energy = 25
    # plant size and droop over time
    size = K.path(t, [(0, 1.0), (3.2, 1.0), (3.6, 1.25), (4.6, 1.25), (5.0, 1.8), (5.9, 1.8), (6.5, 4.6), (11.0, 4.6), (11.25, 1.0)])
    droop = K.path(t, [(0, 1.1), (3.3, 1.1), (3.6, 0.1), (11.0, 0.1), (11.25, 1.1)])
    base = min(size, 1.8); g = size / base
    plant.scale = (base, base, base)
    stem.scale = (1, 1, g); stem.location = (0, 0, 0.2 + 0.15 * g)
    head.location = (0, 0, 0.2 + 0.3 * g); hs = g ** 0.8; head.scale = (hs, hs, hs)
    sway = 0.06 * math.sin(t * 2.5)
    for k, p in enumerate(leaves):
        p.rotation_euler = (0, droop + sway * (1 if k % 2 else -1), k * 2 * math.pi / 5)
    K.show(flower, 6.5 <= t < 11.0)
    # tools
    pour_can = 3.0 <= t < 4.8
    pour_bucket = 5.4 <= t < 6.3
    K.show(can, pour_can or 8.6 <= t < 10.6)
    K.show(bucket, pour_bucket)
    K.show(stream, pour_can or pour_bucket or 8.9 <= t < 10.4)
    face = K.step(t, [(0, 'neutral'), (0.6, 'panic'), (3.0, 'smug'), (3.7, 'happy'), (5.4, 'smug'), (6.4, 'shock'),
                      (7.4, 'panic'), (8.9, 'shock'), (9.6, 'happy'), (11.25, 'panic')])
    loc = (1.2, 0.55, Z); rz = -0.4; arms = (0.25, 0.25); leaf = None
    if pour_can:
        loc = (0.98, 0.55, Z); arms = (0.25, 1.8)
        can.location = (0.86, 0.5, Z + 0.42); can.rotation_euler = (0, 0.9, 3.14)
        beam((0.74, 0.5, Z + 0.5), (0.68, 0.62, Z + 0.25 * size))
    if pour_bucket:
        loc = (1.0, 0.55, Z); arms = (2.9, 2.9)
        bucket.location = (0.9, 0.55, Z + 0.62); bucket.rotation_euler = (0, 2.2, 0)
        beam((0.8, 0.55, Z + 0.62), (0.66, 0.64, Z + 0.3), 3.0)
    if 7.4 <= t < 11.0:                       # the giant plant scoops Pip up with a leaf
        lift = K.path(t, [(7.4, 0.0), (8.0, 1.0)])
        loc = K.lerp((1.2, 0.55, Z), (0.95, 0.45, Z + 1.55), lift); rz = -0.2
        if t >= 10.7:
            loc = K.path(t, [(10.7, (0.95, 0.45, Z + 1.55)), (11.2, (1.2, 0.55, Z))])
    if 8.6 <= t < 10.6:                       # ...and waters Pip
        can.location = (0.7, 0.35, Z + 2.25); can.rotation_euler = (0, 0.9, 0.3)
        if 8.9 <= t < 10.4:
            beam((0.82, 0.33, Z + 2.25), (0.95, 0.45, Z + 2.07))
    sq = K.squash(t, [3.6, 6.5, 8.0, 11.2])
    leaf = (-0.9 if 9.0 <= t < 10.4 else None)
    pip.pose(t, loc, rz, face, arms=arms, squash=sq, leaf=leaf)
    pip.leaf.scale = (1, 1, 1) if not (9.4 <= t < 11.0) else (1.8, 1.8, 1.8)
    for i, s in enumerate(splash):
        on = pour_bucket or (8.9 <= t < 10.4)
        K.show(s, on)
        if on:
            base = (0.66, 0.64, Z + 0.3) if pour_bucket else (0.95, 0.45, Z + 2.07)
            a = t * 9 + i * 1.1
            s.location = (base[0] + 0.15 * math.cos(a), base[1] + 0.1 * math.sin(a), base[2] + 0.08 * abs(math.sin(a * 1.7)))
    up = K.path(t, [(6.0, 0.0), (7.2, 1.0), (11.0, 1.0), (11.2, 0.0)])
    sh = K.shake(t, 6.3, 6.7, 0.02)
    cam.set(loc=(1.05 + sh, -1.75 - 0.7 * up, 1.5 + 0.7 * up), look=(0.85, 0.6, 1.1 + 0.8 * up))


K.run(update, 12.0, OUT)
