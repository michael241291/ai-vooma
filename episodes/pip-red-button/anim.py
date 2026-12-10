"""Pip: Never press the red button (12 s loop)."""
import math
import random
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L = K.whiteroom()
room = K.empty((0, 0, 0))   # tilts on the second press


def button(loc, parent=None, s=1.0):
    root = K.empty(loc, parent)
    K.cyl((0, 0, 0.35 * s), 0.2 * s, 0.7 * s, '#DADDE6', root)
    K.cyl((0, 0, 0.72 * s), 0.17 * s, 0.05 * s, '#2B2B2B', root)
    cap = K.cyl((0, 0, 0.78 * s), 0.13 * s, 0.08 * s, m=K.mat('#FF2D2D', 0.15, emit=0.3, name='btn'), parent=root)
    return root, cap


main, cap = button((0.25, 0.4, 0))
sign = K.empty((0.25, 0.65, 1.25))
K.box((0, 0, 0), (0.9, 0.04, 0.3), '#FFE066', sign, bevel=0.02)
K.text3d('DO NOT PRESS', (0, -0.03, 0), 0.1, '#1B1B1F', sign)
K.cyl((0, 0.02, -0.55), 0.015, 0.8, '#9AA5B1', sign)
extra = [button((0.25 + 0.75 * math.cos(a), 0.55 + 0.45 * math.sin(a), 0), s=0.7) for a in (2.6, 1.9, 1.0, 0.3, -0.4)]
rng = random.Random(9)
confetti = []
for i in range(26):
    o = K.box((0, 0, 0), (0.05, 0.05, 0.005), rng.choice(['#FF2D95', '#FFD23F', '#34C759', '#2F7BFF', '#FF9500']))
    confetti.append((o, rng.uniform(-0.7, 0.7), rng.uniform(-0.5, 0.3), rng.uniform(0.6, 1.3), rng.uniform(0, 9)))
hand = K.empty((0, 0, 0))
sk = K.mat('#F1C27D', 0.5)
K.box((0, 0, 0.9), (0.55, 0.45, 1.4), '', hand, bevel=0.06, m=sk)
K.box((0, -0.05, 0.05), (0.16, 0.16, 0.35), '', hand, bevel=0.05, m=sk)
K.box((0, 0, 1.75), (0.6, 0.5, 0.35), '#5DADE2', hand, bevel=0.04)
disco = K.point((0.2, 0.0, 2.2), 0, (1, 1, 1))
pip = K.Pip((-0.35, 0.25, 0))
cam = K.Cam((0.2, -3.3, 1.45), (-0.05, 0.45, 0.6), 30, 6.0)
PRESS = [3.0, 4.6, 6.2]
MULTI = [6.7, 7.0, 7.3, 7.6, 7.9]


