"""The Loddon footbridge and park furniture.

M22 fixes the timber span to 33.4 m. Upper and last laser returns
(D61) vary along the deck. Interpolate the walk from 3.5 through 4.55
to 3.25 m above our local datum. Details after V01 and V02.
"""
from masonry import *


def bridge(b):
    def deck(u):
        t=u/16.705
        return .002-.139*t+1.154*(1-t*t)
    count=18
    edge=1.28
    wood='998979'
    # Two solid laminated girders. Join successive boards with a small
    # overlap to keep the bowed profile without cracks in silhouette.
    for i in range(count):
        x=-16.705+33.41*i/count
        w=33.41/count
        y=x+w
        a,c=deck(x),deck(y)
        b.beam((x,0,a-.163),(y,0,c-.163),2.57,'5e554a',.151,TIMBER)
        for j in range(11):
            u=x+w*j/11
            v=x+w*(j+1)/11
            b.beam((u,0,deck(u)-.043),(v-.007,0,deck(v)-.043),2.481,
                   shade('aa9480',b.rand.uniform(.903,1.079)),.087,TIMBER)
        for s in [-1,1]:
            q=s*edge
            b.beam((x-.01,q,a-.222),(y+.01,q,c-.222),.216,shade(wood,.801),.806,TIMBER)
            b.beam((x-.01,q,a+.2),(y+.01,q,c+.2),.247,wood,.068,TIMBER)
            b.beam((x,q,a+.679),(y,q,c+.679),.137,'918270',.158,TIMBER)
            b.beam((x-.006,q,a+1.201),(y+.006,q,c+1.201),.198,'978e7e',.095,TIMBER)
            b.beam((x-.006,q,a+1.26),(y+.006,q,c+1.26),.228,'b0a695',.031,TIMBER)
            for j in range(11):
                u=x+(j+1)*w/12
                h=deck(u)
                b.box(u,q+s*.086,h-.011,.065,.063,1.202,
                      shade('928574',b.rand.uniform(.86,1.13)),TIMBER)
            if i==0:b.box(x,q+s*.074,a-.45,.136,.125,1.67,'706453',TIMBER)
            b.box(y,q+s*.074,c-.487,.136,.121,1.691,'786957',TIMBER)
            for dz in [-.36,.053,.68,1.124]:
                b.beam((y,q+s*.138,c+dz),(y,q+s*.164,c+dz),.048,'40413d')
        b.beam((y,-1.21,c-.35),(y,1.21,c-.35),.11,'68625a',.27)
    for s in [-1,1]:
        x=s*16.161
        b.box(x,0,-2.13,1.47,2.92,deck(x)+1.84,'887e68')
        b.box(17.45*s,0,-1.25,1.72,2.62,deck(x)+1.096,'907e69')
        for j in range(9):
            u=(16.71+j*.165)*s
            b.box(u,0,deck(16.705*s)-.133-.016*j,.162,2.429,.121,'ac9881',TIMBER)
    b.box(-18.1,1.58,-.46,.164,.164,1.93,'766040',TIMBER)
    with b.at(-18.1,1.58,pi/2):
        b.box(0,0,.963,.39,.112,.497,'776c50')
        b.front(0,-.058,1.035,.314,.347,'eddfac')
        b.front(0,-.064,1.21,.27,.129,'425630')


def gate(b):
    # Offset hinged gate between two projecting rails. Location from
    # the kissing_gate nodes, timber construction suggested by V10.
    timber='756143'
    for x,y in [(-1.46,0),(-.69,-1.01),(.649,-1.01),(1.46,0)]:
        b.box(x,y,-.411,.169,.17,1.75,timber,TIMBER)
        b.box(x,y,1.33,.178,.18,.065,'928164')
    for h in [.35,.77,1.135]:
        for s in [-1,1]:
            b.beam((1.46*s,0,h),(.69*s,-1.01,h),.053,'8a7155',.132,TIMBER)
        b.box(0,-1.011,h,1.33,.071,.127,'917f5e',TIMBER)
    with b.at(-1.46,0,-.311):
        for h in [.279,.54,.811,1.09]:
            b.box(1.075,0,h,2.146,.067,.103,timber,TIMBER)
        for x in [.134,2.071]:
            b.box(x,.058,.218,.138,.084,1.01,timber,TIMBER)
        b.beam((.139,-.054,.332),(2.076,-.054,1.13),.062,timber,.135,TIMBER)
        for z in [.352,1.048]:
            b.box(.238,.097,z,.461,.047,.075,IRON)
    b.box(1.461,-.092,1.16,.128,.036,.127,'f5ca47')


def seat(b):
    for x in [-.89,.89]:
        b.box(x,.197,-.26,.089,.091,1.098,'354139')
        b.box(x,0,.341,.093,.511,.093,'354139')
    for j in range(3):b.box(0,-.179+j*.172,.433,2.24,.161,.07,'b78e5d',TIMBER)
    p=[(-1.164,.14,.571),(1.164,.14,.571),(1.164,.14,.893),(.52,.14,.834),(.17,.14,.944),
       (-.42,.14,.922),(-.87,.14,.896),(-1.164,.14,.92)]
    for u,v in zip(p[2:-1],p[3:]):
        # Split the top edge into boards with variable natural width.
        for y in [.09,.14]:
            b.face([(v[0],y,.571),(u[0],y,.571),(u[0],y,u[2]),(v[0],y,v[2])],'b88050',TIMBER)
        b.face([v,u,(u[0],.09,u[2]),(v[0],.09,v[2])],'cb9a66',TIMBER)
    for x in [-.89,.89]:
        for z in [.768,.642]:b.box(x,.08,z,.031,.017,.031,IRON)


def boardwalk(b):
    for x in [-1.92,1.92]:
        b.box(x,0,-1.545,.44,2.11,1.42,'908675')
    for y in [-.803,.803]:
        b.box(0,y,-.315,4.43,.164,.329,'5f513f',TIMBER,base=True)
        for x in [-2,-1,0,1,2]:b.box(x,y,-.3,.119,.12,1.503,'615542',TIMBER)
        for z in [.357,.669,1.097]:b.box(0,y,z,4.276,.081,.118,'927a5a',TIMBER)
    for i in range(27):
        b.box((i-13)*.165,0,0,.159,1.658,.109,shade('978067',b.rand.uniform(.788,1.063)),TIMBER)



def field_rail(b):
    # A unit of fencing between the gate and the field boundary. The
    # caller stretches the rails in X. Posts stay about a hand wide.
    for i in range(3):
        x=(i-1)*.329
        b.box(x,0,-.397,.054,.107,1.626,'766247',TIMBER)
        b.box(x,0,1.22,.056,.109,.044,'8b745b')
    for h in [.349,.72,1.086]:
        b.box(0,.021,h,1,.058,.117,'947b5a',TIMBER,base=True)
        for x in [-.329,0,.329]:
            b.box(x,.06,h+.064,.004,.021,.026,IRON)
