"""Pip: social battery at a party (9 s loop). Battery over Pip's head drains with every interaction."""
import math
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L = K.livingroom()
tree = K.Tree()
for x, c in ((-1.4, '#E63946'), (-2.3, '#2A9D8F')):
    K.gift((x, 1.0, 0), (0.35, 0.35, 0.3), c)
pip = K.Pip((0, 0.6, 0))
h1 = K.Human((-0.62, 1.0, 0), shirt='#E76F51', hair='#2B2118')
h2 = K.Human((0.62, 1.0, 0), shirt='#8E7DBE', hair='#C68B59', pants='#264653')
# battery over Pip's head
bat = K.empty((0, 0.6, 1.0))
K.box((0, 0.02, 0), (0.5, 0.04, 0.24), '#1B1B1B', bat, bevel=0.02)
K.box((0.27, 0.02, 0), (0.05, 0.04, 0.1), '#1B1B1B', bat)
K.box((0, 0.0, 0), (0.44, 0.03, 0.18), '#3A3A3A', bat)
FILL = {c: K.box((0, -0.01, 0), (0.42, 0.03, 0.16), parent=bat, m=K.mat(h, 0.3, emit=3, name=f'fill{c}'))
        for c, h in (('g', '#34C759'), ('y', '#FFD23F'), ('r', '#FF3B30'))}
pct = K.text3d('100%', (0, -0.02, 0.2), 0.14, m=K.mat('#FFFFFF', 0.3, emit=2, name='pct'), parent=bat)
INK = K.mat('#14213D', 0.5, name='ink'); PAPER = K.mat('#FFFFFF', 0.4, emit=0.6, name='paper')


def bubble(text, loc):
    b = K.empty(loc)
    lines = text.split('|')
    w = 0.068 * max(len(x) for x in lines) + 0.25; h = 0.2 + 0.16 * len(lines)
    K.box((0, 0, 0), (w, 0.04, h), parent=b, m=PAPER, bevel=0.06)
    for i, ln in enumerate(lines):
        K.text3d(ln, (0, -0.03, 0.08 * (len(lines) - 1) - 0.16 * i - 0.04), 0.13, m=INK, parent=b)
    return b


B = [(0.15, 1.6, bubble('So what do|you do?', (-0.3, 0.4, 1.72))),
     (3.0, 4.2, bubble("Let's play|a game!", (0.3, 0.4, 1.72)))]
cam = K.Cam((0.0, -2.6, 1.35), (0.0, 0.9, 0.95), 24, 6.0)
H1 = (-0.62, 1.0, 0); H2 = (0.62, 1.0, 0)


def level(t):
    return K.path(t, [(0, 1.0), (0.6, 1.0), (0.9, 0.72), (2.3, 0.72), (2.7, 0.4), (3.1, 0.4), (3.4, 0.15), (4.2, 0.15),
                      (4.6, 0.03), (7.2, 0.03), (8.5, 1.0), (9.0, 1.0)])


def update(t):
    lv = level(t)
    col = 'g' if lv > 0.55 else ('y' if lv > 0.25 else 'r')
    blink = lv < 0.1 and int(t * 6) % 2 == 0 and t < 7.2
    for c, o in FILL.items():
        K.show(o, c == col and not blink)
        o.scale = (max(0.02, lv), 1, 1); o.location = (-0.21 * (1 - lv), -0.01, 0)
    pct.data.body = f'{max(1, int(round(lv * 100)))}%'
    for t0, t1, b in B:
        vis = t0 <= t < t1
        K.show(b, vis)
        if vis:
            s = K.ease((t - t0) / 0.18) * (1 - K.ease((t - (t1 - 0.15)) / 0.15)); b.scale = (s, s, s)
    # Pip
    face = K.step(t, [(0, 'happy'), (0.9, 'neutral'), (2.3, 'shock'), (3.1, 'panic'), (4.6, 'sleepy'), (7.6, 'neutral'), (8.4, 'happy')])
    loc = (0, 0.6, 0); arms = (0.3, 0.3); rx = 0.0; rz = 0.0
    if t < 0.8:
        arms = (0.3, 2.6 + 0.4 * math.sin(t * 18))                  # waving
    if 2.3 <= t < 3.0:
        arms = (0.1, 0.1)
    if 3.1 <= t < 4.6:
        rz = 0.08 * math.sin(t * 40); arms = (1.8, 1.8)
    if 4.6 <= t < 8.2:                                               # powered down, face-plant
        u = K.ease((t - 4.6) / 0.35) * (1 - K.ease((t - 7.9) / 0.3))
        rx = -1.3 * u; loc = (0, 0.6 - 0.1 * u, 0.0)
    loc = (loc[0], loc[1], loc[2] + K.hop(t, 8.3, 0.35, 0.25))
    sq = K.squash(t, [0.9, 2.4, 3.4, 4.95, 8.6])
    pip.pose(t, loc, rz, face, rx=rx, arms=arms, squash=sq)
    bat.location = (0, 0.6, 1.0 + 0.03 * math.sin(t * 3)) if not (4.6 <= t < 8.2) else (0, 0.55, 0.75)
    # humans: talk, hug, leave when Pip powers down, come back for the loop
    out1 = K.path(t, [(0, 0.0), (5.4, 0.0), (6.6, 1.0), (8.3, 1.0), (9.0, 0.0)])
    out2 = K.path(t, [(0, 0.0), (5.6, 0.0), (6.8, 1.0), (8.3, 1.0), (9.0, 0.0)])
    h2in = K.path(t, [(0, 0.0), (1.4, 0.0), (2.1, 1.0), (2.9, 1.0), (3.3, 0.0)])          # hug lunge
    l1 = K.lerp(H1, (-2.6, 0.4, 0), out1)
    l2 = K.lerp(K.lerp(H2, (0.38, 0.8, 0), h2in), (2.6, 0.4, 0), out2)
    talk = 0.35 * math.sin(t * 14)
    f1 = K.step(t, [(0, 'happy'), (4.6, 'shock'), (5.4, 'neutral'), (8.3, 'happy')])
    f2 = K.step(t, [(0, 'happy'), (2.1, 'happy'), (4.6, 'shock'), (5.6, 'neutral'), (8.3, 'happy')])
    walk1 = 0.5 * math.sin(t * 12) if 0 < out1 < 1 else 0.0
    walk2 = 0.5 * math.sin(t * 12) if 0 < out2 < 1 else 0.0
    h1.pose(l1, rz=-0.7 if out1 < 0.05 else -1.6, face=f1, arms=(-0.6 + talk if t < 1.6 else 0, -0.3 if t < 1.6 else 0),
            legs=(walk1, -walk1))
    hug = 0 < h2in
    h2.pose(l2, rz=0.7 if out2 < 0.05 else 1.6, face=f2,
            arms=(-1.3, -1.3) if hug else ((-0.6 + talk, 0) if 3.0 <= t < 4.2 else (0, 0)), legs=(walk2, -walk2),
            lean=0.0)
    sh = K.shake(t, 2.1, 2.9, 0.008)
    cam.set(loc=(0.0 + sh, -2.6, 1.35), look=(0.0, 0.9, 0.95))


K.run(update, 9.0, OUT)
