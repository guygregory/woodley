"""Woodley County Secondary, later Rivermead, in a single local reference frame.

The long frontage is north. M10/M13 fix the early outline. D80–84 and
S11–13 give the before/after south elevations, courts and later roof.
Ridge and parapet heights guided by the last-return surface (D61).
The older fenestration and the small finishes remain interpretations.
"""
from detail import *

WALL='9e5941'
BASE='704332'
TILE_RED='644539'
FRAME='ede8d9'
FLAT='878680'
CAST='393835'

def range_roof(b,x,y,w,d,z,top,roof=TILE_RED,hip=1,over=.19,wall=WALL):
    b.box(x,y,-.86,w,d,z+.85,wall,BRICK,top=False)
    b.box(x,y,-.39,w+.064,d+.064,.81,shade(wall,.72),BRICK,top=False)
    b.box(x,y,z-.33,w+.099,d+.099,.103,shade(wall,1.07))
    b.hip(x,y,z,w,d,top-z,roof,hip,over=over,trim=CAST)
    with b.at(x,y,pi/2 if d>w else 0):
        ridge(b,0,0,top,max(w,d)+2*over-hip*(min(w,d)+2*over),shade(roof,1.21))

def low(b,x,y,w,d,z=2.95):
    b.box(x,y,-.83,w,d,z+.76,WALL,BRICK,top=False)
    b.box(x,y,z-.17,w+.16,d+.16,.21,'57524d',top=FLAT)
    for j in [-1,1]:
        b.box(x,y+j*d/2,z+.033,w+.13,.13,.07,'b9b2a5')
        b.box(x+j*w/2,y,z+.032,.13,d,.07,'b9b2a5')

def light(b,x,y,width=1.34,depth=1.27,z=3.01):
    b.box(x,y,z,width,depth,.182,'dfd8c6')
    b.box(x,y,z+.183,width-.13,depth-.13,.056,'859da1',GLASS)
    b.flat(x,y,z+.241,width-.13,depth-.13,'7f979b',GLASS)
    for s in (-1,1):
        b.beam((x-width*.441,y-s*depth*.444,z+.25),(x+width*.441,y+s*depth*.444,z+.25),.04,'d2ccc4')

def bay(b,x,w=1.54,h=2.19,sill=.842,n=4,m=1,door=False,blinds=False):
    z=.046 if door else sill
    if door:h+=sill-z
    lintel=z+h
    b.front(x,-.017,z-.03,w+.098,h+.086,'4b3730')
    b.box(x,-.049,z,w,.087,h,FRAME)
    glass=shade('536e78',b.rand.uniform(.81,1.09))
    b.front(x,-.101,z+.067,w-.134,h-.134,glass,GLASS)
    reveal(b,x,-.107,z,w,h,FRAME,.038)
    if blinds:
        # Vary the fall of the existing blinds by bay, held between dates.
        y0=z+h*(.49+.092*cos(x*4.16))
        b.front(x,-.104,y0,w-.15,lintel-y0-.071,b.rand.choice(['aec1ba','9eaaa7','aeb5b6']))
        b.front(x,-.106,y0-.019,w-.13,.042,'dbdace')
        b.front(x,-.109,y0-.039,w-.15,.019,'454a49')
    for j in range(1,m):
        b.box(x+(j/m-.5)*w,-.116,z+.043,.061,.031,h-.086,FRAME)
    for j in range(1,n):
        b.box(x,-.115,z+j/n*h,w-.06,.036,.052,FRAME)
        b.front(x,-.135,z+j/n*h-.018,w-.12,.017,'424b45')
    if door:
        for sign in (-1,1):
            b.box(x+sign*.101,-.166,1.01,.036,.068,.279,'d6c49e')
        b.box(x,-.215,-.3,w+.33,.62,.38,STONE)
    else:
        b.box(x,-.108,z-.073,w+.147,.255,.084,'cabea7',base=True)
        b.front(x,-.238,z-.062,w+.121,.021,'826c56')
        b.box(x,-.148,lintel-h/n-.036,.155,.046,.032,'7a796f')
    # Dark lintel and a soldier course between the opening and the soffit.
    b.box(x,-.035,lintel+.012,w+.14,.083,.16,'854833',BRICK)
    b.box(x,-.065,lintel+.017,w+.16,.118,.042,'b99875')

