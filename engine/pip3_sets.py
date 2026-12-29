"""Sets and props for Social Battery episodes made by the daily routine (salon, plane cabin). Same conventions as pip2.py."""
import math, random
import bpy
from mathutils import Vector
import pip_kit as K, pip2 as P
soft = P.soft; puff = P.puff


def hand(ch, i, off=(0, 0, 0)):
    """World position of a character's hand (0 = screen left arm). Call after view_layer.update()."""
    s = -1 if i == 0 else 1
    return ch.arms[i].matrix_world @ Vector((s * .075 + off[0], -.02 + off[1], -.17 + off[2]))


# ---------------- salon ----------------
def salon(x0=0.0):
    r = random.Random(12); gold = soft('#F4B41A', .22, coat=.8, name='goldS')
    for i in range(-5, 6):                                       # checker floor
        for j in range(-6, 5):
            K.box((x0 + i * .5, j * .5, -.05), (.5, .5, .1), m=soft('#FFF6EA' if (i + j) % 2 else '#FF8FA8', .22, coat=.5, name='chk' + str((i + j) % 2)))
    K.box((x0, 1.75, 2), (6, .1, 5), m=soft('#2BB5A0', .8, bump=.06, bscale=200, name='wallS'))
    for i in range(-9, 10):                                      # white tiles below
        for k in range(4):
            K.box((x0 + i * .31 + (.155 if k % 2 else 0), 1.69, .12 + k * .22), (.295, .03, .205), m=soft('#F3FBF8', .25, coat=.6, name='tileS'), bevel=.012)
    K.box((x0, 1.66, 1.0), (6, .10, .06), m=gold, bevel=.012)
    for sx in (-1, 1):                                           # two round bulb mirrors
        cx = x0 + sx * .82; K.cyl((cx, 1.68, 1.72), .50, .05, m=gold, rot=(math.pi / 2, 0, 0), verts=64); K.cyl((cx, 1.655, 1.72), .44, .05, m=soft('#BFEDF2', .12, coat=1, name='mir'), rot=(math.pi / 2, 0, 0), verts=64)
        for d in (-.12, .06):
            K.box((cx + d, 1.625, 1.74), (.05, .008, .55), m=soft('#E9FBFD', .2, name='shine'), rot=(0, .6, 0))
        for i in range(14):
            a = i / 14 * 6.283; K.sphere((cx + .47 * math.cos(a), 1.62, 1.72 + .47 * math.sin(a)), .035, m=K.mat('#FFE9B8', .3, emit=9.0, name='slS'), seg=10)
    K.box((x0, 1.52, 1.10), (3.2, .26, .05), m=P.wood('#8A4B2A', '#C27B45', 2.2, 'shelfS'), bevel=.01); x = x0 - 1.4
    cols = ['#FF5A8A', '#FFC93C', '#7B61FF', '#3A86FF', '#FF7F11', '#FFFFFF']
    while x < x0 + 1.4:
        h = r.uniform(.14, .26); w = r.uniform(.045, .065); m = soft(r.choice(cols), .2, coat=.8, name=None)
        K.cyl((x, 1.50, 1.125 + h / 2), w, h, m=m, verts=24); K.cyl((x, 1.50, 1.125 + h + .025), w * .45, .06, m=soft('#2B2B38', .3, name='capS'), verts=16); x += w * 2 + r.uniform(.02, .10)
    P.area((x0 + 1.6, -2.4, 2.4), (x0, 0, .7), 88, (1.0, .88, .74), 1.2); P.area((x0 - 1.9, -1.8, 1.7), (x0, 0, .7), 36, (.70, .80, 1.0), 1.6); P.area((x0 - .4, 1.1, 2.9), (x0, 0, .9), 60, (1.0, .92, .95), .8)


