"""Social Battery #9: the restaurant sings to the wrong table and Pip is too polite to say so. He slides under the table... where the real birthday girl is hiding. 10 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import bpy
import pip_kit as K, pip2 as P, pip3_sets as S, pip4_sets as Q, pip5_sets as R
OUT = sys.argv[1]; DUR = 10.0; X = 9.0; Z = R.SEATZ; SING = 2.80; CUT = 4.64; LIT = 7.72
P.setup()
with Q.Group() as gd:
    R.diner(); R.table_cloth(); CK, FL = R.cake(s=1.08)
with Q.Group() as gu:
    U = R.Under(X); PL = R.slice_plate((X + .10, -.62, 0))
pip = P.Pip2(); HAT = P.party_hat(pip, '#3A86FF', '#FFE066')
a = P.Pip2(col='#37C871', dark='#1F9A52', leaf=False, iris='#5B2E0F'); R.waiter_hat(a); P.moustache(a, '#2B1B12'); P.bow_tie(a, '#E23E57')
b = P.Pip2(col='#FF7FB6', dark='#E05A97', leaf=False, iris='#1F5FA8'); S.quiff(b, '#7B3FF2'); P.bow_tie(b, '#E23E57')
g1 = P.Pip2(col='#5AC8FA', dark='#2E9FD6', leaf=False, iris='#5B2E0F'); P.glasses(g1, '#1B1F3B'); g2 = P.Pip2(col='#FFD23F', dark='#E0A800', leaf=False, iris='#2B6E4F'); P.hair_bun(g2, '#D8D3E3'); g3 = P.Pip2(col='#B37BFF', dark='#8A52DD', leaf=False, iris='#2B6E4F'); P.cap(g3, '#FF5A5F')
k = P.Pip2(col='#8C6BFF', dark='#6A48E0', leaf=False, iris='#1F5FA8'); R.crown(k); CU = R.cupcake()
BU = P.Burst((0, -.25, 1.05), n=46, up=1.35, out=1.0, floor=.31, seed=5)
A = P.Act(pip, [
    (0.0, .01, dict(x=.02, y=-.02, z=Z, gx=-.85, gz=.1, pupil=.70, ba=.2, br=.4, sq=.0, rz=-.05, lx=-.5, Rx=-.5), 'wobble'), (.55, .14, dict(gx=.0, gz=-.6), None), (.95, .14, dict(gx=-.8, gz=.2), None),
    (1.45, .14, dict(gx=-.5, gz=.15, br=.8, ba=.3, pupil=.62, Rx=-1.7, Ry=.25), 'o'), (1.75, .12, dict(Rx=-2.0), 'flat'), (1.95, .12, dict(Rx=-1.7), 'o'), (2.2, .14, dict(gx=.75, gz=.2), 'flat'), (2.5, .14, dict(Rx=-.6, Ry=0, lid=.3), 'wobble'),
    (SING + .04, .12, dict(gx=.8, gz=.35, lid=0, pupil=.5, br=1), 'o'), (3.15, .08, dict(sq=.35), None), (3.23, .14, dict(sq=0, gx=-.8, gz=.5), 'wobble'), (3.55, .12, dict(gx=0, gz=0, pupil=.34, wide=1.14, br=1, ba=.35, sq=-.25), 'scream'),
    (4.12, .12, dict(lid=.4, sq=.1), 'flat'), (4.24, .30, dict(z=-.62), None),
    (CUT - .02, .01, dict(x=X - .28, y=0, z=0, sq=.2, wide=1, pupil=.9, gx=.0, gz=-.2, lid=.3, br=.3, ba=.1, lx=-.7, Rx=-.7), 'flat'), (5.05, .3, dict(lid=1.0, sq=.3), 'smile'), (5.7, .3, dict(sq=.0, ry=.05), None), (6.3, .3, dict(ry=-.05, sq=.12), None), (6.9, .3, dict(ry=0, lid=0, gz=-.7, sq=0), 'grin'),
    (LIT + .02, .10, dict(gx=.85, gz=.1, pupil=.42, wide=1.12, br=1, ba=.3, sq=-.25, ry=-.08), 'o'), (8.55, .16, dict(lid=.38, wide=1, sq=.1, pupil=.7, ry=0), 'flat'), (9.15, .18, dict(lid=.1, ry=.06, br=.5, ba=0, pupil=.9), 'smile'), (9.5, .2, dict(sq=-.1), None)],
    blinks=(1.3, 2.7, 8.95), dur=DUR, shiver=((3.55, 4.12, .009), (LIT, 8.3, .006)))
GA = P.Act(a, [
    (0.0, .01, dict(x=-.72, y=-.02, z=.22, rz=.38, gx=.6, gz=-.1, br=.7, ry=.08, lx=-.4, Rx=-1.35), 'grin'), (.4, .2, dict(ry=.0, sq=-.14), None), (.8, .2, dict(ry=.08, sq=.08), None), (1.4, .2, dict(ry=.02, sq=0), 'smile'),
    (SING, .16, dict(br=1, lx=-2.7, sq=-.12), 'grin'), (3.1, .16, dict(ry=.10, sq=.1), None), (3.4, .16, dict(ry=-.04, sq=-.12), None), (3.7, .16, dict(ry=.10, sq=.1), None), (4.0, .16, dict(ry=-.04, sq=-.12), None), (4.36, .14, dict(ry=.04, sq=0, gz=-.6, lx=-.6), 'o')], blinks=(1.1, 2.4), dur=DUR)
GB = P.Act(b, [
    (0.0, .01, dict(x=.76, y=.02, z=.22, rz=-.38, gx=-.6, gz=-.1, br=.6, ry=-.02, lx=-1.1, Rx=-1.1), 'smile'), (.5, .12, dict(sq=-.1), None), (.9, .12, dict(sq=.1), None), (1.5, .2, dict(sq=0), None),
    (SING - .02, .14, dict(br=1, lx=-2.6, Rx=-2.6, ry=-.10, sq=-.14), 'grin'), (3.1, .16, dict(ry=.05, sq=.1), None), (3.4, .16, dict(ry=-.10, sq=-.12), None), (3.7, .16, dict(ry=.05, sq=.1), None), (4.0, .16, dict(ry=-.10, sq=-.12), None), (4.36, .14, dict(ry=-.04, sq=0, gz=-.6, lx=-.6, Rx=-.6), 'o')], blinks=(.7, 2.1), dur=DUR)
GS = [P.Act(c, [(0.0, .01, dict(x=x, y=.98, z=.05, gx=-x * .5, gz=-.3, br=.8, rz=x * -.25), 'grin'), (SING + d, .22, dict(z=.93, lx=-2.5, Rx=-2.5), 'grin'), (3.25 + d, .16, dict(ry=.09, sq=-.1), None), (3.55 + d, .16, dict(ry=-.09, sq=.1), None), (3.85 + d, .16, dict(ry=.09, sq=-.1), None), (4.15 + d, .16, dict(ry=0, sq=0), None)], blinks=(3.4 + d,), dur=DUR) for c, x, d in ((g1, -.62, .06), (g2, .02, .0), (g3, .64, .12))]
KK = P.Act(k, [(0, .01, dict(x=X + .46, y=.0, z=0, rz=-.32, gx=-.6, gz=0, br=.4, lid=.25, lx=-1.2, Rx=-1.2), 'smile'), (LIT + .5, .16, dict(br=.9, lid=0, sq=-.1), 'smile'), (8.4, .2, dict(sq=.05), None), (9.1, .2, dict(ry=-.07, br=.7), 'grin'), (9.55, .2, dict(sq=-.1), None)], blinks=(8.1, 9.3), dur=DUR)


def update(t):
    A.pose(t); GA.pose(t); GB.pose(t); KK.pose(t); d = t < CUT - .001; gd.show(d); gu.show(not d); lit = t >= LIT - .001
    for c, q in zip((g1, g2, g3), GS):
        q.pose(t); c.root.scale = tuple(v * 1.1 for v in c.root.scale)
        if not d or t < SING:
            K.show(c.root, False)
    for c, s in ((a, 1.24), (b, 1.22), (k, 1.0)):
        c.root.scale = tuple(v * s for v in c.root.scale)
    if not d:
        K.show(a.root, False); K.show(b.root, False)
    if not lit:
        K.show(k.root, False)
    hat = t >= 2.96; K.show(HAT, hat); K.show(pip.leaf, not hat)
    if hat:
        u = max(0, 1 - (t - 2.96) / .20); HAT.location = (0, 0, .59 + .9 * u * u); HAT.rotation_euler = (0, .12 + .8 * u, 0)
    CK.location = (-.40, -.62, .302)
    for i, f in enumerate(FL):
        f.scale = (.8, .8, 1.6 + .25 * math.sin(t * 23 + i * 2))
    BU.pose(t - SING - .04 if d else -1, g=3.6); U.light(lit); K.show(CU, lit)
    bpy.context.view_layer.update()
    if lit:
        p = S.hand(k, 0); q = S.hand(k, 1); CU.location = (p.x + .05, p.y - .20, p.z - .04)


W = ((0, -3.65, 1.42), (0, 0, .93), 31, 2.2); C = ((X, -3.15, .90), (X, 0, .66), 31, 2.2)
SH = [dict(t0=0.0, cam=W, box=(0, 1, .20, .66)), dict(t0=SING, cam=W, box=(0, 1, .16, .86)), dict(t0=CUT, cam=C, box=(0, .82, .12, .60)), dict(t0=LIT, cam=C, box=(0, 1, .12, .62))]
P.run_shots(update, SH, DUR, OUT)
