"""Pip: The last slice of pizza (12 s loop)."""
import math
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402
from mathutils import Vector  # noqa: E402

OUT = sys.argv[1]
K.setup()
L = K.kitchen()
TOP = 0.96
# pizza box (open)
PB = (0.15, 1.2, TOP)
K.box((PB[0], PB[1], TOP + 0.025), (0.6, 0.6, 0.05), '#D9B48F', bevel=0.005)
lid = K.empty((PB[0], PB[1] + 0.3, TOP + 0.05))
K.box((0, 0, 0.3), (0.6, 0.01, 0.6), '#D9B48F', lid); K.text3d('PIZZA', (0, -0.01, 0.32), 0.1, '#C1121F', lid)
lid.rotation_euler = (-0.25, 0, 0)


def slice_(parent=None):
    s = K.empty((0, 0, 0), parent)
    w = K.cone((0, 0, 0.012), 0.2, 0.2, 0.02, '#F4C95D', s, verts=3)
    w.scale = (1.0, 0.6, 1.0)
    K.box((0.1, 0, 0.022), (0.04, 0.2, 0.03), '#C68642', s, bevel=0.01)
    for dx, dy in ((-0.02, 0.03), (0.04, -0.03), (-0.07, -0.01)):
        K.cyl((dx, dy, 0.025), 0.022, 0.01, '#C1121F', s)
    return s


sl = slice_(); sl.scale = (1.8, 1.8, 1.8)
cheese = K.cyl((0, 0, 0), 0.008, 1.0, '#FFE066')
newbox = K.empty((0, 0, 0))
K.box((0, 0, 0.025), (0.6, 0.6, 0.05), '#D9B48F', newbox, bevel=0.005); K.text3d('PIZZA', (0, -0.31, 0.03), 0.08, '#C1121F', newbox)
pip = K.Pip((1.0, 1.0, TOP))
mate = K.Human((-2.6, 0.2, 0), shirt='#9B5DE5')
cam = K.Cam((1.15, -2.2, 1.75), (0.55, 1.0, 1.15), 26, 6.0)
SL_HOME = (PB[0] - 0.05, PB[1], TOP + 0.05)


def update(t):
    L.level(1.0)
    # --- slice position ---
    if t < 3.0 or t >= 11.0:
        p = SL_HOME; r = 0.0
    elif t < 4.2:                       # slides away on its own
        p = K.lerp(SL_HOME, (-0.55, 1.15, TOP + 0.0), K.ease((t - 3.0) / 0.9)); r = 0.6 * K.ease((t - 3.0) / 0.9)
    elif t < 6.4:
        p = (-0.55, 1.15, TOP); r = 0.6
    elif t < 8.7:                       # in Pip's hands
        p = (0.75, 0.72, TOP + 0.3); r = 1.57
    elif t < 9.6:                       # taken by the roommate
        p = K.lerp((0.75, 0.72, TOP + 0.3), (-0.15, 0.55, 1.62), K.ease((t - 8.7) / 0.5)); r = 1.57
    else:
        p = (-0.15, 0.55, 1.62); r = 1.57
    sl.location = p; sl.rotation_euler = (0, -1.2 if t >= 6.4 and t < 11.0 else 0, r)
    K.show(sl, not (10.0 <= t < 11.0) and (t < 9.9 or t >= 11.0))
    # --- cheese stretch between Pip and the slice ---
    on = 4.75 <= t < 6.4
    K.show(cheese, on)
    if on:
        a = Vector((-0.55, 1.15, TOP + 0.02)); b = Vector(pip.root.location) + Vector((0.0, -0.1, 0.32))
        d = b - a
        cheese.location = (a + b) / 2; cheese.scale = (1, 1, max(0.01, d.length)); cheese.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    # --- Pip ---
    face = K.step(t, [(0, 'shock'), (0.6, 'happy'), (3.0, 'smug'), (3.4, 'shock'), (4.2, 'angry'), (4.75, 'happy'),
                      (5.2, 'panic'), (6.4, 'happy'), (8.75, 'shock'), (9.4, 'angry'), (10.6, 'shock'), (11.0, 'happy')])
    loc = (1.0, 1.0, TOP); rz = 0.3; arms = (0.25, 0.25); rx = 0.0
    if 0.6 <= t < 2.8:
        loc = (1.0, 1.0, TOP + K.hop(t, 0.7, 0.35, 0.15) + K.hop(t, 1.1, 0.35, 0.15)); arms = (2.6, 2.6)
    if 2.8 <= t < 4.2:
        loc = K.path(t, [(2.8, (1.0, 1.0, TOP)), (3.0, (0.55, 1.0, TOP))]); arms = (1.6, 0.25); rz = 0.6
    if 4.2 <= t < 4.75:                 # dive
        loc = K.path(t, [(4.2, (0.55, 1.0, TOP)), (4.6, (-0.3, 1.05, TOP + 0.12)), (4.75, (-0.3, 1.05, TOP))])
        rx = -0.3; rz = 1.2; arms = (2.8, 2.8)
    if 4.75 <= t < 6.4:                 # cheese rubber-band yanks Pip back
        u = (t - 4.75) / 1.65
        loc = K.lerp((-0.3, 1.05, TOP), (0.75, 1.0, TOP), K.ease(u * 1.4) - 0.15 * math.sin(u * 9) * (1 - u))
        rz = 1.2; arms = (2.4, 2.4)
    if 6.4 <= t < 8.7:                  # proud, about to bite
        loc = (0.75, 1.0, TOP); rz = 0.1; arms = (1.7, 1.7)
    if 8.7 <= t < 11.0:
        loc = (0.75, 1.0, TOP); rz = 0.1; arms = (0.25, 0.25)
    sq = K.squash(t, [4.75, 6.4, 8.75, 11.0])
    pip.pose(t, loc, rz, face, rx=rx, arms=arms, squash=sq)
    # --- the roommate ---
    if t < 7.8 or t >= 11.4:
        mloc = (-2.6, 0.2, 0); mrz = -1.0; walk = 0.0
    elif t < 8.6:
        mloc = K.lerp((-2.6, 0.2, 0), (-0.2, 0.25, 0), K.ease((t - 7.8) / 0.8)); mrz = -1.2; walk = math.sin(t * 14) * 0.5
    elif t < 10.1:
        mloc = (-0.2, 0.25, 0); mrz = 0.25; walk = 0.0
    else:
        mloc = K.lerp((-0.2, 0.25, 0), (-2.6, 0.2, 0), K.ease((t - 10.6) / 0.8)); mrz = 1.9 if t >= 10.6 else 0.25
        walk = math.sin(t * 14) * 0.5 if t >= 10.6 else 0.0
    arm_r = -1.5 if 8.5 <= t < 9.0 else (-2.3 if 9.0 <= t < 9.9 else (-1.3 if 10.0 <= t < 10.6 else 0.0))
    mface = 'happy' if 9.0 <= t < 9.9 else ('smug' if t >= 8.6 else 'neutral')
    mate.pose(mloc, mrz, mface, arms=(walk * 0.6, arm_r if arm_r else -walk * 0.6), legs=(walk, -walk))
    # the roommate drops a fresh box... with one slice in it
    K.show(newbox, 10.1 <= t < 11.0)
    newbox.location = (PB[0], PB[1], TOP + 0.06 - 0.06 * K.ease((t - 10.1) / 0.3))
    sh = K.shake(t, 4.75, 5.0, 0.02)
    cam.set(loc=(1.15 + sh, -2.2, 1.75 + sh), look=(0.5, 1.0, 1.15))


K.run(update, 12.0, OUT)
