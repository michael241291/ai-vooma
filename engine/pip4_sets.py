"""Sets and props for Social Battery episodes: front hallway + car (battery-goodbye), gym + yoga studio (battery-gym). Same conventions as pip2.py."""
import math, random
import bpy
from mathutils import Vector
import pip_kit as K, pip2 as P
soft = P.soft; puff = P.puff


class Group:
    """Everything created inside `with Group() as g:` can be hidden at once with g.show(bool)."""

    def __enter__(self):
        self.a = set(bpy.data.objects); return self

    def __exit__(self, *e):
        self.o = [o for o in bpy.data.objects if o not in self.a]

    def show(self, on):
        for o in self.o:
            o.hide_render = not on


def torus(loc, R, r, m, rot=(0, 0, 0), parent=None, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=48, minor_segments=12); o = bpy.context.object
    o.location = loc; o.rotation_euler = rot; o.scale = scale; o.data.materials.append(m); o.parent = parent
    for p in o.data.polygons:
        p.use_smooth = True
    return o


# ---------------- front hallway ----------------
class Hall:
    """Characters stand at z=0 around x=0, front door in the back wall. clock(h) turns the wall clock to hour h (float)."""

    def __init__(self):
        wh = soft('#FFF4E2', .5, name='hwh'); gold = soft('#F4B41A', .25, coat=.8, name='hgold')
        K.box((0, 0, -.05), (6, 8, .1), m=P.wood('#7A4526', '#B06B3C', 2.0, 'hfl')); K.box((0, 1.5, 2), (6, .1, 5), m=soft('#2F8F9D', .85, bump=.06, bscale=200, name='hwall'))
        for i in range(-12, 13):
            K.box((i * .22, 1.445, 2.0), (.085, .01, 3.0), m=soft('#3BA3B1', .85, name='hstr'))
        for i in range(-5, 6):
            if abs(i) > 1:
                K.box((i * .40, 1.43, .40), (.33, .05, .62), m=wh, bevel=.015)
        for s in (-1, 1):
            K.box((s * 1.72, 1.42, .78), (2.2, .08, .06), m=wh, bevel=.012); K.box((s * 1.72, 1.44, .06), (2.2, .08, .13), m=wh, bevel=.012)
        d = soft('#E23E57', .4, coat=.4, name='hdoor'); d2 = soft('#C42E46', .45, coat=.3, name='hdoor2'); K.box((0, 1.44, 1.0), (.98, .06, 2.0), m=d, bevel=.01)
        for s in (-1, 1):
            K.box((s * .56, 1.42, 1.02), (.12, .12, 2.10), m=wh, bevel=.012); K.box((s * .22, 1.405, .42), (.34, .03, .56), m=d2, bevel=.02)
        K.box((0, 1.42, 2.10), (1.30, .13, .13), m=wh, bevel=.012); K.sphere((.40, 1.36, .92), .042, m=gold, seg=20)
        g = K.sphere((0, 1.40, 1.42), .27, m=K.mat('#2C49A8', .3, emit=1.0, name='skynH'), seg=36); g.scale = (1, .1, 1.35); torus((0, 1.385, 1.42), .28, .03, gold, rot=(math.pi / 2, 0, 0), scale=(1, 1.33, 1))
        for x, z in ((-.1, 1.5), (.08, 1.62), (.12, 1.35), (-.06, 1.25), (0, 1.46)):
            K.sphere((x, 1.365, z), .013, m=K.mat('#FFFFFF', .4, emit=3, name='starH'), seg=8)
        rug = soft('#FFC24B', .95, bump=.5, bscale=120, sheen=.5, name='hrug'); o = K.cyl((0, -.10, .008), 1.0, .02, m=rug, verts=72); o.scale = (1.05, .72, 1); o = K.cyl((0, -.10, .014), .86, .02, m=soft('#F4F0E6', .95, bump=.5, bscale=120, name='hrug2'), verts=72); o.scale = (1.05, .72, 1)
        c = K.empty((.80, 1.40, 1.50)); fr = P.wood('#6B3A1E', '#9A5C32', 3, 'hclk'); K.cyl((0, 0, 0), .245, .08, m=fr, parent=c, rot=(math.pi / 2, 0, 0), verts=56); K.cyl((0, -.045, 0), .205, .02, m=soft('#FFFDF6', .4, coat=.5, name='hface'), parent=c, rot=(math.pi / 2, 0, 0), verts=56)
        ink = soft('#1B1F3B', .4, name='hink')
        for i in range(12):
            a = i * math.pi / 6; K.box((.17 * math.sin(a), -.060, .17 * math.cos(a)), (.016, .01, .045 if i % 3 == 0 else .024), m=ink, parent=c, rot=(0, a, 0))
        self.h = K.empty((0, -.068, 0), c); self.m = K.empty((0, -.076, 0), c); K.box((0, 0, .045), (.028, .01, .12), m=ink, parent=self.h, bevel=.004); K.box((0, 0, .070), (.020, .01, .18), m=soft('#E23E57', .4, name='hmin'), parent=self.m, bevel=.004); K.sphere((0, -.085, 0), .018, m=ink, parent=c, seg=12)
        w = P.wood('#6B3A1E', '#9A5C32', 3, 'hclk')                    # coat rail with coats, left
        K.box((-.98, 1.40, 1.42), (.62, .05, .08), m=w, bevel=.01)
        for i, (x, col) in enumerate(((-1.18, '#FFC93C'), (-.98, '#7B61FF'), (-.78, '#FF7FA8'))):
            K.sphere((x, 1.33, 1.42), .024, m=gold, seg=12); puff((x, 1.30, 1.10), (.21, .14, .58), soft(col, .85, bump=.4, bscale=70, sheen=.5, name='coat%d' % i)); puff((x, 1.26, 1.33), (.17, .13, .13), soft('#FFF4E2', .95, bump=.6, bscale=60, name='fur'))
        P.area((1.6, -2.3, 2.3), (0, 0, .6), 84, (1.0, .86, .68), 1.2); P.area((-1.9, -1.8, 1.7), (0, 0, .6), 38, (.66, .76, 1.0), 1.6); P.area((-.3, .8, 2.9), (0, 0, .7), 60, (1.0, .90, .78), .8); P.area((0, -.2, 2.9), (0, 1.5, 1.3), 34, (1.0, .84, .62), 1.2)

    def clock(self, h):
        self.h.rotation_euler = (0, h / 12 * 2 * math.pi, 0); self.m.rotation_euler = (0, (h % 1) * 2 * math.pi, 0)


