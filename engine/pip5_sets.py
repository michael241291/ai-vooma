"""Sets and props for Social Battery episodes: diner + under the table (battery-birthday), dentist + cloud dream (battery-dentist). Same conventions as pip2.py."""
import math, random
import bpy
from mathutils import Vector
import pip_kit as K, pip2 as P, pip4_sets as Q
soft = P.soft; puff = P.puff


def link(o, a, b):
    """Stretch a unit-height cylinder/cone between two world points."""
    a, b = Vector(a), Vector(b); d = b - a; o.location = (a + b) / 2; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); o.scale = (1, 1, d.length)


def gingham(name, a='#E23E57', b='#FFF6EA', n=16, em=0.0):
    import cairo, os
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1024, 1024); c = cairo.Context(s); q = 1024 / n; A = K_rgb(a); B = K_rgb(b)
    for i in range(n):
        for j in range(n):
            k = (i % 2) + (j % 2); c.set_source_rgb(*[A[m] * k / 2 + B[m] * (1 - k / 2) for m in range(3)]); c.rectangle(i * q, j * q, q + 1, q + 1); c.fill()
    os.makedirs(P.TEX2, exist_ok=True); p = f'{P.TEX2}/ging_{name}.png'; s.write_to_png(p); return K.imgmat(p, em=em)


def K_rgb(h):
    return [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]


# ---------------- diner ----------------
SEATZ = .30


def diner():
    """Booth facing the camera; Pip sits at z=SEATZ behind the table (cloth to the floor, top z=.30). Guests can pop up behind the booth (y=.95)."""
    for i in range(-6, 7):
        for j in range(-5, 7):
            K.box((i * .5, j * .5, -.05), (.5, .5, .1), m=soft('#FFF6EA' if (i + j) % 2 else '#2BB5A0', .22, coat=.5, name='dck' + str((i + j) % 2)))
    K.box((0, 2.6, 2), (7, .1, 5), m=soft('#FFD27A', .85, bump=.05, bscale=200, name='dwl')); red = soft('#E23E57', .35, coat=.5, name='dbo'); red2 = soft('#F25A70', .35, coat=.5, name='dbo2'); wh = soft('#FFF6EA', .4, coat=.4, name='dwh')
    K.box((0, 2.52, 1.35), (7, .06, .10), m=red); K.box((0, 2.52, 1.22), (7, .05, .05), m=wh)
    for x in (-1.0, 1.0):                                         # windows with a night street
        K.box((x, 2.53, 2.05), (1.25, .05, 1.0), m=wh, bevel=.03); K.box((x, 2.50, 2.05), (1.10, .05, .86), m=K.mat('#2B4AA8', .4, emit=.8, name='skynD'))
        r = random.Random(int(x * 7) + 9)
        for _ in range(9):
            K.sphere((x + r.uniform(-.48, .48), 2.46, 2.05 + r.uniform(-.34, .38)), r.uniform(.02, .055), m=K.mat(r.choice(('#FFC93C', '#FF7FA8', '#8EE3FF')), .4, emit=2.2, name=None), seg=14).scale = (1, .1, 1)
        K.box((x, 2.46, 2.05), (.04, .04, .86), m=wh)
    for x in (-1.05, 1.05):                                       # pendant lamps
        K.cyl((x, 1.5, 2.6), .012, 1.0, m=soft('#1B1F3B', .5, name='dcd')); K.cone((x, 1.5, 2.12), .24, .07, .20, m=red, verts=40); K.sphere((x, 1.5, 2.02), .09, m=K.mat('#FFE9B8', .4, emit=7, name='slD'), seg=16)
    puff((0, .46, .52), (3.6, .26, 1.0), red, crease=.4)
    for i in range(-4, 5):                                        # tufted back
        puff((i * .40, .36, .60), (.36, .16, .76), red2, crease=.05)
    puff((0, .46, 1.03), (3.7, .32, .10), wh, crease=.3); puff((0, .05, .16), (3.4, .80, .26), red2, crease=.3)
    P.area((1.6, -2.4, 2.4), (0, 0, .7), 92, (1.0, .88, .72), 1.2); P.area((-1.9, -1.9, 1.7), (0, 0, .7), 40, (.72, .80, 1.0), 1.6); P.area((0, .75, 2.8), (0, 0, .7), 52, (1.0, .92, .82), .9); P.area((0, .9, 2.9), (0, 2.4, 1.3), 48, (1.0, .88, .66), 1.4)


