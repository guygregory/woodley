"""Rivermead, south of the classrooms. See S02 and S43–S49 and D84.

All dimensions are interpretive exterior geometry for the atlas. Use only
as a reconstruction. The photographs are not redistributed or textured
onto the models. In particular, no figures are modelled.
"""
from masonry import *

OAK='876649'
WORN='a28661'
YELLOW='ebbd30'
REDPOST='af3430'
BLUE='568d9e'
ZINC='d2d2c8'
TYRE='3b3633'


def fence(b,w,d,gate,gate_width):
    # Horizontal timber rails, with the gate on the classroom side.
    def run(x,y,a,n):
        if n<=0:return
        count=max(1,round(n/2.31))
        with b.at(x,y,a):
            for j in range(count):
                b.box(j*n/count,0,-.26,.102,.117,1.34,OAK,TIMBER)
            for z in (.29,.85):
                b.box(n/2,0,z,n,.078,.14,'6f533e',TIMBER)
    u,v=w/2,d/2
    run(-u,-v,0,w)
    run(u,-v,pi/2,d)
    run(u,v,pi,u-gate-gate_width/2)
    run(gate-gate_width/2,v,pi,u+gate-gate_width/2)
    run(-u,v,-pi/2,d)
    with b.at(gate,v):
        for s in (-1,1):
            b.box(s*gate_width/2,0,-.27,.14,.15,1.49,WOOD,TIMBER)
        for j in range(round(gate_width/.135)):
            b.box(-gate_width/2+.085+j*.135,0,.13,.107,.065,.96,OAK,TIMBER)
        for z in [.22,.94]:b.box(0,.05,z,gate_width,.056,.106,WOOD,TIMBER)
        b.beam((-gate_width/2,.05,.21),(gate_width/2,.05,.94),.107,WOOD)


def tyre(b,c,r,depth,angle=0,rungs=20,studs=False):
    # Open centre, tread shoulders and slightly rounded sidewalls.
    x,y,z=c
    ca,sa=cos(angle),sin(angle)
    def pt(j,scale,h):
        t=j*2*pi/rungs
        u,v=r*scale*cos(t),r*scale*sin(t)
        return x+ca*u+sa*h*depth,y+v,z-sa*u+ca*h*depth
    section=[(.51,-.43),(.86,-.5),(1,-.31),(1,.29),(.88,.49),(.53,.5),(.48,.38),(.48,-.38)]
    for j in range(rungs):
        for i,(a,b0) in enumerate(section):
            d,e=section[(i+1)%len(section)]
            col='262321' if i>=6 else shade(TYRE,.95+.12*(j%2))
            b.face([pt(j,a,b0),pt(j+1,a,b0),pt(j+1,d,e),pt(j,d,e)],col)
        if studs:
            with b.at(x,y,(j+.5)*2*pi/rungs,z):
                with b.at(r-.002,0,.14 if j%2 else -.08,.008):
                    b.box(0,0,-depth*.38,.045,.11,depth*.68,'302f2c')


def stepping(b):
    for i,(x,y) in enumerate([(-2.29,.67),(-.54,.65),(.9,.54),(-.83,-.62),(.61,-.54),(2.11,-.63)]):
        tyre(b,(x,y,.119),.617 if i!=1 else .63,.347,studs=True)


def tube(b,p,q):
    angle=atan2(q[1]-p[1],q[0]-p[0])
    length=hypot(q[1]-p[1],q[0]-p[0])
    # Construct a hollow tube on trestles. Inner surfaces stay visible
    # through the ends. The external ribs catch the directional light.
    with b.at(*p,angle):
        for x in [.16,length-.15]:
            for s in [-1,1]:
                b.post(x,s*.327,-.23,.063,.58,OAK)
            b.box(x,0,.143,.13,.874,.122,'957253',TIMBER)
        def point(i,x,r):
            a=i*2*pi/16
            return (x,cos(a)*r,.704+sin(a)*r)
        def layer(a,x,r,y,s):
            return [point(a,x,r),point(a+1,x,r),point(a+1,y,s),point(a,y,s)]
        for j in range(16):
            b.face(layer(j,length,.468,0,.468),'60615c')
            b.face(layer(j,0,.504,length,.504),'5c6463')
            b.face(layer(j,0,.468,0,.536),'e4e4d8')
            b.face(layer(j,length,.536,length,.468),'e4e4d8')
            ribs=round(length/.173)
            for k in range(ribs):
                x=length*(k+.5)/ribs
                b.face(layer(j,x-.044,.504,x-.028,.545),'737d7b')
                b.face(layer(j,x-.028,.545,x+.028,.545),'afb3ad')
                b.face(layer(j,x+.028,.545,x+.044,.504),'777b72')


