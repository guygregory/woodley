"""The George, part of Loddon Bridge. Exterior evidence B01, B05, B27–28.

Local x points along the frontage towards the river. The front wall is at
y = -6.1. The measured elevations give the sizes of the main bays, not a
date for all the features. Earlier and later groups are scheduled separately.
"""
from masonry import *
from rivermead import block
from detail import rain, panel_door, reveal, ridge

WALL='a86548'
OLD='935a43'
FIRE='b76440'
THATCH='874936'
TRIM='3c332b'
FRAME='eee5cc'
DRESSED='d4b997'
DARKGLASS='334449'
INK='272c2d'
SAGE='6a7d73'
STONEWORK='987a5c'
TILE_RED='985039'
FRONT='4b5861'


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
        reveal(b,x+cx*w,y-.133,z,w*sw,h,FRAME,.036)
        b.front(x+cx*w,y-.174,z+h*.497-.018,w*sw-.06,.016,'473f38')
    b.box(x,y-.149,z+h*.497,w,.077,.052,'eddeca')
    b.box(x,y-.145,z-.101,w+.21,.218,.088,DRESSED)
    b.front(x,y-.256,z-.089,w+.16,.017,'74614a')
    for s in [-1,1]:
        b.box(x+s*w*.468,y-.141,z-.18,.131,.181,.088,shade(DRESSED,.872))
    b.box(x,y-.079,z+h+.071,w+.157,.16,.153,OLD,BRICK)
    for j in range(1,10):
        u=x-w*.5+j*w/10
        b.beam((u,y-.164,z+h+.004),(u+(u-x)*.11,y-.164,z+h+.146),.008,'b09276')
    for k in (-1,1):
        b.box(x+k*w*.489,y-.136,z,.048,.071,h,'362d29')


def stack(b,x,y,width,depth,base,top,count=1):
    b.box(x,y,base,width,depth,top-base,OLD,BRICK)
    b.box(x,y,top-.27,width+.069,depth+.072,.16,'714132',BRICK)
    b.box(x,y,top-.093,width+.133,depth+.154,.096,COPING)
    b.box(x,y,top,width+.088,depth+.11,.053,STONE)
    b.box(x,y,top-.381,width+.034,depth+.037,.065,shade(OLD,.83),BRICK)
    for i in range(count):
        xx=x+(i-.5*(count-1))*width/count
        b.post(xx,y,top+.046,.197,.052,'847263',12,.166)
        b.post(xx,y,top+.091,.158,.386,'b46341',14,.136)
        for height in [.115,.404]:
            b.post(xx,y,top+height,.157,.029,'9a5234',14)
        b.post(xx,y,top+.466,.163,.077,'7e4833',14)
        b.post(xx,y,top+.542,.157,.009,'a75d3d',14)
        b.post(xx,y,top+.549,.119,.008,'261f1b',14)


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
    b.beam(p,q,.154,COPING)
    ridge(b,(p[0]+q[0])*.5,my,8.23,q[0]-p[0],'914932')
    for j in range(16):
        x=5.625-.159*j
        for k in (-1,1):
            b.beam((x,my+k*(2.91-.181*j),z+.196*j),(x-.15,my+k*(2.74-.181*j),z+.196*j+.181),.171,shade('a26446',1.02-.051*(j%3)),.15)
    rain(b,mx,y0-.292,5.062,13.65,(),INK)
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
        for h in [.39,2.14,3.73,4.46]:
            b.post(x,y0-.16,h,.073,.056,'4b4942',10)
            b.box(x,y0-.082,h,.224,.099,.047,INK)
        b.beam((x,y0-.16,.231),(x,y0-.313,.127),.109,INK)
    for i in range(16):
        b.box(-7.48+i*.852,y0-.416,4.909,.047,.142,.103,'48453f')
    b.beam((-7.762,y0-.332,4.97),(5.58,y0-.332,4.97),.099,INK)
    # Lead at the junction of the tall stack and the old plain tiles.
    b.beam((-7.55,-4.69,7.146),(-7.55,-3.517,8.275),.99,'88847d',.133)
    with b.at(x1,my,pi/2):
        rain(b,0,-.257,5.057,5.751,(),INK)
        sash(b,0,0,3.36,1.095,1.552,False)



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
    block(b,-1.19,1.38,13.16,5.51,5.057,2.775,THATCH,WALL)
    ridge(b,-1.19,1.38,7.832,7.65,shade(THATCH,1.09))
    block(b,-4.39,5.48,6.61,7.51,4.472,2.04,'774531',OLD)
    with b.at(5.397,0,pi/2):
        sash(b,1.38,0,3.33,1.09,1.55,False)

        rain(b,1.46,-.259,5.059,5.73,(2.51,),INK)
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
    with b.at(-4.411,9.46,pi):rain(b,0,0,4.457,6.97,(2.94,),INK)
    # Lower infill to the north-east of the hipped roofs.
    block(b,2.21,5.89,6.32,3.76,2.85,0,wall=OLD)
    with b.at(5.393,5.911,pi/2):
        sash(b,.22,0,.95,1.412,.98)


