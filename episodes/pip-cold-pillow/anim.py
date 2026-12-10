"""Pip: Looking for the cold side of the pillow (12 s loop)."""
import math
import random
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L, lamp = K.bedroom()
blanket = K.box((-2.2, 1.4, 0.95), (2.05, 2.3, 0.22), '#5DADE2', bevel=0.06)
pillow = K.empty((-2.2, 3.05, 1.0))
K.box((0, 0, 0), (1.0, 0.55, 0.22), '#FFFFFF', pillow, bevel=0.08)
K.box((0, 0, -0.112), (0.8, 0.4, 0.005), '#BDE7FF', pillow)        # the "cold side" mark underneath
icepillow = K.box((-2.2, 3.05, 1.0), (1.0, 0.55, 0.24), m=K.mat('#BFEFFF', 0.05, name='icep', alpha=0.6), bevel=0.06)
pip = K.Pip((-2.2, 2.55, 0.88))
rng = random.Random(8)
snow = [(K.sphere((0, 0, 0), 0.02, '#FFFFFF', seg=8), rng.uniform(0, 1), rng.uniform(-0.6, 0.6), rng.uniform(-0.3, 0.4)) for _ in range(40)]
sweat = [K.sphere((0, 0, 0), 0.025, '#7CC6FE', seg=8) for _ in range(3)]
steam = [K.sphere((0, 0, 0), 0.07, m=K.mat('#FFFFFF', 1.0, name='steam2', alpha=0.6)) for _ in range(5)]
cam = K.Cam((-0.6, -0.5, 1.85), (-2.15, 2.75, 1.1), 34, 5.6)
FLIPS = [1.0, 3.0, 3.5, 3.9, 4.2, 4.45, 9.8]


def update(t):
    night = True
    L.level(0.45)
    # temperature: +1 hot (red), -1 cold (blue)
    temp = K.path(t, [(0, 1.0), (1.0, 1.0), (1.15, -0.6), (1.6, -0.6), (2.2, 1.0), (5.2, 1.0), (6.6, -1.0), (8.6, -1.0),
                      (9.2, 1.0), (9.8, 1.0), (10.1, -0.3), (11.0, -0.3), (11.6, 1.0)])
    bc = pip.body_m.node_tree.nodes['Principled BSDF'].inputs['Base Color']
    o, hot, cold = K.hexcol('#FF8C1A'), K.hexcol('#FF3B1F'), K.hexcol('#CFEFFF')
    tgt, k = (hot, temp) if temp >= 0 else (cold, -temp)
    bc.default_value = tuple(a + (b - a) * k for a, b in zip(o, tgt))
    # pillow flips
    ang = 0.0
    for i, f in enumerate(FLIPS):
        if t >= f:
            ang = (i + 1) * math.pi + (0 if t >= f + 0.2 else -math.pi * (1 - (t - f) / 0.2))
    pillow.rotation_euler = (ang, 0, 0)
    pillow.location = (-2.2, 3.05, 1.0 + (0.25 * math.sin(min(1, (t - max([f for f in FLIPS if f <= t] or [-9])) / 0.2) * math.pi)
                                          if any(f <= t < f + 0.2 for f in FLIPS) else 0))
    ice = 9.8 <= t < 11.4
    K.show(pillow, not ice); K.show(icepillow, ice)
    face = K.step(t, [(0, 'panic'), (1.15, 'happy'), (2.2, 'angry'), (3.0, 'angry'), (5.0, 'smug'), (6.0, 'shock'),
                      (6.6, 'panic'), (8.6, 'happy'), (9.2, 'shock'), (9.8, 'smug'), (10.2, 'sleepy'), (11.4, 'panic')])
    loc = (-2.2, 2.55, 0.88); rz = 0.0; arms = (0.25, 0.25); ry = 0.0; rx = 0.0
    for f in FLIPS:
        if f - 0.1 <= t < f + 0.2:
            arms = (2.4, 2.4)
    if temp < -0.5:
        ry = 0.05 * math.sin(t * 60)                     # shivering
    if 10.2 <= t < 11.4:                                 # flops onto the ice pillow, blissful
        loc = (-2.2, 2.75, 1.0); rx = 0.9
    sq = K.squash(t, FLIPS + [10.2])
    pip.pose(t, loc, rz, face, rx=rx, ry=ry, arms=arms, squash=sq)
    # blanket: pulled up at 8.6, kicked off when hot again
    blanket.location = (-2.2, 1.4 + (0.8 if 8.6 <= t < 9.8 else 0), 0.95 + (0.12 if 8.6 <= t < 9.8 else 0))
    # sweat when hot
    for i, s in enumerate(sweat):
        on = temp > 0.6
        K.show(s, on)
        if on:
            u = (t * 1.5 + i * 0.33) % 1.0
            s.location = (-2.2 + (i - 1) * 0.22, 2.36, 0.88 + 0.5 - 0.45 * u)
    # snow blowing in from the window side
    for sn, ph, dy, dz in snow:
        on = 5.0 <= t < 8.6
        K.show(sn, on)
        if on:
            u = ((t - 5.0) * 0.9 + ph) % 1.0
            sn.location = (0.6 - 3.0 * u, 3.3 + dy - 0.6 * u, 2.0 + dz - 0.9 * u + 0.1 * math.sin(u * 20 + ph * 9))
    # steam when he overheats under the blanket
    for i, s in enumerate(steam):
        on = 9.2 <= t < 9.9
        K.show(s, on)
        if on:
            u = ((t - 9.2) * 1.2 + i * 0.2) % 1.0
            s.location = (-2.2 + 0.1 * math.sin(i * 2), 2.5, 1.45 + u * 0.6); sc = 0.6 + u; s.scale = (sc, sc, sc)
    sh = K.shake(t, 6.6, 8.6, 0.006)
    cam.set(loc=(-0.6 + sh, -0.5, 1.85), look=(-2.15, 2.75, 1.1))


K.run(update, 12.0, OUT)
