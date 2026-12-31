"""Street frontages after the move. D92–96, S11 and surface profile D61.

Closely spaced roof returns can be one block over several homes and garages.
One character in a run controls a segment of elevation, not necessarily a
property or occupier. Buildings, site outlines, picking and garden paths
use the same offsets in map/data/addington.json.
"""
from estate import casement, garage_door, roofs, FASCIA, FRONTS
from detail import *
from pathlib import Path
import json

groups=json.loads((Path(__file__).resolve().parents[2]/'map/data/addington.json').read_text())
IVORY='e2d8c4'
BRICK_RED='af684b'
TILE_HUNG='995038'
RED_ROOF='814c36'
SLATE_ROOF='5e585b'

def doorway(b,x,palette,gable):
    b.box(x,-.201,-.56,1.42,1.13,.67,'b2a48e')
    b.box(x,-.608,-.61,1.56,.788,.629,'947966')
    b.box(x,-.109,.092,1.135,.171,2.17,FASCIA)
    b.front(x,-.204,.142,.958,2.015,palette,TIMBER)
    b.front(x,-.217,.985,.745,.994,'56707a',GLASS)
    b.front(x,-.228,.985,.056,.994,FASCIA)
    b.box(x+.339,-.239,.842,.092,.064,.076,'ceb06e')
    b.box(x,-.56,2.297,1.737,1.164,.123,FASCIA,base=True)
    if gable:
        with b.at(x,-.56,pi/2):
            b.hip(0,0,2.441,1.126,1.712,.565,'6b5046',0,FASCIA,FASCIA,over=.086,along_x=True)
    else:
        b.face([(x-.88,-1.147,2.41),(x+.88,-1.147,2.41),(x+.88,0,2.861),(x-.88,0,2.861)],'795549',TILE)
    for s in (-1,1):
        b.beam((x+s*.68,-.032,1.785),(x+s*.68,-.753,2.328),.081,FASCIA)

def gable(b,x,y,w,ext,e,rise,tile,wall,upper=False):
    with b.at(x,y,pi*.5):
        b.box(-ext/2+.153,0,-.93,ext+.33,w,.93+e,wall,BRICK if wall!=IVORY else PLAIN,top=False)
        b.hip(1.43-ext*.5,0,e,2.86+ext,w,rise,tile,0,wall,FASCIA,over=.147,along_x=True)
        for s in (-1,1):
            b.beam((-ext-.161,s*(w/2+.156),e),(-ext-.161,0,e+rise+.02),.134,FASCIA)
        with b.at(-ext-.157,0,-pi/2):
            if upper:
                b.front(0,0,e+.428,.446,.445,FASCIA)
                for j in range(3):b.front(0,-.018,e+.501+j*.12,.384,.053,'646464')
    return -ext

def garage(b,w,d,h,wall,tile):
    b.box(0,0,-1.01,w,d,h-1.03,wall,BRICK)
    b.hip(0,0,h-2.049,w,d,2.049,tile,.54,over=.176,trim=FASCIA)
    n=max(1,int(w/2.758))
    for j in range(n):garage_door(b,((j+.5)/n-.5)*w,-d/2,min(w/n-.39,2.47),'756758')

