"""Rivermead at the sheet edge. Local −Y faces the open field on M08.

Use a common model datum on all sheets. Matching outlines and a similar
ridge in the EA last returns are evidence for shape, not surviving fabric.
The roof pitches, wall treatment and fenestration are interpretations.
"""
from detail import *


def bend_house(b):
    # E 476734.10 N 171987.35, grid angle 39.60°. Two short projecting
    # wings, to front and rear, across a higher rectangular hipped roof.
    brick,slates,paint='99533c','694338','ede4ce'
    b.box(-.66,.43,-1.1,10.05,10.3,6.69,brick,BRICK)
    b.box(-.66,.43,-.63,10.21,10.42,1.08,'663c2f',BRICK)
    b.hip(-.66,.42,5.56,10.05,10.3,4.19,slates,.83,over=.32)
    # Rain goods follow only exposed eaves. Chimney tops are conjectural.
    for x,y,a,w in [(-5.68,.43,-pi/2,10.67),(-2.57,-4.72,0,6.8),
                    (-3.12,5.58,pi,5.72),(4.375,1.36,pi/2,4.03)]:
        with b.at(x,y,a):rain(b,0,-.31,5.56,w,[-w/2+.51])
    for x,y in [(-3.87,.65),(2.2,1.13)]:
        b.stack(x,y,6.81,1.02,.75,2.54,brick)
        b.box(x,y,8.94,1.13,.86,.12,'c18863',BRICK)
        for s in [-1,1]:b.post(x+s*.245,y,9.66,.16,.092,'85503e',9)
    # The facade steps out at two different depths.
    b.box(-1.88,-4.96,-.87,5.73,1.44,6.26,brick,BRICK)
    b.box(-1.88,-5.04,-.7,5.86,1.45,1.12,'693e36',BRICK)
    b.hip(-1.88,-4.17,5.37,5.75,3.07,1.24,slates,1,over=.23)
    rain(b,-1.88,-5.89,5.37,5.91,[2.48])
    for x in [-3.76,.06]:
        for z in [.9,3.49]:
            sash(b,x,-5.69,z,1.08,1.38,paint,3,4)
            b.box(x,-5.742,z+1.41,1.42,.184,.16,'b27156',BRICK)
    panel_door(b,-1.85,-5.7,.159,1.03,2.14,'365758',paint)
    sash(b,-1.85,-5.69,3.52,1.03,1.32,paint,2,4)
    b.box(-1.85,-6.06,-.51,1.94,1.04,.69,STONE)
    b.box(-1.85,-6.62,-.44,2.1,.36,.47,'93816e')
    porch_light(b,-2.65,-5.73,2.07)
    b.hip(-1.85,-5.945,2.63,1.87,1.1,.54,slates,1,over=.114)
    for s in [-1,1]:
        x=-1.85+.758*s
        b.box(x,-6.41,.175,.111,.102,2.45,paint,TIMBER)
        b.beam((x,-6.41,2.092),(x,-5.7,2.57),.091,paint)
    # Two lower cross ridges. Their centres follow the two ridgeline
    # traces in the modern returns. Only the ends project from the core.
    for s,x,w,d,h,top in [(-1,3.34,4.78,6.39,5.58,7.78),(1,2.44,4.39,5.604,5.59,8.24)]:
        with b.at(x,0,0 if s<0 else pi):
            b.box(0,-(d+.91)*.5,-1,w,d-.91,h+1,brick,BRICK)
            b.box(0,-(d+.91)*.5,-.73,w+.12,d-.81,1.18,'663c2f',BRICK)
            b.hip(0,-(d+.86)*.5,h,w,d-.86,top-h,slates,0,brick,paint,over=.223)
            for k in [-1,1]:
                b.beam((k*(w*.5+.234),-d-.24,h),(0,-d-.24,top+.025),.142,paint,.113)
                with b.at(k*w*.5,0,k*pi/2):
                    rain(b,-k*d*.56,-.214,h,d-.83,[k*(-d*.38)])
            for z in [.81,3.39]:
                sash(b,0,-d-.012,z,2.35,1.51,paint,4,4,'50676e')
                b.box(0,-d-.167,z,.09,.093,1.59,paint)
                b.box(0,-d-.044,z+1.55,2.68,.176,.161,'b67050',BRICK)
            for j in range(3):b.front(0,-d-.244,top-1.1+.137*j,.48,.052,IRON)
    with b.at(-5.69,.41,-pi/2):
        for x in [-3.48,0,3.41]:
            for z in [.86,3.47]:sash(b,x,0,z,1.28,1.43,paint)
        b.box(0,-.013,2.81,10.29,.1,.099,'bf805c',BRICK)
    with b.at(5.75,-3.66,pi/2):
        for x in [-1,1]:
            for z in [.91,3.39]:sash(b,x,0,z,1.3,1.38,paint,2,4)
    with b.at(-2.66,5.59,pi):
        panel_door(b,-1.53,0,.09,.93,2.03,TEAL)
        for x,z in [(1.34,.91),(1.34,3.41),(-1.53,3.41)]:sash(b,x,0,z,1.24,1.39,paint)


