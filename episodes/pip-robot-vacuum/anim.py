"""Pip vs the robot vacuum (12 s loop)."""
import math
import random
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L = K.livingroom()
tree = K.Tree()
bot = K.empty((0, 0, 0))
K.cyl((0, 0, 0.05), 0.3, 0.1, '#2B2D42', bot, verts=40)
K.cyl((0, 0, 0.102), 0.22, 0.01, '#8D99AE', bot, verts=40)
eye_m = K.mat('#3DFF7A', 0.3, emit=4, name='boteye')
K.box((0, -0.27, 0.07), (0.16, 0.03, 0.03), m=eye_m, parent=bot)
dock = K.empty((0.2, 2.6, 0)); K.box((0, 0, 0.12), (0.45, 0.15, 0.24), '#EDF2F4', dock, bevel=0.03)
K.box((0, -0.08, 0.15), (0.1, 0.01, 0.06), m=K.mat('#3DFF7A', 0.3, emit=3, name='dockled'), parent=dock)
cookie = K.cyl((0, 0, 0), 0.07, 0.025, '#C68642')
rng = random.Random(2)
crumbs = [K.sphere((-0.4 + rng.uniform(-0.5, 0.5), 0.4 + rng.uniform(-0.4, 0.4), 0.012), 0.012, '#C68642') for _ in range(14)]
pip = K.Pip((-0.4, 0.4, 0))
cam = K.Cam((0.9, -2.1, 1.5), (-0.2, 0.8, 0.3), 26, 6.0)


def botpath(t):
    if t < 2.8 or t >= 11.0:
        a = t * 0.8
        return (0.6 + 0.6 * math.cos(a), 1.3 + 0.4 * math.sin(a), 0), a + math.pi / 2
    if t < 4.6:                                     # chase
        u = (t - 2.8) / 1.8
        p = K.lerp((0.6, 1.3, 0), (-0.9, 0.2, 0), u)
        return (p[0] + 0.15 * math.sin(u * 12), p[1], 0), 2.2
    if t < 8.0:                                     # Pip surfs it in circles, faster and faster
        w = 1.5 + (t - 4.6) * 1.6
        a = (t - 4.6) * w
        return (-0.2 + 0.7 * math.cos(a), 0.7 + 0.45 * math.sin(a), 0), a + math.pi / 2
    if t < 9.4:                                     # back to its dock
        return K.lerp((0.5, 0.7, 0), (0.2, 2.2, 0), K.ease((t - 8.0) / 1.0)), 0.0
    return (0.2, 2.2, 0), 0.0


def update(t):
    L.level(0.85); tree.lights(True)
    bp, br = botpath(t)
    bot.location = bp; bot.rotation_euler = (0, 0, br)
    # crumbs vanish as the bot passes
    for i, c in enumerate(crumbs):
        K.show(c, t < 3.2 + i * 0.06 or t >= 11.0)
    face = K.step(t, [(0, 'happy'), (2.6, 'shock'), (2.9, 'panic'), (4.6, 'happy'), (6.4, 'smug'), (7.0, 'shock'),
                      (8.0, 'panic'), (8.6, 'sleepy'), (9.6, 'smug'), (10.4, 'happy'), (11.0, 'happy')])
    loc = (-0.4, 0.4, 0); rz = 0.3; arms = (0.25, 1.6); rx = 0.0; ry = 0.0
    K.show(cookie, t < 2.9 or t >= 11.0)
    cookie.location = (-0.12, 0.25, 0.35); cookie.rotation_euler = (1.3, 0, 0)
    if 2.9 <= t < 4.6:                              # runs away
        u = (t - 2.9) / 1.7
        loc = (-0.4 - 0.55 * math.sin(u * 3), 0.4 - 0.3 * u, K.hop((t - 2.9) % 0.25, 0, 0.25, 0.08)); rz = -1.2; arms = (2.5, 2.5)
        if t >= 4.3:
            loc = K.path(t, [(4.3, (-0.95, 0.1, 0.0)), (4.6, (bp[0], bp[1], 0.11))]); loc = (loc[0], loc[1], loc[2] + K.hop(t, 4.3, 0.3, 0.35))
    if 4.6 <= t < 8.0:                              # surfing
        loc = (bp[0], bp[1], 0.11); rz = br; arms = (2.2, 0.6)
        ry = 0.15 * math.sin(t * 6) + (0.3 if t >= 7.0 else 0)
    if 8.0 <= t < 8.6:                              # flung onto the couch
        loc = K.path(t, [(8.0, (bp[0], bp[1], 0.11)), (8.3, (1.6, 1.6, 1.3)), (8.6, (1.9, 2.15, 0.6))])
        rx = K.path(t, [(8.0, 0.0), (8.6, -6.28)])
    if 8.6 <= t < 9.6:
        loc = (1.9, 2.15, 0.6); rz = 0.2
    if 9.6 <= t < 11.0:                             # climbs onto the dock and charges itself
        loc = K.path(t, [(9.6, (1.9, 2.15, 0.6)), (10.1, (0.2, 2.6, 0.24))]); loc = (loc[0], loc[1], loc[2] + K.hop(t, 9.6, 0.5, 0.3))
        rz = 0.0; arms = (0.25, 0.25)
    sq = K.squash(t, [4.6, 8.6, 10.1])
    pip.pose(t, loc, rz, face, rx=rx, ry=ry, arms=arms, squash=sq, glow=(2.0 if 10.2 <= t < 11.0 else 0.0))
    K.emit(eye_m, 4.0 if not (9.6 <= t < 11.0) else (4.0 if int(t * 4) % 2 else 0.5))
    if 4.6 <= t < 8.0:
        u = K.ease((t - 4.6) / 0.6)
        cam.set(loc=K.lerp((0.9, -2.1, 1.5), (0.6, -1.6, 1.25), u), look=(-0.2, 0.75, 0.3))
    elif 8.0 <= t < 11.0:
        cam.set(loc=K.path(t, [(8.0, (0.6, -1.6, 1.25)), (8.6, (1.6, -0.4, 1.3)), (9.6, (1.6, -0.4, 1.3)), (10.2, (0.5, -0.4, 1.2))]),
                look=K.path(t, [(8.0, (-0.2, 0.75, 0.3)), (8.6, (1.75, 2.1, 0.6)), (9.6, (1.75, 2.1, 0.6)), (10.2, (0.25, 2.45, 0.4))]))
    else:
        cam.set(loc=(0.9, -2.1, 1.5), look=(-0.2, 0.8, 0.3))


K.run(update, 12.0, OUT)
