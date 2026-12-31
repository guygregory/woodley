"""Winnersh Triangle. Two slender curved platforms, not one flat block.

The same track alignment is used by rail.js. Origins in station.json are
grid metres above 35 m OD. V38 gives the early appearance. V39–V46
separate the later fittings, building and two routes under the tracks.
The intermediate trestle spacing is representative.
"""
from pathlib import Path
import json
from inn import lettering
from detail import *
from loddon import barrel

plan=json.loads((Path(__file__).resolve().parents[2]/'map/data/station.json').read_text())
points=plan['alignment']
edge=plan['edge']
width=plan['width']
black='292e30'
tar='403b33'
oak='8e7b62'
rail='5b5850'
navy='20334c'
snow='f6f2de'
yellow='eec04c'
timber='48443a'
metal='878887'

def section(x):
    for a,c in zip(points,points[1:]):
        if x<=c[0]:
            f=(x-a[0])/(c[0]-a[0])
            return (a[1]+f*(c[1]-a[1]),a[2]+f*(c[2]-a[2])+1.07-8.7,
                    atan2(c[1]-a[1],c[0]-a[0]))
    raise ValueError(x)

def runs(side):
    limit=80.3 if side>0 else 77.7
    positions=[-86.7]+[x for x,_,_ in points if -86.7<x<limit]+[limit]
    for x0,x1 in zip(positions,positions[1:]):
        y0,z0,_=section(x0)
        y1,z1,_=section(x1)
        yield x0,x1,y0,y1,z0,z1

def strip(b,side,left,right,z,col,tex=PLAIN):
    # Crossfall is small. Run U along the track for the timber plank seams.
    for u,v,y,t,a,c in runs(side):
        b.face([(u,y+left,a+z),(v,t+left,c+z),
                (v,t+right,c+z),(u,y+right,a+z)],col,tex)

def fitted(b,x,side):
    y,z,a=section(x)
    return b.at(x,y,a+(pi if side<0 else 0),z)

def shelter(b):
    # A shallow recess in the back fence. Scalloped edge on the 1987 canopy.
    for s in (-1,1):
        b.box(2.35*s,6.08,-2.72,.142,1.54,2.58,tar,TIMBER)
        b.box(2.28*s,6.25,.03,.076,1.08,2.27,metal)
        b.box(2.28*s,6.25,.71,.082,.93,1.29,'839899',GLASS)
        b.box(2.28*s,5.7,0,.116,.103,2.34,rail)
    b.box(0,6.39,-.14,4.7,1.27,.14,tar,base=True)
    b.flat(0,6.33,.002,4.6,1.11,oak,TIMBER)
    b.box(0,6.911,0,4.69,.14,2.29,'99968a',TIMBER)
    for j in (-2,-1,0,1,2):
        b.box(j*1.06,6.807,0,.083,.085,2.32,rail)
        b.box(j*1.06,6.59,.08,.071,.38,.34,rail)
    b.box(0,6.45,.42,4.24,.43,.082,'76624d',TIMBER)
    b.box(0,6.66,.58,4.23,.075,.24,timber)
    b.box(0,6.01,2.268,5.08,2.23,.14,metal,base=True)
    for i in range(-19,20):
        b.box(i*.13,6.01,2.372,.071,2.26,.067,'aaa89b')
    b.box(0,5.13,2.18,4.84,.097,.109,rail)
    b.box(0,5.47,2.155,1.46,.19,.09,snow)

