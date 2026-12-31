"""Open an assembled file in Blender and verify source, camera and packing invariants."""
import json
from pathlib import Path

import bpy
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
    if site['start']<=year<(site['end'] or 2027) and west<=e+476000<east and south<=n+172000<north:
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
# Viewport swatches are constant across each face, including leaves.
for mesh in bpy.data.meshes:
    if 'Studio swatches' in mesh.uv_layers:
        swatch = mesh.uv_layers['Studio swatches'].data
        for polygon in mesh.polygons:
            assert len({tuple(swatch[i].uv) for i in polygon.loop_indices}) == 1
assert len(scene.timeline_markers) == scene.frame_end
for marker in scene.timeline_markers:
    scene.frame_set(marker.frame)
    ob = marker.camera
    assert ob == scene.camera and ob.data.type=='ORTHO'
    x,y=ob['Map centre (BNG)']
    assert west<=x<east and south<=y<north
    assert abs(ob.data.ortho_scale-ob['View width m'])<.001
    center = ob.matrix_world @ Vector((0.,0.,-4400.))
    assert abs(center.x+476800-x)<.003 and abs(center.y+172400-y)<.003
    point = world_to_camera_view(scene, ob, center)
    assert max(abs(point.x-.5),abs(point.y-.5))<.001
print(scene.name,len(scene.objects),'objects,',len(named.objects),'landmarks,',len(extents),'tiles,',
      len(scene.timeline_markers),'verified cameras. All images embedded.')
