"""Open-sea set for the danger-vs-small-talk test: animated water, sky, clouds, island, a big cartoon shark, swim rings."""
import math, os, random
import bpy, bmesh
import cairo
import numpy as np
import pip_kit as K, pip2 as P
from pip4_sets import torus
soft = P.soft; puff = P.puff


def wave(x, y, t):
    """Water height; the pattern travels away from the camera so the swimmers seem to rush toward us."""
    return 0.050 * np.sin(1.7 * y - 5.2 * t + 0.6 * x) + 0.028 * np.sin(3.1 * x + 1.9 * y - 4.1 * t) + 0.020 * np.sin(5.3 * y - 2.2 * x - 7.0 * t) + 0.012 * np.sin(8.1 * x + 6.2 * y - 6.0 * t)


def sky_png():
    os.makedirs(P.TEX2, exist_ok=True); p = P.TEX2 + '/sky.png'; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 64, 1024); c = cairo.Context(s); g = cairo.LinearGradient(0, 0, 0, 1024)
    for a, col in ((0, (.10, .42, .88)), (.55, (.28, .68, .97)), (.85, (.70, .90, 1)), (1, (1, .95, .82))):
        g.add_color_stop_rgb(a, *col)
    c.set_source(g); c.paint(); s.write_to_png(p); return p


