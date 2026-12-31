"""Shop ranges on Crockhamwell Road. Local origin at the public face.

First phase C06 / M20, surviving screen and rear access D30. West side
from the survey and sections for nos. 81–109 and the old bank block.
Shop displays are illustrative. No present-day tenant list is assumed.
"""
from masonry import *
from detail import rain,sash,panel_door,vent,porch_light
from headley import frontage,fascia
from inn import lettering

BRASS='c7a969'
OAT='c9af82'
SAND='b19263'
PAPER='dfdcd2'
RIM='686662'
PITCH='565550'
CONCRETE='c0bdb0'
AMBER='d3a552'
CORN='bca276'
BRONZE='534941'
COLOUR=['223c51','784740','415d51','c29c63','456479','dbd7c6','724344','254d52','635443','284764']
TRIM=['446669','eedeb4','c79343','344951','333538','4f7249','704c38','a34940','507067']

def bays(widths):
    x=-sum(widths)/2
    for i,w in enumerate(widths):
        yield i,x+w/2,w
        x+=w

def backdoor(b,x,y,hue=TEAL):
    with b.at(x,y,pi):
        b.box(0,-.054,-.12,1.24,.187,2.412,hue)
        b.front(.0,-.151,1.006,.68,.833,'465459',GLASS)
        b.box(.407,-.173,.91,.163,.093,.05,BRASS)
        porch_light(b,.883,0,2.14)

