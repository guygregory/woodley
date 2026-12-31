"""Road furniture at Showcase Roundabout and on the approach to The George.

M22 supplies locations on centrelines. Side, shape, height, finishes and
colours are for legibility at classroom scale. There is no live light phase.
"""
from masonry import *

JET='29312f'
GALV='8d9288'


def traffic(b):
    b.post(0,0,-.55,.077,4.11,JET,10,.059)
    signal_head(b,True)


def signal_head(b,box=False):
    with b.at(0,0,-pi/2):
        b.box(0,.011,2.021,.611,.113,1.447,'dadbcd')
        b.box(0,-.024,2.078,.52,.147,1.334,'222524')
        b.box(0,.116,2.237,.337,.21,1.017,JET)
        for i,c in enumerate(['326c5a','b68a35','a6422d']):
            z=2.396+i*.352
            p=[(.122*cos(t*pi/6),-.124,z+.122*sin(t*pi/6)) for t in range(12)]
            b.face(p,c)
            for a,d in zip(p[:6],p[1:7]):
                b.face([a,(a[0],-.337,a[2]),(d[0],-.337,d[2]),d],'191e1c')
        if not box:return
        b.box(0,-.061,1.017,.168,.061,.334,'e0b33c')
        b.front(0,-.102,1.086,.112,.228,'31312e')


def guardrail(b):
    for x in [-.994,.994]:b.box(x,0,-.321,.062,.081,1.43,GALV)
    for i in range(10):b.box((i-4.5)*.187,0,.214,.035,.034,.802,'646d68')
    for z in [.169,1.014]:b.box(0,0,z,1.99,.077,.066,'757f78')


def bus_marker(b):
    b.post(0,0,-.39,.061,3.89,'474c47')
    b.box(0,0,1.014,.336,.111,.934,'433e3a')
    for s in [-1,1]:
        with b.at(0,0,s*pi/2):
            b.front(0,-.068,2.685,.632,.752,'e4bf57')
            b.front(0,-.077,2.842,.626,.469,'fff5da')
            b.front(0,-.086,2.987,.416,.233,JET)
            b.front(0,-.092,3.069,.319,.119,SILL)
    b.box(0,0,2.685,.093,.633,.754,'ba934a')
    b.front(0,-.071,1.037,.28,.803,WHITE)


