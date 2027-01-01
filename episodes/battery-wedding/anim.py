"""Social Battery #11: garden wedding. "You're next!", "Still single?", the crowd throws Pip in the air. He escapes to the cake table... and the bouquet finds him. 10 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import bpy
from mathutils import Vector
import pip_kit as K, pip2 as P, pip3_sets as S, pip4_sets as Q, pip6_sets as W6
OUT = sys.argv[1]; DUR = 10.0; X = 9.0; TOSS = 2.80; CUT = 4.64; HIT = 8.00; Z = .30
P.setup()
with Q.Group() as ga:
    W6.dusk(0); W6.arch(0); W6.dance_floor(0)
with Q.Group() as gb:
    W6.dusk(X, 5); W6.cake_table(X); PL, SL = W6.cake_bite(); PL.location = (X + .44, -.50, Z); PL.scale = (.95,) * 3
pip = P.Pip2(); P.bow_tie(pip, '#2B3A8C')
a = P.Pip2(col='#9B6BFF', dark='#7646DE', leaf=False, iris='#2B6E4F'); W6.fascinator(a); W6.pearls(a); P.glasses(a, '#FF4FA3')
b = P.Pip2(col='#2EC4B6', dark='#1C978C', leaf=False, iris='#5B2E0F'); W6.top_hat(b); P.moustache(b, '#F4F1FA'); P.bow_tie(b, '#FF5A8A')
d = P.Pip2(col='#FFD23F', dark='#E0A800', leaf=False, iris='#1F5FA8'); W6.veil(d)
BQ = W6.bouquet(1.25); FK, BT = W6.fork(); CF = P.Confetti(0, n=34, top=1.75, seed=4, y=(-.8, .8)); BU = P.Burst((X + .05, -.25, 1.05), n=34, cols=('#FF5A7F', '#FFC2D4', '#FFF1E3'), up=1.2, out=1.0, floor=.31, seed=5)
THROW = [(2.84, .50), (3.40, .50), (3.96, .56)]                      # crowd toss: (start, seconds)


def toss(t):
    for t0, l in THROW:
        u = (t - t0) / l
        if 0 <= u < 1:
            return 4 * u * (1 - u)
    return 0


BITE = [5.05, 5.75, 6.45, 7.10]
eat = []
for q in BITE:
    eat += [(q, .18, dict(Rx=-1.95, Ry=.85, gz=-.3, gx=0), 'o'), (q + .24, .10, dict(Rx=-1.0, Ry=.1, sq=.18, lid=.9), 'smile'), (q + .38, .10, dict(sq=-.05), None), (q + .50, .10, dict(sq=.12, lid=.35, gz=-.5), None)]
A = P.Act(pip, [
    (0.0, .01, dict(x=.02, y=-.06, z=.02, gx=-.85, gz=.25, pupil=.66, ba=.25, br=.5, sq=.05, rz=-.05, lx=-.3, Rx=-.3, ly=.1, Ry=-.1), 'wobble'), (.35, .10, dict(ry=-.07), None), (.50, .10, dict(ry=.05), None), (.65, .10, dict(ry=-.07), None), (.80, .12, dict(ry=0), None),
    (1.42, .14, dict(gx=.85, gz=.35, pupil=.55, br=.9), 'o'), (1.85, .14, dict(gx=.3, gz=-.7, lid=.25, sq=.15), 'flat'), (2.3, .14, dict(gx=-.7, gz=.1), None), (2.60, .12, dict(gx=0, gz=0, lid=0), 'wobble'),
    (TOSS - .02, .01, dict(x=0, ly=1.0, Ry=-1.0, pupil=.40, wide=1.12, br=1, ba=.3, sq=-.2, gx=0, gz=-.3), 'scream'), (3.40, .10, dict(rz=.25), None), (3.96, .10, dict(rz=-.25, pupil=.33), None),
    (CUT - .02, .01, dict(x=X + .05, y=-.05, z=Z, rz=0, sq=.15, wide=1, pupil=1.05, gx=-.1, gz=-.6, br=.5, ba=.05, lid=.1, lx=-1.0, Rx=-1.0, ly=.0, Ry=0), 'grin')] + eat + [
    (HIT - .30, .14, dict(gx=.0, gz=.95, lid=0, pupil=.7, Rx=-.9, Ry=0, sq=-.1), 'o'), (HIT, .05, dict(sq=.85, gz=.6, pupil=.36, wide=1.12, br=.9, ba=.35), 'wobble'), (HIT + .12, .14, dict(sq=-.1), None), (HIT + .42, .10, dict(sq=.25, gz=0), None),
    (HIT + .60, .16, dict(gx=.85, gz=.25, sq=.05), None), (9.25, .16, dict(gx=0, gz=0, lid=.42, wide=1, pupil=.6, sq=.15), 'flat'), (9.62, .16, dict(gx=-.6, lid=.2), 'wobble')],
    blinks=(1.2, 2.5), dur=DUR, shiver=((TOSS, CUT - .1, .008), (HIT + .6, 9.25, .007)))
GA = P.Act(a, [
    (0.0, .01, dict(x=-.74, y=-.04, z=0, rz=.40, gx=.6, gz=-.1, br=.8, ry=.08, lx=-.4, Rx=-1.25, Ry=-.25), 'grin'), (.35, .10, dict(ry=.02, Ry=-.10), None), (.50, .10, dict(ry=.10, Ry=-.3), None), (.65, .10, dict(ry=.02, Ry=-.10), None), (.80, .12, dict(ry=.08, Ry=-.2), None), (1.4, .2, dict(ry=.0, sq=0, Rx=-.5, Ry=0), 'smile')] +
    [q for t0, l in THROW for q in ((t0 - .10, .08, dict(sq=.25, Rx=-1.7, lx=-1.7, br=1, gz=0), 'grin'), (t0, .10, dict(sq=-.25, Rx=-2.7, lx=-2.7, gz=.7), 'grin'))], blinks=(1.1, 2.3), dur=DUR)
GB = P.Act(b, [
    (0.0, .01, dict(x=.78, y=.0, z=0, rz=-.40, gx=-.6, gz=-.1, br=.4, ry=-.02, lx=-.5, Rx=-.4), 'smile'), (1.38, .18, dict(ry=-.12, br=1, lx=-1.3), 'grin'), (1.75, .18, dict(sq=-.14, ry=-.03), None), (2.15, .18, dict(sq=.08, ry=-.11), None), (2.55, .16, dict(sq=0, ry=0), 'smile')] +
    [q for t0, l in THROW for q in ((t0 - .10, .08, dict(sq=.25, Rx=-1.7, lx=-1.7, br=1, gz=0), 'grin'), (t0, .10, dict(sq=-.25, Rx=-2.7, lx=-2.7, gz=.7), 'grin'))], blinks=(.7, 2.35), dur=DUR)
GD = P.Act(d, [(0, .01, dict(x=X + 1.75, y=-.02, z=.14, rz=-.42, gx=-.6, gz=.1, br=1, lx=-1.5, Rx=-2.5), 'grin'), (HIT + .42, .26, dict(x=X + .70), 'grin'), (8.95, .16, dict(sq=-.14, ry=-.09), None), (9.25, .16, dict(sq=.1, ry=.02), None), (9.55, .16, dict(sq=-.14, ry=-.09), None), (9.82, .16, dict(sq=.05), None)], blinks=(9.1,), dur=DUR)


def update(t):
    A.pose(t); GA.pose(t); GB.pose(t); GD.pose(t); g = t < CUT - .001; ga.show(g); gb.show(not g)
    for c, s in ((a, 1.30), (b, 1.28), (d, 1.28)):
        c.root.scale = tuple(v * s for v in c.root.scale)
    if g:
        K.show(d.root, False); h = toss(t); pip.root.location.z += .46 * h; pip.root.rotation_euler.y += .16 * math.sin(t * 11) * (h > 0)
    else:
        K.show(a.root, False); K.show(b.root, False)
        if t < HIT + .3:
            K.show(d.root, False)
    CF.pose(t - TOSS + 3, g and t >= TOSS - .001); K.show(FK, not g); K.show(PL, not g); SL.scale = (1, 1, 1)
    bpy.context.view_layer.update()
    if not g:
        k = sum(1 for q in BITE if t >= q); SL.scale = (1 - .13 * k, 1 - .13 * k, 1 - .05 * k); q = S.hand(pip, 1); FK.location = (q.x, q.y - .045, q.z); FK.rotation_euler = (.25, -.55, 0)
        K.show(BT, any(x <= t < x + .22 for x in BITE)); K.show(BQ, t >= HIT - .42); ho = pip.root.matrix_world @ Vector((.02, -.03, .60))
        if t < HIT:
            u = (HIT - t) / .42; BQ.location = (X + .05 + .55 * u, -.08, ho.z + .16 + 1.15 * u * (2 - u)); BQ.rotation_euler = (0, 3.14 + 5.0 * u, 0)
        else:
            v = t - HIT; hop = .17 * max(0, 4 * (v / .36) * (1 - v / .36)) if v < .36 else 0; w = math.exp(-5 * v) * math.sin(v * 16); BQ.location = (ho.x, ho.y, ho.z + .10 + hop); BQ.rotation_euler = (-.25, -.38 + .5 * w, 0)
    else:
        K.show(BQ, False)
    BU.pose(t - HIT - .02 if not g else -1, g=3.2)


W = ((0, -3.60, 1.22), (0, 0, .90), 31, 2.2); C = ((X, -3.55, 1.20), (X, 0, .92), 31, 2.2)
SH = [dict(t0=0.0, cam=W, box=(0, 1, .12, .66)), dict(t0=TOSS, cam=W, box=(0, 1, .06, .92)), dict(t0=CUT, cam=C, box=(.16, 1, .14, .66)), dict(t0=HIT - .44, cam=C, box=(0, 1, .10, 1))]
P.run_shots(update, SH, DUR, OUT)