FOOD_Z = (0.0, .135, .245, .390)                                  # stacking height of food(0..3)


def food(i, parent=None, loc=(0, 0, 0)):
    """Leftovers to stack: 0 lidded tub, 1 pie, 2 round bowl with lid, 3 roast chicken on a plate."""
    e = K.empty(loc, parent); wh = soft('#FFFFFF', .25, coat=.8, name='fdw')
    if i == 0:
        puff((0, 0, .055), (.46, .34, .11), soft('#7FD8FF', .2, coat=.8, name='fd0'), e, crease=.5, lv=2); puff((0, 0, .118), (.50, .38, .035), soft('#3A86FF', .35, coat=.5, name='fd0l'), e, crease=.5, lv=2); K.box((0, -.172, .052), (.24, .012, .062), m=wh, parent=e, bevel=.004)
        for k in (-1, 1):
            K.box((0, -.179, .052 + k * .013), (.17, .004, .008), m=soft('#1B1F3B', .5, name='fdi'), parent=e)
    elif i == 1:
        K.cone((0, 0, .030), .15, .20, .06, m=soft('#DCE3EE', .2, coat=1, name='fd1t'), parent=e, verts=48); cr = soft('#E8A13C', .6, bump=.3, bscale=60, name='fd1c'); o = K.sphere((0, 0, .058), .185, m=soft('#B3243B', .3, coat=.6, name='fd1f'), parent=e, seg=36); o.scale = (1, 1, .22)
        torus((0, 0, .062), .19, .024, cr, parent=e)
        for k in (-1, 0, 1):
            K.box((k * .085, 0, .094), (.030, .33 - .05 * abs(k), .014), m=cr, parent=e, bevel=.005); K.box((0, k * .085, .099), (.33 - .05 * abs(k), .030, .014), m=cr, parent=e, bevel=.005)
    elif i == 2:
        K.cone((0, 0, .055), .13, .20, .11, m=soft('#FFD23F', .3, coat=.7, name='fd2'), parent=e, verts=48); K.cyl((0, 0, .120), .212, .030, m=soft('#FF5A8A', .35, coat=.5, name='fd2l'), parent=e, verts=48); K.cyl((0, 0, .138), .05, .02, m=soft('#FF5A8A', .35, coat=.5, name='fd2l'), parent=e)
    else:
        K.cyl((0, 0, .010), .27, .020, m=wh, parent=e, verts=56); br = soft('#C8691F', .32, coat=.7, sss=.1, bump=.2, bscale=40, name='fd3'); bn = soft('#FFF4E2', .5, name='fd3b'); o = K.sphere((0, .02, .115), .15, m=br, parent=e, seg=36); o.scale = (1.15, .95, .78)
        for k in (-1, 1):
            o = K.sphere((k * .155, -.07, .115), .070, m=br, parent=e, seg=28); o.scale = (1.0, .9, 1.15); o.rotation_euler = (0, k * .8, 0); K.cyl((k * .225, -.075, .180), .018, .10, m=bn, parent=e, rot=(0, k * .8, 0)); K.sphere((k * .262, -.075, .222), .026, m=bn, parent=e, seg=14)
            K.sphere((k * .21, .02, .035), .035, m=soft('#7ED321', .5, name='fd3g'), parent=e, seg=14)
    return e


