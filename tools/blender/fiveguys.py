"""Winnersh, car park south of Showcase. See research/valley.md.

Site plan R8, existing elevations and sign schedule Rev L are read together.
X east along the shopfront, Y towards the cinema. Ground floor is at 39.955
on the elevation. A former parking aisle runs under this unit in older years.
Window divisions, finishes, loose objects and mechanical plant are estimates.
"""
from masonry import *
from inn import lettering

RED='c51e35'
CAP='cd2539'
WALL='37424c'
SEAM='29333a'
STONE='996053'
FASCIA='d0cfd1'
POST='262b30'
WHITE='fffcf2'
PANE='537380'


def sign(b,x,y,z,width=2.45):
    for word,dz,w,h in [('FIVE',.51,.86,.54),('GUYS',-.16,1,.54),('DRIVE THRU',-.73,1,.245)]:
        lettering(b,word,x,y,z+dz*width/2.45,w*width,h*width/2.45,WHITE)


def panel(b,x,y,w,d,h,col):
    # Long horizontal joints on aluminium panels. Narrow panels on the
    # projecting drive-through bays and the return beside the main door.
    b.box(x,y,-.04,w,d,h-.05,col,top='949597')
    for z in range(1,int(h)):
        b.box(x,y,z-.02,w+.019,d+.019,.028,'891d2d' if col==RED else SEAM)
    b.box(x,y,h-.146,w+.091,d+.091,.161,CAP)
    b.flat(x,y,h+.017,w-.223,d-.223,'858a8e')


def glass(b,x,y,w,n,sill=.02,head=3,door=False):
    b.front(x,y,sill,w,head-sill,POST)
    g=(w-.08)/n
    for j in range(n):
        u=x+(j-(n-1)*.5)*g
        b.front(u,y-.022,sill+.054,g-.068,head-sill-.1,PANE,GLASS)
        if sill<.2:
            b.front(u,y-.024,2.208,g-.065,head-2.26,'395460',GLASS)
        if door:
            px=u+(g*.5-.148)*(1 if not j else -1)
            b.post(px,y-.117,.75,.021,.78,FASCIA)
            for dz in [.79,1.49]:b.box(px,y-.077,dz,.048,.096,.037,FASCIA)
    if sill<.2:b.box(x,y-.042,2.14,w,.073,.061,POST)
    b.box(x,y-.06,sill-.031,w,.103,.059,SEAM)
    for j in range(n+1):b.box(x+(j-n*.5)*g,y-.032,sill,.061,.065,head-sill,POST)


def rail(b,x,y,xx,yy,z=0,end=0,n=5):
    for j in range(n+1):
        t=j/n
        b.post(x+(xx-x)*t,y+(yy-y)*t,z+(end-z)*t,.027,1.094,POST,6)
    for h in [.14,.66,1.065]:
        b.beam((x,y,z+h),(xx,yy,end+h),.042,SEAM)


def approach(b):
    # Steps on the east and the long switchback-free ramp on the west.
    b.box(5.55,7.052,-.224,4.38,2.54,.225,SEAM,top='b1aaa3')
    b.box(5.55,5.82,-.34,4.38,1.22,.318,POST)
    for j in range(7):
        h=(j+1)*.159
        b.box(8.12+j*.314,7.1,-h-.28,.318,1.92,.28,'7f7970',top='beb5a8')
    for y in [6.17,8.035]:
        rail(b,7.72,y,10.1,y,0,-1.1,3)
    rail(b,3.49,8.281,7.72,8.281,n=3)
    for x in [3.6,5.53,7.47]:
        b.box(x,8.141,-1.44,.138,.143,1.34,POST)
    # The rail follows the walking surface, even in the Blender download.
    for y in [6.8,8.294]:
        rail(b,-6.8,y,3.46,y,-1.046,0,7)
        b.beam((-6.8,y,-1.118),(3.46,y,-.072),.101,POST,.19)
    b.beam((-6.8,7.55,-1.1),(3.46,7.55,-.054),1.54,'a7a6a1',.098)
    for j in range(1,7):
        b.box(3.4-j*1.43,7.55,-1.45,.1,1.44,1.32-j*.143,'424548')
    # Terrace beyond the glazed gable.
    b.box(14.19,1.352,-.23,4.57,7.99,.23,SEAM,top='b1a597')
    for x in [12.38,14.26,16.31]:
        for y in [-2.55,1.24,5.2]:b.box(x,y,-1.41,.12,.14,1.21,POST)
    rail(b,16.41,-2.59,16.41,5.26,n=6)
    rail(b,11.94,5.26,16.41,5.26,n=3)
    rail(b,13.07,-2.59,16.41,-2.59,n=2)
    for j in range(6):
        b.box(12.49,-2.78-j*.315,-(j+1)*.17-.19,1.13,.33,.185,'989188',top='b9b4a8')
    rail(b,13.07,-2.59,13.07,-4.57,0,-1.,2)


