"""Shared daylight and water for the dated Cycles scenes.

The evidence fixes buildings and viewpoint. Weather and sun angles illustrate
a comparison. Reflect the same clouds and horizon in glass and standing water.
"""
import math

import bpy


def node(tree, kind, label, x, y):
    n = tree.nodes.new('ShaderNode' + kind)
    n.location = (x, y)
    n.label = label
    return n


def flood_water(mat):
    # At a grazing angle this sheet behaves like a mirror. A broad rough
    # highlight would erase the roof line and the opening between decks.
    mat.diffuse_color = (.058, .115, .131, 1)
    tree = mat.node_tree
    wet = tree.nodes.get('Principled BSDF')
    wet.location = (350, 40)
    tree.nodes.get('Material Output').location = (690, 40)
    wet.inputs['Base Color'].default_value = (.021, .042, .045, 1)
    wet.inputs['Roughness'].default_value = .022
    wet.inputs['IOR'].default_value = 1.333
    pos = node(tree,'NewGeometry','Position in metres',-740,0)
    waves = node(tree,'VectorMath','Long, shallow ripples',-514,0)
    waves.operation = 'MULTIPLY'
    waves.inputs[1].default_value = (1.26, 4.31, 1.)
    noise = node(tree,'TexNoise','Surface variation',-282,0)
    noise.inputs['Scale'].default_value = 1.
    noise.inputs['Detail'].default_value = 2.4
    bump = node(tree,'Bump','Less than 1 mm',22,0)
    bump.inputs['Distance'].default_value = .00086
    bump.inputs['Strength'].default_value = .68
    tree.links.new(pos.outputs['Position'],waves.inputs[0])
    tree.links.new(waves.outputs[0],noise.inputs['Vector'])
    tree.links.new(noise.outputs['Fac'],bump.inputs['Height'])
    tree.links.new(bump.outputs['Normal'],wet.inputs['Normal'])



def daylight(scene):
    """Soft daylight for surfaces, a blue sky for sight lines and reflections."""
    for ob in scene.objects:
        if ob.type=='LIGHT' and ob.data.type=='SUN':
            ob.data.angle = math.radians(1.21)
    # The directional sun is separate. A modest environmental sampling
    # grid is enough for the low-contrast illumination from this sky.
    scene.world.cycles.sampling_method = 'MANUAL'
    scene.world.cycles.sample_map_resolution = 512
    scene.cycles.samples = 128 if scene.get('Weather')=='flood' else 64
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = .032
    scene.cycles.adaptive_min_samples = 16
    # Keep neutral light on buildings, including the shaded face of a pier.
    tree = scene.world.node_tree
    tree.nodes.clear()
    tex = node(tree, 'TexCoord', 'Sky direction', -1510, 320)
    sep = node(tree, 'SeparateXYZ', 'Height above horizon', -1300, 340)
    tree.links.new(tex.outputs['Generated'], sep.inputs[0])

    def connect(a, b):
        if isinstance(a, bpy.types.NodeSocket):
            tree.links.new(a,b)
        else:
            b.default_value = a

    def op(kind, a, b, x, y, clamp=False):
        n = node(tree,'Math','',x,y)
        n.operation = kind
        n.use_clamp = clamp
        for i,val in enumerate([a,b]):
            connect(val,n.inputs[i])
        return n.outputs[0]

    def ramp(name,fac,stops,x,y):
        n = node(tree,'ValToRGB',name,x,y)
        r = n.color_ramp
        r.interpolation = 'EASE'
        r.elements.remove(r.elements[1])
        for i,(at,rgb) in enumerate(stops):
            element = r.elements.new(at) if i else r.elements[0]
            element.position = at
            element.color = (*rgb,1.)
        tree.links.new(fac,n.inputs[0])
        return n.outputs[0]

    h = sep.outputs[2]
    sky = ramp('Haze at the horizon',h,[(0,(.739,.841,.896)),(.14,(.273,.506,.781)),
                                     (.48,(.122,.323,.674)),(1,(.048,.169,.462))],-630,607)
    # Flatten a few octaves of noise onto an overhead cloud layer. Dissolve
    # the far samples into the horizon before the frequency becomes visible.
    fade = op('MULTIPLY',h,8.,-1090,190,True)
    denom = op('MAXIMUM',op('ADD',h,.09,-1100,-70),.077,-899,-70)
    distance = op('DIVIDE',1.,denom,-687,-55)
    p = node(tree,'VectorMath','High cloud layer',-479,-54)
    p.operation = 'SCALE'
    tree.links.new(tex.outputs['Generated'],p.inputs[0])
    tree.links.new(distance,p.inputs['Scale'])
    cloud = node(tree,'TexNoise','Fine cloud',-287,-54)
    cloud.inputs['Scale'].default_value = 1.72
    cloud.inputs['Detail'].default_value = 6.
    cloud.inputs['Roughness'].default_value = .555
    tree.links.new(p.outputs[0],cloud.inputs[0])
    cover = op('MULTIPLY',op('SUBTRACT',cloud.outputs['Fac'],.479,-73,-52),7.93,107,-52,True)
    colour = ramp('Lit vapour',cloud.outputs['Fac'],[(.422,(.63,.707,.821)),(.569,(.991,1.,1.)),
                                                    (.66,(1.157,1.159,1.155))],70,260)
    mix = node(tree,'MixRGB','Clouds',540,455)
    connect(op('MULTIPLY',fade,cover,306,-7),mix.inputs[0])
    connect(sky,mix.inputs[1])
    connect(colour,mix.inputs[2])

    rays = node(tree,'LightPath','Also visible in water',88,-294)
    direct = op('MAXIMUM',rays.outputs['Is Camera Ray'],rays.outputs['Is Glossy Ray'],492,-253)
    env = node(tree,'MixRGB','Neutral bounce light',781,432)
    connect(direct,env.inputs[0])
    connect((.541,.594,.659,1.),env.inputs[1])
    connect(mix.outputs[0],env.inputs[2])
    bg = node(tree,'Background','Daylight',1010,419)
    connect(env.outputs[0],bg.inputs['Color'])
    bg.inputs['Strength'].default_value = 1.074
    out = node(tree,'OutputWorld','Sky',1221,426)
    tree.links.new(bg.outputs[0],out.inputs[0])
    water = bpy.data.materials.get('Still floodwater')
    if water:
        flood_water(water)
