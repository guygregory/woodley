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

def school(b):
    # Three ranges along the north. Main centre line rises about 1.7 m
    # across the sheet, applied as a 1.1° placement rotation.
    block(b,-27.18,17.53,30.16,5.67,3.89,1.96)
    block(b,-.22,17.73,24.58,8.16,4.33,2.83)
    block(b,25.48,17.58,27.27,6.42,3.85,2.18)
    block(b,38.91,16.24,6.01,8.41,3.74,2.09)
    block(b,-39.34,15.17,5.87,6.4,3.88,1.98)
    classical_windows(b,-27.4,20.365,pi,29,10)
    classical_windows(b,1.48,21.81,pi,19.92,8,h=2.54,width=1.62)
    classical_windows(b,26.63,20.79,pi,25.8,9)
    classical_windows(b,-33.25,14.695,0,8.8,3)
    classical_windows(b,31.41,14.37,0,8.98,3)
    for x in [-39.34,38.91]:
        classical_windows(b,x,11.97 if x<0 else 12.035,0,5.6,2,door=0)
        classical_windows(b,x+(-2.94 if x<0 else 3.01),15.7,-pi/2 if x<0 else pi/2,6.18,2)
    # Modest brick entrance, stone steps, transom and a raised parapet.
    with b.at(-.31,21.815,pi):
        b.box(0,-.47,-.55,6.05,1.03,5.3,BRICKWORK,BRICK)
        b.box(0,-.49,4.45,6.39,1.27,.24,SILL)
        b.box(0,-.64,4.64,3.1,.83,.48,shade(BRICKWORK,.91))
        b.box(0,-.64,5.05,3.3,.96,.12,SILL)
        b.front(0,-1.08,3.55,3.2,.55,CREAM)
        b.door(-.59,-1,.01,1.13,2.89)
        b.door(.59,-1,.01,1.13,2.89)
        for j in [-1,1]:
            b.box(1.58*j,-1,.03,.41,.27,3.39,BUFF,BRICK)
            b.window(2.28*j,-1,.87,.78,1.95,FRAME,1,3)
        for i in range(3):b.box(0,-1.4-i*.34,-.09-i*.105,3.84+.18*i,1.1,.135,STONE)
    # Main hall has the highest ridge in the measured return.
    block(b,.07,2.17,10.48,23.19,5.12,3.78,'714436')
    for sign in [-1,1]:
        classical_windows(b,.07+sign*5.24,2,sign*pi/2,18.96,6,1.53,2.99,-1,1.72)
        b.box(.07+sign*5.31,2,4.77,.32,20,.16,BUFF)
    # West corridor, eastern classroom range, south front.
    block(b,-24.16,-.72,6.32,32.7,3.88,2.19)
    block(b,25.65,-.17,8.62,34.55,4.15,2.99)
    block(b,-.22,-13.02,48.61,8.74,3.88,2.97)
    block(b,-25.01,-13.12,8.53,10.31,3.92,2.59)
    block(b,25.4,-14.04,8.93,6.74,3.93,2.48)
    classical_windows(b,-27.32,.78,-pi/2,26.34,9,door=7)
    classical_windows(b,29.96,.18,pi/2,27.66,10,door=6)
    classical_windows(b,-21.0,.34,pi/2,17.41,6)
    classical_windows(b,21.34,.34,-pi/2,17.88,6)
    for x in [-13.1,13.3]:
        classical_windows(b,x,13.635,0,14.84,5)
        classical_windows(b,x,-8.65,pi,14.63,5,door=0)
    classical_windows(b,-.38,-17.39,0,40.52,14,door=6)
    classical_windows(b,-25.01,-18.275,0,7.96,3,door=0,width=1.04)
    classical_windows(b,25.4,-17.41,0,8.62,3,door=1,width=1.04)
    b.box(-.24,-17.5,3.19,39.81,.21,.18,BUFF)
    # Low service roof to each court, rooflights, gutter pipes.
    for a in [-13.14,13.38]:
        for y in (-7.82,12.86):
            b.box(a,y,2.81,15.05,2.02,.21,'6c6661')
            for j in range(5):
                u=a+(j-2)*2.61
                b.box(u,y,3.012,1.21,1.15,.14,'d9c9a9')
                b.flat(u,y,3.16,1.02,.94,'86a6ac',GLASS)
                for k in [-1,1]:b.beam((u-.5,y+k*.48,3.17),(u+.5,y-k*.48,3.17),.037,FRAME)
                b.post(u-1.06,y+(.94 if y<0 else -.94),0,.054,2.89,IRON,6)
    for x in [-20.9,-18.18,-3,8.32,19.54]:
        b.post(x,-17.52,0,.076,3.88,IRON,6)
    for x in [-33.8,-17.2,9.75,20.4,32.9]:
        b.post(x,20.85,0,.079,3.83,IRON,6)
    for x,y in [(-25.18,-4.47),(21.94,-4.51),(-.12,4.13)]:
        b.box(x,y,5.93 if abs(x)>2 else 8.27,.57,.62,.83,'6a5649')
        b.box(x,y,6.68 if abs(x)>2 else 9.07,.73,.77,.13,'473d36')
    for s in [-1,1]:
        for i in range(4):b.post(2.32*s,-17.4,3.2+i*.13,.15,.13,BUFF)

