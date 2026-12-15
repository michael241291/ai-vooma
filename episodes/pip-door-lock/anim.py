"""Pip: Did I lock the door? (9 s loop). Hook: Pip already hanging off the knob, rattling it."""
import math
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L = K.whiteroom('#E8D9C5', '#A8D8EA')
K.box((0, 2.86, 1.08), (1.3, 0.06, 2.2), '#6B4226')                 # door frame
K.box((0, 2.82, 1.02), (1.1, 0.05, 2.05), '#D98E4A', bevel=0.02)     # door
for z in (0.55, 1.5):
    K.box((0, 2.79, z), (0.8, 0.01, 0.6), '#C47A38')                 # panels
KX, KY, KZ = 0.36, 2.74, 0.98
knob = K.empty((KX, KY, KZ))
K.sphere((0, -0.04, 0), 0.07, '#FFD23F', knob)
K.cyl((0, 0.0, 0), 0.03, 0.08, '#E0B020', knob, rot=(math.pi / 2, 0, 0))
K.box((KX, 2.785, KZ - 0.05), (0.1, 0.01, 0.25), '#E0B020')         # plate
K.box((0, 2.3, 0.01), (1.1, 0.6, 0.02), '#7A5C44')                  # doormat
K.box((-1.5, 2.6, 0.9), (0.08, 0.3, 1.8), '#5C4033')                # coat stand
K.box((-1.5, 2.6, 1.6), (0.5, 0.25, 0.6), '#E63946', bevel=0.05)    # coat
K.box((1.6, 2.88, 1.6), (0.7, 0.04, 0.5), '#FFFFFF')                # picture
K.box((1.6, 2.86, 1.6), (0.6, 0.04, 0.4), '#FFB703')
pip = K.Pip((KX, 2.6, 0.42))
cam = K.Cam((0.5, -1.2, 1.05), (0.5, 2.4, 0.6), 27, 6.0)
HANG = (KX, 2.6, 0.42)
FLOOR = (KX, 2.6, 0.0)


def update(t):
    face = 'angry'; arms = (2.8, 2.8); rz = 0.0; sq = 0.0; jig = 0.0; sh = 0.0
    if t < 1.2:
        loc = HANG; jig = 0.03
    elif t < 1.4:
        loc = K.path(t, [(1.2, HANG), (1.4, FLOOR)]); face = 'happy'; arms = (0.8, 0.8)
    elif t < 2.6:
        u = (t - 1.4) / 1.2
        loc = K.lerp(FLOOR, (0.85, 1.25, 0), K.ease(u)); loc = (loc[0], loc[1], K.hop((t - 1.4) % 0.3, 0, 0.3, 0.06))
        face = 'happy'; arms = (0.4, 0.4); rz = 0.12
    elif t < 3.0:
        loc = (0.85, 1.25, 0); face = 'shock'; arms = (1.2, 1.2); rz = 0.1
    elif t < 3.8:
        loc = K.path(t, [(3.0, (0.85, 1.25, 0)), (3.55, FLOOR), (3.8, HANG)]); face = 'panic'; rz = -0.3
    elif t < 5.0:
        loc = HANG; jig = 0.05; sh = 0.006
    elif t < 5.2:
        loc = K.path(t, [(5.0, HANG), (5.2, FLOOR)]); face = 'smug'; arms = (0.8, 0.8)
    elif t < 6.0:
        u = (t - 5.2) / 0.8
        loc = K.lerp(FLOOR, (0.75, 1.45, 0), K.ease(u)); loc = (loc[0], loc[1], K.hop((t - 5.2) % 0.27, 0, 0.27, 0.05))
        face = 'smug'; arms = (0.4, 0.4); rz = 0.12
    elif t < 6.35:
        loc = (0.75, 1.45, 0); face = 'panic'; arms = (2.0, 2.0)
    elif t < 6.8:
        loc = K.path(t, [(6.35, (0.75, 1.45, 0)), (6.6, FLOOR), (6.8, HANG)]); face = 'panic'; rz = -0.3
    elif t < 7.6:
        loc = HANG; jig = 0.09; sh = 0.015
    elif t < 7.9:                                   # knob pops off, Pip falls holding it
        loc = K.path(t, [(7.6, HANG), (7.9, (KX - 0.25, 2.3, 0.0))]); face = 'shock'; arms = (2.4, 2.4); rz = 0.5 * K.ease((t - 7.6) / 0.3)
    elif t < 8.4:
        loc = (KX - 0.25, 2.3, 0.0); face = 'panic' if t > 8.1 else 'shock'; arms = (2.4, 2.4); rz = 0.5
    else:                                           # jam it back, end hanging (loop)
        loc = K.path(t, [(8.4, (KX - 0.25, 2.3, 0.0)), (8.85, HANG)]); face = 'angry'; rz = K.lerp(0.5, 0.0, K.ease((t - 8.4) / 0.45))
    if jig:
        loc = (loc[0] + jig * math.sin(t * 45), loc[1], loc[2] + 0.4 * jig * abs(math.sin(t * 45)))
        rz = 0.15 * math.sin(t * 45) * jig / 0.03
    sq = K.squash(t, [1.4, 3.55, 5.2, 7.9])
    pip.pose(t, loc, rz, face, arms=arms, squash=sq)
    # knob: on the door, or in Pip's hands 7.6-8.85
    if 7.6 <= t < 8.85:
        knob.location = (loc[0], loc[1] - 0.05, loc[2] + 0.62); knob.rotation_euler = (0, t * 6, 0)
    else:
        knob.location = (KX, KY, KZ); knob.rotation_euler = (0, 0.6 * math.sin(t * 45) if jig else 0.0, 0)
    s = sh * math.sin(t * 80)
    cam.set(loc=(0.5 + s, -1.2, 1.05 + s), look=(0.5, 2.4, 0.6))


K.run(update, 9.0, OUT)
