"""Sets and props for Social Battery episodes: garden wedding + cake table (battery-wedding), supermarket lane + self-checkout (battery-checkout). Same conventions as pip2.py."""
import math, os, random
import bpy, cairo
from mathutils import Vector
import pip_kit as K, pip2 as P, pip4_sets as Q
soft = P.soft; puff = P.puff


def grad(name, stops, em=.8):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 64, 512); c = cairo.Context(s); g = cairo.LinearGradient(0, 0, 0, 512)
    for p, q in stops:
        g.add_color_stop_rgb(p, *q)
    c.set_source(g); c.paint(); os.makedirs(P.TEX2, exist_ok=True); p = f'{P.TEX2}/gr_{name}.png'; s.write_to_png(p); return K.imgmat(p, em=em)


# ---------------- garden wedding ----------------
def rose(loc, r, col, parent=None):
    """Simple layered rose facing -Y."""
    e = K.empty(loc, parent); a = soft(col, .6, sss=.15, name='rs' + col)
    for i in range(5):
        q = i / 5 * 6.283; K.sphere((r * .52 * math.cos(q), 0, r * .52 * math.sin(q)), r * .60, m=a, parent=e, seg=14).scale = (1, .62, 1)
    K.sphere((0, -r * .34, 0), r * .52, m=a, parent=e, seg=14); Q.torus((0, -r * .70, 0), r * .24, r * .09, soft('#FFFFFF', .6, name='rsw'), rot=(math.pi / 2, 0, 0), parent=e); return e


def dusk(x0, seed=3):
    """Twilight garden: sky, hedges, fairy lights, lawn."""
    r = random.Random(seed); K.plane((x0, 5.2, 2.2), 11, 7.5, grad('dusk', ((0, (.16, .16, .48)), (.45, (.42, .30, .72)), (.72, (.96, .52, .62)), (1, (1, .76, .50))), .85))
    K.box((x0, 0, -.05), (9, 11, .1), m=soft('#3FA65A', .95, bump=.8, bscale=90, sheen=.4, name='lawn'))
    for i in range(-4, 5):
        puff((x0 + i * .72, 3.0 + .2 * (i % 2), .42), (.95, .7, .95 + .18 * (i % 3)), soft('#237A4B' if i % 2 else '#2C8C57', .95, bump=.9, bscale=30, name='hdg%d' % (i % 2)))
    w = K.mat('#FFE3A0', .4, emit=7, name='slW')
    for k, (y, z, n) in enumerate(((1.9, 2.52, 19), (2.3, 2.16, 19), (2.6, 1.86, 19))):
        for i in range(n):
            u = (i % 9) / 9; K.sphere((x0 - 1.8 + i * .2, y, z - .20 * math.sin(u * math.pi)), .030, m=w, seg=10)
    P.area((x0 + 1.6, -2.4, 2.4), (x0, 0, .7), 88, (1.0, .86, .70), 1.2); P.area((x0 - 1.9, -1.9, 1.7), (x0, 0, .7), 42, (.72, .70, 1.0), 1.6); P.area((x0, .9, 2.8), (x0, 0, .7), 60, (1.0, .82, .86), .9); P.area((x0, .6, 2.9), (x0, 2.8, .7), 60, (1.0, .84, .62), 1.6)


def arch(x0=0.0, y=1.25, seed=6):
    r = random.Random(seed); wh = soft('#FFFFFF', .5, coat=.3, name='awh'); gr = soft('#5FBF5A', .8, name='alf'); cols = ('#FF7FA8', '#FFF1E3', '#FFC2D4', '#FF5A7F'); R = .98; n = 27
    for s in (-1, 1):
        K.cyl((x0 + s * R, y, .55), .045, 1.1, m=wh)
    for i in range(n + 1):
        u = i / n * (math.pi * R + 2.0); h = 1.0
        x, z = (-R, u) if u < h else ((R, 2 * h + math.pi * R - u) if u > h + math.pi * R else (-R * math.cos((u - h) / R), h + R * math.sin((u - h) / R)))
        for _ in range(2):
            o = K.sphere((x0 + x + r.uniform(-.10, .10), y + .02, z + r.uniform(-.08, .08)), .095, m=gr, seg=12); o.scale = (1.2, .5, .55); o.rotation_euler = (0, r.uniform(-1.5, 1.5), 0)
        rose((x0 + x + r.uniform(-.05, .05), y - .10, z), r.uniform(.085, .125), cols[i % 4])


