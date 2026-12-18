"""Why does your phone die in the cold? Narrated Pip explainer (Charon VO)."""
import json
import math
import os
import random
import sys

import bpy

sys.path.insert(0, '/home/claude/ai-vooma/engine')
import pip_kit as K  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
TEMPO = 1.08
D = json.load(open(os.path.join(HERE, 'vo', 'durations.json')))
ORDER = ['hook', 's1', 's2', 's3', 's4', 's5', 'end']
T = {}; t = 0.25
for k in ORDER:
    T[k] = round(t, 3); t += D[k] / TEMPO + 0.32
DUR = round(T['end'] + D['end'] / TEMPO + 1.8, 2)
json.dump({'tempo': TEMPO, 'starts': T, 'dur': DUR}, open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)

K.setup()
L = K.livingroom()
tree = K.Tree()
for x, c in ((-1.3, '#E63946'), (-2.4, '#2A9D8F')):
    K.gift((x, 1.2, 0), (0.3, 0.3, 0.26), c)


def area(loc, energy, color=(1, 1, 1), size=3.0):
    bpy.ops.object.light_add(type='AREA', location=loc); o = bpy.context.object
    o.data.energy = energy; o.data.size = size; o.data.color = color; o.rotation_euler = (math.radians(60), 0, 0)
    return o


# ---------- snowy outdoor set at x = 20 ----------
SX = 20.0
K.box((SX, 0, -0.05), (14, 14, 0.1), '#F4F8FF')
K.box((SX, 3.2, 1.6), (6, 0.3, 3.2), '#7D5A50')
win = K.mat('#FFC46B', 0.3, emit=3.0, name='swin')
K.box((SX + 0.9, 3.04, 1.4), (0.9, 0.05, 0.8), m=win)
K.box((SX - 0.9, 3.04, 1.0), (0.7, 0.05, 2.0), '#4A2C1A')
for (x, y, h) in ((-1.8, 2.0, 1.6), (1.9, 1.6, 1.3), (-1.2, 2.6, 1.1)):
    K.cyl((SX + x, y, 0.15), 0.07, 0.3, '#5C4033')
    K.cone((SX + x, y, 0.3 + h * 0.4), 0.55, 0.0, h * 0.8, '#1F5E3A', verts=10)
    K.cone((SX + x, y, 0.3 + h * 0.72), 0.3, 0.0, h * 0.4, '#EAF2FF', verts=10)
area((SX + 0.6, -2.4, 2.4), 380, (0.85, 0.92, 1.0))
rnd = random.Random(7)
flakes = [(K.sphere((0, 0, 0), 0.012, m=K.mat('#FFFFFF', 0.3, emit=1.5, name='fl')),
           rnd.uniform(-1.1, 1.1), rnd.uniform(-0.6, 1.8), rnd.uniform(0, 3.0), rnd.uniform(0.25, 0.45)) for _ in range(60)]

# ---------- battery lab at x = 40 ----------
BX = 40.0
K.box((BX, 0, -0.05), (10, 10, 0.1), '#2B2D42')
K.box((BX, 2.0, 2.0), (10, 0.2, 4), '#1D2A44')
area((BX, -2.2, 2.4), 300, (0.9, 0.95, 1.0))
K.box((BX + 0.15, 0.6, 0.24), (1.1, 0.5, 0.48), '#3A3F5C', bevel=0.02)
bat = K.empty((BX + 0.15, 0.6, 0.75))
edge = K.mat('#BFE6FF', 0.2, emit=0.8, name='bedge')
W, Dp, Hh = 0.5, 0.22, 0.25
for a in (-Dp, Dp):
    for b in (-Hh, Hh):
        K.box((0, a, b), (2 * W, 0.012, 0.012), parent=bat, m=edge)
for a in (-W, W):
    for b in (-Dp, Dp):
        K.box((a, b, 0), (0.012, 0.012, 2 * Hh), parent=bat, m=edge)
    for b in (-Hh, Hh):
        K.box((a, 0, b), (0.012, 2 * Dp, 0.012), parent=bat, m=edge)
