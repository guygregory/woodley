"""Reading Road, Winnersh. Loddon Bridge Farm, later Loddon Stud.

The shallow angle of the older wings comes from M02, M05 and M18.
V16, a 1950 oblique, overrides the older cartography on the V18 sale
plan where they disagree. Interior arrangements and colours unknown.
"""
from masonry import *
from detail import rain,sash
from wetland import form


def house(b):
    # V16 shows a long pale front, dark roof and end stacks.
    b.box(-1.71,-.89,-.76,14.77,9.18,6.03,'e2c69f',BRICK)
    b.hip(-1.71,-.89,5.27,14.77,9.18,3.14,'765040',.69,'d3b994')
    b.box(6.33,1.1,-.61,6.22,5.31,5.54,'d5b78f',BRICK)
    b.hip(6.33,1.1,4.93,6.22,5.31,2.34,'725047')
    for x in [-7.11,3.69]:
        b.stack(x,-1.11,6.86,.68,1.817,2.34)
    for j in range(5):
        x=-1.66+(j-2)*2.984
        for z in [.95,3.35]:
            if j!=2 or z>1:sash(b,x,-5.487,z,1.33,1.35,'ebdfc5',3,4)
            if j<4:sash(b,x,3.731,z,1.196,1.31,CREAM,3,4)
    b.door(-1.66,-5.52,.08,1.11,2.13,'424631')
    b.box(-1.66,-6.01,-.16,2.25,1.27,.248,'8a816f')
    for dx in [-.82,.82]:b.post(-1.66+dx,-6.41,.04,.059,2.34,CREAM)
    b.hip(-1.66,-6.04,2.36,2.11,1.26,.72,'774534')
    rain(b,-1.71,-5.67,5.25,15.14,[-6.86,6.87])
    with b.at(-9.11,0,-pi/2):
        for x in [-1.09,3.08]:
            for z in [.86,3.27]:sash(b,x,0,z,1.35,1.29)
    with b.at(9.48,1,pi/2):
        b.door(0,0,.1,.961,2.11,'424537')
        b.window(.01,0,3.16,1.15,1.09)


