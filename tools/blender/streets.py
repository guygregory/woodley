"""A reusable neighbourhood kit with close, intermediate and town-wide geometry."""
from masonry import *
from detail import rain, panel_door, sash, porch_light

PALETTE=[
    ('b66b50','804637','32584f'),
    ('d5ab7e','764637','465866'),
    ('a6543c','673f34','813930'),
    ('d6bb91','595256','82432e'),
    ('bf7650','874132','3e6174'),
    ('bf855e','574342','98412d'),
    ('e0cfaa','814933','476055'),
    ('a8624b','665353','5d554a'),
    ('aa6450','56585a','414e44'),  # earlier red brick, slate, painted joinery
    ('ab5840','7c4434','24493d')   # interwar bay and roughcast
]
DIM={'low':(8.8,9.2,5.22),'row':(5.5,7.75,7.49),'home':(7.91,8.43,7.71),
     'pair':(12.8,8.2,7.93),'shed':(5.67,5.3,2.78)}

def bay(b,x,y,w,brick,tile,frame=CREAM):
    # Canted lights follow the three wall planes. The cap is cut back
    # against the house wall with the lead flashing above the tiled cheeks.
    with b.at(x,y):
        def profile(d):
            a=w/2+d
            c=w*.275+d*.48
            return [(-a,0),(-c,-.809-d),(c,-.809-d),(a,0)]
        base=profile(0)
        b.shell(base,-.54,2.98,brick,BRICK,sides=[0,1,2])
        b.shell(profile(.118),2.425,.141,'49433f',base=True,sides=[0,1,2])
        edge=[(*pt,2.566) for pt in profile(.118)]
        ridge=[(-.217*w,0,2.97),(.217*w,0,2.97)]
        b.face([edge[0],edge[1],ridge[0]],tile,TILE)
        b.face([edge[1],edge[2],ridge[1],ridge[0]],tile,TILE)
        b.face([edge[2],edge[3],ridge[1]],tile,TILE)
        if b.lod==2:
            for i in (0,1):b.beam(edge[i+1],ridge[i],.076,shade(tile,1.16))
            b.box(0,-.048,2.949,w*.45,.141,.097,'5b5850')
            b.shell(profile(.084),.619,.091,SILL)
        for j,((x1,y1),(x2,y2)) in enumerate(zip(base,base[1:])):
            dw=hypot(x2-x1,y2-y1)
            with b.at((x1+x2)/2,(y1+y2)/2,atan2(y2-y1,x2-x1)):
                if b.lod==2:
                    b.window(0,0,.71,dw-.088,1.604,frame,2 if j==1 else 1,1,False)
                    b.front(0,-.069,1.944,dw-.116,.051,frame)
                else:b.front(0,-.013,.71,dw-.135,1.603,GLAZE,GLASS)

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
    old=n==8
    hip=0 if ty=='row' else [1,0,.85,1,.59,0,1,1,0,.89][n]
    e=0 if ty=='row' else .24
    b.box(0,0,-1.27,w,d,1.27+eave,brick,BRICK,top=False)
    # Use exactly the same ridge, roof slopes and eaves at every zoom.
    b.hip(0,0,eave,w,d,h-eave,tile,hip,brick,over=e,along_x=ty=='row' or old,
          tex=SLATE if old else TILE,fascia=bool(b.lod))
    if not b.lod:return
    b.box(0,0,-.69,w+.052,d+.052,1.02,shade(brick,.68),BRICK,top=False)
    if n==9 and not single:
        b.box(0,0,2.807,w+.022,d+.022,eave-2.87,'e3dabe',top=False)
        b.box(0,0,2.746,w+.107,d+.084,.115,shade(brick,.77))
    if ty=='pair':
        b.stack(0,.34,h-1,1.16,.68,1.83,shade(brick,.78))
    elif n%3!=1:
        x=(w/2-1.18)*(-1 if n%2==0 else 1)
        # A stack on the shoulder of a north-south gable needs to start
        # below the slope. At the ridge, lift it clear of the roof tiles.
        cross=ty=='row' or old or d<=w
        if cross:x=min(abs(x),w*.36)*(-1 if x<0 else 1)
        else:x=(w/2-.978)*(-1 if x<0 else 1)
        crown=h+(.824 if cross else .255 if not hip else -.205)
        b.stack(x,.225 if cross else .58,eave-.39,.71,.62,crown-eave+.39,shade(brick,.79))
    def opening(x,y,z,w,h,frame,bars,panes):
        if b.lod==1:
            b.front(x,y-.027,z,w,h,frame)
            b.front(x,y-.042,z+.066,w-.133,h-.134,GLAZE,GLASS)
        elif old:sash(b,x,y,z,min(1.295,w),h,frame,2,4)
        else:
            b.window(x,y,z,w,h,frame,bars,panes)
            if n==9:b.front(x,y-.081,z+h*.773,w-.068,.061,frame)
    # Distinct front and back façades. Paired homes mirror along the party wall.
    for side in ([-1,1] if ty=='pair' else [1]):
        a=w/2 if ty=='pair' else w
        s=side if ty=='pair' else (-1 if n%2 else 1)
        with b.at(side*w*.25 if ty=='pair' else 0,0):
            door_x=s*a*.25
            win_x=-s*a*.177
            bw=min(3.09,a*.47)
            bw=1.24 if old else bw
            if b.lod==2:
                panel_door(b,door_x,y,.069,.974,2.141,door)
                b.box(door_x,y-.286,-.237,1.355,.651,.31,STONE)
                if not old and n%2:porch_light(b,door_x-.784*s,y,1.918)
            else:b.front(door_x,y-.016,.03,1.12,2.24,door,TIMBER)
            if n in (0,1,3,5,6,9):
                b.box(door_x,y-.406,2.335,1.797,1.04,.17,SILL,base=True)
                b.hip(door_x,y-.407,2.542,1.76,.897,.38,tile,over=.103)
                if b.lod==2:
                    b.post(door_x+s*.762,y-.776,-.31,.077,2.675,CREAM,6)
                    b.beam((door_x+s*.762,y-.776,1.97),(door_x+s*.762,y-.348,2.35),.07,CREAM)
                    b.box(door_x,y-.95,2.38,1.897,.125,.115,DARK)
            if n in (1,3,6,9) and ty!='row':bay(b,win_x,y,bw,shade(brick,1.12),tile)
            else:opening(win_x,y,.72,bw-.15,1.62,CREAM,3,2)
            if not single:
                if n in (0,4,7):
                    b.front(win_x,y-.03,2.546,bw+.19,2.794,shade(tile,1.15),TILE)
                    if b.lod==2:b.box(win_x,y-.066,2.499,bw+.262,.112,.096,DARK)
                opening(win_x,y-.028,3.49,bw-.07,1.5,CREAM,3,2)
                opening(door_x,y-.012,3.52,1.49,1.48,WHITE,2,2)
            with b.at(0,-y,pi):
                if b.lod==2:b.door(-door_x,0,0,1.07 if old else 1.39,2.32,CREAM)
                else:b.front(-door_x,-.017,0,1.26,2.32,CREAM)
                opening(-win_x,0,.83,bw-.16,1.41,CREAM,3,2)
                if not single:
                    for k in [-1,1]:opening(k*a*.237,0,3.45,1.71,1.37,CREAM,2,2)
    if b.lod<2:return
    # Carry the water from the projecting gutter back to the downpipes.
    gable=not hip
    side_ridge=d>w and ty!='row' and not old
    for s in [-1,1]:
        if not gable or not side_ridge:
            with b.at(0,s*y,0 if s>0 else pi):
                rain(b,0,-e,eave,w+2*e)
                for k in [-1,1]:
                    x=k*(w/2-.126)
                    b.post(x,-.097,-.32,.049,eave+.038,DARK,6)
                    b.beam((x,-.097,eave-.313),(x,-e-.073,eave-.123),.105,DARK)
                    b.beam((x,-.097,.208),(x,-.226,.077),.094,DARK)
        if ty!='row':
            with b.at(s*w*.5,0,s*pi/2):
                if not gable or side_ridge:
                    rain(b,0,-e,eave,d+2*e)
                    if gable:
                        b.post(-d/2+.218,-.108,-.38,.061,eave+.141,DARK,6)
                        b.beam((-d/2+.218,-.108,eave-.264),(-d/2+.218,-e-.078,eave-.109),.116,DARK)
                if not old:
                    b.window(-.94,0,1.12,1.09,1.01,CREAM,1,2)
                    if not single:b.window(.43,0,3.84,.87,1.16,CREAM,1,2)

