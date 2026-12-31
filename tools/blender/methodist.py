"""Crockhamwell Road. Model each surviving phase on one datum.

Use the room sizes (K19), the plans and construction sequence (K28–30),
the original church history, M29 and D61. The back walls taper by bay.
The position of the coloured glass is known. Its miniature pattern here
is our own colour study, not a reproduction of the two original artworks.
"""
from detail import *
from inn import lettering

CHALK='ede9e1'
PAINT='f8f4eb'
SHADOW='383e48'
BLUE='506674'
ALLOY='a6a6a1'
CHERRY='ac3e2d'
ROOF='645d54'
CENTRE=1.445


def annex(b,x,y,w,d,h):
    b.box(x,y,-.987,w,d,h+.958,'dedace')
    b.box(x,y,h-.229,w+.246,d+.272,.238,'666969',top='797978',base=True)
    b.box(x,y,h-.287,w+.198,d+.221,.083,'faf7df')
    b.box(x,y,-.941,w+.021,d+.036,1.18,'7c655c',BRICK)


def exit_door(b,x,y,col=CHERRY):
    b.box(x,y-.056,.051,1.719,.131,3.838,ALLOY)
    for s in [-1,1]:
        b.box(x+s*.402,y-.138,.094,.761,.161,2.129,col,TIMBER)
        b.box(x+s*.092,y-.261,.819,.048,.103,.294,'c7b6a4')
        b.front(x+s*.39,y-.095,2.297,.742,.339,'51575a',GLASS)
        b.front(x+s*.39,y-.125,2.719,.742,1.099,'344551',GLASS)
    b.box(x+.29,y-.244,1.497,.502,.079,.226,'ebe3c9')
    b.box(x,y-.272,-.081,1.761,.593,.141,'9c9b97')


def main_hall(b):
    """1963. Sawtooth bays point narrow lights towards the sanctuary."""
    with b.at(CENTRE,-8.716):
        # Original gable, foundation and back wall between the wings.
        w,d,z=9.43,15.069,4.47
        b.box(0,.166,-1.16,7.745,.332,5.593,CHALK)
        b.box(0,d-.091,-1.03,9.144,.182,5.465,CHALK)
        b.box(0,d*.5,-.95,7.207,d,1.022,'55443a',BRICK)
        for y,s in [(0,1),(d,-1)]:
            b.face([(-4.636,y,4.243),(4.636,y,4.243),(0,y,5.643)][::s],CHALK)
            for side in [-1,1]:
                b.beam((0,y-.409*s,5.641),(4.914*side,y-.409*s,4.239),.146,'413b3a',.195)
        b.hip(0,d/2,z,w,d,1.172,'8e9391',0,CHALK,'4b4c4a',tex=PLAIN,over=.418)
        # Subtle standing seams across two roof slopes.
        for i in range(22):
            y=-.27+.741*i
            for s in [-1,1]:
                b.beam((0,y,5.662),(s*5.12,y,4.489),.028,'acb2ac',.026)
        for s in [-1,1]:
            with b.at(5.09*s,d*.5,pi/2*s):
                rain(b,0,0,4.413,15.744,[],'54585a')
            for j in range(5):
                # The wall steps back at each vertical light.
                x=3.87+j*.168
                y=2.34+2.514*j
                if j==0:b.box((x-.108)*s,1.187,-.81,.202,2.378,5.185,CHALK)
                outer=(x+.023)*s
                inner=(x-.507)*s
                xs=[(outer,y),(inner,y+2.536),((x-.666)*s,y+2.536),((x-.12)*s,y)]
                b.shell(xs[::s],-.844,5.217,'efece5')
                b.box((x-.345)*s,y,-.94,.686,.14,5.297,'474b50')
                b.window((x-.344)*s,y-.081,.493,.535,3.393,ALLOY,1,3,False,'384554')
            # Narrow side exit next to the gable wall.
            with b.at(3.883*s,1.152,pi/2*s):
                exit_door(b,0,0)
                rain(b,0,-.041,4.314,2.277,[-.983],'c5c1af')
        b.box(0,0,-.546,7.75,.096,.751,'8e6856',BRICK)
        # Two rectangles, including a framed notice on the original gable.
        for s in [-1,1]:
            b.box(1.065*s,-.057,1.792,.862,.119,.993,'474448')
            b.front(1.065*s,-.125,1.845,.771,.871,'e9e6d7' if s<0 else '685d57')
    # Meeting room, ancillary rooms and a small covered entrance.
    annex(b,12.123,9.333,13.971,7.828,3.071)
    annex(b,1.387,8.78,9.686,5.48,3.109)
    for x in [9.62,11.65,13.68,15.71]:
        b.window(x,5.42,1.017,1.88,1.51,PAINT,2,2,False)
    b.door(17.813,5.419,.113,1.11,2.136,'e7e4d5')
    with b.at(19.11,9.39,pi/2):
        rain(b,0,-.1,3.09,7.91,[-3.585,3.526],'b8b6a8')
        for u in [1.124,2.66]:b.window(u,0,1.64,1.248,.722,PAINT,2,1,False)
    with b.at(12.116,13.25,pi):
        for u in [-5.369,-3.57,-1.765,.743,3.371,5.225]:
            b.window(u,0,1.491,1.236,.849,PAINT,2,2,False)
    b.box(7.472,4.61,2.478,3.837,1.781,.19,CHALK,base=True)
    b.post(8.98,3.92,-.41,.067,2.921,'7a6b64',7)
    for i in range(2):b.door(6.973+i*.879,5.407,.066,.874,2.157,'476575')


