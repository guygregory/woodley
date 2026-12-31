"""Oakwood Centre. Local −Y is the courtyard. See K34–40, C21 and P14.

The long ridge continues north past the auditorium. The two intermediate
valleys, short flat links and the circular suite must be left distinct.
The openings, timber screen, café furniture and colour mix are approximate.
"""
from masonry import *
from detail import rain,porch_light
from inn import lettering

LARCH='877363'
TROUGH='53473e'
PANEL='c2c49c'
ALLOY='727e86'
TRIM='373f43'
FRAME='394346'
DUSK='3b535a'
GLINT='8aabad'
SIGN='49484c'
PAVING='d1b289'

def boards(b,x,y,w,base,h):
    """Deep shadow line below the face of each horizontal board."""
    b.front(x,y-.01,base,w,h,TROUGH)
    steps=max(1,round(h/.157))
    inc=h/steps
    for i in range(steps):
        b.front(x,y-.022,base+i*inc,w,inc*.82,shade(LARCH,b.rand.uniform(.88,1.17)))

def end(b,x,y,side,w,eave,top,glazed):
    # Clipped gable and the little flat cap directly above the ridge light.
    with b.at(x,y,pi if side==1 else 0):
        half=w/2
        b.face([(-half,-.012,eave),(half,-.012,eave),(.57,-.012,top),(-.57,-.012,top)],TROUGH)
        steps=round((top-eave)/.157)
        for i in range(steps):
            z=eave+(top-eave)*i/steps
            width=w-(w-1.13)*(i+.78)/steps
            b.box(0,-.041,z,width,.08,.129,shade(LARCH,b.rand.uniform(.91,1.15)),base=True)
        for s in [-1,1]:
            b.beam((s*half,-.04,eave),(s*.57,-.04,top),.088,TRIM)
        boards(b,0,0,1.15,top,.77)
        if glazed:
            b.window(-.41,-.024,.11,w-1.73,2.25,FRAME,7,1,False,DUSK)
            b.box(0,-.148,2.32,w,.33,.132,TRIM,base=True)
            boards(b,0,-.051,w,2.43,eave-2.39)
        else:
            boards(b,0,-.051,w,-.23,eave+.24)

def pitched(b,x,start,finish,w,ht,backs=True,left=True,right=True,front=True):
    # Roof plan including monitor, standing seams and exposed rainwater outlets.
    d=finish-start
    y=(finish+start)*.5
    eave=ht-(w*.5-.57)*.855
    b.box(x,y,-.71,w-.04,d,eave+.71,'8e805d',TIMBER)
    for s in [-1,1]:
        u=x+w*.5*s
        v=x+.57*s
        b.face([(u,start,eave),(u,finish,eave),(v,finish,ht),(v,start,ht)][::s],ALLOY)
        n=round(d/.53)
        for i in range(n+1):
            p=start+i*d/n
            b.beam((u,p,eave+.015),(v,p,ht+.018),.038,'a5b1b7',.047)
        with b.at(v,y,s*pi/2):
            b.window(0,-.005,ht+.04,d-.12,.678,TRIM,round(d/1.26),1,False,GLINT)
            b.box(0,-.036,ht-.04,d,.099,.088,'59646a')
        if (s==1 and right) or (s==-1 and left):
            with b.at(u,y,s*pi/2):
                rain(b,0,0,eave,d,(-d/2+.25,d/2-.25),TRIM)
    b.box(x,y,ht-.067,1.14,d,.842,TRIM)
    b.box(x,y,ht+.744,1.29,d+.19,.097,'677078')
    if front:end(b,x,start,-1,w,eave,ht,x>0 and x<10)
    if backs:end(b,x,finish,1,w,eave,ht,x>0)

def viewing_room(b):
    # Present Miles Suite. The original plan calls this the function room.
    r=4.65
    b.box(9.95,25.36,-.64,2.07,2.44,3.71,PANEL,top=ALLOY)
    b.box(9.94,25.36,3.06,2.21,2.63,.22,TRIM)
    with b.at(15.37,25.36):
        n=32
        b.post(0,0,-.68,r,4.16,'9c9d86',n,twist=pi/n)
        b.post(0,0,3.45,r+.145,.21,TRIM,n)
        b.post(0,0,3.66,r+.13,.58,'858d8c',n,1.013)
        b.post(0,0,4.21,1.068,.123,TRIM,20)
        b.post(0,0,4.33,.96,.18,GLINT,20,.56)
        for j in range(n):
            with b.at(0,0,j*2*pi/n):
                if j<22 or j>26:
                    b.window(0,-r+.015,.69,.883,2.28,TRIM,1,2,False,'54727a')
                    b.front(0,-r-.014,.43,.908,.21,PANEL)
                b.beam((0,-r-.122,3.678),(0,-.964,4.26),.046,'a5abaa')