def roof(b):
    # Approximate ventilation to the kitchen end. The proposed array is
    # a separate document clue. No survey was located confirming installation.
    b.box(-6.78,1.788,5.041,2.42,2.917,1.08,'aeb4b5',top='c4c5c1')
    for i in range(8):b.box(-6.78,.305,5.15+i*.104,2.31,.09,.056,'60696b')
    for u in [-7.36,-6.28]:
        for v in [1.19,2.48]:
            b.post(u,v,6.121,.442,.06,'535d61',12)
            b.post(u,v,6.182,.148,.06,'91979b',8)
    for x,y,xx,yy in [(-6.75,.7,-6.75,-2.28),(-6.75,-2.28,-9.4,-2.28),(-5.61,1.41,-4.35,1.41)]:
        b.beam((x,y,5.495),(xx,yy,5.495),.53,'969fa1',.5)
    b.box(-9.6,-2.57,5.02,1.74,1.5,.8,'b2b5b7')
    for v in [-3.47,-1.87]:b.post(-4.17,v,5.036,.373,.66,'778688',12)
    for pos in [-4.11,3.04,8.54]:
        b.box(pos,-.51,5.025,.102,8.63,.039,'71767b')

def diner(b):
    b.box(0,0,-1.865,23.58,10.49,1.84,STONE,BRICK)
    # Openings under the raised deck shown on the elevation.
    for sd in [-1,1]:
        for x in [-9.72,-4.72,.28,5.28,10.28]:
            b.box(x,sd*5.27,-.89,1.043,.08,.446,'372e29')
            b.box(x,sd*5.287,-.456,1.18,.167,.076,'b5a595')
    panel(b,0,0,23.75,10.62,5,WALL)
    # North face. Turn the pen towards the cinema.
    with b.at(0,0,pi):
        panel(b,-5.55,-5.304,4.672,1.08,6,RED)
        b.box(-5.55,-5.855,.012,3.45,.135,3.1,POST)
        glass(b,-5.55,-5.938,2.193,2,door=True)
        glass(b,-9.669,-5.344,3.552,3)
        glass(b,.497,-5.344,7.377,7)
        b.box(-3.9,-6.081,2.94,17.4,2.09,.187,FASCIA)
        sign(b,-5.55,-5.918,4.408)
        for x in [-11.3,4.36,9.75]:
            b.box(x,-5.357,0,.025,.056,4.9,SEAM)
    # Projecting serving windows to the south.
    for x,w in [(-2.847,4.04),(9.937,4.024)]:
        b.box(x,-5.89,-1.09,w-.34,1.6,1.11,STONE,BRICK)
        panel(b,x,-5.721,w,1.884,6,RED)
        glass(b,x,-6.704,2.95,3,.745,3.)
        b.box(x,-6.977,.734,3.199,.586,.096,FASCIA)
        b.box(x,-6.736,2.962,4.94,1.55,.178,FASCIA)
    sign(b,-2.847,-6.73,4.401)
    with b.at(0,0,pi*.5):
        glass(b,1.559,-11.91,7.43,6,door=False)
        b.box(3.618,-11.915,0,1.15,.081,2.269,POST)
        glass(b,3.616,-11.977,1.046,1)
        panel(b,-3.371,-11.886,4.36,.285,6,RED)
        sign(b,-3.381,-12.086,4.41)
        b.box(.158,-12.25,2.933,12.26,1.417,.177,FASCIA)
    # West end, with the small red service wing and single-line sign.
    panel(b,-13.756,2.415,3.939,4.865,2.992,RED)
    b.box(-14.07,2.443,-1.726,3.24,4.843,1.693,STONE,BRICK)
    b.box(-13.819,2.469,2.972,5.11,5.955,.186,FASCIA)
    b.box(-14.38,-.046,.008,1.064,.129,2.191,POST)
    with b.at(0,0,-pi*.5):
        b.box(0,-12.165,2.957,10.31,1.033,.181,FASCIA)
        glass(b,3.011,-11.926,1.275,1)
        lettering(b,'FIVE GUYS',0,-11.957,4.033,4.708,.60,WHITE)
        for j in range(6):b.box(3.,-12.866-j*.305,-.34-j*.149,1.45,.315,.198,SEAM,top='90867b')
        b.box(3.,-12.291,-.19,1.48,.777,.184,SEAM)
        for side in [-1,1]:
            rail(b,3+side*.71,-12.763,3+side*.71,-14.563,.01,-.9,3)
    # Timber enclosure and the line of waste bins in the January photograph.
    for j in range(22):b.box(-15.267,-4.75+j*.135,-1.49,.09,.129,2.265,'b69a71',TIMBER)
    for j in range(5):
        x=-13.6-.385*j
        b.box(x,-4.754,-1.28,.359,.091,2.064,'a48c69',TIMBER)
    # Discrete vertical seams and two small downlights under the
    # north canopy. The number of panels is estimated from the photos.
    for x in [-8.86,-5.86,-2.86]:
        b.box(x,5.337,0,.027,.064,4.817,SEAM)
    for x in [-10.84,-7.28,.39,3.94,7.29]:
        b.box(x,-5.338,0,.035,.061,4.78,SEAM)
    for j in range(2):b.post(3.8+3.4*j,6.584,2.902,.155,.051,WHITE,10)
    roof(b)
    approach(b)

