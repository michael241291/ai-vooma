"""Introvert Pip #1: when the phone rings. PANIC meter visible from frame 0 (9 s)."""
import math
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L = K.livingroom()
warm = K.point((1.2, 0.9, 1.6), 120, (1.0, 0.82, 0.6))
CX, CY, CZ = 2.0, 2.05, 0.6
cushion = K.box((CX + 0.55, CY, CZ + 0.14), (0.42, 0.18, 0.34), '#FFB703', bevel=0.06)
K.box((CX, 1.15, 0.36), (1.1, 0.6, 0.06), '#8D5A3B', bevel=0.02)                     # coffee table
for dx in (-0.48, 0.48):
    for dy in (-0.24, 0.24):
        K.box((CX + dx, 1.15 + dy, 0.17), (0.05, 0.05, 0.34), '#6B4226')
K.cyl((CX - 0.38, 1.2, 0.44), 0.06, 0.1, '#E63946')                                   # mug
phone = K.empty((CX - 0.05, 1.05, 0.4))
K.box((0, 0, 0), (0.16, 0.3, 0.025), '#14213D', phone, bevel=0.01)
scr = K.mat('#2F7BFF', 0.3, emit=2.5, name='scr')
K.box((0, 0, 0.014), (0.14, 0.27, 0.005), parent=phone, m=scr)
caller = K.text3d('UNKNOWN', (0, 0.0, 0.02), 0.035, m=K.mat('#FFFFFF', 0.3, emit=3, name='cl'), parent=phone, rot=(0, 0, 0))
pip = K.Pip((CX, CY, CZ))
meter = K.Meter((CX + 0.22, CY - 0.3, CZ + 0.85), 'PANIC', name='panic')
vm = K.empty((CX - 0.05, 0.95, 0.62))
K.box((0, 0, 0), (0.62, 0.03, 0.2), parent=vm, m=K.mat('#FFFFFF', 0.4, emit=0.6, name='vmb'), bevel=0.05)
K.text3d('CALL ME BACK!', (0, -0.02, -0.035), 0.065, m=K.mat('#E63946', 0.4, name='vmt'), parent=vm)
cam = K.Cam((CX + 0.25, -0.75, 1.3), (CX + 0.22, 1.7, 0.82), 27, 4.0)
RING = [(0.0, 3.9), (5.0, 5.4)]                  # phone buzzing windows
BELL = 8.2


def ringing(t):
    return any(a <= t < b for a, b in RING)


def update(t):
    level = K.path(t, [(0, 0.3), (0.9, 0.42), (1.9, 0.55), (2.9, 0.68), (3.9, 0.72), (4.4, 0.2), (5.0, 0.2), (5.4, 0.97),
                       (6.4, 0.95), (7.4, 0.08), (8.2, 0.08), (8.45, 1.0), (9.0, 1.0)])
    meter.set(level, blink=level > 0.94 and int(t * 8) % 2 == 0)
    meter.root.location = (CX + 0.22, CY - 0.3, CZ + 0.85 + 0.02 * math.sin(t * 3))
    # phone
    buzz = ringing(t)
    K.emit(scr, 2.5 if buzz or 5.4 <= t < 6.2 else 0.0)
    K.show(caller, buzz)
    caller.data.body = 'UNKNOWN'
    on_couch = t >= 6.6
    if not on_couch:
        j = 0.012 * math.sin(t * 90) if buzz else 0.0
        phone.location = (CX - 0.05 + j, 1.05, 0.4); phone.rotation_euler = (0, 0, 0.1 * math.sin(t * 40) if buzz else 0)
        if 6.2 <= t < 6.6:                                     # flip it face down
            phone.rotation_euler = (math.pi * K.ease((t - 6.2) / 0.3), 0, 0)
    else:                                                     # hidden under the cushion
        phone.location = (CX + 0.55, CY, CZ + 0.02); phone.rotation_euler = (math.pi, 0, 0)
    K.show(vm, 5.4 <= t < 6.4)
    if 5.4 <= t < 6.4:
        s = K.ease((t - 5.4) / 0.15); vm.scale = (s, s, s)
    # Pip
    face = K.step(t, [(0, 'shock'), (1.4, 'panic'), (4.2, 'happy'), (5.0, 'shock'), (5.45, 'panic'), (6.6, 'smug'), (8.25, 'shock')])
    loc = (CX, CY, CZ); arms = (0.4, 0.4); rz = 0.0; sq = 0.0
    if t < 1.4:
        arms = (0.4, 0.9 + 0.5 * K.ease(t / 1.2)); rz = 0.0
    elif t < 2.4:
        arms = (0.4, K.lerp(1.4, 0.2, K.ease((t - 1.4) / 0.4)))  # reaches, recoils
    elif t < 4.0:                                             # hides behind the cushion
        u = K.ease((t - 2.4) / 0.35)
        loc = K.lerp((CX, CY, CZ), (CX + 0.45, CY + 0.12, CZ - 0.18), u); arms = (1.8, 1.8)
    elif t < 5.0:
        u = K.ease((t - 4.0) / 0.35)
        loc = K.lerp((CX + 0.45, CY + 0.12, CZ - 0.18), (CX, CY, CZ), u); arms = (2.4, 2.4) if t > 4.3 else (0.4, 0.4)
    elif t < 6.2:
        rz = 0.07 * math.sin(t * 45) if t > 5.45 else 0.0; arms = (2.0, 2.0)
    elif t < 6.6:
        arms = (0.4, 1.6)
    elif t < 8.2:                                             # sits on the cushion over the phone
        u = K.ease((t - 6.6) / 0.35)
        loc = K.lerp((CX, CY, CZ), (CX + 0.5, CY, CZ + 0.28), u); arms = (0.6, 0.6)
    else:
        loc = (CX + 0.5, CY, CZ + 0.28 + K.hop(t, 8.25, 0.3, 0.15)); arms = (2.6, 2.6)
    sq = K.squash(t, [0.05, 4.3, 5.45, 6.95, 8.25])
    pip.pose(t, loc, rz, face, arms=arms, squash=sq)
    cushion.location = (CX + 0.55, CY, CZ + 0.14) if t < 6.6 else (CX + 0.55, CY, CZ + 0.1)
    cushion.scale = (1, 1, 1) if t < 6.6 else (1.05, 1.05, 0.6)
    sh = K.shake(t, 5.4, 5.8, 0.01) + K.shake(t, 8.2, 8.6, 0.012)
    cam.set(loc=(CX + 0.25 + sh, -0.75, 1.3 + sh), look=(CX + 0.22, 1.7, 0.82))


K.run(update, 9.0, OUT)
