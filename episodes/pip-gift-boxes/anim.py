"""Pip: The gift that keeps on giving boxes (12 s loop)."""
import math
import random
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L = K.livingroom()
tree = K.Tree()
for i, (x, y, c) in enumerate(((-2.4, 1.2, '#2F7BFF'), (-1.5, 1.1, '#FF2D95'), (-2.0, 0.8, '#34C759'))):
    K.gift((x, y, 0), (0.35, 0.3, 0.28), c)
pip = K.Pip((-0.9, 0.9, 0))


def giftbox(size, col, ribbon='#FFD23F'):
    root = K.empty((0, 0, 0))
    K.box((0, 0, size * 0.42), (size, size, size * 0.84), col, root, bevel=0.01)
    K.box((0, 0, size * 0.42), (size + 0.005, size * 0.14, size * 0.845), ribbon, root)
    lid = K.empty((0, 0, size * 0.84), root)
    K.box((0, 0, size * 0.08), (size * 1.06, size * 1.06, size * 0.16), col, lid, bevel=0.01)
    K.box((0, 0, size * 0.08), (size * 1.07, size * 0.15, size * 0.165), ribbon, lid)
    K.box((0, 0, size * 0.2), (size * 0.3, size * 0.1, size * 0.14), ribbon, lid, bevel=0.02)
    return root, lid


SIZES = [(0.5, '#E63946'), (0.34, '#2A9D8F'), (0.22, '#3A86FF'), (0.12, '#FFB703')]
boxes = [giftbox(s, c) for s, c in SIZES]
huge, huge_lid = giftbox(0.5, '#E63946')
OPEN = [3.0, 4.6, 6.0, 7.4]
rng = random.Random(4)
scraps = []
for i in range(16):
    c = rng.choice(['#E63946', '#2A9D8F', '#3A86FF', '#FFB703', '#FF2D95'])
    o = K.box((0, 0, 0), (0.12, 0.09, 0.005), c)
    scraps.append((o, OPEN[i % 4], rng.uniform(-0.6, 0.6), rng.uniform(-0.4, 0.3), rng.uniform(0, 6)))
cam = K.Cam((0.55, -1.35, 1.05), (-0.95, 0.75, 0.38), 30, 4.0)
BOX_AT = (-0.45, 0.6, 0.0)


def update(t):
    L.level(0.85); tree.lights(True)
    # --- boxes: each opens, the next pops out of it ---
    for i, (root, lid) in enumerate(boxes):
        size = SIZES[i][0]
        appear = 0.0 if i == 0 else OPEN[i - 1] + 0.15
        gone = OPEN[i] + 0.9
        vis = appear <= t < gone
        K.show(root, vis)
        if not vis:
            continue
        rise = K.hop(t, appear, 0.45, 0.45) if i else 0.0
        shake_ = 0.04 * math.sin(t * 50) if (i == 0 and 0.4 <= t < 1.6) or (OPEN[i] - 0.5 <= t < OPEN[i]) else 0.0
        side = (0.0 if t < OPEN[i] else -0.45 * K.ease((t - OPEN[i] - 0.2) / 0.5))
        root.location = (BOX_AT[0] + side + shake_, BOX_AT[1], BOX_AT[2] + rise)
        if i == 0 and t < 2.6:   # Pip holds it up and shakes it
            root.location = (BOX_AT[0] + shake_, BOX_AT[1] - 0.05, 0.25 + 0.05 * math.sin(t * 30) * (0.4 <= t < 1.6))
        if t >= OPEN[i]:
            u = min(1.0, (t - OPEN[i]) / 0.5)
            lid.location = (0.5 * u, -0.2 * u, size * 0.84 + 0.8 * math.sin(u * math.pi) * size + 0.0)
            lid.rotation_euler = (u * 2.5, u * 1.5, 0)
        else:
            lid.location = (0, 0, size * 0.84); lid.rotation_euler = (0, 0, 0)
    # --- the impossible huge box springs out of the tiny one ---
    hv = t >= 8.6
    K.show(huge, hv)
    if hv:
        s = K.path(t, [(8.6, 0.24), (8.85, 2.4), (9.0, 2.0), (10.8, 2.0), (11.05, 1.0)])
        huge.scale = (s, s, s); huge.location = (BOX_AT[0], BOX_AT[1] + 0.1, 0)
        if t >= 11.2:
            huge.location = (BOX_AT[0], BOX_AT[1] - 0.05, 0.25 + 0.05 * math.sin(t * 30))
    # --- scraps of wrapping paper ---
    for o, t0, dx, dy, spin in scraps:
        if t < t0 or t >= 11.15:
            K.show(o, False); continue
        K.show(o, True)
        u = min(1.0, (t - t0) / 0.8)
        o.location = (BOX_AT[0] + dx * u, BOX_AT[1] + dy * u, max(0.01, 0.9 * math.sin(u * math.pi) * (1 - u * 0.3)))
        o.rotation_euler = (spin * u, spin * 0.5 * u, spin * u)
    # --- Pip ---
    face = K.step(t, [(0, 'happy'), (2.6, 'smug'), (3.3, 'shock'), (3.9, 'smug'), (4.9, 'neutral'), (5.5, 'angry'),
                      (7.0, 'angry'), (7.7, 'shock'), (8.6, 'panic'), (9.0, 'shock'), (10.6, 'neutral'), (11.1, 'happy')])
    loc = (-1.1, 0.9, 0.0); rx = 0.0; arms = (0.25, 0.25)
    if t < 2.6 or t >= 11.2:
        arms = (0.25, 1.9); loc = (-0.95, 0.75, 0.0)
    for o_ in OPEN:
        if o_ - 0.3 <= t < o_ + 0.2:
            arms = (2.0, 2.0)
    if 8.85 <= t < 10.6:          # launched by the huge box, lands on top of it
        loc = K.path(t, [(8.85, (-1.1, 0.9, 0.0)), (9.3, (-0.7, 0.85, 1.7)), (9.7, (-0.45, 0.7, 0.86))])
        rx = K.path(t, [(8.85, 0.0), (9.3, -2.5), (9.7, -6.28)])
    if 10.6 <= t < 11.2:
        loc = K.path(t, [(10.6, (-0.45, 0.7, 0.86)), (11.05, (-0.95, 0.75, 0.0))])
    sq = K.squash(t, [3.0, 4.6, 6.0, 7.4, 9.7, 11.05])
    pip.pose(t, loc, 0.35, face, rx=rx, arms=arms, squash=sq)
    sh = K.shake(t, 8.85, 9.2, 0.03)
    z = K.path(t, [(0, 0.0), (8.6, 0.0), (8.85, 0.35), (10.8, 0.35), (11.05, 0.0)])
    cam.set(loc=(0.6 + sh, -1.4 - z * 1.5, 1.05 + z), look=(-0.75, 0.7, 0.36 + z))


K.run(update, 12.0, OUT)