def windows(b,x,y,a,offsets,z=3.03,h=2.19,w=1.54,n=4,m=1,door=(),pipes=(),length=0,blinds=False):
    with b.at(x,y,a):
        for i,t in enumerate(offsets):
            bay(b,t,w,h,z-h,n,2 if i in door else m,i in door,blinds and i not in door)
        if length:rain(b,0,0,z+.43,length,pipes,CAST)

def paired(b,x,y,a,width=1.47):
    with b.at(x,y,a):
        bay(b,0,width,2.14,.68,3,2,True)
        b.box(0,-.41,-.47,width+.54,.97,.54,STONE)

def north(b):
    # Distinct roofs on either side of the chimney. S11 figures 1 & 4
    # show the low western eaves rising through the middle range.
    range_roof(b,-27.14,19.25,29.86,5.87,2.64,5.13,'64473b',.94)
    range_roof(b,-39.19,17.66,5.77,8.89,2.65,5.06,'624537')
    range_roof(b,-.23,19.88,24.49,8.22,3.67,7.08,'644b40')
    range_roof(b,22,20.12,25.61,6.59,4.18,7.04,'6c4c40')
    range_roof(b,38.23,19.92,7.43,5.84,2.69,4.99,'68433a')
    range_roof(b,39.11,18.5,5.8,8.39,2.72,4.97,'614338')
    # The northern strip from the footway. Closely spaced high lights
    # on the low portion and taller panes on the right.
    windows(b,-27.11,22.185,pi,[-13.23,-11.36,-9.7,-7.7,-6.01,-3.84,-1.63,.57,2.8,5.19,7.36,9.11,11.83],
            2.19,1.21,1.14,2,1,(0,),(-12.31,-5.02,4.05,10.47),29.98)
    windows(b,-39.19,13.215,0,[-1.25,1.18],2.16,1.09,1.38,2,1,(1,),(-2.43,),5.76)
    windows(b,-31.73,16.315,0,[-3.18,-1.08,1.06,3.17],2.15,1.1,1.16,2,1,(),(3.96,),9.28)
    windows(b,-42.075,17.66,-pi/2,[-1.29],2.22,.87,1.35,1,2,(),(-3.96,3.86),8.83)
    windows(b,-.23,23.99,pi,[-10.17,-7.72,-5.77,-1.66,.42,2.63,5.56,8.18,10.32],
            3.18,1.97,1.42,3,2,(6,),(-10.99,-3.46,7.01),24.42)
    windows(b,23.43,23.415,pi,[-9.06,-6.82,-4.85,-2.88,-.86,1.12,3.36,5.8,8.1],3.69,2.21,1.37,4,1,(8,),(-10.36,-1.91,4.52),22.7)
    windows(b,38.3,22.84,pi,[-2,0,2.08],2.25,1.28,1.16,2,1,(),(-2.98,),7.36)
    windows(b,39.11,14.305,0,[-1.3,1.26],2.26,1.63,1.53,2,2,(0,),(-2.45,),5.77)
    windows(b,42.01,18.5,pi/2,[-2,0,2],2.26,1.24,1.16,2,1,(),(3.24,),8.34)
    windows(b,33.1,16.825,0,[-1.87,.04,1.95],3.61,1.92,1.29,3,2,(0,),(-2.83,),6.22)
    # The tall square stack with a perforated head appears above the
    # lower wing. The small additional vents are estimated.
    for x,y,w,h in [(-12.41,20.41,1.16,8.47),(33.35,19.82,.59,7.74),(8.63,20.64,.59,7.71)]:
        b.box(x,y,3.86,w,.88*w,h-3.86,'884f3c',BRICK)
        b.box(x,y,h-.47,1.09*w,.96*w,.12,'693928')
        b.box(x,y,h-.078,w+.1,.88*w+.13,.127,'b6a68d')
        for a in range(4):
            with b.at(x,y,a*pi*.5):
                for i in [-1,0,1]:b.front(i*w*.263,-w*(.441 if a%2==0 else .501),h-.337,w*.121,.162,'2a2622')
    # Modest lean-to over the north doorway (no free-standing portico).
    with b.at(-5.79,23.99,pi):
        b.box(0,-.47,3.073,2.64,1.09,.112,'61544b',base=True)
        for s in (-1,1):b.beam((s*1.05,0,2.42),(s*1.05,-.87,3.054),.079,IRON)