def table_cloth():
    g = gingham('t', n=20, em=0.0); K.box((0, -.62, .275), (1.9, .62, .05), m=soft('#FFF6EA', .7, name='tbt'), bevel=.02); K.plane((0, -.62, .3015), 1.9, .62, g, rot=(0, 0, 0)); K.plane((0, -.936, .0), 1.9, .62, g)
    for i in range(10):                                           # scalloped trim
        K.sphere((-.855 + i * .19, -.94, .235), .098, m=soft('#FFF6EA', .8, name='tbs'), seg=24).scale = (1, .12, .62)
    wh = soft('#FFFFFF', .2, coat=.8, name='plt'); K.cyl((.42, -.60, .312), .15, .016, m=wh, verts=48); o = K.sphere((.42, -.60, .32), .10, m=soft('#C8803A', .6, bump=.3, bscale=60, name='bun'), seg=28); o.scale = (1, 1, .75)
    K.cyl((.42, -.60, .345), .108, .022, m=soft('#7ED321', .5, name='let'), verts=28); o = K.sphere((.42, -.60, .355), .10, m=soft('#D9924A', .45, coat=.3, name='bun2'), seg=28); o.scale = (1, 1, .82)


def cake(parent=None, s=1.0):
    """Two-tier birthday cake with three candles; origin at the plate bottom. Returns (root, flames)."""
    e = K.empty((0, 0, 0), parent); e.scale = (s, s, s); pk = soft('#FF8FB5', .45, coat=.3, name='ck1'); cr = soft('#FFF6EA', .5, coat=.3, name='ck2'); K.cyl((0, 0, .010), .21, .02, m=soft('#DCE3EE', .15, coat=1, name='ck0'), parent=e, verts=56)
    K.cyl((0, 0, .075), .165, .11, m=pk, parent=e, verts=56); K.cyl((0, 0, .175), .115, .09, m=cr, parent=e, verts=48); cols = ('#FF4D5E', '#3A86FF', '#FFC93C')
    for i in range(14):
        a = i / 14 * 6.283; K.sphere((.155 * math.cos(a), .155 * math.sin(a), .132), .030, m=cr, parent=e, seg=14)
    for i in range(10):
        a = i / 10 * 6.283; K.sphere((.105 * math.cos(a), .105 * math.sin(a), .222), .024, m=pk, parent=e, seg=14)
    fl = []
    for i, x in enumerate((-.055, 0, .055)):
        K.cyl((x, 0, .275), .011, .10, m=soft(cols[i], .4, name='cn%d' % i), parent=e); f = K.sphere((x, 0, .350), .022, m=K.mat('#FFB43C', .4, emit=10, name='fireK'), parent=e, seg=14); f.scale = (.8, .8, 1.6); fl.append(f)
    return e, fl


def slice_plate(loc):
    e = K.empty(loc); K.cyl((0, 0, .010), .19, .02, m=soft('#FFFFFF', .2, coat=.8, name='plt'), parent=e, verts=48); w = K.empty((0, 0, .02), e); w.rotation_euler = (0, 0, .5)
    for z, h, c in ((.03, .06, '#FFE2A8'), (.07, .02, '#FF5A7A'), (.11, .06, '#FFE2A8'), (.155, .035, '#FF8FB5')):
        o = K.cyl((0, 0, z), .13, h, m=soft(c, .5, coat=.2, name='sl_' + c), parent=w, verts=3); o.scale = (.85, 1.1, 1)
    K.sphere((0, .03, .20), .035, m=soft('#E5243B', .2, coat=1, name='chy'), parent=w, seg=18); return e


def cupcake():
    e = K.empty((0, 0, 0)); K.cone((0, 0, .04), .05, .07, .08, m=soft('#22C3D6', .5, name='cup1'), parent=e, verts=28)
    for z, r in ((.09, .078), (.125, .060), (.155, .040)):
        K.sphere((0, 0, z), r, m=soft('#FFF1F6', .5, coat=.2, name='cup2'), parent=e, seg=22).scale = (1, 1, .55)
    K.cyl((0, 0, .215), .011, .10, m=soft('#FF4FA3', .4, name='cup3'), parent=e); f = K.sphere((0, 0, .295), .026, m=K.mat('#FFB43C', .4, emit=11, name='fireK'), parent=e, seg=14); f.scale = (.8, .8, 1.6); return e


def crown(ch, col='#FFD23F'):
    h = K.empty((0, .0, .59), ch.root); m = soft(col, .2, coat=1, name='crw'); o = K.cyl((0, 0, .02), .20, .08, m=m, parent=h, verts=48); o.scale = (1, .85, 1)
    for i in range(9):
        a = i / 9 * 6.283 + .35; K.cone((.185 * math.cos(a), .157 * math.sin(a), .10), .05, .004, .11, m=m, parent=h, verts=16); K.sphere((.185 * math.cos(a), .157 * math.sin(a), .16), .021, m=soft(('#FF4FA3', '#3A86FF', '#5CE07B')[i % 3], .2, coat=1, name='crj%d' % (i % 3)), parent=h, seg=14)
    return h


