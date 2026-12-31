"""Woodley Library. C12, C17, D07–D12, M21 and the Environment Agency surface.

Keep the square envelope and diamond court in the same metric frame as the
later roof equipment. Local +Y faces the car park. Side building, basin and
fence belong to the earlier pool, independent of the library opening.
"""
from masonry import *
from detail import sash, rain, vent, panel_door, planter

RIM=13.57
COURT=6.24
RED_FRAME='87333b'
MASONRY='a65e49'
ROOF='585358'
EDGE='393c40'

def level(x,y):
    # A robust fit to 539 last-return surface cells. The crests run
    # diagonally from each gable to the next. Both slopes fall from them.
    r=abs(x)+abs(y)-13.68
    return 4.975-(.22*r if r>0 else -.213*r)

def planes(b):
    for i in range(4):
        with b.at(0,0,i*pi/2):
            def surface(path,c):
                b.face([(x,y,level(x,y)) for x,y in path],c,SLATE)
            # Each side of the diamond is the high edge shared by two slopes.
            surface([(13.68,0),(0,-13.68),(13.68,-13.68)],ROOF)
            surface([(0,-13.68),(13.68,0),(COURT,0),(0,-COURT)],shade(ROOF,.96))
            def edge(u,v):return (u,v,level(u,v))
            b.beam(edge(0,-13.68),edge(13.68,0),.191,'615d59',.138)
            b.beam(edge(0,-COURT),edge(COURT,0),.144,IRON)
            b.beam(edge(0,-COURT),edge(0,-13.68),.136,'48494a')
            # Continuous black fascia. The burgundy curtain wall runs up to it.
            for s in [-1,1]:
                z=level(13.68,13.68)
                b.beam((0,-13.665,4.817),(s*13.68,-13.665,z-.158),.16,EDGE,.357)
                b.beam((0,-13.751,4.944),(s*13.68,-13.751,z-.031),.067,'707074',.082)
                b.box(s*13.395,-13.526,-.35,.116,.128,2.337,'393838')
            b.beam(edge(13.68,0),edge(13.68,-13.68),.091,EDGE)

def curtain(b):
    """Look south at the entrance. 16 tall lights are divided into bands."""
    front=-RIM-.041
    base=4.594
    def top(x):return base-.22*abs(x)
    for j in range(-8,9):
        x=j*.854
        if j<8:
            u=x+.854
            b.face([(x,front,.039),(u,front,.039),(u,front,top(u)),(x,front,top(x))],
                    ('546e7a','607986','59717d','4c606c')[j%4],GLASS)
            for z in [.066,1.086,2.14]:
                b.box(x+.427,front-.061,z,.859,.118,.062,RED_FRAME)
            b.beam((x,front-.056,top(x)-.028),(u,front-.056,top(u)-.028),.144,RED_FRAME,.083)
            b.beam((x,front-.057,3.58-.116*abs(x)),(u,front-.057,3.58-.116*abs(u)),.126,RED_FRAME,.068)
            if j in (-8,-6,-1,5,7):
                for dx in [-.31,.31]:
                    b.beam((x+.428,front-.136,2.163),(x+.428+dx,front-.128,2.786),.026,RED_FRAME)
            if j in (-7,-6,4,5,6):b.front(x+.428,front-.015,.121,.721,.24,'848e8c')
        b.box(x,front-.056,.027,.069,.12,top(x),RED_FRAME)
    # Entrance shown on the existing north elevation. Retain that bay where
    # subsequent plans disagree about the exact position of the sliding door.
    for x in [-2.135,-1.281]:
        sash(b,x,front-.14,.03,.852,2.18,RED_FRAME,1,1,'364d59',None)
        b.front(x,front-.255,1.36,.779,.052,'deceac')
        b.front(x,front-.259,.928,.771,.039,'ead7b1')
        b.box(x,front-.301,.044,.853,.063,.14,'4e3e3e')
    b.box(-1.708,front-.164,2.215,2.362,.25,.206,'73303a')
    b.box(-1.708,front-.244,2.224,.28,.122,.094,EDGE)
    b.box(-1.68,front-.48,-.264,3.656,1.053,.281,'c7b6a1')
    for j in range(8):b.front(-1.97+j*.17,front-.159,2.625,.125,.212,'e2dfbf')

