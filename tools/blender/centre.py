"""Crockhamwell Road. Separate assemblies for each side and period of the precinct."""
from masonry import *
from rivermead import classical_windows, block
from landmarks import bench

def library(b):
    # A shallow north-facing gable. Diagonal court is open all the way down.
    border='873d3d'
    roof='575659'
    def h(x):return 5.11-abs(x)*.203
    for i in range(4):
        with b.at(0,0,i*pi*.5):
            if i%2:
                b.box(0,-13.12,-.85,26.78,.62,3.09,'a96a4e',BRICK)
                for x in [-8.98,6.65]:b.window(x,-13.46,.21,5.32,1.82,border,5,2)
            else:
                b.box(0,-13.12,-.85,26.78,.62,3.09,'a66c56',BRICK)
                b.face([(-13.4,-13.43,2.23),(13.4,-13.43,2.23),(0,-13.43,5.13)],RUSSET,BRICK)
                for j in range(-8,8):
                    x=j*.87
                    b.front(x+.434,-13.49,.14,.85,h(max(abs(x),abs(x+.87)))-.58,GLAZE,GLASS)
                    b.box(x,-13.49,.03,.091,.14,h(x)-.21,border)
                for z in [.12,1.05,2.14,3.11]:b.box(0,-13.5,z,13.92,.14,.082,border)
                b.box(6.96,-13.49,.03,.088,.13,3.47,border)
                if i==2:
                    b.door(.94,-13.57,.07,1.84,2.89,border)
                    b.box(6.56,-13.63,1.65,1.34,.11,.69,CREAM)
                    b.box(6.56,-13.68,1.79,1.15,.07,.17,'633967')
    for i in range(2):
        with b.at(0,0,i*pi):
            def group(xy):
                b.face([(x,y,h(x)) for x,y in xy],roof,SLATE)
            group([(0,-13.69),(13.74,-13.69),(13.74,13.69),(0,13.69),(0,6.13),(6.13,0),(0,-6.13)])
            b.beam((0,-13.68,h(0)),(13.74,-13.68,h(13.74)),.24,IRON)
            b.beam((0,13.68,h(0)),(13.74,13.68,h(13.74)),.24,IRON)
            b.box(13.72,0,h(13.74)-.17,.31,27.54,.21,DARK)
            for m in [-1,1]:
                a=(6.13,0,h(6.13)); c=(0,6.13*m,h(0))
                b.beam(a,c,.22,IRON)
                b.face([a,c,(0,6.13*m,-.37),(6.13,0,-.37)],'917461',BRICK)
            for y in [-10.85,-7.14,6.55,10.66]:
                b.beam((1.3,y,h(1.3)+.032),(13.67,y,h(13.67)+.032),.058,'464747')
    b.box(11.03,-17,-.69,5.62,7.31,3.57,'916654',BRICK,top='625b53')
def solar(b):
    for i in range(2):
        with b.at(0,0,i*pi):
            for x in (7.15,9.08,11.01):
                for y in range(-8,9,2):
                    b.face([(a,c,5.23-.203*a) for a,c in rectangle(x,y,1.8,1.94)],'354657',GLASS)
                    b.beam((x,y-.99,5.25-.203*x),(x,y+.99,5.25-.203*x),.028,'a3b4bd')

