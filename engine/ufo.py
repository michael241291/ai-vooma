"""Night-field set for the danger-vs-small-talk test 2: a giant flying saucer with a goofy alien, a tractor beam, a floating cow, a lamp post. Same conventions as pip2.py."""
import math, random
import bpy
import pip_kit as K, pip2 as P
from pip4_sets import torus
from pip6_sets import grad
soft = P.soft; puff = P.puff
POLE = (-.74, -.45)


def clear(col, alpha, em, name):
    """Cheap see-through glow (emission mixed with transparency): Principled with alpha cost 5 s per frame more."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); x = nt.nodes.new('ShaderNodeMixShader'); x.name = 'mx'; e = nt.nodes.new('ShaderNodeEmission'); t = nt.nodes.new('ShaderNodeBsdfTransparent')
    e.inputs['Color'].default_value = K.hexcol(col); e.inputs['Strength'].default_value = em; x.inputs[0].default_value = alpha; nt.links.new(t.outputs[0], x.inputs[1]); nt.links.new(e.outputs[0], x.inputs[2]); nt.links.new(x.outputs[0], o.inputs['Surface']); return m


def alph(m, a):
    m.node_tree.nodes['mx'].inputs[0].default_value = a


def field(seed=5):
    r = random.Random(seed); K.plane((0, 11, 4.2), 20, 13, grad('ufosky', ((0, (.10, .06, .42)), (.45, (.30, .16, .72)), (.75, (.78, .30, .78)), (1, (1, .62, .56))), 1.0))
    st = K.mat('#FFFFFF', .4, emit=5, name='starU')
    for _ in range(70):
        K.sphere((r.uniform(-4.4, 4.4), 10.6, r.uniform(3.0, 8.6)), r.uniform(.015, .045), m=st, seg=8)
    K.sphere((2.3, 10.2, 5.6), .85, m=K.mat('#FFF1C4', .6, emit=1.3, name='skynMoon'), seg=40)
    K.box((0, 4, -.05), (16, 18, .1), m=soft('#3C9A5B', .95, bump=.8, bscale=70, sheen=.4, name='fgr'))
    d = K.cyl((0, -.5, .003), 1.5, .012, m=soft('#57B870', .95, bump=.8, bscale=90, sheen=.4, name='fgr2'), verts=64); d.scale = (1, .8, 1)
    co = [soft(c, .8, name='corn%d' % i) for i, c in enumerate(('#2F8F4E', '#3FAE5C', '#7CC84B'))]; ye = soft('#FFD23F', .6, name='cornY')
    for j, y in enumerate((2.2, 2.8, 3.5)):
        for i in range(17):
            x = (i - 8) * .36 + .18 * (j % 2); h = r.uniform(.75, 1.0)
            if abs(x) < .1 and j == 0:
                continue
            K.cyl((x, y, h / 2), .035, h, m=co[0], verts=10)
            for k in range(4):
                o = K.sphere((x + .11 * (-1) ** k, y - .03, h * (.3 + .2 * k)), .17, m=co[k % 3], seg=12); o.scale = (1, .2, .22); o.rotation_euler = (0, -.7 * (-1) ** k, 0)
            K.sphere((x + .05, y - .08, h * .78), .06, m=ye, seg=12).scale = (1, 1, 2.0)
    b = K.empty((-1.75, 7.0, 0)); red = soft('#D8394A', .7, name='barn'); wh = soft('#FFF6EA', .6, name='barnw')     # barn
    K.box((0, 0, .8), (2.0, 1.4, 1.6), m=red, parent=b); o = K.cyl((0, 0, 1.6), 1.0, 1.42, m=red, parent=b, rot=(math.pi / 2, 0, 0), verts=6); o.scale = (1, .62, 1); K.box((0, -.72, .55), (.8, .05, 1.1), m=wh, parent=b); K.box((0, -.75, .55), (.66, .05, .96), m=red, parent=b); K.box((0, -.72, 1.75), (.34, .05, .34), m=K.mat('#FFD98A', .4, emit=2.4, name='skynBarn'), parent=b)
    for i in range(8):                                                                                                  # little fence
        x = -2.1 + i * .6; K.box((x, 1.7, .22), (.09, .05, .46), m=wh, bevel=.015)
    for z in (.16, .32):
        K.box((0, 1.72, z), (4.6, .035, .06), m=wh, bevel=.01)
    P.area((1.7, -2.7, 2.1), (0, 0, .6), 78, (1.0, .88, .76), 1.2); P.area((-2.0, -2.2, 1.5), (0, 0, .6), 44, (.66, .72, 1.0), 1.6); P.area((1.2, 1.3, 2.4), (0, -.3, .7), 40, (1, .62, .92), .9); P.area((0, .8, 4.2), (0, 2.6, .5), 120, (.75, .7, 1), 2.0)


def lamp_post():
    x, y = POLE; m = soft('#27305E', .3, coat=.8, name='lpost'); K.cyl((x, y, .52), .035, 1.06, m=m, verts=24); K.cyl((x, y, .05), .095, .10, m=m, verts=32); K.sphere((x, y, .12), .07, m=m, seg=20)
    K.cyl((x, y, 1.05), .075, .03, m=m, verts=24); K.sphere((x, y, 1.155), .098, m=K.mat('#FFE7A3', .3, emit=2.6, name='skynLamp'), seg=28); K.cone((x, y, 1.27), .11, .015, .08, m=m, verts=24)


class Saucer:
    """Root = centre of the disc. Alien pilot `al` (a Pip2) and a seat for Pip live inside the dome."""

    def __init__(self):
        r = self.root = K.empty((0, 0, 0)); me = soft('#C9D3F2', .22, coat=.8, name='ufo1'); me.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .35; pu = soft('#7B4DFF', .3, coat=.9, name='ufo2'); dk = soft('#3A2A86', .4, coat=.5, name='ufo3')
        for z, s, m in ((0, (1.12, 1.0, .20), me), (-.09, (.86, .78, .22), pu), (.09, (.80, .72, .16), pu)):
            K.sphere((0, 0, z), 1, m=m, parent=r, seg=72).scale = s
        torus((0, 0, 0), 1.10, .045, dk, parent=r, scale=(1, .895, 1)); torus((0, 0, .17), .66, .045, me, parent=r, scale=(1, .9, 1)); torus((0, 0, -.27), .44, .05, me, parent=r, scale=(1, .9, 1)); K.cyl((0, 0, -.285), .42, .03, m=K.mat('#C8FF9A', .3, emit=3.2, name='skynPort'), parent=r, verts=48)
        self.b = []
        for i in range(14):
            a = (i + .5) / 14 * 6.283; m = K.mat('#FFD23F', .3, emit=1, name='slu%d' % i); K.sphere((.985 * math.cos(a), .88 * math.sin(a), -.075), .062, m=m, parent=r, seg=18); self.b.append(m)
        self.gl = K.sphere((0, 0, .14), .70, m=clear('#CFF6FF', .07, .9, 'skyndome'), parent=r, seg=48); self.gl.scale = (1, .9, 1.12);
        import bmesh
        bm = bmesh.new(); bm.from_mesh(self.gl.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_inner=True); bm.to_mesh(self.gl.data); bm.free()
        h = K.sphere((-.635, -.15, .40), .04, m=K.mat('#FFFFFF', .3, emit=2, name='slh'), parent=r, seg=14); h.scale = (.7, .3, 2.2); h.rotation_euler = (0, .6, 0)
        self.al = a = P.Pip2(col='#56D64A', dark='#36A93B', leaf=False, iris='#3A1466'); a.root.parent = r; lim = soft('#56D64A', .4, coat=.4, name='ant'); pk = K.mat('#FF5AB4', .3, emit=1.3, name='slp')
        for sx in (-1, 1):
            o = K.cyl((sx * .15, 0, .68), .018, .20, m=lim, parent=a.root, rot=(0, sx * .35, 0), verts=12); K.sphere((sx * .19, 0, .79), .055, m=pk, parent=a.root, seg=18)
        for x, y, z, s in ((-.24, -.20, .50, .035), (.25, -.18, .17, .03), (-.2, -.235, .14, .022), (.0, -.2, .575, .03)):
            K.sphere((x, y, z), s, m=soft('#8CF57C', .4, name='spt'), parent=a.root, seg=14).scale = (1, .35, 1)

    def pose(self, loc, t, rx=0.0, ry=0.0, sp=5.0, panic=False):
        self.root.location = loc; self.root.rotation_euler = (rx, ry, 0)
        for i, m in enumerate(self.b):
            on = (i + int(t * sp)) % 2 == 0; c = ('#FF3B5C' if panic else '#FFD23F') if on else '#38D9FF'; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = K.hexcol(c); b.inputs['Base Color'].default_value = K.hexcol(c); b.inputs['Emission Strength'].default_value = 1.9 if on else .7


class Beam:
    """Green tractor beam between the saucer port and the ground: soft cones, rings and straw rushing upward."""

    def __init__(self, seed=4):
        self.m = [clear('#7CFF6B', .2, .9, 'skynbm1'), clear('#D6FFB0', .12, 1.0, 'skynbm2')]; self.c = []
        for m, r0, r1 in ((self.m[0], .60, .40), (self.m[1], .38, .24)):
            bpy.ops.mesh.primitive_cone_add(radius1=r0, radius2=r1, depth=1, vertices=64, end_fill_type='NOTHING'); o = bpy.context.object; o.data.materials.append(m); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; self.c.append(o)
        self.rm = clear('#EDFFD0', .55, 1.5, 'skynbm3'); self.r = [torus((0, 0, 0), .55, .012, self.rm, scale=(1, 1, 1)) for _ in range(5)]; rd = random.Random(seed); cs = [soft(c, .7, name='str' + c) for c in ('#FFD86B', '#8CF58C', '#FFF3B0')]; self.p = []
        for i in range(26):
            o = puff((0, 0, 0), (.022, .022, rd.uniform(.05, .11)), cs[i % 3], lv=2); self.p.append((o, rd.uniform(0, 6.28), rd.uniform(.15, .52), rd.random(), rd.uniform(.8, 1.5), rd.uniform(-6, 6)))
        self.l = K.point((0, 0, 0), 0, (.5, 1, .42)); self.l.data.shadow_soft_size = .25; self.g = K.point((0, 0, 0), 0, (.5, 1, .42)); self.g.data.shadow_soft_size = .2

    def pose(self, x, y, top, t, k=1.0, sp=1.0):
        """k = strength 0..1.  t is a clock that may run slower than real time."""
        on = k > .02; alph(self.m[0], .34 * k); alph(self.m[1], .22 * k); alph(self.rm, .25 + .5 * k)
        for o in self.c:
            K.show(o, on); o.location = (x, y, top / 2); o.scale = (1, 1, top)
        for i, o in enumerate(self.r):
            u = (i / 5 + t * .55 * sp) % 1; s = 1.09 - .36 * u; K.show(o, on); o.location = (x, y, top * u); o.scale = (s, s, 1)
        for o, a, r, ph, v, w in self.p:
            u = (ph + t * v * .7 * sp) % 1; q = min(1, u / .08, (1 - u) / .08); K.show(o, on and k > .3); rr = r * (1.05 - .4 * u); o.location = (x + rr * math.cos(a + t), y + rr * math.sin(a + t), top * u); o.rotation_euler = (w * t, a, w * t * .6); o.scale = (q, q, q)
        self.l.location = (x, y - .25, top - .12); self.l.data.energy = 16 * k; self.g.location = (x + .2, y - .5, .10); self.g.data.energy = 5 * k


def cow():
    """Front-facing toy cow with a completely calm face, about .5 wide."""
    e = K.empty((0, 0, 0)); w = soft('#FFFFFF', .5, coat=.3, name='cw'); k = soft('#2B2433', .5, name='ck'); p = soft('#FF9EB5', .45, coat=.3, name='cp'); g = soft('#F2D9A0', .5, name='cg')
    puff((0, .12, .30), (.44, .56, .36), w, e); puff((0, -.20, .44), (.32, .24, .30), w, e); puff((0, -.33, .37), (.27, .11, .15), p, e, lv=2)
    for sx in (-1, 1):
        K.sphere((sx * .055, -.39, .385), .016, m=k, parent=e, seg=10); q = K.sphere((sx * .085, -.325, .505), .043, m=K.mat('#FFFFFF', .2, name='ce'), parent=e, seg=18); q.scale = (1, .45, 1.1); K.sphere((sx * .085, -.346, .498), .021, m=k, parent=e, seg=12).scale = (1, .4, 1)
        puff((sx * .085, -.345, .538), (.10, .03, .035), w, e, lv=2); puff((sx * .22, -.17, .52), (.15, .06, .09), k if sx < 0 else w, e, lv=2, rot=(0, sx * .35, 0)); o = K.cone((sx * .11, -.18, .62), .032, .006, .10, m=g, parent=e, verts=14); o.rotation_euler = (0, sx * .3, 0)
        for y in (-.06, .30):
            K.cyl((sx * .14, y, .08), .055, .20, m=w, parent=e, verts=20); K.cyl((sx * .14, y, -.01), .058, .05, m=k, parent=e, verts=20)
    for x, y, z, s in ((.18, .0, .40, .11), (-.19, .2, .33, .12), (.05, .1, .47, .10)):
        K.sphere((x, y, z), s, m=k, parent=e, seg=18).scale = (.55, 1, .7)
    return e


def laptop(parent, loc):
    e = K.empty(loc, parent); m = soft('#DDE3EE', .3, coat=.6, name='lap'); K.box((0, 0, 0), (.30, .18, .018), m=m, parent=e, bevel=.006); s = K.empty((0, -.09, .01), e); s.rotation_euler = (.45, 0, 0); K.box((0, 0, .07), (.30, .016, .14), m=m, parent=s, bevel=.006); K.sphere((0, -.011, .075), .024, m=K.mat('#FF8A3D', .3, emit=.8, name='lapl'), parent=s, seg=14).scale = (1, .2, 1); return e


def tie(ch, col='#FF4D5E'):
    m = soft(col, .45, coat=.3, name='tie'); puff((0, -.275, .125), (.06, .03, .05), m, ch.root, lv=2); o = puff((0, -.285, .055), (.085, .03, .12), m, ch.root, lv=2)


def side_hair(ch, col='#3A2317'):
    """Neat side parting: a rounded cap plus a swoop."""
    m = soft(col, .55, bump=.35, bscale=40, sheen=.4, name='sh'); h = K.empty((0, 0, 0), ch.root); K.sphere((0, .05, .545), 1, m=m, parent=h, seg=40).scale = (.325, .255, .125)
    for x, z, a, sx in ((.13, .615, .28, .20), (.0, .640, .05, .19), (-.13, .625, -.25, .17), (-.235, .575, -.75, .11)):
        o = K.sphere((x, -.10, z), 1, m=m, parent=h, seg=24); o.scale = (sx, .15, .062); o.rotation_euler = (.25, a, 0)
