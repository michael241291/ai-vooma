"""Send this to a friend who survived family Christmas: hold the screen, Pip recharges (cat, blanket, cocoa, hat). 10 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K, pip2 as P
OUT = sys.argv[1]; DUR = 10.0
P.setup(); P.party_room()
pip = P.Pip2(); hat = P.santa_hat(pip)
cat = P.Cat((4.44, .10, .33))
bl = K.empty((4.04, -.30, .36)); P.puff((0, 0, 0), (1.42, .46, .26), P.soft('#E5243B', .95, bump=.7, bscale=70, sheen=.8, name='blk'), bl)
trim = P.soft('#FFF3DC', .95, bump=.6, bscale=90, sheen=.6, name='blk2')
for i in range(12):
    K.sphere((-.62 + i * .113, -.215, -.085), .042, m=trim, parent=bl, seg=16)
hearts = P.Burst((4.0, -.1, .75), n=26, cols=('#FF4D6D', '#FFD23F', '#FFFFFF'), seed=6, up=2.4, out=1.0, floor=.36, front=.3, size=.04)
A = P.Act(pip, [
    (0.0, .01, dict(x=3.80, y=.02, z=.36, sq=.75, lid=.72, gx=.0, gz=-.4, pupil=.75, br=.1, ba=.30, lx=.1, Rx=.1, ry=.10), 'flat'),
    (1.6, .5, dict(lid=.86, ry=.13), None), (2.5, .16, dict(lid=.45, gz=.0, br=.4, sq=.55), None),
    (3.05, .18, dict(lid=.1, gx=.9, gz=0, br=.7, ba=.1, ry=.02, sq=.15, pupil=1), 'o'), (3.7, .3, dict(ry=.08, lid=.2, ba=0), 'smile'),
    (4.60, .12, dict(gx=0, gz=-.7, lid=0, sq=.45, br=.7), 'o'), (4.95, .2, dict(sq=.05, gz=-.4, pupil=1.2), 'smile'),
    (6.05, .14, dict(gz=.9, br=.9, ry=0), 'o'), (6.5, .2, dict(pupil=1.35, wide=1.06), 'grin'),
    (7.32, .10, dict(gz=1.0), None), (7.45, .12, dict(sq=.5, gz=0), None), (7.62, .2, dict(sq=-.35, z=.44, wide=1.1, pupil=1.35, br=1, ly=1.9, Ry=-1.9, lx=0, Rx=0), 'grin'),
    (8.2, .25, dict(z=.36, sq=.1, ly=.2, Ry=-.2, wide=1), None), (8.9, .5, dict(lid=1.0, ry=.14, br=.2, sq=.15), 'smile'),
], blinks=(5.6, 6.9), dur=DUR)


def pop(o, t, t0):
    K.show(o, t >= t0); v = max(.01, P.back((t - t0) / .28)); o.scale = (v, v, v)


def update(t):
    A.pose(t); cat.pose(t)
    K.show(cat.root, t > 2.95); u = K.ease((t - 3.0) / .55); cat.root.location = (5.35 - .93 * u, .10, .33 + .22 * abs(math.sin(u * 2 * math.pi)))
    pop(bl, t, 4.62); pop(hat, t, 7.35)
    hearts.pose(t - 7.55, g=3.0)


B = ((4.0, -3.0, 1.32), (4.0, 0, .93), 31, 1.8)
P.run_shots(update, [dict(t0=0.0, cam=B, box=(0, 1, .10, .80))], DUR, OUT)
