"""Introvert Pip #2: family Christmas. SOCIAL BATTERY drains with every (icon) question, the cat recharges it. 10 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K, pip2 as P
OUT = sys.argv[1]; DUR = 10.0
P.setup(); P.party_room()
pip = P.Pip2()
aunt = P.Pip2(col='#A56BF0', dark='#7B3FD0', leaf=False, iris='#2B6E4F'); P.glasses(aunt); P.hair_bun(aunt)
uncle = P.Pip2(col='#2F8BFF', dark='#1B62C9', leaf=False, iris='#3B2412'); P.santa_hat(uncle); P.moustache(uncle)
kid = P.Pip2(col='#FFD21F', dark='#E8A900', leaf=False, iris='#1F5FA8')
cat = P.Cat((4.36, .10, .33))
REST = dict(lx=-.2, Rx=-.2, ly=.15, Ry=-.15)
A = P.Act(pip, [
    (0.0, .01, dict(x=0, y=0, z=.02, gx=-.8, gz=.45, pupil=.85, ba=.15, br=.2, **REST), 'wobble'),
    (1.45, .14, dict(gx=.85, rz=.10, pupil=.72, br=.4), None),
    (2.05, .20, dict(lx=-.9, Rx=-.9, lz=.3, Rz=-.3, sq=-.15), None),
    (2.85, .14, dict(gx=0, gz=-.95, rz=0, pupil=.62, br=.5), None),
    (3.55, .12, dict(gx=-.9, gz=.4, wide=1.08, pupil=.5), None), (3.85, .12, dict(gx=.9), None), (4.12, .12, dict(gx=0, gz=-.1, pupil=.4, wide=1.14, br=.9, ba=.3), 'flat'),
    (4.72, .01, dict(x=3.74, y=.02, z=.36, sq=.3, wide=1, pupil=1, gx=.6, gz=-.1, lid=.55, br=.1, ba=.12, lx=-.2, Rx=-.2, lz=0, Rz=0, ry=.06), 'flat'),
    (5.35, .40, dict(Rx=-.7, Rz=.75, gx=.95, gz=.05, lid=.25, br=.3, sq=.05), 'smile'),
    (6.3, .5, dict(ry=.16, lid=1.0, ba=.05, sq=.1), 'smile'),
    (8.12, .10, dict(lid=0, pupil=1, gx=0, gz=0, ry=0, sq=-.1, br=.4), 'flat'),
    (8.40, .45, dict(gx=.1, gz=1.0, pupil=.62, wide=1.08, br=.8, ba=.28, Rx=-.2, Rz=0), 'wobble'),
    (9.1, .14, dict(z=.44, sq=-.6, gx=0, gz=0, pupil=.4, wide=1.16, br=1, ly=2.5, Ry=-2.5, lx=0, Rx=0), 'scream'),
], blinks=(.55, 2.5, 5.0), dur=DUR, shiver=((2.9, 4.72, .006), (9.1, 10, .012)))
AU = P.Act(aunt, [
    (0.0, .01, dict(x=-.76, y=.06, z=.02, rz=.42, gx=.6, gz=-.35, br=.4, ry=.04, lx=-1.0, Rx=-1.2, Rz=.3), 'grin'),
    (.5, .25, dict(ry=.12, sq=-.12), None), (.95, .25, dict(ry=.03, sq=.08), None), (1.5, .3, dict(ry=.12, x=-.73), 'smile'), (3.4, .3, dict(x=-.69, ry=.14), 'grin'),
    (4.72, .01, dict(x=3.80, y=1.0, z=-.75, rz=0, ry=0, gx=-.05, gz=-.75, br=.5, lx=0, Rx=0, Rz=0), 'smile'), (7.55, 1.0, dict(z=.62), None), (8.75, .16, dict(br=1, sq=-.2, ry=.08), 'grin'),
], blinks=(1.2, 2.9), dur=DUR)
UN = P.Act(uncle, [
    (0.0, .01, dict(x=1.9, y=.06, z=.02, rz=-.42, gx=-.6, gz=-.35, br=.3, lx=-1.2, lz=-.3, Rx=-.3), 'grin'),
    (1.25, .38, dict(x=.80, ry=-.08), None), (1.9, .25, dict(sq=-.12), None), (2.3, .25, dict(sq=.08), None), (3.4, .3, dict(x=.73, ry=-.14), None)], blinks=(2.7,), dur=DUR)
KI = P.Act(kid, [
    (0.0, .01, dict(x=-.40, y=-.60, z=-.62, rz=.95, gx=.5, gz=.8, br=.5, ly=2.2, Ry=-2.2), 'grin'), (2.55, .32, dict(z=.02), None),
    (3.0, .2, dict(z=.14, sq=-.25), None), (3.25, .2, dict(z=.02, sq=.2), None), (3.6, .2, dict(z=.14, sq=-.25), None), (3.85, .2, dict(z=.02, sq=.2), None)], dur=DUR)


def update(t):
    A.pose(t); AU.pose(t); UN.pose(t); KI.pose(t); cat.pose(t)
    for c, s in ((aunt, 1.22), (uncle, 1.28), (kid, .55)):
        c.root.scale = tuple(v * s for v in c.root.scale)
    for c, on in ((kid, 2.5 <= t < 4.72), (uncle, t < 4.72), (aunt, t < 4.72 or t > 7.5)):     # hide only: show() would reveal every mouth
        if not on:
            K.show(c.root, False)


W = ((0, -3.45, 1.10), (0, 0, .74), 31, 1.8); B = ((4.0, -3.0, 1.20), (4.0, 0, .80), 31, 1.8)
C = ((4.0, -3.45, 1.25), (4.0, 0, .98), 31, 1.8)      # leaves the top quarter free for the meter
SH = [dict(t0=0.0, cam=W, box=(0, 1, .12, .84)), dict(t0=4.72, cam=B, box=(0, 1, .22, .70)), dict(t0=7.52, cam=C, box=(0, 1, .24, .74))]
P.run_shots(update, SH, DUR, OUT)
