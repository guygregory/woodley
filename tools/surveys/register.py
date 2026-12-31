"""Fit national grid rulings to OS scans. No image files are written.

The readings and validation labels in map/surveys/controls.json make the
calibration reproducible offline. Hold out each centre transect throughout.
Only the annotated National Grid series is eligible.
"""
from pathlib import Path
import json
import math

ROOT=Path(__file__).resolve().parents[2]
HERE=ROOT/'map'/'surveys'
# Western easting, northern northing and width and height in 100 m units.
# Use the OS sheet names in the source register and the National Grid margins.
ORIGINS={
    'SU7671NE':(476500,172000,5,5),
    'SU7672SE':(476500,172500,5,5),
    'SU7672NE':(476500,173000,5,5),
    'SU7672NW':(476000,173000,5,5),
    'SU7572NE':(475500,173000,5,5),
    'SU7671SE':(476500,171500,5,5),
    'SU7673SW':(476000,173500,5,5),
    'SU7671NW':(476000,172000,5,5),
    'SU7672-SU7772':(476000,173000,20,10),
    'SU7671-SU7771':(476000,172000,20,10),
}
YEARS={8:1959,9:1959,10:1959,11:1965,12:1967,13:1967,14:1968,
       15:1974,16:1959,17:1974,18:1965,19:1959,20:1966,21:1974,
       23:1959,24:1965,25:1974,28:1959,29:1967,30:1959,31:1968}

def read(path):
    return json.loads(path.read_text(encoding='utf8'))

def write(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8')

def fit(t):
    """Fit u = pitch * column + shear * v + intercept, or its row counterpart.

    Each of the two training strips samples a constant ordinate. Fit a common
    slope with two separate intercepts, then use their difference for shear.
    """
    origins=[]
    numerator,denominator=0.,0.
    for profile in (t[0],t[2]):
        p=profile['lines']
        a=sum(i for i,v in p)/len(p)
        b=sum(v for i,v in p)/len(p)
        numerator+=sum((i-a)*(v-b) for i,v in p)
        denominator+=sum((i-a)**2 for i,v in p)
        origins.append((a,b,profile['cross']))
    pitch=numerator/denominator
    (i,u,y),(j,v,z)=origins
    shear=((v-j*pitch)-(u-i*pitch))/(z-y)
    offset=u-i*pitch-shear*y
    return [round(q,9) for q in (pitch,shear,offset)]

def residuals(t,fn):
    step,b,c=fn
    return [(v-b*t['cross']-c-i*step)*100/step for i,v in t['lines']]

def solve(controls):
    sources={s['id']:s for s in read(ROOT/'research/data/sources.json')}
    result={}
    for source,row in sorted(controls.items()):
        s=sources[source]
        code=s['title'].split(' ')[0]
        east,north,w,h=ORIGINS[code]
        err,fit_count=[],0
        pair=[]
        for axis,n in (('x',w),('y',h)):
            samples=row[axis]
            for t in samples:
                indices=[i for i,p in t['lines']]
                assert len(indices)>=3 and indices==sorted(set(indices))
                assert indices[0]>=0 and indices[-1]<=n
                assert indices[-1]-indices[0]>=n*.5
            fn=fit(samples)
            assert abs(fn[0]/(1259.8 if w==5 else 629.9)-1)<.02
            fit_count+=sum(len(samples[idx]['lines']) for idx in [0,2])
            err+=residuals(samples[1],fn)
            pair.append(fn)
        worst=max(map(abs,err))
        rms=math.sqrt(sum(e*e for e in err)/len(err))
        if worst>1.6 or rms>.8:
            raise ValueError(f'Review {source} before offering overlays')
        result[source]={'grid':code,'origin':[east,north],'year':YEARS[int(source[1:])],
            'x':pair[0],'y':pair[1],'fit':fit_count,'checks':len(err),
            'rms_m':round(rms,3),'max_m':round(worst,3)}
    return result

def location(sheet,u,v):
    a,b,c=sheet['x']
    d,e,f=sheet['y']
    return sheet['origin'][0]+100*(u-b*v-c)/a,sheet['origin'][1]-100*(v-e*u-f)/d

def check_frames(sheets):
    reg={a['id']:a for a in read(ROOT/'research/data/maps.json')}
    measured=read(ROOT/'research/data/measurements.json')['frames']
    for frame in measured:
        a=reg[frame['asset']]
        s=sheets[a['source']]
        x,y,w,h=a['region_px']
        nx,ny=frame['size_px']
        for point in frame['points']:
            u,v=point['px']
            at=location(s,x+w*u/nx,y+h*v/ny)
            delta=math.dist(at,point['approx_en_m'])
            # Earlier manual observations were rounded independently to 5 m.
            assert delta<6,(frame['asset'],delta,at)
            print(frame['asset'],point['feature'],*[round(q,1) for q in at],round(delta,1))

if __name__=='__main__':
    sheets=solve(read(HERE/'controls.json'))
    assert len(sheets)==len(YEARS)
    check_frames(sheets)
    write(HERE/'sheets.json',sheets)
    print(len(sheets),'sheets',sum(q['fit'] for q in sheets.values()),'fit readings',
          sum(q['checks'] for q in sheets.values()),'checks')