def salon_chair(loc):
    e = K.empty(loc); b = soft('#2B2F55', .35, coat=.5, name='lea'); ch = soft('#D9DEE8', .18, coat=1, name='chr')
    puff((0, .02, .15), (.80, .66, .15), b, e, crease=.3); puff((0, .36, .50), (.74, .15, .62), b, e, crease=.2)
    for sx in (-1, 1):
        puff((sx * .47, .02, .30), (.12, .56, .10), b, e, crease=.3); K.cyl((sx * .47, .12, .20), .022, .16, m=ch, parent=e)
    K.cyl((0, 0, .06), .30, .05, m=ch, parent=e, verts=48); K.cyl((0, 0, .10), .07, .1, m=ch, parent=e); return e


def rollers(ch, col='#FF5A8A'):
    h = K.empty((0, 0, .60), ch.root); m = soft(col, .35, coat=.6, name='rol'); w = soft('#FFD3E0', .4, coat=.4, name='rol2'); hr = soft('#8A3B12', .6, bump=.4, bscale=60, name='rolh')
    for x, y, z, rz in ((-.17, -.10, .0, 0), (0, -.14, .03, 0), (.17, -.10, .0, 0), (-.10, .06, .10, .1), (.10, .06, .10, -.1), (-.23, .08, -.02, 0), (.23, .08, -.02, 0)):
        K.cyl((x, y, z), .070, .15, m=m, parent=h, rot=(0, math.pi / 2, rz), verts=28); K.cyl((x, y, z), .078, .075, m=hr, parent=h, rot=(0, math.pi / 2, rz), verts=28)
        for s in (-1, 1):
            K.cyl((x + s * .078, y, z), .078, .016, m=w, parent=h, rot=(0, math.pi / 2, rz), verts=28)
    return h


def perm(ch, col='#A8481A'):
    """Huge curly perm; scale the returned empty."""
    h = K.empty((0, .02, .47), ch.root); m = soft(col, .7, bump=.8, bscale=38, sheen=.6, name='prm'); r = random.Random(6); n = 76
    K.sphere((0, .02, .22), .27, m=m, parent=h, seg=32)
    for i in range(n):
        u = 1 - 1.62 * (i + .5) / n; a = i * 2.39996; q = math.sqrt(max(0, 1 - u * u)); x, y, z = q * math.cos(a), q * math.sin(a), u
        if y < -.2 and z < -.12:                                # keep the face clear
            continue
        K.sphere((.35 * x, .02 + .27 * y, .24 + .28 * z), r.uniform(.082, .108), m=m, parent=h, seg=20)
    return h


def quiff(ch, col='#FF4FA3'):
    m = soft(col, .55, bump=.5, bscale=50, sheen=.5, name='qf'); h = K.empty((0, 0, .58), ch.root)
    for x, y, z, s, ry in ((-.10, .02, .03, (.40, .42, .16), -.1), (.02, -.08, .11, (.40, .30, .17), -.25), (.12, -.12, .20, (.30, .24, .16), -.5), (.20, -.13, .29, (.17, .17, .13), -.8)):
        puff((x, y, z), s, m, h, rot=(0, ry, 0), lv=3)
    return h


def ponytail(ch, col='#FFD23F'):
    m = soft(col, .55, bump=.5, bscale=50, sheen=.5, name='pt'); h = K.empty((0, 0, .56), ch.root); o = K.sphere((0, .05, 0), .29, m=m, parent=h, seg=36); o.scale = (1.0, .82, .50)
    for i in range(5):
        K.sphere((.02 + .055 * i, .12, .17 + .07 * i - .022 * i * i), .092 - .008 * i, m=m, parent=h, seg=20)
    K.cyl((0, .12, .125), .075, .05, m=soft('#FF4D5E', .4, name='pt2'), parent=h)


def apron(ch, col='#2B2F55'):
    puff((0, -.245, .085), (.44, .06, .17), soft(col, .7, bump=.2, bscale=120, name='apr'), ch.root, lv=2)