def tunnels(b):
    p=[(-4,-1.35),(-1.38,1.33),(1.32,-1.31),(3.94,1.26)]
    for u,v in zip(p,p[1:]):tube(b,u,v)
    for i in [1,2]:
        with b.at(*p[i]):
            # Square turn with open connections, bright side panels.
            s=1 if i==1 else -1
            b.box(0,0,.106,1.07,1.03,.1,OAK)
            b.box(0,s*.379,.116,1.13,.233,1.12,YELLOW if i==2 else BLUE)
            b.box(0,0,1.19,1.14,1.08,.091,'c0af8d')
            for sign in (-1,1):b.post(.52*sign,s*.29,-.18,.079,1.5,WOOD,6)
            for j in range(6):b.box(0,s*.507,.242+j*.179,1.05,.035,.025,shade(YELLOW if i==2 else BLUE,.74))


def tower(b):
    # Timber platform and ladder, with a short yellow slide descending west.
    for x in [-.72,.72]:
        for y in [-.72,.72]:
            b.post(x,y,-.25,.087,2.82,OAK,8)
    for j in range(10):
        b.box(-.697+j*.155,0,1.034,.148,1.58,.107,'987553',TIMBER)
    for x in [-.77,.77]:
        for y in [-.718,.718]:
            b.beam((x,y,2.33),(x,0,2.93),.093,OAK)
        b.box(x,0,2.37,.121,1.5,.085,WOOD,TIMBER)
    for s in (-1,1):
        for j in range(6):
            b.beam((-.871,s*(.07+j*.154),2.87-.107*j),(.871,s*(.07+j*.154),2.87-.107*j),.198,'706457',.073,TIMBER)
        b.box(0,s*.716,1.52,1.57,.076,.095,WOOD,TIMBER)
    for x in [-.45,.45]:
        b.beam((x,-1.86,-.084),(x,-.693,1.2),.115,OAK)
        b.box(x,-.706,1.174,.079,.077,.72,'225d50')
    for j in range(5):
        b.box(0,-1.715+j*.21,.134+j*.189,.93,.105,.087,WOOD,TIMBER)
    b.box(0,.72,1.152,1.48,.066,.61,'408174')
    b.box(.717,0,1.15,.073,1.47,.67,'457868')
    for j in range(5):
        b.box((j-2)*.27,-.704,1.16,.149,.093,.633,'866240',TIMBER)
    for s in (-1,1):
        b.beam((s*.73,.74,1.79),(s*.73,1.6,2.51),.084,OAK)
        b.beam((s*.73,1.6,2.51),(s*.73,2.24,1.79),.084,OAK)
        b.box(s*.73,2.15,-.27,.091,.105,2.12,OAK)
    b.box(0,1.59,1.038,1.49,1.397,.112,'835c41',TIMBER)
    for s in (-1,1):b.beam((0,1.6,2.51),(0,1.6+s*.71,1.804),1.56,'487342',.062)
    # The slide falls in two stages. Caps keep the edge visible.
    path=[(-.68,1.16),(-1.11,1.102),(-2.77,.29),(-3.44,.19)]
    for (x,z),(u,w) in zip(path,path[1:]):
        b.beam((x,0,z),(u,0,w),.683,YELLOW,.065)
        for side in [-.329,.329]:b.beam((x,side,z+.061),(u,side,w+.061),.079,'e9b72c',.18)
    for y in [-.61,.61]:
        b.beam((.779,y,1.19),(1.846,y,-.083),.11,WOOD)


def frame(b):
    # Sloping sides. The western one has tyres, the eastern side netting.
    for y in [-1.56,1.56]:
        for s in [-1,1]:
            b.beam((1.49*s,y,-.098),(0,y,1.89),.157,OAK,tex=TIMBER)
        b.beam((-1.26,y,.27),(1.26,y,.27),.126,YELLOW)
    b.box(0,0,1.81,.204,3.43,.167,OAK,TIMBER)
    for i in range(4):
        y=-1.147+i*.763
        b.beam((-.04,y,1.8),(-1.41,y,.04),.053,IRON)
        for j in range(3):
            tyre(b,(-.232-j*.44,y,1.507-j*.571),.318,.165,-.937,rungs=12)
    for j in range(10):
        y=(j-4.5)*.328
        b.beam((.08,y,1.793),(1.38,y,.165),.039,'57837a')
    for j in range(7):
        x=.19+j*.187
        b.beam((x,-1.54,1.86-x*1.32),(x,1.54,1.86-x*1.32),.041,'ccded1')
    for y in [-1.56,1.56]:
        b.box(0,y,1.55,.26,.198,.22,TEAL)


