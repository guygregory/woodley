"""A329(M), later A3290. The two paths and lower feeder are not coplanar.
Use the survey between the piers for slope and skew, not a uniform pitch
or the altitude of the river below. The free end of the feeder changes.
"""
import json
from pathlib import Path
from masonry import *

layout=json.loads((Path(__file__).resolve().parents[2]/'map/data/viaduct.json').read_text())
concrete='aaa99f'
underside='7f8078'
steel='989c98'
buff='b5af9e'
tarmac='74716c'
stripe='e3e0cf'
coal='4e5352'

def support(b,axis,pier):
    x,y,angle,length,z=pier
    # Grey top, cream paint below, shuttering joints, edge and bearing.
    with b.at(x,y,radians(angle)):
        width=.94 if x<840 else .906
        b.box(0,0,1.89,length,width,z-1.89,'a39e91')
        b.box(0,0,1.971,length+.069,width+.041,4.739,'dbd5c5')
        b.box(0,0,z-.148,length+.101,width+.09,.537,'949183')
        for s in [-1,1]:
            with b.at(0,0,0 if s<0 else pi):
                for h in (4.523,6.697,z-2.134):
                    b.box(0,-width*.5-.023,h,length+.047,.027,.032,'8e887d')
                for j in range(1,6):
                    u=(j/6-.5)*length
                    b.box(u,-width*.5-.03,2.881,.023,.019,z-3.143,'8a877d')
                if axis=='ramp':continue
                b.box(-.335,-width*.5-.034,4.22,.32,.033,.503,'ede7dc')
                for k in range(3):b.front(-.335,-width*.5-.057,4.353+.069*k,.223,.027,'576988')
            with b.at(s*(length*.5+.038),0,s*pi/2):
                b.front(0,-.016,3.155,.115,z-3.551,'7b7970')
                for h in (4.528,6.702,z-2.134):b.front(0,-.019,h,.931,.033,'89867b')
            b.box(s*(length/2-.894),0,z-.072,.725,.616,.351,coal)
        # The 2021 island around the base is in the car-park layer.

def curve(nodes):
    # Bounded cubic Hermite interpolation with chord directions.
    lengths=[0]
    for p,q in zip(nodes,nodes[1:]):lengths.append(lengths[-1]+hypot(q[0]-p[0],q[1]-p[1]))
    out=[]
    for i,(p,q) in enumerate(zip(nodes,nodes[1:])):
        u=max(0,i-1)
        v=min(i+2,len(nodes)-1)
        d=lengths[i+1]-lengths[i]
        n=math.ceil(d/2.977)
        for j in range(n):
            t=j/n
            vals=[]
            for k in range(4):
                a=(q[k]-nodes[u][k])*d/(lengths[i+1]-lengths[u])
                b=(nodes[v][k]-p[k])*d/(lengths[v]-lengths[i])
                vals.append(p[k]+(q[k]-p[k])*t*t*(3-2*t)+a*t*(1-t)**2+b*t*t*(t-1))
            out.append((*vals,lengths[i]+d*t))
    out.append((*nodes[-1],lengths[-1]))
    return out

def run(b,axis):
    path=layout[axis]
    ori=layout['origin']
    with b.at(-ori[0],-ori[1],0,-ori[2]):
        for q in path['piers']:support(b,axis,q)
        surf(b,axis,curve(path['path']))

