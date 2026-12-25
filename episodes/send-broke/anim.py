"""Send this to a friend who's broke after Christmas: donate, watch it vanish, pizza was worth it. 10 s, loops."""
import math, random, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K, pip2 as P
OUT = sys.argv[1]; DUR = 10.0
P.setup(world='#FFD9E2'); P.pastel_room()
pip = P.Pip2(); pig = P.piggy(); pz = P.pizza_slice(); r = random.Random(4)
gold = P.soft('#FFC21A', .22, coat=1, name='gold'); gold2 = P.soft('#E89B00', .3, coat=.6, name='gold2')
coins = []
for i in range(26):
    e = K.empty((0, 0, 0)); K.cyl((0, 0, 0), .075, .024, m=gold, parent=e, verts=32); K.cyl((0, 0, .013), .05, .004, m=gold2, parent=e, verts=32)
    k = i % 5; coins.append((e, .37 + (k - 2) * .0 + .16 * math.cos(k * 1.26) + r.uniform(-.02, .02), -.46 + .13 * math.sin(k * 1.26) + r.uniform(-.02, .02), .515 + .026 * (i // 5), 3.05 + i * .045, r.uniform(-1, 1)))
OUTS = [5.10, 5.95, 6.80]                                    # when each bill takes its share
HOLD = dict(lx=-1.5, lz=.35, Rx=-1.5, Rz=-.35)
A = P.Act(pip, [
    (0.0, .01, dict(x=-.18, y=.18, z=.51, gx=.2, gz=.3, pupil=.75, br=.5, ba=.30, **HOLD), 'wobble'), (1.5, .3, dict(lid=.35, gz=-.2), 'flat'), (2.3, .2, dict(gx=.5, gz=-.3), None),
    (3.0, .14, dict(lid=0, gx=.9, gz=.6, pupil=1.1, wide=1.08, br=1, ba=0, sq=-.3), 'o'), (3.6, .25, dict(gz=-.3, sq=.05, pupil=1.35), 'grin'), (4.3, .2, dict(z=.62, sq=-.3), None), (4.5, .16, dict(z=.51, sq=.3), None), (4.7, .2, dict(sq=0), None),
    (5.12, .12, dict(pupil=.7, br=.6, ba=.2), 'o'), (5.97, .12, dict(pupil=.5, br=.9, ba=.28), 'wobble'), (6.82, .12, dict(pupil=.4, wide=1.14, br=1), 'flat'),
    (7.75, .2, dict(gx=0, gz=0, wide=1, pupil=.8, lid=.5, ba=.1, br=.1), None), (8.25, .22, dict(lx=0, lz=0, ly=.35, Rx=-1.9, Rz=-.1, gx=.45, gz=.1, lid=.2, pupil=1.2, ry=.05, ba=-.1), 'grin'), (8.9, .2, dict(gx=0, gz=0, lid=.4, sq=.15), 'grin'), (9.3, .2, dict(sq=0), None),
], blinks=(.9, 2.7, 7.4), dur=DUR)


def update(t):
    A.pose(t); p = A.at(t)
    held = t < 2.95; j = .05 * math.sin(t * 22) * (t < 1.35)
    if held:
        pig.location = (p['x'], -.20, .85 + j); pig.rotation_euler = (math.pi, 0, math.pi + .12 * math.sin(t * 11) * (t < 1.35)); pig.scale = (.78,) * 3
    else:
        u = K.ease((t - 2.95) / .3); pig.location = (p['x'] * (1 - u) - .43 * u, -.20 - .22 * u, .85 * (1 - u) + .505 * u + .25 * math.sin(math.pi * u)); pig.rotation_euler = (math.pi * (1 - u), 0, math.pi * (1 - u) - .35 * u); pig.scale = (.78,) * 3
    for i, (e, x, y, z, t0, w) in enumerate(coins):
        to = OUTS[2 - min(2, i // 9)]; K.show(e, t0 < t < to + .34)
        if t < to:
            d = max(0, 1 - (t - t0) / .3); e.location = (x, y, z + 1.3 * d * d); e.rotation_euler = (3 * d * w, 2 * d, 0)
        else:
            q = (t - to) / .34; e.location = (x + 1.6 * q * q, y, z + .7 * q); e.rotation_euler = (4 * q, 3 * q, 0)
    K.show(pz, t > 8.25); v = max(.01, P.back((t - 8.25) / .28)); pz.location = (p['x'] + .52, -.12, .98); pz.rotation_euler = (1.25, .15, .1); pz.scale = (.95 * v,) * 3


W = ((0, -2.95, 1.42), (0, 0, 1.0), 31, 2.0)
P.run_shots(update, [dict(t0=0.0, cam=W, box=(0, 1, .13, .76))], DUR, OUT)
