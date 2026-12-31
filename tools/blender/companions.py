"""The Good Companions and adjoining shop. See B23 and D01–D06.

The coordinates follow the long edge of way 82251971. The 2003 existing
drawings and 2019 survey preserve the same bays. Keep both bow windows and
the stepped shop/pub roofs in one shell beneath the dated finishes.
"""
from masonry import *
from detail import rain, sash, porch_light, panel_door, planter, vent
from inn import lettering
from landmarks import bench

IVORY='eee5ce'
BASE='423e37'
SLIP='995939'
ROOF='714a39'
TRIM='333b39'
NAVY='273946'

def bow(b,x,y,a):
    with b.at(x,y,a):
        # The north and east elevations show a shallow roof over the
        # projecting curved bay. Short true chords follow the plan.
        radius=3.49
        for i in range(10):
            phi=(i-4.5)*.112
            with b.at(radius*sin(phi),radius*(cos(.56)-cos(phi)),phi):
                b.box(0,0,-.59,.405,.11,1.39,IVORY)
                b.box(0,-.039,-.49,.418,.14,.81,BASE)
                b.box(0,-.047,.706,.42,.17,.098,TRIM)
                b.front(0,-.029,.81,.413,1.48,'597078',GLASS)
                b.box(-.185,-.061,.765,.044,.084,1.59,TRIM)
                b.box(0,-.061,1.747,.411,.08,.053,TRIM)
                b.box(0,-.019,2.231,.415,.115,.373,IVORY)
                b.box(0,-.023,2.565,.429,.197,.127,TRIM)
        b.box(0,-.369,2.577,4.07,.86,.134,TRIM,base=True)
        b.box(0,-.41,2.708,4.09,.871,.061,'72736e')

def shell(b):
    # Roadside wing and neighbouring premises on the left. These are
    # joined at the eaves but have separate doors and upper tile bands.
    for x,y,w,d,h,rise in [(10.83,-.52,11.66,8.24,5.82,3.08),(-11.1,2.82,7.02,14.28,5.43,2.45)]:
        b.box(x,y,-1.27,w,d,4.29,IVORY)
        b.box(x,y,-1.03,w+.083,d+.083,1.37,BASE,top=False)
        b.box(x,y,2.96,w+.243,d+.25,h-2.96,SLIP,TILE)
        b.box(x,y,2.926,w+.305,d+.304,.087,'693d29',top=False)
        b.hip(x,y,h,w+.15,d+.18,rise,ROOF,1,over=.25)
        rain(b,x,y-d*.5-.27,h,w+.68)
        rain(b,x,y+d*.5+.27,h,w+.68)
        for dx in [-.5,.5]:
            for dy in [-.5,.5]:
                b.post(x+dx*(w-.12),y+dy*(d+.267),-.34,.071,h+.26,BASE)
    b.stack(10.83,-.55,7.65,1.05,.83,2.13,'985239')
    b.stack(-11.52,6.1,6.84,.88,.69,1.72,'a06445')
    b.box(-1.32,-.15,-.89,12.65,8.12,3.98,IVORY,top=False)
    b.box(-1.32,-.15,-.88,12.69,8.2,1.211,BASE,top=False)
    b.hip(-1.32,-.15,3.19,12.52,8.1,2.48,'68503e',0,IVORY,over=.161)
    b.stack(2.23,.36,4.96,.835,.72,3.58,'885137')
    rain(b,-1.32,-4.354,3.19,12.71,[-6.02,5.89])
    # West return and kitchen. Some rear work and fenestration inferred.
    b.box(-1.1,5.49,-.89,13.45,3.61,3.96,'af8367',BRICK)
    b.box(-1.1,5.49,3.045,13.81,3.8,.183,TRIM,top='7f7b6f')
    b.box(10.01,6.22,-1.0,11.92,7.97,4.14,IVORY)
    b.box(10.01,6.22,3.08,12.15,8.21,.235,'bcb196',top='78746d')
    # Stepped service return, high-level opening and white-painted stack
    # visible on the left of the single-storey wing in the north survey.
    b.box(12.85,4.35,2.92,7.94,1.96,2.26,IVORY)
    b.box(12.85,4.35,5.14,8.038,2.14,.16,'53534e',top='76736b')
    b.stack(14.39,6.09,3.29,.78,.8,1.77,'ded7c6')
    b.box(5.96,6.06,3.21,.54,3.69,.54,'94928e')
    b.box(6.99,6.14,3.21,.32,3.77,.304,'afada2')
    for x,y in [(6.31,8.52),(-5.13,5.88)]:vent(b,x,y,3.21,1.77,1,.72)
    with b.at(16.84,4.115,pi/2):
        sash(b,.187,0,3.72,.774,1.22,IVORY,2,2)
        panel_door(b,.277,0,-.083,1.02,2.09,TRIM)
        rain(b,0,-.055,5.28,2.29,[-.898])
    with b.at(16.01,6.71,pi/2):
        panel_door(b,.921,-.01,0,.945,2.21,'504942')
        sash(b,-.57,-.02,1.27,.674,.885,IVORY,2,2)
        sash(b,2.49,-.02,1.1,1.41,1.03,IVORY,3,2)
        porch_light(b,-.42,-.05,2.14)
    for x,y,n in [(10.0,10.213,4),(-1.3,7.324,4),(-11.1,10,2)]:
        with b.at(x,y,pi):
            for j in range(n):sash(b,(j-(n-1)*.5)*2.46,0,1.04,1.24,1.39,IVORY,2,2)
    with b.at(-14.623,2.85,-pi/2):
        for dx in [-4.72,-2.37,.52,4.02]:sash(b,dx,0,3.45,1.03,1.34,WHITE,2,3)
        for dx in [-4.47,3.12]:sash(b,dx,0,1.11,1.12,1.13,CREAM,2,2)
    with b.at(11.1,3.764,pi):
        for dx in [-3.31,-.81,3.79]:sash(b,dx,0,3.59,1.14,1.67,WHITE)
    # Shop opening. Modern lettering is intentionally absent from early views.
    for x in [-13.21,-11.1,-8.99]:sash(b,x,-4.474,3.46,1.132,1.49,WHITE,3,3)
    b.box(-11.1,-4.38,2.317,6.72,.39,.61,IVORY)
    sash(b,-12.18,-4.36,.52,4.21,1.73,'e0d7b9',4,1,'445c64')
    panel_door(b,-9.16,-4.39,0,1.16,2.19,'495357')
    bow(b,12.92,-4.65,0)
    bow(b,16.674,-1.01,pi/2)

