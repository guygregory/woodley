"""Small shared woodland library. A repeatable scaffold sets each crown.
All three mesh resolutions share the same shape parameters. The placement
seed and measured height and spread are separate from calendar year.
"""
from masonry import *
from mathutils import Vector
from functools import lru_cache


@lru_cache(None)
def ball(div):
    mesh=bmesh.new()
    bmesh.ops.create_icosphere(mesh,subdivisions=div,radius=1.)
    mesh.verts.index_update()
    p=[tuple(v.co) for v in mesh.verts]
    faces=[[v.index for v in f.verts] for f in mesh.faces]
    mesh.free()
    return p,faces


def leafmass(b,centre,radii,col,div=1,noise=.21,lean=0):
    # Break up the silhouette. Blend the normals of the small shoots
    # with the normal of the larger surrounding mass of foliage.
    rng=b.rand
    u,v,h=centre
    a,d,c=radii
    xyz,faces=ball(div)
    pos=[]
    ns=[]
    colours=[]
    angle=rng.uniform(0,pi*2)
    for x,y,z in xyz:
        tx=x*cos(angle)-y*sin(angle)
        ty=y*cos(angle)+x*sin(angle)
        j=rng.uniform(1-noise,1+noise)
        px=u+(tx+lean*z)*a*j
        py=v+ty*d*j
        pz=h+c*z*min(1.145,j)
        pos.append((px,py,pz))
        normal=Vector((tx+.097*u,ty+.097*v,z+.108+.084*(h-6)))
        ns.append(tuple(normal.normalized()))
        tint=(.91+.125*z)*rng.uniform(.901,1.114)
        colours.append((*linear(shade(col,tint)),1))
    for face in faces:
        b.face([pos[i] for i in face],col,LEAF,[ns[i] for i in face])
        b.colours[-12:]=[v for i in face for v in colours[i]]


def branch(b,start,end,base,tip,col,count=5):
    p=Vector(start)
    q=Vector(end)
    z=(q-p).normalized()
    x=z.cross(Vector((0,1,0)) if abs(z.y)<.92 else Vector((1,0,0))).normalized()
    y=z.cross(x)
    rays=[x*cos(i*2*pi/count)+y*sin(i*2*pi/count) for i in range(count)]
    for i,u in enumerate(rays):
        v=rays[(i+1)%count]
        b.face([tuple(p+u*base),tuple(p+v*base),tuple(q+v*tip),tuple(q+u*tip)],
               col,TIMBER,[u,v,v,u])


def pine(b,tone):
    # Each whorl carries offset, drooping sprays with paler outer tips.
    rng=Random(65097)
    branch(b,(0,0,-.854),(0,0,9.887),.214,.03,'604f3d',5 if b.lod else 4)
    count=[3,6,11][b.lod]
    for layer in range(count):
        t=layer/count
        h=2.37+7.38*t
        r=(.56+2.64*(1-t)**.799)*(.971+.063*sin(4.31*layer))
        f=shade(tone,.76+.316*t)
        n=[6,8,11][b.lod]
        theta=layer*1.77
        top=(.107*t,-.12*t,min(10.022,h+13.95/count))
        for j in range(n):
            a=theta+j*2*pi/n
            length=r*rng.uniform(.76,1.13)
            def point(u,v,w):
                return (length*(u*cos(a)-v*sin(a)),length*(u*sin(a)+v*cos(a)),h+w)
            left=point(.49,-1.924/n,.031)
            right=point(.49,1.924/n,.033)
            tip=point(1.,rng.uniform(-.09,.09),rng.uniform(-.476,-.125)*r*.77)
            if not b.lod:
                b.face([point(.88,-.54,-.59),point(.88,.54,-.59),top],f,LEAF)
                continue
            ridge=point(.61,0,.066)
            b.face([top,left,ridge],shade(f,.941),LEAF)
            b.face([top,ridge,right],f,LEAF)
            b.face([left,tip,ridge],shade(f,1.104),LEAF)
            b.face([ridge,tip,right],shade(f,1.038),LEAF)
            base=point(.031,.054,-.251)
            b.face([base,tip,left],shade(f,.762),LEAF)
            b.face([base,right,tip],shade(f,.827),LEAF)
            if b.lod<2:continue
            for k in (-1,1):
                A=point(.849,.169*k,rng.uniform(-.341,-.147))
                B=point(.583,.106*k,.015)
                C=point(.656,.031*k,.036)
                b.face([C,A,B][::k],shade(f,rng.uniform(.983,1.19)),LEAF)
                b.face([C,point(.849,.034*k,-.127),A][::k],shade(f,.922),LEAF)


