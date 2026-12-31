"""Sherman's chapel. D97–99, K01–02, M01, M06, M10 and P15.

Use one stone shell through the changes of use. Coordinates centred on the
five-bay nave, facing west. Lengths read from the OS footprints, the 2008
section and the proportions of the elevations. See models/evidence.md.
"""
from masonry import *
from detail import rain, wall_cap, porch_light

PORTLAND='cebea2'
STONEWORK='e1d3b6'
SLATES='514b48'
STEEL='3b3e3c'


def arch(b,x,y,z,w,h,door=False):
    """Two narrow lights with a leaded lattice in a pointed stone surround."""
    spring=h-(.24 if door else .52)*w
    with b.at(x,y,0,z):
        a=w*.5
        crown=[(-a,spring),(-.72*a,spring+.51*(h-spring)),(0,h),
               (.72*a,spring+.51*(h-spring)),(a,spring)]
        b.face([(-a,-.019,0),(a,-.019,0)]+[(u,-.019,v) for u,v in crown[::-1]],
               '694731' if door else '324045',TIMBER if door else GLASS)
        for k in [-1,1]:
            b.box(a*k,-.031,-.023,.107,.13,spring+.06,PORTLAND)
            if not door:
                # Small cusps, in pairs below the pointed head.
                for j in [-1,1]:
                    b.beam((k*a*.5,-.042,h-.18*w),(k*a*.5+j*.49*a,-.042,spring),.045,STONEWORK)
        for (u,v),(s,t) in zip(crown,crown[1:]):
            b.beam((u,-.046,v),(s,-.046,t),.126,PORTLAND,.094)
            if door:b.beam((u*1.19,-.081,v+.153),(s*1.19,-.081,t+.153),.093,STONEWORK)
        if door:
            for j in range(-4,5):
                b.front(j*w*.103,-.031,.02,.012,h-.062-abs(j)*.046,'493124')
            for k in [-1,1]:
                b.box(k*a*1.19,-.087,spring-.054,.1,.112,.227,STONEWORK)
                b.box(k*.079,-.054,.88,.032,.072,.17,'ab8651')
            return
        b.box(0,-.076,-.08,w+.225,.214,.092,PORTLAND,base=True)
        b.box(0,-.056,0,.061,.066,h-.03,STONEWORK)
        # Slivers of leadwork clipped to the opening, without a texture atlas.
        for k in [-1,1]:
            for j in range(-2,10):
                p=j*.223
                u=max(-a,-p/1.24)
                v=min(a,(spring-p)/1.24)
                if v-u<.04:continue
                b.face([(k*u,-.025,p+1.24*u),(k*v,-.025,p+1.24*v),
                        (k*v,-.025,p+1.24*v+.018),(k*u,-.025,p+1.24*u+.018)][::k],'938c76')


def buttress(b,x,y):
    b.box(x,y-.125,-.45,.33,.38,1.18,PORTLAND)
    b.box(x,y-.09,.73,.27,.27,1.9,'d7c6a7')
    for z,d in [(.65,.46),(2.62,.36)]:
        b.box(x,y-.12,z,.372,d,.089,STONEWORK)
        b.face([(x-.18,y-.29,z+.089),(x+.18,y-.29,z+.089),
                (x+.18,y,z+.21),(x-.18,y,z+.21)],PORTLAND)


def tower(b):
    # West projection and small octagonal spire with the three-leaf terminal.
    b.box(0,-4.95,-.5,2.01,1.86,5.73,'dacbb0')
    for z,w,h,col in [(4.98,2.17,.14,'b29f84'),(5.11,2.27,.092,STONEWORK),
                      (5.20,2.08,.16,PORTLAND)]:
        b.box(0,-4.95,z,w,w-.14,h,col,base=True)
    for i in range(4):
        a=(.932 if i%2==0 else 1.005)
        with b.at(0,-4.95,i*pi/2):
            for j in range(-2,3):
                x=j*(.436 if i%2==0 else .396)
                b.box(x,-a,5.36,.219,.161,.279,STONEWORK)
                b.box(x,-a,5.625,.261,.215,.042,PORTLAND)
    b.post(0,-4.95,5.22,.986,3.92,'bbaa91',8,.061,pi/8)
    for n in range(8):
        with b.at(0,-4.95,n*pi/4+pi/8):
            b.beam((.984,0,5.32),(.061,0,9.14),.026,'ddcead')
    for k in [-1,0,1]:b.beam((0,-4.95,9.105),(.154*k,-4.95,9.48-.092*abs(k)),.079,'8b7c62')
    arch(b,0,-5.88,.205,1.18,2.18,True)
    for j in range(3):
        b.box(0,-6.02-j*.265,-.37,1.57+.083*j,.314,.601-.077*j,'ae9e84')
    b.box(0,-5.90,3.53,.92,.11,1.14,PORTLAND)
    b.front(0,-5.971,3.63,.722,.956,'3a3931')
    for j in range(9):
        b.box(0,-5.994,3.672+j*.106,.73,.076,.047,'dec9a8')
    b.box(0,-5.998,3.62,.043,.096,1.007,STONEWORK)
    b.box(0,-5.95,4.671,1.087,.13,.061,STONEWORK)


