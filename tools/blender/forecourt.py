"""The Wokingham Road garage and showroom, west of Loddon Bridge.

The 1939 trade entries do not identify the rooms used by the café. V25
supplies the shapes at the front, M23–25 the lengths behind. Colours,
the precise sequence between observations and early roof heights are
inferences. Keep the setback between 658 and the garage on every plan.
"""
from masonry import *
from wetland import form
from inn import lettering
from detail import rain, sash, vent, panel_door

CHARCOAL='353d42'
LIGHT='e3dac5'
GLINT='637f85'
SILVER='a4acaa'
DUN='937361'


def glow_house(b):
    # The paired upper oriels are carried by brackets above the lower
    # windows. Do not identify the house itself as the café.
    b.box(0,0,-.53,10.51,10.91,6.42,'a3543e',BRICK)
    b.box(0,0,3.25,10.53,10.96,2.75,'e6d9c0')
    b.hip(0,1.35,5.93,10.51,8.22,2.95,'723d30',.68)
    for x in [-2.64,2.64]:
        b.hip(x,-3.338,5.96,5.23,5.97,2.78,'804430',0,LIGHT,over=.27)
        b.box(x,-5.61,3.12,3.66,1.44,2.83,'e3dcc5')
        b.box(x,-5.92,3.089,3.78,1.06,.179,'4a4032',base=True)
        b.box(x,-6.19,5.87,3.92,.85,.194,'594738')
        b.window(x,-6.362,4.103,2.96,1.43,'efebd9',4,2)
        b.window(x,-5.477,.675,2.85,1.713,LIGHT,4,2)
        for s in [-1,1]:
            b.beam((x+s*1.54,-5.485,2.47),(x+s*1.54,-6.28,3.12),.146,'4d3b31')
            with b.at(x+s*1.845,-5.889,s*pi/2):
                b.window(0,0,4.103,.718,1.44,LIGHT,1,2)
            b.box(x+1.72*s,-6.351,3.27,.13,.123,2.62,'5d493a')
            b.beam((x,-6.649,8.82),(x+s*2.952,-6.649,5.911),.15,'443c34')
        for j in range(-1,2):
            b.box(x+j*1.071,-6.606,5.99,.157,.175,2.73-abs(j)*1.062,'514235')
        b.beam((x-.882,-6.641,6.1),(x,-6.641,7.2),.09,'514235')
        b.beam((x+.882,-6.641,6.1),(x,-6.641,7.2),.09,'514235')
    panel_door(b,0,-5.491,.21,1.115,2.17,'354542')
    b.hip(0,-5.94,2.62,1.91,1.22,.586,'774131')
    for j in range(3):b.box(0,-5.699-.194*j,-.25,1.93+j*.12,.72,.543-.081*j,'978779')
    for u in [-1,1]:
        b.stack(u*4.11,.57,6.79,.712,1.35,2.37)
        with b.at(5.267*u,0,u*pi/2):
            for x in [-2.33,2.341]:
                sash(b,x,0,.916,1.34,1.23)
                sash(b,x,0,4.07,1.23,1.215)
    with b.at(0,5.492,pi):
        for x in [-3.18,0,3.18]:
            sash(b,x,0,4.033,1.553,1.19)
            if x:sash(b,x,0,.82,1.51,1.56)
        b.door(0,0,.033,1.04,2.25,'46433d')
        rain(b,0,-.166,5.921,10.91,[-4.95,4.96])


def workshop(b):
    # The principal roof continues behind the glazed gable in V25.
    b.box(0,0,-.73,7.05,22.81,3.89,'99513f',BRICK)
    b.hip(0,0,3.16,7.05,22.81,2.47,'675248',0,'bc835e',over=.104,tex=SLATE)
    b.box(.27,-11.427,-.04,1.12,.084,2.41,'393835')
    panel_door(b,.27,-11.463,.042,1.003,2.287,'4f4639')
    for x in [-2.247,2.176]:
        b.window(x,-11.426,.974,.791,1.28,'473831',1,2)
        for i in range(-3,4):b.box(x+i*.144,-11.456,2.322-.017*abs(i),.118,.089,.214,'cf8767',BRICK)
    for s in [-1,1]:
        with b.at(s*3.53,.03,s*pi/2):
            for j in range(5):
                x=8.47-4.214*j
                b.window(x,0,1.712,1.113,.95,'8c7f66',3,2)
                b.box(x+1.767,0,-.674,.329,.23,3.79,'a26749',BRICK)
            rain(b,0,-.118,3.143,22.89,[-10.93,.73,11])
    with b.at(0,11.43,pi):
        b.box(0,0,-.421,4.75,.113,3.43,'4a4a41',TIMBER)
        for x in [-1.16,1.16]:
            b.window(x,-.09,1.827,2.01,.62,LIGHT,4,1)