def scout_hut(b):
    annex(b,-15.91,9.71,12.898,6.549,3.292)
    annex(b,-6.379,9.511,6.206,6.151,3.112)
    with b.at(-15.91,6.433):
        for i in range(6):b.window(-5.113+1.915*i,0,1.72,1.237,.748,PAINT,2,1,False)
    b.post(-22.49,6.81,-.49,.062,3.732,'46403d',7)


def upper_windows(b,new=False):
    with b.at(-15.91,12.987,pi):
        for i in range(6):
            b.window(-4.90+2.033*i,0,1.299 if new else 1.929,1.293,1.304 if new else .673,PAINT,2,1,False,'556b70')
        rain(b,0,-.166,3.259,12.965,[-6.231,6.26],SHADOW)
    with b.at(-22.365,9.711,-pi/2):
        if new:
            b.window(-.492,0,1.21,2.168,1.284,PAINT,3,2,False)
            b.door(1.893,0,.167,1.116,2.066,'efe7ce')
        else:b.door(-1.494,0,.297,1.091,2.134,'a29883')


def stenner(b):
    annex(b,-1.845,13.09,12.635,5.772,3.522)
    with b.at(-1.845,15.978,pi):
        for x in [-4.41,-1.404,1.314,3.981]:b.window(x,0,1.112,2.213,1.447,PAINT,3,2,False)
        rain(b,0,-.146,3.532,12.754,[5.988,-6.033],SHADOW)
    with b.at(-8.164,14.4,-pi/2):
        b.window(0,0,1.3,1.725,1.33,PAINT,2,2,False)


def light(b,x,y,height=3.828,base=.204):
    b.box(x,y-.051,base,.948,.175,height,'45403c')
    b.front(x,y-.149,base+.051,.849,height-.103,'3f545e',GLASS)
    for f in [.21,.735,.91]:
        b.box(x,y-.167,base+height*f,.918,.076,.055,'a49e8f')
    for s in [-1,1]:
        b.box(x+.497*s,y-.058,.057,.076,.282,4.026,'514d46')


