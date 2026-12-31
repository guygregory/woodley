"""The George, part of Loddon Bridge. Exterior evidence B01, B05, B27–29.

Local x points along the frontage towards the river. The front wall is at
y = -6.1. The measured elevations give the sizes of the main bays, not a
date for all the features. Earlier and later groups are scheduled separately.
"""
from masonry import *
from rivermead import block

WALL='a86548'
OLD='935a43'
FIRE='b76440'
THATCH='764135'
TRIM='3c332b'
FRAME='eee5cc'
DRESSED='d4b997'
DARKGLASS='334449'
INK='272c2d'
SAGE='6a7d73'
STONEWORK='987a5c'
TILE_RED='a35336'


def lettering(b,words,x,y,z,w,h,col):
    # Use Blender's built-in typeface as raised geometry, including counter
    # holes. This is lettering only. No photograph, emblem or logo is used.
    font=bpy.data.curves.new('Lettering',type='FONT')
    font.body=words
    font.align_x='CENTER'
    font.align_y='CENTER'
    font.resolution_u=4
    font.extrude=.017
    font.space_character=1.08
    obj=bpy.data.objects.new('Temporary type',font)
    bpy.context.scene.collection.objects.link(obj)
    ev=obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh=ev.to_mesh()
    points=[v.co.copy() for v in mesh.vertices]
    X,Y,Z=zip(*points)
    sx=w/(max(X)-min(X));sy=h/(max(Y)-min(Y))
    dx=(min(X)+max(X))/2;dy=(min(Y)+max(Y))/2
    def vertex(i):
        a,c,d=points[i]
        return (x+(a-dx)*sx,y-d,z+(c-dy)*sy)
    for face in mesh.polygons:
        b.face([vertex(i) for i in face.vertices],col)
    ev.to_mesh_clear()
    bpy.data.objects.remove(obj,do_unlink=True)
    bpy.data.curves.remove(font)


def sash(b,x,y,z,w=1.78,h=1.62,three=True):
    # A broader middle light and two narrow side lights at the front.
    b.box(x,y-.015,z-.045,w+.133,.104,h+.086,'473836')
    divisions=[(-.378,.213),(.0,.486),(.378,.213)] if three else [(0,.98)]
    for cx,sw in divisions:
        b.window(x+cx*w,y-.081,z,w*sw,h,FRAME,2 if three and cx==0 else 1 if three else 3,4,False,DARKGLASS)
    b.box(x,y-.149,z+h*.497,w,.077,.052,'eddeca')
    b.box(x,y-.145,z-.101,w+.21,.218,.088,DRESSED)
    b.box(x,y-.079,z+h+.071,w+.157,.16,.153,OLD,BRICK)


def stack(b,x,y,width,depth,base,top,count=1):
    b.box(x,y,base,width,depth,top-base,OLD,BRICK)
    b.box(x,y,top-.27,width+.069,depth+.072,.16,'714132',BRICK)
    b.box(x,y,top-.093,width+.133,depth+.154,.096,COPING)
    b.box(x,y,top,width+.088,depth+.11,.053,STONE)
    for i in range(count):
        xx=x+(i-.5*(count-1))*width/count
        b.post(xx,y,top+.039,.158,.471,'be6a42',10,.136)
        b.post(xx,y,top+.469,.16,.076,'6a4030',10)
        b.post(xx,y,top+.54,.116,.01,'312c27',10)


def lantern(b,x,y,z):
    b.box(x,y-.19,z+.27,.043,.393,.073,INK)
    b.post(x,y-.35,z-.05,.087,.28,'eac37a',4,.136,.25*pi)
    b.post(x,y-.35,z+.21,.153,.119,INK,4,.04,.25*pi)
    b.post(x,y-.35,z-.082,.102,.057,INK,4,.09,.25*pi)
    for s in [-1,1]:
        b.beam((x+.06*s,y-.414,z-.04),(x+.098*s,y-.448,z+.238),.019,INK)