def globe_pump(b,tall=False):
    col='a64433' if tall else '3b5551'
    b.post(0,0,0,.267,.092,'55443e',12)
    b.post(0,0,.09,.22,1.597,col,12,.191)
    b.box(0,-.14,1.112,.37,.191,.369,'354043')
    b.post(.044,-.147,1.404,.128,.084,'8e7755')
    form(b,0,-.244,1.31,.106,.031,.103,'f2e7c9')
    b.beam((0,-.274,1.31),(.04,-.274,1.365),.012,DARK)
    if tall:
        b.post(0,0,1.584,.223,.237,'aa613b',16,.14)
        b.post(0,0,1.821,.112,1.084,'7c654f',12)
        b.post(0,0,2.892,.165,.074,'51493e',12)
        top=3.111
    else:
        b.post(0,0,1.617,.279,.114,'917653',12)
        b.post(0,0,1.714,.197,.106,IRON,10)
        top=1.956
    form(b,0,0,top,.195,.195,.205,'ffefd0',12)
    # Short nozzle and the visible loop of the hose.
    start=(.161,0,1.41)
    for i in range(1,16):
        t=i*pi/8
        end=(.358-.211*cos(t),-.065,.885+.572*cos(t)+.251*sin(t))
        b.beam(start,end,.033,'322f2b')
        start=end
    b.beam(start,(.221,-.204,1.224),.052,'8c7963')


def filling(b,sign=True):
    # Framed glazing sits under a triangular set of rafters. This is a
    # continuation of the garage ridge, with open sides at street level.
    w=3.634
    for i in [-1,1]:
        b.post(i*3.394,-1.363,-.377,.097,3.547,'463e37')
        b.box(i*3.462,0,2.956,.194,3.79,.23,'ddd3be')
        pts=[(i*w,-1.915,3.16),(0,-1.915,5.638),(0,1.92,5.638),(i*w,1.92,3.16)]
        b.face(pts if i<0 else pts[::-1],'655248',SLATE)
        b.beam((i*w,-1.947,3.16),(0,-1.947,5.638),.107,'ebddc0')
    b.face([(-w,-1.91,3.141),(w,-1.91,3.141),(0,-1.91,5.611)],'6c8793',GLASS)
    for j in range(-5,6):
        h=2.487-abs(j)*.415
        b.box(j*.606,-1.946,3.122,.066,.084,h,'e5dec4')
    b.box(0,-1.932,3.071,w*2,.168,.117,'463c32')
    b.box(0,-1.975,4.031,4.424,.104,.441,LIGHT)
    lettering(b,'FILLING STATION',0,-2.031,4.25,4.237,.328,'3e3932')
    if sign:
        b.beam((3.212,-1.34,3.63),(3.212,-3.14,3.63),.053,'373c3a')
        b.beam((3.212,-1.4,3.985),(3.212,-2.293,3.63),.044,'373c3a')
        b.box(3.212,-2.431,2.76,.084,1.379,.827,'e9dfc1')
        for s in [-1,1]:
            with b.at(3.212+s*.049,-2.431,s*pi/2):
                lettering(b,'GLOWWORM',0,-.017,3.342,1.293,.172,'453a36')
                lettering(b,'GARAGE',0,-.017,3.041,1.058,.218,'84392b')
    b.box(0,-1.798,-.414,6.48,1.412,.604,'c6b69b')
    for x in [-2.316,0,2.316]:
        with b.at(x,-2.192 if x<0 else -1.544,z=.193):
            globe_pump(b,x<0)
    for i in range(3):
        b.box(.747+i*.218,-1.433,.199,.183,.26,.341,['a47655','ab8c40','566662'][i])
    b.box(-2.64,.961,-.122,.85,.59,1.01,'756048',TIMBER)