def oakwood(b):
    # Timber spandrels to the twin gables, standing seams and ridge lights.
    timber='927358'
    metal='657078'
    sage='b5b28a'
    b.box(-2.15,2.45,-.81,20.1,14.93,8.69,sage,top='75766b')
    b.box(-2.15,2.45,7.84,20.61,15.31,.31,'8b8c79',top='9d9b88')
    def gable(x,y,w,d,rise):
        with b.at(x,y):
            b.box(0,0,-.85,w,d,4.24,sage)
            b.hip(0,0,3.4,w,d,rise,metal,0,timber,tex=SLATE)
            for s in [-1,1]:
                z=3.4+rise
                for i in range(round(d/.68)):
                    y0=-d*.5+i*.68
                    b.beam((s*(w*.5+.22),y0,3.43),(0,y0,z+.032),.066,'829099')
            b.box(0,0,3.21+rise,1.01,d+.37,.72,IRON)
            for s in [-1,1]:
                with b.at(.53*s,0,pi*.5*s):
                    b.window(0,-.01,3.36+rise,d-.42,.47,IRON,round(d/1.6),1,False,'91b5b6')
            with b.at(0,-d*.5):
                b.window(-.36,-.01,.17,w-2.12,2.58,IRON,6,2,False,'334f49')
                b.box(0,-.22,2.71,w,.38,.67,timber,TIMBER)
                for j in range(round((rise+.66)/.164)):
                    h=2.82+j*.164
                    a=w*max(.1,min(1,(3.44+rise-h)/rise))
                    b.box(0,-.262,h,a,.38,.088,'765941')
                b.box(0,-.59,3.86,2.06,.26,.87,'493e36')
                b.front(0,-.735,4.25,1.47,.13,'eee3cf')
                b.door(1.94,-.12,.05,1.54,2.55,'404d40')
    gable(-7.51,-4.86,9.64,12.11,3.71)
    gable(2.46,-4.8,10.08,12.07,3.82)
    gable(11.97,-7.1,8.76,31.76,2.56)
    gable(-2.93,16.66,10.36,14.17,3.46)
    b.post(4.01,22.42,-.64,4.01,4.82,sage,14)
    b.post(4.01,22.42,4.12,4.29,1.76,metal,14,0)
    for i in range(5):
        with b.at(4.01,22.42,i*.449+pi*.5):
            b.window(0,-3.93,.44,1.63,2.91,IRON,2,2,False)
    for j in [-1,1]:
        with b.at(11.97+j*4.39,-7.1,j*pi/2):
            for i in range(-4,5):b.window(3.32*i,-.01,.51,3.21,2.18,IRON,3,1,False)
    for x in [-6.42,2.13]:
        bench(b,x,-14.34)
        b.post(x,-14.34,0,.061,2.71,WOOD)
        b.post(x,-14.34,2.54,2.33,.68,'ae804d',8,.08)
    b.box(-16.42,-9.63,.96,3.92,.37,1.26,CREAM)
    for a in [-1,1]:b.post(-16.42+a*1.64,-9.63,-.78,.123,1.91,IRON)
def pergola(b):
    for x in [-5.2,0,5.2]:
        for y in [-2.47,2.47]:b.box(x,y,-.24,.15,.15,3.37,IRON)
        b.box(x,0,3.12,.23,5.35,.21,IRON)
    b.box(0,0,3.17,10.41,5.06,.12,'d9d6c4')
    for y in [-2.52,2.52]:b.box(0,y,3.07,10.55,.18,.21,IRON)
def coronation(b):
    b.box(0,0,-.81,13.21,26.63,4.17,'be8055',BRICK)
    b.hip(0,0,3.36,13.21,26.63,2.88,'58605e',0,'b07b57',tex=SLATE)
    for s in [-1,1]:
        with b.at(s*6.61,0,s*pi/2):
            for i in range(7):b.window((i-3)*3.36,-.01,1.42,2.75,1.46,IRON,3,1)
    b.box(-4.59,-13.19,-.51,5.21,4.03,3.43,BUFF,BRICK)
    b.door(-4.44,-15.22,0,2.56,2.38,TEAL)

