"""Fittings in the two public spaces on the precinct, P11, P12 and D31–38.

The 2016 survey locates the postbox, stands, benches and the older play
space. The stage is a different tensile canopy at the north of the street.
Temporary stall positions and clock offset are estimates from photographs.
"""
from masonry import *
from detail import planter
from inn import lettering
from landmarks import bench

BLACK='303335'
GREEN='265f50'
BRIGHT='f2efe2'
LIGHT='bdc4c8'
STEEL='8e9695'

def clock(b):
    """Slender dark standard, square porcelain panels, wedge hands and
    curved four-sided cap. The clock time is illustrative."""
    b.post(0,0,-.558,.226,1.329,BLACK,14,.217)
    b.post(0,0,.729,.19,5.683,BLACK,16,.148)
    for z,r,h in [(0,.249,.15),(.72,.239,.052),(3.462,.231,.104),(5.57,.196,.1),(6.216,.223,.204)]:
        b.post(0,0,z,r,h,'464848',14,r*.938)
    b.box(0,0,6.368,1.469,1.469,1.488,BLACK,base=True)
    for i in range(4):
        with b.at(0,0,i*pi/2):
            b.front(0,-.739,6.413,1.375,1.398,'f1ecd9')
            def stroke(a,r,t,w,y,col=BLACK):
                b.beam((r*sin(a),y,7.112+r*cos(a)),(t*sin(a),y,7.112+t*cos(a)),w,col,.022)
            for j in range(60):
                a=j*pi/30
                r=.622/max(abs(cos(a)),abs(sin(a)))
                stroke(a,r,r-(.117 if j%5==0 else .036),.056 if j%5==0 else .014,-.752)
            stroke(-.946,-.087,.409,.064,-.797)
            stroke(1.047,-.11,.586,.044,-.831)
            b.box(0,-.842,7.061,.091,.044,.112,'605647')
            b.box(0,-.74,7.839,1.563,.088,.072,BLACK)
            prev=.792
            for j in range(5):
                new=.778*(1-(j+1)*.173)**1.63
                h=7.899+j*.108
                b.face([(-prev,-prev,h),(prev,-prev,h),(new,-new,h+.108),(-new,-new,h+.108)],'4b5050',SLATE)
                prev=new
    b.post(0,0,8.414,.091,.148,'515452',8,.042)

def postbox(b):
    red='bf3026'
    b.post(0,0,-.349,.262,.632,BLACK,16)
    b.post(0,0,.26,.232,.99,red,16)
    b.post(0,0,1.245,.286,.063,'9a211b',16)
    b.post(0,0,1.302,.301,.057,red,16,.166)
    for y in (-.232,.232):
        b.box(0,y,.369,.254,.084,.793,'a6211d')
        b.box(0,y*1.214,1.037,.283,.031,.085,BLACK)
        b.box(0,y*1.214,.77,.129,.014,.191,CREAM)
        b.box(0,y*1.201,1.143,.346,.094,.041,red)

def lamp(b,baskets=True):
    b.post(0,0,-.53,.113,1.791,'424a47',9,.097)
    b.post(0,0,1.154,.088,4.482,'354340',10,.065)
    b.beam((0,0,5.53),(.23,0,5.81),.107,IRON)
    b.box(.575,0,5.773,.744,.114,.102,IRON)
    b.box(.784,0,5.815,.696,.298,.142,'4b5250',base=True)
    b.box(.836,0,5.752,.546,.282,.078,'e6e0c9',base=True)
    if not baskets:return
    b.box(0,0,3.27,1.643,.089,.086,IRON)
    for s in [-1,1]:
        for sign in [-1,1]:
            b.beam((s*.791,0,3.26),(s*.791+sign*.29,0,2.79),.018,IRON)
        b.post(s*.79,0,2.348,.16,.335,WOOD,9,.345)
        b.post(s*.79,0,2.651,.466,.248,'3b632b',9,.292)
        for i in range(12):
            a=i*pi/6
            z=2.549+b.rand.random()*.166
            b.post(s*.79+.374*sin(a),.374*cos(a),z,.064,.119,b.rand.choice(['bb4081','683977','d86b94','b53163']),6,.106)

