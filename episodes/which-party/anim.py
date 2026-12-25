"""Which one are you at a party? Four little scenes (2 s loops), one per call: anim.py <out> <1-4> [--preview f,f]."""
import math, os, sys
sys.path.insert(0, '/home/claude/ai-vooma/engine')
import bpy
import pip_kit as K, pip2 as P
OUT, Q = sys.argv[1], int(sys.argv[2]); N = 50; S = P.soft
sc = P.setup(world='#5B6BC0'); sc.render.resolution_x, sc.render.resolution_y = 1000, 1200; sc.render.resolution_percentage = int(os.environ.get('RES', 62))
pip = P.Pip2(); W = lambda t, k=1, ph=0: math.sin(2 * math.pi * (k * t / 2 + ph))                  # everything loops in 2 s


def lights(warm=1.0):
    P.area((1.5, -2.0, 2.3), (0, 0, .6), 78 * warm, (1.0, .86, .68), 1.1); P.area((-1.8, -1.6, 1.6), (0, 0, .6), 28, (.55, .68, 1.0), 1.6); P.area((-.6, 1.0, 2.5), (0, 0, .8), 48, (.8, .88, 1.0), .7)


def wall(col, floor, y=1.3):
    K.box((0, y, 2), (8, .1, 6), m=S(col, .85, bump=.05, bscale=200, name='wl')); K.box((0, 0, -.05), (8, 6, .1), m=S(floor, .5, coat=.2, name='fl'))


def donut(x, y, z, col, s=1.0):
    e = K.empty((x, y, z)); e.scale = (s, s, s)
    for dz, r2, c in ((0, .052, '#D99A52'), (.022, .047, col)):
        bpy.ops.mesh.primitive_torus_add(major_radius=.085, minor_radius=r2, major_segments=40, minor_segments=16); o = bpy.context.object; o.location = (0, 0, dz); o.data.materials.append(S(c, .3, coat=.5, name='dn' + c)); o.parent = e
        for p in o.data.polygons: p.use_smooth = True
    return e


if Q == 1:                                                # guards the snacks
    wall('#E8505B', '#7A2E3A'); lights(); K.box((0, -.42, .20), (2.6, .62, .40), m=S('#FFFFFF', .7, bump=.2, bscale=80, name='cloth'), bevel=.03)
    for i in range(12): K.sphere((-1.1 + i * .2, -.74, .39), .05, m=S('#FFD23F', .6, name='scal'), seg=14)
    for x, c in ((-.52, '#FF7FB0'), (-.30, '#8A4B2A'), (.36, '#7BE0D0'), (.56, '#FF7FB0')): donut(x, -.45 + .05 * (c == '#8A4B2A'), .45, c)
    donut(-.41, -.44, .54, '#FFD23F'); donut(.46, -.45, .54, '#8A4B2A'); hd = donut(0, 0, 0, '#FF7FB0', 1.25); cr = [K.sphere((0, 0, 0), .014, m=S('#D99A52', .8, name='crumb'), seg=8) for _ in range(6)]
    cols = ['#FFC93C', '#5CE07B', '#5AB0FF', '#FF6AD5']
    for i in range(12): K.sphere((-1.1 + i * .2, 1.2, 1.75 - .10 * abs(math.sin(i * .8))), .04, m=K.mat(cols[i % 4], .3, emit=8, name=f'sl{i % 4}'), seg=10)

    def upd(t):
        c = .5 + .5 * W(t, 4); pip.pose((0, .05, .16), mouth='grin' if c > .45 else 'o', gaze=(.9 * W(t, 1), -.05), pupil=.95, lid=.12, brow=(.1, -.28), arms=((-1.7, 0, .5), (-1.7, 0, -.5)), squash=.12 * W(t, 4), ry=.03 * W(t, 2), leaf=.15 * W(t, 4))
        hd.location = (0, -.42, .42 + .015 * W(t, 4)); hd.rotation_euler = (1.35, 0, 0)
        for i, o in enumerate(cr):
            u = (t * 2 + i / 6) % 1; o.location = ((-1) ** i * (.06 + .16 * u), -.48, .46 - .02 * i * u - .10 * u * u + .06 * u)
    CAM = ((0, -2.05, 1.02), (0, 0, .60), 31, 2.0)
