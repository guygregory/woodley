"""Fit oriented building envelopes, land cover, routes and plausible tree crowns.

No address tags, individual people, tenancy data or school interiors are used.
The coordinate encoding and attribution are in map/data/README.md.
"""
from collections import Counter
import json
import math
from math import hypot, atan2, cos, sin

import numpy as np
import rasterio
from rasterio import features
from rasterio.transform import from_origin
from scipy import ndimage as nd
from shapely import STRtree, contains_xy
from shapely.geometry import shape, box, Point, LineString

from source import CACHE, FRAME, ROOT
from phases import way, built
import terrain

ROAD_WIDTH={'primary':8.1,'primary_link':6,'secondary':7,'tertiary':6.5,
            'tertiary_link':6,'unclassified':5,'residential':5.2,'living_street':4.8,
            'pedestrian':6,'motorway':11,'motorway_link':6,'service':3.3,'cycleway':2.2,
            'steps':1.3,'footway':1.45,'path':1.3,'bridleway':2.2,'track':3}
def read(filename):
    with rasterio.open(CACHE/(filename+'.tif')) as im:
        assert im.shape==(3600,3400) and im.crs.to_epsg()==27700
        return im.read(1)

def r(v):
    return round(float(v),1)
def flat(g):
    return [r(x) for pt in g.coords for x in pt]
def parts(g,kind):
    if g.is_empty:return
    if g.geom_type==kind:yield g
    elif hasattr(g,'geoms'):
        for s in g.geoms:yield from parts(s,kind)

def routes(lines):
    result=[]
    for i,t,g in lines:
        hw=t.get('highway')
        if hw in ROAD_WIDTH:
            w=ROAD_WIDTH[hw]
            if hw=='primary' and t.get('ref')=='A3290':
                w=10.7 if i in [32880819,32880822,32880823,85444279,66789138] else 7
            if t.get('service')=='parking_aisle':w=4.5
            if hw in ('service','cycleway','steps','footway','path','track','bridleway'):kind='path' if w<3 else 'service'
            elif hw=='pedestrian':kind='plaza'
            elif hw in ('residential','living_street','unclassified'):kind='street'
            elif hw in ('motorway','motorway_link','primary','primary_link'):kind='main'
            else:kind='lane'
            if i in (443663101,443663102,1033061299):continue # bespoke bridge
        elif t.get('railway')=='rail':
            kind,w='rail',3.65
        elif t.get('waterway') in ('river','stream','ditch','drain'):
            kind='river' if t['waterway']=='river' else 'stream'
            w=18 if kind=='river' else 2.3
            if t.get('tunnel'):continue
        else:continue
        for part in parts(g.intersection(FRAME),'LineString'):
            x,y=part.centroid.coords[0]
            start=1820 if kind in ('river','stream') else way(i,t,x,y)
            if start>2026:continue
            if kind=='stream' and t['waterway'] in ('ditch','drain'):start=max(start,1959)
            # Historic realignments represented by digitised alternatives.
            if kind=='river' and i==552601634:start=1974
            if i in (32554612,2972896,153237962,1051117635):start=1995
            p=part.simplify(.22 if w>=3 else .45)
            if i==31671357:
                from shapely.ops import substring
                j=p.project(Point(777,9))
                for a,b,date in [(0,j,1965),(j,p.length,1967)]:
                    result.append(['street',date,0,w,i,flat(substring(p,a,b))])
                continue
            flag=1 if t.get('bridge') else 0
            if t.get('junction')=='roundabout':flag=2
            result.append([kind,start,flag,w,i,flat(p)])
    return sorted(result,key=lambda v:v[1])

def areas(polygons):
    result=[]
    for i,t,g in polygons:
        x,y=g.centroid.coords[0]
        if 'building' in t or g.area<15:continue
        d=1959
        nat=t.get('natural')
        use=t.get('landuse')
        if nat=='water':
            kind='lake'
            if i in (-1343600,-1577846):d=1820
            elif i==82658109:d=1987
            elif i==82658088:d=1967
            elif i==57888741:d=1995
            else:d=1979
        elif nat in ('wood','scrub','heath') or use=='forest':
            kind='wood'
            if x>910:d=1979
            elif x<160:d=1820
        elif t.get('amenity')=='parking':
            kind='parking'
            d=1997 if x<800 and y<-350 else 2015 if y<-325 and x<1175 else 1987
            if 36<x<293 and 1010<y<1330:d=1974
            if 510<x<600 and 428<y<491:d=1956
            if 490<x<575 and -490<y< -369:d=1967
        elif t.get('leisure')=='pitch':
            kind='pitch'
        elif t.get('leisure') in ('park','playground','recreation_ground') or use in ('grass','recreation_ground','meadow','allotments'):
            kind='park'
            d=1920 if 0<x<415 and y>1340 else 1967
        elif t.get('amenity')=='school':
            kind='school'
            if i==109354920:continue
            if y>1400 or x<20:d=1967
        elif use in ('industrial','commercial','retail'):
            kind='retail'
            d=1959 if y>1025 and x>708 else 1974 if y>1030 else 1990
        else:continue
        for a in parts(g.intersection(FRAME),'Polygon'):
            a=a.simplify(.65,preserve_topology=True)
            if a.area>12:result.append([kind,d,flat(a.exterior),*[flat(h) for h in a.interiors]])
    return result