def joined(b):
    # On M24 no. 658 has been extended at the back and now touches
    # the long workshop. These additions do not alter its road face.
    b.box(3.076,0,-.814,5.971,13.63,3.935,'a9624a',BRICK)
    b.box(3.076,0,3.117,6.24,13.96,.296,'625b52',top='857b6a')
    b.box(11.227,5.341,-.86,10.712,2.926,4.012,'a56546',BRICK)
    b.box(11.227,5.341,3.124,10.97,3.16,.27,'645c52',top='8a8277')
    b.window(1.943,-6.831,.623,3.04,1.983,LIGHT,4,2)
    b.door(4.817,-6.831,0,1.148,2.311,'504235')
    with b.at(8.46,6.854,pi):
        for x in [-6.11,-2.48,1.71,5.586]:b.window(x,0,1.17,2.31,1.39,LIGHT,4,2)


def wing(b,w=10.98):
    b.box(0,0,-.93,w,15.65,4.75,'a86649',BRICK)
    b.box(0,0,3.791,w+.3,15.92,.229,'635850',top='94887a')
    n=int(w/4)
    for j in range(n):
        x=(j-(n-1)*.5)*w/n
        b.box(x,-7.86,-.525,3.684,.101,3.741,'6f7671')
        b.window(x,-7.93,2.073,3.429,.692,DARK,6,1)
    for j in range(3):
        b.box(.81,5.742*(j-1),4.02,w*.749,.844,.196,'6d685e',top='8da1a1')


def island(b):
    b.box(0,0,3.819,8.603,10.973,.48,'ded8c9',top='8b8b80',base=True)
    b.box(0,0,4.037,8.625,10.995,.157,'ad432b',top=False)
    for x in [-3.51,3.51]:
        b.box(x,0,-.61,.21,.25,4.448,'dad6c4')
    b.box(.028,-.984,-.45,1.02,6.76,.62,'c6b69b')
    for y in [-3.038,-.911,1.26]:
        b.box(0,y,.17,.59,.81,1.58,'b43f30')
        b.box(0,y,1.25,.697,.859,.584,LIGHT)
        b.box(0,y,1.383,.71,.653,.262,CHARCOAL)


def substation(b):
    b.box(0,0,-.87,3.79,8.62,3.571,'9c593e',BRICK)
    b.box(0,0,2.649,4.05,8.92,.287,'6e6962')
    for i in [-1,1]:
        b.box(i*.77,-4.329,.11,1.515,.128,2.26,'414f46')
        for j in range(6):b.box(i*.77,-4.414,1.665+.094*j,1.23,.049,.059,'646c60')



def link(b):
    # The small hatched rectangle between buildings on M23.
    b.box(0,0,2.943,6.992,6.473,.273,'867361',top='938777',base=True)
    for x in [-3.01,3.01]:
        for y in [-2.933,2.86]:
            b.post(x,y,-.52,.083,3.514,'655747')


def shutters(b,x,y,w=3.182,h=2.89,colour='8a9690'):
    b.box(x,y,-.49,w,.142,h+.49,colour)
    for j in range(12):
        b.front(x,y-.081,.22+.208*j,w,.027,'bfb9a8')
    for t in [-1,1]:b.box(x+t*w/2,y,-.32,.127,.207,h+.4,CHARCOAL)
    b.box(x,y,h,w+.227,.379,.31,SILVER)


def motor_sales(b):
    # Keep this little gable through the car-sales years. It is the
    # 6.4 m ridge in V28–V30, not the taller range farther back.
    b.box(0,0,-.886,8.17,14.07,4.101,'e1d9c3',BRICK)
    b.hip(0,0,3.215,8.17,14.07,3.135,'88857b',0,'e7dfc9',tex=PLAIN,over=.162)
    for s in [-1,1]:
        for i in range(11):
            x=s*4.05
            y=1.29*i-6.42
            b.beam((x,y,3.386),(0,y,6.41),.061,'9f9a8c')
    with b.at(0,7.06,pi):
        b.window(.81,0,1.18,3.62,1.37,LIGHT,4,2)
        b.door(-2.677,0,.03,1.149,2.227,'655a4e')
    with b.at(4.089,0,pi/2):
        b.window(4.71,0,1.17,3.621,1.496,LIGHT,4,2)