def keys(col='#FF3B6B'):
    """Big readable key ring; origin at the ring top."""
    e = K.empty((0, 0, 0)); m = soft('#FFD23F', .2, coat=1, name='key'); s = soft('#FFF0A8', .2, coat=1, name='key2'); torus((0, 0, -.06), .06, .010, s, rot=(math.pi / 2, 0, 0), parent=e)
    for x, ry, q in ((-.04, .28, m), (.045, -.22, s)):
        k = K.empty((x, -.012, -.11), e); k.rotation_euler = (0, ry, 0); torus((0, 0, -.045), .042, .019, q, rot=(math.pi / 2, 0, 0), parent=k); K.box((0, 0, -.17), (.030, .022, .19), m=q, parent=k, bevel=.004)
        for z in (-.20, -.245):
            K.box((.028, 0, z), (.040, .022, .024), m=q, parent=k, bevel=.003)
    puff((0, -.028, -.135), (.075, .03, .10), soft(col, .35, coat=.5, name='keyt'), e, lv=2); return e


def car(x0):
    """Front seats seen from the dashboard at night. Seat top z=.36; driver (wheel) at x0+.36, passenger at x0-.42. Returns the wheel."""
    st = soft('#2A9D9A', .6, bump=.2, bscale=150, coat=.1, sheen=.3, name='cst'); st2 = soft('#37B8B2', .6, bump=.2, bscale=150, sheen=.3, name='cst2'); cr = soft('#F3E8D2', .6, name='ccr'); dk = soft('#2B2F55', .45, coat=.3, name='cdk')
    K.box((x0, 0, -.05), (4, 6, .1), m=dk); K.box((x0, 3.4, 1.5), (9, .1, 6), m=K.mat('#1B2C73', .5, emit=.8, name='skynK'))
    for s, x in ((1, x0 + .32), (-1, x0 - .42)):
        puff((x, .05, .24), (.72, .74, .24), st2, crease=.2); puff((x, .42, .66), (.72, .22, .96), st, crease=.15); puff((x, .40, 1.23), (.42, .18, .26), st2, crease=.15)
        for q in (-.09, .09):
            K.cyl((x + q, .42, 1.12), .014, .16, m=soft('#DCE3EE', .2, coat=1, name='cpin'))
    puff((x0, 1.55, .72), (2.3, .30, .62), st, crease=.2)                  # back bench
    K.box((x0, 1.95, .95), (3.0, .5, .08), m=dk, bevel=.02)
    b = soft('#F25F5C', .3, coat=.8, name='cbody')
    K.box((x0, 2.0, 2.32), (3.4, .12, .62), m=cr, bevel=.03)
    for s in (-1, 1):
        K.box((x0 + s * 1.36, 2.0, 1.5), (.30, .12, 1.4), m=cr, rot=(0, -s * .18, 0), bevel=.03)
        K.box((x0 + s * 1.42, .3, .40), (.16, 3.6, .95), m=cr, bevel=.05); K.box((x0 + s * 1.36, .1, .74), (.10, 1.2, .07), m=b, bevel=.02); K.box((x0 + s * 1.44, .95, 1.5), (.12, .14, 1.5), m=cr, bevel=.02)
    K.box((x0, .8, 2.62), (3.2, 3.2, .08), m=cr); puff((x0, .3, 2.52), (.34, .22, .08), K.mat('#FFE9B8', .4, emit=2.5, name='skynDm'))
    r = random.Random(4); sn = K.mat('#FFFFFF', .5, emit=1.6, name='starK')
    for i in range(46):
        K.sphere((x0 + r.uniform(-1.9, 1.9), 3.3, r.uniform(1.1, 2.5)), r.uniform(.010, .026), m=sn, seg=8)
    hs = K.mat('#4A3B8F', .7, emit=.25, name='skynHs'); rf = K.mat('#E8F0FF', .8, emit=.55, name='skynRf'); wi = K.mat('#FFD36B', .5, emit=4.0, name='skynWi')      # the house they just left
    K.box((x0 - .02, 3.1, 1.32), (1.15, .2, .95), m=hs)
    for q in (-1, 1):
        K.box((x0 - .02 + q * .36, 3.05, 2.00), (.95, .26, .10), m=rf, rot=(0, q * .62, 0), bevel=.02)
    K.cyl((x0 - .02, 3.12, 1.92), .62, .16, m=hs, rot=(math.pi / 2, 0, 0), verts=3).scale = (1.10, .50, 1)
    K.box((x0 + .40, 3.1, 2.22), (.14, .14, .34), m=hs)
    for q in (-.34, .30):
        K.box((x0 - .02 + q, 2.98, 1.52), (.24, .03, .28), m=wi); K.box((x0 - .02 + q, 2.96, 1.52), (.02, .03, .28), m=hs)
    puff((x0, -.92, .02), (3.0, .50, .34), dk, crease=.3)
    w = K.empty((x0 + .32, -.60, .30)); w.rotation_euler = (-.42, 0, 0); blk = soft('#1B1F3B', .35, coat=.6, name='cwh'); torus((0, 0, 0), .235, .030, blk, rot=(math.pi / 2, 0, 0), parent=w); puff((0, 0, 0), (.15, .06, .12), soft('#F25F5C', .3, coat=.6, name='cw2'), w, lv=2)
    for a in (0, math.pi, -math.pi / 2):
        K.box((.12 * math.cos(a), 0, .12 * math.sin(a)), (.17, .03, .035), m=blk, parent=w, rot=(0, -a, 0), bevel=.005)
    P.area((x0 + 1.0, -2.6, 2.1), (x0, 0, .8), 62, (1.0, .84, .62), 1.2); P.area((x0 - 1.5, -2.2, 1.6), (x0, 0, .8), 32, (.50, .64, 1.0), 1.5); P.area((x0, 1.0, 2.45), (x0, 0, .9), 34, (.62, .78, 1.0), .9)
    return w