def envelopes(buildings,lines,high):
    roads=[(i,t,g) for i,t,g in lines if t.get('highway') in ROAD_WIDTH and
           ROAD_WIDTH[t['highway']]>=4.5 and t.get('highway') not in ('motorway','motorway_link')]
    tree=STRtree([g for _,_,g in roads])
    stages=[way(i,t,*g.centroid.coords[0]) for i,t,g in roads]
    homes=[]
    for i,t,g in buildings:
        if g.area<9 or not FRAME.contains(g.centroid):continue
        rect=g.minimum_rotated_rectangle
        if rect.area<1:continue
        x,y=rect.centroid.coords[0]
        key=tree.nearest(rect.centroid)
        _,attrs,near=roads[key]
        ref=near.interpolate(near.project(rect.centroid))
        dx,dy=ref.x-x,ref.y-y
        dist=hypot(dx,dy)
        if dist<=.01:continue
        # Choose the façade whose outward normal points most nearly to the road.
        cs=list(rect.exterior.coords)
        edges=[(b[0]-a[0],b[1]-a[1]) for a,b in zip(cs,cs[1:])]
        if g.area<122 and max(map(lambda p:hypot(*p),edges))>9:
            short=min(hypot(*p) for p in edges)
            if short<5.97 and t.get('building') not in ('garages','garage'):
                edges=[p for p in edges if hypot(*p)<short+.2]
        u,v=max(edges,key=lambda p:(p[1]*dx-p[0]*dy)/hypot(*p))
        w=hypot(u,v)
        depth=rect.area/w
        angle=atan2(v,u)
        start=built(i,t,x,y,attrs.get('name',''),angle)
        if start is None:continue
        if not (575<x<712 or 708<x<989 and -80<y<520 or 490<x<595 and -472<y< -366):
            start=max(start,stages[key])
        x0,y0,x1,y1=g.bounds
        rows=slice(max(0,int(2200-y1)),min(3600,int(2200-y0)+1))
        cols=slice(max(0,int(x0+900)),min(3400,int(x1+900)+1))
        a=high[rows,cols]
        xx=(np.arange(cols.start,cols.stop)-899.5)[None,:]
        yy=(2199.5-np.arange(rows.start,rows.stop))[:,None]
        vals=a[contains_xy(g,xx,yy)]
        h=float(np.percentile(vals,88)) if vals.size>5 else 0
        tag=t.get('building')
        cat='home'
        if min(w,depth)<3.2 or g.area<32 or tag in ('garage','garages','hut') or 1.7<h<3.7 and g.area<55:
            cat='shed'
        if g.area>252 or tag in ('school','industrial','commercial','retail','college','office','apartments','church','hospital','data_center'):
            cat='block'
        if 570<x<830 and -540<y<-405 and g.area>1000:start=1997
        if 863<x<1045 and -540<y<-410 and g.area>290:start=2015
        if 717<x<889 and 800<y<855:start=2014
        if cat=='shed':
            if not 1.9<h<4.5:h=2.7
            start=max(1959,start)
        elif cat=='home':
            if not 3.5<h<11.75:h=7.45
            if h<=5.65:cat='low'
            elif w<6.3:cat='row'
            elif w>10.25:cat='pair'
        elif not 2.4<h<28:h=8
        porch=max(0,min(21,dist-depth/2-ROAD_WIDTH[attrs['highway']]/2))
        data=[r(x),r(y),r(w),r(depth),round(angle,4),r(h),start,cat,r(porch)]
        if cat=='block':data.append(flat(g.simplify(.4).exterior))
        homes.append(data)
    return homes

def crowns(buildings,lines,hf):
    # Match a local peak to a crown only away from a roof / vehicle / deck.
    tf=from_origin(475100-476000,174200-172000,1,1)
    built=[(g,1) for _,_,g in buildings]
    built+=[(g.buffer(ROAD_WIDTH[t['highway']]*.58),1) for i,t,g in lines
            if t.get('highway') in ROAD_WIDTH and ROAD_WIDTH[t['highway']]>3]
    built+=[(g.buffer(2.25),1) for i,t,g in lines if t.get('railway')=='rail']
    mask=features.rasterize(built,out_shape=hf.shape,transform=tf,all_touched=True,dtype='uint8')
    keep=nd.maximum_filter(mask,5)==0
    z=nd.gaussian_filter(np.clip(hf,0,29)*keep,1.45)
    peak=(z==nd.maximum_filter(z,9))&(z>3)&keep
    result=[]
    for a,b in np.column_stack(np.where(peak)):
        x,y=int(b)-899.5,2199.5-int(a)
        if not -800<x<2400 or not -1200<y<2000: continue
        if 731<x<844 and 746<y<804:continue
        if 510<x<564 and -455<y< -407:continue
        if 758<x<838 and -31<y<128 and z[a,b]<9:continue
        h=min(24,max(4,float(z[a,b]+1.35)))
        # Restrict the spread in back gardens.
        radius=min(8.6,h*(.26+(.13*((int(a)*17+int(b)*71)%61)/60)))
        result.append([x,y,r(h),r(radius)])
    return result

def save(name, data):
    raw=json.dumps(data,ensure_ascii=False,allow_nan=False,separators=(',',':')).encode()
    terrain.packed(name+'.json.gz',raw)
    print(name,len(data),len(raw),'bytes')

if __name__=='__main__':
    base=read('dtm')
    rows=[(i,t,shape(g)) for i,t,g in map(json.loads,(CACHE/'vectors.jsonl').read_text().splitlines())]
    shapes=[r for r in rows if r[2].geom_type=='Polygon']
    lines=[r for r in rows if r[2].geom_type=='LineString']
    buildings=[r for r in shapes if 'building' in r[1]]
    terrain.build(base,lines)
    save('lines',routes(lines))
    save('areas',areas(shapes))
    save('buildings',envelopes(buildings,lines,read('lz_dsm')-base))
    save('trees',crowns(buildings,lines,read('fz_dsm')-base))
