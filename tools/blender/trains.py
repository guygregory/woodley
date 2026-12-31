"""Period trains for the Loddon crossing and Winnersh Triangle.

Local X points towards the cab, z = 0 touches the running rail. One
origin per vehicle so a formation can follow a bend. These are exterior
studies, not a diagram of a particular day's entire service. Early stock
uses the proportions of B15. V38 and the BR diagrams identify all three
of the January 1987 vehicles. Never use the Reading Woodley Bridge goods
photograph as evidence for the Reading–Redhill line.
"""
from masonry import *
from inn import lettering

coal='24272a'
tyre='393837'
rim='928e7e'
black='232c31'
oil='34383b'
soot='505459'
lamp='efe8cd'
brass='cc9949'
warn='ecb433'
glass='3d5660'
green='1d4b3d'
warm='923925'
cab='2a3840'
blue='1f5071'
grey='c2c1b0'

def drum(b,x,y,z,r,length,tint,n=12,end=None,cap=True):
    """Cylinder on local X, with independent faces for end details."""
    def point(i,d):
        a=2*pi*i/n
        return x+d,y+cos(a)*r,z+r*sin(a)
    for i in range(n):
        b.face([point(i,-length/2),point(i+1,-length/2),
                point(i+1,length/2),point(i,length/2)],tint)
    if cap:
        for s in (-1,1):b.face([point(i,s*length/2) for i in range(n)][::s],end or tint)

def axle(b,x,r=.421,spoked=False):
    with b.at(x,0,pi/2):
        drum(b,0,0,r,.081,1.844,black,6)
        for s in (-1,1):
            with b.at(s*.74,0,0 if s>0 else pi):
                drum(b,0,0,r,r,.139,tyre,16 if spoked else 10,cap=not spoked)
                if spoked:
                    n=16
                    def p(q,j):
                        t=j*2*pi/n
                        return .076,q*cos(t),r+q*sin(t)
                    for j in range(n):
                        b.face([p(r,j),p(r,j+1),p(r*.85,j+1),p(r*.85,j)],rim)
                        b.beam((.05,0,r),p(r*.87,j),.058,tyre)
                    drum(b,.054,0,r,.153,.211,tyre,8,rim)
                else:drum(b,.074,0,r,r*.64,.037,oil,8)

def ends(b,length,coupling=.186,steam=False):
    for s in (-1,1):
        with b.at(s*length/2,0,pi if s<0 else 0):
            b.box(coupling*.52,0,.817,coupling*1.18,.244,.244,black)
            if steam or coupling>.201:
                b.box(.005,0,.824,.13,2.47 if not steam else 2.33,.287,warm if steam else coal)
                for v in (-.862,.862):
                    drum(b,coupling*.5,v,.982,.092,coupling*.93,black,7)
                    drum(b,coupling*.855,v,.982,.193,.055,oil)
            for v in (-.33,.33):b.beam((0,v,.88),(.173,v,.469),.037,tyre)

def bogie(b,x,pitch=2.514):
    for i in (-1,1):axle(b,x+i*pitch*.5)
    for s in (-1,1):
        b.box(x,s*.946,.417,pitch+.65,.182,.282,coal)
        b.box(x,s*.976,.58,1.138,.23,.274,oil)
        for i in (-1,1):
            q=x+i*pitch*.5
            b.box(q,s*.962,.337,.312,.22,.264,soot)
            b.box(q-i*.337,s*.983,.664,.248,.173,.22,tyre)
            b.box(q-i*.337,s*.983,.762,.282,.219,.048,steel)

steel='656460'

def under(b,l,w=2.82,centres=14.178,pitch=2.514):
    b.box(0,0,.89,l-.14,w-.17,.293,oil,base=True)
    for s in (-1,1):
        bogie(b,s*centres/2,pitch)
        b.box(s*3.548,0,.51,2.253,1.727,.434,black)
        b.box(s*1.687,s*.69,.478,1.103,.715,.411,soot)
        b.box(s*3.548,-s*.947,.548,1.87,.106,.212,tyre)
    drum(b,0,0,.612,.215,1.942,oil)

