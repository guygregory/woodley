"""The neighbour north and east of Rivermead. Indicative exterior only.

D80 provides the gridded context. D85/D86 are Upton McGougan's June 2006
survey. D87/D88 distinguish the pitched 'Ash' roof. D90/91 show temporary
rooms. Shapes are inferred between the dated observations. The turning
head, change of level and stepping of roofs matter more than individual
room assignments, which are not known.
"""
from detail import *

RED='a06849'
BUFF_BRICK='b8855c'
BAND='674333'
FRAME='e7e0cf'
EDGE='4d514d'
FELT='746e66'

def window(b,x,w,h=1.83,z=.813,door=False):
    if door:
        b.box(x,-.029,.028,1.76,.109,2.56,'406a65')
        for s in [-1,1]:
            b.front(x+s*.416,-.093,.546,.724,1.393,'506d75',GLASS)
            b.front(x+s*.416,-.093,2.127,.724,.331,'55727b',GLASS)
            b.box(x+s*.078,-.145,.817,.033,.091,.51,'d6c3a2')
        b.box(x,-.299,-.439,2.05,.81,.545,'aa9d8c')
        return
    b.window(x,0,z,w,h,FRAME,max(1,round(w/.87)),1,False,shade('496873',b.rand.uniform(.82,1.18)))
    b.front(x,-.081,z+h*.716,w,.058,FRAME)
    b.box(x,-.085,z-.096,w+.15,.195,.101,'684b38')

def roof_box(b,x,y,w,d,h,brick=RED,felt=FELT):
    b.box(x,y,-1.04,w,d,1.04+h,brick,BRICK,top=False)
    b.box(x,y,-.69,w+.096,d+.096,.948,shade(brick,.74),BRICK,top=False)
    b.box(x,y,h-.228,w+.327,d+.327,.294,'54483d',base=True,top=felt)
    b.box(x,y,h-.22,w+.345,d+.345,.077,'c4b49a',top=False)
    for side in [-1,1]:
        b.box(x,side*d/2+y,h+.056,w+.18,.117,.082,EDGE)
        b.box(side*w/2+x,y,h+.056,.117,d,.082,EDGE)

def face(b,x,y,rot,length,n,h=3.18,door=-1,w=2.31):
    with b.at(x,y,rot):
        for j in range(n):
            u=((j+.5)/n-.5)*length
            window(b,u,min(w,length/n-.472),door=j==door)
        for j in range(1,n,2):
            b.box((j/n-.5)*length,-.067,.025,.191,.14,h-.27,BAND,BRICK)
        rain(b,0,0,h,length,(-length*.472,length*.472),EDGE)
        if door>=0:
            u=((door+.5)/n-.5)*length
            b.box(u,-.91,2.639,3.17,1.92,.177,'495c58',base=True)
            for s in [-1,1]:
                b.box(u+1.409*s,-1.674,-.341,.088,.119,3.01,'5c756b')
                b.beam((u+1.409*s,-1.67,2.085),(u+s*.832,-1.67,2.641),.081,'5c756b')

def ash(b):
    # D88 fig. 1 picks out the north-south tiled strip. The flat
    # returns enclose a paved recess to the east (D85).
    b.box(-12.6,.44,-1.14,15.57,37.33,4.26,BUFF_BRICK,BRICK,top=False)
    b.hip(-12.6,.44,3.13,15.57,37.33,3.418,'754b3c',.45,over=.34)
    b.box(-12.6,.45,-.39,15.66,37.45,.67,'77503e',BRICK,top=False)
    face(b,-20.385,-8.75,-pi/2,16.86,5,3.13,2)
    face(b,-20.385,13.26,-pi/2,11.27,3,3.13)
    face(b,-12.6,-18.225,0,15.54,5,3.13,3)
    face(b,-12.6,19.105,pi,15.51,5,3.13)
    face(b,-4.815,.6,pi/2,9.35,3,3.13)
    for y in (-11.4,13.48):
        roof_box(b,4.6,y,19.58,12.59,3.235,BUFF_BRICK)
        face(b,4.6,y+6.295,pi,19.5,6,3.235,1 if y>0 else -1)
        face(b,14.39,y,pi/2,12.54,4,3.235)
        if y<0:face(b,4.6,y-6.295,0,19.39,6,3.235,2)
        else:face(b,4.6,y-6.295,0,19.39,6,3.235,4)
        for x in (-1.01,3.67,8.33):
            b.box(x,y,3.29,1.79,1.49,.227,'c6c8bf')
            b.flat(x,y,3.52,1.612,1.311,'82989b',GLASS)
    roof_box(b,-2.64,19.43,8.53,4.69,3.41)
    face(b,-2.64,21.775,pi,8.5,3,3.41)
    roof_box(b,-20.49,4.157,4.31,9.32,3.34)
    face(b,-22.645,4.157,-pi/2,9.26,3,3.34)
    roof_box(b,13.844,-9.873,7.5,16.12,3.11)
    face(b,13.844,-17.933,0,7.26,2,3.11)
    face(b,17.594,-9.873,pi/2,16,5,3.11)
    roof_box(b,3.84,-17.898,8.97,4.998,3.635,RED,'827d71')
    face(b,3.84,-20.397,0,8.94,3,3.635,1)
    for s in (-1,1):
        b.box(-13.6+s*2.448,-19.06,-.25,.127,1.66,.89,'91694b',BRICK)
    # Handrails beside a shallow ramp.
    for s in (-1,1):
        for i in range(5):
            b.post(9.73+i*1.69,-19.14+s*.734,-.43,.047,1.53-.119*i,IRON,6)
        for z in (.59,1.04):
            b.beam((9.73,-19.14+s*.734,z),(16.49,-19.14+s*.734,z-.476),.066,IRON)
    b.beam((9.73,-19.14,-.026),(16.49,-19.14,-.502),1.61,STONE,.13)

