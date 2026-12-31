"""Active play at Woodford Park. K52–K58. Metric public exteriors.

The ramp profiles follow the Wheelscape drawing checked against the
photographs. Colour and grouping of the smaller play assets are illustrative.
"""
from masonry import *
from square import bench_arc

LIME='89b942'
STEEL='6d777c'
GRAPHITE='394041'
GREEN='528433'
DECK='b28146'
ZINC='adb5ac'
SUN='d3d427'
CONC='bfb09b'
PATH='b3a492'

def ramp(b,x,y,d,section):
    # Section points traverse a bank along its direction of travel.
    with b.at(x,y):
        for (u,z),(v,t) in zip(section,section[1:]):
            b.face([(u,-d/2,z),(v,-d/2,t),(v,d/2,t),(u,d/2,z)],CONC)
            for s in (-1,1):
                b.face([(u,d*.5*s,-.014),(v,d*.5*s,-.014),(v,d*.5*s,t),(u,d*.5*s,z)][::-s],'a69c8d')
        for s,(u,z) in zip([-1,1],[section[0],section[-1]]):
            b.face([(u,-d/2,-.016),(u,d/2,-.016),(u,d/2,z),(u,-d/2,z)][::s],CONC)

def skate(b):
    # K52, K54. Plan 33 x 5.75 m with a short local widening and three steps.
    # In the height grid the higher quarter-pipe is at the west end.
    b.box(0,0,-.56,33,5.75,.576,'aaa498',top=PATH)
    for i in range(-7,8):
        b.flat(i*1.904,.03,.019,.015,5.661,'898171')
    for x,y,w,h in [(-15.69,0,1.62,.56),(15.62,.03,1.68,.936)]:
        b.box(x,y,.014,w,5.74,h,CONC)
    ramp(b,-14.901,0,5.75,[(0,.577),(1.614,.013)])
    b.box(-15.629,-.153,.15,1.372,2.67,.737,'978d80',top=CONC)
    for y in [-1.141,1.728]:
        high=1.25 if y>0 else .906
        depth=2.243 if y>0 else 3.495
        z=.041+high
        if high>1:b.box(15.62,y,.931,1.789,depth,.351,CONC)
        r=1.7;theta=math.acos(1-high/r)
        profile=[(r*sin(theta*i/16),.028+r*(1-cos(theta*i/16))) for i in range(17)]
        ramp(b,14.774-r*sin(theta),y,depth,profile)
        b.beam((14.767,y-depth/2,z),(14.767,y+depth/2,z),.072,STEEL)
    # Three concrete treads and sunken returns with galvanised edges.
    b.box(-.436,.627,-.446,14.16,2.394,.482,PATH)
    b.box(-.479,-.111,-.491,13.57,2.8,.879,CONC)
    for i in range(3):
        h=.153*(i+1)
        b.box(3.863,.699-.321*i,.031,6.963,1.916-.081*i,h,CONC)
        b.box(3.863,1.642-.361*i,.023+h,7.044,.052,.067,STEEL)
    b.box(-5.136,1.74,.017,9.379,.83,.37,CONC)
    for w,d,h,x,y in [(7.464,.56,.834,-5.14,1.945),(3.696,.689,.708,8.095,1.303),(2.194,.69,.566,1.274,2.172)]:
        b.box(x,y,.014,w,d,h,CONC)
        for s in [-1,1]:b.box(x,y+s*d*.5,h-.033,w+.05,.062,.078,STEEL)
    ramp(b,-7.02,-1.839,1.269,[(-1.968,.014),(.014,.451),(7.451,.451)])
    ramp(b,7.945,-1.859,1.459,[(-.646,.435),(1.819,.019)])
    for s in (-1,1):
        b.beam((-4.424,-1.794,.479),(-4.424+1.91*s,-1.794,.564),.069,'615a51')
        b.box(-4.424+s*1.626,-1.791,.026,.073,.066,.52,STEEL)
    # A small rules board only, no invented restrictions.
    for s in (-1,1):b.post(-4.19+s*.586,3.689,-.496,.067,2.774,'535653')
    b.box(-4.19,3.689,1.295,1.645,.092,.879,'434b48')
    for j in range(6):b.front(-4.19,3.62,1.386+j*.098,1.21-j*.054,.021,CREAM)

