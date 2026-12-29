"""Social Battery #6: the middle seat. Two talkers, nine grandkids, one sleep mask; Pip wakes up at 100% and the plane has not left the gate. 10 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import bpy
import pip_kit as K, pip2 as P, pip3_sets as S
OUT = sys.argv[1]; DUR = 10.0; SEAT = .32
P.setup(); LT, E0 = S.cabin()
pip = P.Pip2(); mk = S.sleep_mask(pip)
g = P.Pip2(col='#FF8FB8', dark='#E0608F', leaf=False, iris='#2B6E4F'); P.hair_bun(g, '#F4F1FA'); P.glasses(g, '#7B3FF2')
m = P.Pip2(col='#22B8A8', dark='#138678', leaf=False, iris='#5B2E0F'); S.straw_hat(m); P.bow_tie(m, '#FF4D5E')
ph = S.phone()
A = P.Act(pip, [
    (0.0, .01, dict(x=0, y=-.10, z=SEAT, gx=-.85, gz=.25, pupil=.72, ba=.2, br=.3, sq=.05, rz=-.05, lx=-.2, Rx=-.2, ly=.05, Ry=-.05), 'wobble'),
    (1.50, .14, dict(gx=.85, gz=.25, pupil=.6, br=.5, rz=.05), 'o'), (1.95, .16, dict(sq=-.35, ba=.3, x=-.03), 'wobble'), (2.45, .12, dict(gx=0, gz=0, lid=.35), 'flat'),
    (2.90, .12, dict(gx=-.55, gz=-.35, lid=0, pupil=.55, rz=0, x=0, sq=-.1, br=.7), 'o'), (3.45, .12, dict(gx=.8, gz=.2), None),
    (3.78, .12, dict(gx=0, gz=0, pupil=.36, wide=1.16, br=1, ba=.35, ly=2.3, Ry=-2.3, sq=-.5, z=SEAT + .05), 'scream'),
    (4.64, .01, dict(x=0, z=SEAT, sq=.1, wide=1, pupil=1, lid=1, br=.2, ba=.05, ly=2.1, Ry=-2.1, lx=-.5, Rx=-.5), 'flat'), (4.95, .25, dict(ly=.05, Ry=-.05, lx=-.2, Rx=-.2, sq=.2), 'smile'),
    (5.6, .8, dict(sq=.32, ry=.05), None), (6.5, .7, dict(sq=.12, ry=.0), None),
    (7.26, .10, dict(sq=-.25, ry=0, ly=2.1, Ry=-2.1, lx=-.5, Rx=-.5), 'o'), (7.46, .12, dict(lid=0, gx=.6, gz=.5, br=.8, ba=0, pupil=1, sq=-.1), 'grin'), (7.75, .22, dict(ly=.5, Ry=-.5, lx=-.2, Rx=-.2, gx=-.5), None),
    (8.62, .14, dict(gx=0, gz=0, pupil=.8, br=.3), 'smile'), (9.0, .14, dict(pupil=.38, wide=1.14, br=.9, ba=.35, ly=.05, Ry=-.05, sq=.1), 'flat'), (9.35, .14, dict(ba=.35), 'wobble')], blinks=(.85, 3.3, 8.2), dur=DUR, shiver=((3.78, 4.64, .012), (9.05, 10, .007)))
G = P.Act(g, [
    (0.0, .01, dict(x=-.74, y=-.12, z=SEAT - .10, rz=.42, gx=.6, gz=.05, br=.5, ry=.09, lx=-.3, Rx=-.5), 'grin'), (.4, .22, dict(ry=.01, sq=-.15), None), (.85, .22, dict(ry=.10, sq=.1), None), (1.4, .2, dict(ry=.02, sq=0), 'smile'),
    (2.80, .16, dict(ry=.10, br=1, sq=-.15, Rx=-1.9), 'grin'), (3.2, .2, dict(sq=.1), None), (3.6, .2, dict(sq=-.12), None), (4.0, .2, dict(sq=.08), None), (4.35, .2, dict(sq=-.08), None),
    (4.64, .01, dict(x=-.75, ry=0, rz=.25, Rx=-.3, sq=.05, br=.1, gx=-.6, gz=-.1, lid=.3), 'smile'), (5.4, .3, dict(lid=1.0, sq=.2), 'smile'), (7.46, .16, dict(lid=0, gx=.6, gz=.1, rz=.42, br=.7, sq=-.1), 'smile'), (8.50, .16, dict(ry=.12, x=-.74, br=1, sq=-.15), 'grin'), (8.95, .2, dict(sq=.1), None), (9.4, .2, dict(sq=-.1), None), (9.75, .2, dict(sq=.05), None)], blinks=(1.2, 2.5, 8.0), dur=DUR)
M = P.Act(m, [
    (0.0, .01, dict(x=.80, y=-.12, z=SEAT - .10, rz=-.40, gx=-.5, gz=.05, br=.2, ry=-.02, lx=-.3, Rx=-.3), 'smile'), (1.40, .22, dict(x=.72, ry=-.12, br=.9, lx=-1.0), 'grin'), (1.8, .2, dict(sq=-.15), None), (2.15, .2, dict(sq=.1), None), (2.5, .2, dict(sq=-.12), None), (2.85, .2, dict(sq=0, lx=-.3), 'smile'),
    (3.3, .2, dict(gx=-.7, gz=-.1, br=.6), 'grin'), (4.64, .01, dict(x=.77, ry=.0, rz=-.2, gx=.2, gz=0, lid=1.0, sq=.1, br=.1), 'o'), (5.4, .6, dict(sq=.25), None), (6.3, .6, dict(sq=.05), None),
    (7.46, .16, dict(lid=0, gx=-.6, gz=.1, rz=-.40, br=.6, sq=0), 'smile'), (8.50, .16, dict(x=.72, ry=-.12, br=1, sq=-.15), 'grin'), (9.05, .2, dict(sq=.1), None), (9.5, .2, dict(sq=-.1), None)], blinks=(1.0, 3.6, 8.1), dur=DUR)


def update(t):
    A.pose(t); G.pose(t); M.pose(t)
    for c, s in ((g, 1.24), (m, 1.24)):
        c.root.scale = tuple(v * s for v in c.root.scale)
    nap = 4.64 <= t < 7.27; k = 1.0
    if nap:
        k = 1 - .62 * K.ease((t - 4.9) / .7)
    for o, e in zip(LT, E0):
        o.data.energy = e * k
    LT[1].data.color = (.62, .76, 1.0) if not nap else (.40, .52, 1.0)
    on = t >= 4.64; K.show(mk, on)
    if on:                                                        # pulled down over the eyes, later pushed up on the forehead
        d = K.ease((t - 4.68) / .22); u = P.back((t - 7.32) / .18); mk.location = (0, .02 * u, .405 + .24 * (1 - d) + .01 * u); mk.rotation_euler = (-.86 * u - .3 * (1 - d), 0, 0)
    pip.leaf.location.y = .10 if on else 0
    bpy.context.view_layer.update()
    v = 2.78 <= t < 4.64; K.show(ph, v)
    if v:
        u = P.back((t - 2.80) / .22); ph.location = (-.31, -.62, .06 + .34 * u); ph.rotation_euler = (-.12, .10 + .03 * math.sin(t * 9), .12)


W = ((0, -4.05, 1.22), (0, 0, .92), 31, 1.8); C = ((0, -3.80, 1.14), (0, 0, .90), 31, 1.8)
SH = [dict(t0=0.0, cam=W, box=(0, 1, .06, .66)), dict(t0=4.64, cam=C, box=(0, 1, 0, 1)), dict(t0=5.68, cam=C, box=(0, 1, .06, .68)), dict(t0=7.28, cam=C, box=(0, 1, .06, .70))]
P.run_shots(update, SH, DUR, OUT)
