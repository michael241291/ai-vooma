"""Pip: Midnight cookie mission (12 s loop)."""
import math
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L = K.kitchen()
TOP = 0.96
SHELF = (-0.9, 1.9, 2.03)
jar = K.empty((SHELF[0], SHELF[1], SHELF[2]))
K.cyl((0, 0, 0.14), 0.13, 0.28, m=K.mat('#D8F3FF', 0.05, name='jarglass', alpha=0.6), parent=jar, verts=28)
jlid = K.cyl((0, 0, 0.3), 0.14, 0.05, '#E63946', jar, verts=28)
for k in range(5):
    K.cyl((0.05 * math.cos(k * 1.3), 0.05 * math.sin(k * 1.3), 0.04 + k * 0.045), 0.06, 0.02, '#C68642', jar, rot=(0.3 * k, 0, 0))
spot = K.point((SHELF[0] + 0.2, SHELF[1] - 0.6, 2.6), 0, (1, 0.95, 0.8))
moon = K.point((0.6, 1.7, 2.2), 0, (0.6, 0.7, 1.0))
stack = [K.box((0, 0, 0), s, c, bevel=0.01) for s, c in (((0.4, 0.3, 0.22), '#F4A261'), ((0.22, 0.22, 0.3), '#2A9D8F'),
                                                          ((0.3, 0.2, 0.12), '#E9C46A'))]
STACK_Z = [TOP + 0.11, TOP + 0.22 + 0.15, TOP + 0.52 + 0.06]
mate = K.Human((-2.6, 0.0, 0), shirt='#1D3557')
switch = K.box((-3.88, 0.3, 1.3), (0.02, 0.08, 0.12), '#FFFFFF')
pip = K.Pip((0.4, 1.0, TOP))
cam = K.Cam((0.75, -2.1, 1.7), (-0.25, 1.2, 1.35), 24, 6.0)


def update(t):
    lights = 9.0 <= t < 11.2
    L.level(1.0 if lights else 0.04)
    import bpy
    bpy.context.scene.view_settings.exposure = 0.0 if lights else -1.3
    spot.data.energy = 0 if lights else 40
    moon.data.energy = 0 if lights else 35
    # the stack of stuff Pip builds
    n = 0 if (t < 3.0 or t >= 11.2) else min(3, 1 + int((t - 3.0) / 0.5))
    fall = K.ease((t - 7.0) / 0.5) if 7.0 <= t < 11.2 else 0.0
    for i, b in enumerate(stack):
        K.show(b, i < n)
        b.location = (-0.9 + 0.35 * fall * (i - 1), 1.35 - 0.2 * fall * i, STACK_Z[i] * (1 - fall) + (TOP + 0.08) * fall)
        b.rotation_euler = (0, 0, 0.3 * i + 1.2 * fall * i)
    face = K.step(t, [(0, 'smug'), (2.4, 'happy'), (3.0, 'smug'), (6.2, 'happy'), (6.6, 'shock'), (7.0, 'panic'),
                      (8.4, 'shock'), (9.0, 'panic'), (9.6, 'sleepy'), (11.2, 'smug')])
    loc = (0.4, 1.0, TOP); rz = 0.4; arms = (0.25, 0.25)
    if t < 2.4 or t >= 11.2:                         # tiptoe
        loc = (0.4 - 0.15 * ((t % 12) / 2.4 if t < 2.4 else (t - 11.2) / 0.8), 1.0, TOP + K.hop(t % 0.6, 0.0, 0.3, 0.04)); rz = 1.0
        arms = (1.2, 1.2)
    if 2.4 <= t < 3.0:
        arms = (0.25, 2.6); rz = 0.6                 # points at the jar
    if 3.0 <= t < 5.0:
        loc = (-0.45, 1.05, TOP); rz = 1.2
    if 5.0 <= t < 7.0:                               # climbs the stack, reaches into the jar
        loc = K.path(t, [(5.0, (-0.45, 1.05, TOP)), (5.6, (-0.9, 1.35, TOP + 0.64))]); loc = (loc[0], loc[1], loc[2] + K.hop(t, 5.0, 0.6, 0.3))
        rz = 0.0; arms = (2.8, 0.25) if t >= 5.8 else (0.25, 0.25)
        if t >= 6.6:
            loc = (loc[0] + 0.03 * math.sin(t * 40), loc[1], loc[2])
    if 7.0 <= t < 8.4:                               # stack collapses: Pip hangs on the jar-hand
        loc = (-0.9, 1.45, 1.55 + 0.03 * math.sin(t * 12)); rz = 0.0; arms = (3.0, 0.4)
    if 8.4 <= t < 11.2:                              # drops; the jar lands on Pip's head
        loc = K.path(t, [(8.4, (-0.9, 1.45, 1.55)), (8.7, (-0.9, 1.25, TOP))]); rz = 0.0
    sq = K.squash(t, [5.6, 8.7])
    pip.pose(t, loc, rz, face, arms=arms, squash=sq)
    # the jar: on the shelf, then on Pip's hand, then on Pip's head
    if t < 6.6 or t >= 11.2:
        jar.location = SHELF; jar.rotation_euler = (0, 0, 0)
        jlid.location = (0, 0, 0.3) if (t < 6.2 or t >= 11.2) else (0.25, -0.05, 0.02)
    elif t < 8.4:
        jar.location = (loc[0] - 0.28, loc[1] - 0.02, loc[2] + 0.42); jar.rotation_euler = (0, 2.8, 0)
    else:
        u = K.ease((t - 8.4) / 0.4)
        jar.location = K.lerp((-1.18, 1.43, 1.97), (-0.9, 1.25, TOP + 0.7), u); jar.rotation_euler = (0, 2.8 + 0.34 * u, 0)
    # the roommate flips the lights on and takes a cookie
    if 8.8 <= t < 11.2:
        mate.pose((0.5, 0.5, 0), 0.6, 'angry' if t < 10.0 else 'smug', arms=(-1.6 if t < 9.2 else -0.3, -0.5 if t >= 10.0 else 0.0))
    else:
        mate.pose((-4.6, 0.0, 0), 0, 'neutral')
    sh = K.shake(t, 7.0, 7.3, 0.03) + K.shake(t, 8.7, 8.95, 0.03)
    cam.set(loc=(0.75 + sh, -2.1, 1.7 + sh), look=(-0.25, 1.2, 1.35))


K.run(update, 12.0, OUT)
