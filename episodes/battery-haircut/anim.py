"""Social Battery #5: the hair salon. Small talk from both sides, a perm nobody asked for, "I love it"; the beanie cannot keep the secret. 10 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import bpy
import pip_kit as K, pip2 as P, pip3_sets as S
OUT = sys.argv[1]; DUR = 10.0; X = 12.0
P.setup()
P.snow_street()                                                   # built around 0, then moved to X
for o in list(bpy.data.objects):
    if o.parent is None:
        o.location.x += X
SL = [o for o in bpy.data.objects if o.type == 'LIGHT']
for cx, cz, k in ((-.85, 2.15, 1.0), (.75, 1.95, .8), (.1, 2.45, .9)):
    for dx, dz, q in ((-.26, 0, .20), (0, .08, .28), (.27, .01, .21)):
        K.sphere((X + cx * 1.5 + dx * k * 1.5, 5.2, cz * 1.35 + dz * k), q * k * 1.4, m=K.mat('#FFFFFF', .9, emit=.8, name='skynCl'), seg=24).scale = (1.2, .3, .8)
for px, py, q in ((-.02, 1.75, .95), (-1.02, 1.0, .75), (1.12, 1.15, .85)):
    for k in range(3):
        K.cone((X + px, py, q * (.35 + .36 * k)), q * (.42 - .10 * k), .02, q * .55, m=P.soft('#1F8A55', .85, bump=.8, bscale=40, name='pineS'), verts=32); K.cone((X + px, py, q * (.52 + .36 * k)), q * (.24 - .06 * k), .015, q * .24, m=P.soft('#F4F8FF', .75, name='snowS'), verts=32)
S.salon(0.0); S.salon_chair((0, 0, 0)); IL = [o for o in bpy.data.objects if o.type == 'LIGHT' and o not in SL]
pip = P.Pip2(); rol = S.rollers(pip); pm = S.perm(pip); bn = S.beanie(pip)
h = P.Pip2(col='#8B5CF6', dark='#6A3BD8', leaf=False, iris='#2B6E4F'); S.quiff(h); P.moustache(h, '#C2307A'); P.bow_tie(h, '#FFC93C')
g = P.Pip2(col='#19C3D6', dark='#0E93A6', leaf=False, iris='#5B2E0F'); S.ponytail(g)
n = P.Pip2(col='#8AC926', dark='#5E9A12', leaf=False, iris='#3B2412'); P.glasses(n, '#FF4D5E'); P.bow_tie(n, '#FF4D5E')
sc, b1, b2 = S.scissors(); dr = S.hairdryer(); pf = S.Puffs((0, -.05, 1.12), n=20, out=.55); pf2 = S.Puffs((X, 0, .92), n=18, out=.62)
SEAT = .22
A = P.Act(pip, [
    (0.0, .01, dict(x=0, y=-.04, z=SEAT, gx=-.85, gz=.25, pupil=.72, ba=.2, br=.3, sq=.05, rz=-.05, lx=-.2, Rx=-.2, ly=.15, Ry=-.15), 'wobble'),
    (1.50, .14, dict(gx=.85, gz=.35, pupil=.6, br=.5, rz=.06), 'o'), (1.85, .14, dict(ry=-.10, lid=.45, ba=.35, sq=.1), 'wobble'),
    (2.80, .10, dict(ry=0, lid=0, sq=-.55, z=SEAT + .05, gz=.95, gx=0, pupil=.45, br=1, rz=0), 'o'), (3.05, .16, dict(sq=.1, z=SEAT), None), (3.40, .12, dict(gx=-.8, gz=.3), None),
    (3.72, .12, dict(gx=.8), None), (3.98, .12, dict(gx=0, gz=0, pupil=.40, wide=1.14, br=.9, ba=.35, sq=-.15, Rx=-1.7, Rz=.2), 'grin'),
    (4.92, .01, dict(x=X, y=-.10, z=0, sq=.1, wide=1, pupil=1, gx=-.7, gz=0, lid=.15, br=.2, ba=.1, Rx=-.2, Rz=0), 'flat'), (5.25, .12, dict(gx=.7), None), (5.60, .25, dict(gx=0, gz=.1, lid=.2, br=.4), 'smile'),
    (6.15, .4, dict(lid=1.0, ba=.05, sq=.2), 'smile'), (7.25, .10, dict(lid=0, gz=.9, pupil=.6, sq=0, br=.7), 'flat'),
    (7.80, .10, dict(sq=-.7, gz=1.0, pupil=.45, wide=1.08, br=1), 'o'), (8.05, .16, dict(sq=.15), None), (8.32, .22, dict(gx=.9, gz=.2, sq=0, x=X - .22), 'o'),
    (8.75, .14, dict(gx=0, gz=0, pupil=.42, wide=1.10, br=.6, ba=.35, sq=.05), 'wobble')], blinks=(.8, 5.45, 9.35), dur=DUR, shiver=((1.9, 2.8, .006), (4.0, 4.92, .008), (7.3, 7.8, .012), (8.8, 10, .006)))
H = P.Act(h, [
    (0.0, .01, dict(x=-.72, y=-.16, z=.04, rz=.42, gx=.6, gz=.15, br=.5, ry=.08, lx=-.4, Rx=-2.5, Rz=.1), 'grin'), (.45, .22, dict(ry=.01, sq=-.15), None), (.9, .22, dict(ry=.10, sq=.1), None), (1.4, .2, dict(ry=.0, sq=0), 'smile'),
    (2.80, .12, dict(sq=-.35, br=1, ry=-.06, x=-.80), 'grin'), (3.05, .2, dict(sq=.1, ry=.08, x=-.74, lx=-1.6), None), (3.4, .2, dict(sq=-.12), None), (3.75, .2, dict(sq=.08), None), (4.1, .2, dict(sq=-.1), None), (4.5, .2, dict(sq=.05), None)], blinks=(1.2, 2.4, 3.9), dur=DUR)
G = P.Act(g, [
    (0.0, .01, dict(x=1.7, y=-.16, z=.04, rz=-.42, gx=-.6, gz=.15, br=.4, lx=-2.5, lz=.1, Rx=-.3), 'smile'), (1.32, .28, dict(x=.78, ry=-.08), 'grin'), (1.9, .2, dict(sq=-.12), None), (2.3, .2, dict(sq=.08), None),
    (2.80, .12, dict(sq=-.35, br=1, ry=.06, x=.84), 'o'), (3.05, .2, dict(sq=.1, ry=-.06, x=.78), 'grin'), (3.5, .2, dict(sq=-.12), None), (3.9, .2, dict(sq=.08), None), (4.3, .2, dict(sq=-.08), None)], blinks=(1.7, 3.3), dur=DUR)
N = P.Act(n, [(0.0, .01, dict(x=X + 1.8, y=.05, z=0, rz=-.42, gx=-.6, gz=.2, br=.5, lx=-.3, Rx=-.3), 'grin'), (8.30, .30, dict(x=X + .56, y=-.05, ry=-.06), None), (8.75, .2, dict(sq=-.18, lx=-1.7, gz=.5), None), (9.1, .2, dict(sq=.08), None), (9.5, .2, dict(sq=-.12), None)], dur=DUR)


def spring(u, f=20, k=6):
    return 0 if u <= 0 else 1 - math.exp(-k * u) * math.cos(f * u)


def update(t):
    A.pose(t); H.pose(t); G.pose(t); N.pose(t); inn = t < 4.92
    for o in SL: o.hide_render = inn
    for o in IL: o.hide_render = not inn
    for c, s in ((h, 1.36), (g, 1.28), (n, 1.20)):
        c.root.scale = tuple(v * s for v in c.root.scale)
    for c, on in ((h, inn), (g, 1.28 <= t < 4.92), (n, t > 8.28)):
        if not on:
            K.show(c.root, False)
    pip.leaf.location.z = .6; K.show(rol, t < 2.82); K.show(pm, 2.82 <= t < 4.92 or t >= 7.76); K.show(bn, not inn)
    s = spring(t - 2.80) if inn else 1.08 * spring(t - 7.76); w = .035 * math.sin(t * 24) * math.exp(-3 * max(0, t - (2.8 if inn else 7.76))); pm.scale = (max(.02, s * (1 + w)), max(.02, s), max(.02, s * (1 - w)))
    K.show(pip.leaf, False)
    q = K.ease((t - 7.22) / .5); bn.scale = (1 + .10 * q + .02 * math.sin(t * 70) * q, 1 + .10 * q, 1 + .38 * q + .05 * math.sin(t * 52) * q); bn.location = (0, 0, .54); bn.rotation_euler = (0, 0, 0)
    if t >= 7.76:                                                 # beanie launched, lands on the perm sideways
        u = t - 7.76; z = .54 + 3.4 * u - 4.6 * u * u; bn.scale = (1, 1, 1); land = z < 1.02 and u > .3; bn.location = (.02 + min(u, .60) * .20, 0, max(1.02, z) if u > .3 else z); bn.rotation_euler = (0, (.35 if land else .35 + 6.283 * (1 - min(1, u / .60))), 0)
    bpy.context.view_layer.update()
    K.show(sc, False); K.show(dr, 1.28 <= t < 4.92)
    p = S.hand(h, 1); sc.location = (p.x + .01, p.y - .07, p.z + .05); sc.rotation_euler = (0, .55, 0); a = .10 + .16 * abs(math.sin(t * 9)) * (t < 1.4); b1.rotation_euler = (0, a, 0); b2.rotation_euler = (0, -a, 0)
    p = S.hand(g, 0); dr.location = (p.x + .02, p.y - .20, p.z + .05); dr.rotation_euler = (.0, -.10 + .05 * math.sin(t * 40) * (1.7 < t < 2.8), 0)
    pf.pose(t - 2.80); pf2.pose(t - 7.76)


W = ((0, -4.05, 1.12), (0, 0, .88), 31, 1.8); C = ((X, -3.45, 1.02), (X, 0, .86), 31, 1.8)
SH = [dict(t0=0.0, cam=W, box=(0, 1, .14, .82)), dict(t0=4.92, cam=C, box=(0, 1, .12, .64)), dict(t0=7.72, cam=C, box=(0, 1, .12, 1))]
P.run_shots(update, SH, DUR, OUT)