def first_windows(b):
    with b.at(5.397,0,pi/2):
        for u in (1.32,-3.36):sash(b,u,0,.792,1.662,1.539)

def projections(b):
    with b.at(5.446,0,pi/2):
        for u in (1.32,-3.36):
            bay(b,u,0)
            b.box(u,-.35,2.218,2.638,.78,.067,'61574d')
            for s in (-1,1):b.box(u+s*1.188,-.048,.56,.083,.112,1.537,TRIM)

def north_roofs(b):
    # The 1959 and 1974 outlines overlap the two pitched ranges of K63
    # and K64 to within about a metre. Use the same eaves for each.
    for x,y,w,d,h,r in [(-11.45,20.99,15.53,7.81,3.04,2.47),(-3.22,19.88,6.53,9.31,3.19,2.44)]:
        b.box(x,y,-1.278,w,d,h+1.278,OLD,BRICK,top=False)
        b.hip(x,y,h,w,d,r,'575454',0,OLD,tex=SLATE)
    rain(b,-12.417,16.901,3.054,14.13,(-6.321,3.92),INK)
    with b.at(-11.38,25.1,pi):rain(b,0,0,3.062,16.002,(-6.837,5.16),INK)
    with b.at(-19.28,20.99,-pi/2):
        b.beam((-4.05,-.124,3.046),(0,-.124,5.54),.117,TRIM)
        b.beam((4.05,-.124,3.046),(0,-.124,5.54),.117,TRIM)
        b.window(.5,0,1.24,1.13,.786,FRAME,3,2,False)
        for q in (-1.85,1.85):
            b.front(q,-.041,2.157,.61,.233,TRIM)
            for k in range(4):b.box(q,-.059,2.161+k*.058,.612,.059,.021,'957463')


def outbuildings(b):
    north_roofs(b)
    # Interpret the pre-alteration range as a cart or stable yard. There
    # is no claim about what each bay held.
    for j in range(4):
        x=-17.46+j*3.161
        b.front(x,17.019,.01,2.639,2.438,'3e3832')
        b.box(x,16.955,2.406,2.745,.22,.21,'af8765',TIMBER)
        for k in (-1,1):
            u=x+.639*k
            b.box(u,16.992,.019,1.233,.102,2.345,'614635',TIMBER)
            for h in (.346,2.077):
                b.box(u,16.932,h,1.177,.061,.105,'907055',TIMBER)
                b.box(u+.213*k,16.888,h+.021,.661,.031,.066,IRON)
            b.beam((u-.537*k,16.923,.442),(u+.537*k,16.923,2.047),.062,'866145',.098)
    with b.at(.061,19.77,pi/2):
        for x in (-2.576,2.576):b.window(x,0,1.177,1.161,.95,FRAME,3,2)
        panel_door(b,0,0,.061,1.221,2.15,'654632',FRAME)
    with b.at(-11.26,25.012,pi):
        for j in range(-2,3):b.window(j*3.15,0,1.609,.956,.617,FRAME,3,2)
    for x in (-13.925,-.97):
        b.post(x,13.516,-.772,.121,2.06,'674937')
        b.post(x,13.516,1.259,.136,.149,'514337',8,.06)
    b.beam((-13.925,13.516,.97),(-.97,13.516,.97),.125,'7e5a3f')