def surf(b,axis,pts):
    ramp=axis in ('ramp','bend','bus')
    slope=axis in ('bend','bus')
    depth=1.52 if axis=='north' else 1.315 if axis=='south' else 1.491
    def section(j):
        x,y,z,w,d=pts[j]
        p,q=pts[max(0,j-1)],pts[min(len(pts)-1,j+1)]
        theta=atan2(q[1]-p[1],q[0]-p[0])
        if axis=='ramp' and j==len(pts)-1 or slope and j==0:theta=.078
        c,s=cos(theta),sin(theta)
        def pos(u,h=0):
            tilt=(-.019 if axis=='north' else .021)*u
            if ramp:tilt=-.007*u
            return x-s*u,y+c*u,z+tilt+h
        return pos,w*.5,d,theta
    for i in range(len(pts)-1):
        p,r,d,a=section(i)
        q,t,e,_=section(i+1)
        def band(lo,hi,h,col,start=0,end=1):
            l,u=lo if isinstance(lo,tuple) else (lo,lo)
            v,w=hi if isinstance(hi,tuple) else (hi,hi)
            def dot(f,c,frac):
                return tuple(x+(y-x)*frac for x,y in zip(p(f,h),q(c,h)))
            strip=[dot(l,u,start),dot(l,u,end),dot(v,w,end),dot(v,w,start)]
            b.face(strip[::-1] if h>=0 and v<l else strip,col)
        band((-r,-t),(r,t),0,tarmac)
        if slope:
            b.face([p(r,.01),q(t,.01),q(t,2.217-pts[i+1][2]),p(r,2.217-pts[i][2])],concrete)
            b.face([q(-t,.01),p(-r,.01),p(-r,2.217-pts[i][2]),q(-t,2.217-pts[i+1][2])],concrete)
        else:
            band((r-.671,t-.671),(-r+.671,-t+.671),-depth,underside)
        if axis!='bus' or d<67:
            step=9.036 if axis!='bus' else 5.934
            for k in range(int(d/step),int(e/step)+1):
                cut=k*step
                if d<cut+step*.327 and e>cut:
                    band(-.085,.085,.027,stripe,max(0,(cut-d)/(e-d)),min(1,(cut+step*.327-d)/(e-d)))
        for side in (-1,1):
            u,v=side*r,side*t
            if not slope:
                b.face([p(u,-.825),q(v,-.825),q(v,.229),p(u,.229)][::-side],concrete)
                b.face([p(u,-.825),q(v,-.825),q(v-side*.671,-depth),p(u-side*.671,-depth)][::side],underside)
            else:b.face([p(u,0),q(v,0),q(v,.233),p(u,.233)][::-side],buff)
            b.face([p(u-side*.433,-.043),q(v-side*.433,-.043),q(v-side*.433,.23),p(u-side*.433,.23)][::side],buff)
            band((u-side*.464,v-side*.464),(u,v),.231,'c0baa8')
            band((u-side*.521,v-side*.521),(u-side*.454,v-side*.454),.012,'454944')
            if ramp:lane=(u-side*.872,v-side*.872)
            else:
                lane=4.06*side
                # Hard shoulder and narrow edge drain. Keep one through
                # carriageway on each side of the slot in P05.
                band((u-side*.83,v-side*.83),(u-side*.476,v-side*.476),.011,'868378')
            band(lane,tuple(x+side*.169 for x in lane)if ramp else lane+side*.176,.023,stripe)
            b.beam(p(u-side*.209,.263),p(u-side*.209,1.117),.106,steel)
            for h,size,col in [(.46,.104,steel),(.776,.092,'757b79'),(1.111,.069,steel)]:
                b.beam(p(u-side*.209,h),q(v-side*.209,h),size,col,.09)
            if not ramp and i%4==1:
                b.beam(p(u-side*.314,.839),p(u-side*.378,.839),.063,'e4e0d4',.143)
            if i%10==2:
                b.beam(p(u-side*.487,-.362),p(u-side*.49,-.907),.107,'757873')
            if i%29==4 and not slope:
                b.beam(p(u-side*.458,-.897),p(0,-depth-.064),.126,'757576')
        if i%10==5:
            band((-r+.399,-t+.399),(r-.399,t-.399),.017,'595956',.141,.193)
        if i==0 and not slope or i==len(pts)-2 and axis in ('north','south'):
            fn,w=(p,r) if i==0 else (q,t)
            x,y,z=fn(0)
            with b.at(x,y,a):
                b.box(0,0,2.071,.68,w*2-.152,z-2.1,'9b9889')
                for dy in (-w+.124,w-.124):
                    b.box(0,dy,2.143,1.331,.441,z-2.092,concrete)



# Riverside car park. The survey locates lamp columns. Photographs J01
# and V97 show the heads and the distinctive colour, with some variation.
rust='b04835'

