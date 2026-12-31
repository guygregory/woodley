"""Before the shopping precinct. M19 and M20 for the measured wall lines.
The C33, C34 and D57 photographs constrain only their visible sides.
"""
from masonry import *
from detail import rain,sash,wall_cap,panel_door,porch_light
from inn import lettering
from headley import fascia

RENDER='e8dfca'
BRONZE='453f36'
PUB='f0eadd'
CHALK='dfd9cd'
GREY='7c7871'

def lodge(b):
    # C34. Many-sided East Lodge and gate. Roof pitch, hidden plan and
    # the run of the garden wall are estimates, bounded by M26 and M27.
    def ring(r,z):return [(sin((i+.5)*pi/4)*r,-cos((i+.5)*pi/4)*r,z)for i in range(8)]
    lower=ring(5.011,2.83)
    eaves=ring(5.202,3.031)
    hip=ring(3.694,3.592)
    upper=ring(3.61,4.034)
    apex=ring(.517,6.069)
    b.shell([(x,y)for x,y,z in lower],-.866,3.899,'b39172',BRICK)
    for i in range(8):
        j=(i+1)%8
        for a,d,col,tex in [(lower,eaves,WOOD,TIMBER),(eaves,hip,'87877c',SLATE),
                            (hip,upper,'674b40',TIMBER),(upper,apex,'938e7e',SLATE)]:
            b.face([a[i],a[j],d[j],d[i]],col,tex)
        b.beam(eaves[i],hip[i],.103,'a49c84')
        b.beam(upper[i],apex[i],.113,'b1a589')
        with b.at(0,0,i*pi/4):
            if i: sash(b,0,-4.65,.874,1.363,1.602,CREAM,3,3,'3f4948')
            else:panel_door(b,0,-4.685,0,1.3,2.373,'424c42')
            rain(b,0,-4.88,3.071,3.78,(),BRONZE)
    b.post(0,0,6.052,.394,.311,GREY,8,.233)
    b.post(0,0,6.363,.109,.481,IRON,8,.017)
    b.stack(-1.63,1.31,4.94,.575,.683,1.934,'996249')
    with b.at(.24,-8.167):
        for s in [-1,1]:
            wall_cap(b,s*6.787,0,-.612,8.45,.429,1.893,'965c47')
            wall_cap(b,s*2.643,0,-.635,.679,.679,2.714,'995c48')
            b.hip(s*2.643,0,2.117,.822,.822,.253,'73634d',over=.034)
            b.post(s*2.643,0,2.334,.089,.111,IRON)
            for i in range(10):
                x=s*(i+.5)*.238
                h=.2+.113*i
                b.post(x,0,.095,.024,1.102+h*.38,IRON,6)
                b.post(x,0,1.131+h*.38,.056,.197,IRON,6,0)
            b.beam((s*.064,0,1.092),(s*2.33,0,1.408),.059,IRON)
        b.box(0,0,.313,4.67,.097,.098,IRON)

def chequers(b):
    """Older inn. Whitewashed walls, shutters, offset return and sign."""
    b.box(0,0,-.794,14.27,8.73,5.724,PUB)
    b.box(0,0,-.171,14.33,8.819,.549,'513d32')
    b.hip(0,0,4.897,14.211,8.722,3.238,'725042',0,PUB)
    b.box(0,0,8.121,14.645,.139,.105,'765443')
    for x in [-5.636,5.796]:
        b.stack(x,.446,6.122,.987,.926,2.853,'a06346')
        b.box(x,.446,6.025,1.159,1.184,.174,'665449')
    for s in [-1,1]:
        with b.at(s*7.133,0,pi*s/2):
            sash(b,-2.479,.0,1.127,.904,1.156,'64544d',2,3)
            sash(b,1.953,.0,3.423,1.062,1.104,'655647',2,2)
    rain(b,0,-4.53,4.891,14.57,[-6.91,6.884],BRONZE)
    rain(b,0,4.66,4.891,14.53,[-6.765,6.613],BRONZE)
    for x in [-4.767,4.468]:
        sash(b,x,-4.395,.871,2.092,1.522,'dbd4bf',4,3,'434949')
        for sign in [-1,1]:
            dx=x+sign*1.394
            b.box(dx,-4.456,.87,.58,.148,1.485,'414736',TIMBER)
            for j in [.249,1.231]:b.box(dx,-4.55,.876+j,.528,.066,.054,'565c4c')
        sash(b,x*.816,-4.386,3.224,1.44,1.076,'ded7c4',3,2,'3b4443')
    panel_door(b,0,-4.406,.091,1.187,2.326,'403b33',CREAM)
    b.box(0,-4.743,2.395,1.76,.918,.11,BRONZE,base=True)
    b.hip(0,-4.775,2.455,1.707,.827,.245,'554336',0,'b19974',over=.055)
    porch_light(b,1.049,-4.407,2.126)
    b.box(0,-4.444,3.056,2.735,.19,1.161,CHALK)
    lettering(b,'CHEQUERS',0,-4.567,3.804,2.23,.299,BRONZE)
    lettering(b,'INN',0,-4.575,3.361,.775,.243,BRONZE)
    b.box(0,-4.81,-.21,2.06,1.055,.366,'898071')
    # Irregular rear projection. The south yard store is detached on M19.
    b.box(5.259,6.217,-.735,3.7,4.723,3.608,RENDER)
    b.hip(5.259,6.217,2.821,3.719,4.719,1.723,'65473e',0,RENDER)
    with b.at(5.224,8.591,pi):sash(b,0,0,.967,1.815,1.346,CREAM,3,2)
    with b.at(12.341,10.291):
        b.box(0,0,-.641,9.257,4.34,3.173,'a67551',BRICK)
        b.hip(0,0,2.49,9.27,4.39,1.514,'73584a',0,'865942')
        for x in [-2.682,0,2.682]:b.box(x,-2.197,-.09,2.381,.13,2.431,'6f5340',TIMBER)
    for x in [-5.26,4.76]:
        b.box(x,-5.212,-.161,2.101,.623,.696,'705644',TIMBER)
        for i in range(7):b.post(x+(i-3)*.255,-5.229,.498,.149,.202,'556637',6,.206)
    # D57 has a dark roadside standard and a pale hanging board. Its
    # painted detail is unresolved. Use a plain chequer pattern.
    with b.at(3.456,-10.131,pi/2):
        b.post(0,0,-.469,.127,5.362,BRONZE,8)
        b.post(0,0,.0,.242,1.057,'484942',8,.162)
        b.box(.706,0,4.483,1.742,.147,.145,BRONZE)
        b.beam((.014,0,3.886),(.514,0,4.45),.079,BRONZE)
        b.box(.866,0,2.822,1.17,.124,1.484,'48382e')
        for side in [-1,1]:
            for i in range(4):
                for j in range(5):
                    b.box(.866+(i-1.5)*.249,side*.069,2.948+j*.253,.246,.024,.249,
                          'f1e4c2' if (i+j)%2==0 else '963f31')