def car_park(b):
    # Northern dining wing with pitched ends and a projecting gabled lobby.
    # Scale and positions interpreted from B27/B28. No interiors modelled.
    north_roofs(b)
    b.box(-5.28,12.47,-1,12.1,6.02,4.09,OLD,BRICK,top=False)
    b.hip(-5.28,12.47,3.09,12.1,6.02,2.48,'665a52',0,OLD,tex=SLATE)
    block(b,-4.72,8.46,7.43,3.03,2.86,0,wall=OLD)
    block(b,1.53,12.49,3.01,2.94,2.868,1.409,'82503e',OLD,False)
    with b.at(.051,19.83,pi/2):
        for x in [-2.412,0,2.412]:
            b.front(x,-.035,.021,1.902,2.42,TRIM)
            for s in (-1,1):
                b.box(x+s*.45,-.063,.048,.887,.095,2.282,'3b4347',TIMBER)
                b.window(x+s*.45,-.122,.617,.766,1.566,'465057',2,3,False)
                b.box(x+.096*s,-.21,.916,.156,.053,.039,'d4ae62')
            for j in range(-8,9):
                u=x+j*.119
                b.beam((u,-.059,2.445-.075*(j/8)**2),(u+.008*j,-.059,2.668-.078*(j/8)**2),.083,'a76850' if j%2 else 'b27152',.106)
        rain(b,0,-.236,3.206,9.733,(-4.184,3.965),INK)
        for u in (-3.679,3.683):hanging_basket(b,u,-.061,1.986)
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
    with b.at(-11.427,12.467,-pi/2):
        b.box(0,-.055,2.671,3.24,.156,.161,TRIM)
        b.box(0,-.061,3.59,2.93,.107,.759,TRIM)
        for j in range(-3,4):b.window(j*.381,-.127,3.66,.36,.617,FRAME,1,2,False)
        for k in (-1,1):
            b.beam((k*3.197,-.114,3.069),(0,-.114,5.603),.177,TRIM,.147)
    with b.at(-11.14,24.956,pi):
        for u in (-5.79,-2.41,1.814,5.383):b.window(u,0,1.38,1.184,1.04,TRIM,3,2)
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
    for j in range(4):trestle(b,-4.964+2.592*j,-7.558,.022,pi/2,'6a6e5e')
    rail(b,-8.647,-11.317,6.13,0)
    rail(b,-.647,-11.317,7.35,0)
    rail(b,6.69,-11.307,4.567,pi/2)
    # Tall freestanding sign. The internal shield is an interpretation.
    with b.at(4.48,-11.03,pi/2):
        for x in [-.666,.666]:
            b.post(x,0,-.88,.079,5.839,INK,8)
            b.post(x,0,4.959,.102,.132,INK,8,.046)
        b.box(0,0,2.815,1.249,.129,2.194,INK)
        for a in [0,pi]:
            with b.at(0,0,a):
                b.front(0,-.076,2.908,1.138,2.002,'cdccc1')
                b.front(0,-.083,2.94,1.073,1.939,'303439')
                lettering(b,'The George',0,-.114,3.119,.942,.133,WHITE)
                b.front(0,-.093,3.308,.989,1.437,'434852')
                # Simplified highlights on a suit of armour, shield and lance.
                b.face([(-.19,-.106,4.223),(-.18,-.106,3.59),(.311,-.106,3.58),
                        (.18,-.106,4.258),(.046,-.106,4.432)],'c9cdd5')
                b.face([(-.137,-.115,4.23),(.175,-.115,4.237),(.167,-.115,4.52),
                        (.05,-.115,4.64),(-.118,-.115,4.497)],'ddddde')
                b.front(.019,-.119,4.38,.269,.041,'363737')
                b.beam((-.207,-.132,3.84),(-.34,-.132,4.694),.046,FRAME)
                b.face([(-.04,-.119,4.014),(-.07,-.119,3.71),(.045,-.119,3.414),
                        (.42,-.119,3.658),(.456,-.119,3.873)],'e3e2e0')
                b.front(.181,-.128,3.583,.072,.332,'5d6370')
                b.front(.18,-.128,3.719,.411,.059,'5d6370')
                b.front(0,-.107,4.686,.748,.036,FRAME)
        b.box(0,0,5.01,1.57,.193,.357,INK)
        for j in range(-7,8):
            b.box(.071*j,0,5.351,.072,.178,.24*sqrt(1-(j/7.05)**2),INK)
        for y in (-.103,.103):b.box(0,y,5.164,.935,.015,.039,FRAME)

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