def frontage(b):
    # Three bays, a narrow secondary door to the left, an east hip and a
    # partly framed west gable. B27 gives c. 13 m across the principal front.
    x0,x1=-7.68,5.39
    y0,y1=-6.10,-.86
    z=5.09
    mx,my=(x0+x1)*.5,(y0+y1)*.5
    b.box(mx,my,-1.33,x1-x0,y1-y0,z+1.33,WALL,BRICK,top=False)
    b.box(mx,my,-.76,x1-x0+.108,y1-y0+.098,1.07,OLD,BRICK,top=False)
    for h in [2.68,2.82]:
        b.box(mx,my,h,13.205,5.37,.079,OLD,BRICK)
    v=[(x,y,z) for x,y in rectangle(mx,my,13.56,5.81)]
    p,q=(x0-.24,my,8.23),(2.96,my,8.23)
    b.face([v[0],v[1],q,p],TILE_RED,TILE)
    b.face([v[1],v[2],q],'96482f',TILE)
    b.face([v[2],v[3],p,q],'9a5038',TILE)
    b.face([v[3],v[0],p],WALL,BRICK)
    b.box(mx,my,z-.12,13.57,5.81,.13,TRIM,top=False,base=True)
    b.beam(p,q,.178,COPING)
    for a,u in [(v[0],p),(v[3],p),(v[1],q),(v[2],q)]:
        b.beam(a,u,.15,TRIM if a[0]<0 else COPING)
    with b.at(x0-.265,my,-pi/2):
        # The car park photograph shows framing to one side of the stack.
        for i in range(3):
            u=-2.15+i*.746
            b.box(u,-.051,z,.081,.077,3.05-abs(u)*1.061,TRIM,TIMBER)
        b.box(-1.30,-.043,z+.039,2.59,.083,.102,TRIM,TIMBER)
        b.box(-.993,-.052,z+.925,1.65,.079,.092,TRIM,TIMBER)
        b.beam((-.31,-.072,z+.86),(-1.41,-.072,z+1.45),.066,TRIM)
    # Stepped cheek of the west chimney against the gable.
    b.box(-7.96,-3.89,-.56,.86,1.68,4.07,OLD,BRICK)
    b.box(-7.91,-3.99,3.51,.84,1.48,1.31,OLD,BRICK)
    b.box(-7.87,-4.02,4.82,.84,1.27,1.06,OLD,BRICK)
    stack(b,-7.48,-4.17,.901,.92,4.69,8.73,2)
    for x in [-4.44,2.78]:
        for h in [.79,3.36]:sash(b,x,y0,h,1.84,1.62 if h<2 else 1.47)
    sash(b,-.80,y0,3.36,.94,1.47,False)
    # Six panels, a three-pane fanlight and a shallow projecting hood.
    with b.at(-.80,y0):
        b.box(0,-.052,-.037,1.27,.156,2.61,'3b3129')
        b.box(0,-.14,.003,1.044,.09,1.96,'292d29')
        for x in [-.239,.239]:
            for h in [.14,.754,1.357]:
                b.box(x,-.201,h,.409,.038,.508,'585246')
                b.box(x,-.226,h+.037,.343,.028,.424,'333832')
            b.beam((x*1.94,-.142,2.17),(x*1.94,-.51,2.482),.081,DRESSED)
        b.window(0,-.126,1.99,1.08,.463,FRAME,3,1,False)
        b.box(0,-.34,2.493,1.64,.723,.083,'b4987c',base=True)
        b.box(0,-.34,2.575,1.72,.79,.079,FRAME)
        b.box(0,-.34,2.655,1.78,.82,.038,'6f6656')
        b.post(.388,-.278,.867,.047,.093,'e0a656')
        b.box(0,-.49,-.213,1.48,.78,.249,STONE)
    b.door(-6.62,y0,.045,.867,2.02,'4a3c31')
    for x in [-7.41,5.24]:
        b.post(x,y0-.16,-.51,.055,5.66,INK,7)
        b.beam((x,y0-.15,4.53),(x,y0-.351,5.056),.114,INK)
    b.beam((-7.762,y0-.332,4.97),(5.58,y0-.332,4.97),.099,INK)
    with b.at(x1,my,pi/2):
        sash(b,0,0,3.36,1.095,1.552,False)
        sash(b,0,0,.776,1.562,1.539)


def bay(b,x,y):
    # Canted bay on the riverside, set into the ground floor.
    points=[(-1.23,0),(-.748,-.579),(.748,-.579),(1.23,0)]
    with b.at(x,y):
        b.shell(points,-.65,1.207,OLD,BRICK)
        b.shell(points,.55,1.526,TRIM)
        for (u,v),(k,j) in zip(points,points[1:]):
            length=hypot(k-u,j-v)
            with b.at((u+k)/2,(v+j)/2,atan2(j-v,k-u)):
                b.window(0,-.021,.616,length-.056,1.40,FRAME,2 if length>1 else 1,4,False)
        b.shell([(u*1.075,v*1.126) for u,v in points],2.082,.119,TRIM)
        b.box(0,-.27,.511,2.415,.597,.093,DRESSED)


