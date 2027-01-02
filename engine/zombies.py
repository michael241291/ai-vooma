"""Bright evening street and a goofy zombie crowd for the danger-vs-small-talk test 3. Same conventions as pip2.py."""
import math, random
import bpy
import pip_kit as K, pip2 as P
from pip4_sets import torus
from pip6_sets import grad
soft = P.soft; puff = P.puff


def street(seed=3):
    r = random.Random(seed); K.plane((0, 12, 4.5), 20, 12, grad('zsky', ((0, (.05, .42, .52)), (.45, (.16, .72, .62)), (.75, (.98, .86, .36)), (1, (1, .60, .28))), 1.0))
    K.sphere((1.9, 11.4, 6.1), .95, m=K.mat('#FFF3B8', .6, emit=1.4, name='skynZ'), seg=48)
    K.box((0, 3, -.05), (14, 20, .1), m=soft('#5B5F86', .8, bump=.5, bscale=120, name='road'))
    for i in range(6):
        K.box((0, -1.4 + i * 1.5, .004), (.12, .75, .008), m=soft('#FFE27A', .7, name='lane'))
    for s in (-1, 1):
        K.box((s * 2.0, 3, .05), (1.5, 20, .14), m=soft('#B9B7CF', .8, bump=.2, bscale=60, name='walk'), bevel=.02)
    cols = ('#FF6F59', '#FFC145', '#7C6CF2', '#25B5A6', '#FF8FB1', '#4FA3FF'); n = 0
    for s in (-1, 1):
        for j in range(4):
            y = 1.6 + j * 2.1; h = r.uniform(2.3, 3.4); x = s * (2.55 + .0 * j); m = soft(cols[n % 6], .75, name='zb%d' % n); n += 1; K.box((x, y, h / 2), (1.7, 1.95, h), m=m, bevel=.03); K.box((x, y, h + .05), (1.8, 2.05, .12), m=soft('#FFF4E0', .6, name='zbt'), bevel=.02)
            for z in [q for q in (.75, 1.45, 2.15, 2.85) if q < h - .3]:
                for yy in (-.45, .45):
                    K.box((x - s * .86, y + yy, z), (.03, .42, .44), m=soft('#FFF4E0', .6, name='zbt')); K.box((x - s * .875, y + yy, z), (.03, .32, .34), m=K.mat('#FFE08A' if r.random() < .6 else '#3F5F9A', .3, emit=1.5 if r.random() < .6 else .3, name='skynwin'))
            K.box((x - s * .95, y, 1.10), (.34, 1.6, .07), m=soft('#FFFFFF' if j % 2 else '#E8384F', .6, name='awn%d' % (j % 2)), rot=(0, s * .5, 0), bevel=.01)
    P.area((1.7, -2.8, 2.3), (0, 0, .7), 92, (1.0, .92, .80), 1.2); P.area((-2.0, -2.3, 1.6), (0, 0, .6), 46, (.70, .92, 1.0), 1.6); P.area((.6, 2.6, 3.4), (0, 0, .9), 110, (1, .86, .5), 1.2)


SH = ('#E8384F', '#6C5CE7', '#FF9F1C', '#2D9CDB', '#F15BB5')