elif Q == 2:                                              # only talks to the cat
    wall('#2A9D8F', '#6B4226'); lights(); rug = S('#F2E3C6', .95, bump=.5, bscale=120, sheen=.5, name='rug'); K.cyl((0, -.1, .01), 1.1, .03, m=rug, verts=64); cat = P.Cat((.36, -.05, .03))
    K.box((-.55, 1.2, 1.2), (.5, .05, .6), m=S('#FFFFFF', .5, name='pf')); K.box((-.55, 1.17, 1.2), (.4, .03, .5), m=S('#FFB703', .6, name='pi'))
    import cairo
    cs = cairo.ImageSurface(cairo.FORMAT_ARGB32, 256, 256); c = cairo.Context(cs); c.move_to(128, 225); c.curve_to(-40, 110, 50, -10, 128, 75); c.curve_to(206, -10, 296, 110, 128, 225); c.close_path(); c.set_source_rgb(1, .25, .40); c.fill(); cs.write_to_png('/home/claude/pip_tex2/heart.png'); hs = []
    for _ in range(4):
        e = K.empty((0, 0, 0)); K.plane((0, 0, 0), .15, .15, K.imgmat('/home/claude/pip_tex2/heart.png', alpha=True, em=.5), rot=(math.pi / 2, 0, 0), parent=e); hs.append(e)

    def upd(t):
        pip.pose((-.30, 0, .03), rz=.22, mouth='smile', gaze=(.95, -.1), pupil=1.35, lid=.18 + .1 * W(t), brow=(.5, .1), arms=((-.2, 0, 0), (-.9, -.2, .75 + .12 * W(t, 2))), squash=.06 * W(t), ry=.05 * W(t, 1), leaf=.1 * W(t, 1)); cat.pose(t); cat.root.rotation_euler = (0, .05 * W(t, 1), 0)
        for i in range(4):
            u = (t / 2 + i / 4) % 1; x = .15 + .12 * math.sin(i * 2.1 + u * 4); z = .62 + .55 * u; k = min(1, 6 * u) * min(1, 5 * (1 - u))
            hs[i].location = (x, -.2, z); hs[i].scale = (max(.01, k),) * 3; hs[i].rotation_euler = (0, .2 * math.sin(6 * u), 0)
    CAM = ((.03, -2.15, .92), (.03, 0, .46), 31, 2.0)
elif Q == 3:                                              # hides in the bathroom
    wall('#BFE8F2', '#9CC9D6'); lights(.9); tl = S('#FFFFFF', .3, coat=.5, name='grt')
    for i in range(-6, 7): K.box((i * .3, 1.24, 1.5), (.014, .02, 4), m=tl)
    for j in range(0, 9): K.box((0, 1.24, j * .3), (4, .02, .014), m=tl)
    tub = S('#FFFFFF', .15, coat=1, name='tub'); P.puff((0, -.05, .24), (1.35, .95, .46), tub, crease=.45); P.puff((0, -.05, .47), (1.42, 1.02, .07), tub, crease=.6); K.cyl((.55, .52, .72), .022, .5, m=S('#C9D3DE', .15, coat=1, name='chr')); f = K.cyl((.55, .40, .95), .022, .26, m=S('#C9D3DE', .15, coat=1, name='chr2')); f.rotation_euler = (math.pi / 2, 0, 0)
    dk = K.empty((-.44, -.46, .50)); y = S('#FFD21F', .3, coat=.6, name='dy'); P.puff((0, 0, .06), (.17, .20, .12), y, dk, lv=2); K.sphere((0, -.05, .16), .062, m=y, parent=dk, seg=20); P.puff((0, -.115, .155), (.06, .05, .025), S('#FF7A12', .4, name='bk'), dk, lv=2)
    for s in (-1, 1): K.sphere((s * .026, -.10, .178), .010, m=S('#111111', .2, name='ey'), parent=dk, seg=8)
    ph = K.empty((0, 0, 0)); P.puff((0, 0, 0), (.20, .035, .34), S('#111827', .25, coat=1, name='phn'), ph, crease=.3); gl = K.point((0, -.25, .85), 4, (.5, .75, 1.0))

    def upd(t):
        pip.pose((.02, .05, .42), mouth='flat', gaze=(.0, -.75), pupil=.9, lid=.42 if (t % 2) > .12 else 1, brow=(.0, .0), arms=((-1.6, 0, .55), (-1.6, 0, -.55)), squash=.05 * W(t), ry=.02 * W(t), leaf=.08 * W(t)); ph.location = (.02, -.36, .56 + .008 * W(t, 2)); ph.rotation_euler = (-.35, 0, 0)
        dk.rotation_euler = (0, .12 * W(t, 2), .3); gl.data.energy = 4 + 1.2 * W(t, 3)
    CAM = ((0, -2.15, 1.12), (0, 0, .72), 31, 2.0)