def school_later(b):
    # Matches the later south projections and partial court infill, treated
    # as visible by the time of the exterior record, not a build date.
    block(b,-10.89,-19.53,11.12,11.14,3.62,2.56,'8a4e3c')
    block(b,14.57,-16.64,16.48,5.7,3.65,2.76,'7d4838')
    block(b,-.48,-15.87,12.11,4.16,4.15,0)
    b.box(-.48,-17.85,4.05,12.42,.53,.31,'934937')
    b.box(-.48,-17.85,4.29,6.2,.52,.33,BUFF)
    classical_windows(b,-10.89,-25.1,0,10.58,5,width=1.31)
    classical_windows(b,-16.45,-21.43,-pi/2,7.18,3,width=1.32)
    classical_windows(b,-5.33,-21.43,pi/2,7.18,3,door=1)
    classical_windows(b,14.57,-19.49,0,15.78,7,door=2,width=1.28)
    classical_windows(b,.33,-17.95,0,10.63,5,door=0,width=1.28)
    block(b,-13.26,6.89,14.41,9.86,3.38,0)
    classical_windows(b,-13.26,1.96,0,13.98,6,door=2,width=1.45)
    # A timber shelter and low play rails suggested by the exterior photo.
    with b.at(-3.8,-24.8):
        for x,y in rectangle(0,0,3.76,3.76):b.post(x,y,-.23,.116,2.78,WOOD,8)
        b.hip(0,0,2.58,4.22,4.22,1.35,'746352')
    for x in [-26,5,18]:
        b.beam((x-1,-30,.1),(x,-30,1.65),.16,WOOD)
        b.beam((x+1,-30,.1),(x,-30,1.65),.16,WOOD)
        b.box(x,-30,.73,1.62,.7,.2,'ab6339')
    for x in range(-31,35,3):
        b.post(x,-32.1,-.37,.086,1.35,WOOD,6)
        if x<31:
            for z in [.21,.87]:b.box(x+1.5,-32.1,z,3,.11,.135,WOOD)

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

def goal(b):
    # Illustrative white posts on the shared playing field. No dated proof of
    # exact pitch dimensions, goal positions or net pattern.
    for x in (-2.44,2.44):
        b.post(x,0,-.16,.06,2.29,WHITE,8)
        b.beam((x,0,.05),(x,1.62,.07),.053,CREAM)
        b.beam((x,1.62,.07),(x,.43,2.14),.055,CREAM)
        b.beam((x,.43,2.14),(x,0,2.14),.055,CREAM)
    b.beam((-2.5,0,2.14),(2.5,0,2.14),.114,WHITE)
    for i in range(23):
        x=(i-11)*.22
        b.beam((x,1.62,.07),(x,.43,2.14),.016,'cdd1ba')
    for i in range(10):
        y=1.62-i*.132
        z=.07+i*.23
        b.beam((-2.44,y,z),(2.44,y,z),.016,'cdd1ba')
