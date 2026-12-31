"""The farmyard and gravel workings. Heights and finishes interpreted.

The small rectangles in M05 and M06 constrain plans only. Each function
here builds an exterior, with open bays in the agricultural ranges.
"""
from masonry import *
from detail import rain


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
    cartshed(b, 7, 3.56, 5.36, '955943', STONE)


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

# Lane's Farm. The plans give ground shapes. An agricultural vocabulary,
# incl. a high cart door, low brick plinths and boarded upper walls,
# is used to interpret them. No dated photograph of the farm is implied.
def strap(b,x,y,z,w,h,timber='745039',open_left=False):
    b.box(x,y,z,w,.106,h,timber,TIMBER,base=True)
    for level in [z+.124,z+h-.184]:
        b.box(x,y-.073,level,w+.035,.075,.127,shade(timber,1.12))
    s=-1 if open_left else 1
    b.beam((x-s*.464*w,y-.086,z+.251),(x+s*.464*w,y-.086,z+h-.178),.103,shade(timber,1.13))
    for level in [z+.15,z+h-.17]:
        b.box(x-s*.296*w,y-.12,level,.462*w,.037,.064,IRON)


def barn(b):
    boards='694930'
    w,d=18.78,6.548
    b.box(0,0,-.682,w+.076,d+.08,1.473,'935139',BRICK)
    b.box(0,0,.773,w,d,3.381,boards,TIMBER)
    b.hip(0,0,4.154,w,d,2.862,'75483a',.307,boards)
    for k in [-1,1]:
        with b.at(0,-k*d/2,(1-k)*pi/2):
            for i in range(9):
                x=(i-4)*2.309
                if i==4:continue
                b.box(x,-.062,.786,.146,.156,3.375,'4a3529')
            for s in [-1,1]:
                for z in [1.02,2.792]:
                    b.window(6.686*s,-.051,z,1.364,.657,'916846',3,1,True,'342e28')
                # Full height door and heavy latch. The gap is a dark reveal.
                x=1.252*s if k<0 else 2.518*s
                strap(b,x,-.216,.074,2.459,3.715,'805737',s>0)
            b.box(0,-.091,-.221,4.529,.065,4.103,'271f1b')
            b.box(0,-.239,3.886,5.283,.391,.174,'6c4933')
            rain(b,0,-.143,4.176,19.21,[-8.83,8.83],'44382f')
        with b.at(k*w/2,0,k*pi/2):
            for i in [-1,0,1]:
                b.front(i*1.032,-.044,3.019,.083,.813,'29231e')
            for i in [-1,1]:
                b.box(i*2.21,-.027,.754,.136,.143,3.36,'574336')


def west_shed(b):
    cartshed(b,5,3.52,4.68,'95563e',STONE)
    for x in [-7.04,-3.52,3.52]:
        b.box(x,-2.19,-.21,3.461,.133,2.969,'86543e',BRICK)
        b.front(x,-2.27,.07,1.404,2.218,'35291f')
        strap(b,x,-2.32,.085,1.297,1.111)
        b.box(x,-2.361,2.302,1.782,.24,.162,WOOD)


def south_shed(b):
    cartshed(b,4,3.961,6.09,'8b5335','826d50')
    with b.at(-7.384,-4.926,pi/2):
        cartshed(b,2,3.147,4.523,'905336',STONE)


def wheel(b,x,y,r):
    # Straight spokes, wooden felloes, iron tyre.
    with b.at(x,y,0,r-.018):
        b.beam((-.178,0,0),(.178,0,0),.165,'925035')
        def rim(t):return (0,r*cos(t),r*sin(t))
        for i in range(24):
            p=rim(i*pi/12)
            b.beam(p,rim((i+1)*pi/12),.073,'433934',.078)
            if i%2==0:b.beam((0,0,0),p,.049,'a2663b')


def cart(b):
    for x in [-.841,.841]:
        wheel(b,x,0,.772)
        b.box(.879*x,-.011,.92,.078,2.623,.607,'946b41',TIMBER)
        for j in range(4):b.box(x*.924,(j-1.5)*.783,.811,.064,.093,.922,WOOD)
        b.beam((x*.78,-1.214,.866),(x*.701,-3.868,.152),.108,'91603a')
    b.beam((-1,0,.754),(1,0,.754),.113,IRON)
    b.box(0,.012,.845,1.459,2.604,.138,'735437',TIMBER,base=True)
    b.box(0,1.248,.931,1.531,.13,.615,'815932',TIMBER)
    b.box(0,-1.286,.932,1.531,.13,.481,'a77c49',TIMBER)
    b.box(0,.121,.985,1.273,1.904,.368,'c49e57')


def yard(b):
    with b.at(1.691,1.04,-.44):
        cart(b)
    with b.at(7.16,-1.171,pi/2):
        b.box(0,0,-.483,3.123,1.061,1.148,'94846b')
        b.flat(0,0,.684,2.94,.898,'52706a',GLASS)
        for s in [-1,1]:
            b.box(0,.486*s,.659,3.128,.098,.139,'aa9b82')
            b.box(1.511*s,0,.659,.112,1.062,.138,'998d73')
    with b.at(-7.514,1.81,.248):
        for i in range(3):
            for j in range(2):
                b.box(0,(i-1)*.821,.321*j,1.372,.781,.317,'bf9350',TIMBER)
                for s in [-1,1]:b.box(s*.39,(i-1)*.821,.319*j,.039,.799,.34,'907345')