def update(t):
    L.level(0.72)
    pressed = any(p <= t < p + 0.25 for p in PRESS)
    cap.location = (0, 0, 0.78 - (0.05 if pressed else 0))
    K.emit(cap.material_slots[0].material, 3.0 if pressed else 0.3)
    # confetti burst on press 1
    for o, dx, dy, h, spin in confetti:
        on = 3.0 <= t < 4.4
        K.show(o, on)
        if on:
            u = (t - 3.0) / 1.4
            o.location = (0.25 + dx * u, 0.4 + dy * u, max(0.01, 0.8 + h * math.sin(min(1, u * 1.6) * math.pi * 0.5) - 1.6 * u * u))
            o.rotation_euler = (spin * u, spin * u * 0.7, spin * u)
    # press 2: the room tilts
    tilt = K.path(t, [(4.6, 0.0), (4.85, 0.22), (5.9, 0.22), (6.15, 0.0)]) if 4.6 <= t < 6.2 else 0.0
    # press 3: five more buttons pop up; Pip presses them all
    for i, (root, c) in enumerate(extra):
        vis = 6.3 + i * 0.06 <= t < 11.4
        K.show(root, vis)
        if vis:
            s = min(1.0, (t - 6.3 - i * 0.06) / 0.15) * 0.7
            root.scale = (s / 0.7, s / 0.7, s / 0.7)
            pr = MULTI[i] <= t < MULTI[i] + 0.2
            c.location = (0, 0, 0.78 * 0.7 - (0.04 if pr else 0))
    disco.data.energy = 0
    if 6.7 <= t < 8.4:
        k = int(t * 10) % 3
        disco.data.energy = 900; disco.data.color = [(1, 0.2, 0.4), (0.2, 0.6, 1), (1, 0.9, 0.2)][k]
    # Pip
    face = K.step(t, [(0, 'neutral'), (1.2, 'smug'), (3.0, 'happy'), (4.6, 'shock'), (5.9, 'smug'), (6.3, 'happy'),
                      (8.6, 'shock'), (9.55, 'panic'), (9.75, 'sleepy'), (11.4, 'neutral')])
    loc = (-0.35, 0.25, 0.0); rz = -0.35; arms = (0.25, 0.25); ry = 0.0
    if 1.2 <= t < 2.4:
        rz = K.path(t, [(1.2, -0.35), (1.5, 0.2), (2.1, 0.2), (2.4, -0.35)])   # looks at the camera, then back
    for p in PRESS:
        if p - 0.25 <= t < p + 0.2:
            loc = (-0.05, 0.25, 0.0); arms = (0.25, 2.4)
    if 4.85 <= t < 6.0:
        loc = (-0.35 - 0.25 * K.ease((t - 4.85) / 0.6), 0.25, 0.0); ry = 0.22; face = 'shock'
    if 6.6 <= t < 8.3:
        k = min(4, int((t - 6.6) / 0.3))
        a = (2.6, 1.9, 1.0, 0.3, -0.4)[k]
        bx, by = 0.25 + 0.75 * math.cos(a), 0.55 + 0.45 * math.sin(a)
        loc = (bx - 0.28, by - 0.2, K.hop(t, 6.6 + k * 0.3, 0.3, 0.25)); arms = (2.2, 2.2)
    sq = K.squash(t, [3.0, 4.6, 6.2] + MULTI)
    flat = 0.0
    if 9.6 <= t < 11.4:
        flat = K.path(t, [(9.6, 0.0), (9.7, 0.65), (11.0, 0.65), (11.3, 0.0)])
        loc = (-0.35, 0.25, 0.0)
    pip.pose(t, loc, rz, face, ry=ry, arms=arms, squash=max(sq, flat * 1.4))
    # the giant hand presses Pip like a button
    hv = 8.6 <= t < 10.8
    K.show(hand, hv)
    if hv:
        z = K.path(t, [(8.6, 3.2), (9.4, 0.95), (9.6, 0.42), (9.9, 0.42), (10.5, 3.2)])
        hand.location = (-0.35, 0.25, z)
    # the sign moves over Pip after the boop
    sx = K.path(t, [(9.9, 0.25), (10.3, -0.35), (11.2, -0.35), (11.5, 0.25)]) if 9.9 <= t < 11.5 else 0.25
    sign.location = (sx, 0.65 if sx > 0 else 0.4, 1.25 if sx > 0 else 1.0)
    sh = K.shake(t, 9.6, 9.9, 0.03)
    cam.set(loc=(0.2 + sh, -3.3, 1.45 + sh), look=(-0.05, 0.45, 0.6))
    from mathutils import Vector, Quaternion
    c = cam.c; c.constraints[0].mute = True
    d = Vector((-0.05, 0.45, 0.6)) - Vector(c.location)
    q = d.to_track_quat('-Z', 'Y') @ Quaternion((0, 0, 1), tilt)
    c.rotation_mode = 'QUATERNION'; c.rotation_quaternion = q


K.run(update, 12.0, OUT)
