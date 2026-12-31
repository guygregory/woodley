"""Exterior street types, not personal addresses. See models/evidence.md.

Each plot in rivermead.json is [E,N,angle,z,type,width,depth,top,
variant or count,front garden length]. The JS plan reads this too.
Dimensions are in metres. Every shared ridge is a single piece.
"""
from pathlib import Path
import json
from detail import *

plans=json.loads((Path(__file__).resolve().parents[2]/'map/data/rivermead.json').read_text())
BRICKS=['b27857','a66a52','ad654a','af7653','9f603f']
ROOFS=['614c42','665447','57463f','715041','5c5047']
FRONTS=['315954','743b34','49586b','404542','658290','93483b']
FASCIA='e9e3d1'


def casement(b,x,y,z,w,h,hand=1,bars=False):
    # Outer frame and an unequal opening light with a fanlight.
    b.front(x,y-.012,z-.046,w+.088,h+.096,'4a433b')
    b.front(x,y-.032,z,w,h,FASCIA)
    b.front(x,y-.052,z+.062,w-.13,h-.115,b.rand.choice(['546b75','405867','6b8590','617883']),GLASS)
    b.box(x+hand*w*.181,y-.067,z+.031,.061,.044,h-.045,FASCIA)
    b.box(x+hand*w*.327,y-.069,z+h*.718,w*.31,.05,.059,FASCIA)
    if bars:
        b.box(x-hand*w*.151,y-.068,z+.028,.053,.039,h-.044,FASCIA)
    b.box(x,y-.066,z-.079,w+.109,.181,.068,'cbbca3')
    reveal(b,x,y-.056,z,w,h,FASCIA)
    # Sealed opening light, hinges and a projecting drip below the sill.
    dx=hand*w*.327
    b.front(x+dx,y-.096,z+h*.718-.023,w*.277,.014,'736e65')
    for t in [.12,.583,.869]:
        b.box(x+hand*(w*.5-.023),y-.098,z+t*h,.025,.031,.081,'89867c')
    b.front(x,y-.158,z-.072,w+.082,.022,'766859')
    if w>1.42:
        # A dimmer strip at the room edge behind the fixed pane.
        # Use the same seed at all dates without re-rolling the palette.
        tone=['858580','798080','8d877e'][int(abs(x*7+z*13))%3]
        for j in range(3):
            u=x-hand*(w*.5-.09-.046*j)
            b.front(u,y-.054,z+.077,.046,h-.16,shade(tone,1-j%2*.19),GLASS)


def garage_door(b,x,y,w,colour):
    b.front(x,y-.013,.049,w+.127,2.143,'544439')
    b.box(x,y-.054,.108,w,.093,2.044,colour)
    for j in range(1,10):
        b.front(x,y-.114,.109+j*.203,w-.04,.038,shade(colour,.78))
    b.box(x,y-.139,.59,.266,.057,.061,'c4c1b6')
    b.box(x,y-.12,2.186,w+.22,.176,.113,'d9cfba')
    b.box(x,y-.119,-.213,w+.162,.412,.324,'91887a')
    b.box(x,y-.157,.572,.14,.031,.077,'514f4b')
    b.box(x,y-.188,.59,.155,.036,.032,'b8b2a2')
    for s in [-1,1]:
        b.box(x+s*(w*.5+.038),y-.082,.065,.07,.107,2.081,'e3ddcd')
        b.front(x+s*(w*.5-.005),y-.114,.132,.027,1.972,'403d37')
    for j in range(1,10):
        b.front(x,y-.116,.147+j*.203,w-.069,.013,shade(colour,1.27))


def roofs(b,w,d,h,rise,brick,tile,gable=True,hang=False):
    e=h-rise
    b.box(0,0,-1.12,w,d,e+1.12,brick,BRICK)
    b.box(0,0,-.71,w+.045,d+.037,1.04,shade(brick,.68),BRICK)
    b.hip(0,0,e,w,d,rise,tile,0 if gable else .75,brick,FASCIA,over=.136,along_x=True)
    if gable:ridge(b,0,0,h,w+.26,shade(tile,1.147))
    for i in [-1,1]:
        with b.at(0,-i*.5*d,0 if i>0 else pi):
            rain(b,0,-.155,e,w+.24,[-w*.5+.34],'5f5650')
            if hang and i>0:
                b.box(0,-.038,2.55,w-.012,.107,e-2.57,'985444',TILE)
                b.box(0,-.098,2.518,w,.113,.094,'673f32')
        if gable:
            x=i*(w*.5+.149)
            for s in [-1,1]:
                b.beam((x,s*(d*.5+.151),e),(x,0,h+.022),.119,FASCIA,.103)
            with b.at(i*.5*w,0,i*pi*.5):
                b.front(0,-.155,h-.823,.29,.215,'774936')
                for j in range(3):b.front(0,-.175,h-.814+.071*j,.23,.041,'473d36')
                # Air bricks at the foot and recessed joint below the eaves.
                for u in [-d*.34,d*.34]:
                    b.front(u,-.038,.166,.22,.104,'613e30')
                    for j in range(6):b.front(u-.082+j*.033,-.041,.185,.018,.064,'362d27')
                b.front(0,-.029,e-.208,d,.046,shade(brick,.66))
    return e


