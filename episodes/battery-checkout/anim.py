"""Social Battery #12: the chatty checkout lane. Pip escapes to the self-checkout, a robot with no questions... until the siren goes off and the whole store looks at him. 10 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import bpy
from mathutils import Vector
import pip_kit as K, pip2 as P, pip3_sets as S, pip4_sets as Q, pip6_sets as W6
OUT = sys.argv[1]; DUR = 10.0; X = 9.0; ASK = 2.80; CUT = 4.60; ERR = 7.88; Z = .30
P.setup()
with Q.Group() as ga:
    ST = W6.lane(); IT = [W6.grocery(i) for i in (0, 1, 3, 2, 4)]
with Q.Group() as gb:
    SC = W6.SelfCheckout(X); BG = [W6.grocery(i) for i in (0, 1, 3)]
pip = P.Pip2()
a = P.Pip2(col='#37C871', dark='#1F9A52', leaf=False, iris='#5B2E0F'); W6.visor(a); S.ponytail(a, '#7B3FF2')
b = P.Pip2(col='#FF7FB6', dark='#E05A97', leaf=False, iris='#1F5FA8'); P.hair_bun(b, '#F4E6C8'); P.glasses(b, '#1B1F3B')
g1 = P.Pip2(col='#5AC8FA', dark='#2E9FD6', leaf=False, iris='#5B2E0F'); S.beanie(g1, '#FFC93C')
A = P.Act(pip, [
    (0.0, .01, dict(x=.02, y=-.06, z=Z, gx=-.85, gz=.15, pupil=.68, ba=.2, br=.4, sq=.0, rz=-.05, lx=-.4, Rx=-.4), 'wobble'), (.55, .14, dict(gx=0, gz=-.6), None), (.95, .14, dict(gx=-.8, gz=.15), None),
    (1.42, .14, dict(gx=.85, gz=.2, pupil=.6, br=.7), 'o'), (1.85, .14, dict(gx=.3, gz=-.75), None), (2.2, .14, dict(gx=.85, gz=.2, lid=.3, sq=.12), 'flat'),
    (ASK + .04, .12, dict(gx=-.8, gz=.3, lid=0, pupil=.5, br=1, sq=-.1), 'wobble'), (3.2, .12, dict(gx=.8), None), (3.5, .12, dict(gx=0, gz=0, pupil=.34, wide=1.14, ba=.38, sq=-.25, lx=-.2, Rx=-.2), 'scream'), (4.16, .14, dict(wide=1, sq=.45, gz=-.5), 'flat'), (4.30, .28, dict(z=-.62), None),
    (CUT - .02, .01, dict(x=X + .30, y=-.02, z=Z, rz=.10, sq=.1, wide=1, pupil=.9, gx=-.6, gz=-.1, lid=.25, br=.5, ba=.05, lx=-1.1, Rx=-.3), 'smile'),
    (5.00, .18, dict(lx=-1.45, ry=-.08, gz=-.4), None), (5.25, .18, dict(lx=-1.0, ry=.03), 'grin'), (5.75, .18, dict(lx=-1.45, ry=-.08), None), (6.00, .18, dict(lx=-1.0, ry=.03), None), (6.50, .18, dict(lx=-1.45, ry=-.08), None), (6.75, .2, dict(lx=-1.0, ry=.03, lid=.6), 'smile'), (7.25, .2, dict(gx=-.5, gz=.2, lid=.15, ry=-.05), 'grin'),
    (ERR + .02, .08, dict(x=X + .10, sq=-.35, gx=-.8, gz=.3, lid=0, pupil=.36, wide=1.14, br=1, ba=.35, ry=.08, rz=0, lx=-2.4, Rx=-2.4), 'scream'), (8.42, .12, dict(gx=.8, gz=.1, sq=-.1), 'wobble'), (8.85, .12, dict(gx=-.85), None), (9.25, .14, dict(gx=0, gz=0, lid=.35, sq=.2, lx=-.3, Rx=-.3), 'flat'), (9.65, .14, dict(gx=-.7, lid=.1, br=.5), 'wobble')],
    blinks=(1.25, 2.6, 7.1), dur=DUR, shiver=((3.5, 4.16, .009), (ERR + .1, 9.2, .007)))
GA = P.Act(a, [
    (0.0, .01, dict(x=-.74, y=.0, z=.22, rz=.38, gx=.6, gz=-.1, br=.8, ry=.08, lx=-.9, Rx=-1.3), 'grin'), (.4, .2, dict(ry=.0, sq=-.14), None), (.8, .2, dict(ry=.08, sq=.08), None), (1.35, .2, dict(ry=.02, sq=0), 'smile'),
    (ASK - .02, .16, dict(br=1, ry=.16, sq=-.1, x=-.66, Rx=-1.7), 'grin'), (3.2, .18, dict(ry=.05, sq=.1), None), (3.6, .18, dict(ry=.16, sq=-.1), None), (4.0, .18, dict(ry=.05, sq=.05), None), (4.34, .14, dict(gz=-.7, sq=0), 'o')], blinks=(1.1, 2.4), dur=DUR)
GB = P.Act(b, [
    (0.0, .01, dict(x=.78, y=.02, z=.22, rz=-.38, gx=-.3, gz=-.8, br=.4, ry=-.02, lx=-.6, Rx=-.5), 'smile'), (1.38, .18, dict(ry=-.12, br=1, lx=-1.7, gx=-.6, gz=-.1), 'grin'), (1.8, .18, dict(sq=-.14, ry=-.03), None), (2.2, .18, dict(sq=.08, ry=-.11), None), (2.65, .16, dict(sq=0, ry=0), 'smile'), (ASK + .4, .2, dict(br=1, ry=-.08, gz=.0), 'grin'), (4.34, .14, dict(gz=-.7), 'o')], blinks=(.8, 3.2), dur=DUR)
# end: everybody leans in to look
E1 = P.Act(a, [(0, .01, dict(x=X + 1.7, y=-.10, z=.24, rz=-.45, gx=-.7, gz=0, br=1, lx=-1.0, Rx=-1.0, ry=-.25), 'o'), (8.44, .24, dict(x=X + .82, ry=-.05), 'grin'), (8.85, .16, dict(sq=-.12, ry=-.13), None), (9.15, .16, dict(sq=.08, ry=-.02), None), (9.5, .16, dict(sq=-.12, ry=-.13), None), (9.8, .16, dict(sq=.05), None)], blinks=(9.3,), dur=DUR)
E2 = P.Act(g1, [(0, .01, dict(x=X - 1.9, y=.95, z=.10, rz=.35, gx=.7, gz=0, br=1, ry=.25), 'o'), (8.30, .24, dict(x=X - .16, z=.55, ry=.10), None), (9.2, .2, dict(ry=.02), None)], blinks=(9.05,), dur=DUR)
E3 = P.Act(b, [(0, .01, dict(x=X + 1.9, y=1.0, z=.50, rz=-.30, gx=-.6, gz=0, br=1, ry=-.25), 'o'), (8.24, .24, dict(x=X + .62, z=.57, ry=-.08), None), (9.3, .2, dict(ry=-.02), None)], blinks=(9.55,), dur=DUR)
SCAN = [(4.95, 0), (5.70, 1), (6.45, 2)]                              # (pick-up time, item): hand carries it over the glass


def update(t):
    g = t < CUT - .001; ga.show(g); gb.show(not g); e = t >= ERR - .001; A.pose(t); cast = (a, b, g1)
    (GA if g else E1).pose(t); (GB if g else E3).pose(t); E2.pose(t)
    for c, s in zip(cast, (1.24, 1.22, 1.15, 1.15)):
        c.root.scale = tuple(v * s for v in c.root.scale); 
        if not (c in (a, b) if g else e):
            K.show(c.root, False)
    if g:
        ph = t * .16; W6.run_belt(ST, ph)
        for i, it in enumerate(IT):
            x = 1.5 - ((i * .46 + .36 + ph * 2.8) % 2.9); it.location = (x, -.60, .296); it.scale = (.86,) * 3 if i == 0 else (1.05,) * 3
    else:
        q = t - ERR; f = (.5 + .5 * math.cos(q * 2 * math.pi * 1.7)) if e else 0; SC.alarm(f, e); bpy.context.view_layer.update(); h = S.hand(pip, 0)
        for i, it in enumerate(BG):
            rest = Vector((X + (.66, .52, .74, .62)[i], -.42 + (0, -.16, -.14, .12)[i], .30)); it.scale = (.72,) * 3; it.rotation_euler = (0, 0, (-.2, 0, 0, .2)[i]); it.location = rest
        for (ts, i) in SCAN:
            bag = Vector((X - .30 - .17 * i, -.50 - .03 * i, .302)); rest = BG[i].location.copy(); glass = Vector((X - .02, -.48, .36))
            if ts <= t < ts + .26:
                u = K.ease((t - ts) / .26); BG[i].location = rest.lerp(glass, u) + Vector((0, 0, .16 * math.sin(u * math.pi)))
            elif ts + .26 <= t < ts + .60:
                u = K.ease((t - ts - .26) / .34); BG[i].location = glass.lerp(bag, u) + Vector((0, 0, .10 * math.sin(u * math.pi)))
            elif t >= ts + .60:
                BG[i].location = bag
    bpy.context.view_layer.update()


W = ((0, -3.65, 1.42), (0, 0, .93), 31, 2.2); C = ((X, -3.65, 1.36), (X, 0, .94), 31, 2.2)
SH = [dict(t0=0.0, cam=W, box=(0, 1, .12, .68)), dict(t0=ASK, cam=W, box=(0, 1, .12, .68)), dict(t0=CUT, cam=C, box=(0, 1, .12, .62)), dict(t0=ERR, cam=C, box=(0, 1, 0, 1))]
P.run_shots(update, SH, DUR, OUT)
