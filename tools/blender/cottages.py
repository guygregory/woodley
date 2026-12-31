"""The bend and the pair near Fosters Lane. See M28/29 and K12–K17.

Use a common street wall and continuous ridge. Rear additions, restored
fronts, and porch details have independent stages. Gardens are omitted
behind the houses, including the unlocated wells in the sale notices.
"""
from detail import *

PAINT='efe6c6'
FRAME='f8f4e5'
RUSSET_ROOF='905636'
GUTTER='3a3333'
SLATE_ROOF='57535a'


def pot(b,x,y,z,tall=1.42):
    b.box(x,y,z,.619,.512,tall,'97533b',BRICK)
    for i,(w,d,h) in enumerate([(.68,.57,.061),(.728,.612,.12),(.654,.55,.046)]):
        b.box(x,y,z+tall-.18+.081*i,w,d,h,'793922')
    b.post(x,y,z+tall,.142,.511,'ac6042',12,.113)
    b.post(x,y,z+tall+.48,.132,.066,'82432d',12)
    b.post(x,y,z+tall+.546,.091,.01,'281e17',12)


def cottage(b):
    # The opening visible high in the southern slope belongs to the
    # right half of the pair as seen from the lane.
    w,d=13.23,5.98
    b.box(.16,-.61,-.74,w,d,3.183,PAINT)
    b.box(.16,-.61,-.826,w+.043,d+.04,.94,'493d34')
    b.hip(.16,-.61,2.524,w,d,2.904,RUSSET_ROOF,.941,over=.17)
    pot(b,3.746,-.58,4.86,1.43)
    for side in [-1,1]:
        with b.at(.16,-.61,0 if side==1 else pi):
            rain(b,0,-3.172,2.52,w+.34,[.29,w/2-.061],GUTTER)
            if side==1:
                for x,width in [(-4.616,1.194),(-1.42,1.69),(1.693,1.36),(4.389,1.36)]:
                    sash(b,x,-2.991,.967,width,1.046,FRAME,4,3,'6b8083',FRAME)
            else:
                for x in [-4.67,4.76]:
                    sash(b,x,-2.991,.957,1.26,1.08,FRAME,4,3,'647479',FRAME)
        with b.at(.16+w/2*side,-.61,side*pi/2):
            rain(b,0,-.176,2.516,d+.31,[2.85],GUTTER)
            sash(b,-.39,0,.971,.758,1.041,FRAME,2,3,'7e8e8d',FRAME)
    with b.at(2.577,-2.68):
        b.box(0,.532,3.486,1.162,1.152,1.083,'eaddc4')
        b.hip(0,.578,4.585,1.266,1.506,.584,'965544',0,PAINT,GUTTER,over=.114)
        b.face([(-.63,-.181,4.576),(.63,-.181,4.576),(0,-.181,5.114)],PAINT)
        for s in [-1,1]:
            b.beam((s*.711,-.306,4.553),(0,-.306,5.172),.087,'724028')
        sash(b,0,-.052,3.686,.62,.773,FRAME,2,2,'465c64',FRAME)
    # Sloping head of a short service wing connecting both rear plots.
    b.box(-.54,3.04,-.32,2.98,2.19,2.628,PAINT)
    b.hip(-.54,2.857,2.341,3.05,3.31,1.283,RUSSET_ROOF,0,PAINT)


def outbuilding(b):
    b.box(-.617,6.182,-.521,4.936,4.413,2.756,'945739',BRICK)
    b.hip(-.617,6.182,2.287,4.936,4.413,1.17,'744431',0)
    with b.at(1.851,6.182,pi/2):
        b.front(0,0,.05,1.33,1.93,'594939',TIMBER)


def return_wing(b):
    b.box(1.03,5.125,-.49,3.47,6.39,2.89,PAINT)
    b.hip(1.03,4.953,2.39,3.47,6.83,1.84,RUSSET_ROOF,0,PAINT)
    with b.at(2.765,5.125,pi/2):
        panel_door(b,-.96,0,.061,.95,2.125,'423c35')
        rain(b,0,-.176,2.392,6.5,[3.11],GUTTER)