def pair(b,w,d,h,v):
    # Existing flank and front elevations D64 / D65 and D69. Low side
    # access and a band between storeys. Colour and handedness vary.
    brick=BRICKS[v%5]
    e=roofs(b,w,d,h,1.99,brick,ROOFS[v%5])
    for s in [-1,1]:
        x=s*w*.25
        with b.at(x,-d*.5):
            casement(b,s*1.66,0,3.13,1.62,1.045,s)
            casement(b,-s*1.24,0,3.017,2.09,1.196,-s)
            casement(b,-s*1.13,0,.84,2.39,1.186,s)
            # The garage and side opening are staggered behind two
            # distinct fascia lines, with brick piers between them.
            if v in (0,1,3,4):
                garage_door(b,1.64*s,0,2.58,['8a8370','ece1cc','775748','797974','53666c'][(v+s)%5])
                b.box(-.31*s,-.341,2.246,w*.398,1.133,.275,'f1e6d3',base=True)
                b.box(-.31*s,-.343,2.521,w*.401,1.168,.082,'5a524c')
                b.box(s*.218,-.126,.007,.279,.28,2.24,brick,BRICK)
                b.box(-.31*s,-.899,2.232,w*.397,.059,.077,'b6a994',base=True)
                b.box(-.31*s,-.935,2.482,w*.398,.042,.053,'62594b')
                porch_light(b,-s*.108,-.047,1.877)
            else:
                panel_door(b,s*1.92,0,.033,1.042,2.027,FRONTS[(v+s)%6])
                b.box(s*1.54,-.37,2.241,2.78,1.33,.27,'ede1cc',base=True)
                b.box(s*1.54,-.393,2.512,2.8,1.41,.069,'61564c')
                porch_light(b,s*1.116,-.045,1.957)
            if v%2==1:b.box(-s*1.27,-.02,2.618,2.24,.091,.301,'e0c9a1',TIMBER)
        with b.at(x,d*.5,pi):
            for side in [-1,1]:casement(b,side*1.59,0,3.054,1.87,1.14,s)
            casement(b,1.52,0,.88,2.09,1.179,-s)
            b.window(-1.43,0,.093,1.96,2.046,FASCIA,3,1,False)
        with b.at(w*.5*s,0,s*pi/2):
            panel_door(b,-1.71*s,0,.044,.86,2.063,FRONTS[(v+s)%6])
            if v%2==1:casement(b,1.09,0,1.092,.73,.91)
            b.box(-s*1.615,-.39,2.29,1.63,.994,.143,STONE,base=True)
    if v in (0,3,4):
        b.stack(.23,1.68,5.04,.726,.671,1.645,brick)


def block(b,w,d,h,v):
    # Two mapped halves with paired numbers on M12. Minimise assumptions
    # about internal layouts. A little entrance projects along the join.
    brick=BRICKS[(v+2)%5]
    e=roofs(b,w,d,h,2.264,brick,ROOFS[v])
    for s in [-1,1]:
        with b.at(0,-s*d*.5,0 if s>0 else pi):
            for x in [-6.05,-3.23,3.23,6.05]:
                casement(b,x,0,3.06,2.23,1.27,s if x<0 else -s,True)
                casement(b,x,0,.928,2.23,1.286,-s,True)
                b.front(x,-.024,2.3,2.23,.66,shade('95705a',1.04 if x<0 else .97),TIMBER)
            if s==1:
                b.box(0,-.46,-.613,3.45,1.61,5.433,brick,BRICK)
                b.hip(0,-.2,4.811,3.52,2.27,1.062,ROOFS[v],1,over=.15)
                casement(b,0,-1.272,2.83,2.31,1.507,1,True)
                for dx in [-.708,.708]:
                    panel_door(b,dx,-1.271,.068,1.02,2.14,FRONTS[(v+round(dx))%6])
                b.box(0,-1.61,2.379,3.31,1.32,.182,'b6afa0',base=True)
                b.box(0,-1.84,-.411,3.19,1.46,.489,STONE)
            else:
                casement(b,0,0,3.071,1.91,1.14)
                b.door(0,0,.027,1.37,2.164,FRONTS[v])
        with b.at(s*w/2,0,s*pi/2):
            for z in [1.1,3.19]:casement(b,.9,0,z,.861,1.131)