def dance_floor(x0=0.0):
    for i in range(-4, 5):
        for j in range(-5, 4):
            K.box((x0 + i * .42, j * .42 + .2, .0), (.415, .415, .03), m=soft('#FFF6EE' if (i + j) % 2 else '#F2B8C9', .22, coat=.6, name='dfl%d' % ((i + j) % 2)), bevel=.004)


def fascinator(ch, col='#FF4FA3', col2='#FFE066'):
    h = K.empty((-.06, -.04, .615), ch.root); h.rotation_euler = (-.16, -.16, 0); m = soft(col, .6, sheen=.5, name='fsc'); o = K.cyl((0, 0, 0), .30, .035, m=m, parent=h, verts=56); o.scale = (1.15, .82, 1); rose((.10, -.16, .07), .085, col2, h)
    for a, l in ((-.55, .30), (-.25, .38), (.05, .33)):
        f = K.sphere((-.10 + .30 * math.sin(a), .02, .05 + l * .55), .09, m=m, parent=h, seg=20); f.scale = (.42, .22, l / .15); f.rotation_euler = (0, a, 0)
    return h


def pearls(ch):
    m = soft('#FFF9F0', .15, coat=1, name='prl')
    for i in range(15):
        a = math.pi * (1.08 + .84 * i / 14); K.sphere((.335 * math.cos(a), .0 + .290 * math.sin(a), .115 - .035 * math.sin((i / 14) * math.pi)), .030, m=m, parent=ch.root, seg=14)


def top_hat(ch, col='#23264A', band='#FF5A8A'):
    h = K.empty((.02, .02, .60), ch.root); h.rotation_euler = (-.05, .12, 0); m = soft(col, .45, coat=.3, sheen=.3, name='tph'); K.cyl((0, 0, 0), .31, .03, m=m, parent=h, verts=56).scale = (1, .86, 1)
    K.cone((0, 0, .14), .195, .225, .28, m=m, parent=h, verts=48).scale = (1, .9, 1); K.cyl((0, 0, .045), .204, .06, m=soft(band, .5, name='tpb'), parent=h, verts=48).scale = (1, .9, 1); return h


def veil(ch):
    """Bride: soft veil behind the head + flower crown."""
    m = soft('#FFFFFF', .9, bump=.3, bscale=50, sheen=.7, name='vel'); puff((0, .20, .36), (.86, .26, .80), m, ch.root, lv=3); puff((0, .10, .60), (.56, .36, .16), m, ch.root, lv=3)
    for i, x in enumerate((-.20, -.10, 0, .10, .20)):
        rose((x, -.17 + abs(x) * .35, .625 - abs(x) * .16), .062, ('#FF7FA8', '#FFF1E3')[i % 2], ch.root)


def bouquet(s=1.0):
    """Origin at the centre of the flower ball; handle hangs down."""
    e = K.empty((0, 0, 0)); e.scale = (s, s, s); K.sphere((0, 0, 0), .13, m=soft('#5FBF5A', .8, name='alf'), parent=e, seg=20); cols = ('#FF5A7F', '#FFF1E3', '#FFC2D4', '#FFD23F'); n = 17
    for i in range(n):
        z = 1 - 1.45 * (i + .5) / n; a = i * 2.4; q = math.sqrt(max(0, 1 - z * z)); d = Vector((q * math.cos(a), q * math.sin(a), z)); o = rose(d * .135, .070, cols[i % 4], e); o.rotation_euler = d.to_track_quat('-Y', 'Z').to_euler()
    K.cone((0, 0, -.20), .028, .060, .20, m=soft('#FFFFFF', .5, coat=.3, name='bqh'), parent=e, verts=24)
    for sx in (-1, 1):
        o = K.sphere((sx * .065, -.05, -.17), .05, m=soft('#8ED6FF', .4, coat=.4, name='bqr'), parent=e, seg=16); o.scale = (1.1, .4, .6); o.rotation_euler = (0, -sx * .5, 0)
    return e


