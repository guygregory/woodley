"""Small unbranded road vehicles, facing local +X with the driver to the right.

Period examples give scale and distinguish motor traffic from the earlier
lanes. They do not identify cars or owners in any source photograph.
"""
from masonry import *

CHROME='afb1ab'
DARK_GREY='343737'
RUBBER='242525'
LENS='526472'
PAINT='f7f6ef'
BONNET='ebeae3'

def tyre(b,x,y,r):
    # The hub axis is horizontal, with the tyre, recess and hubcap all round.
    n=14 if b.lod else 8
    side=-1 if y<0 else 1
    def ring(radius,shift):
        return [(x+radius*cos(2*pi*i/n),y+side*shift,r+radius*sin(2*pi*i/n)) for i in range(n)]
    a=ring(r,-.135)
    for rad,offset,hue in ([(r,.034,RUBBER),(.923*r,.083,'303133'),(.639*r,.083,'292a29'),
                            (.56*r,.094,CHROME),(.377*r,.097,'51575a'),(.27*r,.112,'c5c2b5')]
                           if b.lod else [(r,.087,RUBBER),(.58*r,.089,'292b2b')]):
        c=ring(rad,offset)
        for j in range(n):
            j1=(j+1)%n
            p=[a[j],a[j1],c[j1],c[j]]
            b.face(p if side<0 else p[::-1],hue)
        a=c
    b.face(a if side<0 else a[::-1],CHROME)
    if b.lod>1:
        for k in range(5):
            t=2*pi*k/5
            b.beam((x+.073*cos(t),y+side*.102,r+.073*sin(t)),
                   (x+.164*cos(t),y+side*.102,r+.164*sin(t)),.033,'cbcaca')

