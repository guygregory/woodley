"""Winnersh Garden Centre and its approach. Local axes for the different buildings,
separate stages for the two houses, shops, lightweight ranges and equipment.

The survey labelled November 2011 occurs in both the 2012 and 2025 files.
Its date is important. Do not read the whole site as surveyed again in 2025.
"""
from masonry import *
from detail import rain, panel_door, planter, porch_light
from inn import lettering

OAK='7b5537'
SHEET='c4c3a4'
GREEN='254d42'
LIGHT='eae6d6'
PANEL='46484a'
COAL='373e44'
ROOF='564139'
SAND='b2966d'
METAL='aaa99f'
BLUE='657c80'

def dormer(b,x,y,z,w,h,r,tiles=ROOF,frame=LIGHT):
    # Local -Y faces the street. The cheek and cap return into the slope.
    with b.at(x,y,z=z):
        b.box(0,1.05,0,w,2.09,h,frame)
        b.window(0,0,.045,w-.134,h-.08,frame,3 if w>1.6 else 2,1,True,'495461')
        b.box(0,-.077,.016,w+.075,.195,.067,SILL)
        b.hip(0,1,h,w+.08,2.69,r,tiles,.73,frame,frame,over=.058)

def old_office(b):
    # Ground and roof plans, existing elevations. 2007: four broad
    # east dormers and a lower, set-back single-storey north return.
    with b.at(-3.953,1.076):
        b.box(0,0,-.91,15.61,10.31,4.54,'ece7d7',BRICK)
        b.hip(0,0,3.611,15.77,10.44,5.22,ROOF,.667,CREAM)
        for x in (-7.69,7.69):
            b.box(x,.05,2.96,.55,.98,4.78,'e5dfce',BRICK)
            b.stack(x,.04,7.14,.57,.996,.76,RED)
        for j in (0,1):
            with b.at(0,0,pi*j):
                rain(b,0,-5.39,3.61,15.915,(-7.45,7.37),'e8e4dd')
                for x in (-5.745,-1.932,1.922,5.714):
                    dormer(b,x,-4.533,4.215,2.481 if not j else 1.934,1.316,1.29)
                if not j:
                    # Sloping rectangular roof light visible between
                    # the ridge and the two middle dormers in July 2007.
                    for x in (-1.52,-.52,.48,1.48):
                        b.face([(x-.46,-2.08,6.92),(x+.46,-2.08,6.92),
                                (x+.46,-.49,8.456),(x-.46,-.49,8.456)],'484747',GLASS)
                        for s in (-.485,.485):b.beam((x+s,-2.1,6.941),(x+s,-.48,8.475),.048,METAL)
                for x in (-5.745,-1.932,1.922,5.714):
                    if x==-1.932 and not j:
                        b.door(x,-5.171,.342,1.618,2.476,COAL)
                        for k in range(3):b.box(x,-6.179+k*.263,-.17,2.329,.91,.31+.127*k,STONE)
                        for s in (-1,1):
                            b.box(x+s,-5.974,.34,.166,.175,2.67,OAK)
                            porch_light(b,x+s*1.322,-5.22,2.33)
                        b.hip(x,-5.667,3,2.61,1.16,.615,ROOF,.68,CREAM,over=.104)
                    else:b.window(x,-5.171,1.277,2.07,1.233,LIGHT,3,1)
                b.box(0,-5.192,-.22,15.66,.122,.72,'a49e91')
                for x in (-6.39,-4.92,.28,1.88,3.49,5.78):
                    b.front(x,-5.26,.28,.69,.188,'54493f')
        with b.at(0,0,-pi/2):
            b.window(.91,-7.81,1.273,1.464,1.26,LIGHT,2,1)
            b.window(2.478,-7.81,1.273,.964,1.26,LIGHT,1,1)
    with b.at(7.31,1.095):
        b.box(0,0,-.91,7.646,9.01,4.38,'e9e3d3',BRICK)
        b.hip(-1.21,0,3.46,10.24,9.02,2.81,ROOF,.68)
        for a in (0,pi):
            with b.at(0,0,a):
                for x in [-1.84,1]:
                    b.window(x,-4.52,1.32,1.86,1.14,LIGHT,2,1)
                rain(b,0,-4.71,3.46,7.74,(3.339,),'e4dfd7')
                b.box(0,-4.553,-.23,7.67,.102,.716,'a9a399')
    # The existing north canopy has its own outline on the 2012 plan.
    for v in (-2.05,3.744):
        for u in (11.34,15.35,19.36,22.79):b.post(u,v,-.307,.076,4.353,COAL)
        b.box(17.01,v,3.976,11.99,.18,.16,METAL)
    b.hip(16.93,.855,4.124,12.04,5.954,.352,'aaa9a0',0,LIGHT,over=.111,tex=PLAIN)

