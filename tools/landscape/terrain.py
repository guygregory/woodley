"""Make graded relief and legacy relief at 3.125 m sample intervals.

For eras without measured heights we interpolate across known modern cuts
and embankments. These are visibly marked estimates in the web reader.
"""
import gzip
from pathlib import Path

import numpy as np
from scipy import ndimage as nd
from shapely.geometry import LineString
from rasterio import features
from rasterio.transform import from_origin

from source import ROOT

PITCH=3.125
COUNT=1025
OUTPUT=ROOT/'map/data'

def packed(name, payload):
    with open(OUTPUT/name,'wb') as dest:
        with gzip.GzipFile(fileobj=dest,mode='wb',filename='',compresslevel=8,mtime=0) as stream:
            stream.write(payload)

def build(base, lines):
    e,n=np.meshgrid(np.arange(COUNT)*PITCH-800,2000-np.arange(COUNT)*PITCH)
    modern=nd.map_coordinates(nd.gaussian_filter(base,1.05),[2199.5-n,899.5+e],order=1)-35
    transform=from_origin(-800-PITCH/2,2000+PITCH/2,PITCH,PITCH)
    def mask(geometries):
        return features.rasterize([(g,1) for g in geometries],transform=transform,
                                  out_shape=modern.shape,all_touched=True,dtype='uint8')>0
    rail=mask([g.buffer(9) for _,t,g in lines if t.get('railway')=='rail'])
    motorway=mask([g.buffer(29) for _,t,g in lines if t.get('ref') in ('A3290','A329(M)')
                   or t.get('name') in ('Bader Way','The Bader Way','Showcase Roundabout',
                                         'Lower Earley Way North','Wharfedale Road')])
    later=mask([g.buffer(16) for _,t,g in lines if t.get('name') in ('Bader Way','The Bader Way')
                or t.get('name')=='Lower Earley Way North' and g.centroid.y<-630])
    later|=(e>787)&(e<1160)&(n>-472)&(n< -340)
    fluvial=(e>582)&(n< -165)&(e<2340)&(n>-750)
    exclude=motorway|rail|((n<64)&(e>977)&(e<1559)&(n> -190))
    known=(~exclude).astype('f4')
    def blur(a,metres):
        return nd.gaussian_filter(a,metres/PITCH)
    def fill(a,k,m):
        return blur(a*k,m)/np.maximum(blur(k,m),0.000001)
    old=fill(modern,known,34)
    old[fluvial]=np.minimum(old[fluvial],4.05)
    # Let the older ground meet the surveyed bridge approaches.
    for x,y,w,h in [(545,-472,47,34),(550,-440,36,46)]:
        weight=np.maximum(0,1-((e-x)/w)**2-((n-y)/h)**2)
        old=weight*modern+(1-weight)*old
    # A heightened strip only appears with the railway. Reinstate the
    # embankment across the cut subsequently made for the slip roads.
    near_rail=nd.distance_transform_edt(~rail)*PITCH
    raillow=np.clip(1-(near_rail-2)/10,0,1)
    track=old+raillow*(modern-old)
    for x,y,z,r in [(636,-361,2.6,28),(562,-340,6.7,16)]:
        a=np.clip((r+5-np.hypot(e-x,n-y))/7,0,1)
        track=np.minimum(track,track+(z-track)*a)
    cut=(e>752)&(e<855)&(abs(n+414+.315*(e-802))<30)
    grade=old+(10.27-old)*raillow
    track[cut]=grade[cut]
    # Before Bader Way, retain the A329 bridge and the mainline carriageways.
    later&=~rail
    later&=~((n<-156)&(n>-335)&(e>930))
    before_bader=modern+blur(later.astype('f4'),7)*(track-modern)
    # Small zones of change: settlement before motorway, later north bank.
    zone1=np.clip((n-18)/125,0,1)*np.clip((980-e)/130,0,1)
    zone2=np.clip((-n-435)/100,0,1)*np.clip((519-e)/95,0,1)
    settled=track+np.maximum(zone1,zone2)*(modern-track)
    # Never use post-gravel lake depths to imply early water bodies.
    for layer in (old,track,settled):
        eastern=(e>989)&(n>20)&(n<870)
        layer[eastern]=np.maximum(layer[eastern],3.0)
    # One absolute grid, four differences. 5 cm encoding is for smooth
    # shading, not a claim of historical or modern positional accuracy.
    seq=np.rint(np.stack([modern,before_bader,settled,track,old])*20).astype('<i2')
    diff=np.diff(seq,axis=0,prepend=np.zeros_like(seq[:1]))
    packed('relief.bin.gz',diff.tobytes())
    print('Relief',diff.shape,round(modern.min()+35,2),round(modern.max()+35,2),'m ODN')
