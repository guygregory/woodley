"""Static atlas checks. Python standard library and built-in Node modules only."""
import hashlib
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

def check_views():
    views=data('research/data/scenes.json')
    sources={s['id']:s for s in data('research/data/sources.json')}
    media={a['id']:a for kind in ['photos','maps'] for a in data(f'research/data/{kind}.json')}
    pairs={p['id']:p['place'] for p in data('research/data/evidence.json')}
    addresses={p['id'] for p in data('research/data/places.json')['places']}
    assert {v['place'] for v in views}==addresses
    assert len({v['id'] for v in views})==len(views)>=33
    assert min(v['years'][0] for v in views)==1820 and max(v['years'][1] for v in views)==2027
    output=ROOT/'map/views'
    bundle=(ROOT/'map/woodley.js').read_text()
    expected=set()
    for v in views:
        key=v['id']
        assert re.fullmatch('[a-z][a-z0-9-]*',key)
        assert pairs[v['pair']]==v['place'],key
        assert all(pairs[k]==v['place'] for k in v.get('related',[])),key
        earlier,later=v['years']
        assert 1820<=earlier<later<=2027
        assert v['refs'] and all(sources[k]['url'].startswith(('https://','http://')) for k in v['refs']),key
        assert v['assets'] and all(media[k]['source'] in sources and label for k,label in v['assets']),key
        assert v['title'] and v['question'].endswith('?') and v['answer'] and v['detail'],key
        assert len(v['alt'])==2 and len(set(v['alt']))==2 and all(v['alt']),key
        # The camera belongs to the pair. A change of date cannot silently
        # change the projection, sun position or origin of one half.
        c=v['camera']
        assert set(c)<={'eye','look','fov','light','water','far'}
        assert len(c['eye'])==len(c['look'])==3 and c['eye']!=c['look']
        assert 20<=c['fov']<=110
        assert set(v.get('water',{}))<={str(y) for y in v['years'] if y==2007}
        x,y,span,heading,pitch=v['map']
        assert 5<=span<=4600 and 14<=pitch<=90 and 0<=heading<360
        assert (x-c['look'][0])**2+(y-c['look'][1])**2<(.5*span)**2,key
        hashes=set()
        for year in v['years']:
            path=output/f'{key}-{year}.webp'
            expected.add(path)
            raw=path.read_bytes()
            assert raw[0:4]==b'RIFF' and raw[8:12]==b'WEBP',path
            assert 8+int.from_bytes(raw[4:8],'little')==len(raw)
            if raw[12:16]==b'VP8X':
                size=tuple(int.from_bytes(raw[i:i+3],'little')+1 for i in [24,27])
            else:
                assert raw[12:16]==b'VP8 '
                size=struct.unpack_from('<HH',raw,26)
            assert size==(1485,900),path
            digest=hashlib.sha256(raw).hexdigest()[:12]
            hashes.add(digest)
            assert 'map/views/'+path.name in bundle and digest in bundle, 'Run npm run build for '+key
        assert len(hashes)==2,key
    assert expected==set(output.glob('*.webp')), 'Remove obsolete perspective pictures'
    print(f'{len(views)} fixed-camera comparisons, {len(expected)} pictures, {len(addresses)} places')


def check():
    sys.path.insert(0,str(ROOT/'tools'/'surveys'))
    import register, county
    sheets=register.solve(data('map/surveys/controls.json'))
    assert sheets==data('map/surveys/sheets.json')
    assert sum(s['checks'] for s in sheets.values())==283
    assert sum(s['fit'] for s in sheets.values())==559
    print('Verified grid calibration of',len(sheets),'Ordnance Survey sheets')
    older=county.solve(data('map/surveys/anchors.json'),sheets)
    assert older==data('map/surveys/county.json')
    assert sum(s['fit'] for s in older.values())==49
    assert sum(s['checks'] for s in older.values())==36
    assert set(older).isdisjoint(sheets)
    assert set(older)|set(sheets)=={a['source'] for a in data('research/data/maps.json')}
    print('Verified landmark calibration of',len(older),'County Series sheets')
    clues=data('map/surveys/clues.json')
    scans={m['id']:m for m in data('research/data/maps.json')}
    assert set(clues)==set(scans)=={p.stem for p in (ROOT/'map/surveys/clues').glob('*.jpg')}
    for key,c in clues.items():
        raw=(ROOT/'map/surveys/clues'/(key+'.jpg')).read_bytes()
        assert raw[:2]==b'\xff\xd8' and hashlib.sha256(raw).hexdigest()==c['sha256']
        scan=scans[key]
        old,new=scan['region_px'],c['region_px']
        assert c['download']==scan['download'].replace(','.join(map(str,old)),','.join(map(str,new)))
        assert c['source']==scan['source'] and 1820<=c['year']<=2027
        assert c['question'] and c['answer'] and len(c['answer'])<=105
        for start,length,a,b,u,r in zip(old[:2],old[2:],new[:2],new[2:],c['target'][:2],c['target'][2:]):
            assert start<=a and a+b<=start+length
            assert 0<r<100 and a<=start+length*(u-r)/300<start+length*(u+r)/300<=a+b,key
    print('Verified',len(clues),'questions, answer rings and closer NLS extracts')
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
        local=ROOT/urlsplit(path).path
        assert local.is_file(),path
        if local.name in ('style.css','woodley.js','opening.webp'):
            assert urlsplit(path).query=='v='+hashlib.sha256(local.read_bytes()).hexdigest()[:12], 'Run npm run build'
    for path in re.findall('src:url\\("([^"]+)"\\)',(ROOT/'map/style.css').read_text()):
        assert (ROOT/'map'/path).is_file()
    for p in data('research/data/places.json')['places']:
        payload=(ROOT/'map/assets'/(p['id']+'.webp')).read_bytes()
        assert payload[8:12]==b'WEBP',p['id']
    check_views()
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
        assert all(m['start']<=yr<(m['end'] or 2028) for yr in m['seen']),m
        assert m['model'] in lib['dimensions']
    sites,props=models('landmarks'),models('streets')
    assert sites=={m['model'] for m in lib['sites']},sites.symmetric_difference(m['model'] for m in lib['sites'])
    assert not sites.intersection(props)
    assert set(lib['dimensions'])==sites|props
    for name, minimum in [('Woodley',800000), ('Rivermead-1967',14_000_000), ('Woodley-1967',40_000_000),
                          ('Road-2027',10_000_000), ('School-2027',11_000_000), ('Loddon-2027',32_000_000),
                          ('Centre-2027',18_000_000), ('Loddon-2007',30_000_000),
                          ('Rivermead-1939',10_000_000), ('Fields-1974',20_000_000)]:
        scene = ROOT/'models'/(name+'.blend')
        with scene.open('rb') as f:
            assert f.read(4) == bytes.fromhex('28 b5 2f fd')  # Blender with Zstandard
        assert minimum < scene.stat().st_size < 50*1024*1024
        if name!='Woodley':
            assert ('models/'+scene.name) in (ROOT/'map/src/panels.js').read_text()
    print('Nine dated Blender downloads present')
    print(f'Blender library with {len(sites)} site models and {len(props)} reusable models')
    for f in ['THREE','FFLATE','MESHOPT']:
        assert 'Permission is hereby granted' in (ROOT/f'map/{f}-LICENSE.txt').read_text()
    subprocess.run(['node','tests/check.mjs'],cwd=ROOT,check=True)

if __name__=='__main__':
    check()