def baskets(b):
    for x in (-11.19,-7.913,-4.022,-.027,3.38,4.722,6.966,9.88):
        v=-4.48 if x<4 else -3.857
        b.beam((x,v+.48,2.941),(x,v,2.96),.054,IRON)
        for d in (-.214,.214):b.beam((x,v,2.89),(x+d,v,2.22),.023,IRON)
        b.post(x,v,1.976,.164,.286,'995537',9,.33)
        for j in range(7):
            a=j*.899
            b.post(x+.262*cos(a),v+.262*sin(a),2.116+(j%4)*.054,.147,.209,'738937' if j%3 else 'a92f3a',6,.088)
    for x in (-9.89,-3.92,.091,2.461):
        b.post(x,-5.151,-.22,.34,.922,'a45232',10,.482)
        b.post(x,-5.151,.686,.51,.101,'c98355',10)

def old_board(b):
    for x in (-1.369,1.369):
        b.post(x,0,-.59,.112,5.608,WHITE)
        b.post(x,0,5.02,.169,.159,WHITE,10,.02)
    for a in (0,pi):
        with b.at(0,0,a):
            b.box(0,-.076,3.207,2.75,.141,1.555,CREAM)
            b.front(0,-.153,3.244,2.672,1.486,GREEN)
            b.face([(1.293*cos(j*pi/20),-.16,4.723+.738*sin(j*pi/20)) for j in range(21)],GREEN)
            lettering(b,'Country',0,-.171,4.944,1.599,.224,WHITE)
            lettering(b,'Gardens',0,-.171,4.664,1.58,.22,WHITE)
            lettering(b,'Winnersh',0,-.171,3.932,1.774,.264,WHITE)
            lettering(b,'Garden Centre',0,-.171,3.595,2.1,.154,WHITE)
            for j in range(5):
                b.front(0,-.164,1.392+j*.354,2.66,.314,'b32357')
                b.front(0,-.174,1.493+j*.354,1.07+.28*(j%3),.051,CREAM)

def replacement(b):
    # 660. Raised ground floor, three dormers on the north side.
    # The south has only two and a distinct projecting gable.
    with b.at(0,0,z=.83):
        b.box(0,0,-1.64,12.4,7.6,1.64,'965a44',BRICK)
        b.box(0,0,0,12.4,7.6,3.539,'e0cfae',BRICK)
        b.hip(0,0,3.524,12.435,7.646,3.876,'684d40',0,'decaa5',over=.189)
        b.stack(5.99,0,3.89,.72,.781,4.082,RED)
        for j in (0,1):
            with b.at(0,0,j*pi):
                rain(b,0,-3.976,3.56,12.634,(-5.82,5.82))
                for x in (-3.751,0,3.751):
                    if not j and x>0:continue
                    dormer(b,x,-3.241,3.992,2.066 if x else 1.53,1.29,1.151,'654738')
                    if x:
                        b.window(x,-3.807,.937,1.828,1.241,LIGHT,3,2)
                        b.front(x,-3.827,-.692,.824,.471,'57453e')
                    else:
                        panel_door(b,0,-3.811,.031,1.026,2.111,'566669')
                        b.box(0,-4.223,-.466,1.677,1.014,.511,STONE)
                        for i in range(5):b.box(0,-4.94-.307*i,-1.346,1.443,.334,1.225-.172*i,STONE)
                        for s in (-.77,.77):
                            b.box(s,-4.565,.018,.147,.148,2.236,CREAM)
                            if j:b.window(s*2.056,-3.821,.958,.694,1.233,CREAM,1,2)
                        b.hip(0,-4.126,2.249,1.826,1.16,.655,'725348',0,CREAM,over=.109)
                with b.at(0,0,pi/2):
                    b.window(-2.412,-6.206,1.248,.836,1.086,CREAM,1,2)
                    b.front(.44,-6.212,-.69,1,.476,'56493e')
        with b.at(3.849,-4.186):
            b.box(0,0,-1.61,4.691,6.028,1.61,'955941',BRICK)
            b.box(0,0,0,4.691,6.028,3.147,'e3d1b1',BRICK)
            b.hip(0,.49,3.146,4.692,7.01,2.651,'6a4f41',0,'decda8')
            b.window(0,-3.021,.884,1.838,1.382,LIGHT,3,2)
            b.front(0,-3.029,-.609,1.096,.447,'5e453e')
            for j in range(3):b.front(0,-3.023,4.276+j*.099,.471,.052,'55423a')
            for a in (-pi/2,pi/2):
                with b.at(0,0,a):b.window(0,-2.349,.926,1.279,1.157,LIGHT,2,2)