def platform(b):
    for s in (-1,1):
        # The reading end has the wider left-hand view of the trestles.
        strip(b,s,*sorted([s*edge,s*(edge+width)]),0,oak,TIMBER)
        strip(b,s,*sorted([s*edge,s*(edge+.102)]),.009,snow)
        for x0,x1,y0,y1,z0,z1 in runs(s):
            def along(q,r,col,w,h,tex=PLAIN):
                b.beam((x0,y0+s*q,z0+r),(x1,y1+s*q,z1+r),w,col,h,tex)
            along(edge+width/2,-.089,tar,width,.166)
            along(edge+.069,-.145,'9d8768',.098,.204,TIMBER)
            along(edge+.433,-.339,timber,.207,.314,TIMBER)
            along(edge+width-.259,-.339,timber,.207,.314,TIMBER)
            along(edge+.52,-1.188,tar,.132,.144)
        left=-86.7
        end=80.3 if s>0 else 77.7
        for j in range(57):
            x=left+.17+(end-left-.34)*j/56
            with fitted(b,x,s):
                for q in (edge+.46,edge+width-.259):
                    b.box(0,q,-3.42,.213,.218,3.21,timber)
                b.box(0,4.56,-.587,.246,2.213,.25,rail)
                b.beam((0,edge+.424,-1.57),(0,edge+width-.044,-.42),.12,tar)
                if j<56:
                    b.beam((0,edge+.481,-1.36),((end-left-.34)*s/56,edge+.481,-.31),.123,tar)
        # From the stair view and the two platform photographs, not a
        # continuous over-track bridge. Leave open bays by both shelters.
        sx=11 if s>0 else -9
        for a,c in [(left,sx-2.3),(sx+2.3,end-.25)]:
            steps=round((c-a)/2.53)
            for j in range(steps):
                u=a+(c-a)*j/steps;v=a+(c-a)*(j+1)/steps
                with fitted(b,(u+v)/2,s):
                    b.box(0,5.715,-.056,v-u+.009,.079,1.639,timber,TIMBER)
                    b.box(-s*(v-u)/2,5.775,-.39,.119,.161,2.094,tar)
                    for z in (.21,1.33):b.box(0,5.82,z,v-u+.016,.079,.094,tar)
        with fitted(b,sx,s):shelter(b)
        with fitted(b,-86.65,s):b.box(0,4.57,0,.085,2.39,1.22,timber,TIMBER)
        for j in range(-5,6):
            x=j*15.62+(-4.4 if s>0 else -1.74)
            with fitted(b,x,s):
                b.box(0,5.711,0,.155,.127,3.658,black)
                b.box(0,5.729,2.944,.178,.169,.059,metal)
                b.box(0,5.227,3.544,.265,1.062,.187,rail,base=True)
                b.box(0,5.061,3.47,.247,.719,.137,'eee8d2',base=True)
                if j in (-4,-2,1,3,4):
                    b.box(0,5.621,1.712,.076,.056,.457,black)

def signs(b,modern=False):
    for s in (-1,1):
        for j in (-4,-2,1,3,4):
            x=j*15.62+(-4.4 if s>0 else -1.74)
            with fitted(b,x,s):
                base=navy if modern else 'e3e1d6'
                b.box(0,5.561,1.734,2.727,.088,.406,base)
                for y in (1.76,2.105):b.front(0,5.51,y,2.682,.012,snow if modern else '92938d')
                if b.lod>1 or j==3:
                    lettering(b,'Winnersh Triangle',0,5.503,1.933,2.394,.205,snow if modern else black)
        with fitted(b,43.63,s):
            b.box(0,5.541,0,.082,.101,2.745,black)
            b.box(0,5.22,2.703,.08,.721,.096,black)
            for t in (-1,1):
                with b.at(t*.045,5.054,t*pi/2):
                    b.box(0,0,2.062,.588,.056,.592,navy if modern else black)
                    lettering(b,'1' if s==1 else '2',0,-.039,2.361,.23,.379,snow)
        if modern:
            strip(b,s,*sorted([s*(edge+.686),s*(edge+.788)]),.012,yellow)
            with fitted(b,11 if s>0 else -9,s):
                b.box(.226,6.77,.917,1.39,.12,1.101,'e4e1d0')
                for j in range(7):
                    b.front(.226,6.694,1.1+j*.119,1.15,.023,'81959b')
            for x in (-51,59):
                with fitted(b,x,s):
                    b.box(0,5.521,0,.129,.104,3.051,black)
                    b.box(0,5.18,2.986,.141,.79,.075,black)
                    for t in (-1,1):
                        with b.at(.08*t,4.791,t*pi/2):
                            b.box(0,0,2.38,1.51,.13,.546,black)
                            for k in range(3):
                                for u in (-.389,-.078,.514):
                                    b.front(u,-.071,2.487+k*.137,.33 if u<0 else .199,.032,'cc8430')

def tactile(b):
    for s in (-1,1):
        strip(b,s,*sorted([s*(edge+.248),s*(edge+.627)]),.014,'a4957c',TILE)
        for x0,x1,y0,y1,z0,z1 in runs(s):
            n=round((x1-x0)/.46)
            for i in range(n):
                x=x0+(i+.5)*(x1-x0)/n
                with fitted(b,x,s):b.flat(0,edge+.437,.02,.012,.373,'686454')