def coach_roof(b,l,w,eaves,top,tint=soot,ends=0):
    # A flattened elliptical crown, with rolled shoulders and a pulled-in
    # end to give a raked cab face. The longitudinal seams run the full body.
    def row(i,x):
        a=i*pi/12
        return (x,w/2*cos(a),eaves+(top-eaves)*sin(a))
    for i in range(12):
        b.face([row(i,-l/2),row(i+1,-l/2),row(i+1,l/2-ends),row(i,l/2-ends)],tint)
    for s in (-1,1):
        b.face([row(i,s*l/2-(ends if s>0 else 0)) for i in range(13)][::s],tint)
        b.box(-ends/2,s*(w/2-.006),eaves-.04,l-ends,.048,.062,tyre)

def steamer(b,era):
    old=era=='Early';middle=era=='Stirling'
    l=6.52 if old else 9.5 if middle else 11.04
    foot=1.092 if old else 1.351
    cz=2.031 if old else 2.476
    r=.669 if old else .822
    paint='4f6241' if old else '284737' if middle or era=='Southern' else '35383b'
    accent='b79654' if era!='U' else '938066'
    b.box(0,0,foot-.339,l,1.552,.413,black,base=True)
    b.box(0,0,foot,l,2.538,.127,paint,base=True)
    if old:
        for x,rad in ((2.165,.493),(.02,.87),(-2.083,.537)):axle(b,x,rad,True)
        drivers=[.02]
    elif middle:
        for x in (2.19,3.8):axle(b,x,.484,True)
        drivers=[-2.223,.41]
    else:
        axle(b,4.3,.47,True)
        drivers=[-3.366,-.775,1.813]
    if not old:
        for x in drivers:axle(b,x,1.067 if middle else .9145,True)
    for s in (-1,1):
        if len(drivers)>1:
            for x in drivers:
                b.box(x+.184,s*1.02,.95,.241,.201,.21,soot)
                b.box(x,s*1.092,foot+.113,1.331,.35,.388,paint)
                b.box(x,s*1.082,foot+.488,1.203,.438,.082,black)
            b.beam((drivers[0]+.19,s*1.064,1.002),(drivers[-1]+.19,s*1.064,1.002),.111,rim)
            drum(b,l*.313,s*.99,.954,.291,1.136,coal,10,soot)
            b.beam((l*.321,s*1.237,.969),(drivers[-2]+.17,s*1.237,1.03),.133,'928d80')
            b.beam((l*.32,s*1.22,1.18),(.22,s*1.17,.81),.058,'776f60')
    drum(b,.14,0,cz,r,l*.694,paint,20)
    drum(b,l*.352,0,cz,r+.067,l*.211,coal,20)
    drum(b,l*.459,0,cz,r-.044,.056,'343739',20)
    drum(b,l*.459+.055,0,cz,.108,.136,steel)
    b.beam((l*.459+.145,-.22,cz+.09),(l*.459+.145,.28,cz-.037),.044,rim)
    b.beam((l*.459+.145,0,cz+.04),(l*.459+.153,.107,cz-.313),.037,rim)
    for x in (-.176,-.028,.127,.242):
        drum(b,x*l,0,cz,r+.021,.057,accent,20)
    for s in (-1,1):
        b.box(.026,s*(r+.087),cz+.203,l*.791,.047,.049,accent)
        for j in range(6):b.box((j-2.5)*.128*l,s*r,cz+.201,.028,.219,.038,steel)
    chimney=l*.357
    cap=3.793 if old else 4.049
    b.post(chimney,0,cz+r-.084,.38,.199,coal,16,.241)
    b.post(chimney,0,cz+r,.243,cap-cz-r,coal,16,.293)
    b.post(chimney,0,cap-.079,.331,.087,brass if old else coal,16)
    b.post(chimney,0,cap,.266,.018,'151616',16)
    b.post(-.056*l,0,cz+r-.116,.344,.378,paint,16,.292)
    b.post(-.056*l,0,cz+r+.258,.294,.097,paint,16,.137)
    b.post(-.198*l,0,cz+r-.082,.175,.38,brass,12)
    cabx=-l*.402
    for s in (-1,1):
        b.box(cabx,s*1.178,foot+.087,l*.187,.135,.844,paint)
        b.box(cabx,s*1.191,foot+.841,l*.19,.148,.071,accent)
        for i in range(3):
            b.box(-l*.442,s*1.242,.395+i*.312,.56,.313,.062,tyre)
        if not old:
            b.box(cabx,s*1.184,foot+.864,l*.184,.124,1.313,paint)
            with b.at(cabx,s*1.261,pi if s>0 else 0):
                b.window(.22,0,2.56,1.064,.762,coal,2,1,glass=glass)
                b.box(-.58,-.03,2.35,.47,.074,1.094,black)
                b.front(.131,-.056,1.901,.663,.237,oil)
                if era=='U':lettering(b,'31616',.131,-.069,2.026,.514,.103,grey)
    b.box(-l*.319,0,foot+.092,.16,2.458,1.627 if old else 2.281,paint)
    if not old:
        with b.at(cabx,0):coach_roof(b,l*.228,2.768,3.518,3.901,coal)
        b.box(cabx,0,3.468,l*.201,2.48,.09,black,base=True)
        for y in (-.792,.792):drum(b,-l*.309,y,3.085,.287,.143,black,12,glass)
    else:
        b.box(-l*.38,0,1.23,1.16,1.13,.782,'50392d')
        for y in (-.712,.712):b.post(-l*.345,y,1.194,.039,1.555,brass,8)
    for s in (-1,1):
        b.box(l*.47,s*.949,foot+.137,.24,.234,.312,black)
        drum(b,l*.47+.143,s*.949,foot+.311,.133,.116,coal,10,lamp)
    ends(b,l,.312,True)

