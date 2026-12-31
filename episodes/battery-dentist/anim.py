"""Social Battery #10: the dentist only asks questions while your mouth is full. Pip escapes into a gas-mask dream on a cloud, nods in his sleep... and has agreed to dinner. 10 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import bpy
from mathutils import Vector
import pip_kit as K, pip2 as P, pip3_sets as S, pip4_sets as Q, pip5_sets as R
OUT = sys.argv[1]; DUR = 10.0; X = 9.0; Z = .27; CUT = 4.60; BACK = 8.12
P.setup()
with Q.Group() as gc:
    R.clinic()
with Q.Group() as gd:
    DR = R.Dream(X)
pip = P.Pip2(); BIB = R.bib(pip); CHK = K.sphere((-.215, -.150, .215), .150, m=pip.m, parent=pip.root, seg=32)
a = P.Pip2(col='#22B8C8', dark='#1590A0', leaf=False, iris='#5B2E0F'); P.moustache(a, '#F4F1FA'); R.head_mirror(a); R.scrubs(a)
b = P.Pip2(col='#FFD23F', dark='#E0A800', leaf=False, iris='#2B6E4F'); S.ponytail(b, '#A8481A'); R.scrubs(b, '#FF9EC4', '#FFFFFF')
MR, MH = R.tool_mirror(); TU = K.cyl((0, 0, 0), .024, 1.0, m=P.soft('#BFF3EC', .2, coat=1, name='tub'), verts=18); DB, DT = R.drill(); GM = R.gas_mask(); HO = K.cyl((0, 0, 0), .026, 1.0, m=P.soft('#FFFFFF', .4, coat=.4, name='gm2'), verts=18)
A = P.Act(pip, [
    (0.0, .01, dict(x=0, y=-.04, z=Z, gx=-.85, gz=.25, pupil=.70, ba=.3, br=.6, sq=.0, lx=-.3, Rx=-.3, ly=.25, Ry=-.25), 'scream'), (.7, .14, dict(gx=-.2, gz=-.5), None), (1.0, .14, dict(gx=-.85, gz=.2), None),
    (1.5, .14, dict(gx=.85, gz=.3, pupil=.6, br=.8), None), (2.1, .14, dict(gx=.3, gz=-.5, lid=.35), None), (2.5, .14, dict(gx=.85, gz=.2, lid=.1), None),
    (2.86, .12, dict(gx=-.7, gz=.4, lid=0, pupil=.5, br=1), None), (3.3, .12, dict(gx=.7), None), (3.6, .12, dict(gx=0, gz=0, pupil=.34, wide=1.14, sq=-.25, ba=.4), None), (4.08, .14, dict(gz=-.6, wide=1.05, sq=0, pupil=.5), None), (4.26, .26, dict(lid=.75, gz=.2, sq=.15, br=0, ba=0, wide=1), None),
    (CUT - .02, .01, dict(x=X, y=-.04, z=.33, sq=.25, wide=1, pupil=.9, gx=0, gz=0, lid=1.0, br=.4, ba=.1, lx=-.2, Rx=-.2, ly=.95, Ry=-.95), 'smile'), (5.0, .5, dict(sq=.05), None), (5.8, .7, dict(ry=.09), None), (6.6, .5, dict(ry=0), None),
    (7.20, .16, dict(rx=.24, sq=.15), 'grin'), (7.40, .16, dict(rx=-.04, sq=-.05), None), (7.60, .16, dict(rx=.24, sq=.15), None), (7.80, .16, dict(rx=0, sq=0), 'smile'),
    (BACK - .02, .01, dict(x=0, z=Z, rx=0, ry=-.05, lid=.35, pupil=.55, gx=-.6, gz=.2, br=.6, ba=.3, sq=.1, ly=.2, Ry=-.2), 'wobble'), (8.42, .12, dict(lid=0, pupil=.38, wide=1.14, br=1, sq=-.25), None), (8.95, .12, dict(gx=.8), None), (9.4, .14, dict(gx=0, gz=0, lid=.35, wide=1, sq=.15), None)],
    blinks=(1.25, 2.75), dur=DUR, shiver=((3.6, 4.08, .009), (8.42, 9.4, .006)))
GA = P.Act(a, [
    (0.0, .01, dict(x=-.76, y=-.04, z=0, rz=.40, gx=.6, gz=-.1, br=.7, ry=.08, lx=-.3, Rx=-1.55), 'grin'), (.4, .2, dict(ry=.0, sq=-.12), None), (.8, .2, dict(ry=.08, sq=.08), None), (1.4, .2, dict(ry=.02, sq=0), 'smile'),
    (2.80, .16, dict(br=1, ry=.10, sq=-.12, Rx=-1.7), 'grin'), (3.2, .18, dict(ry=.02, sq=.1), None), (3.6, .18, dict(ry=.12, sq=-.12), None), (4.05, .16, dict(ry=.02, sq=0, gz=0), 'o'),
    (BACK - .02, .01, dict(ry=.10, br=1, lx=-2.6, Rx=-2.6, gz=0), 'grin'), (8.5, .18, dict(ry=-.02, sq=-.14), None), (8.85, .18, dict(ry=.10, sq=.1), None), (9.2, .18, dict(ry=-.02, sq=-.14), None), (9.6, .18, dict(ry=.08, sq=.05), None)], blinks=(1.1, 2.4, 3.9, 9.0), dur=DUR)
GB = P.Act(b, [
    (0.0, .01, dict(x=.78, y=-.02, z=0, rz=-.40, gx=-.6, gz=-.1, br=.4, ry=-.02, lx=-1.45, Rx=-.3), 'smile'), (1.42, .2, dict(ry=-.10, br=1), 'grin'), (1.8, .2, dict(sq=-.14, ry=-.02), None), (2.2, .2, dict(sq=.08, ry=-.10), None), (2.7, .2, dict(sq=0, ry=0), 'smile'),
    (3.9, .16, dict(lx=-1.75, ry=-.10), 'smile'), (BACK - .02, .01, dict(lx=-1.2, Rx=-1.2, ry=-.04, br=.9), 'grin'), (8.7, .18, dict(sq=-.12, ry=-.10), None), (9.1, .18, dict(sq=.08, ry=0), None), (9.5, .18, dict(sq=-.1, ry=-.08), None)], blinks=(.9, 3.2, 9.3), dur=DUR)


def update(t):
    A.pose(t); GA.pose(t); GB.pose(t); r = t < CUT - .001 or t >= BACK - .001; gc.show(r); gd.show(not r); late = t >= BACK - .001
    for c, s in ((a, 1.36), (b, 1.30)):
        c.root.scale = tuple(v * s for v in c.root.scale)
        if not r:
            K.show(c.root, False)
    K.show(BIB, r); K.show(CHK, late)
    if not r:
        pip.root.location.z += DR.pose(t) + .012 * math.sin(t * 2)
    bpy.context.view_layer.update()
    m = pip.root.matrix_world @ Vector((0, -.30, .19)); work = r and not late and t < 4.10
    for o in (MR, MH, TU):
        K.show(o, work)
    dr = r and not late and 2.80 <= t < 4.10; K.show(DB, dr); K.show(DT, dr); gm = r and not late and t >= 4.0; K.show(GM, gm); K.show(HO, gm)
    if work:
        h = S.hand(a, 1); w = .012 * math.sin(t * 9); tip = m + Vector((-.062 + w, -.03, .022)); s0 = h + Vector((-.02, -.07, -.02)); d = (tip - s0); R.link(MR, s0 - d * .25, tip); MH.location = tip; MH.rotation_euler = (math.pi / 2 - .3, .3, 0)
        h = S.hand(b, 0); R.link(TU, h + Vector((.10, -.10, .10)), m + Vector((.045, -.01, -.02 - w)))
    if dr:
        h = S.hand(a, 0); u = K.ease((t - 2.80) / .16); j = .006 * math.sin(t * 120); c = Vector((-.50, -.62, .50 - .5 * (1 - u) + j)); R.link(DB, c + Vector((-.10, -.03, .06)), c + Vector((.10, .03, .0))); R.link(DT, c + Vector((.10, .03, 0)), c + Vector((.20, .06, -.03)))
    if gm:
        u = K.ease((t - 4.0) / .16); q = m + Vector((.0, -.035, .02)); h = S.hand(b, 0) + Vector((0, -.08, 0)); GM.location = h.lerp(q, u); GM.scale = (.95,) * 3; R.link(HO, GM.location + Vector((0, -.11, 0)), h + Vector((.18, -.05, -.10)))


W = ((0, -3.60, 1.22), (0, 0, .90), 31, 2.2); C = ((X, -3.35, 1.00), (X, 0, .80), 31, 2.2)
SH = [dict(t0=0.0, cam=W, box=(0, 1, .14, .66)), dict(t0=2.80, cam=W, box=(0, 1, .14, .66)), dict(t0=CUT, cam=C, box=(0, 1, .08, .62)), dict(t0=BACK, cam=W, box=(0, 1, .14, .68))]
P.run_shots(update, SH, DUR, OUT)
