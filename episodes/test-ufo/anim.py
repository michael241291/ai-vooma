"""Test 2 'danger vs small talk': a UFO is beaming Pip up, a coworker shows up with a quick question, Pip lets go of the lamp post. 10.4 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import bpy
import pip_kit as K, pip2 as P, ufo as U
OUT = sys.argv[1]; DUR = 10.4
P.setup(world='#8C7BFF', samples=6); bpy.context.scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value = .40
U.field(); U.lamp_post(); bpy.context.scene.cycles.transparent_max_bounces = 10; bpy.context.scene.cycles.use_light_tree = False; SA = U.Saucer(); BE = U.Beam(); COW = U.cow()
pip = P.Pip2(); cw = P.Pip2(col='#2F9BFF', dark='#1F78D6', leaf=False, iris='#6B3A1E'); P.glasses(cw, '#1B1F3B'); U.tie(cw); U.side_hair(cw); LAP = U.laptop(cw.root, (.0, -.42, .055))
Y = -.45; X = -.23
flail = [(.12 * i, .11, dict(Ry=(-1.3 if i % 2 else -2.6), ry=-.30 + .13 * (-1) ** i, z=.40 + .07 * (i % 2)), None) for i in range(1, 17)]
A = P.Act(pip, [(0.0, .01, dict(x=X, y=Y, z=.42, ry=-.30, ly=1.75, Ry=-2.3, gx=0, gz=.1, pupil=.38, wide=1.18, br=1, ba=.35, sq=-.45), 'scream')] + flail + [
    (2.10, .18, dict(x=X - .04, z=.30, ry=-.10, Ry=-.9, gx=.9, gz=.1, sq=-.1, pupil=.55), 'scream'), (2.72, .10, dict(wide=1.0, br=.1, ba=.05, pupil=.72, Ry=-.4, sq=.1, lid=.18), 'flat'),
    (3.98, .01, dict(gx=.85, gz=.05, lid=.28, br=0), 'flat'), (4.95, .16, dict(gx=.15, gz=1.0, lid=0, br=.6, ry=-.02), None), (5.50, .16, dict(gx=.9, gz=.05, lid=.25, br=0, ry=-.12), None), (6.05, .16, dict(gx=.15, gz=1.0, lid=0, br=.6, ry=-.02), None), (6.55, .22, dict(gx=0, gz=0, lid=.45, br=0, ry=-.08, sq=.2), None),
    (6.98, .01, dict(lid=.35), None), (7.10, .14, dict(ly=.25, lid=0, gz=.1), 'smile'), (7.20, .30, dict(x=-.10, z=.44, ry=.06, Ry=-2.5), None), (7.50, .1, dict(Ry=-1.9), None), (7.62, .1, dict(Ry=-2.6, lid=.1), None), (7.74, .1, dict(Ry=-1.9), None), (7.86, .1, dict(Ry=-2.6), None)],
    blinks=(3.4,), dur=DUR)
# Pip again, this time as a passenger inside the dome (root in saucer space)
A2 = P.Act(pip, [(0.0, .01, dict(x=.27, y=-.16, z=-.30, gx=0, gz=0, Ry=-.3), 'smile'), (8.14, .24, dict(z=.12, Ry=-2.4), 'grin'), (8.45, .12, dict(Ry=-1.9, gx=.3, gz=-.7), 'smile'), (8.62, .12, dict(Ry=-.4), None), (9.0, .12, dict(lid=.3), 'flat'), (9.5, .1, dict(lid=0, pupil=.38, wide=1.18, br=1, ba=.35, ly=2.4, Ry=-2.4, sq=-.3), 'scream')], dur=DUR, shiver=((9.5, 10.4, .012),))
AL = P.Act(SA.al, [(0.0, .01, dict(x=0, y=-.10, z=.07, gx=-.2, gz=-1, pupil=.85, br=-.2, ba=-.5, ly=2.2, Ry=-2.2), 'grin')] + [(.25 * i, .2, dict(ly=2.5 if i % 2 else 1.7, Ry=-1.7 if i % 2 else -2.5, sq=.15 * (-1) ** i), None) for i in range(1, 9)] + [
    (2.30, .16, dict(gx=.7, gz=-.9, ba=0, br=.5, pupil=1.0, ly=.5, Ry=-.5, sq=0), 'o'), (2.75, .12, dict(lid=.1), 'flat'), (4.95, .15, dict(gx=-.3, gz=-1), None), (5.5, .15, dict(gx=.8, gz=-.9), None), (6.05, .15, dict(gx=-.3, gz=-1, br=.8), 'o'),
    (7.2, .15, dict(gx=-.1, gz=-1, br=1, lid=0), 'o'), (7.7, .15, dict(x=-.24), 'smile'), (8.14, .2, dict(x=-.27, gx=.9, gz=0, br=.5), 'grin'), (8.60, .14, dict(gx=.6, gz=-.9, pupil=.8), 'smile'), (8.95, .12, dict(pupil=.5, br=1, ba=.35, wide=1.1), 'wobble'), (9.25, .1, dict(gx=-.6, gz=-.3), None), (9.5, .1, dict(gx=.3, gz=-.7, pupil=.36, wide=1.18, ly=2.4, Ry=-2.4, sq=-.3), 'scream')], blinks=(3.3, 6.9), dur=DUR, shiver=((9.5, 10.4, .012),))
B = P.Act(cw, [(0.0, .01, dict(x=1.7, y=-.80, z=0, rz=-.42, gx=-.6, gz=.1, br=.6, lx=-1.25, Rx=-1.25, lz=-.3, Rz=.3), 'smile'), (1.95, .40, dict(x=.42, ry=-.06), 'grin'), (2.55, .18, dict(sq=-.15), 'o'), (2.80, .2, dict(sq=.1), 'grin'), (3.2, .3, dict(sq=0), 'smile'),
    (3.98, .01, dict(gx=-.7, gz=.2), 'grin'), (4.20, .2, dict(sq=-.15), 'o'), (4.5, .2, dict(sq=.1), 'grin'), (4.9, .3, dict(sq=0), 'smile'), (5.70, .2, dict(br=1, sq=-.15), 'grin'), (5.95, .2, dict(sq=.1), 'o'), (6.3, .2, dict(sq=0), 'grin'),
    (6.98, .01, dict(x=.44), 'smile'), (7.30, .5, dict(gx=-.6, gz=1, ry=-.10), 'o'), (8.02, .2, dict(br=.2), 'flat'), (8.42, .3, dict(gx=-.5, gz=1.0, br=1, rx=-.10), 'grin'), (8.8, .2, dict(sq=-.15), 'o'), (9.1, .2, dict(sq=.1), 'grin'), (9.6, .2, dict(sq=-.1), None)], blinks=(3.7, 7.9), dur=DUR)


def kv(keys, t):
    v = keys[0][2]
    for a, d, to in keys:
        if t >= a:
            u = P.back((t - a) / d); v = tuple(p + (q - p) * u for p, q in zip(v, to)) if isinstance(to, tuple) else v + (to - v) * u
    return v


SZ = [(0, .01, 1.74), (.02, 1.9, 1.60), (2.25, .2, 1.66), (7.95, .12, 1.58), (8.10, .25, 1.64), (8.95, .15, 1.70), (9.5, .25, 1.78)]
KB = [(0, .01, 1.0), (2.25, .15, .55), (7.15, .15, 1.0), (8.0, .2, .30), (9.5, .1, 1.0)]


def clock(t):            # beam runs fast, freezes to slow while the coworker talks, then fast again
    return t * 1.5 if t < 2.2 else 3.3 + (t - 2.2) * .45 if t < 7.1 else 5.505 + (t - 7.1) * 1.5


def update(t):
    w = .5 if 2.3 < t < 7.1 else 1.0; sh = .012 * math.sin(t * 95) if t > 9.5 else 0; bob = .025 * math.sin(t * 3); wob = (.06 * math.sin(t * 9) if t < 2.25 else .02 * math.sin(t * 2.5)) + (.07 * math.sin(t * 14) if t > 9.5 else 0)
    SA.root.scale = (1.05, 1.05, 1.05); sx, sy, sz = .0 + sh, .28, kv(SZ, t) + bob; SA.pose((sx, sy, sz), t, rx=.14, ry=wob, sp=8 if t < 2.25 or t > 9.5 else 2.5, panic=t > 9.5); BE.pose(-.04, .28, sz - .27, clock(t), k=kv(KB, t))
    AL.pose(t); SA.al.root.scale = tuple(v * 1.10 for v in SA.al.root.scale)
    inside = t >= 8.06; pip.root.parent = SA.root if inside else None
    if inside:
        A2.pose(t); pip.root.scale = tuple(v * .80 for v in pip.root.scale)
    else:
        A.pose(t)
        if 2.3 < t < 7.1:
            pip.root.location.z += .035 * math.sin(t * 4)
        if t > 7.50:
            u = min(1, (t - 7.50) / .52); pip.root.location.z += .92 * u * u; s = 1 - .35 * u * u; pip.root.scale = tuple(v * s for v in pip.root.scale); pip.root.location.y += .68 * u
        if t > 8.0:
            K.show(pip.root, False)
    u = min(1, t / 1.75); K.show(COW, t < 1.75); COW.location = (.47 - .40 * u * u, -.30 + .2 * u, .42 + .95 * u ** 1.6); COW.rotation_euler = (.15, .25 + .9 * t, -.35); s = .84 * (1 - .55 * u ** 3); COW.scale = (s, s, s)
    B.pose(t); LAP.location.z = .055 + .008 * math.sin(t * 7)
    if t < 1.9:
        K.show(cw.root, False)


W = ((0, -3.85, .92), (0, 0, 1.17), 30, 2.8); C = ((.0, -3.62, .90), (.0, 0, 1.11), 30, 2.8)
SHOTS = [dict(t0=0.0, cam=W, box=(0, 1, 0, 1)), dict(t0=4.0, cam=C, box=(0, 1, 0, 1)), dict(t0=7.0, cam=W, box=(0, 1, 0, 1))]
P.run_shots(update, SHOTS, DUR, OUT)
