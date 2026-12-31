"""The eastern landing on the way from the station, opposite Wharfedale Road.

Dimensions in metres. The earlier stepped block has its own grid. Later
buildings share the hotel datum aligned to the party wall between the two
M22 outlines. Heights include an allowance for the raised pedestrian level.
"""
from masonry import *
from inn import lettering
from detail import planter

metal='858a8a'
limestone='ded7c5'
shadow='292e34'
officeblue='384252'
reveal='4c4c4a'
charcoal='384148'
spandrel='283443'
paint='e9e7d7'
sky=['4d6977','405669','525f70','40565e','415362','485155','627987']
tile='c7b79d'
sill='acab9f'

def sheds(b):
    # V48/V84, in the pre-podium years. Two ranks of ridges meet
    # along the step. An aerial view supplies the direction and lights.
    def unit(l,r,u,v,n):
        w=(r-l)/n
        for k in range(n):
            x=l+(k+.5)*w
            b.box(x,(u+v)*.5,-.647,w,v-u,8.297,'918879',TIMBER)
            b.box(x,(u+v)*.5,-.442,w+.052,v-u+.091,1.517,'95604b',BRICK)
            z=7.58
            for s in [-1,1]:
                e=x+w*.51*s
                b.face([(e,u-.23,z),(e,v+.23,z),(x,v+.23,z+1.265),(x,u-.23,z+1.265)][::s],
                    '888175' if s>0 else 'a19b8c',TIMBER)
                for j in range(3):
                    y=u+(j+.5)*(v-u)/3
                    a=x+w*.223*s
                    b.face([(a+s*.513,y-1.775,z+.782-.513*2.48/w),(a+s*.513,y+1.775,z+.782-.513*2.48/w),
                        (a-s*.513,y+1.775,z+.782+.513*2.48/w),(a-s*.513,y-1.775,z+.782+.513*2.48/w)][::s],'c0c6bf')
                y=u if s<0 else v
                b.face([(x-w*.5,y,z),(x+w*.5,y,z),(x,y,z+1.27)][::-s],'958e83',TIMBER)
                if y==u and v<0 or y==v and x>42 or y==u and x<35:
                    with b.at(x,y,0 if s<0 else pi):
                        b.box(0,-.083,0,4.637,.169,4.956,shadow)
                        b.box(0,-.188,0,4.45,.082,4.827,'777865',TIMBER)
                        b.door(-3.194,-.03,0,1.188,2.217,charcoal)
                        b.box(0,-.416,5.084,6.598,1.029,.168,'666a64',base=True)
                b.box(x,y+.134*s,z-.098,w+.08,.286,.237,metal)
            b.box(x,(u+v)/2,z+1.235,.166,v-u+.41,.182,'cbc1b0')
        for x in [l,r]:
            side=1 if x==l else -1
            with b.at(x,(u+v)*.5,-pi/2*side):
                for j in range(round((v-u)/5.86)):
                    along=-(v-u)/2+3.187+j*5.82
                    b.window(along,-.055,4.792,4.412,1.016,sill,4,1,False,'5a666d')
                    b.post(along-2.552,-.158,-.302,.081,7.978,metal,6)
    unit(.61,48.427,.092,77.38,4)
    unit(48.427,113.268,-24.116,47.36,5)
    unit(35.267,48.427,-24.116,.093,1)
    b.box(90.242,-35.241,-.61,14.916,22.208,5.824,'a69981',BRICK)
    b.box(90.242,-35.241,5.178,15.13,22.556,.228,metal)
    for j in range(3):b.window(85.81+j*4.318,-46.402,2.438,3.274,1.43,sill,3,1)

def around(b,points,fn):
    for i,((x,y),(u,v)) in enumerate(zip(points,points[1:]+points[:1])):
        with b.at(x,y,atan2(v-y,u-x)):fn(i,hypot(u-x,v-y))

def chiller(b,x,y,z,w,d,h):
    b.box(x,y,z,w,d,h,'a19d90',TIMBER)
    for sign in (-1,1):
        for j in range(7):
            b.box(x,y+sign*d/2,z+.18+j*(h-.31)/6,w+.012,.073,.059,'726e64')
    for i in range(2):
        b.post(x+w*(i-.5)*.451,y,z+h,min(d*.417,w*.17),.142,'535758',16)
        b.post(x+w*(i-.5)*.451,y,z+h+.134,min(d*.392,w*.142),.017,'30383b',16)
        b.post(x+w*(i-.5)*.451,y,z+h+.153,.131,.078,'948c7f',10)

