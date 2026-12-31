"""Rivermead's two inward-facing terraces and their western lock-ups.
Local -Y faces the front. The small departures from the surfaces below are
sills, guttering and roof overhangs. See models/evidence.md for assumptions.
"""
from detail import *
from estate import casement, garage_door, roofs, FASCIA, FRONTS
from pathlib import Path
import json

plan=json.loads((Path(__file__).resolve().parents[2]/'map/data/rivermead-green.json').read_text())
WALL='aa6d51'
SLATES='61564e'


def doorway(b,x,y,coat):
    b.box(x,y-.138,-.27,1.42,.49,.38,'958774',base=True)
    b.box(x,y-.321,.081,1.27,.24,.047,'c8b9a5')
    b.front(x,y-.014,.08,1.14,2.195,'483731')
    b.box(x,y-.039,.125,1.063,.085,2.105,FASCIA)
    b.front(x,y-.086,.134,.949,2.031,coat)
    for s in [-1,1]:
        b.front(x+s*.212,y-.089,1.129,.335,.896,shade(coat,1.35))
        b.front(x+s*.212,y-.094,1.167,.264,.815,'657787',GLASS)
        b.front(x+s*.212,y-.089,.232,.333,.615,shade(coat,.73))
        b.front(x+s*.212,y-.095,.267,.27,.54,coat)
    b.box(x,y-.107,.964,.349,.039,.062,'b5b09d')
    b.box(x+.383,y-.127,1.02,.105,.061,.034,'999b8d')
    b.box(x-.652,y-.062,1.874,.152,.128,.201,'413d34')
    b.front(x-.652,y-.131,1.91,.12,.114,'f1e2bc')


def glazed_entry(b,red):
    """Present-day outer frames, fitted over the standard terrace openings.

    Local origin is the doorway centre at the brick face. Keep the two
    outer frames separate from the older fabric for timeline comparisons.
    """
    side=-1 if red else 1
    paint='ac2331' if red else '303339'
    trim='eeede6'
    brass='d2b473'
    # Return the white jambs to the brickwork, including the narrow side
    # light on the left of the red leaf and the right of the charcoal one.
    b.box(side*.198,-.088,.106,1.569,.176,2.197,trim)
    b.front(side*.759,-.18,1.041,.313,1.198,'819096',GLASS)
    b.front(side*.759,-.18,.249,.313,.74,'d5d7d2' if red else '65727b',PLAIN if red else GLASS)
    b.box(0,-.178,.198,.946,.037,2.052,'443735')
    b.box(0,-.198,.214,.915,.026,2.023,paint)
    for s in (-1,1):
        x=s*.192
        # Two raised bottom panels and two narrow leaded lights.
        b.front(x,-.215,.339,.329,.649,shade(paint,.63))
        b.box(x,-.22,.371,.273,.015,.583,shade(paint,1.09))
        b.front(x,-.215,1.149,.244,.959,shade(paint,.67))
        b.front(x,-.22,1.164,.209,.928,'617785',GLASS)
        for z in (1.383,1.852):
            for a in (-1,1):
                for c in (-1,1):
                    b.beam((x,-.227,z+c*.108),(x+a*.073,-.227,z),.009,'a8aba1')
        b.front(x,-.225,1.164,.009,.928,'a8aba1')
    b.box(0,-.225,1.028,.336,.034,.077,brass)
    b.front(0,-.245,1.045,.296,.027,'746040')
    b.box(side*.389,-.229,1.18,.047,.045,.21,brass)
    b.box(side*.345,-.266,1.255,.129,.053,.027,brass)
    # Tiled steps up to the extension. The adjoining door keeps its
    # original building line, with just a single shallow threshold.
    for i in range(3 if red else 1):
        depth=.49+.306*i
        top=.184-.099*i
        b.box(side*.151,-depth/2,-.29,1.664,depth,top+.257,'804f43',BRICK)
        for j in range(-1,2):
            b.box(side*.151+j*.558,-depth+.151,top-.033,.551,.336,.033,
                  '826e62' if red else 'aaa59b')


