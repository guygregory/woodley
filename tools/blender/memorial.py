"""The Memorial Ground beside Headley Road. All sizes in metres."""
from masonry import *
from detail import rain,porch_light,panel_door
from inn import lettering
from square import bench_arc

LIGHT='bc7b5e'
MASON='a4644d'
METAL='656f77'
LINTEL='b9ada0'
UMBER='473d38'
TRIM='644b43'
PANE='455966'

def fretwork(b,x,y,z,n,h,s=.171):
    # Ventilating concrete blocks to the sides of the entrance.
    b.front(x,y+.017,z,n*s,h*s,'514340')
    for i in range(n):
        for j in range(h):
            p=x+(i-(n-1)*.5)*s
            q=z+s*(j+.5)
            a=s*.496
            for u in [-1,1]:
                for v in [-1,1]:
                    b.face([(p+u*t,y,q+v*r) for t,r in [(a,0),(a,a),(0,a),(.038,.038)]][::u*v],'d7cec2')
                b.front(p,y-.007,q+a*u-.009,s,.019,'bdb7b0')

def coronation(b):
    # M19–21. Porch, long range and setback at the east side. The roof
    # height and outline follow the lidar. Elevations use P13 and K41/42.
    b.box(.11,1.523,-.816,14.21,26.03,3.984,MASON,BRICK)
    b.box(.11,1.523,-.49,14.293,26.162,.734,'714538',BRICK)
    b.hip(.11,1.523,3.286,14.21,26.03,2.566,METAL,0,MASON,METAL,tex=PLAIN,over=.242)
    for s in (-1,1):
        for i in range(69):
            y=-11.666+i*.388
            b.beam((.11+7.345*s,y,3.29),(.11,y,5.878),.024,'838c91',.032)
        with b.at(.11+s*7.113,1.523,s*pi/2):
            rain(b,0,-.047,3.198,26.27,(-12.56,-5.27,3.83,12.64),UMBER,.07)
            for y in ([-9.464,-6.31,-3.16,1.47,4.621] if s>0 else [-4.69,-1.53,1.63,6.53,9.69]):
                b.window(y,-.034,1.397,2.941,1.262,TRIM,5,2,False,PANE)
                b.box(y,-.199,1.323,2.98,.173,.076,'8d5144',BRICK)
                b.box(y,-.138,2.66,3.044,.16,.109,UMBER,base=True)
            u=-.848 if s>0 else 4.056
            b.door(u,-.029,.191,1.625,2.31,UMBER)
            for j in (-1,1):b.front(u+.389*j,-.119,1.388,.692,1.041,TRIM)
            b.beam((u,-.16,.21),(u,-1.515,.042),1.883,LINTEL,.112)
            for u in ([7.36,10.92] if s>0 else [-10.414,-7.26]):
                b.window(u,-.063,1.179,1.28,1.397,TRIM,2,2,False,PANE)
                b.door(u+1.242,-.084,.173,.974,2.355,UMBER)
                porch_light(b,u+1.68,-.19,2.792)
    # Shallow low ancillary range indicated on the east side.
    b.box(7.364,9.76,-.81,.51,8.367,3.484,MASON,BRICK)
    b.box(7.433,9.76,2.627,.59,8.48,.19,METAL)
    with b.at(7.631,9.76,pi/2):
        for u in (-2.61,1.981):b.window(u,-.017,1.857,1.94,.569,TRIM,3,1,False)
    for x in (-3.44,3.72):
        b.window(x,-11.51,1.27,1.927,1.33,TRIM,4,1,False,PANE)
        b.box(x,-11.603,1.18,2.002,.171,.1,'994d3b')
    for y,a in [(-11.749,0),(14.81,pi)]:
        with b.at(.11,y,a):
            with b.at(0,-.07):
                b.front(0,.012,4.331,.485,.564,MASON,BRICK)
                for j in range(18):
                    q=2*pi*j/18
                    t=2*pi*(j+1)/18
                    b.face([(r*cos(p),-.012,4.631+r*sin(p)) for r,p in ((.356,q),(.44,q),(.44,t),(.356,t))],'784435')
                    b.face([(0,-.003,4.631),(.358*cos(q),-.003,4.631+.358*sin(q)),(.358*cos(t),-.003,4.631+.358*sin(t))],UMBER)
                for d in range(-3,4):b.front(0,-.021,4.626+d*.08,2*sqrt(.342**2-(d*.08)**2),.043,TRIM)
            porch_light(b,.94,.123,3.965)
    # Door recessed under its own little gable, with glazed transom.
    b.box(.16,-12.38,-.529,3.776,1.893,3.405,LIGHT,BRICK)
    b.box(.16,-13.006,.033,1.79,1.001,2.41,'9e6655',BRICK)
    with b.at(.16,-12.392,pi/2):
        b.hip(0,0,2.931,1.914,3.783,.774,METAL,0,LIGHT,'cdc4ba',tex=PLAIN,over=.16,along_x=True)
    for s in [-1,1]:
        b.beam((.16+s*2.05,-13.57,2.911),(.16,-13.57,3.729),.141,'e4e0d8',.182)
        fretwork(b,.16+s*1.346,-13.35,1.371,4,7)
        with b.at(.16+s*1.898,-12.328,s*pi/2):fretwork(b,0,-.036,1.36,8,7)
    b.front(.16,-13.518,.185,1.791,2.271,UMBER)
    b.window(.16,-13.542,.252,1.626,2.158,'e7ded0',2,2,False,'958578')
    fretwork(b,.16,-13.629,.742,8,8)
    b.box(.16,-13.623,-.263,2.244,.697,.513,LINTEL)
    for s in [-1,1]:
        x=.16+1.676*s
        b.beam((x,-13.501,.053),(x,-13.501,.881),.047,UMBER)
        b.beam((x,-13.526,.87),(x,-11.634,.87),.047,UMBER)
    with b.at(.11,14.552,pi):
        b.box(0,-.191,.061,4.7,.467,.166,LINTEL)
        for x in (-2.332,2.281):
            b.window(x,-.021,1.019,2.174,1.448,TRIM,3,2,False,PANE)
            b.door(x*.336,-.042,.159,1.026,2.29,UMBER)
        porch_light(b,0,-.129,2.716)

