"""Run using blender --background --factory-startup --python tools/blender/build.py."""
from pathlib import Path
import gzip
import math
import json
import sys
import struct
import bpy
sys.path.insert(0,str(Path(__file__).resolve().parent))
import catalogue
from masonry import Builder
from streets import DIM

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'map'/'models'
CACHE=ROOT/'.terrain-cache'
CACHE.mkdir(exist_ok=True)
MODEL=ROOT/'models'/'Woodley.blend'
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.name='Woodley | buildings and street kit'
scene.unit_settings.system='METRIC'
scene.unit_settings.scale_length=1
scene.render.engine='BLENDER_EEVEE_NEXT'
scene.world=bpy.data.worlds.new('Afternoon')
scene.world.color=(.42,.48,.58)
height=memoryview(gzip.decompress((ROOT/'map/data/relief.bin.gz').read_bytes())).cast('h')
def level(e,n):
    return height[round((2000-n)/3.125)*1025+round((e+800)/3.125)]*.05
def group(name):
    c=bpy.data.collections.get(name)
    if c:return c
    c=bpy.data.collections.new(name)
    scene.collection.children.link(c)
    return c
metrics={}
bounds={}
layout=[]
live=[]
library=[]
def model(where,key,fn,loc,lod):
    if key in metrics:raise ValueError('Duplicate mesh identifier '+key)
    b=Builder(key,seed=337+sum(ord(c) for c in key),lod=lod)
    fn(b)
    o=b.save(group(where),loc)
    lo,hi=([func(p[i] for p in b.verts) for i in range(3)] for func in (min,max))
    metrics[key]=[round(hi[i]-lo[i],3) for i in range(3)]
    # Shared origin does not imply a centred asset. Save the actual plan
    # centre and vertical limits for the map and orthographic picker.
    bounds[key]=[round(v,3) for v in ((lo[0]+hi[0])/2,(lo[1]+hi[1])/2,lo[2],hi[2])]
    return o
def site(place,key,fn,x,y,a,start,end,refs,seen,fixed):
    z=fixed if fixed is not None else level(x,y)
    o=model(place,key,fn,(x-800,y-400,z),2)
    o.rotation_euler.z=math.radians(a)
    o['From (display)']=start
    o['Last year (display)']=(end or 2028)-1
    o['Record IDs']=' '.join(refs)
    o['BNG']=[float(x+476000),float(y+172000)]
    layout.append(dict(model=key,place=place,xy=[x,y],yaw=a,start=start,end=end,refs=refs,seen=seen,level=fixed,bounds=bounds[key]))
    live.append(o)
def asset(where,key,fn,lod):
    m=len(library)
    o=model('Kit - '+where,key,fn,(-1410+m%13*23,395-m//13*25,2.3),lod)
    library.append(o)
catalogue.collection(site)
catalogue.kit(asset)
def export(items,name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in items:
        o.select_set(True)
        o.location=(0,0,0)
        o.rotation_euler.z=0
    bpy.context.view_layer.update()
    bpy.ops.export_scene.gltf(filepath=str(CACHE/(name+'.glb')),export_format='GLB',use_selection=True,
        export_cameras=False,export_lights=False,export_animations=False,export_yup=True,
        export_materials='EXPORT',export_vertex_color='ACTIVE',export_normals=True,
        export_texcoords=True,export_extras=False,export_tangents=False)
manifest=dict(units='metres',origin=[476800,172400,35],offset=[476000,172000],
              dimensions=metrics,homes=DIM,sites=layout)
(OUT/'inventory.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
# The native file retains each period layer at its real local-grid position.
bpy.context.preferences.filepaths.save_version=0
light=bpy.data.lights.new('Summer sun','SUN')
light.energy=3.3
light.angle=math.radians(7)
ob=bpy.data.objects.new('Sun',light)
scene.collection.objects.link(ob)
ob.rotation_euler=(math.radians(29),math.radians(-24),math.radians(-8))
for o,s in zip(live,layout):
    if s['end']:
        o.hide_viewport=True
        o.hide_render=True
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        area.spaces.active.clip_end=12000
        area.spaces.active.region_3d.view_location=(-18,377,15)
        area.spaces.active.region_3d.view_distance=151
        area.spaces.active.shading.color_type='VERTEX'
        area.spaces.active.shading.show_cavity=True
        area.spaces.active.overlay.show_floor=False
bpy.ops.wm.save_as_mainfile(filepath=str(MODEL),compress=True)
for o in live:
    o.hide_viewport=False
    o.hide_render=False
bpy.context.view_layer.update()
export(live,'landmarks')
export(library,'streets')
print('Exported',len(live),'site objects and',len(library),'reusable objects')
