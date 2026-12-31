"""Station approach across Wharfedale Road and the car park.

Deck grid 30G is the datum, in metres. Geometry from Bourne plans
6420 BPL-005 revision P08 and BPL-004 P09, checked against the EA
surface. The lower parking rows and occupations are illustrative.
"""
from masonry import *
from inn import lettering
from detail import rain
slab='787879'
white='efeee2'
steel='838787'
post='656b6b'
charcoal='444a4c'
clad='b6b5ad'
safety='d9b048'
ink='304a5b'

def stripe(b,x,y,z,w,d):
    b.flat(x,y,z+.014,w,d,'e9e6d7')

def baulks(b,x,y,l,z,a=0):
    with b.at(x,y,a,z):
        for j in range(3):
            b.box(0,0,.116+.273*j,l,.046,.071,'9ba2a1')
        n=math.ceil(l/2.51)
        for j in range(n+1):
            b.box((j/n-.5)*l,0,0,.079,.086,1.122,steel)
        b.box(0,0,1.079,l,.067,.064,steel)

def stair(b,lift):
    # Two parallel flights, a quarter landing and an enclosure.
    d=2.926 if lift else 2.365
    width=3.434 if lift else 3.24
    b.box(0,0,-.492,width,2*d,.518,slab)
    b.box(0,-d+.075,-.16,width,.15,5.84,'a6acaa',TIMBER)
    for side in (-1,1):
        b.box(side*(width/2-.075),-.48,-.122,.15,2*d-.962,5.812,'c7c8c1',TIMBER)
        b.box(side*(width/2-.075),d-.48,-.08,.145,.89,.99,steel)
        b.box(side*(width/2-.075),d-.088,-.17,.177,.177,5.844,steel)
        b.box(side*(width/2-.075),d-.517,5.049,.15,1.01,.628,clad)
    if lift:
        b.box(3.475,-.378,-.24,3.387,4.116,7.366,'d3d1c8')
        b.box(3.475,-.378,7.126,3.477,4.222,.177,steel)
        for z in (0,3.11):
            b.box(3.475,1.661,z,1.597,.101,2.243,steel)
            b.box(3.475,1.729,z,.034,.033,2.223,post)
            b.box(2.431,1.723,z+1.182,.182,.048,.242,charcoal)
            b.box(3.475,1.719,z+2.382,1.521,.083,.31,ink)
            with b.at(3.475,1.774,pi,z):lettering(b,'Lift',0,0,2.534,.634,.21,white)
        b.box(3.475,2.338,2.909,3.618,1.482,.201,clad,base=True)
        baulks(b,3.444,-2.5,3.434,3.11)
    for j in range(2):
        with b.at(.716 if j else -.716,0,j*pi-pi/2,j*1.555):
            for k in range(10):
                b.box(-1.223+.271*k,0,.1555*k-.053,.272,1.314,.2085,clad)
                b.box(-1.356+.271*k,0,.1555*k+.156,.047,1.316,.006,white)
            for side in (-1,1):
                b.beam((-1.36,side*.62,-.136),(1.355,side*.62,1.419),.082,post,.228)
                for v in (-1.22,0,1.22):
                    b.box(v,side*.62,(v+1.36)*.573,.051,.052,1.1,post)
                b.beam((-1.36,side*.62,1.083),(1.355,side*.62,2.638),.064,post)
    b.box(0,-(1.356+d)*.5,1.366,2.962,d-1.355,.189,clad,base=True)
    b.box(.71,(1.356+d)*.5,2.93,1.471,d-1.355,.18,clad,base=True)
    b.box(0,0,5.531,width+.172,2*d+.21,.174,clad,base=True)
    for j in range(9):b.box(-1.561+j*.391,0,5.705,.043,2*d+.21,.053,steel)