def green_tree(b,slender):
    """Two open-grown crowns flanking the footway. The pale trunk leans
    away from its neighbour. Thick ivy wraps the other trunk below the fork.
    Foliage follows the leafy season used across the rest of the atlas."""
    rng=Random(8931 if slender else 541)
    bark='c0b7a3' if slender else '806a4b'
    tone='849655' if slender else '617c41'
    radius=.18 if slender else .255
    lean=.185 if slender else .043
    def stem(z):
        return (max(z,0)*lean,.054*sin(z*1.62),z)
    top=stem(8.8)
    if not b.lod:
        branch(b,stem(-1),top,radius*1.35,.048,bark,6)
        leafmass(b,stem(7.11),(3.15,3.2,2.96),tone,1,.22)
        return
    for i,(z,t) in enumerate(zip([-1,.27,1.78,3.44,5.27,7],[.27,1.78,3.44,5.27,7,8.8])):
        branch(b,stem(z),stem(t),radius*[1.58,1.1,.98,.87,.68,.37][i],
               radius*[1.11,.99,.89,.69,.38,.11][i],bark,9)
    for j in range(7):
        a=2*pi*j/7
        branch(b,stem(.62),(.51*cos(a),.51*sin(a),-.07),radius*.76,.062,bark)
    # Trunk markings or climbing foliage. Leave short clear stretches of bark.
    for j in range(27 if b.lod==2 else 10):
        z=rng.uniform(.6,4)
        x,y,_=stem(z)
        a=rng.random()*2*pi
        x+=radius*.91*cos(a)
        y+=radius*.91*sin(a)
        if slender:
            branch(b,(x,y,z),(x+.022,y,z+rng.uniform(.04,.17)),.038,.016,'625546',4)
        elif z>1.05:
            leafmass(b,(x,y,z),(.185,.206,.24),rng.choice(['415d2d','657f37','4f692c']),1,.29)
    # Keep both trees open below their crowns so the path remains visible.
    leafmass(b,stem(7.8),(1.95,2.08,2.18),tone,1,.19)
    for i in range(12):
        a=2.4*i
        z=5.1+i*.315
        reach=(2.69-.071*i)*rng.uniform(.87,1.08)
        x,y,_=stem(z*.63)
        x+=reach*cos(a)
        y+=reach*sin(a)
        fork=stem(2.48+i*.27)
        elbow=(fork[0]*.65+.35*x,fork[1]*.6+.4*y,z-1.31)
        branch(b,fork,elbow,.104 if not slender else .077,.061,bark)
        branch(b,elbow,(x,y,z),.062,.02,'705c46')
        for k in range(3 if b.lod==2 else 1):
            theta=a+2.1*k
            tip=(x+.61*cos(theta),y+.53*sin(theta),z+rng.uniform(-.54,.51))
            if b.lod==2:branch(b,elbow,tip,.041,.015,'715a41',4)
            extent=1.07 if b.lod==2 else 1.5
            leafmass(b,tip,(extent,extent,extent*1.21),shade(tone,rng.uniform(.91,1.13)),1,.27)
            if b.lod==2:
                for v in range(3):
                    leafmass(b,(tip[0]+.95*cos(theta+2*v),tip[1]+.96*sin(theta+2*v),tip[2]-.33),
                             (.52,.53,.76),shade(tone,rng.uniform(.88,1.14)),1,.3)