def twin(b):
    # Stocky red columns and paired domed heads in J01, J37 and J38.
    b.post(0,0,-.237,.105,.719,'796456')
    b.post(0,0,.456,.085,.721,rust,top=.069)
    b.post(0,0,1.169,.046,2.966,rust)
    b.post(0,0,4.107,.065,.151,'8f352b')
    b.box(0,0,4.156,.814,.041,.043,rust)
    for s in (-1,1):
        x=s*.401
        b.post(x,0,4.075,.194,.05,'e8ddbc',10,.221)
        b.post(x,0,4.125,.236,.093,rust,10,.217)
        b.post(x,0,4.218,.217,.076,'b64233',10,.124)
        b.post(x,0,4.294,.124,.025,'ca5035',10,.054)

def shelter(b,first=False):
    """J35–38 and V95. The survey retains two strips of paving and
    marks CCTV, posts and bollards. Tie their sizes to visible panels,
    not the whole island. Estimating colours from reused press photos.
    """
    from inn import lettering
    n=15 if first else 6
    bay=.628
    w=bay*n
    x0=-.5*w
    frame='a2334d' if first else 'ae2935'
    col='923146' if first else '933334'
    for j in range(n):
        x=x0+bay*(j+.5)
        b.box(x,0,-.269,bay-.004,2.29,.351,'bab099',top='c7bdab')
        b.box(x,.774,.167,bay,.037,1.967,'6e8a92',GLASS)
        if first:b.box(x,.774,.11,bay,.058,.824,col)
    for j in range(n+1):
        x=x0+j*bay
        b.box(x,.77,.064,.052,.079,2.174,frame)
        if j%3==0:
            b.box(x,-.77,.072,.059,.076,2.113,frame)
            b.box(x,-.77,.066,.077,.092,.104,'625a57')
        if j%3:continue
        for a in range(10):
            def hoop(u,k):
                r=k*pi/10
                return (u,.845*cos(r),2.164+.608*sin(r))
            b.beam(hoop(x,a),hoop(x,a+1),.044,frame,.054)
            if j<n:
                xx=x+3*bay
                b.face([hoop(x,a),hoop(xx,a),hoop(xx,a+1),hoop(x,a+1)],'cbc9bd')
    b.box(0,.763,.913,w,.096,.082,frame)
    b.box(0,.762,1.313,w,.097,.056,frame)
    for k in (-1,1):
        b.box(0,k*.785,2.097,w+.074,.094,.096,frame)
        with b.at(k*w*.5,0,k*pi/2):
            b.box(0,0,.173,1.54,.038,1.932,'789192',GLASS)
            if first:b.box(0,0,.104,1.54,.054,.814,col)
            for u in (-.261,.261):b.box(u,0,.127,.044,.073,1.997,frame)
            for h in (.904,1.31,2.096):b.box(0,0,h,1.614,.094,.067,frame)
            b.face([(.823*cos(a*pi/10),0,2.178+.584*sin(a*pi/10)) for a in range(11)],'ccd1c4')
            b.box(0,0,2.195,1.202,.056,.275,'dcab41')
            b.front(.211,-.036,2.194,.793,.274,'295875')
            lettering(b,'500',.21,-.043,2.33,.537,.173,WHITE)
    b.box(-.941,.306,.504,w-2.227,.357,.095,'735646',TIMBER)
    for j in range(0,n-2,3):b.box(x0+(j+.57)*bay,.361,.078,.071,.334,.457,coal)
    for z in (.761,.878):b.box(-.941,.58,z,w-2.165,.082,.078,'8f7257',TIMBER)
    b.box(-x0-.928,.697,.722,.971,.079,1.318,'495566')
    b.front(-x0-.928,.652,.781,.838,1.17,'e7e6d8')
    for j in range(8):b.front(-x0-.928,.641,.941+.108*j,.704,.05,'a2aea9')
    # End numbers identify each place to wait. The first is clear in J38.
    x=x0-.093
    b.box(x,-.396,1.496,.037,.428,.506,'285672')
    with b.at(x-.022,-.396,-pi/2):
        lettering(b,'1' if first else '2',0,-.011,1.732,.109 if first else .158,.274,WHITE)
    if first:
        b.box(x-.592,-.159,.049,.39,.398,.802,'4a4842')
        b.box(x-.592,-.159,.841,.42,.417,.149,'252e30')
        b.box(x-.592,-.159,.981,.43,.42,.058,'4a4842')
    else:
        b.post(-x0+.656,-.595,.022,.042,2.657,steel)
        b.box(-x0+.656,-.595,2.18,.35,.055,.449,'e0ddcb')
        b.front(-x0+.656,-.628,2.3,.347,.092,'547d80')