def hotel(b):
    # The actual podium by the bridge turns a curved corner. A later
    # street photograph supplies its bronze frames and the sunscreen.
    rim=[(-43.07,-14.83),(-10.96,-30.51),(-.12,-32.65),(22.9,-37.15),
         (22.553,36.276),(13.12,39.17),(-.05,33.76),(-12.26,26.77),
         (-18.96,22.445),(-22.58,19.44),(-25.67,16.861),(-28.32,13.496),
         (-30.475,9.838),(-33.128,4.963)]
    b.shell(rim,-.693,5.382,limestone,top='9c988b')
    def ground(i,length):
        b.box(length*.5,-.062,4.571,length,.172,.243,charcoal)
        b.box(length*.5,-.042,-.353,length,.153,.673,'8a7967')
        if i<=1 or i>=3:
            n=max(1,round(length/3.546))
            dx=length/n
            for j in range(n):
                x=(j+.5)*dx
                if i<2 or i>12:
                    if j%3==0:continue
                    b.box(x,-.063,.336,dx*.683,.135,3.621,'564f43')
                    b.front(x,-.149,.472,dx*.608,3.327,sky[j%5],GLASS)
                    b.front(x,-.175,2.389,dx*.639,.118,officeblue)
                    b.front(x,-.175,.49,.083,3.299,shadow)
                elif i<=6:
                    b.box(x,-.063,.069,dx*.877,.17,3.549,shadow)
                    b.front(x,-.173,.142,dx*.824,3.325,sky[j%5],GLASS)
                    b.front(x,-.186,.231,.094,3.279,shadow)
                else:
                    b.box(x,-.09,.034,dx-.012,.182,2.816,'715842')
                    b.front(x,-.208,.18,dx-.193,2.573,sky[(i+j)%6],GLASS)
                    b.box(x,-.222,.06,.064,.091,2.733,'856649')
                    b.box(x,-.229,1.955,dx,.119,.081,'856649')
                    b.box(x,-.175,1.909,.074,.418,.862,'574d40')
            if 7<=i<=12:
                for j in range(6):b.box(length*.5,-.331,1.988+.166*j,length+.191,.163,.066,'977a5c')
        else:
            n=18
            b.box(length/2,-.047,.794,length,.116,2.772,'716e67')
            for j in range(n):
                x=(j+.5)*length/n
                if j in [2,3,7,8,14,16]:b.front(x,-.133,.949,2.379,2.487,sky[j%5],GLASS)
                b.box(x-1.93,-.147,.082,.237,.3,4.431,sill)
    around(b,rim,ground)
    for j in range(10):
        with b.at(1.821+j*2.23,-33.206-j*.433,radians(-11.081)):
            b.box(0,0,-4.122,.713,.743,4.22,limestone)
    for j in range(9):
        b.box(22.78,-29.121+j*7.24,-4.096,.891,.914,4.145,sill)
    # Six bands of upper windows. Distinctive centre gap, paired
    # lights and narrow end bays survive the 2021 name change.
    b.box(10.751,-.493,4.674,17.02,63.36,16.849,limestone)
    for side in (-1,1):
        with b.at(10.751+8.51*side,-.493,pi/2*side):
            b.box(0,-.099,19.895,63.556,.284,1.675,officeblue)
            b.box(0,-.697,19.714,64.998,1.728,.186,metal,base=True)
            b.box(0,-.932,19.634,65.071,1.107,.096,charcoal,base=True)
            for x in (-30.194,-22.02,-12.413,-3.74,5.25,13.32,22.64,30.372):
                b.box(x,-.534,19.354,.082,1.188,.421,metal)
            for j in range(6):
                z=5.479+j*2.535
                spans=[(-30.341,-28.535),(-27.378,-21.726),(-20.402,-17.269),
                    (-16.11,-10.681),(-9.476,-7.509),(-1.347,.567),(1.668,8.364),
                    (9.564,12.522),(13.667,20.386),(21.574,24.733),(25.861,29.698)]
                if j==5:spans=[(-30.445,29.878)]
                for l,r in spans:
                    centre=(r+l)/2
                    b.box(centre,-.021,z,r-l,.107,1.227,spandrel)
                    n=max(1,round((r-l)/3.177))
                    for k in range(n):
                        u=(r-l)/n
                        x=l+u*(k+.5)
                        b.front(x,-.091,z+.118,u-.192,.99,sky[(j*5+k+int(abs(l)*3))%7],GLASS)
                        for f in (-.324,.319):
                            b.front(x+u*f,-.094,z+.118,.076,.992,spandrel)
                        b.front(x,-.094,z+.974,u-.213,.071,spandrel)
                    b.box(centre,-.086,z-.06,r-l+.17,.199,.064,'969892')
    for side in [-1,1]:
        with b.at(10.751,-.493+31.68*side,pi if side>0 else 0):
            b.box(0,-.013,4.678,1.787,.255,16.77,officeblue)
            b.box(0,-.062,19.817,17.167,.186,1.782,officeblue)
            b.box(5.048,-1.558,4.675,6.464,3.278,16.116,limestone)
            b.box(5.048,-1.57,20.715,6.556,3.311,1.876,officeblue)
            for u in (1.635,-1.578):
                b.box(u,-.071,4.81,1.121,.323,14.664,sky[2],GLASS)
    for y in [-14.797,1.2,13.471]:
        chiller(b,15.231,y,21.422,4.444,6.476,2.721)
    b.box(10.071,4.185,21.535,3.584,23.096,3.12,'929490',TIMBER)
    b.box(10.071,4.185,24.608,3.67,23.218,.145,metal)
    for i in range(6):b.box(8.224,-6+i*3.988,21.589,.169,.195,2.975,sill)
    chiller(b,-11.43,7.288,4.64,8.144,5.626,2.12)
    chiller(b,-13.34,-7.911,4.64,6.537,3.892,1.583)

