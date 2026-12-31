"""Number 6, Library Parade and the shops facing the passage from Headley Road.

M19–21 for the changing widths, D13–24 for height, shop bays and service
elevations. Shelves, posters, garage doors, gates and railings are interpretations.
"""
from masonry import *
from detail import rain, sash, panel_door, planter, vent, wall_cap
from inn import lettering

BLUE='384551'
BROWN='704235'
WINE='73392e'
OFFWHITE='e2decf'
OCHRE='dbac50'
STEEL='7a8184'
GREY='67675f'

def frontage(b,x,y,w,z=0,h=2.67,n=4,bars='433e36',door=0,paper=False):
    """Shop window, with a raised stall riser and a separate display band."""
    with b.at(x,y,z=z):
        b.box(0,-.05,-.15,w,.11,h+.21,bars)
        span=(w-.09)/n
        for i in range(n):
            centre=(i+.5-n*.5)*span
            isdoor=door==i
            sill=.073 if isdoor else .392
            b.front(centre,-.12,sill,span-.063,h-sill-.49,'394d58' if isdoor else '526971',GLASS)
            b.front(centre,-.119,h-.411,span-.058,.33,'657d80',GLASS)
            if isdoor:
                b.box(centre+.19,-.173,.716,.032,.079,.587,'c9b995')
                b.front(centre,-.14,1.49,span*.51,.071,'deddaf')
            elif paper and w>2.2:
                # Display cards are deliberately blank.
                for k in range(2):
                    b.front(centre,-.133,.603+.561*k,span*.489,.39,
                            ('c5aa83','ebe2cd','97aca7','aa7c66')[(k+i)%4])
            if not isdoor:b.box(centre,-.134,.327,span,.153,.061,'9c958a')
        b.box(0,-.089,h-.013,w+.09,.242,.091,shade(bars,1.18))

def fascia(b,x,y,z,w,hue='e5ded0',words='',ink=BLUE,h=.56):
    b.box(x,y-.096,z,w,.212,h,hue)
    b.box(x,y-.154,z+h-.018,w+.048,.247,.053,shade(hue,.79))
    if words:
        lettering(b,words,x,y-.222,z+h*.5,min(w-.35,len(words)*h*.385),h*.5,ink)

def old_shop(b):
    # M19 no. 6. Local +Y faces the road. The map fixes only the envelope.
    b.box(0,0,-.838,9.42,21.43,4.44,'975b40',BRICK)
    b.hip(0,0,3.604,9.49,21.57,2.351,'685042',.64)
    with b.at(0,0,pi):
        frontage(b,0,-10.74,8.614,h=2.586,n=7,bars='3f5e5c',door=3,paper=True)
        fascia(b,0,-10.742,2.647,8.813,'315c5a','CO-OP',CREAM,.731)
        rain(b,0,-10.95,3.604,9.801,[-4.42,4.42])
    for sign in (-1,1):
        with b.at(sign*4.713,0,sign*pi/2):
            for dx in [-7.529,-3.766,.125,4.34,8.11]:
                sash(b,dx,0,2.21,2.184,.872,CREAM,3,1)
    panel_door(b,2.749,-10.741,.012,1.43,2.394,BLUE)
    b.box(-1.75,-10.783,.018,3.662,.162,2.74,'524c45',TIMBER)
    b.stack(-2.1,-5.43,4.82,.712,.742,2.041)
    b.box(5.993,-19.136,-.64,5.31,8.196,3.36,'925b45',BRICK)
    b.hip(5.993,-19.136,2.717,5.44,8.231,.943,'766d62',0,'9c6441',tex=SLATE)
    b.box(5.94,-23.3,.11,3.552,.165,2.29,'645749',TIMBER)

