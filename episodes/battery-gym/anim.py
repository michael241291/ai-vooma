"""Social Battery #8: the gym on January 1st. Every treadmill is free except the ones next to Pip; he sprints off the belt into a dark, silent yoga room that turns out to be a full class. 10 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import bpy
import pip_kit as K, pip2 as P, pip3_sets as S, pip4_sets as Q
OUT = sys.argv[1]; DUR = 10.0; X = 11.0; D = .14; CUT = 4.68; LIT = 7.96
P.setup()
with Q.Group() as gg:
    Q.gym(); BL = [Q.treadmill(x, 0, rails=False) for x in (-.86, 0, .86)]
    SCR = [K.plane((x, -.749, .135), .36, .10, P.digits('gym' + n, n)) for x, n in ((-.86, '2.0'), (0, '3.0'), (0, '99.9'), (.86, '0.0'))]
    for y, xs in ((1.75, (-.86, 0, .86)), (3.1, (-.95, 0, .95))):
        for x in xs:
            Q.treadmill(x, y, col='#FFC93C')
with Q.Group() as gy:
    ST = Q.Studio(X)
    for x, y, c in ((0, -.05, '#22B8A8'), (-.98, .05, '#FFC93C'), (.98, .05, '#FF5A8A'), (-.52, 1.35, '#3A86FF'), (.52, 1.35, '#FFC93C')):
        Q.mat(X + x, y, c)
pip = P.Pip2(); hb = Q.sweatband(pip); FT = Q.feet(pip)
a = P.Pip2(col='#FFD23F', dark='#E0A800', leaf=False, iris='#2B6E4F'); S.ponytail(a, '#FF4FA3'); Q.sweatband(a, '#22C3D6', '#FFFFFF'); FA = Q.feet(a)
b = P.Pip2(col='#4C6BFF', dark='#3049D0', leaf=False, iris='#5B2E0F'); P.moustache(b, '#2B1B12'); Q.sweatband(b, '#FF3B5C', '#FFFFFF'); DB = Q.dumbbell(s=1.25, col='#FF5A8A')
i1 = P.Pip2(col='#FF7FB6', dark='#E05A97', leaf=False, iris='#2B6E4F'); P.hair_bun(i1, '#6B3A1E'); i2 = P.Pip2(col='#37C871', dark='#1F9A52', leaf=False, iris='#5B2E0F'); Q.sweatband(i2, '#FFC93C', '#FFFFFF')
b1 = P.Pip2(col='#B37BFF', dark='#8A52DD', leaf=False, iris='#1F5FA8'); S.quiff(b1, '#FFD23F'); b2 = P.Pip2(col='#5AC8FA', dark='#2E9FD6', leaf=False, iris='#5B2E0F'); P.glasses(b2, '#1B1F3B')
CLS = (i1, i2, b1, b2)
A = P.Act(pip, [
    (0.0, .01, dict(x=0, y=0, z=D, gx=-.85, gz=.25, pupil=.72, ba=.2, br=.3, sq=.0, rz=-.05, lx=-.8, Rx=-.8), 'wobble'),
    (1.55, .14, dict(gx=.85, gz=.35, pupil=.6, br=.5, rz=.05), 'o'), (2.05, .14, dict(gx=0, gz=0, lid=.4, rz=0), 'flat'),
    (2.86, .12, dict(gx=-.8, gz=.3, lid=0, pupil=.5, br=.8), 'wobble'), (3.25, .12, dict(gx=.8), None), (3.62, .12, dict(gx=0, gz=0, pupil=.36, wide=1.14, br=1, ba=.35, sq=-.3), 'scream'),
    (4.18, .14, dict(ly=1.7, Ry=-1.7), None),
    (CUT - .02, .01, dict(x=X, y=-.05, z=.024, sq=.15, wide=1, pupil=.9, gx=-.6, gz=0, lid=.1, br=.2, ba=.05, lx=-.3, Rx=-.3, ly=.3, Ry=-.3), 'flat'), (4.95, .12, dict(gx=.6), None), (5.25, .30, dict(gx=0, lid=1.0, sq=.25, ly=.95, Ry=-.95), 'smile'), (6.0, .6, dict(sq=.05), None),
    (LIT + .02, .08, dict(lid=0, sq=-.3, pupil=.42, wide=1.14, br=1, ba=.3, gz=.1), 'o'), (LIT + .30, .12, dict(ly=.1, Ry=-.1, sq=.2), None), (8.50, .12, dict(gx=-.9), 'wobble'), (8.95, .12, dict(gx=.9), None), (9.40, .12, dict(gx=0, gz=0, pupil=.38), 'wobble')],
    blinks=(1.2, 2.6, 8.4), dur=DUR, shiver=((3.62, 4.3, .008), (8.5, 10, .006)))
GA = P.Act(a, [
    (0.0, .01, dict(x=-.80, y=-.04, z=D, rz=.42, gx=.6, gz=-.15, br=.6, ry=.08, lx=-.7, Rx=-.7), 'grin'), (1.4, .2, dict(ry=.0), 'smile'), (2.80, .16, dict(ry=.13, br=1, x=-.74, Ry=-2.5), 'grin'), (3.62, .2, dict(gz=0), None), (4.30, .10, dict(gx=.75, gz=.6, ry=0, x=-.80, Ry=-.1, br=1), 'o')], blinks=(1.0, 2.4, 3.8), dur=DUR)
GB = P.Act(b, [
    (0.0, .01, dict(x=1.9, y=-.04, z=D, rz=-.42, gx=-.6, gz=-.1, br=.4, lx=-1.3, Rx=-.3), 'smile'), (1.36, .24, dict(x=.80, ry=-.06), 'grin'), (1.62, .1, dict(sq=.25), None), (1.75, .16, dict(sq=0), None), (2.1, .2, dict(sq=-.12, lx=-2.0), None), (2.4, .2, dict(sq=.06, lx=-1.3), None),
    (2.85, .2, dict(ry=0, sq=0), 'smile'), (3.2, .2, dict(ry=-.10, lx=-1.9), 'grin'), (3.6, .2, dict(sq=-.1, lx=-1.3), None), (4.30, .10, dict(gx=-.75, gz=.6, br=1, ry=0, sq=0), 'o')], blinks=(2.3, 3.4), dur=DUR)
C1 = P.Act(i1, [(0, .01, dict(x=X - .86, y=.02, z=.024, rz=.40, gx=.7, gz=-.1, br=.8, lid=0, lx=-.3, Rx=-.3), 'grin'), (LIT + .25, .18, dict(ry=.08, x=X - .78, Ry=-2.4), None), (8.6, .2, dict(sq=-.14), None), (8.95, .2, dict(sq=.08), None), (9.3, .2, dict(sq=-.1), None), (9.7, .2, dict(sq=.05), None)], blinks=(9.1,), dur=DUR)
C2 = P.Act(i2, [(0, .01, dict(x=X + .88, y=.02, z=.024, rz=-.40, gx=-.7, gz=-.1, br=.6, lx=-.3, Rx=-.3), 'smile'), (8.75, .18, dict(ry=-.10, x=X + .78, br=1, ly=2.4), 'grin'), (9.15, .2, dict(sq=-.14), None), (9.5, .2, dict(sq=.08), None)], blinks=(8.6,), dur=DUR)
C3 = P.Act(b1, [(0, .01, dict(x=X - .44, y=1.35, z=.024, rz=.10, gx=.3, gz=-.2, br=.6), 'grin'), (8.4, .2, dict(ry=.05), None), (9.0, .2, dict(ry=-.05), None), (9.5, .2, dict(ry=.05), None)], blinks=(9.3,), dur=DUR)
C4 = P.Act(b2, [(0, .01, dict(x=X + .44, y=1.35, z=.024, rz=-.10, gx=-.3, gz=-.2, br=.6), 'smile'), (8.5, .2, dict(ry=-.05), None), (9.1, .2, dict(ry=.05), 'grin'), (9.6, .2, dict(ry=-.05), None)], blinks=(8.8,), dur=DUR)


def phase(t):                                                    # Pip's stride count: jog, then faster, then a panicked sprint
    p = 0.0; n = max(1, int(t * 100))
    for i in range(n):
        s = i * t / n; p += (2.2 + 1.0 * K.ease((s - 1.5) / .3) + 5.2 * K.ease((s - 3.5) / .35)) * t / n
    return p


def update(t):
    g = t < CUT - .001; gg.show(g); gy.show(not g)
    SCR[1].hide_render = not (g and t < 3.62); SCR[2].hide_render = not (g and t >= 3.62)
    A.pose(t); GA.pose(t); GB.pose(t)
    for c in (C1, C2, C3, C4):
        c.pose(t)
    for c, s in ((a, 1.22), (b, 1.30), (i1, 1.24), (i2, 1.24), (b1, 1.15), (b2, 1.15)):
        c.root.scale = tuple(v * s for v in c.root.scale)
    lit = t >= LIT - .001
    K.show(pip.leaf, False)
    if not g:
        K.show(a.root, False); K.show(b.root, False)
    for c in CLS:
        if g or not lit:
            K.show(c.root, False)
    if not (g and t >= 1.34):
        K.show(b.root, False)
    K.show(DB, False)                                           # the dumbbell covered Pip's eye
    if g:
        ph = phase(t); amp = 1.0 + .3 * K.ease((t - 3.5) / .3); r = pip.root
        Q.run_feet(FT, ph, amp); r.location.z += .035 * abs(math.sin(ph * 2 * math.pi)); r.rotation_euler.y += .035 * math.sin(ph * 2 * math.pi)
        if t < 4.18:
            pip.arms[0].rotation_euler = (-.8 + .7 * math.sin(ph * 2 * math.pi), 0, 0); pip.arms[1].rotation_euler = (-.8 - .7 * math.sin(ph * 2 * math.pi), 0, 0)
        if t > 3.55:                                             # drifts back, then the belt throws him
            u = K.ease((t - 3.55) / .7); r.location.y += .28 * u
        if t > 4.22:
            u = (t - 4.22) / .46; r.location.y += 1.6 * u; r.location.z += 2.9 * u - 1.3 * u * u; r.rotation_euler.x = 4.6 * u; r.rotation_euler.y = .7 * u
        qa = t * 2.3; Q.run_feet(FA, qa, .9); a.root.location.z += .03 * abs(math.sin(qa * 2 * math.pi))
        if t < 2.8:
            a.arms[0].rotation_euler = (-.8 + .6 * math.sin(qa * 2 * math.pi), 0, 0); a.arms[1].rotation_euler = (-.8 - .6 * math.sin(qa * 2 * math.pi), 0, 0)
        Q.belt(BL[0], 0, qa * .5); Q.belt(BL[1], 0, ph * .5); Q.belt(BL[2], 0, 0)
    else:
        Q.run_feet(FT, 0, 0); up = K.ease((t - 5.6) / 1.3) * (1 if t < LIT else 0)
        if t < LIT:                                              # so relaxed he floats
            pip.root.location.z += up * (.17 + .025 * math.sin(t * 2.6))
        else:
            v = t - LIT; pip.root.location.z += max(0, .20 - 4.0 * v * v)
        for o in FT:
            o.location.y = -.06; o.location.z = .035; o.rotation_euler = (0, 0, 0)
        ST.light(1 if lit else 0, t); ST.dim.data.energy = 22 if not lit else 4
    bpy.context.view_layer.update()
    if g and t >= 1.34:
        p = S.hand(b, 0); DB.location = (p.x + .07, p.y - .06, p.z); DB.rotation_euler = (.1 * math.sin(t * 8), .3, 1.35)


W = ((0, -3.75, 1.30), (0, 0, .93), 31, 2.2); C = ((X, -3.55, 1.20), (X, 0, .82), 31, 2.2)
SH = [dict(t0=0.0, cam=W, box=(0, 1, .12, .68)), dict(t0=4.18, cam=W, box=(0, 1, .12, 1)), dict(t0=CUT, cam=C, box=(0, 1, 0, 1)), dict(t0=LIT, cam=C, box=(0, 1, .14, .70))]
P.run_shots(update, SH, DUR, OUT)