def hairdryer(col='#FF4D5E'):
    """Nozzle points to -X; origin at the grip."""
    e = K.empty((0, 0, 0)); m = soft(col, .2, coat=1, name='dry'); d = soft('#2B2F55', .3, coat=.6, name='dry2')
    puff((0, 0, -.01), (.06, .07, .20), d, e, lv=2); puff((.0, 0, .13), (.24, .15, .15), m, e); K.cone((-.16, 0, .13), .065, .045, .12, m=d, parent=e, rot=(0, -math.pi / 2, 0), verts=28); K.cyl((.115, 0, .13), .05, .02, m=d, parent=e, rot=(0, math.pi / 2, 0)); return e


def scissors():
    """Returns (root, blade A, blade B); rotate blades on y to snip."""
    e = K.empty((0, 0, 0)); s = K.mat('#F4F8FF', .3, emit=.35, name='scs'); h = soft('#FFC93C', .3, coat=.7, name='scs2'); out = []
    for k in (-1, 1):
        b = K.empty((0, k * .004, 0), e); K.cone((0, 0, .12), .026, .005, .25, m=s, parent=b, verts=12).scale = (1, .35, 1)
        bpy.ops.mesh.primitive_torus_add(major_radius=.036, minor_radius=.011, major_segments=24, minor_segments=10); o = bpy.context.object; o.location = (-k * .03, 0, -.06); o.rotation_euler = (math.pi / 2, 0, 0); o.data.materials.append(h); o.parent = b; out.append(b)
    return e, out[0], out[1]


def beanie(ch, col='#3A86FF', col2='#FFFFFF'):
    h = K.empty((0, 0, .54), ch.root); m = soft(col, .9, bump=.7, bscale=70, sheen=.6, name='bn'); w = soft(col2, .95, bump=.7, bscale=60, sheen=.6, name='bn2')
    o = K.sphere((0, .02, .03), .31, m=m, parent=h, seg=40); o.scale = (1, .84, .86); puff((0, 0, .02), (.63, .53, .13), w, h, lv=3); K.sphere((0, .02, .32), .075, m=w, parent=h, seg=24); return h


class Puffs:
    """Ring of little steam clouds: pose(seconds since the poof)."""

    def __init__(self, loc, n=16, col='#FFFFFF', out=.62):
        self.loc = loc; self.out = out; m = soft(col, .9, name='cld'); m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (1, 1, 1, 1); m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .25
        r = random.Random(n); self.p = [(K.sphere((0, 0, 0), .10, m=m, seg=18), i * 2.4, r.uniform(.55, 1.25), r.uniform(.5, 1.35)) for i in range(n)]

    def pose(self, t, dur=.44):
        u = t / dur
        for o, a, k, z in self.p:
            on = 0 <= u < 1; K.show(o, on)
            if on:
                d = self.out * k * (.45 + .75 * (1 - (1 - u) ** 3)); s = z * 1.3 * math.sin(math.pi * min(1, u * .85 + .15)) + .01; o.location = (self.loc[0] + d * math.cos(a), self.loc[1] - .30, self.loc[2] + d * (math.sin(a) * .62 + .38 * abs(math.cos(a)))); o.scale = (s, s, s)