def bench_arc(b,x,y,a,length=3.414):
    with b.at(x,y,a):
        for sign in [-1,1]:
            b.box(sign*length*.38,0,-.264,.088,.603,.653,'767e7d')
            b.box(sign*length*.38,.208,.291,.074,.065,.581,STEEL)
        for i in range(6):
            b.box(0,(i-2.5)*.096,.427,length,.077,.061,STEEL,base=True)
        for i in range(3):b.box(0,.243,.573+.12*i,length-.079,.073,.082,STEEL)

def racks(b,x,y,a,n):
    with b.at(x,y,a):
        for j in range(n):
            p=(j-(n-1)/2)*1.174
            for d in [-.443,.443]:
                b.post(p,d,-.349,.031,1.046,IRON,7)
                b.beam((p,d,.682),(p,d*.745,.812),.058,IRON)
            b.box(p,0,.776,.061,.733,.056,IRON)

def canopy(b,width,depth,base,dip,points,clr='d7d3be',grid=16):
    # A ruled double-curved textile with catenary-like bow to the edges.
    def curve(u,v):
        w=(1-v)*((1-u)*points[0]+u*points[1])+v*((1-u)*points[3]+u*points[2])
        return ((u-.5)*width*(1-v*(1-v)*.434),(v-.5)*depth*(1-u*(1-u)*.442),
                base+w-(u*(1-u)+v*(1-v))*dip)
    for j in range(grid):
        for i in range(grid):
            cell=[curve((i+p)/grid,(j+q)/grid)for p,q in [(0,0),(1,0),(1,1),(0,1)]]
            for triangle in (cell[:3],[cell[2],cell[3],cell[0]]):
                b.face(triangle,clr)
                b.face([(x,y,z-.016)for x,y,z in reversed(triangle)],'b9b59e')
            for u,v in [(0 if i==0 else None,0),(1 if i==grid-1 else None,0)]:
                if u is not None:b.beam(curve(u,j/grid),curve(u,(j+1)/grid),.036,LIGHT)
            if j in (0,grid-1):b.beam(curve(i/grid,round(j/grid)),curve((i+1)/grid,round(j/grid)),.036,LIGHT)
    for i,(x,y) in enumerate(rectangle(0,0,width,depth)):
        support=(x*.923,y*.921,-.228);top=(x,y,base+points[i]+.08)
        b.beam(support,top,.126,STEEL)
        b.beam(top,(x*1.148,y*1.1,.008),.019,IRON)
        b.post(x*1.148,y*1.1,-.19,.104,.259,STEEL)

def play(b):
    canopy(b,7.755,6.243,3.275,1.328,[.983,-.49,.972,-.458])
    b.box(0,0,-.423,5.436,5.349,.492,'8a7770')
    # Low abstract forms under the little sail, as seen in P12.
    for s in (-1,1):
        b.post(s*1.618,0,.046,.38,1.269,'bf486c',9,.231)
        b.box(s*1.618,0,1.257,1.236,.264,.292,'e48e64')
        b.post(s*1.372,1.144,.046,.342,.406,'c79845',10)
    b.beam((-1.44,0,.89),(1.44,0,.89),.267,'bd5e61')
    bench_arc(b,-5.822,1.937,pi/2)
    bench_arc(b,-1.57,-5.142,pi)
    racks(b,7.442,5.561,pi/2,5)
    b.box(6.814,-1.272,-.16,.637,.691,1.032,'394943')
    b.box(6.814,-1.272,.842,.649,.709,.116,BLACK)
    b.front(6.814,-1.625,.588,.417,.123,BLACK)