def finish(b,modern=False):
    col=NAVY if modern else 'e3decc'
    dark=NAVY if modern else '424139'
    for i,x in enumerate([6.08,7.76,9.45,11.78,13.49,15.19]):
        sash(b,x,-4.782,3.6,1.05,1.68,col,3,4)
    with b.at(16.81,-.43,pi/2):
        for dx in [-1.37,.61]:sash(b,dx,0,3.59,1.13,1.69,col)
        for dx in [2.18,3.06]:sash(b,dx,0,1.69,.39,.62,col,1,2)
        rain(b,0,-.18,5.825,8.87)
    for dx in [-2.86,-.7,1.53,3.72]:
        sash(b,dx,-4.224,.785,1.235,1.689,col,3,4)
    sash(b,-6.82,-4.223,1.56,.693,.931,col,2,2)
    for x in [6.19,9.45]:sash(b,x,-4.657,.774,1.14,1.674,col)
    for x,y in [(7.806,-4.671),(-5.18,-4.245)]:
        panel_door(b,x,y,0,1.123,2.324,dark)
        for side in [-1,1]:
            b.box(x+side*.683,y-.15,-.1,.169,.252,2.585,dark)
            b.box(x+side*.683,y-.171,2.322,.239,.316,.16,shade(dark,1.32))
        b.box(x,y-.202,2.423,1.802,.51,.118,shade(dark,1.08))
        b.box(x,y-.207,2.536,1.95,.57,.069,dark)
        b.box(x,y-.26,-.2,1.849,.78,.336,'b8aa8c')
        porch_light(b,x+1.012,y-.04,2.27)
    lettering(b,'THE GOOD COMPANIONS' if modern else 'GOOD COMPANIONS',8.24,-4.842,3.22,4.32,.266,'efc677' if modern else WHITE)
    if modern:
        # October 2023 photograph. Open parasols, dark frames and baskets.
        for x in [-3.9,-1.148,1.45,4.06,6.638,8.999,10.553]:
            y=-4.2 if x<5 else -4.71
            b.beam((x,y,2.68),(x,y-.64,2.48),.034,IRON)
            b.post(x,y-.61,2.23,.161,.182,'72563e',8,.26)
            for j in range(9):
                t=j*2.399
                b.post(x+.19*cos(t),y-.61+.19*sin(t),2.11+.155*cos(t*3),.129,.332,
                       ['587341','849045','9c4e43','f3b949'][j%4],6,.088)
        for dx in [-4.59,-2.11,.28,2.71,5.08]:
            b.beam((dx,-4.25,2.918),(dx,-7.986,2.84),.058,'977449')
            b.post(dx,-7.976,-.35,.047,3.22,'8b623d')
        # Chalkboards are movable fittings. The photograph fixes neither
        # their exact wording nor their position in a later year.
        for x,y in [(6.11,-7.41),(16.16,-7.54)]:
            b.box(x,y,.074,.67,.11,1.14,'92734e')
            b.front(x,y-.07,.152,.589,.993,'354041')
            b.front(x,y-.079,.95,.407,.043,'efe6cf')
            for side in [-1,1]:
                b.beam((x+.274*side,y+.426,-.14),(x+.274*side,y,1.191),.069,'725235')
    else:
        for x in [-4,-1.68,.45,2.57]:porch_light(b,x,-4.24,2.09)