def nameplate(b,later):
    def label(w):
        if later:
            lettering(b,'CROWNE',0,0,0,w,.81,'393536')
            lettering(b,'PLAZA',0,0,-.903,w*.622,.83,'393536')
        else:
            lettering(b,'Holiday Inn',0,0,0,w,1.082,'517048')
    with b.at(2.143,3.907,-pi/2,16.641):label(4.687)
    with b.at(5.703,34.531,pi,17.273):label(4.063)


def pavilion(b):
    # 1R on the plans, between the commercial wings and Eskdale Road.
    footprint=[(-5.74,65.24),(12.42,51.3),(23.71,58.12),(22.61,89.87),
               (6.96,94.88),(-6.22,75.75)]
    b.shell(footprint,-.679,9.584,sky[3],GLASS,top='939187')
    def wall(i,length):
        for z,d in [(0,.196),(4.157,.559),(8.388,.71)]:
            b.box(.5*length,-.087,z,length,.323,d,limestone)
        n=round(length/1.583)
        dx=length/n
        for j in range(n):
            b.box(j*dx,-.057,0,.08,.114,8.728,'b2ada3')
            if j%3==0:b.box(j*dx,-.141,4.62,.106,.401,3.685,sill)
            if i in [0,1,4] and j%4==1:
                b.box(j*dx+.7,-.237,.033,1.898,.474,3.291,shadow)
                b.front(j*dx+.7,-.497,.139,1.741,2.961,sky[0],GLASS)
                b.box(j*dx+.7,-.537,.075,.066,.068,3.178,metal)
    around(b,footprint,wall)
    b.box(15.51,73.18,8.873,13.35,20.665,1.066,'a09b93',TIMBER)
    chiller(b,12.347,69.321,9.893,3.725,5,1.136)
    chiller(b,16.283,69.321,9.893,3.727,5,1.136)
    for i,(x,y) in enumerate([(-2,55),(2,52),(5.44,48.09),(9.47,44.157)]):
        with b.at(x,y,-.664):
            b.post(0,0,-.47,.224,1.18,metal,8)
            b.post(0,0,.709,.739,.073,'95654c',16)
            for j in range(4):
                with b.at(0,0,j*pi/2):
                    b.box(1.12,0,.377,.382,.464,.094,spandrel)
                    b.box(1.302,0,-.102,.061,.443,1.073,spandrel)
                    b.box(.981,0,-.104,.071,.418,.482,spandrel)