def short_range(b):
    # Three divisions in a single narrow strip. The little projecting
    # rectangle at the end is also present on both large-scale maps.
    b.box(0,0,-.98,10.9,4.54,3.6,'795941',TIMBER)
    b.box(0,0,-.46,10.98,4.58,.89,'855342',BRICK)
    b.hip(0,0,2.6,10.94,4.56,1.42,'60584e',0,'806450',tex=SLATE)
    rain(b,0,-2.474,2.61,11.13,[-5.21,5.21])
    b.box(-5.76,.18,-.86,1.07,2.55,2.93,'65503a',TIMBER)
    b.box(-5.91,.18,2.07,1.09,2.79,.14,'544b41')
    for x in [-3.59,0,3.59]:
        c='645648'
        b.front(x,-2.31,.038,2.88,2.39,shade(c,.52))
        for s in [-1,1]:
            u=x+s*.68
            b.box(u,-2.37,.065,1.328,.113,2.24,c,TIMBER)
            for z in [.36,1.96]:b.box(u,-2.437,z,1.35,.055,.137,shade(c,1.17))
            b.beam((x+1.3*s,-2.45,.48),(x+.05*s,-2.45,1.95),.094,shade(c,1.24))
            for z in [.386,1.96]:b.box(x+s*1.14,-2.48,z,.54,.041,.069,'312e2d')
            b.box(x+s*1.56,-2.29,0,.103,.159,2.48,WOOD)
        with b.at(x,2.29,pi):sash(b,0,0,1.41,1.41,.67,'acab93',3,1)
    for s in [-1,1]:
        with b.at(s*5.46,0,s*pi/2):
            for j in range(5):b.front(0,-.232,2.81+.098*j,.92,.057,'40372d')


def gate_building(b):
    """Northwest building immediately outside the two long ranges, M09/M12."""
    w,d=18.48,14.74
    b.box(0,0,-.98,w,d,6.35,'a65f48',BRICK)
    b.box(0,0,-.55,w+.18,d+.14,1.04,'714536',BRICK)
    b.hip(0,0,5.37,w,d,3.45,'684739',.69)
    for s in [-1,1]:
        b.stack(5.26*s,.16,7.11,1.22,.79,2.16)
        with b.at(0,-s*d/2,0 if s==1 else pi):
            for x in [-7,-3.57,3.57,7]:
                for z in [.89,3.32]:
                    sash(b,x,0,z,1.94,1.4,CREAM,4,3)
            rain(b,0,-.19,5.37,18.78,[-8.9,8.9])
            b.window(0,-.03,3.31,2.1,1.44,CREAM,4,2)
            if s<0:
                b.door(0,0,0,1.38,2.35)
            else:
                b.box(-.63,-1.62,-.6,6.07,3.66,3.52,'a2614c',BRICK)
                b.hip(-.63,-1.62,2.92,6.07,3.66,1.45,'694433')
                panel_door(b,-.51,-3.46,.09,1.19,2.18,TEAL)
                for x in [-2.68,1.41]:sash(b,x,-3.46,1.03,1.26,1.27)
        with b.at(s*w/2,0,s*pi/2):
            for x in [-4.86,4.86]:
                for z in [.87,3.31]:sash(b,x,0,z,2.09,1.31,CREAM,4,2)
            rain(b,0,-.19,5.37,15.1)