def tender(b,short=False,era='U'):
    l=3.43 if short else 5.38
    for i in ([-1,1] if short else [-1,0,1]):axle(b,i*l*.33,.523,True)
    paint='4f6241' if short else '284737' if era=='Stirling' else '38393b'
    b.box(0,0,.837,l,2.42,.489,coal,base=True)
    b.box(0,0,1.243,l-.26,2.421,.882 if short else 1.271,paint)
    for s in (-1,1):
        b.box(0,s*1.188,1.925 if short else 2.375,l-.18,.142,.284,paint)
        for j in (-1,0,1):b.box(j*l*.33,s*1.093,.482,.713,.218,.241,oil)
        with b.at(0,s*1.225,pi if s>0 else 0):
            b.front(0,0,1.365,l-.4,.037,'bba26d' if short else steel)
    for j in range(14):
        b.post(b.rand.uniform(-l*.32,l*.32),b.rand.uniform(-.711,.711),2 if short else 2.42,
               b.rand.uniform(.283,.524),b.rand.uniform(.289,.578),shade(coal,.79+b.rand.random()*.42),6,.136)
    ends(b,l,.292,True)


def compartment_stock(b,era):
    # A short four-wheeler, a longer six-wheeler and a bogie coach.
    old=era=='Early'
    modern=era=='U'
    l,w,n,body,roof,tint={
        'Early':(6.44,2.38,4,2.79,3.109,'7e5031'),
        'Stirling':(9.898,2.533,5,3.133,3.457,'754438'),
        'U':(18.911,2.719,8,3.303,3.769,green)
    }[era]
    if modern:under(b,l,w,13.57)
    else:
        for i in ((-1,1) if old else (-1,0,1)):axle(b,i*l*.314,.492,True)
        b.box(0,0,.803,l,w-.21,.259,coal,base=True)
    b.box(0,0,1.051,l,w,body-1.051,tint,TIMBER if not modern else PLAIN)
    coach_roof(b,l+.079,w+.072,body,roof,'857f71' if not modern else soot)
    bay=(l-.366)/n
    for s in (1,-1):
        with b.at(0,-s*(w/2+.018),pi if s<0 else 0):
            b.box(0,0,.77,l-.31,.219,.091,oil)
            b.front(0,-.012,body-.042,l,.027,brass if not modern else grey)
            b.front(0,-.014,1.713,l,.044,accent_line(era))
            for j in range(n):
                x=(j-(n-1)*.5)*bay
                b.box(x,-.01,1.081,.624,.061,body-1.168,shade(tint,1.115))
                b.front(x,-.067,1.857,.5,body-2.056,glass,GLASS)
                b.front(x+.228,-.074,1.674,.118,.048,brass)
                for u in (-1,1):
                    b.front(x+u*(bay+.556)*.251,-.034,1.858,(bay-.897)*.5,body-2.056,glass,GLASS)
                    if modern:b.front(x+u*(bay+.556)*.251,-.04,2.831,(bay-.876)*.5,.045,rim)
                b.front(x,-.059,1.185,.462,.371,shade(tint,.826))
    for i in range(n):b.post((i-(n-1)*.5)*bay,0,roof-.043,.136,.119,tyre,8)
    ends(b,l,.295)

