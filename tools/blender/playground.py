"""Rivermead, south of the classrooms. See S02 and S43–S48.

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
            b.face(layer(j,0,.504,length,.504),'b2b5af')
            b.face(layer(j,0,.468,0,.536),'e4e4d8')
            b.face(layer(j,length,.536,length,.468),'e4e4d8')
            ribs=round(length/.173)
            for k in range(ribs):
                x=length*(k+.5)/ribs
                b.face(layer(j,x-.044,.504,x-.028,.545),'bdc0b8')
                b.face(layer(j,x-.028,.545,x+.028,.545),'ebe9db')
                b.face(layer(j,x+.028,.545,x+.044,.504),'949894')


def tunnels(b):
    p=[(-4,-1.35),(-1.38,1.33),(1.32,-1.31),(3.94,1.26)]
    for u,v in zip(p,p[1:]):tube(b,u,v)
    for i in [1,2]:
        with b.at(*p[i]):
            # Square turn with open connections, bright side panels.
            s=1 if i==1 else -1
            b.box(0,0,.106,1.07,1.03,.1,OAK)
            b.box(0,s*.379,.116,1.13,.233,1.12,YELLOW if i==2 else WORN)
            b.box(0,0,1.19,1.14,1.08,.091,'c0af8d')
            for sign in (-1,1):b.post(.52*sign,s*.29,-.18,.079,1.5,WOOD,6)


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


def panels(b):
    # Groups flanking the two inner courts, with space between modules.
    # S43 shows their positions. Cell counts and wattage are unknown.
    def group(x,y,j,k,z):
        for u in range(j):
            for v in range(k):
                X,Y=x+u*1.87,y+v*1.11
                b.box(X,Y,z-.17,1.85,1.102,.181,'bdbcb4')
                b.box(X,Y,z,1.751,1.008,.037,'34445b')
                b.box(X,Y,z+.038,.027,.963,.009,'728399')
    # Narrow flat roofs frame the open courts. Site z is that of the
    # main building. Vertical posts support the covered walkways.
    for x,y,w,d in [(-18.88,-2.39,4.94,12.81),(-10.94,-7.87,11.86,1.9),
                      (-13.19,7.53,15.22,11.12),(18.78,1.75,5.13,22.24),
                      (11.1,10.89,12.18,6.18),(11.13,-7.81,12.1,2.08)]:
        b.box(x,y,3.21,w,d,.295,'898b88',base=True)
        n=round(max(w,d)/3.63)
        for j in range(n+1):
            t=j/n-.5
            X,Y=(x+t*w,y+(.5*d if y<0 else -.5*d)) if w>d else (x+(.5*w if x<0 else -.5*w),y+t*d)
            b.post(X,Y,-.19,.079,3.56,IRON)
    group(-18.94,3.79,7,4,3.65)
    group(-20.01,-7.94,1,10,3.665)
    group(-18.11,-8.02,7,1,3.65)
    group(6.21,9.92,8,2,3.65)
    group(19.91,-7.18,1,15,3.665)
    group(6.51,-8.194,7,1,3.65)
    # The white roof lantern on the east side is a separate feature.
    for x in [8.86,16.02]:
        for y in [-7.21,-2.65]:b.post(x,y,-.147,.076,3.68,IRON)
    b.box(12.46,-4.94,3.49,7.53,4.98,.59,'cacbc4',base=True)
    b.hip(12.46,-4.96,4.062,7.29,4.81,.704,'78818b',1,trim='e9e8e2',tex=GLASS,over=.05)
    for i in [-1,0,1]:
        for s in [-1,1]:
            b.beam((12.46+i*1.21,-4.96,4.811),(12.46+i*2.11,-4.96+2.453*s,4.088),.073,WHITE)
            if i:
                b.beam((12.46+i*1.21,-4.96,4.81),(12.46+i*3.696,-4.96+2.46*s,4.08),.089,WHITE)