def stalls(b,n,pitch=3.76,d=5.62,white=False):
    w=n*pitch
    col='eee5d1' if white else '96563e'
    tile='716052' if white else '703c2b'
    b.box(0,0,-.68,w,d,3.71,col,BRICK)
    b.box(0,0,-.3,w+.09,d+.097,.58,'796555',BRICK)
    b.hip(0,0,3.03,w,d,1.57,tile,0,col,tex=SLATE if white else TILE)
    for j in range(n):
        x=(j-(n-1)*.5)*pitch
        y=-.5*d
        b.front(x-.444,y-.03,.054,1.482,2.49,'302d27')
        for z in [.122,1.323]:
            if z>1 and j%3==1:continue
            b.box(x-.444,y-.061,z,1.321,.093,1.162,'3e4a40' if white else '614335',TIMBER)
            for end in [.161,1.013]:
                b.box(x-.444,y-.122,z+end-.046,1.29,.069,.138,'735942' if not white else '5a6a5a')
                b.box(x-.899,y-.17,z+end,.464,.037,.043,'383b36')
            b.beam((x-.956,y-.139,z+.11),(x+.14,y-.139,z+1.126),.093,'856b51' if not white else '607360')
        b.window(x+.985,y-.01,1.61,.802,.752,CREAM,2,1)
        b.box(x-.444,y-.083,2.624,1.66,.135,.171,'cebfa2')
        b.box(x+.566,y-.287,.17,.411,.452,.469,'756558')
        b.flat(x+.566,y-.287,.65,.372,.419,'3f5141',GLASS)
        # An air vent under the ridge of the far wall.
        b.front(x,-y+.037,2.071,.73,.289,'4d453a')
    rain(b,0,-d/2-.181,3.013,w+.37,[-w*.5+.28,w*.5-.26])
    for i in [0,n//2,n-1]:
        x=(i-(n-1)*.5)*pitch
        b.box(x,0,4.41,.48,.48,.547,'7e7460')
        b.hip(x,0,4.945,.58,.58,.241,'625041',over=.058)


def stable_court(b):
    # Persistent sides of the yard, including the two rows of bays.
    with b.at(-59.89,-27.73,pi/2):stalls(b,9,3.918,6.28)
    with b.at(-5.59,-37.2,-pi/2):stalls(b,8,3.78,5.45)
    with b.at(6.17,-36.52,-pi/2):stalls(b,6,3.747,8.21)
    with b.at(-34.23,-30.48,-pi/2):stalls(b,5,4.09,7.93)
    b.box(4.65,-13,-.664,4.88,5.44,3.218,'71503a',TIMBER)
    b.hip(4.65,-13,2.554,4.88,5.44,1.414,'875342',0,'9f6246')
    b.door(4.65,-15.75,.08,1.83,1.95,'623e2a')


def farm_sheds(b):
    with b.at(-18.21,-52.183,pi):
        stalls(b,6,3.917,5.92)
    with b.at(-28.51,-12.312):
        b.box(0,0,-.817,23.52,4.54,3.774,'8e5237',BRICK)
        b.hip(0,0,2.957,23.52,4.54,2.18,'844935',0,'a05e40')
        for x in [-9.43,-6.28,-3.14,0,3.14,6.28,9.43]:
            b.door(x,-2.29,.14,2.81,2.43,'4c4031')


def stud(b):
    # The long, light wall facing the tracks and the extension up the
    # lane towards the river are both distinguishable in V16.
    with b.at(-17.86,-52.21,pi):stalls(b,6,3.858,5.836,True)
    with b.at(-24.05,-12.06,pi):stalls(b,5,3.875,5.039,True)
    with b.at(-40.84,-31.27,pi/2):
        b.box(0,0,-.619,19.41,5.26,3.41,'e2d6bc',BRICK)
        b.hip(0,0,2.79,19.41,5.26,1.41,'6a5b51',0,'deceaf')
        for j in range(5):b.window((j-2)*3.79,-2.677,1.45,1.876,.872,CREAM,4)
    for x,y in [(-58,3.48),(-57,17.01),(-59.11,66.82)]:
        with b.at(x,y,pi/2):
            b.box(0,0,-.62,5.75,7.47,3.07,'9e8c72',TIMBER)
            b.hip(0,0,2.45,5.75,7.47,1.69,'72534a',0,'6f5b4e')
            b.door(0,-3.77,.101,2.64,2.034,'ab9b7d')
    with b.at(-58.5,77.273,pi/2):stalls(b,3,4.13,7.24,True)


def pheasantry(b):
    # Paired flights. M18 names them but gives no height or covering.
    for s in [-1,1]:
        with b.at(0,s*1.98,pi if s>0 else 0):
            b.box(0,0,-.65,30.51,3.76,2.59,'876443',TIMBER)
            b.hip(0,0,1.94,30.51,3.76,.8,'696255',0,'94755a',tex=SLATE)
            for j in range(10):
                x=(j-4.5)*3.388
                b.box(x,-5.6,-.611,.119,.124,2.673,'736246')
                b.beam((x,-1.89,1.934),(x,-5.6,2.04),.089,'736347')
                if j==9:continue
                b.window(x+1.696,-1.914,.711,1.578,.87,CREAM,3,1)
                b.box(x+1.693,-5.6,2,3.39,.087,.087,WOOD)
                for z in [.2,.64,1.09,1.5]:b.box(x+1.694,-5.61,z,3.389,.026,.032,IRON)


def horse(b):
    # An adult grazing beside the stud. The historic records establish
    # breeding, not a particular horse, coat or position.
    bay='82472a'
    form(b,-.034,0,1.241,.986,.341,.41,bay,14,.061)
    form(b,-.708,0,1.281,.461,.392,.453,bay,13,.018)
    form(b,.629,0,1.245,.372,.356,.448,bay,13,.012)
    form(b,1.054,0,.963,.581,.213,.38,bay,13,-.626)
    form(b,1.221,0,1.096,.496,.143,.146,'352923',12,-.615)
    form(b,1.563,0,.369,.161,.149,.298,bay,12,-.113)
    form(b,1.661,0,.142,.138,.132,.112,'453832',10,-.052)
    form(b,1.627,0,.431,.099,.043,.183,'eee1ca',10,-.127)
    for s in [-1,1]:
        shift=s*.15
        form(b,1.603,.135*s,.465,.032,.024,.033,'261f18',7)
        form(b,1.741,.082*s,.175,.036,.031,.021,'2c241e',8)
        form(b,1.546,.103*s,.672,.043,.049,.109,bay,8,.089)
        form(b,.701+shift,s*.186,1.058,.188,.155,.343,bay,10)
        form(b,-.701+shift,.197*s,1.041,.259,.173,.418,bay,10,.068)
        for x,knee,foot in [(.683+shift,.681+shift,.702+shift*1.713),
                            (-.748+shift,-.956+shift,-.913+shift*1.387)]:
            b.beam((x,.193*s,.978),(knee,.239*s,.462),.131,bay,.144)
            form(b,knee,.239*s,.459,.088,.074,.092,'522d22',8)
            b.beam((knee,.239*s,.492),(foot,.238*s,.122),.092,'372a23',.087)
            form(b,foot+.024,.239*s,.082,.116,.07,.096,'2f2722',9)
    form(b,-1.137,.027,.957,.115,.085,.599,'3a2a1e',10,.285)
    form(b,-1.267,.041,.592,.08,.084,.359,'3e3026',10,.132)