K.box((-W + 0.04, 0, 0), (0.05, 2 * Dp - 0.04, 2 * Hh - 0.04), '#9AA5B1', bat)
K.box((W - 0.04, 0, 0), (0.05, 2 * Dp - 0.04, 2 * Hh - 0.04), '#C97B4A', bat)
K.text3d('-', (-W + 0.04, -Dp - 0.02, Hh + 0.08), 0.12, m=K.mat('#FFFFFF', 0.4, emit=2, name='mi'), parent=bat)
K.text3d('+', (W - 0.04, -Dp - 0.02, Hh + 0.08), 0.12, m=K.mat('#FFFFFF', 0.4, emit=2, name='pl'), parent=bat)
liq_m = K.mat('#4FC3F7', 0.1, emit=0.4, name='liq', alpha=0.35)
K.box((0, 0, 0), (2 * W - 0.14, 2 * Dp - 0.04, 2 * Hh - 0.04), parent=bat, m=liq_m)
ion_m = K.mat('#FFE45C', 0.3, emit=6, name='ion')
IONS = [(K.sphere((0, 0, 0), 0.022, m=ion_m, parent=bat), rnd.uniform(0, 1), rnd.uniform(-0.15, 0.15), rnd.uniform(-0.18, 0.18)) for _ in range(18)]
lbl_ions = K.text3d('LITHIUM IONS', (BX + 0.15, 0.55, 1.18), 0.08, m=K.mat('#FFE45C', 0.4, emit=2, name='li'))
lbl_cold = K.text3d('COLD = THICK', (BX + 0.15, 0.55, 1.18), 0.08, m=K.mat('#8FD3FF', 0.4, emit=2, name='lc'))
# thermometer
thermo = K.empty((BX - 0.62, 0.55, 0.55))
K.cyl((0, 0, 0.3), 0.045, 0.6, parent=thermo, m=K.mat('#FFFFFF', 0.1, alpha=0.4, name='tg'))
K.sphere((0, 0, 0.0), 0.07, '#E63946', thermo)
merc = K.cyl((0, 0, 0.25), 0.025, 0.5, '#E63946', thermo)
# voltage gauge
gauge = K.empty((BX + 0.15, 0.4, 1.32))
K.cyl((0, 0, 0), 0.32, 0.03, '#F4F1DE', gauge, rot=(math.pi / 2, 0, 0), verts=40)
K.box((-0.19, -0.02, 0.13), (0.14, 0.01, 0.05), '#E63946', gauge, rot=(0, 0.6, 0))
K.box((0.19, -0.02, 0.13), (0.14, 0.01, 0.05), '#34C759', gauge, rot=(0, -0.6, 0))
K.text3d('VOLTAGE', (0, -0.03, -0.12), 0.06, m=K.mat('#264653', 0.4, name='vg'), parent=gauge)
needle = K.empty((0, -0.03, -0.02), gauge)
K.box((0, 0, 0.12), (0.02, 0.01, 0.24), '#14213D', needle)

# ---------- phone ----------
phone = K.empty((0, 0, 0))
K.box((0, 0, 0), (0.16, 0.025, 0.28), '#14213D', phone, bevel=0.01)
scr_m = K.mat('#0B0F1A', 0.3, emit=1.5, name='scr')
scr_m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (0.18, 0.48, 1.0, 1)
K.box((0, -0.014, 0), (0.14, 0.005, 0.25), parent=phone, m=scr_m)
pct = K.text3d('40%', (0, -0.02, 0.0), 0.06, m=K.mat('#FFFFFF', 0.3, emit=3, name='pct'), parent=phone)
low = K.box((0, -0.02, -0.06), (0.06, 0.004, 0.03), parent=phone, m=K.mat('#FF3B30', 0.3, emit=4, name='low'))
warm = K.point((0, 0, 0), 0, (1.0, 0.55, 0.25))
scarf = K.empty((0, 0, 0))
K.box((0, 0, 0), (0.48, 0.46, 0.08), '#E63946', scarf, bevel=0.02)
K.box((0.12, -0.24, -0.12), (0.09, 0.03, 0.22), '#E63946', scarf)
ice = K.box((0, 0, 0), (0.62, 0.56, 0.66), m=K.mat('#BDEBFF', 0.05, emit=0.3, alpha=0.4, name='ice'), bevel=0.03)

pip = K.Pip((SX, 0.4, 0))
cam = K.Cam((SX, -1.3, 0.9), (SX, 0.6, 0.5), 27, 4.0)


def screen(on, text='40%', lowbat=False):
    K.emit(scr_m, 1.5 if on else 0.0)
    K.show(pct, on); pct.data.body = text
    K.show(low, lowbat)


