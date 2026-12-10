"""Pip: Snooze button vs Pip (12 s loop)."""
import math
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L, lamp = K.bedroom()
blanket, pillow = K.bed_props()
pip = K.Pip((-2.2, 2.5, 0.88))
cover = K.box((-2.2, 2.42, 1.0), (0.75, 0.5, 0.2), '#FFD166', bevel=0.05)
K.box((-0.75, 3.1, 0.3), (0.5, 0.45, 0.6), '#B08B4F', bevel=0.02)
sky = K.mat('#9AD8FF', 0.2, emit=1.5, name='skyswap')
K.box((1.6, 3.87, 2.6), (2.2, 0.05, 1.6), m=sky)


def clock(parent=None):
    c = K.empty((0, 0, 0), parent)
    K.box((0, 0, 0.12), (0.26, 0.12, 0.2), '#E63946', c, bevel=0.03)
    for sx in (-1, 1):
        K.sphere((sx * 0.09, 0, 0.26), 0.05, '#FFD23F', c)
        K.box((sx * 0.09, 0, 0.01), (0.03, 0.06, 0.03), '#333333', c)
    K.box((0, -0.061, 0.12), (0.2, 0.005, 0.11), '#101418', c)
    txt = K.text3d('7:00', (0, -0.066, 0.12), 0.07, m=K.mat('#FF5A5A', 0.3, emit=4, name='clockdigits'), parent=c)
    return c, txt


clocks = [clock() for _ in range(5)]
SPOTS = [(-0.75, 3.05, 0.6), (-1.15, 2.0, 0.97), (-2.95, 2.3, 0.97), (-1.6, 3.0, 0.97), (-2.6, 1.6, 1.07)]
cam = K.Cam((-1.5, -0.35, 2.45), (-1.5, 2.8, 0.95), 24, 5.6)
throw = K.box((0, 0, 0), (0.35, 0.22, 0.12), '#FFFFFF', bevel=0.05)


def update(t):
    night = 9.6 <= t < 11.0
    L.level(0.3 if night else 0.9)
    K.emit(sky, 0.15 if night else 1.5)
    ringing = (t < 1.4) or (3.0 <= t < 8.4) or t >= 11.0
    n_clocks = 1 if t < 4.6 or t >= 11.0 else (2 if t < 6.0 else 5)
    for i, (c, txt) in enumerate(clocks):
        vis = i < n_clocks
        K.show(c, vis)
        if not vis:
            continue
        x, y, z = SPOTS[i]
        jig = 0.03 * math.sin(t * 70 + i) if ringing else 0.0
        hopz = abs(0.06 * math.sin(t * 18 + i)) if ringing and n_clocks > 1 else 0.0
        big = 1.5 if (i == 0 and 3.0 <= t < 3.6) else 1.0
        if i == 0 and 3.6 <= t < 4.6:            # knocked off by the pillow
            u = K.ease((t - 3.6) / 0.3)
            c.location = K.lerp((x, y, z), (x + 0.35, y + 0.1, 0.0), u); c.rotation_euler = (0, 1.5 * u, 0)
        else:
            c.location = (x + jig, y, z + hopz); c.rotation_euler = (0, 0, -0.4 + jig * 3)
        c.scale = (big, big, big)
        txt.data.body = K.step(t, [(0, '7:00'), (1.4, '7:05'), (3.0, '7:10'), (6.0, '7:15'), (9.6, '11:59'), (11.0, '7:00')])
    # pillow throw
    K.show(throw, 3.3 <= t < 4.6)
    if 3.3 <= t < 4.6:
        u = min(1.0, (t - 3.3) / 0.3)
        throw.location = K.lerp((-2.1, 2.4, 1.3), (-0.75, 3.05, 0.75), u); throw.location = (throw.location[0], throw.location[1], throw.location[2] + 0.3 * math.sin(u * math.pi))
        throw.rotation_euler = (u * 4, 0, u * 2)
        if t > 3.6:
            throw.location = (-0.55, 2.9, 0.06); throw.rotation_euler = (0, 0, 0.6)
    # Pip
    face = K.step(t, [(0, 'sleepy'), (0.9, 'angry'), (1.6, 'sleepy'), (3.0, 'shock'), (3.3, 'angry'), (4.6, 'panic'),
                      (6.0, 'shock'), (6.4, 'angry'), (8.4, 'sleepy'), (9.6, 'happy'), (10.4, 'shock'), (11.0, 'sleepy')])
    base = (-2.2, 2.5, 0.88); loc = base; arms = (0.25, 0.25); rz = 0.0; hide = False
    if 1.0 <= t < 1.5:
        arms = (0.25, 2.5); rz = -0.6                       # slaps snooze (reaches right)
    if 3.2 <= t < 3.6:
        arms = (2.8, 2.8); loc = (base[0], base[1], 0.98)    # throws the pillow
    if 5.0 <= t < 6.0:
        hide = True                                         # hides under the blanket
    if 6.3 <= t < 8.4:                                      # whack-a-clock
        k = int((t - 6.3) / 0.42) % 4
        loc = ((-1.35, -2.75, -1.75, -2.45)[k], (2.2, 2.3, 2.75, 1.85)[k], 0.98 + K.hop((t - 6.3) % 0.42, 0, 0.42, 0.2))
        arms = (2.6, 2.6) if (t - 6.3) % 0.42 < 0.15 else (0.8, 0.8); rz = 0.3 * math.sin(t * 7)
    if 10.4 <= t < 11.0:
        loc = (base[0], base[1], 0.88 + K.hop(t, 10.4, 0.4, 0.3))
    sq = K.squash(t, [1.3, 3.4] + [6.3 + 0.42 * k for k in range(5)] + [10.7])
    pip.pose(t, loc, rz, face, arms=arms, squash=sq)
    if hide:
        K.show(pip.root, False)
    cover.location = (-2.2, 2.42, 1.0) if not hide else (-2.2, 2.45, 1.05)
    cover.scale = (1, 1, 1) if not hide else (1.2, 1.4, 1.9)
    cover.rotation_euler = (0, 0, 0.02 * math.sin(t * 40) if hide else 0)
    sh = K.shake(t, 3.0, 3.6, 0.01) + K.shake(t, 6.0, 8.4, 0.008)
    cam.set(loc=(-1.5 + sh, -0.35, 2.45 + sh), look=(-1.5, 2.8, 0.95))


K.run(update, 12.0, OUT)