def great_hall(b):
    range_roof(b,.2,2.24,10.39,22.93,5.16,9.25,'694637',1.05)
    for s in (-1,1):
        with b.at(.2+s*5.195,2.24,s*pi*.5):
            for i in range(6):
                x=(i-2.5)*2.98
                bay(b,x,1.47,3.37,.824,4,2,i==(2 if s==1 else 1))
                if i<5:
                    b.box(x+1.486,-.089,.03,.378,.199,4.47,WALL,BRICK)
            rain(b,0,-.04,5.16,21.6,(-8.89,-2.51,5.46,8.94),CAST)
            b.box(0,-.113,4.47,19.5,.236,.137,'764636',BRICK)
    range_roof(b,.14,14.24,4.32,11.01,4.53,6.58,'674337')
    # Flat-roofed corridor links at each end of the hall. The narrow
    # chain of five lights below the hip is readable from the field.
    low(b,.17,-10.07,12.84,2.31,2.94)
    low(b,.1,14.24,10.61,2.45,2.94)
    for j in range(6):light(b,-4.83+2*j,-10.21,1.59,1.07)

def courts(b):
    for s in (-1,1):
        east=s>0
        x=11.38 if east else -11.15
        low(b,x,-7.91,11.59,5.74)
        low(b,x,13.23,11.72,6.52)
        xside=19.22 if east else -18.94
        low(b,xside,2.27,4.9,26.99,2.965)
        for j in (-1,1):
            with b.at(x,9.97 if j==1 else -5.04,0 if j==1 else pi):
                for i,u in enumerate([-4.3,-2.13,0,2.19,4.28]):
                    bay(b,u,1.14 if i<2 else 1.46,1.46,1.035,2,2,i==4)
                rain(b,0,0,2.95,11.64,(-5.41,3.23),CAST)
                for i in range(4):light(b,-4.47+i*2.79,4.88,1.38,1.43)
        windows(b,16.77 if east else -16.49,2.41,-s*pi*.5,[-6,-3.48,-1.48,.5,2.48,4.48,6.42],2.49,1.45,1.32,2,2,(0,),(5.42,-4.38),14.89)
        if not east:
            for y in (7.15,11.58):light(b,-19.68,y,2.11,1.24)