def covered(b,x,y,w,d,h,r,roof=SHEET,wall=BLUE,glass=False):
    """Parallel low bays. Light metal or glass above panelled sides."""
    with b.at(x,y,pi/2 if w<d else 0):
        span,run=max(w,d),min(w,d)
        b.box(0,0,-.93,span,run,h+.92,wall,GLASS if glass else PLAIN)
        b.hip(0,0,h,span,run,r,roof,0,wall,'49504c',GLASS if glass else PLAIN,over=.033)
        n=max(3,round(span/(1.33 if glass else 1.733)))
        for i in range(1,n):
            dx=(i/n-.5)*span
            for s in [-1,1]:
                b.beam((dx,0,h+r),(dx,s*run*.5,h),.054,'b9bfaf' if glass else shade(roof,.87))
                b.box(dx,s*run*.5,.07,.086,.089,h-.074,METAL if glass else shade(wall,.84))
        for s in [-1,1]:
            b.box(0,s*run*.501,h-.178,span,.113,.146,'d7d7c5')
            b.box(0,s*run*.501,.014,span,.119,.246,'595c54')
            for j in [-1,1]:
                b.beam((s*span*.501,-run*.501*j,h),(s*span*.501,0,h+r),.13,METAL)

def reception(b):
    # Main ridge parallel with the front, with the long western range
    # running perpendicular. D61 shows three lower ridges behind.
    covered(b,6.11,13.19,51.46,10.69,2.791,2.479,'cbc9a9','b4b6a0')
    covered(b,-23.11,-12.808,6.82,73.17,2.92,1.445,'d9d7c4','bdbeb1')
    with b.at(0,18.62,pi):
        # Glazing, sliding lights, frame, double door and shallow spandrel.
        for j in range(-15,10):
            x=j*2.011
            if j in (-1,0):
                b.door(x,-.021,.054,2.01,2.497,'48574f')
                b.front(x,-.157,.183,1.81,2.14,'354746',GLASS)
            else:
                b.window(x,0,.192,1.983,2.225,'bdc5b3',2,1,False,'607470')
            b.box(x-.997,-.064,-.34,.121,.174,2.965,'637166')
            b.box(x,-.042,1.259,1.997,.096,.048,LIGHT)
        rain(b,-6.12,-.103,2.805,51.5,(-24.77,-13.55,8.391,24.74),'bdbdb0')
    b.window(-23.1,-49.411,.42,3.164,1.792,METAL,3,2,False)
    for j in range(6):
        with b.at(-19.762,14-j*5.08,pi/2):
            b.window(0,-.171,.379,4.763,2.193,METAL,4,2,False)

def glass_rows(b):
    # Sloping glazing. Do not fill the open rectangular court between
    # the hangars with a single simplified roof.
    for x,y,w in [(6.19,4.531,51.37),(10.13,-1.624,43.49),(10.13,-7.795,43.49)]:
        covered(b,x,y,w,6.114,2.403,1.496,'a2b4ae','667778',True)
    for i in range(6):
        covered(b,-16.56+6.033*i,-38.99,5.971,20.841,2.418,1.467,'a8b9b6' if i%2 else '9aaea8','677c77',True)
    covered(b,35.931,-26.71,8.09,42.51,2.546,1.394,'a9bbb5','6b7774',True)
    covered(b,24.39,-40.44,14.376,6.038,2.421,1.317,'b6bfb6','6c7b77',True)

