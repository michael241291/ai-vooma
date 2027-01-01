"""Test 1 'danger vs small talk': a shark is about to eat Pip, the neighbour paddles over for a chat, Pip picks the shark. 10.4 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import bpy
import pip_kit as K, pip2 as P, sea as S, pip3_sets as P3
OUT = sys.argv[1]; DUR = 10.4
P.setup(world='#9FD8FF'); bpy.context.scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value = .55
SEA = S.Sea(); SH = S.Shark(1.22)
pip = P.Pip2(); S.donut_ring(pip); r1 = S.splash_ring(seed=1)
nb = P.Pip2(col='#8B5CF6', dark='#6D3FE0', leaf=False, iris='#2B6E4F'); S.donut_ring(nb, '#FFD23F', '#FFD23F', spr=False); P3.straw_hat(nb); P.glasses(nb, '#FF4D5E'); r2 = S.splash_ring(seed=2); r3 = S.splash_ring(22, seed=3)
flail = [(.12 * i, .11, dict(ly=(2.5 if i % 2 else 1.5), Ry=(-1.5 if i % 2 else -2.5), ry=.10 * (-1) ** i, z=.05 * (i % 2)), None) for i in range(1, 17)]
A = P.Act(pip, [(0.0, .01, dict(x=0, y=-.62, z=0, gx=0, gz=.1, pupil=.38, wide=1.18, br=1, ba=.35, ly=2.5, Ry=-1.5, sq=-.3), 'scream')] + flail + [
    (2.10, .18, dict(x=-.40, ly=.9, Ry=-.9, ry=0, z=0, gx=.9, gz=.25, sq=.05, pupil=.55), 'scream'), (2.72, .10, dict(wide=1.0, br=.1, ba=.05, pupil=.72, ly=.5, Ry=-.5, sq=.18, lid=.18), 'flat'),
    (3.98, .01, dict(x=-.40, y=-.62, gx=.85, gz=.2, lid=.28, br=0), 'flat'), (4.95, .16, dict(gx=-.55, gz=1.0, lid=0, br=.6, ry=.05), None), (5.50, .16, dict(gx=.9, gz=.2, lid=.25, br=0, ry=-.05), None), (6.05, .16, dict(gx=-.55, gz=1.0, lid=0, br=.6, ry=.05), None), (6.55, .22, dict(gx=0, gz=0, lid=.45, br=0, ry=0, sq=.2), None),
    (6.98, .01, dict(x=-.40, y=-.62), None), (7.10, .14, dict(sq=.6), None), (7.24, .22, dict(sq=-.5, z=.72, y=.15, x=-.32), None), (7.44, .20, dict(sq=.35, z=.36, y=.95, x=-.24), None), (7.66, .16, dict(sq=0, lid=.15, gz=-.1, Ry=-2.5), 'smile'), (7.80, .1, dict(Ry=-2.0), None), (7.90, .1, dict(Ry=-2.6), None),
    (9.52, .01, dict(lid=0, pupil=.38, wide=1.18, br=1, ba=.35, ly=2.5, Ry=-2.5, sq=-.3), 'scream')], blinks=(3.4,), dur=DUR, shiver=((9.5, 10.4, .010),))
B = P.Act(nb, [(0.0, .01, dict(x=2.3, y=-.80, z=0, rz=-.45, gx=-.6, gz=-.1, br=.6, lx=-1.2), 'smile'), (1.95, .40, dict(x=.42, ry=-.06), 'grin'), (2.55, .18, dict(Ry=-2.6), None), (2.80, .14, dict(Ry=-2.0), None), (2.98, .14, dict(Ry=-2.6), None), (3.2, .3, dict(Ry=-.2), 'smile'),
    (3.98, .01, dict(x=.42, y=-.78, rz=-.40, gx=-.7), 'grin'), (4.35, .2, dict(sq=-.15), 'o'), (4.7, .2, dict(sq=.1), 'grin'), (5.2, .3, dict(sq=0), 'smile'), (5.78, .2, dict(br=1, sq=-.15), 'grin'), (6.1, .2, dict(sq=.1), 'o'), (6.4, .2, dict(sq=0), 'grin'),
    (6.98, .01, dict(x=.44, y=-.80, rz=-.45, gx=-.7), 'smile'), (7.30, .5, dict(x=.60, gx=-.5, gz=.6), None), (8.02, .2, dict(gx=.1, gz=.2, br=.2), 'flat'), (8.42, .3, dict(rz=-.62, gx=-.5, gz=1.0, br=1, ry=-.10), 'grin'), (8.9, .2, dict(sq=-.15), 'o'), (9.2, .2, dict(sq=.1), 'grin'), (9.6, .2, dict(sq=-.1), None)], blinks=(3.7, 7.9), dur=DUR)


def kv(keys, t):
    v = keys[0][2]
    for a, d, to in keys:
        if t >= a:
            u = P.back((t - a) / d); v = tuple(p + (q - p) * u for p, q in zip(v, to)) if isinstance(to, tuple) else v + (to - v) * u
    return v


chomp = [(0, .01, .80)] + [q for i in range(4) for q in ((.18 + .50 * i, .14, .42), (.36 + .50 * i, .16, .84))]
UP = chomp + [(2.25, .15, .74), (7.96, .16, .0), (9.50, .14, .84)]
LOW = [(0, .01, .20)] + [q for i in range(4) for q in ((.18 + .50 * i, .14, .12), (.36 + .50 * i,   .16, .20))] + [(2.25, .15, .16), (7.96, .16, .0), (9.50, .14, .20)]
YS = [(0, .01, 1.75), (.02, 2.0, 1.20), (2.25, .2, 1.28)]
GZ = [(0, .01, (0., -.9)), (2.45, .15, (.75, -.7)), (4.95, .15, (-.1, -.9)), (5.5, .15, (.7, -.8)), (6.05, .15, (-.1, -.9)), (7.2, .2, (0., -1.)), (7.96, .12, (0., .35)), (8.62, .14, (.85, .30)), (9.05, .16, (-.3, .45)), (9.28, .12, (.85, .30)), (9.52, .1, (0., -.3))]
PU = [(0, .01, .75), (2.45, .15, 1.0), (7.3, .1, .8), (8.2, .1, 1.05), (8.95, .12, .62), (9.5, .1, .36)]
BR = [(0, .01, (0., -.45)), (2.45, .15, (.6, .0)), (8.0, .1, (.5, .1)), (8.9, .15, (1., .35))]


def update(t):
    SEA.pose(t); A.pose(t); B.pose(t); ys = kv(YS, t); w = lambda x, y: float(S.wave(x, y, t))
    sh = .012 * math.sin(t * 95) if t > 9.5 else 0; SH.pose((sh, ys, -.12 + .6 * w(0, ys)), up=max(0, kv(UP, t)), low=max(0, kv(LOW, t)), gz=kv(GZ, t), pupil=kv(PU, t), brow=kv(BR, t), ry=.02 * math.sin(t * 3), lid=.95 if 8.3 < t < 8.4 else 0, wide=1.1 if t > 8.95 else 1.0)
    inside = t > 7.44; px, py, pz = pip.root.location
    if not inside:
        pip.root.location.z = pz + .04 + w(px, py); pip.root.rotation_euler.x += .8 * (w(px, py + .2) - w(px, py - .2))
    else:
        pip.root.scale = tuple(v * .92 for v in pip.root.scale)
    nx, ny, nz = nb.root.location; nb.root.scale = tuple(v * 1.04 for v in nb.root.scale); nb.root.location.z = nz + .04 + w(nx, ny)
    S.pose_ring(r1, px, py, t, on=t < 7.24); S.pose_ring(r2, nx, ny, t, .58, .50); S.pose_ring(r3, 0, ys - .05, t, 1.12, 1.35, .085)
    if 8.01 < t < 9.50:
        K.show(pip.root, False)
    if t < 1.9:
        K.show(nb.root, False); S.pose_ring(r2, nx, ny, t, on=False)


W = ((0, -3.75, 1.05), (0, 0, .86), 31, 2.2); C = ((.02, -3.52, 1.0), (.02, 0, .76), 31, 2.2)
SHOTS = [dict(t0=0.0, cam=W, box=(0, 1, 0, 1)), dict(t0=4.0, cam=C, box=(0, 1, 0, 1)), dict(t0=7.0, cam=W, box=(0, 1, 0, 1))]
P.run_shots(update, SHOTS, DUR, OUT)
