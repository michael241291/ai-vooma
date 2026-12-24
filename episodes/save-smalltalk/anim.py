"""Save Pip from small talk! Questions rain down, the viewer opens the umbrella, a giant one lands, Pip has headphones. 11 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K, pip2 as P
OUT = sys.argv[1]; DUR = 11.0
P.setup(world='#8CC8FF'); P.snow_street()
pip = P.Pip2(); hp = P.headphones(pip); um = P.umbrella()
F = 3.6                                                       # gravity feel


def fall(o, t, t_hit, x, z_hit, y=-.05, side=1, spin=1.0, v0=1.6, vin=1.7):
    """Drops to z_hit at t_hit, then bounces off sideways and out."""
    dt = t - t_hit; K.show(o, -1.3 < dt < 1.5)
    if dt < 0:
        z = z_hit - dt * vin; o.location = (x, y, z); o.rotation_euler = (0, .10 * math.sin(t * 5), 0)
    else:
        o.location = (x + side * 1.25 * dt, y - .25 * dt, z_hit + v0 * dt - F * dt * dt / 1.4); o.rotation_euler = (0, side * spin * 2.4 * dt, 0)
    sq = max(0, 1 - abs(dt) / .10); o.scale = (1 + .14 * sq, 1, 1 - .22 * sq)


Q = [(P.word_bubble('single', ['STILL', 'SINGLE?'], col='#FFE066'), .62, .02, .98, 1), (P.word_bubble('work', ["HOW'S", 'WORK?']), 1.80, -.05, .98, -1),
     (P.word_bubble('kids', ['ANY KIDS', 'YET?']), 3.75, .16, 1.42, 1), (P.word_bubble('quiet', ['WHY SO', 'QUIET?'], col='#FFE066'), 4.55, -.20, 1.42, -1), (P.word_bubble('rem', ['REMEMBER', 'ME?']), 5.35, .10, 1.42, 1)]
big = P.word_bubble('big', ['SO, WHAT', 'DO YOU DO?'], w=1.32, h=.80, col='#FF5A5F', ink=(1, 1, 1))
SHOCK = dict(lx=-.9, Rx=-.9, lz=.3, Rz=-.3)
A = P.Act(pip, [
    (0.0, .01, dict(x=0, y=0, z=.02, gx=.1, gz=.95, pupil=.55, wide=1.08, br=.8, ba=.28, **SHOCK), 'wobble'),
    (.62, .07, dict(sq=.9, gz=.2, lid=.5), 'flat'), (.80, .22, dict(sq=0, lid=0, gx=-.1, gz=.95), 'wobble'), (1.80, .07, dict(sq=1.0, gz=.2, lid=.5), 'flat'), (1.98, .22, dict(sq=0, lid=0, gx=0, gz=.95), 'wobble'),
    (2.95, .14, dict(sq=-.4, br=1, ba=0, pupil=.9, lx=0, lz=0, ly=0, Rx=-2.6, Rz=.2), 'o'), (3.35, .25, dict(sq=.05, gz=.5, wide=1, br=.3), 'grin'),
    (4.2, .2, dict(lid=.45, gz=0, gx=.6, ba=-.2, br=0, ry=.04), 'grin'), (5.0, .2, dict(gx=-.6, ry=-.04), None),
    (6.15, .14, dict(lid=0, gx=0, gz=1.0, pupil=.45, wide=1.15, br=1, ba=.28, ry=0), 'o'), (6.75, .07, dict(sq=2.6, z=-.12), 'flat'),
    (8.05, .22, dict(z=.80, y=-.02, sq=-.35, lid=.5, gz=0, pupil=1.1, wide=1, br=.2, ba=-.12, lx=0, ly=.5, Rx=0, Ry=-.5, Rz=0), 'grin'),
    (8.5, .22, dict(sq=.35, ry=.14), None), (8.85, .22, dict(sq=-.1, ry=-.14, lid=1), 'smile'), (9.2, .22, dict(sq=.35, ry=.14), None), (9.55, .22, dict(sq=-.1, ry=-.14), None), (9.9, .22, dict(sq=.35, ry=.14), None), (10.25, .22, dict(sq=-.1, ry=-.14), None), (10.6, .22, dict(sq=.35, ry=.1), None),
], blinks=(3.3, 5.7), dur=DUR, shiver=((0, 2.9, .006), (6.2, 6.75, .008)))


def update(t):
    A.pose(t); p = A.at(t)
    for o, th, x, z, s in Q:
        fall(o, t, th, x, z, side=s, vin=.85 if th < 1 else 1.7)
    v = P.back((t - 2.95) / .28) if t > 2.95 else 0; crush = K.ease((t - 6.72) / .10)
    K.show(um, 2.95 <= t < 8.2); hit = sum(max(0, 1 - abs(t - th) / .12) for _, th, *_ in Q[2:])
    um.location = (.10, .02, .82 - .05 * hit - .70 * crush); um.scale = (max(.01, v) * (1 + .5 * crush), max(.01, v), max(.01, v) * (1 - .82 * crush - .12 * hit)); um.rotation_euler = (0, .05 * math.sin(t * 4), 0)
    K.show(big, t > 6.1); d = t - 6.76; big.location = (0, -.10, .47 if d > 0 else .47 - d * 3.2); w = max(0, 1 - abs(d) / .14); big.scale = (1 + .12 * w, 1, 1 - .20 * w)
    if d > 0:
        big.rotation_euler = (0, .03 * math.sin(t * 9) * (t > 8), 0)
    K.show(hp, t > 7.9)


W = ((0, -3.15, 1.18), (0, 0, .93), 31, 2.2)
P.run_shots(update, [dict(t0=0.0, cam=W, box=(0, 1, .10, 1))], DUR, OUT)
