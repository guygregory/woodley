"""Objects at the school and its neighbours. Units are metres, Z up.

Local XY origin is the midpoint of the long school wing in plan, shifted
south into the court. Compare M10/M13, the S12 scale, S02 and observed
surface heights. All decoration and historical materials are interpretive.
"""
from masonry import *

BRICKWORK='aa604a'
ROOF='774738'
FRAME='eee8d9'

def classical_windows(b,x,y,angle,span,n,sill=.88,h=2.18,door=-1,width=1.47):
    with b.at(x,y,angle):
        for i in range(n):
            u=span*((i+.5)/n-.5)
            if i==door:b.door(u,0,0,1.29,2.77,'415c58')
            else:b.window(u,0,sill,min(width,span/n-.54),h,FRAME,1 if width<1.5 else 2,3)

def block(b,x,y,w,d,h=3.87,top=2.4,roof=ROOF,wall=BRICKWORK,ridge=True):
    b.box(x,y,-.8,w,d,h+.8,wall,BRICK,top=False if top else STONE)
    b.box(x,y,-.4,w+.11,d+.11,1,shade(wall,.78),BRICK,top=False)
    b.box(x,y,h-.36,w+.17,d+.17,.13,shade(wall,1.14))
    if top:
        b.hip(x,y,h,w,d,top,roof,1 if ridge else 0)
    else:
        b.box(x,y,h-.17,w+.2,d+.2,.21,shade(wall,.74),top=False)

def annexe(b):
    block(b,0,0,20.64,7.66,3.28,1.83)
    block(b,6.48,-.31,7.32,16.26,3.54,1.98)
    classical_windows(b,-3.8,-3.83,0,13.02,5,.74,1.91,0)
    classical_windows(b,6.48,-8.44,0,6.8,2,.74,1.91)
    classical_windows(b,10.14,-.42,pi/2,15.34,6,.74,1.92)
    classical_windows(b,-3.8,3.83,pi,13.02,5,.74,1.91)
def portable(b):
    b.box(0,0,-.75,17.5,7.21,3.91,'9b8064',TIMBER)
    b.box(0,0,2.97,18.01,7.7,.37,'554f48',top='696d68')
    for y,a in [(-3.61,0),(3.61,pi)]:
        classical_windows(b,0,y,a,16.65,7,.97,1.75,1)
def tennis(b):
    b.box(0,0,-.84,33.9,33.9,.88,'879073',top='9d9a7a')
    for x in [-7.62,7.62]:
        b.flat(x,0,.059,14.31,30.44,'78917b')
        for u in [-5.485,-4.115,4.115,5.485]:
            b.flat(x+u,0,.072,.091,23.77,WHITE)
        for y in [-11.885,-6.4,6.4,11.885]:
            b.flat(x,y,.072,10.97 if abs(y)>10 else 8.23,.091,WHITE)
        b.flat(x,0,.072,.088,12.8,WHITE)
        for s in [-1,1]:
            b.post(x+s*5.97,0,0,.081,1.16,IRON,6)
            b.beam((x+s*5.97,0,1.16),(x,0,.95),.071,WHITE)
        for u in range(29):b.box(x+(u-14)*.406,0,.12,.022,.035,.82,'6d7569')
        for y in [.12,.37,.63,.88]:b.box(x,0,y,11.84,.042,.027,'485e54')
    for i in range(4):
        with b.at(0,0,pi*i/2):
            for j in range(-5,6):b.post(3.39*j,16.95,-.54,.05,3.34,IRON,5)
            for h in [.13,2.76]:b.box(0,16.95,h,33.95,.08,.079,IRON)

def west_hut(b,length=30.1,depth=6.81):
    # Elongated footprints. There is no proven allocation of the permissions
    # for prefabricated classes to any of these exact buildings.
    b.box(0,0,-.9,length,depth,3.85,'997a5e',TIMBER)
    b.hip(0,0,2.95,length+.58,depth+.55,.63,'555654',0,'a29885',tex=SLATE)
    for side in [-1,1]:
        with b.at(0,0,pi if side==1 else 0):
            n=max(1,int(length/3))
            b.box(0,-depth*.5-.03,2.84,length,.074,.19,CREAM)
            for i in range(n):
                x=(i+.5-n/2)*length/n
                if i==0 and side==-1:
                    b.door(x,-depth*.5,.02,1.42,2.26,TEAL)
                    b.box(x,-depth*.5-.48,-.46,1.9,1.02,.59,STONE)
                else:b.window(x,-depth*.5,.86,min(2.18,length/n*.73),1.61,CREAM,3,2)
            for j in (-1,1):
                b.post((length*.5-.21)*j,-depth*.5-.1,-.4,.087,3.26,IRON,6)