# ---------------- plane ----------------
def cabin():
    """Three seats facing the camera (seat top z=.30), window wall on the left, more rows behind. Returns lights for dimming."""
    K.box((0, 0, -.05), (6, 8, .1), m=soft('#28335E', .95, bump=.5, bscale=120, sheen=.5, name='cbf')); cream = soft('#C9CBD8', .5, coat=.15, name='cbw'); st = soft('#2F5FD0', .75, bump=.25, bscale=170, sheen=.5, name='seat'); st2 = soft('#3E74EA', .75, bump=.25, bscale=170, sheen=.5, name='seat2'); wh = soft('#FFFFFF', .85, bump=.2, bscale=150, name='anti'); arm = soft('#B9C2D6', .35, coat=.4, name='sarm')
    K.box((0, 3.6, 2), (6, .1, 5), m=soft('#A9B0C8', .6, name='cbb'))
    for i in range(13):
        K.cyl((-.60 + i * .10, 3.48, 1.0), .065, 2.3, m=soft('#D8436F', .85, sheen=.4, name='curt'), verts=20)
    K.box((0, 3.45, 2.16), (1.5, .08, .06), m=soft('#F4B41A', .25, coat=.8, name='crod'))
    for j, y in enumerate((.42, 1.45, 2.45)):
        for x in (-.86, 0, .86):
            if (j and x < -.5) or (x > .5 and j == 2):
                continue
            puff((x, y, .62), (.80, .22, 1.02), st if j % 2 == 0 else st2, crease=.15); puff((x, y - .02, 1.18), (.56, .24, .30), st2, crease=.15); puff((x, y - .135, 1.20), (.44, .05, .22), wh, lv=2)
            if j == 0:
                puff((x, -.02, .20), (.80, .72, .22), st2, crease=.2)
        if j == 0:
            for x in (-.43, .43):
                puff((x, -.10, .40), (.075, .52, .07), arm, crease=.3); K.box((x, -.02, .24), (.05, .30, .28), m=arm, bevel=.01)
    for sx in (-1, 1):                                           # overhead bins
        for k in range(4):
            puff((sx * 1.15, .3 + k * 1.05, 2.28), (.95, 1.0, .46), cream, crease=.35); K.box((sx * .80, -.215 + k * 1.05 + .1, 2.22), (.16, .02, .05), m=arm)
        K.box((sx * .60, 1.5, 2.50), (.05, 5, .03), m=K.mat('#CFE4FF', .4, emit=1.6, name='skynC'))
    K.box((0, 1.5, 2.58), (3.4, 6, .05), m=cream)
    w = K.empty((-1.12, 1.15, 0)); w.rotation_euler = (0, 0, math.radians(38))     # window wall turned to the camera
    K.box((0, .06, 1.2), (4.4, .08, 2.8), m=cream, parent=w)
    for x in (.22, 1.12):
        puff((x, 0, 1.60), (.62, .07, .84), soft('#DAD3C6', .4, name='wfr'), w, crease=.1); puff((x, -.03, 1.60), (.50, .04, .70), K.mat('#7CC8FF', .5, emit=1.1, name='skynW'), w, crease=.1)
        K.box((x, -.056, 1.37), (.46, .012, .19), m=soft('#7C8A96', .8, name='tarm'), parent=w, bevel=.005); K.box((x, -.064, 1.33), (.16, .012, .018), m=soft('#FFFFFF', .8, name='tarl'), parent=w)
    tw = soft('#F4F6FB', .5, name='twr'); K.box((.31, -.066, 1.56), (.07, .012, .26), m=tw, parent=w); K.box((.31, -.070, 1.72), (.17, .012, .10), m=soft('#FF5A5F', .5, name='twr2'), parent=w, bevel=.004)   # control tower: still at the airport
    K.box((.12, -.068, 1.44), (.20, .012, .09), m=soft('#FFC93C', .5, name='trk1'), parent=w, bevel=.004)
    for q in (.06, .18):
        K.cyl((q, -.075, 1.395), .024, .012, m=soft('#1B1F3B', .5, name='whl'), parent=w, rot=(math.pi / 2, 0, 0))
    a = [P.area((1.3, -2.4, 2.1), (0, 0, .8), 78, (1.0, .87, .70), 1.2), P.area((-1.6, -2.0, 1.7), (0, 0, .8), 36, (.62, .76, 1.0), 1.5), P.area((0, .9, 2.45), (0, 0, .9), 40, (.85, .92, 1.0), .9), P.area((0, 1.9, 2.4), (0, 2.6, .8), 26, (1, .95, .9), 1.2)]
    return a, [o.data.energy for o in a]


