"""Social Battery #3: New Year's Eve. Guests drain Pip, he celebrates at 9:07 PM in bed, midnight brings the party to him. 10 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K, pip2 as P
OUT = sys.argv[1]; DUR = 10.0; X = 6.0
P.setup(); P.nye_room(0.0); BR = P.NightBedroom(X); conf = P.Confetti(0.0, top=1.42)
import bpy
LAMPS = [o for o in bpy.data.objects if o.type == 'LIGHT']
pip = P.Pip2(); hat = P.party_hat(pip, '#22C3D6', '#FFE066')
g1 = P.Pip2(col='#FF5FA2', dark='#D93A7E', leaf=False, iris='#2B6E4F'); P.party_hat(g1, '#F4B41A', '#FFFFFF'); P.glasses(g1, '#F4F4FF'); b1 = P.blower(g1, 1)
g2 = P.Pip2(col='#3E8BFF', dark='#1B62C9', leaf=False, iris='#3B2412'); P.party_hat(g2, '#8338EC', '#FFE066'); P.bow_tie(g2, '#E5243B'); b2 = P.blower(g2, -1, '#FF4FA3')
kid = P.Pip2(col='#FFD21F', dark='#E8A900', leaf=False, iris='#1F5FA8'); P.party_hat(kid, '#E5243B', '#FFFFFF')
REST = dict(lx=-.2, Rx=-.2, ly=.15, Ry=-.15)
shake = [(1.72 + .13 * i, .12, dict(x=.11 * (-1) ** i, ry=.16 * (-1) ** i, rz=.12 * (-1) ** i), None) for i in range(8)]
A = P.Act(pip, [
    (0.0, .01, dict(x=0, y=-.02, z=.02, gx=-.85, gz=.35, pupil=.75, ba=.2, br=.3, sq=.1, rz=-.05, **REST), 'wobble'),
    (1.50, .14, dict(gx=.9, pupil=.6, br=.5, ly=.8, Ry=-.8), 'o')] + shake + [
    (2.80, .14, dict(x=0, ry=0, rz=0, gx=0, gz=-.2, ly=.15, Ry=-.15, sq=.05), 'flat'),
    (3.05, .12, dict(gx=.8, gz=.3), None), (3.40, .12, dict(gx=-.8), None),
    (3.72, .12, dict(gx=0, gz=0, pupil=.36, wide=1.18, br=1, ba=.35, ly=2.4, Ry=-2.4, sq=-.45, z=.06), 'scream'),
    (4.60, .01, dict(x=X, y=.16, z=.46, sq=.25, wide=1, pupil=1, gx=-.7, gz=-.1, lid=.35, br=.1, ba=.1, lx=-.9, Rx=-.9, ly=0, Ry=0, ry=-.04), 'smile'),
    (5.15, .30, dict(gx=0, gz=.1, lid=0, br=.5, ry=.05, sq=-.05), 'grin'), (5.95, .5, dict(lid=1.0, ry=.10, sq=.28, br=0, ba=.05), 'smile'),
    (7.36, .10, dict(lid=0, pupil=.5, wide=1.12, sq=-.35, br=.9, ry=0, gx=.5, gz=.9), 'o'), (7.95, .12, dict(gx=0, gz=0, ba=.3, pupil=.55, sq=-.1), 'wobble'),
    (8.42, .10, dict(gx=-.9), None), (8.62, .10, dict(gx=.9), None),
    (8.82, .12, dict(gx=0, z=.56, sq=-.55, pupil=.36, wide=1.18, br=1, ba=.35, ly=2.4, Ry=-2.4, lx=0, Rx=0), 'scream')], blinks=(.75, 3.25), dur=DUR, shiver=((3.72, 4.6, .012), (6.0, 7.3, .0), (8.82, 10, .012)))
G1 = P.Act(g1, [
    (0.0, .01, dict(x=-.68, y=.04, z=.02, rz=.40, gx=.6, gz=-.35, br=.5, ry=.10, lx=-1.0, ly=.4, Rx=-1.2, Rz=.3), 'grin'), (.45, .22, dict(ry=.02, sq=-.15), None), (.9, .22, dict(ry=.13, sq=.1), None),
    (1.5, .25, dict(x=-.74, ry=0), 'smile'), (2.85, .2, dict(x=-.64, ry=.14, sq=-.1, br=.8), 'grin'), (3.3, .2, dict(sq=.1), None), (3.75, .2, dict(sq=-.15), None),
    (4.60, .01, dict(x=X - .56, y=-1.12, z=-1.1, rz=.55, ry=.10, gx=.6, gz=-.1, br=.6, ly=2.0, Ry=-2.0, sq=0), 'grin'), (8.38, .28, dict(z=.06), None), (8.95, .2, dict(sq=-.2), None), (9.3, .2, dict(sq=.1), None), (9.65, .2, dict(sq=-.15), None)], blinks=(1.1, 2.6), dur=DUR)
G2 = P.Act(g2, [
    (0.0, .01, dict(x=.80, y=.04, z=.02, rz=-.42, gx=-.6, gz=-.35, br=.4, ry=-.05, lx=-1.2, Rx=-.5), 'smile'), (1.40, .22, dict(x=.66, ry=-.14, br=.8, lx=-1.6, lz=.5), 'grin'),
    (1.75, .2, dict(sq=-.2), None), (2.0, .2, dict(sq=.1), None), (2.3, .2, dict(sq=-.2), None), (2.6, .2, dict(sq=.05), None), (2.85, .2, dict(x=.66, lz=0), None), (3.3, .2, dict(sq=-.15), None), (3.7, .2, dict(sq=.05), None),
    (4.60, .01, dict(x=X + .56, y=-1.12, z=-1.1, rz=-.55, ry=-.10, gx=-.6, gz=-.1, br=.6, ly=2.0, Ry=-2.0, sq=0, lx=0, Rx=0), 'grin'), (8.56, .28, dict(z=.02), None), (9.1, .2, dict(sq=-.2), None), (9.45, .2, dict(sq=.1), None)], blinks=(.9,), dur=DUR)
KI = P.Act(kid, [(0.0, .01, dict(x=.34, y=-.62, z=-.75, rz=-.7, gx=-.4, gz=.8, br=.6, ly=2.2, Ry=-2.2), 'grin'), (2.80, .28, dict(z=.02), None), (3.15, .18, dict(z=.13, sq=-.25), None), (3.4, .18, dict(z=.02, sq=.2), None), (3.75, .18, dict(z=.13, sq=-.25), None), (4.0, .18, dict(z=.02, sq=.2), None), (4.3, .18, dict(z=.13, sq=-.2), None)], dur=DUR)


def blow(t, spans):
    for a, z in spans:
        if a <= t < z:
            return min(1, (t - a) / .08, (z - t) / .12)
    return 0.0


def update(t):
    A.pose(t); G1.pose(t); G2.pose(t); KI.pose(t); party = t < 4.6
    for o in LAMPS:                                   # only the lamps of the set we are in
        o.hide_render = (o.location.x < 3) != party
    conf.pose(t + 5, party); BR.pose(t, 7.2, (7.36, 7.82, 8.30, 8.85, 9.4))
    hat.rotation_euler = (0, .0 if party else .30, 0)
    for c, s in ((g1, 1.22), (g2, 1.26), (kid, .55)):
        c.root.scale = tuple(v * s for v in c.root.scale)
    for g, sp in ((b1, ((-.1, .42), (3.72, 4.5), (8.62, 9.1))), (b2, ((2.0, 2.35), (3.80, 4.5), (8.80, 9.3)))):
        g.scale = (.16 + .84 * max(0, blow(t, sp)), 1, 1)
    for c, on in ((kid, 2.75 <= t < 4.6), (g1, party or t > 8.34), (g2, party or t > 8.5)):
        if not on:
            K.show(c.root, False)


W = ((0, -3.62, 1.10), (0, 0, .80), 31, 1.8); B = ((X - .10, -3.85, 1.55), (X - .10, 0, .95), 31, 1.8)
SH = [dict(t0=0.0, cam=W, box=(0, 1, .12, .78)), dict(t0=4.60, cam=B, box=(0, 1, .34, .74)), dict(t0=7.32, cam=B, box=(0, 1, 0, 1))]
P.run_shots(update, SH, DUR, OUT)
