"""Crockhamwell Road. Separate assemblies for each side and period of the precinct."""
from masonry import *

def works(b):
    b.box(0,0,-.92,22.8,11.71,5.38,'a36b4d',BRICK)
    for i in range(2):
        b.hip(0,(i-.5)*5.93,4.43,22.93,5.94,1.35,'686762',0,'91765b',tex=SLATE)
    for i in range(5):
        b.window(-8.95+i*3.56,-5.86,1.7,2.88,1.89,CREAM,4,2)
    b.front(8.67,-5.88,.18,4,3.53,TEAL,TIMBER)
    b.stack(-9.8,3.2,4.52,.88,.68,2.16)

def advice(b):
    # The two returns follow the public-building footprint beside the library.
    for x,y,w,d in [(0,2.24,12.14,4.22),(3.06,-1.99,6.02,4.33)]:
        b.box(x,y,-.81,w,d,3.57,'956246',BRICK)
        b.box(x,y,2.73,w+.18,d+.22,.35,'90877c',top='77766d')
    b.door(-1.16,.1,.03,1.5,2.15,'354f60')
    b.window(-4.12,.1,.84,2.61,1.48,CREAM,3,2)
    b.window(3.36,-4.17,.84,3.12,1.48,CREAM,3,2)
    for i in range(3):b.post(-5.6+i*2.42,-.64,-.16,.077,2.82,IRON,7)
    b.box(-3,-.39,2.51,5.92,1.55,.23,IRON)

def workshop(b):
    b.box(0,0,-.86,11.83,6.83,3.81,'966649',BRICK)
    b.box(0,0,2.94,12.02,7.03,.36,'726b5b',top='625e54')
    b.door(3.52,-3.44,0,1.22,2.38)
    for i in [-3.5,.18]:b.window(i,-3.43,.97,2.71,1.53,CREAM,4,2)