def menu(b,x,y,angle):
    with b.at(x,y,angle):
        b.box(0,0,-.36,1.36,.33,2.34,POST)
        b.box(0,0,.504,1.385,.343,1.487,RED)
        b.front(0,-.191,.535,1.318,1.312,SEAM)
        for j in [-1,0,1]:
            b.front(j*.424,-.2,.56,.387,1.223,'eee1ce')
            b.front(j*.424,-.209,1.562,.386,.18,'b42b32')
            for i in range(3):b.front(j*.424,-.218,.715+i*.257,.24,.068,'998071')


def order(b):
    # Approved 12 x 9 m wing roof, three central supports, two 4.5 m
    # halves and two communication boxes. Curves between ribs estimated.
    for y in [-5.88,0,5.88]:
        b.post(0,y,-.56,.107,5.56,RED,10)
        b.post(0,y,-.36,.216,.56,POST)
        for x in [-3.38,3.38]:
            b.beam((0,y,4.94),(x,y,3.58),.09,RED)
    for side in (-1,1):
        def point(j,y,z=0):
            u=j/9
            return (4.5*side*u,y,2.3+3.06*u-1.86*u*u+z)
        for j in range(9):
            ps=[point(j,-6),point(j+1,-6),point(j+1,6),point(j,6)]
            b.face(ps[::side],'4a535b')
            b.face([(x,y,z-.079) for x,y,z in ps][::-side],'363d44')
            for y in [-6,0,6]:
                b.beam(point(j,y,-.03),point(j+1,y,-.03),.106,RED if y else POST)
        b.beam(point(9,-6),point(9,6),.103,RED)
    b.beam((0,-6,4.96),(0,6,4.96),.082,RED)
    for y in [-6,6]:
        b.box(0,y,3.264,2.17,.106,.41,RED)
        with b.at(0,y,pi if y>0 else 0):
            lettering(b,'FIVE GUYS',0,-.095,3.475,1.829,.246,WHITE)
    # Cars travel towards -Y. The driver is on the right, nearest the
    # order speaker on their side of each island.
    for x in [-4.42,.11]:
        for y in [4.12,-.055]:menu(b,x,y,radians(118))
        b.box(x,-4.001,-.34,.228,.482,1.745,RED)
        b.box(x+.111,-4.001,.94,.069,.32,.387,POST)
        for j in range(5):b.box(x+.153,-4,1.01+j*.052,.021,.25,.013,'84959a')
        for y in [-4.91,-3.18]:
            b.post(x,y,-.36,.076,1.249,SEAM)
            b.post(x,y,.769,.078,.082,WHITE)


def limit(b):
    # Rev L item 04 is 9.5 m across and supported above both lanes.
    b.box(0,0,3.016,9.50,.5,.384,RED)
    for side in [-1,1]:
        with b.at(side*4.49,0,pi*.5):
            b.box(0,0,-.39,.5,.515,3.409,RED)
            b.box(0,0,-.254,.54,.542,.47,'666970')
            for j in [0,pi]:
                with b.at(0,0,j):
                    b.front(0,-.263,.388,.094,2.191,WHITE)
        for j in [0,pi]:
            with b.at(side*4.49,0,j):
                for k,word in enumerate(['FIVE','GUYS']):
                    lettering(b,word,0,-.284,2.045-k*.32,.448,.254,WHITE)
        mid=side*2.52
        b.box(mid,0,2.762,2.5,.073,.132,WHITE)
        for u in [-1.1,1.1]:b.post(mid+u,0,2.857,.011,.172,POST)
        for j in range(9):b.box(mid-1.116+j*.272,0,2.752,.117,.084,.146,RED)
    with b.at(0,0,pi):
        lettering(b,'DRIVE THRU',0,-.302,3.201,1.718,.238,WHITE)