from planting import tree, bush, marginal

def park_light(b):
    # T38 marks paired LP heads above the centre of the double bays.
    b.post(0,0,-.69,.107,8.19,'6c746d',8,.061)
    b.post(0,0,-.4,.172,1.58,'838784',8,.147)
    b.post(0,0,1.189,.153,.069,'535959',8)
    b.box(0,0,7.372,1.128,.088,.112,'585d58')
    for s in [-1,1]:
        b.beam((0,0,7.017),(.439*s,0,7.381),.051,'707471')
        with b.at(s*.669,0):
            b.box(0,0,7.212,.477,.61,.197,'5d6158',base=True)
            b.box(0,0,7.404,.487,.638,.078,'7c7d78')
            b.box(0,0,7.181,.384,.53,.054,'faf0c9',base=True)
            b.box(.227*s,0,7.218,.056,.557,.064,'e5d7ad')

def lamp(b):
    b.post(0,0,-.96,.125,6.34,'637068',7,.068)
    b.beam((0,0,5.36),(0,-1.29,5.79),.103,'627065')
    b.box(0,-1.31,5.6,.34,.81,.19,'b0ab95')
    b.box(0,-1.31,5.53,.31,.78,.104,'ffedbc',base=True)
def rail(b):
    b.box(0,0,-.29,1,.12,1.38,'7b563d',TIMBER)
    b.box(.44,0,-.48,.084,.16,1.77,WOOD)
    b.box(0,0,1.07,1,.149,.12,'9c7d5e')