def marker(b):
    b.post(0,0,-.174,.084,6.621,steel)
    b.post(0,0,6.438,.121,.124,'b6a986')
    # V11 records the poles. Neither flag can be read.
    for h in (5.68,5.794):
        b.post(0,0,h,.103,.067,'d5ccb8')
    b.box(0,0,.141,.199,.202,.473,'afa89e')

def blocks(b):
    rim=[(-1.448,-.317),(1.468,-.317),(1.498,-.235),(1.498,.235),
         (1.46,.317),(-1.45,.317),(-1.498,.255),(-1.498,-.255)]
    b.shell(rim,-.11,.837,'cec4a7',top='dbd4ba')
    for x in [-1.278,1.278]:
        for y in (-.321,.321):
            b.box(x,y,.433,.054,.012,.086,'635e50')

def artwork(b,later):
    """J11, J12, J32, J07–J09 and J13. These abstract gestures suggest
    the extent and hues of the paint. No individual tag is reproduced.
    Keep concrete showing between the lower panels and soffit.
    """
    rng=Random(479 if later else 1126)
    for i,key in enumerate(('ramp','south','north')):
        x,y,deg,w,soffit=layout[key]['piers'][3]
        with b.at(x-680,y+310,radians(deg),-3.03):
            def blot(points,layer,col):
                b.face([((a-.5)*(w-.085),-.533-.004*layer,z) for a,z in points],col)
            def bar(l,r,bottom,top,layer,col):
                blot([(l,bottom),(r,bottom),(r,top),(l,top)],layer,col)
            # Darker, weathered fall below the bearing.
            for j in range(39):
                s=rng.uniform(.005,.971)
                bar(s,min(.994,s+rng.uniform(.003,.035)),soffit-rng.uniform(.55,1.694),
                    soffit-.159,1,rng.choice(['918f7b','8d8a70','858367','9d9a83']))
            height=7.04 if later else 5.54
            if later:
                # Light and shade make a silhouette visible in the water.
                # Both highlights hang above the more varied low colours.
                r=soffit-.973
                for j,(l,t) in enumerate(((.128,.552),(.534,.915))):
                    x0=l+.141
                    cap=r-.23*j
                    blot([(l,6.831),(l-.04,8.13),(x0,cap-.025),(t-.063,cap+.02),
                        (t+.053,6.973)],2,'2f2c3c')
                    blot([(l+.028,6.877),(x0+.029,cap-.047),(t-.072,cap-.083),
                        (t+.014,6.917)],3,'b26477')
                    blot([(l+.095,7.853),(x0+.029,cap-.047),(t-.072,cap-.083),
                        (t-.018,7.672),(t-.23,8.043)],4,'d3d5cc')
                for j in range(13):
                    q=.22+.044*j+rng.random()*.017
                    z=7.91+.268*sin(j*.475)+.091*cos(2.19*j)
                    blot([(q,z),(q+.031,z+.065),(q+.01,z-.259*rng.random())],5,'d6b9b6')
            hi=['806b88','932d5e','833477'][i] if later else ['91817a','53737c','8a8d91'][i]
            bar(.003,.997,3.094,height,5,hi)
            bar(.006,.995,height-.113,height+.049,6,'493c52' if later else '9e6647')
            warm=(['cb444d','e36547','db858c','e3c774','dc4566','9ac36f'] if i!=1 else
                  ['c9baa0','d5c1aa','d6cdb9','aea794','cec7b5'])
            cold=['809fbc','718e9c','b3876c','b05657','bcbfb5','b1a89e']
            palette=warm if later else cold
            rng.shuffle(palette)
            for j in range(12):
                x=.055+j*.08
                y=rng.uniform(3.98,height-.805)
                skew=rng.uniform(-.041,.049)
                width=.051+.021*rng.random()
                points=[(-width,0),(-.019+skew,.884),(.054,.43),(.036,-.326),(.01-skew,-.901)]
                for k,m,c in ((0,1.085,'372f40' if later else '45414b'),
                              (1,.904,palette[j%len(palette)])):
                    blot([(max(.014,min(.985,x+a*m)),y+z*m) for a,z in points],7+j*3+k,c)
                blot([(x-.031,y+.148),(x+.032,y+.511),(x+.023,y+.232)],9+j*3,'eee2d1')
            for j in range(26):
                x=rng.random()*.972
                t=height-.763+rng.random()*.529
                r=rng.uniform(.003,.016)
                bar(x,x+r,t,t+r*7,45,rng.choice(palette))