def hall(b):
    planes(b)
    for i in range(4):
        with b.at(0,0,i*pi*.5):
            # Continuous brick gables with a diagonal inner face.
            for sign in [-1,1]:
                x=sign*RIM
                p=[(0,-RIM,-.95),(x,-RIM,-.95),(x,-RIM,level(x,x)-.13),(0,-RIM,4.85)]
                if i==2:
                    v=sign*6.826
                    p[0]=(v,-RIM,-.95)
                    p[-1]=(v,-RIM,4.83-abs(v)*.22)
                b.face(p if sign==1 else p[::-1],MASONRY,BRICK)
            if i==2:curtain(b)
            if i==1:
                for sign in [-1,1]:
                    x=sign*.243;u=sign*3.414
                    p=[(x,-13.611,2.407),(u,-13.611,2.407),(u,-13.611,4.52-.22*abs(u)),(x,-13.611,4.463)]
                    b.face(p if sign>0 else p[::-1],GLAZE,GLASS)
                    for j in range(5):
                        dx=x+sign*j*.783
                        b.box(dx,-13.65,2.365,.069,.116,2.16-.22*abs(dx),RED_FRAME)
                    for z in (2.37,3.32):b.box(1.81*sign,-13.66,z,3.22,.12,.071,RED_FRAME)
                panel_door(b,-8.304,-13.59,-.116,1.425,2.17,RED_FRAME)
            if i==3:
                panel_door(b,6.106,-13.59,-.111,1.43,2.04,RED_FRAME)
                sash(b,10.03,-13.602,.897,1.77,1.2,RED_FRAME,3,1)
                b.front(2.7,-13.601,.13,.824,.92,'545557')
                for j in range(11):b.front(2.7,-13.622,.15+j*.081,.83,.036,'aea392')
            # Court walls face inwards. Join the four vertices without
            # spanning the open centre, even when seen from overhead.
            with b.at(COURT*.5,-COURT*.5,-3*pi/4):
                width=COURT*sqrt(2)
                b.box(0,.11,-.65,width+.206,.22,4.04,MASONRY,BRICK)
                sash(b,0,-.02,.442,6.95,2.273,'774448',7,2,'596f73')
                b.box(0,-.077,3.198,width+.094,.178,.158,EDGE)
                if i in (0,2):planter(b,.47,-.68,.063,2.871,.832,False,72+i)
    b.flat(0,0,.015,11.72,11.72,'afa792')
    with b.at(0,0,pi/4):
        b.flat(0,0,.024,5.91,5.91,'819953')
        for j in [-1,1]:
            b.box(j*3.04,0,.02,.22,6.24,.12,'8c795f')
            b.box(0,j*3.04,.02,6.24,.22,.12,'8c795f')

def side(b):
    # The accessible side addition sits under the left-hand slope of
    # the east gable. Use an evidence stage, not an assumed approval date.
    b.box(14.697,-5.522,-.9,2.417,4.31,3.56,'a76650',BRICK)
    b.box(14.743,-5.522,2.613,2.588,4.54,.32,'7a6660',top='7b7976')
    b.box(15.904,-5.522,2.853,.081,4.527,.104,EDGE)
    for x in [-7.43,-3.59]:b.post(16,x,-.348,.056,3.157,EDGE)
    b.front(14.61,-7.701,1.69,1.013,.53,'747974')
    for j in range(6):b.front(14.61,-7.711,1.724+j*.083,1.04,.025,'b4b7ab')

