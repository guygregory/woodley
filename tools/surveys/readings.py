"""Recover the grid samples from a local cache of unmodified IIIF line samples.

The source regions in the checked-in controls are in pixels of the full scan.
A horizontal transect samples easting rulings and vice versa. Supply the
folder with those narrow JPEG responses to audit the extraction. No image
files are generated, tiled together or shipped by this tool.
"""
import argparse
import hashlib
from pathlib import Path
import numpy as np
from scipy.signal import find_peaks
from scipy.ndimage import gaussian_filter1d
from PIL import Image
from register import ROOT,HERE,read,write

def profile(file,axis,rect):
    left,top,width,height=rect
    image=Image.open(file)
    assert image.size==(width,height)
    values=np.asarray(image)[:,:,1].astype(float)
    if axis=='y':
        values=values.T
        left,top,width,height=top,left,height,width
    smooth=gaussian_filter1d(values,1.01,axis=1)
    # A ruling is darker than the paper on both sides. Prefer ink that
    # persists across most scan lines to reject letters and road edges.
    sides=np.minimum(np.roll(smooth,6,axis=1),np.roll(smooth,-6,axis=1))
    contrast=np.minimum(sides-smooth,70)
    a,b=np.percentile(contrast,[40,68],axis=0)
    return .25*a+.75*b,left,top+height/2

def candidates(signal,start,n):
    expected=start+155+np.arange(n+1)*(len(signal)-310)/n
    peaks,_=find_peaks(signal,height=3.65,distance=3)
    points=[]
    for i,v in enumerate(expected):
        choices=peaks[np.abs(peaks+start-v)<62]
        if i==0:choices=choices[(choices+start)>v-9]
        if i==n:choices=choices[(choices+start)<v+9]
        good=sorted(choices,key=lambda j:signal[j],reverse=True)[:9]
        def centre(j):
            w=signal[j-1:j+2].clip(min=.01)
            return round(float(j+start+.5+(w[2]-w[0])/w.sum()),2)
        points.append([(centre(j),round(float(signal[j]),1)) for j in good])
    return points,expected

def choose(signal,start,n,nominal):
    # Treat each transect independently, including every held-out one.
    points,expected=candidates(signal,start,n)
    grid=[(i,v,f) for i,vs in enumerate(points) for v,f in vs if f>6.]
    scores=[]
    def nearest(origin,pitch,tolerance):
        out=[]
        for i,vs in enumerate(points):
            if not vs:continue
            v,f=min(vs,key=lambda pt:abs(pt[0]-pitch*i-origin))
            distance=abs(v-i*pitch-origin)
            if distance<tolerance and f>6.:
                out.append((i,v,f,distance))
        return out
    for i,u,_ in grid:
        for j,v,_ in grid:
            if j-i<(n+2)//3:continue
            step=(v-u)/(j-i)
            origin=u-i*step
            if abs(step/nominal-1)>.016 or abs(origin-expected[0])>44:continue
            test=nearest(origin,step,3.8)
            score=sum(1.-.22*(d/3.8)**2+.27*min(f/28,1) for _,_,f,d in test)
            scores.append((score-abs(step/nominal-1)*9-abs(origin-expected[0])*.001,test))
    _,best=max(scores)
    for tol in (3.8,3.3,3.3):
        step,origin=np.polyfit([q[0] for q in best],[q[1] for q in best],1)
        best=nearest(origin,step,tol)
    return [[i,v] for i,v,_,_ in best]

def measure(code,axis,rect,file):
    double=code in ('M14','M18')
    n=(20 if axis=='x' else 10) if double else 5
    signal,start,cross=profile(file,axis,rect)
    points=choose(signal,start,n,629.9 if double else 1259.8)
    return {'region_px':rect,'sha256':hashlib.sha256(file.read_bytes()).hexdigest(),
            'cross':cross,'lines':points}

def source_url(item,rect):
    stem=item['download'].rsplit('/',4)[0]
    return stem+'/'+','.join(map(str,rect))+'/full/0/default.jpg'

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('folder',type=Path)
    args=parser.parse_args()
    sheets={a['source']:a for a in read(ROOT/'research/data/maps.json')}
    profiles=read(HERE/'controls.json')
    for code,row in profiles.items():
        for axis in ['x','y']:
            for i,sample in enumerate(row[axis]):
                name=code+axis+str(i)+'.jpg'
                src=args.folder/name
                if not src.exists():
                    print(name,source_url(sheets[code],sample['region_px']))
                else:
                    assert sample==measure(code,axis,sample['region_px'],src),name
                    print('Verified',name)

if __name__=='__main__':
    main()
