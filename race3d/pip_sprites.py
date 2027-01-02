"""Render Pip's commentator poses with transparent background."""
import sys; sys.path.insert(0, '/home/claude/ai-vooma/engine')
import bpy, pip_kit as K, pip2 as P
OUT = sys.argv[1]; P.setup(); S = bpy.context.scene; S.render.film_transparent = True
pip = P.Pip2(); B = dict(x=0, y=0, z=0, gx=-.45, gz=.05, br=.3, ly=.3, Ry=-.3)
pose = dict(talk1=(dict(), 'grin'), talk2=(dict(sq=.12), 'o'), idle=(dict(br=.1), 'smile'), shock1=(dict(pupil=.42, wide=1.16, br=1, ba=.3, ly=2.4, Ry=-2.4, sq=-.3), 'scream'), shock2=(dict(pupil=.42, wide=1.16, br=1, ba=.3, ly=2.1, Ry=-2.1, sq=-.1), 'wobble'), flat1=(dict(lid=.42, br=0, gx=-.2), 'flat'), flat2=(dict(lid=.42, br=0, gx=-.2, sq=.1), 'o'), cheer1=(dict(br=.9, ly=2.5, Ry=-2.5, sq=-.2, lid=1.0), 'grin'), cheer2=(dict(br=.9, ly=2.2, Ry=-2.2, sq=.05), 'grin'), worry1=(dict(ba=.35, br=.5, pupil=.7), 'wobble'), worry2=(dict(ba=.35, br=.5, pupil=.7, sq=.1), 'o'))
P.area((1.4, -2.2, 2.0), (0, 0, .35), 120, (1, .93, .85), 1.0); P.area((-1.6, -1.8, 1.2), (0, 0, .35), 62, (.8, .88, 1), 1.4); P.area((0, 1.4, 1.8), (0, 0, .4), 90, (1, .95, .9), .8)
c = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', c); bpy.context.collection.objects.link(cam); S.camera = cam; c.lens = 112; cam.location = (0, -2.9, .62); from mathutils import Vector; cam.rotation_euler = (Vector((0, 0, .40)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
S.render.resolution_x = 560; S.render.resolution_y = 560; S.render.resolution_percentage = 100; S.cycles.samples = 48; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'
for n, (d, m) in pose.items():
    P.Act(pip, [(0, .01, {**B, **d}, m)], dur=9).pose(1.0); S.render.filepath = f'{OUT}/{n}.png'; bpy.ops.render.render(write_still=True)