def low_rooms(b):
    # The adjacent block and workshop on M23. Its width allows the small
    # set-back in the back wall to remain distinct from the long range.
    b.box(-6.85,0,-.859,13.676,14.076,4.086,'d5caba',BRICK)
    b.box(-6.853,0,3.194,13.907,14.36,.337,'b5afa1',top='91897c')
    b.box(10.721,-3.601,-.85,5.098,6.885,3.945,'c9b69e',BRICK)
    b.box(10.721,-3.601,3.042,5.04,7.022,.247,'dbd1c1',top='837b70')
    with b.at(10.719,-.126,pi):shutters(b,0,0,3.671,2.69)
    with b.at(-13.721,.08,-pi/2):
        for j in range(4):shutters(b,(j-1.5)*3.327,0,2.764)


def early_face(b):
    for j in range(4):
        x=j*4.429-6.573
        if j==0:shutters(b,x,0)
        else:b.window(x,0,.371,4.062,2.39,LIGHT,3,2)
    b.door(10.65,0,.046,1.12,2.282,'514c3c')
    b.window(14.61,0,.459,4.856,2.363,'ede2c5',4,2)
    b.box(3.157,-.174,2.966,25.952,.449,.523,'eae0c9')


def fascia(b,boarded=False):
    # The front is on the former forecourt. Keep the same divisions
    # whether the window is open for business or boarded in V29.
    b.box(0,0,-.745,22.146,3.88,3.848,'eee6cf',BRICK)
    b.box(0,0,3.034,22.683,4.354,.639,'dad3c2',top='918d7c')
    b.box(0,-2.181,3.106,22.663,.161,.133,'9f9684' if boarded else '9c3825')
    for i in range(5):
        x=(i-2)*4.373
        b.box(x-2.084,-2.054,-.56,.27,.372,3.727,'dfd7c7')
        if boarded:
            for j in range(4):
                b.front(x+(j-1.5)*.983,-1.971,-.08,.977,2.997,shade('8b7460',b.rand.uniform(.83,1.09)),TIMBER)
        else:
            b.window(x,-1.954,.192,4.017,2.614,'c4c0b3',3,1)
    if not boarded:lettering(b,'Davenport Vernon',.2,-2.207,3.484,6.27,.31,'493b33')
    for s in [-1,1]:
        with b.at(11.094*s,0,s*pi/2):
            if boarded:b.front(0,0,.115,3.19,2.7,'8b7662',TIMBER)
            else:b.window(0,0,.271,3.436,2.544,'d6ccb8',3,1)


def office(b):
    b.box(0,0,-.75,7.87,8.028,3.87,'d4cab8',BRICK)
    b.box(0,0,3.05,8.19,8.34,.323,'a69b8d',top='837d75')
    with b.at(3.958,0,pi/2):
        b.window(-2.342,0,1.024,2.2,1.47,LIGHT,3,2)
        b.window(.214,0,1.024,1.958,1.47,LIGHT,3,2)
        b.door(2.739,0,.053,1.438,2.35,'595448')


def rear_shop(b):
    # Shared by the 1998 arrangement, the boarded showroom, the dealer
    # and the more recent views. Roller doors on the sides, gable faces
    # the road. V29 photos 10–13, V31 sheet 5, D61.
    w=17.388
    b.box(0,0,-.777,w,22.608,3.304,'995742',BRICK)
    b.box(0,0,2.52,w+.146,22.709,3.626,'343d43',TIMBER)
    b.hip(0,0,6.135,w+.18,22.734,1.427,'645f56',0,CHARCOAL,'454444',tex=PLAIN,over=.14)
    for t in range(13):
        for s in [-1,1]:
            x=s*8.763
            y=(t-6)*1.827
            b.beam((0,y,7.614),(x,y,6.188),.061,'74746d')
    for j in range(4):
        x=-6.717+3.17*j
        b.window(x,-11.381,3.869,1.344,1.273,'b4b1a6',2,1)
        if j<3:b.window(x,-11.342,1.159,1.249,1.071,'bcbdb3',2,1)
    for s in [-1,1]:
        with b.at(s*8.777,0,s*pi/2):
            rain(b,0,-.186,6.144,23.18,[-10.783,10.84])
            b.window(-7.722,0,3.793,1.211,1.191,SILVER,2,2)
            for x in [2.99,6.718]:shutters(b,x,-.044,3.273,3.143,'948e84')
            b.door(-1.72,-.025,.136,1.702,2.324,'8d8277')
            b.window(-4.357,0,1.026,1.81,1.188,SILVER,2,1)
    with b.at(0,11.372,pi):
        for x in [-6.19,0,5.37]:b.window(x,0,3.693,1.67,1.41,SILVER,2,2)