def later(b):
    # K14 existing and K15 proposed exterior, constrained by roof returns
    # in D61. Do not add the larger extension shown as proposed in 260643.
    b.box(-5.268,4.133,-.655,6.35,10.41,3.066,PAINT)
    b.hip(-5.268,4.122,2.501,6.35,10.43,2.883,'8f5236',1,PAINT)
    b.box(-8.91,4.776,-.615,3.123,5.87,3.141,PAINT)
    b.hip(-8.91,4.776,2.556,3.123,5.87,1.856,'915638',1)
    with b.at(-8.92,1.839):
        b.front(0,0,.013,2.706,2.197,'ece3cb',TIMBER)
        for i in range(1,10):b.box(0,-.041,.083+i*.203,2.64,.024,.022,'c6bcab')
    with b.at(-8.45,.46,-pi/2):
        panel_door(b,0,0,.036,.92,2.05,IRON)
    b.box(5.184,6.603,-.625,5.36,5.69,3.011,PAINT)
    b.hip(5.184,6.488,2.487,5.36,5.92,2.702,RUSSET_ROOF,0,PAINT)
    sash(b,6.156,3.751,.89,1.522,1.092,FRAME,4,3,'586666',FRAME)
    with b.at(5.184,9.451,pi):
        sash(b,0,0,3.01,1.11,1.13,FRAME,3,2)
        b.door(-.4,0,.13,1.38,2.041,FRAME)
    for x,y,w in [(6.729,3.582,2.55),(-7.48,-1.212,2.31)]:
        rain(b,x,y,2.487,w,[-1.01],GUTTER)
    with b.at(6.793,-3.56):
        b.post(0,0,-.4,.092,2.96,'392e24',7)
        b.box(-.458,-.074,1.841,.479,.061,.26,'32343a')
    with b.at(-5.27,9.352,pi):
        rain(b,0,-.18,2.489,6.53,[-2.975],GUTTER)
        sash(b,1.419,0,.929,1.58,1.07,FRAME,4,3,'5e767e',FRAME)
        b.door(-1.182,0,.112,1.35,2.046,FRAME)
    with b.at(-8.928,7.724,pi):
        sash(b,0,0,1.243,1.159,.753,FRAME,3,2)
    with b.at(7.881,6.6,pi/2):
        sash(b,.54,0,.983,1.169,1.019,FRAME,3,2)
        rain(b,0,-.173,2.499,5.97,[2.784],GUTTER)
    # Low wall, panel caps and break to the drive.
    with b.at(.262,-10.13,.37):
        for x in [-7.08,-3.07,1.24,5.34]:
            b.box(x,0,-.956,.386,.391,2.09,PAINT)
            b.hip(x,0,1.134,.395,.395,.144,PAINT,over=.045)
        b.box(-.89,0,-.886,12.44,.269,1.64,'ede0c0')
        b.box(-.89,0,.734,12.44,.331,.082,'f0e6cf')


def shutters(b,x,y,shut=False):
    sash(b,x,y,.981,1.374,1.146,FRAME,5,4,'546675',FRAME)
    if not shut:return
    for s in [-1,1]:
        u=x+s*.941
        b.box(u,y-.057,.876,.419,.11,1.34,'242324',TIMBER)
        for j in [1.06,1.96]:
            b.box(u+.047*s,y-.128,j,.485,.061,.087,'312829')


def fosters(b):
    # M28 has unequal depths. K17 gives the width of the north-western
    # cottage. The two rooms at front share a long low ridge.
    w=19.09
    b.box(-1.48,.496,-.667,w,5.496,3.139,PAINT)
    b.box(-1.48,.496,-.76,w+.04,5.53,.882,'393434')
    b.hip(-1.48,.496,2.532,w,5.496,1.584,SLATE_ROOF,.986,trim=GUTTER,tex=SLATE,over=.17)
    b.box(-6.26,4.523,-.619,9.55,3.126,3.028,'914331',BRICK)
    b.hip(-6.25,4.358,2.472,9.56,3.41,.911,'664d41',1,tex=SLATE)
    rain(b,-1.48,-2.407,2.516,19.41,[-9.37,-.23,4.87,9.271],GUTTER)
    for u in [-4.602,1.299]:
        pot(b,u,.471,3.671,1.792)
        b.box(u,.4,3.944,.896,.882,.203,'746e6a')
    for x in [-9.06,-5.167,-2.88,.68,3.238,6.46]:
        shutters(b,x,-2.256)
    panel_door(b,-6.953,-2.26,.032,.972,2.015,'624739')
    with b.at(8.066,.496,pi/2):
        panel_door(b,-.227,0,.078,.95,2.11,'736454')
    for x,y in [(-8.88,6.096),(-4.45,6.096),(.67,3.26),(5.52,3.26)]:
        with b.at(x,y,pi):sash(b,0,0,.97,1.35,.994,FRAME,4,2)
    with b.at(-6.26,6.266,pi):rain(b,0,0,2.463,9.91,[4.597],GUTTER)