def carpark(b):
    # Floor about +42.28 m OD. Keep openings for ramps and steps.
    top=3.11
    for l,r,u,v in [
        (0,2.745,5.23,16.26),(2.745,3.155,5.23,16.26),(3.155,20.27,0,16.26),(20.27,27.5,5,16.26),
        (27.5,62.63,5,27.26),(62.63,92.63,0,27.26),
        (92.63,137.9,0,32.26),(137.9,145.26,7.08,27.26)]:
        b.box((l+r)/2,(u+v)/2,top-.289,r-l,v-u,.289,'a7a49d',top=slab,base=True)
        for y in (u+.071,v-.071):
            b.box((l+r)/2,y,top-.44,r-l,.278,.285,steel)
    # Long spans with shallow cross beams and columns. Horizontal ties
    # are on the island sides, not across a driving lane.
    X=[.187,5.272,10.27,15.27,20.27,27.5]+[32.63+j*5 for j in range(14)]+[102.43,107.63,112.63,117.63,122.63,127.63,132.63,137.9,145.156]
    for x in X:
        low=5.28 if x<2.7 or 20.2<x<62.31 else 7.19 if x>138 else .213
        high=16.11 if x<27.34 else 32.02 if 92.62<x<138 else 27.07
        b.box(x,(low+high)/2,top-.632,.242,high-low,.349,steel,base=True)
        for y in [low]+([16.26] if high>17 else [])+[high]:
            b.box(x,y,-.245,.218,.229,top-.077,'919493')
            b.box(x,y,-.347,.42,.42,.663,clad)
            for dx in (-.117,.117):b.box(x+dx,y,.337,.066,.286,top-.554,steel)
    for x,y in [(62.63,27.26),(32.63,0)]:
        # T1 ramp sections, about 30 m at 1:10. At the low end
        # keep the slab below the pavement. Vertical open side rails.
        length=30
        b.beam((x,y+2.505,-.142),(x+length,y+2.505,top-.139),5.036,slab,.278)
        for t in (.119,4.881):
            for z,d in [(.074,.184),(.378,.11),(.726,.096),(1.074,.075)]:
                b.beam((x,y+t,z),(x+length,y+t,top+z),.145,clad,d)
            for j in range(13):b.box(x+j*2.5,y+t,j*top/12,.076,.097,1.091,steel)
    for t in [(17.13,16.26,20.51),(45.08,27.18,34.73),(115.137,32.221,45.04),
              (11.862,.099,16.732),(100.14,.093,75.401),(27.57,21.634,10.94,pi/2),
              (145.181,17.17,20.15,pi/2),(137.77,29.81,4.711,pi/2),(0,8.801,6.774,pi/2)]:
        baulks(b,*t[:3],top,*t[3:])
    # Screened edge on the south. V67 records the removal of full
    # cladding on the other side of the deck.
    for x0,x1,y in [(3.382,20.23,0),(62.65,137.88,0),(20.37,56.14,4.959)]:
        b.box((x0+x1)/2,y-.087,top-.563,x1-x0,.099,1.56,clad)
        for j in range(13):
            b.box((x0+x1)/2,y-.158,top-.528+j*.121,x1-x0,.036,.047,'909490')
    # Divider and white parking markings. Discrete, separate end return.
    for x0,n,y,dy in [(32.63,40,16.26,10),(70.13,27,2.53,5),
                       (3.66,6,2.53,5),(7.73,5,13.72,5),(105.13,13,29.728,5)]:
        for i in range(n+1):stripe(b,x0+2.5*i,y,top,.083,dy)
        for yy in (y-dy/2,y+dy/2):stripe(b,x0+1.25*n,yy,top,2.5*n,.077)
    stripe(b,82.63,16.26,top,100.06,.096)
    for i in range(9):stripe(b,142.64,7.128+2.498*i,top,4.867,.08)
    for x,y,turn in [(26.82,8.35,0),(37.66,8.216,pi),(57.66,8.176,pi),(94,8.21,pi),
                     (118,8.17,pi),(49.61,24.303,0),(76.144,24.29,0),(117,24.3,0),(135.84,17.6,-pi/2)]:
        with b.at(x,y,turn,top+.021):
            b.flat(-.286,0,0,2.117,.214,white)
            b.face([(.757,-.49,0),(2.242,0,0),(.757,.49,0)],white)
    for x,y in [(17.812,16.1),(28.1,26.889),(48.55,26.92),(82.36,26.756),(102.1,31.81),
                (135.71,31.907),(93.1,.276),(126.79,.284),(14,.317)]:
        b.post(x,y,top,.062,4.816,steel,8,.045)
        b.box(x,y,top+4.787,.307,.687,.107,post,base=True)
        b.box(x,y,top+4.738,.271,.624,.048,white,base=True)
    with b.at(139.686,3.725):stair(b,True)
    with b.at(1.512,2.867):stair(b,False)
    b.box(3.852,14.132,top,5.89,3.841,2.403,'b9b8ac',TIMBER)
    b.box(3.852,14.132,top+2.403,6.038,3.976,.131,steel)