def new_lights(b):
    # Additional tall lights date to 1985. Four positions on the sloping
    # east walls, seen from the side car park in K26.
    for i in range(4):
        u=3.899+.168*i
        with b.at(CENTRE+u-.224,-8.716+3.536+2.514*i,pi/2+.206):
            light(b,0,0,3.164,.384)
    for i in range(3):
        b.post(6.541+i*.555,-4.141+i*2.514,-.115,.442,1.427,'4b6238',9,.278)
        b.post(6.541+i*.555,-4.141+i*2.514,1.312,.278,.352,'5a7338',9,.085)
    # A white sign panel below the retained gable.
    b.box(CENTRE,-8.821,1.702,4.117,.105,1.821,PAINT)
    lettering(b,'CHRIST CHURCH',CENTRE,-8.891,3.091,3.359,.237,'404861')
    b.box(CENTRE,-8.938,1.896,1.308,.13,.559,'883540')
    lettering(b,'METHODIST · URC',CENTRE,-9.024,2.15,1.094,.112,'f5e8d0')
    b.box(CENTRE,-8.921,3.526,.129,.105,.684,'836661')
    b.box(CENTRE,-8.928,3.96,.449,.115,.103,'836661')


def worship(b):
    # The steel frame in K28. The design drawing gives five openings in
    # each of the two long elevations. K19 gives the usable 13 m square.
    with b.at(-15.44,-3.17):
        b.box(0,0,-1.126,13.694,13.694,1.199,'796359',BRICK)
        b.box(0,0,.052,13.601,13.601,4.217,'e9e7df')
        b.hip(0,0,4.454,13.738,13.738,3.657,ROOF,1,PAINT,'39383b',tex=TILE,over=.281)
        for j in range(4):
            with b.at(0,0,j*pi/2):
                for i in range(1,11):
                    b.box(-6.805+i*1.238,-6.815,.089,.021,.034,4.206,'bebfb7')
                rain(b,0,-7.149,4.46,14.321,[-6.608,6.608],SHADOW)
                if j<2:
                    for x in [-4.244,-2.127,0,2.127,4.244]:light(b,x,-6.834)
                else:
                    for x in [-3.328,-1.11,1.11,3.328]:light(b,x,-6.834,2.753,1.081)
        # Low corner projection shares the roof slope on its two sides.
        b.box(-5.976,-5.976,-1.1,4.184,4.184,4.901,'8b422e',BRICK)
        b.box(-5.993,-5.993,3.612,4.476,4.476,.234,'484745')
        for side in [0,-1]:
            with b.at(0,0,-pi/2 if side else 0):
                x=-4.197 if not side else 4.197
                b.box(x,-8.088,.144,.842,.15,3.495,SHADOW)
                b.front(x,-8.174,.192,.741,3.379,'566a77',GLASS)
                b.post(x+(.579 if side else -.579),-8.112,-.55,.067,4.283,SHADOW,6)
        b.box(0,0,7.801,.287,.287,.59,'b0a976')
        b.box(0,0,8.268,.128,.126,1.551,'564a36')
        for j in [0,1]:
            with b.at(0,0,pi/2*j):
                b.box(0,0,9.16,.942,.126,.133,'63543c')
    # Vestry on the west. Low front reveals and short windows show in
    # the photographs taken when the last roof tiles were still missing.
    annex(b,-23.76,-1.76,3.161,7.391,3.106)
    with b.at(-25.342,-1.76,-pi/2):
        for j in range(5):
            b.window(-2.406+j*1.047,0,1.445,.602,1.174,SHADOW,1,1,False)
        rain(b,0,-.112,3.104,7.597,[3.525],SHADOW)
    b.door(-23.981,-5.46,.167,1.108,2.237,'4c4540')
    annex(b,-15.335,4.941,12.917,3.069,3.113)
    # The entrance is set well back from the two street gables.
    annex(b,-5.32,.788,6.657,11.878,2.978)
    b.box(-5.242,-5.568,2.512,6.705,1.622,.207,'f5ecde',base=True)
    for x in [-6.534,-5.414]:
        b.door(x,-5.197,.112,1.107,2.278,'a1372d')
    for x in [-7.916,-4.076]:
        b.window(x,-5.167,.922,1.213,1.41,'d0c8b6',1,2,False)
        b.post(x,-6.102,-.24,.069,2.811,CHALK,7)
    with b.at(-8.617,-8.02,pi/2):
        b.box(0,-.082,1.768,1.532,.132,.598,PAINT)
        lettering(b,'CHURCH',0,-.158,2.161,1.093,.148,'274767')
        lettering(b,'ENTRANCE',0,-.158,1.953,1.27,.152,'274767')