def row(b,w,d,h,v,style):
    n=v if style=='row' else 1 if style=='end' else 2
    idx=(int(w*3)+n+v)%5
    brick=BRICKS[idx]
    e=roofs(b,w,d,h,1.903,brick,ROOFS[idx],hang=True)
    bay=w/n
    for i in range(n):
        x=(i+.5)*bay-w/2
        s=1 if i%2==0 else -1
        with b.at(x,-d*.5):
            casement(b,-s*.204*bay,-.107,3.28,.421*bay,1.208,-s)
            casement(b,s*.201*bay,-.107,3.28,.295*bay,1.208,s)
            casement(b,-s*.186*bay,0,.39,.43*bay,1.734,-s)
            panel_door(b,s*.267*bay,0,.08,.995,2.085,FRONTS[(idx+i)%6])
            b.box(s*.267*bay,-.21,-.322,1.46,.621,.407,'9b9182')
            b.box(s*.414*bay,-.055,.035,.121,.141,2.363,CREAM)
            b.box(s*.267*bay,-.286,2.295,1.64,.916,.13,CREAM,base=True)
            b.box(s*.267*bay,-.286,2.423,1.65,.92,.066,'524539')
            if i>0:b.box(-bay/2,-.117,.12,.105,.187,4.676,shade(brick,.68))
        with b.at(x,d*.5,pi):
            casement(b,-1.11,0,3.11,1.88,1.235,s)
            casement(b,1.04,0,3.11,1.11,1.235,s)
            b.window(.721,0,.16,2.484,1.98,FASCIA,3,1,False)
            casement(b,-1.332,0,.98,1.598,1.103,-s)
    if style=='end':
        # The ridge is shorter than the depth on the separated plots.
        for s in [-1,1]:
            with b.at(s*w*.5,0,s*pi/2):
                casement(b,1.56,0,1,.93,1.12)
                casement(b,1.56,0,3.28,1.17,1.023)
                b.box(-1.53,-.034,1.943,.753,.208,.109,SILL)


def garages(b,w,d,h,v):
    b.box(0,0,-.91,w,d,h+.9,'8a5442',BRICK)
    b.box(0,0,h-.19,w+.27,d+.243,.176,'625a53',base=True)
    b.box(0,0,h-.026,w+.29,d+.27,.063,'807b6e')
    for j in range(v):
        x=(j+.5)*w/v-w/2
        garage_door(b,x,-d/2,w/v-.325,['646563','577579','615f52','716d61','757668'][j%5])
        b.box(x-w/(2*v),-d/2,.072,.138,.247,h-.186,'bb9c80',BRICK)
    rain(b,0,d/2,h,w,[-.4*w,.4*w])


def substation(b,w,d,h,v):
    b.box(0,0,-.83,w,d,h+.77,'904f3e',BRICK)
    b.box(0,0,h-.105,w+.154,d+.179,.121,STONE)
    for x in [-.82,.82]:
        b.box(x,-d*.5-.037,.17,1.571,.129,2.128,'48564f',TIMBER)
        for j in range(9):b.front(x,-d*.5-.115,.374+j*.19,1.201,.061,'383e38')
        b.box(x,-d*.5-.12,1.36,.299,.064,.229,'c49c48')