def wide_shop(b):
    # M21 shows a skew northern frontage on the enlarged block.
    outline=[(-10.55,-13.28),(12.41,-13.24),(12.44,10.60),(-10.21,15.51)]
    b.shell(outline,-.977,5.452,'ad7956',BRICK,top='706a61')
    for j in range(4):
        x,y=outline[j];u,v=outline[(j+1)%4]
        w=hypot(u-x,v-y)
        with b.at((x+u)*.5,(y+v)*.5,atan2(v-y,u-x)):
            b.box(0,0,4.411,w+.04,.269,.427,'9a755d',BRICK)
            b.box(0,0,4.816,w+.09,.376,.084,'c6b9a0')
            b.post(-w*.46,-.092,-.436,.058,4.947,GREY)
            if j==2:
                for side in [-1,1]:
                    frontage(b,7.169*side,0,7.087,h=2.866,n=6,bars=BLUE,door=None,paper=True)
                frontage(b,0,0,6.681,h=2.88,n=6,bars=BLUE,door=2)
                fascia(b,0,0,2.978,21.722,'3f716c','CO-OP',CREAM,1.145)
                b.box(0,-.845,2.876,22.335,1.952,.171,OFFWHITE,base=True)
            elif j:
                for k in range(7):
                    x=(k-3)*3.132
                    if k%2==1:sash(b,x,-.013,3.098,2.49,.783,CREAM,4,1)
                    b.box(x-1.545,-.046,-.201,.247,.213,4.59,'a06348',BRICK)
    for i in (-1,0,1):
        b.box(-.878+i*5.53,1.123,4.469,3.737,9.18,.245,STEEL,top='849093')
        for j in range(7):b.flat(-.878+i*5.53,-2.72+j*1.323,4.732,3.81,.062,'cbc2ae')
    vent(b,8.081,-9.479,4.464,2.151,1.728,1.091)
    b.box(0,-13.341,.055,4.332,.24,3.289,'616364')
    for j in range(15):b.front(0,-13.481,.24+j*.199,4.314,.04,'9c9f96')
    panel_door(b,-6.339,-13.361,.014,1.436,2.419,BLUE)
    b.box(-.991,-13.907,3.574,14.362,1.612,.219,OFFWHITE,base=True)

def garage_row(b):
    # 13 divisions between the same ends on M20 and M21.
    b.box(0,0,-.85,32.58,4.575,3.321,'977253',BRICK)
    b.box(0,0,2.467,32.774,4.937,.135,'5c5b50',top='858176')
    for j in range(13):
        u=(j-6)*2.503
        col=('687166','546368','836d53','405f60','85634e')[j%5]
        b.box(u,-2.314,.019,2.358,.107,2.226,'463f36')
        b.front(u,-2.381,.105,2.235,2.036,col,TIMBER)
        b.box(u,-2.42,.96,.162,.062,.048,'c3b9a2')
        for z in [.201,2.043]:b.front(u,-2.393,z,2.207,.06,shade(col,.82))
        b.box(u-1.193,-2.349,-.34,.164,.231,2.796,'ae815b',BRICK)
        for i in range(6):b.flat(u+(i-2.5)*.389,0,2.608,.064,4.928,'6d6a5b')
    rain(b,0,-2.407,2.537,32.7,[-15.88,-5.119,5.119,15.88])

def conveniences(b):
    b.box(0,0,-.9,5.244,11.326,3.607,'ac7757',BRICK)
    b.box(0,0,2.681,5.508,11.585,.197,'85816e',top='776f64')
    with b.at(2.661,0,pi/2):
        for i in [-1,1]:
            b.box(3.832*i,0,-.21,1.114,.146,2.446,'3e5654')
            sash(b,i*1.902,-.006,1.897,1.949,.523,'beb6a3',3,1)
        fascia(b,0,0,1.731,1.226,BLUE,'WC',WHITE,.571)