def chapel(b):
    # The earlier north windows are still described inside the lean-to (D98).
    b.box(0,0,-.52,6.30,9.12,3.95,'d9cbae')
    b.box(0,0,-.3,6.39,9.22,.643,'c7b492')
    b.hip(0,0,3.47,6.30,9.12,1.59,SLATES,0,'d5c7ae',PORTLAND,SLATE,.083)
    # Plain stucco at the gable, with a separate projecting stone coping.
    b.face([(-3.233,-4.651,3.467),(3.233,-4.651,3.467),(0,-4.651,5.06)],STONEWORK)
    for k in [-1,1]:
        b.beam((k*3.38,-4.672,3.461),(0,-4.672,5.124),.124,'a6957c')
        arch(b,k*1.946,-4.563,.973,.737,1.845)
        buttress(b,k*2.975,-4.565)
        with b.at(k*3.15,0,k*pi/2):
            for i in range(-2,3):arch(b,i*1.758,-.002,1.01,.813,1.87)
            for i in range(6):buttress(b,(i-2.5)*1.758,0)
            rain(b,0,-.092,3.412,9.39,[-3.1,3.1])
    tower(b)
    # Chancel. Its east windows are on the return between the extensions.
    b.box(0,7.32,-.48,6.23,5.58,3.906,'d5c6ab')
    b.hip(0,7.32,3.426,6.23,5.58,1.515,SLATES,0,'c4b094',PORTLAND,SLATE,.073)
    with b.at(0,10.11,pi):
        for k in [-1,1]:arch(b,k*1.59,0,1.022,.729,1.76)
    for k in [-1,1]:
        with b.at(k*3.115,7.32,k*pi/2):
            arch(b,1.12,0,1.067,.761,1.653)
            arch(b,-.912,0,.17,.94,2.19,True)


def south(b):
    # Return towards the separate hall. Later brickwork follows the
    # outside silhouette in K02. Its earlier finish is an interpretation.
    b.box(6.702,7.312,-.47,7.245,5.57,3.169,'c2aa81',BRICK)
    b.hip(6.702,7.312,2.699,7.245,5.57,1.718,'555044',0,'ba9c6e',tex=SLATE,over=.132)
    for j in [-1,1]:
        with b.at(6.72,7.312-2.79*j,(1-j)*pi/2):
            rain(b,0,-.123,2.706,7.63,[-3.219,3.219])
            for x in [-2.51,2.433]:b.window(x,0,1.134,.958,1.129,CREAM,2,2)
    b.door(6.80,4.51,.056,1.178,2.112,'8d7856')
    b.hip(6.8,4.14,2.235,2.216,.947,.563,SLATES,0,'bd9d75',tex=SLATE,over=.064,along_x=False)
    porch_light(b,7.84,4.51,1.91)
    with b.at(10.324,7.4,pi/2):
        for s in [-1,1]:b.window(1.11*s,0,1.01,1.034,1.237,CREAM,2,2)


def north(b):
    # 1985 consent for reconstruction. Existing in the 2004 photograph.
    b.box(-5.236,2.786,-.56,4.37,14.65,2.614,'ba9c73',BRICK)
    for y,s in [(-4.539,1),(10.111,-1)]:
        b.face([(-7.421,y,2.048),(-3.05,y,2.048),(-3.05,y,3.464)][::s],'b99f76',BRICK)
    b.face([(-7.554,10.261,2.032),(-7.554,-4.691,2.032),
            (-3.05,-4.691,3.485),(-3.05,10.261,3.485)],'575046',SLATE)
    with b.at(-7.423,2.8,-pi/2):
        rain(b,0,-.146,2.048,14.93,[-6.937,6.937])
    for x in [-5.875,-3.614]:
        b.box(x,-4.664,-.327,.32,.36,2.76+(x+5.875)*.29,'bfa17a',BRICK)
        b.box(x,-4.698,1.124,.364,.39,.118,SILL)
    arch(b,-4.77,-4.541,.134,1.059,2.125,True)
    arch(b,-6.624,-4.541,.785,.869,1.029)
    with b.at(-5.201,10.117,pi):
        for k in [-1,1]:arch(b,k*.971,0,.68,.91,1.06)
    for y in [-2.98,-.63,6.38,8.15]:
        for d,z,col in [(0,0,'ada08c'),(.087,.061,'556976')]:
            v=.627-d
            b.beam((-5.26-v,y,2.786-v*.322+z),(-5.26+v,y,2.786+v*.322+z),
                   1.2-2*d,col,.086)