def bosco(b):
    """Gabled entrance with three high lights, C33. The taller room at
    the west and the presbytery are distinguishable on M19."""
    b.box(0,2.185,-.667,9.091,23.215,5.155,CHALK)
    b.hip(0,2.182,4.451,9.142,23.241,2.927,'725548',0,CHALK)
    b.box(0,-11.533,-.676,7.122,4.23,4.911,CHALK)
    # The projecting entrance has its gable towards the road.
    b.box(0,-13.621,-.635,7.319,.193,5.178,CHALK)
    b.face([(-3.668,-13.725,4.538),(3.668,-13.725,4.538),(0,-13.725,6.891)],CHALK)
    for s in [-1,1]:
        b.beam((0,-13.77,6.918),(s*3.791,-13.77,4.494),.133,BRONZE)
        b.face([(s*3.754,-13.79,4.532),(s*3.754,-9.126,4.532),(0,-9.126,6.893),(0,-13.79,6.893)][::s],
               '725548',TILE)
    panel_door(b,0,-13.732,-.07,1.598,2.601,'443936',CHALK)
    for s in [-1,1]:
        sash(b,s*2.598,-13.737,1.123,.612,1.223,'675441',2,4,'47565b',None)
        sash(b,s*1.302,-13.736,3.568,.552,1.349,'675441',1,3,'5a6265',None)
    sash(b,0,-13.736,3.569,1.712,1.35,'5a4538',6,4,'455052',None)
    b.face([(-2.22,-14.81,2.803),(2.22,-14.81,2.803),(2.22,-13.72,3.342),(-2.22,-13.72,3.342)],'88513c',TILE)
    for j in range(11):b.beam(((j-5)*.389,-13.763,2.562),((j-5)*.389,-14.759,2.766),.089,'635143')
    b.box(0,-14.174,-.273,2.27,1.133,.335,STONE)
    for s in [-1,1]:
        with b.at(s*4.546,1.887,pi*s/2):
            rain(b,0,-.11,4.517,23.675,[-10.781,10.743])
            for i in range(6):sash(b,(i-2.5)*3.68,-.015,1.498,1.31,2.187,'675441',2,5)
    b.box(-6.218,5.681,-.749,3.387,16.235,4.232,CHALK)
    b.hip(-6.222,5.679,3.383,3.431,16.312,1.683,'75534b',tex=TILE)

def presbytery(b):
    b.box(0,0,-.67,13.883,8.181,5.876,RENDER)
    b.hip(0,0,5.191,13.866,8.18,2.765,'7e5543')
    b.stack(4.268,.371,6.011,.829,.731,2.109,'b26c47')
    for s in [-1,1]:
        with b.at(0,s*4.105,0 if s<0 else pi):
            for i in range(4):
                for j in range(2):
                    if i==1 and j==0:panel_door(b,-1.614,0,0,1.119,2.244,'4d574b')
                    else:sash(b,(i-1.5)*3.217,0,.811+j*2.737,1.511,1.141,CREAM,3,2)
            rain(b,0,-.187,5.201,14.145,[-6.457,6.457])

def schoolroom(b):
    """The compound church hall and convent school shape. Not the
    freestanding Coronation Hall north of Headley Road."""
    b.box(0,0,-.762,14.767,27.526,4.529,'b08058',BRICK)
    b.hip(0,0,3.703,14.831,27.542,2.791,'725e50',0,'d4c4a2')
    b.box(4.683,2.54,-.74,9.319,19.234,4.871,'bc8e67',BRICK)
    b.hip(4.692,2.539,4.034,9.311,19.222,2.577,'705645',0,'d3b887')
    for s in [-1,1]:
        with b.at(0,s*13.78,0 if s<0 else pi):
            for i in [-1,1]:sash(b,i*4.712,0,1.183,3.792,1.974,CREAM,5,2)
            panel_door(b,0,0,0,2.193,2.55,'51473d')
            sash(b,0,0,3.716,3.062,1.567,CREAM,4,2)
    for i in range(7):
        with b.at(-7.403,(i-3)*3.717,-pi/2):sash(b,0,0,1.187,2.728,1.973,CREAM,4,3)
    for i in range(5):
        with b.at(9.362,(i-2)*3.519+2.54,pi/2):sash(b,0,0,1.163,2.62,2.079,CREAM,4,3)