def classrooms(b):
    # The side doors and the small projecting ends frame the two later
    # extensions. Retain these fixed even when the inner rooms change.
    range_roof(b,-24.08,1.31,5.72,31.49,2.79,5.32,'644135',1)
    range_roof(b,25.75,-1.89,8.37,34.65,3.46,6.64,'63453b',1.01)
    range_roof(b,-24.82,-14.39,8.74,10.34,3.42,6.37,'644436',1.06)
    range_roof(b,25.03,-14.28,9.71,10.13,3.44,6.53,'664435',1.04)
    range_roof(b,-.15,-13.88,50.99,6.26,3.416,6.42,'68483d',.19)
    windows(b,-26.94,2.81,-pi/2,[-10.55,-8.39,-6.34,-4.27,.68,2.81,4.8,7.93,10.36],
            2.36,1.36,1.37,2,2,(),(1.82,-9.63,6.23),24.29)
    windows(b,29.935,1.17,pi/2,[-10.48,-8.42,-6.38,-4.31,-1.83,.32,2.45,4.59,6.65,8.75,10.78],
            3.05,2.21,1.53,4,1,(5,),(-11.51,-5.24,3.63,9.82),24.71)
    windows(b,-29.19,-14.39,-pi/2,[-3.05,-1,1,3.04],2.98,2.06,1.43,4,1,(),(-4.59,4.58),10.34)
    windows(b,-24.82,-19.56,0,[-2.26,-.06,2.21],3,2.19,1.42,4,1,(1,),(-3.27,3.27),8.74)
    windows(b,25.03,-19.345,0,[-2.13,.12,2.11],3.01,2.16,1.38,4,1,(1,),(-4.35,3.34),9.71)
    windows(b,29.885,-14.28,pi/2,[-3.12,-1.05,1.02,3.1],3,2.15,1.41,4,1,(),(-3.98,4.03),10.13)
    # The western entrance, identified in the 2000 project plan D80.
    with b.at(-26.95,4.99,-pi/2):
        paired(b,0,0,0,1.93)
        with b.at(0,-1.21,pi/2):
            b.hip(0,0,2.704,2.9,3.82,1.25,'64463c',0,loft=WALL,along_x=True)
        # Gable faces out over the court, supported on two brick piers.
        for s in (-1,1):
            b.box(s*1.42,-2.23,-.31,.35,.38,2.98,BASE,BRICK)
            b.box(s*1.42,-2.23,2.5,.49,.5,.21,SILL)
            b.beam((s*1.42,-2.23,2.08),(s*.78,-2.23,2.65),.115,WOOD)
        b.box(0,-1.24,-.32,3.49,2.72,.42,STONE)
        b.box(0,-2.71,-.34,3.62,.4,.38,'beb19c')


def centre(b):
    # The stepped parapet is in the EXISTING views of D80 and D81.
    # Do not assign it to the extensions. It stays when the rooms move.
    range_roof(b,.23,-15.07,11.58,6.69,4.14,7.13,'69483a',.96)
    for w,z,h in [(11.98,3.73,.745),(6.53,4.45,.33),(2.43,4.72,.381)]:
        b.box(.23,-18.462,z,w,.479,h,'884933',BRICK)
        b.box(.23,-18.503,z+h-.112,w+.143,.574,.116,'b49165')
        b.box(.23,-18.551,z+h-.033,w+.203,.58,.043,'ceb48d')
    b.box(.23,-18.699,3.572,11.848,.09,.118,'bb9874')
    with b.at(.23,-18.42):
        for x,w in [(-4.36,1.03),(-1.96,1.82),(.64,1.82),(3.95,.99)]:
            bay(b,x,w,2.26,.89,4,1 if w<1.3 else 2)
        b.post(-2.9,-.117,-.24,.069,4.07,CAST)
        b.post(4.97,-.117,-.24,.066,4.07,CAST)

def school(b):
    north(b)
    great_hall(b)
    classrooms(b)
    courts(b)
    centre(b)

def before(b):
    # Existing elevations give the distribution of windows and paired
    # doors before both southward projections (2000 and 2001).
    for s,x in [(-1,-13.11),(1,13.06)]:
        range_roof(b,x,-14.73,14.63,6.73,3.439,6.335,'68473b',.68)
        for i,u in enumerate((-5.82,-3.473,-1.15,1.15,3.473,5.82)):
            with b.at(x+s*u,-18.095):
                bay(b,0,1.58 if i in (1,4) else 1.64,2.145,.896,4,2 if i in (1,4) else 1,i in (1,4))
        with b.at(x,-18.095):rain(b,0,0,3.424,14.65,(-6.92,.09,6.91),CAST)

