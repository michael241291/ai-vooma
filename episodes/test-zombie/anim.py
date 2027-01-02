"""Test 3 'danger vs small talk': zombies are about to grab Pip, a survey guy shows up, Pip quietly joins the zombies. 10.4 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import bpy
import pip_kit as K, pip2 as P, zombies as Z
OUT = sys.argv[1]; DUR = 10.4
P.setup(world='#FFD9A0', samples=6); bpy.context.scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value = .50
Z.street()
# id, size, x, y, hair style, colours
CFG = [(0, 2.55, .0, .95, 0, '#7BC950', '#4E9A3A'), (1, 1.72, -.80, .38, 2, '#8FD3A8', '#57A578'), (2, 1.85, .86, .36, 1, '#A4C639', '#789A1E'), (3, 1.35, -1.05, 1.75, 1, '#7BC950', '#4E9A3A'), (4, 1.35, 1.15, 1.8, 0, '#8FD3A8', '#57A578')]
ZB = [Z.Zombie(i, s, col=c, dark=d, style=st, big=i == 0, ps=1 if x < -.3 else -1, hair=('#3B2C4A', '#3B2C4A', '#B5532A', '#2E4A6B', '#6B2E3A')[i]) for i, s, x, y, st, c, d in CFG]
pip = P.Pip2(); sg = P.Pip2(col='#FF6FB0', dark='#E0508F', leaf=False, iris='#1F6F8B'); Z.sales_cap(sg); Z.badge(sg); CB = Z.clipboard(sg.root, (-.20, -.44, .15))
Y = -.95
flail = [(.12 * i, .11, dict(ly=(2.7 if i % 2 else 1.6), Ry=(-1.6 if i % 2 else -2.7), ry=.13 * (-1) ** i, z=.10 * (i % 2), x=-.02 + .05 * (-1) ** i), None) for i in range(1, 17)]
ZP = (-.42, -.28)                                    # Pip's spot in the zombie row
A = P.Act(pip, [(0.0, .01, dict(x=-.02, y=Y, z=0, gx=0, gz=.1, pupil=.38, wide=1.18, br=1, ba=.35, ly=2.6, Ry=-1.6, sq=-.3), 'scream')] + flail + [
    (2.10, .18, dict(x=-.38, ly=.9, Ry=-.9, ry=0, z=0, gx=.9, gz=.15, sq=.05, pupil=.55), 'scream'), (2.72, .10, dict(wide=1.0, br=.1, ba=.05, pupil=.72, ly=.3, Ry=-.3, sq=.15, lid=.18), 'flat'),
    (3.98, .01, dict(gx=.85, gz=.05, lid=.28, br=0), 'flat'), (4.95, .16, dict(gx=.35, gz=1.0, lid=0, br=.6, ry=.05), None), (5.50, .16, dict(gx=.9, gz=.05, lid=.25, br=0, ry=-.05), None), (6.05, .16, dict(gx=.35, gz=1.0, lid=0, br=.6, ry=.05), None), (6.55, .22, dict(gx=0, gz=0, lid=.45, br=0, ry=0, sq=.2), None),
    (6.98, .01, dict(y=Y, x=-.38, lid=.3), None), (7.08, .16, dict(x=-.42, y=-.62, z=.10, ry=-.10), None), (7.24, .14, dict(y=-.40, z=0, ry=.10), None), (7.40, .14, dict(y=ZP[1], x=ZP[0], ry=0, sq=.3), None), (7.60, .18, dict(sq=-.15, lx=-1.25, Rx=-1.25, ly=.3, Ry=-.3, lid=.38, gx=-.7, gz=.5, ry=.16, pupil=.8), 'o'), (7.95, .18, dict(gx=.6, gz=-.1), 'smile'), (8.30, .15, dict(gx=.8, gz=0, lid=.2), None),
    (9.14, .12, dict(lx=0, Rx=-.2, ly=2.35, gx=-.5, gz=.9, lid=0, ry=-.08, br=.7), 'flat'), (9.55, .1, dict(gx=.3, gz=1), 'o')], blinks=(3.4, 8.9), dur=DUR)
reach = lambda a, t0: [(t0 + .25 * i, .2, dict(rx=.10 + .06 * (i % 2), ry=a * (-1) ** i, lx=-1.50 + .40 * (i % 2), Rx=-1.10 - .40 * (i % 2), lz=.28, Rz=-.28), ('scream', 'grin')[i % 2]) for i in range(0, 9)]
ZA = []
for (i, s, x, y, st, c, d), z in zip(CFG, ZB):
    g = -.4 if i == 0 else 0; sd = -1 if x < 0 else 1; f = .03 * i
    k = [(0.0, .01, dict(x=x, y=y + .25, z=.74 if i == 0 else 0, gx=-.5 * sd if i else 0, gz=-.8, pupil=.62, wide=1.1, br=-.3, ba=-.5, lx=-1.5, Rx=-1.1, lz=.28, Rz=-.28, rz=-.25 * sd if i else 0), 'scream'), (.02, 1.6, dict(y=y), None)] + reach(.09 if i % 2 else -.08, .02 + f)
    k += [(2.28 + f, .14, dict(rx=0, ry=0, gx=.8 if x < .5 else -.5, gz=-.8, ba=0, br=.5, pupil=.8, wide=1.0, lx=-1.1, Rx=-1.1), 'o'), (2.9 + f, .2, dict(lx=-.5, Rx=-.5, lid=.15), 'flat'), (4.95, .15, dict(gx=-.5 if x > -.5 else .5), None), (5.5, .15, dict(gx=.8 if x < .5 else -.5), None), (6.05, .15, dict(gx=-.5 if x > -.5 else .5, br=.9), 'o'),
          (6.98, .01, dict(gx=-.6 if x > -.4 else .6, gz=-.7), 'flat'), (7.62 + f, .2, dict(lid=.1, br=.8), 'o'), (7.95 + f, .2, dict(lx=-1.5, Rx=-1.5, br=.1, lid=.2), 'smile'), (8.42 + f, .14, dict(gx=.8 if x < .5 else -.3, gz=-.7, lid=0, br=.8, pupil=.9), 'flat'), (8.86 + f, .12, dict(pupil=.5, wide=1.15, ba=.35, br=1), 'wobble'),
          (9.14 + 1.3 * f, .12, dict(**(dict(lx=-.5, ly=2.2, lz=0, Rx=-.2) if x > -.3 else dict(Rx=-.5, Ry=-2.2, Rz=0, lx=-.2)), gx=-.7 * (1 if i % 2 else -1), gz=.9, pupil=.7, wide=1, ba=.1, ry=-.06, x=x + (.10 if i == 0 else 0)), 'flat')] + [(9.5 + .22 * j + f, .12, dict(sq=.1 * (-1) ** j), ('o', 'smile', 'grin', 'o')[(j + i) % 4]) for j in range(4)]
    ZA.append(P.Act(z.c, k, blinks=(3.2 + .1 * i, 6.7 + .1 * i, 8.2 + .07 * i), dur=DUR))
B = P.Act(sg, [(0.0, .01, dict(x=1.8, y=-1.02, z=0, rz=-.42, gx=-.6, gz=.1, br=.6, lx=-1.3, Ry=-.3), 'smile'), (1.95, .40, dict(x=.40, ry=-.06), 'grin'), (2.55, .18, dict(Ry=-2.6), None), (2.80, .14, dict(Ry=-2.0), None), (2.98, .14, dict(Ry=-2.6), None), (3.2, .3, dict(Ry=-.3), 'smile'),
    (3.98, .01, dict(gx=-.7), 'grin'), (4.20, .2, dict(sq=-.15), 'o'), (4.5, .2, dict(sq=.1), 'grin'), (4.9, .3, dict(sq=0), 'smile'), (5.70, .2, dict(br=1, sq=-.15), 'grin'), (5.95, .2, dict(sq=.1), 'o'), (6.3, .2, dict(sq=0), 'grin'),
    (6.98, .01, dict(x=.44), 'smile'), (7.45, .3, dict(rz=-.15, gx=-.8, gz=.3), 'o'), (8.0, .2, dict(br=.2), 'flat'), (8.42, .3, dict(rz=-.55, gx=-.5, gz=1.0, br=1, lx=-1.9), 'grin'), (8.8, .2, dict(sq=-.15), 'o'), (9.1, .2, dict(sq=.1), 'grin'), (9.6, .2, dict(sq=-.05, br=.3), 'smile')], blinks=(3.7, 7.9), dur=DUR)


def update(t):
    A.pose(t); B.pose(t); CB.location.z = .15 + (.10 if t > 8.55 else 0) * min(1, (t - 8.55) / .2) + .008 * math.sin(t * 7); CB.rotation_euler = (-.25, 0, .15)
    for z, a, cf in zip(ZB, ZA, CFG):
        a.pose(t); sway = (.05 if t < 2.25 else .015) * math.sin(t * 7 + cf[0] * 1.7); z.c.root.rotation_euler.y += sway; z.fix(phone=t >= 9.16 + .039 * cf[0], wide=1.0)
    if t < 1.9:
        K.show(sg.root, False)


W = ((0, -3.95, .86), (0, 0, 1.06), 30, 3.2); C = ((.0, -3.72, .82), (.0, 0, 1.00), 30, 3.2)
SHOTS = [dict(t0=0.0, cam=W, box=(0, 1, 0, 1)), dict(t0=4.0, cam=C, box=(0, 1, 0, 1)), dict(t0=7.0, cam=W, box=(0, 1, 0, 1))]
P.run_shots(update, SHOTS, DUR, OUT)
