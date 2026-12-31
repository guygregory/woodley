"""Metric architectural parts used to construct the Woodley asset library in Blender."""
from contextlib import contextmanager
import math
from math import cos, sin, atan2, hypot, pi, radians, sqrt
from random import Random
import bpy
import bmesh
import mathutils

# Sunlit sRGB base colours, independent of the renderer. The texture channel is
# packed into a 256-unit band of the U axis, leaving V in real metre units.
PLAIN,BRICK,TILE,GLASS,SLATE,TIMBER,LEAF,ROAD = range(8)
RUSSET='ae6651'
BUFF='c18b67'
RED='a94f41'
CLAY='91483a'
COPING='bb7052'
CREAM='eee3c9'
SILL='e4d8be'
DARK='433d3b'
IRON='444b48'
STONE='9b9280'
ASPHALT='716f67'
WHITE='f7efda'
WOOD='654536'
GLAZE='456373'
TEAL='2e635c'
GRASS='819552'
PALE='b3ad8a'
def rgb(h):
    if isinstance(h,tuple):return h
    return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def shade(h,f):
    return tuple(min(1,max(.005,c*f)) for c in rgb(h))
def linear(h):
    return tuple(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in rgb(h))

def material():
    name='Woodley • painted masonry, timber, glass'
    mat=bpy.data.materials.get(name)
    if mat:return mat
    mat=bpy.data.materials.new(name)
    mat.use_nodes=True
    graph=mat.node_tree
    p=graph.nodes.get('Principled BSDF')
    p.inputs['Roughness'].default_value=.79
    c=graph.nodes.new('ShaderNodeVertexColor')
    c.layer_name='Colour'
    c.location=(-530,150)
    graph.links.new(c.outputs['Color'],p.inputs['Base Color'])
    return mat

def rectangle(x,y,w,d):
    return [(x-w*.5,y-d*.5),(x+w*.5,y-d*.5),(x+w*.5,y+d*.5),(x-w*.5,y+d*.5)]