def fittings(b):
    # Information board visible beside the glazing in C17. Small details,
    # including the exact timing of the paving, are illustrative.
    from inn import lettering
    with b.at(0,0,pi):
        b.box(7.68,-13.625,.97,1.155,.079,1.34,'f6eedf')
        lettering(b,'Woodley Library',7.68,-13.691,2.149,.964,.109,'472745')
        for j in range(7):
            b.front(7.349,-13.689,1.201+j*.112,.314,.031,'6f5962')
            b.front(7.914,-13.689,1.203+j*.112,.418,.022,'544a51')
        b.box(8.94,-13.66,2.576,.442,.158,.386,'98423e')
        for x in [-6.02,-4.58,1.21,2.46]:
            b.post(x,-14.798,-.55,.093,1.416,'92373d')
            b.post(x,-14.798,.836,.124,.087,'a24b50')
            b.post(x,-14.798,.922,.093,.035,'752c2f')
        for x in [-10.41,-8.75]:
            b.box(x,-13.689,.57,.941,.181,1.604,IRON)
            b.front(x,-13.791,.672,.807,1.381,'c6b699')
            for j in range(3):
                for k in range(3):
                    b.front(x+.249*(j-1),-13.803,.756+k*.407,.21,.346,
                            ('ebdfcd','bacacc','e6c28d','97ad96')[int(11*abs(x)+j*5+k)%4])

def solar(b):
    # D09. Estimates in metres in the two diagonal roof planes. The rows
    # differ between quadrants. Counts follow the drawn blocks, not a claim
    # that every one was installed or still generates electricity.
    for sx,sy,r,offset,r2,o2 in [(-1,-1,5.24,.6,10.69,.52),(-1,1,5.67,.23,10.96,-.27),
                                     (1,-1,5.47,.24,10.82,.15),(1,1,5.77,.21,11.09,-.12)]:
        def point(x,y,z):
            u,v=sx*(x+y)/sqrt(2),sy*(y-x)/sqrt(2)
            return (u,v,level(u,v)+z)
        def panel(x,y):
            def quad(w,d,z,col,tex=PLAIN):
                path=[point(j,k,z) for j,k in rectangle(x,y,w,d)]
                b.face(path if sx==sy else path[::-1],col,tex)
            quad(1.59,.967,.104,'9a9e9d')
            quad(1.528,.912,.12,'2a394e')
            for dx in (-.381,0,.381):
                b.beam(point(x+dx,y-.461,.126),point(x+dx,y+.461,.126),.009,'697a8c')
        for j,n in enumerate((5,5,7,7)):
            for k in range(n):panel(offset+1.6*(k-(n-1)/2),r+.974*j)
        for j,n in enumerate((7,7,5,5,3)):
            if sx==sy==-1:
                for k in range((8,6,6,4,3)[j]):
                    if j or k!=3:panel(-5.07+(0,1,1,2,2)[j]*1.6+1.6*k,r2+.986*j)
            else:
                for k in range(n):panel(o2+1.6*(k-(n-1)/2),r2+.974*j)
    # Freestanding plant on the west wall, with a low louvred screen.
    with b.at(-14.54,.03,-pi*.5):
        b.box(0,0,-.61,4.274,2.208,.583,'958b7f')
        for x in [-.978,.978]:vent(b,x,0,-.03,1.502,.921,1.627,'b2b5ad',False)
        for x,y,a,l in [(0,-1.084,0,4.21),(-2.085,0,-pi*.5,2.217),(2.085,0,pi*.5,2.214)]:
            with b.at(x,y,a):
                b.box(0,0,-.23,l,.081,2.276,'454a49')
                for k in range(19):b.front(0,-.05,.057+k*.106,l,.059,'919795')
                for dx in [-l*.49,0,l*.49]:b.box(dx,-.02,-.18,.071,.151,2.318,'70726b')
                b.box(0,0,2.028,l+.043,.193,.088,'818781')
        for x in (-6.11,-5.41,-4.71):b.box(x,.869,.431,.487,.23,.827,'858c8b')


