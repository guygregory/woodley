"""Loddon Tea Gardens. The 1932 enclosure and the 1939/42 lists are
separate observations. A modelled assignment of use is conjectural.
"""
from masonry import *
from detail import rain,sash,panel_door,porch_light

# 658, the river group. M02/M03 show more ranges around a small yard.
# Reuse one shell for the long-lived south wing. Never infer use from
# its plan. The veranda and furnishings are a separate dated layer.
def early_yard(b):
    for x,y,w,d,a in [(1.09,13.16,18.2,6.73,pi/2),(-11.718,17.48,18.89,5.33,0),(7.64,12.04,10.53,6.29,pi/2)]:
        with b.at(x,y,a):
            b.box(0,0,-1,w,d,4.09,'926147',TIMBER)
            b.hip(0,0,3.08,w+.16,d+.13,1.82,'5a5752',.17,RED,tex=SLATE)
            for j in range(3):
                b.box((j-1)*w/3,-d*.5-.05,.06,2.35,.1,2.69,'654639',TIMBER)
                for i in (-1,1):
                    b.beam(((j-1)*w/3,-d*.5-.12,.21),((j-1)*w/3+i*1.13,-d*.5-.12,2.66),.093,WOOD)
            rain(b,0,-d*.5-.227,3.08,w,(-w*.47,w*.47))

def road_house(b):
    # No. 656 at the roadside. The later dual carriageway crosses this plot.
    b.box(0,0,-1,14.16,8.97,7.1,'a8674a',BRICK)
    b.hip(0,0,6.09,14.35,9.08,3.21,'5f6266',.44,tex=SLATE)
    for a in [0,pi]:
        with b.at(0,0,a):
            b.stack(-5.19,0,7.32,.91,.91,2.53)
            rain(b,0,-4.73,6.08,14.31,(-6.466,6.46))
            for j in range(-2,3):
                sash(b,j*2.81,-4.493,3.53,1.18,1.72)
                if j:sash(b,j*2.81,-4.493,.54,1.23,1.81)
            b.door(0,-4.5,.04,1.13,2.51,TEAL)
            b.box(0,-4.95,-.48,1.84,1.13,.55,STONE)
            for x in (-.764,.764):b.box(x,-5.33,.01,.136,.14,2.54,CREAM)
            b.hip(0,-5,2.57,1.94,1.21,.72,'525356',0,CREAM,tex=SLATE,along_x=False)
            b.box(0,-4.48,3,14.26,.138,.24,'c28261',BRICK)
            with b.at(0,0,pi/2):
                for x in (-2,2):
                    sash(b,x,-7.087,3.62,1.26,1.58)
                    sash(b,x,-7.087,.78,1.26,1.76)

def bungalow(b):
    b.box(0,0,-.98,7.22,9.52,3.94,'d7c19d',BRICK)
    b.hip(0,0,2.96,7.5,9.64,2.13,'916047',.31)
    b.stack(0,2.48,3.91,.81,.62,1.78)
    for a in [0,pi]:
        with b.at(0,0,a):
            with b.at(0,0,pi/2):
                for x in (-3,0,3):b.window(x,-3.622,.72,1.76,1.47,CREAM,3,2)
                rain(b,0,-3.88,2.98,9.56,(-4.23,4.23))
            b.door(0,-4.78,.1,1.08,2.31,'4c6055')
            for x in (-2,2):b.window(x,-4.78,.74,1.46,1.46)
    b.box(0,-5.24,-.27,2.69,1.09,.4,STONE)
    b.box(0,-5.27,2.38,2.81,1.27,.26,'5e544a')
    for x in (-1.21,1.21):b.box(x,-5.72,.07,.16,.17,2.33,CREAM)