def notice(b,x,y,z,w,words,height,col=SIGN):
    b.box(x,y-.115,z-height*.5,w,.118,height,col,base=True)
    for i,line in enumerate(words):
        lettering(b,line,x,y-.197,z+height*(.5-(i+.5)/len(words)),w*(.877 if i==0 else .645),height*.52/len(words),WHITE)

def theatre(b):
    notice(b,-6.46,-10.61,4.253,2.49,['Alan Cornish','Theatre'],1.09)

def terrace(b):
    # A covered forecourt at the main door, an open strip towards the park.
    b.box(.12,-17.55,-.85,21.68,16.49,.909,'bda589',top=PAVING)
    b.box(6.59,-10.71,.023,2.54,.72,2.66,'d8d3aa')
    b.window(6.59,-11.077,.05,2.06,2.33,TRIM,2,1,False,'3a4648')
    b.box(6.59,-11.165,1.003,2.081,.067,.071,'c6cac6')
    for d in [-1,1]:
        b.box(6.59+.18*d,-11.2,.77,.04,.058,.46,'dadbce')
    b.box(6.59,-11.216,2.477,.681,.044,.147,TRIM)
    notice(b,3.83,-10.61,4.266,2.134,['Oakwood','Centre'],1.03)
    b.window(-7.36,-10.62,1.68,3.07,.43,TRIM,2,1,False,DUSK)
    b.box(-6.61,-10.736,3.16,5.81,.053,.53,'635650')
    for j in [-2,2]:
        b.box(-6.61+j,-10.792,3.37,1.071,.055,.06,'d4c7ad')
    for x in (-11.53,-2.13,8.49):
        b.post(x,-10.72,-.217,.066,3.17,TRIM)
    for j in range(5):
        # Curved bicycle stands on the open side of the court.
        with b.at(-9.16,-12.17-.99*j,.18):
            for s in [-1,1]:
                b.post(.53*s,0,-.11,.034,.87,'626b6b',6)
                b.beam((s*.53,0,.75),(s*.453,0,.844),.068,'626b6b')
            b.beam((-.46,0,.844),(.46,0,.844),.068,'626b6b')
    # The notice board stands apart from the theatre in P14.
    with b.at(-8.4,-21.64,.075):
        for s in [-1,1]:b.post(1.54*s,0,-.83,.068,2.565,'264643')
        b.box(0,0,.55,3.31,.133,1.228,'264743')
        b.front(0,-.078,1.324,3.306,.441,'ece7d8')
        lettering(b,'Oakwood Centre',-.37,-.097,1.544,1.74,.205,'213436')
        for i,col in enumerate(('ab7545','bd9c74','829585')):
            b.front(.226+i*.53,-.078,.689,.421,.476,col)
        for i in range(4):b.front(-.83,-.078,.79+i*.098,1.252-i*.067,.038,CREAM)
        for i in range(9):
            u=1.45+b.rand.uniform(-.65,.65)
            v=b.rand.uniform(-.39,.63)
            b.post(u,v,-.16,.432,b.rand.uniform(.65,1.02),b.rand.choice(['587739','6f883c','868e43']),8,.206,i)
            b.post(u,v,b.rand.uniform(.34,.56),.23,b.rand.uniform(.19,.39),'996592',7,.094,i)