def accent_line(era):
    return 'c0a567' if era!='U' else '476651'

def side_light(b,x,w,z=1.968,h=.965,bar=True,door=False):
    # Glazing, black seals, top lights and external drop handles.
    b.front(x,-.02,z-.057,w+.101,h+.108,black)
    b.front(x,-.028,z,w,h,glass,GLASS)
    if bar:
        b.front(x,-.035,z+h*.71,w,.038,steel)
        b.front(x,-.036,z+h*.709,.029,h*.286,steel)
    if door:
        for s in (-1,1):b.front(x+s*(w*.5+.101),-.038,1.118,.026,1.973,black)
        b.front(x+w*.382,-.043,z-.199,.115,.048,rim)
        b.box(x,0,.933,w+.22,.26,.057,steel)

def end_window(b,x,z,w,h):
    def corner(y,pad,tint,tex):
        r=.103+pad
        points=[]
        for sx,sz,q in [(1,1,0),(-1,1,1),(-1,-1,2),(1,-1,3)]:
            for k in range(4):
                a=(q+k/3)*pi/2
                points.append((x+sx*(w/2-.103)+r*cos(a),y,z+h/2+sz*(h/2-.103)+r*sin(a)))
        b.face(points,tint,tex)
    corner(-.048,.054,black,PLAIN)
    corner(-.054,.019,steel,PLAIN)
    corner(-.059,0,glass,GLASS)
    b.beam((x-w*.166,-.074,z+.03),(x+w*.232,-.083,z+h*.65),.031,coal)
    b.beam((x-w*.21,-.079,z+h*.46),(x+w*.32,-.084,z+h*.7),.027,tyre)

def cab_shell(b,l,w,h,col,r,modern):
    # The flat centre and curved shoulders are separate. The short
    # vertical sections allow the glass to rake without tilting the sill.
    b.box(-r/2,0,1.028,l-r,w,h-1.028,col)
    b.box(l/2-r/2,0,1.028,r,w-2*r,h-1.028,warn,base=True)
    for side in (-1,1):
        def pt(i,z):
            a=pi*i/16
            return (l/2-r+r*cos(a),side*(w/2-r+r*sin(a)),z)
        for j in range(8):
            tint=warn if j<6 or not modern else ('e6d6bc' if j==6 else 'be4236')
            for a,c in [(1.028,1.91),(1.91,h)]:
                b.face([pt(j,a),pt(j+1,a),pt(j+1,c),pt(j,c)][::side],tint)
        for j in (1.028,h):
            b.face([pt(i,j) for i in range(9)]+[(l/2-r,side*(w/2-r),j)],col)

def cab_rake(b,l,w,modern):
    # The long bodyside is unchanged. Curve the end of the crown down
    # to the narrow cab, preserving the floor and couplers.
    out=[]
    for x,y,z in b.verts:
        q=min(1,max(0,(x-l*.5+.75)/.61))
        if z>1.94 and q:
            slope=(.195 if modern else .138)*min(1,(z-1.94)/1.304)
            x-=q*slope
            if z>3.203:z-=(z-3.203)*q*.217
        if modern and abs(y)>w*.5-.117 and x>l/2-.15:
            y*=1-.072*min(1,(x-l/2+.15)/.15)
        out.append((x,y,z))
    b.verts=out