def construction(b):
    # V68/V69 show the car park closed and a scraped site with plant
    # at the station end by November 2021. No as-built deck yet.
    for j in range(42):
        x=1.72+j*3.45
        b.box(x,-1.132,.026,3.43,.077,2.018,steel,TIMBER)
        b.box(x-1.725,-1.13,0,.083,.121,2.174,post)
        b.box(x-1.725,-1.13,-.156,.312,.753,.236,charcoal)
    for x,y in [(54,16),(34,18),(117,11),(106,21),(75,5)]:
        for i in range(5):
            b.post(x+b.rand.uniform(-2,2),y+b.rand.uniform(-.72,.72),-.769,2.712,b.rand.uniform(1.61,2.679),'a5835d',8,.613)
    for u in range(6):
        b.box(132,22+u*.69,-.147,7.52,.51,.751,'95765a')
        b.box(132,22+u*.69,.608,7.52,.51,.47,'9a7754')
    for i in range(3):
        b.box(137.62-i*7.4,2.9,-.17,6.62,2.626,2.717,'c1c3bc',TIMBER)
        b.box(137.62-i*7.4,2.9,2.482,6.654,2.774,.211,steel)
        b.window(136.38-i*7.4,1.561,.776,1.784,1.26,steel,2,1)
        b.door(139.381-i*7.4,1.561,.076,.975,2.159,ink)


# V73–76. Chainage is measured along a fair curve through the mapped
# points. Offset each side along its own normal to keep the rail parallel.
ivory='edece6'
oat='bfaa8c'
top=8.08

def fair(knots,n):
    pts=[]
    for j in range(n+1):
        d=(len(knots)-1)*j/n
        i=min(len(knots)-2,int(d))
        t=d-i
        a,b,c,e=knots[max(i-1,0)],knots[i],knots[i+1],knots[min(i+2,len(knots)-1)]
        def cubic(w,x,y,z):
            return x+.5*t*(y-w+t*(2*w-5*x+4*y-z+t*(3*x-3*y+z-w)))
        pts.append([cubic(*v) for v in zip(a,b,c,e)])
    def section(j):
        x,y,r=pts[j]
        u,v,_=pts[max(0,j-1)]
        s,t,_=pts[min(n,j+1)]
        a=atan2(t-v,s-u)
        return lambda q=0,z=0:(x-r*q*sin(a),y+r*q*cos(a),z)
    return [section(j) for j in range(n+1)]