def later(b,w,d,h,v):
    # APP/X0360/A/01/1058463 paras 7–8 and D72, sheet of four
    # elevations. Three blocks around one forecourt. Hips turn away
    # from neighbours. Shallow projecting gables face the court.
    brick=['b77454','a66349','bc8060'][v-1]
    e=h-2.847
    b.box(0,0,-1.17,w,d,e+1.17,brick,BRICK)
    b.box(0,0,-.48,w+.09,d+.07,.913,shade(brick,.73),BRICK)
    b.hip(0,0,e,w,d,2.846,'6c5048',.69,over=.203)
    for s in [-1,1]:
        with b.at(0,-s*d/2,0 if s>0 else pi):
            rain(b,0,-.203,e,w+.35,[-w*.5+.27,w*.5-.27],'e6daca')
    n=3 if v==3 else 2
    pitch=w/n
    for i in range(n):
        s=1 if i==0 else -1
        x=(i+.5-n/2)*pitch
        with b.at(x,-d/2):
            gabled=i==0 or (v!=1 and i==n-1)
            off=-s*.786
            y=-.915 if gabled else 0
            if gabled:
                b.box(off,0,-.97,3.734,1.821,e+.97,brick,BRICK)
                with b.at(off,1.091,pi/2):
                    b.hip(0,0,e,4.013,3.751,2.44,'704e42',0,brick,FASCIA,over=.209)
                    for j in [-1,1]:b.beam((-2.24,j*2.091,e),(-2.24,0,e+2.429),.117,FASCIA)
                b.box(off,-.956,e+.47,.59,.149,.086,shade(brick,.83))
            casement(b,off,y,3.126,1.35,1.29,s)
            casement(b,off,y,.755,1.78,1.371,-s,True)
            b.box(off,y-.054,2.19,1.916,.198,.16,'c99d75',BRICK)
            if not gabled:
                with b.at(off+.174,1.44,pi/2):
                    b.box(0,0,4.6,1.528,1.43,1.42,'dbd1b9',TIMBER)
                    b.hip(0,0,6.018,1.53,1.431,.65,'6e493e',0,FASCIA,FASCIA)
                    with b.at(-.776,0,-pi/2):b.window(0,0,4.86,.985,1.02,CREAM,2,1,False)
            panel_door(b,1.53*s,0,.08,.939,2.037,FRONTS[(v+i)%6])
            porch_light(b,2.17*s,0,1.91)
            b.box(s*1.53,-.463,-.582,1.57,1.15,.672,STONE)
            with b.at(1.53*s,-.54,pi/2):
                b.hip(0,0,2.47,1.37,1.605,.67,'73483d',0,CREAM,FASCIA,over=.128,along_x=True)
                for k in [-1,1]:b.box(-.409,k*.654,.08,.115,.122,2.39,FASCIA)
        with b.at(x,d*.5,pi):
            for q in [-1,1]:casement(b,q*1.37,0,3.011,1.282,1.19,q)
            b.window(-1.16,0,.15,2.19,1.942,FASCIA,3,2,False)
            casement(b,1.23,0,1.04,1.42,1.03)
    for s in [-1,1]:
        with b.at(w*.5*s,0,s*pi/2):
            for z in [1.15,3.29]:casement(b,.43,0,z,.823,1.021,s)


def retained(b):
    # Same wall planes as bend.yard. A planning condition, so these
    # remain estimated even after the neighbouring houses are visible.
    for side,ht in [(-1,2.5),(1,3)]:
        with b.at(17.465*side,0,-side*pi/2):
            wall_cap(b,0,0,-1.41,26.76,.33,ht+1.38,'925a44','84604a')
            for j in range(-2,3):
                x=j*5.14
                for k in [-1,1]:
                    b.box(x,k*.164,1.03,2.95,.071,1.16,'995f48',BRICK)
                    b.box(x-2.42,k*.191,-.41,.36,.23,ht+.377,'884e39',BRICK)
    # The return follows the north side of the proposed block, clear of
    # its gables. The walls on the two flanks align to the long ranges.
    wall_cap(b,-8.62,24.28,-1.08,17.41,.29,3.54,'925a44','816150')
    wall_cap(b,-17.465,18.81,-1.08,.339,10.99,3.54,'925a44','816150')
    for i in range(5):b.box(-17.29+i*4.146,24.28,-.92,.32,.51,3.4,'834735',BRICK)


def build(b,key):
    group=plans[key]
    x0,y0,z0=group['origin']
    if key=='Carpenters':
        with b.at(0,0,radians(-28.43),.042):retained(b)
    for x,y,a,z,ty,w,d,h,v,_ in group['plots']:
        with b.at(x-x0,y-y0,radians(a),z-z0):
            if ty=='semi':pair(b,w,d,h,v)
            elif ty=='block':block(b,w,d,h,v)
            elif ty=='garages':garages(b,w,d,h,v)
            elif ty=='sub':substation(b,w,d,h,v)
            elif ty=='gables':later(b,w,d,h,v)
            else:row(b,w,d,h,v,ty)