def cake_table(x0):
    """White table, top z=.30, in front of the camera side; giant cake at x0-.50."""
    wh = soft('#FFFFFF', .8, bump=.1, bscale=150, name='tcl'); K.box((x0, .0, .14), (3.4, 1.3, .32), m=wh, bevel=.03)
    for i in range(-8, 9):
        K.sphere((x0 + i * .21, -.66, .245), .108, m=soft('#FFD7E2', .8, name='tcs'), seg=24).scale = (1, .14, .7)
    for i in range(-4, 5):
        rose((x0 + i * .42 + .0, -.70, .15), .055, ('#FF7FA8', '#FF5A7F')[i % 2])
    e = K.empty((x0 - .60, .10, .30)); ic = soft('#FFF8F0', .45, coat=.3, sss=.1, name='wic'); pk = soft('#FF9EBB', .45, coat=.3, name='wpk'); K.cyl((0, 0, .015), .40, .03, m=soft('#F4B41A', .2, coat=1, name='wst'), parent=e, verts=64); z = .03
    for k, (r, h) in enumerate(((.345, .25), (.255, .23), (.165, .21))):
        K.cyl((0, 0, z + h / 2), r, h, m=ic if k != 1 else pk, parent=e, verts=64); n = int(r * 62)
        for i in range(n):
            a = i / n * 6.283; K.sphere((r * math.cos(a), r * math.sin(a), z + .025), .030, m=pk if k != 1 else ic, parent=e, seg=14)
        for i in range(8):                                        # swags
            a = -math.pi * (i + .5) / 8; K.sphere((r * 1.0 * math.cos(a), r * 1.0 * math.sin(a), z + h * .72), .022, m=soft('#F4B41A', .2, coat=1, name='wst'), parent=e, seg=12)
        z += h
    for i, (q, s) in enumerate(((-.07, '#3A86FF'), (.07, '#FFFFFF'))):
        puff((q, 0, z + .065), (.11, .10, .13), soft(('#FFD23F', '#FF7FB6')[i], .4, coat=.4, name='wtp%d' % i), e, lv=2)
        for sx in (-1, 1):
            K.sphere((q + sx * .022, -.052, z + .085), .012, m=soft('#1B1F3B', .2, name='wte'), parent=e, seg=10)
    K.cyl((-.07, 0, z + .155), .038, .06, m=soft('#23264A', .5, name='tph'), parent=e); rose((.07, -.02, z + .14), .028, '#FFF1E3', e)
    rose((.27, -.22, .29), .07, '#FF5A7F', e); rose((.20, -.27, .27), .055, '#FFF1E3', e); rose((-.16, -.24, .53), .06, '#FF5A7F', e); return e


def cake_bite():
    """Plate + slice; slice is returned separately so it can shrink."""
    e = K.empty((0, 0, 0)); K.cyl((0, 0, .010), .17, .02, m=soft('#8ED6FF', .2, coat=.8, name='plb'), parent=e, verts=48); w = K.empty((0, 0, .02), e); w.rotation_euler = (0, 0, .5)
    for z, h, c in ((.035, .07, '#FFE2A8'), (.08, .02, '#FF5A7A'), (.125, .07, '#FFE2A8'), (.175, .035, '#FFF8F0')):
        o = K.cyl((0, 0, z), .135, h, m=soft(c, .5, coat=.2, name='sl_' + c), parent=w, verts=3); o.scale = (.9, 1.15, 1)
    return e, w