def stairs(b):
    # OSM 368314776/777. The stairs descend along the track,
    # turn on landings, then descend across the embankment.
    for s in (1,-1):
        x0,x1,y1=(80.3,85.43,12.35) if s>0 else (77.7,83.48,-12.66)
        y,z,_=section(x0)
        y+=s*4.46
        landing=z-2.02
        base=(4.337 if s>0 else 4.609)-8.7
        def flight(x,y,a,z,end,length,n):
            with b.at(x,y,a):
                tread=length/n
                rise=(z-end)/n
                for j in range(n):
                    q=tread*(j+.5)
                    top=z-j*rise
                    b.box(q,0,top-.201,tread+.012,1.936,.196,rail,base=True)
                    b.box(q+.45*tread,0,top-.022,.056,1.862,.024,'dbcba2')
                for side in (-1,1):
                    yp=.979*side
                    for dz,d,h,col in [(-.241,.127,.33,tar),(1.06,.113,.095,black),(.72,.099,.067,'d0b546')]:
                        b.beam((0,yp,z+dz),(length,yp,end+dz),d,col,h)
                    for j in range(n*3+1):
                        u=j*tread/3
                        b.box(u,yp,z-.24-u*rise/tread,.069,.081,1.342,tar)
                for q in (-.64,.64):
                    b.beam((length*.53,q,-4.84),(length*.53,q,(z+end)/2-.092),.168,black)
        flight(x0,y,0,z,landing,x1-x0-.99,12)
        flight(x1,y+s,s*pi/2,landing,base,abs(y1-y)-1,19 if s==1 else 17)
        b.box(x1,y,landing-.286,2.02,2.02,.285,tar,TIMBER,base=True)
        for j in (-.883,.883):
            for k in (-.883,.883):
                b.box(x1+j,y+k,-4.95,.18,.184,landing+4.92,tar)
        for j in range(19):
            u=j*.11-.99
            b.box(x1+u,y-s*.974,landing,.069,.079,1.182,tar)
            b.box(x1+.974,y+u,landing,.079,.069,1.182,tar)
        b.box(x1+.974,y,landing+1.121,.13,2.07,.09,black)
        b.box(x1,y-s*.974,landing+1.121,2.07,.13,.09,black)
        b.box(x1,y1,base-.354,2.054,1.15,.35,metal)
        b.box(x1,y1,base-.007,1.894,.165,.013,yellow)

def booking(b):
    # Local −Y faces the forecourt. V41 looked towards the west end.
    # 15.4 × 5.3 (M22), ridge c.4.2 m over pavement (D61).
    brick='995742'
    b.box(0,.188,-.561,15.34,4.927,3.119,brick,BRICK)
    b.box(0,.165,-.241,15.42,5.009,.422,'675348',BRICK)
    b.hip(0,0,2.602,15.41,5.317,1.667,'53483e',0,'403f3e',black,over=.233)
    rain(b,0,-2.879,2.661,15.84,(-7.52,-1.951,4.68,7.45),black)
    rain(b,0,2.867,2.661,15.84,(),black)
    for s in (1,-1):
        with b.at(s*7.715,0,s*pi/2):
            b.window(.45,-.006,.826,1.41,1.393,black,1,1,glass='d4d1bd')
            for k in range(7):
                b.front(0,-.05,2.703+.176*k,4.38-.57*k,.079,black)
            for q in (-1,1):b.beam((q*2.927,-.271,2.56),(0,-.271,4.296),.12,black,.18)
    # Recesses for the doors, a glazed screen, and green seats
    for u,w in ((-4.699,4.979),(5.903,2.81)):
        b.box(u,-2.309,.155,w,.117,2.179,black)
        b.window(u,-2.396,.219,w-.15,2.047,black,5 if w>4 else 3,2,glass='475b5c')
        b.front(u,-2.469,1.664,w-.22,.058,'949a94')
    for k in range(5):
        x=-6.645+k*.991
        b.front(x,-2.489,.585,.608,.303,'41774e')
        b.front(x,-2.495,.525,.67,.044,'86a07c')
    for q in (-1.626,3.986):
        b.box(q,-2.542,-.199,.523,.725,2.695,brick,BRICK)
        b.box(q,-2.557,-.189,.548,.734,.349,tar)
    b.box(.066,-2.505,0,2.662,.487,2.49,black)
    b.box(.066,-2.61,.071,2.492,.292,2.221,'535f5d',GLASS)
    for k in (-1.165,.064,1.274):
        b.box(k,-2.8,.106,.061,.068,2.24,metal)
    b.box(.074,-2.823,2.219,2.603,.117,.132,metal)
    for x in (1.917,2.682):
        b.window(x,-2.291,1.03,.619,1.034,navy,1,1,glass='deddd5')
    for x in (-5,-.8,1.41,5.23):
        with b.at(x,2.67,pi):
            if abs(x)<2:b.window(0,-.01,1.1,1.106,.997,black,2,1)
            else:panel_door(b,0,-.01,.081,1.233,2.087,'344552',black)
    b.box(.182,-2.888,2.339,3.73,.071,.363,navy)
    lettering(b,'Winnersh Triangle',.182,-2.943,2.516,2.991,.211,snow)
    # Freestanding station board, P18. Distinct from bus and road signs.
    with b.at(1.46,-7.16,-.06):
        b.post(0,0,-.7,.085,4.29,metal)
        b.box(0,0,2.538,.915,.087,1.04,snow)
        b.box(0,-.063,3.01,.891,.054,.55,'c33e33')
        for s in (-1,1):
            b.front(0,-.098,3.232+s*.077,.722,.038,snow)
            b.beam((.14*s,-.101,3.253+s*.077),(-.153*s,-.101,3.235+s*.264),.044,snow)
        lettering(b,'Winnersh',0,-.068,2.843,.644,.107,navy)
        lettering(b,'Triangle',0,-.068,2.677,.609,.107,navy)

