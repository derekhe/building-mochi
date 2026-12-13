"""Blender 5.2 -b --factory-startup -P build.py -- [draft|final] [camera numbers]"""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from campus_site import *
from planting import planting
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
draft='draft' in args
def lighting():
    scene.world=bpy.data.worlds.new('蜀中 · 薄云晴日');w=scene.world;w.use_nodes=True
    nodes=w.node_tree.nodes;links=w.node_tree.links
    sky=nodes.new('ShaderNodeTexSky');sky.location=(-620,0)
    sky.sun_elevation=radians(43);sky.sun_rotation=radians(62);sky.sun_disc=False
    sky.air_density=1
    b=nodes.get('Background');links.new(sky.outputs[0],b.inputs[0]);b.inputs[1].default_value=.255
    sun=bpy.data.lights.new('午后阳光','SUN');sun.energy=3.68;sun.angle=.094;sun.color=(1,.873,.698)
    o=bpy.data.objects.new('斜阳',sun);col('00  镜头与光照').objects.link(o);o.location=(40,-30,65)
    o.rotation_euler=Vector((-.72,.42,-.94)).to_track_quat('-Z','Y').to_euler()
    scene.render.engine='CYCLES'
    cp=bpy.context.preferences.addons['cycles'].preferences
    try:
        cp.compute_device_type='OPTIX';cp.refresh_devices()
        for d in cp.devices:d.use=d.type=='OPTIX'
        if any(d.use for d in cp.devices):scene.cycles.device='GPU'
    except Exception:pass
    scene.cycles.samples=5 if draft else 36
    scene.cycles.use_denoising=True;scene.cycles.max_bounces=5;scene.cycles.diffuse_bounces=2
    scene.cycles.adaptive_threshold=.018
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format='PNG'
    scene.render.image_settings.color_mode='RGB'
    scene.view_settings.view_transform='AgX'
    scene.view_settings.look='AgX - Medium High Contrast'
    scene.view_settings.exposure=.21
    scene.render.resolution_x=960 if draft else 2240
    scene.render.resolution_y=600 if draft else 1400
def cam(name,p,q,l,shift=0):
    d=bpy.data.cameras.new(name);d.lens=l;d.clip_end=1800;d.shift_y=shift
    c=bpy.data.objects.new(name,d);col('00  镜头与光照').objects.link(c)
    c.location=p;c.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    return c
site();sportsfield();architecture();gate();pavilion();planting()
lighting()
cameras=[
cam('01  全校鸟瞰',(94,-150,183),(6,55,3),45),
cam('02  盛安街校门',(14.2,-10.1,1.84),(3.62,1.92,2.87),25,.084),
cam('03  子云亭',(-10.66,57.4,1.92),(-25.2,53.99,2.52),29,.039),
cam('04  从操场看教学楼',(49,82,13),(-14,52,5),26),
cam('05  总平面',(7,59,240),(7,59,0),38),
cam('06  西连廊门楼',(7.16,86.25,1.78),(-6,86.25,4.25),13.3,.09),
cam('07  南向教学楼与阳台',(-7.12,95.49,12.61),(-23.4,74.63,9.45),24)]
cameras[4].data.type='ORTHO';cameras[4].data.ortho_scale=211
cameras[4].rotation_euler=(0,0,pi)
scene.camera=cameras[0]
for a in bpy.context.screen.areas:
    if a.type=='VIEW_3D':
        v=a.spaces.active;v.overlay.show_overlays=False;v.clip_end=2000;v.shading.color_type='MATERIAL';v.shading.light='STUDIO';v.shading.show_cavity=True;v.shading.cavity_type='WORLD'
        r=v.region_3d;r.view_distance=173;r.view_location=(6,56,6);r.view_rotation=cameras[0].rotation_euler.to_quaternion();r.view_perspective='CAMERA'
scene.render.filepath='//Campus.png'
scene['方向']='X 向西，Y 向南。05 总平面为北向上。'
scene['性质']='依据公开照片和历史影像的校园外观近似复原'
for i,c in enumerate(cameras):
    marker=scene.timeline_markers.new(c.name,frame=1+i*40)
    marker.camera=c
scene.frame_end=280
scene.frame_set(1)
bpy.context.preferences.filepaths.save_version=0
for f in list(bpy.data.fonts):
    if f.filepath and not f.filepath.startswith("<"):bpy.data.fonts.remove(f,do_unlink=True)
if (ROOT/'README.md').exists():bpy.data.texts.new('说明 · 参考资料').write((ROOT/'README.md').read_text(encoding='utf8'))
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/('draft.blend' if draft else '成都墨池书院小学.blend')),compress=True)
if 'draft' in args or 'final' in args:
    for i,camobj in enumerate(cameras,1):
        if any(v.isdigit() for v in args) and str(i) not in args:continue
        scene.frame_set(1+(i-1)*40)
        scene.camera=camobj
        scene.render.filepath=str(ROOT/(('test' if draft else 'Mochi_')+str(i)+'.png'))
        bpy.ops.render.render(write_still=True)