def return_wing(b):
    # A second parallel hip, then a lower return into the yard. The maps
    # constrain the envelope more reliably than they date individual bays.
    block(b,-1.19,1.38,13.16,5.51,5.057,2.23,THATCH,WALL)
    block(b,-4.39,5.48,6.61,7.51,4.472,2.04,'774531',OLD)
    with b.at(5.397,0,pi/2):
        sash(b,1.38,0,3.33,1.09,1.55,False)
        bay(b,1.32,0)
        bay(b,-3.36,0)
        sash(b,-1.16,0,.691,.839,1.371,False)
    stack(b,-1.15,1.15,.735,.741,5.74,8.017)
    stack(b,-4.79,5.34,.653,.688,5.16,7.421)
    with b.at(-7.786,2.42,-pi/2):
        for x in [-2.64,.026]:
            sash(b,x,0,3.17,1.211,1.01,False)
        for x in [-2.81,-.188]:sash(b,x,0,.713,1.738,1.43)
    with b.at(-4.4,9.245,pi):
        sash(b,0,0,3.11,1.529,.98)
        b.door(0,0,.012,1.45,2.273)
    with b.at(-1.082,6.017,pi/2):
        sash(b,0,0,2.947,1.13,1.11,False)
    # Lower infill to the north-east of the hipped roofs.
    block(b,2.21,5.89,6.32,3.76,2.85,0,wall=OLD)
    with b.at(5.393,5.911,pi/2):
        sash(b,.22,0,.95,1.412,.98)


def car_park(b):
    # Northern dining wing with pitched ends and a projecting gabled lobby.
    # Scale and positions interpreted from B27/B28. No interiors modelled.
    block(b,-11.45,20.99,15.53,7.81,3.04,2.47,THATCH,OLD,False)
    block(b,-3.22,19.88,6.53,9.31,3.19,2.44,THATCH,WALL,False)
    block(b,-5.28,12.47,12.1,6.02,3.09,2.48,'784835',OLD,False)
    block(b,-4.72,8.46,7.43,3.03,2.86,0,wall=OLD)
    block(b,1.53,12.49,3.01,2.94,2.868,1.409,'82503e',OLD,False)
    with b.at(.051,19.83,pi/2):
        for x in [-2.412,0,2.412]:
            sash(b,x,0,.768,1.743,1.907)
    with b.at(3.054,12.487,pi/2):
        b.door(0,0,.147,1.487,2.426,'374545')
        for s in [-1,1]:
            b.window(.42*s,0,.765,.542,1.503,FRAME,2,4)
            b.box(1.301*s,-.103,-.421,.208,.236,3.2,'aa765c',BRICK)
            b.beam((1.47*s,-.13,2.85),(0,-.13,4.31),.125,SILL)
        lantern(b,0,0,2.78)
        b.box(0,-.31,-.12,2.46,1.09,.235,STONE)
    with b.at(-11.342,12.462,-pi/2):
        for x in [-1.18,1.182]:
            sash(b,x,0,1.171,.898,.964,False)
            lantern(b,x*2.075,0,2.366)
    for x in [-15.38,-9.71,-6.88]:
        b.window(x,17.054,1.512,1.18,.599,FRAME,3,2,False)
    stack(b,-6.02,12.55,.412,.514,4.3,6.142)
    # Plain walls, timber doors and dark fascias on the yard side.
    block(b,-13.19,18.31,6.44,3.6,3.93,0,wall=WALL)
    for x in [-15.17,-13.22]:
        b.door(x,16.489,.138,1.721,2.703,WOOD)
    b.box(-12.85,16.414,3.266,6.422,.196,.122,TRIM)
    b.box(-15.655,20.84,4.653,.201,.25,1.321,IRON)
    for q in range(4):b.box(-15.655,20.84,5.847+q*.065,.296,.34,.021,IRON)