def bridge(b):
    curve=fair([(-1.44,-.66,3.71),(4.35,1.53,3.45),(10.21,3.45,3.15),
        (15.86,5,2.994),(21.7,5.9,3.21),(28.59,5.72,3.735),
        (34,5.34,3.733),(40.86,5.79,3.11),(46.37,6.72,2.981),
        (52.37,8.57,3.14),(58.93,11.08,3.31),(65.26,13.756,3.533)],44)
    for i,(p,q) in enumerate(zip(curve,curve[1:])):
        b.face([p(-1,top),q(-1,top),q(1,top),p(1,top)],oat)
        b.face([q(-1,top-.371),p(-1,top-.371),p(1,top-.371),q(1,top-.371)],'c9c4b8')
        for s in [-1,1]:
            b.face([p(-s,top-.371),q(-s,top-.371),q(-s,top),p(-s,top)][::s],ivory)
            if s>0 and (i<3 or 40<=i<=42):continue
            for z,w in [(0,.175),(.138,.062),(.264,.047),(.391,.043),(.518,.043),(.645,.043),
                        (.772,.043),(.899,.043),(1.026,.043),(1.165,.105)]:
                b.beam(p(s*.962,top+z),q(s*.962,top+z),w,ivory)
            if i not in (0,1,2,41,42):
                b.beam(p(s*.962,top),p(s*.962,top+1.16),.094,ivory)
            if i in (0,3,6,10,14,17,21,25,29,32,35,39,43):
                b.beam(p(-.991,top-.348),p(.991,top-.348),.115,white,.234)
        for u in range(-2,3):
            # The five curved ribs are visible against the hotel in V74.
            r=u*.371
            for z,w,d in [(-.81,.192,1.017),(-1.332,.323,.113)]:
                b.beam(p(r,top+z),q(r,top+z),w,ivory,d)
        if i%4==2:
            b.beam(p(-.933,top-.551),p(-.915,top-.267),.122,steel)
            b.beam(p(.933,top-.551),p(.915,top-.267),.122,steel)
            b.beam(p(-.928,top-.548),p(.928,top-.548),.16,steel,.172)
        if i%7==5:b.post(*p(.315,top+.004),.124,.012,'92867a',12)
    with b.at(31.38,5.644,radians(-35.4)):
        b.box(0,0,-1.16,5.082,1.047,7.589,'dddcd4')
        b.box(0,0,6.403,6.528,1.413,.277,ivory)
        for x in [-2.173,0,2.173]:b.box(x,0,-.643,.597,1.144,7.02,'cecdc6')
    def core(x,y,a,base):
        with b.at(x,y,a,0):
            b.box(0,0,base-.354,3.474,3.473,top-base+4.075,ivory)
            b.box(0,0,top+3.718,3.533,3.533,.166,white)
            for z in [base,top]:
                b.box(0,-1.758,z,1.438,.082,2.439,'b8b9b2')
                b.box(0,-1.808,z,.026,.023,2.382,steel)
                b.box(-.884,-1.763,z+1.01,.155,.079,.327,steel)
                b.box(.342,-1.764,z+2.578,.498,.07,.133,ink)
            for dx in (-.75,.75):
                b.box(dx,-1.836,top+3.329,.253,.497,.214,ivory)
            for t in range(1,4):
                with b.at(0,0,t*pi/2):
                    for h in range(3):b.box(0,-1.741,top+3.114+.082*h,.85,.041,.049,clad)
    core(-.621,4.153,.467,.35)
    core(61.543,16.232,.392,3.18)
    # A wider top landing reaches the door of each lift.
    for x,y,a in [(-.67,1.731,.424),(61.397,13.684,.39)]:
        with b.at(x,y,a):
            b.box(0,0,top-.446,5.252,3.266,.44,white,top=oat,base=True)
    # The V76 staircase winds towards the bus stop, with a flat
    # landing between each successive flight. The other end meets a
    # higher forecourt. Interpolate the tread count, not a sloped path.
    def steps(knots,n,drop,landing_at,tread):
        f=fair(knots,n)
        rise=drop/(n-len(landing_at))
        z=top
        for j,(p,q) in enumerate(zip(f,f[1:])):
            d=rise if j not in landing_at else 0
            u=z-d
            if d:b.face([p(1,u),p(-1,u),p(-1,z),p(1,z)],clad)
            b.face([p(-1,u),q(-1,u),q(1,u),p(1,u)],tread)
            b.face([q(-1,u-.484),p(-1,z-.484),p(1,z-.484),q(1,u-.484)],white)
            if d:b.beam(p(-.95,u+.004),p(.95,u+.004),.052,white,.022)
            for s in (-1,1):
                b.face([p(-s,z-.487),q(-s,u-.487),q(-s,u),p(-s,u)][::s],ivory)
                b.beam(p(s,z-.024),q(s,u-.024),.184,ivory,.59)
                for h,w in [(.401,.049),(.576,.046),(.751,.046),(.932,.046),(1.101,.099)]:
                    b.beam(p(s,z+h),q(s,u+h),w,ivory)
                if j%4==0:b.beam(p(s,z+.075),p(s,z+1.131),.087,ivory)
            if j in landing_at and j%15==0 and j>5 and u>1.5:
                b.post(*p(0,-.961),.317,u+.688,clad,14)
            z=u
    gaps=[*range(12,17),*range(29,34),*range(46,51)]
    steps([(-1.277,-.659,1.934),(-4.428,-2.413,1.644),(-7.38,-5.014,1.62),
           (-9.007,-8.249,1.59),(-9.518,-11.17,1.58),(-9.11,-14.991,1.575),
           (-8.329,-18.419,1.641)],63,7.865,gaps,'d8d3c3')
    steps([(64.571,13.478,2.503),(67.303,14.835,2.48),(70.614,16.764,2.496),
           (73.461,18.596,2.506),(76.133,20.839,2.538)],42,4.851,[*range(10,16),*range(26,32)],'d5c3aa')


