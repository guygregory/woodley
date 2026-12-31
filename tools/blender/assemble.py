"""Run inside Blender via make_scene.py. One metre per Blender unit."""
import json
import math
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from native_materials import colour_studio, painted, topography

WORK = Path(sys.argv[sys.argv.index('--')+1]).resolve()
data = json.loads((WORK/'scene.json').read_text(encoding='utf-8'))
year = data['year']
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.name = 'Woodley | ' + str(year)
scene.unit_settings.system = 'METRIC'
scene.unit_settings.scale_length = 1
scene['National Grid origin'] = [476800, 172400, 35]
scene['Model year'] = year
scene['Region'] = data['area']
scene['Weather'] = data['weather']
scene['Detail'] = data['detail']
scene['Open the map'] = 'https://woodley.guygregory.com/#year=' + str(year)


def group(name, parent=None):
    coll = bpy.data.collections.new(name)
    (parent or scene.collection).children.link(coll)
    return coll


cameras = group('01  Cameras and daylight')
landmarks = group('02  Named places')
homes = group('03  Houses and other buildings')
tracks = group('04  Transport')
greenery = group('05  Trees')
edges = group('06  Gardens and fences')
props = group('07  Street furniture')
land = group('08  Terrain')

# Each occurrence of a house or tree is editable, but mesh data is shared.
keys = {pose[0] for pose in data['instances']}
with bpy.data.libraries.load(str(ROOT/'models'/'Woodley.blend'), link=False) as (source, target):
    missing = keys-set(source.meshes)
    if missing:
        raise ValueError('Missing meshes in Woodley.blend: '+str(missing))
    target.meshes = sorted(keys)
meshes = {m.name:m for m in target.meshes}
assert set(meshes) == keys


def civil_mesh():
    coords = np.fromfile(WORK/'coordinates.raw', '<f4').reshape(-1, 3)
    if not len(coords):
        return None
    colours = np.fromfile(WORK/'colours.raw', '<f4').reshape(-1, 4)
    assert len(colours) == len(coords)
    m = bpy.data.meshes.new('Buildings, railway and bridge decks')
    m.from_pydata(coords.tolist(), [], np.arange(len(coords)).reshape((-1, 3)).tolist())
    m.update()
    colour = m.color_attributes.new(name='Colour', type='BYTE_COLOR', domain='POINT')
    colour.data.foreach_set('color', colours.ravel())
    return m


civil = civil_mesh()
atlas = colour_studio(list(meshes.values()) + ([civil] if civil else []))
surface = painted(atlas)
for mesh in meshes.values():
    mesh.materials.clear()
    mesh.materials.append(surface)
if civil:
    civil.materials.append(painted(atlas, procedural=False))
    tracks.objects.link(bpy.data.objects.new(civil.name, civil))


def which(key):
    if key in data['sources']:
        return landmarks
    if key.startswith('Oak') and key[3:4].isdigit():
        return greenery
    if key in ('Hedge', 'Fence'):
        return edges
    if key in ('Car', 'Saloon', 'Signal', 'Pier', 'Engine', 'Wagon', 'TrafficLights', 'CrossingRail', 'BusStop'):
        return tracks
    if key in ('Lamp', 'Bench', 'PlayFenceEast', 'PlayFenceWest', 'PlanterBench'):
        return props
    return homes


for key, x, y, z, a, w, d, h, r, g, b in data['instances']:
    ob = bpy.data.objects.new(key, meshes[key])
    ob.location = (x,y,z)
    ob.rotation_euler.z = a
    ob.scale = (w,d,h)
    ob.color = (r,g,b,1.)
    coll = which(key)
    coll.objects.link(ob)
    if coll == landmarks:
        record = data['sources'][key]
        ob['Record IDs'] = ' '.join(record['refs'])
        ob['BNG'] = [x+476800, y+172400]
        ob['From (display)'] = record['start']
        ob['Last year (display)'] = (record['end'] or 2028)-1
        ob['Evidence'] = 'Recorded feature' if year in record['seen'] else 'Estimated'
        ob['Location page'] = f"https://woodley.guygregory.com/#place={record['place']}&year={year}"
print(f"Assembled {len(data['instances']):,} objects sharing {len(meshes)} meshes", flush=True)

