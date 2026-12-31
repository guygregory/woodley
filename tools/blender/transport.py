"""Bridge supports and lineside objects. Local X follows the line of travel."""
from masonry import *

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
