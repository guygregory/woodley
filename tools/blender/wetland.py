"""The T21 teal counts inform two sample waterbirds.

Adult length about 36 cm. Local +X is the direction of travel. Geometry
sits on the water plane. All plumage and reed positions are illustrative.
"""
from masonry import *


def form(b,x,y,z,rx,ry,rz,colour,n=10,tip=0):
    def ring(i,j):
        t,a=(i/5-.5)*pi,j*2*pi/n
        return x+rx*cos(t)*cos(a),y+ry*cos(t)*sin(a),z+rz*sin(t)+tip*cos(t)*cos(a)
    for j in range(n):
        for i in range(5):
            face=[ring(i,j),ring(i,j+1),ring(i+1,j+1),ring(i+1,j)]
            if not i:face.pop(0)
            if i==4:face.pop()
            b.face(face,colour)


def teal(b,male=False):
    grey='a59e8f' if male else '86664b'
    wing='746c62' if male else '614838'
    head='914029' if male else 'a77e58'
    form(b,-.018,0,.032,.136,.061,.056,grey,12,-.007)
    form(b,.078,0,.062,.049,.048,.05,'b69165')
    form(b,.096,0,.102,.046,.041,.051,head)
    form(b,.15,0,.096,.036,.022,.011,'3b3f3d',7,-.005)
    form(b,-.141,0,.051,.04,.036,.014,'504038',8,-.014)
    for s in [-1,1]:
        form(b,-.043,s*.043,.06,.093,.021,.026,wing,9,-.014)
        form(b,-.049,s*.062,.061,.034,.005,.009,'207163',7)
        form(b,-.028,s*.056,.074,.064,.005,.004,'f4ebd9',7,-.008)
        if male:form(b,-.122,.033*s,.035,.024,.011,.019,'ecd77b',7)
        form(b,.091,s*.035,.113,.034,.009,.014,'145950' if male else '513b2b',8,.011)
        form(b,.107,s*.043,.116,.006,.003,.006,'201e19',6)
    for j in range(2):
        for s in [-1,1]:
            b.face([(.101,.036*s,.011),(-.27-.14*j,.161*s,.011),
                    (-.36-.16*j,.153*s,.011),(-.16,.098*s,.011)],'87b4ae')


def reeds(b):
    for i in range(44):
        u,v=b.rand.uniform(-1.19,1.19),b.rand.uniform(-.53,.53)
        h=b.rand.uniform(.45,1.54)
        with b.at(u,v,b.rand.random()*pi*2):
            for k in [-1,1]:
                col=b.rand.choice(['869042','85954c','8f974b','a19d4c','b7a961'])
                b.face([(0,-.037,-.16),(.122*k,-.024,h*.63),(.363*k,0,h*.81),
                        (.104*k,.027,h*.62),(0,.031,-.16)],col)
            if i%3==0:
                b.post(0,0,-.15,.014,h+.15,'ac9e61',4)
                b.post(0,0,h,.031,.203,'694026',5,.024)


def grebe(b):
    # Breeding plumage. The black crest, cheek ruffs, pale neck and
    # straight bill distinguish it from the much lower little teal.
    form(b,-.033,0,.046,.216,.083,.065,'645449',14,-.016)
    form(b,.098,0,.062,.073,.064,.049,'f3ecdc')
    form(b,.118,0,.133,.039,.037,.121,'f0ead5',11,.013)
    form(b,.09,0,.148,.023,.034,.102,'584438',11,-.026)
    form(b,.142,0,.241,.052,.041,.045,'efe6d5',11,.012)
    form(b,.146,0,.27,.051,.044,.024,'332e29',11,.006)
    form(b,.212,0,.241,.052,.012,.013,'bf886e',8,.002)
    form(b,.25,0,.244,.023,.006,.009,'956356',7)
    for s in [-1,1]:
        form(b,-.055,s*.056,.061,.163,.027,.043,'705b47',12,-.003)
        form(b,-.086,s*.066,.078,.119,.02,.023,'524638',11,-.008)
        form(b,-.095,s*.074,.056,.084,.009,.012,'eee7d5')
        form(b,.105,s*.028,.214,.046,.026,.041,'3f3228',10,.025)
        form(b,.119,s*.038,.227,.033,.018,.036,'bd6937',10,.016)
        form(b,.147,s*.039,.248,.036,.014,.02,'f8ecdb',10)
        form(b,.163,s*.049,.257,.009,.005,.008,'75271d',7)
        form(b,.165,s*.053,.258,.005,.004,.005,'232021',7)
        form(b,.108,s*.027,.29,.033,.013,.019,'262320',8,-.038)
        b.face([(.113,.054*s,.014),(-.33,.15*s,.014),(-.412,.149*s,.014),(-.231,s*.113,.014)],'afc8b9')


def nest(b):
    # Illustrates a floating nest of reeds. No hatch count implied.
    b.post(0,0,-.092,.401,.156,'716042',12,.351)
    for j in range(89):
        a=j*.701
        r=.301+b.rand.uniform(-.09,.104)
        z=.068+b.rand.uniform(-.03,.038)-(r-.286)*.41
        with b.at(cos(a)*r,sin(a)*r,a):
            b.beam((.053,-.175,z-.044),(-.042,.18,z+.016),.016,
                   b.rand.choice(['938053','6a5939','bb9c6b','93864b','756532']))


def tuft(b):
    for j in range(77):
        with b.at(b.rand.uniform(-1,1),b.rand.uniform(-.78,.78),b.rand.random()*6.28):
            h=b.rand.uniform(.114,.56)
            b.face([(-.049,0,-.153),(.042,0,-.103),(.08,.011,h*.58),(.169,0,h),(.013,.013,h*.47)],
                   b.rand.choice(['abac54','92a048','b8b662','758441','989a4c','c1ad69']))


def grazer(b):
    # An illustrative cow at adult scale. Breed and colour unknown.
    hide='8b492b'
    form(b,-.156,0,1.014,.921,.423,.484,hide,14,-.069)
    form(b,-.76,0,1.071,.382,.417,.449,hide,13,.049)
    form(b,.51,0,1.092,.337,.361,.427,hide,13,.026)
    form(b,.828,0,.92,.474,.264,.353,hide,13,-.297)
    form(b,1.173,0,.464,.194,.195,.307,'e3d8be',11,-.231)
    form(b,1.288,0,.238,.158,.159,.092,'b8826a',10,-.051)
    for s in [-1,1]:
        offset=s*.083
        form(b,.493+offset,s*.196,.946,.259,.169,.413,hide,10)
        form(b,-.76+offset,.203*s,.901,.269,.186,.426,hide,11)
        for x,knee in [(.536+offset,.415+offset),(-.76+offset,-.924+offset)]:
            b.beam((x,.19*s,.916),(knee,.232*s,.411),.182,hide,.179)
            b.post(knee,.232*s,.05,.077,.375,'d3bc99',8,.093)
            b.box(knee+.032,.232*s,-.018,.223,.151,.139,'362d26')
        form(b,1.192,.164*s,.49,.031,.025,.029,'282018',8)
        form(b,1.381,.096*s,.261,.033,.031,.028,'683e32',8)
        form(b,1.006,.217*s,.617,.122,.142,.06,hide,9)
    b.beam((-1.078,0,1.35),(-1.28,.118,.681),.041,hide)
    form(b,-1.277,.117,.608,.055,.041,.119,'513625',8)