def vehicle(b,style='Car'):
    old=style=='Saloon'
    estate=style in ('Estate','Tourer')
    square=style=='Estate'
    # Mark only enamelled parts for a per-instance tint. The rubber, lights,
    # windows and number plates retain their own independent materials.
    b.tint_colours={PAINT,BONNET}
    if style=='Motor':return early_motor(b)
    length,wide,wheel,waist={
        'Saloon':(4.31,.818,.334,.877),
        'Estate':(4.55,.868,.319,.902),'Tourer':(4.62,.892,.338,.98),
        'Car':(4.052,.853,.321,.933)
    }[style]
    x=length*.5
    span=x-(.726 if old else .783)
    rear=-x+(.804 if old else .26)
    front=x-(1.348 if old else 1.162)
    stop=rear+(.29 if old else .213 if square else .442)
    start=front-(.502 if old or square else .766)
    if estate:stop=rear+.229
    roof=1.543 if old else 1.483 if square else 1.617 if estate else 1.484
    s=wide*.884
    def skin(rings,colors):
        for r,t in zip(rings,rings[1:]):
            for j,hue in enumerate(colors):b.face([r[j],t[j],t[j+1],r[j+1]],hue)
        b.face(rings[0],PAINT)
        b.face(rings[-1][::-1],PAINT)
    def lower(u,w,z,bottom):
        p=[(u,-w*.96,bottom),(u,-w,z-.117),(u,-w*.921,z)]
        return p+[(a,-k,l) for a,k,l in p[::-1]]
    # Curved front valance, raised wheel eyebrows, sill and tail corners.
    sections=[lower(-x,wide*.772,waist-.134,.322),lower(-x+.153,wide*.968,waist-.035,.255)]
    for axis in (-span,span):
        for angle in ([pi,pi*.8,pi*.65,pi/2,pi*.35,pi*.2,0] if b.lod else [pi,pi/2,0]):
            t=axis+(wheel+.037)*cos(angle)
            sections.append(lower(t,wide,waist,max(.234,wheel+(wheel+.033)*sin(angle))))
    sections.extend([lower(x-.186,wide*.941,waist-.091,.264),lower(x,wide*.782,waist-.197,.302)])
    skin(sections,[PAINT,PAINT,BONNET,PAINT,PAINT])
    b.box(0,0,.221,2*span-.64,wide*1.854,.192,PAINT,base=True)
    b.box(0,0,.285,2*x-.325,wide*1.66,.361,RUBBER,base=True)
    # Panels at bumper level, with chrome overriders on the earlier saloons.
    for sign in [-1,1]:
        for side in [-1,1]:
            tyre(b,sign*span,side*(wide-.067),wheel)
        nose=sign==1
        with b.at(sign*x,0,sign*pi/2):
            if b.lod:
                b.box(0,-.028,.237,wide*1.688,.139,.156,CHROME if old else PAINT)
                b.front(0,-.107,.278,wide*1.247,.067,DARK_GREY)
                if old:
                    b.box(0,-.015,.408,.683,.176,.314,'434746')
                    for i in range(-4,5):
                        if nose:b.box(i*.068,-.107,.416,.016,.015,.273,CHROME)
                    for j in [-1,1]:b.box(j*.466,-.117,.227,.063,.079,.234,'bab7a8')
                elif nose:
                    b.box(0,-.056,.41,.836,.066,.156,'353739')
                    b.front(0,-.096,.526,.831,.027,CHROME)
                b.box(0,-.116,.356 if nose else .459,.49,.029,.127,
                      '303231' if old else 'dedfcf' if nose else 'e8bb4b')
            for side in [-1,1]:
                u=side*wide*.641
                if old and nose:
                    for r,d,hue in [(.145,-.069,CHROME),(.113,-.076,'f1e8c7')]:
                        b.face([(u+r*cos(j*pi/6),d,.646+r*sin(j*pi/6))for j in range(12)],hue)
                else:
                    b.box(u,-.035,.56,.284,.091,.156,'f2eed7' if nose else 'b2352c')
                    if b.lod:
                        b.front(u+side*.089,-.088,.583,.068,.061,'ebaa41')
                        b.front(u-side*.054,-.088,.587,.123,.04,'fff2cd')
        if old:
            b.box(sign*(x-.383),0,waist-.094,.695,1.246,.142,PAINT)
    # Separate glass faces, pillars, roof shoulders and a small crown.
    ws=.886*wide
    for sign in [-1,1]:
        y=ws*sign
        top=sign*wide*.782
        a=(rear,y,waist-.014);d=(front,y,waist-.014)
        c=(start,top,roof-.094);t=(stop,top,roof-.094)
        b.face([a,d,c,t] if sign<0 else [a,t,c,d],LENS,GLASS)
        if b.lod:
            for p,q,width in [(a,t,.118),(d,c,.071),(a,d,.055),(t,c,.062)]:b.beam(p,q,width,PAINT)
            b.beam((-.198,y,waist),(-.278,top,roof-.05),.109,DARK_GREY)
            if estate:b.beam((stop+.765,y,waist),(stop+.655,top,roof-.052),.09,PAINT)
            for xx in [-.916,-.11]:
                b.box(xx,sign*wide,waist-.121,.188,.039,.041,CHROME)
            b.box(front-.128,y*1.164,waist+.051,.191,.207,.101,PAINT)
            b.box(front-.214,y*1.18,waist+.064,.037,.147,.072,LENS)
            b.box(0,sign*wide*.975,.279,span*2-.73,.054,.076,CHROME if old else DARK_GREY)
        else:
            b.beam(a,t,.105,PAINT);b.beam(d,c,.087,PAINT)
    for u,v in [(rear,stop),(front,start)]:
        p=[(u,-ws,waist-.018),(u,ws,waist-.018),(v,.782*wide,roof-.094),(v,-.782*wide,roof-.094)]
        b.face(p if u>0 else p[::-1],LENS,GLASS)
        if b.lod:
            b.beam(p[2],p[3],.068,DARK_GREY)
            if u<0 and not old:b.box(u,0,waist+.019,.394,.06,.048,'a32d24')
    paint='e6dfc7' if old else PAINT
    bottom=rectangle((stop+start)/2,0,start-stop+.136,wide*1.669)
    upper=rectangle((stop+start)/2,0,start-stop-.131,wide*1.341)
    for j in range(4):
        k=(j+1)%4
        b.face([(u,v,roof-.113) for u,v in (bottom[j],bottom[k])]+[(u,v,roof) for u,v in (upper[k],upper[j])],paint)
    b.flat((stop+start)/2,0,roof,start-stop-.13,wide*1.345,paint)
    if estate and b.lod:
        for sign in [-1,1]:b.box(-.68,sign*.547,roof-.047,1.89,.068,.12,IRON)