# ---------------- gym ----------------
def treadmill(x, y, rails=True, col='#F4F6FB'):
    """Deck top z=.14. Returns the moving belt stripes [(obj, phase)] and the screen object."""
    fr = soft(col, .35, coat=.5, name='tmf' + col); dk = soft('#20243F', .55, coat=.2, name='tmd'); blt = soft('#363B5E', .8, bump=.3, bscale=120, name='tmb'); yl = soft('#FFC93C', .4, coat=.4, name='tmy')
    K.box((x, y + .05, .065), (.78, 1.42, .11), m=dk, bevel=.02); K.box((x, y + .08, .128), (.58, 1.30, .02), m=blt)
    for s in (-1, 1):
        K.box((x + s * .345, y + .08, .130), (.09, 1.34, .035), m=fr, bevel=.01)
        if not rails:
            continue
        K.cyl((x + s * .375, y + .30, .42), .024, .60, m=fr, verts=16); K.cyl((x + s * .375, y + .02, .70), .028, .62, m=dk, rot=(math.pi / 2, 0, 0), verts=16); K.sphere((x + s * .375, y - .29, .70), .030, m=yl, seg=14)
        K.cyl((x + s * .375, y - .20, .42), .024, .58, m=fr, verts=16)
    puff((x, y - .62, .13), (.78, .24, .20), fr, crease=.3)
    K.box((x, y - .737, .135), (.40, .02, .115), m=dk, bevel=.005)
    st = [(K.box((x, y, .1385), (.56, .035, .004), m=soft('#7C84B8', .7, name='tms')), k / 4) for k in range(4)]
    return st


