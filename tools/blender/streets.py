"""A reusable neighbourhood kit with close, intermediate and town-wide geometry."""
from masonry import *

PALETTE=[
    ('b66b50','804637','32584f'),
    ('d5ab7e','764637','465866'),
    ('a6543c','673f34','813930'),
    ('d6bb91','595256','82432e'),
    ('bf7650','874132','3e6174'),
    ('bf855e','574342','98412d'),
    ('e0cfaa','814933','476055'),
    ('a8624b','665353','5d554a')
]
DIM={'low':(8.8,9.2,5.22),'row':(5.5,7.75,7.49),'home':(7.91,8.43,7.71),
     'pair':(12.8,8.2,7.93),'shed':(5.67,5.3,2.78)}

def dwelling(b,ty,n):
    w,d,h=DIM[ty]
    brick,tile,door=PALETTE[n]
    single=ty=='low'
    shed=ty=='shed'
    y=-d/2
    eave=h*(.67 if single else .74)
    if shed:
        b.box(0,0,-.69,w,d,h+.63,'a18263',BRICK,top='756353')
        b.box(0,0,h-.16,w+.28,d+.29,.22,'554e48',top='716b62')
        if b.lod:
            for s in [-1,1]:b.front(s*1.34,y-.02,.07,2.35,2.24,shade(door,1.3),TIMBER)
        return
    hip=0 if ty=='row' else [1,0,.85,1,.59,0,1,1][n]
    e=0 if ty=='row' else .24
    b.box(0,0,-1.27,w,d,1.27+eave,brick,BRICK,top=False)
    if b.lod:
        b.hip(0,0,eave,w,d,h-eave,tile,hip,brick,over=e,along_x=ty=='row')
        b.box(0,0,-.69,w+.08,d+.08,1.02,shade(brick,.68),BRICK,top=False)
    else:
        a=w*.5+e
        side=d*.5+e
        i=max(0,a-side*hip*.79)
        v=[(p,q,eave) for p,q in rectangle(0,0,2*a,2*side)]
        l,r=(-i,0,h),(i,0,h)
        for j,f in enumerate([[v[0],v[1],r,l],[v[1],v[2],r],[v[2],v[3],l,r],[v[3],v[0],l]]):
            b.face(f if i else f[:3],tile if hip or not j%2 else brick,TILE)
        return
    if ty=='pair':
        b.stack(0,.34,h-1,1.16,.68,1.83,shade(brick,.78))
    elif n%3!=1:
        x=(w/2-1.18)*(-1 if n%2==0 else 1)
        b.stack(x,.44,h-2.47,.71,.62,2.79 if not hip else 2.15,shade(brick,.78))
    if b.lod==1:
        for s in [-1,1]:
            for i in range(1 if single else 2):
                for k in ([-.37,-.14,.14,.37] if ty=='pair' else [-.24,.24]):
                    with b.at(k*w,s*y,0 if s>0 else pi):
                        b.front(0,-.02,.72+i*2.76,1.54,1.4,CREAM)
                        b.front(0,-.054,.83+i*2.76,1.34,1.21,GLAZE,GLASS)
        return
    # Distinct front and back façades. Paired homes mirror along the party wall.
    for side in ([-1,1] if ty=='pair' else [1]):
        a=w/2 if ty=='pair' else w
        s=side if ty=='pair' else (-1 if n%2 else 1)
        with b.at(side*w*.25 if ty=='pair' else 0,0):
            door_x=s*a*.25
            win_x=-s*a*.177
            bw=min(3.09,a*.47)
            b.door(door_x,y,.05,1.07,2.22,door)
            if n in (0,1,3,5,6):
                b.box(door_x,y-.4,2.34,1.88,1.04,.16,SILL)
                b.hip(door_x,y-.37,2.52,1.76,.87,.38,tile,over=.11)
                b.post(door_x+s*.79,y-.78,-.31,.066,2.71,CREAM,6)
            if n in (1,3,6) and ty!='row':
                # Projecting bay, two angled returns, broad front pane.
                b.box(win_x,y-.385,-.89,bw,.86,3.34,shade(brick,1.12),BRICK)
                b.hip(win_x,y-.47,2.51,bw,.95,.48,tile)
                b.window(win_x,y-.83,.71,bw-.31,1.57,WHITE,3,2)
                for m in [-1,1]:
                    with b.at(win_x+m*bw*.5,y-.43,m*pi/2):b.window(0,-.01,.74,.68,1.51,WHITE,1,2,False)
            else:b.window(win_x,y,.72,bw-.15,1.62,CREAM,3,2)
            if not single:
                if n in (0,4,7):
                    b.front(win_x,y-.03,2.49,bw+.19,2.83,shade(tile,1.15),TILE)
                b.window(win_x,y-.024,3.49,bw-.07,1.5,CREAM,3,2)
                b.window(door_x,y,3.52,1.49,1.48,WHITE,2,2)
            with b.at(0,-y,pi):
                b.door(-door_x,0,0,1.39,2.32,CREAM)
                b.window(-win_x,0,.83,bw-.29,1.41,CREAM,3,2)
                if not single:
                    for k in [-1,1]:b.window(k*a*.237,0,3.45,1.71,1.37,CREAM,2,2)
    for s in [-1,1]:
        b.post(s*(w/2-.13),y-.14,-.74,.061,eave+.73,DARK,5)
        if ty!='row':
            with b.at(s*w*.5,0,s*pi/2):
                b.window(-.94,0,1.12,1.09,1.01,CREAM,1,2)
                if not single:b.window(.43,0,3.84,.87,1.16,CREAM,1,2)