def early_motor(b):
    # V25, front three-quarter view. Slim upright radiator and separate
    # wings. Five-seater silhouette only, with no registration mark.
    from wetland import form
    ink='262a2b'
    def band(x,w,z,floor):
        pts=[(x,-w*.955,floor),(x,-w,floor+.188),(x,-w,z-.099),(x,-w*.86,z-.011),(x,-w*.56,z+.033)]
        return pts+[(a,-p,q) for a,p,q in pts[::-1]]
    def body(rows):
        b.face(rows[0],PAINT)
        for a,c in zip(rows,rows[1:]):
            for j in range(len(a)-1):
                b.face([a[j],c[j],c[j+1],a[j+1]],PAINT)
        b.face(rows[-1][::-1],PAINT)
    # Body and narrower tapering bonnet. A period dark fabric roof cap.
    body([band(-1.808,.572,1.036,.421),band(-1.697,.712,1.075,.347),
          band(-1.128,.759,1.114,.343),band(.326,.74,1.088,.342),band(.54,.538,1.036,.415)])
    body([band(.424,.554,1.066,.478),band(1.635,.378,.972,.436),band(1.844,.349,.968,.465)])
    b.box(.087,0,.304,3.744,1.077,.178,ink)
    b.box(0,0,.322,3.39,.912,.231,PAINT)
    b.beam((.49,0,1.102),(1.862,0,1.002),.028,CHROME)
    for sign in [-1,1]:
        a=(-1.746,sign*.686,1.069)
        d=(.405,sign*.671,1.084)
        g=(.293,sign*.646,1.713)
        h=(-1.689,sign*.651,1.713)
        q=[a,d,g,h]
        b.face(q if sign<0 else q[::-1],LENS,GLASS)
        b.beam(h,g,.078,ink)
        b.beam(d,a,.076,PAINT)
        b.beam(d,g,.086,PAINT)
        b.beam(a,h,.134,PAINT)
        for j in [-1.241,-.519]:
            b.beam((j,sign*.698,1.083),(j,sign*.651,1.719),.059,PAINT)
        b.beam((-1.719,sign*.705,1.01),(.366,sign*.709,1.043),.037,CHROME)
        b.box(-.059,sign*.874,.275,1.981,.282,.093,ink)
        if b.lod:
            for x in [-.621,-.417]:
                b.box(x,sign*.768,.933,.146,.039,.035,CHROME)
            b.box(-.512,sign*.755,.46,.019,.019,.559,ink)
            b.box(-.054,sign*1.004,.305,1.919,.042,.036,CHROME)
            for i in range(11):
                u=.691+.039*i
                b.beam((u,sign*(.63-.148*u),.619),(u,sign*(.63-.148*u),.932),.018,ink)
        for ax in [-1.299,1.403]:
            tyre(b,ax,sign*.806,.389)
            # Rounded crown of each mudguard follows the wheel, with
            # a tapering tail towards the running board.
            steps=11 if b.lod else 5
            def point(i,t,z):
                a=i*pi/steps
                x=ax+.552*cos(a)
                return x,sign*t,.412+.484*sin(a)+z
            for i in range(steps):
                for x,y,z,f,col in [(.584,.944,.01,0,PAINT),(.944,.982,0,-.064,ink)]:
                    q=[point(i,x,z),point(i,y,f),point(i+1,y,f),point(i+1,x,z)]
                    b.face(q if sign>0 else q[::-1],col)
            b.beam((ax-.525,sign*.809,.464),(ax-.644,sign*.866,.317),.287,PAINT,.081)
        if b.lod:
            # Individual lamp casing, reflector and side marker.
            form(b,1.659,sign*.554,.881,.142,.119,.125,CHROME,10)
            form(b,1.786,sign*.554,.881,.039,.102,.111,'fff4ce',10)
            form(b,-1.865,sign*.786,.516,.032,.059,.068,'922924',8)
        b.beam((1.714,sign*.473,.815),(1.374,sign*.529,.457),.047,ink)
    for a,c,n in [(.396,.293,1),(-1.737,-1.689,-1)]:
        p=[(a,-.668,1.077),(a,.668,1.077),(c,.652,1.703),(c,-.652,1.703)]
        b.face(p if n>0 else p[::-1],LENS,GLASS)
        if n>0:b.beam((a,0,1.104),(c,0,1.706),.029,CHROME)
    def corners(left,right,w,v,z):
        return [(left+v,-w,z),(right-v,-w,z),(right,-w+v,z),(right,w-v,z),
                (right-v,w,z),(left+v,w,z),(left,w-v,z),(left,-w+v,z)]
    a=corners(-1.797,.514,.717,.111,1.685)
    b.face(a[::-1],ink)
    for c in [corners(-1.782,.501,.72,.144,1.749),corners(-1.678,.337,.594,.127,1.823)]:
        for j in range(8):b.face([a[j-1],a[j],c[j],c[j-1]],ink)
        a=c
    b.face(a,'332f2e')
    # Spare tyre on the boot. Rotate the horizontal axle onto the X axis.
    with b.at(-1.841,0,-pi*.5,.39):
        tyre(b,0,-.075,.382)
    b.box(1.837,0,.37,.111,.732,.621,CHROME)
    b.box(1.898,0,.394,.037,.631,.526,ink)
    b.box(1.949,0,.335,.093,1.798,.097,CHROME)
    b.box(-2.067,0,.307,.107,1.766,.088,CHROME)
    if b.lod:
        for i in range(-7,8):b.box(1.922,i*.041,.411,.018,.014,.5,'8e897c')
        form(b,1.832,0,1.023,.049,.042,.039,CHROME,8)
        for s in [-1,1]:
            b.box(1.964,.413*s,.293,.107,.056,.234,CHROME)
        b.box(2.009,.01,.246,.056,.501,.106,ink)


