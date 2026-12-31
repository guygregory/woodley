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
    # Hipped projections with broad metal caps, seen from over the field
    # (S44). Compare the roof ridges with the existing plan in S12.
    def capped(x,y,w,d,h,X,Y,W,D,H,colour,metal):
        block(b,x,y,w,d,h,0)
        b.box(x,y,h,w+.42,d+.42,.165,'463932',base=True,top=False)
        foot=[(*p,h+.16) for p in rectangle(x,y,w+.42,d+.42)]
        cap=[(*p,H) for p in rectangle(X,Y,W,D)]
        for j,a in enumerate(foot):
            i=(j+1)%4
            b.face([a,foot[i],cap[i],cap[j]],colour,TILE)
            b.beam(a,cap[j],.108,shade(colour,1.14))
        b.box(X,Y,H-.041,W+.093,D+.093,.112,metal)
        n=round(W/.84)
        for i in range(n+1):b.box(X-W/2+W*i/n,Y,H+.055,.064,D,.074,shade(metal,.79))
    capped(-10.89,-20.52,11.32,12.36,3.53,-10.89,-20.38,4.55,5.96,6.11,'67483c','8c8883')
    capped(14.57,-17.37,16.48,7.76,3.65,14.57,-16.58,10.35,3.13,6.27,'77524b','a8acaf')
    block(b,-.48,-16.91,12.11,5.7,4.15,1.95,'694436')
    b.box(-.48,-19.78,3.98,12.42,.43,.38,'824d37',BRICK)
    b.box(-.48,-19.78,4.28,6.2,.45,.31,'844933',BRICK)
    b.box(-.48,-19.78,4.55,2.11,.45,.29,'764335',BRICK)
    for x,y,z,w in [(-.48,-19.88,4.34,12.49),(-.48,-19.88,4.561,6.33),(-.48,-19.88,4.802,2.18)]:
        b.box(x,y,z,w,.44,.08,'a18150')
    classical_windows(b,-10.89,-26.7,0,10.54,4,sill=.62,h=2.61,width=1.91)
    classical_windows(b,-16.55,-22.04,-pi/2,7.5,3,width=1.32)
    classical_windows(b,-5.23,-22.04,pi/2,7.5,3,door=1)
    for i in range(6):
        u=7.931+i*2.657
        if i in (1,4):b.door(u,-21.25,0,1.41,2.83,WOOD)
        else:b.window(u,-21.25,.84,1.92,2.49,FRAME,1,3)
    for i,(x,w) in enumerate([(-4.64,1.09),(-1.78,1.83),(.72,1.83),(3.62,1.1)]):
        b.window(x,-19.76,.85,w,2.62,FRAME,1,3)
    block(b,-13.26,6.89,14.41,9.86,3.38,0)
    classical_windows(b,-13.26,1.96,0,13.98,6,door=2,width=1.45)
    # Outdoor steps, yellow handrails and link to the projecting range.
    block(b,-4.24,-21.91,1.96,4.5,3.11,0)
    b.door(-4.24,-24.17,0,1.33,2.63)
    for i in range(10):b.box(-5.16+i*.203,-21.94,3.13,.042,4.56,.039,IRON)
    for j in range(3):b.box(18.56,-22.04-j*.4,-.23,1.69,1.3,.74-j*.15,STONE)
    for x in [14.13,15.82,17.72,19.41]:
        for y in [-21.46,-23.3]:b.post(x,y,0,.048,1.09,'e2ae28')
    for z in [.52,1.06]:
        b.box(15.95,-23.29,z,3.74,.061,.062,'e2ae28')
        for x in [17.72,19.41]:b.box(x,-22.39,z,.067,1.94,.067,'e2ae28')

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