def capped(b,x,y,w,d,h,X,Y,W,D,H,colour,metal):
    b.box(x,y,-.89,w,d,h+.93,WALL,BRICK,top=False)
    b.box(x,y,-.65,w+.087,d+.087,1.087,'744333',BRICK,top=False)
    b.box(x,y,h-.054,w+.42,d+.42,.165,'463932',base=True,top=False)
    foot=[(*p,h+.11) for p in rectangle(x,y,w+.42,d+.42)]
    cap=[(*p,H) for p in rectangle(X,Y,W,D)]
    for j,a in enumerate(foot):
        i=(j+1)%4
        b.face([a,foot[i],cap[i],cap[j]],colour,TILE)
        b.beam(a,cap[j],.126,shade(colour,1.23))
    b.box(X,Y,H-.041,W+.093,D+.093,.112,metal)
    n=round(W/.91)
    for i in range(n+1):b.box(X-W/2+W*i/n,Y,H+.055,.057,D,.074,shade(metal,.72))

def extensions(b):
    # Both projections are on the 2005 context drawing D82.
    capped(b,-10.94,-20.49,11.25,12.87,3.13,-10.94,-19.96,4.92,7.09,6.09,'654638','8a8982')
    capped(b,14.46,-17.47,16.26,7.96,3.65,14.46,-16.3,10.23,3.21,6.58,'724e40','a7aaac')
    low(b,-18.18,-16.05,3.54,4.87,3.07)
    windows(b,-18.18,-18.485,0,[-.21],2.66,1.85,1.57,4,1,(0,),(-1.58,),3.47)
    windows(b,-10.94,-26.925,0,[-3.81,-1.275,1.275,3.81],2.72,2.05,1.72,4,1,(),(-5.2,5.2),11.27,True)
    windows(b,-16.565,-22.57,-pi/2,[-2.68,.09,2.77],2.71,2.06,1.52,4,1,(),(-3.88,),8.84,True)
    windows(b,-5.315,-24.76,pi/2,[-.92,1.08],2.71,1.99,1.33,3,1,(),(-1.92,),4.13)
    # Link visible between the tall parapet and the larger projection.
    low(b,-4.38,-20.53,1.96,4.61,3.06)
    with b.at(-4.38,-22.835):bay(b,0,1.41,2.12,.62,3,2,True)
    for i in range(9):b.box(-5.17+i*.209,-20.54,3.119,.041,4.52,.039,IRON)
    for i in range(6):
        x=7.879+i*2.63
        with b.at(x,-21.45):
            if i in (1,4):
                b.box(0,-.071,.47,1.56,.148,2.77,'6d4131',TIMBER)
                b.front(0,-.167,1.35,1.32,1.71,'4a5965',GLASS)
                b.front(0,-.183,2.71,1.49,.052,FRAME)
                b.front(0,-.183,.807,.052,2.277,FRAME)
                b.box(.129,-.223,1.419,.034,.036,.324,'d8cfb5')
            else:bay(b,0,1.74,2.15,1.045,4,1,False,True)
    with b.at(14.46,-21.45):
        rain(b,0,0,3.65,16.27,(-7.76,7.72),CAST)
    # Field-side landing, return stair and yellow rails, S02/S44.
    b.box(15.45,-22.216,-.39,7.77,1.497,.898,'807267',BRICK,top='a0967d')
    for i in range(3):b.box(18.4,-22.95-i*.36,-.36,1.88,.63,.81-i*.16,STONE)
    for i in range(3):
        b.flat(18.4,-23.21-i*.36,.453-i*.16,1.86,.065,'c9c0a7')
        b.front(18.4,-23.27-i*.36,.412-i*.16,1.86,.03,'63594e')
    for x in [13.72,15.57,17.43,19.36]:
        for y in [-21.58,-22.946]:b.post(x,y,0,.048,1.52,'ebaf28')
    for z in [1,1.49]:
        b.box(15.58,-22.946,z,3.77,.064,.065,'e9b431')
        for x in [17.43,19.36]:
            b.box(x,-22.29,z,.067,1.47,.067,'e9b431')
            b.beam((x,-22.95,z),(x,-24.03,z-.51),.067,'e9b431')
            b.post(x,-24.02,-.31,.049,1.32,'e9b431')
    for i in range(3):b.box(10.48,-21.74-i*.419,-.38,2.06,.79,.89-i*.18,STONE)