def pool(b):
    # M21 and D08. Maintain the same long, slightly skewed rectangle in the
    # yard through the branch move and later decommissioning. Origin at the
    # middle of the library's SOUTH enclosure, not the pool centre.
    b.box(-1.032,0,-.813,21.21,12.74,.938,'957e60',top='b8af99')
    for x,y,w,d in [(10.509,5.94,2.15,.5),(-12.69,-.847,2.827,3.94)]:
        b.box(x,y,-.82,w,d,2.972,'976647',BRICK,top='696863')
        b.box(x,y,2.13,w+.22,d+.22,.215,'76726a',top='6e6963')
    with b.at(-1.28,-.36,.039):
        for s in [-1,1]:
            b.box(0,s*2.689,.115,15.581,.354,.157,'d6c8ac')
            b.box(s*7.594,0,.119,.39,5.04,.158,'ddd0b2')
            for i in range(24):b.flat(-7.22+i*.631,s*2.695,.276,.014,.359,'928773')
        b.flat(0,0,.141,14.874,5.11,'72817d')
    # A timber boundary is specified in 2021. Its material earlier is
    # inferred. The school map places a narrow building at the east end.
    for x,y,a,length in [(-1.08,-6.254,0,21.05),(-11.56,-4.62,-pi/2,3.11),(-11.56,3.85,-pi/2,4.95),
                         (-1.08,6.254,pi,21.05)]:
        with b.at(x,y,a):
            b.box(0,0,-.413,length,.132,2.326,'926e52',TIMBER)
            for z in [.342,1.67]:b.box(0,.069,z,length,.072,.134,'876445',TIMBER)
            n=round(length/1.95)
            for k in range(n+1):b.box(length*(k/n-.5),.032,-.41,.132,.202,2.414,'6d5846')
            b.box(0,0,1.901,length+.155,.162,.068,'b79976')
    with b.at(12.59,-.12,-pi/2):
        b.box(0,0,-.92,12.82,6.28,3.43,'956448',BRICK)
        b.hip(0,0,2.513,12.86,6.31,.858,'71665b',0,'9c684a',tex=SLATE)
        panel_door(b,-3.416,-3.162,.111,1.42,2.11,'394e51')
        rain(b,0,-3.328,2.495,13.34,[-5.91,5.91])
        for x in (-.64,2.02,4.57):sash(b,x,-3.168,1.436,1.608,.748,CREAM,3,1)
        with b.at(0,0,pi):
            for x in [-4.225,0,4.225]:sash(b,x,-3.161,1.514,2.226,.671,'e9dfce',4,1)

def pool_water(b):
    # Interpret the survey label as a pool in use in the 1974 scene.
    with b.at(-1.28,-.36,.039):
        b.flat(0,0,.166,14.884,5.076,'52858e')
        for s in [-1,1]:
            b.flat(0,.962*s,.17,14.58,.059,'3a606f')
            for x in [-6.725,6.725]:b.flat(x,.962*s,.17,.052,.586,'304e5d')
        for x in [-6.78,-6.136]:
            b.post(x,-2.188,.145,.028,.784,IRON)
            b.post(x,-2.677,.246,.031,.539,IRON)
            b.beam((x,-2.677,.78),(x,-2.514,.941),.058,IRON)
            b.beam((x,-2.52,.934),(x,-2.2,.933),.058,IRON)

def pool_closed(b):
    # Dry neutral infill in the later model. The 2021 plan establishes the
    # footprint and disuse, but it cannot give a surface colour.
    with b.at(-1.28,-.36,.039):
        b.flat(0,0,.176,14.857,5.057,'88857c')
        for i in range(1,10):b.flat(-7.4+1.48*i,0,.181,.034,4.982,'706f62')