def waiter_hat(ch, col='#E23E57'):
    """Folded paper diner hat."""
    h = K.empty((0, 0, .60), ch.root); h.rotation_euler = (-.05, .10, 0); puff((0, 0, .03), (.44, .30, .13), soft('#FFFFFF', .7, name='wh1'), h, crease=.5, lv=2); puff((0, 0, .02), (.455, .315, .045), soft(col, .6, name='wh2'), h, crease=.6, lv=2); return h


class Under:
    """Under the table at x0: glowing cloth walls, shoes outside. light(on) = the birthday candle."""

    def __init__(self, x0):
        for i in range(-4, 5):
            for j in range(-5, 5):
                K.box((x0 + i * .5, j * .5, -.05), (.5, .5, .1), m=soft('#FFF6EA' if (i + j) % 2 else '#2BB5A0', .22, coat=.5, name='dck' + str((i + j) % 2)))
        g = gingham('u', a='#C22A48', b='#F0C9A8', n=16, em=.16); K.plane((x0, .85, 1.36), 3.4, 2.3, g); w = P.wood('#6B3A1E', '#A8693C', 2.5, 'utw')
        for s in (-1, 1):
            K.plane((x0 + s * 1.45, -.3, 1.36), 3.4, 2.3, g, rot=(math.pi / 2, 0, -s * 1.25)); K.box((x0 + s * 1.02, .62, .8), (.10, .10, 1.7), m=w, bevel=.02)
        K.box((x0, -.2, 1.62), (3.2, 2.2, .08), m=w)
        K.box((x0, 1.9, .2), (6, .1, 1.2), m=K.mat('#FFC46B', .6, emit=1.5, name='skynU'))
        for x, c in ((-.78, '#1B1F3B'), (-.56, '#1B1F3B'), (.10, '#E23E57'), (.33, '#E23E57'), (.82, '#3A86FF'), (1.02, '#3A86FF')):
            puff((x0 + x, 1.00, .065), (.19, .30, .14), soft(c, .3, coat=.6, name='sho' + c), lv=2)
        self.dim = [P.area((x0 - 1.3, -2.3, 1.4), (x0 - .25, 0, .3), 23, (.68, .62, 1.0), 1.2), P.area((x0 + .9, -1.5, 1.1), (x0 - .3, 0, .3), 5, (1.0, .72, .5), .9), P.area((x0 - .2, 1.6, .5), (x0 - .2, 0, .25), 26, (1.0, .70, .40), 1.0)]
        self.c = K.point((x0 + .30, -.62, .62), 0, (1.0, .70, .36)); self.c.data.shadow_soft_size = .10

    def light(self, on):
        self.c.data.energy = 26 if on else 0