def belt(st, y, ph):
    for o, k in st:
        u = (k + ph) % 1; o.location.y = y - .50 + 1.20 * u


def gym():
    K.box((0, 0, -.05), (8, 12, .1), m=soft('#3C4A86', .85, bump=.35, bscale=150, name='gfl')); wall = soft('#BFE9F5', .8, bump=.05, bscale=200, name='gwl')
    K.box((0, 4.4, 2), (9, .1, 6), m=wall); K.box((0, 4.33, 1.00), (9, .05, .16), m=soft('#FF5A8A', .5, name='gb1')); K.box((0, 4.33, 1.16), (9, .05, .08), m=soft('#FFC93C', .5, name='gb2'))
    fr = soft('#FFFFFF', .5, name='gwf')
    for x in (-1.62, -.0, 1.62):
        K.box((x, 4.33, 2.25), (1.40, .05, 1.70), m=fr, bevel=.02); K.box((x, 4.30, 2.25), (1.26, .05, 1.56), m=K.mat('#8ED6FF', .4, emit=.95, name='skynG')); K.box((x, 4.27, 2.25), (.05, .05, 1.56), m=fr)
        for k in range(3):
            for dx, r0 in ((-.13, .11), (0, .16), (.14, .12)):
                o = K.sphere((x + (-.36, .10, .42)[k] + dx, 4.262, 1.66 + .16 * (k % 2)), r0, m=K.mat('#FFFFFF', .6, emit=.8, name='skynC2'), seg=20); o.scale = (1.2, .08, .8)
    for sx in (-1, 1):                                           # dumbbell racks + big ball
        for z in (.35, .70):
            K.box((sx * 1.75, 3.3, z), (.9, .30, .05), m=soft('#20243F', .5, name='tmd'))
            for i in range(4):
                dumbbell((sx * 1.75 - .33 + i * .22, 3.2, z + .09), .55, ('#FF5A8A', '#FFC93C', '#22B8A8', '#7B61FF')[(i + int(z * 3)) % 4], turn=True)
    P.area((1.7, -2.5, 2.4), (0, 0, .7), 96, (1.0, .92, .80), 1.3); P.area((-2.0, -1.9, 1.8), (0, 0, .7), 46, (.72, .84, 1.0), 1.6); P.area((0, 1.2, 3.1), (0, 0, .8), 74, (1.0, .97, .92), 1.0); P.area((0, 1.6, 3.2), (0, 3.4, .9), 120, (.92, .97, 1.0), 2.0)


def dumbbell(loc=(0, 0, 0), s=1.0, col='#FF5A8A', turn=False):
    e = K.empty(loc); e.scale = (s, s, s); m = soft(col, .4, coat=.5, name='db' + col); st = soft('#DCE3EE', .2, coat=1, name='dbs'); K.cyl((0, 0, 0), .026, .26, m=st, parent=e, rot=(0, math.pi / 2, 0), verts=16)
    for q in (-1, 1):
        K.cyl((q * .15, 0, 0), .095, .085, m=m, parent=e, rot=(0, math.pi / 2, 0), verts=6); K.cyl((q * .205, 0, 0), .070, .04, m=m, parent=e, rot=(0, math.pi / 2, 0), verts=6)
    if turn:
        e.rotation_euler = (0, 0, math.pi / 2)
    return e


def sweatband(ch, col='#FFFFFF', col2='#FF3B5C'):
    """Terry headband above the brows + wristbands."""
    h = K.empty((0, .02, .585), ch.root); h.rotation_euler = (-.10, 0, 0); m = soft(col, .95, bump=.8, bscale=90, sheen=.7, name='swb'); r = soft(col2, .95, bump=.8, bscale=90, sheen=.7, name='swb2')
    o = K.cyl((0, 0, 0), .262, .085, m=m, parent=h, verts=64); o.scale = (1, .86, 1); o = K.cyl((0, 0, 0), .266, .030, m=r, parent=h, verts=64); o.scale = (1, .86, 1)
    for a, sx in zip(ch.arms, (-1, 1)):
        K.cyl((sx * .066, -.017, -.115), .066, .05, m=m, parent=a, rot=(0, -sx * .25, 0), verts=28)
    return h


