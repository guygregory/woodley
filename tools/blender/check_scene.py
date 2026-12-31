"""Open an assembled file in Blender and verify source, camera and packing invariants."""
import json
import math
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

ROOT = Path(__file__).resolve().parents[2]
scene = bpy.context.scene
inventory = json.loads((ROOT/'map/models/inventory.json').read_text())
year = scene['Model year']
assert scene.unit_settings.system == 'METRIC' and scene.unit_settings.scale_length == 1
assert list(scene['National Grid origin']) == inventory['origin']
assert all(o.library is None for o in scene.objects)
assert all(i.packed_file for i in bpy.data.images if i.type == 'IMAGE')
land = bpy.data.collections['08  Terrain']
extents = [(int(o['NW corner (BNG)'][0]), int(o['NW corner (BNG)'][1])) for o in land.objects]
west, east = min(p[0] for p in extents), max(p[0] for p in extents)+200
south, north = min(p[1] for p in extents)-200, max(p[1] for p in extents)
assert len(land.objects) == len(set(extents)) == (east-west)*(north-south)//40000
for o in land.objects:
    assert all(abs(v-200)<.01 for v in o.dimensions[:2])
    assert o.active_material.node_tree.nodes.active.image.packed_file
named = bpy.data.collections['02  Named places']
expected = set()
for site in inventory['sites']:
    e,n = site['xy']
    if site['start']<=year<(site['end'] or 2028) and west<=e+476000<east and south<=n+172000<north:
        expected.add(site['model'])
assert set(named.objects.keys()) == expected
for ob in named.objects:
    assert ob['Record IDs']
    assert abs(ob.location.x+476800-ob['BNG'][0])<.001
    assert abs(ob.location.y+172400-ob['BNG'][1])<.001
    assert ob.data.uv_layers.active.name == 'Studio swatches'
    assert ob.active_material.node_tree.nodes.active.image.packed_file
    dimensions = inventory['dimensions'][ob.name]
    bounds = list(zip(*ob.bound_box))
    assert all(abs(max(values)-min(values)-w)<.003 for values,w in zip(bounds,dimensions))
if 'WestGarages' in expected:
    # Sample the actual mesh across the full depth of every bay. A fall,
    # a ridge or a gap between strips would contradict the local roof view.
    court = json.loads((ROOT/'map/data/rivermead-green.json').read_text())['groups']['WestGarages']
    u0,v0,z0 = court['origin']
    garage = named.objects['WestGarages']
    for u,v,angle,level,kind,w,d,h,count in court['plots']:
        assert abs(angle)==90 and kind=='lockups'
        for j in range(count):
            y = v-v0 + w*((j+.5)/count-.5)
            for offset in [-.42,0,.42]:
                start = Vector((u-u0+d*offset,y,5))
                hit,point,normal,_ = garage.ray_cast(start,Vector((0,0,-1)))
                assert hit and normal.z>.999 and abs(point.z-(level-z0+h-.025))<.015, (j,point)
# Viewport swatches are constant across each face, including leaves.
for mesh in bpy.data.meshes:
    if 'Studio swatches' in mesh.uv_layers:
        swatch = mesh.uv_layers['Studio swatches'].data
        coords = np.empty((len(swatch),2),dtype=np.float32)
        starts = np.empty(len(mesh.polygons),dtype=np.int32)
        swatch.foreach_get('uv',coords.ravel())
        mesh.polygons.foreach_get('loop_start',starts)
        # Every change in coordinates must coincide with a face boundary.
        changed = np.any(coords[1:] != coords[:-1],axis=1)
        changed[starts[1:]-1] = False
        assert not changed.any(), mesh.name
assert len(scene.timeline_markers) == scene.frame_end
comparisons = {}
for item in json.loads((ROOT/'research/data/scenes.json').read_text()):
    def inside(coords):
        return west <= coords[0]+476000 < east and south <= coords[1]+172000 < north
    if (year in item['years'] and all(inside(item['camera'][k]) for k in ['eye','look']) and
            (str(year) not in item.get('water',{}) or scene['Weather']=='flood')):
        comparisons[item['id']] = item
light = next(o for o in scene.objects if o.type=='LIGHT' and o.data.type=='SUN')
assert scene.render.resolution_x * 900 == scene.render.resolution_y * 1485
for marker in scene.timeline_markers:
    scene.frame_set(marker.frame)
    ob = marker.camera
    assert ob == scene.camera
    x,y=ob['Map centre (BNG)']
    assert west<=x<east and south<=y<north
    sun = [-817,999,533]
    if ob.data.type=='ORTHO':
        assert abs(ob.data.ortho_scale-ob['View width m'])<.001
        center = ob.matrix_world @ Vector((0.,0.,-4400.))
    else:
        assert ob.data.type=='PERSP'
        rec = comparisons.pop(ob['Comparison'])
        assert ob['View on the map'].endswith('#scene='+rec['id'])
        assert ob['Records'] == ', '.join(rec['refs'])
        lens = rec['camera']
        sun = lens.get('light',sun)
        assert abs(math.degrees(ob.data.angle_x)-lens['fov']) < .001
        def local(p):
            return Vector((p[0]-800,p[1]-400,p[2]))
        assert (ob.location-local(lens['eye'])).length<.001
        center = local(lens['look'])
        assert ob.data.clip_start<(center-ob.location).length<ob.data.clip_end
    assert abs(center.x+476800-x)<.003 and abs(center.y+172400-y)<.003
    aim = light.matrix_world.to_quaternion() @ Vector((0,0,1))
    assert aim.dot(Vector((sun[0],-sun[2],sun[1])).normalized())>.99999
    point = world_to_camera_view(scene, ob, center)
    assert max(abs(point.x-.5),abs(point.y-.5))<.001
assert not comparisons, comparisons.keys()
print(scene.name,len(scene.objects),'objects,',len(named.objects),'landmarks,',len(extents),'tiles,',
      len(scene.timeline_markers),'verified cameras. All images embedded.')