def small_hall(b):
    # The 2000 plan already fills the northern half of the old west court.
    low(b,-11.03,8.63,11.76,9.71,4.54)
    b.box(-11,9.59,4.24,14.92,9.68,.368,'685248',BRICK,top='8a8986')
    with b.at(-11.03,3.775):
        # S13 elevation A. Transom and clerestory across the bay.
        for j in range(5):
            u=(j-2)*2.252
            bay(b,u,1.803,2.68,.63,3,2,j==0)
            bay(b,u,1.786,.728,3.458,1,3)
            b.box(u+1.04,-.113,.13,.238,.24,4.19,'8d523e',BRICK)
        rain(b,0,0,4.57,11.81,(-5.47,5.5),CAST)
    for i in range(4):
        b.box(-19.78+i*.62,9.78,3.06,.286,7.83,.24,'a8a59d')

def lantern(b):
    # D82 marks a six-metre square project in the east court. S44
    # actually shows a pitched glazed roof. Follow the latter.
    low(b,13.39,-2.14,6.92,5.86,3.09)
    windows(b,9.93,-2.14,-pi/2,[-1.82,0,1.82],2.67,2.05,1.56,3,2,(0,),(-2.72,),5.8)
    windows(b,13.39,.79,pi,[-2.58,-.86,.86,2.58],2.65,2.13,1.42,3,2,(0,),(-3.21,),6.85)
    b.box(13.39,-2.14,3.17,7.04,5.92,.11,'dfdfdb')
    b.hip(13.39,-2.14,3.28,6.97,5.83,.88,'8194a3',1,trim='e9e8e2',tex=GLASS,over=.04)
    for i in range(-2,3):
        for s in (-1,1):
            b.beam((13.39+i*.284,-2.14,4.185),(13.39+i*1.726,-2.14+2.93*s,3.32),.077,WHITE)
            if abs(i)==2:
                for j in range(-1,2):
                    b.beam((13.39+i*.284,-2.14,4.184),(13.39+i*1.756,-2.14+j*1.466,3.321),.078,WHITE)
    b.box(13.39,-2.14,4.151,1.23,.105,.081,WHITE)

def solar(b):
    def array(x,y,n,k,z,w=1.71,d=1.024):
        for i in range(n):
            for j in range(k):
                X,Y=x+i*(w+.066),y+j*(d+.048)
                b.box(X,Y,z-.136,w,d,.135,'c5c6c1')
                b.box(X,Y,z-.001,w-.087,d-.064,.037,'354661')
                b.flat(X,Y,z+.04,.024,d-.06,'8b979e')
                b.flat(X,Y,z+.04,w-.086,.024,'6d7887')
                for s in [-1,1]:
                    b.flat(X+s*(w*.5-.038),Y,z+.041,.022,d-.04,'bfcbd0')
                    for u in [.117,.237,.354]:
                        b.flat(X+s*w*u,Y,z+.041,.009,d-.077,'647792')
        for a in [-.33,.33]:
            b.box(x+(w+.066)*(n-1)*.5,y+a*d,z-.201,(w+.066)*n-.03,.063,.079,'525357')
    array(-17.26,5.59,7,8,4.812)
    array(-20.21,-9.42,1,13,3.372,1.88)
    array(-18.89,-7.95,1,11,3.365,.722)
    array(-17,-8.72,8,2,3.401,1.45)
    array(6.79,12.03,8,2,3.392)
    array(18.45,-9.33,1,20,3.401,.966)
    array(20.06,-9.33,1,20,3.408)
    array(7.76,-8.98,6,2,3.387)
    # Guard rail seen behind the coping in S11.
    for i in range(6):
        b.post(-16.63,-4.81+i*1.586,3.015,.037,1.019,'aaa99e',6)
    for h in (3.5,4.02):b.box(-16.63,-.86,h,.061,8.09,.061,'afaea9')