def tile(i):
    t = json.loads((WORK/f'{i}.json').read_text())
    steps = t['steps']
    label = 'BNG ' + str(t['east']+476800) + ' E ' + str(t['north']+172400) + ' N'
    size = steps+1
    grid = np.arange(size*size)
    u,v = (grid % size)/steps, (grid // size)/steps
    vertices = np.column_stack((u*200, -v*200, t['heights'])).astype('f')
    ids = np.arange(size*size).reshape((size,size))[:-1,:-1].ravel()
    faces = np.stack([ids, ids+size, ids+1, ids+1, ids+size, ids+size+1], axis=1).reshape((-1,3))
    uv = np.column_stack((u, 1.-v)).astype('f')
    mesh = bpy.data.meshes.new(label)
    mesh.from_pydata(vertices.tolist(), [], faces.tolist())
    mesh.update()
    mesh.polygons.foreach_set('use_smooth', np.ones(len(mesh.polygons), dtype=np.bool_))
    tex = mesh.uv_layers.new(name='Surface')
    tex.data.foreach_set('uv', uv[faces].ravel())
    texture = topography(WORK/f'{i}.png', label)
    mesh.materials.append(texture)
    ob = bpy.data.objects.new(label, mesh)
    ob.location = (t['east'], t['north'], 0)
    ob['NW corner (BNG)'] = [t['east']+476800, t['north']+172400]
    land.objects.link(ob)


for i in range(data['tileCount']):
    tile(i)
print(f"Packed {len(land.objects)} terrain surfaces", flush=True)

# Each marker is an independent orthographic camera. The timeline selects
# the viewpoint only, so the evidence year stays fixed throughout the file.
for frame, (label,x,y,z,span,yaw,pitch) in enumerate(data['viewpoints'],1):
    a,b = math.radians(yaw), math.radians(pitch)
    cam = bpy.data.cameras.new(label)
    cam.type = 'ORTHO'
    cam.ortho_scale = span
    cam.clip_start = 1
    cam.clip_end = 12500
    cam.passepartout_alpha = .94
    ob = bpy.data.objects.new(f'{frame:02d}  {label}',cam)
    cameras.objects.link(ob)
    ob.location = Vector((x,y,z)) + Vector((math.sin(a)*math.cos(b), -math.cos(a)*math.cos(b), math.sin(b)))*4400
    ob.rotation_euler = (math.pi*.5-b, 0, a)
    ob['Map centre (BNG)'] = [x+476800,y+172400]
    ob['View width m'] = span
    marker = scene.timeline_markers.new(label, frame=frame)
    marker.camera = ob
    if frame == 1:
        scene.camera = ob

scene.frame_start, scene.frame_end = 1, len(data['viewpoints'])
scene.frame_set(1)
scene.world = bpy.data.worlds.new('Afternoon sky')
scene.world.use_nodes = True
bg = scene.world.node_tree.nodes['Background']
bg.inputs['Color'].default_value = (.82,.89,1.,1)
bg.inputs['Strength'].default_value = .64
sun = bpy.data.lights.new('Late afternoon','SUN')
sun.energy = 3.2
sun.angle = math.radians(6.2)
sun.color = (1.0, .896, .752)
light = bpy.data.objects.new('Light from the south-west',sun)
cameras.objects.link(light)
light.location = (-118,-15,130)
light.rotation_euler = Vector((938,121,-984)).to_track_quat('-Z','Y').to_euler()
scene.render.engine = 'CYCLES'
scene.cycles.samples = 64
scene.cycles.use_denoising = False  # portable across distributions without OIDN
scene.cycles.max_bounces = 3
scene.cycles.diffuse_bounces = 1
scene.render.resolution_x = 1600
scene.render.resolution_y = 1000
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = '//renders/woodley-'
scene.view_settings.view_transform = 'Standard'
scene.view_settings.exposure = -.13
scene.render.fps = 1
scene.display.shading.color_type = 'TEXTURE'
scene.display.shading.studio_light = 'paint.sl'
scene.display.shading.show_object_outline = False
scene.display.shading.show_cavity = True
scene.display.shading.cavity_type = 'SCREEN'
scene.display.render_aa = 'FXAA'

notes = bpy.data.texts.new('Read me | Woodley through time')
notes.write(f"""WOODLEY THROUGH TIME     /     {data['area'].upper()}     /     {year}

The left and right arrow keys move between fixed cameras. Numpad 0
leaves or returns to the camera. F12 renders the current view in Cycles.
The timeline changes the camera only. To change year, rebuild the scene.

""")
for n,v in enumerate(data['viewpoints'],1):
    notes.write(f"  {n:02d}    {v[0]}\n")
notes.write("""
Scale and records
1 unit = 1 metre. Origin E 476800, N 172400, 35 m ODN.
X east, Y north, Z up. The landscape between observations is estimated.
The named buildings have source IDs in Object > Custom Properties.
Roads, garden details, vehicles and background houses are illustrative.
Instances share meshes. Make a single-user copy before changing one house.
Textures are packed. No script, external model or internet connection is required.
Studio swatches colour the solid viewport. The Cycles material uses vertex
colour and Course_metres UVs. Static terrain textures include some contact
shadows and yards. These do not follow buildings moved by hand.

https://woodley.guygregory.com/
https://github.com/guygregory/woodley/blob/main/models/evidence.md
https://github.com/guygregory/woodley/blob/main/map/NOTICE.md
https://github.com/guygregory/woodley/blob/main/research/sources.md

Geography © OpenStreetMap contributors, Open Database Licence 1.0.
https://www.openstreetmap.org/copyright
https://github.com/guygregory/woodley/tree/main/map/data
© Environment Agency copyright and/or database right 2025. All rights
reserved. LIDAR Composite under Open Government Licence v3.0.
Survey interpretations after Ordnance Survey maps reproduced with the
permission of the National Library of Scotland, CC BY 4.0.
https://maps.nls.uk/
https://creativecommons.org/licenses/by/4.0/
""")

bpy.context.view_layer.update()
for area in bpy.context.screen.areas:
    if area.type == 'VIEW_3D':
        space = area.spaces.active
        space.clip_start = .09
        space.clip_end = 15000
        space.overlay.show_overlays = False
        space.shading.type = 'SOLID'
        space.shading.light = 'STUDIO'
        space.shading.studio_light = 'paint.sl'
        space.shading.color_type = 'TEXTURE'
        space.shading.show_cavity = True
        space.shading.cavity_type = 'SCREEN'
        space.shading.show_object_outline = False
        space.shading.show_shadows = False
        space.camera = scene.camera
        view = space.region_3d
        view.view_location = Vector(data['viewpoints'][0][1:4])
        view.view_distance = data['viewpoints'][0][4]*.85
        view.view_rotation = scene.camera.rotation_euler.to_quaternion()
        view.view_perspective = 'CAMERA'
        view.view_camera_zoom = 13

assert all(im.packed_file for im in bpy.data.images if im.type == 'IMAGE')
assert all(ob.library is None for ob in scene.objects)
assert len(land.objects) == data['tileCount']
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(WORK/'assembled.blend'),compress=True)