def headcode(b,code,z=2.56):
    b.box(0,-.036,z-.318,.544,.082,.626,coal)
    lettering(b,code,0,-.087,z,.426,.283,lamp)

def coupled_unit(b,style):
    # Reading line 2 BIL and the two different widths of 3R unit.
    # Formations follow the source notes. Paint and vent spacing inferred.
    bil=style.startswith('Bil')
    narrow=style in ('TadMotor','TadCentre')
    motor=style in ('BilMotor','TadMotor')
    driving=style!='TadCentre'
    w=2.572 if narrow else 2.815
    l=19.05 if bil else 17.679 if narrow else 19.347
    tint=green if bil else '245874'
    under(b,l,w,14.042 if not narrow else 12.19)
    b.box(0,0,1.059,l,w,2.086,tint)
    coach_roof(b,l+.015,w+.024,3.145,3.779,soot)
    ends(b,l,.323)
    m=min(l*.5-1.177,7.876)
    for s in (-1,1):
        with b.at(0,-s*w/2,pi if s<0 else 0):
            b.front(0,-.004,3.057,l,.043,'b89e5d' if bil else steel)
            n=7 if not motor else 5
            start=-m+.09;end=(3.51 if motor else m-.124)
            for j in range(n):
                u=start+(end-start)/n*(j+.5)
                if bil or not narrow:
                    side_light(b,u*s,.495,bar=False,door=True)
                    for t in (-.715,.715):side_light(b,u*s+t,.465,bar=False)
                else:side_light(b,u*s,1.295)
            if motor:
                if bil:
                    for x in (4.658,6.395):side_light(b,s*x,.682,bar=False,door=True)
                    for i in range(9):b.front(s*(5.2+i*.079),-.044,1.777,.042,.99,black)
                else:
                    b.box(5.429*s,-.025,1.781,2.773,.041,1.143,oil)
                    for j in range(9):b.front(5.429*s,-.051,1.82+j*.127,2.69,.04,steel)
            if driving:side_light(b,s*(l*.5-.642),.632,bar=False,door=True)
            if not bil:b.front(0,-.015,1.724,l,.036,grey)
    if driving:
        with b.at(l/2,0,pi/2):
            b.front(0,-.015,1.061,w,2.08,tint if bil else warn)
            headcode(b,'28' if bil else '55')
            for s in (-1,1):
                end_window(b,.757*s,2.135,.626,.782)
                b.box(s*.752,-.124,1.694,.236,.219,.178,black)
                b.front(s*.753,-.242,1.718,.135,.104,lamp)
                b.beam((s*.819,-.197,1.706),(s*.937,-.23,1.152),.048,coal)
                b.box(.672*s,-.107,1.927,.407,.082,.037,rim)
            if not bil and motor:
                b.face([(-.502,-.043,1.932),(.51,-.043,1.932),(0,-.043,1.221)],black)
    for i in range(9):b.post((i-4)*l/10,.163,3.737,.116,.152,steel,8)
    if motor and not bil:b.box(5.607,0,3.658,2.183,1.311,.27,tyre)

