"""Road usage, crossing positions and direction on the two A329 approaches.

Derived from the same dated OSM extract as the rest of the local data.
Coordinates are in the project's metre grid. The recorded nodes mark road
centrelines. They do not determine an individual pole position or its height.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path

import osmium as osm

from source import CACHE, PBF_SHA, ROOT, W, S, E, N, BNG, points

def region(x,y):
    if 656 < x < 881 and -721 < y < -512:
        return 'showcase'
    if 472 < x < 552 and -469 < y < -409:
        return 'bridge'
    return None

def data(path):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=PBF_SHA:
        raise ValueError('Expected the 29 December 2026 Berkshire extract')
    nodes={}
    stops=[]
    for n in osm.FileProcessor(str(path),osm.osm.NODE):
        tag=n.tags.get('highway')
        if tag not in ['bus_stop','crossing','traffic_signals']:
            continue
        if not (W<n.location.lon<E and S<n.location.lat<N):
            continue
        x,y=BNG.transform(n.location.lon,n.location.lat)
        x,y=round(x-476000,2),round(y-172000,2)
        if tag=='bus_stop' and n.tags.get('name')=='Loddon Bridge Roundabout':
            stops.append([n.id,x,y])
        if not region(x,y) or tag=='bus_stop':
            continue
        if tag=='crossing' and n.tags.get('crossing')!='traffic_signals':
            continue
        nodes[n.id]=(tag,n.tags.get('traffic_signals:direction')=='backward')
    roads={}
    for way in osm.FileProcessor(str(path)).with_locations().with_filter(osm.filter.EntityFilter(osm.osm.WAY)):
        if way.tags.get('highway') not in ['primary','secondary','primary_link','secondary_link','tertiary']:
            continue
        ring=way.tags.get('name')=='Showcase Roundabout'
        ids=[node.ref for node in way.nodes]
        if not ring and not any(i in nodes for i in ids):
            continue
        xy=points(way.nodes)
        assert len(xy)==len(ids)
        fixtures=[]
        for i,id_ in enumerate(ids):
            if id_ not in nodes:
                continue
            kind,back=nodes[id_]
            x,y=xy[i]
            (x0,y0),(x1,y1)=xy[max(0,i-1)],xy[min(len(xy)-1,i+1)]
            angle=math.atan2(y1-y0,x1-x0)+(math.pi if back else 0)
            fixtures.append([id_,kind,round(x,2),round(y,2),round(angle,5)])
        roads[way.id]=dict(lanes=int(way.tags.get('lanes','2')),
            oneway=ring or way.tags.get('oneway')=='yes',ring=ring,
            arrows=way.tags.get('turn:lanes',''),fixtures=fixtures)
    return dict(credit='© OpenStreetMap contributors · ODbL 1.0 · Geofabrik 2026-12-29',ways=roads,bus=stops)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--extract',type=Path,default=CACHE/'berkshire.osm.pbf')
    content=data(p.parse_args().extract)
    (ROOT/'map/data/junctions.json').write_text(json.dumps(content,ensure_ascii=False,indent=2)+'\n')
    print(len(content['ways']),'sections,',sum(len(a['fixtures']) for a in content['ways'].values()),
          'signal and crossing points,',len(content['bus']),'bus stops')
