"""Static atlas checks. Python standard library and built-in Node modules only."""
import gzip
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parents[1]
def data(rel):
    return json.loads((ROOT/rel).read_text())

def models(name):
    payload=(ROOT/f'map/models/{name}.glb').read_bytes()
    magic,version,total,size,kind=struct.unpack_from('<4sIII4s',payload)
    assert (magic,version,total,kind)==(b'glTF',2,len(payload),b'JSON')
    doc=json.loads(payload[20:20+size])
    assert 'EXT_meshopt_compression' in doc['extensionsRequired']
    assert 'images' not in doc and all('uri' not in b for b in doc['buffers'])
    return {n['name'] for n in doc['nodes'] if n.get('name')}

def check():
    sys.path.insert(0,str(ROOT/'tools'/'surveys'))
    import register, county
    sheets=register.solve(data('map/surveys/controls.json'))
    assert sheets==data('map/surveys/sheets.json')
    assert sum(s['checks'] for s in sheets.values())==235
    print('Verified grid calibration of',len(sheets),'Ordnance Survey sheets')
    older=county.solve(data('map/surveys/anchors.json'),sheets)
    assert older==data('map/surveys/county.json')
    assert sum(s['fit'] for s in older.values())==49
    assert sum(s['checks'] for s in older.values())==36
    assert set(older).isdisjoint(sheets)
    assert set(older)|set(sheets)=={a['source'] for a in data('research/data/maps.json')}
    print('Verified landmark calibration of',len(older),'County Series sheets')
    details=data('map/surveys/details.json')['regions']
    assert len(details)>=6
    for r in details.values():
        u,v,w,h=r['region_px']
        width,height=r['size']
        assert r['source'] in older and r['url'].startswith('https://map-view.nls.uk/iiif/')
        assert re.fullmatch('[0-9a-f]{64}',r['sha256'])
        for m in r['readings']:
            x,y=m['px']
            assert 0<=x<width and 0<=y<height and m['mark']
            pos=register.location(older[r['source']],u+x*w/width,v+y*h/height)
            assert [round(a,1) for a in pos]==m['bng']
    print('Verified',sum(len(r['readings']) for r in details.values()),'supplementary farm and pit readings')
    assert (ROOT/'CNAME').read_text().strip()=='woodley.guygregory.com'
    assert (ROOT/'.nojekyll').exists()
    index=(ROOT/'index.html').read_text()
    assert 'rel="canonical" href="https://woodley.guygregory.com/"' in index
    assert 'location.protocol' in index
    for path in re.findall('(?:src|href)="([^"]+)"',index):
        if path.startswith('#') or urlsplit(path).scheme:continue
        assert (ROOT/path).is_file(),path
    for path in re.findall('src:url\\("([^"]+)"\\)',(ROOT/'map/style.css').read_text()):
        assert (ROOT/'map'/path).is_file()
    for p in data('research/data/places.json')['places']:
        payload=(ROOT/'map/assets'/(p['id']+'.webp')).read_bytes()
        assert payload[8:12]==b'WEBP',p['id']
    geo=ROOT/'map/data'
    assert len(gzip.decompress((geo/'relief.bin.gz').read_bytes()))==5*1025*1025*2
    counts={}
    for name,minimum in [('buildings',12000),('lines',3300),('areas',300),('trees',15000)]:
        with gzip.open(geo/(name+'.json.gz')) as fh:
            array=json.load(fh)
        counts[name]=len(array)
        assert len(array)>=minimum
        if name in ('lines','areas'):
            index=5 if name=='lines' else 2
            assert all(len(r[index])>=4 and len(r[index])%2==0 for r in array)
        else:
            assert all(-800<=r[0]<=2400 and -1200<=r[1]<=2000 and min(r[2:4])>0 for r in array)
    print('Geography',counts)
    lib=data('map/models/inventory.json')
    refs={s['id'] for s in data('research/data/sources.json')}
    addresses={x['id'] for x in data('research/data/places.json')['places']}
    assert lib['units']=='metres' and lib['origin']==[476800,172400,35]
    assert lib['offset']==[476000,172000]
    assert 83.5<lib['dimensions']['SeniorSchool'][0]<86
    assert len(lib['sites'])>=66
    for m in lib['sites']:
        assert m['refs'] and not set(m['refs'])-refs,m
        assert m['place'] in addresses and (not m['end'] or m['end']>m['start'])
        assert all(m['start']<=yr<(m['end'] or 2027) for yr in m['seen']),m
        assert m['model'] in lib['dimensions']
    sites,props=models('landmarks'),models('streets')
    assert sites=={m['model'] for m in lib['sites']},sites.symmetric_difference(m['model'] for m in lib['sites'])
    assert not sites.intersection(props)
    assert set(lib['dimensions'])==sites|props
    for name, minimum in [('Woodley',800000), ('Rivermead-1967',14_000_000), ('Woodley-1967',40_000_000),
                          ('School-2026',11_000_000), ('Loddon-2026',32_000_000)]:
        scene = ROOT/'models'/(name+'.blend')
        with scene.open('rb') as f:
            assert f.read(4) == bytes.fromhex('28 b5 2f fd')  # Blender with Zstandard
        assert minimum < scene.stat().st_size < 50*1024*1024
        if name!='Woodley':
            assert ('models/'+scene.name) in (ROOT/'map/src/panels.js').read_text()
    print('Four dated Blender downloads present')
    print(f'Blender library with {len(sites)} site models and {len(props)} reusable models')
    for f in ['THREE','FFLATE','MESHOPT']:
        assert 'Permission is hereby granted' in (ROOT/f'map/{f}-LICENSE.txt').read_text()
    subprocess.run(['node','tests/check.mjs'],cwd=ROOT,check=True)

if __name__=='__main__':
    check()
