"""Small architectural parts. Coordinates in metres, frontage towards local −Y."""
from masonry import *

LEAD='525c61'
GLINT='81989d'


def reveal(b,x,y,z,w,h,paint,depth=.044):
    """Raised stop beads, dark glazing rebate and a sloping sill nose."""
    for s in [-1,1]:
        b.box(x+s*(w*.5-.025),y-depth*.5,z,.05,depth,h,paint)
        b.front(x+s*(w*.5-.057),y-depth-.001,z+.047,.014,h-.094,shade(paint,.465))
    b.box(x,y-depth*.5,z+h-.041,w-.086,depth,.041,shade(paint,.921),base=True)
    b.box(x,y-depth*.55,z,w-.069,depth*1.17,.049,shade(paint,1.019))
    b.front(x,y-depth-.002,z+h-.057,w-.11,.017,shade(paint,.524))


def ridge(b,x,y,z,length,col):
    """Capped half-round ridges. Keep existing ridge lines and pitches."""
    if length<.5:return
    count=max(2,round(length/.334))
    pitch=length/count
    for i in range(count):
        l=x-length*.5+pitch*i
        r=l+pitch-.009
        tint=shade(col,.96+.035*((i*3)%5))
        # The existing rectangular ridge under the caps forms the bed.
        def point(t,j):
            a=pi*j/5
            return (t,y+.119*cos(a),z+.016+.119*sin(a))
        for j in range(5):
            b.face([point(l,j),point(l,j+1),point(r,j+1),point(r,j)],tint)
        for t in [l,r]:
            cap=[point(t,j) for j in range(6)]
            b.face(cap if t==r else cap[::-1],shade(col,.77))

def rain(b,x,y,z,w,pipes=(),paint='454540',fall=0):
    """Fascia, round-bellied gutter, shoe and wall clips on selected verticals."""
    b.box(x,y-.017,z-.18,w,.083,.18,shade(paint,1.24),base=True)
    b.box(x,y-.093,z-.154,w+.065,.133,.102,paint,base=True)
    b.box(x,y-.161,z-.092,w+.09,.035,.044,shade(paint,1.41))
    for dx in pipes:
        u=x+dx
        b.post(u,y-.037,fall-.35,.051,z-fall+.21,paint,7)
        b.beam((u,y-.038,z-.34),(u,y-.11,z-.14),.113,paint)
        b.beam((u,y-.038,fall+.19),(u,y-.17,fall+.065),.101,paint)
        for j in range(1+int((z-fall)/2)):
            b.post(u,y-.036,fall+.52+j*1.85,.068,.06,shade(paint,1.25),7)

def sash(b,x,y,z,w=1.16,h=1.57,frame=CREAM,cols=3,rows=4,glass='607986',sill=SILL):
    """A fixed opening with separate inner/outer sashes and a meeting rail."""
    b.front(x,y-.014,z-.053,w+.15,h+.127,'3a3533')
    b.box(x,y-.052,z,w,.073,h,frame)
    b.front(x,y-.097,z+.065,w-.131,h-.126,glass,GLASS)
    for i in range(1,cols):
        b.box(x+(w-.12)*(i/cols-.5),y-.109,z+.04,.024,.035,h-.08,frame)
    for j in range(1,rows):
        rail=2*j==rows
        b.box(x,y-(.125 if rail else .111),z+.05+(h-.14)*j/rows,w-.102,.056 if rail else .032,.068 if rail else .023,frame)
    if sill:b.box(x,y-.112,z-.081,w+.17,.235,.085,sill,base=True)

def porch_light(b,x,y,z,dark='313637'):
    b.box(x,y-.045,z-.145,.129,.08,.29,dark)
    b.beam((x,y-.035,z+.046),(x,y-.267,z+.161),.04,dark)
    b.post(x,y-.235,z-.168,.063,.26,'ead8af',6,.101)
    b.post(x,y-.235,z+.092,.149,.121,dark,6,.025)
    b.post(x,y-.235,z-.217,.08,.049,dark,6)

def vent(b,x,y,z,w,d,h=.82,case='a8aca4',fan=True):
    """A small service unit, with plinth, grille and (when seen) top fan."""
    for dx in [-.36,.36]:b.box(x+w*dx,y,z,w*.127,d+.15,.15,'575852')
    b.box(x,y,z+.137,w,d,h-.15,case,base=True)
    b.box(x,y,z+h-.047,w+.09,d+.09,.049,shade(case,1.15))
    b.front(x,y-d/2-.022,z+.21,w*.8,h-.34,'495251')
    for j in range(1,6):b.front(x,y-d/2-.033,z+.21+(h-.34)*j/6,w*.82,.028,shade(case,.88))
    if fan:
        r=min(w,d)*.38
        b.post(x,y,z+h,r,.044,'444e51',12)
        b.post(x,y,z+h+.04,r*.32,.032,shade(case,.86),10)
        for i in range(4):
            with b.at(x,y,i*pi/4):
                b.box(0,0,z+h+.083,2.02*r,.027,.022,case)

def panel_door(b,x,y,z,w,h,col,frame=CREAM):
    b.box(x,y-.057,z,w+.193,.106,h+.146,frame)
    b.front(x,y-.12,z,w,h,col,TIMBER)
    for side in (-1,1):
        u=x+side*w*.216
        b.box(u,y-.132,z+.134,.347*w,.037,h*.35,shade(col,.69))
        b.box(u,y-.155,z+.182,.263*w,.024,h*.35-.104,shade(col,1.14))
        b.front(u,y-.143,z+.47*h,w*.338,.479*h,'496372',GLASS)
        for v in [.61,.78]:b.front(u,y-.15,z+h*v,w*.34,.033,col)
    b.box(x,y-.148,z+.435*h,w*.37,.081,.064,'b79a55')
    b.box(x+w*.38,y-.173,z+.42*h,.046,.117,.126,'ceaa6c')

def wall_cap(b,x,y,z,w,d,h,brick,cover=SILL):
    b.box(x,y,z,w,d,h,brick,BRICK)
    b.box(x,y,z+h-.028,w+.099,d+.099,.092,cover)

def planter(b,x,y,z,w,d,flowers=True,seed=1820):
    rng=Random(seed)
    wall_cap(b,x,y,z,w,d,.44,'915445','a88863')
    b.flat(x,y,z+.51,w-.07,d-.07,'594534')
    for i in range(max(4,round(w*d*6.2))):
        u=x+rng.uniform(-.42,.42)*w
        v=y+rng.uniform(-.42,.42)*d
        r=rng.uniform(.13,.209)
        h=rng.uniform(.22,.43)
        b.post(u,v,z+.47,r,h,rng.choice(['536b3f','668046','70824a','536d39']),6,r*.68,i)
        if flowers:
            b.post(u,v,z+.49+h,.09,.054,rng.choice(['dbaf64','e65b5d','e9e1d1','c34759']),5,.062)