def ramp(b,x,y):
    # D23. Short straight north ramp with 4.8 m going and a level platform.
    with b.at(x,y,pi):
        b.box(-2.61,-1.1,-.94,5.22,2.2,1.121,'908776',top='b4af9f')
        b.face([(0,-1.962,.184),(4.8,-1.962,-.355),(4.8,-.312,-.355),(0,-.312,.184)],'b4af9f')
        for dy in [-.292,-2.018]:
            b.face([(0,dy,-.717),(4.8,dy,-.717),(4.8,dy,-.351),(0,dy,.185)],'8e8375')
            for j in range(5):b.post(j*1.2,dy,.182-j*.134,.037,1.047,IRON,6)
            for z in [.77,1.166]:b.beam((0,dy,z),(4.803,dy,z-.537),.047,IRON)
        for j in range(5):b.post(-1.3*j,-2.082,.183,.041,1.064,IRON)
        for z in [.73,1.18]:b.box(-2.6,-2.082,z,5.241,.054,.054,IRON)

def rail(b,x,y,z,w):
    b.box(x,y,z,w,.046,.629,STEEL)
    for i in range(4):b.front(x,y-.035,z+.057+.159*i,w,.057,'afb8b7')
    b.box(x,y,z+.969,w,.075,.063,IRON)
    slots=round(w/2.14)
    for j in range(slots+1):b.box(x+w*(j/slots-.5),y,z,.049,.061,1.016,IRON)

def square_sign(b,x,y,z,w):
    # Identifying word in a simple sign board. No photograph or copied logo.
    b.box(x,y,z,w,.186,w,'274b75')
    b.front(x,y-.103,z+.267*w,w*.843,.478*w,'e8b342')
    lettering(b,'LIDL',x,y-.128,z+.514*w,.691*w,.243*w,'324b72')