def tables(b,later=False):
    # P03 shows a row of trestle tables, then others at an angle. This
    # captures the arrangement, not the original count or flood depth.
    for j in range(6):
        trestle(b,8.81+.071*j,5.94+j*2.144,0,pi*.5)
    if later:back_garden(b)
    else:
        for j in range(3):trestle(b,5.853,8.44+j*3.621,.027,-.21+j*.23)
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
    from planting import leafmass as sphere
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


def porch(b):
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

def inn_board(b):
    # A light standard and dark board in B16. Its painted subject is not legible.
    with b.at(3.63,-10.62,pi/2):
        b.box(-.69,0,-.83,.169,.171,5.59,'e7ddc7',TIMBER)
        b.box(-.137,0,4.384,1.78,.167,.17,'e7ddc7',TIMBER)
        b.beam((-.644,0,3.752),(.192,0,4.411),.126,'d6cabb')
        b.post(-.69,0,4.733,.127,.14,'e3d7b8',8,.036)
        for u in (-.282,.387):b.box(u,0,4.068,.033,.041,.363,IRON)
        b.box(.06,0,2.921,1.09,.16,1.19,'ddd1b4')
        for a in (0,pi):
            with b.at(.06,0,a):
                b.front(0,-.087,2.969,.993,1.092,'49473d')
                lettering(b,'George',0,-.105,3.217,.754,.14,'ddc597')
                b.front(0,-.099,3.741,.61,.041,'c8b079')

def old_fence(b):
    # Older river-side enclosure, see the view in snow and K62.
    for y in (-7.88,2.82):
        rail(b,6.47,y,6.183,0)
    for j in range(9):
        y=-7.9+1.345*j
        b.box(12.65,y,-1.6,.148,.154,2.51,'8c8470',TIMBER)
    for h in (.32,.58,.896):
        b.box(12.65,-2.519,h,.109,10.773,.116,'827c66',TIMBER)
    b.box(9.76,-2.57,-.91,5.989,10.604,.902,'756856',TIMBER,top='988b77')
    for j in range(21):
        b.box(6.567+.304*j,-2.53,.005,.007,10.647,.005,'746657')