def pole(b):
    b.box(0,0,-.5,.25,.25,7.103,POST)
    b.box(0,0,6.401,1.8,.34,1.599,RED)
    for a in [0,pi]:
        with b.at(0,0,a):sign(b,0,-.223,7.235,1.43)


def guide(b):
    b.post(0,0,-.46,.057,.74,RED,8)
    b.box(0,0,.201,.8,.19,1.413,RED)
    b.front(0,-.103,.267,.687,.846,POST)
    b.front(0,-.116,.53,.046,.352,WHITE)
    for s in [-1,1]:b.beam((0,-.119,.919),(s*.122,-.119,.784),.037,WHITE)
    for text,z,width in [('FIVE',1.491,.518),('GUYS',1.306,.587)]:
        lettering(b,text,0,-.128,z,width,.142,WHITE)


    for text,z in [('DRIVE',.445),('THRU',.317)]:lettering(b,text,0,-.136,z,.369,.086,WHITE)
    # Two small stop signs visible to the left of the arrow in T50.
    for x in [-.823,-4.177]:
        with b.at(x,-1.106,pi):
            b.post(0,0,-.44,.036,1.816,'7e8485')
            def octagon(r,y):
                return [(r*cos(a*pi/8),y,1.302+r*sin(a*pi/8)) for a in range(1,16,2)]
            b.face(octagon(.354,.017)[::-1],'8e9295')
            b.face(octagon(.354,-.041),WHITE)
            b.face(octagon(.319,-.051),RED)
            lettering(b,'STOP',0,-.081,1.302,.477,.13,WHITE)

def barriers(b):
    """T49. Temporary tube fence, mesh, ballast feet and red pedestrian
    barriers before the January opening. Extents along the site are estimates.
    Datum = the finished floor. Each panel steps with the terrain."""
    metal='adb1b4'
    def run(x0,y0,z0,x1,y1,z1):
        length=hypot(x1-x0,y1-y0)
        n=round(length/3.44)
        w=length/n
        with b.at(x0,y0,atan2(y1-y0,x1-x0)):
            for j in range(n):
                z=z0+(z1-z0)*(j+.5)/n
                with b.at(w*(j+.5),0,0,z):
                    b.box(-w*.5,0,-.126,.243,.643,.274,'4e4f4f')
                    b.box(0,0,.176,w-.061,.035,.035,metal)
                    b.box(0,0,1.984,w-.146,.036,.039,metal)
                    for s in [-1,1]:
                        b.post((w-.066)*.5*s,0,-.066,.02,1.964,metal,6)
                        b.beam(((w-.063)*.5*s,0,1.893),((w-.216)*.5*s,0,2),.039,metal)
                    for k in range(1,12):b.box((k/12-.5)*w,0,.176,.012,.014,1.793,'919799')
                    for h in [.707,1.337]:
                        b.box(0,0,h,w-.067,.013,.013,'979d9f')
                    if j%5==2:
                        b.box(.476,0,1.043,.571,.052,.331,'e9e5d5')
                        b.box(.476,0,1.326,.575,.061,.121,'a33132')
                        for k in range(3):b.box(.476,0,1.158+.042*k,.394,.061,.023,'78767a')
    run(-20,6.24,-1.067,-19.93,-6.75,-.802)
    run(-19.93,-6.75,-.802,-13.32,-13.4,-.469)
    run(-13.32,-13.4,-.469,-3.21,-15.64,-.281)
    run(-3.21,-15.64,-.281,9.98,-15.64,-.299)
    run(9.98,-15.64,-.299,19.64,-14.51,-.621)
    run(19.64,-14.51,-.621,28.33,-11.48,-1)
    for i in range(3):
        with b.at(-6.3+i*2.019,-10.227,.032,-.211):
            for x in [-.751,.751]:b.box(x,0,-.167,.21,.551,.317,'373938')
            b.box(0,0,.702,2.014,.11,.189,'c33b37')
            b.box(0,0,.172,2.014,.11,.117,'bd3b34')
            for k in range(10):
                b.box(.214*(k-4.5),0,.272,.083,.091,.442,'cb3931')
                if k%2:b.box(.214*(k-4.5),0,.743,.218,.119,.113,'e9e5da')



def bins(b):
    for j in range(6):
        y=.61+j*.73
        b.box(-16.28,y,-1.287,.656,.602,1.229,'9a2630')
        b.box(-16.28,y,-.073,.715,.651,.08,'aa2534')
        b.box(-16.613,y,-.387,.025,.237,.187,'dfdacf')