def restored(b):
    for x in [-5.167,-2.88,.68,3.238,6.46]:
        for s in [-1,1]:
            u=x+s*.948
            b.box(u,-2.313,.876,.415,.11,1.34,'222426',TIMBER)
            for j in [1.06,1.96]:b.box(u+.04*s,-2.379,j,.472,.062,.087,'302929')
    for x in [-4.602,1.299]:
        b.post(x+.21,.11,4.068,.022,3.488,'666563',6)
        b.box(x+.21,.11,7.402,.021,1.399,.031,'515452')
        for i in range(7):b.box(x+.21,.112+i*.191-.628,7.402,.704,.018,.024,'555858')
    # Hip over the integrated garage, white slatted door and open porch.
    b.box(10.192,1.18,-.514,4.934,8.967,3.008,PAINT,BRICK)
    b.box(10.192,1.18,-.651,4.981,9.015,.791,'332e2c')
    b.hip(9.917,1.135,2.523,5.661,9.034,1.632,SLATE_ROOF,1,tex=SLATE)
    b.front(10.68,-3.318,.12,3.486,2.147,'302928')
    b.front(10.68,-3.366,.17,3.283,1.989,'eee8d9',TIMBER)
    b.box(7.29,-3.139,-.331,.392,.469,2.803,PAINT,BRICK)
    panel_door(b,8.282,-3.34,.063,.926,2.101,FRAME)
    porch_light(b,7.76,-3.37,2.089)
    rain(b,9.911,-3.601,2.544,5.89,[2.592],GUTTER)
    with b.at(12.661,1.19,pi/2):
        sash(b,1.164,0,1.112,1.292,.948,FRAME,3,2)
        panel_door(b,3.29,0,.111,.92,2.084,FRAME)
        rain(b,0,-.242,2.511,9.419,[-4.39,4.256],GUTTER)
    with b.at(6.453,5.618,pi):
        b.box(1.117,.802,-.66,7.491,3.188,2.846,'795748',BRICK)
        rain(b,1.117,-.96,2.238,7.66,[-3.401],GUTTER)
        b.hip(1.117,.802,2.254,7.491,3.188,.614,'6a5c54',1,tex=SLATE)
        for xx in [-1.129,1.73]:sash(b,xx,-.808,.85,1.36,1.133,FRAME,4,3)
    # Front garden boundary and brick gateposts.
    for x in [-14,-9.4,-4.8,1.1,6.519,13.41]:
        b.box(x,-8.31,-.56,.468,.433,1.89,'8b4836',BRICK)
        b.box(x,-8.31,1.281,.549,.521,.087,'744233')
    for u,v in [(-14,-9.4),(-4.8,1.1),(1.1,6.519)]:
        b.box((u+v)/2,-8.31,-.42,v-u,.18,.958,'604937',TIMBER)


def porch(b):
    # K17. The photo and elevation returns support a lower side addition.
    b.box(-13.127,1.747,-.67,4.341,7.974,3.104,'a84f3c',BRICK)
    b.hip(-13.14,1.62,2.551,4.381,7.786,1.412,SLATE_ROOF,tex=SLATE)
    for x in [-14.349,-12.157]:sash(b,x,-2.241,.966,1.409,1.076,FRAME,3,2)
    b.box(-6.953,-2.821,-.271,2.147,1.237,2.471,'a84d39',BRICK)
    b.hip(-6.953,-2.325,2.27,2.222,2.394,.728,SLATE_ROOF,0,'a34936',tex=SLATE)
    panel_door(b,-6.953,-3.449,.065,1.04,2.133,'e8e7de')
    rain(b,-13.196,-2.487,2.513,4.446,[-1.887],GUTTER)