def route500(b,early=False):
    # V82 / V83. Illustrative Enviro200 proportions. +X is forwards,
    # the boarding doors are on the left. No registration reproduced.
    from inn import lettering
    ink='1d2528'
    navy='1f334b'
    black='171d24'
    steel='c2c2bb'
    paint='ede9dd' if early else navy
    glass='385262'
    length=10.21
    w=1.234
    def rounded(l,r,rad,z,c,h):
        rim=[]
        for x,y,a in [(r-rad,-w+rad,-.5*pi),(r-rad,w-rad,0),
                     (l+rad,w-rad,.5*pi),(l+rad,-w+rad,pi)]:
            for k in range(5):
                rim.append((x+rad*cos(a+k*pi/8),y+rad*sin(a+k*pi/8)))
        b.shell(rim,z,h,c,base=True)
    rounded(-length/2,5.117,.262,.259,paint,.708)
    rounded(-length/2,5.149,.289,.969,black,.374)
    rounded(-length/2,5.138,.304,1.328,glass,1.235)
    rounded(-length/2,5.089,.295,2.552,black,.348)
    rounded(-5.053,5.003,.269,2.892,paint,.105)
    b.box(.44,0,2.995,2.186,1.234,.169,paint)
    b.box(-3.34,0,2.992,1.399,1.369,.085,steel)
    for i in range(6):b.box(-3.882+i*.203,0,3.067,.058,1.24,.021,DARK_GREY)
    for s in (-1,1):
        for x in (-2.677,2.465):
            with b.at(x,0):
                # Shadowed rim, fairing, rubber tyre, wheel nut indicators.
                for i in range(12):
                    a=i*pi/12
                    x1=.542*cos(a)
                    z1=.449+.542*sin(a)
                    x2=.542*cos(a+pi/12)
                    z2=.449+.542*sin(a+pi/12)
                    b.beam((x1,s*1.24,z1),(x2,s*1.24,z2),.097,ink,.112)
                b.box(0,s*1.228,.217,1.074,.029,.316,ink)
                tyre(b,0,s*1.239,.468)
                for k in range(6):
                    a=pi*k/3
                    b.box(.185*cos(a),s*1.354,.468+.185*sin(a)-.029,.057,.031,.069,'d3da57')
        with b.at(0,0,pi if s>0 else 0):
            b.box(0,-w-.003,1.085,9.675,.037,1.789,black)
            for j in range(5):
                x=(j-2)*1.419
                b.front(x,-w-.027,1.197,1.326,1.381,glass,GLASS)
                if j%2:
                    b.front(x,-w-.037,2.281,1.336,.044,ink)
                    for u in [-.607,.607]:b.front(x+u,-w-.04,2.294,.031,.28,ink)
            b.front(0,-w-.029,2.694,8.42,.151,paint)
            b.front(-.481,-w-.035,2.698,1.168,.146,'e4c342' if early else 'ae4f4d')
            b.front(.644,-w-.036,2.699,1.059,.145,'628494')
            if s<0:
                b.front(4.189,-w-.03,1.104,1.146,1.478,glass,GLASS)
                b.front(4.111,-w-.043,1.291,.036,1.266,DARK_GREY)
            else:
                b.front(-4.192,-w-.035,.234,1.353,2.442,black)
                for x in (-4.484,-3.873):
                    b.front(x,-w-.049,.318,.511,2.231,glass,GLASS)
                    b.front(x,-w-.059,.371,.493,.046,'e5c753')
                    b.front(x,-w-.055,1.176,.502,.053,ink)
            tail=-4.197 if s<0 else 4.197
            b.front(tail,-w-.029,1.225,1.162,1.356,glass,GLASS)
            for k in range(7):b.front(tail,-w-.02,.355+.082*k,.946,.046,ink)
            for x in (-1.755,-.465,.861,1.765):
                b.front(x,-w-.019,.243,.019,.741,shade(paint,.666))
            b.front(0,-w-.026,.287,3.835,.075,'c0c0b6')
            lettering(b,'Loddon Bridge' if early else 'park & ride',-.055,-w-.063,.824,3.27,.251,navy if early else 'eee9dc')
            for x in (-3.49,-1.787,1.741,3.315):b.box(x,-1.248,.476,.129,.062,.068,'e8a952')
        b.beam((4.817,s*1.116,2.604),(5.313,s*1.514,2.446),.069,black)
        b.box(5.333,s*1.51,2.042,.157,.257,.481,'edc33c')
        b.box(5.245,s*1.516,2.074,.031,.217,.418,DARK_GREY)
    with b.at(0,0,pi/2):
        b.front(0,-5.152,.985,1.992,1.881,black)
        b.front(0,-5.171,1.123,1.931,1.176,glass,GLASS)
        lettering(b,'500',.66,-5.194,2.552,.424,.223,'efaf4c')
        lettering(b,'Loddon Bridge' if early else 'Park & Ride',-.269,-5.194,2.636,1.165,.107,'ebb24c')
        lettering(b,'park & ride' if early else 'Central Reading',-.269,-5.194,2.474,1.143,.106,'ebb24c')
        lettering(b,'Loddon Bridge' if early else 'park & ride',0,-5.15,.796,1.21,.151,navy if early else 'f0ede5')
        b.box(0,-5.121,.354,.493,.051,.121,'efead8')
        b.box(0,-5.122,.494,.997,.052,.106,ink)
        for s in (-1,1):
            for j in range(3):
                b.box(s*(.705+.117*j),-5.121,.569+.068*j,.104,.068,.108,'cbd2d2')
            b.beam((s*.225,-5.18,1.149),(s*.476,-5.18,1.505),.032,black)
            b.beam((s*.073,-5.19,1.299),(s*.788,-5.19,1.651),.029,black)
            b.box(s*.846,5.108,.469,.198,.049,.228,'a73d33')
        b.box(0,5.115,.447,.481,.051,.118,'e3be49')
        for j in range(6):b.box(0,5.12,1.047+.095*j,1.273,.05,.058,DARK_GREY)
        b.box(0,5.113,1.664,1.87,.045,.868,glass,GLASS)
    with b.at(0,0,-pi/2):lettering(b,'500',.62,-5.154,2.699,.361,.174,'edbc56')



