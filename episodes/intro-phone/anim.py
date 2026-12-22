"""Introvert Pip #1: an unknown number calls. PANIC meter. 10 s."""
import math, os, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import cairo, bpy
import pip_kit as K, pip2 as P
OUT = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); DUR = 10.0
P.setup()
P.cosy_room()
pip = P.Pip2()
K.box((0, -1.05, 0.36), (1.5, 0.62, 0.06), m=P.wood('#6B3E22', '#A8693C', 2.5, 'table'), bevel=0.02)


def screen(name, title, sub, buttons):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 940); c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, 940); g.add_color_stop_rgb(0, .12, .35, .95); g.add_color_stop_rgb(1, .05, .1, .35); c.set_source(g); c.paint()
    c.arc(270, 270, 120, 0, 7); c.set_source_rgb(.85, .9, 1); c.fill(); c.arc(270, 235, 48, 0, 7); c.set_source_rgb(.35, .45, .7); c.fill()
    c.save(); c.arc(270, 270, 120, 0, 7); c.clip(); c.arc(270, 390, 95, 0, 7); c.fill(); c.restore()
    c.select_font_face('Poppins', 0, 1); c.set_source_rgb(1, 1, 1)
    for t, y, z in ((title, 480, 82), (sub, 555, 50)):
        c.set_font_size(z); e = c.text_extents(t); c.move_to(270 - e.width / 2 - e.x_bearing, y); c.show_text(t)
    if buttons:
        for x, col, a in ((140, (1, .23, .19), (3.6, 5.8, 800, 45)), (400, (.2, .85, .35), (1.0, 3.9, 760, 34))):
            c.new_path(); c.arc(x, 760, 82, 0, 7); c.set_source_rgb(*col); c.fill()
            c.new_path(); c.set_source_rgb(1, 1, 1); c.set_line_width(24); c.set_line_cap(1); c.arc(x, a[2], a[3], a[0], a[1]); c.stroke()
    p = f'/home/claude/pip_tex2/{name}.png'; s.write_to_png(p); return p


ph = K.empty((0, -1.02, 0.6)); ph.scale = (.86, .86, .86)
P.puff((0, 0, 0.03), (0.36, 0.60, 0.05), P.soft('#111827', 0.25, coat=1, name='phone'), ph, crease=0.3)
SC = {k: K.plane((0, 0, 0.0575), 0.32, 0.555, K.imgmat(screen(k, *a), em=1.5), rot=(0, 0, 0), parent=ph)
      for k, a in (('call', ('Unknown', 'calling...', True)), ('miss', ('Unknown', 'missed call', False)))}
