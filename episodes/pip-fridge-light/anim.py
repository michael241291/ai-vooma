"""Pip: Does the fridge light really turn off? (12 s loop)."""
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
flight = K.point((FX, FY + 0.1, 1.6), 0, (0.85, 0.92, 1.0))


class _I:
    material_slots = [type('S', (), {'material': inner_m})()]


inner = _I()
K.box((FX, FY + 0.05, 0.86), (0.86, 0.7, 0.03), '#CFE3F0')                     # shelf
K.box((FX - 0.25, FY + 0.15, 1.02), (0.14, 0.14, 0.3), '#FFFFFF', bevel=0.02)  # milk
K.text3d('MILK', (FX - 0.25, FY + 0.079, 1.05), 0.04, '#2F7BFF')
K.cyl((FX + 0.25, FY + 0.2, 0.97), 0.1, 0.18, '#7BC96F')                          # jar
K.sphere((FX + 0.1, FY + 0.25, 1.4), 0.09, '#E63946')                             # apple on the top shelf
K.box((FX, FY + 0.05, 1.32), (0.86, 0.7, 0.03), '#CFE3F0')
ice = K.box((0, 0, 0), (0.62, 0.55, 0.62), m=K.mat('#CFF1FF', 0.05, name='ice', alpha=0.45), bevel=0.04)
pip = K.Pip((FX + 0.3, 0.2, 0))
mate = K.Human((-0.2, -0.6, 0), shirt='#2A9D8F')
cam = K.Cam((-0.7, -1.7, 1.55), (-2.15, 0.8, 0.95), 26, 6.0)
camin = K.Cam((FX + 0.05, FY + 0.37, 1.25), (FX, FY - 0.3, 1.1), 15, 8.0)
camin.c.data.clip_start = 0.02
INSIDE = (FX, FY - 0.22, 0.875)
OUTSIDE = (FX + 0.25, 0.25, 0.0)


def update(t):
    L.level(1.0)
    # door angle (opens toward the camera side)
    door = K.step(t, [(0, 0.0), (0.4, 1.4), (1.6, 0.0), (3.0, 0.5), (3.6, 1.6), (4.2, 0.0), (6.6, 0.45), (6.9, 0.0),
                      (7.2, 0.45), (7.5, 0.0), (7.8, 0.45), (8.1, 0.0), (8.8, 1.6), (10.2, 0.0)])
    hinge.rotation_euler = (0, 0, -door)
    lit = door > 0.05
    flight.data.energy = 120 if lit else 0
    K.emit(inner.material_slots[0].material, 0.6 if lit else 0.0)
    inside = 4.0 <= t < 9.6
    cold = K.path(t, [(4.4, 0.0), (8.5, 1.0), (10.4, 1.0), (11.0, 0.0)]) if t >= 4.4 else 0.0
    bc = pip.body_m.node_tree.nodes['Principled BSDF'].inputs['Base Color']
    o, b = K.hexcol('#FF8C1A'), K.hexcol('#8FD0FF')
    bc.default_value = tuple(x + (y - x) * cold for x, y in zip(o, b))
    face = K.step(t, [(0, 'neutral'), (0.4, 'shock'), (1.0, 'smug'), (3.0, 'smug'), (4.2, 'shock'), (5.6, 'panic'),
                      (6.6, 'happy'), (6.9, 'shock'), (7.2, 'happy'), (7.5, 'shock'), (8.1, 'panic'), (9.0, 'sleepy'),
                      (10.8, 'happy'), (11.2, 'smug')])
    loc = OUTSIDE; rz = -0.3; arms = (0.25, 0.25); ry = 0.0
    if 0.4 <= t < 1.0:
        ry = -0.15                                          # leans back from the light
    if 3.0 <= t < 4.0:                                      # peeks in, then hops inside
        loc = K.path(t, [(3.0, OUTSIDE), (3.5, (FX + 0.1, 0.55, 0.0)), (3.9, INSIDE)])
        loc = (loc[0], loc[1], loc[2] + K.hop(t, 3.5, 0.4, 0.4)); rz = 0.0
    if inside:
        loc = INSIDE; rz = 3.14 if t < 8.8 else 3.14       # faces the door from inside
        ry = 0.03 * math.sin(t * 50) * cold                 # shivering
        arms = (2.2, 0.25) if (6.5 <= t < 8.2 and abs((t - 6.6) % 0.6) < 0.2) else (0.25, 0.25)
    if 9.0 <= t < 9.6:                                      # frozen block carried out by the roommate
        loc = K.path(t, [(9.0, INSIDE), (9.5, (-1.0, 1.0, 0.96))]); rz = 0.0
    if 9.6 <= t < 11.2:
        loc = (-1.0, 1.0, 0.96); rz = -0.3
        if t >= 10.8:
            loc = K.path(t, [(10.8, (-1.0, 1.0, 0.96)), (11.2, OUTSIDE)])
            loc = (loc[0], loc[1], loc[2] + K.hop(t, 10.8, 0.4, 0.3))
    dark = inside and not lit and t < 8.8
    pip.pose(t, loc, rz, face, ry=ry, arms=arms, squash=K.squash(t, [3.9, 10.8, 11.2]), dark=dark,
             leaf=(0.0 if cold > 0.5 else None))
    # ice block around Pip while frozen
    frozen = 8.6 <= t < 10.5
    K.show(ice, frozen)
    if frozen:
        k = 1.0 if t < 10.0 else max(0.05, 1 - (t - 10.0) / 0.5)
        ice.location = (loc[0], loc[1], loc[2] + 0.28); ice.scale = (k, k, k); ice.rotation_euler = (0, 0, rz)
    # roommate opens the fridge and carries the Pip-cube
    if 8.4 <= t < 10.4:
        mloc = K.path(t, [(8.4, (-3.5, -0.6, 0)), (8.8, (-3.2, 0.25, 0)), (9.3, (-3.2, 0.25, 0)), (9.7, (-3.0, 0.3, 0))])
        mate.pose(mloc, -0.9 if t < 9.3 else -0.5, 'shock' if t < 9.4 else 'neutral', arms=(-1.2, -1.2), legs=(0, 0))
    else:
        mate.pose((0.5, -2.5, 0), 0, 'neutral')
    # cameras: outside for the setup, inside the fridge for the dark part
    if 4.25 <= t < 8.4:
        camin.set()
    else:
        cam.set(loc=(-0.7, -1.7, 1.55), look=(-1.55, 0.95, 1.05) if 9.5 <= t < 11.2 else (-2.0, 0.8, 0.95))


K.run(update, 12.0, OUT)
