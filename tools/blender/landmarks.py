"""Historic landmarks and objects, placed by catalogue.py. See models/evidence.md."""
from masonry import *
from rivermead import block, classical_windows

def bench(b,x,y,angle=0):
    with b.at(x,y,angle):
        for side in [-.69,.69]:
            for k in [-1,1]:b.beam((side,k*.57,0),(side,k*.155,.77),.113,WOOD)
            b.box(side,0,.29,.13,1.67,.114,WOOD)
        for off in [-.7,.7]:b.box(0,off,.44,1.98,.34,.089,'96704b',TIMBER)
        for j in range(4):b.box(0,(j-1.5)*.191,.74,1.99,.18,.09,'996c51',TIMBER)

def george(b):
    # Road front, three bays and an asymmetrical west gable.
    b.box(0,-2.53,-1,14.19,7.18,6.36,'a25c41',BRICK,top=False)
    b.box(0,-2.53,-.67,14.29,7.24,1,'765444',BRICK,top=False)
    b.box(0,-2.53,2.66,14.32,7.24,.11,'86513d')
    v=[(x,y,5.36) for x,y in rectangle(.02,-2.53,14.67,7.64)]
    p,q=(-7.315,-2.53,8.49),(3.48,-2.53,8.49)
    b.face([v[0],v[1],q,p],'a44f31',TILE)
    b.face([v[1],v[2],q],'98462c',TILE)
    b.face([v[2],v[3],p,q],'a44f31',TILE)
    b.face([v[3],v[0],p],RUSSET,BRICK)
    b.box(.02,-2.53,5.25,14.67,7.64,.12,DARK,top=False)
    b.box(-1.9,-2.53,8.39,10.82,.16,.2,COPING)
    for a,q1 in [(v[0],p),(v[3],p),(v[1],q),(v[2],q)]:
        b.beam(a,q1,.15,DARK if a[0]<0 else COPING)
    for y in [-4.12,-2.53,-.96]:
        b.box(-7.34,y,5.31,.16,.11,2.98-abs(y+2.53)*.82,DARK)
    b.box(-7.34,-2.53,6.32,.16,4.78,.13,DARK)
    b.stack(-7.01,-3.99,3.42,1.17,1.26,5.64,RED)
    for x in [-4.45,0,4.45]:
        b.window(x,-6.12,3.24,1.41 if x else 1.01,1.66,'efe7cd',3 if x else 2,3)
        if x:b.window(x,-6.12,.56,1.63,1.77,'fff4dc',3,3)
    b.door(0,-6.12,0,1.02,2.2,'273c35')
    b.window(0,-6.12,2.21,1.14,.38,CREAM,3,1,False)
    b.box(0,-6.35,2.57,2.8,.84,.16,CREAM)
    b.front(0,-6.19,2.78,3.9,.47,'403a32')
    b.box(0,-6.28,2.94,2.9,.04,.068,CREAM)
    for x in [-6.7,-2.26,2.26,6.7]:
        b.post(x,-6.31,-.01,.054,5.44,IRON,6)
    for s in [-1,1]:
        with b.at(7.1*s,-2.43,s*pi/2):
            for x in [-2.21,1.56]:
                if s<0:continue
                for j in range(2):b.window(x,0,.61+2.61*j,1.38,1.58,'eee7cd',3,3)
    # A hanging sign next to the road, oriented across the main frontage.
    b.post(7.5,-8.44,-1,.115,5.85,IRON,8)
    b.box(7.5,-8.44,4.64,.16,1.97,.12,IRON)
    with b.at(7.5,-8.98,pi/2):
        b.box(0,0,2.76,1.06,.11,1.65,'2c3c39')
        for a in [0,pi]:
            with b.at(0,0,a):
                b.front(0,-.06,2.96,.91,1.19,'dfc995')
                b.front(0,-.08,3,.84,1.11,'334745')
                b.front(0,-.09,3.14,.58,.4,CREAM)
def george_rear(b):
    b.box(-1.3,4.38,-1,9.24,7.84,5.51,'a86548',BRICK)
    b.hip(-1.3,4.38,4.62,9.24,7.84,2.22,'844833')
    b.stack(-.1,4.1,5.58,.81,.8,2.41)
    for x in [-4.04,1.25]:
        for z in [.57,2.94]:b.window(x,8.31,z,1.37,1.16,CREAM,3,2)
    with b.at(-5.93,4.8,-pi/2):
        for u in [-2.18,1.23]:
            for h in [.67,2.98]:b.window(u,0,h,1.28,1.12,CREAM,3,2)
    b.box(-7.08,1.71,2.28,4.23,11.6,.21,IRON)
    for y in (-3.9,.1,3.9,7.1):b.post(-9.01,y,-.56,.11,3.01,DARK)
    for x in [10,13.69,17.19]:
        for y in [-4.32,-1.71,1.1]:bench(b,x,y,pi*.5)
    for x in (-4.57,4.26):bench(b,x,-7.22)
