"""Why do Christmas lights tangle by themselves? Narrated Pip explainer (Charon VO)."""
import json
import math
import os
import sys

import bpy

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
TEMPO = 1.08
D = json.load(open(os.path.join(HERE, 'vo', 'durations.json')))
ORDER = ['hook', 's1', 's2', 's3', 's4', 's5', 'end']
T = {}; t = 0.25
for k in ORDER:
    T[k] = round(t, 3); t += D[k] / TEMPO + 0.32
DUR = round(T['end'] + D['end'] / TEMPO + 1.6, 2)
json.dump({'tempo': TEMPO, 'starts': T, 'dur': DUR}, open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)

K.setup()
L = K.livingroom()
tree = K.Tree()
for x, c in ((-1.3, '#E63946'), (-2.4, '#2A9D8F')):
    K.gift((x, 1.2, 0), (0.3, 0.3, 0.26), c)


# ---------- wires ----------
def wire(n, col, r, emit=0.0, name='w'):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 2
    sp = cu.splines.new('POLY'); sp.points.add(n - 1)
    ob = bpy.data.objects.new(name, cu); bpy.context.collection.objects.link(ob)
    ob.data.materials.append(K.mat(col, 0.45, emit=emit, name=name + 'm'))
    return ob, sp


def setpts(sp, pts):
    for i, p in enumerate(pts):
        sp.points[i].co = (p[0], p[1], p[2], 1.0)


def lerp_pts(a, b, u):
    return [K.lerp(p, q, u) for p, q in zip(a, b)]


def straight(n, length, z=0.0):
    return [(-length / 2 + length * i / (n - 1), 0.0, z) for i in range(n)]


def ball(n, R, seed=1.0):
    """Messy knotted ball: smoothed random walk with momentum, kept inside a sphere."""
    import random
    rnd = random.Random(int(seed * 1000))
    p = [0.0, 0.0, 0.0]; v = [R * 0.12, 0.0, 0.0]; raw = []
    for i in range(n * 3):
        v = [v[k] * 0.86 + rnd.uniform(-1, 1) * R * 0.05 for k in range(3)]
        q = [p[k] + v[k] for k in range(3)]
        d = math.sqrt(sum(c * c for c in q))
        if d > R:
            q = [c * R / d for c in q]; v = [-c * 0.5 for c in v]
        p = q; raw.append(tuple(p))
    out = []
    for i in range(n):
        j = i * 3
        w = raw[max(0, j - 2):j + 3]
        out.append(tuple(sum(c[k] for c in w) / len(w) for k in range(3)))
    return out


def trefoil(n, sc):
    out = []
    for i in range(n):
        a = -0.35 + (2 * math.pi + 0.7) * i / (n - 1)
        out.append((sc * (math.sin(a) + 2 * math.sin(2 * a)), sc * 0.9 * math.sin(3 * a), sc * (math.cos(a) - 2 * math.cos(2 * a))))
    return out


def coil(n, R, turns, span):
    return [(-span / 2 + span * i / (n - 1), R * math.sin(2 * math.pi * turns * i / (n - 1)), R * math.cos(2 * math.pi * turns * i / (n - 1))) for i in range(n)]


def helix(n, R, h, turns):
    return [(R * math.cos(2 * math.pi * turns * i / (n - 1)), R * 0.35 * math.sin(2 * math.pi * turns * i / (n - 1)), -h / 2 + h * i / (n - 1)) for i in range(n)]


# Christmas-light string with bulbs (follows Pip's hands)
NL = 220
holder = K.empty((0, 0, 0))
lw, lsp = wire(NL, '#1E5631', 0.007, name='lights')
lw.parent = holder
BULB_COLS = ['#FF3B30', '#FFD23F', '#34C759', '#2F7BFF', '#FF2D95']
bulbs = [K.sphere((0, 0, 0), 0.022, m=K.mat(BULB_COLS[i % 5], 0.3, emit=4.0, name=f'lb{i}'), parent=holder) for i in range(22)]
BALL = ball(NL, 0.2, 1.3)
HEL = helix(NL, 0.16, 0.34, 9)


def set_lights(pts, on=True, blink=0.0):
    setpts(lsp, pts)
    for i, b in enumerate(bulbs):
        b.location = pts[5 + i * 10]
        K.emit(b.active_material, 0.0 if not on else 4.0 * (1 - blink * (i % 2)))


