"""The farmyard and gravel workings. Heights and finishes interpreted.

The small rectangles in M05 and M06 constrain plans only. Each function
here builds an exterior, with open bays in the agricultural ranges.
"""
from masonry import *


def cartshed(b, bays, pitch, depth, wall, stone):
    length = bays * pitch
    for s in [-1, 1]:
        x = s * length/2
        b.box(x, 0, -.72, .38, depth, 3.7, wall, BRICK)
        b.box(x, 0, -.72, .53, depth, 1.15, stone)
    b.box(0, depth/2, -.73, length, .33, 3.72, wall, BRICK)
    b.box(0, 0, -.55, length, depth, .63, '897960')
    b.box(0, -depth/2, 2.76, length, .23, .22, '513929', TIMBER)
    b.hip(0, 0, 2.98, length+.38, depth+.13, 1.93, '544e47', 0, '6b4630', tex=SLATE)
    for i in range(bays+1):
        with b.at(i*pitch - length/2, 0):
            b.box(0, -depth/2, -.32, .33, .34, .95, stone)
            b.box(0, -depth/2, .62, .21, .22, 2.13, WOOD, TIMBER)
            b.box(0, 0, 2.79, .19, depth, .17, WOOD)
            for s in [-1, 1]:
                if (i == 0 and s < 0) or (i == bays and s > 0):
                    continue
                b.beam((0,-depth/2,2.19),(.72*s,-depth/2,2.88),.12,WOOD)
            if i%3==0 and i<bays:
                for j in range(4):
                    b.box(pitch/2, depth*.14, .12+j*.31, pitch*.73-j*.21, 1.84, .29,
                          shade('a18148', .93+.06*j))


def long_shed(b):
    cartshed(b, 6, 3.69, 5.36, '955943', STONE)


def short_shed(b):
    cartshed(b, 4, 3.84, 4.86, '8a5139', STONE)


def roadside(b):
    # Irregular group against the road on plot 416 (M02/M03/M05).
    b.box(0, 0, -.94, 18.25, 7.16, 5.62, 'ac6c48', BRICK)
    b.hip(0, 0, 4.68, 18.25, 7.16, 2.84, '665950', 0, 'a26449')
    b.box(-1.36, 4.69, -.71, 6.46, 3.77, 4.48, '965337', BRICK)
    b.hip(-1.36, 4.69, 3.77, 6.46, 3.77, 1.48, '69564b')
    for s in [-1,1]:
        b.stack(6.86*s, 0, 5.26, 1.19, .83, 3.28)
        b.door(2.73*s, -3.59, 0, 1, 2.04, TEAL)
        b.window(2.73*s, -3.59, 2.83, 1.04, 1.27, CREAM, 2, 2)
        for z in [.76, 2.79]:
            b.window(6.66*s, -3.59, z, 1.44, 1.39, CREAM, 3, 2)
            b.window(6.85*s, 3.63, z, 1.16, 1.24, CREAM, 2, 2)
        b.post(9*s,-3.7,0,.061,4.68,IRON,6)
    b.box(0, -3.6, 4.52, 18.46, .22, .13, DARK)


def tank(b):
    # The small open square by the word Tank. No height on the map.
    w=2.94
    b.box(0,0,-.63,3.11,3.08,.95,STONE)
    b.box(0,0,.32,w,w,1.61,'666f69',base=True,top=False)
    b.flat(0,0,1.68,w,w,'475d5d',GLASS)
    for j in range(4):
        with b.at(0,0,j*pi/2):
            b.box(0,-1.46,1.89,3,.13,.12,IRON)
            for x in [-1.41,0,1.41]:
                b.box(x,-1.48,.33,.082,.06,1.58,IRON)
            b.box(0,-1.485,.46,2.94,.085,.091,IRON)
    for x in [-.33,.33]:
        b.post(x,-1.77,0,.043,2.28,IRON)
    for j in range(7):
        b.box(0,-1.78,.23+.29*j,.72,.064,.062,IRON)


def windpump(b):
    # Tapering iron legs and a braced head. Blade count, vane shape,
    # material and orientation are illustrative.
    bracing='676357'
    r=1.65
    for j in range(4):
        with b.at(0,0,j*pi/2):
            b.box(r,r,-.56,.6,.6,.9,STONE)
            b.beam((r,r,.14),(.35,.35,8.36),.14,IRON)
            for z in range(4):
                lower=r-.321*z
                upper=lower-.321
                top=.3+(z+1)*2
                b.beam((-lower,lower,top-2),(upper,upper,top),.067,bracing)
                b.beam((lower,lower,top-2),(-upper,upper,top),.057,bracing)
                b.beam((-upper,upper,top),(upper,upper,top),.087,IRON)
    b.post(0,0,-.23,.21,1.24,IRON,10)
    b.post(0,0,.92,.049,8.38,'726952',6)
    for j in range(6):
        b.box((j-2.5)*.29,0,8.11,.256,1.48,.11,WOOD,TIMBER)
    b.box(0,0,8.23,.55,1.2,1.31,IRON)
    b.beam((0,-1.46,9.61),(0,3.98,9.61),.15,IRON)
    b.beam((0,.23,8.92),(0,3.56,9.68),.095,bracing)
    b.face([(0,2.66,9.32),(0,3.9,8.98),(0,4.23,10.66),(0,2.76,10.16)],'b5b7a6')
    def polar(a, radius, y=-1.21):
        return radius*cos(a),y,9.61+radius*sin(a)
    for i in range(16):
        a=pi*i/8
        b.beam((0,-1.21,9.61),polar(a,2.16),.044,IRON)
        for v in [1.08,2.04]:
            b.beam(polar(a,v),polar(a+pi/8,v),.043,IRON)
        b.face([polar(a,1.09),polar(a,2.23),polar(a+.296,2.22,-1.05),
                polar(a+.223,1.12,-1.08)],'b6b6a1')
    b.box(0,-1.34,9.45,.31,.31,.32,'793b30')