def displays(b,early=False):
    # Illustrative groups of pots on sales benches. Put each run in
    # exactly the same place through changes to the surrounding roofs.
    def bench(x,y,w,d):
        b.box(x,y,-.446,w-.151,d-.21,.918,'685441',TIMBER)
        b.box(x,y,.41,w,d,.129,'a38c67',TIMBER)
        n=int(w/1.1)
        for j in range(n):
            u=x+(j-(n-1)/2)*1.091
            v=y+(-.184 if j%2 else .231)
            b.post(u,v,.49,.226,.387,'9d5d42' if j%3 else '3e4039',6,.369)
            b.post(u,v,.793,.517,b.rand.uniform(.361,.72),b.rand.choice(['709042','8e9a48','495f36','60753a']),6,.158)
            if j%3==1:b.post(u,v,1.11,.271,.18,b.rand.choice(['ddcf52','a4475a','e9d398']),6,.08)
    for x in (-9.3,7.67,23.97):
        for j in range(4):bench(x,-13.594-j*3.836,13.333,1.724)
    if early:return
    for j in range(4):
        for x in (13.02,26.63):bench(x,-52.24-j*3.273,10.817,1.405)
    for x in (14.3,37.71):
        for j in [-1,0,1]:
            b.box(x+8.19*j,-82,-.277,7.064,.62,1.29,'78583e',TIMBER)
            for k in range(4):b.box(x+8.19*j,-82,.014+k*.344,7.09,.73,.092,'afa081')

def front_old(b):
    with b.at(-6.519,18.79,pi):
        b.box(0,-.574,2.592,16.33,1.29,.235,GREEN)
        b.box(0,-1.263,2.497,16.43,.141,.917,GREEN)
        lettering(b,'Winnersh Garden Centre',0,-1.35,2.931,12.18,.579,WHITE)
        for s in (-7.951,7.951):
            b.post(s,-.998,-.13,.121,2.811,'e0e1cf')
        for j in [-16.98,-12.53,12.47,17.64]:
            planter(b,j,-1.317,-.016,3.844,1.099,True,1819+round(j*7))

def front_new(b):
    # Reference for the bowed cloth fascia and hanging entrance sign is
    # the operator's photograph. Extents are modelled, not surveyed.
    with b.at(1.261,18.655,pi):
        for j in range(-2,3):
            with b.at(j*5.64,0):
                for y in (-.34,-3.866,-7.418):
                    b.post(2.82,y,-.151,.073,3.474,COAL)
                    if j==-2:b.post(-2.82,y,-.151,.073,3.474,COAL)
                    b.box(0,y,3.148,5.623,.108,.096,COAL)
                    for x in [-2.816,2.816]:
                        b.beam((x,y,2.584),(x*.661,y,3.168),.071,IRON)
                for i in range(12):
                    x=5.64*(i/12-.5);u=x+.47
                    z=4.652-1.42*(x/2.82)**2;t=4.652-1.42*(u/2.82)**2
                    b.face([(x,-7.57,z),(u,-7.57,t),(u,.02,t),(x,.02,z)],'e8e3c9')
                    b.face([(x,-7.578,3),(u,-7.578,3),(u,-7.578,t),(x,-7.578,z)],'ebe8d4')
                    for y in (-.35,-7.537):b.beam((x,y,z),(u,y,t),.079,METAL)
                    b.front(x+.235,-7.59,3,.471,.101+b.rand.random()*.1,'8da64e')
                if j:
                    b.box(0,-3.69,.15,5.61,6.881,.397,'887856',TIMBER)
                    for k in range(3):
                        b.box(0,-1.39-k*2.251,.536,5.41,1.693,.517,shade('64783b',1+.176*(k-1)),LEAF)
            if not j:
                lettering(b,'Winnersh',0,-7.625,3.957,3.551,.489,'54712d')
                lettering(b,'Garden Centre',0,-7.625,3.478,3.568,.332,'54712d')
                for x in (-.641,.641):b.post(x,-6.502,2.842,.016,.343,IRON,5)
                b.box(0,-6.484,2.449,1.986,.105,.429,LIGHT)
                lettering(b,'Entrance',0,-6.582,2.668,1.359,.21,COAL)
                for x in (-2.559,2.559):
                    b.box(x,-3.207,-.41,.177,6.461,3.697,OAK,TIMBER)
                    planter(b,x,-7.039,-.169,1.286,1.125,True,97+round(x*3))

def aquatic(b):
    covered(b,0,0,10.43,21.59,3.294,1.662,'a3aba4','6c7775')
    with b.at(0,10.87,pi):
        b.box(0,0,2.389,9.712,.217,.912,'315969')
        for x in [-3.171,3.171]:b.window(x,-.187,.49,3.046,1.863,LIGHT,3,2,False)
        b.door(0,-.189,0,2.493,2.287,BLUE)
        lettering(b,'Maidenhead Aquatics',0,-.167,2.84,8.037,.415,WHITE)

