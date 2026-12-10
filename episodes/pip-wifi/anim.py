"""Pip: When the WiFi drops to one bar (12 s loop)."""
import math
import sys

import cairo

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L, lamp = K.bedroom()
Z = K.DESK_Z


def wifi_png(path, bars, bad=False):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, 640, 400); c = cairo.Context(s)
    c.set_source_rgb(0.1, 0.12, 0.2); c.paint()
    cx, cy = 320, 300
    for k in range(3):
        r = 70 + k * 70
        on = k < bars
        c.set_source_rgb(*((0.3, 0.95, 0.5) if on else (0.3, 0.32, 0.4)))
        c.set_line_width(38); c.arc(cx, cy, r, math.radians(225), math.radians(315)); c.stroke()
    c.arc(cx, cy, 26, 0, 2 * math.pi); c.set_source_rgb(*((0.3, 0.95, 0.5) if bars else (0.3, 0.32, 0.4))); c.fill()
    if bad:
        c.set_source_rgb(1, 0.25, 0.25); c.set_line_width(30)
        c.move_to(420, 80); c.line_to(560, 220); c.move_to(560, 80); c.line_to(420, 220); c.stroke()
    s.write_to_png(path)


scr = {}
for n in (0, 1, 2, 3):
    p = f'{K.TEX}/wifi_{n}.png'; wifi_png(p, n, bad=(n == 0))
lap = K.empty((0.7, 0.55, Z))
K.box((0, 0, 0.015), (0.62, 0.42, 0.03), '#B8C0CC', lap, bevel=0.01)
lid = K.empty((0, 0.2, 0.03), lap)
K.box((0, 0.0, 0.2), (0.62, 0.02, 0.4), '#B8C0CC', lid, bevel=0.01, rot=(0, 0, 0))
for n in (0, 1, 2, 3):
    scr[n] = K.plane((0, -0.012, 0.2), 0.56, 0.35, K.imgmat(f'{K.TEX}/wifi_{n}.png', em=1.6), parent=lid, rot=(math.pi / 2, 0, 0))
lid.rotation_euler = (-0.25, 0, 0)
lap.rotation_euler = (0, 0, 0.35)
router = K.empty((0, 0, 0))
K.box((0, 0, 0.04), (0.3, 0.2, 0.08), '#222831', router, bevel=0.015)
for sx in (-0.1, 0.1):
    K.cyl((sx, 0.06, 0.16), 0.012, 0.2, '#222831', router)
leds = [K.box((-0.09 + k * 0.06, -0.101, 0.05), (0.025, 0.005, 0.015), m=K.mat('#3DFF7A', 0.3, emit=4, name=f'led{k}'), parent=router) for k in range(4)]
books = [K.box((0, 0, 0), (0.42, 0.32, 0.1), c, bevel=0.01) for c in ('#E63946', '#2A9D8F', '#FFB703')]
pip = K.Pip((1.3, 0.55, Z))
cam = K.Cam((2.45, -1.35, 1.6), (1.15, 0.6, 1.08), 28, 5.6)
ROUTER_HOME = (1.75, 0.95, Z)