def market_store(b):
    # D24 final construction elevations, D13 paragraphs 2–3 and 31.
    # Keep the glass entrance on the corner facing Library Parade.
    white='e8e5df';grey='50565a';red='b96544'
    b.box(-.89,.074,-1.248,20.416,55.715,5.101,white)
    b.box(-.856,.08,3.761,20.55,56.173,4.616,white)
    b.box(-.84,.081,8.35,20.62,56.21,.192,'c0c1b9',top='838482')
    # Balcony and the set-back top floor, in warm brick.
    b.box(-.465,.166,8.49,16.725,53.103,3.045,red,BRICK)
    b.box(-.468,.13,11.464,20.31,55.966,.368,'6e7675',top='9a9e96',base=True)
    b.box(-.463,.15,11.778,20.42,56.11,.123,'979e99',top='9ba099')
    for i in range(2):
        ysign=-1 if i==0 else 1
        for j in range(3):
            x=j*5.88-6.31
            b.box(x,ysign*9.976,11.899,5.299,16.088,.046,'8d918c')
            for dy in [-4.4,0,4.4]:
                b.flat(x,ysign*9.976+dy,11.952,5.328,.051,'b3b2a8')
        for xx in [-4.69,-2.591]:vent(b,xx,ysign*4.15,11.921,1.46,2.831,.656)
    for sign in [-1,1]:
        with b.at(0,0,sign*pi*.5):
            x=.08*sign
            with b.at(x,-10.275+sign*.856):
                rail(b,0,-.046,8.459,55.583)
                for j in range(13):
                    u=(j-6)*4.09
                    sash(b,u,1.86-sign*.38,8.526,1.44,2.202,grey,2,1,'495e67',None)
                    b.box(u-1.87,.106,8.456,.083,.132,3.034,grey)
                rain(b,0,-.118,8.413,56.07,[-25.06,-12.34,14.615,25.63],WHITE)
                for j in range(15):
                    u=(j-7)*3.35
                    if sign==1 and (u< -22 or -11.43<u< -6.01):continue
                    if sign==-1 and (u>22 or u< -20):continue
                    sash(b,u,-.017,5.31,2.632,1.772,grey,3,1,'58707a','cecdc9')
                    if j%3==1:b.front(u+1.666,-.038,5.265,.601,1.861,OCHRE)
                for j in range(16):
                    u=(j-7.5)*3.32
                    if sign>0 and u< -9.43:continue
                    if j in (2,4,5,6,11,12,13):
                        b.box(u,.071,-.293,3.06,.445,3.642,grey)
                        for n in range(11):b.front(u,-.162,.277+n*.252,2.83,.192,'929794')
                    else:
                        sash(b,u,.072,2.162,2.622,.866,grey,2,1,'526669')
    with b.at(0,-27.799):
        frontage(b,-.916,0,19.521,h=3.576,n=16,bars=IRON,door=14)
        b.box(-.862,-.241,3.684,20.646,.461,.399,'bdc6c5')
        b.box(-.888,-.126,3.964,20.68,.267,.278,white)
        for j in range(7):
            u=-9.517+j*2.86
            sash(b,u,-.25,5.271,2.322,1.859,grey,3,1,'5f737b')
            if j<6:b.front(u+1.422,-.278,5.223,.47,1.932,OCHRE)
        b.box(8.638,-.697,2.899,.127,1.383,.193,IRON)
        square_sign(b,8.62,-1.202,3.284,1.936)
        for i in range(4):sash(b,-6.927+i*4.07,1.396,8.431,1.677,2.199,grey,2,1)
        rail(b,-.78,-.294,8.48,20.63)
        for i in range(7):
            b.box(-9.42+i*2.94,-.483,3.671,.049,.59,.064,WHITE)
        for i in range(5):
            u=3.643-i*2.538
            for side in (-1,1):b.post(u+side*.464,-1.89,-.52,.034,1.36,IRON)
            b.box(u,-1.89,.803,.932,.086,.064,IRON)
    # Arcade on the car park side and its glazed vertical circulation core.
    with b.at(9.333,-17.872,pi/2):
        frontage(b,-7.823,-.014,4.265,h=3.615,n=4,bars=IRON,door=1)
        for j in range(4):
            sash(b,-3.831+j*2.455,0,2.03,1.91,1.206,grey,2,1)
        square_sign(b,-8.135,-.274,4.967,2.496)
        b.box(-1.2,-2.492,3.644,17.841,5.662,.312,'aeada0',top='88867d',base=True)
        b.box(-1.13,-5.327,3.579,17.973,.193,.467,'c1c4bd')
        for j in range(5):
            u=-9.894+j*4.262
            b.box(u,-4.929,-.76,.153,.181,4.56,'858477')
            b.box(u,-2.513,3.392,.154,5.344,.26,'bcbab2')
            b.box(u+1.11,-3.061,3.541,.409,.368,.124,WHITE,base=True)
        b.box(8.95,-.726,-1.028,3.21,1.547,13.707,white)
        for i in range(3):
            sash(b,8.95,-1.528,.281+i*4.029,2.461,3.814,grey,3,2,'567882',None)
        # Display trolleys on the photographed sheltered corner.
        for i in range(3):
            with b.at(-9.269+i*1.253,-1.013):
                b.box(0,0,-.37,.951,.733,.871,grey,base=True)
                for j in range(3):
                    b.box(0,0,.481+.198*j,.987,.689,.184,['9e683e','78864b','af7340'][i])
                    b.front(0,-.35,.521+.198*j,.944,.056,'483e34')
    with b.at(-.89,27.954,pi):
        for j in range(5):sash(b,6.72-j*3.32,-.246,5.239,2.12,1.818,grey,2,1)
        b.box(6.37,-.029,-1.471,5.295,4.044,13.951,'dad9cc')
        for j in range(3):sash(b,6.192,-2.088,.101+4.073*j,2.829,3.874,IRON,3,2)
        for j in (-1,1):frontage(b,j*2.41,-.074,4.233,h=3.244,n=4,bars=grey,door=2)
        b.box(3.521,-2.061,12.347,6.002,.146,.162,grey)
    ramp(b,-3.61,28.096)