def west_shop(b):
    # Asymmetric roof measured perpendicular to the long wall.
    covered(b,-2.588,.318,8.77,30.29,3.605,2.717,SHEET,'cecdbe')
    for s in (1,-1):
        b.face([(1.756,s*15.102+.32,3.64),(5.42,s*15.102+.32,3.076),
                (5.42,s*15.102+.32,0),(1.756,s*15.102+.32,0)],'e0ddcb')
    b.box(3.615,.32,-.882,3.703,30.191,3.941,'aba697')
    b.face([(1.706,-14.902,3.683),(5.571,-14.902,3.096),(5.571,15.527,3.096),(1.706,15.527,3.683)],SHEET)
    for i in range(20):
        b.beam((1.745,-14.689+i*1.565,3.685),(5.549,-14.689+i*1.565,3.1),.073,'b7b69e')

def shop_face(b,late=False):
    with b.at(5.49,.299,pi/2):
        c=PANEL if late else 'd8d5c5'
        b.box(0,0,-.88,30.266,.181,4.063,c)
        for x in (-6.52,6.52):
            b.window(x,-.096,.045,3.523,2.322,'838984' if late else WHITE,4,1,True,'454a47')
            for s in (-1.113,1.113):b.post(x+s,-.511,-.317,.08,1.26,'c7c6b3')
            b.box(x,-.273,2.337,3.92,.667,.112,'423f38')
        b.box(0,-.205,4.266,15.64,.296,.787,CREAM if late else GREEN)
        for u in (-6.844,-1,6.844):b.box(u,-.09,3.061,.087,.092,1.317,IRON)
        lettering(b,'Part of British Garden Centres' if late else 'Winnersh Garden Centre',
                  0,-.407,4.671,11.773,.421,GREEN if late else WHITE)
        if late:
            lettering(b,'Pets Corner',11.61,-.156,1.992,4.66,.627,'e9612a')
            lettering(b,'Cotton Traders',-11.261,-.16,1.991,5.11,.489,LIGHT)
        else:
            for x,col in [(11.298,'d06737'),(-10.86,'4c405d')]:
                b.box(x,-.174,1.989,5.21,.105,.691,col)
                b.front(x,-.25,2.271,3.255,.112,LIGHT)
        for u in (-14.848,.12,14.836):
            b.post(u,-.217,-.324,.06,3.467,IRON,6)
        b.box(0,-.197,3.047,30.36,.185,.14,'68736a')

def play(b):
    # June 2008. Timber play tower and enclosure visible from the east.
    for x in (-1.751,1.751):
        for y in (-1.428,1.428):b.post(x,y,-.37,.13,3.488,SAND,8)
        b.box(x,0,2.623,.148,2.94,.15,SAND)
    b.box(0,0,1.183,3.62,2.942,.23,OAK,TIMBER)
    b.hip(0,0,3.123,3.737,3.138,1.155,'886239',.885,CREAM)
    for j in range(9):b.box(0,-.51-.409*j,1.298-j*.176,1.272,.167,.13,'bf9454')
    for s in [-1,1]:b.beam((.68*s,-1.344,1.5),(.68*s,-4.219,.017),.167,SAND)
    for i in (0,1):
        for a in (0,pi):
            with b.at(0,0,a+i*pi/2):
                u=8 if i else 5.23;v=5.23 if i else 8
                b.box(0,-v,.921,2*u,.12,.122,SAND)
                for k in range(-round(u*3.4),round(u*3.4)+1):
                    b.box(k*.289,-v,-.318,.132,.134,1.46,SAND)


def wash(b):
    # The two tensile canopies share a steep middle seam. 214114, sheet 3.
    for x in [-5,0,5]:
        b.post(x,0,-.669,.164,4.401,IRON,10)
        for y in (-3.975,3.975):
            b.beam((x,0,3.713),(x,y,2.889),.113,'6a736f')
            b.beam((x,0,2.107),(x,y,2.913),.135,'6a736f')
    for x in (-2.5,2.5):
        for side in (-1,1):
            for j in range(6):
                y=side*3.975*j/6
                v=side*3.975*(j+1)/6
                b.face([(x-2.513,y,3.724-abs(y)*.191),(x+2.513,y,3.724-abs(y)*.191),
                        (x+2.513,v,3.724-abs(v)*.191),(x-2.513,v,3.724-abs(v)*.191)],'e1dfcd')
            b.box(x,side*3.959,2.744,5.009,.084,.261,'cdcdbf')
        b.box(x,3.981,.195,5.002,.112,2.584,'c4c5bb')
        b.box(x,-.11,-.36,4.78,7.991,.49,'666762')
        b.box(x,-.09,.138,.372,6.974,.016,'43474b')
        b.box(x,3.191,.1,1.114,.684,1.352,'28415d')
    for s in (-5,5):
        b.box(s,0,.194,.097,7.954,2.61,'bfcbc9')
        b.box(s,-3.925,0,.129,.124,2.893,IRON)

