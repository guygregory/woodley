"""Colemans Moor Farm and the pits east of The Moor.

1871 (M01) establishes a farm group. The more detailed M02, M03 and
M05 pick out the cross range and two yards. M14 shows truncated wings,
two tanks and conveyors. Plans give positions, not wall or plant heights.
"""
from masonry import *
from rural import cartshed
from detail import rain, sash


def farmhouse(b):
    # Centre of the northern range. The lower rear limb is integral to
    # the group. A much narrower outbuilding continues to the south-east.
    b.box(0,0,-1,14.21,6.02,6.22,'aa6345',BRICK)
    b.box(0,0,-.37,14.33,6.14,.71,'7d4a37',BRICK)
    b.hip(0,0,5.22,14.21,6.02,2.73,'8d5140',.53,'99583c')
    for x in [-5.17,5.15]:
        b.stack(x,0,6.31,1.48,.76,2.51,'9f5839')
    for a in [0,pi]:
        with b.at(0,0,a):
            rain(b,0,-3.2,5.24,14.53,[-6.61,6.61])
            for j in range(-2,3):
                if not a and j in (-1,0,1,2):continue
                if j or not a:sash(b,j*2.85,-3.015,.93,1.18,1.35)
                else:b.door(0,-3.02,.11,1.15,2.13,'334431')
                sash(b,j*2.85,-3.015,3.27,1.12,1.39)
    b.box(0,3.47,-.52,2.13,.986,.62,'a79b84')
    b.box(0,3.39,2.35,2.05,.81,.17,CREAM)
    for x in [-.84,.84]:
        b.box(x,3.66,.1,.13,.13,2.27,CREAM,TIMBER)
    with b.at(.5,-6):
        b.box(0,0,-1,7.62,8.02,5.77,'a96346',BRICK)
        b.hip(0,0,4.77,7.62,8.02,2.38,'965544',0,'a4603e')
        for a in [pi/2,-pi/2]:
            with b.at(0,0,a):
                for x in [-1.93,1.63]:
                    for z in [.85,2.99]:b.window(x,-3.82,z,1.28,1.26,CREAM,3,2)
        b.door(-1.72,-4.02,.07,1,2.04,'534f38')
        b.window(.83,-4.02,1.11,1.62,.99,CREAM,3)
        b.stack(-1.61,-2.37,4.8,.82,.68,2.23)
    with b.at(5.49,-7.49):
        b.box(0,0,-1,3.52,4.81,3.72,'a1583d',BRICK)
        b.hip(0,0,2.72,3.52,4.81,1.23,'79432f',0,'925638')
        b.window(.22,-2.45,.94,1.49,1.24)
    with b.at(12.8,-13.8,-.3):
        cartshed(b,3,2.94,6.02,'9a593c',STONE)
    with b.at(18.93,-9.1,-.67):
        b.box(0,0,-.82,3.08,5.44,3.34,'645042',TIMBER)
        b.hip(0,0,2.52,3.08,5.44,1.22,'644b3d',0,'70533b')
        b.door(0,-2.75,.06,1.16,1.93,'60432e')


def long_barn(b):
    # M02/M05 west range. Almost exactly the same angle on M14.
    with b.at(0,0,pi):cartshed(b,7,4.22,5.18,'8d4a36','887660')
    with b.at(-20.02,4.91,1.155):
        b.box(0,0,-.82,16.14,3.21,3.09,'573b2b',TIMBER)
        b.hip(0,0,2.27,16.14,3.21,1.42,'815342',0,'4f4136')
        for x in [-5.61,-1.93,1.93,5.61]:b.door(x,-1.63,.12,2.61,1.92,'665344')
    with b.at(3.22,9,1.58):
        b.box(0,0,-.77,8.12,4.62,3.39,'94452d',BRICK)
        b.hip(0,0,2.62,8.12,4.62,2.17,'875043')
        b.window(1.86,-2.33,.96,1.55,.98)
        b.door(-1.36,-2.33,.04,1,2.06)