def courtyard_garden(b):
    # Facing the tall hall windows in S11 fig. 5. The dark stones
    # contrast with patches of green. Avoid tracing temporary clutter.
    planter(b,-6.78,-1.99,-.068,1.41,4.98,False)
    planter(b,-9.89,-4.09,-.069,3.76,.83,False,1610)
    for i in range(8):
        for j in range(3):
            b.box(-7.92-(i+.5)*.607,-1.21+j*.612,-.137,.59,.598,.21,'9c917b')
    # East court and railings looking into the conservatory.
    planter(b,14.2,8.98,-.13,3.87,.72,False,57)
    b.box(11.03,5.26,-.29,8.27,5.38,.381,'7d9747')
    b.box(-13.94,.72,-.38,4.61,5.22,.451,'81994a')
    for x in [7.09,15.05]:
        for y in [3.58,6.09]:b.box(x,y,-.32,.147,.148,.78,'685741',TIMBER)
        for j in range(3):b.box(x+.139*(j-1),4.82,.446,.116,3.01,.104,'ae885e',TIMBER)

def gate(b):
    # S11 figs. 1 and 4. Hooped pedestrian gates across the NW corner.
    steel='9ba4a6'
    for x in (-5.84,-3.33,-1.85,.197,2.38,5.83):
        b.box(x,0,-.34,.099,.102,2.38,steel)
        b.box(x,0,1.99,.132,.14,.079,'788284')
    for z in (.09,1.63):b.box(0,0,z,11.7,.077,.073,steel)
    for i in range(47):
        x=(i-23)*.248
        for s in [-1,1]:b.box(x+s*.102,0,.07,.027,.035,1.677,steel)
        for j in range(5):
            a=pi*j/5
            c=pi*(j+1)/5
            b.beam((x+.102*cos(a),0,1.741+.102*sin(a)),(x+.102*cos(c),0,1.741+.102*sin(c)),.029,steel)
    for x in (-2.41,1.11):
        b.box(x,.024,.972,.59,.059,.471,'bb3836')
        for i in range(3):b.box(x,.06,1.05+.089*i,.376,.021,.028,'f7f2d9')
    # A small colourful panel seen on the brick wall. Use colour bars,
    # no text or branding copied from school signs.
    with b.at(5.82,-1.89,-pi/2):
        b.box(0,0,.76,2.32,.203,1.17,'39695a')
        b.front(0,-.114,.824,2.17,1.05,'679ba5')
        b.front(0,-.141,.837,2.1,.32,'629658')
        for j,col in enumerate(['b85a48','dea344','e1d562','519767','407286']):
            r=.731-j*.095
            for k in range(12):
                a=pi*k/12
                c=pi*(k+1)/12
                b.beam((cos(a)*r,-.154,1.081+sin(a)*r),(cos(c)*r,-.154,1.081+sin(c)*r),.093,col,.02)

def cycle_shelter(b):
    # Long, light green curved roof at the western edge in the aerial.
    with b.at(0,0,pi/2):
        for j in range(7):
            a=.26+2.621*j/7
            u=.26+2.621*(j+1)/7
            def pt(x,t,r=1.74):return (x,sin(t-pi/2)*r,1.13+cos(t-pi/2)*r)
            b.face([pt(-5.1,a),pt(5.1,a),pt(5.1,u),pt(-5.1,u)],'7f9e68')
            for i in range(5):b.beam(pt((i-2)*2.53,a),pt((i-2)*2.53,u),.068,'537169')
        for x in [-5.1,-2.55,0,2.55,5.1]:
            for s in (-1,1):b.post(x,s*1.68,-.43,.067,2.08,'535e5c',6)
        for i in range(11):
            for y in (-.67,.67):b.post((i-5)*.84,y,-.214,.039,1.122,IRON,6)
            b.box((i-5)*.84,0,.864,.077,1.372,.074,IRON)