def hall_details(b):
    # Modern shutters and small boards in the two Town Council views.
    def shutter(x,y,z,w,h):
        b.box(x,y,z+h,w+.14,.204,.206,'443732',base=True)
        b.front(x,y-.049,z,w,h,'66514a')
        for j in range(1,round(h/.103)):b.front(x,y-.056,z+j*.103,w,.012,UMBER)
    with b.at(.11,14.552,pi):
        for x in (-2.332,2.281):shutter(x,-.218,1.028,2.192,1.45)
    with b.at(-7.025,1.523,-pi/2):
        for x in (-10.414,-7.26):
            shutter(x,-.196,1.19,1.31,1.396)
            shutter(x+1.242,-.196,.17,.997,2.442)
    for x,y,a in [(-5.59,-11.63,0),(-5.469,14.651,pi)]:
        with b.at(x,y,a):
            b.box(0,0,1.96,1.53,.081,1.014,'d9d7d3')
            b.front(0,-.048,1.96,1.526,.185,'4f5279')
            lettering(b,'Coronation',0,-.052,2.72,1.321,.19,'363d54')
            lettering(b,'Hall',0,-.052,2.416,.61,.189,'363d54')


def roadside(b):
    # P13. Brick edging to a bed by the parked cars. A board on two legs.
    for i in range(5):
        x=-12.2+6.1*i
        wall=-.29+.027*(12.2-x)
        b.box(x,0,-.995,6.114,.43,wall+1.346,'9f5944',BRICK)
        b.box(x,0,wall+.336,6.139,.48,.135,'a06d51',BRICK)
    with b.at(-5.39,2.31,-.146):
        for s in [-1,1]:b.box(s*1.42,0,-.67,.144,.187,3.144,UMBER)
        b.box(0,0,.94,2.935,.118,1.691,UMBER)
        b.box(0,0,2.61,3.241,.592,.138,TRIM,base=True)
        for j in range(5):
            for k in range(2):
                x=-1.1+j*.549
                z=1.013+.776*k
                b.front(x,-.076,z,.52,.73,b.rand.choice(['edebda','dfdcc8','eeefe6']))
                for u in range(4):b.front(x,-.089,z+.593-.1*u,.403-.022*u,.035,UMBER if u else TEAL)

STONEWORK='dbd2bf'
DOVE='b7b1a4'
GATE='2c3032'

