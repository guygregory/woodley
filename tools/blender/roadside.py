"""Road furniture at Showcase Roundabout and on the approach to The George.

M22 supplies locations on centrelines. Side, shape, height, finishes and
colours are for legibility at classroom scale. There is no live light phase.
"""
from masonry import *

JET='29312f'
GALV='8d9288'


def traffic(b):
    b.post(0,0,-.55,.077,4.11,JET,10,.059)
    with b.at(0,0,-pi/2):
        b.box(0,.011,2.021,.611,.113,1.447,'dadbcd')
        b.box(0,-.024,2.078,.52,.147,1.334,'222524')
        b.box(0,.116,2.237,.337,.21,1.017,JET)
        for i,c in enumerate(['326c5a','b68a35','a6422d']):
            z=2.396+i*.352
            p=[(.122*cos(t*pi/6),-.124,z+.122*sin(t*pi/6)) for t in range(12)]
            b.face(p,c)
            for a,d in zip(p[:6],p[1:7]):
                b.face([a,(a[0],-.337,a[2]),(d[0],-.337,d[2]),d],'191e1c')
        b.box(0,-.061,1.017,.168,.061,.334,'e0b33c')
        b.front(0,-.102,1.086,.112,.228,'31312e')


def guardrail(b):
    for x in [-.994,.994]:b.box(x,0,-.321,.062,.081,1.43,GALV)
    for i in range(10):b.box((i-4.5)*.187,0,.214,.035,.034,.802,'646d68')
    for z in [.169,1.014]:b.box(0,0,z,1.99,.077,.066,'757f78')


def bus_marker(b):
    b.post(0,0,-.39,.061,3.89,'474c47')
    b.box(0,0,1.014,.336,.111,.934,'433e3a')
    for s in [-1,1]:
        with b.at(0,0,s*pi/2):
            b.front(0,-.068,2.685,.632,.752,'e4bf57')
            b.front(0,-.077,2.842,.626,.469,'fff5da')
            b.front(0,-.086,2.987,.416,.233,JET)
            b.front(0,-.092,3.069,.319,.119,SILL)
    b.box(0,0,2.685,.093,.633,.754,'ba934a')
    b.front(0,-.071,1.037,.28,.803,WHITE)
