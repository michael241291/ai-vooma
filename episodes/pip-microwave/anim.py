"""Pip: Stop the microwave before it beeps (12 s loop)."""
import math
import sys

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

OUT = sys.argv[1]
K.setup()
L = K.kitchen()
TOP = 0.96
# microwave
MW = (0.55, 1.35, TOP)
K.box((MW[0], MW[1], TOP + 0.24), (0.86, 0.56, 0.48), '#3D4B5C', bevel=0.03)
hinge = K.empty((MW[0] - 0.43, MW[1] - 0.285, TOP + 0.24))
K.box((0.3, -0.015, 0), (0.6, 0.03, 0.42), '#2B3440', hinge, bevel=0.01)
win_m = K.mat('#FFD27A', 0.2, emit=0.0, name='mwwin')
K.box((0.28, -0.035, 0), (0.46, 0.01, 0.3), m=win_m, parent=hinge)
K.box((MW[0] + 0.3, MW[1] - 0.285, TOP + 0.24), (0.2, 0.02, 0.42), '#2B3440', bevel=0.005)
K.box((MW[0] + 0.3, MW[1] - 0.298, TOP + 0.38), (0.17, 0.01, 0.08), '#0A0F14')
disp = K.text3d('0:03', (MW[0] + 0.3, MW[1] - 0.306, TOP + 0.375), 0.07, m=K.mat('#3DFF7A', 0.3, emit=4.0, name='disp'))
btn = K.box((MW[0] + 0.3, MW[1] - 0.3, TOP + 0.13), (0.1, 0.03, 0.06), m=K.mat('#FF3B30', 0.3, emit=0.5, name='stopbtn'))
K.text3d('STOP', (MW[0] + 0.3, MW[1] - 0.318, TOP + 0.13), 0.028, '#FFFFFF')
bowl = K.empty((MW[0] - 0.05, MW[1], TOP + 0.05))
K.cyl((0, 0, 0.05), 0.13, 0.1, '#FFFFFF', bowl); K.cyl((0, 0, 0.098), 0.12, 0.01, '#F2B134', bowl)
inner_l = K.point((MW[0] - 0.05, MW[1], TOP + 0.35), 0, (1, 0.8, 0.45))
steam = [K.sphere((0, 0, 0), 0.06, m=K.mat('#FFFFFF', 1.0, name='steam', alpha=0.7)) for _ in range(5)]
# kettle + jar for set dressing
K.cyl((-0.6, 1.45, TOP + 0.15), 0.13, 0.3, '#E76F51'); K.cyl((1.6, 1.5, TOP + 0.12), 0.1, 0.24, '#F4F1DE')
pip = K.Pip((1.25, 1.0, TOP))
cam = K.Cam((1.0, -1.25, 1.55), (0.8, 1.15, 1.15), 28, 5.0)