def fork():
    e = K.empty((0, 0, 0)); m = soft('#E8EDF5', .15, coat=1, name='frk'); K.cyl((0, 0, .02), .011, .24, m=m, parent=e, verts=12); K.box((0, 0, .15), (.062, .012, .04), m=m, parent=e, bevel=.004)
    for x in (-.024, 0, .024):
        K.box((x, 0, .20), (.012, .012, .08), m=m, parent=e, bevel=.003)
    b = K.sphere((0, -.005, .215), .042, m=soft('#FFE2A8', .6, name='frb'), parent=e, seg=16); return e, b


# ---------------- supermarket ----------------
def grocery(i, parent=None, loc=(0, 0, 0)):
    """0 frozen pizza box, 1 ice cream tub, 2 milk, 3 cat food can, 4 chips bag, 5 banana bunch. Origin at the bottom."""
    e = K.empty(loc, parent); wh = soft('#FFFFFF', .4, coat=.4, name='gwh')
    if i == 0:
        K.box((0, 0, .17), (.34, .07, .34), m=soft('#E5243B', .4, coat=.4, name='gr0'), parent=e, bevel=.012); K.cyl((0, -.038, .15), .125, .012, m=soft('#FFC83D', .4, coat=.3, name='chz'), parent=e, rot=(math.pi / 2, 0, 0), verts=40)
        for x, z in ((-.05, .18), (.05, .19), (0, .10), (.06, .11), (-.06, .11)):
            K.cyl((x, -.046, z), .024, .010, m=soft('#C2331F', .45, name='pep'), parent=e, rot=(math.pi / 2, 0, 0), verts=18)
        K.box((0, -.037, .305), (.28, .010, .05), m=wh, parent=e)
    elif i == 1:
        K.cone((0, 0, .10), .105, .125, .20, m=soft('#FF9EC4', .4, coat=.5, name='gr1'), parent=e, verts=40); K.cyl((0, 0, .215), .135, .045, m=soft('#7B3FF2', .35, coat=.5, name='gr1l'), parent=e, verts=40)
        for x, z in ((-.04, .10), (.04, .10)):
            K.sphere((x, -.108, z), .030, m=wh, parent=e, seg=14)
        K.cone((0, -.112, .055), .002, .045, .07, m=soft('#D9924A', .6, name='cne'), parent=e, verts=16).scale = (1, .4, 1)
    elif i == 2:
        K.box((0, 0, .13), (.15, .15, .26), m=wh, parent=e, bevel=.01); K.box((0, 0, .09), (.155, .155, .10), m=soft('#3A86FF', .4, coat=.4, name='gr2'), parent=e, bevel=.01); o = K.box((0, 0, .30), (.15, .05, .09), m=wh, parent=e, bevel=.01); K.cyl((.0, -.07, .29), .025, .03, m=soft('#FF4D5E', .4, name='gr2c'), parent=e, rot=(math.pi / 2, 0, 0))
    elif i == 3:
        K.cyl((0, 0, .055), .09, .11, m=soft('#FFB400', .35, coat=.5, name='gr3'), parent=e, verts=36); K.cyl((0, 0, .113), .085, .010, m=soft('#DCE3EE', .15, coat=1, name='gr3t'), parent=e, verts=36)
        K.sphere((0, -.088, .050), .026, m=wh, parent=e, seg=12).scale = (1, .4, .8)
        for x in (-.030, -.010, .010, .030):
            K.sphere((x, -.088, .083 - abs(x) * .3), .010, m=wh, parent=e, seg=8)
    elif i == 4:
        puff((0, 0, .16), (.24, .11, .32), soft('#22C55E', .3, coat=.6, name='gr4'), e, lv=3); K.sphere((0, -.055, .16), .07, m=soft('#FFE066', .5, name='gr4c'), parent=e, seg=18).scale = (1, .25, .8)
    else:
        for k in (-1, 0, 1):
            for j in range(6):
                a = -1.1 + j * .40; K.sphere((k * .045 + .0, -.02 * abs(k), .12), .001, m=wh, parent=e, seg=6); K.sphere((.14 * math.sin(a), k * .045, .16 - .14 * math.cos(a)), .036 - .004 * abs(j - 2.5) * .6, m=soft('#FFD23F', .5, name='ban'), parent=e, seg=12)
    return e