def stable(b):
    block(b,0,0,19.33,7.4,3.03,2.65,'784337')
    for i in range(5):
        b.box((i-2)*3.7,-3.82,0,2.98,.26,2.51,'473732',TIMBER)
        b.box((i-2)*3.7,-3.86,2.53,3.11,.38,.18,'bd966c')
def companions(b):
    brick='ab6140'
    block(b,4.93,0,14.86,9.56,6.22,3.22,'7c4335',brick)
    block(b,-6.2,-.38,9.23,8.54,4.15,2.17,'713e2d',brick)
    block(b,-8.33,4.64,6.9,9.26,3.26,1.79,'754634',brick)
    b.stack(2.15,.11,7.75,1.03,1,2.53)
    b.stack(-8.72,.49,5.31,.82,.75,1.98)
    b.box(4.93,-4.79,.18,14.97,.16,2.51,'f2e2ca')
    b.box(4.93,-4.89,2.76,15.06,.32,.14,'473432')
    for i in range(6):
        u=4.93+(i-2.5)*2.34
        b.window(u,-4.78,3.81,1.43,1.74,'fff6df',3,3)
        if i==1:b.door(u,-4.88,.05,1.38,2.49,'263d40')
        else:b.window(u,-4.88,.65,1.55,1.72,WHITE,3,3)
    b.box(1.5,-4.91,3.01,7.02,.21,.52,'644739')
    for i in range(14):b.front(1.5+(i-6.5)*.45,-5.03,3.16,.29,.24,'eee5cd')
    classical_windows(b,-6.11,-4.65,0,8.2,3,.8,1.7,0)
    for i in [0,1]:
        classical_windows(b,12.36,0,pi/2,8.84,3,.68+3.07*i,1.71)
        classical_windows(b,4.7,4.78,pi,14.19,5,.68+3.07*i,1.71)
    # A separate small outbuilding, appearing on the 1959 plan.
    block(b,14.61,12.7,5.94,3.71,2.34,1.04,'6e5042')
def garden(b):
    for j in range(2):
        for k in range(3):
            x=5.41+(k-1)*4.31
            y=-8.57-j*3.84
            bench(b,x,y)
            b.post(x,y,0,.043,2.36,IRON,6)
            b.post(x,y,2.27,1.63,.71,'2a819f',8,.04,.15)
        for i in range(9):b.post(i*2.04-2.71,-14.1+j*.01,-.17,.088,1.21,'a26c48')
def phone(b):
    red='b82f23'
    b.box(0,0,-.22,.94,.94,2.63,red)
    b.hip(0,0,2.44,.97,.97,.21,red,over=.025)
    for i in range(4):
        with b.at(0,0,i*pi/2):
            b.window(0,-.48,.31,.79,1.75,red,3,8,False,'425567')
            b.front(0,-.494,2.14,.76,.15,CREAM)
            b.front(0,-.50,2.19,.56,.035,IRON)
            b.front(0,-.524,2.39,.16,.081,'e0a645')

def chapel(b):
    buff='dbcaa6'
    b.box(0,0,-.79,9.48,15.16,5.81,buff,BRICK)
    b.hip(0,0,5.06,9.48,15.16,2.43,'52505a',0,buff,tex=SLATE)
    b.box(0,-7.69,-.5,3.26,2.66,7.99,buff,BRICK)
    b.box(0,-7.69,7.42,3.58,2.81,.26,SILL)
    b.post(0,-7.69,7.65,1.65,5.27,'caba9e',8,.073,pi/8)
    b.post(0,-7.69,12.73,.125,.52,STONE)
    for i in range(5):
        for y in [-9.01,-6.38]:b.box(.75*(i-2),y,7.63,.34,.41,.51,SILL)
    def pointed(x,y,z,w,h):
        a=w*.5
        b.front(x,y,z,w,h,'3d3836')
        b.face([(x-a,y,z+h),(x+a,y,z+h),(x,y,z+h+a)],DARK)
        b.box(x,y-.018,z,.065,.12,h+a,'b19670')
        for side in [-1,1]:
            b.beam((x,y-.025,z+h+a),(x+side*a,y-.025,z+h),.124,CREAM)
            b.box(x+side*a,y-.03,z,.097,.14,h,CREAM)
        b.box(x,y-.035,z-.04,w+.28,.19,.18,SILL)
    for x in [-3.14,3.14]:pointed(x,-7.618,1.36,1.43,2.64)
    for s in [-1,1]:
        with b.at(s*4.742,0,s*pi/2):
            for x in [-4.58,0,4.58]:pointed(x,-.031,1.36,1.64,2.56)
    pointed(0,-9.05,0,1.81,3.15)
    pointed(0,-9.05,5.39,1.14,1.16)
    for j in range(6):b.box(0,-9.11,5.5+j*.164,1.01,.061,.064,STONE)
