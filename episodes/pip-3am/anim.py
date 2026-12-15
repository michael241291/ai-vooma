"""Pip: trying to sleep at 3 AM, intrusive thoughts pop up (9 s loop)."""
import math
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L, lamp = K.bedroom()
blanket, pillow = K.bed_props()
lamp.data.energy = 0
moon = K.point((-1.2, 1.2, 2.6), 60, (0.55, 0.65, 1.0))
pip = K.Pip((-2.2, 2.5, 0.88))
cover = K.box((-2.2, 2.3, 1.0), (0.75, 0.6, 0.2), '#5DADE2', bevel=0.05)
K.box((-1.0, 3.1, 0.3), (0.5, 0.45, 0.6), '#B08B4F')
clk = K.empty((-1.0, 3.0, 0.6))
K.box((0, 0, 0.12), (0.34, 0.14, 0.22), '#1B1B1B', clk, bevel=0.03)
K.text3d('3:00', (0, -0.075, 0.12), 0.11, m=K.mat('#FF3B30', 0.3, emit=6, name='clk3'), parent=clk)
INK = K.mat('#14213D', 0.5, name='ink')
PAPER = K.mat('#FFFFFF', 0.4, emit=0.6, name='paper')


def bubble(text, loc):
    b = K.empty(loc)
    lines = text.split('|')
    w = 0.068 * max(len(x) for x in lines) + 0.25; h = 0.2 + 0.16 * len(lines)
    K.box((0, 0, 0), (w, 0.04, h), parent=b, m=PAPER, bevel=0.06)
    for i, (dx, dz, r) in enumerate(((-0.2, -0.3, 0.06), (-0.28, -0.42, 0.04))):
        K.sphere((dx, 0, dz), r, parent=b, m=PAPER)
    for i, ln in enumerate(lines):
        K.text3d(ln, (0, -0.03, 0.08 * (len(lines) - 1) - 0.16 * i - 0.04), 0.13, m=INK, parent=b)
    return b


B = [(0.0, 1.8, bubble('Did I lock|the door?', (-1.95, 2.2, 1.95))),
     (2.2, 4.2, bubble('That thing I|said in 2014', (-1.95, 2.2, 1.95))),
     (4.4, 6.0, bubble('Do fish get|thirsty?', (-1.95, 2.2, 1.95)))]
Z = [K.text3d('z', (0, 0, 0), 0.16, m=K.mat('#FFFFFF', 0.4, emit=3, name=f'z{i}')) for i in range(3)]
cam = K.Cam((-1.85, -0.1, 2.4), (-1.85, 2.6, 1.2), 26, 5.6)


def update(t):
    L.level(0.28)
    for t0, t1, b in B:
        vis = t0 <= t < t1
        K.show(b, vis)
        if vis:
            s = K.ease((t - t0) / 0.18) * (1 - K.ease((t - (t1 - 0.15)) / 0.15))
            s = s * (1 + 0.12 * math.sin(min(1, (t - t0) / 0.3) * math.pi))
            b.scale = (s, s, s)
    face = K.step(t, [(0, 'shock'), (1.8, 'neutral'), (2.2, 'panic'), (4.4, 'shock'), (6.0, 'sleepy'), (8.3, 'shock')])
    base = (-2.2, 2.5, 0.88); loc = base; arms = (0.25, 0.25); hide = False
    sit = 0.0
    if t < 1.6 or t >= 8.3:
        sit = 0.12
    if 4.4 <= t < 5.8:
        sit = 0.16; arms = (1.5, 1.5)
    if 2.9 <= t < 4.4:
        hide = True
    loc = (base[0], base[1], base[2] + sit + K.hop(t, 8.3, 0.25, 0.12) + K.hop(t, 4.4, 0.3, 0.2))
    sq = K.squash(t, [0.05, 2.25, 4.45, 8.3])
    rz = 0.06 * math.sin(t * 30) if 2.2 <= t < 2.9 else 0.0
    pip.pose(t, loc, rz, face, arms=arms, squash=sq)
    if hide:
        K.show(pip.root, False)
    cover.location = (-2.2, 2.3, 1.0) if not hide else (-2.2, 2.4, 1.08)
    cover.scale = (1, 1, 1) if not hide else (1.15, 1.4, 1.9)
    cover.rotation_euler = (0, 0, 0.03 * math.sin(t * 35) if hide else 0)
    for i, z in enumerate(Z):
        tz = t - 6.3 - i * 0.55
        vis = 0 <= tz < 1.6 and t < 8.3
        K.show(z, vis)
        if vis:
            z.location = (-2.0 + 0.25 * tz + 0.05 * math.sin(tz * 6), 2.3, 1.55 + 0.35 * tz); s = 0.6 + 0.4 * tz
            z.scale = (s, s, s)
    sh = K.shake(t, 0.0, 0.25, 0.012) + K.shake(t, 2.2, 2.5, 0.012) + K.shake(t, 4.4, 4.7, 0.012) + K.shake(t, 8.3, 8.55, 0.012)
    cam.set(loc=(-1.85 + sh, -0.1, 2.4 + sh), look=(-1.85, 2.6, 1.2))


K.run(update, 9.0, OUT)
