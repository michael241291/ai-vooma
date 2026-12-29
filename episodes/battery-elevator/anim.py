"""Social Battery #4: the elevator. Weather talk, one more passenger, stuck; headphones save Pip until somebody finds the unplugged jack. 10 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import bpy
import pip_kit as K, pip2 as P
from mathutils import Vector
OUT = sys.argv[1]; DUR = 10.0
P.setup(); EL = P.Elevator(0.0)
pip = P.Pip2(); HP = P.headphones(pip); cab = P.Cable()
a = P.Pip2(col='#37C871', dark='#1F9A52', leaf=False, iris='#5B2E0F'); P.cap(a, '#FFC93C'); P.moustache(a, '#3A2414'); cup = P.coffee(a.arms[0], (-.08, -.09, -.17))
b = P.Pip2(col='#FF5A6E', dark='#D43A50', leaf=False, iris='#1F5FA8'); P.hair_bun(b, '#5A2E1A'); box = P.carton(b.root, (0, -.41, .11), (.42, .30, .26))
A = P.Act(pip, [
    (0.0, .01, dict(x=0, y=-.02, z=0, gx=-.85, gz=.3, pupil=.72, ba=.2, br=.3, sq=.05, rz=-.05, lx=-.2, Rx=-.2, ly=.15, Ry=-.15), 'wobble'),
    (.62, .16, dict(gx=.25, gz=.1), 'flat'), (1.30, .14, dict(gx=.5, gz=.5, pupil=.6, br=.6), 'o'),
    (1.86, .12, dict(sq=-.75, x=-.03, gx=.5, gz=-.3, pupil=.5, wide=1.05, ba=.3, ly=.05, Ry=-.05), 'wobble'), (2.35, .12, dict(gx=-.5), None),
    (2.92, .08, dict(z=.10, sq=-.9, gx=0, gz=.8, pupil=.42), 'o'), (3.06, .10, dict(z=0, sq=.1), None), (3.35, .12, dict(gx=-.8, gz=.2), None),
    (3.80, .12, dict(gx=0, gz=0, pupil=.36, wide=1.18, br=1, ba=.35, ly=2.4, Ry=-2.4, sq=-.6, z=.05), 'scream'),
    (4.60, .01, dict(x=0, y=-.12, z=0, sq=-.1, wide=1, pupil=.9, gx=0, gz=.55, lid=.1, br=.1, ba=.15, lx=0, Rx=0, ly=2.5, Ry=-2.5), 'flat'),
    (5.06, .10, dict(sq=.25), None), (5.18, .35, dict(ly=.15, Ry=-.15, lx=-.2, Rx=-.2, sq=0, gz=0, lid=.45), 'smile'), (5.6, .3, dict(lid=1.0, br=.2, ba=.02), 'smile')] +
    [(5.75 + .30 * i, .22, dict(ry=.09 * (-1) ** i, sq=.14 * (i % 2)), None) for i in range(6)] + [
    (7.40, .01, dict(x=.22, ry=.05), None), (7.80, .12, dict(lid=.0, ry=0, sq=-.1, gx=-.6, gz=.1, pupil=.7, br=.5), 'flat'), (8.12, .10, dict(gx=-.9, gz=-.1, pupil=.4, wide=1.14, br=1, ba=.3, sq=-.35), 'o'),
    (8.85, .20, dict(gx=0, gz=0, pupil=.55, wide=1.0, br=0, ba=.2, sq=.12, lid=.42), 'flat')], blinks=(.95, 2.6, 9.5), dur=DUR, shiver=((3.80, 4.6, .012), (2.92, 3.2, .015)))
GA = P.Act(a, [
    (0.0, .01, dict(x=-.67, y=.02, z=0, rz=.42, gx=.6, gz=-.3, br=.5, ry=.10, lx=-1.3, Rx=-.3, lz=.2), 'grin'), (.4, .22, dict(ry=.02, sq=-.15), None), (.8, .22, dict(ry=.13, sq=.1), None), (1.35, .2, dict(ry=.03, gx=.9, gz=.1), 'smile'),
    (2.92, .08, dict(z=.08, sq=-.4), 'grin'), (3.05, .12, dict(z=0, sq=.15), None), (3.12, .22, dict(ry=.12, gx=.6, gz=-.3, br=.9, sq=0), None), (3.6, .2, dict(sq=-.15), None), (4.0, .2, dict(sq=.1), None),
    (4.60, .01, dict(x=-.70, y=.08, rz=.42, ry=.06, sq=0, br=.4), 'grin')] + [(4.8 + .28 * i, .2, dict(sq=.16 * (-1) ** i), 'grin' if i % 2 else 'o') for i in range(8)] + [
    (7.10, .2, dict(gz=-.8, gx=.3, sq=0, br=.2), 'flat'), (7.40, .01, dict(x=-.70, y=-.04, rz=.30, ry=.0, gx=.4, gz=-.2, Rx=-.3, sq=0), 'flat'), (7.55, .22, dict(Rx=-2.0, ry=.05, br=.9, gx=.6, gz=.1), 'smile'), (7.98, .16, dict(br=1, sq=-.12), 'grin'), (8.9, .3, dict(sq=.05), 'smile')], blinks=(1.1, 2.7, 7.0), dur=DUR)
GB = P.Act(b, [
    (0.0, .01, dict(x=.05, y=1.75, z=0, gz=-.2, br=.4, lx=-1.3, Rx=-1.3), 'grin'), (1.48, .22, dict(y=1.0, z=.06, x=.25), None), (1.70, .20, dict(y=.10, z=0, x=.66, rz=-.40, gx=-.5, gz=-.3), None), (1.92, .2, dict(sq=.2), None), (2.2, .2, dict(sq=0), 'smile'),
    (2.92, .08, dict(z=.08, sq=-.4), 'grin'), (3.05, .12, dict(z=0, sq=.15), None), (3.4, .2, dict(sq=0), None),
    (4.60, .01, dict(x=.80, y=.10, rz=-.42, sq=0, br=.4), 'smile')] + [(4.94 + .28 * i, .2, dict(sq=.16 * (-1) ** i), 'grin' if i % 2 else 'o') for i in range(8)] + [(7.4, .01, dict(x=1.12, gx=-.8, gz=-.2, sq=0), 'smile'), (8.0, .2, dict(br=.9), 'o'), (8.9, .3, dict(br=.5), 'smile')], blinks=(2.8, 7.3), dur=DUR)


def update(t):
    A.pose(t); GA.pose(t); GB.pose(t)
    for c, s in ((a, 1.22), (b, 1.28)):
        c.root.scale = tuple(v * s for v in c.root.scale)
    if not (1.30 <= t):
        K.show(b.root, False)
    op = K.ease((t - 1.30) / .22) * (1 - K.ease((t - 2.05) / .35)); al = 0; dim = 1
    if 2.92 <= t < 4.6:
        al = .55 + .45 * math.sin((t - 2.92) * 11); dim = .05 if t < 3.06 else .28
    EL.pose(op, al, dim)
    on = t >= 4.6; K.show(HP, on); HP.location.z = .33 + .42 * (1 - K.ease((t - 4.72) / .32)); pip.leaf.location.z = .56 if on else .6
    if on:
        K.show(pip.leaf, False)
    bpy.context.view_layer.update()
    ear = HP.matrix_world @ Vector((-.385, -.05, -.08)); hand = a.arms[1].matrix_world @ Vector((.075, -.07, -.20)); low = Vector((ear.x - .05, ear.y - .22, max(.19, ear.z - .30))); u = K.ease((t - 7.55) / .22)
    cab.pose(tuple(ear), tuple(low.lerp(hand, u) + Vector((0, -.02, .03 * u))), .10 + .16 * u, tilt=math.pi * (1 - u) - .12 * u, on=on, end=.10 - .32 * u, size=1.0 + .5 * u)


W = ((0, -3.50, 1.10), (0, 0, .80), 31, 1.8); C = ((0, -3.02, 1.02), (0, 0, .74), 31, 1.8)
D = ((-.17, -3.15, 1.02), (-.17, 0, .76), 31, 1.8)
SH = [dict(t0=0.0, cam=W, box=(0, 1, .14, .86)), dict(t0=2.88, cam=W, box=(0, 1, 0, 1)), dict(t0=4.60, cam=C, box=(0, 1, .08, .74)), dict(t0=7.40, cam=D, box=(0, 1, .08, .74))]
P.run_shots(update, SH, DUR, OUT)
