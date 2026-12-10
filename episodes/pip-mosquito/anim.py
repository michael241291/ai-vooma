"""Pip: One mosquito ruins the whole night (12 s loop)."""
import math
import os
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else sys.argv[1]
K.setup()
L, lamp = K.bedroom()
blanket, pillow = K.bed_props()
pip = K.Pip((-2.2, 2.5, 0.88))
cover = K.box((0, 0, 0), (0.75, 0.5, 0.2), '#FFD166', bevel=0.05)          # Pip's own little blanket
# nightstand + bedside lamp (gets knocked over)
K.box((-0.75, 3.1, 0.3), (0.5, 0.45, 0.6), '#B08B4F', bevel=0.02)
blamp = K.empty((-0.75, 3.1, 0.6))
K.cyl((0, 0, 0.15), 0.04, 0.3, '#264653', blamp); shade_m = K.mat('#FFE8A3', 0.5, emit=2.0, name='bshade')
K.cone((0, 0, 0.38), 0.18, 0.1, 0.2, m=shade_m, parent=blamp)
bl_light = K.point((-0.75, 3.0, 1.05), 18, (1, 0.85, 0.6))
glass = K.cyl((-0.65, 3.0, 0.68), 0.08, 0.16, m=K.mat('#CFEFFF', 0.05, name='glass', alpha=0.35), verts=20)
# box fan on the floor
fan = K.empty((-0.55, 2.15, 0)); K.box((0, 0, 0.45), (0.8, 0.2, 0.9), '#E8EEF3', fan, bevel=0.03)
rotor = K.empty((0, -0.11, 0.45), fan)
for k in range(4):
    K.box((0.17 * math.cos(k * math.pi / 2), 0, 0.17 * math.sin(k * math.pi / 2)), (0.3, 0.02, 0.12), '#7FB3D5', rotor,
          rot=(0, -k * math.pi / 2, 0))
fan.rotation_euler = (0, 0, -1.57)
# swatter
swat = K.empty((0, 0, 0)); K.cyl((0, 0, 0.18), 0.015, 0.36, '#FF3B30', swat); K.box((0, 0, 0.45), (0.22, 0.02, 0.2), '#FF6B6B', swat)


def bug(loc):
    o = K.empty(loc)
    K.sphere((0, 0, 0), 0.03, '#2B2B2B', o, scale=(1, 1.6, 1))
    w = [K.box((s * 0.04, 0, 0.02), (0.06, 0.03, 0.005), m=K.mat('#FFFFFF', 0.2, name='wing', alpha=0.5), parent=o) for s in (-1, 1)]
    return o, w


mos, wings = bug((0, 0, 0))
mos2, wings2 = bug((0, 0, 0))
moon = K.point((-1.2, 1.2, 2.2), 0, (0.6, 0.7, 1.0))
cam = K.Cam((0.1, -0.9, 1.9), (-1.7, 2.3, 1.1), 30, 5.6)
glassL = K.point((-0.75, 2.7, 1.0), 0, (1, 0.95, 0.85))
cu = K.Cam((-0.6, 2.45, 0.85), (-0.65, 3.0, 0.7), 45, 2.8)
HEAD = (-2.2, 2.3, 1.2)


