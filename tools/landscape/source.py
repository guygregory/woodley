"""Acquire the three EA products and a dated OSM extract. Never publish the raw cache."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import osmium as osm
from pyproj import Transformer
import rasterio
from rasterio.transform import from_origin
import requests
from shapely.geometry import Polygon, LineString, box, mapping

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / '.terrain-cache'
PBF_URL = ('https://download.geofabrik.de/europe/united-kingdom/england/berkshire/'
           'berkshire-261229.osm.pbf')
PBF_SHA = '1ac568724793c7f886e98cf6019f1c146116b788a7b35dc1f79499ea684a1b8c'
ITEMS = {'dtm':'f9c4694d7d5140638536c4afe4119e6d',
         'fz_dsm':'5b0eefaf165d46699a2e844c4d074971',
         'lz_dsm':'5a412eedf4604138aeb82a0fced552ce'}
# Working coordinates are easting minus 476000 and northing minus 172000, in metres.
FRAME = box(-800, -1200, 2400, 2000)
GEO = Transformer.from_crs(27700, 4326, always_xy=True)
BNG = Transformer.from_crs(4326, 27700, always_xy=True)
W, S = GEO.transform(474900, 170500)
E, N = GEO.transform(478700, 174300)
RETAIN = {'name','ref','layer','bridge','junction','service','surface','building:levels',
          'height','width','lanes','sport','area','water','tunnel','amenity','leisure',
          'building','highway','natural','landuse','railway','waterway'}
WANTED = {'leisure','building','highway','natural','landuse','railway','waterway','amenity'}

def download(url, path):
    if not path.exists():
        req = requests.get(url, timeout=180)
        req.raise_for_status()
        path.write_bytes(req.content)
    return path

def laser(product):
    path = CACHE / (product+'.tif')
    if path.exists():
        return
    url = ('https://utility.arcgis.com/usrsvcs/servers/'+ITEMS[product]+
           '/rest/services/LIDAR/LIDAR_Composite_1m_'+product.upper()+'/ImageServer/exportImage?')
    n = 1 if product == 'dtm' else 2
    h, w = 3600//n, 3400//n
    urls, rows = [], []
    for j in range(n):
        row = []
        for i in range(n):
            x, y = 475100 + w*i, 174200 - h*j
            u = (url+f'bbox={x},{y-h},{x+w},{y}&bboxSR=27700&size={w},{h}&imageSR=27700'
                 '&format=tiff&pixelType=F32&interpolation=RSP_NearestNeighbor&compression=LZ77&f=image')
            urls.append(u)
            piece = download(u, CACHE / f'{product}-{i}{j}.tif')
            with rasterio.open(piece) as im:
                assert im.width == w and im.height == h
                row.append(im.read(1))
        rows.append(row)
    z = np.block(rows)
    with rasterio.open(path, 'w', driver='GTiff', width=3400, height=3600, crs='EPSG:27700',
                       transform=from_origin(475100,174200,1,1), dtype=z.dtype,
                       count=1, compress='LZW') as d:
        d.write(z, 1)
    path.with_suffix('.urls').write_text('\n'.join(urls))

def inside(p):
    k = p.location
    return k.valid() and W < k.lon < E and S < k.lat < N

def points(nodes):
    x, y = zip(*[(p.lon,p.lat) for p in nodes if p.location.valid()])
    a, b = BNG.transform(x, y)
    return [(round(s-476000,3),round(t-172000,3)) for s,t in zip(a,b)]

def features(path):
    stream = osm.FileProcessor(str(path)).with_areas()
    print('OSM timestamp',stream.header.get('osmosis_replication_timestamp'))
    for k in stream:
        if k.is_way():
            if len(k.nodes)<2 or not (inside(k.nodes[0]) or inside(k.nodes[-1]) or
                                      len(k.nodes)>4 and inside(k.nodes[len(k.nodes)//2])):
                continue
            t = {i.k:i.v for i in k.tags if i.k in RETAIN}
            if not WANTED.intersection(t):
                continue
            pts = points(k.nodes)
            if len(pts)<2:
                continue
            closed = k.is_closed() and len(pts)>3 and ('highway' not in t and 'railway' not in t
                                                     or t.get('area')=='yes')
            g = Polygon(pts) if closed else LineString(pts)
            if g.is_valid and FRAME.intersects(g):
                yield k.id, t, g
        elif k.is_area() and not k.from_way():
            t = {i.k:i.v for i in k.tags if i.k in RETAIN}
            if not WANTED.intersection(t):
                continue
            for ring in k.outer_rings():
                if not any(inside(p) for p in ring):
                    continue
                g = Polygon(points(ring),[points(h) for h in k.inner_rings(ring)])
                if g.is_valid and FRAME.intersects(g):
                    yield -k.orig_id(), t, g

if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--extract', type=Path, help='Local .osm.pbf from Geofabrik if the archive has rotated')
    args = parser.parse_args()
    CACHE.mkdir(exist_ok=True)
    for product in ITEMS:
        laser(product)
    pbf = args.extract or download(PBF_URL,CACHE / 'berkshire.osm.pbf')
    if hashlib.sha256(pbf.read_bytes()).hexdigest() != PBF_SHA:
        if not args.extract:
            raise RuntimeError('Unexpected extract, check source date')
        print('New extract. Recheck mapped changes and the dates in the credits.')
    with open(CACHE/'vectors.jsonl','w') as f:
        for i,t,g in features(pbf):
            print(json.dumps([i,t,mapping(g)], separators=(',',':')), file=f)