def lane():
    """Checkout lane in front of the market shelves. Belt top z=.30 at y=-.62; register on the left."""
    P.market(); gr = soft('#FF5A5F', .4, coat=.5, name='lnr'); wh = soft('#FFFFFF', .35, coat=.5, name='lnw'); dk = soft('#2B2F45', .55, coat=.2, name='lnd')
    K.box((0, -.62, .10), (3.2, .60, .30), m=wh, bevel=.02); K.box((0, -.925, .17), (3.2, .03, .07), m=gr, bevel=.008); K.box((0, -.925, .06), (3.2, .03, .05), m=soft('#FFC93C', .4, coat=.4, name='lny'), bevel=.008); K.box((0, -.62, .262), (3.2, .44, .06), m=dk, bevel=.008)
    st = []
    for i in range(14):
        st.append((K.box((0, -.62, .2935), (.020, .43, .004), m=soft('#454B6B', .6, name='lns')), i / 14))
    K.box((0, .18, .135), (3.2, .98, .30), m=wh, bevel=.02)
    return st


def run_belt(st, ph, w=2.8):
    for o, k in st:
        o.location.x = w / 2 - ((k + ph) % 1) * w


def visor(ch, col='#FF5A5F'):
    """Cashier visor + name tag."""
    h = K.empty((0, 0, .565), ch.root); m = soft(col, .5, coat=.4, name='vis'); o = K.cyl((0, .0, .0), .285, .075, m=m, parent=h, verts=56); o.scale = (1, .88, 1); puff((0, -.28, -.005), (.44, .24, .045), m, h, rot=(.16, 0, 0), lv=3)
    puff((.14, -.272, .105), (.13, .025, .065), soft('#FFFFFF', .4, name='tagw'), ch.root, lv=2, crease=.4); K.sphere((.105, -.290, .107), .016, m=m, parent=ch.root, seg=12)


def screen_png(kind):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 640, 640); c = cairo.Context(s); ok = kind == 'ok'
    c.set_source_rgb(*((.10, .72, .50) if ok else (.93, .12, .16))); c.paint(); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(1, 1, 1)
    if ok:
        for x in (220, 420):
            c.save(); c.translate(x, 250); c.scale(1, 1.35); c.arc(0, 0, 42, 0, 7); c.restore(); c.fill()
        c.set_line_width(36); c.arc(320, 330, 140, .45, math.pi - .45); c.stroke()
    else:
        c.select_font_face('Poppins', 0, 1); c.set_line_width(44); c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(320, 90); c.line_to(560, 520); c.line_to(80, 520); c.close_path(); c.stroke(); c.set_line_width(52); c.move_to(320, 250); c.line_to(320, 370); c.stroke(); c.arc(320, 450, 30, 0, 7); c.fill()
    os.makedirs(P.TEX2, exist_ok=True); p = f'{P.TEX2}/kiosk_{kind}.png'; s.write_to_png(p); return p