def bay(b,x,w):
    # Three planes to a projecting shop window, with a shallow metal cap.
    inner=w-.792
    outline=[(-.5*w,0),(-.5*inner,-.853),(.5*inner,-.853),(.5*w,0)]
    with b.at(x,-6.22):
        b.shell(outline,-.833,1.061,'97664c',BRICK,top=False)
        b.shell(outline,2.353,.112,'71554b',top=False,base=True)
        cap=[(-.5*w+.135,.071),(-.5*inner+.125,-.157),(.5*inner-.125,-.157),(.5*w-.135,.071)]
        for i in range(3):
            u,v=outline[i];q,r=outline[i+1]
            b.face([(u,v,2.452),(q,r,2.452),(*cap[i+1],3.083),(*cap[i],3.083)],'8a6b59',TILE)
            with b.at((u+q)*.5,(v+r)*.5,atan2(r-v,q-u)):
                opening=hypot(q-u,r-v)
                sash(b,0,0,.24,opening,2.12,WINE,1 if i!=1 else 3,1,'455a60',None)
                b.box(0,-.036,.129,opening,.236,.104,OFFWHITE)
        b.face([(u,v,3.086)for u,v in cap],OFFWHITE)

def parade(b):
    # The first-storey shell and shop rhythm are shared with the later work.
    wall='995941'
    p=[(-13.771,6.19),(-13.236,-3.537),(-10.235,-6.19),(13.537,-6.19),(13.537,6.19)]
    b.shell(p,-1.05,6.738,wall,BRICK,top='8b8578')
    b.box(.52,-6.211,2.956,25.54,.147,.121,'c5a889')
    with b.at(-11.753,-4.876,-.723):
        frontage(b,0,-.03,3.712,h=2.715,n=4,bars=WINE,door=1)
        sash(b,0,-.09,3.549,3.543,1.902,WINE,4,1)
    for x in (-5.438,-1.549,5.988,9.938):
        bay(b,x,2.841)
        sash(b,x,-6.236,3.511,1.347,1.912,WINE,2,1,'5c6f71')
    for x in (-8.199,-3.517,2.245,8.042):
        if x!=2.245:sash(b,x,-6.219,3.926,2.243,1.466,WINE,3,1)
        frontage(b,x,-6.241,2.013,h=2.472,n=2,bars=WINE,door=1)
    for x,w in [(-8.484,2.618),(-3.469,7.019),(7.962,7.395)]:
        fascia(b,x,-6.462,2.579,w,OFFWHITE)
    with b.at(-13.342,.495,-pi/2+.052):
        for i in range(2):sash(b,3.319-i*2.429,-.08,3.366,1.753,1.945,WINE,2,2)
        fascia(b,2.19,-.156,2.481,3.15,OFFWHITE)
        b.front(.176,-.117,1.215,1.668,1.068,'dbd4c2')
    with b.at(.06,6.215,pi):
        for i in range(8):
            x=(i-3.5)*3.16
            if i%3!=0:sash(b,x,0,.971,1.743,1.213,CREAM,3,1)
            else:panel_door(b,x,0,-.035,1.178,2.207,BROWN)
            sash(b,x,0,3.582,2.217,1.434,CREAM,3,1)
        b.box(-11.565,-.25,-.65,3.437,.519,3.579,'89583d',BRICK)
        b.front(-11.565,-.531,-.04,3.07,2.634,'5d5953',TIMBER)
    for x in [-10.275,12.95]:
        b.post(x,-6.31,-.343,.064,6.099,'593d35')
    rain(b,0,6.211,5.741,27.32,[-9.623,.57,9.937],BROWN)
    # Separate tall entrance, retained as the axis of the new upper part.
    b.box(2.235,-6.462,-.671,2.593,.513,6.188,'915b42',BRICK)
    sash(b,2.235,-6.735,2.66,1.669,2.786,WINE,3,1,'64737b',None)
    panel_door(b,2.235,-6.733,.056,1.389,2.339,WINE)
    fascia(b,2.235,-6.777,2.469,2.084,'844c40','LIBRARY PARADE',CREAM,.319)

