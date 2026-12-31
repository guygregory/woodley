"""Loddon Tea Gardens. The 1932 enclosure and the 1939/42 lists are
separate observations. A modelled assignment of use is conjectural.
"""
from masonry import *


def grass_court(b):
    b.box(0,0,-.74,16.4,34.66,.81,'799352',top='8bab59')
    for k in range(-5,6,2):
        b.flat(0,k*2.69,.077,15.98,2.67,'8fae62')
    for x in (-5.485,-4.115,4.115,5.485):
        b.flat(x,0,.095,.082,23.77,WHITE)
    for y in (-11.885,-6.4,6.4,11.885):
        b.flat(0,y,.095,10.97 if abs(y)>10 else 8.23,.089,WHITE)
    b.flat(0,0,.096,.085,12.8,WHITE)
    for side in [-1,1]:
        b.post(side*6.07,0,.07,.063,1.14,IRON,6)
        b.beam((side*6.07,0,1.16),(0,0,1.01),.055,CREAM)
        for j in range(1,28):
            b.box(side*j*.213,0,.16,.018,.03,.81,'6c735f')
        for h in (.23,.41,.59,.77,.95):
            b.box(0,0,h,12.1,.026,.017,'586854')
        for j in range(7):
            b.post((j-3)*2.7,16.83*side,-.35,.054,3.42,TEAL,6)
        for h in (.27,1.56,2.94):
            b.box(0,16.83*side,h,16.21,.03,.041,TEAL)


def tea_rooms(b):
    b.box(0,0,-.8,14.35,8.08,6.97,'dab78b',BRICK)
    b.hip(0,0,6.11,14.86,8.43,3.11,CLAY,.72)
    for x in [-5.96,5.96]:
        b.box(x,0,6.41,1.06,.78,3.54,RED,BRICK)
        b.box(x,0,9.94,1.28,1.01,.16,SILL)
        for j in (-.22,.22):
            b.post(x+j,0,10.1,.152,.57,COPING,9)
    for s in (0,pi):
        with b.at(0,0,s):
            for j in range(-2,3):
                x=j*2.77
                b.window(x,-4.05,4.04,1.51,1.38,CREAM,2,3)
                if j:
                    b.window(x,-4.05,.68,2.14,1.9,CREAM,3,2)
                else:
                    b.door(x,-4.05,.08,1.51,2.42,TEAL)
            b.box(0,-4.09,2.92,14.4,.13,.32,CREAM)
    # Timber veranda. There is no source for its appearance.
    b.box(0,-5.22,-.49,14.73,2.61,.54,'bda78b',TIMBER)
    for j in range(-3,4):
        b.box(j*2.39,-6.32,0,.157,.16,2.71,CREAM)
        for side in [-1,1]:
            b.beam((j*2.39,-6.31,1.97),(j*2.39+side*.52,-6.31,2.52),.093,CREAM)
    for j in range(-8,9):
        x=j*.88
        tint='597561' if j%2 else 'efdbab'
        b.face([(x-.44,-6.68,2.62),(x+.44,-6.68,2.62),(x+.44,-4.02,3.31),(x-.44,-4.02,3.31)],tint)
        b.front(x,-6.68,2.38,.88,.25,tint)
    for j in (-2,-1,1,2):
        with b.at(j*2.48,-9):
            b.post(0,0,0,.078,.78,TEAL,8)
            b.post(0,0,.78,.74,.12,'e0c295',10)
            for a in range(3):
                with b.at(0,0,a*2*pi/3):
                    b.box(0,1.11,.49,.47,.5,.096,WHITE)
                    b.box(0,1.31,.13,.49,.05,1.02,CREAM)
                    for x in (-.19,.19):
                        b.box(x,.93,0,.052,.062,.51,TEAL)


def dance_hall(b):
    b.box(0,0,-1,20.2,7.9,5.53,'ad815e',TIMBER)
    b.hip(0,0,4.54,20.62,8.31,2.38,'615c55',0,BUFF,tex=SLATE)
    for side in (0,pi):
        with b.at(0,0,side):
            for j in range(-4,5):
                if j:
                    b.window(j*2.16,-3.96,1.26,1.63,2.19,CREAM,3,3)
                else:
                    b.door(0,-3.96,.06,1.69,2.65,'435c4a')
            b.box(0,-4,.36,20.25,.11,.19,CREAM)
            b.box(0,-4,4.12,20.25,.12,.11,CREAM)


def cubicles(b):
    # Exactly thirty, split into three banks of ten for visibility. The
    # number comes from B14. This arrangement and paint are illustrative.
    for bank in [-1,0,1]:
        with b.at(bank*14.86,0):
            b.box(0,0,-.71,13.75,1.62,3.09,'958261',TIMBER)
            b.hip(0,0,2.37,13.86,1.76,.37,'78644d',0,CREAM,tex=SLATE)
            b.box(0,-1.2,-.63,13.96,1.21,.69,'a59676')
            for j in range(10):
                x=(j-4.5)*1.37
                b.front(x,-.831,.13,1.21,2.09,CREAM)
                b.front(x,-.853,.19,1.09,1.96,'4f7872' if j%2 else 'a3593c',TIMBER)
                b.box(x+.39,-.888,1,.067,.08,.14,IRON)
