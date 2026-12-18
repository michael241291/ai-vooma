"""Pip eats Santa's cookies, then covers his tracks (9 s loop)."""
import math
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L = K.livingroom()
tree = K.Tree()
for x, c in ((-1.3, '#E63946'), (-2.4, '#2A9D8F')):
    K.gift((x, 1.2, 0), (0.3, 0.3, 0.26), c)
TX, TY, TZ = 0.25, 0.95, 0.42
K.cyl((TX, TY, TZ - 0.02), 0.42, 0.04, '#8D5A3B', verts=32)
K.cyl((TX, TY, TZ / 2 - 0.02), 0.05, TZ - 0.04, '#6B4226')
K.cyl((TX, TY, 0.01), 0.2, 0.02, '#6B4226')
K.cyl((TX - 0.05, TY, TZ + 0.01), 0.18, 0.015, '#FFFFFF', verts=32)          # plate
CK = [(TX - 0.13, TY - 0.05), (TX - 0.03, TY - 0.09), (TX + 0.03, TY + 0.02), (TX - 0.08, TY + 0.06)]
ck_m = K.mat('#C68642', 0.7, name='ck')
chip = K.mat('#4A2C1A', 0.6, name='chip')
cookies = []
for (x, y) in CK:
    e = K.empty((x, y, TZ + 0.03))
    K.cyl((0, 0, 0), 0.065, 0.025, parent=e, m=ck_m, verts=20)
    for a in range(3):
        K.sphere((0.025 * math.cos(a * 2.1), 0.025 * math.sin(a * 2.1), 0.011), 0.008, parent=e, m=chip)
    cookies.append(e)
glass = K.empty((TX + 0.2, TY + 0.02, TZ))
K.cyl((0, 0, 0.09), 0.045, 0.18, parent=glass, m=K.mat('#DDF3FF', 0.05, alpha=0.3, name='gl'))
milk = K.cyl((0, 0, 0.07), 0.04, 0.14, parent=glass, m=K.mat('#FFFFFF', 0.3, name='milk'))
note = K.empty((TX + 0.22, TY - 0.22, TZ + 0.08))
K.box((0, 0, 0), (0.3, 0.012, 0.15), parent=note, m=K.mat('#FFF3B0', 0.6, emit=0.3, name='note'), rot=(0.25, 0, 0))
ntext = K.text3d('FOR SANTA', (0, -0.012, -0.01), 0.045, m=K.mat('#B23A48', 0.5, name='nt'), parent=note, rot=(math.pi / 2 + 0.25, 0, 0))
jar = K.empty((1.2, 0.75, 0))
K.cyl((0, 0, 0.15), 0.12, 0.3, parent=jar, m=K.mat('#DDF3FF', 0.05, alpha=0.35, name='jar'))
K.cyl((0, 0, 0.31), 0.13, 0.03, '#B23A48', jar)
pip = K.Pip((TX - 0.42, TY - 0.15, 0))
cam = K.Cam((0.08, -1.3, 1.12), (0.12, 0.8, 0.36), 25, 5.0)
HOME = (TX - 0.42, TY - 0.15, 0.0)
EAT = [1.0, 2.4, 3.0, 3.6]


def update(t):
    face = 'smug'; arms = (0.3, 0.3); rz = -0.45; loc = HOME
    if t < 1.0:
        rz = -0.45 + 0.35 * math.sin(t * 7); arms = (0.3, 1.6)
    elif t < 1.8:
        face = 'happy'
    elif t < 2.4:
        face = 'shock'
    elif t < 4.2:
        face = 'smug' if t < 3.6 else 'happy'; arms = (0.3, 1.8 if (t * 5) % 1 < 0.5 else 0.6)
    elif t < 5.0:
        face = 'happy'; arms = (0.3, 2.4)
    elif t < 5.8:
        face = 'panic'; rz = -0.45 + 0.3 * math.sin(t * 25)
    elif t < 7.2:
        face = 'smug' if t > 6.6 else 'angry'; arms = (0.3, 1.4 + 0.25 * math.sin(t * 30) if t < 6.6 else 1.0)
    elif t < 7.8:
        face = 'panic'; rz = 0.4; arms = (2.0, 2.0)
    else:
        face = 'neutral' if t < 8.8 else 'smug'
        u = K.ease((t - 7.8) / 0.3) * (1 - K.ease((t - 8.75) / 0.25))
        loc = K.lerp(HOME, (0.5, 0.55, 0.0), u); rz = K.lerp(-0.45, 0.9, u); arms = (1.6, 1.6)
    sq = K.squash(t, EAT + [5.0, 7.2])
    pip.pose(t, (loc[0], loc[1], loc[2] + K.hop(t, 5.0, 0.3, 0.12)), rz, face, arms=arms, squash=sq)
    # cookies: eaten one by one, refilled 8.2-8.9
    for i, c in enumerate(cookies):
        gone = t >= EAT[i] and t < 8.2 + i * 0.17
        if EAT[i] - 0.35 <= t < EAT[i]:
            u = (t - (EAT[i] - 0.35)) / 0.35
            c.location = K.lerp((CK[i][0], CK[i][1], TZ + 0.03), (HOME[0] + 0.12, HOME[1] - 0.12, 0.3), u)
            K.show(c, True)
        else:
            c.location = (CK[i][0], CK[i][1], TZ + 0.03)
            K.show(c, not gone)
            if 8.2 + i * 0.17 <= t < 8.2 + i * 0.17 + 0.12:
                s = K.ease((t - 8.2 - i * 0.17) / 0.12); c.scale = (s, s, s)
            else:
                c.scale = (1, 1, 1)
    level = 1.0 if t < 4.2 else (K.lerp(1.0, 0.05, (t - 4.2) / 0.8) if t < 5.0 else (0.05 if t < 8.85 else 1.0))
    milk.scale = (1, 1, max(0.03, level)); milk.location = (0, 0, 0.01 + 0.07 * level)
    glass.rotation_euler = (0, -0.5 if 4.2 <= t < 5.0 else 0.0, 0)
    ntext.data.body = 'THANKS! -SANTA' if 6.6 <= t < 8.9 else 'FOR SANTA'
    jar.location = (1.2, 0.75, 0) if not (7.9 <= t < 8.9) else (0.62, 0.62, 0.0)
    sh = K.shake(t, 7.2, 7.5, 0.01)
    cam.set(loc=(0.08 + sh, -1.3, 1.12), look=(0.12, 0.8, 0.36))


K.run(update, 9.0, OUT)