def bar(b):
    for x in [-1.59,1.59]:
        b.post(x,0,-.16,.088,2.29,REDPOST,10)
        b.post(x,0,2.06,.098,.17,BLUE,10)
        b.box(x,.106,1.95,.27,.105,.182,YELLOW)
    b.beam((-1.72,0,1.91),(1.72,0,1.91),.134,YELLOW)


def shelter(b):
    # Long freestanding roof in front of the eastern enclosure.
    # Distinct from the nursery proposal in the courtyard.
    for s in (-1,1):
        for j in range(7):
            x=-8.89+j*2.964
            b.post(x,2.904*s,-.29,.068,2.63+.1*s,'edeadf')
            b.box(x,2.904*s,-.125,.154,.158,1.45,'e4b94f' if 0<j<6 else IRON)
        b.box(0,2.904*s,2.18+.1*s,18.18,.123,.237,'e5e2d7')
    for j in range(13):
        x=(j-6)*1.481
        b.beam((x,-3.061,2.206),(x,3.061,2.401),.076,'c5c8c6',.17)
    for i in range(48):
        x=-9.15+i*.38125
        b.face([(x,-3.164,2.314),(x+.38125,-3.164,2.314),(x+.38125,3.164,2.52),(x,3.164,2.52)],'f2f1e8')
        b.beam((x,-3.165,2.333),(x,3.165,2.546),.042,'c9cbc9',.06)
    for x in [-9.15,9.15]:
        b.beam((x,-3.18,2.297),(x,3.18,2.504),.142,'f8f3de')
    for s in [-1,1]:
        b.box(0,3.164*s,2.282+.103*s,18.38,.112,.163,'efebdf')


def gazebo(b):
    # Timber, hexagonal open shelter with half-height infill on three sides.
    p=[(2.05*cos(t*pi/3),2.05*sin(t*pi/3)) for t in range(6)]
    b.shell(p,-.22,.32,'9f886b',TIMBER)
    for i,(x,y) in enumerate(p):
        u,v=p[(i+1)%6]
        b.post(x,y,-.23,.097,2.245,OAK,6)
        if i in [0,1,2,4]:
            for j in range(6):
                b.beam((x,y,.171+.132*j),(u,v,.171+.132*j),.126,'937358',.12,TIMBER)
            b.beam((x,y,.989),(u,v,.989),.178,OAK,.091,TIMBER)
        b.beam((x,y,1.877),(u,v,1.877),.178,WOOD)
        b.beam((x,y,1.54),(.827*x+.173*u,.827*y+.173*v,1.895),.1,OAK)
        a,b0=(x*1.092,y*1.092,1.955),(u*1.092,v*1.092,1.955)
        b.face([a,b0,(0,0,3.14)],'675a48',SLATE)
        b.beam(a,b0,.135,WOOD)
        b.beam(a,(0,0,3.153),.084,OAK)
    b.post(0,0,3.124,.142,.13,WOOD,6)


def boat(b):
    # The outline and the school’s word “boat” are evidence. Its
    # construction, finish and little cross benches are illustrative.
    p=[(-1.79,-.635),(.54,-.66),(1.31,-.433),(1.97,0),(1.31,.433),(.54,.66),(-1.79,.635)]
    b.shell(p,-.121,.27,'6c8d97',TIMBER,top='ad936e')
    for j,(x,y) in enumerate(p):
        u,v=p[(j+1)%len(p)]
        b.post(x,y,.052,.085,.756,OAK,6)
        for n in range(4):
            b.beam((x,y,.219+n*.134),(u,v,.219+n*.134),.095,'406a76' if n<3 else CREAM,.13,TIMBER)
    for x in [-1.26,.74]:b.box(x,0,.437,.46,1.113,.093,CREAM,TIMBER)