class Sea:
    def __init__(self, nx=90, ny=170):
        xs = np.linspace(-1, 1, nx); ys = np.linspace(0, 1, ny) ** 1.9; self.X = np.empty((ny, nx)); self.Y = np.empty((ny, nx))
        for j, v in enumerate(ys):
            y = -3.1 + 15 * v; self.Y[j] = y; self.X[j] = xs * (1.9 + 0.55 * (y + 3.1))
        vs = [(float(self.X[j, i]), float(self.Y[j, i]), 0.0) for j in range(ny) for i in range(nx)]; fs = [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]
        me = bpy.data.meshes.new('sea'); me.from_pydata(vs, [], fs); me.polygons.foreach_set('use_smooth', [True] * len(fs)); self.me = me; o = bpy.data.objects.new('sea', me); bpy.context.collection.objects.link(o)
        m = bpy.data.materials.new('water'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 0.10; b.inputs['Coat Weight'].default_value = 0.6
        ge = nt.nodes.new('ShaderNodeNewGeometry'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = -0.10; mr.inputs['From Max'].default_value = 0.10
        r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = K.hexcol('#0467A8'); r.color_ramp.elements[1].color = K.hexcol('#7BF0E2'); e = r.color_ramp.elements.new(0.55); e.color = K.hexcol('#0FA9C9')
        nt.links.new(ge.outputs['Position'], sp.inputs['Vector']); nt.links.new(sp.outputs['Z'], mr.inputs['Value']); nt.links.new(mr.outputs['Result'], r.inputs['Fac']); nt.links.new(r.outputs['Color'], b.inputs['Base Color']); me.materials.append(m)
        self.co = np.empty((ny * nx, 3), np.float32); self.co[:, 0] = self.X.ravel(); self.co[:, 1] = self.Y.ravel()
        # sky, clouds, island
        sk = K.imgmat(sky_png(), em=1.0); sk.name = 'skyn_sea'; nb = sk.node_tree.nodes['Principled BSDF']; sk.node_tree.links.remove(nb.inputs['Base Color'].links[0]); nb.inputs['Base Color'].default_value = (0, 0, 0, 1); nb.inputs['Specular IOR Level'].default_value = 0; K.plane((0, 13.5, 4.6), 34, 11, sk)
        cl = soft('#FFFFFF', 0.9, name='cloud'); rd = random.Random(7)
        for cx, cz, s in ((-3.2, 3.9, 1.0), (3.0, 5.0, 1.25), (-1.2, 6.4, 0.8), (4.4, 3.0, 0.7)):
            for i in range(7):
                q = K.sphere((cx + (i - 3) * 0.42 * s, 12 + rd.uniform(-.2, .2), cz + rd.uniform(0, .25) * s + 0.28 * s * (1 - abs(i - 3) / 3)), s * rd.uniform(.36, .55), m=cl, seg=20); q.scale = (1.1, .6, .85)
        sand = soft('#FFE0A0', 0.9, name='sand'); q = K.sphere((-3.0, 10.5, -0.1), 1.15, m=sand, seg=32); q.scale = (1.5, 1, .38); gr = soft('#2FB457', 0.6, name='palm'); tr = P.wood('#7A4A26', '#B87945', 3, 'trunk')
        K.cyl((-3.0, 10.4, 0.95), 0.09, 1.5, m=tr, rot=(0, .16, 0))
        for i in range(7):
            a = i / 7 * 6.283; q = K.sphere((-2.86 + .48 * math.cos(a), 10.4 + .3 * math.sin(a), 1.66 - .05 * (i % 2)), 0.5, m=gr, seg=16); q.scale = (1, .28, .16); q.rotation_euler = (0, .45 * math.cos(a), a)
        bpy.ops.object.light_add(type='SUN', location=(3, -4, 6)); su = bpy.context.object; su.data.energy = 3.1; su.data.angle = 0.06; su.data.color = (1, .95, .84); su.rotation_euler = (math.radians(42), math.radians(26), 0)
        P.area((-1.8, -3.4, 2.2), (0, 0, .6), 46, (.75, .9, 1), 2.0)
        fo = soft('#FFFFFF', 0.8, name='foam'); self.f = []
        for i in range(70):                                          # foam flecks drifting away from the camera
            q = K.sphere((0, 0, 0), 1.0, m=fo, seg=10); self.f.append((q, rd.uniform(-1.6, 1.6), rd.random(), rd.uniform(.016, .045), rd.uniform(.75, 1.15)))

    def pose(self, t, speed=1.0):
        self.co[:, 2] = wave(self.X, self.Y, t).ravel(); self.me.vertices.foreach_set('co', self.co.ravel()); self.me.update()
        for q, x, ph, r, v in self.f:
            y = -2.4 + 6.0 * ((ph + t * v * .42) % 1); q.location = (x, y, float(wave(x, y, t)) + .004); q.scale = (r * 1.5, r * 1.5, r * .35)


def half(rx, ry, rz, up, mout, mlip, min_, parent, loc, lip=0.16):
    """Half ellipsoid with a mouth-coloured flat side; snout narrows toward -y."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=72, ring_count=40); o = bpy.context.object; bm = bmesh.new(); bm.from_mesh(o.data)
    g = bm.verts[:] + bm.edges[:] + bm.faces[:]; r = bmesh.ops.bisect_plane(bm, geom=g, plane_co=(0, 0, 0), plane_no=(0, 0, 1 if up else -1), clear_inner=True); ed = [e for e in bm.edges if e.is_boundary]; c = bmesh.ops.contextual_create(bm, geom=ed)
    cap = set(c['faces'])
    for f in bm.faces:
        z = abs(f.calc_center_median().z); f.smooth = f not in cap; f.material_index = 2 if f in cap else 1 if z < lip else 0
    for v in bm.verts:
        k = 1 - .20 * max(0, -v.co.y) ** 1.5; v.co.x *= rx * k; v.co.y *= ry; v.co.z *= rz * (1 - .16 * max(0, -v.co.y))
    bm.to_mesh(o.data); bm.free()
    for m in (mout, mlip, min_):
        o.data.materials.append(m)
    o.parent = parent; o.location = loc; return o


class Shark:
    """Root on the water line, faces the camera (-y). pose(loc, up, low, gaze, pupil, lid, brow, ...)."""
    HY, HZ = 0.95, 0.36

    def __init__(self, s=1.0):
        self.s = s; r = self.root = K.empty((0, 0, 0)); blue = soft('#4C7DB8', 0.35, coat=.5, name='shk'); wh = soft('#F4F8FF', 0.4, coat=.4, name='shkw'); red = soft('#E8506B', 0.45, coat=.6, name='gum'); dk = soft('#5A0E24', 0.7, name='throat'); th = soft('#FFFFFF', 0.15, coat=1, name='tooth')
        self.u = K.empty((0, self.HY, self.HZ), r); self.l = K.empty((0, self.HY, self.HZ), r)
        half(.98, 1.32, .78, True, blue, wh, red, self.u, (0, -.58, 0)); half(.90, 1.24, .46, False, wh, wh, red, self.l, (0, -.55, 0))
        q = K.sphere((0, self.HY + .05, self.HZ), .62, m=dk, parent=r, seg=32); q.scale = (1.30, .42, .95)
        q = puff((0, -.72, .045), (.80, 1.15, .20), soft('#FF8FA3', 0.4, coat=.6, name='tongue'), self.l); self.tongue = q
        for i in range(15):
            a = math.radians(192 + 156 * i / 14); ny = math.sin(a); k = 1 - .20 * max(0, -ny) ** 1.5; x = .88 * .98 * k * math.cos(a); y = -.58 + .90 * 1.32 * ny; b = .10 if i % 2 else .125
            K.cone((x, y, -b * .9), .078, .006, b * 2.0, m=th, verts=20, parent=self.u, rot=(math.pi, 0, 0))
            x = .87 * .90 * k * math.cos(a + .06); y = -.55 + .88 * 1.24 * math.sin(a + .06); K.cone((x, y, b * .75), .066, .006, b * 1.7, m=th, verts=20, parent=self.l)
        q = K.sphere((0, 2.35, .12), 1, m=blue, parent=r, seg=48); q.scale = (.93, 1.35, .74); q = K.cone((0, 1.75, 1.05), .55, .03, 1.15, m=blue, parent=r, verts=40, rot=(-.35, 0, 0)); q.scale = (.34, 1, 1)
        for sx in (-1, 1):
            K.sphere((sx * .17, -1.77, .30), .035, m=soft('#1E3557', .6, name='nost'), parent=self.u, seg=12).scale = (1, .5, 1)
        p = P.Pip2(leaf=False, iris='#2B2B38', dark='#3C679C'); keep = set()
        for e in p.eyes:
            stack = [e['root']]
            while stack:
                o = stack.pop(); keep.add(o); stack += list(o.children)
        kill = [o for o in [p.root] + list(p.root.children_recursive) if o not in keep]
        for e in p.eyes:
            e['root'].parent = None
        for o in kill:
            bpy.data.objects.remove(o, do_unlink=True)
        self.e = []
        for e in p.eyes:
            h = K.empty((0, 0, 0), r); e['root'].parent = h; e['root'].location = (0, 0, 0); self.e.append((h, e))
            for o in e['brow'].children:
                o.data.materials[0] = soft('#1E3557', .5, name='shkb')

    def pose(self, loc, up=.6, low=.25, gz=(0, 0), pupil=1.0, lid=0.0, brow=(0, 0), rx=0.0, ry=0.0, rz=0.0, wide=1.0, sq=0.0):
        s = self.s; self.root.location = loc; self.root.rotation_euler = (rx, ry, rz); self.root.scale = (s * (1 + .1 * sq), s, s * (1 - .12 * sq)); self.u.rotation_euler = (-up, 0, 0); self.l.rotation_euler = (low, 0, 0)
        for h, e in self.e:
            sx = e['sx']; y, z = -.98, .62; c, d = math.cos(-up), math.sin(-up); h.location = (sx * .42, self.HY + y * c - z * d - .08 - .34 * min(1, up / .6), self.HZ + y * d + z * c + .02 + .34 * min(1, up / .6)); h.rotation_euler = (-.30 * up, 0, sx * .12); h.scale = (2.15 * wide, 2.15, 2.15 * wide)
            e['gaze'].location = (gz[0] * .04, .012 * abs(gz[0]), gz[1] * .045); e['gaze'].rotation_euler = (-gz[1] * .35, 0, gz[0] * .45); e['iris'].scale = (pupil, .42, 1.05 * pupil); e['pupil'].scale = (pupil, .42, 1.05 * pupil)
            e['lid'].rotation_euler = (-1.15 + 1.75 * lid, 0, 0); e['brow'].location = (0, -.075, .118 + .028 * brow[0]); e['brow'].rotation_euler = (0, sx * brow[1], 0)


def donut_ring(ch, col='#FF7FB2', dough='#F2B66B', z=.03, R=.40, r=.115, spr=True):
    e = K.empty((0, 0, z), ch.root); torus((0, 0, 0), R, r, soft(dough, .6, name='dgh' + dough), parent=e, scale=(1, .88, 1)); torus((0, 0, .030), R, r * .98, soft(col, .25, coat=.9, name='ice' + col), parent=e, scale=(1, .88, .86)); rd = random.Random(2)
    if spr:
        for i in range(34):
            a = rd.uniform(0, 6.28); b = rd.uniform(.35, 2.3); q = R + r * 1.0 * math.cos(b); o = K.cyl((q * math.cos(a), .88 * q * math.sin(a), .035 + r * .86 * math.sin(b)), .010, .050, m=soft(('#FFF3B0', '#5AD1FF', '#FFFFFF', '#8CF58C')[i % 4], .4, name='spr%d' % (i % 4)), parent=e, verts=8); o.rotation_euler = (rd.uniform(1.0, 2.0), 0, rd.uniform(0, 3))
    return e


def splash_ring(n=16, seed=1):
    rd = random.Random(seed); m = soft('#FFFFFF', .8, name='foam'); return [(K.sphere((0, 0, 0), 1, m=m, seg=12), i / n * 6.283 + rd.uniform(-.1, .1), rd.uniform(.7, 1.25), rd.random()) for i in range(n)]


def pose_ring(ring, x, y, t, rx=.56, ry=.48, r=.055, on=True):
    for q, a, k, ph in ring:
        K.show(q, on); px, py = x + rx * math.cos(a), y + ry * math.sin(a); s = r * k * (1 + .35 * math.sin(t * 9 + ph * 6.28)); q.location = (px, py, float(wave(px, py, t)) + .01); q.scale = (s * 1.3, s * 1.3, s * .8)