def diesel(b,style):
    # V55. Diagrams 540, 541 and 542 have different glazing and a
    # different window/door sequence. Motor second at the Reading end.
    brake=style=='Brake'
    drive=style!='Buffet'
    l=19.329;w=2.818
    under(b,l,w,14.173,2.591)
    if drive:cab_shell(b,l,w,3.194,blue,.112,False)
    else:b.box(0,0,1.029,l,w,2.165,blue)
    ends(b,l,.177)
    coach_roof(b,l+.003,w+.011,3.194,3.846,soot,0)
    # Centre lines from the BR side elevations in metres.
    windows={'Brake':[-.32,1.44,4.026,5.93,7.86],
             'Second':[-7.22,-5.40,-2.35,-.508,1.34,4.43,6.23,7.98],
             'Buffet':[-7.91,-6.11,-3.3,-1.45,.404,2.19,5.15,7.044]}[style]
    doors={'Brake':[-6.15,-3.38,2.712,8.933],
           'Second':[-8.968,-3.87,2.86,8.94],
           'Buffet':[-8.993,-4.712,3.642,8.597]}[style]
    for s in (-1,1):
        with b.at(0,s*w/2,pi if s>0 else 0):
            b.front(0,-.005,1.821,l-.279,1.263,grey)
            b.front(0,-.012,3.059,l-.12,.041,'c9ccbe')
            b.front(0,-.016,1.77,l-.11,.026,lamp)
            for q in windows:side_light(b,-s*q,1.212,h=.948)
            for q in doors:
                side_light(b,-s*q,.454,h=.951,bar=False,door=True)
                if brake and q<0:side_light(b,-s*(q-.691),.419,h=.954,bar=False,door=True)
            if brake:b.front(-s*6.034,-.053,3.091,5.462,.069,warn)
    for j in range(8):b.post(-7.62+j*2.06,0,3.823,.119,.122,steel,8)
    if drive:
        # Front window rake, a dark destination blind, buffer beam, pipes.
        with b.at(l/2,0,pi/2):
            b.front(0,-.015,1.024,w-.218,2.171,warn)
            for i in (-1,0,1):end_window(b,.858*i,2.042,.706,.956)
            b.box(0,.052,3.354,1.139,.571,.363,'454745')
            b.front(0,-.24,3.411,1.025,.237,black)
            for s in (-1,1):
                b.beam((s*1.16,-.066,1.943),(s*1.342,.063,2.096),.059,'d5ab38')
                with b.at(s*.966,0,-pi/2):
                    drum(b,.083,0,1.497,.129,.167,steel,12)
                    drum(b,.173,0,1.497,.093,.023,coal,12,lamp)
                b.beam((.42*s,-.147,1.261),(.19*s,-.165,.532),.054,coal)
            lettering(b,'L576',.817,-.087,1.901,.394,.117,coal)
        for s in (-1,1):b.box(s*2.003,0,.562,2.177,2.112,.432,steel)
    for s in (-1,1):
        for j in range(3):
            b.box(-7.093+5.993*j,s*.76,3.687,1.17,.122,.067,oil)


    if drive:cab_rake(b,l,w,False)