dock = P.puff((0, -0.95, 0.43), (0.22, 0.20, 0.09), P.soft('#F3EADB', 0.5, name='dock'), crease=0.4)
K.cyl((0.42, -1.0, 0.47), 0.085, 0.17, m=P.soft('#FF5D5D', 0.25, coat=1, name='mug'), verts=40)
K.cyl((0.42, -1.0, 0.553), 0.072, 0.008, m=P.soft('#3A1D0E', 0.2, name='cof'), verts=40)
pl = K.point((0, -0.72, 0.72), 5, (0.35, 0.6, 1.0))
cush = P.puff((0, 0, 0), (0.60, 0.16, 0.26), P.soft('#FFD23F', 0.9, bump=0.3, bscale=170, sheen=.6, name='cush'))
HIDE = dict(lx=-1.0, lz=0.25, Rx=-1.0, Rz=-0.25)
A = P.Act(pip, [
    (0.0, .01, dict(z=.53, y=-.05, gz=-.45, pupil=.72, wide=1.04, br=.1, ba=.30, **HIDE), 'wobble'),
    (0.75, .14, dict(gx=-.95, gz=-.1, rz=-.10), None),                 # is anyone else going to get that?
    (1.35, .14, dict(gx=.95, rz=.10), None),
    (1.95, .14, dict(gx=0, gz=-.55, rz=0), None),
    (2.3, .75, dict(z=.40, gz=.0, br=.6, wide=1.08, pupil=.6), None),          # sinks behind the cushion
    (3.55, .12, dict(pupil=1.05, gz=.05, br=.5, ba=.1), 'flat'),      # ...it stopped?
    (4.05, .30, dict(z=.57, sq=-.35, lid=0, br=.2, wide=1.0, lx=0, lz=0, ly=.3, Rx=0, Rz=0, Ry=-.3), 'smile'),
    (4.45, .30, dict(z=.53, sq=.25, lid=.55, gx=.7, gz=0, ba=-.2, br=0, ry=.05), 'grin'),   # smug exhale
    (5.60, .16, dict(z=.70, sq=-.8, lid=0, gx=0, gz=-.15, pupil=.42, wide=1.15, br=.9, ba=.25, ly=2.5, Ry=-2.5, ry=0), 'scream'),
    (6.55, .16, dict(z=.53, sq=.1, pupil=.7, ba=-.35, br=0, wide=1.0, gz=-.4, ly=0, Ry=0, lx=-1.5, Rx=-1.5), 'wobble'),
    (6.75, .18, dict(rx=.30, y=-.16, z=.56), None),                    # slams the cushion on it
    (7.25, .30, dict(rx=0, y=-.05, z=.53, lx=-.3, Rx=-.3, ly=.25, Ry=-.25, lid=.5, gx=-.6, gz=0, ba=-.2, pupil=1.05, sq=.2), 'grin'),
    (8.30, .10, dict(lid=0, pupil=1.0, gx=0, gz=0, ba=0, br=.3, sq=0), 'flat'),    # knock knock
    (8.65, .22, dict(gx=.98, gz=.1, rz=.28, pupil=.5, wide=1.12, br=.8, ba=.3, sq=-.3), 'wobble'),
    (9.25, .14, dict(gx=0, gz=.05, rz=0, pupil=.42, wide=1.16, br=.9), 'o'),       # looks at us
], blinks=(0.45, 3.85, 5.1, 7.9, 8.45), dur=DUR, shiver=((0, 3.4, .006), (5.6, 6.5, .014), (8.75, 10, .007)))


def buzzing(t):
    return t < 3.4 or 5.5 <= t < 6.95


def update(t):
    A.pose(t); p = A.at(t)
    # cushion: shield -> tossed aside -> on the phone
    if t < 4.05:
        cush.location = (p['x'], -.40, .585 + .1 * (p['z'] - .53)); cush.rotation_euler = (.12, 0, 0)
    elif t < 6.55:
        u = K.ease((t - 4.05) / .35); cush.location = K.lerp((0, -.40, .585), (.62, -.30, .60), u)
        cush.rotation_euler = K.lerp((.12, 0, 0), (.3, .5, .4), u)
    elif t < 6.95:
        u = K.ease((t - 6.55) / .38); q = K.lerp((.62, -.30, .60), (0, -1.0, .515), u)
        cush.location = (q[0], q[1], q[2] + .5 * math.sin(math.pi * u)); cush.rotation_euler = K.lerp((.3, .5, .4), (1.57, 0, 0), u)
    else:
        w = math.exp(-(t - 6.95) * 7) * math.cos((t - 6.95) * 28)
        cush.location = (0, -1.0, .515 - .03 * w); cush.rotation_euler = (1.57 + .10 * w, 0, 0)
    b = buzzing(t); K.show(SC['call'], b); K.show(SC['miss'], not b and t < 6.95); K.show(dock, t < 6.95)
    hit = K.ease((t - 6.9) / .1) if t > 6.9 else 0
    j = 1.0 if b else 0.0
    ph.location = (.008 * j * math.sin(t * 100), -1.04 + .06 * hit, .555 - .135 * hit)
    ph.rotation_euler = (.95 - .95 * hit, .05 * j * math.sin(t * 90), .05 * j * math.sin(t * 77))
    pl.data.energy = (5 + 2 * math.sin(t * 20)) if b and t < 6.8 else (2.5 if t < 6.8 else 0)


W = ((0, -2.95, 1.45), (0, -.25, .92), 32, 1.6); C = ((0, -2.55, 1.46), (0, -.2, 1.19), 34, 1.6)
SH = [dict(t0=0.0, cam=W, box=(.12, .90, 0.0, .68)), dict(t0=5.56, cam=C, box=(0, 1, .0, .82)), dict(t0=6.52, cam=W, box=(.12, .98, 0.0, .72)),
      dict(t0=9.24, cam=C, box=(.02, 1, .10, .64))]
P.run_shots(update, SH, DUR, OUT)
