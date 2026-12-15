"""Pip: opening the fridge every 5 minutes hoping new food appeared (9 s loop)."""
import math
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L = K.kitchen()
FX, FY = -2.4, 1.2
inner_m = K.mat('#E6F4FF', 0.5, emit=0.0, name='fridgein')
outer = '#E8EEF3'
for loc, size in (((FX, FY + 0.43, 0.95), (1.0, 0.04, 1.9)), ((FX - 0.48, FY, 0.95), (0.04, 0.9, 1.9)),
                  ((FX + 0.48, FY, 0.95), (0.04, 0.9, 1.9)), ((FX, FY, 1.88), (1.0, 0.9, 0.04)), ((FX, FY, 0.04), (1.0, 0.9, 0.08))):
    K.box(loc, size, outer, bevel=0.01)
K.box((FX, FY + 0.405, 0.95), (0.9, 0.01, 1.8), m=inner_m)
hinge = K.empty((FX - 0.5, FY - 0.46, 0.95))
K.box((0.5, -0.03, 0), (1.0, 0.06, 1.88), '#F4F8FB', hinge, bevel=0.03)
K.box((0.9, -0.08, 0.2), (0.05, 0.04, 0.5), '#9AA5B1', hinge)
flight = K.point((FX, FY - 0.1, 1.4), 0, (0.85, 0.92, 1.0))
K.box((FX, FY + 0.05, 0.86), (0.86, 0.7, 0.03), '#CFE3F0')
K.box((FX, FY + 0.05, 1.32), (0.86, 0.7, 0.03), '#CFE3F0')
K.box((FX - 0.25, FY + 0.15, 1.02), (0.14, 0.14, 0.3), '#FFFFFF', bevel=0.02)   # one milk
K.text3d('MILK', (FX - 0.25, FY + 0.079, 1.05), 0.04, '#2F7BFF')
K.cyl((FX + 0.22, FY + 0.2, 0.95), 0.07, 0.15, '#D62828')                          # ketchup
K.sphere((FX + 0.05, FY + 0.2, 1.39), 0.06, '#9ACD32')                            # sad lime
note = K.empty((FX, FY - 0.05, 1.1))
K.box((0, 0, 0), (0.8, 0.02, 0.24), parent=note, m=K.mat('#FFF3B0', 0.5, emit=0.4, name='note'))
K.text3d('STILL NOTHING', (0, -0.015, -0.035), 0.09, m=K.mat('#14213D', 0.5, name='ink'), parent=note)
# wall clock
clock = K.empty((-1.2, 2.08, 1.62))
K.cyl((0, 0, 0), 0.26, 0.05, '#FFFFFF', clock, rot=(math.pi / 2, 0, 0), verts=32)
K.cyl((0, 0.005, 0), 0.29, 0.04, '#264653', clock, rot=(math.pi / 2, 0, 0), verts=32)
ctext = K.text3d('1:00', (0, -0.035, -0.05), 0.14, m=K.mat('#E63946', 0.4, name='ctext'), parent=clock)
pip = K.Pip((FX + 0.3, 0.2, 0))
cam = K.Cam((-1.8, -2.7, 1.45), (-1.9, 1.0, 0.9), 25, 6.0)
FRONT = (FX + 0.35, 0.25, 0.0)
COUNTER = (-1.45, 0.1, 0.0)


def walk(t, t0, t1, a, b):
    u = K.ease((t - t0) / (t1 - t0))
    p = K.lerp(a, b, u)
    return (p[0], p[1], K.hop((t - t0) % 0.22, 0, 0.22, 0.05))


def update(t):
    door = K.path(t, [(0, 0.35), (0.3, 1.45), (1.1, 1.45), (1.35, 0.0), (2.95, 0.0), (3.25, 1.45), (4.1, 1.45), (4.35, 0.0),
                      (5.55, 0.0), (5.75, 1.6), (7.0, 1.6), (7.3, 0.0), (8.75, 0.0), (9.0, 0.35)])
    hinge.rotation_euler = (0, 0, -door)
    lit = door > 0.05
    flight.data.energy = 90 if lit else 0
    K.emit(inner_m, 0.6 if lit else 0.0)
    ctext.data.body = K.step(t, [(0, '1:00'), (2.2, '1:05'), (5.0, '1:10'), (8.2, '1:15')])
    K.show(note, 5.8 <= t < 7.3)
    if 5.8 <= t < 7.3:
        s = K.ease((t - 5.8) / 0.15); note.scale = (s, s, s)
    face = K.step(t, [(0, 'happy'), (0.45, 'neutral'), (1.4, 'sleepy'), (2.6, 'happy'), (3.4, 'angry'), (4.4, 'sleepy'),
                      (5.2, 'happy'), (5.85, 'shock'), (6.5, 'panic'), (7.4, 'sleepy'), (8.4, 'happy')])
    arms = (0.3, 0.3); rz = 0.0
    if t < 1.35:
        loc = FRONT; arms = (0.3, 1.6) if t < 0.3 else (0.3, 0.3); rz = 0.6
    elif t < 2.1:
        loc = walk(t, 1.35, 2.1, FRONT, COUNTER); rz = -0.3
    elif t < 2.45:
        loc = COUNTER
    elif t < 2.95:
        loc = walk(t, 2.45, 2.95, COUNTER, FRONT); rz = 0.4
    elif t < 4.35:
        loc = FRONT; rz = 0.6; arms = (0.3, 1.6) if t < 3.25 else ((1.4, 1.4) if t > 3.4 else (0.3, 0.3))
    elif t < 4.9:
        loc = walk(t, 4.35, 4.9, FRONT, COUNTER); rz = -0.3
    elif t < 5.2:
        loc = COUNTER
    elif t < 5.55:
        loc = walk(t, 5.2, 5.55, COUNTER, FRONT); rz = 0.4
    elif t < 7.3:
        loc = FRONT; rz = 0.6 if t < 5.85 else 0.2; arms = (0.3, 1.6) if t < 5.75 else ((2.2, 2.2) if t > 6.5 else (0.6, 0.6))
        if t >= 6.5:
            rz = 0.2 + 0.08 * math.sin(t * 40)
    elif t < 8.0:
        loc = walk(t, 7.3, 8.0, FRONT, COUNTER); rz = -0.3
    elif t < 8.4:
        loc = COUNTER
    else:
        loc = walk(t, 8.4, 9.0, COUNTER, FRONT); rz = K.lerp(0.4, 0.6, (t - 8.4) / 0.6)
        if t > 8.75:
            arms = (0.3, 1.6)
    sq = K.squash(t, [0.45, 3.45, 5.85])
    loc = (loc[0], loc[1], loc[2] + K.hop(t, 5.85, 0.3, 0.2))
    pip.pose(t, loc, rz, face, arms=arms, squash=sq)
    sh = K.shake(t, 5.85, 6.2, 0.012)
    cam.set(loc=(-1.8 + sh, -2.7, 1.45 + sh), look=(-1.9, 1.0, 0.9))


K.run(update, 9.0, OUT)