def shop(b,x,w,i,y=0,z=0,h=3.39,sign=None):
    """The façade frame projects from the sill line. Short hanging signs
    sit under the covered walk. Keep displays behind the line of columns."""
    with b.at(x,y,z=z):
        accent=COLOUR[(i+3)%len(COLOUR)]
        trim=TRIM[i%len(TRIM)]
        n=max(3,round((w-.45)/1.25))
        frontage(b,0,0,w-.29,h=h-.76,n=n,door=(n-1 if i%3==1 else n//2 if i%3==2 else 0),
                 bars=trim,paper=i%3!=1)
        fascia(b,0,-.031,h-.805,w-.24,accent,sign or '',PAPER if i%4 else WHITE,.769)
        # Projecting sign, with a recessed inset and two stays.
        if i%3!=1:
            a=w*.31
            b.box(a,-.633,h-.25,.049,1.09,.067,IRON)
            b.box(a,-.745,h-.746,.115,.738,.48,accent,base=True)
            for s in [-1,1]:b.box(a+s*.059,-.741,h-.631,.015,.421,.205,TRIM[(i+2)%9])
        if i%3==0:
            b.box(-w*.27,-.655,-.11,.87,.607,.718,shade(IRON,.78))
            b.box(-w*.27,-.655,.607,.894,.636,.11,trim)
            for j in range(3):
                b.post(-w*.27+(j-1)*.227,-.655,.714,.094,.225,'50733d',6,.155)
        b.box(-w*.5,-.108,-.24,.19,.256,h+.31,PAPER)
        b.box(0,-.239,-.085,w-.25,.692,.147,'988e77')

def parapet(b,x,y,w,d,z,col=RIM):
    b.box(x,y,z-.105,w+.15,d+.14,.137,col,base=True,top='777670')
    for side in [-1,1]:
        b.box(x,y+side*d*.5,z,w+.124,.136,.242,col)
        b.box(x+side*w*.5,y,z,.152,d,.229,col)

def handrail(b,x,y,z,length,col=IRON):
    b.box(x,y,z+.936,length,.067,.058,col)
    b.box(x,y,z+.151,length,.048,.05,col)
    n=math.ceil(length/.53)
    for j in range(n+1):
        b.box(x-length/2+j*length/n,y,z,.026,.035,.954,col)

def head(b,x,w,dep=10.4):
    """Slightly folded three-storey eaves. The renders in C06 show
    the stair end and the penthouse above the perforated panel."""
    b.box(x,dep*.5,3.51,w,dep,5.16,OAT,BRICK,base=True)
    b.hip(x,dep*.5,8.65,w+.014,dep,.86,'74736c',0,OAT,'686257',SLATE,.14,True)
    for s in [-1,1]:
        b.box(x,dep*.5+s*(dep*.5+.109),8.53,w+.27,.22,.183,'d6d2c6')

def patterned(b,x,w,i,y=0):
    panel=['344e73','57544c','33496b','7f634d','4b615c'][(i//2)%5]
    b.box(x,y-.041,3.517,w-.1,.115,4.983,panel)
    b.box(x-w/2,y-.128,3.483,.179,.31,5.084,PAPER)
    for j in range(2):
        h=4.134+j*2.589
        for side in (-1,1):
            centre=x+side*w*.247
            sash(b,centre,y-.114,h,w*.481-.102,1.395,WHITE,3,1,('506774','687988','4f616b')[(i+j+(side+1)//2)%3],None)
            b.front(centre,y-.214,h+1.047,w*.48-.13,.055,PAPER)
        b.box(x,y-.152,h-.094,w-.14,.151,.084,PAPER)
    b.front(x,y-.117,5.688,.029,.872,shade(panel,1.63))

def screen(b,x,w):
    # A gridded screen in front of dark glazing, confirmed before the
    # street closed, seen again on the 2008 and 2023 photographs.
    b.box(x,-.205,3.321,w+.047,.706,.513,PAPER,base=True)
    b.box(x,-.163,3.742,w,.379,4.518,'4d4740')
    b.box(x,-.148,8.121,w+.052,.662,.958,'d6d1bf')
    for s in [-1,1]:
        b.box(x+w*s*.5,-.363,3.596,.174,.524,4.63,PAPER)
    n=round(w/.206)
    for j in range(n+1):
        b.box(x-w/2+j*w/n,-.427,3.788,.066,.146,4.477,'c2b396')
    for j in range(23):
        b.box(x,-.437,3.763+j*.202,w+.103,.18,.071,'cec0a0')
    b.box(x,-.404,3.288,w+.38,1.669,.267,'b6b7ae',base=True)
    for dx in [-w*.34,w*.34]:
        b.post(x+dx,-1.014,-.35,.098,3.654,'5a5853')
    handrail(b,x,-.179,9.066,w-.05)
    b.box(x,5.173,8.62,w-.35,8.475,2.811,SAND,BRICK,base=True)
    b.box(x,5.157,11.311,w+.725,10.216,.276,CONCRETE,base=True,top=RIM)
    for side in [-1,1]:
        with b.at(x,5.173+side*4.239,0 if side<0 else pi):
            for j in range(4):
                sash(b,(j-1.5)*w*.224,0,9.381,w*.201,1.377,PAPER,2,1,'526574',None)
    for i in range(2):
        vent(b,x-2.1+i*3.46,16.62,8.432,2.363,1.018,.822)

def deck(b,x,w,d,z=3.595):
    b.box(x,d+1.182,z-.187,w,2.459,.242,CONCRETE,base=True,top='8e8e82')
    handrail(b,x,d+2.396,z+.04,w)
    for s in [-1,1]:b.box(x+s*w*.44,d+2.02,-.21,.23,.247,z+.1,OAT,BRICK)

def stair(b,x,y,h=3.52,width=1.6):
    """Two half flights and a level landing, for the service side."""
    n=11
    for j in range(2):
        with b.at(x,y+width*(j-.5),pi*j,z=h*j/2):
            for k in range(n):
                b.box(-1.414+.275*k,0,(k+1)*h*.5/n-.203,.32,width-.093,.2,CONCRETE,base=True)
            for s in [-1,1]:
                b.beam((-1.6,s*width*.464,-.16),(1.576,s*width*.464,h*.5-.114),.176,CONCRETE)
                b.beam((-1.6,s*width*.464,.99),(1.576,s*width*.464,h*.5+.974),.045,IRON)
                for k in (0,4,7,10):b.box(-1.449+k*.288,s*width*.464,k*h*.5/n,.031,.035,1.069,IRON)
    b.box(x+2.182,y,h*.5-.22,1.47,width*2.06,.219,CONCRETE,base=True)
    for s in [-1,1]:
        b.box(x+2.514,y+s*width*.872,-.32,.164,.174,h*.5+.23,'8b8a80')
        handrail(b,x+2.244,y+s*width,h*.5,1.248)
    with b.at(x+2.925,y,pi/2):handrail(b,0,0,h*.5,width*2)

def first(b):
    widths=[10.91,6.63,6.94,6.71,6.04,6.15,5.17,5.12]
    width=sum(widths)
    head(b,0,width)
    for i,x,w in bays(widths):
        d=[25.553,18.45,19.52,18.53,24.63,24.63,18.42,18.42][i]
        b.box(x,d/2,-.82,w,d,4.34,SAND,BRICK,top='706f66')
        if i==0:
            # Projecting pub below the pale balcony and gable, D58.
            b.box(x,-1.343,-.804,w,2.726,3.989,SAND,BRICK)
            for s in [-1,1]:
                sash(b,x+s*3.226,-2.716,.871,3.337,1.736,WHITE,4,2,'4f636b')
            panel_door(b,x,-2.718,0,1.944,2.551,'913630',PAPER)
            fascia(b,x,-2.722,2.689,w,'983932','THE CHEQUERS',WHITE,.602)
            handrail(b,x,-2.729,3.312,w-.29)
            for z in (3.295,6.132):
                b.box(x-w*.5,1.513,z,3.726,3.809,.152,PAPER,base=True)
            for dx in [-4.98,-1.55,1.55,4.98]:porch_light(b,x+dx,-2.73,2.35)
        else:shop(b,x,w,i)
        if i in (4,5):
            b.box(x,(d+10.4)/2,3.519,w,d-10.4,4.797,OAT,BRICK)
            for y in [5.931,8.342]:b.box(x,d+.069,y,w,.169,.192,PAPER)
            b.box(x-w/2,d+.04,3.518,.185,.238,4.854,PAPER)
            parapet(b,x,(d+10.4)/2,w,d-10.4,8.39)
        elif i==0:
            b.box(x,-.16,3.491,w,.3,5.041,'d8d4c7')
            for j in range(2):
                for dx in [-3.849,3.76]:
                    sash(b,x+dx,-.313,4+j*2.662,1.91,1.627,PAPER,2,1,'566874',None)
            for k in range(11):b.front(x-1.605+k*.321,-.32,3.617,.037,4.865,'b3afa6')
            with b.at(x-w*.5,5.2,-pi/2):
                for k in range(3):
                    for j in range(2):
                        sash(b,(k-1)*3.55,0,4.194+2.667*j,1.309,1.271,PAPER,2,1)
                frontage(b,-1.15,0,11.432,0,2.693,8,BRONZE,3)
                fascia(b,0,0,2.735,9.751,'554634')
        else:patterned(b,x,w,i)
        if i not in (4,5):
            with b.at(x,10.4,pi):patterned(b,0,w,i+1)
            backdoor(b,x-.32,d)
            if i%2:vent(b,x+.42,d-2.482,3.529,1.186,.836,.79)
    screen(b,10.452,12.186)
    deck(b,-11.137,30.812,10.4)
    deck(b,21.823,9.55,10.4)
    # The two stacked concrete flights are visible beside the projecting
    # service block on the 2023 photograph.
    for j in range(2):
        with b.at(0,0,z=j*2.644+3.531):
            stair(b,18.52,14.787,2.644,1.211)
    for x in [-16,-9,0,17,24]:
        b.post(x,10.831,3.531,.041,6.936,IRON)
        b.box(x,10.831,10.391,.981,.034,.044,IRON)


def printers(b):
    """The second east range bends part-way along the run of units.
    Align the two fronts separately while keeping one common base height."""
    # The triangular return between the differently aligned blocks.
    b.shell([(-.055,-.125),(.055,-.125),(2.136,20.659),(-2.544,20.659)],-.674,4.348,SAND,BRICK,top=PITCH)
    b.shell([(-.081,-.058),(.081,-.058),(.822,7.80),(-.983,7.80)],3.58,5.158,OAT,BRICK,top=PITCH)
    for sec,(sx,sy,a,widths) in enumerate([
        (-14.073,-1.723,-73.02,[7.36,7.11,6.794,7.093]),
        (12.178,-1.248,-85.86,[7.23,8.86,8.37])]):
        with b.at(sx,sy,radians(a+80)):
            w0=sum(widths)
            # Mitred return into the next section at the change in angle.
            head(b,0,w0,7.83)
            for i,x,w in bays(widths):
                d=(26.04 if i==0 else 20.94) if not sec else (20.67 if i==0 else 31.818)
                b.box(x,d*.5,-.86,w,d,4.55,'b59568',BRICK,top='827d73')
                b.box(x,d-.038,3.623,w+.064,.209,.311,CONCRETE)
                b.box(x,-.931,3.11,w,2.01,.489,PAPER,base=True,top='91897b')
                shop(b,x,w,i+5+sec,0,0,3.134)
                if sec and i!=0:
                    # Long first-floor sign band above the old food store.
                    b.box(x,-.127,3.555,w,.285,4.973,'aa8d61',BRICK)
                    for j in range(3):sash(b,x+(j-1)*2.39,-.28,6.824,2.22,1.37,PAPER,2,1)
                    parapet(b,x,19.76,w,24.16,4.67)
                    b.box(x,19.741,3.682,w,24.229,.889,SAND,BRICK)
                elif i%2 or sec:
                    b.box(x,-.047,3.551,w,.108,4.93,SAND,BRICK)
                    b.box(x-w/2,-.094,3.575,.343,.36,4.951,'74593e',BRICK)
                    for j in range(2):
                        for side in [-1,1]:
                            sash(b,x+side*w*.224,-.131,4.213+2.482*j,w*.303,1.286,PAPER,2,1,'485f72')
                else:patterned(b,x,w,2)
                with b.at(x,7.83,pi):
                    for z in (4.091,6.726):
                        for sign in [-1,1]:sash(b,sign*w*.207,0,z,2.09,1.297,PAPER,2,2)
                backdoor(b,x-.71,d)
                if i%2==0:vent(b,x+.791,12.316,4.695 if sec and i else 3.694,1.444,.971)
            for sign in (-1,1):
                with b.at(sign*w0/2,3.815,sign*pi/2):
                    for j in range(2):
                        sash(b,0,0,4.248+2.516*j,1.966,1.199,PAPER,2,1)
            deck(b,0,w0-1.293,7.842,3.727)

def bank(b):
    # South-west corner of the 1966 crossroads, beside the earlier hall.
    b.box(0,0,-.78,12.183,10.723,4.34,'ba926c',BRICK)
    parapet(b,0,0,12.22,10.83,3.699)
    frontage(b,-1.688,-5.38,8.323,0,2.593,6,'463e36',1)
    fascia(b,0,-5.371,2.684,12.146,'3e5449','BANK',PAPER,.781)
    for s in [-1,1]:
        with b.at(s*6.11,0,s*pi/2):
            for i in range(3):sash(b,(i-1)*3.04,0,1.138,2.186,1.619,PAPER,2,2)
    backdoor(b,-1.144,5.392)

def west(b):
    # Shops at the Headley Road end and the deep bank return. Rear wings
    # are staggered and the upper floor stops about half-way down the row.
    widths=[9.42]+[5.569]*9
    for i,x,w in bays(widths):
        d=31.542 if i==0 else 20.824
        off=2.762 if i==0 else .0
        b.box(x,(d+off)/2,-.765,w,d-off,4.44,SAND,BRICK,top='777267')
        if i==0:
            b.box(x,d-.268,3.605,w,.371,.418,RIM)
            b.box(x,18.844,3.663,w,17.111,3.524,'b59975',BRICK)
            b.hip(x,18.844,7.097,w,17.111,.724,RIM,tex=SLATE)
            with b.at(x-w/2,15.728,-pi/2):
                for j in range(4):sash(b,-2.757+j*3.839,0,4.687,2.499,1.612,PAPER,3,1)
        if i<5:
            parapet(b,x,(d+off)/2,w,d-off,3.669)
        if i>=5:
            b.box(x,4.884,3.614,w,9.764,4.067,'ac8f6a',BRICK)
            for side in [-1,1]:
                with b.at(x,4.884+side*4.883,0 if side<0 else pi):
                    sash(b,0,0,4.542,w-.818,1.812,PAPER,4,2)
            b.box(x,4.882,7.497,w,10.221,.286,PAPER,top=PITCH)
        shop(b,x,w,i+3,off,0,3.497)
        backdoor(b,x-.462,d)
        if i in (2,7,9):vent(b,x,15.993,3.712,1.237,1.246)
    b.box(.0,-.933,3.192,60.011,2.104,.412,PAPER,top='807971',base=True)
    for s in (-1,1):b.box(s*29.661,-1.514,-.512,.507,.677,3.71,SAND,BRICK)
    with b.at(29.79,4.968,pi/2):
        for i in range(3):sash(b,(i-1)*2.882,0,4.509,2.014,1.793,PAPER,2,1)
        frontage(b,0,.0,8.647,0,2.634,6,BRONZE,3)

def roof_ridge(b,x,y,w,d,z,h=2.31,col='635f58'):
    b.hip(x,y,z,w,d,h,col,tex=SLATE,over=.106,along_x=True)
    b.box(x,y,z+h-.032,w-d+.198,.196,.126,'585554')
    for k in (-1,1):b.box(x,y+k*(d/2+.114),z-.163,w+.31,.172,.179,RIM)

def arcade(b):
    # Ground floor based on the PL02 footprint, elevation AA at 1:200.
    # The wider south unit extends into the service yard on the west.
    w=77.114
    for i,x,dx in bays([w/14]*14):
        shop(b,x,dx,i+2,2.784,0,3.396)
        deep=37.814 if i<6 else (21.394 if i==6 else 17.127)
        b.box(x,(deep+2.784)/2,-.765,dx,deep-2.784,4.347,'bfa578',BRICK,top='867f78')
        b.box(x,1.377,3.341,dx,2.937,.242,PAPER,base=True)
        b.box(x-dx/2,1.278,3.035,.264,3.063,.411,CREAM,base=True)
        b.box(x-dx/2,.173,-.539,.478,.723,4.039,OAT,BRICK)
        b.box(x-dx/2,.19,-.23,.56,.802,.476,'918876')
        if i>=6:
            b.box(x-dx/2,.109,3.382,.491,.745,6.309,OAT,BRICK)
            b.box(x,4.969,3.556,dx,9.593,5.432,OAT,BRICK)
            with b.at(x,9.783,pi):
                sash(b,0,0,5.236,dx-.176,1.85,PAPER,4,2)
            if i%2:
                backdoor(b,x,deep)
                vent(b,x,13.771,3.587,1.65,.963,.903)
        else:
            b.box(x,18.933,3.55,dx,37.837,4.851,OAT,BRICK,top='929087')
            with b.at(x,37.863,pi):
                if i in (1,2,4):sash(b,0,0,4.859,3.765,.844,BRONZE,3,1)
                if i in (2,3):b.box(0,-.14,-.38,4.579,.43,3.797,'646e68',TIMBER)
                else:b.front(0,-.04,1.17,1.23,.491,'505959',GLASS)
        sash(b,x,.175 if i>=6 else -.001,5.237 if i>=6 else 5.562,dx-.618,1.664 if i>=6 else 1.266,WHITE if i>=6 else IRON,4,1,'556979',None)
        b.box(x,-.039,6.981,dx,.239,.188,CONCRETE)
        if i%2:b.flat(x,1.521,3.328,.402,.204,'fff1c5')
    b.box(w/2,.162,-.433,.442,.694,10.27,OAT,BRICK)
    parapet(b,-22.03,24.029,32.966,27.683,8.493)
    b.box(-22.23,28.835,8.496,13.433,9.934,2.776,'948b77',BRICK)
    for s in [-1,1]:
        with b.at(-22.23,28.835+s*4.977,0 if s<0 else pi):
            for j in range(2):sash(b,(j-.5)*3.75,0,9.388,1.154,.737,PAPER,1,1)
    for s in (-1,1):
        with b.at(s*w/2,5,s*pi/2):
            for h in (4.932,):sash(b,-1.173,0,h,2.539,1.378,PAPER,3,1)
            stair(b,2.084,-1.771,3.464,1.371)
            b.box(.149,-1.471,3.293,2.042,3.174,.227,CONCRETE,base=True)

def upper(b):
    w=77.114
    b.box(0,5.077,8.337,w,10.193,2.67,OAT,BRICK)
    # High ribbon with small windows and raised parapet visible in the
    # 2009 photograph, beneath the long shallow hip.
    for i,x,dx in bays([w/14]*14):
        for side in (-1,1):
            with b.at(x,5.077+side*5.1,0 if side<0 else pi):
                sash(b,0,0,9.049,3.178,1.236,PAPER,4,1,'63767d',None)
    b.box(0,-.333,7.187,w+.057,.433,2.045,OAT,BRICK)
    b.box(0,-.389,9.199,w+.215,.591,.136,'b1a692')
    roof_ridge(b,0,5.071,w,10.232,10.947,2.303)
    for s in (-1,1):
        with b.at(s*w/2,5,s*pi/2):
            for h in (8.674,):
                sash(b,-1.173,0,h,2.539,1.378,PAPER,3,1)
            b.box(2.356,-1.733,6.683,5.941,3.682,.4,PAPER,base=True)
            with b.at(0,0,pi,3.464):stair(b,-2.084,1.771,3.462,1.371)
            handrail(b,2.199,-3.452,7.131,6.004)
    for k in range(3):vent(b,-33.871+4.372*k,17.11,8.546,2.364,1.269,1.234)


def food_sign(b,late=False):
    # The photo from the car park has a sign over the second entrance.
    name='ICELAND' if late else 'WAITROSE'
    ink='f1eee4' if late else '484737'
    colour='af382c' if late else 'e2dac2'
    for i in range(3):
        x=-77.114/2+(i+1.5)*77.114/14
        fascia(b,x,2.444,2.586,5.126,colour,name if i==1 else '',ink,.743)
    if not late:
        with b.at(-26.556,37.912,pi):
            frontage(b,0,0,9.435,0,2.718,6,'61543b',3)
            fascia(b,0,-.029,2.831,9.61,'e2dac2',name,'45422e',.885)
            sash(b,0,0,4.112,9.191,3.152,CREAM,5,2)

def corner_canopy(b,x,y,w,d,col='715741',z=3.197,h=.89):
    b.face([(x-w/2,y-d,z),(x+w/2,y-d,z),(x+w/2,y,z+h),(x-w/2,y,z+h)],col,TILE)
    b.box(x,y-d,z-.129,w,.168,.192,'574b41',base=True)
    b.flat(x,y-d/2,z-.05,w,d,'a3977e')
    for sign in [-1,1]:
        a=x+sign*w/2
        b.beam((a,y-d,z-.012),(a,y,z+h),.145,'b2a794')

def old_south(b):
    """Banks and shops at the Woodlands Avenue entrance, M21."""
    for i,x,w in bays([10.815,9.809,12.143]):
        d=36.39 if i==0 else 28.73
        b.box(x,d/2,-.712,w,d,4.377,'bb9c74',BRICK,top='806f60')
        b.box(x,5.843,3.592,w,11.68,3.368,'ba9d78',BRICK)
        if i==0:b.box(x,23.571,3.592,w,25.643,3.363,'c49d6b',BRICK)
        parapet(b,x,d/2 if i==0 else 5.86,w,d if i==0 else 11.69,6.968)
        if i==0:
            with b.at(x-w/2,17.84,-pi/2):
                for j in range(7):
                    sash(b,(j-3)*4.19,0,4.523,2.57,1.24,BRONZE,3,1)
                    if j>2:sash(b,(j-3)*4.19,0,1.74,2.31,.968,BRONZE,3,1)
        backdoor(b,x+.345,d)
        shop(b,x,w,2*i+3,sign='BANK' if i==0 else None)
        for j in range(2):sash(b,x+(j-.5)*w*.445,0,4.274,w*.411,1.586,BRONZE,4,1)
        if i>0:
            corner_canopy(b,x,0,w,1.913,'766457',3.142,.658)
            vent(b,x,18.767,3.769,1.97,1.183,.922)

def cottages(b):
    """A gable within the otherwise low eaves at no. 59."""
    w=24.117
    b.box(0,14.201,-.642,w,28.332,4.347,'c1986b',BRICK,top='7f7569')
    b.box(0,7.442,3.672,w,14.865,3.413,'c89f6c',BRICK)
    roof_ridge(b,0,7.441,w,14.849,7.0,2.976,'725443')
    for i,x,dx in bays([6.878,10.394,6.845]):
        shop(b,x,dx,i+4,.0,0,3.186)
        backdoor(b,x,28.387)
        if i<2:corner_canopy(b,x,0,dx+.016,2.76,'705747',2.813,1.37)
        for j in range(2):
            sash(b,x+(j-.5)*dx*.482,-.029,4.486,1.216 if i==1 else 1.477,1.638,PAPER,2,1)
    x=8.16
    b.box(x,4.101,3.289,7.016,9.543,5.291,'c19b6a',BRICK,base=True)
    b.hip(x,4.105,8.49,7.034,9.541,2.345,'644b3a',0,'c19b6a',tex=SLATE)
    for j in range(3):sash(b,x+(j-1)*2.256,-.683,4.374,1.403,2.363,PAPER,2,2)
    b.front(x,-.733,8.769,.843,.748,CREAM)
    b.front(x,-.738,8.823,.742,.64,IRON)
    for i in range(4):b.front(x,-.748,8.875+i*.151,.688,.036,'b5ab9e')
    vent(b,0,22.439,3.708,2.147,.935,.87)
    parapet(b,0,21.602,24.224,13.623,3.713)

def woodley_house(b):
    """Woodley House, the office block shown on the 2014 survey."""
    w=39.316
    b.box(0,8.584,-.82,w,17.163,9.266,OAT,BRICK)
    b.box(-4.247,21.018,-.712,w-8.497,7.813,4.387,OAT,BRICK,top='817d76')
    for i,x,dx in bays([6.748,6.676,6.21,7.64,5.78,6.262]):
        shop(b,x,dx,8-i,0,0,3.184)
        corner_canopy(b,x,0,dx+.013,2.364,'6c5847',2.917,1.029)
        for s in [-1,1]:
            with b.at(x,8.584+s*8.589,0 if s<0 else pi):
                for j in range(4):sash(b,(j-1.5)*dx*.233,.0,4.51,1.062,1.605,PAPER,1,1)
                b.box(0,-.099,7.069,3.31,.983,2.327,OAT,BRICK,base=True)
                sash(b,0,-.62,7.434,3.184,1.601,PAPER,3,1)
                b.box(0,-.244,9.341,3.48,1.219,.15,'7f776b')
        if i<5:backdoor(b,x,24.983)
    b.hip(0,8.56,7.399,w,17.036,4.6,'665448',.41,trim='645240',over=.083)
    b.box(.0,8.56,10.394,w-3.82,12.214,1.949,'756c5f',SLATE,top='777976')
    with b.at(w/2,8.566,pi/2):
        for k in range(2):
            for j in range(3):sash(b,(j-1)*4.644,0,4.217+3.011*k,2.263,1.701,PAPER,2,1)

def cockayne(b):
    """The 1990s east parade, distinctive dormer-free roof over long glazing."""
    for i,x,w in bays([5.067]*6):
        b.box(x,12.85,-.691,w,25.7,4.31,'ba936d',BRICK,top='807c70')
        shop(b,x,w,i+4,0,0,3.308)
        if i%2:backdoor(b,x,25.758)
        for j in (-1,1):
            with b.at(x,12.85+j*12.705,0 if j<0 else pi):
                corner_canopy(b,0,0,w+.014,1.731 if j>0 else 2.184,'62564b',2.951,1.123)
                sash(b,0,0,4.301,w-.133,1.817,'dad5c4',5,1,'526675',None)
    b.box(0,12.852,3.61,30.391,25.348,2.663,'a5845d',BRICK)
    roof_ridge(b,0,12.86,30.416,25.398,6.229,2.087,'7a5543')
    with b.at(-15.223,12.911,-pi/2):
        for j in range(4):sash(b,(j-1.5)*5.49,0,4.355,5.217,1.699,BRONZE,4,1)
        frontage(b,-7.51,0,9.233,0,2.661,6,BRONZE,2)
    b.box(-6.39,-.307,3.344,3.134,.934,2.473,BRONZE,TIMBER)
    b.front(-6.39,-.798,3.712,2.676,1.863,'b69b72')

def parade_signs(b):
    # J43. The sequence of three signs runs along the shops behind the
    # refill point. Only show them from the date of this photographic record.
    for x,cl,txt,ink,cap in [(-7.6005,'2a201a','MYSTIC LOUNGE TATTOO & PIERCING','d4b575',.197),
                             (-2.5335,'293049','Card Factory','e4ad46',.324),
                             (2.5335,'473932','Woodley News','f4e7d5',.319)]:
        b.box(x,-.265,2.48,4.891,.079,.717,cl)
        lettering(b,txt,x,-.317,2.791,4.41 if x< -4 else 3.426,cap,ink)

def waitrose(b):
    """W180. Roof corners cut back from the ground-level colonnade.
    The entrance, glazing and trolley line are read from D41–43."""
    cx,cy=37.931,6.071
    with b.at(cx,cy):
        # A tall tiled skirt, cut off flat over the service plant.
        for i,(w,d,z,w1,d1,z1) in enumerate([(39.18,39.612,3.424,35.493,35.924,3.949),
                                               (35.493,35.924,3.949,21.411,21.842,9.754)]):
            a=rectangle(0,0,w,d)
            c=rectangle(0,0,w1,d1)
            for j in range(4):
                k=(j+1)%4
                b.face([(*a[j],z),(*a[k],z),(*c[k],z1),(*c[j],z1)],
                       '795643' if i else '624b3e',TILE)
        parapet(b,0,0,21.414,21.839,9.721,'605445')
        for j in range(3):vent(b,4.937,3.348+j*2.81,9.814,2.152,2.101,1.007)
        for j in range(2):b.flat(-3.96,-1.619+j*5.23,9.823,6.378,3.61,'889289',GLASS)
        b.shell([(-15.51,-16.136),(15.17,-16.136),(18.79,-12.61),(18.81,14.783),
                 (14.966,18.662),(-15.822,18.662),(-18.211,16.009),(-18.211,-13.732)],-.768,4.818,'a47b55',BRICK)
        # West frontage and projecting eaves. Large lettering is ordinary
        # type. The date does not attempt to reconstruct logo changes.
        b.box(0,-18.178,3.247,38.916,3.028,.204,'5b493b',base=True)
        rain(b,0,-19.792,3.491,39.237,[-13.712,13.778],'584838')
        for i in range(6):
            x=(i-2.5)*5.07
            frontage(b,x,-16.177,4.879,0,2.984,4,'3c3d35',2 if i==1 else -1)
            b.box(x-2.49,-18.071,-.451,.196,.254,3.898,'383c33')
            b.box(x-2.49,-18.078,-.359,.25,.301,.696,'645c4d')
            b.box(x,-17.456,2.868,4.936,2.411,.332,'434437',base=True)
        lettering(b,'WAITROSE',-7.948,-19.853,3.135,7.951,.647,'eee3cd')
        b.box(-7.891,-19.611,2.762,8.661,.451,.773,'364637',base=True)
        for j in (-1,1):
            with b.at(19.27*j,0,pi*.5*j):
                b.box(0,-.108,3.253,38.902,.866,.212,BRONZE,base=True)
                for i in range(5):
                    b.box((i-2)*7.119,-.064,-.388,.186,.236,3.674,'514a3c')
                if j<0:frontage(b,-5.2,.978,13.64,0,2.912,10,'364336',4)
                else:
                    for i in [-1,1]:
                        b.box(4.63*i,.004,-.283,4.934,.91,6.815,'bb855f',BRICK)
                        b.hip(4.63*i,-.049,6.483,5.023,5.201,1.019,'74503b')
        # Three nested rows of trolleys under the covered return.
        for x in [-14.61,-13.523,-12.436]:
            for i in range(5):
                y=-20.284+i*.52
                for t in (-1,1):
                    b.beam((x+t*.29,y,.201),(x+t*.29,y+.128,.909),.032,IRON)
                    b.post(x+t*.29,y,.07,.076,.098,IRON)
                b.box(x,y,.392,.618,.741,.354,'8d9389')
                b.box(x,y,.926,.714,.069,.071,'486444')
    b.box(8.692,12.673,-.615,17.384,25.331,6.679,SAND,BRICK)
    roof_ridge(b,8.694,12.673,17.384,25.335,6.011,2.249,'75523d')
    corner_canopy(b,8.691,-.037,17.387,2.089,'66473b',2.959,1.352)
    frontage(b,8.654,-.063,16.889,.0,2.873,12,'373c32',3)
    sash(b,8.745,-.061,4.348,16.418,1.33,BRONZE,15,1)
    b.box(37.91,30.229,-.536,8.64,9.532,5.074,'9b7957',BRICK)
    parapet(b,37.91,30.229,8.644,9.53,4.55)
    for k in range(2):vent(b,35.52+4.638*k,28.462,4.629,2.996,1.914,1.022)