def tunnel(b,path,r=.41,colour=LIME,hollow=False):
    # Cross sections normal to the sloping centre line. Keep a real opening
    # to see into at the foot of the spiral. Both skins have visible returns.
    from mathutils import Vector
    n=14
    offsets=range(n+1) if not hollow else range(-3,4)
    curve=[Vector(p) for p in path]
    rings=[]
    for j,p in enumerate(curve):
        f=(curve[min(len(curve)-1,j+1)]-curve[max(0,j-1)]).normalized()
        h=f.cross(Vector((0,0,1))).normalized()
        v=f.cross(h).normalized()
        rings.append([(p,h*sin(2*pi*i/n)+v*cos(2*pi*i/n)) for i in offsets])
    def layer(k,d):
        return [tuple(p+d*a) for p,a in rings[k]]
    def band(u,v,c):
        for i in range(len(u)-1):b.face([u[i],v[i],v[i+1],u[i+1]],c)
    for j in range(len(curve)-1):
        col=colour if j<len(curve)-3 else GRAPHITE
        band(layer(j,r),layer(j+1,r),col)
        if hollow or j>=len(curve)-9:band(layer(j+1,r-.041),layer(j,r-.041),shade(col,.77))
        if j%8==5 and not hollow:band(layer(j,r+.022),layer(j+1,r+.022),shade(col,.72))
        if hollow:
            for k in (0,-1):
                a=layer(j,r);c=layer(j+1,r)
                b.beam(a[k],c[k],.047,shade(col,1.09))
    band(layer(-1,r),layer(-1,r-.041),GRAPHITE)

def mesh(b,x,y,a,z,w,h):
    with b.at(x,y,a):
        for k in range(11):b.box(w*(k/10-.5),0,z,.014,.014,h,'939c8c')
        for k in range(8):b.box(0,0,z+h*k/7,w,.017,.019,'adb5ab')

def tower(b):
    # 220770 J56100 five decks, 6.86 m overall. Rounded dimensions in
    # the planning statement. The orientation is estimated from K54 and K57.
    for i in range(4):
        with b.at(0,0,i*pi/2):
            b.box(-.786,-.786,-.461,.117,.117,6.517,GREEN)
            b.box(0,-.786,5.919,1.627,.096,.139,LIME)
            b.box(.27,-.786,2.69,1.071,.093,.419,DECK)
            if i in [1,2,3]:mesh(b,0,-.778,0,4.393,1.504,1.502)
            if i!=1:mesh(b,0,-.78,0,1.32,1.538,1.492)
        b.box(0,0,(1+i)*1.025,1.647,1.633,.158,'8d663f',top=DECK,base=True)
    b.post(.216,.174,.073,.039,5.926,ZINC,9)
    for j in range(15):b.box(-.778,-.836,.218+j*.192,.596,.048,.056,ZINC)
    for y,z in [(-.762,1.42),(.809,4.188)]:
        b.box(-.738,y,z,.132,.867,1.458,CREAM)
        for j in range(5):
            for k in range(4):
                with b.at(-.818,y+(k-1.5)*.182,-pi/2):
                    b.front(.037*(j%2),-.018,z+.113+j*.277,.073,.096,GRAPHITE)
    b.box(.866,.52,2.488,.718,1.123,1.294,DECK,base=True)
    b.box(.817,-.748,1.984,.982,.123,1.436,SUN)
    b.box(.782,-.822,2.312,.665,.063,.933,GREEN)
    for s in [-1,1]:
        for k in range(4):
            b.post(-.742*s+.205*cos(k*pi/2),.774+.206*sin(k*pi/2),5.989,.286,.087,GREEN,7,.166)
    b.post(.656,.415,5.944,.042,.624,ZINC)
    with b.at(.66,.416):
        for u in [-1,1]:b.beam((0,0,6.61),(u*.229,0,6.61),.128,'d64421',.396)
    b.box(-.14,-.884,4.166,1.126,.15,1.54,SUN)
    # A long spiral and a shorter open chute.
    points=[(-.128,-.814,4.721),(-.219,-1.408,4.631)]
    for j in range(49):
        t=j/48; a=pi-4*pi*t
        points.append((.865+.971*cos(a),-1.994-.911*sin(a),4.459-3.577*t))
    x,y,z=points[-1]
    points.extend([(x-.026,y-.55,.684),(x-.062,y-1.07,.553),(x-.099,y-1.53,.499)])
    tunnel(b,points)
    b.post(.918,-1.89,-.282,.088,5.025,GRAPHITE)
    b.post(.834,-2.03,4.271,.378,.567,GREEN,8,.109)
    tunnel(b,[(.835,-.891,2.648),(1.469,-1.128,2.497),(1.972,-1.34,2.144),
              (2.426,-1.69,1.636),(2.987,-1.924,1.074),(3.491,-2.043,.739),
              (4.041,-2.201,.564),(4.453,-2.234,.531)],.369,LIME,True)


