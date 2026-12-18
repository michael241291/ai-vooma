"""Pip fakes loving grandma's socks. Again. (9 s loop)."""
import math
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L = K.livingroom()
tree = K.Tree()
K.gift((-2.3, 1.3, 0), (0.3, 0.3, 0.26), '#2A9D8F')
gma = K.Human((0.55, 0.85, 0), shirt='#9B5DE5', hair='#D9D9D9', pants='#5E548E')
pip = K.Pip((-0.25, 0.55, 0))
HOME = (-0.25, 0.55, 0.0)
# gift in Pip's hands
gift = K.empty((0, 0, 0))
K.box((0, 0, 0.1), (0.3, 0.26, 0.2), '#E63946', gift, bevel=0.01)
K.box((0, 0, 0.1), (0.31, 0.05, 0.21), '#FFD23F', gift)
lid = K.empty((0, 0, 0.2), gift)
K.box((0, 0, 0.02), (0.33, 0.29, 0.05), '#E63946', lid, bevel=0.01)
K.box((0, 0, 0.02), (0.34, 0.05, 0.055), '#FFD23F', lid)


def sock(col, stripe):
    s = K.empty((0, 0, 0))
    K.box((0, 0, 0.09), (0.07, 0.05, 0.18), col, s, bevel=0.01)
    K.box((0.04, 0, 0.0), (0.13, 0.05, 0.06), col, s, bevel=0.01)
    for z in (0.06, 0.12):
        K.box((0, -0.0, z), (0.072, 0.052, 0.02), stripe, s)
    s.scale = (1.7, 1.7, 1.7)
    return s


SOCKS = [sock('#2A9D8F', '#FFFFFF'), sock('#E76F51', '#FFD23F'), sock('#8AB17D', '#E63946'), sock('#F4A261', '#264653')]
pile = [((-0.75 + 0.14 * i, 0.3 + 0.06 * (i % 2), 0.0), 0.4 * i) for i in range(4)]
cam = K.Cam((0.1, -2.7, 1.35), (0.12, 0.8, 0.88), 24, 6.0)


def update(t):
    face = 'happy'; arms = (0.9, 1.6); rz = 0.2; loc = HOME
    # gift box state
    open1 = K.ease((t - 0.8) / 0.25) if 0.8 <= t < 3.8 else 0.0
    open2 = K.ease((t - 4.8) / 0.25) if 4.8 <= t < 7.6 else 0.0
    opened = max(open1, open2)
    if t < 0.8 or 7.8 <= t:
        face = 'happy'; shake = 0.04 * math.sin(t * 40)
    else:
        shake = 0.0
    if 1.1 <= t < 2.2:
        face = 'neutral'                                         # the blank stare
    elif 2.2 <= t < 3.2:
        face = 'happy'; arms = (2.6, 2.6)
    elif 3.2 <= t < 4.0:
        face = 'angry'; rz = -0.1                                # side-eye to camera while grandma looks away
    elif 4.0 <= t < 4.8:
        face = 'happy'
    elif 4.8 <= t < 6.0:
        face = 'smug' if t > 5.2 else 'neutral'
    elif 6.0 <= t < 7.2:
        face = 'panic'                                           # the hug
    elif 7.2 <= t < 7.8:
        face = 'shock'
    sq = 0.25 if 6.0 <= t < 7.2 else K.squash(t, [1.1, 3.2, 7.2])
    if 6.0 <= t < 7.2:
        loc = K.lerp(HOME, (0.0, 0.62, 0.0), K.ease((t - 6.0) / 0.3))
    pip.pose(t, (loc[0] + shake, loc[1], loc[2]), rz, face, arms=arms, squash=sq)
    gift.location = (loc[0] + 0.36 + shake, loc[1] - 0.1, 0.0 + (0.02 * abs(math.sin(t * 40)) if shake else 0))
    K.show(gift, not (6.0 <= t < 7.8))
    lid.location = (0, 0.05 * opened, 0.2 + 0.25 * opened); lid.rotation_euler = (-1.2 * opened, 0, 0)
    # socks: rise from the box, then land on a pile (pile pushed away 8.4-8.8)
    for i, s in enumerate(SOCKS):
        first = i < 2
        t_out = 1.0 if first else 5.0
        if t < t_out or (not first and t < 5.0):
            K.show(s, False); continue
        K.show(s, True)
        g = (gift.location[0], gift.location[1], gift.location[2] + 0.2)
        dst, rot = pile[i]
        u = K.ease((t - t_out) / 0.5)
        if t < 8.4:
            p = K.lerp(g, dst, u); p = (p[0], p[1], p[2] + 0.35 * math.sin(min(1, u) * math.pi))
            s.location = p; s.rotation_euler = (0, 1.4 * u, rot)
        else:
            k = K.ease((t - 8.4) / 0.4)
            s.location = (dst[0] - 1.2 * k, dst[1], 0.0); s.rotation_euler = (0, 1.4, rot)
            K.show(s, k < 0.99)
    # grandma: watches, turns away to fetch gift #2, hugs, offers gift #3
    turn = K.ease((t - 3.2) / 0.3) * (1 - K.ease((t - 3.85) / 0.3)) if 3.2 <= t < 4.3 else 0.0
    lean = 0.0
    if 6.0 <= t < 7.2:
        lean = 0.0
    gl = (0.55 - 0.25 * (1 if 6.0 <= t < 7.2 else 0), 0.85, 0)
    gface = 'happy' if not (1.1 <= t < 2.2) else 'neutral'
    garms = (0, 0)
    if 6.0 <= t < 7.2:
        garms = (-1.4, -1.4)
    elif 7.2 <= t < 7.8 or t < 0.3:
        garms = (-0.9, -0.9)
    gma.pose(gl, rz=-0.6 + 2.4 * turn, face=gface, arms=garms, lean=lean)
    sh = K.shake(t, 6.0, 6.3, 0.008)
    cam.set(loc=(0.1 + sh, -2.7, 1.35), look=(0.12, 0.8, 0.88))


K.run(update, 9.0, OUT)
