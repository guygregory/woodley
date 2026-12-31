"""Crossings over the Loddon. Distances in metres, local x along the deck.

The 1840s illustration and postcard 3064 are perspective views. The setting
out of the minor arches, brickwork, steel and camber is interpretive.
"""
from masonry import *

def barrel(b,x,span,depth,rise,spring,deck,wall,ring,stone=False):
    r=span/2
    # Segmental circle or semicircle. Construct masonry radially around the
    # opening. Each band ends on a bed joint at the spring of the vault.
    R=(r*r+rise*rise)/(2*rise)
    cz=spring+rise-R
    half=math.asin(min(1,r/R))
    n=47 if span>12 else 25
    def arc(j,y,offset=0):
        u=half*(2*j/n-1)
        return (x+(R+offset)*sin(u),y,cz+(R+offset)*cos(u))
    voussoir='958d7a' if stone else 'ae644c'
    for j in range(n):
        a,c=arc(j,-depth/2),arc(j,depth/2)
        d,e=arc(j+1,-depth/2),arc(j+1,depth/2)
        b.face([a,c,e,d],'736551' if stone else '683d35',BRICK)
        for side in (1,-1):
            y=side*depth/2
            p,q=arc(j,y),arc(j+1,y)
            b.face([p,q,(q[0],y,deck),(p[0],y,deck)][::-side],wall,BRICK)
            # Recess the joint and bring out the key very slightly.
            y+=side*(.066 if j==n//2 else .049)
            tint=shade(voussoir,(.91,.98,1.02,1.03,.97)[j%5])
            h=ring*(1.12 if j==n//2 else 1)
            b.face([arc(j+.018,y),arc(j+.982,y),arc(j+.982,y,h),arc(j+.018,y,h)][::-side],tint)
            b.face([arc(j,y),arc(j+1,y),q,p][::side],shade(tint,.74))
            if not stone:
                b.face([arc(j,y,h),arc(j+1,y,h),arc(j+1,y,h+.084),arc(j,y,h+.084)][::-side],'764231')

def railway(b):
    # Central opening and two on either side in B15. Align the last
    # eastern barrel with the path in K59 and the surveyed service way.
    # c. 1 in 2.2 skew from the bank intersections and path in M08 / M22.
    begin=len(b.verts)
    brick='a55d45'
    depth=8.77
    barrel(b,0,21.4,depth,4.18,3.12,8.32,brick,.675)
    for s in (-1,1):
        barrel(b,14.14*s,3.88,depth,1.94,4.03,8.32,brick,.41)
        barrel(b,19.435*s,4.55,depth,2.275,3.86,8.32,brick,.435)
        for x,w in [(11.45,1.50),(16.62,1.08),(23.965,4.51)]:
            b.box(s*x,0,-1.61,w,depth,9.93,brick,BRICK)
            b.box(s*x,0,-1.5,w+.43,depth+.39,2.42,'774137',BRICK)
            b.box(s*x,0,.92,w+.48,depth+.44,.17,'a48c75')
            for k in (-1,1):
                for z in ([3.025,3.943] if x<13 else [3.78]):
                    b.box(x*s,k*4.399,z,w+.16,.245,.166,'925441')
                if x<13 or x>18:
                    # Projecting pilasters with corbelled heads.
                    for z,h,p,col in [(1.09,6.51,1.35,brick),(7.6,.18,1.47,'884739'),
                                      (7.78,.34,1.57,brick),(8.12,1.8,1.69,'965340'),(9.92,.16,1.86,'b3a08c')]:
                        b.box(s*x,k*4.466,z,p,.446,h,col,BRICK if h>.25 else PLAIN)
        # Widen the earthwork return where the embankment meets the wall.
        for k in (-1,1):
            with b.at(25.7*s,k*4.1,s*k*.46):
                b.box(2.9*s,0,-1,6.09,.73,8.99,'874c3d',BRICK)
                b.box(2.9*s,0,7.99,6.18,.82,.23,'ac8e76')
    b.box(0,0,8.305,52.46,8.86,.393,'783f31',BRICK,top='66574d')
    for k in (-1,1):
        b.box(0,k*4.32,8.36,52.48,.48,1.48,'9a5342',BRICK)
        b.box(0,k*4.411,8.18,52.55,.375,.19,'7c4739')
        b.box(0,k*4.425,8.355,52.77,.43,.11,'b97860')
        b.box(0,k*4.319,9.77,52.74,.57,.16,'96594a')
        for j in range(-18,19):
            b.box(j*1.428,k*4.32,9.912,1.414,.586,.128,'ab947e' if j%3 else 'a18a75')
    for i in range(begin,len(b.verts)):
        x,y,z=b.verts[i]
        # Keep the top parallel with the measured grade of the two tracks.
        b.verts[i]=(x+.456*y,y,z-.00647*(x+.456*y))


def turnpike(b):
    # B16. The early postcard gives a hump, masonry cheeks, small openings,
    # a sloping wing and a pale post-and-rail approach. Their sizes are estimates.
    colour='9b7660'
    for x in (-8.77,0,8.77):
        barrel(b,x,7.56,5.86,1.96 if not x else 1.63,-.34,2.015,colour,.36,True)
    for s in (-1,1):
        b.box(s*4.385,0,-1.21,1.21,5.86,3.23,colour,BRICK)
        b.shell([(4.385*s-.596,-2.9),(4.385*s+.596,-2.9),(4.385*s,-4.03)],-1.17,2.14,'815f4f',BRICK,'ab9681')
        b.box(s*16.235,0,-1.59,7.38,5.86,3.61,'926b53',BRICK)
    def grade(x):return 3.17-1.131*(x/21.2)**2-.009*x
    for j in range(-16,16):
        x,t=j*1.321,(j+1)*1.321
        b.face([(x,-2.80,grade(x)),(t,-2.80,grade(t)),(t,2.80,grade(t)),(x,2.80,grade(x))],'af9976',ROAD)
        for s in (-1,1):
            y=s*2.79
            b.face([(x,s*2.93,1.942),(t,s*2.93,1.942),(t,s*2.93,grade(t)+.01),(x,s*2.93,grade(x)+.01)][::-s],colour,BRICK)
            if abs((x+t)/2)<14.55:
                b.beam((x,y,grade(x)+.412),(t,y,grade(t)+.412),.35,'85654f',.895,BRICK)
                b.beam((x+.006,y,grade(x)+.943),(t-.006,y,grade(t)+.943),.441,'b6a385',.186)
                b.beam((x,y,grade(x)-.003),(t,y,grade(t)-.003),.396,'7e6657',.094)
            else:
                b.box(x,y,grade(x),.151,.16,1.089,'dbd5bd',TIMBER)
                for h in (.35,.91):
                    b.beam((x,y,grade(x)+h),(t,y,grade(t)+h),.079,'e1d9bc',.13,TIMBER)
    for s in (-1,1):
        for k in (-1,1):
            b.box(s*14.52,2.79*k,1.89,.63,.58,1.84,'926751',BRICK)
            b.box(s*14.52,2.79*k,3.73,.721,.67,.134,'ad9f8d')
            b.beam((s*13.5,2.97*k,1.553),(s*20.91,5*k,.52),.65,colour,1.53,BRICK)
            b.beam((s*13.5,2.97*k,2.32),(s*20.91,5*k,1.28),.73,'b8a78e',.161)

def profile(x):
    return 2.176-.005*x-.00054*x*x

def parapet(b,x,y,side):
    # Plain brick ends on the wider road photograph B17.
    b.box(x,y,2.09,7.42,.426,1.13,'8c5545',BRICK)
    b.box(x,y,3.18,7.46,.47,.139,'98634e',BRICK)
    b.box(x,y,3.301,7.498,.477,.073,'90796c')
    for j in (-3.54,3.54):
        b.box(x+j,y,2.12,.603,.564,1.23,'8b5544',BRICK)
        b.box(x+j,y,3.35,.664,.627,.11,'aa927c')
    b.box(x,y+side*.224,2.32,7.06,.049,.078,'6d463c')

def railings(b,y,later):
    tint='34504c' if later else 'b2ada1'
    step=29.67/10
    for i in range(-5,6):
        x=-2.26+i*step
        b.box(x,y,2.178,.277,.298,.061,tint)
        b.box(x,y,2.211,.11,.143,1.099,tint)
        b.box(x,y,3.235,.14,.205,.163,tint)
        if i<5:
            b.box(x+step/2,y,3.249,step,.151,.105,tint)
            b.box(x+step/2,y,2.351,step,.096,.108,tint)
            count=19 if later else 14
            for j in range(count):
                b.box(x+step*(j+1)/(count+1),y,2.422,.043,.06,.847,tint)
                if later and j%2:
                    b.box(x+step*(j+1)/(count+1),y,3.129,.058,.079,.107,tint)
    for x in (-20.68,16.19):parapet(b,x,y,1 if y>0 else -1)

def highway(b,kind='recent'):
    # The 1917 contract and 1936 joint scheme do not date completion.
    # Use one continuing structure for the older and newer wide road.
    # D61 surface returns crest at about 39.7 m OD and fall eastwards.
    wide=kind!='short'
    recent=kind in ('recent','green')
    begin=len(b.verts)
    a=7.34 if wide else 3.81
    curb=5.055 if wide else 3.17
    # Asymmetric relative to the water and slightly higher on the west.
    for x in (-20.76,16.27):
        b.box(x,0,-1.18,7.47,2*a,2.71,'8a6e5d',BRICK)
        b.box(x,0,1.28,7.58,2*a,.215,'78726a')
    for j in range(-6,7):
        y=j*a/6.58
        b.box(-2.24,y,.957,30.17,.322,.514,'4f4e49',base=True)
        b.box(-2.24,y,.953,30.17,.469,.088,'655f54',base=True)
    for j in range(-11,9):
        x=1.112+j*2.228
        b.box(x,0,1.443,2.229,2*a,.624,'9a9687',top='726e67' if recent else '807973',base=True)
        for s in (-1,1):
            b.box(x,s*(a-.097),1.536,2.23,.278,.677,'a29e90')
            b.box(x,s*(a+curb)/2,2.046,2.232,a-curb,.162,'a9a699' if recent else 'bfb39e')
            b.box(x,s*curb,2.063,2.225,.163,.156,'c4bdab')
            if wide and not recent:
                b.flat(x,s*(curb+1.1),2.216,2.2,.01,'948d7e')
    for s in (-1,1):
        if wide:railings(b,s*(a-.178),recent)
        else:
            for j in range(-8,8):
                x=j*3.065
                b.box(x,s*(a-.15),2.144,.19,.187,1.107,'514c41')
            for z in (2.54,3.127):b.box(-2.21,s*(a-.15),z,44.56,.101,.111,'645945')
        if kind=='recent':
            # P02 and K60. Close-set black bollards with two white
            # reflectors and a red cap on the pavement by the crossing.
            for k in range(-6,6):
                x=k*3.95
                y=s*(curb+.34)
                b.post(x,y,2.17,.094,1.055,'242b2d',10,.075)
                for z,colour in [(2.52,'d7d9d3'),(2.87,'deded9'),(3.087,'c2513b')]:
                    b.post(x,y,z,.097,.139,colour,10)
                b.post(x,y,3.217,.079,.047,'242b2d',10,.049)
    if recent:
        for x in (-22,-16,-10,-4,2,8,14,20):
            b.flat(x-1,-.036,2.082,2.66,.093,'ded9c9')
    elif wide:
        # Two rows of short marks, as in the undated wider road image.
        for s in (-1,1):
            for i in range(-5,5):b.flat(i*4.39,1.59*s,2.08,1.53,.09,'e4dcc8')
    for i in range(begin,len(b.verts)):
        x,y,z=b.verts[i]
        b.verts[i]=(x,y,z+profile(x)-2.067)



def low_arch(b):
    # M08, M15, M22 and D61 constrain the opening and two embankment
    # toes. J30 shows the narrow pavement on one side, a shallow segmental
    # brick arch, projecting springers and dark rectangular drain slots.
    # Local vertical datum 41.26 m OD, positive y towards the school.
    depth=8.723
    brick='8d4e3a'
    barrel(b,0,7.524,depth,1.799,2.377,5.152,brick,.487)
    for s in [-1,1]:
        b.box(8.481*s,0,-2.76,9.448,depth,7.912,brick,BRICK)
        b.box(4.651*s,0,-1.369,1.78,depth+.049,1.713,'774b3f',BRICK)
        b.box(4.132*s,0,2.207,.839,depth+.18,.171,'775342')
        b.box(4.163*s,0,2.338,.863,depth+.32,.142,'9d6951')
        # Soil return and stone coping. Four splayed ends to the barrel.
        for t in [-1,1]:
            if s<0:b.box(0,t*4.279,5.132,26.43,.387,1.165,'885241',BRICK)
            if s<0:b.box(0,t*4.279,6.298,26.513,.435,.134,'a69680')
            if s<0:b.box(0,t*4.279,5.266,26.443,.486,.109,'814c3c')
            b.box(s*5.124,t*4.421,2.384,1.396,.344,2.749,brick,BRICK)
            b.box(s*5.124,t*4.398,2.096,1.427,.458,.282,'866552')
            b.box(s*4.198,t*4.509,2.148,.853,.368,.268,'9f8570')
            with b.at(0,0,pi if t>0 else 0):
                b.front(2.79*s,-4.369,4.598,.393,.11,'412f23')
                b.front(2.814*s,-4.383,4.481,.222,.115,'6b3f33')
            a=(s*4.439,t*4.514)
            d=(s*9.166,t*12.642)
            vl=2.611 if t<0 else 3.189
            edge=[(s*.417,-t*.237),(-s*.417,t*.237)]
            bottom=[];top=[]
            for (x,y),h,j in [(a,5.313,0),(d,vl,0),(d,vl,1),(a,5.313,1)]:
                u=x+edge[j][0];v=y+edge[j][1]
                top.append((u,v,h));bottom.append((u,v,-1.5))
            if s*t<0:top.reverse();bottom.reverse()
            for j in range(4):
                k=(j+1)%4
                b.face([bottom[j],bottom[k],top[k],top[j]],shade(brick,.93),BRICK)
            b.face(top,'b5a38b')
            b.beam((*a,5.326),(*d,vl),1.056,'a3907d',.157)
    b.box(0,0,5.128,26.411,8.497,.104,'74625a',top='6c6051')


def low_warnings(b):
    # Yellow and black markings follow the photographed chord, including
    # the narrow white lines and the two separate plate lights.
    from inn import lettering
    span,rise=7.524,1.799
    r=span/2
    radius=(r*r+rise*rise)/(2*rise)
    zc=4.176-radius
    half=math.asin(r/radius)
    ink='262727'
    for side in [0,pi]:
        with b.at(0,0,side):
            def pt(t,d):
                a=half*(t/21*2-1)
                return ((radius+d)*sin(a),-4.467,zc+(radius+d)*cos(a))
            for j in range(21):
                col=('e2d243' if j%2==0 else '312f29')
                b.face([pt(j,.048),pt(j+.995,.048),pt(j+.995,.419),pt(j,.419)],col)
            b.front(0,-4.483,4.726,3.436,.097,'eee9d6')
            for s in [-1,1]:
                for i in range(5):
                    b.front(4.039*s,-4.411,.912+i*.248,.471,.242,'dfce36' if not i%2 else ink)
                b.front(1.743*s,-4.492,3.941,.095,1.317,'eee9da')
                x=s*1.226
                b.face([(x-.506,-4.519,4.72),(x+.506,-4.519,4.72),(x,-4.519,5.595)],'aa3733')
                b.face([(x-.344,-4.538,4.813),(x+.344,-4.538,4.813),(x,-4.538,5.413)],'efecdc')
                lettering(b,'3.8m' if s>0 else "12'3\"",x,-4.588,4.977,.462,.136,'22251f')
                b.face([(x-.087,-4.557,5.236),(x+.087,-4.557,5.236),(x,-4.557,5.123)],ink)
                b.box(x,-4.57,5.569,.039,.493,.044,'4f4e47')
                b.box(x,-4.845,5.518,.42,.186,.106,'45493d')
                b.box(x,-4.851,5.476,.398,.133,.036,'f0e7d0',base=True)
            b.front(-4.97,-4.647,1.57,.534,.455,'cbc4af')
            for k in range(4):
                b.front(-4.98,-4.656,1.65+k*.074,.173+(k%3)*.101,.031,'715b4e')


def quarter_mile(b):
    # An example of a small painted milepost. M08 and M15 give the
    # inscription on the map, not a close view of the actual marker.
    from inn import lettering
    b.post(0,0,-.891,.071,1.912,'494a41')
    b.box(0,0,.477,.53,.107,.474,'e6e0ca')
    b.box(0,0,.935,.556,.129,.057,'494942')
    for a in [0,pi]:
        with b.at(0,0,a):
            lettering(b,'65',-.046,-.087,.716,.277,.249,'292c29')
            lettering(b,'1',.149,-.087,.789,.04,.088,'292c29')
            b.front(.153,-.088,.707,.112,.021,'31312d')
            lettering(b,'4',.151,-.087,.64,.071,.089,'292c29')