# ---------------- dentist ----------------
def clinic():
    """Mint dentist room; the chair seat is at z=.22 around x=0."""
    K.box((0, 0, -.05), (7, 8, .1), m=soft('#DDEBF5', .2, coat=.6, name='cfl')); K.box((0, 1.9, 2), (7, .1, 5), m=soft('#8FE0CF', .85, bump=.05, bscale=200, name='cwl')); wh = soft('#FFFFFF', .35, coat=.5, name='cwh2')
    for i in range(-9, 10):
        for k in range(4):
            K.box((i * .33 + (.165 if k % 2 else 0), 1.84, .13 + k * .24), (.315, .03, .225), m=soft('#F6FCFF', .25, coat=.6, name='ctl'), bevel=.012)
    K.box((0, 1.82, 1.08), (7, .08, .06), m=soft('#FF8A7A', .5, name='crl'), bevel=.01)
    K.box((-.92, 1.82, 1.78), (.72, .05, .86), m=soft('#FF8A7A', .4, name='pfr'), bevel=.02); K.box((-.92, 1.79, 1.78), (.62, .04, .76), m=soft('#FFF1C9', .7, name='pin'))   # smiling tooth poster
    t = K.empty((-.92, 1.75, 1.80)); [setattr(K.sphere((q * .085, 0, .07), .125, m=wh, parent=t, seg=32), 'scale', (1, .25, 1.05)) for q in (-1, 1)]; setattr(K.sphere((0, 0, .03), .15, m=wh, parent=t, seg=32), 'scale', (1.12, .22, .9))
    for s in (-1, 1):
        setattr(K.sphere((s * .095, 0, -.11), .085, m=wh, parent=t, seg=28), 'scale', (.85, .28, 1.75)); K.sphere((s * .07, -.032, .09), .024, m=soft('#1B1F3B', .3, name='hink'), parent=t, seg=14); K.sphere((s * .115, -.030, .035), .022, m=soft('#FF9EB5', .5, name='tbl2'), parent=t, seg=12).scale = (1, .3, .7)
    for i in range(9):
        a = math.pi * (1.15 + .70 * i / 8); K.sphere((.055 * math.cos(a), -.035, .058 + .045 * math.sin(a)), .0095, m=soft('#1B1F3B', .3, name='hink'), parent=t, seg=8)
    K.box((1.0, 1.82, 1.82), (.95, .05, .95), m=wh, bevel=.02); K.box((1.0, 1.79, 1.82), (.83, .05, .83), m=K.mat('#8ED6FF', .4, emit=.95, name='skynG'))   # window
    for k in range(6):
        K.box((1.0, 1.75, 1.50 + k * .135), (.83, .03, .022), m=wh)
    K.box((1.30, 1.35, .42), (1.0, .55, .84), m=soft('#FFC24B', .4, coat=.4, name='cab'), bevel=.02); K.box((1.30, 1.33, .86), (1.06, .62, .05), m=wh, bevel=.01)
    for i, (x, c, h) in enumerate(((1.0, '#FF5A8A', .20), (1.18, '#7B61FF', .15), (1.36, '#22C3D6', .23))):
        K.cyl((x, 1.25, .885 + h / 2), .055, h, m=soft(c, .2, coat=.8, name='cb%d' % i), verts=24); K.cyl((x, 1.25, .905 + h), .030, .05, m=wh, verts=16)
    ch = soft('#4C6BFF', .35, coat=.5, name='dch'); ch2 = soft('#6D88FF', .35, coat=.5, name='dch2'); me = soft('#DCE3EE', .2, coat=1, name='dme')
    puff((0, .02, .13), (.80, .86, .17), ch2, crease=.25); puff((0, .40, .55), (.76, .20, .86), ch, crease=.2); puff((0, .36, 1.06), (.44, .20, .24), ch2, crease=.2); K.cyl((0, .05, .02), .34, .06, m=me, verts=48)
    K.cyl((.0, .95, 2.30), .024, 1.2, m=me, rot=(math.pi / 2, 0, 0))
    l = K.empty((0, .42, 1.98)); l.rotation_euler = (.95, 0, 0)                 # the big lamp
    puff((0, 0, .05), (.62, .30, .14), wh, l, crease=.2)
    for s in (-1, 0, 1):
        K.cyl((s * .18, 0, -.02), .080, .03, m=K.mat('#FFF6D8', .4, emit=7, name='slL'), parent=l, verts=28)
    P.area((1.6, -2.4, 2.4), (0, 0, .7), 86, (1.0, .93, .84), 1.2); P.area((-1.9, -1.9, 1.7), (0, 0, .7), 42, (.74, .86, 1.0), 1.6); P.area((0, .85, 2.7), (0, 0, .7), 50, (1.0, .97, .92), .9); P.area((0, .2, 2.9), (0, 1.9, 1.3), 40, (1.0, .97, .94), 1.4)


def head_mirror(ch):
    h = K.empty((0, 0, .545), ch.root); b = soft('#1B1F3B', .4, coat=.4, name='hmb'); o = Q.torus((0, .01, .0), .285, .020, b, parent=h, scale=(1, .84, 1.6)); K.cyl((0, -.27, .075), .105, .022, m=soft('#DCE3EE', .15, coat=1, name='dme2'), parent=h, rot=(math.pi / 2 - .25, 0, 0), verts=40); K.cyl((0, -.284, .072), .082, .012, m=soft('#9CD8F2', .08, coat=1, name='hmm'), parent=h, rot=(math.pi / 2 - .25, 0, 0), verts=40)


def scrubs(ch, col='#FFFFFF', trim='#FF8A7A'):
    m = soft(col, .8, bump=.15, bscale=120, name='scr' + col); puff((0, -.02, .075), (.60, .50, .15), m, ch.root, lv=3, crease=.2)
    puff((.13, -.262, .085), (.10, .02, .075), soft(trim, .6, name='scr2'), ch.root, lv=2, crease=.3)


def bib(ch):
    e = K.empty((0, 0, 0), ch.root); puff((0, -.275, .065), (.40, .05, .16), soft('#8EE3FF', .7, name='bib'), e, lv=2, crease=.3)
    for s in (-1, 1):
        K.sphere((s * .185, -.285, .125), .024, m=soft('#DCE3EE', .2, coat=1, name='dme'), parent=e, seg=14)
    return e