def rail_span(b):
    """Lower Earley Way. D61 profile, M22 span limits and J15 rails.
    End bearings, central support and wing wall profile are inferred.
    Datum 38.25 m. Both tracks remain continuous in rail.js.
    """
    def at(u,v,dz=0):
        return (u,v,7.11-.003997*u+dz)
    def strip(a,c,y,l,h,w,col):
        b.beam(at(a,y,l+.5*h),at(c,y,l+.5*h),w,col,h)
    concrete='9d9a8e'
    for y in [-2.439,2.183]:
        # The narrow dark strip makes the join between decks visible.
        strip(-32.946,33.22,y,-.856,.454,4.59,'77766b')
        for j in range(7):
            strip(-32.66,33.06,y+(j-3)*.609,-1.029,.181,.493,'545957')
    for s in [-1,1]:
        y=s*4.53-.122
        strip(-33.24,33.37,y,-1.018,.278,.486,'7c827c')
        strip(-33.21,33.38,y,-.772,.584,.404,concrete)
        strip(-33.21,33.38,y,-.196,.134,.446,'b2afa0')
        strip(-33.21,33.38,y,-.056,.023,.347,'50524d')
        strip(-33.21,33.38,y,.019,.183,.295,'7c7f77')
        for i in range(-16,17):
            u=i*2.038
            b.box(u,y,at(u,y,.198)[2],.073,.097,1.089,'575e58')
            b.box(u,y,at(u,y,.182)[2],.238,.188,.061,'63665d')
            # Drainage outlets and breaks in the fascia.
            if i%4==2:
                b.box(u,y+s*.219,at(u,y,-.972)[2],.05,.061,.694,'686b62')
                b.post(u,y+s*.15,at(u,y,-1.198)[2],.054,.263,'505957',7)
        for z in [.533,.852,1.242]:strip(-33.22,33.42,y,z,.066,.058,'4c554e')
        # A concrete bank seat at either end. Wings flare towards the toe.
        x=s*22.643
        b.box(x,0,-1.9,2.756,10.527,at(x,0,.63)[2],'867f74',top=concrete)
        b.box(x,0,at(x,0,-1.391)[2],3.09,10.691,.218,'aaa194')
        for v in [-3.71,-.97,.905,3.49]:
            b.box(x-.778*s,v,at(x,0,-1.213)[2],.827,.669,.246,'535956')
        for t in [-1,1]:
            esc=[(s*u,t*v) for u,v in [(21.25,4.86),(21.97,4.86),(27.94,11.78),(27.19,12.19)]]
            if s*t<0:esc.reverse()
            b.shell(esc,-1.29,5.717,'938c7f',top='b2afa3')
            top,foot=at(s*21.379,t*4.88,-.812),(s*27.53,t*11.96,4.314)
            b.beam(top,foot,.646,concrete,.375)
            for w in (-.321,.321):
                p,q=(top[0]+w,*top[1:]),(foot[0]+w,*foot[1:])
                b.face([p,q,(q[0],q[1],4.041),(p[0],p[1],4.041)][::-1 if w*t<0 else 1],concrete)
        # Light spill between the girders.
        for v in (-3.06,2.99):
            strip(s*11.028,s*11.986,v,-1.062,.057,.236,'dedbc5')
    # Median in M22. Do not extend into the two carriageways.
    b.box(1.17,0,-1.621,1.174,9.516,7.188,'938e83')
    b.box(1.17,0,5.497,1.426,9.687,.257,'807f74')
    b.box(1.17,0,5.741,2.113,9.629,.212,'a49f94')
    b.box(1.17,0,-.967,1.578,9.782,2.418,'807c70')
    for v in [-3.53,-1.05,1.22,3.418]:
        b.box(1.17,v,5.965,.992,.811,.158,'454c48')
    for x in [.573,1.769]:
        for v in [-3.33,-1.19,.843,2.978]:
            b.box(x,v,1.421,.041,.056,4.005,'898377')



def lamps(b,twin=False):
    # J15 over the approach to Wharfedale Road, J18/J19 on Reading Road.
    z=10.037 if twin else 9.071
    metal='8c938e'
    b.post(0,0,-.843,.122,z+.937,metal,9,.061)
    b.post(0,0,-.348,.145,1.55,'89918b',9)
    b.post(0,0,1.186,.154,.039,'727e77',9)
    b.box(.097,0,.19,.126,.138,.563,'69756f')
    for s in ([-1,1] if twin else [-1]):
        b.beam((0,0,z-.062),(0,s*1.725,z+.341),.079,metal)
        b.box(0,s*1.802,z+.232,.293,.753,.178,'969e99')
        b.box(0,s*1.873,z+.194,.307,.736,.102,'ded8c0',base=True)
        b.box(0,s*1.77,z+.39,.228,.576,.072,'b5bab4')
        b.box(0,s*2.188,z+.267,.201,.084,.08,'a6b1a9')


def arm(b):
    # J16 above the stop line, viewed looking down the flooded road.
    b.post(0,0,-.815,.138,6.881,GALV,10,.093)
    b.post(0,0,-.535,.179,1.662,'7d857f',10)
    b.beam((0,.057,6.004),(0,-5.588,6.004),.136,'808882')
    b.beam((0,.011,5.39),(0,-.711,6.021),.129,'808882')
    for v in [-1.311,-2.665,-3.774]:
        b.post(0,v,5.82,.022,.177,'545d59',6)
    b.beam((0,-.539,5.796),(0,-5.254,5.796),.038,GALV)
    with b.at(0,-5.248,0,3.542):
        signal_head(b)