def planters(b):
    # The coloured zigzags on the paving in S43 are benches between planters.
    for a in [0,pi*.45]:
        with b.at(0,0,a):
            b.box(1.23,0,.426,1.683,.47,.093,YELLOW,TIMBER)
            b.box(2.48,0,-.19,.911,.911,.799,'7897ad')
            b.post(2.48,0,.61,.351,.27,'779247',8,top=.2)
    b.box(0,0,-.19,.911,.911,.788,'7897ad')
    b.post(0,0,.607,.337,.265,'789247',8,top=.247)

def house(b):
    # D84, S44, S49. A movable toy outside the timber fence. Approximate
    # position on the bright mat, shown only in the latest phase.
    rose='df7988'
    pink='f598a0'
    blue='387fa7'
    b.box(0,0,-.21,1.38,1.12,1.31,rose)
    b.hip(0,0,1.115,1.49,1.19,.336,'b6bfd9',0,loft=pink,trim='949fc6',over=.046)
    for a in (0,pi,-pi/2,pi/2):
        with b.at(0,0,a):
            half=.56 if a in (0,pi) else .69
            w=2.5-2*half
            for i in range(1,9):
                b.box(0,-half-.016,.119*i,w-.126,.036,.024,'bc5364')
            for s in (-1,1):b.box(s*(w/2-.048),-half-.026,-.062,.088,.089,1.19,pink)
            if a==pi:
                b.box(0,-half-.034,.046,.614,.071,.914,'af4655')
                b.front(0,-half-.076,.056,.532,.801,'577999')
                b.front(0,-half-.089,.5,.426,.307,'374b62')
                b.box(.166,-half-.111,.419,.055,.042,.048,'f4d864')
            else:
                y=-half-.069
                b.box(0,y+.033,.42,.452,.061,.44,blue)
                for j in range(8):
                    t=pi*j/8
                    u=t+pi/8
                    b.face([(0,y,.859),(.226*cos(t),y,.859+.193*sin(t)),(.226*cos(u),y,.859+.193*sin(u))],blue)
                for x in (-.116,.116):
                    b.front(x,y-.006,.468,.17,.317,'518fad')
                    for k in range(3):b.front(x,y-.012,.49+.092*k,.149,.015,'397da1')
                b.box(0,y,.405,.505,.076,.035,'4985a9')
                b.box(0,y,.416,.023,.029,.588,'76aac1')
    with b.at(0,-.36,pi/2):
        b.hip(0,0,1.091,.51,.607,.236,'b6bfd9',0,loft=pink,over=.044)
    for j in range(7):
        for s in (-1,1):
            u=(j-3)*.212
            b.beam((u,0,1.462),(u,.625*s,1.138),.041,'c7d0dc')


def low_boxes(b):
    # S44. Two long powder-blue boxes on the hard surface in addition to
    # the three V-shaped seat clusters. Compare the fence line in S43.
    from planting import leafmass
    b.box(0,0,-.124,3.353,.672,.51,'7299b3',top='4c452b')
    for t in [-1,1]:
        b.box(0,t*.321,.345,3.391,.049,.077,'88b5c7')
        for x in [-1.59,-.547,.544,1.59]:b.box(x,t*.333,.019,.034,.035,.376,'6892ac')
    for k in range(8):
        with b.at((k-3.5)*.402,b.rand.uniform(-.11,.11)):
            leafmass(b,(0,0,.513),(.308,.283,b.rand.uniform(.194,.414)),
                     b.rand.choice(['405a31','576b3a','59632f','334f27']),2,.219)
            if k%3==1:
                b.post(.053,.014,.636,.068,.133,'e4c562',6,.113)
                b.post(-.026,-.115,.629,.058,.114,'ae9391',6,.104)

def low_table(b):
    # The yellow square beside the steps. Small items and their colour
    # in the box cannot be distinguished securely.
    for i in range(4):
        with b.at(0,0,i*pi/2):
            b.box(.564,-.564,-.172,.099,.096,.633,'786040',TIMBER)
            b.box(0,-.632,.387,1.302,.089,.107,YELLOW)
            b.box(0,-.542,.241,1.148,.067,.154,BLUE)
    b.box(0,0,.355,1.221,1.221,.092,'eee2bd')
    b.box(.292,.314,.446,.43,.347,.072,'7a9589')
    b.box(-.36,-.067,.445,.293,.421,.083,'b39376')

def outside_seat(b):
    for s in [-1,1]:
        b.box(.804*s,0,-.188,.085,.449,.508,'5c4835',TIMBER)
    for j in range(4):
        b.box(0,(j-1.5)*.116,.312,1.861,.105,.064,'a48452',TIMBER)