def display_glass(b,x,y,w,n,door=False):
    b.front(x,y,.117,w,2.982,'232f35',GLASS)
    for j in range(n):
        u=x+w*((j+.5)/n-.5)
        b.front(u,y-.016,.162,w/n-.065,2.821,shade('56717b',b.rand.uniform(.88,1.12)),GLASS)
    for s in [-1,1]:
        b.box(x+s*w/2,y-.026,.1,.103,.168,2.976,CHARCOAL)
        if door:b.box(x+s*.173,y-.117,.733,.041,.136,.757,'d8d0bb')
    b.box(x,y-.092,-.281,w,.29,.451,'7c786a')
    b.box(x,y-.09,3.061,w,.21,.136,'343938')


def motorcycle_shop(b):
    # V30 §3.5, V31, V32, V36. Timber-toned higher entrance inset
    # and the shallow projecting lid are separate from changing signs.
    b.box(0,0,-.643,20.347,13.412,4.672,CHARCOAL,TIMBER,top='898981')
    b.box(0,7.18,-.641,5.377,1.629,4.669,CHARCOAL,TIMBER)
    b.box(6.769,-6.724,-.618,6.717,.527,5.633,'8f7861',TIMBER)
    b.box(6.769,-6.724,4.963,6.89,.601,.117,SILVER)
    for j in range(17):b.box(3.557+j*.404,-7.005,.066,.074,.045,4.913,'79614c')
    for s in [-1,1]:
        b.box(s*10.108,.016,3.992,.203,13.513,.142,'6c7676')
        with b.at(s*10.182,0,s*pi/2):
            display_glass(b,-s*4.193,-.037,3.77,3)
            b.door(s*1.006,-.032,.05,1.12,2.27,'98978e')
    for sign in [-1,1]:b.box(0,sign*6.65,3.994,20.346,.164,.139,'737b7b')
    display_glass(b,-6.814,-6.736,5.011,4,True)
    display_glass(b,-.391,-6.736,6.65,4)
    display_glass(b,6.763,-7.062,5.402,4,True)
    b.box(-3.357,-7.321,3.217,13.712,1.732,.219,'282f33',base=True)
    for j in range(7):b.box(-9.156+j*1.855,-7.788,3.185,.513,.1,.053,'ffe5b2',base=True)
    for u in [-9.508,9.524]:
        b.box(u,0,3.999,.187,12.94,.122,'c0bebb')
    vent(b,3.43,4.482,4.037,1.596,1.271,.781)
    vent(b,5.74,4.482,4.037,1.596,1.271,.781)


def dealer_sign(b):
    # V35. Raised lettering and flags as separate dated geometry.
    b.box(0,0,3.431,5.871,.143,1.146,'282525')
    lettering(b,'HARLEY-DAVIDSON',0,-.113,3.99,5.543,.771,'ec762d')
    for i in range(3):
        x=-3.53+2.652*i
        b.post(x,-8.417,-.712,.075,6.588,'b1aea3')
        b.beam((x,-8.417,5.821),(x-.939,-8.417,5.821),.056,IRON)
        colour=['414044','bf581c','383b3a'][i]
        for j in range(6):
            def point(u,v):return (x-u*.155,-8.417+.065*sin(1.23*u+.61*v+i),5.786-v-.073*u/6)
            p=[point(j,0),point(j+1,0),point(j+1,2.38),point(j,2.38)]
            b.face(p,colour)
            b.face(p[::-1],colour)