def stage(b):
    """C2 masterplan, 70 m² deck, 75 m² tensile roof, 2.5 m rear screen."""
    wood='88553a'
    b.box(0,0,-.733,8.946,7.824,1.003,wood,TIMBER)
    for k in range(49):b.box(0,(k-24)*.158,.269,8.887,.151,.03,shade(wood,1.02+k%4*.041))
    b.box(0,-3.927,.206,8.94,.049,.044,'e4d6b1')
    for x in [-4.4,4.4]:b.box(x,0,.289,.054,7.82,.063,STEEL)
    canopy(b,8.91,8.316,3.981,1.537,[.3,.3,.253,.253],'dedcd4')
    for side in [-1,1]:
        b.beam((side*4.423,0,3.581),(side*4.76,0,.017),.131,STEEL)
        b.box(side*4.563,0,3.169,.248,.212,.266,IRON)
        b.box(side*4.594,0,3.412,.156,.166,.026,'ebe0b8')
    # A bronze-toned perforated back screen. Abstract tracery stands in
    # for the individual cut-out leaves, with real gaps casting shadows.
    b.box(0,3.915,.28,8.814,.093,.122,BRONZE)
    b.box(0,3.915,2.697,8.819,.115,.118,BRONZE)
    for j in range(17):
        x=(j-8)*.538
        b.box(x,3.915,.325,.064,.074,2.491,BRONZE)
        for i in range(5):
            h=.38+i*.452
            mid=(x+.23,3.919,h+.232)
            if j==16:continue
            b.beam((x,3.917,h),(x+.547,3.917,h+.427),.049,'775c4a')
            b.beam((x+.49,3.917,h),mid,.064,'826d53')
            b.beam(mid,(x+.148,3.917,h+.433),.058,'775d49')
    b.box(-1.91,3.826,1.65,2.162,.143,.561,'4b4b40')
    lettering(b,'WOODLEY',-1.91,3.728,1.916,1.823,.294,CREAM)
    # Short accessible ramp beside the deck, 1 in 12 nominal.
    b.face([(-5.91,-2.449,.018),(-4.521,-2.449,.018),(-4.521,.883,.292),(-5.91,.883,.292)],'a29784',TIMBER)
    b.box(-5.224,1.715,-.138,1.47,1.697,.432,'a29784',TIMBER)
    b.beam((-5.881,-2.411,.06),(-5.881,.961,.332),.081,LIGHT)
    racks(b,-5.254,6.119,-pi/2,4)

BRONZE='544237'