def showroom(b):
    # The host gable survives within the much larger 2025 outline.
    b.box(0,0,-.867,12.55,6.121,3.937,'a49580',TIMBER)
    b.hip(0,0,3.058,12.55,6.117,1.726,'604c44',0,'ab926c',over=.11)
    for a in (0,pi):
        with b.at(0,0,a):
            for j in (-2,-1,1,2):b.window(j*2.476,-3.071,.378,2.231,2.131,'f1eee5',3,2,False)
            b.door(0,-3.074,.071,2.279,2.468,LIGHT)
            rain(b,0,-3.216,3.083,12.539,(-5.992,6.017))
    with b.at(0,0,pi/2):b.window(0,-6.287,.417,4.554,2.178,LIGHT,4,2,False)

def showroom_extension(b):
    # The plan's 24.75 m axis points north-east in the block plan.
    # Keep the footprint of the original range at the south-east end.
    b.box(0,0,-.969,12.612,6.652,4.08,PANEL)
    b.hip(0,0,3.118,12.72,6.671,1.746,COAL,0,PANEL,over=.12,tex=SLATE)
    b.box(-8.208,-.232,-.838,3.649,6.127,4.28,PANEL)
    b.box(-5.36,11.68,-.838,9.53,19.512,4.299,PANEL)
    b.box(-5.393,11.706,3.411,9.793,19.828,.23,COAL)
    b.box(-8.12,-.422,3.389,4.026,6.125,.246,COAL)
    for x in [-4.81,-2.29,.235]:b.window(x,-3.34,.16,2.34,2.28,COAL,3,1)
    b.door(2.28,-3.34,.066,1.617,2.337,COAL)
    b.box(-1.601,-3.492,2.708,10.779,.246,.471,'353a41')
    with b.at(-.552,0,pi/2):
        b.door(8.639,-.08,.072,1.673,2.304,COAL)
        for i in range(12):b.box(17.551,-.121,.269+i*.17,3.749,.177,.157,'717778')
        rain(b,12.51,-.211,3.519,18.5,(-8.633,8.335),COAL)
    for j in range(4):
        for i in range(5):b.box(-7.334+j*3.549,-4.87,-.13+i*.136,1.514,1.382,.116,'a9a9a4')
        b.post(-7.32+j*3.49,-5.961,-.36,.151,1.158,'ae352a')
        b.post(-7.32+j*3.49,-5.961,.55,.155,.082,LIGHT)


def shed_sales(b,storage=False):
    # Display phase from the inspector's 2024 site visit, distinct from
    # the outline of a vehicle or the earlier use for storage.
    if storage:
        for j in range(4):
            b.box(0,-15.53+j*9.74,-.55,8.98,6.142,3.11,'726550',TIMBER)
            b.hip(0,-15.53+j*9.74,2.51,8.988,6.158,1.062,'526567',0,OAK,tex=PLAIN)
        return
    for i in range(7):
        for s in [-1,1]:
            with b.at(s*3.197,(i-3)*5.41,-s*pi/2):
                if i==2 and s==1:
                    from gardens import glasshouse
                    glasshouse(b)
                    continue
                tone=b.rand.choice(['906139','d6a75f','805638','85664a','8f7552'])
                b.box(0,0,-.681,4.061,3.78,2.918,tone,TIMBER)
                b.hip(0,0,2.231,4.071,3.781,.892,b.rand.choice([GREEN,COAL,'635f53']),0,tone,tex=SLATE)
                b.window(-.887,-1.907,.748,1.123,1.074,CREAM,2,2)
                b.door(.821,-1.907,.081,1.164,1.92,shade(tone,.74))
                b.box(0,-1.886,.151,4.016,.163,.12,shade(tone,.61))