def bike(b):
    # Approximate tourer for the birthday photograph. Keep the hubs,
    # handlebars, headlight and two inclined forks readable side on.
    for x in [-.776,.79]:
        for j in range(14):
            def rim(i,r,y):
                a=i*pi/7
                return x+cos(a)*r,y,.352+sin(a)*r
            for a,c,d,e,colour in [(.347,.347,-.107,.107,'2c2925'),(.347,.246,.107,.101,'393938'),(.246,.347,-.101,-.107,'302f30')]:
                b.face([rim(j,a,d),rim(j+1,a,d),rim(j+1,c,e),rim(j,c,e)],colour)
            if not j%2:b.beam((x,0,.352),rim(j,.256,0),.032,'c1bfb2')
        form(b,x,0,.352,.1,.143,.1,'999893',8)
    b.beam((-.776,0,.352),(.221,0,.386),.133,CHARCOAL)
    b.box(-.17,0,.337,.57,.452,.391,'645b4f')
    for y in [-.137,.137]:
        b.beam((.79,y,.351),(.441,y,1.144),.076,SILVER)
        b.beam((-.113,y,.421),(.456,y,.966),.06,SILVER)
        b.beam((-.796,y,.396),(-.456,y,.763),.064,SILVER)
    b.beam((-.86,-.243,.288),(.179,-.243,.264),.091,SILVER)
    form(b,.138,0,.819,.326,.235,.177,'813e2f')
    form(b,-.476,0,.782,.371,.234,.103,'3a312c')
    form(b,.571,0,1.024,.106,.109,.11,'ebe0c0')
    b.beam((.474,.411,1.197),(.474,-.411,1.197),.052,CHARCOAL)
    b.beam((.454,0,1.195),(.466,0,.901),.052,IRON)



def canopy(b,period):
    # Three islands, each with two pumps, in the 1998 site survey.
    # All the roof endpoints are invariant across the change of colours.
    shade1,shade2,fin=[('dcd5c5','bd3d2c','8c382a'),('419248','c5cf48','27703b'),
                        ('ffca35','c63b27','d9b235')][period]
    b.box(0,0,4.221,28.316,22.327,.629,'e7e2d5',top='949086',base=True)
    b.box(0,0,4.34,28.352,22.371,.437,shade1,top=False)
    b.box(0,0,4.262,28.354,22.373,.131,shade2,top=False)
    b.box(0,0,4.824,28.395,22.388,.067,'e6e4da',top='b3b1a6')
    for x in [-9.271,0,9.271]:
        for s in [-1,1]:
            b.box(x,3.882*s,-.39,.524,.621,4.642,LIGHT)
            b.box(x,3.882*s,3.812,.604,.699,.422,shade1)
            b.box(x,3.882*s,4.049,1.362,1.02,.21,LIGHT,base=True)
            b.box(x,4.229*s,-.432,1.934,4.716,.614,'b8b2a4')
            b.box(x,4.851*s,.179,1.222,.658,1.59,'565451')
            b.box(x,4.851*s,.356,1.261,.678,.686,shade1)
            b.box(x,4.851*s,1.722,1.418,.819,.244,'dad4c0')
            b.box(x,4.851*s,2.215,1.911,1.187,.181,shade1,base=True)
            b.box(x,4.851*s,2.365,1.919,1.189,.049,shade2)
            b.box(x,3.982*s,1.937,.469,.098,.29,fin)
            for t in [-1,1]:
                b.box(x+t*.571,4.863*s,1.529,.078,.127,.756,'bcbdbd')
                b.box(x+t*.733,4.851*s,.311,.071,.072,1.351,'403d36')
                b.post(x+t*.663,6.371*s,-.383,.069,1.344,shade1)
                b.post(x+t*.663,6.371*s,.791,.071,.128,CHARCOAL)
                for j in range(2):
                    y=4.851*s+j*.149
                    b.beam((x+t*.626,y,1.192),(x+t*.821,y,.457),.044,CHARCOAL)
                    b.beam((x+t*.821,y,.457),(x+t*.801,y,1.457),.047,CHARCOAL)
                    b.box(x+t*.807,y,1.407,.098,.11,.168,[fin,'256254'][j])
            for u in [-3.158,3.158]:b.box(x+u,4.83*s,4.181,.468,.868,.111,'f9e9bd',base=True)
        for t in [-1,1]:
            b.box(x,t*10.94,4.202,.321,.21,.068,'544f47',base=True)
    for j in range(32):
        b.box(-13.71+j*.881,0,4.877,.048,22.033,.041,'979789')
    for i in [-1,1]:
        b.box(i*14.117,0,4.879,.138,22.418,.119,'d9d4c7')
        b.box(0,i*11.128,4.879,28.424,.134,.121,'dfdbce')
        if period==2:
            with b.at(0,-11.221*i,0 if i==1 else pi):
                lettering(b,'Shell',11.826,0,4.556,1.42,.346,'b6261c')
        elif period==1:
            with b.at(0,-11.221*i,0 if i==1 else pi):
                lettering(b,'BP',11.826,0,4.561,.582,.316,LIGHT)


