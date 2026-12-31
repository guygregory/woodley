"""Road and path across the Loddon west of the Moors.

D61, M22, V05 and J39–42. Local X runs along the crossing. Heights at
the road crown and gates are sampled estimates. The photographs support
the contrasting rail shapes. Spans, underside and support spacing are
illustrated, not engineering drawings.
"""
from masonry import *

STEEL='828784'
PAVING='a29e91'
EDGE='b6ab95'
SOFFIT='6e7068'
BARRIER='646b69'
WHITE_LINE='e8e4d9'


def crest(x):
    # D61 last returns on the centreline. 7.89 / 7.76 / 7.37 m above
    # the local datum, not above the bottom of the river.
    return 7.756-.00664*x-.0000765*x*x


def road(b):
    def span(x,t,y,w,h,d,col,tex=PLAIN):
        b.beam((x,y,crest(x)+h),(t,y,crest(t)+h),w,col,d,tex)
    # View from the SW. The centre of the strip used by motor vehicles
    # is off centre on the deck. The wider raised edge faces upstream.
    sections=25
    length=79.6
    for j in range(sections):
        x=-39.8+j*length/sections
        t=-39.8+(j+1)*length/sections
        span(x,t,.725,12.19,-.341,.612,SOFFIT)
        span(x,t,0,7.342,-.051,.1,'777570',ROAD)
        for i in range(10):
            y=-4.609+i*1.174
            span(x,t,y,.497,-.888,.662,'8e887b')
            span(x,t,y,.784,-1.18,.151,'756f64')
        for side,y in [(-1,-5.343),(1,6.804)]:
            # Raised margins, kerb face, projecting edge beam, metal
            # double handrail with a continuous lower collision rail.
            outer=y*side
            span(x,t,side*(outer+3.678)/2,outer-3.678,.036,.223,PAVING)
            span(x,t,side*3.697,.244,.063,.222,EDGE)
            span(x,t,side*3.405,.116,.014,.028,WHITE_LINE)
            span(x,t,y,.412,-.281,.941,'9e998a')
            span(x,t,y+side*.035,.428,-.697,.112,'766f62')
            span(x,t,y,.424,.176,.151,EDGE)
            span(x,t,y,.118,1.337,.128,STEEL)
            span(x,t,y,.098,1.008,.096,BARRIER)
            span(x,t,y-side*.014,.164,.643,.198,'6b6f6b')
            span(x,t,y-side*.074,.062,.677,.082,'a3a6a1')
            for col in range(2):
                a=x+col*(t-x)/2
                b.box(a,y,crest(a)+.249,.117,.118,1.097,BARRIER)
                b.box(a,y,crest(a)+.238,.206,.213,.103,SOFFIT)
            for k in range(1,16,2):
                a=x+k*(t-x)/16
                b.box(a,y,crest(a)+.251,.036,.053,.986,STEEL)
    for x in [-39.72,39.72]:
        for y in [-5.343,6.804]:b.box(x,y,crest(x)+.231,.205,.198,1.166,BARRIER)
        b.box(x,.69,crest(x)-.124,.111,11.93,.139,'423f3b')
    # Two-way road. V05 shows the intermittent centre line and
    # hatching on the approach to another roundabout on the same road.
    for j in range(9):
        x=-38+j*9
        span(x,x+4.78,0,.102,.012,.026,WHITE_LINE)
    for x in [-30.01,1.81,33.66]:
        y=6.134
        z=crest(x)+.136
        b.post(x,y,z,.101,8.79,'848681',8,.061)
        b.post(x,y,z,.149,1.37,'888984',9,.12)
        b.beam((x,y,z+8.72),(x,y-2.79,z+9.228),.099,'7b7d78')
        b.box(x,y-2.99,z+9.127,.348,.84,.18,'8a8882',base=True)
        b.box(x,y-2.977,z+9.071,.283,.782,.088,'e7e6d8',base=True)
    # The river crosses obliquely. Carry the skew into both pier ends
    # to leave the principal opening and low towpath unobstructed.
    for x in (-13.8,17.32):
        y=.714
        with b.at(x,y,-.412):
            b.box(0,0,1.324,1.153,12.324,4.508,'7f796c')
            b.box(0,0,1.44,1.539,12.65,1.97,'615b4e')
            b.box(0,0,3.31,1.367,12.571,.121,'6c685c')
            b.box(0,0,5.626,1.466,12.472,.236,'898679')
            b.box(0,0,5.832,1.927,12.721,.311,'91897b')
            for k in range(10):
                b.box(0,-5.68+k*1.267,6.122,.579,.603,crest(x)-7.21,'4b4941')
            for s in [-1,1]:
                u=s*6.138
                b.post(0,u,1.826,.575,3.817,'80796d',12)
                b.post(0,u,1.326,.763,2.023,'655d4d',12)
    for x,side in [(-34.837,-1),(31.901,1)]:
        z=crest(x)
        b.box(x,.723,1.309,1.221,12.521,z-2.49,'908676')
        b.box(x,.723,z-1.772,2.038,12.604,.463,'969283')
        for y in [-5.157,6.618]:
            b.box(x+1.92*side,y,1.549,5.168,.548,z-1.614,'817968')
            b.box(x+1.92*side,y,z-.214,5.221,.637,.188,'a29c8c')
            b.box(x,y,z-.663,.624,.677,.827,EDGE)