def lamp(b):
    # Slim footway column with a short shoe and compact head.
    b.post(0,0,-.52,.104,1.31,'61706e',10,.086)
    b.post(0,0,.78,.089,.11,'bac1b6',10,.068)
    b.post(0,0,.88,.068,4.11,'a4aca6',10,.044)
    b.post(0,0,4.96,.065,.104,'778684',9)
    b.box(0,-.108,5.02,.182,.402,.063,'788386',base=True)
    b.box(0,-.194,4.965,.174,.265,.062,'f0eee1',base=True)
    b.box(0,-.103,.155,.069,.01,.37,'4c5758')


def pier(b):
    b.box(0,0,-.46,.359,.359,1.43,'bd7951',BRICK)
    b.box(0,0,.966,.37,.37,.035,'ab8973')
    b.box(0,0,.997,.386,.386,.078,'926045',BRICK)


def wall(b):
    b.box(0,0,-.55,2.09,.256,.904,'98543a',BRICK)
    b.box(0,0,.351,2.10,.318,.074,'a39484')
    for j in [-1,0,1]:
        b.box(.696*j,0,.423,.68,.322,.033,'b6a393')


def homes(b,w,d,h,n,north):
    # D66 and D67. Upper hanging tiles, opposing entrance pairs, the
    # long living-room window and smaller opening light at the front.
    pitch=w/n
    roofs(b,w,d,h,1.965,WALL,'776552' if north else SLATES,hang=True)
    for i in range(n):
        x=pitch*(i+.5-n/2)
        s=1 if i%2==0 else -1
        if north and n==2:s=-s
        with b.at(x,-d/2):
            casement(b,-s*1.03,-.104,3.53,1.954,1.185,-s,True)
            casement(b,s*1.385,-.104,3.53,1.358,1.185,s)
            # The row opposite the low extensions has pale panels
            # below the living-room windows and paired entrance paths.
            if north:
                b.box(-s*1.025,-.024,.112,2.238,.091,.72,'d6d8cf')
                for j in range(5):
                    b.box(-s*1.025,-.077,.137+.13*j,2.216,.022,.021,'b9bdb6')
                casement(b,-s*1.025,-.02,.842,2.136,1.285,-s,True)
                doorway(b,s*1.346,0,'433d3a' if n==3 and i==0 else 'e6e6dc')
            else:
                casement(b,-s*1.037,0,.366,2.127,1.797,-s,True)
                b.box(-s*1.03,-.108,1.52,2.084,.044,.066,FASCIA)
                doorway(b,s*1.346,0,FRONTS[(n+i)%6])
            b.box(s*2.387,-.026,.087,.129,.198,2.38,'d7c9ae')
            b.box(0,-.311,2.342,pitch-.016,.77,.094,FASCIA,base=True)
            b.box(0,-.326,2.435,pitch-.016,.798,.055,'57514d')
            for q in [-1,1]:
                b.box(q*(pitch/2-.06),-.072,2.603,.044,.097,2.359,'6b4b3e')
        with b.at(x,d/2,pi):
            casement(b,-1.217,0,3.37,1.542,1.246,1)
            casement(b,1.015,0,3.37,1.968,1.246,-1,True)
            casement(b,-.006,0,.964,1.321,1.20,-1)
            b.window(1.493,0,.135,1.369,2.031,FASCIA,2,1,False)
            b.door(-1.364,0,.089,.914,2.078,'e3dfd0')
            b.post(-2.154,-.09,-.12,.064,5.163,IRON,8)
            for j in range(3):
                b.box(-2.154,-.08,.68+j*1.707,.147,.15,.037,DARK)
        b.post(x+.917,1.104,h-.677,.11,.558,LEAD,8)
        b.post(x+.917,1.104,h-.131,.146,.056,'77736d',8)