def coloured(b):
    # The accounts differ between 1985 and 1986. Use the dedication
    # as the first firm snapshot, with the change visible on BOTH faces.
    with b.at(-15.44,-3.17):
        for side in [0,1]:
            with b.at(0,0,-side*pi/2):
                x=-4.197 if not side else 4.197
                grass=['516828','689a57','c59632','325853','f1c654','ddbe25']
                town=['32395a','c17746','662c36','58617a','398899','b3916a']
                for i in range(20):
                    colours=(grass if not side else town) if i<10 else (
                        ['408392','76a3b3','5ab2b3','b2d2e4'] if i<14 or i>17 else
                        [['c75c46'],['d9b82e'],['4f8c4a'],['4267b7']][i-14])
                    for j in range(3):
                        x0=x+j*.241-.362
                        dz=.162*i+.245
                        pts=[(x0+.007,-8.191,dz),(x0+.24,-8.191,dz),
                             (x0+.24,-8.191,dz+.148),(x0+.007,-8.191,dz+.148)]
                        b.face(pts,b.rand.choice(colours),GLASS)


def symbols(b):
    # The five new lights and pale frames in the later view.
    with b.at(-15.44,-3.17):
        for i,x in enumerate([-4.244,-2.127,0,2.127,4.244]):
            for s in [-1,1]:
                b.box(x+.488*s,-7.017,.142,.098,.105,3.927,'d8d7cc')
            for z in [.151,.941,2.97,3.751,4]:
                b.box(x,-7.017,z,1.01,.112,.066,'dedcd3')
            b.box(x,-6.991,.167,.894,.069,.746,'e3e0dd')
            b.box(x,-6.997,2.984,.876,.071,.729,'f5f3e3')
            # Small symbols for the five opening lights. These original
            # silhouettes refer to the subjects in K20. The internal
            # linework and palette of the real windows are not reproduced.
            def shape(colour,*points):
                area=sum(u*q-v*p for (u,v),(p,q) in zip(points,points[1:]+points[:1]))
                b.face([(x+u,-7.062,3.361+v) for u,v in points][::1 if area>0 else -1],colour)
            blue='267988'
            if i==0:
                shape(blue,(-.371,0),(-.147,.139),(.096,.134),(.203,0),(.07,-.121),(-.171,-.136))
                shape(blue,(.172,0),(.325,.113),(.325,-.112))
                b.front(x-.23,-7.067,3.368,.048,.046,WHITE)
            elif i==1:
                shape('8a623c',(.056,-.111),(.129,.004),(.298,.024),(.379,-.058),(.24,-.132))
                shape('6594a2',(-.31,.131),(-.044,.131),(-.101,.034),(-.241,.035))
                b.front(x-.175,-7.069,3.224,.044,.189,blue)
                b.front(x-.174,-7.071,3.189,.183,.036,blue)
                b.front(x-.179,-7.067,3.478,.209,.036,'b14435')
            elif i==2:
                for p in (-.089,.071):
                    shape('936444',(p,-.185),(p-.06,-.02),(p-.048,.241),(p+.055,.041),(p+.07,-.188))
            elif i==3:
                b.front(x,-7.051,3.113,.602,.494,'4eafbf')
                shape('e8ecec',(-.248,.022),(-.114,.052),(.111,.231),(.082,.021),(.244,-.145),(-.047,-.084))
                b.front(x-.244,-7.074,3.402,.079,.032,'668141')
            else:
                shape('784838',(-.334,-.154),(-.273,.11),(-.023,.073),(0,-.186))
                shape('a76848',(.334,-.154),(.274,.108),(.021,.079),(0,-.183))
                b.front(x-.194,-7.069,3.45,.073,.113,'664435')
                b.front(x-.195,-7.069,3.57,.043,.074,'edb33f')