def goldline(b):
    """J04 and J05. A 500 with an upper saloon and an enclosed stair.

    Proportions from the fleet photos, not a vehicle engineering drawing.
    Cab at the front right. A separate design from the later single decker.
    """
    from inn import lettering
    sun='dfb737'
    dark='24262b'
    navy='263255'
    wind='526371'
    inset='6a727b'
    shell='eed276'
    w=1.24

    def ring(l,r,curve,z):
        return [(x+curve*cos(a+q*pi/8),y+curve*sin(a+q*pi/8),z)
                for x,y,a in [(r-curve,-w+curve,-.5*pi),(r-curve,w-curve,0),
                              (l+curve,w-curve,.5*pi),(l+curve,-w+curve,pi)]
                for q in range(5)]

    old=None
    for z,r,c in [(.208,5.198,sun),(.46,5.28,sun),(1.018,5.29,sun),
                  (1.07,5.289,navy),(2.047,5.217,wind),(2.368,5.185,dark),
                  (2.47,5.181,sun),(3.02,5.143,sun),(4.022,4.947,wind),
                  (4.098,4.916,dark),(4.189,4.866,sun),(4.243,4.705,shell)]:
        pts=ring(-5.268+(z*.016 if z<4.1 else .164),r,.317,z)
        if old:
            for j,(p,q) in enumerate(zip(pts,pts[1:]+pts[:1])):
                col=(navy if z<=2.47 else sun) if j==14 else c
                b.face([old[j],old[(j+1)%len(pts)],q,p],col,GLASS if col==wind else PLAIN)
        else:b.face(pts[::-1],dark)
        old=pts
    b.face(old,shell)
    # Roof crown with hatches and a rain channel along each edge.
    b.box(-.13,0,4.238,9.429,1.978,.043,'e5c977')
    for x in [-2.79,1.997]:
        b.box(x,0,4.276,.841,.693,.042,inset)
        b.box(x,0,4.309,.736,.625,.04,'b9b7a9')
    for s in (-1,1):
        b.box(-.22,s*1.201,4.167,9.566,.072,.05,shell)
        for x in (-2.681,2.861):
            b.box(x,s*1.242,.212,1.071,.021,.287,dark)
            for k in range(14):
                p=k*pi/14
                q=p+pi/14
                b.beam((x+.535*cos(p),s*1.246,.465+.535*sin(p)),
                       (x+.535*cos(q),s*1.246,.465+.535*sin(q)),.114,dark,.12)
            tyre(b,x,s*1.246,.465)
            for k in range(6):
                a=pi*k/3
                b.box(x+.188*cos(a),s*1.366,.465+.188*sin(a)-.023,.043,.024,.046,'d1d855')
        with b.at(0,0,pi if s>0 else 0):
            b.front(-.12,-w-.003,1.022,9.355,1.49,sun)
            b.front(-.17,-w-.002,2.972,9.501,1.141,dark)
            for j in range(6):
                x=(j-2.5)*1.585-.083
                b.front(x,-w-.011,2.987,1.514,1.042,wind,GLASS)
                if (j+(s==1))%2:
                    b.front(x,-w-.019,3.797,1.514,.039,dark)
                    b.front(x,-w-.023,3.818,.044,.204,dark)
            # A rising blue curve across the rear, with a gold roundel.
            for i in range(17):
                a=pi*(1+i/17)
                t=a+pi/17
                def v(r,ang):return (.835*s+r*cos(ang),-w-.014,1.338+.659*r*sin(ang))
                b.face([v(0,a),v(1.73,a),v(1.73,t)],navy)
            for i in range(20):
                a=pi*i*.1
                def dot(t):return (.836*s+.499*cos(t),-w-.021,.764+.499*sin(t))
                b.face([(.836*s,-w-.021,.764),dot(a),dot(a+.1*pi)],sun)
            for j in range(3 if s>0 else 4):
                x=s*(2.742-1.503*j)
                b.front(x,-w-.026,1.075,1.488,1.106,dark)
                b.front(x,-w-.029,1.129,1.391,.989,wind,GLASS)
            b.front(-4.196*s,-w-.026,1.043,1.244,1.12,dark)
            b.front(-4.196*s,-w-.034,1.095,1.146,.985,wind,GLASS)
            if s==1:
                b.front(-4.216,-w-.042,.211,1.39,2.086,dark)
                for x in (-4.545,-3.898):
                    b.front(x,-w-.057,.331,.532,1.91,wind,GLASS)
                    b.front(x,-w-.06,1.16,.531,.051,'6a6159')
                b.front(-2.718,-w-.041,1.537,.921,.446,'bfb9a4')
            else:
                b.front(4.146,-w-.062,1.094,.08,1.105,dark)
            b.front(4.181*s,-w-.027,1.163,1.283,1.12,'d3a835')
            for k in range(9):b.front(4.152*s,-w-.035,.346+k*.063,1.255,.039,'8e7537')
            lettering(b,'Loddon Bridge   Park & Ride   Reading',.14*s,-w-.049,2.492,7.639,.262,navy)
            for x in (-3.952,-1.874,1.823,3.777):b.box(x,-1.248,.423,.119,.056,.076,'da893b')
        b.beam((4.865,s*1.112,2.467),(5.309,s*1.47,2.289),.058,dark)
        b.box(5.334,s*1.474,1.833,.125,.181,.483,dark)
        b.box(5.264,s*1.474,1.874,.026,.133,.399,inset)

        b.beam((5.262,s*.229,1.079),(5.199,s*.524,1.706),.028,dark)
        b.beam((5.283,s*.171,1.194),(5.185,s*.824,1.571),.03,dark)
        b.box(5.213,s*.839,.583,.168,.443,.257,'917d46')
        for k in range(2):
            b.box(5.305,s*(.727+.218*k),.641,.037,.16,.129,'e7eadc')
        b.box(-5.268,s*.916,.449,.083,.167,.281,'ac3c31')
        b.box(-5.267,s*.916,.736,.083,.164,.129,'e9a035')
    with b.at(0,0,pi/2):
        b.front(0,-5.218,2.01,1.934,.384,dark)
        lettering(b,'500',.648,-5.239,2.112,.497,.212,'f7bb48')
        lettering(b,'Loddon Bridge',-.274,-5.24,2.196,1.129,.109,'efb342')
        lettering(b,'park & ride',-.267,-5.24,2.058,1.011,.106,'efb342')
        b.box(0,-5.267,.403,.519,.06,.115,'efe7cb')
        b.box(0,-5.276,.587,.958,.066,.097,dark)
        b.box(0,5.271,.386,.504,.048,.117,'edb841')
        b.box(0,5.21,1.072,1.98,.112,1.023,navy)
        for j in range(5):b.box(0,5.257,.625+j*.07,1.253,.051,.037,dark)
    # J38, photographed at the first stop. The back is solid above
    # the engine grille. Use lettering, leaving out the operator logo.
    with b.at(0,0,-pi/2):
        b.box(0,-5.231,2.047,1.838,.087,.464,navy)
        b.front(0,-5.268,2.493,1.858,1.536,sun)
        b.front(0,-5.276,3.681,1.77,.037,navy)
        lettering(b,'500',0,-5.279,3.871,.376,.167,navy)
        lettering(b,'Park & Ride',0,-5.284,3.385,1.458,.193,navy)
        lettering(b,'Reading',0,-5.286,3.085,1.15,.151,navy)
        for z in (2.691,2.781):b.front(0,-5.279,z,1.241,.037,navy)
        for s in (-1,1):
            for i in range(3):
                b.box(s*.887,-5.285,.787+i*.238,.155,.082,.118,'be4836' if i!=1 else 'e2d8b5')
            b.front(s*.782,-5.274,3.976,.134,.046,'ae4637')