def sphere(b,base,rad,col,div=1,noise=.18):
    bm=bmesh.new()
    bmesh.ops.create_icosphere(bm,subdivisions=div,radius=1.)
    xyz=[v.co.copy() for v in bm.verts]
    bm.verts.index_update()
    positions=[]
    cols=[]
    for x,y,z in xyz:
        k=b.rand.uniform(1-noise,1+noise)
        positions.append((base[0]+x*rad[0]*k,base[1]+y*rad[1]*k,base[2]+z*rad[2]*k))
        cols.append(shade(col,(.88+.135*z)*b.rand.uniform(.93,1.09)))
    for f in bm.faces:
        idx=[v.index for v in f.verts]
        b.face([positions[j] for j in idx],col,LEAF,[tuple(xyz[j]) for j in idx])
        b.colours[-12:]=[v for j in idx for v in (*linear(cols[j]),1)]
    bm.free()

def tree(b,n):
    rng=b.rand
    col=['799348','829451','617e42','648548','829944','657d59','5a7540','537050'][n]
    trunk='65513f'
    if b.lod>0:
        b.post(0,0,-1.28,.36,6.75,trunk,6,.16)
    else:b.post(0,0,-.91,.39,5,trunk,4,.28)
    if n==7:
        for j in range(5 if b.lod else 2):
            lv=j/(4 if b.lod else 1)
            b.post(0,0,1.65+4.84*lv,3.61-1.52*lv,4.35,shade(col,.93+.14*lv),10 if b.lod else 6,0,lv)
        return
    a=[4.31,3.91,3.68,4.41,3.61,2.83,3.7][n]
    h=[3.33,4.13,3.83,3.24,3.5,4.44,3.69][n]
    if b.lod==0:
        sphere(b,(0,0,10-h),(a,a,h),col,1,.23)
        return
    sphere(b,(0,0,9.38-h),(a*.88,a*.88,h*.93),shade(col,.8),2 if b.lod>1 else 1,.19)
    for i in range(10 if b.lod>1 else 7):
        theta=2.4*i
        zz=(i%3)*.22+.29
        u=rng.uniform(.46,.76)*a
        x,y,z=u*cos(theta),u*sin(theta),10-h*(1.54-zz)
        light=shade(col,rng.uniform(.94,1.14)*(.87+.27*zz))
        if b.lod>1:
            b.beam((0,0,1.69+zz),(x,y,z),.17,trunk)
            for j in range(3):
                phi=theta-1.45+j*1.52
                sphere(b,(x+a*.258*cos(phi),y+a*.258*sin(phi),z+rng.uniform(-.61,.94)),
                       (.299*a,.329*a,.36*h),shade(light,rng.uniform(.97,1.15)),1,.23)
        sphere(b,(x,y,z),(.49*a,.49*a,.61*h),light,1,.145)
    sphere(b,(.32,.04,10-.57*h),(a*.57,a*.52,h*.596),shade(col,1.07),2 if b.lod>1 else 1,.18)

def lamp(b):
    b.post(0,0,-.96,.125,6.34,'637068',7,.068)
    b.beam((0,0,5.36),(0,-1.29,5.79),.103,'627065')
    b.box(0,-1.31,5.6,.34,.81,.19,'b0ab95')
    b.box(0,-1.31,5.53,.31,.78,.104,'ffedbc',base=True)
def bush(b):
    b.box(0,0,-.47,1,.91,1.36,'677d44',top='829050')
    if b.lod:
        for x in [-.32,.01,.32]:
            sphere(b,(x,0,.89),(.29,.61,.32),'768c48',1,.16)
def rail(b):
    b.box(0,0,-.29,1,.12,1.38,'7b563d',TIMBER)
    b.box(.44,0,-.48,.084,.16,1.77,WOOD)
    b.box(0,0,1.07,1,.149,.12,'9c7d5e')