def felt(b,w,d,h,count):
    # A local overhead photograph shows smooth flat felt, broad repairs
    # and fine laps. The pattern of weathering is illustrative. Keep a
    # single flat datum across each whole run, including the edge trims.
    z=h-.025
    a=w*.5+.038
    f,r=-d*.5-.185,d*.5+.09
    b.box(0,(r+f)/2,z-.173,w+.113,r-f,.173,'484c51',base=True,top=False)
    rng=Random(91307+count)
    pitch=w/count
    colours={5:['535a64','7e8080','80807a','585f69','929597'],
             6:['656b6e','60666b','787a79','555a61','595f66','6c7072']}[count]
    for i,colour in enumerate(colours):
        x0,x1=-a+i*pitch,-a+(i+1)*pitch
        if i==count-1:x1=a
        for n in range(6):
            y=f+n*(r-f)/6
            t=(r-f)/6
            lap=.031 if n else 0
            if lap:
                b.flat((x0+x1)/2,y+lap/2,z,x1-x0,lap,shade(colour,.92))
            b.flat((x0+x1)/2,y+(t+lap)/2,z,x1-x0,t-lap,shade(colour,rng.uniform(.977,1.024)))
        # Speckled mineral finish on the more weathered lengths. Tiny
        # irregular islands, heavier towards the garden edge.
        faded=colour in ('7e8080','80807a','787a79')
        for j in range(73 if faded else 9):
            x=rng.uniform(x0+.14,x1-.14)
            y=r-.16-rng.random()**1.65*(r-f-.36)
            radius=rng.uniform(.026,.136 if faded else .071)
            points=[]
            for k in range(6):
                ang=k*pi/3
                size=radius*rng.uniform(.54,1.)
                points.append((x+size*cos(ang),y+size*sin(ang),z+.008))
            b.face(points,shade(colour,rng.choice((.76,.86,1.12,1.18))))
    for y in [r,f]:
        b.box(0,y,z-.142,2*a+.067,.06,.156,'868887' if y==r else '454950')
    for sign in [-1,1]:
        b.box(sign*a,(r+f)/2,z-.123,.068,r-f,.145,'62676a')


def lockups(b,w,d,h,count):
    pitch=w/count
    b.box(0,.04,-.761,w,d-.08,h+.563,'95614b',BRICK)
    felt(b,w,d,h,count)
    for j in range(count):
        x=(j+.5)*pitch-w*.5
        garage_door(b,x,-d*.5,pitch-.356,
                    ['506555','738187','596762','6a6b70','4e625c','838176'][j%6])
        b.box(x,-d*.5-.29,-.042,pitch-.07,.66,.113,'b2a797')
    for j in range(count+1):
        x=j*pitch-w/2
        b.box(x,-d*.5,.01,.207,.383,h-.151,'a57459',BRICK)
        b.box(x,-d*.5-.02,-.32,.225,.392,.552,'735649',BRICK)
        b.front(x,-d*.5-.196,1.91,.126,.062,'61463b')
    with b.at(0,d/2,pi):
        rain(b,0,-.116,h-.101,w+.146,[-w/2+.234,w/2-.234],IRON)


