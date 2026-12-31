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

def boathouse(b):
    # Small stippled mark beside the label in M03 / M05. No photograph
    # has established the materials. The open end looks onto the river.
    eave,ridge=2.46,3.24
    for x in (-1.193,1.193):
        b.box(x,0,-.119,.112,6.83,eave+.119,'745742',TIMBER)
        for j in range(-3,4):
            b.box(x,j*1.101,-1.241,.166,.159,eave+1.241,'594133',TIMBER)
        b.box(x,-3.419,-.127,.219,.089,eave+.127,'b89a76')
        b.beam((x,-3.419,eave-.91),(x*.47,-3.419,eave-.18),.114,'b49670')
        b.box(x*1.289,-1.537,-.083,.646,9.847,.223,'937050',TIMBER)
        # Interpret the deck as cross-laid planks. Keep the existing
        # landing outline, beyond the road and its approach railings.
        for j in range(54):
            y=3.292-j*.1808
            b.flat(x*1.289,y,.144,.645,.169,shade('937150',.92+.04*(j%5)),TIMBER)
        for j in range(18):
            b.box(x*1.052,.01,.014+j*.132,.037,6.756,.114,
                  shade('72513a',.915+.046*((j*7)%4)),TIMBER)
        for j in range(5):
            b.post(x*1.584,2.54-j*2.18,-1.27,.077,1.75,'644633')
            b.post(x*1.584,2.54-j*2.18,.344,.079,.041,'382e25',8)
            b.post(x*1.584,2.54-j*2.18,.477,.071,.008,'ac8867',8)
        b.beam((x*1.22,-3.637,eave),(0,-3.637,ridge),.123,'c0a37d')
    b.box(0,3.29,-.336,2.46,.17,eave+.336,'513e32',TIMBER)
    b.hip(0,0,eave,2.541,6.77,ridge-eave,'63534b',0,'82614a',tex=SLATE,gable_tex=TIMBER)
    b.box(0,-3.461,eave-.23,2.53,.166,.23,'96724e',TIMBER)
    # A timber floor and short slip between the two jetties follow the
    # estimated bank down to the water. The maps only locate the shed.
    b.box(0,1.06,-.576,2.41,4.4,.522,'4e4537',TIMBER)
    b.beam((0,-1.12,-.119),(0,-5.83,-.826),2.21,'856448',.13,TIMBER)
    for i in range(13):
        y=-1.23-i*.319
        b.box(0,y,-.056+(y+1.12)*.15,2.16,.069,.036,'624932',TIMBER)
def boat(b):
    p=[(-2.62,0),(-1.71,-.81),(1.56,-.81),(2.41,-.42),(2.41,.42),(1.56,.81),(-1.71,.81)]
    b.shell(p,-.211,.651,'773c27',TIMBER,top='523b2b',base=True)
    for (x,y),(u,v) in zip(p,p[1:]+p[:1]):
        b.beam((x,y,.42),(u,v,.42),.105,'b3815c')
        b.beam((x,y,.132),(u,v,.132),.05,'eee4ca')
        for z in (.22,.337):b.beam((x,y,z),(u,v,z),.017,'543824')
    for k in (-1,1):b.box(1.567,k*1.237,.594,.577,.208,.065,'ae774b',TIMBER)
    for x in [-1.49,0,1.49]:b.box(x,0,.45,.37,1.48,.08,'c69a60')
    for s in [-1,1]:b.beam((-1.79,s*.49,.57),(1.59,s*1.24,.64),.082,'ac895e')