def price_board(b,period):
    bg,edge=['ad402c','317740','dba318'][period],['d6ccba','d4d230','ba342b'][period]
    b.box(0,0,-.468,1.516,.314,4.93,bg)
    b.box(0,0,3.936,1.544,.337,.539,edge)
    for s in [-1,1]:
        with b.at(0,0,0 if s<0 else pi):
            b.front(0,-.182,3.014,1.335,1.131,'ebe6d8')
            if period:lettering(b,'Shell' if period==2 else 'BP',0,-.209,3.534,1.036 if period==2 else .766,.449,edge if period==2 else bg)
            for i in range(4):
                b.front(0,-.18,.82+.53*i,1.161,.341,'343e39')
                b.front(.408,-.186,.914+.53*i,.2,.163,LIGHT)


def service_store(b,late=False):
    # The older elevations show a hipped roof. The latest flat returns
    # have an L-shaped plan and include lower plant on one side.
    w,d=(15.919,7.129) if late else (18.31,10.211)
    b.box(0,0,-.752,w,d,4.036,'bfa578',BRICK)
    if late:
        b.box(-2.853,4.884,-.758,10.214,4.298,4.024,'b09975',BRICK)
        for u,v,r,t in [(0,0,w,d),(-2.855,5.36,10.224,3.56)]:
            b.box(u,v,3.118,r+.067,t+.187,.764,'c8bfaa',top='807e79')
            b.box(u,v,3.842,r+.193,t+.271,.106,'ded3bc')
        b.box(5.084,5.18,-.743,4.941,3.31,3.377,'aea58f')
        vent(b,5.082,5.194,2.64,1.13,1.31,.754)
    else:b.hip(0,0,3.245,w,d,2.39,'79644c')
    y=-d/2
    b.box(0,y-.123,2.841,w+.17,.387,.439,'f4e9ca')
    b.box(0,y-.338,2.869,w+.205,.049,.097,'7b6e57' if not late else 'd88420')
    for i in range(4):
        x=(i-1.5)*2.97
        if i==3:
            b.window(x,y-.031,.149,2.788,2.587,CHARCOAL,2,1)
            for sign in [-1,1]:b.box(x+sign*.123,y-.142,.842,.044,.132,.567,SILVER)
        else:b.window(x,y-.031,.351,2.792,2.322,CHARCOAL,2,1)
    for x in [-6.83,6.414]:
        b.box(x,y-.437,-.313,.963,.765,1.631,'716c5f')
        b.box(x,y-.437,1.278,1.009,.819,.106,LIGHT)
    for i in range(6):b.post((i-2.5)*2.456,y-1.17,-.489,.062,1.328,'6b7270')
    with b.at(-w*.5-.017,0,-pi/2):
        b.door(1.845,0,.124,1.123,2.224,'615e55')
    rain(b,0,y-.12,3.373,w,[-w*.48,w*.482])


def wash(b):
    # A narrow, open ended bay, retained independently of the sales hut.
    for s in [-1,1]:
        for j in [-1,0,1]:
            b.box(s*1.955,4.419*j,-.615,.181,.232,4.37,'c5bfae')
        b.box(s*1.93,0,-.321,.156,8.414,1.475,'827b6b')
        b.box(s*1.937,0,1.086,.096,8.312,2.594,'97a49f',GLASS)
    b.box(0,0,3.609,4.511,9.824,.323,'a09787',top='a3b7b1',base=True)
    for j in range(5):b.box(0,-4.73+j*2.366,3.884,4.539,.123,.136,'d5cfc1')
    lettering(b,'WASH',0,-4.96,3.765,1.271,.237,'ebe6d5')



