"""Bridges, station and transport objects. Local X follows the line of travel."""
from masonry import *

def arch(b,x,span,depth,rise,spring,deck,wall):
    a=span/2
    cl='733d32' if wall!=STONE else '797365'
    def pt(j):return (x-a*cos(j*pi/22),spring+rise*sin(j*pi/22))
    for i in range(22):
        x1,h1=pt(i)
        x2,h2=pt(i+1)
        # A continuous soffit and exposed arch rings.
        b.face([(x1,-depth/2,h1),(x1,depth/2,h1),(x2,depth/2,h2),(x2,-depth/2,h2)],cl,BRICK)
        for s in [-1,1]:
            y=s*depth/2
            b.face([(x1,y,h1),(x2,y,h2),(x2,y,deck),(x1,y,deck)][::-s],wall,BRICK)
            ring=shade(wall,1.09 if i%2 else .91)
            b.beam((x1,y,h1),(x2,y,h2),.22,ring,.39)

def rail_arch(b):
    # The deck is placed independently of the low terrain under the arches.
    for x,w in [(-16,7.7),(0,21.2),(16,7.7)]:
        arch(b,x,w,8.51,5.28 if x==0 else 3.33,2.53,8.38,'9f5640')
    for x in [-21.3,-11.39,11.39,21.3]:
        w=2.99 if abs(x)>20 else 1.62
        b.box(x,0,-1.24,w,8.58,9.64,'98503b',BRICK)
        b.box(x,0,.74,w+.54,8.91,1.67,'774437',BRICK)
        b.box(x,0,2.36,w+.44,8.91,.17,STONE)
    b.box(0,0,8.33,45.51,8.59,.48,'895140',BRICK,top='897462')
    for k in [-1,1]:
        b.box(0,k*4.34,8.51,45.51,.54,1.37,'944d3a',BRICK)
        b.box(0,k*4.34,9.82,45.81,.69,.23,STONE)
        b.box(0,k*4.33,8.37,45.77,.62,.25,'723928')
    # Rails themselves follow the two independent OSM centrelines.

def old_bridge(b):
    # Provisional silhouette based on the steep rise in the archive view.
    for x in [-10.77,0,10.77]:
        arch(b,x,9.42,5.04,2.16 if x==0 else 1.61,-.64,1.83,STONE)
    for x in [-17.4,-5.4,5.4,17.4]:
        b.box(x,0,-1.79,4.4 if abs(x)>10 else 1.45,5.27,3.65,STONE,BRICK)
        b.post(x,0,-.18,1.17,1.32,STONE)
    def z(x):return 3.29-1.41*(x/21)**2
    for i in range(-10,10):
        u,v=i*2.06,(i+1)*2.06
        b.face([(u,-2.47,z(u)),(v,-2.47,z(v)),(v,2.47,z(v)),(u,2.47,z(u))],'b09c7e')
        for s in [-1,1]:
            y=s*2.44
            b.face([(u,y,1.79),(v,y,1.79),(v,y,z(v)+.95),(u,y,z(u)+.95)][::-s],STONE,BRICK)
            b.beam((u,y,z(u)+.99),(v,y,z(v)+.99),.42,SILL,.17)
def bridge(b,width=14.68,modern=True):
    a=width*.5
    b.box(0,0,1.44,44.43,width,.62,'8d897e',top=ASPHALT,base=True)
    for s in [-1,1]:
        b.box(18.56*s,0,-1.24,7.61,width,2.94,'8e6a5a',BRICK)
        b.box(0,(a-.94)*s,2.01,44.37,1.9,.19,'b7b29e')
        b.box(0,(a-.09)*s,1.61,44.48,.31,.54,'aba18a')
        b.box(0,(a-.14)*s,3.22,44.46,.11,.112,IRON)
        b.box(0,(a-.14)*s,2.32,44.46,.11,.084,IRON)
        for j in range(-56,57):b.box(j*.39,(a-.14)*s,2.1,.051,.061,1.17,IRON)
        b.box(18.35*s,(a-.11),2.08,6.38,.47,1.13,'7f5140',BRICK)
        b.box(18.35*s,-(a-.11),2.08,6.38,.47,1.13,'7f5140',BRICK)
        b.box(18.35*s,(a-.11),3.19,6.5,.55,.16,STONE)
        b.box(18.35*s,-(a-.11),3.19,6.5,.55,.16,STONE)
        if modern:
            for x in range(-20,21,7):
                b.post(x,(a-1.77)*s,2.1,.114,1,'383c39')
                b.post(x,(a-1.77)*s,2.64,.119,.14,CREAM)
                b.post(x,(a-1.77)*s,2.91,.119,.11,'b33824')
        # One narrow white line on each verge.
        if modern:b.flat(0,(a-2.04)*s,2.071,44,.10,WHITE)
    if modern:
        for x in range(-21,22,6):b.flat(x,0,2.073,2.57,.105,CREAM)
    for j in range(-3,4):b.box(0,j*width/8,.94,35.54,.35,.55,'5b5751',base=True)