def update(t):
    L.level(1.0); lamp.data.energy = 25
    face = K.step(t, [(0, 'angry'), (3.0, 'smug'), (3.6, 'happy'), (4.2, 'shock'), (4.8, 'angry'), (5.6, 'happy'),
                      (6.4, 'smug'), (7.0, 'happy'), (8.7, 'shock'), (9.0, 'panic'), (9.6, 'sleepy'), (11.3, 'angry')])
    # where Pip is and where the router is
    loc = (1.3, 0.55, Z); rz = -0.6; arms = (0.25, 0.25); rx = 0.0; ry = 0.0
    rloc = ROUTER_HOME; rrot = (0, 0, 0)
    stack = 0
    if 3.0 <= t < 4.2:                     # lifts the router overhead
        loc = (1.55, 0.75, Z); rz = -0.3; arms = (2.9, 2.9)
        rloc = (1.55, 0.75, Z + 0.62 + K.hop(t, 3.0, 0.4, 0.1))
    elif 4.2 <= t < 4.8:                   # steps back: signal drops
        loc = (1.55, 0.75, Z); rz = -0.3
    elif 4.8 <= t < 6.4:                   # book stack
        stack = 3; loc = (1.55, 0.75, Z + 0.3 + K.hop(t, 4.9, 0.4, 0.2)); arms = (2.9, 2.9); rz = -0.3
        rloc = (1.55, 0.75, Z + 0.92)
    elif 6.4 <= t < 8.7:                   # one leg, router on the head: full bars
        stack = 3; loc = (1.55, 0.75, Z + 0.3); rz = -0.3; arms = (1.6, 2.7)
        ry = 0.12 + 0.04 * math.sin(t * 9); rloc = (1.55 + 0.05, 0.75, Z + 0.86 + 0.03 * math.sin(t * 9))
        rrot = (0, ry, 0)
    elif 8.7 <= t < 9.6:                   # sneeze -> topples
        stack = 3
        u = K.ease((t - 9.0) / 0.4)
        loc = K.lerp((1.55, 0.75, Z + 0.3), (1.25, 0.35, Z), u); rx = -1.45 * u; rz = -0.3; ry = 0.12 * (1 - u)
        rloc = K.lerp((1.6, 0.75, Z + 0.86), (1.95, 0.4, Z), u); rrot = (2.5 * u, 1.0 * u, 0)
    elif 9.6 <= t < 11.3:
        stack = 3; loc = (1.25, 0.35, Z); rx = -1.45; rz = -0.3
        rloc = (1.95, 0.4, Z); rrot = (2.5, 1.0, 0)
    for i, b in enumerate(books):
        on = i < stack and 4.8 + i * 0.1 <= t < 11.3
        K.show(b, on)
        b.location = (1.55 + 0.02 * i, 0.75 - 0.01 * i, Z + 0.05 + 0.1 * i)
        if 9.0 <= t < 11.3:
            u = K.ease((t - 9.0) / 0.4)
            b.location = (1.55 + 0.15 * u * i, 0.75 - 0.2 * u * i, Z + 0.05 + 0.1 * i * (1 - u))
            b.rotation_euler = (0, 0, 0.5 * u * i)
        else:
            b.rotation_euler = (0, 0, 0)
    router.location = rloc; router.rotation_euler = rrot
    sq = K.squash(t, [3.0, 5.3, 6.4, 9.0, 9.4])
    if 8.75 <= t < 9.0:                    # wind-up before the sneeze
        sq = -0.35 * math.sin((t - 8.75) / 0.25 * math.pi)
    pip.pose(t, loc, rz, face, rx=rx, ry=ry, arms=arms, squash=sq, leaf=(0.8 if 9.0 <= t < 9.2 else None))
    bars = K.step(t, [(0, 1), (3.1, 2), (4.2, 1), (5.5, 2), (6.6, 3), (9.1, 0), (11.3, 1)])
    for n, o in scr.items():
        K.show(o, n == bars)
    for k, m in enumerate(leds):
        K.emit(m.material_slots[0].material, 4 if (bars > 0 and (int(t * 8) + k) % 3) else 0.2)
    sh = K.shake(t, 9.0, 9.3, 0.03)
    if 6.6 <= t < 8.7:                     # slow push-in on the triumphant pose
        u = K.ease((t - 6.6) / 2.0)
        cam.set(loc=K.lerp((2.45, -1.35, 1.6), (2.05, -0.7, 1.55), u), look=K.lerp((1.15, 0.6, 1.08), (1.45, 0.7, 1.25), u))
    else:
        cam.set(loc=(2.45 + sh, -1.35, 1.6 + sh), look=(1.15, 0.6, 1.08))


K.run(update, 12.0, OUT)