def dive(b):
    # Face down local -Y towards the river. Board positions and
    # heights are illustrative. No baths are claimed at this exact spot.
    for j in range(-15,16):
        b.box(.365*j,0,.327,.355,3.98,.112,shade('9e815e',b.rand.uniform(.84,1.08)),TIMBER)
    for y in (-1.93,0,1.93):
        b.box(0,y,.106,11.53,.158,.24,WOOD,TIMBER)
        for x in (-5.51,-2.79,0,2.79,5.51):b.post(x,y,-1.45,.093,1.77,WOOD,8)
    for x,z in [(-2.943,2.03),(2.69,.86)]:
        for u in (-.435,.435):
            for v in (-1.819,.596):
                b.post(x+u,v,.427,.059,z-.396,IRON)
            b.beam((x+u,-1.81,.46),(x+u,.599,z),.083,TEAL)
            b.post(x+u,.594,z-.05,.046,.83,TEAL)
            b.post(x+u,-1.14,z-.05,.046,.83,TEAL)
            b.box(x+u,-.269,z+.739,.081,1.826,.088,TEAL)
        b.box(x,-1.32,z,.696,5.36,.136,CREAM,TIMBER)
        for i in range(round((z-.3)*3)):
            b.box(x,.608,z-.21-i*.311,.876,.096,.078,IRON)
    for x in (-.711,.011):
        b.post(x,-2.29,-.82,.047,1.79,TEAL)
        b.beam((x,-2.3,.94),(x,-1.61,.54),.086,TEAL)
    for j in range(5):b.box(-.35,-2.29,.309-j*.263,.73,.114,.055,SILL)
    for x in (-5.38,5.38):
        for y in (-1.82,0,1.81):b.post(x,y,.39,.061,1.06,CREAM,7)
        for z in (.94,1.39):b.box(x,0,z,.107,3.63,.085,TEAL)

def glasshouse(b):
    b.box(0,0,-.44,7.77,3.61,1.31,'a55b42',BRICK)
    b.box(0,0,.88,7.72,3.57,1.23,'709094',GLASS)
    for a in [0,pi]:
        with b.at(0,0,a):
            b.face([(-3.88,-1.81,2.1),(3.88,-1.81,2.1),(3.88,0,3.12),(-3.88,0,3.12)],'819fa2',GLASS)
            b.face([(3.871,-1.791,2.1),(3.871,1.791,2.1),(3.871,0,3.108)],'839fa3',GLASS)
            for j in range(-6,7):
                b.beam((j*.644,-1.8,2.1),(j*.644,0,3.139),.073,CREAM)
                b.box(j*.644,-1.802,.74,.07,.071,1.39,CREAM)
            for z in (.818,2.07):b.box(0,-1.808,z,7.811,.115,.082,CREAM)
            with b.at(0,0,pi/2):b.door(0,-3.92,.05,1.36,2.2,TEAL)
    b.box(0,0,3.1,7.79,.17,.08,CREAM)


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
                sash(b,x,-4.05,3.78,1.51,1.65,CREAM,3,4)
                if j:
                    b.window(x,-4.05,.68,2.14,1.9,CREAM,3,2)
                else:
                    b.door(x,-4.05,.08,1.51,2.42,TEAL)
            b.box(0,-4.09,2.92,14.4,.13,.32,CREAM)
            rain(b,0,-4.39,6.1,14.82,(-6.92,6.92))
            with b.at(0,0,pi/2):
                for x in (-2,2):
                    sash(b,x,-7.19,3.79,1.41,1.68)
                    sash(b,x,-7.19,.69,1.68,1.89)
                    b.box(x,-7.24,2.61,1.88,.18,.166,'a36850',BRICK)
            b.box(0,-4.069,.13,14.39,.096,.36,'926049',BRICK)

def veranda(b):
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
            for j in range(-5,5):
                b.box(2.16*(j+.5),-4.018,.312,.131,.139,3.88,'714932')
            rain(b,0,-4.32,4.53,20.46,(-9.84,9.84))
            with b.at(0,0,pi/2):
                for x in (-2.71,2.71):b.window(x,-10.116,1.38,1.12,1.94,CREAM,2,3)
                b.door(0,-10.115,.13,2.53,2.67,'476453')
                for k in range(-2,3):
                    b.box(0,-10.111,4.94+k*.172,1.22,.1,.063,'675949')
                b.box(0,-10.616,-.33,3.1,1.14,.52,STONE)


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
                for h in (.515,1.69):b.box(x-.424,-.889,h,.234,.052,.038,IRON)
                for h in (1.867,1.96,2.053):b.box(x,-.883,h,.454,.049,.059,'353c39')
                b.box(x-.66,-.84,.047,.073,.084,2.29,CREAM)
            for y in (-.8,.8):b.box(0,y,2.29,13.8,.175,.165,CREAM)
