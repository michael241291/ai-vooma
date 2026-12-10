"""Pip: One Christmas light is out (12 s loop)."""
import math
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L = K.livingroom()
tree = K.Tree()
DEAD = 7
for x, y, c in ((-2.4, 1.15, '#2F7BFF'), (-1.45, 1.0, '#FF2D95')):
    K.gift((x, y, 0), (0.35, 0.3, 0.28), c)
strip = K.box((-1.1, 1.3, 0.03), (0.4, 0.12, 0.06), '#F7F7F7', bevel=0.01)
spark_m = K.mat('#FFE066', 0.3, emit=12, name='spark')
sparks = [K.sphere((-1.1 + 0.08 * k, 1.25, 0.12 + 0.05 * (k % 3)), 0.025, m=spark_m) for k in range(6)]
star = K.cone((0, 0, 0), 0.14, 0.0, 0.25, m=K.mat('#FFD23F', 0.3, emit=2.0, name='star2'), verts=5)
pip = K.Pip((-1.0, 0.55, 0))
treeL = K.point((-1.9, 1.0, 1.2), 60, (1, 0.8, 0.6))
cam = K.Cam((0.35, -1.75, 1.35), (-1.55, 1.1, 1.0), 28, 5.6)
bulb_xyz = []
for i in range(18):
    a = i * 2.4; zz = 0.35 + (i / 18) * 1.7; r = 0.95 - (zz - 0.2) * 0.42
    bulb_xyz.append((-1.9 + r * math.cos(a), 1.6 - abs(r * math.sin(a)) - 0.02, zz))


def update(t):
    dark = 3.3 <= t < 4.2 or 8.6 <= t < 9.4
    L.level(0.25 if dark else 0.8)
    # tree lights
    if t < 3.3 or t >= 11.2:
        tree.lights(True, dead=(DEAD,))
    elif t < 4.2:
        tree.lights(False)
    elif t < 6.4:                              # random flicker while Pip shakes the tree
        for i, m in enumerate(tree.bulbs):
            K.emit(m, 3.0 if (int(t * 12) + i * 7) % 3 == 0 else 0.0)
    elif t < 8.6:                              # super bright party mode
        for i, m in enumerate(tree.bulbs):
            K.emit(m, 12.0 if (int(t * 8) + i) % 2 == 0 else 4.0)
    elif t < 11.2:
        tree.lights(False)
    treeL.data.energy = 0 if dark or 8.6 <= t < 11.2 else (160 if 6.4 <= t < 8.6 else 60)
    # tree star falls on Pip during the shake
    K.show(tree.star, t < 4.9 or t >= 11.2)
    K.show(star, 4.9 <= t < 11.2)
    if 4.9 <= t < 11.2:
        u = K.ease((t - 4.9) / 0.35)
        star.location = K.lerp((-1.9, 1.6, 2.35), (-1.35, 0.95, 0.62), u); star.rotation_euler = (0.2 * (1 - u), 0, 0)
    # sparks at the power strip when Pip stomps it
    for k, s in enumerate(sparks):
        K.show(s, 6.3 <= t < 6.6 and (int(t * 30) + k) % 2 == 0)
    # Pip
    face = K.step(t, [(0, 'neutral'), (1.0, 'shock'), (1.5, 'angry'), (2.6, 'smug'), (3.3, 'shock'), (4.2, 'angry'),
                      (4.95, 'panic'), (5.6, 'angry'), (6.4, 'happy'), (8.6, 'shock'), (9.4, 'smug'), (11.2, 'neutral')])
    loc = (-1.0, 0.55, 0.0); rz = 0.5; arms = (0.25, 0.25); ry = 0.0
    if 1.5 <= t < 2.6:
        arms = (0.25, 2.2)                     # points at the dead bulb
    if 2.6 <= t < 3.4:                         # taps the dead bulb
        loc = K.path(t, [(2.6, (-1.0, 0.55, 0.0)), (2.9, (-1.35, 0.75, 0.0))]); arms = (0.25, 2.4); rz = 0.9
    if 4.2 <= t < 5.6:                         # shakes the tree
        loc = (-1.3 + 0.03 * math.sin(t * 50), 0.8, 0.0); rz = 0.9; arms = (2.0, 2.0)
    if 5.6 <= t < 6.4:                         # stomps the power strip
        loc = K.path(t, [(5.6, (-1.3, 0.8, 0.0)), (6.2, (-1.1, 1.15, 0.06))])
        loc = (loc[0], loc[1], loc[2] + K.hop(t, 5.9, 0.4, 0.35)); rz = 0.3
    if 6.4 <= t < 8.6:                         # dance in the disco lights
        loc = (-1.1, 0.9, K.hop(t % 0.5, 0.0, 0.5, 0.12)); rz = 0.3 + 0.4 * math.sin(t * 6); arms = (2.5, 2.5) if int(t * 4) % 2 else (0.5, 0.5)
    if 8.6 <= t < 11.2:                        # Pip IS the light now
        loc = (-1.1, 0.9, 0.0); rz = 0.3
    glow = 6.0 if 9.4 <= t < 11.2 else (0.0)
    sq = K.squash(t, [2.9, 5.15, 6.2, 9.4])
    pip.pose(t, loc, rz, face, ry=ry, arms=arms, squash=sq, dark=(8.6 <= t < 9.4), glow=glow, leaf=(0.0 if 9.4 <= t < 11.2 else None))
    # camera
    if 6.4 <= t < 8.6:                         # orbit for the party
        a = -0.55 + (t - 6.4) / 2.2 * 1.1
        cam.set(loc=(-1.2 + 2.8 * math.sin(a), 1.0 - 2.8 * math.cos(a), 1.3), look=(-1.4, 1.0, 0.85))
    else:
        sh = K.shake(t, 4.2, 5.6, 0.012) + K.shake(t, 6.2, 6.5, 0.03)
        cam.set(loc=(0.35 + sh, -1.75, 1.35 + sh), look=(-1.55, 1.1, 1.0))


K.run(update, 12.0, OUT)
