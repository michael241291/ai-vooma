"""Introvert Pip #3: spotting someone you know at the store. SMALL TALK RISK meter. 10 s."""
import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import cairo
import pip_kit as K, pip2 as P
OUT = sys.argv[1]; DUR = 10.0
P.setup(world='#8FB4D9'); P.market()
pip = P.Pip2(); dave = P.Pip2(col='#25B7D3', dark='#12869E', leaf=False, iris='#4A2C1A'); P.cap(dave)


def cereal():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 600, 800); c = cairo.Context(s); c.set_source_rgb(1, .80, .12); c.paint()
    c.move_to(0, 0); c.line_to(600, 0); c.line_to(600, 250); c.curve_to(400, 330, 200, 330, 0, 250); c.close_path(); c.set_source_rgb(.85, .12, .22); c.fill()
    c.select_font_face('Poppins', 0, 1); c.set_source_rgb(1, 1, 1)
    for t, y, z in (('LOOPY', 130, 130), ('OATS', 240, 116)):
        c.set_font_size(z); e = c.text_extents(t); c.move_to(300 - e.width / 2 - e.x_bearing, y); c.show_text(t)
    c.new_path(); c.save(); c.translate(300, 560); c.scale(1, .55); c.arc(0, 0, 220, 0, math.pi); c.restore(); c.close_path(); c.set_source_rgb(.16, .42, .90); c.fill()
    for i in range(15):
        c.new_path(); c.arc(110 + (i % 8) * 54, 535 - (i // 8) * 44 + (i % 2) * 12, 24, 0, 7); c.set_line_width(20); c.set_source_rgb(*((.93, .55, .15), (.85, .25, .3), (.4, .7, .25))[i % 3]); c.stroke()
    p = '/home/claude/pip_tex2/cereal.png'; s.write_to_png(p); return p


bx = K.empty((0, 0, 0)); K.box((0, 0.045, 0), (0.38, 0.09, 0.44), m=P.soft('#D91F38', 0.4, coat=0.3, name='cbx'), parent=bx, bevel=0.012)
K.plane((0, -0.0025, 0), 0.368, 0.428, K.imgmat(cereal()), rot=(math.pi / 2, 0, 0), parent=bx)
loops = P.Burst((0, -.45, .95), n=34, cols=('#EE8C26', '#D9404D', '#66B340'), ring=True, seed=3, up=2.6, out=.9, floor=.03, size=.05)
HOLD = dict(lx=-1.25, lz=.35, Rx=-1.25, Rz=-.35)
A = P.Act(pip, [
    (0.0, .01, dict(x=.26, z=.02, gx=-.95, gz=.25, pupil=.5, wide=1.10, br=.7, ba=.28, **HOLD), 'wobble'),
    (1.0, .16, dict(gx=0, gz=.1, pupil=.6, sq=.25, z=.0), None),
    (1.7, .12, dict(gx=-.8, gz=.3), None), (2.6, .5, dict(gx=0, gz=.7), None), (3.45, .12, dict(pupil=.38, wide=1.15, br=1, sq=.6), 'flat'),
    (4.9, .5, dict(gx=.95, gz=.3, pupil=.6), None),
    (6.1, .25, dict(sq=-.2, gx=.9, gz=.05, wide=1.05, pupil=.85, br=.3, ba=.1), 'flat'), (6.6, .14, dict(gx=-.95), None),
    (7.0, .25, dict(sq=.15, lid=.5, gx=.5, gz=0, ba=-.2, br=0, wide=1), 'grin'),
    (7.95, .12, dict(x=.10, z=.26, sq=-.7, lid=0, gx=.5, gz=.1, pupil=.4, wide=1.16, br=1, ba=.28, lx=0, ly=2.4, lz=0, Rx=0, Ry=-2.4, Rz=0), 'scream'),
    (8.40, .22, dict(z=.02, sq=.35), None), (8.7, .2, dict(sq=0, ly=.3, Ry=-.3, gx=0, gz=0, pupil=.5), 'wobble'), (9.3, .12, dict(gx=.8, gz=.15), None),
], blinks=(.5, 6.45, 9.1), dur=DUR, shiver=((3.45, 4.9, .008), (8.7, 10, .005)))
D = P.Act(dave, [
    (0.0, .01, dict(x=-.60, y=1.02, z=.02, rz=-2.55, lx=-.6), 'smile'), (.55, .3, dict(rz=1.0, gx=.4), None),
    (1.25, 2.0, dict(x=-.36), None), (3.35, .25, dict(rz=0, gx=.7, gz=-.5, br=.4, pupil=.8, ry=.16), 'flat'), (4.0, .3, dict(ry=.05, x=-.30), None),
    (4.65, .22, dict(rz=1.15, ry=0, gz=0, br=0), 'smile'), (4.85, 1.1, dict(x=2.3), None),
    (7.0, .01, dict(x=1.6, y=.04, z=.02, rz=-.5, gx=-.7, gz=-.15, br=.6, pupil=1.1, lx=-1.2, Rx=0, Ry=-2.3, Rz=0), 'grin'), (7.82, .20, dict(x=.76, ry=-.10), None),
    (8.8, .25, dict(ry=-.02, sq=-.15), None), (9.2, .25, dict(ry=-.14, sq=.1, x=.73), None)], blinks=(1.0, 3.8, 9.5), dur=DUR)


def update(t):
    A.pose(t); D.pose(t); p = A.at(t)
    walk = (1.25 < t < 3.25) or (4.75 < t < 6.0)
    if walk:
        dave.root.location.z += abs(math.sin(t * 9)) * .05; dave.root.rotation_euler.y += .07 * math.sin(t * 9)
    dave.root.scale = tuple(v * 1.22 for v in dave.root.scale)
    if 6.05 < t < 7.75:
        K.show(dave.root, False)
    hide = K.ease((t - 3.45) / .12) * (1 - K.ease((t - 6.05) / .3)); down = K.ease((t - 7.0) / .3); j = .004 * math.sin(t * 90) * hide
    bx.location = (p['x'] + j - .34 * down, -.42, .245 + .035 * K.ease((t - 1.0) / .2) + .15 * hide - .055 * down); bx.rotation_euler = (-.08, .10 * down, .03 * math.sin(t * 3))
    if t > 7.95:
        u = t - 7.95; bx.location = (-.08 - .75 * u, -.42 - .3 * u, max(.05, .30 + 2.6 * u - 5.5 * u * u / 2)); bx.rotation_euler = (-2.6 * min(u, .95) * .6, -2.2 * min(u, .95), 1.5 * min(u, .95))
    loops.pose(t - 7.98)


W = ((0, -3.15, 1.02), (0, 0, .78), 31, 2.2)
C = ((.36, -2.95, 1.0), (.38, 0, .78), 31, 2.0)
SH = [dict(t0=0.0, cam=W, box=(0, 1, .16, .72)), dict(t0=6.04, cam=C, box=(0, 1, .06, .84))]
P.run_shots(update, SH, DUR, OUT)