def tree(b,n):
    if n in (8,9):return green_tree(b,n==9)
    tone=['788e4e','75934b','5e7e46','658343','819448','66815a','52713d','425e47'][n]
    if n==7:
        pine(b,tone)
        return
    rng=Random(1163+n*19)
    trunk='624c38' if n in (0,1,3) else '665541'
    a=[3.88,3.27,3.36,3.81,3.12,2.221,3.24][n]
    h=[3.185,3.771,3.353,3.075,3.572,3.985,3.572][n]
    thick=.23+.036*(a-3.)
    fork=10-1.96*h-.697
    sway=.201*sin(73.13*n)
    if not b.lod:
        branch(b,(0,0,-.977),(.18,.07,5.27),thick,.119,trunk,4)
        leafmass(b,(.16,.16,10-h),(a,a*.932,h),tone,1,.28,.09)
        return
    knee=(sway,-.036,fork)
    branch(b,(0,0,-.991),knee,thick*1.431,thick,trunk,8 if b.lod==2 else 5)
    branch(b,knee,(.182-.1*n,.336,8.773),thick*1.042,.061,trunk)
    if b.lod==2:
        for i in range(5):
            theta=i*pi*.4
            branch(b,(.105*sway,0,.527),(.593*cos(theta),.593*sin(theta),-.086),
                   thick*.798,.073,shade(trunk,.936),4)
    leafmass(b,(.061,0,9.23-h),(.663*a,.733*a,.812*h),shade(tone,.779),1,.24)
    # The same stems and principal boughs are visible at both resolutions.
    # Use a distinct random sequence for terminal leaves and twigs.
    sprays=Random(777+n*773)
    tips=Random(397+n*57)
    for i in range(9):
        tier=i/8
        theta=2.39996*i+.135*n
        c,s=cos(theta),sin(theta)
        r=a*(.641+.183*sin(2.86*tier+.655))*rng.uniform(.849,1.027)
        u=r*c+sway
        v=.915*r*s
        z=10-h*(1.51-1.123*tier)+rng.uniform(-.295,.285)
        rise=z-fork
        yoke=(sway+u*.431,v*.477,z-rise*.33)
        colour=shade(tone,rng.uniform(.932,1.06)*(.892+.228*tier))
        if b.lod==1:
            leafmass(b,(u,v,z),(.49*a,.478*a,.578*h),colour,1,.212)
            continue
        branch(b,(sway,-.036,fork+.083*i),yoke,.131-.031*tier,.085,trunk,5)
        branch(b,yoke,(u,v,z),.089,.039,trunk,4)
        leafmass(b,(u*.91,v*.913,z),(.405*a,.425*a,.465*h),shade(colour,.946),1,.231)
        for j in range(4):
            phi=theta+1.571*j-.86+sprays.uniform(-.443,.445)
            reach=a*sprays.uniform(.257,.391)
            px=u+.044*c+reach*cos(phi)
            py=v+.083*s+reach*sin(phi)
            pz=z+h*sprays.uniform(-.201,.244)
            if j%2==0:
                branch(b,yoke,(px,py,pz),.058,.023,trunk,3)
            light=shade(colour,sprays.uniform(.919,1.15))
            scale=sprays.uniform(.218,.327)
            leafmass(b,(px,py,pz),(a*scale,a*scale*.948,h*scale*1.18),light,1,.326,.17*c)
            # Fine, drooping tips outside the main crown. Preserve the
            # distribution of the existing woody scaffold and big clusters.
            for k in range(3):
                f=phi+k*2.1
                r=a*scale*tips.uniform(.64,.93)
                xx,yy=px+r*cos(f),py+r*sin(f)
                zz=pz-h*scale*tips.uniform(.22,.79)
                for side in [-1,1]:
                    dx,dy=.21*a*scale*cos(f+side*1.12),.21*a*scale*sin(f+side*1.12)
                    b.face([(xx,yy,zz+.162),(xx+dx,yy+dy,zz+.076),
                            (xx+.19*cos(f),yy+.19*sin(f),zz-.132),
                            (xx-dx,yy-dy,zz-.033)],shade(light,.97+.066*side),LEAF)
            if j==2:continue
            # A few exposed clusters above or at the sides break the rim.
            dx,dy=cos(phi),sin(phi)
            leafmass(b,(px+a*.194*dx,py+a*.192*dy,pz+h*sprays.uniform(.021,.173)),
                     (.144*a,.139*a,.173*h),shade(light,1.029),1,.37)
    leafmass(b,(.061,.17,10-.489*h),(.532*a,.487*a,.498*h),shade(tone,1.061),2 if b.lod>1 else 1,.197)


