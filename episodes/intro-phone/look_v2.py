import math, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import bpy, pip_kit as K, pip2 as P
OUT = sys.argv[1]
P.setup(samples=int(__import__('os').environ.get('SMP', 24)))
P.cosy_room()
pip = P.Pip2()
# coffee table + big ringing phone, screen readable from camera
K.box((0, -1.05, 0.36), (1.5, 0.62, 0.06), m=P.wood('#6B3E22', '#A8693C', 2.5, 'table'), bevel=0.02)
ph = K.empty((0.0, -1.02, 0.60))
P.puff((0, -0.93, 0.44), (0.24, 0.24, 0.10), P.soft('#F3EADB', 0.5, name='dock'), crease=0.4)
K.cyl((0.42, -1.0, 0.47), 0.085, 0.17, m=P.soft('#FF5D5D', 0.25, coat=1, name='mug'), verts=40); K.cyl((0.42, -1.0, 0.553), 0.072, 0.008, m=P.soft('#3A1D0E', 0.2, name='cof'), verts=40)
P.puff((0, 0, 0.03), (0.36, 0.60, 0.05), P.soft('#111827', 0.25, coat=1, name='phone'), ph, crease=0.3)
import cairo
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 540, 940); c = cairo.Context(s)
g = cairo.LinearGradient(0, 0, 0, 940); g.add_color_stop_rgb(0, .12, .35, .95); g.add_color_stop_rgb(1, .05, .1, .35); c.set_source(g); c.paint()
c.arc(270, 270, 120, 0, 7); c.set_source_rgb(.85, .9, 1); c.fill(); c.arc(270, 235, 48, 0, 7); c.set_source_rgb(.35, .45, .7); c.fill()
c.save(); c.arc(270, 270, 120, 0, 7); c.clip(); c.arc(270, 390, 95, 0, 7); c.fill(); c.restore()
c.select_font_face('Poppins', 0, 1); c.set_source_rgb(1, 1, 1)
for t, y, z in (('Unknown', 480, 82), ('calling...', 550, 50)):
    c.set_font_size(z); e = c.text_extents(t); c.move_to(270 - e.width / 2 - e.x_bearing, y); c.show_text(t)
for x, col in ((140, (1, .23, .19)), (400, (.2, .85, .35))):
    c.new_path(); c.arc(x, 760, 82, 0, 7); c.set_source_rgb(*col); c.fill()
    c.set_source_rgb(1, 1, 1); c.new_path(); c.set_line_width(24); c.set_line_cap(1); c.arc(x, 800 if x < 200 else 760, 45 if x < 200 else 34, *( (3.6, 5.8) if x < 200 else (1.0, 3.9))); c.stroke()
s.write_to_png('/home/claude/look/call.png')
m = K.imgmat('/home/claude/look/call.png', em=1.5)
K.plane((0, 0, 0.0575), 0.32, 0.555, m, rot=(0, 0, 0), parent=ph)
pl = K.point((0, -0.72, 0.72), 5, (0.35, 0.6, 1.0))
cush = P.puff((0, -0.40, 0.645), (0.60, 0.16, 0.26), P.soft('#FFD23F', 0.9, bump=0.3, bscale=170, sheen=.6, name='cush'), rot=(0.12, 0, 0))
cam = K.Cam((0.0, -2.75, 1.42), (0, -0.25, 0.92), 32, 1.6)
def update(t):
    sh = 0.006 * math.sin(t * 90)
    buzz = t < 7
    if t < 3:      # frozen behind the cushion
        pip.pose((sh, -0.05, 0.53), mouth='wobble', gaze=(0.0, -0.45), pupil=0.72, wide=1.04, brow=(0.1, 0.30),
                 arms=((-1.0, 0, 0.25), (-1.0, 0, -0.25)), leaf=0.25)
        cush.location = (0, -0.40, 0.585)
    elif t < 7:    # it rings AGAIN
        pip.pose((sh * 2, -0.02, 0.60), mouth='scream', gaze=(0.0, -0.1), pupil=0.45, wide=1.14, brow=(0.9, 0.25),
                 arms=((0, 2.5, 0), (0, -2.5, 0)), leaf=-0.5, squash=-0.7)
        cush.location = (0.62, -0.30, 0.60); cush.rotation_euler = (0.3, 0.5, 0.4)
    else:          # phone face down, crisis over
        pip.pose((0, -0.05, 0.53), rz=0.0, mouth='grin', gaze=(0.8, 0.0), pupil=1.05, lid=0.55, brow=(0.0, -0.22),
                 arms=((-0.35, 0.2, 0), (-0.35, -0.2, 0)), leaf=0.0)
        cush.location = (0.62, -0.30, 0.60); cush.rotation_euler = (0.2, 0.3, 0.3)
    ph.location = (0, -1.02, 0.60) if buzz else (0, -1.02, 0.42)
    ph.rotation_euler = (0.95, 0.03 * math.sin(t * 80), 0.05 * math.sin(t * 70)) if buzz else (0, math.pi, 0.35)
    pl.data.energy = 5 if buzz else 0
    cam.set(loc=(0, -2.95, 1.45), look=(0, -0.25, 0.92))
K.run(update, 9.0, OUT)