def sleep_mask(ch, col='#7B3FF2'):
    h = K.empty((0, 0, .405), ch.root); m = soft(col, .55, bump=.2, bscale=150, sheen=.6, name='msk'); d = soft('#FFE066', .5, name='msk2'); puff((0, -.31, .015), (.22, .09, .15), m, h, lv=3)
    for sx in (-1, 1):
        o = K.sphere((sx * .135, -.29, 0), .10, m=m, parent=h, seg=36); o.scale = (1.62, .95, 1.38)
        for i in range(9):                                        # strap hugging the head
            K.sphere((sx * (.285 + .045 * math.sin(i / 8 * math.pi * .5)), -.22 + .045 * i, 0), .026, m=d, parent=h, seg=12)
        for i in range(11):                                       # stitched closed eye
            a = math.pi * (1.12 + .76 * i / 10); K.sphere((sx * .135 + .075 * math.cos(a), -.383 + .10 * abs(math.cos(a)) ** 2 * .12, .035 + .062 * math.sin(a)), .0115, m=d, parent=h, seg=10)
    return h


def straw_hat(ch, col='#FFD98A', band='#FF4D5E'):
    h = K.empty((0, 0, .575), ch.root); h.rotation_euler = (.10, -.10, 0); m = soft(col, .85, bump=.6, bscale=70, name='str'); o = K.cyl((0, 0, 0), .46, .035, m=m, parent=h, verts=64); o.scale = (1, .82, 1)
    o = K.cyl((0, .02, .11), .25, .20, m=m, parent=h, verts=48); o.scale = (1, .85, 1); o = K.sphere((0, .02, .20), .25, m=m, parent=h, seg=36); o.scale = (1, .85, .35); o = K.cyl((0, .02, .055), .258, .065, m=soft(band, .5, coat=.3, name='stb'), parent=h, verts=48); o.scale = (1, .85, 1); return h


def neck_pillow(ch, col='#FF7F9E'):
    m = soft(col, .85, bump=.3, bscale=120, sheen=.6, name='npl')
    for i in range(19):
        a = math.pi * (1.16 - 1.32 * i / 18) ; K.sphere((.33 * math.cos(a), .02 + .27 * math.sin(a), .13), .095, m=m, parent=ch.root, seg=18)
    for sx in (-1, 1):
        K.sphere((sx * .30, -.18, .12), .10, m=m, parent=ch.root, seg=20)


def photo_png():
    import cairo, os
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 600, 760); c = cairo.Context(s); c.set_source_rgb(.55, .85, 1); c.paint(); c.rectangle(0, 560, 600, 200); c.set_source_rgb(.45, .80, .38); c.fill()
    cols = [(1, .42, .42), (1, .79, .24), (.30, .80, .77), (.48, .38, 1), (1, .5, .07), (.23, .52, 1), (.95, .36, .71), (.54, .79, .15), (.65, .42, .94)]
    for i, q in enumerate(cols):
        x = 110 + 190 * (i % 3) + (i // 3 % 2) * 8; y = 190 + 200 * (i // 3); c.new_path(); c.arc(x, y, 88, 0, 7); c.set_source_rgb(*q); c.fill()
        for k in (-1, 1):
            c.arc(x + k * 28, y - 18, 22, 0, 7); c.set_source_rgb(1, 1, 1); c.fill(); c.arc(x + k * 28 + 5, y - 16, 11, 0, 7); c.set_source_rgb(.08, .05, .1); c.fill()
        c.arc(x, y + 22, 30, .2, 2.94); c.set_source_rgb(.3, .05, .1); c.set_line_width(12); c.stroke()
    os.makedirs(P.TEX2, exist_ok=True); p = P.TEX2 + '/grandkids.png'; s.write_to_png(p); return p


def phone():
    e = K.empty((0, 0, 0)); puff((0, 0, 0), (.33, .045, .42), soft('#1B1F3B', .25, coat=.8, name='phn'), e, crease=.5, lv=2); K.plane((0, -.0245, 0), .285, .36, K.imgmat(photo_png(), em=.5), rot=(math.pi / 2, 0, 0), parent=e); return e