def register(entry):
    from functools import partial
    # Only use the effective modern datum in the part of the site which
    # has been made level. The early frontage sits a little higher west.
    def part(key,fn,x,y,start,end,refs,seen=(),level=5.82,yaw=146):
        a=radians(146)
        e=round(471+x*cos(a)-y*sin(a),4)
        n=round(-458+x*sin(a)+y*cos(a),4)
        entry('bridge',key,fn,e,n,yaw,start,end,refs,seen,level)

    old='M05 M23 M24 M25 V21 V22 V24 V25'
    part('GlowHouse',glow_house,16.216,-1.58,1939,1998,old,(1959,1965,1974),6.071)
    part('GlowGarage',workshop,1.415,4.52,1939,1998,old,(1959,1965,1974))
    part('Globes',filling,1.415,-8.758,1939,1965,old,(1959,))
    part('GlassGable',partial(filling,sign=False),1.415,-8.758,1965,1974,old,())
    part('GarageLink',link,-5.592,-4.193,1959,1998,'M23 M24 M25 V26',(1959,1965,1974))
    part('GlowExtension',joined,4.939,-.213,1965,1998,'M23 M24 M25 V26',(1965,1974),6.036)
    part('BackGarage',wing,-6.643,22.142,1965,1998,'M23 M24 M25 V26',(1965,1974))
    part('NewWorkshop',partial(wing,w=8.864),9.508,22.142,1974,1998,'M24 M25 V26',(1974,),5.956)
    part('PowerRoom',substation,20.832,18.235,1974,1998,'M24 M25 V26',(1974,),6.208)
    part('OneIsland',island,1.413,-13.972,1974,1998,'M23 M24 M25 V26',(1974,))
    part('CarRoof',motor_sales,-18.279,-.342,1959,2015,'M23 M08 M25 M15 V26 V27 V28 V29 V30',(2010,2013))
    part('CarRooms',low_rooms,-22.365,-.342,1959,2015,'M23 M08 M25 M15 V26 V27 V28 V29',(1959,1965,1974,1998,2010,2013))
    part('FirstShowroom',early_face,-27.043,-7.419,1959,1998,'M23 M08 M25 M15 V26')
    part('CarOffice',office,-29.456,10.684,1998,2015,'V26 V28 V29 V31',(1998,2010))
    part('CarWindows',fascia,-25.258,-9.322,1998,2010,'V26 V27 V28 V29',(2005,))
    part('WindowBoards',partial(fascia,boarded=True),-25.258,-9.322,2010,2015,'V28 V29',(2010,2013))
    part('HighWorkshop',rear_shop,-42.101,20.462,1998,None,'V26 V28 V29 V30 V31 V32 D61 M22',(1998,2010,2013,2014))
    part('BikeRoom',motorcycle_shop,-28.462,1.274,2015,None,'V30 V31 V32 V35 V36 M22 D61',(2019,2026))
    part('DealerFlags',dealer_sign,-31.819,-6.994,2015,2026,'V32 V35 V36',(2019,))
    for a,b,i,name in [(1998,2014,0,'Filling'),(2014,2026,1,'Green'),(2026,None,2,'Yellow')]:
        refs='V26 V28 V33 K62 V34 M22 D61'
        part(name+'Roof',partial(canopy,period=i),2.561,-2.376,a,b,refs,(a,),yaw=153.6)
        part(name+'Pylon',partial(price_board,period=i),11.93,-19.213,a,b,refs,level=6.097,yaw=68)
    part('FuelShop',service_store,-3.314,24.397,1998,2026,'V26 V28 V33 M22 D61',(1998,2010,2014),yaw=150)
    part('FuelStore',partial(service_store,late=True),-1.536,20.79,2026,None,'V33 V34 D61 M22',(2026,),yaw=150)
    part('WashBay',wash,13.895,15.072,1998,None,'V26 V28 V33 V34 D61',(1998,2010,2014,2026),6.037,151)