def oakwood(b):
    pitched(b,-6.64,-10.5,13.45,10.47,6.935,right=False)
    pitched(b,3.805,-10.5,42.11,10.42,6.96,left=False)
    pitched(b,15.687,-25.341,11.08,8.866,6.036)
    b.box(10.2,.334,-.65,2.68,21.668,3.46,PANEL,top='8c8a7f')
    b.box(10.2,.334,2.79,2.71,21.787,.217,TRIM)
    b.window(10.2,-10.52,.13,2.32,2.46,TRIM,2,1,False,DUSK)
    b.box(-.097,2.997,-.011,13.96,12.182,7.89,PANEL,TIMBER)
    b.box(-.098,2.997,7.847,14.139,12.35,.162,'939789',top='828583')
    b.box(-.098,2.997,8.004,13.841,12.08,.014,'7d827e')
    for p in [-3.48,6.52]:porch_light(b,p,-3.17,6.79)
    for y in [-4.084,7.974,9.762]:
        b.post(-10.046,y,5.01,.147,.996,'b3b3a4')
        b.post(-10.046,y,6.003,.194,.09,TRIM)
    with b.at(-11.883,0,-pi/2):
        for y in [-7.23,-2.87,1.19,5.41]:b.window(y,-.019,1.54,3.61,.788,TRIM,3,1,False)
        b.door(8.2,0,.04,1.55,2.32,TRIM)
    with b.at(-1.42,0,-pi/2):
        rain(b,-27.78,0,2.97,28.67,(-13.91,12.38),TRIM)
        for y in [-36.24,-30.46,-24.68,-18.9]:b.window(y,0,.89,4.54,1.566,TRIM,5,1,False)
        b.door(-15.22,0,.058,1.23,2.25,TRIM)
    with b.at(9.03,0,pi/2):
        for y in [13.18,18.11,21.51,29.44,34.37,39.28]:
            b.window(y,0,.69,4.21 if y!=21.51 else 1.94,1.833,TRIM,4,1,False)
    for s in [-1,1]:
        with b.at(15.687+4.437*s,0,s*pi/2):
            for y in [-22.27,-16.38,-10.51,-4.63,1.22,7.147]:
                if s<0 and y>-8:continue
                b.window(s*y,0,.17,4.866,2.26,TRIM,4,1,False,DUSK)
                b.box(s*y,-.078,.118,4.94,.177,.113,'7b8270')
                for t in (-1,1):b.box(s*y+t*2.423,-.106,.013,.094,.15,2.46,TRIM)
    b.door(18.519,-25.427,.04,1.122,2.24,TRIM)
    viewing_room(b)
    terrace(b)

def chairs(b,x,y,a=0,paint=TRIM):
    with b.at(x,y,a):
        b.box(0,0,.802,.83,.779,.046,paint,base=True)
        b.post(0,0,.103,.069,.702,paint)
        for j in range(4):
            with b.at(0,0,pi*.5*j):
                b.box(0,-.192,.105,.059,.41,.046,paint)
                with b.at(0,-.718):
                    b.box(0,0,.519,.417,.387,.039,paint,base=True)
                    b.box(0,-.19,.64,.417,.043,.262,paint)
                    for s in [-1,1]:
                        b.beam((s*.171,-.163,.084),(s*.171,-.18,.806),.031,paint)
                        b.beam((s*.171,.174,.085),(s*.171,.134,.522),.03,paint)
        b.box(.227,.213,.849,.164,.073,.199,'ece2c9')

def umbrellas(b):
    # Seasonal furniture, illustrated using the photograph of 5 May 2025.
    for j,x in enumerate([-.81,3.329]):
        chairs(b,x,-13.302,.086,paint='5c453a')
        b.post(x,-13.302,.85,.052,1.71,'9f8457')
        b.post(x,-13.302,2.431,1.814,.441,'916345',8,.274,.12)
        b.post(x,-13.302,2.854,.278,.124,'c99b63',8,.038,.12)
        for i in range(8):
            with b.at(x,-13.302,i*pi/4+.12):
                b.beam((1.814,0,2.439),(.26,0,2.874),.036,'5b402a')
        b.box(x,-15.66,.04,2.46,.667,.531,'545444')
        b.box(x,-15.66,.525,2.19,.106,.932,'71685b')
        for i in range(-5,6):
            b.beam((x+i*.185-.175,-15.724,.62),(x+i*.185+.154,-15.724,1.31),.042,'bbae8e')