def shelter(b):
    # V81 shows the footprint and which side of the stop faces the
    # loop. Open front. Slim mullions and a seat are representative.
    b.box(0,0,-.387,8.479,2.291,.411,'bfbbb0')
    for j in range(6):
        x=(j-2.5)*1.55
        b.box(x,.77,0,.087,.091,2.449,post)
        if j>0:
            b.box(x-.775,.774,.237,1.466,.039,2.133,'7d9193',GLASS)
            b.box(x-.775,.746,1.332,1.457,.052,.053,'e3dcc8')
    for x in (-3.877,3.877):
        b.box(x,-.522,0,.089,.087,2.362,post)
        b.box(x,.118,.215,.053,1.222,2.062,'79939b',GLASS)
    b.box(0,0,2.373,8.07,2.09,.149,'676c6b',base=True)
    for j in range(8):b.box((j-3.5)*1.033,-.066,2.492,.061,2.09,.076,steel)
    for x in (-2.7,-.6):
        b.box(x,.231,.473,1.993,.35,.117,'8b6450')
        for dx in (-.745,.746):
            b.box(x+dx,.231,0,.073,.343,.51,post)
        for k in range(3):b.box(x,.431,.628+k*.101,1.993,.062,.096,'8b6450')
    b.box(0,-1.055,2.216,8.136,.126,.329,ink)
    lettering(b,'Winnersh Triangle',0,-1.129,2.384,3.861,.224,ivory)
    for x in (1.438,2.744):
        b.box(x,.73,.893,1.33,.11,1.204,steel)
        b.front(x,.653,.949,1.236,1.101,'ece7d8')
        b.front(x,.641,1.882,1.219,.131,ink)
        for j in range(8):b.front(x,.641,1.088+j*.077,1.092,.022,clad)
    for j in range(7):
        x=4.983+j*1.076
        for y in (-.512,.515):
            b.post(x,y,-.194,.038,1.037,steel,8)
        b.box(x,0,.824,.079,1.092,.073,steel)