def parade(b,length,depth,bays,arcade=False):
    w=length/bays
    h=8.38 if arcade else 10.58
    wall='bd9159' if arcade else 'b78153'
    b.box(0,.79,-.86,length,depth-1.58,h+.86,wall,BRICK,top='777269')
    b.box(0,-depth/2+.6,3.46,length,3.96,h-3.46,wall,BRICK,base=True)
    b.box(0,0,h-.24,length+.42,depth+2.94,.41,'aca696',top='77736f')
    for s in [-1,1]:b.box(0,(depth/2+1.26)*s,h+.11,length+.28,.24,.35,CREAM)
    for i in range(bays):
        with b.at((i+.5)*w-length/2,-depth*.5):
            accent=b.rand.choice(['8b4340','477367','303f50','776453','923f27','eae2d2','254956'])
            b.box(0,1.47,2.81,w-.25,.48,.71,accent)
            b.front(0,1.21,3.07,w*.53,.18,CREAM if accent!='eae2d2' else DARK)
            b.window(-.64,1.56,.23,w-1.82,2.49,IRON,3,1,False,'34555a')
            b.door(w*.5-.85,1.48,0,1.18,2.62,accent)
            if arcade:
                b.box(-w/2,-1.01,-.64,.78,1.03,h-.15,wall,BRICK)
                b.box(-w/2,.1,3.18,.45,3.68,.37,'ece2d4')
                b.box(w*.32,.81,2.41,.16,1.46,.61,accent)
                b.window(0,-1.39,4.22,w-1.36,2.23,CREAM,4,2,False)
            else:
                b.box(-w/2,1.23,-.76,.39,.8,4.17,wall,BRICK)
                b.front(0,-1.395,4.07,w*.71,5.95,'75564b',TIMBER)
                for j in range(2):b.window(0,-1.44,4.49+3.31*j,w*.69,1.84,CREAM,3,2,False)
            if i%2:
                b.box(0,depth*.56,h+.11,3.74,2.42,.98,'a4a195')
                b.post(-.53,depth*.56,h+1.12,.76,.11,'555550',10)
            if i%3==0:b.box(1.35,depth*.85,h+.12,1.03,1.73,.66,'858174')
    b.box(0,-depth*.5+1,-.62,length,6.4,.64,'aba28f')

def market(b):
    for i in range(4):
        with b.at((i%2-.5)*5.01,(i//2-.5)*4.66):
            for x,y in rectangle(0,0,4.56,4.2):b.post(x,y,-.23,.048,2.84,IRON,6)
            for j in range(4):
                with b.at(0,0,pi*.5*j):
                    for k in range(17):
                        color='31675e' if k%2==0 else 'f3ecda'
                        x0=(k/17-.5)*4.69
                        x1=((k+1)/17-.5)*4.69
                        b.front((x0+x1)*.5,-2.345,2.34,x1-x0,.42,color)
                        b.face([(x0,-2.345,2.76),(x1,-2.345,2.76),(0,0,4.18)],color)
            b.box(0,-1.72,-.27,4.17,.86,1.21,'3d6b4d')
            for j in range(5):
                b.box((j-2)*.82,-1.72,.93,.78,.81,.21,BUFF)
                b.box((j-2)*.82,-1.72,1.13,.65,.63,.18,b.rand.choice(['8eab52','d9ab44','c95a39','a7b976']))
def clock(b):
    metal='353735'
    b.post(0,0,-.77,.34,1.49,metal,10,.21)
    b.post(0,0,.69,.165,6.94,metal,12,.12)
    b.box(0,0,7.33,1.49,1.49,1.51,metal)
    b.hip(0,0,8.9,1.49,1.49,.62,'716858',over=.04)
    for side in range(4):
        with b.at(0,0,side*pi*.5):
            b.front(0,-.757,7.39,1.37,1.38,WHITE)
            for i in range(12):
                t=i*pi/6
                b.front(.57*sin(t),-.773,8.02+.55*cos(t),.06,.101,IRON)
            b.beam((0,-.79,8.09),(.51,-.79,8.01),.044,metal)
            b.beam((0,-.79,8.09),(-.24,-.79,8.37),.075,metal)
def old_church(b):
    block(b,-2,0,9.42,22.77,4.81,3.48,'654e47','bd8563',False)
    block(b,8.1,5.28,10.81,10.25,5.54,3.21)
    b.window(-2,-11.4,1.42,3.36,2.79,CREAM,3,3)
    for s in [-1,1]:
        with b.at(s*4.71-2,0,s*pi/2):
            for j in range(5):b.window(4.32*(j-2),0,1.1,1.78,2.93,CREAM,2,3)
    b.door(8.3,.14,.1,1.57,2.62,WOOD)