def cenotaph(b):
    # K43, K45–47. Base 5 m across in the drawing. The reported built
    # height was twelve feet. Blank courses leave individual names to sources.
    b.post(0,0,-.594,2.496,.804,'9a9789',40)
    b.post(0,0,.209,2.498,.067,'aba495',40)
    for i in range(16):
        with b.at(0,0,i*pi/8):
            b.flat(1.846,0,.278,1.204,.018,'817b6e')
    z=.278
    for w,h,d,col in ((2.393,.082,2.393,'b2ac96'),(2.029,.145,2.014,DOVE),
                      (1.603,.746,1.592,STONEWORK),(1.594,.088,1.351,'c4bca8'),
                      (1.341,.704,1.33,'d9d1bf'),(1.328,.073,1.209,'c6bfae'),
                      (1.209,1.763,.469,'e1d9c9'),(.383,.082,.366,'c1b7a0')):
        for i in range(4):
            with b.at(0,0,i*pi*.5):
                b.face([(-w/2,-w/2,z),(w/2,-w/2,z),(d/2,-d/2,z+h),(-d/2,-d/2,z+h)],col)
        b.flat(0,0,z+h,d,d,col)
        z+=h
    for i in range(4):
        with b.at(0,0,i*pi*.5):
            # Wreath in shallow relief, one on each sloping face.
            for j in range(23):
                def tip(t):
                    q=2*pi*t/23
                    return (.188*cos(q),-.366+.037*sin(q),3.568+.182*sin(q))
                b.beam(tip(j),tip(j+1),.055,'eee4cd',.06)
                p=tip(j)
                b.box(p[0],p[1]-.029,p[2]-.018,.048,.044,.041,'c5b9a3')
            # The two horizontal joints in the taper.
            for h in (.586,1.176):
                w=1.209-h*.74/1.763
                b.front(0,-w/2-.004,2.116+h,w,.006,'a99e8b')
    with b.at(0,0,pi):
        lettering(b,'IN REMEMBRANCE',0,-.686,1.801,1.186,.073,'b2a894')
        lettering(b,'OF',0,-.686,1.689,.143,.073,'b2a894')
        lettering(b,"WOODLEY’S HEROES",0,-.686,1.577,1.148,.073,'b2a894')
    for u,v,a in [(-4.981,.878,4.344),(-.076,-5.884,pi),(4.29,3.92,2.296)]:
        bench_arc(b,u,v,a,1.95)
    for i in range(14):
        q=i*.081+.366
        for r in [6.637,7.17]:
            x,y=r*cos(q),r*sin(q)
            h=b.rand.uniform(.46,.936)
            b.post(x,y,-.243,.481,h,'7f8846',7,.328)
            for j in range(5):
                angle=i*9+j*pi*.4
                b.beam((x,y,.14),(x+.436*cos(angle),y+.436*sin(angle),h),.054,'b6ac65')

def panels(b):
    # Six boards facing the memorial. K49. Rows denote lines of text and
    # the light rectangles are picture positions. See the originals to read them.
    for j in range(6):
        a=(j-2.5)*.096
        with b.at(1.622*(j-2.5),.167*abs(j-2.5),pi+a):
            for s in [-1,1]:b.box(.59*s,0,-.62,.063,.091,2.983,'4c5357')
            b.box(0,0,.282,1.151,.064,2.073,'525f67')
            b.front(0,-.046,.32,1.109,.327,'47533d')
            b.front(0,-.048,2.19,.784,.063,'d9d4c1')
            for u in range(14):
                b.front(-.072 if u%3==2 else 0,-.054,.79+.092*u,.823 if u%3==2 else 1.017,.014,'cdc7b8')
            for k in range(3):
                u=(1-j%3)*.362 if k<2 else 0
                b.front(u,-.068,.812+.43*k,.29 if k<2 else .641,.302,'bbc0be')
                b.front(u,-.079,.847+.43*k,.207 if k<2 else .578,.235,'43484c')
            for k in range(12):
                p=b.rand.uniform(-.507,.507)
                q=b.rand.uniform(.327,.603)
                b.front(p,-.055,q,.061,.058,b.rand.choice(['af4334','bc3323','7e3330']))

def poles(b):
    # Fixing points south of the island. 182031 specifies 8 m supports.
    for s in [-1,1]:
        b.box(5.66*s,0,-.59,.51,.51,.697,'9b978c')
        b.post(5.66*s,0,.077,.069,8,'e5e2d0',8,.031)
        b.post(5.66*s,0,8.06,.062,.117,'bd9a51',8,.027)

