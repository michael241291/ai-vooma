"""Social Battery #7: the endless goodbye. Clock spins, leftovers pile up on Pip's head, he escapes to the car at 100%... without his keys. 10 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import bpy
import pip_kit as K, pip2 as P, pip3_sets as S, pip4_sets as Q
OUT = sys.argv[1]; DUR = 10.0; X = 9.0; SEAT = .36; CAR = 4.64; BACK = 8.56
P.setup()
with Q.Group() as gh:
    HL = Q.Hall()
with Q.Group() as gc:
    WH = Q.car(X); BELT = [Q.food(i, None, (X - .42, -.04, SEAT + Q.FOOD_Z[i])) for i in range(4)]
    sb = P.soft('#1B1F3B', .6, name='belt'); K.box((X - .42, -.30, .62), (.055, .012, .86), m=sb, rot=(0, .75, 0)); K.box((X - .42, -.305, .41), (.62, .012, .055), m=sb); K.box((X - .20, -.31, .41), (.08, .02, .08), m=P.soft('#FF3B5C', .4, name='bkl'), bevel=.008)
pip = P.Pip2()
a = P.Pip2(col='#A06BFF', dark='#7A45D6', leaf=False, iris='#2B6E4F'); S.ponytail(a, '#FF8A3D'); S.apron(a, '#FFF1D6')
b = P.Pip2(col='#35C4A5', dark='#1F9A80', leaf=False, iris='#5B2E0F'); P.moustache(b, '#F4F1FA'); P.glasses(b, '#1B1F3B'); P.bow_tie(b, '#FFC93C')
KY = Q.keys(); TB = [Q.food(i) for i in range(4)]; LAND = (3.02, 3.26, 3.48, 3.70)
A = P.Act(pip, [
    (0.0, .01, dict(x=0, y=-.10, z=0, gx=-.8, gz=.3, pupil=.72, ba=.2, br=.3, sq=.05, rz=-.04, lx=-.2, Rx=-.2, ly=.15, Ry=-2.55), 'wobble'),
    (.25, .14, dict(Ry=-2.95), None), (.45, .14, dict(Ry=-2.45), None), (.65, .14, dict(Ry=-2.95), None), (.85, .2, dict(Ry=-.15), None),
    (1.50, .14, dict(gx=.85, gz=.3, pupil=.6, br=.5, rz=.05), 'o'), (1.95, .16, dict(gz=.95, gx=.75, lid=.0), None), (2.25, .16, dict(lid=.45, sq=.15, gx=.4, gz=.1, ba=.3), 'flat'),
    (2.84, .10, dict(gx=-.4, gz=.9, lid=0, pupil=.55, rz=0), 'o'), (LAND[0], .06, dict(sq=-.0 + .5, gx=0), 'wobble'), (LAND[0] + .1, .1, dict(sq=.1), None), (LAND[1], .06, dict(sq=.6), None), (LAND[1] + .1, .1, dict(sq=.2), None),
    (LAND[2], .06, dict(sq=.75), None), (LAND[2] + .08, .1, dict(sq=.3), None), (LAND[3], .06, dict(sq=.95), None), (3.84, .12, dict(gx=0, gz=0, pupil=.36, wide=1.14, br=.5, ba=.35, ly=.9, Ry=-.9, sq=.55), 'scream'),
    (CAR - .02, .01, dict(x=X + .32, y=-.10, z=SEAT, sq=.15, wide=1, pupil=1, gx=0, gz=-.1, lid=.3, br=.2, ba=.05, ly=.05, Ry=-.05, lx=-1.1, Rx=-1.1), 'flat'), (5.05, .30, dict(lid=1.0, sq=.35), 'smile'), (5.7, .5, dict(sq=.05, ry=.05), None), (6.4, .5, dict(sq=.2, ry=-.04), None),
    (7.00, .14, dict(lid=0, gz=0, sq=0, ry=0, br=.6, ba=0), 'grin'), (7.30, .12, dict(Rx=-1.7, gx=.5, gz=-.7), 'smile'), (7.52, .10, dict(Rx=-1.1), None), (7.62, .10, dict(Rx=-1.7), None), (7.74, .12, dict(gx=0, gz=0, pupil=.8), 'flat'),
    (7.94, .12, dict(pupil=.38, wide=1.14, br=.9, ba=.35, sq=-.25, lx=-.4, Rx=-.4, ly=.4, Ry=-.4), 'o'), (8.3, .1, dict(gx=0), 'wobble'),
    (BACK - .02, .01, dict(x=.25, y=-.06, z=0, wide=1.06, pupil=.5, gx=-.8, gz=.45, br=.6, ba=.35, sq=.0, lx=-.2, Rx=-.2, ly=.15, Ry=-.15), 'wobble'), (9.1, .12, dict(gx=.8), None), (9.45, .16, dict(gx=0, gz=0, lid=.4, sq=.15, wide=1), 'flat')],
    blinks=(1.2, 2.7, 9.75), dur=DUR, shiver=((3.86, CAR, .012), (7.96, 8.54, .008), (8.7, 9.4, .006)))
GA = P.Act(a, [
    (0.0, .01, dict(x=-.70, y=.02, z=0, rz=.42, gx=.6, gz=-.1, br=.7, ry=.09, lx=-.3, Rx=-.6), 'grin'), (.4, .22, dict(ry=.01, sq=-.15), None), (.85, .22, dict(ry=.10, sq=.1), None), (1.4, .2, dict(ry=.0, sq=0), 'smile'),
    (2.76, .16, dict(ry=.06, br=1, Rx=-.3, Ry=-2.6), 'grin')] + [q for i, l in enumerate(LAND) for q in ((l - .05, .06, dict(sq=.18, Ry=-1.9), None), (l + .08, .1, dict(sq=-.12, Ry=-2.7), None))] + [
    (4.1, .2, dict(sq=0, Ry=-.1), None), (4.4, .2, dict(sq=-.1), None),
    (BACK - .02, .01, dict(x=-.68, y=-.20, ry=.0, sq=0, Rx=-.2, Ry=-2.0, br=1, gx=.6, gz=.1), 'grin'), (8.62, .2, dict(ry=.05, Ry=-2.62), None), (9.0, .2, dict(sq=-.14), None), (9.35, .2, dict(sq=.08), None), (9.7, .2, dict(sq=-.05), None)], blinks=(1.1, 2.5, 9.2), dur=DUR)
GB = P.Act(b, [
    (0.0, .01, dict(x=.74, y=.04, z=0, rz=-.42, gx=-.6, gz=-.1, br=.4, ry=-.02, lx=-.3, Rx=-.3), 'smile'), (1.40, .2, dict(ry=-.10, br=1, lx=-2.5, lz=.1, x=.70), 'grin'), (1.8, .2, dict(sq=-.14), None), (2.15, .2, dict(sq=.08), None), (2.5, .2, dict(sq=-.1), None),
    (2.86, .2, dict(ry=0, lx=-.3, lz=0, sq=0, x=.74, gz=.4), 'smile'), (3.86, .2, dict(br=.9, sq=-.1, gz=0), 'grin'), (4.25, .2, dict(sq=.08), None),
    (BACK - .02, .01, dict(x=.90, y=.04, ry=0, sq=0, br=.8, gx=-.6, gz=0, lx=-.3), 'smile'), (9.2, .2, dict(ry=-.10, lx=-1.6, br=1), 'grin'), (9.6, .2, dict(sq=-.12), None)], blinks=(.8, 3.0, 9.0), dur=DUR)
CLK = [(0, 1.3, 9.0), (1.55, 1.0, 11.25), (2.95, 1.1, 13.5)]


def update(t):
    A.pose(t); GA.pose(t); GB.pose(t); inn = t < CAR - .001 or t >= BACK - .001; gh.show(inn); gc.show(not inn)
    for c, s in ((a, 1.26), (b, 1.24)):
        c.root.scale = tuple(v * s for v in c.root.scale); K.show(c.root, c.root.hide_render is False and inn) if not inn else None
    h = 9.0
    for t0, d, to in CLK:
        if t >= t0:
            h = h + (to - h) * K.ease((t - t0) / d)
    HL.clock(h if t < 5 else 13.9)
    bpy.context.view_layer.update(); n = 0
    base = pip.root.matrix_world
    for i, (o, l) in enumerate(zip(TB, LAND)):
        on = l - .22 <= t < CAR - .001; K.show(o, on)
        if on:
            u = max(0, 1 - (t - l + .22) / .22); z = .575 + Q.FOOD_Z[i]; q = .018 * (i + 1) * math.sin(t * 11 + .5 * i) * min(1, max(0, t - l) * 5)
            p = base @ __import__('mathutils').Vector((q, .02, z)); o.location = (p.x - .10 * u, p.y, p.z + 1.05 * u * (.35 + .65 * u)); o.rotation_euler = (0, q * 1.6 + .4 * u, .25 * (-1) ** i); n += t >= l - .06
    K.show(pip.leaf, n == 0)
    if not inn:
        WH.rotation_euler = (-.42, .10 * math.sin((t - 7.3) * 14) * (7.3 < t < 7.8), 0)
    on = t >= BACK - .001; K.show(KY, on)
    if on:
        p = S.hand(a, 1); KY.location = (p.x + .06, p.y - .17, p.z + .06); KY.rotation_euler = (0, .22 * math.sin(t * 9) * math.exp(-.6 * (t - BACK)), 0); KY.scale = (1.65,) * 3


W = ((0, -3.60, 1.12), (0, 0, .86), 31, 1.8); C = ((X, -3.40, 1.24), (X, 0, .93), 31, 1.8)
SH = [dict(t0=0.0, cam=W, box=(0, 1, .14, .76)), dict(t0=2.80, cam=W, box=(0, 1, .14, .86)), dict(t0=CAR, cam=C, box=(.33, 1, .10, .62)), dict(t0=BACK, cam=W, box=(0, 1, .14, .68))]
P.run_shots(update, SH, DUR, OUT)