def grocer(b,x,y,angle=0):
    with b.at(x,y,angle):
        for a,h in rectangle(0,0,3.491,3.344):
            b.post(a,h,-.294,.036,2.625,'b3b0a5',6)
        for side in range(4):
            with b.at(0,0,side*pi/2):
                n=17
                for j in range(n):
                    c=GREEN if j%2==0 else BRIGHT
                    a,d=3.659*(j/n-.5),3.659*((j+1)/n-.5)
                    b.front((a+d)*.5,-1.83,2.017,d-a,.268,c)
                    b.face([(a,-1.83,2.283),(d,-1.83,2.283),(d*.623,-1.14,2.599),(a*.623,-1.14,2.599)],c)
                    b.face([(a*.623,-1.14,2.599),(d*.623,-1.14,2.599),(0,0,3.537)],c)
                b.beam((-1.741,-1.701,2.251),(0,0,3.436),.042,'b7b6af')
        for row in (-1,1):
            with b.at(0,row*1.173,pi if row==1 else 0):
                b.box(0,0,-.163,3.57,.812,1.034,'316748')
                for j in range(5):
                    with b.at((j-2)*.697,0):
                        col=b.rand.choice(['debd52','af4934','7b963f','db8c35','b8bc77'])
                        b.box(0,0,.864,.649,.764,.137,'755e40')
                        b.box(0,.034,1.0,.597,.671,.054,'4c613c')
                        for k in range(9):
                            b.post((k%3-1)*.178,(k//3-1)*.202,1.041,.1,.118,shade(col,.94+.105*(k%3)),5,.041)
                        if j%2:
                            b.box(-.105,-.268,1.105,.017,.016,.244,WOOD)
                            b.box(-.105,-.268,1.313,.197,.019,.104,CREAM)
def market(b):
    for k in range(3):grocer(b,(k-1)*3.83,.02,pi if k==1 else 0)
    grocer(b,-4.052,3.93)
    for j in range(3):
        b.box(4.925,2.294+.712*j,-.221,.674,.658,.934,'474944')
        b.box(4.925,2.294+.712*j,.72,.721,.688,.181,'c79253')
    b.box(2.271,2.316,-.26,.962,1.227,1.059,'28503e')
    b.box(2.271,2.316,.795,.994,1.251,.132,'d48b50')


def low_wall(b):
    # C07. Broad curved corners, six courses plus the edge-on cap. The
    # article shows bare soil, later greenery is on P12.
    def ring(r):
        return [(3.09*sx+r*cos(i*pi/20),5.64*sy+r*sin(i*pi/20))
                for sx,sy,k in [(1,1,0),(-1,1,10),(-1,-1,20),(1,-1,30)]
                for i in range(k,k+11)]
    outline=ring(2.739)
    b.shell(ring(2.634),-.669,1.013,'63543b',top='63533d')
    for i,(x,y) in enumerate(outline):
        a,d=outline[(i+1)%len(outline)]
        length=hypot(a-x,d-y)
        with b.at((x+a)*.5,(d+y)*.5,atan2(d-y,a-x)):
            b.box(0,0,-.703,length+.051,.294,1.126,'a4573b',BRICK)
            b.box(0,0,.422,length+.026,.324,.093,'a05e40')
            n=math.ceil(length/.113)
            for j in range(n):b.box(((j+.5)/n-.5)*length,0,.509,length/n-.01,.315,.021,'c7805a')
    lamp(b,False)

def street_planter(b):
    planter(b,0,0,.0,1.576,1.223,True,3142)
    for s in (-1,1):
        b.box(.0,.641*s,.149,1.583,.067,.098,'456850')
        b.box(.0,.641*s,.498,1.583,.067,.098,'3e6955')

def bollard(b):
    b.post(0,0,-.316,.082,1.197,'8c9391',10)
    b.post(0,0,.822,.089,.052,'c4c1af',10)
    b.post(0,0,.641,.086,.051,'353d41',10)


def shrubs(b):
    """Low, uneven planting inside the brick edge on J43 and J44."""
    from planting import leafmass
    for row in range(19):
        y=(row-9)*.795
        for col in range(13):
            x=(col-6)*.821
            if hypot(max(0,abs(x)-3.09),max(0,abs(y)-5.64))>2.05:continue
            with b.at(x+b.rand.uniform(-.097,.098),y+b.rand.uniform(-.076,.084)):
                tint=b.rand.choice(['45653a','60763d','3f5f36','4c6c42','51683c','567340'])
                h=b.rand.uniform(.55,.747)
                leafmass(b,(0,0,h),(.767,.706,.486),tint,1,.16)
                if row in (0,18) or col in (0,12):
                    leafmass(b,(-.091,.132,h+.029),(.576,.587,.576),shade(tint,1.07),2,.136)

def refill(b):
    """J43. Approximate height from the brick courses. The nozzle sits
    under the hood, leaving an open recess above the circular drip tray."""
    blue='174598'
    edge='113a7f'
    b.post(0,0,-.226,.158,.262,edge,20)
    b.post(0,0,.022,.116,.94,blue,24)
    for i in range(6):
        a=i*pi/3
        b.post(.138*cos(a),.138*sin(a),.035,.008,.011,STEEL,6)
    b.post(0,0,.897,.119,.012,'c8c7c1',24)
    b.post(0,0,.953,.119,.035,edge,24)
    b.post(0,0,.989,.099,.006,'6a757f',20)
    for i in range(5):b.box(0,(i-2)*.031,.995,.131,.006,.003,'35373c')
    # Curved recess, pale bottle outline, metal push button and nozzle.
    for i in range(10):
        a=(i-4.5)*.292
        with b.at(.103*sin(a),.103*cos(a),-a):
            b.box(0,0,.961,.033,.024,.521,blue)
    b.box(0,.058,1.024,.091,.011,.208,'c7c6ba')
    b.box(0,.058,1.231,.054,.011,.042,'c7c6ba')
    for s in [-1,1]:b.beam((s*.042,.058,1.226),(s*.016,.058,1.253),.011,'c7c6ba')
    b.post(0,0,1.421,.118,.107,blue,24)
    b.post(0,-.016,1.378,.016,.043,'b5b4ae',10)
    b.post(0,-.016,1.373,.012,.011,'71777b',10)
    for i in range(12):
        a=i*pi/6
        b.face([(0,-.122,.808),(.044*cos(a),-.118,.808+.044*sin(a)),
                (.044*cos(a+pi/6),-.118,.808+.044*sin(a+pi/6))],'c6c9c9')
    b.front(0,-.124,.798,.021,.02,'405670')