def yard(b):
    # Separate depths, corrugated roofs, vehicle openings facing the
    # working court. The stock on pallets shows one possible use.
    for s in [-1,1]:
        with b.at(14.37*s,0,-pi*.5*s):
            w=26.72 if s<0 else 26.95
            b.box(0,0,-1.19,w,6.19,4.46,'925a44',BRICK)
            b.box(0,0,-.83,w+.119,6.31,1.1,'654a39',BRICK)
            b.hip(0,0,3.27,w,6.19,1.32,'747673',0,'a06c51',tex=SLATE)
            rain(b,0,-3.26,3.27,w+.4,[-13.14,13.14])
            for i in range(56):
                u=(i-27.5)*.48
                for k in [-1,1]:
                    b.beam((u,3.27*k,3.276),(u,0,4.61),.044,'868782')
            for i in [-2,-1,0,1,2]:
                u=i*5.14
                b.front(u,-3.144,.07,4.02,2.88,'2b2a26')
                b.box(u,-3.18,2.97,4.91,.24,.13,'b8ac99')
                b.box(u-2.5,-3.17,-.67,.42,.32,3.8,'865742',BRICK)
                if i==s:
                    b.box(u,-3.19,-.34,4.01,.09,3.28,'3a4e51',TIMBER)
                    panel_door(b,u-.94,-3.24,.026,1.17,2.18,TEAL)
                    sash(b,u+.92,-3.24,1.14,1.46,1.16,CREAM,3,2)
                else:
                    for half in [-1,1]:
                        v=u+half*(1.57 if i==-s else .983)
                        b.box(v,-3.2,.085,1.94,.105,2.78,shade('41625c',.95+i*.057),TIMBER)
                        for z in [.29,2.4]:b.box(v,-3.284,z,1.9,.071,.14,'32473d')
                        b.beam((v-.83*half,-3.308,.32),(v+.83*half,-3.308,2.45),.093,'334b44')
                with b.at(u,3.11,pi):sash(b,0,0,1.8,2.98,.95,'aea795',5,2)
            for k in [-1,1]:
                with b.at(k*w*.5,0,k*pi/2):
                    for j in range(4):b.front(0,-.23,3.4+.144*j,1.47,.073,DARK)
                    b.window(0,0,1.37,2.78,1.22,'ece7d5',5,2)
    b.box(-20.19,9.94,-.94,5.43,6.54,3.89,'96654f',BRICK)
    b.hip(-20.19,9.94,2.95,5.44,6.56,1.31,'756c60',0,'a3674c',tex=SLATE)
    with b.at(-20.19,13.22,pi):
        panel_door(b,1.32,0,.048,1,2.11,TEAL)
        sash(b,-.78,0,1,2.23,1.19,CREAM,4,2)
    for i in range(8):
        u,v=-3.75+(i%2)*5.55,-8.57+(i//2)*2.11
        col=shade('b78558',b.rand.uniform(.83,1.17))
        h=b.rand.randint(3,7)
        for j in range(h):
            for dx in [-1.88,0,1.88]:
                b.box(u+dx,v,-.2 if j==0 else j*.218,.14,1.67,.28 if j==0 else .08,WOOD)
            for k in [-1,0,1]:
                b.box(u,v+.53*k,j*.218+.08,5.21+.17*b.rand.random(),.498,.135,shade(col,.94+.035*k),TIMBER)
    for j in range(3):
        for i in range(3-j):
            b.box(-4+i*1.92+j*.96,1.91,-.13+.88*j,1.78,3.27,.869,'b46647',BRICK)
            b.box(-4+i*1.92+j*.96,1.91,.74+.88*j,1.81,3.28,.018,'765742')