def bush(b):
    # Continuous clipped hedge. Its longitudinal dimension is adjusted
    # in the scene, so the fine foliage is sampled in world metres.
    rng=Random(138)
    prev=None
    for j in range(9):
        x=j/8-.5
        w=rng.uniform(.399,.475)
        z=rng.uniform(.936,1.063)
        if j in [0,8]:
            w=.436
            z=.99
        section=[(x,-w*.74,-.412),(x,-w,.274),(x,-w*.964,z*.767),
                 (x,-w*.792,z*.961),(x,-w*.346,z),(x,w*.34,z*.977),
                 (x,w*.791,z*.921),(x,w*.956,z*.714),(x,w,.324),(x,w*.75,-.412)]
        shades=['536639','5d713b','6e8145','788e4b','849655','798e4a','6d7c47','657746','506337']
        if prev:
            for k,c in enumerate(shades):
                b.face([prev[k],section[k],section[k+1],prev[k+1]],shade(c,rng.uniform(.968,1.013)),LEAF)
        if j in (0,8):b.face(section[::1 if not j else -1],'617742',LEAF)
        prev=section
    for i in range(9):
        leafmass(b,(i*.1123-.448,rng.uniform(-.236,.236),rng.uniform(.855,.984)),
                 (.091,.213,.162),'768a4d',1,.281)


def border(b):
    # A small patch of garden planting, instanced at the mapped frontages.
    rng=Random(32678)
    for i in range(9):
        a=i*2.4
        x,y=(.34*cos(a),.262*sin(a)) if i else (0,0)
        z=rng.uniform(.19,.41) if i else .436
        branch(b,(0,0,-.157),(x,y,z),.036,.018,'675139',4)
        leafmass(b,(x,y,z),(.27,.253,.256),rng.choice(['61773a','759244','476839']),2,.26)
        for j in range(3):
            f=j*2.1+a
            u,v=x+.176*cos(f),y+.172*sin(f)
            leafmass(b,(u,v,z+.132),(.127,.136,.137),'80954c',1,.34)
            if rng.random()<.43:
                leafmass(b,(u,v,z+.237),(.076,.083,.054),rng.choice(['e0c47d','ab5660','f3e7d3']),1,.26)


def marginal(b,kind):
    """Irregular water margin. Local +Y points back up the bank.

    The photograph J14 suggests soil and distinct clumps, rather than
    one wall of tall reeds. These are botanical illustrations, not a
    species inventory. Put each root below the sampled ground surface.
    """
    rng=b.rand
    if kind=='shingle':
        palette=['9b8d74','b3a38b','74685b','777269','92806d','c2ae89']
        coords,faces=ball(1)
        for i in range(35):
            r=rng.uniform(.035,.22) if i>5 else rng.uniform(.193,.348)
            v=rng.uniform(-.34,.319)
            u=rng.uniform(-1.19,1.19)
            h=v*.16-.046
            tone=rng.choice(palette)
            pts=[(u+x*r*1.48,v+y*r,h+z*r*(.823 if i%4 else .57)) for x,y,z in coords]
            for face in faces:
                if not any(pts[i][2]>-.17 for i in face):continue
                b.face([pts[i] for i in face],shade(tone,rng.uniform(.83,1.12)))
        return
    rush=kind=='rush'
    palette=['5b6d36','8b9043','728646','a7a15f','6f7f39'] if rush else ['7a8938','889e48','688037','748e50','8d9940']
    for j in range(9 if rush else 15):
        x=rng.uniform(-1.52,1.52)
        y=rng.uniform(-.394,.422)
        z=y*.16-.139
        height=rng.uniform(.824,1.69) if rush else rng.uniform(.468,.936)
        for i in range(8):
            with b.at(x+rng.uniform(-.134,.134),y+rng.uniform(-.1,.133),rng.random()*2*pi,z):
                h=height*rng.uniform(.71,1.072)
                lean=rng.uniform(.16,.743 if not rush else .446)
                w=rng.uniform(.017,.047 if rush else .058)
                col=rng.choice(palette)
                # Inclined, folded blades. The lower section is darker in
                # the clump, while the tip nods across neighbouring blades.
                a=(0,-w,0)
                d=(lean*.311,-w*.68,h*.68)
                e=(lean*.311,w*.68,h*.68)
                t=(lean,w*.14,h*(1-.44*lean))
                b.face([a,(0,w,0),e,d],shade(col,.788))
                b.face([d,e,t],shade(col,1.09))
        if rush and j%2==0:
            with b.at(x,y,0,z):
                b.post(0,0,0,.016,height+.011,'afa55e',4)
                b.post(0,0,height,.038,.255,rng.choice(['674931','6b533c','75623e']),5,.028)
                b.post(0,0,height+.241,.013,.117,'bea572',4)
