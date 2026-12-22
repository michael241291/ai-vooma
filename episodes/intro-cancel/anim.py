"""Introvert Pip #4: when plans get cancelled. HAPPINESS meter. 10 s, loops into the first frame."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K, pip2 as P
OUT = sys.argv[1]; DUR = 10.0
P.setup(world='#3B2A6B'); P.cosy_room(seed=9, wall='#5B3A9E', panel='#6C49B5', c1='#0FA3A3', c2='#17B8B0')
pip = P.Pip2(); hat = P.party_hat(pip); P.bow_tie(pip); pip.leaf.location = (.13, 0, .575)
K.box((0, -1.05, 0.36), (1.5, 0.62, 0.06), m=P.wood('#6B3E22', '#A8693C', 2.5, 'table'), bevel=0.02)
ph = K.empty((0, -1.02, 0.6)); ph.scale = (.98, .98, .98)
P.puff((0, 0, 0.03), (0.36, 0.60, 0.05), P.soft('#111827', 0.25, coat=1, name='phone'), ph, crease=0.3)
M1 = (False, ['Party at', '8 tonight!']); M2 = (False, ['Cancelled!', 'So sorry!']); M3 = (True, ['Oh nooo!', 'So sad!!']); M4 = (False, ["WAIT! It's", 'back ON!!'])
SC = {k: K.plane((0, 0, 0.0575), 0.32, 0.555, K.imgmat(P.chat_png(k, 'Jess', m), em=1.1), rot=(0, 0, 0), parent=ph)
      for k, m in (('a', [M1]), ('b', [M1, M2]), ('c', [M1, M2, M3]), ('d', [M2, M3, M4]))}
P.puff((0, -0.93, 0.43), (0.22, 0.20, 0.09), P.soft('#F3EADB', 0.5, name='dock'), crease=0.4)
conf = [P.Burst((sx * .9, .1, .55), n=30, seed=4 + sx, up=3.6, out=1.5, floor=.6, front=.35) for sx in (-1, 1)]
A = P.Act(pip, [
    (0.0, .01, dict(z=.53, y=-.05, sq=.35, lid=.45, gx=0, gz=-.35, pupil=.8, br=.2, ba=.30, lx=.1, Rx=.1, ry=.04), 'flat'),
    (1.05, .12, dict(lid=0, gz=-.6, br=.4, ba=.1, sq=0, ry=0, pupil=.9), None),
    (1.65, .25, dict(pupil=1.35, wide=1.12, br=.9, ba=0, sq=-.35, gz=-.45), 'o'),
    (2.35, .25, dict(sq=-.1, z=.56, lx=-1.3, Rx=-1.3, lz=.3, Rz=-.3, gz=-.5, wide=1.05), 'grin'),
    (3.1, .12, dict(lx=-1.1), None), (3.2, .1, dict(lx=-1.4, Rx=-1.1), None), (3.32, .1, dict(lx=-1.1, Rx=-1.4), None), (3.44, .1, dict(lx=-1.4, Rx=-1.1), None),
    (3.7, .2, dict(gx=.8, gz=0, lid=.25, lx=-.2, Rx=-.2, lz=0, Rz=0), 'smile'),
    (4.20, .18, dict(z=.80, sq=-.8, lid=0, gx=0, gz=.2, pupil=1.25, wide=1.1, br=1, lx=0, Rx=0, ly=2.6, Ry=-2.6), 'grin'), (4.55, .2, dict(z=.53, sq=.6), None),
    (4.80, .2, dict(z=.74, sq=-.5, x=-.13, ry=-.15, ly=2.6, Ry=-.6), None), (5.05, .18, dict(z=.53, sq=.5), None),
    (5.25, .2, dict(z=.74, sq=-.5, x=.13, ry=.15, ly=.6, Ry=-2.6), None), (5.50, .18, dict(z=.53, sq=.5), None),
    (5.70, .42, dict(z=.78, sq=-.5, x=0, ry=0, rz=2 * math.pi, ly=2.6, Ry=-2.6), None), (6.12, .2, dict(z=.53, sq=.5), None),
    (6.35, .2, dict(z=.70, sq=-.4, ry=-.22, ly=2.6, Ry=-.6), None), (6.55, .18, dict(z=.53, sq=.4), None), (6.75, .2, dict(z=.70, sq=-.4, ry=.22, ly=.6, Ry=-2.6), None), (6.95, .18, dict(z=.53, sq=.4), None),
    (7.18, .25, dict(ry=0, sq=.1, ly=1.6, Ry=-1.6, lid=.3), 'grin'),
    (7.62, .10, dict(lid=0, gz=-.6, sq=0, br=.4, pupil=1, wide=1), None),
    (8.15, .14, dict(pupil=.42, wide=1.15, br=.9, ba=.2), 'flat'), (8.75, .9, dict(ly=0, Ry=0, lx=.1, Rx=.1, sq=.35, wide=1, pupil=.8, ba=.30, br=.2, lid=.45, gz=-.35, ry=.04), None),
], blinks=(.55, 1.35, 7.95), dur=DUR, shiver=((8.15, 8.75, .008),))


def update(t):
    A.pose(t)
    k = 'a' if t < 1.0 else 'b' if t < 3.55 else 'c' if t < 7.55 else 'd'
    for q, o in SC.items():
        K.show(o, q == k)
    j = 1.0 if 1.0 <= t < 1.35 or 7.55 <= t < 7.95 else 0
    ph.location = (.007 * j * math.sin(t * 100), -1.04, .60); ph.rotation_euler = (.98, .04 * j * math.sin(t * 90), .04 * j * math.sin(t * 77))
    for i, c in enumerate(conf):
        c.pose(t - 4.22 - .12 * i, g=3.2)


W = ((0, -2.95, 1.45), (0, -.25, .92), 32, 1.6); C = ((0, -3.0, 1.34), (0, 0, 1.09), 31, 1.8)
SH = [dict(t0=0.0, cam=W, box=(.12, .90, 0.0, .86)), dict(t0=4.18, cam=C, box=(0, 1, .06, 1)), dict(t0=7.52, cam=W, box=(.12, .90, 0.0, .86))]
P.run_shots(update, SH, DUR, OUT)