def whitearrow(b):
    # Local negative y faces the reader.
    b.post(0,0,-.356,.046,2.513,GALV,9)
    b.box(0,0,1.612,.159,.053,.679,'797e77')
    with b.at(0,-.104):
        def face(r,y,col):
            b.face([(r*cos(i*pi/14),y,1.953+r*sin(i*pi/14)) for i in range(28)],col)
        face(.423,0,'d7dcd3')
        face(.391,-.008,'215275')
        b.beam((.172,-.026,2.151),(-.17,-.026,1.787),.113,'f7f2df',.035)
        b.front(-.167,-.048,1.715,.082,.282,'f7f2df')
        b.front(-.083,-.048,1.715,.252,.081,'f7f2df')
    b.face([(.41*cos(i*pi/14),-.088,1.953+.41*sin(i*pi/14)) for i in reversed(range(28))],'646a63')


def refuge(b):
    b.post(0,0,-.327,.247,.398,'525a57',9)
    b.box(0,0,.016,.439,.244,.827,'dfb443')
    for a in (0,pi):
        with b.at(0,0,a):
            b.front(0,-.13,.065,.367,.733,'efeed9')
            b.front(0,-.136,.161,.299,.234,'e6bf4f')
            b.face([(.146*cos(i*pi/9),-.147,.589+.146*sin(i*pi/9)) for i in range(18)],'1a5275')
            b.beam((.078,-.163,.646),(-.059,-.163,.51),.039,'f5f1e4',.019)
            b.front(-.062,-.178,.505,.023,.089,'f5f1e4')
            b.front(-.025,-.178,.5,.093,.028,'f5f1e4')


def warning(b):
    # J19. The two units, arrow and auxiliary plate are legible in
    # the July photograph. Keep them clear of the supporting lamp shaft.
    from inn import lettering
    for i,z in enumerate([2.521,3.479]):
        b.box(0,-.092,z+.193,.202,.296,.287,'606962')
        b.face([(-.518,-.266,z),(.518,-.266,z),(0,-.266,z+.902)],'af3430')
        b.face([(-.371,-.277,z+.091),(.371,-.277,z+.091),(0,-.277,z+.714)],'efeddf')
        b.face([(.518,-.245,z),(-.518,-.245,z),(0,-.245,z+.901)],'7c8581')
        b.face([(-.083,-.294,z+.502),(.083,-.294,z+.502),(0,-.294,z+.419)],JET)
        lettering(b,'3.8m' if i else "12'3\"",0,-.313,z+.254,.461,.143,'202726')
    b.box(0,-.139,1.936,.831,.169,.538,'565c56')
    b.front(0,-.238,1.952,.78,.505,'ede9dd')
    lettering(b,'120 yds',0,-.263,2.306,.646,.14,JET)
    b.beam((-.207,-.269,2.085),(.223,-.269,2.085),.047,JET)
    for s in (-1,1):b.beam((.223,-.272,2.085),(.09,-.272,2.085+s*.099),.039,JET)


def direction(b):
    # White and blue finger board and lower stack on J15. No claim to
    # a lane-by-lane transcription from the oblique view.
    for x in [-.604,.594]:b.post(x,0,-.661,.069,4.01,GALV,8)
    exterior=[(-1.95,2.651),(-1.243,1.985),(.985,1.985),(.985,3.364),(-1.243,3.364)]
    b.face([(x,-.086,z)for x,z in exterior],'eeeedd')
    b.face([(x,-.055,z)for x,z in reversed(exterior)],'737c72')
    for s in [-1,1]:b.beam((-1.816,-.11,2.663),(-1.21,-.11,2.653+s*.573),.099,'30363b')
    b.front(-.073,-.093,2.561,1.906,.721,'26568a')
    for k in range(3):
        b.front(-.36+k*.031,-.108,2.692+k*.19,.982+k*.148,.045,'efeadc')
    for k in range(2):
        b.front(-.123,-.108,2.148+k*.203,.873+k*.327,.049,'3f4545')
    b.box(-.062,-.021,1.443,2.014,.09,.487,'455661')
    b.front(-.038,-.082,1.471,1.929,.409,'2c6087')
    b.front(-.289,-.094,1.648,.975,.043,'edeadf')
