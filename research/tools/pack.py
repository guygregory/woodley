"""Build the self-contained classroom reader from the checked-in research files."""
import base64
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def data(key):
    return json.loads((ROOT / 'data' / (key + '.json')).read_text(encoding='utf-8'))


def related_views(cards):
    # Activities about a text or an event can share a view of that site.
    # Keep the original activity and its references separate from the model.
    scenes = data('scenes')
    linked = {}
    for c in cards:
        key = c['id']
        matches = [s for s in scenes if s['pair'] == key or key in s.get('related', [])]
        assert 1 <= len(matches) <= 2 and all(s['place'] == c['place'] for s in matches), key
        linked[key] = [dict(id=s['id'], years=s['years'], title=s['title']) for s in matches]
    return linked


def build():
    cards = data('evidence')
    gallery = data('gallery')
    timeline = data('timeline')
    sources = {s['id']: s for s in data('sources')}
    media = {}
    for item in data('maps') + data('photos'):
        raw = (ROOT / item['file']).read_bytes()
        if hashlib.sha256(raw).hexdigest() != item['sha256']:
            raise ValueError('Changed image: ' + item['file'])
        item['src'] = 'data:image/jpeg;base64,' + base64.b64encode(raw).decode()
        media[item['id']] = item
    # A labelled model view can accompany a short extract. It stays
    # separate from the catalogue of originals and their permissions.
    models = {}
    for key in sorted({p['model'] for c in cards for p in c['panels'] if 'model' in p}):
        raw = (ROOT.parent / 'map' / 'assets' / (key + '.webp')).read_bytes()
        models[key] = dict(src='data:image/webp;base64,' + base64.b64encode(raw).decode())
    used = {p['asset'] for c in cards for p in c['panels'] if 'asset' in p}
    codes = {s for row in cards + timeline for s in row['sources']}
    codes.update(x['source'] for g in gallery for x in g['originals'])
    if not used <= media.keys() or not codes <= sources.keys():
        raise ValueError('Unresolved classroom reference')
    payload = dict(cards=cards, gallery=gallery, places=data('places')['places'], trails=data('trails'),
                   media=media, models=models, sources=sources, timeline=timeline, views=related_views(cards))
    encoded = json.dumps(payload, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    locator = (ROOT / 'assets' / 'locator.svg').read_text(encoding='utf-8')
    locator = locator.replace('role="img"', 'role="group"')
    template = Path(__file__).with_name('reader.html.in').read_text(encoding='utf-8')
    return (template.replace('<!--LOCATOR-->', locator)
            .replace('<!--PAIR_COUNT-->', str(len(cards)))
            .replace('<!--BOOK-->', encoded))


if __name__ == '__main__':
    (ROOT / 'classroom' / 'woodley.html').write_text(build(), encoding='utf-8')
