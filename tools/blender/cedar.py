"""The house west of the old lane and the two Cedar Place building phases.

The street photograph K07, surveys and 2021 tree report support a close
visual match but cannot establish the date of each wall. Use one shell
on this footprint. The ten and eight home groupings are interpretations.
"""
from detail import *

BRICKWORK='ab5943'
NEW='b3684d'
FRAME='eee7db'
DRESS='ccb28e'
SLATES='554c46'


def opening(b,x,y,z,w,h,blank=False):
    # Rubbed brick head picks out the openings, including the blind light.
    for j in range(-4,5):
        with b.at(x+j*(w+.067)/9,y):
            b.beam((0,-.028,z+h),(.015*j,-.028,z+h+.179),
                   (w+.054)/9,'8d412e',.049)
    if blank:
        b.box(x,y-.023,z,w,.084,h,'e1d8c9')
        b.box(x,y-.085,z-.058,w+.11,.169,.068,FRAME)
    else:
        sash(b,x,y,z,w,h,FRAME,3,4,'637581',FRAME)


def farm(b):
    # Three windows facing the road. The row across the south, brick
    # dentils and a contrasting band of headers are visible in K07.
    brick=BRICKWORK
    w,d,h=12.582,9.82,5.515
    b.box(0,0,-.613,w,d,h+.613,brick,BRICK)
    b.box(0,0,-.666,w+.103,d+.111,1.02,'904732',BRICK)
    b.box(0,0,h-.356,w+.081,d+.08,.098,'d58257')
    b.hip(0,0,h,w,d,2.471,'97503d',1,brick,'5b3930',over=.187)
    for k in [-1,1]:
        with b.at(0,-k*d/2,0 if k>0 else pi):
            for x,wide in [(-4.272,.68),(-2.363,1.07),(.42,.53),(3.584,1.218)]:
                opening(b,x,0,3.39,wide,1.398,k==1 and x>2)
                if x>.08 and x<2:continue
                opening(b,x,0,.843,wide,1.517)
            rain(b,0,-.149,h,w+.384,[-6.132,6.132],'483b32')
            for j in range(40):b.box((j-19.5)*.312,-.045,h-.391,.121,.115,.092,'c47c52')
        with b.at(w*.5*k,0,k*pi/2):
            for x in [-3.081,0,3.081]:
                opening(b,x,0,3.387,1.138,1.452)
                if k<0 or x>0:opening(b,x,0,.81,1.136,1.56)
            rain(b,0,-.185,h,d+.366,[],'4b3e33')
    with b.at(w*.5,0,pi/2):
        # Shallow bay and the little porch. The bump is visible on M10.
        b.box(-3.105,-.446,-.48,3.182,.913,3.01,brick,BRICK)
        b.hip(-3.105,-.246,2.53,3.221,1.334,.588,'6f5944',.879,over=.092)
        for x in [-4.571,-1.693]:
            b.box(x,-.935,.078,.22,.143,2.411,DRESS,BRICK)
        sash(b,-3.089,-.906,.681,2.118,1.647,'e9dfc9',5,4)
        b.box(-.328,-.591,-.372,2.338,1.188,2.952,brick,BRICK)
        # Ridge runs out to meet the small triangular pediment.
        with b.at(-.328,-.543,pi/2):
            b.hip(0,0,2.58,1.465,2.335,.745,'834334',0,'cd7957',CREAM,over=.071,along_x=True)
        panel_door(b,-.328,-1.19,.117,1.025,2.06,'63543c',FRAME)
        b.box(-.328,-1.402,-.307,1.477,.445,.426,'a69984')
        for k in [-1,1]:
            for j in range(11):
                b.box(-.328+k*.685,-1.235,.095+j*.196,.181+.083*(j%2),.175,.194,DRESS)
            b.beam((-.328+k*1.273,-1.359,2.6),(-.328,-1.359,3.352),.124,FRAME)
        for i in range(-5,6):
            a=i*.269
            b.box(-.328+.679*sin(a),-1.231,2.011+.55*cos(a),.19,.177,.224,DRESS)
        porch_light(b, .684,-1.196,1.875)


def stack(b):
    # A projecting flue is visible against the back wall on M10.
    # No claim for number or design of pots.
    b.box(-6.267,2.668,-.476,.723,1.32,6.772,BRICKWORK,BRICK)
    b.stack(-5.86,2.668,5.994,.966,1.501,2.048,'a85740')


def awning(b,x,y):
    panel_door(b,x,y,.076,1.102,2.072,'644436',FRAME)
    b.box(x,y-.665,-.341,2.332,1.46,.428,'afa393')
    b.hip(x,y-.564,2.434,2.373,1.429,.503,SLATES,.81,over=.132)
    for k in [-1,1]:
        b.post(x+1.041*k,y-1.203,.036,.046,2.42,FRAME,6)
    porch_light(b,x+.877,y,1.934)