def wooden(b):
    # The longer crossing to the east (pastures.bridge) has gently
    # sloping ends. Here J39 and J41 both show flights of timber steps.
    edge=1.054
    wood='9b855c'
    cap='bbab86'
    dark='65583c'
    iron='393b37'
    def surface(x):return 5.082-.012*x-.00331*(x+2.178)**2
    def post(x,y,z,base=-.54):
        b.box(x,y,z+base,.142,.151,1.237-base,'877550',TIMBER)
        b.box(x,y,z+1.189,.166,.189,.091,shade(cap,.834))
        for l in [-.411,.154,.729,1.119]:
            b.box(x,y+(.08 if y>0 else -.08),z+l,.049,.026,.048,iron)
    def rails(x,t,z,h,count):
        for s in [-1,1]:
            y=s*edge
            for dz,w,d,col in [(1.204,.149,.079,cap),(.201,.109,.142,wood),(1.082,.105,.11,dark)]:
                b.beam((x,y,z+dz),(t,y,h+dz),w,col,d,TIMBER)
            for j in range(1,count):
                u=j/count
                b.box(x+(t-x)*u,y+s*.032,z+(h-z)*u+.151,.061,.068,1.011,
                      shade(wood,b.rand.uniform(.77,1.17)),TIMBER)
    # Local distances from the centre of the mapped footbridge. Laser
    # returns put the deck a little further to the south-east.
    start,end=-13.249,8.492
    for i in range(12):
        x=start+(end-start)*i/12
        t=start+(end-start)*(i+1)/12
        z=surface(x);h=surface(t)
        b.beam((x,0,z-.186),(t,0,h-.186),2.146,'564e38',.229,TIMBER)
        rails(x,t,z,h,12)
        for k in range(11):
            u=x+(t-x)*k/11
            v=x+(t-x)*(k+1)/11-.007
            b.beam((u,0,surface(u)-.043),(v,0,surface(v)-.043),2.013,
                   shade('8d7b59',b.rand.uniform(.876,1.046)),.086,TIMBER)
        for side in [-1,1]:
            y=edge*side
            b.beam((x,y,z-.331),(t,y,h-.331),.258,'8b7857',.972,TIMBER)
            b.beam((x,y,z+.156),(t,y,h+.156),.29,'a99770',.078,TIMBER)
            post(x,y+side*.085,z,-.788)
            if i==11:post(t,y+side*.085,h,-.788)
        b.beam((x,-1.014,z-.412),(x,1.014,z-.412),.092,dark,.336)
    for s,x,z0,n in [(-1,start,2.738,12),(1,end,3.17,9)]:
        z=surface(x)
        w=.324
        q=x+w*s*n
        h=(z-z0)/n
        for j in range(n):
            a=x+s*(j+.5)*w
            b.box(a,0,z-(j+1)*h-.114,w+.024,1.992,.119,shade(wood,1.058-j%3*.079),TIMBER,base=True)
            b.box(a-s*.11,0,z-(j+1)*h,.031,1.905,.012,'6c6558')
        for side in [-1,1]:
            y=edge*side
            b.beam((x,y,z-.33),(q,y,z0-.33),.183,dark,.442,TIMBER)
            post(q,y,z0,-.634)
            post((q+x)*.5,y,(z+z0)*.5,-.453)
            b.box(x,y,1.71,.375,.318,z-1.859,dark,TIMBER)
        rails(x,q,z-.082,z0-.052,n*2)
        b.box(x+.487*s,0,1.466,1.436,2.328,1.243,'7c7566')
        b.box(q,0,z0-.391,1.26,2.281,.367,'9f967d')
    # The marker is beside, not on top of, the stair. Lettering is too
    # small to distinguish from the photograph so use a simple arrow.
    x,y=-18.582,1.299
    b.post(x,y,2.298,.074,2.661,'3d524d',7)
    b.box(x,y,4.771,1.189,.071,.34,'263e42')
    b.post(x,y,4.934,.092,.087,'52645f',8)
    for v in [-1,1]:
        b.box(x,y+.045*v,4.924,1.127,.013,.017,CREAM)
        b.box(x,y+.045*v,4.813,.852,.018,.037,CREAM)
        for j in [-1,1]:
            b.beam((x+.421,y+.052*v,4.836),(x+.282,y+.052*v,4.836+j*.088),.034,CREAM)
    b.box(12.916,-1.235,2.392,.292,.239,1.712,'a89a78',TIMBER)
    b.box(12.916,-1.235,4.102,.329,.274,.084,'afa585')