def banks(b):
    # V96 and V97 show a hard edge between the west and east rows.
    # Follow the skew of the abutments. Keep the bed clear under all
    # three bridges, including the short approach to the lower one.
    with b.at(662.54-680,-318.02+310,radians(54.77),-3.03):
        for s in [-1,1]:
            with b.at(-.81,s*9.443,0 if s>0 else pi):
                b.box(0,1.131,1.896,55.638,2.572,1.123,'9e9788',top='b8ab90')
                b.box(0,-.133,2.861,55.625,.314,.197,'a69d89',top='c1b49c')
                b.box(0,-.156,2.182,55.644,.083,.21,'79786c')
                b.box(0,3.284,2.293,55.645,1.816,.619,'aa9e8b',top='b4ab98')
                for i in range(35):
                    x=1.579*(i-17)
                    b.box(x,-.301,2.302,.027,.036,.743,'8a806d')
                    b.box(x,.908,3.014,.022,1.942,.012,'857763')
                for j in range(4):
                    b.box(0,-.311,2.387+j*.125,55.605,.024,.053,'8d8876')
                for j in range(3):
                    b.box(0,-.182+.43*j,3.014,55.571,.057,.014,'ac9f88')

# V95 and J01. No account of a reused photograph fixes an installation date.
def pole(b):
    b.post(0,0,-.251,.122,1.111,'8c5d4b')
    b.post(0,0,.84,.096,4.302,'ae4836',top=.068)
    b.box(0,0,3.904,.491,.313,.251,'beaa8c')
    b.post(0,0,5.131,.182,.149,'867660')
    for k in range(3):
        with b.at(0,0,k*2.0944):
            b.box(0,-.193,5.026,.049,.394,.053,'736858')
            b.box(0,-.416,5.064,.216,.362,.152,'b8aea1')
            b.box(0,-.466,5.207,.235,.471,.071,'d0cab9')
            b.front(0,-.598,5.083,.159,.122,'333036')

def stump(b):
    b.post(0,0,-.13,.097,.654,'e5ddd2',8,.067)
    b.post(0,0,.516,.067,.053,'bfb3a5',8,.046)

def board(b):
    from inn import lettering
    for x in [-1.03,1.03]:
        b.box(x,0,-.271,.1,.113,2.634,'9c978d')
    b.box(0,0,.727,2.94,.096,1.673,'827f74')
    b.front(0,-.053,.74,2.912,1.643,'225887')
    b.front(-1.013,-.061,.74,.871,1.643,'d6b239')
    b.front(.441,-.058,1.203,1.992,.044,'d5bc85')
    lettering(b,'500',-1.021,-.077,1.862,.627,.278,'2c4555')
    lettering(b,'Park & Ride',.449,-.07,1.843,1.663,.242,'e9e4d2')

def ten(b):
    from inn import lettering
    b.post(0,0,-.201,.043,2.201,'867d67')
    for r,y,col in [(.326,0,'888480'),(.316,-.017,'ac2b20'),(.243,-.023,'ede9db')]:
        b.face([(r*cos(k*pi/12),y,1.847+r*sin(k*pi/12)) for k in range(24)],col)
    lettering(b,'10',0,-.036,1.839,.326,.24,'363530')