def hanging_basket(b,x,y,z):
    # Coloured flower clusters with iron brackets. No image textures.
    b.beam((x,y,z+.525),(x,y-.446,z+.525),.034,INK)
    b.beam((x,y,z+.23),(x,y-.303,z+.523),.032,INK)
    b.post(x,y-.396,z-.305,.178,.286,'71432e',10,.324)
    for j in range(3):
        a=2*pi*j/3
        b.beam((x,y-.429,z+.558),(x+.314*cos(a),y-.416+.31*sin(a),z-.009),.017,INK)
    rand=Random(76)
    for j in range(19):
        a=2*pi*j/19;r=.301*rand.uniform(.71,1.16)
        X=x+r*cos(a);Y=y-.378+r*sin(a)
        h=z+rand.uniform(-.238,.012)
        b.post(X,Y,h,.102,.308,'516938' if j%3 else '3e6036',5,.037)
        b.post(X+.029,Y-.045,h+.054,.073,.111,('cc4664','e271a5','d44773','be475f')[j%4],6,.039)


def exterior(b):
    # The later signage and west porch are dated by the street photograph.
    with b.at(-7.977,-5.404,-pi/2):
        for word,z,w,h in [('The',5.018,1.078,.394),('George',4.48,1.672,.476)]:
            lettering(b,word,0,-.018,z,w,h,WHITE)
        b.box(.128,.009,2.425,1.61,.124,.107,TRIM)
    lettering(b,'The George',-.811,-6.239,2.913,2.354,.337,FRAME)
    for x in [-5.988,-2.61,1.142,4.415]:
        hanging_basket(b,x,-6.143,1.827)
    for x in [-2.594,.946]:
        b.box(x,-6.189,1.724,.567,.13,.634,'544a36')
        b.front(x,-6.264,1.837,.459,.42,'8c744a')
    with b.at(-7.61,-.47,-pi/2):
        b.box(0,-.943,2.407,9.261,2.469,.202,INK,base=True)
        b.box(0,-1.009,2.599,9.373,2.381,.041,'534e48')
        b.box(2.916,-.912,-.492,3.236,1.674,2.913,OLD,BRICK)
        for x in [2.035,3.93]:
            b.window(x,-1.768,1.051,1.068,.694,FRAME,3,2)
            hanging_basket(b,x,-1.807,1.041)
        for x in [-4.235,-1.41,1.33]:
            b.box(x,-2.042,-.602,.173,.214,3.041,TRIM,TIMBER)
        b.box(0,-.357,-.57,2.343,.42,2.987,OLD,BRICK)
        for j in [0,1]:
            xx=-.457+j*.897
            b.door(xx,-.557,.068,.891,2.179,'3c302a')
            b.window(xx,-.633,1.304,.694,.823,FRAME,2,3,False)
        lantern(b,0,-2.204,2.577)
    for j in range(4):trestle(b,-4.964+2.592*j,-7.558,.022,pi/2,'6a6e5e')
    rail(b,-8.647,-11.317,6.13,0)
    rail(b,-.647,-11.317,7.35,0)
    rail(b,6.69,-11.307,4.567,pi/2)
    # Tall freestanding sign. The internal shield is an interpretation.
    with b.at(4.48,-11.03,pi/2):
        for x in [-.666,.666]:
            b.post(x,0,-.474,.079,5.433,INK,8)
            b.post(x,0,4.959,.102,.132,INK,8,.046)
        b.box(0,0,2.815,1.249,.129,2.194,INK)
        for a in [0,pi]:
            with b.at(0,0,a):
                b.front(0,-.076,2.908,1.138,2.002,'ccad63')
                b.front(0,-.083,2.94,1.073,1.939,'293134')
                lettering(b,'The George',0,-.114,3.119,.942,.133,WHITE)
                b.front(0,-.093,3.308,.919,1.183,'45535b')
                b.face([(-.277,-.111,4.302),(-.267,-.111,3.82),(0,-.111,3.554),
                        (.279,-.111,3.819),(.296,-.111,4.304)],FRAME)
                b.front(0,-.126,3.699,.078,.601,COPING)
                b.front(0,-.126,4.042,.53,.079,COPING)
                b.front(0,-.107,4.686,.748,.036,FRAME)