def lineside(b):
    """Low brick range beside the booking office. No use inferred.

    M22 way 56452219 and D61 put a roof step at the west end.
    In the full frame of V68 the top sits back from the coping, above a
    long brown wall with a projecting head over each door. Only the
    platform-side silhouette is recoverable. The other walls, individual
    fittings, rail pattern and early appearance are approximate.
    """
    brick,cap='96634b','98938a'
    b.box(0,0,-1.22,16.02,5.79,4.768,brick,BRICK)
    b.box(0,0,-.61,16.151,5.893,1.042,'714937',BRICK)
    b.box(0,0,3.533,16.274,5.951,.146,cap,top='5e605d')
    b.box(-5.477,-.132,3.65,4.542,4.841,2.269,'52443f',TIMBER)
    b.box(-5.477,-.132,5.904,4.799,5.081,.169,'928d7c',top='716e66')
    for u in (-7.635,-5.392,-3.343):
        b.box(u,2.319,3.69,.081,.084,2.211,'605a56')
    for x in (-8.053,-2.829,2.24,7.771):
        b.post(x,3.057,-.257,.063,3.918,'3b3837',8)
        for z in (.45,2.984):b.box(x,3.008,z,.133,.209,.055,'46413b')
    for x in (-6.395,-1.841,4.031,6.381):
        b.box(x,2.95,.126,1.631,.129,2.48,'363936')
        b.box(x,3.037,.201,1.429,.091,2.252,'4a5556')
        b.box(x,3.066,2.556,1.891,.368,.163,'ab9d85')
    # The light-coloured palisade is continuous in the 2021 photograph.
    # The 1987 layer estimates the occupation of the footprint only.
    for x in (-9.73,10.01):
        for j in range(66):
            b.box(x,-3.152+j*.139,-.214,.051,.044,2.443,steel)
        for h in (.6,1.736):b.box(x,1.331,h,.061,9.1,.104,clad)
    for j in range(9):
        x=-9.73+j*2.468
        b.box(x,5.884,-.42,.118,.105,2.735,steel)
        if j<8:
            for z in (.6,1.736):b.box(x+1.234,5.884,z,2.472,.106,.086,'919594')
            for k in range(19):
                b.box(x+.07+k*.13,5.952,-.174,.046,.045,2.45,'b0b2b0')
    for u in (-2.442,2.444):
        b.box(u,6.041,.933,.262,.044,.389,'c9c2a7')
    b.box(0,4.29,-.326,19.67,3.039,.353,'827f72')


def turning(b):
    """A low kerb round the island, plus the line of pavement bollards.
    J46/ V81 plan with the C04 kerb drawing at V71. The straight portion
    has a different gradient from the turning head. Match parkingGrade.
    """
    from pathlib import Path
    import json
    plan=json.loads((Path(__file__).resolve().parents[2]/'map/data/turning.json').read_text())
    e,n=plan['anchor']
    def level(y):return max(0,y-10.14)*.0129
    def coords(k):
        pts=plan[k]
        return [(x-e,y-n) for x,y in zip(pts[::2],pts[1::2])]
    isle=coords('isle')
    b.shell(isle[-1:0:-1],-.237,.333,'9e998f',top='bab2a2')
    for key in ('isle','loop'):
        pts=coords(key)
        for i,(u,v) in enumerate(zip(pts,pts[1:])):
            if key=='loop' and (i==0 or i in (2,18) or u[1]>33 or v[1]>33):continue
            h=.069 if key=='isle' else .018
            b.beam((*u,h+level(u[1])),(*v,h+level(v[1])),.205,'cdc4b2',.144)
    for x,y in plan['bollards']:
        x-=e;y-=n;h=level(y)
        b.post(x,y,h-.389,.089,1.266,'48474a',9,.078)
        b.post(x,y,h+.866,.085,.111,'58585a',9,.045)
        b.post(x,y,h+.651,.092,.093,'e9e3cd',9)
    # V70 at the mouth of the entrance, beyond the table. A brick red
    # base, a slim metal pole and the reverse of an exit sign.
    for i in range(2):
        x=-39.73+.71*i
        y=13.119-.343*i
        b.post(x,y,-.5,.068,2.51,'6e706f',8)
        b.post(x,y,-.281,.12,.77,'ac5b49',8)