def station(b):
    for s in [-1,1]:
        b.box(0,s*6.31,-1.91,154,4.38,2.92,'735240',BRICK,top='989388')
        b.flat(0,s*4.39,1.028,153.8,.42,'dcdabf')
        b.flat(0,s*4.81,1.027,153.8,.11,'e6c558')
        for j in range(-5,6):
            b.post(j*14,s*8,1,.078,4,'888a7e')
            b.box(j*14,s*7.44,5.02,.34,1.52,.21,'c5c2ac')
        with b.at(30,s*6.53,pi if s<0 else 0):
            b.box(0,0,1.09,16,2.88,2.68,'8a5940',BRICK)
            b.hip(0,0,3.77,16,2.88,.72,'484747',0,IRON)
            for j in range(-2,3):b.window(j*2.93,-1.46,1.63,2.44,1.39,TEAL,2,1)
    b.box(55,0,6.64,2.55,21.37,.54,'a9a594',base=True)
    for x in [-1.15,1.15]:b.box(55+x,0,7.18,.16,21.34,1.64,'445551')
    for s in [-1,1]:
        b.box(55,8.75*s,0,2.53,2.34,6.68,IRON)
        for j in range(26):b.box(56.37+j*.4,9.48*s,6.58-j*.225,.43,2.13,.57,STONE)
        b.beam((56.37,10.44*s,8.47),(66.7,10.44*s,2.55),.16,TEAL)
def signal(b):
    b.post(0,0,-.43,.14,6.39,'555a51')
    b.box(0,-.29,4.13,.55,.31,1.47,'373f39')
    for j in range(3):
        b.front(0,-.48,4.33+j*.4,.22,.23,['44544c','5e573c','be3727'][j])
def pier(b):
    b.box(0,0,0,1.87,9.61,7.73,'b5af9e')
    b.box(0,0,7.73,2.18,10.85,.63,'968f80')
    b.box(0,0,8.36,2.66,11.29,1.64,'958f83')
    for s in [-1,1]:
        b.front(s*.15,-4.816,4.64,.36,.62,CREAM)
        for j in range(3):b.front(s*.15,-4.828,4.73+j*.16,.24,.067,'456d83')

def vehicle(b,body='f9f7ea',vintage=False):
    # Body colour is tinted per instance by the viewer.
    b.box(0,0,.29,4.26,1.75,.61,body,top=shade(body,.87),base=True)
    a,c=-1.68,1.08
    lo=[(a,-.84,.89),(c,-.84,.89),(c,.84,.89),(a,.84,.89)]
    hi=[(a+.33,-.68,1.58),(c-.53,-.68,1.58),(c-.53,.68,1.58),(a+.33,.68,1.58)]
    for i in range(4):
        j=(i+1)%4
        b.face([lo[i],lo[j],hi[j],hi[i]],'596a73',GLASS)
        if b.lod:b.beam(lo[i],hi[i],.078,body)
    b.face(hi,body)
    for s in [-1,1]:
        b.box(s*2.12,0,.32,.13,1.81,.17,'96918a')
        for d in [-1,1]:
            with b.at(s*1.38,d*.84):
                b.box(0,0,0,.58,.24,.59,'383738')
                if b.lod:b.box(0,0,.1,.37,.27,.36,'979288')
            b.box(s*2.137,d*.62,.55,.07,.38,.245,WHITE if s>0 else 'cc4837')
        if b.lod:b.beam((-.26,s*.85,.91),(-.26,s*.68,1.59),.066,'544943')
    if vintage:
        b.box(1.67,0,.85,.83,1.32,.28,body)
        b.box(2.11,0,.48,.08,.85,.68,'4e4540')
        b.box(-.35,0,1.51,2.26,1.53,.23,'3d3938')
def wagon(b):
    b.box(0,0,.81,17.92,2.76,2.68,'2e6560')
    b.box(0,0,3.42,17.97,2.87,.45,'706f6b')
    for j in range(-4,5):
        for s in [-1,1]:
            with b.at(j*1.87,s*1.38,pi if s>0 else 0):
                b.front(0,-.03,1.84,1.58,1.12,'9aa7a6',GLASS)
                b.front(0,-.046,1.64,1.88,.11,'d5bb7e')
    for s in [-1,1]:
        b.box(s*5.96,0,.23,3.52,2.28,.63,IRON)
def engine(b):
    b.box(0,0,.65,10.84,2.69,.42,IRON)
    b.box(-3.9,0,1.05,3.32,2.71,2.76,'275447')
    b.box(-3.88,0,3.74,3.64,2.87,.29,DARK)
    b.box(1.08,0,1.03,6.78,2.29,1.45,'30493e')
    b.post(3.81,0,2.26,.46,1.41,IRON)
    b.post(3.81,0,3.59,.61,.36,DARK)
    for i in range(-2,3):b.box(i*1.93,0,.12,1.31,2.59,.72,DARK)
    for s in [-1,1]:b.box(-3.81,1.37*s,2.34,1.91,.11,1,GLAZE)