def threshing_bay(b,w,d,height,doors,finish='604938',tile='864b34'):
    b.box(0,0,-1,w,d,2.11,'955736',BRICK)
    b.box(0,0,1.11,w,d,height-1.11,finish,TIMBER)
    b.hip(0,0,height,w,d,d*.44,tile,0,finish)
    for s in [-1,1]:
        with b.at(0,0,pi if s>0 else 0):
            for x in doors:
                for k in [-1,1]:
                    xx=x+k*.84
                    b.box(xx,-d/2-.062,.015,1.66,.117,height-.19,'4c3a2c',TIMBER)
                    for z in [.18,height-.44]:
                        b.box(xx,-d/2-.129,z,1.66,.047,.174,'745741',TIMBER)
                        b.box(xx+k*.45,-d/2-.17,z+.02,.74,.051,.089,IRON)
                    b.beam((x,-d/2-.14,.21),(x+k*1.54,-d/2-.14,height-.37),.123,'70523f',tex=TIMBER)
            rain(b,0,-d/2-.18,height,w+.4,[-w*.46,w*.46])


def cross_range(b):
    # Persistent east–west body and the northern heel at the junction.
    with b.at(-6.72,0):
        threshing_bay(b,25.54,6.49,3.54,[-7.4,1.28])
    with b.at(12.86,0):
        threshing_bay(b,13.55,6.97,4.19,[2.15],'69503e')
    with b.at(7.51,7.57,pi/2):
        threshing_bay(b,9.19,7.14,3.56,[.37],'795339','975c39')
    for x in [-17.74,-14.26]:
        b.box(x,5.06,-.77,3.46,3.54,3,'99492f',BRICK)
        b.hip(x,5.06,2.23,3.46,3.54,1.21,'744934',0,'714734')


def wings(b):
    # These additional arms are visible on the earlier large-scale plans.
    with b.at(6.42,24.1,pi/2):
        threshing_bay(b,24.17,8.74,4.03,[-7.37,5.88])
    with b.at(7.49,-10.76,-pi/2):
        threshing_bay(b,14.61,7.13,3.54,[-1.54])
    with b.at(-8.62,-10.15,-pi/2):
        cartshed(b,4,3.39,4.62,'8c4a37','7c6661')
    with b.at(22.89,0):
        b.box(0,0,-.76,3.17,8.23,3.46,'604734',TIMBER)
        b.hip(0,0,2.7,3.17,8.23,1.3,'64594a',0,'654532',tex=SLATE)
        b.door(0,-4.14,.04,1.94,2.05,'49362b')


def conveyor(b,p,q):
    a=atan2(q[1]-p[1],q[0]-p[0])
    length=hypot(p[0]-q[0],p[1]-q[1])
    span=int(length/10)+1
    deck=lambda x:p[2]+(q[2]-p[2])*x/length
    with b.at(*p[:2],a):
        for y in [-.876,.876]:
            for dz in [-.42,.405]:
                b.beam((0,y,p[2]+dz),(length,y,q[2]+dz),.109,'875234')
        b.beam((0,0,p[2]+.27),(length,0,q[2]+.27),1.58,'463c31',.15)
        for j in range(span):
            x=length*j/span
            for y in [-.801,.801]:
                b.box(x,y,-2,.156,.167,deck(x)+1.61,'594e43')
                b.beam((x,y,.21),(x,-y,deck(x)-.46),.094,'71523b')
                for k in range(4):
                    u=x+length/span*k/4
                    v=u+length/span/4
                    h=.397 if k%2 else -.397
                    b.beam((u,y,deck(u)+h),(v,y,deck(v)-h),.091,'a16c48')
            for k in range(4):
                u=x+length/span*k/4
                b.box(u,0,deck(u)-.27,.146,1.83,.141,'645548')
        for x in [.31,length-.31]:
            b.box(x,0,deck(x)-.124,.59,2.04,.61,'69645d')


def hopper(b,x,y,w,d,h):
    z=h*.57
    b.box(x,y,-1,w,d,1.29,'928879')
    b.box(x,y,z,w,d,h-z,'997d59')
    b.box(x,y,h-.53,w+.16,d+.16,.43,'735441')
    b.hip(x,y,h,w,d,2.01,'7f8180',0,'958165',tex=SLATE)
    for s in [-1,1]:
        for j in [-1,0,1]:
            b.box(x+j*w*.459,y+s*d*.478,-1.12,.208,.199,h+1.11,'534d42')
        b.beam((x-w*.45,y+s*d*.47,.21),(x,y+s*d*.47,z),.18,'5f5546')
        b.beam((x+w*.45,y+s*d*.47,.21),(x,y+s*d*.47,z),.18,'5f5546')
        b.box(x,y+s*d*.491,z+.27,w+.41,1.15,.178,'5e584d',base=True)
        for j in range(9):
            b.box(x+(j/8-.5)*w,y+s*(d/2+.422),z+.34,.05,.049,1,'4c4a43')
        b.box(x,y+s*(d/2+.422),z+1.3,w,.059,.052,'4c4a43')
    b.post(x,y,.44,.61,z,'534839',8,1.85)
    for j in range(4):
        with b.at(x,y,j*pi/2):
            b.window(0,-(w if j%2 else d)*.5-.012,z+1.37,2.62,1.09,'cfbe9b',5,2)