def feet(ch):
    f = [o for o in ch.root.children if abs(o.location.z - .035) < 1e-3 and abs(abs(o.location.x) - .14) < 1e-3]; return sorted(f, key=lambda o: o.location.x)


def run_feet(f, ph, amp=1.0):
    for k, o in enumerate(f):
        a = ph * 2 * math.pi + k * math.pi; o.location.y = -.06 + .11 * amp * math.cos(a); o.location.z = .035 + .085 * amp * max(0, math.sin(a)); o.rotation_euler = (-.5 * amp * max(0, math.sin(a)), 0, 0)


# ---------------- yoga studio ----------------
def mat(x, y, col, w=.86, l=1.15):
    K.box((x, y - .05, .012), (w, l, .024), m=soft(col, .9, bump=.4, bscale=140, name='ym' + col), bevel=.008)


class Studio:
    """Dark candle room at x0; light(k): 0 = candle only, 1 = everything on."""

    def __init__(self, x0):
        self.x0 = x0; K.box((x0, 0, -.05), (8, 9, .1), m=P.wood('#B57A48', '#DDA66C', 2.0, 'yfl')); K.box((x0, 2.9, 2), (8, .1, 6), m=soft('#8E7CF0', .85, bump=.06, bscale=200, name='ywl'))
        o = K.cyl((x0, 2.83, 1.75), .85, .04, m=soft('#FFC7DD', .7, name='ysun'), rot=(math.pi / 2, 0, 0), verts=72); o = K.cyl((x0, 2.80, 1.75), .62, .04, m=soft('#FFE3A8', .7, name='ysun2'), rot=(math.pi / 2, 0, 0), verts=72)
        K.box((x0, 2.84, .08), (8, .06, .16), m=soft('#FFF4E2', .5, name='hwh'))
        for s in (-1, 1):                                        # tall plants
            px = x0 + s * 1.30; K.cone((px, 2.2, .20), .16, .22, .40, m=soft('#FFF4E2', .5, name='ypot'), verts=36); r = random.Random(3 + s)
            for i in range(11):
                a = i * 2.4; q = .10 + .02 * i; lf = K.sphere((px + q * math.cos(a), 2.2 + .5 * q * math.sin(a), .55 + .10 * i), .15, m=soft('#2FA866', .45, coat=.3, name='ylf'), seg=20); lf.scale = (1.35, .18, .55); lf.rotation_euler = (0, r.uniform(-.7, .7), a)
        for s in (-1, 1):                                        # candles beside the mat
            K.cyl((x0 + s * .56, -.42, .075), .060, .15, m=soft('#FFF1D6', .5, sss=.3, name='ycd'), verts=32); f = K.sphere((x0 + s * .56, -.42, .200), .030, m=K.mat('#FFB43C', .4, emit=9, name='fireY'), seg=16); f.scale = (.8, .8, 1.7)
        self.fl = [K.point((x0 + s * .56, -.50, .34), 9.0, (1, .62, .28)) for s in (-1, 1)]
        for p in self.fl:
            p.data.shadow_soft_size = .12
        self.dim = P.area((x0 - 1.4, -2.2, 2.0), (x0, 0, .5), 15, (.42, .54, 1.0), 1.4)
        self.on = [P.area((x0 + 1.7, -2.5, 2.5), (x0, 0, .7), 96, (1.0, .92, .80), 1.3), P.area((x0 - 2.0, -1.9, 1.9), (x0, 0, .7), 44, (.80, .84, 1.0), 1.6), P.area((x0, 1.3, 3.0), (x0, 0, .8), 70, (1.0, .95, .90), 1.0), P.area((x0, .8, 3.1), (x0, 2.6, 1.0), 70, (1.0, .95, .92), 1.6)]; self.e = [o.data.energy for o in self.on]

    def light(self, k, t):
        for o, e in zip(self.on, self.e):
            o.data.energy = e * k; o.hide_render = k <= 0
        for i, p in enumerate(self.fl):
            p.data.energy = (9 if k <= 0 else 1.5) * (1 + .14 * math.sin(t * 13 + i * 2) + .08 * math.sin(t * 29 + i))