def green_sign(b):
    # The older rectangular board and light fence use K62 and the inset
    # photograph in K68 as guides. Wording and paint are interpreted.
    rail(b,-8.647,-11.317,6.13,0)
    rail(b,-.647,-11.317,7.35,0)
    with b.at(4.36,-10.991,pi/2):
        b.box(-.91,0,-.877,.165,.204,6.42,'39483e',TIMBER)
        b.box(-.058,0,5.23,2.019,.149,.133,'38443c')
        for k in (-1,1):b.box(k*.42,0,4.77,.037,.042,.517,IRON)
        b.box(0,0,3.196,1.353,.142,1.696,'31382d')
        for a in (0,pi):
            with b.at(0,0,a):
                b.front(0,-.077,3.265,1.218,1.544,'657951')
                b.front(0,-.087,3.934,.856,.604,'9e714f')
                lettering(b,'The George',0,-.104,3.576,1.013,.147,'f6deac')
    b.box(-.8,-6.293,2.618,2.39,.14,.661,'5b6845')
    lettering(b,'The George',-.8,-6.388,2.948,2.141,.324,FRAME)
    with b.at(-7.992,-5.47,-pi/2):
        b.box(0,-.032,4.12,1.772,.15,1.193,'596641')
        for txt,z in [('The',4.951),('George',4.541)]:
            lettering(b,txt,0,-.126,z,1.363 if txt=='George' else .92,.374,FRAME)

def arbour(b):
    # A timber screen photographed from the bridge in July 2022.
    # Use the later photographs for vines and the row of hanging lights.
    for y in (-7.81,-2.39,3.07):
        for x in (9.38,12.814):b.box(x,y,-.23,.161,.161,2.872,'85694c',TIMBER)
        b.box(11.12,y,2.533,3.92,.202,.187,'917657',TIMBER)
        for k in (-1,1):
            b.beam((11.09+k*1.72,y,1.915),(11.09+k*1.083,y,2.579),.136,'927657')
    for x in (9.41,12.79):b.box(x,-2.35,2.58,.167,11.581,.167,'80684f',TIMBER)
    for j in range(8):
        b.box(11.067,-7.842,.42+j*.262,3.403,.127,.237,'a5845e' if j%3 else '977554',TIMBER)
    for j in range(21):
        b.box(11.081,-7.81+j*.543,2.728,3.994,.093,.136,'967758',TIMBER)
    for y in (3.46,10.39,17.31,24.23):
        b.post(10.624,y,-.911,.087,3.515,'8e7457')
        if y>4:
            for i in range(8):
                t=i/8
                z=lambda a:2.509-1.04*a*(1-a)
                u=y-6.92+i*.865
                b.beam((10.624,u,z(t)),(10.624,u+.865,z(t+.125)),.019,'434436')
                b.post(10.624,u,z(t)-.103,.045,.082,'f2e7b6',6,.026)

def parasol(b,x,y,h,r,tint):
    b.post(x,y,-.267,.036,h+.468,IRON)
    b.post(x,y,-.066,r*.25,.142,IRON)
    for j in range(8):
        def pt(i,z):return (x+r*cos(pi*i/4),y+r*sin(pi*i/4),z)
        p,q=pt(j,h),pt(j+1,h)
        b.face([p,q,(x,y,h+.326)],shade(tint,.978+.05*(j%2)))
        b.face([pt(j,h-.086),pt(j+1,h-.086),q,p],shade(tint,.93))
        b.beam((x,y,h-.112),p,.024,IRON)
    b.post(x,y,h+.282,.072,.172,IRON,8,.042)

def back_garden(b):
    def seat():
        col='826347'
        b.box(0,0,.411,.471,.517,.07,col,TIMBER,base=True)
        for s in (-1,1):
            for u in (-1,1):
                b.box(u*.199,s*.2,-.046,.055,.058,.94 if s>0 else .46,col,TIMBER)
        for i in range(-2,3):b.box(.092*i,.205,.502,.065,.047,.354,col,TIMBER)
        b.box(0,.209,.829,.53,.061,.086,col,TIMBER)
    for j in range(4):
        with b.at(5.569,7.734+j*3.726,(j%2-.5)*.241):
            for u in (-.576,.576):
                for v in (-.382,.382):b.box(u,v,-.056,.092,.087,.81,'80694c',TIMBER)
            for i in range(-3,4):b.box(i*.193,0,.717,.184,.943,.065,'9d8261',TIMBER)
            b.box(0,0,.771,.189,.189,.142,'b68761')
            for u in (-.432,.432):
                for s in (-1,1):
                    with b.at(u,s*.845,pi if s<0 else 0):seat()
            parasol(b,.3,.102,2.041,1.437,'706f65' if j%2 else 'd8cfb6')