class SelfCheckout:
    """Quiet self-checkout corner at x0. Counter top z=.30; kiosk left, Pip stands at z=0.30 behind the counter around x0+.22. alarm(k): 0 green, 0..1 red siren."""

    def __init__(self, x0):
        self.x0 = x0; wh = soft('#FFFFFF', .35, coat=.5, name='lnw'); dk = soft('#2B2F45', .45, coat=.4, name='lnd2'); me = soft('#DCE3EE', .2, coat=1, name='lnp')
        for i in range(-5, 6):
            for j in range(-5, 7):
                K.box((x0 + i * .5, j * .5, -.05), (.5, .5, .1), m=soft('#EAF4FF' if (i + j) % 2 else '#B9DCF5', .2, coat=.6, name='sct%d' % ((i + j) % 2)))
        K.box((x0, 3.2, 2), (8, .1, 6), m=soft('#3C7FE0', .8, bump=.05, bscale=200, name='scw')); K.box((x0, 3.1, 1.02), (8, .06, .18), m=soft('#FFC93C', .5, name='scb')); K.box((x0, 3.1, .84), (8, .06, .07), m=wh)
        for k, x in enumerate((-1.25, -.1, 1.15)):                    # other kiosks, out of focus
            K.box((x0 + x, 2.2, .45), (.62, .5, .9), m=wh, bevel=.03); puff((x0 + x, 2.1, 1.16), (.50, .12, .44), dk, crease=.5); K.plane((x0 + x, 2.03, 1.16), .42, .36, K.mat('#2FD08A', .4, emit=1.2, name='skynO')); K.cyl((x0 + x + .2, 2.2, 1.55), .02, .5, m=me); K.sphere((x0 + x + .2, 2.2, 1.84), .075, m=K.mat('#5CFF9A', .4, emit=1.5, name='slO'), seg=16)
        K.box((x0, -.10, .12), (3.2, 1.3, .34), m=wh, bevel=.02); K.box((x0, -.76, .20), (3.2, .03, .08), m=soft('#3C7FE0', .4, coat=.5, name='scf'), bevel=.008); K.box((x0 - .0, -.50, .293), (1.05, .36, .012), m=me, bevel=.004)
        K.box((x0 - .02, -.50, .301), (.40, .24, .006), m=soft('#1A1E33', .1, coat=1, name='scg')); K.box((x0 - .02, -.50, .306), (.34, .012, .003), m=K.mat('#FF2A3A', .4, emit=6, name='slR'))
        e = K.empty((x0 - .52, .02, .28)); e.rotation_euler = (0, 0, .30); self.k = e; puff((0, .06, .24), (.46, .34, .50), soft('#E9EEF7', .35, coat=.5, name='sck'), e, crease=.5); puff((0, -.02, .74), (.60, .14, .56), dk, e, crease=.55); K.box((0, -.115, .16), (.24, .03, .035), m=dk, parent=e); self.paper = K.box((0, -.13, .11), (.17, .008, .10), m=wh, parent=e)
        self.ok = K.plane((0, -.098, .74), .47, .44, K.imgmat(screen_png('ok'), em=.5), parent=e); self.bad = K.plane((0, -.099, .74), .47, .44, K.imgmat(screen_png('bad'), em=.9), parent=e)
        K.cyl((.18, .05, 1.12), .018, .30, m=me, parent=e); self.g = K.sphere((.18, .05, 1.31), .078, m=K.mat('#5CFF9A', .4, emit=1.5, name='slG'), parent=e, seg=24); self.r = K.sphere((.18, .05, 1.31), .078, m=K.mat('#FF2A2A', .4, emit=2.0, name='slS'), parent=e, seg=24)
        P.area((x0 + 1.6, -2.4, 2.4), (x0, 0, .7), 84, (1.0, .92, .82), 1.2); P.area((x0 - 1.9, -1.9, 1.7), (x0, 0, .7), 38, (.72, .84, 1.0), 1.6); P.area((x0, .9, 2.8), (x0, 0, .7), 52, (.92, .97, 1.0), .9); P.area((x0, .8, 2.9), (x0, 3, 1.1), 60, (.95, .97, 1.0), 1.6)
        self.main = [o for o in bpy.data.objects if o.type == 'LIGHT'][-4:]; self.e0 = [o.data.energy for o in self.main]; self.red = [K.point((x0 - .2, -1.3, 1.9), 0, (1, .10, .08)), K.point((x0 + .3, 1.2, 2.2), 0, (1, .10, .08))]
        for o in self.red:
            o.data.shadow_soft_size = .35

    def alarm(self, k, on):
        """k = flash strength 0..1; on = screen is in error."""
        K.show(self.ok, not on); K.show(self.g, not on); K.show(self.bad, on); K.show(self.r, on)
        for o, q in zip(self.main, self.e0):
            o.data.energy = q * ((.72 - .42 * k) if on else 1)
        for o, q in zip(self.red, (120, 300)):
            o.data.energy = q * k if on else 0