class Zombie:
    """Green Pip2 with mismatched eyes, messy hair or bald patch, stitches, a tooth gap and a torn shirt. `ph` = phone that can be shown at the ear."""

    def __init__(self, i, s=1.0, col='#7BC950', dark='#4E9A3A', hair='#3B2C4A', style=0, big=False, ps=-1):
        c = self.c = P.Pip2(col=col, dark=dark, leaf=False, iris='#C23B22'); self.s = s; self.i = i; r = c.root; hm = soft(hair, .8, bump=.5, bscale=40, name='zh' + hair); rd = random.Random(i + 3)
        if style == 0:
            for k in range(9):
                o = K.cone((-.22 + k * .055, .02 + rd.uniform(-.06, .06), .62 + .03 * math.sin(k * .8)), .055, .008, rd.uniform(.14, .24), m=hm, parent=r, verts=12); o.rotation_euler = (rd.uniform(-.3, .3), (k - 4) * .16 + rd.uniform(-.2, .2), 0)
        elif style == 1:
            K.sphere((0, .05, .55), 1, m=hm, parent=r, seg=32).scale = (.33, .26, .12)
            for sx in (-1, 1):
                for k in range(4):
                    K.sphere((sx * (.31 + .01 * k), .02, .50 - .10 * k), .085 - .008 * k, m=hm, parent=r, seg=16)
        else:
            b = soft('#FFC6D9', .5, coat=.3, name='brain')
            for k in range(8):
                a = k * 2.4; q = .03 + .016 * k; K.sphere((q * math.cos(a), q * math.sin(a), .625 - .006 * k), .06, m=b, parent=r, seg=14)
        st = soft('#2B3A24', .6, name='stch'); K.box((.20, -.262, .475), (.12, .012, .012), m=st, parent=r, rot=(0, -.35, 0))
        for k in range(3):
            K.box((.165 + .035 * k, -.266, .463 + .012 * k), (.010, .012, .055), m=st, parent=r, rot=(0, -.35, 0))
        sh = soft(SH[i % 5], .8, bump=.2, bscale=90, name='zs%d' % (i % 5)); cz = .035 if big else .105; o = puff((0, 0, cz), (.665, .545, .17), sh, r, lv=3)
        for k in range(6):
            q = K.cone((-.24 + k * .095, -.262, cz + .085 + .012 * (k % 2)), .045, .004, .06, m=sh, parent=r, verts=10); q.scale = (1, .25, 1)
        self.big = i % 2; self.giant = big
        if big:                                          # tall torso under the head and long reaching arms
            puff((0, .04, -.16), (.74, .50, .56), sh, r, lv=3)
        for a in c.arms:
            a.scale = (1.0, 1.0, 1.9 if big else 1.45)
        for q in c.mouths.values():
            q.scale = (.42, 1, .30) if big else (.30, 1, .26); q.location.z = .215
        sd = self.sd = ps; self.ph = K.empty((sd * (.315 if big else .375), -.27 if big else -.17, .40), r); self.ph.rotation_euler = (0, sd * .12, -sd * .80); puff((0, 0, 0), (.05, .17, .29), soft(('#FF4FA3', '#FFD23F', '#3A86FF', '#FF4FA3', '#FFD23F')[i], .3, coat=.8, name='phc%d' % i), self.ph, crease=.5, lv=2); K.box((-sd * .027, 0, .01), (.006, .14, .23), m=K.mat('#6FE3FF', .3, emit=1.2, name='skynphs'), parent=self.ph)
        K.box((sd * .026, .03, .085), (.012, .075, .075), m=soft('#1B1F3B', .3, coat=.8, name='phk'), parent=self.ph, bevel=.004)
        K.sphere((sd * .05, -.02, -.085), .07, m=c.m, parent=self.ph, seg=24)           # hand holding the phone
        for k in range(3):
            K.sphere((sd * .035, -.075, -.045 - .045 * k), .026, m=c.m, parent=self.ph, seg=14)
        for dy, dz in ((.045, .10), (.015, .07)):
            K.sphere((sd * .034, dy, dz), .013, m=soft('#8FA3D9', .1, coat=1, name='phl'), parent=self.ph, seg=12)

    def fix(self, phone=False, wide=1.0):
        """Call after an Act posed the character."""
        r = self.c.root; r.scale = tuple(v * self.s for v in r.scale); e = self.c.eyes[self.big]['root']; e.scale = (1.22 * wide, 1, 1.22 * wide); self.c.eyes[1 - self.big]['root'].scale = (.95 * wide, 1, .95 * wide); K.show(self.ph, phone)
        for e in self.c.eyes:
            e['brow'].location.z -= .022
        self.c.arms[0 if self.sd < 0 else 1].scale = (1, 1, 1.0 if phone else 1.9 if self.giant else 1.45)

    def show(self, on):
        K.show(self.c.root, on)


def clipboard(parent, loc):
    e = K.empty(loc, parent); K.box((0, 0, 0), (.26, .02, .34), m=P.wood('#8A5430', '#C98650', 3, 'clipw'), parent=e, bevel=.008); K.box((0, -.013, -.012), (.215, .008, .28), m=soft('#FFFFFF', .6, name='papr'), parent=e); K.box((0, -.02, .155), (.11, .022, .045), m=soft('#C9D3F2', .25, coat=.6, name='clip'), parent=e, bevel=.006)
    for i in range(4):
        K.box((-.075, -.0185, .085 - .062 * i), (.032, .006, .032), m=soft(('#3DBB63', '#3DBB63', '#FF4D5E', '#C9D3F2')[i], .5, name='chk%d' % i), parent=e); K.box((.025, -.0185, .085 - .062 * i), (.12, .006, .014), m=soft('#8C93B8', .6, name='ln'), parent=e)
    return e


def sales_cap(ch, col='#FFFFFF', brim='#FF4FA3'):
    m = soft(col, .6, sheen=.3, name='scap'); b = soft(brim, .5, coat=.3, name='sbrim'); K.sphere((0, .03, .545), 1, m=m, parent=ch.root, seg=40).scale = (.325, .265, .175); o = puff((0, -.27, .595), (.42, .24, .04), b, ch.root, lv=2); o.rotation_euler = (.12, 0, 0); K.sphere((0, .03, .72), .03, m=b, parent=ch.root, seg=12)


def badge(ch):
    K.box((.19, -.272, .125), (.15, .015, .075), m=soft('#FFFFFF', .4, name='bdg'), parent=ch.root, bevel=.008); K.box((.19, -.281, .140), (.12, .008, .022), m=soft('#FF4FA3', .5, name='bdg2'), parent=ch.root)