def front(b,w,d,h,style):
    # R25 / D66. The low end of the single pitch faces the common.
    e=2.529
    low,high=-d/2-.161,d/2+.017
    a=w/2
    b.box(0,0,-.726,w,d,e+.726,WALL,BRICK)
    b.face([(-a,low,e),(a,low,e),(a,high,h),(-a,high,h)],'836f62' if style==2 else SLATES,TILE)
    for s in [-1,1]:
        pts=[(s*a,low,e),(s*a,high,e),(s*a,high,h)]
        b.face(pts if s==1 else pts[::-1],WALL,BRICK)
        b.beam((s*a,low,e),(s*a,high,h),.085,FASCIA)
    b.box(0,high-.036,h-.022,w+.02,.095,.074,LEAD)
    if style==2:
        # Flush vent tile visible just below the window line in the
        # local view. Offset vertically to clear the sloping roof mesh.
        def vent(x,y,w,depth,z,col):
            b.face([(u,v,e+(h-e)*(v-low)/(high-low)+z)
                    for u,v in rectangle(x,y,w,depth)],col)
        vent(.96,-.71,.416,.33,.012,'a28b76')
        vent(.96,-.71,.275,.192,.02,'564139')
        for k in (-1,0,1):
            vent(.96+k*.077,-.71,.059,.158,.03,'403330')
        # Two roof lights on the approved front elevation.
        for x in [-1.287,-.376]:
            for width,dep,z,c in [(.92,.9,.035,LEAD),(.772,.757,.059,'597682')]:
                pts=[]
                for u,v in rectangle(x,.011,width,dep):
                    pts.append((u,v,e+(h-e)*(v-low)/(high-low)+z))
                b.face(pts,c,GLASS if z>.045 else PLAIN)
    s=1 if style in [0,2,3] else -1
    rain(b,0,low,e,w,[s*(a-.18)],'60574e')
    doorway(b,s*1.35,-d/2,'dfded0' if style in (2,3) else FRONTS[style])
    casement(b,-s*.96,-d/2,.988,2.107,1.178,s,True)


def wing(b,w,d,h,variant):
    # The return on the end plot has its own ridge below the main one.
    e=roofs(b,w,d,h,1.856,'ad7053',SLATES,hang=True)
    for i in (1,-1):
        with b.at(0,-i*d/2,0 if i>0 else pi):
            casement(b,0,-.109 if i>0 else 0,3.388,1.719,1.202,i,True)
            if i>0:
                b.box(0,-.046,.041,w-.026,.1,2.063,'996953',TIMBER)
                casement(b,0,-.106,.902,1.686,1.209,-i,True)
            else:
                b.window(0,0,.147,w-.574,2.043,FASCIA,3,1,False)
                b.box(0,-.263,-.093,w-.449,.722,.226,STONE)
    # Blind flank on the 2017 revision, with matching boards and eaves.
    with b.at((1 if variant else -1)*w*.5,0,pi/2 if variant else -pi/2):
        b.front(0,-.044,.285,d,e-.305,'a4745a',TIMBER)
        for k in range(4):
            b.front(-d*.442,-.063,.421+k*.054,.227,.027,'594440')


def utility(b,w,d,h,glazed):
    b.box(0,0,-.421,w,d,h+.203,'ad7359',BRICK)
    b.box(0,0,h-.245,w+.188,d+.184,.199,'d2cfc1')
    b.box(0,0,h-.055,w+.21,d+.192,.07,'635f57')
    for sign in [-1,1]:
        with b.at(sign*w/2,0,sign*pi/2):
            if glazed:
                casement(b,0,0,.622,d-.215,h-.96,sign,True)
            else:b.door(0,0,.125,1,2.01,'b8b3a6')
    casement(b,0,-d/2,.71 if glazed else 1.103,w-.312 if glazed else 1.58,1.72 if glazed else 1.065,1)
    rain(b,0,-d/2-.105,h-.048,w+.175,[w*.5-.158],IRON)


def build(b,group):
    u,v,z=group['origin']
    for x,y,a,level,kind,w,d,h,i in group['plots']:
        with b.at(x-u,y-v,radians(a),level-z):
            if kind=='homes':homes(b,w,d,h,i,a==0)
            elif kind=='lockups':lockups(b,w,d,h,i)
            elif kind=='front':front(b,w,d,h,i)
            elif kind=='wing':wing(b,w,d,h,i)
            elif kind in ('utility','glass'):utility(b,w,d,h,kind=='glass')
            else:raise ValueError(kind)


def register(entry):
    east,north,angle=plan['datum']
    c,s=cos(radians(angle)),sin(radians(angle))
    for name,group in plan['groups'].items():
        u,v,z=group['origin']
        entry('road',name,lambda b,g=group:build(b,g),east+c*u-s*v,north+s*u+c*v,angle,
              group['start'],group.get('end'),' '.join(group['refs']),group['seen'],z)