def wing(b,x,y,w,d,rows):
    # Two storeys. N–S ridge, with an east entry and a garden side.
    eave=5.034
    b.box(x,y,-.722,d,w,eave+.722,NEW,BRICK)
    b.hip(x,y,eave,d,w,2.576,SLATES,1,NEW,FRAME,SLATE,.183)
    for k in [-1,1]:
        with b.at(x+k*d*.5,y,pi/2*k):
            rain(b,0,-.162,eave,w+.369,[-w/2+.391,w/2-.39],'f0e8da')
            for centre,pattern in rows:
                for dx in pattern:
                    u=centre+dx
                    for z in [.81,3.26]:
                        if (dx or z>2 or k<0):
                            b.window(k*u,-.018,z,1.495 if dx else 1.128,1.198,FRAME,3,2,True,'536773')
                if k>0:awning(b,centre,0)


def first(b):
    wing(b,-7.293,-11.645,13.452,7.811,[(0,[-4.84,-2.625,0,2.66,4.864])])
    wing(b,4.189,8.409,7.124,7.621,[(-1.454,[0,2.208,4.047])])
    for i in range(2):
        b.post(-1.173+i*3.28,-11.803,-.368,.077,1.245,'353633')
        for j in [0,1]:b.post(-1.173+i*3.28,-11.803,.364+j*.289,.078,.136,'edc842')


def passage(b):
    # Short brick link between the two wings. Sun and sightline can go
    # right through the shallow segmental arch in both directions.
    with b.at(4.892,13.892,pi/2):
        for k in [-1,1]:
            b.box(k*2.603,0,-.64,1.031,4.561,5.115,NEW,BRICK)
            with b.at(0,-k*2.281,0 if k>0 else pi):
                rain(b,0,-.154,4.968,6.225,[-2.464],'544739')
        for i in range(-8,8):
            x,y=i*2.097/8,(i+1)*2.097/8
            h=4.189-.067*x*x
            g=4.189-.067*y*y
            b.face([(x,2.28,h),(y,2.28,g),(y,-2.28,g),(x,-2.28,h)],'643e30')
            for k in [-1,1]:
                a=-k*2.281
                b.face([(x,a,h),(y,a,g),(y,a,4.654),(x,a,4.654)][::k],NEW,BRICK)
                b.face([(x,a*1.009,h),(y,a*1.009,g),(y,a*1.009,g+.201),
                        (x,a*1.009,h+.201)][::k],'8f4836')
        b.box(0,0,4.652,6.33,4.563,.311,NEW,BRICK)
        b.hip(0,0,4.963,6.33,4.563,1.474,SLATES,0,NEW,FRAME,SLATE,.153,True)
    wing(b,5.551,24.392,16.943,8.875,[(-3.669,[-2.47,0,2.639]),(3.956,[-2.13,0,2.52])])


def bungalows(b):
    # 1993 addition. Each branch turns towards the shared rear court.
    for x,y,w,d,a in [(-27.614,16.397,18.784,8.757,pi/2),(-16.831,26.183,14.142,8.66,0)]:
        with b.at(x,y,a):
            b.box(0,0,-.578,w,d,3.262,NEW,BRICK)
            b.hip(0,0,2.684,w,d,2.9,SLATES,.871,NEW,FRAME,SLATE,.19)
            for k in [-1,1]:
                with b.at(0,-k*d/2,0 if k>0 else pi):
                    rain(b,0,-.157,2.652,w+.32,[-w/2+.43,w/2-.426],'ebe5db')
                    for s in [-1,1]:
                        b.window(s*w*.376,-.02,.719,2.258,1.526,FRAME,3,2)
                        if k>0:
                            panel_door(b,s*w*.189,-.023,.109,.941,2.044,'643b2c',FRAME)
                            b.window(s*w*.082,-.015,1.177,.901,.944,FRAME,2,2)
                        else:b.window(s*w*.117,-.013,.883,1.32,1.385,FRAME,2,2)


def cedar(b):
    # T1 in K09. Mature Lebanon cedar with shelving clusters, shown
    # from the TPO year up to the 2021 felling. Shape from the earlier photo.
    rng=Random(1975)
    b.post(0,0,-.48,.597,7.341,'544738',12,.32)
    b.post(0,0,6.846,.322,9.183,'524333',9,.067)
    for j in range(32):
        a=j*2.39996
        h=4.38+j*.355+rng.uniform(-.56,.56)
        radius=(.41+.64*rng.random())*(6.981-(j/32)**2*5.6)
        with b.at(0,0,a,h):
            b.beam((0,0,0),(.52*radius,0,1.23),.241-j*.004,'514437')
            b.beam((.52*radius,0,1.23),(radius,0,1.543),.148-j*.002,'49392e')
            for i in range(3):
                u,v=(.715+.176*i)*radius,rng.uniform(-.886,.886)
                z=1.459+rng.uniform(-.18,.34)
                r=1.203*(1-j/88)+rng.random()*.756
                c=rng.choice(['415235','4c623c','405936','384b30'])
                b.post(u,v,z-.338,.41*r,.449,c,8,r)
                b.post(u,v,z+.11,r,.736,shade(c,1.136),8,r*.362)