class Builder:
    def __init__(self,name,seed=8128,lod=2):
        self.name=name
        self.verts=[]
        self.faces=[]
        self.colours=[]
        self.uvs=[]
        self.normals=[]
        self.pose=(0,0,1,0,0)
        self.tint_colours=None
        self.lod=lod
        self.rand=Random(seed)
    @contextmanager
    def at(self,x,y,angle=0,z=0):
        old=self.pose
        a,b,c,s,h=old
        self.pose=(a+c*x-s*y,b+s*x+c*y,c*cos(angle)-s*sin(angle),s*cos(angle)+c*sin(angle),z+h)
        try:yield
        finally:self.pose=old
    def face(self,pts,color,tex=PLAIN,ns=None):
        if len(pts)<3:return
        ix=len(self.verts)
        if ns is not None:
            # Mixed smooth crowns, square timbers and branch ends. Blender
            # uses a zero custom normal to retain the computed face normal.
            self.normals.extend([(0.,0.,0.)]*(ix-len(self.normals)))
        a,b,c,s,h=self.pose
        # For a pitched face, orient the U axis parallel to its horizontal edge.
        ex,ey,ez=pts[0]
        dx=pts[1][0]-ex
        dy=pts[1][1]-ey
        length=hypot(dx,dy)
        tx,ty=(dx/length,dy/length) if length>.000001 else (1,0)
        # Bands 8–15 reuse the underlying material but ignore the
        # instance colour. E.g. bodywork can be blue with black tyres.
        if self.tint_colours is not None and color not in self.tint_colours:tex+=8
        tint=linear(color)
        for j,(x,y,z) in enumerate(pts):
            self.verts.append((a+c*x-s*y,b+s*x+c*y,z+h))
            self.colours.extend([*tint,1])
            u=(x-ex)*tx+(y-ey)*ty
            v=(y-ey)*tx-(x-ex)*ty
            self.uvs.extend([u+tex*256,1-hypot(v,z-ez)])
            if ns is not None:
                p,q,r=ns[j]
                self.normals.append((c*p-s*q,s*p+c*q,r))
        self.faces.append(tuple(range(ix,ix+len(pts))))
    def shell(self,poly,z,h,color,tex=PLAIN,top=None,base=False,sides=None):
        lower=[(x,y,z) for x,y in poly]
        upper=[(x,y,z+h) for x,y in poly]
        for i in (range(len(poly)) if sides is None else sides):
            j=(i+1)%len(poly)
            self.face([lower[i],lower[j],upper[j],upper[i]],color,tex)
        if top is not False:self.face(upper,top or color)
        if base:self.face(lower[::-1],color)
    def box(self,x,y,z,w,d,h,col,tex=PLAIN,top=None,base=False):
        if min(w,d,h)<=0:return
        self.shell(rectangle(x,y,w,d),z,h,col,tex,top,base)
    def flat(self,x,y,z,w,d,col,tex=PLAIN):
        self.face([(p,q,z) for p,q in rectangle(x,y,w,d)],col,tex)
    def front(self,x,y,z,w,h,col,tex=PLAIN):
        a,b=x-w/2,x+w/2
        self.face([(a,y,z),(b,y,z),(b,y,z+h),(a,y,z+h)],col,tex)
    def beam(self,p,q,width,col,depth=None,tex=PLAIN):
        a=mathutils.Vector(p)
        b=mathutils.Vector(q)
        if (a-b).length<.01:return
        v=(b-a).normalized()
        t=v.cross(mathutils.Vector((0,0,1)) if abs(v.z)<.99 else mathutils.Vector((1,0,0))).normalized()
        n=v.cross(t).normalized()
        t*=width*.5
        n*=(depth or width)*.5
        ends=[[tuple(c+j) for j in (-t-n,t-n,t+n,n-t)] for c in (a,b)]
        for i in range(4):
            k=(i+1)%4
            self.face([ends[0][i],ends[0][k],ends[1][k],ends[1][i]],col,tex)
        self.face(ends[0][::-1],col)
        self.face(ends[1],col)
    def post(self,x,y,z,r,h,col,N=8,top=None,twist=0):
        u=[(cos(i*2*pi/N+twist),sin(i*2*pi/N+twist)) for i in range(N)]
        if top is None:top=r
        low=[(x+c*r,y+s*r,z)for c,s in u]
        high=[(x+c*top,y+s*top,z+h)for c,s in u]
        for i in range(N):
            j=(i+1)%N
            edge=[low[i],low[j],high[j]]
            if top:edge.append(high[i])
            self.face(edge,col)
        if top:self.face(high,col)
    def hip(self,x,y,z,w,d,rise,tile=CLAY,hip=1,loft=None,trim=DARK,tex=TILE,over=.21,along_x=False,fascia=True,gable_tex=BRICK):
        # Hip 0 gives vertical gable ends, hip 1 gives equal pitches all round.
        # Joined rows share a street-parallel ridge even when a single
        # dwelling is deeper than the width of its frontage.
        turn=d>w and not along_x
        with self.at(x,y,pi*.5 if turn else 0):
            if turn:w,d=d,w
            a,b=.5*w+over,.5*d+over
            u=a-min(a,b*hip)
            p,q=(-u,0,z+rise),(u,0,z+rise)
            v=[(x0,y0,z) for x0,y0 in rectangle(0,0,a*2,b*2)]
            if fascia:self.box(0,0,z-.15,2*a,2*b,.15,trim,top=False,base=self.lod>1)
            self.face([v[0],v[1],q,p] if u else [v[0],v[1],q],tile,tex)
            self.face([v[2],v[3],p,q] if u else [v[2],v[3],p],tile,tex)
            for i,pt in [(1,q),(3,p)]:
                self.face([v[i],v[(i+1)%4],pt],tile if hip else (loft or RUSSET),tex if hip else gable_tex)
            if self.lod>=1 and u>.12:
                self.box(0,0,z+rise-.06,2*u+.1,.17,.16,shade(tile,1.14))
            if self.lod>=2 and hip:
                for i,pt in enumerate([p,q,q,p]):
                    self.beam(v[i],pt,.108,shade(tile,1.1))
    def window(self,x,y,z,w,h,frame=CREAM,bars=2,panes=2,deep=True,glass=GLAZE):
        self.front(x,y-.018,z-.06,w+.13,h+.12,DARK)
        self.front(x,y-.034,z,w,h,frame)
        self.front(x,y-.048,z+.065,w-.135,h-.13,shade(glass,self.rand.uniform(.85,1.14)),GLASS)
        if self.lod:
            for i in range(1,bars):
                self.front(x+w*(i/bars-.5),y-.063,z,.052,h,frame)
            for i in range(1,panes):
                self.front(x,y-.068,z+h*i/panes,w,.047,frame)
        if self.lod>1 and deep:
            self.box(x,y-.064,z-.092,w+.24,.22,.092,SILL)
            self.box(x,y-.044,z+h+.052,w+.21,.13,.15,shade(BUFF,.97),BRICK)
    def door(self,x,y,z,w,h,col=TEAL):
        self.front(x,y-.03,z,w+.19,h+.12,CREAM)
        self.front(x,y-.045,z,w,h,col,TIMBER)
        self.front(x,y-.061,z+h*.5,w*.78,h*.4,GLAZE,GLASS)
        if self.lod:
            self.box(x,y-.22,z-.15,w+.3,.61,.18,STONE)
            self.front(x+w*.35,y-.078,z+h*.39,.08,.18,'dcb045')
    def stack(self,x,y,z,w=.85,d=.55,h=1.8,col=RUSSET):
        self.box(x,y,z,w,d,h,col,BRICK)
        self.box(x,y,z+h-.21,w+.19,d+.18,.22,shade(col,.76))
        if self.lod:
            for a in [-1,1]:self.post(x+a*w*.24,y,z+h,.14,.39,'b46847',7,.115)
    def save(self,collection,loc=(0,0,0)):
        data=bpy.data.meshes.new(self.name)
        data.from_pydata(self.verts,[],self.faces)
        data.materials.append(material())
        data.update()
        data.color_attributes.new(name='Colour',type='BYTE_COLOR',domain='POINT')
        data.color_attributes['Colour'].data.foreach_set('color',self.colours)
        uv=data.uv_layers.new(name='Course_metres')
        uv.data.foreach_set('uv',self.uvs)
        if self.normals:
            self.normals.extend([(0.,0.,0.)]*(len(self.verts)-len(self.normals)))
            for p in data.polygons:p.use_smooth=True
            data.normals_split_custom_set_from_vertices(self.normals)
        ob=bpy.data.objects.new(self.name,data)
        collection.objects.link(ob)
        ob.location=loc
        return ob