def west(b):
    # A true L, visible west of the large tree.
    roof_box(b,-8.6,1,7.42,18.04,3.165,BUFF_BRICK)
    roof_box(b,3.46,-3.8,16.81,8.41,3.183)
    face(b,-12.31,1,-pi/2,17.99,6,3.17,4)
    face(b,-4.89,6.16,pi/2,7.5,2)
    face(b,3.46,.405,pi,16.65,5,3.18,1)
    face(b,11.865,-3.8,pi/2,8.37,3)
    face(b,0,-8.011,0,23.68,7,3.17)
    face(b,-8.6,10.02,pi,7.39,2)
    for i in range(3):
        vent(b,-9.13,4.5-i*2.15,3.234,1.61,1.01,.49,'877d6e')

def east(b):
    # The oblong bright area within the east footprint on the 2000,
    # 2002 and 2004 plans is retained as a second open court.
    for s in (-1,1):
        x=s*11.83
        roof_box(b,x,2.65,11.81,29.65,3.272,RED)
        face(b,x+s*5.905,2.65,s*pi/2,29.32,9,3.27,4 if s==-1 else -1)
        face(b,s*5.925,.37,-s*pi/2,8.28,3,3.27)
        face(b,x,-12.175,0,11.78,4,3.27)
        roof_box(b,x,16.59,5.22,4.41,3.372,BUFF_BRICK)
        face(b,x,18.795,pi,5.21,2,3.37)
        for u in (-7.14,1.55,10.24):
            vent(b,x,u,3.34,1.7,1.549,.593,'b8afa1')
    roof_box(b,0,10.08,12.09,10.95,3.751,BUFF_BRICK)
    face(b,0,15.555,pi,12.06,4,3.75)
    face(b,0,4.605,0,11.79,4,3.75)
    roof_box(b,.15,-10.43,12.23,13.02,3.36)
    face(b,.15,-3.92,pi,12.19,4,3.36)
    roof_box(b,-1.53,-17.68,11.99,8.36,3.894)
    face(b,-1.53,-21.86,0,11.73,4,3.89,2)
    roof_box(b,19.23,5.97,4.64,6.23,3.11)
    face(b,21.55,5.97,pi/2,6.1,2,3.11)
    # Continuous raised strip above the higher section.
    b.box(-1.53,-17.68,3.97,3.86,4.318,.49,'ded6c6')
    b.hip(-1.53,-17.68,4.46,3.81,4.27,.438,'8a9896',tex=GLASS,trim='ded6c6')
    for j in range(4):
        b.box(-1.531,-19.41+j*1.12,4.82,3.97,.063,.04,'ded6c6')
    for x in (-8.23,7.45):
        b.box(x,16.12,3.1,.57,.812,1.942,'785d43',BRICK)
        b.box(x,16.12,5.027,.697,.95,.16,EDGE)

def possible_pool(b):
    # S32 locates the pool complex relative to the bank. Choosing this
    # particular room is conjectural. Do not model a visible outdoor pool.
    roof_box(b,0,0,15.95,13.6,4.17,BUFF_BRICK,'84837c')
    for s in (-1,1):
        with b.at(0,6.8*s,pi if s>0 else 0):
            for j in range(6):window(b,(j-2.5)*2.43,1.92,1.045,2.358)
            rain(b,0,0,4.17,15.95,(-7.6,7.6))
        with b.at(s*7.98,0,pi*s/2):
            window(b,-3.89,1.61,door=s<0)
            for j in (0,1,2):window(b,-.36+2.47*j,1.87,1.05,2.365)
    b.hip(0,0,4.244,15.83,13.54,1.06,'777571',0,tex=SLATE,trim='5e5d58',loft='a07e62')
    vent(b,-2.771,-4.2,4.822,2.31,1.918,1.166)

def modular(b,length=21,depth=8.44,link=False):
    # D90 pp. 7, 8, 17. A, C: two different elevations, black skirt.
    c='a56149'
    b.box(0,0,-.81,length,depth,1.27,'423a34')
    b.box(0,0,.345,length,depth,2.52,c,TIMBER)
    b.box(0,0,2.867,length+.18,depth+.18,.162,'684332',base=True,top=FELT)
    with b.at(0,0,pi/2 if link else 0):
        w,d=(depth,length) if link else (length,depth)
        for s in (-1,1):
            with b.at(0,s*d/2,pi if s>0 else 0):
                count=6 if link else 14
                for j in range(count):
                    u=((j+.5)/count-.5)*w
                    if s<0 and j in ((2,3) if link else (1,5,12)):
                        b.door(u,0,.365,1.046,2.012,'ddd7c8')
                        b.box(u,-.67,-.317,1.33,.926,.503,STONE)
                    else:
                        b.window(u,0,1.16,w/count-.246,1.135,FRAME,1,1,False)
                        a=w/count*.373
                        for side in (-1,1):b.beam((u,-.078,1.262),(u+side*a,-.078,2.2),.029,FRAME)
            with b.at(s*w/2,0,s*pi/2):
                if link:
                    for j in range(3):b.front((j-1)*d/3,0,.356,.092,2.49,'cfa690')
                else:b.door(-1.741,0,.294,1.14,2.051,CREAM)
        for i in (-1,1):b.post(w*.5*i,-d/2,-.48,.054,3.52,'3c3534')
    if link:
        b.box(-length*.5-1.066,.57,-.407,2.232,2.391,3.107,BUFF_BRICK,BRICK)
        b.box(-length*.5-1.066,.57,2.7,2.31,2.503,.24,'61544c')
