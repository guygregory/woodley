"""Packed studio previews and Cycles shaders for the assembled Blender file."""
import bpy
import numpy as np


def new_material(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get('Principled BSDF')
    bsdf.location = (640, 220)
    bsdf.inputs['Roughness'].default_value = .79
    m.node_tree.nodes.get('Material Output').location = (970, 220)
    return m, bsdf


def colour_studio(meshes):
    # In the default solid viewport Blender can display either vertex
    # colours OR image textures. Make a packed swatch image and a separate
    # display UV layer so both models and ground are coloured on opening.
    # Cycles uses the original colours and the authored course UVs.
    values, sizes = [], []
    for mesh in meshes:
        arr = np.empty((len(mesh.vertices), 4), dtype=np.float32)
        # Generated 8-bit images store sRGB texels. Using linear values
        # here makes the solid viewport apply the transfer curve twice.
        mesh.color_attributes['Colour'].data.foreach_get('color_srgb', arr.reshape(-1))
        # The leaves have deliberate vertex gradients. Interpolating
        # between different swatches would cross unrelated colours in the
        # atlas. Use one mean colour per polygon, just for this preview.
        loop = np.empty(len(mesh.loops), dtype=np.int32)
        mesh.loops.foreach_get('vertex_index', loop)
        starts = np.empty(len(mesh.polygons), dtype=np.int32)
        mesh.polygons.foreach_get('loop_start', starts)
        counts = np.diff(starts, append=len(loop))
        rgb = np.add.reduceat(arr[loop], starts, axis=0) / counts[:, None]
        values.append(np.round(rgb * 255).astype(np.float32) / 255)
        sizes.append(counts)
    rgb = np.concatenate(values)
    colours, idx = np.unique(rgb, axis=0, return_inverse=True)
    idx = idx.ravel()
    width = 1 << max(3, int(np.ceil(np.log2(len(colours)) / 2)))
    pixels = np.ones((width * width, 4), dtype=np.float32)
    pixels[:len(colours)] = colours
    atlas = bpy.data.images.new('Woodley | studio swatches', width, width, alpha=False)
    atlas.pixels.foreach_set(pixels.reshape(-1))
    atlas.update()
    atlas.pack()
    start = 0
    for mesh, counts in zip(meshes, sizes):
        swatches = np.repeat(idx[start:start + len(counts)], counts)
        coords = np.column_stack([swatches % width, swatches // width]).astype('f')
        coords = (coords + .5) / width
        preview = mesh.uv_layers.new(name='Studio swatches')
        preview.data.foreach_set('uv', coords.ravel())
        mesh.uv_layers.active = preview
        if 'Course_metres' in mesh.uv_layers:
            mesh.uv_layers['Course_metres'].active_render = True
        start += len(counts)
    return atlas


def painted(atlas, procedural=True):
    m, bsdf = new_material('Woodley | brick, slate and timber' if procedural else 'Woodley | civil structures')
    g = m.node_tree
    def node(kind, name, x, y):
        n = g.nodes.new('ShaderNode' + kind)
        n.label = name
        n.location = (x, y)
        return n
    def feed(socket, val):
        if isinstance(val, bpy.types.NodeSocket):
            g.links.new(val, socket)
        else:
            socket.default_value = val
    def math(op, a, b, x, y, epsilon=None):
        u = node('Math', '', x, y)
        u.operation = op
        feed(u.inputs[0], a)
        feed(u.inputs[1], b)
        if epsilon is not None:
            u.inputs[2].default_value = epsilon
        return u.outputs[0]
    def multiply(name, x, y, a, b, fac=1):
        n = node('MixRGB', name, x, y)
        n.blend_type = 'MULTIPLY'
        feed(n.inputs[0], fac)
        feed(n.inputs[1], a)
        feed(n.inputs[2], b)
        return n.outputs[0]

    attr = node('VertexColor', 'Painted colour', -1230, 640)
    attr.layer_name = 'Colour'
    base = attr.outputs['Color']
    if procedural:
        obj = node('ObjectInfo', 'Instance tint', -1230, 400)
        uv = node('UVMap', 'Courses in metres', -1500, -160)
        uv.uv_map = 'Course_metres'
        sep = node('SeparateXYZ', 'Packed face type', -1250, -160)
        feed(sep.inputs[0], uv.outputs[0])
        # UV bands encode the face material. The type centres are 256 m apart.
        raw = math('DIVIDE', sep.outputs['X'], 256, -1060, -160)
        tint = math('LESS_THAN', raw, 7.5, -861, 338)
        base = multiply('Tint variation', -638, 640, base, obj.outputs['Color'], tint)
        trim = math('GREATER_THAN', raw, 7.5, -1050, -438)
        band = math('SUBTRACT', raw, math('MULTIPLY', trim, 8, -1030, -641), -840, -261)
        joints = []
        for kind, name, x, y, w, h, tint, mortar in [
                (1, 'Brick', -752, 110, .225, .075, (.87,.87,.87,1), (1.44,1.38,1.29,1)),
                (2, 'Roof tile', -402, -340, .166, .110, (.68,.69,.72,1), (.48,.49,.53,1)),
                (4, 'Slate', -45, -940, .251, .178, (.82,.84,.86,1), (.42,.46,.51,1))]:
            mask = math('COMPARE', band, kind, x, y-480, .49)
            brick = node('TexBrick', name, x, y)
            brick.offset = .5
            brick.offset_frequency = 2
            for socket, val in [('Vector', uv.outputs[0]), ('Color1', tint),
                                ('Color2', tuple(channel*1.24 for channel in tint[:3])+(1,)),
                                ('Mortar', mortar), ('Scale', 1.), ('Brick Width', w),
                                ('Row Height', h), ('Mortar Size', .005), ('Mortar Smooth', .002)]:
                feed(brick.inputs[socket], val)
            base = multiply(name + ' detail', x+374, y+455, base, brick.outputs['Color'], mask)
            joints.append(math('MULTIPLY', brick.outputs['Fac'], mask, x+199, y-197))
        # Keep the millimetre-scale relief out of glass, railings and leaves.
        seams = math('ADD', joints[0], joints[1], 375, -754)
        grooves = math('ADD', seams, joints[2], 566, -924)
        bump = node('Bump', 'Recessed joints', 791, -646)
        bump.invert = True
        feed(bump.inputs['Height'], grooves)
        feed(bump.inputs['Distance'], .006)
        feed(bump.inputs['Strength'], .56)
        feed(bsdf.inputs['Normal'], bump.outputs['Normal'])
        glass = math('COMPARE', band, 3, -100, -586, .49)
        roughness = math('MULTIPLY_ADD', glass, -.58, 183, -421, .8)
        feed(bsdf.inputs['Roughness'], roughness)
        feed(bsdf.inputs['Metallic'], math('MULTIPLY', glass, .22, 183, -180))
    feed(bsdf.inputs['Base Color'], base)
    t = node('TexImage', 'Workbench preview only', 205, 849)
    t.image = atlas
    t.interpolation = 'Closest'
    g.nodes.active = t
    return m


def topography(path, label):
    im = bpy.data.images.load(str(path))
    im.name = label
    im.pack()
    im.filepath_raw = '//textures/' + label + '.png'
    m, bsdf = new_material(label)
    bsdf.inputs['Roughness'].default_value = .97
    tex = m.node_tree.nodes.new('ShaderNodeTexImage')
    tex.image = im
    tex.extension = 'EXTEND'
    tex.location = (210, 210)
    m.node_tree.nodes.active = tex
    m.node_tree.links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
    return m