def electric(b,driving,modern):
    # Early four-car slam-door unit or a four-car gangway unit. Keep the
    # gangway and the driver's side windows separate from the yellow panel.
    w,l=(2.796,19.96) if modern else (2.813,19.48)
    be,bl,mid=('294476','223568','d44232') if modern else ('466584','344958','b43627')
    under(b,l,w,14.354 if modern else 14.06)
    ends(b,l,.171 if modern else .291)
    if driving:cab_shell(b,l,w,3.206,be if modern else grey,.164 if modern else .106,modern)
    else:b.box(0,0,1.03,l,w,2.176,be if modern else grey)
    coach_roof(b,l,w,3.206,3.791,'4f555b' if modern else steel,0)
    if modern:
        for x in (-6.361,5.643):
            b.box(x,0,3.603,3.501,1.788,.196,'6b737a')
            b.box(x,0,3.795,3.41,1.684,.034,'84898a')
            for j in range(7):b.box(x-1.245+.414*j,0,3.828,.161,1.551,.023,soot)
    else:
        for i in range(9):b.post((i-4)*1.923,.063,3.741,.124,.188,steel,8)
    for s in (-1,1):
        with b.at(0,-s*w/2,pi if s<0 else 0):
            b.front(0,-.007,1.084,l,.162,bl)
            if modern:
                b.front(0,-.008,1.865,l-.06,1.182,cab)
                for u in (-9.07,-7.494,-4.325,-2.604,-.873,.873,2.604,4.325,7.494,9.07):
                    if driving and u>7.1:continue
                    side_light(b,u*s,1.476,1.938,1.026,False)
                for u in (-5.937,5.937):
                    for t in (-1,1):
                        x=s*u+t*.357
                        b.box(x,-.042,1.164,.694,.083,1.983,mid)
                        b.front(x,-.092,1.182,.631,1.931,'d4672d')
                        b.front(x,-.096,1.484,.631,1.597,mid)
                        b.front(x,-.101,1.925,.426,.988,black)
                        b.front(x,-.105,1.968,.379,.895,glass,GLASS)
                        b.front(x,-.094,1.83,.049,.069,warn)
                    b.box(s*u,0,1.061,1.693,.241,.068,rim)
                b.front(0,-.016,3.158,l,.041,'e27b32')
                if driving:
                    def panel(points,d,col):
                        b.face([(x*s,-d,z) for x,z in points][::s],col)
                    panel([(6.88,3.196),(l/2,3.196),(l/2,1.305),(8.89,1.438),(7.96,1.896)],.028,'da732b')
                    panel([(7.84,3.191),(l/2,3.191),(l/2,1.465),(9.08,1.687)],.036,mid)
                    b.box(8.938*s,-.041,1.427,.783,.075,1.639,black)
                    b.front(8.938*s,-.085,1.46,.704,1.571,mid)
                    b.front(8.938*s,-.092,2.109,.524,.807,cab,GLASS)
                    b.front(9.614*s,-.044,2.081,.499,.86,black)
            else:
                # Network SouthEast stripes under very closely spaced doors.
                b.front(0,-.014,1.244,l,.574,be)
                b.front(0,-.022,1.479,l,.102,'efeddf')
                b.front(0,-.023,1.588,l,.117,mid)
                for j in range(9):
                    x=-8.66+j*2.056
                    side_light(b,s*x,.523,bar=True,door=True)
                    side_light(b,s*(x+.983),.907,bar=True)
                if driving:side_light(b,9.039*s,.647,bar=False,door=True)
                b.front(0,-.017,3.044,l,.109,be)
    if driving:
        with b.at(l/2,0,pi/2):
            b.front(0,-.012,1.071,w-(.32 if modern else .212),2.132,warn)
            for s in (-1,1):
                end_window(b,s*.884,2.047,.573,.918)
                if modern:
                    b.box(s*.983,-.074,1.542,.463,.123,.366,'e9d8a8')
                    b.box(s*.987,-.082,.543,.674,.182,.488,oil)
                    for j in range(5):b.front(s*.981,-.184,.611+j*.071,.631,.021,steel)
                    lettering(b,'450',s*.964,-.041,3.112,.382,.091,coal)
                b.box(s*.471,-.195,1.096,.094,.418,2.396,black)
            b.box(0,-.137,1.049,.982,.278,2.477,black)
            b.box(0,-.288,1.161,.791,.063,2.105,'4b5052')
            b.front(0,-.327,1.176,.742,.985,warn)
            b.front(0,-.328,2.374,.584,.558,'454c50',GLASS)
            b.front(0,-.334,1.164,.037,2.119,tyre)
            for s in (-1,1):b.front(.423*s,-.354,1.075,.052,2.323,'696556')
            b.box(0,-.137,3.503,1.106,.525,.114,steel)
            b.box(0,-.382,1.042,1.078,.263,.092,rim)
        for s in (-1,1):
            drum(b,l/2+.143,s*1.036,1.494,.157,.163,steel,10,lamp)
            drum(b,l/2+.143,s*1.036,1.767,.107,.173,steel,10,'982d22')

    if driving:cab_rake(b,l,w,modern)

def stock(create):
    from functools import partial
    def add(key,fn,*args,**kw):create('Transport','Rail'+key,partial(fn,*args,**kw),1)
    for era in ('Early','Stirling','U'):
        add(era,steamer,era=era)
        add(era+'Tender',tender,short=era=='Early',era=era)
        add(era+'Coach',compartment_stock,era=era)
    add('Southern',steamer,era='Southern')
    for k in ('BilMotor','BilTrailer','TadMotor','TadCentre','TadTrailer'):add(k,coupled_unit,style=k)
    for k in ('Brake','Second','Buffet'):add(k,diesel,style=k)
    for k in ('Vep','Desiro'):
        for end in (True,False):add(k+('Cab' if end else 'Trailer'),electric,driving=end,modern=k=='Desiro')