def works(b):
    # The two small tanks are on opposite sides of the belt. We use
    # a generic screening shed, belt frames, chutes and stockpiles.
    for y,w in [(4.12,3.67),(-.21,4.78)]:
        b.box(0,y,-.84,w,2.51,2.98,'656760')
        b.box(0,y,2.11,w+.18,2.68,.173,'493c34')
        b.flat(0,y,2.293,w-.13,2.36,'797465',GLASS)
        for x in [-w*.48,0,w*.48]:
            for s in [-1,1]:b.box(x,y+s*1.262,0,.099,.098,2.22,'996849')
    conveyor(b,(-12,.68,4.47),(18.44,3.26,5.25))
    conveyor(b,(-12,-.59,4.18),(-3.21,-34.16,4.11))
    conveyor(b,(1,-5.21,2.87),(28.93,-28.99,5.63))
    conveyor(b,(18,3.37,5.3),(51.06,6,4.32))
    hopper(b,-11,1,10.96,10.06,8.74)
    hopper(b,18,3.23,8.68,5.64,7.71)
    for x,y,z,r in [(-4,-33,4.11,7),(29,-29,5.63,8),(14,-27,2.72,5.1),(32,17,3.18,5.37)]:
        for i in range(6):
            dx=b.rand.uniform(-1,1)
            b.post(x+dx,y+b.rand.uniform(-1,1),-1,r*(1-abs(dx)*.28),
                   z-.27-abs(dx)*1.34,shade('b39770',1.05-abs(dx)*.123),9,.53)
    for x in [-2,2]:
        b.box(51+x,6,-1,.41,3,1.54,'927f66')
        b.box(51+x,6,0,.22,2.43,4.65,'69513a')
    b.box(51,6,4.53,4.38,3.91,.27,'6a5847',base=True)


def belt(b):
    # North run, from [1364,402] to [1392,553]. Beyond the surveyed
    # break the destination cannot be reconstructed from this sheet.
    conveyor(b,(-14,-75.5,4.32),(14,75.5,1.39))
    b.box(14,75.5,-2,3.1,3.1,3.42,'87765f')
    b.box(14,75.5,1.42,3.32,3.32,.64,'836745')
    b.box(14,75.5,2.06,2.97,2.97,.14,'5d5147')


def pylon(b):
    # M14 and M22. The three pairs of arms can be seen against the sky
    # in P07. A single lattice pattern is scaled to the local EA returns.
    steel='80837c'
    levels=[(0,3.15),(2.7,2.62),(6.21,2.04),(9.4,1.58),(12.08,1.17),
            (14.28,1.03),(16.31,.91),(18.32,.82),(20.51,.74),(22.41,.69),
            (24.69,.624),(26.33,.533),(28.43,.452),(30,.163)]
    for j in range(4):
        with b.at(0,0,j*pi/2):
            b.box(3.15,3.15,-1,.984,.987,1.33,'978d7c')
            for i,(z,r) in enumerate(levels[:-1]):
                h,d=levels[i+1]
                b.beam((r,r,z),(d,d,h),.145 if i<4 else .115,steel)
                b.beam((r,r,z),(-r,r,z),.094,'646e6a')
                for k in [-1,1]:
                    b.beam((k*r,r,z),(-k*d,d,h),.093 if i<6 else .077,steel)
            b.box(0,0,29.96,.34,.32,.15,'5b5f55')
    for z,w,r in [(16.31,4.41,.91),(20.51,5.19,.74),(24.69,4.23,.624)]:
        for a in [0,pi]:
            with b.at(0,0,a):
                for s in [-1,1]:
                    b.beam((r,s*r,z),(w,s*.33,z),.15,steel)
                    b.beam((r,s*r,z+2),(w,s*.33,z),.108,steel)
                    for i in range(3):
                        t=(i+1)/4
                        x=r+(w-r)*t
                        y=s*(r+(.33-r)*t)
                        b.beam((x,y,z),(x,y,z+2-2*t),.077,steel)
                b.box(w-.1,0,z-.15,.46,.76,.201,'666f6c')
                b.post(w,0,z-1.46,.088,1.44,'333a39',6)
                for i in range(9):b.post(w,0,z-1.39+i*.138,.194,.095,'556766',7,.091)