def hip(b):
    b.hip(-.08,.015,5.68,27.19,12.487,2.817,'634635',.958,over=.23)
    b.hip(2.235,-5.678,5.388,2.729,2.484,1.773,'674839',0,'995941',over=.144)
    b.face([(1.427,-7.111,5.397),(3.043,-7.111,5.397),(2.234,-7.111,6.506)],GLAZE,GLASS)
    b.box(2.236,-7.133,5.392,.069,.047,1.154,WINE)
    rain(b,0,-6.458,5.683,27.56,(),BROWN)

def signs(b):
    # One named café is dated in the proprietor's interview. Other tenants
    # are not extrapolated across the 40-year life of the building.
    lettering(b,'CRUMBS',-3.491,-6.698,2.863,1.919,.261,'533831')
    lettering(b,'LIBRARY PARADE',-.32,-6.413,3.235,2.034,.163,CREAM)
    for i in range(3):
        vent(b,-6.81+i*1.22,6.735,2.328,.971,.576,.678,'c1c1bc',False)
    b.box(-13.759,1.341,1.56,.172,2.427,1.22,OFFWHITE)
    with b.at(-13.873,1.346,-pi/2):
        lettering(b,'LIBRARY PARADE',0,0,2.241,2.125,.168,'674633')

def construction(b):
    # D16 guides the stepped form. D19 and D20 support the scaffolding,
    # not a finished building. Keep openings in the structure unglazed.
    brick='976047'
    concrete='b2aa96'
    b.box(0,.873,5.691,26.683,13.921,.332,concrete)
    b.box(-6.591,12.682,-1.161,9.136,13.312,9.78,brick,BRICK)
    b.box(9.627,13.971,-1.163,7.523,15.561,10.034,brick,BRICK)
    b.box(1.482,11.372,-1.0,5.111,12.041,13.353,'868380')
    for i in range(3):
        z=2.836+i*3.102
        b.box(2.47,15.641,z,10.88,3.205,.199,concrete)
        for j in range(6):
            b.post(-2.832+j*2.122,17.152,z,.054,1.08,STEEL)
        b.box(2.451,17.147,z+.987,10.798,.047,.055,STEEL)
    for z,y,w,d,n in [(5.99,2.025,26.29,14.53,10),(9.101,4.891,24.62,14.56,9)]:
        b.box(0,y,z,w,d,.283,concrete)
        b.box(0,y+d/2-.083,z,w,.184,2.952,brick,BRICK)
        for sign in [-1,1]:
            b.box((w/2-.1)*sign,y,z,.21,d,2.95,brick,BRICK)
            for j in range(5):b.front((w/2-.21)*sign,y-2+j,.2+z,.22,.082,BROWN)
        for i in range(n+1):
            b.box(w*(i/n-.5),y-d/2+.08,z,.252,.381,3.114,concrete)
        b.box(0,y-d/2+.03,z+2.84,w,.38,.251,'908776')
        b.box(0,y,z+2.984,w+.14,d+.06,.218,concrete,base=True)
    # Street and east returns only. Boarded lifts, cross-bracing and a
    # protected access platform above the trading shopfronts.
    for x,y,a,w,n in [(0,-7.807,0,27.668,14),(-14.217,1.34,-pi/2,18.337,9)]:
        with b.at(x,y,a):
            for j in range(n+1):
                xx=w*(j/n-.5)
                b.post(xx,0,-.66,.032,13.74,STEEL,6)
                if j%3==0 and j<n:
                    for k in [0,4,8]:b.beam((xx,-.047,1.+k),(xx+w/n,-.047,5.+k),.053,STEEL)
            for z in [3.321,5.332,7.345,9.366,11.406]:
                b.box(0,.39,z,w,.998,.082,'8b7b5f',TIMBER,base=True)
                b.box(0,-.12,z,w,.092,.169,'b79768')
                for dh in [.667,1.116]:b.box(0,-.036,z+dh,w,.046,.047,STEEL)
            sheeting=min(4.158,w*.26)
            b.box(-w*.5+sheeting*.5,-.093,2.386,sheeting,.103,10.313,'b3b8b6')
            for j in range(6):b.front(-w*.5+sheeting*.5,-.175,2.621+j*1.816,sheeting,.079,'7f9693')