def trestle(b,x,y,z,a=0,tint='61483a'):
    with b.at(x,y,a,z):
        for q in [-.676,.676]:
            for s in [-1,1]:
                b.beam((q,s*.63,-.125),(q,s*.13,.746),.107,tint,tex=TIMBER)
            b.box(q,0,.292,.116,1.73,.11,tint,TIMBER)
        for s in [-1,1]:
            for j in [0,1]:
                b.box(0,s*(.597+j*.152),.408,1.981,.138,.064,shade(tint,1.055),TIMBER)
            b.beam((0,0,.27),(.564*s,0,.704),.091,tint,tex=TIMBER)
        for j in range(5):
            b.box(0,(j-2)*.153,.731,2.014,.144,.065,shade(tint,1.103+j*.016),TIMBER)
            for u in [-.669,.669]:
                b.post(u,(j-2)*.153,.793,.017,.008,IRON,6)


def tables(b):
    # P03 shows a row of trestle tables, then others at an angle. This
    # captures the arrangement, not the original count or flood depth.
    for j in range(6):
        trestle(b,8.81+.071*j,5.94+j*2.144,0,pi*.5)
    for j in range(3):
        trestle(b,5.853,8.44+j*3.621,.027,-.21+j*.23)
    for y in [4.37,19.52]:
        b.post(9.28,y,-.372,.057,2.67,INK)
        b.post(9.28,y,-.365,.124,.741,INK)
        b.post(9.28,y,2.259,.144,.379,'dfc899',6,.197)
        b.post(9.28,y,2.639,.244,.182,INK,6,.022)


def decking(b):
    # B05 p.7 and B28. A timber deck is on the river side of the raised
    # wall. Short stairs join the patio on its north side.
    for j in range(26):
        b.box(9.21+j*.144,-2.391,-.186,.135,10.976,.119,'746453',TIMBER,base=True)
    b.box(8.864,-2.431,-1.041,.364,11.216,1.438,'9b8d72',BRICK,top='b2a586')
    b.box(8.864,-2.431,.397,.443,11.252,.108,'d4c5aa')
    rail(b,12.961,-7.903,11.02,pi/2)
    rail(b,8.963,-7.89,4.032,0)
    rail(b,10.519,3.129,2.421,0)
    for j in range(3):b.box(9.741,3.133+j*.33,-.581,1.274,.37,.48-j*.123,WOOD,TIMBER)
    for j in range(4):trestle(b,11.196,-6.435+2.604*j,-.087,0,SAGE)


def rail(b,x,y,l,a):
    with b.at(x,y,a):
        for j in range(1+round(l/1.66)):
            b.box(j*l/round(l/1.66),0,-1.41,.128,.129,2.334,'614e3e',TIMBER)
        for j in [.48,.875]:
            b.box(l*.5,0,j,l+.069,.104,.114,'705b48',TIMBER)


def willow(b):
    # Trunk, descending side branches and long narrow sprays. Compare
    # the canopy hanging down over the water in the flood photograph.
    from streets import sphere
    rng=Random(3751)
    bark='61523e'
    b.post(0,0,-1.42,.586,4.664,bark,9,.352)
    for j in range(9):
        a=j*2.39996
        x,y=cos(a),sin(a)
        z=rng.uniform(6.96,8.61)
        d=rng.uniform(2.91,4.35)
        knee=(x*1.246,y*1.246,4.51)
        tip=(d*x,d*y,z)
        b.beam((0,0,2.31),knee,.406,bark,tex=TIMBER)
        b.beam(knee,tip,.244,bark,tex=TIMBER)
        tone=('718b41','809a52','91a555','75903d')[j%4]
        sphere(b,(x*.75*d,y*.75*d,z+.072),(2.57,2.69,2.114),tone,2,.197)
        for k in range(9):
            q=a+.106*(k-4)
            r=d+rng.uniform(.182,1.287)
            X,Y=r*cos(q),r*sin(q)
            h=rng.uniform(.843,4.34)
            u=cos(q)*.264;v=sin(q)*.264
            colour=shade(tone,rng.uniform(.884,1.125))
            sphere(b,(X,Y,.52*(z+h)),(.412,.382,.62*(z-h)),colour,1,.143)
            for t in [-1,1]:
                b.face([(X-t*v,Y+t*u,z),(X+u-t*v,Y+v+t*u,h+.954),
                        (X+u,Y+v,h),(X+t*v,Y-t*u,z+.26)],shade(colour,.831 if t==-1 else .94),LEAF)
    sphere(b,(.121,-.171,8.454),(3.39,3.24,2.47),'869e4b',2,.182)