else:                                                     # already home
    wall('#2B2F77', '#3A2A55'); lights(.55); P.puff((0, .45, .75), (1.7, .22, .9), S('#8A5430', .5, name='hb'), crease=.5); P.puff((0, -.1, .20), (1.6, 1.4, .36), S('#F6F1FF', .9, name='mt'), crease=.3); P.puff((0, .18, .46), (.95, .42, .24), S('#FFFFFF', .95, bump=.2, name='pw'))
    bl = P.puff((0, -.42, .42), (1.55, .62, .36), S('#FF8A5B', .95, bump=.5, bscale=90, sheen=.6, name='bl')); K.sphere((-.62, 1.15, 1.62), .15, m=K.mat('#FFF1B8', .5, emit=4, name='moon'), seg=24)
    for i, (x, z) in enumerate(((.5, 1.7), (.2, 1.45), (-.2, 1.75), (.75, 1.4))): K.sphere((x, 1.2, z), .02, m=K.mat('#FFFFFF', .5, emit=5, name=f'slx{i}'), seg=8)
    zs = []
    for i in range(3):
        e = K.empty((0, 0, 0)); K.plane((0, 0, 0), .26, .26, K.imgmat(P.word_png(f'z{i}', ['Z'], w=300, h=300, ink=(1, 1, 1)), alpha=True, em=.6), rot=(math.pi / 2, 0, 0), parent=e); zs.append(e)

    def upd(t):
        pip.pose((0, 0, .47), mouth='smile', gaze=(0, 0), lid=1.0, brow=(.1, .05), arms=((-.4, 0, 0), (-.4, 0, 0)), squash=.16 * W(t), ry=.06, leaf=.1 * W(t)); bl.scale = (1, 1, 1 + .06 * W(t))
        for i, e in enumerate(zs):
            u = (t / 2 + i / 3) % 1; e.location = (.34 + .22 * u, -.15, 1.0 + .5 * u); k = (.5 + .7 * u) * min(1, 6 * u) * min(1, 5 * (1 - u)); e.scale = (max(.01, k),) * 3; e.rotation_euler = (0, .25 * math.sin(6 * u), 0)
    CAM = ((.05, -2.1, 1.22), (.05, 0, .80), 31, 2.0)
for m in bpy.data.materials:
    if m.name.startswith(('sl', 'p2hl')): m.cycles.emission_sampling = 'NONE'
cam = K.Cam(*CAM); sc.camera = cam.c; d = f'{OUT}/q{Q}'; os.makedirs(d, exist_ok=True)
fr = [int(x) for x in sys.argv[sys.argv.index('--preview') + 1].split(',')] if '--preview' in sys.argv else list(range(N))
for f in fr:
    p = f'{d}/prev_{f:02d}.png' if '--preview' in sys.argv else f'{d}/{f:02d}.png'
    if '--preview' not in sys.argv and os.path.exists(p) and os.path.getsize(p) > 0: continue
    upd(f / 25); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