def update(t):
    for o in (lbl_ions, lbl_cold, thermo, gauge, scarf, ice):
        K.show(o, False)
    warm.data.energy = 0
    for f, x, y, z0, v in flakes:
        f.location = (SX + x, y, (z0 - v * t) % 3.0)
    s1, s2, s3, s4, s5, en = T['s1'], T['s2'], T['s3'], T['s4'], T['s5'], T['end']
    if t < s1 or (s4 <= t < s5) or t >= en:
        # outdoor
        loc = (SX, 0.4, 0.0); shiver = 0.012 * math.sin(t * 60)
        if t < s1:
            dead = t >= T['hook'] + 3.9
            screen(not dead, '40%'); face = 'neutral' if t < T['hook'] + 2.0 else ('shock' if dead else 'sleepy')
            arms = (1.3, 1.3)
        elif t < s5:
            u = (t - s4)
            screen(u < 2.2, '1%', lowbat=True); face = 'panic' if u > 2.2 else 'shock'
            arms = (1.3 + 0.2 * math.sin(t * 30), 1.3 + 0.2 * math.sin(t * 30 + 1)) if u > 2.2 else (1.3, 1.3)
        else:
            u = t - en
            K.show(scarf, True); screen(True, '40%')
            face = 'smug' if u < 2.6 else 'shock'; arms = (0.4, 0.4)
            if u >= 2.6:
                K.show(ice, True); s = K.ease((u - 2.6) / 0.25); ice.scale = (s, s, s)
                ice.location = (SX, 0.4, 0.33); shiver = 0.0
        pip.pose(t, (loc[0] + shiver, loc[1], 0.0), 0.0, face, arms=arms, dark=False)
        scarf.location = (SX + shiver, 0.4, 0.15)
        if t >= en:
            u = K.ease((t - en) / 1.0)
            phone.location = K.lerp((SX + 0.3, 0.15, 0.3), (SX + 0.1, 0.17, 0.13), u)
        else:
            phone.location = (SX + 0.3 + shiver, 0.15, 0.3)
        phone.rotation_euler = (0, -0.25, 0.15)
        cam.set(loc=(SX + 0.1, -1.3, 0.85), look=(SX + 0.1, 0.6, 0.42), lens=28)
    elif t < s4:
        # inside the battery
        loc = (BX - 0.62, 0.35, 0.0)
        if t < s2:
            speed = 0.55; thick = 0.0; K.show(lbl_ions, t > s1 + 1.5); face = 'happy'
        elif t < s3:
            u = K.ease((t - s2) / 1.8); speed = K.lerp(0.55, 0.07, u); thick = u
            K.show(lbl_cold, t > s2 + 1.0); K.show(thermo, True)
            merc.scale = (1, 1, K.lerp(1.0, 0.25, u)); merc.location = (0, 0, 0.25 * K.lerp(1.0, 0.25, u) - 0.0)
            face = 'shock'
        else:
            speed = 0.07; thick = 1.0; K.show(gauge, True)
            u = K.ease((t - s3 - 0.6) / 2.4); needle.rotation_euler = (0, K.lerp(0.9, -0.95, u) + 0.03 * math.sin(t * 20), 0)
            face = 'panic' if u > 0.8 else 'neutral'
        b = liq_m.node_tree.nodes['Principled BSDF']
        c = K.lerp((0.31, 0.76, 0.97), (0.10, 0.22, 0.55), thick)
        b.inputs['Base Color'].default_value = (c[0], c[1], c[2], 1); b.inputs['Emission Color'].default_value = (c[0], c[1], c[2], 1)
        b.inputs['Alpha'].default_value = K.lerp(0.35, 0.75, thick)
        # ions drift - to +, slower when cold (phase is integrated so they never jump)
        ph0 = 0.55 * (min(t, s2) - s1)
        if t > s2:
            ph0 += sum(0.0 for _ in ())  # placeholder for clarity
            u = min(1.0, (t - s2) / 1.8)
            ph0 += (t - s2) * (0.55 + 0.07) / 2 if u < 1 else 1.8 * 0.31 + 0.07 * (t - s2 - 1.8)
        for o, p0, y, z in IONS:
            ph = (p0 + ph0) % 1.0
            o.location = (-W + 0.1 + ph * (2 * W - 0.2), y + 0.01 * math.sin(t * 5 + p0 * 9), z)
        pip.pose(t, loc, 0.25, face, arms=(0.3, 0.3))
        phone.location = (0, -50, 0)
        cam.set(loc=(BX - 0.02, -2.35, 1.25), look=(BX - 0.02, 0.5, 0.8), lens=22)
    else:
        # warm living room: phone comes back
        u = t - s5
        loc = (-0.4, 0.4, 0.0)
        back = u > 2.4
        screen(back, '40%'); warm.data.energy = 25 * K.ease(min(1.0, u / 1.0))
        warm.location = (-0.1, 0.0, 0.4)
        phone.location = (-0.1, 0.15, 0.3); phone.rotation_euler = (0, -0.25, 0.15)
        face = 'happy' if back else 'neutral'
        pip.pose(t, (loc[0], loc[1], K.hop(u, 2.4, 0.35, 0.12)), 0.0, face, arms=(1.3, 1.3))
        cam.set(loc=(-0.25, -1.3, 0.9), look=(-0.3, 0.6, 0.42), lens=28)


K.run(update, DUR, OUT)