def flatbed(b):
    # J40 gives a pale cab above the river and little more. A generic
    # two-axle UK rigid for scale. No owner, registration or freight.
    pale='e4e5db'
    under='454747'
    rim='959b9b'
    b.box(-.164,0,.371,7.228,1.532,.477,under,base=True)
    b.box(-1.224,0,.894,5.501,2.342,.218,'636767',base=True)
    b.box(-1.236,0,1.112,5.395,2.184,.137,'867255',TIMBER)
    b.box(-3.961,0,1.149,.079,2.269,.5,rim)
    b.box(1.448,0,1.048,.113,2.237,1.436,'707574')
    for s in [-1,1]:
        for x in [2.587,-2.231]:
            tyre(b,x,1.049*s,.487)
            if x<0:tyre(b,x,.807*s,.487)
            b.box(x-.594,1.028*s,.247,.071,.322,.693,RUBBER)
        b.box(-.254,1.026*s,.457,1.758,.244,.328,'7e8585')
        b.box(-1.22,1.121*s,1.136,5.447,.085,.47,rim)
        for j in range(4):b.box(-3.896+j*1.777,s*1.18,1.107,.124,.085,.568,'616667')
        for z in [1.214,1.498,1.584]:b.box(-1.22,1.166*s,z,5.46,.045,.038,'c2c6c1')
        b.box(-3.916,.931*s,.653,.127,.334,.155,'973128')
        b.box(-3.847,.933*s,.494,.164,.31,.086,'cf872c')
    b.box(2.707,0,.995,2.186,2.329,1.915,pale)
    b.box(2.607,0,2.899,2.19,2.343,.19,'d5d9da')
    b.box(2.629,0,3.073,1.99,2.196,.114,pale)
    b.box(3.488,0,.411,.774,2.319,.694,pale)
    b.box(3.863,0,.629,.126,2.346,.189,'696f70')
    b.box(3.804,0,1.983,.059,2.167,.83,'3b505a')
    b.box(3.85,0,.843,.113,1.363,.967,'323739')
    for j in range(6):b.box(3.911,0,.963+j*.136,.028,1.34,.045,rim)
    for s in [-1,1]:
        b.box(2.732,1.17*s,2.016,1.619,.057,.787,'3d525d')
        b.box(3.424,s*1.183,1.842,.341,.067,.18,'3d525d')
        b.box(1.979,s*1.171,1.714,.215,.069,.076,under)
        b.box(3.756,s*1.365,2.146,.109,.19,.361,under)
        b.beam((3.63,s*1.131,2.624),(3.754,s*1.36,2.293),.05,under)
        b.box(3.908,.927*s,.92,.121,.379,.176,'fff3c6')
        b.beam((3.865,.524*s,1.991),(3.865,.978*s,2.136),.034,'303738')
        b.box(2.598,1.092*s,1.036,.977,.247,.091,'717576')
    b.box(-3.892,0,.528,.088,.512,.126,'deb34b')
    b.box(3.96,0,.651,.038,.532,.104,'d8d6bd')