# storage box (scene A/F)
sbox = K.empty((-0.75, 0.75, 0))
K.box((0, 0, 0.14), (0.6, 0.45, 0.28), '#C8A27A', sbox)
K.box((0, -0.27, 0.36), (0.6, 0.02, 0.18), '#B58E66', sbox, rot=(0.6, 0, 0))
K.text3d('XMAS', (0, -0.231, 0.15), 0.08, m=K.mat('#B23A48', 0.5, name='xm'), parent=sbox)
# cardboard for wrapping (scene E)
card = K.box((0, 0, 0), (0.3, 0.03, 0.4), '#C8A27A', bevel=0.005)
# new boxed lights (scene F)
newbox = K.empty((0, 0, 0))
K.box((0, 0, 0), (0.34, 0.12, 0.24), '#2F7BFF', newbox, bevel=0.01)
K.text3d('NEW!', (0, -0.065, -0.02), 0.07, m=K.mat('#FFFFFF', 0.4, emit=1, name='nw'), parent=newbox)
stool = K.box((0.2, 0.92, 0.15), (0.36, 0.36, 0.3), '#E07A5F', bevel=0.02)
trash = K.cyl((0.65, 1.1, 0.2), 0.18, 0.4, '#5C677D', verts=20)

# experiment rig: table + clear tumbling box with a red string inside
EX = (0.75, 1.05)
K.box((EX[0], EX[1], 0.27), (0.75, 0.55, 0.04), '#8D5A3B')
for dx in (-0.32, 0.32):
    for dy in (-0.22, 0.22):
        K.box((EX[0] + dx, EX[1] + dy, 0.13), (0.04, 0.04, 0.26), '#6B4226')
rig = K.empty((EX[0], EX[1], 0.62))
H = 0.22
edge_m = K.mat('#BFE6FF', 0.2, emit=0.6, name='edge')
for a in (-H, H):
    for b in (-H, H):
        K.box((0, a, b), (2 * H, 0.012, 0.012), parent=rig, m=edge_m)
        K.box((a, 0, b), (0.012, 2 * H, 0.012), parent=rig, m=edge_m)
        K.box((a, b, 0), (0.012, 0.012, 2 * H), parent=rig, m=edge_m)
glass = K.box((0, 0, 0), (2 * H, 2 * H, 2 * H), parent=rig, m=K.mat('#DDF3FF', 0.05, alpha=0.12, name='glass'))
K.box((EX[0], EX[1] - 0.25, 0.4), (0.06, 0.06, 0.2), '#444444')                       # motor post
NS = 140
sw, ssp = wire(NS, '#E63946', 0.009, name='string')
sw.parent = rig
tip = K.sphere((0, 0, 0), 0.02, m=K.mat('#FFD23F', 0.3, emit=5, name='tip'), parent=rig)
S_STRAIGHT = straight(NS, 0.36, -0.18)
S_LONG = [(p[0] * 1.0, 0.0, -0.18) for p in straight(NS, 0.36)]
S_BALL = ball(NS, 0.1, 0.4)
S_COIL = coil(NS, 0.08, 3.2, 0.26)
S_KNOT = trefoil(NS, 0.045)
# HUD text in the scene
timer = K.text3d('0:00', (EX[0] - 0.0, EX[1] - 0.1, 1.05), 0.1, m=K.mat('#FFFFFF', 0.4, emit=2, name='tm'))
tries = K.text3d('TRY 1', (EX[0], EX[1] - 0.1, 1.05), 0.09, m=K.mat('#FFD23F', 0.4, emit=2, name='tr'))

pip = K.Pip((0, 0.3, 0))
cam = K.Cam((-0.6, -1.4, 0.9), (-0.8, 0.8, 0.45), 26, 4.0)


def sc_lights(t):
    return t < T['s1'] or t >= T['s5']