def tool_mirror():
    """(rod unit cylinder, mirror head)"""
    m = soft('#EEF2F8', .15, coat=1, name='tmr'); r = K.cyl((0, 0, 0), .015, 1.0, m=m, verts=16); h = K.cyl((0, 0, 0), .047, .016, m=m, rot=(math.pi / 2, 0, 0), verts=32); return r, h


def drill():
    m = soft('#FF5A5F', .3, coat=.7, name='drl'); return K.cyl((0, 0, 0), .034, 1.0, m=m, verts=20), K.cone((0, 0, 0), .020, .004, 1.0, m=soft('#DCE3EE', .15, coat=1, name='dme2'), verts=14)


def gas_mask():
    """Soft nose mask with a hose stub; origin at the contact point, faces -Y."""
    e = K.empty((0, 0, 0)); m = soft('#FF9ECb', .35, coat=.6, name='gm1'); K.sphere((0, -.02, 0), .115, m=m, parent=e, seg=32).scale = (1.15, .62, .92); Q.torus((0, .0, 0), .118, .022, soft('#FFFFFF', .4, coat=.4, name='gm2'), rot=(math.pi / 2, 0, 0), parent=e, scale=(1.12, .92, 1)); K.cyl((0, -.10, 0), .040, .06, m=soft('#FFFFFF', .4, coat=.4, name='gm2'), parent=e, rot=(math.pi / 2, 0, 0)); return e


class Dream:
    """Pink cloud heaven at x0. pose(t) bobs the main cloud; its top is at z=.36 + return value."""

    def __init__(self, x0):
        import cairo, os
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 64, 512); c = cairo.Context(s); g = cairo.LinearGradient(0, 0, 0, 512)
        for p, q in ((0, (.36, .30, .82)), (.45, (.93, .52, .82)), (.75, (1, .74, .66)), (1, (1, .88, .72))):
            g.add_color_stop_rgb(p, *q)
        c.set_source(g); c.paint(); os.makedirs(P.TEX2, exist_ok=True); p = P.TEX2 + '/dream.png'; s.write_to_png(p); self.x0 = x0; K.plane((x0, 4.2, 1.0), 9, 7.0, K.imgmat(p, em=.9))
        w = soft('#FFF3F8', .95, sss=.2, name='dcl'); w2 = soft('#FFD9EA', .95, name='dcl2'); r = random.Random(8); self.c = K.empty((x0, 0, 0))
        for x, y, z, q in ((0, 0, .16, .40), (-.42, .02, .13, .33), (.42, .02, .13, .33), (-.78, .06, .10, .24), (.78, .06, .10, .24), (-.22, -.24, .08, .27), (.24, -.24, .08, .27), (-.58, -.18, .06, .23), (.60, -.18, .06, .23), (0, .28, .18, .34)):
            o = K.sphere((x, y, z), q, m=w, parent=self.c, seg=36); o.scale = (1, 1, .62)
        for cx, cy, cz, q in ((-1.15, 2.4, .55, .9), (1.25, 2.6, .30, 1.0), (.2, 3.2, -.25, 1.6), (-1.0, 3.4, 1.75, .6), (1.05, 3.2, 1.55, .7)):
            for i in range(6):
                a = i / 6 * 6.283; o = K.sphere((x0 + cx + q * .42 * math.cos(a), cy + .1 * math.sin(a), cz + q * .12 * abs(math.sin(a * 1.5))), q * r.uniform(.22, .33), m=w2, seg=28); o.scale = (1.1, .7, .72)
        st = K.mat('#FFF6C8', .5, emit=3.2, name='starD')
        for _ in range(26):
            K.sphere((x0 + r.uniform(-1.7, 1.7), 3.9, r.uniform(1.4, 3.0)), r.uniform(.010, .026), m=st, seg=8)
        P.area((x0 + 1.6, -2.4, 2.3), (x0, 0, .6), 74, (1.0, .86, .78), 1.4); P.area((x0 - 1.9, -1.8, 1.5), (x0, 0, .6), 40, (.80, .66, 1.0), 1.7); P.area((x0 - .2, 1.3, 2.4), (x0, 0, .7), 62, (1.0, .80, .92), 1.0); P.area((x0, 1.2, 2.6), (x0, 2.8, .6), 60, (1.0, .82, .86), 1.8)

    def pose(self, t):
        b = .035 * math.sin(t * 2.0); self.c.location = (self.x0, 0, b); return b