def fixtures(b):
    # The shop name appears alongside the pub on D02 page 1.
    lettering(b,'SALT & VINEGAR',-11.89,-4.619,2.658,3.07,.25,'25343a')
    lettering(b,'FISH & CHIPS',-9.318,-4.619,2.658,1.24,.143,'273d57')
    b.post(-10.46,-5.184,-.15,.235,1.053,'283e52',10)
    b.post(-10.46,-5.184,.877,.262,.087,'566171',10,.222)
    b.post(-10.46,-5.184,.962,.184,.027,TRIM,10)
    b.post(10.92,-.13,8.03,.032,3.05,IRON,6)
    for x,z,span in [(10.92,10.54,1.42),(10.92,10.951,.82)]:
        b.box(x,-.13,z,span,.033,.034,IRON)
        for a in [-.34,0,.34]:b.box(x+a*span,-.13,z,.031,.88,.028,IRON)
    for x in [23.86,26.27,28.67,31.07,33.47]:
        b.post(x,-17.33,-.6,.127,.927,'8e8779',8,.092)
    # The two photographs on D02 p2 show tables on the far lawn, a
    # double swing and a timber fence. No slide is inferred from the file.
    for x in (-9,-5,-1,3):
        for j in range(2):
            with b.at(0,0,z=.15+j*.12):bench(b,x+.23*j,14.4+j*4.41,.06)
    with b.at(0,0,z=.363):swing(b)
    signpost(b)

def swing(b):
    for x in [-11.81,-7.21]:
        for sign in [-1,1]:
            b.beam((x,23.6+sign*1.35,-.43),(x,23.6,2.55),.081,IRON)
    b.beam((-11.93,23.6,2.54),(-7.09,23.6,2.54),.107,IRON)
    for x in [-10.56,-8.51]:
        for side in [-1,1]:
            b.beam((x+side*.304,23.6,.45),(x+side*.48,23.6,2.53),.021,IRON)
        b.box(x,23.6,.433,.64,.32,.059,TRIM)

def signpost(b):
    # Pub sign seen beyond the parking spaces on the east side.
    with b.at(20.19,-15.9):
        b.post(0,0,-.47,.119,5.96,TRIM,9)
        b.box(0,0,5.17,1.42,.16,.142,TRIM)
        b.box(.05,0,4.18,1.078,.18,.86,TRIM)
        b.front(.05,-.102,4.29,.884,.626,'dad3be')
        b.box(.05,0,3.62,1.03,.2,.271,TRIM)
        for dx in [-.308,.308]:b.post(dx,0,4.97,.027,.252,IRON,5)
        lettering(b,'THE GOOD',.05,-.126,4.711,.73,.14,TRIM)
        lettering(b,'COMPANIONS',.05,-.126,4.475,.807,.127,TRIM)

def umbrellas(b):
    for x in [-3.312,-.91,1.48,3.893,11.64,14.86]:
        y=-6.29
        bench(b,x,y)
        b.post(x,y,.59,.032,2.043,WOOD,6)
        for i in range(8):
            with b.at(x,y,i*pi/4):
                b.face([(-.459,-1.11,2.258),(.459,-1.11,2.258),(0,0,2.73)],
                       shade('efe7d3',1 if i%2 else .93))
                b.front(0,-1.11,2.11,.93,.152,'ded6c4')
                b.beam((0,0,1.985),(.415,-1.012,2.297),.023,WOOD)
        b.post(x,y,2.691,.047,.11,WOOD,6)
    # The covered seating can be seen past the north bay in October 2023.
    for x in [17.74,21.93]:
        for y in [-6.2,-3,.24]:
            b.box(x,y,-.58,.174,.174,3.18,'826044',TIMBER)
        b.box(x,-2.99,2.51,.22,7.56,.214,'785033',TIMBER)
    for i in range(10):b.box(19.83,-6.52+i*.78,2.67,4.76,.123,.158,'966136',TIMBER)
    b.box(19.83,-3,2.795,4.62,7.17,.054,'817662',top='806954')
    planter(b,19.83,-6.512,-.13,3.94,.684,True)
    for y in [-4.14,-1.45]:bench(b,19.84,y)