def update(t):
    L.level(1.0)
    # display: slow comedic countdown, BEEP at 8.6, reset at 11.3
    txt = K.step(t, [(0, '0:03'), (1.3, '0:02'), (4.0, '0:01'), (8.6, '0:00'), (11.3, '0:03')])
    disp.data.body = 'END' if 8.6 <= t < 11.3 and int(t * 4) % 2 == 0 else txt
    running = t < 8.6 or t >= 11.3
    K.emit(win_m, 2.5 if running else 0.4); inner_l.data.energy = 15 if running else 2
    bowl.rotation_euler = (0, 0, t * 1.5 if running else 0)
    door = K.path(t, [(9.4, 0.0), (9.6, 1.9), (11.1, 1.9), (11.3, 0.0)]) if 9.4 <= t < 11.3 else 0.0
    hinge.rotation_euler = (0, 0, door)
    for i, s in enumerate(steam):
        on = 9.5 <= t < 11.2
        K.show(s, on)
        if on:
            u = ((t - 9.5) * 0.8 + i * 0.2) % 1.0
            s.location = (MW[0] - 0.05 + 0.08 * math.sin(i * 2 + t * 3), MW[1] - 0.35 - u * 0.2, TOP + 0.3 + u * 0.6)
            sc = 0.6 + u * 1.2; s.scale = (sc, sc, sc)
    # Pip
    face = K.step(t, [(0, 'smug'), (1.7, 'shock'), (2.0, 'angry'), (3.0, 'smug'), (4.0, 'angry'), (8.6, 'shock'),
                      (8.9, 'panic'), (9.6, 'sleepy'), (11.3, 'smug')])
    loc = (1.25, 1.0, TOP); rz = -0.5; rx = 0.0; ry = 0.0; arms = (0.25, 0.25)
    sq = K.squash(t, [2.05, 3.4, 8.95])
    if t < 1.3 or t >= 11.4:                     # ninja crouch, tiny sway
        loc = (1.25, 1.0, TOP); ry = 0.08 * math.sin(t * 4); sq = max(sq, 0.35)
    elif t < 2.3:                                # first try: bonks the door
        loc = K.path(t, [(1.3, (1.25, 1.0, TOP)), (1.7, (0.95, 0.95, TOP + 0.45)), (2.0, (0.72, 0.98, TOP + 0.3)), (2.3, (0.8, 0.95, TOP))])
        arms = (0.25, 2.0); rx = K.path(t, [(1.7, 0.0), (2.0, -0.4), (2.3, 0.0)])
    elif t < 3.0:
        loc = (0.8 + (t - 2.3) * 0.6, 0.95, TOP); rz = -0.2
    elif t < 4.0:                                # climbs on top of the microwave
        loc = K.path(t, [(3.0, (1.22, 0.95, TOP)), (3.4, (0.7, 1.3, TOP + 0.48))])
        loc = (loc[0], loc[1], loc[2] + K.hop(t, 3.0, 0.4, 0.3)); rz = -0.3
    elif t < 8.6:                                # epic slow-motion dive at the STOP button
        u = (t - 4.0) / 4.6
        loc = K.lerp((0.75, 1.3, TOP + 0.48), (1.02, 0.95, TOP + 0.16), 0.25 * K.ease(min(1, u * 4)) + 0.7 * u)
        loc = (loc[0], loc[1], loc[2] + 0.25 * math.sin(min(1, u * 1.1) * math.pi))
        ry = -0.7 * u; rz = 0.0; arms = (2.7, 0.6)
    elif t < 9.0:                                # BEEP - drops flat
        loc = K.path(t, [(8.6, (1.02, 0.95, TOP + 0.16)), (8.95, (1.05, 0.9, TOP))]); rx = K.path(t, [(8.6, 0.0), (8.95, -1.45)]); rz = 0.0
    elif t < 11.3:
        loc = (1.05, 0.9, TOP); rx = -1.45; rz = 0.0
    else:
        loc = K.path(t, [(11.3, (1.0, 0.85, TOP)), (11.4, (1.25, 1.0, TOP))]); rx = K.path(t, [(11.3, -1.45), (11.4, 0.0)])
    pip.pose(t, loc, rz, face, rx=rx, ry=ry, arms=arms, squash=sq)
    # camera: wide, then slow push-in during the dive, shake on the beep
    sh = K.shake(t, 8.6, 9.0, 0.025) + K.shake(t, 2.0, 2.2, 0.02)
    if 4.0 <= t < 8.6:
        u = K.ease((t - 4.0) / 2.5)
        cam.set(loc=K.lerp((1.0, -1.25, 1.55), (1.0, -0.2, 1.3), u), look=K.lerp((0.8, 1.15, 1.15), (0.92, 1.0, 1.2), u), lens=28 + 6 * u)
    else:
        cam.set(loc=(1.0 + sh, -1.25, 1.55 + sh), look=(0.8, 1.15, 1.15), lens=28)


K.run(update, 12.0, OUT)