def update(t):
    night = 0.35
    lamp.data.energy = 0
    # --- lights: dim night, lamp knocked at 3.75 ---
    lamp_on = t < 3.75 or t >= 11.6
    L.level(night if t < 10.4 else 0.15)
    bl_light.data.energy = 18 if (t < 3.75) else 0
    K.emit(shade_m, 2.0 if t < 3.75 else 0)
    moon.data.energy = 120
    blamp.rotation_euler = (0, K.path(t, [(3.7, 0.0), (3.95, 1.4)]) if t >= 3.7 else 0.0, 0)
    blamp.location = (-0.75 + (0.25 if t >= 3.95 else 0), 3.1, 0.6 - (0.05 if t >= 3.95 else 0))
    # --- Pip ---
    face = K.step(t, [(0, 'sleepy'), (1.35, 'shock'), (1.75, 'angry'), (3.0, 'smug'), (3.9, 'shock'), (4.4, 'angry'),
                      (5.75, 'shock'), (6.3, 'smug'), (6.9, 'panic'), (8.8, 'smug'), (9.4, 'happy'), (10.3, 'sleepy'),
                      (11.55, 'shock')])
    base = (-2.2, 2.5, 0.88)
    loc = base; rz = 0.0; rx = 0.0; arms = (0.25, 0.25); sq = K.squash(t, [1.75, 4.95, 5.6, 9.35])
    if 1.6 <= t < 1.9:          # slaps own cheek
        arms = (2.6, 0.25)
    if 3.0 <= t < 6.3:          # stands on the bed
        loc = (-2.0, 2.2, 0.98 + K.hop(t, 3.0, 0.3, 0.15) + K.hop(t, 4.55, 0.5, 0.7))
        rz = K.path(t, [(3.0, 0.0), (3.4, 0.6), (4.4, 0.6), (4.5, 0.0)])
        if 3.4 <= t < 3.9:
            arms = (0.25, -K.path(t, [(3.4, 0.0), (3.75, 2.6), (3.9, 2.0)]))
        if 4.55 <= t < 5.05:    # mid-air clap
            arms = (2.0, 2.0) if t < 4.85 else (1.2, 1.2)
        if 5.05 <= t < 5.6:     # falls face-down on the bed
            rx = K.path(t, [(5.05, 0.0), (5.4, 1.4)])
        if t >= 5.6:
            rx = 1.4 if t < 5.95 else K.path(t, [(5.95, 1.4), (6.25, 0.0)])
    if 6.3 <= t < 8.8:          # fan time: Pip clings on, flapping
        loc = (-2.0 + 0.04 * math.sin(t * 40), 2.4, 0.98)
        rz = 0.3; arms = (2.9, 2.9); rx = -0.25 + 0.08 * math.sin(t * 30)
    if 8.8 <= t < 9.8:          # traps it with the glass on the nightstand
        loc = K.path(t, [(8.8, (-2.0, 2.4, 0.98)), (9.1, (-1.05, 2.95, 0.6))])
        loc = (loc[0], loc[1], loc[2] + K.hop(t, 8.8, 0.3, 0.4)); rz = -0.6; arms = (0.25, 2.4 if t >= 9.2 else 0.25)
    if t >= 9.8:
        loc = base
    pip.pose(t, loc, rz, face, rx=rx, arms=arms, squash=sq, leaf=(-0.9 if 6.3 <= t < 8.8 else None))
    cover.location = (-2.2, 2.42, 1.0) if (t < 3.0 or t >= 9.8) else (-1.6, 1.6, 0.05)
    cover.rotation_euler = (0, 0, 0) if (t < 3.0 or t >= 9.8) else (0.3, 0.2, 1.2)
    # blanket + pillow blown by the fan
    if 6.6 <= t < 9.8:
        u = K.ease((t - 6.6) / 1.2)
        blanket.location = K.lerp((-2.2, 1.4, 0.95), (-3.2, 2.6, 2.2), u); blanket.rotation_euler = (0.5 * u, 0.8 * u, 0.3 * u)
        pillow.location = K.lerp((-2.2, 3.1, 0.98), (-3.3, 3.4, 2.9), u); pillow.rotation_euler = (1.2 * u, 0.4 * u, 0)
    else:
        blanket.location = (-2.2, 1.4, 0.95); blanket.rotation_euler = (0, 0, 0)
        pillow.location = (-2.2, 3.1, 0.98); pillow.rotation_euler = (0, 0, 0)
    rotor.rotation_euler = (0, t * 40 if 6.4 <= t < 8.8 else 0, 0)
    # swatter in Pip's right hand during the swing
    K.show(swat, 3.2 <= t < 4.5)
    if 3.2 <= t < 4.5:
        swat.location = (loc[0] + 0.35, loc[1] - 0.05, loc[2] + 0.35); swat.rotation_euler = (0, -arms[1] + 0.3, 0)
    # --- mosquito ---
    if t < 3.0 or 9.8 <= t:
        p = (HEAD[0] + 0.35 * math.cos(t * 3.1), HEAD[1] - 0.25 + 0.15 * math.sin(t * 4.3), HEAD[2] + 0.12 * math.sin(t * 5.7))
    elif t < 6.4:
        p = (-1.5 + 0.5 * math.cos(t * 2.3), 2.1 + 0.2 * math.sin(t * 3.1), 1.7 + 0.15 * math.sin(t * 4.7))
    elif t < 8.8:               # riding the fan, relaxed
        p = (-0.68, 2.15, 0.66)
    else:
        p = (-0.65, 3.0, 0.66)  # under the glass
    if t >= 9.8:
        p = (-0.68, 3.0, 0.66)
    mos.location = p; mos.rotation_euler = (0, 0, t * 2)
    flap = 0.6 * math.sin(t * 160)
    for i, w in enumerate(wings):
        w.rotation_euler = (0, flap * (1 if i else -1), 0)
    K.show(mos2, t >= 11.3)
    mos2.location = (-0.62, 3.0, 0.68 + 0.02 * math.sin(t * 20))
    for i, w in enumerate(wings2):
        w.rotation_euler = (0, flap * (1 if i else -1), 0)
    glass.location = (-0.65, 3.0, 0.68) if t >= 9.3 else (-0.85, 3.25, 0.68)
    # --- cameras ---
    if t < 10.9:
        sh = K.shake(t, 3.75, 4.1, 0.03) + K.shake(t, 5.55, 5.8, 0.02) + 0.015 * math.sin(t * 25) * (6.4 <= t < 8.8)
        cam.set(loc=(0.1 + sh, -0.9, 1.9 + sh), look=(-1.7, 2.3, 1.05))
    else:
        cu.set()
    glassL.data.energy = 25 if t >= 10.9 else 0


K.run(update, 12.0, OUT)