def update(t):
    tl = t
    # ---------------- living-room scenes (hook, wrap tip, ending) ----------------
    living = sc_lights(t)
    K.show(sbox, True); K.show(card, False); K.show(newbox, False)
    K.show(timer, False); K.show(tries, False); K.show(tip, False)
    if t < T['s1']:                                   # A: lift the knotted ball out of the box
        u = K.ease((t - 0.0) / 0.9)
        loc = (-0.55, 0.45, 0.0)
        face = 'shock' if t < 2.6 else ('angry' if t < 4.5 else 'panic')
        hold = (-0.55, 0.36, 0.55 + 0.25 * u)
        holder.location = K.lerp((-0.75, 0.75, 0.2), hold, u)
        holder.rotation_euler = (0.3 * math.sin(t * 2), 0, t * 0.6)
        set_lights(BALL, True, 1.0 if int(t * 3) % 2 and t > 3 else 0.0)
        pip.pose(t, loc, 0.25, face, arms=(2.7, 2.7), squash=K.squash(t, [0.9]))
        sh = K.shake(t, 0.9, 1.2, 0.01)
        cam.set(loc=(-0.25 + sh, -1.35, 0.95), look=(-0.6, 0.6, 0.55), lens=26)
    elif t >= T['s5'] and t < T['end']:               # E: wrap tightly around cardboard
        K.show(card, True)
        loc = (-0.35, 0.4, 0.0)
        c = (-0.35, 0.3, 0.62)
        card.location = c; card.rotation_euler = (0, 0, 0)
        holder.location = c; holder.rotation_euler = (0, 0, 0)
        u = K.ease((t - T['s5']) / 2.2)
        pts = lerp_pts(BALL, [(p[0], p[1] - 0.03, p[2]) for p in HEL], u)
        set_lights(pts, True)
        face = 'neutral' if u < 1 else 'happy'
        pip.pose(t, loc, 0.0, face, arms=(2.0 + 0.3 * math.sin(t * 10), 2.0 - 0.3 * math.sin(t * 10)))
        cam.set(loc=(-0.2, -1.1, 0.95), look=(-0.35, 0.4, 0.55), lens=27)
    elif t >= T['end']:                               # F: toss it, grab brand-new lights
        te = t - T['end']
        loc = (-0.35, 0.4, 0.0)
        if te < 0.8:
            u = K.ease(te / 0.8)
            holder.location = (K.lerp(-0.35, 0.65, u), K.lerp(0.35, 1.1, u), 0.6 + 0.6 * math.sin(u * math.pi) - 0.2 * u)
            holder.rotation_euler = (te * 6, 0, te * 4)
            set_lights(BALL, True)
            face = 'smug'; arms = (2.6, 0.4)
        else:
            K.show(holder, False)
            for b in bulbs:
                K.show(b, False)
            face = 'happy'; arms = (2.4, 2.4)
            K.show(newbox, True)
            newbox.location = (-0.35, 0.3, 0.7 + 0.04 * math.sin(te * 6))
        K.show(card, False)
        pip.pose(t, (loc[0], loc[1], K.hop(te, 0.85, 0.35, 0.15)), 0.0, face, arms=arms if te < 0.8 else (2.4, 2.4),
                 squash=K.squash(te, [1.2]))
        cam.set(loc=(-0.05, -1.25, 1.0), look=(-0.15, 0.6, 0.55), lens=26)
    else:
        # ---------------- experiment scenes ----------------
        K.show(holder, False)
        for b in bulbs:
            K.show(b, False)
        loc = (0.2, 0.92, 0.3)
        s1, s2, s3, s4, s5 = T['s1'], T['s2'], T['s3'], T['s4'], T['s5']
        rz_pip = -0.35
        if t < s3:                                    # one run: straight -> knotted within "ten seconds"
            K.show(timer, True)
            run_t = max(0.0, t - (s1 + 1.6)); run_end = s2 + 0.6 - (s1 + 1.6)
            u = min(1.0, run_t / max(0.1, run_end))
            secs = int(round(10 * u))
            timer.data.body = f'0:{secs:02d}'
            spin = run_t * 2 * math.pi * 0.9 if t < s2 + 0.6 else (s2 + 0.6 - (s1 + 1.6)) * 2 * math.pi * 0.9
            rig.rotation_euler = (spin, 0, 0)
            pts = lerp_pts(S_STRAIGHT, S_BALL, K.ease(u))
            face = 'neutral' if t < s2 else 'shock'
            arms = (0.3, 0.3) if t < s2 else (1.8, 1.8)
            cam_l, cam_k = (0.4, -1.7, 1.15), (0.5, 1.0, 0.6)
        elif t < s4:                                  # 3,415 tries; longer = knots more
            K.show(tries, True)
            u = (t - s3) / (s4 - s3)
            n = int(1 + 3414 * (u ** 2.2))
            tries.data.body = f'TRY {n:,}'
            cyc = ((t - s3) * 1.6) % 1.0
            pts = lerp_pts(S_STRAIGHT, S_BALL, K.ease(min(1.0, cyc * 1.4)))
            if u > 0.55:
                sc = 1.25
                pts = [(p[0] * sc, p[1] * sc, p[2] * sc) for p in lerp_pts(S_STRAIGHT, ball(NS, 0.12, 2.0), K.ease(min(1.0, cyc * 1.4)))]
            rig.rotation_euler = ((t - s3) * 2 * math.pi * 1.2, 0, 0)
            face = 'neutral' if u < 0.55 else 'happy'
            arms = (0.3, 2.2) if u > 0.55 else (0.3, 0.3)
            cam_l, cam_k = (0.4, -1.75, 1.15), (0.5, 1.0, 0.62)
        else:                                         # close-up: coils, then the end weaves through
            u = K.ease((t - s4 - 1.2) / 4.0)
            rig.rotation_euler = (0.25, 0, 0)
            pts = lerp_pts(S_COIL, S_KNOT, u)
            K.show(tip, True); tip.location = pts[-1]
            face = 'shock' if u > 0.95 else 'neutral'
            arms = (0.3, 0.3)
            cam_l, cam_k = (0.78, 0.45, 0.82), (0.75, 1.05, 0.64)
            rz_pip = -0.6
        setpts(ssp, pts)
        pip.pose(t, loc, rz_pip, face, arms=arms)
        cam.set(loc=cam_l, look=cam_k, lens=30 if t < s4 else 38)
    if living:
        K.show(holder, t < T['end'] + 0.8)


K.run(update, DUR, OUT)