def play(b):
    # Additional play equipment and the timber arch are visible in the
    # council album. Relative positions on this part of the pad are estimates.
    with b.at(-4.661,-9.116,-.393):
        from inn import lettering
        for s in (-1,1):b.box(1.726*s,0,-.69,.318,.39,3.27,'bd9156',TIMBER)
        b.box(0,0,2.476,3.932,.437,.468,'b58048')
        lettering(b,'Woodford Park',0,-.243,2.713,2.968,.223,'463428')
    with b.at(-1.31,5.152,.009):
        for x in [-3.299,0,3.299]:
            for s in [-1,1]:b.beam((x,0,2.827),(x,s*1.461,-.25),.151,STEEL)
        b.beam((-3.367,0,2.832),(3.367,0,2.832),.166,ZINC)
        for u in [-2.403,-.898,.941,2.409]:
            b.box(u,0,.548,.472,.248,.083,GRAPHITE,base=True)
            for s in [-1,1]:b.beam((u+.216*s,0,.619),(u+.306*s,0,2.812),.033,GRAPHITE)
    # A separate, much lower frame.
    with b.at(-9.411,-.054,.854):
        for u in [-1.45,1.45]:
            for s in [-1,1]:
                b.post(u,.682*s,-.358,.079,2.987,LIME)
                b.post(u,.682*s,2.611,.126,.13,GREEN)
            b.box(u,0,.86,1.186,1.528,.129,DECK,base=True)
            for j in range(5):
                b.beam((u-.605,-.644,.231+j*.226),(u-.605,.649,.231+j*.226),.063,STEEL)
        for s in [-1,1]:
            b.beam((-1.448,s*.667,2.077),(1.449,s*.667,2.077),.062,GREEN)
            for j in range(9):b.post(.343*(j-4),s*.663,.912,.021,1.161,ZINC)
        b.box(0,0,.874,2.071,1.228,.093,LIME)
        b.box(1.467,0,1.107,1.275,.761,.973,DECK)
        b.post(1.446,0,2.187,.833,.122,SUN,10,.346)
        for j in range(9):
            x=1.982+j*.218
            z=.912-.729*(j/8)
            b.box(x,0,z,.225,.744,.086,GREEN)
            for s in (-1,1):b.box(x,s*.366,z,.228,.051,.236,LIME)
    with b.at(-12.169,-5.761):
        b.post(0,0,.13,.989,.151,STEEL,20)
        b.post(0,0,.281,.945,.042,LIME,20)
        b.post(0,0,.312,.068,.872,ZINC)
        for i in range(3):
            with b.at(0,0,i*pi*2/3):
                b.box(0,.618,.32,.311,.557,.214,SUN)
                b.box(0,.848,.42,.288,.103,.313,GREEN)
    for x,y,a in [(-15.451,1.682,-pi/2),(-8.18,10.299,-.018),(-2.156,-8.168,pi)]:
        bench_arc(b,x,y,a,2.08)