def front_sunshades(b):
    for i in (0,2):
        parasol(b,-4.964+i*2.592,-7.558,2.09,1.348,'325997')
    for x in (-4.467,2.781):
        for j in range(9):
            p=x+(j-4)*.197
            b.box(p,-6.418,.386,.19,.443,.336,'715440',TIMBER)
            b.post(p,-6.461,.718,.161,.242,'61733f',7,.052)
    with b.at(-10.94,-8.04,-.54):
        for x in (-.466,.466):b.beam((x,-.33,-.433),(x,.06,1.497),.078,'776b5a')
        b.box(0,0,.049,.964,.089,1.352,'514737')
        b.front(0,-.052,.139,.856,1.184,'303437')
        for j,t in enumerate(('Riverside','Courtyard','Beer Garden')):
            lettering(b,t,0,-.066,1.076-j*.264,.691,.116,FRAME)


def punt(b):
    """A summer punt below the inn, following the account in V23."""
    plank='966743'
    b.box(0,0,-.139,5.32,1.147,.176,'79543e',TIMBER,base=True)
    for j in range(8):b.box(0,(j-3.5)*.136,.037,5.05,.128,.035,shade(plank,1+.021*j),TIMBER)
    for s in [-1,1]:
        b.box(0,.556*s,.021,5.53,.072,.328,plank,TIMBER)
        b.box(0,.556*s,.35,5.62,.09,.066,'c69c71',TIMBER)
        b.box(0,.595*s,.19,5.495,.018,.029,'e2c995')
        b.box(s*2.66,0,-.077,.112,1.079,.439,'91644a',TIMBER)
        for x in [-2,-1.58,-.752,0,.752,1.582,2]:
            b.box(x,.478*s,.044,.065,.08,.291,'7e4c33')
            b.box(x,0,.044,.094,1.008,.067,'714634',TIMBER)
        for j in range(4):
            b.box(s*(2.114+j*.153),0,.34,.146,1.061,.068,'b3885c',TIMBER)
        for j in range(3):
            b.box(s*(.44+j*.151),0,.214,.148,1.034,.04,'ad7952',TIMBER)
            b.box(s*1.3,0,.112+j*.115,.055,1.012,.089,'ab8659',TIMBER)
        b.box(s*1.298,0,.439,.065,1.053,.055,'724d38')
    b.beam((-2.31,-.43,.44),(2.24,-.43,.442),.045,'b89366',.051,TIMBER)
    for s in [-1,1]:
        b.beam((-2.31,-.429,.44),(-2.41,-.427+s*.049,.44),.038,IRON)


def kingcups(b):
    # Yellow spring flowers and associated foliage in the wet margin.
    for j in range(28):
        with b.at(b.rand.uniform(-.88,.88),b.rand.uniform(-.33,.33),b.rand.random()*6.28):
            h=b.rand.uniform(.18,.47)
            col=b.rand.choice(['647d39','79963e','6e8634','678038'])
            for s in [-1,1]:
                b.face([(-.034,0,-.185),(.044,0,-.155),(.096,s*.063,h*.8),
                       (.063,.15*s,h),(-.052,.13*s,h),(-.084,.087*s,h*.84)],col)
            if j%3==1:
                b.post(0,0,-.19,.009,h+.26,'627b34',4)
                for i in range(5):
                    with b.at(0,0,i*2*pi/5,h+.07):
                        b.face([(0,0,0),(.034,-.029,.013),(.052,0,.02),(.024,.029,.017)],'ffcf2a')
                b.post(0,0,h+.074,.015,.016,'e7a612',6)