def porch(b):
    # The little doorway under a parapet appears at the left edge of K27.
    b.box(-4.305,-2.464,-.387,2.475,4.15,3.904,STONEWORK)
    b.box(-4.305,-2.494,3.377,2.631,4.276,.17,PORTLAND)
    b.box(-4.297,-2.468,3.51,2.416,4.05,.061,'544e48')
    b.box(-4.3,-4.583,2.428,2.615,.258,.128,PORTLAND)
    arch(b,-4.23,-4.543,.086,1.269,2.099,True)


def rail(b):
    for k in [-1,1]:
        x=k*2.79
        b.box(x,-9.823,-.466,4.037,.24,.662,'aea088')
        for z in [.307,1.018]:b.box(x,-9.833,z,4.033,.049,.045,'898475')
        for j in range(24):
            u=x+(j-11.5)*.168
            b.box(u,-9.831,.194,.029,.028,.994,'aaa99a')
            b.post(u,-9.831,1.181,.051,.123,'acaa95',4,0)
        u=k*4.856
        b.box(u,-9.823,-.47,.477,.424,1.859,'c0ac8f')
        b.box(u,-9.823,1.297,.586,.564,.115,PORTLAND)
        b.hip(u,-9.823,1.398,.572,.522,.226,STONEWORK,over=.066)
    for i in range(10):
        b.box(.168*i-.786,-9.547+.439*i/10,.11,.026,.035,.896,'5b5e54')
    for z in [.247,.953]:b.beam((-.786,-9.547,z),(.73,-9.152,z),.051,'636550')


def wall(b):
    wall_cap(b,-1.78,-9.818,-.491,12.43,.319,1.204,'925440','ad6549')
    for j in range(28):b.box(-7.766+j*.446,-9.818,.756,.229,.318,.099,'a36248',BRICK)
    for i in range(7):
        with b.at(-6.92+1.479*i,-8.414):
            b.post(0,0,-.274,.31,.76,'674b39',9,.439)
            for x,y,z,r in [(-.29,.263,.447,.449),(.322,-.125,.38,.451),(0,.174,.618,.463)]:
                c=b.rand.choice(['527141','7e8b3f','668235'])
                b.post(x,y,z,r,.337,c,7,r*.87)
                b.post(x,y,z+.337,r*.87,.264,c,7,.142)


def hall(b):
    # M10/M13 show a 20 m hall, shorter than the modern 29 m map outline.
    b.box(0,0,-.53,19.44,8.653,3.663,'a8583f',BRICK)
    b.hip(0,0,3.133,19.44,8.653,1.547,'625c54',0,'c99571',tex=SLATE,over=.137)
    with b.at(-9.72,0,-pi/2):
        b.box(0,-.015,0,2.282,.18,2.365,'873e32',TIMBER)
        for k in [-1,1]:
            b.box(.515*k,-.119,.046,.981,.094,2.178,'60372d',TIMBER)
            b.box(.078*k,-.197,.927,.043,.103,.3,'d2b580')
        b.box(0,-.169,2.354,2.62,.391,.122,'aa512e')
        b.box(3.069,-.061,1.444,1.419,.115,.568,'f2e5cb')
        for j in range(2):b.front(3.069,-.128,1.618+j*.163,1.11,.049,'764961')
    for k in [-1,1]:
        with b.at(0,-4.33*k,(1-k)*pi/2):
            rain(b,0,-.146,3.144,19.79,[-8.97,8.97])
            for i in range(3):
                for j in [-1,1]:b.window((i-1)*5.643+j*1.083,0,1.11,1.85,1.413,'ebddc1',3,2)


def hall_end(b):
    b.box(14.372,0,-.534,9.33,8.665,3.676,'9f5841',BRICK)
    b.hip(14.372,0,3.142,9.33,8.665,1.571,'635c56',0,'bd9068',tex=SLATE,over=.097)
    with b.at(19.037,0,pi/2):
        b.door(0,0,0,1.59,2.223,'883a33')
        for k in [-1,1]:b.window(k*2.546,0,1.116,1.76,1.289,'ebddc1',3,2)