def gates(b):
    # Double leaves, tree silhouette and 3 brick piers. The narrow bay is
    # left open. Widths on BL1201, cappings from the walking guide.
    for x in (-4.36,-2.39,2.39):
        b.box(x,0,-.684,.512,.52,3.434,'ae5037',BRICK)
        b.box(x,0,2.641,.597,.608,.097,'a54c33',BRICK)
        b.box(x,0,2.738,.678,.673,.106,'b6ad9d')
    for s in [-1,1]:
        for j in range(13):
            x=(.046+j*.173)*s
            top=2.641-.102*abs(x)
            b.box(x,0,.127,.031,.041,top-.128,GATE)
            if j<12:b.beam((x,0,top),(x+s*.173,0,top-.017),.047,GATE,.062)
        b.box(1.071*s,0,.088,2.153,.082,.118,GATE)
        for j in range(2):
            x=(.096 if j==0 else 1.604)*s
            z=.38+j*.818
            b.beam((x,-.02,z),(x,-.025,2.528 if j==0 else 2.035),.121 if j==0 else .069,GATE)
            for r in [-1,1]:
                xo=x+s*r*.471
                h=(1.76 if j==0 else 2.12)+r*.157
                b.beam((x,-.028,1.62+j*.33),(xo,-.028,h),.103 if j==0 else .043,GATE)
                b.beam((xo,-.028,h),(min(2.082,max(-2.082,xo+.378*s*r)),-.028,h+.166),.044,GATE)
        b.beam((.06*s,-.026,2.17),(1.064*s,-.025,2.422),.086,GATE)
        b.beam((1.064*s,-.026,2.422),(2.084*s,-.025,1.718),.063,GATE)
        for j in range(7):
            u=(.273+j*.271)*s
            x=u+b.rand.uniform(-.121,.121)
            h=b.rand.uniform(.504,1.491)
            b.beam((u,0,.173),(x,-.037,h),.029,GATE)
            for a in range(5):
                q=pi*.4*a
                b.box(x+.064*cos(q),-.06,h-.032+.067*sin(q),.101,.054,.08,'b92324')
            b.box(x,-.095,h-.041,.082,.035,.077,'511e1d')

def helm(b):
    # The walk records a later helmet detail. Shape and height estimated.
    b.post(.443,-.089,1.826,.199,.036,GATE,12)
    b.post(.443,-.089,1.862,.131,.113,GATE,12,.091)


def courts(b):
    # M06/M27 show two enclosures sharing a side. The net positions and
    # singles lines inside the boundaries are illustrative. South net at y=0.
    for x,y,w,d,a in [(0,0,18.54,35.044,0),(26.33,6.605,16.693,34.38,pi/2)]:
        with b.at(x,y,a):
            for s in (-1,1):
                b.post(s*6.213,0,-.881,.09,2.02,'c1b39b')
                b.post(s*6.213,0,1.094,.097,.054,WHITE)
                b.beam((6.213*s,0,1.112),(0,0,.925),.05,CREAM)
                for j in range(1,7):b.beam((6.213*s,0,j*.151),(0,0,j*.135),.026,UMBER)
                for j in range(1,36):
                    b.front(s*j*.174,-.011,-.096,.019,.973+j*.0055,UMBER)
            n=round(d/3.4)
            for s in [-1,1]:
                for j in range(6):
                    u=(j/5-.5)*w
                    b.post(u,d*.5*s,-.749,.072,3.264,'796853')
                for h in [.5,1.58,2.44]:
                    b.box(0,d*.5*s,h,w,.047,.04,'605f4d')
                for j in range(1,n):b.post(w*.5*s,d*(j/n-.5),-.581,.044,1.847,'736147')
                b.box(w*.5*s,0,1.153,.051,d,.049,'605f4d')

def range_house(b):
    # The title "village hall" is not on either 1932 plan. Render only
    # the observed footprint and a possible lightweight shell.
    b.box(0,0,-.812,8.933,21.244,3.796,'947d58',TIMBER)
    b.hip(0,0,2.962,8.933,21.244,1.619,'6e736c',0,'91704b',tex=PLAIN)
    b.box(-4.587,.213,-.67,2.51,7.623,3.235,'837154',TIMBER)
    b.box(-4.655,.213,2.545,2.736,7.834,.199,'5f635c')
    for s in [-1,1]:
        with b.at(4.471*s,0,s*pi/2):
            for j in [-9,-6,-3,0,3,6,9]:
                if s<0 and abs(j)<5:continue
                b.window(j,-.021,.986,1.507,1.482,'d1c2a3',3,3,False)
            rain(b,0,-.124,2.864,21.53,(-9.857,9.857))
    for u in (-2.725,2.725):
        b.window(u,-10.646,.979,1.556,1.522,CREAM,3,3,False)
    b.door(.39,-10.657,.04,1.65,2.23,'674734')
    b.box(0,-11.286,2.434,3.779,1.339,.167,METAL,base=True)
    for u in [-1.695,1.695]:b.post(u,-11.832,-.802,.076,3.277,'755437')
