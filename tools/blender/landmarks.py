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
    for x in (-1.193,1.193):
        b.box(x,0,-.119,.112,6.83,2.349,'745742',TIMBER)
        for j in range(-3,4):
            b.box(x,j*1.101,-1.241,.166,.159,3.568,'594133',TIMBER)
        b.box(x,-3.419,-.127,.219,.089,2.356,'b89a76')
        b.beam((x,-3.419,1.341),(x*.47,-3.419,2.108),.114,'b49670')
        b.box(x*1.289,-1.537,-.083,.646,9.847,.223,'937050',TIMBER)
        for j in range(5):
            b.post(x*1.584,2.54-j*2.18,-1.27,.077,1.75,'644633')
        b.beam((x,-3.665,2.261),(0,-3.665,3.24),.123,'c0a37d')
    b.box(0,3.29,-.336,2.46,.17,2.567,'513e32',TIMBER)
    b.hip(0,0,2.219,2.541,6.77,1.02,'63534b',0,'82614a',tex=SLATE)
    b.box(0,-3.461,2.011,2.53,.166,.231,'96724e',TIMBER)
    b.box(0,.916,-.576,2.41,4.106,.522,'4e4537')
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