def barrier(b):
    # The contemporary subdivision carries the public path on the
    # east and the paid route to platform 2 on the west. V43.
    # The public route continues straight. The paid route bends as
    # soon as it clears the arch. Keep the fence outside the turn.
    for s in (-1,1):
        pieces=10 if s>0 else 8
        for j in range(pieces):
            y=s*(.99+2*j)
            b.box(0,y,-.21,.085,2.03,1.876,tar,TIMBER)
            b.box(0,y+.99,-.244,.149,.134,2.014,black)
        with b.at(0,2*s*pieces,-.13 if s>0 else -.45):
            for j in range(6 if s>0 else 13):
                x=-.949-j*1.978
                b.box(x,0,-.29,1.992,.085,2.099,tar,TIMBER)
                b.box(x-.949,0,-.364,.122,.142,2.228,black)

def arch(b):
    # 1849 embankment. Locally the opening is skew to the tracks.
    # Shear the entire barrel, not its two faces in isolation.
    brick='874638'
    width=4.279
    deck=4.026
    barrel(b,0,width,10.06,1.823,1.602,deck,brick,.339)
    for side in (-1,1):
        b.box(side*2.932,0,-1.044,1.588,10.06,deck+1.044,brick,BRICK)
        b.box(side*2.189,0,1.477,.251,10.176,.139,'8c6b54')
        b.box(0,5.039*side,3.982,7.457,.309,.205,'874c3c')
        b.box(0,5.039*side,4.166,7.448,.326,.359,'766859')
        b.box(0,5.039*side,4.47,7.496,.411,.096,'928673')
        b.box(0,4.481*side,3.866,7.451,1.085,.163,brick)
        for j in (-3.45,-1.735,0,1.735,3.45):
            b.box(j,side*5.016,4.477,.074,.071,1.216,black)
        for z in (4.913,5.25,5.604):b.box(0,5.016*side,z,7.023,.044,.05,black)
        for s in (-1,1):
            with b.at(2.73*s,5.09*side,-s*side*.209):
                a=0;c=side*5.88
                for j in (-.44,.44):
                    b.face([(j,a,-.93),(j,c,-.93),(j,c,.853),(j,a,4.151)][::1 if j*side<0 else -1],brick,BRICK)
                b.beam((0,0,4.123),(0,c,.846),.97,'96795d',.165)
                b.box(0,c,-.93,.887,.51,1.834,brick,BRICK)
    b.box(0,0,3.952,4.389,10.079,.117,brick)
    # The height mesh averages a 4 m opening over 3.125 m samples.
    # Continue the bank into the splayed returns. The path passes
    # through the brick barrel only, leaving no extra holes at the sides.
    for s in (-1,1):
        b.box(s*6.403,0,-.84,5.414,8.488,4.714,'80754c',top='725c4c')
        for t in (-1,1):
            a=(s*3.533,t*4.969,4.096);c=(s*9.631,t*4.233,3.782)
            d=(s*10.21,t*13.2,-.327);e=(s*4.057,t*10.751,.409)
            b.face([a,c,d,e][::s*t],'8a9350')
            b.face([a,e,(e[0],e[1],-.457),(a[0],a[1],-.61)],'7c734c')
    b.verts=[(x,y-.556*x,z) for x,y,z in b.verts]