def farm(b):
    block(b,0,-1.31,12.03,7.66,4.91,3.24,'8a4c39','c49266',False)
    block(b,2.37,3.16,5.61,5.48,4.7,2.21,'754535')
    for s in [-1,1]:
        b.stack(s*5.24,-1.31,6.16,.88,1,2.79)
        with b.at(6.015*s,-1.33,s*pi/2):
            for z in [.81,3.25]:b.window(-.67,0,z,1.14,1.47,'f2e0b9',2,3)
        b.window(s*3.73,2.53,.93,1.3,1.32,CREAM,2,3)
    for x in [-3.8,0,3.8]:
        if x:b.window(x,-5.14,.69,1.39,1.39,CREAM,2,3)
        else:b.door(0,-5.14,0,1.1,2.24)
        b.window(x,-5.14,3.09,1.19,1.4,CREAM,2,3)
    b.hip(0,-5.57,2.22,2.23,1.4,.57,'80472f')
    for s in [-1,1]:b.post(1.05*s,-6.13,-.08,.075,2.36,WOOD,6)
def farm_sheds(b):
    # The edge of the sheet clips the north-east end of this short row.
    for j in [-1,0,1]:
        with b.at(j*3.47,0):
            b.box(0,0,-.47,3.47,4.26,3.18,'836654',TIMBER)
            b.hip(0,0,2.71,3.57,4.55,1.13,'5b534a',0,'685548',tex=SLATE)
            b.front(0,-2.14,.14,2.59,2.2,'645948',TIMBER)
            b.box(0,-2.18,.12,.057,.087,2.15,WOOD)
def barn(b):
    b.box(0,0,-.96,14.9,6.04,1.64,STONE)
    b.box(0,0,.64,14.85,5.92,3.52,'74533d',TIMBER)
    b.hip(0,0,4.15,14.85,5.92,2.62,'61544b',0,'77553a',tex=SLATE)
    for i in range(6):b.box((i-2.5)*2.79,-3.01,.02,.21,.15,4.14,'534135')
    b.front(0,-3.11,-.08,4.86,3.83,'352a22',TIMBER)
    b.box(-3.12,-3.2,.03,2.82,.15,3.82,'826147',TIMBER)
    b.box(3.12,-3.2,.03,2.82,.15,3.82,'826147',TIMBER)
    for s in [-1,1]:b.beam((s*1.78,-3.32,.24),(s*4.48,-3.32,3.56),.13,WOOD)
def windpump(b):
    for x,y in rectangle(0,0,3.51,3.51):
        b.beam((x,y,-.53),(x*.15,y*.15,8.34),.15,IRON)
    for z in range(4):
        r=3.45-z*.74
        b.box(0,0,z*2+.36,r,r,.16,'5a4e3b')
    b.box(0,0,8.18,.8,.7,1.31,IRON)
    for i in range(12):
        a=pi*i/6
        b.beam((0,-.54,9.26),(2*cos(a),-.54,9.26+2*sin(a)),.067,IRON)
        b.beam((cos(a),-.53,9.26+sin(a)),(2*cos(a),-.53,9.26+2*sin(a)),.32,STONE,.12)
    b.post(0,0,0,3.24,1.23,'776652',16)
    b.flat(0,0,1.24,4.2,4.2,GLAZE)
def yard(b):
    for i in range(2):
        with b.at((i-.5)*28.4,0,pi*.5):
            b.box(0,0,-1.2,26.35,6.33,4.36,'946e59',BRICK)
            b.hip(0,0,3.16,26.35,6.33,1.33,'666c6b',0,'936853',tex=SLATE)
            for j in range(5):
                b.front((j-2)*5,-3.18,.09,3.87,2.77,shade(TEAL,.93+.065*j),TIMBER)
    # Separate building by the north-west gate, recorded on M12.
    with b.at(-30.1,20.04,.26):
        b.box(0,0,-.63,17.35,13.87,5.78,RUSSET,BRICK)
        b.hip(0,0,5.15,17.35,13.87,2.97)
        for z in [.67,3.21]:
            for i in range(4):b.window((i-1.5)*3.9,-6.94,z,2.15,1.58,'eee6d3',3,2)
    for i in range(6):
        b.box(0,5-i*1.77,-.09,9.98,1.68,b.rand.uniform(.19,1.54),shade(BUFF,b.rand.uniform(.81,1.1)),TIMBER)
def boathouse(b):
    b.box(0,0,-.88,7.24,11.41,4.16,'805846',TIMBER)
    b.hip(0,0,3.28,7.24,11.41,2.13,'674941',0,'7d5441')
    b.front(0,-5.72,-.45,6.42,3.26,'352e28')
    for x in [-3,3]:
        b.box(x,-9,-.42,1.83,9.31,.47,WOOD,TIMBER)
        for j in range(5):b.post(x*1.27,-5-j*2.03,-1.21,.14,2.02,WOOD,7)
def boat(b):
    p=[(-2.62,0),(-1.71,-.81),(1.56,-.81),(2.41,-.42),(2.41,.42),(1.56,.81),(-1.71,.81)]
    b.shell(p,-.17,.65,'773c27',top='523b2b')
    for x in [-1.49,0,1.49]:b.box(x,0,.45,.37,1.48,.08,'c69a60')
    for s in [-1,1]:b.beam((-1.79,s*.49,.57),(1.59,s*1.24,.64),.082,'ac895e')