def rail(b,x,y,a,w,n):
    # Only a glint and steel clips at the clear panel edges. No opaque box.
    with b.at(x,y,a):
        b.beam((-w/2,0,1.077),(w/2,0,1.077),.048,'b0aaa2')
        for i in range(n+1):
            u=w*(i/n-.5)
            b.post(u,0,.11,.028,.961,'909490',7)
            b.post(u,0,.09,.082,.051,'6b7376')
            for z in [.32,.891]:b.box(u,0,z,.109,.059,.041,'bcc3c0')
            if i<n:b.front(u+w*.5/n,0,.194,w/n-.05,.016,'acbfba')

def pergola(b):
    # 251848. Three bays 3350 / 3300 / 3350. Slats shown closed as on
    # the council photograph. Walkway and entrance are to the right.
    with b.at(.624,-14.128):
        frame='26343b'
        b.box(0,0,.063,10.65,7.27,.044,'bb754e')
        for x in [-5,-1.65,1.65,5]:
            for y in [-3.496,3.496]:
                b.box(x,y,.104,.142,.142,2.531,frame)
            b.box(x,0,2.451,.156,7.122,.211,frame,base=True)
        for y in [-3.5,3.5]:
            b.box(0,y,2.45,10.142,.147,.214,frame,base=True)
        for i in range(41):
            y=-3.377+i*.169
            for s in [-1,1]:
                b.beam((-4.929,y+.041*s,2.588),(4.929,y+.041*s,2.588),.091,'ece4d4' if s>0 else 'c7c4bc',.066)
        for x in [-3.324,0,3.316]:
            for y in [-2.05,1.013]:chairs(b,x,y,(y+x)*.029,paint='393a37')
        rail(b,-.369,-3.69,0,9.506,7)
        for x in [-5.171,5.171]:rail(b,x,-.624,pi/2,5.997,5)


def verge(b):
    """K40 gives the existing trees. P14 and J45 show beds, two
    different boards and low timber edging on both sides of the path."""
    from planting import leafmass
    rng=Random(8363)
    west=[(-12.51,-21.46),(-6.07,-21.43),(-3.8,-22.16),(-2.8,-27.19),(-11.71,-27.16)]
    east=[(1.94,-21.69),(10.7,-20.62),(10.7,-28.02),(4.337,-28.59),(2.113,-27.5)]
    for i,points in enumerate([west,east]):
        b.shell(points,-.949,1.093,'76654d',top='564727')
        for j,(x,y) in enumerate(points):
            u,v=points[(j+1)%len(points)]
            b.beam((x,y,.161),(u,v,.161),.118,'b59c6c',.19,TIMBER)
        for j in range(72):
            a=rng.uniform(-.47,.47)
            d=rng.uniform(-.404,.427)
            x=(-7.75 if not i else 6.34)+a*8.36
            y=(-24.4 if not i else -24.92)+d*6.7
            if not i and x> -5.5 and y> -23:continue
            if i and y< -27.4 and x<4:continue
            h=rng.uniform(.256,.687)*(1-.64*max(.0,-d))
            if i and 2.54<x<5.338 and y< -24.44:h*=.554
            with b.at(x,y):
                leafmass(b,(0,0,.18+h),(.88,.676,h+.164),
                         rng.choice(['587338','425829','698344','405d32','788c44']),2 if j%4==0 else 1,.24)
                if j%4==1:
                    for r in range(6):
                        b.post(.361*cos(r),.351*sin(r),.15+h*2,.066,rng.uniform(.067,.177),
                               'dcd9b5' if i else 'b784a4',6,.11)
    with b.at(4.174,-25.627,.039):
        for s in (-1,1):b.post(s*1.024,0,-.541,.057,2.378,'1f413a')
        b.box(0,0,.697,2.48,.158,1.251,'294440')
        b.front(0,-.084,1.577,2.451,.357,'ece8dd')
        lettering(b,'Oakwood Centre',-.021,-.102,1.756,1.183,.149,'294440')
        for j in range(6):b.front(0,-.089,.82+j*.112,.951-j*.084,.034,'dddbcb')
        for i in range(4):
            for s in (-1,1):
                b.front(s*(.817+.239*(i%2)),-.091,1.096+(i//2)*.218,.201,.203,['858256','9f7058','748b92','c0ab75'][i])
    for u in [-1.66,.57]:
        b.post(u,-27.116,-.67,.078,1.482,'707779',10,.067)
        for z in [.313,.783]:b.post(u,-27.116,z,.078,.049,'9ea1a0',10)