def row(b,w,d,top,pal,code):
    tile=SLATE_ROOF if pal in ('I','S') else RED_ROOF
    brick=BRICK_RED if pal!='I' else IVORY
    if code=='x':garage(b,w,d,top,BRICK_RED,tile);return
    if code in ('pp','qq'):
        # Taller bank of flats and the partly rendered blocks around
        # the retained tree. Articulation follows the street elevations.
        n=4
    elif code=='g':n=2
    else:n=len(code)
    pitch=w/n
    e=top-(1.97 if code in ('m','g','gg') else 2.798)
    if pal=='I':
        b.box(0,0,-.91,w,d,e+.91,IVORY)
        b.box(0,0,-.79,w+.024,d+.024,1.16,BRICK_RED,BRICK)
        b.hip(0,0,e,w,d,top-e,tile,0,IVORY,FASCIA,over=.177,along_x=True)
    else:roofs(b,w,d,top,top-e,brick,tile)
    flat=code in ('pp','qq')
    with b.at(0,-d/2):
        if pal in ('S','R') and not flat:
            b.box(0,-.016,2.696,w-.081,.038,e-2.719,TILE_HUNG,TILE)
            b.box(0,-.051,2.636,w-.048,.09,.091,'6d3d2a')
        for s in (-1,1):
            b.post((w/2-.134)*s,-.093,-.52,.058,e+.45,'564d44',6)
    for j in range(n):
        x=(j+.5-n*.5)*pitch
        h=1 if j<n/2 else -1
        style=code[j] if j<len(code) else code[-1]
        stepped=style in 'abdjf' and not flat
        # Pairs of gable ends at the outer edges on D93 street scene 3.
        off=-h*pitch*.173
        g=min(4.89,pitch*.56)
        ext=1.082 if style in 'ab' else .773
        if style=='d':ext=1.361
        with b.at(x,-d*.5):
            y=0
            if stepped:
                cover=IVORY if style in 'db' else TILE_HUNG if style=='j' else brick
                y=gable(b,off,0,g,ext,e,min(g*.523,top-e+.03),tile,cover,style in 'jf')
            if not flat and style in ('g','l','m','c'):
                garage_door(b,-h*pitch*.203,0,2.367,'8a7f70')
            elif not flat:
                casement(b,off,y,.752,min(2.119,pitch*.34),1.37,h,True)
                b.box(off,y-.09,2.142,min(2.32,pitch*.36),.182,.151,'b47752',BRICK)
            if not flat:
                if style!='d':doorway(b,h*pitch*.239,FRONTS[(j+ord(style))%len(FRONTS)],style in 'abdk')
                if pitch>=8.21:
                    casement(b,h*pitch*.364,0,3.285,1.1,1.183,h)
                    casement(b,h*pitch*.053,0,3.285,1.224,1.183,h)
                else:casement(b,h*pitch*.233,0,3.285,1.05,1.19,h)
            else:
                if j==1:doorway(b,.081,FRONTS[2],False)
                else:casement(b,0,0,.751,1.907,1.404,h,True)
                if code=='qq':casement(b,0,0,5.37,1.67,1.152,h,True)
            casement(b,off if not flat else 0,y,3.23,min(2.08,pitch*.34),1.21,h,True)
            if 0<j<n:b.post(-pitch*.5,-.112,-.21,.059,e+.17,'5a5047',6)
            if style=='d' and pitch>7:
                with b.at(h*1.849,-.68):
                    b.box(0,0,-.67,3.164,1.523,3.149,brick)
                    garage_door(b,0,-.761,2.512,'ded1bc')
        with b.at(x,d/2,pi):
            for s in [-1,1]:
                casement(b,s*pitch*.218,0,3.26,min(1.44,pitch*.359),1.233,s)
            b.window(-pitch*.213,0,.099,min(2,pitch*.417),2.046,FASCIA,2,1,False)
            b.window(pitch*.243,0,1.026,1.216,1.047,FASCIA,2,1,False)
    for sign in [-1,1]:
        with b.at(sign*.5*w,0,sign*pi/2):
            for p in [0,1]:
                casement(b,sign*d*.219,0,.948+2.346*p,1.116,1.083,sign)

def build(b,key):
    data=groups[key]
    e,n,h=data['origin']
    for x,y,a,z,w,d,top,pal,code,*_ in data['runs']:
        with b.at(x-e,y-n,math.radians(a),z-h):
            if code=='kjhhj':
                # The laser profile drops over the short garages at the
                # ends. The centre is drawn as one terrace.
                s=1 if a>0 else -1
                with b.at(-17.36*s,.71):
                    garage(b,4.97,5.84,4.48,BRICK_RED,SLATE_ROOF)
                with b.at(.04,.21):
                    row(b,29.73,d-.46,top,pal,'ejhje')
                with b.at(17.41*s,.17,pi*.5*s):
                    row(b,9.12,4.51,top-.187,'B','g')
            else:row(b,w,d,top,pal,code)