def offices(b,north=False):
    # Photo V79 shows how the louvres alternate up the three floors.
    # Occupied levels are below the strip of dark panels at the top.
    rim=([(-97.22,95.95),(-96.42,82.46),(-36.02,82.75),(-35.96,124.49),
          (-94.97,123.38),(-96.87,111.76)] if north else [
         (-92.67,65.06),(-91.32,54.97),(-74.26,24.3),(-35.94,24.34),(-35.88,66.09)])
    b.shell(rim,-.417,16.331,charcoal,top='989691')
    def wall(i,length):
        n=max(2,round(length/2.007))
        dx=length/n
        for j in range(n):
            x=j*dx
            b.box(x,-.08,.023,.091,.255,16.087,sill)
            b.front(x+dx/2,-.065,13.257,dx,2.712,spandrel)
            for k,z in enumerate([.053,4.641,8.83]):
                u=dx-.074
                b.front(x+dx/2,-.064,z,u,3.821,sky[(j*7+3*k+i+17*(j//2))%7],GLASS)
                b.front(x+dx/2,-.089,z+2.786,u,.045,charcoal)
                if j%2==1:b.front(x+dx/2,-.093,z+.293,.054,2.496,charcoal)
                if (j//2+k+1)%4==2 and j%2==0:
                    b.box(x+dx/2,-.291,z-.033,dx-.11,.133,3.831,'90999a',TIMBER)
                    for h in range(4):
                        b.front(x+dx/2,-.364,z+.214+.935*h,dx-.117,.026,'73797a')
                    b.box(x+dx/2,-.224,z-.044,dx+.009,.566,.106,'c7c8be')
        for z,w,d,col in [(0,.191,.296,limestone),(4.061,.108,.526,spandrel),
                          (4.558,.279,.116,sill),(8.481,.146,.335,spandrel),
                          (8.766,.18,.078,sill),(12.632,.153,.653,spandrel),
                          (13.271,.437,.152,sill),(14.985,.272,.058,sill),(15.944,.421,.144,metal)]:
            b.box(length*.5,-.154,z,length,w,d,col)
        if i==(2 if north else 3):
            for x in [11.18,13.71,16.19,18.64]:
                b.box(x,-.081,-.123,2.49,.225,6.673,sky[0],GLASS)
                b.box(x-1.128,-.332,0,.169,.28,7.012,sill)
                b.box(x,-.497,3.271,2.51,.906,.11,metal)
            b.box(14.9,-2.181,4.17,12.506,4.62,.215,spandrel,base=True)
            for x in [9.398,20.368]:
                b.box(x,-3.983,-.372,.274,.274,4.552,sill)
                b.box(x,-2.497,4.368,.134,4.161,.193,metal)
    around(b,rim,wall)
    y=103.04 if north else 45.174
    b.box(-65.182,y,15.901,12.829,15.103,3.43,'a8a393',TIMBER)
    b.box(-65.182,y,19.319,12.987,15.302,.16,'aaa598')
    for j in range(4):chiller(b,-54.624,y-5.913+j*4.118,15.898,6.959,3.43,1.303)
    for x in [-75.246,-44.266]:b.box(x,y,15.908,.589,19.694,.539,'776f68')
    for j in range(10):b.box(-69.92+j*2.09,y+9.471,15.91,1.168,4.17,.806,'868987')

def plaza(b):
    # Floor above the car park is carried out to the inside of the
    # curve. Ranges share a podium but keep distinct pickable outlines.
    rim=[(-101.23,94.3),(-100.46,50.894),(-94.42,32.23),(-86.36,15.79),
         (-75.05,1.535),(-62.13,-10.832),(-47.54,-18.417),(-16.901,-33.674),
         (5.132,-39.18),(22.996,-38.756),(24.66,39.207),(24.773,78.24),(23.11,124.664),(-98.744,126.789)]
    b.shell(rim,-.826,.822,'94918a',top=tile,base=True)
    def front(i,length):
        if i>9:return
        n=max(2,round(length/6.927))
        for j in range(n):
            b.box(j*length/n,1.163,-4.837,.855,.859,4.23,'b4b0a4')
            b.box(j*length/n,1.163,-1.085,1.283,1.322,.448,limestone)
        b.box(length/2,-.027,-.81,length,.131,.911,limestone)
        if i in (4,5,6,7):return
        for z in (.099,.413,.695,1.116):
            b.box(length*.5,.071,z,length,.062,.076,sill)
        for j in range(n*3):
            b.box(j*length/(n*3),.064,.013,.047,.078,1.111,sill)
    around(b,rim,front)
    for x,y in [(-45.528,11.219),(-41.24,17.419),(-17.047,34.441),
                (-12.381,38.338),(-5.991,41.095),(-12.669,32.763)]:
        planter(b,x,y,-.008,1.719,1.739,False,round(x*700))
    with b.at(-53,6.723,-pi*.666):
        for k in range(7):
            for v in (-.539,.539):b.post(k*.936,v,-.115,.039,1.028,metal)
            b.box(k*.936,0,.881,.074,1.123,.087,metal)
    for x,y in [(-47.6,15.283),(-27.01,24.497),(-15.831,45.642),(-12.33,64.189),
                (-29.384,72.752),(-63.417,15.721),(-79.667,39.718),(-86.203,71.28)]:
        b.post(x,y,-.101,.072,4.882,metal,8,.052)
        b.box(x+.147,y,4.789,.513,.265,.092,officeblue,base=True)
    for x,y,w,d in [(-62,13.481,20.448,6.443),(-33.18,50.014,4.76,29.121),
                     (-21.281,57.432,13.034,18.273),(-25.972,95.341,15.34,28.93)]:
        b.box(x,y,.001,w,d,.132,'94958d',top='788f54')
        for j in range(round(w)):
            b.post(x-w*.5+.624+j,y-d*.467,.081,.618,.484,'667947',7,.463,j)
